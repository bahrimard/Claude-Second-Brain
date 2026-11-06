---
node_id: met-pasmod-sbn-sukuk
node_para: resource
title: Pasar modal - Surat Berharga Negara (SUN dan sukuk negara)
type: method
status: draf
source: rekomendasi
updated: 2026-11-03
verified: belum
summary: SBN di Indonesia: SUN dan SBSN, seri ritel dan pasar, penerbit dan peran, pasar perdana dan sekunder, akad sukuk, beda dengan obligasi korporasi, dan implikasi desain sistem. Sumber DJPPR tak terjangkau.
part_of: [Pasar modal]
relates: [Pasar modal, Pasar modal - Obligasi korporasi dan matematika obligasi, Pasar modal - kliring dan penyelesaian transaksi, Pasar modal - kustodi pencatatan kepemilikan dan rekonsiliasi, Pasar modal - Valuasi efek haircut dan LTV untuk produk jaminan, Pasar modal - Sistem perdagangan (OMS), UU 4 Tahun 2023 pengembangan dan penguatan sektor keuangan (P2SK), Sistem analis - kontrak API contract-first, Skenario uji - normal anomaly dan abnormal flow, Gadai saham (kerangka)]
---
## Inti
- **SBN = SUN (konvensional) + SBSN/sukuk negara (syariah)**, diterbitkan Pemerintah lewat Menteri Keuangan; pokok dan bunga SUN dijamin Negara.
- **Nama seri membawa jenis kupon dan boleh tidaknya diperdagangkan**; ambil dari T&C, jangan dari nama.
- **Administrasi lewat BI-SSSS dan sub-registry**, bukan pola KSEI.
- **Pasar perdana**: rincian (dealer, bookbuilding, jadwal, kuota) **belum terverifikasi**.
- **Sukuk** bukan obligasi berbunga halal: bukti penyertaan atas Aset SBSN; akad ijarah, mudarabah, musyarakah, istishna'. Wakalah tidak disebut UU.
- **Beda dengan obligasi korporasi**: penjamin negara; wali amanat berbeda. Matematika: [[Pasar modal - Obligasi korporasi dan matematika obligasi]].
- Bukan nasihat investasi. `verified: belum` (sumber DJPPR belum tuntas).

## Detail
### Peta SBN
| Kelompok | Isi | Dasar yang dibaca |
|---|---|---|
| Surat Utang Negara (SUN) | Surat pengakuan utang, rupiah atau valuta asing, bunga dan pokok dijamin Negara | UU tentang SUN, teks 2002 versi BPK |
| Surat Perbendaharaan Negara (SPN) | Bagian SUN, tenor sampai 12 bulan, bunga diskonto | Idem |
| Obligasi Negara | Bagian SUN, tenor lebih dari 12 bulan, kupon dan atau diskonto | Idem |
| SBSN / Sukuk Negara | Bukti bagian penyertaan atas Aset SBSN, berdasarkan prinsip syariah, rupiah atau valuta asing | UU tentang SBSN, teks 2008 versi BPK |

Undang-undang SUN dan SBSN yang dibaca adalah **teks asli**; ringkasan pencarian menyebut UU SUN telah diubah (merujuk UU P2SK, lihat [[UU 4 Tahun 2023 pengembangan dan penguatan sektor keuangan (P2SK)]]) tetapi dokumen itu tidak terbaca. Pasal dan angka mutakhir: cek versi konsolidasi sebelum dikutip.

### Seri yang dikenal (daftar frekuensi dari FAQ resmi Bank Indonesia)
FAQ Bank Indonesia tentang pembayaran kupon SBN (versi yang dibaca; merujuk PADG 2018) mencantumkan frekuensi bayar berikut. Bentuk seri dan angka bisa berubah; **T&C seri berlaku**.

| Seri | Frekuensi bayar menurut FAQ BI | Jenis |
|---|---|---|
| FR (obligasi kupon tetap) | per 6 bulan | SUN, seri pasar |
| VR (kupon mengambang) | per 3 bulan | SUN, seri pasar |
| SPN | diskonto | SUN, jangka pendek |
| ORI | per bulan | SUN, ritel |
| SBR | per bulan | SUN, ritel |
| PBS | per 6 bulan | SBSN |
| IFR | per 6 bulan | SBSN |
| SPNS | diskonto | SBSN |
| SDHI | per bulan | SBSN |
| SR | per bulan | SBSN, ritel |
| ST | per 3 bulan menurut FAQ ini | SBSN, ritel |
| SW (sukuk wakaf) | per bulan | SBSN |

