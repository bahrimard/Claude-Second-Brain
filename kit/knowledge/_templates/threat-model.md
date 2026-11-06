# Threat Model STRIDE: {nama-sistem}

<!-- Analisis ancaman berbasis STRIDE. Jalankan saat desain dan tiap perubahan arsitektur besar. Tulis konkret dan bisa ditindaklanjuti. Template ini bukan catatan graf. Jangan menulis secret atau kredensial. -->

- Versi: {x.y}
- Penulis dan peninjau: {nama}
- Tanggal: {YYYY-MM-DD}
- Ruang lingkup: {komponen dan alur yang dianalisis}

## 1. Aset
<!-- Apa yang layak dilindungi. Beri tingkat klasifikasi. -->
| ID | Aset | Alasan berharga | Klasifikasi (publik / internal / rahasia) |
|---|---|---|---|
| A-{1} | {data atau fungsi} | {dampak bila bocor, rusak, atau hilang} | {tingkat} |

## 2. Batas kepercayaan
<!-- Garis tempat tingkat kepercayaan berubah, mis. internet ke aplikasi, aplikasi ke basis data, tenant ke tenant. -->
| ID | Batas | Sisi tidak tepercaya | Sisi tepercaya |
|---|---|---|---|
| TB-{1} | {nama batas} | {pihak} | {pihak} |

## 3. Aliran data
```mermaid
flowchart LR
    Pengguna -->|permintaan| Gerbang
    Gerbang --> Aplikasi
    Aplikasi --> Basisdata
```
| ID | Dari | Ke | Data | Melintasi batas | Perlindungan di jalur |
|---|---|---|---|---|---|
| DF-{1} | {sumber} | {tujuan} | {jenis data} | {TB-1} | {enkripsi, autentikasi} |

## 4. Tabel ancaman
<!-- STRIDE: S spoofing (menyamar), T tampering (mengubah), R repudiation (menyangkal), I information disclosure (membocorkan), D denial of service (melumpuhkan), E elevation of privilege (menaikkan hak). Dampak dan kemungkinan: T/S/R. Sisa risiko = risiko setelah kontrol. -->
| ID | STRIDE | Deskripsi ancaman | Dampak | Kemungkinan | Kontrol | Sisa risiko | Pemilik |
|---|---|---|---|---|---|---|---|
| T-{1} | {S} | {siapa melakukan apa pada aset/aliran mana} | {T/S/R} | {T/S/R} | {kontrol yang ada atau direncanakan} | {T/S/R} | {nama} |
| T-{2} | {T} | {deskripsi} | {T/S/R} | {T/S/R} | {kontrol} | {T/S/R} | {nama} |

<!-- Pemeriksaan kelengkapan: tiap aliran data dan tiap batas kepercayaan diperiksa terhadap keenam kategori STRIDE. -->

## 5. Keputusan
| ID ancaman | Keputusan (mitigasi / terima / alihkan / hindari) | Alasan | Tenggat | Tautan ADR atau tiket |
|---|---|---|---|---|
| T-{1} | {keputusan} | {alasan} | {YYYY-MM-DD} | {adr-NNN-judul} |

Risiko yang diterima harus disetujui pemilik proyek.

## 6. Tinjau ulang
Tinjau ulang bila: {komponen baru, batas kepercayaan baru, insiden, perubahan ketergantungan, jadwal berkala setiap {N} bulan}.
