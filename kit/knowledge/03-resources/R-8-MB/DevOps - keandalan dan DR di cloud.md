---
node_id: met-devops-keandalan-dr-cloud
node_para: resource
title: DevOps - keandalan dan DR di cloud
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-03
summary: Membangun keandalan dan DR di cloud: multi-AZ dan multi-wilayah, empat tingkat strategi DR, desain stateless, kuota, backup lintas akun, ketergantungan bersama, game day, chaos terkendali, runbook, komunikasi.
part_of: [DevOps cloud container dan IaC]
relates: [Metode high availability dan scaling, IT compliance, Perbaikan berkelanjutan (PDCA PIR tech debt KPI), BCP dan DR (BIA RTO-RPO strategi latihan), Kapasitas dan biaya operasi (capacity planning FinOps), SRE dan observabilitas (SLI SLO alert postmortem), DBA - backup restore PITR dan uji pemulihan, DBA - replikasi high availability dan failover, DBA - respons insiden database dan pemulihan, Test automation - uji non-fungsional otomatis selain performa, Test automation - uji performa dan beban, Payment - operasi pemantauan insiden uang DR dan pengujian, Backend - konkurensi resiliensi dan transaksi, DevOps - Infrastructure as Code state modul dan drift, DevOps - Kubernetes objek inti keamanan dan kapan jangan dipakai, DevOps - fondasi cloud landing zone IAM jaringan dan biaya, DevOps - implementasi observabilitas (metrik log trace SLO on-call), DevOps - keamanan cloud dan rantai pasok perangkat lunak]
---
## Inti
- **Strategi (BIA, RTO, RPO, HA, DR) di [[BCP dan DR (BIA RTO-RPO strategi latihan)]] dan [[Metode high availability dan scaling]]**; angka RTO dan RPO dari bisnis.
- **Multi-AZ menahan hilangnya satu lokasi fisik**; multi-wilayah menahan hilangnya satu wilayah.
- **Empat tingkat DR**: backup dan restore, pilot light, warm standby, active-active; pilih yang termurah yang memenuhi RTO dan RPO.
- **Pulih lewat jalur data plane yang sudah disiapkan**, bukan operasi control plane saat bencana.
- **Replikasi bukan backup**: data rusak ikut tereplikasi; backup titik waktu, lintas akun, dan immutable melindungi dari kesalahan dan ransomware.
- **Yang belum diuji adalah asumsi**: failover, restore, dan runbook dibuktikan lewat game day berkala.
- **Ketergantungan bersama** (DNS, identitas, pipeline) sering jadi titik gagal tunggal; uji tanpa mereka.

## Detail
### Multi-AZ dan multi-wilayah
| Aspek | Multi-AZ (satu wilayah) | Multi-wilayah |
|---|---|---|
| Melindungi dari | Gagal komponen, rak, atau satu zona | Gagal wilayah, bencana regional, gangguan layanan regional penyedia |
| Latensi replikasi | Rendah; sinkron umumnya layak | Lebih tinggi; sinkron mahal pada latensi, asinkron berarti RPO lebih dari nol |
| Kompleksitas | Rendah; sering bawaan layanan terkelola | Tinggi: data, konfigurasi, kuota, identitas, rilis ke banyak tempat |
| Biaya | Tambah kapasitas cadangan sebagian | Kapasitas, data keluar antarwilayah, operasi ganda |
| Cocok untuk | Hampir semua layanan produksi sebagai dasar | Layanan tier 1 dengan RTO ketat atau tuntutan regulasi yang mensyaratkannya |

Aturan praktis:
- Sebar minimal tiga zona bila layanan harus tetap utuh saat satu zona hilang; dengan tiga zona, kehilangan satu zona memotong sepertiga kapasitas, jadi **siapkan kapasitas awal yang cukup** supaya sisa zona tidak kelebihan beban (pra-penyediaan), alih-alih menunggu penskalaan otomatis.
- Dengan dua zona, sisa zona harus mampu memikul seluruh beban; artinya kapasitas cadangan sekitar 100%.
- Uji bahwa penyeimbang beban benar-benar menyingkirkan zona sakit dan bahwa pemeriksaan kesehatan tidak terlalu rewel (menyebabkan flapping) atau terlalu longgar.
- Kebutuhan multi-wilayah dituliskan sebagai keputusan arsitektur (ADR) dengan biaya dan risiko residual; jangan diambil "sekadar aman".

