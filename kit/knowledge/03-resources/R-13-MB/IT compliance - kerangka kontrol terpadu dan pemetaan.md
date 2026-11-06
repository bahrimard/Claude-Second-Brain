---
node_id: met-itcomp-kerangka-kontrol-pemetaan
node_para: resource
title: IT compliance - kerangka kontrol terpadu dan pemetaan
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-06
summary: Kerangka kontrol terpadu (UCF): uji sekali patuhi banyak; memetakan kontrol ke ISO 27001, COBIT, NIST CSF, PCI DSS, SOC 2, regulasi; matriks, harmonisasi, pemilik, kematangan ringkas.
part_of: [IT compliance]
relates: [ISO 27001 2022 ringkasan ISMS, ISO 27001 2022 Annex A kontrol, ISO 27001 klausul 4 sampai 10, ISO 27001, COBIT 2019 dan TOGAF, Tata kelola risiko data dan privasi, Manajemen risiko berbasis ISO 31000, Padanan tematik regulasi ke ISO 27001, Matriks kewajiban lintas regulasi BI OJK PDP, Pemetaan regulasi ke standar dan metode, IT compliance - register kewajiban dan perubahan regulasi, IT compliance - program kepatuhan TI, Standar industri yang sering diminta - PCI DSS SOC 2 NIST CSF ISO 27701 ISO 22301, Bukti kepatuhan kesiapan audit dan continuous compliance, Audit TI - IT General Controls (akses perubahan operasi pengembangan)]
---
## Inti
- **Satu kontrol, satu pemilik, satu bukti, banyak pemetaan**: kerangka kontrol terpadu (UCF) menyatukan kontrol mirip dari banyak kerangka.
- **"Uji sekali, patuhi banyak"** hanya bila uji memenuhi syarat terketat antar kerangka; jangan klaim dari sampel terlemah.
- **Pemetaan bukan kesetaraan**; catat penuh, sebagian, mendukung, atau tidak ada, beserta celahnya.
- **Rujukan regulasi dari catatan `verified`**; pemetaan ([[Padanan tematik regulasi ke ISO 27001]], [[Matriks kewajiban lintas regulasi BI OJK PDP]]) menambah sisi kontrol.
- **Pemilik kontrol di lini pertama**; kepatuhan memelihara kerangka dan matriks, tidak memiliki kontrolnya.
- **Mulai kecil**: kontrol inti (akses, perubahan, pencatatan, pemulihan, vendor, enkripsi), lalu tambah pemetaan.
- **Catatan belum bertanggal `verified`**: versi terkini PCI DSS belum terkonfirmasi tuntas.

## Detail
### Gambaran: dari banyak kerangka ke satu kontrol
| Lapisan | Isi | Contoh |
|---|---|---|
| Kewajiban dan tuntutan | Regulasi, standar, kontrak | Catatan regulasi OJK, BI, PDP; PCI DSS; persyaratan SOC 2 pelanggan |
| Kontrol terpadu (milik kita) | Pernyataan kontrol tunggal, tujuan, pemilik, frekuensi, cara uji, bukti | "Hak akses istimewa ditinjau berkala dan yang tidak perlu dicabut" |
| Pemetaan | Penunjuk ke bagian tiap kerangka yang dijawab kontrol | Tema Annex A, fungsi CSF, kriteria SOC 2, requirement PCI, id regulasi |
| Bukti | Hasil tinjauan, tiket, log | Disimpan sekali, dipakai untuk semua pemetaan |

