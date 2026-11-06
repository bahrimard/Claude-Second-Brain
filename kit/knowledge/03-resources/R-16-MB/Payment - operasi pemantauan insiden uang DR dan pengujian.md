---
node_id: met-pay-operasi-testing
node_para: resource
title: Payment - operasi, pemantauan, insiden uang, pemulihan bencana, dan pengujian sistem pembayaran
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-06
summary: Operasi sistem pembayaran: pemantauan per jalur, SLO dan alarm, insiden yang menggerakkan uang dan hentikan pembayaran, jadwal harian, DR dan konsistensi ledger, runbook, pengujian, rilis tanpa kehilangan transaksi.
part_of: [Payment dan ledger engineering]
relates: [SRE dan observabilitas (SLI SLO alert postmortem), BCP dan DR (BIA RTO-RPO strategi latihan), CI-CD dan manajemen rilis, DBA - replikasi high availability dan failover, DBA - backup restore PITR dan uji pemulihan, DBA - respons insiden database dan pemulihan, Skenario uji - normal anomaly dan abnormal flow, Strategi pengujian - piramida dan teknik desain tes, Backend - konkurensi resiliensi dan transaksi, Backend - kapan sinkron kapan asinkron kapan masuk antrean, Backend - message broker - memilih memakai dan mengamankan, Sistem analis - kontrak API contract-first, PADG 32 2025 pengaturan industri sistem pembayaran, PBI 2 2024 dan PADG 24 2024 keamanan sistem informasi dan ketahanan siber, Payment - peta alur pembayaran pelaku mesin status dan alur dana, Payment - desain ledger double-entry append-only, Payment - idempotensi dan konsistensi untuk uang, Payment - rekonsiliasi tiga arah dan penyelesaian (settlement), Payment - sengketa refund reversal dan chargeback, Payment - kontrol fraud risiko dan limit transaksi, Payment - keamanan data akun pembayaran kartu kunci dan kredensial mitra, Payment - integrasi dengan infrastruktur dan standar pembayaran Indonesia]
---
#rto-rpo
## Inti
- **Sistem pembayaran dioperasikan seperti sistem yang menggerakkan uang.** Sehat berarti uang sampai tujuan dan buku sama dengan kenyataan.
- **Pantau transaksi tertahan atau status tak pasti, bukan hanya galat.** Yang menggantung berjam-jam paling berbahaya.
- **Alarm pada gejala berdampak ke pelanggan atau uang**, dan setiap alarm punya runbook.
- **Kebijakan "hentikan pembayaran" tertulis**: siapa berwenang, pemicu, cara pulih. Menghentikan lebih murah daripada menggerakkan uang salah.
- **Setelah failover, buktikan ledger konsisten sebelum membuka pembayaran.** RPO dan RTO dibuktikan lewat latihan.
- **Uji yang tidak nyaman paling penting**: pesan ulang, timeout, jawaban ganda, rekonsiliasi data kotor.
- **Rilis tidak boleh menghilangkan atau menggandakan transaksi berjalan.** Praktik umum; sebagian klaim sumber belum dicek (lihat Jejak verifikasi).

## Detail
### Pemantauan sistem pembayaran
| Sinyal | Yang diukur | Mengapa penting |
|---|---|---|
| Tingkat keberhasilan per jalur | Sukses, gagal pasti, tak pasti, per mitra, produk, dan kanal | Satu jalur turun bisa tertutup rata-rata keseluruhan |
| Latensi | Per tahap (terima, validasi, kirim ke mitra, respons mitra, ke ledger); persentil, bukan rata-rata; pisahkan sukses dari galat | Galat lambat lebih merusak daripada galat cepat |
| **Transaksi tertahan atau tak pasti** | Jumlah dan umur per status (diproses, menunggu mitra, perlu inquiry) | Uang bergerak tapi status belum jelas |
| Antrean | Kedalaman, umur pesan tertua, jumlah di antrean surat mati ([[Backend - message broker - memilih memakai dan mengamankan]]) | Pesan macet = pembayaran macet |
| Callback | Tingkat tanda tangan gagal, keterlambatan, duplikat | Indikasi mitra bermasalah atau serangan |
| **Umur break rekonsiliasi** | Jumlah, nilai, dan umur selisih terbuka per mitra ([[Payment - rekonsiliasi tiga arah dan penyelesaian (settlement)]]) | Selisih menua menjadi kerugian atau temuan |
| Saldo dan likuiditas | Saldo rekening mitra atau dana penampung terhadap kebutuhan penyelesaian | Pembayaran gagal karena dana kurang |
| Ledger | Selisih debit-kredit (harus nol), entri yatim, batch tak seimbang ([[Payment - desain ledger double-entry append-only]]) | Pelanggaran invarian adalah insiden |
| Idempotensi | Tingkat duplikasi permintaan, konflik kunci, parameter berbeda untuk kunci sama ([[Payment - idempotensi dan konsistensi untuk uang]]) | Lonjakan = klien salah atau serangan |
| Fraud dan limit | Penolakan karena limit, skor risiko, pola tak biasa ([[Payment - kontrol fraud risiko dan limit transaksi]]) | Sinyal penyalahgunaan |
| Saturasi | CPU, koneksi basis data, thread, kuota mitra | Degradasi sebelum penuh |

