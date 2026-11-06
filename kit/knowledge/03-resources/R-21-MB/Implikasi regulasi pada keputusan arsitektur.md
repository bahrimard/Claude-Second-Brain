---
node_id: map-regulasi-ke-arsitektur
node_para: resource
title: Implikasi regulasi pada keputusan arsitektur
type: method
status: aktif
source: rekomendasi
updated: 2026-10-30
summary: Implikasi desain konkret tiap kewajiban regulasi PDP, BI, OJK pada keputusan arsitektur, dengan catatan metode yang dibaca. Analisis tematik buatan, bukan klaim kepatuhan atau nasihat hukum.
part_of: [Pemetaan regulasi ke standar dan metode]
relates: [Arsitektur IT, Alur perancangan arsitektur ujung ke ujung, Quality Attribute Scenario dan utility tree, Matriks kewajiban lintas regulasi BI OJK PDP]
maps_to: [Metode zona jaringan dan lapis gateway, Metode high availability dan scaling, Metode arsip rotasi dan siklus hidup data, Secure SDLC - keamanan dalam siklus pengembangan, Sistem analis - kontrak API contract-first, Privacy by design RoPA dan DPIA, Tata kelola data berbasis DAMA-DMBOK, Standar teknis dan keamanan SNAP versi 1.0.2, QRIS - PADG 21-18-2019 standar nasional QR Code pembayaran, BI-FAST - PADG 17 2023 penyelenggaraan BI-Fast Payment, UU 3 2011 tentang transfer dana, PBI 6 2026 pelindungan konsumen Bank Indonesia, Rahasia bank - UU Perbankan dan POJK 44 Tahun 2024, POJK 18-POJK.03-2016 manajemen risiko bank umum, Permenkominfo 20 2016 pelindungan data pribadi dalam sistem elektronik]
---
## Inti
- **Regulasi masuk sebagai kendala dan QAS**, bukan lampiran akhir: hosting, DR, retensi, dan consent adalah keputusan desain.
- **Empat keputusan bukan wewenang arsitek**: lokasi luar negeri, paket PJP, retensi lawan hapus, rezim BI-OJK berdampingan (perlu compliance/legal).
- **DR bukan "DR ringan"** untuk paket 1 dan 2 (PADG 32/2025 Ps 169: DC dan DRC terpisah, kapasitas sama); gerbang veto di [[Matriks keputusan berbobot untuk arsitektur]].
- **Hak subjek dan consent** (3 x 24 jam, UU 27/2022): API dan penyimpanan consent sejak awal.
- **Standar nasional**: kontrak API mengikuti SNAP (R); ringkasan di [[Standar teknis dan keamanan SNAP versi 1.0.2]] (dari Developer Site): TLS 1.3 saja sejak 1 Juli 2026.
- Butir bergantung PP 33/2026 ditandai "(belum terverifikasi)"; jangan mengunci desain.

## Detail
Tanda: "(R)" dari ringkasan, halaman, atau abstrak resmi; "(belum terverifikasi)" dari catatan `source: asumsi` atau `verified: belum`; tanpa tanda = teks resmi dibaca.

