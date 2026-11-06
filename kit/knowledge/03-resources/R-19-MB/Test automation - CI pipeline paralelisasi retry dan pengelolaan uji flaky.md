---
node_id: met-testauto-ci-pipeline-flaky
node_para: resource
title: Test automation - CI pipeline, paralelisasi, retry, dan pengelolaan uji flaky
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-03
summary: Menaruh otomasi uji di CI: tahap cepat ke lambat, sharding, seleksi uji dari perubahan, kebijakan retry, karantina flaky, artefak, gerbang merge request, cache, metrik, dan menjaga uji deterministik.
part_of: [Otomasi pengujian dan performance testing]
relates: [Otomasi pengujian dan performance testing, Test automation - strategi piramida dan ROI otomasi, Test automation - UI dan end-to-end, Test automation - data uji dan lingkungan, Test automation - uji non-fungsional otomatis selain performa, Frontend - strategi tes UI, Git - integrasi CI-CD tag rilis SemVer dan hotfix, Git management, Git - review MR kolaborasi dan dokumen kontribusi, CI-CD dan manajemen rilis, Metrik dan pelaporan pengujian, Strategi pengujian - piramida dan teknik desain tes, QA Lead dan manajemen pengujian]
---
## Inti
- **Pipeline uji dari termurah ke termahal**: lint, unit, komponen dulu; e2e hanya bila tahap cepat hijau.
- **Paralelisasi aman hanya bila uji saling lepas**; uji berbagi data akan flaky saat dibagi ke banyak mesin.
- **Seleksi uji dari perubahan** adalah akselerator, bukan pengganti suite penuh.
- **Retry itu alat deteksi, bukan penghijau**: uji yang lulus setelah retry tetap dicatat flaky.
- **Uji flaky dikarantina dengan pemilik dan tenggat**, lalu diperbaiki atau dihapus ([[Frontend - strategi tes UI]]).
- **Kegagalan wajib meninggalkan bukti** (log, trace, tangkapan layar) tanpa secret dan PII.
- **Ukur tingkat flaky, waktu umpan balik, dan waktu perbaikan uji merah**, untuk menemukan masalah, bukan menghakimi tim.

## Detail
### Tahapan pipeline (cepat ke lambat)
| Tahap | Isi | Kapan jalan | Sifat gerbang |
|---|---|---|---|
| 1. Statis | Lint, format, pemeriksaan tipe, pemindaian secret | Tiap push | Blokir |
| 2. Unit dan komponen | Logika murni, komponen dengan dependensi di-fake ([[Test automation - uji unit komponen dan integrasi]]) | Tiap push | Blokir |
| 3. Integrasi dan kontrak | Layanan dengan DB atau antrean sungguhan di kontainer, uji kontrak API ([[Test automation - uji API dan kontrak]]) | Tiap merge request | Blokir |
| 4. E2E alur kritis | Sedikit skenario lintas sistem di lingkungan menyerupai produksi ([[Test automation - UI dan end-to-end]]) | Merge request ke cabang utama atau sebelum rilis | Blokir untuk alur kritis, informatif untuk sisanya |
| 5. Non-fungsional | Keamanan, aksesibilitas, performa ([[Test automation - uji non-fungsional otomatis selain performa]], [[Test automation - uji performa dan beban]]) | Terjadwal dan sebelum rilis; versi ringan di merge request | Sesuai risiko |
| 6. Regresi penuh | Seluruh suite tanpa seleksi | Malam hari atau cabang utama | Pemicu perbaikan, bukan blokir merge |

Prinsip urutan: **tahap yang lebih murah dan lebih sering gagal berjalan lebih awal**, dan tahap lebih lambat tidak dimulai bila tahap sebelumnya merah. Tahap yang tidak saling bergantung boleh paralel untuk menekan waktu total. Target durasi per tahap ditetapkan tim berdasarkan kesabaran developer, bukan angka dari catatan ini.