Empat sinyal dasar (latensi, lalu lintas, galat, saturasi) dan prinsip "alarm pada gejala, bukan sebab" dibahas di [[SRE dan observabilitas (SLI SLO alert postmortem)]]; di sini ditambah sinyal khusus uang di atas. Jangan menaruh data kartu atau PII di metrik, log, atau jejak ([[Payment - keamanan data akun pembayaran kartu kunci dan kredensial mitra]]).

### SLO dan alarm
| Hal | Praktik |
|---|---|
| SLO | Ditetapkan per jalur dan per tujuan pengguna, misalnya persentase transaksi yang mencapai status akhir dalam batas waktu tertentu. **Angka ditentukan bisnis dan mitra**, bukan di catatan ini |
| Status akhir | SLO dihitung sampai status akhir yang sah, bukan sampai respons HTTP |
| Alarm | Per gejala: keberhasilan turun, tertahan melampaui umur tertentu, antrean tumbuh, break menua, selisih ledger tidak nol |
| Tingkat | Halaman (butuh tindakan segera dan manusia) lawan tiket (dikerjakan jam kerja); alarm yang hanya butuh respons robotik diotomasi |
| Pemilik | Setiap alarm punya pemilik dan runbook; alarm tanpa runbook diperbaiki atau dihapus |
| Anggaran galat | Dipakai untuk memutuskan kecepatan rilis versus stabilitas |
| Alarm regulator | Jam mulai insiden dicatat sejak "diketahui"; kewajiban pelaporan insiden dan gangguan dibaca di [[PADG 32 2025 pengaturan industri sistem pembayaran]] dan [[PBI 2 2024 dan PADG 24 2024 keamanan sistem informasi dan ketahanan siber]] (cek `verified`, jangan diingat) |

### Insiden yang menggerakkan uang
Insiden pembayaran berbeda dari insiden layanan biasa: **salah bertindak bisa memindahkan uang secara permanen**. Aturan emas: pastikan dulu apa yang terjadi pada uang, baru perbaiki sistem.

| Langkah | Isi |
|---|---|
| Deteksi dan deklarasi | Satu pemimpin insiden, satu saluran, satu catatan waktu ([[DBA - respons insiden database dan pemulihan]] untuk pola respons) |
| Putuskan: hentikan atau lanjut | Pakai kebijakan di bawah |
| Batasi | Tutup jalur bermasalah, matikan konsumer, putuskan mitra, bekukan batch; **jangan** mengulang massal sebelum memahami |
| Hitung dampak uang | Daftar transaksi terdampak per status (sukses di mitra tanpa catat, catat tanpa sukses di mitra, ganda, tertahan) |
| Pulihkan | Koreksi lewat entri pembalik dan perintah resmi, bukan mengubah catatan lama ([[Payment - desain ledger double-entry append-only]]) |
| Rekonsiliasi | Cocokkan dengan mitra sebelum menyatakan selesai ([[Payment - rekonsiliasi tiga arah dan penyelesaian (settlement)]]) |
| Komunikasi | Internal, mitra, dan pelanggan bila perlu; pelaporan regulator sesuai kewajiban yang dibaca dari catatan regulasi |
| Pascainsiden | Tinjauan tanpa menyalahkan, tindakan korektif, pembaruan runbook dan uji |

