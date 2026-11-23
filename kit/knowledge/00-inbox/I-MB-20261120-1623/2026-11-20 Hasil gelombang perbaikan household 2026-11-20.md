---
node_id: 2026-11-20-hasil-gelombang-perbaikan-household-2026-11-20
node_para: inbox
title: Capture, hasil gelombang perbaikan household 2026-11-20
type: capture
status: mentah
source: hasil
updated: 2026-11-20
summary: Empat tugas dikerjakan paralel (cek loading-form, MinIO, layout opsi A, kode pos otomatis). Semua commit lokal di cabang masing-masing, belum push dan belum PR; menunggu konfirmasi pemilik (H18).
relates: [2026-11-18 Antrean perbaikan household, 2026-11-19 Endpoint aktif setelah build loading-form]
---
#minio #kodepos #layout #loading-form
## Inti
- **Pemilik memutuskan**: kerjakan semua butir antrean sekaligus dan paralel (2026-11-20). **Usulan asisten (asumsi)**: layout memakai opsi A karena pemilik belum memilih eksplisit; bisa diganti.
- **Semua perubahan hanya commit lokal** di repo app (base `master`), belum push, belum PR. Akar penghambat awal: Docker Desktop mati; dinyalakan, stack jalan tanpa MinIO sampai agen MinIO selesai.
- **Loading-form**: berfungsi di `/login` (tombol jadi "Masuk…" dengan spinner, aria-busy, submit ganda dicegah, tanpa scroll horizontal di 375px). Belum pasti: bilah progres terlihat bergerak (lebar 0% pada sampel awal). Belum diuji: halaman setelah login dan perpindahan lewat tautan (tidak ada password akun uji).
- **MinIO** (`fix/minio-image`, commit `aed511c`): image resmi `minio/minio` dan `quay.io/minio/minio` ditolak (pull access denied, 401). Dipakai `bitnamilegacy/minio:2025.4.22-debian-12-r1` (arsip, hanya untuk dev). Healthy, API dan konsol 200, bucket `household` otomatis. Belum diuji: tulis objek dari Laravel lewat disk S3.
- **Layout opsi A** (`feat/household-show-layout-a`, commit `977f6e9`): tes `tests/Feature/Family` 66 lulus, build sukses, tampilan 1280px dan 375px benar. Belum terlihat: baris undangan dan ubin wilayah (data uji minim), dialog, Pint, PHPStan.
- **Kode pos otomatis** (`feat/postal-code-lookup`, commit `3a1b25c`): tabel `ref_postal_codes`, perintah `reference:import-postal-codes`, endpoint `/reference/regions/{code}/postal-codes`, isian otomatis atau dropdown di form Family. 22 tes baru hijau; tes penuh 1108 dari 1109 lulus (satu deadlock karena dua proses tes bersamaan, lulus bila dijalankan sendiri; satu lari bersih penuh belum dibuktikan). JS di browser belum diuji. Aplikasi belum punya data kode pos.

## Mentah
**Sumber data kode pos (hasil riset, tidak ada yang diunduh)**
- Rekomendasi agen: `cahyadsn/wilayah_kodepos` (MIT, 83.762 kelurahan/desa, CSV `kode,kodepos`, kode wilayah sama dengan `ref_regions`). Kelemahan: asal data kode pos tidak dijelaskan dan kelengkapan belum diverifikasi penulisnya; perlu sampel dicek ke Pos Indonesia.
- Alternatif: `pentagonal/Indonesia-Postal-Code` (MIT, dicocokkan lewat nama, rawan salah cocok); `edwin/database-kodepos-seluruh-indonesia` (lisensi tidak disebut, data BPS 2021, usang); datahub.io (lisensi tidak jelas).
- Dugaan awal "satu kelurahan bisa banyak kode pos" **tidak terbukti**: skema sumber utama satu kode pos per kelurahan. Dropdown tetap dibangun untuk jaga-jaga.

**Keputusan terbuka milik pemilik**
1. Setujui sumber `cahyadsn/wilayah_kodepos` dan unduhannya, atau pilih lain. Impor: `reference:import-postal-codes --file=... --source=...`.
2. Cukup sampel manual ke Pos Indonesia, atau perlu pembanding kedua.
3. Impor manual saja, atau ikut `deploy.sh` (butuh berkas data ±83 ribu baris di repo).
4. Perilaku timpa: kode pos otomatis hanya mengisi isian kosong atau isian otomatis sebelumnya (asumsi agen).
5. Ritme tinjauan Tata kelola data household (A-7-MB) belum ditetapkan.
6. Konflik merge: layout A dan kode pos sama-sama menyentuh form Family (kode pos hanya mengubah `create.blade.php` dan `edit.blade.php`, layout hanya `show.blade.php`, jadi konflik diperkirakan kecil).

**Pelajaran operasional**
- Jangan jalankan dua proses tes bersamaan pada database `household_test` yang sama (deadlock migrasi dan `relation ref_regions does not exist`).
- Worktree baru butuh `.env` (gitignored) dan `public/build` supaya tes tidak memberi hasil palsu.
- Container MinIO sekarang dibuat dari compose di worktree `household-fix-minio-image`, stack lain dari repo utama; setelah merge tidak perlu penyesuaian.

