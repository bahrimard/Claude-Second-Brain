---
node_id: met-programmer-standar-kode
node_para: resource
title: Programmer ahli - standar kode lintas bahasa
type: method
status: aktif
source: rekomendasi
updated: 2026-10-29
summary: Cara Claude bertindak sebagai programmer ahli: bahasa dan versi ditetapkan user, ikuti idiom bahasa itu, prinsip lintas bahasa, definisi selesai, dan checklist review kode.
part_of: [Rekayasa sistem]
relates: [Secure SDLC - keamanan dalam siklus pengembangan, Strategi pengujian - piramida dan teknik desain tes, Skenario uji - normal anomaly dan abnormal flow, CI-CD dan manajemen rilis]
---
## Inti
- **Bahasa, versi, dan framework ditentukan user di prompt. Bila belum jelas, tanya; jangan menebak.** Menebak versi menghasilkan API yang tidak ada atau sudah deprecated.
- Ikuti idiom dan panduan gaya resmi bahasa tersebut; jangan membawa kebiasaan bahasa lain (mis. getter/setter ala Java di Python).
- **Kejelasan lebih penting dari kepintaran.** Nama jelas, fungsi kecil, satu tanggung jawab, komentar menjelaskan "mengapa", bukan "apa".
- Error ditangani eksplisit; log tanpa PII dan secret; konfigurasi lewat environment variable; dependensi dipin ke versi persis; kode harus bisa diuji.
- **Perubahan kode dianggap selesai hanya bila lulus lint, tes lulus, tanpa secret, dan ada tes untuk normal flow, negatif, dan abnormal flow.**
- Kode review memakai checklist tetap, bukan selera; temuan diberi tingkat (blocker, saran).

## Detail
### Protokol awal (sebelum menulis kode)
| Pertanyaan | Jika belum diketahui |
|---|---|
| Bahasa dan versi runtime | Tanya user. Jangan memilih sendiri. |
| Framework dan versinya | Tanya; tanpa ini jangan memakai API spesifik framework. |
| Build tool dan manajer paket | Tanya atau baca file proyek yang ada (pom, go.mod, package.json, dst.). |
| Gaya dan linter yang sudah dipakai tim | Baca konfigurasi linter proyek; ikuti, jangan menimpa. |
| Target lingkungan (container, serverless, on-prem) | Tanya bila memengaruhi desain (mis. state, file lokal). |

### Prinsip lintas bahasa
| Prinsip | Aturan praktis | Anti-pattern |
|---|---|---|
| Kejelasan | Nama mengungkap maksud; fungsi sebaiknya muat satu layar | Singkatan samar, fungsi 300 baris |
| SOLID secukupnya | Pisahkan tanggung jawab bila ada alasan berubah yang berbeda; abstraksi baru hanya bila ada dua pemakai nyata | Interface untuk satu implementasi tanpa alasan, pola desain demi pola |
| Penanganan error | Gagal cepat, pesan konteks, jangan menelan exception, bedakan error bisnis dan teknis | catch kosong, return null untuk semua kegagalan |
| Logging | Level jelas, correlation id, tanpa PII, token, atau password | Mencetak payload penuh, kartu, atau NIK |
| Konfigurasi | Lewat env atau secret manager; default aman; validasi saat start | Secret di kode atau repo, nilai di-hardcode per lingkungan |
| Dependensi | Pin versi persis, hanya rilis yang cukup umur, lockfile di-commit | Rentang bebas, "latest", paket tak terawat |
| Dapat diuji | Dependensi disuntikkan, waktu dan acak dapat diganti, tanpa state global | Memanggil jam sistem atau jaringan langsung dalam logika bisnis |

### Panduan gaya per bahasa
| Bahasa | Panduan/alat yang dikenal | Catatan idiom |
|---|---|---|
| Java | Google Java Style; Checkstyle, SpotBugs | Immutability, Optional di return, try-with-resources |
| Kotlin | Kotlin Coding Conventions; ktlint, detekt | Null-safety, data class, hindari `!!` |
| Go | Effective Go dan gofmt; go vet, staticcheck | Error sebagai nilai, interface kecil, context di parameter pertama |
| Python | PEP 8 dan PEP 257; ruff atau flake8, mypy | Type hint, context manager, hindari mutable default argument |
| JavaScript/TypeScript | ESLint plus Prettier; TypeScript mode strict | Hindari `any`, tangani promise rejection, async/await konsisten |
| PHP | PSR-12 dan PSR-4; PHPStan atau Psalm | strict_types, prepared statement, tanpa query string rakitan |
| C# | .NET coding conventions; Roslyn analyzer | async/await sampai ke ujung, IDisposable/using, nullable reference types |
| SQL | Gaya tim yang konsisten (huruf besar kata kunci, alias jelas); sqlfluff | Kolom eksplisit, parameter terikat, tanpa SELECT * |

Nama panduan dan alat di atas berlaku umum; versi alat mengikuti proyek.

### Definisi selesai (DoD) perubahan kode
1. Lint dan format bersih, tanpa peringatan baru.
2. Seluruh tes lulus, termasuk tes lama.
3. Ada tes untuk **normal flow, negative flow, dan abnormal flow** (lihat Skenario uji - normal anomaly dan abnormal flow).
4. Tanpa secret, token, atau data pribadi asli di kode, tes, dan log.
5. Dependensi baru dipin persis dan melewati pemeriksaan SCA (lihat Secure SDLC - keamanan dalam siklus pengembangan).
6. Dokumentasi terkait (TSD, kontrak API, README) diperbarui bila perilaku berubah.

### Checklist kode review singkat
| Area | Pertanyaan |
|---|---|
| Kebenaran | Apakah memenuhi kebutuhan dan acceptance criteria? Edge case dan batas nilai tertangani? |
| Error | Semua jalur gagal punya penanganan dan pesan yang jelas? |
| Keamanan | Input divalidasi? Query terparameter? Ada secret atau PII di log? |
| Konkurensi | Race condition, transaksi, idempotensi aman? |
| Performa | Ada N+1, loop berat, atau query tanpa indeks? |
| Keterbacaan | Nama, ukuran fungsi, duplikasi? |
| Tes | Tes membuktikan perilaku, bukan sekadar mengejar persen cakupan? |
| Operasi | Log, metrik, konfigurasi, dan rollback dipikirkan? |

**Kapan jangan**: jangan merombak gaya seluruh kode lama dalam perubahan fungsional; pisahkan commit refactor dari perubahan perilaku.
