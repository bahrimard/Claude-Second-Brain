---
node_id: met-dba-insiden-pemulihan
node_para: resource
title: DBA - respons insiden database dan pemulihan
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-06
summary: Menangani insiden database: prinsip respons, triase, runbook untuk disk penuh, koneksi habis, lock, replikasi putus, data terhapus, korupsi, ransomware, serta komunikasi, pemulihan, dan post-mortem tanpa menyalahkan.
part_of: [Administrasi database (DBA)]
relates: [DBA - backup restore PITR dan uji pemulihan, DBA - replikasi high availability dan failover, DBA - performa dan tuning berbasis bukti, DBA - pemantauan alarm dan perencanaan kapasitas, DBA - keamanan database - akses enkripsi audit dan hardening, BCP dan DR (BIA RTO-RPO strategi latihan), SRE dan observabilitas (SLI SLO alert postmortem), Perbaikan berkelanjutan (PDCA PIR tech debt KPI), Praktik ITIL 4 kunci untuk operasi]
---
## Inti
- **Prioritas: lindungi data, pulihkan layanan, cari akar masalah.** Hindari tindakan yang memperburuk atau merusak bukti.
- **Jangan timpa atau hapus apa pun sebelum ada salinan dan pemahaman.** Pulihkan ke lokasi terpisah, verifikasi, baru tukar.
- **Satu pemimpin insiden, satu saluran komunikasi, satu catatan waktu.** Catat setiap tindakan (apa, kapan, siapa).
- **Runbook dan latihan sebelum insiden.** Ikuti runbook; penyimpangan dicatat.
- **Komunikasi berkala dan jujur** ke pemilik layanan dan pemangku kepentingan, tanpa spekulasi.
- **Post-mortem tanpa menyalahkan** menghasilkan perbaikan proses dan sistem ([[Perbaikan berkelanjutan (PDCA PIR tech debt KPI)]]).
- **Insiden data pribadi atau akses tak sah** memicu proses keamanan dan kepatuhan; kewajiban dari catatan regulasi, bukan ingatan ([[Backend - keamanan data - klasifikasi enkripsi kunci dan siklus hidup]]).

## Detail
### Alur respons
| Langkah | Isi |
|---|---|
| Deteksi | Alarm, laporan pengguna, pemantauan ([[DBA - pemantauan alarm dan perencanaan kapasitas]]) |
| Triase | Dampak, cakupan, kategori, tingkat keparahan, apakah ada risiko data atau keamanan |
| Pembatasan | Hentikan penyebaran: alihkan lalu lintas, matikan pekerjaan bermasalah, isolasi node, cabut akun yang dicurigai |
| Diagnosis | Log, metrik, perubahan terbaru, riwayat sesi |
| Tindakan | Sesuai runbook; perubahan kecil dan terukur |
| Verifikasi | Layanan pulih, data konsisten, replikasi dan backup normal |
| Komunikasi | Pembaruan berkala; pemberitahuan selesai |
| Pascainsiden | Post-mortem, tindakan korektif, pembaruan runbook |

### Kategori dan tindakan umum
| Insiden | Tanda | Tindakan awal | Pencegahan |
|---|---|---|---|
| Disk penuh | Penulisan gagal, database berhenti | Bebaskan ruang aman (log lama sesuai kebijakan, berkas sementara), tambah volume; jangan menghapus berkas data atau log yang dibutuhkan pemulihan | Proyeksi pertumbuhan, alarm, retensi ([[DBA - pemantauan alarm dan perencanaan kapasitas]]) |
| Koneksi habis | Aplikasi gagal terhubung | Identifikasi penyebab (kebocoran, query lambat, lonjakan), akhiri sesi bermasalah dengan hati-hati, atur batas | Pool terhitung, timeout ([[DBA - performa dan tuning berbasis bukti]]) |
| Lock atau deadlock menumpuk | Latensi melonjak, sesi menunggu | Temukan sesi pemegang lock, tinjau dampak sebelum mengakhiri, perbaiki penyebab | Transaksi pendek, urutan akses konsisten |
| Query tak terkendali | CPU atau I/O jenuh | Identifikasi, batasi atau hentikan query, koordinasi dengan tim aplikasi | Batas sumber daya, ulasan query |
| Replikasi putus atau lag tinggi | Replika tertinggal atau berhenti | Periksa jaringan, sumber daya, galat; bangun ulang replika bila perlu; ubah routing baca | Pemantauan lag, kapasitas ([[DBA - replikasi high availability dan failover]]) |
| Primer gagal | Layanan tidak merespons | Failover sesuai runbook setelah memastikan primer benar-benar mati | Latihan failover |
| Data terhapus atau diubah keliru | Laporan pengguna, anomali | Hentikan perubahan lanjutan, pulihkan ke titik sebelum kejadian di lokasi terpisah, ekstrak data yang hilang, rekonsiliasi | Hak minimal, perubahan terkontrol, replika tertunda |
| Korupsi data | Galat integritas, hasil aneh | Hentikan tulis bila perlu, tentukan cakupan, pulihkan dari backup bersih, selidiki penyebab perangkat keras atau perangkat lunak | Pemeriksaan integritas berkala, penyimpanan andal |
| Backup gagal | Alarm backup | Perbaiki segera, jalankan backup ulang, periksa rantai log | Pemantauan backup, uji restore ([[DBA - backup restore PITR dan uji pemulihan]]) |
| Akun bocor atau akses tak sah | Login tak lazim, alarm audit | Cabut atau putar kredensial, isolasi akses, jaga bukti, telusuri aktivitas, libatkan keamanan | Hak minimal, audit, MFA ([[DBA - keamanan database - akses enkripsi audit dan hardening]]) |
| Ransomware atau pemerasan data | Data terenkripsi, permintaan tebusan | Isolasi jaringan, jangan menyentuh backup yang belum diisolasi, pulihkan dari salinan immutable di lingkungan bersih, libatkan keamanan dan hukum | Salinan immutable, segmentasi, hak minimal |
| Bencana lokasi | Pusat data tak tersedia | Aktifkan DR sesuai rencana ([[BCP dan DR (BIA RTO-RPO strategi latihan)]]) | Latihan DR |

