---
node_id: met-dba-platform-engine
node_para: resource
title: DBA - praktik per engine dan terkelola lawan self-hosted
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: belum
summary: Peta konsep per engine (PostgreSQL, MySQL/MariaDB, SQL Server, Oracle, MongoDB, Redis): backup, replikasi, pemeliharaan, dan pemantauan, serta keputusan layanan terkelola lawan self-hosted. Verifikasi per versi.
part_of: [Administrasi database (DBA)]
relates: [Pemilihan jenis database berdasarkan pola akses, DBA - backup restore PITR dan uji pemulihan, DBA - replikasi high availability dan failover, DBA - performa dan tuning berbasis bukti, DBA - keamanan database - akses enkripsi audit dan hardening, DBA - perubahan skema migrasi data dan upgrade versi, Kapasitas dan biaya operasi (capacity planning FinOps)]
---
## Inti
- **Engine, versi, dan edisi harus diketahui sebelum memberi perintah.** Nama perintah, parameter bawaan, dan fitur berbeda; menebak versi menghasilkan perintah yang tidak ada atau berbahaya.
- **Catatan ini peta konsep, bukan manual.** Ia membantu mengarahkan ke fitur yang relevan; **verifikasi ke dokumentasi resmi versi yang dipakai sebelum menjalankan di produksi**.
- **Pilih engine dari pola akses dan konsistensi** ([[Pemilihan jenis database berdasarkan pola akses]]); jangan menambah engine baru tanpa ADR yang disetujui (H9, H10).
- **Layanan terkelola memindahkan sebagian tugas, bukan tanggung jawab**: data, akses, desain skema, performa query, dan uji pemulihan tetap milik tim.
- **Setiap engine tambahan menambah beban**: backup, keamanan, patch, keahlian, dan runbook tambahan.

## Detail
### Peta konsep per engine
| Engine | Backup dan PITR | Replikasi dan HA | Pemeliharaan dan performa | Catatan |
|---|---|---|---|---|
| PostgreSQL | Dump logis (pg_dump), backup fisik dasar, arsip WAL untuk PITR, alat backup khusus | Replikasi streaming, replikasi logis, alat failover dan klaster eksternal | VACUUM dan autovacuum, bloat, statistik, statistik query (ekstensi pg_stat_statements; perlu shared_preload_libraries dan restart server), rencana eksekusi (EXPLAIN) | MVCC memengaruhi bloat; pooler koneksi umum dipakai |
| MySQL dan MariaDB | Dump logis, backup fisik, log biner untuk PITR | Replikasi (asinkron, semi-sinkron), GTID, klaster berbasis grup (Group Replication adalah plugin MySQL; jangan diasumsikan ada di MariaDB), alat orkestrasi | Mesin penyimpanan InnoDB, buffer pool, log query lambat (nonaktif secara bawaan), EXPLAIN | Perhatikan set karakter dan collation; perilaku DDL online berbeda per versi dan per operasi (mis. di MySQL 8.4 tambah kolom dapat INSTANT, ubah tipe kolom memakai COPY tanpa DML bersamaan) |
| SQL Server | Model pemulihan (simple, full, bulk-logged), backup penuh, diferensial, log transaksi | Availability Groups, failover cluster, log shipping | Query Store, statistik tunggu, indeks fragmentasi, rencana eksekusi | Lisensi dan edisi memengaruhi fitur |
| Oracle | RMAN, log redo terarsip | Data Guard, RAC | AWR dan ADDM, statistik, rencana eksekusi | Lisensi dan opsi berbayar memengaruhi fitur dan penggunaan (mis. AWR dan ADDM memerlukan lisensi Diagnostics Pack; RAC opsi berbayar pada Enterprise Edition; Data Guard dasar di Enterprise Edition, Active Data Guard opsi berbayar) |
| MongoDB | Dump logis (mongodump, untuk deployment kecil), snapshot sistem berkas, backup berbasis oplog (PITR lewat Cloud Manager atau Ops Manager) | Replica set (primer dan sekunder, pemilihan), sharding | Indeks, profiler, ukuran working set | Model dokumen; konsistensi dan write concern dipahami |
| Redis | Snapshot (RDB), log append (AOF) | Replikasi (asinkron; tulis yang sudah dikonfirmasi dapat hilang saat failover), sentinel (HA tanpa sharding, minimal tiga instance), klaster (sharding; tanpa konsistensi kuat) | Memori dan eviction, perintah lambat, big key | Sebagian besar sebagai cache atau penyimpanan sementara; kebijakan ketahanan dipahami ([[Backend - mengapa dan bagaimana meng-cache dengan aman]]) |

