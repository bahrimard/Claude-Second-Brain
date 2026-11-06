---
node_id: met-itcomp-standar-industri
node_para: resource
title: Standar industri yang sering diminta: PCI DSS, SOC 2, NIST CSF, ISO 27701, ISO 22301
type: method
status: aktif
source: rekomendasi
updated: 2026-11-04
verified: belum
summary: Ringkasan kata sendiri PCI DSS v4.0.1, SOC 2, NIST CSF 2.0, ISO 27701:2025, ISO 22301: versi dan tanggal terverifikasi, kapan relevan untuk fintech, cara memetakan, usaha kasar. Bukan teks standar.
part_of: [IT compliance]
relates: [IT compliance - kerangka kontrol terpadu dan pemetaan, IT compliance - program kepatuhan TI, Manajemen risiko pihak ketiga dan alih daya TI, Operasionalisasi kepatuhan pelindungan data pribadi, Bukti kepatuhan kesiapan audit dan continuous compliance, Audit TI - pihak ketiga dan alih daya laporan SOC dan ISAE 3402, Keluarga standar ISO dan PCI DSS terkait, ISO 27001 2022 ringkasan ISMS, ISO 27001 2022 Annex A kontrol, ISO 27001, Privacy by design RoPA dan DPIA, BCP dan DR (BIA RTO-RPO strategi latihan), Padanan tematik regulasi ke ISO 27001]
---
#pci-dss
## Inti
- **Standar industri bukan hukum**; pilih berdasarkan siapa yang meminta bukti.
- **PCI DSS** hanya bila menyimpan, memproses, atau menyalurkan data kartu. Edisi **v4.0.1** (Juni 2024).
- **SOC 2**: laporan atestasi CPA, bukan sertifikasi. Definisi Type 1 dan 2 **belum terverifikasi**. Exposure draft 2027 (tanggal pengumuman **belum konsisten**).
- **NIST CSF 2.0** (Februari 2024): kerangka sukarela, bukan sertifikasi.
- **ISO/IEC 27701:2025** (sumber DNV) menggantikan 2019; tanggal penarikan **belum tertulis**.
- **ISO 22301:2019 + Amd 1:2024** (**belum terverifikasi langsung**); mengaudit BCMS, bukan sekadar DR.
- **Pemetaan**: satu kerangka pivot ([[IT compliance - kerangka kontrol terpadu dan pemetaan]]). Status patuh ditetapkan pejabat kepatuhan dan hukum.

## Detail
### Ringkasan satu halaman
| Standar | Sifat | Pemberi bukti | Versi dan tanggal (terverifikasi 2026-11-03, lihat jejak) | Relevan untuk fintech bila |
|---|---|---|---|---|
| PCI DSS | Persyaratan keamanan data akun kartu; kontraktual lewat merek kartu dan acquirer | Penilaian mandiri atau asesor sesuai tingkat validasi yang ditetapkan merek atau acquirer | v4.0.1 (11 Jun 2024); v4.0 pensiun 31 Des 2024; persyaratan masa depan efektif 31 Mar 2025 | Ada kartu: menerima, menyimpan, menokenkan, atau menyalurkan data kartu |
| SOC 2 | Laporan CPA atas kontrol penyedia layanan terhadap kriteria kepercayaan | Laporan Type 1 atau Type 2 oleh auditor independen | TSC 2017 revisi points of focus 2022; usulan 2027 masih draf | Kita penyedia layanan bagi korporasi atau bank yang meminta laporan, atau kita menilai vendor ([[Audit TI - pihak ketiga dan alih daya laporan SOC dan ISAE 3402]]) |
| NIST CSF | Kerangka sukarela manajemen risiko siber | Tidak ada sertifikasi; profil dan tier internal | 2.0 (26 Feb 2024) | Perlu kerangka komunikasi ke direksi atau peta kematangan lintas regulasi |
| ISO/IEC 27701 | Standar sistem manajemen informasi privasi | Sertifikasi oleh badan sertifikasi | Edisi 2:2025 (14 Okt 2025, sumber sekunder DNV); menggantikan 2019, tanggal penarikan dan transisi belum diumumkan di sumber yang dibaca | Perlu bukti tata kelola privasi terstruktur ke mitra, atau ingin menyatukan privasi dengan sistem manajemen |
| ISO 22301 | Standar sistem manajemen kelangsungan bisnis | Sertifikasi oleh badan sertifikasi | 2019 + Amd 1:2024 (Feb 2024); edisi 3 tahap draf | Mitra atau regulator mengharapkan BCMS formal; layanan kritikal 24 jam |
| ISO 27001 (pembanding) | Sistem manajemen keamanan informasi | Sertifikasi | 2022 + Amd 1:2024 (Feb 2024) | Pivot pemetaan ([[ISO 27001 2022 ringkasan ISMS]]) |

