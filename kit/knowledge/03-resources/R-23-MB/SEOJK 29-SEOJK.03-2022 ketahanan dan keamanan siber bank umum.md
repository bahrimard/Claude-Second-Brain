---
node_id: reg-bank-seojk-29-2022-siber-bank-umum
node_para: resource
title: SEOJK 29/SEOJK.03/2022 tentang Ketahanan dan Keamanan Siber bagi Bank Umum
type: regulation
status: aktif
source: doc
updated: 2026-10-30
verified: 2026-10-30
summary: Pelaksana bab siber POJK 11/2022: risiko inheren dan maturitas siber tahunan, uji kerentanan dan skenario, unit siber independen, lapor insiden siber 24 jam dan 5 hari kerja. Mengikat bank umum. Aktif.
part_of: [Regulasi perbankan OJK]
relates: [POJK 11-POJK.03-2022 penyelenggaraan TI oleh bank umum, PADK OJK 1 2026 penyelenggaraan TI oleh bank umum, SEOJK 24-SEOJK.03-2023 penilaian maturitas digital bank umum, Secure SDLC - keamanan dalam siklus pengembangan, SRE dan observabilitas (SLI SLO alert postmortem), ISO 27001 2022 Annex A kontrol]
amends: []
supersedes: []
depends_on: [POJK 11-POJK.03-2022 penyelenggaraan TI oleh bank umum]
---
## Inti
- **SEOJK 29/SEOJK.03/2022 tentang Ketahanan dan Keamanan Siber bagi Bank Umum**, ditetapkan 27 Desember 2022, berlaku sejak ditetapkan (Romawi X). Pelaksana bab siber POJK 11/2022 untuk Direksi bank umum konvensional dan syariah.
- **Status aktif**; tidak ada perubahan atau pencabutan sampai 2026-10-30.
- **Yang terikat: bank umum.** PJP non-bank terkena lewat kontrak bank (vendor, mitra), bukan langsung.
- **Struktur 10 romawi, bukan pasal**; lampiran I-VI memuat parameter, format, dan matriks kontrol.
- **Risiko inheren siber** dinilai posisi akhir Desember, min 4 faktor, peringkat 1 (low) sampai 5 (high); dilaporkan maks 15 hari kerja setelah akhir tahun pelaporan.
- **Lapor insiden siber: notifikasi awal maks 24 jam, laporan maks 5 hari kerja** sejak diketahui (IX angka 5-6). Bila otoritas lain mensyaratkan lebih cepat, lapor OJK bersamaan (IX angka 7).

## Detail
### Kewajiban kunci untuk penyelenggara sistem
Dibaca dari teks SEOJK. Rujukan kewajiban dasar ada di POJK 11/2022 (Pasal 21-28), nomor pasal di tabel diambil dari teks POJK.
| Kewajiban | Romawi / dasar | Tenggat dan implikasi perancangan |
|---|---|---|
| Penilaian risiko inheren siber, posisi akhir Desember, dengan min 4 faktor (teknologi, produk bank, karakteristik organisasi, rekam jejak insiden siber); peringkat 1 (low) sampai 5 (high); boleh ditambah parameter | II | Dilaporkan sebagai bagian laporan kondisi terkini TI **maks 15 hari kerja setelah akhir tahun pelaporan**. Inventaris teknologi dan produk harus mutakhir |
| Manajemen risiko siber: tata kelola (risk appetite, risk tolerance), kerangka, proses-SDM-sistem informasi risiko, pengendalian intern | III; POJK Pasal 15 | Metrik risiko siber tersedia |
| Proses ketahanan: identifikasi aset-ancaman-kerentanan, pelindungan aset, deteksi, penanggulangan dan pemulihan | IV; POJK Pasal 21 | Logging, deteksi, runbook IR |
| Penilaian sendiri maturitas siber tahunan posisi Desember; peringkat kualitas 1 (strong) sampai 5 (unsatisfactory); tingkat maturitas 1-5; OJK boleh menyesuaikan hasil; tingkat maturitas jadi parameter tambahan risiko operasional dalam tingkat kesehatan bank | V; POJK Pasal 22 | Lapor **maks 15 hari kerja** setelah akhir tahun; bukti kontrol per domain (Lampiran I.b dan I.c) |
| Tingkat risiko siber = risiko inheren digabung maturitas, peringkat 1-5 | VI | Lapor **maks 15 hari kerja** setelah akhir tahun |
| Uji berbasis analisis kerentanan: identifikasi kerentanan, lalu penetration test; berkala menurut evaluasi intern (kritikalitas sistem, perubahan arsitektur); **secara khusus wajib bagi bank dengan layanan perbankan digital atau layanan daring** | VII angka 2; POJK Pasal 24 | Frekuensi ditentukan bank. Kompilasi hasil dilaporkan dalam laporan kondisi terkini TI (maks 15 hari kerja setelah akhir tahun) |
| Uji berbasis skenario untuk memvalidasi penanggulangan, pemulihan, dan rencana komunikasi: table-top, cyber range, social engineering, adversarial attack simulation (red/blue team); libatkan eksekutif, bisnis, komunikasi korporasi, manajemen krisis, penyedia layanan; simulasi terkendali dan diawasi ketat; skenario dari ancaman nyata/threat intelligence | VII angka 3 | **SEOJK tidak menyebut frekuensi.** Frekuensi **min 1 kali setahun** ada di POJK 11/2022 Pasal 25 ayat 1 |
| Hasil uji skenario ke OJK format Lampiran VI, memuat ringkasan pelaksanaan, pelajaran terpetik, rencana perbaikan | VII angka 4.b.2; POJK Pasal 25 ayat 3-4 | **Maks 10 hari kerja** setelah uji selesai; uji dianggap selesai saat laporan hasil selesai disusun (contoh teks: selesai 14 Nov, lapor paling lambat 28 Nov) |
| Hasil uji ke Direksi; dokumentasi dan pengamanan hasil uji agar rahasia | VII angka 4.a dan 7 | Hasil uji pentest adalah data sensitif |
| Uji boleh mandiri atau pihak ketiga; pihak ketiga harus berkompetensi (sertifikasi atau pengakuan lembaga berwenang di Indonesia atau luar negeri) dan **bank tetap bertanggung jawab** | VII angka 5 | Kontrak penguji: perlindungan data, bukti kompetensi |
| Unit atau fungsi siber **independen terhadap fungsi pengelolaan TI** (perencanaan, pengembangan, pengoperasian, pemantauan); mengoordinasikan proses ketahanan, penilaian, tingkat risiko, pengujian | VIII; POJK Pasal 26 | Pemisahan SOC dan operasi TI |
| Tim tanggap insiden siber: latihan respons rutin, kerja sama dengan unit terkait, sumber daya analisis (forensik digital, diagram jaringan, daftar aset), kerja sama dengan threat intelligence dan network operations, **dipimpin pejabat unit siber**, ada narahubung | VIII angka 4 | Runbook, kontak darurat, perangkat forensik |
| Notifikasi awal insiden siber format Lampiran IV.a, tertulis elektronik ke pengawas bank, pastikan diterima; laporan format Lampiran IV.b lewat sistem pelaporan OJK | IX angka 5-6 | **24 jam** dan **5 hari kerja** sejak diketahui |
| Definisi insiden siber: ancaman siber berupa upaya, kegiatan, atau tindakan yang membuat sistem elektronik tidak berfungsi sebagaimana mestinya (contoh: malware, web defacement, DoS/DDoS) | IX angka 2 | Kriteria klasifikasi insiden |

