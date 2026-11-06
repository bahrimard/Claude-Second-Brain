---
node_id: met-dm-kepatuhan-privasi-etika
node_para: resource
title: Digital marketing - kepatuhan, privasi, dan etika (penunjuk ke regulasi)
type: method
status: draf
source: asumsi
updated: 2026-11-03
verified: belum
summary: Pertanyaan kepatuhan untuk marketing: persetujuan, cookie dan pelacakan, pesan pemasaran, klaim iklan, produk keuangan, influencer, dan platform. Hanya penunjuk ke catatan regulasi, bukan sumber hukum.
part_of: [Digital marketing]
relates: [Ringkasan kewajiban PDP ITE dan PSTE untuk perancang sistem keuangan, UU ITE - UU 11 2008 diubah UU 19 2016 dan UU 1 2024, POJK 22 Tahun 2023 pelindungan konsumen dan masyarakat di sektor jasa keuangan, POJK 21 Tahun 2023 tentang Layanan Digital oleh Bank Umum, Privacy by design RoPA dan DPIA, Tata kelola data berbasis DAMA-DMBOK, Pemetaan regulasi ke standar dan metode, Digital marketing - analitik pelacakan dan atribusi, Digital marketing - email pesan CRM dan marketing automation, UI untuk produk keuangan dan data pribadi (penunjuk ke regulasi)]
---
## Inti
- **Catatan ini penunjuk, bukan sumber hukum.** Jangan mengutip pasal atau kewajiban darinya; baca catatan regulasi dan sebut statusnya.
- **Status draf dan sumber asumsi**: pemetaan belum dikonfirmasi pemilik atau ahli hukum.
- **Tentukan regulasi yang berlaku** (sektor, produk, lisensi, wilayah) lewat [[Pemetaan regulasi ke standar dan metode]] sebelum merancang kampanye.
- **Data pribadi adalah bahan bakar marketing dan risiko terbesarnya**: minimisasi, tujuan jelas, persetujuan sah, keamanan ([[Privacy by design RoPA dan DPIA]], [[Backend - keamanan data - klasifikasi enkripsi kunci dan siklus hidup]]).
- **Prinsip aman**: jujur, tidak menyesatkan, izin dulu, mudah berhenti, klaim terbukti, risiko dan biaya jelas, pengungkapan kemitraan.
- **Kebijakan platform** (iklan, pesan, toko aplikasi) adalah lapis tambahan yang berubah cepat; cek dokumentasi resmi.

## Detail
### Aktivitas marketing lawan pertanyaan kepatuhan
| Aktivitas | Pertanyaan yang diajukan | Baca |
|---|---|---|
| Mengumpulkan data (form, lead magnet, aplikasi) | Apa tujuan, dasar pemrosesan, data minimum, berapa lama disimpan, siapa penerimanya | [[Ringkasan kewajiban PDP ITE dan PSTE untuk perancang sistem keuangan]], [[Privacy by design RoPA dan DPIA]] |
| Persetujuan pemasaran | Apakah persetujuan eksplisit, terpisah dari syarat lain, dapat ditarik semudah diberikan, bukti tersimpan | [[Ringkasan kewajiban PDP ITE dan PSTE untuk perancang sistem keuangan]] |
| Cookie, pixel, SDK, retargeting | Apa yang dilacak, siapa pihak ketiganya, apa dasar dan persetujuannya, apa yang terjadi jika ditolak | [[Ringkasan kewajiban PDP ITE dan PSTE untuk perancang sistem keuangan]], [[Digital marketing - analitik pelacakan dan atribusi]] |
| Email, SMS, WhatsApp pemasaran | Apakah ada izin, cara berhenti, pengiriman ke daftar belian, jam kirim, identitas pengirim | [[Ringkasan kewajiban PDP ITE dan PSTE untuk perancang sistem keuangan]], [[Digital marketing - email pesan CRM dan marketing automation]] |
| Transfer data ke platform iklan dan alat luar negeri | Apakah ada transfer lintas negara, perjanjian pemrosesan, dasar sahnya | [[Ringkasan kewajiban PDP ITE dan PSTE untuk perancang sistem keuangan]] |
| Klaim dan konten iklan | Apakah klaim benar, dapat dibuktikan, tidak menyesatkan; bagaimana ketentuan informasi elektronik | [[UU ITE - UU 11 2008 diubah UU 19 2016 dan UU 1 2024]] |
| Promosi produk keuangan (bank, kredit, investasi, pembayaran) | Informasi apa yang wajib disampaikan, bahasa dan bentuk, penyajian risiko dan biaya, larangan klaim tertentu | [[POJK 22 Tahun 2023 pelindungan konsumen dan masyarakat di sektor jasa keuangan]], regulasi sektor lewat [[Pemetaan regulasi ke standar dan metode]] |
| Layanan digital keuangan (pembukaan akun daring) | Persyaratan layanan digital dan keamanannya | [[POJK 21 Tahun 2023 tentang Layanan Digital oleh Bank Umum]] |
| Influencer dan afiliasi | Pengungkapan kemitraan, tanggung jawab atas klaim | [[Digital marketing - influencer affiliate kemitraan dan ASO]], aturan platform dan hukum yang berlaku |
| Penargetan audiens | Apakah memakai data sensitif atau kelompok rentan; kebijakan platform tentang atribut sensitif | [[Ringkasan kewajiban PDP ITE dan PSTE untuk perancang sistem keuangan]], kebijakan platform |
| Pengaduan dan respons pelanggan | Kanal, waktu, dan pencatatan pengaduan | [[POJK 22 Tahun 2023 pelindungan konsumen dan masyarakat di sektor jasa keuangan]] |

