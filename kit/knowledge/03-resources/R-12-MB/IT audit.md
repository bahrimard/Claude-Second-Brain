---
node_id: hub-it-audit
node_para: resource
title: Hub IT Auditor dan audit teknologi informasi
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-06
summary: Pintu masuk peran IT Auditor: kerangka standar, perencanaan berbasis risiko, bukti dan sampling, ITGC, kontrol aplikasi dan data, audit domain, pihak ketiga dan SOC, temuan dan pelaporan. Metode, bukan opini audit.
hub: ya
relates: [IT compliance, QA Lead dan manajemen pengujian, ISO 27001, Tata kelola risiko data dan privasi, IT Service Management, Operasi dan perbaikan berkelanjutan, Regulasi perbankan OJK, Pemetaan regulasi ke standar dan metode, Manajemen proyek dan analisis bisnis, Manajemen risiko berbasis ISO 31000]
---
## Inti
- **Auditor TI bertanya**: kriteria apa yang berlaku, bukti apa yang cukup, dan selisihnya apa.
- **Opini dan rating milik auditor berwenang.** Asisten hanya menyajikan metode dan templat, tanpa menyatakan "efektif" tanpa bukti dan penugasan.
- **Tiga pengikat**: kriteria (tanpa kriteria tidak ada temuan), risiko (usaha sebanding risiko), dan bukti (relevan, andal, cukup, dapat diulang).
- **Auditor tidak merancang atau menjalankan kontrol yang diauditnya** ([[IT compliance]], [[QA Lead dan manajemen pengujian]]).
- Bila bukti belum ada, tulis "belum dapat disimpulkan", bukan menebak.
- **Standar sering berganti edisi** (2024 sampai 2026): catat edisi dan tanggal akses ([[Audit TI - kerangka standar independensi dan kriteria]]).
- Sumber: ringkasan dengan kata sendiri; sebagian **belum terverifikasi**.

## Detail
### Router: tugas lawan catatan
| Butuh | Baca |
|---|---|
| Assurance lawan konsultasi, tiga lini, independensi, piagam audit, etika, peta standar (GIAS, ITAF, COBIT, ISO 19011), jenis audit TI, kriteria dan lingkup | [[Audit TI - kerangka standar independensi dan kriteria]] |
| Semesta audit, penilaian risiko rencana tahunan, scoping, program audit, entry meeting, walkthrough, RCM, materialitas, perubahan lingkup | [[Audit TI - perencanaan berbasis risiko scoping walkthrough dan RCM]] |
| Jenis dan keandalan bukti, prosedur (inquiry sampai analitik data), sampling, populasi lengkap dan akurat (IPE), kertas kerja, penyimpanan bukti | [[Audit TI - bukti prosedur sampling dan kertas kerja]] |
| Akses, perubahan, operasi TI, pengembangan sistem; uji desain lawan efektivitas operasi; kegagalan umum; dampak pada kontrol aplikasi | [[Audit TI - IT General Controls (akses perubahan operasi pengembangan)]] |
| Kontrol aplikasi (input, proses, output, interface), laporan dan IPE, kontrol otomatis, analitik data, integritas data | [[Audit TI - kontrol aplikasi keandalan data dan laporan EUC analitik data]] |
| Audit infrastruktur, cloud, siber, jaringan, basis data, proyek TI, kelangsungan usaha | [[Audit TI - program audit ringkas per domain]] |
| Pihak ketiga, penyedia layanan, laporan SOC dan penggunaannya, subservice, CUEC | [[Audit TI - pihak ketiga dan alih daya laporan SOC dan ISAE 3402]] |
| Merumuskan temuan (kondisi, kriteria, sebab, dampak), rating, laporan, tindak lanjut | [[Audit TI - temuan peringkat risiko laporan dan tindak lanjut]] |
| Audit TI di bank, penunjuk ke regulasi perbankan dan sistem pembayaran | [[Audit TI bank dan penyelenggara sistem pembayaran - penunjuk regulasi]] |

