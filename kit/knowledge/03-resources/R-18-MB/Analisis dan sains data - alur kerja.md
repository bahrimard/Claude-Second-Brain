---
node_id: met-data-analisis-sains
node_para: resource
title: Analisis dan sains data - alur kerja
type: method
status: aktif
source: rekomendasi
updated: 2026-10-29
summary: Alur kerja analisis dan sains data ala CRISP-DM: masalah dan metrik, EDA, kualitas data, statistik praktis, eksperimen, evaluasi model, reproducibility, komunikasi, etika, dan kapan tidak perlu ML.
part_of: [Rekayasa sistem]
relates: [Data engineering - pipeline pemodelan kualitas, Tata kelola data berbasis DAMA-DMBOK, Privacy by design RoPA dan DPIA, Strategi pengujian - piramida dan teknik desain tes]
---
## Inti
- **Mulai dari keputusan yang akan diambil, bukan dari data atau algoritma.** Tentukan metrik keberhasilan dan biaya kesalahan di awal.
- Alur CRISP-DM (atau setara): pemahaman bisnis, pemahaman data, persiapan, pemodelan, evaluasi, deployment, lalu iterasi.
- **Kualitas data dan kebocoran data (leakage) adalah penyebab utama hasil menyesatkan**, bukan pilihan algoritma.
- Metrik model dipilih sesuai biaya kesalahan; akurasi saja menipu pada data tak seimbang.
- **Hasil harus dapat direproduksi**: data versi, kode versi, seed, lingkungan tercatat.
- **Bila aturan sederhana atau agregasi cukup, jangan pakai ML.** ML menambah biaya pemeliharaan, pemantauan drift, dan risiko tata kelola.
- Data pribadi diminimalkan dan dianonimkan sebelum analisis.

## Detail
### Alur kerja
| Tahap | Keluaran | Pertanyaan kunci |
|---|---|---|
| Definisi masalah | Pertanyaan bisnis, metrik utama, metrik pagar (guardrail), keputusan yang dipengaruhi | Apa yang berubah bila jawabannya A atau B? |
| Pemahaman data | Katalog sumber, pemilik, grain, periode | Data ini mewakili populasi yang dimaksud? |
| EDA | Distribusi, korelasi, outlier, pola waktu | Ada pola mustahil, duplikat, atau lonjakan aneh? |
| Persiapan | Dataset bersih dan fitur, dengan aturan tertulis | Transformasi dapat diulang dan dijelaskan? |
| Pemodelan/analisis | Model atau temuan statistik | Dibandingkan terhadap baseline sederhana? |
| Evaluasi | Metrik pada data yang tak dilihat saat latih | Hasil lebih baik dari aturan sederhana secara berarti? |
| Deployment dan pemantauan | Pipeline, dasbor, alarm drift | Siapa memiliki model setelah rilis? |

### Kualitas data
Periksa: kelengkapan (nilai hilang dan mekanismenya), keunikan (duplikat), validitas (rentang dan format), konsistensi (antar-sumber), ketepatan waktu (kesegaran), akurasi (terhadap sumber tepercaya). Catat keputusan penanganan (hapus, imputasi, tandai) dan dampaknya. Dimensi lengkap ada di Data engineering - pipeline pemodelan kualitas.

### Statistik yang benar secara praktis
| Topik | Praktik | Jebakan |
|---|---|---|
| Sampling | Acak atau berstrata, ukur ukuran sampel yang cukup | Sampel kemudahan, survivorship bias |
| Bias | Cek siapa yang tidak terwakili dalam data | Menggeneralisasi dari nasabah aktif ke semua nasabah |
| Kebocoran data | Pisahkan latih/validasi/uji berdasarkan waktu bila data berurutan; fitur hanya yang tersedia saat prediksi | Fitur berisi hasil (mis. status akhir), normalisasi memakai seluruh data |
| Uji hipotesis | Tetapkan hipotesis dan ambang sebelum melihat hasil; laporkan ukuran efek | Memeriksa banyak hipotesis tanpa koreksi, p-hacking |
| Interval kepercayaan | Laporkan rentang, bukan hanya titik; interpretasi: rentang plausibel bagi parameter | Menganggap signifikan statistik berarti penting secara bisnis |
| Korelasi | Anggap petunjuk, bukan sebab | Menyimpulkan kausalitas dari observasi |

### Desain eksperimen (A/B)
Tentukan metrik utama dan pagar, unit acak, ukuran sampel (dari efek minimum yang bermakna dan variansi), durasi tetap yang mencakup siklus mingguan, kriteria berhenti. Jangan mengintip lalu berhenti saat tampak signifikan. Untuk produk keuangan, uji dampak ke risiko dan keluhan, bukan hanya konversi.

### Evaluasi model
| Hal | Panduan |
|---|---|
| Metrik | Sesuai biaya: deteksi fraud menekankan recall pada presisi yang dapat ditangani tim; skoring kredit menekankan kalibrasi dan stabilitas |
| Validasi | Validasi silang untuk data cukup dan i.i.d.; validasi berbasis waktu untuk data berurutan |
| Baseline | Selalu bandingkan dengan aturan sederhana atau model dasar |
| Drift | Pantau distribusi fitur dan kinerja setelah rilis; tetapkan ambang retraining |
| Penjelasan | Fitur penting dan contoh kasus; kebutuhan keterjelasan lebih tinggi pada keputusan yang memengaruhi nasabah |
| Keadilan | Cek kinerja per kelompok yang relevan |

### Reproducibility dan komunikasi
- Versi data (snapshot atau hash), versi kode, seed, dependensi dipin (Secure SDLC - keamanan dalam siklus pengembangan), notebook dijalankan bersih dari awal sebelum dibagikan.
- Laporan: pertanyaan, jawaban singkat di awal, metode, keterbatasan, rekomendasi dan ketidakpastiannya, visual sederhana. Pisahkan fakta, temuan, dan opini.

### Etika dan privasi
Minimisasi (ambil hanya kolom yang perlu), anonimisasi atau pseudonimisasi sebelum analisis, akses sesuai kebutuhan, tujuan pemakaian sesuai persetujuan atau dasar hukum yang berlaku, penilaian dampak untuk pemrosesan berisiko (Privacy by design RoPA dan DPIA), dan tata kelola data (Tata kelola data berbasis DAMA-DMBOK). Hindari fitur yang menjadi proksi atribut sensitif tanpa pembenaran.

### Kapan tidak perlu ML
| Kondisi | Alternatif |
|---|---|
| Aturan bisnis jelas dan stabil | Aturan eksplisit |
| Data sedikit atau label tak ada | Analisis deskriptif, aturan pakar |
| Keputusan butuh penjelasan penuh dan audit | Model sederhana atau aturan |
| Biaya pemeliharaan melebihi manfaat | Laporan berkala |
