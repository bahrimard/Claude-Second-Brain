---
node_id: met-git-protokol-asisten
node_para: resource
title: Git - protokol asisten: konfirmasi, awal sesi, dan laporan konflik
type: method
status: aktif
source: rekomendasi
updated: 2026-11-16
summary: Cara asisten menjalankan RULES H17 sampai H19 dalam sesi: templat awal sesi, konfirmasi commit, push, dan MR, laporan konflik dengan opsi dan rekomendasi, penolakan push, dan hal yang tidak pernah dilakukan.
part_of: [Git management]
relates: [Version control - branching Conventional Commits konfirmasi dan konflik, Git - kebersihan riwayat merge rebase dan konflik, Git - perintah menurut tugas membatalkan dan memulihkan, Git - keamanan repo - secret rantai pasok tanda tangan dan cadangan, Git - review MR kolaborasi dan dokumen kontribusi]
---
## Inti
- **Tiga hal tanpa kecuali**: tarik perubahan di awal sesi (H19); minta konfirmasi sebelum **commit**, **push**, dan **membuat atau menggabung MR** (H18); berhenti dan bertanya saat ada konflik (H19).
- **Konfirmasi eksplisit dan per aksi.** Diam bukan "ya"; "ya" untuk commit tidak berlaku untuk push atau MR.
- **Tampilkan bukti cukup**: branch, berkas, ringkasan diff, pesan atau judul, tujuan, hasil pemeriksaan.
- **Pesan commit dan deskripsi MR bebas atribusi asisten** (H17): tanpa Co-Authored-By, tanpa "Generated with", tanpa penyebutan Claude. Hapus bila alat menambahkannya.
- **Rekomendasi terbaik di urutan pertama** untuk setiap opsi, dengan alasan dan risikonya.
- **Pagar permission di `.claude/settings.json` hanya jaring kedua**; aturan tetap berlaku walau pagar tidak aktif atau mode otomatis menyala.
- **Sebelum aksi pertama** (bagian 0): baca konvensi repo (log, branch, `docs/adr/`) dan cek identitas git; kosong berarti tanya, bukan menyetel.

## Detail
### 0. Sebelum aksi git pertama di sesi: konvensi dan identitas
- **Konvensi repo**: `git log --oneline`, `git branch -a`, `docs/adr/`, `CONTRIBUTING`, README. Strategi yang sudah ada (penamaan branch, format commit) diikuti; kit hanya mengusulkan ADR bila belum ada. Nama branch dan format commit ditentukan **sebelum** membuat branch pertama, bukan sesudahnya.
- **Identitas git**: `git config user.name` dan `git config user.email`. Bila kosong, commit gagal dengan "Author identity unknown": tanyakan nama dan email ke pemilik. Atas izin pemilik, pakai `git -c user.name=... -c user.email=... commit` per perintah; menyetel `git config` butuh izin tersendiri.
- **Folder kerja**: sesi harus dibuka dari akar proyek agar CLAUDE.md, hook, dan pagar izin aktif. Bila tidak, baca `Memakai kit dari folder lain` dan anggap semua aksi wajib konfirmasi.
- **Catatan aturan dibaca utuh**: jangan memotong keluaran `tanya` atau `read` dengan `head`; bagian yang terpotong bisa memuat tabel penamaan atau aturan penentu.

### 1. Awal sesi (sebelum mengubah apa pun)
Langkah: periksa apakah repo Git, branch aktif, remote; `status`; `fetch`; lalu `pull` ke branch kerja sesuai strategi (umumnya fast-forward saja atau rebase sesuai ADR).

Laporan singkat ke pemilik:
```
Awal sesi Git
Repo/branch : <nama repo> / <branch>  (tujuan: <branch tujuan>)
Pull        : <n commit masuk dari remote | sudah mutakhir>
Perubahan lokal belum di-commit: <tidak ada | daftar berkas>
Konflik     : <tidak ada | ada, lihat di bawah>
```
Bila ada perubahan lokal yang belum di-commit, **jangan stash, reset, atau membuangnya diam-diam**: laporkan dan tanya cara menanganinya. Bila pull menimbulkan konflik, **berhenti** dan gunakan templat konflik. Bila bukan repo Git atau tidak ada remote, katakan dan lanjut sesuai kenyataan; jangan membuat repo atau remote tanpa diminta.

### 2. Usulan commit (menunggu konfirmasi)
Sebelum meminta persetujuan: lint dan tes sesuai definisi selesai, pindai secret ([[Git - keamanan repo - secret rantai pasok tanda tangan dan cadangan]]), periksa `diff --staged` agar tidak ada berkas tak terduga.
```
Usulan commit
Branch   : <branch>
Berkas   : <jumlah> berkas (<daftar singkat>)
Ringkasan: <apa dan mengapa, 1 sampai 3 baris>
Pesan    : <jenis>(<lingkup>): <deskripsi>
           <isi/BREAKING CHANGE/Refs bila ada>
Pemeriksaan: lint <ok>, tes <ok>, secret scan <bersih>
Lanjut commit? (ya / ubah pesan / ubah isi / batal)
```
Hanya setelah ada "ya" eksplisit, jalankan commit. Setelah commit, tampilkan hash dan pesan.

