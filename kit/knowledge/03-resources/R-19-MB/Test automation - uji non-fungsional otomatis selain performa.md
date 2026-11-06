---
node_id: met-testauto-non-fungsional
node_para: resource
title: Test automation - uji non-fungsional otomatis selain performa
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-03
summary: Mengotomasi uji keamanan (SAST, SCA, DAST, otorisasi), aksesibilitas, ketahanan terkendali, kompatibilitas, migrasi data dan rollback, serta konfigurasi; plus batas otomasi dan yang tetap manual.
part_of: [Otomasi pengujian dan performance testing]
relates: [Otomasi pengujian dan performance testing, Test automation - strategi piramida dan ROI otomasi, Test automation - uji API dan kontrak, Test automation - UI dan end-to-end, Test automation - uji performa dan beban, Test automation - data uji dan lingkungan, Test automation - CI pipeline paralelisasi retry dan pengelolaan uji flaky, Test automation - pengujian otomatis untuk sistem keuangan dan pembayaran, Secure SDLC - keamanan dalam siklus pengembangan, Backend - keamanan aplikasi dan sistem, Backend - keamanan data - klasifikasi enkripsi kunci dan siklus hidup, Aksesibilitas - WCAG 2.2 untuk desain dan kode, Frontend - strategi tes UI, Backend - konkurensi resiliensi dan transaksi, DBA - perubahan skema migrasi data dan upgrade versi, CI-CD dan manajemen rilis, Strategi pengujian - piramida dan teknik desain tes, Backend engineering, Administrasi database (DBA), QA Lead dan manajemen pengujian]
---
## Inti
- **Uji non-fungsional otomatis menangkap kelas masalah berulang**, bukan semua; penilaian risiko dan kegunaan tetap manusia.
- **Keamanan berlapis**: SAST pada kode, SCA pada dependensi, DAST pada aplikasi berjalan; saling melengkapi.
- **Otorisasi diuji dengan matriks peran dan dua pengguna**, karena pemindai generik jarang paham kepemilikan objek.
- **Aksesibilitas otomatis di CI** hanya menangkap sebagian; keyboard dan pembaca layar diuji manual.
- **Chaos engineering = eksperimen kecil terkendali**: hipotesis, radius terbatas, tombol berhenti; mulai di lingkungan uji.
- **Migrasi dan rollback diuji otomatis tiap perubahan skema**, pada data sintetis realistis.
- **Temuan alat bukan otomatis kerentanan**: ditriase; pengecualian punya pemilik dan tanggal kedaluwarsa.

## Detail
### Peta: apa diotomasi, apa batasnya
| Jenis uji | Diotomasi untuk | Lapisan dan waktu | Tetap butuh manusia |
|---|---|---|---|
| Keamanan (SAST, SCA, DAST, otorisasi, negatif) | Pola kerentanan dikenal, dependensi bermasalah, akses lintas pengguna | Statis dan SCA tiap push; DAST dan otorisasi di lingkungan uji | Threat modeling, uji penetrasi kreatif, logika bisnis |
| Aksesibilitas | Pelanggaran yang bisa dideteksi mesin (label, kontras, peran) | Uji komponen dan halaman di CI | Keyboard, pembaca layar, kegunaan nyata |
| Ketahanan dan chaos | Perilaku saat timeout, error, pesan ganda, dependensi lambat | Uji integrasi dan lingkungan uji terkendali | Latihan hari kekacauan, keputusan eksperimen di produksi |
| Kompatibilitas | Matriks browser, perangkat, dan versi API | Matriks CI terjadwal dan sebelum rilis | Perangkat fisik langka, penilaian visual |
| Migrasi dan rollback | Hasil data, waktu, urutan maju-mundur | Tiap perubahan skema | Keputusan jendela, cutover, persetujuan |
| Konfigurasi | Validasi nilai, drift antar lingkungan, flag | Saat start dan di CI | Peninjauan nilai rahasia dan akses |

Performa dan beban punya catatan sendiri: [[Test automation - uji performa dan beban]]. Letak tiap jenis di piramida: [[Test automation - strategi piramida dan ROI otomasi]]. Cara menjalankannya di pipeline, termasuk gerbang dan artefak: [[Test automation - CI pipeline paralelisasi retry dan pengelolaan uji flaky]].

