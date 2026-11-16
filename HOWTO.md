# HOWTO: Claude Brain Kit

Panduan lengkap. Langkah singkat memulai, dengan atau tanpa Claude Code, ada di [README.md](README.md).

## 1. Apa yang kamu dapat

Tiga mesin yang saling terhubung:

- **Rules** (`knowledge/RULES.md`, dimuat otomatis oleh `CLAUDE.md`): hukum H1 sampai H27 yang dibaca Claude tiap sesi (identitas pengguna, membaca, struktur PARA, capture, Distill, Express, keamanan, Git).
- **Second brain** (`knowledge/` + `brain.py`): catatan markdown berfrontmatter, diindeks jadi graf SQLite. Claude membaca peta dulu, bukan semua file.
- **Hitung token** (`cost.py`): token nyata per pertanyaan dari transkrip sesi, ditambah perkiraan token per catatan yang dibaca, dihubungkan ke graf.

## 2. Pasang

### 2.1 Salin
```bash
cp -r claude-brain-kit/kit/. /path/ke/proyek/
```
- Salin isi `kit/`, bukan folder kit-nya. Dokumen (README, HOWTO) sengaja di luar `kit/` supaya tidak menimpa README proyek kamu.
- `/.` di ujung wajib, supaya `.claude/` (tersembunyi) ikut. Di file manager, aktifkan "show hidden files".
- Diekstrak dari zip di Linux/WSL, folder bisa tanpa hak tulis (`Permission denied` saat `brain.py baru` atau `build`): jalankan `chmod -R u+w .` di proyek. Diekstrak lewat Windows Explorer, berkas `*:Zone.Identifier` bisa ikut muncul; hapus saja, tidak dipakai (sudah masuk `.gitignore`).
- Bila proyek sudah punya `CLAUDE.md` atau `.claude/settings.json`: jangan timpa. Tambahkan isi kit ke file lama (baris `@knowledge/RULES.md` di CLAUDE.md, dan blok `hooks` di settings).

### 2.2 Inisialisasi
Cara A, lewat Claude Code: buka proyek di Claude Code dan percayai foldernya. Hook project hanya jalan di folder yang dipercaya; di folder yang belum dipercaya tidak ada instruksi yang sampai ke Claude dan tidak ada yang dijalankan. Bila hook jalan, dia melihat placeholder yang belum terisi dan menitipkan instruksi ke Claude. Urutannya:

1. Claude **menawarkan dulu** untuk menginisialisasi, dan menunggu jawabanmu.
2. Hanya bila kamu setuju, Claude menanyakan nilai berikut (tidak mengarang sendiri):

| Ditanya | Dipakai di |
|---|---|
| Nama proyek | judul `CLAUDE.md` dan `knowledge/README.md` |
| Deskripsi satu kalimat | `CLAUDE.md` |
| Nama panggilan asisten | `CLAUDE.md` (cara Claude kamu panggil) |
| Nama pemilik proyek | `CLAUDE.md` (satu-satunya penyetuju ADR dan pengubah RULES) |
| Bahasa kerja (opsional) | `CLAUDE.md` |
| Kondisi proyek (opsional) | `CLAUDE.md`, bagian yang dibaca tiap sesi |

3. Setelah nilai terkumpul, Claude menjalankan `init.py`.

Bila kamu menolak atau menunda, Claude tidak menjalankan apa pun dan tidak bertanya lagi di sesi itu; sesi berikutnya dia menawarkan lagi selama placeholder masih ada. Hook tidak bisa bertanya sendiri, jadi Claude yang bertanya, bukan skrip.

Cara B, manual (tanpa Claude Code):
```bash
python3 init.py                      # ditanya satu per satu
python3 init.py --proyek "X" --deskripsi "..." --asisten "..." --pemilik "..."   # atau lewat argumen
```
`init.py` mengisi placeholder, membangun graf, dan menjalankan `brain.py check`. Sesudahnya file itu boleh dihapus; hook tetap aman tanpanya.

### 2.5 Python di Windows
Kit memerlukan Python 3 (stdlib saja). Di Windows ada dua jebakan:
- `python` dan `python3` di PATH sering hanya **stub Microsoft Store**: ada, tapi gagal dijalankan.
- Instalasi python.org hanya menyediakan `python` dan `py`, **tidak ada `python3`**.

