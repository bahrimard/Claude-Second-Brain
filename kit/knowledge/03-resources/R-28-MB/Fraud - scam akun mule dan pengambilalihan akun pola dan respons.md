---
node_id: met-fka-fraud-scam-mule-ato
node_para: resource
title: Fraud - scam, akun mule, dan pengambilalihan akun: pola dan respons
type: method
status: aktif
source: rekomendasi
updated: 2026-11-04
verified: belum
summary: Sisi operasi scam (penipuan yang diotorisasi korban), akun penampung, dan pengambilalihan akun: pola tingkat publikasi otoritas, respons hold-telusur-komunikasi-pemulihan, IASC, dan ukuran keberhasilan.
part_of: [Fraud KYC dan AML operasi]
relates: [Payment - kontrol fraud risiko dan limit transaksi, Payment - sengketa refund reversal dan chargeback, Payment - rekonsiliasi tiga arah dan penyelesaian (settlement), PBI 6 2026 pelindungan konsumen Bank Indonesia, Regulasi Bank Indonesia untuk PJP, Regulasi perbankan OJK, Rahasia bank - UU Perbankan dan POJK 44 Tahun 2024, Matriks kewajiban lintas regulasi BI OJK PDP, Fraud - strategi anti fraud dan kerangka regulasi, AML - penanganan alert investigasi dan pelaporan transaksi mencurigakan, AML - pemantauan transaksi dan penyaringan sanksi DTTOT, KYC - onboarding CDD EDD dan pemilik manfaat, Fraud dan AML - tata kelola program KPI dan pengujian, Fraud dan AML - desain sistem dan data, Fraud KYC dan AML operasi]
---
## Inti
- **Memperdalam sisi operasi**; tabel jenis fraud di [[Payment - kontrol fraud risiko dan limit transaksi]].
- **Scam (diotorisasi korban)** sulit dicegah autentikasi; pertahanan lewat sinyal konteks, jeda, dan respons cepat.
- **Akun penampung (mule)** titik tersempit rantai dana: pantau akun baru atau tidur yang mendadak aktif.
- **Respons berurutan**: tahan, telusuri, blokir bila berwenang, komunikasi, lapor, pemulihan, umpan balik.
- **Kanal resmi: IASC** (OJK, Satgas PASTI, industri); lapor hanya lewat situs resmi. Pengembalian sisa dana butuh laporan polisi.
- **Ukuran**: waktu respons, rasio blokir, dana terselamatkan, false positive, SLA pengaduan 20 hari kerja (PADG 32/2026).
- **Status belum terverifikasi**; dasar hukum blokir sepihak **belum terverifikasi**.

## Detail
### Pola dan sinyal operasi
Hanya pola tingkat publikasi otoritas; tidak ada panduan melakukan atau menghindari kontrol.
| Pola | Cara tampak di operasi | Sinyal yang dapat dipantau | Respons dasar |
|---|---|---|---|
| Scam: impersonation (berpura-pura petugas atau lembaga resmi) | Korban mentransfer sendiri atas arahan penelepon atau pesan | Transfer besar ke penerima baru setelah korban menelepon lama; transaksi di luar kebiasaan | Peringatan kontekstual, jeda dan konfirmasi, hold bila sinyal kuat |
| Scam: investasi atau tugas berkomisi, penipuan transaksi daring | Setoran berulang ke rekening berbeda | Setoran bertahap ke penerima yang berganti-ganti | Peringatan, pemantauan penerima, pelaporan ke IASC |
| Scam berbasis AI (suara tiruan, video deepfake yang menyerupai kenalan) | Korban percaya permintaan dari orang dikenal | Permintaan uang mendadak dan urgen | Imbauan verifikasi lewat saluran lain (imbauan OJK) |
| Penyalahgunaan data pribadi dan ancaman (terkait pinjaman ilegal) | Korban ditekan membayar atau mengembalikan dana | Pembayaran ke rekening perorangan setelah pencairan tak diminta | Edukasi, jalur pelaporan aktivitas ilegal |
| Akun penampung (mule) | Dana masuk dari banyak korban, diteruskan cepat | Akun baru, atau lama tidak aktif lalu mendadak ramai; kecocokan perangkat atau identitas antar akun | Hold, EDD, penutupan, berbagi daftar rekening lewat IASC |
| Pengambilalihan akun | Pihak lain memakai kredensial atau nomor korban | Perangkat baru, pergantian data kontak sebelum transaksi, penggantian nomor telepon | Tahan transaksi sensitif, verifikasi ulang, pemulihan akun |
| SIM swap, vishing, phishing (sarana) | Pelaku mendapatkan OTP atau kredensial | Penggantian kartu SIM bersamaan dengan login baru; permintaan OTP | Jangan jadikan SMS OTP satu-satunya faktor; edukasi: jangan beri OTP, PIN, kata sandi |