**Peringatan**: ringkasan pencarian atas halaman DJPPR menyebut sifat tambahan (tenor ritel dua tranche, kupon tetap atau mengambang dengan batas bawah, ORI dan SR dapat diperdagangkan sedangkan SBR dan ST tidak) tetapi **halaman DJPPR tidak dapat dibuka**, dan sumber sekunder berbeda soal tenor. Semuanya diperlakukan sebagai **asumsi** sampai dicek ke T&C atau memorandum informasi seri. Frekuensi ST pada FAQ BI juga perlu dicocokkan dengan T&C seri terkini. Dasar umum yang terverifikasi: undang-undang menyatakan SUN dan SBSN dapat diterbitkan dalam bentuk yang diperdagangkan atau tidak diperdagangkan di pasar sekunder.

### Penerbit dan peran
| Peran | Isi | Status |
|---|---|---|
| Pemerintah / Menteri Keuangan | Berwenang menerbitkan dan mengelola SBN; menjual lewat lelang dan atau tanpa lelang; membeli kembali; melunasi | cocok (kedua UU) |
| DPR | Persetujuan penerbitan, diberikan saat pengesahan APBN, atas nilai bersih maksimal per tahun anggaran | cocok (teks asli) |
| Bank Indonesia | Dikonsultasikan penerbitan SUN; dapat ditunjuk Menteri sebagai agen lelang SBSN; penyelenggara BI-SSSS; sub-registry | cocok (UU dan halaman BI) |
| Perusahaan Penerbit SBSN (SPV) | Badan hukum yang menerbitkan SBSN; dapat bertindak langsung oleh Pemerintah atau lewat perusahaan ini | cocok (UU SBSN) |
| Wali amanat SBSN | Pihak yang mewakili kepentingan pemegang SBSN; perusahaan penerbit dapat berperan sebagai wali amanat | cocok dari definisi dan teks UU; praktik per seri tak dicek |
| Dealer utama | Bank atau perusahaan efek yang ditunjuk Menteri dengan kewajiban dan hak tertentu di pasar perdana dan sekunder | **tak terverifikasi** (hanya dari ringkasan pencarian atas peraturan BI; halaman DJPPR tak terjangkau) |
| Mitra distribusi | Perantara penjualan SBN ritel (bank, perusahaan efek, fintech terdaftar, dan lainnya) | sebagian: FAQ BI menyebut sub-registry atau mitra distribusi tempat investor membeli; daftar jenis tak diverifikasi |
| Sub-registry | Menatausahakan kepemilikan SBN nasabah dan melaporkan harian ke BI | cocok (FAQ BI) |
| KSEI | Penerbit SID; peran sebagai sub-registry hanya ada di ringkasan pencarian | tak terverifikasi untuk peran sub-registry |

Pasar perdana ritel: halaman basis data peraturan BPK yang dibaca menyatakan aturan penjualan SUN ritel di pasar perdana domestik (PMK 27/PMK.08/2020) **berstatus tidak berlaku, dicabut oleh PMK 94 Tahun 2025**; isi PMK 94/2025 tidak dibaca. Jadi aturan yang sering dikutip dari sumber lama (mis. setelmen 2 hari kerja setelah hasil penjualan) **jangan dipakai** sebelum dicek ke aturan yang berlaku.

### Pasar perdana
| Jalur | Isi | Status |
|---|---|---|
| Lelang | Peserta mengajukan penawaran, pemerintah menetapkan hasil | Dasar UU: penjualan lelang dan atau tanpa lelang; BI sebagai agen lelang (SBSN: dapat ditunjuk Menteri). Peserta dan metode rinci: **tak terverifikasi** |
| Tanpa lelang | Penjualan tidak lewat lelang (istilah praktik: bookbuilding, private placement) | Kategori "tanpa lelang" cocok; istilah bookbuilding dan private placement **tidak muncul** di teks UU yang dibaca; rincian tak terverifikasi |
| Ritel | Pemesanan lewat mitra distribusi dengan identitas investor tunggal (SID), rekening dana, dan rekening efek | SID dan sub-registry cocok (FAQ BI); alur, jadwal, kuota: tak terverifikasi |

