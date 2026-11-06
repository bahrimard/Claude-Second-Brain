---
node_id: met-git-skala-aset
node_para: resource
title: Git - monorepo, submodule, LFS, repo besar, dan aset biner
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-06
summary: Struktur repo dan skala: monorepo lawan polyrepo, submodule dan subtree, LFS untuk aset biner, clone parsial dan dangkal, ukuran dan pemeliharaan repo, aset video dan animasi, serta pembersihan dan migrasi.
part_of: [Git management]
relates: [Git - tata kelola repo peran branch protection dan akses, Git - keamanan repo - secret rantai pasok tanda tangan dan cadangan, Git - integrasi CI-CD tag rilis SemVer dan hotfix, Git - kebersihan riwayat merge rebase dan konflik, Video dan animasi - pipeline produksi peran QC dan revisi, Layering di dalam service dan pola antar-service]
---
## Inti
- **Struktur repo mengikuti struktur tim dan kebutuhan rilis**, bukan tren. Monorepo dan polyrepo sama-sama sah; yang salah adalah memilih tanpa konsekuensinya.
- **Git menyimpan teks dengan baik, biner dengan buruk.** Aset besar (video, animasi, model 3D, gambar sumber) memerlukan LFS atau penyimpanan khusus, bukan riwayat biasa.
- **Ukuran repo adalah utang**: klon lambat, CI mahal, riwayat membengkak. Pantau dan rawat.
- **Dependensi antar-repo dipin ke versi atau commit tertentu** dan diperiksa asalnya (H12).
- **Penulisan ulang riwayat untuk memangkas ukuran hanya atas perintah eksplisit pemilik** (H18) karena menyentuh riwayat bersama.
- **Perubahan struktur besar (migrasi, pemecahan, penggabungan repo) adalah keputusan arsitektur**: ADR berstatus usulan (H9, H10).

## Detail
### Monorepo lawan polyrepo
| Aspek | Monorepo | Polyrepo |
|---|---|---|
| Perubahan lintas modul | Satu MR atomik | Banyak MR terkoordinasi |
| Berbagi kode | Mudah | Lewat paket atau versi |
| Hak akses | Perlu kontrol per jalur (CODEOWNERS) | Per repo |
| Waktu CI | Perlu CI yang sadar perubahan (hanya yang terdampak) | Terisolasi per repo |
| Skala | Perlu alat dan disiplin (clone parsial, sparse checkout) | Ringan per repo, banyak repo untuk dikelola |
| Rilis | Bisa seragam atau per paket | Mandiri per repo |
| Konsistensi | Standar seragam mudah ditegakkan | Konvensi bisa menyimpang |
| Cocok untuk | Tim yang berbagi kode dan rilis erat | Layanan independen dengan tim terpisah ([[Layering di dalam service dan pola antar-service]]) |

Keputusan berdasarkan kebutuhan koordinasi, kemampuan CI, dan kebijakan akses; catat sebagai ADR.

### Submodule, subtree, dan paket
| Mekanisme | Cocok untuk | Perhatian |
|---|---|---|
| Submodule | Memakai repo lain pada commit tertentu | Mudah salah (lupa inisialisasi, pointer usang); dokumentasikan perintah klon rekursif dan pembaruan; pin ke commit |
| Subtree | Menyalin isi repo lain ke dalam repo ini dengan riwayat | Riwayat lebih besar; alur sinkron lebih rumit |
| Paket versi (npm, dan sejenis) | Berbagi pustaka dengan versi jelas | Pengelolaan rilis paket, SCA |
| Salin langsung | Hindari kecuali memang fork terkendali | Duplikasi dan divergensi |

Pilih paket versi bila memungkinkan; submodule hanya bila perlu kode sumber bersama pada commit tertentu.

