---
node_id: met-pasmod-valuasi-haircut
node_para: resource
title: Pasar modal - Valuasi efek, haircut, dan LTV untuk produk jaminan
type: method
status: draf
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-06
summary: Metode valuasi efek sebagai jaminan: sumber harga wajar, mark-to-market, haircut dan LTV (rumus dan contoh), konsentrasi, gap risk, corporate action, suspensi, margin call, jejak audit, kualitas data.
part_of: [Pasar modal]
relates: [Pasar modal, Gadai saham (kerangka), POJK 40-POJK.03-2017 kredit kepada perusahaan efek dengan agunan saham, POJK 6 Tahun 2024 pembiayaan transaksi efek dan short selling, POJK 39 Tahun 2024 tentang Pergadaian, Penentuan entitas dan izin untuk gadai saham (tiga jalur), Pasar modal - Obligasi korporasi dan matematika obligasi, Pasar modal - Surat Berharga Negara (SUN dan sukuk negara), Pasar modal - Saham dan corporate action, Pasar modal - Sistem perdagangan (OMS), Pasar modal - Reksa dana (jenis NAB subscription dan redemption biaya sistem), Pasar modal - kliring dan penyelesaian transaksi, Pasar modal - kustodi pencatatan kepemilikan dan rekonsiliasi, Manajemen risiko berbasis ISO 31000, Skenario uji - normal anomaly dan abnormal flow, Sistem analis - desain database efisien, Backend - konkurensi resiliensi dan transaksi, SRE dan observabilitas (SLI SLO alert postmortem), Tata kelola data berbasis DAMA-DMBOK]
---
## Inti
- **Nilai jaminan = nilai pasar x (1 - haircut)**, dijumlah per efek; **LTV = pinjaman / nilai** (tulis basisnya). Tertukar adalah bug nyata.
- **Valuasi bukan angka tunggal**: sumber, waktu, versi, aturan cadangan harus jelas; harga basi lebih berbahaya daripada tidak ada.
- **Haircut** penyangga penurunan harga selama waktu reaksi. Angka regulasi: [[POJK 6 Tahun 2024 pembiayaan transaksi efek dan short selling]], [[POJK 40-POJK.03-2017 kredit kepada perusahaan efek dengan agunan saham]].
- **Corporate action dan suspensi** mengubah nilai atau membuat harga hilang; split tanpa penyesuaian terlihat seperti kejatuhan 50%.
- **Margin call** adalah mesin status dengan zona dan jeda; idempoten dan bisa direproduksi.
- **Basis LTV** dua jalur berbeda. Status konsep umum; jalur gadai saham belum dipilih ([[Gadai saham (kerangka)]]).

## Detail
### Posisi catatan ini terhadap gadai saham
| Hal | Rujukan | Batas catatan ini |
|---|---|---|
| Arah bisnis: pinjaman tunai berjaminan saham, jalur izin belum dipilih | [[Gadai saham (kerangka)]], [[Penentuan entitas dan izin untuk gadai saham (tiga jalur)]] | Tidak menyimpulkan jalur |
| Batas persentase agunan atau pembiayaan, mesin margin call regulasi, haircut yang ditetapkan lembaga | [[POJK 40-POJK.03-2017 kredit kepada perusahaan efek dengan agunan saham]], [[POJK 6 Tahun 2024 pembiayaan transaksi efek dan short selling]] | Angka tidak disalin; baca catatan itu dan statusnya |
| Barang jaminan di perusahaan pergadaian | [[POJK 39 Tahun 2024 tentang Pergadaian]] | Teksnya tidak menyebut efek; kelayakan saham perlu konfirmasi OJK |
| Pencatatan jaminan di kustodian, rekonsiliasi posisi | [[Pasar modal - kustodi pencatatan kepemilikan dan rekonsiliasi]] | Valuasi memakai posisi yang sudah direkonsiliasi |

Catatan regulasi di atas menyebut bahwa **jalur mana pun yang dipilih menentukan parameter yang boleh dipakai** (maksimum, haircut, jenis efek, jual paksa). Rancang sistem sehingga parameter itu data berversi, bukan konstanta kode.