### Pasar sekunder
- **Penatausahaan dan setelmen**: BI-SSSS adalah infrastruktur Bank Indonesia untuk penatausahaan transaksi dan surat berharga secara elektronik, terhubung dengan BI-RTGS dengan mekanisme delivery versus payment (DVP). Jam operasional menurut halaman BI: 06.30 sampai 18.30 WIB, setelmen transaksi sekunder sampai pukul 17.00 WIB. Peserta mencakup BI, Kementerian Keuangan, bank, lembaga penyimpanan dan penyelesaian, perusahaan efek, dan lainnya yang disetujui BI.
- **Posisi kepemilikan**: dicatat di sub-registry nasabah. Investor mengonfirmasi posisi ke sub-registry; keterlambatan dilaporkan ke sub-registry atau mitra distribusi dan dapat dilaporkan ke layanan BI sesuai FAQ.
- **Perdagangan di bursa dan konvensi kutipan (harga bersih, hitung hari, siklus setelmen)**: tak terverifikasi untuk SBN; jangan menyalin konvensi obligasi korporasi.

### Pembayaran kupon dan pokok
- Alur menurut FAQ BI: Pemerintah menyerahkan dana, Bank Indonesia membayar melalui sub-registry untuk investor perseorangan, sub-registry **wajib meneruskan pada hari yang sama**; bila terlambat, sub-registry membayar kompensasi sesuai kesepakatan dengan nasabah.
- **Penentuan hak**: menurut FAQ BI (merujuk peraturan BI), perhitungan pembayaran memakai data kepemilikan pada **2 hari kerja sebelum tanggal jatuh tempo pembayaran**. Tingkat mengacu ke T&C seri.
- Contoh FAQ: ORI017 Rp5.000.000, 6,40 persen per tahun, bayar bulanan; kupon Rp26.666,67 per bulan. **Dihitung ulang**: 5.000.000 x 6,40% / 12 = Rp26.666,67 (benar). Perhatikan: contoh ini memakai 1/12 per bulan, bukan hari aktual.
- Jadwal dan frekuensi: T&C seri dan sub-registry; jangan membuat jadwal dari tabel di atas.

### Akad sukuk negara
Undang-undang SBSN (teks asli) mencantumkan jenis SBSN dan definisi akad:
| Akad | Arti singkat (definisi UU) | Imbalan |
|---|---|---|
| Ijarah | Satu pihak menyewakan hak atas aset ke pihak lain dengan harga dan periode sewa disepakati | Sewa |
| Mudarabah | Kerja sama modal dan tenaga atau keahlian; untung dibagi dengan nisbah, rugi ditanggung penyedia modal (kecuali kelalaian) | Bagi hasil |
| Musyarakah | Penggabungan modal; untung dibagi nisbah, rugi sebanding modal | Bagi hasil |
| Istishna' | Jual beli aset pembiayaan dengan spesifikasi, cara, jangka waktu, dan harga disepakati | Margin atau bentuk lain |
| Akad lainnya dan kombinasi | Asal tidak bertentangan dengan prinsip syariah | Tergantung akad |

**Wakalah dan akad lain tidak tercantum sebagai nama dalam daftar UU**; bila sebuah seri dikabarkan memakai wakalah, itu masuk kategori akad lainnya. **Pemetaan seri ke akad (mis. SR atau ST ke akad tertentu) tidak diverifikasi**; ambil dari memorandum informasi tiap seri. "Imbalan" dalam UU adalah sewa, bagi hasil, margin, atau bentuk lain sesuai akad, jadi kolom model data sebaiknya `imbalan`, bukan hanya `bunga`.

### Beda sukuk negara dan obligasi konvensional
| Aspek | Obligasi atau SUN | Sukuk atau SBSN |
|---|---|---|
| Hakikat | Surat pengakuan utang | Bukti bagian penyertaan atas Aset SBSN |
| Pembayaran berkala | Bunga atau kupon | Imbalan (sewa, bagi hasil, margin) |
| Dasar penerbitan | Kebutuhan pembiayaan (defisit, kas, portofolio) | Pembiayaan APBN termasuk proyek; ada Aset SBSN |
| Pihak khusus | - | Perusahaan penerbit SBSN dan wali amanat |
| Syariah | - | Berdasarkan prinsip syariah; kepatuhan akad |
| Pelaporan sistem | Kolom bunga | Kolom imbalan dan jenis akad |

