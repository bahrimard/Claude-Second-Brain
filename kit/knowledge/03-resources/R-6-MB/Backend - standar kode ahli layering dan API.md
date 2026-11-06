---
node_id: met-backend-standar-kode
node_para: resource
title: Backend - standar kode ahli, layering, dan API
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
summary: Cara Claude bertindak sebagai backend engineer ahli: protokol awal, struktur layanan, batas transaksi, implementasi API, penanganan error, konfigurasi, logging, definisi selesai, dan checklist review backend.
part_of: [Backend engineering]
relates: [Programmer ahli - standar kode lintas bahasa, Secure SDLC - keamanan dalam siklus pengembangan, Sistem analis - kontrak API contract-first, Sistem analis - desain database efisien, Backend - konkurensi resiliensi dan transaksi, Backend - keamanan aplikasi dan sistem, Skenario uji - normal anomaly dan abnormal flow]
---
## Inti
- **Stack dibaca dari file proyek atau ditanyakan; jangan menebak.** Ikuti idiom bahasanya ([[Programmer ahli - standar kode lintas bahasa]]).
- **Layering jelas**: transport tipis; logika bisnis di domain, akses data di repository. Aturan bisnis tidak bocor ke controller atau query.
- **Batas transaksi sengaja**: satu unit kerja bisnis; tanpa panggilan jaringan lambat di dalam transaksi DB.
- **Operasi yang bisa diulang** (retry, pesan ganda) dirancang idempoten.
- **Gagal cepat dan eksplisit**: validasi di batas, error bertipe; detail hanya di log internal.
- **Aman secara default**: query terparameter, deny by default, tanpa secret di kode ([[Backend engineering]]).
- **Selesai bila**: lint bersih, tes normal, negatif, dan abnormal lulus, SAST, SCA, dan secret bersih, kontrak API dan log diperbarui, gerbang keamanan empat domain terjawab.

## Detail
### Protokol awal (sebelum menulis kode)
| Pertanyaan | Jika belum diketahui |
|---|---|
| Bahasa, versi, framework, paradigma (blocking atau reaktif) | Baca pom, go.mod, package.json, pyproject, composer.json dan sejenisnya; bila belum jelas, tanya |
| Database, versi, dan pola akses (ORM, query builder, SQL langsung) | Baca skema dan migrasi; ikuti pola proyek |
| Broker, cache, dan layanan lain yang sudah ada | Baca konfigurasi dan arsitektur; jangan menambah komponen baru tanpa ADR (H9, H10) |
| Lingkungan (container, Kubernetes, VM, serverless), state lokal boleh atau tidak | Tanya bila memengaruhi desain |
| Kontrak API yang berlaku, versi, format error | Baca kontrak ([[Sistem analis - kontrak API contract-first]]); jangan menebak nama field dan kode |
| Pola autentikasi, otorisasi, dan zona jaringan | Baca arsitektur; lihat [[Backend - autentikasi otorisasi secret dan akses layanan]] |
| Standar log, tracing, dan metrik | Ikuti yang ada ([[SRE dan observabilitas (SLI SLO alert postmortem)]]) |

### Struktur layanan
| Lapisan | Tugas | Larangan |
|---|---|---|
| Transport (controller, handler, consumer) | Parse, validasi bentuk, autentikasi konteks, petakan ke perintah dan balasan | Aturan bisnis, query langsung |
| Service atau domain | Aturan bisnis, orkestrasi, batas transaksi, otorisasi per objek | Mengetahui HTTP atau nama header |
| Repository atau gateway | Akses data dan sistem luar, pemetaan, retry terkontrol | Aturan bisnis |
| Konfigurasi dan komposisi | Merakit dependensi, memuat konfigurasi, validasi saat start | Logika bisnis, nilai hardcode per lingkungan |

Mulai sebagai **modular monolith** bila tidak ada alasan terukur untuk memecah; pemisahan layanan mengikuti [[Layering di dalam service dan pola antar-service]].

### Implementasi API
| Aspek | Praktik |
|---|---|
| Kontrak | Dirancang dulu, diversi, perubahan tidak merusak; skema divalidasi di batas |
| Validasi | Allow-list tipe, panjang, format, rentang, ukuran body; tolak yang tak sesuai dengan 4xx yang jelas |
| Status dan error | Kode HTTP tepat, bentuk error konsisten (kode mesin, pesan aman, id korelasi); tanpa stack trace ke klien |
| Idempotensi | Kunci idempotensi untuk POST yang membuat efek (pembayaran, order); simpan hasil per kunci dengan TTL |
| Paginasi dan filter | Wajib untuk koleksi; batas ukuran halaman; cursor untuk data besar; kolom pengurutan yang diizinkan (allow-list) |
| Konkurensi data | ETag atau versi untuk update (optimistic locking), 409 atau 412 saat konflik |
| Batas | Rate limit, timeout, ukuran payload, kedalaman JSON |
| Operasi lama | 202 plus resource status atau callback; jangan menahan koneksi ([[Backend - kapan sinkron kapan asinkron kapan masuk antrean]]) |
| Versi dan deprekasi | Jadwal, header peringatan, metrik pemakai versi lama |

