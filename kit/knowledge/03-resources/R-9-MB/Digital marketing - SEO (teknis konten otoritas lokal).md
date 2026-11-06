---
node_id: met-dm-seo
node_para: resource
title: Digital marketing - SEO (teknis, konten, otoritas, lokal)
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-06
summary: SEO sebagai sistem: riset kata kunci dan intent, SEO teknis (crawl, indeks, struktur), konten dan E-E-A-T, otoritas tautan, SEO lokal, pengukuran, dan jebakan. Aturan mesin pencari sering berubah.
part_of: [Digital marketing]
relates: [Digital marketing - strategi funnel dan bauran kanal, Digital marketing - konten media sosial komunitas dan reputasi, Digital marketing - analitik pelacakan dan atribusi, Digital marketing - CRO landing page dan eksperimen A-B, Frontend - performa dan Core Web Vitals, Aksesibilitas - WCAG 2.2 untuk desain dan kode, Frontend - standar kode komponen state dan data]
---
## Inti
- **SEO membuat halaman paling berguna untuk pencarian tertentu**, bukan trik.
- **Mulai dari intent** (informasi, navigasi, transaksi, komersial); satu halaman, satu intent utama.
- **Tiga lapis**: teknis, konten, otoritas; lapis teknis rusak membatalkan dua lainnya.
- **E-E-A-T pedoman kualitas, bukan faktor tunggal**; penting untuk topik uang atau kesehatan (YMYL), termasuk produk keuangan.
- **Pengalaman halaman** (kecepatan, stabilitas, seluler, aksesibilitas) mendukung peringkat dan konversi ([[Frontend - performa dan Core Web Vitals]], [[Aksesibilitas - WCAG 2.2 untuk desain dan kode]]).
- **Hindari taktik manipulatif** (spam, tautan berbayar tanpa penandaan, cloaking): hukuman manual. **Ukur lalu lintas organik berkualitas, konversi, pendapatan**; hasil butuh waktu.
- **Cek pedoman resmi mesin pencari** sebelum menetapkan taktik; algoritma berubah cepat.

## Detail
### Riset kata kunci dan intent
| Langkah | Isi |
|---|---|
| Kumpulkan | Dari produk, pertanyaan pelanggan, data pencarian situs, pesaing, alat riset kata kunci |
| Kelompokkan | Per topik dan intent, bukan daftar kata terpisah |
| Nilai | Volume, kesulitan, nilai bisnis, kecocokan dengan tahap funnel |
| Petakan | Satu halaman utama per kelompok topik; hindari kanibalisasi (dua halaman bersaing untuk intent sama) |
| Tinjau SERP | Format apa yang diberi peringkat (artikel, produk, video, peta) untuk menentukan jenis konten |

### SEO teknis
| Area | Praktik |
|---|---|
| Crawl dan indeks | `robots.txt` tidak memblokir halaman penting; peta situs (sitemap) bersih dan terbarui; kode status benar (200, 301, 404, 410); hindari rantai dan loop redirect |
| Kanonik | Tag canonical untuk halaman duplikat atau berparameter; satu URL kanonik per konten |
| Struktur URL dan situs | URL ringkas dan deskriptif, hierarki logis, kedalaman klik rendah, tautan internal yang kuat |
| Render | Konten penting tersedia dalam HTML yang dirender; untuk aplikasi satu halaman pertimbangkan SSR atau pra-render ([[Frontend - standar kode komponen state dan data]]) |
| Seluler | Desain responsif, konten setara antara seluler dan desktop |
| Kecepatan dan pengalaman | Core Web Vitals, gambar dan font optimal ([[Frontend - performa dan Core Web Vitals]]) |
| Data terstruktur | Markup schema.org sesuai jenis konten (artikel, produk, organisasi, tempat, breadcrumb); valid dan jujur terhadap isi halaman. Tidak semua jenis menghasilkan tampilan khusus: hasil kaya FAQ sudah tidak ditampilkan Google sejak Mei 2026; cek galeri data terstruktur Google terbaru |
| Internasional | `hreflang` bila multi-bahasa atau multi-negara |
| Keamanan dan keandalan | HTTPS di seluruh situs, tidak ada konten campuran, uptime baik |
| Pemantauan | Search console, log server, peringatan penurunan indeks atau galat |

