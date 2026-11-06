---
node_id: met-backend-broker-pesan
node_para: resource
title: Backend - message broker: memilih, memakai, dan mengamankan
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-06
summary: Memilih broker (RabbitMQ, Kafka, antrean cloud, Redis), semantik pengiriman, partisi dan urutan, konfirmasi, retensi, skema pesan, pemantauan, dan pengamanan broker (TLS, autentikasi, ACL, isolasi jaringan).
part_of: [Backend engineering]
relates: [Metode komunikasi sinkron dan asinkron, Backend - kapan sinkron kapan asinkron kapan masuk antrean, Backend - keamanan komunikasi data koneksi dan jaringan, Backend - autentikasi otorisasi secret dan akses layanan, Metode high availability dan scaling, SRE dan observabilitas (SLI SLO alert postmortem)]
---
## Inti
- **Broker menjawab pola pesan, bukan tren**: antrean tugas (satu pesan, satu pekerja), pub-sub (satu pesan, banyak penerima), atau log kejadian dengan replay.
- **Semua broker praktis memberi at-least-once.** Exactly-once efektif = at-least-once + consumer idempoten ([[Backend - kapan sinkron kapan asinkron kapan masuk antrean]]).
- **Konfirmasi di dua sisi**: producer memastikan diterima broker (publisher confirm atau acks penuh); consumer ack **setelah** pekerjaan selesai.
- **Urutan hanya dijamin dalam satu partisi atau antrean dengan satu consumer**; bila penting, pilih kunci partisi per entitas.
- **Broker adalah aset sensitif**: autentikasi, enkripsi transit, izin per antrean, tak terjangkau dari internet, pesan tanpa rahasia mentah.
- Perilaku dan parameter berbeda per versi dan produk; **verifikasi ke dokumentasi versi yang dipakai** sebelum konfigurasi.

## Detail
### Memilih broker
| Kebutuhan | Pilihan umum | Catatan |
|---|---|---|
| Antrean tugas, routing fleksibel, volume sedang | RabbitMQ (AMQP) | Sederhana, exchange dan routing kaya, quorum queue untuk HA; bukan untuk menyimpan pesan lama |
| Throughput sangat tinggi, retensi, replay, banyak consumer atas log yang sama, event streaming | Kafka atau sejenis | Operasional lebih berat; urutan per partisi; consumer group; retensi berbasis waktu atau ukuran |
| Antrean sederhana tanpa mengoperasikan server | Antrean cloud terkelola (mis. layanan antrean penyedia cloud) | Batas fitur dan biaya per permintaan; periksa residensi data dan regulasi |
| Latensi sangat rendah, pesan boleh hilang, skala kecil | Redis (list, pubsub) | Ketahanan terbatas; stream lebih baik dari pubsub; bukan untuk pesan penting tanpa desain |
| Pesan ringan antar-layanan, nama subjek, cloud native | NATS dan sejenis | Cek kebutuhan persistensi (JetStream) |
| Hanya beberapa job terjadwal di satu aplikasi | Antrean berbasis tabel database | Murah dan transaksional dengan data; batasi skala |

Pilih yang paling sederhana yang memenuhi QAS. Menambah broker adalah keputusan arsitektur: **ADR berstatus usulan** (H9, H10).

