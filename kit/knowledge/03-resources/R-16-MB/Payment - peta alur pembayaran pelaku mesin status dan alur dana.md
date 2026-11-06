---
node_id: met-pay-arsitektur-alur-pembayaran
node_para: resource
title: Payment - peta alur pembayaran, pelaku, mesin status, dan alur dana
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-06
summary: Peta alur pembayaran (push, pull, transfer, QR, dompet, VA, debit langsung, kartu), pelaku, mesin status dengan status tak pasti, callback, pembatalan, biaya, dan kapan dana nasabah benar-benar berpindah.
part_of: [Payment dan ledger engineering]
relates: [Payment - desain ledger double-entry append-only, Payment - idempotensi dan konsistensi untuk uang, Payment - rekonsiliasi tiga arah dan penyelesaian (settlement), Payment - sengketa refund reversal dan chargeback, Payment - integrasi dengan infrastruktur dan standar pembayaran Indonesia, Payment - keamanan data akun pembayaran kartu kunci dan kredensial mitra, Backend - keamanan komunikasi data koneksi dan jaringan, Backend - kapan sinkron kapan asinkron kapan masuk antrean, Sistem analis - kontrak API contract-first, Standar teknis dan keamanan SNAP versi 1.0.2, QRIS dan BI-FAST sebagai infrastruktur BI (penunjuk), UU 3 2011 tentang transfer dana, Regulasi Bank Indonesia untuk PJP]
---
## Inti
- **Tiga pertanyaan**: siapa memulai (push atau pull), siapa pelakunya, dan **kapan dana nyata berpindah** (bukan saat layar bilang sukses).
- **Transaksi adalah mesin status**, bukan boolean; status "tak pasti" sah dan bukan gagal.
- **Otorisasi, penangkapan, dan penyelesaian** adalah tiga peristiwa berbeda.
- **Sinkron untuk keputusan, asinkron untuk penyelesaian**; callback bisa duplikat atau palsu, verifikasi lewat query status.
- **Pembatalan dan refund** adalah transaksi baru yang merujuk asli.
- **Biaya dihitung sekali**, disimpan sebagai fakta, tak dihitung ulang saat refund.
- **Aturan SNAP, QRIS, BI-FAST, dan perizinan PJP** dari catatan regulasi terverifikasi ([[Standar teknis dan keamanan SNAP versi 1.0.2]], [[QRIS dan BI-FAST sebagai infrastruktur BI (penunjuk)]], [[Regulasi Bank Indonesia untuk PJP]]).

## Detail
### Push lawan pull
| Aspek | Push (kredit) | Pull (debit) |
|---|---|---|
| Siapa memulai | Pembayar memerintahkan dananya dikirim ke penerima | Penerima (atau pihak ketiga) menarik dana dari pembayar berdasarkan otorisasi atau mandat |
| Contoh | Transfer rekening ke rekening, QR yang dipindai pembayar, bayar ke virtual account | Debit langsung dengan mandat, kartu, autodebet |
| Risiko khas | Salah tujuan (sulit ditarik kembali), penipuan rekayasa sosial | Sengketa "saya tidak mengizinkan", mandat kedaluwarsa atau dicabut, saldo kurang saat tarik |
| Finalitas | Bergantung jalur: bisa final seketika atau baru final setelah kliring | Biasanya ada jendela sengketa dan penolakan balik |
| Titik kendali | Validasi tujuan, limit, konfirmasi pengguna | Manajemen mandat, retry terjadwal, penanganan penolakan |

Pertanyaan praktis: **siapa yang menanggung bila dana salah jalan, dan berapa lama jendela untuk menariknya?** Jawabannya menentukan desain tahan dana, konfirmasi, dan sengketa ([[Payment - sengketa refund reversal dan chargeback]]).

