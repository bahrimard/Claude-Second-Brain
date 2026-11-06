---
node_id: met-arsitektur-alur-perancangan
node_para: resource
title: Alur perancangan arsitektur ujung ke ujung
type: method
status: aktif
source: rekomendasi
updated: 2026-10-29
summary: Alur ujung ke ujung perancangan arsitektur dari analisa bisnis sampai dokumentasi; tiap langkah punya masukan, keluaran, pelaku, gerbang keputusan, dan tiga titik persetujuan pemilik.
part_of: [Arsitektur IT]
relates: [Quality Attribute Scenario dan utility tree, Matriks keputusan berbobot untuk arsitektur, Analisis kebutuhan dari bisnis ke spesifikasi, Sistem analis - rantai dokumentasi, Gaya arsitektur sistem dan jalur evolusinya]
depends_on: [Analisis kebutuhan dari bisnis ke spesifikasi]
---
## Inti
- Arsitektur adalah **rantai keputusan yang dapat ditelusuri**: kebutuhan bisnis -> NFR -> QAS -> skor -> gaya -> keputusan teknis -> ADR -> dokumen. Putus satu mata rantai, keputusan jadi opini.
- **Jangan pilih teknologi sebelum QAS terukur ada.** Memilih microservices, database, atau cache di awal adalah anti-pattern paling umum.
- Tiap langkah punya **gerbang**: syarat tertulis untuk lanjut. Gagal berarti kembali ke langkah yang disebut, bukan lanjut dengan asumsi diam-diam.
- **Tiga persetujuan pemilik**: (1) ruang lingkup dan kebutuhan, (2) bobot atribut dan veto sebelum kandidat diskor, (3) ADR dari usulan menjadi diterima.
- Bobot disetujui **sebelum** kandidat diskor, agar bobot tidak disetel mundur demi membenarkan pilihan yang sudah disukai.
- Keluaran akhir selalu ADR berstatus **usulan** sampai pemilik menyetujui; dokumentasi mengikuti ADR yang diterima.

## Detail
| # | Langkah | Masukan | Keluaran | Pelaku | Gerbang (boleh lanjut bila) |
|---|---|---|---|---|---|
| 1 | Analisa bisnis dan konteks | Tujuan bisnis, proses, pemangku kepentingan, sistem eksisting, regulasi yang berlaku, anggaran dan tenggat | Konteks, batas sistem, kendala wajib, daftar pemangku | Analis bisnis, pemilik | Batas sistem tertulis; kendala wajib (kepatuhan, tenggat, anggaran) terdaftar. **Persetujuan pemilik 1** |
| 2 | Kebutuhan fungsional dan non-fungsional | Konteks dari langkah 1; teknik di [[Analisis kebutuhan dari bisnis ke spesifikasi]] | Daftar FR dan NFR | Analis, arsitek, pemilik | Tiap FR terhubung ke tujuan bisnis; tiap NFR berangka atau ditandai "belum diketahui" beserta asumsinya. Kata "cepat", "aman" tanpa angka ditolak |
| 3 | Terjemahan ke QAS dan utility tree | NFR | QAS terprioritas (lihat [[Quality Attribute Scenario dan utility tree]]) | Arsitek, pemilik, keamanan, operasi | Minimal satu QAS untuk tiap atribut berbobot 4-5; semua QAS punya ukuran respons |
| 4 | Skor berbobot (matriks) | QAS, daftar kandidat, kriteria veto | Bobot, veto, skor, uji sensitivitas (lihat [[Matriks keputusan berbobot untuk arsitektur]]) | Arsitek, tim teknis | Veto tercatat; selisih skor mencapai ambang atau tie-break tercatat; sensitivitas diuji. **Persetujuan pemilik 2** atas bobot dan veto, diminta sebelum skor kandidat diisi |
| 5 | Pilihan gaya arsitektur | Hasil matriks, kesiapan tim dan DevOps | Gaya terpilih, batas komponen awal | Arsitek | Lolos heuristik "cukup tanpa microservices" di [[Gaya arsitektur sistem dan jalur evolusinya]]; kesiapan tim dinilai tertulis |
| 6 | Pilihan data, cache, komunikasi, zona | Gaya terpilih, QAS | Keputusan per aspek: [[Pemilihan jenis database berdasarkan pola akses]], [[Metode caching - kapan di mana dan batasnya]], [[Metode komunikasi sinkron dan asinkron]], [[Metode arsitektur notifikasi]], [[Metode zona jaringan dan lapis gateway]], [[Metode high availability dan scaling]], [[Metode arsip rotasi dan siklus hidup data]] | Arsitek, DBA, keamanan, operasi | Tiap keputusan menunjuk QAS yang dilayani; keputusan material diskor dengan matriks yang sama; tidak ada aspek yang bertentangan dengan veto |
| 7 | ADR berstatus usulan | Keputusan langkah 5-6 | Satu ADR per keputusan material | Arsitek | ADR memuat konteks, alternatif, skor, veto, sensitivitas, konsekuensi, pemilik, tanggal tinjau. **Persetujuan pemilik 3**: usulan menjadi diterima |
| 8 | Dokumentasi | ADR diterima | Dokumen arsitektur, diagram, runbook (lihat [[Sistem analis - rantai dokumentasi]]) | Arsitek, tim | Dokumen konsisten dengan ADR diterima; telaah sejawat selesai; jadwal tinjau ulang ditetapkan |

### Jalur kembali bila gerbang gagal
| Gejala | Kembali ke |
|---|---|
| NFR tidak bisa diukur | Langkah 2, tanyakan ke pemilik atau tandai asumsi |
| Bobot dan veto ditolak pemilik | Langkah 3, perbaiki prioritas |
| Semua kandidat gugur veto | Langkah 2: kebutuhan terlalu ketat atau kandidat belum lengkap |
| Skor seri dan tie-break tidak meyakinkan | Langkah 4, lakukan prototipe atau uji beban kecil |
| Pemilik menolak ADR | Langkah 4-6 sesuai alasan penolakan |

### Aturan praktis
- **Waktu**: langkah 1-4 sering memakan 30-40% upaya perancangan awal (heuristik, bukan aturan). Jangan memangkasnya demi cepat coding.
- **Pelaku wajib**: keamanan dan operasi ikut di langkah 3 dan 6, bukan baru di review akhir.
- **Anti-pattern**: ADR ditulis setelah implementasi untuk membenarkan; bobot diisi sendiri oleh arsitek tanpa pemilik; satu orang memegang semua peran tanpa telaah sejawat.
- **Iterasi**: arsitektur bukan satu putaran. Setelah rilis pertama, ulangi langkah 3-7 untuk keputusan yang QAS-nya berubah.
