---
node_id: met-pay-fraud-risiko-limit
node_para: resource
title: Payment - kontrol fraud, risiko, dan limit transaksi
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-05
summary: Metode kontrol fraud pembayaran: jenis fraud, limit dan velocity, aturan lawan skor, sinyal perangkat dan perilaku, step-up, hold, daftar blokir, hubungan ke APU-PPT, false positive, simpan sinyal tanpa PII, uji aturan.
part_of: [Payment dan ledger engineering]
relates: [Payment - peta alur pembayaran pelaku mesin status dan alur dana, Payment - desain ledger double-entry append-only, Payment - idempotensi dan konsistensi untuk uang, Payment - sengketa refund reversal dan chargeback, Payment - keamanan data akun pembayaran kartu kunci dan kredensial mitra, Payment - integrasi dengan infrastruktur dan standar pembayaran Indonesia, Payment - operasi pemantauan insiden uang DR dan pengujian, Backend - keamanan data - klasifikasi enkripsi kunci dan siklus hidup, Backend - keamanan aplikasi dan sistem, Backend - konkurensi resiliensi dan transaksi, SRE dan observabilitas (SLI SLO alert postmortem), Privacy by design RoPA dan DPIA, Manajemen risiko berbasis ISO 31000, Skenario uji - normal anomaly dan abnormal flow, PBI 10 2024 penerapan APU PPT dan PPPSPM, Matriks kewajiban lintas regulasi BI OJK PDP, Ringkasan kewajiban PDP ITE dan PSTE untuk perancang sistem keuangan, Regulasi Bank Indonesia untuk PJP]
---
## Inti
- **Fraud pembayaran adalah keseimbangan**: fraud yang lolos dan nasabah sah yang terhalang sama-sama dihitung sebagai biaya.
- **Berlapis, bukan satu pintu**: limit, velocity, aturan, skor, sinyal perangkat dan perilaku, step-up, hold, dan daftar blokir.
- **Tiga hasil**: izinkan, tantang (step-up atau tahan sementara), tolak. "Tantang" menyelamatkan banyak nasabah sah.
- **Aturan transparan dulu, skor kemudian**; skor tanpa data berlabel dan umpan balik hanyalah tebakan.
- **Fraud dan APU-PPT bersinggungan tetapi berbeda** ([[PBI 10 2024 penerapan APU PPT dan PPPSPM]], [[Matriks kewajiban lintas regulasi BI OJK PDP]]).
- **Simpan sinyal tanpa PII**: pseudonim berkunci, retensi, dan akses terbatas.
- **Setiap aturan diuji di bayangan** dan diukur presisi serta dampaknya; alasan dan pemilik didokumentasikan.

## Detail
### Jenis fraud pembayaran
| Jenis | Cara kerja singkat | Sinyal khas | Kontrol utama |
|---|---|---|---|
| **Pengambilalihan akun (account takeover)** | Penyerang masuk ke akun nasabah dengan kredensial curian, hasil credential stuffing, atau pembajakan nomor | Login dari perangkat baru, lokasi aneh, banyak percobaan gagal, pergantian data kontak sebelum transaksi besar | Pembatasan laju login, deteksi perangkat baru, step-up, notifikasi perubahan data, jeda sebelum tarik atau transfer pertama sesudah perubahan |
| **Penipuan sosial (social engineering)** | Nasabah dibujuk melakukan transaksi sendiri (penipuan berkedok petugas, hadiah, investasi, romansa) | Transaksi sah secara teknis tetapi ke penerima baru, nilai tidak biasa, nasabah sedang dalam panggilan, urutan tergesa | Peringatan kontekstual, jeda sebelum transfer ke penerima baru bernilai besar, edukasi, jalur pelaporan cepat |
| **Mule account** | Akun yang menampung dan meneruskan hasil kejahatan atas arahan pihak lain | Akun baru dengan pola masuk-lalu-keluar cepat, banyak sumber ke satu akun, perangkat bersama banyak akun | Pemantauan graf relasi, velocity masuk-keluar, tinjauan akun baru, kerja sama antar penyelenggara |
| **Serangan replay** | Pesan yang sah dikirim ulang untuk mengulang efeknya | Permintaan identik berulang, tanda tangan sama, urutan tak lazim | Nonce dan cap waktu pada pesan, kunci idempotensi, jendela validitas, tanda tangan yang mencakup waktu dan id ([[Payment - idempotensi dan konsistensi untuk uang]]) |
| **Fraud kartu (card-not-present dan card-present)** | Data kartu curian dipakai membeli, atau kartu fisik hasil kloning | Banyak kartu dari satu perangkat, uji coba nominal kecil (card testing), ketidaksesuaian lokasi | Autentikasi penerbit (3-D Secure), skor risiko, velocity per kartu dan per perangkat; data kartu ditangani di [[Payment - keamanan data akun pembayaran kartu kunci dan kredensial mitra]] |
| **Penyalahgunaan promo atau bonus** | Akun ganda mengeruk insentif | Perangkat atau data sama banyak akun | Penautan perangkat dan identitas, batas per orang |
| **Fraud merchant atau kolusi** | Merchant memalsukan transaksi atau memicu refund | Rasio refund dan sengketa tinggi, pola waktu | Pemantauan merchant, reserve, tinjauan ([[Payment - sengketa refund reversal dan chargeback]]) |
| **Fraud internal** | Staf menyalahgunakan akses | Perubahan data atau penyesuaian di luar pola | Pemisahan tugas, jejak audit, tinjauan ([[Backend - keamanan aplikasi dan sistem]]) |

