---
node_id: met-itcomp-program-kepatuhan
node_para: resource
title: IT compliance - program kepatuhan TI
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-05
summary: Merancang program kepatuhan TI: peran lini kedua, piagam, rantai kewajiban-kebijakan-kontrol-bukti, risiko kepatuhan, pemantauan, pelaporan, pelanggaran, ukuran sukses, dan beda dengan audit dan QA.
part_of: [IT compliance]
relates: [IT audit, Audit TI - kerangka standar independensi dan kriteria, Audit TI - temuan peringkat risiko laporan dan tindak lanjut, IT compliance - register kewajiban dan perubahan regulasi, IT compliance - kerangka kontrol terpadu dan pemetaan, IT compliance - kebijakan dan prosedur, Bukti kepatuhan kesiapan audit dan continuous compliance, Penunjuk - pemeriksaan laporan berkala dan komunikasi dengan regulator, Manajemen risiko berbasis ISO 31000, Tata kelola risiko data dan privasi, QA Lead dan manajemen pengujian, Checklist kepatuhan perancangan sistem baru]
---
## Inti
- **Kepatuhan adalah lini kedua**: keahlian, pemantauan, tantangan. **Pemilik kontrol lini pertama tetap bertanggung jawab**.
- **Rantai kerja: kewajiban, kebijakan, kontrol, bukti** ([[IT compliance - register kewajiban dan perubahan regulasi]], [[IT compliance - kebijakan dan prosedur]], [[IT compliance - kerangka kontrol terpadu dan pemetaan]]).
- **Program digerakkan risiko**: penilaian risiko menentukan apa yang sering dipantau dan diuji.
- **Status "patuh" atau "tidak patuh" milik pejabat kepatuhan dan hukum**; program hanya memberi data dan rekomendasi.
- **Kepatuhan, audit, QA, dan lini pertama berbeda**; campur aduk membuat pengujian tak dipegang siapa pun.
- **Ukuran sukses**: kewajiban terpetakan, kontrol teruji, temuan ditutup tepat waktu, bukan nol temuan.
- ISO 37301 pembanding bentuk program; sukarela dan **tidak memberi perlindungan mutlak**.

## Detail
### Peran: tiga lini dan tetangganya
Istilah "lini" di model IIA adalah pembeda peran, bukan struktur organisasi; peran lini pertama dan kedua boleh digabung atau dipisah. Lini kedua adalah bagian tanggung jawab manajemen dan tidak pernah sepenuhnya independen dari manajemen.

| Peran | Pertanyaan utamanya | Contoh di TI fintech | Independen? |
|---|---|---|---|
| Pemilik kontrol (lini 1) | "Apakah kontrol saya berjalan dan ada buktinya?" | Tim infrastruktur menjalankan tinjauan hak akses | Tidak |
| Kepatuhan (lini 2) | "Apakah kewajiban terpetakan, kontrol memadai dan diuji, dan celahnya diketahui?" | Menguji sampel tinjauan akses, melapor ke komite | Tidak sepenuhnya: bagian dari manajemen, walau bisa punya jalur lapor langsung ke komite |
| Pejabat hukum | "Apa tafsir kewajiban dan apa konsekuensinya?" | Tafsir benturan antar-regulasi | - |
| Audit internal (lini 3, [[IT audit]]) | "Apakah tata kelola, risiko, dan kontrol memadai dan efektif, menurut opini independen?" | Audit TI berbasis risiko, lapor ke badan tata kelola | Ya |
| QA ([[QA Lead dan manajemen pengujian]]) | "Apakah produk memenuhi persyaratan mutu?" | Uji fungsi dan regresi rilis | Bergantung penugasan |
| Keamanan informasi | "Apakah kontrol keamanan terpasang dan efektif?" | Operasi SOC, pengelolaan kerentanan | Biasanya lini 1 atau 2 |

Catatan penting dari model IIA: bila audit internal ikut mengambil keputusan kepatuhan, independensinya atas bidang itu hilang dan jaminan independen harus datang dari pihak ketiga. Pisahkan kepala audit dari kewenangan memutus kepatuhan.

