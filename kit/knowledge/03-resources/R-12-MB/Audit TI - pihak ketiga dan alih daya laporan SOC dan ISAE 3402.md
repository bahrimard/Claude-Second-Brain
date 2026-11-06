---
node_id: met-itaudit-pihak-ketiga-soc
node_para: resource
title: Audit TI - pihak ketiga dan alih daya, laporan SOC 1/2/3 dan ISAE 3402
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-06
summary: Keandalan atas penyedia layanan: hak audit dalam kontrak, penilaian vendor, SOC 1/2/3 dan ISAE 3402 (Type 1 lawan 2, CUEC, subservice, opini), cara memakai laporan, celah yang diuji sendiri, pemantauan.
part_of: [IT audit]
relates: [Audit TI - IT General Controls (akses perubahan operasi pengembangan), Audit TI - kontrol aplikasi keandalan data dan laporan EUC analitik data, Audit TI - program audit ringkas per domain, Audit TI - bukti prosedur sampling dan kertas kerja, Audit TI - temuan peringkat risiko laporan dan tindak lanjut, Audit TI bank dan penyelenggara sistem pembayaran - penunjuk regulasi, Manajemen risiko pihak ketiga dan alih daya TI, IT compliance, ISO 27001 2022 Annex A kontrol, POJK 11-POJK.03-2022 penyelenggaraan TI oleh bank umum]
---
## Inti
- **Alih daya tidak mengalihkan tanggung jawab**: organisasi tetap menjawab atas kontrol penopang proses penting.
- **Tiga sumber keyakinan**: hak audit (kontrak), laporan pihak independen (SOC, ISAE 3402), dan uji sendiri; jarang cukup satu.
- **SOC 1** untuk pelaporan keuangan pengguna; **SOC 2** untuk kriteria layanan tepercaya (keamanan, ketersediaan, integritas, kerahasiaan, privasi); **SOC 3** ringkas untuk umum.
- **Type 2** memberi bukti efektivitas sepanjang periode; **Type 1** hanya desain satu tanggal. Andalkan Type 2 yang mencakup periode kita.
- **Membaca laporan SOC adalah pekerjaan uji**: cek cakupan, periode, pengecualian, opini, CUEC, subservice.
- **CUEC adalah kontrol milik kita**; bila tak dijalankan, kontrol penyedia tak berguna.
- Kesimpulan keandalan penyedia milik auditor berwenang dan komite audit; ini rujukan metode.

## Detail
### Siklus pihak ketiga dan peran audit
| Tahap | Apa yang diperiksa auditor |
|---|---|
| Pemilihan dan uji tuntas | Penilaian risiko sebelum kontrak, kriteria kritikalitas, bukti yang diminta |
| Kontrak | Hak audit, SLA, kerahasiaan, subkontraktor, insiden, keluar (exit) |
| Onboarding | Akses awal, konfigurasi, pengaturan tanggung jawab bersama |
| Operasi dan pemantauan | Tinjauan kinerja, SOC tahunan, insiden, perubahan |
| Penghentian | Pengembalian dan penghapusan data, transisi layanan |
Pengelolaan risiko pihak ketiga sebagai program ada di [[Manajemen risiko pihak ketiga dan alih daya TI]]; di sini yang dibahas adalah sudut audit dan keandalan.

### Hak audit dalam kontrak
| Klausul yang dicari | Mengapa penting | Yang dicek auditor |
|---|---|---|
| Hak audit oleh pelanggan, auditor yang ditunjuk, dan regulator | Tanpa hak ini tak ada jalan memeriksa langsung | Teks klausul, siapa yang berhak, batasan |
| Ruang lingkup dan frekuensi, pemberitahuan | Menghindari sengketa saat audit | Apakah realistis dan pernah dipakai |
| Akses ke lokasi, sistem, data, dan personel | Bukti perlu akses nyata | Pembatasan (misalnya multi-tenant) dan solusinya |
| Subkontraktor (teruskan hak audit dan persetujuan) | Rantai layanan sering panjang | Daftar subkontraktor dan klausul turunan |
| Laporan independen (SOC, sertifikasi) sebagai pengganti sebagian | Efisien bila cakupan tepat | Cakupan sesuai layanan yang dipakai |
| Pelaporan insiden dan perubahan material | Organisasi harus bisa memenuhi kewajiban sendiri | Tenggat dan format ke pelanggan |
| Tindak lanjut temuan audit | Temuan butuh perbaikan terlacak | Mekanisme dan tenggat |
| Keluar dan pengembalian data | Menghindari ketergantungan | Format, jangka waktu, penghapusan |
Untuk bank dan penyelenggara sistem pembayaran, kewajiban klausul kontrak dengan penyedia jasa TI ditentukan regulasi; tunjuk lewat [[Audit TI bank dan penyelenggara sistem pembayaran - penunjuk regulasi]] dan [[POJK 11-POJK.03-2022 penyelenggaraan TI oleh bank umum]], jangan dari ingatan.

