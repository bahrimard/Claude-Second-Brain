---
node_id: mvp-akuntansi-rumah-tangga
node_para: project
title: MVP akuntansi rumah tangga
type: project
status: draf
source: doc
updated: 2026-11-16
summary: Fase 1 PRD: chart of accounts, pemasukan, pengeluaran, transfer, riwayat, dashboard, laporan dasar, dan impor ekspor Excel; belum berjadwal.
hub: ya
mulai:
selesai:
relates: [PRD Family Household Management Platform v1.0, Skema database household lama 2019, Standar akuntansi household, Fondasi platform household]
---
#household #akuntansi
## Inti
- **Tujuan**: rumah tangga dapat mencatat transaksi dan melihat kondisi keuangan, dengan saldo yang cocok dengan jurnal.
- **Mulai dan selesai**: belum ditentukan, status `draf`. Bergantung pada `Fondasi platform household`.
- **Selesai bila** (kriteria keluar Fase 1 PRD):
  - [ ] Pengguna dapat mencatat transaksi.
  - [ ] Saldo keuangan cocok (rekonsiliasi).
  - [ ] Transfer tidak menggembungkan pemasukan atau pengeluaran.
  - [ ] Impor dan ekspor Excel berjalan.
  - [ ] Laporan dapat ditelusuri ke catatan sumber.
- **Di luar batas**: aset dan penyusutan (Fase 2), budget (belum ada requirement).

## Tujuan
Tulang punggung keuangan platform: double-entry di dalam, pengalaman sederhana di depan.

## Ruang lingkup
### Masuk
- MOD-03 dan bagian keuangan MOD-10 (laporan, impor ekspor, pencarian).
### Keluar
- Aset, penyusutan, penjualan aset, budget.

## Kebutuhan
Akun, transaksi, tampilan pohon, dashboard, dan rekonsiliasi ada di [[Kebutuhan akuntansi rumah tangga]]. Excel, laporan, dan pencarian ada di [[Kebutuhan impor ekspor dan pelaporan household]].

## Jadwal dan tonggak
| Tonggak | Tanggal | Status |
|---|---|---|
| Jadwal belum ditetapkan | | draf |

## Risiko dan keputusan terbuka
- Status `voided` belum didefinisikan terhadap pembalikan lewat compensating entry.
- Tidak ada requirement budget walau ada laporan "Budget vs actual".
- `import_batches` dan `recurring_transactions` belum ada di daftar entitas ([[Tinjauan PRD household v1.0]]).
- Desain data lama tidak boleh dipakai ulang ([[Skema database household lama 2019]]).

## Hasil (Express)
Belum ada.