### PCI DSS
| Aspek | Ringkasan |
|---|---|
| Tujuan | Menjaga data akun pembayaran lewat persyaratan teknis dan operasional |
| Struktur tingkat tinggi | Dua belas kelompok persyaratan utama yang mencakup antara lain jaringan, konfigurasi, perlindungan data tersimpan dan transmisi, malware, pengembangan aman, akses, autentikasi, fisik, log, uji keamanan, dan kebijakan; tiap kelompok punya sub-persyaratan dan prosedur uji. Daftar lengkap dibaca dari dokumen resmi, tidak disalin di sini |
| Dua pendekatan pemenuhan | Pendekatan terdefinisi dan pendekatan kustom (customized approach) untuk memenuhi tujuan kontrol dengan cara lain yang terbukti |
| Ruang lingkup | Lingkungan data pemegang kartu (CDE): orang, proses, dan teknologi yang menyimpan, memproses, atau menyalurkan data akun, ditambah sistem yang terhubung atau dapat memengaruhi keamanannya |
| Menyempitkan ruang lingkup | Segmentasi jaringan, tokenisasi, enkripsi titik ke titik, atau pengalihan halaman pembayaran ke penyedia tervalidasi; segmentasi harus dibuktikan lewat uji |
| Penyedia layanan pihak ketiga | Vendor yang memegang atau memengaruhi data kartu harus dikelola: pembagian tanggung jawab tertulis dan bukti kepatuhan mereka |
| Perubahan v4.0.1 | Revisi terbatas: klarifikasi dan perbaikan, tanpa persyaratan baru atau dihapus |
| Status persyaratan masa depan | Sejak 31 Maret 2025 dianggap berlaku penuh dan diuji dalam asesmen |
| Validasi | Bentuk (kuesioner mandiri atau laporan asesor) dan frekuensi ditentukan merek kartu atau acquirer; konfirmasi ke acquirer |

Untuk fintech Indonesia: QRIS, transfer bank, dan virtual account pada umumnya tidak menyalurkan data kartu; produk yang menerima kartu atau menyimpan nomor kartu memicu PCI DSS. Pastikan dengan acquirer atau asesor, jangan berasumsi.

### SOC 2
| Aspek | Ringkasan |
|---|---|
| Hakikat | Laporan auditor independen (CPA) atas kontrol penyedia layanan; bukan sertifikat |
| Kategori kriteria | Security, Availability, Processing Integrity, Confidentiality, Privacy; organisasi memilih kategori yang relevan bagi layanannya |
| Type 1 | Rancangan kontrol pada satu tanggal |
| Type 2 | Rancangan dan efektivitas operasi sepanjang periode pengamatan |
| Isi laporan | Asersi manajemen, deskripsi sistem, opini auditor, uji dan hasilnya, pengecualian |
| Kapan relevan | Kita penyedia SaaS atau platform ke korporasi atau bank dan mereka meminta bukti; atau kita membaca laporan vendor |
| Perubahan yang akan datang | Exposure draft kriteria 2027: restrukturisasi dan tambahan points of focus (termasuk AI); bila disetujui berlaku untuk perikatan yang dimulai pada atau setelah 31 Desember 2027, dengan adopsi dini diperbolehkan. Pantau hasil komentar |
| Jebakan | Memilih kategori terlalu sempit lalu ditolak pelanggan; periode terlalu pendek; kontrol pelengkap sisi pelanggan tidak dijalankan |

