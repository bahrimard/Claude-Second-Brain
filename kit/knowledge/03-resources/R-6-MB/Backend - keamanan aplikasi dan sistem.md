---
node_id: met-backend-keamanan-sistem
node_para: resource
title: Backend - keamanan aplikasi dan sistem
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-05
summary: Kontrol keamanan aplikasi dan host backend: validasi input, injeksi, SSRF, deserialisasi, unggah file, rate limit, hardening proses dan container, logging dan audit, error, dan uji keamanan.
part_of: [Backend engineering]
relates: [Secure SDLC - keamanan dalam siklus pengembangan, Backend - standar kode ahli layering dan API, Backend - keamanan data - klasifikasi enkripsi kunci dan siklus hidup, Backend - autentikasi otorisasi secret dan akses layanan, Backend - keamanan komunikasi data koneksi dan jaringan, ISO 27001 2022 Annex A kontrol, CI-CD dan manajemen rilis]
---
## Inti
- **Semua input luar tidak dipercaya** (header, cookie, nama file, pesan antrean, callback mitra). Validasi di server dengan allow-list.
- **Default aman**: tolak dulu, hak minimal, fitur berisiko mati, port dan endpoint seperlunya.
- **Kerentanan yang dikenal dicegah lewat desain**: query terparameter, penyandian keluaran, tanpa deserialisasi tak tepercaya, allow-list URL keluar (SSRF), batas ukuran dan laju.
- **Error ke luar generik**; detail ke log internal tanpa PII dan secret.
- **Jejak audit untuk aksi penting**, tak dapat diubah pelakunya.
- **Dependensi, image, dan host adalah permukaan serangan**: pin, pindai, patch.
- Acuan: OWASP ASVS, Top 10, dan API Security Top 10; detail di [[Secure SDLC - keamanan dalam siklus pengembangan]]. Klaim kunci **dicek ke sumber resmi 2026-11-03** (lihat Jejak verifikasi); sisanya praktik umum.

## Detail
### Ancaman aplikasi dan kontrolnya
| Ancaman | Kontrol utama | Anti-pattern |
|---|---|---|
| Injeksi (SQL, NoSQL, OS command, LDAP, template) | Query terparameter atau ORM aman, tanpa merakit string dari input, hindari eksekusi shell, allow-list identifier dinamis | Menggabung string ke query, memanggil shell dengan input |
| Broken access control (IDOR, BOLA) | Otorisasi di server tiap permintaan dan tiap objek ([[Backend - autentikasi otorisasi secret dan akses layanan]]) | Mengandalkan id yang sulit ditebak atau UI yang menyembunyikan |
| SSRF | Allow-list tujuan, blokir alamat internal dan metadata awan, tanpa mengikuti redirect sembarang, DNS dan IP diperiksa setelah resolusi | Server mengambil URL apa pun dari pengguna |
| Deserialisasi tak aman | Format data sederhana (JSON) dengan skema; hindari deserialisasi objek asli dari sumber tak tepercaya | Mendeserialisasi biner atau objek dari input luar |
| XXE dan parsing | Matikan entitas eksternal, batasi ukuran dan kedalaman, pustaka parser terkini | Parser XML bawaan tanpa hardening |
| Unggah file | Allow-list tipe dan ukuran, cek isi (bukan hanya ekstensi), simpan di luar webroot atau penyimpanan objek, nama acak, pindai malware, sajikan dengan tipe aman | Menyimpan dengan nama asli di direktori yang dieksekusi |
| Mass assignment | Binding field eksplisit (DTO), bukan memetakan seluruh body ke model | Update model langsung dari JSON |
| Path traversal | Normalisasi dan batasi ke direktori basis, hindari nama file dari pengguna | Menggabung path dari input |
| Kelebihan laju (DoS aplikasi) | Rate limit per identitas, kuota, batas ukuran body, timeout, paginasi wajib, kueri mahal dibatasi | Endpoint tanpa batas, regex rawan ReDoS |
| Logika bisnis | Threat model untuk alur uang dan status, validasi invarian di server, idempotensi, batas nilai | Percaya angka dari klien (harga, saldo) |
| CSRF dan sesi (bila ada cookie) | `SameSite`, token anti-CSRF, cek `Origin` | Mutasi lewat GET |
| Pengungkapan informasi | Pesan error generik, header server minimal, tanpa stack trace, tanpa enumerasi akun | Pesan "email tidak terdaftar" lawan "sandi salah" |
| Race condition kritis | Operasi atomik, locking, constraint ([[Backend - konkurensi resiliensi dan transaksi]]) | Cek lalu tulis tanpa penjaga untuk saldo atau kuota |