Sukuk korporasi (diatur OJK) memakai definisi sendiri: efek syariah berupa sertifikat atau bukti kepemilikan atas bagian tak terpisah dari aset yang mendasarinya. Pengumuman KSEI yang dibaca memuat "Sukuk Mudharabah" korporasi dengan jenis pembayaran "Bagi Hasil". Detail sukuk korporasi: [[Pasar modal - Obligasi korporasi dan matematika obligasi]].

### SBN lawan obligasi korporasi untuk perancang sistem
| Hal | SBN | Obligasi korporasi |
|---|---|---|
| Penjamin dan risiko | SUN dijamin Negara (menurut UU SUN) | Risiko kredit emiten; diperingkat |
| Peringkat | Aturan peringkat OJK untuk emiten penawaran umum; kewajiban peringkat untuk SBN **tak terverifikasi** | Wajib pada kondisi tertentu (lihat catatan obligasi) |
| Wali amanat | Ada untuk SBSN (definisi UU); untuk SUN tak terverifikasi | Wajib lewat kontrak perwaliamanatan |
| Pencatatan kepemilikan | Sub-registry, BI-SSSS | KSEI (penitipan kolektif) untuk efek yang didaftarkan |
| Pembayaran | Pemerintah ke BI ke sub-registry ke investor; sub-registry meneruskan di hari yang sama | KSEI sebagai agen pembayaran, dana 1 hari kerja sebelum pembayaran |
| Penentuan hak kupon | 2 hari kerja sebelum jatuh tempo (FAQ BI) | Recording date per tindakan korporasi (satu contoh KSEI) |
| Penyelesaian | DVP lewat BI-SSSS dan BI-RTGS | Kliring dan penyelesaian pasar modal: [[Pasar modal - kliring dan penyelesaian transaksi]] |
| Identitas investor | SID, rekening dana, rekening efek untuk ritel | Rekening efek lewat perusahaan efek dan KSEI |
| Parameter seri | T&C dan memorandum informasi | Prospektus, perjanjian perwaliamanatan |

### Implikasi perancangan sistem
| Area | Rancangan |
|---|---|
| Master instrumen | Kunci = kode seri dan ISIN; kolom: kelompok (SUN atau SBSN), jenis kupon atau imbalan, frekuensi, tenor, boleh diperdagangkan, akad (bila sukuk), sumber T&C |
| Imbalan lawan bunga | Satu model arus kas, label berbeda; jangan menulis "bunga" untuk sukuk di dokumen pelanggan |
| Identitas dan rekening | Hubungkan SID, rekening dana, rekening efek; lihat [[Sistem analis - kontrak API contract-first]] untuk kontrak ke mitra |
| Sumber kebenaran posisi | Sub-registry; rekonsiliasi harian dengan pelaporan ([[Pasar modal - kustodi pencatatan kepemilikan dan rekonsiliasi]]) |
| Pembayaran | Dana datang di hari yang sama dari sub-registry ke investor; kompensasi bila telat; simpan stempel waktu |
| Hari kerja | Kalender BI-SSSS dan jam operasional (06.30 sampai 18.30 WIB) untuk jendela setelmen |
| Perdagangan sekunder | Per seri apakah boleh diperdagangkan; lihat [[Pasar modal - Sistem perdagangan (OMS)]] |
| Valuasi dan agunan | Harga acuan, haircut, aturan jaminan dipisah ([[Pasar modal - Valuasi efek haircut dan LTV untuk produk jaminan]], [[Gadai saham (kerangka)]]) |
| Pengujian | Pembayaran jatuh libur, posisi berubah di 2 hari kerja sebelum jatuh tempo, seri tak boleh diperdagangkan, pelunasan dini ritel; lihat [[Skenario uji - normal anomaly dan abnormal flow]] |

### Anti-pattern
- Menganggap semua SBN ritel bisa dijual di pasar sekunder.
- Memakai konvensi obligasi korporasi (hari, penyelesaian, record date) untuk SBN tanpa mengecek T&C.
- Satu kolom "bunga" untuk SUN dan sukuk.
- Mengutip aturan penjualan ritel dari sumber lama yang sudah dicabut.
- Menurunkan sifat seri dari singkatan namanya.
- Menggabungkan jalur penatausahaan SBN dengan KSEI tanpa memeriksa sub-registry nasabah.

