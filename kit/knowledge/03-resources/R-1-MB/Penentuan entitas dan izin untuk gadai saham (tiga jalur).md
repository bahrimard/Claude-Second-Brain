---
node_id: map-gadai-penentuan-izin
node_para: resource
title: Penentuan entitas dan izin untuk gadai saham (tiga jalur)
type: method
status: draf
source: rekomendasi
updated: 2026-11-02
summary: Tidak ada satu aturan khusus gadai saham. Ada tiga jalur izin (bank, perusahaan pergadaian, perusahaan efek) dengan batasan berbeda dari teks resmi. Pilihan jalur adalah keputusan pemilik dan legal. Bukan nasihat hukum.
part_of: [Gadai saham (kerangka)]
relates: [POJK 40-POJK.03-2017 kredit kepada perusahaan efek dengan agunan saham, POJK 39 Tahun 2024 tentang Pergadaian, POJK 29 Tahun 2025 perubahan atas POJK 39 Tahun 2024 tentang Pergadaian, POJK 6 Tahun 2024 pembiayaan transaksi efek dan short selling, Pohon keputusan regulasi yang berlaku untuk sistem, Pemetaan regulasi ke standar dan metode]
---
## Inti
- **Riset 2026-11-02: tidak ada aturan khusus "gadai saham"**. Tiga jalur, **belum dipilih** (keputusan pemilik dan legal).
- **Jalur 1, bank** ([[POJK 40-POJK.03-2017 kredit kepada perusahaan efek dengan agunan saham]]): saham agunan tambahan, maks 50% harga pasar. Kredit, bukan gadai.
- **Jalur 2, pergadaian** ([[POJK 39 Tahun 2024 tentang Pergadaian]]): teks tidak menyebut saham; dibangun untuk barang fisik. Perlu konfirmasi tertulis OJK.
- **Jalur 3, perusahaan efek** ([[POJK 6 Tahun 2024 pembiayaan transaksi efek dan short selling]]): hanya margin dan short selling, maks 65%. **Pinjaman tunai berjaminan saham tidak punya dasar**.
- **Produk yang dituju belum ditetapkan**; untuk pinjaman tunai, jalur 3 **tidak cocok**.
- **Belum diteliti**: perusahaan pembiayaan, P2P, Lembaga Pendanaan Efek, KSEI.
- **Bukan nasihat hukum**; opini legal dan konfirmasi OJK diperlukan.

## Detail
### Perbandingan jalur
| Aspek | 1. Bank | 2. Perusahaan Pergadaian | 3. Perusahaan Efek |
|---|---|---|---|
| Aturan utama | POJK 40/POJK.03/2017 | POJK 39/2024, diubah POJK 29/2025 | POJK 6/2024 (pengganti dan penyempurna POJK 55/2020) |
| Posisi saham | Agunan tambahan | Benda jaminan (bila saham dianggap benda bergerak) | Jaminan pembiayaan pembelian efek (margin) |
| Batas terbaca | Maks 50% harga pasar; saham tercatat dan bertransaksi; bank tak boleh biayai jual beli saham non-perusahaan efek | Izin OJK; modal disetor Rp2 M sampai Rp100 M; ekuitas Rp1 M sampai Rp50 M; gadai minimal 51% pinjaman; dilarang menggadaikan ulang; maks 20% ekuitas per nasabah | Hanya margin dan short selling; maks 65% nilai jaminan; jual paksa hari Bursa ke-4; tenor maks 12 bulan; per nasabah maks 10% modal kerja bersih; persetujuan Bursa |
| Tidak jelas | Perubahan sejak 2017 | Kelayakan saham tanpa warkat; aturan turunan terbaru kriteria jaminan; angka nilai minimum; peran Penaksir untuk saham | Status perubahan POJK 6/2024; angka haircut Bursa; dasar bagi pinjaman tunai (tidak ada di POJK ini) |
| Tingkat baca | Teks penuh | Teks sebagian (BAB XII, XIII, XVII) plus SEOJK 52/2017 sebagian | Teks penuh (status berlaku belum dicek) |

