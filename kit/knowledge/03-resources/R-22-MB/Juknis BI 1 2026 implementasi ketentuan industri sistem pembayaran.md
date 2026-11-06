---
node_id: reg-bi-juknis-1-2026-implementasi-industri-sp
node_para: resource
title: Petunjuk Teknis BI 1/JUKNIS/EKSTERNAL/DKSP/2026 tentang Implementasi Ketentuan Industri Sistem Pembayaran
type: regulation
status: aktif
source: doc
updated: 2026-10-30
verified: 2026-10-30
summary: Petunjuk teknis BI (bukan PBI/PADG) untuk PBI 10/2025 dan PADG 32/2025, berlaku 31 Maret 2026. Memuat tata cara TIKMI, SBP/RBSP, izin, pengembangan, penyelenggara penunjang, ongoing capital, pelaporan.
part_of: [Regulasi Bank Indonesia untuk PJP]
relates: [PBI 10 2025 pengaturan industri sistem pembayaran, PADG 32 2025 pengaturan industri sistem pembayaran, Perbandingan PJP Kategori 1 2 dan 3, BCP dan DR (BIA RTO-RPO strategi latihan), Manajemen risiko berbasis ISO 31000]
amends: []
supersedes: []
depends_on: [PADG 32 2025 pengaturan industri sistem pembayaran]
---
## Inti
- **Petunjuk Teknis 1/JUKNIS/EKSTERNAL/DKSP/2026**, **berlaku 31 Maret 2026**. Bukan PBI atau PADG; turunan PBI 10/2025 dan PADG 32/2025.
- **Isi**: TIKMI, SBP/RBSP, izin, penunjang, ongoing capital, pelaporan. Bab APMK, LKD, dan lampiran **hanya dipindai**; jangan dikutip tanpa membuka.
- **Infrastruktur** (2.11.3, bila belum ada rating TIKMI): Tier III untuk paket 1A; Tier II untuk paket 1B, 2, dan PIP.
- **TIKMI**: ambang batas BI **tidak dimuat**; rencana tindak 3 tahun; penetapan pertama paling lambat **31 Maret 2027** (PADG 236 menulis 1 April 2027).
- **Surcharge ongoing capital** (8.2): 1,5% (PJP) atau 2,5% (PIP) untuk "moderate to high"; 2,5% atau 5,0% untuk "high". Predikat pertama **April 2026**.
- **Revisi sesudah 31 Maret 2026 tidak diperiksa.**

## Detail
### Kewajiban kunci untuk penyelenggara sistem
| Kewajiban | Rujukan | Implikasi perancangan |
|---|---|---|
| Self-assessment TIKMI PSP utama: batas 1 Februari (data Juli-Desember) dan 1 Agustus (data Januari-Juni); PSP lain 1 Februari tahunan; BI menetapkan hasil Maret dan September (PSP utama) | Bab II; FAQ PADG 32/2025 | Kalender data semesteran |
| Evaluasi klasifikasi PSP tiap 6 bulan; evaluasi izin tiap 3 tahun sejak surat izin | Bab IV, 5.3.2 | Kinerja berjalan memengaruhi paket |
| SBP (3 tahun) dan RBSP (1 tahun) disampaikan paling lambat 30 November; perubahan RBSP maks 1 kali setahun | Bab III; FAQ PADG 32/2025 | Roadmap produk harus selaras RBSP |
| Pengembangan "kompleks" perlu persetujuan; "standar" cukup dilaporkan; realisasi dilaporkan maks 10 hari kerja setelah efektif | Bab VI; PADG 32 Pasal 118 | Klasifikasikan setiap perubahan sistem |
| Kerja sama Penyelenggara Penunjang: uji tuntas, perjanjian, kontrol keamanan data, monitoring, sub-outsourcing dan konsentrasi risiko, insiden dan exit strategy | 6.8 | Daftar vendor kritikal dan rencana keluar |
| Pendaftaran Penyelenggara Penunjang kritikal dan penting; yang sudah bekerja sama wajib mendaftar paling lambat 3 tahun sejak PBI berlaku | Bab VII; FAQ PADG 32/2025 | Vendor dapat diminta terdaftar di BI |
| Perhitungan ongoing capital dan penyampaian laporan | Bab VIII | Lihat [[PADG 32 2025 pengaturan industri sistem pembayaran]] |

### Riwayat dan hubungan
- Turunan [[PBI 10 2025 pengaturan industri sistem pembayaran]] dan [[PADG 32 2025 pengaturan industri sistem pembayaran]]; bentuk instrumen "petunjuk teknis" diatur dalam kerangka pembentukan peraturan BI yang baru (dirujuk FAQ PADG 28/2025).
- Mendelegasikan rincian yang sebelumnya ada di PADG 24/7/PADG/2022 (dicabut).

### Implikasi arsitektur dan operasi
- Tier pusat data dan uji DR: [[BCP dan DR (BIA RTO-RPO strategi latihan)]]; ketahanan: [[Metode high availability dan scaling]].
- Manajemen vendor dan konsentrasi risiko: [[Manajemen risiko berbasis ISO 31000]]; kontrol: [[ISO 27001 2022 Annex A kontrol]].

### Yang belum terkonfirmasi
- Bab APMK, LKD, format pelaporan dan lampiran hanya dipindai, belum dibaca rinci; jangan dikutip tanpa membuka dokumen.
- Angka threshold TIKMI dan kriteria angka PSP utama tidak dimuat dalam Juknis (Bab II dan IV dibaca ulang putaran 2): klasifikasi didasarkan hasil TIKMI dan/atau kriteria lain BI, ditetapkan lewat surat. Terbuka.
- Putaran 2 (2026-10-30): teks PDF dibaca ulang untuk Bab II, IV, VII, VIII dan tabel 2.11.3 (ekstraksi hex). Tanggal hasil TIKMI pertama berbeda satu hari dengan PADG 32/2025 Pasal 236 (1 April 2027 vs 31 Maret 2027).
- Apakah petunjuk teknis telah direvisi sesudah 31 Maret 2026 tidak diperiksa.

Sumber dibaca: Bank Indonesia, Petunjuk Teknis 1/JUKNIS/EKSTERNAL/DKSP/2026 Implementasi Ketentuan Industri Sistem Pembayaran (teks PDF, dibaca sebagian), diakses 2026-10-30; FAQ PADG 28/2025, diakses 2026-10-30.
