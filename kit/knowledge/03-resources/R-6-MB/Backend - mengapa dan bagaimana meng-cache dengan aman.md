---
node_id: met-backend-cache-implementasi
node_para: resource
title: Backend - mengapa dan bagaimana meng-cache dengan aman
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
summary: Alasan sebuah data di-cache (bukti beban dan toleransi basi), desain kunci dan TTL, invalidasi, stampede, perilaku saat cache jatuh, dan keamanan cache (isolasi tenant, PII, autentikasi, enkripsi).
part_of: [Backend engineering]
relates: [Metode caching - kapan di mana dan batasnya, Pemilihan jenis database berdasarkan pola akses, Backend - keamanan data - klasifikasi enkripsi kunci dan siklus hidup, Backend - keamanan komunikasi data koneksi dan jaringan, Backend - konkurensi resiliensi dan transaksi, SRE dan observabilitas (SLI SLO alert postmortem), Quality Attribute Scenario dan utility tree]
---
## Inti
- **Data di-cache karena ada bukti**: latensi atau beban baca terukur, hasil sama untuk banyak permintaan, dan **toleransi basi tertulis dalam angka**. Tanpa angka itu, jangan cache.
- **Cache adalah salinan sementara**, bukan sumber kebenaran; sistem tetap benar saat cache mati.
- **Jangan cache** data yang butuh konsistensi kuat (saldo, limit, status transaksi), data personal bersama tanpa isolasi, atau hasil tulis non-idempoten ([[Metode caching - kapan di mana dan batasnya]]).
- **Default cache-aside**, TTL berjitter, perlindungan stampede, invalidasi eksplisit untuk data kritis.
- **Cache adalah permukaan serangan**: kunci per tenant atau pengguna, tanpa PII di kunci, TLS ke cache.
- **Cache tanpa metrik** (hit ratio, miss, eviction, latensi) adalah risiko tersembunyi.
- Teori dan pola di [[Metode caching - kapan di mana dan batasnya]]; catatan ini soal keputusan dan implementasi.

## Detail
### Mengapa data tertentu di-cache (uji tiga pertanyaan)
| Pertanyaan | Bukti yang diminta |
|---|---|
| Apakah ada masalah nyata? | Latensi p95 atau beban database tertentu yang terukur, bukan dugaan |
| Seberapa basi boleh? | Angka dari QAS ([[Quality Attribute Scenario dan utility tree]]): referensi 1 jam, katalog 5 menit, saldo 0 (tidak di-cache) |
| Seberapa sering data yang sama diminta? | Pola akses (rasio baca lawan tulis, keragaman kunci); target hit ratio yang diharapkan |

Bila ketiganya tidak terjawab, optimalkan query atau indeks dulu ([[Sistem analis - desain database efisien]]); cache menutupi masalah dan menambah kompleksitas.

### Desain kunci dan nilai
| Aspek | Praktik |
|---|---|
| Struktur kunci | namespace:versi:jenis:pengenal; versi skema ada di kunci agar perubahan bentuk tidak merusak |
| Isolasi | Sertakan tenant atau pengguna **bila hasil bergantung padanya**; uji lintas pengguna; hasil yang sama untuk semua boleh berkunci umum |
| Isi kunci | Pengenal tak langsung; **tanpa PII mentah** (NIK, email, nomor rekening) di kunci atau log kunci |
| Nilai | Serialisasi yang aman (JSON atau format bertipe), bukan deserialisasi objek yang dapat dieksekusi; ukuran dibatasi |
| TTL | Dari toleransi basi; TTL pendek untuk data sensitif; tambahkan jitter agar tidak kedaluwarsa serentak |
| Cache negatif | Simpan hasil "tidak ada" dengan TTL pendek untuk melindungi database dari pencarian berulang |

