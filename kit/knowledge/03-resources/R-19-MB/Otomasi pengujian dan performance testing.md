---
node_id: hub-test-automation
node_para: resource
title: Hub rekayasa otomasi pengujian dan performance testing
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-06
summary: Pintu masuk praktik otomasi pengujian: strategi, unit, API dan kontrak, UI, beban, data uji, CI dan flaky, non-fungsional, domain keuangan. Melengkapi QA Lead (keputusan), tidak menggantikannya.
hub: ya
relates: [QA Lead dan manajemen pengujian, Rekayasa sistem, Backend engineering, Payment dan ledger engineering, Strategi pengujian - piramida dan teknik desain tes, Skenario uji - normal anomaly dan abnormal flow, Frontend - strategi tes UI, Secure SDLC - keamanan dalam siklus pengembangan, CI-CD dan manajemen rilis, Payment - operasi pemantauan insiden uang DR dan pengujian, Test automation - strategi piramida dan ROI otomasi, Test automation - uji unit komponen dan integrasi, Test automation - uji API dan kontrak, Test automation - UI dan end-to-end, Test automation - uji performa dan beban, Test automation - data uji dan lingkungan, Test automation - CI pipeline paralelisasi retry dan pengelolaan uji flaky, Test automation - uji non-fungsional otomatis selain performa, Test automation - pengujian otomatis untuk sistem keuangan dan pembayaran]
---
## Inti
- **Hub ini adalah rekayasa otomasi pengujian**: membangun, menjalankan, dan memelihara tes otomatis (unit, API, UI, beban, data, CI). Bukan tempat memutuskan strategi tes atau mendesain test case.
- **Otomasi adalah kode produksi bagi tim uji**: perlu review, standar, pemilik, versi, dan refactor; kalau tidak, ia menjadi utang yang membusuk.
- **Tes yang flaky adalah bug**: perbaiki penyebabnya atau karantina dengan batas waktu dan pemilik; jangan retry tanpa batas.
- **Otomatiskan yang bernilai, bukan semuanya**: pilih dari risiko, frekuensi, stabilitas, dan biaya pelihara.
- **Data uji sintetis tanpa PII** (RULES H11), dibangkitkan dengan seed agar dapat diulang.
- **Tes keamanan negatif** (akses tanpa izin ditolak, input jahat ditolak) adalah bukti gerbang keamanan RULES H15, bukan opsional.
- Semua isi di sini rujukan metode; keputusan rilis tetap milik pemangku kepentingan.

## Detail
### Router: tugas lawan catatan
| Butuh | Baca |
|---|---|
| Memilih apa yang diotomatiskan, piramida lawan trophy lawan honeycomb, ROI, metrik, arsitektur kerangka uji | [[Test automation - strategi piramida dan ROI otomasi]] |
| Uji unit, komponen, integrasi; test double; mutation testing; determinisme | [[Test automation - uji unit komponen dan integrasi]] |
| Uji REST atau gRPC, skema, kontrak consumer-driven, uji autentikasi dan otorisasi, idempotensi | [[Test automation - uji API dan kontrak]] |
| Otomasi UI dan end-to-end, pola page object, selektor, penantian, visual | [[Test automation - UI dan end-to-end]] |
| Load, stress, soak, spike, model beban, SLO, membaca hasil | [[Test automation - uji performa dan beban]] |
| Data uji, seed, lingkungan uji, isolasi, container, pembersihan | [[Test automation - data uji dan lingkungan]] |
| Pipeline CI untuk tes, paralelisasi, flaky, karantina, laporan | [[Test automation - CI pipeline paralelisasi retry dan pengelolaan uji flaky]] |
| Keamanan, ketahanan, kompatibilitas, aksesibilitas, observabilitas sebagai tes | [[Test automation - uji non-fungsional otomatis selain performa]] |
| Mengotomatiskan uji ledger, saldo, rekonsiliasi, idempotensi dan batas transaksi keuangan | [[Test automation - pengujian otomatis untuk sistem keuangan dan pembayaran]] |

