---
node_id: met-git-perintah-pemulihan
node_para: resource
title: Git - perintah menurut tugas, membatalkan, dan memulihkan
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-06
summary: Perintah Git menurut tugas, penggolongan aman lawan berbahaya, membatalkan perubahan (restore, revert, reset), memulihkan dengan reflog, bisect, stash, worktree, dan kesalahan umum. Berbahaya butuh konfirmasi.
part_of: [Git management]
relates: [Version control - branching Conventional Commits konfirmasi dan konflik, Git - kebersihan riwayat merge rebase dan konflik, Git - protokol asisten - konfirmasi awal sesi dan laporan konflik, Git - keamanan repo - secret rantai pasok tanda tangan dan cadangan, Programmer ahli - standar kode lintas bahasa]
---
## Inti
- **Tiga golongan perintah**: membaca (aman), mengubah lokal yang dapat dibatalkan (hati-hati), menulis ulang riwayat atau membuang pekerjaan (berbahaya). Yang terakhir dan semua yang menyentuh remote butuh konfirmasi pemilik (H18).
- **Periksa dulu, ubah kemudian**: `status`, `diff`, `log`.
- **Kesalahan lokal hampir selalu bisa dipulihkan selama commit pernah ada** (reflog). Pekerjaan yang tak pernah di-commit atau di-stash tidak bisa.
- **Membatalkan perubahan yang sudah dibagikan pakai `revert`**, bukan `reset` atau `amend`.
- **Jangan jalankan perintah yang tidak dipahami**; baca `git help` dan jelaskan dampaknya ke pemilik.
- Perintah interaktif (`rebase -i`, `add -p`) tidak dapat dijalankan asisten; pakai alternatif non-interaktif atau minta pemilik.

## Detail
### Penggolongan perintah
| Golongan | Contoh | Aturan |
|---|---|---|
| Membaca (aman) | `status`, `diff`, `log`, `show`, `blame`, `branch`, `remote -v`, `reflog`, `fetch` | Boleh kapan saja |
| Mengubah lokal, dapat dibatalkan | `add`, `restore --staged`, `switch`, `stash`, `branch` baru, `pull --ff-only` | Boleh sesuai tugas; jelaskan bila berdampak |
| Menulis commit | `commit` | **Butuh konfirmasi** (H18) |
| Menyentuh remote | `push`, buka atau gabung MR, `tag` yang dipublikasi, hapus branch remote | **Butuh konfirmasi** (H18) |
| Menulis ulang riwayat atau membuang pekerjaan | `reset --hard`, `commit --amend` (setelah push), `rebase` branch bersama, `push --force`, `filter-repo`, `clean -fd`, `checkout -- .` | **Dilarang tanpa perintah eksplisit pemilik** |
| Mengubah konfigurasi | `config`, hook, `--no-verify` | Hanya dengan perintah pemilik |

### Perintah menurut tugas
| Tugas | Perintah (ringkas) | Catatan |
|---|---|---|
| Melihat keadaan | `git status`, `git diff`, `git diff --staged`, `git log --oneline --graph` | Mulai dari sini |
| Berpindah branch | `git switch <branch>`, `git switch -c <baru>` | Pastikan pekerjaan aman dulu |
| Memasukkan ke staging | `git add <berkas>` | Hindari `add .` buta; periksa isinya agar secret tidak ikut |
| Menarik perubahan | `git fetch`, lalu `git pull --ff-only` atau sesuai strategi | Awal sesi (H19) |
| Mencari perubahan | `git log -S"teks"`, `git log -G"regex"`, `git blame -w`, `git log -- <jalur>` | Menelusuri asal baris |
| Membandingkan | `git diff A..B`, `git diff --stat`, `git range-diff` | Ringkas dahulu |
| Menyimpan sementara | `git stash push -m "pesan"`, `git stash list`, `git stash pop` | Beri nama; jangan stash diam-diam (H19) |
| Mengambil satu commit | `git cherry-pick <sha>` | Bisa berkonflik; ikuti prosedur konflik |
| Branch kerja paralel | `git worktree add <jalur> <branch>` | Tanpa mengganti branch aktif |
| Mencari commit yang memperkenalkan bug | `git bisect start`, `bad`, `good` | Otomatiskan dengan skrip tes bila bisa |

