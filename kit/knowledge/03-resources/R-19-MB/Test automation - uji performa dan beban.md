---
node_id: met-testauto-performa-beban
node_para: resource
title: Test automation - uji performa dan beban
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
summary: Rekayasa performance testing: jenis uji, model beban (arrival rate vs pengguna serentak), alat (k6, JMeter, Gatling, Locust), metrik persentil, hukum Little, jebakan, kriteria lulus dari SLO, laporan, gerbang CI.
part_of: [Otomasi pengujian dan performance testing]
relates: [Test automation - uji non-fungsional otomatis selain performa, Test automation - data uji dan lingkungan, Test automation - CI pipeline paralelisasi retry dan pengelolaan uji flaky, Test automation - strategi piramida dan ROI otomasi, Test automation - pengujian otomatis untuk sistem keuangan dan pembayaran, Quality Attribute Scenario dan utility tree, SRE dan observabilitas (SLI SLO alert postmortem), Kapasitas dan biaya operasi (capacity planning FinOps), DBA - performa dan tuning berbasis bukti, Frontend - performa dan Core Web Vitals, Backend - konkurensi resiliensi dan transaksi, Metode caching - kapan di mana dan batasnya, QA Lead dan manajemen pengujian]
---
## Inti
- **Uji performa menjawab pertanyaan berangka dari SLO** ([[Quality Attribute Scenario dan utility tree]], [[SRE dan observabilitas (SLI SLO alert postmortem)]]); tanpa target, hasilnya hanya grafik.
- **Model beban dulu, alat belakangan**: transaksi, campuran, think time, dan laju kedatangan dari data produksi atau perkiraan bisnis.
- **Open model (laju kedatangan) lebih jujur daripada closed model** untuk sistem publik; closed menyembunyikan masalah (coordinated omission).
- **Persentil (p95, p99), bukan rata-rata**, yang menyembunyikan ekor lambat.
- **Hasil sah hanya bila lingkungan, data, dan generator beban sah.**
- **Ukur sumber daya bersama latensi** (CPU, memori, koneksi database, antrean).
- Smoke kecil masuk CI, yang besar dijadwalkan; kapasitas di [[Kapasitas dan biaya operasi (capacity planning FinOps)]]. Ini mengurangi risiko, tidak menjamin produksi.

## Detail
### Jenis uji performa
| Jenis | Pertanyaan | Pola beban | Keluaran utama |
|---|---|---|---|
| Smoke | Skrip dan sistem hidup di beban minimal? | Beban sangat kecil, singkat | Skrip valid; jalankan pertama dan setiap perubahan relevan |
| Load (beban rata-rata) | Memenuhi SLO pada beban normal dan puncak yang diharapkan? | Naik, tahan (plateau), turun | Latensi, galat, throughput vs target |
| Stress | Bagaimana perilaku di atas beban puncak? Degradasi anggun atau runtuh? | Di atas puncak yang diharapkan | Titik mulai menurun, jenis kegagalan, pemulihan |
| Soak / endurance | Stabil dalam waktu lama? | Beban sedang selama berjam-jam | Kebocoran memori, koneksi, disk, degradasi bertahap |
| Spike | Selamat dan pulih dari lonjakan mendadak? | Naik tajam lalu turun | Waktu pulih, antrean, galat saat lonjakan |
| Breakpoint | Kapasitas maksimum di mana sistem gagal? | Naik bertahap sampai gagal | Batas kapasitas dan hambatan pertama |
| Scalability | Apakah tambahan sumber daya menambah kapasitas sebanding? | Ulangi beban pada ukuran sumber daya berbeda | Kurva kapasitas vs sumber daya; masukan ke [[Kapasitas dan biaya operasi (capacity planning FinOps)]] |

Dokumentasi k6 mendefinisikan smoke, average-load, stress, soak, spike, breakpoint dan menyarankan memulai dari smoke serta memadukan beberapa jenis karena tak ada satu uji yang menangkap semua risiko. Scalability adalah istilah praktik umum.

### Pemodelan beban kerja
| Elemen | Pertanyaan | Sumber data |
|---|---|---|
| Jenis pengguna/aktor | Pelanggan, merchant, admin, sistem mitra? | Analitik produk, log akses |
| Campuran transaksi | Berapa persen cek saldo, transfer, riwayat, pembayaran? | Log produksi, metrik per endpoint |
| Think time | Jeda manusia antar-langkah | Analitik sesi; jangan nol, jangan seragam |
| Laju kedatangan | Berapa transaksi per detik di puncak? | Puncak produksi dikali faktor pertumbuhan dan kampanye |
| Pola waktu | Gajian, tanggal tua, promo, jam cut-off, akhir bulan | Kalender bisnis, riwayat |
| Ukuran dan sebaran data | Berapa akun, transaksi, merchant aktif? | Statistik database produksi (tanpa PII) |
| Kegagalan alami | Persentase input salah, saldo kurang, timeout mitra | Log galat produksi |

