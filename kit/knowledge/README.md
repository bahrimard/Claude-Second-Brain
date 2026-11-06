# Knowledge {{NAMA_PROYEK}}

Peta saja. Isinya ada di graf (`brain.py`).

## Hukum: baca dulu, tidak boleh dilanggar

**[RULES.md](RULES.md)** memuat semua aturan wajib (identitas pengguna, cara membaca, struktur PARA, capture, invarian arsitektur, keamanan, biaya token). Dimuat otomatis tiap sesi lewat `CLAUDE.md`. **Awal sesi Claude memastikan siapa kamu** (H20): bila namamu belum dikenal di mesin itu dia bertanya, dan kodenya (mis. MB) menjadi bagian nama folder milikmu serta terdaftar di [PENGGUNA.md](PENGGUNA.md). Penjelasan alur CODE dan PARA: `knowledge/_panduan/Cara kerja CODE dan PARA.md`.

## Cara baca (hemat token, Python 3 tanpa instalasi)

```bash
python3 brain.py brief                 # peta semua catatan
python3 brain.py ctx NAMA -d 1         # catatan dan tetangganya (NAMA = nama file, boleh berspasi)
python3 brain.py read NAMA --inti      # ringkasan, tanpa --inti untuk isi penuh
python3 brain.py find KATA             # cari
python3 brain.py check                 # validasi sebelum selesai bekerja
python3 brain.py verifikasi            # daftar catatan yang belum diverifikasi ke sumber resmi (verified: belum)
python3 brain.py stats                 # hitung penghematan token graf lawan baca mentah
python3 brain.py pengguna              # kode pemilik terdaftar; tambah: pengguna KODE "Nama Lengkap"; siapa saya: pengguna --saya
python3 brain.py baru proyek MB "Nama" # folder P-n-KODE berikutnya + ringkasan (juga: area, resource, capture)
python3 brain.py arsip P-1-KODE        # pindahkan satu folder utuh (P, A, R, atau inbox) ke 04-archives
python3 brain.py tag                   # tag dimensi dan jumlah catatannya (tag NAMA: catatannya)
python3 brain.py sinkron               # isi node_id yang kosong, selaraskan node_para dengan folder
python3 brain.py ctx NAMA --dimensi    # telusuri juga lewat simpul para dan tag
python3 cost.py top                    # pertanyaan termahal (angka nyata)
python3 cost.py nodes                  # catatan paling banyak makan token baca
```

Graf dulu. File mentah hanya dibuka bila graf tidak punya jawabannya.

## Folder (PARA)

Semua tingkat berisi folder, bukan file lepas. KODE = kode pemilik (inisial, terdaftar di `PENGGUNA.md`), `n` = nomor urut per jenis dan per pemilik, tidak dipakai ulang.

| Folder | Isi |
|---|---|
| `00-inbox/I-KODE-YYYYMMDD-HHMM` | Satu topik capture mentah milik KODE (obrolan, keputusan, temuan), dibuat per topik dengan timestamp pembuatannya. Isi bernama `YYYY-MM-DD topik`. Diproses tiap review mingguan |
| `01-projects/P-n-KODE` | Proyek: tujuan jelas, mulai dan selesai |
| `02-areas/A-n-KODE` | Tanggung jawab berkelanjutan dengan standar dan ritme |
| `03-resources/R-n-KODE` | Referensi yang dirujuk proyek atau area (standar, regulasi, metode, glosarium) |
| `04-archives/` | Folder P, A, R utuh yang tidak aktif, nama tetap (awalan menunjukkan asal). Tidak dihapus, kecuali Resource tanpa relevansi (RULES H24) |

Tiap catatan membawa `node_id`, `node_para`, dan (opsional, maks 5) tag dimensi `#seperti-ini` di baris pertama isi; ketiganya menjadi relasi di graf (RULES H22, H27).

Isi tiap folder P, A, R: **satu ringkasan** (nama file = nama proyek, area, atau resource, bertanda `hub: ya`) dan **file detail** di tingkat yang sama yang ditautkan dari ringkasan dengan nama file di dalam kurung siku ganda. Penjelasan lengkap: `knowledge/_panduan/Cara kerja CODE dan PARA.md`.

**Panduan Claude** (cara kerja, peta skillset, graf, biaya token) ada di `_panduan/`, di luar PARA dan graf: itu operasional Claude terhadap second brain, bukan isinya. Dibaca langsung sebagai berkas, bukan lewat `brain.py`.

## Butuh apa, baca apa

Tambah baris tiap ada catatan penting. Tabel ini hanya menunjuk nama catatan, tidak memuat isi.

