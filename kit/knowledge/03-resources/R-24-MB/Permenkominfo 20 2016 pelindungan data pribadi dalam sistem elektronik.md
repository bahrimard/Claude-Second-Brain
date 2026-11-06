---
node_id: reg-pdp-permenkominfo-20-2016
node_para: resource
title: Permenkominfo 20/2016 tentang Pelindungan Data Pribadi dalam Sistem Elektronik
type: regulation
status: aktif
source: doc
updated: 2026-10-30
verified: 2026-10-30
summary: Peraturan menteri lama soal PDP di sistem elektronik: simpan terenkripsi, retensi minimal 5 tahun, notifikasi tertulis 14 hari, sanksi administratif. Masih tercatat berlaku di BPK; selaras dengan UU PDP perlu dinilai.
part_of: [Regulasi PDP ITE dan PSTE]
relates: [UU 27 2022 pelindungan data pribadi, PP 71 2019 penyelenggaraan sistem dan transaksi elektronik, Permenkominfo 5 2020 penyelenggara sistem elektronik lingkup privat, Ringkasan kewajiban PDP ITE dan PSTE untuk perancang sistem keuangan, Metode arsip rotasi dan siklus hidup data]
amends: []
supersedes: []
depends_on: [PP 71 2019 penyelenggaraan sistem dan transaksi elektronik]
---
## Inti
- **Permenkominfo 20/2016 tentang Pelindungan Data Pribadi dalam Sistem Elektronik**, ditetapkan **7 November 2016**, berlaku 1 Desember 2016 (Pasal 39), mengikat Penyelenggara Sistem Elektronik (PSE).
- **Status tercatat Berlaku** di portal BPK per 2026-10-30; tanpa pencabutan terbukti (PP 33/2026 belum terbaca).
- **Berdampingan dengan UU PDP** (UU 27/2022 Pasal 75): aturan lama tetap berlaku sepanjang tidak bertentangan. Bagian lebih longgar (notifikasi 14 hari) praktis tergeser UU. Itu penafsiran perancang; keputusan hukum ke penasihat.
- **Data pribadi terenkripsi dan terverifikasi** (Pasal 15 ayat 1-2); simpan **paling singkat 5 tahun** bila belum ada aturan sektor (Pasal 15 ayat 3 huruf b).
- **Notifikasi tertulis** ke pemilik data bila kegagalan pelindungan, **paling lambat 14 hari** sejak diketahui (Pasal 28 huruf c angka 4).

## Detail
### Kewajiban kunci untuk penyelenggara sistem
| Topik | Pasal (dibaca dari teks) | Isi | Implikasi perancangan |
|---|---|---|---|
| Asas | 2 | Persetujuan, relevansi, kelaikan sistem, itikad memberi tahu kegagalan, aturan internal, akses dan koreksi oleh pemilik data | Selaras dasar di UU PDP |
| Penyimpanan | 15, 16 | Terenkripsi, terverifikasi; masa simpan ikut aturan sektor atau minimal 5 tahun; tetap disimpan setelah pengguna berhenti | Jadwal retensi harus mempertemukan ini dengan hapus UU PDP dan aturan sektor |
| Lokasi pusat data | 17 | PSE pelayanan publik wajib menempatkan pusat data dan DRC di Indonesia; rincian oleh pengawas sektor | Bank dan PJP: cek aturan OJK dan BI; lihat [[PP 71 2019 penyelenggaraan sistem dan transaksi elektronik]] |
| Pengiriman ke luar negeri | 22 | Koordinasi dengan Menteri, lapor rencana (negara tujuan, penerima, tanggal, tujuan) | Status berlaku setelah UU PDP Pasal 56 belum jelas |
| Penegakan hukum | 23 | Wajib beri data atas permintaan sah penegak hukum | Prosedur permintaan data |
| Pemusnahan | 25 | Hanya bila lewat masa simpan atau atas permintaan pemilik; hilangkan dari sistem sehingga tak tampil lagi | [[Metode arsip rotasi dan siklus hidup data]] |
| Kewajiban PSE | 28 | Sertifikasi sistem, jaga kebenaran data, notifikasi kegagalan 14 hari, aturan internal | Runbook insiden, pakai batas terketat |
| Sengketa | 29-31 | Pengaduan paling lambat 30 hari kerja; penyelesaian oleh Dirjen | Kanal pengaduan |
| Sanksi | 36 | Peringatan lisan dan tertulis, henti sementara, pengumuman di situs; oleh Menteri atau pengawas sektor | Risiko kepatuhan |

### Riwayat dan hubungan
- Dasar hukum dan hubungan formal dengan PP 82/2012 (dicabut PP 71/2019, lihat [[PP 71 2019 penyelenggaraan sistem dan transaksi elektronik]]) tidak dibaca dari konsiderans. PP 71/2019 Pasal 14 kini memuat prinsip PDP (dibaca di catatan itu); hubungan dengan permen ini tidak dinyatakan di teks yang dibaca.
- Pasal 38: masa penyesuaian 2 tahun sejak berlaku sudah lewat. Pendaftaran PSE kini di [[Permenkominfo 5 2020 penyelenggara sistem elektronik lingkup privat]].

### Implikasi arsitektur dan operasi
- Enkripsi data pribadi saat disimpan dan retensi: [[ISO 27001 2022 Annex A kontrol]], [[Metode arsip rotasi dan siklus hidup data]].
- Hubungan dengan UU PDP dan ringkasan lintas aturan: [[UU 27 2022 pelindungan data pribadi]], [[Ringkasan kewajiban PDP ITE dan PSTE untuk perancang sistem keuangan]].

### Yang belum terkonfirmasi
- Apakah PP 33/2026 atau peraturan lain mencabut atau menyatakannya tidak berlaku: teks PP tak terbaca; BPK dan Setneg tidak mencatat pencabutan (indeks Setneg tertinggal sampai sekitar Juli 2026).
- Hanya pasal yang tercantum di tabel yang dibaca; pasal lain (mis. perolehan, pengolahan, hak pemilik data pada Pasal 26 secara rinci) tidak dibaca rinci.
- Pasal 16 merujuk "Pasal 15 ayat (2)" untuk batas waktu, padahal batas waktu ada di ayat (3); kemungkinan salah rujuk di teks resmi, tidak diselesaikan.
- Putaran 2 (2026-10-30): status dicek di portal BPK (Berlaku, tanpa relasi pencabut); teks dibaca dari salinan PDF BPK. Aturan OJK dan BI tentang retensi dan lokasi data nasabah tidak dicakup.

Sumber dibaca: Berita Negara RI 2016 No. 1829, Permenkominfo 20/2016 (salinan PDF dan metadata portal peraturan BPK); UU 27/2022 Pasal 75 (portal BPK), diakses 2026-10-30.
