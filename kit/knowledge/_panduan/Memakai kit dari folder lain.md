# Memakai kit dari folder lain

> Panduan untuk Claude dan pemilik, di luar PARA dan graf.

## Inti
- **CLAUDE.md, hook SessionStart dan Stop, dan pagar izin (`permissions.ask` untuk `git commit`, `push`, `merge`, `rebase`, `reset`, `tag`, serta `gh` dan `glab` untuk membuat atau menggabung PR dan MR) hanya aktif bila Claude Code dibuka dari akar proyek** yang berisi `CLAUDE.md` dan `.claude/` dari kit. Dari folder lain tidak satu pun termuat, dan Claude tidak diberi tahu bahwa ia kehilangan aturan.
- **Gejalanya**: Claude tidak menyapa dengan kode pemilik (H20), tidak menawarkan init, dan `git commit` atau `push` tidak memicu pertanyaan izin.
- **Pilihan terbaik**: buka Claude Code dari akar proyek.
- **Aturan RULES tetap berlaku walau pagar tidak aktif** (H18 dan catatan `Git - protokol asisten`). Yang hilang hanya pengaman teknisnya, bukan kewajibannya.

## Bila harus bekerja dari folder lain
Contoh: repo aplikasi terpisah dari folder second brain.
1. Buat `CLAUDE.md` di folder kerja itu berisi satu baris impor, dengan path nyata ke proyek kit:
   ```
   @/path/ke/proyek/knowledge/RULES.md
   ```
   Bila Claude Code meminta persetujuan untuk impor di luar folder, setujui sekali.
2. Salin blok `permissions.ask` dari `.claude/settings.json` kit ke `.claude/settings.json` folder kerja itu, supaya commit, push, merge, dan PR kembali meminta izin.
3. Untuk Windows, hook memakai `sh` dan `$CLAUDE_PROJECT_DIR`; bila tidak jalan, tidak apa-apa, hook hanya pelengkap.

Catatan: langkah ini belum diuji di sesi Claude Code nyata.

## Pegangan Claude bila terlanjur di folder lain
- Bila instruksi proyek (CLAUDE.md dan RULES) tidak ada di konteks, **jangan menganggap aturannya tidak ada.** Cari `knowledge/RULES.md` proyek terkait dan baca.
- Beri tahu pemilik bahwa pagar izin tidak aktif di sesi ini.
- Perlakukan semua aksi berefek samping (git, hapus, kirim keluar, ubah konfigurasi) sebagai wajib konfirmasi per aksi, dan baca konvensi repo (`git log`, `git branch -a`, `docs/adr/`) sebelum membuat branch atau commit.
