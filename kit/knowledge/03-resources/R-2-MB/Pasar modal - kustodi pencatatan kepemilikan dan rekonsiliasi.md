---
node_id: met-pasmod-kustodi-rekonsiliasi
node_para: resource
title: Pasar modal - kustodi, pencatatan kepemilikan, dan rekonsiliasi
type: method
status: draf
source: rekomendasi
updated: 2026-11-03
verified: belum
summary: Struktur kepemilikan efek di Indonesia (KSEI, rekening efek utama, sub rekening efek, SID, RDN), corporate action lewat kustodian, pembekuan efek untuk agunan, rekonsiliasi harian, kontrol, dan kegagalan umum.
part_of: [Pasar modal]
relates: [Gadai saham (kerangka), Penentuan entitas dan izin untuk gadai saham (tiga jalur), POJK 6 Tahun 2024 pembiayaan transaksi efek dan short selling, POJK 40-POJK.03-2017 kredit kepada perusahaan efek dengan agunan saham, Pasar modal - kliring dan penyelesaian transaksi, Pasar modal - Saham dan corporate action, Backend - autentikasi otorisasi secret dan akses layanan, Tata kelola data berbasis DAMA-DMBOK, BCP dan DR (BIA RTO-RPO strategi latihan), Manajemen risiko berbasis ISO 31000, Skenario uji - normal anomaly dan abnormal flow, Sistem analis - desain database efisien]
---
## Inti
- **Efek dicatat berlapis**: KSEI mencatat rekening efek utama; di bawahnya **sub rekening efek per nasabah**. Harus bisa direkonsiliasi ke KSEI.
- **Satu nasabah, satu SID** (Nomor Tunggal Identitas Pemodal).
- **"Jaminan" di KSEI sempit**: SRE 004 adalah agunan anggota kliring untuk KPEI, **bukan** jaminan pinjaman nasabah.
- **Agunan efek = pembekuan plus surat konfirmasi**; KSEI tidak menjamin perjanjian agunan. Keabsahan gadai atau fidusia urusan legal.
- **Dasar pembekuan sebagian berumur tua** (2012, 2018); jangan merancang produk jaminan sebelum KSEI mengonfirmasi prosedur berlaku.
- **Rekonsiliasi harian** ke laporan KSEI adalah kewajiban pemegang rekening; selisih dikonfirmasi hari kerja berikutnya; laporan KSEI bukti kepemilikan sah kecuali terbukti lain.
- **Kontrol**: pemisahan tugas, hak akses minimal, jejak audit tak dapat diubah, rekonsiliasi independen.

