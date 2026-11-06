---
node_id: reg-pdp-lembaga-pdp-status
node_para: resource
title: Perpres Lembaga PDP (pembentukan lembaga pengawas UU PDP)
type: regulation
status: draf
source: asumsi
updated: 2026-10-30
verified: belum
summary: Perpres pembentuk Lembaga PDP (amanat UU 27/2022) belum terkonfirmasi terbit per 2026-11-05; berita September 2026 menyebut sudah ditandatangani, tetapi teks resmi di JDIH belum ditemukan.
part_of: [Regulasi PDP ITE dan PSTE]
relates: [UU 27 2022 pelindungan data pribadi, PP 33 2026 peraturan pelaksanaan UU PDP, Ringkasan kewajiban PDP ITE dan PSTE untuk perancang sistem keuangan]
amends: []
supersedes: []
depends_on: [UU 27 2022 pelindungan data pribadi]
---
## Inti
- **Amanat** (UU 27/2022 Pasal 58-60): lembaga pelindungan data **ditetapkan Presiden** dan diatur Perpres; tugasnya kebijakan, pengawasan, dan sanksi administratif.
- **Status: belum terbit, masih rancangan.** Tidak ada Perpres bernomor per 2026-10-30; bukti lemah karena portal tertinggal.
- Berita 28 Oktober 2026 menyebut harmonisasi selesai, tinggal keputusan Presiden. Surat KemenPAN-RB 20 Mei 2026 hanya pengiriman rancangan, **bukan penetapan**. Kabar penandatanganan saling bertentangan dan tanpa nomor.
- **Uji materi MK** (236/PUU-XXIV/2026) belum diputus. Target sebelumnya meleset berkali-kali.
- **Sementara itu** Komdigi menyatakan fungsi PDP tetap dijalankan; ini pernyataan pejabat, bukan ketentuan tertulis.

## Detail
### Kewajiban kunci untuk penyelenggara sistem
Tidak ada kewajiban langsung dari rancangan ini. Dampaknya tidak langsung:
| Hal yang bergantung pada lembaga | Dampak praktis |
|---|---|
| Notifikasi kegagalan ke "lembaga" (UU Pasal 46) | Alamat dan format pelaporan belum pasti; siapkan prosedur generik |
| Penilaian syarat transfer lintas negara (UU Pasal 60 huruf f) dan penetapan kecukupan yurisdiksi | Jalur "kecukupan" belum bisa dipakai; andalkan kontrak atau persetujuan |
| Penjatuhan sanksi administratif (UU Pasal 57 ayat 4) | Sanksi administratif oleh lembaga belum bisa dijatuhkan; pidana dan gugatan perdata tetap berjalan |
| Ketentuan teknis turunan yang diserahkan ke lembaga | Menunggu; ikuti PP |

### Riwayat dan hubungan
- Amanat: [[UU 27 2022 pelindungan data pribadi]]; pelaksana: [[PP 33 2026 peraturan pelaksanaan UU PDP]].
- Jangan menyimpulkan bahwa ketiadaan lembaga berarti bebas kewajiban: kewajiban UU dan PP mengikat, hanya penegakan administratifnya belum berjalan.

### Implikasi arsitektur dan operasi
- Rancang pelaporan insiden agar tujuan pelaporan dapat dikonfigurasi (Komdigi sekarang, lembaga nanti); lihat [[SRE dan observabilitas (SLI SLO alert postmortem)]].
- Pantau penerbitan Perpres sebagai item risiko kepatuhan: [[Manajemen risiko berbasis ISO 31000]].

