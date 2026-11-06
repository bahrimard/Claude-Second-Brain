---
node_id: met-itaudit-perencanaan-risk-based
node_para: resource
title: Audit TI - perencanaan berbasis risiko, scoping, walkthrough, dan RCM
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-05
summary: Semesta audit dan rencana tahunan berbasis risiko, perencanaan penugasan (lingkup, tujuan, program, sumber daya, jadwal), entry meeting, walkthrough, RCM, materialitas, dan perubahan lingkup.
part_of: [IT audit]
relates: [Audit TI - kerangka standar independensi dan kriteria, Audit TI - bukti prosedur sampling dan kertas kerja, Audit TI - IT General Controls (akses perubahan operasi pengembangan), Audit TI - temuan peringkat risiko laporan dan tindak lanjut, Manajemen risiko berbasis ISO 31000, IT compliance, Tata kelola risiko data dan privasi]
---
## Inti
- **Rencana tahunan berbasis risiko** dari semesta audit, dinilai bersama dewan dan manajemen senior, lalu dipilih sesuai sumber daya. Penilaian terdokumentasi dan diperbarui minimal setahun sekali.
- **Rencana dinamis**: berubah saat bisnis, risiko, sistem, atau regulasi berubah; penugasan berisiko tinggi yang tidak masuk rencana dikomunikasikan ke dewan.
- **Setiap penugasan dimulai dari pemahaman** strategi, risiko, dan kontrol yang ada, lalu tujuan, lingkup, dan program kerja tertulis dan disetujui sebelum pengujian.
- **Walkthrough dan RCM mengikat kontrol ke risiko**: yang diuji adalah kontrol kunci.
- **Lingkup boleh berubah jika tercatat dan disetujui.** Materialitas relatif terhadap konteks.
- Opini audit milik auditor berwenang dan komite audit; catatan ini menyajikan metode dan templat.

## Detail
### Semesta audit TI
| Kelompok | Contoh entitas |
|---|---|
| Tata kelola dan manajemen TI | Strategi TI, anggaran, manajemen risiko TI, portofolio proyek |
| Aplikasi bisnis | Aplikasi inti, pembayaran, pelaporan, HR, keuangan |
| Infrastruktur | Pusat data, cloud, jaringan, basis data, perangkat akhir |
| Proses TI | Akses, perubahan, operasi, insiden, backup, pengembangan |
| Keamanan siber | Identitas, endpoint, pemantauan, respons insiden, kerentanan |
| Pihak ketiga | Penyedia cloud, outsourcing, layanan pembayaran |
| Proyek dan perubahan besar | Migrasi, implementasi sistem, integrasi |
| Kelangsungan usaha | BCP dan DR ([[BCP dan DR (BIA RTO-RPO strategi latihan)]]) |

Semesta dicatat dengan pemilik, sistem pendukung, tanggal audit terakhir, dan temuan terbuka. Perbarui saat sistem baru, pemutusan layanan, atau akuisisi.

### Menilai risiko untuk rencana tahunan
| Faktor | Pertanyaan | Contoh skala |
|---|---|---|
| Dampak bisnis | Seberapa kritis proses dan datanya? | 1 sampai 5 |
| Kompleksitas dan perubahan | Banyak integrasi, baru diubah atau dimigrasikan? | 1 sampai 5 |
| Riwayat | Temuan lalu, insiden, hasil audit sebelumnya | 1 sampai 5 |
| Waktu sejak audit terakhir | Sudah berapa lama tidak dicek? | 1 sampai 5 |
| Eksposur regulasi | Kewajiban regulator atau kontrak | 1 sampai 5 |
| Ketergantungan pihak ketiga | Apakah proses dikelola pihak luar? | 1 sampai 5 |
| Kematangan kontrol | Apakah lini pertama dan kedua mapan? | 1 sampai 5 |

Skor dikalikan atau dijumlahkan sesuai metodologi tertulis (skala di atas hanya contoh); hasil diurutkan, lalu dipilih berdasarkan sumber daya. Sertakan masukan dewan dan manajemen senior, kerangka manajemen risiko perusahaan ([[Manajemen risiko berbasis ISO 31000]]), dan penilaian lini kedua. Standar audit internal mensyaratkan rencana mempertimbangkan cakupan tata kelola TI, risiko fraud, dan area berisiko tinggi lainnya. Cakupan lintas tahun ("siklus") dicatat agar area berisiko menengah tidak terlewat selamanya.