#### Kebijakan "hentikan pembayaran"
| Unsur | Isi |
|---|---|
| Tingkat | Hentikan satu jalur, satu mitra, satu produk, hanya pembayaran keluar, atau semua. Rancang saklar granular dari awal |
| Pemicu contoh | Selisih ledger tidak nol, lonjakan transaksi ganda, lonjakan penolakan tak wajar, dugaan kompromi kredensial, mitra melaporkan kesalahan massal, DR sedang berlangsung |
| Wewenang | Daftar orang dan peran yang boleh menghentikan tanpa persetujuan lain; yang boleh melanjutkan lebih sedikit dan butuh bukti |
| Perilaku saat berhenti | Permintaan baru ditolak dengan kode yang jelas atau diantre sesuai produk; transaksi yang sudah berjalan diselesaikan atau ditahan sesuai aturan; **pembayaran masuk tetap dicatat** supaya tidak ada dana tanpa jejak |
| Pemulihan | Daftar periksa: sebab dipahami, ledger seimbang, rekonsiliasi dengan mitra bersih, uji kecil lolos, persetujuan pemilik, buka bertahap (nominal atau persentase kecil dahulu) |
| Latihan | Saklar diuji berkala di staging dan di produksi terkontrol, supaya terbukti bekerja |

### Jadwal harian dan kalender operasi
| Kegiatan | Isi | Catatan |
|---|---|---|
| Cut-off | Batas waktu penerimaan untuk diproses di siklus tertentu | Zona waktu dan hari libur eksplisit; transaksi sekitar cut-off diuji |
| Penutupan buku | Menutup periode ledger, menghasilkan saldo penutup dan laporan | Setelah ditutup, koreksi lewat entri periode berjalan atau prosedur penyesuaian, bukan edit mundur |
| Batch penyelesaian | Pengiriman dan penerimaan berkas atau perintah penyelesaian dengan mitra | Idempotensi per batch, checksum, dan nama berkas unik ([[Payment - rekonsiliasi tiga arah dan penyelesaian (settlement)]]) |
| Rekonsiliasi harian | Cocokkan ledger, catatan internal, dan laporan mitra | Hasil dan break dilaporkan pagi hari |
| Pembersihan | Kedaluwarsa kunci idempotensi, arsip log, rotasi kunci terjadwal | Jangan menghapus data yang masih dibutuhkan bukti atau retensi |
| Pelaporan | Laporan berkala ke regulator, mitra, dan manajemen | Kalender kewajiban dibaca dari catatan regulasi dan register kewajiban |
| Pemeriksaan pagi | Daftar periksa: batch semalam, antrean, tertahan, break, saldo penampung, sertifikat yang akan kedaluwarsa | Dengan pemilik harian (on-call) |

Pekerjaan terjadwal harus **idempoten dan dapat diulang** serta punya pemantauan "tidak jalan" (alarm bila batch tidak muncul), bukan hanya "jalan lalu gagal" ([[Backend - konkurensi resiliensi dan transaksi]]).

### Pemulihan bencana untuk sistem pembayaran
| Hal | Praktik |
|---|---|
| RPO dan RTO | **Ditentukan bisnis** per layanan (pembayaran keluar, masuk, ledger, rekonsiliasi), mempertimbangkan kewajiban regulasi yang dibaca dari catatan ([[PADG 32 2025 pengaturan industri sistem pembayaran]], [[Standar teknis dan keamanan SNAP versi 1.0.2]]) dan perjanjian mitra |
| Strategi | Replikasi dan failover ([[DBA - replikasi high availability dan failover]]), cadangan dan restore ([[DBA - backup restore PITR dan uji pemulihan]]), rencana kelangsungan ([[BCP dan DR (BIA RTO-RPO strategi latihan)]]) |
| Konsistensi ledger setelah failover | **Replikasi asinkron berarti ada jendela data hilang.** Rancang agar transaksi di jendela itu bisa ditemukan kembali: catatan di sisi mitra, antrean, dan rekonsiliasi |
| Urutan buka | 1) Stop pembayaran keluar, 2) pastikan primer baru benar-benar satu-satunya penulis (cegah dua penulis), 3) cek invarian ledger, 4) rekonsiliasi dengan mitra untuk jendela kritis, 5) buka masuk, 6) buka keluar bertahap |
| Status tak pasti | Transaksi yang statusnya tak pasti saat bencana diselesaikan lewat inquiry ke mitra, bukan dikirim ulang buta ([[Payment - idempotensi dan konsistensi untuk uang]]) |
| Mitra dan jaringan | Jalur ke mitra dari lokasi DR: IP keluar, daftar putih IP, sertifikat, URL callback sudah terdaftar dan diuji |
| Kunci dan rahasia | Akses KMS atau HSM dan secret manager dari lokasi DR diuji ([[Payment - keamanan data akun pembayaran kartu kunci dan kredensial mitra]]) |
| Latihan | Latihan berkala dengan skenario nyata (basis data primer mati, mitra tak terjangkau, antrean hilang); ukur RPO dan RTO aktual, catat transaksi yang harus direkonsiliasi, perbaiki runbook |
| Dokumentasi | Hasil latihan jadi bukti; kewajiban uji dan lokasi DR dibaca dari catatan regulasi, bukan diingat |

