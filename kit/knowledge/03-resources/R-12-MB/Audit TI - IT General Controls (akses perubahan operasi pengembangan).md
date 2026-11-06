---
node_id: met-itaudit-itgc
node_para: resource
title: Audit TI - IT General Controls (akses, perubahan, operasi, pengembangan)
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-05
summary: Pengujian ITGC: manajemen akses, perubahan, operasi TI, pengembangan dan akuisisi sistem; uji desain lawan efektivitas operasi, contoh uji per kontrol, kegagalan umum, dan dampaknya pada kontrol aplikasi.
part_of: [IT audit]
relates: [Audit TI - bukti prosedur sampling dan kertas kerja, Audit TI - perencanaan berbasis risiko scoping walkthrough dan RCM, Audit TI - kontrol aplikasi keandalan data dan laporan EUC analitik data, Audit TI - program audit ringkas per domain, Audit TI - temuan peringkat risiko laporan dan tindak lanjut, Secure SDLC - keamanan dalam siklus pengembangan, CI-CD dan manajemen rilis, BCP dan DR (BIA RTO-RPO strategi latihan), Siklus hidup IT service ujung ke ujung, IT Service Management, Git management, ISO 27001, ISO 27001 2022 Annex A kontrol]
---
## Inti
- **ITGC melindungi lingkungan aplikasi dan data**: akses, perubahan, operasi, pengembangan. **ITGC lemah membuat kontrol aplikasi dan laporan sistem tak andal.**
- **Uji desain dan uji efektivitas berbeda dan wajib**: desain menilai kontrol bila dijalankan; efektivitas menilai ia dijalankan sepanjang periode.
- **Pengujian dimulai dari populasi lengkap** (daftar pengguna, tiket, log job), baru sampel ([[Audit TI - bukti prosedur sampling dan kertas kerja]]).
- **Akses dan perubahan paling sering bermasalah**; mulai dari sana bila waktu terbatas.
- **Pemisahan tugas (SoD)** adalah kontrol inti: pegawai tak boleh menyetujui dan menjalankan hal yang sama.
- **Auditor tidak merancang atau memperbaiki kontrol**; selisih dilaporkan, perbaikan milik lini pertama, opini milik auditor berwenang.
- Asisten tidak menyatakan "ITGC efektif" tanpa bukti dan penugasan resmi.

## Detail
### Peta area ITGC
| Area | Tujuan kontrol | Kriteria tipikal |
|---|---|---|
| Manajemen akses | Hanya pengguna sah dengan hak minimal yang mengakses sistem dan data | Kebijakan akses, ISO 27001 ([[ISO 27001 2022 Annex A kontrol]]) |
| Manajemen perubahan | Perubahan sistem diotorisasi, diuji, disetujui, dan dicatat | Kebijakan perubahan, [[Siklus hidup IT service ujung ke ujung]] |
| Operasi TI | Sistem berjalan andal: job, backup, insiden, pemantauan | Prosedur operasi, [[BCP dan DR (BIA RTO-RPO strategi latihan)]] |
| Pengembangan dan akuisisi sistem | Sistem baru dibangun atau dibeli dan disebar dengan terkendali | Metodologi proyek, [[Secure SDLC - keamanan dalam siklus pengembangan]] |

Pada pemetaan kompetensi ISACA (CISA), area ini tersebar di domain akuisisi dan pengembangan sistem, operasi dan ketahanan bisnis, serta perlindungan aset informasi.

### Uji desain lawan efektivitas operasi
| Aspek | Uji desain | Uji efektivitas operasi |
|---|---|---|
| Pertanyaan | Kontrol memadai untuk risiko? | Kontrol berjalan sepanjang periode? |
| Cara | Walkthrough, inspeksi kebijakan dan konfigurasi, wawancara dikuatkan bukti | Sampel kejadian dari populasi periode; reperformance |
| Ukuran | Satu atau beberapa instance | Sesuai frekuensi dan risiko ([[Audit TI - bukti prosedur sampling dan kertas kerja]]) |
| Hasil | Kontrol dapat diandalkan secara desain atau ada celah | Tingkat penyimpangan; pengecualian dievaluasi |
| Jebakan | Menganggap kebijakan = kontrol berjalan | Mengambil sampel dari populasi yang tidak diuji kelengkapannya |