**Open vs closed:**
- Closed model (jumlah pengguna serentak tetap): tiap pengguna mulai iterasi baru setelah yang lama selesai; kecepatan sistem menentukan laju kedatangan. Cocok untuk sistem internal dengan populasi terbatas.
- Open model (laju kedatangan tetap): iterasi dimulai menurut jadwal, tak peduli yang sebelumnya sudah selesai. Cocok untuk layanan publik. Bila sistem melambat, pekerjaan menumpuk, seperti di dunia nyata.
- Pada k6, executor berbasis arrival-rate (constant dan ramping) bersifat open; executor berbasis VU (constant-vus, ramping-vus) bersifat closed. Pada arrival-rate, jumlah VU yang disiapkan (`preAllocatedVUs`, `maxVUs`) harus cukup; bila kurang, k6 membuat VU baru saat berjalan dan laju target bisa tak tercapai. Gatling punya `injectOpen` dan `injectClosed`, dengan blok seperti `constantUsersPerSec`, `rampUsersPerSec`, `constantConcurrentUsers`. Locust bekerja per pengguna dengan `wait_time`; ia tidak menambah pengguna untuk mengejar laju target, jadi pacing hanya memperlambat.

### Alat umum (konseptual)
| Alat | Skrip | Ciri | Pertimbangan |
|---|---|---|---|
| k6 | JavaScript | Skenario dengan executor open dan closed; thresholds yang membuat proses keluar dengan kode non-nol bila gagal; metrik bawaan | Cocok untuk CI dan tim yang nyaman dengan kode |
| JMeter | Plan uji (umumnya lewat GUI) dan berkas konfigurasi | Alat matang, banyak protokol dan plugin | Dokumentasi resmi menganjurkan GUI hanya untuk menyusun skrip dan mode CLI untuk menjalankan beban, serta menghindari listener berat; **tak terverifikasi langsung, lihat jejak** |
| Gatling | Java, JavaScript/TypeScript | Simulasi sebagai kode; profil injeksi open dan closed; protokol HTTP, WebSocket, SSE, GraphQL, JMS, MQTT, gRPC | Cocok untuk kode di repo dan CI |
| Locust | Python | Perilaku pengguna sebagai kelas Python; UI web atau headless; satu master dengan banyak worker | Mudah untuk logika kompleks; bukan model arrival-rate murni |

Pilih berdasarkan bahasa tim, protokol yang diuji, kebutuhan open model, integrasi CI, dan pelaporan. Verifikasi fitur di dokumentasi resmi saat memutuskan; catatan ini tidak menyebut nomor versi.

Contoh ilustratif k6: laju kedatangan tetap dengan ambang dari SLO (alamat dasar dari variabel lingkungan):

```js
import http from 'k6/http';
import { check } from 'k6';

export const options = {
  scenarios: {
    cek_saldo: {
      executor: 'constant-arrival-rate',
      rate: 50, timeUnit: '1s', duration: '10m',
      preAllocatedVUs: 100, maxVUs: 300,
    },
  },
  thresholds: {
    http_req_failed: ['rate<0.01'],
    http_req_duration: ['p(95)<400', 'p(99)<1000'],
  },
};

export default function () {
  const res = http.get(`${__ENV.BASE_URL}/api/saldo`);
  check(res, { 'status 200': (r) => r.status === 200 });
}
```

### Metrik
| Metrik | Arti | Catatan |
|---|---|---|
| Latensi p50 / p95 / p99 | Waktu respons di persentil tertentu | Laporkan sukses dan gagal terpisah; galat cepat bisa menurunkan angka secara menipu |
| Throughput | Transaksi atau request per detik yang benar-benar selesai | Bandingkan dengan target laju; selisih menandakan penumpukan atau iterasi yang tak terkirim |
| Tingkat galat | Persentase gagal (HTTP 5xx, timeout, konten salah walau 200) | Galat implisit (200 dengan isi salah) perlu `check` isi |
| Saturasi sumber daya | CPU, memori, I/O disk, jaringan, pool koneksi, thread | Kinerja sering turun sebelum 100 persen terpakai |
| Antrean | Panjang antrean permintaan, pesan, atau job | Antrean yang terus tumbuh = sistem tak mengejar |
| Dropped/tak terkirim | Iterasi yang tak mulai karena VU habis | Pada k6: `dropped_iterations`; tanda generator atau skenario tak cukup |

