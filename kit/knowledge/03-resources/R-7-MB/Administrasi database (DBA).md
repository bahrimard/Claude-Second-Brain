---
node_id: hub-dba
node_para: resource
title: Hub administrasi database (DBA)
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-06
summary: Pintu masuk administrasi database (DBA): operasi harian, backup dan restore, replikasi dan HA, performa, keamanan dan akses, perubahan dan upgrade, kapasitas, insiden, serta praktik per engine.
hub: ya
relates: [Rekayasa sistem, Arsitektur IT, Operasi dan perbaikan berkelanjutan, Backend engineering, Sistem analis - desain database efisien, Pemilihan jenis database berdasarkan pola akses, Metode high availability dan scaling, BCP dan DR (BIA RTO-RPO strategi latihan), Metode arsip rotasi dan siklus hidup data]
---
## Inti
- **DBA menjaga data benar dan tersedia**; desain di [[Sistem analis - desain database efisien]] dan [[Pemilihan jenis database berdasarkan pola akses]].
- **Prioritas: integritas, ketersediaan, keamanan.** Backup belum diuji restore dianggap tidak ada ([[DBA - backup restore PITR dan uji pemulihan]], [[BCP dan DR (BIA RTO-RPO strategi latihan)]]).
- **Perubahan produksi**: backup teruji, rollback, uji setara, persetujuan ([[DBA - perubahan skema migrasi data dan upgrade versi]]).
- **Hak minimal, jejak audit** ([[DBA - keamanan database - akses enkripsi audit dan hardening]]); ukur sebelum tuning ([[DBA - performa dan tuning berbasis bukti]]).
- **Runbook sebelum insiden** ([[DBA - respons insiden database dan pemulihan]]).
- **Engine ditentukan user, jangan ditebak** ([[DBA - praktik per engine dan terkelola lawan self-hosted]]).
- Klaim per engine **sebagian belum dicek**.

## Detail
### Router: tugas lawan catatan
| Butuh | Baca |
|---|---|
| Peran DBA, rutinitas harian dan berkala, inventaris, runbook, pemisahan lingkungan | [[DBA - standar operasi rutinitas inventaris dan runbook]] |
| Strategi backup, PITR, uji restore, retensi, enkripsi backup | [[DBA - backup restore PITR dan uji pemulihan]] |
| Replikasi, failover, read replica, split-brain, switchover | [[DBA - replikasi high availability dan failover]] |
| Query lambat, indeks, statistik, lock dan deadlock, konfigurasi, pool koneksi | [[DBA - performa dan tuning berbasis bukti]] |
| Pengguna dan peran, autentikasi, enkripsi, audit, masking, hardening, patching | [[DBA - keamanan database - akses enkripsi audit dan hardening]] |
| Perubahan skema, migrasi data, upgrade versi, nol downtime, cutover, rollback | [[DBA - perubahan skema migrasi data dan upgrade versi]] |
| Pemantauan, alarm, pertumbuhan data, perencanaan kapasitas | [[DBA - pemantauan alarm dan perencanaan kapasitas]] |
| Insiden: disk penuh, replikasi putus, korupsi, data terhapus, lock panjang | [[DBA - respons insiden database dan pemulihan]] |
| Detail per engine (PostgreSQL, MySQL, SQL Server, Oracle, MongoDB, Redis), terkelola lawan self-hosted | [[DBA - praktik per engine dan terkelola lawan self-hosted]] |
| Desain skema, indeks, normalisasi | [[Sistem analis - desain database efisien]] |
| Memilih jenis database | [[Pemilihan jenis database berdasarkan pola akses]] |
| Target availability, RTO dan RPO, HA lawan DR | [[Metode high availability dan scaling]], [[BCP dan DR (BIA RTO-RPO strategi latihan)]] |
| Retensi, arsip, rotasi, tier data | [[Metode arsip rotasi dan siklus hidup data]] |
| Keamanan data dan akses di sisi aplikasi | [[Backend - keamanan data - klasifikasi enkripsi kunci dan siklus hidup]], [[Backend - autentikasi otorisasi secret dan akses layanan]] |

### Gerbang sebelum mengubah produksi (wajib, RULES H16)
| Pertanyaan | Bukti |
|---|---|
| Apa yang berubah, mengapa, dan apa dampaknya pada aplikasi dan beban? | Deskripsi perubahan dan analisis dampak |
| Backup terbaru ada dan **restore-nya terbukti**? | Catatan uji restore, titik pemulihan |
| Sudah diuji di lingkungan yang setara (versi, data, volume)? | Hasil uji dan waktu eksekusi |
| Bagaimana kembali bila gagal, dan berapa lama? | Rencana rollback yang diuji |
| Kapan jendelanya dan siapa yang menyetujui? | Persetujuan perubahan ([[Praktik ITIL 4 kunci untuk operasi]], change enablement) |
| Siapa yang memantau dan apa kriteria berhasil dan gagal? | Daftar metrik dan ambang |
| Siapa yang dikabari dan bagaimana komunikasi bila gagal? | Rencana komunikasi |

Bila salah satu belum terjawab, perubahan belum boleh dijalankan.

### Prinsip lintas catatan
1. **Satu sumber kebenaran per data** dan salinan turunan yang bisa dibangun ulang ([[Pemilihan jenis database berdasarkan pola akses]]).
2. **Pisahkan lingkungan** (pengembangan, uji, produksi); data produksi tidak disalin ke non-produksi tanpa masking (RULES H11).
3. **Akses manusia ke produksi lewat jalur terkontrol**, dengan persetujuan, pencatatan, dan durasi terbatas.
4. **Dokumentasi hidup**: topologi, konfigurasi, runbook, kontak, keputusan ([[Sistem analis - rantai dokumentasi]]).
5. **Latihan** pemulihan dan failover berkala; yang tak pernah dilatih tak akan jalan saat dibutuhkan.
6. **Catat insiden dan pelajaran** sebagai capture (RULES H4) agar tidak berulang.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| Hub tidak memuat klaim produk spesifik; klaim per engine ada di catatan anggota (platform-engine, backup-restore, replikasi-ha, performa-tuning, perubahan-migrasi) yang jejaknya tercatat di masing-masing | tak terverifikasi (praktik umum, bukan klaim produk) | - |

## Verifikasi (2026-11-05): belum
Hub menyebut MongoDB sebagai salah satu engine. Rujukan per engine belum dicek ke dokumentasi MongoDB.
Status `verified` tetap belum sampai alasan ini tertutup.

## Verifikasi (2026-11-06): pembaruan
Pembaruan (2026-11-06): MongoDB ada sebagai engine dengan dokumentasi resmi (mongodb.com). Rujukan Oracle dan engine lain belum dicek.

## Verifikasi (2026-11-06)
Kriteria praktik umum: referensi resmi atau terkemuka menjelaskan topik ini sebagai praktik umum. Detail spesifik organisasi ini tidak diverifikasi.
- AWS, Role of the DBA when moving to Amazon RDS (tugas DBA: desain skema, tuning, kontrol akses, keamanan, pemulihan): https://aws.amazon.com/blogs/database/part-1-role-of-the-dba-when-moving-to-amazon-rds-responsibilities/
