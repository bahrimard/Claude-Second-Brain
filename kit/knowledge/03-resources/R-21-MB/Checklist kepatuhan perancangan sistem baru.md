---
node_id: map-checklist-kepatuhan-perancangan
node_para: resource
title: Checklist kepatuhan perancangan sistem baru
type: method
status: aktif
source: rekomendasi
updated: 2026-10-30
summary: Daftar periksa pertanyaan wajib sebelum, selama, dan menjelang rilis perancangan sistem baru; tiap butir menunjuk id regulasi dan id metode, dengan tanda butir yang bergantung pada regulasi belum terverifikasi.
part_of: [Pemetaan regulasi ke standar dan metode]
relates: [Pohon keputusan regulasi yang berlaku untuk sistem, Matriks kewajiban lintas regulasi BI OJK PDP, Implikasi regulasi pada keputusan arsitektur, Alur perancangan arsitektur ujung ke ujung]
maps_to: [PBI 6 2026 pelindungan konsumen Bank Indonesia, PADG 32 2026 tata cara pelindungan konsumen Bank Indonesia, Standar teknis dan keamanan SNAP versi 1.0.2, QRIS - PADG 21-18-2019 standar nasional QR Code pembayaran, BI-FAST - PADG 17 2023 penyelenggaraan BI-Fast Payment, UU 3 2011 tentang transfer dana, Rahasia bank - UU Perbankan dan POJK 44 Tahun 2024, UU 8 Tahun 2010 pencegahan dan pemberantasan TPPU, SEOJK 24-SEOJK.03-2023 penilaian maturitas digital bank umum, POJK 18-POJK.03-2016 manajemen risiko bank umum, Permenkominfo 20 2016 pelindungan data pribadi dalam sistem elektronik]
---
## Inti
- **Checklist pertanyaan, bukan opini hukum.** Jawaban ya atau tidak harus dibuktikan dokumen; butir yang belum terjawab jadi risiko di register.
- **Tiga fase**: sebelum desain (kickoff), selama desain (keputusan arsitektur), menjelang rilis (gerbang). Fase 1 sebelum tiga persetujuan pemilik ([[Alur perancangan arsitektur ujung ke ujung]]).
- **Kolom "Keandalan"**: "teks" (teks resmi), "R" (ringkasan atau abstrak resmi), "BT" (belum terverifikasi: `source: asumsi` atau `verified: belum`).
- **Butir BT jangan dikunci**: PP 33/2026, Lembaga PDP, panduan OJK dicek ke teks resmi; butir R (SNAP, batas QRIS, BI-FAST) dicocokkan ke dokumen resmi.
- **Butir "perlu keputusan compliance/legal"** bukan keputusan tim teknis: catat sebagai keputusan terbuka (pemilik dan tanggal).
- Regulasi per kombinasi entitas, data, layanan: [[Pohon keputusan regulasi yang berlaku untuk sistem]].

