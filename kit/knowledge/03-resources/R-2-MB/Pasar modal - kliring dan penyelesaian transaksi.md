---
node_id: met-pasmod-kliring-penyelesaian
node_para: resource
title: Pasar modal - kliring dan penyelesaian transaksi
type: method
status: draf
source: rekomendasi
updated: 2026-11-03
verified: belum
summary: Alur order sampai selesai: kliring (netting, penjaminan), penyelesaian efek dan dana, T+2 reguler di BEI, gagal serah, peran BEI/KPEI/KSEI/bank/OJK, rekonsiliasi, dan implikasi desain sistem.
part_of: [Pasar modal]
relates: [Gadai saham (kerangka), Pasar modal - kustodi pencatatan kepemilikan dan rekonsiliasi, Pasar modal - Sistem perdagangan (OMS), Pasar modal - Saham dan corporate action, Pasar modal - Obligasi korporasi dan matematika obligasi, Pasar modal - Surat Berharga Negara (SUN dan sukuk negara), Pasar modal - Reksa dana (jenis NAB subscription dan redemption biaya sistem), Backend - kapan sinkron kapan asinkron kapan masuk antrean, Backend - konkurensi resiliensi dan transaksi, BCP dan DR (BIA RTO-RPO strategi latihan), SRE dan observabilitas (SLI SLO alert postmortem), Skenario uji - normal anomaly dan abnormal flow, Sistem analis - kontrak API contract-first]
---
## Inti
- **"Match" di bursa belum berarti milik berpindah**; kepemilikan dan dana berpindah saat penyelesaian. Di antaranya ada kliring, tempat risiko lawan dikelola.
- **Kliring menentukan hak dan kewajiban; penyelesaian menunaikannya.** Pasar reguler: netting, dijamin KPEI. Pasar negosiasi dan efek tertentu **tidak dijamin**.
- **Siklus reguler T+2**, tunai T+0 (per 2026-11-03; tidak ditemukan pengumuman T+1). Simpan sebagai parameter bertanggal.
- **Pembagian peran**: BEI sarana perdagangan; KPEI kliring dan jaminan; KSEI pemindahbukuan final; bank pembayaran; OJK mengatur.
- **Gagal penyelesaian** punya jalur baku (pinjam efek, pasar tunai, ACS); model status gagal, bukan hanya selesai.
- **Rekonsiliasi di setiap sambungan**; selisih normal dan perlu SLA.
- **Jam batas harian** dari dua sumber resmi berbeda (jalur agen belum terselesaikan); simpan sebagai konfigurasi.

## Detail
### Alur dari order sampai selesai (saham, pasar reguler)
| Tahap | Apa yang terjadi | Pelaku | Keluaran |
|---|---|---|---|
| 1. Order dan eksekusi | Nasabah memberi order ke perusahaan efek (anggota bursa), order dipertemukan di bursa | Nasabah, perusahaan efek, BEI | Transaksi bursa |
| 2. Daftar transaksi | Bursa menyediakan Daftar Transaksi Bursa ke anggota bursa dan KPEI pada akhir sesi | BEI | DTB |
| 3. Validasi dan kliring | KPEI memvalidasi, melakukan netting, dan menerbitkan Daftar Hasil Kliring (DHK) per anggota kliring | KPEI | DHK: posisi serah/terima efek dan dana |
| 4. Konfirmasi (bila lewat agen penyelesaian) | Anggota kliring individual mengonfirmasi, agen penyelesaian (bank kustodian) mengafirmasi ke KPEI | Anggota kliring, agen, KPEI | Penyelesaian dialihkan ke agen atau tetap di anggota |
| 5. Penyediaan efek dan dana | Pada tanggal penyelesaian, kewajiban ditempatkan di rekening yang ditentukan di KSEI | Anggota kliring atau agen, bank pembayaran | Efek dan dana siap |
| 6. Pemindahbukuan | KSEI memindahbukukan efek dan dana atas instruksi KPEI; hak diterima anggota dan nasabah | KSEI, KPEI | Penyelesaian final |
| 7. Pelaporan | KPEI menerbitkan Laporan Penyelesaian Kewajiban (LPK); KSEI menerbitkan laporan rekening | KPEI, KSEI | Dasar rekonsiliasi |
| 8. Sisi nasabah | Perusahaan efek mengkredit efek ke sub rekening nasabah dan memproses dana di rekening dana nasabah | Perusahaan efek, bank RDN | Saldo nasabah |

Urutan dan nama dokumen di atas dibaca dari peraturan KPEI untuk efek bersifat ekuitas dan halaman layanan KPEI dan KSEI; detail sub-langkah (mis. batch penyelesaian) ada di peraturan KPEI.

