---
node_id: met-itcomp-pemeriksaan-regulator-penunjuk
node_para: resource
title: Penunjuk: pemeriksaan, laporan berkala, dan komunikasi dengan regulator
type: method
status: draf
source: asumsi
updated: 2026-11-03
verified: belum
summary: Penunjuk (bukan isi aturan) untuk menangani pemeriksaan OJK dan BI, permintaan data, laporan berkala, insiden, dan tindak lanjut temuan: tabel kegiatan, pertanyaan kepatuhan, dan catatan regulasi yang harus dibaca.
part_of: [IT compliance]
relates: [IT compliance - program kepatuhan TI, IT compliance - register kewajiban dan perubahan regulasi, Bukti kepatuhan kesiapan audit dan continuous compliance, Manajemen risiko pihak ketiga dan alih daya TI, Operasionalisasi kepatuhan pelindungan data pribadi, Audit TI - temuan peringkat risiko laporan dan tindak lanjut, IT audit, Regulasi Bank Indonesia untuk PJP, Regulasi perbankan OJK, Matriks kewajiban lintas regulasi BI OJK PDP, Pohon keputusan regulasi yang berlaku untuk sistem, POJK 11-POJK.03-2022 penyelenggaraan TI oleh bank umum, SEOJK 29-SEOJK.03-2022 ketahanan dan keamanan siber bank umum, PADK OJK 1 2026 penyelenggaraan TI oleh bank umum, Panduan OJK untuk bank umum - resiliensi digital tata kelola AI media sosial, POJK 18-POJK.03-2016 manajemen risiko bank umum, Matriks kewajiban lintas peraturan perbankan OJK untuk sistem bank dan mitra PJP]
---
## Inti
- **Ini penunjuk, bukan sumber kewajiban**: tidak mengutip pasal atau angka; cek `verified` catatan yang ditunjuk. Status `draf` dan `source: asumsi` disengaja.
- **Pertama tentukan rezim**: bank, penyelenggara pembayaran berizin BI, atau OJK non-bank ([[Pohon keputusan regulasi yang berlaku untuk sistem]]).
- **Pemeriksaan adalah proyek** dengan koordinator, pelacak permintaan, dan arsip; chat ad hoc menghasilkan jawaban yang bertentangan.
- **Satu pintu komunikasi**: semua jawaban ke regulator ditinjau kepatuhan dan hukum sebelum dikirim.
- **Tenggat laporan dan insiden** dibaca dari catatan regulasi lalu masuk [[IT compliance - register kewajiban dan perubahan regulasi]], bukan dari ingatan.
- **Temuan regulator** masuk register tindak lanjut dengan pemilik, tenggat, dan bukti penutupan.
- **Penentuan "patuh" dan komunikasi resmi** milik pejabat kepatuhan dan hukum.

## Detail
### Cara memakai catatan ini
1. Cari baris kegiatan yang relevan pada tabel di bawah.
2. Baca catatan yang ditunjuk; cek bidang `verified`, `status`, dan bagian "yang belum terkonfirmasi" atau "celah" di dalamnya.
3. Bila catatan `verified: belum` atau `source: asumsi`, jangan dijadikan syarat tetap; minta kepatuhan atau hukum membaca teks resmi.
4. Catat kewajiban yang sudah dikonfirmasi ke register kewajiban lengkap dengan pemilik dan bukti.

