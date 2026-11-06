---
node_id: met-devops-cloud-fondasi
node_para: resource
title: Fondasi cloud - tanggung jawab bersama, landing zone, IAM, jaringan, lock-in, dan biaya
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-03
summary: Fondasi cloud untuk fintech: tanggung jawab bersama, struktur akun dan landing zone, IAM hak minimal, jaringan privat, wilayah dan zona, lock-in dan strategi keluar, FinOps, tagging, dan kesalahan umum.
part_of: [DevOps cloud container dan IaC]
relates: [DevOps - Infrastructure as Code state modul dan drift, DevOps - pelaksanaan CI-CD dan GitOps, DevOps - keamanan cloud dan rantai pasok perangkat lunak, DevOps - keandalan dan DR di cloud, DevOps - platform engineering metrik DORA dan jalur emas, DevOps - Kubernetes objek inti keamanan dan kapan jangan dipakai, Metode zona jaringan dan lapis gateway, Metode high availability dan scaling, Kapasitas dan biaya operasi (capacity planning FinOps), BCP dan DR (BIA RTO-RPO strategi latihan), Backend - autentikasi otorisasi secret dan akses layanan, Backend - keamanan komunikasi data koneksi dan jaringan, Backend - keamanan data - klasifikasi enkripsi kunci dan siklus hidup, Regulasi perbankan OJK, Regulasi PDP ITE dan PSTE, POJK 11-POJK.03-2022 penyelenggaraan TI oleh bank umum, Ringkasan kewajiban PDP ITE dan PSTE untuk perancang sistem keuangan, Manajemen risiko pihak ketiga dan alih daya TI, Audit TI - pihak ketiga dan alih daya laporan SOC dan ISAE 3402, Operasi dan perbaikan berkelanjutan]
---
## Inti
- **Cloud memindahkan sebagian keamanan ke penyedia**; data, identitas, akses, dan konfigurasi tetap milikmu.
- **Landing zone dulu, workload belakangan**: akun, guardrail, pencatatan terpusat, jaringan baku, via IaC ([[DevOps - Infrastructure as Code state modul dan drift]]).
- **Pisahkan akun menurut lingkungan dan klasifikasi data**: akun batas keamanan, akses, dan tagihan terkuat.
- **IAM hak minimal, kredensial sementara**; kunci jangka panjang hanya bila tak ada alternatif.
- **Jaringan privat bawaan**; egress dikendalikan; zona mengikuti [[Metode zona jaringan dan lapis gateway]].
- **Lokasi dan residensi data** ditinjau pemilik risiko dan kepatuhan, bukan default wilayah termurah.
- **Lock-in dikelola strategi keluar tertulis**, bukan alasan menolak layanan terkelola; biaya lewat tagging dan peninjauan.

## Detail
### Model tanggung jawab bersama
Pola umum di penyedia besar: penyedia bertanggung jawab atas keamanan **dari** cloud (fasilitas fisik, perangkat keras, jaringan dasar, hypervisor); pelanggan bertanggung jawab atas keamanan **di dalam** cloud (data, identitas, konfigurasi, aplikasi, dan bagian lain sesuai model layanan).
| Lapisan | On-prem | IaaS | PaaS (terkelola) | SaaS |
|---|---|---|---|---|
| Data, identitas, akses, konfigurasi | Kamu | Kamu | Kamu | Kamu |
| Aplikasi | Kamu | Kamu | Dibagi | Dibagi |
| Kontrol jaringan | Kamu | Kamu | Dibagi | Penyedia |
| Sistem operasi | Kamu | Kamu | Penyedia | Penyedia |
| Host fisik, jaringan fisik, pusat data | Kamu | Penyedia | Penyedia | Penyedia |

Tabel mengikuti ilustrasi di dokumentasi penyedia besar; detail tepat berbeda per produk, jadi periksa matriks tanggung jawab penyedia untuk tiap layanan yang dipakai. Penyedia juga membagi kontrol menjadi diwarisi (sepenuhnya dari penyedia), dibagi, dan khusus pelanggan. Beberapa penyedia menekankan "tanggung jawab dan nasib bersama" lewat cetak biru dan titik awal aman, tetapi itu tidak menghapus kewajibanmu.
Implikasi praktis:
- Layanan terkelola mengurangi beban patch OS tetapi **tidak** mengurangi beban konfigurasi izin, enkripsi, dan klasifikasi data.
- Catat per layanan siapa memegang apa (matriks RACI singkat) dan masukkan ke inventaris pihak ketiga ([[Manajemen risiko pihak ketiga dan alih daya TI]]).
- Laporan assurance penyedia (mis. SOC) dibaca bersama kontrol pelengkap yang menjadi kewajibanmu ([[Audit TI - pihak ketiga dan alih daya laporan SOC dan ISAE 3402]]).

