---
node_id: 2026-12-27-merge-pr-13-dan-14-household-dan-ci-master-merah
node_para: inbox
title: Capture, merge PR 13 dan 14 household dan CI master merah karena tanggal tes
type: capture
status: mentah
source: hasil
updated: 2026-12-27
summary: PR 13 sampai 16 sudah di master (bf9692d), CI hijau. CI sempat merah karena tes bertanggal tetap (PR 15). Deploy lokal dan cek tampilan 2026-12-27; app di localhost:8080.
relates: [2026-11-20 Hasil gelombang perbaikan household 2026-11-20]
---
#ci #tanggal-tes #kalender #ekspor
## Inti
- **Pemilik memutuskan** (2026-12-27): merge PR 14 (`fix/dokumen-laporan-polish`: ekspor tidak di-cache bersama, label kategori dokumen warisan berbahasa Indonesia). Merge commit `9c4ef9d`. PR 13 (`fix/calendar-ui-polish`) sudah merge 2026-11-26 (`b6605bc`). `master` lokal sudah disamakan dengan `origin/master`.
- **CI `master` merah setelah merge** (run 52073465375): 1161 tes, 1 error dan 3 gagal. CI PR 14 sendiri hijau pada 2026-11-26. **Hasil pemeriksaan**: penyebabnya tanggal tetap di tes yang kini di masa lalu (pesan "Waktu pengingat harus di masa depan."), bukan perubahan PR 14 (PR 14 tidak menyentuh modul Planning atau tes skenario).
- **Sudah diperbaiki lewat PR 15** (lihat update di bawah). Belum deploy; Docker Desktop mati saat pemeriksaan, jadi aplikasi lokal tidak berjalan.

## Mentah
**Tes yang gagal dan tanggalnya**
- `tests/Feature/Scenarios/AccountDeletionLifecycleTest.php:129-130`: acara dan pengingat `2026-12-01`.
- `tests/Feature/Scenarios/CrossHouseholdIdorTest.php:108-110`: acara dan pengingat `2026-12-01` (dua tes gagal lewat setup yang sama).
- `tests/Feature/Planning/IntegrationTest.php:94` lewat `PlanningTestCase.php:31-41`: acara bawaan `2026-12-10` dan `2026-12-12` (error di `EventService.php:282`; **dugaan**: pengingat acara jatuh di masa lalu, jejak lengkapnya belum dibaca).
- **Usulan asisten**: ganti tanggal tetap dengan tanggal relatif (`now()->addDays(...)`) atau bekukan waktu tes (`travelTo`), supaya tidak kedaluwarsa lagi.

**Pelajaran operasional**
- `git fetch`/`pull` ke GitHub dari mesin ini gagal lewat backend schannel ("server closed abruptly", `CRYPT_E_REVOCATION_OFFLINE`). Berhasil dengan `git -c http.sslBackend=openssl -c http.version=HTTP/1.1` ditambah credential helper `gh`. `gh` (API) tidak terpengaruh.

**Masih terbuka dari catatan 2026-11-20**
- Lima worktree cabang yang sudah merge belum dibersihkan.
- Tulis objek Laravel ke MinIO, tampilan layout A dan kode pos di browser, verifikasi 1.721 baris kode pos fuzzy.

**Update 2026-12-27: perbaikan lewat PR 15 (pemilik memutuskan "Perbaiki tesnya")**
- PR 15 (`fix/tes-tanggal-kedaluwarsa`, merge `ac9a164`): hanya tiga berkas tes. `remind_at` di `AccountDeletionLifecycleTest` dan `CrossHouseholdIdorTest` jadi relatif (30 hari dari sekarang). CI PR dan CI `master` (run 52075361375) hijau. Tes tidak dijalankan lokal (Docker mati).
- **Koreksi dugaan**: kegagalan `Planning/IntegrationTest` baris 94 bukan soal pengingat. Tes itu memakai awal "besok" tetapi akhir bawaan `makeEvent` tetap `2026-12-10T21:00`, jadi "Waktu selesai tidak boleh sebelum waktu mulai" sejak 2026-12-10. Diperbaiki dengan `ends_at => null`.
- **Sisa risiko**: banyak tes lain masih memakai tanggal tetap Desember 2026 (acara, aktivitas); semuanya lulus hari ini karena tidak divalidasi "harus di masa depan". Bawaan `makeEvent` dan `payload` di `PlanningTestCase` tetap bertanggal tetap.

