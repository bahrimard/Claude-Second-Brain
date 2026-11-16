---
node_id: kebutuhan-integrasi-eksternal-household
node_para: project
title: Kebutuhan integrasi eksternal household
type: project
status: usulan
source: doc
updated: 2026-11-16
summary: Ringkasan batas integrasi PRD: YouTube lewat OAuth Google resmi, Google Calendar, penyimpanan cloud, email, push, peta, dan impor ekspor akuntansi.
part_of: [Keselamatan keluarga dan integrasi eksternal]
relates: [Arsitektur perangkat lunak household]
---
#household #integrasi
## Inti
- **YouTube**: hubungkan akun lewat OAuth Google resmi; pilih atau unggah video lewat YouTube Data API; atur judul, deskripsi, privasi (private, unlisted, public); tautkan ke aktivitas keluarga; simpan ID dan URL; lacak status; tangani kegagalan dan kuota. Unggah otomatis wajib otorisasi eksplisit dan API resmi.
- **YouTube bukan satu-satunya cadangan**: berkas asli tetap di arsip aplikasi sesuai kebijakan retensi.
- **Batas integrasi yang disiapkan**: Google OAuth, Google Calendar, YouTube Data API, penyimpanan cloud, penyedia email, push, peta dan geolokasi, impor ekspor akuntansi eksternal.
- **Siaran langsung**: kemampuan masa depan, mungkin butuh penyedia streaming atau media server khusus.
- **Penerimaan Fase 5**: integrasi memakai API resmi; unggahan dapat diulang dan diaudit.
- Layanan eksternal yang gagal harus ditangani dengan baik (PRD §17.3).
