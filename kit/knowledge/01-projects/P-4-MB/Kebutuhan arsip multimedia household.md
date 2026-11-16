---
node_id: kebutuhan-arsip-multimedia-household
node_para: project
title: Kebutuhan arsip multimedia household
type: project
status: usulan
source: doc
updated: 2026-11-16
summary: Ringkasan MOD-09 PRD: tangkap dan unggah media, arsip berbasis aktivitas, galeri, abstraksi penyimpanan cloud, dan antrean unggah lokal.
part_of: [Perencanaan keluarga dan arsip multimedia]
relates: [DevOps dan infrastruktur household]
---
#household #media
## Inti
- **Jenis media**: gambar, video, audio, rekaman suara, dokumen, referensi siaran langsung, tautan eksternal, catatan aktivitas.
- **Tangkap**: unggah dari perangkat dan desktop, kamera, rekam video dan audio, banyak berkas, unggah latar belakang dan dapat dilanjutkan, draf lokal, ekstraksi metadata.
- **Tertaut lewat ID entitas bersama** ke orang, household, acara, agenda, lokasi, aset, relasi, tanggal, album, tag.
- **Galeri**: linimasa, album, per anggota, per acara, per lokasi, pencarian, filter, tag, favorit, komentar, kontrol berbagi.
- **Penyimpanan**: abstraksi bebas vendor (kompatibel S3, Cloudflare R2, AWS S3, GCS, lokal untuk dev); URL bertanda tangan, multipart, thumbnail, transcoding opsional, kuota, retensi, cadangan, verifikasi integritas. Berkas besar tidak disimpan di kolom database relasional.
- **Lokal**: antrean unggah, retry, progres, penanganan konflik, status sinkronisasi; berkas lokal bukan cadangan permanen sebelum unggahan dan verifikasi berhasil.
- **Ditunda**: siaran langsung (mungkin perlu media server). YouTube dibahas di [[Kebutuhan integrasi eksternal household]].
