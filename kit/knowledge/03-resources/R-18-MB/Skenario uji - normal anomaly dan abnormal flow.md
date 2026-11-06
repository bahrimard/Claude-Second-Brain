---
node_id: met-testing-skenario-flow
node_para: resource
title: Skenario uji - normal, anomaly, dan abnormal flow
type: method
status: aktif
source: rekomendasi
updated: 2026-10-29
summary: Definisi tegas normal flow, anomaly/negative flow, dan abnormal/specific case, cara menurunkannya dari acceptance criteria, template matriks, daftar pemicu abnormal, dan contoh transfer dana.
part_of: [Rekayasa sistem]
relates: [Strategi pengujian - piramida dan teknik desain tes, Sistem analis - kontrak API contract-first, Sistem analis - rantai dokumentasi, Analisis kebutuhan dari bisnis ke spesifikasi, Programmer ahli - standar kode lintas bahasa]
---
## Inti
- **Normal flow**: jalur sukses dengan input valid dan kondisi sistem sehat.
- **Anomaly/negative flow**: input atau kondisi salah yang SUDAH diperkirakan dan punya aturan penolakan (validasi gagal, tidak berwenang, saldo kurang).
- **Abnormal/specific case**: kondisi tak lazim yang jarang dipikirkan: timeout parsial, duplikasi pesan, konkurensi, pemadaman di tengah transaksi, batas nilai, zona waktu, volume ekstrem.
- **Pembeda cepat**: negatif = "pengguna atau data salah, sistem menolak dengan benar"; abnormal = "sistem atau lingkungan berperilaku di luar dugaan, sistem harus tetap konsisten".
- Setiap kebutuhan wajib punya minimal satu skenario dari ketiga jenis; perubahan kode tidak selesai tanpa ketiganya (lihat Programmer ahli - standar kode lintas bahasa).
- Skenario diturunkan dari acceptance criteria dan ditulis dalam matriks yang terlacak ke ID kebutuhan.

## Detail
### Tiga jenis, dibedakan tegas
| Aspek | Normal | Anomaly/negative | Abnormal/specific |
|---|---|---|---|
| Sumber masalah | Tidak ada | Input/pengguna/keadaan bisnis salah | Lingkungan, waktu, urutan, skala, kegagalan teknis |
| Diperkirakan di kebutuhan? | Ya | Ya, ada aturan penolakan | Sering tidak tertulis |
| Hasil diharapkan | Sukses sesuai spesifikasi | Penolakan dengan kode dan pesan tepat, tanpa efek samping | Konsistensi data terjaga, pemulihan benar, tanpa duplikasi atau kehilangan |
| Contoh | Transfer berhasil | Saldo kurang | Timeout setelah debit, sebelum kredit |
| Cara menemukan | Acceptance criteria | Aturan validasi dan otorisasi | Daftar pemicu abnormal dan analisis kegagalan |

### Menurunkan skenario dari acceptance criteria
1. Pecah setiap acceptance criteria menjadi kondisi dan hasil yang dapat diuji.
2. Normal: satu atau lebih skenario per kombinasi sukses yang berbeda (kanal, jenis, peran).
3. Negatif: negasikan tiap prasyarat dan tiap aturan (tidak berwenang, field kosong, format salah, batas terlampaui) memakai equivalence partitioning dan boundary value (Strategi pengujian - piramida dan teknik desain tes).
4. Abnormal: telusuri setiap langkah yang menyentuh sistem luar, DB, atau waktu; tanyakan "bila langkah ini gagal, lambat, terulang, atau bersamaan?".
5. Beri prioritas menurut dampak (uang, data, keamanan) dan kemungkinan; kaitkan ke ID kebutuhan.

### Template matriks skenario
| ID | Kebutuhan | Jenis | Prasyarat | Langkah | Hasil diharapkan | Prioritas |
|---|---|---|---|---|---|---|
| SC-xxx | REQ-xxx | Normal / Negatif / Abnormal | Keadaan awal data dan akun | Langkah numerik | Respons, status data, log/audit | Tinggi / Sedang / Rendah |

Hasil diharapkan harus mencakup status respons, keadaan data akhir (saldo, status), dan jejak audit, bukan hanya pesan layar.