### Konsep dan praktik per jenis
| Aspek | RabbitMQ | Kafka |
|---|---|---|
| Unit | Pesan di antrean, hilang setelah ack | Rekaman di log partisi, tetap sesuai retensi |
| Routing | Exchange (direct, topic, fanout, headers) | Topic dan partisi, kunci pesan menentukan partisi |
| Skala consumer | Competing consumers pada satu antrean | Consumer group; maksimum paralel = jumlah partisi |
| Konfirmasi producer | Publisher confirms, pesan dan antrean durable | `acks` penuh, replikasi memadai, producer idempoten |
| Konfirmasi consumer | Ack manual setelah selesai, prefetch terbatas | Commit offset setelah selesai (bukan sebelum) |
| Retry dan DLQ | Antrean retry bertingkat dan dead-letter exchange (pada quorum queue, dead-letter bawaan at-most-once; at-least-once perlu diaktifkan lewat policy) | Topic retry dan topic DLQ ditangani aplikasi |
| Urutan | Per antrean dengan satu consumer | Per partisi |
| HA | Quorum queue, klaster dengan jumlah ganjil | Replikasi partisi, jumlah replika sinkron minimal |
| Retensi | Singkat (antrean bukan penyimpanan) | Panjang, replay dimungkinkan |

### Desain topic dan antrean
1. **Satu antrean per jenis pekerjaan atau per consumer logis**, bukan satu antrean untuk semuanya.
2. Nama konsisten dan stabil (domain.entitas.aksi); versi skema ada di pesan atau di nama.
3. **Skema pesan** didefinisikan (JSON Schema, Avro, Protobuf), divalidasi consumer, dan berubah dengan aturan kompatibilitas (tambah field opsional, jangan ubah makna).
4. **Id pesan dan id korelasi** selalu ada; cap waktu UTC; versi skema.
5. **Ukuran pesan kecil**; payload besar disimpan di penyimpanan objek dan pesan hanya membawa referensi.
6. **Retensi dan TTL** ditetapkan; pesan basi tidak diproses (TTL) bila tak berguna lagi.
7. Partisi dan kunci dipilih agar distribusi merata dan urutan per entitas terjaga; hindari hot partition.

### Operasi dan pemantauan
| Metrik | Arti |
|---|---|
| Panjang antrean dan **umur pesan tertua** | Konsumen tertinggal atau macet |
| Laju masuk lawan laju keluar | Kapasitas konsumen cukup atau tidak |
| Jumlah DLQ dan alasan | Kualitas pemrosesan; alarm bila bertambah |
| Redelivery dan retry | Konsumen gagal atau tidak idempoten |
| Lag consumer group (log) | Ketertinggalan membaca |
| Penggunaan disk, memori, koneksi, alarm sumber daya broker | Broker mendekati batas |
| Gagal autentikasi atau izin | Kemungkinan salah konfigurasi atau serangan |

Siapkan runbook: cara menguras antrean, memutar ulang DLQ (dengan idempotensi), menambah consumer, dan memulihkan klaster ([[BCP dan DR (BIA RTO-RPO strategi latihan)]]).

### Keamanan broker (wajib)
| Domain | Kontrol |
|---|---|
| Jaringan | Broker di zona data atau pesan, tidak terbuka ke internet; hanya aplikasi dan konsol manajemen terizin yang bisa terhubung; port manajemen di jalur terpisah ([[Metode zona jaringan dan lapis gateway]]) |
| Enkripsi transit | TLS untuk klien dan antar-node klaster; mTLS bila memungkinkan; sertifikat dikelola dan dirotasi |
| Autentikasi | Akun atau sertifikat unik per layanan; tanpa akun bawaan atau tamu; kredensial dari secret manager |
| Otorisasi | Izin per antrean, topic, atau vhost dengan hak minimal (producer hanya tulis, consumer hanya baca); pisah vhost atau namespace per domain atau tenant |
| Konsol manajemen | Hanya di jaringan manajemen, dengan autentikasi kuat dan MFA bila tersedia |
| Data pesan | Tanpa secret dan PII mentah; enkripsi tingkat aplikasi untuk muatan sensitif; enkripsi disk broker bila menyimpan data sensitif |
| Integritas | Tanda tangan atau HMAC untuk pesan lintas batas kepercayaan, dengan cap waktu dan nonce |
| Audit | Catat perubahan konfigurasi, pembuatan akun, dan akses administratif |
| Ketersediaan | Klaster dengan replikasi, batas sumber daya, dan perlindungan dari banjir pesan (kuota, rate limit, ukuran maksimum) |
| Patch | Broker dan pustaka klien diperbarui sesuai kebijakan dependensi ([[Secure SDLC - keamanan dalam siklus pengembangan]]) |

