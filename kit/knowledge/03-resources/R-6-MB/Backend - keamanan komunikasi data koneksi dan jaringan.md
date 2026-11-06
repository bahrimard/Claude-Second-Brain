---
node_id: met-backend-keamanan-komunikasi-jaringan
node_para: resource
title: Backend - keamanan komunikasi data, koneksi, dan jaringan
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-06
summary: Mengamankan komunikasi dan jaringan backend: TLS dan mTLS, sertifikat, webhook bertanda tangan dengan perlindungan replay, zona dan segmentasi default deny, egress, akses manajemen, WAF dan anti-DoS.
part_of: [Backend engineering]
relates: [Metode zona jaringan dan lapis gateway, Secure SDLC - keamanan dalam siklus pengembangan, Backend - autentikasi otorisasi secret dan akses layanan, Backend - keamanan aplikasi dan sistem, Backend - message broker - memilih memakai dan mengamankan, Metode high availability dan scaling, ISO 27001 2022 Annex A kontrol]
---
## Inti
- **Setiap hop dienkripsi dan diautentikasi** (klien-edge, edge-layanan, layanan-layanan, layanan-data). "Jaringan internal" bukan alasan polos.
- **TLS 1.2 batas bawah, 1.3 diutamakan**; cipher lemah dimatikan. **mTLS** untuk antar-layanan sensitif dan mitra bernilai tinggi.
- **Default deny**: zona, segmentasi, aliran eksplisit, **internet tidak boleh langsung ke data layer**, egress dikontrol ([[Metode zona jaringan dan lapis gateway]]).
- **Pesan lintas batas kepercayaan ditandatangani dan tahan replay** (HMAC atau tanda tangan digital, cap waktu, nonce).
- **Akses manajemen lewat jalur terpisah**, autentikasi kuat, tanpa port administratif ke internet.
- **Tahan penyalahgunaan**: rate limit, batas ukuran, timeout, WAF, anti-DDoS.
- Klaim kunci **dicek ke sumber resmi 2026-11-03** (lihat Jejak verifikasi); sisanya praktik umum. Konfigurasi produk diverifikasi per versi.

## Detail
### Komunikasi per jalur
| Jalur | Kontrol minimum |
|---|---|
| Klien ke edge | TLS 1.2 atau 1.3, HSTS, sertifikat valid dan dirotasi, cipher modern |
| Edge ke layanan | TLS ke belakang (jangan berhenti di edge lalu polos), header terpercaya hanya dari gateway |
| Layanan ke layanan | mTLS atau token berumur pendek (identitas layanan), kebijakan izin per layanan ([[Backend - autentikasi otorisasi secret dan akses layanan]]) |
| Layanan ke database, cache, broker | TLS dengan verifikasi sertifikat, akun unik per layanan, jaringan privat |
| Webhook masuk | Verifikasi tanda tangan, cap waktu, dan batas replay; hanya dari sumber yang dikenal; idempotensi |
| Webhook dan API keluar ke mitra | TLS, tanda tangan bila ada kontrak, timeout, retry berbatas, allow-list tujuan |
| Batch dan transfer berkas (SFTP) | Kunci publik, bukan sandi; direktori terisolasi; checksum; enkripsi berkas bila sensitif |
| Akses administratif | VPN atau bastion dengan MFA, sesi direkam, sementara (just-in-time) bila memungkinkan |

### TLS dan sertifikat
1. Matikan SSL dan TLS versi lama; pilih suite modern dengan forward secrecy.
2. **Verifikasi sertifikat dan nama host di klien**, jangan menonaktifkan verifikasi "sementara".
3. Otomatisasi penerbitan dan pembaruan sertifikat; pantau masa berlaku; satu pemilik jelas.
4. Kunci privat di KMS atau penyimpanan aman, bukan di repo atau image.
5. Sematkan sertifikat (pinning) hanya bila ada proses rotasi yang aman; salah kelola dapat memutus layanan.
6. mTLS: CA internal atau mesh layanan, sertifikat berumur pendek, pencabutan atau rotasi terotomasi.

### Tanda tangan dan perlindungan replay (webhook dan pesan)
| Elemen | Praktik |
|---|---|
| Tanda tangan | HMAC dengan rahasia per mitra atau tanda tangan asimetris; hitung atas badan mentah dan cap waktu |
| Pembanding | Perbandingan waktu-konstan untuk hasil tanda tangan |
| Replay | Tolak cap waktu di luar jendela pendek; simpan id atau nonce yang sudah diterima untuk dedup |
| Rotasi rahasia | Dukungan dua rahasia aktif saat rotasi; kadaluarsa terjadwal |
| Kegagalan | Tolak dan catat tanpa membocorkan alasan rinci; peringatan bila lonjakan gagal |
| Idempotensi | Penerima aman terhadap kiriman ganda ([[Backend - kapan sinkron kapan asinkron kapan masuk antrean]]) |

