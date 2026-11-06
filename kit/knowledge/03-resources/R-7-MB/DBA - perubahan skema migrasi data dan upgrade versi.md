---
node_id: met-dba-perubahan-migrasi
node_para: resource
title: DBA - perubahan skema, migrasi data, dan upgrade versi
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-06
summary: Mengubah database produksi dengan aman: manajemen perubahan, perubahan skema nol downtime (expand dan contract), migrasi data dan cutover, upgrade dan patch, uji, rollback, dan komunikasi.
part_of: [Administrasi database (DBA)]
relates: [Sistem analis - desain database efisien, CI-CD dan manajemen rilis, DBA - backup restore PITR dan uji pemulihan, DBA - performa dan tuning berbasis bukti, DBA - replikasi high availability dan failover, DBA - praktik per engine dan terkelola lawan self-hosted, Praktik ITIL 4 kunci untuk operasi, Backend - standar kode ahli layering dan API]
---
## Inti
- **Setiap perubahan produksi punya gerbang**: backup terverifikasi, uji di lingkungan setara, rencana rollback, jendela, persetujuan, pemantauan ([[Administrasi database (DBA)]]).
- **Perubahan skema maju, terversi, dan dapat diulang**, sebagai kode lewat pipeline ([[CI-CD dan manajemen rilis]]).
- **Kompatibel mundur**: **expand lalu contract** agar aplikasi lama dan baru berjalan bersamaan.
- **Ukur dampak penguncian**: banyak DDL mengunci tabel atau menulis ulang data; periksa engine dan versi sebelum tabel besar.
- **Migrasi data diverifikasi** (jumlah, checksum, sampel, aturan bisnis) sebelum cutover, dengan rencana kembali.
- **Upgrade dan patch direncanakan**, tidak ditunda sampai darurat; uji aplikasi di versi baru.
- DDL dan alat berbeda per engine dan versi ([[DBA - praktik per engine dan terkelola lawan self-hosted]]); cek dokumen resmi.

## Detail
### Kategori perubahan
| Kategori | Contoh | Perlakuan |
|---|---|---|
| Standar | Penambahan indeks pada tabel kecil, perubahan hak rutin | Prosedur baku, persetujuan awal |
| Normal | Perubahan skema, parameter, topologi | Pengajuan, uji, persetujuan, jendela |
| Darurat | Perbaikan insiden | Jalur cepat, dicatat, ditinjau sesudahnya |
| Besar | Upgrade versi, migrasi platform, pergantian engine | Proyek dengan rencana, latihan, cutover, rollback ([[Praktik ITIL 4 kunci untuk operasi]]) |

### Perubahan skema tanpa henti (expand dan contract)
| Fase | Langkah | Catatan |
|---|---|---|
| Expand | Tambah kolom atau tabel baru yang opsional, tanpa merusak aplikasi lama | Hindari nilai bawaan yang menulis ulang tabel besar pada engine yang demikian |
| Dual-write dan backfill | Aplikasi baru menulis ke kolom lama dan baru; isi data lama bertahap dalam batch kecil | Batas laju agar tidak membebani produksi dan replikasi |
| Migrasi baca | Aplikasi baru membaca dari struktur baru | Verifikasi paritas |
| Contract | Setelah semua versi aplikasi pindah, hapus kolom atau tabel lama | Dalam rilis berikutnya, dengan backup |
| Constraint | Tambahkan constraint dengan cara yang memvalidasi bertahap bila engine mendukung | Hindari penguncian lama |

Aturan: **jangan mengganti nama atau menghapus kolom dalam satu langkah** dengan rilis aplikasi; pisah ke beberapa rilis.

### Praktik DDL aman
1. Periksa apakah operasi **online** atau mengunci pada engine dan versi yang dipakai; ukur pada salinan berukuran produksi.
2. Atur **timeout lock** agar DDL tidak menunggu tanpa batas dan memblokir lalu lintas di belakangnya.
3. Buat indeks secara online atau bertahap bila didukung; untuk tabel sangat besar gunakan alat perubahan skema online khusus bila perlu. Contoh batasan: di PostgreSQL, pembuatan indeks CONCURRENTLY tidak dapat dijalankan di dalam blok transaksi, lebih lama, dan bila gagal dapat meninggalkan indeks berstatus INVALID yang harus dibersihkan.
4. Pecah perubahan besar menjadi langkah kecil yang dapat dibalik.
5. Jalankan di luar puncak; pantau lock, lag replikasi, dan I/O selama berjalan ([[DBA - replikasi high availability dan failover]]).
6. Simpan skrip migrasi dan hasilnya dalam kontrol versi; satu sumber kebenaran urutan migrasi.
7. Hindari perubahan manual di produksi di luar jalur migrasi.

### Migrasi data
| Tahap | Isi |
|---|---|
| Inventaris | Objek, volume, ketergantungan, jendela henti yang dapat diterima |
| Strategi | Dump dan muat (jendela henti), replikasi berkelanjutan lalu cutover singkat, atau perubahan bertahap per bagian |
| Pemetaan | Skema sumber ke target, tipe data, set karakter dan collation, zona waktu |
| Uji berulang | Latihan penuh di lingkungan uji berukuran produksi, ukur waktu |
| Verifikasi | Jumlah baris, checksum, sampel, aturan bisnis, integritas referensial, performa query kunci |
| Cutover | Hentikan tulis, sinkronkan terakhir, verifikasi, alihkan, pantau; kriteria go atau no-go |
| Rollback | Titik kembali jelas, data tertulis setelah cutover diperhitungkan |
| Pascamigrasi | Pantau, pertahankan sumber sementara sesuai kebijakan, lalu hentikan dan arsipkan |

