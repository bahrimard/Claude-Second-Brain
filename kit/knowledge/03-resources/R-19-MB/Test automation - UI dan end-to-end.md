---
node_id: met-testauto-ui-e2e
node_para: resource
title: Test automation - UI dan end-to-end
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-03
summary: Rekayasa otomasi UI/E2E: kapan tepat, perbandingan Playwright/Cypress/Selenium/Appium, locator tahan ubah, auto-wait, page object, isolasi data dan sesi, auth, lintas browser, visual, a11y, artefak, flaky.
part_of: [Otomasi pengujian dan performance testing]
relates: [Frontend - strategi tes UI, Aksesibilitas - WCAG 2.2 untuk desain dan kode, Test automation - strategi piramida dan ROI otomasi, Test automation - CI pipeline paralelisasi retry dan pengelolaan uji flaky, Test automation - data uji dan lingkungan, Test automation - uji API dan kontrak, Skenario uji - normal anomaly dan abnormal flow, Strategi pengujian - piramida dan teknik desain tes, QA Lead dan manajemen pengujian]
---
## Inti
- **UI/E2E paling mahal dan rapuh**: pakai untuk alur yang rugi bila rusak (masuk, bayar, daftar); logika di lapisan bawah ([[Test automation - strategi piramida dan ROI otomasi]]).
- **Locator berbasis peran dan label**, bukan CSS atau XPath struktural; tahan refactor markup.
- **Tunggu kondisi, jangan tidur**; `sleep` adalah sumber flaky nomor satu.
- **Setiap tes hidup sendiri**: sesi bersih, data sendiri, tanpa bergantung urutan; login lewat state tersimpan atau API.
- **Pilih kerangka dari batasan arsitektur** (bahasa, multi-tab, lintas origin, browser, seluler), bukan popularitas.
- **Saat gagal, tes meninggalkan bukti** (trace, video, log) agar diagnosis tak perlu menjalankan ulang.
- Strategi tes UI frontend di [[Frontend - strategi tes UI]]; tes flaky diperlakukan sebagai bug ([[Test automation - CI pipeline paralelisasi retry dan pengelolaan uji flaky]]).

## Detail
### Kapan UI/E2E tepat
| Situasi | Pilihan | Alasan |
|---|---|---|
| Alur kritis lintas lapisan (login, bayar, onboarding) | E2E, sedikit dan stabil | Hanya di sini integrasi nyata browser, frontend, backend terbukti |
| Aturan validasi, perhitungan, status | Unit atau API | Lebih cepat dan tepat sasaran; E2E hanya memastikan terpasang |
| Satu komponen dengan banyak state | Tes komponen ([[Test automation - uji unit komponen dan integrasi]]) | State ekstrem murah diuji tanpa seluruh sistem |
| Kontrak frontend dan backend | Kontrak API ([[Test automation - uji API dan kontrak]]) | Pergeseran skema ketahuan tanpa browser |
| Tampilan berubah tak sengaja | Visual regression terbatas | Pada halaman dan state yang stabil saja |
| Fitur dengan kendala perangkat (kamera, push, biometrik) | Uji seluler terarah plus manual | Emulator tak menjangkau semuanya |

Aturan praktis: jumlah tes E2E dihitung dari alur kritis, bukan dari jumlah layar. Tiap tes E2E baru harus menjawab "mengapa ini tidak bisa diuji di lapisan bawah?". Skenario normal, negatif, abnormal per layar dirancang lewat [[Skenario uji - normal anomaly dan abnormal flow]].

### Perbandingan kerangka (konseptual)
Bandingkan arsitektur dan batasannya, bukan daftar fitur. Fitur dan versi berubah cepat; cek dokumentasi resmi saat memilih.

