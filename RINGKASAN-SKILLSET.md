# Ringkasan skillset

Inti metode dari 28 skillset (`R-1-MB` sampai `R-28-MB`), dalam satu file. Isinya cara kerja dan aturan per bidang. Regulasi, standar, dan kerangka best practice dipisah ke [REFERENSI.md](REFERENSI.md).

**Per 6 November 2026.**

---

## Peta cepat

| Bidang | Folder | Status |
|---|---|---|
| Gadai saham | R-1 | Kerangka contoh bawaan |
| Pasar modal | R-2 | Kerangka, draf |
| Supply chain (SCM dan SCF) | R-3 | Kerangka contoh bawaan |
| Glosarium | R-4 | Aktif |
| Arsitektur IT | R-5 | Aktif |
| Backend engineering | R-6 | Aktif |
| Administrasi database (DBA) | R-7 | Aktif |
| DevOps, cloud, container, IaC | R-8 | Aktif |
| Digital marketing | R-9 | Aktif |
| Frontend dan UI-UX | R-10 | Aktif |
| Git management | R-11 | Aktif |
| IT audit | R-12 | Aktif, metode saja |
| IT compliance | R-13 | Aktif, metode saja |
| Manajemen proyek dan analisis bisnis | R-14 | Aktif |
| Operasi dan perbaikan berkelanjutan | R-15 | Aktif |
| Payment dan ledger | R-16 | Aktif |
| QA Lead dan manajemen pengujian | R-17 | Aktif |
| Rekayasa sistem | R-18 | Aktif |
| Otomasi pengujian | R-19 | Aktif |
| Video dan animasi | R-20 | Aktif |
| Pemetaan regulasi | R-21 | Lihat [REFERENSI.md](REFERENSI.md) |
| Regulasi BI untuk PJP | R-22 | Lihat [REFERENSI.md](REFERENSI.md) |
| Regulasi perbankan OJK | R-23 | Lihat [REFERENSI.md](REFERENSI.md) |
| Regulasi PDP, ITE, PSTE | R-24 | Lihat [REFERENSI.md](REFERENSI.md) |
| ISO 27001 | R-25 | Lihat [REFERENSI.md](REFERENSI.md) |
| IT Service Management | R-26 | Lihat [REFERENSI.md](REFERENSI.md) |
| Tata kelola risiko, data, privasi | R-27 | Lihat [REFERENSI.md](REFERENSI.md) |
| Fraud, KYC, AML operasi | R-28 | Aktif |

Folder R-1, R-2, dan R-3 adalah kerangka contoh. Arsipkan atau hapus bila tidak relevan bagi proyekmu (H24).

---

## Prinsip lintas bidang

- **Keamanan adalah syarat selesai**, bukan tahap akhir. Setiap tugas backend menjawab gerbang empat domain: sistem, data, komunikasi data, serta akses dan jaringan (H15).
- **Perubahan produksi lewat gerbang.** Database produksi butuh backup yang sudah diuji restore, rencana rollback, uji di lingkungan setara, dan persetujuan (H16). Layanan baru butuh gerbang kesiapan produksi (R-8).
- **Konfirmasi sebelum aksi keluar.** Commit, push, dan merge request selalu dikonfirmasi pemilik (H18). Deploy dan restart juga dikonfirmasi per aksi.
- **Keputusan milik manusia yang berwenang.** Asisten menyajikan opsi, dasar, dan trade-off. Yang memutuskan adalah pemilik produk, QA Lead bersama stakeholder, pejabat kepatuhan, atau auditor yang berwenang.
- **Jangan menebak platform atau versi.** Bahasa, framework, engine database, dan alat ditentukan proyek atau dibaca dari repo.
- **Keputusan arsitektur berupa ADR usulan** sampai pemilik menyetujui (H10).

---

## Per bidang

