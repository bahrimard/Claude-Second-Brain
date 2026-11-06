---
node_id: met-itaudit-kerangka-standar
node_para: resource
title: Audit TI - kerangka, standar, independensi, dan kriteria
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-06
summary: Assurance lawan konsultasi, tiga lini, independensi, piagam audit, etika, peta standar (GIAS 2024, ITAF 5, COBIT 2019, ISO 19011:2026), jenis audit TI, serta peran kriteria dan lingkup penugasan.
part_of: [IT audit]
relates: [Audit TI - perencanaan berbasis risiko scoping walkthrough dan RCM, Audit TI - temuan peringkat risiko laporan dan tindak lanjut, Audit TI - IT General Controls (akses perubahan operasi pengembangan), Audit TI - program audit ringkas per domain, IT compliance, QA Lead dan manajemen pengujian, COBIT 2019 dan TOGAF, ISO 27001, ISO 27001 2022 ringkasan ISMS, Manajemen risiko berbasis ISO 31000]
---
## Inti
- **Audit TI adalah assurance independen**: menilai bukti terhadap kriteria lalu menyimpulkan. **Konsultasi (advisory) punya aturan independensi berbeda**; tetapkan jenisnya sejak awal.
- **Kriteria menentukan temuan.** Tanpa kriteria memadai, tidak ada temuan yang sah.
- **Independensi dijaga lewat struktur dan perilaku**: pelaporan fungsional ke dewan atau komite audit.
- **Opini dan rating milik auditor berwenang dan komite audit.** Asisten menyajikan metode, bukan menyatakan sistem nyata "efektif".
- **Standar berbeda fungsi**: GIAS wajib bagi audit internal; ITAF kerangka TI; COBIT kriteria tata kelola, bukan standar audit; ISO 19011 panduan, bukan sertifikasi.
- **Edisi berubah cepat**: per 2026-11-03 tercatat GIAS 2024, ITAF 5, ISO 19011:2026, Three Lines Model 2026; catat edisi di kertas kerja.
- Ringkasan dengan kata sendiri; teks standar berlisensi tidak disalin.

## Detail
### Assurance lawan konsultasi
| Aspek | Assurance | Konsultasi (advisory) |
|---|---|---|
| Tujuan | Penilaian objektif untuk pihak yang berkepentingan, menghasilkan kesimpulan | Nasihat atas permintaan pihak yang meminta |
| Kriteria | Wajib diidentifikasi dan disepakati | Bisa tidak formal, tergantung kesepakatan |
| Penilaian risiko dan program kerja | Terdokumentasi | Bisa lebih ringan bila disepakati |
| Kesimpulan | Memuat penilaian efektivitas tata kelola, risiko, kontrol | Selaras tujuan dan lingkup yang disepakati |
| Risiko independensi | Tidak boleh menilai hal yang pernah dirancang atau dimiliki auditor | Boleh, tetapi benturan diungkapkan sebelum menerima |
| Contoh TI | Audit akses dan perubahan, audit kontrol aplikasi | Review desain kontrol proyek sebelum go-live |

Aturan praktis: setelah auditor memberi nasihat atas desain, assurance atas hal yang sama menanggung risiko menilai pekerjaan sendiri. Pisahkan orang, jeda, atau gunakan pihak lain.

### Tiga lini (Three Lines Model)
| Lini | Peran | Contoh pada TI |
|---|---|---|
| Dewan (badan tata kelola) | Pengawasan, memberi mandat dan sumber daya | Dewan atau komite audit; mengesahkan piagam |
| Lini pertama | Memiliki dan mengelola risiko, merancang dan menjalankan kontrol | Tim TI, pemilik aplikasi, pemilik proses bisnis |
| Lini kedua | Keahlian, dukungan, pemantauan, tantangan | Manajemen risiko, kepatuhan, keamanan informasi ([[IT compliance]]) |
| Lini ketiga | Assurance independen dan objektif, serta nasihat tanpa mengambil tanggung jawab manajemen | Audit internal TI |
| Penyedia lain | Auditor eksternal, regulator, penyedia pihak ketiga | Laporan SOC, pemeriksaan regulator |

Intinya: independensi lini ketiga bukan isolasi. Auditor perlu memahami dan berkoordinasi dengan lini lain, sambil tetap bertanggung jawab atas kesimpulannya sendiri. Fungsi audit internal dapat mengandalkan hasil penyedia assurance lain, dengan pertimbangan sendiri.