### Tingkat strategi DR
| Strategi | Apa yang ada di wilayah cadangan | Pulih dengan | Biaya relatif | Perlu desain khusus |
|---|---|---|---|---|
| Backup dan restore | Hanya backup data, kode, dan konfigurasi | Membangun ulang infrastruktur dari IaC lalu restore data | Terendah | IaC lengkap, uji restore, RTO sering jam sampai hari |
| Pilot light | Data direplikasi dan inti infrastruktur aktif; server aplikasi "mati" | Menyalakan dan menaikkan skala komponen aplikasi | Rendah | Deploy ke dua wilayah terotomasi; ada langkah "nyalakan" |
| Warm standby | Salinan fungsional berskala kecil sudah berjalan | Menaikkan skala; sudah bisa melayani lalu lintas terbatas | Menengah | Uji lalu lintas ke standby; kuota cukup |
| Active-active | Beberapa wilayah melayani lalu lintas sekaligus | Tidak ada failover; lalu lintas dialihkan dari wilayah yang gagal | Tertinggi | Strategi konsistensi tulis lintas wilayah |

Pembeda pilot light dan warm standby: pilot light tidak dapat memproses permintaan sebelum ada tindakan tambahan, sedangkan warm standby sudah bisa menangani lalu lintas (berkapasitas terbatas) segera. Varian "hot standby" menyediakan kapasitas penuh di wilayah cadangan tetapi lalu lintas hanya ke satu wilayah.

**Trade-off biaya terhadap RPO dan RTO:**
- RPO mendekati nol menuntut replikasi sinkron (atau hampir sinkron), dengan harga latensi tulis dan kompleksitas; replikasi asinkron lintas wilayah berarti ada jendela data yang bisa hilang, yang harus diukur (lag replikasi) dan dibandingkan dengan RPO.
- RTO pendek menuntut komponen sudah berjalan dan jalur failover terotomasi; setiap tingkat ke atas menambah biaya tetap walau tidak ada bencana.
- **Bencana data (korupsi, penghapusan, ransomware) selalu menghasilkan RPO lebih dari nol dan waktu pulih lebih dari nol, bahkan pada active-active**, karena titik pulih adalah sebelum kerusakan diketahui. Jadi backup titik waktu tetap wajib di semua tingkat.
- Pilih per tier layanan ([[BCP dan DR (BIA RTO-RPO strategi latihan)]]); hanya sebagian kecil layanan yang layak active-active. Anti-pattern: menyamaratakan satu tingkat DR untuk semua layanan.

Untuk platform pembayaran dan perbankan, kaitan dengan ledger dan konsistensi saldo setelah failover dibahas di [[Payment - operasi pemantauan insiden uang DR dan pengujian]]; replikasi database dan failover: [[DBA - replikasi high availability dan failover]].

### Desain stateless dan penyimpanan state
| Prinsip | Praktik |
|---|---|
| Layanan stateless | Tidak menyimpan sesi atau berkas penting di disk lokal; instans bisa dimatikan dan diganti kapan saja; konfigurasi dari lingkungan atau penyimpanan konfigurasi |
| State di tempat yang dirancang untuk itu | Database terkelola multi-AZ, penyimpanan objek, antrean; tentukan satu sumber kebenaran per data |
| Sesi dan cache | Sesi di penyimpanan bersama atau token tanpa sesi sisi server; cache boleh hilang tanpa merusak kebenaran data |
| Idempotensi | Operasi aman diulang (kunci idempotensi) karena retry dan failover menghasilkan duplikasi; lihat [[Backend - konkurensi resiliensi dan transaksi]] |
| Antrean dan job | Konsumer dapat dimulai ulang di wilayah lain; pesan tidak hilang; ada batas antrean agar tidak tumbuh tak terbatas |
| Infrastruktur sebagai kode | Seluruh lingkungan dapat dibangun ulang dari kode, termasuk di wilayah cadangan ([[DevOps - Infrastructure as Code state modul dan drift]]) |
| Image dan artefak | Tersedia di wilayah cadangan (registri yang direplikasi), sehingga deploy tidak bergantung pada wilayah yang jatuh |

