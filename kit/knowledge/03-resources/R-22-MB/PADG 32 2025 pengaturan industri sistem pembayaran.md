---
node_id: reg-bi-padg-32-2025-pengaturan-industri-sp
node_para: resource
title: PADG 32/2025 tentang Pengaturan Industri Sistem Pembayaran
type: regulation
status: aktif
source: doc
updated: 2026-10-30
verified: 2026-10-30
summary: Pelaksana PBI 10/2025, berlaku 31 Maret 2026. Memuat definisi paket PJP, modal awal, ongoing capital, kewajiban risiko dan keamanan per paket, TIKMI, pelaporan, denda. Mencabut PADG 24/7/PADG/2022.
part_of: [Regulasi Bank Indonesia untuk PJP]
relates: [PBI 10 2025 pengaturan industri sistem pembayaran, Juknis BI 1 2026 implementasi ketentuan industri sistem pembayaran, Perbandingan PJP Kategori 1 2 dan 3, BCP dan DR (BIA RTO-RPO strategi latihan), ISO 27001 2022 Annex A kontrol]
amends: []
supersedes: []
depends_on: [PBI 10 2025 pengaturan industri sistem pembayaran]
---
## Inti
- **PADG 32/2025 tentang Pengaturan Industri Sistem Pembayaran**, ditetapkan **24 Desember 2025**, **berlaku 31 Maret 2026** (Pasal 240). Status aktif.
- **Mencabut PADG 24/7/PADG/2022** (Pasal 239). Empat pedoman BI terdahulu tetap berlaku sepanjang tidak bertentangan (Pasal 238).
- **Terikat**: PSP (PJP, PIP, Bank Umum), Penyelenggara Penunjang, Peserta, SRO, mitra, terafiliasi; sebagian pasal hanya bagi PJP penerbit produk tertentu.
- **Modal disetor minimum PJP** (Pasal 102): paket 1 Rp15 miliar; paket 2 Rp5 miliar; paket 3 Rp1 miliar, atau Rp500 juta bila tidak menyediakan sistem untuk paket 3 lain.
- **Ongoing capital** (Pasal 162-168): minimal 10% transaksi tertimbang risiko, ditambah surcharge 1,5% atau 2,5% (Juknis 8.2: "moderate to high" 1,5%, "high" 2,5%).
- **Sanksi garis besar**: denda tetap untuk keterlambatan atau pelanggaran prosedural.

## Detail
### Kewajiban kunci untuk penyelenggara sistem
| Kewajiban | Pasal | Implikasi perancangan |
|---|---|---|
| Definisi paket 1, 1A, 1B, 2, 3; 1A hanya untuk PSP utama; paket dapat naik atau turun lewat persetujuan pengembangan, hasil TIKMI, atau pengawasan | 84-86 | Fitur baru bisa memicu naik paket |
| Klasifikasi PSP dievaluasi tiap 6 bulan; PJP baru diklasifikasi saat izin diberikan | 80-83 | Metrik transaksi dipantau terus |
| TIKMI: variabel dan indikator (transaksi: nominal dan volume per aktivitas; interkoneksi: keterhubungan antar-PSP, ke infrastruktur BI, mitra, afiliasi; kompetensi: persentase sertifikasi SDM direksi, pejabat eksekutif, penyelia, pelaksana; manajemen risiko: risiko utama dan sekunder plus permodalan; infrastruktur TI: standar minimum, tata kelola SI, keamanan dan ketahanan siber); predikat ambang batas cukup baik, baik, sangat baik; metode dievaluasi min 1 kali per 3 tahun | 63-66 | Telemetri lima kriteria; angka threshold tidak dipublikasikan |
| Periode penilaian TIKMI: PSP utama tiap 6 bulan; selain PSP utama: transaksi dan interkoneksi tiap 6 bulan, kompetensi, manajemen risiko, dan infrastruktur TI 1 sampai 3 tahun | 67 ayat 2 | Siklus data berbeda menurut klasifikasi |
| Self-assessment TIKMI wajib sebelum penilaian: PSP utama paling lambat 1 Februari (data Juli-Desember) dan 1 Agustus (data Januari-Juni); selain PSP utama 1 Februari (data setahun); BI menetapkan hasil Maret dan September (utama) atau paling lambat September; terlambat bila lewat tanggal, dianggap tidak menyampaikan bila lewat 15 hari kerja; denda Rp5 juta per asesmen | 67, 69 | Siklus data setengah tahunan dan bukti self-assessment |
| Hasil TIKMI pertama paling lambat 1 April 2027 (Pasal 236); klasifikasi PSP pertama paling lambat 1 tahun sejak PBI berlaku (Pasal 80 ayat 3); PSP yang belum memenuhi threshold wajib menyampaikan rencana tindak | 67 ayat 9, 80, 236 | Juknis menulis 31 Maret 2027: selisih satu hari, ikuti Pasal 236 |
| Belum ada hasil TIKMI: pengembangan wajib persetujuan dengan persyaratan minimum (kebijakan risiko SI dan siber, DC dan DRC terpisah berkapasitas sama, uji DR tahunan, fraud management, audit TI dan pentest, monitoring, insiden, risiko vendor, kompetensi SDM, unit audit, kepatuhan, risiko terpisah, pengaduan, rekonsiliasi) | 68 | Checklist go-live sebelum TIKMI ada |
| Proses izin: analisis substansi 20 hari kerja, perbaikan dokumen 40 hari kerja, on site visit 20 hari kerja; operasi paling lambat 120 hari kerja sejak izin; ajukan ulang setelah penolakan 180 hari kerja | 91-99 | Kesiapan sistem harus ada sebelum on site visit |
| Beban transaksi ongoing capital: 4% sampai Rp100 miliar, 1% di atas itu sampai Rp1 triliun, 0,1% di atasnya (paket 1 dan 2 jalur data/perintah pembayaran); 0,1% transaksi masuk dan keluar (paket 2 transfer saja dan paket 3); tambahan 5% float uang elektronik | 166 | Hitung nominal rata-rata bulanan setahun |
| Manajemen risiko dan keamanan SI paket 1 dan 2: fraud detection akun/jaringan/transaksi, DC dan DRC terpisah berkapasitas sama, uji DR tahunan, audit TI dan penetration test end-to-end oleh auditor eksternal terdaftar, kontrol pihak ketiga | 169 ayat (1) | Bukti audit dan uji DR tahunan |
| Paket 3: lebih ringan; audit TI independen internal diperbolehkan; DC/DRC terpisah bila layanan berbasis sistem informasi | 169 ayat (2) | Skala kontrol mengikuti paket |
| Standar keamanan siber mengikuti ketentuan BI tentang KKS | 170 | Lihat [[PBI 2 2024 dan PADG 24 2024 keamanan sistem informasi dan ketahanan siber]] |
| Tata kelola mitra: uji tuntas, klausul tata kelola, laporan berkala, monitoring, tindakan korektif; PSP tetap bertanggung jawab penuh | 171 | Klausul kontrak dan evaluasi vendor |
| Kewajiban produk: uang elektronik (172), LKD (173), kartu kredit (174), ATM/debit (175), chip dan PIN minimal 6 digit (176), transaction alert (177) | 172-177 | Hanya bagi PJP penerbit produk tsb |
| Laporan berkala: harian (akhir hari berikutnya), mingguan (paling lambat Rabu minggu berikutnya), bulanan dan triwulanan (tanggal 15 bulan berikutnya), tahunan (keuangan audit 6 bulan, audit SI dan pentest 10 hari kerja setelah laporan audit, permodalan 7 bulan setelah tahun buku) | 206 ayat 3 | Pipeline pelaporan otomatis |
| Laporan insidental: gangguan, force majeure, dan insiden siber masing-masing paling lambat **3 hari kalender** setelah kejadian; **pemberitahuan awal gangguan dan insiden siber paling lambat 1 jam** setelah diketahui PSP (berlaku untuk keduanya, bukan hanya siber); perubahan modal, kepemilikan, pengurus, dan data izin 20 hari kerja | 206 ayat 4-5 | Runbook dengan jam mulai "diketahui"; selaras KKS ([[PBI 2 2024 dan PADG 24 2024 keamanan sistem informasi dan ketahanan siber]]) |
| Denda laporan pengembangan terlambat Rp500 ribu per hari kerja, tidak disampaikan Rp20 juta; pengembangan tanpa persetujuan Rp30 juta per kasus | 131-132 | Kontrol rilis dan kalender pelaporan |

