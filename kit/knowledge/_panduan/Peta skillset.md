# Peta skillset

> Panduan untuk Claude, di luar PARA dan graf. Nama dalam tanda kutip balik yang bukan berkas adalah catatan di graf: baca dengan `brain.py read NAMA --inti`.

## Inti
- Skillset disimpan sebagai catatan graf di `03-resources`, satu folder `R-n-KODE` per bidang, dibaca lewat alur H1 (`tanya`, lalu `read --section`). `brief` menampilkan **ringkasan folder** (hub) saja; isi folder dilihat lewat `ctx NAMA RINGKASAN`.
- **Pilih hub dari jenis tugas** (tabel di bawah), lalu baca catatan anggotanya yang relevan, bukan seluruh hub.
- **Aksi berefek samping** (git, database produksi, deploy, hapus, kirim keluar) selalu lewat tabel **Pra-aksi** di bawah dulu, apa pun hubnya.
- **Keputusan arsitektur** ditulis sebagai ADR berstatus usulan; pemilik yang menyetujui (H10).
- **Regulasi** (PDP, BI untuk PJP, OJK dan perbankan) ada di folder resource `Regulasi PDP ITE dan PSTE`, `Regulasi Bank Indonesia untuk PJP`, dan `Regulasi perbankan OJK`, dipetakan lintas folder di `Pemetaan regulasi ke standar dan metode`. Jangan mengutip regulasi dari ingatan; kutip hanya dari catatan bertipe regulation dengan `verified` berupa tanggal, dan sebut statusnya. Catatan `verified: belum` belum boleh dikutip sebagai fakta berpasal.
- **Istilah berubah**: "PJP Kategori 1/2/3" (aturan BI lama) sejak 31 Maret 2026 menjadi **paket aktivitas PJP 1 (1A/1B), 2, 3** di aturan baru; baca `Regulasi Bank Indonesia untuk PJP`.
- Regulasi berubah cepat: cek `verified` dan jalankan `brain.py check` (peringatan basi setelah 180 hari) sebelum mengandalkan angka.
- **Standar berlisensi** (ISO, ITIL, PMBOK, BABOK) hanya ringkasan dengan kata sendiri dan bertanda `verified: belum`: bukan pengganti dokumen resmi.
- **Prioritas ITSM** (bawaan kit, usulan): regulasi wajib dan utama, lalu standar (ISO sesuai bidang) sebagai nilai tambah dan daya saing, lalu best practice (ITIL 4) nice to have. Baca `Urutan prioritas ITSM - regulasi standar best practice`; untuk bidang lain belum dikonfirmasi.
- **Istilah dipakai dengan tepat**: lihat `Glosarium istilah yang mirip tapi beda` (mis. komprehensif lawan holistik).

## Cara memakai peta ini
1. **Cocokkan tugas ke satu hub** di tabel "Tugas lawan hub". Bila tidak ada baris yang cocok, jalankan `brain.py find KATA` lalu `ctx`.
2. **Baca kolom "Mulai dari"**, lalu catatan anggotanya yang relevan lewat `brain.py read NAMA` (atau `--section`). Jangan memotong keluaran dengan `head` atau `tail`: bagian yang terpotong bisa memuat aturan penentu.
3. **Aksi berefek samping** melewati tabel "Pra-aksi" dulu.
4. **Konvensi proyek menang atas bawaan kit.** Bila repo sudah punya strategi (ADR, CONTRIBUTING, riwayat commit), ikuti itu; kit hanya mengusulkan bila belum ada.
5. Setelah selesai, tulis capture (H4, H6).