### Alur satu penugasan audit TI
| Tahap | Hasil | Catatan |
|---|---|---|
| 1. Posisi dan mandat | Penugasan masuk rencana tahunan; piagam dan independensi jelas | [[Audit TI - kerangka standar independensi dan kriteria]] |
| 2. Rencana tahunan berbasis risiko | Penugasan dipilih dari semesta audit berdasarkan risiko | [[Audit TI - perencanaan berbasis risiko scoping walkthrough dan RCM]] |
| 3. Perencanaan penugasan | Tujuan, lingkup, kriteria, sumber daya, jadwal; notifikasi dan entry meeting | [[Audit TI - perencanaan berbasis risiko scoping walkthrough dan RCM]] |
| 4. Pemahaman proses | Walkthrough, RCM, risiko dan kontrol kunci, program audit disetujui | [[Audit TI - perencanaan berbasis risiko scoping walkthrough dan RCM]] |
| 5. Pengujian | Uji desain dan efektivitas operasi: ITGC, kontrol aplikasi, domain, pihak ketiga | [[Audit TI - IT General Controls (akses perubahan operasi pengembangan)]], [[Audit TI - kontrol aplikasi keandalan data dan laporan EUC analitik data]], [[Audit TI - program audit ringkas per domain]], [[Audit TI - pihak ketiga dan alih daya laporan SOC dan ISAE 3402]] |
| 6. Bukti dan kertas kerja | Bukti relevan, andal, cukup; kertas kerja dapat diulang dan ditinjau | [[Audit TI - bukti prosedur sampling dan kertas kerja]] |
| 7. Evaluasi dan temuan | Selisih kriteria lawan kondisi, sebab, dampak, rekomendasi | [[Audit TI - temuan peringkat risiko laporan dan tindak lanjut]] |
| 8. Pelaporan dan tindak lanjut | Laporan akhir, tanggapan manajemen, pemantauan tindak lanjut | [[Audit TI - temuan peringkat risiko laporan dan tindak lanjut]] |

Tahap berulang: lingkup bisa berubah saat bukti muncul, tetapi perubahan dicatat dan disetujui pihak berwenang, bukan diam-diam.

### Prinsip lintas catatan
1. **Kriteria dulu.** Kebijakan internal, regulasi, kontrak, atau kerangka praktik terbaik yang disepakati; bila kriteria tidak memadai, sepakati dulu dengan manajemen. Temuan adalah selisih kriteria lawan kondisi.
2. **Bukti harus relevan, andal, cukup.** Bukti yang diperoleh langsung, dari sumber independen, dan dikuatkan silang lebih andal daripada pengakuan lisan.
3. **Populasi dulu, baru sampel.** Sampel dari populasi yang belum terbukti lengkap dan akurat tidak menjamin apa pun.
4. **Uji desain dan efektivitas operasi adalah dua hal berbeda.** Kontrol yang dirancang baik tetapi tidak dijalankan tetap temuan, begitu pula sebaliknya.
5. **ITGC adalah fondasi.** Kontrol aplikasi otomatis hanya bisa diandalkan bila ITGC yang melindunginya dapat diandalkan.
6. **Kertas kerja harus dapat diulang** oleh auditor lain yang berpengetahuan dan menghasilkan kesimpulan yang sama.
7. **Kerahasiaan bukti.** Bukti audit sering memuat data sensitif: minimalkan, samarkan, dan batasi akses; tidak ada secret atau PII di catatan atau contoh.
8. **Jangan mengutip regulasi dari ingatan.** Pasal dan angka regulasi Indonesia hanya dari catatan regulasi yang `verified` berupa tanggal ([[Regulasi perbankan OJK]], [[Regulasi Bank Indonesia untuk PJP]], [[Regulasi PDP ITE dan PSTE]]).
9. **Kesimpulan menunggu bukti.** Bila bukti kurang, tulis batasan lingkup dan eskalasikan, jangan menyatakan hasil.