### Independensi dan objektivitas
| Aspek | Praktik |
|---|---|
| Independensi organisasi | Pelaporan fungsional ke dewan atau komite audit; kepala audit mengonfirmasi independensi kepada dewan minimal setahun sekali |
| Objektivitas individu | Sikap tidak memihak dan bebas bias: bias menilai pekerjaan sendiri, bias keakraban, prasangka |
| Jeda penilaian | Objektivitas dianggap terganggu bila auditor memberi assurance atas aktivitas yang menjadi tanggung jawabnya dalam 12 bulan terakhir |
| Benturan | Hadiah dan keuntungan yang dapat dianggap memengaruhi dilarang; ungkapkan potensi gangguan |
| Peran ganda kepala audit | Bila ada peran non-audit, dicatat di piagam; area itu mendapat assurance dari pihak independen |
| Contoh TI | Auditor yang pernah menjadi administrator database, atau ikut menyusun kebijakan akses, tidak menguji hal itu dalam jeda yang berlaku |

Hal kecil yang sering lolos: auditor TI menerima akses admin atau menjalankan perubahan "sekadar membantu", lalu mengaudit sistem yang sama. Hindari; pakai akses baca saja dan minta pemilik sistem yang menjalankan.

### Piagam audit (audit charter)
Piagam adalah dokumen dasar yang mengesahkan fungsi audit. Isi minimum: tujuan audit internal, komitmen mematuhi standar, mandat (lingkup, jenis layanan, harapan dewan atas dukungan manajemen), serta posisi organisasi dan jalur pelaporan. Kepala audit menyusun dan mendiskusikannya dengan dewan dan manajemen senior; dewan menyetujuinya dan meninjaunya berkala. Piagam yang baik juga memuat hak akses ke catatan, personel, dan sistem; tanpa hak akses itu, auditor TI tidak bisa menguji.

### Kode etik dan perilaku profesional
| Prinsip | Wujud pada audit TI |
|---|---|
| Integritas dan keberanian profesional | Melaporkan selisih yang tidak populer; tidak menghapus temuan karena tekanan |
| Perilaku sah dan etis | Tidak mengakses data di luar lingkup; tidak melanggar kebijakan atau hukum saat menguji |
| Objektivitas | Lihat bagian independensi |
| Kompetensi dan pengembangan berkelanjutan | Auditor memahami teknologi yang diaudit; bila tidak, pakai ahli yang dipimpin dan disupervisi |
| Kecermatan profesional dan skeptisisme | Menanyakan bukti, tidak menerima penjelasan tanpa pembuktian |
| Perlindungan informasi | Kerahasiaan data sistem, retensi dan pembuangan kertas kerja sesuai hukum dan kebijakan ([[Audit TI - bukti prosedur sampling dan kertas kerja]]) |

### Peta standar dan panduan
| Dokumen | Fungsi | Status (akses 2026-11-03) |
|---|---|---|
| Global Internal Audit Standards (GIAS) 2024 | Standar wajib bagi fungsi audit internal; lima domain (tujuan; etika dan profesionalisme; tata kelola fungsi; pengelolaan fungsi; pelaksanaan layanan), 15 prinsip, tiap standar berisi persyaratan, pertimbangan penerapan, contoh bukti kesesuaian | Terbit 2024-01-09, berlaku 2025-01-09 |
| Topical Requirement (mis. siber) | Persyaratan wajib atas topik tertentu saat memberi assurance | Siber berlaku sejak Februari 2026 |
| Global Technology Audit Guide (GTAG) | Panduan tidak wajib khusus TI (mis. perubahan TI, kontrol aplikasi, tata kelola TI, proyek TI, operasi siber) | Cek edisi tiap panduan sebelum dipakai |
| ITAF (ISACA) | Kerangka praktik profesional audit dan assurance TI: peran, etika, perilaku, kompetensi, istilah, panduan perencanaan, pelaksanaan, pelaporan | Edisi 5 terbit Februari 2026 (menggantikan edisi 2020) |
| COBIT 2019 (ISACA) | Kerangka tata kelola dan manajemen TI: 40 sasaran dalam lima domain (EDM, APO, BAI, DSS, MEA); dipakai sebagai kriteria, bukan standar audit | Rujuk [[COBIT 2019 dan TOGAF]] |
| ISO 19011 | Panduan audit sistem manajemen: prinsip audit, pengelolaan program audit, pelaksanaan, kompetensi auditor; bukan untuk sertifikasi | Edisi ke-4 terbit 2026, edisi 2018 ditarik |
| ISO 27001 dan sejenisnya | Kriteria pada audit sistem manajemen keamanan | Rujuk [[ISO 27001]] |

Cara memakai: GIAS menentukan **bagaimana fungsi audit bekerja**; ITAF dan GTAG menerapkannya pada TI; COBIT, ISO 27001, kebijakan internal, dan regulasi menjadi **kriteria**; ISO 19011 berguna untuk audit sistem manajemen dan program audit. Standar mana yang mengikat tergantung mandat organisasi dan piagam. Sertifikasi seperti CISA menunjukkan kompetensi, bukan standar kerja.