Contoh: kebijakan menyatakan "semua perubahan disetujui". Uji desain: apakah sistem tiket mengharuskan persetujuan sebelum deploy? Uji efektivitas: dari 25 perubahan produksi periode berjalan, berapa yang punya persetujuan sebelum deploy?

### Manajemen akses
| Kontrol | Uji desain | Contoh uji efektivitas | Kegagalan umum |
|---|---|---|---|
| Penyediaan akses (provisioning) | Ada permintaan, persetujuan pemilik, dan eksekusi terpisah | Dari pengguna baru periode: bukti permintaan dan persetujuan, hak sesuai peran | Hak diberikan tanpa persetujuan; peran lebih luas dari yang diminta |
| Pencabutan akses (pegawai keluar atau pindah) | Proses terhubung ke HR; target waktu | Bandingkan daftar keluar HR dengan akun aktif; ukur selang waktu | Akun yatim; akun layanan tak berpemilik |
| Tinjauan akses berkala | Frekuensi, pemilik, kelengkapan daftar | Periksa bukti tinjauan, daftar yang ditinjau lengkap (IPE), pencabutan benar dijalankan | Tinjauan formalitas; tidak ada tindak lanjut; daftar tidak lengkap |
| Akses istimewa (admin, root, DBA, akun darurat) | Daftar, justifikasi, pemantauan, mekanisme akses darurat | Daftar akun istimewa; aktivitas dipantau; persetujuan penggunaan akun darurat | Akun bersama; admin berlebihan; log tidak ditinjau |
| Autentikasi | Kebijakan kata sandi, MFA, kunci akun | Inspeksi konfigurasi langsung di sistem | Konfigurasi sebenarnya berbeda dari kebijakan |
| Pemisahan tugas (SoD) | Matriks peran bertentangan | Analisis peran per pengguna terhadap matriks | Pengguna memegang peran minta dan setuju; pengecualian tanpa kompensasi |

Contoh pasangan peran bertentangan: pembuat dan penyetuju pembayaran; pengembang dan deployer produksi; administrator basis data dan penyetuju akses basis data; pemilik data dan pengubah log. Detail pada aplikasi: [[Audit TI - kontrol aplikasi keandalan data dan laporan EUC analitik data]].

### Manajemen perubahan
| Kontrol | Uji desain | Contoh uji efektivitas | Kegagalan umum |
|---|---|---|---|
| Pencatatan dan otorisasi | Setiap perubahan produksi punya tiket dan persetujuan | Dari populasi perubahan (diuji kelengkapannya terhadap log deploy atau repositori), sampel dicek persetujuan sebelum deploy | Perubahan tanpa tiket; persetujuan setelah deploy |
| Pengujian dan persetujuan penerimaan | Ada bukti uji dan persetujuan pengguna | Periksa bukti UAT dan hasil | Bukti uji tidak ada |
| Pemisahan lingkungan dan tugas | Pengembang tidak mengubah produksi langsung | Periksa hak akses produksi dan pelaku deploy ([[CI-CD dan manajemen rilis]]) | Pengembang punya hak produksi; deploy oleh pembuat kode |
| Perubahan darurat | Jalur khusus dengan persetujuan susulan | Sampel perubahan darurat: persetujuan retroaktif, ulasan | Jalur darurat jadi kebiasaan |
| Kontrol versi dan kode | Cabang terlindungi, tinjauan kode ([[Git management]]) | Konfigurasi proteksi cabang, tinjauan wajib | Push langsung ke produksi |
| Perubahan konfigurasi dan patch | Ada proses dan jadwal | Sampel patch kritis: waktu penerapan | Patch tertunda tanpa penerimaan risiko |