### Paralelisasi dan sharding
| Teknik | Cara kerja | Catatan |
|---|---|---|
| Paralel dalam satu mesin | Beberapa worker menjalankan uji berbeda sekaligus | Syarat: uji tidak berbagi state |
| Sharding antar mesin | Suite dibagi N bagian, tiap bagian jadi satu job | Satu job per shard; laporan digabung di akhir |
| Matriks | Uji yang sama dijalankan pada kombinasi konfigurasi (browser, versi) | Beda tujuan dari sharding: ini memperluas cakupan, bukan memangkas waktu |
| Penyeimbangan | Pembagian per berkas bisa timpang bila ukuran berkas tidak seimbang | Pembagian per uji lebih merata bila uji memang boleh paralel penuh |

Contoh Playwright dan GitHub Actions (ilustratif, tanpa pin versi; pin sesuai kebijakan dependensi di RULES H12):

```yaml
jobs:
  e2e:
    strategy:
      fail-fast: false          # lihat hasil semua shard, bukan hanya yang pertama merah
      matrix:
        shardIndex: [1, 2, 3, 4]
        shardTotal: [4]
    steps:
      - run: npx playwright test --shard=${{ matrix.shardIndex }}/${{ matrix.shardTotal }}
  gabung-laporan:
    needs: [e2e]
    if: ${{ !cancelled() }}
    steps:
      - run: npx playwright merge-reports --reporter html ./all-blob-reports
```

Di GitLab CI, padanannya `parallel` dengan variabel `CI_NODE_INDEX` dan `CI_NODE_TOTAL` yang dibaca skrip uji. Aturan praktis sharding:
1. Satu shard tidak boleh bergantung pada hasil shard lain; data uji dibuat per uji atau per worker ([[Test automation - data uji dan lingkungan]]).
2. Bila lingkungan bersama (DB uji tunggal) menjadi leher botol, sharding malah menambah flaky; beri tiap shard skema atau namespace sendiri.
3. Perhatikan batas runner: job berlebih antre dan waktu total tidak turun.
4. Tentukan apakah `fail-fast` antar shard dimatikan (lihat semua kegagalan dalam satu run, lebih hemat putaran) atau dinyalakan (hemat sumber daya, tapi menutupi kegagalan lain).

### Seleksi uji berdasarkan perubahan (test impact analysis)
| Pendekatan | Cara kerja | Risiko |
|---|---|---|
| Peta uji-ke-kode dari cakupan | Rekam berkas produksi yang disentuh tiap uji, jalankan uji yang terkait berkas yang berubah | Peta usang bila tidak diperbarui; uji yang bergantung pada berkas sumber daya atau konfigurasi luput |
| Graf dependensi build | Sistem build berbasis graf menjalankan uji target yang terdampak | Hanya sebaik deklarasi dependensi |
| Filter jalur di CI | Job hanya jalan bila berkas di jalur tertentu berubah | Kasar; perubahan lintas modul atau konfigurasi bersama bisa terlewat |
| Hanya uji yang berubah | Menjalankan berkas uji yang berubah dibanding cabang acuan | **Bukan analisis dampak kode**: berkas uji yang tidak diubah tetap bisa pecah oleh perubahan produksi |

Aturan aman:
1. Seleksi dipakai untuk umpan balik cepat di merge request; **suite penuh tetap jalan** di cabang utama atau terjadwal agar uji yang luput tertangkap.
2. Perubahan pada berkas bersama (konfigurasi, pustaka inti, skema, pipeline itu sendiri) memaksa suite penuh.
3. Filter jalur yang melewati sebuah workflow bisa membuat status check wajib menggantung sehingga merge terblokir; rancang check wajib yang tetap melapor walau tahapnya dilewati.
4. Catat uji mana yang dilewati dan alasannya di laporan, supaya "hijau" bisa dibaca dengan benar.

### Kebijakan retry
Playwright mengelompokkan hasil: **passed** (lulus percobaan pertama), **flaky** (gagal lalu lulus saat retry), **failed** (gagal di semua percobaan). Pengelompokan itu jadi dasar kebijakan.

