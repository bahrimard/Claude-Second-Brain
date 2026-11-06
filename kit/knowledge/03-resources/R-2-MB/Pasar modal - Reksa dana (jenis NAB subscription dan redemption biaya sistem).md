---
node_id: met-pasmod-reksa-dana
node_para: resource
title: Pasar modal - Reksa dana (jenis, NAB, subscription dan redemption, biaya, sistem)
type: method
status: draf
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-06
summary: Reksa dana di Indonesia: jenis, para pihak, prospektus, hitung NAB per unit dengan contoh, cut-off dan harga unit, siklus redemption, biaya, risiko, dan implikasi desain sistem. Status regulasi terkini belum dicek.
part_of: [Pasar modal]
relates: [Pasar modal, Gadai saham (kerangka), Pasar modal - Valuasi efek haircut dan LTV untuk produk jaminan, Pasar modal - kustodi pencatatan kepemilikan dan rekonsiliasi, Pasar modal - kliring dan penyelesaian transaksi, Pasar modal - Obligasi korporasi dan matematika obligasi, Pasar modal - Surat Berharga Negara (SUN dan sukuk negara), Pasar modal - Saham dan corporate action, UU 4 Tahun 2023 pengembangan dan penguatan sektor keuangan (P2SK), Sistem analis - desain database efisien, Sistem analis - kontrak API contract-first, Backend - konkurensi resiliensi dan transaksi, Skenario uji - normal anomaly dan abnormal flow, Tata kelola data berbasis DAMA-DMBOK, SRE dan observabilitas (SLI SLO alert postmortem)]
---
## Inti
- **Reksa dana = wadah dana kolektif yang dikelola manajer investasi (MI)**; investor memegang unit penyertaan, bukan efek. Kustodian menyimpan aset dan menghitung NAB per unit.
- **NAB per unit = (aset pada nilai pasar wajar - liabilitas) / unit beredar** (konsep umum; contoh di Detail).
- **Harga unit forward pricing**: perintah lengkap sampai 13.00 WIB memakai NAB akhir hari bursa itu, sesudahnya NAB hari berikutnya (POJK 23/2016).
- **Siklus**: dana beli masuk kustodian paling lambat akhir hari bursa perintah; pembayaran redemption paling lambat 7 hari bursa (batas atas).
- **Alur digital lewat S-INVEST (KSEI)**: instruksi T+0, alokasi unit kustodian T+1.
- **Unit presisi, NAB berversi, rekonsiliasi harian** terhadap kustodian. Pembulatan, cut-off, dan koreksi NAB adalah sumber bug utama.
- **Status regulasi terkini belum dikonfirmasi** (belum dicek di JDIH).

## Detail
### Jenis reksa dana
Pembagian klasik menurut komposisi portofolio (teks POJK 47/2015, salinan di peraturan.bpk.go.id; OJK masih merujuknya di POJK 33/2024):

| Jenis | Ketentuan portofolio menurut teks | Catatan desain |
|---|---|---|
| Pasar uang | Hanya instrumen pasar uang dalam negeri dan/atau efek bersifat utang dengan jangka waktu atau sisa jatuh tempo tidak lebih dari 1 tahun. Dilarang memungut biaya penjualan dan pembelian kembali | Sistem biaya harus bisa memaksa biaya 0 untuk jenis ini |
| Pendapatan tetap | Paling sedikit 80% NAB pada efek bersifat utang | Valuasi harian bergantung harga wajar obligasi ([[Pasar modal - Obligasi korporasi dan matematika obligasi]], [[Pasar modal - Valuasi efek haircut dan LTV untuk produk jaminan]]) |
| Saham | Paling sedikit 80% NAB pada efek bersifat ekuitas | Terkena corporate action ([[Pasar modal - Saham dan corporate action]]) |
| Campuran | Ekuitas, efek utang, dan/atau pasar uang masing-masing paling banyak 79% NAB; wajib ada ekuitas dan efek utang | Batas dihitung terhadap NAB, bukan terhadap modal awal |
| Terproteksi, dengan penjaminan, indeks | Diatur pedoman tersendiri (POJK 48/2015). Terproteksi: prospektus wajib memuat mekanisme proteksi dan jangka waktunya; dengan penjaminan: ada kontrak penjaminan notariil; indeks: paling sedikit 80% NAB pada efek dalam indeks acuan | Penawaran terproteksi dan dengan penjaminan bersifat terbatas (masa penawaran dan jumlah unit); reksa dana indeks dapat terus menerus atau terbatas |
| ETF (unit diperdagangkan di bursa) | Diatur aturan khusus (halaman OJK POJK 49/2015; ada POJK 2/2026 untuk ETF beraset dasar emas; **isinya tidak dibaca**) | Unit dibeli-jual di bursa lewat perusahaan efek, bukan lewat agen penjual: alurnya mirip saham ([[Pasar modal - kliring dan penyelesaian transaksi]]) |

