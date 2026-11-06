---
node_id: hub-reg-bi-pjp
node_para: resource
title: Hub Regulasi Bank Indonesia untuk Penyedia Jasa Pembayaran (PJP)
type: regulation
status: aktif
source: asumsi
updated: 2026-11-04
verified: 2026-10-30
hub: ya
summary: Peta regulasi BI untuk PJP Kategori 1/2/3 (kini paket aktivitas 1/2/3) per Oktober 2026: induk PBI 10/2025, KKS, SNAP, APU-PPT, konsumen, QRIS/BI-FAST. Ada celah dan status yang belum terkonfirmasi.
part_of: []
relates: [Arsitektur IT, ISO 27001, Tata kelola risiko data dan privasi, Operasi dan perbaikan berkelanjutan, Rekayasa sistem]
amends: []
supersedes: []
depends_on: []
---
## Inti
- **Ringkasan untuk perancang, bukan nasihat hukum**; rujuk teks resmi BI sebelum keputusan hukum atau audit.
- **Temuan terpenting**: "Kategori izin 1/2/3" (PBI 23/6/PBI/2021) sudah **digantikan** sejak 31 Maret 2026 oleh paket aktivitas PJP 1 (1A, 1B), 2, 3 (PBI 10/2025 dan PADG 32/2025). PBI 23/6/2021 tidak dicabut tegas, berlaku sisa (Pasal 184 PBI 10/2025).
- Cara memakai: mulai dari [[Perbandingan PJP Kategori 1 2 dan 3]], lalu catatan paket, lalu induknya. Untuk sistem: KKS, SNAP, APU-PPT, konsumen.
- **Tidak semua kewajiban berlaku bagi semua paket**: modal, beban teknis, produk khusus, dan batas Bank Umum atau BPR untuk paket 3 berbeda.
- **Aturan BI berubah cepat** (PADG 29/2026 berlaku 25 September, PADG 30/2026 28 September, PADG 32/2026 30 September 2026): cek ulang sebelum mengandalkan angka.

