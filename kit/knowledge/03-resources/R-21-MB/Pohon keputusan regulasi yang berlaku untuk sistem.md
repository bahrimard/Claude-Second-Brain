---
node_id: map-penentuan-regulasi-berlaku
node_para: resource
title: Pohon keputusan regulasi yang berlaku untuk sistem
type: method
status: aktif
source: rekomendasi
updated: 2026-10-30
summary: Pohon keputusan entitas, jenis data, dan jenis layanan menjadi daftar id regulasi yang dibaca, plus pertanyaan yang harus dijawab pemilik sebelum desain. Bukan nasihat hukum.
part_of: [Pemetaan regulasi ke standar dan metode]
relates: [Matriks kewajiban lintas regulasi BI OJK PDP, Checklist kepatuhan perancangan sistem baru, Alur perancangan arsitektur ujung ke ujung]
maps_to: [PBI 6 2026 pelindungan konsumen Bank Indonesia, PADG 32 2026 tata cara pelindungan konsumen Bank Indonesia, Standar teknis dan keamanan SNAP versi 1.0.2, QRIS - PADG 21-18-2019 standar nasional QR Code pembayaran, BI-FAST - PADG 17 2023 penyelenggaraan BI-Fast Payment, UU 3 2011 tentang transfer dana, PBI 23-11-2021 standar nasional sistem pembayaran, POJK 18-POJK.03-2016 manajemen risiko bank umum, Rahasia bank - UU Perbankan dan POJK 44 Tahun 2024, UU 8 Tahun 2010 pencegahan dan pemberantasan TPPU, SEOJK 24-SEOJK.03-2023 penilaian maturitas digital bank umum, Permenkominfo 20 2016 pelindungan data pribadi dalam sistem elektronik]
---
## Inti
- **Regulasi berlaku = tiga lapis**: entitas, data, dan layanan. Hasilnya **daftar id untuk dibaca**, bukan kesimpulan hukum.
- **Lapis dasar**: aturan PSE privat, [[UU 27 2022 pelindungan data pribadi]] bila ada data pribadi, dan [[Permenkominfo 20 2016 pelindungan data pribadi dalam sistem elektronik]]. [[PP 33 2026 peraturan pelaksanaan UU PDP]] efektif 16 Januari 2027 (sumber sekunder, **belum terverifikasi**).
- **Bank umum** terikat OJK; **PJP non-bank** terikat BI, OJK hanya lewat kontrak bank.
- **Bank umum juga PSP** ([[PBI 10 2025 pengaturan industri sistem pembayaran]] Ps 7); rezim penentu vs OJK: **keputusan compliance/legal**.
- **PJP e-money, e-wallet, kartu, remitansi** adalah Pihak Pelapor langsung (UU 8/2010 Ps 17).
- **"Kategori izin 1/2/3"** istilah lama; kini paket aktivitas 1, 2, 3.

## Detail
### Pohon keputusan
1. Entitas: bank umum, PJP berizin BI (paket berapa), atau vendor? Semuanya juga PSE.
2. Data: pribadi (spesifik atau umum), transaksi, simpanan nasabah, atau kombinasi?
3. Layanan: transfer, QRIS, Open API, layanan digital bank, kartu atau uang elektronik?
4. Gabungkan id dari tiga tabel, tandai yang "(belum terverifikasi)" atau "(R)", lalu ajukan pertanyaan pemilik.

Set yang dipakai di tabel: **SK** (bank inti) = [[POJK 11-POJK.03-2022 penyelenggaraan TI oleh bank umum]], [[PADK OJK 1 2026 penyelenggaraan TI oleh bank umum]], [[SEOJK 29-SEOJK.03-2022 ketahanan dan keamanan siber bank umum]], [[SEOJK 24-SEOJK.03-2023 penilaian maturitas digital bank umum]], [[POJK 17 Tahun 2023 tentang Penerapan Tata Kelola bagi Bank Umum]], [[POJK 18-POJK.03-2016 manajemen risiko bank umum]], [[POJK 22 Tahun 2023 pelindungan konsumen dan masyarakat di sektor jasa keuangan]], [[POJK 8 Tahun 2023 program APU PPT dan PPPSPM di sektor jasa keuangan]], [[UU 8 Tahun 2010 pencegahan dan pemberantasan TPPU]], [[Rahasia bank - UU Perbankan dan POJK 44 Tahun 2024]]. **SB** (BI inti) = [[PADG 32 2025 pengaturan industri sistem pembayaran]], [[Juknis BI 1 2026 implementasi ketentuan industri sistem pembayaran]], [[PBI 2 2024 dan PADG 24 2024 keamanan sistem informasi dan ketahanan siber]], [[PBI 6 2026 pelindungan konsumen Bank Indonesia]], [[PADG 32 2026 tata cara pelindungan konsumen Bank Indonesia]], [[UU 3 2011 tentang transfer dana]], [[PBI 23-11-2021 standar nasional sistem pembayaran]], ditambah PBI 10/2025; [[PBI 10 2024 penerapan APU PPT dan PPPSPM]] hanya untuk PJP non-bank. **SP** (PSE) = [[PP 71 2019 penyelenggaraan sistem dan transaksi elektronik]], [[Permenkominfo 5 2020 penyelenggara sistem elektronik lingkup privat]], [[UU ITE - UU 11 2008 diubah UU 19 2016 dan UU 1 2024]].