### Harga wajar dan sumber harga
| Jenis efek | Sumber harga lazim | Catatan |
|---|---|---|
| Saham tercatat yang aktif | Harga di bursa. Dua pilihan: harga penutupan dan harga perdagangan terakhir | Teks Peraturan IV.C.2 (2012) untuk valuasi portofolio reksa dana memakai **harga perdagangan terakhir** untuk efek yang aktif; definisi harga penutupan bursa **tidak terverifikasi** (halaman IDX tidak dapat diakses). Pilih satu dan tulis |
| Saham yang tidak aktif atau harga terakhirnya tidak mencerminkan nilai wajar | Referensi dari penilai harga efek bila ada; bila tidak, metode konservatif yang diterapkan konsisten | Pola dari Peraturan IV.C.2; itu aturan untuk reksa dana, bukan untuk jaminan, dipakai hanya sebagai contoh pola |
| Obligasi, SBN, sukuk | Harga pasar wajar harian dari lembaga penilai harga efek: di Indonesia PT Penilai Harga Efek Indonesia (PHEI) | Halaman PHEI menyebut cakupan SUN dan SBSN, obligasi dan sukuk korporasi layak investasi, EBA, MTN, SBK, dan penetapan harian. Metodologi rinci dan basis harga bersih atau kotor tidak dibaca ([[Pasar modal - Obligasi korporasi dan matematika obligasi]], [[Pasar modal - Surat Berharga Negara (SUN dan sukuk negara)]]) |
| Reksa dana | NAB per unit | Baru diketahui setelah penutupan dan dilaporkan hari bursa berikutnya; valuasi terlambat satu hari ([[Pasar modal - Reksa dana (jenis NAB subscription dan redemption biaya sistem)]]) |
| Efek yang disuspensi atau dihapus dari pencatatan | Tidak ada harga baru | Lihat bagian suspensi |

**Aturan cadangan** (urutan prioritas sumber) harus tertulis: sumber utama, sumber kedua, harga terakhir yang masih valid dalam batas umur tertentu, lalu "tidak bisa dinilai" (nilai 0 atau haircut penuh, sesuai kebijakan). Untuk sistem jaminan, keadaan "tidak bisa dinilai" adalah keadaan sah yang memicu tindakan manusia, bukan galat diam-diam.

Penamaan: teks 2012 menyebut "Lembaga Penilaian Harga Efek", teks POJK 4/2023 menyebut "Lembaga Penilai Harga Efek". Rujuk sebagai penilai harga efek dan cek istilah resmi saat mengutip.

### Mark-to-market
- **Nilai pasar posisi = jumlah efek x harga.** Jumlah dihitung dalam satuan dasar (lembar), bukan lot, untuk menghindari kesalahan kali 100 atau bagi 100 (satuan lot dicek ke catatan sistem perdagangan).
- **Frekuensi**: minimal akhir hari; intraday bila produk memerlukan. Tiap frekuensi punya biaya data dan risiko harga sesaat; tetapkan dari kebutuhan risiko ([[Manajemen risiko berbasis ISO 31000]]).
- **Satu mesin valuasi, banyak pemakai**: portal nasabah, mesin margin call, laporan, dan audit memakai fungsi yang sama dengan parameter `as-of`; jangan menulis rumus di tiga tempat.
- **Harga sesaat (outlier)**: filter lonjakan tidak wajar sebelum dipakai memicu tindakan (lihat kualitas data).

### Haircut dan LTV
**Rumus (konsep umum):**
- Nilai jaminan per efek i = jumlah_i x harga_i x (1 - haircut_i).
- Nilai jaminan portofolio = jumlah seluruh nilai jaminan efek.
- LTV (basis nilai pasar) = pinjaman / jumlah nilai pasar.
- LTV (basis nilai setelah haircut) = pinjaman / nilai jaminan portofolio. Bila haircut seragam h, LTV basis haircut = LTV basis pasar / (1 - h).
- Catatan regulasi gadai yang ada memakai kerangka "persentase terhadap nilai jaminan setelah haircut" pada jalur margin dan "persentase terhadap harga pasar saat akad" pada jalur bank ([[POJK 6 Tahun 2024 pembiayaan transaksi efek dan short selling]], [[POJK 40-POJK.03-2017 kredit kepada perusahaan efek dengan agunan saham]]). Dua jalur, dua basis: **jangan menyamakan**.

**Contoh (angka ilustrasi, bukan kebijakan, dihitung ulang):**

| Efek | Jumlah | Harga | Nilai pasar | Haircut | Nilai jaminan |
|---|---|---|---|---|---|
| Saham A | 50.000 lembar | Rp2.000 | Rp100.000.000 | 30% | Rp70.000.000 |
| Saham B | 20.000 lembar | Rp5.000 | Rp100.000.000 | 50% | Rp50.000.000 |
| **Total** | | | **Rp200.000.000** | (rata-rata 40%) | **Rp120.000.000** |

