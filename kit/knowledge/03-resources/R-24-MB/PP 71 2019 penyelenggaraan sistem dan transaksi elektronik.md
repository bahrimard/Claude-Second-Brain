---
node_id: reg-pdp-pp-71-2019
node_para: resource
title: PP 71/2019 tentang Penyelenggaraan Sistem dan Transaksi Elektronik (PSTE)
type: regulation
status: aktif
source: doc
updated: 2026-10-30
verified: 2026-10-30
summary: PP PSTE: kewajiban Penyelenggara Sistem Elektronik publik dan privat (keandalan, keamanan, pendaftaran, audit trail, lokasi data, lapor insiden, sanksi). Berlaku; revisi dilaporkan sedang disusun, belum terbit.
part_of: [Regulasi PDP ITE dan PSTE]
relates: [UU ITE - UU 11 2008 diubah UU 19 2016 dan UU 1 2024, Permenkominfo 5 2020 penyelenggara sistem elektronik lingkup privat, UU 27 2022 pelindungan data pribadi, Metode zona jaringan dan lapis gateway, BCP dan DR (BIA RTO-RPO strategi latihan)]
amends: []
supersedes: []
depends_on: [UU ITE - UU 11 2008 diubah UU 19 2016 dan UU 1 2024]
---
## Inti
- **PP 71/2019 tentang Penyelenggaraan Sistem dan Transaksi Elektronik**, ditetapkan 4 Oktober 2019, diundangkan 10 Oktober 2019. Mencabut PP 82/2012.
- **Status berlaku**; JDIH Setneg menandai "sebagian" tanpa relasi, maknanya belum jelas. Revisi disebut sedang disusun, belum terbit per 2026-10-30.
- Mengikat **semua PSE**, publik dan privat; bank dan PJP adalah PSE lingkup privat (Pasal 2 ayat 4).
- **Kewajiban inti**: sistem andal dan aman (Pasal 3), pendaftaran (Pasal 6), rekam jejak audit (Pasal 22), pengamanan dan lapor kegagalan serius (Pasal 23-24).
- **Pelindungan data pribadi** (Pasal 14) kini berlapis dengan UU PDP. Sanksi administratif (Pasal 100) tidak menghapus pidana dan perdata.

## Detail
### Kewajiban kunci untuk penyelenggara sistem
| Topik | Pasal (dibaca dari teks) | Isi | Implikasi perancangan |
|---|---|---|---|
| Keandalan dan keamanan | 3 | PSE bertanggung jawab atas beroperasinya sistem, kecuali bukti keadaan memaksa atau kesalahan pengguna | Target SLO, kontrol keamanan |
| Syarat minimum | 4 | Tampilkan ulang informasi utuh sesuai masa retensi; lindungi ketersediaan, keutuhan, keotentikan, kerahasiaan, keteraksesan | Desain retensi dan integritas |
| Konten dilarang | 5 | Pastikan sistem tidak memuat atau memfasilitasi konten dilarang | Moderasi untuk fitur UGC |
| Pendaftaran | 6 | Wajib daftar sebelum dipakai pengguna | Gerbang rilis: bukti pendaftaran |
| Prinsip PDP | 14 | Prinsip pemrosesan, persetujuan sah, dasar lain (perjanjian, hukum, vital, kewenangan, publik, kepentingan sah), pemberitahuan tertulis ke pemilik data bila kegagalan pelindungan | Selaras UU PDP; jangka waktu notifikasi diatur UU PDP (3 x 24 jam) |
| Penghapusan | 15 | Hapus informasi tidak relevan di bawah kendali | Mekanisme hapus |
| Lokasi data | 21 | PSE privat boleh mengelola dan menyimpan data di dalam atau luar Indonesia, wajib pastikan pengawasan dan penegakan hukum efektif serta beri akses; **sektor keuangan diatur lebih lanjut oleh otoritas sektor keuangan (ayat 4)** | Jangan asumsikan boleh offshore untuk bank/PJP; cek aturan OJK dan BI |
| Audit trail | 22 | Rekam jejak audit seluruh kegiatan | Log tak terubah, retensi log |
| Pengamanan | 23-24 | Pengamanan komponen; prosedur dan sarana cegah dan tanggulangi serangan; lapor kegagalan serius ke penegak hukum dan kementerian/lembaga terkait | Runbook insiden; [[BCP dan DR (BIA RTO-RPO strategi latihan)]] |
| Tampil ulang dokumen | 25 | Format dan masa retensi sesuai peraturan | Arsip: [[Metode arsip rotasi dan siklus hidup data]] |
| Data strategis | 99 | Sektor keuangan termasuk sektor dengan data elektronik strategis; wajib buat dokumen elektronik dan cadangan terhubung ke pusat data tertentu | Cadangan, DR |
| Sanksi | 100-101 | Daftar pasal yang dikenai sanksi; tata cara lewat Peraturan Menteri | Risiko kepatuhan |

### Riwayat dan hubungan
- Mencabut PP 82/2012. Pelaksana teknis: [[Permenkominfo 5 2020 penyelenggara sistem elektronik lingkup privat]]. UU induk: [[UU ITE - UU 11 2008 diubah UU 19 2016 dan UU 1 2024]].
- Pasal 102 transisi (penyesuaian pendaftaran 1 tahun) sudah lewat.
- Peraturan kepala lembaga siber mengatur sistem pengamanan (Pasal 24 ayat 4) dan cadangan data strategis (Pasal 99 ayat 4); isinya tidak dibaca.

### Implikasi arsitektur dan operasi
- Zona dan gateway untuk pemisahan data dan akses pengawasan: [[Metode zona jaringan dan lapis gateway]].
- DR dan cadangan untuk data strategis sektor keuangan: [[BCP dan DR (BIA RTO-RPO strategi latihan)]]; kontrol keamanan: [[ISO 27001 2022 Annex A kontrol]].
- Audit trail, retensi: [[SRE dan observabilitas (SLI SLO alert postmortem)]], [[Metode arsip rotasi dan siklus hidup data]].

### Yang belum terkonfirmasi
- Pasal 14 mengatur kegagalan pelindungan hanya sebagai "pemberitahuan tertulis" tanpa jangka waktu; batas 3 x 24 jam datang dari UU PDP Pasal 46.
- Apakah revisi PP 71/2019 sudah terbit sejak laporan 2025: tidak ditemukan.
- Pasal 21 ayat 4: aturan lokasi data sektor keuangan ada di OJK dan BI, di luar cakupan catatan ini.
- Putaran 2 (2026-10-30): dicek apakah revisi PP 71/2019 terbit. Pencarian BPK (judul perubahan atas PP 71/2019) tidak menemukan PP pengubah; JDIH Setneg (daftar PP 2025 dan 2026) tidak memuat perubahan atas PP 71/2019, dan rincian relasi PP 71/2019 di Setneg kosong untuk "diubah" dan "dicabut". Indeks Setneg tertinggal (sekitar 2 Juli 2026), jadi PP yang terbit setelahnya tidak terlihat. PP 17/2025 (pelindungan anak, pelaksana UU ITE Pasal 16A) tidak tercatat mengubah PP 71/2019.
- Status "sebagian" pada Setneg tidak terjelaskan; kemungkinan penanda kasar. Jangan diartikan ada pasal yang dicabut tanpa dasar.

Sumber dibaca: Lembaran Negara RI 2019 No. 185, PP 71/2019 (salinan PDF di portal peraturan pemerintah), metadata portal peraturan BPK dan rincian JDIH Setneg, diakses 2026-10-30.