### Sumber sekunder (belum terverifikasi)
- **Pencatatan jaminan di kustodian**: pemegang rekening dapat mengagunkan efek lewat permohonan ke KSEI, efek dibekukan di sub rekening efek, KSEI menerbitkan surat konfirmasi (dari artikel hukum, bukan peraturan KSEI yang dibaca; satu SK KSEI yang dicoba tidak dapat diakses).
- **UU Perseroan Terbatas Pasal 60 ayat 2**: saham dapat diagunkan dengan gadai atau fidusia sepanjang anggaran dasar tidak menentukan lain (dari artikel hukum).
- **Praktik pasar**: Pegadaian menjalankan gadai efek bersama sekuritas, tenor hingga 90 hari, pernah menunggu izin OJK (berita 2019 sampai 2021; status 2026 belum dicek).
- **Perusahaan pembiayaan (dibaca 2026-11-02, [[POJK 35-POJK.05-2018 perusahaan pembiayaan (anjak piutang)]])**: pinjaman tunai (Fasilitas Dana) maks Rp500 juta per debitur dan maks 25% total piutang; daftar agunan (kendaraan, mesin, tanah, bangunan, kapal, alat berat) **tidak memuat saham**. Tidak cocok untuk pinjaman tunai berjaminan saham sebagaimana adanya.
- **Petunjuk jalur lain (dari pencarian, belum dibuka dan belum terverifikasi)**: P2P lending: POJK 10/2022 dikabarkan **sudah dicabut POJK 40/2024** (27 Desember 2024), jadi petunjuk lama bahwa P2P dilarang memberi jaminan tidak boleh dipakai; isi POJK 40/2024 belum dibaca. Produk pergadaian di luar gadai dan fidusia dikabarkan butuh izin OJK tersendiri (Kontan).
- **Rencana aturan**: OJK menyiapkan kewajiban lapor penjaminan saham perusahaan terbuka 5% ke atas (berita; belum diketahui final).

### Keputusan yang diminta dari pemilik
1. Jalur mana yang dituju (entitas sendiri atau mitra), atau jalur lain yang belum diteliti.
2. Siapa yang meminta konfirmasi tertulis ke OJK soal kelayakan saham di jalur 2 dan pinjaman tunai berjaminan efek oleh perusahaan efek (jalur 3; POJK 6/2024 tidak memberi dasarnya).
3. Apakah legal sudah menilai hukum jaminan (gadai atau fidusia) dan kustodian.

### Dampak ke desain per jalur (analisis)
- LTV: jalur 1 dibatasi 50% harga pasar; jalur 3 maks 65% nilai jaminan setelah haircut Bursa (untuk margin); jalur 2 belum diketahui.
- Jenis saham: jalur 1 tercatat dan bertransaksi; jalur 3 ditetapkan Bursa.
- Skenario uji berubah per jalur: lihat rencana `met-gadai-testing` di [[Gadai saham (kerangka)]].

### Jalur 2 versus saham (analisis dari teks yang dibaca)
| Ketentuan | Bunyi ringkas | Dampak bila jaminannya saham |
|---|---|---|
| Pasal 138 | Dilarang menggunakan, menyimpan di tempat nasabah, memiliki, dan menggadaikan kembali Benda Jaminan | Saham yang dijaminkan tidak boleh dipakai ulang atau dijaminkan lagi ke bank pendana |
| Pasal 144 | Tempat penyimpanan aman dan jaminan diasuransikan; aturan lama menyimpan surat berharga di kluis | Saham tanpa warkat tidak punya wujud fisik; bentuk "penyimpanan" setara belum jelas (pencatatan di kustodian?) |
| Pasal 145 dan 146 | Penaksiran oleh Penaksir bersertifikat, dengan daftar harga pasar wajar | Harga saham ada di bursa; peran Penaksir untuk saham belum jelas |
| Pasal 147 | Pinjaman minimal sekian persen nilai taksiran (lantai); angka dari OJK (aturan lama 75, 70, 60, 50%) | Bukan batas atas LTV; batas atas tidak terbaca; saham mungkin masuk kategori 50% bila tidak diatur khusus |
| Pasal 148 dan 150 | Jatuh tempo: lelang sesuai aturan pelelangan, atau jual sendiri atau kuasa jual maksimal 20 hari kerja | Tidak ada mekanisme margin call dan likuidasi di tengah tenor; jual di bursa lawan lelang belum jelas |
| Pasal 149 | Dikembalikan dalam kondisi fisik sama | Bahasa fisik; perlu tafsir untuk saham |
| Pasal 168 dan 169 | Per nasabah maks 20% ekuitas, kelompok 50%, pihak terkait 50% | Pada ekuitas minimum, batas per nasabah sekitar Rp200 juta (kab/kota), Rp800 juta (provinsi), Rp10 miliar (nasional); hitungan dari ekuitas minimum, ekuitas riil bisa lebih besar |
| Pasal 136 dan 137 | Fidusia boleh sebagai kegiatan lain, gadai minimal 51% pinjaman | Jaminan saham lewat fidusia terbatas maks 49% portofolio pinjaman |
| Pasal 136 ayat 4, 163 | Dilarang di luar lingkup wilayah usaha, termasuk pemasaran digital | Produk nasional butuh lingkup nasional (modal disetor Rp100 miliar, ekuitas Rp50 miliar) |
| Pasal 213 dan 214 | APU-PPT-PPSPM mengikuti POJK sektor jasa keuangan; tetapkan pemilik manfaat | Catatan APU-PPT PJP dan bank yang ada tidak otomatis berlaku |

