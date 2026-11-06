---
node_id: met-fka-penilaian-risiko
node_para: resource
title: AML - penilaian risiko dan pendekatan berbasis risiko
type: method
status: aktif
source: rekomendasi
updated: 2026-11-04
verified: 2026-11-05
summary: Metode menilai risiko AML tingkat perusahaan dan tingkat nasabah (faktor, skor, tingkatan), mengaitkannya dengan intensitas CDD dan pemantauan, tinjauan berkala, dokumentasi, dan rujukan ke NRA Indonesia.
part_of: [Fraud KYC dan AML operasi]
relates: [UU 8 Tahun 2010 pencegahan dan pemberantasan TPPU, POJK 8 Tahun 2023 program APU PPT dan PPPSPM di sektor jasa keuangan, PBI 10 2024 penerapan APU PPT dan PPPSPM, Manajemen risiko berbasis ISO 31000, POJK 17 Tahun 2023 tentang Penerapan Tata Kelola bagi Bank Umum, Regulasi Bank Indonesia untuk PJP, Regulasi perbankan OJK, KYC - onboarding CDD EDD dan pemilik manfaat, AML - kerangka FATF dan standar internasional (penunjuk), AML - pemantauan transaksi dan penyaringan sanksi DTTOT, Fraud dan AML - tata kelola program KPI dan pengujian, Fraud dan AML - desain sistem dan data, Fraud - strategi anti fraud dan kerangka regulasi]
---

# AML - penilaian risiko dan pendekatan berbasis risiko

Catatan ini menjelaskan cara menyusun dan menjalankan penilaian risiko sebagai penggerak program AML. Kewajiban formalnya ada di catatan regulasi yang ditunjuk; angka ambang dan skala skor di bawah adalah contoh rancangan, bukan ketentuan.

## Inti

- **Dua tingkat saling mengisi**: EWRA memetakan risiko bawaan dan residual lembaga serta menentukan kontrol; penilaian nasabah menempatkan tiap nasabah pada tingkatan dan menentukan intensitas.
- **Empat kelompok faktor**: nasabah, produk dan jasa, kanal, dan geografi; perilaku sebagai faktor berjalan.
- **Risiko bawaan dikurangi kontrol** menjadi residual; NRA 2026 memakai ancaman, kerentanan, dampak, dan mitigasi (sumber sekunder).
- **Tingkat risiko harus menggerakkan tindakan**: CDD, frekuensi tinjau, ambang pemantauan, persetujuan. Skor tanpa konsekuensi hanya dekorasi.
- **Wajib berpijak pada NRA dan SRA** (menurut ringkasan OJK); NRA TPPU terbaru diluncurkan PPATK 27 Agustus 2026.
- **Override skor** perlu alasan tertulis dan persetujuan; tinjau saat ada produk, kanal, regulasi, atau temuan uji baru.

## Detail

### 1. Dua tingkat penilaian

| Tingkat | Pertanyaan | Keluaran | Pemilik dan persetujuan |
|---|---|---|---|
| Perusahaan (EWRA) | Seberapa besar risiko pencucian uang, pendanaan terorisme, dan proliferasi pada lembaga ini setelah kontrol? | Peta risiko bawaan dan residual per segmen nasabah, produk, kanal, dan geografi; rencana tindak lanjut | Fungsi kepatuhan sebagai penyusun; manajemen senior menyetujui (sejalan dengan panduan RBA bank FATF) |
| Nasabah | Di tingkat mana nasabah ini ditempatkan? | Skor dan tingkatan, alasan, tindakan CDD | Sistem plus petugas; pejabat senior untuk risiko tinggi |
| Produk dan teknologi baru | Apa risiko sebelum diluncurkan? | Penilaian tertulis dan syarat mitigasi | Pemilik produk dan kepatuhan (kewajiban BI untuk PJP ada di [[PBI 10 2024 penerapan APU PPT dan PPPSPM]]) |

Panduan RBA sektor perbankan FATF (Oktober 2014) menyatakan penilaian risiko bank mempertimbangkan penilaian risiko nasional, disetujui manajemen senior, dan menjadi dasar kebijakan serta prosedur mitigasi.

### 2. Metode EWRA

Urutan umum (praktik umum):

