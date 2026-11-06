---
node_id: met-itaudit-audit-domain
node_para: resource
title: Audit TI - program audit ringkas per domain (IAM, jaringan, database, cloud, siber, BCP/DR, proyek, perubahan, privasi, AI)
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-05
summary: Program audit ringkas tiap domain: tujuan kontrol, risiko, uji umum, bukti yang diminta. Meliputi akses, jaringan, database, cloud, siber dan insiden, BCP/DR, proyek, perubahan, privasi, dan AI.
part_of: [IT audit]
relates: [Audit TI - IT General Controls (akses perubahan operasi pengembangan), Audit TI - kontrol aplikasi keandalan data dan laporan EUC analitik data, Audit TI - perencanaan berbasis risiko scoping walkthrough dan RCM, Audit TI - bukti prosedur sampling dan kertas kerja, Audit TI - pihak ketiga dan alih daya laporan SOC dan ISAE 3402, Audit TI - temuan peringkat risiko laporan dan tindak lanjut, Audit TI bank dan penyelenggara sistem pembayaran - penunjuk regulasi, Secure SDLC - keamanan dalam siklus pengembangan, BCP dan DR (BIA RTO-RPO strategi latihan), Privacy by design RoPA dan DPIA, Administrasi database (DBA), IT Service Management, ISO 27001 2022 Annex A kontrol, Regulasi PDP ITE dan PSTE]
---
## Inti
- **Satu domain, satu program ringkas**: tujuan, risiko, uji umum, bukti; dipotong atau diperdalam sesuai risiko ([[Audit TI - perencanaan berbasis risiko scoping walkthrough dan RCM]]).
- **Kriteria dipilih per domain**: kebijakan, kontrak, regulasi, atau kerangka; tanpa kriteria, tak ada temuan sah.
- **Uji desain dan uji efektivitas dipisah**; kontrol yang tak dijalankan tetap temuan.
- **Cloud memindahkan sebagian kontrol ke penyedia**; uji bagian pelanggan, pakai laporan penyedia ([[Audit TI - pihak ketiga dan alih daya laporan SOC dan ISAE 3402]]).
- **Insiden dan BCP/DR diuji lewat bukti latihan atau kejadian nyata**, bukan dokumen saja.
- **Sistem AI**: tinjau awal tata kelola, data, dan pemantauan; tulis batasan lingkup dengan jujur.
- Kriteria bank dan penyelenggara sistem pembayaran di [[Audit TI bank dan penyelenggara sistem pembayaran - penunjuk regulasi]].

## Detail
### Pola umum satu domain
| Langkah | Isi |
|---|---|
| 1. Kriteria | Kebijakan, standar, kontrak, regulasi, kerangka yang disepakati |
| 2. Pemahaman | Wawancara, walkthrough, diagram, inventaris (aset, akun, sistem) |
| 3. Risiko dan kontrol kunci | Hubungkan risiko ke kontrol (RCM, lihat templat `audit-program-kontrol` di folder templat) |
| 4. Uji desain | Apakah kontrol, bila dijalankan, cukup mengatasi risiko? |
| 5. Uji efektivitas | Apakah dijalankan konsisten sepanjang periode? (sampling di [[Audit TI - bukti prosedur sampling dan kertas kerja]]) |
| 6. Evaluasi | Selisih kriteria dan kondisi, sebab, dampak ([[Audit TI - temuan peringkat risiko laporan dan tindak lanjut]]) |

### 1. Manajemen identitas dan akses (IAM)
| Aspek | Isi |
|---|---|
| Tujuan kontrol | Hanya orang dan layanan berwenang yang punya akses sesuai kebutuhan, dengan hak minimal, dapat dipertanggungjawabkan |
| Risiko | Akses berlebih, akun yatim (karyawan keluar), akun bersama, hak istimewa tak terawasi, pemisahan tugas gagal, kredensial lemah |
| Uji umum | Alur joiner-mover-leaver dari sampel; tinjau akses berkala (apakah dilakukan, oleh siapa, tindak lanjutnya); akun hak istimewa dan akun layanan; autentikasi (MFA untuk akses penting); konflik tugas; penyimpanan rahasia |
| Bukti diminta | Ekspor akun dan hak, daftar karyawan keluar, tiket permintaan dan persetujuan, hasil tinjau akses, konfigurasi kebijakan autentikasi, log hak istimewa |

### 2. Jaringan dan perimeter
| Aspek | Isi |
|---|---|
| Tujuan kontrol | Lalu lintas dibatasi sesuai kebutuhan; segmen dan zona terlindungi; paparan ke luar dikelola |
| Risiko | Aturan firewall terlalu longgar, segmentasi lemah, akses jarak jauh tak terkontrol, perangkat tak ditambal, titik masuk tak tercatat |
| Uji umum | Tinjau aturan firewall dan kelompok keamanan (aturan "any", aturan lama); diagram dan segmentasi; manajemen perangkat (akses admin, konfigurasi dasar, penambalan); akses VPN dan jarak jauh; pemantauan lalu lintas dan log; hasil uji kerentanan dan penetrasi |
| Bukti diminta | Ekspor aturan, diagram jaringan, inventaris perangkat, laporan pemindaian, tiket perubahan aturan, log |