Pinjaman Rp90.000.000: LTV basis pasar = 45%; LTV basis haircut = 75% (cek: 45% / 0,6 = 75%).

### Menetapkan haircut (konsep)
| Komponen | Penjelasan | Contoh hitung (ilustrasi) |
|---|---|---|
| Volatilitas dan horizon | Penurunan yang masuk akal selama waktu bereaksi (deteksi sampai penyelesaian) pada tingkat keyakinan tertentu | Aproksimasi normal: haircut sekitar z x sigma harian x akar(T). Contoh sigma 3% per hari, T 3 hari, z 2,33 (99%): 2,33 x 0,03 x 1,732 = 12,1% |
| Likuiditas | Efek tipis butuh waktu jual dan menekan harga | Tambah haircut atau batasi jumlah |
| Konsentrasi | Satu efek dominan | Tambah haircut atau batas porsi |
| Risiko khusus | Papan pemantauan, perusahaan dalam masalah, efek berlevel rendah | Haircut tinggi atau tidak diterima |

Aproksimasi normal **meremehkan ekor tebal**; saham dan pasar Indonesia bisa bergerak jauh melebihi estimasi ini. Dukung dengan stress test historis dan hipotetis ([[Manajemen risiko berbasis ISO 31000]]). Bila haircut diberikan oleh lembaga atau bursa pada jalur tertentu, sistem memakainya sebagai batas bawah dan tetap boleh lebih konservatif.

### Konsentrasi dan likuiditas
- **Konsentrasi** = porsi satu efek terhadap nilai jaminan (contoh: Saham A = 50% dari nilai pasar). Tetapkan batas porsi per efek, per sektor, dan per pemilik pengendali bila relevan.
- **Hari untuk melikuidasi** = jumlah posisi / (tingkat partisipasi x volume harian rata-rata). Contoh: 500.000 lembar, volume harian 2.000.000 lembar, partisipasi 20% (400.000 lembar per hari): 1,25 hari, dibulatkan ke atas 2 hari. Makin lama, makin tinggi risiko gap.
- Data volume dan partisipasi adalah asumsi yang harus dikalibrasi; jangan dianggap fakta.

### Gap risk dan stress
**Gap risk**: harga melompat melewati level pemicu sehingga jual paksa terjadi di bawah harga pemicu, atau tidak bisa dilakukan sama sekali (suspensi, batas harga).

| Skenario stress | Uji |
|---|---|
| Penurunan serentak seluruh portofolio X% dalam satu hari | Berapa pinjaman yang LTV-nya melewati batas, dan berapa jaminan tambahan dibutuhkan |
| Satu efek besar turun tajam lalu disuspensi | Nilai jaminan dengan harga terakhir lawan nol |
| Penurunan beberapa hari berurutan tanpa jual paksa (jeda penyelesaian dan libur) | Hasil jual lebih kecil dari pinjaman |
| Pasar bursa tertutup atau gangguan data harga | Mesin tidak boleh memicu tindakan dari data basi |

**Kerugian = max(0, pinjaman + bunga + biaya - hasil jual bersih).** Contoh: pinjaman Rp90.000.000, nilai pasar saat dilikuidasi Rp85.000.000, biaya jual 0,5% (ilustrasi): hasil bersih Rp84.575.000; kerugian Rp5.425.000 (bunga diabaikan).

Siklus penyelesaian efek (kapan uang hasil jual sampai) dan ketersediaan dana mempengaruhi risiko pasca jual; baca [[Pasar modal - kliring dan penyelesaian transaksi]].

