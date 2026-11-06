---
node_id: met-dm-analitik-atribusi
node_para: resource
title: Digital marketing - analitik, pelacakan, dan atribusi
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-05
summary: Mengukur marketing dengan jujur: kerangka KPI, rencana pelacakan dan UTM, kualitas data, persetujuan, model atribusi, uji inkremental, dasbor, dan jebakan interpretasi. Perangkat analitik cepat berubah.
part_of: [Digital marketing]
relates: [Digital marketing - strategi funnel dan bauran kanal, Digital marketing - iklan berbayar (search sosial video display), Digital marketing - CRO landing page dan eksperimen A-B, Digital marketing - kepatuhan privasi dan etika (penunjuk ke regulasi), Analisis dan sains data - alur kerja, Data engineering - pipeline pemodelan kualitas, Backend - keamanan data - klasifikasi enkripsi kunci dan siklus hidup, Frontend - keamanan di sisi klien]
---
## Inti
- **Ukur tujuan bisnis, bukan aktivitas**; metrik kosmetik (suka, tayangan) hanya sinyal pendukung.
- **Rencana ukur ditulis sebelum kampanye**: pertanyaan, metrik, peristiwa, definisi, sumber, pemilik, garis dasar.
- **Satu definisi untuk satu metrik**, di kamus yang disepakati. Dua definisi "konversi" berbeda adalah pertengkaran pasti.
- **Kualitas data lebih penting daripada kecanggihan alat.** Pelacakan rusak atau ganda menghasilkan keputusan salah dengan yakin.
- **Atribusi adalah model, bukan fakta**: cocokkan dengan uji inkremental dan data bisnis sendiri.
- **Korelasi bukan sebab**: gunakan eksperimen ([[Digital marketing - CRO landing page dan eksperimen A-B]]). **Privasi dan persetujuan adalah syarat pelacakan** ([[Digital marketing - kepatuhan privasi dan etika (penunjuk ke regulasi)]]).
- Perangkat dan aturan pelacakan berubah; **cek dokumentasi terbaru**.

## Detail
### Kerangka KPI
| Lapis | Contoh | Fungsi |
|---|---|---|
| Hasil bisnis (north star) | Pendapatan, margin, pelanggan aktif, retensi | Tujuan akhir |
| Efisiensi | CAC, ROAS, CPA, payback, margin kontribusi | Seberapa hemat hasil didapat ([[Digital marketing - strategi funnel dan bauran kanal]]) |
| Funnel | Kunjungan, prospek, aktivasi, konversi per tahap | Menemukan titik bocor |
| Kanal dan kampanye | CTR, tingkat konversi, kualitas lalu lintas | Mengoptimalkan taktik |
| Kesehatan | Kecepatan, galat pelacakan, deliverability | Mencegah masalah teknis |

Batasi KPI utama (sedikit); metrik diagnostik banyak, tetapi tidak dikejar sebagai tujuan. Hindari "vanity metric" yang tidak mengubah keputusan.

### Rencana pelacakan (tracking plan)
| Elemen | Isi |
|---|---|
| Pertanyaan bisnis | Keputusan apa yang akan dibantu data ini |
| Peristiwa dan parameter | Nama baku (kata kerja + objek), parameter wajib, tipe, contoh nilai |
| Pemilik dan sumber | Siapa memelihara, dari sistem mana (web, aplikasi, server, CRM) |
| Penamaan | Konvensi tunggal, huruf kecil, tanpa spasi, versi |
| Persetujuan | Peristiwa mana yang butuh persetujuan, perilaku saat tidak disetujui |
| Uji | Cara memverifikasi di staging dan produksi, dan alarm bila berhenti masuk |
| Dokumentasi | Kamus peristiwa dan perubahan berversi |

