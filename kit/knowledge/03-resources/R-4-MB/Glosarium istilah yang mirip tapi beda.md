---
node_id: gls-istilah-mirip
node_para: resource
title: Glosarium istilah yang mirip tapi beda
type: glossary
status: aktif
source: rekomendasi
updated: 2026-10-29
summary: Glosarium kelompok istilah yang sering tertukar (komprehensif/holistik, HA/DR/backup, RTO/RPO, SLA/SLO/SLI, strategi/plan tes, dan lainnya) dengan definisi tegas satu baris serta contoh benar dan salah.
hub: ya
relates: [QA Lead dan manajemen pengujian, Defect management untuk QA Lead (workflow triage data improvement), Metode high availability dan scaling, BCP dan DR (BIA RTO-RPO strategi latihan), SRE dan observabilitas (SLI SLO alert postmortem), Manajemen risiko berbasis ISO 31000, ITIL 4 ringkasan]
---
## Inti
- Istilah mirip yang tertukar adalah **sumber utama kesalahan kontrak, desain, dan laporan**; gunakan definisi di sini saat menulis dokumen.
- Pola umum: satu istilah mengukur **seberapa banyak** (breadth), yang lain **seberapa terhubung** atau **seberapa cepat**.
- Cek cepat sebelum menulis: "apakah istilah ini bisa diukur?" Bila tidak, jangan dipakai sebagai kriteria penerimaan.
- Setiap entri: definisi satu baris, contoh benar (B), contoh salah (S).
- Contoh angka berlabel "contoh".

## Detail
### Cakupan dan sistem
| Istilah | Definisi tegas | Contoh |
|---|---|---|
| Komprehensif | Cakupan lengkap, tidak ada bagian penting yang terlewat (breadth) | B: "Kajian komprehensif mencakup seluruh 12 modul." S: "Pendekatan komprehensif karena melihat keterkaitan antarmodul" |
| Holistik | Melihat keterkaitan seluruh bagian sebagai satu kesatuan sistem (interdependensi) | B: "Pendekatan holistik: perubahan limit memengaruhi antrean, fraud, dan rekonsiliasi." S: "Holistik berarti semua fitur dites" |

Bisa komprehensif tanpa holistik (semua bagian dicek terpisah) dan sebaliknya.

### Pengujian
| Istilah | Definisi tegas | Contoh |
|---|---|---|
| Verifikasi | Memeriksa apakah produk dibangun benar sesuai spesifikasi | B: review kode terhadap desain. S: "Verifikasi: pengguna puas" |
| Validasi | Memeriksa apakah produk yang dibangun memenuhi kebutuhan nyata pengguna | B: UAT oleh unit bisnis. S: "Validasi: kode lolos lint" |
| Requirement | Pernyataan kebutuhan yang harus dipenuhi solusi | B: "Sistem membatasi transfer sesuai limit pengguna." |
| Acceptance criteria | Kondisi terukur yang membuktikan requirement terpenuhi | B: "Given limit habis, When transfer, Then ditolak." S: "Acceptance criteria: sistem aman" |
| Defect | Cacat pada artefak (kode, desain, spesifikasi) akibat kekeliruan manusia | B: "Defect: validasi saldo salah di fungsi X." |
| Bug | Sebutan sehari-hari defect pada perangkat lunak | B: "Bug login ditemukan di build 12." |
| Failure | Perilaku salah teramati saat sistem berjalan akibat defect | B: "Failure: transfer ganda terlihat di produksi." S: "Failure ada di baris 40" |

Rantai: kekeliruan -> defect -> failure. Defect bisa ada tanpa pernah menjadi failure.

