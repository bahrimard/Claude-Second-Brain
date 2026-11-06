---
node_id: met-pay-idempotensi-konsistensi
node_para: resource
title: Payment - idempotensi dan konsistensi untuk uang
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-03
summary: Kunci idempotensi, efek tepat-satu-kali, penyelesaian status tak pasti, mesin status, pencegahan double spend dan balapan saldo, outbox, saga, urutan pesan, dan alternatif transaksi terdistribusi.
part_of: [Payment dan ledger engineering]
relates: [Payment - peta alur pembayaran pelaku mesin status dan alur dana, Payment - desain ledger double-entry append-only, Payment - rekonsiliasi tiga arah dan penyelesaian (settlement), Payment - integrasi dengan infrastruktur dan standar pembayaran Indonesia, Backend - kapan sinkron kapan asinkron kapan masuk antrean, Backend - konkurensi resiliensi dan transaksi, Backend - message broker - memilih memakai dan mengamankan, Sistem analis - kontrak API contract-first, Standar teknis dan keamanan SNAP versi 1.0.2]
---
#idempotensi #ledger
## Inti
- **Efek tepat-satu-kali = at-least-once + pemrosesan idempoten**, karena pengiriman tepat-satu-kali tak bisa dijamin.
- **Kunci idempotensi dibuat pemanggil per niat bisnis**, dipakai ulang tiap retry; kunci acak per percobaan tidak melindungi.
- **Simpan kunci, sidik payload, dan efek dalam satu transaksi database**; kunci unik menentukan pemenang, payload beda ditolak.
- **Timeout berarti tak pasti**; retry aman hanya karena idempoten. Tahan dana, query status, rekonsiliasi.
- **Balapan saldo diselesaikan di database** (kunci baris, update bersyarat, versi); lock terdistribusi bukan penjaga tunggal.
- **Transisi status memakai compare-and-set dan tabel transisi sah**; urutan pesan tidak dipercaya.
- **Dasar outbox, saga, DLQ ada di catatan backend** ([[Backend - kapan sinkron kapan asinkron kapan masuk antrean]], [[Backend - konkurensi resiliensi dan transaksi]]).

## Detail
### Dari mana duplikat datang
| Lapisan | Sumber duplikat | Penangkal |
|---|---|---|
| Klien dan pengguna | Tekan dua kali, retry otomatis aplikasi, jaringan putus lalu kirim ulang | Kunci per niat di klien, tombol terkunci, status "diproses" |
| Gateway dan proksi | Retry otomatis perantara | Kunci idempotensi diteruskan; perantara tidak mengulang metode non-idempoten |
| Server | Dua instans memproses permintaan yang sama, crash setelah efek sebelum respons | Kunci unik di database, efek dan kunci satu transaksi |
| Antrean dan broker | Redelivery setelah timeout ack, relay outbox menerbitkan dua kali | Konsumer idempoten (inbox atau kunci) |
| Mitra | Mengirim callback berulang, menjawab ulang | Dedup per id kejadian atau referensi mitra |
| Job terjadwal | Dijalankan dua kali (failover, penjadwal ganda) | Kunci per batch atau per tanggal bisnis |
| Operator | Klik ulang, skrip koreksi dijalankan dua kali | Kunci pada aksi manual, maker-checker |

Menurut RFC 9110 (bagian 9.2.2), metode PUT dan DELETE serta metode aman (GET, HEAD, OPTIONS, TRACE) didefinisikan idempoten, POST tidak; klien tidak boleh otomatis mengulang permintaan non-idempoten kecuali tahu semantiknya idempoten atau dapat mendeteksi permintaan awal belum diterapkan, dan proksi tidak boleh. **Operasi uang umumnya POST, jadi idempotensinya harus dibuat eksplisit lewat kunci.**

