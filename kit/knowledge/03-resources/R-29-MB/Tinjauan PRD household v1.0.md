---
node_id: tinjauan-prd-household-v1-0
node_para: resource
title: Tinjauan PRD household v1.0
type: resource
status: usulan
source: rekomendasi
updated: 2026-11-16
summary: Temuan tinjauan PRD v1.0 terhadap konvensi kit dan skema 2019: pemetaan penamaan, penomoran ganda, entitas hilang, dan konflik desain.
part_of: [PRD Family Household Management Platform v1.0]
relates: [Skema database household lama 2019]
---
#household #tinjauan
## Inti
- **Usulan asisten**: §13 PRD disamakan ke kit; tabel pemetaan di bawah.
- PRD punya penomoran ganda (14.1, 15.1, 15.2, 15.3 muncul dua kali) dan tanpa ID requirement, padahal menuntut traceability.
- Entitas hilang untuk requirement yang ada: `import_batches`, `recurring_transactions`, consent, rekonsiliasi, dan modul Documents.
- Konflik desain terbuka: E2EE catatan rahasia lawan emergency access; klasifikasi data 5 level lawan privasi catatan 4 level.
- Skema 2019 tidak cocok jadi fondasi: [[Skema database household lama 2019]].

## Pemetaan PRD ke konvensi kit
| PRD | Kit |
|---|---|
| `01-PROJECTS/PRJ-001..010` (per modul) | `P-n-MB`, 6 proyek per fase, status `draf` (H23) |
| `02-AREAS/AREA-001..007` | `A-1..7-MB` |
| `03-RESOURCES/RES-001..007` | `R-n-MB`; PRD sendiri jadi R-29 |
| `05-SYSTEM/*` | `RULES.md`, `_panduan/`, `_templates/` yang sudah ada |
| `## DISTILL` 7 bagian di akhir | `summary` dan `## Inti` di atas (H25) |
| Nama `[TYPE]-[ID]-DESKRIPSI.md` | Nama deskriptif unik, `node_id` di frontmatter (H22) |
| Inbox dengan note ID | `I-KODE-YYYYMMDD-HHMM` (H4) |
| Baca file langsung (§16.1) | Lewat graf, pindai folder dengan konfirmasi (H1, H2) |

## Celah di dalam PRD
- Tidak ada requirement untuk budget, padahal ada laporan "Budget vs actual" dan tabel `budgets`.
- Status `voided` (§6.3) tidak didefinisikan, sementara pembalikan memakai compensating entry.
- E2EE catatan rahasia lawan "emergency access tidak boleh bypass enkripsi": mekanisme kunci belum ditentukan.
- Klasifikasi PUBLIC sampai HIGHLY_SENSITIVE (§8.3) tidak dipetakan ke empat level privasi catatan (§8.2).
- Target kinerja memakai "expected load" tanpa angka; tidak ada availability, RPO, atau RTO.
- Rumus harga jual minimum: belum jelas apakah selling costs sudah termasuk fee. Savings rate belum menangani income nol.
- Roadmap tanpa tanggal, jadi proyek hanya bisa `draf` (H23).

## Tindak lanjut
- [ ] Pemilik memutuskan celah di atas sebelum fase terkait dimulai.
- [ ] Tambahkan ID requirement saat PRD direvisi ke v1.1.
