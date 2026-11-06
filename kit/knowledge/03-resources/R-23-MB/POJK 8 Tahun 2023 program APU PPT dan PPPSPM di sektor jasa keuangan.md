---
node_id: reg-bank-pojk-8-2023-apu-ppt-sjk
node_para: resource
title: POJK 8 Tahun 2023 tentang Penerapan Program APU, PPT, dan PPPSPM di Sektor Jasa Keuangan
type: regulation
status: aktif
source: doc
updated: 2026-10-30
verified: 2026-10-30
summary: Program anti pencucian uang dan pendanaan terorisme untuk bank dan LJK di bawah OJK: CDD, verifikasi elektronik dengan pihak ketiga, penatausahaan 5 tahun, pelaporan. Aktif sejak 14 Juni 2023.
part_of: [Regulasi perbankan OJK]
relates: [UU 8 Tahun 2010 pencegahan dan pemberantasan TPPU, POJK 21 Tahun 2023 tentang Layanan Digital oleh Bank Umum, POJK 17 Tahun 2023 tentang Penerapan Tata Kelola bagi Bank Umum, Rahasia bank - UU Perbankan dan POJK 44 Tahun 2024, Manajemen risiko berbasis ISO 31000, Tata kelola data berbasis DAMA-DMBOK]
amends: []
supersedes: []
depends_on: []
---
## Inti
- **POJK 8 Tahun 2023** tentang Program APU, PPT, dan PPPSPM di Sektor Jasa Keuangan, diundangkan 14 Juni 2023, **status aktif**. Mencabut POJK 12/POJK.01/2017 dan POJK 23/POJK.01/2019.
- **Terikat PJK** (Pasal 2). **PJP berlisensi BI tidak tercantum**; kewajiban APU-PPT mereka diatur BI.
- Kewajiban inti UU 8/2010 (CDD, retensi 5 tahun, lapor TKM 3 hari kerja) ada di [[UU 8 Tahun 2010 pencegahan dan pemberantasan TPPU]].
- **Pokok baru**: PPPSPM (freezing tanpa tunda atas DTTOT dan DPPSPM), CDD sederhana, CDD pemilik manfaat semua nasabah, dan syarat pihak ketiga untuk verifikasi elektronik.
- **Sanksi garis besar** (abstrak OJK): denda maksimal 1% laba bersih tahun sebelumnya, dibatasi Rp100 miliar per tahun bagi PJK; sanksi pelaporan diatur tersendiri.

## Detail
### Kewajiban kunci untuk penyelenggara sistem
| Kewajiban | Pasal | Implikasi perancangan |
|---|---|---|
| Identifikasi calon nasabah dan verifikasi kebenaran data serta kesesuaian profil pemberi data; verifikasi lewat tatap muka langsung, tatap muka elektronik, dan/atau tanpa tatap muka elektronik | 21 | Alur e-KYC menyimpan bukti verifikasi |
| Memakai perangkat lunak atau keras pihak ketiga untuk verifikasi elektronik: wajib ada perjanjian tertulis; pihak ketiga berbentuk PT atau koperasi yang tercatat/berizin/disetujui OJK, punya perjanjian akses data kependudukan dengan instansi berwenang | 22 ayat 1-2 | Syarat seleksi penyedia e-KYC |
| Perjanjian pihak ketiga memuat antara lain kepemilikan data verifikasi sepenuhnya milik PJK, pelindungan data nasabah, subkontrak atas persetujuan tertulis PJK, pelaporan kejadian kritis, pengakhiran | 22 ayat 3 | Klausul kepemilikan data dan subkontrak |
| PJK tetap bertanggung jawab atas hasil verifikasi dan kerahasiaan datanya | 22 ayat 4 | Tanggung jawab tidak bisa dialihkan |
| Transfer dana yang memenuhi kriteria transaksi keuangan mencurigakan dilaporkan bank ke PPATK | 62 | Aturan deteksi pada transaksi transfer |
| Penatausahaan dokumen data calon nasabah, nasabah, dan WIC minimal 5 tahun sejak hubungan usaha berakhir atau ditemukannya ketidaksesuaian transaksi | 63 | Retensi 5 tahun; selaraskan dengan penghapusan data PDP |

Nomor pasal hanya untuk butir yang dibaca langsung; bab lain (kebijakan, CDD/EDD, PEP, WIC, pelaporan, sanksi) tidak dibaca per pasal.

### Riwayat dan hubungan
- Mencabut POJK 12/POJK.01/2017 dan POJK 23/POJK.01/2019.
- Dirujuk [[POJK 21 Tahun 2023 tentang Layanan Digital oleh Bank Umum]] (Pasal 5 dan 7) untuk onboarding digital; dan [[POJK 17 Tahun 2023 tentang Penerapan Tata Kelola bagi Bank Umum]] mewajibkan bank memastikan penerapan program APU-PPT-PPPSPM.
- Peralihan: PJK eksisting menyesuaikan dalam 6 bulan sejak diundangkan, PJK baru 12 bulan (menurut FAQ OJK dari hasil pencarian, belum dibaca langsung).

### Implikasi arsitektur dan operasi
- Hubungan dengan PJP: **langsung** bila PJP adalah bank; **melalui bank** bila PJP non-bank menyuplai identifikasi/verifikasi atau memproses transaksi atas nama bank. Penyedia verifikasi untuk bank harus memenuhi syarat Pasal 22.
- Penilaian risiko: [[Manajemen risiko berbasis ISO 31000]]; retensi dan klasifikasi: [[Tata kelola data berbasis DAMA-DMBOK]].

### Yang belum terkonfirmasi
- Apakah ada perubahan POJK 8/2023 sampai Oktober 2026: tidak dicek.
- Pasal-pasal CDD/EDD, pemblokiran DTTOT, dan sanksi per pasal tidak dibaca.
- SEOJK pelaksana APU-PPT untuk bank: tidak dicek.
- Putaran 2 (2026-10-30): UU 8/2010 dibaca dari kompilasi DPR 2024 dan dicatat terpisah; ambang CDD UU (Rp100 juta) dan penatausahaan 5 tahun sejak berakhirnya hubungan usaha (Pasal 21 ayat 2 UU) konsisten dengan Pasal 63 POJK ini. Teks POJK 8/2023 tidak dibaca ulang di putaran ini.
- Peran PJP non-bank sebagai pihak pelapor menurut UU TPPU (domain BI/PPATK) di luar cakupan.

Sumber dibaca: peraturan.go.id/BPK, POJK 8/2023 teks lengkap (Pasal 2, 21-22, 62-63), diakses 2026-10-30; OJK, Abstrak POJK 8 Tahun 2023, diakses 2026-10-30.
