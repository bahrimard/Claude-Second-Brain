---
node_id: std-pmbok
node_para: resource
title: PMBOK untuk Project Manager
type: standard
status: aktif
source: rekomendasi
updated: 2026-10-29
summary: Ringkasan PMBOK edisi 6 dan 7 untuk Project Manager, cara memakainya secara praktis, rumus earned value, dan peringatan bahwa edisi terbaru harus diverifikasi ke PMI sebelum dikutip.
part_of: [Manajemen proyek dan analisis bisnis]
relates: [Manajemen risiko berbasis ISO 31000, BABOK Guide v3 untuk Business Analyst, Analisis kebutuhan dari bisnis ke spesifikasi]
verified: belum
---
## Inti
- PMBOK adalah **panduan pengetahuan, bukan metodologi wajib**: kamus dan daftar periksa, disesuaikan (tailoring) dengan ukuran dan risiko proyek.
- **Edisi 6**: 5 process group x 10 knowledge area (integrasi, lingkup, jadwal, biaya, kualitas, sumber daya, komunikasi, risiko, pengadaan, pemangku kepentingan). **Edisi 7**: berbasis prinsip dan 8 performance domain, berorientasi hasil dan nilai.
- **Edisi terbaru (kemungkinan edisi 8) PERLU DIVERIFIKASI ke PMI** sebelum dikutip; isi, struktur, dan tahun terbit belum dicocokkan.
- Dokumen minimum: charter, stakeholder register, WBS, jadwal, risk register, RACI, change control, laporan status.
- **Prediktif** untuk lingkup stabil dan kontrak tetap, **agile** untuk lingkup tidak pasti, **hybrid** untuk campuran.
- Earned value hanya berguna bila baseline biaya dan jadwal ada dan progres diukur dengan aturan yang disepakati di awal.

## Detail
### Edisi 6 dan 7 secara singkat
| Aspek | Edisi 6 | Edisi 7 |
|---|---|---|
| Struktur | Proses (input, alat, output) dalam 5 group x 10 area | Prinsip dan performance domain |
| Fokus | Mengikuti proses | Menyampaikan hasil dan nilai |
| Pendekatan | Condong prediktif, agile dibahas di panduan terpisah | Netral: prediktif, adaptif, hybrid |
| Domain edisi 7 | - | Stakeholder, tim, pendekatan pengembangan dan siklus hidup, perencanaan, pekerjaan proyek, penyampaian, pengukuran, ketidakpastian |

Edisi 7 memuat sekitar dua belas prinsip (perlu verifikasi jumlah dan rumusan) dan menekankan tailoring.

### Cara memakai praktis
| Artefak | Fungsi | Kapan wajib |
|---|---|---|
| Charter | Otorisasi, tujuan, batas, sponsor; lihat `_templates/proyek.md` | Selalu, sebelum dana dipakai |
| Stakeholder register | Siapa, kepentingan, pengaruh, strategi libatkan | Selalu |
| WBS | Pecah lingkup sampai paket kerja yang bisa diestimasi dan diberi pemilik | Proyek prediktif atau hybrid |
| Jadwal | Urutan, dependensi, jalur kritis, milestone | Selalu, versi ringkas untuk agile (roadmap) |
| Risk register | Risiko, pemilik, respons; metode di [[Manajemen risiko berbasis ISO 31000]] | Selalu, ditinjau berkala |
| RACI | Satu A (accountable) per keputusan atau deliverable | Bila lebih dari satu tim terlibat |
| Change control | Perubahan lingkup, jadwal, biaya melalui persetujuan tercatat | Setelah baseline ditetapkan |
| Laporan status | Progres, risiko, isu, keputusan yang diminta | Ritme tetap (contoh: mingguan) |

### Earned value (rumus)
PV = nilai terencana, EV = nilai pekerjaan yang selesai, AC = biaya aktual, BAC = anggaran total.
- CV = EV - AC; SV = EV - PV.
- CPI = EV / AC; SPI = EV / PV (di bawah 1 = lebih mahal atau lebih lambat dari rencana).
- EAC = BAC / CPI (bila tren biaya berlanjut); ETC = EAC - AC; VAC = BAC - EAC.
- TCPI = (BAC - EV) / (BAC - AC), efisiensi biaya yang dibutuhkan untuk selesai sesuai BAC.
- Contoh (angka ilustrasi): BAC 1.000, EV 400, AC 500, PV 450 menghasilkan CPI 0,8, SPI sekitar 0,89, EAC 1.250.

### Memilih pendekatan
| Kondisi | Pilihan |
|---|---|
| Lingkup jelas, kontrak harga tetap, regulasi ketat pada artefak | Prediktif |
| Kebutuhan berubah, nilai diuji per rilis | Agile |
| Fondasi tetap (jaringan, lisensi, migrasi data) plus fitur berubah | Hybrid |

### Anti-pattern
- Menerapkan semua proses PMBOK pada proyek kecil (birokrasi tanpa nilai).
- Charter tanpa kriteria sukses terukur.
- Earned value tanpa baseline atau dengan persentase selesai berdasarkan perasaan.
- Perubahan lingkup masuk lewat chat tanpa change control.
- Mengutip nomor edisi atau jumlah proses tanpa mengecek edisi yang berlaku.

