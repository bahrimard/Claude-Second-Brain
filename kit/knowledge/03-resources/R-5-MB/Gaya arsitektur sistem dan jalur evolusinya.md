---
node_id: met-arsitektur-gaya-sistem
node_para: resource
title: Gaya arsitektur sistem dan jalur evolusinya
type: method
status: aktif
source: rekomendasi
updated: 2026-10-29
summary: Perbandingan monolit, modular monolith, SOA, microservices, nanoservices: kapan cocok, biaya operasi, kebutuhan tim, anti-pattern, heuristik cukup tanpa microservices, dan jalur strangler.
part_of: [Arsitektur IT]
relates: [Layering di dalam service dan pola antar-service, Matriks keputusan berbobot untuk arsitektur, Metode komunikasi sinkron dan asinkron, CI-CD dan manajemen rilis]
---
## Inti
- **Mulai dari yang paling sederhana yang memenuhi QAS.** Modular monolith adalah titik awal yang masuk akal untuk kebanyakan sistem bank internal.
- Microservices menukar kompleksitas kode dengan **kompleksitas operasi**; hanya bayar bila ada tekanan nyata: skala berbeda, irama rilis berbeda, isolasi kegagalan, atau tim terpisah.
- **Batas domain harus stabil dulu.** Memecah sebelum batas jelas menghasilkan distributed monolith.
- Nanoservices/FaaS cocok untuk **tugas kecil, sporadis, berbasis peristiwa**; bukan untuk inti transaksi.
- Pecah bertahap lewat **strangler**, bukan tulis ulang sekaligus.
- Pilihan akhir lewat [[Matriks keputusan berbobot untuk arsitektur]], bukan tren.

## Detail
| Gaya | Ciri | Cocok bila | Jangan bila | Biaya operasi | Tim dan DevOps |
|---|---|---|---|---|---|
| Monolit | Satu unit deploy, satu codebase, biasanya satu DB | Tim kecil, domain belum jelas, beban sedang | Beberapa tim berebut rilis; satu bagian butuh skala sangat berbeda | Rendah | Satu pipeline cukup |
| Modular monolith | Satu deploy, modul berbatas tegas, API internal, skema data per modul | Domain mulai jelas, ingin siap dipecah, tim sedang | Butuh isolasi kegagalan atau zona keamanan terpisah | Rendah-sedang | Disiplin aturan ketergantungan, uji arsitektur otomatis |
| SOA | Layanan bisnis besar, sering lewat bus/orkestrasi terpusat, kontrak resmi | Integrasi banyak sistem warisan, tata kelola kontrak kuat | Bus menjadi titik tunggal dan bottleneck perubahan | Sedang-tinggi | Tim integrasi, tata kelola kontrak |
| Microservices | Layanan kecil per bounded context, deploy independen, data per layanan | Banyak tim, skala dan irama rilis berbeda, isolasi kegagalan | Tim kecil, batas domain tidak stabil, belum ada CI/CD dan observabilitas matang | Tinggi | Otomasi penuh, tracing terdistribusi, on-call matang, platform bersama |
| Nanoservices/FaaS | Fungsi sangat kecil, dipicu peristiwa, skala ke nol | Tugas sporadis (notifikasi, konversi berkas, webhook) | Jalur transaksi latensi rendah, alur panjang dengan banyak state | Per fungsi murah, keseluruhan sulit dilacak | Observabilitas dan manajemen versi fungsi kuat; waspada cold start dan vendor lock-in (perlu verifikasi sesuai platform) |

### Anti-pattern
| Anti-pattern | Gejala | Perbaikan |
|---|---|---|
| Distributed monolith | Layanan terpisah tetapi harus dirilis serempak; panggilan sinkron berantai; satu galat menjatuhkan semua | Gabungkan kembali ke modular monolith atau perbaiki batas dan pakai async |
| Nano-service explosion | Ratusan fungsi/layanan tanpa pemilik, grafik ketergantungan tak terbaca, biaya operasi melonjak | Konsolidasi ke layanan berbasis bounded context |
| Shared database | Banyak layanan membaca dan menulis tabel yang sama; migrasi skema perlu koordinasi semua tim | Data per layanan; berbagi lewat API atau peristiwa |
| Microservices karena tren | Tidak ada QAS yang menuntut | Kembali ke matriks skor |
| Layanan per tabel/CRUD | Tiap tabel punya layanan sendiri | Potong per kapabilitas bisnis |
| Rewrite sekaligus | Proyek tulis ulang lama, fitur lama membeku | Strangler |

### Heuristik "cukup tanpa microservices"
Heuristik, bukan aturan: bila **semua** berikut benar, tetap di monolit atau modular monolith.
1. Tim dalam satu backlog sekitar 8-10 orang atau kurang.
2. Batas domain masih bergeser tiap beberapa bulan.
3. Tidak ada kebutuhan deploy independen: semua bagian dirilis dengan irama yang sama.
4. Beban dapat dipenuhi dengan menambah replika tanpa status.
5. Tidak ada tuntutan isolasi kegagalan atau zona keamanan terpisah per komponen.
6. Belum ada otomasi CI/CD, tracing, dan on-call yang matang.
Satu atau dua pernyataan salah belum cukup untuk memecah; cukup untuk mulai merencanakan ekstraksi satu modul.

### Jalur evolusi
| Tahap | Tindakan | Syarat lanjut |
|---|---|---|
| 1. Monolit | Rapikan kode, pisahkan lapisan | Batas domain mulai terlihat |
| 2. Modular monolith | Modul berbatas, aturan ketergantungan diuji otomatis, skema data per modul, komunikasi antar modul lewat antarmuka | Ada modul dengan tekanan nyata (skala, rilis, isolasi) |
| 3. Pecah bertahap (strangler) | Fasad atau gateway di depan; ekstrak satu modul; alihkan sebagian trafik; sinkronkan data; cutover; hapus kode lama | Modul hasil ekstraksi berjalan stabil sebelum modul berikutnya |
Ekstrak satu per satu; ukur sebelum dan sesudah (lead time, insiden, biaya).
