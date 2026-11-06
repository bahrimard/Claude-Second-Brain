---
node_id: met-rekayasa-version-control
node_para: resource
title: Version control - branching, Conventional Commits, konfirmasi, dan konflik
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
summary: Aturan kolaborasi Git: strategi branching ditetapkan lewat ADR, Conventional Commits, tanpa atribusi Claude, konfirmasi wajib untuk commit, push, dan MR, pull di awal sesi, dan penanganan konflik dengan opsi.
part_of: [Git management]
relates: [Rekayasa sistem, Git - protokol asisten - konfirmasi awal sesi dan laporan konflik, Git - kebersihan riwayat merge rebase dan konflik, Git - perintah menurut tugas membatalkan dan memulihkan, Git - tata kelola repo peran branch protection dan akses, Git - integrasi CI-CD tag rilis SemVer dan hotfix, Programmer ahli - standar kode lintas bahasa, Secure SDLC - keamanan dalam siklus pengembangan, CI-CD dan manajemen rilis, Sistem analis - rantai dokumentasi, Strategi pengujian - piramida dan teknik desain tes]
---
## Inti
- **Strategi branching dan format commit ditetapkan sebelum kode pertama**, dicatat sebagai ADR (usulan sampai disetujui pemilik). Repo yang sudah punya strategi diikuti (RULES H17).
- **Conventional Commits.** Pesan dan deskripsi PR atau MR **tanpa atribusi Claude** atau asisten lain (tanpa Co-Authored-By atau "Generated with").
- **Commit, push, dan MR wajib dikonfirmasi pemilik tiap kali** (RULES H18); asisten tidak commit atau membuka MR sendiri.
- **Awal sesi: tarik perubahan terbaru** sebelum mengubah apa pun (RULES H19).
- **Konflik tidak diselesaikan diam-diam**: berhenti, beri opsi dengan rekomendasi pertama, tunggu pemilik. Berlaku juga saat pull, merge, rebase, atau push ditolak.
- **Tanpa force push, reset yang membuang perubahan, atau rebase branch bersama**, kecuali diperintah eksplisit pemilik.
- **Tanpa secret atau PII di commit** (RULES H11); pindai sebelum konfirmasi.

## Detail
### Protokol awal (repo baru atau baru dibuka)
| Pertanyaan | Jika belum diketahui |
|---|---|
| Apakah ini repo Git, remote dan branch default apa? | `git remote -v`, `git branch -a`, baca README dan CONTRIBUTING |
| Strategi branching yang berlaku? | Baca dokumen proyek dan riwayat branch; bila tidak ada, usulkan dan minta pemilik memilih (tabel di bawah) |
| Format commit yang berlaku? | Baca riwayat `git log`, konfigurasi commitlint; default Conventional Commits |
| Branch dilindungi dan wajib review? | Tanya; menentukan apakah push langsung mungkin |
| Strategi merge (merge commit, squash, rebase)? | Tanya atau baca pengaturan repo |
| Kebijakan penandatanganan commit dan penamaan tag? | Tanya |

### Memilih strategi branching (diusulkan sebagai ADR)
| Strategi | Cocok untuk | Ciri | Perhatian |
|---|---|---|---|
| **GitHub Flow** (main selalu siap rilis, branch fitur pendek, MR ke main) | Tim kecil sampai menengah, rilis sering, satu versi produksi | Sederhana, CI wajib | Perlu feature flag untuk fitur panjang |
| **Trunk-based** (commit kecil ke trunk atau branch sangat pendek) | Tim matang dengan CI dan flag kuat | Integrasi kontinu, konflik sedikit | Disiplin tinggi, tes otomatis kuat |
| **Git Flow** (main, develop, feature, release, hotfix) | Rilis berversi terjadwal, beberapa versi didukung | Struktur jelas untuk rilis | Beban dan konflik lebih besar; hindari bila tidak perlu |
| **Release branch** di atas GitHub Flow | Perlu patch versi lama | Branch rilis hanya untuk perbaikan | Cherry-pick terkelola |

Rekomendasi bawaan: **GitHub Flow** dengan branch pendek dan CI, kecuali ada kebutuhan rilis berversi ganda (maka Git Flow ringan atau release branch). Pemilik yang memutuskan; catat di ADR.

### Penamaan dan perlindungan branch
| Hal | Praktik |
|---|---|
| Penamaan | `jenis/ringkasan-singkat` memakai huruf kecil dan tanda hubung (mis. `feat/login-mfa`, `fix/timeout-koneksi`, `chore/upgrade-deps`); sertakan id tiket bila ada |
| Umur | Pendek: gabung dalam hitungan hari, bukan minggu |
| Ukuran | Satu tujuan per branch dan per MR; perubahan besar dipecah |
| Perlindungan | Branch utama dilindungi: tanpa push langsung, MR wajib, CI hijau, minimal satu reviewer, tanpa force push |
| Rebase atau merge dari utama | Sesuai strategi yang disepakati; jangan menulis ulang riwayat yang sudah dibagikan |
| Hapus branch | Setelah gabung, lokal boleh; penghapusan di remote perlu konfirmasi (H18) |

