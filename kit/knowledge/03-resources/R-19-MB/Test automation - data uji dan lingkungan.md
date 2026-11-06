---
node_id: met-testauto-data-lingkungan
node_para: resource
title: Test automation - data uji dan lingkungan
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-03
summary: Data uji sintetis tanpa PII, builder/fixture/seed deterministik, isolasi paralel, status DB uji, paritas lingkungan, lingkungan efemeral (container), service virtualization, rahasia uji, kontrol waktu dan acak.
part_of: [Otomasi pengujian dan performance testing]
relates: [DBA - perubahan skema migrasi data dan upgrade versi, Backend - keamanan data - klasifikasi enkripsi kunci dan siklus hidup, Test automation - UI dan end-to-end, Test automation - uji API dan kontrak, Test automation - uji unit komponen dan integrasi, Test automation - uji performa dan beban, Test automation - CI pipeline paralelisasi retry dan pengelolaan uji flaky, Test automation - pengujian otomatis untuk sistem keuangan dan pembayaran, Secure SDLC - keamanan dalam siklus pengembangan, Aturan kerja QA Lead, QA Lead dan manajemen pengujian]
---
## Inti
- **Data uji sintetis, tanpa PII dan secret** (RULES H11); dari produksi hanya setelah masking, dengan izin.
- **Data deterministik dan dekat tes**: builder, fixture kecil, seed tetap; tes terbaca tanpa berkas besar.
- **Satu tes, data sendiri**: isolasi (ID unik, rollback transaksi, skema per worker) membuat paralel aman.
- **Lingkungan uji mengikuti produksi** pada versi mesin database, migrasi, konfigurasi, dan dependensi; skala boleh beda.
- **Dependensi nyata di container efemeral; pihak luar divirtualisasi**, agar hasil reproduktif.
- **Waktu dan acak disuntik**: jam dan seed dikontrol agar batas hari dan zona waktu teruji.
- Rahasia dari secret store, bukan repo; migrasi memakai alur produksi ([[DBA - perubahan skema migrasi data dan upgrade versi]]).

## Detail
### Sumber data uji
| Sumber | Kelebihan | Risiko | Kapan |
|---|---|---|---|
| Sintetis buatan (builder/generator) | Aman, deterministik, mudah dikontrol | Bisa tak realistis | Default untuk semua level |
| Fixture/seed berkas kecil | Mudah ditinjau dan di-versi | Cepat usang bila skema berubah | Data referensi (kode bank, mata uang, jenis transaksi) |
| Disalin dari produksi lalu dimasking | Sebaran dan kasus ekstrem nyata | Kebocoran PII bila masking tak lengkap; pelanggaran izin | Hanya bila sintetis tak cukup, dengan persetujuan dan prosedur |
| Data sintetis skala besar | Realistis untuk performa | Biaya membangun generator | Uji performa ([[Test automation - uji performa dan beban]]) |

### Data sintetis dan privasi
- **Tidak ada PII atau secret di Git, log, atau contoh** (RULES H11). Itu termasuk nama asli, nomor identitas, rekening, kartu, telepon, email nyata, token. Gunakan nilai jelas-palsu (mis. nama "Nasabah Uji 001", domain yang dicadangkan untuk contoh).
- Nilai yang harus lolos validasi (mis. checksum nomor kartu, format NIK, nomor rekening) dibangkitkan oleh generator yang menghasilkan nilai valid tetapi fiktif; hindari angka yang kebetulan milik orang sungguhan. Untuk kartu, pakai nomor uji yang dipublikasikan penyedia pembayaran untuk mode sandbox-nya.
- **Bila terpaksa memakai data produksi:**
  | Teknik | Isi | Catatan |
  |---|---|---|
  | Masking | Ganti sebagian atau seluruh nilai dengan nilai tiruan | Pertahankan format agar validasi tetap lolos |
  | Pseudonimisasi | Ganti pengenal dengan token konsisten | Konsistensi menjaga relasi antar-tabel; pemetaan balik harus tak tersedia di lingkungan uji |
  | Pengacakan/penggeseran | Acak atau geser tanggal dan nilai | Hati-hati merusak distribusi dan aturan bisnis |
  | Subset | Ambil sebagian baris dengan integritas referensial terjaga | Lebih kecil, lebih mudah dikontrol |
  | Penghapusan kolom | Buang kolom tak dibutuhkan | Cara paling sederhana |