### Limit transaksi dan velocity
Limit adalah pagar paling sederhana dan paling andal.
| Kontrol | Isi | Catatan desain |
|---|---|---|
| Limit per transaksi | Nilai maksimum satu transaksi | Berbeda per produk, jalur, tingkat verifikasi, dan umur akun |
| Limit harian, bulanan | Kumulatif per rentang waktu | Hitung dari tanggal bisnis dan zona waktu yang jelas |
| Limit per penerima | Total ke satu penerima baru | Mulai rendah untuk penerima baru, naik seiring riwayat |
| Limit per kanal atau perangkat | Beda untuk aplikasi, web, API | Perangkat baru memulai dengan limit lebih rendah |
| Velocity (jumlah dan frekuensi) | Jumlah transaksi per menit, jam, hari per akun, kartu, perangkat, IP, penerima | Jendela bergulir (sliding) lebih tahan dibanding jendela tetap |
| Velocity gagal | Banyak penolakan beruntun (uji coba kartu atau tebak PIN) | Penghitung terpisah untuk gagal |
| Limit dinamis | Limit naik atau turun menurut risiko dan riwayat | Perubahan limit dicatat dan dapat diaudit |

- **Limit adalah konfigurasi berversi dengan pemilik**, bukan konstanta di kode. Batas yang bersumber dari ketentuan regulator atau jaringan (mis. batas nilai suatu jenis transaksi) dibaca dari catatan regulasi ([[Regulasi Bank Indonesia untuk PJP]]) dan dipasang sebagai batas tertinggi, tidak ditulis dari ingatan.
- **Penghitung velocity harus atomik** pada alur konkuren: dua permintaan paralel tidak boleh sama-sama lolos limit. Gunakan penyimpanan dengan operasi atomik atau penguncian ([[Backend - konkurensi resiliensi dan transaksi]]).
- **Perubahan limit oleh nasabah** (naik) diperlakukan sebagai tindakan sensitif: butuh autentikasi tambahan, notifikasi, dan jeda efektif.
- Tampilkan sisa limit dan alasan penolakan secara jelas agar nasabah sah tidak bingung.

### Aturan lawan skor risiko
| Aspek | Aturan eksplisit | Skor risiko (model) |
|---|---|---|
| Penjelasan | Mudah: "ditolak karena melampaui batas harian" | Sulit; perlu penjelasan fitur penyumbang |
| Kecepatan perubahan | Cepat (konfigurasi) | Lambat (latih, uji, rilis) |
| Cakupan | Pola yang sudah dikenal | Pola kompleks dan kombinasi lemah |
| Kebutuhan data | Sedikit | Banyak data berlabel |
| Risiko | Mudah dilewati bila diketahui penyerang | Bisa bias atau melenceng (drift) |
| Audit | Mudah | Perlu dokumentasi model dan pemantauan |

