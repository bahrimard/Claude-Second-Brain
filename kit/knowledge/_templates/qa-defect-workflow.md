# Defect Workflow & Defect Report Standard — [Proyek]

> Berbasis CTAL-TM §2.3 dan CTFL §5.5. Mulai dari workflow sederhana; tambah state hanya bila
> memberi nilai nyata. Skala severity/priority adalah **keputusan proyek/organisasi**; isi sesuai
> kesepakatan, jangan memakai skala karangan.

## 1. Workflow (sederhana)

```mermaid
stateDiagram-v2
    [*] --> OPEN
    OPEN --> IN_PROGRESS: diterima & dianalisis
    OPEN --> REJECTED: tidak valid / duplikat / test salah
    IN_PROGRESS --> RESOLVED: diperbaiki, siap retest
    IN_PROGRESS --> REJECTED: bukan defect
    RESOLVED --> CLOSED: confirmation test lulus
    RESOLVED --> OPEN: confirmation test gagal (re-open)
    REJECTED --> CLOSED: penolakan diakui
    REJECTED --> OPEN: penolakan dibantah
    CLOSED --> [*]
```

Catatan sumber: silabus (Figure 2) hanya menggambarkan alur OPEN → IN PROGRESS → RESOLVED → CLOSED dengan
REJECTED. Transisi balik (retest gagal → OPEN, penolakan dibantah → OPEN, REJECTED → CLOSED) pada diagram di
atas adalah **usulan [Praktik]** agar tiap state punya >1 transisi keluar; sesuaikan dengan proses tim.

Perluasan opsional yang disebut silabus: RE-OPENED · ACCEPTED · CLARIFICATION · DEFERRED.

## 2. State, pemilik, transisi
| State | Pemilik | Tugas | Transisi keluar | Atribut wajib saat transisi |
|---|---|---|---|---|
| OPEN | Triage / developer | Validasi, klasifikasi, tetapkan prioritas | IN PROGRESS · REJECTED | Severity, priority, owner |
| IN PROGRESS | Developer | Analisis dan perbaikan | RESOLVED · REJECTED | Root cause, fase pengenalan |
| REJECTED | Pelapor/tester | Tinjau alasan penolakan | CLOSED · OPEN | Alasan (duplikat / false positive / invalid / test salah) |
| RESOLVED | Tester | Confirmation test | CLOSED · OPEN | Hasil retest, versi/environment |
| CLOSED (terminal) | — | — | — | Reason for closure |

Checklist praktik baik: workflow organisasi-wide bila memungkinkan · duplikat/false-positive
terpisah atau REJECTED + alasan · satu state terminal dengan reason · nama state konsisten dengan
entitas lain · state berurutan beda pemilik · tiap state non-terminal punya >1 transisi keluar ·
atribut wajib dibatasi.

## 3. Defect report: atribut
**Wajib:** judul ringkas · deskripsi + langkah reproduksi · severity · priority.
**Otomatis/standar:** ID unik · tanggal-waktu · pelapor · proyek & fase SDLC ditemukan · state ·
owner · riwayat perubahan · referensi (test case, defect terkait).
**Membantu resolusi:** komponen/subsistem · test item & versi · environment · expected vs actual · bukti (log, screenshot, rekaman).
**Untuk analisis & improvement:** tipe defect (taksonomi) · work product & fase pengenalan · karakteristik
kualitas terdampak · root cause · workaround · requirement terdampak.

| Skala | Definisi (TBD, sepakati) |
|---|---|
| Severity | |
| Priority | |

## 4. Triage / defect management committee
- Peserta: test manager/lead, development, product owner/product management, supplier (bila ada), stakeholder lain
- Frekuensi dan durasi (Agile: lebih sering, lebih singkat):
- Keputusan: valid? diperbaiki (oleh siapa)? ditolak? ditunda? — berdasarkan manfaat, risiko, biaya
- Kewenangan keputusan akhir prioritas:

## 5. Kapan wajib membuat report (Agile)
Defect yang: memblokir aktivitas sprint dan tidak dapat segera diperbaiki · tidak selesai di iterasi/hari
yang sama (aturan tim) · harus diselesaikan bersama tim lain · harus diselesaikan supplier · report-nya diminta
eksplisit. Defect yang tak selesai di iterasi masuk product backlog.

## 6. Hybrid / multi-tim
- Tool: satu tool, atau sinkronisasi (otomatis bila memungkinkan):
- Prioritisasi: PO terlibat, siapa pemegang keputusan akhir:
- Transparansi rencana (dashboard / backlog bersama):

## 7. Metrik dan peninjauan
Defect terakumulasi vs diselesaikan · rincian per komponen/sumber/level/severity/root cause/status ·
re-opened (kualitas debugging) · duplikat+rejected (kualitas report) · fase pengenalan vs deteksi
(phase containment) · cluster analysis. Ditinjau di: [rapat/retro].
