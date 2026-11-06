---
node_id: met-dba-backup-restore
node_para: resource
title: DBA - backup, restore, PITR, dan uji pemulihan
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-05
summary: Strategi backup dari RPO dan RTO: jenis backup (full, diferensial, inkremental, log), PITR, logis lawan fisik, enkripsi dan akses, retensi 3-2-1, verifikasi dan uji restore, serta kegagalan umum.
part_of: [Administrasi database (DBA)]
relates: [BCP dan DR (BIA RTO-RPO strategi latihan), Metode arsip rotasi dan siklus hidup data, Metode high availability dan scaling, DBA - respons insiden database dan pemulihan, DBA - praktik per engine dan terkelola lawan self-hosted, Backend - keamanan data - klasifikasi enkripsi kunci dan siklus hidup, DBA - keamanan database - akses enkripsi audit dan hardening]
---
## Inti
- **Dirancang dari RPO dan RTO**: RPO menentukan frekuensi (termasuk log), RTO menentukan metode pemulihan ([[BCP dan DR (BIA RTO-RPO strategi latihan)]]).
- **Backup belum diuji restore dianggap tidak ada**; uji terjadwal, terukur waktunya, dan diverifikasi isinya.
- **Aturan 3-2-1**: tiga salinan, dua media, satu di luar lokasi, ditambah salinan **immutable atau terisolasi** untuk ransomware.
- **HA dan replikasi bukan backup**: korupsi dan penghapusan ikut tereplikasi ([[Metode high availability dan scaling]]).
- **Backup sensitif** terenkripsi dan aksesnya diaudit ([[Backend - keamanan data - klasifikasi enkripsi kunci dan siklus hidup]]).
- **Backup konsisten transaksi**, mencakup data, log, konfigurasi, kunci enkripsi, dan akun.
- Perintah beda per engine dan versi; verifikasi ke dokumentasi resmi ([[DBA - praktik per engine dan terkelola lawan self-hosted]]).

## Detail
### Jenis backup dan kegunaannya
| Jenis | Isi | Kelebihan | Kekurangan |
|---|---|---|---|
| Penuh (full) | Seluruh data | Pemulihan sederhana | Besar dan lambat |
| Diferensial | Perubahan sejak backup penuh terakhir | Pemulihan dua langkah | Tumbuh sampai penuh berikutnya |
| Inkremental | Perubahan sejak backup terakhir apa pun | Kecil dan cepat | Pemulihan butuh rantai lengkap |
| Log transaksi (arsip WAL, binlog, dan sejenis) | Perubahan berkelanjutan | Memungkinkan **PITR** dan RPO sangat kecil | Perlu rantai tak putus dan penyimpanan terkelola |
| Snapshot penyimpanan | Citra volume pada satu waktu | Cepat | Harus konsisten dengan database; bukan pengganti backup logis |
| Logis (ekspor SQL atau dokumen) | Skema dan data portabel | Lintas versi dan platform, selektif | Lambat untuk data besar |
| Fisik (berkas data) | Salinan berkas biner | Cepat dipulihkan untuk data besar | Terikat versi dan platform |

Kombinasi umum: penuh berkala, diferensial atau inkremental di antaranya, plus log berkelanjutan untuk PITR. Backup logis melengkapi (migrasi, pemulihan selektif).

**Istilah berbeda per engine.** Definisi di tabel adalah istilah umum. SQL Server: diferensial = perubahan sejak backup penuh terakhir. Oracle RMAN: incremental level 1 secara bawaan bersifat differential (sejak level 0 atau 1 terakhir, setara "inkremental" di sini), sedangkan cumulative (sejak level 0 terakhir) setara "diferensial" di sini. Cek istilah di dokumentasi engine yang dipakai.

