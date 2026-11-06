# Biaya token

## Inti
- **Per pertanyaan: angka nyata** dari transkrip sesi (`~/.claude/projects/<folder proyek>/*.jsonl`). Satu panggilan API dihitung sekali.
- **Per catatan: perkiraan** (karakter hasil tool / 3,5), karena API tidak memberi angka per tool call. Ukuran catatan utuh ada di `nodes.chars` dan tampil sebagai `~Nt` di `brief`, `ctx`, `read`.
- **Tabel di graf** (dibangun dari COST.md oleh `brain.py`): `turns` (biaya per pertanyaan), `turn_node` (turn, catatan, rel, mode, tok, n), `turn_topic` (turn, kata pencarian).
- **Mode baca**: `ctx`, `inti`, `bagian`, `penuh` (lewat brain.py), `mentah` (tool Read langsung, melewati graf), `sebut` (hanya disebut di perintah, token 0).
- **Kueri**: `cost.py top`, `nodes [--by tok|baca|eskal|ukuran]`, `node <id>`, `topik [kata]`, `summary`.
- **Modus** per turn (`cost.py summary`): `sb+graf` bila turn menjalankan `brain.py`; `sb` bila sesi dari folder vault tanpa `brain.py` (baca mentah atau tanpa baca); `native` bila sesi dari folder di luar vault (lewat `sync --dari`). Ditentukan dari folder transkrip dan perintah, bukan dari isi percakapan.
- **Alasan** per turn (kolom `alasan` di COST.md, tampil di `top` dan `summary`): jejak perilaku yang terekam, bukan alasan yang dinyatakan Claude. `graf:verba` = perintah brain.py yang dipakai; `mulai-bukan-tanya` = jalur graf untuk menjawab tidak dimulai dari `tanya` (melanggar H1); `mentah:N` = N catatan dibaca lewat Read; `cari-mentah` = Grep/Glob ke knowledge tanpa brain.py; `tanpa-baca` = sb tanpa membaca catatan; `luar-vault` = native. Perintah perawatan (check, build) tidak dihitung sebagai pelanggaran.
- **Per sesi** (`cost.py summary`): turn, bobot per turn, dan bobot turn terakhir. Sesi yang bobot per turn-nya naik tajam menandakan konteks membesar.
- **Durasi** (`durasi_dtk`): dari prompt sampai jawaban terakhir turn, dari stempel transkrip. Bergantung beban API.
- **Sesi di folder lain**: `cost.py sync --dari FOLDER` menambah folder proyek lain. `.abaikan` (lokal, tidak masuk Git atau paket) mendaftarkan id turn yang tidak dihitung lagi.
- **Bobot peringkat adalah asumsi**: baru x 1 + cache_baca x 0,1 + output x 5. Bukan tarif resmi, ubah di `cost.py` (`W_BARU`, `W_CACHE`, `W_OUT`).
- **Pencatatan otomatis**: hook Stop di `.claude/settings.json` menjalankan `cost.py sync --hook` tiap giliran selesai. Bila hook tidak jalan, `cost.py sync` manual (RULES H14). Cek hook: setelah satu giliran, `cost.py summary` harus menambah satu turn.

## Cara memakainya untuk memperbaiki distill (hipotesis, belum teruji)
- `eskal` tinggi (Inti dibaca lalu catatan dibaca penuh): Inti catatan itu kurang menjawab. Perbaiki Inti.
- `mentah` tinggi: agen melewati graf. Summary atau Inti tidak menjawab, atau catatan tidak ketemu lewat `find`.
- `tok_baca` tinggi dan `ukuran` besar: kandidat dipecah, atau Inti dipadatkan.
- `topik` untuk kata yang sering dicari tetapi catatan yang dibaca besar atau tersebar: tambah catatan ringkas khusus topik itu, dengan distill sendiri.
- Baca ulang catatan yang baru ditulis sendiri bukan sinyal, abaikan.

## Batasan
- Data baru berarti setelah beberapa sesi kerja nyata. Beberapa pembacaan pertama belum cukup untuk menyimpulkan apa pun soal distill.
- `ctx` dicatat ke catatan induknya saja. Hasil `find` tidak diatribusikan ke catatan yang ditemukan.
- `topik` menghubungkan kata ke catatan yang dibaca di turn yang sama, bukan ke hasil pencariannya. Hubungan kasar.
- Atribusi biaya turn ke catatan penuh (tidak dibagi). Turn terakhir bisa belum final sampai sync berikutnya. Subagen dan sesi di luar folder proyek tidak tercatat.
- Label pertanyaan dipotong 80 karakter dan disamarkan (email, token panjang). Jangan menaruh secret di prompt.
- cache_baca didominasi panjang konteks, bukan isi pertanyaan: turn dengan banyak tool call terlihat mahal walau jawabannya pendek.
- Modus per turn: turn konfirmasi di dalam vault tanpa akses vault tercatat `sb`, bukan `native`. `native` hanya untuk sesi dari folder di luar vault yang diambil lewat `sync --dari`. Bandingkan modus hanya untuk pertanyaan yang sama, dan ingat sampelnya masih kecil.
- Alasan adalah jejak perilaku, bukan niat. Turn yang tidak membaca apa pun tetap tercatat `tanpa-baca` walaupun jawabannya benar.
- Bergantung pada format transkrip JSONL Claude Code (field `origin.kind`, `usage`, `tool_use`). Bila versi Claude Code mengubah format, `sync` bisa salah baca: verifikasi dengan membandingkan jumlah turn.