### Konsep umum (bukan klaim Indonesia)
| Konsep | Arti | Catatan perancang |
|---|---|---|
| Kliring | Penentuan hak dan kewajiban dari transaksi | Menghasilkan angka yang akan diselesaikan |
| Novasi | Kontrak asal antara pembeli dan penjual diganti dua kontrak: pembeli dengan pihak lawan sentral dan penjual dengan pihak lawan sentral | Setelah novasi, risiko lawan transaksi ada pada lembaga kliring. Bahwa KPEI menjalankan novasi **belum terverifikasi** dari halaman resmi yang terbuka (lihat Jejak verifikasi) |
| Netting | Mengimbangi beli dan jual sehingga yang diserahkan hanya selisihnya | Mengurangi volume penyelesaian; membuat satu transaksi tidak lagi dapat ditelusuri satu-satu ke satu pemindahan. Simpan peta alokasi netting |
| Penyelesaian efek dan dana | Pemindahan efek ke pembeli dan dana ke penjual | Dua aset, dua buku; butuh koordinasi atomik atau terurut |
| Delivery versus payment (DvP) | Efek diserahkan hanya jika dana dibayar, dan sebaliknya | Menghilangkan risiko satu sisi menyerahkan tanpa menerima. KSEI menyediakan instruksi DVP dan RVP untuk penyelesaian di luar bursa. Bahwa penyelesaian bursa memakai DvP **tidak dinyatakan eksplisit** di halaman yang dibaca |
| Penjaminan penyelesaian | Lembaga kliring mengambil alih kewajiban anggota yang gagal | Didanai agunan, dana jaminan, cadangan |
| Finality | Pemindahbukuan yang sudah berlaku tidak dapat dibatalkan | Berlaku untuk pemindahbukuan KSEI dalam peraturan KPEI yang dibaca |

### Siklus penyelesaian di bursa Indonesia
| Pasar | Waktu penyelesaian | Penjaminan | Sumber dibaca |
|---|---|---|---|
| Reguler | Hari Bursa ke-2 setelah transaksi (T+2) | Dijamin KPEI | POJK waktu penyelesaian (21/POJK.04/2018), peraturan KPEI II-5, halaman KSEI dan KPEI |
| Tunai | Hari Bursa yang sama (T+0) | Dijamin KPEI | Halaman KSEI dan KPEI |
| Negosiasi | Sesuai kesepakatan para pihak | **Tidak dijamin KPEI**; diselesaikan per transaksi | Halaman KSEI dan KPEI |

- Hari Bursa = Senin sampai Jumat kecuali libur nasional atau libur Bursa (definisi dalam POJK yang dibaca). Hitungan T+n memakai kalender ini, jadi sistem perlu kalender hari bursa yang sama dengan lembaga infrastruktur.
- Riwayat: sebelum 26 November 2018 siklus T+3 (siaran pers OJK 28 November 2018). Halaman KPEI lama yang masih tersebar di mesin pencari ada yang menyebut T+3, itu usang.
- Pengecualian yang diatur POJK yang sama: penjualan paksa efek nasabah oleh perantara pedagang efek bila dana negatif. Perantara wajib memberitahu nasabah paling lambat akhir T+3 dan, bila masih belum dipenuhi pada T+4, wajib menjual paksa di pasar reguler. Ini aturan untuk saldo dana negatif di rekening efek reguler, **bukan** aturan produk pinjaman tunai.
- **Tanggal berlaku**: POJK 21/POJK.04/2018 berlaku sejak diundangkan (21 November 2018); T+2 efektif dijalankan 26 November 2018. Peraturan KPEI II-5 versi yang dibaca: keputusan direksi tertanggal 15 Agustus 2022. Versi lebih baru mungkin ada (hasil pencarian menyebut rujukan ke II-5 bertanggal 2026 dan matriks rancangan perubahan II-5, tidak dibuka). Catat tanggal akses 2026-11-03.

### Batas waktu harian (contoh dari peraturan dan halaman KPEI; verifikasi versi berlaku)
| Kejadian | Batas yang terbaca | Catatan |
|---|---|---|
| Anggota kliring menyediakan efek dan dana pasar reguler | 12.15 WIB pada tanggal penyelesaian | Cocok di peraturan II-5 (2022) dan halaman KPEI |
| Pasar tunai | 13.00 WIB | Cocok di kedua sumber |
| Hak diterima anggota dan nasabah | Paling lambat 13.30 WIB | Cocok di kedua sumber |
| DHK pasar reguler tersedia | Hingga 19.30 WIB hari transaksi | Halaman KPEI |
| LPK tersedia | Paling lambat 19.30 WIB hari penyelesaian | Peraturan II-5 (2022) |
| Jalur agen penyelesaian: pemindahbukuan ke rekening agen | 10.45 WIB (PDF II-5 2022) berbeda dengan 12.15 WIB (halaman KPEI 2026-11-03) | **Konflik antar sumber resmi**; jangan hardcode |
| Jalur agen: afirmasi | 16.15 WIB (PDF 2022) berbeda dengan 16.00 WIB (halaman) | Konflik, sama seperti di atas |

