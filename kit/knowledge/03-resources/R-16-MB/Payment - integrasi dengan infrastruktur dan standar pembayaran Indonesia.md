---
node_id: met-pay-integrasi-mitra-penunjuk
node_para: resource
title: Payment - integrasi dengan infrastruktur dan standar pembayaran Indonesia (penunjuk ke catatan regulasi)
type: method
status: draf
source: asumsi
updated: 2026-11-03
verified: belum
summary: Penunjuk (bukan isi regulasi): kegiatan integrasi pembayaran, pertanyaan yang harus dijawab, catatan regulasi di kit yang dibaca beserta verified-nya, pola integrasi umum, dan daftar konfirmasi ke dokumen resmi.
part_of: [Payment dan ledger engineering]
relates: [Regulasi Bank Indonesia untuk PJP, Standar teknis dan keamanan SNAP versi 1.0.2, QRIS dan BI-FAST sebagai infrastruktur BI (penunjuk), PADG 23-15-2021 standar nasional open API pembayaran (SNAP), PBI 23-6-2021 penyedia jasa pembayaran, PBI 23-11-2021 standar nasional sistem pembayaran, UU 3 2011 tentang transfer dana, PADG 32 2025 pengaturan industri sistem pembayaran, QRIS - PADG 21-18-2019 standar nasional QR Code pembayaran, BI-FAST - PADG 17 2023 penyelenggaraan BI-Fast Payment, PBI 10 2025 pengaturan industri sistem pembayaran, PBI 2 2024 dan PADG 24 2024 keamanan sistem informasi dan ketahanan siber, Sistem analis - kontrak API contract-first, Skenario uji - normal anomaly dan abnormal flow, Manajemen risiko pihak ketiga dan alih daya TI, Backend - keamanan komunikasi data koneksi dan jaringan, Payment - peta alur pembayaran pelaku mesin status dan alur dana, Payment - idempotensi dan konsistensi untuk uang, Payment - rekonsiliasi tiga arah dan penyelesaian (settlement), Payment - keamanan data akun pembayaran kartu kunci dan kredensial mitra, Payment - operasi pemantauan insiden uang DR dan pengujian]
---
## Inti
- **Catatan ini hanya penunjuk**: tanpa pasal, tenggat, angka, atau rumus; baca dari catatan sumber setelah cek `verified`.
- **Cara pakai**: tentukan kegiatan, buka catatan yang ditunjuk, cek `verified`, catat id dan tanggalnya.
- **Catatan sumber punya batas sendiri**: standar API nasional memuat daftar "yang belum terkonfirmasi" (timeout, retry, SLA, rumus token); baca sebelum membangun.
- **Spesifikasi resmi mitra mengalahkan catatan ini.** Bila bertentangan, ikuti dokumen resmi dan perbarui catatan.
- **Aturan berlaku bergantung jenis dan paket izin** (bank, PJP non-bank, mitra); ditentukan compliance atau legal ([[Regulasi Bank Indonesia untuk PJP]]).
- **Regulasi bergerak cepat**; cek ulang sebelum mengandalkan.
- **Status `draf` dan `source: asumsi`**: pemetaan belum ditinjau compliance; klaim standar terbuka (EMVCo, ISO 20022) dicek sebagian.

## Detail
### Langkah memakai penunjuk
| Langkah | Isi |
|---|---|
| 1. Posisi | Kita bank, PJP non-bank, atau mitra? Paket izin apa? Mulai dari [[Regulasi Bank Indonesia untuk PJP]] |
| 2. Kegiatan | Pilih baris pada tabel di bawah |
| 3. Baca | Buka catatan yang ditunjuk; baca juga bagian "yang belum terkonfirmasi" |
| 4. Cek `verified` | Bertanggal berarti sudah dicocokkan sumber oleh catatan itu; `belum` berarti cocokkan sendiri |
| 5. Cocokkan ke dokumen resmi | Spesifikasi mitra, teks regulasi, portal developer |
| 6. Catat | Id catatan, tanggal `verified`, dokumen resmi, versi yang dipakai |
| 7. Ragu atau konflik | Eskalasi ke compliance atau legal ([[Manajemen risiko pihak ketiga dan alih daya TI]] untuk sisi mitra) |