### Struktur akun atau langganan dan landing zone
| Penyedia (istilah) | Unit isolasi | Penerapan guardrail |
|---|---|---|
| AWS | Akun dalam organisasi, dikelompokkan ke unit organisasi | Kebijakan kontrol layanan dan kebijakan kontrol sumber daya di tingkat organisasi atau unit; tidak memberi izin, hanya membatasi |
| Azure | Langganan di bawah hierarki management group | Azure Policy dan RBAC diwariskan lewat hierarki |
| Google Cloud | Project di bawah folder dan organisasi | Kebijakan organisasi dan IAM diwariskan turun hierarki |

Pola landing zone (istilah berbeda per penyedia, ide sama):
| Komponen | Isi |
|---|---|
| Hierarki | Pisahkan platform (jaringan, identitas, keamanan, log) dari workload; workload dikelompokkan menurut kebutuhan (mis. internal, publik) dan sandbox terpisah |
| Akun inti | Manajemen organisasi (dijaga ketat, tidak menjalankan workload), arsip log, alat keamanan, jaringan bersama |
| Akun workload | Per aplikasi atau domain, dengan lingkungan terpisah (dev, uji, produksi); produksi paling ketat |
| Guardrail | Wilayah yang diizinkan, layanan yang dilarang, enkripsi wajib, larangan akses publik, tag wajib |
| Penyediaan akun | Otomatis dan baku (account atau subscription vending) agar akun baru lahir sesuai baseline |
| Pencatatan | Log aktivitas kontrol, log jaringan, dan log keamanan dikirim ke akun arsip terpisah, tak dapat diubah dari akun workload |
| Identitas | Satu penyedia identitas pusat dengan federasi ke akun |
| IaC | Seluruh landing zone dan baseline akun dideklarasikan ([[DevOps - Infrastructure as Code state modul dan drift]]) |

Dokumentasi penyedia menegaskan: pisahkan produksi dari non-produksi dan pisahkan workload dengan klasifikasi data berbeda memakai batas akun; mulai dengan satu akun itu wajar, tetapi pindah ke banyak akun seiring pertumbuhan. Kelompokkan akun menurut fungsi dan kendali yang sama, bukan menirukan bagan organisasi. Untuk fintech dengan data pembayaran dan nasabah, minimal pisahkan: manajemen/log/keamanan, jaringan bersama, non-produksi, produksi (dan bila perlu satu akun per domain berisiko tinggi).

### IAM dan hak minimal
| Praktik | Isi |
|---|---|
| Manusia | Federasi dari penyedia identitas pusat, kredensial sementara, MFA tahan phishing bila ada; tanpa pengguna lokal per akun |
| Beban kerja | Peran dengan kredensial sementara yang disuntikkan platform; di luar cloud (CI, on-prem) lewat federasi OIDC atau SAML atau mekanisme sertifikat, bukan kunci statis |
| Akun root atau pemilik | Hanya untuk tugas yang memang membutuhkannya; MFA kuat, kredensial disimpan aman, tanpa kunci akses, dipantau; prosedur break-glass terdokumentasi |
| Hak minimal | Mulai dari kebijakan terkelola penyedia lalu sempitkan; gunakan alat analisis akses untuk membuat kebijakan dari aktivitas nyata dan memvalidasinya |
| Kondisi | Batasi lewat kondisi (sumber, TLS, tag, waktu) bila perlu |
| Batas delegasi | Permission boundary atau setara bila tim diberi hak membuat peran sendiri |
| Guardrail multi-akun | Kebijakan tingkat organisasi sebagai batas atas; izin tetap diberikan lewat kebijakan identitas atau sumber daya |
| Tinjau berkala | Hapus pengguna, peran, izin, dan kredensial yang tak terpakai berdasarkan informasi terakhir dipakai |
| Akses publik dan lintas-akun | Pantau sumber daya yang terbuka ke publik atau akun luar dengan alat analisis akses |
| Pemisahan | Peran pipeline apply, peran baca, dan peran admin berbeda; pengembang tidak punya akses tulis langsung ke produksi ([[CI-CD dan manajemen rilis]]) |

