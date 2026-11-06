---
node_id: std-itil4-praktik
node_para: resource
title: Praktik ITIL 4 kunci untuk operasi
type: standard
status: aktif
source: rekomendasi
updated: 2026-10-29
summary: Tabel praktik ITIL 4 kunci untuk operasi sistem perbankan dan PJP: tujuan, keluaran utama, metrik contoh, dan kaitan ke catatan operasi.
part_of: [IT Service Management]
relates: [ITIL 4 ringkasan, ISO-IEC 20000-1 dan pemetaan ke ITIL serta 27001, SRE dan observabilitas (SLI SLO alert postmortem), CI-CD dan manajemen rilis, BCP dan DR (BIA RTO-RPO strategi latihan)]
verified: 2026-11-05
---
## Inti
- Dari 34 praktik, **sembilan belas** dibahas di sini karena paling menentukan keandalan layanan pembayaran.
- Urutan adopsi yang disarankan: **incident, change enablement, monitoring, configuration, service level**, baru sisanya.
- Setiap praktik harus punya **pemilik, keluaran terukur, dan metrik**; tanpa itu hanya label.
- Semua angka di tabel adalah **contoh** dan harus disesuaikan dengan SLO dan regulasi yang berlaku.
- Pisahkan **incident** (pulihkan layanan) dari **problem** (cari akar masalah); mencampurnya membuat insiden berulang.
- Kaitan teknis ke operasi: [[SRE dan observabilitas (SLI SLO alert postmortem)]], [[CI-CD dan manajemen rilis]], [[BCP dan DR (BIA RTO-RPO strategi latihan)]], [[Kapasitas dan biaya operasi (capacity planning FinOps)]], [[Perbaikan berkelanjutan (PDCA PIR tech debt KPI)]].

## Detail
| Praktik | Tujuan | Keluaran utama | Metrik contoh | Kaitan |
|---|---|---|---|---|
| Incident management | Memulihkan layanan secepat mungkin | Tiket insiden, workaround, review pasca-insiden | MTTR, persentase insiden sesuai target respons (contoh) | sre-observabilitas |
| Problem management | Menghilangkan akar masalah | Known error, rencana perbaikan permanen | Jumlah insiden berulang per bulan (contoh) | perbaikan-berkelanjutan |
| Change enablement | Perubahan aman dan terkendali | Permintaan perubahan, persetujuan, rollback plan | Persentase perubahan gagal (contoh) | cicd-release |
| Service request management | Memenuhi permintaan standar | Katalog permintaan, alur fulfilment | Waktu pemenuhan permintaan standar (contoh) | - |
| Service desk | Titik kontak tunggal | Tiket tercatat dan terklasifikasi | Kepuasan pengguna, first contact resolution (contoh) | - |
| Service level management | Menyepakati dan memantau target layanan | SLA, SLO, laporan layanan | Persentase target SLA tercapai (contoh) | sre-observabilitas |
| Monitoring and event management | Mendeteksi kondisi layanan | Aturan alert, event tersaring | Rasio alert actionable (contoh) | sre-observabilitas |
| Release management | Merilis fitur sesuai rencana | Rencana rilis, catatan rilis | Frekuensi dan keberhasilan rilis (contoh) | cicd-release |
| Deployment management | Memindahkan komponen ke lingkungan | Pipeline deploy, bukti deploy | Waktu deploy, rollback rate (contoh) | cicd-release |
| Service configuration management | Informasi akurat tentang komponen | CMDB, hubungan komponen | Akurasi CMDB hasil audit sampel (contoh) | - |
| Knowledge management | Pengetahuan tersedia saat dibutuhkan | Runbook, FAQ, post-mortem | Persentase insiden dengan artikel terkait (contoh) | perbaikan-berkelanjutan |
| Availability management | Menjamin ketersediaan sesuai kesepakatan | Target ketersediaan, analisis kegagalan | Ketersediaan terukur terhadap SLO (contoh) | sre-observabilitas, bcp-dr |
| Capacity and performance management | Kapasitas dan kinerja memadai | Model kapasitas, prakiraan | Utilisasi puncak terhadap batas (contoh) | kapasitas-biaya |
| IT asset management | Siklus hidup aset | Inventaris, lisensi, penghapusan | Persentase aset terinventaris (contoh) | kapasitas-biaya |
| Information security management | Melindungi informasi layanan | Kebijakan, kontrol, insiden keamanan | Waktu patch kerentanan kritis (contoh) | [[ISO 27001 2022 ringkasan ISMS]] |
| Service continuity management | Layanan bertahan saat bencana | BIA, rencana kesinambungan, hasil uji | Hasil uji pemulihan terhadap RTO dan RPO (contoh) | bcp-dr |
| Relationship management | Hubungan dengan pemangku kepentingan | Peta pemangku kepentingan, rencana engagement | Skor kepuasan pemangku kepentingan (contoh) | - |
| Supplier management | Pemasok memberi nilai sesuai kontrak | Daftar pemasok, kontrak, tinjauan kinerja | Kepatuhan SLA pemasok (contoh) | kapasitas-biaya |
| Continual improvement | Perbaikan terus-menerus | Register perbaikan, hasil | Persentase perbaikan selesai terhadap rencana (contoh) | perbaikan-berkelanjutan |

### Catatan penerapan
- **Incident lawan problem**: insiden ditutup saat layanan pulih; problem ditutup saat akar masalah dihilangkan atau diterima sebagai risiko.
- **Change enablement** tidak berarti birokrasi: perubahan standar berisiko rendah diotomasi dan dipra-setujui; perubahan darurat tetap ditinjau sesudahnya.
- **Service configuration management** hanya berguna bila akurat; lebih baik cakupan kecil dan benar daripada CMDB luas dan basi.
- **Monitoring**: alert harus actionable; alert yang diabaikan adalah utang operasional.
- **Anti-pattern**: metrik hanya menghitung volume tiket tanpa melihat dampak bisnis; SLA tanpa SLO teknis yang mendukung; perubahan darurat menjadi jalur normal.
- **Trade-off**: kontrol perubahan yang ketat mengurangi risiko tetapi memperlambat rilis; seimbangkan dengan otomasi dan pengujian ([[CI-CD dan manajemen rilis]]).

### Kapan dipakai dan kapan jangan
- **Pakai** tabel ini sebagai daftar periksa kematangan dan bahan menyusun SLA internal.
- **Jangan** mengejar semua praktik di fase awal; pilih berdasarkan insiden terbanyak dan kewajiban regulasi yang berlaku.

Ringkasan dari pengetahuan umum, belum dicocokkan ke teks resmi berlisensi. Rujuk dokumen resmi untuk audit atau sertifikasi.

## Verifikasi (2026-11-05)
Klaim yang dikutip dicek ke sumber resmi atau sumber sekunder yang konsisten. Isi praktik umum dalam catatan ditulis dari praktik umum, bukan dikutip dari standar.
- ITIL 4 (diluncurkan Februari 2019, dimiliki PeopleCert sejak 2021) - sumber sekunder
- ISO/IEC 27001:2022 (93 kontrol Annex A)