Ada juga reksa dana syariah, penyertaan terbatas, target waktu, dan bentuk perseroan; **tidak dibahas di sini**. Reksa dana yang membeli unit reksa dana lain (fund of funds) dan reksa dana berbasis efek luar negeri punya aturan sendiri di POJK 33/2024.

### Para pihak
| Pihak | Peran menurut teks POJK 23/2016 | Catatan |
|---|---|---|
| Manajer investasi (MI) | Mengelola portofolio, menghitung nilai pasar wajar efek tiap hari bursa dan menyampaikannya ke kustodian, wajib melakukan pembelian kembali unit pada reksa dana terbuka | Menunjuk agen penjual lewat perjanjian tertulis |
| Bank kustodian | Bank umum yang disetujui OJK; menitipkan aset reksa dana, menghitung NAB per unit tiap hari bursa, menerbitkan unit setelah perintah lengkap dan dana diterima, membayar redemption, membukukan reksa dana, mengirim konfirmasi dan laporan ke pemegang unit | Wajib menolak instruksi MI yang jelas melanggar aturan atau kontrak |
| Agen penjual efek reksa dana (APERD) | Memasarkan dan menerima transaksi unit atas nama MI; menurut halaman OJK bisa berupa perantara pedagang efek khusus pemasaran reksa dana, dan bisa bekerja sama dengan gerai penjualan (jenis APERD lain, mis. bank, tidak diverifikasi). Perantara teknologi finansial dapat menjadi APERD atau gerai sesuai halaman OJK 2019 | Aturan APERD: POJK 39/2014 (hanya dilihat lewat halaman OJK, teksnya tidak dibaca) |
| Pemegang unit penyertaan (investor) | Memiliki bagian kepentingan dalam portofolio kolektif; hak mencakup laporan berkala, informasi NAB harian, dan menjual kembali (menurut penjelasan POJK 25/2020) | Identitas lewat SID di S-INVEST |
| OJK | Regulator dan penerima pelaporan NAB serta laporan reksa dana | |
| KSEI | Lembaga penyimpanan dan penyelesaian; mengelola S-INVEST dan rekening IFUA | Peraturan KSEI X-A, X-B, VI-B mengatur pendaftaran, penggunaan, dan biaya (tidak dibaca isinya) |

### Dokumen
| Dokumen | Isi dan fungsi | Catatan |
|---|---|---|
| Kontrak investasi kolektif | Kontrak MI dan bank kustodian yang mengikat pemegang unit | Dibuat notariil (menurut ringkasan hasil pencarian OJK; tidak diverifikasi di teks) |
| Prospektus | Wajib memuat antara lain kebijakan investasi, metode penghitungan nilai pasar wajar dan NAB, alokasi biaya (beban MI, reksa dana, investor), perpajakan, faktor risiko utama, hak pemodal, tata cara pembelian dan penjualan kembali, pembubaran dan likuidasi (POJK 25/2020); wajib diperbarui bila fakta material berubah, mis. biaya | Sumber kebenaran aturan produk: cut-off, minimum transaksi, biaya |
| Ikhtisar keuangan singkat | Bagian prospektus dengan format baku: total hasil investasi, hasil setelah biaya pemasaran, biaya operasi, perputaran portofolio, dan persentase penghasilan kena pajak untuk periode tertentu | **"Fund fact sheet" adalah istilah industri**; teks resmi yang dibaca adalah ikhtisar ini, kewajiban FFS bulanan tidak diverifikasi |
| Konfirmasi dan laporan pemegang unit | Konfirmasi kepemilikan memuat antara lain NAB yang dipakai, unit sebelum dan sesudah transaksi, biaya; laporan berkala paling lambat hari ke-12 bulan berikutnya bila ada mutasi unit (POJK 23/2016 sebagaimana diubah POJK 4/2023) | Wajib bisa direproduksi dari data transaksi |