Karena itu hook memanggil `sh .claude/pyrun.sh <skrip> <argumen>`: peluncur ini mencoba `python3`, `python`, `py -3`, lalu lokasi bawaan instalasi python.org, dan memakai yang lolos uji. Syaratnya `sh` tersedia, dan itu sudah ada bersama Git for Windows yang dibutuhkan Claude Code. Perintah manual:
```bash
sh .claude/pyrun.sh knowledge/brain.py check        # Git Bash, Linux, Mac: semua OS
python knowledge/brain.py check                     # Windows (PowerShell/cmd), alias Store dimatikan
py -3 knowledge/brain.py check                      # Windows dengan py launcher
```
Memasang Python: `winget install --id Python.Python.3.12 --exact --scope user`. Mematikan alias Store (opsional, pengaturan Windows milikmu): Settings, Apps, Advanced app settings, App execution aliases.

### 2.3 Isi dua hal yang memang harus kamu putuskan
- Proyek pertamamu (`brain.py baru proyek KODE "Nama proyek"`, dari `_templates/proyek.md`): tujuan, tanggal mulai dan selesai, definisi selesai, di luar batas. Lalu ubah `status` menjadi `aktif` (proyek aktif wajib punya `mulai` dan `selesai`; sebelum itu tetap `draf`).
- `knowledge/RULES.md` bagian H9: invarian proyek (3 sampai 5 butir). Perubahan RULES hanya atas perintah pemilik. Perubahan yang menyangkut aktivitas pengguna dicatat di inbox; perubahan operasional sistem tidak.

### 2.4 Cek
```bash
python3 knowledge/brain.py check     # harus exit 0
```
Lalu satu giliran kerja biasa di Claude Code, dan `python3 knowledge/cost.py summary` harus menunjukkan minimal satu turn. Itu bukti hook Stop jalan.

## 3. Loop kerja

Tiap giliran:
0. **Awal sesi** (H20): hook memberi tahu Claude siapa kamu bila mesin itu sudah mengenalmu (`knowledge/.identitas`, lokal, tidak masuk Git). Bila belum, Claude menanyakan namamu dan mencocokkannya dengan `knowledge/PENGGUNA.md`. Kodenya (mis. MB) menjadi bagian nama foldermu, jadi jawab dengan nama yang sama. Kolaborator di mesinnya sendiri mengulang ini sekali.
1. **Baca graf** (H1): `tanya KATA...` (jawaban, Inti, dan tetangga dalam satu keluaran) → `read NAMA --section BAGIAN` bila belum cukup → `read NAMA` penuh hanya untuk penjelasan detail, dan dokumen tetangga yang relevan saja. `brief`, `ctx`, dan `find` dipakai untuk menelusuri relasi. NAMA = nama file catatan, boleh berspasi. File mentah terakhir (H2); memindai satu folder wajib konfirmasimu.
2. **Kerja.**
3. **Capture ke `00-inbox/I-KODE-YYYYMMDD-HHMM`** (H4 sampai H6): satu folder per topik; tambahan yang berkaitan di-append ke capture itu, hal yang tidak terkait membuat folder baru (`brain.py baru capture`). Tandai siapa yang memutuskan dan isi `source` dengan jujur (H5).
4. **`brain.py check` exit 0** sebelum bilang selesai (H8).
5. **Token tercatat** (H14): otomatis lewat hook Stop. Bila hook tidak aktif, `python3 knowledge/cost.py sync`.

Tiap minggu: review dengan `knowledge/_templates/review-mingguan.md` (H7). Inbox dikosongkan: yang relevan dipindah ke proyek, area, atau resource; sisanya ke `04-archives`. Tidak dihapus.

Penjelasan alur CODE dan PARA ada di `knowledge/_panduan/Cara kerja CODE dan PARA.md`.

## 4. Menulis catatan

1. Folder baru lewat perintah, bukan dibuat tangan: `python3 knowledge/brain.py baru proyek MB "Nama proyek"` (juga `area`, `resource`) membuat folder `P-n-KODE` berikutnya beserta ringkasannya dari template; `baru capture MB "topik"` membuat folder inbox baru `I-MB-YYYYMMDD-HHMM` berisi satu capture. Kode belum terdaftar: `brain.py pengguna KODE "Nama Lengkap"`.
   Detail tambahan: salin `_templates/catatan.md` (atau `adr.md`) ke folder yang sama dengan ringkasannya, di tingkat yang sama (tidak ada subfolder wajib).