**Pelacakan sisi server** untuk peristiwa penting (pembelian, prospek terverifikasi) lebih andal daripada hanya pelacakan peramban; diterapkan dengan persetujuan dan prinsip minimisasi ([[Backend engineering]], [[Backend - keamanan data - klasifikasi enkripsi kunci dan siklus hidup]]).

### UTM dan penamaan kampanye
| Parameter | Isi | Aturan |
|---|---|---|
| `utm_source` | Asal (google, instagram, newsletter) | Huruf kecil konsisten |
| `utm_medium` | Jenis (cpc, social, email, affiliate) | Daftar baku |
| `utm_campaign` | Nama kampanye | Pola tetap (tujuan_tahun_tema) |
| `utm_content`, `utm_term` | Varian kreatif atau kata kunci | Untuk uji dan analisis |

Jangan menaruh PII atau data sensitif di parameter URL. Tautan internal tidak diberi UTM (di GA4 nilai kampanye yang datang di tengah sesi tidak mengubah sumber sesi, tetapi menempel ke peristiwa dan mengacaukan atribusi berbasis peristiwa). Daftar nilai baku dipegang satu pemilik.

### Kualitas data dan tata kelola
1. Verifikasi: peristiwa terkirim sekali, nilai benar, tidak ada tembusan ganda atau bot.
2. Cocokkan angka antar-sistem (analitik, platform iklan, CRM, keuangan) dan jelaskan selisih yang wajar.
3. Akses alat analitik dan manajer tag berhak minimal dengan MFA; tag pihak ketiga ditinjau (risiko keamanan dan privasi, [[Frontend - keamanan di sisi klien]]).
4. Data pelanggan dan PII terlindungi, dengan retensi dan penghapusan ([[Backend - keamanan data - klasifikasi enkripsi kunci dan siklus hidup]]).
5. Rekayasa data dan gudang data untuk analisis lintas sumber ([[Data engineering - pipeline pemodelan kualitas]]); analisis lanjut ([[Analisis dan sains data - alur kerja]]).

### Persetujuan dan privasi dalam pengukuran
Pelacakan non-esensial menunggu persetujuan yang sah; ada mode yang menyesuaikan perilaku tag sesuai persetujuan (Google Consent Mode); cookie dan pengenal tidak dipasang bila ditolak. Pada implementasi lanjutan (advanced), tag tetap dimuat dan mengirim ping tanpa cookie ke Google, sedangkan pada implementasi dasar (basic) tag diblokir sampai ada persetujuan; keduanya perlu dicocokkan dengan dasar hukum dan keputusan pemilik. Model dan estimasi dapat melengkapi data yang hilang karena penolakan, tetapi harus dinyatakan sebagai estimasi. Aturan dan kewajiban dibaca dari catatan regulasi ([[Digital marketing - kepatuhan privasi dan etika (penunjuk ke regulasi)]]).

### Model atribusi
| Model | Cara | Bias |
|---|---|---|
| Klik terakhir | Semua kredit ke titik sentuh terakhir | Menguntungkan kanal bawah funnel (merek, remarketing) |
| Klik pertama | Kredit ke titik sentuh awal | Mengabaikan kontribusi akhir |
| Linier, peluruhan waktu, berbasis posisi | Membagi kredit menurut aturan | Aturan sewenang-wenang |
| Berbasis data (algoritmik) | Kredit dari pola data historis | Kotak hitam, perlu data besar |
| Pemodelan bauran pemasaran (MMM) | Regresi agregat atas pengeluaran dan hasil | Perlu data panjang; tidak untuk keputusan harian |
| Uji inkremental | Kelompok uji lawan kontrol (hold-out, geo-test, PSA) | Paling dekat dengan sebab-akibat; butuh desain dan waktu |

Aturan: **pakai beberapa sudut pandang** (atribusi platform untuk optimasi harian, analitik sendiri untuk tren, uji inkremental dan MMM untuk keputusan anggaran besar). Jangan menjumlahkan konversi dari beberapa platform tanpa dedup.