### Autoscaling dan batas kuota
- Penskalaan otomatis menjaga layanan di bawah beban normal dan lonjakan; tetapi **penskalaan adalah operasi control plane**, sehingga bergantung padanya di jalur pemulihan menurunkan ketahanan. Pilihannya trade-off: sediakan kapasitas cukup di muka (lebih tahan, lebih mahal) atau sediakan kapasitas awal yang menahan lalu lintas pertama lalu andalkan penskalaan untuk sisanya.
- **Kuota layanan di wilayah cadangan harus cukup untuk kapasitas produksi penuh** (instans, alamat IP, volume, penyeimbang beban, throughput). Kuota adalah penyebab klasik failover gagal; periksa dan minta kenaikan sebelum bencana, dan masukkan ke daftar periksa tahunan.
- Setelah failover, perhatikan efek "kawanan petir": cache dingin, koneksi database yang membanjir, dan antrean menumpuk. Uji dengan beban nyata di wilayah cadangan ([[Test automation - uji performa dan beban]]) dan rencanakan pemanasan bertahap.
- Penskalaan terkait biaya dan kapasitas: [[Kapasitas dan biaya operasi (capacity planning FinOps)]]; penskalaan klaster: [[DevOps - Kubernetes objek inti keamanan dan kapan jangan dipakai]].

### Backup lintas akun atau wilayah dan immutability
| Kontrol | Fungsi |
|---|---|
| Salinan lintas wilayah | Bertahan dari kehilangan wilayah |
| **Salinan lintas akun** | Melindungi dari ancaman orang dalam dan kompromi akun: penyerang yang menguasai akun produksi tidak otomatis menguasai akun backup |
| Immutability (tidak dapat diubah atau dihapus selama masa kunci) | Melindungi dari ransomware dan penghapusan jahat; peran yang bisa menghapus backup dipisah dari peran operasional |
| Pembuatan versi objek | Menyimpan versi sebelum perubahan atau penghapusan; mitigasi kesalahan manusia |
| Replikasi objek tanpa menyalin penanda hapus | Penghapusan di sumber tidak langsung menghapus salinan di wilayah cadangan |
| Enkripsi dan kunci | Kunci tersedia di wilayah cadangan dan tidak hanya di akun yang bisa jatuh; kunci juga dicadangkan |
| Uji restore terjadwal | Restore dari backup adalah operasi control plane; restore berkala membuat ada penyimpanan data yang siap pakai walau control plane terganggu, dan membuktikan backup dapat dibaca |

Strategi backup (jenis, PITR, 3-2-1, uji restore) ada di [[DBA - backup restore PITR dan uji pemulihan]]; yang ditambahkan di sini adalah isolasi akun dan wilayah. Backup juga mencakup kode, konfigurasi, dan image mesin, bukan hanya data. Disarankan memakai akun berbeda per wilayah untuk isolasi sumber daya dan keamanan terbaik bila kredensial yang bocor termasuk skenario yang dihitung.

### Kegagalan penyedia dan ketergantungan bersama
**Prinsip:** operasi bisnis kritis dengan target RTO dan RPO sebaiknya hanya bergantung pada komponen data plane, bukan operasi manajemen seperti membuat VM atau memperbarui IAM. Pemulihan yang stabil secara statis (statically stable) tidak mengubah apa pun secara dinamis saat gagal: kapasitas sudah ada, konfigurasi terakhir yang diketahui tetap dipakai bila sumbernya mati, dan komponen dapat start tanpa semua ketergantungannya (hindari ketergantungan melingkar).

| Ketergantungan bersama | Risiko | Mitigasi |
|---|---|---|
| Control plane penyedia | Tidak bisa membuat atau mengubah sumber daya saat gangguan | Pra-penyediaan; failover lewat data plane; skrip yang sudah diuji |
| DNS | Salah konfigurasi atau gangguan menjatuhkan semuanya; cache TTL memperlambat pengalihan | TTL wajar, pemeriksaan kesehatan, DNS sekunder untuk jalur kritis, prosedur perubahan DNS yang dilatih |
| Identitas (IAM, penyedia identitas, SSO) | Tanpa identitas, operator dan pipeline tak bisa masuk; beban kerja gagal mengambil kredensial | Akun darurat (break-glass) yang diuji dan dijaga ketat; kredensial beban kerja dapat bekerja saat penyedia identitas tak terjangkau; identitas tidak hanya di wilayah yang gagal |
| Registri image dan artefak | Deploy dan penjadwalan ulang gagal | Replikasi registri, cache lokal pada node |
| Pipeline CI/CD dan repositori | Tidak bisa merilis atau rollback saat insiden | Konfigurasi pipeline dan IaC di repositori yang bisa dijangkau dari wilayah sehat; jalur darurat terdokumentasi |
| Pemantauan dan pemberitahuan | Buta saat insiden | Kanal cadangan, pemantauan di luar blast radius ([[DevOps - implementasi observabilitas (metrik log trace SLO on-call)]]) |
| Rahasia dan KMS | Layanan tak bisa mengambil kunci atau rahasia | Replikasi rahasia dan kunci lintas wilayah sesuai kebijakan keamanan ([[DevOps - keamanan cloud dan rantai pasok perangkat lunak]]) |
| Mitra eksternal (bank, switching, penyedia SMS) | Bukan penyedia cloud, tetapi bagian jalur uang | Inventaris, RTO kontraktual, mode degradasi, rencana keluar ([[BCP dan DR (BIA RTO-RPO strategi latihan)]]) |

