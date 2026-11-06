---
node_id: met-data-governance-dama
node_para: resource
title: Tata kelola data berbasis DAMA-DMBOK
type: method
status: aktif
source: rekomendasi
updated: 2026-10-29
summary: Kerangka DAMA-DMBOK ringkas: area pengetahuan, peran owner, steward, custodian, klasifikasi, kualitas, katalog, lineage, retensi, akses; tata kelola data harus ada sebelum analitik.
part_of: [Tata kelola risiko data dan privasi]
relates: [Data engineering - pipeline pemodelan kualitas, Analisis dan sains data - alur kerja, Privacy by design RoPA dan DPIA, Metode arsip rotasi dan siklus hidup data, ISO 27001 2022 Annex A kontrol]
---
## Inti
- DAMA-DMBOK mengelompokkan manajemen data dalam **sebelas area pengetahuan**; **tata kelola data (data governance) adalah pusat yang mengendalikan sepuluh lainnya**.
- Tiga peran inti: **data owner** (akuntabel atas keputusan), **data steward** (menegakkan definisi dan kualitas), **data custodian** (mengoperasikan penyimpanan dan keamanan teknis).
- **Tata kelola data sebelum analitik**: model dan dashboard di atas data tanpa pemilik dan definisi menghasilkan angka yang diperdebatkan.
- Fondasi minimum: kamus data bisnis, klasifikasi, pemilik per domain data, aturan kualitas, katalog, kebijakan retensi, kebijakan akses.
- Mulai dari **domain data kritis** (mis. nasabah, transaksi, merchant), bukan seluruh data sekaligus.
- Privasi adalah irisan: data pribadi harus terklasifikasi dan terpetakan; lihat [[Privacy by design RoPA dan DPIA]].

## Detail
### Area pengetahuan (DAMA-DMBOK v2)
| Area | Fokus |
|---|---|
| Data Governance | Kebijakan, peran, keputusan, forum |
| Data Architecture | Model dan arah arsitektur data |
| Data Modeling and Design | Model konseptual sampai fisik |
| Data Storage and Operations | Basis data, operasi, pemulihan |
| Data Security | Kerahasiaan, integritas, akses |
| Data Integration and Interoperability | Perpindahan dan pertukaran data |
| Document and Content Management | Dokumen dan konten tak terstruktur |
| Reference and Master Data | Data acuan dan data induk satu versi benar |
| Data Warehousing and BI | Gudang data, pelaporan |
| Metadata | Definisi, katalog, lineage |
| Data Quality | Ukuran dan perbaikan kualitas |

### Peran
| Peran | Memutuskan | Tidak melakukan |
|---|---|---|
| Data owner | Klasifikasi, siapa boleh akses, tingkat kualitas yang diterima, retensi | Mengoperasikan basis data |
| Data steward | Definisi istilah, aturan kualitas, penyelesaian isu data | Menyetujui akses sendirian |
| Data custodian | Implementasi teknis: backup, enkripsi, kontrol akses | Menentukan siapa berhak (itu owner) |
| Komite data governance | Kebijakan lintas domain, sengketa antar owner | Pekerjaan harian |

### Klasifikasi data (contoh tingkat)
| Tingkat | Contoh | Kendali minimum |
|---|---|---|
| Publik | Brosur produk | Persetujuan publikasi |
| Internal | Prosedur kerja | Akses karyawan |
| Rahasia | Data nasabah, data transaksi | Akses berbasis peran, enkripsi, log akses |
| Sangat rahasia | Kunci kriptografi, kredensial | Pemisahan tugas, HSM atau setara, akses terbatas |
Nama tingkat boleh disesuaikan; yang penting tiap tingkat punya kendali tertulis. Sejalan dengan kontrol di [[ISO 27001 2022 Annex A kontrol]].

### Kualitas data
Dimensi yang lazim diukur: akurasi, kelengkapan, konsistensi, ketepatan waktu, validitas, keunikan. Tiap aturan punya **ambang dan pemilik** (contoh: kelengkapan nomor identitas 99 persen, ambang contoh). Ukur di titik masuk dan di gudang data; perbaiki di sumber, bukan hanya di laporan.

### Katalog dan lineage
- Katalog: setiap dataset punya nama, definisi bisnis, pemilik, klasifikasi, sumber, frekuensi pembaruan.
- Lineage: jejak dari sumber ke laporan; wajib untuk angka yang dilaporkan ke pihak eksternal dan untuk analisis dampak perubahan skema.

### Retensi dan akses
| Hal | Aturan kerja |
|---|---|
| Retensi | Per kelas data, mengikuti regulasi yang berlaku dan kebutuhan bisnis; akhiri dengan penghapusan atau anonimisasi terdokumentasi; lihat [[Metode arsip rotasi dan siklus hidup data]] |
| Akses | Prinsip hak minimum, persetujuan owner, tinjau berkala (contoh: per semester), pencabutan saat mutasi |
| Pemakaian sekunder | Perlu pemeriksaan kesesuaian tujuan sebelum data dipakai analitik |

### Urutan penerapan
1. Pilih domain kritis dan tetapkan owner.
2. Susun kamus istilah dan klasifikasi.
3. Tetapkan aturan kualitas dan ukur garis dasar.
4. Bangun katalog dan lineage untuk dataset kritis.
5. Hubungkan ke pipeline di [[Data engineering - pipeline pemodelan kualitas]] dan analitik di [[Analisis dan sains data - alur kerja]].

### Anti-pattern
- Pemilik data ditunjuk dari tim TI semata, bukan bisnis.
- Membangun data lake lebih dulu, tata kelola belakangan.
- Katalog dibuat sekali dan tak dirawat.
- Satu definisi istilah berbeda per laporan.
- Hak akses tidak pernah dicabut.
