# Triase Uji Flaky — [Proyek / Suite]

> Berbasis praktik pengelolaan uji non-deterministik (lihat catatan Test automation - CI pipeline paralelisasi retry dan pengelolaan uji flaky dan
> Frontend - strategi tes UI). Satu lembar per uji flaky. Tujuan: uji dipulihkan, diganti, atau dihapus dengan
> alasan, bukan dibiarkan. Angka batas (jumlah karantina, umur maksimum, jumlah run lulus untuk keluar)
> adalah **keputusan tim**; isi sesuai kesepakatan, jangan memakai angka karangan.

## 1. Identitas
| Field | Isi |
|---|---|
| ID triase | |
| Nama uji (lengkap, termasuk berkas dan suite) | |
| Lapisan (unit / komponen / integrasi / kontrak / e2e) | |
| Area dan risiko bisnis yang dilindungi | |
| Melindungi alur uang atau kepatuhan? (ya/tidak) | |
| Dilaporkan oleh / tanggal | |
| Run pertama yang terdeteksi (tautan) | |

## 2. Gejala dan frekuensi
| Field | Isi |
|---|---|
| Gejala (pesan galat, langkah yang gagal) | |
| Hanya gagal di: lokal / CI / shard tertentu / jam tertentu | |
| Periode pengamatan | |
| Jumlah run | |
| Jumlah gagal pada percobaan pertama | |
| Jumlah lulus setelah retry | |
| Tingkat flaky = gagal pertama lalu lulus ÷ jumlah run | |
| Tren (naik / stabil / turun) | |

## 3. Bukti
- [ ] Log uji dan log layanan terlampir
- [ ] Trace, video, atau tangkapan layar terlampir (data sintetis, tanpa PII/secret)
- [ ] Seed acak dan versi dependensi dicatat
- [ ] Hasil run berulang pada kode yang sama terlampir
- [ ] Hasil run dalam urutan acak atau sendirian terlampir

## 4. Dugaan penyebab (centang yang diduga, lalu buktikan)
- [ ] Data atau state bersama antar uji; urutan eksekusi
- [ ] Penantian berbasis waktu tetap (`sleep`) alih-alih menunggu kondisi
- [ ] Ketergantungan pada jam sistem, zona waktu, atau pergantian hari
- [ ] Layanan eksternal atau jaringan tidak stabil, tanpa test double
- [ ] Race condition atau konkurensi (di kode produksi atau di uji)
- [ ] Kebocoran sumber daya (koneksi, proses, berkas)
- [ ] Data acak tanpa seed
- [ ] Selector atau locator rapuh
- [ ] Perbedaan lingkungan (CPU, memori, versi, image)
- [ ] Paralel atau sharding membagi uji yang tidak saling lepas
- [ ] Lainnya:

Hipotesis utama dan cara membuktikannya:

> Catatan: bila dugaannya race condition di kode produksi, perlakukan sebagai **bug produk**, bukan bug uji,
> dan buat defect terpisah (lihat `_templates/qa-defect-workflow`).

## 5. Keputusan sementara
| Field | Isi |
|---|---|
| Tindakan | Biarkan di gerbang / Karantina / Matikan sementara dengan alasan |
| Alasan | |
| Kompensasi untuk uji yang melindungi alur uang (pemeriksaan manual atau uji pengganti) | |
| Pemilik (satu nama) | |
| Tanggal masuk karantina | |
| **Tenggat keluar karantina (wajib)** | |
| Disetujui oleh | |

## 6. Tindakan perbaikan
| Tindakan | Pemilik | Tenggat | Status |
|---|---|---|---|
| Reproduksi masalah (mis. jalankan berulang, urutan acak, di bawah beban) | | | |
| Perbaiki akar penyebab | | | |
| Alternatif: turunkan uji ke lapisan lebih rendah di piramida | | | |
| Alternatif: hapus uji (jelaskan perlindungan yang digantikan) | | | |
| Tambah penangkal agar kelas masalah tidak berulang (aturan lint, fixture, jam yang dapat disuntik) | | | |

## 7. Kriteria keluar karantina
- Lulus berturut-turut sebanyak: [ditetapkan tim] run, termasuk dalam paralel dan urutan acak.
- Penyebab dipahami dan dicatat (bukan "kebetulan membaik").
- Tidak ada retry yang dibutuhkan agar lulus.

## 8. Status
```mermaid
stateDiagram-v2
    [*] --> DILAPORKAN
    DILAPORKAN --> DIKARANTINA: keputusan sementara
    DILAPORKAN --> DITOLAK: bukan flaky (bug produk atau uji valid)
    DIKARANTINA --> DIPERBAIKI: akar penyebab ditangani
    DIKARANTINA --> DIHAPUS: diganti atau tidak bernilai, alasan tertulis
    DIKARANTINA --> ESKALASI: lewat tenggat
    ESKALASI --> DIPERBAIKI
    ESKALASI --> DIHAPUS
    DIPERBAIKI --> SELESAI: kriteria keluar terpenuhi
    DIPERBAIKI --> DIKARANTINA: muncul lagi
    DITOLAK --> SELESAI
    DIHAPUS --> SELESAI
    SELESAI --> [*]
```
Status saat ini: [DILAPORKAN / DIKARANTINA / DIPERBAIKI / DIHAPUS / DITOLAK / ESKALASI / SELESAI]

| Tanggal | Status | Catatan | Oleh |
|---|---|---|---|
| | | | |

## 9. Pelajaran
- Penyebab akar (kategori dari bagian 4):
- Apa yang mencegah kelas masalah ini di uji lain:
- Perlu perubahan standar uji atau pipeline? (ya/tidak, tindak lanjut):

## 10. Peninjauan rutin
Daftar karantina ditinjau di: [rapat / retro / tiap sprint]. Metrik yang dipantau: tingkat flaky,
tingkat lulus-setelah-retry, jumlah dan umur karantina, waktu perbaikan uji merah.
