---
node_id: met-anim-teknis-delivery
node_para: resource
title: Video dan animasi - spesifikasi teknis, warna, ekspor, dan delivery
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: belum
summary: Spesifikasi teknis: frame rate, resolusi dan rasio, ruang warna, codec dan format (termasuk alpha), area aman, caption dan subtitle, keselamatan penonton (kedip), ekspor per platform, dan pemeriksaan sebelum serah.
part_of: [Video dan animasi]
relates: [Video dan animasi - pipeline produksi peran QC dan revisi, Video dan animasi - narasi musik efek suara dan mix, Animasi - motion graphics tipografi bergerak dan compositing, Animasi - karakter 2D dan 3D rigging dan render, Animasi untuk produk digital - UI motion Lottie dan Rive, Aksesibilitas - WCAG 2.2 untuk desain dan kode, Digital marketing - konten media sosial komunitas dan reputasi]
---
## Inti
- **Tentukan spesifikasi sebelum produksi** dari tujuan tayang: frame rate, resolusi, rasio aspek, ruang warna, dan format akhir. Mengubahnya di akhir menyebabkan kerja ulang.
- **Kerja pada kualitas tertinggi yang wajar, kirim pada kualitas yang dibutuhkan.** Simpan master berkualitas tinggi; hasilkan ekspor per platform darinya.
- **Rencanakan satu karya untuk beberapa rasio** (horizontal, vertikal, kotak) dengan komposisi yang aman terhadap pemotongan.
- **Caption dan subtitle adalah bagian dari kualitas**, bukan tambahan ([[Aksesibilitas - WCAG 2.2 untuk desain dan kode]]).
- **Keselamatan penonton**: hindari kedip cepat dan pola kontras tinggi berulang yang dapat memicu ketidaknyamanan atau kejang pada orang yang peka.
- **Spesifikasi platform berubah.** Angka di sini adalah praktik umum; **cek ketentuan resmi platform dan penyiar** sebelum ekspor final.

## Detail
### Frame rate dan resolusi
| Hal | Acuan umum | Catatan |
|---|---|---|
| 24 fps | Nuansa sinematik | Lazim untuk film dan sebagian animasi |
| 25 fps | Acuan siaran sistem 50 Hz (PAL) | Umum di banyak negara; Indonesia kini memakai DVB-T2 untuk televisi digital terestrial dan siaran analog sudah dimatikan, jadi frame rate dan format serah ditetapkan penyiar: periksa kebutuhan penyiar |
| 30 atau 29,97 fps | Web dan sosial, standar NTSC | Umum untuk konten daring |
| 50 atau 60 fps | Gerak sangat halus, gim, olahraga | Berkas lebih besar; animasi gaya tradisional jarang memerlukannya |
| Konsistensi | Satu frame rate proyek dari awal | Konversi di tengah menyebabkan stutter |
| Resolusi | 1920x1080 (HD) umum; 3840x2160 (4K) bila diperlukan | Resolusi kerja dapat lebih tinggi dari ekspor |
| Vertikal | 1080x1920 untuk format pendek | Area aman terhadap antarmuka platform |
| Kotak dan 4:5 | 1080x1080, 1080x1350 | Umpan sosial |

### Rasio aspek dan area aman
| Hal | Praktik |
|---|---|
| Rasio utama | Tentukan sejak storyboard; komposisikan untuk rasio lain bila akan dipakai ulang |
| Area aman judul dan aksi | Teks penting di dalam area aman (acuan EBU R 95: sekitar 90 persen tengah layar untuk grafik dan judul, sekitar 93 persen untuk aksi penting) agar tidak terpotong |
| Antarmuka platform | Zona yang tertutup tombol, deskripsi, dan caption bawaan platform dihindari; periksa panduan platform |
| Elemen merek | Logo dan ajakan bertindak di zona aman |
| Pemotongan | Latar yang diperluas (bleed) di luar bingkai agar dapat dipotong |