### Kerangka yang dipetakan (ringkas, kata sendiri)
| Kerangka | Sifat | Dipakai untuk |
|---|---|---|
| ISO/IEC 27001:2022 | Standar sistem manajemen keamanan informasi dengan referensi kontrol Annex A (93 kontrol dalam empat tema: organisasi, orang, fisik, teknologi) | Dasar ISMS; ringkasan di [[ISO 27001 2022 ringkasan ISMS]], [[ISO 27001 klausul 4 sampai 10]], [[ISO 27001 2022 Annex A kontrol]] |
| COBIT 2019 | Kerangka tata kelola dan manajemen TI dengan 40 objektif dalam lima domain (EDM, APO, BAI, DSS, MEA) | Tata kelola; MEA berkaitan dengan pemantauan dan kesesuaian; lihat [[COBIT 2019 dan TOGAF]] |
| NIST CSF 2.0 | Taksonomi hasil keamanan siber, tidak preskriptif tentang cara; enam fungsi (Govern, Identify, Protect, Detect, Respond, Recover); ada Profiles dan Tiers | Peta tingkat tinggi dan komunikasi dengan manajemen |
| PCI DSS | Standar keamanan data kartu pembayaran | Lingkungan yang menyimpan, memproses, atau meneruskan data kartu ([[Standar industri yang sering diminta - PCI DSS SOC 2 NIST CSF ISO 27701 ISO 22301]]) |
| SOC 2 (AICPA) | Pemeriksaan oleh CPA berlisensi atas kontrol terhadap lima kategori kriteria layanan tepercaya: keamanan, ketersediaan, integritas pemrosesan, kerahasiaan, privasi | Jaminan ke pelanggan atau mitra |
| Regulasi | OJK, BI, PDP dan sejenisnya | Dibaca dari catatan regulasi `verified` |
| ISO 37301 | Persyaratan sistem manajemen kepatuhan | Pembanding bentuk program ([[IT compliance - program kepatuhan TI]]) |

Teks lengkap standar berlisensi tidak disalin; rujuk ke dokumen resmi untuk persyaratan yang harus dibuktikan.

### Matriks pemetaan (contoh bentuk)
| ID kontrol | Pernyataan kontrol (ringkas) | Pemilik | Frekuensi uji | Bukti | ISO 27001 (tema Annex A) | CSF 2.0 | COBIT | SOC 2 | PCI DSS | Regulasi |
|---|---|---|---|---|---|---|---|---|---|---|
| KT-AKS-01 | Hak akses istimewa ditinjau berkala; yang tak perlu dicabut | Kepala infrastruktur | Kuartalan | Hasil tinjauan dan tiket pencabutan | Teknologi, isi nomor dari [[ISO 27001 2022 Annex A kontrol]] | Protect | Domain DSS | Keamanan | Isi requirement dari dokumen berlaku | Isi id catatan regulasi |
| KT-PRB-01 | Perubahan produksi disetujui dan teruji sebelum rilis | Kepala rekayasa | Sampel tiap bulan | Tiket perubahan dan hasil uji | Teknologi | Protect | Domain BAI | Keamanan | Isi dari dokumen berlaku | |
| KT-PEM-01 | Backup diuji pemulihannya | Kepala operasi | Semesteran | Laporan uji restore | Teknologi | Recover | Domain DSS | Ketersediaan | Isi dari dokumen berlaku | ([[BCP dan DR (BIA RTO-RPO strategi latihan)]]) |
| KT-VND-01 | Vendor kritikal dinilai sebelum onboarding dan berkala | Pemilik pihak ketiga | Tahunan | Hasil due diligence | Organisasi | Govern | Domain APO | Keamanan | | ([[Manajemen risiko pihak ketiga dan alih daya TI]]) |

Contoh di atas hanya bentuk; angka dan nomor kontrol per kerangka diisi dari dokumen resmi yang berlaku saat penyusunan, dengan tanggal dan versi dicatat di kolom pemetaan. Kolom regulasi memuat id catatan regulasi `verified`, bukan pasal dari ingatan.

### Cara memetakan
| Langkah | Isi |
|---|---|
| 1. Pilih kerangka dan versi | Tulis versi dan tanggal akses; versi bisa berganti |
| 2. Pecah menjadi tujuan | Apa tujuan kontrol, bukan kata per kata |
| 3. Kelompokkan | Banyak persyaratan sering mengerucut ke beberapa pernyataan kontrol |
| 4. Tulis kontrol terpadu | Tujuan, pernyataan, parameter terketat (frekuensi, cakupan), pemilik |
| 5. Petakan | Hubungan: penuh, sebagian (catat celah), mendukung, tidak ada |
| 6. Telaah | Pemilik kontrol, kepatuhan, dan hukum untuk bagian regulasi |
| 7. Rawat | Perbarui saat kerangka berganti versi atau regulasi berubah |

