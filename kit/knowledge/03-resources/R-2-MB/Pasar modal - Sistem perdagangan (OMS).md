---
node_id: met-pasmod-sistem-perdagangan
node_para: resource
title: Pasar modal - Sistem perdagangan (OMS)
type: method
status: draf
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-05
summary: Rancangan OMS perusahaan efek: siklus hidup order, jenis dan validitas order BEI, pencocokan harga-waktu dan sesi, cek risiko pra-perdagangan, audit, konektivitas FIX, idempotensi, rekonsiliasi, keamanan.
part_of: [Pasar modal]
relates: [Pasar modal - Saham dan corporate action, Pasar modal - kliring dan penyelesaian transaksi, Pasar modal - kustodi pencatatan kepemilikan dan rekonsiliasi, Pasar modal - Valuasi efek haircut dan LTV untuk produk jaminan, Backend - konkurensi resiliensi dan transaksi, Backend - kapan sinkron kapan asinkron kapan masuk antrean, Backend - autentikasi otorisasi secret dan akses layanan, SRE dan observabilitas (SLI SLO alert postmortem), Sistem analis - kontrak API contract-first, Manajemen risiko berbasis ISO 31000, Skenario uji - normal anomaly dan abnormal flow]
---
## Inti
- **OMS adalah perantara, bukan bursa**: menerima, memeriksa, mencatat, dan meneruskan order. Transaksi belum terjadi sebelum konfirmasi bursa.
- Per 2026-11-03 (halaman BEI), perdagangan hanya oleh **Anggota Bursa yang juga Anggota Kliring KPEI**; non-anggota meneruskan lewat Anggota Bursa.
- **State machine eksplisit**: status internal milik OMS, status bursa milik bursa. **Status "tidak diketahui" wajib ada**; diselesaikan lewat query dan rekonsiliasi, bukan kirim ulang buta.
- **Cek risiko pra-perdagangan** adalah kendali sendiri; bursa tidak menggantikannya.
- **Idempotensi di dua sisi**; duplikasi order adalah kerugian nyata.
- **Jejak audit append-only**; waktu mengikuti JATS.
- **Parameter pasar** (jam, lot, fraksi, batas harga, suspensi) dari data referensi berversi ([[Pasar modal - Saham dan corporate action]]); jangan hardcode.

## Detail
### Posisi OMS dalam rantai
| Tahap | Pemilik | Catatan |
|---|---|---|
| Kanal (aplikasi, web, dealer, API mitra) | Perusahaan efek | Kontrak API dan id klien: [[Sistem analis - kontrak API contract-first]] |
| OMS: validasi, risiko, pencatatan, penerusan | Perusahaan efek | Isi catatan ini |
| Sistem perdagangan bursa (halaman resmi menyebut JATS INET) | Bursa | Pencocokan, harga pembukaan dan penutupan, penolakan otomatis |
| Kliring dan penjaminan | KPEI | Halaman resmi: reguler dan tunai dijamin KPEI. Lihat [[Pasar modal - kliring dan penyelesaian transaksi]] |
| Penyelesaian dan kustodi | KSEI | Pemindahbukuan efek dan dana. Lihat [[Pasar modal - kustodi pencatatan kepemilikan dan rekonsiliasi]] |

