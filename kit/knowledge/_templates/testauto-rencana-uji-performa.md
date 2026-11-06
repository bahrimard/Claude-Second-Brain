# Rencana dan Laporan Uji Performa — [Sistem / Layanan / Rilis]

> Templat untuk satu putaran uji performa (rencana di bagian 1–8, laporan di bagian 9–13). Panduan
> metode ada di catatan `Test automation - uji performa dan beban`; data dan lingkungan di
> `Test automation - data uji dan lingkungan`. Isi hanya dengan data nyata; tulis `TBD`/`tidak diukur` bila
> belum ada, jangan mengarang angka. Jangan menulis PII, secret, atau URL/kredensial nyata
> (RULES H11): sebut nama variabelnya saja. Hapus bagian yang tidak relevan.

| Item | Isi |
|---|---|
| Versi / tanggal / penulis | |
| Sistem dan versi yang diuji (build, commit, konfigurasi) | |
| Jenis uji | ☐ Smoke ☐ Load ☐ Stress ☐ Soak ☐ Spike ☐ Breakpoint ☐ Scalability |
| Persetujuan | Nama, peran, tanggal (pemilik layanan, SRE/operasi, pemilik risiko) |

**Ringkasan 3 baris (untuk manajemen) — isi setelah uji selesai:**
1. Hasil terhadap kriteria lulus: ☐ Lulus ☐ Lulus bersyarat ☐ Gagal — alasan singkat:
2. Hambatan dan risiko residual utama:
3. Keputusan/dukungan yang dibutuhkan dari stakeholder:

## 1. Tujuan dan pertanyaan yang dijawab
- Keputusan yang bergantung pada hasil uji ini (rilis, kampanye, migrasi, perencanaan kapasitas):
- Pertanyaan uji (contoh: "apakah p95 transfer < … ms pada … transaksi/detik?"):
- Di luar cakupan (dan alasan):

## 2. SLO dan kriteria lulus
| # | SLI / metrik | Sumber target (SLO, kontrak, bisnis) | Kriteria lulus (absolut) | Batas regresi vs baseline | Tindakan bila gagal |
|---|---|---|---|---|---|
| 1 | Latensi p95 (transaksi …) | | | | |
| 2 | Latensi p99 | | | | |
| 3 | Tingkat galat | | | | |
| 4 | Throughput minimum | | | | |
| 5 | Saturasi sumber daya (CPU, memori, koneksi DB, antrean) | | | | |

Baseline rujukan (run/versi/tanggal): …

## 3. Model beban kerja
| Elemen | Nilai | Dasar / sumber data |
|---|---|---|
| Model | ☐ Open (laju kedatangan) ☐ Closed (pengguna serentak) — alasan: | |
| Jenis pengguna/aktor | | |
| Laju puncak target (transaksi/detik) dan faktor pertumbuhan | | |
| Think time (distribusi) | | |
| Pola waktu (gajian, promo, cut-off, akhir bulan) | | |
| Persentase input tidak valid / gagal alami | | |

Campuran transaksi:
| Transaksi | Porsi (%) | Laju target | Catatan |
|---|---|---|---|

Profil beban per jenis uji (naik, tahan, turun; durasi tiap fase; langkah kenaikan untuk breakpoint):

## 4. Skenario dan skrip
| ID | Skenario (alur pengguna) | Langkah dan pemeriksaan isi respons | Alat dan berkas skrip | Pemilik |
|---|---|---|---|---|

Pemanasan (warm-up) dan cara memisahkannya dari penilaian:

## 5. Data uji
- Sumber (sintetis / dimasking) dan prosedur izin bila dari produksi:
- Volume dan sebaran (jumlah akun, transaksi, merchant) dibanding produksi:
- Parametrisasi per iterasi (hindari satu data untuk semua pengguna):
- Reset dan penyegaran antar-run (database, cache, antrean):
- Kontrol privasi (tanpa PII dan secret):

## 6. Lingkungan dan alat
| Aspek | Uji | Produksi | Selisih dan dampaknya pada validitas |
|---|---|---|---|
| Topologi (gateway, proxy, load balancer) | | | |
| Ukuran dan jumlah instance | | | |
| Versi aplikasi, runtime, database | | | |
| Konfigurasi (pool, timeout, cache, feature flag) | | | |
| Dependensi pihak ketiga (virtualisasi/sandbox, izin) | | | |

Generator beban: jumlah, spesifikasi, lokasi jaringan, batas pemakaian (CPU, memori, jaringan) yang dipantau agar generator tidak jenuh:
Observabilitas selama uji (metrik, log, trace, dasbor, tautan):

## 7. Jadwal, peran, dan pengendalian
| Tanggal/jam (zona waktu) | Aktivitas | Penanggung jawab | Prasyarat |
|---|---|---|---|

- Pihak yang diberi tahu (operasi, DBA, mitra) dan jendela uji:
- Kriteria hentikan uji (batalkan bila galat/saturasi melewati batas aman) dan pengambil keputusan:
- Prasyarat masuk (smoke lulus, lingkungan terverifikasi, data siap):

## 8. Risiko uji dan asumsi
| # | Risiko / asumsi | Dampak bila salah | Mitigasi | Pemilik |
|---|---|---|---|---|

---

## 9. Pelaksanaan (diisi saat laporan)
| Run | Tanggal/jam | Versi | Jenis uji dan beban | Catatan (anomali, perubahan konfigurasi) |
|---|---|---|---|---|

Jumlah pengulangan per skenario dan rentang variasi antar-run:

## 10. Hasil per metrik
| Metrik | Kriteria lulus | Baseline | Hasil (rentang antar-run) | Status (lulus / gagal / tidak diukur) | Catatan |
|---|---|---|---|---|---|
| Latensi p50 | – | | | | |
| Latensi p95 | | | | | |
| Latensi p99 | | | | | |
| Throughput aktual vs target | | | | | |
| Tingkat galat (per jenis: 5xx, timeout, isi salah) | | | | | |
| Iterasi tak terkirim (dropped) | | | | | |
| CPU / memori aplikasi | | | | | |
| CPU / koneksi / waktu kueri database | | | | | |
| Antrean (kedalaman, usia terlama) | | | | | |
| Saturasi generator beban | | | | | |

Grafik/tautan: beban vs latensi vs sumber daya (lampirkan; tanpa data sensitif).

## 11. Analisis hambatan
| Gejala | Bukti (metrik, trace, log) | Dugaan akar masalah | Tingkat keyakinan | Rujukan perbaikan |
|---|---|---|---|---|

Titik mulai degradasi dan titik runtuh (stress/breakpoint), perilaku pemulihan (spike), tren selama soak:

## 12. Temuan dan rekomendasi
| # | Temuan | Dampak ke SLO/bisnis | Rekomendasi | Prioritas | Pemilik | Uji ulang diperlukan? |
|---|---|---|---|---|---|---|

Perkiraan kapasitas dan implikasi biaya (rujuk perencanaan kapasitas):

## 13. Batas validitas dan langkah berikutnya
- Apa yang tidak setara dengan produksi dan bagaimana itu mengubah tafsir hasil:
- Hal yang tidak diuji:
- Perubahan baseline yang diusulkan:
- Rencana uji berikutnya dan gerbang di CI (smoke tiap perubahan; beban terjadwal):

> Dokumen ini rujukan metode dan bukti uji, bukan jaminan kinerja produksi atau keputusan rilis;
> keputusan tetap milik stakeholder.