### Warna
| Hal | Praktik |
|---|---|
| Ruang warna | Tetapkan pengelolaan warna proyek; untuk web dan sebagian besar sosial umumnya Rec.709 atau sRGB; HDR hanya bila tujuan mendukung |
| Konsistensi | Aset impor dikonversi ke ruang kerja yang sama |
| Pemantau | Pemeriksaan warna akhir di layar yang dikalibrasi, sambil menguji pada perangkat konsumen |
| Kontras dan keterbacaan | Teks dan elemen penting memenuhi kontras memadai ([[Aksesibilitas - WCAG 2.2 untuk desain dan kode]]) |
| Gamma dan rentang | Hindari pergeseran gamma antar-aplikasi dan antar-pemutar; uji hasil ekspor |
| Merek | Warna merek konsisten dengan pedoman; nilai diukur pada hasil akhir ([[UI - desain visual design token dan design system]]) |

### Codec dan format
| Kebutuhan | Pilihan umum | Catatan |
|---|---|---|
| Penyerahan web dan sosial | H.264 dalam kontainer MP4 | Kompatibilitas luas; laju bit dan profil mengikuti platform |
| Efisiensi lebih tinggi | H.265 (HEVC) atau AV1 | Dukungan pemutar bervariasi; uji |
| Master atau antara (mezzanine) | Codec kualitas tinggi untuk penyuntingan (mis. ProRes atau DNxHR) | Berkas besar, kualitas tinggi |
| Dengan transparansi (alpha) | ProRes 4444, urutan gambar PNG, atau format web dengan alpha | Periksa dukungan pemutar tujuan |
| Keluaran 3D berlapis | Urutan gambar berpresisi tinggi (mis. EXR) | Untuk compositing |
| Animasi ringan di web dan aplikasi | Format vektor (lihat [[Animasi untuk produk digital - UI motion Lottie dan Rive]]) | Alternatif video untuk antarmuka |
| Berkas statis | PNG untuk bingkai sampul, GIF hanya bila terpaksa (berat) | Gunakan video pendek sebagai ganti GIF bila memungkinkan |

### Laju bit dan ukuran
Tetapkan laju bit dari platform dan kualitas visual: gerak kompleks dan detail membutuhkan laju bit lebih tinggi. Uji beberapa pengaturan pada materi representatif; periksa artefak pada gradasi (banding), teks tipis, dan kedip. Platform akan mengompres ulang; unggah kualitas tinggi sewajarnya sesuai pedoman.

### Caption dan subtitle
| Aspek | Praktik |
|---|---|
| Jenis | Terbuka (tercetak di video) atau tertutup (berkas terpisah seperti SRT atau VTT) |
| Kapan | Wajib untuk aksesibilitas dan untuk penayangan tanpa suara |
| Akurasi | Sinkron, ejaan benar, nama dan istilah diverifikasi; angka keuangan diperiksa dua kali |
| Format baca | Maksimal dua baris, panjang baris wajar, kecepatan baca nyaman, pemisahan baris pada frasa alami |
| Visual | Kontras dan latar cukup, di area aman, tidak menutupi informasi penting |
| Bahasa lain | Terjemahan oleh penerjemah kompeten; layout tahan teks lebih panjang |
| Deskripsi audio | Untuk konten yang informasinya hanya visual, pertimbangkan deskripsi audio atau transkrip |

### Keselamatan penonton
1. **Hindari kilatan lebih dari tiga kali dalam satu detik**, terutama area terang besar; ini acuan umum aksesibilitas ([[Aksesibilitas - WCAG 2.2 untuk desain dan kode]]).
2. Hindari pola garis atau spiral kontras tinggi yang bergerak berulang pada area luas.
3. Kurangi guncangan kamera dan gerak latar yang kuat; sediakan versi tenang bila perlu.
4. Uji dengan alat pemeriksa kedip bila tersedia.

### Pemeriksaan sebelum serah (QC teknis)
| Kategori | Periksa |
|---|---|
| Visual | Resolusi, rasio, frame rate benar; tanpa frame hitam atau kedip; tidak ada artefak kompresi mencolok; teks tidak terpotong |
| Warna | Konsisten, tanpa pergeseran antar-pemutar |
| Audio | Loudness dan puncak sesuai, kanal benar, sinkron ([[Video dan animasi - narasi musik efek suara dan mix]]) |
| Caption | Ada, sinkron, akurat |
| Metadata | Judul, deskripsi, kata kunci, hak cipta; nama berkas baku |
| Berkas | Dapat diputar di beberapa pemutar dan perangkat; ukuran wajar |
| Kepatuhan | Klaim dan penafian ada; lisensi aset beres ([[Video dan animasi - lisensi aset hak cipta konten AI dan etika]]) |

