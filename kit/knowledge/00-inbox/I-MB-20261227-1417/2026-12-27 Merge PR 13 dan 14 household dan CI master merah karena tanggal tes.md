---
node_id: 2026-12-27-merge-pr-13-dan-14-household-dan-ci-master-merah
node_para: inbox
title: Capture, merge PR 13 dan 14 household dan CI master merah karena tanggal tes
type: capture
status: mentah
source: hasil
updated: 2026-12-27
summary: PR 13 dan 14 sudah di master (9c4ef9d). CI master merah sejak 2026-12-27 karena empat tes memakai tanggal tetap Desember 2026 yang sudah lewat, bukan karena isi PR 14. Belum diperbaiki.
relates: [2026-11-20 Hasil gelombang perbaikan household 2026-11-20]
---
#ci #tanggal-tes #kalender #ekspor
## Inti
- **Pemilik memutuskan** (2026-12-27): merge PR 14 (`fix/dokumen-laporan-polish`: ekspor tidak di-cache bersama, label kategori dokumen warisan berbahasa Indonesia). Merge commit `9c4ef9d`. PR 13 (`fix/calendar-ui-polish`) sudah merge 2026-11-26 (`b6605bc`). `master` lokal sudah disamakan dengan `origin/master`.
- **CI `master` merah setelah merge** (run 52073465375): 1161 tes, 1 error dan 3 gagal. CI PR 14 sendiri hijau pada 2026-11-26. **Hasil pemeriksaan**: penyebabnya tanggal tetap di tes yang kini di masa lalu (pesan "Waktu pengingat harus di masa depan."), bukan perubahan PR 14 (PR 14 tidak menyentuh modul Planning atau tes skenario).
- **Belum diperbaiki.** Belum deploy; Docker Desktop mati saat pemeriksaan, jadi aplikasi lokal tidak berjalan.

## Mentah
**Tes yang gagal dan tanggalnya**
- `tests/Feature/Scenarios/AccountDeletionLifecycleTest.php:129-130`: acara dan pengingat `2026-12-01`.
- `tests/Feature/Scenarios/CrossHouseholdIdorTest.php:108-110`: acara dan pengingat `2026-12-01` (dua tes gagal lewat setup yang sama).
- `tests/Feature/Planning/IntegrationTest.php:94` lewat `PlanningTestCase.php:31-41`: acara bawaan `2026-12-10` dan `2026-12-12` (error di `EventService.php:282`; **dugaan**: pengingat acara jatuh di masa lalu, jejak lengkapnya belum dibaca).
- **Usulan asisten**: ganti tanggal tetap dengan tanggal relatif (`now()->addDays(...)`) atau bekukan waktu tes (`travelTo`), supaya tidak kedaluwarsa lagi.

**Pelajaran operasional**
- `git fetch`/`pull` ke GitHub dari mesin ini gagal lewat backend schannel ("server closed abruptly", `CRYPT_E_REVOCATION_OFFLINE`). Berhasil dengan `git -c http.sslBackend=openssl -c http.version=HTTP/1.1` ditambah credential helper `gh`. `gh` (API) tidak terpengaruh.

**Masih terbuka dari catatan 2026-11-20**
- Deploy kode PR 11 sampai 14 ke app lokal dan migrasi `2026_01_01_000071` (status di DB dev belum dipastikan ulang).
- Lima worktree cabang yang sudah merge belum dibersihkan.
- Tulis objek Laravel ke MinIO, tampilan layout A dan kode pos di browser, verifikasi 1.721 baris kode pos fuzzy.

## Tindak lanjut saat review
Gabungkan ke area Jaminan kualitas household (A-5-MB) sebagai standar "tes tidak memakai tanggal tetap di masa depan"; sisanya arsip setelah CI hijau lagi.
