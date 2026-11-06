---
node_id: met-pasmod-instrumen-saham-corporate-action
node_para: resource
title: Pasar modal - Saham dan corporate action
type: method
status: draf
source: rekomendasi
updated: 2026-11-03
verified: belum
summary: Saham di BEI dan corporate action untuk perancang sistem: lot, fraksi, ARA/ARB, papan, suspensi, dividen, split, rights, bonus, tanggal cum-ex-recording, dampak ke posisi, harga, agunan, dan idempotensi.
part_of: [Pasar modal]
relates: [Gadai saham (kerangka), POJK 40-POJK.03-2017 kredit kepada perusahaan efek dengan agunan saham, Pasar modal - Sistem perdagangan (OMS), Pasar modal - Valuasi efek haircut dan LTV untuk produk jaminan, Pasar modal - kliring dan penyelesaian transaksi, Pasar modal - kustodi pencatatan kepemilikan dan rekonsiliasi, Backend - konkurensi resiliensi dan transaksi, Sistem analis - desain database efisien, Skenario uji - normal anomaly dan abnormal flow, Tata kelola data berbasis DAMA-DMBOK]
---
## Inti
- **Aturan harga dan satuan saham adalah parameter berversi**, bukan konstanta; simpan dengan tanggal berlaku. Berita sekunder menyebut batas bawah auto rejection diubah Oktober 2026, **belum terkonfirmasi resmi**.
- Halaman BEI (akses 2026-11-03): lot **100 efek** (negosiasi tanpa lot); penyelesaian reguler **T+2**, tunai **T+0**.
- **Corporate action mengubah jumlah efek, harga acuan, dan arus kas** sekaligus; sesuaikan posisi, harga, dan agunan **dalam satu pemrosesan idempoten**.
- **Sumber kebenaran adalah pengumuman resmi** (emiten, bursa, KSEI), bukan hitungan sendiri.
- **Yang menentukan hak adalah recording date**; cum dan ex hanya turunan dan bisa berbeda per pasar.
- **Suspensi membekukan segala yang bergantung pada harga**, termasuk valuasi agunan.
- **Angka punya tanggal akses**; yang tak terverifikasi hanya asumsi, sehingga `verified` belum diisi.

## Detail
### Satuan dan harga (sumber: halaman resmi BEI, akses 2026-11-03)
| Hal | Yang tertulis di halaman resmi | Catatan perancang |
|---|---|---|
| Lot | Pasar reguler dan tunai: 100 efek atau kelipatannya. Pasar negosiasi: tidak round lot | Satu lot = 100 lembar adalah parameter. Simpan posisi dalam **lembar**, tampilkan lot hanya di UI. Saham sisa (odd lot) bisa muncul dari corporate action |
| Fraksi harga | <200: Rp1; 200 sampai <500: Rp2; 500 sampai <2.000: Rp5; 2.000 sampai <5.000: Rp10; >=5.000: Rp25. Ada kolom "maksimum perubahan" (Rp10, Rp20, Rp50, Rp100, Rp250). Halaman mengaitkannya dengan Peraturan II-A Kep-00158/BEI/10-2026 | Validasi harga order terhadap fraksi **di rentang harga yang benar**. Halaman menyatakan fraksi dan jenjang maksimum berlaku untuk satu hari bursa penuh, disesuaikan hari berikutnya bila harga penutupan pindah rentang |
| Acuan harga batas | Harga previous; harga teoretis hasil tindakan korporasi; harga perdana untuk saham yang baru tercatat; atau nilai wajar dari penilai usaha | Harga teoretis corporate action ditetapkan bursa; sistem mengambil, bukan menghitung sendiri (lihat bagian dampak) |
| Penyelesaian | Reguler T+2, tunai T+0, negosiasi menurut kesepakatan. Reguler dan tunai dijamin KPEI, negosiasi tidak | Detail kliring: [[Pasar modal - kliring dan penyelesaian transaksi]] |