### Siklus hidup order (rancangan umum, bukan spesifikasi bursa)
| Status | Pemilik | Arti | Transisi umum |
|---|---|---|---|
| RECEIVED | OMS | Instruksi diterima, id klien dicatat | VALIDATED atau REJECTED_INTERNAL |
| VALIDATED | OMS | Lolos cek format, instrumen, jam, harga, risiko; dana atau efek ditahan | SENT |
| REJECTED_INTERNAL | OMS | Ditolak sebelum ke bursa, dengan alasan | akhir |
| SENT | OMS | Sudah dikirim ke bursa, belum ada konfirmasi | OPEN, REJECTED_EXCHANGE, atau UNKNOWN |
| UNKNOWN | OMS | Tidak ada konfirmasi dalam batas waktu atau sesi putus | diselesaikan lewat query status dan rekonsiliasi |
| OPEN | Bursa | Diterima, di order book | PARTIALLY_FILLED, FILLED, CANCEL_PENDING, AMEND_PENDING, EXPIRED |
| PARTIALLY_FILLED | Bursa | Terisi sebagian | FILLED, CANCEL_PENDING, EXPIRED |
| FILLED | Bursa | Terisi penuh | akhir |
| CANCEL_PENDING dan AMEND_PENDING | OMS | Permintaan ubah atau batal terkirim, belum dikonfirmasi | CANCELLED, OPEN (ubah ditolak), atau FILLED (terisi lebih dulu) |
| CANCELLED, EXPIRED | Bursa | Dibatalkan atau habis masa berlaku | akhir |
| REJECTED_EXCHANGE | Bursa | Ditolak bursa (mis. harga melampaui batas auto rejection) | akhir |

Aturan desain:
- **Balapan batal lawan isi**: permintaan batal bisa kalah dari pengisian. Status akhir ditentukan konfirmasi bursa, bukan niat OMS.
- **Isi sebagian dan batal sebagian harus tercatat per eksekusi** (satu order, banyak fill), dengan jumlah, harga, waktu, dan id eksekusi dari bursa.
- Status final tidak bisa mundur. Koreksi dilakukan sebagai kejadian baru (reversal), bukan penimpaan.
- Pencatatan **perubahan status sebagai event** (urutan, waktu, sumber), lalu status sekarang diturunkan dari event. Pola outbox dan antrean: [[Backend - kapan sinkron kapan asinkron kapan masuk antrean]].

### Jenis order dan validitas (sumber: halaman resmi BEI, akses 2026-11-03)
| Jenis atau atribut | Yang tertulis | Catatan |
|---|---|---|
| Order biasa (limit) | Penawaran jual dan permintaan beli dengan harga sesuai lot, fraksi, dan batas auto rejection | Halaman menyebut market order memiliki prioritas lebih tinggi dibanding "Limit Order" |
| Market order: FAK (Fill and Kill) | Dicocokkan seluruhnya atau sebagian pada berbagai tingkat harga; durasi immediate; sesi pra-pembukaan, Sesi 1, Sesi 2, pra-penutupan; batas sapuan maksimum 10 fraksi dari best bid atau best ask | Sisa yang tak terisi dibatalkan |
| Market order: FOK (Fill or Kill) | Dicocokkan seluruhnya atau tidak sama sekali; immediate; Sesi 1 dan 2 | Tidak ada pengisian sebagian |
| Market order: MTL (Market to Limit) | Dicocokkan sebagian atau seluruhnya; durasi **Session** atau **Day**; Sesi 1 dan 2; maksimum 10 fraksi sebelum sisa dikonversi menjadi limit order | Perlu dua status: market lalu limit |
| Syarat market order | Hanya dapat disampaikan bila ada best bid (order jual) atau best ask (order beli) di order book | Cek di OMS memakai data pasar, bukan hanya mengandalkan penolakan bursa |
| Ubah atau batal | Ada **non-cancellation period** pada pra-pembukaan dan pra-penutupan: order masuk tidak dapat diubah dan/atau dibatalkan, tetapi order baru tetap boleh | Jendela waktunya di tabel sesi; OMS menolak ubah atau batal di jendela itu dengan pesan jelas |
| Flag margin | Pesanan beli margin wajib bertanda khusus (flag); hanya untuk efek di daftar efek margin | Kanal harus menurunkan flag dari jenis rekening nasabah |
| Flag short selling | Pesanan jual short selling wajib bertanda khusus; harga jual harus pada harga sama atau lebih tinggi dari harga terakhir (at tick); hanya untuk efek di daftar short selling | Cek daftar efek dan syarat harga di OMS |
| Pasar negosiasi | Tawar-menawar individual; hasil kesepakatan diproses lewat sistem bursa; penyelesaian tidak dijamin KPEI | Alurnya bukan order book; modelkan sebagai jalur terpisah |

