---
node_id: met-arsitektur-n-tier-microservices
node_para: resource
title: Layering di dalam service dan pola antar-service
type: method
status: aktif
source: rekomendasi
updated: 2026-10-29
summary: Kapan n-tier, hexagonal, atau clean architecture dipakai di dalam service, jumlah lapis wajar, database per service, BFF, API composition, saga, batas service, dan aturan ketergantungan.
part_of: [Arsitektur IT]
relates: [Gaya arsitektur sistem dan jalur evolusinya, Metode komunikasi sinkron dan asinkron, Pemilihan jenis database berdasarkan pola akses, Metode zona jaringan dan lapis gateway, Sistem analis - kontrak API contract-first]
---
## Inti
- Di dalam satu service, **tiga lapis (handler, service/domain, repository) cukup** untuk hampir semua kasus; empat lapis bila domain kaya; lebih dari empat patut dicurigai.
- **CRUD sederhana tidak perlu** interface berlapis, mapper berlapis, dan use-case class per aksi; dua lapis (handler + repository) boleh.
- **Hexagonal/clean** dibenarkan saat logika domain kompleks, banyak adapter (kanal, mitra, penyedia yang bisa diganti), dan testabilitas domain tanpa infrastruktur jadi tuntutan.
- **Database per service**; tidak ada join lintas service dan tidak ada tabel bersama.
- Konsistensi lintas service **eventual** lewat saga; data yang butuh atomik tetap dalam satu service.
- **Hindari sinkron berantai**: kedalaman panggilan sinkron maksimal 2 (heuristik), dengan timeout dan circuit breaker.

## Detail
### Lapisan di dalam service
| Situasi | Struktur | Alasan |
|---|---|---|
| CRUD sederhana, service kecil | Handler + repository | Lapisan tambahan hanya menyalin data |
| Aturan bisnis sedang | Handler, service/domain, repository (3 lapis) | Pemisahan tanggung jawab cukup |
| Domain kompleks, banyak adapter | Hexagonal/clean: domain di tengah, port dan adapter di tepi | Domain bebas dari framework, mudah diuji |
| Lebih dari 4 lapis | Evaluasi ulang | Biasanya overengineering: perubahan satu field menyentuh banyak file |
Aturan arah: **ketergantungan menunjuk ke dalam** (handler -> domain; repository mengimplementasikan antarmuka milik domain bila memakai hexagonal). Controller tanpa logika bisnis; domain tanpa akses HTTP/SQL langsung.

### Batas service (bounded context)
- Potong per **kapabilitas bisnis** dan bahasa domain, bukan per tabel atau per lapisan teknis.
- Uji batas: perubahan bisnis biasa seharusnya menyentuh **satu service**. Bila tiap rilis menyentuh dua atau lebih, batas salah.
- Satu service dimiliki satu tim; satu tim boleh memiliki beberapa service.

### Data dan konsistensi
| Kebutuhan | Pola | Catatan |
|---|---|---|
| Data milik service | Database per service | Pilihan tipe di [[Pemilihan jenis database berdasarkan pola akses]] |
| Butuh data service lain | Panggil API, atau simpan salinan baca dari peristiwa | Salinan boleh basi; tetapkan toleransi |
| Alur multi-service (mis. pemesanan lalu pembayaran) | Saga: orkestrasi (koordinator pusat) atau koreografi (peristiwa) | Orkestrasi lebih mudah dilacak; koreografi mengurangi kopling tetapi sulit diikuti |
| Gagal di tengah | Transaksi kompensasi | Rancang kompensasi dan idempotensi sejak awal |
| Publikasi peristiwa andal | Outbox: tulis peristiwa di transaksi DB yang sama, kirim terpisah | Hindari dual write |
| Saldo, jatah, nomor unik | Tetap atomik dalam satu service | Jangan jadikan eventual |

### BFF dan API composition
| Pola | Dipakai bila | Hati-hati |
|---|---|---|
| BFF (backend for frontend) | Kanal berbeda (mobile, web, mitra) butuh bentuk data dan kebijakan berbeda | Satu BFF per kanal; jangan taruh logika bisnis di BFF |
| API composition | Query agregasi dari beberapa service dengan data kecil | Latensi mengikuti yang terlambat; tangani sebagian gagal; untuk gabungan besar pakai read model terpisah |
| Gateway | Autentikasi, rate limit, routing | Lihat [[Metode zona jaringan dan lapis gateway]] |

### Aturan ketergantungan antar-service
1. **Tanpa siklus** ketergantungan.
2. Sinkron hanya bila pemanggil **perlu jawaban sekarang**; selainnya asinkron ([[Metode komunikasi sinkron dan asinkron]]).
3. Kedalaman sinkron maksimal 2; rantai lebih panjang berarti batas atau pola salah.
4. Tiap panggilan punya **timeout, retry terbatas dengan backoff, circuit breaker, idempotensi**.
5. Kontrak dibuat eksplisit dan diversi ([[Sistem analis - kontrak API contract-first]]); perubahan tidak boleh mematahkan konsumen.
6. Service menyediakan degradasi anggun: tanpa dependensi non-kritis, jalur inti tetap hidup.

### Anti-pattern
Service per tabel; DB bersama; saga tanpa kompensasi; panggilan sinkron berantai empat service untuk satu layar; BFF berisi logika bisnis; clean architecture penuh untuk layanan CRUD lima endpoint.
