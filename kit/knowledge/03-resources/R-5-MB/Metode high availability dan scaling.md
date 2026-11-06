---
node_id: met-arsitektur-ha-scaling
node_para: resource
title: Metode high availability dan scaling
type: method
status: aktif
source: rekomendasi
updated: 2026-10-29
summary: Menurunkan kebutuhan HA dari target availability, RTO, RPO; tabel sembilan, SPOF, HA lawan DR lawan backup, vertical lawan horizontal scaling, dan keputusan per lingkungan.
part_of: [Arsitektur IT]
relates: [Quality Attribute Scenario dan utility tree, BCP dan DR (BIA RTO-RPO strategi latihan), Kapasitas dan biaya operasi (capacity planning FinOps), Pemilihan jenis database berdasarkan pola akses, Metode arsip rotasi dan siklus hidup data]
depends_on: []
maps_to: []
---
## Inti
- HA tidak dipilih karena "lebih aman"; ia **diturunkan dari target availability, RTO, dan RPO** yang disetujui bisnis. Tiap tambahan sembilan melipatgandakan biaya dan kompleksitas.
- Availability komponen serial **dikalikan** (turun); paralel redundan menaikkannya, asal failover benar-benar teruji.
- **HA, DR, dan backup berbeda**: HA menahan kegagalan komponen tanpa henti berarti; DR memulihkan situs atau layanan setelah bencana; backup menyelamatkan data dari kerusakan atau penghapusan. Satu tidak menggantikan yang lain.
- **Vertical scaling sering lebih tepat** untuk DB stateful dan beban kecil; horizontal untuk tier stateless.
- Prasyarat horizontal: stateless, session eksternal, operasi idempoten.
- Cari SPOF secara sistematis; HA di satu lapis sia-sia bila lapis lain tunggal.

## Detail
### Tabel sembilan (1 tahun = 525.600 menit)
| Availability | Henti per tahun | Henti per bulan (30 hari) |
|---|---|---|
| 99 persen | 5.256 menit (87,6 jam) | 432 menit |
| 99,5 persen | 2.628 menit (43,8 jam) | 216 menit |
| 99,9 persen | 525,6 menit (8,76 jam) | 43,2 menit |
| 99,95 persen | 262,8 menit | 21,6 menit |
| 99,99 persen | 52,56 menit | 4,32 menit |
| 99,999 persen | 5,26 menit | 0,43 menit |

Rumus: henti = (1 - A) x 525.600 menit. Serial: A total = A1 x A2 x ... (contoh tiga komponen 99,9 persen menjadi sekitar 99,7 persen). Paralel dua instance independen: 1 - (1 - A)^2 (contoh dua 99 persen menjadi 99,99 persen secara teori; praktiknya lebih rendah karena kegagalan bersama dan failover).

### Analisis SPOF
1. Gambar jalur permintaan dari pengguna sampai data.
2. Untuk tiap komponen tanyakan: bila mati, apa yang terjadi? Satu instance, satu AZ atau rak, satu sertifikat, satu DNS, satu penyedia, satu orang.
3. Tandai SPOF, putuskan: redundankan, terima risiko (tercatat), atau mitigasi proses.
4. Uji failover nyata berkala; failover yang tak pernah diuji dianggap tidak ada.

### Active-active lawan active-passive
| Aspek | Active-active | Active-passive |
|---|---|---|
| Kapasitas | Semua node melayani | Standby menganggur |
| Failover | Nyaris instan | Detik sampai menit |
| Kompleksitas | Tinggi (konsistensi data, split-brain) | Lebih rendah |
| Biaya | Lebih tinggi bila hanya HA | Lebih rendah |
| Cocok | Tier stateless, kebutuhan RTO sangat kecil | DB stateful, kebutuhan sedang |

### HA lawan DR lawan backup
| Aspek | HA | DR | Backup |
|---|---|---|---|
| Melindungi dari | Gagal komponen | Hilang situs atau bencana | Korupsi, hapus keliru, ransomware |
| Lokasi | Biasanya satu situs atau region | Situs lain | Terpisah, tak dapat diubah (immutable) bila bisa |
| Ukuran sasaran | Availability | RTO dan RPO | RPO dan retensi |
| Replikasi bukan backup | Kerusakan ikut tereplikasi | - | - |

Rincian DR ada di BCP dan DR (BIA RTO-RPO strategi latihan).

### Vertical lawan horizontal
| Kriteria | Vertical | Horizontal |
|---|---|---|
| DB stateful | **Sering lebih tepat** (sederhana, konsisten) | Perlu replika baca, sharding; rumit |
| Beban kecil atau sedang | Cukup dan murah | Berlebihan |
| Biaya lisensi per inti | Bisa mahal | Bisa lebih mahal lagi |
| Tier stateless | Terbatas ukuran mesin | **Cocok** |
| Ketahanan | Satu mesin | Tahan gagal satu node |
| Kompleksitas | Rendah | Tinggi |

Prasyarat horizontal: aplikasi stateless, session di store eksternal, tulis idempoten, konfigurasi dari luar, health check. Autoscaling dibatasi oleh warm-up, batas koneksi DB, kuota biaya, dan metrik pemicu yang salah; tetapkan batas atas dan bawah.

### Keputusan per lingkungan (contoh rekomendasi)
| Lingkungan | HA | Scaling | Catatan |
|---|---|---|---|
| Dev | Tidak | Manual | Murah |
| Staging | Minimal, tiruan topologi prod bila perlu uji failover | Manual | Uji failover di sini |
| Prod kecil | Redundan di tier aplikasi, DB primary-standby, backup teruji | Vertical dulu, horizontal tier stateless | Target contoh 99,9 persen |
| Prod kritis | Multi-AZ, active-active tier aplikasi, DB failover otomatis, DR situs lain | Autoscaling tier stateless + kapasitas cadangan | Target contoh 99,95 sampai 99,99 persen; latihan DR berkala |

### Anti-pattern
- Menjanjikan "empat sembilan" tanpa menghitung rantai serial.
- Replikasi dianggap backup.
- HA di aplikasi tetapi satu DB, satu load balancer, atau satu sertifikat kedaluwarsa.
- Autoscaling tanpa batas yang menghabiskan koneksi DB.