| Kerangka | Arsitektur dan ciri | Batasan atau pertimbangan | Cocok bila |
|---|---|---|---|
| Playwright | Mengendalikan browser dari luar; tiga mesin (Chromium, Firefox, WebKit); konteks browser terisolasi per tes; locator berorientasi pengguna, penantian otomatis, trace, emulasi perangkat | WebKit-nya dari cabang utama WebKit, bukan Safari bermerek, jadi perilaku khas Safari (mis. codec media) bisa beda | Butuh lintas mesin browser, paralel, diagnosis lewat trace |
| Cypress | Tes dijalankan di dalam browser; kode tes JavaScript; query dan assertion dicoba ulang otomatis | Mengendalikan satu instans browser; lintas origin butuh perintah khusus; akses backend atau database lewat tugas atau request | Tim JavaScript, aplikasi satu origin, umpan balik developer cepat |
| Selenium/WebDriver | Protokol WebDriver, standar W3C; banyak browser dan bahasa pemrograman | Penantian harus diatur eksplisit; lebih banyak rakitan sendiri | Tim multi-bahasa, ekosistem lama, infrastruktur uji yang sudah ada |
| Appium | Otomasi UI banyak platform lewat driver per platform (mis. Espresso dan UiAutomator2 di Android, XCUITest di iOS) | Lebih lambat dan lebih rapuh dari web; perangkat nyata mahal | Aplikasi seluler native atau hibrida |

### Strategi locator
| Urutan preferensi | Contoh pencarian | Catatan |
|---|---|---|
| 1. Peran + nama aksesibel | tombol bernama "Kirim" | Sekaligus menguji bahwa elemen punya nama yang benar untuk pembaca layar |
| 2. Label field | field berlabel "Nominal" | Untuk form |
| 3. Teks yang terlihat | pesan galat | Untuk konten non-interaktif; hati-hati dengan teks yang sering berubah atau multi-bahasa |
| 4. ID uji khusus | atribut data-testid | Bila peran dan label tak cukup; sepakati dengan frontend |
| 5. CSS/XPath | selektor struktural | Terakhir; rapuh terhadap perubahan DOM |

Hal yang perlu diwaspadai:
- Locator yang cocok dengan banyak elemen sebaiknya gagal keras (mode ketat), jangan dilonggarkan dengan "ambil yang pertama" karena bisa diam-diam mengenai elemen yang salah.
- Persempit lingkup dengan penyaringan atau penyarangan (mis. tombol di dalam dialog tertentu), bukan dengan indeks.
- Teks yang diterjemahkan: pakai ID uji atau peran, atau jalankan tes di satu locale tetap.
- Bila locator berbasis peran sulit ditulis, sering itu sinyal masalah aksesibilitas di aplikasinya; laporkan sebagai temuan.

Contoh ilustratif (TypeScript, gaya Playwright; alamat relatif terhadap baseURL):

```ts
test('transfer ditolak bila saldo kurang', async ({ page }) => {
  await page.goto('/transfer');
  await page.getByLabel('Nominal').fill('999999999');
  await page.getByRole('button', { name: 'Kirim' }).click();
  await expect(page.getByRole('alert')).toContainText('Saldo tidak cukup');
});
```

### Penantian otomatis lawan sleep
| Pendekatan | Perilaku | Penilaian |
|---|---|---|
| `sleep` tetap | Menunggu waktu buta | Terlalu pendek: flaky; terlalu panjang: suite lambat. Hindari |
| Penantian implisit (Selenium) | Setiap pencarian elemen mencoba ulang sampai batas | Sederhana, tetapi global dan menyembunyikan penyebab; jangan dicampur dengan eksplisit karena total tunggu jadi tak terduga |
| Penantian eksplisit (Selenium) | Polling kondisi tertentu sampai berhasil atau habis | Tepat sasaran; tulis kondisi bisnis (elemen terlihat, teks muncul) |
| Auto-wait aksi (Playwright) | Sebelum aksi, elemen dicek terlihat, stabil (tidak bergerak), tidak tertutup, aktif | Menghilangkan sebagian besar kebutuhan menunggu manual |
| Assertion yang mencoba ulang (Playwright, Cypress) | Assertion diulang sampai benar atau habis waktu | Pakai ini, bukan membaca nilai lalu membandingkan sekali |
| Menunggu respons jaringan tertentu | Tunggu panggilan API yang memicu perubahan | Berguna untuk transisi tanpa penanda visual |