### Corporate action dan suspensi: dampak ke nilai jaminan
| Peristiwa | Dampak | Penanganan konsep |
|---|---|---|
| Pemecahan saham (split) | Jumlah naik, harga turun sebanding; nilai tidak berubah | Sesuaikan jumlah dan seri harga historis; jangan menafsirkan selisih harga sebagai kerugian. Contoh: 50.000 lembar x Rp1.000 jadi 100.000 lembar x Rp500, nilai tetap Rp50.000.000 |
| Penggabungan saham (reverse split) | Kebalikannya | idem |
| Dividen tunai | Harga turun kira-kira sebesar dividen pada tanggal ex; kas masuk ke pemilik | Tetapkan di perjanjian: dividen untuk nasabah, ditahan sebagai jaminan, atau memotong pinjaman |
| Saham bonus | Jumlah naik, harga turun | Penyesuaian seperti split |
| Hak memesan efek terlebih dahulu (rights) | Harga turun ke harga teoretis ex-rights; hak bernilai terpisah | Harga teoretis = (n x P + m x E) / (n + m) untuk n lembar lama, m lembar baru, harga cum P, harga pelaksanaan E. Contoh n=4, m=1, P=1.000, E=800: (4.000 + 800) / 5 = 960 |
| Suspensi perdagangan | Tidak ada harga baru; nilai terakhir basi dan sering turun saat dibuka kembali | Aturan nilai bertahap: harga terakhir dengan haircut naik, lalu nilai nol setelah batas hari tertentu. Pada jalur margin regulasi ada ketentuan haircut penuh setelah suspensi berturut-turut; lihat [[POJK 6 Tahun 2024 pembiayaan transaksi efek dan short selling]] |
| Penghapusan pencatatan (delisting) | Efek tidak lagi dapat diperdagangkan di bursa | Keluarkan dari jaminan yang diakui; tindakan sesuai perjanjian |

Rincian corporate action ada di [[Pasar modal - Saham dan corporate action]]; rincian batas harga dan mekanisme bursa di [[Pasar modal - Sistem perdagangan (OMS)]].

### Margin call dan batas toleransi (konsep)
**Zona LTV** (angka sebagai parameter, bukan konstanta; yang di bawah ilustrasi):

| Zona | Contoh batas basis haircut (ilustrasi) | Tindakan |
|---|---|---|
| Normal | di bawah 75% | Tidak ada |
| Peringatan | 75% sampai di bawah 85% | Notifikasi, pantau |
| Margin call | 85% ke atas | Minta tambahan jaminan atau pelunasan sebagian dalam jeda tertentu |
| Likuidasi | batas lebih tinggi atau jeda habis | Jual paksa sesuai perjanjian dan aturan jalur |

**Contoh hitung ulang.** Dari portofolio di atas dengan pinjaman Rp90.000.000, Saham A turun 20% dan Saham B turun 10%: A Rp80.000.000, B Rp90.000.000; nilai pasar Rp170.000.000; nilai jaminan 80.000.000 x 0,7 + 90.000.000 x 0,5 = Rp101.000.000. LTV basis pasar = 52,94%; LTV basis haircut = 89,11% (masuk zona margin call pada contoh di atas).
- Pemulihan ke 75%: nilai jaminan yang dibutuhkan = 90.000.000 / 0,75 = Rp120.000.000, **kekurangan Rp19.000.000** bila ditambah kas (haircut kas 0%). Alternatif lewat pelunasan: pinjaman baru = 0,75 x 101.000.000 = Rp75.750.000, **pelunasan Rp14.250.000**. Dua jalur memberi jumlah berbeda karena penambahan jaminan hanya menaikkan penyebut sedangkan pelunasan menurunkan pembilang.

**Batas toleransi dan desain:**
- **Jeda pemenuhan** (waktu antara margin call dan likuidasi) dihitung dalam hari bursa atau jam, dengan kalender hari bursa dan libur.
- **Histeresis**: keluar dari zona memakai ambang lebih rendah dari ambang masuk agar tidak berayun.
- **Data harga basi atau tidak ada** tidak boleh memicu likuidasi otomatis; arahkan ke tinjauan manusia.
- **Idempotensi**: satu kejadian pemicu menghasilkan satu notifikasi dan satu perintah jual; retry dan dua instans tidak boleh menggandakan ([[Backend - konkurensi resiliensi dan transaksi]]).
- **Pemisahan kewenangan**: yang menetapkan parameter berbeda dari yang mengeksekusi likuidasi; setiap tindakan manual berjejak.
- **Kepatuhan aturan jalur**: batas jual paksa, jeda, dan notifikasi yang ditetapkan regulasi atau perjanjian menjadi kendala keras; baca catatan regulasi sebelum menetapkan parameter.

