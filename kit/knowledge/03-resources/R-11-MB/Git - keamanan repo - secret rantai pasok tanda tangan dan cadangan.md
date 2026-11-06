---
node_id: met-git-keamanan-repo
node_para: resource
title: Git - keamanan repo: secret, rantai pasok, tanda tangan, dan cadangan
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-06
summary: Mengamankan repo: mencegah secret masuk, pemindaian, penanganan secret bocor (cabut dulu), .gitignore, tanda tangan, kebersihan rantai pasok dependensi, hook dan CI yang aman, serta cadangan dan pemulihan repo.
part_of: [Git management]
relates: [Secure SDLC - keamanan dalam siklus pengembangan, Git - tata kelola repo peran branch protection dan akses, Git - perintah menurut tugas membatalkan dan memulihkan, Git - protokol asisten - konfirmasi awal sesi dan laporan konflik, Backend - autentikasi otorisasi secret dan akses layanan, Backend - keamanan data - klasifikasi enkripsi kunci dan siklus hidup, BCP dan DR (BIA RTO-RPO strategi latihan)]
---
## Inti
- **Secret dan PII tidak pernah masuk repo** (RULES H11): kata sandi, token, kunci API, kunci privat, sertifikat, dump data. Yang ditulis hanya nama variabelnya.
- **Cegah di tiga titik**: sebelum commit (pemindaian lokal dan `.gitignore`), saat push (push protection platform), dan di CI (pemindaian wajib).
- **Secret yang pernah ter-commit dianggap bocor selamanya**, walau dihapus kemudian. **Langkah pertama: cabut atau putar kredensialnya**, baru bersihkan riwayat bila perlu.
- **Rantai pasok dependensi dikunci**: versi dipin persis, hanya rilis berumur 14 hari ke atas, instalasi dari lockfile, skrip instalasi dimatikan (RULES H12).
- **Hook dan skrip dari repo bukan kode tepercaya otomatis**; tinjau sebelum menjalankan, terutama dari sumber luar.
- **Repo adalah aset yang dicadangkan dan dapat dipulihkan**, bukan hanya salinan di platform.

## Detail
### Mencegah secret masuk
| Lapis | Praktik |
|---|---|
| Sebelum menulis | Konfigurasi lewat environment atau pengelola rahasia, contoh berisi placeholder (`.env.example` tanpa nilai) |
| `.gitignore` | Mengecualikan `.env`, kunci, kredensial lokal, hasil build, log, dump, berkas editor; ditinjau berkala |
| Sebelum commit | Periksa `diff --staged`; jalankan pemindai secret lokal atau hook pra-commit (pemasangan hook dengan persetujuan pemilik, H12) |
| Saat push | Aktifkan push protection atau secret scanning di platform ([[Git - tata kelola repo peran branch protection dan akses]]); ketersediaan bergantung paket (GitHub repo privat butuh GitHub Secret Protection; GitLab secret push protection di tier Ultimate), dan di GitHub pemegang akses tulis dapat melewatinya dengan alasan, jadi bypass ikut ditinjau |
| Di CI | Pemindaian secret wajib sebagai status check |
| Data | Jangan commit dump database, ekspor pelanggan, atau tangkapan layar berisi data nyata; pakai data sintetis |
| Pola kata | Pemindai mendeteksi pola umum (kunci awan, token, kunci privat); tetap tinjau manual untuk yang tak terdeteksi |

### Bila secret sudah ter-commit atau ter-push
| Langkah | Isi |
|---|---|
| 1. Hentikan | Jangan push lagi bila belum; jangan menutupinya dengan commit baru saja |
| 2. **Cabut dan putar** | Cabut atau ganti kredensial segera; asumsikan sudah dipakai pihak lain |
| 3. Nilai dampak | Apa yang dapat diakses kredensial itu, kapan terpapar, apakah ada penggunaan mencurigakan (periksa log) |
| 4. Bersihkan riwayat (bila perlu) | Hanya dengan perintah eksplisit pemilik: alat penulis ulang riwayat (mis. `filter-repo`, proyek terpisah yang dianjurkan dokumentasi Git menggantikan `filter-branch`), koordinasi dengan tim, paksa dorong terkontrol, minta semua klon disinkron ulang, bersihkan cache platform |
| 5. Laporkan | Insiden dicatat, kewajiban pemberitahuan (bila data pribadi) dibaca dari catatan regulasi, bukan dari ingatan ([[Backend - keamanan data - klasifikasi enkripsi kunci dan siklus hidup]]) |
| 6. Cegah ulang | Tambahkan aturan pemindaian, perbaiki proses |

Menghapus riwayat **bukan pengganti** mencabut kredensial.