### Kunci idempotensi
| Aspek | Aturan |
|---|---|
| Siapa membuat | **Pemanggil**: klien ke server, server ke mitra, producer ke konsumer. Kunci yang dibuat server setelah menerima permintaan tidak bisa dipakai pemanggil untuk mengulang |
| Turunan | Dari niat bisnis yang stabil (mis. id pesanan plus jenis operasi) atau UUID acak yang dibuat sekali per niat dan disimpan klien sebelum mengirim. Hindari data sensitif (email, nomor kartu) sebagai kunci |
| Bentuk | Opak, panjang terbatas, hanya karakter aman; draf IETF menyarankan UUID atau pengenal acak sejenis |
| Ruang lingkup (skop) | Kunci dicari bersama identitas klien dan operasi (kunci gabungan), supaya kunci dua klien tidak bertabrakan dan tidak bisa dipakai membaca hasil klien lain |
| Penyimpanan | Tabel dengan kunci unik (skop, kunci), sidik payload, status, hasil, waktu kedaluwarsa |
| TTL | Setidaknya sepanjang jendela retry terpanjang ditambah jendela rekonsiliasi. Contoh praktik produk: Stripe API v1 dapat membuang kunci yang berumur minimal 24 jam. Untuk uang, **keunikan permanen pada jurnal ledger** (kunci unik di tabel jurnal) menjadi pertahanan setelah catatan kunci kedaluwarsa. Kebijakan kedaluwarsa wajib dipublikasikan ke pemanggil |
| Aturan standar atau kontrak | Untuk endpoint standar (mis. SNAP), ikuti aturan dan kode respons standarnya; baca [[Standar teknis dan keamanan SNAP versi 1.0.2]]. Draf umum tidak mengalahkan kontrak mitra atau standar |

Perilaku menurut situasi (arah umum; draf IETF "Idempotency-Key" untuk header HTTP masih berstatus draf, bukan RFC final, saat dicek):

| Situasi | Perilaku | Status HTTP yang disarankan draf |
|---|---|---|
| Kunci baru | Proses, simpan hasil | status asli |
| Kunci ada, selesai, payload sama | Kembalikan hasil tersimpan | status asli |
| Kunci ada, masih diproses | Tolak sementara atau tunggu singkat; pemanggil mengulang nanti | 409 |
| Kunci ada, payload berbeda | Tolak; jangan jalankan | 422 |
| Kunci wajib tetapi tidak dikirim | Tolak | 400 |
| Kunci kedaluwarsa dipakai lagi | Dianggap baru, kecuali pertahanan keunikan permanen di ledger menolak efek ganda | (kebijakan sendiri) |

Hasil apa yang disimpan: **hasil final yang deterministik** (sukses, penolakan bisnis). Jangan menyimpan "gagal" untuk timeout ke mitra (itu tak pasti). Contoh produk: Stripe API v1 menyimpan status dan badan respons permintaan pertama setelah eksekusi endpoint dimulai (termasuk 500), dan tidak menyimpan hasil bila validasi gagal sebelum eksekusi atau bila konflik dengan permintaan yang sedang berjalan, sehingga itu boleh dicoba ulang; tiru prinsipnya, bukan perilaku persisnya.

Sketsa penyimpanan (gaya PostgreSQL, ilustratif):
```sql
CREATE TABLE kunci_idempotensi (
  skop              text NOT NULL,          -- id klien + nama operasi
  kunci             text NOT NULL,
  sidik_payload     text NOT NULL,
  status            text NOT NULL CHECK (status IN ('diproses','selesai')),
  kode_hasil        int,
  hasil             jsonb,
  dibuat_pada       timestamptz NOT NULL DEFAULT now(),
  kedaluwarsa_pada  timestamptz NOT NULL,
  PRIMARY KEY (skop, kunci)
);
-- Satu pernyataan menentukan pemenang; kalah = baca baris yang ada lalu bandingkan sidik.
INSERT INTO kunci_idempotensi (skop, kunci, sidik_payload, status, kedaluwarsa_pada)
VALUES ($1, $2, $3, 'diproses', now() + interval '48 hours')
ON CONFLICT (skop, kunci) DO NOTHING
RETURNING 1;
```
Dua pola:
- **Efek seluruhnya dalam satu database**: sisipkan kunci, ubah data, tulis jurnal, tandai selesai, semua dalam satu transaksi; tidak perlu status "diproses" yang tersimpan terpisah karena pesaing menunggu atau gagal di kunci unik.
- **Efek melibatkan panggilan ke luar**: transaksi 1 menyimpan niat (kunci, transaksi berstatus DIBUAT, hold dana, baris outbox) lalu commit; panggilan ke mitra dilakukan sesudah commit dengan referensi yang sama; transaksi 2 mencatat hasil dan jurnal. Crash di antaranya diselesaikan pekerja pemulih yang memindai transaksi menggantung (lihat status tak pasti).