**Mengapa persentil.** Rata-rata 100 ms bisa menutupi 1 persen permintaan yang makan beberapa detik; ketika sebuah halaman memanggil banyak layanan, ekor lambat itu bisa menjadi pengalaman umum. Histogram latensi dengan batas bucket berjarak eksponensial menampilkan sebaran penuh. Aturan praktis: persentil tidak bisa dirata-ratakan antar-generator atau antar-menit; gabungkan sampel mentah atau histogram. Sampel harus cukup agar p99 bermakna (ribuan sampel, bukan puluhan).

Sinyal emas pemantauan (latensi, trafik, galat, saturasi) dipakai sebagai kerangka membaca hasil; padanannya di operasi ada di [[SRE dan observabilitas (SLI SLO alert postmortem)]].

### Hukum Little dan konkurensi
**L = lambda x W**: jumlah rata-rata permintaan di dalam sistem (L) sama dengan laju kedatangan (lambda) dikali waktu rata-rata di sistem (W).
- 100 request/detik dengan latensi rata-rata 0,2 detik berarti sekitar 20 permintaan serentak di dalam sistem. Jika latensi naik jadi 1 detik pada laju yang sama, 100 permintaan serentak: pool koneksi dan thread yang cukup tadi bisa habis.
- Untuk menentukan jumlah pengguna uji pada closed model: N = laju x (waktu respons + think time). Contoh: target 50 transaksi/detik, respons 0,5 detik, think time 9,5 detik, maka N = 50 x 10 = 500 pengguna.
- Implikasi: latensi yang naik menaikkan konkurensi pada laju tetap; karena itu saturasi pool dan antrean muncul mendadak ([[Backend - konkurensi resiliensi dan transaksi]]). Hukum ini berlaku untuk sistem stabil (rata-rata jangka panjang), bukan untuk lonjakan sesaat.

### Jebakan
| Jebakan | Gejala | Cara menghindari |
|---|---|---|
| Coordinated omission | Latensi tampak bagus padahal sistem sedang macet; hanya permintaan yang terkirim yang terukur | Pakai open model; ukur waktu dari waktu jadwal, bukan dari waktu kirim; periksa dropped iterations |
| Lingkungan tak setara produksi | Hasil tak bisa diekstrapolasi | Samakan topologi, ukuran instance, konfigurasi, versi; bila beda, katakan dan skalakan secara hati-hati |
| Data terlalu kecil | Query cepat karena tabel hanya berisi ratusan baris, indeks tak teruji | Isi data sebesar dan sesebaran produksi (sintetis, tanpa PII) |
| Cache hangat atau selalu kena | Latensi terlalu bagus | Variasikan kunci, uji juga kondisi dingin dan setelah deploy ([[Metode caching - kapan di mana dan batasnya]]) |
| Generator beban jenuh | Latensi naik karena penguji, bukan sistem | Pantau CPU, memori, jaringan generator; dokumentasi k6 menyarankan CPU di sekitar 80 persen atau kurang, memori di bawah sekitar 90 persen dari RAM tanpa swap, dan waspada jaringan sekitar 1 Gbit/s |
| Think time nol atau seragam | Beban tak realistis | Distribusi dari data sesi |
| Satu data untuk semua pengguna | Kunci panas di database, cache menyembunyikan beban | Parametrisasi data per iterasi |
| Mitra pihak ketiga ikut terbebani | Pelanggaran kontrak, pemblokiran, biaya | Virtualisasi layanan atau sandbox dengan izin ([[Test automation - data uji dan lingkungan]]) |
| Hasil sekali jalan | Variasi tak terlihat | Ulangi 2 sampai 3 kali, laporkan rentang |
| Warm-up tak dipisah | JIT dan pool menggeser angka awal | Buang fase pemanasan dari penilaian, tapi catat |
| Mengukur tanpa verifikasi isi | Respons cepat tapi galat | `check` isi respons |

