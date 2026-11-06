---
node_id: met-dba-kapasitas-monitoring
node_para: resource
title: DBA - pemantauan, alarm, dan perencanaan kapasitas
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-06
summary: Memantau database: metrik inti (ketersediaan, latensi, sumber daya, replikasi, backup), alarm yang dapat ditindaklanjuti, tren pertumbuhan data, perencanaan kapasitas, dan laporan berkala.
part_of: [Administrasi database (DBA)]
relates: [Kapasitas dan biaya operasi (capacity planning FinOps), SRE dan observabilitas (SLI SLO alert postmortem), DBA - performa dan tuning berbasis bukti, DBA - replikasi high availability dan failover, DBA - backup restore PITR dan uji pemulihan, DBA - respons insiden database dan pemulihan, Sistem analis - desain database efisien, Metode arsip rotasi dan siklus hidup data]
---
## Inti
- **Pantau apa yang memengaruhi pengguna dan data**: ketersediaan, latensi, galat, saturasi sumber daya, replikasi, dan backup.
- **Alarm harus dapat ditindaklanjuti**: tiap alarm punya penyebab diketahui, pemilik, dan langkah runbook. Alarm yang diabaikan menurunkan kepercayaan pada semua alarm.
- **Tren mengalahkan ambang**: laju pertumbuhan dan pola mingguan memperingatkan sebelum disk penuh atau sumber daya habis.
- **Kapasitas direncanakan dari data nyata** (pertumbuhan, beban puncak) dan proyeksi bisnis, bukan reaksi insiden ([[Kapasitas dan biaya operasi (capacity planning FinOps)]]).
- **Satu garis dasar per database** untuk membedakan normal dan anomali.
- **Pemantauan tidak boleh membocorkan data sensitif** (kueri berparameter, isi baris); aksesnya terkontrol.
- Metrik dan tampilan berbeda per engine ([[DBA - praktik per engine dan terkelola lawan self-hosted]]).

## Detail
### Metrik inti
| Kategori | Metrik | Mengapa |
|---|---|---|
| Ketersediaan | Layanan hidup, dapat menerima koneksi, uji kueri sintetis, peran node | Gagal terdeteksi sebelum pengguna |
| Latensi dan throughput | Latensi p95 dan p99 per jenis kueri, transaksi per detik, kueri aktif | Pengalaman pengguna dan beban |
| Galat | Kegagalan koneksi, timeout, deadlock, rollback, galat log | Masalah aplikasi atau database |
| Koneksi | Aktif, menganggur, menunggu, mendekati batas | Habisnya koneksi |
| Sumber daya | CPU, memori, swap, I/O (IOPS, latensi, antrean), jaringan | Saturasi |
| Penyimpanan | Ruang data, log, temp, pertumbuhan harian | Disk penuh menghentikan database |
| Cache dan memori | Rasio hit buffer, tekanan memori | Efisiensi I/O |
| Lock dan tunggu | Waktu tunggu lock, sesi menunggu, statistik tunggu | Kontensi |
| Replikasi | Peran, lag, kesehatan, kesinambungan log ([[DBA - replikasi high availability dan failover]]) | RPO dan failover |
| Backup | Waktu terakhir sukses, durasi, ukuran, rantai log ([[DBA - backup restore PITR dan uji pemulihan]]) | Kemampuan pulih |
| Pemeliharaan | Vakum atau statistik, fragmentasi, pekerjaan terjadwal | Kesehatan jangka panjang |
| Keamanan | Login gagal, perubahan hak, akses tak lazim ([[DBA - keamanan database - akses enkripsi audit dan hardening]]) | Deteksi insiden |

### Alarm yang baik
| Prinsip | Praktik |
|---|---|
| Berbasis dampak | Utamakan gejala yang memengaruhi layanan, bukan semua fluktuasi |
| Tingkat keparahan | Kritis (tindakan segera), peringatan (tindakan dalam jam kerja), informasi |
| Konteks | Memuat database, metrik, ambang, tautan runbook |
| Ambang dari garis dasar dan tren | Hindari angka acak; gunakan laju perubahan untuk disk dan lag |
| Redundansi | Alarm tidak bergantung pada sistem yang dipantau (jalur pemantauan sendiri); heartbeat untuk mendeteksi pemantau mati |
| Peredam | Hindari banjir alarm bertingkat; korelasikan |
| Pemilik dan eskalasi | Siapa dipanggil, kapan eskalasi |
| Tinjauan | Alarm berisik atau tak berguna ditinjau dan diperbaiki berkala ([[SRE dan observabilitas (SLI SLO alert postmortem)]]) |

