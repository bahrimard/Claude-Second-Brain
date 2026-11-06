---
node_id: map-regulasi-ke-iso27001
node_para: resource
title: Padanan tematik regulasi ke ISO 27001
type: method
status: aktif
source: rekomendasi
updated: 2026-10-30
summary: Padanan tematik kewajiban regulasi PDP, BI, OJK ke klausul dan kontrol Annex A yang bernomor di catatan ISO. Padanan tematik, bukan klaim kepatuhan; nomor kontrol hanya yang tertulis di catatan.
part_of: [Pemetaan regulasi ke standar dan metode]
relates: [ISO 27001, ISO 27001 2022 ringkasan ISMS, Manajemen risiko berbasis ISO 31000, Matriks kewajiban lintas regulasi BI OJK PDP]
maps_to: [ISO 27001 2022 Annex A kontrol, ISO 27001 klausul 4 sampai 10, PBI 2 2024 dan PADG 24 2024 keamanan sistem informasi dan ketahanan siber, POJK 11-POJK.03-2022 penyelenggaraan TI oleh bank umum, UU 27 2022 pelindungan data pribadi, PADG 32 2025 pengaturan industri sistem pembayaran, PADK OJK 1 2026 penyelenggaraan TI oleh bank umum, SEOJK 29-SEOJK.03-2022 ketahanan dan keamanan siber bank umum, SEOJK 24-SEOJK.03-2023 penilaian maturitas digital bank umum, POJK 18-POJK.03-2016 manajemen risiko bank umum, Rahasia bank - UU Perbankan dan POJK 44 Tahun 2024, Standar teknis dan keamanan SNAP versi 1.0.2, Permenkominfo 20 2016 pelindungan data pribadi dalam sistem elektronik]
---
## Inti
- **Padanan tematik, bukan klaim kepatuhan.** Memenuhi kontrol ISO 27001 atau punya sertifikat ISMS tidak membuktikan kepatuhan pada regulator, dan sebaliknya.
- **ISO tidak menetapkan tenggat atau lokasi.** Angka 1 jam, 24 jam, 3 x 24 jam, 14 hari, pusat data di Indonesia, dan uji tahunan datang dari regulasi; tulis ke prosedur sendiri.
- **Hanya nomor kontrol di [[ISO 27001 2022 Annex A kontrol]] yang dipakai.** Catatan itu `verified: belum`, jadi peta ini mewarisi ketidakpastian penomoran.
- **Titik masuk paling berguna**: kontrol 5.31 (register kewajiban), klausul 4 (pihak berkepentingan), dan 6.1.2-6.1.3 (risiko dan SoA).
- **Tema paling padat padanan**: insiden (5.24-5.28) dan privasi (5.34, 8.10-8.12).
- Kewajiban tanpa padanan ISO (perizinan, modal, TIKMI, SBP/RBSP, APU-PPT, pelindungan konsumen, rahasia bank, pendaftaran PSE) dikelola di luar ISMS.

## Detail
Tanda: "(R)" dari ringkasan, halaman, atau abstrak resmi; "(belum terverifikasi)" dari catatan `source: asumsi` atau `verified: belum`; tanpa tanda = teks resmi dibaca.