### Data dan lingkungan uji
- Lingkungan: setara produksi sejauh mungkin; terisolasi dari uji lain; dependensi eksternal di-virtualisasi; klien jaringan realistis (generator di jaringan yang sama atau berjarak sesuai pengguna).
- Data: sintetis, ukuran dan sebaran seperti produksi, tanpa PII dan secret (RULES H11); bila dari produksi, dimasking. Pembuatan dan penyegaran data: [[Test automation - data uji dan lingkungan]].
- Reset kondisi antar-run (database, cache, antrean) supaya run dapat dibandingkan.
- Catat konfigurasi lingkungan, versi aplikasi, dan jumlah data di setiap laporan.
- Observabilitas aktif selama uji (metrik, log, trace) supaya hambatan bisa ditelusuri.
- Domain keuangan: lonjakan dan idempotensi (retry saat beban) perlu skenario khusus; lihat [[Test automation - pengujian otomatis untuk sistem keuangan dan pembayaran]] dan [[Payment - operasi pemantauan insiden uang DR dan pengujian]].

### Garis dasar (baseline) dan kriteria lulus dari SLO
1. Tetapkan SLI dan SLO dari kebutuhan bisnis ([[Quality Attribute Scenario dan utility tree]]), mis. "p95 transfer di bawah 800 ms pada 40 transaksi/detik, galat di bawah 0,5 persen".
2. Jalankan beban terkontrol pada versi stabil untuk membuat **baseline**: ini rujukan pembanding, bukan target.
3. Kriteria lulus = ambang absolut (dari SLO) **dan** batas regresi relatif terhadap baseline (mis. p95 tidak naik lebih dari persentase yang disepakati).
4. Ambang dipasang sebagai kode (mis. thresholds) supaya gagal otomatis.
5. Tinjau baseline tiap perubahan arsitektur atau lingkungan; baseline basi menghasilkan alarm palsu atau rasa aman palsu.
6. Anggaran galat dan laju bakar ada di [[SRE dan observabilitas (SLI SLO alert postmortem)]]; pemetaan ke kapasitas di [[Kapasitas dan biaya operasi (capacity planning FinOps)]].

### Analisis hambatan
| Gejala | Dugaan awal | Rujukan |
|---|---|---|
| Latensi naik, CPU database tinggi, query lambat | Indeks hilang, rencana kueri buruk, kunci | [[DBA - performa dan tuning berbasis bukti]] |
| Latensi naik, CPU aplikasi rendah, antrean tumbuh | Pool koneksi/thread habis, hambatan I/O, dependensi lambat | [[Backend - konkurensi resiliensi dan transaksi]] |
| Rasio cache kena rendah, beban database tinggi | Strategi cache atau kunci | [[Metode caching - kapan di mana dan batasnya]] |
| Latensi tinggi di sisi klien, bundle besar | Muatan halaman, rendering | [[Frontend - performa dan Core Web Vitals]] |
| Latensi acak dengan ekor panjang | GC, noisy neighbor, retry badai | Trace terdistribusi, [[SRE dan observabilitas (SLI SLO alert postmortem)]] |
| Throughput mendatar walau sumber daya longgar | Satu komponen serial (lock, thread tunggal) | Profiling dan telemetri per komponen |

Metode: ubah satu variabel per run, bandingkan terhadap baseline, perbaiki hambatan terbesar, ulangi.

### Pelaporan
Gunakan templat `knowledge/_templates/testauto-rencana-uji-performa.md`. Laporan minimal: tujuan dan SLO, model beban, lingkungan dan versi, hasil per metrik dibanding kriteria, grafik beban vs latensi vs sumber daya, hambatan yang ditemukan, batas validitas hasil (apa yang tidak setara produksi), rekomendasi. Bahasa risiko dan keputusan, bukan hanya angka ([[Metrik dan pelaporan pengujian]]).

### Gerbang performa di CI
- Smoke performa pada tiap perubahan (cepat, beban rendah) untuk menangkap skrip rusak dan regresi kasar.
- Uji beban rata-rata, stress, dan spike dijadwalkan (mis. malam hari) atau menjelang rilis di lingkungan khusus; terlalu lama untuk tiap PR. Dokumentasi k6 menganjurkan pola ini dan menambahkan bahwa jadwal tak harus bergantung pada CI saja.
- Thresholds sebagai gerbang pass/fail, tetapi mulai sebagai peringatan lalu disetel, karena hasil performa bisa memberi positif dan negatif palsu.
- Simpan hasil per run untuk tren dan bandingkan dengan baseline; hasil yang berfluktuasi diperlakukan seperti tes flaky ([[Test automation - CI pipeline paralelisasi retry dan pengelolaan uji flaky]]).
- Keputusan rilis tetap di stakeholder ([[CI-CD dan manajemen rilis]] bila relevan; [[QA Lead dan manajemen pengujian]]).

