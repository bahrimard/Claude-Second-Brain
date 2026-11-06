---
node_id: met-backend-konkurensi-resiliensi
node_para: resource
title: Backend - konkurensi, resiliensi, dan transaksi
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
summary: Model konkurensi (thread, async I/O), connection pool, timeout, retry dengan backoff, circuit breaker, bulkhead, backpressure, locking dan isolasi transaksi, serta idempotensi di level kode.
part_of: [Backend engineering]
relates: [Backend - standar kode ahli layering dan API, Backend - kapan sinkron kapan asinkron kapan masuk antrean, Metode high availability dan scaling, Sistem analis - desain database efisien, SRE dan observabilitas (SLI SLO alert postmortem), Quality Attribute Scenario dan utility tree]
---
## Inti
- **Paham model konkurensi bahasa yang dipakai** (thread dan lock, event loop, goroutine, coroutine, virtual thread); jangan campur gaya yang saling mengganggu, mis. I/O sinkron di event loop.
- **Setiap panggilan keluar punya timeout**, dan total waktu permintaan punya deadline yang diteruskan ke bawah. Tanpa timeout, satu dependensi lambat menghabiskan semua thread.
- **Retry hanya untuk operasi idempoten dan kegagalan sementara**, dengan backoff eksponensial plus jitter dan batas percobaan. Retry tanpa batas menyerang diri sendiri.
- **Lindungi dependensi dan diri sendiri**: circuit breaker, bulkhead, batas konkurensi, backpressure.
- **Pool dihitung dari kapasitas**: total koneksi DB semua instance tidak boleh melebihi kapasitas database.
- **Tanpa state lokal penting** di proses; state bersama lewat database, cache, atau antrean.

## Detail
### Model konkurensi dan jebakannya
| Model | Cocok untuk | Jebakan |
|---|---|---|
| Thread per permintaan (pool) | Aplikasi I/O sedang, kode sinkron sederhana | Pool habis saat dependensi lambat; state bersama butuh sinkronisasi |
| Event loop async | I/O banyak, koneksi banyak | Satu panggilan memblokir atau CPU berat menghentikan semua |
| Goroutine atau coroutine | Banyak tugas ringan | Kebocoran tugas tanpa pembatalan; tanpa context dan deadline |
| Worker pool terpisah | Pekerjaan CPU berat atau lambat | Antrean internal tanpa batas memakan memori |
| Proses terpisah (worker dari antrean) | Pekerjaan lama, beban berbeda | Perlu idempotensi dan pemantauan antrean |

Aturan: **data bersama yang dapat diubah dilindungi atau dihindari**; utamakan struktur tak-berubah dan pesan antar tugas. Pembatalan dan pembersihan sumber daya dirancang (context, cancellation token, `try-with-resources`, `defer`, `finally`).

### Timeout, retry, dan teman-temannya
| Mekanisme | Aturan praktis |
|---|---|
| Timeout koneksi dan baca | Setel eksplisit pada setiap klien (HTTP, DB, cache, broker); nilai dari SLO dan p99 dependensi |
| Deadline total | Anggaran waktu permintaan; dependensi hilir mendapat sisa waktu, bukan timeout penuh baru |
| Retry | Hanya kegagalan sementara (jaringan, 503, timeout) untuk operasi idempoten; backoff eksponensial dengan jitter; batas percobaan kecil; jangan retry pada 4xx |
| Retry bersarang | Satu lapis yang melakukan retry; jangan lapis di tiap tingkat (perkalian badai retry) |
| Circuit breaker | Buka setelah ambang gagal, setengah terbuka untuk menguji; kembalikan gagal cepat atau fallback aman |
| Bulkhead | Pool atau semaphore terpisah per dependensi supaya satu yang macet tidak menghabiskan semua |
| Rate limit dan load shedding | Tolak lebih awal (429 atau 503) saat jenuh daripada runtuh; prioritaskan permintaan penting |
| Backpressure | Konsumen lambat memberi sinyal; antrean dan buffer berbatas |
| Fallback | Hanya bila hasilnya aman dan jujur (cache basi yang diberi label, mode terbatas); jangan fallback yang diam-diam salah untuk data finansial |
| Graceful degradation | Fitur non-kritis dimatikan dulu, inti dipertahankan |

### Connection pool
1. Ukuran pool = kapasitas yang dibutuhkan, bukan "sebanyak mungkin". Total semua instance harus di bawah batas koneksi database (sisakan ruang admin dan migrasi).
2. Atur batas waktu menunggu koneksi, umur maksimum, dan validasi; deteksi kebocoran (koneksi tak dikembalikan).
3. Pool terpisah untuk beban berbeda (laporan lawan transaksional) agar laporan tidak mencekik transaksi.
4. Kredensial koneksi dari secret manager, akun database per layanan dengan hak minimal ([[Backend - autentikasi otorisasi secret dan akses layanan]]).

### Transaksi, locking, dan isolasi
| Kebutuhan | Pendekatan |
|---|---|
| Mencegah update tertimpa | Optimistic locking (kolom versi); retry atau 409 saat konflik |
| Mutex di data tertentu | `SELECT ... FOR UPDATE` atau lock per baris, urutan lock konsisten untuk mencegah deadlock, durasi pendek |
| Unik bisnis | Constraint unik; tangani pelanggaran sebagai hasil idempoten |
| Isolasi | Mulai dari default; naikkan ke tingkat lebih ketat hanya untuk invarian yang membutuhkan, dan ukur dampaknya |
| Beberapa layanan | Hindari transaksi terdistribusi; pakai saga dengan aksi kompensasi, atau outbox ([[Backend - kapan sinkron kapan asinkron kapan masuk antrean]]) |
| Pekerjaan terjadwal | Satu pemegang saja (lock terdistribusi dengan TTL atau scheduler tunggal), idempoten bila terjalankan dua kali |
| Counter dan stok | Operasi atomik di database; jangan baca-ubah-tulis di aplikasi tanpa penjaga |

### Idempotensi di level kode
- Operasi yang mengubah state menerima kunci idempotensi dari klien atau diturunkan dari data; hasil pertama disimpan dan diputar ulang untuk duplikat.
- Simpan kunci pemrosesan dan efek dalam satu transaksi agar tidak ada celah di antaranya.
- Operasi alami idempoten (upsert, set ke nilai, hapus berdasarkan id) lebih disukai daripada inkremen.

### Uji dan ukur
- Uji kegagalan: dependensi lambat, putus, mengembalikan sampah; instance dimatikan di tengah pekerjaan; pesan terkirim dua kali ([[Skenario uji - normal anomaly dan abnormal flow]], skenario abnormal).
- Uji beban dan stress untuk menemukan titik jenuh; pantau saturasi pool, antrean, dan thread ([[SRE dan observabilitas (SLI SLO alert postmortem)]]).
- Dokumentasikan perilaku saat gagal sebagai bagian QAS ([[Quality Attribute Scenario dan utility tree]]).
