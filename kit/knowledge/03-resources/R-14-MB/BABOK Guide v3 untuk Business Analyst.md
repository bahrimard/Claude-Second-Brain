---
node_id: std-babok
node_para: resource
title: BABOK Guide v3 untuk Business Analyst
type: standard
status: aktif
source: rekomendasi
updated: 2026-10-29
summary: Ringkasan BABOK Guide v3: enam konsep inti, enam knowledge area, teknik yang paling sering dipakai, dan pembagian hasil kerja Business Analyst; bukan pengganti teks resmi.
part_of: [Manajemen proyek dan analisis bisnis]
relates: [Analisis kebutuhan dari bisnis ke spesifikasi, PMBOK untuk Project Manager, Skenario uji - normal anomaly dan abnormal flow, Quality Attribute Scenario dan utility tree]
verified: belum
---
## Inti
- BABOK adalah **kumpulan praktik analisis bisnis**, bukan prosedur baku. Business Analyst (BA) memilih teknik sesuai konteks.
- **Model konsep inti (BACCM)**: change, need, solution, stakeholder, value, context. Setiap keputusan analisis harus bisa dijelaskan lewat enam konsep ini.
- **Enam knowledge area**: Business Analysis Planning and Monitoring; Elicitation and Collaboration; Requirements Life Cycle Management; Strategy Analysis; Requirements Analysis and Design Definition; Solution Evaluation.
- Knowledge area **bukan fase berurutan**; BA berpindah di antaranya secara iteratif.
- Hasil utama BA: **kebutuhan yang disetujui, dapat diuji, dan terlacak**, plus rekomendasi solusi dan evaluasi nilai setelah rilis.
- Teknik inti yang hampir selalu dipakai: wawancara, workshop, observasi, prototyping, process modeling, use case, user story, acceptance criteria, prioritasi MoSCoW.

## Detail
### Konsep inti dalam bahasa kerja
| Konsep | Pertanyaan praktis |
|---|---|
| Change | Apa yang berubah dari kondisi sekarang? |
| Need | Masalah atau peluang apa yang dipecahkan? |
| Solution | Cara spesifik memenuhi need (bukan satu-satunya) |
| Stakeholder | Siapa terdampak atau menentukan? |
| Value | Manfaat terukur bagi siapa? |
| Context | Batasan: regulasi, organisasi, teknologi, anggaran |

### Knowledge area dan hasilnya
| Area | Isi utama | Hasil tipikal |
|---|---|---|
| Planning and Monitoring | Pendekatan BA, tata kelola, informasi, kinerja BA | Rencana BA, rencana pelibatan pemangku kepentingan |
| Elicitation and Collaboration | Menyiapkan, melakukan, mengonfirmasi hasil elisitasi | Catatan elisitasi terkonfirmasi |
| Requirements Life Cycle Management | Keterlacakan, pemeliharaan, prioritas, perubahan, persetujuan | Matriks keterlacakan, kebutuhan disetujui |
| Strategy Analysis | Kondisi saat ini, kondisi target, risiko, strategi perubahan | Business case, strategi perubahan |
| Requirements Analysis and Design Definition | Spesifikasi, model, verifikasi, validasi, opsi desain | Model kebutuhan, opsi solusi |
| Solution Evaluation | Ukur kinerja solusi, analisis keterbatasan, rekomendasi | Laporan evaluasi nilai |