### Membatalkan dan memulihkan
| Situasi | Tindakan | Aman? |
|---|---|---|
| Berkas diubah, ingin kembali | `git restore <berkas>` | Membuang perubahan berkas itu; pastikan memang tidak dibutuhkan, konfirmasi bila ada keraguan |
| Berkas sudah di-add, ingin dilepas | `git restore --staged <berkas>` | Aman; perubahan tetap ada |
| Commit terakhir salah dan belum di-push | Tawarkan: `git commit --amend` atau `git reset --soft HEAD~1` | Ubah riwayat lokal; konfirmasi karena menyentuh commit |
| Commit salah sudah di-push atau dibagikan | `git revert <sha>` | Aman bagi riwayat bersama; commit baru, butuh konfirmasi |
| Salah branch saat commit | `git switch <benar>` lalu `git cherry-pick`, dan atur ulang branch lama | Butuh langkah hati-hati; tawarkan opsi |
| Hilang commit setelah `reset` atau rebase | `git reflog`, lalu `git switch -c pulih <sha>` | Pemulihan lokal; bekerja selama gc belum membersihkan |
| Cabang terhapus tak sengaja | `git reflog` atau `git branch pulih <sha>` | Sama |
| Berkas dihapus dari commit lama | `git restore --source=<sha> -- <berkas>` | Aman |
| Ingin membatalkan merge yang belum selesai | `git merge --abort` | Kembali ke sebelum merge; bila ada perubahan lokal belum di-commit saat merge dimulai, pemulihannya tidak selalu utuh, jadi amankan dulu |
| Ingin membatalkan rebase yang berjalan | `git rebase --abort` | Kembali ke sebelum rebase |
| Salah menambahkan secret ke commit | Hentikan dan ikuti [[Git - keamanan repo - secret rantai pasok tanda tangan dan cadangan]] | Cabut secret dulu |

Mode `reset`: `--soft` (memindahkan HEAD, perubahan tetap di staging), `--mixed` (default; perubahan tetap di direktori kerja, tidak di staging), `--hard` (membuang perubahan; berbahaya).

### Reflog sebagai jaring pengaman
Reflog mencatat setiap perpindahan HEAD dan branch di repo lokal selama periode tertentu (bawaan: entri 90 hari, dan 30 hari untuk yang sudah tak terjangkau dari ref mana pun; diatur `gc.reflogExpire` dan `gc.reflogExpireUnreachable`). Gunakan untuk menemukan posisi sebelum operasi yang salah. Reflog bersifat lokal (tidak ada di remote) dan tidak menyimpan perubahan yang tidak pernah di-commit atau di-stash. Sebelum operasi berisiko, buat **branch cadangan** (`git branch cadangan-<tanggal>`) agar titik kembali eksplisit.

### Stash dan worktree
- **Stash**: simpan pekerjaan sementara dengan pesan jelas; daftar dengan `stash list`; jangan membiarkan stash menumpuk tanpa nama. Secara bawaan stash hanya menyimpan berkas terlacak; berkas baru (untracked) tidak ikut kecuali memakai `-u`. Perubahan lokal pemilik tidak di-stash tanpa memberi tahu (H19).
- **Worktree**: bekerja di dua branch bersamaan tanpa stash atau pindah; bersihkan dengan `worktree remove` setelah selesai (menolak worktree yang kotor kecuali `--force`; satu branch tidak dapat di-checkout di dua worktree sekaligus secara bawaan).

### Bisect (mencari regresi)
Tentukan commit baik dan buruk, biarkan Git membagi dua riwayat; gunakan skrip tes otomatis bila mungkin. Hasilnya commit penyebab; selesaikan dengan `bisect reset`. Aman karena hanya memindahkan HEAD sementara; pastikan tidak ada perubahan lokal yang belum aman.

