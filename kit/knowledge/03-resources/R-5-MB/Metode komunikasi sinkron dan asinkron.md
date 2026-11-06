---
node_id: met-arsitektur-komunikasi-sync-async
node_para: resource
title: Metode komunikasi sinkron dan asinkron
type: method
status: aktif
source: rekomendasi
updated: 2026-10-29
summary: Panduan memilih REST/gRPC lawan pesan, producer-consumer lawan pub-sub, praktik RabbitMQ (ack, DLQ, retry), idempotency, outbox, tabel keputusan, dan anti-pattern.
part_of: [Arsitektur IT]
relates: [Gaya arsitektur sistem dan jalur evolusinya, Layering di dalam service dan pola antar-service, Metode arsitektur notifikasi, Metode caching - kapan di mana dan batasnya, Sistem analis - kontrak API contract-first]
depends_on: []
maps_to: []
---
## Inti
- **Sinkron** bila pemanggil butuh jawaban sekarang untuk melanjutkan (validasi, baca data, otorisasi). **Asinkron** bila pekerjaan boleh selesai nanti atau pengirim tidak perlu menunggu.
- Producer-consumer (antrean): **satu pesan diproses satu consumer**, untuk membagi beban kerja. Pub-sub (topic): **satu pesan ke banyak pihak**, untuk menyebarkan peristiwa.
- Broker apa pun memberi at-least-once; **exactly-once praktis = at-least-once + consumer idempoten**.
- Wajib ada dead-letter queue (DLQ), retry dengan backoff, dan batas percobaan. Pesan yang gagal tanpa DLQ hilang diam-diam atau memutar tanpa henti.
- Menulis ke DB lalu publish pesan perlu **outbox pattern**; tanpa itu salah satunya bisa gagal sendirian.
- Hindari rantai sinkron panjang: availability turun mengikuti perkalian, latensi menumpuk.

## Detail
### Sinkron lawan asinkron
| Kebutuhan | Pilihan | Alasan |
|---|---|---|
| Jawaban langsung ke pengguna (cek akun, login) | Sinkron REST | Hasil dibutuhkan saat itu juga |
| Antar-layanan internal, latensi rendah, kontrak ketat | Sinkron gRPC | Skema biner bertipe, efisien |
| Pekerjaan lama (laporan, rekonsiliasi, cetak) | Asinkron | Pengguna tidak perlu menunggu |
| Notifikasi, sinkronisasi antar sistem | Asinkron | Tahan gangguan sementara penerima |
| Lonjakan beban perlu diratakan | Asinkron (antrean) | Antrean jadi penyangga |
| Transaksi yang harus konsisten saat itu | Sinkron, dalam satu batas transaksi | Jangan dipecah lewat pesan tanpa desain kompensasi |

### Producer-consumer lawan publisher-subscriber
| Aspek | Producer-consumer | Pub-sub |
|---|---|---|
| Penerima | Satu dari banyak consumer (competing consumers) | Semua subscriber |
| Tujuan | Bagi kerja, ratakan beban | Sebar peristiwa, fan-out |
| Contoh | Antrean kirim email, antrean rekonsiliasi | Peristiwa "pembayaran selesai" ke audit, notifikasi, laporan |
| Skala | Tambah consumer | Tiap subscriber punya antrean sendiri |

### RabbitMQ
| Komponen | Praktik |
|---|---|
| Exchange direct | Routing berdasar kunci persis; antrean tugas tertentu |
| Exchange topic | Pola kunci bertitik; langganan selektif per kategori peristiwa |
| Exchange fanout | Siarkan ke semua antrean terikat; fan-out sederhana |
| Queue | Durable untuk pesan penting; pesan persistent; pertimbangkan quorum queue untuk HA (perlu verifikasi sesuai versi) |
| Ack | **Ack manual setelah pekerjaan selesai**, bukan saat diterima |
| Prefetch | Batasi pesan tak ter-ack per consumer (mulai kecil, contoh 10 sampai 50, lalu ukur) |
| Dead-letter | Pesan ditolak atau kedaluwarsa dialihkan ke DLQ untuk diselidiki |
| Retry | Antrean retry dengan TTL bertingkat (backoff), lalu DLQ setelah batas percobaan |
| TTL | Pada pesan atau antrean agar pesan basi tidak diproses |

### Keandalan
- **Idempotency consumer**: simpan kunci pesan yang sudah diproses (atau buat operasi idempoten secara alami) agar duplikat tidak menggandakan efek.
- **Pesanan pesan**: urutan global tidak dijamin saat ada banyak consumer atau retry. Bila urutan penting, partisi per kunci entitas satu consumer, atau sertakan versi dan abaikan yang usang.
- **Outbox pattern**: tulis data dan pesan ke tabel outbox dalam satu transaksi DB; proses terpisah membaca outbox dan publish, lalu menandai terkirim. Hasilnya at-least-once yang aman.
- **Kafka dan broker log**: lebih tepat bila perlu retensi dan replay peristiwa, throughput sangat tinggi, atau banyak consumer membaca log yang sama. Untuk antrean tugas biasa, RabbitMQ lebih sederhana.

### Tabel keputusan ringkas
| Pertanyaan | Ya | Tidak |
|---|---|---|
| Pemanggil butuh hasil sekarang? | Sinkron | Asinkron |
| Satu pesan satu pekerja? | Antrean | Topic |
| Perlu replay riwayat? | Broker log | Broker antrean |
| Duplikat berbahaya? | Idempotency wajib | Tetap disarankan |
| Tulis DB dan publish harus konsisten? | Outbox | Publish langsung boleh |

### Anti-pattern
- **Antrean sebagai database**: menyimpan pesan berhari-hari dan mengkueri isinya.
- **Sinkron berantai**: A memanggil B memanggil C; tiga layanan 99,9 persen serial menjadi sekitar 99,7 persen.
- **Tanpa DLQ** atau retry tanpa batas dan tanpa backoff (badai retry).
- Ack otomatis sebelum selesai; pesan hilang saat consumer jatuh.
- Pesan berisi payload besar atau data sensitif mentah; kirim referensi dan batasi PII.
