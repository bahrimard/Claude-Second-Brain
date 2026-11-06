# Cara kerja CODE dan PARA

> Panduan untuk Claude, di luar PARA dan graf. Nama dalam tanda kutip balik yang bukan berkas adalah catatan di graf: baca dengan `brain.py read NAMA --inti`.

## Inti
- Hukum ringkasnya ada di `knowledge/RULES.md` (dimuat tiap sesi). Catatan ini menjelaskan alasan dan alurnya. Arahan rancangan dari pemilik, 2026-11-04.
- **PARA = susunan folder**: `00-inbox/I-KODE-YYYYMMDD-HHMM`, `01-projects/P-n-KODE`, `02-areas/A-n-KODE`, `03-resources/R-n-KODE`, `04-archives`. KODE = pengenal pemilik (inisial 2 sampai 4 huruf, mis. MB). Tidak ada file lepas di akar, selalu di dalam folder.
- **Satu folder = satu ringkasan + file detail.** Ringkasan (high level overview) bernama seperti proyek, area, atau resource-nya dan bertanda `hub: ya`. Detail diberi nama file deskriptif, di tingkat yang sama, dan ditautkan dari kalimat ringkasan.
- **Folder pindah utuh ke arsip dengan nama tetap**, jadi asalnya (P, A, atau R) tetap terbaca dari awalan.
- **CODE = alur kerja**: Capture ke inbox pemilik, Organize ke PARA, Distill (inti paling atas), Express (membuat hasil).
- **Membaca lewat graf dulu**: `tanya` (jawaban, Inti, dan tetangga dalam satu keluaran), lalu `read --section` bila belum cukup. Penjelasan detail memakai dokumen utuh dari catatan terpilih dan tetangga yang relevan saja. `brief`, `ctx`, dan `find` untuk menelusuri relasi. File spesifik boleh dibaca langsung bila graf tidak cukup; memindai satu folder wajib konfirmasi pemilik.

## Identitas dan kolaborasi
- Tiap sesi dimulai dengan memastikan siapa penggunanya, karena nama folder dan kepemilikan bergantung pada pengenal itu. Bila mesin sudah mengenal penggunanya (kode tersimpan lokal di `knowledge/.identitas`, dilaporkan hook SessionStart) Claude cukup menyapa; bila belum, dia menanyakan nama.
- Kode terdaftar di `knowledge/PENGGUNA.md` (`brain.py pengguna`). Kode baru 2 sampai 4 huruf kapital dari nama (Budi Santoso menjadi BS; bila bentrok MAR atau BAH), unik, disetujui pemilik nama, lalu didaftarkan.
- Hasilnya: dua orang bisa bekerja di vault yang sama tanpa nama folder bertabrakan (`P-1-MB` dan `P-1-RK`), dan inbox serta proyek siapa tampak dari nama foldernya.

## PARA: folder
Nama folder hanya kode, maknanya ada di nama file ringkasan di dalamnya. `n` urut per jenis dan per pemilik, tidak dipakai ulang (folder di arsip ikut dihitung). `brain.py baru proyek|area|resource KODE "Nama"` memberi nomor berikutnya dan membuat ringkasannya dari template.

| Folder | Isi | Syarat |
|---|---|---|
| `01-projects/P-n-KODE` | Aktivitas berjangka | Tujuan jelas, tanggal mulai dan selesai. Belum jelas berarti belum jadi proyek (status `draf`). Boleh membuat proyek untuk menemukan tujuannya, mirip menyusun OKR. |
| `02-areas/A-n-KODE` | Tanggung jawab berkelanjutan, mis. pengukuran performa sistem berkala, evaluasi perancangan sistem tiap periode | Punya standar dan ritme tinjauan, tanpa tanggal selesai |
| `03-resources/R-n-KODE` | Referensi yang dirujuk proyek atau area | Tautkan siapa yang memakainya |
| `04-archives/` | Folder P, A, atau R utuh yang sudah selesai atau tidak relevan | Pindah dengan `brain.py arsip FOLDER`, nama tidak berubah |
| `00-inbox/I-KODE-YYYYMMDD-HHMM` | Satu topik capture mentah milik KODE; timestamp = saat folder dibuat | Topik berbeda, tidak terkait, atau tidak relevan membuat folder baru |

Resource yang benar-benar tidak punya relevansi di mana pun, dan tidak akan hidup kembali (baik di folder PARA maupun sebagai rujukan berpikir asisten), boleh dihapus. Selain itu diarsipkan. Penghapusan didahului bukti dan konfirmasi pemilik.

## Organize (O): ringkasan dan detail
Ringkasan folder memuat tujuan, ruang lingkup (masuk dan keluar), kebutuhan, dan seterusnya, dalam bentuk saripati. Setiap bagian yang butuh uraian panjang dipecah ke file lain di folder yang sama, ditautkan dari kalimatnya.

Contoh di `P-1-MB/fondasi backend untuk project gade saham.md`: kalimat "pada pengembangan fondasi terdapat `[[kebutuhan dasar sistem]]`" menautkan ke `P-1-MB/kebutuhan dasar sistem.md`. Relasi antar catatan memakai nama file, jadi nama file harus deskriptif, unik di seluruh vault, tanpa kode dan tanpa karakter `\ / : * ? " < > | # [ ] ^ , ;`. Untuk graf, tiap catatan juga menyimpan `node_id` (slug stabil, tidak berubah walau file diganti nama) dan `node_para` (project, area, resource, inbox, archive) di frontmatter.

