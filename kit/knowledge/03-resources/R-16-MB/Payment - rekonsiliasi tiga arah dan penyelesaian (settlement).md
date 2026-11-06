---
node_id: met-pay-rekonsiliasi-settlement
node_para: resource
title: Payment - rekonsiliasi tiga arah dan penyelesaian (settlement)
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-06
summary: Metode rekonsiliasi pembayaran: tiga arah (ledger, laporan mitra, mutasi bank), file settlement idempoten, aturan match, klasifikasi dan umur break, jurnal koreksi, cut-off, dana in-transit, kontrol, metrik.
part_of: [Payment dan ledger engineering]
relates: [Payment - peta alur pembayaran pelaku mesin status dan alur dana, Payment - desain ledger double-entry append-only, Payment - idempotensi dan konsistensi untuk uang, Payment - sengketa refund reversal dan chargeback, Payment - integrasi dengan infrastruktur dan standar pembayaran Indonesia, Payment - operasi pemantauan insiden uang DR dan pengujian, Pasar modal - kliring dan penyelesaian transaksi, Pasar modal - kustodi pencatatan kepemilikan dan rekonsiliasi, Backend - kapan sinkron kapan asinkron kapan masuk antrean, Backend - konkurensi resiliensi dan transaksi, Sistem analis - desain database efisien, SRE dan observabilitas (SLI SLO alert postmortem), Skenario uji - normal anomaly dan abnormal flow, Standar teknis dan keamanan SNAP versi 1.0.2, Regulasi Bank Indonesia untuk PJP, IT audit]
---
#rekonsiliasi #ledger #idempotensi
## Inti
- **Ledger yang "seimbang" belum berarti benar.** Ledger hanya konsisten dengan dirinya; rekonsiliasi membuktikan ledger **sama dengan dunia luar**.
- **Tiga arah, bukan dua**: ledger, laporan mitra atau switching, dan mutasi bank. Hanya bank yang membuktikan uang benar-benar bergerak.
- **File settlement idempoten**: simpan berkas mentah tak diubah, beri identitas dan hash; file sama dua kali tidak menggandakan jurnal.
- **Pencocokan berjenjang**: kunci eksak, lalu toleransi eksplisit (bernilai, beralasan, berpemilik, tercatat), lalu satu-lawan-banyak.
- **Break adalah kejadian normal**; yang berbahaya adalah break tanpa pemilik, umur, dan tenggat.
- **Koreksi lewat jurnal baru**, bukan mengubah jurnal lama; selisih sementara di akun antara (suspense).
- **Cut-off dan kalender adalah data berversi**; banyak break palsu berasal dari zona waktu dan hari libur.

## Detail
### Tiga arah, bukan dua
```
 Ledger internal  <-- (A) -->  Laporan mitra / switching
        |                              |
       (C)                            (B)
        |                              |
        +------> Mutasi rekening bank <+
```
| Arah | Dibandingkan | Yang dibuktikan | Yang tidak bisa dibuktikan sendirian |
|---|---|---|---|
| A: ledger vs laporan mitra | Transaksi dan statusnya di buku sendiri vs di sisi mitra | Kedua pihak sepakat transaksi apa yang terjadi, jumlah, status, dan biaya | Bahwa uangnya sudah bergerak di bank |
| B: laporan mitra vs mutasi bank | Total settlement yang diumumkan mitra vs kredit atau debit di rekening bank | Mitra membayar sebesar yang dilaporkan, dan biaya yang dipotong sesuai | Bahwa tiap transaksi di buku sendiri benar |
| C: ledger vs mutasi bank | Posisi akun bank di ledger vs saldo dan mutasi bank | Akun kas di ledger sama dengan saldo bank sesudah item in-transit dijelaskan | Penyebab selisih per transaksi |

Contoh fiktif kenapa tiga arah: mitra melaporkan 1.000 transaksi bernilai 50.000.000 (jumlah ilustrasi), ledger mencatat 1.000 transaksi yang sama (A cocok), tetapi mutasi bank hanya menunjukkan kredit 49.800.000. Tanpa arah B dan C, selisih 200.000 tidak terlihat. Dengan tiga arah, ketahuan bahwa mitra memotong biaya yang tidak ada di tarif atau ada transaksi yang tidak dibayar.