### NIST CSF 2.0
| Fungsi | Maksud (kata sendiri) | Contoh pemakaian di perusahaan |
|---|---|---|
| Govern | Menetapkan konteks, strategi, peran, kebijakan, dan pengawasan risiko siber, termasuk rantai pasok | Tata kelola dan appetite risiko ke direksi |
| Identify | Memahami aset, risiko, dan lingkungan | Inventaris aset dan penilaian risiko |
| Protect | Melindungi lewat kontrol akses, pelatihan, keamanan data dan platform | Kontrol teknis dan prosedur |
| Detect | Menemukan kejadian dan anomali | Pemantauan, log, deteksi |
| Respond | Bertindak saat insiden | Runbook dan komunikasi insiden |
| Recover | Memulihkan layanan dan belajar | DR, tinjauan pasca insiden |

Catatan: Govern adalah tambahan di 2.0. Kerangka ini bersifat sukarela, memakai profil (kondisi sekarang dan target) dan tier; ia tidak diaudit atau disertifikasi. Pemakaian tipikal: peta kematangan lintas kerangka dan bahasa laporan ke dewan. Dewan PCI telah menerbitkan pemetaan PCI DSS v4.0.1 ke CSF 2.0 (Juli 2026) yang dapat dijadikan titik awal.

### ISO/IEC 27701:2025
| Aspek | Ringkasan |
|---|---|
| Hakikat | Persyaratan dan panduan sistem manajemen informasi privasi (PIMS) |
| Perubahan terbesar | Edisi 2025 menjadi standar sistem manajemen mandiri dan menggantikan edisi 2019 (ekstensi 27001/27002). Disusun dari elemen 27701:2019, 27001:2022, dan 27002:2022 serta dirancang agar mudah dipadukan dengan sistem manajemen lain (ISO 9001, 27001, 42001) |
| Peran | Membuktikan tata kelola privasi yang terstruktur; bukan pengganti kepatuhan terhadap UU PDP |
| Kapan relevan | Mitra korporasi atau bank meminta bukti tata kelola privasi; program privasi sudah matang (RoPA, DPIA, hak subjek berjalan, lihat [[Operasionalisasi kepatuhan pelindungan data pribadi]]) |
| Transisi | Halaman DNV yang dibaca (2026-11-04) menyebut aturan transisi IAF belum terbit; ringkasan pencarian vendor lain menyebut tiga tahun (sampai Oktober 2028) dengan angka yang berbeda antarsumber, sehingga tidak dipakai. Tanyakan badan sertifikasi |
| Catatan kit | [[Keluarga standar ISO dan PCI DSS terkait]] dan [[Privacy by design RoPA dan DPIA]] sudah disegarkan pada 2026-11-04 |

### ISO 22301
| Aspek | Ringkasan |
|---|---|
| Hakikat | Persyaratan sistem manajemen kelangsungan bisnis (BCMS): konteks, kepemimpinan, perencanaan, BIA dan risiko, strategi, rencana, latihan, evaluasi, perbaikan |
| Beda dengan DR teknis | DR adalah satu bagian; BCMS mencakup proses bisnis, orang, pemasok, dan komunikasi krisis ([[BCP dan DR (BIA RTO-RPO strategi latihan)]]) |
| Edisi | 2019 dengan Amendment 1:2024 (perubahan terkait iklim pada konteks organisasi); edisi 3 masih draf komite (tahap komentar selesai Mei 2026) |
| Kapan relevan | Mitra atau regulator mengharapkan BCMS formal; layanan pembayaran 24/7 |
| Usaha | Sedang sampai tinggi, bergantung pada kesiapan BIA dan latihan |

### Memilih: kapan masing-masing
| Pemicu | Mulai dari |
|---|---|
| Bank mitra atau regulator meminta bukti keamanan sistem manajemen | ISO 27001 sebagai fondasi, lalu 27701 atau 22301 bila diminta |
| Korporasi pelanggan meminta laporan kontrol | SOC 2 Type 2 (Type 1 sebagai langkah awal) |
| Menyentuh data kartu | PCI DSS; kurangi ruang lingkup dulu |
| Direksi butuh gambaran kematangan siber | NIST CSF profil |
| Tuntutan privasi dari mitra global atau pelanggan | ISO 27701 setelah program privasi berjalan |
| Layanan kritikal 24/7 dan sorotan ketahanan | ISO 22301 plus program uji DR yang ada |