Hindari sumber daya terikat satu wilayah yang dipakai semua instans (alat orkestrasi atau sumber data tunggal), dan pertimbangkan ketergantungan silang: apa yang terjadi pada aplikasi lain, dan siapa yang harus diberi tahu serta kapan.

**Failover otomatis lawan manual:** failover otomatis berdasar pemeriksaan kesehatan harus dipakai dengan hati-hati; alarm palsu menimbulkan kehilangan ketersediaan dan data yang tidak perlu karena waktu dan titik pemulihan tidak pernah nol. Pola yang sering dipilih: keputusan failover manual yang terautentikasi, langkah-langkahnya terotomasi sehingga hanya "menekan tombol". Tetapkan siapa yang berwenang menyatakan bencana dan kriteria deklarasinya di muka ([[BCP dan DR (BIA RTO-RPO strategi latihan)]]).

**Failback:** rencanakan juga kembali ke wilayah utama (sinkronisasi data balik, jendela perubahan, verifikasi), karena sering terlupakan.

### Game day dan uji failover
| Jenis | Isi | Frekuensi (contoh) |
|---|---|---|
| Tabletop | Diskusi skenario, uji peran, eskalasi, komunikasi | Tiap semester |
| Uji restore | Pulihkan dari backup ke lingkungan terpisah; ukur waktu dan validasi data | Bulanan atau kuartalan; sampel otomatis |
| Uji failover teknis | Alihkan lalu lintas ke wilayah cadangan; ukur RTO dan RPO nyata | Minimal tahunan untuk tier 1 |
| Game day penuh | Simulasi kejadian dengan tim sungguhan melakukan langkah yang akan dilakukan saat insiden nyata | Tahunan; skenario berbeda tiap kali |
| Uji kegagalan ketergantungan | Blokir mitra, DNS, atau identitas dalam durasi tertentu | Kuartalan, bertahap |

Prinsip: jalur pemulihan yang jarang dipakai paling mungkin rusak. Satu-satunya pemulihan yang bisa dipercaya adalah yang sering diuji; minimalkan jumlah jalur pemulihan dan latih terus. Bila jalur pemulihan kritis dan kompleks, latih di produksi secara berkala dengan pengamanan, misalnya failover ke standby secara rutin walau tidak ada kebutuhan. Skenario yang diuji juga mencakup kegagalan sebagian dan bencana data, bukan hanya matinya satu wilayah. Isi laporan: apa yang diuji, hipotesis, hasil terukur terhadap RTO dan RPO, temuan, dan aksi berpemilik ([[Perbaikan berkelanjutan (PDCA PIR tech debt KPI)]]).

### Chaos engineering terkendali
Chaos engineering adalah eksperimen terkendali untuk membangun kepercayaan bahwa sistem tahan terhadap kondisi tak menentu di produksi. Prinsipnya:
1. **Definisikan keadaan tunak (steady state)** dari keluaran terukur (throughput, rasio galat, persentil latensi), dan buat hipotesis bahwa keadaan itu bertahan.
2. **Variasikan kejadian dunia nyata:** hilangnya instans atau node, failover database, latensi, paket hilang, kegagalan DNS, mitra tidak merespons.
3. **Jalankan di lingkungan sedekat mungkin dengan produksi, di produksi hanya setelah terbukti aman di non-produksi,** idealnya dengan kontrol dan eksperimen berdampingan (canary) atau lalu lintas sintetis.
4. **Minimalkan blast radius** dan pasang **kondisi henti (stop condition)** pada metrik pagar pengaman; siapkan rollback dan pulihkan ke kondisi baik di akhir.
5. **Otomasi dan ulangi;** eksperimen yang lolos menjadi uji regresi, dijalankan di pipeline dan di luar rilis.
6. Beri tahu operasi, keandalan, dan dukungan pelanggan sebelum eksperimen; simpan hasil.

