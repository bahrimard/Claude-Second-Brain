---
node_id: map-regulasi-ke-itil4-dan-operasi
node_para: resource
title: Padanan tematik regulasi ke ITIL 4 dan operasi
type: method
status: aktif
source: rekomendasi
updated: 2026-10-30
summary: Padanan tematik kewajiban regulasi ke praktik ITIL 4 dan catatan operasi (insiden, perubahan, kesinambungan, pemantauan, pemasok). Padanan tematik, bukan klaim kepatuhan.
part_of: [Pemetaan regulasi ke standar dan metode]
relates: [Operasi dan perbaikan berkelanjutan, IT Service Management, Matriks kewajiban lintas regulasi BI OJK PDP]
maps_to: [Praktik ITIL 4 kunci untuk operasi, SRE dan observabilitas (SLI SLO alert postmortem), BCP dan DR (BIA RTO-RPO strategi latihan), CI-CD dan manajemen rilis, Perbaikan berkelanjutan (PDCA PIR tech debt KPI), PADG 32 2026 tata cara pelindungan konsumen Bank Indonesia, BI-FAST - PADG 17 2023 penyelenggaraan BI-Fast Payment, PADK OJK 1 2026 penyelenggaraan TI oleh bank umum, POJK 18-POJK.03-2016 manajemen risiko bank umum, Permenkominfo 20 2016 pelindungan data pribadi dalam sistem elektronik]
---
## Inti
- **Padanan tematik, bukan klaim kepatuhan**; tidak menggantikan bukti yang diminta BI atau OJK.
- **Tenggat regulasi batas luar; SLO internal lebih ketat**, deteksi jauh di bawah 1 jam (BI) atau 24 jam (OJK) ([[SRE dan observabilitas (SLI SLO alert postmortem)]]).
- **Insiden, perubahan, dan kesinambungan** paling membebani regulasi ([[Praktik ITIL 4 kunci untuk operasi]]). Pengaduan konsumen kini praktik keempat.
- **Perubahan produk punya gerbang regulatori** (BI, OJK, S&K 30 hari kerja menurut PBI 6/2026 Ps 26).
- **Pemasok**: supplier management ITIL; pihak ketiga di [[BCP dan DR (BIA RTO-RPO strategi latihan)]]; risiko vendor di [[Manajemen risiko berbasis ISO 31000]]; tanpa catatan operasi khusus pemasok.
- **Tenggat bertabrakan**: runbook memuat semuanya, tidak memilih; perlu keputusan compliance atau legal ([[Matriks kewajiban lintas regulasi BI OJK PDP]]).

## Detail
Tanda: "(R)" dari ringkasan, halaman, atau abstrak resmi; "(belum terverifikasi)" dari catatan `source: asumsi` atau `verified: belum`; tanpa tanda = teks resmi dibaca.

