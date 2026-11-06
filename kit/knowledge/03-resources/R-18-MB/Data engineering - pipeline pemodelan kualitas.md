---
node_id: met-data-engineering
node_para: resource
title: Data engineering - pipeline, pemodelan, kualitas
type: method
status: aktif
source: rekomendasi
updated: 2026-10-29
summary: Panduan data engineering: ETL lawan ELT, batch lawan streaming, warehouse/lakehouse, star schema dan Data Vault, orkestrasi, pipeline idempoten, kualitas data, lineage, format kolumnar, PII, dan SLA.
part_of: [Rekayasa sistem]
relates: [Tata kelola data berbasis DAMA-DMBOK, Pemilihan jenis database berdasarkan pola akses, Analisis dan sains data - alur kerja, Sistem analis - desain database efisien, Metode komunikasi sinkron dan asinkron]
---
## Inti
- **Pipeline harus idempoten dan dapat diulang**: menjalankan ulang jendela yang sama menghasilkan hasil yang sama tanpa duplikasi.
- ELT cocok bila warehouse kuat dan data mentah perlu disimpan; ETL cocok bila data harus dibersihkan atau di-masking sebelum mendarat.
- **Batch adalah default; streaming hanya bila keputusan bernilai berubah dalam hitungan detik sampai menit.**
- Kualitas data diukur dengan enam dimensi dan dipasang sebagai tes otomatis di pipeline.
- **PII di-masking atau ditokenisasi sedini mungkin**; akses berdasarkan kebutuhan.
- Lineage, katalog, pemilik data, dan SLA data tertulis; tanpa itu tim hilir tidak bisa mempercayai data.

## Detail
### ETL lawan ELT
| Aspek | ETL | ELT |
|---|---|---|
| Transformasi | Sebelum dimuat, di mesin terpisah | Setelah dimuat, di dalam warehouse/lakehouse |
| Cocok bila | Perlu masking atau pembersihan sebelum mendarat; sumber kecil; mesin warehouse terbatas | Warehouse elastis; ingin menyimpan data mentah; transformasi sering berubah |
| Risiko | Mesin transformasi menjadi bottleneck; logika tersebar | Data mentah sensitif mendarat dulu; biaya komputasi warehouse |

### Batch lawan streaming
| Kriteria | Batch | Streaming |
|---|---|---|
| Kebutuhan latensi | Menit sampai jam cukup | Detik (deteksi fraud, notifikasi, pemantauan) |
| Kompleksitas | Lebih rendah | Lebih tinggi: urutan, watermark, exactly-once semantik efektif, state |
| Biaya | Lebih rendah | Lebih tinggi (selalu menyala) |
| Pemulihan | Ulang jendela | Replay dari log, perlu offset dan dedup |
Pola umum: kebanyakan beban batch ditambah satu dua aliran streaming untuk kasus kritis. Lihat Metode komunikasi sinkron dan asinkron untuk pola pesan.

### Penyimpanan analitik dan pemodelan
| Pilihan | Gunakan bila |
|---|---|
| Warehouse | Data terstruktur, SQL BI, tata kelola ketat |
| Data lake | Data beragam atau mentah, murah, skema saat baca |
| Lakehouse | Ingin lake murah dengan transaksi dan skema ala warehouse |
| Star schema (Kimball) | Pelaporan dan BI: tabel fakta (ukuran, grain jelas) dikelilingi dimensi; sederhana dan cepat dibaca; tangani perubahan dimensi dengan SCD tipe 2 bila riwayat penting |
| Data Vault (ringkas) | Banyak sumber berubah, perlu jejak audit dan integrasi bertahap: hub (kunci bisnis), link (relasi), satellite (atribut dan riwayat); biasanya diikuti lapisan star untuk konsumsi |

Tetapkan lapisan: raw (apa adanya), staging/dibersihkan, curated/mart. Jangan melompati lapisan raw agar dapat diproses ulang.

### Orkestrasi dan pipeline idempoten
| Praktik | Penjelasan |
|---|---|
| DAG dengan dependensi eksplisit | Penjadwal mengatur urutan, retry, alarm |
| Parameter jendela data | Tiap run memproses rentang tertentu, bukan "semua sampai sekarang" |
| Tulis idempoten | Overwrite partisi atau MERGE/upsert dengan kunci alami, bukan append buta |
| Retry dengan backoff, batas jumlah | Kegagalan sementara tertangani tanpa duplikasi |
| Backfill terkontrol | Ulang rentang historis tanpa mengganggu produksi |
| Pemisahan konfigurasi dan secret | Lihat Secure SDLC - keamanan dalam siklus pengembangan |

### Dimensi kualitas data
| Dimensi | Tes contoh |
|---|---|
| Akurasi | Cocokkan total dengan sistem sumber atau buku besar |
| Kelengkapan | Persentase NOT NULL pada kolom wajib, jumlah baris sesuai ekspektasi |
| Konsistensi | Nilai sama antar-tabel dan sistem; referensial utuh |
| Ketepatan waktu | Data tiba sebelum batas SLA |
| Keunikan | Tidak ada duplikat pada kunci bisnis |
| Validitas | Format, rentang, dan domain nilai benar |
Gagal tes kritis menghentikan pipeline (fail fast) dan memberi alarm; tes ringan hanya menandai.

### Lineage, katalog, format, PII, SLA
- **Lineage dan katalog**: catat sumber, transformasi, pemilik, definisi, dan klasifikasi tiap dataset; kaitkan ke tata kelola di Tata kelola data berbasis DAMA-DMBOK.
- **Format dan partisi**: format kolumnar (Parquet) dengan kompresi untuk analitik; partisi menurut kolom yang sering difilter (umumnya tanggal) dengan ukuran berkas wajar (contoh sasaran ratusan MB per berkas) agar tidak terjadi terlalu banyak berkas kecil; partisi berlebihan merugikan.
- **PII**: masking statis untuk lingkungan non-produksi; tokenisasi untuk pengenal yang masih perlu dijoin; enkripsi di penyimpanan; akses berbasis peran; retensi sesuai kebijakan dan regulasi yang berlaku.
- **SLA data**: tetapkan kesegaran, ketersediaan, dan kualitas per dataset penting (contoh: dataset harian siap pukul 06.00); ukur dan laporkan; tentukan pemilik dan jalur eskalasi.

### Anti-pattern
| Anti-pattern | Perbaikan |
|---|---|
| Pipeline append tanpa kunci, run ulang menggandakan data | Upsert atau overwrite partisi |
| Streaming untuk kebutuhan laporan harian | Batch |
| Menjalankan analitik berat di DB transaksional | Replikasi ke penyimpanan analitik (Sistem analis - desain database efisien) |
| Data mentah PII terbuka bagi semua analis | Masking dan akses berbasis peran |
| Tidak ada pemilik dataset | Tetapkan pemilik di katalog |

Pemilihan teknologi penyimpanan mengacu ke Pemilihan jenis database berdasarkan pola akses.
