---
node_id: kebutuhan-relasi-keluarga-dan-household
node_para: project
title: Kebutuhan relasi keluarga dan household
type: project
status: usulan
source: doc
updated: 2026-11-16
summary: Ringkasan MOD-02 PRD: Person, Relationship, dan Household sebagai tiga entitas terpisah, mendukung banyak pasangan, anak, dan household.
part_of: [Fondasi platform household]
relates: [Tata kelola data household]
---
#household #relasi
## Inti
- **Tiga entitas terpisah**: Person (identitas), Relationship (hubungan dua orang), Household (unit domestik); tidak boleh satu tabel, dan dilarang `users.parent_id` atau `users.spouse_id`.
- **Relasi** adalah record antar ID Person: tipe (pasangan, anak, orang tua, tiri, saudara, wali, kustom), arah, tanggal berlaku, status, verifikasi; dua arah harus konsisten.
- **Tanpa batas satu pasangan.** Bedakan biologis, sosial, pernikahan sah, dan keanggotaan household; validasi pernikahan sah mengikuti yurisdiksi.
- **Household**: banyak dewasa, anak, dan administrator; akun, aset, dan privasi sendiri; satu orang boleh di banyak household.
- **Pohon dan undangan**: pohon hierarkis tanpa asumsi biner; undangan lewat email atau tautan dengan persetujuan; anak lewat alur wali.
- **Penerimaan**: keluar household tidak menghapus identitas atau relasi historis dan tidak memindahkan aset pribadi.

## Kriteria penerimaan (PRD §5.6)
- Keluar dari household tidak menghapus identitas dan relasi historis.
- Perubahan keanggotaan tidak memindahkan kepemilikan aset pribadi.
