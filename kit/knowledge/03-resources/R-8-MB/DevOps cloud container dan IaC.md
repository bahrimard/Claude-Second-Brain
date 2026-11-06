---
node_id: hub-devops-cloud
node_para: resource
title: Hub DevOps, cloud, container, dan IaC
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-05
summary: Pintu masuk rekayasa platform dan operasi cloud: prinsip, container, Kubernetes, IaC, CI/CD dan GitOps, fondasi cloud, keamanan rantai pasok, observabilitas, keandalan dan DR, plus gerbang kesiapan produksi.
hub: ya
relates: [DevOps - platform engineering metrik DORA dan jalur emas, DevOps - container OCI image registry dan hardening, DevOps - Kubernetes objek inti keamanan dan kapan jangan dipakai, DevOps - Infrastructure as Code state modul dan drift, DevOps - pelaksanaan CI-CD dan GitOps, DevOps - fondasi cloud landing zone IAM jaringan dan biaya, DevOps - keamanan cloud dan rantai pasok perangkat lunak, DevOps - implementasi observabilitas (metrik log trace SLO on-call), DevOps - keandalan dan DR di cloud, Operasi dan perbaikan berkelanjutan, CI-CD dan manajemen rilis, SRE dan observabilitas (SLI SLO alert postmortem), BCP dan DR (BIA RTO-RPO strategi latihan), Kapasitas dan biaya operasi (capacity planning FinOps), Backend engineering, Administrasi database (DBA), Git management, Arsitektur IT, Metode high availability dan scaling, Metode zona jaringan dan lapis gateway, Secure SDLC - keamanan dalam siklus pengembangan, Otomasi pengujian dan performance testing, QA Lead dan manajemen pengujian, IT compliance, Manajemen risiko pihak ketiga dan alih daya TI, Regulasi perbankan OJK, POJK 11-POJK.03-2022 penyelenggaraan TI oleh bank umum, ISO 27001 2022 Annex A kontrol, IT Service Management]
---
## Inti
- **Hub ini cara membangun dan menjalankan**; keputusan (rilis, SLO, RTO/RPO) di [[Operasi dan perbaikan berkelanjutan]].
- **Semua infrastruktur sebagai kode**, ditinjau dan diterapkan lewat pipeline; perubahan darurat dicatat dan ditinjau.
- **Immutable**: artefak dibangun sekali, digest sama lintas lingkungan.
- **Hak minimal**; rahasia tidak masuk Git, image, atau log (RULES H11).
- **Gerbang kesiapan produksi** sebelum siap: dapat diulang, rahasia aman, observabel, rollback, kapasitas, DR teruji, akses minimal, lokasi data diperiksa.
- **Aturan proyek berlaku** (dependensi dipin H12, keamanan H15, DBA H16, Git H17 sampai H19).
- **Aturan kerja asisten** (disetujui pemilik 2026-11-05): konfirmasi per aksi untuk deploy dan restart ([[DevOps - aturan kerja asisten]]).
- Klaim alat dan standar sebagian dicek; beberapa catatan anggota masih `verified: belum`.

## Detail
### Pembagian dengan Operasi dan perbaikan berkelanjutan
| Topik | Keputusan dan kebijakan (Operasi dan perbaikan berkelanjutan) | Cara membangun dan menjalankan (hub ini) |
|---|---|---|
| Rilis | Strategi rilis dan kriteria rollback: [[CI-CD dan manajemen rilis]] | Pipeline, GitOps, promosi artefak: [[DevOps - pelaksanaan CI-CD dan GitOps]] |
| Keandalan | SLI, SLO, error budget, insiden: [[SRE dan observabilitas (SLI SLO alert postmortem)]] | Mengumpulkan telemetri, alarm, dasbor, tracing: [[DevOps - implementasi observabilitas (metrik log trace SLO on-call)]] |
| Kelangsungan | BIA, RTO, RPO, kebijakan DR: [[BCP dan DR (BIA RTO-RPO strategi latihan)]] | Multi-AZ, backup lintas akun, runbook dan latihan failover di cloud: [[DevOps - keandalan dan DR di cloud]] |
| Kapasitas dan biaya | Target, anggaran, tinjauan: [[Kapasitas dan biaya operasi (capacity planning FinOps)]] | Autoscaling, tagging, kuota, dan kontrol biaya di akun cloud: [[DevOps - fondasi cloud landing zone IAM jaringan dan biaya]] |
| Infrastruktur | Prinsip "semua sebagai kode" (satu paragraf di cicd-release) | Modul, state, uji, drift: [[DevOps - Infrastructure as Code state modul dan drift]] |

