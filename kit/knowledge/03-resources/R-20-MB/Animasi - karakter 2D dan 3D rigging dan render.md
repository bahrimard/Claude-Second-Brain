---
node_id: met-anim-karakter-2d-3d
node_para: resource
title: Animasi - karakter 2D dan 3D, rigging, dan render
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-06
summary: Alur animasi karakter: desain, model, rig, animasi (2D frame demi frame, cutout, 3D), lip sync, siklus gerak, pencahayaan, tekstur, render, dan pengelolaan kompleksitas dan kinerja.
part_of: [Video dan animasi]
relates: [Animasi - prinsip gerak timing dan easing, Video dan animasi - pipeline produksi peran QC dan revisi, Video dan animasi - spesifikasi teknis warna ekspor dan delivery, Video dan animasi - narasi musik efek suara dan mix, Video dan animasi - lisensi aset hak cipta konten AI dan etika, Kapasitas dan biaya operasi (capacity planning FinOps)]
---
## Inti
- **Karakter mudah dibaca dan mudah dianimasikan**: siluet kuat, bentuk dasar sederhana, ciri khas jelas, kompleksitas sesuai anggaran animasi.
- **Pilih teknik dari gaya, anggaran, dan volume**: 2D frame demi frame (kendali tertinggi, paling mahal), cutout atau berbasis tulang (efisien untuk seri), 3D (kamera dan cahaya bebas, investasi awal besar).
- **Lembar model dan pedoman gaya** menjaga konsistensi antar-adegan dan antar-animator.
- **Rig yang baik menghemat berminggu-minggu**: kontrol jelas, deformasi bersih, dokumentasi; uji rig sebelum produksi adegan.
- **Gerak mengekspresikan pikiran dan niat**, bukan sekadar bergerak.
- **Lip sync dibangun dari fonem dan tekanan**, bukan membuka-tutup mulut sembarang.
- **Render dan pencahayaan direncanakan terhadap anggaran waktu render** per bingkai.

## Detail
### Desain karakter
| Aspek | Praktik |
|---|---|
| Siluet | Dikenali hanya dari bentuk hitam |
| Bentuk dasar | Lingkaran, kotak, segitiga menyampaikan sifat; variasi proporsi antar-tokoh |
| Warna | Palet terbatas, berkontras dengan latar, konsisten dengan merek ([[UI - desain visual design token dan design system]]) |
| Ekspresi dan pose | Lembar ekspresi dan pose kunci sebagai acuan |
| Kompleksitas | Detail yang harus digambar atau dirig dipertimbangkan terhadap volume adegan |
| Representasi | Keragaman dan sensitivitas budaya diperhatikan; hindari stereotip ([[Video dan animasi - lisensi aset hak cipta konten AI dan etika]]) |
| Lembar model | Tampak depan, samping, belakang, tiga perempat, ukuran relatif, dan palet |

### Pilihan teknik
| Teknik | Cocok untuk | Perhatian |
|---|---|---|
| 2D frame demi frame | Gaya tangan, ekspresi tinggi | Biaya per detik tinggi |
| Cutout atau animasi tulang 2D | Seri, penjelasan, anggaran sedang | Batas pose dan deformasi; perlu rig 2D yang baik |
| Gerak teks dan bentuk (motion graphics) | Penjelasan tanpa karakter | Lihat [[Animasi - motion graphics tipografi bergerak dan compositing]] |
| 3D (modeling, rigging, animasi, render) | Kamera dinamis, produk, dunia kompleks | Investasi awal, render, kebutuhan perangkat keras |
| Hibrida 2D dalam 3D atau sebaliknya | Gaya khusus | Alur dan pustaka lebih rumit |
| Motion capture atau referensi gerak | Gerak realistis | Pembersihan data; hak atas penampil |

### Alur 3D
| Tahap | Isi | Catatan |
|---|---|---|
| Modeling | Topologi bersih, aliran poligon mengikuti deformasi | Poli rendah untuk kinerja, tinggi untuk detail pada render |
| UV dan tekstur | Pembukaan UV rapi, tekstur sesuai resolusi, material fisik | Penamaan dan struktur berkas teratur |
| Rigging | Tulang, kontrol, deformer, skinning, blendshape | Uji rentang gerak ekstrem |
| Animasi | Blocking, spline, polish ([[Animasi - prinsip gerak timing dan easing]]) | Gunakan referensi |
| Pencahayaan | Pencahayaan tiga titik sebagai dasar, mood lewat warna dan kontras | Konsisten antar-shot |
| Kamera | Lensa dan komposisi sesuai storyboard ([[Video dan animasi - cerita naskah storyboard dan animatic]]) | Uji di animatic 3D |
| Efek dan simulasi | Kain, rambut, cairan, partikel | Mahal; hitung anggaran waktu dan simpan cache |
| Render | Mesin render sesuai kebutuhan, lapisan (passes) untuk compositing | Pengujian bingkai tunggal dulu |
| Compositing | Penyatuan lapisan, penilaian warna, efek ([[Animasi - motion graphics tipografi bergerak dan compositing]]) | Format keluaran berlapis presisi tinggi |