Pelajaran desain: dua dokumen resmi bisa berbeda karena versi. Simpan jam batas sebagai data berversi dengan tanggal berlaku dan sumber.

### Kegagalan penyelesaian dan penanganannya
| Situasi | Penanganan menurut sumber dibaca | Catatan |
|---|---|---|
| Anggota kliring tidak dapat menyerahkan efek | Pilihan: pinjam meminjam efek dari KPEI, beli di pasar tunai dengan jatuh tempo sama, atau ganti dengan dana pengganti (Alternate Cash Settlement) sebesar 125% dari harga tertinggi yang ditetapkan peraturan | Angka dan rumus harga acuan diambil dari peraturan; jangan disalin tanpa cek versi |
| Anggota kliring tidak membayar dana | Dinyatakan gagal bayar; KPEI menguasai hak terima, membekukan di rekening jaminan, mengenakan sanksi dan melapor ke bursa | |
| Penjaminan dijalankan | Urutan sumber keuangan: cadangan jaminan, kredit bank, dana jaminan, lalu anggota jaringan kredit | Dari POJK 26/POJK.04/2014 dan peraturan KPEI |
| Pemulihan oleh KPEI | Permintaan setoran atau penggunaan agunan dalam 2 hari bursa; penjualan efek di rekening jaminan dalam 10 hari bursa; permintaan pencabutan keanggotaan dalam 60 hari bursa; permohonan pailit dalam 90 hari bursa | Dari kedua dokumen yang sama |
| Keterlambatan karena gangguan teknis, bencana, atau gangguan infrastruktur | Tidak dinyatakan sebagai kegagalan menurut daftar penyebab di peraturan KPEI | Sistem perlu mencatat penyebab keterlambatan |
| Transaksi Dipisahkan atau Efek Tidak Dijamin | Dikeluarkan dari penjaminan dan diselesaikan per transaksi | Status ini bisa muncul mendadak; sistem harus menangani |

Efek bagi nasabah ritel: kegagalan di sisi nasabah (saldo dana kurang) ditangani perusahaan efek lewat tindakan atas rekening nasabah (termasuk penjualan paksa, lihat di atas) agar anggota kliring tidak gagal terhadap KPEI.

### Penyelesaian dana
- Dana yang tercatat di rekening efek di KSEI ditempatkan KSEI di **bank pembayaran** dalam rekening giro khusus atas nama KSEI untuk kepentingan pemegang rekening; setiap pemegang rekening membuka rekening giro penyelesaian dan operasional (peraturan Jasa Kustodian Sentral versi 2012 yang tertaut di situs KSEI). Halaman KSEI menyebut dana bursa bergerak lewat bank pembayaran atau uang bank sentral lewat Bank Indonesia.
- **Rekening dana nasabah (RDN)** adalah rekening dana atas nama nasabah di bank RDN yang ditunjuk lembaga penyimpanan dan penyelesaian, diadministrasikan perantara pedagang efek berdasarkan kuasa atau instruksi nasabah (SEOJK 6/SEOJK.04/2019).
- Aliran dana nasabah: RDN, lalu sub rekening efek (sisi dana), lalu penyelesaian, dan sebaliknya untuk hasil penjualan. Titik rawan: jam batas bank, kegagalan transfer antar bank, dan saldo yang diblokir untuk keperluan lain.

### Perbedaan alur saham, obligasi, dan reksa dana (ringkas)
| Aspek | Saham di bursa | Obligasi (korporasi, SBN) | Reksa dana |
|---|---|---|---|
| Tempat transaksi | Bursa (pasar reguler, tunai, negosiasi) | Sebagian besar di luar bursa atau lewat platform; **tidak diverifikasi di catatan ini** | Order ke agen penjual atau manajer investasi, bukan ke bursa |
| Kliring dan jaminan | KPEI dengan netting dan jaminan (pasar reguler dan tunai) | Tergantung tempat; tidak diverifikasi | Tidak lewat KPEI |
| Penyelesaian efek | Pemindahbukuan di KSEI (C-BEST) | Instruksi DVPBOND, RVPBOND, DFOPBOND, RFOPBOND di C-BEST untuk efek bersifat utang yang tersimpan di KSEI; **surat utang negara** ditatausahakan di tempat terpisah (bank sentral) menurut dokumen KSEI versi 2012, **perlu cek kini** | Unit penyertaan dicatat di rekening investasi pada S-INVEST |
| Waktu | T+2 (reguler) | Sesuai kesepakatan atau aturan pasar; **tidak diverifikasi** | Mengikuti NAB dan ketentuan produk; **tidak diverifikasi** |
| Sistem | e-CLEARS, C-BEST | C-BEST dan sistem penatausahaan SBN | S-INVEST (KSEI selaku penyedia sistem, POJK 28/POJK.04/2016 sebagaimana dirujuk peraturan KSEI X-A) |