**Tak terverifikasi:** validitas dan jenis order lain di luar yang tertera di halaman (mis. apakah limit order punya pilihan hari atau sesi, jenis order lanjutan, penanganan order terbuka saat suspensi atau akhir sesi). Spesifikasi resmi ada di dokumen teknis BEI untuk anggota yang tidak dapat diakses; **jangan menambahkan jenis order tanpa spesifikasi itu**.

### Sesi dan pencocokan (sumber: halaman resmi BEI, akses 2026-11-03)
Halaman menyebut jam berdasarkan Surat Keputusan Direksi BEI Nomor II-A Kep-00158/BEI/10-2026 tentang Peraturan II-A; **tanggal berlaku tidak tertera di halaman**. Jam pasar reguler:

| Sesi | Hari | Waktu |
|---|---|---|
| Pra-pembukaan (waktu input) | Senin sampai Jumat | 08.45.00 sampai 08.57.59 (halaman menyebut jenis saham: Papan Utama, Pengembangan, Ekonomi Baru) |
| Non-cancellation: tidak bisa batal atau ubah / tidak bisa ubah | | 08.56.00 sampai 08.57.59 / 08.56.00 sampai 08.59.59 |
| Pra-pembukaan (matching) | | 08.58.00 sampai 08.59.59 |
| Sesi I | Senin sampai Kamis / Jumat | 09.00.00 sampai 12.00.00 / 09.00.00 sampai 11.30.00 |
| Sesi II | Senin sampai Kamis / Jumat | 13.30.00 sampai 15.49.59 / 14.00.00 sampai 15.49.59 |
| Pra-penutupan (input) | Senin sampai Jumat | 15.50.00 sampai 15.59.59 |
| Random closing | | 15.58.00 sampai 15.59.59 |
| Non-cancellation: tidak bisa batal atau ubah / tidak bisa ubah | | 15.56.00 sampai 15.59.59 / 15.56.00 sampai 16.01.59 |
| Pra-penutupan (matching) | | 16.00.00 sampai 16.01.59 |
| Pascapenutupan | | 16.02.00 sampai 16.15.00 |

Pasar tunai: hanya Sesi I (jam sama dengan Sesi I reguler). Pasar negosiasi: Sesi I seperti reguler; Sesi II sampai 16.30.00. **Papan Pemantauan Khusus** memakai jadwal periodic call auction tersendiri (beberapa sesi per hari dengan fase pengumpulan, non-cancellation, random closing, dan matching), bukan pasar reguler biasa.

Prinsip pencocokan menurut halaman resmi untuk pasar reguler dan tunai:
- **Prioritas harga**: beli pada harga lebih tinggi dan jual pada harga lebih rendah didahulukan.
- **Prioritas waktu**: pada harga sama, yang masuk lebih dulu didahulukan. Pengurangan jumlah pada tingkat harga yang sama **tidak menghilangkan prioritas waktu**.
- Transaksi bursa **terjadi dan mengikat saat penawaran jual dijumpakan dengan permintaan beli** oleh sistem bursa.
- Pra-pembukaan membentuk harga pembukaan dari akumulasi terbanyak yang dapat dialokasikan; order tak teralokasi diproses langsung di Sesi I kecuali harga melampaui batas auto rejection. Pra-penutupan membentuk harga penutupan lalu pascapenutupan mencocokkan secara berkelanjutan pada harga penutupan berdasarkan prioritas waktu.
- Halaman juga menyebut indikasi harga dan volume keseimbangan (IEP dan IEV) untuk pra-pembukaan dan pra-penutupan sebagai informasi, bukan transaksi.

Implikasi untuk OMS: **order di luar jam sesi punya perlakuan berbeda** (antre untuk pra-pembukaan atau ditolak). Jam harus **data berjadwal berversi**, dikoreksi lewat tanggal berlaku. Pengubah jadwal tak terduga (suspensi, penghentian pasar) tidak boleh tertinggal dari data pasar; ambil status dari sumber bursa ([[Pasar modal - Saham dan corporate action]]). **Trading halt tingkat indeks:** adanya mekanisme itu dan ambangnya **tak terverifikasi** dari sumber resmi yang bisa dibaca; OMS wajib punya saklar "pasar dihentikan" yang dapat diaktifkan operator sambil menunggu data resmi.

