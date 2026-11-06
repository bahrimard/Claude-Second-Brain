---
node_id: {{NODE_ID}}
node_para: {{NODE_PARA}}
title: {{NAMA}}
type: project
status: draf
source: asumsi
updated: {{TANGGAL}}
summary: Satu kalimat: apa yang dibangun atau dicapai, untuk siapa, dan kapan selesai.
hub: ya
mulai: {{TANGGAL}}
selesai:
relates: []
---
## Inti
- **Tujuan**: satu kalimat yang bisa diuji. Bila belum jelas, proyek ini adalah proyek penentuan tujuan (mirip menyusun OKR) dan tujuannya memang menemukan tujuan.
- **Mulai dan selesai**: tanggal ISO di frontmatter. Status `aktif` wajib punya keduanya; yang belum jelas tetap `draf` (belum menjadi proyek).
- **Selesai bila**: 3 sampai 5 butir yang bisa dicentang.
- **Di luar batas**: yang sengaja tidak dikerjakan.

## Tujuan
Mengapa proyek ini ada dan hasil akhir yang diinginkan.

## Ruang lingkup
### Masuk
- ...
### Keluar
- ...

## Kebutuhan
Peras jadi satu dua kalimat, lalu pecah detailnya ke file lain di folder ini dengan tautan di dalam kalimat, contoh (tulis tautannya tanpa tanda kutip balik): `pada pengembangan fondasi terdapat [[kebutuhan dasar sistem]]`. Satu tautan, satu file di tingkat yang sama dengan ringkasan ini.

## Jadwal dan tonggak
| Tonggak | Tanggal | Status |
|---|---|---|

## Risiko dan keputusan terbuka
- ...

## Hasil (Express)
Tautan ke artefak hasil kerja: kode (repositori di folder ini), tampilan UI, hasil hit endpoint, regresi.

<!--
Folder ini bernama P-n-KODE (dibuat oleh `brain.py baru proyek KODE "Nama"`). Nama file ini adalah nama proyek, tanpa kode.
Selesai atau tidak relevan: `brain.py arsip P-n-KODE` memindahkan folder utuh ke 04-archives dengan nama tetap.

Tag (opsional, dimensi bukan kategori, maksimal 5): satu baris hashtag di baris pertama isi catatan, tepat di bawah ---, mis.
#idempotensi #keuangan #fondasi. Kategori sudah dijawab folder PARA; tag menjawab "dari sisi apa catatan ini perlu ditemukan".
Hindari tag umum (mis. #penting, #backend untuk semua catatan backend): terlalu umum berarti kategori.
-->