Pendekatan umum yang praktis: **aturan untuk yang pasti, skor untuk yang abu-abu**.
1. Aturan keras (daftar blokir, limit, velocity ekstrem, pola replay) menolak atau menahan tanpa menunggu skor.
2. Skor risiko menggabungkan banyak sinyal lemah jadi satu angka; ambang menentukan izinkan, tantang, atau tahan.
3. Aturan tambahan di atas skor untuk kasus khusus (nasabah VIP, merchant tepercaya, penerima baru bernilai besar).
4. **Mode bayangan** lebih dulu: aturan atau model baru berjalan tanpa memengaruhi keputusan, hasilnya dibandingkan dengan keputusan nyata.
5. **Pembanding (champion-challenger)** untuk model: versi baru melayani sebagian kecil lalu dibandingkan.

Keputusan fraud dicatat lengkap: transaksi, sinyal, aturan terpicu, skor, ambang, hasil, versi aturan dan model, serta waktu. Tanpa itu, sengketa dan pengaduan tidak dapat dijelaskan.

### Sinyal perangkat dan perilaku
| Kelompok sinyal | Contoh | Catatan |
|---|---|---|
| Perangkat | Id perangkat yang stabil, status root atau jailbreak, emulator, versi aplikasi, ciri sidik jari perangkat | Id perangkat dihasilkan dari kombinasi yang tidak membuka PII; pembatasan platform dan privasi berlaku |
| Jaringan | Reputasi IP, VPN atau proksi, negara, perubahan lokasi tidak masuk akal (impossible travel) | Bukan bukti, hanya sinyal; banyak nasabah sah memakai VPN |
| Sesi | Cara login, durasi sesi, kecepatan pengisian, tempel (paste) data penerima | Pola otomatis cenderung seragam dan cepat |
| Perilaku | Jam dan hari transaksi lazim, nilai lazim, penerima lazim, riwayat | Dasar profil nasabah; bandingkan dengan diri sendiri |
| Perubahan data | Ganti nomor, email, kata sandi, perangkat dalam waktu dekat sebelum transaksi besar | Sinyal ATO kuat |
| Penerima | Umur akun penerima, laporan sebelumnya, daftar blokir, banyak pengirim berbeda | Penerima baru bernilai besar dipantau lebih ketat |
| Konteks transaksi | Nilai terhadap saldo, penarikan hampir seluruh saldo, urutan cepat setelah setoran | Pola mule dan ATO |
| Antar akun | Perangkat atau kontak bersama banyak akun | Graf relasi |

Klasifikasi serangan otomatis yang lazim dipakai sebagai kosakata: credential stuffing (OWASP OAT-008) didefinisikan sebagai percobaan masuk massal untuk memverifikasi pasangan nama pengguna dan kata sandi curian; berbeda dari credential cracking yang menebak nilai ([[Backend - keamanan aplikasi dan sistem]] untuk kontrol sistemnya).

### Autentikasi bertingkat (step-up)
Step-up berarti meminta bukti tambahan hanya bila risiko menuntut, bukan setiap kali.
| Pemicu | Contoh tindakan |
|---|---|
| Login dari perangkat atau lokasi baru | OTP atau persetujuan di perangkat tepercaya |
| Transaksi di atas ambang risiko atau ke penerima baru bernilai besar | Verifikasi biometrik atau konfirmasi di aplikasi |
| Perubahan data sensitif (kontak, kata sandi, limit) | Autentikasi ulang dan notifikasi ke kanal lama |
| Aktivitas mencurigakan di tengah sesi | Tantang ulang atau akhiri sesi |
| Transaksi kartu internet berisiko | Autentikasi penerbit lewat 3-D Secure (lihat di bawah) |

- **Prinsip tingkat jaminan autentikasi**: NIST SP 800-63B membedakan tingkat jaminan (AAL1, AAL2, AAL3) dan menyebut bahwa autentikasi yang tahan replay dan tahan phishing meningkat di tingkat tinggi; autentikasi ulang berkala untuk sesi dan pembatasan percobaan gagal adalah bagian dari kontrolnya. Dipakai sebagai kerangka berpikir, bukan sebagai kewajiban produk.
- **3-D Secure**: menurut EMVCo, EMV 3-D Secure membantu penerbit dan merchant mencegah fraud kartu tanpa kehadiran fisik dengan mengirim data transaksi, pembayaran, dan perangkat ke penerbit untuk menilai risiko. Hasil dapat berupa persetujuan tanpa gangguan untuk banyak transaksi atau tantangan tambahan (kode sekali pakai, pertanyaan, biometrik) untuk yang berisiko tinggi.
- **Rancang jalur tantangan yang mudah dipakai nasabah sah**: banyak opsi, batas waktu wajar, pesan jelas, tanpa jalan buntu.
- **Hindari SMS OTP sebagai satu-satunya faktor** untuk risiko tinggi karena rentan terhadap pembajakan nomor; pertimbangkan faktor yang terikat perangkat. Identitas dan sesi mengikuti [[Backend - keamanan aplikasi dan sistem]]; jangan membangun autentikasi buatan sendiri.