### Batas auto rejection (ARA atas, ARB bawah)
Tabel di halaman resmi (akses 2026-11-03) untuk **Saham Papan Utama, Ekonomi Baru, dan Pengembangan**:

| Rentang harga | AR atas | AR bawah |
|---|---|---|
| Rp1 sampai Rp10 | Rp1 | Rp1 |
| Rp11 sampai Rp14 | 35% | Rp1 |
| Rp15 sampai Rp200 | 35% | 7% |
| >Rp200 sampai Rp5.000 | 25% | 7% |
| >Rp5.000 | 20% | 7% |

Untuk **Papan Akselerasi dan Papan Pemantauan Khusus**: Rp1 sampai Rp10 batasnya Rp1; di atas Rp10 sebesar 10% (atas dan bawah). Halaman juga memuat baris tersendiri untuk ETF dan DIRE, DINFRA, HMETD, dan waran; baris HMETD hanya bertanda "-" untuk persentase, jangan ditafsirkan sebagai "tanpa batas" atau "nol" tanpa konfirmasi.

**Yang tidak bisa dipastikan dari sumber resmi:**
- Halaman menyebut "batasan persentase yang efektif diberlakukan saat ini" tanpa **tanggal berlaku** dan tanpa masa berakhir. Pemberitaan sekunder (petunjuk saja) menyebut batas bawah asimetris 7% berlaku sejak 19 Oktober 2026 sampai 31 Desember 2026 dengan evaluasi berkala; bila benar, tabel di atas bisa berubah lagi pada akhir tahun. **Tak terverifikasi.**
- Tabel punya kolom "Volume" (tertulis ">50.000 lot atau >5% jumlah efek tercatat") pada baris pertama; maknanya tidak jelas dari ekstraksi teks dan tidak ditafsirkan di sini.
- Aturan sebelumnya yang pernah berlaku (mis. ARB 15%) berbeda; data historis harus menyimpan versi aturan per tanggal.

### Papan pencatatan (sumber: halaman resmi saham BEI, akses 2026-11-03)
| Papan | Sifat menurut halaman resmi | Implikasi sistem |
|---|---|---|
| Papan Utama | Disebut sebagai papan pencatatan di halaman resmi; kriterianya tidak dibaca | Atribut papan memengaruhi tabel auto rejection dan sesi pra-pembukaan |
| Papan Pengembangan | Disebut sebagai papan pencatatan; kriterianya tidak dibaca | Idem |
| Papan Akselerasi | Untuk emiten aset skala kecil atau menengah yang belum memenuhi syarat Papan Pengembangan; bisa pindah papan | Auto rejection berbeda dari papan lain |
| Papan Ekonomi Baru | Syarat pencatatan setara Papan Utama plus karakteristik tertentu; notasi **K**, **I**, **N** | Notasi adalah atribut instrumen yang perlu disimpan; N dipakai untuk saham hak suara multipel di Papan Utama atau Pengembangan |
| Papan Pemantauan Khusus | Segmen untuk efek dengan kondisi tertentu; perdagangan **periodic call auction**, harga minimum Rp1, "maximum price movement: tidak berlaku" | Jam dan aturan order berbeda; saham bisa berpindah papan karena kondisi, jadi papan adalah **atribut berjangka waktu**, bukan atribut statis |

Mengapa penting: papan menentukan batas harga, sesi, dan (untuk pembiayaan) kelayakan efek margin. Halaman resmi menyebut efek margin harus tercatat di papan tertentu dan memenuhi kriteria likuiditas serta free float; daftar efek margin dan short selling ditetapkan bursa dan diumumkan berkala. Cek daftarnya dari sumber bursa, jangan hardcode.