### Pembagian peran dengan hub lain
| Pertanyaan | Dijawab di |
|---|---|
| Informasi kualitas apa yang dibutuhkan pemangku kepentingan, risk register, exit criteria, estimasi, laporan, pemilihan tool dan ROI level proyek | [[QA Lead dan manajemen pengujian]] ([[Risk-based testing untuk QA Lead]], [[Metrik dan pelaporan pengujian]], [[Memilih dan mengelola test tool (seleksi ROI lifecycle)]]) |
| Strategi tes berlapis dan teknik desain tes; skenario normal, negatif, abnormal | [[Strategi pengujian - piramida dan teknik desain tes]], [[Skenario uji - normal anomaly dan abnormal flow]] di [[Rekayasa sistem]] |
| Strategi tes antarmuka dan perilaku pengguna | [[Frontend - strategi tes UI]] |
| Bagaimana menulis, menjalankan, dan memelihara tes otomatisnya, dengan apa, di level mana, dan di pipeline mana | **Hub ini** |
| Gerbang keamanan backend empat domain | [[Backend engineering]] (RULES H15), [[Secure SDLC - keamanan dalam siklus pengembangan]] |
| Pipeline rilis dan penyebaran | [[CI-CD dan manajemen rilis]] |
| Pengujian khusus domain pembayaran dan ledger | [[Payment dan ledger engineering]], [[Payment - operasi pemantauan insiden uang DR dan pengujian]] |

Singkatnya: QA Lead memutuskan **apa yang perlu dibuktikan dan seberapa dalam**; hub ini mengerjakan **bagaimana bukti itu dibuat otomatis**. Desain skenario datang dari [[Skenario uji - normal anomaly dan abnormal flow]]; di sini skenario itu diubah menjadi kode.

### Alur membangun dan memelihara otomasi
| Tahap | Kegiatan | Catatan |
|---|---|---|
| 1. Pilih | Turunkan kandidat dari risiko (QA Lead dan manajemen pengujian) dan skenario; tetapkan level uji | [[Test automation - strategi piramida dan ROI otomasi]] |
| 2. Rancang | Kerangka uji, struktur folder, pola data, penamaan, pemilik | Samakan dengan standar kode ([[Programmer ahli - standar kode lintas bahasa]]) |
| 3. Siapkan data dan lingkungan | Data sintetis, container, fake, lingkungan sekali pakai | [[Test automation - data uji dan lingkungan]] |
| 4. Tulis | Tes kecil, deterministik, satu alasan gagal; mulai dari level terendah yang memadai | Unit, komponen, API, UI sesuai tabel router |
| 5. Pasang di CI | Tahap cepat tiap commit, tahap lebih berat terjadwal atau sebelum rilis | [[Test automation - CI pipeline paralelisasi retry dan pengelolaan uji flaky]] |
| 6. Amati | Waktu jalan, tingkat flaky, tes yang tak pernah gagal, tes yang sering diubah | Metrik bermakna, bukan pamer |
| 7. Pelihara | Refactor tes, hapus duplikasi lintas level, buang tes usang, perbaiki flaky | Jadwalkan sebagai pekerjaan, bukan sisa waktu |
| 8. Tinjau | Tinjau berkala nilai lawan biaya; jadikan insiden lolos sebagai tes regresi | Umpan balik ke QA Lead dan [[Defect management untuk QA Lead (workflow triage data improvement)]] |

### Gerbang otomasi sebelum merge
Tes atau perubahan tes baru siap digabung bila semua pertanyaan ini terjawab.
| # | Pertanyaan | Tanda lolos |
|---|---|---|
| 1 | **Apa yang diuji?** | Satu perilaku atau risiko yang bisa disebut dalam satu kalimat, terkait ke kebutuhan atau skenario |
| 2 | **Di level mana?** | Level terendah yang masih membuktikan risikonya; tidak menduplikasi tes di level lain |
| 3 | **Deterministik?** | Waktu, acak, urutan, dan jaringan dikendalikan; lolos berulang kali dan dalam urutan acak |
| 4 | **Cepat?** | Sesuai anggaran waktu tahap CI-nya; tidak ada tidur tetap |
| 5 | **Ada pemilik?** | Nama atau tim tertulis; ada rencana bila gagal |
| 6 | **Masuk CI?** | Berjalan otomatis di tahap yang tepat, hasil terlihat, kegagalan memblokir sesuai kebijakan |
| 7 | **Data uji aman?** | Sintetis, tanpa PII atau secret, dibersihkan atau terisolasi (RULES H11) |
| 8 | **Gagal karena alasan yang benar?** | Sudah dicoba merusak kode (atau mutasi) dan tes memang gagal |
| 9 | **Negatif keamanan tercakup?** | Bila menyentuh akses atau input: kasus tolak ada (RULES H15) |