### Router: tugas lawan catatan
| Butuh | Baca |
|---|---|
| Budaya DevOps, metrik DORA, lingkungan, dua belas faktor, platform internal dan golden path, kapan DevOps penuh tidak tepat | [[DevOps - platform engineering metrik DORA dan jalur emas]] |
| Menulis Dockerfile, tag lawan digest, registry, hardening runtime container, SBOM dan tanda tangan image | [[DevOps - container OCI image registry dan hardening]] |
| Objek Kubernetes, probe, requests dan limits, RBAC, network policy, pod security, kapan jangan pakai | [[DevOps - Kubernetes objek inti keamanan dan kapan jangan dipakai]] |
| Terraform dan sejenisnya: modul, state, plan dan apply, drift, uji IaC, pengelolaan rahasia di IaC | [[DevOps - Infrastructure as Code state modul dan drift]] |
| Pipeline CI/CD teknis, promosi artefak, GitOps, deployment progresif, rollback otomatis | [[DevOps - pelaksanaan CI-CD dan GitOps]] |
| Akun, organisasi, jaringan (VPC), IAM, region dan zona, pilihan layanan terkelola, biaya dan tagging | [[DevOps - fondasi cloud landing zone IAM jaringan dan biaya]] |
| Rahasia, KMS, pemindaian dependensi dan image, SBOM, provenance, kebijakan admisi, CSPM | [[DevOps - keamanan cloud dan rantai pasok perangkat lunak]] |
| Metrik, log, trace, alarm yang dapat ditindak, dasbor, audit trail, pemantauan biaya | [[DevOps - implementasi observabilitas (metrik log trace SLO on-call)]] |
| Multi-AZ, backup dan restore di cloud, failover, chaos dan game day, runbook DR | [[DevOps - keandalan dan DR di cloud]] |
| Perubahan skema dan data database produksi | [[Administrasi database (DBA)]] dan gerbang H16 |
| Alur Git, branch protection, tanda tangan commit | [[Git management]] |
| Keamanan aplikasi, API, dan jaringan di sisi kode | [[Backend engineering]] |
| Strategi uji dan lingkungan uji | [[Otomasi pengujian dan performance testing]], [[QA Lead dan manajemen pengujian]] |