### Zona, segmentasi, dan aturan aliran
| Hal | Aturan |
|---|---|
| Zona | Publik atau edge, DMZ, aplikasi, data, manajemen, dengan kepercayaan berbeda ([[Metode zona jaringan dan lapis gateway]]) |
| Aturan | Default deny; izin per sumber, tujuan, dan port; tinjau berkala dan hapus aturan tak terpakai |
| Data layer | Hanya dijangkau dari zona aplikasi; tanpa IP publik |
| Layanan terkelola cloud | Titik akhir privat atau kebijakan jaringan agar lalu lintas tidak lewat internet |
| Mikrosegmentasi | Kebijakan jaringan antar-workload (Kubernetes network policy, security group per layanan) |
| Egress | Daftar putih tujuan keluar (proxy atau firewall egress) untuk mencegah eksfiltrasi dan SSRF |
| Sumber awan | IP metadata dan layanan internal tidak dapat dijangkau dari kode yang menerima URL pengguna |
| DNS | Resolver terkontrol; hindari pengambilalihan subdomain; pantau perubahan |

### Gateway, WAF, dan anti-penyalahgunaan
| Kontrol | Fungsi |
|---|---|
| API gateway | Autentikasi, validasi skema, rate limit, routing, observabilitas; bukan logika bisnis |
| WAF | Perlindungan lapis pertama untuk pola serangan umum; bukan pengganti validasi di aplikasi |
| Rate limit dan kuota | Per identitas, IP, dan kunci API; respons 429 yang jelas; batas lebih ketat di endpoint login dan OTP |
| Batas ukuran dan timeout | Batas body, header, dan durasi koneksi; lindungi dari slowloris |
| Anti-DDoS | Layanan perlindungan di edge, kapasitas cadangan, rencana respons ([[Metode high availability dan scaling]]) |
| Bot dan penyalahgunaan | Deteksi pola otomatis, tantangan pada alur berisiko |
| CORS | Daftar putih origin, tanpa wildcard bersama kredensial |
| Header keamanan | HSTS, `X-Content-Type-Options`, `Content-Security-Policy` untuk halaman yang disajikan, `Referrer-Policy` |

### Akses koneksi dan manajemen
- **Tidak ada layanan manajemen di internet** (SSH, RDP, konsol basis data dan broker, dasbor).
- Akses melalui bastion atau VPN dengan MFA, akun individu, sesi tercatat, dan waktu terbatas.
- Pemisahan jaringan antar lingkungan; produksi tidak dapat dijangkau dari dev.
- Koneksi dari pihak ketiga (mitra, vendor) lewat jalur dan akun khusus dengan hak minimal dan masa berlaku.
- Pemantauan lalu lintas dan alarm untuk koneksi tak terduga ([[SRE dan observabilitas (SLI SLO alert postmortem)]]).

### Pengujian dan verifikasi
- Pindai konfigurasi TLS dan header di lingkungan nyata, bukan hanya di dev.
- Uji aturan jaringan: apa yang seharusnya ditolak benar-benar ditolak ([[Skenario uji - normal anomaly dan abnormal flow]], skenario negatif).
- Uji kegagalan sertifikat kedaluwarsa dan rotasi, tanda tangan salah, replay, dan payload berlebih.
- Tinjau aturan firewall dan kebijakan jaringan berkala; catat sebagai bukti kontrol ([[ISO 27001 2022 Annex A kontrol]]).

### Anti-pattern
TLS dilepas di edge lalu polos ke dalam; verifikasi sertifikat dimatikan; port administratif atau database terbuka ke internet; webhook tanpa tanda tangan; rahasia bersama untuk semua mitra; firewall "allow any" internal; tanpa egress control; CORS wildcard dengan kredensial; sertifikat kedaluwarsa karena tak ada pemilik.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| TLS 1.2 batas bawah, TLS 1.3 didukung; TLS 1.0 dan 1.1 dilarang (MUST NOT) | cocok | https://www.rfc-editor.org/rfc/rfc8996.html, https://csrc.nist.gov/pubs/sp/800/52/r2/final |
| TLS 1.3 (RFC 9846, menggantikan RFC 8446): tanpa RSA statis, kompresi, dan renegosiasi; forward secrecy | cocok | https://www.rfc-editor.org/info/rfc9846 |
| Webhook: HMAC-SHA256 atas cap waktu dan badan mentah, perbandingan waktu-konstan, jendela cap waktu (bawaan 5 menit), dua rahasia aktif saat rotasi, dedup lewat ID event (contoh penyedia, bukan standar) | cocok | https://docs.stripe.com/webhooks |
| SSRF: allow-list lebih baik daripada deny-list, blokir 169.254.169.254, nonaktifkan redirect, validasi IP setelah resolusi DNS | cocok | https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html |
| Layanan metadata EC2 di 169.254.169.254 (IPv6 fd00:ec2::254); IMDSv2 dapat diwajibkan | cocok | https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/configuring-instance-metadata-service.html |
| CORS: wildcard tidak boleh bersama kredensial | cocok | https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS (rujukan MDN; spesifikasi Fetch tidak dibaca langsung) |
| mTLS/mesh, pinning, HSTS dan header keamanan lain, WAF, anti-DDoS, SFTP berkunci publik | tak terverifikasi | (acuan umum; cek dokumentasi resmi produk dan versi yang dipakai) |

## Verifikasi (2026-11-05): belum
Kutipan RFC 8446 sudah diganti ke RFC 9846 (TLS 1.3, Proposed Standard, menggantikan RFC 8446) per 2026-11-06, dan catatan ini sudah diperbarui.

## Verifikasi (2026-11-06): pembaruan
Pembaruan: RFC 8446 (TLS 1.3) ternyata sudah obsolete dan digantikan RFC 9846 (sumber: rfc-editor.org). Kutipan di catatan perlu diganti ke RFC 9846, lalu diverifikasi ulang. Status tetap belum.