### Penilaian vendor
| Elemen | Isi |
|---|---|
| Tingkat (tiering) | Kritikalitas proses, sensitivitas data, ketergantungan, substitusi, konsentrasi |
| Bukti dasar | Kuesioner, kebijakan, sertifikat (periksa cakupan dan pernyataan penerapan, bukan hanya logo), laporan SOC, hasil uji penetrasi ringkas |
| Penilaian mendalam | Wawancara, tinjauan dokumen, kunjungan atau audit untuk vendor kritikal |
| Keputusan | Diterima, diterima dengan syarat (tindakan perbaikan), ditolak; dicatat dan disetujui |

### Keluarga laporan: SOC dan ISAE 3402
| Laporan | Standar dan subjek | Pembaca utama | Catatan |
|---|---|---|---|
| **SOC 1** | Pemeriksaan kontrol penyedia yang kemungkinan relevan bagi pengendalian internal atas pelaporan keuangan pengguna; dilakukan CPA di AS (AT-C 320) | Entitas pengguna dan auditor entitas pengguna | Untuk risiko keuangan; sering tidak membahas keamanan menyeluruh |
| **SOC 2** | Kontrol relevan bagi kriteria layanan tepercaya (keamanan, ketersediaan, integritas pemrosesan, kerahasiaan, privasi); AT-C 205 | Pelanggan dan mitra, termasuk auditor TI | Rinci, memuat deskripsi sistem dan hasil uji; sering dibagikan terbatas (lihat jejak verifikasi) |
| **SOC 3** | Kriteria yang sama dengan SOC 2 tetapi lebih ringkas | Umum, boleh disebarkan | **Tidak memuat detail uji**; tak cocok sebagai bukti rinci |
| **ISAE 3402** | Standar internasional IAASB untuk laporan keyakinan atas kontrol penyedia layanan yang relevan bagi pelaporan keuangan pengguna | Pengguna dan auditor mereka | Memakai Type 1 dan Type 2, selaras dengan ISA 402 untuk auditor pengguna |

**SSAE 18 dan ISAE 3402.** SSAE 18 adalah standar atestasi AICPA (rekodifikasi), dasar SOC 1 di AS; ISAE 3402 padanannya dari IAASB. Keduanya berfokus pada kontrol yang relevan bagi pelaporan keuangan pengguna. Pastikan standar mana yang dipakai penerbit laporan dan edisi berlakunya. Revisi SSAE terbaru dan draf paparan kriteria SOC 2 untuk 2027 menunjukkan bahwa edisi bisa berubah; catat edisi dan tanggal laporan.

### Type 1 lawan Type 2
| Aspek | Type 1 | Type 2 |
|---|---|---|
| Waktu | Pada satu tanggal | Sepanjang periode |
| Opini atas | Deskripsi sistem wajar dan kontrol dirancang memadai | Itu, ditambah kontrol beroperasi efektif sepanjang periode |
| Pengujian | Tidak menguji efektivitas operasi | Auditor layanan menguji kontrol sepanjang periode |
| Kegunaan bagi kita | Awal kerja sama; bukan dasar mengandalkan | Dasar mengandalkan, bila periode dan cakupan cocok |
| Keterbatasan | Tak ada bukti operasi | Hasil periode lalu tak otomatis berlaku untuk masa depan |
Catatan praktik: periode Type 2 yang sangat pendek mengurangi kegunaan; nilai alasannya (misalnya layanan baru) dan tambahkan prosedur sendiri.

