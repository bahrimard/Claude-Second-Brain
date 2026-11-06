---
node_id: met-arsitektur-matriks-skor
node_para: resource
title: Matriks keputusan berbobot untuk arsitektur
type: method
status: aktif
source: rekomendasi
updated: 2026-10-29
summary: Matriks skor berbobot: bobot dari QAS, rubrik 0-5, rumus, gerbang veto, uji sensitivitas, ambang selisih, contoh terhitung dua profil sistem, dan pencatatan hasil sebagai ADR.
part_of: [Arsitektur IT]
relates: [Quality Attribute Scenario dan utility tree, Alur perancangan arsitektur ujung ke ujung, Gaya arsitektur sistem dan jalur evolusinya, Pemilihan jenis database berdasarkan pola akses, Sistem analis - rantai dokumentasi]
depends_on: [Quality Attribute Scenario dan utility tree]
---
## Inti
- Matriks **membantu memperdebatkan angka, bukan selera**: tiap bobot menunjuk QAS, tiap skor menunjuk bukti.
- Urutan wajib: **veto dulu, skor kemudian**. Kandidat yang melanggar veto gugur berapa pun skornya.
- Rumus: **Total = jumlah (bobot x skor)**; **Skor% = Total / (5 x jumlah bobot) x 100**.
- Selisih **kurang dari 5 poin (skala 100) dianggap seri**; seri diputuskan dengan tie-break tertulis atau prototipe, bukan tebakan.
- Selalu **uji sensitivitas**: ubah bobot yang paling diperdebatkan; bila pemenang berganti, keputusan rapuh dan harus dicatat.
- Pemilik menyetujui bobot dan veto **sebelum** skor kandidat diisi; hasil dicatat sebagai ADR berstatus usulan.

## Detail
### Bobot dan rubrik
Bobot 1-5 dari QAS (tabel NB x K di [[Quality Attribute Scenario dan utility tree]]). Skor kandidat 0-5:
| Skor | Arti | Bukti minimal |
|---|---|---|
| 0 | Tidak mampu memenuhi QAS | Batasan teknis diketahui |
| 1 | Hanya dengan upaya di luar kemampuan tim | Estimasi upaya |
| 2 | Memenuhi sebagian, celah besar | Analisis desain |
| 3 | Memenuhi dengan upaya wajar, risiko sedang | Referensi atau PoC kecil |
| 4 | Memenuhi baik dengan pola standar | PoC atau pengalaman tim |
| 5 | Memenuhi dengan margin, terbukti di organisasi | Hasil uji beban atau produksi |

### Gerbang veto
Kriteria wajib dari kepatuhan, keamanan, atau kendala keras. Syarat veto sah: **berasal dari QAS atau regulasi yang berlaku, tertulis, disetujui pemilik**. Veto bukan alat memaksakan preferensi; periksa juga: bila veto dicabut, apakah hasil berubah? Catat jawabannya.

### Ambang dan tie-break
- Selisih juara dan peringkat dua: 5 poin atau lebih = berarti.
- Di bawah 5: tie-break berurutan: (1) risiko pada atribut berbobot 5 lebih kecil, (2) biaya operasi lebih rendah, (3) lebih mudah dibalik, (4) kesiapan tim. Atau lakukan prototipe.

### Contoh terhitung (contoh, angka ilustrasi)
Skor kandidat (dipakai kedua profil; penyederhanaan, pada praktik skor menyesuaikan konteks):
| Kandidat | Perf | Avail | Scal | Sec | Mod | Test | Obs | Cost |
|---|---|---|---|---|---|---|---|---|
| Monolit | 4 | 3 | 2 | 3 | 2 | 3 | 4 | 5 |
| Modular monolith | 4 | 3 | 3 | 3 | 4 | 4 | 4 | 4 |
| SOA | 3 | 4 | 4 | 3 | 3 | 3 | 3 | 2 |
| Microservices | 3 | 5 | 5 | 4 | 5 | 3 | 3 | 1 |
| Nanoservices | 2 | 4 | 5 | 3 | 4 | 2 | 2 | 1 |