- Anonimisasi yang benar sulit: kombinasi atribut tidak langsung dapat mengidentifikasi kembali orang. Perlakukan hasil masking sebagai data sensitif juga (akses terbatas, masa simpan) sampai ditinjau. Prinsip perlindungan data ada di [[Backend - keamanan data - klasifikasi enkripsi kunci dan siklus hidup]] dan [[Secure SDLC - keamanan dalam siklus pengembangan]].
- Data uji di tool pihak ketiga (CI, penyimpanan artefak, layanan SaaS) sama sensitifnya dengan di repo.

### Pembuatan data deterministik
| Mekanisme | Fungsi | Praktik |
|---|---|---|
| Builder / factory | Membuat objek dengan nilai bawaan valid; tes menimpa hanya yang relevan | Nama eksplisit ("akun dengan saldo kurang"), tidak ada logika bercabang |
| Fixture | Data tetap yang dimuat sebelum tes | Kecil, per tes atau per suite; hindari satu fixture raksasa bersama |
| Seed | Memuat data referensi dan skenario dasar | Di-versi bersama kode; idempoten |
| Generator acak berbiji (seed) | Variasi data dengan hasil dapat diulang | Catat seed pada log kegagalan agar tes bisa diulang |

Contoh ilustratif (TypeScript):

```ts
let urut = 0;
function buatAkun(ubah: Partial<Akun> = {}): Akun {
  urut += 1;
  return {
    id: `acc-uji-${urut}`,
    nama: `Nasabah Uji ${urut}`,
    saldo: 0,
    mataUang: 'IDR',
    status: 'aktif',
    ...ubah,
  };
}

// Tes membaca seperti kalimat: hanya hal penting yang ditulis
const akun = buatAkun({ saldo: 500_000 });
```

Pustaka generator data umumnya memungkinkan pembenihan agar keluaran dapat diulang. Pada faker-js, tiap instans punya metode seed; instans yang berbagi satu randomizer saling memengaruhi, sehingga bila pembenihan dilakukan jauh dari pembangkitan data, bagikan satu randomizer dan benihkan di sana. Pin versi pustaka data uji dan jangan mengandalkan keluaran identik antar-versi (praktik umum). Nilai yang acak tetapi dibenihkan tetap boleh dipakai; acak tak terkontrol sumber flaky ([[Test automation - CI pipeline paralelisasi retry dan pengelolaan uji flaky]]).

### Isolasi data dan paralelisasi
| Strategi | Cara | Cocok untuk |
|---|---|---|
| ID unik per tes | Turunkan ID dari ID tes, nomor urut, atau indeks worker | Semua tes yang menulis data |
| Transaksi dibatalkan (rollback) | Bungkus tes dalam transaksi lalu batalkan | Integrasi di satu proses; tidak bekerja bila kode memakai koneksi/transaksi lain atau perlu commit nyata |
| Skema, database, atau tenant per worker | Salinan terisolasi per proses paralel | Paralel besar dengan data tertulis banyak |
| Data baca-saja bersama | Referensi yang tidak pernah diubah tes | Aman dibagi |
| Bersihkan sesudah (teardown) | Hapus data buatan tes | Andal bila dijaga; fallback bila isolasi lain tak mungkin |
| Bersihkan sebelum (setup) | Pastikan awal bersih | Tahan terhadap sisa dari run yang crash |

Pada Playwright, tes dalam satu file berjalan berurutan di worker yang sama dan antar-file di worker paralel; worker tidak bisa saling berkomunikasi, jadi data bersama harus dipisah. Dokumentasinya menyarankan memakai ID tes untuk data backend yang unik dan indeks worker untuk menyediakan data atau pengguna khusus per worker. Prinsip yang sama berlaku di kerangka lain.

