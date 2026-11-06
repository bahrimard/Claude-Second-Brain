---
node_id: met-itaudit-kontrol-aplikasi-data
node_para: resource
title: Audit TI - kontrol aplikasi, keandalan data dan laporan (IPE), EUC, dan analitik data
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-05
summary: Kontrol aplikasi (input, proses, output, interface, rekonsiliasi, otorisasi), keandalan laporan dan data sebagai bukti (IPE), spreadsheet (EUC), analitik data, kontrol otomatis lawan manual, kaitan ITGC.
part_of: [IT audit]
relates: [Audit TI - IT General Controls (akses perubahan operasi pengembangan), Audit TI - bukti prosedur sampling dan kertas kerja, Audit TI - perencanaan berbasis risiko scoping walkthrough dan RCM, Audit TI - program audit ringkas per domain, Audit TI - pihak ketiga dan alih daya laporan SOC dan ISAE 3402, Audit TI - temuan peringkat risiko laporan dan tindak lanjut, Secure SDLC - keamanan dalam siklus pengembangan, Administrasi database (DBA)]
---
#rekonsiliasi
## Inti
- **Kontrol aplikasi** menjaga transaksi lengkap, akurat, sah, dan tepat waktu; diuji per alur transaksi.
- **Kontrol otomatis layak diandalkan hanya bila ITGC di bawahnya andal** ([[Audit TI - IT General Controls (akses perubahan operasi pengembangan)]]).
- **Laporan sebagai bukti (IPE) harus diuji dulu** (lengkap, akurat, cukup rinci) ([[Audit TI - bukti prosedur sampling dan kertas kerja]]).
- **Spreadsheet (EUC) yang menopang angka penting** adalah kontrol tanpa pagar: uji rumus, versi, dan akses.
- **Analitik data** menguji populasi penuh, hanya sekuat data dan skripnya.
- **Review manual laporan** diuji dua lapis: keandalan laporan, lalu ketelitian review.
- Rujukan metode; penilaian efektif atas sistem nyata milik auditor berwenang.

## Detail
### Peta kontrol aplikasi
| Kategori | Tujuan kontrol | Contoh kontrol | Uji umum | Bukti yang diminta |
|---|---|---|---|---|
| Input | Hanya data sah, lengkap, dan benar yang masuk | Validasi format dan rentang, cek duplikat, field wajib, total batch, maker-checker | Walkthrough satu transaksi; periksa konfigurasi validasi; coba input tidak valid di lingkungan uji | Tangkapan konfigurasi, spesifikasi validasi, hasil uji, log penolakan |
| Pemrosesan | Logika dan kalkulasi benar, tak ada kehilangan atau pemrosesan ganda | Kalkulasi otomatis (bunga, pajak, biaya), urutan proses, penanganan error dan antrean gagal, penjadwalan job | Reperform kalkulasi dari data sampel; tinjau parameter; periksa antrean gagal dan penanganannya | Parameter dan tabel referensi, log job, daftar error beserta tindak lanjut |
| Output | Keluaran lengkap, benar, dan sampai ke penerima berwenang | Distribusi laporan terkontrol, review pengecualian, penomoran urut | Cocokkan output ke input sampel; cek akses laporan; cek celah nomor urut | Contoh laporan, daftar distribusi, bukti review |
| Antarmuka dan integrasi | Data berpindah antarsistem utuh dan tidak ganda | Total kontrol kirim lawan terima, pemetaan field, penanganan retry dan idempotensi, autentikasi antarsistem | Rekonsiliasi jumlah record dan nilai di kedua ujung; uji kegagalan dan pengiriman ulang; periksa kredensial layanan | Diagram interface, log transfer, laporan rekonsiliasi, daftar akun layanan |
| Rekonsiliasi | Selisih antarsumber terdeteksi dan diselesaikan | Sub-ledger ke buku besar, antarsistem, ke sumber eksternal | Reperform rekonsiliasi sampel; periksa item menggantung dan umurnya; periksa pereview | Rekonsiliasi bertanda tangan atau jejak sistem, daftar item terbuka |
| Otorisasi dalam aplikasi | Hanya peran berwenang yang bisa mencatat, menyetujui, dan mengubah | Matriks peran, limit transaksi, alur persetujuan, pemisahan tugas dalam aplikasi, kontrol override | Bandingkan hak akses dengan matriks peran; uji konflik tugas; periksa log override | Matriks peran, ekspor hak akses, konfigurasi workflow, log override |