### Hardening proses, container, dan host
| Area | Aturan |
|---|---|
| Hak proses | Berjalan sebagai pengguna non-root, kapabilitas minimal, sistem berkas hanya-baca bila mungkin |
| Image | Basis minimal terpercaya, dipin dengan digest, tanpa alat tak perlu (shell, kompilator), dipindai kerentanan |
| Secret | Tidak di image, repo, atau variabel build; disuntikkan saat runtime dari secret manager ([[Backend - autentikasi otorisasi secret dan akses layanan]]) |
| Sumber daya | Batas CPU, memori, proses, dan deskriptor agar satu layanan tidak menjatuhkan host |
| Jaringan | Hanya port yang dipakai; egress dibatasi; kebijakan jaringan antar-pod atau antar-layanan default deny ([[Backend - keamanan komunikasi data koneksi dan jaringan]]) |
| Patch | OS, runtime, dan pustaka diperbarui sesuai kebijakan; versi dipin dan dapat dibangun ulang |
| Host dan akses | Akses administratif lewat bastion dengan MFA, tanpa SSH sandi, sesi dicatat; pisahkan lingkungan (dev, uji, produksi) |
| Konfigurasi | Infrastruktur sebagai kode dan ditinjau; pindai misconfiguration; tidak ada mode debug di produksi |
| Backup | Terenkripsi, akses dibatasi, pemulihan diuji ([[BCP dan DR (BIA RTO-RPO strategi latihan)]]) |

### Logging, audit, dan deteksi
1. **Catat** kejadian keamanan: login sukses dan gagal, perubahan hak, akses data sensitif, aksi administratif, penolakan otorisasi, anomali laju.
2. Setiap catatan memuat siapa, apa, objek, kapan (UTC), asal, hasil, id korelasi; **tanpa PII, token, sandi, atau payload penuh**.
3. Log audit **tak dapat diubah** (append-only, penyimpanan terpisah, akses terbatas) dan disimpan sesuai kebijakan retensi.
4. Alarm untuk pola mencurigakan (lonjakan 401 atau 403, enumerasi, akses di luar jam, pengunduhan masif) dan ada runbook respons ([[SRE dan observabilitas (SLI SLO alert postmortem)]]).
5. Sinkronisasi waktu server agar urutan kejadian dapat dipercaya.

### Uji keamanan dalam alur kerja
| Aktivitas | Kapan |
|---|---|
| Threat modeling STRIDE pada alur data baru | Desain |
| SAST, SCA, secret scanning | Tiap PR (RULES H12) |
| Tes negatif keamanan (akses tanpa hak, payload jahat, token palsu, batas) | Bersama tes fitur ([[Skenario uji - normal anomaly dan abnormal flow]]) |
| DAST dan uji API terhadap staging | Sebelum rilis |
| Pindai image dan IaC | Build |
| Pentest independen | Berkala dan sebelum rilis besar |
| Gerbang rilis: tidak ada temuan kritis atau tinggi terbuka tanpa pengecualian tertulis | Rilis ([[CI-CD dan manajemen rilis]]) |

### Anti-pattern
Mengandalkan firewall dan mengabaikan keamanan aplikasi; mempercayai layanan internal tanpa autentikasi; menonaktifkan validasi "sementara"; mode debug atau endpoint admin terbuka di produksi; log memuat token; temuan pemindaian tak pernah ditutup; membuat kriptografi atau sistem sesi sendiri (H13).

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| IDOR/BOLA adalah API1:2023 pada OWASP API Security Top 10; broken access control berada di posisi A01 pada OWASP Top 10:2025 | cocok | https://api-security.owasp.org/editions/2023/en/0x11-t10, https://top10.owasp.org/2025 |
| SSRF termasuk OWASP API Security Top 10 2023 (API7:2023) | cocok | https://api-security.owasp.org/editions/2023/en/0x11-t10 |
| SSRF: allow-list tujuan, blokir alamat internal dan metadata awan, jangan ikuti redirect, periksa IP setelah resolusi DNS | cocok | https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html |
| OWASP ASVS sebagai acuan kebutuhan: versi stabil saat ini 5.0.0 (30 Mei 2025); catatan ini tidak menyebut nomor versi, sebutkan versi yang dipakai saat audit | cocok | https://asvs.owasp.org/ |
| Hardening container (non-root, digest, read-only), SAST/SCA/DAST, XXE, unggah file, mass assignment, ReDoS | tak terverifikasi | (acuan umum; cek OWASP Cheat Sheet Series dan dokumentasi platform yang dipakai) |

## Verifikasi (2026-11-05)
Klaim yang dikutip dicek ke sumber resmi atau sumber sekunder yang konsisten. Isi praktik umum dalam catatan ditulis dari praktik umum, bukan dikutip dari standar.
- ISO/IEC 27001:2022: https://www.kiwa.com/en/news/changes--to-isoiec-270012022/ (sumber sekunder yang konsisten)
- OWASP Top 10:2025 (A01 Broken Access Control di peringkat pertama) - sumber sekunder: https://owasp.org/Top10/ (halaman resmi belum dibuka langsung)
- OWASP API Security Top 10 2023 (BOLA, BFLA, SSRF sebagai API7) - sumber sekunder: https://apisecurity.io/owasp-api-security-top-10/
- OWASP ASVS 5.0.0 (Mei 2025) - sumber sekunder: https://github.com/OWASP/ASVS