### Tahan dan tinjau manual (hold)
| Kondisi | Tindakan |
|---|---|
| Skor risiko di zona abu-abu | Tahan sementara, kirim konfirmasi ke nasabah, lanjutkan atau tolak sesuai jawaban |
| Pola mule atau ATO kuat | Tahan, bekukan sementara tindakan sensitif, tinjau cepat |
| Transaksi bernilai besar ke penerima baru | Jeda singkat dengan notifikasi, beri kesempatan nasabah membatalkan |
| Antrean tinjauan | Prioritas menurut nilai dan skor; tenggat tinjauan pendek karena nasabah menunggu |

- **Hold harus punya batas waktu dan pemilik.** Dana tertahan tanpa keputusan adalah masalah pengaduan ([[Payment - sengketa refund reversal dan chargeback]]).
- Di ledger, saldo ditahan dipisahkan dari saldo tersedia, bukan dihapus: jurnal atau penanda hold sesuai desain di [[Payment - desain ledger double-entry append-only]].
- Peninjau mendapat ringkasan sinyal, bukan PII lebih dari yang perlu; tindakannya tercatat dan dapat diaudit.
- Komunikasi ke nasabah singkat, jelas, tanpa membocorkan aturan deteksi (mengurangi manfaat bagi penyerang).
- Hasil tinjauan kembali ke sistem sebagai label (fraud atau sah).

### Daftar blokir dan daftar izin
| Daftar | Isi | Catatan |
|---|---|---|
| Daftar blokir (blocklist) | Akun, perangkat, kartu, IP, penerima, merchant yang terbukti terkait fraud | Tiap entri punya alasan, sumber, pemilik, tanggal, dan kedaluwarsa atau tinjau ulang |
| Daftar pantau (watchlist) | Entitas berisiko yang diberi gesekan, bukan ditolak | Menurunkan false positive |
| Daftar izin (allowlist) | Merchant atau penerima tepercaya yang dilewatkan sebagian aturan | Perlu tinjauan; daftar izin yang membesar jadi celah |
| Daftar dari pihak luar (konsorsium, mitra, penegak hukum) | Informasi bersama | Sumber, kualitas, dan dasar pemakaian dicatat; jangan masukkan otomatis tanpa verifikasi |

Hati-hati dengan daftar yang menyangkut data pribadi: dasar pemrosesan, retensi, dan mekanisme keberatan nasabah mengikuti ketentuan pelindungan data ([[Ringkasan kewajiban PDP ITE dan PSTE untuk perancang sistem keuangan]], [[Privacy by design RoPA dan DPIA]]). Entri yang keliru harus dapat dikoreksi dengan cepat.

### Pemantauan transaksi mencurigakan dan hubungan ke APU-PPT
- Pemantauan fraud dan pemantauan transaksi keuangan mencurigakan memakai data dan sinyal yang berdekatan, jadi sering berbagi infrastruktur. Namun **tujuan dan kewajibannya berbeda**.
- **Catatan ini tidak mengutip kewajiban APU-PPT.** Baca [[PBI 10 2024 penerapan APU PPT dan PPPSPM]] (status `verified`; berlaku bagi penyelenggara jasa pembayaran non-bank dan pihak tertentu, bank tidak termasuk subjeknya menurut catatan itu) dan peta lintas regulasi [[Matriks kewajiban lintas regulasi BI OJK PDP]] untuk kewajiban pelaporan, penundaan, pemeriksaan daftar tertentu, dan kerahasiaan.
- Desain jembatan, bukan isi aturan:
  | Kebutuhan teknis | Rancangan |
  |---|---|
  | Satu kasus untuk dua kebutuhan | Kasus fraud dapat dirujuk ke fungsi kepatuhan tanpa menyalin data berlebih; penghubung eksplisit |
  | Pemisahan akses | Orang yang menangani kasus tertentu tidak otomatis boleh mengakses laporan terkait; log akses |
  | Kemampuan menunda atau membekukan | Fungsi tahan dan bekukan yang dapat dipicu oleh keputusan kepatuhan tanpa memberi tahu pihak terkait bila diwajibkan |
  | Jejak keputusan | Alasan dan waktu keputusan disimpan tanpa dapat diubah |
  | Retensi dan penghapusan | Selaras dengan kebijakan dan ketentuan retensi; benturan retensi dengan pelindungan data diputuskan fungsi hukum dan kepatuhan |
