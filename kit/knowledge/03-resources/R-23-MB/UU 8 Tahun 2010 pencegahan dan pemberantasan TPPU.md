---
node_id: reg-bank-uu-8-2010-tppu
node_para: resource
title: UU 8 Tahun 2010 tentang Pencegahan dan Pemberantasan Tindak Pidana Pencucian Uang (TPPU)
type: regulation
status: aktif
source: doc
updated: 2026-10-30
verified: 2026-10-30
summary: Undang-undang induk APU: bank wajib prinsip mengenali pengguna jasa, lapor TKM 3 hari kerja, tunai Rp500 juta dan transfer luar negeri 14 hari kerja, simpan dokumen 5 tahun. Dasar POJK 8/2023.
part_of: [Regulasi perbankan OJK]
relates: [POJK 8 Tahun 2023 program APU PPT dan PPPSPM di sektor jasa keuangan, Rahasia bank - UU Perbankan dan POJK 44 Tahun 2024, POJK 17 Tahun 2023 tentang Penerapan Tata Kelola bagi Bank Umum, Tata kelola data berbasis DAMA-DMBOK, Metode arsip rotasi dan siklus hidup data]
amends: []
supersedes: []
depends_on: []
---
## Inti
- **UU 8/2010 TPPU**, mencabut UU 15/2002 jo UU 25/2003. Teks dari kompilasi DPR 2024; pasal pencegahan (Bab IV) tidak terlihat berubah.
- **Yang terikat: Pihak Pelapor** (Pasal 17), termasuk bank, perusahaan efek, kartu, **e-money dan e-wallet**, dan **pengiriman uang**. PJP berlisensi BI dengan layanan itu adalah Pihak Pelapor langsung.
- **Kewajiban bank**: prinsip mengenali pengguna jasa; tolak transaksi bila identitas tidak lengkap; simpan dokumen **paling singkat 5 tahun** sejak hubungan usaha berakhir; lapor PPATK; jaga kerahasiaan (tipping off).
- **Sanksi**: administratif oleh lembaga pengawas (bank: OJK). Tipping off pidana maks 5 tahun dan denda Rp1 miliar (Pasal 12).

## Detail
### Kewajiban kunci untuk penyelenggara sistem
| Kewajiban | Pasal | Implikasi perancangan |
|---|---|---|
| Lembaga pengawas menetapkan prinsip mengenali pengguna jasa; Pihak Pelapor wajib menerapkannya; minimal identifikasi, verifikasi, pemantauan transaksi | 18 ayat 1, 2, 5 | Tiga fungsi terpisah di sistem: onboarding, verifikasi, monitoring |
| CDD dilakukan saat: memulai hubungan usaha; transaksi keuangan minimal **Rp100 juta** atau setara; transaksi mencurigakan terkait TPPU/pendanaan terorisme; meragukan informasi pengguna jasa | 18 ayat 3 | Pemicu CDD ulang berbasis nilai dan kecurigaan |
| Pengguna jasa wajib memberi identitas, sumber dana, tujuan transaksi, berikut dokumen; bila untuk pihak lain, data pihak itu juga | 19 | Formulir dan atribut sumber dana/tujuan |
| Pihak Pelapor wajib tahu apakah bertindak untuk diri sendiri atau pihak lain (pemilik manfaat); **wajib menolak transaksi** bila identitas/dokumen tidak lengkap | 20 | Blokir transaksi otomatis bila CDD tidak lengkap |
| **Simpan catatan dan dokumen identitas paling singkat 5 tahun sejak hubungan usaha berakhir** | 21 ayat 2 | Retensi minimal; atur penghapusan data PDP setelahnya |
| Penyedia jasa keuangan wajib **memutus hubungan usaha** bila pengguna menolak CDD atau informasi diragukan, dan lapor ke PPATK sebagai TKM | 22 | Alur pemutusan plus pelaporan |
| Lapor ke PPATK: **TKM**; **transaksi tunai minimal Rp500 juta** (satu atau beberapa transaksi dalam 1 hari kerja); **transfer dana dari dan ke luar negeri** (ambang diatur Peraturan Kepala PPATK) | 23 ayat 1-3 | Aturan pelaporan tiga jenis |
| Transaksi tunai dikecualikan: dengan pemerintah dan bank sentral, gaji atau pensiun, lainnya ditetapkan PPATK; **daftar transaksi dikecualikan wajib dibuat dan disimpan** | 23 ayat 4, 24 | Tabel pengecualian dapat diaudit |
| Tenggat: **TKM sesegera mungkin paling lama 3 hari kerja** setelah unsur mencurigakan diketahui; tunai dan transfer luar negeri **paling lama 14 hari kerja** sejak transaksi | 25 | Alert TKM harus cepat diproses |
| **Penundaan transaksi** paling lama 5 hari kerja (dugaan hasil tindak pidana, rekening penampung, dokumen palsu); berita acara; **lapor ke PPATK dalam 24 jam**; hari kelima putuskan lanjut atau tolak | 26 | Fitur hold transaksi dengan jam laporan |
| Pelaporan dikecualikan dari kerahasiaan Pihak Pelapor; pelapor tidak dapat dituntut kecuali ada penyalahgunaan wewenang | 28-29 | Dasar hukum membuka data ke PPATK |
| Dilarang memberitahu pengguna jasa atau pihak lain tentang TKM yang disusun atau disampaikan (kecuali ke lembaga pengawas) | 12 | Pembatasan akses ke kasus TKM |

