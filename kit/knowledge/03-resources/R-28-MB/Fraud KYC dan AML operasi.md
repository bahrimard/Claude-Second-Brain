---
node_id: hub-fraud-kyc-aml
node_para: resource
title: Hub fraud, KYC, dan AML operasi
type: method
status: aktif
source: rekomendasi
updated: 2026-11-04
verified: 2026-11-05
summary: Pintu masuk operasi fraud, KYC, dan AML: onboarding, risiko, pemantauan, penyaringan, alert dan pelaporan, scam dan mule, tata kelola, desain sistem. Gerbang wajib sebelum rilis.
hub: ya
relates: [Payment dan ledger engineering, Payment - kontrol fraud risiko dan limit transaksi, UU 8 Tahun 2010 pencegahan dan pemberantasan TPPU, POJK 8 Tahun 2023 program APU PPT dan PPPSPM di sektor jasa keuangan, PBI 10 2024 penerapan APU PPT dan PPPSPM, Regulasi Bank Indonesia untuk PJP, Regulasi perbankan OJK, Matriks kewajiban lintas regulasi BI OJK PDP, Operasionalisasi kepatuhan pelindungan data pribadi, Privacy by design RoPA dan DPIA, Manajemen risiko berbasis ISO 31000, IT audit, IT compliance, Backend engineering, KYC - onboarding CDD EDD dan pemilik manfaat, AML - kerangka FATF dan standar internasional (penunjuk), AML - penilaian risiko dan pendekatan berbasis risiko, AML - pemantauan transaksi dan penyaringan sanksi DTTOT, AML - penanganan alert investigasi dan pelaporan transaksi mencurigakan, Fraud - scam akun mule dan pengambilalihan akun pola dan respons, Fraud - strategi anti fraud dan kerangka regulasi, Fraud dan AML - tata kelola program KPI dan pengujian, Fraud dan AML - desain sistem dan data]
---
## Inti
- **KYC, AML, dan fraud satu rangkaian kontrol dengan tiga tujuan**: KYC dan AML memenuhi kewajiban regulasi; anti fraud melindungi dari kerugian. Pemilik dan ukurannya berbeda.
- **Berbasis risiko**: pemeriksaan mengikuti risiko nasabah, produk, kanal, dan geografi ([[AML - penilaian risiko dan pendekatan berbasis risiko]]).
- **"Melapor" dan "menolak atau menerima" diputuskan manusia berwenang** (pejabat APU-PPT, kepatuhan); sistem menyajikan bukti dan menyimpan alasan.
- **Kerahasiaan pelaporan (anti tipping-off) dirancang sejak awal.**
- **Setiap aturan, skor, dan ambang diuji dan diukur**, lalu ditinjau berkala.
- **Kewajiban hukum dibaca dari catatan regulasi `verified`**, bukan ingatan; hub ini tidak menyatakan kepatuhan.
- **Gerbang di bawah wajib terjawab sebelum rilis** fitur onboarding, pemantauan, penyaringan, atau pelaporan.

## Detail
### Router: tugas lawan catatan
| Tugas | Baca |
|---|---|
| Merancang alur onboarding, e-KYC, CDD sederhana dan EDD, pemilik manfaat, PEP, re-KYC, penolakan dan penutupan hubungan | [[KYC - onboarding CDD EDD dan pemilik manfaat]] |
| Memahami FATF, rekomendasi yang relevan, evaluasi bersama, panduan industri | [[AML - kerangka FATF dan standar internasional (penunjuk)]] |
| Menyusun penilaian risiko perusahaan dan nasabah, skor, tingkatan, tinjauan | [[AML - penilaian risiko dan pendekatan berbasis risiko]] |
| Skenario pemantauan transaksi, ambang, tuning, penyaringan sanksi dan DTTOT, pencocokan nama, pembekuan | [[AML - pemantauan transaksi dan penyaringan sanksi DTTOT]] |
| Triase alert, investigasi, keputusan melapor, laporan ke PPATK, tipping-off, retensi | [[AML - penanganan alert investigasi dan pelaporan transaksi mencurigakan]] |
| Scam dan penipuan yang diotorisasi korban, akun penampung (mule), pengambilalihan akun, respons dan pemulihan dana | [[Fraud - scam akun mule dan pengambilalihan akun pola dan respons]] |
| Jenis fraud pembayaran, limit, velocity, aturan lawan skor, step-up | [[Payment - kontrol fraud risiko dan limit transaksi]] |
| Strategi anti fraud dan kerangka regulasinya | [[Fraud - strategi anti fraud dan kerangka regulasi]] |
| Tiga lini, peran, KPI dan KRI, pelatihan, pengujian independen, pelaporan ke direksi | [[Fraud dan AML - tata kelola program KPI dan pengujian]] |
| Arsitektur, model data, manajemen kasus, retensi lawan hak subjek data, jejak audit | [[Fraud dan AML - desain sistem dan data]] |
| Kewajiban hukum APU-PPT | [[UU 8 Tahun 2010 pencegahan dan pemberantasan TPPU]], [[POJK 8 Tahun 2023 program APU PPT dan PPPSPM di sektor jasa keuangan]], [[PBI 10 2024 penerapan APU PPT dan PPPSPM]] (PJP non-bank) |
| Peta regulasi PJP dan perbankan | [[Regulasi Bank Indonesia untuk PJP]], [[Regulasi perbankan OJK]], [[Matriks kewajiban lintas regulasi BI OJK PDP]] |
| Data pribadi dalam KYC, retensi, DPIA | [[Operasionalisasi kepatuhan pelindungan data pribadi]], [[Privacy by design RoPA dan DPIA]] |
| Dampak ke ledger, sengketa, rekonsiliasi | [[Payment dan ledger engineering]] |