### Runbook
| Runbook minimum | Isi |
|---|---|
| Mitra tidak merespons atau lambat | Cek status mitra, buka sirkuit, alihkan ke jalur lain bila ada, inquiry untuk yang tertahan, komunikasi |
| Transaksi tertahan menumpuk | Identifikasi status dan umur, jalankan inquiry massal terkendali, jangan kirim ulang tanpa kunci idempotensi |
| Lonjakan transaksi ganda | Hentikan jalur, telusuri kunci idempotensi dan antrean, hitung dampak, pembalikan |
| Selisih ledger tidak nol | Hentikan penutupan buku dan pembayaran keluar sesuai kebijakan, cari entri yatim atau batch tak seimbang |
| Break rekonsiliasi menua | Klasifikasi, pemilik, tindakan koreksi, eskalasi ([[Payment - rekonsiliasi tiga arah dan penyelesaian (settlement)]]) |
| Kredensial bocor atau tanda tangan massal salah | Putar rahasia, cabut, periksa akses, libatkan keamanan |
| Saldo penampung hampir habis | Tambah dana, tahan pembayaran keluar tertentu |
| Failover | Urutan buka di atas |
| Rilis bermasalah | Mundur atau maju, kondisi transaksi yang sedang berjalan |
| Sengketa atau pengembalian massal | [[Payment - sengketa refund reversal dan chargeback]] |

Setiap runbook: pemicu, pemilik, langkah, cara verifikasi, kapan eskalasi, dan tanggal terakhir diuji. Runbook yang tidak pernah dilatih dianggap belum ada.

### Pengujian sistem pembayaran
#### Lapisan dan jenis
| Uji | Yang dibuktikan | Cara |
|---|---|---|
| Uji unit dan properti pada ledger | Setiap jurnal seimbang, saldo = jumlah entri, tidak ada entri yang diubah | Uji berbasis properti dan data acak berpenanda sintetis |
| **Simulator mitra** | Perilaku mitra: sukses, gagal, lambat, ganda, tak berurutan, tanda tangan salah, jawaban kosong | Layanan tiruan yang dapat diprogram; dipakai di CI dan lingkungan uji |
| **Uji kontrak** | Skema, header, kode respons sesuai spesifikasi mitra | Otomatis terhadap spesifikasi yang kita catat versinya ([[Payment - integrasi dengan infrastruktur dan standar pembayaran Indonesia]], [[Sistem analis - kontrak API contract-first]]) |
| Uji skenario normal, negatif, abnormal | Alur sukses, validasi gagal, dana kurang, limit, serta kondisi tak lazim | Disusun menurut [[Skenario uji - normal anomaly dan abnormal flow]] dan strategi di [[Strategi pengujian - piramida dan teknik desain tes]] |
| **Uji idempotensi dan ulang pesan** | Permintaan sama dikirim berkali-kali, bersamaan, atau parameter berbeda untuk kunci sama tidak menggandakan efek | Kirim paralel; periksa ledger dan mitra |
| **Uji timeout dan status tak pasti** | Timeout sebelum, sesudah, dan di tengah mitra memproses; sistem masuk status tak pasti lalu pulih lewat inquiry | Simulator menunda atau menjatuhkan respons pada titik berbeda |
| Uji callback | Duplikat, terlambat, tak berurutan, status mundur, tanda tangan palsu | Simulator mengirim; mesin status menolak transisi tidak sah |
| **Uji rekonsiliasi** | Cocok penuh, selisih jumlah, selisih status, transaksi hanya di satu sisi, berkas ganda, format berubah | Berkas mitra sintetis; hasil break sesuai ekspektasi |
| Uji lintas hari dan cut-off | Transaksi sekitar tengah malam, hari libur, penutupan buku, zona waktu | Jam dapat dikendalikan dalam uji |
| Uji beban | Kapasitas, antrean, kuota mitra, perilaku saat lonjakan | Beban realistis bentuk lonjakan; mitra disimulasikan, bukan ditembak langsung |
| Uji kekacauan terkendali | Hasil bila komponen gagal (basis data, antrean, mitra, jaringan) | Hipotesis kondisi mantap, eksperimen kecil, ledakan terbatas, bisa dihentikan, diulang bertahap |
| Uji DR dan failover | RPO dan RTO aktual; ledger konsisten setelah pindah | Latihan terjadwal, dicatat |
| Uji keamanan | Tanda tangan, replay, kebocoran log, rotasi kunci | [[Payment - keamanan data akun pembayaran kartu kunci dan kredensial mitra]] |
| Uji regresi pemetaan status dan kode respons | Perubahan versi mitra tidak mengubah arti status | Tabel pemetaan diuji otomatis |