## Detail
### Struktur kepemilikan di Indonesia (istilah resmi)
| Istilah | Arti menurut sumber resmi dibaca | Catatan |
|---|---|---|
| KSEI (Kustodian Sentral Efek Indonesia) | Perseroan berizin OJK sebagai Lembaga Penyimpanan dan Penyelesaian (kustodian sentral) | Peraturan KSEI baru berlaku setelah persetujuan OJK |
| Pemegang rekening / partisipan | Pihak yang tercatat sebagai pemegang rekening efek utama: perusahaan efek atau bank kustodian | Perusahaan efek dan bank kustodian berhadapan dengan KSEI, nasabah berhadapan dengan mereka |
| Rekening efek utama | Rekening efek atas nama pemegang rekening; ada jenis berkode (mis. 001 depositori, 002 serah terima, 004 jaminan, 084 penyelesaian transaksi) | Kode dan fungsi dari peraturan KSEI I-B versi 22 Mei 2026 |
| Sub rekening efek (SRE) | Rekening efek atas nama nasabah yang tercatat dalam rekening efek pemegang rekening | Dibuka KSEI atas permohonan pemegang rekening; satu nasabah dapat memiliki satu SRE 001, jenis lain mensyaratkan SRE 001 lebih dulu |
| SRE 001 | Menyimpan dan mencatat efek dan/atau dana milik nasabah | Wadah utama kepemilikan nasabah |
| SRE 004 (jaminan) | Dipakai nasabah anggota kliring untuk agunan berbentuk efek dan/atau dana yang dapat dipakai KPEI menyelesaikan transaksi bursa | **Bukan jaminan pinjaman** |
| SRE 008 | Untuk efek dan dana khusus nasabah transaksi margin | Terkait pembiayaan transaksi efek ([[POJK 6 Tahun 2024 pembiayaan transaksi efek dan short selling]]) |
| SRE 005, 009, 084, PME, repo, derivatif | Pinjam meminjam efek, syariah, penyelesaian transaksi, dan fasilitas KPEI lain | Tidak dibahas lebih jauh |
| SID | Kode tunggal dan khusus yang diterbitkan KSEI untuk nasabah, pemodal, dan pihak lain | Pembuatan lewat pemohon yang berhak; data berbeda pada elemen pembentuk menghasilkan SID baru (ringkasan hasil pencarian, bukan teks peraturan yang dibuka) |
| Rekening dana nasabah (RDN) | Rekening dana atas nama nasabah di bank RDN yang ditunjuk lembaga penyimpanan dan penyelesaian, diadministrasikan perusahaan efek atas kuasa atau instruksi nasabah | Dari SEOJK 6/SEOJK.04/2019 |
| Rekening efek nasabah (REN) | Catatan posisi efek dan/atau dana nasabah pada kustodian | Istilah dalam SEOJK yang sama |
| Rekening efek khusus | Rekening KSEI untuk menampung efek dan dana pemegang rekening yang tidak lagi memenuhi syarat atau atas instruksi OJK | Terkait penutupan |
| AKSes | Sarana informasi berbasis internet untuk investor memantau posisi dan mutasi di SRE; sejak Desember 2025 juga sarana pelaporan kepemilikan dan penjaminan saham perusahaan terbuka | Dari halaman FAQ dan keputusan direksi KSEI |
| S-INVEST | Sistem pengelolaan investasi terpadu untuk produk investasi seperti reksa dana, memuat rekening investasi | Bukan jalur saham bursa |
| C-BEST | Sistem kustodian dan penyelesaian KSEI: input instruksi dan laporan harian | |

Aturan penting dari peraturan SRE yang dibaca: pemegang rekening yang mengelola efek atau dana nasabah **wajib** membuka SRE per nasabah; data yang dikirim ke KSEI harus sama dengan data dari nasabah; KSEI dapat menolak permohonan bila data tidak cocok; SRE yang menganggur 180 hari kalender dan tanpa saldo atau mutasi dianggap tidak aktif dan wajib ditutup atau dikenai denda; penutupan hanya bila tidak ada saldo dan tidak ada kewajiban atau hak penyelesaian belum selesai; SRE yang sudah ditutup tidak dapat dibuka kembali.

### Corporate action lewat kustodian (garis besar)
| Peristiwa | Alur garis besar (dokumen KSEI versi 2012 untuk efek bersifat ekuitas) |
|---|---|
| Dividen tunai, dividen saham, saham bonus | KSEI menerbitkan daftar pemegang rekening ke penerbit atau biro administrasi efek paling lambat 1 hari kerja setelah recording date; hak dikreditkan ke rekening efek pada hari pertama payment date setelah KSEI menerima instruksi dan dana atau efek yang cukup; pajak dibebankan pada pemegang efek |
| Hak memesan efek terlebih dahulu dan waran | Dikreditkan setelah instruksi distribusi; pelaksanaan butuh instruksi pemegang rekening dan dana cukup di rekening efek; hak yang tidak dilaksanakan sampai batas waktu dihapus dari pencatatan |
| RUPS | Daftar pemegang rekening ke penerbit; KSEI menerbitkan konfirmasi tertulis untuk rapat (KTUR) paling lambat 4 hari kerja sebelum rapat; hak hadir dan suara dilaksanakan pemilik efek atau kuasanya |
| Efek di SRE | Peraturan SRE menyebut pemegang rekening yang administrasikan dana nasabah wajib memberikan hak berbentuk dana dari transaksi atau corporate action lewat SRE, dan data nasabah pada recording date diambil dari SRE (FAQ KSEI) |