### Yang belum terkonfirmasi
- Apakah Perpres sudah ditandatangani sejak 28 Oktober 2026; nomor, tanggal, struktur lembaga (badan atau unit di kementerian).
- Klaim bahwa Komdigi saat ini menjalankan pengawasan hanya dari berita dan pernyataan pejabat, bukan dari peraturan. Apakah PP 33/2026 menunjuk pihak penerima notifikasi sebelum lembaga ada: teks PP tak terbaca.
- Putaran 2 (2026-10-30): dicek apakah Perpres sudah terbit. Pencarian BPK (kata kunci lembaga pelindungan data pribadi, 2026) dan JDIH Setneg (daftar Perpres 2026 sampai Perpres 40/2026, tidak ada yang bertema lembaga PDP) tidak menemukan Perpres. Indeks Setneg tertinggal (PP berhenti di 31/2026 per 2 Juli 2026), jadi Perpres yang terbit setelah Juli tidak terlihat. Berita terbaru yang ditemukan: Bisnis 28 Oktober 2026 (belum ditandatangani). Perpres 33/2026 di BPK adalah hal lain (hak keuangan Badan Otorita Pantai Utara Jawa); jangan tertukar dengan PP 33/2026.

Sumber dibaca: teks UU 27/2022 di portal peraturan BPK (Pasal 58-61); Bisnis.com (8 dan 13 September, 28 Oktober 2026), Kompas (27 Juli 2026), ringkasan sekunder lain; pencarian portal BPK dan JDIH Setneg, diakses 2026-10-30.

## Verifikasi (2026-11-06): pembaruan lanjutan
Pembaruan (2026-11-06): pencarian BPK dan JDIH Setneg (Perpres 2026) tidak menemukan Perpres tentang lembaga PDP. Status draf dan belum terbit tetap sampai ada dokumen resmi. Tetap belum.

Pembaruan (2026-11-06): tiga kueri baru (nomor penetapan, Perpres 2026 di peraturan.go.id, pembentukan lembaga) tidak menemukan nomor atau teks Perpres. Kabar tetap saling bertentangan: Bisnis.com (8 September 2026, https://teknologi.bisnis.com/read/20260908/84/2002386/uu-dan-pp-sudah-ada-pengamat-aturan-pdp-belum-efektif-tanpa-lembaga) menyebut kabar penandatanganan tanpa nomor, sedangkan detik (Juli 2026) mengutip Wamenkomdigi bahwa pembahasan Perpres masih difinalisasi. Yang didukung: Pasal 58 UU 27/2022 mengamanatkan lembaga ditetapkan Presiden dan diatur dengan Perpres (teks UU di https://peraturan.bpk.go.id/Details/229798/uu-no-). Surat KemenPAN-RB 20 Mei 2026 hanya pengiriman rancangan, bukan penetapan. Yang masih belum: nomor, tanggal, dan status penandatanganan. Tetap belum.

## Verifikasi (2026-11-06): pembaruan lanjutan (3)
Pembaruan (2026-11-06): pencarian pada pencarian situs Setkab (kata kunci pelindungan data pribadi) tidak memuat Perpres atau berita penetapan. Situs Komdigi menjawab 403 sehingga rilis resminya tidak terbaca. Berita terbaru yang ditemukan: Bisnis 28 Oktober 2026 menyebut harmonisasi selesai dan tinggal menunggu keputusan Presiden (https://teknologi.bisnis.com/read/20261028/101/2016478/lembaga-pdp-sudah-harmonisasi-tinggal-tunggu-restu-prabowo). Komdigi pada Juli 2026 menyebut pembahasan masih difinalisasi (https://www.jawapos.com/teknologi/2607220170/otoritas-pelindungan-data-pribadi-segera-dibentuk-komdigi-pastikan-lembaga-independen). Target sekitar dua bulan dari Juli 2026 sudah lewat tanpa penetapan (https://ppc.land/indonesias-data-law-faces-court-test-with-dpa-rules-still-two-months-away/). Tetap belum.

## Status (2026-11-06)
Dilewati atas permintaan pemilik. Tetap `verified: belum` dan tidak dihapus: catatan ini masih dirujuk 7 catatan lain, jadi belum ada dasar penghapusan (aturan H24 mensyaratkan tidak ada keterkaitan sama sekali). Penghapusan hanya dilakukan setelah pemilik mengonfirmasi secara eksplisit.