### Manajemen pengujian (QA Lead)
| Istilah | Definisi tegas | Contoh |
|---|---|---|
| Test strategy | Bagaimana testing mencapai objective dalam keadaan tertentu (scope, approach, resource) | B: strategi proyek: risiko High diuji depth-first, regression otomatis di CI |
| Test plan | Dokumen yang memuat strategi dan jadwal, anggaran, risiko, stakeholder untuk satu cakupan | S: "Test plan adalah daftar test case" |
| Test approach | Pilihan kombinasi level, type, teknik, dan praktik tes | B: static review untuk maintainability, scripted system test untuk performa |
| Product risk | Masalah kualitas yang mungkin ada di produk | B: perhitungan nominal salah |
| Project risk | Risiko manajemen proyek (jadwal, orang, tool, supplier) | B: test environment terlambat |
| Entry criteria | Prasyarat memulai aktivitas tes | B: build lolos smoke test |
| Exit criteria | Syarat aktivitas tes dinyatakan selesai, diturunkan dari objective | B: semua risiko High punya test lulus atau diterima tertulis. S: "Exit criteria: tester lelah" |
| DoR dan DoD | Padanan Agile: entry criteria story dan exit criteria (Definition of Done) | B: story tak masuk sprint sebelum acceptance criteria jelas |
| Test monitoring | Mengumpulkan dan menilai data tes terhadap plan | B: laporan progres harian |
| Test control | Tindakan korektif dari hasil monitoring | B: re-prioritize test karena risiko menjadi masalah |
| Confirmation testing | Memeriksa perbaikan menyelesaikan defect yang dilaporkan | B: ulang langkah dari defect report |
| Regression testing | Memeriksa perubahan tidak merusak fungsi yang sudah ada | B: smoke dan suite stabil di CI |
| Severity dan priority | Severity: dampak defect; priority: urutan perbaikan relatif tugas lain; skala ditetapkan organisasi | S: menyamakan keduanya |
| Defect, anomaly, incident (dalam standar tes) | Selisih hasil aktual lawan diharapkan yang diinvestigasi; baru terbukti defect setelah analisis. Berbeda dari incident layanan di bagian Operasi | B: anomaly bisa ternyata salah paham tester |
| Metrik progres dan pencapaian | Progres: posisi terhadap plan (monitoring); pencapaian: objective tercapai (completion) | S: memakai jumlah test case sebagai bukti kualitas |

### Ketersediaan dan pemulihan
| Istilah | Definisi tegas | Contoh |
|---|---|---|
| High Availability (HA) | Layanan tetap berjalan saat komponen gagal, lewat redundansi dan failover otomatis | B: dua node aplikasi di belakang load balancer |
| Disaster Recovery (DR) | Pemulihan layanan setelah kejadian besar yang menghilangkan lokasi atau sistem utama | B: situs sekunder dan prosedur alih situs |
| Backup | Salinan data untuk dipulihkan; tidak menjaga layanan tetap hidup | B: salinan harian yang diuji restore. S: "Kami punya backup, jadi HA" |
| RTO | Batas waktu maksimum layanan boleh mati sebelum dipulihkan | B: "RTO 4 jam (contoh)" |
| RPO | Batas maksimum data yang boleh hilang, dinyatakan dalam waktu | B: "RPO 15 menit (contoh)" artinya salinan terakhir tidak lebih tua dari 15 menit. S: "RPO: waktu pulih" |
| Arsip | Data tidak aktif disimpan jangka panjang untuk retensi dan rujukan | B: transaksi lama dipindah ke penyimpanan arsip |
| Backup vs arsip | Backup untuk memulihkan sistem; arsip untuk menyimpan data yang tak lagi dipakai harian | S: "Arsip kami adalah backup" |
| Availability | Proporsi waktu layanan dapat dipakai | B: "99,9 persen per bulan (contoh)" |
| Reliability | Kemampuan menjalankan fungsi dengan benar tanpa failure selama periode tertentu | B: "Rata-rata waktu antar-kegagalan 30 hari (contoh)" |

Sistem bisa tersedia tetapi tidak andal (sering restart cepat) dan sebaliknya.

### Kinerja dan skala
| Istilah | Definisi tegas | Contoh |
|---|---|---|
| Performance | Kecepatan dan efisiensi pada beban tertentu | B: "p95 respons 300 ms pada 200 TPS (contoh)" |
| Scalability | Kemampuan menambah kapasitas untuk menangani beban lebih besar | B: menambah node meningkatkan kapasitas hampir linier |
| Elasticity | Kapasitas naik dan turun otomatis mengikuti beban | B: autoscaling menurunkan node di malam hari. S: "Scalable berarti elastic" |
| Throughput | Jumlah pekerjaan selesai per satuan waktu | B: "500 transaksi per detik (contoh)" |
| Latency | Waktu satu permintaan dari kirim sampai respons | B: "Latensi p95 120 ms (contoh)" |

Throughput tinggi tidak menjamin latensi rendah.