Catatan desain: corporate action adalah penyumbang break terbesar (selisih jumlah, tanggal kredit, pajak). Rincian jenis dan perlakuan ada di [[Pasar modal - Saham dan corporate action]]. Dokumen 2012 memuat istilah regulator lama; perlakukan sebagai gambaran umum, cek peraturan KSEI terbaru.

### Pembekuan dan agunan efek di KSEI (konsep dan alur)
Tiga hal yang sering tercampur:
| Mekanisme | Siapa yang meminta | Dampak | Sumber |
|---|---|---|---|
| Pemblokiran rekening efek | OJK, atau permintaan tertulis aparat peradilan | Efek dan dana di rekening tidak dapat ditarik atau ditransfer sampai blokir dicabut | Halaman layanan KSEI |
| Pembekuan sub rekening efek atau sejumlah efek | Pemegang rekening (atas nama nasabah) | Efek dan dana tidak dapat ditarik, diagunkan, atau dipindahbukukan selama pembekuan | Peraturan Jasa Kustodian Sentral (2012) dan prosedur SRE (2018) |
| Pencatatan agunan efek | Pemegang rekening mengajukan agar efek dicatat sebagai agunan utang | Efek dicatat di SRE khusus pencatatan agunan atau sejumlah efek dibekukan; tidak dapat ditarik atau dipindahbukukan untuk penyelesaian transaksi | Peraturan Jasa Kustodian Sentral (2012) |

**Alur konsep (dari dokumen yang dibaca; belum dipastikan berlaku kini):**
1. Pemberi agunan dan penerima agunan menandatangani perjanjian di luar KSEI.
2. Pemegang rekening (perusahaan efek atau bank kustodian tempat nasabah) memasukkan data pembekuan di C-BEST dan mengirim permohonan tertulis dengan nama nasabah, nomor SRE, jumlah efek, dan alasan. Dokumen 2018 menyebut batas jam layanan 08.00-15.00 WIB: lengkap sebelum 15.00 diproses hari yang sama, setelahnya hari berikutnya.
3. KSEI memverifikasi; bila data tidak sesuai dengan input C-BEST, permohonan ditolak dan harus diajukan ulang.
4. KSEI menerbitkan surat konfirmasi sebagai tanda bukti pencatatan agunan kepada pemegang rekening dan penerima agunan; KSEI memberi tahu perusahaan terdaftar (penerbit) tentang pembekuan.
5. Pencabutan hanya oleh pihak yang mengajukan pembekuan (pemegang rekening), dengan alur yang sama; setelah dicabut efek tersedia kembali.

**Implikasi untuk produk pinjaman tunai berjaminan saham (analisis, bukan kesimpulan hukum):**
| Aspek | Implikasi |
|---|---|
| Siapa mengajukan | Pemegang rekening nasabah, jadi pemberi pinjaman non-kustodian perlu mitra perusahaan efek atau bank kustodian; apakah pemberi pinjaman dapat langsung berhubungan dengan KSEI tidak ditemukan dari sumber |
| Kontrol efek | Selama dibekukan efek tidak dapat dijual; penjualan jaminan (margin call, likuidasi) butuh pencabutan pembekuan lalu penjualan lewat perusahaan efek: ada celah waktu dan risiko harga |
| Hak ekonomis | Dokumen 2012 menyebut dividen dan hak lain selama agunan tetap hak pemberi agunan kecuali ditentukan lain; dokumen 2018 menyebut hasil corporate action pada efek yang dibekukan ikut dibekukan. **Dua sumber ini berbeda atau berbeda cakupan; harus ditanyakan ke KSEI** |
| Corporate action | Split, rights, dan suspensi mengubah jumlah atau status efek terbekukan; sistem pinjaman harus menerima perubahan itu dari kustodian, bukan menghitung sendiri |
| Bukti | Surat konfirmasi adalah tanda bukti pencatatan agunan, bukan bukti keabsahan perjanjian atau tingkat prioritas hak; itu dinilai legal |
| Pelaporan | Keputusan direksi KSEI 5 Desember 2025 memberlakukan AKSes untuk pelaporan aktivitas menjaminkan saham perusahaan terbuka sesuai POJK 4/2024 dan SEOJK 10/2025; siapa yang wajib melapor dan ambangnya tidak dibaca dan perlu dicek |
| Satu efek, satu agunan | Efek yang dibekukan tidak dapat diagunkan lagi (dokumen 2012); sistem perlu mencegah jaminan ganda di sisi sendiri dan menyocokkan ke laporan KSEI |
| Jalur izin | Pilihan entitas pemberi pinjaman tetap keputusan pemilik dan legal; lihat [[Penentuan entitas dan izin untuk gadai saham (tiga jalur)]], [[POJK 40-POJK.03-2017 kredit kepada perusahaan efek dengan agunan saham]], [[Gadai saham (kerangka)]] |

