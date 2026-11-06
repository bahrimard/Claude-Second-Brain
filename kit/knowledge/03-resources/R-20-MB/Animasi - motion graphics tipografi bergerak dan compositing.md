---
node_id: met-anim-motion-graphics
node_para: resource
title: Animasi - motion graphics, tipografi bergerak, dan compositing
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-05
summary: Praktik motion graphics: struktur proyek berlapis, keyframe dan kurva, shape dan tipografi bergerak, transisi, infografik data, compositing dan warna, templat dapat dipakai ulang, dan optimasi render.
part_of: [Video dan animasi]
relates: [Animasi - prinsip gerak timing dan easing, Video dan animasi - spesifikasi teknis warna ekspor dan delivery, Animasi untuk produk digital - UI motion Lottie dan Rive, Video dan animasi - pipeline produksi peran QC dan revisi, UI - desain visual design token dan design system, Aksesibilitas - WCAG 2.2 untuk desain dan kode]
---
## Inti
- **Motion graphics menjelaskan lewat bentuk, teks, dan gerak.** Prioritasnya keterbacaan dan pemahaman, bukan efek.
- **Susun proyek seperti kode**: lapisan dan komposisi bernama jelas, komposisi bersarang (pre-comp) untuk elemen berulang, kontrol terpusat, dan tidak ada nilai "ajaib" tersebar.
- **Bekerja nondestruktif dan parametrik**: gunakan lapisan penyesuaian, ekspresi atau kontrol, dan vektor agar perubahan murah dan dapat diskalakan.
- **Tipografi bergerak harus terbaca**: ukuran, kontras, durasi tampil cukup, dan ritme yang mendukung.
- **Satu sistem gerak per proyek**: easing, durasi, dan jenis transisi konsisten ([[Animasi - prinsip gerak timing dan easing]]).
- **Render dan kinerja dipertimbangkan sejak awal**: efek berat dan resolusi tinggi memperlambat kerja dan render.
- **Templat dan pustaka** mengubah satu karya menjadi sistem yang dapat dipakai ulang oleh tim.

## Detail
### Struktur proyek
| Hal | Praktik |
|---|---|
| Resolusi dan fps proyek | Tetapkan dari tujuan tayang sebelum mulai ([[Video dan animasi - spesifikasi teknis warna ekspor dan delivery]]) |
| Komposisi | Satu komposisi utama per adegan, pre-comp untuk elemen berulang; hindari komposisi bersarang terlalu dalam |
| Penamaan | Lapisan dan komposisi bernama bermakna; kelompokkan dengan label warna |
| Aset | Vektor bila mungkin; bitmap pada resolusi cukup untuk skala maksimum; bahan tertata di folder proyek |
| Panduan | Garis pemandu, area aman, dan grid terpasang |
| Warna | Pengelolaan warna diaktifkan dan konsisten ([[Video dan animasi - spesifikasi teknis warna ekspor dan delivery]]) |
| Organisasi | Bersihkan lapisan tak terpakai; kumpulkan aset sebelum pindah mesin |

### Keyframe, kurva, dan ekspresi
1. **Atur easing lewat kurva kecepatan**, bukan hanya posisi.
2. **Gunakan sedikit keyframe bermakna**; banyak keyframe sulit diubah.
3. **Pakai ekspresi atau kontrol** untuk gerak berulang (osilasi, pantulan, penundaan antar-lapisan), tetapi dokumentasikan agar rekan dapat memahami.
4. **Offset dan stagger** untuk elemen berurutan agar terasa organik.
5. **Parenting dan null object** untuk gerak turunan; pusat anchor ditetapkan benar sebelum memutar atau menskalakan.
6. **Motion blur** dengan hemat dan konsisten; pada gerak cepat membantu kelancaran.

### Tipografi bergerak
| Aspek | Praktik |
|---|---|
| Keterbacaan | Ukuran cukup di layar kecil, kontras memadai, tidak menutupi subjek penting |
| Waktu baca | Cukup lama untuk dibaca dua kali (aturan jempol: kecepatan baca penonton rata-rata, ditambah jeda) |
| Hierarki | Judul, penekanan, dan keterangan dibedakan ukuran dan bobot |
| Gerak | Masuk dengan ease out, keluar dengan ease in; hindari efek per huruf berlebihan |
| Kinetic type | Gerak mengikuti kata yang diucapkan, sinkron dengan audio ([[Video dan animasi - narasi musik efek suara dan mix]]) |
| Font | Lisensi berlaku untuk penggunaan video; fonta disertakan di arsip ([[Video dan animasi - lisensi aset hak cipta konten AI dan etika]]) |
| Aksesibilitas | Teks esensial ada juga di caption ([[Aksesibilitas - WCAG 2.2 untuk desain dan kode]]) |