Pola-pola di atas disarikan dari imbauan Satgas PASTI dan OJK (lihat jejak); sinyal dan respons bersifat praktik umum.

### Akun penampung dan rantai dana
- **Rantai dana**: korban, akun penampung tingkat pertama, pemindahan ke akun lain (sering bertingkat), penarikan atau pemindahan ke aset lain. Tujuan operasi: memotong rantai sedekat mungkin dengan korban dan memetakan jaringan.
- OJK, Komdigi, dan perbankan (14 Juli 2026) menyoroti bahwa pemutusan situs penipuan atau judi online harus disertai pemutusan rekening penampung yang menjadi jalur perputaran dana.
- PPATK pada 15 Mei 2025 menghentikan sementara transaksi pada rekening dorman karena analisisnya menemukan lebih dari 150 ribu rekening nominee di antara lebih dari satu juta rekening, diperoleh lewat jual beli rekening, peretasan, atau cara melawan hukum lain; PPATK menyebut dana nasabah tetap utuh dan nasabah diminta menghubungi bank untuk verifikasi. Pelajaran operasi: rekening tidur adalah risiko pengambilalihan dan penampungan; kendalikan reaktivasi (verifikasi ulang) dan pantau lonjakan tiba-tiba.
- **Di sisi onboarding dan lifecycle** (rujuk [[KYC - onboarding CDD EDD dan pemilik manfaat]]): verifikasi yang kuat, deteksi kesamaan perangkat dan data antar akun, pembatasan akun baru, tinjauan akun yang berpindah tangan. Di sisi pemantauan: graf relasi dan velocity masuk-keluar ([[AML - pemantauan transaksi dan penyaringan sanksi DTTOT]]).
- Keputusan menutup akun penampung dan melaporkan transaksi mencurigakan mengikuti [[AML - penanganan alert investigasi dan pelaporan transaksi mencurigakan]] (termasuk anti tipping-off).