Rinci kontrol akses aplikasi dan identitas: [[Backend - autentikasi otorisasi secret dan akses layanan]]. Kontrol keamanan cloud dan rantai pasok: [[DevOps - keamanan cloud dan rantai pasok perangkat lunak]].

### Jaringan
| Elemen | Praktik |
|---|---|
| Jaringan virtual (VPC atau padanannya) | Satu per lingkungan atau domain; rentang alamat tidak tumpang tindih (siap untuk peering atau hub) |
| Subnet | Publik hanya untuk komponen yang memang menghadap internet (load balancer, gateway); aplikasi dan data di subnet privat |
| Zona ketersediaan | Subnet dan sumber daya tersebar di lebih dari satu AZ untuk komponen kritis |
| Titik akhir privat | Akses layanan terkelola penyedia dan layanan pihak ketiga lewat titik akhir privat sehingga lalu lintas tidak melewati internet publik; titik akhir antarmuka memakai DNS privat; tipe gateway untuk penyimpanan objek dan basis data NoSQL tertentu tidak memakai mekanisme yang sama dengan titik akhir antarmuka; kebijakan titik akhir membatasi principal yang boleh memakainya (kebijakan bawaan mengizinkan semua, jadi persempit) |
| Kontrol egress | Keluar internet hanya lewat jalur terkendali (NAT atau proxy terkelola, daftar tujuan yang diizinkan); blokir egress langsung dari subnet data; pantau tujuan baru |
| Segmentasi | Aturan keamanan per tingkat (web, aplikasi, data) berdasarkan identitas atau kelompok, bukan IP tunggal; deny by default |
| Konektivitas ke on-prem dan mitra | VPN atau sirkuit privat, dengan rute dan akses dibatasi per tujuan |
| Perlindungan tepi | WAF, mitigasi DDoS, dan pembatasan laju di gateway ([[Metode zona jaringan dan lapis gateway]]) |
| Mutual TLS dan enkripsi transit | Antar-layanan sesuai klasifikasi ([[Backend - keamanan komunikasi data koneksi dan jaringan]]) |
| Log aliran jaringan | Aktif dan dikirim ke akun arsip untuk forensik |
| DNS | Zona privat per lingkungan, resolusi split-horizon bila perlu |

### Wilayah dan zona ketersediaan
- Satu **wilayah (region)** terdiri dari beberapa **zona ketersediaan (AZ)**; AZ dirancang terisolasi dari kegagalan fisik satu sama lain tetapi cukup dekat untuk replikasi sinkron berlatensi rendah. Beban kerja kritis disebar lintas AZ; kegagalan satu AZ tidak boleh menjatuhkan layanan ([[Metode high availability dan scaling]]).
- Multi-wilayah menambah ketahanan terhadap kegagalan wilayah tetapi menambah kompleksitas data, biaya, dan pengujian; putuskan dari RTO dan RPO nyata ([[DevOps - keandalan dan DR di cloud]], [[BCP dan DR (BIA RTO-RPO strategi latihan)]]).
- Ketersediaan layanan dan fitur berbeda per wilayah; periksa sebelum memilih.
- Pilih wilayah berdasarkan: lokasi data yang diizinkan, latensi ke pengguna dan sistem mitra, ketersediaan layanan, biaya, dan kebutuhan DR.
- Batasi wilayah yang dapat dipakai lewat guardrail organisasi supaya tidak ada sumber daya tak sengaja di wilayah yang tidak diizinkan.

### Residensi dan lokasi data (hanya penunjuk)
Pertanyaan "data apa boleh disimpan atau diproses di mana, oleh siapa, dengan hak audit apa" dijawab dari regulasi dan kebijakan internal, **bukan dari catatan ini**. Catatan ini tidak mengutip pasal maupun angka.
| Butuh | Baca | Status `verified` di kit |
|---|---|---|
| Peta regulasi perbankan dan TI bank | [[Regulasi perbankan OJK]] | 2026-10-30 |
| Ketentuan penyelenggaraan TI oleh bank umum, termasuk alih daya dan pusat data | [[POJK 11-POJK.03-2022 penyelenggaraan TI oleh bank umum]] | 2026-10-30 |
| Peta regulasi pelindungan data pribadi dan sistem elektronik | [[Regulasi PDP ITE dan PSTE]] | 2026-10-30 |
| Ringkasan kewajiban PDP bagi perancang sistem | [[Ringkasan kewajiban PDP ITE dan PSTE untuk perancang sistem keuangan]] | belum |
| Risiko dan uji tuntas penyedia cloud sebagai pihak ketiga | [[Manajemen risiko pihak ketiga dan alih daya TI]] | belum |
| Membaca laporan assurance penyedia | [[Audit TI - pihak ketiga dan alih daya laporan SOC dan ISAE 3402]] | belum |

