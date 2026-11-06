---
node_id: met-testauto-strategi-piramida
node_para: resource
title: Strategi otomasi - apa yang diotomatiskan, piramida, trophy, honeycomb, dan ROI
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-03
summary: Memilih apa yang diotomatiskan dan di level mana: piramida lawan trophy lawan honeycomb, ROI otomasi, kriteria kandidat, arsitektur kerangka uji, kepemilikan, metrik bermakna, dan anti-pattern.
part_of: [Otomasi pengujian dan performance testing]
relates: [QA Lead dan manajemen pengujian, Risk-based testing untuk QA Lead, Metrik dan pelaporan pengujian, Memilih dan mengelola test tool (seleksi ROI lifecycle), Defect management untuk QA Lead (workflow triage data improvement), Git - review MR kolaborasi dan dokumen kontribusi, Strategi pengujian - piramida dan teknik desain tes, Skenario uji - normal anomaly dan abnormal flow, Frontend - strategi tes UI, Test automation - uji unit komponen dan integrasi, Test automation - UI dan end-to-end, Test automation - CI pipeline paralelisasi retry dan pengelolaan uji flaky]
---
## Inti
- **Tanya dulu: tes ini membuktikan risiko apa di level termurah?** Otomasi tanpa itu hanya memindahkan kerja manual menjadi kode rapuh.
- **Piramida, trophy, dan honeycomb adalah heuristik, bukan hukum**: piramida untuk logika internal, trophy untuk kolaborasi, honeycomb untuk interaksi antar-layanan.
- **Dorong tes ke level terendah yang masih membuktikan risikonya**; jika tes tinggi gagal tanpa tes rendah, tambahkan tes rendah.
- **ROI otomasi = nilai yang dilindungi dikurangi biaya bangun dan pelihara selama umur tes.** Biaya pelihara hampir selalu lebih besar dari biaya tulis.
- **Persen cakupan saja metrik pamer**; ukur juga kualitas asersi, waktu umpan balik, dan insiden yang lolos.
- Otomasi dipilih dari risiko ([[QA Lead dan manajemen pengujian]], [[Risk-based testing untuk QA Lead]]); skenario dari [[Skenario uji - normal anomaly dan abnormal flow]].

## Detail
### Apa yang diotomatiskan, apa tidak
| Kandidat kuat | Kandidat lemah |
|---|---|
| Regresi yang dijalankan tiap commit atau rilis | Fitur yang berubah tiap sprint dan belum stabil |
| Logika bisnis dan aturan hitung (uang, biaya, bunga, limit) | Tampilan yang butuh penilaian subyektif |
| Kontrak API dan skema | Uji eksplorasi dan penemuan bug baru |
| Data besar atau kombinasi banyak (parameter, batas, pairwise) | Alur sekali pakai atau jarang dijalankan |
| Alur kritis yang merugikan bila rusak (masuk, transaksi, pembayaran) | Pengecekan yang lebih murah dilakukan sekali manual lalu dibuang |
| Pemeriksaan keamanan dan performa berulang | Integrasi dengan pihak ketiga yang tak bisa dikendalikan atau di-fake |

Otomasi tidak menggantikan uji eksplorasi manusia. Menurut Fowler, temuan eksplorasi sebaiknya dijadikan tes otomatis bila memungkinkan, sehingga keduanya saling memberi makan.

### Kriteria kandidat otomasi (skor sederhana)
Beri skor 1 sampai 3, jumlahkan, dan putuskan bersama tim; ambang ditetapkan tim.
| Kriteria | Pertanyaan | 3 poin bila |
|---|---|---|
| Risiko | Dampak bila rusak? | Uang, data, keamanan, atau kepatuhan |
| Frekuensi | Seberapa sering dijalankan? | Tiap commit atau tiap rilis |
| Stabilitas | Seberapa sering perilakunya berubah? | Jarang berubah |
| Keterujian | Mudah dibuat deterministik? | Input dan hasil dapat dikendalikan |
| Biaya pelihara | Seberapa mahal menjaga tetap hijau? | Murah (level rendah, tanpa lingkungan lengkap) |
| Nilai informasi | Apakah kegagalannya menunjuk sebab? | Gagal menunjuk satu komponen |