### Riwayat dan hubungan
- Aturan pelaksana sektor bank: [[POJK 8 Tahun 2023 program APU PPT dan PPPSPM di sektor jasa keuangan]] (CDD, retensi 5 tahun, PPPSPM). Ambang CDD UU (Rp100 juta) dan tunai (Rp500 juta) dapat disesuaikan peraturan lebih rendah; ambang transfer luar negeri diatur Peraturan Kepala PPATK (tidak dibaca).
- Rahasia bank tidak menghalangi pelaporan: Pasal 28 UU ini; lihat [[Rahasia bank - UU Perbankan dan POJK 44 Tahun 2024]].
- POJK 17/2023 Pasal 86 mewajibkan bank menerapkan program APU-PPT-PPPSPM ([[POJK 17 Tahun 2023 tentang Penerapan Tata Kelola bagi Bank Umum]]).

### Implikasi arsitektur dan operasi
- Retensi 5 tahun sejak berakhirnya hubungan usaha menentukan arsip: [[Metode arsip rotasi dan siklus hidup data]], [[Tata kelola data berbasis DAMA-DMBOK]].
- Hubungan dengan PJP: **langsung** bila PJP termasuk jenis di Pasal 17 ayat 1 huruf a (e-money, e-wallet, kartu, remitansi); aturan BI untuk PJP ada di folder lain.

### Yang belum terkonfirmasi
- Pasal pidana mana yang diubah UU 1/2023 (KUHP) dan sejak kapan: hanya judul kompilasi dan kolom perbandingan terlihat, tidak dibaca per pasal.
- Isi PP 43/2015 jo PP 61/2021 dan Peraturan Kepala PPATK tentang ambang transfer luar negeri: tidak dibaca.
- Penyesuaian ambang tunai atau CDD oleh PPATK setelah 2010: tidak dicek.
- Putaran 2 (2026-10-30): pasal 12, 17-30 dibaca dari kompilasi DPR 2024; angka Pasal 3-9 dari ringkasan teks JDIH Kemenkeu, bukan dibaca langsung.

Sumber dibaca: DPR RI Badan Keahlian (Puspanlakuu), Kompilasi UU 8/2010 TPPU, 2024; JDIH Kemenkeu, teks UU 8/2010; BPK, metadata UU 4/2023 (daftar UU yang diubah); diakses 2026-10-30.