### Alur kerja dari pendaftaran sampai pelaporan
1. **Onboarding**: identifikasi, verifikasi, penyaringan, peringkat risiko, keputusan (terima, tolak, eskalasi). Bukti verifikasi disimpan.
2. **Pemantauan berkelanjutan**: transaksi dan perilaku dipantau sesuai risiko; daftar sanksi diperbarui dan nasabah disaring ulang.
3. **Alert**: dipilah, diselidiki, diputuskan, dan alasan dicatat, termasuk keputusan tidak melapor.
4. **Pelaporan dan tindak lanjut**: laporan ke otoritas oleh pejabat berwenang; tindakan terhadap hubungan (batasi, tinjau, tutup) tanpa membocorkan laporan.
5. **Pembelajaran**: hasil kasus mengubah aturan, penilaian risiko, dan pelatihan; ukuran dilaporkan ke direksi.

### Gerbang sebelum rilis (wajib terjawab)
Jawaban "tidak berlaku" harus beralasan. Yang belum terjawab dicatat sebagai risiko terbuka dengan pemilik dan tanggal.

| Gerbang | Pertanyaan wajib | Bukti yang diminta |
|---|---|---|
| **Kewajiban hukum** | Kewajiban yang berlaku untuk jenis penyelenggara kita (bank di bawah OJK atau PJP non-bank di bawah BI) dibaca dari catatan regulasi, bukan ingatan? Pejabat kepatuhan menyetujui interpretasinya? | Rujukan catatan regulasi, persetujuan kepatuhan |
| **Keputusan manusia** | Penolakan, pelaporan, pembekuan, dan penutupan akun diputuskan orang berwenang dengan alasan tercatat? Mesin hanya menyarankan atau menunda? | Alur persetujuan, contoh kasus |
| **Kerahasiaan** | Pesan ke nasabah, layar dukungan, dan log tidak membocorkan laporan atau status penyelidikan? Akses data kasus dibatasi dan tercatat? | Tes antarmuka, daftar peran, jejak akses |
| **Data** | Data identitas dan bukti disimpan terenkripsi dengan retensi dan penghapusan yang jelas, dengan tarik antara retensi AML dan hak subjek data diputuskan legal? H15 terjawab? | Jawaban H15, kebijakan retensi, keputusan legal |
| **Kualitas aturan** | Aturan atau skor baru diuji di bayangan? Presisi, false positive, dan dampak ke nasabah sah diukur? Perubahan lewat persetujuan dan versi? | Hasil bayangan, catatan perubahan |
| **Penyaringan** | Sumber daftar, frekuensi pembaruan, penanganan nama yang cocok sebagian, dan jalur pembekuan tanpa penundaan jelas dan diuji? | Prosedur, tes pencocokan, bukti pembaruan |
| **Kecukupan operasi** | Antrean alert punya pemilik, umur maksimum, dan eskalasi? Kapasitas tim cukup untuk volume? Ada alarm bila antrean menumpuk? | Dasbor antrean, runbook |
| **Pengujian independen** | Ada penilaian independen berkala atas program (audit internal atau pihak ketiga)? Temuan dilacak sampai tuntas? | Laporan uji, daftar temuan |

### Batas
- Pembagian hub: regulasi dan perizinan di [[Regulasi Bank Indonesia untuk PJP]] dan [[Regulasi perbankan OJK]]; arsitektur dan keamanan backend di [[Backend engineering]]; ledger dan alur uang di [[Payment dan ledger engineering]]; audit dan kepatuhan TI di [[IT audit]] dan [[IT compliance]].
- Catatan di sini rujukan metode dan desain, bukan nasihat hukum, bukan pernyataan kepatuhan, dan bukan panduan menghindari kontrol. Tipologi dijelaskan pada tingkat publikasi otoritas.
- Contoh dan ambang di catatan anggota ilustratif; nilai regulasi dibaca dari catatan regulasi yang terverifikasi.

### Jejak verifikasi (2026-11-04)
| Klaim | Hasil | Sumber |
|---|---|---|
| Alur kerja, gerbang, dan prinsip lintas catatan | praktik umum, bukan klaim sumber | (praktik program kepatuhan dan anti fraud umum) |
| Isi regulasi APU-PPT dan PJP tidak diulang di hub ini | tak terverifikasi di hub ini (hanya ditunjuk) | baca catatan regulasi yang ditunjuk router |
| Klaim spesifik FATF, DTTOT, pelaporan, anti fraud | lihat Jejak verifikasi di catatan anggota | (sembilan catatan anggota) |

## Verifikasi (2026-11-05)
Klaim yang dikutip dicek ke sumber resmi atau catatan regulasi yang sudah terverifikasi. Isi praktik umum dalam catatan ditulis dari praktik umum, bukan dikutip dari standar.
- ISO 31000:2018: https://scc-ccn.ca/standardsdb/standards/8164398
- POJK 8/2023, UU 8/2010, POJK 17/2023, POJK 21/2023, POJK 44/2024 (catatan kit, status verified 2026-10-30 atau 2026-11-02): catatan di 03-resources/R-23-MB dan R-24-MB