### Suspensi dan unsuspensi
| Hal | Status |
|---|---|
| Bentuk pengumuman | Halaman resmi BEI "Suspension" (akses 2026-11-03) memuat daftar pengumuman "Penghentian Sementara Perdagangan (Suspend)" dan "Pembukaan Penghentian Sementara Perdagangan (Unsuspend)" per emiten dengan tanggal. Contoh terbaca: suspensi satu emiten pada 2026-10-30 yang mencakup saham **dan waran terstruktur** turunannya, dibuka kembali pada 2026-11-02 |
| Dasar dan lamanya suspensi | Teks peraturan BEI tentang suspensi tidak bisa dibaca (berkas PDF diblokir bagi alat ini). Ringkasan hasil pencarian menyebut beberapa alasan umum, tetapi **tak terverifikasi**, jadi tidak ditulis di sini |
| Nasib order terbuka saat suspensi | **Tak terverifikasi.** Jangan berasumsi order otomatis dibatalkan atau dipertahankan; ambil dari panduan teknis BEI dan uji di lingkungan uji bursa |

Prinsip rekayasa: simpan status perdagangan per instrumen (aktif, suspensi, papan khusus) sebagai **riwayat berjangka waktu** dengan sumber dan waktu terima pengumuman. Hentikan penerimaan order baru begitu status suspensi diterima, dan tandai valuasi agunan sebagai "harga terakhir, tidak likuid" bukan memakai harga lama seolah-olah segar ([[Pasar modal - Valuasi efek haircut dan LTV untuk produk jaminan]]).

### Jenis corporate action dan perlakuannya
Klasifikasi di bawah dari halaman layanan KSEI (akses 2026-11-03): corporate action **wajib** (tanpa instruksi pemegang rekening) dan **sukarela** (perlu instruksi).

| Jenis | Efek pada jumlah | Efek pada harga | Arus kas | Catatan sumber (KSEI) |
|---|---|---|---|---|
| Dividen tunai | Tetap | Turun mendekati nilai dividen pada ex date (prinsip umum) | Kas masuk bersih pajak | Sistem KSEI menghitung dividen bersih per pemegang menurut pajak masing-masing, didistribusikan pada tanggal distribusi ke rekening yang berhak pada recording date |
| Dividen saham | Bertambah | Turun proporsional (umum) | Tidak ada | Didistribusikan KSEI; pajak dihitung sistem per pemegang |
| Saham bonus | Bertambah | Turun proporsional (umum) | Tidak ada | Penanganan mirip dividen saham; halaman menyebut pajak tidak diperhitungkan |
| Stock split dan reverse split (pemecahan, penggabungan) | Berubah menurut rasio, nilai total tetap (umum) | Disesuaikan menurut rasio (umum) | Tidak ada | Halaman KSEI menggolongkannya sebagai mandatory conversion: jumlah efek berubah otomatis menurut rasio dari emiten atau BAE |
| Rights issue (HMETD) | Hak didistribusikan menurut rasio; saham bertambah bila di-exercise | Harga teoretis memperhitungkan hak (umum) | Bayar saat exercise | Distribusi HMETD ke rekening yang berhak pada recording date; exercise lewat C-BEST adalah voluntary; sisa HMETD yang tidak di-exercise dihapus otomatis setelah jatuh tempo. Halaman BEI: HMETD hanya diperdagangkan di pasar tunai dan negosiasi pada Sesi I |
| Waran | Hak didistribusikan menurut rasio | n/a | Bayar saat exercise | Dapat diperdagangkan atau di-exercise |
| Merger dan akuisisi | Berubah menurut rasio penukaran | Sesuai perjanjian | Tergantung | KSEI menggolongkan sebagai mandatory conversion; **detail aturan per kasus tak terverifikasi** |
| Buyback | Jumlah saham beredar emiten turun; posisi pemegang tidak berubah | Tidak langsung | Dana emiten, bukan pemegang | Halaman OJK menyebut POJK 13/2023 (berlaku 2023-07-20) mengatur buyback tanpa persetujuan RUPS saat pasar berfluktuasi signifikan dan mencabut POJK 2/POJK.04/2013 serta SEOJK 3/SEOJK.04/2020. Detail ketentuan buyback biasa tak dibaca |

