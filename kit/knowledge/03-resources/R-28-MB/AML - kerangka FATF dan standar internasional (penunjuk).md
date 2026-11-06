---
node_id: met-fka-fatf-kerangka
node_para: resource
title: AML - kerangka FATF dan standar internasional (penunjuk)
type: method
status: aktif
source: rekomendasi
updated: 2026-11-04
verified: belum
summary: Penunjuk ke Rekomendasi FATF yang relevan bagi operasi AML, revisi terbaru per 2026-11-04, posisi Indonesia (anggota sejak Oktober 2023, tindak lanjut MER), serta panduan Basel dan Wolfsberg.
part_of: [Fraud KYC dan AML operasi]
relates: [UU 8 Tahun 2010 pencegahan dan pemberantasan TPPU, POJK 8 Tahun 2023 program APU PPT dan PPPSPM di sektor jasa keuangan, PBI 10 2024 penerapan APU PPT dan PPPSPM, Matriks kewajiban lintas regulasi BI OJK PDP, Manajemen risiko berbasis ISO 31000, KYC - onboarding CDD EDD dan pemilik manfaat, AML - penilaian risiko dan pendekatan berbasis risiko, AML - pemantauan transaksi dan penyaringan sanksi DTTOT, AML - penanganan alert investigasi dan pelaporan transaksi mencurigakan, Fraud dan AML - tata kelola program KPI dan pengujian, Payment - kontrol fraud risiko dan limit transaksi]
---

# AML - kerangka FATF dan standar internasional (penunjuk)

Catatan ini penunjuk, bukan salinan standar. Teks Rekomendasi harus dibaca di sumber FATF; halaman FATF menolak pembacaan otomatis (HTTP 403) pada sesi ini, sehingga banyak butir di bawah bersandar pada ringkasan hasil pencarian atas halaman resmi dan ditandai demikian di jejak.

## Inti

- **40 Rekomendasi FATF** adalah dasar undang-undang dan aturan sektor Indonesia, bukan hukum domestik langsung.
- **Versi bergerak**: pembaruan terakhir yang terbaca R.6 (23 Juni 2026). Pakai dokumen terbaru, bukan versi 2012.
- **Inti bagi operasi**: R.1 berbasis risiko, R.10 CDD, R.12 PEP, R.16 transfer dana, R.20 pelaporan transaksi mencurigakan, R.24 dan R.25 pemilik manfaat, R.6 dan R.7 sanksi finansial.
- **Indonesia anggota penuh sejak Oktober 2023**; per Juni 2026 R.6 dinaikkan ke Compliant dalam tindak lanjut.
- **R.16 (Juni 2025)** menuntut kontrol kecocokan penerima, siap paling lambat 2030.
- **Aset virtual masih kesenjangan**: 83 persen yurisdiksi punya aturan travel rule, penegakannya tertinggal (Juli 2026).
- **Basel dan Wolfsberg** adalah panduan industri, bukan standar mengikat.

## Detail

### 1. Peran FATF dan cara membaca standar

FATF menerbitkan Rekomendasi, catatan interpretif, glosarium, panduan, dan laporan tipologi, serta menilai negara lewat evaluasi bersama. Urutan baca yang disarankan bagi perancang sistem: Rekomendasi dan catatan interpretifnya (mengikat secara standar), lalu panduan sektor (tidak mengikat), lalu laporan tipologi (konteks).

Pemetaan ke rezim Indonesia tidak diulang di sini; baca [[UU 8 Tahun 2010 pencegahan dan pemberantasan TPPU]], [[POJK 8 Tahun 2023 program APU PPT dan PPPSPM di sektor jasa keuangan]], dan [[PBI 10 2024 penerapan APU PPT dan PPPSPM]]. Pemetaan lintas rezim: [[Matriks kewajiban lintas regulasi BI OJK PDP]].

### 2. Rekomendasi yang relevan dan dampaknya pada sistem