(Cost = kemudahan dan kemurahan operasi; skor 5 = paling murah.)

**Profil A: back-office kecil.** Bobot: Perf 2, Avail 3, Scal 1, Sec 4, Mod 4, Test 3, Obs 2, Cost 5; jumlah 24, maksimum 120. Veto V3 (contoh): satu pipeline deploy, tim 6 orang tanpa tim platform; microservices dan nanoservices gugur.
| Kandidat | Total | Skor% | Veto |
|---|---|---|---|
| Monolit | 81 | 67,5 | lolos |
| Modular monolith | 88 | 73,3 | lolos |
| SOA | 71 | 59,2 | lolos |
| Microservices | 82 | 68,3 | gugur V3 |
| Nanoservices | 64 | 53,3 | gugur V3 |

Juara modular monolith; selisih dengan monolit 7/120 = 5,8 poin (berarti), dengan SOA 14,2.
Contoh hitung monolit: 4x2 + 3x3 + 2x1 + 3x4 + 2x4 + 3x3 + 4x2 + 5x5 = 8+9+2+12+8+9+8+25 = 81.

**Profil B: platform pembayaran volume tinggi.** Bobot: Perf 5, Avail 5, Scal 5, Sec 5, Mod 4, Test 3, Obs 4, Cost 2; jumlah 33, maksimum 165. Veto V2 (contoh): pemrosesan transaksi harus bisa di-deploy dan diskalakan terpisah dari modul non-kritis (isolasi kegagalan); monolit dan modular monolith gugur.
| Kandidat | Total | Skor% | Veto |
|---|---|---|---|
| Monolit | 103 | 62,4 | gugur V2 |
| Modular monolith | 117 | 70,9 | gugur V2 |
| SOA | 107 | 64,8 | lolos |
| Microservices | 128 | 77,6 | lolos |
| Nanoservices | 102 | 61,8 | lolos |

Juara microservices; selisih dengan SOA 21/165 = 12,7 poin. Tanpa V2, modular monolith tetap kedua dengan selisih 11/165 = 6,7 poin.

**Uji sensitivitas.**
| Skenario | Hasil |
|---|---|
| A: bobot Scal 1 menjadi 4 (jumlah 27, maks 135) | Modular 97 (71,9), Monolit 87 (64,4), SOA 83 (61,5), Micro 97 (71,9), Nano 79 (58,5). Modular menang atas monolit 10/135 = 7,4 poin. Tanpa V3, microservices **seri** dengan modular: keputusan A bergantung pada veto tim kecil; catat sebagai asumsi dan tinjau bila tim tumbuh |
| B: bobot Cost 2 menjadi 5 (jumlah 36, maks 180) | Micro 131 (72,8), SOA 113 (62,8), Nano 105 (58,3); juara tetap microservices dengan selisih 10,0 poin. Tanpa V2: Modular 129 (71,7), selisih dengan Micro hanya 1,1 poin, **seri** |

Kesimpulan B: pilihan microservices kuat terhadap bobot, tetapi bergantung pada veto V2; V2 harus benar-benar didukung QAS isolasi kegagalan.

### Mencatat sebagai ADR (status usulan)
```
ADR: judul keputusan
Status: usulan (diterima setelah persetujuan pemilik)
Konteks: QAS yang relevan dan kendala
Kandidat dan veto: daftar, yang gugur beserta alasannya
Bobot dan skor: tabel, rumus, tanggal, penilai
Sensitivitas: skenario yang diuji dan hasilnya
Keputusan: pilihan dan alasan tie-break bila seri
Konsekuensi: manfaat, risiko, asumsi yang harus dipantau
Pemilik dan tanggal tinjau ulang
```

### Anti-pattern
Bobot disetel mundur; skor tanpa bukti; semua kandidat dinilai oleh satu orang; menjumlah atribut yang sama dua kali; menghilangkan veto saat pilihan favorit gugur.
