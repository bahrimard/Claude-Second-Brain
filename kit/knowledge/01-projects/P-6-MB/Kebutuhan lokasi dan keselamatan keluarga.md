---
node_id: kebutuhan-lokasi-dan-keselamatan-keluarga
node_para: project
title: Kebutuhan lokasi dan keselamatan keluarga
type: project
status: usulan
source: doc
updated: 2026-11-16
summary: Ringkasan MOD-07 PRD: berbagi lokasi opt-in dan berbatas waktu, manajemen persetujuan, riwayat lokasi yang dikonfigurasi, dan aksi darurat.
part_of: [Keselamatan keluarga dan integrasi eksternal]
relates: [Keamanan dan privasi household]
---
#household #persetujuan
## Inti
- **Fitur**: lokasi langsung, lokasi terakhir, riwayat (bila diaktifkan eksplisit), durasi berbagi, peta household, status ketersediaan, lokasi darurat; geofence dan baterai ditunda.
- **Persetujuan**: diaktifkan eksplisit oleh pengguna atau wali, terlihat oleh yang berbagi, berbatas waktu atau terus-menerus atas pilihan eksplisit, dapat dicabut, terbatas pada penonton berwenang. **Tidak boleh mendukung pelacakan diam-diam.**
- **Anak di bawah umur**: kebijakan sesuai usia dan dikendalikan wali.
- **Riwayat**: lintang, bujur, akurasi, waktu, perangkat sumber, konteks berbagi; retensi dapat dikonfigurasi.
- **Darurat**: bagikan lokasi ke kontak tepercaya, kirim notifikasi darurat, buka kontak darurat, catat insiden.
- **Harus menangani**: izin GPS ditolak, pembatasan baterai, kehilangan jaringan, batasan eksekusi latar belakang.

## Yang belum jelas
- Tabel consent khusus belum ada; PRD hanya menyebut `location_permissions`.