2. Nama file = id catatan: deskriptif, unik di seluruh vault, tanpa kode, tanpa karakter `\ / : * ? " < > | # [ ] ^ , ;` (contoh: `kebutuhan dasar sistem.md`). Frontmatter: `type`, `status`, `source`, `updated` (ISO), `summary` (maks 220 karakter); `title` boleh. `node_id` (slug stabil, kunci graf) dan `node_para` (jenis PARA sesuai folder) tetap ada di frontmatter: salin dari template lalu jalankan `brain.py sinkron` untuk mengisinya. Ringkasan folder bertanda `hub: ya` (tepat satu per folder P, A, R); ringkasan proyek aktif juga `mulai` dan `selesai`.
3. Tulis `## Inti` (5 sampai 7 butir, yang terpenting ditebalkan) lalu `## Detail`.
4. Hubungkan: tautan kurung siku ganda berisi nama file di kalimat ringkasan (teknik Organize: peras di ringkasan, pecah detail ke file di tingkat yang sama), atau relasi bertipe di frontmatter (`depends_on`, `relates`, `decides`, `mitigates`, `supersedes`, ...). Detail yang tidak ditautkan dari ringkasan foldernya diberi peringatan.
   Tag dimensi (opsional, maks 5): satu baris hashtag huruf kecil di baris pertama isi, mis. `#idempotensi #ledger`. Tag menjelaskan dimensi, bukan kategori (kategori = folder PARA); hindari tag umum. Lihat `brain.py tag`.
5. `python3 knowledge/brain.py check`.

Contoh sintaks tautan tulis di dalam tanda kutip balik atau blok kode (bagian itu diabaikan graf); selain itu graf menganggapnya tautan putus. Nilai konfigurasi (URL, kredensial, env) tidak masuk catatan, hanya nama variabelnya (H11).

## 5. Pola prompt (contoh, ubah sesuai kebutuhan)

| Tujuan | Prompt |
|---|---|
| Mulai kerja | "Jawab lewat graf dulu (`brain.py tanya`), baru kerjakan: ..." |
| Tangkap keputusan | "Catat ke inbox: ... Tandai siapa yang memutuskan dan isi source dengan jujur." |
| Tulis usulan | "Buat ADR usulan untuk ... Jangan perlakukan sebagai keputusan sampai gw setujui." |
| Rapikan inbox | "Jalankan review mingguan: proses semua capture di inbox-ku, jadikan proyek, area, atau resource (folder baru atau tambah ke yang ada), arsipkan yang tidak relevan lewat brain.py arsip." |
| Mulai proyek | "Buat proyek baru: ... Tujuan jelas dan tanggal mulai selesainya belum ada, jadikan draf dulu." |
| Audit biaya | "Jalankan cost.py top dan nodes. Catatan mana yang Inti-nya kurang menjawab (eskal atau mentah tinggi)?" |
| Tutup kerja | "Pastikan capture sudah ditulis dan brain.py check exit 0 sebelum bilang selesai." |

## 6. Membaca biaya token

```bash
python3 knowledge/cost.py summary          # total dan per hari
python3 knowledge/cost.py top              # pertanyaan termahal (bobot)
python3 knowledge/cost.py nodes            # catatan paling banyak makan token baca
python3 knowledge/cost.py node NAMA        # turn yang menyentuh satu catatan
python3 knowledge/cost.py topik [KATA]     # kata pencarian lawan catatan yang dibaca
python3 knowledge/brain.py stats           # penghematan graf lawan baca mentah
```

Kolom di `cost.py summary`: **modus** per turn, ditentukan dari folder transkrip dan perintah. `sb+graf` = turn menjalankan `brain.py`; `sb` = sesi di folder vault tanpa `brain.py`; `native` = sesi di folder di luar vault, diambil lewat `python3 knowledge/cost.py sync --dari FOLDER`. **alasan** per turn (juga di `cost.py top`) adalah jejak perilaku yang terekam, bukan alasan yang dinyatakan Claude: `mulai-bukan-tanya` dan `mentah:N` menandai pelanggaran H1. `summary` juga merangkum per alasan, jumlah pelanggaran H1, dan per sesi.

Cara membaca sinyalnya (hipotesis, belum teruji pada data nyata):
- `eskal` tinggi: Inti dibaca lalu catatan dibaca penuh. Inti-nya kurang menjawab, perbaiki.
- `mentah` tinggi: agen melewati graf. Summary atau Inti tidak menjawab, atau catatan tidak ketemu lewat `find`.
- `tok_baca` tinggi dan `ukuran` besar: kandidat dipecah atau dipadatkan.

Jangan membaca `COST.md` mentah (H14), selalu lewat `cost.py`. Token per pertanyaan angka nyata dari API, token per catatan perkiraan (karakter / 3,5). Bobot peringkat (`W_BARU`, `W_CACHE`, `W_OUT` di `cost.py`) adalah asumsi rasio harga, bukan tarif resmi.