### Tabel: kegiatan integrasi, pertanyaan, catatan yang dibaca
| Kegiatan integrasi | Pertanyaan (tanpa jawaban di sini) | Catatan yang dibaca |
|---|---|---|
| Menentukan boleh atau wajib terhubung ke suatu infrastruktur (kepesertaan, persetujuan) | Siapa yang boleh jadi peserta dan atas persetujuan apa? Apakah akses terkait klasifikasi penyelenggara? | [[QRIS dan BI-FAST sebagai infrastruktur BI (penunjuk)]], [[BI-FAST - PADG 17 2023 penyelenggaraan BI-Fast Payment]], [[PBI 10 2025 pengaturan industri sistem pembayaran]] |
| Merancang API pembayaran dengan bank atau penyelenggara lain | Standar API nasional apa yang mengikat dan untuk siapa? Apa peran pengelola standar? | [[PADG 23-15-2021 standar nasional open API pembayaran (SNAP)]], [[Standar teknis dan keamanan SNAP versi 1.0.2]], [[PBI 23-11-2021 standar nasional sistem pembayaran]] |
| Menandatangani permintaan, token akses, header wajib, kode respons | Rumus tanda tangan, header, masa berlaku token, dan kode respons apa yang ditetapkan? Apa yang masih belum pasti? | [[Standar teknis dan keamanan SNAP versi 1.0.2]] (bagian kewajiban kunci dan "yang belum terkonfirmasi") |
| Menangani timeout, retry, dan status tak pasti ke mitra | Apa batas waktu dan kebijakan ulang yang ditetapkan, atau tidak ditetapkan? Kapan transaksi dianggap sudah diaksep? | [[Standar teknis dan keamanan SNAP versi 1.0.2]] (celah timeout dan retry), [[UU 3 2011 tentang transfer dana]] (titik aksep, penolakan), [[Payment - idempotensi dan konsistensi untuk uang]] |
| Onboarding mitra: pertukaran kunci, daftar putih IP, URL callback | Proses administrasi mitra apa yang diwajibkan? Apa tanggung jawab kita atas mitra? | [[Standar teknis dan keamanan SNAP versi 1.0.2]] (administrasi mitra), [[PADG 32 2025 pengaturan industri sistem pembayaran]] (tata kelola mitra), [[Manajemen risiko pihak ketiga dan alih daya TI]] |
| Uji dan verifikasi penerapan dengan pengelola atau mitra | Bagaimana penerapan diverifikasi? Skenario uji apa yang disediakan, dan seberapa sering dievaluasi? | [[PADG 23-15-2021 standar nasional open API pembayaran (SNAP)]], [[Standar teknis dan keamanan SNAP versi 1.0.2]] (pendamping: skenario uji dan pedoman verifikasi), [[Skenario uji - normal anomaly dan abnormal flow]] |
| QRIS (pembayaran berbasis QR) | Siapa yang wajib memakai dan perlu persetujuan? Apa ketentuan biaya dan batas nominal, dan sumber yang saling berbeda? | [[QRIS - PADG 21-18-2019 standar nasional QR Code pembayaran]], [[QRIS dan BI-FAST sebagai infrastruktur BI (penunjuk)]] |
| BI-FAST | Syarat kepesertaan, kewajiban peserta, laporan, dan sanksi apa? Bagian mana yang belum terbaca? | [[BI-FAST - PADG 17 2023 penyelenggaraan BI-Fast Payment]], [[QRIS dan BI-FAST sebagai infrastruktur BI (penunjuk)]] |
| Titik komitmen transfer, penolakan, kompensasi, bukti | Kapan perintah dianggap diaksep? Wajib memberi tahu penolakan seperti apa? Siapa menanggung pembuktian? | [[UU 3 2011 tentang transfer dana]], [[Payment - desain ledger double-entry append-only]] |
| Rekonsiliasi dan penyelesaian dengan mitra | Apa yang diatur tentang pelaporan, pencatatan, dan ketahanan yang memengaruhi desain penyelesaian? | [[PADG 32 2025 pengaturan industri sistem pembayaran]], [[UU 3 2011 tentang transfer dana]], [[Payment - rekonsiliasi tiga arah dan penyelesaian (settlement)]] |
| Pelaporan gangguan atau insiden yang berasal dari integrasi | Kapan, ke siapa, dengan isi apa? Ada lebih dari satu aturan untuk satu kejadian? | [[PADG 32 2025 pengaturan industri sistem pembayaran]], [[PBI 2 2024 dan PADG 24 2024 keamanan sistem informasi dan ketahanan siber]], [[Payment - operasi pemantauan insiden uang DR dan pengujian]] |
| Menentukan kewajiban menurut jenis dan paket izin | Istilah lama (kategori izin) dipetakan ke istilah baru bagaimana, dan bagian aturan lama mana yang masih berlaku? | [[PBI 23-6-2021 penyedia jasa pembayaran]], [[PBI 10 2025 pengaturan industri sistem pembayaran]], [[Regulasi Bank Indonesia untuk PJP]] |
| Mengelola perubahan versi standar dan kontrak API | Versi mana yang berlaku sekarang, kapan berganti, dan siapa memberi tahu? | [[Standar teknis dan keamanan SNAP versi 1.0.2]] (versi dan riwayat), [[Regulasi Bank Indonesia untuk PJP]] (peringatan aturan berubah), [[Sistem analis - kontrak API contract-first]] |

