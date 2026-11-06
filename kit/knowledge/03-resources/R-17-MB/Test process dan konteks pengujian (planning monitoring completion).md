---
node_id: met-qa-test-process
node_para: resource
title: Test process dan konteks pengujian (planning, monitoring, completion)
type: method
status: aktif
source: rekomendasi
updated: 2026-10-30
summary: Tiga aktivitas yang dipegang Lead (planning, monitoring dan control, completion), stakeholder matrix, penyesuaian per SDLC, hybrid, test level dan type, serta kerangka menganalisis proyek.
part_of: [QA Lead dan manajemen pengujian]
relates: [Fondasi pengujian untuk QA Lead (CTFL), Risk-based testing untuk QA Lead, Project test strategy test approach objective S.M.A.R.T, Metrik dan pelaporan pengujian, PMBOK untuk Project Manager]
---
## Inti
- **Planning** dimulai sedini mungkin (idealnya sebelum requirement teridentifikasi), iteratif, dan **plan harus diterima semua stakeholder**; perbedaan pendapat diselesaikan dulu.
- **Monitoring** mengumpulkan dan menilai data; **control** membandingkan dengan plan dan menerapkan tindakan korektif. Keduanya berkelanjutan.
- **Completion** terjadi di milestone: laporan completion, arsip testware, handover (termasuk known defect), bersihkan environment, lessons learned.
- Defect yang belum selesai saat completion menjadi **change request atau item backlog**.
- **Stakeholder analysis wajib** saat menyusun strategi dan plan; stakeholder matrix menentukan frekuensi dan isi komunikasi.
- Penekanan (planning, monitoring, atau control) ditentukan oleh **faktor paling tidak pasti** di proyek.

## Detail
### Test planning **[Silabus]**
Cakupan plan: seluruh proyek, level, type, atau release/iterasi. Tugas:
1. Pahami konteks (test policy, organizational test strategy, scope, test item); minta persetujuan stakeholder atas aktivitas dan jadwal penyusunan plan.
2. Identifikasi dan analisis product risk ([[Risk-based testing untuk QA Lead]]).
3. Tentukan pendekatan penanganan risiko (preventif, korektif, mitigasi).
4. Tentukan test approach, estimasi, alokasi resource (staf, tool, environment, data) dari strategi organisasi, regulasi, kendala proyek, penanganan risiko.
5. Tetapkan plan. Bentuk bisa bertingkat: master plan, level plan, plan per karakteristik kualitas (security, performance), iteration plan.

### Monitoring dan control
- Perlu **kerangka monitoring** yang menghubungkan status work product dan resource ke plan, dengan ukuran dan target rinci (termasuk coverage test basis), dapat dipahami stakeholder bisnis.
- Monitoring: kumpulkan hasil, identifikasi deviasi, analisis risiko baru, pantau perubahan risiko, perbarui risk register.
- Control: jalankan directive, kelola deviasi, tangani risiko baru, tetapkan kesiapan mulai testing, beri dan peroleh persetujuan penyelesaian berdasar exit criteria.
- Contoh directive: re-prioritize test saat risiko menjadi masalah; evaluasi ulang entry/exit karena rework; sesuaikan jadwal karena environment terlambat; tambah resource.

### Test completion
1. Buat dan setujui completion report ([[Metrik dan pelaporan pengujian]]).
2. Arsipkan testware yang berguna (umumnya test case); hasil dan log disimpan sementara di CM.
3. Handover testware dan known defect yang ditunda atau diterima ke pihak yang mendukung produk.
4. Bersihkan environment ke kondisi terdefinisi (hapus data uji, driver, stub, script).
5. Kumpulkan lessons learned lewat retrospective ([[Perbaikan proses pengujian (IDEAL TMMi RCA GQM retrospective)]]).

### Stakeholder dan power-interest matrix **[Silabus]**
| Stakeholder | Minat atau peran |
|---|---|
| Developer, development lead | Implementasi, tindak lanjut hasil test, unit test |
| Tester, test lead, test manager | Testware, analisis, desain, eksekusi, pelaporan, otomasi |
| Project manager, product owner, pengguna bisnis | Requirement, tingkat kualitas, coverage berdasar risiko, UAT, keputusan berdasar hasil test |
| Tim operasi | Operational acceptance, kesiapan produksi, non-functional |
| Pelanggan dan pengguna | Definisi requirement dan UAT |

| | Interest rendah | Interest tinggi |
|---|---|---|
| **Influence tinggi** | **Latents**: keputusan penting soal resource dan arah; jaga tetap terinformasi | **Promoters**: kolaborator kunci; membentuk strategi dan plan |
| **Influence rendah** | **Apathetics**: update di milestone penting | **Defenders**: update rutin, libatkan di diskusi spesifik; sering memberi umpan balik kualitatif |

### Penyesuaian per SDLC dan hybrid
Tabel perbandingan sequential, Agile, hybrid ada di [[Aturan kerja QA Lead]]. Alasan hybrid: **transisi ke Agile** atau **fit for purpose** (proyek berisiko tinggi butuh bagian sekuensial). Tugas Lead di hybrid: nilai kemampuan tim berpindah pendekatan, padukan proses terstruktur dengan fleksibilitas Agile, ikut koordinasi seperti scrum-of-scrums untuk tester, lacak effort dan test case di dalam sprint.

### Per test level **[Silabus]**
| Level | Fokus Lead |
|---|---|
| Component | Scope, objective, completion criteria; libatkan tester di luar peran tradisional (code review); koordinasi unit test dengan developer |
| Component integration | Urutan integrasi bersama developer; selaras dengan strategi system dan acceptance |
| System integration | Scope jelas, selaras risk assessment dan target kualitas; awasi isu |
| System | Sesuaikan dengan SDLC; Agile: tanpa fase terpisah, sequential: tahap terencana |
| Acceptance | Konfirmasi acceptance criteria dengan stakeholder, kelola UAT dan logistik, pandu hingga sign-off |

### Per test type
Functional: strategi dan progres selaras requirement fungsional. Non-functional: tetapkan benchmark performa, awasi kepatuhan security, usability, reliability. Black-box: analisis coverage skenario pengguna dan requirement bisnis. White-box: optimalkan coverage kode dengan tool untuk menemukan gap.

### Menganalisis proyek untuk menentukan penekanan
| Fokus | Pertanyaan pemandu | Contoh aktivitas |
|---|---|---|
| Planning | Scope jelas? Risiko teridentifikasi? Resource dan struktur tim (termasuk terdistribusi) siap? | Scope fungsional dan non-fungsional, risk assessment, alokasi peran dan protokol komunikasi |
| Monitoring | Eksekusi sesuai plan? Tool dan environment terintegrasi CI/CD? Kolaborasi developer jalan? | Tinjau eksekusi lawan plan, sesuaikan prioritas berdasar risiko |
| Control | Perlu adaptasi proses? Quality gate terdefinisi? | Penyesuaian dinamis, quality gate, keputusan lanjut atau tidak |

**[Praktik]** Prosedur: petakan konteks, cari faktor paling tidak pasti, taruh penekanan di sana. Requirement tidak stabil: planning ulang berkala dan monitoring risiko. Environment tidak stabil: control (jadwal, eskalasi). Tim terdistribusi: komunikasi dan monitoring lebih sering. Kepatuhan regulasi: planning dan dokumentasi lebih ketat. Sebut trade-off.