Pernyataan uji idempotensi dan ulang pesan, timeout, serta rekonsiliasi selalu diperiksa pada **keadaan akhir ledger dan keadaan di sisi mitra**, bukan hanya kode respons.

#### Data uji sintetis
- **Tanpa data nyata**: nomor kartu, rekening, nama, dan telepon dibangkitkan (nilai uji yang diterbitkan penyedia untuk sandbox bila ada). Dilarang menyalin data produksi ke lingkungan uji; bila terpaksa, anonimkan dan batasi akses.
- Tandai data sintetis secara eksplisit (awalan, rentang khusus) agar tidak tercampur dan bisa dibersihkan.
- Bangkitkan skenario dari katalog: nominal batas, nominal sangat kecil dan sangat besar, mata uang atau pembulatan, nama dengan karakter khusus, referensi ganda.
- Sandbox mitra punya perilaku berbeda dari produksi; catat perbedaannya dan jangan mengambil kesimpulan kinerja dari sandbox.
- Kredensial uji terpisah dari produksi; tidak ada kredensial produksi di lingkungan uji.

#### Pengujian pasca-rilis dan di produksi
- Transaksi uji terbatas dengan akun uji dan nominal kecil, tercatat dan dibersihkan.
- **Pemantauan sintetis**: transaksi buatan berkala per jalur untuk mendeteksi masalah sebelum pelanggan.
- Rekonsiliasi harian sebagai uji berkelanjutan bahwa buku dan kenyataan sama.

### Peralihan rilis tanpa kehilangan transaksi
| Risiko | Praktik |
|---|---|
| Transaksi di tengah proses saat penyebaran | Kuras (drain) instans lama: hentikan menerima, selesaikan yang berjalan, lalu matikan; konsumer antrean memakai pengakuan setelah proses selesai |
| Perubahan skema yang tidak kompatibel | Pola perluas lalu kerutkan (expand and contract): versi lama dan baru berjalan bersamaan; migrasi data bertahap ([[DBA - perubahan skema migrasi data dan upgrade versi]]) |
| Pesan format lama di antrean | Konsumer menerima dua versi pesan selama transisi |
| Rilis mengubah status atau pemetaan kode respons | Uji regresi, rilis bertahap (canary), lalu dipantau per jalur |
| Perubahan konfigurasi mitra (URL, kunci) | Rotasi dua kunci aktif; ubah di jam sepi; saklar untuk kembali |
| Mundur (rollback) | Rencana mundur yang tidak menghilangkan data baru; uji mundur di staging; keputusan "maju lebih aman" didokumentasikan |
| Jendela rilis | Hindari sekitar cut-off, penutupan buku, dan batch penyelesaian |
| Dua penulis | Pastikan hanya satu versi yang menjalankan pekerjaan terjadwal pada satu waktu |
| Persetujuan regulator atau mitra | Apakah perubahan perlu persetujuan atau pemberitahuan dibaca dari catatan regulasi dan perjanjian mitra; catatan rilis menandai perubahan yang butuh itu ([[CI-CD dan manajemen rilis]]) |
| Verifikasi | Daftar periksa pasca-rilis: tingkat keberhasilan, tertahan, antrean, ledger seimbang, rekonsiliasi |

Proses rilis umum dan canary dibahas di [[CI-CD dan manajemen rilis]]; dua penulis dan konkurensi di [[Backend - konkurensi resiliensi dan transaksi]].

### Anti-pattern
Dasbor hanya "server hidup" tanpa transaksi tertahan; alarm pada setiap galat teknis sehingga diabaikan; mengirim ulang massal saat insiden tanpa kunci idempotensi; memperbaiki ledger dengan edit langsung; tidak ada saklar hentikan pembayaran atau tidak pernah diuji; failover tanpa memeriksa dua penulis dan tanpa rekonsiliasi; RPO dan RTO tertulis tapi tak pernah dilatih; menguji hanya jalur sukses; sandbox dianggap sama dengan produksi; menyalin data produksi ke lingkungan uji; rilis di sekitar cut-off; runbook usang; pekerjaan terjadwal yang gagal diam-diam.