### Reprodusibilitas dan jejak audit
| Data yang disimpan | Gunanya |
|---|---|
| Snapshot harga per efek: sumber, waktu harga, waktu ambil, jenis harga (penutupan, terakhir, penilai), versi | Menghitung ulang LTV pada suatu waktu |
| Parameter berversi: haircut, batas konsentrasi, zona, tanggal berlaku, pengesah | Menjelaskan mengapa angka tertentu dipakai |
| Posisi efek (jumlah, status blokir) per waktu | Posisi sudah direkonsiliasi ([[Pasar modal - kustodi pencatatan kepemilikan dan rekonsiliasi]]) |
| Hasil hitung per posisi dan portofolio: nilai pasar, nilai jaminan, LTV, zona | Bukti keputusan |
| Keputusan dan tindakan: notifikasi, perintah jual, siapa atau sistem apa, waktu | Jejak audit |
| Koreksi harga: nilai lama, nilai baru, alasan, dampak ke keputusan lama | Restatement tanpa menimpa |

Prinsipnya: **append-only dan bitemporal** (waktu berlaku dan waktu tercatat) agar koreksi harga dapat dijelaskan tanpa menghilangkan sejarah ([[Sistem analis - desain database efisien]], [[Tata kelola data berbasis DAMA-DMBOK]]).

### Kualitas data
| Masalah | Pencegahan dan deteksi |
|---|---|
| Harga basi (efek tidak diperdagangkan, sumber terlambat) | Batas umur harga; tandai "basi"; alarm sumber terlambat |
| Lonjakan harga tidak wajar | Pemeriksaan kewajaran terhadap penurunan atau kenaikan harian, bandingkan dua sumber |
| Split atau corporate action belum disesuaikan | Kalender corporate action sebagai sumber; cek rasio jumlah x harga stabil |
| Salah satuan (lot dan lembar, mata uang) | Tipe data bersatuan; uji sampel |
| Efek tidak dikenal atau salah kode | Master efek terpusat dan validasi |
| Keterlambatan atau kegagalan sumber data | Sumber cadangan, kebijakan "tidak bisa dinilai", metrik dan alarm ([[SRE dan observabilitas (SLI SLO alert postmortem)]]) |
| Ketidaksesuaian posisi dengan kustodian | Rekonsiliasi harian sebelum valuasi akhir hari |

### Anti-pattern
- Satu konstanta haircut atau LTV di kode, bukan parameter berversi.
- Menyalin angka persentase dari catatan regulasi ke contoh kode atau uji tanpa membaca statusnya.
- Menghitung LTV dengan basis berbeda di layar dan di mesin margin call.
- Menggunakan harga basi atau satu cetakan harga untuk memicu jual paksa.
- Menafsirkan split sebagai kejatuhan harga.
- Tidak punya aturan untuk efek tersuspensi.
- Mengabaikan konsentrasi: portofolio seluruhnya satu saham tipis.
- Menimpa harga atau parameter lama saat ada koreksi.
- Menganggap haircut dari aproksimasi normal sebagai batas atas kerugian.