### 3. Database
| Aspek | Isi |
|---|---|
| Tujuan kontrol | Data terlindungi, tersedia, dan akses terkelola; perubahan terkontrol |
| Risiko | Akses langsung ke data produksi tanpa jejak, hak DBA berlebih, enkripsi tak ada, backup tak teruji, data produksi di lingkungan uji tanpa penyamaran |
| Uji umum | Akun dan peran database (termasuk akun bersama dan akun layanan); audit logging atas aksi hak istimewa; enkripsi saat disimpan dan saat transit; backup dan uji pemulihan; kontrol perubahan skema dan data; penyamaran data non-produksi; konfigurasi dasar dan penambalan |
| Bukti diminta | Daftar akun dan peran, konfigurasi audit dan log, laporan backup dan uji restore, tiket perubahan, bukti penyamaran. Pendalaman teknis di [[Administrasi database (DBA)]] |

### 4. Cloud (model tanggung jawab bersama)
| Aspek | Isi |
|---|---|
| Tujuan kontrol | Konfigurasi dan akses sisi pelanggan aman; ketergantungan pada penyedia dikelola |
| Risiko | Salah konfigurasi (penyimpanan terbuka, izin terlalu longgar), kunci dan kredensial bocor, visibilitas log kurang, ketergantungan tunggal, salah paham siapa bertanggung jawab atas apa |
| Uji umum | **Peta tanggung jawab**: untuk IaaS pelanggan mengendalikan sistem operasi dan aplikasi, untuk PaaS terutama aplikasi dan konfigurasi, untuk SaaS hanya konfigurasi dan akses; penyedia memegang sisanya. Uji bagian pelanggan: IAM dan akun root, konfigurasi dasar, enkripsi dan kunci, logging dan pemantauan, backup, IaC dan perubahan. Bagian penyedia: laporan SOC, sertifikat, kontrak, hak audit |
| Bukti diminta | Peta tanggung jawab, ekspor konfigurasi dan kebijakan, log aktivitas, laporan SOC beserta CUEC yang dipenuhi, kontrak dan SLA, diagram arsitektur |

### 5. Keamanan siber dan respons insiden
| Aspek | Isi |
|---|---|
| Tujuan kontrol | Ancaman dicegah, dideteksi, dan ditangani; insiden dipulihkan dan dipelajari |
| Risiko | Deteksi lambat, tidak ada rencana atau peran jelas, tenggat pelaporan terlewat, bukti tak terjaga, pelajaran tak diterapkan |
| Uji umum | Kerangka dan kebijakan siber; inventaris aset dan kerentanan; pemantauan (log, SIEM, alarm) dan triase; rencana respons (peran, eskalasi, kontak, template); sampel insiden nyata dari deteksi sampai pelajaran; latihan (tabletop atau simulasi); kapan dan bagaimana melapor ke regulator atau pihak lain (kriteria dari catatan regulasi, bukan dari ingatan) |
| Bukti diminta | Rencana respons, tiket insiden dan lini masa, laporan pasca-insiden, hasil latihan, laporan pemindaian dan tindak lanjut |
| Rujukan | Panduan NIST untuk respons insiden direvisi 2025 sebagai profil CSF 2.0 dan menggantikan versi sebelumnya; rujuk edisi berlaku |

### 6. BCP dan DR
| Aspek | Isi |
|---|---|
| Tujuan kontrol | Layanan kritikal bisa dipulihkan dalam target waktu dan kehilangan data yang disepakati |
| Risiko | BIA kedaluwarsa, RTO dan RPO tak realistis, backup tak teruji, pemulihan bergantung orang tertentu, dokumen tak sinkron dengan arsitektur |
| Uji umum | BIA dan penentuan target; rencana dan runbook; hasil uji (jadwal, cakupan, waktu aktual lawan target, perbaikan); lokasi cadangan dan kapasitas; ketergantungan pihak ketiga; komunikasi krisis ([[BCP dan DR (BIA RTO-RPO strategi latihan)]]) |
| Bukti diminta | BIA, rencana BCP/DR, laporan uji dan tindak lanjut, bukti restore, daftar kontak, kontrak penyedia DR |