### Keamanan otomatis
#### Jenis alat dan buta-butanya
| Jenis | Cara kerja | Kuat di | Lemah di |
|---|---|---|---|
| SAST (analisis statis kode) | Memindai kode sumber atau bentuk terkompilasi | Pola kerentanan dikenal (mis. injeksi), skala besar, cepat di CI, menunjuk berkas dan baris | Masalah autentikasi, kontrol akses, dan kriptografi; konfigurasi di luar kode; sering banyak false positive; sulit membuktikan temuan benar-benar kerentanan |
| SCA (analisis komposisi) | Mengidentifikasi dependensi lalu mencocokkan ke basis data kerentanan publik | Kerentanan yang sudah dikenal pada pustaka pihak ketiga | Kerentanan belum dipublikasikan; salah identifikasi komponen; tidak menilai apakah kode rentan benar-benar terpanggil |
| DAST (uji dinamis) | Menyerang aplikasi yang berjalan dari luar | Misconfiguration runtime, header, injeksi pada permukaan yang terjangkau | Hanya yang berhasil dijangkau perayap; butuh sesi login; lambat; aturan bisnis di balik login |
| Pemindaian secret dan IaC | Mencari kredensial tak sengaja dan konfigurasi infrastruktur berisiko | Kebocoran di repo, bucket atau port terbuka | Secret yang disamarkan; konteks bisnis |

Detail metode dan gerbang rilis ada di [[Secure SDLC - keamanan dalam siklus pengembangan]]; pertanyaan gerbang empat domain (RULES H15) dijawab di [[Backend engineering]], [[Backend - keamanan aplikasi dan sistem]], dan [[Backend - keamanan data - klasifikasi enkripsi kunci dan siklus hidup]]. Catatan ini hanya membahas **cara mengotomasi bukti** untuk jawaban itu.

#### Aturan praktis
1. **SAST**: jalankan di merge request pada perubahan saja untuk cepat, dan penuh terjadwal. Atur aturan agar sinyal relevan; terlalu banyak false positive membuat temuan diabaikan.
2. **SCA**: jalankan tiap perubahan dependensi dan terjadwal (basis data kerentanan terus bertambah). Padukan dengan kebijakan dependensi proyek (versi dipin, umur rilis, lockfile). Alat seperti OWASP Dependency-Check memakai basis data kerentanan publik (NVD) dan menurunkan identitas komponen dari bukti yang dikumpulkan, jadi hasilnya tetap perlu ditriase.
3. **DAST**: jalankan **hanya terhadap lingkungan uji milik sendiri**, bukan produksi dan bukan sistem pihak lain. Pemindaian aktif mengirim muatan serangan dan dapat mengubah data. ZAP punya Automation Framework yang dikendalikan satu berkas YAML, dijalankan lewat command line dengan opsi `-autorun`, dengan job untuk spider, pemindaian aktif, dan laporan; kode keluarnya 0 (bersih), 1 (galat), 2 (ada peringatan), dan job `exitStatus` bisa mengatur kode keluar dari hasil pemindaian.
4. **Autentikasi di DAST**: sediakan akun uji berperan berbeda; tanpa sesi login, pemindai hanya melihat halaman publik.
5. **Triase temuan**: valid, false positive, risiko diterima. Pengecualian punya pemilik, alasan, dan tanggal kedaluwarsa agar tidak jadi tumpukan abadi.
6. **Ambang gerbang** (temuan tingkat berat memblokir merge) ditetapkan tim keamanan; angka tidak dikarang di sini.

#### Uji otorisasi dan akses objek otomatis
Kelas masalah ini (pengguna mengganti ID objek untuk mengakses data pengguna lain) disebut **Broken Object Level Authorization** di OWASP API Security. Dokumen itu menekankan bahwa tiap endpoint yang menerima ID objek harus memeriksa hak pengguna atas objek tersebut, bahwa sekadar membandingkan ID di token dengan ID di parameter tidak cukup, dan menyarankan menulis uji untuk mengevaluasi mekanisme otorisasi dengan perubahan yang menggagalkan uji tidak boleh dirilis.

Pola uji otomatis yang berguna:
| Pola | Cara | Hasil diharapkan |
|---|---|---|
| Matriks peran terhadap endpoint | Tulis matriks fitur lawan peran sebagai data; jalankan tiap peran (dan tanpa token) ke tiap endpoint; bandingkan kode respons dengan yang diizinkan | Respons sesuai matriks; ketidakcocokan dilaporkan sebagai kegagalan |
| Dua pengguna, satu objek | Pengguna A membuat objek; pengguna B mencoba baca, ubah, hapus memakai ID objek A | Ditolak, tanpa membocorkan isi objek |
| Fungsi lintas peran | Peran biasa memanggil fungsi admin | Ditolak |
| Penggantian identifier di semua titik | Path, query, header, dan badan permintaan | Ditolak di semua titik |
| Mass assignment | Kirim field yang tidak boleh diubah klien (peran, saldo, pemilik) | Field diabaikan atau ditolak |
| Token tidak valid | Kedaluwarsa, tanda tangan salah, token pengguna lain, tanpa token | 401 atau 403, bukan 200 atau 500 |