Pola keamanan komunikasi lebih luas ada di [[Backend - keamanan komunikasi data koneksi dan jaringan]] dan manajemen identitas layanan di [[Backend - autentikasi otorisasi secret dan akses layanan]].

### Anti-pattern
Ack otomatis sebelum selesai; broker dengan akun default dan port publik; satu akun untuk semua layanan; tidak ada DLQ; antrean tak berbatas; menyimpan data jangka panjang di antrean; commit offset sebelum proses; pesan memuat PII atau token; konsumsi tanpa idempotensi; konsol manajemen terbuka ke luar.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| Quorum queue = antrean replikasi berbasis Raft untuk HA; ukuran grup disarankan ganjil (klaster jumlah ganjil) | cocok | https://www.rabbitmq.com/docs/quorum-queues |
| Quorum queue kurang cocok untuk backlog sangat panjang (antrean bukan penyimpanan) | cocok | https://www.rabbitmq.com/docs/quorum-queues |
| Dead-letter pada quorum queue bawaannya at-most-once; at-least-once perlu policy (ditambahkan ke tabel) | dikoreksi | https://www.rabbitmq.com/docs/quorum-queues, https://www.rabbitmq.com/docs/dlx |
| Publisher confirms; ack consumer manual setelah selesai (auto-ack tidak aman); prefetch membatasi pesan tanpa ack; consumer harus idempoten | cocok | https://www.rabbitmq.com/docs/confirms |
| Dead-letter exchange dipicu penolakan tanpa requeue, TTL, batas panjang, batas pengiriman | cocok | https://www.rabbitmq.com/docs/dlx |
| Kafka: urutan hanya dalam satu partisi; kunci sama menuju partisi sama; paralelisme consumer dibatasi jumlah partisi | cocok | https://kafka.apache.org/082/getting-started/introduction/, https://kafka.apache.org/41/operations/basic-kafka-operations/ |
| Kafka: acks=all menunggu replika sinkron; producer idempoten (acks=all, retries>0, max.in.flight<=5; aktif bawaan sejak Kafka 3.0); min.insync.replicas dipasangkan dengan acks=all (umum RF 3, min 2) | cocok | https://kafka.apache.org/41/configuration/producer-configs/ dan sumber kode https://github.com/apache/kafka (halaman kafka.apache.org tidak dapat dibuka langsung, dibaca lewat ringkasan pencarian) |
| Redis Pub/Sub at-most-once, Streams persisten dan mendukung ack | cocok | https://redis.io/docs/latest/develop/pubsub/, https://redis.io/docs/latest/develop/data-types/streams/ |
| NATS inti tanpa persistensi, JetStream menambah persistensi | cocok | https://docs.nats.io/nats-concepts/jetstream |
| Antrean cloud terkelola (batas fitur, biaya), exchange direct/topic/fanout/headers, commit offset setelah selesai | tak terverifikasi | (bergantung penyedia dan versi; cek dokumentasi resmi) |

## Verifikasi (2026-11-05): belum
Tidak mengutip standar atau produk tertentu. Isinya praktik umum. Perlu keputusan pemilik: diterima sebagai praktik umum, atau dicek ke dokumentasi tiap broker.
Status `verified` tetap belum sampai alasan ini tertutup.

## Verifikasi (2026-11-06)
Kriteria praktik umum: referensi resmi atau terkemuka menjelaskan topik ini sebagai praktik umum. Detail spesifik organisasi ini tidak diverifikasi dan tetap menjadi praktik internal.
- RabbitMQ, Consumer Acknowledgements and Publisher Confirms: https://www.rabbitmq.com/docs/confirms
