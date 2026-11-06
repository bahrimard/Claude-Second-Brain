---
node_id: met-qa-defect-management
node_para: resource
title: Defect management untuk QA Lead (workflow, triage, data improvement)
type: method
status: aktif
source: rekomendasi
updated: 2026-10-30
summary: Merancang defect workflow sederhana dan konsisten, triage lintas fungsi, penyesuaian Agile dan hybrid, atribut report, dan memakai data defect (fase, root cause, cluster) untuk process improvement.
part_of: [QA Lead dan manajemen pengujian]
relates: [Metrik dan pelaporan pengujian, Perbaikan proses pengujian (IDEAL TMMi RCA GQM retrospective), Memilih dan mengelola test tool (seleksi ROI lifecycle), Cost of quality dan business case pengujian, Skenario uji - normal anomaly dan abnormal flow, Glosarium istilah yang mirip tapi beda]
---
## Inti
- **Satu workflow sederhana dan konsisten** lebih baik daripada workflow rumit. Atribut wajib dibatasi pada yang bernilai substansial.
- Dasar: OPEN, IN PROGRESS, RESOLVED, CLOSED, dengan cabang REJECTED. State terminal tunggal (CLOSED) dengan reason for closure.
- **Duplikat dan false positive** direpresentasikan terpisah atau sebagai REJECTED dengan alasan; berguna menilai kualitas proses test.
- Lead adalah **advokat** proses dan tool defect management; **jangan berhenti melacak defect demi efisiensi** karena data improvement hilang.
- Keputusan **defect mana diperbaiki** diambil lintas fungsi (komite atau triage) menimbang manfaat, risiko, biaya.
- Skala severity dan priority adalah **keputusan organisasi atau proyek**; jangan mengarang. Jangan menyebut defect "confirmed" tanpa bukti reproduksi.

## Detail
### Istilah dan lifecycle **[Silabus]**
Standar lain memakai incident (ISO/IEC/IEEE 29119-3) atau anomaly (TMAP): di awal belum tentu diketahui apakah selisih disebabkan defect, kegagalan otomasi, salah paham tester, false positive, atau change request. Makin dini defect dihapus makin rendah cost of quality; minimum saat dihapus di fase yang sama dengan fase ia diperkenalkan (perfect phase containment). Tes gagal tidak selalu menghasilkan report (mis. TDD sebelum komponen selesai).

| State | Arti |
|---|---|
| OPEN (NEW) | Report dibuat |
| IN PROGRESS | Dianalisis atau diperbaiki |
| REJECTED | Ditolak pemroses dengan alasan (tidak valid, test salah, duplikat) |
| RESOLVED (FIXED, READY FOR RETEST) | Tester menjalankan confirmation test |
| CLOSED | Terminal; setelah confirmation sukses atau penolakan diakui |

Perluasan umum: RE-OPENED, ACCEPTED, CLARIFICATION, DEFERRED. Workflow Agile sering lebih sederhana. Template: `_templates/qa-defect-workflow`.

### Praktik baik merancang workflow
1. Definisikan organisasi-wide bila mungkin.
2. Duplikat dan false positive sebagai state terpisah atau REJECTED beralasan.
3. Satu state terminal dengan reason for closure.
4. Nama state selaras dengan entitas analog (user story, test task).
5. State berurutan dimiliki **peran berbeda**; bila sama, ada alasan (mis. mengukur waktu).
6. Tiap state non-terminal punya **lebih dari satu transisi keluar**.
7. Atribut wajib saat transisi dibatasi pada yang bernilai.

### Cross-functional dan triage
Tim lintas fungsi (komite defect): test manager, development, supplier, project management, product owner. Menentukan valid atau tidak, diperbaiki (oleh siapa), ditolak, atau ditunda, lalu prioritas relatif terhadap tugas lain, sering di triage meeting. Test manager memberi informasi objektif tentang kepentingan relatif. Proyek sangat besar membenarkan defect manager penuh waktu. Tool bukan pengganti komunikasi, komite bukan pengganti tool yang baik.

### Agile
Lebih ringan; tim yang saling dekat sering bertukar info tanpa report. **Report tetap dibuat untuk**: defect yang memblokir sprint dan tak bisa diperbaiki dalam tim; yang tak selesai dalam iterasi (masuk product backlog); yang harus diselesaikan tim lain atau supplier; yang diminta eksplisit. Formalitas ditentukan co-location, zona waktu, jumlah tim, kematangan, ukuran, risiko produk, regulasi; keputusan tim didokumentasikan.

### Tantangan hybrid
| Tantangan | Anjuran |
|---|---|
| Keselarasan atribut dan tool | Idealnya satu tool; bila beda, sinkronkan (sebaiknya otomatis) |
| Prioritisasi defect | Libatkan product owner; rapat defect lebih sering tetapi singkat; kadang kelompok kecil memutuskan |
| Transparansi plan pengembangan baru lawan perbaikan defect | Satu rencana proyek, anggota tim sequential ikut pertemuan Agile, dashboard atau backlog |

### Atribut report
- **Wajib umumnya**: judul ringkas, deskripsi rinci (idealnya langkah reproduksi), severity, priority.
- **Biasanya dari tool**: ID, waktu, pelapor, proyek dan fase ditemukan, state, owner, riwayat, referensi (test case, defect terkait).
- **Menurut tujuan**: membantu resolusi (komponen, rilis, environment, expected lawan actual, bukti); menilai status proyek (risiko, biaya memperbaiki, workaround, requirement terdampak); menilai kualitas increment (tipe defect, work product tempat diperkenalkan, karakteristik kualitas); menilai kapabilitas proses (fase pengenalan, deteksi, penghapusan, root cause).
- Kumpulkan hanya yang dibutuhkan; atribut tambahan menambah waktu pelaporan dan membingungkan. Defect non-fungsional butuh info tambahan (mis. kondisi beban).

### Data defect untuk improvement
| Data | Dipakai untuk |
|---|---|
| Fase pengenalan, deteksi, penghapusan | Phase containment, cost of quality, efektivitas deteksi per fase |
| Fase pengenalan | Fase dengan defect terbanyak, pencegahan terarah |
| Root cause | Perbaikan proses yang mengurangi total defect |
| Lokasi defect | Cluster analysis, input risk-based testing, refactoring |
| Defect re-opened | Kualitas debugging |
| Duplikat dan rejected | Kualitas pembuatan report |

### Prosedur menerapkan **[Praktik]**
1. Konteks: SDLC, jumlah tim dan supplier, tool, regulasi, kebutuhan pelaporan.
2. Workflow sederhana; tambah state hanya bila bernilai; diagram state dengan owner per state.
3. Atribut minimum plus yang dipakai untuk metrik; definisikan severity dan priority serta siapa menetapkan.
4. Peran: pengisi, triase, perbaikan, retest, penutupan; frekuensi triage; komposisi komite; eskalasi.
5. Kriteria pembuatan report (Agile): kapan cukup percakapan, kapan wajib report.
6. Hubungkan tool ke test case dan requirement untuk traceability.
7. Pilih metrik ([[Metrik dan pelaporan pengujian]]); sosialisasi; tinjau di retrospective (duplikat, rejected, re-opened tinggi berarti perbaiki kualitas report atau debugging).
8. Kualitas report: judul spesifik, langkah reproduksi terurut, expected lawan actual, environment dan versi, bukti.
