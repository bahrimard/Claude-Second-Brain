---
node_id: reg-bi-bi-fast
node_para: resource
title: BI-FAST: PADG 17/2023 tentang Penyelenggaraan Bank Indonesia-Fast Payment dan perubahannya
type: regulation
status: aktif
source: doc
updated: 2026-10-30
verified: 2026-10-30
summary: Dasar BI-FAST: PADG 17/2023 (28 Nov 2023), diubah PADG 1/2025, 14/2025, 3/2026. Peserta langsung atau tidak langsung via bank sponsor; kewajiban peserta, laporan, sanksi. Teks perubahan belum dibaca.
part_of: [Regulasi Bank Indonesia untuk PJP]
relates: [QRIS dan BI-FAST sebagai infrastruktur BI (penunjuk), PBI 10 2025 pengaturan industri sistem pembayaran, PBI 2 2024 dan PADG 24 2024 keamanan sistem informasi dan ketahanan siber, Metode high availability dan scaling, BCP dan DR (BIA RTO-RPO strategi latihan), Sistem analis - kontrak API contract-first]
amends: []
supersedes: []
depends_on: [PBI 10 2025 pengaturan industri sistem pembayaran]
---
## Inti
- **PADG 17/2023** (ditetapkan 28 November 2023) mencabut PADG 23/2021.
- **Perubahan** PADG 1/2025, 14/2025, dan 3/2026 (**teks tidak dibaca**). **Pasal di bawah teks 2023; bisa sudah berubah.**
- **Status di PBI 10/2025**: BI-FAST infrastruktur BI; peserta BI, PSP, atau pihak lain disetujui BI; akses kepesertaan mengikuti klasifikasi PSP (Pasal 49-50, 77).
- **Prinsip**: setelmen seketika, final, tidak dapat dibatalkan; operasional 24 jam, Senin sampai Minggu.
- **Peserta**: bank dan lembaga selain bank; bukan bank hanya sebagai peserta tidak langsung melalui **Bank Sponsor**.
- **Insiden** (Pasal 129): laporan paling lambat **5 hari kerja**; berbeda dari tenggat KKS, keduanya berlaku.
- **Sanksi**: teguran, penurunan status bila tidak ditindaklanjuti 30 hari kerja; denda keterlambatan laporan Rp500 ribu per hari kerja, maks Rp15 juta.

## Detail
### Kewajiban kunci untuk penyelenggara sistem (peserta atau PJP)
| Kewajiban | Pasal (teks 2023) | Implikasi perancangan |
|---|---|---|
| Syarat calon peserta: nasabah BI aktif; bukan bank: PJP berizin kategori satu (istilah lama, kini paket 1; penyesuaian tidak diverifikasi), punya SBP pengembangan BI-FAST, modal disetor min Rp100 miliar, infrastruktur sesuai spesifikasi, sistem informasi andal | 10 | Syarat kepesertaan bukan bank berat; cek versi terubah |
| Calon PL berupa bank: peserta BI-RTGS, PSP bank sistemik atau kritikal, modal inti lebih dari Rp6 triliun, likuiditas memadai | 11 | Hanya bank besar menjadi PL |
| Bank Sponsor: mampu mengelola likuiditas PTL, PL bank, manajemen risiko, TI yang memisahkan pencatatan dan dana PL dan PTL; BI memutus 7 hari kerja | 16 | Arsitektur pemisahan saldo PTL |
| Peserta wajib menjaga kelancaran dan keamanan, bertanggung jawab atas kebenaran data dan perintah, informasikan biaya ke nasabah secara transparan, patuhi SRO | 17 | Transparansi biaya di UI nasabah |
| Kecukupan likuiditas; kebijakan dan prosedur tertulis (6 bulan sejak efektif); audit sistem informasi dan uji keamanan; BCP; infrastruktur utama dan cadangan berfungsi selama jam operasional; ikut uji coba; informasikan anomali dan pemeliharaan; pakai BI-FAST Connector atau API sesuai spesifikasi | 18-19 | DR aktif dan observabilitas 24/7 ([[BCP dan DR (BIA RTO-RPO strategi latihan)]]) |
| Umumkan batas nominal maksimum ke nasabah (batas dan biaya transaksi ditetapkan keputusan Anggota Dewan Gubernur, bukan PADG) | 114-116 | Batas dan biaya sebagai konfigurasi |
| Laporan berkala: laporan hasil penilaian kepatuhan (LHPK) paling lambat 31 Maret tahun berikutnya | 128 | Kalender kepatuhan tahunan |
| Laporan insidental atas inisiatif peserta: **sesegera mungkin, paling lambat 5 hari kerja** sejak insiden | 129 ayat 2 | Jam ini berbeda dari tenggat KKS ([[PBI 2 2024 dan PADG 24 2024 keamanan sistem informasi dan ketahanan siber]]); keduanya berlaku |
| Fitur Proactive Risk Manager untuk deteksi anomali; penghentian operasional sebagian di peserta dalam keadaan tidak normal dengan pemberitahuan | 112, 126 | Runbook penghentian dan kontingensi |

### Riwayat dan hubungan
- PADG 23/25/PADG/2021 dicabut PADG 17/2023; PADG 17/2023 diubah tiga kali. Peserta juga terikat KKS dan rezim industri SP: [[PBI 10 2025 pengaturan industri sistem pembayaran]].
- Ringkasan lama: [[QRIS dan BI-FAST sebagai infrastruktur BI (penunjuk)]]; QRIS terpisah di [[QRIS - PADG 21-18-2019 standar nasional QR Code pembayaran]].

### Implikasi arsitektur dan operasi
- Setelmen real time dan final menuntut idempotensi, rekonsiliasi, dan penanganan reversal lewat mekanisme permasalahan transaksi (Bab XV): [[Sistem analis - kontrak API contract-first]]. Ketersediaan 24/7: [[Metode high availability dan scaling]].

### Yang belum terkonfirmasi
- Isi PADG 1/2025, 14/2025, dan 3/2026 (PDF PADG 3/2026 berbentuk pindaian tak terbaca; perubahan 2025 tidak dibuka). Syarat kepesertaan dan kewajiban di atas mungkin sudah berubah, termasuk istilah kategori izin satu menjadi paket aktivitas.
- Nilai batas nominal dan biaya BI-FAST sekarang (ada di keputusan ADG, tidak dicari).
- Putaran 2 (2026-10-30): dibaca teks PADG 17/2023 (PDF BI) dan PBI 10/2025 Pasal 49-50, 77, 180; daftar perubahan dari halaman BI dan hasil pencarian (sekunder).

Sumber dibaca: Bank Indonesia, PADG 17/2023 (teks PDF), PBI 10/2025 (teks PDF), halaman peraturan PADG 3/2026 dan hasil pencarian halaman PADG 1/2025 dan 14/2025, diakses 2026-10-30.
