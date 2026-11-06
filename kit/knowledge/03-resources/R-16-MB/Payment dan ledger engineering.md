---
node_id: hub-payment-ledger
node_para: resource
title: Hub payment dan ledger engineering
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-06
summary: Pintu masuk payment dan ledger: alur pembayaran, ledger double-entry, idempotensi, rekonsiliasi, sengketa, fraud, keamanan kartu, mitra, operasi. Gerbang keselamatan uang wajib sebelum rilis.
hub: ya
relates: [Backend engineering, Administrasi database (DBA), Regulasi Bank Indonesia untuk PJP, QA Lead dan manajemen pengujian, Pasar modal, Gadai saham (kerangka), Supply chain SCM dan SCF, Backend - kapan sinkron kapan asinkron kapan masuk antrean, Backend - konkurensi resiliensi dan transaksi, Backend - keamanan aplikasi dan sistem, Backend - keamanan data - klasifikasi enkripsi kunci dan siklus hidup, DBA - perubahan skema migrasi data dan upgrade versi, DBA - backup restore PITR dan uji pemulihan, Sistem analis - kontrak API contract-first, Sistem analis - desain database efisien, BCP dan DR (BIA RTO-RPO strategi latihan), SRE dan observabilitas (SLI SLO alert postmortem), Secure SDLC - keamanan dalam siklus pengembangan, Manajemen risiko berbasis ISO 31000, Standar teknis dan keamanan SNAP versi 1.0.2, QRIS dan BI-FAST sebagai infrastruktur BI (penunjuk)]
---
## Inti
- **Kebenaran mengalahkan kecepatan**: fitur cepat yang salah menghitung uang adalah insiden.
- **Ledger adalah sumber kebenaran saldo** (append-only; koreksi lewat jurnal pembalik) ([[Payment - desain ledger double-entry append-only]]).
- **Operasi yang mengubah uang idempoten** ([[Payment - idempotensi dan konsistensi untuk uang]]).
- **Timeout bukan gagal**: dana tertahan, status ditanyakan ke sumber, tanpa refund otomatis ([[Payment - peta alur pembayaran pelaku mesin status dan alur dana]]).
- **Rekonsiliasi harian tiga arah wajib**; selisih punya pemilik dan tenggat ([[Payment - rekonsiliasi tiga arah dan penyelesaian (settlement)]]).
- **Uang disimpan dalam satuan terkecil bertipe pasti**, tanpa float, bersama kode mata uang.
- **RULES H15 dan H16 berlaku**; regulasi BI hanya lewat tautan ke catatan terverifikasi.

## Detail
### Router: tugas lawan catatan
| Tugas | Baca |
|---|---|
| Memetakan alur pembayaran (push atau pull, transfer, QR, dompet, VA, debit langsung, kartu), pelaku, mesin status, callback, alur dana | [[Payment - peta alur pembayaran pelaku mesin status dan alur dana]] |
| Merancang ledger: akun, jurnal, double-entry, append-only, saldo, hold, multi mata uang, tipe uang, skema SQL, invarian | [[Payment - desain ledger double-entry append-only]] |
| Idempotensi, status tak pasti, mesin status, double spend, balapan saldo, outbox, saga, urutan pesan | [[Payment - idempotensi dan konsistensi untuk uang]] |
| Rekonsiliasi harian, file settlement, pencocokan, selisih, suspense, penutupan buku | [[Payment - rekonsiliasi tiga arah dan penyelesaian (settlement)]] |
| Sengketa, pengaduan, refund, chargeback, reversal, bukti, tenggat | [[Payment - sengketa refund reversal dan chargeback]] |
| Deteksi fraud, aturan risiko, limit, velocity, KYC terkait transaksi, tinjauan manual | [[Payment - kontrol fraud risiko dan limit transaksi]]; operasi KYC, AML, scam, dan akun mule di [[Fraud KYC dan AML operasi]] |
| Data kartu, kredensial, tokenisasi, enkripsi, kunci, HSM, lingkup keamanan data pembayaran | [[Payment - keamanan data akun pembayaran kartu kunci dan kredensial mitra]] |
| Integrasi dengan bank, switching, PJP lain, penyedia; kontrak, sandbox, uji sertifikasi, cadangan mitra | [[Payment - integrasi dengan infrastruktur dan standar pembayaran Indonesia]] |
| Pengujian uang, simulasi mitra, uji kekacauan, runbook, pemantauan, insiden, rilis bertahap | [[Payment - operasi pemantauan insiden uang DR dan pengujian]] |
| Dasar sinkron lawan asinkron, outbox, saga di level backend umum | [[Backend - kapan sinkron kapan asinkron kapan masuk antrean]], [[Backend - konkurensi resiliensi dan transaksi]] |
| Perubahan skema atau data produksi pada tabel ledger | [[DBA - perubahan skema migrasi data dan upgrade versi]], [[DBA - backup restore PITR dan uji pemulihan]] |
| Kewajiban hukum PJP, SNAP, QRIS, BI-FAST, dana nasabah, APU-PPT | [[Regulasi Bank Indonesia untuk PJP]] lalu catatan regulasi yang ditunjuk; dana float uang elektronik: [[Dana float uang elektronik PJP]] |
| Analogi kliring dan penyelesaian di pasar modal, kustodi dan rekonsiliasi | [[Pasar modal - kliring dan penyelesaian transaksi]], [[Pasar modal - kustodi pencatatan kepemilikan dan rekonsiliasi]] |