### R-1 Gadai saham (kerangka)
- Kerangka contoh. Jangan dibaca bila tugas tidak menyentuh gadai saham. Catatan anggota dibuat saat dibutuhkan, lalu diverifikasi.
- Langkah pertama selalu menentukan entitas dan izin, karena itu yang menentukan aturan yang berlaku. Jangan menyimpulkan regulasi sebelum itu jelas.
- **Jalur izin belum dipilih.** Itu keputusan pemilik proyek dan legal. Temuan regulasinya ada di REFERENSI.
- Catatan APU-PPT yang ada ditulis untuk PJP dan bank. **Belum tentu berlaku** untuk entitas gadai saham.

### R-2 Pasar modal (kerangka)
- Kerangka dengan 8 anggota instrumen dan alur. Semua masih draf. Catatan regulasi pasar modal belum ada.
- Langkah pertama selalu menentukan peran, instrumen, dan aktivitas. Itu menentukan regulator dan aturan yang berlaku.
- Jangan mengutip pasal atau angka dari hub ini. Kutip hanya dari catatan regulasi yang sudah diverifikasi.
- Beda dengan gadai saham. Jangan menyalin isi di antara keduanya.
- Obligasi, sukuk, reksa dana, dan infrastruktur pasar modal belum punya catatan.

### R-3 Supply chain, SCM dan SCF (kerangka)
- Dua jalur: **A.** SCM operasional (barang, inventori, logistik). **B.** SCF (pembiayaan berbasis transaksi rantai pasok). Jalur B bergantung pada data jalur A.
- Jalur B: tentukan entitas dan izin dulu sebelum memilih aturan.
- Asumsi kerja contoh: peran platform netral, dan pendana hanya institusi berizin. **Jalur belum diputuskan.**
- Hipotesis (belum diuji): bukti pengiriman dan penerimaan barang dari jalur A bisa menjadi dasar validasi invoice dan pencegahan pembiayaan ganda di jalur B.

### R-4 Glosarium istilah yang mirip tapi beda
- Istilah yang tertukar adalah sumber utama salah kontrak, desain, dan laporan. Gunakan definisinya saat menulis dokumen.
- Pola umum: satu istilah mengukur **seberapa banyak** (breadth), yang lain **seberapa terhubung** atau **seberapa cepat**.
- Cek cepat: kalau istilah tidak bisa diukur, jangan dipakai sebagai kriteria penerimaan.

### R-5 Arsitektur IT
- Mulai dari alur perancangan ujung ke ujung. Gerbang keputusannya ada di sana.
- Keputusan diturunkan dari skor terukur (Quality Attribute, utility tree, matriks keputusan berbobot), bukan selera.
- Hasil keputusan ditulis sebagai ADR berstatus usulan sampai pemilik menyetujui.
- Sederhana dulu. Gaya arsitektur memuat kapan microservices **tidak** perlu.

### R-6 Backend engineering
- Backend engineer menulis kode yang jelas dan teruji, paham konkurensi, dan tahu kapan memakai sync, async, antrean, atau cache.
- Keamanan dikerjakan di setiap tugas, bukan di akhir. Jawaban "tidak berlaku" harus beralasan.
- Pilih mekanisme dari kebutuhan terukur: sinkron bila pemanggil butuh hasil sekarang, antrean bila pekerjaan boleh menunggu, cache hanya dengan bukti baca berat dan toleransi basi tertulis.
- Semua jalur gagal dirancang: timeout, retry berbatas, idempotensi, DLQ, dan perilaku saat dependensi jatuh.
- Bahasa, versi, framework, broker, dan database ditentukan user atau dibaca dari proyek.