### Cek risiko pra-perdagangan
Urutan dari murah ke mahal; tolak sedini mungkin dengan alasan yang tercatat.

| Cek | Isi | Sumber aturan |
|---|---|---|
| Format dan instrumen | Kode, ISIN, status perdagangan (aktif, suspensi, papan), lot, fraksi, harga dalam batas auto rejection | Parameter bursa (tabel di catatan saham) |
| Jam dan sesi | Jenis order diizinkan pada sesi saat ini; non-cancellation period | Jadwal bursa di atas |
| Daya beli | Dana tersedia dikurangi penahanan order beli terbuka; untuk margin, kebijakan pembiayaan | Kebijakan internal dan regulasi pembiayaan ([[POJK 6 Tahun 2024 pembiayaan transaksi efek dan short selling]]) |
| Posisi untuk jual | Jumlah efek tersedia dikurangi order jual terbuka dan efek yang dijaminkan atau diblokir; short selling hanya untuk rekening dan efek yang diizinkan | Kebijakan internal; syarat short selling dari bursa |
| Limit per nasabah dan per instrumen | Nilai order maksimum, eksposur, konsentrasi, batas harian | Kebijakan risiko internal ([[Manajemen risiko berbasis ISO 31000]]) |
| Kewajaran harga (anti salah ketik) | Harga menyimpang jauh dari harga acuan, nilai order sangat besar | Kebijakan internal; tingkat ambang ditetapkan pemilik risiko |
| Kepatuhan | Daftar larangan internal, status rekening, kewenangan pengguna | Kebijakan kepatuhan; **aturan regulasi tak diverifikasi di catatan ini** |

**Penahanan dana atau efek (reservation)** dibuat saat order divalidasi dan dilepas saat batal, kedaluwarsa, atau terisi. Semua transisi penahanan **idempoten** dan terikat id order, sehingga retry tidak menahan dua kali atau melepas dua kali. Perhitungan nilai dan haircut: [[Pasar modal - Valuasi efek haircut dan LTV untuk produk jaminan]].

### Jejak audit
| Elemen | Isi |
|---|---|
| Kejadian per perubahan status | id kejadian, id order klien, id order bursa, status lama dan baru, sumber (kanal, OMS, bursa), waktu server dan waktu bursa, pelaku, alasan |
| Instruksi asli | Pesan asli dari kanal (atau rekaman instruksi dealer) disimpan utuh sebagai bukti bahwa nasabah memerintahkan; **kewajiban dan masa penyimpanannya tak terverifikasi di catatan ini**, tanyakan ke kepatuhan |
| Ubah parameter | Siapa mengubah limit, jam, atau daftar efek, nilai lama dan baru, siapa menyetujui |
| Integritas | Tabel append-only, dilindungi dari ubah dan hapus; hash berantai atau penyimpanan WORM bila perlu; waktu disinkronkan (halaman resmi menyebut berpedoman pada waktu JATS) |
| Akses baca | Tercatat; data nasabah adalah data pribadi, lihat catatan keamanan data |

Tata kelola data audit dan retensi: [[Tata kelola data berbasis DAMA-DMBOK]]. Observabilitas operasional (metrik dan alarm): [[SRE dan observabilitas (SLI SLO alert postmortem)]].