### Pemantauan penyimpanan dan pertumbuhan
1. Lacak ukuran per database, tabel, dan indeks; laju pertumbuhan mingguan dan bulanan.
2. **Hitung hari tersisa sebelum penuh** dari laju pertumbuhan dan beri alarm pada ambang waktu (mis. kurang dari 14 hari), bukan hanya persentase.
3. Pantau pertumbuhan log transaksi dan file sementara; penyebab umum disk penuh mendadak.
4. Identifikasi tabel yang tumbuh tak wajar; tinjau retensi dan arsip ([[Metode arsip rotasi dan siklus hidup data]]).
5. Pemeliharaan (pembersihan, kompresi, partisi) direncanakan berdasarkan data.

### Perencanaan kapasitas
| Langkah | Isi |
|---|---|
| Garis dasar | Beban, sumber daya, pertumbuhan saat ini |
| Proyeksi | Pertumbuhan pengguna, transaksi, data dari rencana bisnis dan musiman |
| Model | Hubungan beban ke sumber daya (CPU per transaksi, I/O per kueri) dari pengukuran dan uji beban |
| Headroom | Ruang cadangan target (mis. puncak di bawah ambang aman) dan batas yang menyebabkan perluasan |
| Opsi | Optimasi, skala vertikal, replika baca, arsip, partisi, skala horizontal ([[Metode high availability dan scaling]]) |
| Biaya | Perbandingan biaya per opsi, termasuk lisensi dan awan ([[Kapasitas dan biaya operasi (capacity planning FinOps)]]) |
| Tinjauan | Berkala dan sebelum peristiwa puncak |
| Keputusan | Opsi yang berdampak arsitektur menjadi ADR berstatus usulan (H10) |

Rumus kasar throughput dan ukuran data ada di [[Sistem analis - desain database efisien]]; verifikasi dengan uji beban.

### Dasbor dan pelaporan
| Audiens | Isi |
|---|---|
| Operasional (DBA) | Kesehatan saat ini, alarm, sumber daya, replikasi, backup |
| Tim aplikasi | Latensi dan galat per layanan, kueri teratas |
| Manajemen | Ketersediaan, kepatuhan RPO dan RTO, insiden, tren kapasitas dan biaya, risiko |

Laporan bulanan: ketersediaan terhadap target, insiden dan penyebab, kinerja, pertumbuhan, uji restore dan failover, patch dan kepatuhan, rencana kapasitas.

### Pemantauan pemantau
Pantau juga agen dan kolektor; pastikan pemantauan terus berjalan saat insiden; batasi akses ke data pemantauan; simpan retensi metrik cukup untuk analisis tren.

### Anti-pattern
Hanya memantau "hidup atau mati"; alarm berisik tanpa pemilik; ambang statis tanpa tren; tidak memantau backup dan replikasi; disk penuh karena tidak ada proyeksi; log pemantauan memuat data sensitif; kapasitas ditambah hanya setelah insiden; satu dasbor untuk semua audiens.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| Catatan ini berisi praktik pemantauan umum; metrik per engine disebut generik (tidak ada nama tampilan sistem spesifik untuk dicek) | tak terverifikasi (praktik umum, bukan klaim produk) | - |

## Verifikasi (2026-11-05): belum
Tidak mengutip standar atau produk tertentu. Isinya praktik umum. Perlu keputusan pemilik: diterima sebagai praktik umum, atau dicek ke dokumentasi tiap engine.
Status `verified` tetap belum sampai alasan ini tertutup.

## Verifikasi (2026-11-06)
Klaim yang dikutip dicek ke sumber resmi, referensi praktik umum, atau catatan kit yang sudah terverifikasi.
- Google SRE, bab 6 Monitoring Distributed Systems (gejala vs penyebab, alarm yang dapat ditindaklanjuti): https://sre.google/sre-book/monitoring-distributed-systems/