### Kegiatan lawan pertanyaan kepatuhan lawan catatan
| Kegiatan | Pertanyaan kepatuhan yang diajukan | Catatan yang harus dibaca |
|---|---|---|
| Menentukan regulator dan rezim yang berlaku | Entitas kita masuk kategori apa? Aturan mana mengikat langsung, mana hanya melalui bank mitra? | [[Pohon keputusan regulasi yang berlaku untuk sistem]], [[Regulasi Bank Indonesia untuk PJP]], [[Regulasi perbankan OJK]], [[Matriks kewajiban lintas regulasi BI OJK PDP]] |
| Persiapan pemeriksaan TI | Apa cakupan pemeriksaan? Kontrol TI mana yang diharapkan ada dan dibuktikan? | [[POJK 11-POJK.03-2022 penyelenggaraan TI oleh bank umum]], [[PADK OJK 1 2026 penyelenggaraan TI oleh bank umum]], [[POJK 18-POJK.03-2016 manajemen risiko bank umum]]; untuk penyelenggara pembayaran: [[Regulasi Bank Indonesia untuk PJP]] dan anggotanya |
| Kesiapan bukti | Bukti apa dihasilkan tiap kontrol, siapa pemiliknya, berapa lama disimpan? | [[Bukti kepatuhan kesiapan audit dan continuous compliance]], [[IT compliance - register kewajiban dan perubahan regulasi]] |
| Pengelolaan permintaan data dan dokumen | Siapa menerima, menyetujui, dan mengirim? Format dan saluran apa yang diminta? Adakah rahasia bank atau data pribadi dalam data yang diminta? | Catatan pelaporan di [[PADK OJK 1 2026 penyelenggaraan TI oleh bank umum]]; rahasia bank dan PDP di [[Matriks kewajiban lintas regulasi BI OJK PDP]] dan [[Operasionalisasi kepatuhan pelindungan data pribadi]] |
| Protokol komunikasi dengan regulator | Siapa juru bicara? Apa yang boleh dijanjikan? Siapa menandatangani? | Kebijakan internal ([[IT compliance - program kepatuhan TI]]); tidak ada catatan regulasi khusus, keputusan kepatuhan dan hukum |
| Pelaporan insiden dan siber | Insiden apa yang wajib dilapor, ke siapa, dalam berapa lama, dengan isi apa? Ada beberapa penerima dengan tenggat berbeda? | [[SEOJK 29-SEOJK.03-2022 ketahanan dan keamanan siber bank umum]], [[PBI 2 2024 dan PADG 24 2024 keamanan sistem informasi dan ketahanan siber]], [[Matriks kewajiban lintas peraturan perbankan OJK untuk sistem bank dan mitra PJP]], [[Matriks kewajiban lintas regulasi BI OJK PDP]], serta [[UU 27 2022 pelindungan data pribadi]] untuk data pribadi |
| Laporan berkala (rutin) | Laporan apa, periode, format, saluran, dan penanggung jawab data? | [[PADK OJK 1 2026 penyelenggaraan TI oleh bank umum]], [[PADG 32 2025 pengaturan industri sistem pembayaran]], [[Matriks kewajiban lintas peraturan perbankan OJK untuk sistem bank dan mitra PJP]], kalender di [[Matriks kewajiban lintas regulasi BI OJK PDP]] |
| Penilaian mandiri (self-assessment) | Penilaian apa yang wajib, kapan posisi data, siapa menilai, bagaimana hasil dilaporkan? | [[SEOJK 29-SEOJK.03-2022 ketahanan dan keamanan siber bank umum]], [[SEOJK 24-SEOJK.03-2023 penilaian maturitas digital bank umum]], [[PADG 32 2025 pengaturan industri sistem pembayaran]], [[PBI 2 2024 dan PADG 24 2024 keamanan sistem informasi dan ketahanan siber]] |
| Audit atau uji berkala yang diminta regulasi | Audit dan uji teknis apa dan seberapa sering, oleh siapa (independen atau tidak)? | Catatan siber dan KKS di atas; [[IT audit]] untuk metode |
| Pihak ketiga dalam pemeriksaan | Regulator dapat meminta informasi vendor? Kontrak vendor mendukung? | [[Manajemen risiko pihak ketiga dan alih daya TI]], [[POJK 11-POJK.03-2022 penyelenggaraan TI oleh bank umum]], [[Matriks kewajiban lintas regulasi BI OJK PDP]] |
| Menanggapi panduan non-peraturan | Apakah ini kewajiban mengikat atau bahan rujukan? | [[Panduan OJK untuk bank umum - resiliensi digital tata kelola AI media sosial]] (jangan dijadikan syarat tetap tanpa keputusan hukum) |
| Entitas OJK non-bank (gadai saham, supply chain financing) | Aturan pelaporan dan pemeriksaan apa untuk jenis izin kita? | [[Gadai saham (kerangka)]], [[Penentuan entitas dan izin untuk gadai saham (tiga jalur)]], [[Supply chain SCM dan SCF]], [[Penentuan model bisnis dan izin untuk supply chain financing]], [[POJK 3 Tahun 2024 tentang Penyelenggaraan Inovasi Teknologi Sektor Keuangan (ITSK)]] |
| Pelacakan temuan pemeriksaan | Temuan, akar masalah, rencana, tenggat, bukti penutupan, persetujuan? | [[Audit TI - temuan peringkat risiko laporan dan tindak lanjut]] (metode); tenggat tindak lanjut dari surat temuan resmi |

