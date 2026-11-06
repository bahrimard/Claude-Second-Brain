---
node_id: met-operasi-bcp-dr
node_para: resource
title: BCP dan DR (BIA, RTO/RPO, strategi, latihan)
type: method
status: aktif
source: rekomendasi
updated: 2026-10-29
summary: Kelangsungan bisnis dan pemulihan bencana: BIA, penetapan RTO/RPO, strategi DR bertingkat, beda HA/DR/backup, aturan 3-2-1, uji restore, latihan berkala, komunikasi krisis, dan pihak ketiga.
part_of: [Operasi dan perbaikan berkelanjutan]
relates: [Metode high availability dan scaling, Metode arsip rotasi dan siklus hidup data, Manajemen risiko berbasis ISO 31000, Keluarga standar ISO dan PCI DSS terkait, SRE dan observabilitas (SLI SLO alert postmortem)]
---
#rto-rpo
## Inti
- **BCP menjaga bisnis tetap berjalan; DR memulihkan teknologi.** DR adalah bagian dari BCP, bukan penggantinya. Proses manual cadangan dan tempat kerja alternatif juga bagian BCP.
- **Mulai dari BIA, bukan dari teknologi.** RTO dan RPO ditetapkan per proses bisnis dari dampak, lalu baru dipilih strategi DR.
- **HA, DR, dan backup menjawab hal berbeda.** HA menahan kegagalan komponen, DR menahan hilangnya satu lokasi, backup menahan data rusak atau terhapus. Satu tidak menggantikan yang lain.
- Strategi DR makin cepat makin mahal; pilih yang paling murah yang masih memenuhi RTO dan RPO.
- **Backup yang belum pernah diuji restore dianggap tidak ada.**
- Latihan berkala dan rencana komunikasi krisis sama pentingnya dengan replikasi data.
- Pihak ketiga (cloud, switching, penyedia SMS, vendor inti) termasuk dalam cakupan: bukti rencana pemulihan mereka harus diminta.

## Detail
### BIA dan penetapan RTO/RPO
Langkah: (1) daftar proses bisnis dan sistem pendukung; (2) nilai dampak bila berhenti per jam: finansial, operasional, reputasi, kepatuhan; (3) tentukan **MTPD** (batas henti tertinggi yang masih dapat ditoleransi bisnis); (4) **RTO** (target waktu pulih) ditetapkan di bawah MTPD; (5) **RPO** (jumlah data yang boleh hilang, dalam waktu) dari toleransi kehilangan transaksi; (6) petakan ketergantungan agar RTO sistem hulu tidak lebih longgar dari sistem yang bergantung padanya.

| Tier (contoh) | Jenis layanan | RTO (contoh) | RPO (contoh) |
|---|---|---|---|
| 1 | Pemrosesan transaksi inti, switching | menit sampai 1 jam | mendekati nol |
| 2 | Layanan pelanggan, pelaporan harian | 4 sampai 8 jam | 15 menit sampai 1 jam |
| 3 | Back office, analitik | 24 jam atau lebih | 24 jam |

Angka tabel hanyalah contoh; angka nyata ditetapkan manajemen dan disesuaikan regulasi yang berlaku. RPO mendekati nol menuntut replikasi sinkron, yang menambah latensi dan biaya.

### Strategi DR bertingkat
| Strategi | Cara kerja | RTO kasar | Biaya relatif |
|---|---|---|---|
| Backup-restore | Salinan data ke lokasi lain, bangun ulang saat bencana | jam sampai hari | 1x (terendah) |
| Pilot light | Data direplikasi, komponen inti minimal menyala | puluhan menit sampai jam | sekitar 2x |
| Warm standby | Lingkungan skala kecil siap, dinaikkan saat bencana | menit sampai puluhan menit | sekitar 3x sampai 5x |
| Active-active | Dua lokasi melayani trafik bersamaan | mendekati nol | 6x atau lebih; kompleksitas data tertinggi |

