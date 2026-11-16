---
node_id: keputusan-terbuka-prd-household
node_para: resource
title: Keputusan terbuka PRD household OD-001 sampai OD-015
type: decision
status: usulan
source: doc
updated: 2026-11-16
summary: Lima belas keputusan teknologi dan produk dari PRD §18; seluruhnya usulan awal dan belum disetujui pemilik (H10).
part_of: [PRD Family Household Management Platform v1.0]
---
#household #keputusan
## Inti
- **Semua berstatus usulan.** PRD sendiri: "Do not treat these proposals as approved." Persetujuan lewat ADR yang disetujui pemilik (H9, H10).
- Keputusan yang paling menentukan skema dan arsitektur: OD-004 (database), OD-005 (arsitektur), OD-006 (double-entry), OD-007 (mata uang).

## Daftar keputusan
| ID | Keputusan | Usulan awal |
|---|---|---|
| OD-001 | Platform produk | Web responsif dan PWA |
| OD-002 | Backend | Laravel |
| OD-003 | Frontend | React dan TypeScript |
| OD-004 | Database | PostgreSQL |
| OD-005 | Arsitektur | Modular monolith |
| OD-006 | Mesin akuntansi | Double-entry |
| OD-007 | Mata uang awal | IDR, siap multi-currency |
| OD-008 | Penyimpanan | Abstraksi kompatibel S3 |
| OD-009 | Autentikasi | Email dan Google OAuth |
| OD-010 | Strategi mobile | PWA dulu |
| OD-011 | Lokasi langsung | Opt-in, berbatas waktu |
| OD-012 | Cadangan media | Arsip cloud mandiri |
| OD-013 | YouTube | Integrasi API resmi |
| OD-014 | Catatan rahasia | Otorisasi tingkat resource |
| OD-015 | Akses warisan | Alur terkontrol dan teraudit |

## Tindak lanjut
- [ ] Pemilik meninjau dan menyetujui satu per satu. Tiap yang disetujui dicatat sebagai ADR dan menjadi invarian di RULES H9 bila menyangkut arsitektur.