Data sensitif dalam migrasi diamankan (enkripsi transit, akses terbatas, tanpa salinan tersisa) ([[Backend - keamanan data - klasifikasi enkripsi kunci dan siklus hidup]]).

### Upgrade versi dan patch
| Langkah | Isi |
|---|---|
| Rencana | Versi target, kompatibilitas aplikasi, perubahan perilaku, fitur dihapus, dukungan |
| Baca catatan rilis | Perubahan yang merusak, parameter bawaan baru, perubahan pengoptimal |
| Uji | Salinan data dan beban representatif di versi baru; uji aplikasi, pekerjaan terjadwal, ekstensi |
| Strategi | In-place, atau membangun node baru lalu beralih (blue-green), atau menaikkan replika dulu lalu switchover ([[DBA - replikasi high availability dan failover]]) |
| Backup | Terverifikasi sebelum mulai |
| Pelaksanaan | Runbook, jendela, tim siaga, komunikasi |
| Verifikasi | Fungsi, performa dibanding garis dasar, rencana eksekusi kritis, replikasi, backup berjalan |
| Rollback | Jalan kembali dipikirkan sebelum mulai; beberapa upgrade tidak dapat dibalik tanpa pemulihan |
| Penutupan | Statistik diperbarui, dokumentasi dan inventaris diperbarui |

### Uji dan pipeline
Migrasi dijalankan otomatis di lingkungan uji pada setiap perubahan, termasuk uji maju dan, bila relevan, uji mundur. Uji aplikasi terhadap skema baru dan lama. Periksa waktu eksekusi pada data berukuran produksi ([[CI-CD dan manajemen rilis]]). Pemberitahuan dan persetujuan terintegrasi dengan proses perubahan.

### Komunikasi
Beritahu pemilik layanan dan tim terkait: apa, kapan, dampak, kontak, dan kriteria rollback; sampaikan hasil. Dokumentasikan keputusan dan pelajaran.

### Anti-pattern
DDL langsung di produksi tanpa uji pada data berukuran produksi; mengganti nama kolom bersamaan dengan rilis aplikasi; tidak memeriksa penguncian; tanpa timeout lock; backfill sekaligus yang membebani replikasi; tidak ada rollback; cutover tanpa verifikasi; upgrade tanpa menguji aplikasi; menunda upgrade sampai versi tak didukung; skrip migrasi tidak di kontrol versi.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| PostgreSQL: indeks online lewat CONCURRENTLY (tidak memblokir tulis; batasan transaksi dan indeks INVALID) | dikoreksi (batasan ditambahkan) | https://www.postgresql.org/docs/current/sql-createindex.html |
| PostgreSQL: constraint divalidasi bertahap (NOT VALID lalu VALIDATE CONSTRAINT dengan kunci lebih ringan) | cocok | https://www.postgresql.org/docs/current/sql-altertable.html |
| PostgreSQL: nilai bawaan kolom baru menulis ulang tabel hanya untuk default volatil, bukan konstan/non-volatil | cocok (sesuai kalimat "pada engine yang demikian") | https://www.postgresql.org/docs/current/sql-altertable.html |
| MySQL 8.4: DDL online berbeda per operasi (tambah indeks INPLACE dengan DML; tambah kolom INSTANT; ubah tipe kolom COPY tanpa DML) | cocok | https://dev.mysql.com/doc/refman/8.4/en/innodb-online-ddl-operations.html |
| Replikasi logis PostgreSQL untuk migrasi lintas versi dan platform | cocok (DDL tidak direplikasi: tak terverifikasi di halaman yang dibaca, cek bagian Restrictions) | https://www.postgresql.org/docs/current/logical-replication.html |
| Upgrade in-place, blue-green, naikkan replika dulu; beberapa upgrade tak dapat dibalik | tak terverifikasi (praktik umum, bukan klaim produk) | - |
| Timeout lock untuk DDL, expand dan contract, kategori perubahan | tak terverifikasi (praktik umum, bukan klaim produk) | - |

## Verifikasi (2026-11-05): belum
Klaim perilaku DDL per operasi MySQL 8.4 (INSTANT, INPLACE, COPY) belum dikonfirmasi per operasi. MySQL 8.4 GA April 2024 sudah cocok, tetapi tabel operasi DDL belum dibaca.
Status `verified` tetap belum sampai alasan ini tertutup.

## Verifikasi (2026-11-06)
Kriteria: klaim produk yang dikutip dicek ke dokumentasi resmi. Isi praktik umum dalam catatan ditulis dari praktik umum, bukan dikutip dari standar.
- MySQL 8.4 Online DDL: ADD COLUMN (INSTANT, INPLACE), ADD INDEX (INPLACE), MODIFY/CHANGE tipe kolom (COPY): https://dev.mysql.com/doc/refman/8.4/en/innodb-online-ddl-operations.html

## Verifikasi (2026-11-06): pembaruan
Pembaruan (2026-11-06): pola expand, migrate, contract cocok dengan artikel Martin Fowler 'Parallel Change' (martinfowler.com/bliki/ParallelChange.html).