### Lapis 1: entitas
| Entitas | Baca | Catatan |
|---|---|---|
| Bank umum, layanan perbankan dan TI | SK + SP | Dasar UU: [[UU 4 Tahun 2023 pengembangan dan penguatan sektor keuangan (P2SK)]] (R); dampak [[UU 4 Tahun 2026 perubahan atas UU P2SK]] (R) ke TI belum terkonfirmasi. POJK 18/2016 tidak dicabut (POJK 17/2023 Ps 141), sebagian pasal dicabut; BCM ada di SEOJK 34/2016 Lampiran I |
| Bank umum + layanan digital | tambah [[POJK 21 Tahun 2023 tentang Layanan Digital oleh Bank Umum]] | Ps 11: titik temu dengan regulasi BI |
| Bank umum + penyelenggara sistem pembayaran | SK + SB (kecuali PBI 10/2024) + SP | APU-PPT bank: POJK 8/2023 dan UU 8/2010; KKS dan PBI 6/2026 dari BI berlaku menurut definisi catatan; rezim penentu: perlu keputusan compliance/legal |
| PJP paket 1 (1A/1B) | [[PJP Kategori 1 (kini Paket Aktivitas 1 1A dan 1B)]] + SB + PBI 10/2024 + SP | Penatausahaan Sumber Dana; 1A hanya PSP utama |
| PJP paket 2 | [[PJP Kategori 2 (kini Paket Aktivitas 2)]] + SB + PBI 10/2024 + SP | Beban teknis sama dengan paket 1 |
| PJP paket 3 | [[PJP Kategori 3 (kini Paket Aktivitas 3)]] + SB + PBI 10/2024 + SP | Lebih ringan; tidak untuk Bank Umum dan BPR |
| Dokumen lama bertulis kategori izin atau PSPS/PSPK/PSPU | [[PBI 23-6-2021 penyedia jasa pembayaran]], [[Perbandingan PJP Kategori 1 2 dan 3]] | Tidak dicabut; berlaku sepanjang tidak bertentangan dengan PBI 10/2025 (Ps 184), pasal mana yang bertentangan belum diuji |
| Vendor atau alih daya bagi bank | POJK 11/2022 Ps 29-32 (PADK Bab V), POJK 21/2023 Ps 14 dan 16, POJK 8/2023 Ps 22; rahasia bank bila akses data simpanan | Terkena lewat kontrak bank; sebagai prosesor: UU 27/2022 Ps 51-52 |
| Vendor (Penyelenggara Penunjang) bagi PSP | PBI 10/2025 Ps 58-59, 62; Juknis 6.8 dan Bab VII; PBI 6/2026 Ps 53, 76, 79 | PSP tetap bertanggung jawab penuh |

### Lapis 2: jenis data
| Data | Tambahan yang dibaca |
|---|---|
| Pribadi umum | UU 27/2022 Ps 20-24, 5-15; bank: POJK 22/2023 Ps 19-23, POJK 11/2022 Ps 43-45; BI: PBI 6/2026 Ps 70-76, PBI 10/2025 Ps 144; Permenkominfo 20/2016 Ps 15 (enkripsi, retensi) |
| Pribadi spesifik (data keuangan pribadi, UU 27/2022 Ps 4 ayat 2) | DPIA Ps 34, DPO Ps 53-54 (putusan MK 151/PUU-XXII/2024: satu kriteria cukup); metode [[Privacy by design RoPA dan DPIA]] |
| Simpanan nasabah bank | [[Rahasia bank - UU Perbankan dan POJK 44 Tahun 2024]]: 13 pengecualian, izin OJK untuk perkara pidana; debitur bukan rahasia bank |
| Transaksi | PBI 10/2025 Ps 122 dan 140-143; POJK 11/2022 Ps 39; PP 71/2019 Ps 99 (data strategis sektor keuangan); UU 3/2011 Ps 78 (beban pembuktian) |
| Dokumen nasabah APU-PPT | POJK 8/2023 Ps 63, UU 8/2010 Ps 21 ayat 2, PBI 10/2024 Ps 48 (semua 5 tahun) |