1. Tetapkan ruang lingkup: ancaman (jenis kejahatan asal dan tipologi relevan), kerentanan (struktur lembaga), dampak.
2. Kumpulkan data: komposisi nasabah per segmen, volume dan nilai per produk dan kanal, distribusi geografi, data alert dan pelaporan, temuan audit dan pengujian, serta kasus nyata.
3. Nilai risiko bawaan per sel (segmen x produk x kanal x geografi) dengan skala tertulis.
4. Nilai efektivitas kontrol per sel (desain dan operasi, bukan sekadar keberadaan).
5. Hitung risiko residual, bandingkan dengan selera risiko, putuskan tindakan.
6. Dokumentasikan dan minta persetujuan manajemen senior; tautkan rencana tindak lanjut ke pemilik dan tenggat.

Masukan eksternal: NRA dan SRA Indonesia (bagian 6), penilaian sektoral, dan panduan Wolfsberg RBA Juni 2026 yang menyebut penilaian risiko lembaga, dialog publik-swasta, dan penilaian risiko nasional sebagai masukan. Kerangka manajemen risiko umum: [[Manajemen risiko berbasis ISO 31000]]; konteks tata kelola bank: [[POJK 17 Tahun 2023 tentang Penerapan Tata Kelola bagi Bank Umum]].

### 3. Faktor risiko nasabah

Contoh indikator di bawah memakai variabel yang disebut panduan Wolfsberg RBA Juni 2026 (nasabah tidak tetap, nominee, struktur kepemilikan, industri, perilaku) dan praktik umum. Bobot adalah milik lembaga.

| Kelompok | Contoh indikator risiko lebih tinggi | Contoh indikator risiko lebih rendah | Sumber indikator |
|---|---|---|---|
| Nasabah | PEP, bukan penduduk, struktur kepemilikan kompleks tanpa alasan bisnis, pemegang saham nominee atau saham atas unjuk, entitas baru berdiri, industri padat tunai, penyedia jasa pembayaran pihak ketiga | Perusahaan terbuka, lembaga negara dengan profil jelas (bila penilaian mendukung) | Wolfsberg; praktik umum |
| Produk dan jasa | Produk yang mengurangi keterlacakan atau menambah anonimitas; transfer lintas batas; aset digital | Produk terbatas nilai dan fungsi | Wolfsberg; praktik umum |
| Kanal | Tanpa tatap muka tanpa mitigasi memadai; pihak ketiga yang mewakili | Tatap muka atau identitas digital berjaminan memadai | FATF Februari 2025 dan Panduan Identitas Digital 2020 |
| Geografi | Paparan ke yurisdiksi berisiko tinggi, mis. dalam daftar FATF; wilayah berisiko tinggi menurut NRA | Yurisdiksi dan wilayah berisiko rendah menurut penilaian | Wolfsberg; NRA |
| Perilaku | Aktivitas tidak sesuai tujuan, perkiraan omzet, atau model usaha; koridor tak terduga; perubahan profil berulang tanpa penjelasan; jawaban mengelak | Aktivitas konsisten dengan profil | Wolfsberg RBA |

Wolfsberg juga mencatat bahwa hubungan yang panjang dapat memperbaiki pemahaman risiko, tetapi tidak menghapus sinyal baru. Jangan jadikan faktor tunggal (misalnya kewarganegaraan) sebagai penentu otomatis; pertimbangkan dampak diskriminasi dan keadilan perlakuan.

### 4. Skor dan tingkatan (contoh rancangan)

| Tahap | Rancangan | Catatan |
|---|---|---|
| Skor per faktor | Skala ordinal sederhana per kelompok (mis. 1 sampai 3) | Skala fiktif untuk ilustrasi; tetapkan di kebijakan |
| Agregasi | Jumlah berbobot, tetapi dengan "pemicu pasti" (PEP, hit sanksi, geografi larangan) yang langsung menaikkan tingkat | Hindari rata-rata yang menenggelamkan faktor tunggal berat |
| Tingkatan | Rendah, menengah, tinggi, tidak dapat diterima | Empat tingkat memberi ruang untuk menolak |
| Penimpaan | Petugas dapat menaikkan atau menurunkan tingkat dengan alasan tertulis; penurunan untuk risiko tinggi butuh persetujuan senior | Catat semua penimpaan dan pantau polanya |
| Rekalibrasi | Uji apakah tingkat tinggi memang menghasilkan temuan lebih banyak; sesuaikan bobot | Hubungkan ke pengujian di [[Fraud dan AML - tata kelola program KPI dan pengujian]] |

Risiko dari model skor: ambang yang terlalu longgar menimbulkan kekosongan kontrol; terlalu ketat membanjiri tinjauan dan memicu penolakan massal. FATF menegaskan penghentian hubungan dilakukan kasus per kasus, bukan de-risking segmen (siaran 2014). Standar FATF sejak Februari 2025 mendorong tindakan sederhana pada risiko lebih rendah dan meminta pengawas memperhitungkan mitigasi yang telah diterapkan.

