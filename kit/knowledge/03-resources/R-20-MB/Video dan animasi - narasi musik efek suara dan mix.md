---
node_id: met-anim-audio-suara
node_para: resource
title: Video dan animasi - narasi, musik, efek suara, dan mix
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: belum
summary: Audio untuk video dan animasi: rekaman narasi, musik dan lisensinya, efek suara, sinkronisasi, mix, loudness (LUFS) dan true peak per platform, serta pemeriksaan audio. Target platform perlu dicek terbaru.
part_of: [Video dan animasi]
relates: [Video dan animasi - cerita naskah storyboard dan animatic, Video dan animasi - pipeline produksi peran QC dan revisi, Video dan animasi - spesifikasi teknis warna ekspor dan delivery, Video dan animasi - lisensi aset hak cipta konten AI dan etika, Animasi - prinsip gerak timing dan easing, Aksesibilitas - WCAG 2.2 untuk desain dan kode]
---
## Inti
- **Audio memegang sebagian besar kesan kualitas.** Penonton memaafkan visual sederhana, bukan suara buruk.
- **Rencanakan audio bersama visual** sejak animatic: narasi memimpin, musik mendukung, efek suara menegaskan aksi.
- **Narasi harus jernih**: rekaman bersih, jarak mikrofon konsisten, ruang tenang, tanpa pantulan dan desis.
- **Ruang frekuensi dan dinamika**: narasi adalah prioritas; musik "menyingkir" saat bicara (ducking) dan naik di jeda.
- **Loudness diukur, bukan ditebak.** Pakai meter LUFS dan true peak; sesuaikan dengan platform tujuan.
- **Musik, efek, dan suara bicara berlisensi jelas** ([[Video dan animasi - lisensi aset hak cipta konten AI dan etika]]).
- **Tanpa suara tetap berfungsi**: banyak video ditonton tanpa audio; teks dan caption disiapkan ([[Video dan animasi - spesifikasi teknis warna ekspor dan delivery]]).

## Detail
### Narasi (voice over)
| Aspek | Praktik |
|---|---|
| Naskah | Final dan dikunci sebelum rekaman; tanda jeda, tekanan, dan pelafalan nama dan istilah ([[Video dan animasi - cerita naskah storyboard dan animatic]]) |
| Pengisi suara | Cocok dengan audiens dan merek; kontrak hak pakai dan durasi penggunaan |
| Rekaman | Ruang diredam, pop filter, level tidak klip, beberapa pengambilan, rekam nada ruangan (room tone) |
| Penyuntingan | Hapus napas dan bunyi mulut berlebihan secukupnya, jaga ritme alami, tanpa terlalu "bersih" |
| Suara sintetis | Gunakan hanya dengan izin dan lisensi jelas; ungkapkan bila perlu; jangan meniru suara orang tanpa izin ([[Video dan animasi - lisensi aset hak cipta konten AI dan etika]]) |
| Bahasa | Pelafalan angka, singkatan, dan mata uang diverifikasi |

### Musik
| Hal | Praktik |
|---|---|
| Peran | Menentukan suasana dan tempo; tidak bersaing dengan narasi |
| Pemilihan | Sesuai merek dan emosi; kecocokan tempo dengan ritme potongan |
| Lisensi | Bukti lisensi disimpan; cek hak untuk platform, wilayah, durasi, iklan berbayar, dan modifikasi |
| Struktur | Intro, bangun, klimaks, akhir diatur terhadap alur; potong pada frase musik |
| Versi | Siapkan versi tanpa musik atau musik rendah untuk fleksibilitas |

### Efek suara dan desain suara
1. **Setiap gerak penting punya bunyi yang bermakna** (whoosh, klik, benturan); selaraskan dengan prinsip gerak ([[Animasi - prinsip gerak timing dan easing]]).
2. **Lapisan**: dasar, tekstur, aksen; variasi agar tidak berulang.
3. **Ruang (reverb) dan posisi stereo** menciptakan kedalaman; konsisten dengan visual.
4. **Hening bermakna**; jangan mengisi setiap detik dengan bunyi.
5. **Ambience** membuat adegan terasa nyata.

### Sinkronisasi
Pecah audio menjadi penanda (marker) pada garis waktu: kata kunci, ketukan, potongan. Visual menekan pada penanda tersebut; toleransi sinkron perlu diuji pada perangkat tujuan. Untuk lip sync, gunakan audio final sebagai acuan ([[Animasi - karakter 2D dan 3D rigging dan render]]).