### Respons operasional
| Langkah | Isi | Catatan |
|---|---|---|
| 1. Terima laporan | Dari nasabah, kanal pengaduan, IASC, atau sistem deteksi | Catat waktu terima; mulai jam SLA internal |
| 2. Triase dan hold | Tahan dana yang masih di sistem; tunda transaksi lanjutan bila ada mekanisme | Hold pada pelaksanaan transaksi di BI-FAST: peserta pengirim dapat menunda transaksi berikutnya dan peserta penerima dapat menunda penerusan dana ke nasabah setelah ada alert (halaman BI untuk PADG 1/2025) |
| 3. Telusuri | Ikuti dana lintas rekening dan penyelenggara; minta penyelenggara lain menahan | Penelusuran dan tindakan atas rekening terindikasi fraud wajib dalam respons awal (halaman BI untuk PADG 32/2026) |
| 4. Blokir atau pembekuan sementara | Atas rekening penampung, sesuai dasar yang dimiliki: kebijakan dan perjanjian, permintaan koordinasi IASC, atau permintaan resmi otoritas | Dasar hukum untuk blokir sepihak oleh penyelenggara tidak terverifikasi di catatan ini; baca ketentuan sektor dan konsultasi legal. Nasabah yang akunnya diblokir keliru butuh jalur keberatan cepat |
| 5. Komunikasi ke korban | Jelas, empatik, tanpa menyalahkan; jelaskan langkah, yang diperlukan korban (bukti, laporan polisi), dan jangka waktu | Jangan meminta OTP, PIN, kata sandi; arahkan ke kanal resmi saja |
| 6. Lapor dan koordinasi | IASC; laporan polisi (diperlukan untuk pengembalian sisa dana); penyelenggara lain; laporan ke regulator bila diwajibkan | Lihat bagian kolaborasi |
| 7. Pemulihan dana | Kembalikan sisa dana korban yang berhasil diblokir lewat jalur resmi | Pencatatan jurnal pembalik di ledger dan rekonsiliasi: [[Payment - sengketa refund reversal dan chargeback]], [[Payment - rekonsiliasi tiga arah dan penyelesaian (settlement)]] |
| 8. Umpan balik | Perbarui aturan, daftar, edukasi; analisis akar penyebab | Ukur dampak ke nasabah sah |

**Pengambilalihan akun**: sebagai tambahan, kunci akun dan sesi aktif, batalkan perangkat tepercaya, reset kredensial melalui verifikasi kuat, tinjau transaksi dan perubahan data sejak kompromi, dan pulihkan akses; komunikasikan ke nasabah tanpa membocorkan detail kontrol deteksi.

### Kolaborasi dan kanal di Indonesia
| Kanal atau mekanisme | Fakta yang terbaca di sumber resmi |
|---|---|
| IASC | Forum koordinasi OJK, anggota Satgas PASTI, dan industri jasa keuangan untuk menangani scam di sektor keuangan; soft launching 22 November 2024 (79 bank bergabung saat itu); mekanisme yang disebut: penundaan transaksi dan pemblokiran rekening, identifikasi pihak terlibat, upaya pengembalian sisa dana, penindakan hukum |
| Cara lapor korban | situs iasc.ojk.go.id dengan melampirkan data dan bukti, atau lapor ke penyedia jasa keuangan yang dipakai lalu dikoordinasikan melalui IASC; informasi lain lewat Kontak OJK 157 |
| Peringatan | OJK (28 Maret 2025) menyatakan laporan IASC hanya melalui situs resmi dan memperingatkan situs tiruan; alamat email kontak berbeda antar halaman OJK (iasc@ojk.go.id dan konsumen@ojk.go.id), periksa yang terbaru |
| Polri | PKS OJK dan Bareskrim Polri (14 Januari 2026) memungkinkan laporan polisi lewat sistem IASC; laporan polisi diperlukan untuk pengembalian sisa dana korban oleh pelaku usaha jasa keuangan |
| Aktivitas keuangan ilegal | Dilaporkan ke sipasti.ojk.go.id, bukan IASC |
| BI-FAST (PADG 1/2025, halaman BI) | Proactive risk manager mendeteksi anomali; penyelenggara dapat mengirim alert atau menolak penerusan CTR; peserta wajib punya fraud detection system minimal pada level akun dan transaksi dan melaporkan hasil bila alert terbukti fraud |
| PADG 32/2026 (halaman BI) | Penyelenggara wajib memantau dan menangani transaksi terindikasi fraud, melakukan penelusuran dan tindakan atas rekening terindikasi fraud, dan memanfaatkan data pada sistem sharing data |

Pembagian peran dan batas pengungkapan data antar institusi memerlukan dasar yang jelas: [[Rahasia bank - UU Perbankan dan POJK 44 Tahun 2024]] dan [[Matriks kewajiban lintas regulasi BI OJK PDP]]. Strategi anti fraud dan kerangka regulasinya: [[Fraud - strategi anti fraud dan kerangka regulasi]].