### Conventional Commits
Format: `jenis(lingkup opsional): deskripsi singkat`, baris kosong, isi opsional (apa dan mengapa), baris kosong, footer opsional.

| Jenis | Dipakai untuk |
|---|---|
| `feat` | Fitur baru bagi pengguna |
| `fix` | Perbaikan bug |
| `docs` | Dokumentasi saja |
| `style` | Format tanpa perubahan perilaku |
| `refactor` | Perubahan kode tanpa mengubah perilaku |
| `perf` | Peningkatan performa |
| `test` | Menambah atau memperbaiki tes |
| `build` | Sistem build atau dependensi |
| `ci` | Konfigurasi CI |
| `chore` | Pekerjaan pemeliharaan lain |
| `revert` | Membatalkan commit sebelumnya |

Spesifikasi Conventional Commits 1.0.0 hanya mendefinisikan `feat` (setara kenaikan minor SemVer), `fix` (patch), dan penanda perubahan merusak (`!` atau footer `BREAKING CHANGE`). Jenis lain di atas adalah **konvensi umum** (turunan pedoman Angular) yang boleh disesuaikan proyek; daftar jenis yang dipakai ditetapkan di ADR strategi.

Aturan:
1. **Deskripsi imperatif, huruf kecil di awal, tanpa titik, sekitar 72 karakter**; jelaskan "apa", isi menjelaskan "mengapa".
2. **Perubahan merusak** (breaking change): tanda `!` setelah jenis atau lingkup, dan footer `BREAKING CHANGE: penjelasan`.
3. **Satu commit satu perubahan logis** (atomik); jangan mencampur refactor dan perubahan perilaku (lihat [[Programmer ahli - standar kode lintas bahasa]]).
4. Rujuk tiket di footer (`Refs: #123`) bila ada. **Tidak ada atribusi Claude atau asisten, tidak ada baris "Generated with" atau Co-Authored-By.**
5. Bahasa pesan commit mengikuti kesepakatan proyek; konsisten.
6. Contoh: `feat(auth): tambah verifikasi MFA saat login`; `fix(api)!: ubah format error menjadi kode mesin` dengan footer `BREAKING CHANGE: field message diganti code`.

Penegakan otomatis (commitlint, hook commit-msg) hanya dipasang dengan persetujuan pemilik karena menambah dependensi (H12).

### Merge request (PR atau MR)
| Elemen | Isi |
|---|---|
| Judul | Mengikuti Conventional Commits |
| Deskripsi | Apa dan mengapa, dampak, cara menguji, risiko, rollback, tautan tiket; tanpa atribusi asisten |
| Isi | Satu tujuan, ukuran wajar, CI hijau, tidak ada secret, dokumentasi dan tes diperbarui |
| Review | Checklist review ([[Programmer ahli - standar kode lintas bahasa]]); perubahan keamanan melalui review keamanan ([[Secure SDLC - keamanan dalam siklus pengembangan]]) |
| Penggabungan | Sesuai strategi (squash untuk riwayat bersih, merge commit untuk menjaga konteks, rebase untuk riwayat linear); pesan akhir tetap Conventional Commits |
| Setelah gabung | Hapus branch bila sesuai kebijakan, perbarui tiket, siapkan rilis ([[CI-CD dan manajemen rilis]]) |

### Alur satu sesi kode
1. **Awal sesi**: `git status`, `git fetch`, lalu tarik perubahan ke branch kerja (`git pull`, mode sesuai strategi: fast-forward saja atau rebase). Laporkan apa yang masuk. Bila ada perubahan lokal belum di-commit, laporkan dulu; jangan stash atau buang diam-diam (H19).
2. **Pilih atau buat branch** sesuai penamaan; jangan bekerja langsung di branch dilindungi.
3. **Bekerja** dalam langkah kecil; jalankan lint dan tes (definisi selesai di [[Programmer ahli - standar kode lintas bahasa]]).
4. **Sebelum commit**: tampilkan ke pemilik daftar berkas, ringkasan diff, dan usulan pesan commit; **tunggu konfirmasi** (H18). Pindai secret.
5. **Sebelum push**: tampilkan branch, jumlah commit, tujuan remote; **tunggu konfirmasi**.
6. **Sebelum membuka MR**: tampilkan judul, deskripsi, branch sumber dan tujuan; **tunggu konfirmasi**. Penggabungan MR juga butuh konfirmasi.
7. **Akhir sesi**: catat hasil sebagai capture (H4, H6).

