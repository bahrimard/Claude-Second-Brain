---
node_id: met-qa-stakeholder-business-case
node_para: resource
title: Cost of quality dan business case pengujian
type: method
status: aktif
source: rekomendasi
updated: 2026-10-30
summary: Empat kategori cost of quality, manfaat testing, rumus average savings dan total CoQ, kurva Boehm, menyusun business case dengan rentang bukan angka palsu-presisi, dan berkomunikasi ke stakeholder.
part_of: [QA Lead dan manajemen pengujian]
relates: [Risk-based testing untuk QA Lead, Estimasi effort durasi dan biaya pengujian, Memilih dan mengelola test tool (seleksi ROI lifecycle), Defect management untuk QA Lead (workflow triage data improvement), Test process dan konteks pengujian (planning monitoring completion)]
---
## Inti
- Tujuan: testing yang **memberi nilai bisnis**. Terlalu banyak testing: biaya melebihi manfaat; terlalu sedikit: defect lolos lebih mahal. Titik optimal di antaranya.
- **Cost of quality (Feigenbaum)** punya empat kategori: prevention, appraisal, internal failure, external failure.
- Appraisal plus internal failure biasanya **jauh lebih kecil** dari external failure; itulah dasar business case.
- **Average Savings per Defect = External Failure - (Appraisal + Internal Failure).**
- Bandingkan selalu dengan opsi "tidak melakukan"; sajikan **rentang dan asumsi, jangan ROI pasti**.
- Risk-based testing mendukung cost-benefit: effort sebanding risk level.
- Bicara **bahasa bisnis**: risiko residual, dampak, biaya, tenggat, bukan jumlah test case.

## Detail
### Empat kategori **[Silabus]**
| Kategori | Definisi | Contoh |
|---|---|---|
| Defect prevention | Aktivitas proaktif mencegah kualitas buruk | Pelatihan developer, review test basis dini, komunikasi tim |
| Appraisal | Mendeteksi defect | Static dan dynamic testing, review work product |
| Internal failure | Reaktif sebelum rilis | Memperbaiki defect temuan test, workaround |
| External failure | Reaktif akibat produk cacat sampai pelanggan | Kehilangan pendapatan, aset, kesehatan, lingkungan; biaya hukum; perbaikan, deployment, dukungan pasca rilis |

### Manfaat testing
- **Kualitatif**: reputasi, rilis lebih mulus dan terprediksi, kepercayaan, perlindungan liabilitas, mengurangi risiko kehilangan misi atau nyawa.
- **Kuantitatif**: defect ditemukan atau dicegah sebelum rilis; defect diketahui dan didokumentasikan (mungkin dengan workaround); manfaat biaya; penurunan risk level; informasi status.
- Stakeholder mendapat informasi untuk memutuskan go-live. Kadang go-live dengan defect yang diketahui lebih baik dari menunggu; toleransi bergantung **probabilitas kemunculan dan severity**.

### Rumus
```
Average Savings per Defect = External - (Appraisal + Internal)

Total CoQ = (Prevention + Appraisal x defect_sebelum_rilis)
          + (Internal x defect_sebelum_rilis + External x defect_setelah_rilis)
```
Rata-rata prevention, appraisal, internal dihitung dari defect **sebelum rilis**; external dari defect **setelah rilis**.

```
python3 knowledge/qa_calc.py coq --prevention P --appraisal A --internal I --external E --before N --after M
```

Contoh ilustrasi silabus (USD, bukan fakta proyek): prevention 180; appraisal 500 per defect; internal 200 per defect; external 4.000 per defect. Savings = 4.000 - (500 + 200) = **3.300 per defect**.

### Kurva Boehm
Biaya memperbaiki defect naik makin lambat ia ditemukan, jadi testing sebaiknya lebih dini. Lead mencari hubungan optimal antara biaya prevention lawan biaya internal dan eksternal. Usaha test didasarkan pada risiko proyek dan produk **serta risiko yang bersedia diambil bisnis**.

### Menyusun business case **[Praktik]**
Template: `_templates/qa-business-case`.
1. **Konteks dan masalah**: apa yang dipertaruhkan, bukti insiden atau biaya kegagalan.
2. **Opsi**: tanpa atau minimal testing, rencana usulan, alternatif (lebih sedikit atau lebih banyak).
3. **Biaya** per opsi: prevention, appraisal (effort, tool, environment), dasar estimasi ([[Estimasi effort durasi dan biaya pengujian]]).
4. **Manfaat kuantitatif**: perkiraan defect dicegah atau ditemukan dikali average savings; biaya tool lawan penghematan eksekusi ([[Memilih dan mengelola test tool (seleksi ROI lifecycle)]]).
5. **Manfaat kualitatif**: reputasi, kepastian rilis, kepatuhan, kepercayaan.
6. **Risiko dan sensitivitas**: bagaimana hasil berubah bila asumsi berubah; tampilkan rentang.
7. **Rekomendasi dan keputusan yang diminta.**
8. **Data yang diperlukan**: biaya per defect historis, jumlah defect pra dan pasca rilis, biaya insiden, kapasitas tim. Bila tidak ada, tulis `TBD`, usulkan cara mengumpulkan; angka contoh hanya dengan label jelas.

### Berkomunikasi dengan stakeholder **[Praktik]**
- Pakai stakeholder matrix ([[Test process dan konteks pengujian (planning monitoring completion)]]) untuk frekuensi dan isi.
- Senior management: ROI dan cost of quality. Project lead: nilai terukur. PO dan bisnis: risiko dan pilihan rilis. Developer: informasi yang bisa ditindaklanjuti.
- Libatkan stakeholder dalam analisis risiko dan exit criteria agar keputusan rilis bersama; dokumentasikan risiko yang diterima.
- Bangun kepercayaan tanpa menyalahkan; kualitas adalah tanggung jawab seluruh tim.

### Kehati-hatian
- Rumus dan contoh adalah kerangka; ketepatan bergantung kualitas data biaya dan jumlah defect.
- Biaya external failure bisa non-uang (kesehatan, lingkungan, nyawa): tampilkan kualitatif, jangan dipaksa menjadi angka.
- Jangan mengklaim ROI pasti.
