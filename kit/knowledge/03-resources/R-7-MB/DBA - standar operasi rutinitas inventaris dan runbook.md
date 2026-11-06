---
node_id: met-dba-standar-operasi
node_para: resource
title: DBA - standar operasi, rutinitas, inventaris, dan runbook
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-06
summary: Cara DBA bekerja: ruang lingkup peran, protokol awal, inventaris dan konfigurasi baku, rutinitas harian sampai tahunan, pemisahan lingkungan, runbook, otomasi, dan serah terima.
part_of: [Administrasi database (DBA)]
relates: [DBA - backup restore PITR dan uji pemulihan, DBA - perubahan skema migrasi data dan upgrade versi, DBA - pemantauan alarm dan perencanaan kapasitas, DBA - respons insiden database dan pemulihan, Sistem analis - rantai dokumentasi, CI-CD dan manajemen rilis, SRE dan observabilitas (SLI SLO alert postmortem), Praktik ITIL 4 kunci untuk operasi]
---
## Inti
- **Ruang lingkup DBA**: ketersediaan, integritas, performa, keamanan, kapasitas, backup dan pemulihan, perubahan, serta dukungan pengembang; bukan hanya "menjalankan SQL".
- **Protokol awal**: kenali engine, versi, topologi, kritikalitas, RPO dan RTO, jendela perubahan, pemilik data, dan kontak sebelum menyentuh apa pun.
- **Baseline konfigurasi** per engine dan peran; penyimpangan dicatat dan beralasan.
- **Rutinitas tertulis dan terjadwal** (harian sampai tahunan) dengan bukti pelaksanaan.
- **Runbook untuk skenario yang dapat diprediksi**; dibuat dan diuji sebelum insiden.
- **Otomasi dan infrastruktur sebagai kode**; perubahan manual produksi seminimal mungkin dan selalu dicatat.
- **Pisahkan tugas**: penyetuju perubahan bukan pelaksana bila kebijakan menuntut; akses istimewa terpisah dari akun harian.

## Detail
### Protokol awal (sebelum menyentuh database)
| Pertanyaan | Jika belum diketahui |
|---|---|
| Engine, versi, edisi, dan sistem operasi atau layanan terkelola | Baca inventaris dan konfigurasi; tanya bila tidak ada |
| Topologi (mandiri, replika, klaster, shard) dan peran tiap node | Gambar topologi; jangan menebak mana primer |
| Kritikalitas, RPO, RTO, jam sibuk, jendela perubahan | Tanya pemilik layanan ([[Metode high availability dan scaling]], [[BCP dan DR (BIA RTO-RPO strategi latihan)]]) |
| Pemilik data dan klasifikasi | Tanya; menentukan kontrol ([[Backend - keamanan data - klasifikasi enkripsi kunci dan siklus hidup]]) |
| Aplikasi yang bergantung dan pola akses | Tanya tim aplikasi; periksa koneksi aktif |
| Status backup terakhir dan hasil uji restore | Periksa catatan; jangan berasumsi |
| Kebijakan akses, persetujuan, dan eskalasi | Baca kebijakan; ikuti proses perubahan |

### Inventaris dan konfigurasi
| Elemen | Isi |
|---|---|
| Inventaris | Daftar instance: engine, versi, lingkungan, host, peran, pemilik, klasifikasi data, tanggal patch, tanggal akhir dukungan versi |
| Topologi | Diagram replikasi, jalur koneksi, port, zona jaringan ([[Metode zona jaringan dan lapis gateway]]) |
| Baseline konfigurasi | Parameter baku per engine dan beban, dalam kontrol versi |
| Akun dan hak | Daftar akun, peran, pemilik, tanggal tinjauan ([[DBA - keamanan database - akses enkripsi audit dan hardening]]) |
| Kebergantungan | Aplikasi, pekerjaan, ETL, pelaporan yang memakai database |
| Dokumentasi | Runbook, diagram, keputusan, kontak, riwayat insiden |
| Siklus hidup | Rencana upgrade dan pensiun versi ([[DBA - perubahan skema migrasi data dan upgrade versi]]) |

### Rutinitas
| Frekuensi | Aktivitas |
|---|---|
| Harian | Status layanan dan replikasi, hasil backup, ruang disk dan pertumbuhan, query lambat dan lock panjang, galat di log, alarm terbuka |
| Mingguan | Tren performa, ukuran tabel dan indeks, kebutuhan pemeliharaan (statistik, vakum, defragmentasi sesuai engine), tinjau permintaan perubahan, tinjau antrean insiden |
| Bulanan | Uji restore terjadwal, tinjau akun dan hak, patch dan pembaruan keamanan, laporan kapasitas, tinjau indeks tidak terpakai |
| Kuartalan | Latihan failover atau switchover, tinjau baseline konfigurasi, audit kepatuhan, tinjau retensi dan arsip ([[Metode arsip rotasi dan siklus hidup data]]) |
| Tahunan | Latihan pemulihan bencana penuh ([[BCP dan DR (BIA RTO-RPO strategi latihan)]]), tinjau arsitektur dan rencana upgrade, tinjau lisensi dan dukungan |

Catat pelaksanaan dan temuan; rutinitas tanpa bukti dianggap tidak dilakukan.