### Dependensi dan rantai pasok
| Kontrol | Praktik |
|---|---|
| Pin persis dan lockfile | Lockfile di-commit; perubahan lockfile ditinjau (diff dependensi baru) |
| Umur rilis | Hanya rilis berumur cukup (14 hari ke atas); pengecualian patch kritis dengan persetujuan |
| Instalasi aman | `ignore-scripts=true`, instalasi terkunci di CI (`npm ci` atau setara) |
| Pemindaian | SCA dan pemantauan kerentanan di CI ([[Secure SDLC - keamanan dalam siklus pengembangan]]) |
| Sumber | Registri yang disetujui; periksa nama paket (typosquatting) |
| Aksi atau plugin CI pihak ketiga | Dipin ke versi atau hash tertentu, tinjau izin |
| Submodule dan sumber luar | Dipin ke commit, diperiksa asalnya ([[Git - monorepo submodule LFS repo besar dan aset biner]]) |

### Tanda tangan dan keaslian
Commit dan tag bertanda tangan (GPG atau SSH; GitHub juga S/MIME, GitLab juga X.509) membuktikan penulis; wajibkan sesuai kebijakan di branch dilindungi ([[Git - tata kelola repo peran branch protection dan akses]]). Kunci penandatangan dijaga, dirotasi, dan dicabut saat orang keluar. Tag rilis bertanda tangan memberi jaminan integritas pada artefak.

### Hook dan skrip yang aman
- Hook lokal tidak ikut klon otomatis; bagikan lewat mekanisme terkelola (direktori hook yang dikonfigurasi atau alat manajer hook) dengan persetujuan tim.
- **Jangan melewati hook** (`--no-verify`) tanpa perintah pemilik.
- Skrip dari repo luar atau MR fork ditinjau sebelum dijalankan; CI untuk fork berjalan tanpa akses rahasia.

### CI/CD dan rahasia
Rahasia pipeline di pengelola rahasia platform, berlingkup minimal, tidak dicetak di log, dan dimasking; identitas pipeline berhak minimal; token pendek dan dirotasi ([[Backend - autentikasi otorisasi secret dan akses layanan]]).

### Cadangan dan pemulihan repo
| Hal | Praktik |
|---|---|
| Apa yang dicadangkan | Repo (semua branch dan tag) beserta objek Git LFS (`git lfs fetch --all`; mirror clone saja tidak menyertakannya), plus metadata penting (isu, MR, wiki, konfigurasi) bila dipakai sebagai catatan |
| Di mana | Di luar platform utama, terenkripsi, akses dibatasi ([[BCP dan DR (BIA RTO-RPO strategi latihan)]]) |
| Seberapa sering | Sesuai RPO; otomatis |
| Uji | Pulihkan ke lokasi uji berkala dan verifikasi integritas (`git fsck`) |
| Klon lokal | Bukan cadangan; jangan dijadikan satu-satunya salinan |

### Membersihkan data sensitif dan berkas terlanjur masuk
Selain secret: berkas besar, data pribadi, atau konten berlisensi yang tak seharusnya ada. Prosedur serupa (nilai dampak, bersihkan riwayat dengan perintah eksplisit, koordinasi, laporkan). Pertimbangkan dampak pada fork dan klon yang tersebar.

### Anti-pattern
Mengira menghapus berkas cukup menghilangkan secret; tidak mencabut kredensial yang bocor; `.env` ter-commit; tidak ada pemindaian; dependensi tanpa lockfile atau rentang bebas; aksi CI tanpa pin versi; `--no-verify` sebagai kebiasaan; satu-satunya salinan repo di platform tanpa cadangan; kunci penandatangan tak pernah dirotasi.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| Push protection GitHub memblokir push berisi secret terdeteksi; repo privat butuh GitHub Secret Protection; bypass dengan alasan oleh pemegang akses tulis (tercatat) | dikoreksi (ditambahkan batasan paket dan bypass) | https://docs.github.com/en/code-security/secret-scanning/introduction/about-push-protection |
| GitLab secret push protection memblokir push berisi secret; tier Ultimate | dikoreksi (ditambahkan tier) | https://docs.gitlab.com/user/application_security/secret_detection/secret_push_protection/ |
| Penandatanganan commit dan tag: GitHub (GPG, SSH, S/MIME), GitLab (GPG, SSH, X.509) | dikoreksi (ditambahkan metode lain) | https://docs.github.com/en/authentication/managing-commit-signature-verification/about-commit-signature-verification ; https://docs.gitlab.com/user/project/repository/signed_commits/ |
| Dokumentasi Git menganjurkan `filter-repo` menggantikan `filter-branch`; `filter-repo` proyek terpisah | cocok | https://git-scm.com/docs/git-filter-branch |
| `git fsck` memverifikasi konektivitas dan validitas objek | cocok | https://git-scm.com/docs/git-fsck |
| Hook lokal tidak ikut klon; direktori hook dapat dikonfigurasi (`core.hooksPath`) | tak terverifikasi (halaman konfigurasi terlalu panjang untuk dibaca penuh; acuan umum, cek dokumentasi versi yang dipakai) | https://git-scm.com/docs/git-config |
| Pemindai mendeteksi pola umum kunci awan, token, kunci privat | tak terverifikasi (bergantung alat dan paket yang dipakai) | https://docs.github.com/en/code-security/secret-scanning/introduction/about-push-protection |

