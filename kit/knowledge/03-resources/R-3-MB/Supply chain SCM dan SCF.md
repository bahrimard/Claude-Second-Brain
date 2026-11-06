---
node_id: hub-supply-chain
node_para: resource
title: Hub supply chain - SCM dan SCF (kerangka, belum aktif)
type: method
status: draf
source: asumsi
updated: 2026-11-02
summary: Kerangka domain supply chain management (operasional) dan supply chain financing (pembiayaan): dua jalur, calon catatan, pemicu, dan pertanyaan terbuka. Belum ada isi regulasi atau metode terverifikasi.
hub: ya
relates: [Pemetaan regulasi ke standar dan metode, Tata kelola risiko data dan privasi, Regulasi PDP ITE dan PSTE, Regulasi Bank Indonesia untuk PJP, QA Lead dan manajemen pengujian, Manajemen risiko berbasis ISO 31000, Sistem analis - kontrak API contract-first, Tata kelola data berbasis DAMA-DMBOK, Skenario uji - normal anomaly dan abnormal flow, Urutan prioritas ITSM - regulasi standar best practice, Pohon keputusan regulasi yang berlaku untuk sistem]
---
## Inti
- **Contoh bawaan kit**; kerangka dari pengetahuan umum (`source: asumsi`).
- **Dua jalur**: A. SCM operasional; B. SCF (bergantung pada data A).
- **Jalur B: tentukan entitas dan izin dulu** ([[Pohon keputusan regulasi yang berlaku untuk sistem]]).
- **Riset 2026-11-02**: [[Penentuan model bisnis dan izin untuk supply chain financing]]. Asumsi: platform netral, pendana berizin; platform tampak masuk [[POJK 40 Tahun 2024 layanan pendanaan bersama berbasis TI (LPBBTI)]]. SCF dipetakan ke [[POJK 35-POJK.05-2018 perusahaan pembiayaan (anjak piutang)]]. [[POJK 3 Tahun 2024 tentang Penyelenggaraan Inovasi Teknologi Sektor Keuangan (ITSK)]] bukan jalur ringan. **Jalur belum diputuskan.**
- Prioritas: [[Urutan prioritas ITSM - regulasi standar best practice]] (hanya ITSM).
- **Hipotesis** belum diuji: bukti pengiriman untuk validasi invoice.

## Detail
### Calon catatan jalur A: SCM operasional (belum dibuat)
| Id usulan | Isi | Tingkat | Dibuat saat |
|---|---|---|---|
| `met-scm-model-scor` | Kerangka proses rantai pasok (model SCOR) | 3 | Memetakan proses |
| `met-scm-inventori-wms-tms` | Inventori, gudang, transportasi | 3 | Merancang sistem operasional |
| `met-scm-traceability-gs1` | Penelusuran barang dan identifikasi standar | 2 | Ada kebutuhan lacak barang |
| `met-scm-integrasi-edi-api` | Pertukaran data antar-mitra (EDI, API) | 3 | Mengintegrasikan mitra |
| `met-scm-data-master-kualitas` | Master data produk dan mitra, kualitas data | 3 | Merancang data |
| `std-iso28000-ringkasan` | Keamanan rantai pasok (ringkasan standar) | 2 | Ada tuntutan pasar atau mitra |

### Calon catatan jalur B: SCF (belum dibuat)
| Id usulan | Isi | Tingkat | Dibuat saat |
|---|---|---|---|
| [[Penentuan model bisnis dan izin untuk supply chain financing]] | Model bisnis dan izin menjadi daftar regulasi berlaku | 1 | **Dibuat 2026-11-02** |
| [[POJK 35-POJK.05-2018 perusahaan pembiayaan (anjak piutang)]] | Anjak piutang dan perusahaan pembiayaan | 1 | **Dibuat 2026-11-02**, dibaca sebagian |
| [[POJK 40 Tahun 2024 layanan pendanaan bersama berbasis TI (LPBBTI)]] | Platform pendanaan bersama (LPBBTI) | 1 | **Dibuat 2026-11-02**, dibaca sebagian |
| [[POJK 3 Tahun 2024 tentang Penyelenggaraan Inovasi Teknologi Sektor Keuangan (ITSK)]] | Payung inovasi teknologi sektor keuangan dan sandbox | 1 | **Dibuat 2026-11-02**, bab awal dibaca |
| [[POJK 11-POJK.03-2022 penyelenggaraan TI oleh bank umum (penyedia jasa TI)]] | TI bank dan penggunaan penyedia jasa TI (jalur bank) | 1 | **Dibuat 2026-11-02**, BAB VI dibaca |
| `reg-scf-...` lain | Satu catatan per aturan hasil jalur yang dipilih, dengan `verified` | 1 | Tugas menyentuh pasal |
| `met-scf-model-pembiayaan` | Model pembiayaan (invoice financing, reverse factoring, dan lain-lain) dan perbedaannya | 3 | Memilih produk |
| `met-scf-verifikasi-invoice` | Keabsahan invoice, pencegahan pembiayaan ganda | 3 | Merancang alur pendanaan |
| `met-scf-anchor-supplier-kredit` | Risiko anchor dan supplier, limit, konsentrasi | 3 | Menetapkan kebijakan kredit |
| `met-scf-dokumen-elektronik` | E-invoice, tanda tangan dan meterai elektronik, pengalihan piutang | 1 dan 3 | Merancang dokumen dan kontrak |
| `met-scf-rekonsiliasi-pembayaran` | Pencairan, pelunasan, rekonsiliasi, kaitan ke jalur pembayaran | 3 | Merancang aliran dana |
| `met-scf-testing` | Skenario uji: invoice ganda, anchor gagal bayar, pelunasan parsial | QA | Menyusun test plan |

### Dipakai ulang dari yang sudah ada
PDP ([[Regulasi PDP ITE dan PSTE]]), jalur pembayaran bila memakai SNAP ([[Regulasi Bank Indonesia untuk PJP]]), kontrak API ([[Sistem analis - kontrak API contract-first]]), tata kelola data ([[Tata kelola data berbasis DAMA-DMBOK]]), risiko ([[Manajemen risiko berbasis ISO 31000]]), skenario uji ([[Skenario uji - normal anomaly dan abnormal flow]]), manajemen pengujian ([[QA Lead dan manajemen pengujian]]), penentuan regulasi ([[Pemetaan regulasi ke standar dan metode]]), tata kelola ([[Tata kelola risiko data dan privasi]]).

### Pertanyaan terbuka (keputusan pemilik dan legal)
1. Peran platform: **netral** (arahan 2026-11-02); sisa: dipimpin anchor atau independen penuh. `TBD`
2. Model pembiayaan awal; sumber dana: **pendana institusi berizin saja** (arahan 2026-11-02), institusi mana `TBD`
3. Entitas dan izin untuk jalur B. `TBD`
4. Industri atau komoditas sasaran dan siapa anchor pertama. `TBD`
5. ERP atau sistem anchor yang harus diintegrasikan. `TBD`
6. Apakah jalur A dibangun sendiri atau memakai sistem mitra. `TBD`

### Cara mengaktifkan anggota
1. Tugas menyentuh supply chain: baca hub ini, jawab pertanyaan terbuka yang relevan dengan pemilik.
2. Buat catatan anggota (`part_of` ke hub ini, `status: draf`), tambahkan barisnya ke tabel.
3. Catatan regulasi wajib `verified`: tanggal bila teksnya sudah dibaca dari sumber resmi, atau `belum`. Yang `belum` tidak dikutip sebagai fakta.
4. Jalankan `brain.py check`.
