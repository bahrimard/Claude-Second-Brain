---
node_id: met-operasi-perbaikan-berkelanjutan
node_para: resource
title: Perbaikan berkelanjutan (PDCA, PIR, tech debt, KPI)
type: method
status: aktif
source: rekomendasi
updated: 2026-10-29
summary: Siklus evaluasi dan iterasi: PDCA, perbaikan berkelanjutan ITIL, retrospektif, PIR, register tech debt, KPI berkala, menutup loop ke kebutuhan bisnis dan ADR, serta keputusan memecah, menggabung, atau pensiun.
part_of: [Operasi dan perbaikan berkelanjutan]
relates: [Siklus hidup IT service ujung ke ujung, Praktik ITIL 4 kunci untuk operasi, SRE dan observabilitas (SLI SLO alert postmortem), Analisis kebutuhan dari bisnis ke spesifikasi, Alur perancangan arsitektur ujung ke ujung]
---
## Inti
- **Perbaikan hanya nyata bila punya pemilik, tenggat, dan ukuran keberhasilan.** Temuan tanpa itu hanyalah keluhan.
- PDCA (Plan, Do, Check, Act): setiap perbaikan kecil, diukur, lalu distandarkan atau dibatalkan.
- **Post-implementation review (PIR) menilai apakah hasil memenuhi tujuan bisnis**, bukan sekadar proyek selesai tepat waktu.
- **Tech debt dicatat di register dengan prioritas berbasis dampak dan risiko**, dialokasikan kapasitas tetap (contoh: 10 sampai 20 persen waktu tim), bukan menunggu "ada waktu luang".
- **Loop ditutup ke kebutuhan bisnis dan ADR**: hasil evaluasi mengubah backlog; keputusan arsitektur yang keliru diganti lewat ADR baru yang disetujui pemilik proyek.
- Komponen dipecah, digabung, atau dipensiunkan dengan kriteria terukur, bukan selera.
- Ritme tinjauan tetap (mingguan, bulanan, kuartalan) lebih berguna daripada audit besar sesekali.

## Detail
### PDCA dan model ITIL
| Fase | Pertanyaan | Contoh |
|---|---|---|
| Plan | Masalah apa, target apa, baseline berapa | Turunkan MTTR dari angka sekarang menjadi target (contoh) |
| Do | Uji perubahan kecil | Runbook baru untuk satu layanan |
| Check | Apakah metrik bergerak | Bandingkan MTTR sebelum dan sesudah |
| Act | Standarkan, ulang, atau batalkan | Terapkan ke layanan lain |

Model perbaikan berkelanjutan ITIL (ringkas, dengan kata sendiri) bergerak dari visi dan tujuan bisnis, menilai kondisi saat ini, menetapkan target, merancang dan menjalankan perbaikan, memeriksa hasil, lalu menjaga momentum; berlaku di semua tingkat organisasi. Pemetaan ke praktik: [[Praktik ITIL 4 kunci untuk operasi]]; siklus layanan: [[Siklus hidup IT service ujung ke ujung]].

### Retrospektif
- Frekuensi: tiap iterasi atau tiap bulan (contoh). Format: apa yang berjalan, apa yang menghambat, satu sampai tiga aksi.
- **Batasi aksi**; aksi yang tidak masuk backlog dan tidak punya pemilik dibuang. Tinjau aksi lama sebelum menambah yang baru.
- Anti-pattern: retrospektif sebagai ajang keluh kesah, aksi yang terus berulang tanpa selesai.

### Post-implementation review
| Aspek | Ketentuan |
|---|---|
| Kapan | Setelah rilis besar atau penutupan proyek, saat efek terukur: biasanya 1 sampai 3 bulan setelah go-live (contoh) |
| Pemilik | Pemilik bisnis atau sponsor menilai manfaat; tim teknis memberi data; fasilitator netral dianjurkan |
| Isi | Tujuan awal lawan hasil, manfaat tercapai (angka), biaya aktual lawan rencana, insiden dan defek pascarilis, kepuasan pengguna, pelajaran |
| Keluaran | Keputusan: lanjut, perbaiki, atau hentikan; aksi berpemilik; pembaruan kebutuhan |