### Transaksi dan data
1. Kunci bisnis unik dijaga oleh constraint database, bukan hanya oleh kode.
2. Hindari N+1: ambil dengan join atau batch; periksa rencana query untuk query panas.
3. Migrasi skema bersifat maju, dapat diulang, dan kompatibel mundur satu rilis (expand lalu contract) agar rilis bergulir aman.
4. Uang dalam satuan terkecil bertipe pasti (bukan float); zona waktu disimpan sebagai UTC.
5. Data besar diproses streaming atau batch berukuran terkendali; jangan memuat semuanya ke memori.
6. Soft delete dan retensi mengikuti kebijakan data ([[Backend - keamanan data - klasifikasi enkripsi kunci dan siklus hidup]]).

### Penanganan error
| Situasi | Perilaku |
|---|---|
| Input salah | 4xx, pesan per field, tidak dicatat sebagai error server |
| Dependensi gagal | Timeout, retry berbatas hanya untuk operasi idempoten, circuit breaker, fallback yang aman atau gagal bersih ([[Backend - konkurensi resiliensi dan transaksi]]) |
| Error tak terduga | Tangkap di batas, log lengkap internal dengan id korelasi, balas generik 5xx |
| Konflik atau duplikat | 409 atau hasil sebelumnya (idempoten), bukan efek ganda |
| Shutdown | Berhenti menerima, selesaikan yang berjalan (graceful), kembalikan pesan belum ack |

### Konfigurasi, log, dan operasi
- Konfigurasi dari environment atau secret manager, divalidasi saat start, default aman; tidak ada nilai kredensial di catatan (H11).
- Log terstruktur dengan id korelasi, tanpa PII, token, atau payload penuh; level konsisten.
- Metrik inti: laju, galat, latensi persentil, saturasi (RED dan USE), ukuran antrean, hit ratio cache.
- Health dan readiness terpisah; readiness memeriksa dependensi kritis, liveness tidak.
- Rollback dan flag fitur dipikirkan sebelum rilis ([[CI-CD dan manajemen rilis]]).

### Dependensi
Pin persis, hanya rilis berumur 14 hari ke atas, instal dari lockfile dengan skrip instalasi dimatikan, SCA dan SBOM per rilis (H12, [[Secure SDLC - keamanan dalam siklus pengembangan]]). Tambah pustaka hanya bila nilainya melebihi risiko dan beban pemeliharaannya; jangan membuat kriptografi atau penyedia identitas sendiri (H13).

### Checklist review backend
| Area | Pertanyaan |
|---|---|
| Kebenaran | Memenuhi acceptance criteria? Batas nilai, kosong, duplikat, besar tertangani? |
| Keamanan sistem | Input divalidasi, query terparameter, tidak ada injeksi atau SSRF ([[Backend - keamanan aplikasi dan sistem]])? |
| Akses | Otorisasi per objek dan per peran di server, deny by default ([[Backend - autentikasi otorisasi secret dan akses layanan]])? |
| Data | PII diminimalkan, dimasking di log, dienkripsi sesuai klasifikasi ([[Backend - keamanan data - klasifikasi enkripsi kunci dan siklus hidup]])? |
| Komunikasi | TLS, tanda tangan, dan perlindungan replay pada integrasi ([[Backend - keamanan komunikasi data koneksi dan jaringan]])? |
| Konkurensi | Race, deadlock, transaksi, idempotensi aman? |
| Resiliensi | Timeout, retry, backoff, DLQ, perilaku saat dependensi jatuh? |
| Performa | N+1, indeks, payload, ukuran pool, beban cache? |
| Operasi | Log, metrik, alarm, konfigurasi, migrasi, rollback? |
| Tes | Normal, negatif, abnormal, dan tes keamanan negatif ada? |

**Kapan jangan**: jangan merombak arsitektur atau mengganti framework dalam perubahan fungsional; pisahkan commit refactor. Jangan menambah komponen infrastruktur (broker, cache, database baru) tanpa ADR yang disetujui pemilik.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| Operasi lama dibalas 202 dengan resource status atau callback | cocok | https://www.rfc-editor.org/rfc/rfc9110.html (bagian 15.3.3) |
| Update dengan ETag atau versi: If-Match gagal menghasilkan 412 (mencegah lost update) | cocok | https://www.rfc-editor.org/rfc/rfc9110.html (bagian 13.1.1) |
| 409 untuk konflik versi | tak terverifikasi | (bagian 15.5.10 RFC 9110 tidak terbaca; pilihan 409 atau 412 tetap acuan umum) |
| Idempotency-Key untuk POST berefek (draf IETF, belum RFC final saat dicek) | cocok | https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header/ |
| Layering, modular monolith, expand-contract, RED/USE, readiness vs liveness, pin dependensi 14 hari | tak terverifikasi | (praktik umum atau aturan proyek sendiri, bukan klaim produk) |