Tabel ini sengaja umum. Konsep yang sama (backup konsisten, PITR, replikasi, pemeliharaan, statistik) ada di semua engine, tetapi implementasinya berbeda.

### Terkelola (managed) lawan self-hosted
| Aspek | Terkelola | Self-hosted |
|---|---|---|
| Provisioning, patch, HA dasar | Ditangani penyedia (sebagian) | Tanggung jawab tim |
| Backup dan PITR | Fitur bawaan; tetap uji restore dan pahami batasnya | Dirancang dan dioperasikan sendiri |
| Kontrol konfigurasi dan akses OS | Terbatas | Penuh |
| Kustomisasi dan ekstensi | Terbatas pada yang didukung | Bebas dengan tanggung jawab |
| Biaya | Per penggunaan dan fitur; dapat mahal pada skala besar | Perangkat keras, lisensi, dan tenaga |
| Keamanan | Model tanggung jawab bersama; konfigurasi tetap tanggung jawab tim | Penuh tanggung jawab tim |
| Keterikatan penyedia | Lebih tinggi | Lebih rendah |
| Regulasi dan residensi data | Periksa lokasi data, sertifikasi, dan akses penyedia ([[Ringkasan kewajiban PDP ITE dan PSTE untuk perancang sistem keuangan]]) | Kendali penuh |
| Kecepatan operasi | Cepat memulai | Butuh keahlian dan waktu |

Keputusan berdasarkan kebutuhan, keahlian tim, biaya ([[Kapasitas dan biaya operasi (capacity planning FinOps)]]), dan kepatuhan; catat sebagai ADR berstatus usulan.

### Yang tetap tanggung jawab tim pada layanan terkelola
Skema dan indeks, performa query, hak dan akun, enkripsi dan kunci (dalam model yang ada), konfigurasi jaringan privat, uji restore dan failover, kebijakan retensi, pemantauan aplikasi, dan kepatuhan. Pahami **SLA** penyedia, apa yang dijamin dan tidak, dan rencanakan di luar jaminan.

### Kapan memakai apa (panduan ringkas)
| Kebutuhan | Kecenderungan |
|---|---|
| Transaksi dan integritas relasional | Relasional (PostgreSQL, MySQL, SQL Server, Oracle) |
| Dokumen fleksibel dan skema berubah | Dokumen (MongoDB) bila konsistensi dan pola akses sesuai |
| Cache, sesi, penghitung | Redis atau sejenis ([[Backend - mengapa dan bagaimana meng-cache dengan aman]]) |
| Analitik kolumnar | Gudang atau mesin kolumnar ([[Data engineering - pipeline pemodelan kualitas]]) |
| Pencarian teks | Mesin pencari terpisah, sebagai turunan |

Detail dan matriks keputusan ada di [[Pemilihan jenis database berdasarkan pola akses]].

### Cara memakai catatan ini
1. Kenali engine dan versi dari inventaris ([[DBA - standar operasi rutinitas inventaris dan runbook]]).
2. Cari konsep yang relevan di tabel, lalu baca dokumentasi resmi versi itu.
3. Uji perintah di lingkungan uji sebelum produksi, dengan gerbang di [[Administrasi database (DBA)]].
4. Catat perbedaan perilaku antar-versi dan engine dalam runbook.