## Detail
### Anggota hub
| id | Peraturan | Status | Satu baris isi |
|---|---|---|---|
| [[PBI 10 2025 pengaturan industri sistem pembayaran]] | PBI 10/2025 Pengaturan Industri SP | aktif | Induk baru, paket aktivitas, TIKMI, SBP/RBSP, berlaku 31 Maret 2026 |
| [[PADG 32 2025 pengaturan industri sistem pembayaran]] | PADG 32/2025 | aktif | Modal, ongoing capital, risiko per paket, pelaporan, denda |
| [[Juknis BI 1 2026 implementasi ketentuan industri sistem pembayaran]] | Juknis BI 1/2026 | aktif | Tata cara TIKMI, izin, pengembangan, ongoing capital, tier DC |
| [[PJP Kategori 1 (kini Paket Aktivitas 1 1A dan 1B)]] | Paket 1/1A/1B (kategori 1) | aktif | Penatausahaan Sumber Dana plus penerusan transaksi, Rp15 miliar |
| [[PJP Kategori 2 (kini Paket Aktivitas 2)]] | Paket 2 (kategori 2) | aktif | Penerusan transaksi tanpa penatausahaan, Rp5 miliar |
| [[PJP Kategori 3 (kini Paket Aktivitas 3)]] | Paket 3 (kategori 3) | aktif | Transfer dana nondigital (remitansi), Rp500 juta/Rp1 miliar |
| [[Perbandingan PJP Kategori 1 2 dan 3]] | Tabel pembanding | aktif | Perbandingan paket dan padanan lama |
| [[PBI 23-6-2021 penyedia jasa pembayaran]] | PBI 23/6/PBI/2021 PJP | aktif terbatas (berlaku sepanjang tidak bertentangan, Pasal 184 PBI 10/2025) | Kategori izin dan PSPS/PSPK/PSPU lama |
| [[Dana float uang elektronik PJP]] | PADG 32/2025 Pasal 21 sampai 24 dan 30 (pendahulu PBI 23/6/2021 Pasal 162 sampai 166); PBI 10/2025 Pasal 161 dan 164 | aktif (verified 2026-11-04) | Dana float uang elektronik: titipan pengguna, penempatan min 30% kas atau giro bank KBMI 4 dan maks 70% SBN atau BI, rekening terpisah dari operasional; BUKU 4 diganti KBMI 4 |
| [[PBI 2 2024 dan PADG 24 2024 keamanan sistem informasi dan ketahanan siber]] | PBI 2/2024, PADG 24/2024, PADG 29/2026 | aktif | KKS: siber, notifikasi insiden 1 jam, laporan 3 hari kalender; mengikat PJP menurut definisi PBI PJP |
| [[PADG 23-15-2021 standar nasional open API pembayaran (SNAP)]] | PADG 23/15/PADG/2021 SNAP | aktif (PDF PADG tidak dibuka) | Standar nasional Open API pembayaran |
| [[Standar teknis dan keamanan SNAP versi 1.0.2]] | Standar Teknis dan Keamanan SNAP v1.0.2 (Sept 2024) | aktif (dari portal developer) | Header, signature, token, TLS 1.3 saja sejak 30 Juni 2026; timeout/SLA tidak ditemukan |
| [[PBI 23-11-2021 standar nasional sistem pembayaran]] | PBI 23/11/2021 Standar Nasional SP | aktif (berlaku terbatas, Pasal 184 PBI 10/2025) | Induk SNAP dan standar sistem pembayaran |
| [[UU 3 2011 tentang transfer dana]] | UU 3/2011 Transfer Dana | aktif | Tanggung jawab, kerahasiaan, pencatatan, sanksi penyelenggara |
| [[PBI 6 2026 pelindungan konsumen Bank Indonesia]] | PBI 6/2026 Pelindungan Konsumen | aktif | Mencabut PBI 3/2023 (Pasal 126); 7 prinsip |
| [[PADG 32 2026 tata cara pelindungan konsumen Bank Indonesia]] | PADG 32/2026 | aktif | Pelaksana PBI 6/2026, 30 September 2026 |
| [[PBI 3 2023 pelindungan konsumen Bank Indonesia (dicabut PBI 6 2026)]] | PBI 3/2023 | superseded | Dicabut PBI 6/2026; hanya untuk riwayat |
| [[PBI 10 2024 penerapan APU PPT dan PPPSPM]] | PBI 10/2024 | aktif | APU-PPT-PPSPM bagi PJP non-bank saja (Pasal 4); mencabut PBI 19/10/2017 (Pasal 68) |
| [[QRIS - PADG 21-18-2019 standar nasional QR Code pembayaran]] | Ketentuan QRIS | aktif | Wajib untuk transaksi QR; batas per transaksi menurut halaman BI |
| [[BI-FAST - PADG 17 2023 penyelenggaraan BI-Fast Payment]] | BI-FAST | aktif | Dasar aturan dan kewajiban peserta |
| [[QRIS dan BI-FAST sebagai infrastruktur BI (penunjuk)]] | Penunjuk QRIS dan BI-FAST | aktif | Catatan ringkas yang menunjuk ke dua catatan di atas |

### Dasar hukum yang menjadi induk (tidak dibaca penuh)
- UU 23/1999 tentang Bank Indonesia sebagaimana diubah terakhir dengan UU 4/2023 (P2SK) disebut sebagai dasar mengingat PBI 10/2025; FAQ BI PADG 30/2026 menyebut perubahan lagi lewat UU 4/2026. Isi UU tidak dibaca.
- UU 3/2011 tentang Transfer Dana (LN 2011/39, TLN 5204) disebut sebagai dasar mengingat PBI 10/2025; PBI 10/2025 Pasal 10 ayat 6 menyatakan penerusan perintah transfer dana mengikuti UU tsb. Isi UU tidak dibaca (belum terkonfirmasi).
- Pengawasan: berbasis risiko dan/atau kepatuhan, tidak langsung dan langsung (PBI 23/6/2021 Pasal 227-231 sebagai pola; dilanjutkan BAB XI PBI 10/2025).

### Riwayat dan hubungan
- Dibaca bersama hub metode: [[Arsitektur IT]], [[ISO 27001]], [[Tata kelola risiko data dan privasi]], [[Operasi dan perbaikan berkelanjutan]], [[Rekayasa sistem]]; peta keahlian: `knowledge/_panduan/Peta skillset.md`.

### Implikasi arsitektur dan operasi
- Pusat data dan DRC di Indonesia, uji DR tahunan: [[BCP dan DR (BIA RTO-RPO strategi latihan)]], [[Metode high availability dan scaling]], [[Metode zona jaringan dan lapis gateway]].
- Telemetri TIKMI dan pelaporan insiden: [[SRE dan observabilitas (SLI SLO alert postmortem)]]; siklus pengembangan aman dan audit: [[Secure SDLC - keamanan dalam siklus pengembangan]], [[ISO 27001 2022 Annex A kontrol]].
- Kontrak API dan uji: [[Sistem analis - kontrak API contract-first]], [[Skenario uji - normal anomaly dan abnormal flow]]; privasi dan data: [[Privacy by design RoPA dan DPIA]], [[Tata kelola data berbasis DAMA-DMBOK]]; risiko: [[Manajemen risiko berbasis ISO 31000]]; arsip data: [[Metode arsip rotasi dan siklus hidup data]]; ITSM: [[Praktik ITIL 4 kunci untuk operasi]].