### Piagam dan kewenangan
Piagam fungsi kepatuhan sebaiknya memuat:
| Bagian | Isi minimal |
|---|---|
| Mandat dan cakupan | Domain kepatuhan TI (keamanan, privasi, pihak ketiga, pelaporan) dan batasnya |
| Kewenangan | Akses ke data, sistem, dan orang; hak meminta bukti; hak menguji kontrol |
| Jalur pelaporan | Atasan administratif dan jalur langsung ke komite atau badan tata kelola; IIA mencatat organisasi dan regulator dapat mewajibkan jalur langsung untuk pejabat kepatuhan |
| Pembagian peran | Apa yang dimiliki lini 1, lini 2, hukum, audit |
| Eskalasi | Kapan temuan naik ke direksi atau komite |
| Peninjauan | Piagam ditinjau berkala dan saat struktur berubah |

### Dari kewajiban sampai bukti
| Artefak | Pertanyaan kunci | Pemilik umum | Tempat |
|---|---|---|---|
| Kewajiban | Apa yang diwajibkan, oleh siapa, kepada siapa? | Kepatuhan dan hukum | Register ([[IT compliance - register kewajiban dan perubahan regulasi]]) |
| Kebijakan, standar, prosedur | Bagaimana organisasi menjawabnya? | Pemilik proses | [[IT compliance - kebijakan dan prosedur]] |
| Kontrol | Mekanisme apa yang menjamin dijalankan, oleh siapa, seberapa sering? | Pemilik kontrol | [[IT compliance - kerangka kontrol terpadu dan pemetaan]] |
| Bukti | Apa yang menunjukkan kontrol berjalan? | Pemilik kontrol; kepatuhan mengujinya | [[Bukti kepatuhan kesiapan audit dan continuous compliance]] |

Pemeriksaan sederhana: ambil satu kewajiban acak dan telusuri maju sampai bukti terbaru; lalu ambil satu bukti dan telusuri mundur sampai kewajiban. Putus di mana pun berarti celah.

### Penilaian risiko kepatuhan
Risiko kepatuhan: kemungkinan gagal memenuhi kewajiban beserta dampaknya. Faktor yang biasa dinilai (skala dan bobot ditetapkan organisasi, selaras [[Manajemen risiko berbasis ISO 31000]]):
| Faktor | Pertanyaan |
|---|---|
| Dampak | Pembatasan izin atau kegiatan, sanksi, kerugian nasabah, reputasi, biaya perbaikan |
| Kemungkinan | Seberapa sering kewajiban bisa terlewat; kompleksitas dan tenggat |
| Kekuatan kontrol | Otomatis atau manual, preventif atau detektif, hasil uji terakhir |
| Riwayat | Temuan sebelumnya, insiden, catatan pemeriksaan |
| Perubahan | Regulasi, produk, vendor, sistem yang baru atau berubah |
| Ketergantungan pihak ketiga | Kewajiban yang dijalankan vendor ([[Manajemen risiko pihak ketiga dan alih daya TI]]) |

Hasil: peringkat inheren dan residual per kewajiban atau kelompok kontrol, yang memandu rencana pemantauan. Penilaian diulang saat ada perubahan material, minimal berkala.

### Rencana pemantauan dan pengujian
| Tingkat risiko | Pemantauan | Pengujian oleh kepatuhan |
|---|---|---|
| Tinggi | Indikator berkelanjutan atau bulanan, notifikasi otomatis bila memungkinkan | Kuartalan atau lebih sering, sampel lebih besar |
| Sedang | Indikator kuartalan | Semesteran |
| Rendah | Tinjauan tahunan | Siklus beberapa tahun atau tematik |

Angka frekuensi di atas contoh; tetapkan sendiri dan catat alasannya. Jenis aktivitas: pemantauan indikator, pengujian desain dan operasi kontrol, tinjauan tematik lintas proses, dan pemeriksaan pasca-perubahan. Hasil uji dicatat dengan sampel, hasil, dan kesimpulan yang bisa ditelusuri; sampling dan bukti yang lebih ketat dibahas di [[Audit TI - kerangka standar independensi dan kriteria]] untuk perspektif audit, sebagai pembanding, bukan pengganti.