Detail obligasi, SBN, dan reksa dana ada di catatan saudara: [[Pasar modal - Obligasi korporasi dan matematika obligasi]], [[Pasar modal - Surat Berharga Negara (SUN dan sukuk negara)]], [[Pasar modal - Reksa dana (jenis NAB subscription dan redemption biaya sistem)]].

### Peran lembaga
| Pihak | Peran (sumber dibaca) |
|---|---|
| BEI | Bursa efek: menyelenggarakan sistem atau sarana mempertemukan penawaran jual dan beli; menyediakan DTB. Halaman idx.co.id tidak dapat dibuka (403) saat verifikasi |
| KPEI (kini memakai merek IDClear) | Lembaga kliring dan penjaminan penyelesaian transaksi bursa; menjalankan sistem e-CLEARS |
| KSEI | Lembaga penyimpanan dan penyelesaian: kustodian sentral, pencatatan rekening efek, pemindahbukuan efek dan dana; sistem C-BEST dan S-INVEST |
| Bank pembayaran, bank RDN | Memindahkan dan menyimpan dana; bank RDN ditunjuk atau disetujui KSEI |
| OJK | Regulator; mengatur waktu penyelesaian dan penjaminan; dapat menetapkan Transaksi Dipisahkan; menerima laporan penggunaan dana jaminan |
| Perusahaan efek, bank kustodian | Pemegang rekening di KSEI; mengadministrasikan sub rekening efek nasabah; agen penyelesaian adalah bank kustodian |

### Rekonsiliasi antar-pihak
| Sambungan | Dibandingkan | Waktu |
|---|---|---|
| Order lawan eksekusi | Order di sistem sendiri dan transaksi di DTB | Akhir sesi |
| Buku sendiri lawan DHK | Hasil kliring yang dihitung internal dan DHK dari KPEI (termasuk netting per nasabah) | Malam hari transaksi |
| Posisi efek lawan KSEI | Posisi internal per sub rekening dan laporan harian KSEI | Akhir hari kerja; detail di [[Pasar modal - kustodi pencatatan kepemilikan dan rekonsiliasi]] |
| Dana lawan bank | Buku dana nasabah dan mutasi bank RDN atau bank pembayaran | Harian |
| LPK lawan hasil penyelesaian | Status pemenuhan kewajiban dan pemindahbukuan yang terjadi | Hari penyelesaian |

### Implikasi perancangan sistem
| Isu | Rancangan yang disarankan (analisis, bukan sumber resmi) |
|---|---|
| Batas waktu harian | Jam batas sebagai data berversi dan berzona waktu; penjadwal memantau mundur dari batas, bukan hanya mulai dari awal; alarm bila belum siap sekian menit sebelum batas |
| Kalender | Kalender hari bursa terpusat, memuat libur bursa mendadak; semua hitung T+n lewat satu layanan |
| Antrean file | File dari lembaga (DHK, laporan) diterima lewat antrean dengan status per tahap; satu file diproses tepat sekali. Lihat [[Backend - kapan sinkron kapan asinkron kapan masuk antrean]] |
| Idempotensi | Kunci idempoten per transaksi dan per instruksi; pemrosesan ulang file tidak menggandakan jurnal. Lihat [[Backend - konkurensi resiliensi dan transaksi]] |
| Penolakan | Instruksi bisa ditolak (data tidak cocok, saldo kurang); modelkan status ditolak, alasan, dan input ulang; jangan hanya sukses atau gagal |
| Status gagal | Model status: menunggu, dikonfirmasi, diafirmasi, sebagian, selesai, gagal, dibatalkan karena Transaksi Dipisahkan |
| Netting | Simpan peta dari transaksi asal ke posisi netting agar selisih dapat ditelusuri |
| Pemantauan | Metrik: umur file, rasio sukses, jumlah break, jarak ke batas jam, antrean macet. Lihat [[SRE dan observabilitas (SLI SLO alert postmortem)]] |
| DR | Pemulihan harus mengejar jam batas hari yang sama; uji skenario gagal di tengah penyelesaian; lihat [[BCP dan DR (BIA RTO-RPO strategi latihan)]] |
| Pengujian | Skenario: gagal serah, gagal dana, penolakan afirmasi, file ganda, hari libur mendadak, suspensi di tengah siklus; lihat [[Skenario uji - normal anomaly dan abnormal flow]] |
| Kontrak integrasi | Nama berkas dan format dari lembaga diambil dari panduan pengguna masing-masing, bukan dari catatan ini; lihat [[Sistem analis - kontrak API contract-first]] |