### Efek tepat-satu-kali
- Rumus: **at-least-once delivery + operasi idempoten = efek tepat sekali.** Setiap batas punya pasangan "kirim ulang sampai terkonfirmasi" dan "dedup di penerima".
- Fitur "exactly-once" pada sebuah broker umumnya terbatas dalam sistem broker itu sendiri; efek ke database atau mitra eksternal tetap butuh idempotensi di sisi penerima. Baca dokumentasi broker yang dipakai ([[Backend - message broker - memilih memakai dan mengamankan]]) dan jangan menganggapnya menghapus kebutuhan kunci.
- Konsumer idempoten: simpan id pesan yang diproses dalam transaksi yang sama dengan efeknya (inbox); id berasal dari producer.

### Status tak pasti dan cara menyelesaikannya
Definisi: hasil permintaan tidak diketahui (timeout, putus koneksi setelah kirim, respons tak terbaca, 5xx ambigu). Protokol:

1. **Tandai transaksi TAK_PASTI dan biarkan dana tertahan** (hold atau akun transit). Jangan lepas dan jangan refund dulu.
2. **Query status ke sumbernya** dengan referensi atau kunci yang sama, bukan dengan transaksi baru. Jadwal bertahap (segera, lalu makin jarang) dengan batas waktu total sesuai kontrak mitra.
3. **Retry kirim aman hanya bila mitra menjamin idempotensi** untuk referensi yang sama (hasil sama, tidak ganda); bila tidak ada jaminan tertulis, jangan kirim ulang sebelum query status memastikan permintaan awal tidak diterapkan.
4. **Callback dari mitra** diverifikasi, dedup, lalu memicu transisi; jangan menunggu jadwal query.
5. **Rekonsiliasi harian** mencocokkan sisa transaksi tak pasti dengan file mitra; yang melewati batas umur masuk antrean eskalasi manual dengan pemilik dan persetujuan ganda ([[Payment - rekonsiliasi tiga arah dan penyelesaian (settlement)]]).
6. **Komunikasi ke pengguna**: "sedang diproses" dengan estimasi jelas; cegah pengguna mengirim ulang dengan kunci baru.

| Hasil query status | Tindakan |
|---|---|
| Sukses | Transisi ke selesai, jurnal penyelesaian, kabari pengguna |
| Gagal pasti | Jurnal pembalik atau lepas hold, kabari |
| Pending atau diproses | Tunggu, jadwal berikut |
| Tidak ditemukan | **Belum berarti tidak akan diproses**: bisa belum sampai atau antrean di mitra. Beri jendela tunggu sesuai kontrak sebelum menyimpulkan; kebijakan tertulis |
| Query itu sendiri timeout | Tetap tak pasti; ulangi query |

Pemetaan kode status transaksi pada SNAP ada di [[Standar teknis dan keamanan SNAP versi 1.0.2]] (pending diselesaikan lewat status inquiry); cocokkan ke dokumen standar sebelum implementasi.