### Konektivitas ke bursa dan FIX
- **Umum (FIX):** protokol pesan antarpihak berbasis sesi dengan logon, heartbeat, nomor urut pesan, permintaan kirim ulang, dan gap fill. Pesan umum: order baru, ubah, batal, dan laporan eksekusi dengan status order dan fill. Ini pengetahuan umum tentang protokol.
- **Spesifik BEI:** halaman resmi hanya menyebut sistem JATS INET. Bahwa BEI menyediakan jalur FIX untuk anggota hanya muncul sebagai ringkasan hasil pencarian atas Fact Book lama (2018) dan **tak terverifikasi**; versi FIX, dialek pesan, tag khusus, prosedur sertifikasi, dan jaringan penghubung harus diminta dari BEI. **Jangan menulis kode koneksi berdasarkan catatan ini.**
- **Desain umum yang aman dipakai:** lapisan adaptor memisahkan model internal dari protokol bursa; satu pemilik sesi per koneksi; penyimpanan nomor urut yang tahan restart; antrean keluar dengan ack; penanganan putus-sambung; lingkungan uji terpisah dari produksi.
- Tabel mapping status internal ke kode eksekusi bursa disimpan sebagai data, bukan percabangan kode.

### Kegagalan dan duplikasi
| Situasi | Risiko | Penanganan |
|---|---|---|
| Kanal mengirim ulang (retry, klik ganda) | Order ganda | Kunci idempotensi dari klien, unik per kanal dan hari; permintaan kedua mengembalikan hasil permintaan pertama. Pola: [[Backend - konkurensi resiliensi dan transaksi]] |
| Timeout antara OMS dan bursa | Tidak tahu order masuk atau tidak | Status UNKNOWN; query status ke bursa atau tunggu laporan eksekusi; **jangan kirim ulang order baru sebelum status jelas** |
| Sesi putus dan pulih | Pesan hilang atau ganda | Nomor urut dan kirim ulang pesan; tandai duplikat; deduplikasi laporan eksekusi per id eksekusi |
| Laporan eksekusi diterima dua kali | Posisi dan dana dihitung dua kali | Kunci unik id eksekusi; proses ulang tidak mengubah hasil |
| Laporan eksekusi hilang | Posisi kurang dari yang terjadi | Rekonsiliasi order dan trade berkala dengan data bursa; temuan selisih masuk antrean tinjauan manual |
| Restart OMS di tengah hari | Status order dalam memori hilang | Status dari event tersimpan, bukan dari memori; pemulihan memuat ulang order terbuka lalu menyamakan dengan bursa |
| Bursa menghentikan perdagangan atau suspensi | Order terbuka bernasib tidak jelas | Perlakuan order terbuka **tak terverifikasi**; sistem harus mengikuti laporan bursa, bukan menebak |
| Lonjakan order | Antrean penuh | Pembatasan laju, prioritas batal di atas order baru, backpressure ([[Backend - kapan sinkron kapan asinkron kapan masuk antrean]]) |

**Rekonsiliasi order dan trade** (tiga lapis):
1. Intrahari: urutan order OMS lawan laporan eksekusi bursa; selisih diangkat sebagai alarm segera.
2. Akhir hari: seluruh trade OMS lawan laporan trade resmi dari bursa atau KPEI; format dan kanal pelaporan **tak terverifikasi**, minta dari pihak terkait.
3. Berlanjut ke kliring dan kustodi: trade lawan instruksi penyelesaian dan posisi KSEI ([[Pasar modal - kliring dan penyelesaian transaksi]], [[Pasar modal - kustodi pencatatan kepemilikan dan rekonsiliasi]]). Halaman resmi menyebut penyelesaian reguler T+2 dan, bila efek tidak diserahkan, uang pengganti (ACS) dengan persentase tertentu; angka dan mekanisme dibahas di catatan kliring dan tidak diandalkan di sini.

### Pemisahan tugas dan keamanan
| Prinsip | Wujud |
|---|---|
| Pemisahan tugas | Pembuat dan penyetuju untuk ubah parameter risiko, limit nasabah, dan jam; dealer yang input atas nama nasabah dipisah dari yang menyetujui limit; operasi teknis tidak bisa mengubah audit |
| Hak akses minimum | Peran berbeda untuk dealer, back office, risiko, dan pengawas; akses dari kanal ke OMS memakai kredensial layanan, bukan akun manusia. Lihat [[Backend - autentikasi otorisasi secret dan akses layanan]] |
| Kendali darurat | **Kill switch** per nasabah, per instrumen, per kanal, dan global untuk menghentikan penerusan order; tindakan tercatat |
| Jalur ke bursa | Jaringan terpisah dan terbatas, autentikasi dan enkripsi sesuai ketentuan BEI (**spesifikasi tak terverifikasi**), rahasia di secret manager |
| Pembatasan laju dan deteksi | Laju per nasabah dan per kanal; pola order tidak wajar dikirim ke tim kepatuhan (kriteria penyalahgunaan pasar di luar cakupan catatan ini) |
| Data pribadi | Minim data nasabah di log; masking; tidak ada rahasia atau PII di contoh |

