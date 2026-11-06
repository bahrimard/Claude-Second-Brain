---
node_id: met-frontend-standar-kode
node_para: resource
title: Frontend - standar kode, komponen, state, dan data
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
summary: Cara Claude bertindak sebagai frontend engineer: protokol awal, struktur komponen, pengelolaan state dan data server, penanganan error UI, definisi selesai, dan checklist review frontend.
part_of: [Frontend dan UI-UX]
relates: [Programmer ahli - standar kode lintas bahasa, Sistem analis - kontrak API contract-first, Frontend - keamanan di sisi klien, Frontend - strategi tes UI, Frontend - performa dan Core Web Vitals, Aksesibilitas - WCAG 2.2 untuk desain dan kode]
---
## Inti
- **Framework, versi, bundler, dan manajer paket ditentukan user atau dibaca dari file proyek. Jangan menebak.** API komponen, router, dan data fetching berbeda antarversi.
- Ikuti design system dan konvensi yang sudah ada. Komponen baru hanya bila ada dua pemakai nyata atau bentuknya belum ada.
- **State sedekat mungkin dengan pemakainya.** Pisahkan state UI, state server (di-cache pustaka data), dan state URL (filter, halaman, id). Jangan menyalin data server ke state global.
- **Komponen pemuat data menangani lima keadaan**: memuat, sukses, kosong, error, sebagian gagal.
- **Semantik HTML dulu, ARIA belakangan.** Tombol `button`, tautan `a`, form punya `label`. Itu syarat kode.
- **Selesai hanya bila**: lint dan type-check bersih, tes lulus, state lengkap, keyboard dan pembaca layar dasar berfungsi, tanpa secret, Web Vitals tidak memburuk.

## Detail
### Protokol awal (sebelum menulis kode UI)
| Pertanyaan | Jika belum diketahui |
|---|---|
| Framework dan versi (React, Vue, Angular, Svelte, dll.), meta-framework, mode render (CSR, SSR, SSG) | Baca package.json dan konfigurasi proyek; bila tetap belum jelas, tanya |
| Design system, pustaka komponen, token | Cari di repo; pakai yang ada. Bila tidak ada, tanya sebelum memilih pustaka |
| Target browser, perangkat, lebar layar minimum, koneksi | Tanya; menentukan polyfill, layout, dan anggaran performa |
| Bahasa antarmuka, locale, zona waktu, mata uang | Tanya bila ada lebih dari satu; format angka dan tanggal lewat Intl, bukan string manual |
| Kontrak API dan bentuk error | Baca kontrak ([[Sistem analis - kontrak API contract-first]]); jangan menebak nama field |
| Pola autentikasi dan otorisasi di klien | Baca arsitektur; lihat [[Frontend - keamanan di sisi klien]] |

### Prinsip
| Prinsip | Aturan praktis | Anti-pattern |
|---|---|---|
| Komponen kecil, satu tugas | Pisahkan presentasi dari logika data bila memudahkan tes; props jelas dan bertipe | Komponen 600 baris, props berupa objek besar "just in case" |
| Komposisi di atas konfigurasi | Slot, children, dan hook kecil | Satu komponen dengan 25 flag boolean |
| Data server lewat lapisan khusus | Satu tempat untuk fetch, cache, retry, dan pembatalan; kunci cache konsisten | fetch tersebar di komponen, data disalin ke store lalu basi |
| Derivasi, bukan sinkronisasi | Hitung nilai turunan saat render atau memo | Dua state yang harus selalu sama, diperbarui manual |
| Efek samping terkendali | Bersihkan listener, timer, dan request saat unmount; tangani race | Efek tanpa cleanup, request lama menimpa yang baru |
| Optimistic update hati-hati | Hanya untuk aksi yang rendah risiko dan bisa dibatalkan; tampilkan kegagalan | Optimistic untuk transfer dana atau aksi tak terbalik |
| Tipe | TypeScript strict; tipe respons API dari kontrak, divalidasi di batas | `any`, asersi tipe tanpa validasi respons |
| Format | Tanggal, angka, mata uang lewat Intl dan locale pengguna; uang dalam satuan terkecil, bukan float | Format manual, penjumlahan uang dengan float |
| Gaya | Token dan kelas sistem; hindari warna dan spacing hardcode | Nilai piksel acak per komponen, `!important` untuk menang |
| Dependensi | Pin persis, hanya rilis berumur 14 hari ke atas, `ignore-scripts=true`, `npm ci` di CI (RULES H12); timbang ukuran bundle | Menambah pustaka 80 KB untuk satu fungsi |

### Struktur dan penamaan
- Susun per fitur (komponen, hook, tes, tipe berdekatan), bukan per jenis file, kecuali proyek sudah memakai pola lain. **Ikuti pola proyek.**
- Nama komponen mengungkap peran tampilan, nama hook mengungkap data atau perilaku. Hindari nama generik (`Wrapper`, `Container2`).
- Satu sumber kebenaran untuk teks antarmuka bila aplikasi multi-bahasa (i18n); jangan menempel string di JSX.

### Penanganan error di UI
| Situasi | Perilaku |
|---|---|
| Gagal muat data | Pesan yang bisa ditindaklanjuti plus tombol coba lagi; jangan layar kosong |
| Validasi ditolak server | Petakan error per field ke form, fokus ke field pertama yang salah |
| Sesi habis | Arahkan masuk ulang tanpa kehilangan pekerjaan bila aman; jangan loop |
| Error render tak terduga | Error boundary per area, laporkan ke pemantauan tanpa PII, tampilkan jalan keluar |
| Offline atau lambat | Beri tahu, jangan diam; antrekan hanya aksi yang aman diulang |

### Checklist review frontend singkat
| Area | Pertanyaan |
|---|---|
| Kebenaran | Memenuhi acceptance criteria? Semua state (memuat, kosong, error) ada? |
| Data | Cache, pembatalan, dan race ditangani? Tidak ada salinan data server yang basi? |
| Aksesibilitas | Semantik benar, keyboard, fokus terlihat, label, kontras ([[Aksesibilitas - WCAG 2.2 untuk desain dan kode]])? |
| Keamanan | Tidak ada render HTML mentah dari input? Token dan PII aman ([[Frontend - keamanan di sisi klien]])? |
| Performa | Bundle bertambah? Gambar dan font dioptimalkan ([[Frontend - performa dan Core Web Vitals]])? |
| Responsif | Bekerja di lebar terkecil yang didukung, zoom 200 persen, dan orientasi lain? |
| Keterbacaan | Nama, ukuran komponen, duplikasi, props berlebihan? |
| Tes | Tes membuktikan perilaku pengguna, bukan detail implementasi ([[Frontend - strategi tes UI]])? |

**Kapan jangan**: jangan menulis ulang gaya atau struktur seluruh frontend lama dalam perubahan fungsional; pisahkan commit refactor dari perubahan perilaku. Jangan memperkenalkan framework atau pustaka state baru tanpa ADR yang disetujui pemilik (H9, H10).

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| npm ignore-scripts=true menonaktifkan skrip package.json (bawaan false) | cocok (konfigurasi ada) | https://docs.npmjs.com/cli/v10/using-npm/config#ignore-scripts |
| Aturan rilis 14 hari ke atas dan pin persis (RULES H12) | tak terverifikasi (kebijakan internal proyek) | - |
