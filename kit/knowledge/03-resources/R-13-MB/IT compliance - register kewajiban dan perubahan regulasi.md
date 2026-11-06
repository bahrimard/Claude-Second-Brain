---
node_id: met-itcomp-register-kewajiban-perubahan-regulasi
node_para: resource
title: IT compliance - register kewajiban dan perubahan regulasi
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-05
summary: Register kewajiban (sumber, pemilik, kontrol, status), pemindaian horizon dan pemantauan perubahan regulasi, analisis dampak, rencana adopsi, pengelolaan tafsir dan konfirmasi ke regulator, jejak keputusan.
part_of: [IT compliance]
relates: [Pemetaan regulasi ke standar dan metode, Pohon keputusan regulasi yang berlaku untuk sistem, Matriks kewajiban lintas regulasi BI OJK PDP, Checklist kepatuhan perancangan sistem baru, Padanan tematik regulasi ke ISO 27001, IT compliance - program kepatuhan TI, IT compliance - kerangka kontrol terpadu dan pemetaan, Penunjuk - pemeriksaan laporan berkala dan komunikasi dengan regulator, Regulasi perbankan OJK, Regulasi Bank Indonesia untuk PJP, Regulasi PDP ITE dan PSTE]
---
## Inti
- **Register kewajiban adalah daftar hidup** dengan sumber, pemilik, kontrol, status, dan tanggal tinjau tiap baris.
- **Register menunjuk, tidak menyalin**: isi kewajiban dibaca dari catatan regulasi `verified` ([[Regulasi perbankan OJK]], [[Regulasi Bank Indonesia untuk PJP]], [[Regulasi PDP ITE dan PSTE]]).
- **Status register adalah status penerapan internal**, bukan putusan patuh (milik pejabat kepatuhan dan hukum).
- **Tentukan dulu regulasi yang berlaku** menurut entitas, layanan, dan data ([[Pohon keputusan regulasi yang berlaku untuk sistem]]).
- **Horizon scanning terjadwal**: sumber resmi dipantau; analisis dampak dimulai sebelum aturan berlaku.
- **Tafsir dan konfirmasi regulator dicatat sebagai keputusan**; komunikasi dilakukan pihak berwenang.
- **Butir belum `verified` ditandai belum terverifikasi** dan bukan syarat keras.

## Detail
### Struktur register
| Kolom | Isi | Catatan |
|---|---|---|
| ID kewajiban | Kode internal stabil | Tidak dipakai ulang |
| Sumber | Id catatan regulasi (mis. satu catatan OJK atau BI) dan tanggal `verified`-nya | Tautkan ke catatan; jangan tempel pasal dari ingatan |
| Ringkasan kewajiban | Satu sampai dua kalimat, kata sendiri | Bukan salinan teks |
| Subjek dan lingkup | Entitas, layanan, sistem, data yang dikenai | Hasil penentuan keberlakuan |
| Pemilik kewajiban | Peran yang bertanggung jawab atas penerapan | Satu peran |
| Pemilik kontrol | Pemilik kontrol terkait | Bisa berbeda dari pemilik kewajiban |
| Kontrol terkait | ID kontrol terpadu | Ke [[IT compliance - kerangka kontrol terpadu dan pemetaan]] |
| Bukti | Jenis bukti dan lokasinya | Rujukan, bukan data pribadi |
| Status penerapan | Belum dianalisis, dianalisis, rencana adopsi, terterap menunggu uji, terterap teruji, ada celah, dikecualikan | Internal |
| Tenggat atau kalender | Tanggal efektif dan pelaporan berkala | Dibaca dari catatan regulasi |
| Keandalan sumber | teks, ringkasan, belum terverifikasi | Selaras kolom keandalan pada [[Checklist kepatuhan perancangan sistem baru]] |
| Tafsir | ID keputusan tafsir bila ada | Ke log tafsir |
| Terakhir ditinjau | Tanggal dan peninjau | Ada jadwal tinjau ulang |