## 7. Menyesuaikan

- **Rules**: H9 (invarian) dan H11 sampai H13 (keamanan) bergantung proyek dan stack. Hapus atau ganti yang tidak berlaku.
- **Kosakata catatan**: konstanta `TYPES`, `STATUS`, `SOURCES`, `RELS` di atas `brain.py`. Samakan dengan `_templates/catatan.md`.
- **Skillset bawaan** (`03-resources/R-1-MB` sampai `R-28-MB`; kodenya MB milik pembuat kit, tidak perlu diganti): metode arsitektur, rekayasa, Git (branching, Conventional Commits, konfirmasi commit/push/MR, konflik; aturan H17 sampai H19 dan pagar permission di `.claude/settings.json`), backend (keamanan empat domain, sync/async, antrean dan broker, cache), DBA (administrasi database), IT Audit dan IT Compliance (opini audit milik auditor, status patuh milik pejabat kepatuhan; template `_templates/audit-*` dan `kepatuhan-*`), pasar modal (kerangka dengan anggota instrumen dan alur), payment dan ledger, fraud, KYC, dan AML (onboarding CDD/EDD, pemantauan transaksi dan penyaringan sanksi, alert dan pelaporan, scam dan akun mule, tata kelola program), supply chain (kerangka), gadai saham (kerangka), test automation dan performance testing (template `_templates/testauto-*`), DevOps, cloud, container, dan IaC (template `_templates/devops-*`), frontend dan UI/UX, video animasi, digital marketing, manajemen, QA Lead (manajemen pengujian, ISTQB CTAL-TM), tata kelola risiko, data, dan privasi, ISO 27001, ITSM, operasi, glosarium, serta regulasi (PDP/ITE/PSTE, Bank Indonesia untuk PJP, OJK dan perbankan) beserta pemetaannya ke standar. Pintu masuknya `knowledge/_panduan/Peta skillset.md`. Hub QA Lead memakai template `_templates/qa-*` dan kalkulator `knowledge/qa_calc.py`. Folder resource yang tidak relevan diarsipkan utuh (`brain.py arsip R-n-MB`) atau, bila benar-benar tidak berguna di mana pun, dihapus atas konfirmasimu (H24); lalu perbaiki tautan yang putus dan jalankan `brain.py check`. Catatan standar berlisensi hanya ringkasan dan bertanda `verified: belum`.
- **Ringkasan folder dan verified**: catatan berflag `hub: ya` adalah ringkasan satu folder P, A, atau R (tepat satu per folder); isi foldernya disembunyikan dari `brief` (pakai `ctx NAMA` atau `brief --all`). Tipe `regulation` wajib punya `verified`; `STALE_DAYS` di `brain.py` mengatur batas peringatan basi. Catatan `verified: belum` tidak dihitung sebagai peringatan: `check` hanya mencetak satu baris `INFO` berisi jumlahnya, dan daftarnya ada di `brain.py verifikasi`.
- **Bahasa**: pesan tool dan catatan berbahasa Indonesia. Perkiraan token memakai 3,5 karakter per token (fungsi `tok`), ubah bila bahasa utama lain.
- **Preferensi pribadi** (mis. cara memanggil kamu) cocok di auto-memory Claude Code (`~/.claude/projects/<slug>/memory/`), terpisah dari kit.
- **Panduan Claude** (`knowledge/_panduan/`) menjelaskan workflow ini dan memetakan skillset. Letaknya di luar PARA dan graf karena bukan isi second brain. Ubah bila kamu ganti cara kerja, supaya panduan tidak berbohong.

## 8. Pemecahan masalah

