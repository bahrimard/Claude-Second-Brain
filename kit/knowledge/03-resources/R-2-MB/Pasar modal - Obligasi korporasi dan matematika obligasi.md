---
node_id: met-pasmod-instrumen-obligasi
node_para: resource
title: Pasar modal - Obligasi korporasi dan matematika obligasi
type: method
status: draf
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-05
summary: Struktur obligasi korporasi, peringkat, wali amanat, pembayaran lewat KSEI, matematika harga (bersih, kotor, bunga berjalan, yield, duration) dengan contoh hitung, risiko, dan implikasi desain sistem.
part_of: [Pasar modal]
relates: [Pasar modal, Pasar modal - Surat Berharga Negara (SUN dan sukuk negara), Pasar modal - Valuasi efek haircut dan LTV untuk produk jaminan, Pasar modal - kliring dan penyelesaian transaksi, Pasar modal - kustodi pencatatan kepemilikan dan rekonsiliasi, Manajemen risiko berbasis ISO 31000, Sistem analis - desain database efisien, Skenario uji - normal anomaly dan abnormal flow, Gadai saham (kerangka)]
---
## Inti
- **Obligasi = surat utang**: penerbit janji bayar kupon berkala dan pokok saat jatuh tempo. Harga hanya mendiskontokan arus kas itu dengan yield.
- **Harga dikutip bersih (clean)**; yang dibayar adalah harga kotor (dirty) = bersih + bunga berjalan. Satu angka "harga" tanpa label pasti salah di suatu tempat.
- **Rumus standar**, tetapi konvensi hari, siklus, dan aturan Indonesia harus dibaca dari prospektus dan sumber resmi per seri (**belum terverifikasi**, `verified: belum`).
- **Peringkat dan wali amanat** adalah pagar pengaman investor; kupon dan pokok untuk efek di KSEI lazim lewat KSEI sebagai agen pembayaran.
- **Pakai `Decimal` atau integer sen** dan simpan konvensi hitung hari per instrumen; jangan hardcode 30/360.
- **Duration dan yield** adalah turunan: simpan rumus dan konvensi bersama hasilnya agar bisa direproduksi.
- Bukan nasihat investasi.

## Detail
### Struktur dan istilah
| Istilah | Arti | Catatan sistem |
|---|---|---|
| Nominal (face, par, pokok) | Nilai yang dilunasi saat jatuh tempo; dasar hitung kupon | Simpan per unit dan per posisi |
| Kupon | Bunga berkala, persen per tahun dari nominal | Simpan tingkat, frekuensi, dan konvensi hari |
| Tenor | Jangka waktu sejak terbit sampai jatuh tempo | Beda dengan sisa tenor (sejak tanggal valuasi) |
| Tanggal jatuh tempo | Tanggal pelunasan pokok | Bila bukan hari kerja, pembayaran bergeser (lihat bagian KSEI) |
| Tanggal pembayaran kupon | Jadwal bunga | Simpan jadwal eksplisit per periode, jangan hanya rumus |
| Seri dan tahap | Satu program dapat terbit bertahap dan berseri | Kode efek dan ISIN per seri |
| Pelunasan (call, amortisasi) | Hak beli kembali atau pokok dibayar bertahap | Ubah arus kas; model sebagai jadwal, bukan satu angka |

### Jenis kupon
| Jenis | Arus kas | Catatan |
|---|---|---|
| Kupon tetap | Sama tiap periode | Contoh paling sederhana; sensitif suku bunga |
| Kupon mengambang | Kupon = acuan + spread, diatur ulang tiap periode | Acuan dan tanggal penetapan harus dicatat; durasi efektif kecil |
| Nol kupon (zero coupon) | Tanpa kupon, dijual diskon, dibayar nominal di akhir | Harga = nominal didiskontokan; duration Macaulay = jatuh tempo |
| Berkupon dan amortisasi | Pokok turun bertahap | Kupon dihitung dari pokok tersisa |
| Sukuk | Imbalan (bagi hasil, sewa, margin) alih-alih bunga | Struktur bergantung akad; lihat [[Pasar modal - Surat Berharga Negara (SUN dan sukuk negara)]] |

