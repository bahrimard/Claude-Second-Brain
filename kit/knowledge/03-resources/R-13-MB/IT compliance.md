---
node_id: hub-it-compliance
node_para: resource
title: Hub IT compliance (metode kepatuhan TI)
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-06
summary: Pintu masuk metode kepatuhan TI: program, register kewajiban, kerangka kontrol, kebijakan, bukti, pihak ketiga, privasi, standar industri, pemeriksaan regulator. Metode, bukan isi regulasi atau putusan patuh.
hub: ya
relates: [IT audit, Pemetaan regulasi ke standar dan metode, Tata kelola risiko data dan privasi, ISO 27001, IT Service Management, Operasi dan perbaikan berkelanjutan, QA Lead dan manajemen pengujian, Regulasi PDP ITE dan PSTE, Regulasi perbankan OJK, Regulasi Bank Indonesia untuk PJP, Manajemen risiko berbasis ISO 31000, Privacy by design RoPA dan DPIA]
---
## Inti
- **Kepatuhan TI adalah lini kedua**: memberi keahlian dan tantangan kepada pemilik kontrol; audit ([[IT audit]]) independen.
- **Rantai dasarnya: kewajiban, kebijakan, kontrol, bukti.**
- **Status patuh atau tidak** ditetapkan pejabat kepatuhan dan hukum, bukan catatan ini.
- **Isi regulasi** dari catatan yang `verified` berupa tanggal: [[Regulasi perbankan OJK]], [[Regulasi Bank Indonesia untuk PJP]], [[Regulasi PDP ITE dan PSTE]], [[Pemetaan regulasi ke standar dan metode]].
- **Uji sekali, patuhi banyak**: satu kontrol, satu pemilik, satu bukti ([[IT compliance - kerangka kontrol terpadu dan pemetaan]]).
- **Bukti sebagai produk sampingan operasi** ([[Bukti kepatuhan kesiapan audit dan continuous compliance]]).
- Standar berlisensi dirangkum dengan kata sendiri; teks resmi dirujuk.

## Detail
### Router: tugas lawan catatan
| Tugas | Baca |
|---|---|
| Membangun atau menilai program kepatuhan: peran, piagam, penilaian risiko, pemantauan, pelaporan, pelanggaran, ukuran keberhasilan | [[IT compliance - program kepatuhan TI]] |
| Mengelola daftar kewajiban, memantau perubahan regulasi, analisis dampak, tafsir dan konfirmasi ke regulator | [[IT compliance - register kewajiban dan perubahan regulasi]] |
| Menyatukan kontrol lintas ISO 27001, COBIT, NIST CSF, PCI DSS, SOC 2, dan regulasi; matriks pemetaan; kematangan | [[IT compliance - kerangka kontrol terpadu dan pemetaan]] |
| Menyusun, menyetujui, meninjau, dan menarik kebijakan dan prosedur; pengecualian; atestasi | [[IT compliance - kebijakan dan prosedur]] |
| Mengumpulkan bukti, pengujian kontrol berkelanjutan, kesiapan pemeriksaan | [[Bukti kepatuhan kesiapan audit dan continuous compliance]] |
| Risiko vendor, outsourcing, cloud, rantai pasok; due diligence dan pemantauan pihak ketiga | [[Manajemen risiko pihak ketiga dan alih daya TI]] |
| Privasi dan pelindungan data di operasi: inventaris pemrosesan, hak subjek, insiden data | [[Operasionalisasi kepatuhan pelindungan data pribadi]] |
| Standar industri pembayaran dan keamanan (PCI DSS, SOC 2, dan kawan-kawan): cakupan dan cara menyiapkan | [[Standar industri yang sering diminta - PCI DSS SOC 2 NIST CSF ISO 27701 ISO 22301]] |
| Menyiapkan diri dan tim untuk pemeriksaan regulator (OJK, BI): penunjuk dan alur tanpa mengulang regulasi | [[Penunjuk - pemeriksaan laporan berkala dan komunikasi dengan regulator]] |
| Regulasi apa yang berlaku untuk entitas dan layanan ini | [[Pohon keputusan regulasi yang berlaku untuk sistem]] |
| Kewajiban yang tumpang tindih antar-regulasi | [[Matriks kewajiban lintas regulasi BI OJK PDP]] |
| Checklist pertanyaan kepatuhan saat merancang sistem baru | [[Checklist kepatuhan perancangan sistem baru]] |
| Kerangka audit TI (lini ketiga) | [[IT audit]] |

