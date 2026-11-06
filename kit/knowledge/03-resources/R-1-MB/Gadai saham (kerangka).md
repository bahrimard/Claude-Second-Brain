---
node_id: hub-gadai-saham
node_para: resource
title: Hub gadai saham (kerangka, belum aktif)
type: method
status: draf
source: asumsi
updated: 2026-11-02
summary: Kerangka domain gadai saham (saham sebagai jaminan pinjaman): calon catatan, pemicu membuatnya, dan pertanyaan terbuka. Belum ada isi regulasi atau metode yang diverifikasi.
hub: ya
relates: [Pasar modal, Pemetaan regulasi ke standar dan metode, Tata kelola risiko data dan privasi, Regulasi PDP ITE dan PSTE, QA Lead dan manajemen pengujian, Manajemen risiko berbasis ISO 31000, Skenario uji - normal anomaly dan abnormal flow, Urutan prioritas ITSM - regulasi standar best practice, Pohon keputusan regulasi yang berlaku untuk sistem]
---
## Inti
- **Kerangka contoh bawaan kit** (`source: asumsi`), bukan regulasi terverifikasi. Arsipkan bila tidak relevan (H24).
- **Jangan dibaca bila tugas tidak menyentuh gadai saham**; catatan dibuat just-in-time dan diverifikasi saat dibutuhkan.
- **Langkah pertama: entitas dan izin**, karena menentukan regulator dan aturan berlaku ([[Pohon keputusan regulasi yang berlaku untuk sistem]]).
- **Riset 2026-11-02** di [[Penentuan entitas dan izin untuk gadai saham (tiga jalur)]]: tiga jalur izin (bank, pergadaian, perusahaan efek). **Jalur belum dipilih**; keputusan pemilik dan legal.
- **Jalur 2** untuk barang fisik (kelayakan saham perlu konfirmasi OJK); **jalur 3** (POJK 6/2024) hanya untuk pembelian efek (margin).
- Prioritas [[Urutan prioritas ITSM - regulasi standar best practice]] belum dikonfirmasi berlaku di luar ITSM; catatan APU-PPT **belum tentu berlaku** di sini.

## Detail
### Calon catatan (belum dibuat)
| Id usulan | Isi | Tingkat | Dibuat saat |
|---|---|---|---|
| [[Penentuan entitas dan izin untuk gadai saham (tiga jalur)]] | Entitas dan izin menjadi daftar regulasi berlaku | 1 | **Dibuat 2026-11-02** |
| [[POJK 40-POJK.03-2017 kredit kepada perusahaan efek dengan agunan saham]] | Jalur bank: saham sebagai agunan tambahan | 1 | **Dibuat 2026-11-02**, teks penuh |
| [[POJK 39 Tahun 2024 tentang Pergadaian]] | Jalur perusahaan pergadaian | 1 | **Dibuat 2026-11-02**, diperdalam, dibaca sebagian |
| [[SEOJK 52-SEOJK.05-2017 pergadaian konvensional bagian barang jaminan]] | Aturan turunan lama: kriteria barang jaminan dan rasio | 1 | **Dibuat 2026-11-02**, status berlaku belum dicek |
| [[POJK 29 Tahun 2025 perubahan atas POJK 39 Tahun 2024 tentang Pergadaian]] | Perubahan POJK 39/2024 | 1 | **Dibuat 2026-11-02**, hanya FAQ (R) |
| [[POJK 6 Tahun 2024 pembiayaan transaksi efek dan short selling]] | Jalur perusahaan efek: pembiayaan transaksi efek | 1 | **Dibuat 2026-11-02**, teks penuh dibaca |
| `reg-gadai-...` lain | Satu catatan per aturan baru hasil jalur yang dipilih, dengan `verified` | 1 | Tugas menyentuh pasal |
| `met-gadai-kustodian-rekonsiliasi` | Pencatatan jaminan di kustodian, rekonsiliasi posisi | 1 dan 3 | Merancang alur jaminan |
| `met-gadai-valuasi-ltv-haircut` | Valuasi jaminan, LTV, haircut, konsentrasi | 3 | Merancang produk dan limit |
| `met-gadai-margin-call-likuidasi` | Pemicu, notifikasi, eksekusi, idempotency, rekonsiliasi | 3 | Merancang mesin margin call |
| `met-gadai-corporate-action-suspensi` | Dividen, split, rights, suspensi, batas harga | 3 | Merancang penanganan jaminan |
| `met-gadai-kredit-risiko` | Penilaian kredit (5C), risiko likuiditas, stress test | 3 | Menetapkan kebijakan kredit |
| `met-gadai-testing` | Skenario uji khusus: batas LTV, gap harga, eksekusi ganda | QA | Menyusun test plan |

### Dipakai ulang dari yang sudah ada
PDP ([[Regulasi PDP ITE dan PSTE]]), risiko ([[Manajemen risiko berbasis ISO 31000]]), skenario normal, negatif, abnormal ([[Skenario uji - normal anomaly dan abnormal flow]]), manajemen pengujian ([[QA Lead dan manajemen pengujian]]), penentuan regulasi berlaku ([[Pemetaan regulasi ke standar dan metode]]), tata kelola ([[Tata kelola risiko data dan privasi]]).

### Pertanyaan terbuka (keputusan pemilik dan legal)
1. Entitas dan izin yang dipakai: pilih salah satu dari tiga jalur di [[Penentuan entitas dan izin untuk gadai saham (tiga jalur)]] atau jalur lain yang belum diteliti (pembiayaan, P2P). `TBD`
2. Sumber dana pinjaman (neraca sendiri atau pihak lain). `TBD`
3. Jenis saham yang boleh dijaminkan dan kriterianya. `TBD`
4. Kustodian dan mekanisme pencatatan jaminan. `TBD`
5. Segmen nasabah (ritel atau institusi) dan target go-live. `TBD`

### Cara mengaktifkan anggota
1. Tugas menyentuh gadai saham: baca hub ini, jawab pertanyaan terbuka yang relevan dengan pemilik.
2. Buat catatan anggota (`part_of` ke hub ini, `status: draf`), tambahkan barisnya ke tabel.
3. Catatan regulasi wajib `verified`: tanggal bila teksnya sudah dibaca dari sumber resmi, atau `belum`. Yang `belum` tidak dikutip sebagai fakta.
4. Jalankan `brain.py check`.
