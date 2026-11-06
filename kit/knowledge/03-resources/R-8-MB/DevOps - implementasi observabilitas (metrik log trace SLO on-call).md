---
node_id: met-devops-observabilitas-implementasi
node_para: resource
title: DevOps - implementasi observabilitas (metrik, log, trace, SLO, on-call)
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-03
summary: Cara membangun observabilitas: instrumentasi terbuka, metrik dan kardinalitas, log terstruktur tanpa PII, trace, SLO dan peringatan burn rate, dasbor, biaya dan retensi, on-call, post-mortem, dan sistem uang.
part_of: [DevOps cloud container dan IaC]
relates: [SRE dan observabilitas (SLI SLO alert postmortem), CI-CD dan manajemen rilis, Backend - konkurensi resiliensi dan transaksi, Kapasitas dan biaya operasi (capacity planning FinOps), BCP dan DR (BIA RTO-RPO strategi latihan), Perbaikan berkelanjutan (PDCA PIR tech debt KPI), Payment - operasi pemantauan insiden uang DR dan pengujian, Backend - keamanan aplikasi dan sistem, Backend - keamanan data - klasifikasi enkripsi kunci dan siklus hidup, DBA - pemantauan alarm dan perencanaan kapasitas, DBA - respons insiden database dan pemulihan, DevOps - platform engineering metrik DORA dan jalur emas, DevOps - Kubernetes objek inti keamanan dan kapan jangan dipakai, DevOps - pelaksanaan CI-CD dan GitOps, DevOps - keamanan cloud dan rantai pasok perangkat lunak, DevOps - keandalan dan DR di cloud]
---
## Inti
- **Kebijakan SRE ada di [[SRE dan observabilitas (SLI SLO alert postmortem)]]**; catatan ini soal cara membangunnya.
- **Instrumentasi sekali dengan standar terbuka**, kirim ke backend mana pun; sinyal dikorelasikan lewat trace id.
- **Metrik untuk tren dan alarm, log untuk detail, trace untuk satu transaksi.** Biaya terbesar biasanya kardinalitas label dan volume log.
- **Peringatan burn rate dua jendela di atas SLO**, bukan ambang CPU. Halaman hanya untuk gejala yang berdampak ke pengguna.
- **Log terstruktur tanpa PII, secret, atau nomor kartu/rekening penuh** (RULES H11); masking di sumber dan diuji otomatis.
- **Untuk sistem uang, "diam" adalah insiden**: transaksi nol pada jam sibuk atau rekonsiliasi yang tidak jalan harus berbunyi.
- **Post-mortem tanpa menyalahkan** dengan aksi berpemilik dan bertenggat; tanpa tindak lanjut, tidak ada post-mortem.

## Detail
### Tiga pilar dan korelasi
| Sinyal | Menjawab | Biaya relatif | Cocok untuk |
|---|---|---|---|
| Metrik | Seberapa banyak, seberapa cepat, seberapa sering gagal | Rendah dan stabil jika label terkendali | Alarm, tren, kapasitas, SLO |
| Log | Apa yang terjadi pada kejadian ini | Naik linear dengan volume | Investigasi, audit, kasus ujung |
| Trace | Ke mana satu permintaan pergi dan di mana waktunya habis | Tergantung pencuplikan | Latensi lintas layanan, ketergantungan tersembunyi |

**Korelasi:** satu id perjalanan permintaan (trace id) dibawa lintas layanan lewat header standar dan ditulis ke setiap baris log. Alur investigasi yang diinginkan: alarm SLO, lalu dasbor, lalu trace yang lambat atau gagal, lalu log dengan trace id yang sama. Untuk operasi bisnis yang melintasi antrean atau jam, tambahkan id bisnis yang tidak sensitif (mis. id transaksi internal, bukan nomor rekening) sebagai atribut.

