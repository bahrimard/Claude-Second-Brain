---
node_id: met-operasi-sre-observabilitas
node_para: resource
title: SRE dan observabilitas (SLI, SLO, alert, postmortem)
type: method
status: aktif
source: rekomendasi
updated: 2026-10-29
summary: Mengukur keandalan lewat SLI/SLO/error budget, observability (logs, metrics, traces), alert yang actionable, runbook, on-call, postmortem tanpa menyalahkan, dan heartbeat untuk sinyal diam.
part_of: [Operasi dan perbaikan berkelanjutan]
relates: [Metode arsitektur notifikasi, Metode high availability dan scaling, BCP dan DR (BIA RTO-RPO strategi latihan), Siklus hidup IT service ujung ke ujung, Praktik ITIL 4 kunci untuk operasi]
---
## Inti
- **SLI adalah ukuran, SLO target internal, SLA janji kontraktual dengan konsekuensi.** SLO dipasang lebih ketat dari SLA agar ada ruang sebelum penalti.
- **Error budget = 100% dikurangi SLO.** Selama budget tersisa, rilis fitur jalan; bila habis, prioritas bergeser ke stabilitas.
- Monitoring menjawab "apakah sudah rusak"; observability menjawab "mengapa rusak" lewat logs, metrics, traces.
- Pantau empat golden signals: **latency, traffic, errors, saturation**. Untuk pembayaran, tambahkan rasio sukses per jenis transaksi.
- **Alert hanya untuk kondisi yang butuh tindakan manusia sekarang.** Alert tanpa runbook dan pemilik adalah noise.
- **Diam itu bahaya**: job atau antrean yang berhenti tidak menghasilkan error. Pakai heartbeat dan alert "tidak ada data".
- Postmortem tanpa menyalahkan: fokus pada sistem dan proses; hasilnya aksi berpemilik dan bertenggat.

## Detail
### SLI, SLO, SLA
| Istilah | Arti | Contoh (label: contoh) |
|---|---|---|
| SLI | Rasio kejadian baik terhadap total | Persen request transfer yang sukses dan di bawah 2 detik |
| SLO | Target SLI pada jendela waktu | 99,9% per 30 hari (contoh) |
| SLA | Janji ke pelanggan, ada kompensasi | 99,5% per bulan (contoh) |

Hitung error budget, jendela 30 hari = 43.200 menit (contoh):

| SLO | Budget | Downtime penuh yang boleh |
|---|---|---|
| 99,5% | 0,5% | 216 menit |
| 99,9% | 0,1% | 43,2 menit |
| 99,95% | 0,05% | 21,6 menit |
| 99,99% | 0,01% | 4,32 menit |

Berbasis request (contoh): 10.000.000 request per bulan dengan SLO 99,9% mengizinkan 10.000 request gagal. Bila 6.000 sudah gagal pada hari ke-10, budget terpakai 60% dalam sepertiga bulan, burn rate sekitar 1,8 kali, perlu tindakan.

Pilih SLO dari kebutuhan bisnis dan RTO, bukan dari angka sembilan yang terdengar bagus. Tiap sembilan tambahan menaikkan biaya dan menyempitkan ruang perubahan.

### Monitoring lawan observability
| Aspek | Monitoring | Observability |
|---|---|---|
| Pertanyaan | Apakah metrik melewati ambang | Mengapa perilaku ini terjadi |
| Sinyal | Dashboard, ambang | Logs, metrics, traces terkorelasi lewat trace id |
| Cocok | Kegagalan yang bisa diprediksi | Sistem terdistribusi, kegagalan baru |

Metrics murah dan baik untuk tren dan alert; logs untuk detail kejadian; traces untuk jalur satu transaksi lintas layanan. Wajibkan correlation id di semua komponen.

### Desain alert
| Severity | Kriteria | Respons |
|---|---|---|
| Kritis | Dampak pelanggan atau budget terbakar cepat | Panggil on-call sekarang, 24x7 |
| Tinggi | Akan menjadi kritis tanpa tindakan | Jam kerja, tangani dalam hitungan jam |
| Info | Perlu diketahui, tidak ada tindakan | Dashboard atau tiket, bukan notifikasi |

- Alert pada gejala (rasio gagal naik), bukan penyebab (CPU 80%) kecuali penyebab itu pasti berujung dampak.
- Gunakan alert burn rate multi-jendela agar cepat tapi tidak berisik.
- Anti-pattern: alert tanpa pemilik, tanpa runbook, ambang tidak pernah ditinjau, alert yang selalu diabaikan. Tinjau bulanan; alert yang tidak berujung tindakan dihapus atau diturunkan.
- Rute alert ke kanal operasional (chat tim, pager) lewat kanal terpisah dari notifikasi pelanggan; lihat [[Metode arsitektur notifikasi]]. Siapkan kanal cadangan bila kanal utama ikut mati.

### Heartbeat dan sinyal diam
- Job batch, rekonsiliasi, dan consumer antrean mengirim heartbeat saat sukses; alert bila heartbeat terlambat melebihi 2 kali interval (contoh).
- Alert "tidak ada data" pada metrik traffic: nol transaksi pada jam sibuk adalah insiden.
- Pantau pemantau: uji berkala bahwa pipeline alert itu sendiri hidup.

### Runbook dan on-call
- Runbook per alert: arti, dampak, pengecekan pertama, mitigasi, kapan eskalasi, siapa pemilik. Uji dengan orang yang bukan penulisnya.
- On-call: rotasi dengan primer dan sekunder, serah terima tertulis, batas beban (contoh: sebagian besar giliran tanpa panggilan malam), kompensasi jelas. Eskalasi bertingkat dan terdokumentasi.

### Postmortem tanpa menyalahkan
Wajib untuk insiden berdampak pelanggan atau budget habis. Isi: ringkasan dampak, kronologi, akar penyebab dan faktor pendukung, yang berjalan baik, aksi perbaikan (pemilik, tenggat), pelajaran. Terbit dalam hitungan hari (contoh: 5 hari kerja). Bahasa: "sistem mengizinkan", bukan "si A lalai". Aksi masuk register di [[Perbaikan berkelanjutan (PDCA PIR tech debt KPI)]].

### Log: PII dan retensi
- **Jangan catat PII, kredensial, token, nomor kartu atau rekening penuh.** Masking di sumber, bukan di akhir; uji dengan pemindaian otomatis.
- Retensi berjenjang: panas (cari cepat, contoh 14 hingga 30 hari), hangat, arsip. Tentukan menurut kebutuhan forensik, audit, dan regulasi yang berlaku; log audit terpisah dan tak dapat diubah.
- Akses log dibatasi dan dicatat. Pola arsip: [[Metode arsip rotasi dan siklus hidup data]] bila tersedia untuk data log besar.

### Kapan jangan
Jangan memasang SLO untuk setiap metrik; cukup 3 sampai 5 per layanan kritis. Jangan pakai SLA sebagai target operasional harian.
