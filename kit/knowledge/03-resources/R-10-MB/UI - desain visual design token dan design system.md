---
node_id: met-uiux-desain-visual
node_para: resource
title: UI - desain visual, design token, dan design system
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
summary: Prinsip desain visual yang bisa dipertanggungjawabkan: hierarki, layout dan grid, tipografi, warna dan kontras, spacing, responsif, design token, dan cara membangun atau memakai design system.
part_of: [Frontend dan UI-UX]
relates: [UX - pola interaksi form state dan microcopy, Aksesibilitas - WCAG 2.2 untuk desain dan kode, Frontend - standar kode komponen state dan data, Frontend - performa dan Core Web Vitals, UX - proses riset pengguna dan tes kegunaan]
---
## Inti
- **Visual melayani tugas.** Setiap elemen membantu pengguna memahami atau bertindak; dekorasi yang menghambat dibuang.
- **Hierarki dulu**: pengguna langsung tahu yang utama, yang pendukung, dan aksi berikutnya. Satu aksi primer per layar.
- **Pakai sistem, bukan nilai acak.** Skala spacing, tipografi, palet, radius, dan bayangan dari token. Nilai di luar token harus dijustifikasi.
- **Kontras dan keterbacaan tidak ditawar** ([[Aksesibilitas - WCAG 2.2 untuk desain dan kode]]). Warna bukan satu-satunya pembawa makna.
- **Mobile-first dan responsif**: rancang dari lebar terkecil yang didukung, lalu perluas; uji di zoom 200 persen.
- **Ikuti design system bila ada.** Bila belum, usulkan yang minimal (token plus lima sampai sepuluh komponen inti) dan minta persetujuan pemilik sebelum membangun.

## Detail
### Prinsip visual
| Prinsip | Aturan praktis | Anti-pattern |
|---|---|---|
| Hierarki | Ukuran, bobot, kontras, dan posisi mengurutkan kepentingan; satu fokus per area | Semua tebal, semua berwarna, semua tombol primer |
| Proximity dan grouping | Elemen terkait didekatkan, yang tak terkait diberi jarak lebih besar | Jarak sama rata sehingga kelompok tak terbaca |
| Konsistensi | Komponen yang sama tampil dan berperilaku sama di semua layar | Tiga gaya tombol untuk satu fungsi |
| Keterbacaan | Panjang baris sekitar 45 sampai 75 karakter, tinggi baris 1,4 sampai 1,6 untuk teks isi, ukuran isi minimal sekitar 16 px | Teks kecil abu-abu muda, baris selebar layar |
| Ruang putih | Memberi napas dan memisahkan kelompok | Menjejalkan semua ke satu layar |
| Keselarasan | Grid dan tepi yang konsisten | Elemen melayang tanpa sumbu |

### Tipografi, warna, spacing
| Area | Panduan |
|---|---|
| Tipografi | Satu atau dua keluarga huruf; skala ukuran tetap (mis. rasio konsisten); bobot terbatas; angka tabular untuk kolom angka dan uang |
| Warna | Palet netral plus satu warna merek plus warna semantik (sukses, peringatan, bahaya, info); tetapkan token per peran, bukan per tempat; rancang mode gelap dari token, bukan membalik warna |
| Kontras | Teks isi minimal 4,5:1, teks besar dan komponen UI minimal 3:1 (WCAG 2.2 AA, lihat [[Aksesibilitas - WCAG 2.2 untuk desain dan kode]]) |
| Spacing | Skala berbasis kelipatan tetap (mis. 4 atau 8 px); jarak dalam dan antar komponen dari skala yang sama |
| Elevasi dan bentuk | Beberapa level bayangan dan radius yang konsisten; jangan menandai kepentingan hanya dengan bayangan |
| Ikon | Satu keluarga ikon; ikon yang artinya tidak universal diberi label teks; ukuran dan bobot garis seragam |
| Gambar | Bermakna, punya teks alternatif atau ditandai dekoratif; rasio dan ukuran dioptimalkan ([[Frontend - performa dan Core Web Vitals]]) |

### Responsif
| Aspek | Panduan |
|---|---|
| Breakpoint | Pilih dari konten dan pengguna, bukan perangkat tertentu; sedikit saja |
| Layout | Fleksibel (grid dan flex), satuan relatif; hindari lebar tetap piksel untuk kontainer utama |
| Tabel dan data padat | Strategi eksplisit di layar sempit: gulir terkontrol, kartu, atau kolom prioritas ([[UX - pola interaksi form state dan microcopy]]) |
| Sentuh | Target sentuh cukup besar dan berjarak; jangan bergantung pada hover |
| Orientasi dan zoom | Tidak mengunci orientasi; tetap terpakai pada zoom 200 persen dan teks diperbesar |

### Design token dan design system
1. **Token** adalah nama untuk keputusan desain (warna, spacing, tipografi, radius, durasi gerak). Nama menyatakan peran (`warna-teks-utama`), bukan nilai (`abu-900`), agar tema dan mode gelap bisa diganti tanpa menyentuh komponen.
2. **Tiga lapis**: token dasar (nilai mentah), token semantik (peran), token komponen (bila perlu).
3. **Komponen inti** minimal: tombol, input dan form, pilihan (radio, centang, select), tautan, kartu, tabel, modal, toast atau alert, navigasi, dan state kosong. Tiap komponen punya semua state (default, hover, fokus, aktif, nonaktif, error, memuat).
4. **Dokumentasi komponen** memuat kapan dipakai, kapan jangan, varian, perilaku keyboard, dan catatan aksesibilitas.
5. **Pemeliharaan**: pemilik jelas, versi dipin, perubahan merusak dicatat; usulan komponen baru lewat tinjauan kecil, bukan salin-tempel.
6. **Satu sumber kebenaran** antara desain dan kode; token diekspor dari satu tempat agar tidak melenceng.

### Gerak dan umpan balik
- Gerak menjelaskan perubahan (asal, tujuan, hubungan), bukan hiasan; singkat dan seirama.
- **Hormati preferensi kurangi gerak** pengguna dan jangan memakai kedip cepat.
- Umpan balik terlihat segera setelah aksi (status tombol, penanda tersimpan).

### Keluaran desain yang baik untuk serah terima
Alur dan state lengkap, spesifikasi token (bukan nilai mentah), perilaku responsif, perilaku keyboard dan fokus, teks antarmuka final (atau tahap penulisannya), dan kasus ekstrem (teks panjang, data kosong, error). Hal ini memudahkan [[Frontend - standar kode komponen state dan data]].

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| Kontras teks isi 4,5:1, teks besar dan komponen UI 3:1 (WCAG 2.2 AA) | cocok | https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html dan https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html |
| Hormati prefers-reduced-motion (pengguna meminta mengurangi, menghapus, atau mengganti gerak) | cocok | https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion |
| Tetap terpakai pada zoom 200 persen | cocok | https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html |
| Panjang baris 45 sampai 75 karakter, tinggi baris 1,4 sampai 1,6, ukuran isi sekitar 16 px | tak terverifikasi (konvensi tipografi, bukan syarat standar resmi) | - |
