---
node_id: met-operasi-kapasitas-biaya
node_para: resource
title: Kapasitas dan biaya operasi (capacity planning, FinOps)
type: method
status: aktif
source: rekomendasi
updated: 2026-10-29
summary: Perencanaan kapasitas berbasis baseline, tren, dan headroom; uji beban, rightsizing, vertical lawan horizontal, FinOps ringkas, indikator dini kehabisan kapasitas, dan pemicu penambahan sumber daya.
part_of: [Operasi dan perbaikan berkelanjutan]
relates: [Metode high availability dan scaling, SRE dan observabilitas (SLI SLO alert postmortem), Strategi pengujian - piramida dan teknik desain tes, Quality Attribute Scenario dan utility tree]
---
## Inti
- **Kapasitas direncanakan dari data: baseline, tren, beban puncak, headroom**, bukan tebakan atau spesifikasi kebetulan.
- Rancang untuk **beban puncak plus headroom**, bukan rata-rata; puncak (gajian, akhir bulan, promo, hari raya) menentukan ukuran.
- **Uji beban membuktikan kapasitas; uji stress menemukan titik patah.** Tanpa uji, angka kapasitas hanyalah hipotesis.
- Horizontal scaling menang untuk ketersediaan; vertical untuk kesederhanaan dan beban yang tak bisa dipecah (mis. database tunggal).
- **Jangan mengejar penghematan yang menggerus headroom kritis.** Rightsizing hanya bila data beberapa siklus beban membuktikan kelebihan.
- FinOps: tagging wajib, anggaran dengan alert, unit economics (biaya per transaksi).
- **Pemicu penambahan kapasitas ditetapkan sebelum krisis**, berbasis ambang terukur dan waktu pengadaan.

## Detail
### Perencanaan kapasitas
| Langkah | Isi | Keluaran |
|---|---|---|
| Baseline | Ukur CPU, memori, I/O, koneksi, antrean, TPS per komponen pada kondisi normal | Profil beban normal |
| Tren | Pertumbuhan bulanan (transaksi, data, pengguna) dari data historis | Proyeksi 6 sampai 12 bulan |
| Puncak | Faktor puncak terhadap rata-rata dan kejadian musiman | Beban rancangan |
| Headroom | Cadangan di atas puncak (contoh: utilisasi puncak tidak lebih dari 60 sampai 70 persen untuk komponen kritis) | Target ukuran |
| Waktu pengadaan | Berapa lama menambah sumber daya (menit pada cloud, bulan pada perangkat keras) | Jarak antara pemicu dan kebutuhan |

Contoh hitung (contoh): rata-rata 200 TPS, faktor puncak 5x berarti 1.000 TPS; pertumbuhan 3 persen per bulan selama 12 bulan menjadi sekitar 1.426 TPS; dengan target utilisasi puncak 65 persen, kapasitas yang dibutuhkan sekitar 2.200 TPS. Semua angka ilustrasi.

Kapasitas dihitung per lapisan dan per sumber daya pembatas (bottleneck): aplikasi, database, koneksi pool, bandwidth, lisensi, kuota pihak ketiga (rate limit mitra).

### Uji beban dan stress
| Jenis | Tujuan | Kriteria lulus (contoh) |
|---|---|---|
| Load | Verifikasi beban rancangan | Latensi p95 dan error dalam SLO |
| Stress | Cari titik patah, uji degradasi | Gagal dengan anggun, pulih sendiri |
| Soak | Beban lama, temukan kebocoran | Memori dan koneksi stabil beberapa jam hingga hari |
| Spike | Lonjakan mendadak | Autoscaling dan antrean menahan |

Gunakan lingkungan setara produksi dan data realistis yang dianonimkan; ulangi setiap perubahan besar dan sebelum musim puncak. Kerangka uji: [[Strategi pengujian - piramida dan teknik desain tes]].

### Vertical lawan horizontal
| Aspek | Vertical (scale up) | Horizontal (scale out) |
|---|---|---|
| Biaya | Naik tidak linear di ukuran besar | Mendekati linear, dapat memakai instance kecil |
| Risiko | Titik kegagalan tunggal, ada batas atas | Butuh stateless, load balancing, konsistensi data |
| Waktu | Sering butuh restart | Dapat tanpa henti |
| Cocok | Database primer, beban sulit dipecah | Lapisan aplikasi, worker, cache |

Pola umum: aplikasi horizontal, database vertikal dulu lalu replika baca atau partisi bila perlu. Detail arsitektur: [[Metode high availability dan scaling]].

### Rightsizing dan FinOps
- **Rightsizing**: tinjau tiap kuartal (contoh); turunkan ukuran bila utilisasi puncak konsisten rendah (contoh: di bawah 30 persen selama 30 hari termasuk puncak). Matikan lingkungan non-produksi di luar jam kerja.
- **Tagging**: wajib minimal pemilik, layanan, lingkungan, pusat biaya; sumber daya tanpa tag ditandai dan dikejar.
- **Anggaran dan alert**: anggaran per layanan, alert pada persentase terpakai (contoh 50, 80, 100) dan pada anomali harian.
- **Unit economics**: biaya per transaksi, per pengguna aktif, per GB. Bila biaya per transaksi naik padahal volume stabil, ada pemborosan.
- Komitmen (reserved atau savings plan) hanya untuk beban dasar yang stabil; beban puncak tetap sesuai kebutuhan.
- Anti-pattern: menghemat dengan menurunkan redundansi kritis, atau membiarkan sumber daya yatim (disk, snapshot, IP) tanpa tinjauan.

### Indikator dini kehabisan kapasitas
- Utilisasi puncak melewati ambang headroom pada dua siklus berturut-turut.
- Latensi p95 naik sementara trafik tetap; antrean mulai menumpuk dan tidak turun.
- Pool koneksi atau thread sering penuh; waktu tunggu lock database naik.
- Pertumbuhan disk: perkiraan penuh kurang dari 90 hari (contoh); bila tidak ada ruang untuk menambah disk, kurangi data lewat arsip dan rotasi: [[Metode arsip rotasi dan siklus hidup data]].
- Autoscaling sering menyentuh batas maksimum; kuota penyedia mendekati batas.

### Pemicu penambahan sumber daya
Tetapkan tabel pemicu: metrik, ambang, tindakan, pemilik, waktu pengadaan. Contoh: utilisasi puncak lebih dari 70 persen selama 2 minggu memicu tinjauan kapasitas; lebih dari 80 persen memicu penambahan. Pemicu terhubung ke SLO dan error budget ([[SRE dan observabilitas (SLI SLO alert postmortem)]]): saturasi adalah satu dari golden signals. Hasil tinjauan masuk siklus perbaikan.

### Kapan jangan
Jangan menambah server sebelum menemukan bottleneck sebenarnya; jangan memakai autoscaling untuk komponen berstatus tanpa rancangan; jangan mengoptimasi biaya tanpa memahami SLO.