### Mesin status dan transisi sah
| Aturan | Isi |
|---|---|
| Tabel transisi sebagai data | Daftar (dari, ke, penyebab sah) disimpan di kode atau tabel; uji otomatis memeriksa semua pasangan |
| Compare-and-set | Ubah status hanya bila status saat ini sesuai harapan; nol baris berarti pesaing atau transisi tak sah, baca ulang dan putuskan |
| Status akhir | Tidak berubah; koreksi lewat transaksi baru |
| Riwayat | Setiap transisi ditulis append-only dengan penyebab dan sumber |
| Versi | Kolom versi naik tiap transisi untuk deteksi ketimpangan dan optimistic locking |

```sql
UPDATE transaksi SET status = 'ditangkap', versi = versi + 1
WHERE transaksi_id = $1 AND status = 'diotorisasi'
RETURNING versi;
-- 0 baris: bukan giliranmu. Jangan paksa; baca status terkini lalu putuskan.
```
Nama status mengikuti [[Payment - peta alur pembayaran pelaku mesin status dan alur dana]].

### Double spend dan balapan saldo
Skenario: saldo 100, dua debit paralel masing-masing 80. Jika keduanya membaca 100 lalu menulis, saldo menjadi tidak benar. Tidak boleh bergantung pada urutan kebetulan.

| Teknik | Cara | Kapan pakai | Catatan |
|---|---|---|---|
| Kunci baris pesimistis | Ambil baris saldo dengan kunci tulis (SELECT FOR UPDATE), cek, ubah, commit | Kontensi sedang sampai tinggi, aturan cek rumit | Kunci beberapa akun dalam urutan konsisten (mis. id naik) untuk mencegah deadlock; transaksi pendek; batas waktu kunci; opsi NOWAIT atau SKIP LOCKED hanya untuk pola antrean, bukan untuk keputusan saldo |
| Update bersyarat atomik | Satu pernyataan: kurangi saldo dengan syarat saldo cukup, lalu cek jumlah baris terpengaruh | Cek sederhana, kontensi tinggi | Pada Read Committed PostgreSQL, updater yang menunggu mengevaluasi ulang syarat pada versi baris baru, jadi tidak ada lost update; nol baris berarti saldo tak cukup |
| Optimistic locking | Kolom versi; ubah dengan syarat versi sama; gagal berarti ulang | Kontensi rendah, baca banyak | Siapkan retry berbatas; pada kontensi tinggi boros |
| Nomor urut per akun | Kolom nomor urut unik per akun; penulis kedua bertabrakan di kunci unik | Perlu urutan mutasi pasti dan jejak | Menyerialisasi per akun, cocok dengan desain ledger ([[Payment - desain ledger double-entry append-only]]) |
| Isolasi SERIALIZABLE | Database mendeteksi anomali dan membatalkan salah satu transaksi | Aturan lintas banyak baris sulit diekspresikan | Aplikasi wajib mengulang seluruh transaksi bila gagal dengan kode serialisasi (SQLSTATE 40001); Repeatable Read juga dapat gagal serupa |
| Penulis tunggal per akun | Semua perintah satu akun masuk satu partisi antrean atau satu aktor | Throughput sangat tinggi dengan akun panas | Failover dan pergeseran partisi harus aman; tetap butuh constraint database |
| Advisory lock | Kunci aplikasi yang dikelola database untuk sumber daya non-baris | Serialisasi proses (mis. satu rekonsiliasi per hari) | Tingkat transaksi dilepas otomatis saat transaksi selesai; tidak ditegakkan sistem, hanya sebagai kesepakatan |

Aturan keras:
- **Constraint database (cek saldo minimum, kunci unik) adalah garis pertahanan terakhir** yang tetap menolak walaupun logika aplikasi bocor.
- **Lock terdistribusi (mis. di cache) bukan satu-satunya penjaga uang**: lock bisa kedaluwarsa saat proses berhenti sejenak lalu dua pemegang aktif bersamaan. Bila dipakai untuk mengurangi kontensi, tetap sertakan pemeriksaan di database (praktik umum).
- **Cek saldo dari replika dilarang** untuk keputusan uang (lag).
- Baca-lalu-tulis di aplikasi tanpa kunci atau syarat atomik dilarang.

