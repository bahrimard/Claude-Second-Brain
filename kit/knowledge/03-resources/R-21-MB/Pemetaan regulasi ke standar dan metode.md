---
node_id: hub-pemetaan
node_para: resource
title: Hub pemetaan regulasi ke standar dan metode
type: method
status: aktif
source: rekomendasi
updated: 2026-10-30
summary: Pintu masuk pemetaan lintas folder: regulasi PDP, BI, OJK ke ISO 27001, ITIL, dan metode arsitektur. Bukan nasihat hukum; mutu pemetaan mengikuti tingkat verifikasi catatan regulasi.
hub: ya
relates: [Regulasi PDP ITE dan PSTE, Regulasi Bank Indonesia untuk PJP, Regulasi perbankan OJK, ISO 27001, IT Service Management, Arsitektur IT]
---
## Inti
- **Folder ini menjawab dua pertanyaan**: regulasi mana yang berlaku untuk sistem, dan implikasinya pada desain, kontrol, operasi. Mulai dari [[Pohon keputusan regulasi yang berlaku untuk sistem]].
- **Bukan nasihat hukum.** Isi regulasi dikutip dari catatan di vault; tidak ada fakta regulasi baru.
- **Mutu pemetaan = mutu catatan sumbernya.** Klaim dari `verified: belum` atau `source: asumsi` ditandai "(belum terverifikasi)"; dari ringkasan atau abstrak resmi ditandai "(R)".
- **Padanan ISO 27001, ITIL 4, dan arsitektur adalah analisis tematik, bukan klaim kepatuhan.** Sertifikasi atau praktik ITIL tidak otomatis memenuhi kewajiban.
- **Tumpang tindih atau konflik regulasi ditampilkan berdampingan**, tanpa menyatakan pemenang; tandanya "perlu keputusan compliance/legal".
- **Snapshot 2026-10-30.** Aturan BI dan OJK berubah cepat; cek ulang sebelum keputusan.

## Detail
### Anggota
| id | Menjawab | Dipakai saat |
|---|---|---|
| [[Pohon keputusan regulasi yang berlaku untuk sistem]] | Entitas x data x layanan menjadi daftar id regulasi dan pertanyaan untuk pemilik | Kickoff, awal proyek |
| [[Matriks kewajiban lintas regulasi BI OJK PDP]] | Matriks 12 topik x rezim BI, OJK, PDP/PSE; tumpang tindih dan konflik | Menulis persyaratan, menimbang konflik |
| [[Padanan tematik regulasi ke ISO 27001]] | Padanan tematik ke klausul dan kontrol Annex A | Menyusun SoA dan register kewajiban |
| [[Padanan tematik regulasi ke ITIL 4 dan operasi]] | Padanan ke praktik ITIL 4 dan catatan operasi | Merancang proses insiden, perubahan, kesinambungan |
| [[Implikasi regulasi pada keputusan arsitektur]] | Implikasi desain per kewajiban | Keputusan arsitektur dan ADR |
| [[Checklist kepatuhan perancangan sistem baru]] | Daftar periksa sebelum, selama, dan menjelang rilis | Gerbang perancangan |

### Urutan baca
1. Penentuan regulasi, lalu checklist. 2. Matriks lintas regulasi untuk butir yang menyentuh tenggat atau konflik. 3. Peta ke arsitektur, ISO, atau ITIL sesuai peran. 4. Catatan regulasi sumber untuk pasal dan status sebelum mengutip.

