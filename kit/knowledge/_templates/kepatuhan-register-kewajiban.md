# Register Kewajiban Kepatuhan — [Entitas / Unit / Periode]

> Berbasis metode di hub IT compliance (register kewajiban dan perubahan regulasi). Satu baris = satu
> kewajiban yang dapat ditindaklanjuti, bukan satu peraturan. **Isi ringkasan dari teks resmi atau dari
> catatan regulasi yang `verified`, jangan dari ingatan.** Nilai `TBD` harus dipastikan dengan pejabat
> kepatuhan dan hukum, jangan diisi dengan angka karangan.
> **Kolom "Status" bukan pernyataan patuh.** Penentuan patuh atau tidak patuh milik pejabat kepatuhan dan hukum.

| Item | Isi |
|---|---|
| Versi / tanggal / penyusun | |
| Entitas dan izin yang berlaku | ☐ Bank umum ☐ Penyelenggara pembayaran (paket …) ☐ Entitas OJK non-bank (…) ☐ Lainnya |
| Pemilik register | Nama, peran |
| Persetujuan | Pejabat kepatuhan, hukum (nama, tanggal) |
| Frekuensi tinjauan register | ☐ Bulanan ☐ Triwulanan ☐ Saat ada perubahan regulasi |

**Skala status (usulan, sesuaikan):** Belum dinilai · Dalam penilaian · Dikonfirmasi berlaku · Tidak berlaku (alasan, disetujui hukum) · Perlu keputusan hukum
**Skala keandalan sumber:** Teks resmi dibaca · Ringkasan resmi · Sekunder atau belum terverifikasi

## A. Register kewajiban
| ID | Sumber (peraturan, id catatan di kit, bagian) | Keandalan sumber (tanggal `verified`) | Ringkasan kewajiban (kata sendiri) | Berlaku untuk (produk / unit / sistem) | Pemilik kewajiban | Kontrol terkait (ID matriks kontrol) | Bukti (jenis, lokasi, pemilik) | Tenggat atau frekuensi (dari sumber) | Status | Tanggal tinjauan terakhir | Tinjauan berikutnya | Catatan / keputusan terbuka |
|---|---|---|---|---|---|---|---|---|---|---|---|---|

## B. Keputusan terbuka (perlu kepatuhan dan hukum)
| ID | Pertanyaan (mis. dua aturan, dua tenggat; atau berlaku-tidaknya aturan bagi entitas) | Opsi dan rekomendasi | Pemilik | Batas waktu keputusan | Keputusan dan tanggal | Penyetuju |
|---|---|---|---|---|---|---|

## C. Catatan perubahan regulasi
| Tanggal deteksi | Sumber perubahan (peraturan baru, perubahan, pencabutan, putusan, panduan) | Id catatan di kit yang terdampak | Kewajiban yang berubah (ID register) | Penilaian dampak (produk, sistem, kontrol, kontrak) | Tindakan | Pemilik | Tenggat | Status |
|---|---|---|---|---|---|---|---|---|

## D. Catatan perubahan register
| Tanggal | Versi | Perubahan (tambah, ubah, hapus, alasan) | Oleh | Disetujui oleh |
|---|---|---|---|---|

## E. Kewajiban yang dinyatakan tidak berlaku
| ID | Kewajiban | Alasan tidak berlaku | Disetujui oleh (hukum) | Tanggal | Tinjauan ulang bila (pemicu) |
|---|---|---|---|---|---|

Panduan pengisian:
- **Pecah menjadi kewajiban yang bisa diuji.** Satu pasal yang memuat banyak kewajiban menjadi beberapa baris; satu kewajiban punya satu pemilik.
- **Cantumkan keandalan sumber di tiap baris.** Baris yang bersumber catatan `verified: belum` atau `source: asumsi` ditandai dan tidak dijadikan syarat tetap sebelum dikonfirmasi.
- **Tenggat dan angka dari sumber**, dengan rujukan bagian; jangan dari ingatan atau chat.
- **Kontrol dan bukti** menghubungkan register ke matriks kontrol; kewajiban tanpa kontrol adalah celah.
- **Kewajiban yang saling bertabrakan** dicatat di bagian B, dengan batas terketat dipakai sementara.
- **Perubahan regulasi** dicatat di bagian C sebelum dampaknya dinilai; jangan menunggu tenggat berlaku.