Pertanyaan yang perlu dijawab KSEI atau legal (belum ada jawabannya di catatan ini): peraturan atau surat edaran berlaku kini untuk pencatatan agunan (rujukan silang antar dokumen menunjuk butir berbeda); apakah pembekuan sejumlah efek (balance) tersedia untuk nasabah ritel; apakah "Sistem Administrasi Agunan Efek" untuk lembaga keuangan masih ada; perlakuan hak ekonomis; prosedur eksekusi.

### Rekonsiliasi harian posisi efek dan dana
**Dasar menurut peraturan SRE KSEI (22 Mei 2026):** KSEI menyediakan laporan SRE setiap akhir hari kerja lewat C-BEST berisi rekening efek utama, SRE, SID, saldo efek dan/atau dana, status pemblokiran, pembekuan, dan penyitaan, serta mutasi hari itu. Pemegang rekening wajib memeriksa dan merekonsiliasi dengan catatannya; bila selisih, wajib menyampaikan konfirmasi ke KSEI pada hari kerja berikutnya; bila terlambat, KSEI tidak bertanggung jawab atas perbaikan; bila konfirmasi berulang, yang terakhir dipakai; laporan KSEI adalah bukti kepemilikan sah kecuali terbukti lain. Dokumen 2012 juga mengatur laporan bulanan dan batas konfirmasi hari kerja ke-14 bulan berikutnya (status berlaku belum dipastikan). KSEI juga mencantumkan ketentuan pelaksanaan khusus pelaporan rekonsiliasi SID, rekening efek, dan saldo efek (judulnya saja yang dibaca).

| Jenis break | Penyebab lazim | Penanganan | SLA usulan (internal) |
|---|---|---|---|
| Saldo efek berbeda | Penyelesaian tertunda atau gagal, corporate action belum dikredit, salah alokasi netting | Cocokkan dengan DHK dan LPK, tahan perubahan, konfirmasi ke KSEI | Terdeteksi pagi hari kerja berikutnya, konfirmasi di hari itu |
| Efek ada di KSEI tak ada di buku | Kredit hak, hasil pinjam efek, kesalahan pengakuan | Buat jurnal setelah bukti; jangan sesuaikan buku diam-diam | Selesai dalam hari kerja yang sama atau eskalasi |
| Efek ada di buku tak ada di KSEI | Penjualan sudah terselesaikan tetapi buku belum, instruksi ditolak | Cek status instruksi dan afirmasi | Sama |
| Status pembekuan berbeda | Permohonan ditolak, pencabutan belum dicatat, status blokir pihak berwenang | Cocokkan surat konfirmasi dan laporan KSEI | Prioritas tinggi karena menyangkut agunan |
| Dana berbeda | Selisih bank, cut-off, kegagalan transfer, hak corporate action | Cocokkan mutasi bank RDN dan buku dana | Harian |
| Data identitas berbeda | Perubahan data nasabah belum diperbarui, SID salah | Pengkinian data; KSEI dapat menolak permohonan yang tidak cocok | Terjadwal |
| Selisih nilai valuasi | Harga penutupan berbeda | Bukan break posisi; tangani di valuasi | Tidak berlaku |

