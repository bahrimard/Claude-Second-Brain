---
node_id: std-iso27001-ringkasan
node_para: resource
title: ISO/IEC 27001:2022 ringkasan ISMS
type: standard
status: aktif
source: rekomendasi
updated: 2026-10-29
summary: Tujuan ISMS, struktur ISO/IEC 27001:2022 (klausul 4-10 dan Annex A), siklus PDCA, 27001 lawan 27002, Statement of Applicability, dan alur menuju sertifikasi.
part_of: [ISO 27001]
relates: [ISO 27001 klausul 4 sampai 10, ISO 27001 2022 Annex A kontrol, Keluarga standar ISO dan PCI DSS terkait, Manajemen risiko berbasis ISO 31000, COBIT 2019 dan TOGAF]
verified: 2026-11-05
---
## Inti
- **ISO/IEC 27001 adalah persyaratan ISMS**: yang diaudit sistem manajemennya (proses, kebijakan, bukti operasi), bukan satu produk atau aplikasi.
- **Klausul 4 sampai 10 wajib semuanya**; **Annex A** adalah daftar kontrol rujukan yang dipilih dari asesmen risiko.
- Edisi 2022: **93 kontrol dalam 4 tema** (organisasional, orang, fisik, teknologi); edisi 2013: 114 kontrol dalam 14 domain.
- **27001 = persyaratan, bisa disertifikasi; 27002 = panduan kontrol, tidak disertifikasi.**
- **Statement of Applicability (SoA)**: seluruh kontrol Annex A, status berlaku atau tidak, alasan, dan status implementasi.
- Sertifikat berlaku tiga tahun dengan audit surveilans berkala (umumnya tahunan) dan resertifikasi di ujung siklus.
- Untuk bank dan PJP: **melengkapi, tidak menggantikan** kewajiban regulasi; dipakai sebagai kerangka sistematis.

## Detail
### Tujuan ISMS
Menjaga kerahasiaan, integritas, dan ketersediaan informasi dengan pendekatan berbasis risiko dan perbaikan berkelanjutan. Intinya: organisasi menentukan risiko sendiri, memilih kontrol yang proporsional, lalu membuktikan kontrol itu berjalan.

### Siklus PDCA dalam klausul
| Fase | Klausul | Contoh keluaran |
|---|---|---|
| Plan | 4, 5, 6, 7 | Ruang lingkup, kebijakan, register risiko, SoA, rencana perlakuan risiko |
| Do | 8 | Penerapan kontrol, asesmen risiko berkala, perlakuan risiko berjalan |
| Check | 9 | Metrik, audit internal, tinjauan manajemen |
| Act | 10 | Tindakan korektif, perbaikan berkelanjutan |

### 27001 lawan 27002
| Aspek | 27001 | 27002 |
|---|---|---|
| Sifat | Persyaratan (shall) | Panduan (should) |
| Disertifikasi | Ya | Tidak |
| Isi | Klausul 4-10 + Annex A ringkas | Penjelasan tiap kontrol, tujuan, panduan, atribut |
| Dipakai untuk | Membangun dan mengaudit ISMS | Merancang cara menerapkan kontrol |

### Alur menuju sertifikasi
1. **Gap analysis** terhadap klausul dan Annex A.
2. **Penentuan ruang lingkup** (lokasi, sistem, unit, antarmuka). Ruang lingkup terlalu sempit untuk "lolos cepat" sering ditolak pelanggan dan regulator.
3. **Asesmen risiko** dan rencana perlakuan risiko (lihat [[Manajemen risiko berbasis ISO 31000]] untuk metode risiko yang lebih luas).
4. **SoA** dan penyusunan informasi terdokumentasi.
5. **Implementasi kontrol** dan pengumpulan bukti operasi (rekaman, log, tiket).
6. **Audit internal** lalu **tinjauan manajemen** (keduanya wajib sebelum audit sertifikasi).
7. **Audit sertifikasi tahap 1** (kesiapan dokumen) dan **tahap 2** (efektivitas implementasi).
8. **Surveilans** tahunan dan resertifikasi.

Rule of thumb: beri jeda cukup antara implementasi dan audit sertifikasi agar ada rekaman operasi (contoh: beberapa bulan, bergantung pada frekuensi kontrol).

### Versi 2013 lawan 2022 (garis besar)
| Aspek | 2013 | 2022 |
|---|---|---|
| Jumlah kontrol | 114 | 93 |
| Pengelompokan | 14 domain (A.5 sampai A.18) | 4 tema (5 sampai 8) |
| Kontrol baru | - | 11 kontrol baru, mis. threat intelligence, layanan cloud, kesiapan TIK untuk kesinambungan, manajemen konfigurasi, penghapusan informasi, data masking, DLP, pemantauan, web filtering, pengkodean aman |
| Klausul | Struktur HLS | Struktur sama, penyesuaian kecil (mis. perencanaan perubahan, istilah) |

### Amandemen 2024
Amandemen 2024 terkait perubahan iklim (menambah pertimbangan relevansi isu iklim pada konteks organisasi dan pihak berkepentingan) **PERLU DIVERIFIKASI** wording dan tanggal efektifnya ke dokumen resmi sebelum dipakai sebagai dasar audit.

### Kapan dipakai dan kapan jangan
- **Pakai** bila klien, mitra, atau regulator meminta bukti tata kelola keamanan terstandar, atau bila tim ingin satu kerangka lintas produk.
- **Jangan** mengejar sertifikat hanya sebagai stempel: tanpa kepemilikan manajemen dan bukti operasi, ISMS menjadi tumpukan dokumen (anti-pattern paling umum).
- Hubungkan dengan kontrol teknis di [[ISO 27001 2022 Annex A kontrol]] dan persyaratan di [[ISO 27001 klausul 4 sampai 10]]; standar terkait lain di [[Keluarga standar ISO dan PCI DSS terkait]].

Ringkasan dari pengetahuan umum, belum dicocokkan ke teks resmi berlisensi. Rujuk dokumen resmi untuk audit atau sertifikasi.

## Verifikasi (2026-11-05)
Klaim yang dikutip dicek ke sumber resmi atau sumber sekunder yang konsisten. Isi praktik umum dalam catatan ditulis dari praktik umum, bukan dikutip dari standar.
- ISO/IEC 27001:2022 (93 kontrol Annex A)
- ISO 31000:2018
- COBIT 2019