### Metode pembayaran dan implikasi rancangan
| Metode | Model | Hal yang menentukan desain |
|---|---|---|
| Transfer rekening ke rekening | Push | Jalur (real time atau batch kliring) menentukan finalitas dan jendela status tak pasti; validasi nomor tujuan; referensi unik per perintah |
| QR | Push, pembayar memindai kode penerima (mode ditampilkan penerima) atau penerima memindai kode pembayar (mode ditampilkan pembayar) | Isi kode QR mengikuti standar; nominal statis lawan dinamis; kedaluwarsa kode; satu kode dipindai dua kali |
| Dompet elektronik | Saldo di ledger penyelenggara | Transfer antar dompet di sistem sendiri hanya jurnal internal tanpa pihak luar (cepat dan pasti); top up dan tarik dana melibatkan jalur luar (lihat alur dana) |
| Virtual account | Push ke nomor rekening virtual yang dipetakan ke tagihan atau nasabah | Pemetaan nomor ke tagihan, nominal tetap atau bebas, kedaluwarsa, bayar kurang atau lebih, bayar ganda, notifikasi dari bank ke sistem |
| Debit langsung | Pull dengan mandat | Siklus mandat (daftar, aktif, cabut), jadwal tarik, penanganan gagal tarik, retry berbatas |
| Kartu | Pull, model empat pihak | Otorisasi, penangkapan, kliring, penyelesaian terpisah; chargeback; lingkup data kartu ([[Payment - keamanan data akun pembayaran kartu kunci dan kredensial mitra]]) |

Catatan standar: spesifikasi EMVCo untuk kode QR pembayaran memuat dua mode (ditampilkan konsumen dan ditampilkan pedagang) dan templat muatan data; **QRIS memakai standar nasional yang ditetapkan BI**, rincian dan kewajibannya di [[QRIS dan BI-FAST sebagai infrastruktur BI (penunjuk)]] dan catatan yang ditunjuknya. Kerangka pesan ISO 20022 (kelompok pesan untuk inisiasi pembayaran, kliring dan penyelesaian, serta laporan kas) dan ISO 8583 (pesan transaksi kartu) sering muncul di integrasi bank; format pasti ditentukan kontrak mitra ([[Payment - integrasi dengan infrastruktur dan standar pembayaran Indonesia]]).

### Pelaku dan perannya
| Pelaku | Peran generik | Pertanyaan rancangan |
|---|---|---|
| Penerbit (issuer) | Memegang dana atau kredit pembayar dan menyetujui atau menolak | Apa yang dikembalikan saat timeout? Batas waktu jawaban? |
| Akuirer (acquirer) | Melayani penerima atau pedagang dan meneruskan transaksi ke penerbit | Kapan dana penerima dikreditkan? Siapa menanggung chargeback? |
| Penyelenggara (PJP, wallet, payment gateway) | Menyediakan layanan ke pengguna, mengelola akun dan transaksi | Ledger milik siapa? Dana nasabah dipegang siapa? |
| Switching | Meneruskan dan merutekan pesan antar peserta | Rute cadangan, format pesan, status dari switching lawan dari penerbit |
| Kliring dan penyelesaian | Menghitung posisi neto lalu memindahkan dana antar peserta | Jadwal siklus, file posisi, cut-off |
| Bank | Memegang rekening dana nyata, memberi jalur transfer | Laporan mutasi, notifikasi masuk, jam operasional |

Satu perusahaan bisa memegang beberapa peran sekaligus. Peran yang diizinkan dan syaratnya per jenis penyelenggara dibaca dari [[Regulasi Bank Indonesia untuk PJP]] dan [[UU 3 2011 tentang transfer dana]], bukan dari tabel ini.