### Alur merancang fitur yang menggerakkan uang
1. **Tulis gerakan uangnya dulu, sebelum layar atau API.** Dari akun mana ke akun mana, siapa pemilik dana pada tiap titik waktu, kapan gerakan itu final dan tak bisa dibatalkan, siapa yang menanggung kalau salah. Satu kalimat per langkah.
2. **Gambar mesin status** transaksi dengan status "tak pasti" sebagai warga kelas satu, dan tentukan siapa atau apa yang bisa memindahkannya ke status akhir.
3. **Rancang jurnalnya.** Untuk tiap peristiwa (berhasil, gagal, tak pasti, dibalik, biaya) tulis baris debit dan kredit. Kalau jurnal tidak bisa ditulis, desainnya belum selesai.
4. **Tentukan kunci idempotensi** di setiap batas: klien ke server, server ke mitra, antrean ke konsumer, callback masuk.
5. **Rancang jalur tak pasti dan rekonsiliasi**: query status, batas waktu, akun transit, sumber rekonsiliasi, pemilik selisih.
6. **Tetapkan risiko dan limit**: limit per transaksi dan per periode ditegakkan di server, aturan fraud, kontrol koreksi manual (maker-checker).
7. **Jawab H15** (empat domain) dan, bila menyentuh database produksi, **H16**.
8. **Uji jalur gagal lebih banyak daripada jalur sukses**: duplikat, timeout, callback terlambat, urutan terbalik, crash di tengah, mitra mati ([[Payment - operasi pemantauan insiden uang DR dan pengujian]]).
9. **Rilis bertahap dengan kill switch**, pantau selisih uang sebagai metrik utama, siapkan rollback yang berupa jurnal pembalik, bukan UPDATE.
10. **Catat keputusan sebagai ADR berstatus usulan** (H10) dan hasilnya di inbox (H4); jangan menyimpulkan kepatuhan.

### Gerbang keselamatan uang (wajib terjawab sebelum rilis)
Jawaban "tidak berlaku" harus beralasan. Pertanyaan yang belum terjawab dicatat sebagai risiko terbuka dengan pemilik dan tanggal, bukan dilewati.