### Pelaporan
| Audiens | Isi | Ritme |
|---|---|---|
| Pemilik kontrol | Hasil uji, tindakan korektif, tenggat | Per pengujian |
| Manajemen TI dan bisnis | Peta kewajiban lawan kontrol, celah, pengecualian aktif, perubahan regulasi mendatang | Bulanan |
| Komite risiko atau kepatuhan, direksi | Peringkat risiko, tren temuan, pelanggaran material, kesiapan pemeriksaan | Kuartalan |
| Regulator | Laporan wajib dan komunikasi | Sesuai keputusan pejabat kepatuhan dan hukum dan kalender kewajiban ([[Checklist kepatuhan perancangan sistem baru]]) |

Pelaporan menyebut fakta, ukuran, dan rekomendasi; kata "patuh" muncul hanya bila ditetapkan pejabat yang berwenang.

### Pelatihan dan kesadaran
Pelatihan berbasis peran (pengembang, operasi, dukungan nasabah, manajemen), bukan satu video untuk semua. Ukur perubahan perilaku (laporan insiden, hasil simulasi), bukan hanya kehadiran. Komunikasikan kebijakan kepada personel dan mitra bisnis, tidak berhenti pada penerbitan ([[IT compliance - kebijakan dan prosedur]]).

### Pelanggaran dan pengecualian
| Langkah | Isi | Pemilik |
|---|---|---|
| Deteksi | Dari pemantauan, laporan karyawan, insiden, audit, regulator | Semua |
| Catat | Satu register isu: apa, di mana, kapan, kewajiban terkait | Kepatuhan |
| Triase | Dampak sementara, penahanan segera | Pemilik kontrol dan kepatuhan |
| Putuskan status | Apakah ini ketidakpatuhan, dan apakah perlu dilaporkan ke regulator | **Pejabat kepatuhan dan hukum** |
| Akar masalah | Mengapa kontrol gagal | Pemilik kontrol |
| Tindakan korektif | Rencana, pemilik, tenggat, verifikasi penutupan | Pemilik kontrol; kepatuhan memverifikasi |
| Pembelajaran | Perbarui kontrol, pelatihan, register | Kepatuhan |

Tenggat dan kewajiban lapor ke regulator dibaca dari catatan regulasi `verified`, bukan dari ingatan. Pengecualian terhadap kebijakan diatur di [[IT compliance - kebijakan dan prosedur]]: berbatas waktu, ada kontrol kompensasi, dan tercatat.

### Ukuran keberhasilan program
| Ukuran | Jenis | Catatan |
|---|---|---|
| Persentase kewajiban terpetakan ke kontrol dan pemilik | Cakupan | Target 100% pada kewajiban berperingkat tinggi dulu |
| Persentase kontrol berisiko tinggi teruji dalam siklus | Aktivitas | |
| Umur rata-rata temuan terbuka dan temuan lewat tenggat | Hasil | Tren, bukan satu angka |
| Pengecualian aktif dan yang kedaluwarsa | Hasil | Nol kedaluwarsa tanpa keputusan |
| Waktu dari terbitnya regulasi sampai analisis dampak | Kelincahan | [[IT compliance - register kewajiban dan perubahan regulasi]] |
| Hasil pemeriksaan eksternal (tren temuan) | Hasil | Jangan dijadikan satu-satunya ukuran |
| Kelengkapan bukti saat diminta | Kesiapan | [[Bukti kepatuhan kesiapan audit dan continuous compliance]] |

Ukuran yang hanya menghitung jumlah pelatihan atau dokumen mendorong perilaku menyiasati. Tinjau ukuran tiap tahun.

### Kepatuhan lawan audit lawan QA
| Aspek | Kepatuhan (lini 2) | Audit TI (lini 3) | QA |
|---|---|---|---|
| Tujuan | Memastikan kewajiban terpetakan dan kontrol memadai; memantau dan memberi saran | Opini independen atas tata kelola, risiko, kontrol | Memastikan produk memenuhi persyaratan |
| Independensi | Bagian dari manajemen | Dari manajemen; lapor ke badan tata kelola | Dalam proyek |
| Waktu | Berkelanjutan | Berdasarkan rencana audit | Siklus pengembangan dan rilis |
| Hasil | Pemantauan, saran, laporan, rekomendasi status | Opini dan temuan audit ([[Audit TI - temuan peringkat risiko laporan dan tindak lanjut]]) | Laporan uji, status rilis |
| Menentukan status patuh | Mengusulkan; pejabat kepatuhan dan hukum menetapkan | Tidak (memberi opini) | Tidak |