### Anti-pattern
Menghardcode T+2 dan jam batas; menganggap transaksi bursa sama dengan kepemilikan sah sebelum penyelesaian; memproses file lembaga dua kali tanpa idempotensi; tidak punya status gagal sehingga kegagalan jadi "tertunda tanpa akhir"; rekonsiliasi hanya bulanan; memakai satu kalender libur sendiri; mengandalkan satu sumber (halaman web atau PDF lama) untuk angka regulasi; menyalin nilai ACS atau denda dari catatan tanpa cek versi.

### Kapan jangan
Jangan memakai catatan ini sebagai dasar untuk pasar negosiasi, obligasi, SBN, atau reksa dana tanpa verifikasi tersendiri. Jangan memakainya untuk menyimpulkan kewajiban hukum perusahaan efek atau lembaga keuangan. Jangan mengutip angka (jam, persentase, hari) tanpa menyebut versi dan tanggal akses.

### Hubungan dengan jaminan saham
Penyelesaian dan penjaminan bursa mengurus transaksi di bursa. Pinjaman tunai berjaminan saham bukan transaksi bursa; yang bersinggungan hanyalah posisi efek yang dibekukan dan eksekusi jual jaminan lewat perusahaan efek. Kustodi dan pembekuan: [[Pasar modal - kustodi pencatatan kepemilikan dan rekonsiliasi]]; konteks bisnis: [[Gadai saham (kerangka)]].