Kolom bertanda "(umum)" adalah prinsip umum, bukan ketentuan bursa. Harga teoretis dan rumusnya ditetapkan bursa per kejadian; sistem Anda menyimpan **harga teoretis resmi** dan faktor penyesuaian yang diumumkan.

**Ketentuan stock split dan reverse split (OJK, ringkasan POJK 15/2022 di ojk.go.id, dibaca 2026-11-03):** pemecahan dan penggabungan wajib mencakup seluruh saham dalam klasifikasi yang sama; perlu persetujuan RUPS dan, untuk saham tercatat, persetujuan prinsip bursa; wajib dilaksanakan paling lambat 30 hari setelah RUPS dengan kemungkinan penundaan paling lama 30 hari dalam kondisi tertentu; pada penggabungan, emiten tercatat wajib menunjuk satu pihak yang membeli saham yang tidak memenuhi satuan perdagangan. Ini ringkasan resmi, bukan teks pasal, dan status berlaku terkini tidak dinyatakan di halaman OJK; sebelum dipakai sebagai kewajiban hukum, baca teks penuh dan cek perubahan.

### Tanggal penting
| Tanggal | Arti umum | Contoh dari surat KSEI (satu emiten, akses 2026-11-03) |
|---|---|---|
| Cum date | Hari terakhir pembeli masih mendapat hak | Pasar reguler dan negosiasi: 7 Mei 2026. Pasar tunai: 11 Mei 2026 |
| Ex date | Hari pertama pembeli tidak lagi mendapat hak; harga disesuaikan | Pasar reguler dan negosiasi: 8 Mei 2026. Pasar tunai: 12 Mei 2026 |
| Recording date | Posisi pemegang pada akhir hari ini yang berhak | 11 Mei 2026 |
| Payment atau distribution date | Dana atau efek hasil didistribusikan | 26 Mei 2026 |

Catatan baca: pemetaan tanggal ke baris diambil dari berkas PDF berkolom yang tata letaknya berantakan saat diekstrak, lalu dicocokkan dengan pola T+2 (cum reguler Kamis 7 Mei, ex Jumat 8 Mei, recording Senin 11 Mei adalah dua hari bursa setelah cum). Pola itu hanya dari **satu contoh**; **jangan menurunkan aturan umum cum-ex dari sini**. Ambil tanggal per kejadian dari pengumuman, jangan hitung sendiri. Surat KSEI yang sama menyebut laporan entitlement anggota (MER), jendela pengecekan tarif pajak per pemegang, dan batas waktu melapor selisih ke KSEI: **tarif pajak dan entitlement bersumber dari KSEI**, bukan dari sistem perusahaan efek.

### Dampak pada sistem dan agunan
| Area | Dampak | Penanganan |
|---|---|---|
| Posisi | Jumlah berubah (split, bonus, rights, penggabungan) | Terapkan entitlement resmi sebagai transaksi penyesuaian tercatat dengan referensi kejadian; jangan menimpa saldo |
| Harga | Harga ex date tidak sebanding dengan harga sebelumnya | Simpan harga mentah dan faktor penyesuaian; harga historis untuk grafik atau backtest memakai harga disesuaikan, harga transaksi tetap mentah |
| Valuasi | Nilai pasar posisi harus kontinu di sekitar ex date | Hitung dengan jumlah dan harga pada sisi tanggal yang sama; uji bahwa nilai total tidak melompat karena split |
| Order terbuka | Harga limit bisa menjadi tidak relevan setelah split atau dividen | Kebijakan eksplisit: batalkan atau sesuaikan order terbuka pada ex date; **cek perilaku bursa**, jangan diasumsikan |
| Saham yang dijaminkan | Jumlah agunan dan nilainya berubah; hak dividen dan hak lain tetap menjadi isu perjanjian | Selaraskan agunan dengan entitlement, hitung ulang LTV setelah penyesuaian, putuskan lewat kontrak siapa menerima dividen tunai atau saham bonus; lihat [[Gadai saham (kerangka)]] dan [[POJK 40-POJK.03-2017 kredit kepada perusahaan efek dengan agunan saham]]. Isi aturan agunan tidak dikutip di sini |
| Pajak dan pelaporan | Tarif pajak dividen dihitung per pemegang oleh KSEI | Terima hasil hitung KSEI; jangan membuat tabel pajak sendiri tanpa konfirmasi pajak |

