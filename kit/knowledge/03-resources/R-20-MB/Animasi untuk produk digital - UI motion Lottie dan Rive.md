---
node_id: met-anim-produk-digital
node_para: resource
title: Animasi untuk produk digital - UI motion, Lottie, Rive, dan performa
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: belum
summary: Animasi di web dan aplikasi: tujuan gerak antarmuka, durasi dan easing, format (CSS, Lottie, Rive, video), serah terima desainer ke developer, performa, dan wajib menghormati preferensi kurangi gerak.
part_of: [Video dan animasi]
relates: [Frontend dan UI-UX, Frontend - performa dan Core Web Vitals, Frontend - standar kode komponen state dan data, Aksesibilitas - WCAG 2.2 untuk desain dan kode, UX - pola interaksi form state dan microcopy, UI - desain visual design token dan design system, Animasi - prinsip gerak timing dan easing, Animasi - motion graphics tipografi bergerak dan compositing]
---
## Inti
- **Gerak antarmuka punya tugas**: umpan balik, status, hubungan spasial, atau perhatian. **Gerak yang tidak bertugas dibuang.**
- **Singkat**: pengguna tidak menunggu animasi selesai untuk melanjutkan.
- **Hormati preferensi kurangi gerak** sistem pengguna. Sejalan dengan [[Aksesibilitas - WCAG 2.2 untuk desain dan kode]]; kriteria 2.3.3 level AAA, bukan syarat wajib kecuali ditetapkan proyek.
- **Pilih format dari kebutuhan dan performa**: CSS untuk gerak sederhana, Lottie atau Rive untuk ilustrasi bergerak interaktif, video untuk adegan kompleks tanpa interaksi.
- **Performa**: 60 fps stabil, tanpa menambah beban muat ([[Frontend - performa dan Core Web Vitals]]).
- **Serah terima**: spesifikasi tegas (durasi, easing, properti), bukan video acuan saja.
- Dukungan perangkat dan versi pustaka berubah; **cek dokumentasi resmi** sebelum memilih.

## Detail
### Tujuan gerak di antarmuka
| Tujuan | Contoh |
|---|---|
| Umpan balik | Tombol merespons ketukan, penanda sukses, getar kolom salah |
| Status | Pemuatan, kemajuan, tersimpan |
| Hubungan spasial | Panel masuk dari sisi asalnya, modal tumbuh dari pemicunya |
| Perhatian | Mengarahkan mata ke perubahan penting |
| Kontinuitas | Transisi antar-layar yang menjaga konteks |
| Personalitas merek | Kepribadian gerak yang konsisten ([[UI - desain visual design token dan design system]]) |
| Edukasi | Ilustrasi bergerak pada onboarding |

### Durasi dan easing (acuan umum, uji dengan pengguna)
| Jenis | Rentang umum | Catatan |
|---|---|---|
| Umpan balik mikro | Sekitar 100 sampai 200 ms | Harus terasa instan |
| Transisi elemen kecil | Sekitar 150 sampai 300 ms | Masuk lebih lama sedikit daripada keluar |
| Transisi layar atau panel besar | Sekitar 250 sampai 500 ms | Lebih lama untuk jarak dan ukuran besar |
| Ilustrasi dan onboarding | Lebih panjang bila ada nilai | Dapat dilewati |
| Easing | Ease out untuk masuk, ease in untuk keluar, ease in-out untuk pindah | Konsisten melalui token gerak ([[Animasi - prinsip gerak timing dan easing]]) |

Angka ini praktik umum, bukan standar resmi; sesuaikan dengan produk dan uji.

### Format dan kapan memakainya
| Format | Cocok untuk | Kelebihan | Perhatian |
|---|---|---|---|
| CSS dan API animasi web | Transisi dan umpan balik UI | Ringan, kontrol penuh, mudah dipelihara | Kerumitan terbatas |
| Format vektor ekspor dari alat animasi (Lottie) | Ikon dan ilustrasi bergerak, loader | Skalabel, kecil | Fitur terbatas pada yang didukung pemutar; uji tiap platform |
| Format animasi interaktif berbasis state (Rive dan sejenisnya) | Karakter dan komponen interaktif | State machine, input interaktif | Runtime tambahan; kurva belajar |
| Video (MP4, WebM) | Adegan kompleks, ilustrasi berat | Visual bebas | Berat, tidak interaktif, tidak skalabel |
| Gambar animasi (GIF, APNG, WebP animasi) | Hanya bila terpaksa | Sederhana | Berat dan kualitas terbatas |
| Canvas atau WebGL | Visual interaktif kompleks | Fleksibilitas | Biaya pengembangan dan performa |