| Situasi | Boleh retry? | Alasan dan syarat |
|---|---|---|
| Kegagalan infrastruktur (runner mati, jaringan putus saat mengambil dependensi) | Ya, di tingkat job | Batasi pada jenis kegagalan infra (mis. `retry:when` di GitLab), bukan semua kegagalan |
| Uji e2e yang bergantung browser dan jaringan | Ya, 1 sampai 2 kali | Hanya sebagai deteksi; hasil "flaky" wajib dicatat dan dibawa ke triase |
| Uji unit dan komponen | Tidak | Uji deterministik; kegagalan acak berarti ada bug di uji atau kode |
| Uji yang memverifikasi uang, saldo, atau idempotensi ([[Test automation - pengujian otomatis untuk sistem keuangan dan pembayaran]]) | Tidak untuk menghijaukan | Kegagalan sesekali bisa berarti race condition sungguhan di produk |
| Uji dengan efek samping tak terpulihkan di lingkungan bersama | Tidak | Ulang menggandakan efek |
| Retry tanpa batas atau dengan jeda acak | Tidak | Menutupi masalah dan memperpanjang waktu umpan balik |

Aturan tambahan:
- **Lulus-setelah-retry bukan hijau penuh**: tampilkan sebagai peringatan, hitung dalam metrik flaky. Playwright menyediakan opsi agar run gagal bila ada uji flaky; pakai untuk cabang yang ingin ketat.
- Retry per uji lebih baik daripada mengulang seluruh job, karena tidak membuang waktu dan tidak menyamarkan lokasi masalah.
- Retry di dalam kode produksi (mis. klien HTTP) berbeda urusan dengan retry uji; yang kedua tidak boleh menutupi bug pertama ([[Backend - konkurensi resiliensi dan transaksi]]).

### Karantina uji flaky
Prinsip dasar (uji non-deterministik dipisah dari uji sehat agar umpan balik tetap tepercaya, dengan batas jumlah atau waktu agar tidak dilupakan) sudah ada di [[Frontend - strategi tes UI]]; jangan diulang di sini. Yang ditambahkan untuk pipeline:

| Unsur | Praktik |
|---|---|
| Penandaan | Uji diberi tag atau dipindah ke suite karantina; tidak dihapus dan tidak dimatikan diam-diam |
| Tempat jalan | Suite karantina jalan terpisah dan tidak memblokir merge; tetap dijalankan agar datanya terkumpul |
| Pemilik dan tenggat | Satu nama pemilik dan satu tanggal batas per uji; catat di templat triase (`_templates/testauto-triase-flaky`) |
| Batas | Batasi jumlah uji karantina dan umur maksimum; melewati batas memicu eskalasi ke lead |
| Uji kritis | Uji yang melindungi alur uang tidak dikarantina tanpa kompensasi (pemeriksaan manual atau uji pengganti) yang disepakati dengan [[QA Lead dan manajemen pengujian]] |
| Keluar karantina | Lulus berturut-turut dalam jumlah run yang ditetapkan, atau diganti uji yang lebih rendah di piramida ([[Test automation - strategi piramida dan ROI otomasi]]), atau dihapus dengan alasan tertulis |
| Peninjauan | Daftar karantina ditinjau rutin; uji baru bisa dijalankan berulang di cabang sebelum masuk gerbang untuk menguji kestabilannya |

### Penyebab flaky yang umum
| Penyebab | Gejala khas | Penangkal |
|---|---|---|
| Data atau state bersama antar uji | Lulus sendiri, gagal bila dijalankan bersama atau urutan berubah | Data per uji, bersihkan jejak, hindari urutan implisit |
| Penantian berbasis waktu tetap (`sleep`) | Gagal di mesin lambat | Tunggu kondisi atau respons dengan batas waktu |
| Ketergantungan pada jam sistem | Gagal dekat tengah malam, akhir bulan, atau pergantian zona waktu | Jam dapat disuntik dan dibekukan |
| Layanan eksternal tidak stabil | Gagal acak pada panggilan jaringan | Test double plus uji kontrak berkala ([[Test automation - uji API dan kontrak]]) |
| Race condition di kode atau uji | Gagal di beban atau paralel tinggi | Perbaiki sinkronisasi; jangan tambah retry |
| Kebocoran sumber daya | Gagal makin sering seiring berjalannya suite | Tutup koneksi dan proses di teardown |
| Data acak tanpa seed | Tidak bisa direproduksi | Catat seed pada tiap run dan cetak saat gagal |
| Selector atau locator rapuh | Gagal setelah perubahan UI kecil | Cari berdasarkan peran dan label ([[Frontend - strategi tes UI]]) |
| Lingkungan berbeda (CPU, memori, versi) | Hanya gagal di CI | Samakan image dan batas sumber daya, rekam versi |
| Urutan eksekusi paralel yang tak diduga | Gagal hanya di shard tertentu | Isolasi per worker, cek pembagian shard |

