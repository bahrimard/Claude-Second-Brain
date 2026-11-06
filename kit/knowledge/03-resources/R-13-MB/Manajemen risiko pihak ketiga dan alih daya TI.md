---
node_id: met-itcomp-risiko-pihak-ketiga
node_para: resource
title: Manajemen risiko pihak ketiga dan alih daya TI
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-06
summary: Metode mengelola vendor dan alih daya TI: inventaris dan kritikalitas, uji tuntas, klausul kontrak, pemantauan, laporan SOC dan sertifikasi, konsentrasi, exit plan, dan penilaian layanan awan.
part_of: [IT compliance]
relates: [Audit TI - pihak ketiga dan alih daya laporan SOC dan ISAE 3402, IT compliance - program kepatuhan TI, Bukti kepatuhan kesiapan audit dan continuous compliance, Operasionalisasi kepatuhan pelindungan data pribadi, Standar industri yang sering diminta - PCI DSS SOC 2 NIST CSF ISO 27701 ISO 22301, IT compliance - kerangka kontrol terpadu dan pemetaan, Penunjuk - pemeriksaan laporan berkala dan komunikasi dengan regulator, Manajemen risiko berbasis ISO 31000, BCP dan DR (BIA RTO-RPO strategi latihan), Backend - keamanan data - klasifikasi enkripsi kunci dan siklus hidup, Matriks kewajiban lintas regulasi BI OJK PDP, POJK 11-POJK.03-2022 penyelenggaraan TI oleh bank umum (penyedia jasa TI), POJK 11-POJK.03-2022 penyelenggaraan TI oleh bank umum, PBI 10 2025 pengaturan industri sistem pembayaran, Juknis BI 1 2026 implementasi ketentuan industri sistem pembayaran, Keluarga standar ISO dan PCI DSS terkait]
---
## Inti
- **Risiko dialihkan, tanggung jawab tidak**: vendor mengambil pelaksanaan, bukan akuntabilitas terhadap regulator dan nasabah.
- **Mulai dari inventaris dan kritikalitas**, bukan kuesioner; vendor tak terdaftar tak bisa dinilai.
- **Intensitas mengikuti kritikalitas**: uji tuntas, kontrak, dan pemantauan naik seiring dampak kegagalan dan sensitivitas data.
- **Kontrak adalah kontrol**: SLA, hak audit, keamanan, data, subkontrak, insiden, dan exit tertulis sebelum layanan jalan.
- **Laporan SOC dan sertifikat bukti bantu, bukan jaminan**: baca cakupan, periode, pengecualian ([[Audit TI - pihak ketiga dan alih daya laporan SOC dan ISAE 3402]]).
- **Exit plan diuji di atas kertas**: data terambil dalam format terpakai, ada pengganti, layanan tak berhenti.
- **Kewajiban regulasi alih daya** dibaca dari catatan regulasi di kit (tabel di bawah); cek `verified`.

## Detail
### Siklus hidup pihak ketiga
| Tahap | Pertanyaan utama | Keluaran |
|---|---|---|
| 1. Identifikasi dan inventaris | Siapa saja yang menyentuh sistem, data, atau layanan kita? | Daftar vendor dengan pemilik bisnis |
| 2. Klasifikasi | Seberapa kritikal dan sensitif? | Tingkat kritikalitas |
| 3. Uji tuntas (due diligence) | Mampukah, amankah, patuhkah, stabilkah vendor ini? | Laporan penilaian dan keputusan pakai atau tidak |
| 4. Kontrak | Apa yang mengikat vendor? | Kontrak dengan klausul sesuai tingkat |
| 5. Onboarding | Akses dan integrasi dibuka seminimal mungkin | Akses terdokumentasi, konfigurasi diuji |
| 6. Pemantauan | Apakah layanan dan postur vendor tetap sehat? | Tinjauan berkala, metrik SLA, tiket temuan |
| 7. Perubahan dan insiden | Apa yang terjadi saat vendor berubah atau terkena insiden? | Prosedur eskalasi dan pemberitahuan |
| 8. Pengakhiran (exit) | Bagaimana keluar tanpa kehilangan data atau layanan? | Rencana keluar dijalankan, data dikembalikan atau dihapus, akses dicabut |

### Inventaris dan kritikalitas
| Atribut inventaris | Catatan |
|---|---|
| Nama, pemilik bisnis, pemilik hubungan | Pemilik bisnis bertanggung jawab atas risiko, bukan pengadaan |
| Layanan dan sistem yang disentuh | Termasuk integrasi API dan akses admin |
| Data yang diproses | Kategori: umum, pribadi, spesifik, kartu pembayaran, rahasia bank (rujuk [[Operasionalisasi kepatuhan pelindungan data pribadi]]) |
| Lokasi pemrosesan dan penyimpanan | Negara dan penyedia lanjutan (subkontraktor) |
| Kontrak dan masa berlaku | Tanggal perpanjangan dan hak keluar |
| Pengganti dan ketergantungan | Apakah ada alternatif, seberapa cepat beralih |