Catatan yang berstatus belum terverifikasi tidak boleh menjadi dasar klaim kepatuhan; verifikasi ke sumber primer sebelum dipakai. Pertanyaan yang diajukan ke pemilik kepatuhan sebelum memilih wilayah dan penyedia: klasifikasi data apa yang akan ada, apakah ada batasan lokasi, bagaimana akses penyedia dan dukungannya, hak audit dan akses regulator, serta rencana keluar. Dokumentasikan jawaban dan keputusannya.

### Layanan terkelola lawan swakelola
| Aspek | Terkelola | Swakelola (mis. di VM atau kluster sendiri) |
|---|---|---|
| Beban operasi | Patch, backup dasar, HA dikelola penyedia | Kamu |
| Kendali | Terbatas pada fitur dan parameter yang diberikan | Penuh |
| Keterikatan | Lebih tinggi bila API atau perilaku khusus | Lebih rendah, tetapi tetap ada pada alat operasi |
| Biaya | Harga per unit lebih tinggi, biaya orang lebih rendah | Harga unit rendah, biaya orang dan risiko lebih tinggi |
| Keamanan | Tanggung jawab dibagi; konfigurasi tetap kamu | Semua kamu |
| Kecepatan | Cepat disediakan | Lebih lambat |

Heuristik: gunakan terkelola untuk komponen non-diferensiasi (basis data standar, antrean, penyimpanan objek, secret manager, observabilitas dasar) kecuali ada alasan tegas (kendali, biaya pada skala, kebutuhan regulasi). Swakelola bila diperlukan fitur yang tidak ada, atau bila portabilitas memang kebutuhan bisnis. Untuk database, ikuti [[Administrasi database (DBA)]] dan [[Pemilihan jenis database berdasarkan pola akses]].

### Keterikatan penyedia dan strategi keluar
| Tingkat keterikatan | Contoh | Respons |
|---|---|---|
| Rendah | VM, penyimpanan objek dengan antarmuka standar, kontainer | Portabel dengan upaya wajar |
| Sedang | Basis data terkelola kompatibel standar, antrean | Ekspor data dan skema terdokumentasi, uji berkala |
| Tinggi | Layanan data atau orkestrasi proprietary, fungsi tanpa server dengan trigger khusus | Terima sadar; batasi pada domain yang nilainya jelas |

Strategi keluar (exit plan) tertulis minimal berisi:
1. Inventaris layanan penyedia yang dipakai, kritikalitas, dan data yang tersimpan.
2. Cara mengekspor data dan konfigurasi dalam format dapat dipakai (dan waktu yang dibutuhkan), termasuk kunci enkripsi.
3. Alternatif (penyedia lain, on-prem, atau penyedia kedua untuk layanan tertentu) dan perkiraan upaya.
4. Skenario pemicu: gangguan berkepanjangan, perubahan kontrak atau harga, risiko regulasi, kegagalan penyedia.
5. Uji sebagian: latihan pemulihan di wilayah atau penyedia lain, restore dari cadangan portabel ([[DevOps - keandalan dan DR di cloud]], [[DBA - backup restore PITR dan uji pemulihan]]).
6. Pemilik, jadwal tinjau, dan kaitan ke kontrak ([[Manajemen risiko pihak ketiga dan alih daya TI]]).

Multi-cloud "untuk bebas lock-in" biayanya tinggi (keahlian, abstraksi terendah-bersama, biaya lintas penyedia); lakukan hanya untuk kebutuhan konkret. Praktik yang murah dan efektif: IaC, data portabel, antarmuka standar, dan batas jelas antara kode aplikasi dan layanan proprietary.