Usulan SLA bersifat internal dan bukan dari regulasi; yang bersumber regulasi hanya konfirmasi hari kerja berikutnya.

### Desain kontrol
| Kontrol | Praktik |
|---|---|
| Pemisahan tugas | Pembuat instruksi (pembekuan, pencabutan, pemindahan) berbeda dari penyetuju; yang merekonsiliasi berbeda dari yang memproses |
| Hak akses | Akun C-BEST dan AKSes per orang, hak minimal, tinjauan berkala, tanpa akun bersama; lihat [[Backend - autentikasi otorisasi secret dan akses layanan]] |
| Empat mata | Pencabutan pembekuan dan perubahan data identitas butuh persetujuan kedua |
| Jejak audit | Catat siapa, kapan, apa, dan dokumen dasar untuk setiap instruksi, penolakan, konfirmasi; tidak dapat diubah |
| Sumber kebenaran | Laporan KSEI sebagai pembanding; buku internal tidak menimpa laporan |
| Batas dan alarm | Break menumpuk, umur break, pembekuan tanpa konfirmasi |
| Data | Kualitas dan kepemilikan data SID, rekening, dan identitas; lihat [[Tata kelola data berbasis DAMA-DMBOK]] |
| Kontinuitas | Pemulihan harus bisa menerbitkan laporan rekonsiliasi hari yang sama; lihat [[BCP dan DR (BIA RTO-RPO strategi latihan)]] |
| Risiko | Registri risiko operasional kustodi; lihat [[Manajemen risiko berbasis ISO 31000]] |

### Kegagalan umum
| Kegagalan | Pencegahan |
|---|---|
| Menganggap sub rekening 004 sebagai jaminan pinjaman | Baca definisi kode rekening; jangan bergantung pada nama |
| Menjual efek yang masih dibekukan atau menjaminkan ganda | Cek status di buku dan laporan KSEI sebelum instruksi |
| Corporate action tidak tercermin di jaminan | Terima perubahan dari kustodian dan rekonsiliasi harian |
| Konfirmasi selisih terlambat | Otomatiskan deteksi pagi hari dan pantau batas |
| Data nasabah berbeda antara sistem dan KSEI | Sumber data tunggal dan pengkinian terkontrol |
| Mengandalkan dokumen lama untuk prosedur | Simpan versi dan tanggal berlaku; minta surat edaran terbaru |
| Satu orang menjalankan dan menyetujui | Pemisahan tugas dan log akses |
| SRE tidak aktif tidak ditutup | Pantau status tidak aktif 180 hari |

### Anti-pattern
Memperlakukan surat konfirmasi sebagai bukti hukum final; menyalin jam layanan atau format dokumen dari catatan ini tanpa cek versi; membangun produk jaminan sebelum prosedur KSEI terkonfirmasi; rekonsiliasi hanya saat ada keluhan; mengedit buku tanpa jejak.

### Kapan jangan
Jangan memakai catatan ini untuk menyimpulkan keabsahan gadai atau fidusia atas saham, kewenangan entitas memberi pinjaman, atau tata cara eksekusi. Jangan dipakai untuk efek non-ekuitas tanpa verifikasi tersendiri.