## Detail
### Fase 1: sebelum desain
| # | Pertanyaan | Regulasi | Metode | Keandalan |
|---|---|---|---|---|
| 1 | Bank umum, PJP (paket berapa), atau vendor? Sudah dikonversi BI? | [[Perbandingan PJP Kategori 1 2 dan 3]], [[PBI 10 2025 pengaturan industri sistem pembayaran]] Ps 34-38, 176; [[PBI 23-6-2021 penyedia jasa pembayaran]] hanya sepanjang tidak bertentangan (Ps 184) | [[Alur perancangan arsitektur ujung ke ujung]] | teks |
| 2 | Apakah fitur menatausahakan Sumber Dana atau menaikkan paket? | PBI 10/2025 Ps 53-57; [[PADG 32 2025 pengaturan industri sistem pembayaran]] Ps 84-86 | [[Quality Attribute Scenario dan utility tree]] | teks |
| 3 | Di mana pusat data, DRC, pemrosesan transaksi, dan vendor? | PBI 10/2025 Ps 122; [[POJK 11-POJK.03-2022 penyelenggaraan TI oleh bank umum]] Ps 35-41; [[PP 71 2019 penyelenggaraan sistem dan transaksi elektronik]] Ps 21 | [[Metode high availability dan scaling]] | teks; rezim penentu: keputusan compliance/legal |
| 4 | Data pribadi apa, spesifik atau umum, skala besar? Menyentuh data simpanan nasabah bank? | [[UU 27 2022 pelindungan data pribadi]] Ps 4 ayat 2, 34, 53-54 (MK 151/PUU-XXII/2024); [[Rahasia bank - UU Perbankan dan POJK 44 Tahun 2024]] | [[Tata kelola data berbasis DAMA-DMBOK]], [[Privacy by design RoPA dan DPIA]] | teks |
| 5 | Vendor, cloud, atau penunjang kritikal mana? | PBI 10/2025 Ps 58-59; POJK 11/2022 Ps 29-32 | [[Manajemen risiko berbasis ISO 31000]], [[BCP dan DR (BIA RTO-RPO strategi latihan)]] | teks |
| 6 | Siapa penerima dan berapa jam tenggat tiap insiden (BI, OJK, subjek data, lembaga, konsumen)? | [[PBI 2 2024 dan PADG 24 2024 keamanan sistem informasi dan ketahanan siber]]; PADG 32/2025 Ps 206 ayat 4-5; POJK 11/2022 Ps 60; UU 27/2022 Ps 46; [[Permenkominfo 20 2016 pelindungan data pribadi dalam sistem elektronik]] Ps 28; [[Perpres Lembaga PDP (pembentukan lembaga pengawas UU PDP)]] | [[SRE dan observabilitas (SLI SLO alert postmortem)]] | teks; alamat lembaga BT; konflik 3 x 24 jam lawan 14 hari dan BI lawan OJK: keputusan compliance/legal |
| 7 | Apakah RTO/RPO, HA/DR, dan BCM memenuhi kewajiban paket atau bank? | PADG 32/2025 Ps 169; POJK 11/2022 Ps 18; [[PADK OJK 1 2026 penyelenggaraan TI oleh bank umum]]; [[POJK 18-POJK.03-2016 manajemen risiko bank umum]] | [[BCP dan DR (BIA RTO-RPO strategi latihan)]], [[Metode high availability dan scaling]] | teks |