### Status verifikasi catatan yang ditunjuk (per pembacaan 2026-11-03)
Bidang ini dibaca dari frontmatter masing-masing catatan; periksa ulang karena berubah.
| Catatan | `verified` | `source` | Catatan |
|---|---|---|---|
| [[Regulasi Bank Indonesia untuk PJP]] | bertanggal | asumsi | Hub; membawa celah dan status yang belum terkonfirmasi |
| [[Regulasi perbankan OJK]] | bertanggal | asumsi | Hub; menyatakan aturan OJK di sana mengikat bank umum |
| [[Matriks kewajiban lintas regulasi BI OJK PDP]] | tidak ada bidang | rekomendasi | Pemetaan buatan sendiri, bukan sumber hukum |
| [[POJK 11-POJK.03-2022 penyelenggaraan TI oleh bank umum]] | bertanggal | doc | Dibaca dari teks resmi menurut catatan |
| [[SEOJK 29-SEOJK.03-2022 ketahanan dan keamanan siber bank umum]] | bertanggal | doc | Idem |
| [[PADK OJK 1 2026 penyelenggaraan TI oleh bank umum]] | bertanggal | doc | Idem |
| [[POJK 18-POJK.03-2016 manajemen risiko bank umum]] | bertanggal | doc | Idem |
| [[Panduan OJK untuk bank umum - resiliensi digital tata kelola AI media sosial]] | belum | asumsi | Panduan; isi belum dibaca, status mengikat tak dinyatakan |
| [[Matriks kewajiban lintas peraturan perbankan OJK untuk sistem bank dan mitra PJP]] | bertanggal | asumsi | Rangkuman buatan, bukan sumber hukum |
| [[PBI 2 2024 dan PADG 24 2024 keamanan sistem informasi dan ketahanan siber]] (PADG 24/2024 sudah diubah PADG 29/2026; ditetapkan 31 Desember 2024 menurut teks BI, PADG 29/2026 ditetapkan 25 September 2026), [[PADG 32 2025 pengaturan industri sistem pembayaran]] | bertanggal | doc | Idem |
| [[POJK 3 Tahun 2024 tentang Penyelenggaraan Inovasi Teknologi Sektor Keuangan (ITSK)]] | bertanggal | doc | Berstatus draf; hanya sebagian dibaca |

Tanggal verifikasi pada catatan berarti sumber dibaca pada tanggal itu, bukan bahwa aturan tak berubah sejak itu. Sebelum pemeriksaan nyata, mintalah kepatuhan memastikan aturan masih berlaku.

### Siklus pemeriksaan
| Fase | Aktivitas | Keluaran |
|---|---|---|
| Sebelum pemberitahuan | Kalender laporan dan kontrol, pemeriksaan bukti rutin, simulasi (dry run) | Paket bukti siap, pelacak kosong tetapi tertata |
| Pemberitahuan diterima | Daftar ruang lingkup dan periode, penunjukan koordinator dan juru bicara, ruang kerja aman | Rencana pemeriksaan, jadwal, anggota tim |
| Pengumpulan | Setiap permintaan dicatat di pelacak: ID, peminta, tanggal, pemilik, tenggat, status, versi jawaban | Pelacak permintaan |
| Tinjauan | Pemilik menjawab, kepatuhan dan hukum meninjau, data sensitif dicek (rahasia bank, data pribadi) | Jawaban tersetujui |
| Pengiriman | Hanya lewat saluran resmi yang diminta; salinan arsip dan bukti kirim | Arsip komunikasi |
| Sesi wawancara atau kunjungan | Persiapan topik, siapa menjawab apa, catatan rapat, tindak lanjut | Notulen, daftar tugas |
| Temuan sementara | Tanggapan faktual, koreksi salah paham, tidak berdebat soal tafsir tanpa hukum | Tanggapan tertulis |
| Temuan akhir | Masuk register tindak lanjut dengan pemilik dan tenggat | Register temuan |
| Penutupan | Bukti perbaikan, tinjauan efektivitas, pelaporan ke komite | Laporan penutupan |
| Pelajaran | Retrospektif: apa yang lambat, apa yang hilang | Perbaikan program |

### Pelacak permintaan (kolom usulan)
| ID | Tanggal | Peminta | Isi permintaan | Pemilik | Tenggat (dari surat) | Status | Peninjau kepatuhan atau hukum | Versi terkirim | Catatan sensitivitas |
|---|---|---|---|---|---|---|---|---|---|

### Register laporan berkala (kolom usulan)
| Laporan | Dasar (id catatan regulasi) | Frekuensi dan posisi data | Penerima dan saluran | Penyiap | Penyetuju | Bukti kirim | Status `verified` catatan dasar |
|---|---|---|---|---|---|---|---|