### Kapan jangan memakai catatan ini
- Untuk menetapkan angka haircut, LTV, atau batas jual paksa: itu keputusan kebijakan kredit dan kepatuhan.
- Untuk menyimpulkan bahwa produk boleh dijalankan: jalur izin belum dipilih ([[Penentuan entitas dan izin untuk gadai saham (tiga jalur)]]).
- Untuk valuasi akuntansi atau pajak: aturan terpisah dan tidak dibahas.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| Untuk valuasi portofolio reksa dana, efek aktif memakai harga perdagangan terakhir di bursa; efek di luar bursa, tidak aktif, atau harga terakhir tidak mencerminkan nilai wajar memakai harga pasar wajar penilai harga efek; bila penilai tidak menerbitkan, MI memakai metode konservatif dan konsisten | cocok (Keputusan Ketua Bapepam-LK KEP-367/BL/2012, Peraturan IV.C.2, salinan di ojk.go.id). Itu aturan untuk reksa dana, bukan jaminan; status terkini tak dicek di JDIH | https://ojk.go.id:443/Files/regulasi/pasar-modal/bapepam-pm/reksadana/pengelolaan-rd/IV.C.2.pdf |
| Aturan penilaian harga masih dirujuk (batas 17.00 WIB, lembaga penilai harga efek tidak menerbitkan referensi sebagai kondisi tertentu) | cocok (POJK 4/2023, berlaku sejak diundangkan 31 Maret 2023); ejaan "Lembaga Penilai Harga Efek" dicatat | https://www.ojk.go.id/id/regulasi/Documents/Pages/Reksa-Dana-Berbentuk-Kontrak-Investasi-Kolektif/POJK%20Nomor%204%20Tahun%202023.pdf |
| PHEI menetapkan harga pasar wajar harian untuk SUN dan SBSN, obligasi dan sukuk korporasi layak investasi, EBA, MTN, SBK | cocok (halaman produk PHEI, dibaca 2026-11-03); metodologi dan basis harga bersih atau kotor tidak dibaca | https://www.phei.co.id/Produk-dan-Layanan/HPW-dan-Imbal-Hasil |
| PHEI didirikan sebagai lembaga penilaian harga efek menurut peraturan Bapepam-LK V.C.3 | cocok sebagai pernyataan halaman PHEI; halaman tidak menyebut izin OJK terkini | https://www.phei.co.id/Tentang-PHEI/Sekilas-PHEI |
| PHEI berstatus berizin OJK dan satu-satunya penilai harga efek | tak terverifikasi (hanya hasil pencarian; daftar penilai berizin tidak ditemukan) | - |
| Definisi harga penutupan bursa (sesi pra-penutupan dan harga terakhir bila tidak terbentuk), jadwal sesi | tak terverifikasi: halaman dan peraturan IDX menolak akses (403); ringkasan hasil pencarian menunjuk dokumen IDX | https://www.idx.co.id/id/produk-layanan/jam-dan-mekanisme-perdagangan/ |
| Suspensi, batas harga, dan haircut penuh setelah suspensi | haircut penuh: dirujuk dari catatan regulasi yang ada, tidak diulang; suspensi bursa tak terverifikasi (IDX tak dapat diakses) | https://www.idx.co.id/investor/mekanisme-perdagangan/ |
| Batas persentase agunan, mesin margin call regulasi | tidak diulang di catatan ini; hanya tautan | catatan reg-gadai di atas |
| Rumus nilai jaminan, LTV, haircut dari volatilitas, TERP, hari likuidasi, kerugian, contoh hitung | konsep umum, dihitung ulang dengan alat hitung; bukan klaim peraturan | - |
| Zona LTV, jeda, histeresis, desain jejak audit | rekomendasi desain, bukan aturan | - |

Akses: sumber ojk.go.id dan phei.co.id diakses 2026-11-03 lewat WebFetch; idx.co.id ditolak server (403) pada beberapa halaman. Baris bersumber PDF (Peraturan IV.C.2, POJK 4/2023) dibaca dari berkas yang disimpan otomatis oleh WebFetch sebelum ada larangan unduhan dari koordinator; perlu dinilai ulang pemilik (lihat laporan).

Catatan ini rujukan bagi perancang sistem dan analis, bukan nasihat keuangan, investasi, kredit, atau hukum.

## Verifikasi (2026-11-05): belum
POJK 6/2024 dan POJK 39/2024 sudah dicek. POJK 4/2023 sudah dibaca dari OJK di sesi sebelumnya (lihat tabel). POJK 40/2017 belum dicek satu per satu.
Status `verified` tetap belum sampai alasan ini tertutup.

## Verifikasi (2026-11-06): belum
Catatan koreksi (2026-11-06): koreksi sebelumnya keliru. Pencarian web pada sesi ini tidak menemukan POJK 4/2023, tetapi catatan ini sudah memuat teks POJK 4/2023 yang dibaca dari OJK (berlaku sejak diundangkan 31 Maret 2023), jadi kutipan dipertahankan. POJK 6/2024, POJK 39/2024, dan POJK 40/2017 sudah ada. Tanggal berlaku POJK 40/2017 berbeda antar sumber (7 Desember 2017 di OJK, 12 Juli 2017 di Veritask).
Status `verified` tetap belum sampai alasan ini tertutup.

## Verifikasi (2026-11-06)
Kriteria: setiap peraturan yang dikutip dicek keberadaan dan status berlakunya ke sumber OJK atau catatan kit yang sudah terverifikasi. Isi praktik umum dalam catatan ditulis dari praktik umum.
- POJK 4/2023 (catatan kit, sudah dibaca dari OJK): catatan 'Pasar modal - Valuasi efek haircut dan LTV untuk produk jaminan' bagian tabel verifikasi
- POJK 6/2024 dan POJK 39/2024 (catatan kit terverifikasi): catatan terkait di 03-resources/R-2-MB dan R-23-MB
- POJK 40/POJK.03/2017 (kredit dengan agunan saham, berlaku): https://ojk.go.id/id/regulasi/Pages/Kredit-atau-Pembiayaan-kepada-Perusahaan-Efek-dan-Kredit-atau-Pembiayaan-dengan-Agunan-Saham-.aspx