### Cara memetakan
1. Pilih pivot (matriks kontrol internal atau Annex A 27001) dan nomori kontrol sendiri.
2. Petakan setiap standar ke kontrol internal, bukan sebaliknya; catat tingkat kecocokan (penuh, sebagian, tidak ada).
3. Satu bukti dipakai ulang untuk banyak kerangka ([[Bukti kepatuhan kesiapan audit dan continuous compliance]]).
4. Catat kekhususan yang tidak terpetakan, misalnya ruang lingkup CDE untuk PCI atau periode pengamatan untuk SOC 2.
5. Tinjau pemetaan saat standar berubah versi. Matriks dan templatnya di [[IT compliance - kerangka kontrol terpadu dan pemetaan]]; padanan tematik regulasi Indonesia ke 27001 ada di [[Padanan tematik regulasi ke ISO 27001]].

### Usaha dan biaya kasar
Tidak ada angka rupiah di sini: biaya sangat bergantung pada ruang lingkup, ukuran, dan penyedia. Gunakan peringkat relatif dan minta penawaran.
| Standar | Usaha relatif | Komponen biaya | Perkiraan waktu bila mulai dari nol (kasar, tak terverifikasi) |
|---|---|---|---|
| ISO 27001 sebagai fondasi | Sedang-tinggi | Konsultan opsional, waktu tim, badan sertifikasi, audit surveilans | Beberapa bulan sampai satu tahun lebih |
| ISO 27701 setelah 27001 dan program privasi | Sedang | Waktu tim privasi, badan sertifikasi | Beberapa bulan |
| ISO 22301 | Sedang-tinggi | BIA, latihan, badan sertifikasi | Beberapa bulan |
| SOC 2 Type 1 | Sedang | Persiapan kontrol, honor auditor | Beberapa bulan |
| SOC 2 Type 2 | Tinggi | Periode pengamatan (bulan), honor auditor, otomasi bukti | Setelah Type 1 plus periode pengamatan |
| PCI DSS | Rendah (ruang lingkup kecil, misalnya hanya pengalihan ke pihak tervalidasi) sampai sangat tinggi (menyimpan data kartu) | Asesor, pemindaian ASV, pentest, segmentasi | Sangat bergantung pada ruang lingkup |
| NIST CSF profil | Rendah-sedang | Waktu workshop | Minggu sampai beberapa bulan |

### Anti-pattern
- Mengejar sertifikat sebagai tujuan, bukan sebagai bukti hasil kontrol yang nyata.
- Mengerjakan PCI DSS, SOC 2, dan ISO sebagai tiga proyek terpisah dengan bukti terpisah.
- Menyebut "sudah PCI compliant" dari kuesioner mandiri tanpa menanyakan tingkat validasi yang diwajibkan acquirer.
- Memakai ringkasan di catatan ini sebagai ganti membaca standar resmi sebelum asesmen.
- Menandatangani janji kontrak kepada mitra ("kami sesuai SOC 2") tanpa laporan.

### Kapan jangan
- Jangan mengejar PCI DSS bila tidak ada data akun kartu; persempit atau hindari data kartu.
- Jangan memulai SOC 2 Type 2 sebelum kontrol stabil minimal satu periode kerja; mulai dari Type 1 atau penilaian kesiapan.
- Jangan memulai ISO 27701 sebelum RoPA, DPIA, dan hak subjek berjalan.
- Jangan menjadikan NIST CSF sebagai "sertifikasi"; ia tidak punya mekanisme itu.