### Fase 2: selama desain
| # | Pertanyaan | Regulasi | Metode | Keandalan |
|---|---|---|---|---|
| 8 | Hak subjek, consent per tujuan, SLA internal di bawah 3 x 24 jam dirancang di API? | UU 27/2022 Ps 5-15, 20-24; [[PP 33 2026 peraturan pelaksanaan UU PDP]]; PBI 6/2026 Ps 70-75 | [[Sistem analis - kontrak API contract-first]], [[Privacy by design RoPA dan DPIA]] | teks (UU, PBI); PP BT |
| 9 | DPIA diperlukan sebelum fitur berisiko tinggi? | UU 27/2022 Ps 34; PP 33/2026 | [[Privacy by design RoPA dan DPIA]] | teks (UU); PP BT |
| 10 | Peta transfer data lintas negara dan dasar hukumnya? | UU 27/2022 Ps 56; POJK 22/2023 Ps 21; PBI 10/2025 Ps 144; [[PBI 6 2026 pelindungan konsumen Bank Indonesia]] Ps 76; Permenkominfo 20/2016 Ps 22 | [[Tata kelola data berbasis DAMA-DMBOK]] | teks; lima rumusan berbeda: keputusan legal; jalur "kecukupan" belum dapat dipakai (lembaga belum ada, BT) |
| 11 | Tabel retensi dan penghapusan sampai replika dan backup? | [[POJK 8 Tahun 2023 program APU PPT dan PPPSPM di sektor jasa keuangan]] Ps 63; [[UU 8 Tahun 2010 pencegahan dan pemberantasan TPPU]] Ps 21 ayat 2; [[PBI 10 2024 penerapan APU PPT dan PPPSPM]] Ps 48; UU 27/2022 Ps 42-45; PP 71/2019 Ps 25; Permenkominfo 20/2016 Ps 15 | [[Metode arsip rotasi dan siklus hidup data]] | teks; benturan: keputusan compliance/legal |
| 12 | Audit trail yang tak terubah dan dapat diserahkan; antarmuka permintaan data otoritas dan takedown? | PP 71/2019 Ps 22; [[Permenkominfo 5 2020 penyelenggara sistem elektronik lingkup privat]] Ps 15, 21, 27 | [[Metode zona jaringan dan lapis gateway]], [[SRE dan observabilitas (SLI SLO alert postmortem)]] | teks; isi Ps 43-44 tidak dibaca |
| 13 | Memakai Open API? Spesifikasi SNAP (v1.0.2, TLS 1.3 saja sejak 1 Juli 2026) sudah dicocokkan dengan dokumen resmi? | [[PADG 23-15-2021 standar nasional open API pembayaran (SNAP)]]; [[Standar teknis dan keamanan SNAP versi 1.0.2]] | [[Sistem analis - kontrak API contract-first]] | R; PDF standar tidak dibaca; timeout dan retry tidak tercantum |
| 14 | Penyelenggara QRIS (wajib untuk transaksi QR) atau peserta BI-FAST? Batas nilai dan MDR dijadikan konfigurasi? | [[QRIS - PADG 21-18-2019 standar nasional QR Code pembayaran]]; [[BI-FAST - PADG 17 2023 penyelenggaraan BI-Fast Payment]]; PBI 10/2025 Ps 49-50, 127 | [[Sistem analis - kontrak API contract-first]] | teks (QRIS 2019 dan 2025, BI-FAST 2023); R: batas Rp10 juta, perubahan BI-FAST 2025-2026 |
| 15 | Titik aksep, penolakan, kompensasi keterlambatan, dan tanggung jawab saat kegagalan sistem transfer dana? | [[UU 3 2011 tentang transfer dana]] Ps 16-21, 54-56, 78 | [[Skenario uji - normal anomaly dan abnormal flow]], [[BCP dan DR (BIA RTO-RPO strategi latihan)]] | teks; pengaruh UU 4/2023 dan KUHP atas pasal pidana tidak diperiksa |
| 16 | Autentikasi dua faktor, biometrik eKYC, dan penyedia verifikasi pihak ketiga? | [[POJK 21 Tahun 2023 tentang Layanan Digital oleh Bank Umum]] Ps 5, 7, 9; POJK 8/2023 Ps 21-22 | [[Secure SDLC - keamanan dalam siklus pengembangan]] | teks (bank dan mitra bank) |
| 17 | Screening DTTOT, pemblokiran, pelaporan transaksi mencurigakan, larangan tipping off? Pihak Pelapor langsung (e-money, e-wallet, kartu, remitansi)? | PBI 10/2024 Ps 4, 47, 52 (hanya PJP non-bank); POJK 8/2023 Ps 62 (bank); UU 8/2010 Ps 12, 17, 25 | [[Skenario uji - normal anomaly dan abnormal flow]] | teks |
| 18 | Pengaduan konsumen dan transparansi: rezim BI, OJK, atau keduanya? SLA 5, 10, 20 hari kerja? | PBI 6/2026 (peralihan 6 bulan, Ps 124); [[PADG 32 2026 tata cara pelindungan konsumen Bank Indonesia]] Ps 42-43; PBI 10/2025 Ps 135-138; POJK 22/2023 Ps 74-75; POJK 21/2023 Ps 26 | [[Analisis kebutuhan dari bisnis ke spesifikasi]] | teks; rezim dan 8 lawan 7 prinsip: keputusan compliance/legal |
| 19 | Transaksi berisiko tinggi memerlukan tanda tangan elektronik tersertifikasi? | [[UU ITE - UU 11 2008 diubah UU 19 2016 dan UU 1 2024]] Ps 13, 17 ayat 2a | [[Sistem analis - kontrak API contract-first]] | teks |
| 20 | Data simpanan nasabah: klasifikasi, log permintaan data hukum, penyerahan sesuai izin OJK? | [[Rahasia bank - UU Perbankan dan POJK 44 Tahun 2024]] (POJK 44/2024 Ps 2, 4, 6-12, 21, 23) | [[Privacy by design RoPA dan DPIA]] | teks; vendor sebagai pihak terafiliasi belum ditegaskan |