### Siklus hidup dan mesin status
| Status | Arti | Uang di ledger | Transisi sah ke |
|---|---|---|---|
| DIBUAT | Perintah diterima dan divalidasi, belum ada klaim ke mitra | Belum ada, atau hold dana pembayar | DIOTORISASI, GAGAL, TAK_PASTI |
| DIOTORISASI | Pihak berwenang menjanjikan dana (janji, belum pindah) | Hold atau pencatatan di akun transit | DITANGKAP, GAGAL (void), TAK_PASTI |
| DITANGKAP | Klaim atas dana ditetapkan (jumlah akhir) | Jurnal klaim (mis. kewajiban ke penerima) | SELESAI, DIBALIK, TAK_PASTI |
| SELESAI | Dana nyata sudah berpindah atau finalitas jalur tercapai | Akun transit kosong, jurnal penyelesaian | DIBALIK (hanya lewat transaksi refund atau chargeback baru) |
| GAGAL | Pasti tidak terjadi, tidak ada efek tersisa | Hold dilepas atau jurnal pembalik | (akhir) |
| DIBALIK | Efeknya dibatalkan oleh transaksi lain | Jurnal pembalik atau jurnal refund | (akhir) |
| TAK_PASTI | Tidak diketahui hasilnya (timeout, putus koneksi, respons ambigu) | **Dana tetap tertahan di transit** | SELESAI, GAGAL, DIBALIK setelah kepastian didapat |

Aturan mesin status:
1. **Hanya transisi di tabel yang sah**; transisi lain ditolak dan dicatat. Status akhir tidak berubah.
2. **Transisi dilakukan dengan compare-and-set** (ubah hanya bila status saat ini sesuai), supaya dua pekerja tidak saling menimpa ([[Payment - idempotensi dan konsistensi untuk uang]]).
3. **Setiap transisi ditulis ke tabel riwayat append-only**: dari status, ke status, penyebab, sumber (respons, callback, query, rekonsiliasi, manual), waktu, pelaku.
4. **Status yang ditampilkan ke pengguna dipetakan dari status internal**; TAK_PASTI tampil sebagai "sedang diproses".
5. **Jenis transaksi tertentu menyingkat siklus** (transfer internal dompet langsung DIBUAT ke SELESAI dalam satu transaksi database), tetapi tetap memakai mesin status yang sama.

### Sinkron lawan asinkron, dan callback
**Klasifikasikan setiap sinyal dari mitra menjadi tiga: pasti sukses, pasti gagal, atau tak pasti.** Salah klasifikasi inilah sumber uang hilang atau dobel.

| Sinyal dari mitra atau jaringan | Klasifikasi | Tindakan |
|---|---|---|
| Respons sukses eksplisit dengan nomor referensi mitra | Pasti sukses | Transisi ke status berikut, simpan referensi mitra |
| Penolakan bisnis eksplisit (dana tak cukup, rekening tak valid, limit) | Pasti gagal | Lepas hold, simpan alasan, jangan retry |
| Respons "diterima untuk diproses" (mis. 202) atau status "pending" | Tak pasti (sedang jalan) | Tunggu callback atau query status; jangan retry dengan referensi baru. Arti 202 menurut RFC 9110: diterima, belum tentu selesai |
| Timeout, koneksi putus setelah kirim, 504 dari perantara, respons tak terbaca | Tak pasti | Masuk TAK_PASTI, tahan dana, query status dengan referensi yang sama |
| Kesalahan sebelum permintaan keluar (validasi lokal, kredensial) | Pasti gagal | Tidak ada efek di luar; boleh retry setelah diperbaiki |
| 5xx dari mitra tanpa kejelasan efek | Tak pasti kecuali kontrak mitra menyatakan lain | Perlakukan seperti timeout |