### Bentuk portofolio tes: tiga model
| Model | Asal | Inti pesan | Cocok bila | Hati-hati |
|---|---|---|---|---|
| Piramida | Dipopulerkan Mike Cohn (2009), dibahas Fowler | Banyak tes kecil cepat, sedikit tes lebar di puncak | Ada banyak logika internal yang terisolasi; monolit atau layanan dengan inti bisnis kompleks | Nama lapisan sering dikacaukan (UI, E2E, dan kustomer itu tiga sifat berbeda) |
| Trophy | Kent C. Dodds | Analisis statis di dasar, lalu unit, banyak integrasi, sedikit E2E di puncak | Aplikasi UI atau layanan tipis di mana nilai ada pada kolaborasi komponen | Definisi "integrasi" berbeda-beda antar tim; sertakan tipe dan lint sebagai lapisan nyata |
| Honeycomb | Spotify (mikroservis) | Mayoritas tes integrasi (satu layanan terisolasi dengan titik interaksinya), sedikit tes detail implementasi, nyaris tanpa tes "integrated" (bergantung layanan lain) | Mikroservis kecil di mana kompleksitas ada di interaksi, bukan di kode internal | Tes integrasi harus memakai fake atau kontrak untuk layanan lain, bukan layanan hidup |

Catatan jujur:
- Fowler menyebut pengecualian: bila tes tingkat tinggi cepat, andal, dan murah diubah, tes tingkat rendah bisa lebih sedikit. Jadi bentuk mengikuti biaya dan keandalan, bukan dogma.
- Tidak ada rasio resmi yang berlaku universal. Pakai bentuk sebagai arah, lalu ukur: waktu umpan balik, tingkat flaky, dan di level mana bug sebenarnya lolos.
- Istilah "unit" bergantung tim: bisa satu fungsi, satu kelas, atau gugus kecil kelas (lihat [[Test automation - uji unit komponen dan integrasi]]).

### Menghindari duplikasi lintas level
1. Tulis tes di level terendah yang bisa membuktikan risikonya.
2. Bila bug lolos ke level atas, tulis tes regresi di level terendah yang bisa menangkapnya.
3. Hapus tes tingkat atas yang menduplikasi cakupan tingkat bawah; jangan mempertahankannya karena sudah terlanjur dibuat.
4. Tiap level punya pertanyaan sendiri (logika, kolaborasi, kontrak, alur pengguna); bila dua level menjawab pertanyaan yang sama, salah satunya berlebih.

### ROI otomasi
| Komponen | Isi | Catatan |
|---|---|---|
| Biaya bangun | Kerangka, data uji, lingkungan, pelatihan, tulis tes | Satu kali, tetapi sering diremehkan |
| Biaya pelihara | Perbaiki tes patah karena perubahan sah, atasi flaky, upgrade pustaka dan peramban | Berulang tiap sprint; dominan di tes UI |
| Biaya jalan | Waktu CI, infrastruktur, lisensi | Tumbuh dengan jumlah dan lamanya tes |
| Nilai | Bug tertangkap lebih awal, waktu regresi manual yang dihemat, keyakinan merge dan rilis, biaya insiden yang dicegah | Hitung dengan data (jam manual, insiden lalu), bukan klaim |
| Titik impas | Berapa kali tes dijalankan sebelum nilai melebihi biaya | Tes yang dijalankan tiap commit impas cepat; tes yang dijalankan setahun sekali jarang |

Rumus kasar: nilai kumulatif = (jumlah eksekusi x biaya manual yang diganti) + (insiden dicegah x biaya insiden); bandingkan dengan biaya bangun + pelihara + jalan. Isi angka dari data tim sendiri. Untuk pemilihan alat dan ROI level proyek, lihat [[Memilih dan mengelola test tool (seleksi ROI lifecycle)]].