PIR memakai kriteria keberhasilan yang ditetapkan sebelum proyek (lihat [[Analisis kebutuhan dari bisnis ke spesifikasi]]). Tanpa kriteria awal, PIR menjadi opini.

### Register tech debt
| Kolom | Isi |
|---|---|
| Item | Deskripsi dan lokasi (komponen, modul) |
| Jenis | Kode, arsitektur, uji, dokumentasi, infrastruktur, dependensi usang |
| Dampak | Kecepatan perubahan, risiko insiden, risiko keamanan, biaya |
| Biaya perbaikan | Perkiraan kecil, sedang, besar |
| Prioritas | Dampak dikali kemungkinan, dibagi biaya; keamanan dan kepatuhan naik kelas |
| Pemilik dan tenggat | Satu orang, tanggal tinjau |

Prioritaskan utang yang menghalangi perubahan sering atau menaikkan risiko insiden; utang pada kode yang jarang disentuh boleh ditunda. Ukuran dan kategori utang ditinjau tiap kuartal.

### KPI dan tinjauan berkala
| Ritme (contoh) | Fokus | Indikator contoh |
|---|---|---|
| Mingguan | Operasional | Insiden terbuka, aksi postmortem tertunda, alert berisik |
| Bulanan | Layanan | Kepatuhan SLO dan error budget, MTTR, frekuensi rilis, change failure rate, biaya per transaksi |
| Kuartalan | Strategis | Tren tech debt, hasil latihan DR, kapasitas, kepuasan pengguna, kesesuaian dengan tujuan bisnis |

Pilih sedikit KPI yang mendorong keputusan; KPI yang dikejar sebagai target bisa dimanipulasi (hukum Goodhart). Sumber data: [[SRE dan observabilitas (SLI SLO alert postmortem)]].

### Menutup loop
1. Hasil tinjauan masuk **backlog** dengan label sumber (insiden, PIR, KPI, audit).
2. Dampak ke kebutuhan: pembaruan kebutuhan atau kriteria penerimaan lewat proses analisis kebutuhan.
3. Bila temuan menyentuh invarian atau keputusan arsitektur, tulis **ADR baru berstatus usulan**; hanya pemilik proyek yang menyetujui. Alur perancangan: [[Alur perancangan arsitektur ujung ke ujung]].
4. Verifikasi bahwa aksi selesai mengubah metrik; bila tidak, kembali ke fase Plan.

### Memecah, menggabung, mempensiunkan
| Keputusan | Pemicu terukur (contoh) | Hindari bila |
|---|---|---|
| Pecah | Tim tidak bisa rilis independen; satu bagian butuh skala atau ketersediaan berbeda; coupling rilis menyebabkan insiden berulang | Tidak ada batas domain jelas, tim kecil, beban operasional layanan tambahan tak terbayar |
| Gabung | Dua komponen selalu berubah bersama; overhead jaringan dan operasi melebihi manfaat; kepemilikan sama | Beban dan siklus rilis berbeda nyata |
| Pensiun | Pengguna mendekati nol; duplikasi fungsi; biaya dan risiko (dependensi usang, tanpa pemilik) melebihi nilai | Masih ada kewajiban retensi data atau dependensi tersembunyi |

Pensiun: umumkan, tetapkan tanggal, migrasi pengguna, arsipkan data sesuai retensi, matikan akses, hapus sumber daya, perbarui inventaris dan ADR. Pensiun layanan melalui proses perubahan terkelola.

### Kapan jangan
Jangan memulai inisiatif perbaikan besar tanpa baseline; jangan menjadikan semua temuan prioritas; jangan memecah sistem karena tren, bukan karena kriteria di atas.
