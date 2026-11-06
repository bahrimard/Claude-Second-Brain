---
node_id: met-uiux-aksesibilitas
node_para: resource
title: Aksesibilitas - WCAG 2.2 untuk desain dan kode
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-05
summary: Aksesibilitas web berpatokan WCAG 2.2 level AA: prinsip POUR, aturan praktis desain dan kode, tambahan kriteria baru 2.2, dan cara menguji otomatis plus manual. Kriteria kunci dicek ke W3C (2026-11-03).
part_of: [Frontend dan UI-UX]
relates: [Frontend - standar kode komponen state dan data, Frontend - strategi tes UI, UI - desain visual design token dan design system, UX - pola interaksi form state dan microcopy, UI untuk produk keuangan dan data pribadi (penunjuk ke regulasi)]
---
## Inti
- **Target bawaan WCAG 2.2 level AA**, kecuali pemilik atau regulasi menentukan lain. Bukan fitur tambahan: masuk definisi selesai desain dan kode.
- **Empat prinsip POUR**: Perceivable, Operable, Understandable, Robust.
- **Semantik HTML dulu**: elemen native (`button`, `a`, `label`, `nav`, `main`, heading berurutan) memberi perilaku dan nama gratis; ARIA hanya menambal yang tidak tersedia.
- **Semua fungsi bisa dipakai keyboard**, fokus selalu terlihat dan tidak tertutup, urutan fokus logis.
- **Informasi tidak bergantung pada warna saja**; kontras memenuhi ambang.
- **Alat otomatis hanya menangkap sebagian masalah.** Uji manual keyboard dan pembaca layar untuk alur kritis; libatkan pengguna disabilitas sebagai peserta tes bila mungkin.
- Ringkasan dengan kata sendiri; angka kunci dicek ke W3C, tetapi bukan teks resmi lengkap. Untuk klaim kepatuhan atau audit, rujuk dokumen W3C.

## Detail
### Aturan praktis desain
| Area | Aturan |
|---|---|
| Kontras | Teks isi minimal 4,5:1; teks besar (mulai 18 pt, atau 14 pt tebal), ikon, batas input, dan indikator fokus minimal 3:1 |
| Warna | Jangan satu-satunya pembawa makna: tambahkan ikon, teks, atau pola |
| Ukuran target | Target sentuh dan klik cukup besar dan berjarak (WCAG 2.2 AA menetapkan minimum 24x24 piksel CSS atau jarak setara, dengan beberapa pengecualian; lebih besar lebih baik untuk seluler) |
| Teks | Bisa diperbesar sampai 200 persen tanpa kehilangan fungsi; tidak mengunci spasi teks; hindari teks dalam gambar |
| Reflow | Konten tetap terpakai di lebar 320 piksel CSS (setara zoom 400 persen pada layar 1280) tanpa gulir dua arah, kecuali tabel atau peta yang memang butuh |
| Fokus | Indikator fokus jelas, kontras cukup, tidak tertutup elemen lain (header lengket, banner) |
| Gerak | Tidak ada yang berkedip lebih dari tiga kali per detik; hormati preferensi kurangi gerak; media yang bergerak otomatis bisa dijeda |
| Waktu | Batas waktu dapat diperpanjang atau diberi peringatan |
| Label dan instruksi | Tidak hanya mengandalkan bentuk, ukuran, posisi, atau suara |

### Aturan praktis kode
| Area | Aturan |
|---|---|
| Struktur | Landmark (`header`, `nav`, `main`, `footer`), heading berurutan, satu `h1` per halaman, bahasa halaman ditetapkan |
| Nama dan peran | Setiap kontrol punya nama yang dapat diakses (label, `aria-label` bila perlu) dan peran benar; tombol ikon diberi nama |
| Form | `label` terhubung, error dikaitkan ke field, ringkasan error mudah dijangkau, `autocomplete` yang sesuai |
| Keyboard | Semua bisa dicapai dan dioperasikan dengan Tab, Enter, Spasi, Esc, panah sesuai pola widget; tanpa jebakan fokus |
| Fokus dinamis | Pindahkan fokus dengan sengaja saat membuka modal atau berpindah rute, kembalikan saat ditutup |
| Pengumuman | Perubahan status dinamis (simpan berhasil, error) diumumkan lewat region live yang sesuai |
| Gambar | Teks alternatif bermakna; gambar dekoratif dikosongkan |
| Tabel | Header sel yang dikaitkan; jangan memakai tabel untuk tata letak |
| Widget kustom | Ikuti pola WAI-ARIA Authoring Practices atau pakai pustaka komponen teruji; jangan membuat dropdown, tab, atau dialog sendiri tanpa perilaku keyboard lengkap |
| Media | Teks ganti (caption) untuk video, transkrip untuk audio |