Pelaksanaan praktis: A dikerjakan per transaksi (hasil: matched, break), B dikerjakan per batch settlement (satu angka neto lawan satu kredit bank), C dikerjakan per rekening dan per tanggal (saldo awal + mutasi = saldo akhir). Hasil A menjelaskan komposisi angka yang dibandingkan di B.

### File settlement: jenis dan isi
Nama dan format persis berbeda per mitra; ambil dari panduan integrasi masing-masing ([[Payment - integrasi dengan infrastruktur dan standar pembayaran Indonesia]]). Pola umumnya:

| Jenis file | Isi umum | Dipakai untuk |
|---|---|---|
| Rincian transaksi (transaction detail) | Satu baris per transaksi: referensi, waktu, jumlah, status, biaya | Arah A |
| Ringkasan settlement | Total bruto, biaya, pajak, neto per periode atau batch, rekening tujuan | Arah B |
| Laporan biaya dan komisi | Rincian MDR atau biaya per jenis transaksi | Validasi tarif |
| Laporan refund, reversal, sengketa | Pengembalian dan sengketa yang diproses mitra | Menyambung ke [[Payment - sengketa refund reversal dan chargeback]] |
| Mutasi atau statement bank | Entri yang sudah dibukukan, saldo awal dan akhir | Arah B dan C |
| Laporan pengecualian | Item yang ditolak atau tidak bisa disettle oleh mitra | Memberi tahu break dari sisi mitra |

Format yang lazim ditemui: CSV atau teks lebar tetap lewat SFTP, JSON lewat API, XML untuk statement bank (sebagian bank memakai standar ISO 20022 seperti camt.053, lihat Jejak verifikasi). Selalu minta spesifikasi tertulis: pemisah, pengkodean karakter, format tanggal dan zona waktu, desimal, tanda jumlah negatif, ada tidaknya header dan trailer.

### Pemrosesan file yang idempoten
| Tahap | Aturan | Alasan |
|---|---|---|
| 1. Terima | Ambil file (jadwal atau pemicu), simpan **salinan mentah immutable** dengan hash dan metadata (mitra, jenis, nama, ukuran, waktu terima) | Bukti audit dan bisa diproses ulang |
| 2. Identitas | Kunci file = mitra + jenis + tanggal settlement + nomor batch atau urutan + hash isi | Hash sama berarti file sama |
| 3. Dedup | Kunci sama dan hash sama: abaikan dan catat "duplikat file". Kunci sama tetapi hash beda: **file koreksi**, tandai versi lama digantikan, proses dengan jalur khusus | Mencegah jurnal ganda dan menangkap mitra yang mengirim ulang versi perbaikan |
| 4. Validasi | Cek header, trailer (jumlah baris, total kontrol), format, urutan, kelengkapan (tidak terpotong) | File parsial adalah sumber break palsu terbesar |
| 5. Staging | Parse ke tabel staging dengan nomor baris asal dan referensi file | Telusur dari break ke baris file |
| 6. Match | Jalankan aturan pencocokan (bagian berikut) | |
| 7. Posting | Jurnal hanya dibuat dari hasil rekonsiliasi yang diputuskan, dengan **kunci idempoten** turunan (file, baris, jenis jurnal) | Proses ulang tidak menggandakan ([[Payment - idempotensi dan konsistensi untuk uang]]) |
| 8. Selesai | Tandai file diproses, catat metrik, kirim ringkasan | |

- File **tidak datang** adalah kondisi yang harus punya alarm sendiri (jam harapan terlewat), bukan sekadar "job tidak berjalan".
- File datang **lebih awal dari batas hari** (belum final) atau bertumpuk antar hari perlu aturan: hanya proses file berstatus final, atau tandai sementara.
- Pemrosesan lewat antrean dengan status per tahap ([[Backend - kapan sinkron kapan asinkron kapan masuk antrean]]): satu file diproses tepat sekali secara efektif, gagal di tengah dapat dilanjut.
- Jangan pernah menimpa atau mengedit file mentah untuk "memperbaiki" baris rusak. Perbaikan dicatat sebagai pengecualian terpisah dengan persetujuan.