| Rekomendasi | Pokok | Dampak operasional | Catatan terkait |
|---|---|---|---|
| R.1 dan catatan interpretif | Penilaian risiko dan pendekatan berbasis risiko; tindakan sederhana didorong pada risiko lebih rendah sejak pembaruan Februari 2025 | Intensitas kontrol mengikuti risiko dan harus terdokumentasi | [[AML - penilaian risiko dan pendekatan berbasis risiko]] |
| R.10 | CDD, termasuk atas nasabah yang sudah ada berdasarkan materialitas dan risiko | Alur onboarding, pengkinian berbasis risiko | [[KYC - onboarding CDD EDD dan pemilik manfaat]] |
| R.11 | Pencatatan data CDD dan transaksi, tidak bergantung tingkat risiko | Retensi dan kemampuan rekonstruksi | [[Fraud dan AML - tata kelola program KPI dan pengujian]] |
| R.12 | PEP: manajemen risiko, EDD pada hubungan berisiko lebih tinggi | Penyaringan PEP, persetujuan senior | [[KYC - onboarding CDD EDD dan pemilik manfaat]] |
| R.15 | Teknologi baru dan aset virtual (VA dan VASP) | Penilaian risiko produk baru; travel rule untuk VASP | bagian 5 di bawah |
| R.16 | Transparansi pembayaran dan transfer dana | Data pengirim dan penerima yang menyertai pesan pembayaran | bagian 4 di bawah; [[Payment - kontrol fraud risiko dan limit transaksi]] |
| R.20 | Pelaporan transaksi mencurigakan ke FIU, termasuk transaksi yang dicoba, tanpa ambang jumlah | Alur alert sampai pelaporan | [[AML - penanganan alert investigasi dan pelaporan transaksi mencurigakan]] |
| R.24 dan R.25 | Transparansi pemilik manfaat badan hukum dan pengaturan hukum | Ketersediaan data pemilik manfaat bagi CDD | [[KYC - onboarding CDD EDD dan pemilik manfaat]] |
| R.6 dan R.7 | Sanksi finansial terarah terkait terorisme dan proliferasi | Penyaringan dan pembekuan tanpa tunda | [[AML - pemantauan transaksi dan penyaringan sanksi DTTOT]] |

Jangka retensi pada R.11 tidak terbaca di sumber yang dapat dibuka; ikuti catatan regulasi Indonesia, bukan ingatan.

### 3. Pendekatan berbasis risiko dan arah pembaruan terbaru

Dua pembaruan memengaruhi rancangan program:

- **Februari 2025 (R.1, catatan interpretif R.10 dan R.15)**: istilah "commensurate" diganti "proportionate"; tindakan sederhana pada skenario berisiko lebih rendah kini "harus diizinkan dan didorong" (sebelumnya "dapat memutuskan mengizinkan"); pengawas harus memperhitungkan mitigasi yang sudah diterapkan lembaga; bisnis tanpa tatap muka dinilai berpotensi berisiko lebih tinggi hanya bila mitigasi tidak memadai. Dampak: program kepatuhan harus bisa menunjukkan proporsionalitas, bukan hanya penambahan kontrol.
- **Juni 2026 (R.6)**: standar mengharuskan negara mematuhi pengecualian kemanusiaan dalam resolusi DK PBB terkait (2664, 2761, dan 2615), agar akses layanan keuangan untuk bantuan kemanusiaan terjaga. Penyaringan sanksi perlu mengakomodasi pengecualian ini bila relevan; baca catatan DTTOT.

Panduan RBA sektor perbankan FATF (Oktober 2014) menyatakan penilaian risiko bank mempertimbangkan penilaian risiko nasional, disetujui manajemen senior, dan menjadi dasar kebijakan serta prosedur mitigasi. Metode rinci di [[AML - penilaian risiko dan pendekatan berbasis risiko]].

### 4. Wire transfer dan travel rule (R.16)

| Unsur | Isi menurut ringkasan sumber | Dampak rancangan |
|---|---|---|
| Waktu | Disetujui pleno Juni 2025; negara diharapkan siap menerapkan paling lambat akhir 2030 | Anggarkan perubahan format pesan dan data |
| Informasi | Informasi terstandar pengirim dan penerima (nama, alamat, tanggal lahir) untuk pembayaran lintas batas antar-individu di atas USD atau EUR 1.000; alamat penerima dikurangi menjadi negara dan kota | Pastikan bidang data tersedia dan diteruskan sepanjang rantai |
| Kontrol fraud dan galat | Verifikasi informasi rekening penerima; pencocokan dapat pra-validasi, pasca-validasi, atau pemantauan menyeluruh | Tambahkan pengecekan nama penerima pada alur transfer |
| Kartu | Pembelian barang atau jasa dengan kartu tetap dikecualikan dari R.16 penuh; penarikan tunai lintas batas masuk rezim terpisah yang fokus pada transparansi pemegang kartu | Bedakan jalur kartu |
| Panduan | Rancangan panduan implementasi dikonsultasikan publik pada 24 Juni 2026 (misalnya salah kirim dan dompet digital) | Pantau versi final |

