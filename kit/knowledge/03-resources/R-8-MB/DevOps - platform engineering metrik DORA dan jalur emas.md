---
node_id: met-devops-prinsip-platform
node_para: resource
title: DevOps dan platform engineering - prinsip, metrik DORA, lingkungan, dan jalur emas
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-03
summary: Prinsip DevOps dan platform engineering: kepemilikan end-to-end, otomasi, metrik DORA, lingkungan, dua belas faktor, immutable, platform internal dan golden path, dan kapan DevOps penuh tidak cocok bagi tim kecil.
part_of: [DevOps cloud container dan IaC]
relates: [Operasi dan perbaikan berkelanjutan, CI-CD dan manajemen rilis, SRE dan observabilitas (SLI SLO alert postmortem), Perbaikan berkelanjutan (PDCA PIR tech debt KPI), DevOps - container OCI image registry dan hardening, DevOps - Kubernetes objek inti keamanan dan kapan jangan dipakai, DevOps - Infrastructure as Code state modul dan drift, DevOps - pelaksanaan CI-CD dan GitOps, DevOps - implementasi observabilitas (metrik log trace SLO on-call), QA Lead dan manajemen pengujian, Otomasi pengujian dan performance testing, Test automation - data uji dan lingkungan, Secure SDLC - keamanan dalam siklus pengembangan, IT audit, Git management]
---
## Inti
- **DevOps adalah cara kerja**, bukan jabatan atau alat: tim pembangun ikut memegang produksi.
- **Ukur dengan lima metrik DORA** (lead time, frekuensi deploy, pemulihan deploy gagal, change fail rate, deployment rework rate) untuk belajar, bukan target individu; definisi dicek dora.dev 2026-11-03.
- **Kepemilikan end-to-end tak menghapus pemisahan tugas**: pembuat perubahan tak menyetujui sendiri rilis produksi ([[CI-CD dan manajemen rilis]]).
- **Pisahkan lingkungan** (dev, uji, pra-produksi, produksi) dengan akses, data, dan identitas berbeda; definisinya sama.
- **Bangun sekali, ganti bukan ubah (immutable)**; konfigurasi di luar artefak.
- **Platform internal adalah produk; golden path bersifat opsional**. Platform yang jadi antrean tiket justru melambat.
- **Jangan DevOps-kan tim kecil penuh**: pilih praktik dengan imbal terbesar dan layanan terkelola.

## Detail
### Budaya dan praktik
| Prinsip | Artinya dalam praktik | Tanda sehat | Tanda sakit |
|---|---|---|---|
| Kepemilikan end-to-end | Tim yang membuat layanan juga memegang alarm, runbook, dan biaya | Tim tahu SLO dan biaya layanannya | Pengembang "melempar ke ops", insiden tanpa pemilik |
| Otomasi | Build, uji, deploy, dan provisioning lewat kode | Perubahan produksi rutin dan membosankan | Langkah manual berantai, "hanya Budi yang tahu" |
| Umpan balik cepat | Hasil build dan uji dalam menit, telemetri produksi dalam hitungan detik sampai menit | Kegagalan ditemukan dekat dengan sumbernya | Bug baru ketahuan dari pelanggan |
| Perubahan kecil dan sering | Batch kecil menurunkan risiko tiap rilis | Rollback sederhana, diff mudah ditinjau | Rilis besar bulanan dengan beku panjang |
| Mengurangi toil | Pekerjaan operasional berulang dan manual diotomasi atau dihapus | Ada waktu berkala untuk menghapus toil | Tim sibuk memadamkan api yang sama |
| Belajar dari kegagalan | Tinjauan pascainsiden tanpa menyalahkan, perbaikan ditindaklanjuti | Insiden menghasilkan perubahan sistem | Insiden berakhir dengan menyalahkan orang ([[Perbaikan berkelanjutan (PDCA PIR tech debt KPI)]]) |

Pemisahan tugas dan jejak audit adalah syarat tambahan di sektor keuangan: persetujuan, identitas, dan log pipeline disimpan sebagai bukti ([[IT audit]]). Praktik budaya ini adalah praktik umum; DORA memuat daftar kemampuan (misalnya continuous integration, continuous delivery, trunk-based development, deployment automation, monitoring dan observability, pervasive security, platform engineering, working in small batches) yang dapat dipakai sebagai daftar periksa kematangan.

### Metrik pengiriman DORA
DORA mengelompokkan lima metrik menjadi dua kelompok.