### Atribut kontrol dan cara mengujinya
| Jenis | Ciri | Cara menguji | Risiko khas |
|---|---|---|---|
| Otomatis | Dijalankan sistem tanpa campur tangan; konsisten bila konfigurasi tak berubah | Uji desain (logika, konfigurasi), uji sedikit contoh bila ITGC andal; periksa jejak perubahan konfigurasi | Konfigurasi diubah tanpa kontrol, ada jalur pintas atau override, logika salah sejak awal |
| Manual | Dijalankan orang; bukti berupa tanda tangan atau jejak persetujuan | Sampel lebih besar sesuai frekuensi; reperform; wawancara plus inspeksi | Tanda tangan formalitas (rubber stamp), kelelahan, ketergantungan orang |
| Semi-otomatis (review manual atas laporan sistem) | Orang meninjau keluaran sistem dan menindaklanjuti pengecualian | Dua lapis: uji keandalan laporan (IPE), lalu uji review (ambang, ketelitian, tindak lanjut) | Laporan tidak lengkap, ambang terlalu longgar, pengecualian tak ditindak |

Uji negatif (memasukkan data yang seharusnya ditolak) dilakukan di lingkungan uji atau dengan persetujuan tertulis pemilik sistem; jangan menguji di produksi tanpa izin.

### Keterkaitan dengan ITGC
| Domain ITGC | Mengapa penting bagi kontrol aplikasi | Bila lemah |
|---|---|---|
| Perubahan program | Menjaga logika dan konfigurasi kontrol tetap sama sepanjang periode | Kontrol otomatis tak bisa dianggap konsisten; perlu uji lebih luas atau alternatif |
| Akses dan hak istimewa | Mencegah konfigurasi, data, dan hak diubah tanpa wewenang | Otorisasi dalam aplikasi dan pemisahan tugas ikut tak andal |
| Operasi dan job | Memastikan batch dan interface berjalan lengkap dan tepat urutan | Rekonsiliasi dan kelengkapan transfer perlu diuji langsung |
| Pengembangan dan migrasi data | Data dan fungsi baru masuk benar | Saldo awal dan kontrol baru perlu diverifikasi sendiri |
| Backup dan pemulihan | Data yang diandalkan masih utuh dan bisa dipulihkan | Keandalan data historis diragukan |

Cara berpikirnya: ITGC andal memberi dasar untuk mengandalkan kontrol otomatis dengan uji lebih ringan; ITGC lemah memaksa auditor menguji kontrol aplikasi lebih dalam, menambah prosedur lain, atau mencatat batasan. Ini keputusan auditor penanggung jawab dan dicatat di kertas kerja.

### Keandalan laporan dan data bukti (IPE)
IPE (information produced by the entity) adalah data atau laporan buatan entitas yang dipakai auditor sebagai bahan uji atau dasar seleksi sampel.

| Jenis IPE | Contoh | Titik rawan |
|---|---|---|
| Laporan standar sistem | Laporan bawaan aplikasi | Versi laporan, parameter default |
| Laporan atau query kustom | Query SQL, laporan buatan tim | Filter keliru, gabungan tabel salah, perubahan query tak terkontrol |
| Ekstrak data | Dump tabel, ekspor ke berkas | Terpotong, diedit sebelum diserahkan |
| Spreadsheet | Hasil olahan manual | Rumus, hardcode, versi |
| Data dari pihak ketiga | Berkas penyedia layanan | Cakupan, kendali di pihak ketiga ([[Audit TI - pihak ketiga dan alih daya laporan SOC dan ISAE 3402]]) |