**Callback masuk** (notifikasi dari mitra):
- Autentikasi dan tanda tangan diverifikasi sebelum logika bisnis; tolak yang tak sah ([[Backend - keamanan komunikasi data koneksi dan jaringan]]).
- **Idempoten**: id kejadian atau referensi mitra disimpan; kiriman ulang menghasilkan 2xx tanpa efek ganda.
- **Tak bergantung urutan**: callback sukses bisa tiba sebelum respons sinkron permintaan awal selesai; mesin status harus menerimanya atau memarkirnya.
- **Jangan percaya isi callback sebagai satu-satunya bukti** untuk transaksi bernilai besar; konfirmasi lewat query status ke sumber bila kontrak mitra menyediakannya.
- Balas cepat dengan 2xx lalu proses asinkron ([[Backend - kapan sinkron kapan asinkron kapan masuk antrean]]), supaya mitra tidak mengirim ulang karena lambat.
- Standar SNAP memuat aturan header, penolakan referensi ganda, dan kode status transaksi; baca di [[Standar teknis dan keamanan SNAP versi 1.0.2]] dan jangan menyalin angkanya ke kode tanpa cek ke dokumen standar.

### Timeout dan status tak pasti
- **Timeout klien bukan bukti gagal**: permintaan mungkin sudah sampai dan diproses. Retry buta berisiko dua kali debit; refund otomatis berisiko dua kali ganti rugi.
- Waktu tunggu per langkah dibuat tertulis (timeout koneksi, timeout baca, batas total), dan **total waktu penyelesaian dibuat lebih pendek dari kesabaran pengguna di layar tetapi tidak dipaksakan menjadi "gagal"**: setelah batas layar, pengguna melihat "diproses" dan hasil menyusul.
- Protokol penyelesaian (query status, jadwal retry, eskalasi manual, rekonsiliasi) ada di [[Payment - idempotensi dan konsistensi untuk uang]] dan [[Payment - rekonsiliasi tiga arah dan penyelesaian (settlement)]].

### Pembatalan dan pengembalian
| Istilah | Kapan | Siapa memulai | Efek ledger |
|---|---|---|---|
| Void | Setelah otorisasi, sebelum penangkapan atau penyelesaian | Penyelenggara atau pedagang | Hold dilepas atau jurnal pembalik dari akun transit |
| Cancel | Perintah belum dikirim atau belum diproses mitra | Pengguna atau sistem | Hold dilepas |
| Reversal otomatis | Sistem membalik karena kegagalan, timeout, atau duplikat yang terdeteksi | Sistem | Jurnal pembalik dengan penyebab dan kunci idempotensi sendiri |
| Refund | Setelah selesai; pedagang mengembalikan uang pembeli | Pedagang atau penyelenggara | Transaksi baru berlawanan arah merujuk transaksi asli; bisa sebagian |
| Return (dana ditolak balik) | Bank penerima menolak (rekening tak valid, ditutup) | Pihak penerima atau jalur | Dana kembali ke transit lalu ke pembayar |
| Chargeback | Pemegang kartu menyengketakan lewat penerbit | Penerbit atau pemegang kartu | Proses sengketa, lihat [[Payment - sengketa refund reversal dan chargeback]] |

Prinsip: **tidak ada UPDATE pada transaksi asli untuk "membatalkannya"**; pembalik adalah catatan baru, jurnalnya baru, dan keduanya tertaut.

### Biaya dan perhitungan
| Hal | Praktik |
|---|---|
| Jenis | Biaya admin ke pengguna, biaya diskon pedagang, biaya ke mitra dan switching, pajak atas biaya (mengikuti ketentuan perpajakan, tidak dibahas di sini) |
| Penetapan | Tarif dibaca dari konfigurasi berversi; **snapshot tarif dan id versi tarif disimpan pada transaksi** supaya refund dan sengketa dapat direproduksi |
| Waktu hitung | Saat otorisasi atau penangkapan sesuai produk; **sekali**, hasilnya jadi baris jurnal terpisah (pendapatan biaya, utang pajak, beban mitra) |
| Pembulatan | Aturan tertulis (mode pembulatan, per transaksi lawan agregat), aritmetika desimal pasti, selisih pembulatan ke akun khusus bila perlu; pembagian ke beberapa pihak memakai alokasi sisa supaya jumlahnya tepat |
| Refund | Kebijakan eksplisit: biaya dikembalikan atau tidak, penuh atau proporsional; direkam di jurnal, bukan dihitung ulang dari tarif saat ini |
| Batas dan tarif dari regulasi | Dibaca dari catatan regulasi (mis. ketentuan biaya QRIS ditetapkan BI di [[QRIS dan BI-FAST sebagai infrastruktur BI (penunjuk)]] lewat catatan yang ditunjuknya); jangan memasang angka dari ingatan |