### Pola desain dan praktik yang menurunkan risiko
| Pola | Praktik |
|---|---|
| Persetujuan bermakna | Kotak tidak tercentang bawaan, satu tujuan satu persetujuan, bahasa sederhana, jejak bukti (versi teks, waktu, kanal), kanal tarik kembali mudah |
| Pelacakan hormat | Spanduk persetujuan yang setara untuk setuju dan tolak, pelacakan non-esensial menunggu persetujuan, tag mengikuti pilihan |
| Minimisasi | Tidak meminta data yang tak dipakai; tidak menyimpan lebih lama dari perlu |
| Transparansi | Kebijakan privasi mudah dibaca; jelaskan penggunaan data untuk iklan |
| Klaim jujur | Setiap klaim angka dan manfaat punya bukti tersimpan; testimoni asli; penafian terbaca |
| Biaya dan risiko jelas | Total biaya dan syarat utama terlihat sebelum keputusan; risiko dinyatakan seimbang dengan manfaat |
| Mudah berhenti | Berhenti berlangganan dan batal sederhana dan setara dengan saat daftar |
| Tinjauan sebelum terbit | Peninjau kepatuhan atau hukum untuk materi produk keuangan atau klaim sensitif |
| Pengungkapan | Penanda jelas untuk konten berbayar, afiliasi, dan kemitraan |
| Respons insiden | Rencana bila data bocor atau iklan menimbulkan pengaduan ([[Backend - keamanan data - klasifikasi enkripsi kunci dan siklus hidup]]) |

### Cara memakai catatan ini
1. Tentukan produk, lisensi, wilayah, dan data yang disentuh; cari regulasi yang berlaku lewat [[Pemetaan regulasi ke standar dan metode]].
2. Untuk tiap aktivitas di tabel, baca catatan regulasi yang ditunjuk, cek `verified` dan statusnya.
3. Bila catatan belum ada atau `verified: belum`, nyatakan kewajibannya **belum terkonfirmasi** dan minta verifikasi ahli hukum atau kepatuhan sebelum kampanye berjalan.
4. Catat keputusan yang dipengaruhi regulasi sebagai ADR berstatus usulan; pemilik yang menyetujui (H10).
5. Simpan bukti: persetujuan, versi materi yang tayang, bukti klaim, dan hasil tinjauan.

### Etika di luar kewajiban hukum
Hormati otonomi pengguna; jangan mengeksploitasi kerentanan (utang, ketakutan, kelompok rentan); hindari penargetan yang diskriminatif; jangan memalsukan ulasan, pengikut, atau urgensi; transparan soal penggunaan data dan kecerdasan buatan dalam konten (penandaan konten buatan bila relevan). Merek yang dipercaya adalah aset jangka panjang; konversi jangka pendek yang merusaknya tidak sepadan.