Matriks yang dijadikan sumber uji otomatis membuat perubahan rilis yang memengaruhi otorisasi terdeteksi dini, tetapi harus dirawat tiap ada fitur baru dan cuma memeriksa kode respons, jadi tidak mencakup filter tingkat data bisnis. Rancang tambahan untuk itu.

```python
def test_pengguna_b_tidak_bisa_membaca_pesanan_milik_a(klien_a, klien_b):
    pesanan = klien_a.post("/pesanan", json={"item": "uji", "jumlah": 1}).json()
    respons = klien_b.get(f"/pesanan/{pesanan['id']}")
    assert respons.status_code in (403, 404)
    assert "uji" not in respons.text     # tidak membocorkan isi objek
```

#### Uji negatif keamanan
Input berbahaya dan berformat aneh (panjang berlebihan, karakter khusus, tipe salah), pemalsuan atau pemutaran ulang permintaan, header wajib hilang, rate limit terlampaui, enumerasi identifier, dan pesan galat yang tidak membocorkan detail internal. Untuk sistem pembayaran, replay dan tanda tangan callback diuji juga di [[Test automation - pengujian otomatis untuk sistem keuangan dan pembayaran]].

### Aksesibilitas otomatis
| Hal | Praktik |
|---|---|
| Alat | Mesin axe-core dengan paket integrasi Playwright: pindai halaman dengan `AxeBuilder`, lalu pastikan daftar pelanggaran kosong |
| Cakupan | Pindai tiap state penting (formulir, dialog, error), bukan hanya halaman awal; lakukan interaksi dulu agar bagian yang muncul ikut terpindai |
| Aturan | Pilih tag standar (mis. WCAG 2 level AA) dan nonaktifkan aturan hanya dengan alasan tertulis |
| Isu yang sudah diketahui | Simpan sidik jari (id aturan dan target) sebagai baseline agar yang baru langsung gagal, tanpa membekukan seluruh daftar |
| Gerbang | Pelanggaran baru memblokir merge; baseline dikurangi bertahap |
| Batas | Uji otomatis tidak bisa mendeteksi semua pelanggaran WCAG; lengkapi keyboard, pembaca layar, zoom, dan uji dengan pengguna ([[Aksesibilitas - WCAG 2.2 untuk desain dan kode]]) |

Letak uji di piramida UI ada di [[Frontend - strategi tes UI]] dan [[Test automation - UI dan end-to-end]].

### Ketahanan dan chaos engineering terkendali
Prinsip rekayasa kekacauan: bangun hipotesis tentang perilaku kondisi mantap yang terukur, variasikan kejadian dunia nyata, otomasikan eksperimen agar berjalan berkelanjutan, dan perkecil radius dampak. Prinsip yang sama menyebut eksperimen di produksi sebagai pilihan yang paling realistis, namun itu keputusan matang. **Untuk tim yang baru mulai, urutan aman:**
1. Uji injeksi kegagalan di tingkat integrasi (otomatis, di CI): dependensi lambat, timeout, error 5xx, koneksi putus, pesan duplikat atau tak berurutan, DB failover. Periksa bahwa timeout, retry dengan backoff, circuit breaker, dan bulkhead bekerja seperti dirancang ([[Backend - konkurensi resiliensi dan transaksi]]).
2. Eksperimen terjadwal di lingkungan uji yang menyerupai produksi, dengan hipotesis tertulis (mis. keberhasilan transaksi tetap di atas ambang yang disepakati selama satu dependensi mati).
3. Eksperimen di produksi hanya setelah ada pemantauan, saklar berhenti, runbook, dan radius dampak kecil; berlaku keputusan pemilik sistem, bukan jadwal otomatis semata.

| Unsur eksperimen | Isi |
|---|---|
| Hipotesis | Metrik kondisi mantap dan batas yang masih diterima |
| Variabel | Satu kegagalan sengaja (latensi, mati, penuh) |
| Radius | Satu instans, satu layanan, persentase kecil lalu lintas |
| Abort | Kondisi dan tombol berhenti yang diuji lebih dulu |
| Bukti | Metrik, log, hasil, tindakan perbaikan |
| Sistem uang | Tambah pemeriksaan ledger dan rekonsiliasi setelah eksperimen ([[Payment - operasi pemantauan insiden uang DR dan pengujian]]) |

