# Memori awal Claude

> Panduan untuk Claude, di luar PARA dan graf.

## Inti
- **Dua tempat, dua fungsi.** Second brain (`knowledge/`) menyimpan pengetahuan proyek dan dibaca lewat graf. Memori Claude (`MEMORY.md` dan berkas di folder memorinya) menyimpan kebiasaan dan koreksi dari pemilik. Jangan menyalin isi proyek ke memori; jangan menyimpan kebiasaan pribadi di second brain.
- **Memori bersifat lokal.** Ia terikat ke mesin dan folder proyek, tidak ikut Git, dan tidak ikut paket kit. Karena itu kit menyediakan seed di sini, dan tiap mesin memasangnya sendiri.
- **Pasang hanya dengan persetujuan pemilik.** Bila memori proyek ini kosong, tawarkan; jangan memasang diam-diam.
- Seed berisi perilaku yang terbukti terlewat bila hanya mengandalkan CLAUDE.md: konvensi sebelum aksi, keluaran yang tidak boleh dipotong, dan konfirmasi per aksi.

## Cara memasang
1. Cari folder memori proyek ini (jalurnya disebut di instruksi memori sesi; biasanya `~/.claude/projects/<proyek>/memory/`).
2. Bila `MEMORY.md` belum ada, tawarkan tiga seed di bawah. Satu seed satu berkas dengan frontmatter `name`, `description`, `metadata.type`, dan satu baris indeks di `MEMORY.md` (`- [Judul](berkas.md) — satu baris pengait`).
3. Bila sudah ada memori serupa, perbarui, jangan gandakan.
4. Ubah seed bila pemilik punya aturan sendiri; ini titik awal, bukan hukum.

## Seed 1: feedback-cek-konvensi-sebelum-aksi.md
```markdown
---
name: feedback-cek-konvensi-sebelum-aksi
description: Sebelum aksi git atau aksi berefek samping lain, baca konvensi repo (git log, branch, docs/adr) dan catatan skillset sampai tuntas; jangan mengandalkan CLAUDE.md saja
metadata:
  type: feedback
---

Sebelum membuat branch, commit, push, atau aksi berefek samping lain, baca konvensi repo: `git log --oneline`, `git branch -a`, `docs/adr/`, CONTRIBUTING, dan catatan skillset yang sesuai di Peta skillset (tabel Pra-aksi).

**Why:** CLAUDE.md dan pagar izin hanya aktif bila sesi dibuka dari akar proyek, dan ADR di luar `knowledge/` tidak pernah muncul di pencarian graf. Konvensi yang sudah ada mudah terlewat.

**How to apply:** Mulai pekerjaan git dengan membaca konvensi repo, lalu ikuti penamaan branch dan format commit yang sudah ada. Bila belum ada, usulkan dan minta pemilik memilih.
```

## Seed 2: feedback-jangan-potong-keluaran-aturan.md
```markdown
---
name: feedback-jangan-potong-keluaran-aturan
description: Jangan memotong keluaran brain.py tanya atau read dengan head atau tail; bagian yang terpotong bisa memuat aturan penentu
metadata:
  type: feedback
---

Baca catatan aturan sampai tuntas. Jangan memotong keluaran `brain.py tanya` atau `read` dengan `head` atau `tail`; bila terlalu panjang, pakai `read NAMA --section BAGIAN`.

**Why:** Tabel penamaan branch ada di bawah keluaran yang terpotong, sehingga aturan yang menentukan tidak terbaca dan aksi dilanjutkan tanpa konvensi.

**How to apply:** Bila keluaran terasa panjang, pilih bagiannya, bukan memotongnya.
```

## Seed 3: feedback-konfirmasi-aksi-keluar.md
```markdown
---
name: feedback-konfirmasi-aksi-keluar
description: Commit, push, PR, hapus, dan kirim keluar masing-masing perlu konfirmasi sendiri; pesan commit tanpa atribusi Claude; identitas git kosong berarti tanya
metadata:
  type: feedback
---

Setiap commit, push, PR, penghapusan, dan pengiriman keluar dikonfirmasi pemilik tersendiri; persetujuan satu aksi tidak berlaku untuk aksi berikutnya. Pesan commit dan deskripsi PR tanpa atribusi Claude. Bila `git config user.name` atau `user.email` kosong, tanyakan pemilik dan jangan menyetel konfigurasi git sendiri.

**Why:** RULES H17 dan H18 mewajibkannya, dan pagar izin tidak selalu aktif.

**How to apply:** Tampilkan branch, ringkasan perubahan, pesan, dan tujuan sebelum meminta konfirmasi.
```

## Templat MEMORY.md
```markdown
- [Cek konvensi sebelum aksi](feedback-cek-konvensi-sebelum-aksi.md) — baca log, branch, docs/adr dan catatan skillset dulu
- [Jangan potong keluaran aturan](feedback-jangan-potong-keluaran-aturan.md) — baca catatan aturan utuh, pakai --section
- [Konfirmasi aksi keluar](feedback-konfirmasi-aksi-keluar.md) — tiap commit, push, PR, hapus; tanpa atribusi; identitas git kosong berarti tanya
```