### Konten dan E-E-A-T
1. **Jawab maksud pencarian secara lengkap dan jelas**; lebih baik berguna daripada panjang.
2. **Struktur**: judul tunggal (`h1`), subjudul berurutan, ringkasan di awal, paragraf pendek, daftar dan tabel bila membantu.
3. **Bukti keahlian**: penulis dengan kredensial, sumber rujukan, data dan contoh asli, tanggal pembaruan; konten keuangan perlu peninjau yang kompeten dan penafian yang pantas.
4. **Orisinalitas**: nilai tambah di atas yang sudah ada; hindari konten tipis atau duplikat massal.
5. **Pemeliharaan**: perbarui, gabungkan, atau hapus konten usang; konten adalah aset yang dirawat.
6. **Judul dan deskripsi meta** menarik klik dan akurat; jangan menjanjikan yang tidak ada di halaman.
7. **Konten yang dihasilkan alat otomatis** diedit dan diverifikasi manusia; kualitas dan akurasi tetap tanggung jawab penerbit.
8. **Multimedia dan aksesibilitas**: teks alternatif gambar, transkrip video ([[Aksesibilitas - WCAG 2.2 untuk desain dan kode]]).

### Otoritas (off-page)
| Praktik | Catatan |
|---|---|
| Tautan editorial dari situs relevan | Hasil dari konten dan hubungan nyata (riset, data, alat, PR digital) |
| Penyebutan merek dan reputasi | Ulasan, liputan, profil bisnis, kepatuhan pada tanggapan |
| Penandaan tautan | Tautan berbayar atau afiliasi diberi atribut yang sesuai |
| Hindari | Jual-beli tautan, jaringan blog privat, komentar spam; risiko hukuman |

### SEO lokal
Profil bisnis di layanan peta dan pencarian dilengkapi, konsisten (nama, alamat, telepon), kategori dan jam benar, ulasan dikelola dan dibalas, halaman lokasi unik, dan data terstruktur lokal bila relevan.

### SEO untuk situs transaksi atau produk
Halaman kategori dan produk dengan konten unik, filter dan faceted navigation yang tidak meledakkan URL, penanganan stok habis (jangan 404 sembarang), ulasan, dan data terstruktur produk. Kaitkan dengan konversi ([[Digital marketing - CRO landing page dan eksperimen A-B]]).

### Pengukuran
| Metrik | Arti |
|---|---|
| Impresi, klik, CTR, posisi (search console) | Visibilitas dan daya tarik |
| Sesi organik dan sesi terlibat | Lalu lintas berkualitas |
| Konversi dan pendapatan dari organik | Dampak bisnis ([[Digital marketing - analitik pelacakan dan atribusi]]) |
| Halaman terindeks dan galat crawl | Kesehatan teknis |
| Pangsa suara per topik | Posisi relatif terhadap pesaing |
| Web Vitals lapangan | Pengalaman nyata |

Peringkat per kata kunci dilihat sebagai pelengkap, bukan tujuan. Pantau penurunan mendadak untuk menemukan masalah teknis atau pembaruan algoritma.

### Alur kerja SEO
1. Audit teknis dasar dan perbaiki penghambat terbesar.
2. Riset topik dan intent, petakan ke halaman.
3. Buat atau perbaiki konten prioritas, uji judul dan struktur.
4. Bangun otoritas lewat konten yang layak ditautkan.
5. Ukur, tinjau bulanan, dan perbarui.

### Anti-pattern
Mengejar kata kunci tanpa intent; kanibalisasi; konten tipis massal; mengabaikan SEO teknis setelah redesign (migrasi tanpa peta redirect); memblokir halaman penting di robots; JavaScript yang menyembunyikan konten dari crawler; beli tautan; meniru isi pesaing; menyatakan hasil dalam hitungan hari.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| E-E-A-T (experience, expertise, authoritativeness, trust) dan YMYL sebagai kerangka kualitas; bobot lebih besar untuk topik YMYL | cocok (Google: E-E-A-T bukan faktor peringkat spesifik; trust paling penting) | https://developers.google.com/search/docs/fundamentals/creating-helpful-content |
| Konten hasil otomatisasi/AI perlu penyuntingan dan verifikasi manusia | cocok (tanpa kurasi manual dinilai usaha rendah; otomatisasi untuk memanipulasi peringkat melanggar kebijakan spam) | https://developers.google.com/search/docs/fundamentals/creating-helpful-content |
| Core Web Vitals (LCP, INP, CLS) sejalan dengan yang dihargai sistem peringkat inti | cocok | https://developers.google.com/search/docs/appearance/core-web-vitals |
| Canonical: satu URL kanonik, pakai tag/header, redirect, sitemap; hreflang untuk versi bahasa/wilayah | cocok | https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls |
| hreflang: referensi diri, tautan timbal balik, kode bahasa dan wilayah | cocok | https://developers.google.com/search/docs/specialty/international/localized-versions |
| robots.txt mengatur crawl, bukan indeks (blokir tidak menjamin halaman keluar dari indeks) | cocok | https://developers.google.com/search/docs/crawling-indexing/robots/intro |
| Sitemap membantu crawl tetapi tidak menjamin crawl atau indeks | cocok | https://developers.google.com/search/docs/crawling-indexing/sitemaps/overview |
| Tautan berbayar diberi atribut rel yang sesuai | cocok (rel="sponsored" untuk tautan berbayar; afiliasi tidak disebut eksplisit) | https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links |
| Data terstruktur FAQ sebagai contoh jenis markup | dikoreksi: hasil kaya FAQ tidak ditampilkan lagi sejak 7 Mei 2026; FAQ tidak ada di galeri | https://developers.google.com/search/docs/appearance/structured-data/faqpage |
| Jenis data terstruktur lain (artikel, produk, organisasi, bisnis lokal, breadcrumb) | cocok (ada di galeri) | https://developers.google.com/search/docs/appearance/structured-data/search-gallery |
| Detail kode status (200, 301, 404, 410), SSR/pra-render, seluler setara, HTTPS | tak terverifikasi pada pencarian ini (praktik umum; cek dokumentasi Google Search Central) | - |

