---
node_id: met-qa-estimasi
node_para: resource
title: Estimasi effort, durasi, dan biaya pengujian
type: method
status: aktif
source: rekomendasi
updated: 2026-10-30
summary: Estimasi testing: apa yang diestimasi, faktor pengaruh, empat teknik (rasio, ekstrapolasi, Wideband Delphi, three-point) dengan rumus, memilih teknik, prosedur, contoh hitung, dan jebakan umum.
part_of: [QA Lead dan manajemen pengujian]
relates: [Project test strategy test approach objective S.M.A.R.T, Risk-based testing untuk QA Lead, Cost of quality dan business case pengujian, PMBOK untuk Project Manager, Kapasitas dan biaya operasi (capacity planning FinOps)]
---
## Inti
- Estimasi memperkirakan **waktu, effort, biaya**. Effort (person-hours atau story point) berbeda dari durasi kalender; perkirakan keduanya.
- Estimasi dibatasi **segitiga waktu, biaya, kualitas**; nilainya tidak bisa dimanipulasi sembarangan.
- Dua kategori teknik: **metric-based** (rasio, ekstrapolasi) dan **expert-based** (Wideband Delphi, three-point).
- **Aturan silabus**: kompleksitas rendah pakai metric-based, tinggi pakai expert-based; sequential pakai Wideband Delphi, Agile pakai planning poker.
- **Asumsi selalu didokumentasikan**; estimasi diperbarui saat informasi berubah dan bukan komitmen tetap.
- Bila estimasi melebihi tenggat atau anggaran: **jangan memampatkan diam-diam**; sajikan opsi kurangi scope berbasis risiko, tambah resource, perpanjang waktu, atau terima risiko residual.

## Detail
### Faktor yang memengaruhi effort **[Silabus]**
| Kelompok | Faktor |
|---|---|
| Produk | Kualitas test basis; ukuran test object; kompleksitas domain; kebutuhan karakteristik kualitas |
| Proses pengembangan | Stabilitas dan kematangan proses; model pengembangan; otomasi, tool, environment |
| Orang | Ketersediaan (libur, cuti); skill dan pengalaman domain; ketidakstabilan tim |
| Hasil test | Jumlah dan severity defect; rework; statistik historis |
| Konteks test | Distribusi lokasi dan anak perusahaan; komposisi tim; kompleksitas proyek; virtual lawan on-site |

### Teknik
| Teknik | Kategori | Cara | Rumus atau contoh silabus |
|---|---|---|---|
| Rasio | Metric | Rasio standar dari proyek lama organisasi dipakai ke proyek baru | Rasio dev:test 3:2, effort dev 600 person-hari, test sekitar 400 |
| Ekstrapolasi | Metric | Ukur dini di proyek berjalan, perkirakan sisa; cocok iteratif | Iterasi mendatang = rata-rata tiga iterasi terakhir |
| Wideband Delphi | Expert | Ahli estimasi sendiri, diskusi bila deviasi lewat batas, estimasi ulang sampai konsensus; planning poker varian Agile | - |
| Three-point | Expert | Optimis a, paling mungkin m, pesimis b | E = (a + 4m + b) / 6; SD = (b - a) / 6; a=6, m=9, b=18 memberi E=10, SD=2, jadi 10 plus minus 2 jam |

### Memilih teknik
| Kriteria | Dampak |
|---|---|
| Estimation error | Three-point memberi deviasi standar |
| Ketersediaan data | Rasio dan ekstrapolasi butuh data historis andal |
| Ketersediaan ahli | Delphi dan planning poker butuh ahli |
| Pengetahuan pemodelan | Ekstrapolasi dan three-point memakai rumus |
| Batas waktu | Planning poker cepat; ekstrapolasi lebih sulit |

**[Praktik]** Pohon keputusan: ada data historis andal? Proyek iteratif berjalan: ekstrapolasi; proyek baru mirip lama: rasio. Tidak ada data: ahli tersedia dan Agile: planning poker; sequential: Wideband Delphi; perlu rentang ketidakpastian: three-point. Dua teknik untuk cross-check juga praktik yang baik.

### Prosedur **[Praktik]**
1. Definisikan scope (fitur, level, type) dan test basis; catat kualitas test basis.
2. Pecah menjadi tugas kecil (lebih akurat).
3. Pilih teknik; bila bisa, dua teknik untuk triangulasi.
4. Hitung effort, jumlahkan, **tambah buffer berdasar faktor** (hasil test, rework, skill, environment). Besar buffer harus dijustifikasi, jangan persen tetap tanpa dasar.
5. Terjemahkan ke durasi kalender (kapasitas, libur, paralelisme, dependensi environment) dan biaya.
6. Dokumentasikan asumsi dan rentang (E plus minus SD).
7. Perbarui saat berubah; catat selisih aktual lawan estimasi untuk data historis.

### Contoh hitung
```
python3 knowledge/qa_calc.py three-point 6 9 18
python3 knowledge/qa_calc.py ratio --dev 600 --dev-part 3 --test-part 2
python3 knowledge/qa_calc.py extrapolate 12 14 16
python3 knowledge/qa_calc.py three-point-sum 6 9 18 4 6 10
```
Menjumlahkan beberapa tugas: jumlahkan E, gabungkan SD dengan akar jumlah kuadrat (asumsi independen) **[Praktik, bukan silabus]**.

### Jebakan
- Hanya mengestimasi eksekusi; lupa planning, analisis dan desain, data dan environment, retest dan regression, pelaporan, completion.
- Menganggap semua test lulus di siklus pertama; mengabaikan rework dan retest.
- Mengabaikan ketersediaan orang dan bobot skill.
- Tidak mendokumentasikan asumsi; memperlakukan estimasi sebagai komitmen tetap.
