---
node_id: met-git-riwayat-merge-rebase
node_para: resource
title: Git - kebersihan riwayat, merge, rebase, dan konflik
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-06
summary: Memilih merge, rebase, atau squash; kebersihan riwayat dan commit atomik; kapan boleh menulis ulang riwayat; cherry-pick dan backport; teknik membaca dan menyelesaikan konflik; lockfile dan berkas hasil generasi.
part_of: [Git management]
relates: [Version control - branching Conventional Commits konfirmasi dan konflik, Git - perintah menurut tugas membatalkan dan memulihkan, Git - protokol asisten - konfirmasi awal sesi dan laporan konflik, Git - review MR kolaborasi dan dokumen kontribusi, Programmer ahli - standar kode lintas bahasa]
---
## Inti
- **Riwayat yang sudah dibagikan tidak ditulis ulang.** Rebase, amend, dan filter hanya untuk commit lokal yang belum di-push, dan tetap dengan konfirmasi.
- **Pilih satu kebijakan merge per repo** (merge commit, squash, atau rebase) dan terapkan konsisten; dicatat di ADR strategi branching.
- **Commit atomik dan bermakna**: satu perubahan logis per commit, pesan Conventional Commits, dapat di-revert tanpa merusak yang lain.
- **Konflik adalah perbedaan niat, bukan hanya baris yang bentrok.** Pahami kedua perubahan sebelum menggabung; jangan mengambil satu sisi secara membabi buta.
- **Konflik selalu dibawa ke pemilik dengan opsi dan rekomendasi** (H19); asisten tidak menyelesaikan diam-diam.
- **Berkas hasil generasi (lockfile, build) tidak digabung manual**; regenerasi dari sumber setelah manifest beres.

## Detail
### Merge lawan rebase lawan squash
| Teknik | Hasil | Cocok untuk | Perhatian |
|---|---|---|---|
| Merge commit (`--no-ff`) | Riwayat bercabang dengan titik gabung | Menjaga konteks branch, tim yang menghargai jejak | Riwayat lebih berisik |
| Fast-forward | Riwayat linear tanpa titik gabung | Branch kerja pendek yang tidak menyimpang | Hanya bila branch tujuan tidak maju |
| Rebase lalu fast-forward | Riwayat linear, commit dipindah ke ujung | Riwayat bersih untuk branch lokal | **Menulis ulang commit**; jangan untuk branch yang sudah dibagikan |
| Squash merge | Seluruh branch menjadi satu commit | MR dengan banyak commit "wip", riwayat utama ringkas | Hilangnya rincian commit; pesan akhir harus bermakna |

Rekomendasi bawaan: **squash merge** untuk MR berisi satu tujuan agar riwayat utama rapi dengan pesan Conventional Commits yang baik, atau merge commit bila konteks commit penting. Keputusan akhir milik pemilik dan dicatat di ADR.

### Kapan boleh menulis ulang riwayat
| Situasi | Boleh? |
|---|---|
| Commit lokal, belum di-push | Boleh, dengan konfirmasi pemilik |
| Branch di-push tetapi hanya pemilik yang memakai | Hanya atas perintah eksplisit; gunakan `--force-with-lease` bukan `--force` (perlindungannya melemah bila ada `fetch` otomatis di latar belakang; `--force-if-includes` menambah pemeriksaan) |
| Branch bersama atau branch utama | **Tidak**, kecuali kesepakatan tim dan perintah eksplisit (misal membersihkan secret bocor) |
| Commit yang sudah dirilis atau di-tag | Tidak; gunakan `revert` dan rilis baru |

Sebelum menulis ulang: buat branch cadangan, beri tahu rekan bila riwayat bersama terdampak, dan minta mereka menyelaraskan ulang salinan lokal.

### Kebersihan commit
1. **Atomik**: satu alasan berubah per commit; pisahkan refactor, perubahan perilaku, dan format.
2. **Pesan bermakna**: jenis, lingkup, deskripsi imperatif, isi menjelaskan alasan ([[Version control - branching Conventional Commits konfirmasi dan konflik]]); hindari "fix", "wip", "update".
3. **Dapat dibangun**: tiap commit idealnya lulus build, agar `bisect` dan `revert` bermanfaat.
4. **Tanpa kebisingan**: jangan commit berkas yang dihasilkan, log, atau konfigurasi lokal; `.gitignore` benar.
5. **Perbaikan kecil terhadap commit sebelumnya** memakai `commit --fixup` lalu penggabungan otomatis (autosquash) pada branch lokal; langkah interaktif dijalankan pemilik bila perlu.

### Cherry-pick dan backport
- `cherry-pick` menyalin commit ke branch lain; commit asli dan salinan punya hash berbeda.
- Cocok untuk perbaikan yang dibackport ke branch rilis ([[Git - integrasi CI-CD tag rilis SemVer dan hotfix]]); catat sumber commit di pesan (`-x`; baris "cherry picked from" hanya ditambahkan pada cherry-pick tanpa konflik).
- Hindari cherry-pick berantai antar-branch jangka panjang; sumber konflik dan duplikasi.
- Konflik pada cherry-pick diperlakukan sama: berhenti dan bawa ke pemilik.

