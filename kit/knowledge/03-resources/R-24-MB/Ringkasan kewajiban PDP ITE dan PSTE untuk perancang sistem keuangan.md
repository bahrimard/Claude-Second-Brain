---
node_id: reg-pdp-kewajiban-ringkas
node_para: resource
title: Ringkasan kewajiban PDP, ITE dan PSTE untuk perancang sistem keuangan
type: regulation
status: aktif
source: asumsi
updated: 2026-10-30
verified: belum
summary: Rangkuman tematik lintas aturan (UU PDP, PP 33/2026, UU ITE, PP 71/2019, Permenkominfo 5 dan 20): dasar pemrosesan, hak subjek, DPO, DPIA, notifikasi, transfer, retensi, sanksi. Bukan nasihat hukum.
part_of: [Regulasi PDP ITE dan PSTE]
relates: [UU 27 2022 pelindungan data pribadi, PP 33 2026 peraturan pelaksanaan UU PDP, PP 71 2019 penyelenggaraan sistem dan transaksi elektronik, Permenkominfo 20 2016 pelindungan data pribadi dalam sistem elektronik, Privacy by design RoPA dan DPIA, Tata kelola data berbasis DAMA-DMBOK]
amends: []
supersedes: []
depends_on: [UU 27 2022 pelindungan data pribadi]
---
## Inti
- Rangkuman buatan sendiri; **rujuk catatan asal untuk pasal dan status**. Bukan nasihat hukum.
- **Dua kecepatan**: UU PDP (2022) mengikat penuh; PP 33/2026 berlaku 16 Januari 2027, teks primer belum terbaca. Lembaga PDP belum ada ([[Perpres Lembaga PDP (pembentukan lembaga pengawas UU PDP)]]).
- **Tenggat 3 x 24 jam** untuk hak subjek dan notifikasi kegagalan (UU Pasal 30, 32, 40, 41, 46). Permenkominfo 20/2016 memberi 14 hari; pegang 3 x 24 jam (penafsiran perancang).
- **Sanksi UU**: administratif hingga 2 persen pendapatan tahunan; pidana 4 sampai 6 tahun dan denda Rp4 sampai Rp6 miliar, korporasi 10 kali.
- **Pidana ITE bergeser ke KUHP** sejak 2 Januari 2026 ([[UU ITE - UU 11 2008 diubah UU 19 2016 dan UU 1 2024]]).
- **Data keuangan pribadi** adalah data spesifik, memicu DPIA dan DPO. Aturan lokasi data sektor keuangan diserahkan ke OJK dan BI.

