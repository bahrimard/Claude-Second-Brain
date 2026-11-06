---
node_id: std-iso-keluarga-terkait
node_para: resource
title: Keluarga standar ISO dan PCI DSS terkait
type: standard
status: aktif
source: rekomendasi
updated: 2026-11-04
summary: Peran dan waktu pakai ISO 27002, 27005, 27017/27018, 27701, 22301, 20000-1, 31000, dan PCI DSS, plus tabel butuh apa lalu standar mana.
part_of: [ISO 27001]
relates: [ISO 27001 2022 ringkasan ISMS, Manajemen risiko berbasis ISO 31000, Privacy by design RoPA dan DPIA, ISO-IEC 20000-1 dan pemetaan ke ITIL serta 27001, BCP dan DR (BIA RTO-RPO strategi latihan)]
verified: 2026-11-06
---
## Inti
- ISO 27001 jarang berdiri sendiri; standar lain mengisi **cara** (27002), **metode risiko** (27005, 31000), **cloud** (27017, 27018), **privasi** (27701), **kesinambungan** (22301), dan **layanan TI** (20000-1).
- Yang **bisa disertifikasi**: 27001, 27701 (edisi 2025 berdiri sendiri, tidak lagi ekstensi 27001; lihat tabel), 22301, 20000-1. Yang **panduan saja**: 27002, 27005, 27017, 27018, 31000.
- **PCI DSS bukan standar ISO**; ia standar industri kartu pembayaran, relevan bila organisasi menyimpan, memproses, atau mentransmisi data kartu. Versi terkini dan masa transisi PERLU DIVERIFIKASI.
- Aturan praktis: **pilih mulai dari kebutuhan bisnis atau kontrak**, bukan dari daftar standar.
- Anti-pattern: sertifikasi banyak standar sekaligus tanpa sistem manajemen terintegrasi; hasilnya audit ganda dan dokumen berulang.

## Detail
### Peran tiap standar
| Standar | Peran | Disertifikasi | Kapan dipakai |
|---|---|---|---|
| ISO/IEC 27002 | Panduan penerapan kontrol Annex A | Tidak | Merancang kontrol, menulis prosedur, menjawab "bagaimana" |
| ISO/IEC 27005 | Panduan manajemen risiko keamanan informasi | Tidak | Menyusun metodologi risiko untuk klausul 6.1.2 |
| ISO/IEC 27017 | Kontrol keamanan layanan cloud (penyedia dan pelanggan) | Tidak | Memakai atau menyediakan layanan cloud |
| ISO/IEC 27018 | Perlindungan PII di cloud publik | Tidak | Memproses data pribadi di cloud |
| ISO/IEC 27701 | Sistem manajemen informasi privasi (PIMS). Edisi 2025 (dirilis 14 Okt 2025) **berdiri sendiri**, tidak lagi perluasan 27001/27002 seperti edisi 2019; transisi sertifikat 2019 ke 2025 belum ada aturan tertulis di sumber yang dibaca (tanyakan badan sertifikasi) | Ya | Perlu bukti tata kelola privasi terstruktur |
| ISO 22301 | Sistem manajemen kesinambungan bisnis | Ya | Perlu BCMS formal, bukan hanya DR teknis |
| ISO/IEC 20000-1 | Sistem manajemen layanan TI | Ya | Penyedia layanan TI dengan komitmen SLA, lihat [[ISO-IEC 20000-1 dan pemetaan ke ITIL serta 27001]] |
| ISO 31000 | Prinsip dan kerangka manajemen risiko umum | Tidak | Risiko enterprise, bukan hanya TI |
| PCI DSS | Persyaratan keamanan data kartu | Validasi lewat asesor atau pengisian mandiri sesuai level | Data kartu pembayaran |