### Paket serah
Ekspor final per rasio dan platform, versi tanpa teks (textless) bila perlu, caption, gambar sampul, aset turunan (klip pendek, GIF atau loop), catatan teknis, dan arsip sesuai [[Video dan animasi - pipeline produksi peran QC dan revisi]]. Strategi distribusi dan ukuran kinerja: [[Digital marketing - konten media sosial komunitas dan reputasi]].

### Anti-pattern
Mengubah frame rate di tengah proyek; satu rasio untuk semua tanpa memikirkan potongan; teks di luar area aman; mengabaikan caption; laju bit asal; tidak menguji di perangkat tujuan; GIF berat untuk animasi panjang; kedip cepat; ekspor tanpa QC.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| Indonesia: televisi digital terestrial memakai DVB-T2 (pengganti DVB-T) | cocok | https://pasal.id/peraturan/permen/permenkominfo-no-5permkominfo22012-tahun-2012 (rujukan Permen Kominfo 5/2012; salinan resmi JDIH Komdigi belum terbuka) |
| Frame rate 25 fps dan sistem PAL untuk siaran di Indonesia | tak terverifikasi (tidak ada dokumen resmi penyiar atau regulator yang ditemukan; kalimat sudah diubah menjadi acuan umum dan periksa penyiar) | - |
| 24 fps sinematik; 29,97 fps NTSC | tak terverifikasi | - |
| Area aman: aksi sekitar 93 persen, grafik sekitar 90 persen (margin 3,5 dan 5 persen) | dikoreksi (semula satu angka 90 persen untuk keduanya) | https://tech.ebu.ch/docs/r/r095.pdf |
| H.264 dalam MP4 sebagai penyerahan web dan sosial | cocok (YouTube merekomendasikan MP4, H.264, audio AAC-LC; frame rate 24, 25, 30, 48, 50, 60 lazim) | https://support.google.com/youtube/answer/1722171 |
| ProRes 4444 mendukung alpha | cocok (alpha hingga 16 bit; hanya 4444 dan 4444 XQ) | https://support.apple.com/en-us/102207 |
| EXR untuk keluaran berpresisi tinggi untuk compositing | cocok (data gambar scene-linear HDR, multi-bagian dan multi-kanal) | https://openexr.com/en/latest/ |
| Format web dengan alpha (WebM) | cocok untuk Chrome (VP8 dan VP9 sejak Chrome 31); dukungan Safari dan Firefox tak terverifikasi, catatan sudah meminta periksa pemutar | https://developer.chrome.com/blog/alpha-transparency-in-chrome-video/ |
| Caption maksimal dua baris | cocok (Netflix: maksimal dua baris, 42 karakter per baris, 20 karakter per detik untuk program dewasa) | https://partnerhelp.netflixstudios.com/hc/en-us/articles/217350977-English-Timed-Text-Style-Guide |
| Kilatan tidak lebih dari tiga kali dalam satu detik | cocok (WCAG 2.3.1) | https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html |
| Loudness -23 LUFS dan true peak -1 dBTP (rujukan di bagian audio) | cocok | https://tech.ebu.ch/docs/r/r128.pdf |

## Verifikasi (2026-11-05): belum
Rujukan EBU R 95 untuk area aman belum ditemukan sumbernya. Codec, ProRes, DNxHR, dan Rec.709 belum dicek ke dokumen resminya. Loudness -23 LUFS sudah cocok.
Status `verified` tetap belum sampai alasan ini tertutup.

## Verifikasi (2026-11-06): pembaruan
Pembaruan (2026-11-06): EBU R 95 cocok (action-safe dan graphics-safe, margin 3,5% dan 5% setara 93% dan 90%). ITU-R BT.709, ITU-T H.264, dan H.265 cocok sebagai standar. Klaim ProRes, DNxHR, dan AAC belum dicek.

## Verifikasi (2026-11-06): pembaruan lanjutan
Pembaruan lanjutan (2026-11-06): Spotify menargetkan loudness -14 LUFS dengan true peak -1 dB (dari cuplikan pencarian; halaman tidak bisa dibuka langsung). Apple ProRes: data rate dan 4444 XQ cocok, tetapi bit depth keluarga 422 tidak tercantum di halaman. Avid DNxHR: bit depth per profil belum pasti karena dokumen Avid menyebut 'Avid DNx' dengan angka yang tidak konsisten dengan angka lama. AAC: ISO/IEC 14496-3 (edisi 2019) cocok. Tetap belum.