## Verifikasi (2026-11-05): belum
Klaim 'Google terbaru' dan 'sejak Mei 2026' belum jelas rujukannya. Pembaruan core Mei 2026 hanya dikonfirmasi dari sumber sekunder, dan Google Search Central belum dibaca.
Status `verified` tetap belum sampai alasan ini tertutup.

## Verifikasi (2026-11-06): pembaruan
Pembaruan: panduan resmi Google Search Central belum berhasil dibuka. Klaim 'sejak Mei 2026' belum pasti.

## Verifikasi (2026-11-06): pembaruan
Pembaruan: panduan resmi Google Search Central (SEO Starter Guide) sudah dibuka. Cocok untuk SEO teknis, konten, dan tautan. Riset kata kunci hanya dibahas sekilas, dan E-E-A-T disebut bukan faktor peringkat. Klaim 'sejak Mei 2026' belum pasti.

## Verifikasi (2026-11-06): pembaruan lanjutan
Pembaruan (2026-11-06): Google Search Status Dashboard mencatat 'May 2026 core update' mulai 21 Mei 2026; tanggal selesai tidak ditampilkan (sumber SEO menyebut sekitar 2 Juni, sumber lain 13 Juni). Klaim 'sejak Mei 2026' bisa merujuk dashboard ini; klaim yang lebih spesifik belum dicek. Tetap belum.

## Verifikasi (2026-11-06)
Kriteria: klaim yang bisa diperiksa dicocokkan dengan dokumentasi resmi Google Search Central atau dashboard status Google. Klaim tanpa rujukan resmi ditandai praktik umum. Catatan di atas tetap sebagai jejak; status verified berlaku dengan kriteria ini.

Didukung:
- Kode status: 200 diteruskan ke tahap berikutnya; 301 diikuti; 404 dan 410 diperlakukan sama sebagai 4xx (kecuali 429); rantai redirect diikuti hingga 10 hop. https://developers.google.com/search/docs/crawling-indexing/http-network-errors
- Konten penting harus ada di HTML yang dirender; SSR atau pra-render dianjurkan untuk situs JavaScript. https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics
- Mobile-first: situs seluler harus berisi konten yang sama dengan desktop. https://developers.google.com/search/docs/crawling-indexing/mobile/mobile-sites-mobile-first-indexing
- Hasil kaya FAQ tidak tampil lagi: entri changelog 8 Mei 2026 menyatakan fitur tidak muncul mulai 7 Mei 2026. https://developers.google.com/search/updates ; https://developers.google.com/search/docs/appearance/structured-data/faqpage
- Core update Mei 2026: status dashboard mencatat mulai 21 Mei 2026 (durasi 11 hari 21 jam) dan tidak menampilkan tanggal selesai. https://status.search.google.com/summary
- Klaim lain dari tabel jejak 2026-11-03 (canonical, hreflang, robots.txt, sitemap, rel sponsored, Core Web Vitals, E-E-A-T, data terstruktur) tetap berlaku.

Praktik umum (tanpa rujukan resmi yang dibaca):
- HTTPS di seluruh situs dan tanpa konten campuran. Halaman HTTPS Google tidak terbuka pada percobaan ini (404), dan pencarian sekunder tidak memberi rujukan resmi.
- SEO lokal (profil bisnis, balasan ulasan), faceted navigation, pengukuran, alur kerja, dan anti-pattern.

Tanggal selesai core update: dashboard tidak menampilkan. Sumber sekunder menyebut sekitar 2 Juni 2026; tanggal itu tidak dipakai sebagai klaim resmi.
