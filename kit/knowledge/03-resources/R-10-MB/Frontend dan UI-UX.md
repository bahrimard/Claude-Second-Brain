---
node_id: hub-frontend-uiux
node_para: resource
title: Hub frontend dan UI/UX
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-05
summary: Pintu masuk untuk membangun antarmuka web: standar kode frontend, keamanan klien, tes UI, performa, riset dan proses UX, desain visual, pola interaksi, aksesibilitas, dan UI produk keuangan teregulasi.
hub: ya
relates: [Rekayasa sistem, QA Lead dan manajemen pengujian, Operasi dan perbaikan berkelanjutan, Tata kelola risiko data dan privasi, Programmer ahli - standar kode lintas bahasa, Secure SDLC - keamanan dalam siklus pengembangan, Skenario uji - normal anomaly dan abnormal flow]
---
## Inti
- **Frontend adalah rekayasa, UI/UX adalah keputusan tentang pengguna.** Kode rapi untuk layar membingungkan tetap produk gagal.
- **Framework, versi, design system, dan target browser ditentukan user atau proyek**; jangan menebak ([[Frontend - standar kode komponen state dan data]]). Ikuti design system yang ada.
- **Tiga pengikat**: pengguna, bukti (riset, data, tes kegunaan), dan batas (aksesibilitas, keamanan, performa, regulasi).
- **Setiap layar punya semua state**: normal, memuat, kosong, error, sebagian gagal, tanpa izin ([[UX - pola interaksi form state dan microcopy]]).
- **Aksesibilitas dan keamanan ikut definisi selesai** ([[Aksesibilitas - WCAG 2.2 untuk desain dan kode]], [[Frontend - keamanan di sisi klien]]).
- **Usulan desain adalah usulan**; keputusan arah visual milik pemilik produk. Angka kunci dicek ke sumber resmi 2026-11-03.

## Detail
### Router: tugas lawan catatan
| Butuh | Baca |
|---|---|
| Menulis atau mereview kode frontend, struktur komponen, state, fetch data | [[Frontend - standar kode komponen state dan data]] |
| XSS, CSP, token dan sesi di browser, dependensi npm, data sensitif di klien | [[Frontend - keamanan di sisi klien]] |
| Tes komponen, e2e, visual regression, tes aksesibilitas otomatis | [[Frontend - strategi tes UI]] |
| Halaman lambat, Core Web Vitals, ukuran bundle, gambar, font | [[Frontend - performa dan Core Web Vitals]] |
| Memahami pengguna, alur, arsitektur informasi, tes kegunaan | [[UX - proses riset pengguna dan tes kegunaan]] |
| Layout, tipografi, warna, spacing, design token, design system, responsif | [[UI - desain visual design token dan design system]] |
| Form, validasi, navigasi, loading/empty/error, microcopy, tabel dan data padat | [[UX - pola interaksi form state dan microcopy]] |
| WCAG 2.2, keyboard, pembaca layar, kontras, target sentuh | [[Aksesibilitas - WCAG 2.2 untuk desain dan kode]] |
| UI untuk produk keuangan atau data pribadi: consent, biaya, risiko, pengaduan | [[UI untuk produk keuangan dan data pribadi (penunjuk ke regulasi)]] |

### Alur kerja ringkas untuk fitur UI
1. **Pahami**: tujuan pengguna, konteks pakai, batasan teknis dan regulasi ([[UX - proses riset pengguna dan tes kegunaan]]).
2. **Rancang alur** sebelum layar: user flow, state, kasus gagal. Dokumentasikan sebagai flowchart ([[Sistem analis - rantai dokumentasi]]).
3. **Rancang layar** dengan komponen dan token yang ada ([[UI - desain visual design token dan design system]], [[UX - pola interaksi form state dan microcopy]]).
4. **Bangun** sesuai standar ([[Frontend - standar kode komponen state dan data]]), dengan kontrak API yang disepakati ([[Sistem analis - kontrak API contract-first]]).
5. **Uji**: skenario normal, negatif, abnormal ([[Skenario uji - normal anomaly dan abnormal flow]]) plus aksesibilitas dan performa ([[Frontend - strategi tes UI]]).
6. **Ukur** setelah rilis (RUM, galat klien, metrik tugas) dan umpan balikkan ke kebutuhan ([[SRE dan observabilitas (SLI SLO alert postmortem)]]).

### Pembagian dengan hub lain
- Desain test case, strategi tes proyek, dan keputusan rilis: [[Rekayasa sistem]] dan [[QA Lead dan manajemen pengujian]].
- Keamanan umum, SCA, dan secret: [[Secure SDLC - keamanan dalam siklus pengembangan]]; bagian khusus browser ada di sini.
- Pelindungan data pribadi dan regulasi layanan digital: [[Tata kelola risiko data dan privasi]] dan folder regulasi, dipetakan di [[UI untuk produk keuangan dan data pribadi (penunjuk ke regulasi)]].

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| Hub tidak memuat angka sendiri; WCAG 2.2, Core Web Vitals, dan heuristik Nielsen dirujuk sebagai sumber, rinciannya dicek di catatan anggota | cocok (rujukan sumber ada) | https://www.w3.org/TR/WCAG22/ dan https://web.dev/articles/vitals dan https://www.nngroup.com/articles/ten-usability-heuristics/ |

## Verifikasi (2026-11-05)
Klaim yang dikutip dicek ke dokumentasi resmi atau sumber sekunder yang konsisten. Isi praktik umum dalam catatan ditulis dari praktik umum, bukan dikutip dari standar.
- Core Web Vitals (INP menggantikan FID 12 Maret 2024; ambang LCP 2,5 dtk, INP 200 ms, CLS 0,1) - sumber sekunder: https://ahrefs.com/blog/core-web-vitals/
- WCAG 2.2 (W3C Recommendation 5 Oktober 2023): https://www.w3.org/TR/2023/REC-WCAG22-20231005/