### R-7 Administrasi database (DBA)
- Urutan prioritas: integritas, ketersediaan data, keamanan, baru performa. Database cepat yang kehilangan data adalah kegagalan.
- **Backup yang belum pernah diuji restore dianggap tidak ada.**
- Perubahan produksi tidak dilakukan tanpa backup terverifikasi, rencana rollback, uji di lingkungan setara, dan jendela persetujuan (H16).
- Hak minimal dan jejak audit berlaku juga untuk akses DBA sendiri.
- Ukur sebelum mengubah: tuning dari bukti (rencana query, metrik tunggu), satu perubahan sekali, lalu verifikasi.
- Otomatiskan yang berulang. Runbook ada sebelum insiden, bukan saat insiden.
- Engine, versi, dan topologi dibaca dari lingkungan. Jangan menebak.

### R-8 DevOps, cloud, container, IaC
- Hub ini adalah cara membangun dan menjalankan. Keputusan rilis, SLO, dan kapasitas ada di R-15.
- Semua infrastruktur adalah kode, ditinjau, dan diterapkan lewat pipeline. Tidak ada perubahan manual di produksi tanpa jejak.
- Immutable: bangun artefak sekali, promosikan digest yang sama antarlingkungan, ganti dan jangan ubah.
- Hak minimal di semua lapisan. Rahasia tidak pernah masuk Git, image, atau log (H11).
- Setiap perubahan lewat gerbang kesiapan produksi: dapat diulang, rahasia aman, observabel, bisa di-rollback, kapasitas dan biaya, DR teruji, akses minimal, dan lokasi data diperiksa.
- Dependensi dan image dipin (H12). Git mengikuti H17 sampai H19.
- Aturan kerja asisten untuk operasi: konfirmasi per aksi untuk deploy dan restart, pemisahan lingkungan, data persisten, dan rahasia. Disetujui pemilik 5 November 2026.

### R-9 Digital marketing
- Mulai dari tujuan bisnis dan pelanggan, baru pilih kanal.
- Sembilan pilar: strategi dan funnel, SEO, iklan berbayar, konten dan media sosial, email dan CRM, kemitraan, analitik dan atribusi, CRO, serta privasi dan etika. Semuanya diukur dengan dampak pada tujuan bisnis.
- Tiga pengikat jawaban: terikat **bukti**, terikat **ekonomi** (CAC, LTV, margin, anggaran), dan terikat **batas** (privasi, regulasi periklanan, kebijakan platform, merek).
- Setiap klaim angka ditandai asalnya: data sendiri, benchmark (sebut sumber), atau asumsi (H5).
- Untuk produk keuangan atau yang memakai data pribadi, kepatuhan ikut dari awal.
- Keputusan arah merek, anggaran, dan klaim publik milik pemilik.

### R-10 Frontend dan UI-UX
- Frontend adalah rekayasa, UI/UX adalah keputusan tentang pengguna. Keduanya dikerjakan bersama.
- Framework, versi, dan design system ditentukan dari proyek. Bila sudah ada design system, ikuti.
- Tiga pengikat jawaban: terikat **pengguna**, terikat **bukti** (riset, data, tes kegunaan), dan terikat **batas** (aksesibilitas, keamanan, performa, regulasi).
- Setiap layar punya semua state: normal, memuat, kosong, error, sebagian gagal, dan tanpa izin.
- Aksesibilitas dan keamanan ikut definisi selesai.
- Usulan desain adalah usulan. Keputusan arah visual dan alur utama milik pemilik produk.

### R-11 Git management
- Riwayat Git adalah catatan kerja tim. Jaga agar jelas, dapat ditelusuri, dan aman.
- Strategi branching dan Conventional Commits ditetapkan tanpa atribusi Claude (H17).
- Commit, push, dan MR selalu dikonfirmasi pemilik (H18).
- Pull di awal sesi, dan konflik dibawa ke pemilik dengan opsi terbaik (H19).
- Asisten tidak pernah commit, push, atau membuka dan menggabungkan MR atas inisiatif sendiri.
- Operasi yang menulis ulang riwayat atau membuang pekerjaan butuh perintah eksplisit pemilik.
- Repo adalah aset yang diamankan: akses hak minimal, branch dilindungi, secret tidak pernah masuk, dan cadangan ada.