### Daftar pemicu abnormal yang selalu dicek
| Pemicu | Pertanyaan |
|---|---|
| Timeout parsial | Apa yang terjadi bila sebagian langkah selesai dan sebagian tidak? |
| Duplikasi pesan/permintaan | Apakah retry atau pesan ganda menghasilkan efek ganda? (idempotency) |
| Konkurensi | Dua permintaan bersamaan pada data yang sama: race, deadlock, lost update? |
| Pemadaman tengah transaksi | Apakah data konsisten setelah restart atau failover? Ada rekonsiliasi? |
| Batas nilai | Nilai minimum, maksimum, nol, presisi desimal, panjang string, karakter khusus |
| Zona waktu dan tanggal | Pergantian hari, cut-off, akhir bulan, tahun kabisat |
| Volume ekstrem | Lonjakan permintaan, payload besar, antrean menumpuk |
| Urutan terbalik | Pesan tiba tak berurutan, callback sebelum respons |
| Ketergantungan gagal | Layanan luar lambat, mengembalikan error, atau respons tak dikenal |
| Data usang | Cache lawas, replika tertinggal |
| Pemulihan | Rollback, kompensasi, dan rekonsiliasi berjalan benar |

### Contoh lengkap: transfer dana (contoh, bukan spesifikasi nyata)
Kebutuhan contoh REQ-TRF-01: nasabah memindahkan dana antar-rekening dengan konfirmasi; limit harian berlaku.

| ID | Jenis | Prasyarat | Langkah | Hasil diharapkan | Prioritas |
|---|---|---|---|---|---|
| SC-TRF-N1 | Normal | Saldo cukup, limit tersedia | Transfer dalam batas | Debit dan kredit tercatat, status sukses, audit ada | Tinggi |
| SC-TRF-N2 | Normal | Rekening tujuan bank lain | Transfer antarbank | Status diproses lalu sukses sesuai SLA | Tinggi |
| SC-TRF-N3 | Normal | Transfer terjadwal | Jadwalkan, tunggu waktu | Dieksekusi sekali pada waktunya | Sedang |
| SC-TRF-G1 | Negatif | Saldo kurang dari nominal + biaya | Kirim transfer | Ditolak INSUFFICIENT_FUNDS, saldo tak berubah | Tinggi |
| SC-TRF-G2 | Negatif | Rekening tujuan tidak valid | Kirim transfer | Ditolak, pesan validasi, tanpa mutasi | Tinggi |
| SC-TRF-G3 | Negatif | Token kedaluwarsa atau bukan pemilik | Kirim transfer | 401/403, tanpa mutasi | Tinggi |
| SC-TRF-G4 | Negatif | Limit harian terlampaui | Kirim transfer | Ditolak LIMIT_EXCEEDED | Sedang |
| SC-TRF-G5 | Negatif | Nominal nol, negatif, atau format salah | Kirim transfer | Ditolak validasi | Sedang |
| SC-TRF-X1 | Abnormal | Timeout setelah debit sebelum kredit | Putuskan jaringan di tengah | Status pending lalu rekonsiliasi: selesai atau dikembalikan, tidak ada dana hilang | Tinggi |
| SC-TRF-X2 | Abnormal | Klien retry dengan idempotency key sama | Kirim dua kali | Satu transfer saja, respons kedua sama | Tinggi |
| SC-TRF-X3 | Abnormal | Dua transfer bersamaan menguras saldo | Kirim paralel | Saldo tidak negatif, satu ditolak | Tinggi |
| SC-TRF-X4 | Abnormal | Layanan mati di tengah transaksi | Matikan proses saat commit | Setelah pulih data konsisten, tanpa debit ganda | Tinggi |
| SC-TRF-X5 | Abnormal | Transfer tepat pada pergantian hari/cut-off | Kirim di batas waktu | Masuk ke hari dan limit yang benar sesuai aturan zona waktu | Sedang |
| SC-TRF-X6 | Abnormal | Callback dari bank mitra datang dua kali atau terlambat | Simulasikan | Status tidak berubah dua kali, rekonsiliasi benar | Tinggi |

**Anti-pattern**: hanya menguji jalur sukses; menyebut "negatif" untuk semua kasus gagal (padahal timeout dan duplikasi bersifat abnormal); skenario tanpa hasil data akhir yang terukur.