### Status catatan yang ditunjuk (dibaca 2026-11-03 dari frontmatter; cek ulang sebelum dipakai)
| Catatan | status | source | verified |
|---|---|---|---|
| Standar teknis dan keamanan SNAP versi 1.0.2 | aktif | doc | 2026-10-30 |
| PADG 23-15-2021 standar nasional open API pembayaran (SNAP) | aktif | doc | 2026-10-30 |
| PBI 23-11-2021 standar nasional sistem pembayaran | aktif | doc | 2026-10-30 |
| PBI 23-6-2021 penyedia jasa pembayaran | aktif | doc | 2026-10-30 |
| UU 3 2011 tentang transfer dana | aktif | doc | 2026-10-30 |
| PADG 32 2025 pengaturan industri sistem pembayaran | aktif | doc | 2026-10-30 |
| PBI 10 2025 pengaturan industri sistem pembayaran | aktif | doc | 2026-10-30 |
| PBI 2 2024 dan PADG 24 2024 keamanan sistem informasi dan ketahanan siber | aktif | doc | 2026-10-30 |
| QRIS dan BI-FAST sebagai infrastruktur BI (penunjuk), QRIS - PADG 21-18-2019 standar nasional QR Code pembayaran, BI-FAST - PADG 17 2023 penyelenggaraan BI-Fast Payment | aktif | doc | 2026-10-30 |
| Regulasi Bank Indonesia untuk PJP | aktif | asumsi | 2026-10-30 |

Catatan: `verified` bertanggal pada sebuah catatan tidak berarti semua isinya final. Beberapa catatan di atas sendiri mencantumkan bagian yang belum terkonfirmasi (misalnya PDF standar tidak dibuka, ada sumber yang saling berbeda, atau teks perubahan belum dibaca). Baca bagian itu, bukan hanya frontmatter.

### Pola integrasi umum (praktik rekayasa, bukan isi regulasi)
#### 1. Gateway dan adapter per mitra
| Praktik | Alasan |
|---|---|
| Satu **adapter** per mitra atau per standar, di balik antarmuka internal yang stabil | Perubahan mitra tidak merambat ke ledger dan mesin status ([[Payment - peta alur pembayaran pelaku mesin status dan alur dana]]) |
| Model internal sendiri, pemetaan di tepi (anti-corruption layer) | Kode respons dan status mitra diterjemahkan ke status internal, bukan dipakai mentah |
| Tabel pemetaan kode respons ke kelas tindakan (sukses, gagal pasti, tak pasti, bisa diulang) | Retry yang aman hanya untuk kelas yang jelas; kelas tak pasti diselesaikan lewat inquiry status |
| Konfigurasi per mitra (URL, batas waktu, kunci) di luar kode | Ganti tanpa rilis ulang; nilai tidak dicatat di catatan, hanya nama variabel |
| Validasi header, skema, dan tanda tangan di gateway sebelum logika bisnis | Pesan cacat tidak menyentuh domain |