### R-12 IT audit
- Pertanyaan auditor: kriteria apa yang berlaku, bukti apa yang cukup dan andal, dan selisih apa di antaranya. Bukan "sistem ini bagus atau jelek".
- Tiga pengikat jawaban: terikat **kriteria**, terikat **risiko** (usaha sebanding risiko, lingkup tertulis), dan terikat **bukti** (relevan, andal, cukup, bisa diulang).
- Opini dan rating audit milik auditor yang berwenang. Asisten hanya menyajikan metode, program kerja, dan templat.
- Auditor tidak merancang atau menjalankan kontrol yang diauditnya.
- Pola jawaban: tujuan dan lingkup, kriteria, prosedur dan bukti, batasan, langkah berikutnya. Kalau bukti belum ada, tulis "belum dapat disimpulkan".

### R-13 IT compliance
- Kepatuhan TI adalah pekerjaan lini kedua. Memberi keahlian, dukungan, pemantauan, dan tantangan kepada pemilik kontrol (lini pertama).
- Rantai dasarnya: kewajiban, kebijakan, kontrol, bukti. Kewajiban tanpa kontrol hanya daftar harapan.
- Status patuh atau tidak patuh ditetapkan pejabat kepatuhan dan hukum, bukan asisten.
- Uji sekali, patuhi banyak: satu kontrol terpadu dipetakan ke banyak kewajiban, dengan satu pemilik dan satu bukti.
- Bukti dikumpulkan sebagai produk sampingan operasi, bukan kebut menjelang pemeriksaan.

### R-14 Manajemen proyek dan analisis bisnis
- Analisis bisnis dulu: dari tujuan bisnis ke kebutuhan dan acceptance criteria.
- Manajemen proyek: charter, WBS, risiko, perubahan, dan pelaporan. Charter dibuat dari `_templates/proyek.md` dan harus diisi sebelum keputusan lain.
- Acceptance criteria dari analisis kebutuhan menjadi dasar uji (R-17).
- Kebutuhan non-fungsional menjadi masukan Quality Attribute di R-5.

### R-15 Operasi dan perbaikan berkelanjutan
- Terukur dulu: SLO dan alert menentukan seberapa HA dan DR yang pantas.
- Perubahan aman: pipeline, rilis, dan rollback.
- Kapasitas dan biaya dikelola berkala.
- Loop evaluasi menutup siklus kembali ke kebutuhan bisnis dan ADR.
- Hub ini memegang keputusan dan kebijakan. Cara membangun dan menjalankan ada di R-8.

### R-16 Payment dan ledger engineering
- Uang bergerak, jadi kebenaran mengalahkan kecepatan. Kalau harus memilih, pilih lambat dan benar, lalu optimalkan.
- Ledger adalah sumber kebenaran saldo: jurnal seimbang yang append-only. Koreksi lewat jurnal pembalik, tidak pernah ubah atau hapus.
- Setiap operasi yang mengubah uang idempoten.
- Hasil timeout adalah "tidak diketahui", bukan "gagal". Dana tetap tertahan, status ditanyakan ke sumbernya, dan tidak ada kirim ulang buta.
- Rekonsiliasi harian tiga arah, dengan selisih yang punya pemilik dan batas waktu.
- Uang disimpan sebagai integer atau desimal pasti, tanpa float, selalu bersama kode mata uang.
- H15 dan H16 berlaku untuk semua pekerjaan ini.

### R-17 QA Lead dan manajemen pengujian
- Pertanyaan QA Lead: informasi kualitas apa yang dibutuhkan stakeholder untuk memutuskan, dan bagaimana mendapatkannya dengan risiko terendah?
- Tiga pengikat jawaban: terikat **konteks**, terikat **risiko**, dan terikat **bukti** (angka dari data atau stakeholder, jangan mengarang).
- Keputusan rilis milik stakeholder. Lead menyajikan status exit criteria, risiko residual, dan rekomendasi, tidak menyatakan "siap rilis" sepihak.
- Pola jawaban: rekomendasi, dasar, trade-off atau risiko, asumsi, langkah berikutnya.
- Desain test case ada di R-18. Baca aturan kerja QA Lead sebelum menjawab sebagai Lead.