### Jejak verifikasi (2026-11-03, diakses 2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| PCI DSS v4.0.1 terbit 11 Juni 2024, revisi terbatas tanpa persyaratan baru atau dihapus | cocok | https://blog.pcisecuritystandards.org/just-published-pci-dss-v4-0-1 |
| PCI DSS v4.0 pensiun 31 Desember 2024; persyaratan masa depan efektif 31 Maret 2025 | cocok | https://blog.pcisecuritystandards.org/just-published-pci-dss-v4-0-1 |
| Dari 64 persyaratan baru, 51 bertanggal masa depan; v3.2.1 pensiun 31 Maret 2024; PCI DSS v4.x versi berlaku | cocok | https://blog.pcisecuritystandards.org/now-is-the-time-for-organizations-to-adopt-the-future-dated-requirements-of-pci-dss-v4-x |
| RFC atas v4.0.1 dibuka 3 Juni sampai 20 Juli 2026 dan menandai dimulainya iterasi berikutnya; belum ada nama versi baru | cocok (belum ada pengumuman versi baru pada daftar tulisan PCI SSC yang dibaca) | https://blog.pcisecuritystandards.org/request-for-comments-pci-data-security-standard-pci-dss-v4.0.1 ; https://blog.pcisecuritystandards.org/topic/pci-dss |
| Pemetaan PCI DSS v4.0.1 ke NIST CSF 2.0 terbit 23 Juli 2026 | cocok (judul dan tanggal pada daftar tulisan; isi tak dibaca) | https://blog.pcisecuritystandards.org/topic/pci-dss |
| PCI DSS: dua belas kelompok persyaratan utama, pendekatan kustom, cakupan CDE, validasi oleh acquirer atau merek | tak terverifikasi (dokumen standar dan At a Glance tidak dapat diakses: 403; jumlah tujuan di sumber sekunder simpang siur, tidak ditulis) | https://docs-prv.pcisecuritystandards.org/PCI%20DSS/Supporting%20Document/PCI-DSS-v4-0-At-A-Glance.pdf |
| NIST CSF 2.0 dirilis 26 Februari 2024; enam fungsi Govern, Identify, Protect, Detect, Respond, Recover; Govern tambahan baru; versi terkini 2.0 | cocok | https://www.nist.gov/news-events/news/2024/02/nist-releases-version-20-landmark-cybersecurity-framework ; https://www.nist.gov/cyberframework |
| CSF tanpa sertifikasi; profil dan tier | tak terverifikasi (dokumen CSF 2.0 tidak terbaca; PDF terunduh tetapi tak terurai) | https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf |
| SOC 2: lima kategori (Security, Availability, Processing Integrity, Confidentiality, Privacy) | cocok | https://www.aicpa-cima.com/resources/download/2017-trust-services-criteria-with-revised-points-of-focus-2022 |
| TSC 2017 dengan revisi points of focus 2022 sebagai kriteria berlaku | cocok (judul dokumen resmi); status "masih berlaku saat ini" tak dinyatakan tegas di halaman, disimpulkan | https://www.aicpa-cima.com/resources/download/2017-trust-services-criteria-with-revised-points-of-focus-2022 |
| Exposure draft TSC 2027 diumumkan 26 Okt 2026 (menurut halaman AICPA); komentar sampai 15 Jan 2027; bila disetujui berlaku untuk perikatan mulai 31 Des 2027 atau setelahnya; adopsi dini boleh | cocok | https://www.aicpa-cima.com/news/article/aicpa-proposes-update-of-soc-2-r-trust-services-criteria-to-enhance-the-relevance-usability-and-value-of-cpas-reports |
| SOC 2 Type 1 = pada tanggal tertentu; Type 2 = menguji efektivitas operasi sepanjang periode | tak terverifikasi (hanya ringkasan hasil pencarian atas materi AICPA; halaman tidak menyatakannya saat dibuka) | https://www.aicpa-cima.com/resources/download/illustrative-service-auditors-soc-2-r-type-2-report |
| SOC 2 adalah laporan CPA, bukan sertifikasi; kategori dipilih sesuai layanan | tak terverifikasi (halaman AICPA yang dibaca tidak menyatakannya eksplisit) | - |
| ISO/IEC 27701:2025 dirilis 14 Oktober 2025; berdiri sendiri; menggantikan edisi 2019 | cocok pada sumber sekunder (dua halaman DNV, badan sertifikasi, dibaca 2026-11-04); halaman iso.org tetap 403, jadi belum dicocokkan ke ISO | https://www.dnv.com/news/2025/iso-iec-27701-standard-update-release/ ; https://www.dnv.com/assurance/Management-Systems/new-iso/transition/revision-of-iso-iec-27701/ ; https://www.iso.org/standard/27701 |
| Edisi 2019 "ditarik 14 Okt 2025" (klaim lama di catatan ini) | **tak terverifikasi, diturunkan**: DNV hanya menulis edisi 2025 "menggantikan" 2019; tanggal penarikan tidak tertulis | https://www.dnv.com/assurance/Management-Systems/new-iso/transition/revision-of-iso-iec-27701/ |
| Masa transisi sertifikasi 27701:2019 ke 2025 | tak terverifikasi (DNV: aturan IAF belum terbit; sumber vendor lain tidak sepakat, tiga tahun atau 24 sampai 36 bulan) | https://www.dnv.com/news/2025/iso-iec-27701-standard-update-release/ |
| ISO 22301:2019 dengan Amd 1:2024 (Feb 2024, perubahan iklim); edisi 3 tahap CD, komentar selesai 2026-05-10 | tak terverifikasi (halaman iso.org gagal diakses: 403; keterangan hanya dari ringkasan hasil pencarian) | https://www.iso.org/standard/88412.html ; https://www.iso.org/standard/93606.html |
| ISO/IEC 27001:2022 dengan Amd 1:2024 (Feb 2024) | tak terverifikasi (halaman iso.org gagal diakses: 403; keterangan hanya dari ringkasan hasil pencarian) | https://www.iso.org/standard/88435.html |
| Peringkat usaha, perkiraan waktu, dan relevansi QRIS, transfer, dan VA terhadap kartu | tak terverifikasi (perkiraan praktik) | - |