### Prinsip pemulihan data
1. **Tentukan titik pemulihan** (kapan data masih benar) dari log dan keterangan.
2. **Pulihkan ke instance terpisah** dan verifikasi sebelum menimpa produksi ([[DBA - backup restore PITR dan uji pemulihan]]).
3. **Rekonsiliasi** data yang berubah setelah titik pemulihan (transaksi yang harus diulang atau digabung) bersama pemilik data.
4. **Catat kehilangan data** (RPO aktual) dan komunikasikan.
5. **Verifikasi integritas dan fungsi** sebelum membuka layanan kembali.

### Komunikasi insiden
| Hal | Praktik |
|---|---|
| Peran | Pemimpin insiden, pencatat, penghubung komunikasi, pelaksana teknis |
| Kanal | Satu saluran insiden, satu halaman status untuk pemangku kepentingan |
| Isi pembaruan | Status, dampak, tindakan, perkiraan waktu berikutnya |
| Frekuensi | Teratur sesuai tingkat keparahan |
| Eskalasi | Aturan kapan menaikkan ke manajemen, keamanan, hukum, regulator (dibaca dari kebijakan dan regulasi yang berlaku) |

### Post-mortem tanpa menyalahkan
| Bagian | Isi |
|---|---|
| Ringkasan dan dampak | Apa terjadi, siapa terdampak, durasi, kehilangan data |
| Kronologi | Waktu deteksi, respons, pemulihan |
| Akar masalah dan faktor pemicu | Mengapa terjadi dan mengapa tidak terdeteksi lebih awal |
| Yang berjalan baik dan buruk | Pelajaran proses |
| Tindakan korektif | Pemilik, tenggat, ukuran keberhasilan |
| Pembaruan | Runbook, alarm, pelatihan, arsitektur |

Pelacakan tindakan sampai selesai; masukkan ke capture dan tinjauan mingguan (RULES H4, H7).

### Latihan
Latih skenario di atas secara berkala (hapus tak sengaja, restore PITR, failover, disk penuh, kompromi akun) dalam lingkungan aman; ukur waktu dan perbaiki runbook ([[BCP dan DR (BIA RTO-RPO strategi latihan)]]).

### Anti-pattern
Bertindak sebelum memahami; menimpa produksi saat memulihkan tanpa verifikasi; tidak mencatat tindakan; tidak ada pemimpin insiden; komunikasi sporadis; menyalahkan individu; runbook usang; tak pernah melatih; menghapus berkas log untuk membebaskan ruang tanpa memahami dampaknya.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| Replika tertunda sebagai perlindungan dari kesalahan manusia (PostgreSQL, MySQL) | cocok | https://www.postgresql.org/docs/current/runtime-config-replication.html ; https://dev.mysql.com/doc/refman/8.4/en/replication-delayed.html |
| Jangan menghapus berkas log yang dibutuhkan pemulihan (log transaksi SQL Server tumbuh sampai backup log dilakukan pada model full dan bulk-logged) | cocok | https://learn.microsoft.com/en-us/sql/relational-databases/backup-restore/recovery-models-sql-server |
| Alur respons, runbook, post-mortem, ransomware | tak terverifikasi (praktik umum, bukan klaim produk) | - |

## Verifikasi (2026-11-05): belum
Tidak mengutip standar atau produk tertentu. Isinya praktik umum. Perlu keputusan pemilik: diterima sebagai praktik umum, atau dicek ke dokumentasi tiap engine.
Status `verified` tetap belum sampai alasan ini tertutup.

## Verifikasi (2026-11-06): pembaruan
Pembaruan: bagian post-mortem tanpa menyalahkan cocok dengan Google SRE bab 15. Bagian triase dan runbook belum punya rujukan.

## Verifikasi (2026-11-06)
Kriteria praktik umum: referensi resmi atau terkemuka menjelaskan topik ini sebagai praktik umum. Detail spesifik organisasi ini tidak diverifikasi dan tetap menjadi praktik internal.
- Google SRE, bab 14 Managing Incidents (sre.google/sre-book/incident-response/): tujuan manajemen insiden dan pemulihan layanan
- Google SRE Workbook, bab 9 Incident Response (sre.google/workbook/incident-response/): peran yang jelas dan deklarasi insiden dini
- Google SRE, bab 15 Postmortem Culture (sre.google/sre-book/postmortem-culture/): post-mortem tanpa menyalahkan
