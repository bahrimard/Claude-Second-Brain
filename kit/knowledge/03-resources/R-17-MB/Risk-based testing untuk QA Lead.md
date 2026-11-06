---
node_id: met-qa-risk-based-testing
node_para: resource
title: Risk-based testing untuk QA Lead
type: method
status: aktif
source: rekomendasi
updated: 2026-10-30
summary: Proses risk-based testing: identifikasi, penilaian likelihood dan impact, risk register, respons dan mitigasi lewat tes, depth-first lawan breadth-first, teknik ringan lawan berat, dan metrik sukses.
part_of: [QA Lead dan manajemen pengujian]
relates: [Test process dan konteks pengujian (planning monitoring completion), Project test strategy test approach objective S.M.A.R.T, Metrik dan pelaporan pengujian, Manajemen risiko berbasis ISO 31000, Skenario uji - normal anomaly dan abnormal flow]
---
## Inti
- **Product risk** (quality risk) adalah masalah kualitas yang mungkin ada di produk; **project risk** terkait manajemen proyek (jadwal, orang, tool, supplier). Fokus RBT adalah quality risk; project risk yang muncul tetap dicatat dan diangkat.
- **Risk level = likelihood x impact.** Umumnya kualitatif ordinal (rating relatif, bukan angka mutlak), berbasis persepsi stakeholder kecuali ada data.
- **Makin tinggi risk level: testing mulai lebih awal, lebih intens, lebih lama**, dengan penguji paling kompeten.
- Analisis risiko **melibatkan stakeholder seluas mungkin dan berulang** (stakeholder churn): bukan aktivitas sekali di awal. Lead memoderasi.
- Laporkan progres sebagai **risiko residual** untuk mendukung keputusan rilis.
- Batas High/Medium/Low **disepakati dengan stakeholder**, tidak ditetapkan sepihak.

## Detail
### Proses **[Silabus]**
Analisis (identifikasi dan penilaian) lalu kontrol (monitoring dan mitigasi); berurutan secara logis tetapi bisa tumpang tindih. Risk monitoring bagian dari test monitoring. Mitigasi tersebar: planning (fokus area dan teknik), analysis (risk level memandu test condition), execution (prioritas).

### Identifikasi
Teknik: wawancara ahli, penilaian independen, retrospective, risk workshop, brainstorming, checklist, pengalaman lalu. Daftar partisipan disepakati dengan project manager; stakeholder yang terlewat adalah masalah besar (beri kesempatan mendelegasikan). Risiko **tidak merata** di test object: identifikasi per test item. Produk sampingan: pertanyaan umum, masalah di dokumen referensi, project risk; requirement buruk sering tanda masalah planning.

### Penilaian
| Faktor likelihood | Faktor impact |
|---|---|
| Kompleksitas teknologi atau arsitektur; kematangan organisasi; skill, ketersediaan, motivasi personel; konflik tim; kontrak supplier; tim terdistribusi; kepemimpinan lemah; tekanan waktu, resource, anggaran; kurang QA dini; banyak perubahan pada test basis, produk, personel | Frekuensi dan kritikalitas fitur; kritikalitas tujuan bisnis; reputasi; kehilangan pendapatan; kerugian finansial, ekologis, sosial; sanksi hukum; masalah antarmuka; tidak ada workaround wajar; kebutuhan safety |

Data statistik valid ada: kuantitatif (persen dikali nilai uang). Umumnya: skala ordinal digabung **risk matrix**. **[Praktik]** Skala 1 sampai 5 untuk keduanya, skor L x I untuk mengurutkan; `qa_calc.py risk` menghitung dengan ambang usulan (High mulai 15, Medium mulai 8) yang **wajib disepakati** stakeholder.