### 5. Dari tingkat risiko ke intensitas kontrol

| Tingkat | CDD | Pemantauan transaksi | Tinjauan ulang | Persetujuan |
|---|---|---|---|---|
| Rendah | Sederhana bila penilaian lembaga mendukung (OJK: hanya area berisiko rendah) | Skenario dasar, ambang standar | Paling jarang, plus pemicu | Otomatis atau petugas |
| Menengah | Standar | Skenario standar | Berkala | Petugas |
| Tinggi | EDD: sumber dana, sumber kekayaan, bukti pendukung | Ambang lebih sensitif, skenario tambahan, tinjauan lebih sering | Paling sering | Pejabat senior |
| Tidak dapat diterima | Tolak atau tutup | Tidak berlaku | Tidak berlaku | Komite atau pejabat yang ditetapkan |

Frekuensi tinjauan dan pengaturan ambang adalah milik kebijakan lembaga (praktik umum); ketentuan minimum ada di catatan regulasi, yaitu [[POJK 8 Tahun 2023 program APU PPT dan PPPSPM di sektor jasa keuangan]] dan [[PBI 10 2024 penerapan APU PPT dan PPPSPM]]. Alur CDD: [[KYC - onboarding CDD EDD dan pemilik manfaat]]. Penggunaan tingkat risiko dalam pemantauan: [[AML - pemantauan transaksi dan penyaringan sanksi DTTOT]]. Padanannya di sisi fraud: [[Fraud - strategi anti fraud dan kerangka regulasi]].

### 6. Rujukan penilaian risiko Indonesia (NRA dan SRA)

| Dokumen | Fakta terbaca | Catatan |
|---|---|---|
| NRA TPPU 2015 dan NRA TPPT 2015; pengkinian 2019 | Tercantum di halaman publikasi penilaian risiko PPATK | Halaman panjang; hanya awal daftar terbaca |
| NRA TPPU 2021 | Tindak pidana asal paling berisiko: korupsi dan narkotika (halaman OJK) | Digantikan oleh edisi 2026 |
| SRA TPPU narkotika 2022 | Terbit 14 Juli 2022; delapan titik perhatian (karakteristik delik, jenis narkotika, peran pelaku, profil pelaku, pola transaksi, pihak pelapor, wilayah, negara) | Dokumen lengkap di PPATK |
| SRA sektor jasa keuangan OJK | Diterbitkan 2017, 2019, 2021 menurut ringkasan materi OJK | Tinjau edisi terbaru di portal OJK |
| NRA 2026 (TPPU, TPPT, PPSPM) | Diluncurkan PPATK 27 Agustus 2026 menurut pemberitaan dan unggahan PPATK; memakai metodologi FATF 2025; NRA TPPU adalah pemutakhiran keempat sejak 2015 | Temuan di bawah dari sumber sekunder |

Temuan NRA 2026 menurut pemberitaan (sekunder, baca dokumen asli sebelum dipakai):

- Risiko domestik TPPU tinggi: korupsi, narkotika dan psikotropika, scam (penipuan berbasis teknologi informasi).
- Profil berisiko tinggi: perseorangan (pejabat negara, wiraswasta, karyawan swasta) dan badan usaha (PT, termasuk BUMN, BUMD, dan swasta).
- Sektor yang perlu pengawasan lebih kuat: penukaran valuta asing bukan bank, bank umum, perusahaan atau agen properti, notaris, PPAT.
- Wilayah berisiko tinggi: DKI Jakarta, Kepulauan Riau, Bali, Sumatera Utara, Jawa Barat, Jawa Timur.
- TPPT: penyalahgunaan organisasi nirlaba, penggalangan dana publik lewat platform digital, pendanaan mandiri; PPSPM: risiko residual menengah.
- Ancaman baru: DeFi dan perpindahan antar-rantai, deepfake dan pemalsuan identitas, mata uang dan barang virtual dalam gim. Pemberitaan menegaskan kategori berisiko tinggi tidak berarti semua pihak di dalamnya terlibat.

Cara memakai: terjemahkan temuan menjadi faktor dan bobot EWRA (mis. scam masuk ke tipologi akun mule: [[Fraud - scam akun mule dan pengambilalihan akun pola dan respons]]), catat tanggal NRA yang dipakai, dan jadwalkan penilaian ulang saat edisi baru terbit.

### 7. Tinjauan berkala dan pemicu

