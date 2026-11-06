---
node_id: met-arsitektur-pemilihan-database
node_para: resource
title: Pemilihan jenis database berdasarkan pola akses
type: method
status: aktif
source: rekomendasi
updated: 2026-10-29
summary: Tabel pola akses ke jenis database, konsistensi dalam bahasa praktis (ACID, BASE, CAP, PACELC), kapan polyglot dibenarkan, pertanyaan penentu, anti-pattern, dan contoh skor dengan matriks.
part_of: [Arsitektur IT]
relates: [Matriks keputusan berbobot untuk arsitektur, Sistem analis - desain database efisien, Metode caching - kapan di mana dan batasnya, Metode arsip rotasi dan siklus hidup data, Data engineering - pipeline pemodelan kualitas]
---
## Inti
- **Pilih berdasarkan pola akses dan kebutuhan konsistensi, bukan tren.** Untuk transaksi uang, default adalah relasional dengan ACID.
- Satu DB untuk **transaksi dan analitik berat sekaligus** adalah anti-pattern: pisahkan beban analitik ke store kolumnar atau replika.
- **Polyglot persistence** dibenarkan bila ada beban yang terbukti (diukur) tidak cocok di store utama; tiap store tambahan menambah backup, keamanan, patching, keahlian, dan sinkronisasi.
- Tiap data punya **satu sistem pencatat (system of record)**; store lain adalah turunan yang boleh dibangun ulang.
- Konsistensi kuat untuk saldo dan mutasi; **BASE boleh** untuk umpan, pencarian, metrik.
- Skor kandidat memakai [[Matriks keputusan berbobot untuk arsitektur]], dengan veto untuk kebutuhan transaksi atomik.

## Detail
### Pola akses -> pilihan
| Pola akses | Pilihan | Jangan bila |
|---|---|---|
| Transaksi, integritas referensial, query fleksibel | Relasional (OLTP) | Tulis sangat besar tanpa relasi yang butuh skala horizontal ekstrem |
| Agregasi besar atas banyak baris, scan kolom | Columnar (analitik) | Banyak update baris tunggal berfrekuensi tinggi |
| Slice dan dice dimensi (waktu, produk, cabang) | Multidimensional/OLAP (atau columnar dengan lapisan semantik) | Data operasional real time per transaksi |
| Relasi dalam, penelusuran jaringan (indikasi penipuan, hubungan entitas) | Graph | Agregasi besar atau tabel datar |
| Metrik dan peristiwa berstempel waktu, retensi bertingkat | Time-series | Data relasional umum |
| Dokumen dengan skema bervariasi, baca per dokumen | Document | Transaksi multi-dokumen yang vital untuk saldo; banyak join |
| Pencarian berdasarkan kunci, sesi, cache, kunci idempotensi | Key-value | Query rentang atau kondisi kompleks |
| Tulis sangat tinggi, akses lewat partition key, skala horizontal besar | Wide-column | Query ad hoc, transaksi atomik multi-baris |
| Pencarian teks, filter fasetik, log | Search engine | Sebagai sistem pencatat utama |

### Konsistensi dalam bahasa praktis
| Istilah | Artinya di praktik |
|---|---|
| ACID | Transaksi seluruhnya berhasil atau seluruhnya batal; data selalu valid. Wajib untuk saldo |
| BASE | Tersedia dulu, konsisten kemudian; data bisa sesaat berbeda antar salinan. Cukup untuk umpan, pencarian |
| CAP | Saat jaringan antar node terbelah, pilih tetap melayani (tersedia) atau tetap benar (konsisten); tidak keduanya |
| PACELC | Meski jaringan sehat, ada tukar tambah antara latensi dan konsistensi: baca dari replika cepat tetapi mungkin basi |
Putuskan **per jenis data**, bukan per sistem. Perilaku nyata tiap produk berbeda (perlu verifikasi pada produk yang dipilih).

### Pertanyaan penentu
1. **Bentuk data**: tabular, dokumen, graf, deret waktu?
2. **Pola baca dan tulis**: rasio, titik atau rentang, agregasi?
3. **Volume**: ukuran sekarang dan pertumbuhan tahunan.
4. **Latensi**: batas p95 untuk baca dan tulis.
5. **Transaksi**: perlu atomik multi-record? Toleransi data basi?
6. **Retensi dan audit**: berapa lama, tak boleh diubah? Lihat [[Metode arsip rotasi dan siklus hidup data]].
7. **Keahlian tim dan operasi**: siapa menjalankan, mem-backup, memulihkan?

### Polyglot: dibenarkan atau beban
| Dibenarkan | Menjadi beban |
|---|---|
| Ada beban terukur yang gagal di store utama (misalnya laporan menghambat transaksi) | Alasannya "lebih modern" |
| Store turunan, bisa dibangun ulang dari pencatat | Dua store sama-sama menjadi sumber kebenaran |
| Tim punya keahlian dan on-call | Satu orang memegang lima jenis database |
| Sinkronisasi dan rekonsiliasi dirancang | Tidak ada rencana backup dan pemulihan per store |
Heuristik: tambah store satu per satu setiap ada kebutuhan terbukti.

### Anti-pattern
- NoSQL karena tren, lalu membangun ulang join dan transaksi di aplikasi.
- Satu DB untuk transaksi dan laporan berat; laporan memperlambat transaksi.
- Menyimpan data uang di store BASE tanpa mekanisme rekonsiliasi.
- Cache diperlakukan sebagai sumber kebenaran ([[Metode caching - kapan di mana dan batasnya]]).
- Skema tanpa desain karena "fleksibel" ([[Sistem analis - desain database efisien]]).

### Contoh skor (contoh, angka ilustrasi): ledger transaksi
Bobot dari QAS: konsistensi transaksi 5, latensi 4, skala tulis 3, query fleksibel 4, auditabilitas 5, biaya dan keahlian operasi 3; jumlah 24, maksimum 120. Veto (contoh): transaksi atomik multi-baris untuk mutasi saldo; wide-column umumnya gugur (perlu verifikasi pada produk).
| Kandidat | Kons | Lat | Tulis | Query | Audit | Ops | Total | Skor% |
|---|---|---|---|---|---|---|---|---|
| Relasional | 5 | 4 | 3 | 5 | 5 | 4 | 107 | 89,2 |
| Document | 3 | 4 | 4 | 3 | 3 | 3 | 79 | 65,8 |
| Wide-column | 2 | 4 | 5 | 2 | 3 | 2 | 70 | 58,3 (gugur veto) |
Hitung relasional: 5x5 + 4x4 + 3x3 + 5x4 + 5x5 + 4x3 = 25+16+9+20+25+12 = 107. Selisih 23,3 poin atas document: berarti. Analitik di luar ledger dinilai terpisah (columnar).