### Anti-pattern
Menyalin perintah dari engine lain; menjalankan perintah tanpa tahu versi; menganggap layanan terkelola membereskan semuanya; tidak menguji restore pada layanan terkelola; menambah engine tanpa keahlian dan ADR; mengabaikan batas fitur dan lisensi.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| PostgreSQL: pg_dump adalah dump logis, bukan bagian arsip WAL; backup fisik dasar (pg_basebackup) plus arsip WAL untuk PITR | cocok | https://www.postgresql.org/docs/current/app-pgdump.html ; https://www.postgresql.org/docs/current/continuous-archiving.html |
| PostgreSQL: replikasi streaming (asinkron bawaan) dan replikasi logis (publikasi/langganan) | cocok | https://www.postgresql.org/docs/current/warm-standby.html ; https://www.postgresql.org/docs/current/logical-replication.html |
| PostgreSQL: VACUUM, autovacuum aktif bawaan, bloat, statistik (ANALYZE) | cocok | https://www.postgresql.org/docs/current/routine-vacuuming.html |
| PostgreSQL: pg_stat_statements sebagai ekstensi (perlu preload dan restart) | cocok, diperjelas | https://www.postgresql.org/docs/current/pgstatstatements.html |
| PostgreSQL: failover otomatis lewat alat eksternal (inti hanya promosi manual) | tak terverifikasi | halaman resmi hanya menjelaskan promosi manual; cek dokumentasi alat yang dipakai |
| MySQL: PITR dengan log biner (aktif bawaan di 8.4), GTID, buffer pool InnoDB | cocok | https://dev.mysql.com/doc/refman/8.4/en/point-in-time-recovery-binlog.html ; https://dev.mysql.com/doc/refman/8.4/en/replication-gtids-concepts.html ; https://dev.mysql.com/doc/refman/8.4/en/innodb-buffer-pool.html |
| MySQL: replikasi semi-sinkron (plugin) | cocok | https://dev.mysql.com/doc/refman/8.4/en/replication-semisync.html |
| MySQL: log query lambat | dikoreksi (ditambah: nonaktif secara bawaan) | https://dev.mysql.com/doc/refman/8.4/en/slow-query-log.html |
| MySQL: klaster berbasis grup (Group Replication) | dikoreksi (diperjelas: plugin MySQL, bukan untuk MariaDB) | https://dev.mysql.com/doc/refman/8.4/en/group-replication.html |
| MySQL: perilaku DDL online berbeda per versi dan operasi | cocok, diperjelas | https://dev.mysql.com/doc/refman/8.4/en/innodb-online-ddl-operations.html |
| MariaDB: padanan klaster berbasis grup, GTID, semi-sinkron | tak terverifikasi | dokumentasi MariaDB yang diambil tidak memuat rinciannya; cek dokumentasi versi yang dipakai |
| SQL Server: model pemulihan simple, full, bulk-logged | cocok | https://learn.microsoft.com/en-us/sql/relational-databases/backup-restore/recovery-models-sql-server |
| SQL Server: backup diferensial, Availability Groups, log shipping | cocok | https://learn.microsoft.com/en-us/sql/relational-databases/backup-restore/differential-backups-sql-server ; https://learn.microsoft.com/en-us/sql/database-engine/availability-groups/windows/overview-of-always-on-availability-groups-sql-server ; https://learn.microsoft.com/en-us/sql/database-engine/log-shipping/about-log-shipping-sql-server |
| SQL Server: Query Store | cocok | https://learn.microsoft.com/en-us/sql/relational-databases/performance/monitoring-performance-by-using-the-query-store |
| Oracle: RMAN dan log redo terarsip; Data Guard | cocok | https://docs.oracle.com/en/database/oracle/oracle-database/19/bradv/rman-backup-concepts.html ; https://docs.oracle.com/en/database/oracle/oracle-database/19/sbydb/introduction-to-oracle-data-guard-concepts.html |
| Oracle: AWR dan ADDM; RAC (lisensi) | dikoreksi (ditambah syarat lisensi Diagnostics Pack dan opsi berbayar RAC) | https://docs.oracle.com/en/database/oracle/oracle-database/19/dblic/Licensing-Information.html |
| MongoDB: replica set, pemilihan primer, oplog, sharding, write concern | cocok | https://www.mongodb.com/docs/manual/replication/ ; https://www.mongodb.com/docs/manual/core/replica-set-oplog/ ; https://www.mongodb.com/docs/manual/sharding/ ; https://www.mongodb.com/docs/manual/reference/write-concern/ |
| MongoDB: backup berbasis oplog dan PITR | dikoreksi (PITR terdokumentasi hanya lewat Cloud Manager atau Ops Manager; mongodump untuk deployment kecil) | https://www.mongodb.com/docs/manual/core/backups/ |
| MongoDB: profiler, working set; Redis: eviction, big key | tak terverifikasi | belum dicek ke dokumentasi resmi |
| Redis: RDB dan AOF | cocok | https://redis.io/docs/latest/operate/oss_and_stack/management/persistence/ |
| Redis: Sentinel (minimal tiga instance, replikasi asinkron) dan Cluster (sharding, tanpa konsistensi kuat) | cocok, diperjelas | https://redis.io/docs/latest/operate/oss_and_stack/management/sentinel/ ; https://redis.io/docs/latest/operate/oss_and_stack/management/scaling/ |

## Verifikasi (2026-11-05): belum
MySQL 8.4 sudah cocok. Klaim versi MongoDB dan Oracle serta perilaku DDL belum dicek ke dokumentasi masing-masing.
Status `verified` tetap belum sampai alasan ini tertutup.