### Instrumentasi standar terbuka
- OpenTelemetry mendefinisikan sinyal trace, metrik, log, dan baggage (konteks yang dibawa antar sinyal); sinyal events dan profiles masih tahap pengembangan atau usulan.
- **Propagasi konteks** memindahkan trace id dan span id antarlayanan; propagator bawaan memakai header `traceparent` dari W3C Trace Context (versi, trace id 32 heksadesimal, parent id 16 heksadesimal, flag cuplikan). Semua layanan, termasuk gateway dan proxy, harus meneruskan header ini; satu layanan yang memutus rantai memutus trace.
- Model data log OpenTelemetry punya kolom opsional `TraceId` dan `SpanId`, sehingga log dapat ditautkan ke trace.
- Pakai instrumentasi otomatis dahulu untuk kerangka kerja dan klien umum, tambah span manual hanya untuk langkah bisnis penting (mis. panggilan ke bank mitra, posting ledger).
- Jangan memasukkan data sensitif ke atribut span; atribut sering diekspor ke pihak lain dan disimpan lama.
- Pisahkan instrumentasi (di kode, tidak bergantung vendor) dari pengiriman dan penyimpanan (konfigurasi infrastruktur). Itulah yang membuat pergantian backend tidak menyentuh kode aplikasi.

### Metrik
| Praktik | Isi |
|---|---|
| Nama | Awali dengan awalan aplikasi, satu unit per metrik, satuan dasar (detik, byte; rasio 0 sampai 1), penghitung berakhiran `_total` |
| Jenis | Penghitung untuk kejadian kumulatif, gauge untuk nilai sesaat, histogram untuk distribusi latensi; hitung persentil dari histogram, bukan rata-rata |
| Layanan online | Per layanan: jumlah permintaan, galat, latensi, dan opsional permintaan sedang berjalan; ukur di klien dan server |
| Kegagalan | Tiap kegagalan menaikkan penghitung; pasangkan dengan total percobaan agar rasio gagal mudah dihitung |
| Label | Bounded dan bernilai rendah: kode status, jenis operasi, nama layanan |

**Kardinalitas:** setiap kombinasi unik nilai label menjadi satu deret waktu yang memakan memori, CPU, dan disk. Pedoman Prometheus: jaga kardinalitas metrik di bawah sekitar 10 dan batasi metrik yang melebihinya pada segelintir saja; bila bisa tembus 100, kurangi dimensi atau pindahkan analisisnya ke sistem lain. **Jangan pernah memakai id pengguna, email, nomor rekening, id transaksi, atau URL mentah sebagai label.** Bila ragu, mulai tanpa label dan tambah seiring kebutuhan nyata.

Contoh bentuk nama (ilustratif):

```text
layanan_pembayaran_permintaan_total{operasi="transfer",status="gagal"}
layanan_pembayaran_durasi_detik_bucket{operasi="transfer",le="0.5"}
```

### Log terstruktur tanpa PII
Satu baris satu objek, bidang konsisten, tingkat log disiplin, dan id korelasi selalu ada.

```json
{
  "ts": "2026-11-03T08:15:30Z",
  "level": "ERROR",
  "service": "layanan-pembayaran",
  "env": "prod",
  "trace_id": "0af7651916cd43dd8448eb211c80319c",
  "event": "bank_mitra_timeout",
  "txn_ref": "trx-contoh-001",
  "durasi_ms": 5000,
  "rekening": "****1234"
}
```

| Aturan | Alasan |
|---|---|
| Jangan mencatat PII, kredensial, token, nomor kartu atau rekening penuh (RULES H11) | Log tersebar, disalin, dan disimpan lama; satu kebocoran log adalah kebocoran data |
| Masking di sumber (pustaka log atau filter) dan uji dengan pemindaian otomatis pada keluaran log di CI | Masking di akhir pipeline terlambat |
| Catat id internal atau rujukan, bukan data pelanggan | Investigasi tetap bisa mencari ke sistem asal dengan akses terkontrol |
| Tingkat log dipakai benar: ERROR hanya bila ada tindakan | Log berisik mematikan alarm berbasis log |
| Jangan mencatat badan permintaan penuh di produksi | Risiko PII dan biaya |
| Log audit (tindakan sensitif) dipisah, tidak bisa diubah, retensi menurut kebijakan | Selaras [[DevOps - keamanan cloud dan rantai pasok perangkat lunak]] |