### Desain pemrosesan corporate action
1. **Model data**: `corporate_action` (id kejadian, instrumen, jenis, rasio atau nilai per saham, tanggal cum/ex/recording/payment per pasar, status, sumber, versi) dan `ca_entitlement` (id kejadian, rekening atau sub-rekening, jumlah hak, pajak, status). Skema umum: [[Sistem analis - desain database efisien]].
2. **Idempotensi**: kunci unik (id kejadian, rekening, jenis hak). Pemrosesan ulang menghasilkan hasil yang sama; sebuah kejadian yang diperbarui emiten (jadwal berubah, rasio dikoreksi) dicatat sebagai **versi baru yang membatalkan versi lama**, bukan timpa diam-diam. Prinsip umum: [[Backend - konkurensi resiliensi dan transaksi]].
3. **Tahapan**: terima pengumuman, validasi dan simpan, jadwalkan, proses pada tanggal efektif, rekonsiliasi dengan entitlement KSEI, alarm bila selisih. Rekonsiliasi posisi: [[Pasar modal - kustodi pencatatan kepemilikan dan rekonsiliasi]].
4. **Urutan dan jendela**: proses sebelum pembukaan hari ex date; blokir sementara order atau perhitungan yang membaca posisi setengah jadi.
5. **Sumber data**: halaman resmi BEI (status suspensi, aturan), KSEI (jadwal dan entitlement), pengumuman emiten (keterbukaan informasi). Vendor data pihak ketiga hanya pelengkap; selisih dengan sumber resmi harus terdeteksi dan sumber resmi menang.
6. **Tata kelola data**: kualitas, kepemilikan, dan lineage data corporate action: [[Tata kelola data berbasis DAMA-DMBOK]].

### Anti-pattern
- Meng-hardcode lot, fraksi, dan persentase auto rejection di kode atau di aplikasi klien.
- Menghitung dividen bersih, pajak, atau rasio sendiri tanpa menyandingkan dengan entitlement resmi.
- Menimpa saldo atau harga lama saat corporate action sehingga tidak bisa diaudit atau di-rollback.
- Memakai harga lama tanpa penyesuaian pada grafik atau valuasi sehingga tampak "crash" atau "naik" palsu di ex date.
- Mengasumsikan cum dan ex sama di semua pasar (contoh KSEI menunjukkan tanggal berbeda di pasar reguler/negosiasi dan tunai).
- Menganggap saham suspensi masih punya harga segar di valuasi agunan.

### Kapan jangan
- **Jangan memakai catatan ini sebagai sumber angka** untuk keputusan produk, limit, atau perjanjian tanpa menengok halaman resmi hari itu; aturan berubah dan catatan ini punya tanggal akses.
- Jangan membangun mesin corporate action penuh bila perusahaan hanya menerima agunan dan sudah mendapat entitlement dari kustodian atau KSEI; cukup konsumsi dan rekonsiliasi.
- Jangan menerapkan rumus harga teoretis buatan sendiri untuk keputusan transaksi; itu hanya untuk estimasi internal dan harus ditandai estimasi.

### Uji (arahan)
Skenario uji minimal (pola di [[Skenario uji - normal anomaly dan abnormal flow]]): split dan reverse split dengan odd lot; dividen tunai di tanggal berbeda per pasar; pemrosesan ganda (idempotensi); koreksi jadwal oleh emiten; suspensi dan unsuspensi di tengah hari; agunan yang terkena split; order terbuka saat ex date; waran terstruktur ikut suspensi.