### Kewajiban pelaporan dan pengaduan
- **Pengaduan konsumen (BI)**: PADG 32/2026 menetapkan SLA 20 hari kerja untuk pengaduan akibat transaksi terindikasi fraud (hitungan mulai setelah persyaratan pengaduan dipenuhi; dapat diperpanjang bila membutuhkan pihak di luar kendali penyelenggara). Penyelenggara bertanggung jawab atas kerugian konsumen bila tidak menanggapi transaksi terindikasi fraud; dapat dibebaskan bila terbukti kesalahan konsumen (mis. mengungkapkan kode otentikasi), dan tanggung jawab dibagi bila kesalahan pada keduanya. Pasal tidak tercantum di halaman; baca lampirannya. Hubungan dengan [[PBI 6 2026 pelindungan konsumen Bank Indonesia]] kemungkinan sebagai peraturan pelaksana (asumsi).
- **Perbankan (OJK)**: pengaduan dan pelaporan fraud dibaca dari [[Regulasi perbankan OJK]]; rincian tidak diverifikasi di catatan ini.
- **Pelaporan TKM** bila ada indikasi pencucian uang dari hasil penipuan: [[AML - penanganan alert investigasi dan pelaporan transaksi mencurigakan]].
- Pelaporan insiden keamanan dan kebocoran data (bila pengambilalihan akun bersumber dari kebocoran) dibaca di [[Matriks kewajiban lintas regulasi BI OJK PDP]].

### Ukuran
| Ukuran | Definisi | Contoh data industri (OJK, bukan target) |
|---|---|---|
| Waktu respons | Dari laporan ke hold atau blokir pertama | Tidak ada angka resmi yang terbaca; tetapkan di kebijakan |
| Rasio blokir | Rekening diblokir dibagi dilaporkan | 31 Juli 2026: 607.210 dari 1.179.881 rekening (sekitar 51,5% hitungan sendiri) |
| Dana terselamatkan | Dana diblokir | Rp724,1 miliar sejak 22 November 2024 sampai 31 Juli 2026 |
| Dana dikembalikan | Dikembalikan ke korban | Rp204,3 miliar hingga 31 Juli 2026 (sekitar 28% dari dana diblokir, hitungan sendiri) |
| Tantangan yang disebut OJK | | Lonjakan pengaduan, keterlambatan pelaporan, kebutuhan pemblokiran lebih cepat, pelarian dana yang kompleks, optimalisasi pengembalian |
| False positive hold | Hold yang ternyata sah | Ukur sendiri; kaitkan ke pengaduan nasabah |
| Waktu penyelesaian pengaduan | Terhadap SLA | SLA 20 hari kerja untuk pengaduan akibat fraud menurut PADG 32/2026 |

Rumusan KPI lengkap dan pengujian program: [[Fraud dan AML - tata kelola program KPI dan pengujian]]; desain data dan sinyal: [[Fraud dan AML - desain sistem dan data]].

