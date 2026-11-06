---
node_id: met-git-tata-kelola-akses
node_para: resource
title: Git - tata kelola repo, peran, branch protection, dan akses
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-05
summary: Mengelola repo sebagai aset tim: struktur organisasi, peran hak minimal, branch protection, CODEOWNERS, persetujuan wajib, penandatanganan, token dan kunci, akun layanan, audit, dan siklus hidup repo.
part_of: [Git management]
relates: [Version control - branching Conventional Commits konfirmasi dan konflik, Git - keamanan repo - secret rantai pasok tanda tangan dan cadangan, Git - review MR kolaborasi dan dokumen kontribusi, Git - integrasi CI-CD tag rilis SemVer dan hotfix, Secure SDLC - keamanan dalam siklus pengembangan, Backend - autentikasi otorisasi secret dan akses layanan, ISO 27001 2022 Annex A kontrol]
---
## Inti
- **Akses ke repo mengikuti hak minimal**: tiap orang dan layanan hanya mendapat yang dibutuhkan, lewat peran dan tim, bukan akses perorangan ad hoc.
- **Branch utama dilindungi**: tanpa push langsung, MR wajib, status check wajib hijau, review wajib, tanpa force push dan penghapusan.
- **Kepemilikan kode jelas** (CODEOWNERS): perubahan di area sensitif memerlukan persetujuan pemiliknya.
- **Autentikasi kuat**: SSO dan MFA untuk akun manusia; token berumur pendek dan berlingkup sempit untuk otomasi.
- **Semua aksi administratif tercatat** (audit log) dan ditinjau berkala.
- **Aturan tata kelola dicatat sebagai ADR** dan diterapkan lewat konfigurasi platform, bukan kesepakatan lisan.
- Fitur dan istilah berbeda antarplatform (GitHub, GitLab, Bitbucket, Gitea, dan lain-lain); **verifikasi ke dokumentasi platform yang dipakai**.

## Detail
### Struktur dan penamaan
| Hal | Praktik |
|---|---|
| Organisasi atau grup | Dikelompokkan menurut produk atau tim; pemilik jelas |
| Repo | Satu tujuan per repo (atau monorepo yang disengaja, lihat [[Git - monorepo submodule LFS repo besar dan aset biner]]); README, lisensi bila perlu, CONTRIBUTING, aturan keamanan (SECURITY) |
| Penamaan | Konsisten dan deskriptif, tanpa informasi sensitif |
| Templat | Repo templat untuk proyek baru dengan konfigurasi baku (CI, aturan branch, templat MR, .gitignore) |
| Siklus hidup | Repo tidak terpakai diarsipkan (read-only), bukan dibiarkan terbuka tanpa pemilik |

### Peran dan hak akses
| Peran umum | Hak | Catatan |
|---|---|---|
| Pemilik atau admin organisasi | Pengaturan, anggota, penagihan | Jumlah minimum, MFA wajib |
| Maintainer | Kelola repo, gabung MR, konfigurasi | Terbatas pada yang bertanggung jawab |
| Penulis (developer) | Push ke branch kerja, buka MR | Tidak ke branch dilindungi |
| Reviewer atau triage | Komentar, labeli, review | Tanpa tulis ke branch dilindungi |
| Pembaca | Baca saja | Untuk pemangku kepentingan |
| Tamu atau eksternal | Akses spesifik dan berbatas waktu | Ditinjau dan dicabut |
| Akun layanan | Hak minimal untuk otomasi | Bukan akun manusia; token berumur pendek |

Prinsip: beri akses lewat **tim**, bukan perorangan; tinjau berkala dan cabut saat orang pindah atau keluar ([[Backend - autentikasi otorisasi secret dan akses layanan]], [[ISO 27001 2022 Annex A kontrol]]).

### Branch protection (atau ruleset)
| Aturan | Tujuan |
|---|---|
| Wajib MR, tanpa push langsung | Semua perubahan terlihat dan ditinjau |
| Wajib status check hijau (build, tes, lint, pemindaian) | Kualitas dan keamanan minimum |
| Review wajib (jumlah sesuai risiko), tinjau ulang saat ada perubahan baru | Empat mata |
| Persetujuan pemilik kode untuk jalur tertentu | Kendali area sensitif |
| Branch harus mutakhir sebelum gabung (atau merge queue) | Hindari bentrok semantik |
| Larang force push dan penghapusan | Melindungi riwayat |
| Percakapan harus selesai | Tidak ada komentar menggantung |
| Commit bertanda tangan (bila kebijakan menuntut) | Keaslian penulis |
| Riwayat linear atau strategi merge terpilih | Konsistensi riwayat |
| Berlaku juga untuk admin | Tidak ada jalan pintas yang lewat tanpa jejak; di GitHub admin secara bawaan dikecualikan kecuali opsi "Do not allow bypassing the above settings" aktif |

Aturan ini diterapkan lewat konfigurasi platform dan diselaraskan dengan strategi branching ([[Version control - branching Conventional Commits konfirmasi dan konflik]]).