#### 2. Penandatanganan dan keamanan integrasi
- Rumus tanda tangan, header, dan token **diambil dari spesifikasi mitra atau standar yang berlaku**, bukan dari contoh blog atau ingatan. Untuk standar nasional, baca [[Standar teknis dan keamanan SNAP versi 1.0.2]] lalu cocokkan dengan dokumen resmi.
- Praktik penyimpanan kunci, rotasi, anti-replay, dan mTLS: [[Payment - keamanan data akun pembayaran kartu kunci dan kredensial mitra]] dan [[Backend - keamanan komunikasi data koneksi dan jaringan]].
- Contoh portal dan sandbox memuat kejanggalan (catatan sumber menyebut contoh yang salah): jangan menyalin contoh mentah ke produksi.

#### 3. Callback dan notifikasi
- Anggap callback **tidak dijamin sekali, tidak dijamin berurutan, dan bisa hilang**. Rancang: terima, validasi, catat, balas, proses asinkron.
- Status dari callback dicocokkan dengan inquiry status bila ada keraguan; transisi status lewat mesin status ([[Payment - idempotensi dan konsistensi untuk uang]]).
- Siapkan **jalur pengganti callback**: inquiry berkala untuk transaksi yang masih menggantung, dan rekonsiliasi harian sebagai jaring pengaman terakhir ([[Payment - rekonsiliasi tiga arah dan penyelesaian (settlement)]]).

#### 4. Sandbox dan uji sertifikasi dengan mitra
| Tahap | Isi |
|---|---|
| Sandbox mitra | Kredensial terpisah dari produksi; perilaku sandbox sering berbeda dari produksi, jadi daftar perbedaan dicatat |
| Simulator internal | Meniru mitra termasuk jawaban lambat, ganda, tak berurutan, dan salah ([[Payment - operasi pemantauan insiden uang DR dan pengujian]]) |
| Uji kontrak | Skema, header, dan kode respons dicek otomatis terhadap spesifikasi mitra |
| Uji fungsional resmi atau sertifikasi dari pengelola atau mitra | Skenario dan bukti mengikuti pedoman mitra; simpan hasil dan versi pedoman |
| Uji coba produksi terbatas | Nominal kecil, akun uji, pemantauan ketat, rencana mundur |
| Go-live | Daftar periksa: kredensial produksi, daftar putih IP, URL callback, batas, alarm, runbook |

Skenario normal, negatif, dan abnormal disusun bersama [[Skenario uji - normal anomaly dan abnormal flow]].

#### 5. Penanganan versi dan perubahan
- Catat **versi spesifikasi yang kita implementasikan** dan sumbernya (nama dokumen, versi, tanggal akses) di kontrak internal ([[Sistem analis - kontrak API contract-first]]).
- Pantau pengumuman mitra dan pengelola standar; masukkan perubahan ke register kewajiban dan jadwal uji regresi.
- Dukung **dua versi sementara** (adapter bisa berjalan paralel) bila mitra menjalankan masa transisi; matikan versi lama setelah mitra mengonfirmasi.
- Setiap perubahan integrasi di produksi tetap melewati proses rilis dan, bila berlaku, persetujuan pengembangan; apakah dan kapan, dibaca dari catatan regulasi yang ditunjuk, bukan diingat.

### Standar terbuka yang sering disebut (klaim teknis, dicek sebagian)
| Topik | Yang bisa dinyatakan | Batas |
|---|---|---|
| Format QR pembayaran | EMVCo menerbitkan spesifikasi QR pembayaran dalam dua mode, penyaji oleh pedagang dan penyaji oleh konsumen, untuk menyeragamkan format data (sumber EMVCo). Halaman BI tentang QRIS menyebut QRIS disusun dengan standar internasional EMVCo dan menyebut kedua mode | Struktur payload, tag, dan pemeriksa integritas ada di spesifikasi resmi; jangan menulis parser dari contoh. Muatan spesifik QRIS nasional dibaca dari pedoman resmi |
| ISO 20022 | Standar pesan keuangan dengan definisi pesan terdaftar dan dipublikasikan lewat situs resmi iso20022.org | **Tak terverifikasi**: halaman resmi menolak WebFetch (403), hanya ringkasan hasil pencarian. Apakah suatu jalur di Indonesia memakai pesan ISO 20022 **tidak diklaim di sini**; tanyakan ke dokumen operator jalur itu |

