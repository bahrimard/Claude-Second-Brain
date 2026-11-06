---
node_id: met-itaudit-audit-ti-bank-penunjuk
node_para: resource
title: Audit TI bank dan penyelenggara sistem pembayaran - penunjuk ke catatan regulasi
type: method
status: draf
source: asumsi
updated: 2026-11-03
verified: 2026-11-05
summary: Penunjuk (bukan isi regulasi): aktivitas audit TI bank dan penyelenggara sistem pembayaran, pertanyaan kepatuhannya, dan catatan regulasi di kit yang harus dibaca serta dicek status verified-nya.
part_of: [IT audit]
relates: [Audit TI - kerangka standar independensi dan kriteria, Audit TI - program audit ringkas per domain, Audit TI - pihak ketiga dan alih daya laporan SOC dan ISAE 3402, Audit TI - temuan peringkat risiko laporan dan tindak lanjut, Regulasi perbankan OJK, Regulasi Bank Indonesia untuk PJP, Regulasi PDP ITE dan PSTE, Pemetaan regulasi ke standar dan metode, Matriks kewajiban lintas regulasi BI OJK PDP, Padanan tematik regulasi ke ISO 27001, POJK 11-POJK.03-2022 penyelenggaraan TI oleh bank umum, PADK OJK 1 2026 penyelenggaraan TI oleh bank umum, SEOJK 29-SEOJK.03-2022 ketahanan dan keamanan siber bank umum, POJK 18-POJK.03-2016 manajemen risiko bank umum, POJK 17 Tahun 2023 tentang Penerapan Tata Kelola bagi Bank Umum, IT compliance]
---
## Inti
- **Catatan ini hanya penunjuk**: tanpa pasal, tenggat, frekuensi, atau angka; baca catatan sumber setelah cek `verified`.
- **Cara pakai**: tentukan aktivitas, buka catatan yang ditunjuk, cek `verified`, catat id dan tanggalnya di kertas kerja.
- **Bila `verified` belum atau kosong**, anggap petunjuk arah; cocokkan ke teks resmi OJK atau Bank Indonesia.
- **Aturan tergantung jenis entitas** (bank umum, PJP non-bank, mitra bank); diputuskan compliance atau legal, dibantu [[Pemetaan regulasi ke standar dan metode]].
- **Tumpang tindih antar rezim** (mis. beberapa tenggat insiden): tampilkan berdampingan; keputusan compliance atau legal ([[Matriks kewajiban lintas regulasi BI OJK PDP]]).
- Kriteria juga kebijakan internal dan kerangka (ISO 27001, COBIT); regulasi salah satunya.
- Status `draf` dan `source: asumsi`: pemetaan belum ditinjau pemilik regulasi atau compliance.

## Detail
### Langkah memakai penunjuk
| Langkah | Isi |
|---|---|
| 1. Entitas | Bank umum, PJP non-bank, atau mitra bank? Mulai dari [[Regulasi perbankan OJK]] dan [[Regulasi Bank Indonesia untuk PJP]] |
| 2. Aktivitas | Pilih baris pada tabel di bawah |
| 3. Baca catatan | Buka catatan yang ditunjuk; baca bagian kewajiban kunci dan "yang belum terkonfirmasi" |
| 4. Cek `verified` | Bertanggal berarti sudah dicocokkan sumber; `belum` atau kosong berarti perlu dicek sendiri |
| 5. Tulis ke kertas kerja | Id catatan, tanggal `verified`, rujukan sumber resmi, kriteria yang dipakai |
| 6. Ragu atau konflik | Eskalasi ke compliance atau legal ([[IT compliance]]) |