### Alur membawa perubahan dari kode sampai produksi di cloud
| Tahap | Yang terjadi | Catatan |
|---|---|---|
| 1. Kode dan tinjauan | Perubahan aplikasi atau infrastruktur di cabang kerja, dibuka sebagai MR, ditinjau | Git: H17 sampai H19; asisten mengusulkan, pemilik mengonfirmasi commit, push, dan MR ([[Git management]]) |
| 2. Build dan uji | Build dapat diulang, unit dan integrasi, lint, pemeriksaan IaC (format, validasi, plan) | [[DevOps - pelaksanaan CI-CD dan GitOps]], [[DevOps - Infrastructure as Code state modul dan drift]], [[Test automation - CI pipeline paralelisasi retry dan pengelolaan uji flaky]] |
| 3. Analisis keamanan | SAST, pemindaian dependensi dan secret, pemindaian image dan IaC | [[DevOps - keamanan cloud dan rantai pasok perangkat lunak]], [[Secure SDLC - keamanan dalam siklus pengembangan]] |
| 4. Artefak | Image dibangun sekali, diberi digest, SBOM, ditandatangani, disimpan di registry internal | [[DevOps - container OCI image registry dan hardening]] |
| 5. Rencana infrastruktur | Plan IaC ditinjau terpisah dari kode aplikasi; apply lewat pipeline dengan identitas mesin | [[DevOps - Infrastructure as Code state modul dan drift]] |
| 6. Promosi lintas lingkungan | Digest yang sama naik dari uji ke pra-produksi ke produksi; yang berbeda hanya konfigurasi | [[DevOps - platform engineering metrik DORA dan jalur emas]], [[Test automation - data uji dan lingkungan]] |
| 7. Perubahan database | Bila ada, lewat gerbang H16 dan pola expand/contract | [[DBA - perubahan skema migrasi data dan upgrade versi]] |
| 8. Penerapan bertahap | GitOps atau pipeline menerapkan dengan strategi dari kebijakan rilis (rolling, canary, blue-green) | [[CI-CD dan manajemen rilis]], [[DevOps - Kubernetes objek inti keamanan dan kapan jangan dipakai]] |
| 9. Verifikasi dan pengamatan | Smoke test, SLI selama jendela pengamatan, rollback otomatis atau manual bila memburuk | [[DevOps - implementasi observabilitas (metrik log trace SLO on-call)]] |
| 10. Rekam dan belajar | Catatan rilis, jejak persetujuan, tiket, tinjauan pascarilis | [[Perbaikan berkelanjutan (PDCA PIR tech debt KPI)]], [[IT Service Management]] |

### Gerbang kesiapan produksi
Layanan atau perubahan besar dianggap siap hanya bila semua pertanyaan di bawah terjawab dengan bukti. Yang belum terjawab dicatat sebagai risiko terbuka dengan pemilik, tidak dilewati diam-diam (semangat H15).

| Pertanyaan | Bukti minimal | Catatan |
|---|---|---|
| **Dapat diulang dari kode?** | Seluruh lingkungan (jaringan, klaster, layanan) dapat dibuat ulang dari repositori; pipeline hijau; tidak ada langkah manual tersembunyi; drift dipantau | [[DevOps - Infrastructure as Code state modul dan drift]], [[DevOps - pelaksanaan CI-CD dan GitOps]] |
| **Rahasia aman?** | Tidak ada rahasia di Git, image, variabel pipeline polos, atau log; rahasia diambil dari penyimpan khusus dengan rotasi dan akses minimal | [[DevOps - keamanan cloud dan rantai pasok perangkat lunak]] |
| **Observabel?** | SLI dan alarm yang dapat ditindak ada sebelum rilis; log terstruktur tanpa data sensitif; trace lintas layanan; dasbor dan runbook | [[DevOps - implementasi observabilitas (metrik log trace SLO on-call)]], [[SRE dan observabilitas (SLI SLO alert postmortem)]] |
| **Dapat di-rollback?** | Langkah rollback tertulis dan pernah dicoba; artefak versi sebelumnya masih ada; kompatibilitas skema database terjaga | [[CI-CD dan manajemen rilis]], [[DBA - perubahan skema migrasi data dan upgrade versi]] |
| **Kapasitas dan biaya?** | Requests/limits dan autoscaling dikalibrasi dari uji beban; kuota dan anggaran ada; pemilik biaya jelas | [[Kapasitas dan biaya operasi (capacity planning FinOps)]], [[DevOps - fondasi cloud landing zone IAM jaringan dan biaya]] |
| **DR teruji?** | Backup dengan restore terbukti (termasuk lintas akun atau wilayah sesuai kebijakan); latihan failover pernah dijalankan dengan hasil tercatat; RTO dan RPO terukur | [[DevOps - keandalan dan DR di cloud]], [[BCP dan DR (BIA RTO-RPO strategi latihan)]], [[DBA - backup restore PITR dan uji pemulihan]] |
| **Akses minimal?** | Peran per tugas, tanpa akun bersama; akses produksi manusia sementara dan tercatat; identitas mesin sempit; pemisahan tugas pembuat dan penyetuju | [[DevOps - fondasi cloud landing zone IAM jaringan dan biaya]], [[Git - tata kelola repo peran branch protection dan akses]], [[Backend - autentikasi otorisasi secret dan akses layanan]] |
| **Kepatuhan lokasi data diperiksa?** | Letak data dan pemrosesan (region, cadangan, log, penyedia pendukung) dipetakan dan dicocokkan dengan kewajiban yang berlaku; keputusan dan pemiliknya tercatat | Lihat bagian "Lokasi data dan regulasi" di bawah |