### Transisi dan bentuk
- **Transisi mengikuti logika**: elemen keluar dan masuk dengan hubungan spasial atau konsep (match cut, morph, wipe bermakna).
- **Bentuk (shape) vektor** dengan jalur, trim path, dan repeater menghasilkan animasi ringan dan tajam.
- **Gerak masking dan reveal** untuk pengungkapan informasi bertahap.
- **Hindari transisi bawaan yang tak bermakna** sebagai pengganti keputusan kreatif.

### Infografik dan data bergerak
1. **Satu pertanyaan, satu temuan per adegan**; angka kunci diberi penekanan.
2. **Grafik jujur**: skala dan sumbu benar, awal dari nol untuk batang, tidak menyesatkan ([[UI - desain visual design token dan design system]]).
3. **Animasikan perubahan yang bermakna** (pertumbuhan, perbandingan), bukan sekadar masuknya grafik.
4. **Sumber data dicantumkan** dan angka diverifikasi, terutama angka keuangan.
5. **Palet berfungsi**: warna dengan makna konsisten, tidak bergantung warna saja.

### Compositing dan warna
| Hal | Praktik |
|---|---|
| Lapisan | Latar, tengah, depan dengan kedalaman; bayangan dan cahaya konsisten |
| Matte dan alpha | Tepi bersih, tanpa halo; mode alpha lurus atau premultiplied dipahami dan konsisten |
| Warna | Kerja dalam ruang warna yang ditetapkan, penilaian warna akhir di pemantau yang dikalibrasi |
| Kontinuitas gaya | Tekstur, grain, dan efek lensa seragam di semua adegan |
| Efek | Digunakan untuk tujuan; efek berat dipertimbangkan terhadap waktu render |

### Templat dan pustaka
Rancang templat dengan kontrol terbatas (teks, warna, durasi), dokumentasikan cara pakai, dan simpan di pustaka bersama dengan pemilik. Templat yang dikunci melindungi merek dan mempercepat produksi seri (judul, bumper, lower third, kartu data).

### Optimasi
| Masalah | Tindakan |
|---|---|
| Pratinjau lambat | Resolusi pratinjau lebih rendah, cache, pre-render komposisi berat, matikan efek sementara |
| Render lambat | Sederhanakan efek, gunakan pre-comp, render per bagian, akselerasi perangkat keras yang didukung |
| Berkas besar | Pangkas lapisan, kompres aset sumber secukupnya, bersihkan cache |
| Ketidakstabilan | Simpan bertahap, versi proyek, hindari plugin tak teruji |

### Anti-pattern
Efek demi efek; teks terlalu cepat atau kecil; easing seragam atau linier; komposisi berantakan tanpa nama; nilai tertanam tanpa kontrol; aset resolusi rendah diperbesar; grafik data menyesatkan; font tak berlisensi; tak ada templat sehingga setiap video dibuat dari nol.

## Verifikasi (2026-11-05)
Klaim yang dikutip dicek ke sumber resmi atau sumber sekunder yang konsisten. Isi praktik umum dalam catatan ditulis dari praktik umum, bukan dikutip dari standar.
- WCAG 2.2 (W3C Recommendation 5 Oktober 2023): https://www.w3.org/TR/2023/REC-WCAG22-20231005/

## Verifikasi (2026-11-06): pembaruan lanjutan
Pembaruan (2026-11-06): fitur Trim Paths, Repeater, dan pre-comp pada Adobe After Effects berfungsi seperti yang diklaim catatan ini (https://helpx.adobe.com/after-effects/using/shape-attributes-paint-operations-path.html). Klaim ease, timing baca, grafik mulai dari nol, lisensi font, alpha premultiplied, dan kontrol terpusat adalah praktik umum, tidak dikutip dari standar.