Ringkasan dari pengetahuan umum, belum dicocokkan ke teks resmi berlisensi. Rujuk dokumen resmi untuk audit atau sertifikasi.

## Verifikasi (2026-11-05): belum
PMBOK edisi 7 (2021) sudah cocok: 12 prinsip dan 8 domain kinerja. Edisi 6 dan rumus earned value belum dicek ke dokumen aslinya.
Status `verified` tetap belum sampai alasan ini tertutup.

## Verifikasi (2026-11-06): pembaruan
Pembaruan (2026-11-06): PMBOK edisi 6 ada (terbit 2017, sebagian katalog mencatat 2018). Halaman PMI tidak bisa dibuka. Rumus earned value belum dicek ke dokumen resmi.

## Verifikasi (2026-11-06): pembaruan lanjutan
Pembaruan (2026-11-06): keberadaan PMBOK edisi 8 kini terkonfirmasi, sehingga baris "kemungkinan edisi 8" pada bagian Inti sudah terjawab sebagian. Halaman PMI tetap tidak terbuka (403), jadi struktur edisi 6 dan rumus EV hanya didukung sumber sekunder. `verified` tetap belum.

Didukung:
- PMBOK Guide Eighth Edition terbit November 2025 dan cetak Januari 2026. Sumber: ringkasan pencarian merujuk halaman PMI dan toko buku PMI (https://pmi.bookstore.ipgbook.com/project-management-body-of-knowledge----pmbok----guide---eighth-edition-products-9781628258295.php). Tanggal antarsumber berbeda: PMI mencantumkan November 2025, penjual Januari 2026.
- Edisi 8 disusun sekitar enam prinsip inti dan tujuh domain kinerja, dengan cakupan AI, PMO, dan pengadaan (sumber sekunder dan halaman regional PMI). Jumlah ini berbeda dari edisi 7 (12 prinsip, 8 domain); pembaruan 2026-11-05 untuk edisi 7 tetap berlaku.
- Edisi 6 (September 2017): lima kelompok proses dan sepuluh area pengetahuan. Konsisten di beberapa sumber sekunder (https://visual-paradigm.com/guide/pmbok/pmbok-6-10-knowledge-areas-and-49-processes/). Jumlah proses berbeda antarsumber (49 atau 47). Catatan tidak menyebut jumlah proses, jadi tepat.
- Rumus earned value (CPI, SPI, CV, SV, EAC = BAC/CPI, ETC, VAC, TCPI) konsisten di beberapa sumber sekunder (https://resources.rework.com/libraries/project-management/earned-value-management). Contoh angka di catatan sudah dihitung ulang dan benar: CPI 0,8; SPI sekitar 0,89; EAC 1.250.
- Catatan: TCPI di catatan memakai varian berbasis BAC. Sumber juga menyebut varian berbasis EAC, yaitu (BAC - EV) / (EAC - AC). Varian ini bisa ditambahkan sebagai keterangan.

Belum terbukti:
- Struktur edisi 6 dan rumus EV dari dokumen PMI primer.
- Nama dan jumlah prinsip serta domain edisi 8 dari dokumen PMI primer. Halaman "about" PMI menjawab 403.
- Jumlah dua belas prinsip edisi 7 (catatan sendiri meminta verifikasi ulang).

## Verifikasi (2026-11-06): pembaruan lanjutan (3)
Pembaruan (2026-11-06): halaman PMI yang memuat PMBOK (pmi.org/pmbok-guide dan pmi.org/pmbok-guide-standards/foundational/pmbok) menjawab 403 dan tidak dapat dibuka. Ringkasan pencarian yang merujuk halaman PMI menyebut edisi 8 terbit November 2025, enam prinsip, dan tujuh domain kinerja; nama domain hanya dari situs pihak ketiga. Struktur edisi 6, rumus EV, dan jumlah prinsip edisi 7 belum dicek ke PMI. `verified` tetap belum.

| Klaim | Hasil | Sumber |
|---|---|---|
| PMBOK Guide edisi 8 terbit November 2025 | belum dibuka langsung: ringkasan hasil pencarian merujuk halaman PMI | https://www.pmi.org/standards/pmbok/about (hasil pencarian) |
| Edisi 8: enam prinsip dan tujuh domain kinerja | sebagian: jumlah prinsip sesuai ringkasan pencarian; nama domain tidak dari PMI | https://www.pmi.org/standards/pmbok/about (hasil pencarian) |
| Halaman PMI yang memuat PMBOK | gagal dibuka (403) | https://www.pmi.org/pmbok-guide |

## Status (2026-11-06)
Dilewati atas permintaan pemilik. Tetap `verified: belum` dan tidak dihapus: catatan ini masih dirujuk 2 catatan lain, jadi belum ada dasar penghapusan (aturan H24 mensyaratkan tidak ada keterkaitan sama sekali). Penghapusan hanya dilakukan setelah pemilik mengonfirmasi secara eksplisit.