Angka ambang dan rincian di atas berasal dari ringkasan hasil pencarian atas halaman FATF; baca naskah catatan interpretif sebelum menjadikannya spesifikasi. Penerapan di Indonesia untuk transfer dana bagi PJP non-bank: informasi pengirim dan penerima pada [[PBI 10 2024 penerapan APU PPT dan PPPSPM]].

### 5. Aset virtual

Pembaruan tertarget ketujuh (Juli 2026) atas penerapan standar aset virtual: 147 yurisdiksi disurvei (38 anggota FATF dan 109 anggota badan regional), 83 persen telah memiliki aturan travel rule (73 persen pada 2025), hampir separuh yang memiliki aturan belum melakukan tindakan pengawasan atau penegakan terkait travel rule, dan jawaban dilaporkan sendiri serta belum diverifikasi independen. Pada 21 Juli 2026 FATF menerbitkan laporan tertarget soal tantangan regulasi DeFi, dan pada 30 Oktober 2026 meluncurkan proses tinjauan tertarget untuk mempercepat penerapan standar aset virtual. Implikasi operasi (praktik umum): bila produk menyentuh aset virtual, nilai risiko produk baru lebih dulu; rancangan kontrol rinci di luar cakupan catatan ini.

### 6. Evaluasi bersama dan posisi Indonesia

| Butir | Status terbaca per 2026-11-04 | Keterangan |
|---|---|---|
| Pengamat FATF | Sejak Juni 2018 | Menurut ringkasan hasil pencarian atas halaman FATF |
| Laporan evaluasi bersama putaran ke-4 | Diadopsi pleno Februari 2023; kunjungan lapangan 17 Juli sampai 4 Agustus 2022 | Efektivitas: Substantial untuk IO1, IO2, IO6, IO9; Moderate untuk IO3, IO4, IO5, IO7, IO8, IO10, IO11 |
| Keanggotaan penuh | Diberikan pleno Oktober 2023, anggota ke-40; diumumkan Presiden pada 6 November 2023 | Setkab dibaca langsung; halaman FATF lewat ringkasan pencarian |
| Temuan prioritas | Pemulihan aset, pengawasan berbasis risiko, sanksi; juga NPO dan sanksi pendanaan proliferasi | Menurut ringkasan hasil pencarian atas laporan |
| Tindak lanjut Mei 2025 | R.7 dinaikkan dari Partially Compliant ke Largely Compliant (28 Mei 2025) | Pengumuman PPATK dibaca langsung |
| Laporan tindak lanjut diperkuat (enhanced) ke-3, Juni 2026 | R.6 dinaikkan ke Compliant; tersisa 3 Rekomendasi Partially Compliant (7 Compliant, 30 Largely Compliant) menurut ringkasan | Dokumen FATF tidak terbaca langsung; periksa tabel resmi |
| Evaluasi berikutnya | Persiapan untuk 2029 sampai 2030 menurut pemberitaan | Sumber sekunder |

Dampaknya bagi praktisi: area yang disorot penilai (pengawasan berbasis risiko, sanksi, pemilik manfaat, NPO, penyedia valuta asing dan remitansi) cenderung menjadi fokus pengawas domestik. Itu inferensi, bukan klaim sumber. Pemberitaan Juni 2026 menyebut polemik perubahan UU P2SK berpotensi memengaruhi penilaian keanggotaan; isi berita tidak terbaca (403), jadi tidak dijadikan fakta di sini.

### 7. Daftar yurisdiksi FATF

FATF memperbarui daftar "Jurisdictions under Increased Monitoring" dan seruan bertindak pada tiap pleno; isinya berubah. Rancang tabel risiko geografi sebagai data yang dapat diperbarui dengan tanggal berlaku, jangan ditanam di kode. Daftar terkini harus dibaca di situs FATF saat dipakai; catatan ini tidak menyalin daftar.

### 8. Basel dan Wolfsberg

| Sumber | Status | Kegunaan |
|---|---|---|
| BCBS, Sound management of risks related to ML/TF | Terbit 15 Januari 2014; dirilis ulang Februari 2016 dengan Annex 4 panduan pembukaan rekening; revisi annex bank koresponden Juni 2017; versi saat ini revisi kerja sama pengawasan 2 Juli 2020 | Menanamkan risiko ML/TF dalam manajemen risiko bank; bab AML/CFT dalam Basel Consolidated Framework (AFS10) bersandar pada dokumen Juli 2020 |
| Wolfsberg, Guidance on the Risk-Based Approach | Juni 2026, pembaruan atas dokumen 2006 | Variabel risiko nasabah, proporsionalitas, prioritisasi, fokus hasil |
| Wolfsberg, PEP Guidance | Tahun tidak tertera di halaman; memperbarui panduan 2003 dan FAQ 2008 | Pendekatan PEP berbasis risiko |
| Wolfsberg, publikasi lain | 2026: layanan perbankan kepada penyedia jasa pembayaran non-bank; 2025: penerbit stablecoin berbasis fiat dan pemantauan efektif aktivitas mencurigakan; 2024: peran dan tanggung jawab transparansi pembayaran | Konteks mitra pembayaran dan inovasi |