### Aset biner dan LFS
| Hal | Praktik |
|---|---|
| Masalah | Setiap versi biner disimpan utuh; riwayat membengkak cepat |
| Git LFS | Menyimpan penunjuk di repo dan biner di penyimpanan LFS; atur pola berkas yang dilacak sebelum menambah aset |
| Alternatif | Penyimpanan objek atau sistem aset terpisah dengan referensi versi di repo |
| Kuota dan biaya | Periksa batas LFS platform dan biayanya |
| Berkas yang dihasilkan | Jangan di-commit (hasil build, render, cache); regenerasi dari sumber |
| Penguncian | Untuk biner yang tidak dapat digabung, pertimbangkan penguncian berkas atau pembagian kepemilikan |
| Pemilihan | Hanya aset sumber yang bernilai riwayat; ekspor final disimpan di rilis atau penyimpanan aset |

Untuk produksi video dan animasi: simpan naskah, storyboard, dan berkas proyek ringan di Git; aset berat dan render di penyimpanan aset atau LFS dengan penamaan baku ([[Video dan animasi - pipeline produksi peran QC dan revisi]]).

### Repo besar dan klon efisien
| Teknik | Kegunaan |
|---|---|
| Clone dangkal (`--depth`) | Mengambil riwayat terbatas untuk CI atau pembacaan cepat; tidak untuk bekerja dengan riwayat; menyiratkan `--single-branch` kecuali `--no-single-branch` diberikan |
| Clone parsial (`--filter`) | Mengambil biner atau objek besar sesuai kebutuhan |
| Sparse checkout | Hanya memeriksa sebagian direktori monorepo (`git sparse-checkout set`, bisa dimulai dengan `clone --sparse`); dokumentasi Git masih menandai perintah ini eksperimental, jadi perilakunya dapat berubah antarversi |
| Penggunaan cache CI | Mengurangi waktu klon dan instalasi |
| `git maintenance` atau `gc` | Merapikan objek dan mempercepat operasi; terjadwal |
| Pemantauan ukuran | Lacak ukuran repo dan berkas terbesar; alarm pada lonjakan |

### Membersihkan riwayat dan memangkas ukuran
1. Identifikasi penyebab (berkas besar, biner yang pernah di-commit, hasil build).
2. Putuskan apakah perlu menulis ulang riwayat; efeknya mengubah hash dan memutus semua klon dan fork.
3. Dengan **perintah eksplisit pemilik**: gunakan alat penulis ulang riwayat yang dianjurkan dokumentasi Git (mis. `filter-repo`, proyek terpisah di luar inti Git; `filter-branch` tidak dianjurkan), buat cadangan, koordinasi dengan tim, paksa dorong terkontrol, minta semua klon dibuat ulang, dan perbarui tautan serta tag ([[Git - keamanan repo - secret rantai pasok tanda tangan dan cadangan]]).
4. Tambahkan pencegahan: `.gitignore`, aturan LFS, pemindaian ukuran di CI.

### Migrasi dan penggabungan repo
Rencanakan pemetaan akses, branch, tag, isu, MR, dan integrasi CI ([[Git - tata kelola repo peran branch protection dan akses]]); latih di salinan; pertahankan riwayat bila perlu (subtree atau alat khusus); komunikasikan jendela dan dampak; arsipkan repo lama sebagai read-only dengan penunjuk ke yang baru. Catat di ADR.

### Pengarsipan
Repo yang tidak aktif diarsipkan (read-only) dengan README yang menyebut status dan penggantinya, serta cadangan sesuai kebijakan retensi.