Pedoman Prometheus menyarankan tiap pernyataan log penting punya penghitung pasangan, agar frekuensinya bisa dipantau dan dialarm tanpa mencari log.

### Tracing terdistribusi
- Sampling: simpan semua trace berisi galat atau latensi tinggi dan cuplik sebagian trace normal; keputusan setelah trace selesai (tail-based) lebih informatif tetapi memerlukan lebih banyak sumber daya pengumpul. Pilih menurut volume dan anggaran.
- Trace membantu menemukan permintaan beruntun yang tak perlu, ketergantungan lambat, dan retry yang menumpuk; lihat [[Backend - konkurensi resiliensi dan transaksi]] untuk pola yang diperbaiki.
- Layanan asinkron (antrean, job) membawa konteks pada pesan agar trace tetap tersambung; bila tidak mungkin, hubungkan lewat tautan antar-trace dan id bisnis.

### SLI, SLO, dan anggaran galat (implementasi)
Definisi dasar dan tabel anggaran ada di [[SRE dan observabilitas (SLI SLO alert postmortem)]]. Hal yang ditambahkan di sini:
- SLI dipilih dari yang dipedulikan pengguna, bukan dari yang mudah diukur; segelintir indikator representatif per layanan. Ukur di sisi klien atau tepi bila server bisa luput dari masalah yang dirasakan pengguna.
- **Pakai persentil, bukan rata-rata** untuk latensi; rata-rata menyembunyikan ekor yang lambat. Semua sistem juga perlu indikator kebenaran (correctness), bukan hanya ketersediaan dan kecepatan.
- Tidak mengejar 100%: anggaran galat adalah ruang untuk perubahan dan dipakai untuk keputusan rilis.
- SLI diturunkan dari metrik yang ada: rasio permintaan baik terhadap total pada jendela waktu. Contoh bentuknya (ilustratif, sintaks PromQL):

```text
1 - (
  sum(rate(layanan_pembayaran_permintaan_total{status="sukses"}[30d]))
  /
  sum(rate(layanan_pembayaran_permintaan_total[30d]))
)
```

- Simpan definisi SLO sebagai kode (berkas di repositori, ditinjau seperti kode) bersama aturan alarmnya, sehingga perubahan SLO punya jejak ([[DevOps - pelaksanaan CI-CD dan GitOps]]).

### Peringatan berbasis SLO (burn rate)
Burn rate 1 berarti anggaran habis tepat di akhir jendela SLO. Satu ambang pada satu jendela punya dua kelemahan: lonjakan besar yang singkat bisa lolos, dan alarm tetap berbunyi lama setelah galat berhenti. Solusinya **multijendela, multi-burn-rate**: alarm menyala hanya bila jendela panjang (anggaran memang terbakar) dan jendela pendek (sekitar seperduabelas jendela panjang; galat masih terjadi) sama-sama melewati ambang.

Titik awal yang dipublikasikan Google SRE Workbook untuk SLO 99,9%:

| Tingkat | Anggaran terbakar | Jendela panjang | Jendela pendek | Burn rate |
|---|---|---|---|---|
| Halaman | 2% | 1 jam | 5 menit | 14,4 |
| Halaman | 5% | 6 jam | 30 menit | 6 |
| Tiket | 10% | 3 hari | 6 jam | 1 |

Angka itu titik awal, bukan hukum: sesuaikan dengan lalu lintas dasar dan jadwal on-call; layanan bervolume rendah perlu pendekatan lain (jendela lebih panjang atau menggabungkan sinyal). Beberapa alarm dapat menyala untuk insiden yang sama, jadi siapkan penekanan (inhibisi) agar on-call tidak dibanjiri.