### Pengelolaan status database uji
| Pendekatan | Isi | Catatan |
|---|---|---|
| Migrasi nyata sebelum suite | Terapkan migrasi yang sama dengan produksi pada database kosong | Menguji migrasinya sendiri; urutan dan skrip harus identik ([[DBA - perubahan skema migrasi data dan upgrade versi]]) |
| Snapshot atau template database | Salin cepat dari keadaan dasar | Cepat untuk reset; perbarui saat skema berubah |
| Truncate antar-tes | Kosongkan tabel lalu seed ulang | Perhatikan urutan kunci asing dan urutan nomor (sequence) |
| Rollback transaksi | Lihat tabel isolasi | Tercepat; terbatas |
| Container baru per suite | Database segar tiap run | Paling bersih; lebih lambat |
| Skema versi lama untuk uji kompatibilitas | Uji migrasi maju dan kompatibilitas mundur | Berguna untuk rilis tanpa downtime |

Tes harus gagal bila skema uji menyimpang dari skema yang dimigrasi (mis. tabel dibuat manual di lingkungan uji). Perubahan skema produksi tetap lewat gerbang di hub DBA (RULES H16); lingkungan uji bukan jalan pintas.

### Paritas lingkungan
| Aspek | Samakan | Boleh beda (dengan catatan) |
|---|---|---|
| Mesin dan versi database, ekstensi, mode SQL | Ya | - |
| Versi runtime, pustaka, dan dependensi | Ya (pin versi) | - |
| Konfigurasi aplikasi dan feature flag | Ya, kecuali nilai rahasia | Nilai uji untuk kredensial dan endpoint pihak luar |
| Topologi (proxy, CDN, gateway, header keamanan) | Untuk E2E dan performa | Disederhanakan untuk unit dan integrasi |
| Skala sumber daya | Untuk uji performa | Lebih kecil untuk fungsional |
| Zona waktu, locale, charset | Atur eksplisit | - |
| Data | Skema sama, isi sintetis | Volume lebih kecil kecuali uji performa |

Catat perbedaan yang diketahui di laporan uji. Ketidaksetaraan yang tak dicatat membuat hasil tampak lebih valid daripada kenyataannya.

### Lingkungan efemeral dan container
- **Testcontainers** menyalakan dependensi nyata (database, message broker) dalam container Docker selama tes dan membuangnya setelahnya; tersedia untuk banyak bahasa dan punya modul untuk layanan umum (mis. PostgreSQL, MySQL, Redis, Kafka, RabbitMQ). Alternatif: komposisi container yang dikelola skrip CI.
- Praktik: **pin versi image** (jangan tag mengambang), tunggu kesiapan layanan (health check) sebelum tes berjalan, pakai port dinamis agar paralel tidak bentrok, dan matikan setelah selesai.
- Lingkungan efemeral per PR atau per cabang (aplikasi plus dependensi diciptakan lalu dihancurkan) mengurangi rebutan lingkungan bersama dan sisa data; biaya dikontrol dengan masa hidup terbatas.
- Image dan konfigurasi mengikuti aturan dependensi proyek (versi dipin, sumber tepercaya, RULES H12).
- Lingkungan bersama (staging) tetap perlu untuk uji akhir; atur jadwal dan pemilik supaya tidak jadi tempat sampah data.

### Service virtualization dan mock
| Teknik | Cara kerja | Kapan |
|---|---|---|
| Stub/mock server HTTP | Server palsu yang mencocokkan permintaan dan mengembalikan respons terkontrol; dapat menyuntik galat dan latensi, atau merekam lalu memutar ulang lalu lintas (mis. WireMock) | Dependensi yang tak stabil, berbayar, belum ada, atau dibatasi laju |
| Mock di batas jaringan pada UI | Mencegat request di browser dan mengisi respons sendiri atau menggagalkannya (mis. mekanisme route di Playwright) | E2E yang tak boleh menyentuh pihak ketiga asli |
| Fake in-memory | Implementasi sederhana (mis. antrean palsu) | Unit dan komponen |
| Sandbox penyedia | Lingkungan uji resmi pihak ketiga | Verifikasi integrasi nyata dalam jumlah kecil |