### Kapan jangan
- Jangan memakai catatan ini untuk menetapkan jadwal, kuota, atau hasil lelang: ambil dari DJPPR dan pengumuman resmi per seri.
- Jangan menyimpulkan kewajiban hukum dari catatan ini; tugas yang menyentuh pasal harus mengambil teks resmi terkini (UU SUN dan SBSN dan perubahannya, peraturan Menteri Keuangan, peraturan BI).
- Jangan menaruh skema akad per seri di sistem sebelum dicek ke memorandum informasi.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| SUN: definisi, SPN sampai 12 bulan diskonto, obligasi negara lebih dari 12 bulan, bentuk diperdagangkan atau tidak, penjualan lelang dan atau tanpa lelang, persetujuan DPR, konsultasi BI | cocok (teks asli UU 24/2002 versi BPK; perubahan terbaru tak terbaca) | https://peraturan.bpk.go.id/Download/32748/UU%20Nomor%2024%20Tahun%202002.pdf |
| SBSN: definisi, perusahaan penerbit, Aset SBSN, akad ijarah, mudarabah, musyarakah, istishna', akad lain dan kombinasi, imbalan, BI sebagai agen lelang, bentuk diperdagangkan atau tidak | cocok (teks asli UU 19/2008 versi BPK) | https://peraturan.bpk.go.id/Download/29218/UU%20Nomor%2019%20Tahun%202008.pdf |
| "Wakalah" sebagai jenis akad SBSN | dikoreksi (tidak disebut namanya di UU; masuk akad lainnya) | idem |
| Frekuensi bayar per seri (FR, VR, SPN, ORI, SBR, PBS, IFR, SPNS, SDHI, SR, ST, SW), alur pembayaran melalui sub-registry, hari yang sama, data kepemilikan 2 hari kerja sebelum jatuh tempo, contoh ORI017 | cocok (FAQ BI; frekuensi ST dan konvensi per seri perlu dicek ke T&C) | https://www.bi.go.id/id/fungsi-utama/sistem-pembayaran/nilai-besar/bi-ssss/Documents/FAQ_Pembayaran-Kupon-Bunga-Imbalan-dan-Pokok-SBN.pdf |
| BI-SSSS: fungsi, peserta, DVP lewat BI-RTGS, jam operasional 06.30 sampai 18.30 dan setelmen sekunder sampai 17.00 | cocok (halaman BI) | https://www.bi.go.id/id/fungsi-utama/sistem-pembayaran/nilai-besar/bi-ssss/default.aspx |
| PMK 27/PMK.08/2020 (penjualan SUN ritel perdana) berstatus tidak berlaku, dicabut PMK 94/2025 | cocok (halaman basis data BPK; isi PMK 94/2025 tak dibaca) | https://peraturan.bpk.go.id/Details/136898/pmk-no-27pmk082020 |
| Sukuk korporasi: definisi OJK, pengumuman KSEI sukuk mudharabah korporasi dengan "Bagi Hasil" | cocok | https://www.ojk.go.id/id/regulasi/Documents/Pages/Penawaran-Umum-Efek-Bersifat-Utang-dan-atau-Sukuk-kepada-Pemodal-Profesional/pojk%2011-2018.pdf ; https://web.ksei.co.id/Announcement/Files/INKP1_INT_20260707_116112_ID.pdf |
| Sifat seri ritel (tenor, kupon tetap atau mengambang, boleh diperdagangkan atau tidak), jadwal penawaran, mitra distribusi, kuota, dealer utama, bookbuilding, private placement, konvensi hari SBN | tak terverifikasi: djppr.kemenkeu.go.id, media.kemenkeu.go.id, dan jdih.kemenkeu.go.id tidak dapat dijangkau dari lingkungan ini (gagal resolusi DNS); hanya ringkasan hasil pencarian | - |
| Peran dealer utama, peserta lelang BI-ETP, PADG lelang SBN di pasar perdana | tak terverifikasi (PDF BI tak dibaca; hanya ringkasan pencarian) | - |
| Pemetaan seri ke akad sukuk (SR, ST, SW, dan lain-lain); KSEI sebagai sub-registry; harga, hitung hari, dan setelmen sekunder SBN di bursa | tak terverifikasi | - |

Batas: catatan rujukan untuk perancang sistem dan analis, bukan nasihat investasi, keuangan, atau hukum.

## Verifikasi (2026-11-05): belum
UU 4/2023 sudah dicek dari teks PDF POJK 29/2025. Sumber DJPPR belum terjangkau, sehingga klaim seri dan akad SBN belum bisa diverifikasi.
Status `verified` tetap belum sampai alasan ini tertutup.