Manajemen risiko umum: [[Manajemen risiko berbasis ISO 31000]].

### Jejak verifikasi (2026-11-04)

| Klaim | Hasil | Sumber |
|---|---|---|
| Halaman Rekomendasi FATF diperbarui terakhir Juni 2026; R.6 direvisi 23 Juni 2026 untuk pengecualian kemanusiaan (UNSCR 2664, 2761, 2615) | cocok pada ringkasan WebSearch atas halaman FATF (fetch langsung 403) | fatf-gafi.org, update-recommendation-6-june-2026 |
| Revisi Februari 2025 R.1, catatan interpretif R.10 dan R.15; istilah proportionate; "should allow and encourage" tindakan sederhana | cocok pada ringkasan WebSearch atas halaman FATF | fatf-gafi.org, update-standards-promote-financial-conclusion-feb-2025 |
| Revisi R.16 disetujui Juni 2025, siap paling lambat akhir 2030; ambang 1.000, kontrol kecocokan, pengecualian kartu; konsultasi panduan 24 Juni 2026 | cocok pada ringkasan WebSearch atas halaman FATF; rincian ambang belum dibaca di naskah | fatf-gafi.org, update-Recommendation-16-payment-transparency-june-2025 |
| November 2023: perubahan R.4, 8, 30, 31, 38, 40; R.25 Februari 2023; R.24 Maret 2022 | cocok pada ringkasan WebSearch atas halaman FATF | fatf-gafi.org (halaman Recommendations dan pernyataan R.24) |
| Isi R.10, R.11, R.12, R.20 (pokok) | cocok pada ringkasan WebSearch atas dokumen FATF; jangka retensi R.11 tak terverifikasi | fatf-gafi.org, FATF Recommendations PDF |
| Pembaruan tertarget ke-7 aset virtual Juli 2026: 83 persen, 147 yurisdiksi, DeFi 21 Juli 2026, tinjauan tertarget 30 Oktober 2026 | cocok pada ringkasan WebSearch atas halaman FATF | fatf-gafi.org, targeted-updated-va-vasps-2026 |
| Panduan RBA sektor perbankan FATF Oktober 2014 | cocok pada ringkasan WebSearch atas dokumen FATF | fatf-gafi.org, Risk-Based-Approach-Banking-Sector |
| Indonesia anggota ke-40 FATF, diberikan secara aklamasi pada pleno Paris Oktober 2023, diumumkan 6 November 2023 | cocok | setkab.go.id/en/indonesia-becomes-full-member-of-fatf (dibaca langsung) |
| MER Indonesia diadopsi Februari 2023; kunjungan 17 Juli-4 Agustus 2022; peringkat efektivitas | cocok pada ringkasan WebSearch atas halaman FATF | fatf-gafi.org, MER-Indonesia-2023 |
| R.7 naik ke Largely Compliant, 28 Mei 2025 | cocok | ppatk.go.id, publikasi/read/259 (dibaca langsung) |
| Laporan tindak lanjut diperkuat ke-3 Juni 2026: R.6 menjadi Compliant; 7 C, 30 LC, 3 PC | tak terverifikasi penuh (dokumen FATF tidak terbaca; hanya ringkasan WebSearch dan pemberitaan) | fatf-gafi.org, indonesia-fur-2026 |
| Evaluasi berikutnya 2029-2030; polemik UU P2SK dan keanggotaan | tak terverifikasi (sumber sekunder; berita bisnis.com 403) | rri.co.id, bisnis.com |
| BCBS 2014, Februari 2016, Juni 2017 (superseded), Juli 2020 sebagai versi saat ini | cocok | bis.org/publ/bcbs275.htm dan bis.org/bcbs/publ/d405.htm (dibaca langsung) |
| Bab AFS10 Basel Consolidated Framework bersandar pada dokumen Juli 2020 | cocok (halaman memuat penanda draf konsultasi dan tanggal 1 Januari 2026; status terkini dicek ulang) | bis.org, basel-consolidated-guidelines/module/afs/10 |
| Wolfsberg RBA Juni 2026 dan PEP Guidance; daftar publikasi 2024-2026 | cocok | wolfsberg-group.org (dibaca langsung) |
| FATF menetapkan 40 Rekomendasi dan menilai penerapannya lewat evaluasi bersama (peran lembaga) | tak terverifikasi (halaman peran FATF tidak terbuka; evaluasi bersama Indonesia terbukti ada pada baris di atas) | fatf-gafi.org |
| Daftar yurisdiksi FATF berubah tiap pleno | praktik umum, bukan klaim sumber | - |
| Inferensi fokus pengawas domestik | praktik umum, bukan klaim sumber | - |