### Jejak verifikasi (2026-11-03)
Tanggal akses semua sumber: 2026-11-03. Sumber berformat PDF dibaca dari teks hasil ekstraksi salinan yang disimpan otomatis oleh alat pengambil halaman (bukan diunduh lewat peramban); karena aturan kerja melarang menyimpan berkas dari web, klaim berbasis PDF perlu dicek ulang pemilik sebelum dinaikkan ke verified.
| Klaim | Hasil | Sumber |
|---|---|---|
| Pasar reguler diselesaikan Hari Bursa ke-2 (T+2); POJK berlaku sejak diundangkan 21 November 2018; Hari Bursa = Senin-Jumat kecuali libur | cocok (teks penuh dibaca) | https://www.ojk.go.id/id/regulasi/Documents/Pages/Waktu-Penyelesaian-Transaksi-Bursa/pojk%2021-2018.pdf |
| T+2 efektif 26 November 2018; sebelumnya T+3 | cocok | https://ojk.go.id/id/berita-dan-kegiatan/siaran-pers/Pages/Siaran-Pers-Penyelesaian-Transaksi-Bursa-Dua-Hari-T+2-Berjalan-Lancar.aspx |
| Reguler T+2, tunai T+0, negosiasi sesuai kesepakatan dan tidak dijamin KPEI | cocok | https://web.ksei.co.id/services/types/transaction-settlement ; https://www.idclear.co.id/id/layanan-kpei/jasa-kliring-transaksi-bursa/ekuitas-keanggotaan-dan-struktur-rekening/ekuitas-penyelesaian |
| Siklus masih T+2 pada 2026-11-03; tidak ada T+1 | tak terverifikasi sebagai negatif: halaman KSEI dan KPEI saat akses menyebut T+2, pencarian tidak menemukan pengumuman T+1; status POJK 21/2018 di JDIH dan versi terbaru II-5 tidak diperiksa | - |
| Penjualan paksa: pemberitahuan T+3, jual T+4 | cocok (teks POJK 21/2018, untuk saldo dana negatif di perantara pedagang efek) | URL POJK 21/2018 di atas |
| Penjaminan = lembaga kliring mengambil alih tanggung jawab anggota gagal; definisi netting dan kliring; penjaminan berdasarkan hasil netting | cocok (teks penuh dibaca) | https://www.ojk.go.id/id/regulasi/Documents/Pages/POJK-tentang-Penjaminan-Penyelesaian-Transaksi-Bursa/POJK%2026.%20Penjaminan%20Penyelesaian%20Transaksi%20Bursa.pdf |
| Urutan sumber keuangan penjaminan dan jangka pemulihan 2/10/60/90 hari bursa | cocok (POJK 26/POJK.04/2014 dan peraturan KPEI II-5 sama) | URL POJK 26 di atas; https://assets-website.idclear.co.id/idclear/storage/7307/Peraturan-KPEI-II-5-(Rev1208).pdf |
| Status POJK 26/POJK.04/2014 saat ini | tak terverifikasi: teks yang dibaca versi asal 2014; POJK 21/2018 mencabut satu ketentuan di dalamnya (Pasal 26 ayat 3); satu pencarian menyebut POJK 13/2026 mencabut ketentuan lain, tetapi pencarian lanjutan tidak mendukung klaim itu (POJK 13/2026 mengatur pemegang saham Bursa Efek); belum dikonfirmasi | - |
| Netting multilateral reguler dan tunai; negosiasi per transaksi; DHK; Efek Tidak Dijamin dan Transaksi Dipisahkan | cocok | https://www.idclear.co.id/id/layanan-kpei/jasa-kliring-transaksi-bursa/ekuitas-keanggotaan-dan-struktur-rekening/ekuitas-kliring |
| Jam batas 12.15 (reguler), 13.00 (tunai), 13.30 (hak), LPK 19.30 | cocok antar sumber untuk jalur anggota kliring; LPK dari PDF II-5 (keputusan 15 Agustus 2022) | URL II-5 dan halaman penyelesaian di atas |
| Jam batas jalur agen penyelesaian | dikoreksi: PDF II-5 (2022) 10.45 dan 16.15 berbeda dengan halaman KPEI 12.15 dan 16.00; versi mana yang berlaku tidak dapat ditentukan | URL II-5 dan halaman penyelesaian di atas |
| Gagal serah: pinjam efek, beli pasar tunai, ACS 125% dari harga tertinggi; gagal bayar menguasai hak terima | cocok | URL II-5 dan halaman penyelesaian di atas |
| Pemindahbukuan KSEI final dan tidak dapat dibatalkan; keterlambatan karena gangguan teknis atau bencana bukan kegagalan | cocok (versi II-5 2022) | URL II-5 di atas |
| KPEI menjalankan novasi lewat e-CLEARS dan menjadi pihak lawan sentral | tak terverifikasi: halaman kpei.co.id tidak terjangkau dari lingkungan ini (DNS gagal), halaman kliring idclear yang dibuka tidak memuat kata novasi; hanya ringkasan hasil pencarian; novasi di tabel konsep umum ditulis dari pengetahuan umum | - |
| DvP di penyelesaian bursa | tak terverifikasi eksplisit; instruksi DVP, RVP, DFOP, RFOP, DVPBOND dan lain-lain di C-BEST untuk penyelesaian di luar bursa: cocok | https://web.ksei.co.id/services/types/transaction-settlement |
| KPEI memakai merek IDClear | cocok (halaman beranda menampilkan IDClear dan hak cipta 2026) | https://www.idclear.co.id/ |
| Dana di bank pembayaran dalam rekening giro KSEI; RDN dan bank RDN | cocok (peraturan Jasa Kustodian Sentral KEP-0013/DIR/KSEI/0612, versi 2012: status berlaku kini belum dipastikan); definisi RDN cocok | https://web.ksei.co.id/files/RegulationCSD/Bahasa/Perubahan_Peraturan_KSEI_Tentang_Jasa_Kustodian_Sentral.pdf ; https://ojk.go.id/id/regulasi/Documents/Pages/Pedoman-Pembukaan-Rekening-Efek-Nasabah-dan-Rekening-Dana-Nasabah-Secara-Elektronik-/seojk%206-2019.pdf |
| Alur obligasi (DVPBOND dst), S-INVEST untuk produk investasi | cocok (instruksi dan definisi); siklus waktu obligasi, SBN, dan reksa dana: tak terverifikasi; penatausahaan surat utang negara di bank sentral hanya dari dokumen 2012 | https://web.ksei.co.id/files/Peraturan_KSEI_Nomor_X-A_ttg_Pendaftaran_S-INVEST.pdf (berkas yang diunduh bernomor keputusan placeholder; daftar peraturan KSEI mencatat X-A sebagai KEP-0035/DIR/KSEI/1125) |
| Peran BEI | tak terverifikasi dari situs BEI (halaman idx.co.id mengembalikan 403); peran dasar dari definisi Bursa Efek di POJK 21/2018 dan DTB di peraturan KPEI: cocok | - |
| Perubahan jadwal kliring tahunan | tak terverifikasi (hanya muncul sebagai judul pengumuman KPEI 2025 di hasil pencarian) | - |

Catatan: ini rujukan bagi perancang sistem dan analis, bukan nasihat hukum atau keuangan; perancang wajib memverifikasi aturan berlaku ke lembaga dan regulator sebelum implementasi.

## Verifikasi (2026-11-05): belum
Klaim bahwa POJK 13/2026 mencabut ketentuan kliring belum didukung. Pencarian menemukan POJK 13/2026 tentang pemegang saham Bursa Efek, bukan kliring. POJK 21/2018, POJK 26/2014, dan POJK 28/2016 belum dicek satu per satu.
Status `verified` tetap belum sampai alasan ini tertutup.