### Jejak verifikasi (2026-11-03)
Tanggal akses semua sumber: 2026-11-03. Sumber berformat PDF dibaca dari teks hasil ekstraksi salinan yang disimpan otomatis oleh alat pengambil halaman (bukan diunduh lewat peramban); karena aturan kerja melarang menyimpan berkas dari web, klaim berbasis PDF perlu dicek ulang pemilik sebelum dinaikkan ke verified.
| Klaim | Hasil | Sumber |
|---|---|---|
| Definisi SRE, SRE 001, 004, 005, 008, 009, 084; SID; pemegang rekening; kewajiban membuka SRE per nasabah; SRE tidak aktif 180 hari; penutupan; laporan harian dan rekonsiliasi (peraturan I-C, lampiran KEP-0031/DIR/KSEI/0526, 22 Mei 2026) | cocok | https://web.ksei.co.id/files/Perubahan_Peraturan_KSEI_No._I-C_tentang_SRE.pdf |
| Rekening efek utama berkode (001, 002, 004, 084 dan lain-lain) (peraturan I-B, KEP-0030/DIR/KSEI/0526, 22 Mei 2026) | cocok | https://web.ksei.co.id/files/Perubahan_Peraturan_KSEI_No._I-B_tentang_REU.pdf |
| KSEI = lembaga penyimpanan dan penyelesaian berizin OJK; daftar peraturan KSEI menampilkan I-B, I-C, I-E (SID), I-F (AKSes), X-A dan X-B (S-INVEST) | cocok | https://web.ksei.co.id/regulations/csd-regulation |
| SID: kode tunggal dan khusus diterbitkan KSEI (peraturan I-E, 2016) | cocok (definisi); aturan pembentukan SID dari ringkasan hasil pencarian: tak terverifikasi | https://web.ksei.co.id/files/Peraturan_KSEI_No._I-E_tentang_Single_Investor_Identification_(SID).pdf |
| RDN, REN, bank RDN, SID (SEOJK 6/SEOJK.04/2019, 20 Maret 2019) | cocok | https://ojk.go.id/id/regulasi/Documents/Pages/Pedoman-Pembukaan-Rekening-Efek-Nasabah-dan-Rekening-Dana-Nasabah-Secara-Elektronik-/seojk%206-2019.pdf |
| Pemblokiran rekening efek atas OJK atau permintaan peradilan; efek dan dana tak dapat ditarik atau ditransfer; pemegang rekening wajib membuka SRE per nasabah | cocok (halaman HTML) | https://web.ksei.co.id/services/types/asset-management-services |
| SRE bermanfaat saat corporate action (data nasabah dari SRE pada recording date); AKSes pantau posisi 30 hari; Rekening Jaminan KPEI untuk trading limit | cocok (halaman HTML) | https://web.ksei.co.id/faqs |
| Corporate action dividen, HMETD, waran, RUPS lewat KSEI; angka 1 hari kerja dan 4 hari kerja | cocok untuk versi 2012 (KEP-0013/DIR/KSEI/0612); berlaku kini tak terverifikasi | https://web.ksei.co.id/files/RegulationCSD/Bahasa/Perubahan_Peraturan_KSEI_Tentang_Jasa_Kustodian_Sentral.pdf |
| Pencatatan agunan efek: pembekuan, surat konfirmasi, KSEI tidak menjamin perjanjian agunan, pencabutan oleh pengaju, hak ekonomis tetap pemberi agunan | cocok untuk versi 2012; berlaku kini tak terverifikasi | URL peraturan Jasa Kustodian Sentral di atas |
| Pembekuan SRE: langkah C-BEST plus permohonan tertulis, jam 08.00-15.00, konfirmasi, hasil corporate action ikut dibekukan | cocok untuk dokumen administrasi SRE tertanggal Agustus 2018 (merujuk peraturan lama dan butir yang berbeda dari versi 2012); berlaku kini tak terverifikasi; **konflik** dengan klaim hak ekonomis versi 2012 | https://web.ksei.co.id/Download/Prosedur_administrasi_SRE_v2.pdf |
| Pelaporan aktivitas menjaminkan saham perusahaan terbuka lewat AKSes (KEP-0042/DIR/KSEI/1225, 5 Desember 2025; merujuk POJK 4/2024 dan SEOJK 10/2025) | cocok (keberadaan dan peran KSEI); ambang, subjek wajib, dan isi POJK tidak dibaca | https://web.ksei.co.id/files/KEP-0042-DIR-KSEI-1225_-_Pemberlakuan_AKSes_Sarana_Laporan_Kepemilikan_dan_Menjaminkan_Saham.pdf |
| S-INVEST: sistem terpadu transaksi produk investasi dan rekening investasi (peraturan X-A) | cocok (berkas bernomor placeholder; daftar KSEI menyebut KEP-0035/DIR/KSEI/1125) | https://web.ksei.co.id/files/Peraturan_KSEI_Nomor_X-A_ttg_Pendaftaran_S-INVEST.pdf |
| Ketentuan pelaksanaan KSEI untuk rekonsiliasi SID, rekening efek, saldo efek (SE-0007/DIR-EKS/KSEI/1220) dan keamanan pemindahbukuan dana RDN (SE-0002/DIR-EKS/KSEI/0925) | tak terverifikasi (hanya judul pada daftar; isi tidak dibuka) | https://web.ksei.co.id/regulations/operating-procedures |
| Prosedur pencatatan agunan berlaku saat ini dan "Sistem Administrasi Agunan Efek" | tak terverifikasi: dokumen yang bisa dibaca berumur 2012 dan 2018 dengan rujukan butir yang berbeda; perlu konfirmasi KSEI | - |
| Pemberi pinjaman non-kustodian dapat mengajukan agunan langsung ke KSEI | tak terverifikasi (tidak ditemukan; dokumen menyebut pemegang rekening yang mengajukan) | - |
| Keabsahan hukum gadai atau fidusia atas saham dan eksekusi | di luar cakupan; tidak dinilai | - |
| Dasar pembentukan SLA, jenis break, dan kontrol | tak terverifikasi (praktik umum dan usulan perancang, kecuali konfirmasi selisih hari kerja berikutnya yang cocok dengan peraturan I-C) | - |