| Gerbang | Pertanyaan wajib | Bukti yang diminta |
|---|---|---|
| **Invarian ledger** | Setiap perubahan uang berupa jurnal yang seimbang per mata uang? Jurnal append-only dan koreksi lewat pembalik? Saldo tersimpan dapat dibangun ulang dari jurnal dan dicek otomatis? Ada akun transit dan suspense yang terpantau? | Tes invarian lulus, kueri verifikasi saldo, contoh jurnal tiap peristiwa |
| **Idempotensi** | Kunci dibuat siapa, disimpan di mana, bersama efeknya dalam satu transaksi? Kunci sama dengan payload beda ditolak? Retry aman di semua lapisan, termasuk callback masuk dan job terjadwal? | Tes duplikat konkuren, skema kunci unik, tabel perilaku |
| **Status tak pasti** | Timeout dan putus koneksi dipetakan ke "tak pasti"? Dana tertahan sampai pasti? Ada query status, jadwal, batas waktu, dan eskalasi manual? Pengguna melihat "diproses", bukan "gagal"? | Mesin status, tes timeout, runbook |
| **Rekonsiliasi** | Sumber eksternal mana, seberapa sering, toleransi selisih berapa (default nol)? Selisih punya pemilik, antrean, dan umur maksimum? Total dana nasabah di ledger cocok dengan dana nyata? | Laporan rekonsiliasi contoh, dasbor selisih |
| **Limit** | Limit per transaksi, harian, dan velocity ditegakkan di server? Batas yang bersumber dari regulasi dibaca dari catatan terverifikasi, tidak dari ingatan? Perubahan limit lewat persetujuan dan tercatat? | Konfigurasi limit, tes batas, rujukan catatan regulasi |
| **Keamanan** | H15 terjawab (sistem, data, komunikasi data, akses dan jaringan)? Data kartu dan kredensial sesuai lingkup yang disepakati ([[Payment - keamanan data akun pembayaran kartu kunci dan kredensial mitra]])? Aksi koreksi dan pembukaan blokir dipisah (pembuat dan pemberi persetujuan)? Webhook dan callback bertanda tangan? | Jawaban H15, daftar peran, tes negatif akses |
| **Rollback** | Fitur bisa dimatikan tanpa deploy (kill switch)? Transaksi yang sedang berjalan tuntas atau dibalik dengan benar saat dimatikan? Koreksi data lewat jurnal pembalik? Perubahan database memenuhi H16 (backup dengan restore terbukti, uji di lingkungan setara, rencana rollback)? | Rencana rollback, hasil latihan, catatan H16 |
| **Operasi** | Metrik uang (selisih rekonsiliasi, umur transaksi tak pasti, saldo transit, antrean DLQ) ada alarmnya? Runbook insiden uang ada dan pernah dilatih? Kewajiban notifikasi insiden ke otoritas dikenali (baca [[PBI 2 2024 dan PADG 24 2024 keamanan sistem informasi dan ketahanan siber]])? | Alarm, runbook, daftar kontak |

### Prinsip lintas catatan
| Prinsip | Artinya dalam praktik |
|---|---|
| Kebenaran mengalahkan kecepatan | Pilih kunci baris dan transaksi atomik dulu; cache dan optimasi sesudah ada bukti dan tes invarian |
| Ledger sumber kebenaran | Layanan lain boleh menyimpan salinan, tapi keputusan uang diambil dari ledger, bukan dari cache atau replica |
| Tak ada ubah atau hapus | Salah = jurnal baru yang membalik; sejarah tidak ditulis ulang |
| Idempotensi di setiap batas | Tiap batas antar komponen punya kunci dan perilaku duplikat yang tertulis |
| Tak pasti bukan gagal | Dua kesalahan mahal: menganggap sukses padahal gagal, dan menganggap gagal padahal sukses; tahan dana dan tanya |
| Rekonsiliasi sebagai jaring pengaman terakhir | Desain tidak boleh mengandalkan rekonsiliasi untuk menutupi bug, tetapi harus ada untuk menangkap yang lolos |
| Satuan terkecil, tipe pasti, kode mata uang | Tidak ada float; JSON antar sistem membawa uang sebagai string atau integer terbatas |
| Pemisahan tugas | Orang atau layanan yang membuat koreksi bukan yang menyetujuinya |
| Fakta dari sumber | Regulasi dari catatan terverifikasi, perilaku mitra dari kontrak dan uji, bukan dugaan |
| Semua jalur gagal diuji | Uji duplikat, timeout, urutan terbalik, dan crash di tengah operasi, bukan hanya jalur bahagia |