Contoh skala kritikalitas (usulan, sesuaikan):
| Tingkat | Ciri | Perlakuan |
|---|---|---|
| Kritikal | Kegagalan menghentikan layanan utama atau menyentuh data sensitif skala besar; sulit diganti | Uji tuntas mendalam, kontrak lengkap, tinjauan semesteran atau lebih sering, exit plan teruji, pelaporan ke komite |
| Penting | Dampak signifikan tetapi ada workaround | Uji tuntas standar, kontrak baku plus klausul keamanan, tinjauan tahunan |
| Standar | Dampak terbatas, data tidak sensitif | Kuesioner ringkas, kontrak baku, tinjauan saat perpanjangan |
| Rendah | Tak menyentuh sistem atau data | Pemeriksaan administratif |

Beberapa regulator menetapkan istilah sendiri seperti "penunjang kritikal"; samakan istilah internal dengan catatan regulasi dan kaitkan pemetaannya.

### Uji tuntas dan kuesioner
| Bidang | Contoh pertanyaan | Bukti yang diminta |
|---|---|---|
| Legal dan reputasi | Badan hukum sah, kepemilikan, perkara, sanksi | Dokumen legal, pemeriksaan publik |
| Keuangan dan keberlangsungan | Apakah vendor bertahan 3 sampai 5 tahun ke depan? | Laporan keuangan atau indikator stabilitas |
| Keamanan informasi | Kontrol akses, enkripsi, manajemen kerentanan, respons insiden | Laporan SOC, sertifikasi, ringkasan pentest, hasil kuesioner |
| Privasi dan data | Dasar pemrosesan, lokasi data, sub-prosesor, retensi dan penghapusan | Kebijakan privasi, perjanjian pemrosesan data, daftar sub-prosesor |
| Ketahanan | RTO dan RPO, uji DR, kapasitas | Laporan uji DR, SLA ketersediaan |
| Kepatuhan regulasi | Izin atau pendaftaran yang disyaratkan untuk jasanya | Salinan izin, bukti pendaftaran |
| Keamanan rantai pasok vendor | Siapa subkontraktor vendor? Siapa yang punya akses ke data kita? | Daftar subkontraktor |

Kuesioner panjang menghasilkan jawaban salinan-tempel. Gunakan kuesioner ringkas berbasis tingkat, dan minta bukti untuk jawaban yang paling berisiko. Kuesioner standar industri bisa dipakai bila vendor sudah punya (rujuk [[Standar industri yang sering diminta - PCI DSS SOC 2 NIST CSF ISO 27701 ISO 22301]]).

### Klausul kontrak
| Klausul | Isi yang diperiksa |
|---|---|
| Lingkup dan SLA | Layanan, ukuran, ambang, kompensasi, pelaporan berkala |
| Hak audit dan akses | Hak perusahaan dan regulator untuk menilai atau meminta bukti; hak meminta laporan independen |
| Keamanan | Kontrol minimum, standar yang diikuti, uji berkala, perbaikan kerentanan |
| Data | Kepemilikan, penggunaan terbatas pada tujuan, lokasi, enkripsi, pemisahan, retensi, pengembalian dan penghapusan |
| Pemrosesan data pribadi | Peran pengendali dan prosesor, instruksi tertulis, sub-prosesor harus disetujui, bantuan hak subjek |
| Subkontrak | Persetujuan, daftar, tanggung jawab tetap pada vendor, penerusan klausul |
| Notifikasi insiden | Batas waktu pemberitahuan ke perusahaan yang lebih cepat dari batas waktu perusahaan ke regulator, isi minimal, kontak 24 jam |
| Kelangsungan | Rencana BCP/DR vendor, uji bersama, RTO dan RPO |
| Regulator | Kerja sama dengan pemeriksaan regulator dan akses informasi |
| Perubahan | Pemberitahuan perubahan material (kepemilikan, lokasi, subkontraktor, arsitektur) |
| Exit | Bantuan transisi, format dan waktu pengembalian data, penghapusan terverifikasi, biaya |
| Tanggung jawab dan asuransi | Batas ganti rugi yang sepadan dengan risiko |

Batas waktu pemberitahuan insiden di kontrak harus diturunkan dari tenggat yang perusahaan pegang; baca tenggat itu dari catatan regulasi (lihat [[Matriks kewajiban lintas regulasi BI OJK PDP]]), jangan dari ingatan.