### Lokasi data dan regulasi
Lokasi pusat data, cadangan, dan pemrosesan adalah keputusan regulatori, bukan sekadar pilihan harga atau latensi. Jangan mengutip pasal atau angka dari ingatan. Rujukan di kit: [[POJK 11-POJK.03-2022 penyelenggaraan TI oleh bank umum]] (`verified` 2026-10-30; catatan itu sendiri menyebut aturan induknya mengikat bank, bukan penyelenggara non-bank secara langsung, dan keterikatan bisa datang lewat kontrak dengan bank mitra), peta lebih luas di [[Regulasi perbankan OJK]], dan sisi pihak ketiga di [[Manajemen risiko pihak ketiga dan alih daya TI]]. Penyedia cloud diperlakukan sebagai pihak ketiga: pertimbangkan hak audit, subkontrak, rencana keluar (portabilitas), dan notifikasi insiden saat memilih layanan. Aturan yang berlaku untuk entitas pemilik (bank, penyelenggara pembayaran, pialang, dan sebagainya) ditentukan oleh tim kepatuhan, bukan oleh catatan teknis ini.

### Prinsip lintas catatan
1. **Semua infrastruktur sebagai kode dan ditinjau.** Perubahan infrastruktur melewati MR dan plan yang dibaca manusia, seperti kode aplikasi.
2. **Tidak ada perubahan manual di produksi tanpa jejak.** Akses konsol untuk membaca boleh; mengubah lewat konsol hanya untuk darurat, dicatat, lalu dikembalikan ke kode (rekonsiliasi drift).
3. **Immutable lebih baik daripada patch di tempat.** Ganti image atau instance dengan versi baru; jangan masuk ke server atau kontainer untuk memperbaiki.
4. **Hak minimal.** Peran sempit, kredensial berumur pendek, akses produksi sementara, identitas mesin terpisah per layanan dan per lingkungan.
5. **Dependensi dan image dipin sesuai RULES H12**: versi persis, hanya rilis berumur 14 hari ke atas, skrip instalasi dimatikan, instalasi terkunci di CI; untuk container dan IaC artinya digest image, versi provider dan modul dipin, dan lockfile dikomit.
6. **Keamanan empat domain sesuai RULES H15**: sistem, data, komunikasi data, serta akses dan jaringan. Catatan di hub ini menambah sisi platform; tabel pertanyaannya tetap di [[Backend engineering]] ([[Backend - keamanan aplikasi dan sistem]], [[Backend - keamanan data - klasifikasi enkripsi kunci dan siklus hidup]], [[Backend - keamanan komunikasi data koneksi dan jaringan]], [[Backend - autentikasi otorisasi secret dan akses layanan]]).
7. **Perubahan database produksi lewat gerbang RULES H16** di [[Administrasi database (DBA)]], termasuk bila dijalankan dari pipeline atau operator di klaster: backup terbaru dengan restore terbukti, uji di lingkungan setara, rencana rollback, jendela dan persetujuan, pemantauan.
8. **Perubahan Git mengikuti RULES H17 sampai H19.** Strategi branching dan Conventional Commits tanpa atribusi Claude; pull di awal sesi; konflik dibawa ke pemilik. **Asisten tidak pernah menjalankan commit, push, atau MR tanpa konfirmasi pemilik**, termasuk commit yang mengubah kode infrastruktur dan manifes deployment ([[Git - protokol asisten - konfirmasi awal sesi dan laporan konflik]]).
9. **Rahasia dan PII tidak masuk Git, log, atau contoh** (H11). Contoh di catatan memakai placeholder.
10. **Praktik yang disarankan (bukan aturan RULES)**: untuk perintah yang mengubah lingkungan nyata (apply IaC, deploy, hapus sumber daya), asisten menyiapkan plan atau diff dan menunggu persetujuan pemilik, bukan menjalankannya atas inisiatif sendiri.
11. **Otomatiskan pemeriksaan, bukan persetujuan.** Pipeline menolak yang tidak lolos; manusia yang berwenang menyetujui perubahan produksi, terpisah dari pembuatnya ([[CI-CD dan manajemen rilis]]).

