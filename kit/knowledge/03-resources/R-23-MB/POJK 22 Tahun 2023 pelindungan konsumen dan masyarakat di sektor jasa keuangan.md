---
node_id: reg-bank-pojk-22-2023-pelindungan-konsumen
node_para: resource
title: POJK 22 Tahun 2023 tentang Pelindungan Konsumen dan Masyarakat di Sektor Jasa Keuangan
type: regulation
status: aktif
source: doc
updated: 2026-10-30
verified: 2026-10-30
summary: Pelindungan konsumen untuk PUJK termasuk bank: data konsumen, transfer lintas negara, keamanan sistem dan ketahanan siber (Pasal 24), pengaduan, denda sampai Rp15 miliar. Aktif 22 Des 2023; Pasal 99-100 dicabut 2025.
part_of: [Regulasi perbankan OJK]
relates: [POJK 21 Tahun 2023 tentang Layanan Digital oleh Bank Umum, UU 4 Tahun 2023 pengembangan dan penguatan sektor keuangan (P2SK), Rahasia bank - UU Perbankan dan POJK 44 Tahun 2024, POJK 11-POJK.03-2022 penyelenggaraan TI oleh bank umum, Privacy by design RoPA dan DPIA, Tata kelola data berbasis DAMA-DMBOK]
amends: []
supersedes: []
depends_on: [UU 4 Tahun 2023 pengembangan dan penguatan sektor keuangan (P2SK)]
---
## Inti
- **POJK 22/2023** tentang Pelindungan Konsumen dan Masyarakat di SJK, ditetapkan 20 Desember 2023, berlaku sejak diundangkan (22 Desember 2023). Teks lengkap dibaca.
- **Diubah sebagian**: POJK 38/2025 mencabut Pasal 98 ayat 1 huruf b, 99, dan 100 (pembelaan hukum oleh OJK).
- **Terikat: PUJK**, termasuk bank umum dan BPR; **PJP berlisensi BI tidak tercantum** (kewajibannya di aturan BI).
- **Data konsumen** (Pasal 19-23) dan **keamanan siber** (Pasal 24) paling relevan bagi sistem bank. Konsumen berhak salinan datanya (Pasal 19 ayat 5); persetujuan berbagi data **tidak boleh** jadi syarat layanan (Pasal 22).
- **Pengaduan**: lisan maks 5 hari kerja, tertulis maks 10 hari kerja.
- **Sanksi**: denda administratif maks Rp15 miliar; pelanggaran kerahasiaan data juga dapat dikenai sanksi menurut UU P2SK (Pasal 19 ayat 9).

## Detail
### Kewajiban kunci untuk penyelenggara sistem
| Kewajiban | Pasal | Implikasi perancangan |
|---|---|---|
| Kebijakan dan prosedur tertulis pelindungan konsumen pada desain produk, informasi, pemasaran, perjanjian, layanan, pengaduan, termasuk **mekanisme penggunaan dan penghapusan data konsumen dan penarikan persetujuan** | 8 ayat 2-3 (butir penghapusan data dari penjelasan) | Sistem punya fungsi hapus dan tarik consent |
| Laporan lewat sistem pelaporan OJK; bila sistem OJK terganggu, laporan luring/daring dengan surat pengantar direksi, **diulang lewat sistem maks 5 hari kerja** setelah pulih | 17 | Siapkan dokumen cadangan pelaporan |
| **Wajib menjaga kerahasiaan dan keamanan data konsumen**; cakupan perorangan (nama, NIK, alamat, tanggal lahir/umur, telepon, nama ibu kandung, data lain; penjelasan menyebut data keuangan pribadi termasuk simpanan dan kartu kredit) dan korporasi | 19 ayat 1-2 | Klasifikasi data konsumen sebagai kategori dilindungi |
| Pelaksanaan **mengikuti prinsip dasar pemrosesan UU PDP**; pihak kerja sama pengelola data wajib dipastikan menjaga kerahasiaan dan keamanan | 19 ayat 3-4 | Klausul pemrosesan data pada vendor |
| **Konsumen berhak salinan datanya** | 19 ayat 5 | Fitur ekspor data |
| Pertukaran data dengan pihak lain: patuhi UU PDP dan aturan OJK; boleh langsung atau lewat infrastruktur terintegrasi OJK (contoh: SLIK); dasar: **persetujuan tertulis** konsumen dan/atau kewajiban hukum | 20 | Consent tercatat per tujuan |
| **Transfer data ke luar wilayah hukum Indonesia**: data perorangan mengikuti UU PDP dan aturan OJK; data korporasi butuh negara tujuan dengan pelindungan setara atau lebih tinggi, atau instrumen mengikat (perjanjian antarnegara, aturan korporasi mengikat, standar klausul OJK), atau persetujuan konsumen | 21 | Keputusan lokasi cloud dan pemrosesan |
| **Dilarang** memberikan data konsumen ke pihak lain, memakai data konsumen yang kontraknya berakhir, memakai data calon konsumen yang ditolak atau menarik permohonan, dan **mewajibkan persetujuan berbagi data sebagai syarat layanan** | 22 | Retensi dan penghapusan setelah kontrak berakhir; consent tidak digabung |
| Dikecualikan bila ada dasar pemrosesan menurut UU PDP; wajib menjelaskan tujuan dan konsekuensi persetujuan; data dari pihak lain butuh pernyataan tertulis bahwa pihak itu memiliki consent dan konsumen diberi tahu sumbernya; consent dapat ditarik tertulis atau elektronik | 23 | Pencatatan sumber data dan fitur tarik consent |
| **Keamanan sistem informasi dan ketahanan siber**: pengamanan informasi (kerahasiaan, integritas, ketersediaan) pada aspek teknologi, SDM, proses; ketahanan siber minimal identifikasi aset-ancaman-kerentanan, pelindungan aset, deteksi insiden siber, penanggulangan dan pemulihan; didukung sistem informasi ketahanan siber; bila sektor punya aturan sendiri, ikut aturan itu | 24 | Selaras dengan POJK 11/2022 dan SEOJK 29/2022 untuk bank |
| Perancangan produk sesuai target konsumen dan terdokumentasi | 25 | Dokumentasi desain produk |
| Pengaduan lisan diselesaikan **maks 5 hari kerja**, tertulis **maks 10 hari kerja** sejak dokumen lengkap; tanggapan wajib; laporan layanan pengaduan **semesteran paling lambat tanggal 10** bulan berikutnya | 74, 75, 77, 79 | Sistem pengaduan dengan SLA dan pelaporan |
| **Penilaian sendiri** pemenuhan ketentuan pelindungan konsumen, lapor **setahun sekali paling lambat 30 September** | 85-86 | Kalender tahunan |
| Denda laporan pengaduan bank umum: Rp50 juta per laporan bila tidak lapor; Rp100 ribu per hari terlambat | 79 dan pasal sesudahnya | - |

