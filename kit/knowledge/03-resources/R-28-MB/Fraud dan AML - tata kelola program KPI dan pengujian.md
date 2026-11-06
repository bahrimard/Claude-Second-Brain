---
node_id: met-fka-tata-kelola-program
node_para: resource
title: Fraud dan AML - tata kelola program, KPI, dan pengujian
type: method
status: aktif
source: rekomendasi
updated: 2026-11-04
verified: 2026-11-06
summary: Metode tata kelola program fraud dan AML: tiga lini, pemisahan tugas, kebijakan, pelatihan, KPI dan KRI, pengujian independen sebelum dan sesudah, pelaporan ke direksi, temuan audit, dan perubahan regulasi.
part_of: [Fraud KYC dan AML operasi]
relates: [IT audit, IT compliance, Fraud - strategi anti fraud dan kerangka regulasi, Fraud dan AML - desain sistem dan data, POJK 8 Tahun 2023 program APU PPT dan PPPSPM di sektor jasa keuangan, PBI 10 2024 penerapan APU PPT dan PPPSPM, Manajemen risiko berbasis ISO 31000, Payment - kontrol fraud risiko dan limit transaksi, AML - pemantauan transaksi dan penyaringan sanksi DTTOT, AML - penanganan alert investigasi dan pelaporan transaksi mencurigakan, AML - kerangka FATF dan standar internasional (penunjuk)]
---

## Inti
- **Tiga lini terpisah**: bisnis menjalankan kontrol, kepatuhan dan risiko menantang, audit memberi keyakinan independen (Three Lines Model IIA).
- **Pembuat, penyetuju, penguji, dan auditor aturan deteksi tidak boleh sama**; perubahan ambang tidak boleh diam-diam.
- **KPI (hasil) dan KRI (peringatan dini) dibaca berpasangan**; satu angka yang dikejar sendirian mendorong perilaku salah.
- **Diuji independen dua kali**: sebelum aktif dan sesudah berjalan.
- **Direksi dan dewan komisaris** menerima ringkasan berkala dan eskalasi.
- **Temuan dilacak sampai tuntas**; auditor tidak memiliki kontrol yang diauditnya ([[IT audit]]); kepatuhan ([[IT compliance]]) memantau.
- **Perubahan regulasi masuk register kewajiban**; isi regulasi dibaca dari catatan regulasi yang terverifikasi.

## Detail
### Tiga lini dalam program fraud dan AML
Three Lines Model IIA membedakan peran, bukan struktur organisasi; garis antar lini tidak harus berupa tembok. Sumber IIA dibaca lewat cuplikan hasil pencarian (lihat jejak); PDF penuh tidak terbuka.
| Lini | Fungsi di program | Tugas | Batas |
|---|---|---|---|
| Pertama | Unit bisnis, operasi nasabah, tim produk, rekayasa, tim review alert (bila ditetapkan di operasi) | Memiliki risiko, menjalankan onboarding dan penanganan alert, memelihara aturan dan sistem, mengoperasikan kontrol harian | Tidak menyetujui perubahan atas kontrol yang dirancangnya sendiri tanpa tinjauan lini kedua |
| Kedua | Pejabat atau unit kerja APU-PPT, fungsi anti fraud, kepatuhan, manajemen risiko | Menetapkan kebijakan, menilai risiko, memantau dan menantang kontrol, memutuskan pelaporan ke otoritas (pejabat berwenang), memberi pelatihan | Tidak menjalankan operasi harian yang diawasinya, supaya penantang tetap independen (praktik umum) |
| Ketiga | Audit internal; pihak ketiga independen bila ditugaskan | Memberi keyakinan independen atas desain dan efektivitas program, melaporkan ke komite audit dan direksi | Tidak mengambil keputusan manajemen; bila audit mengambil peran lini kedua perlu pengaman independensi |
| Badan tata kelola | Direksi, dewan komisaris, komite | Menyetujui kebijakan dan selera risiko, menerima pelaporan, memastikan sumber daya | Tanggung jawab tidak dialihkan ke lini bawah |

