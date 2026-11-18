---
node_id: 2026-11-18-perbaikan-tampilan-ui-household
node_para: inbox
title: Capture, perbaikan tampilan UI household
type: capture
status: mentah
source: hasil
updated: 2026-11-18
summary: UI household dibenahi (view-first, popup ubah data, konfirmasi aksi mencabut, halaman Keluarga ringkasan) dan akar 500 ganti peran ditemukan; branch feat/ui-modernisasi, PR 3 merged.
relates: [Frontend dan UI-UX, UI - desain visual design token dan design system, 2026-11-18 Antrean perbaikan household]
---
#tampilan #viewfirst #wcag #peran
## Inti
- **Pemilik memutuskan** (2026-11-18): pakai skill `modern-web-guidance`; seluruh halaman dibenahi (layout, template, form); **tampilan hanya-baca lebih dulu, ubah data lewat tombol** (popup atau halaman edit); ubah peran anggota lewat **popup**, bukan pilihan di baris; **setiap aksi keluar, hapus, cabut, lepas wajib konfirmasi**; halaman Keluarga menjadi ringkasan (deskripsi, susunan anggota, angka seperti dashboard); setelah selesai commit, push, dan merge ke branch dasar masing-masing repo, tanpa pertanyaan lagi (pemilik tidur).
- **Akar masalah 500 saat ganti peran (hasil, direproduksi di runtime)**: `storage/logs/laravel.log` dimiliki root (dibuat oleh perintah `docker compose exec` sebagai root) sehingga php-fpm tidak bisa menulis. `DomainRuleViolation` (mis. "Hanya pemilik yang boleh mengubah peran pemilik", dipicu Admin atau pemilik yang menurunkan dirinya lalu naik lagi) ikut dicatat ke log, jadi gagal menulis log berubah menjadi 500. Anggota yang sudah turun ke Anggota mendapat 403 mentah (tidak punya izin kelola). Perbaikan: `dontReport(DomainRuleViolation)`, izin berkas log 0666 di `config/logging.php`, halaman 403 yang ramah, dan UI tidak lagi menawarkan aksi yang pasti ditolak.
- **Pelajaran DevOps**: jalankan perintah artisan sebagai pengguna yang sama dengan php-fpm, atau pastikan izin berkas log longgar; kegagalan log tidak boleh menjatuhkan request.
- **Temuan teknis tersembunyi**: atribut `class` pada `x-ui.input/select/textarea` jatuh ke `<input>`, bukan pembungkusnya (prop `wrap` ditambahkan); `id` input selalu dari `name` sehingga ID kembar di halaman dengan beberapa form (prop `id` ditambahkan); urutan anggota tanpa ORDER BY bergeser tiap UPDATE (kini diurut peran lalu nama); `margin: auto` dialog tertimpa reset Tailwind dan `space-y-*`.
- **Keputusan Git (asisten, perlu ditinjau)**: repo aplikasi `bahrimard/household` base-nya `master` (bukan `main`) dan menerima PR; repo brain `bahrimard/Claude-Second-Brain` punya `main` berupa starter bersih, jadi branch `feat/household-second-brain` (berisi PRD dan data proyek) **tidak digabung ke `main`**, cukup di-commit dan di-push ke branchnya.

