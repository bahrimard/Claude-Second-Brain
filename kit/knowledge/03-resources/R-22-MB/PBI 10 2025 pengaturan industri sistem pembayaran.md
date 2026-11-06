---
node_id: reg-bi-pbi-10-2025-pengaturan-industri-sp
node_para: resource
title: PBI 10/2025 tentang Pengaturan Industri Sistem Pembayaran
type: regulation
status: aktif
source: doc
updated: 2026-10-30
verified: 2026-10-30
summary: Induk baru industri sistem pembayaran (PSP, PJP, PIP), berlaku 31 Maret 2026. Paket aktivitas PJP 1/2/3, TIKMI, SBP/RBSP, modal, standar, konsumen. Menggantikan sebagian besar PBI 23/6/2021.
part_of: [Regulasi Bank Indonesia untuk PJP]
relates: [PADG 32 2025 pengaturan industri sistem pembayaran, Juknis BI 1 2026 implementasi ketentuan industri sistem pembayaran, Perbandingan PJP Kategori 1 2 dan 3, Manajemen risiko berbasis ISO 31000, ISO 27001 2022 Annex A kontrol]
amends: []
supersedes: [PBI 23-6-2021 penyedia jasa pembayaran]
depends_on: []
---
## Inti
- **PBI 10/2025** tentang Pengaturan Industri Sistem Pembayaran, ditetapkan 24 Desember 2025, **berlaku 31 Maret 2026** (Pasal 186). Mencabut PBI 22/23/2020 (Pasal 185); PBI 23/2021 tetap berlaku sepanjang tidak bertentangan (Pasal 184).
- **Terikat**: BI, PSP (PJP, PIP, Bank Umum), Penyelenggara Penunjang, dan pihak terafiliasi (Pasal 7).
- **Istilah berubah**: "izin 1/2/3" menjadi **paket PJP 1 (1A, 1B), 2, 3** (Pasal 34-35); PSPS/PSPK/PSPU menjadi **PSP utama** atau selain utama (Pasal 32).
- **Kewajiban baru**: penilaian **TIKMI** (Pasal 22) dan **SBP/RBSP**; RBSP perlu persetujuan BI (Pasal 28-29).
- **Ambang TIKMI tidak ada di PBI**: metode dan threshold ditetapkan BI lewat PADG dan juknis; angkanya tidak dipublikasikan di teks yang dibaca.
- **Sanksi** (Pasal 20): teguran, denda, pembatasan, penghentian, pencabutan izin; pengurus dapat dilarang hingga 5 tahun.

## Detail
### Kewajiban kunci untuk penyelenggara sistem
| Kewajiban | Pasal | Implikasi perancangan |
|---|---|---|
| Izin BI sebelum bertindak sebagai PJP; izin diberikan bersama paket aktivitas | 37-38 | Lingkup fitur produk dibatasi paket izin |
| LSB sebagai PJP: min 15% saham dimiliki WNI/badan hukum Indonesia; pengendalian min 51% domestik | 44 ayat (1) huruf a | Struktur pemegang saham jadi syarat desain korporasi |
| Modal disetor minimum Rp500 juta sampai Rp15 miliar sesuai paket (rincian di PADG) | 44 ayat (1) huruf b | Lihat [[Perbandingan PJP Kategori 1 2 dan 3]] |
| Ongoing capital min 10% transaksi tertimbang risiko plus surcharge PJP 1,5% sampai 2,5%; modal inti utama dilarang dari pinjaman | 105 | Sistem wajib menghasilkan nominal transaksi per bulan yang bisa diaudit |
| TIKMI dan self-assessment; hasil penilaian pertama paling lambat 1 tahun sejak berlaku | 22-26 | Telemetri transaksi, interkoneksi, SDM, risiko, infrastruktur siap dilaporkan |
| Transaksi domestik: sistem elektronik inisiasi, otorisasi, kliring, setelmen di pusat data dan DRC di Indonesia; luar negeri perlu persetujuan BI | 122 | Lokasi hosting adalah keputusan regulatori |
| Kerja sama: perjanjian tertulis (10 muatan minimum), uji tuntas, PSP bertanggung jawab penuh atas risiko Penyelenggara Penunjang, kendali pemrosesan tetap di PSP | 58-59, 62 | Klausul SLA, audit, akses pengawasan, exit di kontrak vendor |
| Pengembangan aktivitas/produk/kerja sama perlu persetujuan atau laporan; selama RBSP belum disetujui atau TIKMI belum ditetapkan, tiap pengembangan perlu persetujuan BI | 53-57 | Gerbang regulatori di roadmap rilis |
| Standar nasional wajib bagi PJP, PIP, Peserta (tata kelola, risiko, keamanan SI, interkoneksi); standar domestik oleh SRO; standar internasional boleh bila tidak bertentangan | 123-132 | SNAP dan standar turunannya wajib diikuti |
| Market conduct dan 8 prinsip pelindungan konsumen BI (daftar versi PBI ini); PSP memastikan mitra menerapkannya; sanksi mengikuti PBI pelindungan konsumen BI, kini [[PBI 6 2026 pelindungan konsumen Bank Indonesia]] yang menyebut 7 prinsip | 135-138 | Alur pengaduan dan transparansi biaya; selaraskan dengan PBI 6/2026 |
| Penyampaian data dan laporan ke BI, berkala dan insidental; pengambilan data antarsistem dimungkinkan | 140-143 | Siapkan antarmuka pelaporan dan ekstraksi |
| Transfer data ke luar negeri hanya bila tidak bertentangan dengan UU dan kebijakan nasional; BI dapat menghentikan | 144 | Peta aliran data lintas negara |