### Kesalahan umum
| Kesalahan | Akibat | Pencegahan |
|---|---|---|
| `add .` tanpa melihat | Secret atau berkas besar ter-commit | `status` dan `diff --staged` sebelum commit, `.gitignore` benar |
| `reset --hard` untuk "membereskan" | Pekerjaan hilang | Cadangan branch, konfirmasi |
| `amend` setelah push | Riwayat berbeda, konflik tim | `revert` sebagai gantinya |
| Bekerja di branch utama | Mengotori riwayat bersama | Selalu branch kerja |
| Lupa pull | Konflik lebih besar | Pull awal sesi (H19) |
| `--no-verify` | Melewati pemeriksaan | Dilarang tanpa perintah pemilik |
| Force push | Menimpa pekerjaan orang lain | Dilarang tanpa perintah eksplisit |

### Rujukan
Gunakan `git help <perintah>` dan dokumentasi resmi Git untuk detail dan opsi versi yang dipakai. Versi Git berbeda dalam perintah baru dan perilaku bawaan; periksa `git --version`.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| `git switch <branch>` dan `switch -c` ada dan berfungsi seperti dicatat | cocok | https://git-scm.com/docs/git-switch |
| `restore <berkas>` memulihkan dari indeks (membuang perubahan kerja); `restore --staged` hanya memengaruhi indeks; `restore --source=<sha>` | cocok | https://git-scm.com/docs/git-restore |
| Mode `reset`: `--soft` (HEAD pindah, indeks dan kerja tetap), `--mixed` default (indeks mengikuti, kerja tetap), `--hard` (menimpa kerja) | cocok | https://git-scm.com/docs/git-reset |
| `pull --ff-only` hanya memperbarui bila bisa fast-forward, gagal bila lokal menyimpang | cocok | https://git-scm.com/docs/git-pull |
| `revert` mencatat commit baru yang membalik efek commit lama | cocok | https://git-scm.com/docs/git-revert |
| Reflog lokal; kedaluwarsa bawaan 90 hari (terjangkau) dan 30 hari (tak terjangkau) | dikoreksi (ditambahkan angka bawaan) | https://git-scm.com/docs/git-reflog |
| `stash push -m`, `stash list`, `stash pop`; berkas untracked tidak ikut tanpa `-u` | dikoreksi (ditambahkan catatan `-u`) | https://git-scm.com/docs/git-stash |
| `worktree add <jalur> <branch>`; `worktree remove` menolak worktree kotor tanpa `--force`; branch yang sudah di-checkout di worktree lain ditolak | dikoreksi (ditambahkan batasan) | https://git-scm.com/docs/git-worktree |
| `bisect start/bad/good/reset`; `reset` mengembalikan ke commit sebelum bisect | cocok | https://git-scm.com/docs/git-bisect |
| `merge --abort` mengembalikan keadaan sebelum merge | dikoreksi (tidak selalu utuh bila ada perubahan lokal belum di-commit) | https://git-scm.com/docs/git-merge |
| `rebase --abort` membatalkan rebase dan mengembalikan HEAD | cocok | https://git-scm.com/docs/git-rebase |
| `git log -S` dan `-G`, `--oneline --graph`; `blame -w`; `range-diff` membandingkan dua rentang commit | cocok | https://git-scm.com/docs/git-log ; https://git-scm.com/docs/git-blame ; https://git-scm.com/docs/git-range-diff |
| `git gc` merapikan repo dan dapat berjalan otomatis; `git fsck` memeriksa konektivitas dan validitas objek | cocok | https://git-scm.com/docs/git-gc ; https://git-scm.com/docs/git-fsck |
| `cherry-pick <sha>` menerapkan perubahan commit dan mencatat commit baru | cocok | https://git-scm.com/docs/git-cherry-pick |

## Verifikasi (2026-11-05): belum
Tidak mengutip standar tertentu. Isinya praktik umum. Perlu keputusan pemilik: diterima sebagai praktik umum, atau dicek ke dokumentasi Git.
Status `verified` tetap belum sampai alasan ini tertutup.

## Verifikasi (2026-11-06)
Kriteria praktik umum: referensi resmi atau terkemuka menjelaskan topik ini sebagai praktik umum. Detail spesifik organisasi ini tidak diverifikasi dan tetap menjadi praktik internal.
- Pro Git, bab 7 (stashing, reset, rewriting history): https://git-scm.com/book/en/v2