### Pengisian awal (mulai dari yang ada)
1. Mulai dari hasil penentuan keberlakuan: entitas, layanan, jenis data ([[Pohon keputusan regulasi yang berlaku untuk sistem]]).
2. Ambil kewajiban yang tumpang tindih dari [[Matriks kewajiban lintas regulasi BI OJK PDP]] supaya tidak ada dua baris untuk satu kontrol.
3. Telusuri ke kontrol keamanan dan kerangka lewat [[Padanan tematik regulasi ke ISO 27001]].
4. Pakai [[Checklist kepatuhan perancangan sistem baru]] sebagai daftar pertanyaan saat sistem baru, lalu masukkan butirnya ke register.
5. Tandai baris yang bergantung catatan belum `verified`.
6. Tetapkan pemilik dan tinjau lintas fungsi (hukum, kepatuhan, TI, bisnis).

### Horizon scanning
| Aspek | Praktik |
|---|---|
| Sumber primer | Situs resmi regulator (mis. ojk.go.id dan situs BI), publikasi peraturan, siaran pers, konsultasi publik |
| Sumber sekunder | Asosiasi industri, firma hukum, media; **hanya petunjuk**, selalu dicek ke teks resmi |
| Ritme | Pemantauan rutin (mis. mingguan), ringkasan bulanan, tinjauan register per kuartal |
| Klasifikasi sinyal | Rancangan atau konsultasi, terbit belum berlaku, berlaku, direvisi atau dicabut |
| Pencatat | Satu orang atau tim penanggung jawab pemantauan, dengan pengganti |
| Keluaran | Entri di log perubahan: sumber, tanggal, ringkasan, tingkat urgensi, pemilik analisis |

Setiap sinyal "terbit" membuka tiket analisis dampak. Sinyal "rancangan" dicatat dan dipantau, belum dibangun kontrolnya kecuali diputuskan.

### Analisis dampak
| Pertanyaan | Isi |
|---|---|
| Apa yang berubah? | Ringkasan kata sendiri, ditambah rujukan ke teks resmi |
| Apakah berlaku bagi kita? | Entitas, layanan, data, wilayah; keputusan hukum bila tak jelas |
| Dampak ke kontrol | Kontrol baru, ubah, atau tidak berubah |
| Dampak ke proses, sistem, data, vendor | Daftar sistem dan kontrak terdampak |
| Masa transisi dan tenggat | Dibaca dari teks atau catatan `verified`; bila belum jelas, ajukan sebagai pertanyaan |
| Usaha dan biaya | Perkiraan kasar, ketergantungan, risiko |
| Pemilik dan keputusan | Siapa memutuskan adopsi dan kapan |

Hasilnya diputuskan dalam forum kepatuhan atau komite yang berwenang; analisis teknis tidak menggantikan keputusan hukum.

### Rencana adopsi dan tenggat
Perencanaan mundur dari tenggat dengan jeda pengaman: rancang kontrol, ubah kebijakan, bangun atau konfigurasi, latih, uji, kumpulkan bukti, lalu verifikasi sebelum tenggat. Pantau lewat papan berstatus (dalam rencana, berjalan, menunggu uji, selesai, terlambat) dengan pemilik dan tanggal. Bila terancam terlambat, eskalasi lebih awal dan catat pengecualian atau rencana mitigasi lewat jalur resmi ([[IT compliance - kebijakan dan prosedur]]). Perubahan sistem berskala besar sering menyentuh jadwal rilis; selaraskan dengan manajemen perubahan ([[IT Service Management]]).