### Riwayat dan hubungan
- Pelaksana: [[PADG 32 2025 pengaturan industri sistem pembayaran]] dan [[Juknis BI 1 2026 implementasi ketentuan industri sistem pembayaran]].
- Peraturan lama yang digantikan sebagian besar: [[PBI 23-6-2021 penyedia jasa pembayaran]].
- Transisi: PJP berizin tetap PJP (Pasal 179); BI mengevaluasi dan menyesuaikan paket serta klasifikasi, hasil tertulis paling lambat 1 tahun sejak berlaku (Pasal 176); persyaratan dipenuhi dalam 3 tahun, dapat diperpanjang maksimal 2 tahun, bila tidak sanggup izin dicabut (Pasal 177); pengecualian kepemilikan asing bagi yang sudah berizin dan tanpa perubahan (Pasal 183).

### Implikasi arsitektur dan operasi
- Hosting dan DR di Indonesia: [[Metode zona jaringan dan lapis gateway]], [[Metode high availability dan scaling]], [[BCP dan DR (BIA RTO-RPO strategi latihan)]].
- Telemetri TIKMI dan insiden: [[SRE dan observabilitas (SLI SLO alert postmortem)]]; kontrol keamanan: [[ISO 27001 2022 Annex A kontrol]]; pengembangan aman: [[Secure SDLC - keamanan dalam siklus pengembangan]].
- Manajemen risiko: [[Manajemen risiko berbasis ISO 31000]]; tata kelola data pelaporan: [[Tata kelola data berbasis DAMA-DMBOK]].

### Yang belum terkonfirmasi
- Tanggal pengundangan dan nomor Tambahan LN: kolom tanggal kosong di salinan yang dibaca.
- Angka ambang batas (threshold) TIKMI dan kriteria angka PSP utama: tidak dipublikasikan di PBI, PADG 32/2025 (Pasal 63-70, 80-83), maupun Juknis 1/2026 (dibaca putaran 2); BI menyampaikan hasil lewat surat penetapan ke tiap PSP, hasil pertama paling lambat 1 tahun sejak berlaku (Pasal 26 ayat 3, Pasal 32 ayat 3). Tanyakan langsung ke BI atau tunggu surat penetapan.
- Putaran 2 (2026-10-30): dibaca ulang Pasal 22-32, 49-50, 77, 123-127, 135-138, 184-186 dari PDF BI; Pasal 184-186 dan tanggal 24 Desember 2025 dan 31 Maret 2026 cocok. Hubungan 8 prinsip Pasal 136 dengan 7 prinsip PBI 6/2026 belum jelas.
- Bagian pengawasan dan pengakhiran dibaca sebagian; bunyi pasal tidak disalin di sini.
- Sumber sekunder berbeda soal peraturan mana yang dicabut; catatan ini mengikuti teks Pasal 184-185.

Sumber dibaca: Bank Indonesia, PBI 10/2025 tentang Pengaturan Industri Sistem Pembayaran (teks PDF resmi, dibaca sebagian), diakses 2026-10-30; Bank Indonesia, PBI 23/6/PBI/2021 (teks LN), diakses 2026-10-30.