Perilaku Cypress yang perlu dipahami: query dan assertion diulang, sedangkan aksi seperti klik atau ketik dijalankan sekali setelah elemen dianggap bisa ditindak. Batas waktu perintah bawaan pendek (empat detik pada dokumentasi yang dibaca) dan bisa diatur per perintah. Assertion di tengah rantai mengunci subjeknya, sehingga render ulang DOM bisa membuat langkah berikutnya gagal pada elemen yang sudah lepas.

### Page object lawan pola lain
| Pola | Isi | Kekuatan | Kelemahan |
|---|---|---|---|
| Page object | Satu kelas per halaman; locator dan aksi di satu tempat | Perubahan UI cukup diedit di satu tempat; tes terbaca seperti alur pengguna | Bisa membengkak jadi kelas raksasa; godaan menaruh assertion di dalamnya |
| Component object | Kelas per bagian yang dipakai ulang (navigasi, tabel, dialog) | Pemakaian ulang tinggi, lebih kecil | Perlu disiplin lingkup |
| Fixture/helper fungsi | Fungsi kecil per aksi (login, buat order) | Ringan, tanpa hierarki kelas | Kurang terstruktur bila besar |
| Pola screenplay/langkah bisnis | Tes ditulis dalam kosakata domain | Mudah dibaca non-teknis | Lapisan abstraksi tambahan, kurva belajar |

Prinsip dari dokumentasi Selenium yang berlaku umum: ekspos layanan halaman, bukan internalnya; jaga assertion tetap di tes (kecuali pengecekan "sudah di halaman yang benar"); kembalikan objek halaman berikutnya untuk memodelkan alur; modelkan hasil berbeda (berhasil dan gagal) sebagai metode berbeda; pakai komponen untuk bagian yang dipakai ulang. Untuk suite kecil, fungsi pembantu sering cukup; page object berguna saat banyak tes menyentuh halaman yang sama.

### Isolasi data dan sesi
- **Satu tes, satu konteks browser bersih.** Playwright memberi konteks terisolasi per tes; di kerangka lain, bersihkan cookie, penyimpanan lokal, dan sesi.
- **Data unik per tes** (mis. akun atau referensi yang diturunkan dari ID tes atau indeks worker) agar paralel tidak saling menimpa. Detail pembuatan dan pembersihan data di [[Test automation - data uji dan lingkungan]].
- **Siapkan data lewat API atau seed, bukan lewat UI**, lalu pakai UI hanya untuk bagian yang diuji.
- Pada Playwright, file dalam paralel berjalan di worker berbeda dan tes dalam satu file berurutan secara bawaan; worker tidak bisa saling berkomunikasi. Jangan bergantung pada urutan antar-tes.
- Tes yang mengubah data bersama di server butuh akun atau data per worker, atau dijalankan serial dengan sadar.

### Autentikasi dalam uji
| Pendekatan | Cara | Catatan |
|---|---|---|
| Login lewat UI di tiap tes | Isi form login | Lambat dan rapuh; sisakan satu tes khusus untuk alur login |
| State tersimpan | Login sekali di langkah setup, simpan cookie dan penyimpanan lokal ke berkas, dimuat tes lain | Cocok bila tes tidak saling mengubah data server |
| Akun per worker | Tiap worker paralel memakai akun sendiri | Untuk tes yang mengubah data di server |
| Login lewat API | Ambil sesi dari endpoint auth, suntikkan ke konteks | Cepat; pastikan lingkungan uji mengizinkan |
| Banyak peran | State tersimpan berbeda per peran, atau beberapa konteks dalam satu tes | Untuk uji interaksi dua peran (mis. pembuat dan pemberi persetujuan) |

Aturan keamanan: berkas state otentikasi berisi cookie dan header sensitif yang memungkinkan penyamaran akun uji. **Simpan di folder yang diabaikan Git dan jangan di-commit**; kredensial uji dari secret store, tidak ditulis di repo (RULES H11, lihat [[Test automation - data uji dan lingkungan]]). MFA dan CAPTCHA: sediakan jalur uji di lingkungan non-produksi (mis. kode tetap atau bypass terkontrol), jangan menonaktifkan di produksi.