### Alur dana: kapan uang nasabah benar-benar berpindah
**Ada dua realitas yang harus selalu bisa dijelaskan bersama**: (1) *klaim di ledger* (apa yang penyelenggara berutang kepada nasabah dan merchant) dan (2) *dana nyata* di rekening bank dan di posisi kliring. Pembayaran sering mengubah klaim seketika, sedangkan dana nyata pindah belakangan.

Contoh fiktif (angka dan akun rekaan) bayar QR dari dompet:

| Waktu | Peristiwa | Klaim di ledger | Dana nyata |
|---|---|---|---|
| T0 | Nasabah A membayar Rp50.000 ke merchant M | Kewajiban ke A turun, kewajiban ke M naik (dikurangi biaya) | Belum ada yang pindah; dana tetap di rekening dana yang sama |
| T0 sampai T+n | Penyelenggara menunggu siklus penyelesaian | Utang ke M tercatat | Tidak berubah |
| T+n | Penyelesaian ke M | Utang ke M dilunasi | **Dana nyata keluar dari rekening bank ke rekening M** |

Contoh top up lewat virtual account: dana nyata masuk ke rekening bank lebih dulu (bank memberi tahu), baru klaim A di ledger dinaikkan. Urutannya penting: **jangan menaikkan klaim sebelum dana nyata terkonfirmasi**, kecuali ada kebijakan risiko tertulis (mis. kredit instan dengan batas).

| Jalur | Dana nyata pindah ketika | Risiko di jeda |
|---|---|---|
| Transfer keluar real time | Saat jalur menyatakan sukses; sebelum itu tak pasti | Timeout di tengah; klaim sudah dikurangi tapi dana mungkin belum keluar |
| Pembayaran ke merchant dari dompet | Saat penyelesaian terjadwal ke merchant | Merchant sengketa atau refund sebelum penyelesaian; selisih biaya |
| Top up VA | Saat bank menerima dana | Notifikasi hilang atau terlambat; bayar ganda |
| Kartu | Setelah kliring dan penyelesaian, bukan saat otorisasi | Chargeback, reversal otorisasi, selisih kurs |

Pemisahan dana nasabah dari dana milik penyelenggara dibahas sebagai konsep ledger di [[Payment - desain ledger double-entry append-only]]; **kewajiban hukumnya dibaca dari catatan regulasi PJP**, bukan dari sini.

### Anti-pattern
- Status boolean `berhasil` tanpa status tak pasti; timeout langsung ditulis gagal; refund otomatis dari timeout.
- Kirim ulang ke mitra dengan nomor referensi baru; callback dipercaya tanpa verifikasi dan tanpa dedup.
- Mengubah baris transaksi asli saat refund; menghitung ulang biaya dengan tarif hari ini.
- Menaikkan saldo nasabah sebelum dana nyata terkonfirmasi tanpa kebijakan risiko.
- Satu status "selesai" untuk otorisasi, penangkapan, dan penyelesaian sekaligus.
- Menganggap janji otorisasi sama dengan dana yang sudah ada.