### Jenis audit TI
| Jenis | Fokus | Kriteria tipikal | Lanjut ke |
|---|---|---|---|
| ITGC | Akses, perubahan, operasi, pengembangan sistem | Kebijakan TI, COBIT, ISO 27001 | [[Audit TI - IT General Controls (akses perubahan operasi pengembangan)]] |
| Aplikasi | Input, proses, output, interface, kontrol otomatis, laporan | Spesifikasi proses, kebijakan, kontrol kunci | [[Audit TI - kontrol aplikasi keandalan data dan laporan EUC analitik data]] |
| Infrastruktur | OS, basis data, jaringan, cloud, konfigurasi | Standar konfigurasi, benchmark, kebijakan | [[Audit TI - program audit ringkas per domain]] |
| Proyek dan SDLC | Tata kelola proyek, desain, pengujian, migrasi, go-live | Metodologi proyek, [[Secure SDLC - keamanan dalam siklus pengembangan]] | [[Audit TI - program audit ringkas per domain]] |
| Kepatuhan | Kepatuhan pada regulasi dan kewajiban kontrak | Regulasi, kontrak, kebijakan | [[IT compliance]] |
| Siber | Tata kelola keamanan, pencegahan, deteksi, respons | Kerangka keamanan, topical requirement siber | [[Audit TI - program audit ringkas per domain]] |
| Pihak ketiga | Penyedia layanan dan layanan terkelola | Kontrak, laporan SOC | [[Audit TI - pihak ketiga dan alih daya laporan SOC dan ISAE 3402]] |

Satu penugasan sering menggabungkan beberapa jenis (mis. audit aplikasi plus ITGC pendukungnya). Lingkup tertulis menjelaskan mana yang masuk.

### Kriteria dan lingkup
| Hal | Praktik |
|---|---|
| Sumber kriteria | Internal (kebijakan, prosedur, target); eksternal (hukum, regulasi, kontrak); praktik otoritatif (kerangka, standar, tolok ukur); praktik organisasi yang mapan; ekspektasi dari desain kontrol |
| Kriteria memadai | Relevan, selaras sasaran, menghasilkan perbandingan andal; bila tidak memadai, sepakati kriteria yang sesuai dengan manajemen atau dewan |
| Tujuan penugasan | Pernyataan tujuan dan sasaran spesifik, termasuk yang diwajibkan regulasi |
| Lingkup | Batas dan fokus: aktivitas, lokasi, proses, sistem, komponen, periode |
| Pembatasan lingkup | Kendala sumber daya atau akses; dibahas dengan manajemen, dieskalasi ke dewan bila tidak selesai |
| Perubahan lingkup | Boleh saat bukti menuntut, tetapi dicatat dan disetujui kepala audit |

Contoh lingkup yang jelas: "Pengujian akses pengguna dan perubahan aplikasi X, periode 1 Jan sampai 30 Jun, termasuk basis data produksi dan lingkungan pendukungnya; di luar lingkup: pengembangan aplikasi Y." Lingkup yang tidak menyebut periode dan sistem hampir pasti diperdebatkan di akhir.

### Anti-pattern
Memakai COBIT atau ISO sebagai "daftar wajib" tanpa memilah mana yang relevan bagi lingkup; menyamakan audit kepatuhan dengan memeriksa dokumen saja; menandatangani opini tanpa piagam, mandat, dan kriteria; menyalin kerangka lintas organisasi tanpa menyesuaikan risiko; auditor menjadi pemilik tindak lanjut; mengabaikan edisi standar.

