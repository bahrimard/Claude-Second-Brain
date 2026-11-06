---
node_id: met-uiux-produk-teregulasi
node_para: resource
title: UI untuk produk keuangan dan data pribadi (penunjuk ke regulasi)
type: method
status: draf
source: asumsi
updated: 2026-11-03
verified: 2026-11-05
summary: Pola UI yang menyentuh consent, transparansi biaya, risiko, dan pengaduan pada produk keuangan atau data pribadi. Hanya menunjuk catatan regulasi; kewajiban berpasal dibaca dari catatan itu, bukan dari sini.
part_of: [Frontend dan UI-UX]
relates: [Ringkasan kewajiban PDP ITE dan PSTE untuk perancang sistem keuangan, POJK 22 Tahun 2023 pelindungan konsumen dan masyarakat di sektor jasa keuangan, POJK 21 Tahun 2023 tentang Layanan Digital oleh Bank Umum, Privacy by design RoPA dan DPIA, UX - pola interaksi form state dan microcopy, Aksesibilitas - WCAG 2.2 untuk desain dan kode, Frontend - keamanan di sisi klien, Pemetaan regulasi ke standar dan metode]
---
## Inti
- **Catatan ini penunjuk, bukan sumber hukum.** Isinya pertanyaan desain dan tempat membaca kewajiban. Jangan mengutip pasal dari catatan ini; baca catatan regulasi yang `verified` berupa tanggal dan sebut statusnya.
- **Status draf dan sumber asumsi**: pemetaan elemen UI ke kewajiban belum dikonfirmasi pemilik atau ahli hukum. Tandai sebagai asumsi dalam jawaban.
- **Tentukan dulu regulasi mana yang berlaku** lewat [[Pemetaan regulasi ke standar dan metode]] sebelum merancang; produk dan lisensi berbeda menimbulkan kewajiban berbeda.
- **Prinsip desain yang aman di hampir semua kasus**: informasi material disajikan jelas, persetujuan eksplisit dan terpisah, risiko dan biaya tidak disembunyikan, jalur pengaduan mudah ditemukan, dan data pribadi diminta sekadar yang perlu.
- **Dark pattern dihindari.** Pada produk keuangan itu risiko kepatuhan dan reputasi, bukan sekadar masalah etika.

## Detail
### Elemen UI lawan pertanyaan regulasi
| Elemen UI | Pertanyaan yang diajukan sebelum merancang | Baca |
|---|---|---|
| Persetujuan pemrosesan data (consent) | Apa dasar pemrosesan, tujuan per persetujuan, apakah dapat ditarik semudah diberikan, apakah dipisah dari syarat lain | [[Ringkasan kewajiban PDP ITE dan PSTE untuk perancang sistem keuangan]], [[Privacy by design RoPA dan DPIA]] |
| Pengumpulan data (field form) | Apakah tiap field benar-benar perlu (minimisasi), apakah ada data khusus | [[Ringkasan kewajiban PDP ITE dan PSTE untuk perancang sistem keuangan]] |
| Informasi produk, biaya, bunga, risiko | Informasi apa yang wajib disampaikan sebelum pengguna memutuskan, dalam bahasa dan bentuk apa | [[POJK 22 Tahun 2023 pelindungan konsumen dan masyarakat di sektor jasa keuangan]] |
| Pengaduan dan bantuan | Di mana kanal pengaduan, bagaimana status ditampilkan | [[POJK 22 Tahun 2023 pelindungan konsumen dan masyarakat di sektor jasa keuangan]] |
| Layanan digital (pembukaan akun, pemantauan, keamanan) | Persyaratan layanan digital bank dan keamanannya | [[POJK 21 Tahun 2023 tentang Layanan Digital oleh Bank Umum]] |
| Notifikasi transaksi dan keamanan | Apa yang wajib diberitahukan dan lewat kanal apa | Catatan hub regulasi yang berlaku ([[Pemetaan regulasi ke standar dan metode]]) |
| Autentikasi dan aksi berisiko | Tingkat jaminan identitas yang dituntut | [[Frontend - keamanan di sisi klien]] dan hub regulasi yang berlaku |

### Pola desain yang menurunkan risiko
| Pola | Praktik |
|---|---|
| Consent yang bermakna | Kotak tidak tercentang bawaan, satu tujuan satu persetujuan, bahasa sederhana, tautan ke kebijakan, kanal tarik kembali mudah |
| Transparansi biaya | Total biaya dan komponennya tampil sebelum konfirmasi, bukan baru di akhir |
| Risiko jelas | Peringatan risiko memakai bahasa biasa dan tidak tersembunyi di tautan kecil; tidak menonjolkan imbal hasil sambil mengecilkan risiko |
| Konfirmasi seimbang | Tombol setuju dan tolak setara secara visual; pilihan menolak tidak disamarkan |
| Bukti dan jejak | Simpan versi teks yang disetujui, waktu, dan kanal sebagai bukti, tanpa menyimpan lebih data dari perlu |
| Bahasa | Bahasa Indonesia yang jelas; istilah teknis dijelaskan; hindari kalimat hukum panjang tanpa ringkasan |
| Inklusi | Aksesibilitas ([[Aksesibilitas - WCAG 2.2 untuk desain dan kode]]) dan literasi keuangan beragam diperhitungkan |
| Pengaduan | Tautan bantuan dan pengaduan di tempat yang konsisten, status aduan dapat dilacak |

### Cara memakai catatan ini
1. Identifikasi produk dan lisensi, lalu regulasi yang berlaku lewat [[Pemetaan regulasi ke standar dan metode]].
2. Untuk tiap elemen UI di tabel, baca catatan regulasi yang ditunjuk dan cek `verified` serta statusnya.
3. Bila catatan regulasi belum ada atau `verified: belum`, nyatakan bahwa kewajibannya belum terkonfirmasi dan minta verifikasi ahli hukum atau kepatuhan.
4. Catat keputusan desain yang dipengaruhi regulasi sebagai ADR berstatus usulan; pemilik yang menyetujui (H10).

**Kapan jangan**: jangan menyimpulkan bahwa suatu rancangan "sudah patuh" dari catatan ini; kepatuhan ditentukan pemilik dengan tim hukum dan kepatuhan.

## Verifikasi (2026-11-05)
Klaim yang dikutip dicek ke dokumentasi resmi atau sumber sekunder yang konsisten. Isi praktik umum dalam catatan ditulis dari praktik umum, bukan dikutip dari standar.
- POJK 21/2023 dan POJK 22/2023 (catatan kit, status verified 2026-10-30): catatan di 03-resources/R-23-MB
- WCAG 2.2 (W3C Recommendation 5 Oktober 2023): https://www.w3.org/TR/2023/REC-WCAG22-20231005/