Konfirmasi dimintakan satu per satu; "ya" untuk commit tidak berlaku untuk push atau MR.

### Menangani konflik (wajib berhenti dan bertanya)
Berlaku untuk pull, merge, rebase, cherry-pick, dan push yang ditolak.

| Langkah | Isi |
|---|---|
| Berhenti | Jangan menyelesaikan, memaksa, atau menghentikan operasi dengan cara yang membuang pekerjaan |
| Laporkan | Operasi yang memicu, file berkonflik, jenis konflik (dua sisi mengubah baris sama, satu sisi hapus dan sisi lain ubah, lockfile, dll.), siapa dan commit apa di kedua sisi |
| Beri opsi | Daftar opsi, **rekomendasi terbaik di urutan pertama**, tiap opsi dengan dampak dan risiko |
| Tunggu | Pilihan pemilik; baru dieksekusi |
| Verifikasi | Setelah diselesaikan: build, lint, tes; tampilkan hasil sebelum commit (H18) |

Opsi umum yang ditawarkan, disesuaikan konteks:
1. **Selesaikan manual file per file** dengan menggabungkan kedua sisi (biasanya terbaik bila kedua perubahan sah); asisten mengusulkan hasil gabungan dan menunggu persetujuan.
2. **Ambil sisi lokal** atau **sisi remote** untuk file tertentu (hanya bila salah satunya jelas usang).
3. **Rebase branch kerja di atas branch tujuan** (riwayat linear), bila branch belum dibagikan.
4. **Merge branch tujuan ke branch kerja** (menjaga riwayat), bila branch sudah dibagikan.
5. **Batalkan operasi** (`abort`) dan kembali ke keadaan sebelumnya untuk dipikirkan ulang.
6. Konsultasi dengan pemilik perubahan lawan sebelum memutuskan.

Konflik pada lockfile atau berkas yang dihasilkan: jangan menggabung manual; regenerasi dari sumber setelah konflik pada berkas manifest diselesaikan, dan tunjukkan hasilnya.

### Push ditolak
Penyebab umum: remote sudah maju (non-fast-forward), branch dilindungi, atau hook menolak. Respons: **jangan force push.** Ambil perubahan remote (fetch), tampilkan selisih, tawarkan opsi (rebase atau merge, dengan rekomendasi), tunggu pilihan pemilik; bila muncul konflik, ikuti prosedur konflik di atas.

### Hal terlarang tanpa perintah eksplisit pemilik
Force push (termasuk `--force-with-lease` ke branch bersama), `reset --hard` yang membuang pekerjaan, rebase atau amend commit yang sudah di-push, menghapus branch remote, mengubah riwayat branch utama, melewati hook (`--no-verify`) atau penandatanganan, mengubah konfigurasi git global atau repo, dan membuat tag rilis atau merilis tanpa konfirmasi.

### Versi dan rilis
Penomoran **SemVer** (mayor untuk breaking, minor untuk fitur, patch untuk perbaikan) selaras dengan Conventional Commits; changelog dihasilkan dari commit. Tag rilis dan publikasi butuh konfirmasi (H18) dan mengikuti [[CI-CD dan manajemen rilis]].

### Anti-pattern
Commit atau push tanpa konfirmasi; atribusi alat di pesan commit; kerja langsung di branch utama; branch berumur berminggu-minggu; commit "wip" atau "fix lagi" tanpa makna; mencampur beberapa tujuan dalam satu MR; menyelesaikan konflik diam-diam atau mengambil satu sisi tanpa melihat; force push untuk "membereskan"; mulai bekerja tanpa pull; secret ikut ter-commit; melewati hook dengan `--no-verify`.

### Jejak verifikasi (2026-11-03)
Klaim Conventional Commits (hanya `feat` dan `fix` yang didefinisikan spesifikasi) sudah diverifikasi terpisah dan tidak diulang di sini.

| Klaim | Hasil | Sumber |
|---|---|---|
| SemVer: mayor untuk perubahan tak kompatibel, minor untuk fungsi baru kompatibel, patch untuk perbaikan bug kompatibel | cocok | https://semver.org/ |
| `--force-with-lease` adalah varian force push yang lebih aman; tetap termasuk force push yang dilarang tanpa perintah eksplisit (kebijakan proyek) | cocok untuk sifat teknisnya | https://git-scm.com/docs/git-push |
| `merge --abort` dan `rebase --abort` membatalkan operasi yang sedang berjalan | cocok | https://git-scm.com/docs/git-merge ; https://git-scm.com/docs/git-rebase |
| `pull` bawaan fast-forward saja bila tidak ada metode rekonsiliasi diberikan (relevan untuk "fast-forward saja atau rebase") | cocok | https://git-scm.com/docs/git-pull |