### Manajemen biaya (FinOps ringkas)
FinOps adalah cara kerja bersama engineering, keuangan, dan bisnis agar pengeluaran teknologi menghasilkan nilai; fokusnya akuntabilitas bersama, data yang tepat waktu, dan pemanfaatan model biaya variabel cloud. Detail kapasitas dan biaya: [[Kapasitas dan biaya operasi (capacity planning FinOps)]].
| Siklus | Praktik |
|---|---|
| Inform (lihat) | Tagging dan alokasi biaya per tim dan layanan; dasbor biaya; anggaran dan peringatan |
| Optimize (hemat) | Ukur ulang ukuran sumber daya; matikan lingkungan non-produksi di luar jam kerja; hapus sumber daya yatim; pilih tingkat penyimpanan sesuai pola akses; komitmen atau diskon hanya untuk beban dasar yang stabil |
| Operate (jalankan) | Tinjauan biaya berkala dengan pemilik; biaya sebagai metrik layanan; pagu per akun sandbox; anomali biaya diperiksa cepat |
Biaya yang sering terlupa: egress data, log dan metrik berkardinalitas tinggi, NAT, snapshot yatim, lingkungan uji yang menyala terus, dan lisensi. Hemat tidak boleh mengorbankan kontrol yang diwajibkan (cadangan, log audit, redundansi AZ pada produksi).

### Tagging dan kepemilikan
| Tag wajib (contoh set minimal) | Fungsi |
|---|---|
| pemilik (tim) | Eskalasi, tinjau akses, hapus yatim |
| layanan atau aplikasi | Alokasi biaya, inventaris |
| lingkungan | Pemisahan, kebijakan |
| pusat biaya | Penagihan internal |
| klasifikasi data | Kebijakan keamanan dan retensi |
| dikelola-oleh (iac atau manual) | Deteksi sumber daya di luar kode |
Tag adalah metadata yang membantu menyaring sumber daya, memantau biaya, serta mendukung insiden, patching, backup, dan kontrol akses. Terapkan dengan: daftar kunci baku, penegakan di pipeline (policy as code) dan guardrail organisasi, laporan sumber daya tanpa tag, dan tinjauan berkala. Sumber daya tanpa pemilik terdeteksi → hubungi, tandai, lalu hapus sesuai prosedur. Tag tidak memuat data sensitif atau PII (H11).

### Kesalahan umum
| Kesalahan | Dampak | Pencegahan |
|---|---|---|
| Bucket atau penyimpanan terbuka ke publik | Kebocoran data | Blokir akses publik di tingkat akun dan organisasi; periksa kebijakan identitas dan kunci enkripsi, bukan hanya kebijakan bucket; pantau dengan alat analisis akses; verifikasi aplikasi tak bergantung akses publik sebelum mengaktifkan |
| Kunci akses jangka panjang di repo, CI, atau laptop | Pengambilalihan akun | Kredensial sementara dan federasi; pemindai rahasia; rotasi dan hapus kunci yang tak terpakai |
| Peran terlalu lebar ("admin untuk semua") | Radius ledakan besar | Hak minimal; kebijakan dari aktivitas nyata; tinjau berkala |
| Satu akun untuk semua | Tidak ada isolasi | Akun per lingkungan dan klasifikasi |
| Security group terbuka ke seluruh internet pada port admin atau data | Intrusi | Deny by default, policy as code, akses admin lewat bastion terkelola atau sesi terautentikasi |
| Tanpa log terpusat | Tak ada forensik | Log di akun arsip terpisah |
| Egress tak dikontrol | Eksfiltrasi | Jalur egress terkendali |
| Mengira layanan terkelola otomatis patuh dan aman | Celah konfigurasi | Matriks tanggung jawab dan checklist per layanan |
| Wilayah dipilih tanpa tinjau kepatuhan | Risiko regulasi | Tinjau sebelum, batasi lewat guardrail |
| Konsol dipakai untuk mengubah produksi | Drift dan tak ada jejak | IaC dan pipeline ([[DevOps - Infrastructure as Code state modul dan drift]]) |
| Tanpa strategi keluar | Terjebak | Rencana keluar tertulis dan diuji sebagian |
| Tanpa tag dan pemilik | Biaya dan risiko tak terkelola | Tag wajib dan penegakan |

### Anti-pattern
Membangun workload dulu lalu "merapikan" akun belakangan; akun manajemen organisasi dipakai menjalankan aplikasi; pengembang berhak admin di produksi; semua tim berbagi satu VPC datar; log keamanan disimpan di akun yang sama yang bisa dimodifikasi pemilik workload; keputusan wilayah diserahkan pada default konsol.