Untuk kewajiban kebijakan tertulis, persetujuan dewan komisaris, tanggung jawab direksi, dan pejabat APU-PPT, baca [[PBI 10 2024 penerapan APU PPT dan PPPSPM]] (PJP non-bank) dan [[POJK 8 Tahun 2023 program APU PPT dan PPPSPM di sektor jasa keuangan]] (sektor OJK), tanpa mengulang pasalnya di sini. Rujukan kerangka internasional: [[AML - kerangka FATF dan standar internasional (penunjuk)]]; panduan FATF yang dibaca menyebut program internal memuat kebijakan dan prosedur dengan pengaturan manajemen kepatuhan, penyaringan pegawai saat merekrut, pelatihan berkelanjutan, dan fungsi audit untuk menguji sistem (cuplikan pencarian, sumber sekunder atas catatan interpretatif R.18).

### Pemisahan tugas pada aktivitas inti
| Aktivitas | Mengusulkan atau melakukan | Menyetujui | Menguji atau memantau | Tidak boleh dirangkap |
|---|---|---|---|---|
| Menulis aturan, skenario, atau model | Analis atau rekayasa lini pertama | Pemilik kontrol di lini kedua | Validasi independen | Penulis menyetujui dan memvalidasi sendiri |
| Mengubah ambang atau daftar | Analis | Kepatuhan atau anti fraud (dua orang untuk perubahan material, praktik umum) | Pemantauan setelah perubahan | Pengubah mengeksekusi di produksi tanpa tinjauan |
| Memutuskan alert (tutup, eskalasi) | Penyelidik | Peninjau tingkat dua untuk kasus berisiko tinggi | Uji kualitas sampel | Penyelidik meninjau kasusnya sendiri |
| Memutuskan melapor ke otoritas | Penyelidik menyiapkan | Pejabat berwenang | Audit sampel keputusan tidak melapor | Mesin memutuskan sendiri; hub mensyaratkan keputusan manusia berwenang |
| Mengelola akses data kasus | Administrator sistem | Pemilik data | Tinjauan akses berkala | Administrator juga penyelidik atas data yang sama |
| Menyetujui pengecualian (mis. whitelist) | Pengusul | Kepatuhan | Kadaluwarsa dan tinjauan berkala | Pengecualian tanpa tanggal kedaluwarsa |
| Audit atas program | Audit internal | Komite audit | Direksi menerima laporan | Auditor merancang kontrol |

### Kebijakan, prosedur, dan standar
| Tingkat | Isi | Pemilik | Praktik |
|---|---|---|---|
| Kebijakan | Prinsip, selera risiko, peran, wewenang; persetujuan tingkat dewan atau direksi sesuai aturan yang berlaku | Direksi dan kepatuhan | Ditinjau berkala dan saat regulasi berubah; versi dan tanggal berlaku tercatat |
| Prosedur | Langkah operasi: onboarding, EDD, penanganan alert, eskalasi, pelaporan, penutupan hubungan | Pemilik proses di lini pertama, direview lini kedua | Satu prosedur satu pemilik; pengecualian tertulis |
| Standar teknis | Aturan deteksi, ambang, daftar, retensi, akses | Pemilik kontrol | Tersimpan dalam repositori terversi dengan alasan dan persetujuan ([[Fraud dan AML - desain sistem dan data]]) |
| Register kewajiban | Kewajiban hukum yang dipetakan ke kebijakan, kontrol, dan bukti | Kepatuhan | Hubungan ke [[IT compliance]] |

### Pelatihan
| Kelompok | Isi | Bukti |
|---|---|---|
| Semua pegawai | Kesadaran fraud dan APU-PPT, kanal pelaporan, kerahasiaan (anti tipping-off), perlindungan data | Daftar hadir atau skor uji, tanggal |
| Lini depan dan operasi | Mengenali pola mencurigakan pada tingkat publikasi otoritas, eskalasi, apa yang boleh dan tidak boleh dikatakan ke nasabah | Skenario latihan, uji pemahaman |
| Penyelidik dan peninjau | Metodologi investigasi, dokumentasi alasan, kualitas keputusan | Hasil uji kualitas sampel |
| Pengembang, analis data | Kontrol perubahan aturan, privasi, pemisahan akses, pengujian bayangan | Catatan pelatihan, tinjauan kode |
| Direksi dan dewan komisaris | Risiko dan tanggung jawab, membaca KPI dan KRI | Catatan sesi |
Siaran pers OJK atas POJK 12/2024 menyebut peningkatan pemahaman pihak internal dan eksternal sebagai bagian strategi; frekuensi minimal hanya di sumber sekunder ([[Fraud - strategi anti fraud dan kerangka regulasi]]). Frekuensi internal ditetapkan kebijakan sendiri (asumsi: tahunan, ditambah pelatihan masuk).