### Alur 2D
1. Desain dan lembar model, lalu animatic.
2. Layout dan pose kunci; in-between dengan timing yang disetujui.
3. Untuk cutout: pisahkan bagian tubuh sebagai lapisan, pasang tulang atau pivot, uji rentang gerak.
4. Pewarnaan, latar, dan compositing; penyatuan gaya.

### Siklus dan lip sync
| Hal | Praktik |
|---|---|
| Siklus jalan atau lari | Tentukan pose kontak, turun, lewat, naik; timing menentukan karakter |
| Siklus berulang | Pastikan bingkai awal dan akhir mulus (loop) |
| Lip sync | Pecah audio menjadi fonem; gunakan sejumlah bentuk mulut (visem) yang terbatas; tekankan konsonan keras; mulai dari tekanan, bukan huruf |
| Ekspresi | Mata, alis, dan kepala mendahului kata; hindari wajah datar saat diam |
| Audio sebagai acuan | Animator bekerja dengan rekaman final atau mendekati final ([[Video dan animasi - narasi musik efek suara dan mix]]) |

### Pencahayaan, material, dan gaya
Gunakan cahaya untuk membaca bentuk dan fokus; kontras warna hangat dan dingin untuk kedalaman; gaya (realistis, stilir, datar) dipilih sesuai pesan dan anggaran; pastikan tampilan sama di semua adegan melalui acuan bingkai.

### Kinerja dan anggaran
| Hal | Tindakan |
|---|---|
| Waktu render per bingkai | Ukur pada bingkai representatif; kalikan jumlah bingkai dan putaran revisi |
| Render farm atau awan | Hitung biaya dibanding mesin lokal ([[Kapasitas dan biaya operasi (capacity planning FinOps)]]); amankan aset yang dikirim |
| Optimasi | Kurangi sampel yang tak perlu, gunakan denoising, instancing, level detail, cache simulasi |
| Revisi | Jangan merender ulang penuh untuk perubahan kecil; render per lapisan atau adegan |
| Versi | Simpan pass dan cache sehingga perubahan warna tidak memerlukan render ulang |

### Anti-pattern
Karakter terlalu rumit untuk anggaran; tidak ada lembar model; rig tidak diuji; animasi tanpa referensi atau akting; lip sync mengikuti huruf; pencahayaan berbeda tiap adegan; render penuh sebelum uji bingkai tunggal; simulasi tanpa cache; tidak menghitung waktu render dalam jadwal.

## Verifikasi (2026-11-05): belum
Tidak mengutip standar atau produk tertentu. Isinya praktik umum. Perlu keputusan pemilik.
Status `verified` tetap belum sampai alasan ini tertutup.

## Verifikasi (2026-11-06): pembaruan lanjutan
Pembaruan (2026-11-06): manual Blender cocok untuk inverse kinematics, bone constraints, dan render engine (EEVEE, Cycles, Workbench). Skinning dan bobot belum dibaca. Klaim lembar model, lip sync, dan anggaran render tidak punya rujukan terkemuka dan tetap praktik umum. Tetap belum.

## Verifikasi (2026-11-06)
Kriteria: klaim perangkat lunak yang bisa diperiksa harus didukung manual resmi; klaim praktik umum ditandai sebagai praktik umum tanpa rujukan.

Didukung:
- Inverse kinematics, bone constraints, dan render engine EEVEE, Cycles, serta Workbench: manual Blender resmi (https://docs.blender.org/manual/en/latest/), sesuai pembaruan sebelumnya.
- Skinning dan bobot tulang: halaman Armature Deform Parent di manual Blender (https://docs.blender.org/manual/en/latest/animation/armatures/skinning/parenting.html). Pengaitan membuat vertex group per tulang deform, dan pengaruh tulang disimpan sebagai bobot di vertex group ("This influence will be assigned as weights in the vertex groups.").

Praktik umum (tanpa rujukan, bukan klaim standar): lembar model, lip sync dari fonem dan visem, pencahayaan tiga titik, anggaran dan waktu render per bingkai, pengujian bingkai tunggal, render per lapisan, cache simulasi, serta istilah deformer dan blendshape.

Status: verified diubah ke tanggal karena seluruh klaim yang bisa diperiksa sudah didukung dan sisanya ditandai praktik umum.