### Tabel: aktivitas audit TI, pertanyaan kepatuhan, catatan yang dibaca
| Aktivitas audit TI | Pertanyaan kepatuhan (tanpa jawaban di sini) | Catatan yang dibaca |
|---|---|---|
| Menentukan lingkup, frekuensi, dan pelaksana audit TI | Apakah regulator menetapkan frekuensi dan cakupan audit TI? Boleh atau wajib auditor eksternal, dengan syarat apa? | [[PADK OJK 1 2026 penyelenggaraan TI oleh bank umum]] (bagian audit dan kendali intern), [[POJK 11-POJK.03-2022 penyelenggaraan TI oleh bank umum]]; untuk PJP: [[PADG 32 2025 pengaturan industri sistem pembayaran]] dan [[PBI 2 2024 dan PADG 24 2024 keamanan sistem informasi dan ketahanan siber]] |
| Independensi fungsi audit dan komunikasi ke regulator | Bagaimana kedudukan audit intern dan hubungan dengan regulator diatur? | [[POJK 17 Tahun 2023 tentang Penerapan Tata Kelola bagi Bank Umum]] |
| Audit tata kelola TI (komite pengarah, rencana strategis TI) | Struktur dan dokumen apa yang diwajibkan? | [[PADK OJK 1 2026 penyelenggaraan TI oleh bank umum]], [[POJK 17 Tahun 2023 tentang Penerapan Tata Kelola bagi Bank Umum]] |
| Audit manajemen risiko TI dan operasional | Bagaimana risiko TI masuk kerangka risiko bank? Kewajiban pemantauan dan pelaporan apa? | [[POJK 18-POJK.03-2016 manajemen risiko bank umum]], [[POJK 11-POJK.03-2022 penyelenggaraan TI oleh bank umum]] |
| Audit keamanan siber dan ketahanan | Penilaian, uji, dan unit apa yang diwajibkan? Siapa yang independen? | [[SEOJK 29-SEOJK.03-2022 ketahanan dan keamanan siber bank umum]], [[SEOJK 24-SEOJK.03-2023 penilaian maturitas digital bank umum]]; untuk PJP: [[PBI 2 2024 dan PADG 24 2024 keamanan sistem informasi dan ketahanan siber]] |
| Audit respons dan pelaporan insiden | Kapan, ke siapa, dan dalam bentuk apa insiden dilaporkan? Ada lebih dari satu rezim? | [[SEOJK 29-SEOJK.03-2022 ketahanan dan keamanan siber bank umum]], [[Matriks kewajiban lintas regulasi BI OJK PDP]] |
| Audit BCP dan DR | Uji, target pemulihan, dan lokasi cadangan apa yang diwajibkan? | [[POJK 11-POJK.03-2022 penyelenggaraan TI oleh bank umum]], [[POJK 18-POJK.03-2016 manajemen risiko bank umum]] (bagian BCM), [[Matriks kewajiban lintas regulasi BI OJK PDP]], [[BCP dan DR (BIA RTO-RPO strategi latihan)]] |
| Audit penempatan sistem dan data | Syarat lokasi pusat data dan pengecualian apa? | [[PADK OJK 1 2026 penyelenggaraan TI oleh bank umum]] (bagian penempatan sistem elektronik), [[POJK 11-POJK.03-2022 penyelenggaraan TI oleh bank umum]] |
| Audit pihak ketiga dan alih daya TI | Kewajiban klausul kontrak, hak audit, hak akses regulator, dan persetujuan subkontrak apa? | [[POJK 11-POJK.03-2022 penyelenggaraan TI oleh bank umum]], [[Regulasi perbankan OJK]] (hubungan PJP dan bank), [[Audit TI - pihak ketiga dan alih daya laporan SOC dan ISAE 3402]] |
| Audit layanan digital | Pemeriksaan independen dan kewajiban apa untuk layanan digital? | [[POJK 21 Tahun 2023 tentang Layanan Digital oleh Bank Umum]] |
| Audit pengamanan API dan standar teknis pembayaran | Standar teknis dan keamanan apa yang mengikat? | [[Standar teknis dan keamanan SNAP versi 1.0.2]], [[PBI 10 2025 pengaturan industri sistem pembayaran]] |
| Audit pelindungan data pribadi | Dasar pemrosesan, keamanan, dan pemberitahuan kebocoran apa yang berlaku? | [[Regulasi PDP ITE dan PSTE]], [[Ringkasan kewajiban PDP ITE dan PSTE untuk perancang sistem keuangan]], [[Privacy by design RoPA dan DPIA]] |
| Tinjau awal sistem berbasis AI di bank | Panduan atau aturan apa yang ada, dan berstatus mengikat atau tidak? | [[Panduan OJK untuk bank umum - resiliensi digital tata kelola AI media sosial]] |
| Pemetaan kontrol ke ISO 27001 sebagai kriteria pembantu | Apakah kewajiban regulasi sudah punya padanan kontrol? | [[Padanan tematik regulasi ke ISO 27001]], [[ISO 27001 2022 Annex A kontrol]] |
| Pelaporan hasil audit ke regulator | Format, tenggat, dan isi laporan apa yang diwajibkan? | [[PADK OJK 1 2026 penyelenggaraan TI oleh bank umum]] (bagian pelaporan), [[POJK 11-POJK.03-2022 penyelenggaraan TI oleh bank umum]] |