Dalam pengumuman KSEI yang dibaca, contoh efek korporasi memuat kolom jenis pembayaran "Bunga" atau "Bagi Hasil", frekuensi (triwulan), dan tingkat per tahun; ada kupon yang tertulis "to be confirmed" sebelum penetapan (indikasi kupon mengambang atau belum ditetapkan).

### Peringkat dan lembaga pemeringkat
- **Fungsi**: opini kemampuan emiten memenuhi kewajiban tepat waktu. Ringkasan resmi OJK memuat peringkat sebagai opini tentang kemampuan memenuhi kewajiban pembayaran secara tepat waktu oleh emiten.
- **Kewajiban**: ringkasan OJK untuk aturan pemeringkatan menyebut efek bersifat utang dan atau sukuk yang jatuh temponya lebih dari 1 tahun yang diterbitkan lewat penawaran umum wajib diperingkat, dan peringkat dimuat di kontrak perwaliamanatan dan prospektus. Penawaran umum kepada pemodal profesional tidak wajib diperingkat kecuali dilakukan bertahap (menurut aturan penawaran kepada pemodal profesional yang dibaca). Status berlaku terkini peraturan itu belum dicek.
- **Pemantauan**: peringkat tahunan wajib disampaikan ke OJK; perubahan peringkat diumumkan. Untuk sistem: peringkat adalah data berumur (tanggal terbit, masa berlaku), bukan atribut permanen.
- **Lembaga pemeringkat efek di situs OJK (diakses 2026-11-03)**: PT Pemeringkat Efek Indonesia (PEFINDO), PT Fitch Ratings Indonesia, PT Kredit Rating Indonesia; halaman OJK juga memuat nama PT Pemeringkat Kredit Indonesia tanpa rincian yang terbaca. Daftar ini berbeda dari daftar lembaga yang diakui untuk perhitungan ATMR perbankan; jangan disamakan.
- **Skala PEFINDO (contoh)**: dari idAAA (tertinggi) sampai idD (gagal bayar); idSD untuk gagal bayar selektif; tanda plus dan minus dapat ditambahkan pada idAA sampai idB; **investment grade menurut PEFINDO = idAAA sampai idBBB-**. Skala lembaga lain berbeda notasi; jangan memetakan antar-lembaga tanpa tabel yang disetujui pemilik risiko.

### Wali amanat dan dokumen terbitan
- Wali amanat = pihak yang mewakili kepentingan pemegang efek bersifat utang dan atau sukuk. Kontrak perwaliamanatan dibuat dalam setiap penerbitan efek bersifat utang dan atau sukuk, secara notariil, dan wali amanat memantau kewajiban emiten dan melaksanakan keputusan rapat umum pemegang efek (sesuai peraturan OJK tentang kontrak perwaliamanatan yang dibaca).
- Pemegang efek **tidak** berhubungan langsung dengan emiten untuk urusan wanprestasi; rapat umum pemegang efek dan wali amanat jadi saluran. Pengumuman KSEI mencantumkan wali amanat (bank) sebagai tembusan; sistem perlu menyimpan wali amanat per seri.
- Dokumen yang menentukan angka: prospektus, perjanjian perwaliamanatan, perjanjian agen pembayaran. Konvensi hari, jadwal, denda, dan hak call ada di sana.

### Penawaran umum, pencatatan, dan perdagangan
| Tahap | Isi | Status verifikasi |
|---|---|---|
| Penawaran umum | Emiten mengajukan pernyataan pendaftaran ke OJK; efek dijual ke publik setelah pernyataan efektif | Definisi dasar cocok; urutan rinci dan tenggat tak diverifikasi |
| Penawaran terbatas / tanpa penawaran umum | Penerbitan lewat peraturan tersendiri (contoh pengumuman KSEI merujuk peraturan OJK tentang penerbitan tanpa penawaran umum) | Cocok sebagai keberadaan jalur |
| Pencatatan dan penyimpanan | Efek didaftarkan di KSEI (penitipan kolektif); distribusi ke rekening efek setelah dokumen lengkap | Cocok untuk persyaratan KSEI |
| Pencatatan di bursa dan perdagangan | Obligasi dan sukuk diperdagangkan di bursa dan di luar bursa | **Tak terverifikasi** (halaman BEI tak dapat dibaca); sumber sekunder menyebut sistem FITS, jangan dijadikan fakta |