## Detail
### Kewajiban kunci untuk penyelenggara sistem
| Tema | Aturan dan pasal | Status verifikasi | Implikasi perancangan |
|---|---|---|---|
| Dasar pemrosesan | UU 27/2022 Pasal 20-24: enam dasar, bukti persetujuan; PP 33 menambah penilaian kepentingan sah (sekunder) | UU primer; PP sekunder | Catat dasar dan consent per tujuan |
| Hak subjek | UU Pasal 5-15; permohonan tercatat (14); 3 x 24 jam untuk perbaikan, akses, tarik persetujuan, pembatasan | Teks primer dibaca | API hak subjek, SLA, verifikasi |
| Pengendali dan prosesor | UU Pasal 47, 51-52; PP 33 mengatur kontrak (menurut sekunder) | UU primer; PP sekunder | Kontrak, daftar sub-prosesor |
| DPO | UU Pasal 53 ayat 1 (tiga kriteria a, b, c); MK 151/PUU-XXII/2024: kata "dan" pada huruf b dimaknai "dan/atau", sehingga kewajiban timbul bila satu, dua, atau semua kriteria terpenuhi | UU primer; putusan MK primer (amar dibaca dari berkas putusan di situs MK, diucapkan 30 Juli 2025) | Tunjuk DPO bila satu kriteria terpenuhi; bank dan PJP kemungkinan besar memenuhi kriteria huruf c (data keuangan pribadi = data spesifik); penilaian hukum diperlukan |
| DPIA | UU Pasal 34 (tujuh pemicu); PP 33 merinci (sekunder) | UU primer | [[Privacy by design RoPA dan DPIA]] sebelum fitur berisiko tinggi |
| Notifikasi kegagalan | UU Pasal 46: tertulis 3 x 24 jam ke subjek dan lembaga; isi minimal tiga unsur; publik dalam hal tertentu. PP 71 Pasal 14 ayat 5 dan Pasal 24 ayat 3 (lapor ke penegak hukum dan K/L). Permenkominfo 20/2016 Pasal 28 huruf c: 14 hari ke pemilik data | Primer | Runbook insiden multi-penerima; pakai batas terketat |
| Transfer lintas negara | UU Pasal 56: setara, memadai dan mengikat, atau persetujuan; PP 33 tiga jalur (sekunder); Permenkominfo 20/2016 Pasal 22 (koordinasi dengan Menteri, status berlakunya belum jelas) | UU primer; PP sekunder | Peta transfer, kontrak |
| Retensi, hapus | UU Pasal 42-45; PP 71 Pasal 4, 25 (tampil ulang sesuai masa retensi); Permenkominfo 20/2016 Pasal 15 (simpan terenkripsi; paling singkat 5 tahun bila tak ada aturan sektor) dan Pasal 25 | Primer (PP 33 tidak terbaca) | Jadwal retensi per kategori; hapus di semua replika; selaraskan dengan aturan sektor |
| Keamanan | UU Pasal 35-39; PP 71 Pasal 3, 22-24 | Primer | Kontrol keamanan, audit trail |
| Pendaftaran PSE | PP 71 Pasal 6; Permenkominfo 5/2020 Pasal 2 | Primer | Tanda Daftar PSE |
| Takedown, akses otoritas | Permenkominfo 5/2020 Pasal 15, 21, 27 | Primer | Kanal 24 jam, prosedur permintaan data |
| Pelindungan anak | UU ITE Pasal 16A | Primer | Verifikasi usia bila relevan |
| Sanksi | UU PDP Pasal 57, 67-70; PP 71 Pasal 100; UU ITE Pasal 40A; Permenkominfo 20/2016 Pasal 36 (peringatan, henti sementara, pengumuman); pidana akses ilegal ITE kini di KUHP (UU 1/2026 Pasal 622) | Primer (PP 33 sekunder) | Daftar risiko kepatuhan |

### Riwayat dan hubungan
- Rincian per aturan: [[UU 27 2022 pelindungan data pribadi]], [[PP 33 2026 peraturan pelaksanaan UU PDP]], [[UU ITE - UU 11 2008 diubah UU 19 2016 dan UU 1 2024]], [[PP 71 2019 penyelenggaraan sistem dan transaksi elektronik]], [[Permenkominfo 5 2020 penyelenggara sistem elektronik lingkup privat]], [[Permenkominfo 20 2016 pelindungan data pribadi dalam sistem elektronik]].
- Ketika dua aturan tumpang tindih (mis. PP 71 Pasal 14 dan UU PDP), ikuti yang lebih ketat dan lebih baru; keputusan hukumnya ke penasihat hukum.

### Implikasi arsitektur dan operasi
- Arsitektur: zona data pribadi dan gateway ([[Metode zona jaringan dan lapis gateway]]), arsip dan penghapusan ([[Metode arsip rotasi dan siklus hidup data]]), HA dan DR ([[Metode high availability dan scaling]], [[BCP dan DR (BIA RTO-RPO strategi latihan)]]).
- Rekayasa: [[Secure SDLC - keamanan dalam siklus pengembangan]], [[Sistem analis - kontrak API contract-first]], pengujian skenario hak subjek dan insiden ([[Skenario uji - normal anomaly dan abnormal flow]]).
- Tata kelola: inventori data ([[Tata kelola data berbasis DAMA-DMBOK]]), risiko ([[Manajemen risiko berbasis ISO 31000]]), kontrol ([[ISO 27001 2022 Annex A kontrol]]).