### Respons dan mitigasi
Opsi: **mitigasi lewat testing**, contingency (workaround), transfer (vendor), terima (risk acceptance). Faktor memilih approach:
| Faktor | Pertimbangan |
|---|---|
| Test item | Rigor tidak seragam |
| Karakteristik kualitas | Dimitigasi test type tertentu dengan effort, environment, skill khusus |
| Level dan type | Ada risiko yang hanya dinamis di level tertentu, ada lewat static (maintainability lewat review), ada kombinasi; menguji dini mengurangi biaya internal failure |
| SDLC | Entry criteria terpenuhi pada waktu berbeda |
| Tim | Orang paling kompeten pada item berisiko tertinggi |
| Regulasi | Standar safety bisa mewajibkan teknik dan coverage menurut integrity level |

Risk level juga memengaruhi review test case, tingkat independensi, dan luas regression.

### Prioritisasi eksekusi
| Pendekatan | Cara | Cocok saat |
|---|---|---|
| Depth-first | Urut menurun menurut risk level | Menutup risiko tertinggi sedini mungkin |
| Breadth-first | Minimal satu test per risiko, sisanya urut risiko | Stakeholder ingin gambaran kualitas menyeluruh dini |
| Kombinasi (praktik umum) | Mulai depth-first, beralih breadth-first saat waktu menipis | Semua item risiko teruji minimal sekali |

Bila waktu habis sebelum semua test jalan: rekomendasi terjustifikasi, **perpanjang testing atau terima risiko tersisa** (keputusan stakeholder).

### Teknik RBT
| Jenis | Ciri | Contoh | Dipakai di |
|---|---|---|---|
| Heavyweight | Formal, dokumentasi detail, stakeholder luas, rumus | Hazard analysis, FMEA, fault tree, cost of exposure | Safety-critical |
| Lightweight | Usaha kecil, likelihood x impact ordinal | SST, PRAM, PRISMA | Non-safety-critical |

Proyek bisnis umum: mulai lightweight, naikkan formalitas bila regulasi atau dampak menuntut.

### Metrik sukses dan kesulitan
Pertanyaan retrospective: stakeholder relevan terlibat? Insiden produksi kritis sudah diselesaikan? Defect prioritas tinggi ditemukan awal? Tim bisa menjelaskan hasil dalam istilah risiko? Test yang dilewati lebih rendah risikonya dari yang dijalankan?

| Kesulitan | Solusi **[Silabus]** |
|---|---|
| Sulit menilai risk level | Data historis dan penilaian stakeholder kunci |
| Keen beginnings: RBT diabaikan karena tekanan jangka pendek | Monitoring dan pelaporan risiko rutin |
| Deja vu: risiko sama tiap proyek, muncul sikap masa bodoh | Libatkan orang tepat; mitigasi hanya yang dianggap penting |
| Risiko kunci terlewat | Libatkan dan latih peserta yang tepat |
| Stakeholder churn | Analisis risiko berulang |

### Prosedur kerja Lead **[Praktik]**
1. **Persiapan**: tentukan test item dan karakteristik kualitas (ISO/IEC 25010 sebagai kerangka), sepakati partisipan.
2. **Identifikasi**: risk workshop 30 sampai 90 menit sesuai skala; pisahkan product dan project risk.
3. **Penilaian**: likelihood dan impact beserta alasan; sepakati skala dan band; hasilkan risk register (`_templates/qa-risk-register`).
4. **Respons**: tiap risiko mitigate, contingency, transfer, atau accept; untuk mitigasi tes: level, type, teknik, kedalaman, penguji, waktu mulai.
5. **Terjemahkan ke plan**: urutan eksekusi, scope regression, tingkat review, independensi, exit criteria (coverage risiko).
6. **Monitor**: tiap laporan, persen risiko yang semua test-nya lulus, sebagian atau semua gagal, belum tuntas ([[Metrik dan pelaporan pengujian]]), plus risiko baru.
7. **Tutup**: risiko residual masuk completion report; risiko diterima disetujui stakeholder.
8. **Retrospective** dengan pertanyaan di atas.
