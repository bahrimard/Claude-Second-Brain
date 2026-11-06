---
node_id: reg-bank-pojk-21-2023-layanan-digital
node_para: resource
title: POJK 21 Tahun 2023 tentang Layanan Digital oleh Bank Umum
type: regulation
status: aktif
source: doc
updated: 2026-10-30
verified: 2026-10-30
summary: Aturan layanan digital bank umum: onboarding digital, 2FA, kerja sama dengan mitra (LJK/non-LJK), data nasabah, pengaduan 24 jam. Relevan langsung bagi mitra bank dan PJP. Aktif sejak 22 Des 2023.
part_of: [Regulasi perbankan OJK]
relates: [POJK 11-POJK.03-2022 penyelenggaraan TI oleh bank umum, POJK 22 Tahun 2023 pelindungan konsumen dan masyarakat di sektor jasa keuangan, POJK 8 Tahun 2023 program APU PPT dan PPPSPM di sektor jasa keuangan, SEOJK 24-SEOJK.03-2023 penilaian maturitas digital bank umum, Sistem analis - kontrak API contract-first, Privacy by design RoPA dan DPIA]
amends: []
supersedes: []
depends_on: [POJK 11-POJK.03-2022 penyelenggaraan TI oleh bank umum]
---
## Inti
- **POJK 21/2023 tentang Layanan Digital oleh Bank Umum**, ditetapkan 19 Desember 2023, diundangkan 22 Desember 2023 (LN 2023 No. 39/OJK), **berlaku sejak diundangkan** (Pasal 40). Status aktif.
- **Mencabut POJK 12/POJK.03/2018** (Pasal 39).
- **Terikat bank umum**, termasuk bila layanan dijalankan bersama **mitra bank** (LJK atau non-LJK) lewat perjanjian kerja sama (Pasal 2, 14). Mitra tidak terikat langsung, tetapi kontraknya diatur.
- **Pasal 11**: layanan digital terkait sistem pembayaran yang perizinannya diatur otoritas sistem pembayaran ditetapkan produk bank dasar. Titik temu dengan regulasi BI, tidak dijabarkan di sini.
- **Sanksi garis besar**: teguran tertulis, pembekuan layanan digital tertentu, larangan layanan baru, dan/atau penurunan tingkat kesehatan. Denda laporan evaluasi terlambat Rp1.000.000 per hari kerja, maks Rp50.000.000 per laporan (Pasal 36).

## Detail
### Kewajiban kunci untuk penyelenggara sistem
| Kewajiban | Pasal | Implikasi perancangan |
|---|---|---|
| Infrastruktur TI dan manajemen infrastruktur yang mampu mendukung layanan digital | 3 | Kapasitas dan ketersediaan terukur |
| Identifikasi dan verifikasi nasabah/calon nasabah; verifikasi tatap muka langsung, tatap muka elektronik, dan/atau tanpa tatap muka elektronik, tata cara mengikuti POJK APU-PPT | 5 | Alur e-KYC mengikuti [[POJK 8 Tahun 2023 program APU PPT dan PPPSPM di sektor jasa keuangan]] |
| Minimal 2 faktor autentikasi untuk verifikasi; faktor "ciri khas anda" (biometrik) wajib untuk verifikasi elektronik | 5 ayat 6-7 | Liveness dan biometrik pada onboarding |
| Memakai perangkat pihak ketiga untuk verifikasi: wajib mengikuti tata cara kerja sama APU-PPT | 7 | Kontrak penyedia e-KYC |
| Minimal 2 faktor autentikasi untuk verifikasi transaksi keuangan; boleh dikecualikan per transaksi sesuai analisis risiko bank dan persetujuan nasabah | 9 | Aturan step-up autentikasi berbasis risiko |
| Perizinan: bila memenuhi kriteria produk baru, ikut POJK produk bank umum; permohonan memuat pernyataan direktur kepatuhan dan direktur penanggung jawab layanan digital; butuh pemeriksaan pihak independen (karakteristik produk, kecukupan pengamanan TI, kepatuhan). Pemeriksa **di luar bank** untuk layanan yang baru pertama kali diterbitkan, **di intern bank** untuk penambahan fitur yang dapat menambah eksposur risiko | 12-13 | Dokumen uji keamanan siap untuk izin; siapkan pemeriksa independen eksternal untuk produk baru |
| Mitra: kebijakan penentuan mitra (kriteria, uji tuntas, seleksi, manajemen risiko termasuk pelindungan data, penghentian dan penghapusan data), perjanjian tertulis berbahasa Indonesia; mitra penyedia layanan keuangan berbasis TI wajib berizin OJK atau otoritas berwenang | 14, 16 | Onboarding mitra memerlukan uji tuntas dan klausul data |
| Perjanjian memuat antara lain pemanfaatan data nasabah sesuai PDP, prinsip resiprokal, tanggung jawab keamanan data, klausul bank tidak menanggung risiko produk mitra, sanksi, penghentian dan penghapusan data | 16 ayat 3 | Template kontrak mitra |
| Bank dilarang membuka akses ke produk mitra di luar perjanjian dan dilarang menanggung risiko produk mitra; logo bank hanya untuk menunjukkan kerja sama | 16 ayat 4, 17 | Katalog layanan mitra dibatasi kontrak |
| Akses data nasabah ke mitra atas persetujuan dan kepentingan nasabah lewat sistem atau aplikasi; fitur bagi nasabah mengelola hak akses mitra | 15, 29 ayat 3 | Consent dashboard dan API terikat consent |
| Unit/fungsi penyelenggaraan layanan digital | 18 | Pemilik produk jelas |
| Menerapkan POJK penyelenggaraan TI; prinsip kontrol: kerahasiaan, integritas, ketersediaan, autentikasi, nirsangkal, otorisasi, pemisahan tugas, jejak audit, retensi dan penghapusan data | 20-21 | Audit trail dan retensi di tiap sistem |
| Tanda tangan elektronik (bila dipakai): kebijakan dan prosedur memuat klasifikasi dokumen/transaksi, tata cara verifikasi, manajemen risiko | 22 | Kebijakan TTE ikut dokumen izin |
| Adopsi TI bertanggung jawab: perhatikan ketahanan dan keamanan siber, transparansi, interoperabilitas, kemampuan audit, kesetaraan, privasi | 23 | Kriteria desain untuk fitur baru (termasuk berbasis AI) |
| Fungsi pengaduan beroperasi 24 jam sehari; edukasi nasabah soal autentikasi; jelaskan tujuan logo bank di mitra | 26-28 | Kanal pengaduan 24x7 |
| Persetujuan sebelum memproses data pribadi; prinsip PDP | 29 | Dasar pemrosesan terdokumentasi |
| Lapor daftar mitra sebagai bagian laporan kondisi terkini TI; realisasi (5 hari kerja) dan evaluasi (3 bulan) produk baru | 31-34 | Inventaris mitra mutakhir |

