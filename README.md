# Claude Brain Kit

Boilerplate workflow prompting dengan Claude Code: **rules wajib + second brain berbentuk graf + hitung token**. Python 3 stdlib saja, tanpa instalasi, tanpa jaringan. Tidak ada secret, URL, env, atau isi proyek di dalamnya.

> **Starter bersih.** Salinan kit tanpa identitas, inbox, dan riwayat pemakaian. Yang dibawa hanya aturan, template, skillset (`03-resources`), dan panduan Claude (`knowledge/_panduan`), graf (`graph/brain.db`) tidak disertakan dan dibangun otomatis saat pertama kali dipakai. Saat folder `kit/` pertama kali dibuka di Claude Code, Claude menawarkan inisialisasi dan menanyakan namamu (H20), seolah kit baru dipasang. Kode `MB` di `PENGGUNA.md` dan di nama folder skillset (`R-n-MB`) milik pembuat kit, biarkan.

## Mulai dengan Claude Code

Prasyarat: [Claude Code](https://claude.com/claude-code) terpasang, dan Python 3 (stdlib saja; di Windows lihat catatan interpreter di bawah).

1. **Salin isi `kit/` ke akar proyek** (bukan folder ini, supaya README ini tidak menimpa README proyek kamu):
   ```bash
   cp -r claude-brain-kit/kit/. /path/ke/proyek/
   ```
   Pakai `/.` di ujung supaya folder tersembunyi `.claude` ikut. Bila proyek sudah punya `CLAUDE.md` atau `.claude/settings.json`, gabungkan manual.
2. **Buka proyek di Claude Code** dan percayai foldernya (hook project hanya jalan di folder yang dipercaya; di folder yang belum dipercaya tidak ada yang dijalankan).
3. **Jawab tawaran inisialisasi.** Di sesi pertama Claude menawarkan inisialisasi lebih dulu. Kalau kamu setuju, dia menanyakan nama proyek, deskripsi satu kalimat, nama panggilan asisten, dan pemilik proyek, lalu menjalankan `init.py` (mengisi placeholder, membangun graf, menjalankan `check`). Kalau kamu menolak, tidak ada yang dijalankan dan dia menawarkan lagi di sesi berikutnya.
4. **Sebut namamu** (H20). Claude menanyakan nama penggunamu, lalu mendaftarkan kode 2 sampai 4 huruf (mis. Budi Santoso menjadi `BS`) setelah kamu setuju. Kode itu menjadi bagian nama folder milikmu (`P-1-BS`, `I-BS-20261104-1058`), jadi pakai nama yang sama setiap kali. Setelah itu Claude mengenalmu otomatis di mesin ini.
5. **Buat proyek pertamamu**, misalnya dengan meminta "buat proyek pertama, namanya X". Claude menjalankan `brain.py baru proyek KODE "X"` (dari `_templates/proyek.md`). Isi tujuan, `mulai`, `selesai`, dan definisi selesai, lalu ubah `status` dari `draf` menjadi `aktif` (proyek aktif wajib punya kedua tanggal). Isi juga daftar invarian di `knowledge/RULES.md` (H9).
6. **Cek.** `python3 knowledge/brain.py check` harus exit 0. Setelah satu giliran kerja biasa, `python3 knowledge/cost.py summary` harus menunjukkan minimal satu turn: itu bukti hook Stop (pencatatan token) jalan.

## Menyiapkan tanpa Claude Code (manual)

Bagian yang tetap jalan tanpa Claude Code: seluruh `brain.py` (graf, `brief`, `ctx`, `find`, `check`, `baru`, `arsip`, `tag`, `verifikasi`) dan `qa_calc.py`. Yang tidak: hook otomatis (pengingat identitas dan inisialisasi) serta `cost.py`, karena membaca transkrip Claude Code. Folder `.claude/` boleh tidak disalin.

1. **Pasang Python 3** dan pastikan bisa dipanggil (`python3 --version`, atau `python --version` / `py -3 --version` di Windows).
2. **Salin isi `kit/`** ke akar proyek, seperti langkah 1 di atas.
3. **Isi placeholder** di `CLAUDE.md` dan `knowledge/README.md`, lewat salah satu cara:
   ```bash
   cd /path/ke/proyek
   python3 init.py                    # ditanya satu per satu
   python3 init.py --proyek "X" --deskripsi "Satu kalimat" --asisten "Asisten" --pemilik "Nama Kamu"   # atau lewat argumen
   ```
   Bahasa kerja dan kondisi proyek bersifat opsional: bila tidak diberi lewat `--bahasa` dan `--kondisi`, ditanya (Enter = nilai bawaan), atau langsung memakai nilai bawaan bila `init.py` tidak dijalankan dari terminal.
   Atau tanpa `init.py`: cari-ganti enam placeholder di kedua file itu secara manual (`{{NAMA_PROYEK}}`, `{{DESKRIPSI_PROYEK}}`, `{{NAMA_ASISTEN}}`, `{{NAMA_PEMILIK}}`, `{{BAHASA_KERJA}}`, `{{KONDISI_PROYEK}}`), lalu jalankan `python3 knowledge/brain.py build`. `init.py` otomatis menjalankan `check` di akhir dan boleh dihapus sesudahnya.
4. **Daftarkan identitasmu** (pengganti pertanyaan H20 dari Claude). Pilih kode 2 sampai 4 huruf kapital dari namamu:
   ```bash
   python3 knowledge/brain.py pengguna MB "Nama Lengkap"    # mendaftarkan sekaligus menjadikannya identitas mesin ini
   python3 knowledge/brain.py pengguna --saya               # memastikan
   ```
   Kode `MB` yang sudah ada di `knowledge/PENGGUNA.md` milik pembuat kit: biarkan, jangan dihapus.
5. **Buat proyek pertamamu** dan ubah statusnya:
   ```bash
   python3 knowledge/brain.py baru proyek KODE "Nama proyek"
   ```
   Buka berkas ringkasan yang dibuat di `knowledge/01-projects/P-1-KODE/`, isi tujuan, ruang lingkup, `mulai`, `selesai`, lalu ubah `status` dari `draf` menjadi `aktif`. Isi juga invarian di `knowledge/RULES.md` (H9).
6. **Cek:** `python3 knowledge/brain.py check` harus exit 0. Selesai; langkah kerja sehari-harinya sama seperti bagian berikut, dan `CLAUDE.md` serta `RULES.md` bisa kamu pakai sebagai panduan untuk dirimu sendiri atau asisten lain.

Selesai kalau `python3 knowledge/brain.py check` exit 0.

**Nama interpreter**: contoh di dokumen memakai `python3`. Di Windows pakai `python` atau `py -3`, atau dari Git Bash `sh .claude/pyrun.sh knowledge/brain.py check` (peluncur ini memilih interpreter yang benar-benar jalan). Hook Claude Code sudah memakai peluncur itu, jadi tidak bergantung pada nama `python3`. Detail dan pemecahan masalah ada di HOWTO bagian 2.5 dan 8.

## Pakai sehari-hari

Tiap giliran: **baca graf** → kerja → **capture ke inbox** → `brain.py check` → token tercatat otomatis.

```bash
python3 knowledge/brain.py brief            # peta semua catatan
python3 knowledge/brain.py ctx NAMA -d 1    # catatan dan tetangganya (NAMA = nama file, boleh berspasi)
python3 knowledge/brain.py read NAMA --inti # ringkasan; tanpa --inti untuk isi penuh
python3 knowledge/brain.py tanya KATA...    # jawaban dulu: catatan teratas, Inti, dan tetangga
python3 knowledge/brain.py find KATA        # cari
python3 knowledge/brain.py check            # validasi sebelum selesai
python3 knowledge/cost.py top               # pertanyaan termahal (angka nyata)
python3 knowledge/cost.py nodes             # catatan paling banyak makan token baca
```

Sebelum aksi yang berefek samping (git, database produksi, deploy, hapus), Claude membaca tabel "Pra-aksi" di `knowledge/_panduan/Peta skillset.md` dan konvensi repo (`git log`, `docs/adr/`), lalu menunggu konfirmasimu. **Buka Claude Code dari akar proyek**: dari folder lain, CLAUDE.md, hook, dan pagar izin tidak termuat (lihat `knowledge/_panduan/Memakai kit dari folder lain.md`). Memori awal Claude ada di `knowledge/_panduan/Memori awal Claude.md`.

Langkah lengkap, pola prompt siap tempel, cara baca biaya token, dan pemecahan masalah ada di **[HOWTO.md](HOWTO.md)**.

## Isi

```
README.md, HOWTO.md, RINGKASAN-SKILLSET.md, REFERENSI.md   dokumen ini (tidak ikut disalin ke proyek)
kit/                       yang disalin ke proyek
  CLAUDE.md                titik masuk: persona, pemilik, memuat RULES.md otomatis
  init.py                  isi placeholder, bangun graf, validasi (sekali pakai)
  .claude/settings.json    hook SessionStart (minta init bila belum) dan hook Stop (cost sync)
  .claude/pyrun.sh         peluncur: memilih interpreter Python 3 yang benar-benar jalan (Windows, Linux, Mac)
  knowledge/
    RULES.md               hukum proyek H1 sampai H27
    README.md              peta: butuh apa, baca nama catatan apa
    PENGGUNA.md            kode pemilik (MB, dst.) yang dipakai di nama folder; ditanyakan tiap awal sesi (H20)
    brain.py               graf SQLite + FTS5
    cost.py                token nyata per pertanyaan dengan modus (native, sb, sb+graf), alasan jalur (jejak perilaku, termasuk pelanggaran H1), durasi, perkiraan per catatan, terhubung ke graf
    qa_calc.py             kalkulator QA Lead: three-point, rasio, risk level, cost of quality, progres, DDP
    test_kit.py            tes otomatis (stdlib): alasan dan modus cost.py, round trip COST.md, retrieval tanya (_uji/golden-tanya.json), dan brain.py check. Jalankan: cd knowledge && python3 -m unittest test_kit -v
    _templates/            capture, proyek, area, resource, catatan, adr, review-mingguan, plus template dokumen
                           (qas, matriks-keputusan, tsd, api-contract, skenario-test,
                           manual-book, runbook, flowchart-erd, threat-model) dan template
                           QA Lead (qa-test-plan, qa-risk-register, qa-test-progress-report,
                           qa-test-completion-report, qa-retrospective, qa-business-case,
                           qa-skills-matrix, qa-defect-workflow) dan template audit dan kepatuhan
                           (audit-program-kontrol, audit-temuan, kepatuhan-register-kewajiban,
                           kepatuhan-matriks-kontrol), serta template test automation (testauto-rencana-uji-performa,
                           testauto-triase-flaky), serta template DevOps (devops-tinjauan-kesiapan-produksi)
    00-inbox ... 04-archives   kerangka PARA berbentuk folder berkode pemilik: 00-inbox/I-KODE-YYYYMMDD-HHMM, 01-projects/P-n-KODE,
                           02-areas/A-n-KODE, 03-resources/R-n-KODE (tiap folder: satu ringkasan + file detail bertaut),
                           04-archives berisi folder (P, A, R, inbox) utuh bernama tetap
    _panduan/              panduan Claude di luar PARA dan graf: Peta skillset (router), cara kerja CODE dan PARA, graf SQLite, biaya token, operasional
    03-resources/R-1..28-MB  skillset, satu folder per bidang (R-n-MB), berisi hub ringkasan dan catatan detail. Daftar bidang ada di RINGKASAN-SKILLSET.md:
                           R-1 gadai saham (kerangka contoh), R-2 pasar modal (kerangka), R-3 supply chain (kerangka), R-4 glosarium, R-5 arsitektur IT, R-6 backend, R-7 DBA, R-8 DevOps, R-9 digital marketing, R-10 frontend dan UI-UX, R-11 Git, R-12 IT audit, R-13 IT compliance, R-14 manajemen proyek dan analisis bisnis,
                           R-15 operasi, R-16 payment dan ledger, R-17 QA Lead, R-18 rekayasa sistem, R-19 otomasi pengujian, R-20 video dan animasi,
                           R-21 pemetaan regulasi, R-22 regulasi BI untuk PJP, R-23 regulasi OJK perbankan, R-24 regulasi PDP ITE PSTE, R-25 ISO 27001, R-26 ITSM, R-27 tata kelola risiko data dan privasi, R-28 fraud KYC AML
                           (regulasi per Oktober 2026; tiap catatan regulasi punya `verified` berupa tanggal, atau `belum` bila belum dicek ke sumber resmi;
                           isinya cepat berubah dan ringkasan ini bukan nasihat hukum)
```

Dua ringkasan untuk dibaca manusia ada di root, di luar `kit/` (tidak ikut disalin ke proyek):

- [RINGKASAN-SKILLSET.md](RINGKASAN-SKILLSET.md): cara kerja per bidang skillset, dalam satu file.
- [REFERENSI.md](REFERENSI.md): regulasi, standar, dan best practice yang dirujuk skillset.

Claude membaca isi `kit/knowledge/`, bukan dua ringkasan ini.