**Kesimpulan sementara (analisis, bukan nasihat hukum):** jalur 2 secara hukum belum tentu menutup saham, tetapi **modelnya dirancang untuk barang fisik dan jatuh tempo tunggal**. Produk gadai saham dengan margin call dan likuidasi di tengah tenor tidak terlihat dalam teks yang dibaca. Kelayakannya perlu konfirmasi tertulis OJK.

### Pertanyaan konfirmasi ke OJK untuk jalur 2
1. Apakah efek tanpa warkat yang tercatat di kustodian dapat menjadi Benda Jaminan, dan dalam bentuk apa (gadai atau fidusia)?
2. Bagaimana kewajiban penyimpanan dan asuransi (Pasal 144) dipenuhi untuk efek tanpa warkat?
3. Apakah ada mekanisme penjualan di tengah tenor (misalnya saat harga turun) selain lelang saat jatuh tempo?
4. Siapa Penaksir dan bagaimana taksiran untuk saham, serta berapa angka nilai minimum perbandingan yang berlaku?
5. Aturan turunan mana yang berlaku sekarang untuk kriteria Benda Jaminan (SEOJK 52/2017 atau penggantinya)? Apakah PADK yang sedang disusun akan mengatur Efek sebagai Benda Jaminan, dan kapan terbit?
6. Apakah pergadaian berlingkup nasional boleh bermitra dengan perusahaan efek atau kustodian untuk pencatatan jaminan (Pasal 166)?
7. Pasal 157 ayat (4) melarang pinjaman penerusan dan pinjaman bersama "dengan jaminan": apa maksudnya, dan apakah pendanaan bank tetap dimungkinkan bila pinjaman nasabah dijamin saham? (Ditambah 2026-11-02 setelah review; Pasal 157 mengatur pendanaan, bukan kemitraan pencatatan.)

### Langkah verifikasi berikutnya
1. Aturan turunan POJK 39/2024 tentang kriteria Benda Jaminan dan nilai minimum: **dicek 2026-11-02, masih draf** (PADK, berita Kontan 5 Oktober 2026, belum terbit); SEOJK 52/2017 tidak ditemukan dicabut. Sisa: pantau terbitnya PADK; teks penuh POJK 29/2025; BAB yang belum dibaca di POJK 39/2024; JDIH OJK.
2. ~~Teks POJK 6/2024~~ (selesai 2026-11-02). Sisa: peraturan Bursa tentang haircut, status perubahan POJK 6/2024 (cek POJK 32/2024), aturan Lembaga Pendanaan Efek.
3. Peraturan KSEI tentang agunan; status aturan pelaporan penjaminan saham.
4. ~~Status perubahan POJK 40/2017~~ (dicek ringan 2026-11-02, tidak ditemukan perubahan). Sisa: konfirmasi di JDIH OJK dan dampak UU 4/2023.
5. Surat konfirmasi ke OJK untuk jalur 2: disusun per kasus oleh pemilik (draf milik pembuat kit tidak disertakan di starter).
Setiap langkah selesai: naikkan `verified` di catatan regulasi terkait.