## Mentah
**Fitur dan perubahan (repo aplikasi, branch `feat/ui-modernisasi`)**
- Komponen baru: `x-ui.icon`, `x-ui.dialog` (native `<dialog>`, `closedby="any"`, Esc, fokus dikembalikan), `x-ui.confirm`; skrip `dialog.js` (fallback Invoker Commands dan `closedby`, buka ulang dialog saat validasi gagal), `confirm.js` (dialog konfirmasi global untuk form DELETE, `btn-danger`, label Hapus/Cabut/Keluarkan/Putuskan/Nonaktifkan, dan `onsubmit=confirm()` lama), `table-scroll.js` (tabel dibungkus region gulir bernama).
- Rumah tangga: ringkasan, anggota dengan badge peran dan tombol ikon, popup "Ubah peran" (kartu pilihan, Simpan nonaktif sampai berubah, Pemilik dinonaktifkan untuk non-pemilik), popup Undang dan Akun anak, kartu Detail hanya-baca, halaman `/household/edit` untuk ubah data.
- Keluarga: `/family` jadi ringkasan (4 angka, tentang keluarga, susunan anggota, daftar semua orang); profil person hanya-baca `/family/persons/{id}` (relasi langsung, tombol Ubah data dan Lihat pohon, privasi tetap lewat `FamilyAccess`); form person per bagian; Dashboard menaut ke keduanya.
- Popup Ubah data menggantikan form langsung di: Aset, Dokumen warisan, Galeri; Bagan akun memakai satu popup bersama (bukan baris yang membuka form per akun).
- Layout: kepala halaman (subjudul, aksi, tautan kembali), `404/403`: halaman 403 ramah. Banner error aturan bisnis tampil sebagai satu pesan.
- Tes baru: `MemberRoleChangeTest` (bolak-balik peran, admin menunjuk pemilik, pemilik menurunkan diri, anggota biasa), `ViewFirstPagesTest`; `HouseholdRegionTest` disesuaikan ke `/household/edit`.

**Verifikasi**
- Reproduksi runtime sebelum perbaikan: Admin ke Pemilik = 500, Anggota ke Admin atau Pemilik = 403. Sesudah perbaikan, dengan berkas log sengaja dibuat tidak bisa ditulis, pelanggaran aturan tampil sebagai pesan (200).
- Audit otomatis 56 rute GET di 375px: tanpa overflow horizontal, tanpa ID kembar, semua input berlabel, semua tombol dan tautan bernama, satu `h1` per halaman (kecuali `/location/family-data`, respons parsial AJAX). Dua temuan ID kembar di halaman akun diperbaiki.
- Pint bersih, PHPStan 0 error, `php artisan test` penuh: 1090 lulus (10686 asersi). Audit ulang akhir 55 rute di 375px: semuanya bersih.
- **Rilis**: 4 commit Conventional (`b395bfb` fix logging, `6869b46` komponen dasar, `e2dc230` rumah tangga dan keluarga, `6752abe` popup ubah data) di branch `feat/ui-modernisasi`, di-push, PR `bahrimard/household#3` ke `master`, di-merge (commit merge `c7f732d`). CI GitHub berjalan saat merge dan kemudian hijau (run PR dan run `master` sama-sama sukses, dicek 2026-11-18).
- **Batas (jujur)**: akun uji tidak punya data, jadi tabel dan daftar berisi pada banyak modul belum diperiksa visual; kontras warna tidak diukur otomatis (token lama sudah terdokumentasi AA); jalur tulis popup baru hanya diuji di Bagan akun, peran, dan konfirmasi (browser), sisanya lewat tes dan inspeksi markup.
- **Pelajaran lanjutan (hasil)**: perintah artisan dan tes lewat `docker compose exec` berjalan sebagai root, sehingga `storage/framework/views` dan log dimiliki root dan halaman web 500 (`touch(): Utime failed`, `laravel.log could not be opened`). Izin 0666 hanya menolong log; `touch()` dengan waktu eksplisit butuh pemilik. Pakai `docker compose exec -u www-data app ...`; setelah terlanjur: `chown -R www-data:www-data storage bootstrap/cache` dan `chmod -R a+rwX`. Terjadi dua kali pada 2026-11-18 dan sudah diperbaiki di lingkungan lokal; `CLAUDE.md` repo aplikasi masih menyarankan perintah sebagai root (belum diubah, perlu PR).
- **Desain halaman Rumah tangga, menunggu keputusan pemilik**: tiga opsi layout sudah diajukan (A profil dengan panel samping, B kartu anggota dan ringkasan angka, C tab). Rekomendasi asisten: A untuk pemakaian sehari-hari, C bila banyak anggota atau dominan lewat HP. Belum ada pilihan dan belum ada kode; `show.blade.php` saat ini tetap versi yang sudah di-merge.

## Tindak lanjut saat review
Tinjau tampilan di peramban (terutama halaman modul dengan data). Pindahkan pola `.form-grid`, `.rows`, `.detail-list`, `x-ui.dialog`, dan `confirm.js` ke catatan standar UI di area. Putuskan apakah repo brain perlu base branch tersendiri selain `main` starter.