### KPI dan KRI
Definisi di bawah adalah praktik umum; target angka ditetapkan manajemen, bukan oleh catatan ini.
| Ukuran | Jenis | Definisi dan cara baca | Jebakan |
|---|---|---|---|
| Rasio alert-ke-laporan | KPI | Alert yang berakhir menjadi laporan transaksi mencurigakan atau tindakan fraud dibagi jumlah alert yang diselidiki, per skenario | Rasio rendah bukan otomatis buruk; target jumlah laporan mendorong pelaporan defensif atau terlalu sedikit |
| Umur alert | KRI | Median dan persentil ke-90 umur alert terbuka; jumlah yang melewati batas internal | Menutup cepat tanpa mutu; ukur bersama sampel kualitas |
| Backlog | KRI | Alert terbuka dibagi kapasitas harian penyelidik; tren | Memotong ambang untuk mengurangi antrean tanpa analisis |
| False positive | KPI | Alert yang ditutup tanpa tindakan dibagi alert total, per aturan | Menurunkan false positive dengan menaikkan ambang bisa menaikkan false negative; ukur dengan uji di bawah ambang |
| Hit rate per aturan | KPI | Tingkat alert yang berujung tindakan, per aturan dan segmen | Aturan tanpa hit bisa mati atau terlalu ketat |
| Waktu onboarding | KPI | Median dan persentil ke-90 dari pendaftaran sampai keputusan; porsi yang tertahan di tinjauan manual | Memangkas verifikasi demi cepat |
| Tingkat tolak dan tingkat step-up | KPI | Persentase calon nasabah atau transaksi yang ditolak atau ditantang, per segmen dan kanal | Lonjakan mendadak tanda perubahan aturan, serangan, atau data buruk; periksa dampak ke nasabah sah |
| Waktu dari keputusan melapor sampai terkirim | KRI | Selisih terhadap tenggat yang dibaca dari catatan regulasi | Jangan menulis tenggat dari ingatan; ambil dari [[UU 8 Tahun 2010 pencegahan dan pemberantasan TPPU]] dan catatan terkait |
| Kerugian fraud dan pemulihan | KPI | Kerugian per volume transaksi, waktu dari deteksi ke blokir, dana yang dipulihkan | Menunggu data kerugian bisa lambat; pasangkan dengan indikator awal |
| Kesegaran daftar dan latensi penyaringan | KRI | Umur pembaruan daftar sanksi, waktu penyaringan nasabah baru dan penyaringan ulang | Lihat [[AML - pemantauan transaksi dan penyaringan sanksi DTTOT]] |
| Kualitas data KYC | KRI | Bidang wajib kosong, data kedaluwarsa, tinjauan ulang terlambat | Mengisi asal-asalan agar angka hijau |
| Drift dan kinerja model | KRI | Pergeseran distribusi masukan dan skor; perubahan presisi | Perlu data berlabel dan umpan balik |
| Kelengkapan pelatihan dan temuan terbuka | KPI | Persentase pegawai terlatih; jumlah dan umur temuan audit | Pelatihan formalitas |
Prinsip: tiap ukuran punya pemilik, sumber data, frekuensi, dan ambang eskalasi; ukuran dipasangkan (volume dengan mutu, kecepatan dengan ketepatan) supaya satu angka tidak dipermainkan.