### 7. Pengembangan sistem dan proyek (termasuk agile)
| Aspek | Isi |
|---|---|
| Tujuan kontrol | Sistem baru memenuhi kebutuhan, aman, dan dimigrasikan benar; proyek dikelola dan dilaporkan jujur |
| Risiko | Kebutuhan tak jelas, kontrol aplikasi tak dirancang, uji kurang, migrasi data merusak saldo, go-live tanpa kriteria, anggaran dan jadwal tak terpantau |
| Uji umum | Tata kelola proyek (sponsor, steering, business case, status); persyaratan dan keterlacakan; keterlibatan keamanan dan kontrol sejak desain ([[Secure SDLC - keamanan dalam siklus pengembangan]]); strategi dan hasil uji (UAT, regresi, keamanan); migrasi data (rekonsiliasi sebelum dan sesudah); kriteria dan persetujuan go-live; tinjauan pasca-implementasi |
| Khusus agile | Kontrol melekat di proses: definition of done yang memuat keamanan dan uji, backlog dan persetujuan perubahan lingkup, gerbang pipeline CI/CD, tinjauan kode, dan kejelasan peran (pemilik produk) tanpa mengurangi pemisahan tugas. Audit cenderung berulang per iterasi atau berkelanjutan, bukan satu tinjauan akhir |
| Bukti diminta | Piagam proyek, backlog dan catatan sprint, hasil uji, rekonsiliasi migrasi, persetujuan go-live, konfigurasi pipeline |

### 8. Perubahan dan rilis
| Aspek | Isi |
|---|---|
| Tujuan kontrol | Hanya perubahan yang diminta, diuji, disetujui, dan terdokumentasi yang masuk produksi |
| Risiko | Perubahan tanpa persetujuan, deployer sama dengan pengembang, perubahan darurat jadi jalan pintas, tak ada rollback |
| Uji umum | Sampel perubahan produksi dari **sistem sumber** (repositori, alat deploy), bukan dari daftar tiket saja (cari yang tak punya tiket); persetujuan dan uji; pemisahan tugas pengembangan dan rilis; perubahan darurat dan peninjauannya; rencana rollback; akses ke pipeline dan produksi ([[IT Service Management]], [[Audit TI - IT General Controls (akses perubahan operasi pengembangan)]]) |
| Bukti diminta | Daftar rilis dari alat deploy, tiket dan persetujuan, hasil uji, log pipeline, daftar akses deployer |

### 9. Privasi dan data
| Aspek | Isi |
|---|---|
| Tujuan kontrol | Data pribadi dikumpulkan, dipakai, disimpan, dan dihapus sesuai dasar dan tujuan yang sah; pemilik data punya kendali |
| Risiko | Pengumpulan berlebih, tak ada dasar pemrosesan, retensi tak dikelola, kebocoran, hak subjek data tak dilayani, pemrosesan oleh pihak ketiga tanpa kontrak |
| Uji umum | Inventaris dan pemetaan data pribadi; dasar pemrosesan dan persetujuan; penilaian dampak ([[Privacy by design RoPA dan DPIA]]); retensi dan penghapusan; akses dan penyamaran; permintaan subjek data; kontrak pemroses; penanganan kebocoran. Kriteria regulasi dari [[Regulasi PDP ITE dan PSTE]] dan catatan di dalamnya, setelah dicek `verified` |
| Bukti diminta | Register aktivitas pemrosesan, kebijakan retensi, log permintaan subjek, kontrak, DPIA, laporan insiden data |

### 10. Tinjauan awal sistem berbasis AI
Catatan: ini tinjauan awal, bukan program audit lengkap.
| Aspek | Isi |
|---|---|
| Tujuan kontrol | Penggunaan AI dikelola dengan tata kelola, data, dan pemantauan yang jelas |
| Risiko | Tak ada pemilik dan kebijakan, data latih bermasalah (kualitas, hak, bias), keluaran salah atau tak dapat dijelaskan, kebocoran data lewat layanan eksternal, ketergantungan vendor, pengubahan model tanpa kontrol, penggunaan tak sah ("shadow AI") |
| Uji umum | Inventaris sistem AI dan klasifikasi risiko; kebijakan dan peran; asal dan kualitas data; validasi dan uji sebelum rilis; pengawasan manusia untuk keputusan penting; pemantauan kinerja dan drift; kontrol perubahan model; perlindungan data dan perjanjian penyedia; jejak keputusan |
| Bukti diminta | Inventaris, dokumentasi model dan data, hasil validasi, log pemantauan, kontrak, hasil tinjau etika atau risiko |
| Rujukan kerangka | NIST AI RMF 1.0 (fungsi Govern, Map, Measure, Manage; sukarela), ISO/IEC 42001:2023 (sistem manajemen AI), dan panduan ITAF edisi 5 untuk audit AI/ML |

