---
node_id: reg-bi-qris-bi-fast-infrastruktur
node_para: resource
title: QRIS dan BI-FAST sebagai infrastruktur BI (catatan ringkas penunjuk)
type: regulation
status: aktif
source: doc
updated: 2026-10-30
verified: 2026-10-30
summary: Penunjuk ringkas ke catatan QRIS (PADG 21/18/2019, terakhir diubah PADG 3/2025) dan BI-FAST (PADG 17/2023, diubah 3 kali), plus kerangka PBI 10/2025 Pasal 49-50, 77, 180.
part_of: [Regulasi Bank Indonesia untuk PJP]
relates: [QRIS - PADG 21-18-2019 standar nasional QR Code pembayaran, BI-FAST - PADG 17 2023 penyelenggaraan BI-Fast Payment, PBI 10 2025 pengaturan industri sistem pembayaran, PADG 23-15-2021 standar nasional open API pembayaran (SNAP), Sistem analis - kontrak API contract-first, BCP dan DR (BIA RTO-RPO strategi latihan)]
amends: []
supersedes: []
depends_on: []
---
## Inti
- Catatan ini penunjuk. Baca [[QRIS - PADG 21-18-2019 standar nasional QR Code pembayaran]] dan [[BI-FAST - PADG 17 2023 penyelenggaraan BI-Fast Payment]].
- **QRIS wajib** pada setiap transaksi pembayaran berbasis QR (PADG 21/18/2019, terakhir diubah PADG 3/2025). Kewajiban jatuh pada siapa pun yang memproses QR; PJP front end dan switching perlu persetujuan BI (**koreksi** versi awal catatan ini).
- **BI-FAST**: dasar PADG 17/2023, diubah beberapa kali. Pilihan bisnis dengan persetujuan BI, bukan kewajiban semua PJP.
- **Kerangka PBI 10/2025**: BI-FAST, BI-RTGS, SKNBI diselenggarakan BI (Pasal 49 ayat 2); akses kepesertaan menurut klasifikasi PSP dengan persetujuan BI (Pasal 77).
- **Standar nasional** (QRIS, SNAP): BI menetapkan kebijakan penerapan; PJP, PIP, dan Peserta wajib patuh (PBI 10/2025 Pasal 123-132).

## Detail
### Kewajiban kunci untuk penyelenggara sistem
| Topik | Rujukan | Catatan |
|---|---|---|
| Kepesertaan infrastruktur BI mengikuti klasifikasi PSP dan TIKMI | PBI 10/2025 Pasal 77-78 | Hasil TIKMI dan klasifikasi PSP dapat memengaruhi akses |
| QRIS | [[QRIS - PADG 21-18-2019 standar nasional QR Code pembayaran]] | Persetujuan BI, MDR, batas nominal |
| BI-FAST | [[BI-FAST - PADG 17 2023 penyelenggaraan BI-Fast Payment]] | Peserta langsung atau tidak langsung, laporan, sanksi |

### Riwayat dan hubungan
- Versi awal catatan ini (putaran 1) menyebut batas QRIS Rp5 juta dari PADG 23/8/2021; halaman QRIS BI sekarang menyebut Rp10 juta (lihat [[QRIS - PADG 21-18-2019 standar nasional QR Code pembayaran]]).
- SNAP: [[PADG 23-15-2021 standar nasional open API pembayaran (SNAP)]].

### Implikasi arsitektur dan operasi
- Ketersediaan tinggi dan DR untuk jalur real time: [[BCP dan DR (BIA RTO-RPO strategi latihan)]]; kontrak API dan uji: [[Sistem analis - kontrak API contract-first]].

### Yang belum terkonfirmasi
- Ketentuan SKNBI dan BI-RTGS bagi PJP non-bank tidak dikaji.
- Lihat daftar celah di [[QRIS - PADG 21-18-2019 standar nasional QR Code pembayaran]] dan [[BI-FAST - PADG 17 2023 penyelenggaraan BI-Fast Payment]] (teks perubahan BI-FAST belum dibaca).
- Putaran 2 (2026-10-30): memecah menjadi dua catatan, memverifikasi Pasal 49-50, 77, 180 PBI 10/2025 dan rantai perubahan QRIS dari teks primer.

Sumber dibaca: Bank Indonesia, PBI 10/2025 Pasal 49-50, 77, 123-132, 180; PADG 32/2025 Pasal 200; PADG 3/2025; PADG 17/2023, diakses 2026-10-30.