### Anti-pattern
- Memakai rata-rata sebagai satu-satunya angka.
- Menguji di laptop atau lingkungan kecil lalu mengklaim kapasitas produksi.
- Menjalankan beban dari satu mesin kecil yang sendirinya jenuh.
- Tak ada SLO: "pokoknya cepat".
- Closed model untuk layanan publik tanpa menyadari coordinated omission.
- Mengubah banyak hal sekaligus lalu tak tahu penyebab perubahan angka.
- Uji performa sekali di akhir proyek.
- Menembak API pihak ketiga produksi.

### Kapan jangan
- Jangan uji beban sebelum fungsi dasar stabil; mulai dari smoke.
- Jangan uji beban di produksi tanpa rencana, izin, dan jalur batalkan; pakai lingkungan khusus.
- Jangan memasang gerbang keras di CI sebelum baseline stabil dan variasi dipahami.
- Jangan mengejar angka mikro pada layanan yang bukan hambatan; pakai data profil.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| k6: jenis uji smoke, average-load, stress, soak, spike, breakpoint; saran mulai dari smoke dan memadukan jenis | cocok | https://grafana.com/docs/k6/latest/testing-guides/test-types/ |
| k6: executor shared/per-vu iterations, constant/ramping VUs, constant/ramping arrival rate | cocok | https://grafana.com/docs/k6/latest/using-k6/scenarios/executors/ |
| k6: closed model vs open model; arrival-rate executors bersifat open; model tertutup menyembunyikan beban saat sistem lambat (coordinated omission) | cocok | https://grafana.com/docs/k6/latest/using-k6/scenarios/concepts/open-vs-closed/ |
| k6: preAllocatedVUs, maxVUs; VU kurang membuat k6 menambah VU saat berjalan dan dapat memperpendek durasi mencapai laju target | cocok (sebagian; perilaku saat maxVUs tercapai tak dikonfirmasi) | https://grafana.com/docs/k6/latest/using-k6/scenarios/executors/constant-arrival-rate/ |
| k6: thresholds pass/fail, exit code non-nol saat gagal, abortOnFail | cocok | https://grafana.com/docs/k6/latest/using-k6/thresholds/ |
| k6: metrik http_reqs, http_req_duration, http_req_failed, iterations, vus, dropped_iterations | cocok | https://grafana.com/docs/k6/latest/using-k6/metrics/reference/ |
| k6: saturasi generator (CPU sekitar 80 persen atau kurang, memori di bawah sekitar 90 persen tanpa swap, jaringan sekitar 1 Gbit/s) | cocok | https://grafana.com/docs/k6/latest/testing-guides/running-large-tests/ |
| k6: smoke tiap commit, tes besar dijadwalkan, thresholds dengan hati-hati (mulai sebagai peringatan) | cocok | https://grafana.com/docs/k6/latest/testing-guides/automated-performance-testing/ |
| Gatling: injectOpen/injectClosed, profil injeksi; SDK Java dan JavaScript/TypeScript; protokol HTTP, WebSocket, SSE, GraphQL, JMS, MQTT, gRPC | cocok | https://docs.gatling.io/concepts/injection/ ; https://docs.gatling.io/ |
| Locust: skrip Python, UI web dan headless, master dengan banyak worker; wait_time hanya memperlambat dan tak menambah pengguna | cocok | https://docs.locust.io/en/stable/quickstart.html ; https://docs.locust.io/en/stable/writing-a-locustfile.html |
| JMeter: GUI hanya untuk menyusun skrip, CLI untuk beban; hindari View Results Tree saat beban | tak terverifikasi langsung: WebFetch ke jmeter.apache.org gagal (connect ECONNREFUSED, bukan pemblokiran); hanya ringkasan hasil WebSearch yang menunjuk halaman resmi, tidak cukup untuk "cocok" | https://jmeter.apache.org/usermanual/best-practices.html (gagal diambil) |
| Persentil menggantikan rata-rata (ekor lambat), histogram eksponensial, empat sinyal emas (latensi, trafik, galat, saturasi) | cocok | https://sre.google/sre-book/monitoring-distributed-systems/ |
| Hukum Little (L = lambda x W), contoh hitung, istilah scalability, pemodelan beban, baseline, jebakan (data kecil, cache hangat, lingkungan tak setara), analisis hambatan, struktur laporan | praktik umum, bukan klaim sumber | - |

Catatan: dokumentasi dibaca lewat WebFetch pada 2026-11-03 dan diringkas dengan kata sendiri; tidak ada klaim nomor versi. Sintaks contoh k6 ditulis dari pengetahuan umum dan tidak diuji di sini. Ini rujukan metode, bukan jaminan kualitas atau keputusan rilis.
