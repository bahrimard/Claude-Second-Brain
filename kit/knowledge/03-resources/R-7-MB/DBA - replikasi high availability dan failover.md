---
node_id: met-dba-replikasi-ha
node_para: resource
title: DBA - replikasi, high availability, dan failover
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-05
summary: Mengoperasikan replikasi dan HA database: sinkron lawan asinkron, lag, topologi, failover dan switchover, split-brain, quorum, routing koneksi, read replica, dan latihan failover.
part_of: [Administrasi database (DBA)]
relates: [Metode high availability dan scaling, BCP dan DR (BIA RTO-RPO strategi latihan), DBA - backup restore PITR dan uji pemulihan, DBA - pemantauan alarm dan perencanaan kapasitas, DBA - respons insiden database dan pemulihan, DBA - praktik per engine dan terkelola lawan self-hosted, Backend - konkurensi resiliensi dan transaksi]
---
## Inti
- **HA diturunkan dari target availability, RTO, dan RPO** yang disetujui ([[Metode high availability dan scaling]]); jangan klaster rumit tanpa kebutuhan.
- **Replikasi bukan backup**: data rusak ikut tereplikasi ([[DBA - backup restore PITR dan uji pemulihan]]).
- **Sinkron lawan asinkron = pertukaran RPO dan latensi**: asinkron berisiko kehilangan data saat failover; sinkron menekannya dengan biaya latensi tulis.
- **Failover terotomasi atau terskrip dan terlatih**; failover manual yang tak pernah dilatih gagal saat dibutuhkan.
- **Cegah split-brain**: satu primer pada satu waktu, lewat quorum atau fencing.
- **Aplikasi siap**: koneksi ulang, retry operasi idempoten, pemisahan baca-tulis sadar lag ([[Backend - konkurensi resiliensi dan transaksi]]).
- Fitur per engine berbeda ([[DBA - praktik per engine dan terkelola lawan self-hosted]]); cek dokumentasi resmi.

## Detail
### Topologi
| Topologi | Cocok untuk | Perhatian |
|---|---|---|
| Primer tunggal dengan replika asinkron | Banyak sistem; baca skala dan cadangan panas | Kemungkinan kehilangan transaksi terakhir saat failover |
| Primer dengan replika sinkron | RPO mendekati nol | Latensi tulis, ketersediaan tulis tergantung replika; perilaku saat replika tak terjangkau berbeda per engine (mis. MySQL semi-sinkron kembali ke asinkron setelah batas waktu habis, replika SQL Server AG yang terputus tidak ditunggu), sehingga RPO nol tidak otomatis terjamin |
| Klaster dengan quorum dan pemilihan otomatis | Failover otomatis dan konsisten | Jumlah node ganjil, kompleksitas, jaringan andal |
| Multi-primer atau multi-wilayah | Tulis tersebar, keterbacaan global | Konflik tulis, konsistensi, kompleksitas tinggi; gunakan hanya bila terbukti perlu |
| Replika baca | Skala baca, pelaporan, backup | Data bisa tertinggal (lag); bukan untuk baca yang butuh konsistensi terbaru |
| Replika lintas lokasi | DR | Jarak, lag, dan kapasitas jaringan |
| Replika tertunda (delayed) | Perlindungan dari kesalahan manusia | Bukan pengganti backup; menambah opsi pemulihan |

### Konsistensi dan lag
| Hal | Praktik |
|---|---|
| Pantau lag | Metrik lag per replika dengan alarm ambang; tentukan toleransi per beban |
| Baca setelah tulis | Rutekan baca yang membutuhkan konsistensi ke primer atau tunggu lag; jangan membaca dari replika yang tertinggal untuk data kritis |
| Replika sebagai sumber pelaporan | Terima staleness; beban berat dijauhkan dari primer |
| Beban tulis besar | Dapat menambah lag; batch dan pembatasan laju |
| Konsistensi kuat | Hanya primer atau mode sinkron memberi jaminan sesuai engine |

### Failover dan switchover
| Jenis | Kapan | Langkah umum |
|---|---|---|
| Switchover terencana | Pemeliharaan, patching, uji | Hentikan tulis, pastikan replika sinkron sepenuhnya, promosikan, alihkan koneksi, verifikasi, jadikan primer lama replika |
| Failover tak terencana | Primer gagal | Konfirmasi primer benar-benar mati (hindari split-brain), pilih replika paling mutakhir, promosikan, alihkan lalu lintas, bangun ulang node lama |
| Failback | Kembali ke topologi semula | Terencana, bukan otomatis; lakukan switchover bila perlu |

Aturan: tentukan **kriteria memicu failover** (jangan terlalu sensitif sehingga berayun), **batas waktu**, dan siapa berwenang. Catat setiap peristiwa dan tinjau penyebab.

### Mencegah split-brain
1. Quorum dengan jumlah node ganjil atau saksi (witness) pada lokasi terpisah.
2. Fencing: matikan atau isolasi primer lama sebelum mempromosikan yang baru.
3. Satu penunjuk primer (endpoint, alamat virtual, atau layanan penemuan) yang diperbarui secara atomik.
4. Jaringan khusus replikasi dengan pemantauan.
5. Uji skenario partisi jaringan dalam latihan.