### CODEOWNERS
Berkas yang memetakan jalur ke pemilik (orang atau tim); pemilik otomatis diminta review dan dapat diwajibkan menyetujui (di GitHub lewat opsi "Require review from Code Owners" pada branch protection atau ruleset; pemilik harus punya akses tulis, dan PR draft belum memicu permintaan review). Jaga agar daftar tetap mutakhir, tidak terlalu luas (menimbulkan kemacetan) dan tidak kosong untuk area kritis (keamanan, pembayaran, infrastruktur, skema database).

### Kredensial, token, dan tanda tangan
| Hal | Praktik |
|---|---|
| Akun manusia | SSO dan MFA; kunci SSH atau kredensial per perangkat; kebijakan pencabutan |
| Token akses | Berlingkup sempit, berumur pendek, disimpan di pengelola rahasia, dirotasi; tanpa token pribadi di CI bersama |
| Kunci deploy | Hanya-baca bila cukup; satu per repo; ditinjau |
| Akun layanan dan aplikasi terintegrasi | Hak minimal; ditinjau; dicabut bila tak terpakai |
| Penandatanganan commit dan tag | GPG atau SSH (GitHub juga S/MIME, GitLab juga X.509), diwajibkan bila kebijakan menuntut; kunci terdaftar di platform |
| Rahasia di repo | Dilarang (H11); lihat [[Git - keamanan repo - secret rantai pasok tanda tangan dan cadangan]] |

### Audit dan kepatuhan
- Aktifkan dan simpan log audit platform (perubahan peran, aturan branch, token, akses repo, penghapusan).
- Tinjau akses berkala (mis. kuartalan): siapa punya akses, mengapa, apakah masih perlu.
- Bukti kontrol (aturan branch, tinjauan akses, log) dapat menjadi bukti audit ([[ISO 27001 2022 Annex A kontrol]], [[Secure SDLC - keamanan dalam siklus pengembangan]]).
- Perubahan konfigurasi tata kelola melewati persetujuan pemilik dan dicatat.

### Fork, kontributor eksternal, dan sumber terbuka
Kebijakan fork dan MR dari luar ditetapkan (tinjau, jalankan CI dengan hak terbatas, tanpa akses rahasia untuk MR dari fork, yang memang bawaan platform; waspadai pemicu berhak istimewa, lihat [[Git - integrasi CI-CD tag rilis SemVer dan hotfix]]); kontributor eksternal mendapat hak minimal dan mengikuti pedoman kontribusi.

### Migrasi dan cadangan repo
Cadangkan repo (dan metadata penting seperti isu dan MR bila diperlukan) di luar platform; uji pemulihan; rencanakan migrasi platform dengan pemetaan akses, aturan, dan integrasi ([[Git - keamanan repo - secret rantai pasok tanda tangan dan cadangan]]).

### Anti-pattern
Branch utama dapat di-push langsung; akses perorangan tanpa tim; admin dikecualikan dari aturan; token pribadi berumur panjang di CI; repo tanpa pemilik; CODEOWNERS usang; tidak ada audit; akses eksternal tak pernah dicabut; aturan hanya kesepakatan lisan.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| GitHub branch protection: wajib PR dan review, tolak persetujuan usang, wajib review pemilik kode, status check wajib, branch harus mutakhir, percakapan harus selesai, commit bertanda tangan, riwayat linear, merge queue, force push dan penghapusan diblokir secara bawaan; rulesets sebagai alternatif | cocok | https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches |
| Aturan berlaku juga untuk admin | dikoreksi (GitHub: admin dikecualikan secara bawaan kecuali "Do not allow bypassing" aktif) | https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches |
| CODEOWNERS: pemilik otomatis diminta review dan dapat diwajibkan menyetujui | cocok (ditambah syarat akses tulis dan PR draft) | https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners |
| GitLab: CODEOWNERS dapat diwajibkan lewat protected branch ("Require approval from code owners"); push langsung ke cabang itu ditolak | cocok | https://docs.gitlab.com/user/project/repository/branches/protected/ |
| Tanda tangan commit dan tag: GitHub (GPG, SSH, S/MIME); GitLab (GPG, SSH, X.509; push rule "Reject unsigned commits" butuh Premium atau Ultimate) | dikoreksi (ditambahkan S/MIME dan X.509) | https://docs.github.com/en/authentication/managing-commit-signature-verification/about-commit-signature-verification ; https://docs.gitlab.com/user/project/repository/signed_commits/ |
| MR/PR dari fork tidak mendapat rahasia | cocok untuk bawaan GitHub (kecuali `GITHUB_TOKEN`) dan GitLab (pipeline berjalan di proyek fork); dikoreksi dengan catatan pemicu berhak istimewa | https://docs.github.com/en/actions/security-for-github-actions/security-guides/using-secrets-in-github-actions ; https://docs.gitlab.com/ci/pipelines/merge_request_pipelines/ |

## Verifikasi (2026-11-05)
Klaim yang dikutip dicek ke sumber resmi, sumber sekunder yang konsisten, atau dokumen proyek. Isi praktik umum dalam catatan ditulis dari praktik umum, bukan dikutip dari standar.
- ISO/IEC 27001:2022: https://www.kiwa.com/en/news/changes--to-isoiec-270012022/ (sumber sekunder yang konsisten)