### Outbox dan saga untuk pembayaran
Pola outbox, inbox, saga, retry, dan DLQ dijelaskan di [[Backend - kapan sinkron kapan asinkron kapan masuk antrean]]; penerapan pada uang:

| Pola | Penerapan |
|---|---|
| **Outbox** | Tulis jurnal ledger (atau perubahan transaksi) dan baris outbox "kirim perintah ke mitra" dalam satu transaksi database; relay mengirim. Menurut penjelasan pola ini, pesan terkirim jika dan hanya jika transaksi commit, tetapi relay dapat menerbitkan lebih dari sekali, jadi penerima idempoten |
| **Saga dengan kompensasi** | Transfer keluar: (1) hold dana di ledger, (2) kirim ke mitra, (3a) sukses: finalisasi, (3b) gagal pasti: kompensasi (lepas hold), (3c) tak pasti: **tunggu, jangan kompensasi** |
| **Kompensasi bukan rollback** | Kompensasi adalah jurnal baru yang juga idempoten dan diuji; bila uang sudah keluar ke bank lain, kompensasi menjadi proses penarikan kembali, bukan UPDATE |
| **Isolasi lemah** | Antara langkah saga, keadaan setengah jadi terlihat; hold dan status eksplisit berfungsi sebagai kunci semantik yang mencegah pemakaian ganda |

### Urutan dan duplikasi pesan
- **Urutan global tidak dijamin.** Contoh nyata: callback "sukses" tiba sebelum respons sinkron selesai; event refund tiba sebelum event capture.
- Penangkal: status entitas yang menentukan (transisi tak sah diparkir atau ditolak, bukan dipaksa), nomor versi atau urut pada pesan, partisi menurut kunci entitas ke satu konsumer, tabel inbox untuk dedup.
- Pesan terparkir punya batas umur dan alarm; yang tak terselesaikan masuk antrean penanganan manual, bukan dibuang.
- Jendela dedup (berapa lama id disimpan) lebih panjang dari jendela pengiriman ulang terpanjang.

### Transaksi terdistribusi dan alternatifnya
| Opsi | Penilaian untuk pembayaran |
|---|---|
| Letakkan hal yang harus atomik dalam satu batas database | **Pilihan pertama.** Ledger, transaksi, kunci idempotensi, dan outbox sebaiknya satu database dan satu transaksi lokal |
| Outbox dengan konsumer idempoten | Pilihan standar untuk memberi tahu layanan lain dan mengirim ke mitra |
| Saga (orkestrasi atau koreografi) | Untuk alur lintas layanan; harus merancang kompensasi dan isolasi |
| Pola hold lalu capture atau release (mirip try-confirm-cancel) | Alami untuk pembayaran: tahan, lalu tangkap atau lepas |
| Commit dua fase (2PC, XA) | Jarang cocok: mitra eksternal tidak ikut, koordinator jadi titik gagal, penguncian lama; gunakan hanya bila semua peserta dalam kendali dan mendukungnya |
| Konsistensi akhir tanpa kompensasi | Tidak untuk saldo; hanya untuk salinan baca yang boleh basi |

### Anti-pattern
- Kunci idempotensi dibangkitkan ulang tiap retry; kunci tidak disimpan atomik dengan efek.
- Kunci sama dengan payload berbeda dijalankan diam-diam.
- Timeout dianggap gagal lalu refund otomatis; atau retry ke mitra dengan referensi baru.
- Balapan saldo diselesaikan dengan flag di memori atau lock cache tanpa constraint database.
- Saga tanpa kompensasi untuk langkah yang tak bisa dibatalkan; kompensasi tanpa idempotensi.
- Mengandalkan urutan pesan; membaca saldo dari replika.
- TTL kunci lebih pendek dari jendela retry atau rekonsiliasi tanpa pertahanan keunikan permanen.