### Kegagalan umum
| Kegagalan | Pencegahan |
|---|---|
| Daftar periksa generik dipakai tanpa kriteria | Tetapkan kriteria dan lingkup tertulis per domain |
| Sampel diambil dari daftar auditee, bukan sistem sumber | Ambil populasi dari sistem, lalu cari yang tak tercatat |
| Hanya menguji dokumen | Minta bukti kejadian nyata (tiket, log, hasil latihan) |
| Menganggap cloud "aman karena penyedia" | Peta tanggung jawab, uji bagian pelanggan |
| Lingkup AI dijanjikan lebih dari yang bisa dibuktikan | Nyatakan tinjauan awal dan batasannya |

### Anti-pattern
Menyatakan domain "efektif" tanpa uji efektivitas; menguji produksi dengan teknik intrusif tanpa izin tertulis; mengaudit kontrol yang dirancang auditor sendiri; memakai laporan SOC tanpa membaca cakupan dan CUEC; meminta kredensial atau data sensitif mentah ke kertas kerja; menyalin pasal regulasi dari ingatan.

### Kapan jangan
- Butuh uji kontrol umum lintas sistem: [[Audit TI - IT General Controls (akses perubahan operasi pengembangan)]]. Butuh kontrol aplikasi dan IPE: [[Audit TI - kontrol aplikasi keandalan data dan laporan EUC analitik data]].
- Butuh merancang arsitektur atau kontrol: hub arsitektur dan rekayasa, bukan audit.
- Butuh pentest atau uji kerentanan teknis: itu jasa terpisah dengan izin dan aturan keterlibatan sendiri; auditor memakai hasilnya sebagai bukti.
- Bank atau penyelenggara sistem pembayaran: baca juga [[Audit TI bank dan penyelenggara sistem pembayaran - penunjuk regulasi]].

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| NIST SP 800-61 Rev 3 (3 April 2025) adalah profil komunitas CSF 2.0 untuk respons insiden dan menggantikan Rev 2 | cocok | https://www.nist.gov/news-events/news/2025/04/nist-revises-sp-800-61-incident-response-recommendations-and-considerations |
| NIST SP 800-53A Rev 5 (Januari 2022) memuat prosedur penilaian untuk kontrol SP 800-53 Rev 5 | cocok | https://csrc.nist.gov/news/2022/security-privacy-control-assessment-procedures |
| NIST mendefinisikan tiga model layanan cloud (SaaS, PaaS, IaaS) dengan batas kendali konsumen yang berbeda | cocok (ringkasan hasil pencarian; PDF tidak dibuka lagi) | https://nvlpubs.nist.gov/nistpubs/legacy/sp/nistspecialpublication800-145.pdf (via WebSearch) |
| NIST AI RMF 1.0: empat fungsi Govern, Map, Measure, Manage; sukarela | cocok (ringkasan hasil pencarian) | https://nvlpubs.nist.gov/nistpubs/ai/nist.ai.100-1.pdf (via WebSearch) |
| ISO/IEC 42001:2023 menetapkan persyaratan sistem manajemen AI | cocok (ringkasan hasil pencarian; halaman langsung 403 dan tidak ditembus) | https://www.iso.org/standard/42001 (via WebSearch) |
| ITAF edisi 5 (26 Feb 2026) menambah panduan audit AI/ML dan cakupan audit agile | cocok | https://www.isaca.org/about-us/newsroom/press-releases/2026/isaca-launches-future-ready-it-audit-framework-update-to-strengthen-digital-trust |
| Isi uji, risiko, dan bukti per domain (IAM, jaringan, database, cloud, proyek, perubahan, privasi, AI) | tak terverifikasi (praktik umum dan sintesis penulis, bukan klaim sumber resmi) | - |

Catatan ini rujukan metode, bukan opini audit atau nasihat hukum.

## Verifikasi (2026-11-05)
Nama, tahun, dan status standar yang dikutip dicek ke sumber resmi atau katalog. Isi praktik umum dalam catatan ditulis dari praktik umum, bukan dikutip dari standar.
- COBIT 2019: https://www.helpnetsecurity.com/2018/11/14/isaca-cobit-2019-framework/
- ISAE 3402: https://www.ifac.org/system/files/publications/files/basis-for-conclusions-isae.pdf
- ISO/IEC 27001:2022: https://www.kiwa.com/en/news/changes--to-isoiec-270012022/
- ISO/IEC 42001:2023: https://committee.iso.org/standard/42001
- ITAF 5: https://www.isaca.org/about-us/newsroom/press-releases/2026/isaca-launches-future-ready-it-audit-framework-update-to-strengthen-digital-trust
- NIST AI RMF 1.0: https://www.nist.gov/node/1731741
- NIST SP 800-53A Rev. 5: https://csrc.nist.gov/pubs/sp/800/53/a/r5/final
Untuk COBIT, ISAE 3402, dan ISO/IEC 27001 sumbernya sekunder yang konsisten; teks standarnya belum dibaca langsung.