Catatan: ini rujukan bagi perancang sistem dan analis, bukan nasihat hukum atau keuangan.

## Verifikasi (2026-11-05): belum
Koreksi atas pemeriksaan awal: POJK 4/2024 sesuai untuk pelaporan aktivitas menjaminkan saham perusahaan terbuka (dari berita sekunder; teks belum dibaca). Rujukan itu sudah benar di baris Pelaporan, dan bukan rujukan kustodian. SEOJK 10/2025 belum ditemukan dan perlu dicek.
Status `verified` tetap belum sampai alasan ini tertutup.

## Verifikasi (2026-11-06): belum
POJK 4/2024 sudah dikonfirmasi sebagai pelaporan aktivitas menjaminkan saham perusahaan terbuka. SEOJK 10/2025 belum ditemukan. Keputusan direksi KSEI KEP-0042/DIR/KSEI/1225 belum dibaca.
Status `verified` tetap belum sampai alasan ini tertutup.

## Verifikasi (2026-11-06): pembaruan
Pembaruan (2026-11-06): SEOJK 10/SEOJK.04/2025 ada (turunan POJK 4/2024, pelaporan menjaminkan saham). Tanggal berlaku tidak konsisten antar sumber: halaman OJK 5 Juni 2025, FAQ enam bulan setelah penetapan (sekitar 5 Desember 2025). Perlu dicek di JDIH OJK.

## Verifikasi (2026-11-06): pembaruan lanjutan
Pembaruan lanjutan (2026-11-06): SEOJK 10/SEOJK.04/2025 (laporan kepemilikan dan aktivitas menjaminkan saham) ditetapkan 5 Juni 2025 dan mulai berlaku enam bulan sejak penetapan (sekitar 5 Desember 2025) menurut FAQ OJK, dibaca dari PDF. Tanggal 6/5/2025 di halaman OJK kemungkinan format bulan/hari/tahun dan merujuk penetapan. POJK 4/2024 sesuai. Tetap belum: JDIH OJK dan keputusan direksi KSEI belum dibaca.