### NAB dan NAB per unit
- **NAB** = nilai wajar seluruh aset - seluruh liabilitas. Aset bukan harga beli: dinilai pada **nilai pasar wajar** yang dihitung MI tiap hari bursa. Untuk saham yang aktif diperdagangkan dipakai harga perdagangan terakhir di bursa; efek di luar bursa, tidak aktif, atau yang harga terakhirnya tidak mencerminkan nilai wajar memakai harga pasar wajar dari lembaga penilaian harga efek (teks Peraturan IV.C.2, 2012). Detail sumber harga ada di [[Pasar modal - Valuasi efek haircut dan LTV untuk produk jaminan]].
- **NAB per unit = NAB / unit beredar.** NAB awal per unit ditetapkan Rp1.000 untuk reksa dana rupiah (teks POJK 23/2016; ada pengecualian untuk ETF).
- Liabilitas mencakup biaya yang sudah berjalan tetapi belum dibayar (pengelolaan MI, kustodian), utang transaksi efek, dan sebagainya. Lupa mengakrualkan biaya membuat NAB per unit terlalu tinggi.

**Contoh hitung (angka ilustrasi, dihitung ulang):**

| Komponen | Rp |
|---|---|
| Saham (nilai wajar) | 620.000.000 |
| Obligasi (nilai wajar) | 380.000.000 |
| Kas | 15.000.000 |
| Bunga obligasi berjalan (piutang) | 8.000.000 |
| **Total aset** | **1.023.000.000** |
| Biaya pengelolaan MI terutang | 1.200.000 |
| Biaya kustodian terutang | 300.000 |
| Utang pembelian efek | 2.500.000 |
| **Total liabilitas** | **4.000.000** |
| **NAB** | **1.019.000.000** |
| Unit beredar | 800.000,0000 unit |
| **NAB per unit** | 1.019.000.000 / 800.000 = **Rp1.273,75** |

### Subscription: contoh alokasi unit
Investor membeli Rp10.000.000, perintah lengkap masuk sebelum 13.00 WIB, dana tiba di rekening reksa dana pada hari yang sama, NAB per unit akhir hari ditetapkan Rp1.273,75 (angka di atas).

| Langkah | Hitungan | Hasil |
|---|---|---|
| Tanpa biaya pembelian | 10.000.000 / 1.273,75 | 7.850,8341 unit (dibulatkan ke bawah 4 desimal); nilai unit = Rp9.999.999,93; sisa Rp0,07 |
| Dengan biaya pembelian 1% (ilustrasi, bukan kebijakan) yang dipotong dari dana | Biaya 100.000; dana bersih 9.900.000 / 1.273,75 | 7.772,3258 unit; sisa Rp0,01 |
| NAB per unit setelah transaksi | (1.019.000.000 + 9.999.999,93) / (800.000 + 7.850,8341) | tetap Rp1.273,75: subscription tidak mengubah NAB per unit |

**Kebijakan pembulatan unit** (ke bawah, ke terdekat, jumlah desimal) dan **penempatan sisa rupiah** adalah keputusan produk yang harus mengikuti prospektus dan spesifikasi kustodian atau S-INVEST. Teks aturan yang dibaca tidak menetapkan jumlah desimal; angka 4 desimal di contoh adalah asumsi.

### Redemption: contoh
Investor menjual 5.000 unit pada hari NAB per unit akhir hari Rp1.280,10: nilai kotor 5.000 x 1.280,10 = Rp6.400.500. Dengan biaya penjualan kembali 0,5% (ilustrasi): biaya Rp32.002,50, diterima Rp6.368.497,50. Bila rupiah harus bulat, tetapkan aturan pembulatan sejak desain.

