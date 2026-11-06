---
node_id: met-sistem-desain-database
node_para: resource
title: Sistem analis - desain database efisien
type: method
status: aktif
source: rekomendasi
updated: 2026-10-29
summary: Desain database hemat CPU, RAM, dan I/O: normalisasi terukur, tipe data, indeks, partisi, migrasi aman, query plan, pool, batch, perkiraan kapasitas dengan rumus, dan anti-pattern.
part_of: [Rekayasa sistem]
relates: [Pemilihan jenis database berdasarkan pola akses, Metode arsip rotasi dan siklus hidup data, Sistem analis - rantai dokumentasi, Kapasitas dan biaya operasi (capacity planning FinOps)]
---
## Inti
- **Normalisasi dulu (3NF), denormalisasi hanya bila terukur** lewat query plan atau beban nyata, dan dicatat alasannya.
- **Tipe data sesempit yang aman**: lebih kecil berarti lebih banyak baris per halaman, lebih sedikit I/O dan RAM.
- Indeks dirancang dari query nyata: selektivitas, urutan kolom composite, covering. Tiap indeks menambah biaya tulis.
- **Baca query plan sebelum dan sesudah** setiap optimasi; jangan menebak.
- Transaksi pendek; batch lebih baik dari row-by-row; pool koneksi dihitung, bukan dibesarkan sembarangan.
- Hitung kapasitas dan throughput dengan rumus kasar sebelum memilih desain; verifikasi dengan uji beban.

## Detail
### Normalisasi lawan denormalisasi
| Situasi | Pilih |
|---|---|
| Data transaksional, integritas utama (saldo, mutasi) | Ternormalisasi 3NF dengan foreign key dan constraint |
| Baca-berat, join mahal terbukti di plan, data jarang berubah | Denormalisasi terkontrol (kolom turunan, tabel ringkasan) dengan mekanisme sinkron yang jelas |
| Pelaporan dan analitik | Pisah ke model analitik (lihat Data engineering - pipeline pemodelan kualitas), jangan menekan DB transaksi |
| Data fleksibel tak berskema | Kolom JSON seperlunya; atribut yang sering difilter tetap jadi kolom |

### Tipe data dan constraint
| Aturan | Alasan |
|---|---|
| Uang: tipe desimal presisi tetap atau integer satuan terkecil, bukan floating point | Hindari galat pembulatan |
| Waktu: simpan UTC dengan tipe timestamp | Cegah ambiguitas zona waktu |
| Status: smallint atau enum terkontrol, bukan teks bebas | Hemat ruang, cegah nilai liar |
| NOT NULL, UNIQUE, CHECK, foreign key sebagai penjaga terakhir | Aplikasi bisa salah; constraint tidak |
| Kunci utama: urut (identity/sekuens atau UUID berurutan waktu) | Hindari fragmentasi |

### Indeks
| Topik | Panduan |
|---|---|
| Selektivitas | Indeks bermanfaat bila filter menyaring sebagian kecil baris; kolom berkardinalitas sangat rendah sendirian jarang berguna |
| Composite | Urutan: kolom kesetaraan dulu, lalu rentang, lalu pengurutan; kolom paling kiri harus ada di filter |
| Covering | Sertakan kolom yang dibaca agar tidak perlu akses tabel; perhatikan ukuran indeks |
| Parsial/terfilter | Untuk subset kecil (mis. status aktif) |
| Evaluasi | Buang indeks yang tak pernah dipakai (statistik pemakaian); tiap indeks memperlambat insert, update, delete |

### Partisi, migrasi, query plan
- Partisi (umumnya per rentang waktu) untuk tabel besar: mempercepat purge dan arsip, memangkas scan. Bukan pengganti indeks. Lihat Metode arsip rotasi dan siklus hidup data.
- **Migrasi aman**: pola expand-contract (tambah kolom nullable, isi bertahap, ubah kode, baru buang), migrasi dibuat dapat diulang dan punya rollback, uji pada salinan data berukuran produksi, hindari kunci tabel panjang pada jam sibuk.
- **Query plan**: cari full scan pada tabel besar, perbedaan besar antara estimasi dan aktual baris, sort/hash yang tumpah ke disk, nested loop pada jutaan baris. Perbarui statistik sebelum menyimpulkan.

### Pool koneksi dan batch
- Rumus awal ukuran pool (titik mulai, bukan angka pasti): jumlah koneksi sebanding dengan jumlah core DB dikali kecil (contoh heuristik: 2 x core + disk efektif), lalu ukur. Pool terlalu besar menyebabkan rebutan CPU dan memori di DB.
- Total koneksi = jumlah instance aplikasi x ukuran pool per instance; harus di bawah batas DB dikurangi cadangan admin.
- Batch: insert/update banyak baris dalam satu statement atau batch berukuran sedang (contoh: 500 sampai 5.000 baris) lebih murah daripada satu per satu; pecah agar transaksi tidak panjang.

### Perkiraan kapasitas dan throughput (contoh berlabel)
Rumus: ukuran data per tahun = baris per hari x ukuran baris rata-rata x 365 x faktor overhead (indeks, bloat; heuristik 1,5 sampai 2).
Rumus throughput puncak: TPS puncak = transaksi per hari x faktor puncak / detik aktif.

| Contoh (angka rekaan untuk ilustrasi) | Hitungan |
|---|---|
| 2 juta transaksi per hari, baris 300 byte | 2.000.000 x 300 = 600 MB per hari mentah |
| Per tahun dengan overhead 1,8 | 600 MB x 365 x 1,8 = sekitar 394 GB |
| TPS puncak, faktor puncak 10, 8 jam aktif (28.800 detik) | 2.000.000 x 10 / 28.800 = sekitar 694 TPS (rata-rata 69 TPS) |
| Bila tiap transaksi 3 tulis plus 2 indeks | Sekitar 5 operasi tulis fisik per transaksi, uji IOPS yang dibutuhkan |

Validasi semua angka dengan uji beban pada perangkat keras sebenarnya.

### Anti-pattern
| Anti-pattern | Dampak | Perbaikan |
|---|---|---|
| SELECT * | I/O dan jaringan boros, merusak covering index | Sebut kolom |
| Indeks berlebihan | Tulis lambat, RAM terbuang | Audit dan buang |
| Transaksi panjang | Kunci lama, bloat, replikasi tertinggal | Pecah, pendekkan |
| GUID acak sebagai clustered key | Fragmentasi, page split | Kunci berurutan |
| N+1 query | Ledakan round-trip | Join atau batch fetch |
| Fungsi pada kolom terindeks di WHERE | Indeks tak terpakai | Tulis ulang kondisi |
| Row-by-row dalam loop aplikasi | Latensi kumulatif | Operasi set atau batch |

### ERD
Setiap desain disertai ERD (entitas, atribut kunci, kardinalitas, constraint) dalam Mermaid atau notasi tim; pemeliharaannya diatur di Sistem analis - rantai dokumentasi. Pemilihan jenis database ada di Pemilihan jenis database berdasarkan pola akses.