### Aturan pencocokan
| Aspek | Aturan | Catatan |
|---|---|---|
| **Kunci** | Pilih kunci paling kuat yang dimiliki kedua sisi: referensi unik dari mitra atau switching, referensi pihak sendiri, nomor referensi pengambilan (RRN) atau padanannya | Kunci tunggal jarang cukup; siapkan kunci cadangan |
| Kunci komposit | Tanggal bisnis + jumlah + id terminal atau merchant + kode otorisasi, dipakai bila referensi tidak ada atau tak andal | Rawan salah cocok pada jumlah sering sama; beri skor, bukan cocok pasti |
| Normalisasi | Hilangkan spasi, nol di depan, huruf besar-kecil, pembulatan desimal; samakan zona waktu dan tanggal | Simpan nilai asli dan nilai ternormalisasi |
| **Jumlah** | Cocok eksak sebagai default | Toleransi hanya untuk kasus eksplisit (pembulatan sen, biaya bank), dengan batas nilai, alasan, dan pemilik; toleransi diaudit |
| **Waktu** | Selisih waktu dibolehkan dalam jendela (mis. ke tanggal bisnis berikut), bukan kecocokan detik | Jendela mengikuti cut-off mitra |
| **Status** | Pasangan status yang dianggap sama dipetakan eksplisit (mis. sukses di sini = sukses di sana) | Pasangan lain adalah break status |
| Tahapan | Tahap 1 kunci kuat + jumlah eksak; tahap 2 kunci cadangan + toleransi; tahap 3 agregat; sisanya break | Urutan dari paling pasti ke paling longgar; pasangan hasil tahap longgar diberi label dan bisa ditinjau |

**Satu lawan banyak** (dan sebaliknya) adalah normal dalam pembayaran:
| Pola | Contoh fiktif | Cara menangani |
|---|---|---|
| 1 kredit bank : N transaksi | Satu kredit neto harian dari mitra mewakili 1.000 transaksi | Cocokkan total batch (arah B), rincian ke transaksi (arah A); simpan relasi batch ke transaksi |
| 1 transaksi : N entri bank | Satu transaksi dibayar dua kali bagian | Pasangkan dengan kelompok; selisih sisa jadi break |
| Refund parsial | Satu pembelian 100.000, tiga refund (20.000, 30.000, 10.000) | Pasangan satu ke banyak dengan batas total tidak melebihi asal |
| Netting | Neto penjualan, refund, dan biaya dalam satu pembayaran | Rekonstruksi komponen neto dari laporan mitra sebelum membanding |
| Tidak ada kunci umum | Hanya ada tanggal dan jumlah | Cocok kombinasi dengan skor; jangan cocokkan otomatis bila ambigu |

Aturan keselamatan: **satu baris hanya boleh dipasangkan sekali** kecuali pola satu-lawan-banyak yang sengaja; pasangan ambigu masuk antrean tinjauan manual, bukan dipaksa.

### Klasifikasi break
| Jenis break | Contoh | Penyebab umum | Tindakan awal |
|---|---|---|---|
| **Selisih jumlah** | Ledger 100.000, mitra 99.500 | Biaya dipotong di sumber, pembulatan, refund parsial, salah mapping mata uang | Cek aturan biaya dan toleransi; bila bukan biaya, ajukan ke mitra |
| **Hilang di ledger (ada di mitra saja)** | Mitra mencatat transaksi yang tidak ada di buku | Callback atau notifikasi hilang, timeout dianggap gagal padahal sukses | Query status ke mitra, buat jurnal sesuai hasil; jadikan masukan perbaikan alur |
| **Hilang di mitra (ada di ledger saja)** | Ledger sukses tetapi mitra tidak punya | Timeout, status dibukukan terlalu cepat, transaksi tidak pernah diteruskan | Cek status, bila memang tidak ada, jurnal pembalik |
| **Duplikat** | Dua baris sama di salah satu sisi | Retry tanpa idempotensi, file ganda, kirim ulang mitra | Telusuri kunci idempotensi; satu dipertahankan, lainnya dibalik |
| **Status berbeda** | Ledger pending, mitra sukses | Status lambat sinkron, callback gagal, mitra berbeda definisi | Query status; sinkronkan dan perbaiki sumber latensi |
| **Waktu / cut-off** | Transaksi 23:58 di sini masuk batch besok di mitra | Zona waktu, tanggal bisnis, batch tutup | Pindahkan ke periode benar (tidak dihitung break sungguhan bila sesuai aturan cut-off) |
| Selisih biaya | Biaya yang dipotong tak sesuai tarif | Tarif berubah, kesalahan mitra | Bandingkan dengan perjanjian dan tarif berversi; klaim ke mitra |
| Selisih mata uang atau kurs | Nilai konversi beda | Kurs harian berbeda | Simpan kurs dan sumbernya per transaksi |
| Rekening salah | Kredit bank masuk ke rekening bukan yang diharapkan | Konfigurasi rekening mitra | Eskalasi cepat ke bank dan mitra |

