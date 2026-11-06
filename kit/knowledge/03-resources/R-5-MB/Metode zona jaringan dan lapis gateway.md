---
node_id: met-arsitektur-zona-gateway
node_para: resource
title: Metode zona jaringan dan lapis gateway
type: method
status: aktif
source: rekomendasi
updated: 2026-10-29
summary: Menentukan zona (publik, aplikasi, data, manajemen, DMZ), aturan aliran, jumlah lapis gateway, tanggung jawab tiap lapis, mTLS, dan anti-pattern gateway.
part_of: [Arsitektur IT]
relates: [ISO 27001 2022 Annex A kontrol, Layering di dalam service dan pola antar-service, Secure SDLC - keamanan dalam siklus pengembangan, Metode high availability dan scaling, Sistem analis - kontrak API contract-first]
depends_on: []
maps_to: []
---
## Inti
- Pisahkan jaringan menjadi zona menurut **tingkat kepercayaan dan fungsi**: publik, aplikasi, data, manajemen, dan DMZ bila ada layanan yang menghadap luar.
- Aturan emas: **internet tidak boleh langsung ke data layer**; setiap aliran melewati zona di antaranya dan diizinkan eksplisit (default deny).
- **Satu gateway cukup** untuk sistem kecil dengan satu pintu masuk; beberapa lapis dibenarkan bila ada tenant, mitra, atau layanan internal banyak.
- Gateway menangani hal lintas-layanan (authN, rate limit, validasi, routing, observabilitas), **bukan logika bisnis**.
- Antar-layanan sensitif gunakan **mTLS**; akses manajemen lewat jalur terpisah dan terautentikasi kuat.
- Gateway adalah SPOF potensial: rancang redundan.

## Detail
### Zona dan fungsinya
| Zona | Isi | Boleh diakses dari |
|---|---|---|
| Publik / edge | WAF, reverse proxy, API gateway edge | Internet |
| DMZ | Layanan yang harus terjangkau luar (portal mitra, callback) | Internet terbatas, ke aplikasi lewat aturan ketat |
| Aplikasi | Layanan bisnis, worker | Gateway, antar-layanan terizin |
| Data | Database, cache, antrean | Hanya zona aplikasi pada port tertentu |
| Manajemen | Bastion, CI/CD, monitoring, secret manager | Staf terotorisasi (VPN, MFA) |

### Aturan aliran
| Dari | Ke | Status |
|---|---|---|
| Internet | Publik / DMZ | Diizinkan (443) |
| Internet | Aplikasi atau data | **Dilarang** |
| Publik | Aplikasi | Hanya lewat gateway |
| Aplikasi | Data | Diizinkan per layanan dan port |
| Data | Internet | Dilarang (egress dikontrol) |
| Manajemen | Semua zona | Diizinkan terbatas, tercatat |
| Aplikasi | Internet | Allowlist egress (mitra, penyedia pesan) |

### Satu gateway lawan beberapa lapis
| Opsi | Kapan | Trade-off |
|---|---|---|
| Satu gateway edge | Sistem kecil, satu kelompok klien | Sederhana; semua kebijakan satu tempat, SPOF jika tak redundan |
| Edge + gateway internal | Beberapa domain layanan, kebijakan berbeda per domain | Isolasi lebih baik; hop dan operasi bertambah |
| Service mesh | Banyak microservice, butuh mTLS dan telemetri seragam | Kompleksitas operasi tinggi; jangan untuk skala kecil |

### Tanggung jawab per lapis
| Kontrol | WAF/proxy | Gateway edge | Gateway internal / mesh |
|---|---|---|---|
| authN | - | Token, kunci API | Identitas layanan (mTLS) |
| authZ kasar | - | Ya (cakupan) | Ya (antar-layanan) |
| Rate limit | Anti-DDoS dasar | Per klien | Per layanan |
| Validasi | Pola serangan umum | Skema dan ukuran | Kontrak layanan |
| Routing | - | Ya | Ya |
| Observabilitas | Log akses | Log, metrik, trace id | Trace dan metrik antar-layanan |
| TLS | Terminasi | Terminasi atau lanjut | mTLS |

Otorisasi detail (hak atas data tertentu) tetap di layanan, bukan di gateway.

### Segmentasi dan mTLS
- Segmentasi dengan VLAN atau subnet, firewall, dan security group per zona; hindari satu jaringan datar.
- mTLS: sertifikat per layanan, rotasi otomatis, pencabutan jelas. Tanpa rotasi, mTLS menjadi beban operasional.
- Zona manajemen tidak boleh dapat dijangkau dari internet; gunakan bastion atau VPN dengan MFA.

### Kontrol terkait
Kontrol keamanan jaringan, segregasi jaringan, dan keamanan layanan jaringan pada Annex A relevan di sini; lihat ISO 27001 2022 Annex A kontrol (rujuk penomoran resmi saat audit).

### Anti-pattern
- **Gateway jadi god service**: transformasi bisnis, orkestrasi proses, dan akses data di dalamnya.
- Logika bisnis atau aturan otorisasi data di gateway.
- Satu jaringan datar; database dapat dijangkau dari DMZ.
- Gateway tunggal tanpa redundansi, atau tanpa log terpusat.
- Aturan firewall "any to any" sementara yang tidak pernah dicabut.
