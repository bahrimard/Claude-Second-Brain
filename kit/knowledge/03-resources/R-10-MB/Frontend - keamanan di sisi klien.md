---
node_id: met-frontend-keamanan-klien
node_para: resource
title: Frontend - keamanan di sisi klien
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
summary: Keamanan khusus browser: XSS, CSP, penyimpanan token dan sesi, CSRF, data sensitif di klien, rantai pasok npm, dan batas kepercayaan. Melengkapi Secure SDLC - keamanan dalam siklus pengembangan, bukan menggantikannya.
part_of: [Frontend dan UI-UX]
relates: [Secure SDLC - keamanan dalam siklus pengembangan, Frontend - standar kode komponen state dan data, Sistem analis - kontrak API contract-first, Privacy by design RoPA dan DPIA, Metode zona jaringan dan lapis gateway]
---
## Inti
- **Klien tidak bisa dipercaya.** Validasi, otorisasi, dan perhitungan yang menentukan uang atau akses diulang di server. Validasi UI hanya untuk kenyamanan.
- **Jangan render input sebagai HTML mentah.** Pakai penyandian bawaan framework; bila terpaksa, bersihkan dengan sanitizer teruji dan dokumentasikan alasannya.
- **Token jangan di tempat yang bisa dibaca skrip** bila ada pilihan lain: utamakan cookie `HttpOnly`, `Secure`, `SameSite` dari server; hindari token jangka panjang di `localStorage`.
- **Pasang Content Security Policy ketat** sebagai lapis kedua melawan XSS; tolak `unsafe-inline` dan `unsafe-eval` bila bisa.
- **Jangan taruh secret di bundle.** Semua yang dikirim ke browser dianggap publik, termasuk "kunci API" dan flag sensitif (RULES H11).
- **Jangan buat autentikasi atau kripto sendiri**; pakai penyedia identitas dan pustaka teruji (RULES H13).

## Detail
### Ancaman dan kontrol
| Ancaman | Kontrol utama | Anti-pattern |
|---|---|---|
| XSS (tersimpan, pantul, berbasis DOM) | Penyandian keluaran otomatis; sanitasi HTML; CSP; hindari `innerHTML`, `eval`, `document.write`; Trusted Types bila didukung | Menyisipkan HTML dari API atau parameter URL tanpa sanitasi |
| CSRF | Cookie `SameSite`, token anti-CSRF atau header khusus untuk mutasi, cek `Origin` di server | Mutasi lewat GET, cookie tanpa `SameSite` |
| Pencurian token | Cookie `HttpOnly`; umur token pendek plus rotasi refresh; hapus saat keluar | Token di `localStorage` berumur panjang, token di URL |
| Clickjacking | `frame-ancestors` di CSP (header respons, tidak berlaku lewat tag meta) atau `X-Frame-Options` dari server | Halaman sensitif dapat dibingkai situs lain |
| Redirect terbuka | Daftar putih tujuan setelah masuk atau keluar | Parameter `next` dipercaya begitu saja |
| Kebocoran lewat referrer atau log | `Referrer-Policy` ketat; tidak ada PII di URL, query, atau analitik | NIK, nomor rekening, atau token di query string |
| Skrip pihak ketiga | Minimalkan; SRI untuk aset eksternal; sandbox iframe; tinjau data yang mereka kumpulkan | Tag manager tanpa kendali di halaman transaksi |
| Rantai pasok npm | Pin persis, lockfile, rilis 14 hari ke atas, `ignore-scripts=true`, `npm ci`, SCA di CI (RULES H12) | Rentang versi bebas, `postinstall` dibiarkan jalan |
| Data sensitif tertinggal | Jangan simpan PII atau data finansial di penyimpanan browser; `autocomplete` dan cache dimatikan untuk field sensitif non-login (browser dapat mengabaikan `off` pada field login demi pengelola kata sandi); bersihkan saat keluar | Menyimpan respons rekening di cache offline |
| CORS keliru | Daftar putih origin di server; tidak memakai wildcard bersama kredensial | `Access-Control-Allow-Origin` dipantulkan dari request |