### Batas peran
| Peran | Pertanyaan utama | Yang tidak dilakukan peran lain |
|---|---|---|
| **Auditor TI (lini ketiga)** | Apakah kontrol dan proses memenuhi kriteria, menurut bukti? | Tidak merancang, memiliki, atau menjalankan kontrol yang diaudit |
| Pemilik kontrol, tim TI dan bisnis (lini pertama) | Bagaimana kontrol dirancang dan dijalankan sehari-hari? | Tidak menilai dirinya sendiri secara independen |
| Compliance dan manajemen risiko ([[IT compliance]], lini kedua) | Apakah kewajiban dipetakan, dipantau, dan dilaporkan? | Memantau dan menantang lini pertama, bukan assurance independen |
| QA Lead ([[QA Lead dan manajemen pengujian]]) | Apakah kualitas produk cukup untuk keputusan rilis? | Keputusan kualitas proyek, bukan audit TI independen |
| Keamanan informasi ([[ISO 27001]]) | Bagaimana sistem manajemen keamanan dijalankan? | Merancang dan menjalankan kontrol keamanan; auditor memberi assurance atasnya |
| Konsultan atau penasihat | Bagaimana memperbaiki? | Nasihat berbeda dari assurance dan punya aturan independensi sendiri |

### Anti-pattern
Memberi opini "sudah efektif" dari wawancara saja; sampel diambil dari laporan yang tidak diuji kelengkapannya; auditor ikut merancang kontrol lalu mengauditnya; mengutip pasal regulasi dari ingatan; temuan tanpa kriteria; kertas kerja berisi data pribadi mentah tanpa kebutuhan; lingkup berubah tanpa persetujuan; mencampur temuan audit dengan keputusan rilis.

### Kapan jangan
- Butuh keputusan rilis atau tolok ukur kualitas proyek: [[QA Lead dan manajemen pengujian]].
- Butuh memetakan dan memantau kewajiban regulasi: [[IT compliance]] dan [[Pemetaan regulasi ke standar dan metode]].
- Butuh merancang kontrol atau arsitektur: hub arsitektur dan rekayasa, bukan audit.
- Butuh nasihat hukum atau opini audit resmi: pihak berwenang (auditor berlisensi, penasihat hukum).

Catatan ini rujukan metode, bukan opini audit atau nasihat hukum.

## Verifikasi (2026-11-05): belum
Rujukan ISO 19011 (edisi 2026) belum pasti, sama seperti catatan kerangka standar independensi. Perlu cek ulang di iso.org.
Status `verified` tetap belum sampai alasan ini tertutup.

## Verifikasi (2026-11-06)
Kriteria: setiap standar yang dikutip dicek ke sumber resmi atau sumber sekunder yang konsisten. Isi praktik umum dalam catatan ditulis dari praktik umum, bukan dikutip dari standar.
- ISO 19011:2026 (Edition 4, terbit Mei 2026; ISO 19011:2018 sudah withdrawn): https://www.iso.org/standard/19011
- IIA Global Internal Audit Standards (efektif 9 Januari 2025): https://www.theiia.org/en/content/communications/press-releases/2025/january/the-iia-celebrates-the-effective-date-of-the-global-internal-audit-standards/
- ISACA ITAF 5 (dirilis 26 Februari 2026): https://www.isaca.org/about-us/newsroom/press-releases/2026/isaca-launches-future-ready-it-audit-framework-update-to-strengthen-digital-trust
- COBIT 2019 (ISACA) - sumber sekunder: https://www.helpnetsecurity.com/2018/11/14/isaca-cobit-2019-framework/
- ISAE 3402 (IAASB, 2009): https://www.ifac.org/system/files/publications/files/basis-for-conclusions-isae.pdf
- ISO/IEC 27001:2022: https://www.kiwa.com/en/news/changes--to-isoiec-270012022/
- ISO 31000:2018: https://scc-ccn.ca/standardsdb/standards/8164398