### Harga: bersih, kotor, bunga berjalan
- Kutipan harga: **persen dari nominal** (mis. 97,40 berarti 97,40 persen dari nominal). Sumber resmi BEI untuk kutipan ini tak terbaca; ini konvensi umum yang dicek per venue.
- **Harga bersih (clean)** tidak memuat bunga berjalan. **Harga kotor (dirty, full)** = bersih + bunga berjalan; inilah jumlah yang berpindah (per nominal).
- **Bunga berjalan (accrued interest)** = nominal x kupon x (hari sejak kupon terakhir sampai tanggal penyelesaian) / basis tahun. Pembeli mengganti bunga yang sudah "terbit" ke penjual; kupon penuh yang dibayar nanti sebagian milik penjual.
- Tanggal yang dipakai adalah **tanggal penyelesaian**, bukan tanggal transaksi.

### Konvensi hitung hari
| Konvensi | Hari dalam periode | Basis tahun | Catatan |
|---|---|---|---|
| 30/360 | Tiap bulan dianggap 30 hari | 360 | Dihitung: 360 x (selisih tahun) + 30 x (selisih bulan) + selisih tanggal; ada varian untuk tanggal 31 dan akhir Februari |
| Aktual/aktual | Hari kalender sebenarnya | Hari aktual dalam tahun atau periode | Umum untuk surat berharga pemerintah di banyak negara (belum dicek untuk SBN Indonesia) |
| Aktual/365, aktual/360 | Hari aktual | 365 atau 360 | Sering untuk instrumen pasar uang |

**Yang terverifikasi untuk Indonesia: satu pengumuman KSEI (pendaftaran MTN korporasi tanpa penawaran umum) mencantumkan perhitungan bunga 30/360.** Itu tidak membuktikan semua obligasi korporasi memakai 30/360 atau cara menangani 31 hari dan Februari. Hitung hari obligasi pemerintah: lihat [[Pasar modal - Surat Berharga Negara (SUN dan sukuk negara)]]; belum diverifikasi.

### Yield, current yield, duration
| Ukuran | Definisi | Rumus |
|---|---|---|
| Yield to maturity (YTM) | Tingkat diskonto tunggal yang menyamakan nilai kini semua arus kas dengan harga kotor | Selesaikan harga = jumlah arus kas diskonto; tak ada solusi tertutup, pakai iterasi (Newton atau bisection) |
| Current yield | Kupon tahunan dibagi harga bersih | CY = kupon tahunan / harga bersih; mengabaikan sisa tenor dan selisih terhadap par |
| Macaulay duration | Rata-rata tertimbang waktu arus kas (bobot = nilai kini arus kas / harga) | Jumlah waktu x PV / harga, dalam periode lalu dibagi frekuensi menjadi tahun |
| Modified duration | Sensitivitas harga terhadap yield | ModD = MacD (tahun) / (1 + y/m), m = frekuensi kupon per tahun |
| Pendekatan perubahan harga | Untuk perubahan yield kecil | Perubahan harga persen kira-kira = minus ModD x perubahan yield; kurang akurat untuk perubahan besar (perlu konveksitas) |

Harga pada tanggal kupon (clean = dirty), dengan i = y/m dan n periode tersisa: harga = jumlah dari k=1 sampai n untuk C/(1+i)^k, ditambah F/(1+i)^n. Di antara tanggal kupon, dengan w = hari berlalu / hari periode: harga kotor = jumlah arus kas diskonto dengan eksponen (k - w); bersih = kotor - bunga berjalan.

### Contoh hitung (dihitung ulang dengan aritmetika presisi tinggi)
Obligasi rekaan: nominal 100, **kupon 8 persen per tahun dibayar triwulanan (2 per periode), tenor 3 tahun (n = 12 periode)**, yield pasar 9 persen per tahun (majemuk triwulanan; i = 2,25 persen per periode).

| Hasil | Angka |
|---|---|
| Harga (pada tanggal kupon, bersih = kotor) | **97,3963** persen dari nominal |
| Cek: yield sama dengan kupon (8 persen) | Harga = 100,0000 (par) |
| Current yield | 8 persen / 97,3963 = **8,2139 persen** |
| Macaulay duration | 10,7671 periode = **2,6918 tahun** |
| Modified duration | 2,6918 / 1,0225 = **2,6325** |
| Yield naik ke 10 persen | Harga **94,8711** (turun 2,5927 persen; pendekatan modified duration: 2,6325 persen, selisih karena konveksitas) |
| Nol kupon 2 tahun, yield 9 persen tahunan | 100 / 1,09^2 = **84,1680** |