### Riwayat dan hubungan
- Menindaklanjuti UU 4/2023 yang memperkuat OJK atas perilaku PUJK ([[UU 4 Tahun 2023 pengembangan dan penguatan sektor keuangan (P2SK)]]); penjelasan umum menyebut Pasal 226, 233, 234 UU P2SK sebagai dasar kewenangan.
- Dirujuk [[POJK 21 Tahun 2023 tentang Layanan Digital oleh Bank Umum]] (Pasal 25) dan POJK 17/2023 Pasal 95 ([[POJK 17 Tahun 2023 tentang Penerapan Tata Kelola bagi Bank Umum]]).
- Rahasia bank (data simpanan) diatur terpisah di [[Rahasia bank - UU Perbankan dan POJK 44 Tahun 2024]]; data debitur tetap dijaga menurut POJK ini dan UU PDP.
- **Pelaksana**: **SEOJK 18/SEOJK.08/2024 tentang Penilaian Sendiri terhadap Pemenuhan Ketentuan Pelindungan Konsumen dan Masyarakat di SJK** (melaksanakan Pasal 87 ayat 4 menurut hasil pencarian OJK; teks tidak terbaca). **SEOJK 24/SEOJK.03/2023 BUKAN pelaksana POJK ini**: itu Penilaian Tingkat Maturitas Digital Bank Umum, melaksanakan POJK 11/2022 (aspek pelindungan konsumen hanya satu dari delapan aspek yang dinilai).

### Implikasi arsitektur dan operasi
- Data: [[Tata kelola data berbasis DAMA-DMBOK]] (klasifikasi, retensi), [[Privacy by design RoPA dan DPIA]] (transfer lintas negara, consent).
- Hubungan dengan PJP: bank langsung terikat. PJP non-bank mitra bank: siapkan hapus dan ekspor data, consent per tujuan, lokasi pemrosesan, dan kontrol keamanan yang dapat diaudit bank (Pasal 19 ayat 4).

### Yang belum terkonfirmasi
- Pasal 26-73 (desain produk, pemasaran, perjanjian baku, jeda) dibaca sebagian saja; hanya pasal di tabel yang dirinci.
- Teks SEOJK 18/SEOJK.08/2024 tidak terbaca; tidak ditemukan SEOJK khusus bank umum untuk Pasal 19-24.
- Perubahan lain selain POJK 38/2025: tidak ditemukan, tidak dicek menyeluruh.
- Putaran 2 (2026-10-30): teks lengkap dibaca; **koreksi**: catatan lama tidak memuat Pasal 24 (ketahanan siber), mengaitkan SEOJK 24/2023 secara keliru sebagai kemungkinan pelaksana, dan menyebut status tanpa pencabutan Pasal 98-100; PJP non-bank terkonfirmasi tidak ada dalam daftar Pasal 2.

Sumber dibaca: OJK, POJK 22 Tahun 2023 teks lengkap dan penjelasan; OJK, Abstrak POJK 38/2025 Gugatan oleh OJK untuk Pelindungan Konsumen; diakses 2026-10-30; pencarian OJK untuk SEOJK 18/SEOJK.08/2024 dan SEOJK 24/SEOJK.03/2023 (hanya halaman, bukan teks).