### Kapan jangan
- Jangan membuat mesin status rumit untuk transfer internal murni dalam satu database; satu transaksi database dengan jurnal seimbang cukup.
- Jangan merancang jalur sendiri bila ada jalur nasional wajib atau standar yang ditetapkan (QRIS, SNAP); ikuti dan rujuk catatannya.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| Push lawan pull, mesin status, siklus otorisasi-penangkapan-penyelesaian, alur dana, biaya, pembatalan | praktik umum, bukan klaim sumber | (rekayasa pembayaran umum) |
| HTTP 202 berarti diterima untuk diproses, belum tentu selesai; badan respons sebaiknya menunjukkan status | cocok | https://www.rfc-editor.org/rfc/rfc9110.html (bagian 15.3.3, diakses 2026-11-03) |
| HTTP 504: gateway atau proksi tidak menerima respons tepat waktu dari hulu | cocok | https://www.rfc-editor.org/rfc/rfc9110.html (bagian 15.6.5, diakses 2026-11-03) |
| Spesifikasi EMVCo untuk QR pembayaran memuat mode ditampilkan konsumen dan ditampilkan pedagang serta templat muatan data | cocok | https://www.emvco.com/emv-technologies/qr-codes/ (diakses 2026-11-03) |
| ISO 20022 mengelompokkan pesan per area bisnis (inisiasi pembayaran, kliring dan penyelesaian, kas) | tak terverifikasi (situs resmi iso20022.org menjawab 403 pada dua halaman; hanya sumber sekunder bank dan SWIFT lewat WebSearch, tidak cukup) | https://www.iso20022.org/about-iso-20022 (gagal 403) |
| ISO 8583 sebagai standar pesan transaksi kartu | tak terverifikasi (tidak diperiksa ke sumber resmi ISO) | (tidak ada) |
| Isi SNAP (idempotensi referensi, status transaksi) dan QRIS tidak diulang di sini | dirujuk dari catatan kit terverifikasi | catatan kit Standar teknis dan keamanan SNAP versi 1.0.2 dan QRIS dan BI-FAST sebagai infrastruktur BI (penunjuk) (verified 2026-10-30) |

## Verifikasi (2026-11-05): belum
ISO 20022, ISO 8583:2023, dan RFC 9110 sudah cocok. BI-FAST dan SNAP versi 1.0.2 belum dicek ke dokumen resmi.
Status `verified` tetap belum sampai alasan ini tertutup.

## Verifikasi (2026-11-06)
Klaim yang dikutip dicek ke sumber resmi, referensi praktik umum, atau catatan kit yang sudah terverifikasi.
- ISO 20022: https://www.iso.org/standard/20022-1
- ISO 8583:2023: https://scc-ccn.ca/standardsdb/standards/8180255
- RFC 9110 HTTP Semantics (IETF, Juni 2022): https://datatracker.ietf.org/doc/html/rfc9110
- BI-FAST (FAQ resmi Bank Indonesia): https://www.bi.go.id/id/fungsi-utama/sistem-pembayaran/ritel/infrastruktur/Documents/FAQ_BI-FAST.pdf
- SNAP versi 1.0.2 (pengumuman ASPI, September 2024): https://apidevportal.aspi-indonesia.or.id/
- PBI 6/2026, PADG 32/2025, PBI 2/2024, PADG 24/2024, POJK 22/2023, QRIS PADG 21/18/2019: catatan kit dan sumber Bank Indonesia yang sudah terverifikasi (lihat catatan terkait)

## Verifikasi (2026-11-06): SNAP 1.0.2
Pembaruan (2026-11-06): pengumuman di halaman beranda SNAP Developer Site (apidevportal.aspi-indonesia.or.id, operator ASPI) menyatakan spesifikasi SNAP, standar teknis dan keamanan, serta standar data dan spesifikasi teknis telah direvisi menjadi versi 1.0.2 September 2024. Klaim versi 1.0.2 dengan demikian cocok dengan sumber resmi operator. Koreksi atas pembaruan lain di catatan ini yang menyebut versi 1.0.2 tidak didukung: pencarian sebelumnya tidak memuat pengumuman tersebut.
