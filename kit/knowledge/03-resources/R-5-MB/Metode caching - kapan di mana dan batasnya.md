---
node_id: met-arsitektur-caching
node_para: resource
title: Metode caching: kapan, di mana, dan batasnya
type: method
status: aktif
source: rekomendasi
updated: 2026-10-29
summary: Panduan keputusan caching: kapan dipakai, kapan dilarang (data finansial real-time, data personal bersama), lapisan, pola cache-aside sampai write-behind, masalah stampede, dan ketepatan cache.
part_of: [Arsitektur IT]
relates: [Quality Attribute Scenario dan utility tree, Pemilihan jenis database berdasarkan pola akses, Metode komunikasi sinkron dan asinkron, SRE dan observabilitas (SLI SLO alert postmortem)]
depends_on: []
maps_to: []
---
## Inti
- Cache adalah **salinan sementara yang boleh hilang**; ia bukan sumber kebenaran. Bila sistem salah saat cache kosong, desainnya salah.
- Pakai cache bila ada bukti: baca berat, data toleran basi, komputasi mahal, atau perlu rate limit dan session. Tanpa angka latensi atau beban, jangan menambah cache.
- **Jangan cache** saldo dan data finansial real-time yang butuh konsistensi kuat, data personal lintas pengguna tanpa kunci terisolasi, dan tulisan non-idempoten.
- Toleransi staleness **diturunkan dari QAS** (quality attribute scenario), bukan ditebak: tulis angka detik atau menit per jenis data.
- Default pola: **cache-aside** dengan TTL, jitter, dan perlindungan stampede. Pola write-behind hanya untuk data yang boleh hilang sebagian.
- Cache tanpa metrik (hit ratio, eviction, latensi) adalah risiko tersembunyi; wajib dipantau.

## Detail
### Kapan dipakai dan kapan jangan
| Situasi | Cache? | Catatan |
|---|---|---|
| Referensi jarang berubah (kode bank, kurs harian, konfigurasi) | Ya | TTL panjang, invalidasi saat ubah |
| Baca berat, hasil sama untuk banyak pengguna | Ya | Kunci tanpa data personal |
| Komputasi atau agregasi mahal (laporan, ringkasan) | Ya | Hitung ulang terjadwal lebih baik dari hitung saat diminta |
| Rate limit, session, token sementara | Ya | Simpan di store terdistribusi dengan TTL |
| Saldo, limit, status transaksi real-time | **Tidak** | Baca dari sumber kebenaran |
| Data personal lintas pengguna di cache bersama | **Tidak**, kecuali kunci terisolasi per pengguna atau tenant | Risiko kebocoran antar pengguna |
| Tulisan yang tidak idempoten | **Tidak** | Retry atau double-write merusak data |

### Lapisan
| Lapisan | Cocok untuk | Risiko |
|---|---|---|
| Browser | Aset statis, respons publik | Sulit dicabut; jangan untuk data sensitif |
| CDN | Konten publik | Salah header membocorkan respons personal |
| Aplikasi lokal (in-process) | Referensi kecil, sangat cepat | Tiap instance beda isi, invalidasi sulit |
| Terdistribusi | Session, hasil bersama, rate limit | Hop jaringan, titik gagal baru, perlu HA |

### Pola
| Pola | Cara kerja | Risiko utama |
|---|---|---|
| Cache-aside | Aplikasi cek cache, bila miss baca DB lalu isi cache | Data basi sampai TTL; stampede |
| Read-through | Cache yang memuat dari DB | Ketergantungan pada pustaka cache |
| Write-through | Tulis ke cache dan DB sinkron | Latensi tulis naik; cache terisi data tak pernah dibaca |
| Write-behind | Tulis ke cache, DB menyusul asinkron | **Data hilang bila cache jatuh**; urutan tulis; jangan untuk finansial |

### Masalah khas
- **TTL dan invalidasi**: pilih TTL dari toleransi staleness; tambahkan jitter agar kunci tidak kedaluwarsa serentak. Invalidasi eksplisit saat data berubah untuk data kritis.
- **Cache stampede**: banyak permintaan memuat ulang kunci yang sama saat kedaluwarsa. Mitigasi: lock per kunci, request coalescing, refresh lebih awal, TTL berjitter.
- **Hot key**: satu kunci menerima beban tidak wajar. Mitigasi: salinan lokal berumur pendek, replikasi kunci.
- **Penetration**: permintaan ke data yang tidak ada selalu miss dan menekan DB. Mitigasi: cache negatif dengan TTL pendek, bloom filter, validasi input.

### Ketepatan cache
| Parameter | Cara menetapkan |
|---|---|
| Staleness diterima | Dari QAS; contoh: referensi 1 jam, katalog 5 menit, saldo 0 (tidak di-cache) |
| Target hit ratio | Tetapkan per kasus (contoh 90 persen untuk baca berat); hit ratio rendah berarti cache tidak berguna |
| Ukuran | Dari working set data panas, bukan seluruh data; sisakan ruang tumbuh |
| Eviction | LRU umum; pilih TTL-first untuk data berumur; eviction tinggi berarti ukuran kurang |

### Misuse dan deteksinya
| Misuse | Deteksi |
|---|---|
| Cache dijadikan database | Tidak ada TTL, tidak bisa dibangun ulang, data hilang saat restart |
| Hit ratio rendah tetapi cache dipertahankan | Metrik hit ratio di bawah target berminggu-minggu |
| Data basi memicu keputusan salah | Insiden pengguna melihat data lama; uji konsistensi |
| Kunci memuat PII tanpa isolasi | Review kunci dan kode; uji lintas pengguna |
| Tanpa metrik dan alarm | Tidak ada dasbor hit, miss, eviction, memori |

### Keamanan data di cache
- Data sensitif: **TTL pendek**, enkripsi saat transit dan (bila didukung) saat disimpan, akses dibatasi jaringan dan kredensial.
- Kunci jangan memuat PII mentah; gunakan pengenal tak langsung.
- Cache bersama antar tenant: namespace per tenant dan uji isolasi.
- Kredensial cache disimpan di secret manager, bukan di kode.