**Update 2026-11-21: merge dan deploy lokal (pemilik menyetujui push, PR, merge, dan deploy)**
- PR 8 (MinIO), 9 (layout A), 10 (kode pos) ter-merge ke `master` berurutan, CI `test` hijau, `master` di `e23b05a`. Cabang tidak lagi tertunda.
- Deploy lokal: pull `master`, build frontend (`app-C-EYlO-0.css`, `app-C-hywWdN.js`, tersaji di `/login`), migrasi `ref_postal_codes` DONE (artisan sebagai www-data), `optimize:clear`, restart worker dan scheduler.
- **Endpoint aktif**: aplikasi `http://localhost:8080` (`/login` 200), konsol MinIO `http://localhost:9001` (200, healthy), Mailpit `http://localhost:8025`. Rute baru terdaftar: `GET reference/regions/{code}/postal-codes` dan `GET api/v1/reference/regions/{code}/postal-codes`.
- Belum: tabel kode pos masih kosong (menunggu keputusan sumber data dan impor), tampilan layout A dan isian kode pos belum dilihat di browser pada app yang berjalan, tulis objek Laravel ke MinIO belum diuji.

**Update 2026-11-23: kode pos diutamakan, data Pos Indonesia, merge PR 11 dan 12**
- **Pemilik memutuskan** (2026-11-22/23): kolom kode pos diletakkan tepat setelah Negara; ketik kode pos mengisi wilayah, atau pilih wilayah sampai kelurahan lalu pilihan kode pos terisi (placeholder "Pilih Kode Pos"); sumber data pilih Pos Indonesia (kalau tidak ada, Dukcapil/Kemendagri). Pemilik juga memberi izin tetap untuk **commit, push, dan merge tanpa konfirmasi tiap kali pada proses ini**, lalu update catatan brain (H18 dilonggarkan hanya untuk alur kerja ini; deploy tetap dikonfirmasi per aksi).
- **PR 11** (`feat/postal-code-first-ux`, merge `93ddc81`): urutan Negara, Kode pos, Provinsi, Kab/Kota, Kecamatan, Kelurahan, Alamat; endpoint pencarian terbalik `GET /reference/postal-codes/{postal}` (dan `/api/v1`); indeks `ref_postal_codes_postal_code_idx` (migrasi `2026_01_01_000071`, **belum dijalankan di app dev; jalankan saat deploy**); kolom kode pos = input dengan datalist. Suite 1148 tes lulus, Pint dan PHPStan bersih, uji browser baru lewat halaman harness statis (bukan app sungguhan).
- **Temuan data (hasil, terukur)**: dataset cahyadsn/wilayah_kodepos berbeda dari Pos Indonesia pada 46% kelurahan (sama hanya 53,9%); 4 dari 10 sampel acak berbeda. Pos Indonesia tidak punya unduhan massal atau API resmi; pencarian publiknya (POST `kodepos=` ke `/CariKodepos`) dibaca dengan istilah `KAB.` dan `KOTA` (2 permintaan): 85.297 baris unik, 513 kab/kota, 38 provinsi, tiap kelurahan satu kode pos.
- **Pencocokan nama ke `ref_regions`**: 82.835 dari 83.762 (98,9%) cocok (persis 79.084, tanpa kecamatan 1.665, tanpa kabupaten 365, ejaan berdekatan 1.721); 927 tidak cocok dikosongkan; 2.462 baris Pos tidak terpakai.
- **PR 12** (`data/kodepos-posindonesia`, merge `260bd13`): CSV `database/data/kodepos/kodepos-posindonesia-2026-11-23.csv`, daftar tidak cocok, skrip `scripts/kodepos/match_pos.py`, dokumen `docs/data-kode-pos.md`. Sudah diimpor ke DB dev dengan `--source="posindonesia 2026-11-23 (cocok nama)"` (39.078 pasangan cahyadsn yang berbeda dihapus).
- **Batas**: data hasil membaca pencarian publik, bukan berkas resmi; ketentuan penggunaan situs belum ditelaah; 1.721 baris fuzzy belum diverifikasi satu per satu; aplikasi di :8080 belum memakai kode baru (belum deploy).
- **Pelajaran**: pengambil halaman biasa tidak bisa membaca situs Pos (butuh JavaScript); browser pane dipakai. Browser memblokir fetch dari situs luar ke localhost, jadi data dipindah lewat unduhan Blob ke Downloads. Tes dan skrip di Windows: `MSYS_NO_PATHCONV=1` untuk docker, `sh .claude/pyrun.sh` untuk Python.

## Tindak lanjut saat review
Catatan ini belum di-commit di repo brain (H18). Antrean `2026-11-18 Antrean perbaikan household` butir P-1 sudah dikerjakan dan di-merge; arsipkan saat review. Bersihkan worktree `household-fix-minio-image`, `household-show-layout-a`, `household-postal-code` (container MinIO kini berjalan dari compose repo utama yang sama isinya).
