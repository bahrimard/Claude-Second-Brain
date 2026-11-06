---
node_id: met-anim-prinsip-gerak
node_para: resource
title: Animasi - prinsip gerak, timing, dan easing
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-05
summary: Dua belas prinsip animasi dan penerapannya: timing dan spacing, easing, antisipasi, follow-through dan overlap, arcs, staging, tahapan kerja (blocking ke polish), dan kesalahan umum gerak.
part_of: [Video dan animasi]
relates: [Animasi - motion graphics tipografi bergerak dan compositing, Animasi - karakter 2D dan 3D rigging dan render, Animasi untuk produk digital - UI motion Lottie dan Rive, Video dan animasi - spesifikasi teknis warna ekspor dan delivery, UI - desain visual design token dan design system, Aksesibilitas - WCAG 2.2 untuk desain dan kode]
---
## Inti
- **Gerak meyakinkan berasal dari fisika yang dilebih-lebihkan secukupnya**: benda punya massa, berat, dan momentum; gerak punya alasan dan arah.
- **Timing dan spacing adalah jiwa animasi.** Timing = berapa lama; spacing = jarak antarposisi per bingkai.
- **Hindari gerak linier** kecuali sengaja (mesin, waktu konstan); hampir semua gerak alami melambat saat mulai dan berhenti (ease in dan ease out).
- **Antisipasi, aksi, reaksi**: sinyal sebelum gerak besar, gerak utama, lalu follow-through. Penonton butuh dibacakan perubahan.
- **Satu fokus per momen** (staging): jangan banyak hal bergerak dengan bobot sama.
- **Kerjakan kasar ke halus**: blocking pose dan timing dulu, polish belakangan.
- **Gerak berlebihan atau terlalu cepat mengganggu** dan dapat memicu penonton tertentu ([[Video dan animasi - spesifikasi teknis warna ekspor dan delivery]] soal kedip dan keselamatan).

## Detail
### Dua belas prinsip dan pemakaiannya
| Prinsip | Arti praktis | Contoh pemakaian |
|---|---|---|
| Squash dan stretch | Bentuk menyesuaikan kecepatan dan benturan, volume terjaga | Bola memantul memipih saat menyentuh; teks pegas |
| Anticipation | Gerak kecil berlawanan sebelum gerak utama | Menarik tangan ke belakang sebelum melempar; objek mundur sedikit sebelum meluncur |
| Staging | Menyajikan ide agar jelas: komposisi, siluet, urutan perhatian | Satu elemen bergerak ke fokus, yang lain tenang |
| Straight ahead dan pose to pose | Dua cara kerja: berurutan spontan atau menetapkan pose kunci dulu | Pose to pose untuk kendali; straight ahead untuk efek organik |
| Follow through dan overlapping action | Bagian ikut bergerak dan berhenti belakangan | Rambut, ekor, antena, teks berlapis berhenti bergantian |
| Slow in dan slow out | Lebih banyak bingkai di ujung gerak | Kurva easing |
| Arcs | Gerak alami berbentuk lengkung | Lengan mengayun, kamera mengorbit |
| Secondary action | Gerak pendukung memperkaya aksi utama | Ekspresi saat berjalan |
| Timing | Jumlah bingkai menyatakan berat dan emosi | Cepat = ringan atau gugup; lambat = berat atau ragu |
| Exaggeration | Memperkuat esensi gerak, bukan menggandakan semuanya | Reaksi komedi, penekanan pesan |
| Solid drawing | Bentuk, volume, dan perspektif meyakinkan | Konstruksi karakter, bayangan |
| Appeal | Daya tarik dan keterbacaan | Siluet kuat, desain jelas |

### Easing dan kurva
| Jenis | Rasa | Dipakai untuk |
|---|---|---|
| Linier | Mekanis | Putaran konstan, bar pemuatan, gerakan latar |
| Ease out (cepat lalu melambat) | Masuk ke layar, mendarat | Elemen muncul dan berhenti |
| Ease in (lambat lalu cepat) | Pergi, meninggalkan | Elemen keluar |
| Ease in-out | Pindah posisi | Gerakan antar-titik |
| Overshoot dan bounce | Energik, hidup | Penekanan; jangan berlebihan |
| Kurva khusus | Kepribadian | Atur lewat editor grafik |

Gunakan editor grafik (kurva kecepatan) untuk menghaluskan gerak, bukan hanya posisi keyframe. Atur **kecepatan, bukan hanya nilai**, agar gerak terasa seirama.