### Batas dan asumsi terbuka
- **Asumsi:** pemisahan "prinsip umum" pada kolom harga, rumus penyesuaian, dan perilaku order terbuka bukan ketentuan resmi.
- **Tak terverifikasi:** dasar dan lama suspensi, perilaku order saat suspensi, ketentuan merger dan akuisisi per kasus, ketentuan buyback biasa, tanggal berlaku dan masa berakhir batas auto rejection saat ini.
- Pertanyaan untuk pemilik: apakah perusahaan menerima entitlement langsung dari KSEI atau lewat kustodian; siapa menerima dividen dan hak lain atas saham jaminan menurut perjanjian.

### Jejak verifikasi (2026-11-03)
Akses halaman BEI lewat browser pane (WebFetch dan curl diblokir 403); berkas PDF BEI tidak dibuka (memicu unduhan, tidak dilakukan tanpa izin).

| Klaim | Hasil | Sumber |
|---|---|---|
| Lot reguler dan tunai 100 efek; negosiasi tanpa lot | cocok | https://www.idx.co.id/id/produk/mekanisme-dan-jam-perdagangan |
| Tabel fraksi harga lima rentang dan kolom maksimum perubahan; dikaitkan dengan Kep-00158/BEI/10-2026 | cocok | https://www.idx.co.id/id/produk/mekanisme-dan-jam-perdagangan |
| Fraksi berlaku sehari penuh, disesuaikan bila penutupan pindah rentang | cocok | https://www.idx.co.id/id/produk/mekanisme-dan-jam-perdagangan |
| Tabel auto rejection (Papan Utama, Ekonomi Baru, Pengembangan; Akselerasi dan Pemantauan Khusus) dengan persentase yang ditulis di atas | cocok (isi halaman pada tanggal akses) | https://www.idx.co.id/id/produk/mekanisme-dan-jam-perdagangan |
| Tanggal berlaku dan masa berakhir batas auto rejection yang tertulis | tak terverifikasi (halaman resmi tidak mencantumkan; berita sekunder menyebut 19 Okt sampai 31 Des 2026) | petunjuk: https://market.bisnis.com/read/20261019/7/2013651/bei-pangkas-batas-auto-rejection-bawah-arb-jadi-asimetris-7 |
| Arti kolom "Volume" pada tabel auto rejection | tak terverifikasi | https://www.idx.co.id/id/produk/mekanisme-dan-jam-perdagangan |
| Acuan harga: previous, harga teoretis tindakan korporasi, harga perdana, nilai wajar penilai | cocok | https://www.idx.co.id/id/produk/mekanisme-dan-jam-perdagangan |
| Penyelesaian reguler T+2, tunai T+0, negosiasi sesuai kesepakatan; reguler dan tunai dijamin KPEI | cocok | https://www.idx.co.id/id/produk/mekanisme-dan-jam-perdagangan |
| HMETD hanya diperdagangkan di pasar tunai dan negosiasi Sesi I | cocok | https://www.idx.co.id/id/produk/mekanisme-dan-jam-perdagangan |
| Papan Akselerasi, Ekonomi Baru (notasi K, I, N), Pemantauan Khusus (periodic call auction, harga minimum Rp1) | cocok | https://www.idx.co.id/id/produk/saham |
| Ada pengumuman suspend dan unsuspend per emiten, termasuk waran terstruktur turunan | cocok | https://www2.idx.co.id/en/news/suspension |
| Dasar dan lama suspensi; perilaku order saat suspensi | tak terverifikasi (teks peraturan tak terbaca) | https://www.idx.co.id/Media/hnenqs11/peraturan_nomor_i_l_suspensi_efek.pdf (hanya muncul di hasil pencarian) |
| Klasifikasi corporate action wajib dan sukarela, perlakuan dividen, saham bonus, HMETD, mandatory conversion | cocok | https://web.ksei.co.id/services/types/corporate-action |
| Jenis jadwal corporate action yang dipublikasikan KSEI | cocok | https://web.ksei.co.id/publications/corporate-action-schedules/mix-dividend |
| Contoh jadwal cum, ex, recording, pembayaran (satu emiten); pemetaan baris dari PDF berkolom | cocok dengan catatan (pemetaan disimpulkan dari urutan teks dan pola T+2) | https://web.ksei.co.id/Announcement/Files/JASS_DIV_20260511_ID.pdf |
| Aturan umum cum-ex lintas emiten | tak terverifikasi | (satu contoh saja) |
| Ringkasan POJK 15/2022: RUPS, persetujuan prinsip bursa, 30 hari, penunjukan pembeli odd lot | cocok (ringkasan resmi, bukan teks pasal) | https://www.ojk.go.id/id/regulasi/Documents/Pages/Pemecahan-Saham-dan-Penggabungan-Saham-oleh-Perusahaan-Terbuka/RINGKASAN%20POJK%2015%20-%202022.pdf |
| Status berlaku POJK 15/2022 saat ini | tak terverifikasi (halaman OJK tidak menyatakan) | https://ojk.go.id/id/regulasi/Pages/Pemecahan-Saham-dan-Penggabungan-Saham-oleh-Perusahaan-Terbuka.aspx |
| POJK 13/2023 (berlaku 2023-07-20) dan pencabutan POJK 2/POJK.04/2013 serta SEOJK 3/SEOJK.04/2020 | cocok (ringkasan halaman OJK) | https://ojk.go.id/id/regulasi/Pages/Kebijakan-dalam-Menjaga-Kinerja-dan-Stabilitas-Pasar-Modal-dalam-Kondisi-Pasar-yang-Berfluktuasi-secara-Signifikan.aspx |
| Aturan merger dan akuisisi, buyback biasa | tak terverifikasi | (tidak dibaca) |