Aturan: **stub harus jujur.** Jaga dengan uji kontrak ([[Test automation - uji API dan kontrak]]) supaya stub tidak menyimpang dari layanan sebenarnya, dan sertakan skenario gagal (timeout, 5xx, respons rusak, duplikat callback). Di domain keuangan, simulasi gagal bayar, callback terlambat, dan idempotensi ada di [[Test automation - pengujian otomatis untuk sistem keuangan dan pembayaran]]. Pada Playwright, service worker (mis. Mock Service Worker) bisa menyembunyikan request dari route; atur agar tidak bentrok.

### Rahasia dan kredensial uji
- Nilai konfigurasi (URL, kredensial, env) tidak ditulis di catatan atau repo; hanya nama variabelnya (RULES H11). Ambil dari secret store atau variabel terproteksi CI.
- Kredensial dan kunci uji **berbeda total** dari produksi; tidak ada kunci produksi di lingkungan uji.
- Berkas yang memuat sesi atau token (mis. state autentikasi tes UI) diabaikan Git dan dihapus setelah run ([[Test automation - UI dan end-to-end]]).
- Rotasi berkala; cabut akun uji yang tak dipakai; hak akses akun uji minimal.
- Log dan artefak CI disaring agar tak mencetak rahasia; periksa trace, HAR, dan dump.
- Hindari kunci berumur panjang di mesin pengembang.

### Kontrol waktu dan acak
| Dependensi | Masalah | Solusi |
|---|---|---|
| Jam sistem | Tes bergantung tanggal (jatuh tempo, cut-off, akhir bulan, tahun kabisat) | Suntikkan jam (interface Clock) di kode; di tes UI, kontrol jam browser |
| Zona waktu | Hasil berbeda antar-mesin (UTC vs WIB) | Atur zona eksplisit di tes dan di konteks |
| Timer, debounce, polling | Tes harus menunggu | Majukan waktu virtual, bukan tidur |
| Acak | Hasil berbeda tiap run | Seed tetap, catat seed |
| ID dan nomor urut | Bergantung urutan | Generator ID yang bisa disuntik |

Playwright menyediakan API jam untuk mengendalikan waktu: mengatur waktu tetap untuk `Date` sambil timer tetap berjalan, atau mengambil alih jam penuh (jeda, maju cepat, jalankan selama durasi tertentu); ini menggantikan `Date`, timer, callback frame dan idle, `performance`, dan stempel waktu event. Panggil pemasangan jam sebelum pemanggilan terkait jam lain. Di domain keuangan, uji batas hari dan cut-off (11:59:59 vs 00:00:00, hari libur, akhir bulan) dengan jam terkontrol.

### Penyegaran data
- **Data referensi** (kode, kurs, produk) disegarkan dari satu sumber seed yang di-versi; perubahan skema memicu pembaruan seed.
- **Data dasar** dibangun ulang tiap run (lingkungan efemeral) daripada diperbaiki tangan.
- Lingkungan bersama dibersihkan berkala (jadwal, pemilik jelas); data usang dihapus.
- Bila masking dari produksi dipakai, penyegaran lewat saluran yang disetujui dengan verifikasi anonimisasi otomatis sebelum data masuk.
- Uji performa: bangun ulang data skala besar dari generator, bukan dari sisa run sebelumnya.

