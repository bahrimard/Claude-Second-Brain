---
node_id: reg-bi-snap-standar-teknis
node_para: resource
title: Standar Teknis dan Keamanan SNAP serta Standar Data dan Spesifikasi Teknis (versi 1.0.2, September 2024)
type: regulation
status: aktif
source: doc
updated: 2026-10-30
verified: 2026-10-30
summary: Ringkasan untuk perancang API: REST/JSON, OAuth2 bearer, signature RSA/HMAC, TLS 1.3, header, token B2B/B2B2C, kode respons 7 digit, idempotency. Dibaca dari Developer Site SNAP; cocokkan dengan PDF.
part_of: [Regulasi Bank Indonesia untuk PJP]
relates: [PADG 23-15-2021 standar nasional open API pembayaran (SNAP), PBI 23-11-2021 standar nasional sistem pembayaran, Sistem analis - kontrak API contract-first, Skenario uji - normal anomaly dan abnormal flow, Secure SDLC - keamanan dalam siklus pengembangan]
amends: []
supersedes: []
depends_on: [PADG 23-15-2021 standar nasional open API pembayaran (SNAP)]
---
## Inti
- **Peringatan cakupan**: dibaca dari Developer Site SNAP (dikelola ASPI), **bukan dari PDF standar**. Rumus signature, panjang field, dan angka wajib dicocokkan dengan dokumen sebelum implementasi.
- **Dokumen versi 1.0.2, September 2024** (terbaru di situs per 2026-10-30). Dasar hukum tetap [[PADG 23-15-2021 standar nasional open API pembayaran (SNAP)]].
- **Pendamping**: Pedoman Pengelolaan Developer Site v1.0 (Januari 2026), Skenario Uji Fungsional v3.2, Pedoman Verifikasi (tanpa nomor versi).
- **Gaya API**: REST, JSON, UTF-8; service get access token **wajib POST**.
- **Keamanan inti**: OAuth 2.0 bearer; signature SHA256withRSA dan HMAC_SHA512; **TLS 1.3 wajib**. Fallback TLS 1.2 hanya sampai 30 Juni 2026, jadi kini anggap TLS 1.3 saja.
- **Kode respons** 7 karakter: HTTP status (3) + service code (2) + case code (2).

## Detail
### Kewajiban kunci untuk penyelenggara sistem
| Topik | Ketentuan (halaman portal) | Implikasi perancangan |
|---|---|---|
| URI | `/{domain_api}/{version}/{service-group}/{product-type}`; versi `v1.0` | Versi di path, bukan header |
| Token B2B | Service code 73, POST `access-token/b2b`; header `X-TIMESTAMP`, `X-CLIENT-KEY`, `X-SIGNATURE`; body `grantType=client_credentials`; respons `accessToken` (maks 2048), `tokenType`, `expiresIn` 900 detik | Cache token, perbarui sebelum 15 menit; signature asimetris dari `clientId|timestamp` |
| Token B2B2C | Service code 74, POST `access-token/b2b2c`; `grantType` AUTHORIZATION_CODE atau REFRESH_TOKEN; respons ada access dan refresh token beserta waktu kedaluwarsa ISO 8601 | Alur consent pengguna; refresh token dikelola aplikasi PJP |
| Header transaksi | `Authorization: Bearer`, `X-TIMESTAMP`, `X-SIGNATURE`, `X-PARTNER-ID` (maks 36), `X-EXTERNAL-ID` (maks 36), `CHANNEL-ID` (maks 5), `ORIGIN` opsional; B2B2C menambah `Authorization-Customer`, `X-DEVICE-ID` (wajib), `X-IP-ADDRESS`, `X-LATITUDE`, `X-LONGITUDE` | Gateway memvalidasi semua header sebelum logika bisnis |
| Signature transaksi | Tipe 1 simetris: HMAC_SHA512(clientSecret, stringToSign) dengan stringToSign = metode:endpointUrl:accessToken:hex-huruf-kecil(SHA-256(body diminify)):timestamp. Tipe 2 asimetris: SHA256withRSA tanpa komponen token. B2B2C hanya simetris | Minify body persis sama di kedua sisi; endpoint mencakup path dan query |
| Idempotency | `X-EXTERNAL-ID` tidak boleh dipakai ulang pada hari yang sama (409, case 00); `partnerReferenceNo` yang sudah sukses ditolak (409, case 01); parameter berbeda untuk referensi sama memberi 404, case 18 | Simpan kunci per hari dan per referensi; bedakan duplikat sukses dari pending |
| Status transaksi | Kode 00 sukses, 01 initiated, 02 paying, 03 pending, 04 refunded, 05 canceled, 06 failed, 07 not found (service code 36, POST `transfer/status`) | Pending/timeout diselesaikan lewat status inquiry, jangan kirim ulang buta |
| Respons | 200 sukses, 202 request in progress; 4xx pesan/bisnis; 401 token; 403 bisnis (limit, fraud, dana kurang); 404 bisnis/routing; 409 konflik; 429 terlalu banyak; 5xx sistem; 504 timeout dari issuer | Petakan ke kategori retry yang aman |
| Operasional | Hot DRC untuk API management dengan RTO dan RPO di bawah 1 jam; backup harian, mingguan, bulanan; retensi data dan log 10 tahun; FDS wajib; audit independen berkala; IP whitelisting dan WAF | Selaraskan dengan BCP dan arsip |
| Administrasi mitra | Penanggung jawab API 8 peran (1-2 orang per peran), pertukaran public key terenkripsi, whitelist IP, callback URL, pengelolaan key berasas kerahasiaan | Onboarding mitra dan manajemen key |

