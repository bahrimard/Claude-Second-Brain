---
node_id: reg-bank-rahasia-bank
node_para: resource
title: Rahasia Bank: UU Perbankan (diubah UU P2SK) dan POJK 44 Tahun 2024 tentang Rahasia Bank
type: regulation
status: aktif
source: doc
updated: 2026-10-30
verified: 2026-10-30
summary: Bank dan pihak terafiliasi wajib rahasiakan data nasabah penyimpan dan simpanan; 13 pengecualian, prosedur izin OJK, denda Rp2-15 miliar. Debitur bukan rahasia bank. POJK 44/2024 berlaku 27 Des 2024.
part_of: [Regulasi perbankan OJK]
relates: [UU 4 Tahun 2023 pengembangan dan penguatan sektor keuangan (P2SK), POJK 22 Tahun 2023 pelindungan konsumen dan masyarakat di sektor jasa keuangan, UU 8 Tahun 2010 pencegahan dan pemberantasan TPPU, POJK 17 Tahun 2023 tentang Penerapan Tata Kelola bagi Bank Umum, Privacy by design RoPA dan DPIA]
amends: []
supersedes: []
depends_on: [UU 4 Tahun 2023 pengembangan dan penguatan sektor keuangan (P2SK)]
---
## Inti
- **POJK 44/2024 tentang Rahasia Bank**, ditetapkan 24 Desember 2024, berlaku 27 Desember 2024. Melaksanakan Pasal 40A UU Perbankan; mencabut PBI 2/2000. Pasal UU menurut rujukan OJK, teks UU tidak dibaca langsung.
- **Rahasia bank** adalah informasi nasabah penyimpan dan simpanannya (serta investor syariah). **Nasabah debitur bukan rahasia bank**, tetapi tetap wajib dijaga menurut UU PDP dan POJK 22/2023.
- **Terikat**: bank umum, BPR, BPRS, dan **Pihak Terafiliasi** (pengurus, pegawai, pemberi jasa). Vendor TI berpotensi pemberi jasa (kesimpulan, belum ada penegasan OJK).
- **Sanksi administratif** (Pasal 5): teguran, turun penilaian tata kelola, larangan; denda bank umum Rp2 miliar sampai Rp15 miliar.
- **Pidana** dan pasal setelah perubahan P2SK **belum terkonfirmasi**.

## Detail
### Kewajiban kunci untuk penyelenggara sistem
| Kewajiban | Pasal POJK 44/2024 | Implikasi perancangan |
|---|---|---|
| Merahasiakan info nasabah penyimpan dan simpanan | 2 | Klasifikasi tertinggi untuk data saldo dan simpanan |
| Prosedur internal pembukaan rahasia bank; **dokumentasi semua permintaan dan pemberian** | 4 | Log permintaan data hukum, pemisahan tugas |
| 13 pengecualian: peradilan perdata; peradilan pidana; kurator/likuidator; persetujuan atau kuasa tertulis nasabah; ahli waris sah; tukar menukar antar-bank; bantuan timbal balik pidana; perpajakan; instansi pusat untuk penyelenggaraan negara dan kepentingan umum; BI (moneter, makroprudensial, sistem pembayaran); LPS; perjanjian otoritas antarnegara resiprokal; piutang yang diserahkan ke PUPN | 3 | Data feed ke BI, LPS, pajak diperlakukan sebagai pengecualian terdokumentasi |
| Izin tertulis OJK untuk: peradilan pidana, bantuan timbal balik pidana, PUPN; OJK putuskan dalam 7 hari kerja (3 hari kerja untuk korupsi); bank hanya memberi sebatas yang disebut dalam izin | 6-12 | Workflow penyerahan data per surat izin; larangan kelebihan data |
| Instansi pusat dan kepentingan umum: koordinasi tertulis dengan OJK, OJK meminta ke bank | 13-14 | Satu pintu lewat OJK |
| Persetujuan atau kuasa nasabah tertulis: bank wajib memberikan ke pihak yang ditunjuk; boleh lewat sistem atau aplikasi bank | 21 | Fitur consent nasabah (kuasa) dengan bukti |
| Ahli waris sah: wajib dilayani dengan dokumen pendukung | 22 | Alur layanan ahli waris |
| Tukar menukar antar-bank hanya untuk tujuan terbatas (audit internal atau MR, pencegahan tindak pidana serupa, sinergi kelompok usaha, merger dan akuisisi, konglomerasi keuangan sesuai aturan APU-PPT, penanganan tindak pidana sektor keuangan); **dilarang untuk pemasaran**; penerima wajib merahasiakan | 23 | Data sharing lintas bank tanpa tujuan pemasaran; dapat lewat infrastruktur terintegrasi OJK |
| BI dan LPS dapat meminta; bank wajib memberi, akses dapat lewat sistem informasi terintegrasi | 24-25 | API pelaporan ke BI dan LPS |
| Permintaan boleh elektronik; tanda tangan elektronik harus tersertifikasi penyelenggara sertifikasi | 11 | Verifikasi tanda tangan elektronik pemohon |