### Jejak verifikasi (2026-11-04)
| Klaim | Hasil | Sumber |
|---|---|---|
| IASC = forum koordinasi OJK, anggota Satgas PASTI, industri; soft launching; 79 bank; mekanisme tunda transaksi, blokir rekening, identifikasi, pengembalian sisa dana, penindakan | cocok | ojk.go.id/.../Tingkatkan-Pelindungan-Konsumen-Satgas-Pasti-Lakukan-Soft-Launching-IASC.aspx (versi PDF tak terbaca) |
| Kanal lapor: iasc.ojk.go.id, penyedia jasa keuangan, Kontak 157; email berbeda antar halaman | cocok | halaman soft launching; ojk.go.id/.../Waspada-Penipuan-Website-Mengatasnamakan-IASC.aspx |
| Peringatan situs tiruan IASC (28 Maret 2025); data per 23 Maret 2025 | cocok | halaman Waspada Penipuan Website |
| PKS OJK-Bareskrim 14 Januari 2026: laporan polisi lewat IASC; pengembalian sisa dana butuh laporan polisi | cocok | ojk.go.id/.../OJK-dan-Bareskrim-Polri-Sepakat-Perkuat-Kolaborasi... |
| Rp161 miliar dikembalikan ke 1.070 korban (bank 14), dana diblokir Rp436,88 miliar, 432.637 aduan (hingga 14 Januari 2026); tantangan | cocok | ojk.go.id/.../IASC-Berhasil-Kembalikan-Rp161-Miliar... (SP 15/GKPB/OJK/I/2026) |
| Per 31 Juli 2026: 637.055 laporan; 1.179.881 rekening dilaporkan; 607.210 diblokir; Rp724,1 miliar diblokir; Rp204,3 miliar dikembalikan; lima modus; imbauan simpan bukti dan jangan beri OTP, PIN, kata sandi | cocok | ojk.go.id/.../Satgas-PASTI-Terima-25-Ribu-Pengaduan... (31 Agustus 2026) |
| Komdigi: pemutusan situs harus disertai pemutusan rekening penampung; data IASC 14 Juli 2026 | cocok | ojk.go.id/.../OJK-Komdigi-dan-Perbankan-Sepakat... (SP 139/DKPU/OJK/VII/2026) |
| Modus penipuan AI: suara tiruan dan video deepfake; imbauan verifikasi lewat saluran lain | cocok | ojk.go.id/.../Satgas-PASTI-Imbau-Masyarakat-Waspadai-Penipuan-Menggunakan-AI.aspx |
| PPATK 15 Mei 2025: henti sementara transaksi rekening dorman; >150 ribu rekening nominee dari >1 juta; dana nasabah utuh; tidak menyebut dasar pasal atau lamanya | cocok | ppatk.go.id/siaran_pers/read/1499/... |
| Pencabutan blokir rekening dorman Agustus 2025 | tak terverifikasi (hanya cuplikan hasil pencarian) | ppatk.go.id |
| PADG 32/2026: pemantauan transaksi terindikasi fraud; penelusuran dan tindakan atas rekening; sharing data; SLA 20 hari kerja; tanggung jawab kerugian | cocok (ringkasan halaman BI; tanpa nomor pasal dan tanpa tanggal penetapan) | bi.go.id/id/publikasi/peraturan/Pages/PADG-322026.aspx |
| PADG 1/2025 (perubahan atas PADG 17/2023 menurut judul hasil pencarian): proactive risk manager, alert, penolakan CTR, tindak lanjut peserta, laporan bila fraud | cocok (ringkasan halaman BI; lampiran tak terbaca) | bi.go.id/id/publikasi/peraturan/Pages/PADG_012025.aspx |
| Dasar hukum blokir sepihak oleh penyelenggara; pengaduan dan pelaporan fraud OJK untuk bank; POJK 12/2024 dan Sipelaku | tak terverifikasi (tidak terbaca langsung; hanya cuplikan hasil pencarian atau tidak diperiksa) | - |
| Waktu respons resmi (jam) pemblokiran anggota IASC | tak terverifikasi (tidak tertulis di sumber yang terbaca) | - |
| Pola sinyal, respons berurutan, SIM swap dan vishing sebagai sarana, ukuran operasi | praktik umum, bukan klaim sumber | - |

Catatan ini rujukan metode, bukan nasihat hukum atau pernyataan kepatuhan.

## Verifikasi (2026-11-05): belum
POJK 12/2024 sudah ada, tetapi klausul dan rujukan 'Sipelaku' belum dicek. Catatan sendiri sudah menandai sebagian klaimnya tak terverifikasi.
Status `verified` tetap belum sampai alasan ini tertutup.

## Verifikasi (2026-11-06): pembaruan
Pembaruan: POJK 12/2024 sudah dikonfirmasi dari halaman OJK. Yang masih belum: klausul dan rujukan 'Sipelaku' belum dicek.

