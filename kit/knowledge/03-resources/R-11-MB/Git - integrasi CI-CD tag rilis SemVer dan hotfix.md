---
node_id: met-git-ci-rilis
node_para: resource
title: Git - integrasi CI/CD, tag, rilis, SemVer, dan hotfix
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-06
summary: Menghubungkan Git ke CI/CD: pemicu dan status check, merge queue, tag dan rilis, SemVer dan changelog dari Conventional Commits, release branch dan hotfix, promosi antar-lingkungan, serta rollback.
part_of: [Git management]
relates: [CI-CD dan manajemen rilis, Version control - branching Conventional Commits konfirmasi dan konflik, Git - tata kelola repo peran branch protection dan akses, Git - kebersihan riwayat merge rebase dan konflik, Secure SDLC - keamanan dalam siklus pengembangan, DBA - perubahan skema migrasi data dan upgrade versi]
---
## Inti
- **Git adalah sumber kebenaran untuk apa yang dirilis**: setiap rilis berasal dari commit atau tag yang dapat ditelusuri, dibangun oleh pipeline yang sama.
- **CI memeriksa setiap MR** (build, lint, tes, pemindaian keamanan) dan hasilnya menjadi status check wajib sebelum merge ([[Git - tata kelola repo peran branch protection dan akses]]).
- **Rilis memakai tag bertanda** dan SemVer; changelog dihasilkan dari Conventional Commits.
- **Membuat tag rilis, merilis, dan publikasi butuh konfirmasi pemilik** (H18).
- **Perubahan yang sama dipromosikan antar-lingkungan**, bukan dibangun ulang berbeda di tiap lingkungan.
- **Rollback direncanakan**: tahu cara kembali ke rilis sebelumnya dan apa dampaknya pada data ([[DBA - perubahan skema migrasi data dan upgrade versi]]).
- Detail pipeline dan rilis ada di [[CI-CD dan manajemen rilis]]; catatan ini menjembatani Git dan pipeline.

## Detail
### Pemicu dan status check
| Peristiwa Git | Aksi CI umum |
|---|---|
| Push ke branch kerja | Pemeriksaan cepat (lint, tes unit) |
| Pembukaan atau pembaruan MR | Pipeline penuh (build, tes, pemindaian SAST, SCA, secret scan) |
| Gabung ke branch utama | Bangun artefak, tes lanjutan, deploy ke lingkungan awal |
| Tag rilis | Bangun artefak rilis bertanda, publikasi, deploy terkontrol |
| Terjadwal | Pemindaian ketergantungan, tes malam |

Pipeline didefinisikan sebagai kode di repo dan ditinjau lewat MR. Rahasia pipeline disimpan di pengelola rahasia, tidak di repo (H11). MR dari fork tidak mendapat akses rahasia ([[Git - tata kelola repo peran branch protection dan akses]]). Itu perilaku bawaan: di GitHub rahasia tidak diteruskan ke workflow dari fork (kecuali `GITHUB_TOKEN`), dan di GitLab pipeline MR fork berjalan di proyek fork. Pemicu berhak istimewa (di GitHub `pull_request_target` dan `workflow_run`; di GitLab menjalankan pipeline MR fork di proyek induk) dapat membuka rahasia bagi kode tak tepercaya, jadi jangan memeriksa kode fork di dalamnya dan tinjau perubahan dulu.

### Merge queue dan branch yang mutakhir
Agar hasil penggabungan teruji, gunakan **merge queue** atau wajibkan branch diperbarui terhadap branch tujuan sebelum merge. Ini mencegah bentrok semantik yang tidak terlihat sebagai konflik teks ([[Git - kebersihan riwayat merge rebase dan konflik]]). Di GitHub, merge queue diaktifkan lewat aturan branch atau ruleset ("Require merge queue") dan workflow CI wajib memakai pemicu `merge_group`, kalau tidak status check tidak berjalan di antrean; padanannya di GitLab bernama merge train (tier Premium dan Ultimate).

### Tag dan rilis
| Hal | Praktik |
|---|---|
| Jenis tag | Anotasi (`tag -a`) untuk rilis; berisi pesan dan penulis; bertanda tangan (`-s`) bila kebijakan menuntut |
| Penamaan | `v` diikuti SemVer, mis. `v1.4.2`; konsisten (awalan `v` hanyalah label tag, bukan bagian SemVer) |
| Dibuat dari | Commit di branch utama (atau branch rilis) yang sudah lulus CI |
| Tidak diubah | Tag rilis tidak dipindah atau dihapus setelah dipublikasikan; koreksi lewat rilis baru |
| Catatan rilis | Dihasilkan dari commit, ditinjau manusia; menyebut perubahan merusak dan migrasi |
| Artefak | Dibangun sekali oleh pipeline, bertanda, dengan SBOM bila kebijakan menuntut ([[Secure SDLC - keamanan dalam siklus pengembangan]]) |
| Konfirmasi | Pembuatan dan dorongan tag rilis menunggu persetujuan pemilik (H18) |

### SemVer dan changelog dari Conventional Commits
| Perubahan | Kenaikan versi |
|---|---|
| `fix` | Patch (x.y.Z) |
| `feat` | Minor (x.Y.0) |
| Perubahan merusak (`!` atau `BREAKING CHANGE`) | Mayor (X.0.0) |
| `docs`, `chore`, `test`, `ci`, `style`, `refactor` | Biasanya tanpa rilis, atau patch sesuai kebijakan |