### Prinsip lintas catatan
1. Otomasi adalah kode produksi bagi tim uji: review, refactor, pemilik, versi.
2. Tes flaky adalah bug; karantina berbatas waktu, bukan penghapus bukti.
3. Otomatiskan yang bernilai: risiko tinggi, sering diulang, stabil, murah dipelihara. Eksplorasi manusia tetap dipakai untuk yang lain.
4. Dorong tes ke level terendah yang cukup; E2E hanya untuk alur yang merugikan bila rusak.
5. Data uji sintetis tanpa PII (RULES H11); jangan salin data produksi ke lingkungan uji tanpa anonimisasi.
6. Tes keamanan negatif adalah bagian gerbang RULES H15 untuk tugas backend.
7. Tes yang tidak pernah bisa gagal tidak membuktikan apa-apa; ukur kualitas asersi, bukan hanya persen cakupan.
8. Contoh kode di catatan ini ilustrasi, tanpa secret dan PII; nilai konfigurasi tidak ditulis, hanya nama variabel.

### Anti-pattern lintas catatan
- Otomasi UI untuk semua hal (ice cream cone).
- Suite lambat yang tidak dijalankan developer sebelum push.
- Retry otomatis menutupi flaky sampai tak ada yang tahu.
- Metrik pamer: persen cakupan atau jumlah tes sebagai tujuan.
- Satu orang pemilik semua tes; saat orangnya pergi, tes dimatikan.
- Lingkungan uji bersama yang saling menimpa data.

### Batas hub
Hub ini adalah rujukan metode otomasi, bukan jaminan kualitas produk dan bukan keputusan rilis; keputusan rilis milik pemangku kepentingan.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| Pembagian peran antar hub dan alur membangun otomasi | praktik umum, bukan klaim sumber | internal kit: QA Lead dan manajemen pengujian, Strategi pengujian - piramida dan teknik desain tes |
| Gerbang otomasi sebelum merge dan prinsip lintas catatan | praktik umum, bukan klaim sumber | rekomendasi penulis |
| Rujukan RULES H11 dan H15 | cocok terhadap berkas RULES.md proyek | knowledge/RULES.md |
| Klaim spesifik pada alat dan standar | dibahas dan diverifikasi di tiap catatan anggota, bukan di hub | lihat catatan anggota |

## Verifikasi (2026-11-05): belum
Tidak mengutip standar atau produk tertentu. Isinya praktik umum. Perlu keputusan pemilik.
Status `verified` tetap belum sampai alasan ini tertutup.

## Verifikasi (2026-11-06)
Kriteria: klaim yang bisa diperiksa dalam hub (piramida dan batas tes UI end-to-end, anti-pattern ice cream cone, retry flaky yang dibatasi, tes yang harus bisa gagal dibuktikan lewat mutasi, jenis tes beban, kontrak consumer-driven) didukung sumber terkemuka. Praktik lain (karantina berbatas waktu, data uji dengan seed, isolasi lingkungan, gerbang sebelum merge) ditandai praktik umum. Rujukan ke RULES H11 dan H15 cocok dengan RULES.md; rujukan ke catatan anggota bersifat internal.

Sumber:
- Martin Fowler, "TestPyramid": https://martinfowler.com/bliki/TestPyramid.html (banyak tes unit cepat, sedikit tes lebar; tes UI end-to-end rapuh, mahal, dan lambat).
- Thoughtworks, "cupcake anti-pattern" (menyebut ice-cream cone dan mengaitkannya dengan Alister Scott): https://www.thoughtworks.com/insights/blog/introducing-software-testing-cupcake-anti-pattern
- Google Testing Blog, "Flaky Tests at Google and How We Mitigate Them": https://testing.googleblog.com/2016/05/flaky-tests-at-google-and-how-we.html (catatan: isi artikel tidak terbaca; kutipan berasal dari balasan tim blog di halaman itu: rerun hanya untuk tes bertanda flaky atau atas permintaan; tes yang gagal konsisten memberi sinyal jelas untuk diperbaiki).
- Stryker Mutator, dokumentasi: https://stryker-mutator.io/docs/ (perubahan kode yang tidak membuat tes gagal menunjukkan tes kurang memadai).
- Grafana k6, "Test types": https://grafana.com/docs/k6/latest/testing-guides/test-types/ (smoke, load, stress, soak, spike, breakpoint).
- Pact, dokumentasi: https://docs.pact.io/ (contract testing consumer-driven; kontrak dihasilkan dari tes consumer).

Catatan: rujukan Google E2E (2015) tidak dibuka penuh; kutipan piramida di sana hanya dari komentar. Karantina berbatas waktu tidak tercantum di sumber Google yang terbaca, sehingga ditandai praktik umum.