Langkah uji (urutan umum):
1. **Pahami sumber dan parameter**: sistem asal, query atau laporan, filter, rentang tanggal, siapa menjalankan.
2. **Uji kelengkapan**: cocokkan jumlah record dan total kontrol ke sumber independen (buku besar, laporan sistem lain, saldo).
3. **Uji akurasi**: reperform nilai sampel ke dokumen sumber atau tampilan layar sistem.
4. **Jaga integritas rantai**: bila memungkinkan, auditor menjalankan atau menyaksikan sendiri pengambilan data; bila tidak, ambil bukti bahwa berkas tidak diubah.
5. **Uji perubahan atas laporan atau query**: kontrol perubahan untuk laporan kustom, bukan hanya untuk aplikasi inti.
6. **Nilai ketelitian**: data cukup rinci untuk tujuan uji (misalnya agregat bulanan tak cukup untuk menguji transaksi individual).
7. **Dokumentasikan** parameter, waktu, orang, hasil rekonsiliasi, dan simpul yang tak bisa dicocokkan.

Gagal pada langkah 2 atau 3 berarti populasi tak boleh dipakai apa adanya; sepakati perbaikan data atau pilih bukti lain.

### End-user computing (spreadsheet dan alat sejenis)
| Risiko | Kontrol yang dicari | Uji |
|---|---|---|
| Rumus salah atau terhapus, nilai ketik langsung (hardcode) | Review independen, proteksi sel, daftar logika | Inspeksi rumus (alat audit formula), reperform, cari konstanta di sel rumus |
| Versi ganda, tanpa pencatatan perubahan | Version control, penamaan, log perubahan | Bandingkan versi, periksa riwayat |
| Akses bebas, bisa diedit siapa saja | Hak akses, lokasi penyimpanan terkontrol | Periksa izin berkas dan folder |
| Makro dan tautan eksternal tak terkendali | Persetujuan makro, inventaris tautan | Periksa makro dan sumber tautan |
| Tak ada backup, bergantung satu orang | Backup, dokumentasi, pengganti | Wawancara plus inspeksi |
| Dipakai untuk pelaporan atau keputusan penting tanpa dikenali | **Inventaris EUC** dan klasifikasi kritikalitas | Minta inventaris, uji kelengkapannya terhadap daftar laporan penting |

Berbasis risiko: pilih EUC yang menopang laporan keuangan, regulator, atau keputusan besar. Untuk yang kritikal, pertimbangkan memindahkannya ke sistem berkontrol (itu rekomendasi, bukan keputusan auditor).

### Pengujian dengan analitik data
| Pertanyaan audit | Data | Logika uji |
|---|---|---|
| Ada transaksi ganda? | Transaksi pembayaran atau input | Cocokkan nomor, pihak, nilai, tanggal |
| Ada penghindaran limit persetujuan? | Transaksi dengan limit | Cari transaksi terpecah tepat di bawah limit |
| Ada pelanggaran pemisahan tugas? | Log pembuat dan penyetuju | Pembuat sama dengan penyetuju |
| Ada celah urutan? | Nomor dokumen | Celah atau duplikat pada urutan |
| Ada aktivitas di luar kewajaran? | Log akses dan transaksi | Di luar jam kerja, akun dormant, hak istimewa dipakai tak lazim |
| Data konsisten antarsistem? | Dua ekstrak | Cocokkan kunci dan total |

Alur kerja: tujuan uji, permintaan data, **validasi data (IPE)**, jalankan skrip, selidiki pengecualian, dokumentasikan skrip dan versi, simpan hasil. Waspadai false positive, salah gabung tabel, data tersaring diam-diam, dan data pribadi dalam ekstrak (minimalkan, samarkan, batasi akses).

### Kegagalan umum
| Kegagalan | Pencegahan |
|---|---|
| Mengandalkan kontrol otomatis padahal ITGC lemah | Nilai ITGC dulu, catat ketergantungan |
| Sampel dari laporan yang tak diuji kelengkapannya | Uji IPE sebelum memilih sampel |
| Menguji konfigurasi sekali tanpa tahu apakah berubah | Periksa log perubahan konfigurasi sepanjang periode |
| Review manual diterima apa adanya | Uji ambang, ketelitian, dan tindak lanjut pengecualian |
| Interface dianggap aman karena "otomatis" | Rekonsiliasi dua ujung dan uji kegagalan |
| Skrip analitik tak terdokumentasi | Simpan skrip, versi, parameter, hasil |
| Spreadsheet kritikal tidak masuk inventaris | Mulai dari daftar laporan penting, bukan dari tebakan |