| Kewajiban | Regulasi | Keputusan arsitektur terpengaruh | Catatan dibaca |
|---|---|---|---|
| Pusat data dan DRC di Indonesia; pemrosesan transaksi domestik | [[PBI 10 2025 pengaturan industri sistem pembayaran]] Ps 122; [[POJK 11-POJK.03-2022 penyelenggaraan TI oleh bank umum]] Ps 35-41 (PADK Bab VI: sistem manajemen intern boleh di luar negeri); [[PP 71 2019 penyelenggaraan sistem dan transaksi elektronik]] Ps 21 | Region cloud, SaaS, vendor luar negeri, lokasi replika | [[Metode zona jaringan dan lapis gateway]], [[Metode high availability dan scaling]] |
| DC dan DRC terpisah berkapasitas sama, uji DR tahunan, BCM | [[PADG 32 2025 pengaturan industri sistem pembayaran]] Ps 169; [[Juknis BI 1 2026 implementasi ketentuan industri sistem pembayaran]]; POJK 11/2022 Ps 18 (PADK Bab IV.B.3); [[POJK 18-POJK.03-2016 manajemen risiko bank umum]]; SNAP (R): hot DRC dengan RTO dan RPO di bawah 1 jam | Target HA/DR, RTO/RPO, biaya DR | [[Metode high availability dan scaling]], [[Quality Attribute Scenario dan utility tree]], [[BCP dan DR (BIA RTO-RPO strategi latihan)]] |
| Zona, segmentasi, akses pengawasan | [[Permenkominfo 5 2020 penyelenggara sistem elektronik lingkup privat]] Ps 21 dan 27; PP 71/2019 Ps 23-24 | Zona manajemen, antarmuka internal permintaan data resmi, default deny | [[Metode zona jaringan dan lapis gateway]] |
| Jam tenggat insiden dan pelaporan otomatis | [[PBI 2 2024 dan PADG 24 2024 keamanan sistem informasi dan ketahanan siber]]; PADG 32/2025 Ps 206; POJK 11/2022 Ps 60; [[UU 27 2022 pelindungan data pribadi]] Ps 46; [[Permenkominfo 20 2016 pelindungan data pribadi dalam sistem elektronik]] Ps 28 | Pipeline event ke pelaporan, outbox, tujuan lapor dapat dikonfigurasi (BI 1 jam, OJK 24 jam, PDP 3 x 24 jam atau 14 hari: perlu keputusan legal) | [[Metode komunikasi sinkron dan asinkron]], [[Metode arsitektur notifikasi]] |
| Audit trail, alat bukti elektronik, beban pembuktian | PP 71/2019 Ps 22; [[UU ITE - UU 11 2008 diubah UU 19 2016 dan UU 1 2024]] Ps 5; UU 27/2022 Ps 31; [[UU 3 2011 tentang transfer dana]] Ps 76-78; audit TI tahunan (PADK Bab IX) | Log tak terubah, tanda waktu, correlation id; bukti transaksi bagi penyelenggara | [[Sistem analis - kontrak API contract-first]], [[Metode arsip rotasi dan siklus hidup data]] |
| Retensi dan penghapusan (5 tahun APU-PPT dan Permenkominfo 20/2016 lawan hapus UU PDP) | [[POJK 8 Tahun 2023 program APU PPT dan PPPSPM di sektor jasa keuangan]] Ps 63; [[UU 8 Tahun 2010 pencegahan dan pemberantasan TPPU]] Ps 21 ayat 2; [[PBI 10 2024 penerapan APU PPT dan PPPSPM]] Ps 48; UU 27/2022 Ps 42-45; PP 71/2019 Ps 4 dan 25; Permenkominfo 20/2016 Ps 15, 25; SNAP (R): log 10 tahun | Tabel retensi per kategori, penghapusan di replika dan backup. Benturan: perlu keputusan compliance/legal | [[Metode arsip rotasi dan siklus hidup data]], [[Tata kelola data berbasis DAMA-DMBOK]] |
| Data pribadi, enkripsi, caching dan penyimpanan bersama | UU 27/2022 Ps 4 ayat 2, 35-39; Permenkominfo 20/2016 Ps 15 (terenkripsi) | Larangan cache data personal bersama dan data finansial real-time; enkripsi; minimisasi | [[Metode caching - kapan di mana dan batasnya]], [[Pemilihan jenis database berdasarkan pola akses]] |
| Data simpanan nasabah (rahasia bank) | [[Rahasia bank - UU Perbankan dan POJK 44 Tahun 2024]] (POJK 44/2024 Ps 2, 4, 6-12, 21, 23) | Klasifikasi tertinggi, log permintaan data hukum, penyerahan sebatas surat izin OJK, tukar data antar-bank tanpa pemasaran | [[Privacy by design RoPA dan DPIA]], [[Tata kelola data berbasis DAMA-DMBOK]] |
| Hak subjek, consent per tujuan, DPIA, data konsumen | UU 27/2022 Ps 5-15, 20-24, 34; POJK 22/2023 Ps 19-23; [[PBI 6 2026 pelindungan konsumen Bank Indonesia]] Ps 70-75; PADK Bab VII (tanpa kotak centang pra-terisi); PP 33/2026 (belum terverifikasi) | API hak subjek, consent store, DPIA sebelum fitur berisiko tinggi | [[Privacy by design RoPA dan DPIA]], [[Sistem analis - kontrak API contract-first]] |
| Akses data oleh mitra atas persetujuan nasabah | [[POJK 21 Tahun 2023 tentang Layanan Digital oleh Bank Umum]] Ps 15 dan 29; SNAP (R) | Scope token, dashboard hak akses mitra, API terikat consent | [[Sistem analis - kontrak API contract-first]], [[Metode zona jaringan dan lapis gateway]] |
| Kontrak API mengikuti standar nasional | [[PADG 23-15-2021 standar nasional open API pembayaran (SNAP)]] (R); [[Standar teknis dan keamanan SNAP versi 1.0.2]] (R); PBI 10/2025 Ps 123-132; [[PBI 23-11-2021 standar nasional sistem pembayaran]] Ps 15 | Versi di path, OAuth 2.0, signature, idempotency per `X-EXTERNAL-ID`, kode respons 7 digit, status inquiry untuk pending; timeout dan retry tidak tercantum | [[Sistem analis - kontrak API contract-first]] |
| Transfer dana, QRIS, BI-FAST | [[UU 3 2011 tentang transfer dana]] Ps 16-21; [[QRIS - PADG 21-18-2019 standar nasional QR Code pembayaran]] Ps 6, 8, 17; [[BI-FAST - PADG 17 2023 penyelenggaraan BI-Fast Payment]] (PADG 17/2023; perubahan tidak dibaca) | Titik aksep dan jejak waktu, tanggung jawab saat kegagalan sistem (DR), tanpa QR kustom, batas nominal dan MDR sebagai konfigurasi, setelmen final 24/7 dan idempotensi | [[Metode high availability dan scaling]], [[Sistem analis - kontrak API contract-first]] |
| Autentikasi dua faktor, biometrik, chip dan PIN kartu | POJK 21/2023 Ps 5 dan 9; PADG 32/2025 Ps 176 (penerbit kartu) | Step-up berbasis risiko, liveness, keamanan pesan | [[Secure SDLC - keamanan dalam siklus pengembangan]], [[Sistem analis - kontrak API contract-first]] |
| Tanda tangan elektronik transaksi berisiko tinggi | UU ITE Ps 13, 13A, 17 ayat 2a | Penyedia TTE tersertifikasi, definisi transaksi berisiko tinggi | [[Sistem analis - kontrak API contract-first]] |
| Fraud detection, pentest eksternal terdaftar, SDLC aman | PADG 32/2025 Ps 169; SEOJK 29/2022; SNAP (R): FDS wajib | Event transaksi untuk deteksi, gerbang rilis keamanan | [[Secure SDLC - keamanan dalam siklus pengembangan]], [[Metode komunikasi sinkron dan asinkron]] |
| Vendor, exit plan, portabilitas | PBI 10/2025 Ps 58-59; POJK 11/2022 Ps 31-32 | Format data dapat dibawa, ketergantungan vendor tunggal, kontrak | [[Pemilihan jenis database berdasarkan pola akses]], [[Tata kelola data berbasis DAMA-DMBOK]] |
| S&K dan perjanjian baku berversi, pengaduan | PBI 6/2026 Ps 26, 60-67; [[PADG 32 2026 tata cara pelindungan konsumen Bank Indonesia]] Ps 37-47 | Artefak S&K berversi dengan bukti persetujuan, notifikasi perubahan 30 hari kerja, skema tiket pengaduan | [[Sistem analis - kontrak API contract-first]] |
| Nominal transaksi per bulan yang dapat diaudit | PBI 10/2025 Ps 105 | Kualitas dan lineage data transaksi, pelaporan ke BI | [[Tata kelola data berbasis DAMA-DMBOK]] |
| Bukti pendaftaran PSE dan persetujuan pengembangan | PP 71/2019 Ps 6; PBI 10/2025 Ps 53-57 | Gerbang regulatori di roadmap dan pipeline rilis | [[Alur perancangan arsitektur ujung ke ujung]], [[Secure SDLC - keamanan dalam siklus pengembangan]] |

### Anti-pattern
- Memilih region cloud karena biaya lalu meminta izin sesudah sistem berjalan.
- Satu skema retensi untuk semua data tanpa pembedaan kategori dan dasar hukum.
- Consent disimpan sebagai satu flag boolean tanpa tujuan, versi, dan waktu.

### Yang belum pasti
- Rezim penentu lokasi, retensi, dan konsumen bagi bank yang juga PSP: perlu keputusan compliance/legal.
- Angka standar teknis SNAP (dari Developer Site, R), nilai ambang TIKMI (tidak dipublikasikan), dan format laporan PADK 1/2026 (Lampiran III-IV) belum dibaca; keputusan yang bergantung padanya perlu verifikasi ke dokumen resmi.
- Isi perubahan BI-FAST dan instrumen batas nominal QRIS belum dibaca (R).
- Pasal PP 33/2026 dan peran Lembaga PDP belum terkonfirmasi (belum terverifikasi).
- Analisis ini tematik buatan, belum ditinjau penasihat hukum. Putaran 2 (2026-10-30): disegarkan terhadap koreksi catatan regulasi.