### Daftar konfirmasi ke dokumen resmi saat membangun
| Hal | Konfirmasi ke |
|---|---|
| Versi dan nomor dokumen standar API nasional yang berlaku sekarang, termasuk apakah ada pembaruan setelah catatan sumber dibuat | Portal developer pengelola standar dan PDF standar |
| Nilai batas waktu, kebijakan ulang, dan target waktu respons (catatan sumber menyatakan belum ditemukan) | Dokumen standar, panduan setelah login, dan mitra langsung |
| Masa berlaku token dan rumus tanda tangan yang tampak tidak konsisten pada sumber | PDF standar dan tim dukungan mitra |
| Daftar kode layanan dan kode respons untuk layanan yang kita pakai (saldo, debit, QR, VA, dan lain-lain) | Spesifikasi layanan terkait |
| Syarat kepesertaan, persetujuan, dan biaya untuk jalur transfer dan QR | Teks regulasi, operator jalur, dan BI |
| Kewajiban pelaporan, audit, uji pemulihan, dan lokasi data menurut paket izin kita | Teks regulasi dan compliance |
| Dampak aturan baru atau perubahan (hub mencatat beberapa aturan baru) | Compliance, legal, dan [[Regulasi Bank Indonesia untuk PJP]] |
| Format dan kewajiban bukti transaksi dan jejak waktu | [[UU 3 2011 tentang transfer dana]] dan legal |
| Perbedaan sandbox dan produksi, daftar putih IP, URL callback, kuota | Mitra |
| Apakah kerja sama kita dengan mitra perlu klausul tertentu (hak audit, subkontrak, laporan) | Legal dan [[Manajemen risiko pihak ketiga dan alih daya TI]] |

### Hal yang sengaja tidak ada di sini
Nomor pasal, tenggat, batas nominal, besar modal, rumus tanda tangan, nilai kedaluwarsa token, kode layanan, angka timeout, dan isi kewajiban lain. Ambil dari catatan sumber yang `verified` bertanggal, lalu rujuk teks resmi.

### Anti-pattern
Mengutip angka atau pasal dari catatan ini atau dari ingatan; memakai catatan yang `verified: belum` sebagai kriteria tanpa mencocokkan ke teks resmi; menganggap catatan ringkasan portal sama dengan PDF standar; menyalin contoh dari portal atau blog ke produksi; memakai kode respons mitra mentah sebagai status internal; menganggap callback pasti datang; melewati uji sertifikasi karena "sandbox sudah lulus"; tidak mencatat versi spesifikasi yang diimplementasikan; menyimpulkan kewajiban sendiri tanpa menentukan jenis dan paket izin.

