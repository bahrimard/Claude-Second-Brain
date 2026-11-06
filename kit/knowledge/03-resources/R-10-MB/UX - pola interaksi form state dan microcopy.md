---
node_id: met-uiux-pola-interaksi
node_para: resource
title: UX - pola interaksi, form, state, dan microcopy
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
summary: Pola interaksi yang berulang: form dan validasi, navigasi, state memuat/kosong/error, konfirmasi aksi berisiko, tabel dan data padat, notifikasi, dan penulisan microcopy yang jelas.
part_of: [Frontend dan UI-UX]
relates: [UI - desain visual design token dan design system, Aksesibilitas - WCAG 2.2 untuk desain dan kode, UX - proses riset pengguna dan tes kegunaan, Frontend - standar kode komponen state dan data, Frontend - keamanan di sisi klien, Sistem analis - kontrak API contract-first, Metode arsitektur notifikasi]
---
## Inti
- **Kurangi pekerjaan pengguna**: minta hanya data yang dibutuhkan, isi otomatis yang bisa diketahui, dan jangan meminta hal yang sama dua kali.
- **Cegah error sebelum menegur.** Batasi input yang mungkin salah, beri contoh format, validasi dengan tenang, dan pulihkan dengan mudah.
- **Pesan error menyebut apa yang terjadi dan apa yang harus dilakukan**, dengan bahasa pengguna, tanpa kode internal dan tanpa menyalahkan.
- **Status selalu terlihat**: sedang memuat, tersimpan, gagal, terkirim. Diam adalah bug UX.
- **Aksi berisiko diberi friksi seukuran risikonya**; aksi sehari-hari tidak diberi friksi (ini yang membedakan konfirmasi yang berarti dari yang dibiasakan diklik).
- **Teks antarmuka (microcopy) adalah bagian dari desain**, ditulis konsisten dan diuji bersama alurnya.

## Detail
### Form
| Hal | Praktik |
|---|---|
| Label | Selalu tampak dan terhubung ke input (bukan hanya placeholder); tanda wajib dan opsional jelas |
| Susunan | Satu kolom bila mungkin; kelompokkan field terkait; urutan mengikuti pikiran pengguna |
| Tipe input | Pakai tipe dan `autocomplete` yang benar, papan ketik seluler yang sesuai; jangan memecah satu data (mis. telepon) menjadi banyak kotak tanpa alasan |
| Validasi | Saat keluar field atau saat kirim, bukan menegur saat baru mengetik; tampilkan di dekat field dan ringkasan di atas untuk form panjang; fokus ke error pertama |
| Pesan error | "Nomor rekening harus 10 digit", bukan "Input tidak valid" |
| Bantuan | Contoh dan format di bawah label; informasi panjang lewat tautan, bukan memenuhi form |
| Kirim | Tombol menonaktifkan diri atau menampilkan proses saat berjalan agar tak terkirim ganda; hasil jelas setelahnya |
| Form panjang | Bagi menjadi langkah dengan indikator kemajuan, simpan progres bila aman, boleh kembali tanpa kehilangan isi |
| Data sensitif | Masking, tanpa autocomplete untuk yang berbahaya, tanpa PII di URL ([[Frontend - keamanan di sisi klien]]) |

### Navigasi
- Struktur menu mengikuti tugas pengguna, bukan struktur organisasi internal; uji penamaan lewat tree testing ([[UX - proses riset pengguna dan tes kegunaan]]).
- Pengguna selalu tahu di mana ia berada (judul halaman, remah roti, item aktif) dan bagaimana kembali.
- Tombol kembali browser dan tautan langsung (URL) harus bekerja; state penting (filter, halaman) ada di URL.
- Navigasi di seluler diprioritaskan pada tugas utama; jangan menyembunyikan semuanya di satu menu bila ada tiga tugas inti.

