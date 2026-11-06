---
node_id: met-qa-fondasi
node_para: resource
title: Fondasi pengujian untuk QA Lead (CTFL)
type: method
status: aktif
source: rekomendasi
updated: 2026-10-30
summary: Istilah dasar CTFL yang dipakai Lead: tujuh prinsip, aktivitas test process, verifikasi lawan validasi, isi test plan, entry/exit criteria, DoR/DoD, prioritisasi, quadrants, CM, independensi.
part_of: [QA Lead dan manajemen pengujian]
relates: [Test process dan konteks pengujian (planning monitoring completion), Risk-based testing untuk QA Lead, Strategi pengujian - piramida dan teknik desain tes, Glosarium istilah yang mirip tapi beda]
---
## Inti
- **Tujuh prinsip**: testing menunjukkan adanya defect (bukan ketiadaannya); exhaustive testing mustahil; early testing hemat; defect berkelompok; tests wear out; bergantung konteks; absence-of-defects fallacy.
- Prinsip 2 dan 4 melandasi **risk-based testing**; prinsip 3, shift-left dan business case; prinsip 6, jawaban "tergantung konteks".
- **Lead memegang** planning, monitoring dan control, completion; analysis sampai execution umumnya tester sesuai prioritas risiko.
- **Exit criteria** dua jenis: ukuran ketuntasan (coverage, defect terbuka, density) dan biner ya/tidak. **Kehabisan waktu atau anggaran sah** bila stakeholder meninjau dan menerima risikonya.
- Agile: exit criteria setara **Definition of Done**; entry criteria story setara **Definition of Ready**.
- Piramida dan quadrants jadi **checklist cakupan**: tiap kuadran relevan punya pemilik dan jadwal.

## Detail
### Aktivitas test process **[Silabus CTFL]**
Planning, monitoring dan control, analysis, design, implementation, execution, completion. Sering iteratif atau paralel; disesuaikan (tailoring) dengan SDLC.

### Istilah dasar
- **Verifikasi**: memenuhi persyaratan yang dispesifikasikan. **Validasi**: memenuhi kebutuhan pengguna di lingkungan operasi. **Statis**: tanpa menjalankan perangkat lunak. **Dinamis**: menjalankannya.
- **Testing bukan debugging**: testing memicu failure atau menemukan defect, debugging mencari dan menghapus penyebab.
- **Level**: component, component integration, system, system integration, acceptance (UAT dan operational). **Type**: functional, non-functional, black-box, white-box; confirmation dan regression terkait perubahan.
- Semua type bisa di semua level, tetapi kombinasi yang tepat menentukan efektivitas: maintainability lewat static analysis atau review, performance lewat scripted system test, usefulness lewat acceptance test manual bersama pengguna.

### Isi test plan **[Silabus CTFL]**
Konteks (scope, objective, test basis); asumsi dan kendala; stakeholder (peran, kebutuhan rekrutmen atau pelatihan); komunikasi; risk register (product dan project risk); test approach (level, type, teknik, deliverable, entry/exit, independensi, metrik, data dan environment, deviasi dari policy); anggaran dan jadwal. Fungsi: dokumentasi cara mencapai objective, alat komunikasi, bukti kepatuhan pada policy.

### Entry criteria
Prasyarat memulai aktivitas: sumber daya tersedia (orang, tool, environment, data, anggaran, waktu), testware tersedia (test basis yang testable, test case), kualitas awal test object (mis. smoke test lulus).

### Prioritisasi test case
| Strategi | Urut berdasarkan |
|---|---|
| Risk-based | Risiko terpenting dulu |
| Coverage-based | Coverage terbesar dulu, atau additional coverage |
| Requirements-based | Prioritas requirement dari stakeholder |

Dependensi antar test dan ketersediaan resource bisa memaksa urutan berbeda dari yang ideal.

### Testing quadrants (Marick dan Crispin)
| Kuadran | Orientasi | Isi | Otomasi |
|---|---|---|---|
| Q1 | Teknologi, mendukung tim | Component dan component integration test | Otomatis, masuk CI |
| Q2 | Bisnis, mendukung tim | Functional, story test, prototipe UX, API test | Manual atau otomatis |
| Q3 | Bisnis, mengkritisi produk | Exploratory, usability, UAT | Sering manual |
| Q4 | Teknologi, mengkritisi produk | Smoke, non-functional (kecuali usability) | Sering otomatis |

Piramida lapisan tes ada di [[Strategi pengujian - piramida dan teknik desain tes]]: makin tinggi lapisan, makin rendah granularity dan isolasi, makin lama eksekusi.

### Configuration management
Work product (plan, strategy, condition, case, script, result, log, report) adalah configuration item: unik, ber-versi, terlacak, saling terkait. Item yang disetujui menjadi **baseline** yang berubah hanya lewat change control formal, bisa dikembalikan untuk mereproduksi hasil. CI/CD biasanya memuat CM otomatis.

### Independensi dan whole team
Independensi punya manfaat (perspektif beda, objektivitas) dan kekurangan (isolasi, komunikasi buruk); tingkatnya dipengaruhi risk level. **Whole team approach**: seluruh tim bertanggung jawab atas kualitas.