| Jenis | Isi |
|---|---|
| Berkala | EWRA ditinjau sesuai siklus kebijakan (praktik umum: minimal tahunan); penilaian nasabah mengikuti tingkat risiko |
| Pemicu EWRA | Produk, kanal, atau pasar baru; perubahan regulasi; NRA atau SRA baru; temuan audit, pengujian, atau pengawas; insiden material |
| Pemicu nasabah | Alert pemantauan, perubahan pemilik manfaat atau pengurus, berita negatif, hit sanksi atau PEP, perubahan perilaku |

### 8. Dokumentasi

Simpan: metodologi (faktor, bobot, skala, aturan pemicu pasti), versi, sumber data dan tanggalnya, hasil per sel, rencana tindak lanjut, persetujuan senior, dan catatan penimpaan per nasabah. Rancangan data dan jejak audit: [[Fraud dan AML - desain sistem dan data]]. Bank di bawah OJK dan PJP berlisensi BI mempunyai rujukan regulasi sendiri: [[Regulasi perbankan OJK]] dan [[Regulasi Bank Indonesia untuk PJP]].

### Jejak verifikasi (2026-11-04)

| Klaim | Hasil | Sumber |
|---|---|---|
| Panduan RBA bank FATF 2014: penilaian risiko bank mempertimbangkan NRA, disetujui manajemen senior, dasar kebijakan mitigasi | cocok pada ringkasan WebSearch atas dokumen FATF (fetch langsung 403) | fatf-gafi.org, Risk-Based-Approach-Banking-Sector |
| Penghentian hubungan dilakukan kasus per kasus, bukan de-risking massal | cocok pada ringkasan WebSearch atas halaman FATF | fatf-gafi.org, rba-and-de-risking |
| Pembaruan FATF Februari 2025: tindakan sederhana, proportionate, pengawas memperhitungkan mitigasi, non-face-to-face | cocok pada ringkasan WebSearch atas halaman FATF | fatf-gafi.org, update-standards-promote-financial-conclusion-feb-2025 |
| Wolfsberg RBA Juni 2026: input (NRA, dialog publik-swasta, penilaian risiko lembaga), variabel risiko nasabah dan perilaku, prioritisasi | cocok | wolfsberg-group.org/resources/aml-guidance/205 (dibaca langsung) dan ringkasan WebSearch atas PDF |
| CDD sederhana hanya untuk area berisiko rendah menurut penilaian PJK | cocok | Siaran pers OJK POJK 8/2023 (dibaca langsung) |
| NRA TPPU 2021: korupsi dan narkotika; SRA narkotika 14 Juli 2022 dengan delapan titik perhatian | cocok | ojk.go.id/apu-ppt, SRA-TP-Narkotika-2022 (dibaca langsung) |
| NRA 2015 dan pengkinian 2019 di halaman PPATK | cocok (hanya awal daftar halaman terbaca; sisa halaman tidak dibaca, edisi 2026 tidak terkonfirmasi di halaman itu) | ppatk.go.id/dalam_negeri/read/1397 |
| SRA sektor jasa keuangan OJK 2017, 2019, 2021; PJK wajib memakai NRA dan SRA | cocok pada ringkasan WebSearch atas materi OJK; naskah tidak dibuka | ojk.go.id/apu-ppt, materi SRA |
| NRA 2026 diluncurkan 27 Agustus 2026; metodologi FATF 2025; pemutakhiran keempat; temuan risiko dan ancaman baru | cocok pada sumber sekunder (CNBC Indonesia 28 Agustus 2026 dibaca langsung; unggahan PPATK pada ringkasan pencarian); dokumen resmi tak terbaca | cnbcindonesia.com |
| Kewajiban penilaian risiko produk dan teknologi baru bagi PJP non-bank | cocok (dari catatan PBI 10 2024; tidak diperiksa ulang di sini) | catatan PBI 10 2024 |
| Struktur EWRA, skala skor, pemicu pasti, penimpaan, rekalibrasi, siklus tinjauan, dan tabel intensitas | praktik umum, bukan klaim sumber | - |

Rujukan metode, bukan nasihat hukum atau pernyataan kepatuhan.

## Verifikasi (2026-11-05)
Klaim yang dikutip dicek ke sumber resmi atau catatan regulasi yang sudah terverifikasi. Isi praktik umum dalam catatan ditulis dari praktik umum, bukan dikutip dari standar.
- ISO 31000:2018: https://scc-ccn.ca/standardsdb/standards/8164398
- POJK 8/2023, UU 8/2010, POJK 17/2023, POJK 21/2023, POJK 44/2024 (catatan kit, status verified 2026-10-30 atau 2026-11-02): catatan di 03-resources/R-23-MB dan R-24-MB