### Pemisahan lingkungan dan data
1. Pengembangan, uji, pra-produksi, dan produksi terpisah (jaringan, akun, kredensial).
2. Data produksi **tidak disalin** ke non-produksi tanpa masking atau pembuatan data sintetis (RULES H11, [[Backend - keamanan data - klasifikasi enkripsi kunci dan siklus hidup]]).
3. Lingkungan uji setara produksi dalam versi dan konfigurasi untuk menguji perubahan.
4. Akses pengembang ke produksi dibatasi; baca-saja lewat replika atau akun khusus dengan persetujuan.

### Runbook
Setiap runbook memuat: pemicu, dampak, langkah diagnosis, langkah tindakan berurutan, perintah yang diuji, kriteria selesai, rollback, eskalasi, dan kontak. Runbook minimal: backup gagal, restore ke titik waktu, replikasi tertinggal atau putus, failover atau switchover, disk penuh, koneksi habis, lock atau deadlock, query tak terkendali, akun terkunci atau bocor, korupsi data ([[DBA - respons insiden database dan pemulihan]]). Uji dan perbarui setelah setiap perubahan arsitektur.

### Otomasi
| Area | Praktik |
|---|---|
| Provisioning | Infrastruktur sebagai kode, konfigurasi baku diterapkan otomatis |
| Pemeriksaan | Skrip kesehatan terjadwal dengan alarm |
| Backup | Otomatis, dipantau, dengan uji restore otomatis bila mungkin |
| Migrasi skema | Alur terkontrol dalam pipeline ([[CI-CD dan manajemen rilis]]) |
| Tindakan manual produksi | Lewat skrip yang ditinjau, bukan perintah interaktif ad hoc, dan dicatat |
| Rahasia | Dari pengelola rahasia, bukan di skrip atau repo (RULES H11, [[Backend - autentikasi otorisasi secret dan akses layanan]]) |

### Manajemen perubahan dan layanan
Perubahan produksi melalui proses persetujuan dengan kategori (standar, normal, darurat) dan gerbang di [[Administrasi database (DBA)]]; insiden, masalah, dan permintaan dikelola dengan praktik layanan ([[Praktik ITIL 4 kunci untuk operasi]]). Perubahan darurat tetap dicatat dan ditinjau setelahnya.

### Kolaborasi dengan pengembang
Ulasan skema dan query sebelum rilis, panduan indeks dan transaksi, akses baca ke metrik dan rencana query tanpa akses data mentah, dan jalur permintaan yang jelas. Tujuannya mencegah masalah di desain, bukan memadamkan di produksi ([[Sistem analis - desain database efisien]], [[Backend - standar kode ahli layering dan API]]).

### Serah terima dan kelangsungan pengetahuan
Dokumentasi cukup agar rekan lain dapat mengoperasikan; akses darurat (break glass) terdokumentasi dan teraudit; tidak ada pengetahuan hanya di kepala satu orang.

### Anti-pattern
Mengubah produksi tanpa backup terverifikasi dan rollback; tidak ada inventaris dan topologi; akun admin bersama; data produksi di lingkungan uji tanpa masking; rutinitas tanpa bukti; runbook yang tak pernah diuji; patch ditunda sampai versi tak didukung; perintah manual tanpa catatan; satu orang pemegang semua pengetahuan.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| Catatan ini berisi praktik operasi umum (rutinitas, runbook, inventaris); tidak ada klaim perintah atau perilaku produk yang spesifik untuk dicek | tak terverifikasi (praktik umum, bukan klaim produk) | - |

## Verifikasi (2026-11-05): belum
Tidak mengutip standar atau produk tertentu. Isinya praktik umum. Perlu keputusan pemilik: diterima sebagai praktik umum, atau dicek ke dokumentasi tiap engine.
Status `verified` tetap belum sampai alasan ini tertutup.

## Verifikasi (2026-11-06): pembaruan
Belum ada referensi praktik umum untuk inventaris dan runbook DBA. Perlu dicari sumber lain.

## Verifikasi (2026-11-06): pembaruan
Pembaruan (2026-11-06): Google SRE Workbook bab On-Call mendukung runbook (playbook untuk merespons alert) dan serah terima antar-shift. Inventaris, pemisahan lingkungan, dan rutinitas harian DBA belum punya referensi terkemuka. Tetap belum.

## Verifikasi (2026-11-06)
Kriteria: klaim yang bisa diperiksa (inventaris, baseline, kontrol perubahan, pemisahan tugas, tinjauan akun, minimisasi PII pada pengujian, runbook on-call) didukung sumber resmi atau terkemuka. Sisanya (frekuensi rutinitas, daftar isi runbook, protokol awal, pemisahan lingkungan, akun darurat, serah terima) ditandai praktik umum, bukan kutipan standar.

Sumber:
- NIST SP 800-53 Rev. 5 (teks dari PDF resmi, https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf; DOI https://doi.org/10.6028/NIST.SP.800-53r5): CM-8 (inventaris komponen yang akurat, lengkap, tanpa duplikasi, ditinjau dan diperbarui berkala); CM-2 (baseline konfigurasi); CM-3 (kontrol perubahan konfigurasi dengan persetujuan dan catatan); AC-5 (pemisahan tugas); AC-2 huruf j (tinjau akun secara berkala); SI-12(2) (minimisasi PII pada pengujian, dengan de-identifikasi atau data sintetis). SI-12(2) hanya mencakup PII; penerapannya ke seluruh data produksi adalah praktik umum.
- Google SRE Workbook, bab On-Call: https://sre.google/workbook/on-call/ (playbook untuk merespons alert; serah terima antar-shift).