### Harmonisasi dan menghindari duplikasi
- **Parameter terketat menjadi baseline** untuk kontrol bersama; parameter lebih longgar otomatis terpenuhi. Catat dari kerangka mana parameter itu berasal.
- **Jangan menggandakan kontrol per kerangka.** Dua kontrol "tinjauan akses" dengan pemilik berbeda adalah masalah, bukan kelengkapan.
- **Pisahkan kontrol umum dari spesifik lingkungan.** Kontrol umum berlaku seluruh organisasi; spesifik (mis. lingkungan data kartu) ditambahkan di atasnya.
- **Satu bukti, banyak penunjuk.** Tag bukti dengan ID kontrol; auditor tiap kerangka mendapat bukti sama.
- **Beri batas dalam pemetaan**: kerangka yang meminta asesor eksternal (SOC 2 oleh CPA berlisensi, validasi PCI, sertifikasi ISO) tetap memerlukan pengujian mereka; uji internal tidak menggantikan.
- **Bedakan kontrol dari kebijakan**: kebijakan menyatakan niat, kontrol adalah mekanisme yang diuji ([[IT compliance - kebijakan dan prosedur]]).

### Pemilik kontrol
| Peran | Tanggung jawab |
|---|---|
| Pemilik kontrol | Menjalankan, memelihara bukti, memperbaiki bila gagal |
| Pelaksana | Mengeksekusi langkah sehari-hari |
| Pemelihara kerangka (kepatuhan) | Merawat UCF dan matriks, memastikan tak ada duplikasi atau yatim |
| Penguji | Kepatuhan menguji; audit ([[Audit TI - IT General Controls (akses perubahan operasi pengembangan)]]) menguji independen; keduanya bukan pemilik |

Kontrol tanpa pemilik atau dengan pemilik yang tidak tahu dimilikinya adalah celah.

### Kematangan secara ringkas
Gunakan skala kematangan internal sederhana per domain kontrol (mis. lima tingkat dari tak ada, ad hoc, terdefinisi, terukur dan teruji, hingga dioptimalkan) dengan kriteria tertulis per tingkat. Fungsinya menentukan prioritas investasi dan melacak kemajuan, bukan peringkat untuk dipamerkan. Skala ini bukan klaim kerangka tertentu; NIST CSF punya Tiers dan COBIT punya modelnya sendiri, dan keduanya perlu dibaca langsung bila hendak dipakai. Penilaian kematangan dilakukan bersama pemilik kontrol dan diuji dengan bukti, bukan penilaian diri tanpa dasar.

### Anti-pattern
Pemetaan satu-satu kata demi kata yang tak dipakai siapa pun; ratusan kontrol tanpa pemilik; menyalin teks standar berlisensi; menyatakan satu kerangka "memenuhi" kerangka lain; kontrol terpadu dengan parameter terlemah; matriks tak diperbarui saat versi kerangka berganti; kematangan dinilai tanpa bukti; pemetaan regulasi dari ingatan.