### State UI wajib
| State | Isi minimum | Anti-pattern |
|---|---|---|
| Memuat | Skeleton atau indikator sesuai bentuk konten; tidak menggeser layout saat konten tiba | Spinner tanpa batas, layar putih |
| Kosong | Penjelasan, apa yang bisa dilakukan, aksi utama | Tabel kosong tanpa kata |
| Error | Apa yang salah, apa yang bisa dilakukan, tombol coba lagi, jalur bantuan | Pesan teknis, tanpa jalan keluar |
| Sebagian gagal | Tampilkan yang berhasil, tandai bagian yang gagal, izinkan coba lagi per bagian | Menggagalkan seluruh halaman karena satu widget |
| Tanpa izin | Jelaskan dan arahkan (minta akses, masuk ulang) | 404 yang membingungkan atau halaman kosong |
| Offline atau lambat | Beri tahu dan jelaskan dampaknya | Aksi diam-diam hilang |

### Aksi berisiko dan konfirmasi
| Tingkat | Perlakuan |
|---|---|
| Rendah dan bisa dibatalkan | Tanpa konfirmasi; sediakan urungkan (undo) |
| Sedang | Konfirmasi singkat dengan nama objek yang terdampak |
| Tinggi atau tak terbalik (transfer, hapus permanen, ubah kredensial) | Ringkasan akibat (siapa, berapa, kapan), tombol berlabel aksi nyata ("Kirim Rp...", bukan "OK"), autentikasi ulang bila perlu, bukti sesudahnya |

Jangan menjadikan pola gelap (dark pattern) sebagai cara menaikkan konversi: tombol menolak yang disamarkan, centang bawaan untuk persetujuan, biaya yang muncul di akhir, atau menyulitkan berhenti berlangganan. Selain tidak etis, pada produk keuangan itu risiko kepatuhan ([[UI untuk produk keuangan dan data pribadi (penunjuk ke regulasi)]]).

### Tabel dan data padat
- Kolom diurutkan menurut kepentingan; kolom angka rata kanan dengan angka tabular; satuan dan mata uang jelas.
- Sediakan cari, filter, urut, dan paginasi atau virtualisasi untuk data besar; nyatakan jumlah total dan filter aktif.
- Aksi per baris jelas dan tidak hanya muncul saat hover.
- Aksi massal menampilkan jumlah yang terpilih dan meminta konfirmasi sesuai risiko.
- Di layar sempit pilih strategi eksplisit ([[UI - desain visual design token dan design system]]).

### Notifikasi dan umpan balik
| Jenis | Kapan | Catatan |
|---|---|---|
| Inline | Konteks langsung (validasi, status field) | Paling tidak mengganggu |
| Toast | Hasil aksi non-kritis | Hilang sendiri hanya untuk info yang tak penting; tetap dapat diakses pembaca layar |
| Banner atau alert | Status halaman atau sistem | Tetap sampai ditutup atau teratasi |
| Modal | Keputusan yang memblokir | Jarang; fokus terkunci dan dikembalikan saat ditutup |
| Push, email, SMS | Di luar aplikasi | Kebijakan frekuensi dan persetujuan ([[Metode arsitektur notifikasi]]) |

### Microcopy
1. Bahasa pengguna, aktif, ringkas; satu istilah untuk satu konsep di seluruh produk (catat di glosarium proyek bila perlu).
2. Tombol memakai kata kerja spesifik ("Simpan perubahan", "Ajukan pinjaman").
3. Pesan error: apa yang terjadi, mengapa bila diketahui, apa yang bisa dilakukan.
4. Hindari humor atau ancaman di momen sensitif (gagal bayar, error transaksi).
5. Angka, tanggal, dan mata uang diformat sesuai locale pengguna.
6. Teks diperiksa untuk panjang dalam bahasa lain bila ada i18n; layout tidak boleh pecah.

### Pemetaan ke API
Pesan dan state UI diturunkan dari kode error dalam kontrak ([[Sistem analis - kontrak API contract-first]]): setiap kode error punya teks pengguna, aksi pemulihan, dan keputusan apakah aman dicoba ulang.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| Tipe input dan autocomplete yang benar membantu pengisian (WCAG 1.3.5); autocomplete=off dapat diabaikan di field login | cocok | https://developer.mozilla.org/en-US/docs/Web/HTML/Attributes/autocomplete |
| Praktik form, validasi, tabel, microcopy | tak terverifikasi (praktik umum, tidak ada angka standar) | - |