### Riwayat dan hubungan
- Mencabut POJK 12/POJK.03/2018. Peralihan: infrastruktur TI disesuaikan maks 1 tahun, kebijakan maks 3 bulan sejak berlaku (Pasal 37); kedua tenggat sudah lewat (sekitar Desember 2024). Permohonan izin yang sedang berjalan tetap diproses menurut POJK 12/2018 dan POJK 13/POJK.03/2021 (Pasal 38).
- Rujuk ke [[POJK 11-POJK.03-2022 penyelenggaraan TI oleh bank umum]] (TI), [[POJK 22 Tahun 2023 pelindungan konsumen dan masyarakat di sektor jasa keuangan]] (konsumen), [[POJK 8 Tahun 2023 program APU PPT dan PPPSPM di sektor jasa keuangan]] (APU-PPT).
- Pelaksana terkait: [[SEOJK 24-SEOJK.03-2023 penilaian maturitas digital bank umum]] (pelaksana POJK 11/2022 Pasal 66, bukan pelaksana POJK 21/2023; aspeknya mencakup kolaborasi dengan mitra dan pelindungan konsumen).
- Tidak ada "diubah oleh" di halaman OJK dan tidak ditemukan POJK perubahan sampai 2026-10-30.

### Implikasi arsitektur dan operasi
- Hubungan dengan PJP: **langsung** bila PJP adalah bank; **melalui bank** bagi PJP non-bank yang menjadi mitra layanan digital. Mitra yang menyediakan layanan keuangan berbasis TI harus berizin dari OJK atau otoritas lain yang berwenang (Pasal 14 ayat 2).
- Integrasi mitra lewat API: [[Sistem analis - kontrak API contract-first]]; DPIA atas pertukaran data: [[Privacy by design RoPA dan DPIA]].

### Yang belum terkonfirmasi
- Batas persis antara layanan digital dan layanan sistem pembayaran (Pasal 11) dalam praktik perizinan.
- Isi Lampiran I-IV (formulir izin dan laporan) tidak dibaca.
- Perubahan setelah 2023: halaman OJK tidak mencantumkan perubahan dan pencarian 2025-2026 tidak menemukan; daftar regulasi OJK dinamis, jadi belum bisa dipastikan mutlak.
- Putaran 2 (2026-10-30): nomor pasal 2, 5, 7, 9, 11-18, 20-22, 26-29, 31-40 dicocokkan ulang ke teks POJK dari portal OJK dan cocok; tambah Pasal 13 ayat 4, 22-23, 38.
Sumber dibaca: peraturan.go.id (salinan Lembaran Negara), POJK 21 Tahun 2023 Layanan Digital oleh Bank Umum, teks batang tubuh, diakses 2026-10-30; OJK, teks POJK 21 Tahun 2023 (cek ulang pasal) dan halaman metadata, diakses 2026-10-30; OJK, halaman regulasi topik yang sama (hasil pencarian), diakses 2026-10-30.