### Anti-pattern
Meng-commit biner besar tanpa LFS; hasil build di repo; submodule tanpa pin dan dokumentasi; monorepo tanpa CI sadar perubahan atau kontrol akses; memangkas riwayat tanpa koordinasi; repo tak terawat tanpa pemilik; menyalin kode antar-repo sehingga menyimpang; ukuran repo tidak dipantau.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| Git LFS menggantikan berkas besar dengan penunjuk teks di Git dan menyimpan isinya di server jarak jauh | cocok | https://git-lfs.com/ |
| LFS mendukung penguncian berkas (`git lfs lock`) | cocok | https://github.com/git-lfs/git-lfs/blob/main/docs/man/git-lfs-lock.adoc |
| `clone --depth` (dangkal), `--filter` (parsial, mis. `blob:none`), `--sparse`, `--recurse-submodules` | cocok | https://git-scm.com/docs/git-clone |
| `git sparse-checkout` | dikoreksi (ditambahkan status eksperimental) | https://git-scm.com/docs/git-sparse-checkout |
| `git maintenance` menjalankan tugas pemeliharaan terjadwal (`start`, `run`, `register`); `gc` adalah salah satu tugasnya | cocok | https://git-scm.com/docs/git-maintenance |
| `git gc` merapikan dan memampatkan objek, dapat berjalan otomatis | cocok | https://git-scm.com/docs/git-gc |
| `filter-repo` dianjurkan menggantikan `filter-branch`; bukan bagian inti Git | dikoreksi ("resmi" diganti "dianjurkan dokumentasi Git, proyek terpisah") | https://git-scm.com/docs/git-filter-branch |
| Kuota dan biaya LFS per platform | tak terverifikasi (berubah menurut platform dan paket; cek dokumentasi platform yang dipakai) | https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-git-large-file-storage |

## Verifikasi (2026-11-05): belum
Tidak mengutip standar tertentu. Isinya praktik umum. Perlu keputusan pemilik: diterima sebagai praktik umum, atau dicek ke dokumentasi Git LFS dan submodule.
Status `verified` tetap belum sampai alasan ini tertutup.

## Verifikasi (2026-11-06): pembaruan
Pembaruan: Git LFS dan submodule (Pro Git bab 7.11) sudah cocok. Yang masih belum: konsep monorepo lawan polyrepo, subtree, clone dangkal, dan migrasi belum punya referensi.

## Verifikasi (2026-11-06)
Kriteria: klaim teknis yang bisa diperiksa dicocokkan ke dokumentasi resmi Git, Git LFS, dan GitHub. Konsep monorepo lawan polyrepo, subtree, dan migrasi adalah praktik umum dan tidak dikutip.

Didukung:
- Git LFS menyimpan penunjuk di repo dan isi biner di penyimpanan LFS; penguncian dengan git lfs lock. Sumber: git-lfs.com dan dokumentasi git-lfs-lock.
- git clone: --depth menyiratkan --single-branch kecuali --no-single-branch; --filter (mis. blob:none) untuk clone parsial; --sparse untuk sparse checkout.
- git sparse-checkout ditandai "THIS COMMAND IS EXPERIMENTAL" dalam dokumentasi Git.
- git maintenance dan git gc merapikan objek secara terjadwal; filter-repo dianjurkan dokumentasi Git menggantikan filter-branch.
- Kuota Git LFS di GitHub: jatah bandwidth dan storage per akun bergantung paket, pemakaian di atas jatah ditagih; batas ukuran per berkas juga bergantung paket. Jumlah pastinya tidak dikutip di sini.
- Repo yang diarsipkan menjadi read-only; kontributor hanya dapat fork atau star. Sumber: dokumentasi GitHub archiving.
- Submodule dipin ke commit (Pro Git, sudah tercatat di atas).

Praktik umum (tidak dikutip): monorepo lawan polyrepo, subtree (riwayat lebih besar, sinkronisasi lebih rumit), clone dangkal tidak untuk bekerja dengan riwayat, pola berkas di LFS sebelum menambah aset, berkas hasil build tidak di-commit, langkah migrasi.

Sumber:
- https://git-lfs.com/
- https://github.com/git-lfs/git-lfs/blob/main/docs/man/git-lfs-lock.adoc
- https://git-scm.com/docs/git-clone
- https://git-scm.com/docs/git-sparse-checkout
- https://git-scm.com/docs/git-maintenance
- https://git-scm.com/docs/git-gc
- https://git-scm.com/docs/git-filter-branch
- https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-git-large-file-storage
- https://docs.github.com/en/billing/managing-billing-for-git-large-file-storage/about-billing-for-git-large-file-storage
- https://docs.github.com/en/repositories/archiving-a-github-repository/archiving-repositories
- https://git-scm.com/book/en/v2
