---
node_id: met-dba-performa-tuning
node_para: resource
title: DBA - performa dan tuning berbasis bukti
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-06
summary: Tuning database dari pengukuran: metodologi, query lambat dan rencana eksekusi, pemeliharaan indeks dan statistik, lock dan deadlock, konfigurasi memori dan I/O, koneksi dan pool, partisi, dan jebakan.
part_of: [Administrasi database (DBA)]
relates: [Sistem analis - desain database efisien, Backend - konkurensi resiliensi dan transaksi, Backend - mengapa dan bagaimana meng-cache dengan aman, DBA - pemantauan alarm dan perencanaan kapasitas, DBA - praktik per engine dan terkelola lawan self-hosted, DBA - perubahan skema migrasi data dan upgrade versi, SRE dan observabilitas (SLI SLO alert postmortem)]
---
## Inti
- **Ukur, hipotesis, ubah satu hal, verifikasi.** Tuning tanpa pengukuran adalah tebakan.
- **Cari hambatan sebenarnya** (CPU, memori, I/O, jaringan, lock, desain query); memperbaiki yang bukan hambatan tidak mengubah apa-apa.
- **Masalah performa umumnya ada di query dan skema, bukan konfigurasi server.** Baca rencana eksekusi sebelum dan sesudah optimasi ([[Sistem analis - desain database efisien]]).
- **Indeks menambah biaya tulis dan ruang**: tambah dengan bukti, buang yang tak terpakai. **Statistik harus segar.**
- **Pool koneksi dan konkurensi dihitung**, tidak dibesarkan sembarangan.
- **Cache dan replika bukan pengganti query yang baik** ([[Backend - mengapa dan bagaimana meng-cache dengan aman]]). Perintah dan parameter berbeda per engine ([[DBA - praktik per engine dan terkelola lawan self-hosted]]).

## Detail
### Metodologi
| Langkah | Isi |
|---|---|
| Definisikan masalah | Apa yang lambat, untuk siapa, sejak kapan, seberapa lambat, target |
| Dapatkan garis dasar | Metrik sebelum perubahan (latensi p95 dan p99, throughput, sumber daya) |
| Temukan hambatan | Statistik tunggu (wait events), CPU lawan I/O lawan lock, query teratas menurut total waktu |
| Analisis | Rencana eksekusi, jumlah baris, indeks yang dipakai, estimasi lawan aktual |
| Hipotesis dan perubahan | Satu perubahan di lingkungan uji setara |
| Verifikasi | Bandingkan metrik, periksa efek samping pada query lain |
| Terapkan dan pantau | Lewat proses perubahan; siapkan rollback ([[DBA - perubahan skema migrasi data dan upgrade versi]]) |
| Dokumentasikan | Masalah, penyebab, solusi, hasil |

### Menemukan query bermasalah
| Sumber | Fungsi |
|---|---|
| Log query lambat | Query melampaui ambang waktu |
| Statistik query agregat (ekstensi atau fitur bawaan engine) | Total waktu, frekuensi, rata-rata, baris |
| Statistik tunggu dan sesi aktif | Apa yang sedang menunggu apa |
| APM dan tracing aplikasi | Query mana dari jalur mana |
| Rencana eksekusi | Penyebab lambat |

Urutkan menurut **total waktu** (frekuensi x durasi), bukan hanya yang paling lambat per kali jalan.

### Penyebab umum dan tindakan
| Gejala | Penyebab umum | Tindakan |
|---|---|---|
| Pemindaian tabel penuh pada tabel besar | Indeks hilang atau tak terpakai, fungsi pada kolom terindeks, tipe tak cocok | Indeks sesuai predikat, tulis ulang predikat, samakan tipe |
| N+1 query | Aplikasi memanggil query per baris | Join atau batch ([[Backend - standar kode ahli layering dan API]]) |
| Join lambat | Urutan join, indeks tak ada, statistik basi | Indeks pada kolom join, perbarui statistik |
| Pengurutan dan agregasi berat | Memori kerja kecil, tanpa indeks pendukung | Indeks pendukung, batasi hasil, ubah memori kerja hati-hati |
| Paginasi lambat | Offset besar | Paginasi berbasis kunci (keyset) |
| Lock menumpuk | Transaksi panjang, urutan akses tidak konsisten | Transaksi pendek, urutan konsisten, indeks pada kunci asing |
| Deadlock | Dua transaksi saling mengunci | Urutan akses konsisten, retry di aplikasi, kurangi cakupan lock |
| Koneksi habis | Pool terlalu besar atau kebocoran, query lambat menahan koneksi | Pool terhitung, perbaiki kebocoran, atur batas dan timeout |
| I/O tinggi | Data tak muat di memori, indeks berlebihan, tulis banyak | Perbaiki query, ukur memori, kurangi indeks, perbaiki penyimpanan |
| Pertumbuhan dan bloat | Pembaruan dan hapus besar, pemeliharaan tak jalan | Pemeliharaan terjadwal sesuai engine, partisi, arsip ([[Metode arsip rotasi dan siklus hidup data]]) |
| Rencana berubah mendadak | Statistik atau parameter berubah | Statistik teratur, tinjau rencana, kunci rencana hanya jika perlu |