## Pra-aksi: apa yang wajib dicek
| Aksi | Cek dulu | Gerbang |
|---|---|---|
| Buat branch, commit, push, MR | `git status`, `git log --oneline`, `git branch -a`, `docs/adr/`, CONTRIBUTING; `git config user.name` dan `user.email` (kosong: tanya, jangan setel sendiri) | `Git management`, H17 sampai H19; konfirmasi per aksi |
| Ubah database produksi | backup terbaru dengan restore terbukti, uji di lingkungan setara, rencana rollback | `Administrasi database (DBA)`, H16 |
| Deploy, restart, ubah infrastruktur | lingkungan, data persisten, rahasia | `DevOps - aturan kerja asisten`; konfirmasi per aksi |
| Mengutip regulasi | kolom `verified` berupa tanggal | catatan regulasi, bukan ingatan |
| Menghapus atau menimpa file, folder, resource | lihat dulu targetnya; cari tautan masuk lewat graf | H24; konfirmasi pemilik |
| Memindai folder atau kode | sebut foldernya dan alasannya | H2; konfirmasi pemilik |
| Mengirim sesuatu keluar (PR, pesan, unggahan) | isi, penerima, tujuan | konfirmasi per aksi |

Sesi dibuka dari luar akar proyek berarti CLAUDE.md, hook, dan pagar izin tidak aktif: lihat `Memakai kit dari folder lain`.