| Kelompok | Metrik | Definisi singkat |
|---|---|---|
| Throughput | Change lead time | Waktu dari perubahan di-commit ke version control sampai berjalan di produksi |
| Throughput | Deployment frequency | Seberapa sering deploy terjadi dalam satu periode (atau jarak antar-deploy) |
| Throughput | Failed deployment recovery time | Waktu pulih dari deploy yang gagal dan butuh intervensi segera |
| Instability | Change fail rate | Proporsi deploy yang butuh intervensi segera, misalnya rollback atau hotfix |
| Instability | Deployment rework rate | Proporsi deploy yang tidak direncanakan dan muncul akibat insiden produksi |

Catatan: dora.dev mencatat metrik ini berkembang dari model empat kunci lama dan istilah waktu pemulihan kini disebut failed deployment recovery time (sebelumnya MTTR). Daftar empat kunci lama dan alasannya tidak terverifikasi dari halaman panduan itu; baca riwayatnya bila perlu. Edisi dan rumusan bisa berubah lagi, verifikasi ke dora.dev.

Cara memakainya:
- Ukur per layanan atau per aliran nilai, bukan per orang; jadikan titik awal diskusi, bukan target yang dikejar angka.
- Baca throughput dan instability bersamaan. Mengebut deploy sambil change fail rate naik bukan kemajuan.
- Sumber data: pipeline (waktu commit dan deploy), catatan rilis, dan sistem insiden ([[IT Service Management]]).
- Jangan dibandingkan lintas organisasi tanpa memahami konteks (sistem inti perbankan vs aplikasi internal).

### Lingkungan dan pemisahannya
| Lingkungan | Tujuan | Data | Akses | Catatan |
|---|---|---|---|---|
| Dev | Pengembangan dan eksperimen cepat | Sintetis atau anonim | Pengembang luas | Boleh dibuat dan dibuang sesuka hati; sebaiknya efemeral per cabang atau per pengembang |
| Uji (test/QA) | Uji fungsional, integrasi, otomatis | Anonim atau sintetis terkelola | Tim QA dan pengembang | Data dan stub terkelola ([[Test automation - data uji dan lingkungan]]) |
| Pra-produksi (staging) | Uji akhir mirip produksi: kinerja, DR, migrasi | Anonim, volume realistis | Terbatas | Topologi dan versi sama dengan produksi; menjadi tempat latihan rilis dan rollback |
| Produksi | Melayani pelanggan | Data nyata | Minimal, sementara, tercatat | Perubahan hanya lewat pipeline; tidak ada akses tulis langsung dari pengembang |

Aturan: lingkungan dibuat dari kode yang sama (IaC), data produksi nyata tidak dipakai di lingkungan rendah, kredensial dan identitas tidak dibagi antar lingkungan, dan satu artefak dipromosikan naik ([[CI-CD dan manajemen rilis]]). Pemisahan di cloud idealnya sampai tingkat akun atau proyek ([[DevOps - fondasi cloud landing zone IAM jaringan dan biaya]]). Kesetaraan lingkungan adalah sumber utama "jalan di staging, gagal di produksi".

### Aplikasi dua belas faktor (ringkas)
Dua belas faktor (12factor.net) adalah metodologi untuk aplikasi layanan yang mudah di-deploy di cloud. Ringkasan dengan kata sendiri:

| # | Faktor | Intinya | Dampak ke platform |
|---|---|---|---|
| 1 | Codebase | Satu basis kode terlacak, banyak deploy | Satu repo per layanan atau aturan monorepo jelas ([[Git - monorepo submodule LFS repo besar dan aset biner]]) |
| 2 | Dependencies | Dependensi dideklarasikan eksplisit dan diisolasi | Lockfile, image berbasis digest (H12) |
| 3 | Config | Konfigurasi di lingkungan, bukan di kode | Rahasia dari penyimpan khusus, bukan dari image |
| 4 | Backing services | Database, antrean, cache sebagai sumber daya terlampir | Ganti lewat konfigurasi, bukan kode |
| 5 | Build, release, run | Tiga tahap terpisah | Pipeline membangun sekali, rilis = artefak + konfigurasi |
| 6 | Processes | Proses tanpa state | State di backing service; mudah diskalakan dan diganti |
| 7 | Port binding | Aplikasi mandiri, melayani lewat port | Cocok untuk container dan load balancer |
| 8 | Concurrency | Skala keluar dengan menambah proses | Autoscaling horizontal |
| 9 | Disposability | Start cepat, mati rapi | Penting untuk rolling update dan spot atau preemptible |
| 10 | Dev/prod parity | Dev, staging, produksi semirip mungkin | Lingkungan dari IaC yang sama |
| 11 | Logs | Log sebagai aliran peristiwa | Tulis ke stdout; pengumpul log di platform ([[DevOps - implementasi observabilitas (metrik log trace SLO on-call)]]) |
| 12 | Admin processes | Tugas administratif sebagai proses sekali jalan | Job migrasi dan tugas operasional lewat pipeline atau job, bukan SSH |