### Pemantauan berkelanjutan
| Aktivitas | Frekuensi (usulan) | Catatan |
|---|---|---|
| Metrik SLA dan insiden vendor | Bulanan | Tren, bukan hanya pelanggaran |
| Tinjauan laporan SOC dan sertifikat baru | Saat terbit atau tahunan | Periksa kesenjangan periode antar laporan |
| Penilaian ulang risiko | Sesuai tingkat | Lebih cepat bila ada insiden atau perubahan kepemilikan |
| Pemantauan sinyal eksternal | Berkelanjutan | Insiden publik, berita, sanksi, pelanggaran data |
| Tinjauan akses | Triwulanan atau sesuai kebijakan | Akun vendor dan integrasi |
| Tinjauan kontrak dan exit plan | Saat perpanjangan | Perubahan lingkup, pengganti baru |

### Memanfaatkan laporan SOC dan sertifikasi
| Pertanyaan | Mengapa penting |
|---|---|
| Jenis laporan apa (Type 1 atau Type 2) dan periodenya? | Type 2 menguji operasi sepanjang periode; Type 1 hanya rancangan pada satu titik |
| Sistem dan layanan mana yang tercakup? | Layanan yang kita pakai harus ada dalam cakupan |
| Apakah ada pengecualian atau opini bersyarat? | Pengecualian pada kontrol yang kita andalkan perlu tindak lanjut |
| Kontrol pelengkap sisi pelanggan (CUEC) apa yang harus kita jalankan? | Banyak vendor mengandalkan kita untuk sebagian kontrol |
| Apakah ada subservice organization yang dikecualikan (carve-out)? | Risiko mengalir ke sub-vendor |
| Seberapa baru? Ada celah periode? | Laporan lama atau berhenti tak mencakup kondisi sekarang |

Detail pembacaan laporan ada di [[Audit TI - pihak ketiga dan alih daya laporan SOC dan ISAE 3402]]. Sertifikat (misalnya ISO 27001) hanya bernilai bila cakupan dan Statement of Applicability sesuai; lihat [[Keluarga standar ISO dan PCI DSS terkait]].

### Konsentrasi dan ketergantungan
| Jenis konsentrasi | Gejala | Mitigasi |
|---|---|---|
| Vendor tunggal untuk fungsi kritikal | Tak ada alternatif cepat | Strategi dua sumber atau pengganti terdokumentasi, uji peralihan |
| Banyak layanan di satu penyedia awan atau satu wilayah | Satu gangguan menjatuhkan banyak sistem | Peta ketergantungan, desain multi-zona, DR lintas wilayah sesuai kebutuhan ([[BCP dan DR (BIA RTO-RPO strategi latihan)]]) |
| Sub-vendor bersama | Banyak vendor memakai penyedia yang sama | Minta daftar subkontraktor, petakan titik kegagalan bersama |
| Keterkaitan teknologi (lock-in) | Biaya keluar sangat tinggi | Format data terbuka, portabilitas, tinjauan arsitektur |

### Rencana keluar (exit plan)
| Elemen | Isi |
|---|---|
| Pemicu | Kegagalan layanan, pelanggaran, perubahan kepemilikan, perintah regulator, akhir kontrak |
| Jenis keluar | Terencana (akhir kontrak) dan darurat (vendor gagal mendadak) |
| Data | Format ekspor, volume, lama ekspor, verifikasi integritas, penghapusan di sisi vendor dengan bukti |
| Layanan pengganti | Vendor alternatif atau kapabilitas internal, estimasi waktu dan biaya |
| Akses dan kunci | Pencabutan akun, rotasi kredensial, pengembalian kunci enkripsi |
| Uji | Latihan di atas kertas tahunan untuk vendor kritikal; uji teknis sebagian (ekspor data) |
| Pemilik | Pemilik bisnis, bukan pengadaan |

### Penilaian layanan awan
| Bidang | Pertanyaan |
|---|---|
| Model tanggung jawab bersama | Kontrol mana yang dikelola penyedia, mana yang kita? Dokumentasikan per layanan |
| Lokasi dan kedaulatan data | Di mana data disimpan, direplikasi, dan dicadangkan? Cocokkan dengan aturan lokasi data di catatan regulasi |
| Enkripsi dan kunci | Siapa memegang kunci? Dukungan kunci milik pelanggan? |
| Akses penyedia | Siapa di sisi penyedia dapat mengakses data kita dan dengan kontrol apa? |
| Konfigurasi pelanggan | Salah konfigurasi di sisi pelanggan adalah penyebab umum insiden; pantau lewat pemindaian konfigurasi ([[Bukti kepatuhan kesiapan audit dan continuous compliance]]) |
| Ketahanan | Ketersediaan, SLA, opsi multi-zona, uji DR |
| Laporan dan sertifikasi penyedia | Ambil laporan yang berlaku untuk layanan yang kita pakai |
| Portabilitas dan exit | Format data, biaya egress, alat migrasi |