**Update 2026-12-27: deploy lokal (pemilik meminta "deploy ke lokal")**
- Docker Desktop dinyalakan lewat `docker desktop start` (`Start-Process` dari sesi tidak membuat prosesnya bertahan). Stack `docker compose up -d` dari repo utama, `master` di `ac9a164` (PR 11 sampai 15).
- Build frontend ulang (`app-CrtNJftZ.css`, `app-DSYvmWbY.js`, tersaji di `/login`). Migrasi `2026_01_01_000071` (indeks kode pos) DONE sebagai www-data; tidak ada migrasi tertunda. `optimize:clear`, restart worker dan scheduler. `composer.lock` dan `package-lock.json` tidak berubah sejak deploy 2026-11-21.
- **Endpoint aktif**: aplikasi `http://localhost:8080` (`/login` 200, `/up` 200), konsol MinIO `http://localhost:9001` (200, healthy), Mailpit `http://localhost:8025` (200). Rute kode pos terdaftar (`reference/postal-codes/{postal}`, `reference/regions/{code}/postal-codes`, dan versi `api/v1`). `ref_postal_codes` berisi 82.835 baris.
- Belum: tampilan (layout A, isian kode pos, kalender, dokumen warisan) belum dilihat di browser setelah login; tulis objek Laravel ke MinIO belum diuji. `bootstrap/cache/packages.php` dan `services.php` milik root (belum menimbulkan masalah; pantau bila muncul 500).

**Update 2026-12-27: cek tampilan di browser (pemilik meminta "cek tampilannya di browser")**
- Dicek di app lokal `ac9a164` lewat browser pane, lebar desktop dan ponsel 375px, dengan akun uji baru (`uji.tampilan@household.test`, sandi di `storage/app/akun-uji-lokal.txt` yang gitignored; diverifikasi lewat tautan di Mailpit).
- **Lolos**: form buat rumah tangga berurutan Negara, Kode pos, wilayah; ketik `40115` mengisi Jawa Barat, Kota Bandung, Bandung Wetan, Citarum dan tersimpan; detail rumah tangga layout A (panel Ringkasan dan Aksi di samping pada desktop, satu kolom di ponsel); kalender bulan muat di 375px tanpa scroll horizontal, acara tampil sebagai titik; pengulangan tampil sebagai kalimat ("Setiap minggu pada Senin dan Rabu"); kategori dokumen berbahasa Indonesia (Identitas, Hukum, Keuangan, Medis, Warisan, Lainnya).
- **Temuan kecil**: subjek email verifikasi masih bahasa Inggris ("Verify your email address"); ubin Wilayah di panel Ringkasan memakai huruf besar tebal sehingga nama wilayah panjang jadi empat baris; konsol browser pane mencatat "An unknown error occurred when fetching the script" di tiap halaman (pendaftaran `/sw.js`, padahal berkasnya 200; **dugaan**: batasan browser pane, belum dicek di Chrome).
- **Belum diuji**: arah sebaliknya (pilih wilayah lalu pilih kode pos), unggah dokumen (jadi tulis ke MinIO tetap belum terbukti), baris undangan, dialog konfirmasi, ekspor.
- Data uji tertinggal di DB dev: akun uji, rumah tangga "Keluarga Uji Tampilan", acara "Senam pagi uji".

**Update 2026-12-27: PR 16, dua temuan tampilan diperbaiki (pemilik memutuskan "Perbaiki keduanya")**
- PR 16 (`fix/email-verifikasi-dan-ubin-wilayah`, merge `bf9692d`), CI PR dan CI `master` (run 52080078362) hijau.
- Email verifikasi: `VerifyEmail::toMailUsing` di `IdentityServiceProvider` dengan templat `identity::mail.verify-email`; subjek "Verifikasi alamat email Anda", seluruh isi berbahasa Indonesia. Tes baru `test_email_verifikasi_berbahasa_indonesia`. `APP_LOCALE` tetap `en` (**usulan asisten**: tidak diubah supaya pesan validasi dan format lain tidak ikut berubah).
- Ubin Ringkasan: selektor jadi `.stat dd.hh-stat-text` karena `.hh-stat-text` kalah spesifisitas dari `.stat dd`; Zona waktu dan Wilayah kini 1rem.
- Dilihat di browser pada app lokal (frontend di-build ulang, `optimize:clear`): email di Mailpit dan halaman Rumah tangga benar. Worker dan scheduler tidak di-restart setelah PR 16 (email verifikasi tidak lewat antrean).
- Error konsol `/sw.js` belum ditelusuri di Chrome.

**Update 2026-12-27: telusur error service worker (pemilik meminta cek di Chrome)**
- **Belum dicek di Chrome**: ekstensi Claude in Chrome tidak terhubung saat diminta.
- Bukti dari sisi server: `/sw.js` 200, `Content-Type: application/javascript`, `nosniff`, sintaks valid (`node --check`).
- Bukti dari browser pane (Chrome 156 tertanam di aplikasi Claude): `isSecureContext` true, `fetch('/sw.js')` 200, tetapi `navigator.serviceWorker.register('/sw.js')` gagal "An unknown error occurred when fetching the script" dan tidak ada registrasi. **Dugaan (belum terbukti)**: batasan browser pane terhadap pengambilan skrip service worker, bukan cacat aplikasi. Pembuktiannya tetap perlu Chrome biasa (DevTools > Application > Service workers).

## Tindak lanjut saat review
Gabungkan ke area Jaminan kualitas household (A-5-MB) sebagai standar "tes tidak memakai tanggal tetap di masa depan"; sisanya arsip (CI sudah hijau).