### Kapan jangan
Jangan membangun UCF penuh bila hanya satu kerangka yang berlaku: cukup satu daftar kontrol dengan pemilik. Jangan memaksakan kontrol seragam di lingkungan dengan risiko sangat berbeda tanpa pengecualian terkelola. Jangan menyimpulkan "patuh" dari matriks; status ditetapkan pejabat kepatuhan dan hukum.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| NIST CSF 2.0 terbit 26 Februari 2024; enam fungsi: Govern, Identify, Protect, Detect, Respond, Recover; ada Profiles dan Tiers | cocok | https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf (doi 10.6028/NIST.CSWP.29) |
| CSF tidak menetapkan cara mencapai hasil; mengaitkan ke sumber panduan | cocok | sumber yang sama |
| COBIT 2019 memiliki 40 objektif tata kelola dan manajemen; lima domain EDM (tata kelola), APO, BAI, DSS, MEA (manajemen) | cocok | https://www.isaca.org/resources/news-and-trends/industry-news/2019/employing-cobit-2019-for-enterprise-governance-strategy |
| ISO/IEC 27001:2022 Annex A memuat 93 kontrol dalam empat tema (organisasi, orang, fisik, teknologi) | cocok | https://www.iso.org/standard/27001 (judul edisi 2022 dari hasil pencarian) ; https://committee.iso.org/files/live/sites/jtc1sc27/files/resources/Journal%202025.pdf |
| Halaman iso.org ISO 27001 menolak akses langsung (403); rincian 93 kontrol dan empat tema dibaca dari dokumen komite ISO/IEC JTC 1/SC 27 lewat hasil pencarian | catatan | - |
| SOC 2: lima kategori (keamanan, ketersediaan, integritas pemrosesan, kerahasiaan, privasi); pemeriksaan oleh CPA berlisensi independen; usulan revisi 2027 dalam masa komentar sampai 15 Januari 2027 | cocok | https://www.aicpa-cima.com/news/article/aicpa-proposes-update-of-soc-2-r-trust-services-criteria-to-enhance-the-relevance-usability-and-value-of-cpas-reports |
| PCI DSS: v4.0.1 adalah revisi terbatas dari v4.0; versi aktif tunggal menurut PCI SSC; persyaratan berlabel masa depan berlaku 31 Maret 2025 | cocok untuk 4.0.1 | https://blog.pcisecuritystandards.org/just-published-pci-dss-v4-0-1 |
| PCI DSS: tidak ada versi lebih baru yang terkonfirmasi per 2026-11-03; hasil pencarian menyebut permintaan komentar atas v4.0.1 pada Juni 2026 (tak dibuka langsung) | tak terverifikasi | https://blog.pcisecuritystandards.org/all |
| Nomor kontrol, requirement, dan kriteria rinci per kerangka | tak terverifikasi (sengaja tidak dikutip; isi dari dokumen resmi berlaku) | - |
| Skala kematangan internal dan parameter harmonisasi | rekomendasi, bukan klaim sumber | - |

## Verifikasi (2026-11-05): belum
Masih mengutip SOC 2 (sumber AICPA belum dibaca langsung) dan ISO 22301 (edisi dan status belum pasti).
Status `verified` tetap belum sampai alasan ini tertutup.

## Verifikasi (2026-11-06)
Kriteria: setiap standar yang dikutip dicek ke sumber resmi atau sumber sekunder yang konsisten. Isi praktik umum dalam catatan ditulis dari praktik umum, bukan dikutip dari standar.
- AICPA, 2017 Trust Services Criteria (revised points of focus 2022) - dikutip dari pernyataan AICPA: https://www.aicpa-cima.com/resources/download/2017-trust-services-criteria-with-revised-points-of-focus-2022
- ISO 22301:2019/Amd 1:2024 (status Current): https://www.iso.org/standard/88412.html
- COBIT 2019 (ISACA) - sumber sekunder: https://www.helpnetsecurity.com/2018/11/14/isaca-cobit-2019-framework/
- NIST CSF 2.0 (NIST CSWP 29, 26 Februari 2024): https://csrc.nist.gov/pubs/cswp/29/the-nist-cybersecurity-framework-csf-20/final
- ISO/IEC 27701:2025: https://www.iso.org/standard/27701
- ISO 31000:2018: https://scc-ccn.ca/standardsdb/standards/8164398
- ISO 37301:2021 (menggantikan ISO 19600:2014): https://committee.iso.org/sites/tc309/home/projects/published/iso-37301-compliance-management.html
- ISO/IEC 27001:2022: https://www.kiwa.com/en/news/changes--to-isoiec-270012022/