### Kompatibilitas
| Dimensi | Cara otomasi | Catatan |
|---|---|---|
| Browser dan perangkat | Matriks `projects` di Playwright: satu suite jalan pada beberapa profil browser atau perangkat; pilih satu project dengan opsi `--project` | Pilih kombinasi dari data pemakai nyata, bukan semua kombinasi; matriks penuh mahal dan memperbesar flaky |
| Versi API | Uji kontrak konsumen lama terhadap penyedia baru, dan sebaliknya; versi lama tetap dilayani selama masa transisi ([[Test automation - uji API dan kontrak]]) | Perubahan yang mematahkan kontrak diblokir di CI |
| Versi pesan antrean | Konsumer menerima dua versi pesan selama transisi | Uji kedua format |
| Versi aplikasi mobile atau SDK | Uji terhadap versi minimum yang masih didukung | Dukungan minimum adalah keputusan produk |
| Lokal, zona waktu, bahasa | Jalankan uji penting dengan beberapa locale dan zona waktu | Sering menjadi sumber flaky bila jam tidak disuntik |
| Perangkat fisik | Tetap sebagian manual atau layanan perangkat | Otomasi emulator tidak sama dengan perangkat nyata |

### Uji migrasi data dan rollback
Prosedur dan gerbang perubahan database produksi berada di [[DBA - perubahan skema migrasi data dan upgrade versi]] dan [[Administrasi database (DBA)]] (RULES H16); catatan ini hanya tentang mengotomasi pengujiannya.

| Uji | Cara | Dibuktikan |
|---|---|---|
| Migrasi maju pada skema terbaru | Terapkan skrip migrasi pada DB kontainer berisi data sintetis berukuran realistis, di CI tiap perubahan skema | Berhasil tanpa galat dan dalam waktu yang diterima |
| Kebenaran data | Bandingkan jumlah baris, checksum, dan invarian bisnis (mis. total sebelum sama dengan sesudah) | Tidak ada data hilang atau berubah makna |
| Idempoten | Jalankan migrasi dua kali atau lanjutkan setelah gagal setengah jalan | Tidak merusak, tidak menggandakan |
| Maju-mundur-maju | Terapkan, rollback, terapkan lagi | Rollback tidak menghilangkan data baru dan bisa diulang |
| Kompatibilitas bertahap (expand dan contract) | Versi aplikasi lama dan baru berjalan bersamaan pada skema peralihan | Tidak ada galat selama transisi ([[CI-CD dan manajemen rilis]]) |
| Data tepi | Null, nilai sangat panjang, karakter khusus, data lama yang melanggar aturan baru | Ditangani eksplisit |
| Waktu dan kunci | Ukur durasi dan penguncian pada ukuran data realistis | Tidak memblokir lalu lintas melebihi jendela yang disepakati |

Tidak ada data produksi atau PII di lingkungan uji ([[Test automation - data uji dan lingkungan]]). Rehearsal pada salinan data mirip produksi untuk perubahan besar adalah keputusan DBA dan pemilik, bukan otomasi CI biasa.

### Uji konfigurasi
| Uji | Isi |
|---|---|
| Validasi skema konfigurasi | Aplikasi gagal cepat saat start bila konfigurasi wajib hilang, salah tipe, atau di luar rentang |
| Drift antar lingkungan | Bandingkan konfigurasi (tanpa nilai rahasia) antar lingkungan; perbedaan harus disengaja |
| Matriks feature flag | Uji perilaku dengan flag nyala dan mati untuk alur yang terdampak; flag usang dibersihkan |
| Nilai berbahaya | Mode debug, kredensial bawaan, CORS terbuka, TLS lemah ditolak oleh pemeriksaan otomatis di lingkungan uji |
| Secret | Pemindaian secret di repo dan pipeline; tidak ada nilai rahasia di berkas konfigurasi yang masuk Git (RULES H11) |
| IaC | Pemindaian berkas infrastruktur sebagai kode untuk konfigurasi berisiko |
| Perubahan konfigurasi sebagai rilis | Perubahan konfigurasi mengikuti proses yang sama dengan kode |

