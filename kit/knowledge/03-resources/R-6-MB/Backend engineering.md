---
node_id: hub-backend
node_para: resource
title: Hub backend engineering
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-05
summary: Pintu masuk backend: kode ahli, konkurensi dan resiliensi, sync lawan async, antrean dan broker, cache, serta keamanan sistem, data, komunikasi dan jaringan, dan akses. Keamanan wajib di setiap tugas.
hub: ya
relates: [Rekayasa sistem, Arsitektur IT, Operasi dan perbaikan berkelanjutan, Administrasi database (DBA), Tata kelola risiko data dan privasi, ISO 27001, Programmer ahli - standar kode lintas bahasa, Secure SDLC - keamanan dalam siklus pengembangan, Metode komunikasi sinkron dan asinkron, Metode caching - kapan di mana dan batasnya, Metode zona jaringan dan lapis gateway]
---
## Inti
- **Backend engineer ahli**: kode jelas dan teruji, paham konkurensi, dan **mengamankan sistem, data, komunikasi, serta akses di setiap tugas, bukan di akhir.**
- **Bahasa, framework, broker, database, dan platform dari user atau proyek; jangan menebak** ([[Backend - standar kode ahli layering dan API]]).
- **Keamanan adalah syarat selesai (RULES H15)**: setiap tugas menjawab gerbang empat domain; "tidak berlaku" harus beralasan.
- **Sinkron bila hasil dibutuhkan sekarang, antrean bila boleh menunggu**; cache hanya dengan bukti baca berat dan toleransi basi tertulis.
- **Semua jalur gagal dirancang** (timeout, retry berbatas, idempotensi, DLQ); ADR arsitektur berstatus usulan (H10).
- Klaim spesifik (OWASP, RFC, broker, hashing sandi) dicek ke sumber resmi 2026-11-03; sisanya praktik umum. Versi produk diverifikasi sesuai yang dipakai.

## Detail
### Gerbang keamanan empat domain (wajib tiap tugas backend)
| Domain | Pertanyaan yang harus terjawab | Baca |
|---|---|---|
| **Sistem** | Input divalidasi? Injeksi, SSRF, deserialisasi aman? Error tidak membocorkan? Rate limit dan batas ukuran ada? Dependensi dipin dan dipindai? Proses berjalan dengan hak minimal? | [[Backend - keamanan aplikasi dan sistem]] |
| **Data** | Data diklasifikasi? Enkripsi saat transit dan diam? Kunci dikelola KMS? PII dimasking di log? Retensi dan penghapusan jelas? Isolasi antar tenant? | [[Backend - keamanan data - klasifikasi enkripsi kunci dan siklus hidup]] |
| **Komunikasi data** | TLS atau mTLS di semua hop? Webhook dan pesan bertanda tangan dengan perlindungan replay? Muatan pesan dan broker diamankan? | [[Backend - keamanan komunikasi data koneksi dan jaringan]] |
| **Akses, koneksi, dan jaringan** | Siapa boleh memanggil, dengan identitas apa? Otorisasi per objek? Kredensial layanan unik dan berumur pendek? Zona dan firewall default deny? Database, cache, dan broker tidak terjangkau dari luar? | [[Backend - autentikasi otorisasi secret dan akses layanan]], [[Backend - keamanan komunikasi data koneksi dan jaringan]] |

Bila salah satu domain belum bisa dijawab, tugas belum selesai: catat sebagai risiko terbuka dengan pemilik, bukan diam-diam dilewati.

### Router: tugas lawan catatan
| Butuh | Baca |
|---|---|
| Menulis atau mereview kode backend, struktur layanan, transaksi, API, definisi selesai | [[Backend - standar kode ahli layering dan API]] |
| Thread, async I/O, pool, timeout, retry, circuit breaker, transaksi dan locking | [[Backend - konkurensi resiliensi dan transaksi]] |
| Memutuskan sinkron, asinkron, atau masuk antrean; idempotensi; outbox; saga | [[Backend - kapan sinkron kapan asinkron kapan masuk antrean]] |
| Memilih dan mengoperasikan message broker (RabbitMQ, Kafka, antrean cloud), mengamankannya | [[Backend - message broker - memilih memakai dan mengamankan]] |
| Menentukan apa yang di-cache dan bagaimana mengimplementasikannya aman | [[Backend - mengapa dan bagaimana meng-cache dengan aman]] |
| Keamanan aplikasi dan sistem: validasi, injeksi, SSRF, hardening, logging | [[Backend - keamanan aplikasi dan sistem]] |
| Keamanan data: klasifikasi, enkripsi, kunci, masking, retensi, tenant | [[Backend - keamanan data - klasifikasi enkripsi kunci dan siklus hidup]] |
| Keamanan komunikasi dan jaringan: TLS, mTLS, webhook, zona, egress | [[Backend - keamanan komunikasi data koneksi dan jaringan]] |
| Autentikasi, otorisasi, akses layanan ke layanan, secret, koneksi DB | [[Backend - autentikasi otorisasi secret dan akses layanan]] |
| Pilihan gaya sistem, zona, HA, database di level arsitektur | [[Arsitektur IT]] |
| Threat model, SAST/DAST/SCA, gerbang rilis | [[Secure SDLC - keamanan dalam siklus pengembangan]] |

### Alur kerja ringkas untuk fitur backend
1. **Pahami** kebutuhan, QAS, data yang disentuh, dan regulasi yang berlaku.
2. **Threat model ringan** (STRIDE) pada alur data baru; catat batas kepercayaan ([[Secure SDLC - keamanan dalam siklus pengembangan]]).
3. **Rancang** kontrak API dan data ([[Sistem analis - kontrak API contract-first]], [[Sistem analis - desain database efisien]]), tentukan sync atau async, cache atau tidak.
4. **Bangun** dengan standar dan kontrol keamanan di atas.
5. **Uji**: normal, negatif, abnormal ([[Skenario uji - normal anomaly dan abnormal flow]]), termasuk tes keamanan negatif (akses tanpa hak ditolak, payload jahat ditolak).
6. **Operasikan**: log tanpa PII, metrik, alarm, runbook, rollback ([[SRE dan observabilitas (SLI SLO alert postmortem)]], [[CI-CD dan manajemen rilis]]).

### Pembagian dengan hub lain
- Frontend dan UI/UX: [[Frontend dan UI-UX]]. Strategi tes dan QA Lead: [[QA Lead dan manajemen pengujian]]. Operasi dan DR: [[Operasi dan perbaikan berkelanjutan]]. Kontrol ISO 27001: [[ISO 27001]].
- Catatan arsitektur tentang sync/async, cache, zona, dan HA tetap sumber keputusan level desain; catatan backend ini lapisan implementasi dan kebiasaan kerja.

## Verifikasi (2026-11-05)
Klaim yang dikutip dicek ke sumber resmi atau sumber sekunder yang konsisten. Isi praktik umum dalam catatan ditulis dari praktik umum, bukan dikutip dari standar.
- ISO/IEC 27001:2022: https://www.kiwa.com/en/news/changes--to-isoiec-270012022/ (sumber sekunder yang konsisten)
- OWASP Top 10:2025 (A01 Broken Access Control di peringkat pertama) - sumber sekunder: https://owasp.org/Top10/ (halaman resmi belum dibuka langsung)
