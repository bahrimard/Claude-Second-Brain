---
node_id: met-pay-keamanan-data-kartu-kredensial
node_para: resource
title: Payment - keamanan data akun pembayaran, kartu, kunci, tanda tangan, dan kredensial mitra
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-06
summary: Keamanan khusus sistem pembayaran: minimisasi dan tokenisasi data kartu, cakupan PCI DSS, enkripsi dan kunci (HSM/KMS), tanda tangan dan anti-replay, mTLS, webhook, rahasia mitra, log bersih, uji keamanan.
part_of: [Payment dan ledger engineering]
relates: [Backend - keamanan data - klasifikasi enkripsi kunci dan siklus hidup, Backend - keamanan komunikasi data koneksi dan jaringan, Backend - keamanan aplikasi dan sistem, Backend - autentikasi otorisasi secret dan akses layanan, Backend - kapan sinkron kapan asinkron kapan masuk antrean, Metode zona jaringan dan lapis gateway, Standar industri yang sering diminta - PCI DSS SOC 2 NIST CSF ISO 27701 ISO 22301, Manajemen risiko pihak ketiga dan alih daya TI, Secure SDLC - keamanan dalam siklus pengembangan, SRE dan observabilitas (SLI SLO alert postmortem), Skenario uji - normal anomaly dan abnormal flow, Standar teknis dan keamanan SNAP versi 1.0.2, PBI 2 2024 dan PADG 24 2024 keamanan sistem informasi dan ketahanan siber, Payment - peta alur pembayaran pelaku mesin status dan alur dana, Payment - desain ledger double-entry append-only, Payment - idempotensi dan konsistensi untuk uang, Payment - kontrol fraud risiko dan limit transaksi, Payment - integrasi dengan infrastruktur dan standar pembayaran Indonesia, Payment - operasi pemantauan insiden uang DR dan pengujian]
---
#pci-dss
## Inti
- **Data yang tidak disimpan tidak bisa bocor**; minimisasi dulu.
- **Data otentikasi sensitif kartu** (kode verifikasi, track, PIN) **tidak boleh disimpan setelah otorisasi**, bahkan terenkripsi. PAN tersimpan wajib tak terbaca; masking bukan perlindungan.
- **Tokenisasi mengecilkan cakupan PCI DSS**, tetapi tidak menghapus tanggung jawab ([[Standar industri yang sering diminta - PCI DSS SOC 2 NIST CSF ISO 27701 ISO 22301]]).
- **Kunci di KMS atau HSM**, berlapis, dirotasi, dan dipisah tugasnya; rotasi kunci pembungkus tidak mengenkripsi ulang data.
- **Pesan lintas batas kepercayaan ditandatangani** dengan cap waktu dan id unik, dicek anti-replay; callback mitra tidak dipercaya mentah.
- **Rahasia mitra di secret manager**, tidak pernah di repo, image, atau log.
- Klaim spesifik PCI dan KMS belum terverifikasi (`verified: belum`); regulasi Indonesia hanya lewat tautan.

## Detail
### Peta data pembayaran dan perlakuannya
| Data | Boleh disimpan? | Perlakuan |
|---|---|---|
| Nomor kartu (PAN) | Hanya bila perlu bisnis (mis. kartu tersimpan) | Tak terbaca di penyimpanan (token, hash berkunci, atau enkripsi kuat dengan manajemen kunci); tampilan dimasking; akses sangat terbatas |
| Nama pemegang, masa berlaku | Bila perlu | Lindungi sebagai data akun; jangan di log |
| Kode verifikasi kartu, data track, PIN atau PIN block | **Tidak setelah otorisasi, walau terenkripsi** | Pakai hanya dalam memori selama otorisasi; jangan masuk log, dump, antrean, atau basis data |
| Nomor rekening, akun dompet, VA | Perlu untuk operasi | Bukan data kartu, tetapi tetap data pribadi dan rahasia: enkripsi kolom, masking, akses berdasar peran ([[Backend - keamanan data - klasifikasi enkripsi kunci dan siklus hidup]]) |
| Token dari mitra atau PSP | Ya | Token tidak bernilai di luar akun kita, tetap dilindungi sebagai kredensial |
| Kunci, rahasia, sertifikat | Di secret manager atau KMS | Tidak di kode, tidak di data biasa |