## Verifikasi (2026-11-06): pembaruan lanjutan
Pembaruan (2026-11-06): dari DJPPR (dibaca langsung): keterangan pers lelang SUN 3 September 2024 (dasar PMK 168/PMK.08/2019); dokumen pembukaan SR020 (1 Maret 2024, kupon 6,30 dan 6,40 persen, akad ijarah asset to be leased, minimal Rp1 juta). Dasar SBSN ritel PMK 125/PMK.08/2018 berlaku 21 September 2018 sampai 31 Desember 2024 dan dicabut PMK 137/2024 menurut JDIH Kemenkeu (status PMK 137 dari pencarian, belum dibuka). Pemetaan seri ke akad sukuk tetap belum.

## Verifikasi (2026-11-06): pembaruan lanjutan (2)
Pembaruan (2026-11-06): PMK 137/2024 mencabut PMK 125/PMK.08/2018 kini didukung langsung dari JDIH Kemenkeu: riwayat dokumen PMK 137/2024 mencantumkan "mencabut 125/PMK.08/2018" (tanggal 31 Des 2024, status Berlaku), dan halaman PMK 125/2018 menampilkan status dicabut. Sumber: https://jdih.kemenkeu.go.id/dok/pmk-137-tahun-2024/evaluasi dan https://jdih.kemenkeu.go.id/dok/125-pmk-08-2018 . Teks PMK 137/2024 sendiri belum dibuka; tanggal penetapan dan pengundangan (31 Des 2024, BN 2024 No. 1108) hanya dari hasil pencarian.

Pembaruan (2026-11-06): dealer utama belum terverifikasi isinya. Hasil pencarian hanya menyebut PMK 168/PMK.08/2021 (SUN), PMK 213/PMK.08/2019 dan PMK 107/PMK.08/2022 (SBSN, perubahan BN 621/2022). Status berlaku dan isi hak serta kewajiban belum dibaca. Sumber (hanya hasil pencarian): https://jdih.kemenkeu.go.id/download/d5e027a7-a7aa-421f-b5a1-57055fb7e52e/213~PMK.08~2019Per.pdf , https://jdih.kemenkeu.go.id/download/0e291b6d-3c76-499a-97b1-119c8993e77b/107~PMK.08~2022Per.pdf , https://pasal.id/peraturan/pmk/pmk-168-2021 .

Pembaruan (2026-11-06): sifat seri ritel dari sumber sekunder (Bareksa, Bisnis, Kontan, dan dokumen mitra BSI, bukan DJPPR) konsisten dengan kolom perdagangan di catatan: ORI dan SR dapat diperdagangkan setelah masa holding, SBR dan ST tidak. Tenor per seri berbeda menurut sumber: ORI tenor 3 dan 6 tahun, SR023 tenor 3 dan 5 tahun (kupon tetap dibayar bulanan), ST015 tenor 2 dan 4 tahun (mengambang dengan batas bawah). Karena itu kata "SR tenor tiga tahun" tidak boleh dipakai tanpa cek per seri. Frekuensi ST "per 3 bulan" pada FAQ BI belum dicocokkan.

Pembaruan (2026-11-06): situs DJPPR tidak terbaca. Alamat djppr.kemenkeu.go.id hanya memuat judul "DJPPR", dan www.djppr.kemenkeu.go.id gagal sertifikat. Karena itu tenor, kupon, jadwal, kuota, dan daftar mitra distribusi resmi tetap belum terverifikasi. Daftar mitra tidak ditemukan dari pencarian.

Pembaruan (2026-11-06): belum terverifikasi dan tetap belum: peran BI-ETP, peran KSEI sebagai sub-registry, dan pemetaan seri ke akad (ST, SW, SR per seri). Status tetap belum; frontmatter tidak diubah.

## Verifikasi (2026-11-06): pembaruan lanjutan (3)

Pembaruan (2026-11-06): memorandum informasi seri dibaca dari server DJPPR (media.kemenkeu.go.id). Teks PDF diambil dari salinan yang dikembalikan alat pengambil halaman, lalu diekstrak secara lokal, karena pembacaan biasa hanya memberi metadata. Hasil per seri: SR021T5 berakad ijarah asset to be leased, kupon tetap 6,45 persen per tahun, dibayar bulanan tanggal 10, dan dapat diperdagangkan di pasar sekunder. ORI021 berkupon tetap 4,90 persen, dibayar bulanan, dan dapat diperdagangkan di pasar sekunder (bursa, over the counter, atau ETP).