### Merancang strategi
| Langkah | Isi |
|---|---|
| Tentukan RPO dan RTO per database | Dari BIA dan kritikalitas |
| Pilih kombinasi jenis dan jadwal | Memenuhi RPO (frekuensi log) dan RTO (metode pemulihan) |
| Pilih lokasi dan media | Sesuai 3-2-1, termasuk luar lokasi dan salinan terisolasi |
| Tetapkan retensi | Dari kebutuhan bisnis, audit, dan regulasi; hapus saat habis ([[Metode arsip rotasi dan siklus hidup data]]) |
| Rancang akses dan enkripsi | Akun terpisah, kunci terpisah, jejak audit |
| Tetapkan pemantauan dan alarm | Backup gagal, terlambat, ukuran anomali, rantai putus |
| Dokumentasikan prosedur restore | Runbook diuji ([[DBA - respons insiden database dan pemulihan]]) |
| Rancang uji restore | Frekuensi, cakupan, kriteria sukses |

### Pemulihan ke titik waktu (PITR)
1. Pilih backup penuh terakhir sebelum titik tujuan.
2. Terapkan diferensial atau inkremental yang diperlukan.
3. Putar ulang log transaksi sampai tepat sebelum kejadian (mis. sebelum perintah hapus keliru).
4. Pulihkan ke instance terpisah, verifikasi, lalu ekstrak atau tukar sesuai kebutuhan; jangan menimpa produksi sebelum yakin.
5. Catat titik waktu dan keputusan.

Prasyarat PITR berbeda per engine: PostgreSQL butuh backup dasar plus arsip WAL (dump pg_dump tidak bisa dipakai untuk PITR); MySQL butuh log biner sejak backup penuh; SQL Server butuh model pemulihan full (simple tidak mendukung backup log dan PITR; bulk-logged tidak mendukung PITR bila log backup memuat operasi bulk); Oracle memakai mode ARCHIVELOG dan arsip redo (cek dokumentasi versi yang dipakai).

### Verifikasi dan uji restore
| Tingkat | Apa yang diuji | Frekuensi |
|---|---|---|
| Keberhasilan tugas | Backup selesai tanpa galat, ukuran wajar | Setiap kali |
| Integritas berkas | Checksum atau verifikasi bawaan alat | Setiap kali |
| Restore otomatis | Memulihkan ke lingkungan uji dan memeriksa konsistensi (jumlah baris, pemeriksaan integritas, kueri sampel) | Mingguan atau bulanan untuk sistem penting |
| Restore penuh berwaktu | Memulihkan seluruh sistem dan mengukur terhadap RTO | Kuartalan atau tahunan |
| Latihan bencana | Pemulihan di lokasi lain, lewat runbook, oleh orang yang berbeda | Tahunan ([[BCP dan DR (BIA RTO-RPO strategi latihan)]]) |

Hasil uji dicatat (tanggal, durasi, titik pemulihan, masalah, perbaikan). Jika waktu restore melebihi RTO, ubah strategi.

### Keamanan backup
| Kontrol | Praktik |
|---|---|
| Enkripsi | Terenkripsi saat transit dan saat disimpan; kunci dikelola terpisah dan didukung cadangan kunci |
| Akses | Hak minimal, akun layanan khusus, pemisahan tugas antara yang menjalankan dan yang menghapus backup |
| Immutability | Penyimpanan tak dapat diubah atau terisolasi untuk salinan kunci |
| Audit | Catatan akses, ekspor, dan penghapusan backup |
| Lingkungan | Backup produksi tidak dipulihkan ke non-produksi tanpa masking ([[Backend - keamanan data - klasifikasi enkripsi kunci dan siklus hidup]]) |
| Penghapusan | Backup kedaluwarsa dihapus aman sesuai retensi |