| Gejala | Penyebab dan solusi |
|---|---|
| Claude tidak menawarkan init di sesi pertama | Folder belum dipercayai (hook tidak jalan, jadi Claude tidak menerima instruksi apa pun), `.claude/settings.json` atau `.claude/pyrun.sh` tidak ikut tersalin (lupa `/.`), atau tidak ada Python 3 yang berfungsi (lihat 2.5). Jalankan `sh .claude/pyrun.sh init.py` manual; bila itu mencetak "Python 3 tidak ditemukan", pasang Python dulu. |
| Claude tidak menyapa dengan kode pemilik, tidak menawarkan init, atau `git commit` dan `push` tidak memicu pertanyaan izin | Sesi dibuka dari folder lain, jadi CLAUDE.md, hook, dan `permissions.ask` kit tidak termuat. Buka Claude Code dari akar proyek, atau ikuti `knowledge/_panduan/Memakai kit dari folder lain.md`. |
| Perintah `python3` mencetak "Python was not found" (Windows) | Itu stub Microsoft Store. Pakai `python`, `py -3`, atau `sh .claude/pyrun.sh`, lihat 2.5. |
| `cost.py summary` bilang belum ada data | Hook Stop belum jalan. Jalankan `python3 knowledge/cost.py sync` manual, lalu cek `.claude/settings.json` ada dan Python 3 ada di PATH. |
| `sync` mencatat 0 turn | Folder proyek berpindah atau diganti nama. `cost.py` mencari transkrip berdasar path folder. |
| `brain.py check`: link putus | Nama file di relasi atau tautan tidak ada (nama berubah atau salah ketik). Perbaiki nama, atau tulis contoh sintaks tautan di dalam tanda kutip balik. |
| `brain.py check`: file lepas, nama folder tidak berpola, atau kode belum terdaftar | Taruh file di dalam folder `P-n-KODE`, `A-n-KODE`, `R-n-KODE`, atau `I-KODE-YYYYMMDD-HHMM` (buat lewat `brain.py baru`). Kode baru didaftarkan lewat `brain.py pengguna`. |
| `brain.py check`: node_id atau node_para kosong atau tidak cocok folder | Jalankan `brain.py sinkron`. |
| `brain.py check`: lebih dari 5 tag, atau tag terlalu umum | Pangkas ke dimensi yang paling relevan; tag yang dipakai di >40% catatan itu kategori, ganti dengan yang lebih spesifik. |
| `brain.py check`: ringkasan resource belum terdaftar di Peta skillset | Tiap folder resource baru perlu satu baris di tabel hub `knowledge/_panduan/Peta skillset.md` (nama ringkasannya harus tertulis di sana), supaya Claude menemukannya. Tambahkan juga ke router di `knowledge/README.md`. |
| `brain.py check`: harus tepat satu ringkasan | Tiap folder P, A, R butuh satu catatan `hub: ya` di tingkat folder. Tambahkan, atau hapus flag dari yang berlebih. |
| `brain.py tanya` tidak menemukan apa pun | Tidak ada catatan yang cocok. Coba kata kunci yang lebih umum dengan `brain.py find KATA`, atau baca bagian yang ditunjuk `brief`. |
| `find` tidak menemukan apa pun | Berkas belum berfrontmatter (---), atau ada di folder berawalan `_` atau `.` atau folder build (dilewati). |
| Hitungan token meleset | `cost.py` bergantung pada format transkrip JSONL Claude Code. Bila versi baru mengubahnya, bandingkan jumlah turn dengan kenyataan. |

## 9. Batasan

- Subagen dan sesi di luar folder proyek tidak tercatat di biaya token, kecuali lewat `sync --dari`. Modus ditentukan dari folder transkrip, jadi turn di dalam vault tanpa `brain.py` tercatat `sb`; bandingkan modus hanya untuk pertanyaan yang sama. `.abaikan` dan `COST-lama.md` tidak masuk Git maupun paket. Turn terakhir bisa belum final sampai sync berikutnya.
- Hook SessionStart tidak menjalankan `init.py`. Dia hanya menitipkan instruksi ke Claude, yang menawarkan dulu dan baru menjalankan setelah kamu setuju. Instruksi ini bergantung pada kepatuhan Claude, bukan pengaman teknis: yang mencegah `init.py` jalan tanpa persetujuan adalah instruksinya, bukan sistem.
- Hook memakai `$CLAUDE_PROJECT_DIR` dan `sh`. Bila tidak jalan di lingkunganmu, `cost.py sync` manual cukup (H14). Hook gagal diam-diam (`|| true`): bila `cost.py summary` kosong, jalankan peluncurnya langsung untuk melihat pesan errornya.
- CLAUDE.md, hook, dan pagar izin hanya aktif bila Claude Code dibuka dari akar proyek. Dari folder lain tidak satu pun termuat dan Claude tidak diberi tahu; aturan RULES tetap berlaku, tetapi tidak ada pengaman teknis (lihat `knowledge/_panduan/Memakai kit dari folder lain.md`).
- Memori Claude (`MEMORY.md`) bersifat lokal per mesin dan per folder proyek, tidak ikut Git maupun paket. Kit hanya menyediakan seed di `knowledge/_panduan/Memori awal Claude.md`; Claude menawarkan pemasangannya dan menunggu persetujuanmu.
- Kit ini baru diuji dengan transkrip sintetis dan perintah hook dijalankan langsung, belum di sesi Claude Code asli di proyek baru.
