---
node_id: reg-bi-pbi-23-11-2021-standar-nasional-sp
node_para: resource
title: PBI 23/11/PBI/2021 tentang Standar Nasional Sistem Pembayaran
type: regulation
status: aktif
source: doc
updated: 2026-10-30
verified: 2026-10-30
summary: Dasar hukum standar nasional (SNAP, QRIS, chip): BI menetapkan dan mengelola, PJP dan PIP wajib patuh. Tetap berlaku sepanjang tidak bertentangan dengan PBI 10/2025 (Pasal 184); ruang standar diatur ulang di sana.
part_of: [Regulasi Bank Indonesia untuk PJP]
relates: [PADG 23-15-2021 standar nasional open API pembayaran (SNAP), Standar teknis dan keamanan SNAP versi 1.0.2, PBI 10 2025 pengaturan industri sistem pembayaran, PBI 23-6-2021 penyedia jasa pembayaran, QRIS dan BI-FAST sebagai infrastruktur BI (penunjuk)]
amends: []
supersedes: []
depends_on: []
---
## Inti
- **PBI 23/11/PBI/2021 tentang Standar Nasional Sistem Pembayaran**, ditetapkan 12 Agustus 2021, diundangkan 13 Agustus 2021; berlaku sejak diundangkan (Pasal 24).
- **Status aktif dengan syarat**: PBI 10/2025 Pasal 184 membiarkannya berlaku sepanjang tidak bertentangan. Tidak dicabut.
- **BI menyusun, menetapkan, dan mengelola** standar nasional, menetapkan kebijakan penerapannya, dan mengawasi (Pasal 4); kepemilikan standar pada BI (Pasal 5).
- **Cakupan** (Pasal 3): tata kelola, manajemen risiko, keamanan informasi, interoperabilitas; berupa spesifikasi teknis, operasional, dan pedoman.
- **Terikat**: PJP (bank maupun non-bank) dan PIP wajib memenuhi kebijakan penerapan standar nasional (Pasal 15).
- **Sanksi** (Pasal 19 ayat 2): teguran, penghentian sementara kegiatan termasuk kerja sama, pencabutan izin PJP atau penetapan PIP.

## Detail
### Kewajiban kunci untuk penyelenggara sistem
| Kewajiban | Pasal | Implikasi perancangan |
|---|---|---|
| Memenuhi kebijakan dan pengaturan penerapan standar nasional (pihak, tahapan dan jangka waktu, wilayah, batas transaksi, uji coba dan verifikasi, ruang lingkup pemrosesan, kewajiban lain) | 14, 15 | Jejak kepatuhan per standar (SNAP, QRIS, chip); tenggat mengikuti PADG pelaksana |
| Memperoleh persetujuan atau menyampaikan laporan bila BI mewajibkan | 17 | Siapkan proses pelaporan penerapan standar |
| Penyelenggara Penunjang dan mitra kerja ikut patuh | 15 ayat 2 | Klausul kontrak dan onboarding mitra |
| Standar non-nasional boleh dipakai selama tidak bertentangan | 20 | Standar internal tidak boleh menyimpang dari standar nasional |
| Standar nasional dapat diterapkan lintas batas menurut kebijakan BI | 16 | Perhatikan skema lintas negara bila ada |

### Riwayat dan hubungan
- Standar nasional yang sudah ada saat berlaku (standar teknologi chip kartu ATM/debit dan standar QR code pembayaran) ditetapkan sebagai Standar Nasional (Pasal 21); pengelolanya ditetapkan sebagai pihak yang ditugaskan (Pasal 22). Ketentuan BI lain tentang standar tetap berlaku sepanjang tidak bertentangan (Pasal 23).
- Pelaksana: PADG 23/15/PADG/2021 untuk SNAP ([[PADG 23-15-2021 standar nasional open API pembayaran (SNAP)]]; isi teknis di [[Standar teknis dan keamanan SNAP versi 1.0.2]]). Penugasan pengelolaan kepada SRO dilakukan dengan keputusan BI (Pasal 10), dasar pengalihan SNAP ke ASPI.
- Rezim baru: [[PBI 10 2025 pengaturan industri sistem pembayaran]] mengatur ulang standar (Pasal 123-132 menurut catatan itu). Induk PJP lama: [[PBI 23-6-2021 penyedia jasa pembayaran]].

### Implikasi arsitektur dan operasi
- Interoperabilitas dan keamanan SI sebagai ruang standar: kontrak API [[Sistem analis - kontrak API contract-first]], uji alur [[Skenario uji - normal anomaly dan abnormal flow]]. QR dan BI-FAST: [[QRIS dan BI-FAST sebagai infrastruktur BI (penunjuk)]].

### Yang belum terkonfirmasi
- Pasal mana di PBI 10/2025 yang menggantikan Pasal tertentu PBI ini, dan apakah ada pasal yang kini dianggap bertentangan: tidak dianalisis; perlu telaah hukum bila ada konflik.
- Peraturan pelaksana (PADG) selain SNAP yang masih berlaku tidak diperiksa.
- Putaran 2 (2026-10-30): membaca teks resmi (Lembaran Negara) dan memverifikasi status lewat Pasal 184 PBI 10/2025.

Sumber dibaca: Bank Indonesia/Lembaran Negara, PBI 23/11/PBI/2021 batang tubuh (teks resmi, tanpa penjelasan), diakses 2026-10-30; PBI 10/2025 Pasal 184 dan Pasal 123-132, diakses 2026-10-30.