### Lintas browser dan responsif
- Tentukan matriks dari data pemakaian dan risiko, bukan "semua kombinasi". Alur kritis di semua browser target; sisanya di satu browser utama.
- Mesin browser berbeda menjalankan tes yang sama; kerangka modern memetakan ini sebagai konfigurasi proyek. Ingat bahwa WebKit di Playwright bukan Safari asli; untuk keputusan yang bergantung pada Safari, tambahkan uji di perangkat atau layanan perangkat nyata.
- Responsif: emulasi viewport, perangkat, locale, zona waktu, skema warna (gelap/terang), dan mode offline tersedia sebagai opsi konteks; pakai untuk memeriksa layout, bukan untuk menggantikan uji di perangkat sungguhan.
- Tes sentuh, geolokasi, dan izin perangkat: atur lewat opsi konteks atau emulasi; verifikasi di perangkat nyata untuk fitur kritis.

### Visual regression
- Bandingkan tangkapan layar dengan baseline per halaman, state, dan breakpoint. Pada Playwright, tangkapan pertama menjadi baseline (diambil berulang sampai dua tangkapan sama) dan baseline di-commit ke version control; perbarui dengan perintah pembaruan snapshot setelah perubahan yang disengaja.
- **Baseline hanya valid di lingkungan yang sama**: nama berkas memuat browser dan OS karena rendering berbeda antar OS, perangkat keras, dan mode headless. Hasilkan dan bandingkan di lingkungan CI yang sama (mis. kontainer).
- Stabilkan: pindahkan kursor dari elemen interaktif, sembunyikan konten volatil (iklan, tanggal, animasi), atur toleransi perbedaan piksel, dan data uji deterministik.
- Perubahan baseline ditinjau manusia di PR; menerima semua diff otomatis meniadakan gunanya.
- Terbatas pada halaman stabil; jangan untuk seluruh aplikasi dinamis.

### Pemeriksaan aksesibilitas otomatis
- Mesin axe tersedia sebagai paket integrasi untuk Playwright (kerangka lain umumnya punya integrasi serupa; cek dokumentasinya); pindai halaman atau bagian tertentu, dibatasi ke aturan terkait WCAG bila perlu.
- **Otomasi hanya menangkap sebagian masalah** (kontras warna, kontrol tanpa label, ID ganda). Dokumentasi Playwright sendiri menyarankan memadukannya dengan penilaian manual dan uji pengguna nyata. Alur kritis tetap diuji keyboard dan pembaca layar secara manual; panduan di [[Aksesibilitas - WCAG 2.2 untuk desain dan kode]].
- Mengecualikan elemen atau aturan untuk masalah yang sudah diketahui boleh, tetapi catat dan beri tenggat; pengecualian elemen juga melewatkan semua turunannya.
- Simpan ringkasan pelanggaran (bukan hasil penuh) sebagai snapshot agar tidak rapuh, dan lampirkan hasil penuh ke laporan untuk diagnosis.

### Pengujian seluler (ringkas)
- Appium mengotomasi UI banyak platform lewat arsitektur inti, driver per platform, klien per bahasa, dan plugin opsional. Driver yang tercantum di dokumentasi mencakup Espresso dan UiAutomator2 untuk Android serta XCUITest untuk iOS.
- Strategi: lapisan bawah (unit, komponen, kontrak) menanggung sebagian besar; E2E seluler untuk alur kritis di sedikit perangkat; emulator di CI, perangkat nyata untuk rilis atau fitur berbasis perangkat keras.
- Locator seluler: pakai ID aksesibilitas yang disepakati dengan tim aplikasi, bukan hierarki tampilan.
- Waspadai fragmentasi OS, izin (notifikasi, lokasi, kamera), orientasi, dan interupsi (panggilan, notifikasi).

