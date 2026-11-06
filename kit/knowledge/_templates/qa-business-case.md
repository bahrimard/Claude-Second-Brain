# Business Case Testing — [Proyek / Inisiatif]

> Berbasis CTAL-TM §3.2 (cost of quality dan cost-benefit). Semua angka harus berasal dari data
> organisasi. Jika belum ada, tulis `TBD` dan rencana pengumpulan data. Angka contoh silabus
> (USD 180/500/200/4.000) hanyalah ilustrasi, bukan fakta untuk proyek ini.

**Penyusun:** · **Tanggal:** · **Pengambil keputusan:**

## 1. Konteks dan masalah
Apa yang dipertaruhkan? Bukti: insiden produksi, biaya kegagalan, keluhan pelanggan, kewajiban regulasi.

## 2. Opsi yang dibandingkan
| Opsi | Deskripsi | Catatan |
|---|---|---|
| A. Tanpa / minimal testing | | Baseline "tidak melakukan" |
| B. Rencana yang diusulkan | | Berbasis risiko |
| C. Alternatif (lebih sedikit / lebih banyak) | | |

## 3. Biaya per opsi
| Komponen | Opsi A | Opsi B | Opsi C | Dasar estimasi |
|---|---|---|---|---|
| Defect prevention (pelatihan, review dini, komunikasi) | | | | |
| Appraisal (static & dynamic testing, review) | | | | |
| Tool/otomasi (non-recurring & recurring, opportunity cost) | | | | |
| Environment / data / infrastruktur | | | | |

## 4. Cost of quality (rata-rata per defect, dari data historis)
| Kategori | Nilai | Sumber data |
|---|---|---|
| Prevention | | |
| Appraisal | | |
| Internal failure | | |
| External failure | | |
| **Average savings per defect** = External − (Appraisal + Internal) | | (hitung: `python3 knowledge/qa_calc.py coq …`) |

Perkiraan jumlah defect: sebelum rilis ___ · setelah rilis ___ (per opsi, beserta asumsi).

## 5. Manfaat
**Kuantitatif:** defect ditemukan/dicegah sebelum rilis × savings per defect; penghematan eksekusi
dari otomasi; penurunan risk level; informasi status proyek/produk.
**Kualitatif:** reputasi kualitas, rilis lebih terprediksi, kepercayaan, perlindungan liabilitas,
kepatuhan, penurunan risiko kehilangan misi/nyawa (jika relevan, tampilkan kualitatif).

## 6. Risiko dan sensitivitas
| Asumsi utama | Bila lebih buruk dari perkiraan | Dampak pada kesimpulan |
|---|---|---|

Tampilkan rentang hasil, bukan satu angka tunggal.

## 7. Rekomendasi dan keputusan yang diminta
- Rekomendasi:
- Keputusan yang dibutuhkan dari stakeholder, dan tenggatnya:
- Syarat/kondisi (mis. go/no-go setelah PoC):

## 8. Data yang masih dibutuhkan
| Data | Sumber | Pemilik | Tenggat |
|---|---|---|---|
