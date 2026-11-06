---
node_id: met-frontend-testing
node_para: resource
title: Frontend - strategi tes UI
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
summary: Cara menguji antarmuka: piramida tes UI, tes komponen berbasis perilaku pengguna, e2e untuk alur kritis, visual regression, tes aksesibilitas otomatis, dan skenario normal, negatif, abnormal untuk layar.
part_of: [Frontend dan UI-UX]
relates: [Strategi pengujian - piramida dan teknik desain tes, Skenario uji - normal anomaly dan abnormal flow, Frontend - standar kode komponen state dan data, Aksesibilitas - WCAG 2.2 untuk desain dan kode, Frontend - performa dan Core Web Vitals, QA Lead dan manajemen pengujian]
---
## Inti
- **Uji perilaku yang dilihat pengguna, bukan detail implementasi.** Cari elemen lewat peran dan label (seperti pembaca layar), bukan lewat kelas CSS atau struktur internal.
- **Piramida tes UI**: banyak tes unit dan komponen yang cepat, lebih sedikit tes integrasi, e2e hanya untuk alur yang merugikan bila rusak (masuk, transaksi, pembayaran, pendaftaran).
- **Setiap layar diuji dengan tiga jenis skenario wajib** (normal, negatif, abnormal) sesuai [[Skenario uji - normal anomaly dan abnormal flow]], plus semua state UI (memuat, kosong, error).
- **Aksesibilitas otomatis masuk CI**, tetapi hanya menangkap sebagian masalah; tetap uji keyboard dan pembaca layar secara manual untuk alur kritis ([[Aksesibilitas - WCAG 2.2 untuk desain dan kode]]).
- **Tes yang flaky dianggap bug.** Karantina dengan batas waktu dan pemilik, jangan dibiarkan dan jangan di-retry tanpa batas.

## Detail
### Jenis tes dan fungsinya
| Jenis | Menjawab | Catatan |
|---|---|---|
| Unit (fungsi murni, util, reducer, validator) | Logika benar? | Cepat; termasuk format uang, tanggal, dan validasi |
| Komponen | Komponen berperilaku benar dengan props dan interaksi? | Render, interaksi pengguna, assert pada keluaran yang terlihat; API di-mock di batas jaringan |
| Integrasi | Beberapa komponen dan data bekerja bersama? | Mock service di tingkat HTTP agar kontrak ikut teruji |
| Kontrak API | UI dan backend sepakat bentuk data? | Turunkan dari [[Sistem analis - kontrak API contract-first]]; gagalkan build bila skema bergeser |
| E2E | Alur utama berfungsi di browser nyata? | Sedikit, stabil, data uji terisolasi, tanpa bergantung urutan |
| Visual regression | Tampilan berubah tanpa sengaja? | Snapshot per state dan breakpoint; tinjau perbedaan oleh manusia |
| Aksesibilitas otomatis | Pelanggaran yang bisa dideteksi mesin | Lint JSX, tes aksesibilitas di komponen dan halaman; bukan bukti patuh penuh |
| Performa | Anggaran Web Vitals dan bundle terjaga? | Anggaran di CI, uji pada profil perangkat dan jaringan menengah ([[Frontend - performa dan Core Web Vitals]]) |

### Skenario wajib untuk satu layar atau form
| Jenis | Contoh yang harus ada |
|---|---|
| Normal | Isi benar lalu kirim berhasil; navigasi dan kembali; data tampil sesuai |
| Negatif | Field wajib kosong, format salah, nilai di luar batas, server menolak dengan error per field, tanpa izin, sesi habis |
| Abnormal | Jaringan putus atau lambat, respons rusak atau kosong tak terduga, klik ganda atau kirim ganda, tombol kembali di tengah alur, tab ganda, data sangat panjang atau karakter khusus, zona waktu dan locale lain |
| State | Memuat, kosong, error sebagian, daftar sangat panjang, satu item |
| Lingkungan | Lebar layar terkecil dan terbesar yang didukung, zoom 200 persen, mode kontras tinggi dan gelap bila didukung, browser target |

### Aturan praktis
1. Data uji sintetis; jangan memakai PII atau data produksi (RULES H11).
2. Jangan mengejar persen cakupan; ukur apakah alur kritis dan state gagal terlindungi.
3. Tunggu kondisi, bukan waktu: hindari `sleep` tetap, pakai penantian atas elemen atau respons.
4. Satu tes satu alasan gagal; nama tes menyatakan perilaku yang diharapkan.
5. Bug yang lolos ke produksi menghasilkan tes regresi sebelum perbaikan dinyatakan selesai.
6. Tes e2e dijalankan terhadap lingkungan yang menyerupai produksi (header keamanan, CDN, auth nyata) sebelum rilis ([[CI-CD dan manajemen rilis]] bila relevan).

### Pembagian tanggung jawab
Desain test case per fitur dikerjakan di sini dan [[Rekayasa sistem]]; strategi tes proyek, risiko, dan laporan ke pemangku kepentingan ada di [[QA Lead dan manajemen pengujian]]. Keputusan rilis tetap milik pemangku kepentingan.
