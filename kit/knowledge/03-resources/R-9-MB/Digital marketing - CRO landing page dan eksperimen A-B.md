---
node_id: met-dm-cro-eksperimen
node_para: resource
title: Digital marketing - CRO, landing page, dan eksperimen A/B
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-05
summary: Optimasi konversi dengan bukti: riset hambatan, landing page, form, kepercayaan, hipotesis dan A/B test yang benar secara statistik, prioritas eksperimen, dan etika (tanpa dark pattern).
part_of: [Digital marketing]
relates: [Digital marketing - analitik pelacakan dan atribusi, Digital marketing - iklan berbayar (search sosial video display), Digital marketing - SEO (teknis konten otoritas lokal), Digital marketing - email pesan CRM dan marketing automation, UX - proses riset pengguna dan tes kegunaan, UX - pola interaksi form state dan microcopy, UI - desain visual design token dan design system, Frontend - performa dan Core Web Vitals, Frontend - strategi tes UI]
---
## Inti
- **CRO siklus** riset, hipotesis, uji, belajar; prioritaskan dampak terbesar, bukan menebak warna tombol.
- **Mulai dari pengguna dan data**: di mana orang berhenti, mengapa, seberapa besar ([[UX - proses riset pengguna dan tes kegunaan]]).
- **Halaman cocok dengan janji** iklan, satu aksi utama, dan membangun kepercayaan.
- **Kecepatan dan form ringkas adalah konversi** ([[Frontend - performa dan Core Web Vitals]], [[UX - pola interaksi form state dan microcopy]]).
- **A/B test benar secara statistik**: hipotesis tertulis, sampel dihitung, durasi tetap, tanpa berhenti saat menang.
- **Optimalkan metrik bernilai** (pendapatan, kualitas prospek, retensi), bukan klik mudah.
- **Tanpa dark pattern**: merusak kepercayaan dan berisiko hukum, terutama produk keuangan ([[Digital marketing - kepatuhan privasi dan etika (penunjuk ke regulasi)]]).

## Detail
### Siklus CRO
| Langkah | Isi |
|---|---|
| Pahami | Tujuan halaman, segmen, funnel, metrik dasar |
| Temukan hambatan | Analitik funnel, rekaman sesi dan peta panas, survei di situs, wawancara, uji kegunaan, tiket dukungan |
| Hipotesis | "Karena (temuan), bila kami (perubahan), maka (metrik) akan (arah dan besar), untuk (segmen)" |
| Prioritas | Skor dampak, keyakinan, kemudahan (mis. ICE atau PIE) |
| Rancang dan bangun | Varian dengan perubahan bermakna, kualitas teknis dijaga ([[Frontend - strategi tes UI]]) |
| Uji | A/B atau multivariat dengan aturan yang ditetapkan di muka |
| Analisis | Hasil per segmen, efek sekunder, kualitas |
| Terapkan dan belajar | Rilis pemenang, catat pelajaran, ulangi |

### Elemen landing page
| Elemen | Praktik |
|---|---|
| Kecocokan pesan | Judul sesuai iklan atau tautan asal; penawaran sama |
| Proposisi nilai | Manfaat utama jelas dalam beberapa detik; bukan daftar fitur |
| Satu aksi utama | Satu CTA dominan, teks berisi manfaat dan kata kerja ("Hitung simulasi", "Daftar uji coba") |
| Bukti sosial dan kepercayaan | Testimoni asli, studi kasus, logo klien (yang disetujui), ulasan, sertifikasi atau lisensi yang benar dan dapat diverifikasi |
| Keberatan | Jawab pertanyaan yang menghentikan keputusan (harga, risiko, keamanan data, kebijakan pengembalian) |
| Transparansi | Biaya dan syarat tampil jelas, tanpa kejutan di akhir |
| Struktur | Hierarki visual, ruang putih, urutan yang mengikuti pertanyaan pengunjung ([[UI - desain visual design token dan design system]]) |
| Seluler | Dirancang untuk seluler dulu, target sentuh cukup, formulir mudah |
| Kecepatan | Anggaran performa; gambar dioptimalkan |
| Aksesibilitas | Kontras, label, keyboard ([[Aksesibilitas - WCAG 2.2 untuk desain dan kode]]); juga memperluas pasar |

