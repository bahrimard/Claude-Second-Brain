---
node_id: reg-bank-matriks-kewajiban-lintas
node_para: resource
title: Matriks kewajiban lintas peraturan perbankan OJK untuk sistem bank dan mitra PJP
type: regulation
status: aktif
source: asumsi
updated: 2026-10-30
verified: 2026-10-30
summary: Tabel tenggat, frekuensi, dan lokasi data dari POJK 11/2022, SEOJK 29/2022, PADK 1/2026, POJK 21/2023, 22/2023, 8/2023, rahasia bank, untuk bank dan mitra PJP. Rangkuman buatan, bukan sumber hukum.
part_of: [Regulasi perbankan OJK]
relates: [POJK 11-POJK.03-2022 penyelenggaraan TI oleh bank umum, SEOJK 29-SEOJK.03-2022 ketahanan dan keamanan siber bank umum, PADK OJK 1 2026 penyelenggaraan TI oleh bank umum, POJK 21 Tahun 2023 tentang Layanan Digital oleh Bank Umum, POJK 22 Tahun 2023 pelindungan konsumen dan masyarakat di sektor jasa keuangan, SEOJK 24-SEOJK.03-2023 penilaian maturitas digital bank umum, Rahasia bank - UU Perbankan dan POJK 44 Tahun 2024, UU 8 Tahun 2010 pencegahan dan pemberantasan TPPU, POJK 18-POJK.03-2016 manajemen risiko bank umum]
amends: []
supersedes: []
depends_on: []
---
## Inti
- **Catatan tematik**, rangkuman dari catatan sumber; angka dibaca dari teks resmi di catatan masing-masing. Rujuk sumber untuk pasal.
- Kewajiban di sini mengikat **bank umum**; mitra/vendor PJP terkena lewat kontrak bank. POJK 8/2023 Pasal 2 dan POJK 22/2023 Pasal 2 tidak mencantumkan PJP berlisensi BI; PJP e-money, e-wallet, kartu, dan remitansi adalah Pihak Pelapor langsung (UU 8/2010 Pasal 17).
- Tenggat terpendek bagi sistem: **notifikasi awal insiden 24 jam** (TI nonsiber dan siber); kondisi tertentu PPJTI dilaporkan bank ke OJK maks 3 hari kerja.
- PADK 1/2026 hanya 5 pasal (teknis di Lampiran I-II), tanpa sanksi, tidak mengatur ulang insiden siber.
- Regulasi BI untuk PJP (folder lain) tenggatnya lebih ketat (1 jam); POJK 11/2022 Pasal 60 ayat 4: lapor ke OJK bersamaan bila otoritas lain lebih cepat.
- Bukan pengganti nasihat hukum; rujukan perancang sistem.

