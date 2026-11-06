---
node_id: {{NODE_ID}}
node_para: {{NODE_PARA}}
title: Capture, topik singkat
type: capture
status: mentah
source: hasil
updated: {{TANGGAL}}
summary: Apa yang ditangkap, satu kalimat.
relates: []
---
## Inti
- Satu atau dua butir yang harus diingat. Tandai **pemilik memutuskan** atau **usulan asisten**.

## Mentah
Tempel apa adanya: pesan, temuan, ide, tautan. Tidak perlu rapi.

## Tindak lanjut saat review
Pilih satu: jadi proyek (P), area (A), atau resource (R), arsip, atau tetap di inbox. Bila jadi catatan PARA, beri nama file yang deskriptif dan tautkan dari ringkasan foldernya. Folder capture yang sudah diproses dipindah utuh ke `04-archives` (`brain.py arsip`) dengan status `superseded`.

<!--
Berkas ini ada di 00-inbox/I-KODE-YYYYMMDD-HHMM (satu folder per topik, timestamp = saat dibuat) dan bernama "YYYY-MM-DD topik"
(dibuat oleh `brain.py baru capture KODE "topik"`). Tambahan yang berkaitan ditambahkan (append) di sini; topik yang berbeda
atau tidak terkait membuat folder baru.

Tag (opsional, dimensi bukan kategori, maksimal 5): satu baris hashtag di baris pertama isi catatan, tepat di bawah ---, mis.
#idempotensi #keuangan #fondasi. Kategori sudah dijawab folder PARA; tag menjawab "dari sisi apa catatan ini perlu ditemukan".
Hindari tag umum (mis. #penting, #backend untuk semua catatan backend): terlalu umum berarti kategori.
-->
