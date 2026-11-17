---
node_id: 2026-11-18-antrean-perbaikan-household
node_para: inbox
title: Capture, antrean perbaikan household
type: capture
status: mentah
source: hasil
updated: 2026-11-18
summary: Antrean perbaikan aplikasi household yang ditemukan pemilik saat mencoba. Dikerjakan sekaligus dalam satu gelombang bersama temuan berikutnya, bukan satu per satu. Butir pertama, kode pos otomatis.
relates: [Kebutuhan relasi keluarga dan household]
---
#kodepos #wilayah #perbaikan
## Inti
- **Pemilik memutuskan**: temuan perbaikan dikumpulkan di sini dan **dieksekusi bersama dalam satu gelombang**, menunggu temuan berikutnya dari pemilik. Jangan dikerjakan satu per satu tanpa diminta. Temuan baru ditambahkan (append) ke capture ini.
- **P-1 kode pos otomatis** (status: antre, belum dikerjakan): kode pos belum terisi otomatis. Permintaan pemilik: minimal tampilkan dropdown pilihan kode pos begitu wilayah dipilih, dipicu saat kelurahan/desa berubah.
- **Kondisi saat ini (hasil membaca kode, repo aplikasi `master` di `217a662`)**: kolom kode pos adalah isian teks bebas (maks 16 karakter) di form buat dan ubah rumah tangga, tanpa hubungan ke pemilih wilayah.
- **Hambatan data (hasil, perlu diverifikasi)**: tabel wilayah `ref_regions` tidak punya kolom kode pos, dan snapshot wilayah yang diimpor tidak memuatnya. Mengisi otomatis butuh sumber data kode pos per kelurahan/desa yang belum ada di aplikasi.
- **Keputusan terbuka**: sumber dan lisensi data kode pos, dan apakah isian tetap boleh diubah manual. Belum diputuskan, bukan keputusan (H10).

## Mentah
**P-1 kode pos otomatis**
- Permintaan pemilik 2026-11-18, diucapkan saat meninjau hasil deploy lokal: "kode pos tidak dibuat otomatis, minimal dropdown setelah memilih wilayah, saat kelurahan berubah".
- Temuan di kode: `postal_code` ada di `create.blade.php` dan `show.blade.php` modul Family sebagai `x-ui.input` dengan `autocomplete="postal-code"`; validasinya `nullable|string|max:16` di `HouseholdController`. Pemilih wilayah ada sebagai partial `reference::partials.region-picker` di form yang sama, terpisah dari kolom kode pos.
- Rancangan awal (**usulan asisten, asumsi**, belum disetujui): saat kelurahan/desa berubah, ambil daftar kode pos untuk wilayah itu lewat endpoint referensi (`/api/v1/reference/regions/{code}` sudah ada sebagai pola). Bila hanya satu kode pos, isi otomatis. Bila lebih dari satu, tampilkan dropdown. Dugaan bahwa satu kelurahan bisa punya lebih dari satu kode pos belum diverifikasi ke sumber resmi.
- Dampak yang perlu dicek saat dikerjakan: migrasi atau tabel baru untuk data kode pos, perintah impor (mengikuti `reference:import-regions`), tes di `tests/Feature/Family/HouseholdRegionTest.php`, dan form lain yang memakai pemilih wilayah.

## Tindak lanjut saat review
Tunggu temuan berikutnya dari pemilik, lalu kerjakan semuanya dalam satu cabang dan satu PR. Putuskan dulu sumber data kode pos sebelum membuat rancangan final.