### Mengelola tafsir dan konfirmasi ke regulator
| Langkah | Isi | Pemilik |
|---|---|---|
| Identifikasi ketidakjelasan | Kalimat mana yang bisa dibaca lebih dari satu cara, atau benturan antar-regulasi | Kepatuhan |
| Kumpulkan dasar | Teks resmi, catatan kit, praktik industri sebagai petunjuk | Kepatuhan |
| Pendapat hukum | Tertulis, dengan asumsi | Hukum |
| Keputusan internal | Tafsir yang dipakai sementara dan alasannya | Pejabat kepatuhan dan hukum |
| Konfirmasi ke regulator | Surat atau forum resmi, dengan pertanyaan spesifik; **kontak dan isi pertanyaan disetujui pihak berwenang** | Pejabat kepatuhan dan hukum |
| Catat jawaban | Tanggal, bentuk (tertulis atau lisan), bobotnya | Kepatuhan |
| Terapkan dan tinjau | Perbarui register dan kontrol; tetapkan tanggal tinjau ulang | Pemilik kewajiban |

Jawaban lisan dari staf regulator bukan jaminan tertulis; catat sifat dan sumbernya. Satu tafsir bisa kedaluwarsa saat aturan berubah, jadi beri tanggal tinjau.

### Jejak keputusan
Format ringkas per keputusan tafsir atau adopsi:
| Bidang | Isi |
|---|---|
| ID dan tanggal | |
| Pertanyaan atau perubahan | |
| Dasar (id catatan regulasi dan tanggal `verified`) | |
| Opsi dan rekomendasi | |
| Keputusan dan pemutus | |
| Dampak ke register, kontrol, dan tenggat | |
| Tinjau ulang kapan | |

Simpan di repositori terkendali dengan versi (lihat [[Git management]] bila memakai Git); jangan memuat data pribadi atau secret.

### Anti-pattern
Register yang hanya spreadsheet tidak dirawat; menyalin teks regulasi ke register (usang saat aturan berubah); pemilik "tim kepatuhan" untuk semuanya; status "patuh" di kolom status; memakai ringkasan firma hukum atau media sebagai satu-satunya sumber; tak ada tenggat; tafsir diputuskan teknisi tanpa hukum; konfirmasi ke regulator dilakukan banyak orang berbeda tanpa koordinasi; riwayat keputusan tidak disimpan.

### Kapan jangan
Jangan memasukkan setiap pasal sebagai baris sendiri bila satu kontrol menjawab banyak pasal sekaligus; kelompokkan per tema kewajiban. Jangan membangun register terpisah per tim; satu register dengan filter. Jangan menunggu register "lengkap": mulai dari kewajiban berisiko tinggi.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| ISO 37301 meminta kewajiban kepatuhan diidentifikasi dan risiko kepatuhan dievaluasi sebagai dasar sistem manajemen | cocok | https://committee.iso.org/files/live/sites/tc309/files/FAQ%2037301/ISO%2037301%20FAQs,%20May%202022.pdf |
| Badan tata kelola menjaga pengawasan atas kepatuhan terhadap tuntutan hukum, regulasi, dan etika (model tiga lini IIA) | cocok untuk versi 2020; versi itu kini digantikan pernyataan posisi IIA Juli 2026, belum dicek ke versi baru | https://www.theiia.org/globalassets/documents/resources/the-iias-three-lines-model-an-update-of-the-three-lines-of-defense-july-2020/three-lines-model-updated-english.pdf |

Isi register, ritme pemantauan, dan templat adalah rekomendasi, bukan klaim sumber. Isi regulasi Indonesia sengaja tidak dikutip di sini; baca dari catatan regulasi `verified`. Dibaca 2026-11-03.

## Verifikasi (2026-11-05)
Nama, tahun, dan status standar yang dikutip dicek ke sumber resmi atau katalog. Isi praktik umum dalam catatan ditulis dari praktik umum, bukan dikutip dari standar.
- ISO/IEC 27001:2022: https://www.kiwa.com/en/news/changes--to-isoiec-270012022/
- ISO 37301:2021: https://committee.iso.org/sites/tc309/home/projects/published/iso-37301-compliance-management.html