### Tingkat verifikasi catatan regulasi (acuan tanda di semua pemetaan)
| Tingkat | Tanda | Catatan sumber |
|---|---|---|
| `source: asumsi` atau `verified: belum` | "(belum terverifikasi)" | [[PP 33 2026 peraturan pelaksanaan UU PDP]] (teks primer tidak ditemukan), [[Perpres Lembaga PDP (pembentukan lembaga pengawas UU PDP)]], [[Ringkasan kewajiban PDP ITE dan PSTE untuk perancang sistem keuangan]], [[Panduan OJK untuk bank umum - resiliensi digital tata kelola AI media sosial]] (halaman dan siaran pers, daya ikat tidak dinyatakan), [[Matriks kewajiban lintas peraturan perbankan OJK untuk sistem bank dan mitra PJP]] (rangkuman buatan), serta hub regulasi |
| Dari ringkasan, halaman, atau abstrak resmi; pasal atau teks sebagian tidak terbaca | "(R)" | [[PADG 23-15-2021 standar nasional open API pembayaran (SNAP)]] (halaman BI), [[Standar teknis dan keamanan SNAP versi 1.0.2]] (Developer Site, PDF tidak dibuka), [[UU 4 Tahun 2023 pengembangan dan penguatan sektor keuangan (P2SK)]], [[UU 4 Tahun 2026 perubahan atas UU P2SK]]; sebagian butir [[QRIS - PADG 21-18-2019 standar nasional QR Code pembayaran]] (batas nominal, MDR) dan [[BI-FAST - PADG 17 2023 penyelenggaraan BI-Fast Payment]] (perubahan 2025-2026) |
| Teks resmi dibaca, sebagian atau penuh | tanpa tanda | Catatan regulasi lainnya, termasuk [[PBI 2 2024 dan PADG 24 2024 keamanan sistem informasi dan ketahanan siber]], [[PBI 10 2024 penerapan APU PPT dan PPPSPM]], [[PADK OJK 1 2026 penyelenggaraan TI oleh bank umum]], [[SEOJK 29-SEOJK.03-2022 ketahanan dan keamanan siber bank umum]], [[POJK 17 Tahun 2023 tentang Penerapan Tata Kelola bagi Bank Umum]] |

Riwayat: [[PBI 3 2023 pelindungan konsumen Bank Indonesia (dicabut PBI 6 2026)]] kini `superseded` (dicabut PBI 6/2026 Ps 126); acuan aktif [[PBI 6 2026 pelindungan konsumen Bank Indonesia]] dan [[PADG 32 2026 tata cara pelindungan konsumen Bank Indonesia]].

### Konflik dan tumpang tindih terbuka (rincian di matriks)
| Tema | Sisi yang berdampingan | Status |
|---|---|---|
| Tenggat insiden | BI 1 jam dan 3 hari kalender (KKS; PADG 32/2025 Ps 206), OJK 24 jam dan 5 hari kerja, UU PDP 3 x 24 jam, Permenkominfo 20/2016 14 hari, PP 71 "kesempatan pertama", BI-FAST 5 hari kerja (teks 2023) | perlu keputusan compliance/legal |
| Notifikasi data pribadi | [[UU 27 2022 pelindungan data pribadi]] Ps 46 (3 x 24 jam) lawan [[Permenkominfo 20 2016 pelindungan data pribadi dalam sistem elektronik]] Ps 28 (14 hari); UU PDP Ps 75 menjaga aturan lama hanya bila tidak bertentangan | perlu keputusan legal |
| Lokasi pusat data dan DRC | persetujuan BI, izin OJK, PP 71 Pasal 21 | perlu keputusan compliance/legal |
| Retensi vs penghapusan | 5 tahun (APU-PPT bank dan BI, UU 8/2010, Permenkominfo 20/2016) lawan penghapusan UU PDP | perlu keputusan compliance/legal |
| Pelindungan konsumen bank yang juga PSP | PBI 6/2026 Ps 8 (bank dan bukan bank) dan POJK 22/2023; PBI 10/2025 Ps 136 (8 prinsip) lawan PBI 6/2026 Ps 5 (7 prinsip) | perlu keputusan compliance/legal |
| Transfer data lintas negara | UU 27/2022 Ps 56, POJK 22/2023 Ps 21, PBI 10/2025 Ps 144, PBI 6/2026 Ps 76, Permenkominfo 20/2016 Ps 22 | perlu keputusan legal |

### Yang belum pasti
- PP 33/2026 (efektif 16 Januari 2027 menurut sumber sekunder) dan Perpres Lembaga PDP belum terbit atau belum terbaca: butir yang bergantung padanya bisa berubah (belum terverifikasi). Apakah PP 33/2026 mencabut Permenkominfo 20/2016 tidak diketahui.
- Penerapan KKS BI, PBI 6/2026, dan PBI 10/2025 bagi bank umum berdampingan dengan OJK; PBI 10/2024 tidak mengikat bank (Ps 4).
- PBI 6/2026 tanggal pengundangan kosong di salinan BI; PBI 23/6/2021 berlaku sepanjang tidak bertentangan dengan PBI 10/2025 (Ps 184).
- Teks perubahan BI-FAST, instrumen batas QRIS Rp10 juta, PDF standar teknis SNAP, dan dampak UU 4/2026 pada TI dan konsumen bank belum dibaca.
- Catatan Annex A sendiri `verified: belum`, jadi padanan ISO ikut tidak pasti.
- Belum ada mekanisme otomatis memperbarui pemetaan saat catatan regulasi berubah; usulan: setiap perubahan catatan regulasi memicu pemeriksaan enam catatan di atas.