Contoh hipotesis (ilustratif): "Bila 20% node kelompok node dimatikan, API buat-transaksi tetap melayani persentil ke-99 di bawah batas latensi (keadaan tunak), node pulih dalam batas waktu, dan alarm menyala dalam batas waktu." Jangan menjalankan eksperimen pada sistem yang sudah diketahui rusak: itu tidak menghasilkan wawasan baru. Mulai dari kesalahan berprioritas tinggi berdasarkan frekuensi dan dampak, termasuk dari post-mortem lampau, dan jangan memakai skrip sembarang tanpa pencatatan, pelacakan status, dan mekanisme rollback.

Bagi platform uang, mulai dari lingkungan uji dan skenario yang tidak menggerakkan dana nyata; eksperimen di produksi hanya dengan persetujuan pemilik layanan dan risiko, dan di luar jam puncak. Uji ketahanan otomatis lain: [[Test automation - uji non-fungsional otomatis selain performa]].

### Runbook dan komunikasi saat insiden
- **Runbook DR per layanan:** kriteria deklarasi, urutan langkah (data lebih dulu atau penyalaan layanan), perintah yang bisa disalin, verifikasi di tiap langkah, waktu perkiraan, kriteria batal, failback, dan kontak. Tempatkan salinannya di lokasi yang tetap terjangkau saat wilayah utama atau SSO mati (salinan offline atau di wilayah lain). Gunakan templat runbook proyek.
- **Urutan pemulihan mengikuti ketergantungan:** identitas, jaringan dan DNS, data, kemudian layanan inti, lalu pendukung; RTO sistem hulu tidak lebih longgar dari yang bergantung padanya ([[BCP dan DR (BIA RTO-RPO strategi latihan)]]).
- **Komunikasi:** satu kanal insiden, satu juru bicara, kanal cadangan bila kanal utama ikut jatuh, templat pesan (pengakuan, pembaruan berkala, pemulihan), daftar kontak mitra dan regulator yang tersedia offline. Struktur peran (komandan insiden, pimpinan operasi, pimpinan komunikasi) dan pembaruan teratur: [[DevOps - implementasi observabilitas (metrik log trace SLO on-call)]], [[DBA - respons insiden database dan pemulihan]].
- **Kewajiban pelaporan** insiden ke regulator dibaca dari catatan regulasi yang `verified`, bukan dari ingatan ([[IT compliance]]).
- Setelah insiden atau latihan: post-mortem tanpa menyalahkan dan pembaruan runbook.

### Anti-pattern
- Menganggap multi-AZ sebagai DR terhadap kegagalan wilayah.
- Rencana DR yang bergantung pada operasi control plane, kuota yang belum dinaikkan, atau orang yang kebetulan cuti.
- Replikasi sebagai satu-satunya perlindungan data; backup di akun yang sama dengan produksi.
- Backup yang tidak pernah direstore; RTO "dari brosur" bukan dari uji.
- IaC yang hanya sebagian, sehingga membangun ulang butuh klik manual.
- Failover otomatis agresif tanpa peredam sehingga alarm palsu memicu failover.
- Runbook yang hanya ada di wiki di wilayah yang gagal.
- Chaos dijalankan tanpa hipotesis, stop condition, atau pemberitahuan.
- Active-active dipasang pada layanan tier 3.