### Cut-off dan penetapan harga
| Waktu perintah lengkap diterima MI | NAB yang dipakai | Sumber |
|---|---|---|
| Sampai 13.00 WIB | NAB akhir hari bursa yang sama | POJK 23/2016 (tidak diubah oleh 2/2020 dan 4/2023 yang dibaca) |
| Setelah 13.00 WIB | NAB akhir hari bursa berikutnya | idem |
| Hari non-bursa | Diperlakukan seperti setelah cut-off, jatuh ke hari bursa berikutnya (**inferensi, bukan teks**) | Praktik harus dicek ke prospektus |

"Perintah lengkap" berarti dokumen dan dana (untuk pembelian) sudah memenuhi syarat. **Apakah MI atau agen penjual boleh menetapkan cut-off lebih awal tidak diverifikasi**; banyak produk memuat jam sendiri di prospektus. Reksa dana yang unitnya diperdagangkan di bursa dapat berbeda ketentuan transaksi unitnya (pengecualian di teks).

### Siklus penyelesaian
| Tahap | Ketentuan yang dibaca | Catatan sistem |
|---|---|---|
| Dana pembelian | Dikreditkan ke rekening atas nama reksa dana di kustodian paling lambat akhir hari bursa perintah lengkap; sumber dana dari calon pemegang unit atau pihak tertentu dengan bukti hubungan | Virtual account dipakai lewat pembayaran elektronik: harus atas nama pemegang unit dan **zero balance di akhir hari bursa** dengan persetujuan OJK untuk rencana penggunaannya (POJK 4/2023) |
| Penerbitan unit | Kustodian menerbitkan unit setelah perintah lengkap dan dana diterima | Unit tidak boleh dialokasikan sebelum dana terkonfirmasi |
| Redemption | MI wajib membeli kembali; pembayaran paling lambat 7 hari bursa sejak perintah lengkap; kustodian memastikan dana masuk rekening atas nama pemegang unit | Rekening tujuan dapat berupa rekening bank, uang elektronik, IFUA, rekening dana nasabah perusahaan efek, rekening efek (serah aset), dan lainnya (POJK 4/2023) |
| Penolakan redemption | MI dapat menolak bila bursa tempat sebagian besar portofolio diperdagangkan ditutup, perdagangan sebagian besar efek dihentikan, atau keadaan darurat, dengan pemberitahuan ke OJK; selama itu penjualan unit baru dilarang | Sistem perlu status produk "redemption ditangguhkan" yang memblokir subscription |
| Serah aset (in kind) | Dimungkinkan dalam kondisi tertentu (mis. tekanan likuiditas, lembaga penilai harga tidak menerbitkan referensi) dengan persetujuan pemegang unit | Redemption tidak selalu berupa kas |
| Pengalihan (switching) | Hanya antar reksa dana yang dikelola MI yang sama, lewat redemption dan subscription bersamaan memakai NAB masing-masing; dana diterima paling lambat 4 hari bursa | Satu perintah, dua transaksi, dua NAB |
| Pelaporan NAB | Kustodian reksa dana terbuka menghitung NAB tiap hari bursa, menyampaikannya ke OJK paling lambat 10.00 WIB hari bursa berikutnya dan mengumumkannya di surat kabar harian nasional (POJK 47/2015, masih dirujuk POJK 33/2024) | Media pengumuman dapat berubah; cek |
| Sisi S-INVEST (KSEI) | Instruksi T+0 oleh agen penjual atau MI, MI menyetujui, kustodian konfirmasi, kirim alokasi unit dan saldo, dan lapor NAB T+1 | Penggunaan wajib untuk transaksi reksa dana (menurut halaman KSEI) |