### Perencanaan penugasan
| Langkah | Isi | Keluaran |
|---|---|---|
| Pahami konteks | Mengapa penugasan ada di rencana; permintaan pemangku kepentingan; audit lalu | Catatan latar |
| Tetapkan tujuan | Sasaran spesifik yang ingin dicapai, termasuk yang diwajibkan regulasi | Tujuan tertulis |
| Tetapkan lingkup | Aktivitas, lokasi, proses, sistem, komponen, periode, dan yang dikecualikan | Lingkup tertulis |
| Identifikasi kriteria | Kebijakan, regulasi, kerangka yang menjadi tolok ukur ([[Audit TI - kerangka standar independensi dan kriteria]]) | Daftar kriteria |
| Penilaian risiko penugasan | Risiko signifikan, risiko fraud, prioritas | Risiko dan kontrol yang diuji |
| Susun program audit | Kriteria per sasaran, tugas, metodologi dan alat, penanggung jawab | Program disetujui kepala audit |
| Sumber daya | Jenis dan jumlah orang, keahlian TI, alat (CAAT) | Penugasan tim |
| Jadwal | Periode kerja lapangan, tenggat bukti, tinjauan, draf, laporan | Rencana waktu |

Contoh format program audit (satu baris per langkah):

| Kolom | Isi |
|---|---|
| Sasaran | Apa yang dipastikan |
| Risiko | Risiko yang dikendalikan |
| Kontrol | Kontrol kunci (ID dari RCM) |
| Kriteria | Dasar penilaian |
| Prosedur | Langkah pengujian dan alat |
| Populasi dan sampel | Sumber, periode, ukuran ([[Audit TI - bukti prosedur sampling dan kertas kerja]]) |
| Pelaksana dan tanggal | Siapa mengerjakan, kapan, siapa meninjau |
| Referensi kertas kerja | Lokasi bukti |

### Notifikasi dan entry meeting
- **Notifikasi tertulis** ke pemilik proses: tujuan, lingkup, jadwal, permintaan data awal (PBC list: dokumen dan akses yang dibutuhkan), kontak, dan pembatasan akses.
- **Entry meeting**: menjelaskan tujuan, lingkup, kriteria, metode pengujian, jadwal, protokol komunikasi dan eskalasi, kebutuhan akses baca ke sistem. Tujuan, lingkup, dan waktu dikomunikasikan ke manajemen, begitu pula perubahannya.
- **Permintaan data** spesifik: periode, format, sumber sistem, siapa yang mengeluarkan laporan. Hindari "kirim semua log"; minta sesuai kebutuhan pengujian untuk membatasi data sensitif.
- **Konfirmasi akses**: akun baca saja dibuat untuk auditor, tanpa hak ubah; akses diminta lewat prosedur normal dan dicatat.

### Pemahaman proses dan walkthrough
| Langkah | Tujuan |
|---|---|
| Kumpulkan dokumen | Kebijakan, SOP, diagram alir, arsitektur, daftar sistem |
| Wawancara pemilik dan pelaksana | Memahami proses sebagaimana dijalankan |
| Walkthrough satu transaksi dari awal sampai akhir | Memastikan proses nyata sesuai gambaran: ikuti satu contoh dari pemicu sampai pencatatan |
| Identifikasi titik kontrol | Kontrol manual, otomatis, dan bergantung TI |
| Catat perbedaan | Proses tertulis lawan nyata; sistem yang tidak terdaftar |
| Konfirmasi hasil | Pemilik proses menyetujui pemahaman (bukan menyetujui temuan) |

Walkthrough bukan pengujian efektivitas; ia membuktikan kontrol ada dan dipahami. Pengujian efektivitas memakai sampel yang lebih besar ([[Audit TI - IT General Controls (akses perubahan operasi pengembangan)]]).

### Penilaian risiko dan kontrol: RCM
RCM (risk-control matrix) memetakan risiko ke kontrol dan ke pengujian.

| Kolom | Isi |
|---|---|
| ID risiko | R-01 dan seterusnya |
| Risiko | Apa yang bisa salah dan dampaknya |
| ID kontrol | C-01 |
| Deskripsi kontrol | Siapa, apa, kapan, bukti apa |
| Jenis | Pencegahan atau deteksi; manual, otomatis, atau bergantung TI |
| Frekuensi | Harian, bulanan, per kejadian |
| Pemilik | Peran, bukan nama pribadi pada catatan ini |
| Kontrol kunci | Ya atau tidak |
| Pengujian desain | Prosedur dan hasil (kesimpulan oleh auditor berwenang) |
| Pengujian efektivitas operasi | Prosedur, sampel, hasil |
| Kriteria | Dasar penilaian |

