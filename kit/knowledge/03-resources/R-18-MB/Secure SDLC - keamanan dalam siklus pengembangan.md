---
node_id: met-secure-sdlc
node_para: resource
title: Secure SDLC - keamanan dalam siklus pengembangan
type: method
status: aktif
source: rekomendasi
updated: 2026-10-29
summary: Praktik keamanan di tiap tahap pengembangan: STRIDE, OWASP Top 10 dan ASVS, validasi input, secret, SAST/DAST/SCA, kebijakan dependensi, review keamanan, dan gerbang rilis.
part_of: [Rekayasa sistem]
relates: [ISO 27001 2022 Annex A kontrol, Programmer ahli - standar kode lintas bahasa, CI-CD dan manajemen rilis, Strategi pengujian - piramida dan teknik desain tes, Manajemen risiko berbasis ISO 31000]
---
## Inti
- **Keamanan dibangun sejak desain, bukan ditambal sebelum rilis.** Threat modeling STRIDE dilakukan saat desain, bukan setelah kode jadi.
- Acuan: OWASP Top 10 untuk kesadaran umum, **OWASP ASVS sebagai daftar kebutuhan terukur** per level verifikasi.
- Semua input tidak tepercaya: validasi di server, allow-list, encode saat output.
- **Dilarang membuat kriptografi atau penyimpanan password buatan sendiri.** Pakai pustaka dan algoritma standar yang teruji, hashing password dengan fungsi khusus (Argon2, bcrypt, atau scrypt; parameter mengikuti rekomendasi terkini).
- Dependensi: versi dipin persis, hanya rilis yang sudah cukup umur (contoh: minimal 14 hari sejak terbit), instalasi dari lockfile.
- Rilis ditahan oleh gerbang: temuan kritis atau tinggi yang terbuka berarti tidak rilis.

## Detail
### Threat modeling STRIDE (langkah praktis)
1. Gambar diagram alur data: aktor, proses, penyimpanan, aliran, batas kepercayaan.
2. Untuk tiap elemen dan tiap lintasan batas kepercayaan, tanyakan enam ancaman di tabel.
3. Catat ancaman, tingkat risiko (dampak x kemungkinan), kontrol, pemilik.
4. Ubah kontrol menjadi item backlog dan kriteria tes; tinjau ulang saat arsitektur berubah.

| Ancaman | Pelanggaran | Kontrol umum |
|---|---|---|
| Spoofing | Autentikasi | MFA, token bertanda tangan, mTLS antar-layanan |
| Tampering | Integritas | Tanda tangan/HMAC, constraint DB, hak tulis minimal |
| Repudiation | Non-repudiation | Audit log tak dapat diubah, cap waktu tepercaya |
| Information disclosure | Kerahasiaan | Enkripsi transit dan diam, masking, minimisasi data |
| Denial of service | Ketersediaan | Rate limit, kuota, timeout, backpressure |
| Elevation of privilege | Otorisasi | Least privilege, pemeriksaan otorisasi per objek |

### Kontrol inti
| Area | Aturan |
|---|---|
| Validasi input | Allow-list tipe, panjang, format, rentang; query terparameter; tolak, jangan "perbaiki" diam-diam |
| authN | Pakai penyedia identitas standar; MFA untuk akses sensitif; sesi/token kedaluwarsa dan dapat dicabut |
| authZ | Periksa di sisi server pada setiap permintaan dan setiap objek (cegah IDOR); deny by default |
| Secret | Simpan di secret manager; tidak di repo, image, atau log; rotasi terjadwal; pemindaian secret di pre-commit dan CI |
| Kriptografi | Pustaka standar, TLS versi modern, kunci dikelola KMS/HSM; tidak ada algoritma atau mode buatan sendiri |
| Error dan log | Pesan error ke klien generik; detail di log internal; tanpa PII dan secret |

### Alat uji keamanan di pipeline
| Alat | Tahap | Menemukan | Keterbatasan |
|---|---|---|---|
| SAST | Commit/PR | Pola kode rawan, injeksi | False positive; tidak melihat konfigurasi runtime |
| SCA | Build | Kerentanan dan lisensi dependensi | Hanya yang sudah dikenal publik |
| Secret scanning | Commit | Kredensial bocor | Tidak menangkap secret yang disamarkan |
| DAST | Staging | Kelemahan saat berjalan | Cakupan bergantung pada rute yang dijelajahi |
| Pentest manual | Sebelum rilis besar dan berkala | Rantai serangan, logika bisnis | Mahal; pada titik waktu tertentu |

### Kebijakan dependensi
| Aturan | Alasan |
|---|---|
| Pin versi persis (bukan rentang) | Build dapat diulang, mencegah perubahan diam-diam |
| Hanya rilis yang cukup umur (contoh: 14 hari) | Memberi waktu bagi komunitas menemukan paket berbahaya atau regresi |
| Instalasi terkunci dari lockfile, tanpa resolusi baru di CI | Konsistensi dan cegah supply-chain drift |
| Hanya registri yang disetujui; periksa nama paket (typosquatting) | Kurangi serangan rantai pasok |
| Patch keamanan kritis boleh mengecualikan aturan umur dengan persetujuan | Kerentanan aktif lebih berbahaya daripada risiko rilis baru |
| SBOM dibuat per rilis | Jejak komponen untuk respons insiden |

### Code review keamanan dan gerbang rilis
- Review keamanan wajib untuk perubahan di autentikasi, otorisasi, kriptografi, pembayaran, dan parsing input luar.
- Pertanyaan: siapa boleh memanggil? apa yang bocor bila gagal? apa yang terjadi bila input berukuran ekstrem?

| Gerbang rilis | Syarat |
|---|---|
| Tidak ada temuan kritis/tinggi terbuka | SAST, SCA, DAST bersih atau ada pengecualian tertulis dengan pemilik risiko |
| Secret scan bersih | Nol temuan |
| Threat model diperbarui | Untuk perubahan arsitektur |
| Tes keamanan negatif lulus | Akses tanpa hak ditolak |
| Rollback tersedia | Lihat CI-CD dan manajemen rilis |

Pemetaan ke kontrol pengembangan aman dalam ISO 27001 2022 Annex A kontrol (kontrol tentang siklus hidup pengembangan aman, pengujian keamanan, dan pemisahan lingkungan) menjadi bukti audit; **anti-pattern**: pemindaian dijalankan tetapi temuan tidak pernah ditutup.