### Kapan jangan
- Butuh isi kewajiban: baca catatan regulasi sumbernya.
- Butuh menentukan regulasi yang berlaku atau menafsirkan konflik antar-aturan: compliance atau legal.
- Butuh desain alur dan status transaksi: [[Payment - peta alur pembayaran pelaku mesin status dan alur dana]].
- Butuh kepastian kepatuhan: pihak berwenang; catatan ini tidak membuktikan kepatuhan.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| Status, source, dan verified catatan regulasi yang ditunjuk | tak terverifikasi ke sumber resmi (sengaja; dibaca dari frontmatter kit pada tanggal ini, data internal, perlu dibaca ulang) | Berkas catatan di knowledge\03-resources\regulasi-bi-pjp |
| Pemetaan kegiatan ke catatan (topik di tiap baris) | tak terverifikasi ke sumber resmi (pemetaan dari isi catatan yang dibaca penuh: standar teknis, QRIS dan BI-FAST, PADG SNAP, PBI PJP, PBI standar nasional, UU transfer dana, PADG 32/2025, hub; belum ditinjau pemilik regulasi) | - |
| EMVCo menerbitkan spesifikasi QR pembayaran dalam mode penyaji pedagang dan penyaji konsumen untuk menyeragamkan format data QR pembayaran | cocok | https://www.emvco.com/emv-technologies/qr-codes/ |
| Halaman BI: QRIS disusun dengan standar internasional EMVCo dan memuat mode MPM dan CPM | cocok (halaman BI dibaca; kelengkapan isi QRIS nasional tidak dicek) | https://www.bi.go.id/id/fungsi-utama/sistem-pembayaran/ritel/kanal-layanan/qris/default.aspx |
| ISO 20022: definisi pesan terdaftar dan dipublikasikan di iso20022.org; tidak ada otoritas sertifikasi resmi | tak terverifikasi (WebFetch ke iso20022.org/about-iso-20022, iso20022.org/faq, dan iso.org/standard/81060.html ditolak 403; hanya ringkasan hasil pencarian, sumber sekunder, tidak cukup) | https://www.iso20022.org/iso-20022-message-definitions (muncul di hasil pencarian, tidak dibuka) |
| Adopsi ISO 20022 atau EMVCo pada jalur tertentu di Indonesia (selain pernyataan halaman BI untuk QRIS di atas) | tak terverifikasi (sengaja tidak diklaim) | - |
| Pola adapter, callback tak terjamin, simulator, sandbox, versi paralel | praktik umum, bukan klaim sumber | - |
| Isi, angka, dan pasal regulasi | tak dikutip dan tak dicek di catatan ini; ada di catatan sumber | - |

Catatan ini rujukan metode (penunjuk), bukan nasihat hukum atau pernyataan kepatuhan.

## Verifikasi (2026-11-05): belum
ISO 20022 sudah cocok. SNAP versi 1.0.2, BI-FAST, dan PADG 17, 21/18, 23/15/2021 belum dicek ke dokumen resmi BI atau ASPI. Sumber SNAP yang ditemukan hanya paket komunitas.
Status `verified` tetap belum sampai alasan ini tertutup.

## Verifikasi (2026-11-06): pembaruan
Pembaruan: ISO 20022, SNAP versi 1.0.2, dan BI-FAST sudah dicek. Yang masih belum: PADG 17 dan PADG 23/15/2021 belum dicek ke dokumen resmi.

## Verifikasi (2026-11-06): pembaruan lanjutan
Pembaruan (2026-11-06): koreksi. Klaim pembaruan sebelumnya bahwa SNAP versi 1.0.2 sudah dicek tidak didukung. Pencarian hanya menemukan Standar Teknis dan Keamanan versi 1.0.1 (disebut artikel akademik) dan versi 1.0.2 hanya dari paket pihak ketiga. Dokumen spesifikasi resmi belum dibuka: https://www.bi.go.id/id/layanan/Standar/SNAP dan https://www.bi.go.id/id/layanan/Standar/SNAP/Documents/SNAP_Pedoman_Tata_Kelola.pdf.