### Serah terima desainer ke developer
| Isi spesifikasi | Contoh |
|---|---|
| Elemen dan properti | Opasitas, posisi, skala, rotasi (hindari properti yang memicu tata letak) |
| Durasi, penundaan, easing | Nilai pasti atau token gerak |
| State dan pemicu | Kapan mulai, berhenti, ulang, interupsi |
| Perilaku jeda dan batal | Bila pengguna menavigasi saat animasi berjalan |
| Variasi | Mode gelap, ukuran layar, kurangi gerak |
| Aset | Berkas ekspor dengan penamaan baku, tidak ada font atau efek tak didukung |
| Pemeriksaan | Dibandingkan di perangkat nyata dengan desain |

Jalur kerja bersama dengan tim frontend ([[Frontend - standar kode komponen state dan data]]); gerak menjadi token desain, bukan nilai acak di komponen.

### Performa
| Masalah | Tindakan |
|---|---|
| Animasi patah-patah | Animasikan properti yang murah (transform, opasitas), hindari memicu tata letak, gunakan akselerasi yang sesuai |
| Berkas berat | Optimasi vektor, kurangi lapisan dan titik jalur, kompres aset; pertimbangkan memuat malas |
| Menunda muat awal | Jangan menaruh animasi berat di jalur kritis; muat setelah konten utama ([[Frontend - performa dan Core Web Vitals]]) |
| Baterai dan CPU | Hentikan animasi di luar layar atau tab tersembunyi |
| Loop tanpa henti | Beri jeda atau penghentian; hindari animasi terus-menerus yang mengganggu |
| Uji perangkat | Uji di perangkat kelas menengah dan rendah, bukan hanya perangkat pengembang |

### Aksesibilitas dan keselamatan
1. **Kurangi gerak**: hormati preferensi sistem; ganti gerak besar dengan perubahan sederhana atau fade ringan.
2. **Jangan menyampaikan informasi hanya lewat gerak**; sediakan teks atau status ([[Aksesibilitas - WCAG 2.2 untuk desain dan kode]]).
3. **Kontrol untuk menjeda, menghentikan, atau menyembunyikan** gerak bila gerak otomatis berlangsung lebih dari lima detik dan berdampingan dengan konten lain (WCAG 2.2.2).
4. **Tanpa kedip cepat**; hindari paralaks dan gerak latar yang berlebihan.
5. **Pembaca layar**: animasi dekoratif disembunyikan dari teknologi bantu; perubahan status diumumkan melalui teks.
6. **Fokus dan keyboard** tidak terganggu oleh transisi.

### Pengujian
Uji animasi di semua state dan interupsi, di perangkat dan peramban sasaran, dengan preferensi kurangi gerak aktif, dan dengan jaringan lambat ([[Frontend - strategi tes UI]]). Pantau metrik performa dan laporan pengguna.

### Anti-pattern
Animasi dekoratif yang memperlambat tugas; durasi panjang yang memaksa pengguna menunggu; tidak menghormati preferensi kurangi gerak; GIF besar di halaman utama; animasi yang memicu tata letak ulang; serah terima hanya berupa video; berkas animasi tak dioptimasi; tidak diuji di perangkat rendah; gerak sebagai satu-satunya penanda status.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| transform dan opasitas murah dianimasikan; properti pemicu tata letak (mis. top dan left) mahal | cocok | https://web.dev/articles/animations-guide |
| Hormati preferensi kurangi gerak (prefers-reduced-motion) | cocok (juga teknik C39 untuk WCAG 2.3.3 Animation from Interactions, level AAA) | https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion ; https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html |
| Kontrol jeda, henti, sembunyi untuk gerak otomatis yang berlangsung lama | cocok (WCAG 2.2.2: otomatis, lebih dari lima detik, berdampingan dengan konten lain) | https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html |
| Rive: state machine untuk animasi interaktif | cocok (state machine mendefinisikan logika animasi interaktif); klaim runtime tambahan dan kurva belajar tak terverifikasi | https://rive.app/docs/editor/state-machine/state-machine |
| Lottie: format vektor hasil ekspor alat animasi | tak terverifikasi (halaman resmi tidak terbaca) | - |
| Rentang durasi 100 sampai 500 ms | tak terverifikasi sebagai standar (sudah berlabel praktik umum); token durasi Material berkisar 50 sampai 600 ms untuk short sampai long (short 50-200, medium 250-400, long 450-600) | https://github.com/material-components/material-components-android/blob/master/docs/theming/Motion.md |