Rujukan metode, bukan nasihat hukum atau pernyataan kepatuhan.

## Verifikasi (2026-11-05): belum
Rekomendasi FATF, revisi 2026-11-04, Basel, dan Wolfsberg belum dicek ke sumber resminya. Bagian ISO 31000 dan regulasi sudah cocok.
Status `verified` tetap belum sampai alasan ini tertutup.

## Verifikasi (2026-11-06): pembaruan lanjutan
Pembaruan (2026-11-06): Basel: panduan AML/CFT 2014 sudah superseded (bis.org); revisi 2 Juli 2020 tentang kerja sama pengawas prudensial dan AML/CFT berstatus current. Wolfsberg: Principles for correspondent banking 2014 digantikan Financial Crime Principles for Correspondent Banking (28 Oktober 2022, menurut berita). Revisi FATF 2026 tetap belum: fatf-gafi.org menolak akses (403); ringkasan pencarian menyebut pleno Juni 2026 dan R.6, belum diverifikasi.

Pembaruan (2026-11-06): R.6 (pengecualian kemanusiaan, Juni 2026) didukung ringkasan sekunder: The Statesman (https://www.thestatesman.com/world/fatf-revises-terror-funding-sanctions-rules-brings-humanitarian-exemptions-into-focus-1503609219.html) dan Newswav/ANI 23 Juni 2026 (https://newswav.com/article/financial-action-task-force-updates-anti-terror-sanctions-to-protect-humani-A2606_c9M5jy). Ada konflik nomor resolusi: sumber menyebut UNSCR 2664 dan 2761, ANI menambah 2615. Angka 2615 belum terkonfirmasi. Pleno Paris 15 sampai 19 Juni 2026 dan konsultasi panduan R.16 didukung ringkasan yang sama (https://www.newkerala.com/news/a/financial-action-task-force-updates-anti-terror-sanctions-protect-891.htm). Yang belum: teks FATF (fatf-gafi.org) belum dibaca langsung, dan ambang serta kontrol R.16 belum dicek dari naskah. Tetap belum.

## Verifikasi (2026-11-06): pembaruan lanjutan (3)
Pembaruan (2026-11-06): fatf-gafi.org menjawab 403 pada halaman Rekomendasi dan pada halaman hasil pleno Juni 2026, yang ditemukan lewat pencarian (https://www.fatf-gafi.org/content/fatf-gafi/en/publications/Fatfgeneral/outcomes-fatf-plenary-june-2026.html). Kueri berbahasa Prancis hanya menemukan ringkasan media tentang pembaruan R.6 dan pengecualian kemanusiaan, tanpa teks standar. Resolusi 2664 dan 2761 disebut di beberapa ringkasan, tetapi angka 2615 tetap hanya dari sumber berita dan belum terkonfirmasi. Tidak ada teks R.6 atau R.16 yang terbaca langsung. Tetap belum.

## Verifikasi (2026-11-06): dokumen dari pengguna
Pembaruan (2026-11-06): berkas "FATF Recommendations 2012_updated June 2019.pdf" yang diberikan pengguna adalah teks versi Juni 2019, bukan edisi 2026. Dari teks itu, cocok: R.11 menyimpan catatan minimal lima tahun (bagian catatan rekaman); R.21 mengatur larangan membocorkan laporan (tipping-off); catatan interpretif pelaporan mencakup transaksi yang dicoba (attempted transactions); R.18 membahas pengendalian dan kelompok keuangan. Revisi 2025 dan 2026 (R.1, R.10, R.15, R.16, R.6, dan lainnya) tidak tercakup. Klaim revisi Juni 2026 tetap belum terverifikasi, karena fatf-gafi.org tetap tidak dapat diakses. Tetap belum.

## Status (2026-11-06)
Dilewati atas permintaan pemilik. Tetap `verified: belum` dan tidak dihapus: catatan ini masih dirujuk 3 catatan lain, jadi belum ada dasar penghapusan (aturan H24 mensyaratkan tidak ada keterkaitan sama sekali). Penghapusan hanya dilakukan setelah pemilik mengonfirmasi secara eksplisit.