### Jebakan
| Jebakan | Gejala | Cara menghindari |
|---|---|---|
| Data bersama yang saling mengganggu | Tes lulus sendiri, gagal paralel | ID unik, data per worker, hindari fixture global yang diubah |
| Ketergantungan urutan | Tes B butuh tes A | Setiap tes menyiapkan datanya sendiri; acak urutan eksekusi sesekali |
| Sisa data antar-run | Hasil berbeda di lingkungan bersih | Bersihkan sebelum dan sesudah; lingkungan efemeral |
| Fixture raksasa | Tes tak terbaca, sulit dirawat | Builder dengan nilai bawaan |
| Skema uji berbeda dari migrasi | Lulus di uji, gagal di produksi | Selalu migrasi nyata |
| PII bocor ke uji | Data produksi tak dimasking | Prosedur masking, pemeriksaan otomatis |
| Mock tak jujur | Lulus palsu | Uji kontrak; sandbox untuk verifikasi |
| Bergantung pada waktu nyata | Gagal di jam tertentu | Kontrol jam |
| Rahasia di repo atau log | Kebocoran | Secret store, penyaringan log |
| Lingkungan bersama sebagai pembuktian | Tes lain mengubah data | Lingkungan efemeral; jadwal |

### Anti-pattern
- Meng-copy database produksi ke staging "biar realistis".
- Satu akun uji bersama untuk semua tes dan semua orang.
- Seed yang berbeda tiap run dan tidak dicatat.
- Mengandalkan teardown tanpa setup bersih; satu crash menyisakan data.
- Mengejar kecepatan dengan mematikan migrasi di lingkungan uji.
- Menyimpan kredensial uji di berkas konfigurasi di repo.

### Kapan jangan
- Jangan memakai data produksi bila data sintetis bisa memenuhi tujuan uji.
- Jangan mengkontainerkan setiap dependensi bila fake in-memory cukup untuk unit.
- Jangan membangun lingkungan efemeral penuh per PR bila hanya segelintir tes membutuhkannya; jadwalkan.
- Jangan membuat generator data sangat canggih sebelum ada pola kebutuhan yang jelas.

### Pembagian tanggung jawab
Perubahan skema dan data produksi mengikuti gerbang di [[Administrasi database (DBA)]] dan [[DBA - perubahan skema migrasi data dan upgrade versi]]; perlindungan data di [[Backend - keamanan data - klasifikasi enkripsi kunci dan siklus hidup]]. Aturan kerja QA ada di [[Aturan kerja QA Lead]] dan manajemen pengujian di [[QA Lead dan manajemen pengujian]].

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| Testcontainers menyalakan layanan nyata (database, broker) dalam Docker saat tes lalu membuangnya; ada modul untuk PostgreSQL, MySQL, Redis, Kafka, RabbitMQ; keluarga proyek mendukung banyak bahasa | cocok (halaman versi Go; daftar bahasa dari halaman yang sama) | https://golang.testcontainers.org/ |
| WireMock: simulasi API HTTP, pencocokan permintaan, respons terkontrol, injeksi galat dan latensi, rekam dan putar ulang | cocok | https://wiremock.org/docs/ |
| Playwright Clock API: waktu tetap, ambil alih jam (pause, fast-forward, run), objek yang diganti, urutan pemasangan | cocok | https://playwright.dev/docs/clock |
| Playwright paralel: file paralel, tes dalam file berurutan, worker tak berkomunikasi, ID tes untuk data unik, indeks worker untuk data per worker | cocok | https://playwright.dev/docs/test-parallel |
| Playwright network: route di konteks/halaman, fulfill, abort, continue; service worker (mis. MSW) dapat menyembunyikan request dari route | cocok | https://playwright.dev/docs/network |
| faker-js: seed per instans, instans yang berbagi randomizer saling memengaruhi, sebaiknya benihkan randomizer bersama | cocok | https://fakerjs.dev/guide/randomizer |
| Saran pin versi pustaka data uji karena keluaran seed tak dijamin identik antar-versi | praktik umum (halaman faker-js tidak menyatakannya; tidak diklaim sebagai klaim sumber) | - |
| Masking, pseudonimisasi, subset, risiko re-identifikasi, builder/fixture/seed, strategi isolasi, reset database, paritas lingkungan, rahasia uji, jebakan | praktik umum, bukan klaim sumber | - |

Catatan: dokumentasi dibaca lewat WebFetch pada 2026-11-03 dan diringkas dengan kata sendiri; tidak ada klaim nomor versi. Ini rujukan metode, bukan jaminan kualitas atau keputusan rilis.