### Kapan jangan
- Sistem belum menggerakkan uang nyata: sederhanakan, tetapi tetap pasang invarian ledger, uji idempotensi, dan rekonsiliasi.
- Butuh kewajiban pelaporan, uji DR, atau lokasi data: baca catatan regulasi yang ditunjuk dan cek `verified`; catatan ini tidak mengutipnya.
- Butuh angka SLO, RPO, RTO: keputusan bisnis dan perjanjian mitra, bukan dari catatan ini.
- Uji kekacauan di produksi sebelum ada pemantauan, saklar, dan runbook: tunda.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| Empat sinyal emas (latensi, lalu lintas, galat, saturasi); latensi galat dipisah dari sukses; fokus alarm pada gejala; halaman harus jarang, mendesak, dan dapat ditindaklanjuti; alarm yang hanya butuh respons robotik jangan jadi halaman | cocok | https://sre.google/sre-book/monitoring-distributed-systems/ |
| Prinsip rekayasa kekacauan: hipotesis kondisi mantap, variasi peristiwa nyata, otomasi, perkecil radius ledakan (juga menyebut eksperimen di produksi) | cocok | https://principlesofchaos.org/ |
| Kunci idempotensi menyimpan hasil permintaan pertama (termasuk galat), parameter berbeda untuk kunci sama ditolak, kunci dapat dipangkas setelah minimal 24 jam; contoh API satu penyedia, bukan standar | cocok | https://docs.stripe.com/api/idempotent_requests |
| NIST SP 800-34 Rev. 1 (Mei 2010, diperbarui November 2010) sebagai panduan perencanaan kontingensi; definisi RTO, RPO, MTD | tak terverifikasi (halaman abstrak terbaca tanpa definisi; PDF tidak dibaca; definisi RPO dan RTO ditulis sebagai praktik umum) | https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final |
| Pola pemantauan transaksi tertahan, SLO sampai status akhir, saklar hentikan pembayaran, urutan buka setelah failover, jadwal harian, runbook, jenis uji, data sintetis, rilis tanpa kehilangan transaksi, expand and contract, drain | praktik umum, bukan klaim sumber | - |
| Replikasi asinkron memberi jendela kehilangan data pada failover | praktik umum; mekanisme per produk dicek di catatan replikasi (DBA - replikasi high availability dan failover) | - |
| Kewajiban pelaporan insiden dan gangguan, uji DR, lokasi data, persetujuan pengembangan, dan retensi bagi PJP | tidak dikutip di sini; ada di catatan regulasi yang ditunjuk (status `verified` dibaca dari frontmatter masing-masing) | - |

Catatan ini rujukan metode, bukan nasihat hukum atau pernyataan kepatuhan.

## Verifikasi (2026-11-05): belum
PADG 24/2024, PADG 32/2025, dan PBI 2/2024 sudah ada. Rujukan SNAP versi 1.0.2 belum dicek ke dokumen resmi.
Status `verified` tetap belum sampai alasan ini tertutup.

## Verifikasi (2026-11-06)
Klaim yang dikutip dicek ke sumber resmi, referensi praktik umum, atau catatan kit yang sudah terverifikasi.
- SNAP versi 1.0.2 (pengumuman ASPI, September 2024): https://apidevportal.aspi-indonesia.or.id/
- PBI 6/2026, PADG 32/2025, PBI 2/2024, PADG 24/2024, POJK 22/2023, QRIS PADG 21/18/2019: catatan kit dan sumber Bank Indonesia yang sudah terverifikasi (lihat catatan terkait)

## Verifikasi (2026-11-06): SNAP 1.0.2
Pembaruan (2026-11-06): pengumuman di halaman beranda SNAP Developer Site (apidevportal.aspi-indonesia.or.id, operator ASPI) menyatakan spesifikasi SNAP, standar teknis dan keamanan, serta standar data dan spesifikasi teknis telah direvisi menjadi versi 1.0.2 September 2024. Klaim versi 1.0.2 dengan demikian cocok dengan sumber resmi operator. Koreksi atas pembaruan lain di catatan ini yang menyebut versi 1.0.2 tidak didukung: pencarian sebelumnya tidak memuat pengumuman tersebut.