- Keputusan apa yang wajib dilaporkan, kapan, dan ke siapa ada di fungsi kepatuhan dan hukum, bukan di aturan fraud.

### Umpan balik dan false positive
| Mekanisme | Isi |
|---|---|
| Label | Setiap keputusan akhir diberi label: fraud terkonfirmasi, sah, tidak diketahui; label berasal dari tinjauan, laporan nasabah, sengketa |
| Waktu label | Label fraud sering datang terlambat (sengketa, laporan); evaluasi memperhitungkan jeda |
| Umpan balik nasabah | Tombol "ini saya" pada tantangan; laporan "bukan saya" |
| Pengukuran | Tingkat fraud (nilai dan jumlah), tingkat tolak, tingkat tantang, tingkat false positive (sah yang ditolak atau ditantang), tingkat lolos |
| Nilai sah yang terhalang | Berapa transaksi sah ditolak atau diganggu; ongkos pengalaman nasabah |
| Tinjauan aturan | Aturan dengan false positive tinggi dinaikkan ambangnya, diubah jadi tantang, atau dimatikan; aturan yang tidak pernah terpicu ditinjau |

Pencarian keseimbangan: tetapkan **anggaran false positive** (mis. berapa persen nasabah sah yang boleh ditantang) bersama bisnis, dan evaluasi aturan terhadap anggaran itu.

### Desain agar tidak menghalangi nasabah sah
- **Gesekan bertingkat**: sebagian besar transaksi lolos tanpa gangguan, sebagian ditantang, sangat sedikit ditolak.
- **Penjelasan dan jalan keluar**: pesan penolakan memberi tahu langkah berikutnya (hubungi layanan, coba metode lain) tanpa membuka detail aturan.
- **Kenali nasabah lama**: riwayat bersih menurunkan gesekan; akun baru dan perangkat baru memulai konservatif.
- **Jalur cepat untuk bantuan**: kanal bantuan tanggap untuk nasabah yang terkunci atau ditahan; waktu penyelesaian dipantau.
- **Fail-open atau fail-closed diputuskan per kontrol**: bila mesin keputusan gagal, jalur bernilai kecil boleh tetap jalan dengan limit konservatif, sedangkan jalur bernilai besar menunggu. Keputusan ini tertulis dan diuji ([[Payment - operasi pemantauan insiden uang DR dan pengujian]]).
- **Latensi anggaran**: pemeriksaan fraud di jalur sinkron memiliki batas waktu ketat; sinyal berat dihitung asinkron ke profil. Jangan membuat pembayaran lambat demi satu aturan.
- **Konsistensi**: satu keputusan fraud untuk satu transaksi, tidak berubah karena retry; kunci idempoten juga melindungi keputusan ([[Payment - idempotensi dan konsistensi untuk uang]]).

### Menyimpan sinyal tanpa membocorkan PII
| Praktik | Cara |
|---|---|
| Minimisasi | Simpan hanya sinyal yang dipakai aturan; buang atau agregasi sisanya |
| Pseudonim berkunci | Ganti identifier (nomor kartu, telepon, email, id perangkat mentah) dengan HMAC berkunci rahasia, bukan hash biasa yang dapat ditebak; kunci dikelola terpisah dan dirotasi |
| Tokenisasi data kartu | Tidak menyimpan nomor kartu di sistem fraud; pakai token atau enam digit awal dan empat akhir sesuai aturan yang berlaku ([[Payment - keamanan data akun pembayaran kartu kunci dan kredensial mitra]]) |
| Pembulatan dan pengelompokan | Lokasi sampai tingkat kota atau negara, jam sampai rentang; kurangi presisi yang tak perlu |
| Pemisahan | Penyimpanan sinyal terpisah dari data identitas; penggabungan hanya saat tinjauan oleh peran berwenang |
| Akses | Peran minimal, log akses, masking pada layar peninjau |
| Retensi | Masa simpan terbatas per jenis sinyal; penghapusan terjadwal; daftar blokir ditinjau berkala |
| Log | Jangan mencatat nilai mentah sensitif di log aplikasi; catat id dan alasan keputusan |
| Penilaian dampak | Pemrosesan profil perilaku dinilai lewat DPIA ([[Privacy by design RoPA dan DPIA]]); ketentuan pelindungan data pribadi dibaca dari [[Ringkasan kewajiban PDP ITE dan PSTE untuk perancang sistem keuangan]] |
| Berbagi dengan pihak luar | Kirim sinyal berpseudonim atau agregat; perjanjian pemrosesan data dan batas tujuan |