Catatan: kode verifikasi kartu tidak diperlukan untuk transaksi kartu tersimpan atau berulang; jangan menyimpannya demi "kemudahan" (alasan PCI SSC: disimpan berdampingan token, penerbit bisa disesatkan).

### Minimisasi dan pengurangan cakupan
| Pilihan arsitektur | Efek pada data kartu | Catatan |
|---|---|---|
| Halaman atau field bayar dihosting pihak tervalidasi (redirect, iframe, SDK) | Server kita tidak melihat PAN | Cakupan terkecil; tetap amankan halaman yang memanggilnya (skrip pihak ketiga) |
| Tokenisasi lewat PSP atau acquirer | Kita hanya menyimpan token | Tanyakan: apakah token bisa dipakai di luar akun kita, dan siapa memegang brankas token |
| Brankas token sendiri | Kita memegang PAN | Cakupan penuh untuk brankas dan zona sekitarnya; hanya bila ada alasan bisnis kuat |
| Enkripsi saja tanpa mengubah siapa yang bisa mendekripsi | Cakupan tidak hilang | Enkripsi saja tidak membuat data keluar dari cakupan PCI DSS |
| Tidak menerima kartu sama sekali | Tidak ada cakupan kartu | Jalur QRIS, transfer, VA: tetap berlaku keamanan data akun di atas |

Aturan praktis: bila sistem kita bisa memulihkan PAN (mendekripsi atau menukar token ke PAN), anggap sistem itu masuk cakupan. Putuskan bersama acquirer atau asesor, bukan sendiri ([[Standar industri yang sering diminta - PCI DSS SOC 2 NIST CSF ISO 27701 ISO 22301]], [[Manajemen risiko pihak ketiga dan alih daya TI]]).

### Enkripsi dan manajemen kunci
| Hal | Praktik |
|---|---|
| Hierarki kunci | Kunci data (DEK) per set data atau per rekaman, dibungkus kunci pembungkus (KEK) di KMS atau HSM; kunci akar tidak keluar dari modul |
| KMS atau HSM | KMS terkelola cukup untuk banyak kasus; HSM khusus bila ada kewajiban sertifikasi atau kontrol fisik sendiri. Contoh produk: KMS cloud memakai HSM tervalidasi FIPS 140 dan kunci tak keluar tanpa terenkripsi (cek per penyedia dan versi) |
| Rotasi | Jadwal dan rotasi darurat. Pada KMS cloud tertentu rotasi bahan kunci simetris dapat otomatis, sedangkan kunci asimetris dan HMAC dirotasi manual; rotasi tidak mengenkripsi ulang data yang sudah ada dan tidak menolong bila kunci data bocor |
| Pemisahan tugas | Pembuat kebijakan kunci, operator kunci, dan pengguna aplikasi berbeda orang; tindakan kunci sensitif butuh dua orang (kontrol ganda) |
| Akses | Aplikasi hanya boleh `encrypt/decrypt` kunci miliknya; tidak ada akses kunci lintas layanan; semua penggunaan tercatat |
| Cadangan dan pemulihan | Cadangan kunci terenkripsi, terpisah dari data; uji pemulihan kunci bersama uji restore ([[BCP dan DR (BIA RTO-RPO strategi latihan)]] lewat [[Payment - operasi pemantauan insiden uang DR dan pengujian]]) |
| Penghapusan | Menghapus kunci = menghapus data (crypto-shredding); beri masa tunggu sebelum penghapusan permanen |
| Kriptografi | Jangan menulis algoritma sendiri; pakai pustaka teruji (RULES H13) |
| Kunci HMAC | Acak, panjang minimal setara keluaran hash, disegarkan berkala (rekomendasi RFC 2104) |

### Tanda tangan pesan dan perlindungan replay
| Pendekatan | Cocok untuk | Catatan |
|---|---|---|
| HMAC dengan rahasia bersama per mitra | Webhook, API antar-sistem sendiri | Cepat dan sederhana; kedua pihak memegang rahasia, jadi tidak ada non-repudiation |
| Tanda tangan digital asimetris | Integrasi bernilai tinggi, butuh bukti siapa yang menandatangani | Kunci privat hanya di penanda tangan; publik dipertukarkan lewat saluran terautentikasi |
| Standar tanda tangan pesan HTTP (RFC 9421) | Bila ingin kerangka umum, bukan format sendiri | Mendefinisikan parameter `created`, `expires`, `nonce`; baca bagian replay di standar |
| Format wajib dari standar mitra (mis. API nasional) | Bila mitra mewajibkan | Ikuti persis; rumus, header, dan algoritma ada di [[Standar teknis dan keamanan SNAP versi 1.0.2]], jangan disalin ke sini |