### Indeks dan statistik
1. **Indeks dari query nyata**: selektivitas, urutan kolom komposit, indeks penutup (covering) untuk query panas ([[Sistem analis - desain database efisien]]).
2. **Buang indeks tak terpakai atau duplikat** setelah observasi periode cukup.
3. **Statistik diperbarui teratur**, terutama setelah muatan besar.
4. **Pemeliharaan indeks** (rebuild, reorganisasi, vakum, sesuai engine) dijadwalkan berdasarkan fragmentasi atau bloat, bukan buta.
5. **Indeks online** untuk tabel besar agar tidak mengunci ([[DBA - perubahan skema migrasi data dan upgrade versi]]).

### Konfigurasi sumber daya
| Area | Praktik |
|---|---|
| Memori | Cache buffer dan memori kerja sesuai beban dan RAM tersedia, sisakan untuk sistem operasi dan koneksi; jangan menyalin angka dari internet tanpa memahami |
| I/O | Penyimpanan cepat untuk log transaksi dan data, pemisahan beban, perhatikan IOPS dan latensi |
| CPU | Pantau saturasi, parallelism sesuai beban, hindari paralelisme liar |
| Jaringan | Latensi antara aplikasi dan database, ukuran hasil |
| Pemeliharaan otomatis | Parameter vakum, autostats, dan sejenis disesuaikan dengan beban |
| Perubahan konfigurasi | Satu per satu, dicatat dalam kontrol versi, diuji, dengan rollback |

### Koneksi dan konkurensi
- **Pooler** di sisi aplikasi atau perantara untuk membatasi koneksi nyata; total koneksi seluruh instance di bawah kapasitas ([[Backend - konkurensi resiliensi dan transaksi]]).
- **Batas dan timeout**: timeout pernyataan, timeout lock, dan timeout transaksi menganggur agar sesi menggantung tidak menahan sumber daya.
- **Pisahkan beban** (transaksional lawan pelaporan) lewat replika atau antrean.
- **Transaksi pendek** dan tidak menunggu interaksi pengguna di dalam transaksi.

### Partisi, arsip, dan skala
Partisi untuk tabel sangat besar dengan pola akses berdasarkan waktu atau kunci, bukan sebagai obat universal: manfaatnya manajemen data dan penghapusan cepat, bukan selalu kecepatan query. Arsipkan data lama menurut retensi ([[Metode arsip rotasi dan siklus hidup data]]). Skala vertikal dulu bila sesuai; horizontal dengan ADR ([[Metode high availability dan scaling]]).

### Pengujian beban
Gunakan data berukuran dan distribusi mirip produksi, pola akses realistis, dan ukur p95 dan p99. Uji sebelum perubahan besar dan sebelum musim puncak. Catat hasil sebagai garis dasar baru.

### Pemantauan berkelanjutan
Metrik latensi, throughput, antrean tunggu, lock, cache hit, I/O, dan koneksi; alarm pada tren, bukan hanya ambang ([[DBA - pemantauan alarm dan perencanaan kapasitas]], [[SRE dan observabilitas (SLI SLO alert postmortem)]]).

### Anti-pattern
Mengubah banyak parameter sekaligus; menyalin konfigurasi dari artikel tanpa memahami; menambah indeks untuk setiap query; mengabaikan statistik; koneksi sebanyak-banyaknya; transaksi panjang; mengoptimalkan tanpa garis dasar; menyalahkan server padahal query yang buruk; tidak memantau setelah perubahan.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| Log query lambat tersedia (MySQL: nonaktif bawaan, ambang long_query_time bawaan 10 detik) | cocok | https://dev.mysql.com/doc/refman/8.4/en/slow-query-log.html |
| Statistik query agregat lewat ekstensi (PostgreSQL pg_stat_statements: total waktu, frekuensi, baris) | cocok | https://www.postgresql.org/docs/current/pgstatstatements.html |
| Query Store (SQL Server) menyimpan riwayat rencana dan statistik runtime, plus statistik tunggu per query sejak 2017 | cocok | https://learn.microsoft.com/en-us/sql/relational-databases/performance/monitoring-performance-by-using-the-query-store |
| Statistik harus segar; vakum/autovacuum dan ANALYZE untuk bloat dan statistik pengoptimal (PostgreSQL) | cocok | https://www.postgresql.org/docs/current/routine-vacuuming.html |
| Indeks online agar tidak mengunci (PostgreSQL CREATE INDEX CONCURRENTLY tidak memblokir tulis) | cocok | https://www.postgresql.org/docs/current/sql-createindex.html |
| Cache buffer InnoDB sebagai area memori untuk data dan indeks | cocok | https://dev.mysql.com/doc/refman/8.4/en/innodb-buffer-pool.html |
| Statistik tunggu dan AWR/ADDM (Oracle) | cocok dengan catatan lisensi (butuh Diagnostics Pack) | https://docs.oracle.com/en/database/oracle/oracle-database/19/dblic/Licensing-Information.html |
| Partisi, N+1, paginasi keyset, pool koneksi, timeout | tak terverifikasi (praktik umum, bukan klaim produk) | - |

## Verifikasi (2026-11-05): belum
Tidak mengutip standar atau produk tertentu. Isinya praktik umum. Perlu keputusan pemilik: diterima sebagai praktik umum, atau dicek ke dokumentasi tiap engine.
Status `verified` tetap belum sampai alasan ini tertutup.

## Verifikasi (2026-11-06)
Kriteria praktik umum: referensi resmi atau terkemuka menjelaskan topik ini sebagai praktik umum. Detail spesifik organisasi ini tidak diverifikasi.
- MySQL 8.0 Reference Manual, Optimization (EXPLAIN, indeks, statistik optimizer, locking): https://dev.mysql.com/doc/refman/8.0/en/optimization.html
