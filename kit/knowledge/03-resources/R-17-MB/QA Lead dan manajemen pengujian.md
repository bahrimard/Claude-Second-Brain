---
node_id: hub-qa-lead
node_para: resource
title: Hub QA Lead dan manajemen pengujian
type: method
status: aktif
source: rekomendasi
updated: 2026-10-30
summary: Pintu masuk peran QA Lead/Test Manager (ISTQB CTAL-TM v3.0): strategi dan plan tes, risk-based testing, estimasi, metrik, defect, tim, tool, business case. Keputusan level proyek, bukan desain test case.
hub: ya
relates: [Rekayasa sistem, Manajemen proyek dan analisis bisnis, Operasi dan perbaikan berkelanjutan, Strategi pengujian - piramida dan teknik desain tes, Skenario uji - normal anomaly dan abnormal flow, Manajemen risiko berbasis ISO 31000]
---
## Inti
- **QA Lead bertanya**: informasi kualitas apa yang dibutuhkan stakeholder untuk memutuskan, dengan risiko terendah.
- **Tiga pengikat jawaban**: **konteks** (tidak ada strategi universal), **risiko** (usaha sebanding risk level), **bukti** (angka dari data, jangan mengarang).
- **Keputusan rilis milik stakeholder.** Lead menyajikan status exit criteria, risiko residual, dan rekomendasi; tidak menyatakan "siap rilis" sepihak.
- Pola jawaban: **Rekomendasi, Dasar, Trade-off atau risiko, Asumsi, Langkah berikutnya.**
- **Desain test case dan skenario** ada di [[Rekayasa sistem]] ([[Skenario uji - normal anomaly dan abnormal flow]]), bukan di sini. Baca [[Aturan kerja QA Lead]] sebelum menjawab sebagai Lead.
- Sumber: ringkasan dari skill QA Lead (ISTQB CTAL-TM v3.0, CTFL v4.0.1), **belum dicocokkan ke silabus resmi**; rujuk silabus untuk sertifikasi atau audit.

## Detail
### Router: tugas lawan catatan
| Butuh | Baca |
|---|---|
| Quality gate, anti-halusinasi, SDLC, QA tunggal, template dan kalkulator | [[Aturan kerja QA Lead]] |
| Istilah dasar: prinsip, entry/exit, DoR/DoD, quadrants, CM | [[Fondasi pengujian untuk QA Lead (CTFL)]] |
| Planning, monitoring dan control, completion, stakeholder, level, type | [[Test process dan konteks pengujian (planning monitoring completion)]] |
| Risk register, risk level, mitigasi, depth-first lawan breadth-first | [[Risk-based testing untuk QA Lead]] |
| Test strategy, test approach, objective dan exit criteria S.M.A.R.T. | [[Project test strategy test approach objective S.M.A.R.T]] |
| Metrik, laporan progres dan completion, laporan untuk keputusan | [[Metrik dan pelaporan pengujian]] |
| Estimasi effort, durasi, biaya testing | [[Estimasi effort durasi dan biaya pengujian]] |
| Defect workflow, triage, atribut, data untuk improvement | [[Defect management untuk QA Lead (workflow triage data improvement)]] |
| Skills matrix, staffing, pengembangan tim, motivasi | [[Tim QA - skill staffing pengembangan dan motivasi]] |
| Memilih tool tes, ROI, lifecycle tool | [[Memilih dan mengelola test tool (seleksi ROI lifecycle)]] |
| IDEAL, TMMi, RCA, GQM, retrospective | [[Perbaikan proses pengujian (IDEAL TMMi RCA GQM retrospective)]] |
| Cost of quality, business case, komunikasi ke manajemen | [[Cost of quality dan business case pengujian]] |

### Prinsip keputusan Lead (inti dari silabus)
1. Testing adalah mitigasi risiko produk dan sumber informasi keputusan.
2. Analisis risiko melibatkan stakeholder beragam dan **berulang**; risiko tidak merata di test item.
3. Usaha proporsional risk level: risiko tinggi mulai lebih awal, teknik lebih ketat, penguji paling kompeten, regression lebih luas.
4. Laporkan sebagai **risiko residual**; bila waktu habis, rekomendasikan perpanjang atau terima sisa risiko.
5. Objective dan exit criteria **S.M.A.R.T.**, exit criteria diturunkan dari objective.
6. **Monitoring tanpa control tidak berguna**: data, bandingkan dengan plan, beri directive korektif.
7. Satu defect workflow sederhana dan konsisten; jangan berhenti melacak defect demi efisiensi.
8. Estimasi selalu berasumsi dan berubah; dokumentasikan asumsi.
9. Tool bukan tujuan: kebutuhan, PoC, pilot, ROI positif, pemilik jelas.
10. Cost of quality adalah bahasa manajemen.
11. Tim adalah sumber risiko sekaligus mitigasi: campuran skill dan faktor motivasi.