Setiap break menyimpan: id, jenis, sisi yang bermasalah, jumlah, mata uang, referensi di tiap sisi, tanggal terbentuk (dan tanggal bisnis), pemilik, status, riwayat tindakan, dan alasan penutupan.

### Umur break dan eskalasi
Contoh parameter (fiktif, atur sesuai risiko dan perjanjian dengan mitra; bukan angka standar):
| Umur | Status | Pemilik | Tindakan |
|---|---|---|---|
| 0 sampai 1 hari bisnis | Baru | Analis rekonsiliasi | Klasifikasi dan cek status; banyak break sembuh sendiri karena cut-off |
| 2 sampai 5 hari | Perlu perhatian | Analis plus operasi pembayaran | Hubungi mitra atau bank; catat tiket |
| 6 sampai 15 hari | Tertunda | Supervisor | Eskalasi formal ke mitra; hitung eksposur |
| Lebih dari 15 hari | Kritis | Manajer operasi dan keuangan | Rencanakan penyesuaian atau penghapusan sesuai kebijakan; laporan ke manajemen |

- Eskalasi mempertimbangkan **jumlah** dan **jenis**, bukan umur saja: break di rekening dana nasabah naik lebih cepat daripada break biaya kecil.
- Tampilkan **eksposur** (jumlah break menurut umur) di dasbor harian dan tinjauan mingguan.
- Break yang melewati ambang butuh persetujuan khusus untuk ditutup, dengan analisis penyebab dan tindakan pencegahan.
- Break yang berulang dengan pola sama dibuka sebagai masalah perbaikan (bug, perjanjian), bukan ditutup terus-menerus.

### Penyesuaian dan jurnal koreksi
Prinsip: **ledger bersifat tambah-saja (append-only)**; jurnal salah tidak dihapus atau diedit. Mekanismenya di [[Payment - desain ledger double-entry append-only]].

1. Selisih belum diketahui sebabnya: pindahkan ke **akun antara rekonsiliasi (suspense)** dengan jurnal yang menjelaskan.
2. Saat sebab diketahui: jurnal pembalik atas jurnal suspense, lalu jurnal ke akun yang benar (pendapatan, biaya, piutang mitra, utang ke nasabah, dan seterusnya).
3. Jurnal koreksi menunjuk jurnal asal, menyimpan alasan, referensi break, pembuat, dan penyetuju.
4. Tanggal efektif koreksi mengikuti kebijakan akuntansi (tanggal koreksi atau tanggal asal dengan label) dan diputuskan fungsi keuangan, bukan oleh pembuat jurnal sendiri.

Contoh fiktif (angka ilustrasi):
| Langkah | Debit | Kredit | Jumlah | Keterangan |
|---|---|---|---|---|
| Break: bank menerima kurang dari ledger | Akun antara rekonsiliasi | Piutang settlement mitra | 200.000 | Selisih belum dijelaskan |
| Sebab ketemu: biaya mitra | Beban biaya mitra | Akun antara rekonsiliasi | 200.000 | Pindah dari suspense ke beban |
| Atau sebab: mitra salah potong | Piutang klaim ke mitra | Akun antara rekonsiliasi | 200.000 | Jadi piutang sampai mitra menyetor |

Penyesuaian yang mengubah dana nasabah atau saldo nasabah (mis. kredit ulang saldo) memakai jalur yang lebih ketat daripada penyesuaian biaya: persetujuan berlapis, notifikasi, dan bukti.