## Tugas lawan hub
| Tugas | Hub | Mulai dari |
|---|---|---|
| Merancang sistem, memilih gaya, DB, cache, antrean, zona, HA | `Arsitektur IT` | alur-perancangan |
| Menulis kode, API, database, tes, dokumen, data | `Rekayasa sistem` | sesuai jenis tugas |
| Git dan kolaborasi kode: branching, Conventional Commits, konfirmasi commit/push/MR, pull awal sesi, konflik, tata kelola repo, CI dan rilis, keamanan repo (**wajib setiap kali ngoding bersama**) | `Git management` | Version control - branching Conventional Commits konfirmasi dan konflik, Git - protokol asisten - konfirmasi awal sesi dan laporan konflik |
| Backend: layanan, API, konkurensi, sync/async, antrean dan broker, cache, dan keamanan (sistem, data, komunikasi dan jaringan, akses) | `Backend engineering` | gerbang keamanan empat domain di hub |
| Frontend dan UI/UX: kode UI, komponen, aksesibilitas, performa, riset UX, desain visual, pola interaksi, UI produk teregulasi | `Frontend dan UI-UX` | router di hub |
| Digital marketing: strategi, SEO, iklan berbayar, konten dan sosial, email dan CRM, kemitraan, analitik dan atribusi, CRO, kepatuhan | `Digital marketing` | strategi-funnel |
| Administrasi database (DBA): operasi harian, backup dan restore, replikasi dan HA, tuning, keamanan akses, perubahan dan upgrade, kapasitas, insiden, praktik per engine | `Administrasi database (DBA)` | gerbang sebelum mengubah produksi di hub |
| Video dan animasi: pipeline produksi, prinsip gerak, storyboard, motion graphics, karakter 2D/3D, audio, spesifikasi dan delivery, animasi produk digital, lisensi | `Video dan animasi` | pipeline-produksi |
| Menganalisis kebutuhan bisnis, rencana proyek | `Manajemen proyek dan analisis bisnis` | analisis-kebutuhan |
| Gadai saham (jalur 2 pergadaian didalami; baca hanya bila tugasnya menyentuh) | `Gadai saham (kerangka)` | Penentuan entitas dan izin untuk gadai saham (tiga jalur) |
| Pasar modal (kerangka): saham, obligasi, sukuk dan SBN, reksa dana, perusahaan efek, infrastruktur; baca hanya bila tugasnya menyentuh | `Pasar modal` | peta domain dan pertanyaan terbuka di hub; anggota instrumen dan alur sudah ada (draf) |
| IT Audit: kerangka dan standar audit, perencanaan berbasis risiko, bukti dan sampling, ITGC, kontrol aplikasi, audit per domain, pihak ketiga dan SOC, temuan dan pelaporan | `IT audit` | kerangka-standar |
| IT Compliance: program kepatuhan, register kewajiban dan perubahan regulasi, pemetaan kontrol, kebijakan, bukti berkelanjutan, pihak ketiga, privasi operasional, standar industri (PCI DSS, SOC 2, NIST CSF) | `IT compliance` | program-kepatuhan |
| Payment dan ledger: alur pembayaran, ledger double-entry, idempotensi dan konsistensi, rekonsiliasi dan settlement, sengketa dan chargeback, fraud dan limit, keamanan kartu dan kredensial, integrasi mitra (penunjuk), operasi dan pengujian | `Payment dan ledger engineering` | gerbang keselamatan uang di hub |
| Fraud, KYC, dan AML operasi: onboarding CDD dan EDD, pemilik manfaat, penilaian risiko, FATF, pemantauan transaksi dan penyaringan DTTOT, alert dan pelaporan, scam dan akun mule, strategi anti fraud, tata kelola program, desain sistem dan data | `Fraud KYC dan AML operasi` | gerbang sebelum rilis di hub |
| Test automation dan performance testing: strategi, unit dan integrasi, API dan kontrak, UI/E2E, performa dan beban, data dan lingkungan, CI dan flaky, non-fungsional, uji domain keuangan | `Otomasi pengujian dan performance testing` | gerbang otomasi di hub |
| DevOps, cloud, container, dan IaC: prinsip platform, container, Kubernetes, IaC, CI/CD dan GitOps, fondasi cloud, keamanan cloud dan rantai pasok, observabilitas, keandalan dan DR di cloud | `DevOps cloud container dan IaC` | gerbang kesiapan produksi di hub |
| Supply chain management dan supply chain financing (kerangka; peta izin SCF ada; baca hanya bila tugasnya menyentuh) | `Supply chain SCM dan SCF` | Penentuan model bisnis dan izin untuk supply chain financing |
| Peran QA Lead: strategi dan plan tes, risk-based testing, estimasi, metrik dan laporan, defect workflow, tim, tool, business case | `QA Lead dan manajemen pengujian` | sesuai tugas (router di hub) |
| Risiko, tata kelola data, privasi, COBIT, TOGAF | `Tata kelola risiko data dan privasi` | sesuai tugas |
| Keamanan informasi, persiapan audit ISO 27001 | `ISO 27001` | ringkasan |
| Proses layanan IT, ITIL, siklus hidup layanan | `IT Service Management` | siklus-hidup |
| Observabilitas, DR, rilis, kapasitas, evaluasi | `Operasi dan perbaikan berkelanjutan` | sesuai tugas |
| Pelindungan data pribadi (UU PDP, PP, UU ITE, PSE) | `Regulasi PDP ITE dan PSTE` | tabel anggota dan celah |
| Regulasi Bank Indonesia untuk PJP (paket aktivitas, SNAP, KKS, APU-PPT) | `Regulasi Bank Indonesia untuk PJP` | perbandingan-kategori |
| Regulasi OJK dan perbankan (TI bank, siber, layanan digital, konsumen) | `Regulasi perbankan OJK` | matriks-kewajiban-lintas |
| Regulasi mana berlaku, pemetaan ke ISO/ITIL/arsitektur, daftar periksa | `Pemetaan regulasi ke standar dan metode` | penentuan-regulasi-berlaku |