### Pelaporan hasil dan artefak
| Artefak | Isi | Catatan |
|---|---|---|
| Ringkasan hasil | Lulus, gagal, flaky, dilewati, durasi, uji yang diseleksi | Dibaca di halaman merge request |
| Laporan terstruktur | Format yang dapat diparse (mis. JUnit XML) untuk tren dan metrik | Sumber data metrik di bawah |
| Log | Log uji dan log layanan yang diuji, berkorelasi lewat ID | Tanpa secret dan PII ([[Strategi pengujian - piramida dan teknik desain tes]], RULES H11) |
| Trace, video, tangkapan layar | Untuk uji UI; trace Playwright menyimpan langkah, snapshot DOM, jaringan, dan konsol | Rekam pada percobaan ulang pertama atau pada kegagalan agar sumber daya hemat |
| Data masukan dan seed | Agar kegagalan bisa direproduksi | Nilai sintetis saja |

Praktik:
1. Unggah artefak **walau job gagal** (di GitLab lewat `artifacts:when: always`; di GitHub Actions pakai kondisi yang tetap berjalan saat gagal), karena justru saat gagal artefak diperlukan.
2. Beri masa simpan terbatas (mis. `expire_in` di GitLab, `retention-days` di GitHub) selaras kebijakan retensi organisasi.
3. Laporan digabung dari semua shard menjadi satu pandangan.
4. Artefak video dan trace bisa memuat layar dengan data; pastikan data uji sintetis.

Contoh GitLab CI (ilustratif):

```yaml
uji-integrasi:
  stage: test
  parallel: 4
  script:
    - ./jalankan-uji.sh --bagian "$CI_NODE_INDEX/$CI_NODE_TOTAL"
  retry:
    max: 1
    when: runner_system_failure   # hanya gagal infrastruktur
  artifacts:
    when: always
    expire_in: 1 week
    paths: [laporan/]
```

### Gerbang kualitas pada merge request
| Gerbang | Isi | Catatan |
|---|---|---|
| Check wajib | Tahap 1 sampai 3 hijau; e2e alur kritis bila terpengaruh | Daftar check wajib dicatat dan ditinjau |
| Merge queue | Uji dijalankan pada hasil gabungan sebelum benar-benar merge | Mengurangi "hijau di cabang, merah setelah merge" ([[Git - integrasi CI-CD tag rilis SemVer dan hotfix]]) |
| Cakupan perubahan | Perubahan perilaku disertai uji; bug lolos menghasilkan uji regresi | Bukan target persen mentah |
| Pemblokir pelanggaran | Temuan keamanan berat, pelanggaran kontrak API, regresi performa melewati anggaran | Ambang ditetapkan tim, sumbernya di [[Test automation - uji non-fungsional otomatis selain performa]] |
| Review manusia | Peninjau memeriksa kualitas uji, bukan hanya kode ([[Git - review MR kolaborasi dan dokumen kontribusi]]) | Uji dihapus atau dilonggarkan butuh alasan |
| Aturan bypass | Melewati gerbang hanya dengan persetujuan tercatat | Detail tata kelola repo di [[Git management]] |

Gerbang pipeline adalah masukan untuk keputusan merge, bukan keputusan rilis; rilis berada di [[CI-CD dan manajemen rilis]] dan pemangku kepentingan.