### Artefak kegagalan
| Artefak | Isi | Catatan |
|---|---|---|
| Trace | Tiap aksi dengan locator dan waktu, snapshot DOM sebelum/saat/sesudah, film tangkapan layar, log aksi, konsol, request jaringan beserta header dan body | Pada Playwright diatur lewat opsi trace; nilai umum: hanya pada retry pertama, setiap retry, dipertahankan hanya saat gagal, selalu |
| Video dan tangkapan layar | Rekaman layar atau gambar saat gagal | Setara di banyak kerangka; menambah beban penyimpanan |
| Log konsol dan jaringan | Galat JavaScript, panggilan gagal | Sering langsung menunjuk akar masalah |
| Laporan HTML | Ringkasan dengan tautan ke artefak | Unggah sebagai artefak CI dengan masa simpan terbatas |

Peringatan privasi: trace, video, dan HAR bisa memuat token, data form, dan header sensitif. Gunakan data sintetis dan akun uji, batasi akses dan masa simpan artefak (RULES H11).

### Mengelola flaky di level UI
| Penyebab umum | Perbaikan |
|---|---|
| Penantian buta atau race dengan render | Assertion yang mencoba ulang, tunggu kondisi atau respons spesifik |
| Locator rapuh atau ambigu | Peran/label/ID uji, mode ketat, persempit lingkup |
| Data bersama atau urutan antar-tes | Data per tes, konteks bersih, tanpa dependensi urutan |
| Lingkungan lambat atau tak stabil | Sumber daya CI memadai, dependensi stabil atau di-virtualisasi |
| Animasi dan transisi | Nonaktifkan animasi di lingkungan uji atau tunggu kestabilan |
| Pihak ketiga (iklan, peta, pembayaran sandbox) | Mock di batas jaringan, hanya sedikit tes yang menyentuh yang asli |
| Waktu dan acak | Kontrol jam dan seed ([[Test automation - data uji dan lingkungan]]) |

Mekanisme retry: Playwright menandai tes sebagai flaky bila gagal pada percobaan pertama tetapi lulus pada retry, dan gagal bila gagal di semua percobaan. Setelah gagal, worker dan browsernya dibuang dan diganti baru supaya kegagalan tidak mencemari tes lain. Retry mati secara bawaan. **Retry adalah alat deteksi dan penahan sementara, bukan perbaikan**: jadikan jumlah flaky sebagai metrik, karantina dengan pemilik dan tenggat, dan sembuhkan akarnya. Kebijakan karantina dan metrik lintas suite ada di [[Test automation - CI pipeline paralelisasi retry dan pengelolaan uji flaky]].

### Anti-pattern
- Piramida terbalik: ratusan tes E2E menguji validasi yang cukup diuji di unit.
- `sleep` tetap, atau penantian implisit panjang dicampur eksplisit.
- Locator CSS dalam seperti rantai kelas dan indeks; "ambil elemen pertama" untuk meredam error.
- Tes saling bergantung (tes B memakai data buatan tes A), atau satu akun bersama dipakai paralel.
- Login lewat UI di setiap tes; berkas state otentikasi di repo.
- Assertion di dalam page object yang membuatnya sulit dipakai ulang; page object raksasa.
- Menerima semua diff visual otomatis; baseline dibuat di laptop lalu dibandingkan di CI.
- Retry tanpa batas untuk "menghijaukan" build.
- Menjalankan E2E terhadap produksi dengan akun dan data nyata.

### Kapan jangan
- Jangan menulis E2E untuk logika yang bisa diuji di unit atau API.
- Jangan mengotomasi UI yang masih berubah tiap hari; tunggu stabil atau uji manual dulu.
- Jangan visual regression untuk halaman dengan konten dinamis yang tak bisa dibekukan.
- Jangan mengotomasi uji yang nilainya hanya ada saat dijelajahi manusia (kenyamanan, pembaca layar penuh); pakai uji eksploratori.
- Jangan memakai satu kerangka karena tren; kendala arsitektur (lintas origin, multi-tab, seluler) harus diperiksa dulu.