### Alur siklus kepatuhan
| Langkah | Hasil | Catatan |
|---|---|---|
| 1. Identifikasi kewajiban | Register kewajiban: sumber, pemilik, status | [[IT compliance - register kewajiban dan perubahan regulasi]]; penentuan regulasi berlaku di [[Pohon keputusan regulasi yang berlaku untuk sistem]] |
| 2. Petakan ke kontrol | Kontrol terpadu dengan satu pemilik; matriks ke kerangka | [[IT compliance - kerangka kontrol terpadu dan pemetaan]]; kebijakan dan prosedur di [[IT compliance - kebijakan dan prosedur]] |
| 3. Jalankan | Kontrol beroperasi di proses harian; bukti tercipta | Lini pertama; vendor dan data pribadi di [[Manajemen risiko pihak ketiga dan alih daya TI]] dan [[Operasionalisasi kepatuhan pelindungan data pribadi]] |
| 4. Uji | Pengujian kontrol terjadwal berbasis risiko | [[IT compliance - program kepatuhan TI]], [[Bukti kepatuhan kesiapan audit dan continuous compliance]] |
| 5. Laporkan | Laporan ke manajemen dan komite; pelaporan ke regulator sesuai keputusan kepatuhan dan hukum | Ukuran keberhasilan dan pemeriksaan: [[Penunjuk - pemeriksaan laporan berkala dan komunikasi dengan regulator]] |
| 6. Perbaiki | Tindakan korektif, pengecualian berbatas waktu, pembaruan register | Kembali ke langkah 1 saat regulasi atau layanan berubah |

### Prinsip lintas catatan
1. **Tiga peran, bukan satu**: pemilik kontrol (lini 1), kepatuhan (lini 2), audit (lini 3). Jangan mencampur; satu orang yang menulis, menguji, dan menyatakan lulus bukan pengujian.
2. **Bukti mendahului klaim.** "Sudah patuh" tanpa bukti hanyalah opini; bukti tanpa kaitan ke kewajiban hanyalah arsip.
3. **Berbasis risiko.** Usaha pengujian dan frekuensi sebanding dampak dan kemungkinan ([[Manajemen risiko berbasis ISO 31000]]).
4. **Satu sumber kebenaran**: register kewajiban dan kerangka kontrol dipelihara di satu tempat; spreadsheet tandingan tidak dibuat.
5. **Pengecualian bukan jalan pintas**: berbatas waktu, ada pemilik, ada kontrol kompensasi, dan masuk register.
6. **Tafsir dicatat**: pertanyaan, dasar, pendapat hukum, keputusan, tanggal. Benturan antar-regulasi diputuskan kepatuhan dan hukum, bukan tim teknis.
7. **Verified atau ditandai.** Regulasi yang belum `verified` ditandai "belum terverifikasi" di register; jangan dijadikan syarat keras.
8. **Pantau perubahan secara sengaja**: horizon scanning terjadwal, bukan menunggu surat teguran.
9. **Tidak ada secret atau data pribadi di catatan dan contoh**; bukti disimpan di repositori terkendali, bukan di catatan ini.

### Batas peran
| Pihak | Memutuskan | Tidak memutuskan |
|---|---|---|
| Pemilik kontrol (lini 1) | Cara menjalankan kontrol, penerapan perbaikan | Status patuh bagi dirinya sendiri |
| Fungsi kepatuhan (lini 2) | Pemantauan, pengujian, saran, eskalasi | Menggantikan tanggung jawab lini 1; menyatakan hasil audit |
| Pejabat kepatuhan dan hukum | Status patuh atau tidak patuh, tafsir, pelaporan dan komunikasi ke regulator | Desain teknis kontrol |
| Audit internal (lini 3) | Opini independen atas tata kelola, risiko, dan kontrol | Mengambil keputusan manajemen termasuk kepatuhan |
| Asisten (catatan ini) | Menyajikan metode, pertanyaan, templat, daftar periksa | Menyatakan "patuh" atau "tidak patuh"; memberi nasihat hukum |

