---
node_id: met-anim-pipeline-produksi
node_para: resource
title: Video dan animasi - pipeline produksi, peran, QC, dan revisi
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-06
summary: Pipeline dari brief sampai arsip: pra-produksi, produksi, pasca-produksi, peran, struktur berkas dan penamaan, pemilihan perangkat, estimasi, QC, revisi berbatas, persetujuan, dan pengarsipan.
part_of: [Video dan animasi]
relates: [Video dan animasi - cerita naskah storyboard dan animatic, Animasi - prinsip gerak timing dan easing, Video dan animasi - spesifikasi teknis warna ekspor dan delivery, Video dan animasi - lisensi aset hak cipta konten AI dan etika, Analisis kebutuhan dari bisnis ke spesifikasi, Sistem analis - rantai dokumentasi, BCP dan DR (BIA RTO-RPO strategi latihan), Kapasitas dan biaya operasi (capacity planning FinOps), Manajemen proyek dan analisis bisnis]
---
## Inti
- **Pipeline berurutan dengan gerbang persetujuan**: brief, naskah, storyboard, animatic, desain gaya, produksi, suara, QC, ekspor, arsip. Tahap berikut tidak dimulai penuh sebelum tahap sebelumnya disetujui.
- **Brief tertulis dan disetujui sebelum kerja kreatif**: tujuan, audiens, pesan, ajakan bertindak, platform, durasi, gaya acuan, anggaran, tenggat, batas kepatuhan, penyetuju.
- **Biaya perubahan naik tiap tahap**: gratis di naskah, mahal di animasi atau render.
- **Revisi berbatas**: jumlah putaran, satu daftar konsolidasi dari satu pemilik umpan balik, dan pembedaan koreksi dari perubahan.
- **Struktur berkas dan penamaan baku** sejak hari pertama.
- **Estimasi dari rincian pekerjaan**, dengan asumsi tertulis dan cadangan; durasi layar bukan satu-satunya penentu biaya.
- **Arsip dan cadangan** bagian dari pekerjaan.

## Detail
### Tahapan dan keluarannya
| Tahap | Kegiatan | Keluaran dan gerbang |
|---|---|---|
| Brief dan riset | Tujuan, audiens, pesan, acuan gaya, batasan | Brief disetujui |
| Naskah | Narasi dan alur adegan, hitung durasi dari kecepatan bicara | Naskah dikunci |
| Storyboard | Urutan bingkai dan catatan gerak ([[Video dan animasi - cerita naskah storyboard dan animatic]]) | Storyboard disetujui |
| Animatic | Storyboard dengan suara kasar dan timing | Alur dan durasi disetujui |
| Desain gaya | Style frame, palet, tipografi, karakter | Gaya disetujui ([[UI - desain visual design token dan design system]]) |
| Produksi aset | Ilustrasi, model, rig, tipografi, komponen | Aset siap dan dinamai |
| Animasi | Blocking, lalu spline, lalu polish ([[Animasi - prinsip gerak timing dan easing]]) | Pratinjau kasar, lalu halus |
| Compositing dan efek | Menyatukan lapisan, warna, efek ([[Animasi - motion graphics tipografi bergerak dan compositing]]) | Render pratinjau |
| Suara dan mix | VO, musik, SFX, mix ([[Video dan animasi - narasi musik efek suara dan mix]]) | Mix disetujui |
| QC | Daftar periksa teknis dan konten | Lolos QC |
| Ekspor dan serah | Format per platform, caption, aset turunan ([[Video dan animasi - spesifikasi teknis warna ekspor dan delivery]]) | Penyerahan dikonfirmasi |
| Arsip | Proyek, sumber, ekspor final, dokumentasi | Arsip terverifikasi |

### Peran (satu orang bisa memegang beberapa)
| Peran | Tugas |
|---|---|
| Produser atau manajer proyek | Jadwal, anggaran, komunikasi, revisi, kontrak |
| Sutradara kreatif atau art director | Arah visual dan kualitas |
| Penulis naskah | Naskah dan pesan |
| Perancang storyboard | Visualisasi alur |
| Desainer ilustrasi, karakter, atau model | Aset visual |
| Animator, motion designer | Gerak |
| Rigger, teknisi pencahayaan, render | Teknis 3D |
| Editor dan compositor | Penyuntingan dan penyatuan |
| Sound designer dan pengisi suara | Audio |
| QC dan pemilik produk (klien internal) | Pemeriksaan dan persetujuan |

Tentukan siapa yang berhak menyetujui dan siapa yang hanya memberi masukan; hindari banyak penyetuju dengan arahan bertentangan.

### Struktur berkas dan penamaan
| Aspek | Praktik |
|---|---|
| Folder | Terpisah per jenis: dokumen, sumber aset, proyek kerja, render, audio, ekspor final, referensi |
| Penamaan | Pola tetap: proyek_adegan_elemen_versi (mis. proyek_s03_karakter_v02); tanpa spasi atau karakter khusus; versi bernomor, tanpa "final_final2" |
| Versi | Simpan versi bermakna, jangan menimpa; catatan perubahan singkat |
| Aset sumber | Berkas mentah dan berlapis disimpan, bukan hanya hasil ekspor |
| Tautan proyek | Gunakan jalur relatif atau kumpulkan aset sehingga proyek dapat dibuka di mesin lain |
| Pustaka bersama | Aset, templat, dan font yang dapat dipakai ulang di satu tempat dengan pemilik |