### Biaya (konsep, besaran dilihat di prospektus)
| Beban | Contoh jenis menurut teks | Catatan |
|---|---|---|
| Pemegang unit | Biaya penjualan (subscription fee), biaya pembelian kembali (redemption fee), biaya pengalihan, biaya transfer dana, jika ada | Reksa dana pasar uang dilarang memungut biaya penjualan dan pembelian kembali |
| Reksa dana (mengurangi NAB harian) | Biaya pengelolaan MI, biaya kustodian, biaya transaksi efek, biaya pembaruan prospektus dan audit, biaya lain dalam kontrak | Dihitung per hari dan diakrual dalam NAB; tidak dibayar investor secara terpisah |
| MI | Biaya pembentukan, administrasi, pemasaran, pencetakan formulir, pembubaran, dan lain-lain | Tidak membebani NAB |
| Bagi hasil agen penjual | Komisi dari MI (menurut penjelasan teks termasuk dalam biaya pemasaran) | Tidak menambah biaya investor di luar yang diungkapkan |

Batas persentase biaya, bila ada, tidak diperiksa dan tidak ditulis di sini.

### Risiko (untuk perancang sistem, bukan nasihat investasi)
| Risiko | Sifat | Dampak ke sistem |
|---|---|---|
| Nilai unit turun | Pasar, suku bunga, kurs, wanprestasi penerbit (daftar dari penjelasan POJK 25/2020) | Tampilkan NAB historis dan tanggalnya; jangan menampilkan "hasil" tanpa periode |
| Likuiditas | Redemption bergantung likuiditas portofolio; reksa dana bisa menunda atau membayar dengan aset | Status tangguh dan notifikasi |
| Konsentrasi | Batas per penerbit dan per jenis aset | Kepatuhan oleh MI, bukan agen penjual |
| Kredit dan peringkat | Penurunan peringkat obligasi memicu relaksasi atau restrukturisasi menurut aturan | Data peringkat bagi pelaporan |
| Operasional | Salah NAB, salah alokasi, salah cut-off | Rekonsiliasi dan koreksi berjejak |
| Hukum dan pajak | Aturan berubah | Verifikasi sebelum dipakai |

### Implikasi perancangan sistem
| Area | Rekomendasi (rekomendasi, bukan aturan) |
|---|---|
| Alokasi unit dan pembulatan | Simpan unit sebagai desimal tetap (bukan float) dengan presisi sesuai kustodian; tulis kebijakan pembulatan dan sisa rupiah; uji batas (dana kecil, NAB kecil) |
| Waktu NAB | Modelkan `tanggal transaksi`, `tanggal NAB`, dan `tanggal alokasi` terpisah; NAB sebagai data berversi dengan status (prakiraan, final, koreksi); alokasi diproses setelah NAB final, bukan saat pesan |
| Cut-off | Simpan zona waktu WIB, kalender hari bursa, dan jam cut-off per produk (dari prospektus); aturan yang sama dipakai UI dan backend |
| Idempotensi dan konkurensi | Perintah transaksi idempoten, satu pembayaran = satu alokasi; hindari double alokasi saat retry ([[Backend - konkurensi resiliensi dan transaksi]]) |
| Rekonsiliasi | Harian: unit per investor dan per produk terhadap kustodian, dana terhadap rekening reksa dana dan virtual account zero balance ([[Pasar modal - kustodi pencatatan kepemilikan dan rekonsiliasi]]) |
| Distribusi digital | Ikuti pola SID, IFUA, dan S-INVEST bila menjual sebagai agen penjual; virtual account atas nama investor |
| Pelaporan dan konfirmasi | Konfirmasi kepemilikan dan laporan berkala bisa direproduksi dari log transaksi dan NAB yang dipakai |
| Data dan akses | Data investor adalah data pribadi; pisahkan akses, log akses ([[Tata kelola data berbasis DAMA-DMBOK]], [[Sistem analis - desain database efisien]], [[Sistem analis - kontrak API contract-first]], [[SRE dan observabilitas (SLI SLO alert postmortem)]]) |
| Uji | Skenario normal, negatif, abnormal: cut-off tepat 13.00, NAB telat, redemption ditangguhkan, pembayaran ganda ([[Skenario uji - normal anomaly dan abnormal flow]]) |