### Kapan jangan
- Pengujian teknis kontrol tertentu: [[Audit TI - IT General Controls (akses perubahan operasi pengembangan)]], [[Audit TI - kontrol aplikasi keandalan data dan laporan EUC analitik data]].
- Merancang program kepatuhan: [[IT compliance]].
- Keputusan kualitas rilis: [[QA Lead dan manajemen pengujian]].
- Pernyataan kesesuaian dengan standar tertentu: baca teks resmi edisi yang berlaku, jangan bersandar pada ringkasan ini.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| GIAS terbit 2024-01-09; lima domain; 15 prinsip; tiap standar berisi persyaratan, pertimbangan penerapan, contoh bukti kesesuaian | cocok | https://www.theiia.org/en/standards/2024-standards/global-internal-audit-standards/ ; teks lengkap: https://www.theiia.org/globalassets/site/standards/editable-versions/globalinternalauditstandards_2024january9_editable.pdf |
| GIAS berlaku 2025-01-09; IPPF 2017 berlaku sampai 2025-01-08 | cocok (dari ringkasan hasil pencarian domain resmi; halaman rilis tidak dibuka penuh) | https://www.theiia.org/en/content/communications/press-releases/2025/january/the-iia-celebrates-the-effective-date-of-the-global-internal-audit-standards/ |
| Isi minimum piagam; peran dewan menyetujui piagam (Standar 6.2) | cocok | PDF GIAS di atas |
| Independensi organisasi dikonfirmasi tiap tahun, peran non-audit kepala audit dicatat di piagam (Standar 7.1) | cocok | PDF GIAS di atas |
| Objektivitas dianggap terganggu bila memberi assurance atas aktivitas yang menjadi tanggung jawab dalam 12 bulan terakhir (Standar 2.2) | cocok | PDF GIAS di atas |
| Kriteria: sumber dan kecukupan, eskalasi pembatasan lingkup ke dewan, perubahan lingkup disetujui kepala audit (Standar 13.3 dan 13.4) | cocok | PDF GIAS di atas |
| Topical Requirement siber berlaku 2026-02-05, wajib untuk assurance | cocok (dari ringkasan hasil pencarian domain resmi) | https://www.theiia.org/en/standards/2024-standards/topical-requirements/cybersecurity/ |
| Three Lines Model: pernyataan posisi 2026 menggantikan makalah sebelumnya; peran lini; independensi bukan isolasi; koordinasi dan ketergantungan | cocok (teks PDF pernyataan posisi dibaca; tanggal terbit 2026-07-08 dari daftar halaman IIA) | https://www.theiia.org/en/resources/statements-of-position/ ; https://www.theiia.org/globalassets/site/resources/statements-of-position/tlm_assurance_advice_support_effective_gov_en.pdf |
| ITAF edisi 5 dirilis 2026-02-26, edisi sebelumnya 2020; cakupan peran, etika, kompetensi, istilah, panduan perencanaan sampai pelaporan | dikoreksi (edisi 4 tahun 2020 sudah digantikan edisi 5; struktur internal edisi 5 tidak terbaca) | https://www.isaca.org/about-us/newsroom/press-releases/2026/isaca-launches-future-ready-it-audit-framework-update-to-strengthen-digital-trust |
| COBIT 2019: 40 sasaran, lima domain (EDM, APO, BAI, DSS, MEA) | cocok (dari ringkasan hasil pencarian domain resmi) | https://www.isaca.org/resources/cobit |
| ISO 19011 edisi ke-4 terbit 2026-05, menggantikan edisi 2018 (ditarik); panduan, bukan sertifikasi | dikoreksi (edisi 2018 yang umum diacu sudah ditarik) | https://committee.iso.org/standard/19011 |
| ISO 19011: tujuh prinsip audit dan perubahan isi edisi 2026 | tak terverifikasi (halaman iso.org ditolak 403; ringkasan sekunder saja) | - |
| GTAG yang ada: perubahan TI (edisi ke-3), tata kelola TI, proyek TI, operasi siber, respons insiden siber | cocok (judul ada di theiia.org; edisi dan status terbaru tak diperiksa) | https://www.theiia.org/globalassets/documents/content/articles/guidance/gtag/gtag-it-change-management/gtag_it_change_management_3rd-edition.pdf |
| Daftar jenis audit TI (ITGC, aplikasi, infrastruktur, proyek, kepatuhan, siber, pihak ketiga) | tak terverifikasi (klasifikasi praktik umum, bukan klaim standar) | - |
| Sertifikasi CISA menunjukkan kompetensi, bukan standar kerja | tak terverifikasi (pernyataan interpretatif) | - |

## Verifikasi (2026-11-05): belum
Standar ISO 19011:2026 belum pasti. Katalog standar menyebut terbit Mei 2026, tetapi halaman ISO yang terbaca masih berstatus 'Under publication'. Perlu cek ulang di iso.org.
Status `verified` tetap belum sampai alasan ini tertutup.

## Verifikasi (2026-11-06)
Kriteria: setiap standar yang dikutip dicek ke sumber resmi atau sumber sekunder yang konsisten. Isi praktik umum dalam catatan ditulis dari praktik umum, bukan dikutip dari standar.
- ISO 19011:2026 (Edition 4, terbit Mei 2026; ISO 19011:2018 sudah withdrawn): https://www.iso.org/standard/19011
- IIA Global Internal Audit Standards (efektif 9 Januari 2025): https://www.theiia.org/en/content/communications/press-releases/2025/january/the-iia-celebrates-the-effective-date-of-the-global-internal-audit-standards/
- ISACA ITAF 5 (dirilis 26 Februari 2026): https://www.isaca.org/about-us/newsroom/press-releases/2026/isaca-launches-future-ready-it-audit-framework-update-to-strengthen-digital-trust
- COBIT 2019 (ISACA) - sumber sekunder: https://www.helpnetsecurity.com/2018/11/14/isaca-cobit-2019-framework/