### Cache dan waktu build
| Hal | Praktik |
|---|---|
| Kunci cache | Turunkan dari hash berkas kunci dependensi; isi cache tak berubah, jadi dependensi baru berarti kunci baru |
| Isi yang di-cache | Dependensi dan hasil build yang aman dipakai ulang; **jangan** cache data atau state uji |
| Keamanan | Jangan simpan secret di cache; isi cache tidak diverifikasi sehingga cache beracun bisa menjalankan kode sembarang |
| Cakupan akses | Cache dari cabang anak atau saudara tidak terbaca, dan cabang utama jadi sumber umum |
| Kuota | Cache yang lama tidak diakses dihapus dan ada batas ukuran per repo; cache yang sering terhapus berarti kunci atau ukurannya perlu ditinjau |
| Dependensi | Pin versi dan pasang dari lockfile (RULES H12) |
| Image | Image kontainer uji tetap dan terversi agar lingkungan stabil |
| Pembatalan | Run lama pada cabang yang sama dibatalkan saat commit baru masuk (concurrency atau `interruptible`), tapi jangan untuk job deploy |

### Metrik pipeline dan uji
| Metrik | Definisi kerja | Dipakai untuk |
|---|---|---|
| Tingkat flaky | Uji yang hasilnya berbeda pada kode sama dibagi jumlah uji yang berjalan, per periode | Tren kesehatan; target menurun |
| Tingkat lulus-setelah-retry | Run yang hijau hanya karena retry | Menunjukkan seberapa besar retry menutupi masalah |
| Waktu umpan balik | Dari push sampai hasil tahap blokir (median dan persentil atas) | Pengalaman developer; temukan tahap lambat |
| Waktu perbaikan uji merah | Dari uji gagal pertama di cabang utama sampai hijau kembali | Disiplin merawat uji |
| Umur dan jumlah karantina | Uji karantina dan berapa lama | Antrean utang uji |
| Rasio kegagalan infra vs produk vs uji | Klasifikasi tiap kegagalan | Menunjukkan di mana pembenahan paling berguna |
| Durasi per tahap | Median per tahap | Menentukan sharding atau pemindahan uji ke tahap lain |

Metrik yang menjadi target akan dimanipulasi (mis. menghapus uji agar flaky turun). Baca bersama konteks, dan hubungkan ke pelaporan di [[Metrik dan pelaporan pengujian]].

### Menjaga uji tetap deterministik
1. Setiap uji menyiapkan data sendiri dan membersihkan jejaknya; tidak ada urutan implisit.
2. Jam, acak, dan UUID dapat disuntik; seed dicatat.
3. Jaringan keluar diblokir di uji unit dan komponen; layanan luar diganti test double.
4. Tunggu kondisi, bukan waktu.
5. Lingkungan CI sama dari run ke run: image tetap, versi dipin, sumber daya dibatasi sama.
6. Jalankan uji baru berulang kali (mis. beberapa kali berturut-turut) sebelum masuk ke gerbang.
7. Uji dapat dijalankan dalam urutan acak; kegagalan akibat urutan diperlakukan sebagai bug uji.
8. Kegagalan pertama diselidiki dari artefak, bukan dengan menjalankan ulang sampai hijau.

### Anti-pattern
Retry tanpa batas atau retry yang tidak dicatat; mematikan uji merah tanpa pemilik dan tenggat; karantina yang tumbuh terus; semua tahap berjalan serial padahal bisa paralel; e2e dijalankan sebelum unit lulus; seleksi uji tanpa suite penuh sebagai jaring pengaman; cache data uji; artefak yang bocor data sensitif; metrik flaky dikejar dengan menghapus uji; gerbang merge yang bisa dilewati tanpa jejak; menjalankan ulang pipeline sampai hijau lalu menyatakan selesai.

### Kapan jangan
- Proyek kecil dengan satu suite cepat: cukup satu tahap blokir tanpa sharding atau seleksi; kompleksitas tambahan tidak sepadan.
- Belum ada uji yang stabil: perbaiki fondasi (isolasi data, penantian) sebelum menambah retry atau paralel.
- Seleksi uji pada kode yang jarang diuji atau tanpa peta cakupan terpercaya: jalankan suite penuh.
- Uji yang menyentuh uang atau kepatuhan: jangan "diselamatkan" dengan retry; selidiki kegagalan sebagai potensi bug nyata.

