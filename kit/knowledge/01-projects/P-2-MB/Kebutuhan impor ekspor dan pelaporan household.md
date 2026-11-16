---
node_id: kebutuhan-impor-ekspor-dan-pelaporan-household
node_para: project
title: Kebutuhan impor ekspor dan pelaporan household
type: project
status: usulan
source: doc
updated: 2026-11-16
summary: Ringkasan integrasi Excel, laporan keuangan, dan pencarian sadar izin dari PRD §6.7 dan MOD-10.
part_of: [MVP akuntansi rumah tangga]
relates: [Keamanan dan privasi household]
---
#household #laporan
## Inti
- **Impor**: XLSX dan CSV dengan pemetaan kolom, pratinjau, validasi, deteksi duplikat, laporan kesalahan, riwayat impor, dan rollback batch yang belum diposting.
- **Ekspor**: XLSX, CSV, PDF; buku besar, jurnal, neraca, laba rugi, daftar aset, jadwal penyusutan, arus kas. Hierarki akun terjaga dan ID transaksi disertakan.
- **Penerimaan**: transaksi hasil impor harus dapat ditelusuri ke batch asalnya.
- **Laporan keuangan**: neraca, laba rugi, arus kas, pengeluaran bulanan, alokasi per anggota, budget vs actual.
- **Laporan keluarga dan arsip**: direktori household, pohon keluarga, riwayat aktivitas, inventaris media, pemakaian penyimpanan.
- **Pencarian global** harus sadar izin: resource privat dan terbatas tidak bocor lewat saran, autocomplete, indeks, atau jumlah hasil.

## Yang belum jelas
- Tabel `import_batches` belum ada di daftar entitas PRD §15.3.
- Laporan "Budget vs actual" tanpa requirement budget.
