---
node_id: reg-pdp-permenkominfo-5-2020
node_para: resource
title: Permenkominfo 5/2020 tentang Penyelenggara Sistem Elektronik Lingkup Privat (jo 10/2021)
type: regulation
status: aktif
source: doc
updated: 2026-10-30
verified: 2026-10-30
summary: Peraturan menteri untuk PSE privat: wajib daftar, takedown 24 jam atau 4 jam, akses data bagi kementerian dan penegak hukum dalam 5 hari, audit trail. Diubah Permenkominfo 10/2021 (tenggat daftar).
part_of: [Regulasi PDP ITE dan PSTE]
relates: [PP 71 2019 penyelenggaraan sistem dan transaksi elektronik, UU ITE - UU 11 2008 diubah UU 19 2016 dan UU 1 2024, UU 27 2022 pelindungan data pribadi, Sistem analis - kontrak API contract-first]
amends: []
supersedes: []
depends_on: [PP 71 2019 penyelenggaraan sistem dan transaksi elektronik]
---
## Inti
- **Permenkominfo 5/2020 tentang PSE Lingkup Privat**, ditetapkan 16 November 2020, diundangkan 24 November 2020. Mencabut Permenkominfo 19/2014 dan 36/2014.
- **Diubah Permenkominfo 10/2021**, hanya Pasal 47: tenggat pendaftaran paling lambat 6 bulan sejak OSS berbasis risiko berlaku.
- **Status berlaku** (BPK, 2026-10-30). Permenkomdigi 5/2025 mengatur PSE publik, bukan privat (teks tidak dibaca).
- **Mengikat PSE privat**, termasuk bank dan PJP sebagai PSE; wajib daftar (Pasal 2).
- **Takedown 1 x 24 jam setelah perintah, 4 jam bila mendesak** (Pasal 15); tidak patuh bisa berujung pemblokiran akses.
- **Akses data untuk kementerian atau lembaga** dipenuhi paling lambat 5 hari kalender (Pasal 27); akses penegak hukum terbatas pada pidana berancaman penjara paling singkat 2 tahun.
- **Sanksi** (Pasal 45): teguran, penghentian sementara, pemutusan akses, pencabutan tanda daftar.

## Detail
### Kewajiban kunci untuk penyelenggara sistem
| Topik | Pasal | Isi | Implikasi perancangan |
|---|---|---|---|
| Pendaftaran PSE | 2, 47 | Daftar ke Komdigi sebelum layanan dipakai; tenggat transisi sudah lewat | Bukti Tanda Daftar PSE dalam checklist rilis |
| Akses pengawasan dan penegakan hukum | 21, 27, 32-33 | Beri akses sistem dan data; permintaan tertulis dengan dasar kewenangan dan jenis data | Prosedur permintaan data resmi, pencatatan, pembatasan lingkup |
| Takedown | 15 | 24 jam / 4 jam | Kanal 24 jam, on-call; [[SRE dan observabilitas (SLI SLO alert postmortem)]] |
| Rekam jejak audit | 43-44 (dirujuk Pasal 45) | Wajib punya audit trail; berlaku juga untuk penyedia komputasi awan | Log audit yang dapat diserahkan |
| Komputasi awan | 42, 46 | Penyedia awan beri akses darurat (terorisme, pornografi anak, perdagangan orang, kejahatan terorganisasi, ancaman nyawa) dalam 5 hari | Kontrak dengan penyedia awan |

### Riwayat dan hubungan
- Pelaksana PP 71/2019 ([[PP 71 2019 penyelenggaraan sistem dan transaksi elektronik]]); dasar UU: [[UU ITE - UU 11 2008 diubah UU 19 2016 dan UU 1 2024]].
- Menggantikan aturan pendaftaran 2014. Mengatur PSE privat; PSE publik kini di Permenkomdigi 5/2025 (mencabut Permenkominfo 5/2015 dan 10/2015).
- Belum terkonfirmasi apakah ada perubahan 2025-2026 atas Permenkominfo 5/2020; portal BPK hanya mencantumkan perubahan 10/2021.

### Implikasi arsitektur dan operasi
- Sediakan antarmuka internal untuk permintaan akses data resmi dengan otorisasi ketat: [[Metode zona jaringan dan lapis gateway]], [[Sistem analis - kontrak API contract-first]].
- Takedown dan moderasi: alur eskalasi terdokumentasi; audit trail di [[ISO 27001 2022 Annex A kontrol]].
- Bila PSE menyimpan data pribadi, akses oleh otoritas tetap harus selaras UU PDP (dasar kewajiban hukum, Pasal 20 ayat 2 huruf c).

### Yang belum terkonfirmasi
- Pasal 43-44 (rekam jejak audit) hanya dilihat sebagai rujukan di Pasal 45; isinya tidak dibaca.
- Nomor ayat untuk takedown (Pasal 15) dari teks yang diekstrak otomatis; verifikasi sebelum mengutip.
- Apakah Komdigi kini menerapkan ketentuan baru lewat peraturan 2025-2026 untuk PSE privat: tidak ditemukan.
- Putaran 2 (2026-10-30): relasi di BPK dicek ulang: hanya "diubah dengan Permenkominfo 10/2021" dan "mencabut Permenkominfo 36/2014 dan 19/2014"; status Berlaku; tidak ada pencabut atau pengubah lain. Permenkominfo 20/2016 (pelindungan data pribadi dalam sistem elektronik) berstatus Berlaku di BPK tanpa relasi pencabutan: lihat [[Permenkominfo 20 2016 pelindungan data pribadi dalam sistem elektronik]].

Sumber dibaca: Berita Negara RI 2020 No. 1376 (Permenkominfo 5/2020) dan BN 2021 No. 544 (Permenkominfo 10/2021), salinan PDF; metadata portal peraturan BPK, diakses 2026-10-30.