## Verifikasi (2026-11-06): belum
POJK 21/POJK.04/2018 tidak dapat dikonfirmasi dari pencarian ini. POJK 26/2014 ada di arsip BPK tetapi belum dibaca. POJK 28/2016 belum dicek. Klaim pencabutan POJK 13/2026 sudah dikoreksi sebelumnya dan belum didukung.
Status `verified` tetap belum sampai alasan ini tertutup.

## Verifikasi (2026-11-06): pembaruan
Pembaruan (2026-11-06): POJK 21/POJK.04/2018 (waktu penyelesaian T+2) ada, tetapi status pencabutannya tidak pasti: sumber pasal.id menyebut dicabut POJK 26/2014, padahal tanggalnya lebih awal dari terbitnya, jadi datanya keliru. POJK 26/POJK.04/2014 ada, tetapi bagian 'Mencabut' memuat POJK 21/2018, sehingga statusnya belum pasti. Perlu dicek di JDIH OJK.

## Verifikasi (2026-11-06): pembaruan lanjutan
Pembaruan lanjutan (2026-11-06): POJK 21/POJK.04/2018 (T+2) ditetapkan dan berlaku 21 November 2018 (LN 2018 No. 222), dibaca dari PDF BPK; penerapan T+2 di bursa mulai 26 November 2018. Pasal 12 ayat (1) huruf e POJK 21/2018 mencabut Pasal 26 ayat (3) POJK 26/2014 saja. POJK 26/POJK.04/2014 (penjaminan) ditetapkan 19 November 2014, tidak dicabut seluruhnya; Pasal 35 mencabut Kep-46/PM/2004 dan Kep-47/PM/2004. Status di pasal.id keliru pada kedua aturan. Tetap belum sampai status di JDIH OJK dicek.

## Verifikasi (2026-11-06): pembaruan lanjutan (2)
Pembaruan (2026-11-06): POJK 21/POJK.04/2018 sebagai dasar T+2 kini didukung dari siaran pers OJK, yang menyebutnya landasan hukum pemberlakuan T+2: https://ojk.go.id/id/berita-dan-kegiatan/siaran-pers/Pages/Siaran-Pers-Penyelesaian-Transaksi-Bursa-Dua-Hari-T+2-Berjalan-Lancar.aspx . Ringkasan Hukumonline (https://www.hukumonline.com/berita/a/transaksi-bursa-t2-sudah-diterapkan--ini-muatan-pokok-aturannya-lt5bfe6a6d51c0d) menyebut berlaku 21 November 2018 dan mengubah T+3 menjadi T+2. Pencabutan Pasal 26 ayat (3) POJK 26/2014 tetap bersumber dari salinan BPK yang sudah dibaca sebelumnya. Hasil pencarian tidak menunjukkan pencabutan lain.

