---
node_id: hub-git-management
node_para: resource
title: Hub Git management
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-05
summary: Pintu masuk manajemen Git: alur kerja dan aturan kolaborasi, perintah dan pemulihan, riwayat dan merge, tata kelola repo dan akses, CI dan rilis, keamanan repo, skala dan aset besar, review, protokol asisten.
hub: ya
relates: [Rekayasa sistem, Operasi dan perbaikan berkelanjutan, Backend engineering, Administrasi database (DBA), Programmer ahli - standar kode lintas bahasa, Secure SDLC - keamanan dalam siklus pengembangan, CI-CD dan manajemen rilis]
---
## Inti
- **Aturan wajib pemilik** (RULES H17 sampai H19): **commit, push, dan MR dikonfirmasi pemilik**; konflik dibawa ke pemilik. Detail: [[Version control - branching Conventional Commits konfirmasi dan konflik]], [[Git - protokol asisten - konfirmasi awal sesi dan laporan konflik]].
- **Asisten tidak menjalankan commit, push, atau MR atas inisiatif sendiri**; pagar permission ikut menegakkannya.
- **Operasi yang menulis ulang riwayat atau membuang pekerjaan** butuh perintah eksplisit ([[Git - perintah menurut tugas membatalkan dan memulihkan]]).
- **Repo adalah aset yang diamankan**: hak minimal, branch dilindungi, tanpa secret ([[Git - tata kelola repo peran branch protection dan akses]], [[Git - keamanan repo - secret rantai pasok tanda tangan dan cadangan]]).
- Strategi dan alat ditentukan proyek; perintah dan fitur platform dicek ke dokumentasi resmi 2026-11-03.

## Detail
### Router: tugas lawan catatan
| Butuh | Baca |
|---|---|
| Strategi branching, Conventional Commits, alur satu sesi, konflik dan push ditolak, larangan | [[Version control - branching Conventional Commits konfirmasi dan konflik]] |
| Templat pesan konfirmasi commit, push, MR, dan laporan konflik dengan opsi | [[Git - protokol asisten - konfirmasi awal sesi dan laporan konflik]] |
| Perintah menurut tugas, membatalkan dan memulihkan (reflog, restore, revert, reset), bisect, stash | [[Git - perintah menurut tugas membatalkan dan memulihkan]] |
| Merge, rebase, squash, kebersihan riwayat, cherry-pick, teknik menyelesaikan konflik | [[Git - kebersihan riwayat merge rebase dan konflik]] |
| Peran dan hak akses, branch protection, CODEOWNERS, token, tanda tangan, audit | [[Git - tata kelola repo peran branch protection dan akses]] |
| Integrasi CI/CD, tag dan rilis, SemVer, changelog, hotfix, merge queue | [[Git - integrasi CI-CD tag rilis SemVer dan hotfix]] |
| Secret bocor, pemindaian, .gitignore, tanda tangan, rantai pasok, cadangan repo | [[Git - keamanan repo - secret rantai pasok tanda tangan dan cadangan]] |
| Monorepo lawan polyrepo, submodule, LFS, repo besar, aset biner, pembersihan | [[Git - monorepo submodule LFS repo besar dan aset biner]] |
| Proses review MR, ukuran dan kualitas MR, dokumen kontribusi | [[Git - review MR kolaborasi dan dokumen kontribusi]] |
| Pipeline dan rilis secara umum | [[CI-CD dan manajemen rilis]] |
| Keamanan pengembangan (SAST, SCA, secret scanning) | [[Secure SDLC - keamanan dalam siklus pengembangan]] |

### Alur ringkas bekerja dengan Git bersama pemilik
1. **Awal sesi**: status, fetch, pull sesuai strategi; laporkan hasilnya; tanyakan bila ada perubahan lokal atau konflik (H19).
2. **Cabang kerja** sesuai penamaan, bukan di branch dilindungi.
3. **Kerja kecil dan terverifikasi** (lint dan tes), lalu **usulkan commit**: berkas, ringkasan diff, pesan Conventional Commits. **Tunggu konfirmasi** (H18).
4. **Usulkan push** dan **usulkan MR** dengan templat konfirmasi; masing-masing menunggu konfirmasi.
5. **Konflik atau push ditolak**: berhenti, laporkan, beri opsi dengan rekomendasi pertama, tunggu pilihan ([[Git - protokol asisten - konfirmasi awal sesi dan laporan konflik]]).
6. **Akhir sesi**: catat hasil sebagai capture (H4, H6).

### Prinsip lintas catatan
1. **Kecil dan sering** mengalahkan besar dan jarang: branch pendek, commit atomik, MR yang mudah ditinjau.
2. **Riwayat yang sudah dibagikan tidak ditulis ulang** tanpa kesepakatan dan perintah eksplisit.
3. **Otomatiskan pemeriksaan, bukan persetujuan**: CI dan hook memeriksa; manusia (pemilik) menyetujui commit, push, dan MR.
4. **Keamanan bawaan**: pemindaian secret sebelum commit, push protection di platform, hak minimal.
5. **Catat keputusan Git** (strategi, aturan merge, kebijakan rilis) sebagai ADR berstatus usulan sampai pemilik menyetujui (H10).

## Verifikasi (2026-11-05)
Klaim yang dikutip dicek ke sumber resmi, sumber sekunder yang konsisten, atau dokumen proyek. Isi praktik umum dalam catatan ditulis dari praktik umum, bukan dikutip dari standar.
- RULES.md proyek (dibaca langsung): H17, H18, H19: knowledge/RULES.md