### Mix dan master
| Langkah | Isi |
|---|---|
| Keseimbangan | Narasi jelas di atas musik dan efek; ducking pada bicara |
| EQ dan kompresi | Bersihkan frekuensi rendah yang tak perlu, kendalikan dinamika narasi |
| Pembatasan puncak | Hindari klip; sisakan ruang true peak |
| Pengecekan | Dengar di earphone, speaker laptop, ponsel, dan speaker kecil |
| Versi | Mix stereo; versi untuk platform; stem terpisah (narasi, musik, efek) untuk revisi |
| Loudness | Ukur terintegrasi (LUFS) dan true peak per platform |

### Target loudness (acuan umum; cek spesifikasi platform terbaru)
| Tujuan | Acuan umum |
|---|---|
| Penyiaran televisi (praktik EBU R128) | Sekitar -23 LUFS terintegrasi (toleransi 0,5 LU), true peak maksimal -1 dBTP |
| Platform streaming dan sosial | Banyak platform menormalkan ke kisaran sekitar -14 LUFS (angka -14 LUFS didokumentasikan resmi oleh Spotify; untuk platform lain cek dokumentasinya); materi lebih keras diturunkan otomatis, tidak ada keuntungan |
| Konten penjelasan atau percakapan | Pilih nilai konsisten dan nyaman; tentukan dari platform |

Angka ini acuan yang sering dipakai dan **dapat berubah**; verifikasi pada dokumentasi platform yang dipakai.

### Aksesibilitas audio
Caption akurat dan sinkron untuk dialog dan bunyi penting; transkrip untuk konten panjang; hindari informasi hanya lewat audio; kontras bunyi bicara dan latar cukup ([[Aksesibilitas - WCAG 2.2 untuk desain dan kode]]).

### Pemeriksaan QC audio
Tidak ada klip, letupan, atau desis; level konsisten antar-adegan; sinkron dengan visual; transisi musik halus; tidak ada audio yang terpotong; loudness sesuai; berkas ekspor berisi trek yang benar (stereo, tanpa trek berlebih).

### Anti-pattern
Mikrofon laptop untuk narasi final; musik berlisensi tidak jelas; musik menutupi narasi; level naik-turun antar-adegan; tidak mengukur loudness; efek suara tak sinkron; hanya diperiksa di satu perangkat; video yang tidak dapat dipahami tanpa suara.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| EBU R128: target -23,0 LUFS, true peak maksimal -1 dBTP | cocok; toleransi 0,5 LU (kecuali program siaran langsung) ditambahkan | https://tech.ebu.ch/docs/r/r128.pdf |
| Spotify menormalkan ke -14 LUFS | cocok; Spotify menganjurkan true peak -1 dBTP atau lebih rendah (-2 dB bila materi lebih keras dari -14 LUFS) | https://support.spotify.com/us/artists/article/loudness-normalization/ |
| YouTube menormalkan ke sekitar -14 LUFS | tak terverifikasi (halaman bantuan resmi yang ditemukan hanya membahas fitur Stable volume, tanpa angka target; kalimat diubah agar hanya Spotify yang disebut terdokumentasi) | https://support.google.com/youtube/answer/14106294 |

## Verifikasi (2026-11-05): belum
EBU R128 target -23 LUFS dan true peak -1 dBTP sudah cocok. Toleransi '0,5 LU' belum cocok dengan sumber yang dibaca (edisi 2010 menyebut ±1 LU), perlu koreksi. Klaim Spotify -14 LUFS belum dicek ulang.
Status `verified` tetap belum sampai alasan ini tertutup.

## Verifikasi (2026-11-06): pembaruan
Pembaruan (2026-11-06): target EBU R 128 -23 LUFS dan toleransi ±0,5 LU cocok dengan halaman EBU (sejak v3.0, 2014). Toleransi ±1 LU dari sumber sekunder belum pasti. Klaim Spotify -14 LUFS belum dicek ulang.

## Verifikasi (2026-11-06): pembaruan lanjutan
Pembaruan (2026-11-06): WCAG 1.4.7 (Low or No Background Audio, level AAA, hanya audio saja) dan 1.2.2 (caption mencakup efek suara dan musik) cocok dengan dokumentasi W3C. Loudness terintegrasi gated ITU-R BS.1770 cocok lewat sumber sekunder; dokumen ITU belum dibuka. Spotify -14 LUFS cocok lewat cuplikan pencarian domain resmi Spotify; anjuran -2 dB true peak bila materi lebih keras belum pasti, karena halaman regional lain menulis -1 dBTP. YouTube tidak punya angka target resmi, dan -16 LUFS Apple tidak ditemukan di halaman resmi, sehingga generalisasi "banyak platform sekitar -14 LUFS" tidak dipakai. Pengecualian live ±1 LU belum tercatat. Tetap belum.