Catatan ini rujukan metode, bukan nasihat hukum atau pernyataan kepatuhan, dan bukan pengganti teks resmi standar; status patuh ditetapkan pejabat kepatuhan dan hukum.

## Verifikasi (2026-11-05): belum
Catatan sudah menandai SOC 2 dan ISO 22301 sebagai tak terverifikasi (lihat tabel jejak di dalam catatan). Tetap belum sampai dua rujukan itu dibaca langsung.
Status `verified` tetap belum sampai alasan ini tertutup.

## Verifikasi (2026-11-06): pembaruan
Pembaruan: SOC 2, ISO 22301 Amd 1:2024, NIST CSF 2.0, PCI DSS v4.0.1, dan ISO 27701:2025 sudah cocok. Yang masih belum: klaim ISO 22301 'edisi 3 tahap draf' belum pasti.

## Verifikasi (2026-11-06): pembaruan lanjutan
Pembaruan (2026-11-06): beberapa klaim kini didukung sumber, satu tanggal bertentangan dengan halaman resmi, dan definisi SOC 2 belum terbukti dari AICPA. `verified` tetap belum. Klaim "SOC 2 cocok" pada pembaruan sebelumnya hanya berlaku untuk judul TSC 2017 dengan revisi 2022; definisi Type 1 dan Type 2 belum terbukti.