### Pengujian independen dan validasi aturan atau model
Sumber yang dibaca adalah panduan pengawas bank AS (SR 11-7) lewat cuplikan hasil pencarian atas federalreserve.gov dan bukan regulasi Indonesia; dipakai sebagai pembanding metode, dengan tanda "bukan klaim regulasi lokal". Dokumen penuh tidak dibuka.
| Tahap | Pertanyaan | Tindakan | Keluaran |
|---|---|---|---|
| Sebelum aktif: kewajaran konsep | Apakah logika dan asumsi masuk akal untuk risiko dan segmen? | Tinjauan desain oleh pihak independen dari pembuat; dokumentasi alasan ambang | Catatan validasi dan batasan |
| Sebelum aktif: data | Apakah data masukan lengkap, akurat, dan tepat waktu? | Uji pemetaan bidang, nilai kosong, duplikasi, latensi | Hasil uji data |
| Sebelum aktif: uji bayangan | Apa yang terjadi bila aturan jalan di data nyata tanpa memengaruhi keputusan? | Jalankan paralel, bandingkan volume alert, presisi, dampak ke nasabah sah | Laporan bayangan dan persetujuan |
| Sesudah aktif: pemantauan berkelanjutan | Apakah masih bekerja seperti dirancang? | Pantau KPI dan KRI di atas, drift, kesalahan evaluasi | Dasbor dan alarm |
| Sesudah aktif: analisis hasil | Apakah keputusan akhir benar? | Back-testing terhadap kasus yang terbukti; uji di bawah ambang (below-the-line) untuk melihat yang terlewat | Tinjauan berkala |
| Pemicu uji ulang | Modus, produk, data, atau regulasi berubah; kinerja menurun | Validasi ulang parsial atau penuh sebanding materialitas | Catatan perubahan |
Prinsip dari cuplikan SR 11-7: tantangan efektif oleh pihak objektif dan berkompeten; intensitas validasi sebanding materialitas; perubahan material divalidasi independen; staf penantang tidak ikut menetapkan hal yang ditantang.

### Pelaporan ke direksi dan dewan komisaris
| Isi | Frekuensi (asumsi) | Pemilik |
|---|---|---|
| KPI dan KRI beserta tren dan penyimpangan | Bulanan ke manajemen, triwulanan ke direksi dan komite | Pejabat APU-PPT dan fungsi anti fraud |
| Kasus besar dan keputusan eskalasi (tanpa membuka rincian yang melanggar kerahasiaan pelaporan) | Insidental | Pejabat berwenang |
| Temuan audit dan pengujian terbuka beserta umur | Triwulanan | Audit dan kepatuhan |
| Perubahan regulasi dan dampaknya | Saat terjadi | Kepatuhan |
| Hasil pengujian aturan, perubahan material, pengecualian aktif | Triwulanan | Pemilik kontrol |
| Laporan ke otoritas (strategi anti fraud, kejadian fraud, APU-PPT) | Sesuai kewajiban dalam catatan regulasi | Fungsi berwenang |
Menurut siaran pers OJK atas POJK 12/2024, LJK wajib menyampaikan laporan kejadian fraud rutin dan insidental; tenggat rinci tidak terverifikasi pada sumber resmi (lihat [[Fraud - strategi anti fraud dan kerangka regulasi]]).

### Temuan audit dan tindak lanjut
| Langkah | Isi |
|---|---|
| Rumuskan | Kriteria, kondisi, akibat, penyebab, rekomendasi |
| Tetapkan | Pemilik di lini pertama, tenggat realistis, tingkat keparahan |
| Lacak | Status di register, eskalasi bila lewat tenggat |
| Uji ulang | Penutupan hanya setelah bukti perbaikan diperiksa independen |
| Pelajari | Akar penyebab masuk ke aturan, pelatihan, dan desain |
Auditor tidak menjadi pemilik perbaikan. Metode audit TI ada di [[IT audit]].

### Hubungan dengan IT audit dan IT compliance
| Bidang | Peran IT compliance (lini kedua) | Peran IT audit (lini ketiga) |
|---|---|---|
| Akses ke sistem kasus dan data sensitif | Memantau tinjauan akses, pemisahan tugas | Menguji keefektifan kontrol akses |
| Manajemen perubahan aturan dan model | Memastikan jalur persetujuan, bukti | Menguji sampel perubahan terhadap kriteria |
| Kendali aplikasi (batas, validasi, kalkulasi, jejak audit) | Memetakan ke kewajiban | Menguji kontrol aplikasi dan integritas data |
| Pihak ketiga (penyedia daftar sanksi, verifikasi identitas) | Menjaga register dan kontrak | Menguji uji tuntas dan pemantauan |
| Bukti | Kumpulan bukti berkelanjutan | Menilai kecukupan dan keandalan bukti |
Status "patuh" ditetapkan pejabat kepatuhan dan hukum; opini audit milik auditor yang berwenang. Catatan ini tidak menyatakan keduanya.

### Perubahan regulasi
Bahan masukan: pengumuman otoritas, daftar regulasi, dan catatan regulasi di vault. Alur: terima, nilai dampak (kebijakan, prosedur, aturan, sistem, pelatihan), tetapkan pemilik dan tenggat internal, ubah dan uji, catat bukti, laporkan. Contoh perubahan yang terbaca pada sesi ini: POJK 12/2024 mencabut POJK 39/2019 (halaman OJK), PBI 10/2025 berlaku 31 Maret 2026 (halaman BI), dan PADG 1/2025 menambah sistem pengelolaan fraud BI-FAST (halaman BI). Konflik tafsir antar aturan tidak diputuskan tim teknis; catat sebagai keputusan terbuka untuk kepatuhan dan hukum ([[Matriks kewajiban lintas regulasi BI OJK PDP]] sebagai pembanding).

