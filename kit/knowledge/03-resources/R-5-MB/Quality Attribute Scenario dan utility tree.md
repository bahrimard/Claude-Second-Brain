---
node_id: met-arsitektur-quality-attribute
node_para: resource
title: Quality Attribute Scenario dan utility tree
type: method
status: aktif
source: rekomendasi
updated: 2026-10-29
summary: Cara mengubah NFR menjadi QAS terukur: format enam bagian, utility tree, atribut untuk bank dan PJP dengan pertanyaan penggalian, prioritas nilai bisnis x kesulitan, dan tabel trade-off.
part_of: [Arsitektur IT]
relates: [Alur perancangan arsitektur ujung ke ujung, Matriks keputusan berbobot untuk arsitektur, Analisis kebutuhan dari bisnis ke spesifikasi, SRE dan observabilitas (SLI SLO alert postmortem)]
---
## Inti
- QAS adalah NFR yang **bisa diuji**: sumber, stimulus, artefak, lingkungan, respons, ukuran respons. Tanpa ukuran, itu harapan, bukan kebutuhan.
- **Utility tree** menyusun atribut -> sub-atribut -> QAS, lalu tiap QAS diberi nilai bisnis dan kesulitan.
- Prioritas = **nilai bisnis x kesulitan**; QAS dengan keduanya tinggi menentukan arsitektur (architecturally significant).
- Bobot atribut di [[Matriks keputusan berbobot untuk arsitektur]] diambil dari **QAS berprioritas tertinggi** pada atribut itu, bukan rata-rata.
- Atribut saling bertabrakan; **catat trade-off secara eksplisit** dan minta pemilik memilih sisi yang menang.
- Angka di catatan ini berlabel "contoh"; angka nyata berasal dari data produksi, SLA, atau persetujuan pemilik.

## Detail
### Format QAS
| Bagian | Isi | Contoh |
|---|---|---|
| Sumber | Siapa atau apa yang memicu | Nasabah lewat aplikasi mobile |
| Stimulus | Peristiwa yang masuk | Mengirim transfer saat jam sibuk gajian |
| Artefak | Bagian sistem yang terkena | Layanan transfer dan database ledger |
| Lingkungan | Kondisi saat peristiwa | Beban puncak, operasi normal |
| Respons | Apa yang sistem lakukan | Transfer diproses dan dikonfirmasi |
| Ukuran respons | Angka yang bisa diuji | p95 di bawah 800 ms, galat teknis di bawah 0,1% pada 500 TPS (contoh) |

### Utility tree (bentuk)
```
Utilitas
  Performance
    Latensi transfer -> QAS-01 (NB=T, K=S)
  Availability
    Kegagalan satu node -> QAS-02 (NB=T, K=T)
  Auditability
    Jejak perubahan saldo -> QAS-03 (NB=T, K=R)
```
NB = nilai bisnis, K = kesulitan; masing-masing T/S/R (tinggi/sedang/rendah) bernilai 3/2/1.

### Prioritas dan bobot
| NB x K | Bobot atribut (skala 1-5) |
|---|---|
| 9 | 5 |
| 6 | 4 |
| 4 | 3 |
| 2-3 | 2 |
| 1 | 1 |

### Atribut untuk bank dan PJP
| Atribut | Pertanyaan penggalian | Contoh ukuran (contoh) |
|---|---|---|
| Performance | Berapa TPS puncak, latensi yang bisa diterima, jam puncak? | p95 di bawah 800 ms pada 500 TPS |
| Availability | Berapa lama boleh mati, per jam dan per bulan? Siapa yang terdampak? | 99,95% per bulan; pemulihan satu node di bawah 60 detik |
| Scalability | Pertumbuhan 1-3 tahun? Lonjakan musiman? | Tumbuh 3x tanpa ubah desain; scale-out kurang dari 15 menit |
| Security | Data apa yang sensitif? Ancaman utama? Batas kepercayaan? | Data sensitif terenkripsi; 0 akses langsung DB dari zona publik |
| Modifiability | Seberapa sering aturan bisnis berubah? Siapa yang mengubah? | Produk baru live dalam 2 minggu tanpa ubah inti |
| Interoperability | Berapa mitra dan format? Siapa yang menentukan kontrak? | Onboarding mitra baru di bawah 1 bulan |
| Testability | Bisa diuji tanpa sistem eksternal? Seberapa otomatis? | Regresi inti berjalan otomatis di bawah 30 menit |
| Observability | Bagaimana tahu transaksi tertentu gagal di mana? | Jejak satu transaksi lintas komponen dalam 2 menit |
| Auditability | Siapa mengubah apa, kapan; bisa dibuktikan tak diubah? | Semua mutasi saldo berjejak; log tak bisa diubah operator biasa |
| Compliance | Kewajiban regulasi apa yang memengaruhi desain (retensi, lokasi data, pemisahan)? | Retensi dan lokasi data sesuai regulasi yang berlaku (perlu dikonfirmasi kepatuhan) |
| Cost | Anggaran tahunan, biaya per transaksi yang diizinkan? | Biaya infrastruktur per transaksi di bawah batas yang disetujui |

### Konflik antar atribut (trade-off)
| Konflik | Mengapa bertabrakan | Cara menyikapi |
|---|---|---|
| Security vs Performance | Enkripsi, inspeksi, otorisasi berlapis menambah latensi | Terapkan kontrol di titik batas; ukur biayanya; jangan kurangi kontrol wajib |
| Availability vs Consistency | Saat jaringan terbelah, pilih tetap melayani atau tetap konsisten | Putuskan per data: saldo konsisten, feed boleh tertunda |
| Modifiability vs Performance | Abstraksi dan lapisan menambah overhead | Abstraksi di domain yang sering berubah saja |
| Scalability vs Cost | Kapasitas cadangan dan komponen terpisah itu mahal | Skala otomatis, kapasitas dasar kecil, uji beban untuk batas |
| Observability vs Security/Cost | Log kaya memuat data sensitif dan memakan penyimpanan | Masking, sampling, retensi bertingkat |
| Auditability vs Performance | Jejak tulis tambahan memperlambat tulis | Jejak asinkron yang terjamin (outbox), bukan dihilangkan |
| Interoperability vs Security | Antarmuka lebih terbuka memperluas permukaan serangan | Gateway, autentikasi mitra, kontrak ketat |
| Compliance vs Modifiability | Kontrol wajib memperlambat perubahan | Otomasi kontrol di pipeline |

### Anti-pattern
- NFR berbunyi "sistem harus cepat dan aman" tanpa angka.
- Semua atribut diberi bobot 5; tidak ada prioritas berarti tidak ada keputusan.
- Angka diambil dari sistem lain tanpa data; tandai sebagai asumsi dan jadwalkan validasi.
- QAS ditulis oleh arsitek sendirian tanpa pemilik, keamanan, dan operasi.