### Kapan jangan
- Jangan membangun landing zone raksasa sebelum ada beban kerja; mulai dari baseline kecil yang diotomasi lalu tumbuh.
- Jangan multi-wilayah aktif-aktif bila RTO dan RPO tak membutuhkannya.
- Jangan swakelola komponen standar hanya demi menghindari lock-in bila tim tak punya kapasitas operasi.
- Jangan memakai titik akhir privat untuk semua layanan tanpa menghitung biaya per titik akhir dan per GB; prioritaskan jalur data sensitif.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| Model tanggung jawab bersama AWS: penyedia mengamankan infrastruktur (dari cloud), pelanggan mengamankan yang dibangun di atasnya (di dalam cloud); tanggung jawab bervariasi menurut jenis layanan; kontrol diwarisi, dibagi, dan khusus pelanggan | cocok | https://aws.amazon.com/compliance/shared-responsibility-model/ |
| Azure: pelanggan selalu memegang data, identitas, konfigurasi, endpoint dan akses; pembagian aplikasi, jaringan, OS, fisik berbeda per IaaS/PaaS/SaaS; bersifat ilustratif | cocok | https://learn.microsoft.com/en-us/azure/security/fundamentals/shared-responsibility |
| Google Cloud: tanggung jawab dibagi menurut jenis layanan; konsep shared fate dengan cetak biru, panduan landing zone, dan alat tata kelola | cocok | https://docs.cloud.google.com/architecture/framework/security/shared-responsibility-shared-fate |
| Azure landing zone: komponen platform dan workload, hierarki management group dengan kebijakan diwariskan ke langganan, penyediaan langganan terotomasi (subscription vending) | cocok | https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/ready/landing-zone/ |
| AWS multi-akun: akun sebagai batas keamanan, akses, dan tagihan; kelompokkan menurut fungsi dan kontrol, bukan struktur pelaporan; pisahkan produksi dari dev/uji dan data berklasifikasi berbeda; mulai satu akun lalu multi-akun saat tumbuh | cocok | https://docs.aws.amazon.com/prescriptive-guidance/latest/security-reference-architecture/organizations.html |
| Hierarki Google Cloud (organisasi, folder, project) dengan pewarisan kebijakan akses dan organisasi | cocok | https://docs.cloud.google.com/resource-manager/docs/cloud-platform-resource-hierarchy |
| IAM AWS: federasi dan kredensial sementara untuk manusia dan beban kerja, MFA tahan phishing, kunci jangka panjang hanya bila tak ada alternatif, hak minimal, alat analisis akses, tinjau kredensial tak terpakai, kebijakan guardrail organisasi tidak memberi izin, permission boundary | cocok | https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html |
| Block Public Access S3: bucket baru tidak mengizinkan akses publik secara bawaan; pengaturan di tingkat akun, bucket, dan organisasi; yang paling ketat berlaku; disarankan mengaktifkan keempat pengaturan; periksa juga kebijakan identitas dan kunci | cocok | https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-control-block-public-access.html |
| Titik akhir privat: lalu lintas tetap di jaringan penyedia; tipe interface memakai DNS; tipe gateway untuk S3 dan DynamoDB tidak memakai PrivateLink; kebijakan titik akhir bawaan mengizinkan semua | cocok | https://docs.aws.amazon.com/vpc/latest/privatelink/concepts.html |
| AZ: satu atau lebih pusat data terpisah dalam wilayah, terisolasi dari kegagalan bersama, replikasi sinkron berlatensi rendah, multi-AZ meningkatkan ketersediaan | cocok | https://docs.aws.amazon.com/whitepapers/latest/aws-fault-isolation-boundaries/availability-zones.html |
| FinOps: model operasi bersama untuk nilai bisnis dari belanja teknologi; fase Inform, Optimize, Operate; prinsip akuntabilitas bersama dan data tepat waktu | cocok | https://www.finops.org/framework/ |
| Tagging: metadata untuk menyaring sumber daya, memantau biaya, dan mendukung insiden, patching, backup, kontrol akses; strategi konsisten | cocok | https://docs.aws.amazon.com/whitepapers/latest/tagging-best-practices/tagging-best-practices.html |
| Heuristik terkelola vs swakelola, tingkat lock-in, isi strategi keluar, daftar kesalahan umum, desain subnet dan egress, set tag minimal, tips FinOps tambahan | praktik umum, bukan klaim sumber | - |
| Residensi dan lokasi data, kewajiban regulasi | tidak diklaim di catatan ini; hanya penunjuk ke catatan kit dengan status verified masing-masing seperti tabel di atas | - |

Catatan ini rujukan metode, bukan nasihat hukum, pernyataan kepatuhan, atau keputusan rilis.