### Fase 3: menjelang rilis
| # | Pertanyaan | Regulasi | Metode | Keandalan |
|---|---|---|---|---|
| 21 | Bukti Tanda Daftar PSE tersedia? | PP 71/2019 Ps 6; Permenkominfo 5/2020 Ps 2 | [[CI-CD dan manajemen rilis]] | teks |
| 22 | Persetujuan atau laporan pengembangan ke BI, izin OJK (DC/DRC atau pemrosesan luar negeri), atau LRPTI sudah dipenuhi? | PBI 10/2025 Ps 53-57; [[Juknis BI 1 2026 implementasi ketentuan industri sistem pembayaran]]; PADK 1/2026 Lampiran II (LRPTI umum: perubahan maks 1 kali, paling lambat akhir Juni; produk berbasis TI: maks 3 kali); POJK 21/2023 Ps 12-13; QRIS Ps 11, 14 | [[CI-CD dan manajemen rilis]] | teks |
| 23 | Pentest eksternal terdaftar (paket 1 dan 2) atau pemeriksaan independen produk bank? | PADG 32/2025 Ps 169; POJK 21/2023 Ps 13 | [[Secure SDLC - keamanan dalam siklus pengembangan]], [[Strategi pengujian - piramida dan teknik desain tes]] | teks |
| 24 | Skenario insiden dengan jam tenggat, uji skenario siber tahunan, dan uji DR sudah diuji? | KKS; POJK 11/2022 Ps 18, 25 ayat 1 | [[Skenario uji - normal anomaly dan abnormal flow]], [[BCP dan DR (BIA RTO-RPO strategi latihan)]] | teks |
| 25 | Kalender kepatuhan terpasang (TIKMI 1 Februari dan 1 Agustus, KKS 31 Januari, LKTPTI 21 Januari, maturitas siber dan digital, laporan konsumen BI tanggal 10, penilaian sendiri konsumen 30 September)? | Juknis Bab II-III; KKS; PADK Lampiran II; [[SEOJK 24-SEOJK.03-2023 penilaian maturitas digital bank umum]]; PADG 32/2026 Ps 127; POJK 22/2023 Ps 85-86 | [[Perbaikan berkelanjutan (PDCA PIR tech debt KPI)]] | teks |

### Yang belum pasti
- Butir 8, 9, dan 10 bergantung sebagian pada PP 33/2026 dan Lembaga PDP (BT); butir 13 dan 14 sebagian pada dokumen yang baru diringkas (R). Hasilnya sementara.
- Butir 3, 6, 10, 11, dan 18 memuat benturan antar-regulasi yang belum diputuskan (perlu keputusan compliance/legal).
- Checklist ini tidak mencakup regulasi yang hanya disebut tanpa catatan (mis. SEOJK 14/SEOJK.03/2025, PADK OJK 10/2026) dan bukan jaminan kepatuhan. Panduan OJK digital dan AI (belum terverifikasi, daya ikat tidak dinyatakan) sengaja tidak dijadikan butir.
- Putaran 2 (2026-10-30): disegarkan terhadap koreksi catatan regulasi; butir baru 15 dan 20, penomoran bergeser.