### Siklus settlement dan cut-off
| Konsep | Arti | Catatan desain |
|---|---|---|
| Tanggal transaksi | Saat nasabah memulai atau otorisasi | Dasar untuk pengalaman nasabah |
| Tanggal bisnis | Tanggal menurut batas hari sistem atau mitra | Bisa beda dengan tanggal kalender (cut-off sebelum tengah malam) |
| Tanggal posting | Saat jurnal dibukukan di ledger | Dasar laporan keuangan |
| Tanggal value / settlement | Saat dana efektif berpindah antar pihak | Dasar rekonsiliasi bank |
| T+n | Settlement n hari bisnis sesudah transaksi, berbeda per mitra, produk, dan jalur | Parameter per kontrak, bukan konstanta; kalender hari bisnis terpusat |

- **Cut-off** adalah jam batas per mitra atau per jalur; transaksi sesudahnya masuk batch berikut. Simpan cut-off sebagai data berversi, dengan zona waktu dan tanggal berlaku, dari kontrak atau spesifikasi mitra.
- Hari libur (nasional, bank, mitra) menggeser settlement; sistem butuh kalender yang sama dengan yang dipakai mitra. Libur mendadak harus bisa dimasukkan tanpa deploy.
- **Pola serupa di pasar modal**: kliring dan penyelesaian berbasis T+n, batas jam harian, netting, dan status gagal ada di [[Pasar modal - kliring dan penyelesaian transaksi]]; rekonsiliasi berlapis ke lembaga penyimpanan ada di [[Pasar modal - kustodi pencatatan kepemilikan dan rekonsiliasi]]. Catatan itu untuk pasar modal dan tidak berlaku otomatis untuk pembayaran, hanya pola pikirnya yang mirip.
- Aturan Bank Indonesia soal waktu penyelesaian dan standar API (misalnya status refunded atau canceled pada kode status transaksi) tidak diulang di sini; baca [[Standar teknis dan keamanan SNAP versi 1.0.2]] dan [[Regulasi Bank Indonesia untuk PJP]] lalu cocokkan dengan jalur yang dipakai.

### Dana dalam perjalanan (in-transit)
Dana yang sudah keluar dari satu sisi tetapi belum tercatat di sisi lain.
| Kasus | Pencatatan | Penyelesaian |
|---|---|---|
| Pembayaran sudah sukses di mitra, dana belum masuk bank (menunggu T+n) | Piutang settlement mitra (aset) | Hapus saat kredit bank cocok |
| Payout dikirim ke bank, belum muncul di mutasi | Akun in-transit keluar | Hapus saat mutasi debit cocok |
| Setoran dikirim nasabah, belum dikonfirmasi | Akun penampung | Pindah saat konfirmasi |
| Transfer tertahan (hold) | Saldo ditahan dan bukan hilang | Lepas atau kembalikan sesuai keputusan |

- Saldo bank di ledger = saldo bank dari statement + in-transit yang terjelaskan. In-transit yang melebihi umur normal berubah menjadi break.
- **Jangan menaruh in-transit di akun suspense yang tidak bernama.** Akun in-transit per mitra dan per jenis memudahkan penelusuran dan audit.
- Uji skenario in-transit lewat hari libur dan akhir bulan; di sanalah angka paling sering meleset.

### Kontrol operasional
| Kontrol | Isi |
|---|---|
| Pemisahan tugas | Yang mencocokkan atau membuat penyesuaian bukan yang menyetujuinya; yang mengelola rekening bank bukan yang membukukan ledger |
| Persetujuan penyesuaian | Berjenjang menurut jumlah dan jenis; penyesuaian ke saldo nasabah dan penghapusan butuh level lebih tinggi |
| Hak akses | Hanya baca untuk kebanyakan pihak; menulis jurnal koreksi lewat peran terbatas; akses ke file mentah dibatasi |
| Jejak audit | Siapa mengubah status break, kapan, mengapa; jurnal koreksi menautkan break dan file |
| Peninjauan periodik | Tinjau suspense dan in-transit mingguan; sampling penyesuaian untuk uji independen oleh pihak lain |
| Dana nasabah | Rekonsiliasi rekening dana nasabah dilaporkan terpisah dan dengan tenggat paling ketat; kewajiban pemisahan dan penatausahaan dana dibaca dari [[Regulasi Bank Indonesia untuk PJP]], bukan diulang di sini |
| Bukti | Lampiran: file mentah, korespondensi mitra, persetujuan; disimpan sesuai kebijakan retensi |
| Audit | Kontrol ini diuji dalam audit TI dan keuangan ([[IT audit]]) |