Pembaruan (2026-11-06): ISO 20022 didukung sebagian. Katalog definisi pesan dan proses registrasi ada di iso20022.org (https://www.iso20022.org/iso-20022-message-definitions); ISO 20022-7 mengatur registrasi (https://standards.iteh.ai/catalog/standards/iso/6ea8722c-46a0-476c-9c96-34a5cb411094/iso-20022-7-2026). Klaim "tidak ada otoritas sertifikasi resmi" belum ditemukan sumbernya dan belum diverifikasi.

Pembaruan (2026-11-06): BI-FAST. PADG 17/2023 ada dan berstatus Berlaku di bi.go.id (https://www.bi.go.id/id/publikasi/peraturan/Pages/PADG_172023.aspx). Halaman itu tidak mencantumkan perubahan, tetapi sumber sekunder menyebut perubahan sesudahnya: PADG 14/2025 (30 Juni 2025) dan PADG 3/2026 (berlaku 31 Maret 2026, https://www.bi.go.id/id/publikasi/peraturan/Pages/PADG_032026.aspx). Catatan BI-FAST perlu dicocokkan ke teks konsolidasi sebelum dipakai.

Pembaruan (2026-11-06): keberadaan regulasi yang dirujuk ada dan judulnya cocok dengan nomornya di sumber BI atau BPK: PBI 23/6/2021 PJP (https://www.bi.go.id/id/publikasi/peraturan/Pages/PBI_230621.aspx); PBI 23/11/2021 standar nasional (https://www.bi.go.id/id/publikasi/peraturan/Pages/PBI_231121.aspx); PADG 23/15/2021 SNAP (https://www.bi.go.id/elicensing/helps/PADG_231521_SNAP.pdf); PBI 2/2024 (https://www.bi.go.id/id/publikasi/peraturan/Pages/PBI_022024.aspx) dan PADG 24/2024 (https://www.bi.go.id/id/publikasi/peraturan/Pages/PADG_242024.aspx); PBI 10/2025 (https://www.bi.go.id/id/publikasi/peraturan/Pages/PBI_102025.aspx) dan PADG 32/2025 (https://www.bi.go.id/id/publikasi/peraturan/Pages/PADG_322025.aspx); PADG 21/18/2019 QRIS (https://www.bi.go.id/id/publikasi/peraturan/Pages/padg_211819.aspx); UU 3/2011 transfer dana, ditetapkan 23 Maret 2011 dan berlaku (https://peraturan.bpk.go.id/Home/Details/39133/uu-no-3-tahun-2011). Isi pasal tidak diperiksa.

Catatan perubahan dari sumber sekunder (belum dibuka teksnya): PADG 24/2024 disebut diubah PADG 29/2026; PADG 21/18/2019 disebut diubah beberapa kali (PADG 23/8/2021, PADG 24/1/2022, PADG 3/2025); FAQ resmi PADG 32/2025 keliru menulis nomor 35.

Belum: pemetaan kegiatan ke catatan (ditinjau compliance), isi pasal dan teks perubahan, versi SNAP yang dipakai, dan status catatan internal yang ditunjuk (data kit, bukan sumber resmi). Status tetap belum.

## Verifikasi (2026-11-06): SNAP 1.0.2
Pembaruan (2026-11-06): pengumuman di halaman beranda SNAP Developer Site (apidevportal.aspi-indonesia.or.id, operator ASPI) menyatakan spesifikasi SNAP, standar teknis dan keamanan, serta standar data dan spesifikasi teknis telah direvisi menjadi versi 1.0.2 September 2024. Klaim versi 1.0.2 dengan demikian cocok dengan sumber resmi operator. Koreksi atas pembaruan lain di catatan ini yang menyebut versi 1.0.2 tidak didukung: pencarian sebelumnya tidak memuat pengumuman tersebut.

## Verifikasi (2026-11-06): pembaruan lanjutan (3)
Pembaruan (2026-11-06): dua tanggal PADG yang dirujuk catatan ini kini dicocokkan ke teks PDF resmi BI. PADG 24/2024 ditetapkan 31 Desember 2024 dan mulai berlaku pada tanggal ditetapkan (Pasal 66), sehingga klaim 31 Januari 2025 tidak didukung teks BI. PADG 29/2026 ditetapkan 25 September 2026 dan mengubah PADG 24/2024 (Pasal II). Isi PADG 17/2023 dan PADG 23/15/2021, serta timeout, retry, dan SLA SNAP, belum dicek ke teks resmi. `verified` tetap belum.

| Klaim | Hasil | Sumber |
|---|---|---|
| PADG 24/2024 ditetapkan 31 Des 2024; mulai berlaku pada tanggal ditetapkan | cocok (teks PDF BI, Pasal 66) | https://www.bi.go.id/id/publikasi/peraturan/Documents/PADG_242024.pdf |
| PADG 29/2026 ditetapkan 25 Sep 2026; mengubah PADG 24/2024 | cocok (teks PDF BI) | https://www.bi.go.id/id/publikasi/peraturan/Documents/PADG-292026.pdf |

## Status (2026-11-06)
Dilewati atas permintaan pemilik. Tetap `verified: belum` dan tidak dihapus: catatan ini masih dirujuk 6 catatan lain, jadi belum ada dasar penghapusan (aturan H24 mensyaratkan tidak ada keterkaitan sama sekali). Penghapusan hanya dilakukan setelah pemilik mengonfirmasi secara eksplisit.