### Routing koneksi
| Mekanisme | Catatan |
|---|---|
| Nama DNS atau alamat virtual untuk primer | TTL dan caching memengaruhi waktu pengalihan |
| Proxy atau pooler database sadar topologi | Mengalihkan lalu lintas, memutus koneksi lama, memisah baca dan tulis |
| Pustaka klien sadar replika | Perlu konfigurasi dan uji |
| Pool koneksi dan retry | Bangun ulang koneksi setelah failover; retry hanya operasi idempoten ([[Backend - konkurensi resiliensi dan transaksi]]) |
| Timeout | Setel agar aplikasi tidak menunggu node mati terlalu lama |

### Replika baca dan skala
Tambahkan replika bila baca menjadi hambatan dan sudah dioptimalkan lebih dulu ([[DBA - performa dan tuning berbasis bukti]]); perhitungkan kapasitas jaringan, lag, dan biaya. Sharding adalah keputusan arsitektur besar: gunakan hanya dengan bukti, rencana pemisahan kunci, dan ADR ([[Metode high availability dan scaling]]).

### Latihan dan verifikasi
| Aktivitas | Frekuensi |
|---|---|
| Switchover terencana | Kuartalan |
| Failover tak terencana terkontrol (mematikan primer di lingkungan uji atau jendela terencana) | Semesteran atau tahunan |
| Uji partisi jaringan dan fencing | Tahunan |
| Verifikasi kapasitas replika mengambil beban penuh | Bersama latihan |
| Tinjau metrik waktu failover terhadap RTO | Setiap latihan |

Hasil dicatat dan memicu perbaikan runbook ([[DBA - respons insiden database dan pemulihan]]).

### Pemantauan
Status peran node, lag replikasi, kesehatan replikasi, kesinambungan log, sumber daya, latensi tulis sinkron, jumlah koneksi per node, dan peristiwa failover ([[DBA - pemantauan alarm dan perencanaan kapasitas]]).

### Anti-pattern
Menganggap replikasi sebagai backup; replika asinkron untuk data yang tak boleh hilang tanpa disadari; dua node dengan failover otomatis tanpa quorum; tidak pernah melatih failover; aplikasi tidak menangani pemutusan koneksi; membaca data kritis dari replika tertinggal; multi-primer tanpa strategi konflik; mengubah topologi tanpa dokumentasi.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| Asinkron dapat kehilangan transaksi saat failover; sinkron menjamin tanpa kehilangan dengan biaya kinerja (PostgreSQL) | cocok | https://www.postgresql.org/docs/current/high-availability.html |
| PostgreSQL: streaming replication asinkron secara bawaan, sinkron lewat synchronous_standby_names; promosi manual lewat pg_ctl promote atau pg_promote | cocok | https://www.postgresql.org/docs/current/warm-standby.html |
| Replika tertunda: PostgreSQL recovery_min_apply_delay | cocok | https://www.postgresql.org/docs/current/runtime-config-replication.html |
| Replika tertunda: MySQL SOURCE_DELAY | cocok | https://dev.mysql.com/doc/refman/8.4/en/replication-delayed.html |
| Replika tertunda: SQL Server log shipping memungkinkan jeda restore; failover log shipping tidak otomatis | cocok | https://learn.microsoft.com/en-us/sql/database-engine/log-shipping/about-log-shipping-sql-server |
| MySQL semi-sinkron: menunggu ack minimal satu replika, kembali ke asinkron saat timeout | dikoreksi (ditambahkan ke tabel topologi) | https://dev.mysql.com/doc/refman/8.4/en/replication-semisync.html |
| MySQL Group Replication: pemilihan primer otomatis, tanpa pengalihan klien bawaan (perlu router/connector) | cocok | https://dev.mysql.com/doc/refman/8.4/en/group-replication.html |
| SQL Server AG: mode commit sinkron/asinkron, failover otomatis butuh sinkron dan kuorum WSFC, secondary bukan backup | cocok | https://learn.microsoft.com/en-us/sql/database-engine/availability-groups/windows/overview-of-always-on-availability-groups-sql-server |
| Oracle Data Guard: switchover terencana, failover, protection mode, Fast-Start Failover | cocok | https://docs.oracle.com/en/database/oracle/oracle-database/19/sbydb/introduction-to-oracle-data-guard-concepts.html |
| MongoDB: pemilihan otomatis, secondary menyalin oplog secara asinkron, arbiter tanpa redundansi data | cocok | https://www.mongodb.com/docs/manual/replication/ |
| Redis Sentinel: monitoring dan failover otomatis, minimal tiga instance, replikasi asinkron tidak menjamin tulis terkonfirmasi | cocok | https://redis.io/docs/latest/operate/oss_and_stack/management/sentinel/ |
| Jumlah node ganjil, saksi, fencing, jadwal latihan | tak terverifikasi (praktik umum, bukan klaim produk) | - |

## Verifikasi (2026-11-05)
Klaim yang dikutip dicek ke dokumentasi resmi atau katalog. Isi praktik umum dalam catatan ditulis dari praktik umum, bukan dikutip dari standar.
- Oracle Data Guard protection modes dan Fast-Start Failover: https://docs.oracle.com/en/database/oracle/oracle-database/26/dgbkr/managing-data-protection-modes.html