### Implementasi cache-aside yang benar
1. Cek cache; bila miss, ambil dari sumber kebenaran, tulis ke cache dengan TTL, kembalikan.
2. **Perlindungan stampede**: lock per kunci atau request coalescing, refresh sebelum kedaluwarsa, atau penyajian nilai basi singkat sambil memuat ulang.
3. **Invalidasi saat tulis**: hapus atau perbarui kunci setelah transaksi tulis berhasil commit (bukan sebelum), untuk data kritis. Bila gagal menghapus, TTL pendek menjadi jaring pengaman.
4. **Urutan operasi**: perbarui database dulu, lalu hapus cache; pertimbangkan balapan baca-tulis dan terima staleness singkat atau gunakan versi.
5. **Cache hilang atau lambat**: timeout pendek ke cache; **buka sirkuit** ke database dengan perlindungan (rate limit) agar cache yang jatuh tidak menjatuhkan database; putuskan *fail open* (lanjut ke sumber) untuk data umum dan *fail closed* bila cache dipakai untuk kontrol keamanan (mis. rate limit atau token cabut) sesuai risiko.
6. **Pemanasan (warm-up)** untuk data panas kritis agar peluncuran atau restart tidak menghantam database.
7. Operasi tulis ke database tetap idempoten; jangan menaruh efek samping di jalur cache.

### Jenis lapisan dan kapan memakainya
| Lapisan | Dipakai untuk | Perhatian keamanan |
|---|---|---|
| Browser dan CDN | Aset dan respons publik | Header cache benar (`Cache-Control` privat untuk respons personal), jangan menyimpan respons ber-autentikasi di cache publik |
| In-process | Referensi kecil dan sangat panas | Tiap instance beda isi; ukuran dibatasi; tidak untuk data sensitif besar |
| Terdistribusi (Redis, Memcached) | Session, hasil bersama, rate limit, token sementara | Autentikasi, TLS, jaringan privat, dan perintah berbahaya dimatikan |
| Hasil komputasi (materialized) | Agregat mahal | Dihitung ulang terjadwal, izin akses sama dengan sumber |

### Keamanan cache (wajib)
| Domain | Kontrol |
|---|---|
| Jaringan | Cache di zona data, tidak terbuka ke internet; hanya aplikasi yang bisa terhubung ([[Backend - keamanan komunikasi data koneksi dan jaringan]]) |
| Autentikasi dan izin | Akun dan sandi atau ACL, kredensial dari secret manager, perintah administratif (mis. flush, konfigurasi) dibatasi |
| Enkripsi | TLS saat transit; enkripsi saat disimpan bila cache bisa memuat data sensitif dan didukung |
| Isolasi data | Namespace per tenant, uji kebocoran lintas pengguna, token sesi tidak dapat ditebak |
| Minimisasi | Data sensitif dihindari; bila terpaksa, TTL pendek dan klasifikasi data dihormati ([[Backend - keamanan data - klasifikasi enkripsi kunci dan siklus hidup]]) |
| Integritas | Anggap isi cache bisa dimanipulasi bila cache bersama; validasi atau tanda tangani nilai penting; jangan percaya cache untuk keputusan otorisasi tanpa dasar kuat |
| Sesi | Session store dengan TTL, rotasi id, dan pencabutan |
| Cegah DoS | Batasi ukuran nilai, jumlah kunci, dan laju; kebijakan eviction yang aman |

### Metrik dan evaluasi
Hit ratio (target dari kasusnya), miss, eviction, memori, latensi, jumlah kunci, umur. Hit ratio rendah berhari-hari berarti cache tidak berguna dan layak dibuang. Tinjau berkala ([[SRE dan observabilitas (SLI SLO alert postmortem)]]).

### Anti-pattern
Cache sebagai database; data finansial real-time di cache; kunci tanpa isolasi tenant; PII di kunci; cache terbuka tanpa autentikasi; TTL seragam sehingga kedaluwarsa serentak; tanpa metrik; menambah cache sebelum memperbaiki query; mengandalkan cache untuk kebenaran bisnis.