### Kapan jangan
- Jangan membangun multi-wilayah untuk layanan yang RTO-nya hitungan hari; backup dan restore yang teruji lebih murah dan cukup.
- Jangan menjalankan chaos di produksi sebelum observabilitas, SLO, dan prosedur insiden berfungsi.
- Jangan mengotomasi failover penuh tanpa kontrol manusia bila kesalahan failover lebih mahal daripada beberapa menit menunggu keputusan, misalnya pada jalur uang yang konsistensinya sulit dipulihkan.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| Empat pendekatan DR: backup dan restore, pilot light, warm standby, multi-site active/active; urutan biaya dan kompleksitas naik | cocok | https://docs.aws.amazon.com/whitepapers/latest/disaster-recovery-workloads-on-aws/disaster-recovery-options-in-the-cloud.html (diakses 2026-11-03) |
| Pembeda pilot light dan warm standby (pilot light belum bisa memproses permintaan sebelum ada tindakan; warm standby sudah bisa pada kapasitas terbatas); hot standby lawan active-active; active-active tidak punya failover dan ujinya fokus pada hilangnya wilayah | cocok | sumber yang sama |
| IaC diperlukan agar infrastruktur dapat dibangun ulang cepat; cadangkan kode, konfigurasi, dan image mesin | cocok | sumber yang sama |
| Backup lintas akun melindungi dari ancaman orang dalam dan kompromi akun; disarankan akun berbeda per wilayah untuk isolasi | cocok | sumber yang sama |
| Replikasi berkelanjutan tidak melindungi dari korupsi atau penghapusan jahat tanpa versi atau titik waktu; pembuatan versi objek dan penanda hapus tidak direplikasi sebagai mitigasi | cocok | sumber yang sama |
| Failover sebaiknya hanya memakai operasi data plane karena control plane berdesain ketersediaan lebih rendah; restore dari backup adalah operasi control plane sehingga restore terjadwal berguna | cocok | sumber yang sama |
| Failover otomatis berdasar pemeriksaan kesehatan harus hati-hati karena RTO dan RPO tidak nol; failover manual dengan langkah terotomasi sering dipilih | cocok | sumber yang sama |
| Kuota layanan di wilayah cadangan harus cukup; penskalaan otomatis adalah ketergantungan control plane dan pilihannya trade-off dengan kapasitas yang sudah disediakan | cocok | sumber yang sama |
| Bencana data tetap menghasilkan RPO dan waktu pulih lebih dari nol walau active-active | cocok | sumber yang sama |
| Stabil secara statis: pemulihan tanpa ketergantungan control plane, pra-penyediaan kapasitas, mempertahankan state terakhir, start independen, interaksi asinkron berbatas | cocok | https://docs.aws.amazon.com/whitepapers/latest/aws-fault-isolation-boundaries/static-stability.html (diakses 2026-11-03) |
| Definisi RTO dan RPO; RPO nol umumnya butuh replikasi sinkron; operasi kritis hanya bergantung pada data plane; hindari sumber daya terikat satu wilayah yang dipakai semua instans; pipeline dan konfigurasi di kendali sumber; uji mitigasi gangguan regional secara berkala dan rencanakan gangguan parsial | cocok | https://docs.cloud.google.com/architecture/disaster-recovery (diakses 2026-11-03; hanya 100.000 karakter pertama dari halaman panjang dibaca) |
| Uji jalur pemulihan secara berkala; hanya pemulihan yang sering diuji yang bekerja; minimalkan jumlah jalur pemulihan; latih failover rutin untuk jalur kritis | cocok | https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/rel_planning_for_recovery_dr_tested.html (diakses 2026-11-03) |
| Prinsip chaos engineering: hipotesis keadaan tunak, variasi kejadian nyata, produksi, otomasi, minimalkan blast radius | cocok | https://principlesofchaos.org/ (diakses 2026-11-03) |
| Eksperimen chaos: stop condition, rollback, non-produksi dulu, canary atau lalu lintas sintetis, beri tahu tim, jangan jalankan pada sistem yang diketahui rusak, hindari skrip tanpa pelacakan dan rollback, jadikan regresi di pipeline, simpan hasil; game day | cocok | https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/rel_testing_resiliency_failure_injection_resiliency.html (diakses 2026-11-03) |
| Peran respons insiden, deklarasi dini, rotasi peran, latihan | cocok | https://sre.google/workbook/incident-response/ (diakses 2026-11-03) |
| Immutability backup, desain stateless dan idempotensi, pola multi-AZ lawan multi-wilayah, sebaran tiga zona dan kapasitas sisa, failback, runbook DR, urutan pemulihan, tabel frekuensi latihan, rekomendasi per tier | praktik umum, bukan klaim sumber | - |
| Kewajiban regulasi tentang DR, ketahanan, dan pelaporan insiden di Indonesia | tak dikutip; dirujuk ke catatan regulasi (cek `verified` di sana) | [[IT compliance]] |

Catatan ini adalah rujukan metode, bukan nasihat hukum, pernyataan kepatuhan, atau keputusan rilis.