### Anti-pattern
Menyimpulkan kontrol "efektif" dari demo atau wawancara; memakai laporan yang diserahkan auditee tanpa uji kelengkapan dan akurasi; mengandalkan satu tangkapan layar konfigurasi sebagai bukti sepanjang periode; mengabaikan jalur override dan akun layanan; menjalankan uji negatif di produksi tanpa izin; ekstrak data pribadi mentah di kertas kerja tanpa kebutuhan; auditor menulis atau memperbaiki kontrol auditee lalu mengujinya.

### Kapan jangan
- Butuh uji kontrol umum (akses, perubahan, operasi): [[Audit TI - IT General Controls (akses perubahan operasi pengembangan)]].
- Butuh memilih ukuran sampel dan jenis bukti: [[Audit TI - bukti prosedur sampling dan kertas kerja]].
- Butuh uji infrastruktur, cloud, atau jaringan: [[Audit TI - program audit ringkas per domain]].
- Butuh uji desain kualitas perangkat lunak dan test case: [[QA Lead dan manajemen pengujian]] dan [[Secure SDLC - keamanan dalam siklus pengembangan]], bukan audit kontrol.
- Butuh merumuskan temuan dari hasil uji: [[Audit TI - temuan peringkat risiko laporan dan tindak lanjut]].

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| Standar audit eksternal mengharuskan auditor menilai keandalan informasi buatan entitas, termasuk bukti akurasi dan kelengkapan (ISA 500, versi lama; edisi revisi tak dicek) | cocok (ringkasan hasil pencarian atas berkas IFAC/IAASB; PDF tidak dibuka lagi) | https://www.ifac.org/_flysystem/azure-private/publications/files/A022%202013%20IAASB%20Handbook%20ISA%20500.pdf (via WebSearch 2026-11-03) |
| Uji akurasi dan kelengkapan IPE atau uji kontrol atas IPE, dan evaluasi apakah cukup presisi dan rinci (AS 1105, pandangan staf PCAOB bukan peraturan) | cocok (kutipan pada hasil pencarian atas laman standar PCAOB; laman langsung 403 dan tidak ditembus) | https://pcaobus.org/oversight/standards/auditing-standards/details/AS1105 (via WebSearch 2026-11-03) |
| Standar audit internal global mendorong teknologi untuk menguji populasi penuh dan mewajibkan kertas kerja memuat program analitik dan metode sampling yang dipakai (Standard 14.2) | tak terverifikasi (hanya terbaca dari PDF sebelum larangan membaca PDF; tidak dihitung) | https://www.theiia.org/globalassets/site/standards/globalinternalauditstandards_2024january9.pdf |
| ITAF edisi 5 (26 Feb 2026) memperluas cakupan ke analitik data dan audit agile | cocok | https://www.isaca.org/about-us/newsroom/press-releases/2026/isaca-launches-future-ready-it-audit-framework-update-to-strengthen-digital-trust |
| Kontrol otomatis dapat diuji lebih ringan bila ITGC andal; ITGC lemah mengurangi dasar mengandalkannya | tak terverifikasi (praktik umum; tidak ditemukan teks resmi yang dibaca) | - |
| Taksonomi kategori kontrol aplikasi (input, proses, output, interface, rekonsiliasi, otorisasi) | tak terverifikasi (pengelompokan umum, bukan klaim standar) | - |
| Kontrol dan uji EUC, serta contoh uji analitik | tak terverifikasi (praktik umum) | - |

Catatan ini rujukan metode, bukan opini audit atau nasihat hukum.

## Verifikasi (2026-11-05)
Nama, tahun, dan status standar yang dikutip dicek ke sumber resmi atau katalog. Isi praktik umum dalam catatan ditulis dari praktik umum, bukan dikutip dari standar.
- ITAF 5: https://www.isaca.org/about-us/newsroom/press-releases/2026/isaca-launches-future-ready-it-audit-framework-update-to-strengthen-digital-trust
- ISAE 3402: https://www.ifac.org/system/files/publications/files/basis-for-conclusions-isae.pdf
- PCAOB AS 2201: https://pcaobus.org/oversight/standards/auditing-standards/details/Pages/AS2201.aspx
Untuk COBIT, ISAE 3402, dan ISO/IEC 27001 sumbernya sekunder yang konsisten; teks standarnya belum dibaca langsung.