**Bunga berjalan** untuk obligasi yang sama dengan nominal Rp1.000.000.000: kupon terakhir 18 Desember 2025, kupon berikut 18 Maret 2026, penyelesaian 3 Februari 2026.
- Hari 30/360 = 360 x 1 + 30 x (2 - 12) + (3 - 18) = **45 hari** (hari kalender aktual = 47; beda konvensi, beda angka).
- Bunga berjalan = 1.000.000.000 x 8% x 45/360 = **Rp10.000.000** (1,0000 per 100). Kupon penuh triwulanan = Rp20.000.000.
- Pada yield 9 persen yang sama, w = 45/90 = 0,5 periode: harga kotor **98,4859**, bersih **97,4859**; bila harga bersih dikira kotor, settlement salah Rp10.000.000 per Rp1.000.000.000 nominal.
- Pada tanggal kupon harga bersih 97,3963 (Rp973.963.053 per Rp1 miliar); 45 hari kemudian pada yield yang sama bersih 97,4859, karena harga mendekati par seiring waktu (pull to par).

Catatan: contoh ini matematika buku teks dengan konvensi yang dinyatakan; **bukan kutipan harga pasar, bukan klaim konvensi yield pasar Indonesia** (frekuensi majemuk yield acuan harus dicek per sumber harga).

### Risiko
| Risiko | Arti | Pengelolaan |
|---|---|---|
| Kredit | Emiten gagal atau terlambat bayar; peringkat turun | Peringkat, limit emiten dan sektor, pemantauan wali amanat |
| Suku bunga | Yield naik berarti harga turun; sensitivitas ~ duration | Duration dan DV01 per portofolio; stress test |
| Likuiditas | Sulit dijual cepat tanpa diskon besar | Pangkas nilai atau haircut; lihat [[Pasar modal - Valuasi efek haircut dan LTV untuk produk jaminan]] |
| Call dan pelunasan awal | Penerbit melunasi sebelum jatuh tempo; reinvestasi pada yield lebih rendah | Modelkan jadwal call; hitung yield to call |
| Penyelesaian dan operasional | Kegagalan penyelesaian, salah record date | Lihat [[Pasar modal - kliring dan penyelesaian transaksi]] |
| Kepatuhan dan dokumen | Salah baca syarat terbitan | Dokumen terbitan sebagai sumber kebenaran |

Kerangka risiko umum: [[Manajemen risiko berbasis ISO 31000]].

### Pembayaran kupon dan pokok lewat KSEI (terverifikasi sebagian)
- Peraturan KSEI tentang pendaftaran efek bersifat utang dan sukuk (lampiran SK Direksi tertanggal 15 Oktober 2020, versi yang dibaca) menetapkan: untuk efek tenor lebih dari 1 tahun atau tanpa batas waktu, **penerbit wajib menunjuk KSEI sebagai agen pembayaran**; tugas KSEI mencakup distribusi bunga atau imbal hasil, pembayaran pokok, konversi, serta pemotongan dan penyetoran pajak atas pembayaran bunga atau imbal hasil.
- **Dana harus tersedia di rekening KSEI selambat-lambatnya 1 hari kerja sebelum tanggal pembayaran**, pada jam sesuai surat permintaan dana. Definisi hari kerja: hari layanan kustodian sentral dan penyelesaian KSEI, Senin sampai Jumat kecuali libur nasional atau hari libur yang ditetapkan KSEI.
- Contoh pengumuman KSEI untuk satu emiten (Juni 2026): tanggal penentuan pemegang rekening yang berhak (recording date) 7 Juli 2026; tanggal pembayaran 13 Juli 2026 (Senin); tanggal jatuh tempo seri tercatat 11 Juli 2026 (Sabtu). **Artinya pembayaran bergeser ke hari kerja berikutnya; ini satu contoh, bukan aturan umum jarak recording date.** Pengumuman memuat juga tanggal penyerahan bukti rekam SKD atau DGT (administrasi pajak) dan petunjuk penggunaan C-BEST untuk tindakan korporasi.
- Pemegang rekening yang berhak menerima bunga atau dividen mengirim instruksi transfer dana (WT) di C-BEST dari rekening efek ke rekening operasional di bank pembayaran (menurut pengumuman KSEI Oktober 2025 yang dibaca).
- Recording date untuk obligasi umum (bukan efek beragun aset) tidak ditemukan sebagai definisi umum di dokumen yang dibaca: tulis sebagai **asumsi** bahwa tanggal ditentukan penerbit dan diumumkan KSEI per tindakan korporasi.