Pola umum yang aman:
1. **Tandatangani badan mentah**, bukan hasil parse ulang. Sepakati kanonisasi (minify, encoding, urutan) tertulis; beda satu byte = tanda tangan gagal.
2. **Sertakan cap waktu dan identitas unik** dalam string yang ditandatangani; tolak di luar jendela pendek dan simpan identitas yang sudah dipakai selama jendela itu.
3. **Bandingkan tanda tangan dengan fungsi waktu-konstan.** (Praktik umum; RFC 2104 sendiri tidak membahasnya.)
4. **Tanda tangan tidak menggantikan idempotensi**: pesan sah yang sama dikirim dua kali tetap harus aman ([[Payment - idempotensi dan konsistensi untuk uang]]).
5. **Sinkronkan jam** (NTP) dan toleransi selisih; selisih jam adalah penyebab umum penolakan palsu.
6. Gagal verifikasi: tolak, catat tanpa bocorkan alasan rinci ke pemanggil, dan alarm bila lonjakan.

### mTLS, segmentasi, dan zona pembayaran
| Zona | Isi | Kontrol |
|---|---|---|
| Tepi | Gateway, WAF | TLS, rate limit, validasi header dan skema ([[Backend - keamanan komunikasi data koneksi dan jaringan]]) |
| Layanan pembayaran | Orkestrasi, adapter mitra, mesin status | Hanya dijangkau dari gateway; identitas layanan |
| Zona data akun dan kunci | Brankas token (bila ada), akses KMS atau HSM | Akses terkecil; tanpa rute dari internet; catat setiap akses |
| Ledger | Basis data buku besar | Hanya dari layanan ledger; akun basis data unik; tanpa akses langsung operator biasa ([[Payment - desain ledger double-entry append-only]]) |
| Egress ke mitra | Proxy atau NAT dengan daftar putih tujuan | Ke mitra lewat TLS (mTLS bila disepakati), IP keluar tetap bila mitra memakai whitelist |
| Manajemen | Bastion, CI/CD | MFA, sesi tercatat, tidak ada jalur ke produksi dari dev |

- **mTLS** untuk antar-layanan di zona pembayaran dan mitra yang mendukungnya: sertifikat berumur pendek, rotasi otomatis, pemilik jelas. Untuk token OAuth, RFC 8705 mendefinisikan klien mTLS dan token terikat sertifikat.
- Segmentasi PCI hanya relevan bila ada kartu; bila ada, tujuannya memperkecil cakupan, jadi gambar batas dan buktikan batas itu menolak lalu lintas yang tidak diizinkan ([[Metode zona jaringan dan lapis gateway]]).

### Callback dan webhook yang masuk dan keluar
| Aspek | Masuk (dari mitra) | Keluar (ke pelanggan atau mitra) |
|---|---|---|
| Autentikasi | Tanda tangan atau mTLS, daftar putih IP bila tersedia | Tanda tangan dengan rahasia per penerima |
| Replay | Cap waktu dan identitas peristiwa; simpan identitas | Sertakan identitas peristiwa dan cap waktu |
| Respons | Balas cepat setelah divalidasi dan dicatat, proses asinkron ([[Backend - kapan sinkron kapan asinkron kapan masuk antrean]]) | Timeout, retry berbatas dengan backoff, antrean surat mati |
| Kepercayaan | **Status dari callback diverifikasi** (tarik status ke mitra bila ragu) dan diterapkan lewat mesin status, bukan langsung menulis ledger | Jangan kirim data sensitif berlebih; ringkas dan beri tautan aman |
| Kegagalan | Catat mentah (tanpa data sensitif) untuk investigasi; alarm lonjakan tanda tangan salah | Pantau tingkat gagal per penerima; jangan menahan jalur utama |
| SSRF | - | URL tujuan dari pelanggan divalidasi, IP privat diblokir, redirect dimatikan |