Populasi perubahan paling sering tidak lengkap karena perubahan yang melewati sistem tiket tidak terlihat. Cocokkan dengan sumber independen seperti log deploy, riwayat repositori, atau log perubahan konfigurasi platform.

### Operasi TI
| Kontrol | Uji desain | Contoh uji efektivitas | Kegagalan umum |
|---|---|---|---|
| Backup dan restore | Jadwal, retensi, lokasi, uji restore | Bukti backup berhasil per sampel; bukti uji restore dan waktu terhadap sasaran pemulihan | Backup berjalan tapi tak pernah diuji pulih |
| Penjadwalan job | Pengaturan job, siapa yang bisa mengubah | Daftar perubahan jadwal; job gagal ditindaklanjuti | Job gagal tak dipantau; perubahan jadwal tanpa persetujuan |
| Manajemen insiden dan masalah | Proses klasifikasi, eskalasi, penutupan | Sampel insiden: waktu respons, eskalasi, akar masalah ([[Siklus hidup IT service ujung ke ujung]]) | Insiden besar tanpa tinjauan pasca-kejadian |
| Pemantauan dan log | Log penting terkumpul, alarm terdefinisi, ditinjau | Sampel alarm: ada tindakan; log tidak dapat diubah | Log ada tapi tidak ditinjau; retensi singkat |
| Kelangsungan usaha dan DR | Rencana dan uji berkala | Hasil uji, sasaran pemulihan tercapai ([[BCP dan DR (BIA RTO-RPO strategi latihan)]]) | Dokumen ada, uji tidak pernah dilakukan |
| Kapasitas dan ketersediaan | Pemantauan kapasitas | Laporan kapasitas dan tindakan | Reaktif saja |

### Pengembangan dan akuisisi sistem
| Kontrol | Uji desain | Contoh uji efektivitas | Kegagalan umum |
|---|---|---|---|
| Tata kelola proyek | Persetujuan bisnis, pemilik, anggaran | Dokumen persetujuan dan tinjauan tahap | Proyek jalan tanpa persetujuan gerbang |
| Persyaratan dan desain | Kebutuhan kontrol dan keamanan dicakup | Periksa dokumen persyaratan dan persetujuan | Kontrol ditambahkan setelah go-live |
| Pengujian | Rencana uji, UAT, uji keamanan | Hasil uji dan penutupan cacat | Pengujian tidak mencakup kontrol |
| Migrasi data | Rekonsiliasi sebelum dan sesudah | Bukti rekonsiliasi jumlah dan nilai | Rekonsiliasi tidak dilakukan |
| Persetujuan go-live | Kriteria dan persetujuan | Bukti persetujuan | Go-live tanpa persetujuan formal |
| Tinjauan pasca-implementasi | Ada dan dijalankan | Dokumen tinjauan | Tidak pernah dilakukan |
| Akuisisi dan pihak ketiga | Uji tuntas, kontrak, hak audit | Dokumen evaluasi ([[Audit TI - pihak ketiga dan alih daya laporan SOC dan ISAE 3402]]) | Pemilihan vendor tanpa evaluasi risiko |

Keamanan dalam siklus pengembangan: [[Secure SDLC - keamanan dalam siklus pengembangan]]. Bila penugasan berfokus pada proyek, rujuk [[Audit TI - program audit ringkas per domain]].