### Riwayat dan hubungan
- UU 4/2023 (P2SK) mengubah UU Perbankan dan UU Perbankan Syariah; Pasal 14 angka 1 dan angka 27 UU P2SK disebut hasil pencarian hukum sekunder sebagai pengubah definisi dan Pasal 40 (tidak diverifikasi). Lihat [[UU 4 Tahun 2023 pengembangan dan penguatan sektor keuangan (P2SK)]].
- Pasal 28 UU 8/2010: pelaporan ke PPATK dikecualikan dari rahasia bank ([[UU 8 Tahun 2010 pencegahan dan pemberantasan TPPU]]).
- Data debitur dan konsumen lain diatur [[POJK 22 Tahun 2023 pelindungan konsumen dan masyarakat di sektor jasa keuangan]] (Pasal 19-23); POJK 17/2023 Pasal 27 menyebut pengelolaan data termasuk rahasia bank ([[POJK 17 Tahun 2023 tentang Penerapan Tata Kelola bagi Bank Umum]]).
- Dasar putusan MK 64/PUU-X/2012 (harta bersama) disebut FAQ OJK sebagai pertimbangan POJK.

### Implikasi arsitektur dan operasi
- Pisahkan klasifikasi: data simpanan (rahasia bank, izin OJK untuk pidana) vs data debitur (PDP dan POJK 22/2023): [[Privacy by design RoPA dan DPIA]].
- Hubungan dengan PJP: **melalui bank**: vendor yang mengakses data simpanan nasabah menjadi pihak yang ikut menjaga rahasia; kontrak memuat kewajiban kerahasiaan, larangan pemakaian untuk pemasaran, dan jejak akses.

### Yang belum terkonfirmasi
- Teks UU 7/1992 hasil perubahan P2SK (Pasal 40, 40A, 41A, 42, ketentuan pidana) tidak dibaca; hanya rujukan lewat POJK 44/2024 dan FAQ OJK. Pidana dan sanksi UU: belum terkonfirmasi.
- Pasal 16-20 POJK (mekanisme tanpa izin OJK untuk peradilan perdata, kurator, dll) tidak dibaca; hanya Pasal 1-15 dan 21-27.
- Apakah vendor TI termasuk Pihak Terafiliasi: belum ada penegasan.
- Putaran 2 (2026-10-30): POJK 44/2024 dibaca teks lengkap (Pasal 1-13, 21-27) dan FAQ OJK.

Sumber dibaca: OJK, POJK 44 Tahun 2024 tentang Rahasia Bank (teks dan penjelasan) dan FAQ POJK 44/2024; diakses 2026-10-30; pencarian hukum sekunder hanya untuk menemukan nomor pasal P2SK.