### Anti-pattern
- Mengirim ulang order baru saat timeout tanpa memeriksa status.
- Menyatakan order terisi ke nasabah sebelum laporan eksekusi bursa.
- Menyimpan status order hanya di memori atau di cache (catatan caching di kit melarang cache untuk data finansial real-time).
- Menimpa baris order saat status berubah sehingga riwayat hilang.
- Menghitung daya beli tanpa mengurangi penahanan order terbuka.
- Hardcode jam sesi, fraksi, atau batas harga.
- Satu akun layanan bersama dengan hak penuh untuk semua kanal.

### Kapan jangan
- **Jangan membangun mesin pencocokan sendiri** untuk perdagangan saham di bursa: pencocokan dilakukan bursa. Mesin pencocokan internal hanya relevan untuk produk lain yang memang dirancang demikian dan perlu izin sendiri; di luar cakupan.
- Jangan menambahkan jenis order, kanal langsung ke bursa, atau fitur algoritmik sebelum spesifikasi teknis BEI dan kepatuhan jelas.
- Jangan menyamakan OMS dengan sistem pembukuan nasabah; saldo dan posisi resmi tetap di sistem pencatatan dan kustodi.

### Uji (arahan)
Pola skenario normal, negatif, dan abnormal: [[Skenario uji - normal anomaly dan abnormal flow]]. Minimal: order di tiap sesi dan di luar sesi; ubah atau batal di non-cancellation period; harga di luar fraksi dan batas; market order tanpa best bid atau ask; FAK, FOK, MTL; kirim ulang dari kanal; timeout lalu laporan eksekusi tiba terlambat; laporan eksekusi ganda; restart OMS; sesi putus; suspensi di tengah hari; short selling dengan harga di bawah harga terakhir; saldo tidak cukup; limit terlewati; kill switch.

### Batas dan asumsi terbuka
- **Asumsi:** state machine, daftar cek pra-perdagangan, dan desain konektivitas adalah rancangan umum, bukan ketentuan bursa atau regulator.
- **Tak terverifikasi:** FIX di BEI, validitas order lain, trading halt tingkat indeks, perlakuan order saat suspensi, kewajiban rekaman dan retensi, format laporan trade resmi, tanggal berlaku keputusan jam perdagangan.
- Pertanyaan untuk pemilik: apakah perusahaan efek berstatus Anggota Bursa atau meneruskan lewat Anggota Bursa lain; jalur ke bursa langsung atau lewat mitra; siapa penanggung jawab risiko dan kepatuhan untuk menetapkan limit.

### Jejak verifikasi (2026-11-03)
Halaman BEI dibaca lewat browser pane (WebFetch dan curl diblokir 403); berkas PDF BEI tidak dibuka (memicu unduhan, tidak dilakukan tanpa izin).