Isi kolom frekuensi dan tenggat dari catatan regulasi yang sudah dikonfirmasi, bukan dari ingatan.

### Protokol komunikasi (usulan untuk disepakati dengan kepatuhan dan hukum)
- Satu koordinator per pemeriksaan, satu juru bicara per topik, daftar nama dan wakil.
- Semua jawaban tertulis; jawaban lisan di wawancara diikuti ringkasan tertulis yang ditinjau.
- Jangan menjawab di luar pengetahuan; "kami konfirmasi dan menyampaikan secara tertulis" lebih baik daripada tebakan.
- Jangan mengubah, menghapus, atau "merapikan" bukti setelah pemberitahuan pemeriksaan; penahanan dokumen (legal hold) diumumkan.
- Konflik antar aturan (misalnya dua tenggat berbeda) dieskalasi ke kepatuhan dan hukum, bukan diselesaikan tim teknis.
- Informasi sensitif (rahasia bank, data pribadi) dikirim lewat saluran aman dan seminimal perlu.

### Anti-pattern
- Menjawab regulator lewat jalur informal dari banyak orang.
- Mengirim data mentah bernilai pribadi besar-besaran tanpa menilai dasar dan keamanannya.
- Menunda pelaporan insiden sambil menunggu "kepastian" padahal ada notifikasi awal.
- Menutup temuan dengan dokumen kebijakan baru tanpa bukti kontrol berjalan.
- Mengandalkan ringkasan kit sebagai dasar surat resmi tanpa membaca teks aturan.
- Menyatakan "sudah patuh" kepada regulator dari dasbor internal tanpa tinjauan kepatuhan dan hukum.

### Kapan jangan
- Jangan memakai catatan ini sebagai daftar kewajiban; ia hanya penunjuk.
- Jangan menyalin isi catatan `verified: belum` ke dokumen resmi.
- Jangan mengeksekusi aturan OJK bank umum pada entitas non-bank tanpa keputusan hukum bahwa itu berlaku.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| Catatan ini tidak memuat klaim regulasi spesifik (pasal, tenggat, angka) | tak terverifikasi (disengaja; hanya penunjuk dan metode umum) | - |
| Status `verified` dan `source` catatan yang ditunjuk | cocok terhadap frontmatter catatan di kit saat dibaca (bukan sumber resmi eksternal) | catatan di kit |
| Aturan OJK untuk bank umum mengikat bank, bukan otomatis penyelenggara non-bank | tak terverifikasi ke sumber resmi (mengacu pernyataan hub regulasi di kit); keputusan hukum | - |
| Protokol dan siklus pemeriksaan | tak terverifikasi (usulan metode, berstatus asumsi) | - |

Catatan ini rujukan metode, bukan nasihat hukum atau pernyataan kepatuhan; status patuh ditetapkan pejabat kepatuhan dan hukum.

## Verifikasi (2026-11-05): belum
Mengutip PBI 2/2024 dan PADG 24/2024 (belum dibaca dari BI), PADG 32/2025 (baru sumber sekunder), serta SEOJK terkait yang belum dicek ulang di sini.
Status `verified` tetap belum sampai alasan ini tertutup.

## Verifikasi (2026-11-06): pembaruan
Pembaruan: PBI 2/2024, PADG 24/2024, PADG 32/2025, POJK 11/2022, dan POJK 3/2024 sudah ada. Yang masih belum: POJK 18/2016, SEOJK 24/2023, dan SEOJK 29/2022 belum dicek.

## Verifikasi (2026-11-06): pembaruan lanjutan
Pembaruan (2026-11-06): keberadaan regulasi yang tersisa kini dicek ke halaman resmi, dan muncul beberapa hal yang harus ditinjau kepatuhan. `verified` tetap belum.