### Anti-pattern lintas hub
Mengklaim "patuh" dari checklist; mengutip pasal dari ingatan; satu spreadsheet kontrol per kerangka tanpa pemetaan; kepatuhan menjadi tempat parkir semua temuan sampai penyelesaiannya tidak dimiliki siapa pun; mengumpulkan bukti hanya saat audit; membiarkan pengecualian kedaluwarsa tanpa tinjauan.

### Kapan jangan memakai hub ini
Untuk memutuskan tafsir hukum atau sanksi (kerjakan lewat hukum dan kepatuhan); untuk mengetahui isi kewajiban regulasi tertentu (buka catatan regulasi `verified`-nya); untuk audit independen (pakai [[IT audit]]); untuk kontrol keamanan teknis (pakai [[ISO 27001]] dan [[Backend engineering]]).

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| Model tiga lini IIA (2020): peran lini kedua menyediakan keahlian, dukungan, pemantauan, dan tantangan terkait risiko, dapat difokuskan pada kepatuhan, kontrol, keamanan informasi, atau mutu; tanggung jawab mengelola risiko tetap di lini pertama | cocok untuk versi 2020; versi itu kini digantikan pernyataan posisi IIA Juli 2026, belum dicek ke versi baru | https://www.theiia.org/globalassets/documents/resources/the-iias-three-lines-model-an-update-of-the-three-lines-of-defense-july-2020/three-lines-model-updated-english.pdf |
| Lini ketiga (audit internal) memberi asurans dan saran independen dan objektif, akuntabel ke badan tata kelola; lini kedua tidak sepenuhnya independen dari manajemen | cocok | sumber yang sama |
| ISO 37301:2021 adalah standar persyaratan sistem manajemen kepatuhan (terbit 13 April 2021), menggantikan pedoman ISO 19600:2014 | cocok | https://committee.iso.org/files/live/sites/tc309/files/FAQ%2037301/ISO%2037301%20FAQs,%20May%202022.pdf |
| ISO 37301 meminta identifikasi kewajiban kepatuhan dan penilaian risiko kepatuhan, pelatihan, pelaporan dan pemantauan, evaluasi kinerja, dan tindakan korektif | cocok | sumber yang sama |
| Akses: 2026-11-03. Halaman produk iso.org untuk ISO 37301 dan halaman iso.org lain menolak akses (403); pembacaan memakai FAQ resmi komite ISO/TC 309 | catatan | https://www.iso.org/standard/75080.html |

*Hub ini adalah rujukan metode, bukan nasihat hukum atau pernyataan kepatuhan.*

## Verifikasi (2026-11-05): belum
Masih mengutip SOC 2 dan ISO 22301 yang belum pasti. Rujukan ISO 19600:2014 sudah withdrawn dan diganti ISO 37301:2021, sehingga perlu diperbarui.
Status `verified` tetap belum sampai alasan ini tertutup.

## Verifikasi (2026-11-06)
Kriteria: setiap standar yang dikutip dicek ke sumber resmi atau sumber sekunder yang konsisten. Isi praktik umum dalam catatan ditulis dari praktik umum, bukan dikutip dari standar.
- ISO 37301:2021 (menggantikan ISO 19600:2014): https://committee.iso.org/sites/tc309/home/projects/published/iso-37301-compliance-management.html
- AICPA, 2017 Trust Services Criteria (revised points of focus 2022) - dikutip dari pernyataan AICPA: https://www.aicpa-cima.com/resources/download/2017-trust-services-criteria-with-revised-points-of-focus-2022
- ISO 22301:2019/Amd 1:2024 (status Current): https://www.iso.org/standard/88412.html
- NIST CSF 2.0 (NIST CSWP 29, 26 Februari 2024): https://csrc.nist.gov/pubs/cswp/29/the-nist-cybersecurity-framework-csf-20/final
- COBIT 2019 (ISACA) - sumber sekunder: https://www.helpnetsecurity.com/2018/11/14/isaca-cobit-2019-framework/
- PCI DSS v4.0.1 (11 Juni 2024): https://secureframe.com/blog/pci-dss-4.0.1
- ISO/IEC 27001:2022: https://www.kiwa.com/en/news/changes--to-isoiec-270012022/
- ISO/IEC 27701:2025: https://www.iso.org/standard/27701