Catatan penerapan: faktor yang paling sering dilanggar adalah konfigurasi di image (faktor 3), state di lokal disk (6), dan tugas admin lewat SSH (12). Migrasi database sebagai tugas admin tunduk pada gerbang H16 ([[DBA - perubahan skema migrasi data dan upgrade versi]]). Dua belas faktor adalah panduan, bukan hukum; sistem inti dengan state berat memerlukan pertimbangan sendiri.

### Immutable lawan mutable
| Aspek | Immutable (ganti) | Mutable (ubah di tempat) |
|---|---|---|
| Cara memperbarui | Bangun image atau instance baru, tukar | Masuk ke mesin, patch, restart |
| Konsistensi | Semua instans identik dari artefak yang sama | Drift antar mesin seiring waktu |
| Rollback | Tukar kembali ke versi sebelumnya | Sulit, tergantung ingatan perubahan |
| Jejak audit | Perubahan = perubahan kode dan artefak | Perubahan tersebar, sering tak tercatat |
| Biaya | Butuh pipeline build dan registri yang baik | Murah di awal, mahal belakangan |
| Cocok untuk | Layanan aplikasi, node klaster, image dasar | Sistem warisan, database dengan state berat (dengan kontrol ketat) |

Prinsip: perlakukan server sebagai ternak (diganti), bukan hewan peliharaan (dirawat), kecuali ada alasan kuat. Di mana patch di tempat tak terhindarkan (database tertentu, perangkat), tetap lewat prosedur terkontrol dan tercatat.

### Platform internal dan jalur emas (golden path)
Platform internal adalah kumpulan kemampuan bersama (pipeline, templat layanan, basis data terkelola, penyimpan rahasia, observabilitas, kontrol keamanan) yang disajikan lewat antarmuka seperti portal, API, CLI, atau templat. Menurut white paper CNCF dan halaman kemampuan DORA, platform diperlakukan sebagai produk bagi pengembang internal; ia dimulai dari lapisan tipis yang memberi konsistensi.

| Elemen | Praktik |
|---|---|
| Golden path | Jalur yang direkomendasikan dan sudah mencakup keamanan, observabilitas, dan kepatuhan: templat layanan, pipeline, manifes dasar |
| Self-service | Tim meminta dan menerima kemampuan (basis data, namespace, pipeline) tanpa tiket manual |
| Opsional | Tim boleh menyimpang dengan alasan dan menanggung biayanya; jalur emas harus lebih mudah, bukan wajib buta |
| Produk | Ada pemilik produk, umpan balik pengguna, ukuran adopsi dan kepuasan |
| Mulai kecil | Mulai dari kebutuhan umum dan beberapa tim awal, bukan peluncuran besar-besaran |

Jebakan yang disebut DORA: membangun tanpa riset pengguna, standar kaku, tim platform menjadi antrean tiket, peluncuran big-bang, dan solusi satu ukuran untuk semua. DORA juga mencatat kurva J (kinerja bisa turun dulu), dan platform yang tak dikelola baik dapat menurunkan throughput atau stabilitas meski produktivitas naik.

### Self-service lawan kontrol
| Pendekatan | Kelebihan | Risiko | Pegangan |
|---|---|---|---|
| Self-service penuh tanpa pagar | Cepat | Biaya liar, konfigurasi tak aman | Tidak cocok untuk produksi finansial |
| Tiket manual ke tim platform | Terkontrol | Antrean, shadow IT | Hanya untuk kasus langka |
| Self-service dengan pagar (policy as code, kuota, templat) | Cepat dan terkontrol | Butuh investasi awal | Pilihan umum: izinkan yang aman, tolak otomatis yang tidak, eskalasi yang berisiko |

Pagar (guardrail) di produksi mengikuti hak minimal dan pemisahan tugas: kemampuan membuat sumber daya tidak sama dengan kemampuan menyetujui perubahan produksi ([[DevOps - keamanan cloud dan rantai pasok perangkat lunak]]).

