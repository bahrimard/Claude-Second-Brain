---
node_id: kebutuhan-aset-dan-penyusutan-household
node_para: project
title: Kebutuhan aset dan penyusutan household
type: project
status: usulan
source: doc
updated: 2026-11-16
summary: Ringkasan MOD-04 PRD: registri aset, penyusutan garis lurus dan saldo menurun, tiga konsep nilai, kebijakan harga minimum, dan jurnal pelepasan.
part_of: [Aset dan penyusutan household]
relates: [Standar akuntansi household]
---
#household #penyusutan
## Inti
- **Registri aset** per household: nama, kategori, pemilik, tanggal dan harga beli, biaya akuisisi, nilai buku, taksiran nilai pasar, umur manfaat, nilai sisa, metode, kondisi, garansi, lokasi, serial, foto, struk, riwayat perawatan, status pelepasan.
- **Metode**: garis lurus, saldo menurun, saldo menurun ganda (opsional), penyesuaian manual; unit produksi ditunda.
- **Rumus**: Penyusutan tahunan = (Biaya akuisisi − Nilai sisa) / Umur manfaat; bulanan = tahunan / 12; Nilai buku = Biaya akuisisi − Akumulasi penyusutan − Penurunan nilai.
- **Aturan**: nilai buku tidak turun di bawah nilai sisa pada penyusutan normal; penyusutan berhenti setelah pelepasan; jadwal dapat diaudit; perubahan umur manfaat atau nilai sisa berversi.
- **Tiga konsep yang tidak boleh dicampur**: nilai buku akuntansi, taksiran nilai pasar, dan harga impas ekonomi.
- **Harga jual bruto minimum** = (Target pemulihan + Biaya jual) / (1 − Persentase fee).
- **Kebijakan target**: pulihkan nilai buku, biaya perolehan, biaya perolehan plus biaya kepemilikan, nilai pasar, atau target kustom. Sistem tidak boleh mengklaim nilai buku sama dengan nilai pasar atau bahwa harga itu menjamin tidak rugi.
- **Contoh PRD (dihitung ulang, benar)**: laptop Rp15.000.000, umur 5 tahun, nilai sisa Rp1.500.000, dimiliki 2 tahun: penyusutan Rp2.700.000 per tahun, akumulasi Rp5.400.000, nilai buku Rp9.600.000.
- **Asisten penjualan**: tampilkan harga beli, akumulasi, nilai buku, nilai pasar, fee, harga minimum, harga listing, laba atau rugi, biaya perawatan; catat pembeli, harga, fee; hasilkan jurnal pelepasan.