### Hubungan dengan gadai saham
Produk yang dituju pemilik adalah pinjaman tunai berjaminan saham ([[Gadai saham (kerangka)]]); **reksa dana bukan jaminan yang dirancang di sana** dan kelayakannya sebagai jaminan tidak diteliti. Bila kelak dipertimbangkan, perhatikan: NAB baru diketahui sesudah penutupan dan dilaporkan hari bursa berikutnya, sehingga valuasi jaminan reksa dana terlambat satu hari dibanding saham, dan redemption bisa ditangguhkan. Metode valuasi umum: [[Pasar modal - Valuasi efek haircut dan LTV untuk produk jaminan]].

### Anti-pattern
- Menghitung alokasi unit dengan harga saat order (bukan NAB akhir hari yang berlaku).
- Memakai float untuk unit atau NAB.
- Menganggap "NAB hari ini" sudah final saat pesan; koreksi NAB tidak punya jalur.
- Satu nomor rekening virtual dipakai bersama banyak investor, atau saldo VA dibiarkan menginap.
- Menyalin angka biaya, cut-off, atau minimum dari satu produk ke produk lain.
- Menampilkan hasil historis seolah janji hasil.
- Menyamakan reksa dana dengan efek di dalamnya (investor tidak memiliki saham langsung).