### Status catatan yang ditunjuk (dibaca 2026-11-03 dari frontmatter; cek ulang sebelum dipakai)
| Catatan | status | source | verified |
|---|---|---|---|
| POJK 11-POJK.03-2022 penyelenggaraan TI oleh bank umum | aktif | doc | 2026-10-30 |
| PADK OJK 1 2026 penyelenggaraan TI oleh bank umum | aktif | doc | 2026-10-30 |
| SEOJK 29-SEOJK.03-2022 ketahanan dan keamanan siber bank umum | aktif | doc | 2026-10-30 |
| POJK 18-POJK.03-2016 manajemen risiko bank umum | aktif | doc | 2026-10-30 |
| POJK 17 Tahun 2023 tentang Penerapan Tata Kelola bagi Bank Umum | aktif | doc | 2026-10-30 |
| POJK 21 Tahun 2023 tentang Layanan Digital oleh Bank Umum, SEOJK 24-SEOJK.03-2023 penilaian maturitas digital bank umum | aktif | doc | 2026-10-30 |
| PADG 32 2025 pengaturan industri sistem pembayaran, PBI 2 2024 dan PADG 24 2024 keamanan sistem informasi dan ketahanan siber, PBI 10 2025 pengaturan industri sistem pembayaran, Standar teknis dan keamanan SNAP versi 1.0.2 | aktif | doc | 2026-10-30 |
| Regulasi perbankan OJK, Regulasi Bank Indonesia untuk PJP, Regulasi PDP ITE dan PSTE | aktif | asumsi | 2026-10-30 |
| Matriks kewajiban lintas regulasi BI OJK PDP, Padanan tematik regulasi ke ISO 27001 | aktif | rekomendasi | tidak tercantum (perlakukan sebagai belum) |
| Ringkasan kewajiban PDP ITE dan PSTE untuk perancang sistem keuangan | aktif | asumsi | belum |
| Panduan OJK untuk bank umum - resiliensi digital tata kelola AI media sosial | aktif | asumsi | belum |

Catatan: `verified` bertanggal pada hub tidak otomatis berarti seluruh isi turunannya terverifikasi; baca catatan per peraturan. Peta pemetaan (`map-`) adalah analisis tematik buatan dan memuat pernyataan bahwa belum ditinjau auditor atau penasihat hukum.

### Hal yang sengaja tidak ada di sini
Nomor pasal, tenggat, frekuensi, batas angka, nama sanksi, dan isi kewajiban. Bila dibutuhkan, ambil dari catatan sumber yang `verified` bertanggal, lalu rujuk teks resmi.

### Anti-pattern
Mengutip pasal atau angka dari catatan ini atau dari ingatan; memakai catatan yang `verified: belum` sebagai kriteria temuan tanpa mencocokkan ke teks resmi; menerapkan aturan bank pada PJP non-bank (atau sebaliknya) tanpa menentukan entitas dan hubungan; memilih sendiri satu tenggat di antara beberapa rezim; menganggap padanan ISO sebagai bukti kepatuhan regulasi.

### Kapan jangan
- Butuh isi kewajiban: baca catatan regulasi sumbernya, bukan catatan ini.
- Butuh menentukan regulasi mana yang berlaku atau menafsirkan konflik: compliance atau legal ([[IT compliance]], [[Pemetaan regulasi ke standar dan metode]]).
- Butuh memetakan dan memantau kewajiban sebagai program: lini kedua, bukan audit.
- Butuh opini atau kesimpulan audit: pihak berwenang.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| Status, source, dan verified catatan yang ditunjuk | tak terverifikasi ke sumber resmi (sengaja; dibaca dari frontmatter kit dan hanya data internal, perlu dibaca ulang) | Berkas catatan di knowledge\03-resources\regulasi-ojk-perbankan, regulasi-bi-pjp, regulasi-pdp, pemetaan |
| Keberadaan topik regulasi pada tiap baris (audit TI, siber, pihak ketiga, DR, penempatan sistem, pelaporan, AI) sebagai topik di catatan sumber | tak terverifikasi ke sumber resmi (pemetaan topik dari judul dan bagian catatan, belum ditinjau pemilik regulasi) | - |
| Isi dan angka regulasi | tak dikutip dan tak dicek di catatan ini; ada di catatan sumber | - |

Catatan ini rujukan metode (penunjuk), bukan opini audit atau nasihat hukum.

## Verifikasi (2026-11-05)
Nama, tahun, dan status standar yang dikutip dicek ke sumber resmi atau katalog. Isi praktik umum dalam catatan ditulis dari praktik umum, bukan dikutip dari standar.
- COBIT 2019: https://www.helpnetsecurity.com/2018/11/14/isaca-cobit-2019-framework/
- ISAE 3402: https://www.ifac.org/system/files/publications/files/basis-for-conclusions-isae.pdf
- ISO/IEC 27001:2022: https://www.kiwa.com/en/news/changes--to-isoiec-270012022/
Untuk COBIT, ISAE 3402, dan ISO/IEC 27001 sumbernya sekunder yang konsisten; teks standarnya belum dibaca langsung.