### Arsitektur kerangka uji yang mudah dipelihara
| Prinsip | Praktik | Anti-pattern |
|---|---|---|
| Lapisan terpisah | Tes memanggil lapisan domain uji (builder, klien API, page object), bukan detail teknis langsung | Selektor atau URL tersebar di ratusan tes |
| Satu tempat berubah | Perubahan UI atau API dikoreksi di satu lapisan | Edit massal di semua tes |
| Data lewat builder dan seed | Pembuat data uji yang bisa dipakai ulang dan deterministik | Data hard-code yang saling bergantung |
| Konfigurasi dari luar | URL dan kredensial dari variabel lingkungan; nama variabel saja yang tercatat (RULES H11) | Nilai nyata di repositori |
| Tes mandiri | Tiap tes menyiapkan dan membersihkan datanya sendiri; urutan bebas | Tes B butuh hasil tes A |
| Pelaporan jelas | Nama tes menyatakan perilaku; kegagalan menunjuk sebab | `test1`, `test2`, atau asersi tanpa pesan |
| Struktur sejajar kode | Folder tes meniru struktur modul; level terlihat dari nama atau penanda | Satu folder berisi segalanya |

### Kepemilikan
| Hal | Praktik |
|---|---|
| Siapa yang menulis | Tim yang memiliki kode menulis tes unit dan integrasinya; QA berperan sebagai mitra desain skenario dan penulis tes level atas serta kerangka |
| Siapa memelihara | Pemilik tertulis per suite atau modul; tes tanpa pemilik dijadwalkan untuk ditinjau atau dihapus |
| Review | Perubahan tes ditinjau seperti perubahan kode ([[Git - review MR kolaborasi dan dokumen kontribusi]]) |
| Kegagalan | Siapa yang merusak, memperbaiki; merah di jalur utama adalah prioritas tim, bukan urusan QA saja |
| Kunci orang | Hindari satu orang pemegang kerangka; dokumentasikan dan rotasi |

### Metrik otomasi yang bermakna
| Metrik | Mengukur | Jebakan |
|---|---|---|
| Waktu umpan balik (commit ke hasil) | Kegunaan suite untuk developer | Rata-rata menyembunyikan ekor; lihat persentil |
| Tingkat flaky (gagal lalu lolos tanpa perubahan kode) | Keandalan sinyal | Jangan ditutup dengan retry otomatis tanpa dihitung |
| Escape rate (cacat lolos per level) | Di mana jaring tes bocor | Butuh klasifikasi cacat konsisten ([[Defect management untuk QA Lead (workflow triage data improvement)]]) |
| Kualitas asersi (skor mutasi pada modul kritis) | Apakah tes benar-benar bisa gagal | Mahal; pakai selektif |
| Cakupan cabang atau risiko pada modul kritis | Kode atau risiko tak tersentuh | Persen tinggi tidak membuktikan asersi bermutu |
| Waktu pelihara per sprint | Biaya tersembunyi | Catat nyata, jangan tebak |
| Rasio waktu tes manual yang diganti | Nilai otomasi | Hanya bermakna bila manual memang akan dijalankan |
| Umur tes merah | Disiplin perbaikan | Karantina tanpa batas = tes mati |

Aturan praktis: laporkan angka bersama konteksnya (modul, risiko, tren). Pelaporan ke pemangku kepentingan mengikuti [[Metrik dan pelaporan pengujian]].

### Keterkaitan dengan risk-based testing
- Risk register dan risk level datang dari [[Risk-based testing untuk QA Lead]]; risiko tinggi mendapat level tes berlapis dan prioritas otomasi.
- Risiko rendah boleh hanya punya tes unit atau eksplorasi saja.
- Hasil otomasi memberi data ke risiko residual yang dilaporkan QA Lead; otomasi tidak menyatakan "siap rilis".
- Tinjau portofolio otomasi tiap kali risk register berubah.