### Kapan jangan
- Jangan membuat saga untuk alur yang seluruhnya dalam satu database; satu transaksi lokal lebih sederhana dan lebih benar.
- Jangan memakai SKIP LOCKED atau penulis tunggal bila kebutuhan hanya kontensi sedang yang selesai dengan kunci baris biasa.
- Jangan menyimpan hasil kegagalan sementara pada catatan kunci idempotensi.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| Efek tepat-satu-kali = at-least-once + idempoten; urutan pesan tak dijamin; lock terdistribusi tidak cukup sendiri; 2PC jarang cocok; hold lalu capture | praktik umum, bukan klaim sumber | (rekayasa sistem terdistribusi umum) |
| Draf IETF Idempotency-Key: aktif (draft-08, diperbarui 2026-10-22), belum RFC; klien membuat kunci unik (UUID disarankan); 400 bila kunci wajib tak ada; 422 bila payload beda; 409 bila permintaan awal masih berjalan; kebijakan kedaluwarsa wajib dipublikasikan; kunci pencarian gabungan | cocok | https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header/ (diakses 2026-11-03) |
| RFC 9110: PUT, DELETE, dan metode aman idempoten; non-idempoten tidak otomatis diulang klien, proksi tidak boleh; 202 diterima belum selesai; 409 konflik dengan keadaan sumber daya; 422; 504 | cocok | https://www.rfc-editor.org/rfc/rfc9110.html (bagian 9.2.2, 15.3.3, 15.5.10, 15.5.21, 15.6.5, diakses 2026-11-03) |
| Stripe API v1: kunci dibuat klien, panjang maks 255, dapat dibuang setelah minimal 24 jam, parameter berbeda untuk kunci sama menghasilkan galat, hasil termasuk 500 disimpan setelah eksekusi dimulai, kegagalan validasi tidak disimpan | cocok | https://docs.stripe.com/api/idempotent_requests (diakses 2026-11-03) |
| PostgreSQL INSERT ON CONFLICT DO NOTHING dan RETURNING; DO UPDATE menjamin hasil atomik di bawah konkurensi | cocok | https://www.postgresql.org/docs/current/sql-insert.html (diakses 2026-11-03) |
| PostgreSQL: FOR UPDATE, NOWAIT, SKIP LOCKED (tidak cocok untuk keperluan umum, untuk tabel mirip antrean); advisory lock tingkat transaksi dan sesi; urutan kunci konsisten mencegah deadlock; deadlock dideteksi | cocok | https://www.postgresql.org/docs/current/sql-select.html dan https://www.postgresql.org/docs/current/explicit-locking.html (diakses 2026-11-03) |
| PostgreSQL Read Committed: updater yang menunggu mengevaluasi ulang WHERE pada versi baris baru; Serializable dan Repeatable Read dapat gagal serialisasi (SQLSTATE 40001) dan transaksi harus diulang | cocok | https://www.postgresql.org/docs/current/transaction-iso.html (diakses 2026-11-03) |
| Deskripsi pola saga (transaksi lokal berurutan, kompensasi, koreografi atau orkestrasi, tanpa isolasi otomatis) dan outbox (pesan dikirim jika dan hanya jika commit, relay dapat menerbitkan ganda, konsumer harus idempoten) | cocok (deskripsi pola dari sumber penulis pola, bukan standar) | https://microservices.io/patterns/data/saga.html dan https://microservices.io/patterns/data/transactional-outbox.html (diakses 2026-11-03) |
| Perilaku "exactly-once" produk broker tertentu | tak terverifikasi (WebFetch ke kafka.apache.org gagal koneksi tiga kali; klaim spesifik produk sengaja tidak dibuat, hanya anjuran membaca dokumentasi broker) | https://kafka.apache.org/documentation/ (gagal) |
| Aturan idempotensi dan kode status transaksi SNAP tidak diulang di sini | dirujuk dari catatan kit terverifikasi | catatan kit Standar teknis dan keamanan SNAP versi 1.0.2 (verified 2026-10-30) |
| Contoh SQL tidak dijalankan pada instans database di sesi ini | praktik umum, bukan klaim sumber | (ilustratif; uji di versi yang dipakai) |