### Titik masuk regulasi alih daya di kit
Kewajiban dibaca dari catatan berikut; periksa `verified` dan status tiap catatan sebelum dipakai.
| Catatan | Apa yang dicari | Status verifikasi di catatan |
|---|---|---|
| [[POJK 11-POJK.03-2022 penyelenggaraan TI oleh bank umum]] | Blok kewajiban pihak penyedia jasa TI bagi bank umum | Lihat bidang `verified` di catatan |
| [[POJK 11-POJK.03-2022 penyelenggaraan TI oleh bank umum (penyedia jasa TI)]] | Pemanfaatan penyedia jasa TI oleh bank, relevan bagi platform supply chain financing yang bermitra dengan bank | Catatan berstatus draf dan hanya satu bab dibaca; cek sebelum mengandalkan |
| [[PBI 10 2025 pengaturan industri sistem pembayaran]] dan [[Juknis BI 1 2026 implementasi ketentuan industri sistem pembayaran]] | Alih daya dan penunjang kritikal bagi penyelenggara pembayaran | Lihat bidang `verified` di catatan |
| [[Matriks kewajiban lintas regulasi BI OJK PDP]] | Matriks lintas rezim, baris alih daya dan pihak ketiga | Catatan pemetaan buatan sendiri; bukan sumber hukum |

Apakah suatu aturan mengikat entitas tertentu adalah keputusan kepatuhan dan hukum. Untuk gadai saham, sumber yang tersedia di kit perlu dicari lewat hub domainnya; catatan ini tidak mengklaim ada aturan alih daya khusus di sana.

### Anti-pattern
- Kuesioner 300 pertanyaan yang dijawab "ya" semua dan tak pernah dibaca.
- Vendor kritikal tanpa pemilik bisnis; pengadaan menjadi satu-satunya penjaga.
- Menerima laporan SOC tanpa membaca pengecualian dan CUEC.
- Kontrak tanpa notifikasi insiden atau tanpa hak keluar.
- Tidak tahu subkontraktor vendor yang memegang data.
- Exit plan ada di folder tetapi tak pernah dibaca ulang.
- Menganggap penyedia awan "sudah aman sehingga konfigurasi bukan urusan kita".

### Kapan jangan
- Jangan memakai proses penuh untuk semua vendor; pisahkan tingkat agar tim tidak kewalahan.
- Jangan menandatangani kontrak vendor kritikal sebelum klausul keamanan, data, notifikasi, dan exit disetujui keamanan, kepatuhan, dan hukum.
- Jangan mengandalkan sertifikat sebagai pengganti uji tuntas pada vendor kritikal.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| Metode siklus hidup vendor, klasifikasi, klausul kontrak, exit plan, penilaian awan | tak terverifikasi (metode umum, bukan klaim bernomor) | - |
| Perbedaan Type 1 (rancangan, satu titik) dan Type 2 (operasi sepanjang periode) | tak terverifikasi (hanya ringkasan hasil pencarian atas materi AICPA; halaman penuh tak dibuka) | https://www.aicpa-cima.com/resources/download/illustrative-service-auditors-soc-2-r-type-2-report |
| Isi dan status kewajiban alih daya OJK dan BI | tak terverifikasi di catatan ini (sengaja ditunjuk ke catatan regulasi; periksa `verified` di sana) | - |
| Pasal, tenggat, dan angka regulasi | tidak dikutip (disengaja) | - |

Catatan ini rujukan metode, bukan nasihat hukum atau pernyataan kepatuhan; status patuh ditetapkan pejabat kepatuhan dan hukum.

## Verifikasi (2026-11-05): belum
Mengutip ISO 22301 yang belum pasti, dan PBI 10/2025 yang baru dikonfirmasi dari sumber sekunder (teks resmi di BI belum dibaca).
Status `verified` tetap belum sampai alasan ini tertutup.

## Verifikasi (2026-11-06)
Kriteria: setiap standar yang dikutip dicek ke sumber resmi atau sumber sekunder yang konsisten. Isi praktik umum dalam catatan ditulis dari praktik umum, bukan dikutip dari standar.
- ISO 22301:2019/Amd 1:2024 (status Current): https://www.iso.org/standard/88412.html
- ISO/IEC 27001:2022: https://www.kiwa.com/en/news/changes--to-isoiec-270012022/
- ISO/IEC 27701:2025: https://www.iso.org/standard/27701
- ISO 31000:2018: https://scc-ccn.ca/standardsdb/standards/8164398
- PBI 10/2025 dan POJK 11/2022 (catatan kit terverifikasi): catatan di 03-resources/R-24-MB dan R-23-MB
- PCI DSS v4.0.1 (11 Juni 2024): https://secureframe.com/blog/pci-dss-4.0.1