Pembaruan (2026-11-06): empat butir masih belum cocok, sehingga status tetap belum. (1) Target -23 LUFS dan -1 dBTP untuk R 128 belum bisa diperiksa ulang di pemeriksaan ini: PDF EBU tidak terbaca di alat ini, dan ringkasan sekunder menyebut toleransi ±1 LU, bertentangan dengan ±0,5 LU pada pembaruan sebelumnya; perlu dicek ke teks R 128 terbaru (https://tech.ebu.ch/docs/r/r128.pdf). (2) BS.1770: halaman ITU (https://www.itu.int/rec/R-REC-BS.1770) hanya memuat judul dan status (BS.1770-5, 11/2023). PDF-nya tidak terbaca, dan nilai gerbang (-70 LKFS mutlak dan gerbang relatif 10 LU) berasal dari ringkasan sekunder, bukan dokumen primer. (3) Spotify -14 LUFS dan -1 dBTP didukung cuplikan hasil pencarian halaman dukungan Spotify (misalnya https://support.spotify.com/au/artists/article/loudness-normalization/), tetapi halaman itu tidak dapat dibuka dari lingkungan ini. Anjuran -2 dB untuk materi lebih keras hanya tampak di sebagian halaman regional, jadi tetap belum. Normalisasi Spotify yang menaikkan dan menurunkan gain didukung. (4) Kalimat "Banyak platform menormalkan ke kisaran sekitar -14 LUFS" di baris target loudness tidak didukung: YouTube tidak punya angka resmi dan -16 LUFS Apple tidak ditemukan. Kalimat itu perlu direvisi pemilik karena pembaruan sebelumnya menyatakannya tidak dipakai.

## Verifikasi (2026-11-06): pembaruan lanjutan (3)
Pembaruan (2026-11-06): belum semua klaim yang bisa diperiksa didukung, sehingga frontmatter tidak diubah. Kriteria: klaim angka dan lisensi harus dicek ke dokumen primer atau halaman resmi yang bisa dibuka.

Pembaruan (2026-11-06): ITU-R BS.1770 terbuka di https://www.itu.int/rec/R-REC-BS.1770 dan mengonfirmasi BS.1770-5 (11/2023) berstatus berlaku. PDF-nya (https://www.itu.int/dms_pubrec/itu-r/rec/bs/R-REC-BS.1770-5-202311-I!!PDF-E.pdf, juga versi -4) tidak terbaca dari alat ini. Nilai gerbang -70 LKFS dan -10 LU hanya muncul di cuplikan hasil pencarian, belum dari dokumen primer.

Pembaruan (2026-11-06): toleransi EBU R 128 belum pasti untuk versi terbaru. Halaman publikasi (https://tech.ebu.ch/publications/r128) mencatat bahwa v3.0 (2014) membatasi toleransi ke ±0,5 LU, tetapi tidak memuat angka v4.0 atau v5.0. Cuplikan pencarian dari Tech 3343 (https://tech.ebu.ch/docs/tech/tech3343.pdf, PDF tidak terbaca) menyebut ±0,2 LU untuk program umum dan ±1,0 LU untuk siaran langsung, yang bertentangan dengan ±0,5 LU. Target -23 LUFS dan -1 dBTP belum dikutip dari teks R 128 (https://tech.ebu.ch/docs/r/r128.pdf tidak terbaca).

Pembaruan (2026-11-06): klaim Spotify -14 LUFS didukung cuplikan hasil pencarian, tetapi domain support.spotify.com tidak dapat diakses dari lingkungan ini (gagal DNS dua kali). Anjuran true peak -1 dBTP dan -2 dB untuk materi lebih keras juga hanya dari cuplikan, sehingga tetap belum terkonfirmasi.

Pembaruan (2026-11-06): angka loudness platform lain (termasuk YouTube) belum punya sumber resmi yang dibuka. Generalisasi "banyak platform sekitar -14 LUFS" tetap tidak didukung. Tetap belum.

## Status (2026-11-06)
Dilewati atas permintaan pemilik. Tetap `verified: belum` dan tidak dihapus: catatan ini masih dirujuk 7 catatan lain, jadi belum ada dasar penghapusan (aturan H24 mensyaratkan tidak ada keterkaitan sama sekali). Penghapusan hanya dilakukan setelah pemilik mengonfirmasi secara eksplisit.