### Butuh apa lalu standar mana
| Kebutuhan | Standar utama | Pendukung | Catatan terkait |
|---|---|---|---|
| Bukti tata kelola keamanan informasi | 27001 | 27002 | [[ISO 27001 2022 ringkasan ISMS]] |
| Metode asesmen risiko yang bisa diaudit | 27005 | 31000 | [[Manajemen risiko berbasis ISO 31000]] |
| Pemakaian atau penyediaan cloud | 27017 | 27018, 27001 | Pembagian tanggung jawab penyedia dan pelanggan |
| Perlindungan data pribadi, DPIA | 27701 | 27018 | [[Privacy by design RoPA dan DPIA]] |
| Ketahanan operasional dan pemulihan | 22301 | 27001 (kontrol kesinambungan) | [[BCP dan DR (BIA RTO-RPO strategi latihan)]] |
| Layanan TI dengan SLA terkelola | 20000-1 | ITIL 4 | [[ISO-IEC 20000-1 dan pemetaan ke ITIL serta 27001]] |
| Pemrosesan data kartu | PCI DSS | 27001 sebagai payung | Cakupan lingkungan data kartu harus dipersempit |

### Panduan keputusan
- **Mulai dari 27001 + 27002** sebagai fondasi; tambahkan satu standar lain hanya bila ada pemicu (kontrak, regulasi, permintaan mitra).
- **27701** masuk akal setelah program privasi (RoPA, DPIA, hak subjek) berjalan. Sejak edisi 2025 ia bisa diterapkan tanpa 27001, tetapi sistem manajemen yang sudah ada tetap memudahkan integrasi dan menekan duplikasi.
- **22301 lawan DR teknis**: DR hanyalah satu bagian (pemulihan sistem); 22301 mencakup analisis dampak bisnis, strategi, dan uji lintas fungsi. Kontrol kesinambungan di 27001 sudah menuntut kesiapan TIK, tetapi bukan BCMS penuh.
- **PCI DSS lawan 27001**: PCI DSS spesifik dan preskriptif untuk lingkungan data kartu; 27001 berbasis risiko dan lebih luas. Keduanya saling melengkapi, bukan saling menggantikan.
- **Trade-off**: tiap sertifikasi menambah biaya audit, beban bukti, dan siklus pemeliharaan. Integrasikan sistem manajemen (satu kebijakan, satu program audit internal, satu tinjauan manajemen) untuk menekan duplikasi.

### Anti-pattern
- Menyebut "sesuai ISO" tanpa menyebut standar, edisi, dan ruang lingkup.
- Menyamakan kepatuhan 27017 dengan sertifikasi (27017 panduan; sertifikat terkait biasanya dinyatakan sebagai perluasan atas 27001, perlu verifikasi skema lembaga sertifikasi).
- Mengabaikan regulasi yang berlaku karena sudah memegang sertifikat.

Ringkasan dari pengetahuan umum, belum dicocokkan ke teks resmi berlisensi. Rujuk dokumen resmi untuk audit atau sertifikasi. Khusus 27701: rilis 14 Oktober 2025, berdiri sendiri, dan menggantikan edisi 2019 dibaca pada 2026-11-04 dari dua halaman DNV (badan sertifikasi; sumber sekunder, halaman iso.org 403); tanggal penarikan edisi 2019 dan masa transisi tidak tertulis di sana.

## Verifikasi (2026-11-05): belum
Koreksi versi (2026-11-06): ISO/IEC 27017:2015 sudah withdrawn dan diganti ISO/IEC 27017:2026. ISO/IEC 27018:2019 sudah withdrawn dan diganti ISO/IEC 27018:2025 (edisi 3).

## Verifikasi (2026-11-06)
Kriteria: setiap standar yang dikutip dicek ke sumber resmi atau katalog. Isi praktik umum dalam catatan ditulis dari praktik umum.
- ISO/IEC 27017:2026 (edisi aktif; ISO/IEC 27017:2015 sudah withdrawn): https://www.iso.org/standard/43757.html (halaman 2015 menunjuk ke edisi 2026)
- ISO/IEC 27018:2025 (edisi 3, menggantikan 2019; ISO/IEC 27018:2019 sudah withdrawn): https://www.iso.org/standard/76559.html
- ISO/IEC 27005:2022 (EN ISO/IEC 27005:2024 sebagai adopsi): https://www.evs.ee/en/evs-en-iso-iec-27005-2024
- ISO/IEC 20000-1:2018: https://www.iso.org/standard/70636.html
- ISO 22301:2019/Amd 1:2024 (status Current): https://www.iso.org/standard/88412.html
- ISO/IEC 27701:2025: https://www.iso.org/standard/27701
- ISO 31000:2018: https://scc-ccn.ca/standardsdb/standards/8164398
- PCI DSS v4.0.1 (11 Juni 2024): https://secureframe.com/blog/pci-dss-4.0.1