### Implikasi perancangan sistem
| Area | Rancangan |
|---|---|
| Presisi | `Decimal` atau integer satuan terkecil; hindari float. Tentukan aturan pembulatan (per kupon atau per posisi) dan uji terhadap angka resmi per seri |
| Model data | Instrumen (kode, ISIN, nominal, kupon, frekuensi, konvensi hari, jatuh tempo, call), jadwal arus kas eksplisit, peringkat bertanggal, wali amanat dan agen pembayaran; lihat [[Sistem analis - desain database efisien]] |
| Hari kerja dan libur | Kalender bursa, KSEI, dan sistem pembayaran bisa berbeda; sediakan kalender terpisah dan aturan geser pembayaran per dokumen terbitan |
| Record date dan posisi | Hak kupon ditentukan posisi pada recording date, bukan saat pembayaran; simpan posisi tanggal-per-tanggal untuk menjawab sengketa |
| Pembayaran | Dana masuk lewat agen pembayaran dan rekening efek; rekonsiliasi dengan pemberitahuan KSEI ([[Pasar modal - kustodi pencatatan kepemilikan dan rekonsiliasi]]) |
| Pajak | Pemotongan dilakukan di rantai pembayaran; simpan bruto dan neto. Tarif dan aturan di luar cakupan catatan ini |
| Valuasi | Pisahkan harga bersih, kotor, dan bunga berjalan; sumber harga dan konvensi yield dicatat ([[Pasar modal - Valuasi efek haircut dan LTV untuk produk jaminan]]) |
| Pengujian | Skenario: pembayaran jatuh libur, akhir Februari, tanggal 31, call, amortisasi, penyelesaian di antara kupon; lihat [[Skenario uji - normal anomaly dan abnormal flow]] |
| Jaminan | Obligasi sebagai agunan mengikuti aturan terpisah ([[Gadai saham (kerangka)]]) |

### Anti-pattern
- Satu kolom `harga` tanpa label bersih atau kotor.
- Float untuk uang atau persen; kupon dihitung dari tingkat yang sudah dibulatkan.
- Hardcode 30/360 atau 365 untuk semua instrumen.
- Menganggap pembayaran selalu pada tanggal kupon nominal tanpa kalender hari kerja.
- Peringkat disimpan sebagai teks bebas tanpa tanggal dan lembaga.
- Menyamakan current yield dengan YTM.
- Menyalin angka dari prospektus tanpa menyimpan sumbernya.