## Verifikasi (2026-11-05): belum
Butir WCAG 2.2.2 dan 2.3.3 belum dicek ke dokumen butirnya. Nama dan fitur Lottie serta Rive belum dicek ke dokumentasinya.
Status `verified` tetap belum sampai alasan ini tertutup.

## Verifikasi (2026-11-06): pembaruan
Pembaruan (2026-11-06): spesifikasi Lottie JSON (versi 5.12.0) cocok dengan dokumentasi resmi Lottie. Rive state machine hanya didukung sebagian. Butir WCAG 2.2.2 dan 2.3.3 belum dicek.

## Verifikasi (2026-11-06): pembaruan lanjutan
Pembaruan (2026-11-06): Rive state machine cocok dengan dokumentasi runtime Rive (logika animasi interaktif, input boolean, trigger, dan number, listener pointer). Halaman input ditandai legacy dan Data Binding disebut praktik terbaik untuk proyek baru. Lottie: spesifikasi cocok, tetapi keterbatasan interaktivitas dan theming belum tertutup dari halaman spesifikasi. Tetap belum.

Pembaruan (2026-11-06): WCAG 2.2.2 (Level A) dan 2.3.3 (Level AAA, teknik C39 prefers-reduced-motion) sudah dibaca di dokumen Understanding W3C (https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html dan https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html). Halaman fitur runtime Lottie resmi (https://docs.lottiefiles.com/en/runtimes/overview/features) menyebut dukungan state machine "masih dalam pengembangan awal" dan fitur serta API dapat berbeda per platform, sehingga keterbatasan per pemutar terkonfirmasi. Masih belum cocok: (1) baris kontrol jeda, henti, dan sembunyi menyebut gerak "lebih dari beberapa detik atau otomatis", padahal 2.2.2 mensyaratkan tiga kondisi sekaligus (dimulai otomatis, lebih dari lima detik, dan berdampingan dengan konten lain); (2) "Ini syarat aksesibilitas" pada butir kurangi gerak tidak tepat, karena 2.3.3 berlevel AAA; (3) Lottie disebut untuk ilustrasi "interaktif" pada bagian Inti. Panduan ekspor LottieFiles (hasil pencarian, tidak dibuka penuh) menyebut ekspor JSON menghilangkan interaktivitas, sedangkan halaman fitur hanya mencatat interaktivitas Lottie di web lewat state machine; (4) batasan theming Lottie belum tertutup: halaman fitur resmi tidak mencatat batasan, sementara hasil pencarian menyebut lottie-web tidak mempertahankan tema. Status verified tetap belum.

## Verifikasi (2026-11-06): pembaruan lanjutan (3)
Pembaruan (2026-11-06): belum semua klaim didukung, sehingga frontmatter tidak diubah. Butir yang sudah tertutup dan yang masih terbuka dicatat di bawah.

Pembaruan (2026-11-06): klaim bahwa ekspor Lottie JSON kehilangan interaktivitas kini didukung dokumentasi resmi LottieFiles (https://docs.lottiefiles.com/en/format): tabel perbandingan memuat "Interactivity | No | Yes (state machines)" dengan kolom Lottie JSON bertanda "No". Panduan ekspor Figma LottieFiles (cuplikan pencarian, https://lottiefiles.com/plugins/figma/export-guide) juga menyebut ekspor JSON menghilangkan interaktivitas.

Pembaruan (2026-11-06): keterbatasan theming lottie-web belum terverifikasi. Halaman fitur runtime resmi tidak menyebut lottie-web untuk theming. Tetap belum.

Pembaruan (2026-11-06): dua butir di bagian Inti dan tabel belum direvisi pemilik: (1) baris kontrol jeda, henti, dan sembunyi (WCAG 2.2.2) perlu menyebut tiga syarat sekaligus (dimulai otomatis, lebih dari lima detik, berdampingan dengan konten lain); (2) "Ini syarat aksesibilitas" pada butir kurangi gerak tidak tepat, karena 2.3.3 berlevel AAA. Lottie juga masih disebut untuk ilustrasi "interaktif" pada bagian Inti, padahal format JSON tidak membawa state machine. Tetap belum.

## Status (2026-11-06)
Dilewati atas permintaan pemilik. Tetap `verified: belum` dan tidak dihapus: catatan ini masih dirujuk 4 catatan lain, jadi belum ada dasar penghapusan (aturan H24 mensyaratkan tidak ada keterkaitan sama sekali). Penghapusan hanya dilakukan setelah pemilik mengonfirmasi secara eksplisit.