| Kewajiban regulasi | Regulasi | Praktik ITIL 4 | Catatan operasi dan implikasi |
|---|---|---|---|
| Notifikasi dan laporan insiden dengan jam tenggat | [[PBI 2 2024 dan PADG 24 2024 keamanan sistem informasi dan ketahanan siber]]: 1 jam sejak diketahui, 3 hari kalender; PADG 32/2025 Ps 206 ayat 4-5: 1 jam untuk gangguan dan insiden siber; [[POJK 11-POJK.03-2022 penyelenggaraan TI oleh bank umum]] Ps 60 dan SEOJK 29/2022: 24 jam, 5 hari kerja; [[UU 27 2022 pelindungan data pribadi]] Ps 46: 3 x 24 jam; [[Permenkominfo 20 2016 pelindungan data pribadi dalam sistem elektronik]] Ps 28: 14 hari; BI-FAST (teks 2023): 5 hari kerja; PBI 6/2026 Ps 83 ayat 2 dan 88: beri tahu konsumen dan BI | Incident management | Runbook multi-penerima, jam tenggat di tiket, tujuan lapor dapat dikonfigurasi (Lembaga PDP belum ada, [[Perpres Lembaga PDP (pembentukan lembaga pengawas UU PDP)]], belum terverifikasi); denda BI Rp5 juta bila terlambat (PADG 29/2026); [[SRE dan observabilitas (SLI SLO alert postmortem)]] |
| Isi laporan: analisis dampak, forensik, perbaikan | KKS | Problem management | Review pasca-insiden dan akar masalah; [[Perbaikan berkelanjutan (PDCA PIR tech debt KPI)]] |
| Persetujuan atau laporan tiap pengembangan, izin produk | [[PBI 10 2025 pengaturan industri sistem pembayaran]] Ps 53-57; [[PADG 32 2025 pengaturan industri sistem pembayaran]] Ps 119, 131-132; [[POJK 21 Tahun 2023 tentang Layanan Digital oleh Bank Umum]] Ps 12-13; [[PADK OJK 1 2026 penyelenggaraan TI oleh bank umum]] Lampiran II (izin DC/DRC luar negeri, LRPTI); [[QRIS - PADG 21-18-2019 standar nasional QR Code pembayaran]] Ps 11, 14 | Change enablement, release management | Klasifikasikan perubahan "kompleks" atau "standar" (Juknis Bab VI); gerbang di pipeline; [[CI-CD dan manajemen rilis]] |
| Uji DR tahunan, DC dan DRC, rencana pemulihan, BCM | PADG 32/2025 Ps 169; POJK 11/2022 Ps 18 (PADK Bab IV.B.3); [[POJK 18-POJK.03-2016 manajemen risiko bank umum]] (BCM di SEOJK 34/2016 Lampiran I) | Service continuity management, availability management | BIA, RTO/RPO, latihan; pihak ketiga ikut latihan; SNAP (R): hot DRC RTO dan RPO di bawah 1 jam; [[BCP dan DR (BIA RTO-RPO strategi latihan)]] |
| Uji skenario siber dan audit TI tahunan | POJK 11/2022 Ps 25 ayat 1, Ps 54 (PADK Bab IX); PADG 24/2024 Ps 12 | Information security management, continual improvement | Hasil uji skenario lapor maks 10 hari kerja; penguji pihak ketiga harus kompeten |
| Pemantauan, takedown 24 jam atau 4 jam, audit trail | [[Permenkominfo 5 2020 penyelenggara sistem elektronik lingkup privat]] Ps 15; [[PP 71 2019 penyelenggaraan sistem dan transaksi elektronik]] Ps 22 | Monitoring and event management | On-call 24 jam, log yang dapat diserahkan; [[SRE dan observabilitas (SLI SLO alert postmortem)]] |
| Kontrol pihak ketiga, penyelenggara penunjang, exit plan | PBI 10/2025 Ps 58-59 dan 62; POJK 11/2022 Ps 29-32 (PADK Bab V); [[Juknis BI 1 2026 implementasi ketentuan industri sistem pembayaran]] 6.8 | Supplier management, relationship management | Daftar vendor kritikal, tinjauan kinerja, rencana keluar, pelaporan kondisi tertentu 3 hari kerja ke bank; [[BCP dan DR (BIA RTO-RPO strategi latihan)]] |
| Inventaris sistem kritikal dan mitra | PADG 29/2026 Ps 54 (infrastruktur informasi vital); POJK 21/2023 Ps 31-34 | Service configuration management, IT asset management | Inventaris hanya berguna bila akurat |
| Nominal transaksi dan klasifikasi PSP dievaluasi 6 bulan | PADG 32/2025 Ps 80-83, 162-168 | Capacity and performance management | Data transaksi per bulan yang dapat diaudit; [[Kapasitas dan biaya operasi (capacity planning FinOps)]] |
| Pengaduan: kanal sepanjang waktu, SLA 5, 10, 20 hari kerja | [[PADG 32 2026 tata cara pelindungan konsumen Bank Indonesia]] Ps 37, 42-43 (fraud: 20 hari kerja); [[PBI 6 2026 pelindungan konsumen Bank Indonesia]] Ps 41-47; [[POJK 22 Tahun 2023 pelindungan konsumen dan masyarakat di sektor jasa keuangan]] Ps 74-75 (lisan 5, tertulis 10 hari kerja); POJK 21/2023 Ps 26 (24 jam) | Service desk, service request management | Tiket dengan kategori (rendah, sedang, tinggi, kritis), jejak bukti, laporan triwulanan BI tanggal 10; bank-PSP menghadapi dua rezim: perlu keputusan compliance/legal |
| Evaluasi dan pelaporan berkala | TIKMI (Juknis Bab IV; PADG 32/2025 Ps 67); KKS 31 Januari; LKTPTI 21 Januari dan LRPTI (PADK Lampiran II); maturitas siber dan digital posisi Desember ([[SEOJK 24-SEOJK.03-2023 penilaian maturitas digital bank umum]]); POJK 11/2022 Ps 22 dan 66 | Continual improvement, service level management | Kalender kepatuhan di register perbaikan; [[Perbaikan berkelanjutan (PDCA PIR tech debt KPI)]] |
| Retensi data dan log | PBI 10/2024 Ps 48; Permenkominfo 20/2016 Ps 15, 25; SNAP (R): log 10 tahun | Information security management | Jadwal retensi dan penghapusan; benturan dengan hak hapus: perlu keputusan |

### Anti-pattern
- SLO deteksi sama dengan tenggat regulasi, sehingga tidak ada ruang untuk verifikasi dan eskalasi.
- Perubahan darurat menjadi jalur normal untuk menghindari persetujuan BI atau OJK.
- Runbook insiden hanya mengenal satu penerima laporan.

### Yang belum pasti
- Hubungan antara tenggat BI dan OJK untuk satu insiden pada bank yang juga PSP: perlu keputusan compliance/legal.
- Definisi pemicu berbeda (insiden siber, gangguan, kegagalan pelindungan data); klasifikasi insiden internal harus diputuskan pemilik bersama compliance.
- Lampiran I-II PADK 1/2026 dibaca; format laporan (Lampiran III-IV) dan format pelaporan Juknis belum dibaca rinci. Isi perubahan PADG BI-FAST tidak dibaca (R).
- Panduan OJK resiliensi digital ([[Panduan OJK untuk bank umum - resiliensi digital tata kelola AI media sosial]], belum terverifikasi) tidak dipetakan sebagai kewajiban.
- Padanan ini analisis tematik buatan; belum ditinjau auditor atau penasihat hukum.
- Putaran 2 (2026-10-30): disegarkan terhadap koreksi catatan regulasi.