### Komitmen layanan
| Istilah | Definisi tegas | Contoh |
|---|---|---|
| SLA | Perjanjian layanan dengan pihak lain, ada konsekuensi bila dilanggar | B: kontrak dengan kredit layanan |
| SLO | Target internal terukur untuk sebuah indikator | B: "99,9 persen permintaan sukses per 30 hari (contoh)" |
| SLI | Metrik terukur yang menjadi dasar SLO | B: rasio permintaan sukses terhadap total |

SLO dibuat lebih ketat dari SLA agar ada ruang sebelum penalti.

### Keamanan
| Istilah | Definisi tegas | Contoh |
|---|---|---|
| Authentication | Membuktikan identitas pelaku | B: kata sandi plus OTP |
| Authorization | Menentukan hak akses pelaku terautentikasi | B: peran approver boleh menyetujui |
| Accounting | Mencatat siapa melakukan apa dan kapan (jejak audit) | B: log persetujuan dengan ID pengguna |
| Enkripsi | Mengubah data menjadi tak terbaca dengan kunci; bisa dibalik dengan kunci | B: enkripsi data diam |
| Hashing | Fungsi satu arah menghasilkan sidik; untuk integritas dan penyimpanan kata sandi (dengan salt dan algoritma lambat) | B: kata sandi di-hash dengan salt. S: "Hash bisa didekripsi" |
| Encoding | Transformasi format tanpa kerahasiaan | B: Base64 untuk transport. S: "Kata sandi disimpan Base64" |
| Risiko | Kemungkinan dan dampak peristiwa yang merugikan tujuan | B: "Risiko: kebocoran data karena akun vendor tak dicabut" |
| Ancaman | Penyebab potensial kejadian merugikan | B: penyerang phishing |
| Kerentanan | Kelemahan yang bisa dieksploitasi ancaman | B: patch belum dipasang |

Risiko timbul bila ancaman bertemu kerentanan pada aset bernilai.

### Perilaku sistem
| Istilah | Definisi tegas | Contoh |
|---|---|---|
| Sinkron | Pemanggil menunggu hasil sebelum lanjut | B: validasi saldo sebelum transfer |
| Asinkron | Pemanggil tidak menunggu; hasil datang kemudian lewat antrean atau callback | B: notifikasi email lewat antrean |
| Idempotent | Operasi diulang menghasilkan efek akhir yang sama dengan sekali | B: PUT yang sama dua kali; permintaan bertoken idempotensi. S: "POST buat transaksi pasti idempotent" |
| Deterministik | Input sama selalu menghasilkan output sama | B: fungsi hitung biaya. S: pembuat UUID acak adalah deterministik |

Idempotent bukan deterministik: UUID acak tidak deterministik; penghapusan berulang idempotent walau respons pertama dan kedua berbeda.

### Operasi dan layanan
| Istilah | Definisi tegas | Contoh |
|---|---|---|
| Incident | Gangguan atau penurunan kualitas layanan yang tak direncanakan | B: API pembayaran timeout |
| Problem | Penyebab akar satu atau banyak incident | B: kebocoran koneksi yang memicu timeout berulang |
| Change | Penambahan, perubahan, atau penghapusan yang berdampak pada layanan | B: rilis versi baru |
| Monitoring | Memeriksa metrik dan ambang yang sudah diketahui | B: alarm CPU di atas ambang |
| Observability | Kemampuan menjelaskan keadaan internal dari log, metrik, trace, termasuk untuk pertanyaan tak terduga | B: menelusuri satu transaksi lintas layanan |

Monitoring menjawab "apakah rusak"; observability membantu menjawab "mengapa".

### Dokumen tata kelola
| Istilah | Definisi tegas | Contoh |
|---|---|---|
| Kebijakan | Pernyataan arah dan aturan dari manajemen | B: "Data rahasia wajib dienkripsi" |
| Standar | Persyaratan terukur yang wajib untuk memenuhi kebijakan | B: "Enkripsi minimal AES 256 (contoh)" |
| Prosedur | Langkah berurutan melaksanakan aktivitas | B: langkah rotasi kunci |
| Panduan | Rekomendasi tidak wajib untuk membantu keputusan | B: saran memilih algoritma |

Urutan: kebijakan -> standar -> prosedur; panduan melengkapi dan boleh dikecualikan, sisanya tidak.
