# Referensi: regulasi, standar, dan best practice

Halaman ini berisi regulasi, standar, dan kerangka best practice yang dirujuk skillset. Cara kerja per bidang ada di [RINGKASAN-SKILLSET.md](RINGKASAN-SKILLSET.md).

**Per 6 November 2026.** Status regulasi mengikuti tanggal verifikasi di hub masing-masing (kebanyakan 30 Oktober 2026). Aturan BI dan OJK berubah cepat, jadi cek ulang sebelum dipakai.

> Ini ringkasan untuk perancang sistem, **bukan nasihat hukum atau kepatuhan**. Status "patuh" atau "tidak patuh" ditetapkan pejabat kepatuhan dan hukum.

---

## Urutan prioritas

Berlaku untuk semua bidang:

1. **Regulasi wajib dan utama** (kewajiban hukum).
2. **Standar** seperti ISO, sebagai nilai tambah dan daya saing pasar.
3. **Best practice** seperti ITIL 4, sebagai nice to have.

Tingkat bawah tidak boleh mengorbankan tingkat atas. Urutan ini masih usulan bawaan kit dan belum dikonfirmasi berlaku di luar ITSM.

---

## Regulasi

### Status sekilas

| Peraturan | Status ringkas | Catatan |
|---|---|---|
| Kategori izin PJP 1, 2, 3 (PBI 23/6/2021) | Digantikan sejak 31 Maret 2026 | Diganti paket aktivitas oleh PBI 10/2025 dan PADG 32/2025. Sisanya berlaku (Pasal 184 PBI 10/2025) |
| PADG 29/2026, 30/2026, 32/2026 | Berlaku akhir September 2026 | Cek ulang sebelum dipakai |
| PADK 1/2026 (TI bank) | Berlaku 1 Maret 2026 | Menggantikan SEOJK 21/2017 |
| UU 4/2026 (perubahan UU P2SK) | Berlaku 17 Juni 2026 | Dampak ke TI dan konsumen belum terkonfirmasi |
| UU PDP | Berlaku penuh | Perpres Lembaga PDP belum terbit |
| PP 33/2026 (PDP) | **Belum terverifikasi** | Dilaporkan berlaku 16 Januari 2027, dari sumber sekunder. Jangan dikutip sebagai fakta |
| UU ITE perubahan kedua | Berlaku | Pidana akses ilegal dan intersepsi dialihkan ke KUHP sejak 2 Januari 2026 |
| PP 71/2019, Permenkominfo 5/2020 dan 20/2016 | Berlaku | |
| POJK 11/2022 dan SEOJK 29/2022 (siber bank) | Berlaku | Tidak ada POJK siber tersendiri |

### Bank Indonesia untuk PJP

- Istilah "kategori izin 1, 2, 3" sudah diganti **paket aktivitas PJP**: 1 (1A, 1B), 2, dan 3. Klasifikasi PSPS, PSPK, dan PSPU diganti **PSP utama** dan **selain PSP utama**.
- PBI 23/6/2021 tidak dicabut tegas. Sisanya berlaku sepanjang tidak bertentangan dengan PBI 10/2025.
- Tidak semua kewajiban berlaku bagi semua paket. Modal, beban kepatuhan teknis, produk khusus (e-money, kartu, LKD), dan batas Bank Umum atau BPR untuk paket 3 berbeda.
- Untuk membangun sistem: KKS, SNAP, APU-PPT, dan perlindungan konsumen.
- **Celah:** PDF standar teknis SNAP dan PADG 23/15/2021 belum dibuka. SNAP dibaca dari portal developer ASPI.
- Mulai dari perbandingan PJP kategori 1, 2, dan 3, lalu catatan paket, lalu induknya.

### OJK, perbankan

- Semua POJK, SEOJK, dan PADK di sini mengikat **bank umum**. PJP non-bank terkena **melalui bank**, sebagai vendor atau mitra, lewat kontrak, audit, dan pelaporan kejadian kritis. Bila PJP adalah bank, terkena langsung.
- Kewajiban siber bank ada di POJK 11/2022 Bab V dan SEOJK 29/2022. Tidak ditemukan POJK siber tersendiri.
- TI bank: PADK 1/2026 berlaku 1 Maret 2026 dan menggantikan SEOJK 21/2017.
- UU 4/2026 mengubah UU P2SK. Dampaknya ke TI dan konsumen belum terkonfirmasi.
- **Belum terverifikasi:** satu panduan OJK untuk bank umum (resiliensi digital, tata kelola AI, media sosial).