### Pembagian tanggung jawab
Catatan ini adalah praktik tangan otomasi UI/E2E. Strategi tes frontend dan skenario per layar ada di [[Frontend - strategi tes UI]], pendekatan tes proyek di [[Strategi pengujian - piramida dan teknik desain tes]], dan manajemen pengujian (risiko, laporan, keputusan rilis) di [[QA Lead dan manajemen pengujian]]. Hub otomasi memetakan lapisan lain: [[Test automation - strategi piramida dan ROI otomasi]], [[Test automation - uji API dan kontrak]], [[Test automation - CI pipeline paralelisasi retry dan pengelolaan uji flaky]].

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| Playwright menganjurkan locator berorientasi pengguna (peran, label, teks, ID uji); CSS/XPath tak dianjurkan; locator mode ketat; first/last/nth tak dianjurkan; filter dan chaining | cocok | https://playwright.dev/docs/locators |
| Auto-wait Playwright: elemen dicek terlihat, stabil, bisa menerima pointer, aktif (dan editable untuk fill); assertion web-first mencoba ulang | cocok | https://playwright.dev/docs/actionability |
| Trace memuat aksi, snapshot DOM, film tangkapan layar, konsol, jaringan; nilai opsi trace (on-first-retry, on-all-retries, retain-on-failure, on, off) | cocok | https://playwright.dev/docs/trace-viewer |
| Auth: state tersimpan, setup project, akun per worker, login via API, banyak peran; berkas auth jangan di-commit | cocok | https://playwright.dev/docs/auth |
| Visual: baseline diambil sampai dua tangkapan sama, nama berkas memuat browser dan OS, tuning toleransi, perintah update snapshot | cocok | https://playwright.dev/docs/test-snapshots |
| Aksesibilitas: integrasi axe, bisa dibatasi ke aturan WCAG, hanya menangkap sebagian masalah, dianjurkan dipadu manual, pengecualian elemen melewatkan turunan | cocok | https://playwright.dev/docs/accessibility-testing |
| Tiga mesin browser; WebKit Playwright bukan Safari bermerek | cocok | https://playwright.dev/docs/browsers |
| Emulasi perangkat, viewport, locale, zona waktu, geolokasi, skema warna, offline | cocok | https://playwright.dev/docs/emulation |
| Retry bawaan mati; flaky bila lulus saat retry; worker diganti setelah gagal | cocok | https://playwright.dev/docs/test-retries |
| Paralel: file paralel, tes dalam file berurutan, worker tak berkomunikasi, konteks terisolasi per tes, indeks worker untuk data | cocok | https://playwright.dev/docs/test-parallel |
| Page object memusatkan locator dan menyederhanakan penulisan dan perawatan | cocok | https://playwright.dev/docs/pom |
| Prinsip page object Selenium (ekspos layanan, assertion di tes, kembalikan objek berikutnya, komponen) | cocok | https://www.selenium.dev/documentation/test_practices/encouraged/page_object_models/ |
| Selenium: penantian implisit dan eksplisit, jangan dicampur, sleep tak andal; WebDriver adalah W3C Recommendation | cocok | https://www.selenium.dev/documentation/webdriver/waits/ ; https://www.selenium.dev/documentation/webdriver/ |
| Cypress: query dan assertion diulang, aksi sekali, batas waktu bawaan 4 detik, assertion tengah-rantai mengunci subjek | cocok | https://docs.cypress.io/app/core-concepts/retry-ability |
| Cypress: berjalan di dalam browser, JavaScript, satu browser per instans, satu superdomain per tes (lintas origin pakai perintah khusus), akses backend lewat tugas/request | cocok | https://docs.cypress.io/app/references/trade-offs |
| Appium: UI automation banyak platform; inti, driver, klien, plugin; driver Espresso, UiAutomator2 (Android), XCUITest (iOS) | cocok | https://appium.io/docs/en/latest/intro/ ; https://appium.io/docs/en/latest/ecosystem/drivers/ |
| Kapan UI/E2E tepat, anti-pattern, kebijakan karantina flaky, matriks browser, perbandingan konseptual | praktik umum, bukan klaim sumber | - |
| Klaim yang sengaja tidak dibuat: daftar browser Cypress, Selenium Grid, nomor versi kerangka mana pun | tak terverifikasi (tidak diklaim) | - |

Catatan: dokumentasi dibaca lewat ringkasan WebFetch pada 2026-11-03 dan diringkas dengan kata sendiri; tidak ada klaim nomor versi. Ini rujukan metode, bukan jaminan kualitas atau keputusan rilis.
