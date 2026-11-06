---
node_id: reg-bi-qris
node_para: resource
title: QRIS: PADG 21/18/PADG/2019 tentang Implementasi Standar Nasional QR Code untuk Pembayaran dan perubahannya
type: regulation
status: aktif
source: doc
updated: 2026-10-30
verified: 2026-10-30
summary: QRIS wajib untuk setiap transaksi QR pembayaran di Indonesia (PADG 21/18/2019, diubah 3 kali, terakhir PADG 3/2025). PJP dan switching perlu persetujuan BI. Batas Rp10 juta per halaman BI; MDR ditetapkan BI.
part_of: [Regulasi Bank Indonesia untuk PJP]
relates: [QRIS dan BI-FAST sebagai infrastruktur BI (penunjuk), PBI 10 2025 pengaturan industri sistem pembayaran, PBI 23-11-2021 standar nasional sistem pembayaran, Standar teknis dan keamanan SNAP versi 1.0.2, Sistem analis - kontrak API contract-first, Metode high availability dan scaling]
amends: []
supersedes: []
depends_on: []
---
## Inti
- **PADG 21/18/2019** tentang Standar Nasional QR Code, diubah PADG 23/8/2021, 24/1/2022, dan **PADG 3/2025** (berlaku sejak ditetapkan). Tidak ditemukan PADG QRIS yang lebih baru per 2026-10-30.
- **QRIS wajib** dalam setiap transaksi pembayaran QR di Indonesia (Pasal 6 hasil PADG 3/2025), termasuk instrumen luar negeri (Pasal 18).
- **Definisi diperluas** (PADG 3/2025): messaging QR termasuk tanpa pemindaian (TAP); sumber dana ditambah fasilitas kredit.
- **Persetujuan BI**: PJP front end dan Lembaga Switching sebelum memproses (Pasal 11, 14); Merchant Aggregator dan sumber dana luar negeri (Pasal 15, 20).
- **Batas nominal** Rp10 juta per transaksi (halaman BI; dasar teks PADG 24/1/2022 belum dibaca).
- **Sanksi**: mengikuti ketentuan BI tentang GPN, pemrosesan transaksi, dan uang elektronik (Pasal 24).

## Detail
### Kewajiban kunci untuk penyelenggara sistem
| Kewajiban | Pasal | Implikasi perancangan |
|---|---|---|
| Pemrosesan sesuai spesifikasi teknis dan operasional QRIS serta skema dan biaya BI | 17 | Tidak ada QR kustom; MDR dan skema sebagai konfigurasi |
| Persetujuan BI: aspek kesiapan operasional, keamanan dan keandalan sistem, manajemen risiko, pelindungan konsumen; sertakan komitmen dan rekomendasi Lembaga Standar dan hasil uji coba | 11 | Siapkan bukti uji dan dokumen risiko sebelum go-live |
| Pastikan Merchant Aggregator menerapkan QRIS | 15 ayat 4 | Kontrol onboarding merchant dan mitra |
| Sumber dana luar negeri hanya lewat kerja sama dengan bank BUKU 4; penyelesaian di Indonesia dalam rupiah | 19-20 | Aliran settlement lintas negara dalam rupiah |
| BI dapat meminta laporan dan melakukan pengawasan langsung dan tidak langsung (termasuk ke mitra) | 21-22 | Log transaksi QRIS yang dapat diaudit |
| Batas nominal per transaksi; batas kumulatif oleh penerbit | 8 | Parameter dapat berubah: simpan sebagai konfigurasi |

### Jenis dan skema (halaman BI, bukan teks peraturan)
- MPM statis dan dinamis, CPM, **QRIS TAP** (NFC), **QRIS Tuntas** (tarik tunai, transfer, setor tunai), Tanpa Tatap Muka, Antarnegara. Sumber dana: simpanan, debet, kredit, fasilitas kredit, uang elektronik server based.
- **MDR merchant** (halaman BI): usaha mikro 0% sampai Rp500 ribu dan 0,3% di atasnya; UKM dan besar 0,7%; pendidikan 0,6%; SPBU 0,4%; BLU, PSO, G2P, P2G 0%; pengguna tidak dikenai biaya. Angka bisa berubah; cek halaman BI.