## Verifikasi (2026-11-06): pembaruan lanjutan (2)
Pembaruan (2026-11-06): SEOJK 10/SEOJK.04/2025 kini didukung dari halaman OJK (https://ojk.go.id/id/regulasi/Pages/SEOJK-10-SEOJK04-2025-Penyampaian-Laporan-Kepemilikan-Laporan-Aktivitas-Menjaminkan-Saham-Perusahaan-Terbuka.aspx): catatannya menyebut ditetapkan 5 Juni 2025 dan mulai berlaku enam bulan sejak penetapan, dengan dasar POJK 4/2024. Kolom "Tanggal Berlaku 6/5/2025" di halaman itu ambigu. Halaman tidak menyebut status berlaku atau dicabut.

Pembaruan (2026-11-06): KEP-0042/DIR/KSEI/1225 (https://web.ksei.co.id/files/KEP-0042-DIR-KSEI-1225_-_Pemberlakuan_AKSes_Sarana_Laporan_Kepemilikan_dan_Menjaminkan_Saham.pdf) belum terbaca. Berkas PDF-nya terkompresi dan ekstraksi hanya menghasilkan metadata (dibuat dan diubah 5 Desember 2025) serta tautan ke berkas panduan ZIP. Tanggal pemberlakuan, subjek wajib lapor, dan ambang tetap belum terverifikasi dari teks keputusan.

Pembaruan (2026-11-06): tetap belum terverifikasi: prosedur pembekuan dan pencabutan yang berlaku kini (dokumen 2012 dan 2018 belum dipastikan), perlakuan hak ekonomis, peraturan SRE terbaru selain I-C, dan isi SE-0007 serta SE-0002 (hanya judul). Status tetap belum; frontmatter tidak diubah.

## Verifikasi (2026-11-06): pembaruan lanjutan (3)

Pembaruan (2026-11-06): KEP-0042/DIR/KSEI/1225 sekarang terbaca. Sebelumnya hanya metadata. Teks diekstrak secara lokal dari PDF yang dikembalikan alat pengambil halaman. Keputusan ditetapkan di Jakarta pada 5 Desember 2025 dan berlaku efektif sejak tanggal ditetapkan. Diktum 1 memberlakukan AKSes sebagai sarana laporan bagi pihak yang wajib melapor kepemilikan saham dan bagi pemegang saham yang menjaminkan saham, sebagaimana diatur Pasal 2 dan Pasal 6 POJK 4/2024. Diktum 3 menyatakan pelaporan aktivitas menjaminkan tidak dapat dilakukan melalui kuasa. KSEI ditunjuk OJK sebagai Penyedia Sistem Pelaporan Secara Elektronik berdasarkan butir III angka 1 SEOJK 10/2025.

Pembaruan (2026-11-06): ambang pelaporan tidak tercantum dalam keputusan itu. Subjek dan ambang masih dirujuk ke POJK 4/2024, yang belum dibaca. Baris "Pelaporan" kini terverifikasi untuk tanggal dan dasar keputusan, tetapi belum untuk ambang.

Pembaruan (2026-11-06): teks SEOJK 10/2025 belum dibaca pada pembaruan ini. Ketentuan berlakunya tetap mengacu pada catatan sebelumnya dan halaman OJK.

Pembaruan (2026-11-06): tetap belum terverifikasi dan tidak diperiksa ulang pada pembaruan ini: prosedur pembekuan dan pencabutan yang berlaku kini, perlakuan hak ekonomis, peraturan SRE selain I-C, isi SE-0007 dan SE-0002, dan "Sistem Administrasi Agunan Efek". Status tetap belum; frontmatter tidak diubah.

Sumber (dibaca langsung):
- https://web.ksei.co.id/files/KEP-0042-DIR-KSEI-1225_-_Pemberlakuan_AKSes_Sarana_Laporan_Kepemilikan_dan_Menjaminkan_Saham.pdf

## Status (2026-11-06)
Dilewati atas permintaan pemilik. Tetap `verified: belum` dan tidak dihapus: catatan ini masih dirujuk hub Pasar modal dan sejumlah catatan lain (payment, backend, OMS, valuasi), jadi penghapusan akan memutus tautan. Penghapusan hanya dilakukan setelah pemilik mengonfirmasi secara eksplisit.