### Kegagalan umum dan pencegahan
| Kegagalan | Pencegahan |
|---|---|
| Backup berjalan tapi tak dapat dipulihkan | Uji restore berkala dengan verifikasi isi |
| Rantai log putus sehingga PITR mustahil | Pantau kesinambungan log, alarm saat celah |
| Kunci enkripsi hilang | Cadangan kunci terpisah dan teruji |
| Backup hanya di server yang sama | Salinan terpisah dan luar lokasi |
| Backup tidak konsisten | Gunakan mekanisme konsisten engine, bukan menyalin berkas mentah saat berjalan |
| Waktu restore melampaui RTO | Ukur dan sesuaikan metode (fisik, replika, snapshot) |
| Retensi tidak sesuai kebutuhan | Tinjau kebijakan retensi dan jadwal |
| Backup membebani produksi | Jadwalkan di jam sepi, pakai replika untuk backup bila sesuai |
| Backup tidak mencakup konfigurasi dan akun | Sertakan konfigurasi, skema, dan kredensial terkelola |
| Ransomware menghapus backup | Salinan immutable dan akun terpisah |

### Pemeliharaan dan pelaporan
Pantau durasi, ukuran, tingkat keberhasilan, dan umur backup terakhir; laporkan kepatuhan RPO dan RTO per database; tinjau strategi saat arsitektur, ukuran data, atau kebutuhan bisnis berubah.

### Anti-pattern
Mengandalkan replikasi sebagai backup; tidak pernah menguji restore; satu salinan di server yang sama; backup tidak terenkripsi; kunci tidak dicadangkan; log transaksi tidak diarsipkan padahal RPO kecil; tidak mengukur waktu restore; akses backup terlalu luas; menimpa produksi saat memulihkan tanpa verifikasi.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| PostgreSQL: PITR = backup dasar (pg_basebackup) + arsip WAL; pg_dump logis tidak bisa jadi bagian arsip WAL | cocok | https://www.postgresql.org/docs/current/continuous-archiving.html |
| MySQL: PITR = backup penuh + log biner (aktif bawaan di 8.4) | cocok | https://dev.mysql.com/doc/refman/8.4/en/point-in-time-recovery-binlog.html |
| SQL Server: simple tanpa backup log dan PITR; full dan bulk-logged butuh backup log; bulk-logged tanpa PITR; diferensial = sejak backup penuh dasar | dikoreksi (ditambahkan sebagai prasyarat PITR dan catatan istilah) | https://learn.microsoft.com/en-us/sql/relational-databases/backup-restore/recovery-models-sql-server ; https://learn.microsoft.com/en-us/sql/relational-databases/backup-restore/differential-backups-sql-server |
| Oracle RMAN: istilah differential dan cumulative incremental; ARCHIVELOG untuk backup terbuka dan arsip redo | dikoreksi (ditambahkan catatan istilah) | https://docs.oracle.com/en/database/oracle/oracle-database/19/bradv/rman-backup-concepts.html |
| Oracle: PITR bergantung pada ARCHIVELOG | tak terverifikasi langsung (halaman resmi yang dibaca hanya menyiratkannya); cek dokumentasi versi yang dipakai | - |
| Replika bukan backup (SQL Server AG: secondary bukan backup) | cocok (untuk SQL Server) | https://learn.microsoft.com/en-us/sql/database-engine/availability-groups/windows/overview-of-always-on-availability-groups-sql-server |
| Redis: RDB dapat disalin saat server berjalan; backup AOF perlu menonaktifkan rewrite | cocok | https://redis.io/docs/latest/operate/oss_and_stack/management/persistence/ |
| Aturan 3-2-1, immutability, jadwal uji restore | tak terverifikasi (praktik umum, bukan klaim produk) | - |

## Verifikasi (2026-11-05)
Klaim yang dikutip dicek ke dokumentasi resmi atau katalog. Isi praktik umum dalam catatan ditulis dari praktik umum, bukan dikutip dari standar.
- Oracle RMAN incremental level 1 bersifat differential secara bawaan: https://www.comp.nus.edu.sg/~oradoc/doc10g/backup.102/b14191/rcmconc1005.htm
