---
node_id: arsitektur-perangkat-lunak-household
node_para: area
title: Arsitektur perangkat lunak household
type: area
status: draf
source: doc
updated: 2026-11-16
summary: Menjaga prinsip arsitektur platform household: modular monolith, batas domain, logika bisnis lepas dari framework; seluruh pilihan stack masih usulan.
hub: ya
relates: [PRD Family Household Management Platform v1.0, Keputusan terbuka PRD household OD-001 sampai OD-015, Kebutuhan integrasi eksternal household]
---
#household #arsitektur
## Inti
- **Tanggung jawab**: menjaga batas domain yang jelas dan mencegah kompleksitas yang tidak perlu.
- **Prinsip PRD §15.1**: modular monolith, REST API, database relasional, object storage, background job; jangan mulai dengan microservices tanpa alasan operasional.
- **Stack usulan (bukan keputusan)**: Laravel dan PHP, PostgreSQL (MySQL boleh), React dan TypeScript, PWA dulu, Docker, Nginx, Redis, CI/CD. Lihat [[Keputusan terbuka PRD household OD-001 sampai OD-015]].
- **Aturan**: logika bisnis independen dari controller dan komponen frontend framework.
- **Ritme**: belum ditetapkan.
- Perubahan invarian arsitektur hanya lewat ADR yang disetujui pemilik (RULES H9).

## Tanggung jawab
Mengevaluasi tiap perubahan struktural terhadap prinsip di atas dan mencatat keputusan penting sebagai ADR.

## Standar dan ukuran
- Tidak ada polymorphic relation tak terkendali untuk entitas kritis keamanan.
- Batas integrasi eksternal didefinisikan sebelum dipakai.

## Ritme dan tinjauan terakhir
| Kegiatan | Periode | Terakhir |
|---|---|---|
| Tinjau kepatuhan arsitektur | belum ditetapkan | belum pernah |

## Hasil (Express)
Belum ada.