Contoh bentuk aturan (ilustratif; SLO 99,9% berarti galat yang diizinkan 0,001):

```text
(rasio_galat[1h] > 14.4 * 0.001) and (rasio_galat[5m] > 14.4 * 0.001)
```

Prinsip tambahan dari panduan alarm Prometheus: **alarm pada gejala, setinggi mungkin di tumpukan layanan**, halaman untuk galat yang terlihat pengguna dan bukan setiap kegagalan hilir, dan hindari halaman yang tak menyisakan apa pun untuk dikerjakan. Penyebab (CPU, disk) cukup di dasbor, kecuali pasti berujung dampak (mis. disk hampir penuh pada database; lihat [[DBA - pemantauan alarm dan perencanaan kapasitas]]).

Alarm sinyal diam (heartbeat, "tidak ada data") dibahas di [[SRE dan observabilitas (SLI SLO alert postmortem)]]; di platform, pastikan pipeline alarm sendiri dipantau dan ada kanal pemberitahuan cadangan yang tidak bergantung pada penyedia yang sama dengan sistem yang dipantau.

### Dasbor yang berguna
| Tingkat | Isi | Pembaca |
|---|---|---|
| Ringkasan layanan | SLI terhadap SLO, anggaran tersisa, burn rate, status alarm | Semua, termasuk non-teknis |
| Diagnosis layanan | Permintaan, galat, latensi persentil, saturasi, ketergantungan hulu dan hilir, rilis terakhir ditandai di grafik | On-call |
| Platform | Klaster, node, antrean, kuota, sertifikat kedaluwarsa | Tim platform |
| Bisnis uang | Rasio sukses per jenis transaksi, antrean menunggu, selisih rekonsiliasi | Operasi dan keuangan |

Aturan: tiap alarm tertaut ke dasbor dan runbook; dasbor menjawab satu pertanyaan, bukan memuat semua grafik; tandai rilis dan perubahan konfigurasi agar korelasi perubahan terlihat; hindari grafik yang tak pernah dilihat siapa pun (hapus).

### Kardinalitas, biaya, rotasi, dan retensi
| Pengungkit | Praktik |
|---|---|
| Kardinalitas metrik | Tinjau deret waktu teratas; tolak label tak terbatas di tinjauan kode; pasang batas di pengumpul |
| Volume log | Tingkat log produksi INFO ke atas; sampling untuk kejadian berulang; jangan debug permanen |
| Trace | Sampling berbasis galat dan latensi |
| Retensi berjenjang | Panas (cari cepat, singkat), hangat, arsip murah; metrik beresolusi tinggi disusutkan (downsample) untuk riwayat panjang |
| Rotasi dan arsip log | Rotasi berdasar ukuran atau waktu, kompresi, dan unggah ke penyimpanan objek; pastikan rotasi tidak memenuhi disk node |
| Biaya | Atribusi biaya observabilitas per tim; tinjau bulanan bersama [[Kapasitas dan biaya operasi (capacity planning FinOps)]] |

Retensi log audit dan log transaksi mengikuti kebijakan dan regulasi yang berlaku; angkanya ditetapkan pemilik kepatuhan, bukan di catatan ini.