### Kriteria baru di WCAG 2.2 yang sering terlewat
| Kriteria (ringkas) | Dampak praktis |
|---|---|
| Fokus tidak tertutup | Elemen yang fokus tidak boleh sepenuhnya tertutup konten lengkap lain (mis. header lengket) |
| Ukuran target minimum | Target interaktif minimal 24x24 px CSS atau punya jarak cukup (pengecualian: inline dalam teks, kontrol setara, ditentukan browser, esensial) |
| Gerakan menyeret | Setiap aksi seret punya alternatif satu klik atau ketuk |
| Bantuan konsisten | Tautan bantuan atau kontak ditempatkan konsisten antar halaman |
| Entri ulang dihindari | Jangan meminta pengguna mengisi ulang data yang sudah diberikan dalam alur yang sama |
| Autentikasi aksesibel | Login tidak boleh bergantung pada tes kognitif (mengingat atau menyalin kode manual) tanpa alternatif; izinkan paste dan pengelola kata sandi |

Catatan: kriteria Parsing 4.1.1 dihapus dari 2.2.

### Pengujian
| Cara | Mencakup | Frekuensi |
|---|---|---|
| Lint dan tes otomatis di CI | Atribut hilang, kontras terdeteksi, label, peran | Setiap perubahan |
| Keyboard saja | Urutan fokus, jebakan, fungsi, indikator fokus | Setiap fitur baru |
| Pembaca layar (satu kombinasi OS dan pembaca layar utama sasaran) | Nama, peran, pengumuman, urutan baca | Alur kritis tiap rilis |
| Zoom 200 persen dan teks diperbesar | Reflow, potong teks | Setiap layout baru |
| Mode kontras tinggi dan preferensi gerak | Penampilan dan gerak | Berkala |
| Peninjauan manual pakar atau pengguna dengan disabilitas | Hal yang tak tertangkap mesin | Sebelum rilis besar |

### Pelaporan temuan
Beri tiap temuan: kriteria yang terdampak, tingkat (blocker bila menghalangi tugas inti), lokasi, langkah reproduksi, usulan perbaikan. Masuk ke defect workflow biasa ([[Defect management untuk QA Lead (workflow triage data improvement)]]).

**Kapan jangan**: jangan menambah ARIA berlebihan di atas elemen yang sudah semantik (ARIA yang salah lebih buruk dari tanpa ARIA); jangan menyatakan "patuh WCAG" hanya dari skor alat otomatis.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| Target Size (Minimum) 2.5.8: AA, 24x24 px CSS atau jarak, ada pengecualian | cocok (kalimat dilengkapi opsi jarak dan pengecualian) | https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/ |
| Focus Not Obscured (Minimum) 2.4.11: AA, tidak boleh tertutup sepenuhnya | cocok | https://www.w3.org/TR/WCAG22/#focus-not-obscured-minimum |
| Dragging Movements 2.5.7 (AA), Consistent Help 3.2.6 (A), Redundant Entry 3.3.7 (A), Accessible Authentication (Minimum) 3.3.8 (AA) dan isinya | cocok | https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/ |
| 4.1.1 Parsing dihapus di WCAG 2.2 | cocok | https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/ |
| Kontras teks 4,5:1, teks besar 3:1 (18 pt atau 14 pt tebal), 1.4.3 AA | cocok (definisi teks besar ditambahkan) | https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html |
| Kontras komponen UI, objek grafis, indikator fokus 3:1 (1.4.11 AA) | cocok | https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html |
| Batas kedip: tidak lebih dari tiga kali per detik (2.3.1, level A) | cocok (angka ditambahkan) | https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html |
| Reflow 1.4.10 AA: 320 px CSS tanpa gulir dua arah, pengecualian tabel dan peta | cocok (angka ditambahkan) | https://www.w3.org/WAI/WCAG22/Understanding/reflow.html |
| Teks bisa diperbesar 200 persen (1.4.4 AA) | cocok | https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html |
| Preferensi kurangi gerak (prefers-reduced-motion) dan perilakunya | cocok | https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion |
| Satu h1 per halaman, heading berurutan, pola ARIA APG | tak terverifikasi (praktik umum, bukan syarat tegas WCAG) | - |

## Verifikasi (2026-11-05)
Klaim yang dikutip dicek ke dokumentasi resmi atau sumber sekunder yang konsisten. Isi praktik umum dalam catatan ditulis dari praktik umum, bukan dikutip dari standar.
- WCAG 2.2 (W3C Recommendation 5 Oktober 2023): https://www.w3.org/TR/2023/REC-WCAG22-20231005/
