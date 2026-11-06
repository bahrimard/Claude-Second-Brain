---
node_id: {{NODE_ID}}
node_para: {{NODE_PARA}}
title: {{NAMA}}
type: area
status: draf
source: rekomendasi
updated: {{TANGGAL}}
summary: Satu atau dua kalimat, maksimal 220 karakter. Inilah yang dibaca agen lebih dulu (lapis distilasi 1).
depends_on: []
relates: []
---
## Inti
- Maksimal 5 sampai 7 butir. Tebalkan kalimat yang paling penting (lapis distilasi 2).
- Tulis keputusan dan angka, bukan narasi.

## Detail
Isi lengkap. Tautkan catatan lain dengan nama filenya di dalam kurung siku ganda, seperti di Obsidian.

<!--
Berkas detail ini ada di folder P-n-KODE, A-n-KODE, atau R-n-KODE, di tingkat yang sama dengan ringkasan folder itu.
Nama file = id catatan: deskriptif, unik di seluruh vault, tanpa kode dan tanpa karakter \ / : * ? " < > | # [ ] ^ , ;
Ringkasan folder wajib menautkannya dari sebuah kalimat (teknik Organize).

Nilai yang valid (dicek brain.py check):
type: project | area | resource | decision | risk | capture | archive | regulation | standard | method | glossary
status: aktif | draf | usulan | final | superseded | mentah
source: doc (dari dokumen sumber) | rekomendasi | asumsi | hasil (fakta yang diamati)
relasi: depends_on part_of relates decides mitigates blocks supersedes implements amends maps_to
        (isi dengan nama file; pisahkan dengan koma)
opsional: hub: ya (hanya ringkasan folder; tepat satu per folder P/A/R)
          verified: tanggal ISO terakhir dicek ke sumber resmi, atau belum (wajib untuk type regulation)
          mulai, selesai: tanggal ISO (ringkasan proyek; wajib bila status aktif)
node_id: slug stabil (huruf kecil, angka, tanda hubung), unik, tidak berubah walau file diganti nama. node_para: jenis PARA sesuai folder
(project, area, resource, inbox, archive). Salin dari template lalu jalankan `brain.py sinkron`: node_id yang kosong diisi dari nama file,
node_para diselaraskan dengan folder. `brain.py arsip` menyelaraskan node_para sendiri.

Tag (opsional, dimensi bukan kategori, maksimal 5): satu baris hashtag di baris pertama isi catatan, tepat di bawah ---, mis.
#idempotensi #keuangan #fondasi. Kategori sudah dijawab folder PARA; tag menjawab "dari sisi apa catatan ini perlu ditemukan".
Hindari tag umum (mis. #penting, #backend untuk semua catatan backend): terlalu umum berarti kategori.
-->