### Memilih perangkat (prinsip, bukan produk tertentu)
| Kebutuhan | Kelas perangkat umum | Pertimbangan |
|---|---|---|
| Motion graphics dan compositing | Aplikasi berbasis lapisan dan keyframe | Ekosistem plugin, templat, dan integrasi |
| Animasi 2D tradisional atau cutout | Aplikasi animasi 2D frame demi frame atau bone-based | Gaya dan efisiensi |
| 3D (model, rig, animasi, render) | Suite 3D | Kurva belajar, mesin render, kebutuhan perangkat keras |
| Penyuntingan video | Editor non-linear | Kolaborasi, warna, audio |
| Animasi interaktif untuk produk | Format vektor ringan untuk web dan aplikasi | Performa dan dukungan platform ([[Animasi untuk produk digital - UI motion Lottie dan Rive]]) |
| Audio | Digital audio workstation | Kualitas rekaman dan mix |
| Kolaborasi dan review | Platform tinjau berpenanda waktu | Akses aman, riwayat komentar |

Pilih berdasarkan gaya, kemampuan tim, anggaran lisensi, dan alur serah antar aplikasi; **jangan berganti perangkat di tengah proyek tanpa alasan kuat.** Lisensi perangkat dan plugin dipatuhi ([[Video dan animasi - lisensi aset hak cipta konten AI dan etika]]). Versi dan fitur perangkat berubah; cek dokumentasi resmi.

### Estimasi
1. Pecah pekerjaan: jumlah adegan, aset unik, karakter, jenis gerak (sederhana, sedang, kompleks), komposit, render, suara, revisi.
2. Beri jam kerja per unit, dengan **tiga titik (optimis, mungkin, pesimis)** untuk bagian tak pasti; jumlahkan dan tambah cadangan (mis. 15 sampai 25 persen, sesuaikan dengan risiko, bukan angka baku).
3. Waktu render dan tinjau dihitung; render 3D dan efek berat dapat menjadi hambatan ([[Kapasitas dan biaya operasi (capacity planning FinOps)]] bila memakai render farm atau awan).
4. Tulis asumsi (jumlah putaran revisi, ketersediaan aset dari klien, kecepatan persetujuan) dan konsekuensi bila berubah.
5. Lacak aktual lawan estimasi untuk memperbaiki estimasi berikutnya.

### QC dan revisi
| Hal | Praktik |
|---|---|
| Daftar periksa QC | Konten (naskah, ejaan, angka, nama, klaim), visual (kontinuitas, kedip, tepi, artefak), gerak (popping, jitter, timing), audio (level, klip, sinkron), teknis (resolusi, fps, codec, durasi, area aman), aksesibilitas (caption, kontras) |
| Peninjau | Orang selain pembuat; pemeriksaan di perangkat dan ukuran layar tujuan |
| Umpan balik | Satu daftar konsolidasi, berpenanda waktu (timecode) dan bingkai, spesifik, dipilah menurut prioritas |
| Putaran revisi | Jumlah disepakati di awal; tambahan ditagih atau digeser jadwal; perubahan di luar lingkup diperlakukan sebagai permintaan baru |
| Persetujuan | Tertulis di setiap gerbang; versi yang disetujui terkunci |
| Pelajaran | Catat penyebab revisi terbanyak untuk memperbaiki brief dan proses |

### Arsip, keamanan, dan keberlanjutan
- Cadangan berlapis (lokal, cadangan terpisah, luar lokasi) dan uji pemulihan ([[BCP dan DR (BIA RTO-RPO strategi latihan)]]).
- Akses berkas klien dibatasi ke yang perlu, perjanjian kerahasiaan dipatuhi, aset belum rilis tidak dibagikan sembarang.
- Arsip akhir memuat proyek berlapis, aset sumber, ekspor final, font dan plugin yang dipakai, naskah, dokumen lisensi, dan catatan.
- Retensi dan penghapusan sesuai kebijakan dan perjanjian.

### Anti-pattern
Memulai animasi tanpa storyboard dan animatic disetujui; revisi tak terbatas lewat banyak penyetuju; struktur berkas acak; menimpa versi lama; estimasi dari durasi layar saja; baru memikirkan spesifikasi platform saat ekspor; tak ada cadangan; aset berlisensi tak jelas.

## Verifikasi (2026-11-05): belum
Tidak mengutip standar atau produk tertentu. Isinya praktik umum. Perlu keputusan pemilik.
Status `verified` tetap belum sampai alasan ini tertutup.

## Verifikasi (2026-11-06): pembaruan lanjutan
Pembaruan (2026-11-06): tahap pra-produksi, produksi, dan pasca-produksi serta peran dan QC konsisten dengan sumber vendor, tetapi tidak ada standar atau referensi terkemuka dan nama tahap bervariasi. Tetap belum.

## Verifikasi (2026-11-06): verified
Kriteria: klaim yang bisa diperiksa didukung sumber terbuka yang dibaca; klaim lain ditandai praktik umum. Catatan ini tidak menetapkan praktik mana yang wajib dipakai, itu tetap keputusan pemilik proyek.
- Estimasi tiga titik (optimis, mungkin, pesimis) dengan rumus (O + 4M + P) / 6: didukung (https://en.wikipedia.org/wiki/Program_evaluation_and_review_technique).
- Biaya perubahan naik di tiap tahap: dibaca sebagai praktik umum, bukan ukuran pasti. Argumen cost-of-change (Boehm, 1981) banyak dikutip, tetapi besaran kelipatannya diperdebatkan dan bukti asalnya dikritik (https://thinkinsights.net/digital-transformation/boehms-law, dari hasil pencarian).
- Tahap pra-produksi, produksi, dan pasca-produksi; peran; struktur berkas; QC; cadangan berlapis; angka cadangan 15 sampai 25 persen: praktik umum dan contoh, tanpa standar terkemuka. Nama tahap memang bervariasi antarstudio.