### Pembagian tanggung jawab
Catatan ini membahas rekayasa otomasi di pipeline. Strategi tes, risiko, dan pelaporan ke pemangku kepentingan ada di [[QA Lead dan manajemen pengujian]] dan [[Risk-based testing untuk QA Lead]]; bentuk piramida di [[Test automation - strategi piramida dan ROI otomasi]]; pengelolaan cabang dan merge request di [[Git management]].

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| Playwright: sharding lewat `--shard=x/y`; pembagian per berkas secara bawaan, per uji bila `fullyParallel`; laporan blob digabung dengan `merge-reports`; contoh GitHub Actions memakai matriks `shardIndex` dan `shardTotal` serta job gabung dengan `needs` | cocok | https://playwright.dev/docs/test-sharding |
| Playwright: tanpa retry secara bawaan; hasil passed, flaky (gagal lalu lulus saat retry), failed; worker baru dimulai setelah uji gagal | cocok | https://playwright.dev/docs/test-retries |
| Playwright: `trace: 'on-first-retry'` merekam pada retry pertama; contoh `retries: process.env.CI ? 2 : 0`; isi trace (langkah, snapshot DOM, jaringan, konsol, log) | cocok | https://playwright.dev/docs/trace-viewer-intro |
| Playwright CLI: `--only-changed` membandingkan berkas uji yang berubah (bukan dampak kode, hanya Git), `--last-failed`, `--repeat-each`, `--fail-on-flaky-tests`, `--max-failures` | cocok | https://playwright.dev/docs/test-cli |
| GitHub Actions: matriks, `fail-fast` membatalkan job yang berjalan atau antre bila ada job gagal, `max-parallel`, `continue-on-error` | cocok (nilai bawaan fail-fast dan timeout-minutes tidak dibaca, tidak diklaim) | https://docs.github.com/en/actions/using-jobs/using-a-matrix-for-your-jobs |
| GitHub Actions: filter `paths` dan check wajib yang menggantung bila workflow dilewati; `concurrency` dengan `cancel-in-progress` | cocok | https://docs.github.com/en/actions/using-workflows/workflow-syntax-for-github-actions |
| GitHub Actions cache: kunci dan restore-keys, isi tak berubah, akses cabang saat ini dan bawaan, penghapusan setelah 7 hari tak diakses, batas bawaan 10 GB per repo, peringatan secret dan cache beracun | cocok | https://docs.github.com/en/actions/using-workflows/caching-dependencies-to-speed-up-workflows |
| GitHub Actions artifact: unggah dan unduh, `retention-days` per artifact dibatasi level repo, organisasi, atau enterprise | cocok (nilai retensi bawaan tidak ada di halaman, tidak diklaim) | https://docs.github.com/en/actions/using-workflows/storing-workflow-data-as-artifacts |
| GitLab CI: `parallel` 1 sampai 200 dengan `CI_NODE_INDEX` dan `CI_NODE_TOTAL`; `retry` maksimum 2 dengan `retry:when`; `rules:changes`; `needs`; `interruptible`; `artifacts:when` dan `artifacts:expire_in` | cocok | https://docs.gitlab.com/ee/ci/yaml/ |
| Test impact analysis: peta uji-ke-kode dari cakupan, risiko uji luput dan peta usang, dipakai untuk mempercepat umpan balik | cocok (artikel praktisi untuk konsep, bukan klaim alat) | https://martinfowler.com/articles/rise-test-impact-analysis.html |
| Karantina uji non-deterministik dengan batas jumlah atau waktu, sumber non-determinisme (isolasi, asinkron, layanan jarak jauh, waktu, kebocoran sumber daya) | cocok (artikel praktisi untuk konsep) | https://martinfowler.com/articles/nonDeterminism.html |
| Urutan tahap pipeline, kebijakan retry, templat karantina, penyebab flaky, metrik, gerbang merge, determinisme | praktik umum, bukan klaim sumber | - |
| Angka flaky di Google dan strategi mitigasinya | tak terverifikasi (isi artikel Google Testing Blog tidak terbaca lewat WebFetch; tidak dipakai di catatan ini) | https://testing.googleblog.com/2016/05/flaky-tests-at-google-and-how-we.html |

Catatan ini rujukan metode, bukan jaminan kualitas atau keputusan rilis.