Didukung:
- ISO 22301:2019/Amd 1:2024 bertajuk "Climate action changes", terbit Februari 2024 (daftar ISO: https://www.iso.org/standard/88412.html; tanggal 23 Februari 2024 dari sumber sekunder BIS).
- ISO/IEC 27001:2022/Amd 1:2024 terbit 2024-02 dan berstatus berlaku (daftar ISO: https://www.iso.org/standard/88435.html). Baris 27001 pada tabel jejak kini cocok.
- ISO 22301 edisi 3 masih Committee Draft (ISO/CD), komentar ditutup 10 Mei 2026 menurut sumber sekunder (https://committee.iso.org/standard/93606.html). Tahap terkini belum dipastikan, mungkin sudah DIS.
- PCI DSS v4.0.1 memiliki dua belas persyaratan utama dan dua pendekatan, terdefinisi dan kustom (sumber sekunder: https://www.usd.de/en/customized-approach-pci-dss-v4-0-1-in-practice/). Dokumen PCI SSC tidak terbuka (403).
- NIST CSF 2.0 enam fungsi dan tanggal 26 Februari 2024 (https://www.nist.gov/news-events/news/2024/02/nist-releases-version-20-landmark-cybersecurity-framework). Dokumen CSWP 29 tidak terbaca di alat ini.

Tidak cocok (perlu dicek kepatuhan):
- Tanggal exposure draft TSC 2027: catatan menulis diumumkan 28 Oktober 2026, sedangkan halaman AICPA (https://www.aicpa-cima.com/topic/audit-assurance/audit-and-assurance-greater-than-soc-2) menyebut exposure draft bertanggal 26 Oktober 2026. Tanggal di catatan perlu diperiksa ke rilis AICPA asli.

Belum terbukti:
- SOC 2 Type 1 (desain pada satu tanggal) dan Type 2 (desain dan efektivitas operasi selama periode): hanya dari blog vendor. Halaman AICPA yang dibuka tidak menyatakannya. Rentang periode 3 sampai 12 bulan juga hanya dari vendor.
- SOC 2 sebagai laporan atestasi CPA, bukan sertifikasi: halaman AICPA yang dibuka tidak menyatakannya.
- NIST CSF bersifat sukarela dan bukan checklist atau sertifikasi: hanya dari praktisi. Dokumen NIST primer belum terbaca.
- Pemetaan PCI DSS ke CSF 2.0 (Juli 2026): hanya judul dari daftar tulisan PCI SSC; isinya tidak dibaca.
- Jumlah sub-persyaratan PCI DSS: sumber berbeda (sekitar 300 atau lebih dari 400). Catatan tepat karena tidak menyebut angka.
- Usaha relatif dan perkiraan waktu: praktik umum tanpa angka rupiah, sesuai label di catatan.

## Verifikasi (2026-11-06): pembaruan lanjutan (3)
Pembaruan (2026-11-06): tanggal exposure draft TSC 2027 belum konsisten antar-halaman AICPA. Rilis berita AICPA berdateline 28 Oktober 2026 (komentar sampai 15 Januari 2027, efektif untuk perikatan mulai 31 Desember 2027), sedangkan halaman topik AICPA menyebut 26 Oktober 2026. Definisi Type 1 dan Type 2 tidak ditemukan di dua halaman AICPA yang dibuka, dan "bukan sertifikasi" tidak dinyatakan. `verified` tetap belum.

| Klaim | Hasil | Sumber |
|---|---|---|
| Exposure draft TSC 2027 diumumkan 28 Okt 2026; komentar s.d. 15 Jan 2027; efektif perikatan mulai 31 Des 2027 | cocok (dateline dan kutipan rilis berita); tanggal 26 Okt di halaman topik tidak konsisten, perlu rilis asli | https://www.aicpa-cima.com/news/article/aicpa-proposes-update-of-soc-2-r-trust-services-criteria-to-enhance-the-relevance-usability-and-value-of-cpas-reports ; https://www.aicpa-cima.com/topic/audit-assurance/audit-and-assurance-greater-than-soc-2 |
| SOC 2 adalah laporan atestasi CPA, bukan sertifikasi | sebagian: halaman AICPA menyebut CPA dapat diminta memeriksa dan melaporkan kontrol organisasi layanan; istilah "atestasi" dan "bukan sertifikasi" tidak dinyatakan | https://www.aicpa-cima.com/resources/article/explore-soc-for-service-organizations-information-for-cpas |
| SOC 2 Type 1 (desain pada satu tanggal) dan Type 2 (desain dan efektivitas selama periode) | belum terbukti: istilah tidak muncul di halaman AICPA yang dibuka; hanya contoh laporan Type 2 dan ringkasan pencarian | https://www.aicpa-cima.com/topic/audit-assurance/audit-and-assurance-greater-than-soc-2 |

Belum diperiksa di putaran ini: PCI DSS, NIST CSF, ISO 27701, dan ISO 22301 (teks resmi).

## Status (2026-11-06)
Dilewati atas permintaan pemilik. Tetap `verified: belum` dan tidak dihapus: catatan ini masih dirujuk 4 catatan lain, jadi belum ada dasar penghapusan (aturan H24 mensyaratkan tidak ada keterkaitan sama sekali). Penghapusan hanya dilakukan setelah pemilik mengonfirmasi secara eksplisit.
