---
node_id: reg-bi-pbi-10-2024-apu-ppt-pppspm
node_para: resource
title: PBI 10/2024 tentang Penerapan APU, PPT, dan PPPSPM bagi Pihak yang Diatur dan Diawasi BI
type: regulation
status: aktif
source: doc
updated: 2026-10-30
verified: 2026-10-30
summary: APU-PPT-PPPSPM bagi PJP non-bank, KUPVA bukan bank, pihak lain non-bank: CDD/EDD, BO, DTTOT, laporan. Berlaku akhir 2024; mencabut PBI 19/10/2017 (Pasal 68). Bank tidak termasuk subjek PBI ini.
part_of: [Regulasi Bank Indonesia untuk PJP]
relates: [PADG 32 2025 pengaturan industri sistem pembayaran, PJP Kategori 1 (kini Paket Aktivitas 1 1A dan 1B), PJP Kategori 3 (kini Paket Aktivitas 3), Tata kelola data berbasis DAMA-DMBOK, Privacy by design RoPA dan DPIA]
amends: []
supersedes: []
depends_on: []
---
## Inti
- **PBI 10/2024** tentang APU-PPT-PPPSPM bagi pihak yang diatur BI, **ditetapkan 30 Desember 2024** (Pasal 69).
- **Mencabut PBI 19/10/2017** (Pasal 68); superseded, jangan dipakai.
- **Terikat** (Pasal 4): PJP **selain bank**, KUPVA bukan bank, dan pihak non-bank berizin BI. **Bank tidak termasuk**; rezim bank (OJK) tidak dikaji.
- **Kewajiban kunci**: CDD dan EDD, beneficial owner, pemblokiran DTTOT/DPPSPM, retensi 5 tahun, laporan ke BI dan PPATK (Pasal 15-61).
- **Sanksi**: teguran hingga pencabutan izin; denda maks 10% modal disetor (Pasal 14).
- **Transisi** (Pasal 66-67): penyesuaian paling lambat 6 bulan (KUPVA 1 tahun). Tenggat sudah lewat; anggap berlaku penuh.

## Detail
### Kewajiban kunci untuk penyelenggara sistem
| Kewajiban | Pasal | Implikasi perancangan |
|---|---|---|
| CDD saat hubungan usaha dimulai dan pada kondisi pemicu; EDD untuk risiko tinggi; CDD sederhana hanya bagi risiko rendah dengan kebijakan memadai | 15-17, 31-34 | eKYC, penilaian risiko pelanggan, tingkat verifikasi bertahap |
| Identifikasi dan verifikasi beneficial owner, termasuk korporasi | 25-27 | Data struktur kepemilikan merchant dan pengguna korporasi |
| Transfer dana: pengirim asal mengirim informasi pengirim dan penerima; penerus memastikan kelengkapan dan memutuskan teruskan, tunda, atau tolak | 42-43 | Pesan transfer membawa data pihak; aturan tolak bila tidak lengkap |
| Pencocokan DTTOT/DPPSPM dan tindak lanjut (pemblokiran) | 47 | Screening real time dan kemampuan freeze tanpa notifikasi nasabah |
| Penatausahaan dokumen: data pengguna jasa paling singkat 5 tahun sejak hubungan usaha berakhir atau sejak ditemukan ketidaksesuaian; transaksi keuangan sesuai UU dokumen perusahaan dan UU pelindungan data pribadi | 48 | Kebijakan retensi dan hapus; benturan dengan UU PDP perlu diselaraskan |
| Anti tipping-off dan kerahasiaan laporan transaksi mencurigakan | 52 | Pemisahan akses kasus dan log akses |
| Laporan berkala dan insidental ke BI; LTKM, tunai, transfer dana lintas negara ke PPATK | 60-61 | Jadwal dan alur pelaporan |
| Penilaian risiko produk, distribusi, teknologi baru sebelum rilis; penilaian kerja sama | 54-56 | Gerbang risiko APU-PPT di SDLC |
| Uang elektronik: pencatatan identitas dan pusat data transaksi sesuai prinsip APU-PPT | PADG 32/2025 Pasal 172 ayat 3 | Hanya bagi penerbit uang elektronik |

### Riwayat dan hubungan
- **Mencabut** PBI 19/10/PBI/2017 (Pasal 68); landasan UU 4/2023 Pasal 12 ayat 3 (BI mengatur pengendalian TPPU dan TPPT) dan rekomendasi FATF, dengan tambahan cakupan pendanaan proliferasi (PPPSPM).
- Terkait kategori yang melakukan penatausahaan, penerusan transaksi, remitansi: [[PJP Kategori 1 (kini Paket Aktivitas 1 1A dan 1B)]], [[PJP Kategori 3 (kini Paket Aktivitas 3)]].

### Implikasi arsitektur dan operasi
- Data sensitif dan retensi: [[Tata kelola data berbasis DAMA-DMBOK]], [[Privacy by design RoPA dan DPIA]].
- Kontrol akses dan log: [[ISO 27001 2022 Annex A kontrol]]; pemantauan transaksi: [[SRE dan observabilitas (SLI SLO alert postmortem)]].

### Yang belum terkonfirmasi
- Rincian ambang CDD (mis. nilai tunai atau transfer yang memicu CDD, batas Rp100 juta pada pengguna sekali pakai), jangka waktu pemblokiran DTTOT, dan isi laporan berkala (Pasal 60) tidak dirinci di sini; baca pasal terkait sebelum implementasi.
- Tanggal pengundangan pasti dan nomor Lembaran Negara tidak terbaca di naskah.
- Rezim APU-PPT bank (OJK), UU TPPU, dan peran PPATK tidak dikaji; apakah bank yang menyediakan jasa pembayaran punya kewajiban tambahan dari BI tidak dibahas di PBI ini.
- Putaran 2 (2026-10-30): membaca teks resmi PBI 10/2024; status PBI 19/10/2017 terjawab (dicabut, Pasal 68); subjek yang terikat terjawab (Pasal 4).

Sumber dibaca: Bank Indonesia, PBI 10/2024 teks lengkap dan penjelasan, diakses 2026-10-30; halaman BI PBI 10/2024, diakses 2026-10-30; hasil pencarian tentang PBI 19/10/PBI/2017, diakses 2026-10-30.