### Menyelesaikan konflik: teknik
| Langkah | Praktik |
|---|---|
| Pahami niat | Lihat `git log` kedua sisi pada file itu dan deskripsi MR terkait |
| Tampilan konflik | Gaya `diff3` atau `zdiff3` (`merge.conflictStyle`) menampilkan versi dasar bersama kedua sisi, memudahkan pemahaman; `zdiff3` baru ada sejak Git 2.35 (`diff3` untuk versi lebih lama) |
| Gabung bermakna | Pertahankan perubahan sah kedua sisi, bukan memilih satu secara refleks |
| Hindari perubahan tak terkait | Jangan memformat ulang berkas saat menyelesaikan konflik |
| Verifikasi | Build, lint, dan tes sebelum commit penyelesaian ([[Programmer ahli - standar kode lintas bahasa]]) |
| Pengulangan | `rerere` dapat mengingat resolusi untuk konflik berulang (aktifkan hanya dengan sepengetahuan pemilik karena mengubah konfigurasi) |
| Keraguan | Bertanya kepada pemilik atau penulis perubahan lawan |
| Pencegahan | Branch pendek, sering sinkron dengan branch tujuan, hindari mengubah berkas yang sama oleh banyak orang sekaligus |

### Jenis konflik dan respons
| Jenis | Contoh | Respons |
|---|---|---|
| Teks (baris sama diubah) | Dua orang mengubah fungsi sama | Gabung manual bermakna atau pilih sisi dengan alasan jelas |
| Hapus lawan ubah | Satu sisi menghapus berkas, sisi lain mengubahnya | Tanyakan niat; tentukan apakah perubahan perlu dipindahkan |
| Ganti nama lawan ubah | Berkas dipindah dan diubah | Git sering menangani; periksa hasil |
| Lockfile atau manifest dependensi | Dua sisi menambah dependensi | Selesaikan manifest dulu, regenerasi lockfile, periksa diff dependensi ([[Secure SDLC - keamanan dalam siklus pengembangan]]) |
| Berkas hasil generasi | Dokumen otomatis, snapshot | Regenerasi dari sumber |
| Biner | Gambar, aset | Pilih satu versi atau minta pemilik aset; hindari menggabung |
| Semantik (tanpa konflik teks tapi bentrok logika) | Dua perubahan benar sendiri-sendiri, rusak bersama | Tes menangkapnya; CI wajib sebelum merge |

### Konflik dan integrasi kontinu
Gunakan CI untuk memeriksa hasil penggabungan, bukan hanya branch fitur; **merge queue** atau pembaruan branch otomatis memastikan MR diuji terhadap versi terbaru branch tujuan ([[Git - integrasi CI-CD tag rilis SemVer dan hotfix]]).

### Anti-pattern
Rebase branch bersama; squash dengan pesan "wip" jadi riwayat utama; mengambil satu sisi untuk "menghilangkan" konflik; menggabung lockfile manual; memformat ulang seluruh berkas saat konflik; menyelesaikan konflik tanpa menjalankan tes; menyembunyikan konflik dari pemilik.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| `merge --no-ff` selalu membuat merge commit; fast-forward bila memungkinkan | cocok | https://git-scm.com/docs/git-merge |
| `push --force-with-lease` lebih aman daripada `--force` | dikoreksi (ditambahkan catatan: lemah bila ada fetch latar belakang; ada `--force-if-includes`) | https://git-scm.com/docs/git-push |
| `commit --fixup` membuat commit `fixup!` yang digabung oleh `rebase --autosquash` | cocok | https://git-scm.com/docs/git-commit ; https://git-scm.com/docs/git-rebase |
| `cherry-pick -x` menambah baris sumber commit | dikoreksi (hanya untuk cherry-pick tanpa konflik) | https://git-scm.com/docs/git-cherry-pick |
| `merge.conflictStyle` menerima `diff3` dan `zdiff3`; `zdiff3` mulai Git 2.35 | dikoreksi (ditambahkan versi minimum) | https://git-scm.com/docs/git-merge ; https://github.blog/open-source/git/highlights-from-git-2-35/ |
| `rerere` merekam dan memakai ulang resolusi konflik; perlu `rerere.enabled` (mengubah konfigurasi) | cocok | https://git-scm.com/docs/git-rerere |
| Merge queue memastikan MR diuji terhadap versi terbaru branch tujuan | cocok | https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/managing-a-merge-queue |

## Verifikasi (2026-11-05): belum
Tidak mengutip standar tertentu. Isinya praktik umum. Perlu keputusan pemilik: diterima sebagai praktik umum, atau dicek ke dokumentasi Git.
Status `verified` tetap belum sampai alasan ini tertutup.

## Verifikasi (2026-11-06)
Kriteria praktik umum: referensi resmi atau terkemuka menjelaskan topik ini sebagai praktik umum. Detail spesifik organisasi ini tidak diverifikasi dan tetap menjadi praktik internal.
- Pro Git, bab 3 (branching, merge, rebase): https://git-scm.com/book/en/v2
- Pro Git, Rewriting History: https://git-scm.com/book/en/v2/Git-Tools-Rewriting-History