### Pembanding: elemen ISO 37301
ISO 37301 meminta antara lain: kewajiban kepatuhan dan risiko diidentifikasi, kepemimpinan berkomitmen, kebijakan dikomunikasikan, tujuan dan wewenang ditetapkan, pelatihan dan komunikasi, penilaian risiko berkala, pelaporan dan pemantauan, evaluasi kinerja sistem, serta tindakan korektif dan peninjauan manajemen. Pakai sebagai daftar pembanding bentuk program, bukan pemicu sertifikasi.

### Templat: pertanyaan awal membangun program
1. Siapa pejabat kepatuhan dan hukum yang berwenang menetapkan status? Ke mana mereka melapor?
2. Apakah piagam tertulis dan disetujui? Apakah ada jalur langsung ke komite?
3. Di mana register kewajiban dan siapa pemiliknya?
4. Kewajiban peringkat tinggi mana yang belum punya kontrol dan pemilik?
5. Kapan terakhir kontrol berisiko tinggi diuji, oleh siapa, dengan bukti apa?
6. Bagaimana pengecualian dan pelanggaran dicatat dan dipantau?
7. Apa yang dilaporkan ke komite dan berapa lama sejak peristiwa sampai laporan?

### Anti-pattern
Kepatuhan menguji kontrolnya sendiri tanpa pemilik terpisah; pejabat kepatuhan merangkap kepala audit; program berupa checklist tahunan menjelang pemeriksaan; semua kewajiban diperlakukan sama; laporan hanya menyebut "hijau"; kepatuhan menjadi tim yang menulis semua kebijakan tanpa pemilik proses; pelanggaran disembunyikan demi angka bagus; satu skor kepatuhan tunggal tanpa dasar.

### Kapan jangan
Jangan membangun program berat bila kewajibannya masih belum terpetakan: mulai dari register dan beberapa kontrol berisiko tertinggi. Jangan memutuskan status patuh dari alat otomatis atau dari catatan ini. Jangan menjadikan program kepatuhan pengganti audit independen.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| "Lini" adalah pembeda peran, bukan struktur; peran lini 1 dan 2 boleh digabung atau dipisah; tanggung jawab mengelola risiko tetap di lini 1 | cocok untuk versi 2020; versi itu kini digantikan pernyataan posisi IIA Juli 2026, belum dicek ke versi baru | https://www.theiia.org/globalassets/documents/resources/the-iias-three-lines-model-an-update-of-the-three-lines-of-defense-july-2020/three-lines-model-updated-english.pdf |
| Lini 2: keahlian, dukungan, pemantauan, dan tantangan; mencakup kepatuhan terhadap hukum dan regulasi; bagian dari manajemen dan tidak pernah sepenuhnya independen | cocok | sumber yang sama |
| Organisasi dan regulator dapat mewajibkan pimpinan lini 2 (mis. pejabat kepatuhan) punya jalur lapor langsung ke badan tata kelola; sesuai model | cocok | sumber yang sama |
| Jika audit internal memikul keputusan kepatuhan, independensinya di bidang itu hilang dan jaminan independen perlu pihak ketiga | cocok | sumber yang sama |
| Audit internal: independen dari manajemen, akuntabel ke badan tata kelola, memberi asurans dan saran | cocok | sumber yang sama |
| ISO 37301: elemen yang diminta (kewajiban dan risiko, kebijakan, pelatihan, pemantauan, evaluasi, tindakan korektif); sukarela; tidak memberi perlindungan mutlak dari tuntutan | cocok | https://committee.iso.org/files/live/sites/tc309/files/FAQ%2037301/ISO%2037301%20FAQs,%20May%202022.pdf |

Saran praktik (skala risiko, frekuensi, ukuran keberhasilan, templat) adalah rekomendasi, bukan klaim sumber. Dibaca 2026-11-03.

## Verifikasi (2026-11-05)
Nama, tahun, dan status standar yang dikutip dicek ke sumber resmi atau katalog. Isi praktik umum dalam catatan ditulis dari praktik umum, bukan dikutip dari standar.
- ISO 31000:2018: https://scc-ccn.ca/standardsdb/standards/8164398
- ISO 37301:2021: https://committee.iso.org/sites/tc309/home/projects/published/iso-37301-compliance-management.html