Dasar teknis pengamanan data umum ada di [[Backend - keamanan data - klasifikasi enkripsi kunci dan siklus hidup]].

### Pengujian aturan
| Jenis uji | Tujuan | Cara |
|---|---|---|
| Uji unit aturan | Aturan memicu pada kasus yang diinginkan dan tidak pada kasus sah | Kasus sintetis fiktif per aturan, termasuk batas nilai |
| Uji velocity konkuren | Dua permintaan paralel tidak sama-sama lolos limit | Uji beban paralel pada penghitung ([[Backend - konkurensi resiliensi dan transaksi]]) |
| Backtest | Seberapa banyak fraud historis tertangkap dan sah yang terhalang | Jalankan aturan baru pada data historis berlabel (tanpa PII mentah) |
| Mode bayangan | Dampak di produksi tanpa efek | Aturan berjalan, hasil dicatat, keputusan tetap yang lama |
| Uji peluncuran bertahap | Aman dirilis | Aktifkan untuk persentase kecil, pantau, lalu naikkan |
| Uji gagal | Mesin keputusan mati, timeout, data sinyal hilang | Pastikan perilaku fail-open atau fail-closed sesuai keputusan |
| Uji adversarial | Penyerang mencoba menghindari aturan | Variasi pola (pecah nominal di bawah ambang, rotasi perangkat) oleh tim penguji merah |
| Uji regresi | Perubahan aturan tak merusak aturan lama | Suite kasus tetap, berjalan setiap perubahan |
| Uji replay | Pesan yang sama dikirim ulang ditolak atau idempoten | Uji nonce, cap waktu, kunci idempoten ([[Payment - operasi pemantauan insiden uang DR dan pengujian]], [[Skenario uji - normal anomaly dan abnormal flow]]) |

Data uji berupa data sintetis atau fiktif; jangan memakai data nasabah nyata di lingkungan uji.

### Tata kelola aturan
- Setiap aturan: id, tujuan, pemilik, versi, tanggal aktif, ambang, hasil uji, dan jadwal tinjauan.
- Perubahan aturan produksi lewat persetujuan dua pihak dan dapat digulung balik cepat.
- Pantau drift model dan perubahan perilaku penyerang; aturan yang lama tanpa tinjauan menjadi basi.
- Risiko residual dicatat dan dikelola dalam kerangka risiko organisasi ([[Manajemen risiko berbasis ISO 31000]]); indikator fraud masuk pemantauan operasional ([[SRE dan observabilitas (SLI SLO alert postmortem)]]).

### Anti-pattern
Satu ambang global untuk semua nasabah; aturan hanya tolak atau izinkan tanpa tantang; limit hardcode di kode; penghitung velocity tidak atomik; skor tanpa data berlabel dan tanpa umpan balik; menyimpan nomor kartu atau PII mentah di penyimpanan sinyal; hash biasa tanpa kunci untuk identifier; aturan baru langsung aktif tanpa mode bayangan; daftar blokir tanpa kedaluwarsa dan tanpa jalur koreksi; OTP SMS sebagai satu-satunya pertahanan; membuka detail aturan ke nasabah atau penyerang lewat pesan penolakan; mencampur kontrol fraud dengan kewajiban pelaporan regulasi di satu aturan tanpa kejelasan pemilik.