### Rahasia dan kredensial mitra
- **Inventaris**: tiap mitra punya rahasia, kunci publik, sertifikat, dan URL callback tercatat dengan pemilik, lingkungan, dan tanggal kedaluwarsa.
- **Secret manager** sebagai sumber; injeksi saat runtime; tidak di kode, tidak di variabel build, tidak di image. Praktik terkait: akses hak minimal, audit setiap pembacaan, rotasi terjadwal, kredensial berumur pendek bila memungkinkan.
- **Rotasi tanpa putus**: dua rahasia aktif, mitra pindah, rahasia lama dicabut dan diverifikasi tidak lagi dipakai.
- **Pisahkan sandbox dan produksi**: kredensial, kunci, dan URL berbeda; kredensial produksi tidak pernah dipakai di lingkungan uji.
- **Onboarding dan offboarding**: pertukaran kunci publik lewat saluran terautentikasi, pencabutan segera saat kemitraan berakhir atau orang kunci keluar ([[Backend - autentikasi otorisasi secret dan akses layanan]], [[Manajemen risiko pihak ketiga dan alih daya TI]]).
- **Break-glass** untuk rahasia kritis: akses darurat tercatat dan ditinjau.
- Nilai konfigurasi tidak ditulis di catatan, hanya nama variabelnya (RULES H11).

### Pencatatan tanpa PII dan tanpa data kartu
| Field | Di log |
|---|---|
| PAN, kode verifikasi, PIN, track | **Tidak pernah**; hapus sebelum log |
| Nomor rekening, telepon, email, nama | Masking, atau token internal |
| Token mitra, kunci, rahasia, header otorisasi | Tidak pernah; buang header sensitif sebelum log |
| Badan permintaan dan respons mitra | Log hanya field aman (id, status, kode respons); badan penuh hanya di penyimpanan terkontrol berumur pendek bila perlu |
| Identitas transaksi | Ya: id internal, referensi mitra, id korelasi |

- **Dua jenis catatan terpisah**: log operasional (boleh dibuang berkala) dan **jejak audit** (tahan ubah, retensi sesuai kebijakan; aturan retensi dibaca dari catatan regulasi, bukan diingat) ([[SRE dan observabilitas (SLI SLO alert postmortem)]]).
- Tambahkan **pemindai** yang mencari pola nomor kartu (panjang dan checksum Luhn) dan pola rahasia di log, dump, dan penyimpanan; hasil positif adalah insiden.
- Waspadai sumber tak terduga: pelacakan APM, laporan galat, salinan debug, tangkapan layar tiket, dan data uji dari produksi.
- Data pribadi: [[Backend - keamanan data - klasifikasi enkripsi kunci dan siklus hidup]] dan [[Standar industri yang sering diminta - PCI DSS SOC 2 NIST CSF ISO 27701 ISO 22301]] untuk gambaran standar; kewajiban pelindungan data dibaca dari catatan regulasi PDP.

### Pengujian keamanan sistem pembayaran
| Uji | Yang dibuktikan |
|---|---|
| Tanda tangan salah, kunci salah, badan diubah satu byte | Ditolak, tercatat, tidak ada efek ke ledger |
| Replay (pesan lama sah, cap waktu lama, id dipakai ulang) | Ditolak atau diabaikan aman |
| Callback palsu atau status mundur | Mesin status menolak transisi tidak sah; verifikasi ke mitra jalan |
| Sertifikat mTLS kedaluwarsa, dicabut, atau salah | Koneksi gagal aman; alarm; prosedur rotasi berjalan |
| Rotasi kunci dan rahasia (latihan) | Tanpa putus layanan; rahasia lama tak berlaku |
| Pencarian PAN dan rahasia di log, penyimpanan, dump | Tidak ada temuan |
| Otorisasi tingkat objek pada referensi transaksi | Pengguna tak bisa melihat atau mengubah transaksi orang lain |
| SSRF dan validasi URL callback | Tujuan internal tidak terjangkau |
| Uji penetrasi alur pembayaran ujung ke ujung dan tinjauan konfigurasi | Temuan ditindaklanjuti; kewajiban audit dan uji per paket izin dibaca di [[PADG 32 2025 pengaturan industri sistem pembayaran]] dan [[PBI 2 2024 dan PADG 24 2024 keamanan sistem informasi dan ketahanan siber]] (cek `verified`-nya) |
| SAST, DAST, dan pemindaian dependensi di CI | Bagian dari SDLC aman ([[Secure SDLC - keamanan dalam siklus pengembangan]]) |