| Klaim | Hasil | Sumber |
|---|---|---|
| POJK 18/POJK.03/2016 penerapan manajemen risiko bank umum ada | cocok (halaman OJK) | https://ojk.go.id/id/kanal/perbankan/regulasi/peraturan-ojk/Pages/POJK-Nomor-18.POJK.03.2016.aspx |
| POJK 18/2016: pasal 20, 21, 22, dan 24 dicabut oleh POJK 13/POJK.03/2021 | belum terkonfirmasi; satu sumber sekunder, teks konsolidasi belum dibuka | https://jurnal.radenfatah.ac.id/index.php/I-Finance/article/download/29765/8988/96456 |
| SEOJK 24/SEOJK.03/2023 penilaian tingkat maturitas digital bank umum ada, berlaku 14 Desember 2023 | cocok (halaman OJK) | https://ojk.go.id/id/regulasi/Pages/Penilaian-Tingkat-Maturitas-Digital-Bank-Umum.aspx |
| SEOJK 29/SEOJK.03/2022 ketahanan dan keamanan siber bank umum ada, diterbitkan 27 Desember 2022 | cocok (halaman OJK) | https://ojk.go.id/id/regulasi/Pages/Ketahanan-dan-Keamanan-Siber-Bagi-Bank-Umum.aspx |
| SEOJK 24/2023 menggantikan penilaian maturitas di SEOJK 29/2022 | tidak pasti: ringkasan pencarian menyebut penggantian, teks SEOJK tidak dibuka. Catatan menyebut kedua SEOJK sebagai penilaian mandiri, jadi perlu dicek ulang | https://ojk.go.id/id/regulasi/Pages/Penilaian-Tingkat-Maturitas-Digital-Bank-Umum.aspx |
| PBI 2/2024 dan PADG 24/2024 ada | cocok (halaman BI) | https://www.bi.go.id/id/publikasi/peraturan/Pages/PBI_022024.aspx ; https://www.bi.go.id/id/publikasi/peraturan/Pages/PADG_242024.aspx |
| PADG 24/2024 telah diubah PADG 29/2026 | cocok sebagian (daftar BI memuat PADG 29/2026). Catatan ini belum menyebut perubahan tersebut, sehingga baris "PBI 2 2024 dan PADG 24 2024" perlu diperbarui | https://www.bi.go.id/id/publikasi/peraturan/Pages/PADG-292026.aspx |
| Tanggal berlaku PADG 24/2024 | bertentangan: 31 Desember 2024 (satu sumber) dan 31 Januari 2025 (sumber lain). Belum dicek ke teks BI | - |
| PADG 32/2025 ada sebagai pelaksana PBI 10/2025 | keberadaan cocok (halaman BI). Tanggal berlaku 31 Maret 2026 hanya dari sumber sekunder | https://www.bi.go.id/id/publikasi/peraturan/Pages/PADG_322025.aspx |

Yang masih belum: isi pasal SEOJK 24/2023 dan 29/2022 yang dirujuk untuk penilaian mandiri, isi PADG 32/2025 untuk laporan berkala, PADK OJK 1/2026, UU 27/2022, dan POJK 3/2024 (draf, sebagian). Klaim bahwa aturan OJK untuk bank umum tidak otomatis mengikat penyelenggara non-bank tetap keputusan hukum, bukan klaim yang bisa diverifikasi dari sumber. Pembagian tugas, siklus pemeriksaan, dan protokol komunikasi adalah praktik umum atau usulan, sesuai label di catatan.

## Verifikasi (2026-11-06): pembaruan lanjutan (3)
Pembaruan (2026-11-06): tanggal berlaku PADG 24/2024 kini dicocokkan ke teks PDF resmi BI. PDF menyatakan ditetapkan 31 Desember 2024 dan (Pasal 66) mulai berlaku pada tanggal ditetapkan, sehingga tanggal 31 Januari 2025 dari sumber sekunder tidak didukung teks BI. PADG 29/2026 ditetapkan 25 September 2026 dan mulai berlaku pada tanggal ditetapkan (Pasal II). `verified` tetap belum.

| Klaim | Hasil | Sumber |
|---|---|---|
| PADG 24/2024 ditetapkan 31 Des 2024, mulai berlaku pada tanggal ditetapkan | cocok (teks PDF BI, Pasal 66); klaim 31 Jan 2025 tidak didukung | https://www.bi.go.id/id/publikasi/peraturan/Documents/PADG_242024.pdf |
| PADG 29/2026 ditetapkan 25 Sep 2026, mengubah PADG 24/2024 | cocok (teks PDF BI, judul dan Pasal II) | https://www.bi.go.id/id/publikasi/peraturan/Documents/PADG-292026.pdf |

Belum diperiksa di putaran ini: POJK 18/2016 (klaim pasal dicabut) dan SEOJK 24/2023 yang menggantikan SEOJK 29/2022. Isi regulasi lain tidak dikutip.

## Status (2026-11-06)
Dilewati atas permintaan pemilik. Tetap `verified: belum` dan tidak dihapus: catatan ini masih dirujuk 2 catatan lain, jadi belum ada dasar penghapusan (aturan H24 mensyaratkan tidak ada keterkaitan sama sekali). Penghapusan hanya dilakukan setelah pemilik mengonfirmasi secara eksplisit.
