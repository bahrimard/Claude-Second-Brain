---
node_id: met-qa-improvement
node_para: resource
title: Perbaikan proses pengujian (IDEAL, TMMi, RCA, GQM, retrospective)
type: method
status: aktif
source: rekomendasi
updated: 2026-10-30
summary: Perbaikan proses tes: siklus IDEAL, model-based (TMMi, TPI NEXT), analytical (RCA, metrik, GQM), langkah retrospective, dan cara memilih pendekatan sesuai ukuran tim dan data.
part_of: [QA Lead dan manajemen pengujian]
relates: [Metrik dan pelaporan pengujian, Defect management untuk QA Lead (workflow triage data improvement), Tim QA - skill staffing pengembangan dan motivasi, Perbaikan berkelanjutan (PDCA PIR tech debt KPI)]
---
## Inti
- Testing sering menyerap **sekurang-kurangnya 30 sampai 40 persen biaya proyek** **[Silabus]**, jadi efektivitas dan efisiensinya layak dioptimalkan.
- **IDEAL**: Initiating, Diagnosing, Establishing, Acting, Learning (ide serupa PDCA). Di level proyek atau tim Agile, initiating kecil dan diagnosing lewat retrospective.
- Dua pendekatan: **model-based** (bandingkan dengan kerangka: TMMi, TPI NEXT) dan **analytical** (dari data sendiri: RCA, metrik, GQM). Bisa digabung.
- **Batasi jumlah aksi per siklus** dan tetapkan metrik keberhasilan sebelum menerapkan; terlalu banyak perbaikan sekaligus sulit dikelola dan diverifikasi.
- Retrospective dilakukan seluruh tim, tanpa menyalahkan; hasil dicatat agar dampaknya bisa ditinjau di iterasi berikutnya.
- Hindari mengejar level maturity demi level itu sendiri; tautkan ke masalah nyata **[Praktik]**.

## Detail
### IDEAL di proyek atau tim
| Fase | Isi |
|---|---|
| Initiating | Sepakati objective dan scope improvement dengan stakeholder |
| Diagnosing | Nilai proses saat ini terhadap kerangka atau analisis metrik |
| Establishing | Susun improvement plan; **prioritaskan** menurut ROI, risiko, keselarasan strategi, manfaat |
| Acting | Terapkan: pelatihan, pilot, deployment penuh |
| Learning | Verifikasi manfaat, pelajari yang berhasil dan tidak, baru siklus berikutnya |

### Model-based
- **TMMi**: lima maturity level; tiap level (kecuali 1) berisi process area dan improvement goal. Info: tmmi.org.
- **TPI NEXT**: 16 key area (test strategy, metrics, tools, environment), empat maturity level per area, hasil dalam maturity matrix. Info: tmap.net.
- Di level proyek, fokus pada area relevan (test planning, test design) dan abaikan yang organisasi (test policy, organisasi test).
- Kelebihan: kerangka teruji, bisa dibandingkan eksternal. Kekurangan: berat untuk tim kecil.

### Analytical
1. **RCA**: pilih set defect, identifikasi klaster, diagram sebab-akibat (Ishikawa) untuk akar penyebab klaster penting, turunkan perbaikan yang mencegah defect serupa.
2. **Measures, metrics, indicators**: nilai atribut **effectiveness, efficiency, predictability**; satu atau beberapa metrik per atribut.
3. **GQM**: goal (aspek kualitas objek untuk tujuan, perspektif, konteks) dirinci menjadi question dari sudut stakeholder, lalu metric yang menjawab. Contoh ilustrasi: Goal "turunkan defect lolos ke produksi di modul pembayaran, dari sudut PO, pada rilis berikutnya"; Question "berapa defect ditemukan setelah rilis lawan sebelumnya, di fase mana diperkenalkan"; Metric defect pasca rilis, DDP (`qa_calc.py ddp`), defect per fase pengenalan.

### Retrospective
| Langkah | Isi |
|---|---|
| 1. Introduction | Tinjau goal dan agenda; suasana saling percaya, tanpa menyalahkan |
| 2. Collect data | Kualitatif (timeline, perasaan tim) dan kuantitatif (progres, deteksi defect, efektivitas, efisiensi, predictability) |
| 3. Derive improvements | Analisis, RCA, brainstorming solusi |
| 4. Decide actions | Turunkan dan prioritaskan aksi; penanggung jawab; goal dan metrik evaluasi dampak |
| 5. Close | Tinjau retrospective itu sendiri |

Sequential: bagian dari test completion. Agile: akhir tiap iterasi. Kadang perlu retrospective khusus testing. Template: `_templates/qa-retrospective`.

### Memilih pendekatan **[Praktik]**
| Situasi | Rekomendasi |
|---|---|
| Tim kecil, Agile, masalah spesifik | Retrospective, RCA ringan, 1 sampai 2 aksi terukur |
| Banyak masalah, tak jelas mulai dari mana | Model-based ringkas untuk memetakan, lalu analytical untuk memverifikasi |
| Data defect dan metrik memadai | Analytical (RCA, GQM) |
| Tuntutan benchmark atau sertifikasi | Model-based (TMMi, TPI NEXT) disesuaikan ke level proyek |