Skenario negatif dan abnormal dirancang bersama [[Skenario uji - normal anomaly dan abnormal flow]] dan dijalankan rutin ([[Payment - operasi pemantauan insiden uang DR dan pengujian]]). Risiko penipuan transaksi dibahas di [[Payment - kontrol fraud risiko dan limit transaksi]]; pemetaan alur di [[Payment - peta alur pembayaran pelaku mesin status dan alur dana]]; integrasi mitra di [[Payment - integrasi dengan infrastruktur dan standar pembayaran Indonesia]].

### Anti-pattern
Menyimpan kode verifikasi kartu "sementara" di basis data atau antrean; menganggap enkripsi kolom mengeluarkan sistem dari cakupan PCI; masking tampilan dianggap perlindungan penyimpanan; satu rahasia dipakai semua mitra dan semua lingkungan; verifikasi tanda tangan memakai badan hasil parse ulang; callback langsung mengubah saldo; log badan penuh permintaan ke mitra; kunci di repo atau image; tidak ada pemilik sertifikat sehingga kedaluwarsa di produksi; mengikuti satu tulisan blog untuk rumus tanda tangan tanpa membaca spesifikasi mitra; pengujian keamanan hanya di lingkungan dev.

### Kapan jangan
- Tidak menerima atau menyimpan data kartu: lewati bagian PCI, tetapi jangan lewati data akun, kunci, tanda tangan, dan log.
- Butuh keputusan cakupan PCI atau tingkat validasi: acquirer atau asesor, bukan catatan ini.
- Butuh kewajiban regulasi (audit, pelaporan insiden, retensi, lokasi data): baca catatan regulasi yang ditunjuk dan cek `verified`; jangan mengutip dari catatan ini.
- Butuh desain kriptografi baru: jangan; pakai pustaka dan layanan teruji.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| Data otentikasi sensitif tidak boleh disimpan setelah otorisasi walau terenkripsi, juga bila tak ada PAN; kode verifikasi disimpan berdampingan token menyesatkan penerbit; kartu tersimpan tidak mewajibkan kode verifikasi | cocok | https://www.pcisecuritystandards.org/faqs/1533/ |
| PAN tersimpan dibuat tak terbaca (Persyaratan 3.5.1); enkripsi saja tidak mengeluarkan data dari cakupan PCI DSS | cocok | https://www.pcisecuritystandards.org/faq/articles/Frequently_Asked_Question/how-does-encrypted-cardholder-data-impact-pci-dss-scope |
| Masking tampilan (3.4.1) berbeda dari perlindungan penyimpanan (3.5.1); masking tidak sinonim truncation | cocok | https://www.pcisecuritystandards.org/faqs/1146/ |
| PCI DSS v4.0.1 versi berlaku per tanggal akses | cocok (dicek di catatan Standar industri yang sering diminta - PCI DSS SOC 2 NIST CSF ISO 27701 ISO 22301) | https://blog.pcisecuritystandards.org/just-published-pci-dss-v4-0-1 |
| Tokenisasi mengecilkan cakupan; PAN yang dapat dipulihkan membuat sistem masuk cakupan; brankas token dalam cakupan | tak terverifikasi (PDF Tokenization Guidelines tak terbaca lewat WebFetch: isi hanya gambar; hanya ringkasan sekunder dari hasil pencarian, tidak cukup untuk "cocok") | https://listings.pcisecuritystandards.org/documents/Tokenization_Guidelines_Info_Supplement.pdf |
| Dokumen PCI DSS v4.0.1 penuh dan At a Glance | tak terverifikasi (tak dapat diakses; 403 pada percobaan di catatan Standar industri yang sering diminta - PCI DSS SOC 2 NIST CSF ISO 27701 ISO 22301; di sesi ini hanya FAQ yang terbaca) | https://docs-prv.pcisecuritystandards.org/PCI%20DSS/Supporting%20Document/PCI-DSS-v4-0-At-A-Glance.pdf |
| Contoh KMS cloud: kunci dilindungi HSM tervalidasi FIPS 140-3 Level 3 dan tak keluar tanpa terenkripsi (klaim produk, bukan kewajiban) | cocok (per halaman penyedia pada tanggal akses; cek ulang per versi) | https://docs.aws.amazon.com/kms/latest/developerguide/overview.html |
| Contoh KMS cloud: rotasi otomatis hanya kunci enkripsi simetris dengan bahan buatan KMS (bawaan 365 hari); asimetris dan HMAC manual; rotasi tidak mengenkripsi ulang data dan tidak menolong bila kunci data bocor; bahan kunci lama dipertahankan untuk dekripsi | cocok | https://docs.aws.amazon.com/kms/latest/developerguide/rotate-keys.html |
| NIST SP 800-57 Part 1 Rev. 5 (Mei 2020) memberi panduan umum manajemen kunci; isi cryptoperiod dan kontrol ganda | tak terverifikasi (halaman abstrak terbaca, isi cryptoperiod tidak terbaca; rotasi dan pemisahan tugas ditulis sebagai praktik umum) | https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final |
| HMAC (RFC 2104): kunci sebaiknya sedikitnya sepanjang keluaran hash, kunci acak, disegarkan berkala; RFC tidak membahas pembandingan waktu-konstan | cocok untuk kunci; dikoreksi: waktu-konstan bukan klaim RFC 2104, ditulis sebagai praktik umum | https://www.rfc-editor.org/rfc/rfc2104.html |
| RFC 9421 (Februari 2024, Standards Track) mendefinisikan tanda tangan pesan HTTP dan parameter `created`, `expires`, `nonce` | cocok (bagian "Signature Replay" tidak terbaca penuh) | https://www.rfc-editor.org/rfc/rfc9421.html |
| RFC 8705 (Februari 2020): autentikasi klien OAuth dengan mTLS dan token terikat sertifikat | cocok | https://www.rfc-editor.org/rfc/rfc8705.html |
| Log tidak memuat data pemegang kartu atau rekening, kredensial, token akses, kunci | cocok | https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html |
| Secret manager, hak minimal, rotasi otomatis, kredensial berumur pendek, audit, tanpa hardcode di kode atau image | cocok | https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html |
| TLS, SSRF, pola webhook (cap waktu, dua rahasia saat rotasi, dedup) | cocok (dicek di catatan Backend - keamanan komunikasi data koneksi dan jaringan) | https://docs.stripe.com/webhooks ; https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html |
| Zona pembayaran, mTLS antar-layanan, segmentasi, brankas token, pemindai PAN di log, kontrol ganda, crypto-shredding, jejak audit terpisah, daftar uji | praktik umum, bukan klaim sumber | - |
| Kewajiban audit TI, pentest, pelaporan insiden, retensi, lokasi data bagi PJP | tidak dikutip di sini; ada di catatan regulasi yang ditunjuk (status `verified` dibaca dari frontmatter masing-masing) | - |