Changelog dikelompokkan menurut jenis (Fitur, Perbaikan, Perubahan merusak) dari riwayat commit. Pemilik menyetujui isi sebelum rilis. Versi pra-rilis (alpha, beta, rc) untuk uji; menurut SemVer 2.0 ditulis dengan tanda hubung setelah patch (mis. `1.0.0-rc.1`) dan berpresedensi lebih rendah daripada versi normalnya. Kenaikan mayor mengembalikan minor dan patch ke 0, minor mengembalikan patch ke 0, dan versi `0.y.z` untuk pengembangan awal tanpa jaminan stabilitas.

### Release branch dan hotfix
| Skenario | Alur |
|---|---|
| Rilis reguler (GitHub Flow) | Gabung ke utama lalu tag; lingkungan diperbarui lewat pipeline |
| Beberapa versi didukung | Branch rilis per versi (`release/1.x`); perbaikan dibackport lewat cherry-pick ([[Git - kebersihan riwayat merge rebase dan konflik]]) |
| Hotfix produksi | Branch dari tag atau branch rilis yang berjalan, perbaikan minimal, review, tes, tag patch, lalu gabungkan kembali ke utama agar tidak hilang |
| Perbaikan darurat | Jalur cepat tetap melewati CI dan tetap dikonfirmasi pemilik; ditinjau setelahnya ([[DBA - perubahan skema migrasi data dan upgrade versi]] untuk perubahan data) |

### Promosi antar-lingkungan
Artefak yang sama dipromosikan dari pengembangan ke uji ke produksi; perbedaan hanya pada konfigurasi (dari luar repo atau pengelola rahasia). Catat versi yang berjalan di tiap lingkungan dan hubungkan dengan tag. Persetujuan produksi mengikuti proses perubahan.

### Feature flag dan rilis bertahap
Fitur belum siap disembunyikan di balik flag agar branch tetap pendek dan trunk selalu siap rilis; flag dihapus setelah stabil. Rilis bertahap (canary, persentase) dan rollback cepat mengurangi risiko ([[CI-CD dan manajemen rilis]]).

### Rollback
| Pendekatan | Kapan |
|---|---|
| Deploy ulang rilis sebelumnya (tag lama) | Perubahan hanya kode, kompatibel |
| `revert` commit lalu rilis patch | Perlu perbaikan di riwayat |
| Flag dimatikan | Fitur di balik flag |
| Pemulihan data | Bila migrasi merusak; rencanakan dengan DBA ([[DBA - perubahan skema migrasi data dan upgrade versi]], H16) |

Jangan menghapus tag atau menulis ulang riwayat utama untuk "membatalkan" rilis.

### Metadata dan jejak
Hubungkan MR ke tiket, pesan commit ke tiket (`Refs:`), dan rilis ke daftar MR; jejak ini mempercepat audit dan analisis insiden.

### Anti-pattern
Rilis dari komputer lokal; membangun ulang artefak berbeda tiap lingkungan; tag dipindahkan atau dihapus; tag tanpa CI hijau; hotfix tidak digabung balik; changelog ditulis manual tanpa sumber; rahasia di pipeline yang terbaca fork; merge tanpa memeriksa hasil gabungan.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| Aturan SemVer 2.0: patch untuk perbaikan bug kompatibel, minor untuk fungsi baru kompatibel, mayor untuk perubahan tak kompatibel pada API publik | cocok | https://semver.org/ |
| Reset angka bawah saat kenaikan; pra-rilis berpresedensi lebih rendah; 0.y.z untuk pengembangan awal; "v1.2.3" bukan versi semantik | cocok (detail ditambahkan) | https://semver.org/ |
| Tag anotasi (`tag -a`) dan bertanda tangan (`-s`); tag yang sudah dipublikasi jangan dipindah | cocok | https://git-scm.com/docs/git-tag |
| Merge queue (GitHub): lewat branch protection atau ruleset; workflow wajib memakai `merge_group` | dikoreksi (ditambahkan syarat pemicu) | https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/managing-a-merge-queue |
| Padanan GitLab: merge train | cocok (ditambahkan) | https://docs.gitlab.com/ci/pipelines/merge_trains/ |
| MR/PR dari fork tidak mendapat rahasia | dikoreksi (bawaan platform; pemicu berhak istimewa dapat membukanya) | https://docs.github.com/en/actions/security-for-github-actions/security-guides/using-secrets-in-github-actions ; https://docs.github.com/en/actions/reference/security/secure-use ; https://docs.gitlab.com/ci/pipelines/merge_request_pipelines/ |
| Peta jenis commit ke kenaikan versi (`feat` minor, `fix` patch, breaking mayor) dan jenis lain "tanpa rilis atau patch" | tak terverifikasi untuk jenis selain `feat`/`fix`/breaking (kebijakan tim, bukan spesifikasi); `feat`/`fix`/breaking sudah diverifikasi terpisah | https://www.conventionalcommits.org/en/v1.0.0/ |

## Verifikasi (2026-11-05): belum
Tidak mengutip standar tertentu. Isinya praktik umum. SemVer dan Conventional Commits belum dirujuk ke spesifikasinya. Perlu keputusan pemilik.
Status `verified` tetap belum sampai alasan ini tertutup.

## Verifikasi (2026-11-06)
Kriteria praktik umum: referensi resmi atau terkemuka menjelaskan topik ini sebagai praktik umum. Detail spesifik organisasi ini tidak diverifikasi dan tetap menjadi praktik internal.
- Semantic Versioning 2.0.0: https://semver.org/spec/v2.0.0.md
- Conventional Commits 1.0.0: https://conventionalcommits.org/en/v1.0.0
- Google SRE, bab 8 Release Engineering (hermetic build, push on green): https://sre.google/sre-book/release-engineering/