| Butuh | Nama catatan |
|---|---|
| Tujuan, batas, definisi selesai | `_templates/proyek.md` (buat lewat `brain.py baru proyek`) |
| Cara kerja CODE dan PARA, aturan catatan | `knowledge/_panduan/Cara kerja CODE dan PARA.md` |
| Cara graf bekerja dan cara mengubah kosakatanya | `knowledge/_panduan/Graf SQLite.md` |
| Biaya token per pertanyaan dan per catatan | `knowledge/_panduan/Biaya token.md` (data di `COST.md`, kueri `cost.py`) |
| Tugas arsitektur, rekayasa, Git, backend, DBA, frontend dan UI/UX, video animasi, digital marketing, manajemen, QA Lead, ISO 27001, ITSM, operasi, kepatuhan | `knowledge/_panduan/Peta skillset.md` (router ke hub: `Arsitektur IT`, `Rekayasa sistem`, `Git management`, `Backend engineering`, `Administrasi database (DBA)`, `IT audit`, `IT compliance`, `Payment dan ledger engineering`, `Fraud KYC dan AML operasi`, `Otomasi pengujian dan performance testing`, `DevOps cloud container dan IaC`, `Frontend dan UI-UX`, `Video dan animasi`, `Digital marketing`, `Manajemen proyek dan analisis bisnis`, `QA Lead dan manajemen pengujian`, `Tata kelola risiko data dan privasi`, `ISO 27001`, `IT Service Management`, `Operasi dan perbaikan berkelanjutan`) |
| Git dan kolaborasi kode (branching, Conventional Commits, konfirmasi commit/push/MR, pull awal sesi, konflik, tata kelola repo, CI dan rilis) | `Git management` (aturan wajib H17 sampai H19) |
| Backend (kode ahli, sync/async, antrean dan broker, cache, keamanan sistem, data, komunikasi, akses) | `Backend engineering` (gerbang keamanan empat domain wajib di tiap tugas) |
| Frontend dan UI/UX (kode UI, aksesibilitas, performa, riset UX, desain visual, pola interaksi) | `Frontend dan UI-UX` |
| Digital marketing (strategi, SEO, iklan berbayar, konten dan sosial, email dan CRM, kemitraan, analitik, CRO, kepatuhan) | `Digital marketing` |
| Administrasi database / DBA (backup dan restore, replikasi, tuning, keamanan akses, perubahan dan upgrade, kapasitas, insiden) | `Administrasi database (DBA)` |
| IT Audit (kerangka dan standar, perencanaan berbasis risiko, bukti dan sampling, ITGC, kontrol aplikasi, pihak ketiga dan SOC, temuan; template `_templates/audit-*`) | `IT audit` |
| IT Compliance (program kepatuhan, register kewajiban, pemetaan kontrol, kebijakan, bukti berkelanjutan, standar industri; template `_templates/kepatuhan-*`) | `IT compliance` |
| Payment dan ledger (alur pembayaran, ledger double-entry, idempotensi, rekonsiliasi, sengketa, fraud, keamanan kartu, operasi dan pengujian) | `Payment dan ledger engineering` |
| Fraud, KYC, dan AML (strategi anti fraud, scam dan akun mule, KYC/CDD/EDD dan pemilik manfaat, pemantauan transaksi dan sanksi DTTOT, penanganan alert dan pelaporan, desain sistem dan data, tata kelola dan KPI) | `Fraud KYC dan AML operasi` |
| Test automation dan performance testing (strategi, unit, API dan kontrak, UI/E2E, performa, data uji, CI dan flaky; template `_templates/testauto-*`) | `Otomasi pengujian dan performance testing` |
| DevOps, cloud, container, dan IaC (prinsip platform, container, Kubernetes, IaC, CI/CD dan GitOps, fondasi cloud, keamanan rantai pasok, observabilitas, DR; template `_templates/devops-*`) | `DevOps cloud container dan IaC` |
| Video dan animasi (pipeline, prinsip gerak, storyboard, motion graphics, karakter, audio, delivery, lisensi) | `Video dan animasi` |
| Strategi dan plan tes, risk-based testing, estimasi, metrik, defect workflow (QA Lead) | `QA Lead dan manajemen pengujian` (template `_templates/qa-*`, kalkulator `qa_calc.py`) |
| Domain baru, kerangka saja: gadai saham; pasar modal (saham, obligasi, sukuk dan SBN, reksa dana); supply chain management dan financing | `Gadai saham (kerangka)`, `Pasar modal`, `Supply chain SCM dan SCF` (baca hanya bila tugasnya menyentuh) |
| Istilah yang mirip tapi beda (komprehensif lawan holistik, HA lawan DR, dan lain-lain) | `Glosarium istilah yang mirip tapi beda` |

`brief` menyembunyikan isi folder di balik ringkasannya supaya peta tetap pendek: lihat isinya lewat `ctx NAMA RINGKASAN`, atau `brief --all` untuk semua. Regulasi ada di folder resource `Regulasi PDP ITE dan PSTE`, `Regulasi Bank Indonesia untuk PJP`, dan `Regulasi perbankan OJK`, dipetakan di `Pemetaan regulasi ke standar dan metode`. Tiap catatan regulasi wajib punya `verified` (tanggal ISO atau `belum`); isinya cepat berubah, jadi cek tanggal dan statusnya sebelum dikutip.

Dokumen sumber mentah (bila ada) ditaruh di subfolder `sumber/` di dalam folder resource terkait (`03-resources/R-n-KODE/sumber/`) dan tidak diindeks (bukan markdown berfrontmatter), hanya untuk memverifikasi satu klaim. `graph/brain.db` dan `COST.md` dibangun otomatis; `brain.db` tidak masuk Git.