### Otomasi
- **Mesin aturan** yang dapat dikonfigurasi per mitra: kunci, toleransi, pemetaan status, jendela waktu. Perubahan aturan berversi dan melalui persetujuan.
- **Penjadwal berbasis batas**: hitung mundur dari tenggat penyelesaian (file harus tiba jam X, rekonsiliasi selesai jam Y); alarm bila terlewat, bukan hanya saat job gagal.
- **Penyelesaian otomatis terbatas**: item cocok eksak ditutup otomatis; item ber-toleransi, ambigu, atau bernilai besar masuk tinjauan. Mulai konservatif dan longgarkan berdasarkan data.
- **Saran pencocokan** (skor atau model ringan) boleh dipakai untuk mempercepat tinjauan manual, tetapi keputusan jurnal tetap lewat aturan dan persetujuan.
- **Tindak lanjut otomatis**: kirim kueri status ke mitra untuk break status; buat tiket dengan konteks lengkap; kirim pengingat sesuai umur.
- **Replay**: rekonsiliasi dapat dijalankan ulang untuk tanggal tertentu tanpa efek samping (hasil lama dibandingkan, bukan ditimpa).

### Metrik
| Metrik | Arti | Arah sehat |
|---|---|---|
| Match rate otomatis | Persentase item cocok tanpa campur tangan | Naik, tetapi jangan dikejar dengan toleransi longgar |
| Break baru per hari dan per mitra | Beban kerja dan kualitas mitra | Stabil atau turun |
| Umur break (median dan P90) | Kecepatan penyelesaian | Turun |
| Eksposur break (jumlah rupiah menurut umur) | Risiko finansial | Turun, tanpa lonjakan di umur tua |
| Saldo suspense dan in-transit | Kesehatan akun antara | Mendekati nol atau sesuai pola normal |
| Keterlambatan file | Jarak dari jam harapan | Nol |
| Keterlambatan penyelesaian rekonsiliasi | Selesai setelah tenggat internal | Nol |
| Rasio penyesuaian manual | Ketergantungan manual | Turun |
| Jumlah penghapusan (write-off) | Kerugian akhir | Dipantau, bukan dijadikan jalan keluar |

Integrasikan dengan pemantauan umum ([[SRE dan observabilitas (SLI SLO alert postmortem)]]): alarm untuk file tak datang, lonjakan break, dan suspense yang membesar.

### Kegagalan umum
| Kegagalan | Gejala | Pencegahan |
|---|---|---|
| File parsial diproses | Banyak "hilang di mitra" palsu | Validasi trailer dan total kontrol sebelum match |
| File diproses dua kali | Jurnal ganda | Hash dan kunci file, kunci idempoten jurnal |
| Hanya dua arah | Selisih bank tak terlihat | Tambah arah mutasi bank |
| Toleransi longgar tanpa pemilik | Kerugian mengalir pelan | Toleransi eksplisit dengan nilai, alasan, audit |
| Zona waktu campur | Selisih tiap tengah malam | Satu zona acuan, simpan zona asli |
| Suspense menumpuk | Akun antara jadi tempat sampah | Umur dan eskalasi, tinjauan mingguan |
| Mengedit jurnal lama | Jejak audit rusak | Append-only, jurnal koreksi |
| Mitra mengubah format tanpa kabar | Parsing diam-diam salah | Validasi skema, alarm bila kolom berubah |
| Rekonsiliasi hanya akhir bulan | Break menua sampai tak bisa ditelusuri | Harian, per tanggal bisnis |