Catatan ini rujukan metode, bukan nasihat hukum atau pernyataan kepatuhan.

## Verifikasi (2026-11-05): belum
RFC 8705, RFC 9421, PCI DSS v4.0.1, dan ISO 27701 sudah cocok. RFC 2104 belum dicek. ISO 22301 dan SOC 2 belum pasti.
Status `verified` tetap belum sampai alasan ini tertutup.

## Verifikasi (2026-11-06): pembaruan
Pembaruan: RFC 2104 sudah dicek. Yang masih belum: ISO 22301 (edisi belum pasti) dan SOC 2 (sumber AICPA belum dibaca langsung).

## Verifikasi (2026-11-06): pembaruan
Pembaruan: ISO 22301 dan SOC 2 sudah cocok. Yang masih belum: 'NIS' dalam daftar rujukan belum jelas maksudnya.

## Verifikasi (2026-11-06)
Koreksi (2026-11-06): 'NIS' yang disebut sebelumnya adalah artefak pemotongan pada pencarian saya. Teks aslinya 'NIST CSF', yaitu NIST Cybersecurity Framework 2.0 (NIST CSWP 29, 26 Februari 2024), dan sudah cocok.
Kriteria: setiap standar yang dikutip dicek ke sumber resmi atau katalog.
- ISO 22301:2019/Amd 1:2024 (status Current): https://www.iso.org/standard/88412.html
- ISO/IEC 27701:2025: https://www.iso.org/standard/27701
- AICPA, 2017 Trust Services Criteria (revised points of focus 2022): https://www.aicpa-cima.com/resources/download/2017-trust-services-criteria-with-revised-points-of-focus-2022
- NIST CSF 2.0 (NIST CSWP 29, 26 Februari 2024): https://csrc.nist.gov/pubs/cswp/29/the-nist-cybersecurity-framework-csf-20/final
- PCI DSS v4.0.1 (11 Juni 2024): https://secureframe.com/blog/pci-dss-4.0.1
- RFC 2104, RFC 8705, RFC 9421 (IETF): https://rfc-editor.org/rfc/rfc2104