### Jejak verifikasi (2026-11-04)
| Klaim | Hasil | Sumber |
|---|---|---|
| Three Lines Model: lini pertama memiliki dan mengelola risiko; kedua mendukung, memantau, menantang; ketiga internal audit independen dari manajemen; model berbasis prinsip, bukan struktur kaku; independen bukan berarti terisolasi | cocok pada cuplikan hasil pencarian atas domain theiia.org (halaman ringkasan dibuka dan memuat konteks; PDF 2020 tidak terbaca; halaman menyebut dokumen digantikan Statement of Position yang lebih baru, yang tidak dibaca) | theiia.org (halaman konten dan PDF Three Lines Model 2020) |
| Program internal AML mencakup kebijakan, pengaturan manajemen kepatuhan, penyaringan pegawai, pelatihan, dan fungsi audit pengujian | cocok pada sumber sekunder (panduan FATF atas catatan interpretatif R.18, cuplikan pencarian); teks R.18 tidak dibuka | fatf-gafi.org (Recommendations dan panduan inklusi keuangan) |
| Prinsip validasi model: konsep, pemantauan, analisis hasil, tantangan efektif, materialitas | cocok pada cuplikan pencarian atas federalreserve.gov; SR 11-7 penuh tidak terbaca (HTML 404, PDF tidak dibuka); panduan AS, bukan regulasi Indonesia | federalreserve.gov/boarddocs/srletters/2011/sr1107.pdf |
| POJK 12/2024 mencabut POJK 39/2019; siaran pers menyebut peningkatan pemahaman internal dan eksternal serta laporan rutin dan insidental | cocok | ojk.go.id (halaman regulasi dan siaran pers 13 Agustus 2024) |
| PBI 10/2025 berlaku 31 Maret 2026; PADG 1/2025 mewajibkan sistem pengelolaan fraud peserta BI-FAST | cocok (halaman BI) | bi.go.id halaman peraturan |
| Tenggat laporan fraud, frekuensi edukasi, dan penempatan unit anti fraud | tak terverifikasi (hanya sumber sekunder, PDF resmi tidak terbaca) | lihat catatan strategi anti fraud |
| Kewajiban APU-PPT pada kebijakan, pejabat, audit, dan pelatihan menurut POJK 8/2023 dan PBI 10/2024 | rujukan ke catatan regulasi yang ada; tidak dibaca ulang di sesi ini | catatan regulasi di vault |
| Pembagian peran, matriks pemisahan tugas, definisi KPI dan KRI, frekuensi pelaporan, tahap validasi, alur temuan dan perubahan regulasi | praktik umum, bukan klaim sumber | praktik tata kelola program kepatuhan dan anti fraud |

Catatan ini rujukan metode, bukan nasihat hukum atau pernyataan kepatuhan.

## Verifikasi (2026-11-05): belum
Klaim POJK 12/2024 yang mencabut POJK 39/2019 sudah dikonfirmasi dari halaman OJK (2026-11-06). PBI 10/2024 dan regulasi lain sudah cocok.
Status `verified` tetap belum sampai alasan ini tertutup.

## Verifikasi (2026-11-06)
Kriteria: setiap regulasi atau standar yang dikutip dicek ke sumber resmi atau sumber sekunder yang konsisten. Isi praktik umum dalam catatan ditulis dari praktik umum, bukan dikutip dari standar.
- POJK 12/2024 (halaman OJK: diundangkan 31 Juli 2024, mencabut POJK 39/POJK.03/2019 dan Bab XII POJK 10/POJK.05/2019): https://ojk.go.id/en/regulasi/Pages/12-Tahun-2024-Penerapan-Strategi-Anti-Fraud-bagi-Lembaga-Jasa-Keuangan.aspx
- PBI 10/2024 dan POJK 8/2023 (catatan kit terverifikasi): catatan di 03-resources/R-24-MB dan R-28-MB
- ISO 31000:2018: https://scc-ccn.ca/standardsdb/standards/8164398