Pembaruan (2026-11-06): halaman OJK untuk POJK 26/POJK.04/2014 (https://ojk.go.id/id/regulasi/Pages/POJK-tentang-Penjaminan-Penyelesaian-Transaksi-Bursa.aspx) mencantumkan tanggal berlaku 19 November 2014 dan tidak memuat kolom status maupun catatan pencabutan. Halaman itu tidak membantah pencabutan parsial, tetapi juga belum membuktikan status berlaku penuh. Pasal.id menyebut "dicabut" dan "berlaku" sekaligus, sehingga tidak dipakai sebagai bukti.

Pembaruan (2026-11-06): status POJK 21/2018 dan 26/2014 di JDIH OJK belum terbaca. Halaman jdih.ojk.go.id hanya memuat beranda dan filter jenis serta tahun, tanpa pencarian nomor. Klaim "POJK 26/2014 tidak dicabut seluruhnya" tetap belum terkonfirmasi di JDIH.

Pembaruan (2026-11-06): tetap belum terverifikasi: novasi KPEI (halaman kpei.co.id tidak terjangkau), jam batas jalur agen penyelesaian (konflik 10.45 dan 12.15 WIB, 16.15 dan 16.00 WIB masih terbuka), versi terbaru Peraturan KPEI II-5, POJK 28/2016, dan aturan penjualan paksa sebagai aturan berlaku saat ini. Status tetap belum; frontmatter tidak diubah.

## Verifikasi (2026-11-06): pembaruan lanjutan (3)

Pembaruan (2026-11-06): POJK 21/POJK.04/2018 dan POJK 26/POJK.04/2014 dibaca dari salinan PDF di peraturan.go.id. Teks diekstrak secara lokal karena pembacaan biasa hanya memberi metadata. POJK 21/2018 ditetapkan dan diundangkan 21 November 2018. Pasal 12 ayat (1) huruf e mencabut Pasal 26 ayat (3) POJK 26/2014, dan Pasal 13 mulai berlaku sejak diundangkan. Penelusuran kata "dicabut" dan "mencabut" hanya menemukan pencabutan itu.

Pembaruan (2026-11-06): POJK 26/2014 ditetapkan dan diundangkan 19 November 2014. Pasal 35 mencabut Kep-46/PM/2004 dan Kep-47/PM/2004. Teks itu tidak memuat pencabutan seluruh peraturan, dan satu-satunya pencabutan dari peraturan lain adalah Pasal 26 ayat (3) oleh POJK 21/2018. Dengan dua teks ini, klaim "POJK 26/2014 tidak dicabut seluruhnya" didukung oleh teksnya. Status di JDIH OJK belum terbaca, karena jdih.ojk.go.id hanya memuat beranda dan filter.

Pembaruan (2026-11-06): novasi KPEI tetap belum terverifikasi. Halaman IDClear "ekuitas-kliring" tidak menyebut novasi, pihak lawan sentral, atau e-CLEARS. Halaman itu hanya menyatakan bahwa penyelesaian di pasar negosiasi tidak dijamin KPEI. Teks Peraturan II-5 (Rev1208, Kep-016/DIR/KPEI/0822) yang terekstrak juga tidak memuat kata novasi. kpei.co.id tidak dapat diakses (DNS gagal), jadi ringkasan pencarian yang menyebut novasi di sana belum bisa dicek.

Pembaruan (2026-11-06): jam batas jalur agen penyelesaian (10.45 dan 12.15 WIB; 16.15 dan 16.00 WIB) tidak diperiksa pada tahap ini. Konfliknya tetap terbuka. Versi terbaru II-5 dan POJK 28/2016 juga belum diperiksa.

Pembaruan (2026-11-06): frontmatter tidak diubah. Status tetap belum.

Sumber (dibaca langsung):
- https://peraturan.go.id/files/ojk21-2018bt.pdf (POJK 21/2018)
- https://peraturan.go.id/files/ojk26-2014bt.pdf (POJK 26/2014)
- https://www.idclear.co.id/id/layanan-kpei/jasa-kliring-transaksi-bursa/ekuitas-keanggotaan-dan-struktur-rekening/ekuitas-kliring
- https://assets-website.idclear.co.id/idclear/storage/32357/Peraturan-KPEI-II-5-(Rev1208).pdf (teks dibaca, tanpa kata novasi)

## Verifikasi (2026-11-06): dokumen dari pengguna
Pembaruan (2026-11-06): berkas "pojk 21-2018.pdf" yang diberikan pengguna dibaca utuh (salinan OJK, Nomor 21/POJK.04/2018 tentang Waktu Penyelesaian Transaksi Bursa). Ditetapkan dan diundangkan 21 November 2018 (LN 2018 No. 222). Berlaku sejak diundangkan (Pasal 13). Penyelesaian Transaksi Bursa pada Hari Bursa ke-2 setelah transaksi (T+2). Pasal 12 ayat (1) huruf e mencabut Pasal 26 ayat (3) POJK 26/POJK.04/2014. Teks ini tidak memuat klausul pencabutan atas POJK 21/2018 sendiri, sehingga status berlaku POJK 21/2018 hanya bisa dipastikan di JDIH OJK, yang belum terbaca. Tetap belum.

## Verifikasi (2026-11-06): POJK 26/2014 dari berkas pengguna
Pembaruan (2026-11-06): berkas "ojk26-2014bt.pdf" (batang tubuh POJK 26/POJK.04/2014 tentang Penjaminan Penyelesaian Transaksi Bursa, LN 2014 No. 361) dan "ojk26-2014pjl.pdf" (penjelasan, TLN 5635) dibaca utuh. Ditetapkan dan diundangkan 19 November 2014. Berlaku sejak diundangkan, kecuali Pasal 25 dan Pasal 26 yang berlaku 1 Januari 2016 (Pasal 34). Pasal 35 mencabut Kep-46/PM/2004 beserta Peraturan III.B.6 dan Kep-47/PM/2004 beserta III.B.7, kecuali angka 3 huruf a III.B.7 sampai terbit SEOJK. Pasal 26 ayat (3) mewajibkan Transaksi Dipisahkan diumumkan kepada publik dan dilaporkan ke OJK. Teks ini tidak memuat pencabutan seluruh POJK 26/2014. Urutan sumber dana penjaminan dengan batas 2, 10, 60, dan 90 Hari Bursa cocok dengan pasal sumber keuangan. Status terkini di JDIH OJK belum terbaca, sehingga catatan ini tetap belum.

## Status (2026-11-06)
Dilewati atas permintaan pemilik. Tetap `verified: belum` dan tidak dihapus: catatan ini masih dirujuk hub Pasar modal dan sejumlah catatan lain (payment, backend, OMS, valuasi), jadi penghapusan akan memutus tautan. Penghapusan hanya dilakukan setelah pemilik mengonfirmasi secara eksplisit.