### Kontrol Annex A (nomor sesuai catatan)
| Tema regulasi | Padanan tematik | Regulasi | Catatan |
|---|---|---|---|
| Insiden dan pelaporan | 5.24-5.28, 5.7; tema orang: pelaporan peristiwa | [[PBI 2 2024 dan PADG 24 2024 keamanan sistem informasi dan ketahanan siber]] (1 jam, 3 hari kalender), [[PADG 32 2025 pengaturan industri sistem pembayaran]] Ps 206 ayat 4-5, [[POJK 11-POJK.03-2022 penyelenggaraan TI oleh bank umum]] Ps 60, [[SEOJK 29-SEOJK.03-2022 ketahanan dan keamanan siber bank umum]], [[UU 27 2022 pelindungan data pribadi]] Ps 46, [[PP 71 2019 penyelenggaraan sistem dan transaksi elektronik]] Ps 24, [[Permenkominfo 20 2016 pelindungan data pribadi dalam sistem elektronik]] Ps 28 | Prosedur perlu jam tenggat per rezim, termasuk benturan 3 x 24 jam lawan 14 hari (perlu keputusan legal); 5.28 (bukti) mendukung isi laporan BI (analisis dampak, forensik) |
| Kesinambungan, DR, lokasi | 5.30, 8.13; tema fisik (7.4 pemantauan fisik) | PADG 32/2025 Ps 169, [[PBI 10 2025 pengaturan industri sistem pembayaran]] Ps 122, POJK 11/2022 Ps 18 dan 35-41 (PADK Bab IV.B.3: uji DR min 1 kali setahun), [[POJK 18-POJK.03-2016 manajemen risiko bank umum]] (BCM: BIA, strategi pemulihan, uji berkala; SEOJK 34/2016 Lampiran I), PP 71/2019 Ps 99, [[Standar teknis dan keamanan SNAP versi 1.0.2]] (R: hot DRC, RTO dan RPO di bawah 1 jam) | 5.30 meminta RTO/RPO dan uji; regulasi menambah lokasi dan frekuensi. Tidak ada aturan BCM OJK tersendiri |
| Keamanan teknis dan siber | 8.15, 8.16, 8.24, 8.12, 5.15 | KKS, POJK 11/2022 Ps 16-17 dan 21-26, SEOJK 29/2022, [[SEOJK 24-SEOJK.03-2023 penilaian maturitas digital bank umum]], [[POJK 22 Tahun 2023 pelindungan konsumen dan masyarakat di sektor jasa keuangan]] Ps 24, UU 27/2022 Ps 35-39, PP 71/2019 Ps 22-24, SNAP (R: TLS 1.3 saja sejak 1 Juli 2026, AES-256, signature RSA atau HMAC) | Log 8.15 menopang audit trail; angka retensi log hanya dari SNAP (R, 10 tahun) |
| Pengembangan aman dan uji | 8.25, 8.28, 8.29, 8.32 | PADG 32/2025 Ps 169 (audit TI, pentest eksternal terdaftar), [[POJK 21 Tahun 2023 tentang Layanan Digital oleh Bank Umum]] Ps 13 (pemeriksaan independen), POJK 11/2022 Ps 25 ayat 1 (uji skenario min 1 kali setahun), audit TI tahunan (PADK Bab IX) | Syarat penguji "terdaftar" tidak berasal dari ISO |
| Alih daya dan cloud | 5.23; tema organisasional hubungan pemasok (nomor tidak tertulis di catatan, perlu verifikasi) | PBI 10/2025 Ps 58-59 dan 62, POJK 11/2022 Ps 29-32 (PADK Bab V), UU 27/2022 Ps 51-52, [[Permenkominfo 5 2020 penyelenggara sistem elektronik lingkup privat]] Ps 42 dan 46, [[Rahasia bank - UU Perbankan dan POJK 44 Tahun 2024]] | Akses regulator, exit plan, dan persetujuan subkontrak melampaui baseline; vendor TI berpotensi pemberi jasa rahasia bank (kesimpulan dari definisi) |
| Privasi dan PDP | 5.34, 8.10, 8.11, 8.12 | UU 27/2022 Ps 20-24, 34, 42-46; [[PP 33 2026 peraturan pelaksanaan UU PDP]] (belum terverifikasi); POJK 22/2023 Ps 19-23; Permenkominfo 20/2016 Ps 15 (enkripsi); [[PBI 6 2026 pelindungan konsumen Bank Indonesia]] Ps 70-76 | 5.34 setara inventaris dan DPIA; 8.11 untuk data non-produksi; 8.24 untuk enkripsi |
| Retensi, backup, bukti | 8.10, 8.13, 8.15 | [[POJK 8 Tahun 2023 program APU PPT dan PPPSPM di sektor jasa keuangan]] Ps 63, [[UU 8 Tahun 2010 pencegahan dan pemberantasan TPPU]] Ps 21 ayat 2, [[PBI 10 2024 penerapan APU PPT dan PPPSPM]] Ps 48 (semua 5 tahun), UU 27/2022 Ps 42-45, PP 71/2019 Ps 4 dan 25, Permenkominfo 20/2016 Ps 15 dan 25 | ISO tidak menyelesaikan benturan retensi lawan hapus: perlu keputusan compliance/legal |
| Register kewajiban | 5.31 | Seluruh regulasi di folder regulasi | Satu pemilik per kewajiban; isi dari [[Matriks kewajiban lintas regulasi BI OJK PDP]] |

### Klausul ([[ISO 27001 klausul 4 sampai 10]])
| Klausul | Padanan tematik |
|---|---|
| 4 Konteks | BI, OJK, dan Komdigi sebagai pihak berkepentingan; persyaratannya diambil dari peta ini |
| 6.1.2 dan 6.1.3 | Risiko regulasi (telat lapor, izin lokasi, PP 33/2026 efektif 16 Januari 2027, belum terverifikasi) masuk register; SoA mencatat kontrol yang dipilih karena regulasi |
| 8 Operasi | Asesmen ulang saat regulasi atau paket aktivitas berubah |
| 9.1 sampai 9.3 | Metrik waktu deteksi terhadap tenggat; audit internal dan tinjauan manajemen memakai kalender regulasi (TIKMI, KKS, maturitas siber dan digital, LKTPTI) |
| 10 Perbaikan | Temuan pengawas BI atau OJK diperlakukan sebagai nonconformity dengan akar masalah |

### Anti-pattern
- Menulis "sudah ISO 27001" sebagai jawaban atas pertanyaan regulator.
- Menandai kontrol "tidak berlaku" di SoA padahal regulasi mewajibkannya.
- Menyalin tenggat satu rezim ke prosedur dan menganggap rezim lain tercakup.

### Yang belum pasti
- Nomor kontrol pemasok dan beberapa kontrol lain tidak tertulis di catatan Annex A; verifikasi ke teks resmi sebelum audit.
- Catatan regulasi yang dibaca tidak menyebut kewajiban sertifikasi ISO 27001; hanya aturan lama menyebut "sertifikasi internasional" (PBI 23/6/2021 Ps 71, [[PBI 23-6-2021 penyedia jasa pembayaran]], berlaku hanya sepanjang tidak bertentangan dengan PBI 10/2025).
- Angka dari SNAP (retensi 10 tahun, TLS) dari Developer Site (R); cocokkan ke PDF. Panduan OJK tentang resiliensi digital dan AI ([[Panduan OJK untuk bank umum - resiliensi digital tata kelola AI media sosial]], belum terverifikasi) tidak dipetakan sebagai kewajiban.
- Padanan ini analisis tematik buatan dan belum ditinjau auditor atau penasihat hukum.
- Putaran 2 (2026-10-30): disegarkan terhadap koreksi catatan regulasi.