### Kapan jangan
- Jangan memakai catatan ini sebagai dasar kewajiban APU-PPT, pelaporan, atau batas nilai regulasi; baca catatan regulasi dan konsultasikan fungsi kepatuhan dan hukum.
- Jangan menolak otomatis tanpa jalur banding bagi nasabah sah pada keputusan berdampak besar.
- Jangan mengaktifkan model skor di produksi tanpa data berlabel, pengujian bayangan, dan pemantauan.
- Jangan membagikan sinyal berisi data pribadi ke pihak luar tanpa dasar, perjanjian, dan minimisasi.

### Jejak verifikasi (2026-11-03)
Tanggal akses semua sumber: 2026-11-03. Alat yang dipakai hanya WebSearch dan WebFetch.
| Klaim | Hasil | Sumber |
|---|---|---|
| Jenis fraud, limit dan velocity, aturan lawan skor, hold, daftar blokir, umpan balik, desain gesekan bertingkat, penyimpanan sinyal, pengujian aturan | praktik umum, bukan klaim sumber | - |
| Credential stuffing: percobaan masuk massal untuk memverifikasi pasangan nama pengguna dan kata sandi curian; terkait credential cracking, account creation, account aggregation | cocok | https://owasp.github.io/www-project-automated-threats-to-web-applications/assets/oats/EN/OAT-008_Credential_Stuffing |
| NIST SP 800-63B: tingkat jaminan AAL1 sampai AAL3, autentikasi tahan replay (kata sandi bukan tahan replay), autentikasi ulang sesi, pembatasan percobaan gagal | cocok (halaman terbaca sebagian: 200.000 karakter pertama dari sekitar 289.000; istilah step-up tidak ditemukan pada bagian yang terbaca, dipakai sebagai konsep umum) | https://pages.nist.gov/800-63-4/sp800-63b.html |
| EMV 3-D Secure: tujuan mencegah fraud kartu tanpa kehadiran fisik, data transaksi dan perangkat dikirim ke penerbit, hasil tanpa gangguan atau tantangan tambahan | cocok untuk deskripsi tujuan dan dua hasil; istilah teknis "frictionless", "challenge flow" tidak dipakai di halaman EMVCo yang dibuka (hanya muncul di sumber sekunder vendor), tidak dipakai sebagai klaim | https://www.emvco.com/emv-technologies/3-d-secure/ |
| Definisi formal money mule (Europol) | tak terverifikasi: halaman Europol yang dibuka tidak memberi definisi formal; definisi di hasil pencarian hanya ringkasan; di catatan ini mule dipakai sebagai istilah umum untuk akun penampung dan peneruspan dana | https://www.europol.europa.eu/operations-services-and-innovation/public-awareness-and-prevention-guides/money-muling |
| Spesifikasi dan aturan skema kartu terkait fraud (aturan Visa dan Mastercard tentang kartu, ambang pemantauan program fraud) | tak terverifikasi (tidak dicari; tidak diklaim) | - |
| Kewajiban APU-PPT, pelaporan transaksi mencurigakan, penundaan, anti tipping-off | tidak diklaim di sini; ditunjuk ke catatan berstatus verified | [[PBI 10 2024 penerapan APU PPT dan PPPSPM]], [[Matriks kewajiban lintas regulasi BI OJK PDP]] |
| Batas nilai transaksi dan ketentuan jaringan pembayaran di Indonesia | tidak diklaim di sini; ditunjuk | [[Regulasi Bank Indonesia untuk PJP]] |
| Pelindungan data pribadi untuk profil perilaku dan daftar blokir | tidak diklaim di sini; ditunjuk ke ringkasan yang belum verified, perlu cek ke sumber hukum | [[Ringkasan kewajiban PDP ITE dan PSTE untuk perancang sistem keuangan]] |

Catatan: ini rujukan metode bagi perancang dan operator sistem, bukan nasihat hukum atau pernyataan kepatuhan; kewajiban regulasi dan aturan skema wajib diverifikasi ke sumber resmi sebelum implementasi.

## Verifikasi (2026-11-05)
Klaim yang dikutip dicek ke sumber resmi atau catatan regulasi yang sudah terverifikasi. Isi praktik umum dalam catatan ditulis dari praktik umum, bukan dikutip dari standar.
- ISO 31000:2018: https://scc-ccn.ca/standardsdb/standards/8164398
- PBI 10/2024 penerapan APU PPT dan PPPSPM (catatan kit, status verified 2026-10-30): catatan di 03-resources/R-24-MB