### Formulir dan alur konversi
1. Minta hanya data yang perlu; setiap field tambahan menurunkan konversi dan menambah beban data pribadi.
2. Label jelas, validasi ramah, kesalahan spesifik, isi otomatis, dan simpan progres pada alur panjang.
3. Tampilkan kemajuan pada alur banyak langkah; izinkan kembali.
4. Hapus gesekan: pembayaran ringkas, tanpa wajib membuat akun bila tak perlu, metode bayar yang lazim.
5. Pesan privasi singkat di dekat field sensitif dan tautan kebijakan; persetujuan terpisah dan jelas ([[Digital marketing - kepatuhan privasi dan etika (penunjuk ke regulasi)]]).
6. Ukur per tahap (langkah ke langkah) untuk menemukan titik bocor.

### Eksperimen A/B yang benar
| Aspek | Aturan |
|---|---|
| Hipotesis dan metrik | Satu metrik utama (primer) ditetapkan sebelum uji; metrik pengaman (guardrail) untuk kualitas dan efek samping |
| Ukuran sampel | Hitung dari konversi dasar, efek minimum yang dianggap berarti (MDE), tingkat signifikansi, dan daya; jangan mulai tanpa angka ini |
| Durasi | Minimal satu atau lebih siklus mingguan penuh agar pola hari tercakup; jangan berhenti karena "sudah terlihat menang" |
| Pengacakan | Pengguna ditetapkan ke varian secara konsisten; tanpa kebocoran antar varian |
| Satu perubahan bermakna | Ubah satu hipotesis sekaligus agar penyebab terbaca; multivariat butuh lalu lintas sangat besar |
| Peringatan statistik | Hindari mengintip berulang tanpa koreksi, banyak varian tanpa koreksi, dan memilih segmen setelah hasil keluar |
| Lalu lintas rendah | Uji perubahan besar, pakai metrik yang lebih sering terjadi, atau andalkan riset kualitatif dan sebelum-sesudah dengan hati-hati |
| Kualitas pelanggan | Periksa hasil hilir (retensi, pengembalian, nilai), bukan hanya konversi awal |
| Dokumentasi | Catat hipotesis, desain, hasil, dan keputusan sebagai pengetahuan organisasi |

Hasil tidak signifikan bukan kegagalan: ia informasi. Uji yang kalah mengajarkan sebanyak yang menang.

### Etika konversi (tanpa dark pattern)
| Pola | Mengapa dihindari |
|---|---|
| Hitung mundur palsu atau kelangkaan buatan | Menyesatkan; risiko hukum dan reputasi |
| Tombol menolak yang disamarkan, centang bawaan untuk persetujuan | Persetujuan tidak sah; pelanggaran perlindungan data |
| Biaya tersembunyi yang muncul di akhir | Menyesatkan konsumen |
| Sulit berhenti berlangganan atau membatalkan | Merusak kepercayaan dan melanggar kewajiban |
| Rasa bersalah atau malu pada pilihan menolak | Manipulatif |
| Notifikasi dan pop-up menghalangi tanpa jalan keluar | Mengganggu dan merusak aksesibilitas |

Lihat juga [[UX - pola interaksi form state dan microcopy]] dan [[UI untuk produk keuangan dan data pribadi (penunjuk ke regulasi)]] untuk produk keuangan.

### Prioritas dan ritme
Pilih eksperimen berdampak besar pada halaman berlalu lintas tinggi dan titik bocor terbesar. Jalankan beberapa eksperimen paralel hanya bila tidak saling mengganggu. Tinjau program eksperimen bulanan: jumlah uji, tingkat menang, pelajaran, dan dampak kumulatif pada pendapatan.

### Anti-pattern
Mengubah banyak hal sekaligus; uji tanpa hipotesis; berhenti saat tampak menang; sampel terlalu kecil; mengoptimalkan klik; meniru situs lain tanpa konteks; mengabaikan seluler; melarang kepercayaan (tanpa bukti sosial atau kebijakan); dark pattern; tidak mencatat hasil.

## Verifikasi (2026-11-05)
Klaim yang dikutip dicek ke dokumentasi resmi atau sumber sekunder yang konsisten. Isi praktik umum dalam catatan ditulis dari praktik umum, bukan dikutip dari standar.
- WCAG 2.2 (W3C Recommendation 5 Oktober 2023): https://www.w3.org/TR/2023/REC-WCAG22-20231005/
- Core Web Vitals (INP menggantikan FID 12 Maret 2024; ambang LCP 2,5 dtk, INP 200 ms, CLS 0,1) - sumber sekunder: https://ahrefs.com/blog/core-web-vitals/
