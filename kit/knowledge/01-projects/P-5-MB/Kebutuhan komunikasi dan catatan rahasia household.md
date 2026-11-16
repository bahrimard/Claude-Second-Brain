---
node_id: kebutuhan-komunikasi-dan-catatan-rahasia-household
node_para: project
title: Kebutuhan komunikasi dan catatan rahasia household
type: project
status: usulan
source: doc
updated: 2026-11-16
summary: Ringkasan MOD-05 PRD: chat satu lawan satu dan grup dengan keanggotaan eksplisit, serta catatan rahasia dengan empat level privasi dan lima klasifikasi data.
part_of: [Komunikasi dan warisan keluarga]
relates: [Keamanan dan privasi household]
---
#household #catatan-rahasia
## Inti
- **Chat**: satu lawan satu, grup household, grup keluarga, grup kustom; teks, gambar, video, dokumen, suara; balasan, reaksi, edit dengan metadata audit, hapus sesuai retensi, read receipt opsional, push, pencarian. Setiap percakapan punya keanggotaan dan izin eksplisit.
- **Catatan rahasia** untuk diari, informasi keuangan, pengingat privat, catatan keluarga sensitif.
- **Empat level privasi**: Private (pemilik saja), Selected users, Household restricted (peran tertentu), Shared (anggota berwenang).
- **Wajib**: enkripsi at-rest dan in-transit, kontrol akses, riwayat akses, kedaluwarsa opsional, berbagi aman, pencabutan, E2EE opsional.
- **Tidak boleh bocor** lewat pencarian atau dasbor household biasa.
- **Klasifikasi setiap resource**: PUBLIC, HOUSEHOLD, RESTRICTED, PRIVATE, HIGHLY_SENSITIVE; otorisasi dicek di setiap request API.

## Yang belum jelas
- Pemetaan empat level privasi ke lima klasifikasi belum ada.
- Interaksi E2EE dengan pencarian dan akses darurat.