### Cakupan, periode, dan opini
| Elemen | Pertanyaan |
|---|---|
| Cakupan sistem | Layanan, lokasi, platform, versi, dan tenant yang kita pakai ada di dalamnya? |
| Periode | Mencakup periode audit kita? Berapa lama jarak sampai sekarang? |
| Tujuan kontrol dan kriteria | Relevan dengan risiko kita? Ada kriteria yang tidak dimasukkan? |
| Hasil uji | Ada pengecualian atau deviasi? Apa respons manajemen penyedia? |
| Opini | Tidak dimodifikasi atau dimodifikasi (qualified)? Bila qualified, kontrol mana dan seberapa luas? |
| Auditor layanan | Siapa, independensi, kompetensi |
| Pernyataan manajemen | Ada tanda tangan dan pernyataan wajar? |
Opini yang dimodifikasi tidak berarti vendor otomatis tidak layak; artinya ada kontrol atau bagian yang tidak bisa diandalkan. Dampaknya ke kita dinilai auditor.

### CUEC dan organisasi subservice
| Konsep | Arti | Tindakan audit |
|---|---|---|
| **CUEC** (complementary user entity controls) | Kontrol yang diasumsikan penyedia dijalankan oleh pelanggan agar tujuan kontrol tercapai | Cari daftarnya, petakan ke kontrol kita, uji apakah dijalankan |
| **Subservice organization** | Penyedia lain yang dipakai penyedia utama | Cek apakah ada, apa perannya, metode pelaporan |
| **Metode carve-out** | Kontrol subservice dikeluarkan dari laporan; tinggal kontrol pemantauan penyedia utama atas subservice | Mintalah laporan subservice atau uji sendiri bagian itu |
| **Metode inclusive** | Kontrol subservice masuk dalam deskripsi dan pengujian | Cek ruang lingkup dan apakah subservice sama dengan yang dipakai |
| **Kontrol komplementer subservice** (CSOC) | Kontrol di sisi subservice yang diasumsikan oleh penyedia utama (istilah di konteks SOC 2) | Pastikan dicakup laporan atau diuji |

### Cara memanfaatkan laporan SOC (langkah praktis)
1. Pastikan jenis dan standar laporan sesuai kebutuhan (Type 2, kriteria relevan).
2. Cek penerbit laporan: kantor akuntan, independensi, kompetensi.
3. Cek **periode** dan jarak ke periode audit kita; bila ada jeda, minta surat penghubung (bridge letter) dari manajemen penyedia dan pertimbangkan prosedur tambahan.
4. Cek **cakupan** sistem terhadap layanan yang kita pakai.
5. Baca hasil uji dan **semua pengecualian**; nilai dampak terhadap kontrol yang kita andalkan.
6. Baca **opini**; bila dimodifikasi, jelaskan alasannya di kertas kerja.
7. Petakan **CUEC** ke kontrol kita dan **uji**.
8. Tangani **subservice**: carve-out berarti perlu keyakinan terpisah.
9. Bila data dari penyedia dipakai sebagai bukti, pastikan laporan menutup kontrol atas **akurasi dan kelengkapan** data itu, atau uji kompensasi di sisi kita ([[Audit TI - kontrol aplikasi keandalan data dan laporan EUC analitik data]]).
10. Dokumentasikan: laporan, periode, cakupan, kesimpulan, tindak lanjut. **Auditor pengguna tetap bertanggung jawab menilai bukti** dan tidak menyerahkannya pada auditor layanan.

### Celah yang perlu diuji sendiri
| Celah | Uji sendiri |
|---|---|
| CUEC belum dijalankan | Uji kontrol kita yang memenuhi CUEC |
| Subservice carve-out | Laporan subservice, atau uji kompensasi, atau catat batasan |
| Di luar cakupan (modul, lokasi, tenant) | Uji langsung atau tambah klausul audit |
| Periode tidak cocok | Bridge letter, wawancara perubahan, uji periode sisa |
| Konfigurasi sisi pelanggan | Uji konfigurasi tenant: IAM, enkripsi, log, backup (lihat peta tanggung jawab di [[Audit TI - program audit ringkas per domain]]) |
| Antarmuka dan data yang kita kirim ke penyedia | Rekonsiliasi dua ujung ([[Audit TI - kontrol aplikasi keandalan data dan laporan EUC analitik data]]) |
| Kontrol tidak diuji karena tak ada kejadian | Pertimbangkan uji alternatif atau skenario |
| Kontrol jauh dari risiko kita | Prosedur mandiri |
| Penyedia memakai AI atau komponen baru | Tanyakan dampak ke kontrol; AICPA memiliki panduan tanya-jawab tentang efek pemakaian AI penyedia pada pemeriksaan SOC 1 dan SOC 2 |