### Anti-pattern lintas catatan
| Anti-pattern | Akibat | Perbaikan |
|---|---|---|
| Klaster atau akun dibuat lewat klik konsol "sementara" | Drift, tidak bisa dibuat ulang, tidak ada jejak | Impor ke kode atau hapus; larang lewat peran |
| Satu akun cloud untuk semua lingkungan | Radius ledakan besar, pemisahan tugas sulit | Akun atau proyek per lingkungan ([[DevOps - fondasi cloud landing zone IAM jaringan dan biaya]]) |
| Tag `latest` atau versi tak dipin | Deploy tidak dapat diulang, rollback tak pasti | Digest dan versi dipin |
| Rahasia di variabel pipeline polos atau manifes | Bocor lewat log dan riwayat | Penyimpan rahasia terkelola |
| Mengadopsi platform rumit demi tren | Beban operasi lebih besar dari manfaat | Mulai dari yang terkecil yang memenuhi kebutuhan ([[DevOps - platform engineering metrik DORA dan jalur emas]]) |
| DR hanya di dokumen | Gagal saat dibutuhkan | Latihan berkala dengan bukti |

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| Pembagian peran Operasi dan perbaikan berkelanjutan lawan hub ini, alur perubahan, gerbang kesiapan, prinsip lintas catatan | praktik umum, bukan klaim sumber | - |
| Aturan H11, H12, H15, H16, H17 sampai H19 | cocok dengan RULES proyek (dibaca langsung) | knowledge/RULES.md |
| Lokasi data dan keterikatan POJK 11/2022 pada bank (tanpa pasal) | cocok dengan catatan kit, `verified` 2026-10-30; tidak dikutip dari ingatan | [[POJK 11-POJK.03-2022 penyelenggaraan TI oleh bank umum]] |
| Klaim alat dan standar spesifik | didelegasikan ke catatan anggota; hub tidak mengklaim sendiri sehingga `verified` tetap belum | lihat catatan anggota |

Batas: catatan ini adalah rujukan metode rekayasa platform, bukan nasihat hukum, pernyataan kepatuhan, atau keputusan rilis; keputusan rilis dan kepatuhan tetap di tangan pemilik dan pihak berwenang.

## Verifikasi (2026-11-05)
Klaim yang dikutip dicek ke sumber resmi atau sumber sekunder yang konsisten. Isi praktik umum dalam catatan ditulis dari praktik umum, bukan dikutip dari standar.
- ISO/IEC 27001:2022: https://www.kiwa.com/en/news/changes--to-isoiec-270012022/ (sumber sekunder yang konsisten)
- POJK 11/2022 (catatan kit, status verified 2026-10-30): catatan di 03-resources/R-23-MB