### PDP, ITE, PSTE

- UU PDP berlaku penuh. Perpres Lembaga PDP belum terbit.
- **PP 33/2026 belum terverifikasi.** Teks primernya tidak ditemukan di BPK, Setneg, maupun Komdigi. Nomor pasalnya hanya dari sumber sekunder.
- UU ITE perubahan kedua berlaku. PP 71/2019, Permenkominfo 5/2020, dan Permenkominfo 20/2016 berlaku.
- Gambaran lintas aturan ada di ringkasan kewajiban PDP, ITE, dan PSTE untuk perancang sistem keuangan.

### Pemetaan regulasi

- Mulai dari pohon keputusan: regulasi mana yang berlaku untuk sistem, lalu apa implikasinya pada desain, kontrol, dan operasi.
- Mutu pemetaan sama dengan mutu catatan regulasinya. Klaim dari catatan `verified: belum` atau `source: asumsi` ditandai "(belum terverifikasi)".
- Padanan ke ISO 27001, ITIL 4, dan arsitektur adalah **analisis tematik buatan, bukan klaim kepatuhan**.
- Bila dua regulasi tampak bertentangan, keduanya ditampilkan berdampingan. Tanda: perlu keputusan compliance atau legal.

---

## Standar dan kerangka

| Kerangka | Dipakai di | Catatan |
|---|---|---|
| ISO/IEC 27001:2022 (klausul 4 sampai 10, Annex A) | Keamanan informasi | Ringkasan dengan kata sendiri, belum dicocokkan teks resmi berlisensi. Sertifikasi merujuk dokumen resmi |
| Standar keluarga ISO (27701, 22301, 20000-1) dan PCI DSS | Pemilihan standar | Ringkasan saja |
| ITIL 4 | ITSM, operasi | Panduan praktik |
| ISO/IEC 20000-1 | ITSM | Standar yang bisa diaudit |
| COBIT 2019, TOGAF | Tata kelola | Tata kelola dan manajemen dibedakan, jangan dicampur |
| ISO 31000 | Manajemen risiko | Proses umum untuk asesmen risiko keamanan informasi |
| DAMA-DMBOK | Tata kelola data | Pemilik, klasifikasi, kualitas, dan retensi sebelum analitik |
| Privacy by design, RoPA, DPIA | Privasi | Ketentuan regulasi PDP dipetakan di bagian regulasi |
| Standar audit internal global, ITAF, ISO 19011 | IT audit | Berganti edisi antara 2024 dan 2026. Catat edisi dan tanggal akses. Sebagian belum terverifikasi |
| ISTQB CTAL-TM v3.0, CTFL v4.0.1 | QA Lead | Sumber dari skill QA Lead. **Belum dicocokkan ke silabus resmi** |
| PMBOK | Manajemen proyek | Charter, WBS, risiko, perubahan, pelaporan |
| BABOK v3 | Analisis bisnis | Dari tujuan bisnis ke kebutuhan dan acceptance criteria |
| OWASP, TLS, RFC, pola messaging | Backend | Dengan kata sendiri. Klaim spesifik dicek ke sumber resmi pada 3 November 2026 |
| WCAG 2.2, Core Web Vitals, heuristik kegunaan | Frontend | Angka dan kriteria kunci dicek ke sumber resmi pada 3 November 2026 |
| Dokumentasi resmi tiap engine database | DBA | Klaim per engine dicek pada 3 November 2026. Tetap verifikasi ke versi yang dipakai |
| Secure SDLC | Rekayasa sistem | Keamanan dalam siklus pengembangan |
| Dokumentasi resmi platform Git dan alat | Git | Dicek pada 3 November 2026. Fitur platform berubah |
| Standar teknis perangkat dan platform tayang | Video dan animasi | Dicek pada 3 November 2026. Spesifikasi berubah cepat |
| Kebijakan platform iklan (Google, Meta, TikTok) | Digital marketing | Berubah sering. Cek dokumentasi resmi terbaru sebelum menetapkan taktik |

---

## Catatan verifikasi

- Klaim spesifik di backend, DBA, Git, frontend, digital marketing, dan video dicek ke sumber resmi pada 3 November 2026, dan jejak verifikasinya ada di tiap catatan anggota.
- Beberapa catatan standar masih `verified: belum` atau belum dicocokkan teks resmi berlisensi. Lihat catatan hub masing-masing.
- Untuk audit atau sertifikasi, rujuk dokumen resmi, bukan ringkasan ini.