## Verifikasi (2026-11-06): pembaruan lanjutan
Pembaruan (2026-11-06): didukung. PAL memakai 25 frame per detik (50 field) pada sistem 625 baris (https://en.wikipedia.org/wiki/Phase_Alternating_Line). NTSC sekitar 29,97 fps (https://en.wikipedia.org/wiki/NTSC). 24 fps menjadi standar film suara 35 mm (https://en.wikipedia.org/wiki/Frame_rate). Ketiganya dari ensiklopedia, bukan dokumen ITU asli; BT.470 hanya terbaca dari ringkasan.
Pembaruan (2026-11-06): belum terkonfirmasi. (a) Penghentian siaran analog di Indonesia: pemberitaan (The Jakarta Post, https://www.thejakartapost.com/opinion/2022/11/16/analysis-seven-years-late-tv-analog-switches-off-on-nov-2-yet-three-tv-groups-disagree.html) menyebut penghentian dimulai 2 November 2022 secara bertahap, sedangkan Wikipedia menyebut transisi selesai 12 Agustus 2023. Dokumen resmi Komdigi tidak ditemukan, sehingga kalimat "siaran analog sudah dimatikan" belum bisa dipastikan. DVB-T2 didukung sumber sekunder (pasal.id, rujukan Permen Kominfo 5/2012) dan pemberitaan, belum dari JDIH. (b) Klaim AV1 lebih efisien daripada H.265: uji pihak ketiga menyebut sekitar 10 sampai 30 persen, tetapi angka resmi AOMedia tidak ditemukan. (c) Peran DNxHR sebagai codec antara: dokumen Avid resmi belum terbuka. Catatan ini tidak menyebut bit depth DNxHR. (d) Bit depth ProRes: PDF Apple tidak terbaca dari alat ini, dan catatan ini tidak menyatakan angka tersebut.
Karena itu status tetap belum.

## Verifikasi (2026-11-06): pembaruan lanjutan (3)
Pembaruan (2026-11-06): belum semua klaim didukung, sehingga frontmatter tidak diubah. Klaim yang belum tertutup: status penghentian siaran analog, frame rate siaran Indonesia, dan codec.

Pembaruan (2026-11-06): ASO. Beranda Komdigi (https://www.komdigi.go.id/) tidak memuat informasi ASO dan menjawab 403 saat diakses lewat alat. Pencarian situs Komdigi menemukan halaman DJPPI (https://djppi.komdigi.go.id/news/capaian-digitalisasi-tv-melalui-analog-switch-off-aso) yang menyebut batas akhir 2 November 2022 dan capaian 112 wilayah layanan per September 2024, tetapi halaman itu menjawab 503 saat dibuka, sehingga hanya cuplikan. Judul siaran pers Komdigi No. 457/HM.KOMINFO/10/2022 juga ditemukan, belum dibuka. Ringkasan berita (Kontan, Bisnis) menyebut penyelesaian sekitar Agustus 2023, sehingga tanggal penyelesaian saling bertentangan. Kalimat "siaran analog sudah dimatikan" tetap belum dikonfirmasi oleh sumber resmi yang bisa dibuka.

Pembaruan (2026-11-06): RRI dan TVRI tidak dibuka soal ASO. Peran Komdigi dan status siaran TVRI pasca-ASO belum terverifikasi.

Pembaruan (2026-11-06): frame rate PAL 25 fps dan NTSC 29,97 fps tetap berstatus ensiklopedia dan belum dari dokumen penyiar atau BT.470 yang bisa dibaca. Codec ProRes, DNxHR, dan AV1 juga belum dibuka dari dokumen Apple dan Avid. Tetap belum.

## Status (2026-11-06)
Dilewati atas permintaan pemilik. Tetap `verified: belum` dan tidak dihapus: catatan ini masih dirujuk 7 catatan lain, jadi belum ada dasar penghapusan (aturan H24 mensyaratkan tidak ada keterkaitan sama sekali). Penghapusan hanya dilakukan setelah pemilik mengonfirmasi secara eksplisit.