### Riwayat dan hubungan
- Rantai perubahan dibuktikan dari konsiderans PADG 3/2025. Pasal 8 (batas nominal) tidak diubah oleh PADG 3/2025 sehingga angka sekarang berasal dari perubahan sebelumnya atau penetapan BI lain (belum terkonfirmasi).
- Kerangka standar nasional di rezim baru: PBI 10/2025 dan PADG 32/2025 (Pasal 200: BI menetapkan kebijakan penerapan standar nasional); PADG 32/2025 menyebut QRIS MPM, CPM, antarnegara sebagai contoh pengembangan produk. Apakah PADG 21/18/2019 dinyatakan tetap berlaku secara eksplisit oleh Pasal 184 PBI 10/2025 (sebagai pelaksana PBI 23/11/2021) tidak dipastikan; BI masih menandainya berlaku.
- Ringkasan lama: [[QRIS dan BI-FAST sebagai infrastruktur BI (penunjuk)]]; SNAP: [[Standar teknis dan keamanan SNAP versi 1.0.2]].

### Implikasi arsitektur dan operasi
- Ketersediaan dan DR jalur pembayaran real time: [[Metode high availability dan scaling]]; kontrak API dan uji: [[Sistem analis - kontrak API contract-first]].
- Pengembangan produk QRIS baru (MPM, CPM, antarnegara) termasuk daftar pengembangan yang perlu persetujuan atau pelaporan menurut PADG 32/2025 (lihat [[PADG 32 2025 pengaturan industri sistem pembayaran]]).

### Yang belum terkonfirmasi
- Instrumen penetapan batas Rp10 juta: hasil pencarian koordinator (2026-10-30, laman BI dan FAQ PADG 24/1/PADG/2022, serta pemberitaan hukum) menunjukkan kenaikan dari Rp5 juta ke Rp10 juta per transaksi berlaku 1 Maret 2022 lewat PADG 24/1/PADG/2022 dan Pasal 8 ayat 1; teks PADG itu belum dibaca langsung di sini. Teks perubahan PADG 23/8/2021 juga tidak dibaca (hanya disebut di konsiderans PADG 3/2025).
- Spesifikasi teknis QRIS (dokumen Lembaga Standar) tidak dibaca; MDR dan jadwal penerapan TAP, Tuntas, Antarnegara berasal dari halaman web BI.
- Apakah ada penyesuaian QRIS oleh PBI 10/2025 selain Pasal 200 PADG 32/2025.
- Putaran 2 (2026-10-30): dibaca teks PADG 21/18/2019 dan PADG 3/2025 (PDF BI), halaman BI QRIS dan halaman PADG 3/2025.

Sumber dibaca: Bank Indonesia, PADG 21/18/PADG/2019 (teks PDF), PADG 3/2025 Perubahan Ketiga (teks PDF), halaman QRIS dan halaman peraturan PADG 3/2025, PADG 32/2025 (teks), diakses 2026-10-30.

## Verifikasi (2026-11-06): pembaruan lanjutan
Pembaruan (2026-11-06): halaman BI menyebut PADG 24/1/PADG/2022 ditetapkan 25 Februari 2022 dan berlaku 1 Maret 2022 (satu sumber hukum menyebut 1 Mei 2022, belum diselesaikan). Batas Rp10 juta per transaksi masih dari sumber sekunder, teks PADG 24/1 belum dibaca. PADG 23/8/2021 mengubah PADG 21/18/2019 (berlaku 1 Mei 2021) menurut cuplikan pencarian. Angka batas tetap belum.
