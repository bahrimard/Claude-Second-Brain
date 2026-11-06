---
node_id: met-qa-metrik-pelaporan
node_para: resource
title: Metrik dan pelaporan pengujian
type: method
status: aktif
source: rekomendasi
updated: 2026-10-30
summary: Merancang metrik dari objective, kategori project/product/process, metrik progres lawan pencapaian, isi laporan progres dan completion, dan cara menganalisis hasil menjadi laporan yang mendukung keputusan.
part_of: [QA Lead dan manajemen pengujian]
relates: [Test process dan konteks pengujian (planning monitoring completion), Risk-based testing untuk QA Lead, Project test strategy test approach objective S.M.A.R.T, Defect management untuk QA Lead (workflow triage data improvement), Perbaikan proses pengujian (IDEAL TMMi RCA GQM retrospective)]
---
## Inti
- **Metrik dipilih dari objective dan exit criteria**, bukan dari data yang kebetulan tersedia. Tiap metrik didefinisikan, diukur, dipantau, dilaporkan; dipilih saat planning.
- Tiga kategori: **project** (progres terhadap exit criteria), **product** (atribut produk, coverage risiko), **process** (kapabilitas proses, efektivitas, mis. DDP).
- Pisahkan metrik **progres** (monitoring, laporan progres) dari metrik **pencapaian objective** (completion).
- **Sertakan metrik berbasis risiko** agar laporan berbicara dalam bahasa risiko residual. Hindari metrik tunggal yang mudah dimanipulasi (mis. jumlah test case).
- Laporan yang baik **menjawab keputusan stakeholder**, bukan menyalin angka. Jangan menyatakan "siap rilis" sendiri.
- Ambang pemicu control directive adalah usulan yang **harus disepakati** stakeholder.

## Detail
### Metrik per aktivitas manajemen **[Silabus]**
| Metrik | Monitoring dan control | Completion |
|---|---|---|
| Requirements coverage | X | X |
| Product risk coverage | X | X |
| Code coverage | X | |
| Estimasi aktual lawan terencana (jam) | X | |
| Persen test case dieksekusi per status lawan terencana | X | X |
| Defect terselesaikan terakumulasi lawan defect terakumulasi | X | |
| Test case otomatis aktual lawan terencana | | X |
| Biaya testing aktual lawan terencana | X | |

### Contoh metrik per tujuan
- **Product risk**: persen risiko yang semua test-nya lulus; persen yang sebagian atau semua test-nya gagal; persen yang belum tuntas diuji.
- **Defect**: terselesaikan terakumulasi lawan terakumulasi; rincian menurut test item, sumber, release, level saat diperkenalkan, terdeteksi, dihapus; severity, priority, root cause, status (rejected, duplicated, open, closed).
- **Test progress**: total terencana, terimplementasi, dieksekusi, lulus, gagal, blocked, skipped; effort jam aktual lawan terencana.
- **Coverage**: requirements, product risk, code (statement, branch, path, condition).
- **Biaya**: residual risk komponen yang tidak diuji; biaya aktual lawan terencana.
- **Kombinasi** berguna: tren defect terbuka lawan tren test dieksekusi. Saat defect baru makin sedikit, **keputusan menghentikan test** dibuat berdasar metrik dan exit criteria yang disepakati.
- Metrik struktural (statement coverage) relevan di level rendah; 100 persen coverage di component test tidak berarti bebas risiko di level atas.

### Laporan
| Laporan | Isi |
|---|---|
| Progress (harian atau mingguan) | Periode; progres lebih cepat atau lambat dari jadwal beserta deviasi; hambatan dan workaround; metrik; risiko baru atau berubah; rencana periode berikutnya |
| Completion (saat proyek, level, atau type selesai) | Ringkasan test; evaluasi testing dan kualitas terhadap objective dan exit criteria; deviasi dari plan (jadwal, durasi, effort); hambatan; metrik; risiko tak termitigasi dan defect tak diperbaiki; lessons learned |

Metrik bisa **snapshot** atau **tren**. Audiens beda butuh formalitas beda; ISO/IEC/IEEE 29119-3 menyediakan template status dan completion report. Saluran: lisan, dashboard (CI/CD, task board), email atau chat, dokumentasi online, laporan formal; formalitas lebih tinggi untuk tim terdistribusi.

### Merancang metrik **[Praktik]**
1. Mulai dari objective dan exit criteria S.M.A.R.T. ([[Project test strategy test approach objective S.M.A.R.T]]); GQM membantu ([[Perbaikan proses pengujian (IDEAL TMMi RCA GQM retrospective)]]).
2. Per objective pilih sedikit metrik paling informatif; definisikan rumus, sumber data, frekuensi, pemilik, ambang.
3. Tetapkan aturan interpretasi: apa yang memicu directive dan siapa memutuskan.
4. Kumpulkan dengan tool dan verifikasi kualitas data ([[Memilih dan mengelola test tool (seleksi ROI lifecycle)]]).
5. Sesuaikan penyajian: ringkas berbasis risiko untuk manajemen, rinci untuk tim.

Hitung persentase progres dengan `python3 knowledge/qa_calc.py progress --planned N --executed N --passed N --failed N --blocked N --skipped N`. Template: `_templates/qa-test-progress-report`, `_templates/qa-test-completion-report`.

### Menganalisis hasil menjadi keputusan **[Praktik]**
1. Tentukan keputusan yang didukung (lanjut atau tahan rilis, perpanjang testing, terima risiko, tambah resource) dan siapa pengambilnya.
2. Bandingkan dengan plan: progres, exit criteria, deviasi.
3. Interpretasikan: defect terbuka naik sementara eksekusi naik, wajar atau tanda masalah? Cari tren.
4. Terjemahkan ke risiko residual dan dampak bisnis: mana tertutup, belum tuntas, gagal.
5. Beri opsi dengan konsekuensi; tandai yang butuh keputusan stakeholder.
6. Sebut batas data: asumsi, area belum terukur, kualitas data.