### Kapan jangan
- Jangan memakai catatan ini sebagai dasar harga transaksi atau penetapan agunan; pakai harga acuan resmi dan kebijakan yang disetujui.
- Jangan menyimpulkan kewajiban hukum dari catatan ini; verifikasi ke peraturan OJK, KSEI, dan dokumen terbitan bila tugas menyentuh pasal.
- Jangan memakai contoh hitung sebagai data uji produksi tanpa mencocokkan konvensi dengan instrumen nyata.
- Untuk obligasi pemerintah dan sukuk negara, pakai [[Pasar modal - Surat Berharga Negara (SUN dan sukuk negara)]]; untuk saham dan tindakan korporasi lihat hub [[Pasar modal]].

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| Peringkat wajib untuk efek utang atau sukuk yang jatuh temponya lebih dari 1 tahun lewat penawaran umum; dimuat di kontrak perwaliamanatan dan prospektus; peringkat tahunan ke OJK | cocok (isi ringkasan resmi; status berlaku terkini belum dicek) | https://www.ojk.go.id/id/regulasi/Documents/Pages/Pemeringkatan-Efek-Bersifat-Utang-dan-atau-Sukuk/summary%20pojk%2049-2020.pdf |
| Penawaran umum kepada pemodal profesional tidak wajib peringkat kecuali bertahap | cocok (teks aturan yang dibaca; status terkini belum dicek) | https://www.ojk.go.id/id/regulasi/Documents/Pages/Penawaran-Umum-Efek-Bersifat-Utang-dan-atau-Sukuk-kepada-Pemodal-Profesional/pojk%2011-2018.pdf |
| Wali amanat mewakili pemegang efek; kontrak perwaliamanatan wajib notariil; tugas pemantauan | cocok (teks yang dibaca) | https://www.ojk.go.id/id/regulasi/Documents/Pages/Kontrak-Perwaliamanatan-Efek-Bersifat-Utang-dan-atau-Sukuk--/POJK%2020-2020.pdf |
| Daftar perusahaan pemeringkat efek di OJK (PEFINDO, Fitch Ratings Indonesia, Kredit Rating Indonesia; nama keempat tanpa rincian) | cocok, diakses 2026-11-03 | https://pasarmodal.ojk.go.id/PerusahaanPemeringkatEfek/Detail/KRI ; https://pasarmodal.ojk.go.id/PerusahaanPemeringkatEfek/Detail/PEFINDO ; https://pasarmodal.ojk.go.id/PerusahaanPemeringkatEfek/Detail/FITCHRATINGS |
| Skala PEFINDO idAAA sampai idD, plus dan minus idAA sampai idB, investment grade idAAA sampai idBBB- | cocok | https://www.pefindo.com/services/index/igrade (investment grade); dokumen simbol peringkat PEFINDO di pefindo.com (skala) |
| KSEI agen pembayaran wajib untuk tenor lebih dari 1 tahun; dana 1 hari kerja sebelum pembayaran; definisi hari kerja; tugas pajak | cocok (peraturan KSEI II-B versi Oktober 2020; amandemen terbaru belum dicek) | https://web.ksei.co.id/files/Peraturan_KSEI_Nomor_II-B_tentang_Pendaftaran_EBU_UPLOAD.PDF |
| Contoh MTN: perhitungan bunga 30/360, tiap 3 bulan, kupon tetap | cocok untuk satu seri; **aturan umum konvensi hitung hari obligasi korporasi tak terverifikasi** (prospektus di idx.co.id dari hasil pencarian tak dapat dibuka: 403) | https://web.ksei.co.id/Announcement/Files/188524_ksei_7793_dir_1225_202512151816.pdf |
| Contoh jadwal: recording date 7 Juli 2026, bayar 13 Juli 2026, jatuh tempo seri 11 Juli 2026 (Sabtu) | cocok untuk satu emiten; bukan aturan umum | https://web.ksei.co.id/Announcement/Files/INKP1_INT_20260707_116112_ID.pdf |
| Distribusi hak lewat C-BEST; instruksi WT ke rekening operasional | cocok | https://web.ksei.co.id/ksei_news/read/17637/Reminder-CA-Pendistribusian-Laporan-dan-Pendistribusian-Hak-CA-melalui-C-BEST-per-tanggal-06-October-2025 |
| Harga obligasi dikutip persen dari nominal di BEI; sistem FITS; satuan lot; siklus penyelesaian | tak terverifikasi (idx.co.id: 403) | - |
| Recording date umum untuk obligasi; denda keterlambatan 1 persen per tahun | tak terverifikasi (ditemukan hanya lewat ringkasan pencarian, dokumen tak terbaca) | - |
| Rumus harga, bunga berjalan, YTM, CY, duration, contoh hitung | dikoreksi/dihitung ulang (aritmetika presisi tinggi; harga 97,3963; ModD 2,6325; AI 45 hari = 1,0000 per 100) | pengetahuan umum teori keuangan; tak bergantung pada sumber Indonesia |

Batas: catatan rujukan untuk perancang sistem dan analis, bukan nasihat investasi, keuangan, atau hukum.

## Verifikasi (2026-11-05)
Klaim yang dikutip dicek ke sumber resmi atau katalog. Isi praktik umum dalam catatan ditulis dari praktik umum, bukan dikutip dari standar.
- ISO 31000:2018: https://scc-ccn.ca/standardsdb/standards/8164398