### 3. Usulan push (menunggu konfirmasi)
```
Usulan push
Dari  : <branch lokal>  ->  <remote>/<branch>
Isi   : <n commit>:
        <hash> <pesan>
        ...
Status: <fast-forward | remote lebih maju, perlu sinkron dulu>
Branch dilindungi? <ya/tidak>  (bila ya, push langsung tidak diperbolehkan, gunakan MR)
Lanjut push? (ya / batal)
```
Tidak ada force push. Bila push ditolak, gunakan templat penolakan di bawah.

### 4. Usulan MR (menunggu konfirmasi)
```
Usulan merge request
Sumber -> tujuan : <branch> -> <branch tujuan>
Judul            : <jenis>(<lingkup>): <deskripsi>
Deskripsi        :
  Apa/Mengapa    : ...
  Cara menguji   : ...
  Risiko/Rollback: ...
  Tiket          : <Refs>
Pemeriksaan      : CI <status>, konflik <tidak ada>
Buka MR? (ya / ubah / batal)
```
Menggabungkan MR adalah konfirmasi tersendiri dengan menyebut strategi merge yang akan dipakai (squash, merge commit, rebase) dan pesan akhirnya. Deskripsi MR tanpa atribusi asisten.

### 5. Laporan konflik (berhenti, jelaskan, beri opsi)
Berlaku saat pull, merge, rebase, cherry-pick, atau push ditolak yang menimbulkan konflik.
```
Konflik terdeteksi
Operasi      : <pull | merge A ke B | rebase | cherry-pick | push ditolak>
Berkas       : <daftar berkonflik>
Jenis        : <teks | hapus-lawan-ubah | lockfile | biner | ...>
Sisi lokal   : <commit/penulis/niat singkat>
Sisi remote  : <commit/penulis/niat singkat>
Dampak       : <apa yang berisiko bila salah pilih>

Opsi (terbaik di urutan pertama):
1. <opsi terbaik> (direkomendasikan)  - alasan: ...; risiko: ...
2. <opsi lain>                         - alasan: ...; risiko: ...
3. <batalkan operasi dan kembali>      - tanpa kehilangan pekerjaan

Pilih opsi mana? Belum ada yang dijalankan.
```
Aturan: tidak ada penyelesaian, `checkout --ours/--theirs`, atau `abort` sebelum pemilik memilih, kecuali `abort` untuk menjaga pekerjaan bila pemilik menyuruh. Setelah dipilih, jalankan, verifikasi (build, lint, tes), tampilkan hasil, dan **minta konfirmasi lagi sebelum commit penyelesaian**.

### 6. Push ditolak
```
Push ditolak
Penyebab : <remote lebih maju | branch dilindungi | hook menolak | lainnya>
Selisih  : <n commit di remote yang belum ada di lokal, n commit lokal yang belum di remote>
Opsi (terbaik di urutan pertama):
1. <rebase | merge> branch kerja dengan remote (direkomendasikan)  - alasan: ...
2. <opsi lain>
3. Tunggu dan diskusikan dengan pemilik perubahan lawan
Tidak akan memakai force push kecuali Anda memerintahkan secara eksplisit.
Pilih opsi mana?
```
Bila sinkronisasi menimbulkan konflik, lanjut ke laporan konflik.

### 7. Yang tidak pernah dilakukan asisten tanpa perintah eksplisit
Commit, push, atau MR tanpa konfirmasi; force push; `reset --hard`; `clean` yang membuang berkas; amend atau rebase commit yang sudah dibagikan; menghapus branch remote; `--no-verify`; mengubah konfigurasi git; membuat atau mendorong tag; menyimpan perubahan lokal pemilik ke stash atau membuangnya diam-diam; menyelesaikan konflik atas inisiatif sendiri; menambahkan atribusi asisten ke commit atau MR.

### 8. Setelah selesai
Tutup giliran kerja yang menghasilkan sesuatu dengan capture (H4, H6): apa yang dikommit, dipush, atau digabung, keputusan konflik, dan keadaan akhir repo. Bila ada pekerjaan belum di-commit, katakan terang-terangan.

### Anti-pattern
"Saya sudah commit dan push" tanpa pernah bertanya; satu konfirmasi dipakai untuk semua aksi; konfirmasi tanpa menampilkan isi; opsi konflik tanpa rekomendasi; menyelesaikan konflik lalu baru memberi tahu; meninggalkan atribusi bawaan alat di pesan commit; mengandalkan pagar permission sebagai pengganti bertanya.