### Anti-pattern
Menyamakan "ledger seimbang" dengan "uang benar"; mengubah file mitra demi mencocokkan; menutup break dengan penyesuaian tanpa penyetuju; memakai kunci tunggal yang tak unik; toleransi persentase global; menjalankan rekonsiliasi hanya dari jam yang sama tanpa memantau file yang belum tiba; menyimpan hanya hasil (cocok atau tidak) tanpa menyimpan pasangannya; satu orang mengelola bank, ledger, dan penyesuaian.

### Kapan jangan
- Jangan otomatiskan penutupan break bernilai besar atau menyentuh dana nasabah tanpa persetujuan manusia.
- Jangan memakai catatan ini untuk menetapkan jam batas, T+n, atau biaya mitra tertentu; angka berasal dari kontrak dan spesifikasi mitra yang berlaku.
- Jangan menyalin pola pasar modal tanpa memeriksa apakah jalur pembayaran yang dipakai punya jaminan dan finalitas yang sama.

### Jejak verifikasi (2026-11-03)
Tanggal akses semua sumber: 2026-11-03. Alat yang dipakai hanya WebSearch dan WebFetch.
| Klaim | Hasil | Sumber |
|---|---|---|
| Rekonsiliasi tiga arah, file idempoten, pencocokan berjenjang, toleransi, klasifikasi dan umur break, suspense, jurnal koreksi, in-transit, kontrol, otomasi, metrik | praktik umum, bukan klaim sumber (contoh angka dan umur fiktif) | - |
| Pesan statement bank ISO 20022 camt.053 memuat entri yang sudah dibukukan (booked) dan informasi saldo untuk pemilik rekening, dikirim pengelola rekening | tak terverifikasi langsung: PDF Message Definition Report di iso20022.org tidak terbaca lewat WebFetch (biner); hanya ringkasan hasil pencarian atas dokumen itu | https://www.iso20022.org/sites/default/files/2020-12/ISO20022_MDRPart2_BankToCustomerCashManagement_2020_2021_v1_ForSEGReview.pdf |
| Bahwa bank Indonesia tertentu mengirim statement dalam format camt.053 | tak terverifikasi (tidak dicari; pastikan lewat spesifikasi bank yang dipakai) | - |
| Waktu penyelesaian, jam batas, rekening dana nasabah, dan status transaksi pembayaran di Indonesia | tidak diklaim di sini; ditunjuk ke catatan regulasi yang ada | [[Standar teknis dan keamanan SNAP versi 1.0.2]], [[Regulasi Bank Indonesia untuk PJP]] |
| Pola kliring, netting, jam batas, dan rekonsiliasi berlapis di pasar modal | merujuk catatan lain (status draf, belum verified); tidak disalin | [[Pasar modal - kliring dan penyelesaian transaksi]], [[Pasar modal - kustodi pencatatan kepemilikan dan rekonsiliasi]] |

Catatan: ini rujukan metode bagi perancang dan operator sistem, bukan nasihat hukum atau pernyataan kepatuhan; ketentuan berlaku dan perjanjian dengan mitra harus diverifikasi ke sumber resmi sebelum implementasi.

## Verifikasi (2026-11-05): belum
ISO 20022 sudah cocok. SNAP versi 1.0.2 belum dicek ke dokumen resmi.
Status `verified` tetap belum sampai alasan ini tertutup.

## Verifikasi (2026-11-06)
Klaim yang dikutip dicek ke sumber resmi, referensi praktik umum, atau catatan kit yang sudah terverifikasi.
- ISO 20022: https://www.iso.org/standard/20022-1
- SNAP versi 1.0.2 (pengumuman ASPI, September 2024): https://apidevportal.aspi-indonesia.or.id/

## Verifikasi (2026-11-06): SNAP 1.0.2
Pembaruan (2026-11-06): pengumuman di halaman beranda SNAP Developer Site (apidevportal.aspi-indonesia.or.id, operator ASPI) menyatakan spesifikasi SNAP, standar teknis dan keamanan, serta standar data dan spesifikasi teknis telah direvisi menjadi versi 1.0.2 September 2024. Klaim versi 1.0.2 dengan demikian cocok dengan sumber resmi operator. Koreksi atas pembaruan lain di catatan ini yang menyebut versi 1.0.2 tidak didukung: pencarian sebelumnya tidak memuat pengumuman tersebut.
