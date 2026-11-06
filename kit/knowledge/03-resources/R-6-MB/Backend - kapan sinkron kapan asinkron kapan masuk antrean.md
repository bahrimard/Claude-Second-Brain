---
node_id: met-backend-sync-async-antrean
node_para: resource
title: Backend - kapan sinkron, kapan asinkron, kapan masuk antrean
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
summary: Pohon keputusan praktis untuk backend: masukkan ke antrean bila pekerjaan lama, boleh ditunda, perlu meratakan beban, atau rawan gagal; jangan bila butuh hasil sekarang. Plus idempotensi, outbox, saga, keamanan pesan.
part_of: [Backend engineering]
relates: [Metode komunikasi sinkron dan asinkron, Metode arsitektur notifikasi, Backend - message broker - memilih memakai dan mengamankan, Backend - konkurensi resiliensi dan transaksi, Backend - keamanan komunikasi data koneksi dan jaringan, Sistem analis - kontrak API contract-first]
---
## Inti
- **Tanya dulu: butuh hasil sekarang untuk lanjut?** Ya: sinkron; tidak: kandidat asinkron.
- **Masukkan ke antrean bila salah satu benar**: pekerjaan lama, boleh ditunda, perlu meratakan beban, sistem luar tak andal, atau fan-out.
- **Jangan ke antrean** bila hasil dibutuhkan saat itu (validasi, otorisasi, baca saldo) atau konsistensi kuat dalam satu transaksi.
- **Antrean berbiaya**: konsistensi akhirnya, idempotensi, urutan tak terjamin, DLQ, pemantauan.
- **Konsumer wajib idempoten**; anggap pesan bisa datang dua kali atau terlambat.
- **Pesan adalah batas kepercayaan**: autentikasi producer, skema tervalidasi, tanpa PII mentah, akses broker dibatasi ([[Backend - keamanan komunikasi data koneksi dan jaringan]]).
- Dasar teori di [[Metode komunikasi sinkron dan asinkron]]; catatan ini untuk memutuskan dan membangun.

## Detail
### Pohon keputusan
| Pertanyaan | Jawab | Tindakan |
|---|---|---|
| Hasil dibutuhkan pemanggil sekarang untuk lanjut? | Ya | **Sinkron** |
| Boleh selesai nanti dan pemanggil cukup tahu "diterima"? | Ya | Lanjut ke bawah |
| Pekerjaan lama atau berat? | Ya | **Antrean**, balas 202 dan sediakan status |
| Bergantung pada sistem luar yang lambat atau sering gagal? | Ya | **Antrean** dengan retry, backoff, DLQ |
| Beban melonjak dan perlu diratakan? | Ya | **Antrean** (buffer) dengan konsumen berkapasitas tetap |
| Satu kejadian harus sampai ke banyak pihak? | Ya | **Pub-sub** (topic atau stream) |
| Perlu riwayat yang dapat diputar ulang? | Ya | **Log** (Kafka atau sejenis) |
| Efek harus atomik dengan perubahan database? | Ya | **Outbox** dalam satu transaksi |
| Jika dua langkah di layanan berbeda gagal sebagian? | Ya | **Saga** dengan aksi kompensasi |

### Contoh keputusan
| Kasus | Keputusan | Alasan |
|---|---|---|
| Cek saldo sebelum transfer | Sinkron | Keputusan butuh hasil sekarang, konsistensi kuat |
| Kirim email atau SMS konfirmasi | Antrean | Boleh tunda, sistem luar bisa gagal, perlu retry |
| Ekspor laporan besar | Antrean plus status job | Lama, jangan menahan koneksi |
| Rekonsiliasi malam | Antrean atau job terjadwal | Batch, idempoten, dapat diulang |
| Webhook keluar ke mitra | Antrean dengan retry dan DLQ | Mitra bisa mati; tanda tangan dan backoff |
| Kejadian "pembayaran selesai" ke audit, notifikasi, analitik | Pub-sub | Banyak konsumen independen |
| Validasi data pengguna saat input | Sinkron | Umpan balik langsung |
| Hitung ulang agregat yang sering dibaca | Job terjadwal, simpan hasil | Hitung di muka lebih murah daripada hitung saat diminta |