## Verifikasi (2026-11-05): belum
Tidak mengutip standar tertentu. Isinya praktik umum. Perlu keputusan pemilik: diterima sebagai praktik umum, atau dicek ke dokumentasi Git dan platform hosting.
Status `verified` tetap belum sampai alasan ini tertutup.

## Verifikasi (2026-11-06): pembaruan
Pembaruan: OWASP Secrets Management Cheat Sheet cocok untuk pengelolaan dan rotasi secret. Yang masih belum: tanda tangan commit, hook, dan cadangan repo belum punya referensi resmi.

## Verifikasi (2026-11-06): pembaruan lanjutan
Pembaruan (2026-11-06): tanda tangan commit (git commit -S dengan user.signingkey, git merge --verify-signatures) cocok dengan Pro Git dan dokumentasi GitHub. Hook pre-commit (status non-nol membatalkan commit; --no-verify melewatinya) cocok dengan dokumentasi githooks. Cadangan repo belum punya referensi terkemuka. Tetap belum.

## Verifikasi (2026-11-06)
Kriteria: klaim teknis yang bisa diperiksa dicocokkan ke dokumentasi resmi Git, GitHub, GitLab, dan npm. Kebijakan internal (RULES H11 dan H12) dan praktik umum ditandai sebagaimana adanya.

Didukung:
- Commit dan tag bertanda tangan; push protection dan secret scanning (contoh pola: AWS access key, Stripe API key, RSA private key); secret yang bocor dicabut atau diputar dulu, menulis ulang riwayat tidak wajib; filter-repo dianjurkan. Sumber: dokumentasi GitHub dan Git (lihat tabel jejak di atas).
- Hook: pre-commit yang keluar non-nol membatalkan commit; --no-verify melewati pre-commit; core.hooksPath dapat diubah. githooks hanya menyebut hook disalin saat init lewat template, tidak menyebut klon. Klaim "hook tidak ikut klon" tersirat dan tidak tertulis eksplisit.
- Aksi CI pihak ketiga dipin ke commit SHA lengkap; tag dapat dipindah (GitHub Actions security hardening).
- npm: ignore-scripts mencegah skrip paket dijalankan; npm ci mewajibkan lockfile dan gagal bila lockfile tidak sinkron dengan package.json.
- Cadangan: git clone --mirror mencadangkan semua ref; objek LFS perlu git lfs fetch --all; wiki dapat di-clone; pemulihan dengan push ke remote. Sumber: halaman "Backing up a repository" versi GitHub Enterprise Server (halaman github.com mengembalikan 404 saat dibuka). Koreksi: baris "Apa yang dicadangkan" di atas diperbarui dengan objek LFS.

Praktik umum (tidak dikutip): secret yang pernah ter-commit dianggap bocor selamanya; kunci penandatangan dirotasi dan dicabut saat orang keluar; cadangan di luar platform dan terenkripsi; pemeriksaan typosquatting; aturan umur rilis 14 hari adalah kebijakan internal (RULES H12), bukan klaim eksternal.

Sumber:
- https://docs.github.com/en/code-security/secret-scanning/introduction/about-push-protection
- https://docs.gitlab.com/user/application_security/secret_detection/secret_push_protection/
- https://docs.github.com/en/code-security/secret-scanning/introduction/supported-secret-scanning-patterns
- https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository
- https://git-scm.com/docs/githooks
- https://git-scm.com/docs/git-filter-branch
- https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions
- https://docs.npmjs.com/cli/v10/using-npm/config#ignore-scripts
- https://docs.npmjs.com/cli/v10/commands/npm-ci
- https://docs.github.com/en/enterprise-server@3.12/repositories/archiving-a-github-repository/backing-up-a-repository
- https://docs.github.com/en/authentication/managing-commit-signature-verification/about-commit-signature-verification
- https://git-scm.com/book/en/v2 (Pro Git, tanda tangan)
