---
node_id: reg-bi-padg-23-15-2021-snap
node_para: resource
title: PADG 23/15/PADG/2021 tentang Standar Nasional Open API Pembayaran (SNAP)
type: regulation
status: aktif
source: doc
updated: 2026-10-30
verified: 2026-10-30
summary: Dasar SNAP, standar nasional Open API pembayaran, wajib bagi penyedia layanan dan PJP pengguna; berlaku, tanpa perubahan tercatat. Pengelolaan di ASPI sejak 1 September 2023; standar teknis versi 1.0.2 (Sep 2024).
part_of: [Regulasi Bank Indonesia untuk PJP]
relates: [Standar teknis dan keamanan SNAP versi 1.0.2, PBI 23-11-2021 standar nasional sistem pembayaran, PBI 10 2025 pengaturan industri sistem pembayaran, QRIS dan BI-FAST sebagai infrastruktur BI (penunjuk), Sistem analis - kontrak API contract-first]
amends: []
supersedes: []
depends_on: [PBI 23-11-2021 standar nasional sistem pembayaran]
---
## Inti
- **PADG 23/15/PADG/2021 (SNAP)**, BI, ditetapkan 16 Agustus 2021 (tercantum di halaman BI). Pelaksana [[PBI 23-11-2021 standar nasional sistem pembayaran]].
- **Status aktif**, tanpa perubahan tercatat. PBI 10/2025 Pasal 184 membiarkan PBI 23/11/2021 berlaku sepanjang tidak bertentangan.
- **Wajib bagi** penyedia layanan dan PJP pengguna; penyedia layanan memastikan mitra non-PJP patuh dan wajib memperoleh persetujuan konsumen sebelum akses data.
- **Standar teknis terkini** versi 1.0.2 (September 2024): [[Standar teknis dan keamanan SNAP versi 1.0.2]].
- **Pengelolaan** dialihkan ke ASPI per 1 September 2023; evaluasi tiap 2 tahun atau sewaktu-waktu.
- **Sanksi garis besar**: teguran, penghentian sebagian atau seluruh kegiatan, dan pencabutan izin PJP.

## Detail
### Kewajiban kunci untuk penyelenggara sistem
| Kewajiban | Rujukan | Implikasi perancangan |
|---|---|---|
| Menerapkan SNAP pada API yang disediakan/dipakai antar-PJP dan dengan bank | Halaman BI PADG SNAP | Kontrak API mengikuti spesifikasi SNAP, bukan format sendiri |
| Persetujuan konsumen sebelum akses data (consent) | idem | Alur consent dan pencatatannya; token B2B2C memakai kode otorisasi hasil persetujuan |
| Penyedia layanan memastikan mitra non-PJP patuh SNAP | idem | Klausul dan onboarding mitra |
| Masa transisi lampau: calon penyedia layanan 30 Juni 2022 atau 31 Desember 2022, integrasi pengguna 30 Juni 2024, UMKM dan nirlaba 30 Juni 2025 | idem | Tenggat sudah lewat; anggap wajib penuh |
| Verifikasi penerapan lewat penelitian dokumen dan uji di Developer Site; evaluasi tiap 2 tahun | idem; portal ASPI | Siapkan bukti kesesuaian dan hasil uji fungsional |

### Riwayat dan hubungan
- Induk: [[PBI 23-11-2021 standar nasional sistem pembayaran]] (BI menetapkan dan mengelola standar nasional; PJP dan PIP wajib patuh; Pasal 4, 15). Kerangka standar di rezim baru: [[PBI 10 2025 pengaturan industri sistem pembayaran]] Pasal 123-132.
- Serumpun dengan QRIS: [[QRIS dan BI-FAST sebagai infrastruktur BI (penunjuk)]].

### Implikasi arsitektur dan operasi
- Kontrak API, versi, error code: [[Sistem analis - kontrak API contract-first]]; uji alur dan verifikasi: [[Skenario uji - normal anomaly dan abnormal flow]].
- Keamanan API dan SDLC: [[Secure SDLC - keamanan dalam siklus pengembangan]]; zona gateway dan segmentasi: [[Metode zona jaringan dan lapis gateway]]; kontrol: [[ISO 27001 2022 Annex A kontrol]].

### Yang belum terkonfirmasi
- Teks PDF PADG 23/15/2021 tidak dibaca; isi PADG di atas dari halaman BI, termasuk tanggal penetapan 16 Agustus 2021 (dikonfirmasi pada 2026-11-06, lihat bagian verifikasi terakhir).
- Keputusan BI penugasan ASPI sebagai pengelola tidak dibaca; pengalihan 1 September 2023 dari halaman BI.
- Detail teknis (timeout, retry, SLA) tidak ada di halaman yang dibaca; lihat butir terbuka di [[Standar teknis dan keamanan SNAP versi 1.0.2]].
- Putaran 2 (2026-10-30): membaca PBI 23/11/2021 (teks resmi), versi standar teknis terkini dari Developer Site, dan memeriksa ada tidaknya perubahan PADG. Dugaan lama tentang token B2B asimetris dan signature simetris per transaksi dengan header timestamp, signature, partner id, external id ternyata sesuai dengan halaman portal.

Sumber dibaca: Bank Indonesia, halaman PADG 23/15/PADG/2021 dan halaman SNAP, diakses 2026-10-30; ASPI, SNAP Developer Site (halaman Info dan Keamanan), diakses 2026-10-30; PBI 23/11/PBI/2021 batang tubuh; PBI 10/2025 Pasal 123-132 dan 184.

## Verifikasi (2026-11-06): pembaruan lanjutan
Pembaruan (2026-11-06): halaman BI menyebut PADG 23/15/PADG/2021 ditetapkan 16 Agustus 2021, status Berlaku. Pengalihan pengelolaan SNAP ke ASPI sebagai SRO per 1 September 2023 masih dari pemberitaan, belum dari teks keputusan BI.