### R-18 Rekayasa sistem
- Kode: bahasa dan framework ditentukan user, lalu ikuti idiomnya.
- Kontrak API dirancang contract-first. Desain database hemat CPU, RAM, dan I/O.
- Dokumentasi disediakan: flowchart, TSD, lalu manual book.
- Tiga jenis skenario uji wajib: normal, negatif, dan abnormal.
- Analisis dan rekayasa data mengikuti alur kerjanya masing-masing.

### R-19 Otomasi pengujian dan performance testing
- Hub ini adalah rekayasa otomasi: cara membangun, menjalankan, dan memelihara tes. Strategi tes proyek dan desain test case ada di tempat lain.
- Otomasi adalah kode produksi bagi tim uji. Perlu review, standar, pemilik, dan refactor.
- Tes yang flaky adalah bug. Perbaiki penyebabnya, atau karantina dengan batas waktu dan pemilik. Jangan retry tanpa batas.
- Otomatiskan yang bernilai: pilih dari risiko, frekuensi, stabilitas, dan biaya pelihara.
- Data uji sintetis tanpa PII, dengan seed agar bisa diulang.
- Tes keamanan negatif (akses tanpa izin ditolak, input jahat ditolak) adalah bukti untuk gerbang H15.

### R-20 Video dan animasi
- Animasi adalah komunikasi yang bergerak. Tiap detik harus melayani pesan, emosi, atau pemahaman.
- Urutan kerja tetap: brief, naskah, storyboard, animatic, baru produksi. Masalah di tahap awal jauh lebih murah.
- Teknis ditentukan sebelum produksi dari tujuan tayang, bukan saat ekspor.
- Suara dirancang bersama visual.
- Aksesibilitas wajib: caption, kontras, tanpa kedip berbahaya, hormati preferensi kurangi gerak.
- Lisensi aset, musik, font, wajah, dan klaim dicek, terutama untuk produk keuangan.
- Keputusan arah kreatif akhir milik pemilik produk.

### R-28 Fraud, KYC, dan AML operasi
- KYC dan AML memenuhi kewajiban regulasi. Anti-fraud melindungi pengguna dan penyelenggara. Data dan sinyalnya sering dibagi, tetapi pemilik dan ukurannya berbeda.
- Pendekatan berbasis risiko: intensitas pemeriksaan mengikuti risiko nasabah, produk, kanal, dan geografi.
- Keputusan "melapor atau tidak" dan "menolak atau menerima" milik manusia yang berwenang, bukan mesin. Sistem menyajikan bukti, menyimpan alasan, dan menjalankan keputusan.
- Kerahasiaan pelaporan (anti tipping-off) dirancang sejak awal.
- Setiap aturan dan ambang diuji dulu dalam mode bayangan, diukur (false positive), dan ditinjau berkala.
- Gerbang wajib sebelum rilis fitur onboarding, pemantauan, penyaringan, atau pelaporan.

### Bidang yang isinya di REFERENSI
R-12 dan R-13 punya metode di sini, tetapi standar yang dirujuk ada di REFERENSI. R-21 sampai R-27 seluruhnya regulasi, standar, atau kerangka tata kelola, jadi ada di REFERENSI.

---

## Cara memakai

- Untuk paham satu bidang, baca bagiannya di atas. Untuk detail, buka catatan hub di `knowledge/03-resources/R-n-MB`.
- Untuk regulasi, standar, dan kerangka best practice, lihat [REFERENSI.md](REFERENSI.md). Selalu cek status verifikasinya sebelum mengutip.
- Untuk menjawab pertanyaan lewat graf, pakai `python knowledge/brain.py tanya KATA...` dari folder `kit/`.