**Kapan jangan**: jangan menyimpulkan bahwa kampanye "sudah patuh" dari catatan ini. Kepatuhan ditentukan pemilik bersama tim hukum dan kepatuhan, berdasarkan regulasi dan kebijakan platform yang berlaku saat itu.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| Penanda jelas untuk konten berbayar, afiliasi, dan kemitraan di platform | cocok (YouTube: opsi "paid promotion"; Meta: label paid partnership) | https://support.google.com/youtube/answer/154235 ; https://www.facebook.com/business/help/1396602470441939 |
| Kebijakan platform (iklan, pesan, toko aplikasi) menambah lapis aturan untuk produk keuangan | cocok untuk Google Ads (verifikasi layanan keuangan di sebagian lokasi, pengungkapan biaya dan alamat; Indonesia tidak disebut di halaman itu) | https://support.google.com/adspolicy/answer/2464998 |
| Kebijakan Meta, TikTok, dan toko aplikasi untuk produk keuangan dan penargetan atribut sensitif | tak terverifikasi | - |
| Pemetaan aktivitas ke kewajiban hukum Indonesia | di luar cakupan verifikasi (catatan hanya penunjuk) | - |

## Verifikasi (2026-11-05): belum
Bergantung pada catatan POJK 21/2023, POJK 22/2023, dan UU ITE yang status verifikasinya perlu dicek. Klaim platform Google Ads dan TikTok juga belum dibaca langsung.
Status `verified` tetap belum sampai alasan ini tertutup.

## Verifikasi (2026-11-06): pembaruan lanjutan
Pembaruan (2026-11-06): kebijakan Meta dan TikTok untuk produk keuangan kini cocok dengan halaman resmi masing-masing (lihat catatan iklan berbayar). Meta membatasi penargetan audiens untuk kategori produk keuangan (dokumentasi Marketing API). Kebijakan toko aplikasi belum dicek. Tetap belum.

Pembaruan (2026-11-06): hasil pemeriksaan langsung ke halaman resmi.
- Meta, iklan kredit, pinjaman, dan asuransi (https://transparency.meta.com/policies/ad-standards/restricted-goods-services/financial-services): usia 18 tahun ke atas; dilarang meminta informasi pribadi atau keuangan tertentu; wajib verifikasi identitas dan, bila diminta, izin regulator; pinjaman harian dan pinjaman jangka pendek 90 hari atau kurang dilarang. Halaman ini tidak menyebut Indonesia.
- Meta, pembatasan penargetan kategori produk keuangan (https://developers.facebook.com/docs/marketing-api/audiences/special-ad-category): batasan audiens berlaku dan rentang usia umumnya 18 sampai 65+.
- TikTok (https://ads.tiktok.com/help/article/tiktok-ads-policy-financial-services, diperbarui September 2026): produk keuangan dibatasi, bukan dilarang total. Untuk Indonesia, iklan perbankan dan kredit konsumen hanya jika pengiklan terdaftar di Bank Indonesia atau OJK.
- Google (https://support.google.com/adspolicy/answer/15332527): verifikasi wajib untuk semua format iklan layanan keuangan di Indonesia. Ini mengoreksi jejak 2026-11-03: halaman 2464998 yang dirujuk memang tidak menyebut Indonesia, tetapi halaman verifikasi 15332527 menyebutnya.
- YouTube (https://support.google.com/youtube/answer/154235): opsi konten berbayar menambahkan label pengungkapan di awal video.
- Meta, label kemitraan berbayar: belum terkonfirmasi. Halaman https://www.facebook.com/business/help/1396602470441939 hanya terbaca judulnya ("Kebijakan Konten Bermerek"), isinya tidak terambil.
- Belum dicek: kebijakan toko aplikasi, serta catatan regulasi (POJK, UU ITE) yang menjadi penunjuk. Tetap belum.

## Verifikasi (2026-11-06): pembaruan lanjutan (3)
Pembaruan (2026-11-06): status tetap belum. Diperiksa hari ini: halaman kebijakan layanan keuangan Google Ads (support.google.com/adspolicy/answer/15332527) menyatakan verifikasi wajib untuk semua format dan aset iklan di bagian Indonesia, sehingga klaim itu cocok. Label kemitraan berbayar Meta belum terkonfirmasi: halaman bantuan facebook.com/business/help/1396602470441939 dan halaman help.instagram.com hanya terbaca judulnya, dan pencarian hanya menemukan panduan pihak ketiga. Kebijakan toko aplikasi belum dicek. Rujukan regulasi (POJK, UU ITE) bergantung pada catatan lain dan tidak diperiksa di sini.

## Status (2026-11-06)
Dilewati atas permintaan pemilik. Tetap `verified: belum` dan tidak dihapus: catatan ini masih dirujuk 10 catatan lain, jadi belum ada dasar penghapusan (aturan H24 mensyaratkan tidak ada keterkaitan sama sekali). Penghapusan hanya dilakukan setelah pemilik mengonfirmasi secara eksplisit.