### Aturan praktis
1. **Hidden bukan terlindungi.** Tombol yang disembunyikan karena peran bukan otorisasi; endpoint wajib memeriksa sendiri.
2. **Pesan error tidak membocorkan.** Jangan tampilkan stack trace, nama tabel, atau perbedaan "email tidak ada" lawan "password salah" bila itu memudahkan enumerasi.
3. **Aksi berisiko diberi friksi yang pantas**: konfirmasi eksplisit, autentikasi ulang, dan ringkasan akibat sebelum transfer, hapus, atau ubah kredensial ([[UX - pola interaksi form state dan microcopy]]).
4. **Masking data**: tampilkan sebagian (mis. empat digit terakhir) kecuali kebutuhan sah menuntut penuh; masking dilakukan server, bukan hanya CSS.
5. **Upload file**: batasi tipe dan ukuran di klien untuk kenyamanan, tetapi andalkan pemeriksaan server; jangan menampilkan file unggahan dari origin utama.
6. **Pesan antar-jendela** (`postMessage`): selalu cek `origin` dan bentuk pesan.
7. **Log dan pemantauan klien** tidak memuat PII, token, atau isi form ([[SRE dan observabilitas (SLI SLO alert postmortem)]]).

### Uji keamanan frontend (masuk definisi selesai)
- SAST dan lint keamanan untuk pola berbahaya (`innerHTML`, `eval`), SCA untuk dependensi.
- Uji negatif: payload XSS di tiap field dan parameter, sesi kedaluwarsa, token dimanipulasi, peran salah ([[Skenario uji - normal anomaly dan abnormal flow]]).
- Periksa header dari server (CSP, HSTS, `Referrer-Policy`) di lingkungan nyata, bukan hanya di dev.

**Batas**: catatan ini daftar kontrol umum. Untuk keputusan arsitektur sesi dan identitas, baca [[Secure SDLC - keamanan dalam siklus pengembangan]] dan buat ADR berstatus usulan (H10).

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| HttpOnly: JS tidak bisa membaca cookie; Secure: hanya dikirim lewat HTTPS; SameSite Strict/Lax/None (None wajib Secure) | cocok | https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Cookie |
| frame-ancestors di CSP mengatur siapa boleh membingkai; tidak ada fallback ke default-src; tidak berlaku di meta | cocok (kalimat dilengkapi) | https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/frame-ancestors |
| CSP: hindari unsafe-inline dan unsafe-eval; nonce atau hash sebagai pengganti | cocok | https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CSP |
| Trusted Types untuk sink XSS DOM (require-trusted-types-for); didukung di browser terbaru sejak Februari 2026 (Baseline 2026) | cocok | https://developer.mozilla.org/en-US/docs/Web/API/Trusted_Types_API |
| SRI: atribut integrity (sha256/384/512), butuh crossorigin untuk lintas origin | cocok | https://developer.mozilla.org/en-US/docs/Web/Security/Defenses/Subresource_Integrity |
| autocomplete=off dapat diabaikan browser pada field login | dikoreksi (ditambahkan nuansa) | https://developer.mozilla.org/en-US/docs/Web/HTML/Attributes/autocomplete |
| CORS: wildcard tidak boleh dengan kredensial; origin dari daftar putih plus Vary: Origin | cocok | https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS |
| npm ignore-scripts=true menonaktifkan skrip lifecycle (bawaan false) | cocok (konfigurasi ada; perilaku npm ci tidak dicek) | https://docs.npmjs.com/cli/v10/using-npm/config#ignore-scripts |
| Aturan rilis 14 hari ke atas (RULES H12), Referrer-Policy, HSTS, perilaku CSRF/Origin di server | tak terverifikasi (kebijakan internal atau tidak dicek) | - |