### Teknik yang sering dipakai
| Teknik | Cocok untuk | Hindari bila |
|---|---|---|
| Wawancara | Kebutuhan mendalam, topik sensitif | Pemangku kepentingan terlalu banyak |
| Workshop | Menyelaraskan banyak pihak, memutus konflik | Peserta tanpa wewenang memutus |
| Observasi | Proses nyata berbeda dari SOP | Pekerjaan sangat rahasia tanpa izin |
| Prototyping | Antarmuka dan alur belum jelas | Tekanan menganggap prototipe sebagai produk jadi |
| Process modeling | Alur lintas peran, titik serah | Alur trivial |
| Use case, user story | Interaksi aktor-sistem, backlog agile | Kebutuhan non-fungsional murni |
| Acceptance criteria | Kriteria penerimaan terukur | Ditulis setelah pengembangan selesai |
| MoSCoW | Menetapkan batas rilis (must, should, could, won't) | Semua butir ditandai Must |

### Siapa menghasilkan apa
| Peran | Menghasilkan | Menyetujui |
|---|---|---|
| Business Analyst | Kebutuhan, model, keterlacakan, rekomendasi | Tidak menyetujui sendiri |
| Pemilik produk atau bisnis | Prioritas dan persetujuan | Kebutuhan dan lingkup |
| Arsitek | Opsi desain dan keputusan teknis | Desain solusi |
| QA | Skenario uji dari acceptance criteria | Kesiapan uji |
| Project Manager | Rencana dan kendali perubahan | Kendali perubahan sesuai wewenang |

### Anti-pattern
- BA sebagai pencatat pesanan: menulis solusi sebelum memahami need.
- Kebutuhan tidak punya pemilik atau tidak terlacak ke tujuan bisnis.
- Menyamakan user story dengan kebutuhan lengkap (non-fungsional hilang).
- Menyamakan validasi dengan verifikasi; lihat [[Glosarium istilah yang mirip tapi beda]].

Langkah praktis lengkap ada di [[Analisis kebutuhan dari bisnis ke spesifikasi]].

Ringkasan dari pengetahuan umum, belum dicocokkan ke teks resmi berlisensi. Rujuk dokumen resmi untuk audit atau sertifikasi.

## Verifikasi (2026-11-05): belum
Enam knowledge area sudah cocok dengan sumber, dan tanggal rilis 15 April 2015 juga cocok. Nama lengkap keenam area dan enam konsep inti belum dicek ke teks IIBA.
Status `verified` tetap belum sampai alasan ini tertutup.

## Verifikasi (2026-11-06): pembaruan
Pembaruan (2026-11-06): IIBA resmi menyebut 6 knowledge area. Nama lengkap diambil dari sumber sekunder dan belum dikonfirmasi dari teks resmi IIBA.

## Verifikasi (2026-11-06): pembaruan lanjutan
Pembaruan (2026-11-06): jumlah knowledge area dicocokkan ke halaman IIBA. Keenam nama didukung sumber sekunder, tetapi teks resmi IIBA tidak memuat nama-namanya. `verified` tetap belum.

Didukung:
- Jumlah enam knowledge area: halaman IIBA BABOK (https://www.iiba.org/career-resources/a-business-analysis-professionals-foundation-for-success/babok/) menyatakan "The BABOK Guide defines six knowledge areas".
- Keenam nama dan urutannya (Planning and Monitoring; Elicitation and Collaboration; Requirements Life Cycle Management; Strategy Analysis; Requirements Analysis and Design Definition; Solution Evaluation): bahan studi IIBA chapter Ottawa-Outaouais, Bab 7 dan 8 (https://ottawa-outaouais.iiba.org/sites/ottawa-outaouais/files/2023-24%20Content/Study%20Group/Study%20Group%20Session%2020240326%20Ch%208.pdf). Sumber ini berstatus sekunder, bukan BABOK itu sendiri.
- Satu ringkasan pencarian mencantumkan "Implementation" sebagai pengganti Solution Evaluation. Ditolak karena bertentangan dengan sumber lain.

Belum terbukti:
- Nama keenam knowledge area dari teks resmi IIBA: halaman IIBA tidak menyebut nama.
- Enam konsep inti (BACCM: change, need, solution, stakeholder, value, context): disebut sumber sekunder (https://www.batimes.com/?p=6150; https://businessanalyst.techcanvass.com/what-is-baccm-model/). Halaman IIBA hanya menyebut "concept model".
- Tanggal rilis 15 April 2015: tidak terkonfirmasi di pencarian ini. Satu slide menyebut 30 September 2016 sebagai tanggal efektif, bukan rilis. Klaim verifikasi 2026-11-05 belum diulang di sini dan perlu dicek ulang ke IIBA.
- Teknik, peran, dan anti-pattern: praktik umum, sesuai label "pengetahuan umum" di catatan.

## Verifikasi (2026-11-06): pembaruan lanjutan (3)
Pembaruan (2026-11-06): halaman IIBA BABOK menyebut enam knowledge area, tetapi tidak mendaftar nama dan tidak menyebut BACCM. Halaman IIBA knowledgehub untuk bab 7 (Requirements Analysis and Design Definition) dan bab 8 (Solution Evaluation) cocok dengan nama di catatan, tetapi hanya dari judul hasil pencarian; halaman bab 8 yang dibuka mengarah ke login dan tidak diikuti. Nama Planning and Monitoring, Elicitation and Collaboration, Requirements Life Cycle Management, dan Strategy Analysis belum dicocokkan ke halaman IIBA. PDF BABOK resmi tidak ditemukan. `verified` tetap belum.

| Klaim | Hasil | Sumber |
|---|---|---|
| Enam knowledge area | cocok (halaman IIBA menyatakan "defines six knowledge areas") | https://www.iiba.org/career-resources/a-business-analysis-professionals-foundation-for-success/babok/ |
| Nama bab 7 dan 8 (Requirements Analysis and Design Definition; Solution Evaluation) | cocok dari judul hasil pencarian IIBA knowledgehub | https://www.iiba.org/knowledgehub/business-analysis-body-of-knowledge-babok-guide/7-requirements-analysis-and-design-definition/ ; https://www.iiba.org/knowledgehub/business-analysis-body-of-knowledge-babok-guide/8-solution-evaluation/ |
| Enam konsep inti BACCM (change, need, solution, stakeholder, value, context) | belum terbukti dari IIBA: BACCM tidak disebut; kata-kata itu hanya muncul dalam kalimat definisi | https://www.iiba.org/career-resources/a-business-analysis-professionals-foundation-for-success/babok/ |
| Tanggal rilis BABOK v3 (15 April 2015) | belum terbukti: halaman IIBA hanya menautkan errata tanpa tanggal | https://www.iiba.org/career-resources/a-business-analysis-professionals-foundation-for-success/babok/ |

## Status (2026-11-06)
Dilewati atas permintaan pemilik. Tetap `verified: belum` dan tidak dihapus: catatan ini masih dirujuk 2 catatan lain, jadi belum ada dasar penghapusan (aturan H24 mensyaratkan tidak ada keterkaitan sama sekali). Penghapusan hanya dilakukan setelah pemilik mengonfirmasi secara eksplisit.