### Yang belum terkonfirmasi
- Semua butir PP 33/2026 (sekunder). Isi pasal retensi PP 33, ROPA, dan ketentuan sektor keuangan.
- Bagaimana PP 71 Pasal 14 ayat 5 dan Permenkominfo 20/2016 Pasal 28 selaras dengan Pasal 46 UU PDP dalam praktik pengawas; apakah PP 33/2026 mencabut Permenkominfo 20/2016 (teks tak terbaca).
- Aturan OJK dan BI tentang pelindungan data nasabah, lokasi data, dan insiden siber: tidak dicakup di sini.
- Putaran 2 (2026-10-30): catatan tetap `asumsi` karena PP 33/2026 belum terbaca dari teks primer. Baris UU PDP (Pasal 46, 53, 75) dicek ulang pada teks UU di portal BPK dan sesuai; amar MK 151/PUU-XXII/2024 kini dibaca dari berkas putusan MK; pidana ITE dan Permenkominfo 20/2016 ditambahkan dari teks primer.

Sumber dibaca: rangkuman dari catatan lain di folder ini (sumber primer dan sekunder sebagaimana tercantum di sana); teks UU 27/2022 (portal BPK) dan putusan MK 151/PUU-XXII/2024 (situs MK), diakses 2026-10-30.

## Verifikasi (2026-11-06): pembaruan lanjutan
Pembaruan (2026-11-06): ringkasan ini bergantung pada PP 33/2026 yang teksnya belum terbaca, sehingga tetap belum. Rujukan PP 17/2025 hanya untuk pelindungan anak, bukan PDP.

Pembaruan (2026-11-06): ringkasan ini masih bergantung pada PP 33/2026 (lihat catatan PP 33 untuk sumber sekunder dan status), sehingga tetap belum. Tidak diperiksa ulang pada putaran ini: pidana ITE yang pindah ke KUHP sejak 2 Januari 2026 (UU 1/2026), angka 1 x 24 jam dan 4 jam takedown, serta penafsiran DPO untuk bank pada kriteria huruf c (ini penilaian perancang, bukan sumber). Yang sudah dibaca di putaran sebelumnya dari teks UU (portal BPK, https://peraturan.bpk.go.id/Details/229798/uu-no-) tetap berlaku. Tetap belum.

## Verifikasi (2026-11-06): pembaruan lanjutan (3)
Pembaruan (2026-11-06): ringkasan ini tetap bergantung pada PP 33/2026, yang naskah resminya tidak terbaca pada percobaan ini (jdih.go.id tidak dapat diakses; peraturan.go.id dan BPK tidak memuat PP 33/2026). Satu butir sekunder baru: ConventusLaw menyebut PP diundangkan 16 Juli 2026 dan mengatur pelanggaran data di Pasal 114 sampai 118 (https://conventuslaw.com/?p=139669). Angka itu belum dipakai di tabel dan tidak dianggap terverifikasi. Tetap belum.

## Verifikasi (2026-11-06): teks lengkap PP 33/2026 dari datahukum
Pembaruan (2026-11-06): kewajiban di ringkasan ini kini bisa dicek ke teks PP 33/2026 yang terbaca utuh dari datahukum (sumber sekunder). Penilaian dampak PDP (Pasal 120), PPDP (Pasal 1), transfer data ke luar wilayah (BAB V), dan sanksi administratif cocok. Berlaku 6 bulan setelah diundangkan (Pasal 225). Kewajiban PSTE dan ITE tidak diperiksa di sini. Tetap belum sampai sumber JDIH atau BPK dan keputusan pemilik tentang penerimaan sumber sekunder.

## Status (2026-11-06)
Dilewati atas permintaan pemilik. Tetap `verified: belum` dan tidak dihapus: catatan ini masih dirujuk 14 catatan lain, jadi belum ada dasar penghapusan (aturan H24 mensyaratkan tidak ada keterkaitan sama sekali). Penghapusan hanya dilakukan setelah pemilik mengonfirmasi secara eksplisit.