## Verifikasi (2026-11-06): pembaruan lanjutan
Pembaruan (2026-11-06): Sipelaku adalah Sistem Informasi Pelaku di Sektor Jasa Keuangan milik OJK, dasar POJK 28/2024 (PDF OJK). Isinya rekam jejak pelaku fraud dari laporan strategi anti fraud LJK; diluncurkan bersama Indonesia Anti-Scam Centre pada 11 Februari 2025 (pemberitaan). Istilah ini tidak ditemukan di PPATK maupun Komdigi. Klausul blokir sepihak belum dicek. Tetap belum.

Pembaruan (2026-11-06): nama dan dasar SIPELAKU didukung: judul resmi "Pengelolaan Informasi Rekam Jejak Pelaku melalui Sistem Informasi Pelaku" (abstrak OJK, https://ojk.go.id/id/regulasi/Pages/28-Tahun-2024-Pengelolaan-Informasi-Rekam-Jejak-Pelaku-Melalui-Sistem-Informasi-Pelaku.aspx). Tanggal ditetapkan 12 Desember 2024 dan diundangkan 17 Desember 2024 hanya dari ringkasan pencarian, belum dari naskah. Peluncuran SIPELAKU bersama IASC 11 Februari 2025 didukung https://infobanknews.com/cegah-fraud-di-industri-keuangan-ojk-luncurkan-pojk-sipelaku/ dan https://investasi.kontan.co.id/news/ojk-resmikan-indonesia-anti-scam-center-iasc-dan-sipelaku. Yang gagal diperiksa: PDF POJK 28/2024 dari ojk.go.id terkompresi dan tidak terbaca lewat WebFetch, sehingga klausul blokir sepihak dan pasal dasarnya belum terkonfirmasi. Waktu respons resmi IASC dan angka pencabutan blokir rekening dorman (Agustus 2025) juga belum terverifikasi. Tetap belum.

## Verifikasi (2026-11-06): pembaruan lanjutan (3)
Pembaruan (2026-11-06): halaman OJK POJK 28/2024 dibaca langsung (https://ojk.go.id/id/regulasi/Pages/28-Tahun-2024-Pengelolaan-Informasi-Rekam-Jejak-Pelaku-Melalui-Sistem-Informasi-Pelaku.aspx). Judul resmi, sektor perbankan, ditetapkan 12 Desember 2024, dan diundangkan 17 Desember 2024 terkonfirmasi dari halaman itu. PDF resmi dan salinan di peraturan.go.id terbaca hanya sebagai berkas terkompresi tanpa teks, sehingga klausul blokir sepihak dan nomor pasalnya belum dikonfirmasi. Pencarian khusus untuk klausul blokir POJK 28/2024 tidak menemukannya; hasilnya hanya aturan lain (mis. POJK 5/2024) dan tidak dipakai. Tetap belum.

## Verifikasi (2026-11-06): dokumen dari pengguna
Pembaruan (2026-11-06): berkas "peraturan-ojk-no-28-tahun-2024.pdf" yang diberikan pengguna dibaca utuh. POJK 28/2024 tentang Pengelolaan Informasi Rekam Jejak Pelaku melalui Sistem Informasi Pelaku di Sektor Jasa Keuangan ditetapkan di Jakarta pada 12 Desember 2024. Berlaku sejak tanggal diundangkan (Pasal 20). Teksnya tidak memuat kata "blokir", sehingga klausul blokir sepihak oleh penyelenggara tidak berasal dari POJK 28/2024. Dasar blokir sepihak tetap belum terverifikasi. Tetap belum.

## Status (2026-11-06)
Dilewati atas permintaan pemilik. Tetap `verified: belum` dan tidak dihapus: catatan ini masih dirujuk 4 catatan lain, jadi belum ada dasar penghapusan (aturan H24 mensyaratkan tidak ada keterkaitan sama sekali). Penghapusan hanya dilakukan setelah pemilik mengonfirmasi secara eksplisit.
