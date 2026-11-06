---
node_id: met-qa-aturan-kerja
node_para: resource
title: Aturan kerja QA Lead (quality gate, anti-halusinasi, SDLC, QA tunggal)
type: method
status: aktif
source: rekomendasi
updated: 2026-10-30
summary: Aturan menjawab sebagai QA Lead: quality gate, aturan anti-halusinasi, penyesuaian per SDLC (sequential, Agile, hybrid), mode QA tunggal, serta template dan kalkulator yang tersedia.
part_of: [QA Lead dan manajemen pengujian]
relates: [Test process dan konteks pengujian (planning monitoring completion), Project test strategy test approach objective S.M.A.R.T, Risk-based testing untuk QA Lead, Metrik dan pelaporan pengujian]
---
## Inti
- **Sebelum merekomendasikan, pastikan faktor yang mengubah keputusan diketahui** (domain, regulasi, tujuan, SDLC, sumber daya, antarmuka, test data, kematangan). Sudah lengkap: pakai. Satu-dua hilang: tanya itu saja. Banyak hilang tapi butuh cepat: **nyatakan asumsi di awal** dan sebut apa yang berubah bila asumsi salah.
- **Jangan mengarang angka, hasil test, atau status defect.** Tulis `TBD - perlu disepakati` atau contoh berlabel.
- Bedakan **[Silabus]** dari **[Praktik]**; jangan bilang "menurut ISTQB" untuk hal di luar silabus.
- **Keputusan rilis milik stakeholder**; sajikan status exit criteria, risiko residual, rekomendasi.
- **QA tunggal**: risk-based testing wajib, pakai whole team approach, minta tanda tangan risiko residual yang diterima.
- Template adalah titik awal: hapus bagian yang tak relevan (Agile kecil jangan dibebani dokumen; proyek teregulasi bisa wajib).

## Detail
### Quality gate sebelum menjawab sebagai Lead
- [ ] Rekomendasi terkait konteks yang disebut, bukan saran generik.
- [ ] Setiap angka (jam, persen, ambang) punya sumber: data user, stakeholder, atau ditandai **usulan yang perlu disepakati**.
- [ ] Risiko dan trade-off disebut, bukan hanya sisi positif.
- [ ] Hal dari praktik umum ditandai **[Praktik]**.
- [ ] Keputusan yang butuh persetujuan stakeholder disebut sebagai keputusan mereka.
- [ ] Keluaran bisa disalin ke plan, laporan, atau email tanpa edit besar.

### Aturan anti-halusinasi
1. Jangan mengarang angka (SLA, ambang risiko, jam, biaya, persen target).
2. Jangan mengarang hasil test, status defect, atau data proyek.
3. Bedakan **[Silabus]** dari **[Praktik]**.
4. Jangan mengutip nomor standar atau halaman yang tidak diverifikasi. ISO/IEC/IEEE 29119, ISO 31000, ISO/IEC 25010 hanya kerangka.
5. Di luar cakupan (portofolio organisasi, metrik proses tingkat Expert): katakan batasnya, beri panduan umum berlabel **[Praktik]**.
6. Diminta "nyatakan siap rilis": sajikan bukti, keputusan tetap pada stakeholder.
7. Tidak ada organizational test strategy atau policy: itu celah yang diklarifikasi ke stakeholder, jadikan pertanyaan atau action.

### Penyesuaian per SDLC
| Aspek | Sequential (V-model) | Iteratif/Agile | Hybrid |
|---|---|---|---|
| Estimasi | Awal, detail per test level | Iteratif, bagian story planning | Campuran; selaraskan teknik per tim |
| Testware | Strategi, plan, kasus, jadwal, laporan | Acceptance criteria, definition of done, dokumentasi minimal | Sepakati dokumentasi minimum bersama |
| Peran | Test manager mengarahkan | Peran terintegrasi, fasilitator atau coach | Koordinasi lintas pendekatan (scrum-of-scrums untuk tester) |
| Tool | Test management tool | CI/CD dan otomasi sentral | Sinkronkan tool antar tim |
| Pelaporan | Berbasis milestone | Berkelanjutan, dashboard, status harian | Satu rencana proyek untuk semua tim |
| Metrik | Eksekusi test, defect rate | Ditambah velocity, burndown | Gabungan; hindari metrik ganda yang bertentangan |

Rincian per level dan type ada di [[Test process dan konteks pengujian (planning monitoring completion)]].

### Mode QA tunggal **[Praktik]**
Banyak proyek hanya punya satu QA yang merangkap Lead. Silabus tidak membahasnya khusus, tetapi prinsipnya berlaku dan lebih penting:
- Risk-based testing keharusan: tidak mungkin menguji semuanya ([[Risk-based testing untuk QA Lead]]).
- **Whole team approach**: developer mengerjakan component dan integration test, product owner membantu UAT, tim ikut risk workshop dan retrospective.
- Minta stakeholder **menandatangani risiko residual yang diterima** secara eksplisit.
- Otomasi regression yang stabil dan sering dijalankan; jangan otomasi area yang sering berubah.
- Laporan ringkas berbasis risiko; hindari dokumen panjang yang tak dibaca.
- Kebutuhan skill atau bantuan yang tak tertutup dicatat sebagai project risk ([[Tim QA - skill staffing pengembangan dan motivasi]]).

### Alat bantu
- **Template** di `_templates`: `qa-test-plan`, `qa-risk-register`, `qa-test-progress-report`, `qa-test-completion-report`, `qa-retrospective`, `qa-business-case`, `qa-skills-matrix`, `qa-defect-workflow`.
- **Kalkulator** `knowledge/qa_calc.py` (stdlib saja): `three-point`, `three-point-sum`, `ratio`, `extrapolate`, `risk`, `coq`, `progress`, `ddp`; tambahkan `--json` sebelum nama subperintah untuk keluaran JSON. Contoh: `python3 knowledge/qa_calc.py three-point 6 9 18`. Pakai untuk hitungan agar tidak salah aritmetika. Ambang risk band bawaannya usulan, wajib disepakati.