Kontrol kunci dipilih bila menjawab risiko signifikan secara langsung, tidak ada kontrol alternatif yang lebih baik, dan dapat diuji. Hindari menguji kontrol yang berlebihan: lebih banyak pengujian tidak otomatis lebih kuat.

### Materialitas dan signifikansi
Materialitas, kompleksitas, dan signifikansi risiko bersifat relatif: suatu hal bisa material di tingkat aktivitas tetapi tidak di tingkat organisasi. Gunakan pedoman tertulis di metodologi (mis. dampak finansial, dampak regulasi, kehilangan data, gangguan layanan) dan terapkan konsisten antar penugasan. Pada audit TI, signifikansi biasanya dinilai dari data dan proses yang terdampak, bukan dari sistemnya sendiri.

### Perubahan lingkup
| Pemicu | Tindakan |
|---|---|
| Bukti menunjukkan risiko baru | Catat, ubah tujuan atau lingkup, minta persetujuan kepala audit, informasikan manajemen |
| Pembatasan lingkup (akses atau data tidak diberikan, sumber daya kurang) | Bahas dengan manajemen untuk penyelesaian; jika gagal, eskalasi ke dewan sesuai metodologi |
| Pengujian memerlukan bukti tambahan | Sesuaikan program kerja, setujui sebelum dilaksanakan |
| Waktu habis | Laporkan keterbatasan, jangan menyimpulkan di luar bukti |

### Anti-pattern
Rencana tahunan disalin dari tahun lalu tanpa penilaian risiko; lingkup "seluruh TI"; program audit berisi daftar periksa yang tidak terkait risiko; walkthrough dianggap pengujian efektivitas; mengubah lingkup tanpa dokumen; permintaan data tanpa batas; tidak melibatkan pemilik proses di entry meeting; semua kontrol diuji tanpa memilah kontrol kunci.

### Kapan jangan
- Pengujian teknis: [[Audit TI - IT General Controls (akses perubahan operasi pengembangan)]], [[Audit TI - kontrol aplikasi keandalan data dan laporan EUC analitik data]].
- Manajemen risiko perusahaan: [[Manajemen risiko berbasis ISO 31000]]; auditor memakai hasilnya, tidak memilikinya.
- Penugasan konsultasi yang ringan: kerangka lebih ringan boleh, sesuai kesepakatan ([[Audit TI - kerangka standar independensi dan kriteria]]).

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| Rencana berbasis penilaian terdokumentasi atas strategi, sasaran, risiko; minimal tahunan; mempertimbangkan tata kelola TI dan risiko fraud; dinamis; dilaporkan dampak keterbatasan sumber daya ke dewan (Standar 9.4) | cocok | https://www.theiia.org/globalassets/site/standards/editable-versions/globalinternalauditstandards_2024january9_editable.pdf |
| Perencanaan penugasan: pemahaman aktivitas, risiko, kriteria, tujuan, lingkup, sumber daya, program kerja, persetujuan kepala audit, komunikasi tujuan, lingkup, waktu (Standar 13.1 sampai 13.6) | cocok | PDF GIAS di atas |
| Pembatasan lingkup dibahas dengan manajemen dan dieskalasi ke dewan; perubahan disetujui kepala audit | cocok | PDF GIAS di atas |
| Materialitas dan signifikansi bersifat relatif terhadap konteks (Standar 4.2) | cocok | PDF GIAS di atas |
| Format RCM, skala risiko, notifikasi dan entry meeting, walkthrough, PBC list | tak terverifikasi (praktik umum, bukan klaim standar) | - |
| Istilah audit universe | tak terverifikasi (istilah praktik; teks GIAS yang dibaca tidak memakainya) | - |

## Verifikasi (2026-11-05)
Nama, tahun, dan status standar yang dikutip dicek ke sumber resmi atau katalog. Isi praktik umum dalam catatan ditulis dari praktik umum, bukan dikutip dari standar.
- GIAS: https://www.theiia.org/en/content/communications/press-releases/2025/january/the-iia-celebrates-the-effective-date-of-the-global-internal-audit-standards/
- ISO 31000:2018: https://scc-ccn.ca/standardsdb/standards/8164398
Untuk COBIT, ISAE 3402, dan ISO/IEC 27001 sumbernya sekunder yang konsisten; teks standarnya belum dibaca langsung.
