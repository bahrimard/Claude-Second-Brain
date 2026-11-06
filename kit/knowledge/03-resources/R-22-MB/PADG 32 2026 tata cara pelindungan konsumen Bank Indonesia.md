---
node_id: reg-bi-padg-32-2026-pelindungan-konsumen
node_para: resource
title: PADG 32/2026 tentang Tata Cara Pelaksanaan Pelindungan Konsumen Bank Indonesia
type: regulation
status: aktif
source: doc
updated: 2026-10-30
verified: 2026-10-30
summary: Pelaksana PBI 6/2026, ditetapkan dan berlaku 30 September 2026. SLA pengaduan 5/10/20 hari kerja menurut kategori, laporan berkala, denda keterlambatan laporan. Mencabut PADG 20/2023.
part_of: [Regulasi Bank Indonesia untuk PJP]
relates: [PBI 6 2026 pelindungan konsumen Bank Indonesia, PBI 3 2023 pelindungan konsumen Bank Indonesia (dicabut PBI 6 2026), PBI 2 2024 dan PADG 24 2024 keamanan sistem informasi dan ketahanan siber, SRE dan observabilitas (SLI SLO alert postmortem), Privacy by design RoPA dan DPIA]
amends: []
supersedes: []
depends_on: [PBI 6 2026 pelindungan konsumen Bank Indonesia]
---
## Inti
- **PADG 32/2026 tentang Tata Cara Pelindungan Konsumen BI**, ditetapkan 30 September 2026, berlaku sejak ditetapkan (Pasal 140). Jangan keliru dengan PADG 32/2025. Mencabut PADG 20/2023 (Pasal 139).
- **Pelaksana [[PBI 6 2026 pelindungan konsumen Bank Indonesia]]**; 140 pasal, 21 bab.
- **Kategori pengaduan** (Pasal 38 ayat 4): rendah, sedang, tinggi, **kritis** (kerugian akibat fraud atau penipuan).
- **SLA pengaduan** (Pasal 42-43): 5 hari kerja (tak paham); 10 hari kerja (indikasi pelanggaran, kerugian operasional), dapat diperpanjang 10 hari kerja; fraud atau penipuan: tindakan awal segera, penelitian paling lama 20 hari kerja.
- **Pelaporan**: pengaduan triwulanan paling lambat tanggal 10 Januari, April, Juli, Oktober (Pasal 127). **Denda hanya** untuk pelanggaran laporan berkala (Pasal 132).

## Detail
### Kewajiban kunci untuk penyelenggara sistem
| Kewajiban | Pasal | Implikasi perancangan |
|---|---|---|
| Sarana resmi pengaduan: mudah diakses, sepanjang waktu, tanpa biaya, dipublikasikan di laman resmi beserta prosedur singkat | 37 | Kanal pengaduan 24/7 dan halaman publik |
| Mekanisme penerimaan: identitas, produk, kronologi, bukti; wakil konsumen dengan surat kuasa | 39 | Skema data tiket dan lampiran bukti |
| Verifikasi; pegawai yang terlibat dalam pengaduan tidak boleh memprosesnya | 41 | Pemisahan tugas pada workflow tiket |
| Fraud: verifikasi awal, CDD atau EDD, penelusuran rekening terindikasi fraud, pemanfaatan data sharing rekening | 43 | Integrasi dengan sistem anti-fraud dan APU PPT |
| Hasil penyelesaian memuat nomor pengaduan, masalah, solusi beserta analisis; ringkasan dan arsip penanganan | 44 | Template respons dan retensi dokumen |
| Mekanisme ganti rugi tertulis; penyelenggara menanggung kerugian akibat kelalaian, kegagalan menanggapi fraud, atau pihak ketiga yang bekerja untuknya | 46-47 | Matriks tanggung jawab dengan vendor |
| Kebocoran data: pemberitahuan ke BI (jenis data, waktu, dampak, penanganan) mengikuti ketentuan KKS BI | 70 | Selaraskan dengan tenggat KKS ([[PBI 2 2024 dan PADG 24 2024 keamanan sistem informasi dan ketahanan siber]]) |
| Laporan berkala dan insidental melalui sistem pelaporan BI (surel sebagai cadangan); penyesuaian laporan 30 hari kerja setelah diminta BI | 119-121, 129 | Pipeline laporan konsumen dan kalender |
| Perjanjian baku, edukasi, literasi, market conduct, manajemen risiko | Bab XI sampai XIV | Rujuk teks PADG untuk rincian |

### Riwayat dan hubungan
- Pelaksana [[PBI 6 2026 pelindungan konsumen Bank Indonesia]]; menggantikan PADG 20/2023, pelaksana lama [[PBI 3 2023 pelindungan konsumen Bank Indonesia (dicabut PBI 6 2026)]].
- FAQ BI (sekunder) menyebut definisi konsumen mencakup perseorangan, korporasi, dan badan usaha; sejalan dengan Pasal 1 PBI 6/2026.

### Implikasi arsitektur dan operasi
- Tenggat pengaduan menjadi SLA sistem tiket dan alarm: [[SRE dan observabilitas (SLI SLO alert postmortem)]]. Data konsumen: [[Privacy by design RoPA dan DPIA]].

### Yang belum terkonfirmasi
- Bab XV (kewajiban per bidang: sistem pembayaran dan lainnya) dan lampiran format laporan dibaca sepintas, tidak dirangkum.
- Besaran denda keterlambatan laporan ada di ketentuan BI tentang pelaporan (Pasal 135), tidak dibaca.
- Putaran 2 (2026-10-30): dibaca Pasal 36-47, 70, 119-135, 139-140 dari salinan PDF BI.

Sumber dibaca: Bank Indonesia, PADG 32/2026 tentang Tata Cara Pelaksanaan Pelindungan Konsumen Bank Indonesia (teks PDF); FAQ PADG 32/2026 (ringkasan hasil pencarian), diakses 2026-10-30.
