# Matriks Kontrol — [Ruang Lingkup / Sistem / Periode]

> Berbasis metode di hub IT compliance (kerangka kontrol dan pemetaan, bukti dan continuous
> compliance). Satu kontrol internal dipetakan ke banyak kerangka dan satu bukti dipakai ulang.
> **Pemetaan ke kerangka berlisensi ditulis dengan nomor kontrol dari sumber resmi atau dari catatan
> kit yang bernomor; jangan menyalin teks standar dan jangan menebak nomor.** Nilai `TBD` harus
> dipastikan, bukan diisi karangan.
> **Kolom kecocokan bukan pernyataan patuh.** Penentuan patuh milik pejabat kepatuhan dan hukum.

| Item | Isi |
|---|---|
| Versi / tanggal / penyusun | |
| Ruang lingkup (sistem, unit, entitas) | |
| Kerangka yang dipetakan (versi dan tanggal berlaku) | ☐ ISO/IEC 27001:2022 ☐ PCI DSS (…) ☐ SOC 2 TSC (…) ☐ NIST CSF (…) ☐ ISO/IEC 27701 (…) ☐ ISO 22301 (…) ☐ Regulasi (id catatan kit) |
| Persetujuan | Pemilik program, kepatuhan, keamanan informasi (nama, tanggal) |

**Skala kecocokan (usulan):** Penuh · Sebagian · Tidak ada · Tidak berlaku (alasan)
**Frekuensi uji (usulan, sesuaikan dengan risiko):** Berkelanjutan (otomatis) · Bulanan · Triwulanan · Semesteran · Tahunan

## A. Matriks kontrol
| ID kontrol | Judul dan tujuan kontrol (kata sendiri) | Jenis (pencegahan / deteksi / korektif; manual / otomatis) | Pemilik kontrol | Penguji lini 1 | Frekuensi uji | Bukti (jenis, sumber, lokasi) | Pemilik bukti | Risiko terkait (ID register risiko) | Kewajiban terkait (ID register kewajiban) | Kerangka 1: ref (kecocokan) | Kerangka 2: ref (kecocokan) | Kerangka 3: ref (kecocokan) | Kerangka 4: ref (kecocokan) | Status hasil uji terakhir | Tanggal uji | Catatan |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

## B. Celah pemetaan
| ID kontrol atau butir kerangka | Kerangka | Jenis celah (tidak ada kontrol / kontrol sebagian / bukti kurang / ruang lingkup berbeda) | Rencana tindakan | Pemilik | Tenggat | Status |
|---|---|---|---|---|---|---|

## C. Kekhususan per kerangka (yang tidak terpetakan satu-ke-satu)
| Kerangka | Kekhususan (mis. ruang lingkup lingkungan data kartu, periode pengamatan laporan atestasi, profil target) | Perlakuan | Pemilik |
|---|---|---|---|

## D. Hasil uji dan pengecualian
| ID kontrol | Tanggal uji | Penguji (lapis 1 / 2 / 3) | Hasil (lulus / gagal / sebagian) | Pengecualian (alasan, disetujui oleh, kedaluwarsa) | Tindak lanjut dan tenggat |
|---|---|---|---|---|---|

## E. Catatan perubahan matriks
| Tanggal | Versi | Perubahan (kontrol baru, ubah, hapus; versi kerangka berubah) | Oleh | Disetujui oleh |
|---|---|---|---|---|

Panduan pengisian:
- **Satu kontrol internal, banyak pemetaan.** Tulis kontrol dari sisi operasi kita dulu, lalu petakan ke kerangka; jangan menulis kontrol mengikuti redaksi satu standar.
- **Setiap kontrol punya pemilik, frekuensi uji, dan bukti yang dapat diambil.** Kontrol tanpa bukti dianggap belum berjalan.
- **Catat versi kerangka** di header dan tinjau pemetaan saat versi berubah.
- **Kecocokan "Penuh" butuh alasan singkat**; "Sebagian" masuk ke bagian B.
- **Kewajiban regulasi dihubungkan lewat ID register kewajiban**, bukan disalin teksnya; kewajiban tanpa kontrol adalah celah.
- **Hasil uji lini 1 ditinjau lini 2**; kontrol berisiko tinggi diuji ulang independen.