Catatan ini rujukan untuk perancang sistem dan analis, bukan nasihat keuangan, investasi, pajak, atau hukum.

## Verifikasi (2026-11-05): belum
POJK 15/2022 sudah dibaca dari ringkasan resmi OJK (lihat tabel). POJK 13/2023 sudah ada. POJK 2/2013 dan POJK 40/2017 belum dicek satu per satu.
Status `verified` tetap belum sampai alasan ini tertutup.

## Verifikasi (2026-11-06): belum
Catatan koreksi (2026-11-06): koreksi sebelumnya keliru. Pencarian web pada sesi ini tidak menemukan POJK 15/2022, tetapi catatan ini sudah memuat ringkasan resmi OJK untuk POJK 15/2022 (dibaca 2026-11-03), jadi kutipan dipertahankan. POJK 13/2023 dan POJK 40/2017 sudah ada. POJK 2/2013 sudah digantikan POJK 13/2023.
Status `verified` tetap belum sampai alasan ini tertutup.

## Verifikasi (2026-11-06)
Kriteria: setiap peraturan yang dikutip dicek keberadaan dan status berlakunya ke sumber OJK atau catatan kit yang sudah terverifikasi. Isi praktik umum dalam catatan ditulis dari praktik umum.
- POJK 15/2022 (pemecahan dan penggabungan saham, ringkasan OJK dibaca 2026-11-03): https://www.ojk.go.id/id/regulasi/Documents/Pages/Pemecahan-Saham-dan-Penggabungan-Saham-oleh-Perusahaan-Terbuka/RINGKASAN%20POJK%2015%20-%202022.pdf
- POJK 13/POJK.04/2023 (stabilitas pasar modal, menggantikan POJK 2/2013): catatan sumber media, POJK 13/2023 sudah dicek sebelumnya
- POJK 2/POJK.04/2013 (pembelian kembali saham, dicabut POJK 13/POJK.04/2023): https://ojk.go.id/id/regulasi/Pages/POJK-tentang-Pembelian-Kembali-Saham.aspx
- POJK 40/POJK.03/2017 (kredit dengan agunan saham, berlaku): https://ojk.go.id/id/regulasi/Pages/Kredit-atau-Pembiayaan-kepada-Perusahaan-Efek-dan-Kredit-atau-Pembiayaan-dengan-Agunan-Saham-.aspx