Tanya saat mengorganisasi: catatan ini membantu apa? Ada tujuan dan tenggat: proyek. Tanggung jawab berkelanjutan: area. Rujukan: resource. Tidak relevan lagi: arsip. Bila topiknya sudah punya folder, perbarui isinya daripada membuat duplikat.

## Tag: dimensi, bukan kategori
Kategori menjawab "ini golongan apa", dan itu sudah dijawab folder PARA. Tag menjawab "dari sisi apa catatan ini perlu ditemukan" dan memotong lintas folder. Karena itu:
- Maksimal 5 tag per catatan, spesifik dan relevan. Kategori yang dibuat umum menempel di banyak catatan, dan tidak berguna untuk menemukan apa pun di second brain.
- Ditulis sebagai satu baris hashtag huruf kecil di baris pertama isi catatan (tepat di bawah frontmatter), contoh: `#idempotensi #ledger #fondasi`.
- `brain.py check` menolak lebih dari 5 tag dan memberi peringatan bila sebuah tag dipakai di lebih dari 40% catatan (tanda ia sudah jadi kategori).
- Di graf, `node_id`, `node_para`, dan tag menjadi relasi: tiap catatan punya edge `in_para` ke simpul para dan edge `tagged` ke simpul tiap tag. `brain.py ctx NAMA -d 2 --dimensi` menelusuri catatan yang berbagi tag; `brain.py tag` mendaftar semua tag.

## Capture (C)
- Semua obrolan, keputusan, temuan, dan aktivitas masuk `00-inbox` dulu, dalam satu folder `I-KODE-YYYYMMDD-HHMM` per topik (`brain.py baru capture KODE "topik"`) berisi capture bernama `YYYY-MM-DD topik`. Tambahan yang berkaitan di-append ke capture itu, bukan dibuat baru tiap pesan; yang berbeda, tidak terkait, atau tidak relevan terhadap capture yang ada membuat folder baru dengan timestamp baru. Folder yang sudah diproses dipindah utuh ke arsip.
- Isi butir Inti (keputusan, angka, temuan, pertanyaan terbuka) lalu `## Mentah` ringkas. Bukan salinan percakapan.
- Tandai siapa yang memutuskan: "pemilik memutuskan" lawan "usulan asisten". Bila klaim campur, tandai per butir dan pakai `source` yang terlemah.
- Tulis sebelum menutup giliran kerja yang menghasilkan fakta, keputusan, atau temuan baru, dan sebelum `brain.py check`.
- Review mingguan: tiap capture diputuskan menjadi proyek, area, resource, atau arsip.

## Distill (D)
Seperti koki di dapur: dari satu bahan ia mengambil bagian yang dibutuhkan sekarang, membuang yang tidak relevan, dan menyimpan dengan baik bagian yang belum terpakai tetapi mungkin berguna (itu pun Organize: file detail tertaut atau resource sendiri, bukan ditumpuk di satu catatan).
- Tiap catatan punya `summary` (satu kalimat, maksimal 220 karakter) dan `## Inti` (5 sampai 7 butir, yang terpenting ditebalkan), diletakkan paling atas. Manusia dan mesin membaca dua lapis ini dulu.
- Ringkasan folder adalah distilasi seluruh folder.

## Express (E)
Hasil dibuat dari catatan: kode ditulis ke repositori di dalam folder proyek (pemilik yang menjalankan `git init` di sana), dan artefak hasilnya ditulis sebagai catatan di folder proyek lalu ditautkan dari ringkasannya: tampilan UI bila ada pengembangan UI, hasil hit endpoint bila backend, hasil regresi bila menyeluruh. Aturan Git (RULES H17 sampai H19) berlaku.

Hemat token: baca lewat graf; satu file spesifik boleh dipindai langsung bila graf belum menjawab; memindai satu folder atau lebih, konfirmasi pemilik dulu.

## Aturan catatan (dicek `brain.py check`)
- Satu catatan, satu gagasan. Frontmatter wajib: `node_id`, `node_para`, `type`, `status`, `source`, `updated`, `summary`. `node_para` harus cocok dengan folder tingkat pertama (`brain.py sinkron` dan `brain.py arsip` menyelaraskannya); `node_id` unik dan stabil.
- `source`: `doc` (dari dokumen sumber), `rekomendasi` (usulan asisten), `asumsi` (belum dikonfirmasi), `hasil` (fakta yang diamati). Asumsi tidak boleh tampil seperti fakta.
- Tautan: kurung siku ganda berisi nama file, atau relasi bertipe di frontmatter (`depends_on`, `relates`, `decides`, `mitigates`, `supersedes`, ...). Tautan putus adalah error. Detail yang tidak ditautkan dari ringkasan foldernya diberi peringatan.
- Folder harus berpola `P-n-KODE`, `A-n-KODE`, `R-n-KODE`, `I-KODE-YYYYMMDD-HHMM` dengan KODE terdaftar, dan punya tepat satu ringkasan (`hub: ya`) di tingkat folder. Proyek `aktif` wajib punya `mulai` dan `selesai`.
- Tulis keputusan dan angka, bukan narasi. Nilai konfigurasi (URL, kredensial, env) tidak masuk catatan, hanya nama variabelnya (RULES H11).