### On-call dan manajemen insiden secara praktis
- **Rotasi:** primer dan sekunder, serah terima tertulis, batas beban, kompensasi jelas; runbook per alarm diuji orang yang bukan penulisnya.
- **Deklarasikan insiden lebih awal dan sering;** kriteria ditetapkan di muka dari insiden lampau. Deklarasi dini mempercepat penentuan penyebab dan melibatkan tim terkait lebih cepat.
- **Peran:** komandan insiden (koordinasi, komunikasi, kendali; secara default memegang semua peran yang belum didelegasikan), pimpinan operasi (menerapkan mitigasi), pimpinan komunikasi (pembaruan berkala ke responden dan pemangku kepentingan). Pada insiden panjang, gilir peran supaya responden beristirahat.
- **Mitigasi dulu, akar masalah belakangan:** rollback, matikan fitur, alihkan lalu lintas; lihat [[CI-CD dan manajemen rilis]] dan [[DevOps - keandalan dan DR di cloud]].
- **Satu kanal, satu catatan waktu, satu halaman status;** pembaruan teratur dengan status, dampak, tindakan, dan perkiraan pembaruan berikutnya. Pola untuk database: [[DBA - respons insiden database dan pemulihan]].
- **Latihan:** peran-bermain skenario kecil, menangani masalah kecil dengan prosedur insiden penuh, dan latihan pemulihan bencana terkendali, dengan laporan dan perbaikan.
- Kesehatan tim: jumlah halaman per giliran, halaman di luar jam kerja, dan proporsi alarm yang tak berujung tindakan dilacak sebagai metrik; angka buruk berarti perbaiki alarm atau sistemnya.

### Post-mortem tanpa menyalahkan
| Unsur | Isi |
|---|---|
| Bahasa | Netral dan faktual; "sistem mengizinkan", bukan "si A lalai"; tanpa sindiran |
| Isi | Ringkasan, dampak terukur (angka, dengan tautan data), kronologi, pemicu dan akar masalah, yang berjalan baik dan buruk, aksi |
| Aksi | Satu pemilik per aksi, ada pelacak, prioritas, dan kondisi akhir yang terukur; ada aksi pencegahan, bukan hanya mitigasi; hindari kata kabur seperti "tingkatkan" |
| Waktu | Ditulis segera selagi ingatan segar; terbit dalam hitungan hari |
| Peserta | Semua yang terlibat ikut menulis dan meninjau; pimpinan memberi teladan tidak menyalahkan |
| Berbagi | Dibagikan luas; aksi masuk register di [[Perbaikan berkelanjutan (PDCA PIR tech debt KPI)]] |

### Observabilitas untuk sistem uang
Sinyal bisnis sama pentingnya dengan sinyal teknis; rincian operasi pembayaran ada di [[Payment - operasi pemantauan insiden uang DR dan pengujian]].
| Kebutuhan | Cara |
|---|---|
| Rasio sukses per jalur dan jenis transaksi | SLI per jalur (bank mitra, kanal, jenis); jangan dirata-ratakan lintas jalur |
| Transaksi menggantung | Metrik umur transaksi berstatus antara (pending); alarm bila melewati batas |
| Konsistensi ledger | Metrik selisih rekonsiliasi dan job rekonsiliasi dengan heartbeat |
| Jejak per transaksi | Id transaksi internal di log dan atribut trace (bukan data pelanggan); jejak audit terpisah dan tak bisa diubah |
| Ketergantungan eksternal | Latensi dan galat per mitra diukur di sisi kita; alarm terpisah untuk kegagalan mitra |
| Idempotensi dan retry | Hitung retry dan duplikat; lonjakan retry adalah gejala awal masalah hilir |
| Uji alarm | Latih alarm pada lingkungan uji dan lewat game day ([[DevOps - keandalan dan DR di cloud]]) |

### Anti-pattern
- Label berkardinalitas tinggi (id pengguna, id transaksi, URL mentah) pada metrik.
- Alarm per penyebab (CPU 80%) tanpa dampak, sehingga on-call mengabaikan semuanya.
- Log tidak terstruktur dan tanpa id korelasi; PII di log "sementara untuk debug".
- Dasbor penuh grafik tanpa pertanyaan yang dijawab.
- SLO untuk setiap metrik, atau SLO tanpa konsekuensi pada keputusan rilis.
- Satu layanan memutus penerusan header trace.
- Observabilitas yang bergantung pada penyedia yang sama dengan sistem yang diamati tanpa kanal cadangan.
- Post-mortem berisi nama orang dan aksi tanpa pemilik.