### Kode layanan yang terlihat
| Layanan | Kode |
|---|---|
| Token B2B / B2B2C | 73 / 74 |
| Transfer intrabank, interbank | 17, 18 |
| Request for payment, bulk interbank, notifikasi bulk | 19, 20, 21 |
| RTGS, SKNBI beserta notifikasi | 22, 23; 76, 75 |
| Transaction status inquiry (transfer) | 36 |

### Riwayat dan hubungan
- Dasar: [[PADG 23-15-2021 standar nasional open API pembayaran (SNAP)]] (pelaksana PBI 23/11/2021, lihat [[PBI 23-11-2021 standar nasional sistem pembayaran]]). Pengelolaan standar oleh ASPI sejak 1 September 2023 menurut halaman BI.

### Implikasi arsitektur dan operasi
- Kontrak API, versioning, tabel error: [[Sistem analis - kontrak API contract-first]]; uji fungsional dan verifikasi: [[Skenario uji - normal anomaly dan abnormal flow]]; keamanan pengembangan: [[Secure SDLC - keamanan dalam siklus pengembangan]]; zona gateway dan TLS: [[Metode zona jaringan dan lapis gateway]]; DR: [[BCP dan DR (BIA RTO-RPO strategi latihan)]].
- Halaman portal sendiri memuat kejanggalan contoh (versi HTTP 1.2, alamat IPv4 tidak valid): jangan menyalin contoh mentah.

### Yang belum terkonfirmasi
- **Nilai timeout, kebijakan retry, dan SLA waktu respons tidak tercantum** di halaman layanan yang dibaca; tidak ditemukan angka. Cek dokumen standar dan Guides setelah login.
- Masa berlaku token B2B2C: satu halaman menyebut 15 hari, berbeda jauh dari 900 detik pada B2B; konfirmasi di PDF.
- Rumus signature asimetris B2B pada satu bagian menyebut clientSecret padahal algoritmanya RSA; konfirmasi.
- Layanan lain (saldo, riwayat, transfer debit, QR/MPM, virtual account) dan setiap service code-nya tidak dibaca rinci.
- Putaran 2 (2026-10-30): memeriksa versi terbaru, struktur header, token, kode respons, idempotency; PDF standar tidak dibuka.

Sumber dibaca: ASPI, SNAP Developer Site (halaman Info, Keamanan, Administrasi, Transfer Kredit, Trigger Transfer, Transaction Status Inquiry), diakses 2026-10-30; Bank Indonesia, halaman SNAP dan PADG 23/15/PADG/2021, diakses 2026-10-30.
