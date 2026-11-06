---
node_id: met-arsitektur-arsip-rotasi-data
node_para: resource
title: Metode arsip, rotasi, dan siklus hidup data
type: method
status: aktif
source: rekomendasi
updated: 2026-10-29
summary: Membedakan arsip, backup, rotasi, partisi, dan purging; tier hot/warm/cold, retensi dari regulasi dan audit, jadwal backup, aturan 3-2-1, uji restore, dan kriteria memicu pengarsipan.
part_of: [Arsitektur IT]
relates: [BCP dan DR (BIA RTO-RPO strategi latihan), Pemilihan jenis database berdasarkan pola akses, Tata kelola data berbasis DAMA-DMBOK, Metode high availability dan scaling, Kapasitas dan biaya operasi (capacity planning FinOps)]
depends_on: []
maps_to: []
---
## Inti
- **Arsip, backup, rotasi, partisi, dan purging adalah lima hal berbeda**; mencampurnya menimbulkan data hilang atau data tersimpan melebihi seharusnya.
- Retensi **diturunkan dari regulasi yang berlaku, kebutuhan audit, dan prinsip minimisasi data**; bukan dari "simpan selamanya".
- Tier **hot, warm, cold** menyeimbangkan latensi dan biaya; data berpindah tier menurut umur dan frekuensi akses.
- Backup mengikuti **aturan 3-2-1** dan **uji restore wajib berkala**; backup yang tak pernah diuji adalah asumsi.
- Arsip harus tetap **bisa dibaca** (format dan kunci enkripsi terjaga), **terenkripsi**, dan **terhapus saat retensi habis**.
- Picu pengarsipan dari angka: ukuran tabel, latensi query, biaya penyimpanan.

## Detail
### Perbedaan tegas
| Istilah | Tujuan | Data asli | Dipakai untuk |
|---|---|---|---|
| Arsip (archive) | Menyimpan data lama yang jarang diakses tetapi wajib disimpan | Dipindah dari sistem utama | Audit, bukti, permintaan hukum |
| Backup | Salinan untuk memulihkan data | Tetap ada | Pulih dari rusak, hapus keliru, bencana |
| Rotasi | Memutar berkas atau data berumur (log, backup lama) | Yang tertua diganti atau dihapus | Menjaga ruang dan keteraturan |
| Partisi | Memecah tabel besar (umumnya per waktu) | Tetap di sistem | Kinerja dan kemudahan pemeliharaan |
| Purging | Penghapusan permanen saat retensi habis | Dihapus | Minimisasi data, kepatuhan |

Arsip bukan backup: arsip tidak untuk memulihkan sistem, dan backup bukan tempat menyimpan data wajib simpan jangka panjang.

### Tier hot, warm, cold
| Tier | Umur contoh | Akses | Media |
|---|---|---|---|
| Hot | 0 sampai 3 bulan | Sering, latensi rendah | DB utama, SSD |
| Warm | 3 sampai 12 bulan | Kadang | Tabel arsip, replika baca, disk murah |
| Cold | Di atas 12 bulan sampai akhir retensi | Jarang, boleh lambat | Object storage berpendingin, tape; terenkripsi |

Angka umur adalah contoh; tetapkan per jenis data.

### Kebijakan retensi
1. Inventaris jenis data (transaksi, log audit, log akses, data pelanggan, dokumen).
2. Untuk tiap jenis, tentukan masa simpan minimum dari regulasi yang berlaku dan kebutuhan audit internal, dan masa maksimum dari minimisasi data.
3. Tetapkan pemilik data, tier tiap fase, dan aksi akhir (hapus atau anonimkan).
4. Dokumentasikan, tinjau berkala, dan sediakan mekanisme penahanan hukum (legal hold) yang menunda purging.

### Partisi dan rotasi
- **Partisi berdasarkan waktu** (harian, bulanan): kueri periode memangkas partisi, dan melepas partisi lama jauh lebih murah daripada menghapus baris demi baris.
- **Rotasi log**: berdasarkan ukuran atau waktu, kompres, kirim ke penyimpanan pusat, hapus sesuai retensi. Log audit mengikuti retensi audit, bukan retensi disk.

### Backup
| Jenis | Isi | Pro | Kontra |
|---|---|---|---|
| Penuh | Seluruh data | Restore sederhana | Besar dan lama |
| Diferensial | Perubahan sejak penuh terakhir | Restore butuh 2 set | Tumbuh sampai penuh berikutnya |
| Inkremental | Perubahan sejak backup terakhir | Kecil dan cepat | Restore butuh rantai lengkap |

Contoh jadwal: penuh mingguan, diferensial atau inkremental harian, log transaksi berkala sesuai RPO. **Aturan 3-2-1**: 3 salinan, 2 jenis media, 1 di lokasi lain (idealnya immutable atau terpisah kredensial). Backup dienkripsi dan kuncinya disimpan terpisah.

**Uji restore** terjadwal (contoh triwulanan, plus setelah perubahan besar): ukur waktu pulih terhadap RTO, verifikasi integritas, catat hasil.

### Kriteria memicu pengarsipan
| Pemicu | Contoh ambang (sesuaikan) |
|---|---|
| Ukuran tabel | Melewati ambang yang membuat backup atau maintenance melampaui jendela |
| Latensi query | p95 query operasional melewati target SLO akibat data lama |
| Biaya | Biaya penyimpanan hot tidak sebanding dengan frekuensi akses |
| Umur | Data melewati batas tier hot per kebijakan |

### Keamanan dan keterbacaan arsip
- Enkripsi saat disimpan; kunci dikelola dan dicadangkan agar arsip tidak menjadi tak terbaca.
- Format terbuka dan dokumentasi skema; uji baca arsip berkala (migrasi format bila perlu).
- Akses arsip dibatasi dan tercatat.
- Purging terverifikasi, termasuk salinan di backup yang mengikuti siklusnya; catat bukti penghapusan.

### Anti-pattern
- Menyimpan semua data selamanya di DB utama.
- Menganggap replikasi atau snapshot satu lokasi sebagai backup.
- Arsip terenkripsi tetapi kunci hilang.
- Purging tanpa pemeriksaan penahanan hukum, atau tanpa pernah menghapus sama sekali.

Perencanaan pemulihan: lihat BCP dan DR (BIA RTO-RPO strategi latihan).