### Kapan DevOps penuh tidak tepat untuk tim kecil
| Situasi | Rekomendasi |
|---|---|
| Satu sampai dua tim, satu monolit | Cukup CI otomatis, IaC dasar, deploy terskrip, pemantauan dasar, layanan terkelola; tanpa tim platform |
| Tidak ada yang menguasai operasi klaster | Hindari Kubernetes swakelola; pilih PaaS atau container terkelola ([[DevOps - Kubernetes objek inti keamanan dan kapan jangan dipakai]]) |
| Persyaratan pemisahan tugas ketat | Pecah peran lewat pipeline dan persetujuan, bukan dengan memperbanyak orang |
| Beban operasional didominasi insiden | Kurangi toil dan perbaiki observabilitas dulu sebelum menambah alat |
| Regulasi mensyaratkan kontrol tambahan | Otomatiskan kontrol (jejak, persetujuan) ketimbang prosedur manual berlapis |

Prinsipnya: kompleksitas platform harus sebanding dengan skala dan jumlah tim. Prinsip "you build it, you run it" butuh kapasitas on-call dan kematangan; tim kecil bisa memakai rotasi sederhana dan runbook ([[SRE dan observabilitas (SLI SLO alert postmortem)]]).

### Hubungan dengan QA dan test automation
- Pipeline adalah tempat uji otomatis dijalankan sebagai gerbang; strategi dan piramida uji ada di [[Otomasi pengujian dan performance testing]], kebijakan kualitas dan keputusan layak rilis di [[QA Lead dan manajemen pengujian]].
- Lingkungan uji dan data uji dibuat dari IaC yang sama; ketersediaannya adalah bagian platform ([[Test automation - data uji dan lingkungan]]).
- Hasil uji dan metrik DORA saling melengkapi: change fail rate tinggi mengindikasikan lubang di gerbang uji.
- Keputusan layak rilis tetap di manusia yang berwenang; platform hanya menyediakan buktinya.

### Anti-pattern
| Anti-pattern | Mengapa buruk | Perbaikan |
|---|---|---|
| Tim DevOps sebagai silo baru di antara dev dan ops | Memindahkan hambatan, bukan menghilangkannya | Tim platform melayani, tim produk memiliki layanannya |
| Metrik DORA jadi target individu atau bonus | Mendorong manipulasi angka | Pakai untuk belajar dan tren tim |
| Platform dibangun tanpa pengguna | Tidak dipakai | Riset pengguna dan produk iteratif |
| "Lift and shift" server mutable ke cloud tanpa perubahan | Biaya naik, keuntungan tidak ada | Rancang ulang bertahap sesuai kebutuhan |
| Menyalin arsitektur raksasa teknologi | Biaya kompleksitas tinggi | Ukur kebutuhan nyata |

### Kapan jangan
Jangan membangun platform internal untuk satu atau dua tim. Jangan memakai metrik DORA sebagai alat penilaian kinerja individu. Jangan menghapus pemisahan tugas atas nama kecepatan DevOps. Jangan memakai dua belas faktor secara dogmatis pada sistem yang secara inheren stateful tanpa menimbang alternatif.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| Lima metrik DORA: change lead time, deployment frequency, failed deployment recovery time, change fail rate, deployment rework rate; dikelompokkan throughput dan instability | cocok | https://dora.dev/guides/dora-metrics/ |
| Metrik berevolusi dari model empat kunci; MTTR menjadi failed deployment recovery time | cocok (halaman menyebut pergeseran itu); rincian empat kunci lama tak terverifikasi dari halaman tersebut | https://dora.dev/guides/dora-metrics/ |
| Dua belas faktor dan judul tiap faktor | cocok | https://12factor.net/ |
| Platform engineering: golden path, self-service, produk internal, jebakan, kurva J | cocok | https://dora.dev/capabilities/platform-engineering/ |
| Daftar kemampuan DORA yang disebut (CI, CD, trunk-based development, monitoring dan observability, pervasive security, platform engineering, small batches) | cocok | https://dora.dev/capabilities/ |
| Platform internal: definisi, platform sebagai produk, mulai dari lapisan tipis, kapan bernilai | cocok | https://tag-app-delivery.cncf.io/whitepapers/platforms/ |
| Budaya DevOps, lingkungan, immutable lawan mutable, self-service lawan kontrol, tim kecil, hubungan dengan QA | praktik umum, bukan klaim sumber | - |
