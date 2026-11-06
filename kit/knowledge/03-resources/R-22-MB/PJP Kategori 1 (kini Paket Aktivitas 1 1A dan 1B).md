---
node_id: reg-bi-pjp-kategori-1
node_para: resource
title: PJP Kategori 1 (kini Paket Aktivitas 1, 1A dan 1B)
type: regulation
status: aktif
source: doc
updated: 2026-10-30
verified: 2026-10-30
summary: PJP paling luas, menatausahakan Sumber Dana dan meneruskan transaksi. Istilah kategori izin 1 diganti paket aktivitas 1 (1A hanya PSP utama, 1B lainnya) sejak 31 Maret 2026. Modal awal Rp15 miliar.
part_of: [Regulasi Bank Indonesia untuk PJP]
relates: [Perbandingan PJP Kategori 1 2 dan 3, PJP Kategori 2 (kini Paket Aktivitas 2), PBI 23-6-2021 penyedia jasa pembayaran, BCP dan DR (BIA RTO-RPO strategi latihan), ISO 27001 2022 Annex A kontrol]
amends: []
supersedes: []
depends_on: [PBI 10 2025 pengaturan industri sistem pembayaran, PADG 32 2025 pengaturan industri sistem pembayaran]
---
## Inti
- **Istilah berlaku**: paket aktivitas PJP 1 (PBI 10/2025 Pasal 34 ayat 3; PADG 32/2025 Pasal 84); istilah lama kategori izin satu (PBI 23/6/PBI/2021 Pasal 12 huruf a) kini superseded.
- **Aktivitas**: penatausahaan Sumber Dana (akun pembayaran, akses Sumber Dana) dan penerusan transaksi serta perintah transfer dana digital dan nondigital.
- **Dipecah**: 1A hanya untuk PSP utama, 1B untuk PSP lainnya (PBI Pasal 35; PADG Pasal 85).
- **Badan dan modal**: Bank Umum atau LSBU berbentuk **PT**; modal disetor minimum **Rp15 miliar**; LSB min 15% saham domestik, pengendalian min 51% domestik.
- **Satu-satunya paket menatausahakan Sumber Dana**: termasuk penerbit uang elektronik, kartu kredit, ATM/debit, LKD (PADG 32/2025 Pasal 172-177).
- **Ongoing capital**: beban transaksi 4%/1%/0,1% bertingkat, +5% float bila terbitkan uang elektronik; surcharge 1,5% atau 2,5% (TIKMI).

## Detail
### Kewajiban kunci untuk penyelenggara sistem
| Kewajiban | Rujukan | Implikasi perancangan |
|---|---|---|
| Izin dari BI melalui Kantor Pusat BI (front office Departemen Jasa Perbankan, Perizinan dan Operasional Tresuri; back office Departemen Kebijakan Sistem Pembayaran) | Juknis 5.1 | Persiapkan dokumen izin terpusat |
| Manajemen risiko dan keamanan SI: kerahasiaan, integritas, nirpenyangkalan, ketersediaan; fraud detection tingkat akun, jaringan, transaksi; DC dan DRC terpisah berkapasitas sama; uji DR tahunan; audit TI dan pentest end-to-end oleh auditor eksternal terdaftar | PADG 32 Pasal 169 (1) | Bukti tahunan wajib; auditor harus terdaftar di otoritas atau SRO |
| DC/DRC setara Tier III (1A) atau Tier II (1B) sebagai persyaratan minimum pengembangan produk | Juknis 2.11.3 | Pilih fasilitas hosting sesuai paket |
| Pemrosesan transaksi dan pusat data di Indonesia; luar negeri perlu persetujuan BI | PBI 10/2025 Pasal 122 | Cloud harus punya region lokal |
| Persetujuan BI atas pengembangan; 1A yang tidak memenuhi ambang TIKMI dan 1B wajib minta persetujuan tiap pengembangan | PADG 32 Pasal 119-120 | Gerbang rilis |
| Uang elektronik: batasi data pengguna, sarana top up luas, CDD dan pusat data identifikasi transaksi | PADG 32 Pasal 172 | Terkait APU-PPT: [[PBI 10 2024 penerapan APU PPT dan PPPSPM]] |

### Riwayat dan hubungan
- Padanan lama: kategori izin satu (informasi sumber dana, payment initiation/acquiring, penatausahaan, remitansi). Tidak ada tabel konversi resmi; BI menyesuaikan izin lama menjadi paket dan memberi tahu tertulis paling lambat 31 Maret 2027 (PBI 10/2025 Pasal 176).
- Perbandingan semua paket: [[Perbandingan PJP Kategori 1 2 dan 3]]; paket tetangga [[PJP Kategori 2 (kini Paket Aktivitas 2)]].

### Implikasi arsitektur dan operasi
- Platform payment account dan e-money memerlukan DR dan kapasitas setara: [[BCP dan DR (BIA RTO-RPO strategi latihan)]], [[Metode high availability dan scaling]].
- Kontrol keamanan dan audit: [[ISO 27001 2022 Annex A kontrol]], [[Secure SDLC - keamanan dalam siklus pengembangan]]; segmentasi: [[Metode zona jaringan dan lapis gateway]].

### Yang belum terkonfirmasi
- Batas PSP utama (kapan PJP paket 1 berstatus 1A) belum dibaca; klasifikasi pertama paling lambat 1 tahun sejak 31 Maret 2026.
- Apakah PJP yang kini punya izin kategori 1 otomatis menjadi 1A atau 1B: tunggu surat BI.

Sumber dibaca: Bank Indonesia, PBI 10/2025 Pasal 34-38 dan 44, PADG 32/2025 Pasal 84-86, 102, 169, Petunjuk Teknis 1/2026 Bab V, diakses 2026-10-30.