### Kapan jangan
- Jangan menambah trace penuh pada layanan batch sederhana bila log dan heartbeat cukup.
- Jangan memasang burn rate multijendela untuk layanan berlalu lintas sangat rendah tanpa menyesuaikan jendela; alarm akan berisik atau buta.
- Jangan mengumpulkan semua log tingkat debug di produksi demi "siapa tahu perlu".

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| OpenTelemetry mendukung sinyal trace, metrik, log, baggage; events dan profiles masih dikembangkan atau diusulkan | cocok | https://opentelemetry.io/docs/concepts/signals/ (diakses 2026-11-03) |
| Propagasi konteks membawa trace id dan span id antarlayanan; propagator bawaan memakai header W3C Trace Context | cocok | https://opentelemetry.io/docs/concepts/context-propagation/ (diakses 2026-11-03) |
| Format `traceparent`: versi, trace-id 32 heksa, parent-id 16 heksa, trace-flags dengan bit cuplikan; W3C Recommendation | cocok | https://www.w3.org/TR/trace-context/ (diakses 2026-11-03) |
| Model data log OpenTelemetry punya kolom opsional TraceId dan SpanId | cocok | https://opentelemetry.io/docs/specs/otel/logs/data-model/ (diakses 2026-11-03) |
| Kardinalitas label: tiap kombinasi unik membuat deret waktu baru; jangan pakai id pengguna atau email; pedoman kardinalitas di bawah sekitar 10; mulai tanpa label | cocok | https://prometheus.io/docs/practices/naming/ ; https://prometheus.io/docs/practices/instrumentation/ (diakses 2026-11-03) |
| Penamaan metrik: satu unit, satuan dasar, rasio 0 sampai 1, akhiran `_total` untuk penghitung | cocok | https://prometheus.io/docs/practices/naming/ (diakses 2026-11-03) |
| Instrumentasi layanan online (permintaan, galat, latensi, sisi klien dan server), penghitung kegagalan berpasangan dengan total percobaan, penghitung pasangan untuk log | cocok | https://prometheus.io/docs/practices/instrumentation/ (diakses 2026-11-03) |
| Alarm pada gejala, setinggi mungkin di tumpukan; halaman harus punya tindakan; konsol membantu diagnosis | cocok | https://prometheus.io/docs/practices/alerting/ (diakses 2026-11-03) |
| Burn rate; alarm multijendela multi-burn-rate; jendela pendek sekitar 1/12 jendela panjang; tabel 14,4 (1 jam, 5 menit), 6 (6 jam, 30 menit), 1 (3 hari, 6 jam) untuk SLO 99,9% sebagai titik awal; perlu penekanan alarm ganda | cocok | https://sre.google/workbook/alerting-on-slos/ (diakses 2026-11-03) |
| Definisi SLI, SLO, SLA; pilih SLI dari kepentingan pengguna; persentil lebih baik dari rata-rata; tidak mengejar 100% dan memakai anggaran galat; ukur di sisi klien bila perlu; semua sistem melacak kebenaran | cocok | https://sre.google/sre-book/service-level-objectives/ (diakses 2026-11-03) |
| Praktik post-mortem tanpa menyalahkan: bahasa netral, dampak terukur, aksi dengan satu pemilik dan kondisi akhir terukur, tepat waktu, dibagikan luas, tanpa tindak lanjut sama dengan tidak ada | cocok | https://sre.google/workbook/postmortem-culture/ (diakses 2026-11-03) |
| Peran respons insiden (komandan, pimpinan operasi, pimpinan komunikasi), deklarasi dini, rotasi peran pada insiden panjang, latihan | cocok | https://sre.google/workbook/incident-response/ (diakses 2026-11-03) |
| Jenis metrik (penghitung, gauge, histogram) dan persentil dari histogram, instrumentasi vendor-netral lewat standar terbuka, sampling berbasis galat atau tail-based, dasbor satu pertanyaan, retensi berjenjang, rotasi log, kesehatan on-call, tabel observabilitas sistem uang | praktik umum, bukan klaim sumber | - |

Catatan ini adalah rujukan metode, bukan nasihat hukum, pernyataan kepatuhan, atau keputusan rilis.