### Dampak defisiensi ITGC pada kontrol aplikasi dan laporan
| Kondisi ITGC | Implikasi bagi pengujian |
|---|---|
| Akses dan perubahan dikelola baik | Kontrol aplikasi otomatis dan konfigurasi dapat diandalkan; uji secara ringan (satu atau beberapa kasus), laporan sistem dapat dipakai dengan uji IPE yang wajar |
| Akses lemah (admin berlebihan, SoD) | Kontrol otomatis dan data mungkin diubah; perluas pengujian langsung atas kontrol dan data, atau cari kontrol kompensasi |
| Perubahan lemah | Konfigurasi dan logika bisa berubah di tengah periode; uji versi di setiap titik atau periksa riwayat perubahan |
| Operasi lemah | Risiko kehilangan data atau job gagal; periksa rekonsiliasi dan dampak pada hasil |
| Pengembangan lemah | Kontrol aplikasi baru mungkin tidak berfungsi; uji lebih dalam |

Kontrol kompensasi harus didefinisikan, dapat diuji, dan setara dalam menjawab risiko; tanpa itu, defisiensi tetap dilaporkan. Penilaian tingkat keparahan dan rating adalah wewenang auditor berwenang ([[Audit TI - temuan peringkat risiko laporan dan tindak lanjut]]).

### Anti-pattern
Menguji desain saja lalu menyimpulkan efektif; sampel dari daftar yang diberikan tanpa uji kelengkapan; menerima tangkapan layar yang dibuat pemilik sistem tanpa tanggal dan sumber; menguji ITGC tanpa memetakan aplikasi dan basis data yang bergantung padanya; menganggap ITGC yang efektif pada satu sistem berlaku pada semua; mengusulkan perbaikan lalu mengauditnya sendiri.

### Kapan jangan
- Pengujian logika bisnis aplikasi: [[Audit TI - kontrol aplikasi keandalan data dan laporan EUC analitik data]].
- Infrastruktur khusus (cloud, jaringan, basis data): [[Audit TI - program audit ringkas per domain]].
- Laporan penyedia layanan: [[Audit TI - pihak ketiga dan alih daya laporan SOC dan ISAE 3402]].
- Menyatakan sistem nyata efektif atau tidak efektif: itu opini auditor berwenang, bukan keluaran asisten.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| Domain CISA mencakup akuisisi dan pengembangan sistem, operasi dan ketahanan bisnis (manajemen perubahan dan patch, insiden, BCP dan DR), perlindungan aset informasi (identitas dan akses) | cocok (dari ringkasan hasil pencarian domain resmi) | https://www.isaca.org/credentialing/cisa/cisa-exam-content-outline |
| Keandalan informasi lebih tinggi bila berasal dari sistem dengan kontrol yang efektif (dasar logika dampak ITGC pada IPE) | cocok | https://www.theiia.org/globalassets/site/standards/editable-versions/globalinternalauditstandards_2024january9_editable.pdf (Standar 14.1) |
| IIA memiliki panduan perubahan TI (edisi ke-3), kontrol aplikasi, tata kelola TI, proyek TI | cocok (judul ada di theiia.org; isi tidak diperiksa) | https://www.theiia.org/globalassets/documents/content/articles/guidance/gtag/gtag-it-change-management/gtag_it_change_management_3rd-edition.pdf |
| Definisi ITGC, prosedur uji per kontrol, contoh sampel, kegagalan umum, matriks dampak | tak terverifikasi (praktik umum; tidak ada sumber resmi yang dibaca penuh) | - |
| Penerimaan kontrol kompensasi dan keparahan defisiensi | tak terverifikasi (metodologi organisasi; bukan klaim standar) | - |

## Verifikasi (2026-11-05)
Nama, tahun, dan status standar yang dikutip dicek ke sumber resmi atau katalog. Isi praktik umum dalam catatan ditulis dari praktik umum, bukan dikutip dari standar.
- ISAE 3402: https://www.ifac.org/system/files/publications/files/basis-for-conclusions-isae.pdf
- ISO/IEC 27001:2022: https://www.kiwa.com/en/news/changes--to-isoiec-270012022/
Untuk COBIT, ISAE 3402, dan ISO/IEC 27001 sumbernya sekunder yang konsisten; teks standarnya belum dibaca langsung.