### Kapan jangan memakai catatan ini
- Untuk menyimpulkan kewajiban hukum tertentu: baca teks resmi dan konfirmasi ke OJK atau legal.
- Untuk menyimpulkan aturan produk tertentu: baca prospektus produk itu.
- Untuk ETF, reksa dana syariah, penyertaan terbatas, atau target waktu: cakupan tidak dibaca di catatan ini.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| Definisi reksa dana, KIK, unit penyertaan, MI, bank kustodian | cocok (POJK 23/2016, ditetapkan 13 Juni 2016, diundangkan 19 Juni 2016, salinan resmi dibaca) | https://www.ojk.go.id/id/kanal/syariah/regulasi/peraturan-ojk-terkait-syariah/Documents/Pages/POJK-tentang-Reksa-Dana-Berbentuk-Kontrak-Investasi-Kolektif/POJK%20RDKIK.pdf |
| Definisi reksa dana dan KIK terkini | cocok (POJK 33/2024, ditetapkan 19 Desember 2024, diundangkan 23 Desember 2024, berlaku sejak diundangkan; hanya mencabut pasal tertentu POJK 23/2016, bukan seluruhnya) | https://ojk.go.id/id/regulasi/Documents/Pages/POJK-33-2024-Pengembangan-dan-Penguatan-Pengelolaan-Investasi-di-Pasar-Modal/POJK%2033%20Tahun%202024%20Pengembangan%20dan%20Penguatan%20Pengelolaan%20Investasi%20di%20Pasar%20Modal.pdf |
| Jenis pasar uang, pendapatan tetap, saham, campuran (batas 80% dan 79%) dan larangan biaya penjualan pada pasar uang | cocok untuk teks POJK 47/2015 (salinan di peraturan.bpk.go.id, bukan ojk.go.id); keberlakuan terkini hanya ditunjang rujukan di POJK 4/2023 dan POJK 33/2024 | https://peraturan.bpk.go.id/Download/119706/SALINAN%20-%20POJK%20%2047.%20Pedoman%20Pengumuman%20Harian%20NAB%20Reksa%20Dana%20Terbuka.pdf |
| Terproteksi, dengan penjaminan, dan indeks diatur terpisah; indeks paling sedikit 80% NAB pada efek indeks acuan | cocok (teks POJK 48/2015) | https://peraturan.bpk.go.id/Download/119705/SALINAN%20RF%20-POJK%20%2048.%20Pedoman%20%20Reksa%20Dana%20Terproteksi,%20%20Penjaminan,%20dan%20%20Indeks.pdf |
| ETF diatur POJK 49/2015 | cocok hanya untuk judul dan tanggal di halaman OJK; isi tidak dibaca. POJK 2/2026 (ETF emas) hanya dari hasil pencarian | https://ojk.go.id/id/regulasi/Pages/POJK-tentang-Reksa-Dana-Berbentuk-Kontrak-Investasi-Kolektif-yang-Unit-Penyertaannya-Diperdagangkan-di-Bursa-Efek.aspx |
| Bank kustodian menghitung NAB per unit tiap hari bursa; MI menyampaikan nilai pasar wajar efek; NAB awal Rp1.000 | cocok (teks POJK 23/2016) | idem baris pertama |
| Cut-off 13.00 WIB dan NAB hari yang sama atau berikutnya | cocok (teks POJK 23/2016; perubahan 2/2020 hanya menyentuh dua ketentuan investasi, perubahan 4/2023 tidak menyentuhnya menurut daftar perubahannya); keberlakuan sesudah POJK 33/2024 tak diperiksa di JDIH | https://www.ojk.go.id/id/regulasi/Documents/Pages/Reksa-Dana-Berbentuk-Kontrak-Investasi-Kolektif/POJK%20Nomor%204%20Tahun%202023.pdf ; https://ojk.go.id/id/regulasi/Documents/Pages/Perubahan-Atas-Peraturan-Otoritas-Jasa-Keuangan-Nomor-23-tentang-Reksa-Dana-Berbentuk-Kontrak-Investasi-/pojk%202-2020.pdf |
| Dana pembelian ke rekening reksa dana paling lambat akhir hari bursa; pembayaran redemption paling lambat 7 hari bursa; pengalihan hanya antar reksa dana MI yang sama, dana masuk 4 hari bursa | cocok (teks POJK 23/2016) | idem baris pertama |
| Rekening tujuan redemption (IFUA, uang elektronik, dll), serah aset, virtual account atas nama pemegang unit dan zero balance, isi konfirmasi, laporan paling lambat hari ke-12 | cocok (teks POJK 4/2023, ditetapkan 30 Maret 2023, diundangkan 31 Maret 2023, berlaku sejak diundangkan). Ketentuan IFUA berlaku setelah KSEI menyediakan infrastrukturnya | https://www.ojk.go.id/id/regulasi/Documents/Pages/Reksa-Dana-Berbentuk-Kontrak-Investasi-Kolektif/POJK%20Nomor%204%20Tahun%202023.pdf |
| Pelaporan NAB ke OJK paling lambat 10.00 WIB hari bursa berikutnya dan pengumuman di surat kabar | cocok (POJK 47/2015, juga dirujuk POJK 4/2023 dan POJK 33/2024). Apakah media pengumuman sudah berubah tak diperiksa | idem baris POJK 47/2015 |
| Nilai pasar wajar: harga perdagangan terakhir untuk efek aktif, harga lembaga penilaian harga efek untuk efek tertentu, batas 17.00 WIB | cocok (Keputusan Ketua Bapepam-LK KEP-367/BL/2012, Peraturan IV.C.2, salinan di ojk.go.id; masih dirujuk POJK 4/2023; status terkini tak dicek) | https://ojk.go.id:443/Files/regulasi/pasar-modal/bapepam-pm/reksadana/pengelolaan-rd/IV.C.2.pdf |
| Isi wajib prospektus, risiko utama, hak pemodal, format ikhtisar keuangan singkat | cocok (POJK 25/2020, ditetapkan 22 April 2020) | https://www.ojk.go.id/id/regulasi/Documents/Pages/Pedoman-Bentuk-dan-Isi-Prospektus-dalam-Rangka-Penawaran-Umum-Reksa-Dana-/POJK%2025-2020.pdf |
| Biaya: jenis beban MI, reksa dana, pemegang unit | cocok (teks POJK 23/2016); besaran biaya tak diperiksa | idem baris pertama |
| Pinjaman reksa dana (menerima dan memberi) | di luar cakupan catatan; hanya diketahui ada di POJK 33/2024 | idem POJK 33/2024 |
| S-INVEST wajib untuk transaksi reksa dana; instruksi T+0, konfirmasi dan alokasi T+1; SID dan IFUA dibuat otomatis | cocok sebagai isi halaman KSEI; teks peraturan KSEI dan POJK 28/2016 tidak dibaca | https://web.ksei.co.id/services/types/investment-infrastructure-provider-service?setLocale=id-ID |
| APERD: PPE khusus, gerai penjualan, fintech dapat menjadi APERD | cocok sebagai isi halaman OJK (2019); teks POJK 39/2014 tidak dibaca; keberlakuan terkini tak dicek | https://ojk.go.id/id/berita-dan-kegiatan/publikasi/Pages/Informasi-Perizinan-Pemasaran-Reksa-Dana-oleh-Perusahaan-Fintech-Selaku-Gerai-Penjualan-dan-APERD.aspx |
| Rumus NAB per unit, contoh hitung, pembulatan unit 4 desimal, praktik biaya | konsep umum dan hitungan sendiri; 4 desimal dan besaran biaya adalah asumsi ilustrasi, tak terverifikasi | - |
| Fund fact sheet sebagai kewajiban terpisah dan cut-off lebih awal oleh MI atau agen penjual | tak terverifikasi | - |
| Keberlakuan konsolidasi terkini (JDIH), POJK 15/2025 (penilaian reksa dana dan MI) dan POJK 6/2025 (laporan APERD) | tak terverifikasi; hanya terlihat di hasil pencarian, tidak dibaca | - |

