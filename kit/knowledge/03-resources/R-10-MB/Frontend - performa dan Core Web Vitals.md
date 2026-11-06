---
node_id: met-frontend-performa
node_para: resource
title: Frontend - performa dan Core Web Vitals
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-05
summary: Anggaran performa frontend: Core Web Vitals (LCP, INP, CLS), ukuran bundle, gambar, font, render, dan cara mengukur di lab dan lapangan. Angka ambang perlu dicek ke sumber resmi sebelum dikutip.
part_of: [Frontend dan UI-UX]
relates: [Frontend - standar kode komponen state dan data, Frontend - strategi tes UI, Metode caching - kapan di mana dan batasnya, SRE dan observabilitas (SLI SLO alert postmortem), Kapasitas dan biaya operasi (capacity planning FinOps)]
---
## Inti
- **Ukur dulu, optimalkan kemudian.** Tentukan anggaran performa per halaman kritis, ukur di lab dan lapangan (RUM), baru perbaiki hambatan yang terbukti.
- **Tiga metrik inti**: LCP (konten utama muncul), INP (responsivitas), CLS (kestabilan tata letak). Ambang "baik" umum: LCP sampai 2,5 detik, INP sampai 200 ms, CLS sampai 0,1, pada persentil ke-75, dipisah seluler dan desktop. Dicek ke web.dev pada 2026-11-03; ambang bisa berubah, cek ulang sebelum dikutip.
- **Target perangkat dan jaringan dari pengguna nyata**, bukan laptop pengembang; uji di ponsel menengah dan jaringan lambat.
- **Kirim lebih sedikit, kerjakan lebih sedikit di main thread.** Penyebab terbanyak: bundle JS besar, gambar tak dioptimalkan, font memblokir, render ulang berlebihan.
- **Anggaran performa di CI**; regresi menggagalkan build seperti tes yang gagal.

## Detail
### Penyebab dan tindakan
| Gejala | Penyebab umum | Tindakan |
|---|---|---|
| LCP lambat | Gambar atau teks utama telat dimuat, server lambat, CSS atau JS memblokir render | Prioritaskan sumber daya LCP (preload, `fetchpriority`), kompres dan format modern, cache di CDN ([[Metode caching - kapan di mana dan batasnya]]), kurangi render-blocking |
| INP buruk | Tugas JS panjang, handler berat, render ulang besar | Pecah tugas panjang, tunda kerja non-kritis, virtualisasi daftar panjang, debounce, pindahkan komputasi berat ke worker |
| CLS tinggi | Gambar atau iklan tanpa dimensi, font berganti, konten disisipkan di atas | Tetapkan lebar dan tinggi atau rasio aspek, cadangkan ruang, `font-display` terkendali |
| Bundle besar | Pustaka berat, tanpa pemecahan kode, kode mati | Code splitting per rute, lazy load komponen berat, tree shaking, audit ukuran dependensi sebelum menambah paket |
| Waktu muat awal tinggi | Semua data diambil sebelum tampil | Skeleton dan render progresif, SSR atau SSG bila cocok, paralelkan request, prefetch rute berikutnya |
| Jaringan boros | Request berulang, payload besar | Cache dan deduplikasi di lapisan data, kompresi (gzip atau brotli), kontrak API yang hemat field ([[Sistem analis - kontrak API contract-first]]) |
| Gambar berat | Resolusi berlebih, format lama | Ukuran responsif (`srcset`), AVIF atau WebP, lazy load di bawah lipatan |
| Font lambat | Banyak keluarga dan bobot, tanpa subset | Batasi variasi, subset, self-host, preload yang kritis, sediakan cadangan sistem |

### Mengukur
| Cara | Berguna untuk | Batas |
|---|---|---|
| Lab (profiler browser, audit otomatis di CI) | Mendiagnosis dan mencegah regresi | Tidak mewakili variasi perangkat pengguna |
| Lapangan (RUM, data pengguna nyata) | Kebenaran pengalaman nyata, persentil | Perlu instrumentasi; tanpa PII ([[SRE dan observabilitas (SLI SLO alert postmortem)]]) |
| Anggaran di CI | Menggagalkan build saat bundle atau metrik melewati batas | Anggaran harus dikalibrasi, bukan angka asal |

### Aturan praktis
1. Satu anggaran bundle per rute utama; penambahan dependensi di atas ambang meminta justifikasi (RULES H12: dependensi juga permukaan risiko).
2. Jangan mengoptimalkan prematur: bukti dari profil, bukan firasat. Catat sebelum dan sesudah.
3. **Jangan mengorbankan aksesibilitas demi kecepatan** (mis. menunda semantik atau fokus). Lihat [[Aksesibilitas - WCAG 2.2 untuk desain dan kode]].
4. Perhatikan skrip pihak ketiga: sering penyumbang terbesar INP dan CLS, dan juga risiko keamanan ([[Frontend - keamanan di sisi klien]]).
5. Kapasitas dan biaya CDN atau SSR ikut dihitung bila mengubah mode render ([[Kapasitas dan biaya operasi (capacity planning FinOps)]]).
6. Laporkan performa dengan persentil dan segmen perangkat, bukan rata-rata tunggal.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| LCP baik sampai 2,5 detik; INP sampai 200 ms; CLS sampai 0,1 | cocok | https://web.dev/articles/vitals |
| Penilaian pada persentil ke-75 (seluler dan desktop terpisah); INP menggantikan FID | cocok (kalimat dilengkapi) | https://web.dev/articles/vitals |
| fetchpriority (high/low/auto) pada img, link, script untuk mempercepat LCP | cocok | https://web.dev/articles/fetch-priority |
| Format AVIF/WebP, srcset, font-display, gzip/brotli, anggaran bundle | tak terverifikasi (praktik umum) | - |

## Verifikasi (2026-11-05)
Klaim yang dikutip dicek ke dokumentasi resmi atau sumber sekunder yang konsisten. Isi praktik umum dalam catatan ditulis dari praktik umum, bukan dikutip dari standar.
- Core Web Vitals (INP menggantikan FID 12 Maret 2024; ambang LCP 2,5 dtk, INP 200 ms, CLS 0,1) - sumber sekunder: https://ahrefs.com/blog/core-web-vitals/
- WCAG 2.2 (W3C Recommendation 5 Oktober 2023): https://www.w3.org/TR/2023/REC-WCAG22-20231005/
Ambang diambil dari sumber sekunder yang konsisten. Dokumentasi resmi web.dev belum dibaca langsung, dan catatan ini sendiri meminta pengecekan itu.
