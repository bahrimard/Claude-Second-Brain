---
node_id: reg-bi-pjp-kategori-2
node_para: resource
title: PJP Kategori 2 (kini Paket Aktivitas 2)
type: regulation
status: aktif
source: doc
updated: 2026-10-30
verified: 2026-10-30
summary: PJP penerus transaksi (payment initiation/acquiring, termasuk perintah transfer dana) tanpa penatausahaan Sumber Dana. Istilah kategori izin 2 diganti paket aktivitas 2 sejak 31 Maret 2026. Modal awal Rp5 miliar.
part_of: [Regulasi Bank Indonesia untuk PJP]
relates: [Perbandingan PJP Kategori 1 2 dan 3, PJP Kategori 1 (kini Paket Aktivitas 1 1A dan 1B), PJP Kategori 3 (kini Paket Aktivitas 3), PBI 23-6-2021 penyedia jasa pembayaran, Sistem analis - kontrak API contract-first]
amends: []
supersedes: []
depends_on: [PBI 10 2025 pengaturan industri sistem pembayaran, PADG 32 2025 pengaturan industri sistem pembayaran]
---
## Inti
- **Istilah berlaku: paket aktivitas 2** (PBI 10/2025 Pasal 34 ayat 4; PADG 32/2025 Pasal 84 ayat 4). Istilah lama **kategori izin dua** sudah digantikan.
- **Aktivitas**: penerusan data dan perintah pembayaran (dapat disertai fasilitasi penerimaan dana) atau perintah transfer dana. Tanpa penatausahaan Sumber Dana; model campuran dikonfirmasi ke BI.
- **Badan hukum**: jalur data dan perintah wajib **PT**; jalur transfer dana boleh badan usaha berbadan hukum Indonesia lain (PBI 10/2025 Pasal 38 ayat 3-4).
- **Modal disetor minimum Rp5 miliar**; LSB min 15% saham domestik, pengendalian min 51% domestik.
- **Ongoing capital**: jalur data dan perintah 4%/1%/0,1% bertingkat (merchant aggregator atas seluruh transaksi, fasilitator 10%); transfer dana 0,1% transaksi masuk dan keluar.
- **Perizinan**: data dan perintah di Kantor Pusat BI; transfer dana di Kantor Perwakilan BI (Juknis 5.1).

## Detail
### Kewajiban kunci untuk penyelenggara sistem
| Kewajiban | Rujukan | Implikasi perancangan |
|---|---|---|
| Kewajiban manajemen risiko dan keamanan SI sama dengan paket 1 (fraud detection, DC/DRC terpisah berkapasitas sama, uji DR tahunan, audit TI dan pentest eksternal) | PADG 32 Pasal 169 (1) | Biaya kepatuhan mirip paket 1 walau modal lebih kecil |
| DC/DRC setara Tier II sebagai minimum pengembangan produk | Juknis 2.11.3 | Hosting minimal redundan daya dan pendinginan |
| Bila menyalurkan dana ke penyedia barang/jasa (disbursement): prosedur seleksi merchant, penyelesaian pembayaran, evaluasi keamanan transaksi, edukasi dan penghentian merchant bermasalah | PBI 23/6/2021 Pasal 4, 51; diteruskan sebagai kewajiban umum (verifikasi pasal setara PBI 10/2025 belum dilakukan) | Modul merchant onboarding dan monitoring |
| Persetujuan BI atas tiap pengembangan selama 3 tahun pertama | PADG 32 Pasal 119 | Gerbang rilis |
| Larangan surcharge oleh merchant ke pengguna atas biaya PJP; PJP wajib memastikan | PBI 23/6/2021 Pasal 52 | Klausul kontrak merchant; status di rezim baru belum terkonfirmasi |

### Riwayat dan hubungan
- Padanan lama: kategori izin dua (informasi Sumber Dana dan payment initiation/acquiring). Konversi resmi menunggu surat BI.
- Perbandingan: [[Perbandingan PJP Kategori 1 2 dan 3]]; peralihan naik paket lewat persetujuan pengembangan (PADG 32 Pasal 86).

### Implikasi arsitektur dan operasi
- API ke bank/sumber dana mengikuti SNAP: [[PADG 23-15-2021 standar nasional open API pembayaran (SNAP)]], [[Sistem analis - kontrak API contract-first]].
- Rekonsiliasi dan setelmen masuk penilaian TIKMI; uji alur: [[Skenario uji - normal anomaly dan abnormal flow]].
- Kontrol: [[ISO 27001 2022 Annex A kontrol]], DR: [[BCP dan DR (BIA RTO-RPO strategi latihan)]].

### Yang belum terkonfirmasi
- Cakupan "informasi Sumber Dana" (account information) di rezim baru: tampaknya tertampung di penerusan data transaksi; belum terbaca eksplisit.
- Pasal setara larangan surcharge dan kewajiban merchant di PBI 10/2025/PADG 32/2025 belum dilacak.

Sumber dibaca: Bank Indonesia, PBI 10/2025 Pasal 34-38, PADG 32/2025 Pasal 84-86, 102, 166, 169, Petunjuk Teknis 1/2026 Bab V, PBI 23/6/PBI/2021 Pasal 4, 12, 51-52, diakses 2026-10-30.