Akses: semua sumber ojk.go.id, peraturan.bpk.go.id, dan ksei.co.id diakses 2026-11-03 lewat WebFetch. Untuk PDF, alat itu menyimpan berkas biner otomatis di folder hasil alat dan teksnya diekstrak lokal; itu terjadi sebelum ada larangan unduhan dari koordinator, jadi baris yang bersumber PDF perlu dinilai ulang pemilik (lihat laporan).

Catatan ini rujukan bagi perancang sistem dan analis, bukan nasihat keuangan, investasi, atau hukum.

## Verifikasi (2026-11-05): belum
POJK 2/2026 dan POJK 33/2024 sudah ada dan sesuai topiknya. POJK 15/2025, POJK 23/2016, POJK 25/2020, POJK 39/2014, dan POJK 28/2016 belum dicek satu per satu.
Status `verified` tetap belum sampai alasan ini tertutup.

## Verifikasi (2026-11-06): belum
POJK 15/2025 (penilaian reksa dana, berlaku 1 Juli 2025), POJK 2/2026 (ETF emas), dan POJK 33/2024 sudah ada dan sesuai topiknya. POJK 23/2016, POJK 25/2020, POJK 39/2014, dan POJK 28/2016 belum dicek satu per satu.
Status `verified` tetap belum sampai alasan ini tertutup.

## Verifikasi (2026-11-06)
Kriteria: setiap peraturan yang dikutip dicek keberadaan dan status berlakunya ke sumber OJK atau catatan kit yang sudah terverifikasi. Isi praktik umum dalam catatan ditulis dari praktik umum.
- POJK 23/POJK.04/2016 (reksa dana, berlaku, sudah diubah POJK 4/2023 menurut sumber sekunder): https://ojk.go.id/id/regulasi/Pages/POJK-tentang-Reksa-Dana-Berbentuk-Kontrak-Investasi-Kolektif.aspx
- POJK 25/POJK.04/2020 (prospektus reksa dana, berlaku 23 April 2020): https://ojk.go.id/id/regulasi/Pages/Pedoman-Bentuk-dan-Isi-Prospektus-dalam-Rangka-Penawaran-Umum-Reksa-Dana-.aspx
- POJK 39/POJK.04/2014 (agen penjual efek reksa dana, berlaku 30 Desember 2014): https://ojk.go.id/id/kanal/pasar-modal/regulasi/peraturan-ojk/Pages/pojk-agen-penjual-efek-reksadana.aspx
- POJK 28/POJK.04/2016 (sistem pengelolaan investasi terpadu, berlaku 29 Juli 2016): https://ojk.go.id/id/regulasi/Pages/POJK-tentang-Sistem-Pengelolaan-Investasi-Terpadu.aspx
- POJK 2/2026 dan POJK 15/2025 (catatan kit, sudah dicek)

## Verifikasi (2026-11-06): pembaruan lanjutan
Pembaruan (2026-11-06): POJK 28/POJK.04/2016 (S-INVEST) ditetapkan dan diundangkan 29 Juli 2016 (LN 2016 No. 149), berlaku sejak diundangkan; kewajiban penuh reksa dana 31 Agustus 2016 dan transaksi aset dasar 31 Agustus 2017. Teks tidak memuat pencabutan; status terkini di JDIH OJK belum dicek.
