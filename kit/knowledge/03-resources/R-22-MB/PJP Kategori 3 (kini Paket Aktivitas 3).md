---
node_id: reg-bi-pjp-kategori-3
node_para: resource
title: PJP Kategori 3 (kini Paket Aktivitas 3)
type: regulation
status: aktif
source: doc
updated: 2026-10-30
verified: 2026-10-30
summary: PJP transfer dana nondigital (padanan remitansi). Kategori izin 3 diganti paket aktivitas 3 sejak 31 Maret 2026; tidak untuk Bank Umum dan BPR. Modal awal Rp500 juta atau Rp1 miliar, kewajiban risiko paling ringan.
part_of: [Regulasi Bank Indonesia untuk PJP]
relates: [Perbandingan PJP Kategori 1 2 dan 3, PJP Kategori 2 (kini Paket Aktivitas 2), PBI 23-6-2021 penyedia jasa pembayaran, BCP dan DR (BIA RTO-RPO strategi latihan), Manajemen risiko berbasis ISO 31000]
amends: []
supersedes: []
depends_on: [PBI 10 2025 pengaturan industri sistem pembayaran, PADG 32 2025 pengaturan industri sistem pembayaran]
---
## Inti
- **Istilah berlaku: paket aktivitas 3** (PBI 10/2025 Pasal 34 ayat 5; PADG 32/2025 Pasal 84 ayat 5): penerusan perintah transfer dana **nondigital**. Istilah lama **kategori izin tiga** (PBI 23/6/PBI/2021 Pasal 12 huruf c) digantikan.
- **Padanan remitansi** (teks lama Pasal 6): sumber dana di luar akun yang ditatausahakan. Tabel konversi resmi tidak ditemukan.
- **Badan hukum**: PT atau badan usaha berbadan hukum Indonesia lain (Pasal 38 ayat 4). **Izin dikecualikan bagi Bank Umum dan BPR** (Pasal 38 ayat 5).
- **Modal disetor minimum Rp500 juta**, atau **Rp1 miliar** bila menyediakan sistem untuk paket 3 lain (PADG 32/2025 Pasal 102).
- **Ongoing capital**: beban 0,1% nominal transaksi masuk dan keluar (PADG 32/2025 Pasal 166).
- **Kewajiban risiko paling ringan** (Pasal 169 ayat 2), tetapi tetap ada: SOP, ketersediaan, SDM, fraud, monitoring, rekonsiliasi dan setelmen, BCM.

## Detail
### Kewajiban kunci untuk penyelenggara sistem
| Kewajiban | Rujukan | Implikasi perancangan |
|---|---|---|
| Bila layanan didukung sistem informasi: DC dan DRC terpisah, uji DR (tanpa frekuensi tertulis di ayat ini), audit TI independen internal termasuk asesmen keamanan, pengamanan data | PADG 32 Pasal 169 (2) huruf h | Skala DR lebih ringan, tetap harus ada |
| Minimum Tier II bila infrastruktur kompleksitas menengah atau tinggi (untuk pengembangan produk) | Juknis 2.11.3 | Sistem sederhana dapat lebih longgar |
| Mekanisme rekonsiliasi dan penyelesaian akhir (setelmen) | PADG 32 Pasal 169 (2) huruf f | Modul rekonsiliasi harian yang bisa diaudit |
| Penerusan perintah transfer dana mengikuti UU transfer dana | PBI 10/2025 Pasal 10 ayat 6 | Lihat dasar hukum di hub |
| Perizinan diproses Kantor Perwakilan BI sesuai domisili | Juknis 5.1 | Koordinasi dengan KPw lokal |
| Persetujuan BI atas tiap pengembangan selama 3 tahun pertama | PADG 32 Pasal 119 | Gerbang rilis |

### Riwayat dan hubungan
- Padanan lama: kategori izin tiga; dulu bebannya 0,1% transaksi masuk dan keluar juga (PBI 23/6 Pasal 68 huruf b).
- Perbandingan: [[Perbandingan PJP Kategori 1 2 dan 3]]; paket tetangga [[PJP Kategori 2 (kini Paket Aktivitas 2)]] (jalur transfer dana digital).

### Implikasi arsitektur dan operasi
- DR proporsional: [[BCP dan DR (BIA RTO-RPO strategi latihan)]]; penilaian risiko: [[Manajemen risiko berbasis ISO 31000]].
- Remitansi lintas negara: aspek APU-PPT (transfer dana, daftar terduga teroris) di [[PBI 10 2024 penerapan APU PPT dan PPPSPM]].

### Yang belum terkonfirmasi
- Apakah "nondigital" mencakup seluruh model remitansi eksisting (termasuk kanal digital milik agen) belum terbaca eksplisit; konfirmasi ke BI.
- Frekuensi uji DR paket 3 (Pasal 169 ayat 2) tidak dinyatakan di ayat yang dibaca.
- Aktivitas "lainnya yang ditetapkan BI" pada kategori 3 lama: padanannya di rezim baru tidak ditemukan.

Sumber dibaca: Bank Indonesia, PBI 10/2025 Pasal 34, 38, PADG 32/2025 Pasal 84, 102, 166, 169, Petunjuk Teknis 1/2026, PBI 23/6/PBI/2021 Pasal 6, 12, 68, diakses 2026-10-30.