### Anti-pattern
| Anti-pattern | Gejala | Perbaikan |
|---|---|---|
| Ice cream cone | Banyak tes UI dan manual, sedikit unit; suite lambat dan rapuh | Turunkan tes ke level rendah, sisakan E2E untuk alur kritis |
| Otomasi UI untuk semua | Ribuan tes UI, biaya pelihara tinggi | Terapkan kriteria kandidat; pindahkan ke API atau komponen |
| Kejar persen cakupan | Tes tanpa asersi bermakna demi angka | Ukur asersi (mutasi) dan risiko |
| Otomasi sebagai proyek terpisah | Tim otomasi terpisah dari tim kode, tes tertinggal dari fitur | Tes dibuat bersama fitur, bagian dari definisi selesai |
| Tes warisan tanpa pemilik | Tak ada yang berani menghapus | Tinjau berkala dan hapus |
| Record-and-playback sebagai strategi | Tes patah tiap UI berubah | Pakai untuk eksplorasi awal; tulis ulang dengan lapisan terstruktur |
| Menunggu "semuanya otomatis" | Rilis menunggu otomasi sempurna | Bertahap mulai dari risiko tertinggi |

### Kapan jangan
Jangan otomatiskan fitur yang belum stabil dan akan dibuang bulan depan; jangan membangun kerangka besar sebelum ada tes yang membuktikan nilainya; jangan menilai tim dari jumlah tes; jangan mengorbankan uji eksplorasi demi angka regresi.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| Piramida: banyak tes kecil, sedikit tes lebar; Cohn mempopulerkan lewat buku 2009 | cocok | https://martinfowler.com/bliki/TestPyramid.html |
| Peringatan "test ice-cream cone" (suite berat di atas, sulit dipelihara, lambat) | cocok | https://martinfowler.com/articles/practical-test-pyramid.html |
| Dorong tes ke level rendah; tambah tes rendah bila tes tinggi gagal sendirian; hapus duplikat | cocok | https://martinfowler.com/articles/practical-test-pyramid.html |
| Eksplorasi manual: temuan dijadikan tes otomatis bila mungkin | cocok | https://martinfowler.com/articles/practical-test-pyramid.html |
| Pengecualian: tes tingkat tinggi yang cepat, andal, murah diubah memungkinkan tes rendah lebih sedikit; UI, E2E, kustomer adalah sifat berbeda | cocok | https://martinfowler.com/bliki/TestPyramid.html |
| Trophy: Static, Unit, Integration, E2E; penekanan pada integrasi | cocok | https://kentcdodds.com/blog/the-testing-trophy-and-testing-classifications |
| Honeycomb: mayoritas integrasi, sedikit detail implementasi, nyaris tanpa integrated; pyramid dinilai kurang cocok untuk mikroservis | cocok | https://engineering.atspotify.com/2018/01/11/testing-of-microservices |
| Cakupan berguna menemukan kode tak tersentuh, buruk sebagai target dan ukuran kualitas | cocok | https://martinfowler.com/bliki/TestCoverage.html |
| Mutation testing menilai kemampuan tes mendeteksi kesalahan (mutan terbunuh atau selamat) | cocok | https://pitest.org/ dan https://stryker-mutator.io/docs/ |
| Rasio tertentu (mis. 70/20/10) | tak terverifikasi: halaman Google Testing Blog yang terbaca hanya memuat komentar, bukan isi utama; tidak dipakai sebagai klaim | https://testing.googleblog.com/2015/04/just-say-no-to-more-end-to-end-tests.html |
| Ukuran tes Google (small, medium, large) | tak terverifikasi: isi utama tidak terbaca; tidak dipakai | https://testing.googleblog.com/2010/12/test-sizes.html |
| Kriteria kandidat, skor, rumus ROI, arsitektur kerangka, kepemilikan, metrik, anti-pattern lain | praktik umum, bukan klaim sumber | rekomendasi penulis |