Lampiran I memuat matriks kontrol dengan contoh angka (mis. izin akses ditinjau periodik, contoh tiap 3 bulan; reviu konfigurasi router dan switch minimal tiap 6 bulan). Sifat mengikat angka-angka di matriks tidak dipastikan; baca lampiran langsung sebelum menjadikannya kebijakan.

### Konsistensi tenggat dengan teks primer
- Insiden: 24 jam dan 5 hari kerja cocok dengan POJK 11/2022 Pasal 60 ayat 1, dan dengan PADK 1/2026 Lampiran II untuk insiden nonsiber. Jadi satu pola tenggat berlaku untuk siber maupun nonsiber, dengan dasar dokumen berbeda.
- Laporan tahunan: SEOJK menyebut 15 hari kerja setelah akhir tahun; PADK menetapkan LKTPTI tiap 21 Januari (contoh SEOJK 2023: 20 Januari 2023). Keduanya selaras; pakai tanggal kalender PADK.
- Tahun pertama (Desember 2022 untuk penilaian, 2023 untuk uji) sudah lewat dan tidak relevan lagi.

### Riwayat dan hubungan
- Pelaksana bab V POJK 11/2022 ([[POJK 11-POJK.03-2022 penyelenggaraan TI oleh bank umum]]). Dirujuk oleh [[PADK OJK 1 2026 penyelenggaraan TI oleh bank umum]] dan [[SEOJK 24-SEOJK.03-2023 penilaian maturitas digital bank umum]] (peringkat maturitas siber menjadi satu aspek maturitas digital).
- Tidak ada POJK siber tersendiri untuk bank umum yang ditemukan; pencarian regulasi OJK sampai 2026-10-30 tidak menemukan SEOJK atau PADK baru yang mengubahnya.
- OJK menerbitkan Panduan Resiliensi Digital (Agustus 2024) dan panduan tata kelola AI perbankan (April 2025) yang melengkapi, bukan mengubah, SEOJK ini.

### Implikasi arsitektur dan operasi
- Hubungan dengan PJP: **langsung** bila PJP adalah bank; **melalui bank** untuk PJP non-bank mitra. Notifikasi 24 jam bank berarti mitra harus melapor kejadian kritis ke bank jauh lebih cepat (klausul POJK 11/2022 Pasal 30 ayat 3 huruf e).
- Deteksi dan runbook: [[SRE dan observabilitas (SLI SLO alert postmortem)]]; pengembangan aman: [[Secure SDLC - keamanan dalam siklus pengembangan]]; kontrol: [[ISO 27001 2022 Annex A kontrol]].
- Uji skenario menguji pemulihan: sambungkan dengan [[BCP dan DR (BIA RTO-RPO strategi latihan)]] dan [[Skenario uji - normal anomaly dan abnormal flow]].

### Yang belum terkonfirmasi
- Isi rinci Lampiran I-VI (parameter risiko inheren, definisi peringkat, formula tingkat risiko) tidak ditelaah satu per satu; hanya batang tubuh dan struktur lampiran.
- Perubahan setelah 2022: tidak ditemukan, tetapi daftar regulasi OJK tidak bisa dipindai penuh (halaman pencarian dinamis).
- Putaran 2 (2026-10-30): teks penuh batang tubuh dibaca; tanggal ditetapkan terjawab (27 Desember 2022); frekuensi uji skenario dikoreksi (sumber POJK Pasal 25, bukan SEOJK); tenggat 24 jam, 5 hari kerja, 10 hari kerja, 15 hari kerja cocok dengan teks.
Sumber dibaca: OJK, SEOJK 29/SEOJK.03/2022 Ketahanan dan Keamanan Siber bagi Bank Umum, teks salinan lengkap, diakses 2026-10-30; OJK, POJK 11/POJK.03/2022 (pasal rujukan), diakses 2026-10-30; OJK, PADK 1/2026 Lampiran I-II (rujukan silang), diakses 2026-10-30.
