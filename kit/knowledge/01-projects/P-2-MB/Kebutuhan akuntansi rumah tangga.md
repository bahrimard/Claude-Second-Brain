---
node_id: kebutuhan-akuntansi-rumah-tangga
node_para: project
title: Kebutuhan akuntansi rumah tangga
type: project
status: usulan
source: doc
updated: 2026-11-16
summary: Ringkasan MOD-03 PRD: double-entry di dalam, form sederhana dan lanjutan, tampilan pohon, dashboard, rekonsiliasi, dan jurnal posted yang tidak boleh diubah diam-diam.
part_of: [MVP akuntansi rumah tangga]
relates: [Standar akuntansi household]
---
#household #jurnal
## Inti
- **Dua mode**: cashbook sederhana dan ledger; COA hierarkis per household, dapat diimpor dan berversi.
- **Transaksi**: 12 jenis (pemasukan, pengeluaran, transfer, pembelian, akuisisi aset, dan lain-lain), status draft, pending, posted, voided.
- **Aturan keras**: jurnal posted tidak diubah diam-diam, hanya dibalik dengan compensating entry; debit sama dengan kredit; transfer bukan pemasukan atau pengeluaran; pembelian aset bukan otomatis beban.
- **Form** sederhana dan lanjutan, bisa berpindah mode; **dashboard** pemasukan, pengeluaran, arus kas, kekayaan bersih, tabungan.
- **Rumus**: Kekayaan bersih = Aset − Liabilitas; Arus kas bersih = Masuk − Keluar; Savings rate = (Pemasukan − Pengeluaran) / Pemasukan.
- **Rekonsiliasi**: saldo awal, bank dan kas, penyesuaian, penutupan dan penguncian periode; laporan dapat direproduksi dari jurnal.

## Yang belum jelas
- Arti status `voided`; perlakuan savings rate saat pemasukan nol.
- Tampilan pohon tidak boleh mengizinkan manipulasi record posted yang tidak aman.