Angka biaya adalah urutan besaran relatif (perlu verifikasi terhadap arsitektur nyata). Active-active hanya layak bila RTO nol dan arsitektur data mendukung konsistensi lintas lokasi. Anti-pattern: memilih active-active untuk sistem tier 3.

### HA lawan DR lawan backup
| Aspek | HA | DR | Backup |
|---|---|---|---|
| Melindungi dari | Gagal komponen atau node | Hilangnya lokasi atau region | Data korup, terhapus, ransomware |
| Mekanisme | Redundansi, failover otomatis | Lokasi kedua, prosedur pemulihan | Salinan titik waktu |
| Replikasi menyalin kesalahan | Ya | Ya | Tidak (titik waktu terpisah) |

Replikasi bukan backup: data yang terhapus ikut terhapus di replika. Detail HA: [[Metode high availability dan scaling]].

### Backup: 3-2-1 dan uji restore
- **3-2-1**: tiga salinan data, dua jenis media atau platform berbeda, satu salinan di luar lokasi. Tambahan yang disarankan: satu salinan immutable atau offline untuk ransomware.
- Enkripsi backup, kunci disimpan terpisah dan juga dicadangkan. Akses backup dibatasi.
- Retensi mengikuti kebutuhan bisnis dan regulasi yang berlaku; arsip jangka panjang: [[Metode arsip rotasi dan siklus hidup data]].
- **Uji restore**: otomatis tiap minggu atau bulan untuk sampel (contoh), restore penuh sistem tier 1 minimal sekali per kuartal (contoh). Ukur waktu restore nyata dan bandingkan dengan RTO.

### Latihan dan komunikasi
| Jenis latihan | Isi | Frekuensi (contoh) |
|---|---|---|
| Tabletop | Diskusi skenario, uji peran dan eskalasi | Tiap semester |
| Uji failover teknis | Pindah ke lokasi DR, ukur RTO dan RPO | Minimal tahunan |
| Uji restore | Pulihkan dari backup | Bulanan atau kuartalan |
| Latihan penuh | Pemadaman terencana dengan pengguna nyata | Tahunan untuk tier 1 |

Setiap latihan menghasilkan laporan dan aksi perbaikan (masuk [[Perbaikan berkelanjutan (PDCA PIR tech debt KPI)]]).

**Rencana komunikasi krisis**: daftar kontak internal dan eksternal (regulator, mitra, nasabah) yang selalu diperbarui dan tersedia offline; juru bicara tunggal; template pesan per tahap (pengakuan, pembaruan berkala, pemulihan); kanal cadangan bila sistem utama mati; ambang pelaporan ke regulator sesuai ketentuan yang berlaku.

**Peran dan eskalasi**: komandan insiden, pemimpin teknis, pemimpin komunikasi, pencatat; wakil untuk tiap peran; kriteria deklarasi bencana yang jelas (contoh: gangguan tier 1 melewati 50% RTO) dan siapa yang berwenang menyatakannya.

### Pihak ketiga
Inventaris vendor kritis, RTO kontraktual mereka, bukti uji DR mereka, rencana keluar (exit plan), dan alternatif. Risiko konsentrasi pada satu penyedia cloud atau satu region dicatat dalam register risiko ([[Manajemen risiko berbasis ISO 31000]]).

### Acuan
ISO 22301 (sistem manajemen kelangsungan bisnis) sebagai kerangka siklus: konteks, BIA dan risiko, strategi, rencana, latihan, tinjauan. Ringkasan konsep, bukan teks resmi; rujuk dokumen resmi untuk audit atau sertifikasi. Keluarga standar terkait: [[Keluarga standar ISO dan PCI DSS terkait]].

### Kapan jangan
Jangan menunggu bencana untuk menguji; jangan menetapkan RTO tanpa uji nyata; jangan menganggap multi-AZ sebagai DR bila risikonya level region.