| Klaim | Hasil | Sumber |
|---|---|---|
| Perdagangan hanya oleh Anggota Bursa yang juga Anggota Kliring KPEI; Anggota Bursa bertanggung jawab atas transaksi sendiri dan nasabah | cocok | https://www.idx.co.id/id/produk/mekanisme-dan-jam-perdagangan |
| Fasilitas perdagangan disebut JATS INET; jam berpedoman pada waktu JATS | cocok | https://www.idx.co.id/id/produk/mekanisme-dan-jam-perdagangan |
| Jam pasar reguler (pra-pembukaan, Sesi I dan II Senin sampai Kamis dan Jumat, pra-penutupan, pascapenutupan), non-cancellation period, random closing | cocok | https://www.idx.co.id/id/produk/mekanisme-dan-jam-perdagangan |
| Jam pasar tunai (Sesi I saja) dan pasar negosiasi (Sesi II sampai 16.30.00) | cocok | https://www.idx.co.id/id/produk/mekanisme-dan-jam-perdagangan |
| Jadwal Papan Pemantauan Khusus: periodic call auction | cocok (ringkas) | https://www.idx.co.id/id/produk/saham |
| Dasar keputusan jam: Kep-00158/BEI/10-2026 | cocok (tertulis di halaman); tanggal berlaku tak terverifikasi (tidak tertera) | https://www.idx.co.id/id/produk/mekanisme-dan-jam-perdagangan |
| Prioritas harga dan waktu; pengurangan jumlah tidak menghilangkan prioritas waktu; transaksi mengikat saat dijumpakan | cocok | https://www.idx.co.id/id/produk/mekanisme-dan-jam-perdagangan |
| Pembentukan harga pembukaan dan penutupan, pascapenutupan berkelanjutan, IEP dan IEV | cocok | https://www.idx.co.id/id/produk/mekanisme-dan-jam-perdagangan |
| Market order FAK, FOK, MTL beserta durasi, sesi, batas sapuan 10 fraksi, syarat best bid atau ask | cocok | https://www.idx.co.id/id/produk/mekanisme-dan-jam-perdagangan |
| Flag order margin dan short selling; at tick untuk jual short selling | cocok | https://www.idx.co.id/id/produk/mekanisme-dan-jam-perdagangan |
| Pasar negosiasi: tawar-menawar, penyelesaian tidak dijamin KPEI; reguler dan tunai dijamin | cocok | https://www.idx.co.id/id/produk/mekanisme-dan-jam-perdagangan |
| Penyelesaian reguler T+2 dan uang pengganti bila efek tidak diserahkan | cocok (hanya disebut, angka tidak dipakai) | https://www.idx.co.id/id/produk/mekanisme-dan-jam-perdagangan |
| Pra-pembukaan berlaku untuk saham Papan Utama, Pengembangan, Ekonomi Baru | cocok (sesuai tabel halaman) | https://www.idx.co.id/id/produk/mekanisme-dan-jam-perdagangan |
| Jenis order lain dan validitas limit order | tak terverifikasi | (spesifikasi teknis anggota tidak dapat diakses) |
| FIX di BEI beserta versi dan sertifikasi | tak terverifikasi | petunjuk lama saja (Fact Book 2018): https://idx.co.id/media/4648/20181218_fb-2018.pdf |
| Trading halt tingkat indeks dan ambangnya | tak terverifikasi (halaman edukasi BEI sedang pemeliharaan) | https://rdis.idx.co.id/id/events/apa-itu-trading-halt |
| Perlakuan order terbuka saat suspensi atau penghentian | tak terverifikasi | (tidak dibaca) |
| Status pasar dan suspensi per emiten diumumkan di situs BEI | cocok | https://www2.idx.co.id/en/news/suspension |
| Kewajiban rekaman instruksi dan retensi | tak terverifikasi | (tidak dibaca) |

Catatan ini rujukan untuk perancang sistem dan analis, bukan nasihat keuangan, investasi, atau hukum.

## Verifikasi (2026-11-05)
Klaim yang dikutip dicek ke sumber resmi atau katalog. Isi praktik umum dalam catatan ditulis dari praktik umum, bukan dikutip dari standar.
- ISO 31000:2018: https://scc-ccn.ca/standardsdb/standards/8164398
- POJK 6/2024 (pembiayaan transaksi efek dan short selling; ada di pemeriksaan OJK): https://ojk.go.id/id/regulasi/Pages/Pembiayaan-Transaksi-Efek-Perusahaan-Efek-Bagi-Nasabah-dan-Transaksi-Short-Selling-Oleh-Perusahaan-Efek-POJK-6-Tahun-2024.aspx