### Pemantauan berkelanjutan
| Aspek | Praktik |
|---|---|
| Kalender | Laporan SOC tahunan, bridge letter, sertifikat, tinjau kontrak |
| Indikator | Kinerja SLA, insiden, temuan SOC, perubahan kepemilikan atau subkontraktor, kondisi keuangan, berita |
| Pemicu penilaian ulang | Insiden besar, perubahan layanan atau lokasi, opini dimodifikasi, laporan terlambat |
| Rencana keluar | Alternatif vendor, pengembalian data, uji pemulihan |
| Registri | Daftar vendor, tier, tanggal laporan, CUEC, pemilik internal |
| Pelaporan | Ringkas ke komite audit atau manajemen risiko ([[Audit TI - temuan peringkat risiko laporan dan tindak lanjut]]) |

### Anti-pattern
Menerima sertifikat atau logo tanpa membaca cakupan; memakai SOC 3 sebagai bukti rinci; memakai Type 1 untuk mengandalkan kontrol operasi; menyimpan laporan tanpa memetakan CUEC; mengabaikan carve-out subservice; tak memeriksa periode dan jarak ke periode audit; menganggap opini bersih berarti semua risiko kita tertutup; auditor ikut merancang kontrol yang kemudian dijadikan dasar andalan.

### Kapan jangan
- Butuh program manajemen risiko pihak ketiga (kebijakan, tier, kuesioner): [[Manajemen risiko pihak ketiga dan alih daya TI]].
- Butuh merancang kontrak atau klausul hukum: legal dan penasihat hukum.
- Butuh keputusan regulasi untuk bank atau PJP: [[Audit TI bank dan penyelenggara sistem pembayaran - penunjuk regulasi]].
- Penyedia tidak punya laporan independen: uji sendiri atau gunakan hak audit; jangan menyimpulkan tanpa bukti.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| SOC 1 ditujukan bagi entitas pengguna dan auditor mereka, untuk kontrol yang kemungkinan relevan bagi pelaporan keuangan | cocok | https://www.aicpa-cima.com/topic/audit-assurance/audit-and-assurance-greater-than-soc-1 |
| Panduan SOC 1 AICPA mengacu pada AT-C 320 dan memuat metode inclusive dan carve-out untuk subservice | cocok | https://www.aicpa-cima.com/cpe-learning/publication/reporting-on-an-examination-of-controls-at-a-service-organization-relevant-to-user-entities-internal-control-over-financial-reporting-soc-1-guide |
| SOC 2 memakai kriteria layanan tepercaya (lima kategori); pemeriksaan SOC 2 di bawah AT-C 205 | cocok | https://www.aicpa-cima.com/cpe-learning/publication/soc-2-reporting-on-an-examination-of-controls-at-a-service-organization-relevant-to-security-availability-processing-integrity-confidentiality-or-privacy ; https://www.aicpa-cima.com/resources/download/tqa-section-9561-soc-examinations-effect-of-the-service-organizations-use-of-ai-on-soc1-and-soc2-examinations |
| SOC 3 mencakup area yang sama dengan SOC 2 dengan detail lebih sedikit, laporan penggunaan umum, boleh disebarkan | cocok | https://www.aicpa-cima.com/topic/audit-assurance/audit-and-assurance-greater-than-soc-3 |
| Istilah SOC berubah pada 2017 menjadi system and organization controls | cocok | https://www.aicpa-cima.com/resources/article/aicpa-system-and-organization-controls-communications-guidelines |
| Konsep CUEC, CSOC, metode inclusive lawan carve-out, jenis opini, bridge letter, dan SOC 3 dibahas sebagai bagian membaca laporan SOC 2 | cocok (hanya sebagai daftar topik; definisi tidak dijelaskan di laman) | https://www.aicpa-cima.com/cpe-learning/webcast/soc-2-report-walkthrough |
| SSAE 18 merekodifikasi SSAE 10 sampai 17; laporan SOC 2 ilustratif memenuhi SSAE 21 untuk laporan bertanggal 15 Juni 2022 atau sesudahnya | cocok | https://www.aicpa-cima.com/resources/download/aicpa-statement-on-standards-for-attestation-engagements-no-18 ; https://www.aicpa-cima.com/resources/download/illustrative-service-auditors-soc-2-r-type-2-report |
| AICPA menerbitkan draf paparan Kriteria SOC 2 yang diusulkan untuk 2027 (26 Okt 2026) | cocok | https://www.aicpa-cima.com/resources/landing/system-and-organization-controls-soc-suite-of-services |
| TQA AICPA 9561 membahas efek pemakaian AI oleh penyedia terhadap pemeriksaan SOC 1 dan SOC 2 (isi di balik login) | cocok (hanya keberadaan dan ruang lingkup) | URL TQA di atas |
| ISAE 3402: Type 1 = deskripsi dan desain pada tanggal tertentu; Type 2 = juga efektivitas sepanjang periode; auditor layanan wajib menguji sepanjang periode; bukti periode lalu tidak mengurangi pengujian; label type 1 dan 2 selaras ISA 402 | cocok (ringkasan hasil pencarian atas berkas IFAC; PDF tidak dibuka lagi) | https://www.ifac.org/_flysystem/azure-private/publications/files/B007%202013%20IAASB%20Handbook%20ISAE%203402_0.pdf (via WebSearch 2026-11-03) |
| Definisi rinci CUEC, carve-out, inclusive; periode Type 2 yang berguna biasanya minimal enam bulan; contoh opini qualified; tanggal berlaku ISAE 3402 | tak terverifikasi (terbaca hanya dari PDF sebelum larangan membaca PDF; tidak dihitung) | https://www.ifac.org/_flysystem/azure-private/publications/files/B007%202013%20IAASB%20Handbook%20ISAE%203402_0.pdf |
| Pertimbangan staf PCAOB: cek pengecualian cakupan SOC, uji CUEC, jarak waktu periode, dan kontrol atas akurasi dan kelengkapan data penyedia | tak terverifikasi (hanya terbaca dari PDF; pandangan staf, bukan standar) | https://assets.pcaobus.org/pcaob-dev/docs/default-source/documents/data-and-reports-spotlight.pdf |
| SSAE 18 / AT-C 320 setara fungsi dengan ISAE 3402 untuk fokus pelaporan keuangan | tak terverifikasi (tidak ada teks resmi yang terbuka untuk dibaca; PDF AICPA di balik login) | - |
| SOC 2 berstatus penggunaan terbatas (restricted use) | tak terverifikasi (hanya cuplikan hasil pencarian yang tak tegas; teks laporan di balik login) | - |
| Klausul kontrak yang dicari, langkah memakai laporan, celah uji sendiri, pemantauan | tak terverifikasi (praktik umum dan sintesis penulis) | - |

Catatan ini rujukan metode, bukan opini audit atau nasihat hukum.

## Verifikasi (2026-11-05): belum
Rujukan AICPA SOC 1, SOC 2, dan SOC 3 baru dikonfirmasi dari sumber sekunder. Halaman AICPA belum dibaca langsung.
Status `verified` tetap belum sampai alasan ini tertutup.

## Verifikasi (2026-11-06)
Kriteria: setiap standar yang dikutip dicek ke sumber resmi atau sumber sekunder yang konsisten. Isi praktik umum dalam catatan ditulis dari praktik umum, bukan dikutip dari standar.
- AICPA, 2017 Trust Services Criteria (revised points of focus 2022) - dikutip dari pernyataan AICPA: https://www.aicpa-cima.com/resources/download/2017-trust-services-criteria-with-revised-points-of-focus-2022
- ISAE 3402 (IAASB, 2009): https://www.ifac.org/system/files/publications/files/basis-for-conclusions-isae.pdf