### Domain pemilik dan konteks
Pola yang sama berlaku untuk penyelenggara jasa pembayaran, perbankan digital, gadai saham ([[Gadai saham (kerangka)]]), dan supply chain financing ([[Supply chain SCM dan SCF]]): setiap fasilitas, pencairan, pelunasan, dan biaya adalah gerakan uang yang harus punya jurnal, kunci idempotensi, dan rekonsiliasi. Detail domain (jaminan saham, tagihan pemasok) ada di hub masing-masing; hub ini hanya fondasi pembayaran dan ledger.

### Batas
- Pembagian hub: regulasi dan perizinan di [[Regulasi Bank Indonesia untuk PJP]]; backend umum di [[Backend engineering]]; database di [[Administrasi database (DBA)]]; strategi uji di [[QA Lead dan manajemen pengujian]]; operasi dan DR di [[BCP dan DR (BIA RTO-RPO strategi latihan)]].
- Bahasa, versi, database, broker, dan platform ditentukan user atau dibaca dari proyek; contoh SQL di catatan anggota bergaya PostgreSQL dan ilustratif, wajib diuji di versi yang dipakai.
- Catatan ini rujukan metode, bukan nasihat hukum atau pernyataan kepatuhan.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| Gerbang keselamatan uang, alur rancang, dan prinsip lintas catatan | praktik umum, bukan klaim sumber | (rekayasa pembayaran dan akuntansi umum) |
| Kewajiban notifikasi insiden KKS ada di catatan regulasi dan terverifikasi di sana | cocok (dirujuk dari catatan kit, tidak diulang) | catatan kit PBI 2 2024 dan PADG 24 2024 keamanan sistem informasi dan ketahanan siber (verified 2026-10-30) |
| Isi regulasi PJP, SNAP, QRIS, BI-FAST, dana nasabah tidak diulang di sini | tak terverifikasi di hub ini (hanya ditunjuk) | baca catatan regulasi yang ditunjuk router |
| Klaim spesifik standar dan produk | lihat Jejak verifikasi di catatan anggota | (sembilan catatan met-pay-*) |

## Verifikasi (2026-11-05): belum
ISO 31000, PADG 24/2024, PBI 2/2024, dan QRIS (PADG 21/18/2019) sudah cocok. BI-FAST dan SNAP versi 1.0.2 belum dicek.
Status `verified` tetap belum sampai alasan ini tertutup.

## Verifikasi (2026-11-06)
Klaim yang dikutip dicek ke sumber resmi, referensi praktik umum, atau catatan kit yang sudah terverifikasi.
- ISO 31000:2018: https://scc-ccn.ca/standardsdb/standards/8164398
- BI-FAST (FAQ resmi Bank Indonesia): https://www.bi.go.id/id/fungsi-utama/sistem-pembayaran/ritel/infrastruktur/Documents/FAQ_BI-FAST.pdf
- SNAP versi 1.0.2 (pengumuman ASPI, September 2024): https://apidevportal.aspi-indonesia.or.id/
- PBI 6/2026, PADG 32/2025, PBI 2/2024, PADG 24/2024, POJK 22/2023, QRIS PADG 21/18/2019: catatan kit dan sumber Bank Indonesia yang sudah terverifikasi (lihat catatan terkait)

## Verifikasi (2026-11-06): SNAP 1.0.2
Pembaruan (2026-11-06): pengumuman di halaman beranda SNAP Developer Site (apidevportal.aspi-indonesia.or.id, operator ASPI) menyatakan spesifikasi SNAP, standar teknis dan keamanan, serta standar data dan spesifikasi teknis telah direvisi menjadi versi 1.0.2 September 2024. Klaim versi 1.0.2 dengan demikian cocok dengan sumber resmi operator. Koreksi atas pembaruan lain di catatan ini yang menyebut versi 1.0.2 tidak didukung: pencarian sebelumnya tidak memuat pengumuman tersebut.