### Timing dan frame rate
| Hal | Praktik |
|---|---|
| Animasi pada "ones" lawan "twos" | Satu gambar per bingkai (halus, mahal) atau satu gambar per dua bingkai (lazim di animasi tradisional dan gaya tertentu) |
| Aksi cepat | Perlu lebih sedikit bingkai tapi lebih jelas; gunakan motion blur atau smear secara hemat |
| Pemirsa dan durasi | Elemen penting butuh waktu terbaca; teks butuh waktu cukup (ketepatan baca, bukan kecepatan penulis) |
| Ritme | Variasi tempo; hindari semua gerak berdurasi sama |
| Sinkron dengan audio | Tekanan visual pada ketukan atau kata kunci ([[Video dan animasi - narasi musik efek suara dan mix]]) |

### Tahapan kerja gerak
| Tahap | Isi | Catatan |
|---|---|---|
| Referensi | Rekam gerak sendiri, video acuan | Referensi untuk dipahami, bukan disalin mentah |
| Blocking | Pose kunci dan timing kasar, tanpa interpolasi halus | Setujui alur dan emosi di sini |
| Splining atau pengaturan kurva | Interpolasi dan arc dibersihkan | Periksa arc dan overlap |
| Polish | Detail, overlap, motion blur, gerak sekunder | Jangan polish sebelum blocking disetujui |
| Uji putar | Putar pada kecepatan nyata di perangkat tujuan | Menemukan loncatan dan jitter |

### Gerak untuk pesan dan komunikasi
1. **Gerak mengarahkan perhatian**: arah dan kecepatan memandu mata ke informasi penting.
2. **Gerak menjelaskan hubungan**: asal, tujuan, urutan, sebab-akibat.
3. **Konsistensi**: jenis gerak, easing, dan durasi seragam dalam satu karya agar terasa satu sistem ([[UI - desain visual design token dan design system]], bagian gerak).
4. **Kurang adalah lebih**: kurangi elemen yang bergerak bersamaan; beri ruang diam.
5. **Karakter merek**: kecepatan dan easing mencerminkan sifat merek (tenang, energik, tepercaya).

### Kesalahan umum
| Kesalahan | Akibat | Perbaikan |
|---|---|---|
| Semua gerak linier | Kaku, murahan | Terapkan easing |
| Semua easing sama | Monoton | Variasi sesuai peran |
| Terlalu cepat atau terlalu lambat | Tak terbaca atau membosankan | Uji dengan penonton nyata |
| Tak ada antisipasi atau follow-through | Gerak tiba-tiba | Tambah pra dan pasca gerak |
| Semua elemen masuk serentak | Perhatian terpecah | Pertunjukkan bertingkat (stagger) |
| Jitter dan popping | Terlihat tak profesional | Periksa kurva dan interpolasi |
| Gerak tanpa tujuan | Beban kognitif | Hapus bila tak melayani pesan |
| Gerak berlebihan pada produk | Mengganggu, memicu ketidaknyamanan | Kurangi gerak; hormati preferensi ([[Animasi untuk produk digital - UI motion Lottie dan Rive]]) |

### Ukuran kualitas gerak
Mudah dibaca dalam sekali tonton, terasa berbobot dan wajar, mengarahkan fokus, konsisten, dan lolos QC (tanpa jitter, kedip berbahaya, dan artefak) ([[Video dan animasi - pipeline produksi peran QC dan revisi]]).

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| Dua belas prinsip animasi dari Thomas dan Johnston (The Illusion of Life, 1981), daftar dua belas nama | tak terverifikasi (sumber primer berupa buku cetak; hanya sumber sekunder yang terjangkau, daftar selaras dengannya) | Frank Thomas dan Ollie Johnston, Disney Animation: The Illusion of Life (1981) |
| prefers-reduced-motion untuk mengurangi gerak | cocok (media feature dengan nilai no-preference dan reduce) | https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion |

## Verifikasi (2026-11-05)
Klaim yang dikutip dicek ke sumber resmi atau sumber sekunder yang konsisten. Isi praktik umum dalam catatan ditulis dari praktik umum, bukan dikutip dari standar.
- WCAG 2.2 (W3C Recommendation 5 Oktober 2023): https://www.w3.org/TR/2023/REC-WCAG22-20231005/
- prefers-reduced-motion (MDN, dibaca lewat cermin W3cubDocs - sumber sekunder): https://docs.w3cub.com/css/@media/prefers-reduced-motion

## Verifikasi (2026-11-06): pembaruan lanjutan
Pembaruan (2026-11-06): daftar dua belas prinsip cocok dengan Wikipedia (sumber sekunder yang mengutip Thomas dan Johnston, The Illusion of Life, 1981). Buku asli belum dibuka. Status verified dari pemeriksaan sebelumnya tidak berubah.