Pembaruan (2026-11-06): ST013T2 dan ST016T2 berakad wakalah, dengan imbalan mengambang dan batas bawah (minimal 6,40 dan 6,05 persen), disesuaikan setiap tiga bulan, dibayar setiap bulan tanggal 10, dan tidak dapat diperdagangkan. Ini membatalkan dugaan "ST per 3 bulan" pada tabel frekuensi: 3 bulan adalah periode penyesuaian kupon, sedangkan frekuensi bayar ST adalah bulanan. Isi tabel lama tidak diubah.

Pembaruan (2026-11-06): SBR013T2 tidak dapat diperdagangkan (memorandum SBR013T2). SBR014T2 berkupon mengambang dengan batas bawah, disesuaikan setiap tiga bulan, dan dibayar setiap bulan tanggal 10. Sifat tidak dapat diperdagangkan untuk SBR berlaku pada seri yang dibaca, bukan untuk semua seri SBR.

Pembaruan (2026-11-06): pemetaan akad berkembang. ST013T2 dan ST016T2 memakai wakalah, sehingga klaim "wakalah masuk akad lainnya" tidak lagi berlaku untuk dua seri itu. SR021T5 memakai ijarah. Akad SR lain, SW, PBS, IFR, dan SDHI belum dibaca.

Pembaruan (2026-11-06): PMK 137/2024 dibaca dari teks PDF JDIH Kemenkeu. Ditetapkan dan diundangkan 31 Desember 2024. Ketentuan penutupnya menyatakan PMK 125/PMK.08/2018 dicabut dan tidak berlaku. Cakupannya mencakup kriteria dan penetapan mitra distribusi, hak dan kewajiban mitra, dokumen transaksi, metode pemesanan, pengelolaan hasil penjualan, dan ketentuan akad syariah.

Pembaruan (2026-11-06): tetap belum terverifikasi: daftar mitra distribusi (halaman DJPPR pengumuman calon mitra 2025 hanya memuat judul; ringkasan pencarian menyebut tabel mitra pada memorandum SBR014T2, tetapi teks tabel tidak terbaca); dealer utama; peran BI-ETP (istilah ETP tercantum sebagai sarana perdagangan di memorandum ORI021 dan SR021T5, tetapi peran BI-ETP tidak dibaca); peran KSEI sebagai sub-registry; jadwal penawaran dan kuota per seri; konvensi hari hitung. Status tetap belum; frontmatter tidak diubah.

Sumber (dibaca langsung):
- https://media.kemenkeu.go.id/getmedia/28ea5688-6908-47d4-a413-0db33a50f2c7/Memorandum_Informasi_SR021T5.pdf
- https://media.kemenkeu.go.id/getmedia/f6e110b7-3f55-459e-a901-9fbd6bd3a966/esign-memorandum-informasi-ori-seri-ori021.pdf
- https://media.kemenkeu.go.id/getmedia/18f382f5-e476-4ed4-a13e-41afed5ba2bf/Memorandum_Informasi_ST013T2_1.pdf
- https://media.kemenkeu.go.id/getmedia/294dac77-81de-472c-9e60-41c5278fd6a3/Memorandum_Informasi_ST016T2-pdf.pdf
- https://media.kemenkeu.go.id/getmedia/4d6f5a8b-cead-4444-bcc9-0719eb6d3939/Memorandum-Informasi-SBR014T2.pdf (kupon dan tanggal bayar; tabel mitra tidak terbaca)
- https://media.kemenkeu.go.id/getmedia/a9920650-ced1-4a79-a86f-78f2c05ac4a0/Memorandum_Informasi_SBR013T2_vF-pdf.pdf
- https://jdih.kemenkeu.go.id/api/download/7728a8d5-f5f8-4031-8558-bf31a7df11d7/137 Tahun 2024.pdf (PMK 137/2024)

## Status (2026-11-06)
Dilewati atas permintaan pemilik. Tetap `verified: belum` dan tidak dihapus: catatan ini masih dirujuk hub Pasar modal dan sejumlah catatan lain (payment, backend, OMS, valuasi), jadi penghapusan akan memutus tautan. Penghapusan hanya dilakukan setelah pemilik mengonfirmasi secara eksplisit.