## Detail
- **Dokumentasi disediakan sebagai bawaan** untuk setiap rancangan: flowchart, lalu TSD, lalu Manual Book (template di `_templates`, penjelasan di `Sistem analis - rantai dokumentasi`).
- **Pengujian**: setiap fitur punya skenario normal, negatif, dan abnormal sebelum dinyatakan selesai (`Skenario uji - normal anomaly dan abnormal flow`). **Pembagian kerja**: desain test case dan skenario ada di `Rekayasa sistem`; keputusan level proyek (strategi, risiko, estimasi, laporan, rilis) ada di `QA Lead dan manajemen pengujian`. Keputusan rilis tetap milik pemangku kepentingan, QA Lead menyajikan bukti dan risiko residual.
- **Backend dan frontend**: keamanan wajib di setiap tugas backend (sistem, data, komunikasi dan jaringan, akses; gerbang di `Backend engineering`). Catatan arsitektur tentang sync/async, cache, dan zona tetap sumber keputusan desain; `Backend engineering` adalah lapisan implementasinya. `Administrasi database (DBA)` adalah sisi operasi database produksi (desain skema dan pemilihan DB tetap di `Rekayasa sistem` dan `Arsitektur IT`); perubahan produksi lewat gerbang di hub itu. Catatan UI untuk produk keuangan, kepatuhan marketing, dan lisensi video hanya **penunjuk** ke regulasi (`status: draf`, `source: asumsi`), bukan sumber hukum.
- **IT Audit dan IT Compliance**: opini, rating, dan kesimpulan audit milik auditor berwenang dan komite audit; status "patuh" milik pejabat kepatuhan dan hukum. Asisten menyajikan metode, pertanyaan, dan template (`_templates/audit-*` dan `kepatuhan-*`). Regulasi Indonesia hanya lewat catatan penunjuk ke catatan regulasi yang ada; standar berlisensi hanya ringkasan dengan kata sendiri, sebagian besar `verified: belum` (lihat Jejak verifikasi di tiap catatan). Versi standar cepat berubah (mis. ITAF edisi 5 pada 2026, pernyataan posisi Three Lines Model IIA 2026), jadi catat edisi yang dipakai.
- **Payment dan ledger** adalah metode rekayasa; regulasi BI hanya ditunjuk lewat catatan regulasi yang ada. **Dana float uang elektronik** kini ada di `Dana float uang elektronik PJP` (dibaca dari teks resmi PBI 23/6/2021, PBI 10/2025, dan PADG 32/2025 pada 2026-11-04; sumber utama PADG 32/2025 Pasal 21 sampai 24 dan 30, kategori bank penempatan KBMI 4 menggantikan BUKU 4). **Celah tersisa**: ketentuan pemisahan atau penempatan dana untuk aktivitas PJP selain uang elektronik belum ditemukan. **Test automation** melengkapi `QA Lead dan manajemen pengujian` (manajemen) dan `Rekayasa sistem` (desain skenario); keputusan rilis tetap milik pemangku kepentingan.
- **DevOps dan cloud** melengkapi `Operasi dan perbaikan berkelanjutan`: Operasi dan perbaikan berkelanjutan memuat keputusan dan kebijakan (strategi CI/CD, SRE, BCP/DR, kapasitas), `DevOps cloud container dan IaC` memuat cara membangun dan menjalankannya. Lokasi data dan alih daya cloud hanya ditunjuk lewat catatan regulasi yang ada; perubahan Git, rilis, dan MR oleh asisten tetap butuh konfirmasi pemilik (RULES H18).
- **Siklus iteratif** dari bisnis sampai evaluasi ada di `Siklus hidup IT service ujung ke ujung`; hasil evaluasi kembali menjadi masukan kebutuhan dan ADR.
- Menambah skill baru: buat catatan dengan `part_of` ke hub yang sesuai, tambahkan baris di tabel hub, lalu `brain.py check`.
- **Domain baru tidak boleh membebani**: mulai dari hub kerangka (`status: draf`, `source: asumsi`, hanya cakupan, calon catatan, pertanyaan terbuka). Anggota dibuat saat tugas membutuhkannya dan diverifikasi saat itu, bukan di muka. Contoh: `Gadai saham (kerangka)`, `Supply chain SCM dan SCF`.

## Tanggung jawab
Menjaga peta ini akurat: tiap hub keahlian di `03-resources` terdaftar di sini dengan jenis tugas yang menuntunnya, dan regulasi yang berubah dicek ulang sebelum dikutip. Tinjau tiap kali sebuah folder resource ditambah, diarsipkan, atau diganti nama.