### Pola implementasi
| Pola | Cara | Catatan |
|---|---|---|
| **Terima lalu proses** | Endpoint memvalidasi, menyimpan job (atau menerbitkan pesan), membalas 202 dengan id; klien mengecek status atau menerima callback | Status job: diterima, berjalan, selesai, gagal; pesan hasil untuk gagal |
| **Idempotent consumer** | Simpan id pesan yang sudah diproses (tabel atau kunci dengan TTL) bersama efeknya dalam satu transaksi | Kunci idempotensi dari producer, bukan dibangkitkan consumer |
| **Outbox** | Tulis data dan baris outbox dalam satu transaksi; relay membaca outbox dan menerbitkan | Hapus atau arsipkan outbox yang terkirim; relay boleh menerbitkan dua kali, jadi consumer idempoten |
| **Inbox** | Catat pesan masuk sebelum proses untuk dedup | Pasangan outbox bagi layanan penerima |
| **Saga** | Urutan langkah lokal, tiap langkah punya kompensasi; koordinasi lewat orkestrator atau koreografi | Kompensasi harus dirancang dan diuji, tidak selalu bisa "mengurungkan" |
| **Retry bertingkat** | Antrean retry dengan penundaan bertahap, lalu DLQ | Batas percobaan; pesan beracun (poison) tidak memutar tanpa henti |
| **DLQ** | Pesan gagal masuk DLQ dengan alasan dan jumlah percobaan; ada pemilik dan prosedur putar ulang | DLQ yang tak dipantau sama dengan pesan hilang |
| **Backpressure** | Batasi prefetch dan konkurensi consumer, antrean berbatas, tolak di tepi saat penuh | Ukur umur pesan tertua, bukan hanya panjang antrean |
| **Urutan** | Partisi menurut kunci entitas ke satu consumer, atau sertakan versi dan abaikan yang usang | Urutan global tidak dijamin |
| **Kejadian vs perintah** | Perintah (lakukan X) ke satu penerima, kejadian (X sudah terjadi) disiarkan | Skema kejadian stabil dan berversi |

### Muatan pesan dan keamanan
1. **Kirim referensi, bukan data sensitif mentah**: pesan memuat id; consumer mengambil data dengan otorisasi. Bila muatan harus memuat data sensitif, enkripsi di tingkat aplikasi.
2. **Skema berversi dan divalidasi** di sisi consumer; tolak pesan yang tak sesuai ke DLQ.
3. **Autentikasi producer dan consumer** ke broker, izin per antrean atau topic (hak minimal) ([[Backend - message broker - memilih memakai dan mengamankan]]).
4. **Tanda tangan atau HMAC** untuk pesan lintas batas kepercayaan, dengan cap waktu dan nonce untuk menahan replay.
5. **Log tidak memuat isi pesan** sensitif; catat id, jenis, dan hasil.
6. **Batas ukuran dan laju** untuk mencegah penyalahgunaan sebagai DoS.

### Anti-pattern
- Antrean untuk menutupi query lambat; antrean sebagai database; ack sebelum selesai; retry tanpa batas; tidak ada DLQ; consumer tidak idempoten; pesan memuat PII mentah; broker terbuka tanpa autentikasi; pekerjaan yang butuh hasil segera dilempar ke antrean sehingga UX menunggu tanpa kepastian.

### UX dan kontrak untuk asinkron
Klien menerima id job, tahu cara mengecek status (polling, SSE, webhook), tahu batas waktu, dan menerima kegagalan yang jelas. Kontrak API mencatat perilaku ini ([[Sistem analis - kontrak API contract-first]]); notifikasi hasil mengikuti [[Metode arsitektur notifikasi]].

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| HTTP 202: diterima untuk diproses tanpa jaminan selesai; badan respons sebaiknya memuat status dan tautan status monitor | cocok | https://www.rfc-editor.org/rfc/rfc9110.html (bagian 15.3.3) |
| Kunci idempotensi dari klien/producer untuk POST (Idempotency-Key): masih draf IETF httpapi, belum RFC final saat dicek | cocok | https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header/ |
| Consumer harus idempoten karena pesan dapat dikirim ulang; loop requeue dibatasi | cocok | https://www.rabbitmq.com/docs/confirms |
| Outbox, inbox, saga, backpressure, retry bertingkat | tak terverifikasi | (pola arsitektur dari literatur, bukan standar resmi; cek dokumentasi produk atau kerangka yang dipakai) |