## Detail
### Kewajiban kunci untuk penyelenggara sistem
| Tema | Kewajiban dan angka | Sumber | Implikasi bagi mitra PJP |
|---|---|---|---|
| Insiden TI | Notifikasi awal maks 24 jam; laporan maks 5 hari kerja | POJK 11/2022 Pasal 60; PADK 1/2026 Lampiran II | Mitra memberi kabar ke bank jauh lebih cepat dari 24 jam |
| Insiden siber | Notifikasi awal maks 24 jam; laporan maks 5 hari kerja | SEOJK 29/2022 Bab IX | Klasifikasi insiden siber sesuai definisi SEOJK |
| Kegagalan vendor TI | Lapor OJK maks 3 hari kerja sejak kondisi diketahui; lapor lagi maks 3 hari kerja setelah penghentian dini | POJK 11/2022 Pasal 32; PADK Bab V | Klausul pelaporan kejadian kritis dan exit plan |
| Kontrak vendor | Kerahasiaan, audit independen berkala, subkontrak atas persetujuan tertulis, akses OJK, pelaporan kejadian kritis, penghentian | POJK 11/2022 Pasal 30 ayat 3; PADK Bab V (16 butir) | Siap diperiksa OJK |
| Lokasi sistem | Pusat data dan DRC di Indonesia; luar negeri dengan izin OJK (diputus maks 3 bulan); implementasi maks 6 bulan sejak izin; laporan realisasi maks 3 bulan; sistem manajemen intern boleh di luar negeri | POJK 11/2022 Pasal 35-41, 61; PADK Bab VI, Lampiran II | Hosting offshore bukan keputusan teknis semata |
| Pemrosesan transaksi | Di Indonesia; vendor luar negeri dengan izin OJK | POJK 11/2022 Pasal 39 | Larangan default |
| DR dan audit TI | Uji aplikasi/infrastruktur kritikal minimal 1 kali setahun dengan pengguna TI; kaji ulang minimal 1 kali setahun; audit TI minimal 1 kali setahun | POJK 11/2022 Pasal 18, 54; PADK Bab IV, IX | Mitra ikut latihan DR |
| Uji siber | Skenario minimal 1 kali setahun, laporan maks 10 hari kerja (frekuensi hanya di Pasal 25 ayat 1; SEOJK 29/2022 tidak menyebutnya); kerentanan berkala | POJK 11/2022 Pasal 23-25; SEOJK 29/2022 Bab VII | Penguji pihak ketiga boleh dengan syarat kompetensi; bank tetap bertanggung jawab |
| Penilaian sendiri | Maturitas siber, risiko inheren, tingkat risiko: tahunan posisi Desember; maturitas digital minimal 1 kali setahun (8 aspek), dilaporkan maks 15 hari kerja setelah akhir tahun | POJK 11/2022 Pasal 22, 66; SEOJK 29/2022; SEOJK 24/2023 | Bukti kontrol per tahun |
| Pelaporan TI | RSTI dan LRPTI akhir November tahun sebelumnya; ubah LRPTI maks 1 kali, paling lambat akhir Juni (produk bank lanjutan berbasis TI: maks 3 kali); LKTPTI tiap 21 Januari | POJK 11/2022 Pasal 58-59; PADK Lampiran II | Kalender pelaporan bank |
| Kesinambungan usaha | Tidak ada aturan BCM tersendiri; BCM ada di SEOJK 34/2016 Lampiran I (BIA, strategi pemulihan, dokumentasi, uji berkala); POJK 18/2016 tidak dicabut, Pasal 20-24 dicabut sebagian | POJK 18/2016; SEOJK 34/2016 | Vendor kritikal dinilai dalam BCM bank |
| Tata kelola TI dan anti fraud | Komite pengarah TI (Pasal 62), penyelenggaraan TI mengikuti POJK TI (Pasal 99), strategi anti fraud (Pasal 113) | POJK 17/2023 | Keputusan TI lewat komite bank |
| Autentikasi nasabah | Minimal 2 faktor untuk verifikasi dan untuk transaksi keuangan; biometrik pada verifikasi elektronik | POJK 21/2023 Pasal 5, 9 | Desain API dan SDK |
| Mitra layanan digital | Uji tuntas, kontrak tertulis bahasa Indonesia, klausul data, bank tidak menanggung risiko produk mitra; mitra penyedia layanan keuangan TI berizin | POJK 21/2023 Pasal 14, 16, 17 | Dokumen legalitas mitra |
| Pengaduan | Layanan digital: fungsi pengaduan 24 jam sehari (Pasal 26 POJK 21/2023); pengaduan lisan maks 5 hari kerja, tertulis maks 10 hari kerja (Pasal 74-75 POJK 22/2023) | POJK 21/2023; POJK 22/2023 | Kanal 24x7 dan SLA tiket |
| Data konsumen | Jaga kerahasiaan dan keamanan; pihak lain pengelola data wajib sama; hak salinan; larangan memberi data ke pihak lain tanpa dasar; keamanan sistem informasi dan ketahanan siber (Pasal 24) | POJK 22/2023 Pasal 19, 22, 24 | Consent per tujuan |
| Rahasia bank | Data simpanan nasabah (debitur bukan rahasia bank); pengecualian, izin OJK untuk perkara pidana, dokumentasi semua permintaan; vendor TI berpotensi pemberi jasa (kesimpulan dari definisi) | POJK 44/2024 Pasal 2, 3, 4, 6-12 | Log permintaan data, larangan pemasaran |
| Transfer data lintas negara | Perorangan: UU PDP dan aturan OJK; korporasi: negara setara, instrumen mengikat, atau persetujuan | POJK 22/2023 Pasal 21 | Lokasi pemrosesan dan DPIA |
| Retensi | Dokumen nasabah APU-PPT minimal 5 tahun sejak hubungan usaha berakhir | POJK 8/2023 Pasal 63; UU 8/2010 Pasal 21 ayat 2 | Selaraskan dengan hak hapus data |
| Verifikasi e-KYC pihak ketiga | PT/koperasi berizin atau disetujui OJK, akses data kependudukan, data verifikasi milik PJK | POJK 8/2023 Pasal 22 | Syarat bagi penyedia e-KYC |

### Riwayat dan hubungan
- Matriks mengikuti status aktif tiap catatan per 2026-10-30. Ubah bila ada perubahan regulasi.
- Koreksi putaran 2: SEOJK 24/2023 adalah maturitas digital (pelaksana Pasal 66 POJK 11/2022), bukan pelaksana POJK 22/2023; POJK 22/2023 sebagian dicabut POJK 38/2025 (Pasal 98 ayat 1 huruf b, 99, 100).
- Seluruh sanksi administratif bank berpola: teguran, lalu larangan produk baru/pembekuan/penurunan tata kelola (POJK 11/2022) atau pembekuan layanan digital (POJK 21/2023). PADK 1/2026 tidak memuat sanksi.

### Implikasi arsitektur dan operasi
- Pola desain: [[Metode zona jaringan dan lapis gateway]] (zona), [[BCP dan DR (BIA RTO-RPO strategi latihan)]] (DR), [[SRE dan observabilitas (SLI SLO alert postmortem)]] (waktu deteksi vs tenggat 24 jam), [[Privacy by design RoPA dan DPIA]] (transfer data).
- Hubungan dengan PJP: baris tanpa keterangan mitra berarti kewajiban bank saja; mitra terkena melalui kontrak.

### Yang belum terkonfirmasi
- Perbandingan dengan tenggat BI untuk PJP: tidak dicakup di folder ini.
- Angka tenggat laporan lain dalam POJK 22/2023 dan POJK 21/2023 di luar yang tercantum.
- Panduan OJK digital, AI, dan media sosial ([[Panduan OJK untuk bank umum - resiliensi digital tata kelola AI media sosial]]) tidak dimasukkan: daya ikat tidak dinyatakan, belum terverifikasi.
- Putaran 2 (2026-10-30): disegarkan terhadap catatan sumber yang dikoreksi (PADK 1/2026 teks penuh, uji skenario Pasal 25, LRPTI, BCM, POJK 22/2023 Pasal 24).

Sumber dibaca: rangkuman dari catatan di folder ini, yang masing-masing mencantumkan sumber primernya, diakses 2026-10-30.