### Celah dan yang belum terkonfirmasi
- **Ambang TIKMI dan kriteria angka PSP utama tidak dipublikasikan**: tidak ada angka untuk dikutip.
- **SNAP**: nilai timeout, retry, dan SLA tidak ada di halaman yang dibaca; masa berlaku token B2B2C (portal menyebut 15 hari) bertentangan dengan 900 detik untuk token B2B; PDF standar SNAP dan PDF PADG 23/15/2021 tidak dibuka.
- **QRIS dan BI-FAST**: instrumen batas QRIS Rp10 juta per transaksi tampaknya PADG 24/1/PADG/2022 (berlaku 1 Maret 2022; dari laman BI dan FAQ, teks PADG belum dibaca); PADG 3/2026 (BI-FAST) berupa pindaian tak terbaca; PADG 1/2025 dan 14/2025 tidak dibuka; ketentuan SKNBI/BI-RTGS bagi PJP tidak dibaca.
- **PBI 6/2026**: tanggal pengundangan kosong di teks (sumber sekunder menyebut 30 Juni 2026); hubungan 8 prinsip PBI 10/2025 Pasal 136 dengan 7 prinsip PBI 6/2026 perlu telaah legal.
- **Tanggal TIKMI pertama**: Juknis menulis 31 Maret 2027, PADG Pasal 236 menulis 1 April 2027; belum jelas mana yang dipakai.
- **PADG QRIS 2019**: apakah masih berlaku di bawah Pasal 184 PBI 10/2025 perlu telaah legal.
- **Pertanyaan APU/KKS untuk bank umum yang menjadi PSP**: PBI 10/2024 hanya PJP non-bank; rezim APU bank ada di OJK (lihat Regulasi perbankan OJK); subjek KKS adalah kesimpulan dari definisi, bukan pasal eksplisit.
- Benturan retensi 5 tahun (PBI 10/2024 Pasal 48) dengan UU PDP: perlu keputusan compliance/legal.
- Konversi izin lama ke paket baru: menunggu surat BI (paling lambat 31 Maret 2027).
- PADG 30/2026 (perizinan terpadu, berlaku 28 September 2026) berbeda dengan PADG 32/2025 soal jeda ajukan ulang setelah penolakan (20 vs 180 hari kerja); belum jelas mana berlaku bagi PJP.
- **Dana float uang elektronik** (2026-11-04): dibaca dari teks resmi PBI 23/6/2021, PBI 10/2025, dan PADG 32/2025 ([[Dana float uang elektronik PJP]]); aturan kini ada di PADG 32/2025 Pasal 21 sampai 24 dan 30. Pencarian 2026-11-04 (daftar 10 peraturan BI terbaru, halaman PADG 27, 29, 30/2026, pencarian web) tidak menemukan perubahan komposisi sejak 31 Maret 2026 (cakupan terbatas; daftar halaman berikutnya tidak bisa dibuka). Petunjuk Teknis 1/JUKNIS/EKSTERNAL/DKSP/2026 (31 Maret 2026) dibaca penuh: tidak mengubah komposisi, tetapi meminta prosedur monitoring float dan metode mark to market bila float di surat berharga, dan ketentuan setara untuk aktivitas selain uang elektronik belum ditemukan.
- Tidak dicakup: UU PDP dan APU-PPT OJK untuk PJP berbentuk bank (domain lain); pengaruh UU 4/2023 dan UU 4/2026 serta KUHP baru terhadap UU 3/2011 tidak diperiksa; ambang CDD dan aturan DTTOT tidak dirinci; kartu kredit/APMK dan LKD secara rinci.

Sumber dibaca: Bank Indonesia, PBI 10/2025, PADG 32/2025, Petunjuk Teknis 1/JUKNIS/EKSTERNAL/DKSP/2026, FAQ PADG 24/2024, 28/2025, 30/2026, 32/2025; peraturan.go.id PBI 23/6/PBI/2021; halaman BI PBI 2/2024, PBI 3/2023, PBI 10/2024, PADG 23/15/2021, PADG 29/2026, PADG 32/2026; diakses 2026-10-30.