### Lapis 3: jenis layanan
| Layanan | Tambahan yang dibaca |
|---|---|
| Transfer dana | Paket aktivitas (tabel entitas); UU 3/2011 (aksep, tanggung jawab); BI-FAST: [[BI-FAST - PADG 17 2023 penyelenggaraan BI-Fast Payment]] (PADG 17/2023; perubahan 2025-2026 tidak dibaca) dan PBI 10/2025 Ps 49-50 |
| QRIS | [[QRIS - PADG 21-18-2019 standar nasional QR Code pembayaran]]: wajib untuk setiap transaksi QR, persetujuan BI untuk PJP front end dan switching; batas Rp10 juta menurut halaman BI (R); [[QRIS dan BI-FAST sebagai infrastruktur BI (penunjuk)]] hanya penunjuk |
| Open API | [[PADG 23-15-2021 standar nasional open API pembayaran (SNAP)]] (R) dan [[Standar teknis dan keamanan SNAP versi 1.0.2]] (R; TLS 1.3 saja sejak 1 Juli 2026); dasar [[PBI 23-11-2021 standar nasional sistem pembayaran]] |
| Layanan digital bank, eKYC | POJK 21/2023 Ps 5, 7, 9; POJK 8/2023 Ps 21-22 |
| Uang elektronik, kartu, LKD | PADG 32/2025 Ps 172-177, hanya bagi penerbit; bab APMK dan LKD Juknis hanya dipindai |
| Pelindungan konsumen | Bank dan PJP: PBI 6/2026 + PADG 32/2026; bank tambah POJK 22/2023 dan POJK 21/2023 Ps 26 |

### Pertanyaan untuk pemilik sebelum desain
1. Badan hukum dan izin: bank umum, PJP (paket berapa, sudah dikonversi BI?), atau vendor? Siapa bank mitranya?
2. Apakah sistem menatausahakan Sumber Dana (saldo, uang elektronik, kartu) atau menjalankan e-money, e-wallet, remitansi (Pihak Pelapor langsung)? Fitur ini dapat menaikkan paket dan memicu persetujuan pengembangan.
3. Data pribadi apa yang diproses, apakah spesifik, skala besar, atau melibatkan anak? Apakah menyentuh data simpanan nasabah bank?
4. Di mana hosting, DRC, dan vendor, dan adakah komponen di luar Indonesia?
5. Layanan mana: BI-FAST, QRIS, Open API, layanan digital bank?
6. Siapa penerima notifikasi insiden (BI, OJK, subjek data, lembaga PDP, penegak hukum, konsumen)?
7. Vendor mana yang kritikal dan akan diaudit atau didaftarkan?
8. Siapa pemutus konflik aturan (compliance/legal) dan kapan keputusannya dibutuhkan?

### Yang belum pasti
- Rezim penentu bagi bank-PSP (KKS, PBI 6/2026, PBI 10/2025 berdampingan dengan OJK): perlu keputusan compliance/legal.
- Pasal PBI 23/6/2021 yang masih berlaku di bawah PBI 10/2025 Ps 184 belum diuji; PBI 6/2026 tanggal pengundangan kosong di salinan BI.
- Konversi izin lama ke paket baru menunggu surat BI (paling lambat 31 Maret 2027 menurut catatan perbandingan).
- PP 33/2026 dan Perpres Lembaga PDP (belum terverifikasi); apakah PP 33/2026 mencabut Permenkominfo 20/2016 tidak diketahui.
- Panduan OJK ([[Panduan OJK untuk bank umum - resiliensi digital tata kelola AI media sosial]]) belum terverifikasi dan daya ikatnya tidak dinyatakan; jangan dijadikan kewajiban tanpa konfirmasi legal.
- Peta ini tidak mencakup regulasi yang hanya disebut tanpa catatan sendiri (mis. SEOJK 14/SEOJK.03/2025, SEOJK 18/SEOJK.08/2024, PADK OJK 10/2026, PADG 30/2026).
- Putaran 2 (2026-10-30): disegarkan terhadap catatan regulasi yang dikoreksi.