### Yang tetap manual atau dengan penilaian manusia
| Hal | Mengapa tidak (hanya) otomatis |
|---|---|
| Threat modeling dan desain otorisasi | Butuh pemahaman bisnis dan penyerang |
| Uji penetrasi kreatif | Rantai serangan lintas fungsi di luar pola alat |
| Triase temuan alat | False positive dan risiko residual butuh keputusan |
| Kegunaan aksesibilitas | Pembaca layar dan pengalaman nyata |
| Eksperimen produksi dan hari kekacauan | Keputusan risiko dan koordinasi |
| Cutover migrasi dan persetujuan rollback | Wewenang dan jendela, lihat [[Administrasi database (DBA)]] |
| Penilaian visual dan estetika perangkat | Persepsi manusia |
| Keputusan menerima risiko | Milik pemangku kepentingan |

### Anti-pattern
Satu alat dianggap cukup untuk keamanan; ambang gerbang tak pernah ditinjau sehingga semua temuan diabaikan; pemindaian aktif ke produksi atau sistem orang lain; DAST tanpa login; uji otorisasi hanya dari peran admin; chaos langsung di produksi tanpa pemantauan dan tombol berhenti; migrasi diuji hanya pada basis data kosong; rollback tidak pernah dilatih; matriks kompatibilitas penuh tanpa data pemakai; konfigurasi produksi berbeda diam-diam dari uji; mengklaim "lulus aksesibilitas" hanya dari pemindai otomatis.

### Kapan jangan
- Fitur prototipe yang akan dibuang: cukup SCA dan pemindaian secret; tunda DAST dan matriks besar.
- Belum ada lingkungan uji terpisah: jangan menjalankan DAST aktif atau chaos; siapkan lingkungan dulu ([[Test automation - data uji dan lingkungan]]).
- Butuh pernyataan keamanan, kepatuhan, atau aksesibilitas resmi: itu hasil penilaian dan audit manusia, bukan keluaran alat.
- Butuh angka ambang (jumlah temuan, waktu perbaikan): keputusan organisasi, bukan dari catatan ini.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| SAST: menganalisis kode sumber atau bentuk terkompilasi; kuat untuk pola dikenal dan skala; lemah pada autentikasi, kontrol akses, kriptografi, konfigurasi; sering false positive; sulit membuktikan temuan | cocok | https://community.owasp.org/Source_Code_Analysis_Tools |
| OWASP Dependency-Check sebagai alat SCA; sumber utama NVD; CPE ditentukan dari bukti yang dikumpulkan analyzer | cocok | https://owasp.org/www-project-dependency-check/ |
| ZAP Automation Framework: satu berkas YAML, `-autorun`, job spider, activeScan, report, exitStatus; kode keluar 0, 1, 2 | cocok | https://www.zaproxy.org/docs/automate/automation-framework/ |
| OWASP API1:2023 BOLA: manipulasi ID objek; tiap endpoint dengan ID objek wajib memeriksa hak; membandingkan ID token dengan parameter tidak cukup; tulis uji otorisasi dan jangan rilis perubahan yang menggagalkannya | cocok | https://api-security.owasp.org/editions/2023/en/0xa1-broken-object-level-authorization |
| Otomasi uji otorisasi dari matriks fitur dan peran; satu uji per peran; bandingkan kode 200 dan 403; keterbatasan (perawatan manual, dimensi data tak diimplementasikan, hanya kode respons) | cocok | https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Testing_Automation_Cheat_Sheet.html |
| Playwright aksesibilitas: `@axe-core/playwright`, `AxeBuilder.analyze()`, `withTags`, `include`/`exclude`, `disableRules`, baseline sidik jari, pengujian otomatis tidak mendeteksi semua pelanggaran WCAG | cocok | https://playwright.dev/docs/accessibility-testing |
| axe-core sebagai mesin uji aksesibilitas sumber terbuka yang dapat diintegrasikan ke uji fungsional dan CI | cocok (halaman tidak menyebut persentase cakupan; angka tidak diklaim) | https://www.deque.com/axe/axe-core/ |
| Prinsip chaos engineering: hipotesis kondisi mantap, variasi peristiwa nyata, eksperimen di produksi, otomasi, perkecil radius dampak | cocok | https://principlesofchaos.org/ |
| Playwright projects untuk banyak browser dan perangkat; `--project` | cocok | https://playwright.dev/docs/test-projects |
| Definisi DAST, pola uji migrasi (maju-mundur-maju, idempoten, expand dan contract), uji konfigurasi, urutan aman chaos (CI, lingkungan uji, produksi terbatas), daftar yang tetap manual | praktik umum, bukan klaim sumber | - |
| Gerbang H15 dan H16 serta gerbang rilis | tidak dikutip; ada di RULES dan catatan yang ditunjuk | - |

Catatan ini rujukan metode, bukan jaminan kualitas atau keputusan rilis.