### Dasbor dan pelaporan
| Prinsip | Praktik |
|---|---|
| Satu halaman per pertanyaan | Tujuan, hasil lawan target, tren, tindakan |
| Konteks | Bandingkan dengan target, periode lalu, dan musim |
| Peringkat | Soroti perubahan penting; hindari tabel panjang tanpa interpretasi |
| Pengambilan keputusan | Setiap laporan berakhir dengan rekomendasi dan keputusan |
| Visualisasi | Grafik jujur (sumbu dan skala benar), warna dengan makna konsisten |
| Kebiasaan | Ritme tinjauan, pemilik tindakan, catatan keputusan sebagai capture |

### Jebakan interpretasi
| Jebakan | Pencegahan |
|---|---|
| Rata-rata menyembunyikan segmen | Pecah per segmen dan kohort |
| Efek musiman dan acara | Bandingkan dengan periode setara |
| Sampel kecil | Tunggu data cukup; nyatakan ketidakpastian |
| Survivorship dan seleksi | Waspada hanya melihat yang berhasil |
| Mengejar signifikansi (p-hacking) | Tetapkan hipotesis dan aturan berhenti di awal |
| Mengklaim kredit atas yang akan terjadi sendiri | Uji inkremental, kelompok kontrol |
| Metrik yang dapat dimainkan | Pasangkan metrik dengan metrik kualitas |

### Anti-pattern
Kampanye tanpa rencana ukur; peristiwa tanpa kamus; UTM tak konsisten; mempercayai satu laporan platform; menjumlah konversi antar platform; melacak tanpa persetujuan; PII di URL dan tag; dasbor penuh angka tanpa keputusan; mengubah definisi metrik tanpa mencatat; mengukur hanya buka email atau tayangan.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| Parameter UTM utm_source, utm_medium, utm_campaign, utm_content, utm_term didukung GA4; nilai peka huruf besar-kecil, disarankan huruf kecil konsisten | cocok | https://support.google.com/analytics/answer/10917952 |
| Tautan internal tidak diberi UTM "merusak sesi" | dikoreksi: di GA4 nilai kampanye di tengah sesi tidak memulai sesi baru dan tidak mengubah sumber sesi, tetapi terikat ke peristiwa; larangan khusus tautan internal tidak disebut eksplisit di dokumentasi | https://support.google.com/analytics/answer/11242841 |
| Jangan taruh PII di parameter URL | cocok (kebijakan PII Google: path dan parameter URL harus bebas PII) | https://support.google.com/analytics/answer/6366371 |
| Mode persetujuan menyesuaikan perilaku tag | cocok | https://developers.google.com/tag-platform/security/guides/consent |
| "Data yang tidak disetujui tidak dikumpulkan atau dikirim ke platform" | dikoreksi: pada Consent Mode advanced, tag mengirim ping tanpa cookie saat ditolak; pada basic tag diblokir | https://support.google.com/analytics/answer/9976101 |
| Model/estimasi melengkapi data yang hilang karena penolakan | cocok (conversion modeling dan behavioral modeling; hanya pada implementasi advanced) | https://support.google.com/analytics/answer/9976101 |
| Model atribusi (klik terakhir, linier, berbasis data) dan bias tiap model | tak terverifikasi (penjelasan umum; model atribusi GA4 dan Google Ads sering berubah, cek dokumentasi terbaru) | - |

## Verifikasi (2026-11-05)
Klaim yang dikutip dicek ke dokumentasi resmi atau sumber sekunder yang konsisten. Isi praktik umum dalam catatan ditulis dari praktik umum, bukan dikutip dari standar.
- Google Consent Mode v2 (wajib untuk EEA sejak 6 Maret 2024; sinyal ad_user_data dan ad_personalization; Basic dan Advanced) - sumber sekunder: https://cookiechimp.com/blog/google-consent-mode-v2-implementation-guide
