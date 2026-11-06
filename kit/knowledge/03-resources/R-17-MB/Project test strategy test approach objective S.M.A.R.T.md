---
node_id: met-qa-strategi-objektif
node_para: resource
title: Project test strategy, test approach, objective S.M.A.R.T.
type: method
status: aktif
source: rekomendasi
updated: 2026-10-30
summary: Menyusun project test strategy: memilih test approach dari konteks (domain, resource, SDLC, antarmuka, data), menurunkan objective dan exit criteria S.M.A.R.T., prosedur penyusunan, dan contoh ilustrasi.
part_of: [QA Lead dan manajemen pengujian]
relates: [Test process dan konteks pengujian (planning monitoring completion), Risk-based testing untuk QA Lead, Metrik dan pelaporan pengujian, Estimasi effort durasi dan biaya pengujian, Strategi pengujian - piramida dan teknik desain tes]
---
## Inti
- **Test strategy** menjelaskan cara testing mencapai objective (scope, approach, resource). **Project test strategy adalah keluaran utama test planning**; kebutuhan dokumentasinya tergantung konteks (sering diwajibkan kontrak atau regulator).
- **Organizational test strategy dianggap given.** Bila tidak ada atau tidak lengkap, klarifikasi ke stakeholder (jadikan action).
- **Test approach** adalah keputusan kunci: kombinasi level, type, teknik static dan dinamis, serta praktik (scripted, exploratory, manual, otomasi).
- **Objective dan exit criteria wajib S.M.A.R.T.**; exit criteria diturunkan dari objective.
- Pertimbangkan **ketersediaan test environment**, karena memengaruhi apakah objective achievable.
- Plan disetujui stakeholder sebelum ditetapkan; tinjau ulang saat konteks atau risiko berubah.

## Detail
### Faktor konteks yang dianalisis **[Silabus]**
| Faktor | Pengaruh | Contoh |
|---|---|---|
| Domain | Regulasi, standar, praktik mengubah rigor dan dokumentasi | Farmasi: UAT intensif berfokus risiko pasien; asuransi web: usability dan A/B testing |
| Tujuan organisasi dan karakteristik kualitas utama | Menentukan level dan type wajib | Menunjukkan nilai testing, menaikkan otomasi, kematangan proses |
| Tujuan dan tipe proyek | Anggaran, waktu, kualitas; kustom lawan produk pasar | Waktu dan anggaran ketat: RBT ketat; produk kustom: test atas acceptance criteria kontrak |
| Test resources | Tool, infrastruktur, environment, staf, skill | Experience-based butuh pengetahuan domain; mobile: device terbatas |
| Model SDLC | Level, effort, entry/exit | CI butuh lebih banyak otomasi dari waterfall |
| Antarmuka dengan sistem lain | Penyelarasan antar tim, SIT | RBT membantu memprioritaskan SIT |
| Ketersediaan test data | Data anonim dari produksi, data khusus sulit | Model-based testing membantu pengelolaan data |

### S.M.A.R.T.
| Huruf | Pertanyaan cek |
|---|---|
| Specific | Dua orang menafsirkannya sama? |
| Measurable | Angka atau bukti apa yang menunjukkan tercapai? |
| Achievable | Environment, tim, waktu cukup? |
| Relevant | Mendukung keputusan atau tujuan proyek yang mana? |
| Timely | Tenggatnya kapan? |

Selain pengukuran, pertimbangkan penilaian kualitas oleh pakar domain dan stakeholder. Contoh objective dari silabus: mencapai exit criteria tepat waktu; memenuhi KPI kualitas organisasi; patuh aturan industri; memastikan data hanya untuk pengguna berwenang; memeriksa kelengkapan fungsi, performa, portabilitas, keamanan pada migrasi data; menaikkan persentase otomasi; refactoring tanpa defect baru (dibuktikan regression); membuktikan keamanan antarmuka; memeriksa usability.

### Prosedur menyusun strategi **[Praktik]**
1. Kumpulkan organizational test strategy atau policy; catat celah.
2. Profil konteks lewat tabel faktor di atas.
3. Lakukan stakeholder analysis dan risk analysis ([[Test process dan konteks pengujian (planning monitoring completion)]], [[Risk-based testing untuk QA Lead]]).
4. Tetapkan objective dan exit criteria S.M.A.R.T. dari tujuan bisnis dan risiko.
5. Pilih approach: level, type, teknik, scripted lawan exploratory, manual lawan otomasi (pyramid dan quadrants di [[Fondasi pengujian untuk QA Lead (CTFL)]] dan [[Strategi pengujian - piramida dan teknik desain tes]] sebagai checklist), independensi, tool.
6. Tentukan entry criteria, metrik, kebutuhan data dan environment, estimasi dan resource ([[Estimasi effort durasi dan biaya pengujian]]), jadwal, komunikasi, pelaporan ([[Metrik dan pelaporan pengujian]]).
7. Dokumentasikan sesuai konteks dan dapatkan persetujuan stakeholder; selesaikan ketidaksepakatan dulu.
8. Tinjau ulang saat konteks atau risiko berubah.

### Contoh ilustrasi (bukan data nyata)
Konteks: sistem pembayaran internal, Scrum 2 minggu, 1 QA dan 3 developer, tenggat tetap, risiko tinggi pada perhitungan nominal dan otorisasi.
- Objective contoh: "Seluruh risiko High di risk register punya minimal satu test yang dieksekusi dan lulus (atau defect-nya diterima tertulis oleh PO) pada akhir sprint 6." Spesifik (risiko High), terukur (cakupan risiko), achievable (tergantung environment), relevan (kritis bisnis), timely (sprint 6).
- Approach: developer mengotomasi component test perhitungan nominal (Q1); QA melakukan API dan story test terhadap acceptance criteria (Q2), exploratory pada alur otorisasi (Q3); regression smoke otomatis di CI (Q4). Eksekusi depth-first lalu breadth-first menjelang akhir sprint.
- Trade-off: usability dan performance dapat porsi rendah sampai ada informasi risiko lebih lanjut; dicatat sebagai risiko residual untuk persetujuan PO.