### Riwayat dan hubungan
- Pelaksana [[PBI 10 2025 pengaturan industri sistem pembayaran]]; rincian teknis di [[Juknis BI 1 2026 implementasi ketentuan industri sistem pembayaran]].
- Ketentuan 3 tahun pertama: PJP paket 1B, 2, 3 wajib mendapat persetujuan BI untuk setiap pengembangan (Pasal 119).

### Implikasi arsitektur dan operasi
- DC/DRC dan uji DR: [[BCP dan DR (BIA RTO-RPO strategi latihan)]], [[Metode high availability dan scaling]]; segmentasi: [[Metode zona jaringan dan lapis gateway]].
- Audit dan pentest tahunan: [[ISO 27001 2022 Annex A kontrol]], [[Secure SDLC - keamanan dalam siklus pengembangan]]; observabilitas insiden dan jam tenggat: [[SRE dan observabilitas (SLI SLO alert postmortem)]].

### Yang belum terkonfirmasi
- Nomor pasal denda diambil dari penomoran yang terbaca di teks PDF; verifikasi ulang sebelum dikutip formal.
- Pasal 99 PADG (ajukan ulang 180 hari kerja) berbeda dengan FAQ PADG 30/2026 (20 hari kerja untuk perizinan terpadu umum, berlaku 28 September 2026); mana yang berlaku bagi PJP belum terkonfirmasi.
- Angka threshold TIKMI dan kriteria angka PSP utama: tidak ada di PADG (Pasal 63-70, 80-83 dibaca), hanya mekanisme; BI menetapkan lewat kebijakan dan surat penetapan. Terbuka sampai BI menyampaikan hasil.
- Halaman BI PADG 32/2025 mencantumkan berkas "PADG-322025-Rev" dan diperbarui 30 April 2026: salinan Rev dibaca di putaran 2; selisih dengan salinan putaran 1 tidak ditemukan pada pasal yang dicek (102, 131-132, 166, 206, 236, 238-240).
- Putaran 2 (2026-10-30): dikoreksi butir pelaporan insiden (pemberitahuan 1 jam berlaku untuk gangguan dan insiden siber); TIKMI Pasal 63-70 dibaca penuh.
- Teks sebelum Pasal 80 dan antara Pasal 120-206 dibaca sebagian.

Sumber dibaca: Bank Indonesia, PADG 32/2025 tentang Pengaturan Industri Sistem Pembayaran (teks PDF), dan FAQ PADG 32/2025, diakses 2026-10-30.