## Verifikasi (2026-11-06): pembaruan
Pembaruan (2026-11-06): MySQL 8.4 Online DDL cocok dengan dokumentasi resmi. MongoDB 9.0.0 tercatat sebagai versi current di mongodb.com. Klaim LTS MongoDB belum pasti. Klaim Oracle belum dicek.

## Verifikasi (2026-11-06): pembaruan
Pembaruan (2026-11-06): pembagian tanggung jawab managed dan self-managed cocok dengan Google Cloud SQL shared responsibility (docs.cloud.google.com/sql/docs/shared-responsibility). Detail per engine (PostgreSQL, SQL Server, Oracle, MongoDB, Redis) belum punya referensi.

## Verifikasi (2026-11-06): pembaruan lanjutan
Pembaruan (2026-11-06): klaim yang kini didukung dokumentasi resmi:
- Oracle: AWR dan ADDM memerlukan lisensi Diagnostics Pack; RAC adalah opsi berbayar pada Enterprise Edition; Data Guard dasar termasuk EE, Active Data Guard opsi berbayar (https://docs.oracle.com/en/database/oracle/oracle-database/19/dblic/Licensing-Information.html).
- MariaDB: semi-sinkron bawaan server dan GTID direkomendasikan (https://mariadb.com/docs/server/ha-and-performance/standard-replication/semisynchronous-replication.md); klaster sinkron MariaDB adalah Galera (https://mariadb.com/docs/galera-cluster/galera-architecture/introduction-to-galera-architecture/). Klaim "jangan diasumsikan ada di MariaDB" untuk Group Replication belum diperiksa langsung di halaman MariaDB.
- Redis: kebijakan eviction (https://redis.io/docs/latest/develop/reference/eviction/); SLOWLOG untuk perintah lambat (https://redis.io/docs/latest/commands/slowlog/); big key dengan redis-cli --bigkeys (https://redis.io/docs/latest/develop/tools/cli/); replikasi asinkron dan tulis yang sudah dikonfirmasi dapat hilang saat failover (https://redis.io/docs/latest/operate/oss_and_stack/management/replication/).
- MongoDB profiler: level 0, 1, dan 2; ambang slowms bawaan 100 ms; data disimpan di system.profile (https://www.mongodb.com/docs/manual/tutorial/manage-the-database-profiler/).

Pembaruan (2026-11-06): yang masih belum:
- MongoDB "ukuran working set" belum punya rujukan resmi yang terbaca. Halaman production notes tidak berhasil dibuka, dan sumber komunitas yang ditemukan berbeda pendapat apakah working set harus muat di RAM.
- SQL Server "statistik tunggu" belum diperiksa.
- Status `verified` tetap belum.

## Verifikasi (2026-11-06): pembaruan lanjutan (3)
Pembaruan (2026-11-06): dua klaim terbuka kini didukung dokumentasi resmi. SQL Server: `sys.dm_os_wait_stats` adalah tampilan agregat wait yang dialami thread; wait dibagi resource, queue, dan external, dan statistiknya kumulatif sejak reset atau restart engine. MongoDB: working set didefinisikan sebagai jumlah semua indeks ditambah kumpulan dokumen yang sering diakses. Halaman production notes MongoDB yang dibuka tidak menyebut working set. Aturan RAM sekitar dua kali working set berlaku bila cache WiredTiger 50% RAM (cluster M40 ke atas); M30 ke bawah 25%. `verified` tetap belum.

| Klaim | Hasil | Sumber |
|---|---|---|
| SQL Server: DMV wait statistik, kategori resource, queue, external, sifat kumulatif | cocok | https://learn.microsoft.com/en-us/sql/relational-databases/system-dynamic-management-views/sys-dm-os-wait-stats-transact-sql |
| MongoDB: definisi working set (indeks plus dokumen sering diakses) | cocok (Atlas sizing) | https://www.mongodb.com/docs/atlas/sizing-tier-selection/ |
| MongoDB production notes: working set | tidak disebut di halaman; cache default WiredTiger dibaca dari halaman | https://www.mongodb.com/docs/manual/administration/production-notes/ |

Belum: versi LTS MongoDB 9.0.0, padanan MariaDB untuk Group Replication, dan klaim failover PostgreSQL lewat alat eksternal.

## Status (2026-11-06)
Dilewati atas permintaan pemilik. Tetap `verified: belum` dan tidak dihapus: catatan ini masih dirujuk 9 catatan lain, jadi belum ada dasar penghapusan (aturan H24 mensyaratkan tidak ada keterkaitan sama sekali). Penghapusan hanya dilakukan setelah pemilik mengonfirmasi secara eksplisit.
