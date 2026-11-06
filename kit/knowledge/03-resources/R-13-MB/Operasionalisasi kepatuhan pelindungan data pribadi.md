---
node_id: met-itcomp-privasi-operasional
node_para: resource
title: Operasionalisasi kepatuhan pelindungan data pribadi
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-06
summary: Cara menjalankan kepatuhan PDP sehari-hari: RoPA, DPIA, dasar pemrosesan, hak subjek, insiden, peran pelindungan data, transfer lintas negara, pihak ketiga, retensi. Kewajiban dibaca dari catatan regulasi.
part_of: [IT compliance]
relates: [Privacy by design RoPA dan DPIA, Ringkasan kewajiban PDP ITE dan PSTE untuk perancang sistem keuangan, Regulasi PDP ITE dan PSTE, UU 27 2022 pelindungan data pribadi, PP 33 2026 peraturan pelaksanaan UU PDP, Perpres Lembaga PDP (pembentukan lembaga pengawas UU PDP), Tata kelola data berbasis DAMA-DMBOK, IT compliance - register kewajiban dan perubahan regulasi, Manajemen risiko pihak ketiga dan alih daya TI, Bukti kepatuhan kesiapan audit dan continuous compliance, Standar industri yang sering diminta - PCI DSS SOC 2 NIST CSF ISO 27701 ISO 22301, IT compliance - program kepatuhan TI, Backend - keamanan data - klasifikasi enkripsi kunci dan siklus hidup, Metode arsip rotasi dan siklus hidup data, DBA - respons insiden database dan pemulihan, Matriks kewajiban lintas regulasi BI OJK PDP]
---
## Inti
- **Metode, bukan isi kewajiban**: pasal dari [[Ringkasan kewajiban PDP ITE dan PSTE untuk perancang sistem keuangan]] dan [[Regulasi PDP ITE dan PSTE]], masuk [[IT compliance - register kewajiban dan perubahan regulasi]].
- **Status sumber belum final**: ringkasan belum `verified`, teks PP 33/2026 belum terbaca, lembaga pengawas belum ada.
- **RoPA adalah tulang punggung** ([[Privacy by design RoPA dan DPIA]]).
- **Hak subjek dan insiden adalah proses berjam**: SLA internal lebih ketat dari tenggat hukum.
- **Pihak ketiga tetap tanggung jawab kita** ([[Manajemen risiko pihak ketiga dan alih daya TI]]).
- **Konflik aturan atau tafsir** tidak diputuskan tim teknis; catat sebagai keputusan terbuka, pakai batas terketat.
- **Penentuan "patuh"** milik pejabat kepatuhan dan hukum.

## Detail
### Peta kewajiban ke proses operasional
Kolom "Baca di" menunjuk tema pada tabel kewajiban di [[Ringkasan kewajiban PDP ITE dan PSTE untuk perancang sistem keuangan]]; jangan menyalin isinya ke sini.
| Proses operasional | Baca di (tema) | Pemilik tipikal | Bukti utama |
|---|---|---|---|
| RoPA | Dasar pemrosesan; Pengendali dan prosesor | Pemilik proses bisnis, dikoordinasi fungsi pelindungan data | RoPA berversi, tanggal tinjauan |
| DPIA | DPIA | Pemilik proses bisnis dibantu keamanan dan pelindungan data | Laporan DPIA, keputusan, rencana mitigasi |
| Dasar pemrosesan dan persetujuan | Dasar pemrosesan | Pemilik produk dan hukum | Teks persetujuan berversi, catatan persetujuan per pengguna |
| Hak subjek data | Hak subjek | Fungsi pelindungan data dan tim layanan | Log permintaan, bukti verifikasi, bukti respons |
| Insiden dan pemberitahuan | Notifikasi kegagalan | Tim respons insiden, keamanan, hukum | Linimasa insiden, draf dan bukti kirim notifikasi |
| Peran pelindungan data | DPO | Direksi, hukum | Surat penunjukan, uraian tugas, bukti independensi |
| Transfer lintas negara | Transfer lintas negara | Hukum, arsitektur, pengadaan | Peta transfer, dasar transfer per aliran |
| Pemrosesan oleh pihak ketiga | Pengendali dan prosesor | Pemilik vendor | Kontrak dan daftar sub-prosesor |
| Retensi dan penghapusan | Retensi dan penghapusan | Pemilik data, tim platform | Jadwal retensi, log penghapusan |

### RoPA (pencatatan aktivitas pemrosesan)
| Kolom | Isi |
|---|---|
| Aktivitas dan tujuan | Apa yang dilakukan dan untuk apa |
| Kategori subjek dan data | Termasuk data spesifik; tandai data keuangan pribadi |
| Dasar pemrosesan | Satu dasar per tujuan; rujuk ke catatan regulasi untuk daftar dasar yang berlaku |
| Sumber data | Dari subjek langsung, dari pihak lain, dari sistem mana |
| Penerima dan pihak ketiga | Termasuk prosesor dan sub-prosesor |
| Transfer lintas negara | Negara, dasar, mekanisme |
| Retensi | Masa simpan dan pemicu penghapusan |
| Keamanan | Rujukan ke kontrol (enkripsi, akses, log) |
| Sistem dan pemilik | Aplikasi, basis data, pemilik bisnis |
| Status DPIA | Perlu atau tidak, rujukan laporan |
| Tanggal tinjauan | Tinjauan saat ada perubahan atau minimal berkala |

Cara membangun: mulai dari katalog sistem dan inventaris data ([[Tata kelola data berbasis DAMA-DMBOK]]), wawancara pemilik proses, lalu cocokkan dengan aliran data nyata (log API, skema basis data), bukan hanya dengan pengakuan.

### Dasar pemrosesan dan persetujuan
| Praktik | Catatan |
|---|---|
| Satu tujuan, satu dasar | Persetujuan tidak ditumpuk pada banyak tujuan |
| Bukti persetujuan | Siapa, kapan, versi teks, tujuan, saluran; mudah ditarik kembali |
| Pembaruan tujuan | Perubahan tujuan memicu tinjauan dasar dan, bila perlu, persetujuan baru |
| Pemisahan | Persetujuan pemasaran terpisah dari persetujuan layanan inti ([[Digital marketing - kepatuhan privasi dan etika (penunjuk ke regulasi)]]) |
| Dasar selain persetujuan | Dicatat dan dipertanggungjawabkan hukum; jangan memakai "kepentingan sah" tanpa penilaian tertulis, dan cek status sumber regulasinya |

### Alur permintaan hak subjek data
| Langkah | Isi | Bukti |
|---|---|---|
| 1. Penerimaan | Kanal tunggal terdaftar (formulir, email khusus, aplikasi); tiket dibuat otomatis, jam mulai tercatat | Tiket |
| 2. Verifikasi identitas | Proporsional dengan sensitivitas; jangan meminta data lebih dari perlu | Catatan verifikasi |
| 3. Klasifikasi | Jenis hak sesuai daftar di catatan regulasi (misalnya akses, perbaikan, penarikan persetujuan, pembatasan, penghapusan) | Kategori di tiket |
| 4. Pencarian data | Tim platform menelusuri semua sistem dari RoPA, termasuk replika, log, dan pihak ketiga | Hasil telusur per sistem |
| 5. Keputusan | Hukum menilai pengecualian (kewajiban retensi sektor keuangan, rahasia bank, penegakan hukum) | Keputusan tertulis |
| 6. Pelaksanaan | Eksekusi teknis; penghapusan sampai backup mengikuti jadwal yang diumumkan | Log eksekusi |
| 7. Respons | Jawaban kepada subjek dalam bahasa jelas, dalam tenggat internal | Salinan respons |
| 8. Penutupan dan pelaporan | Metrik: jumlah, waktu rata-rata, penolakan dan alasannya | Laporan berkala |

Tenggat hukum dibaca dari catatan regulasi; tetapkan SLA internal lebih pendek agar ada ruang kerja. Hak yang bertabrakan dengan kewajiban retensi aturan sektor keuangan adalah keputusan hukum per kasus.

### Insiden dan pemberitahuan kebocoran
| Elemen | Praktik |
|---|---|
| Penerima notifikasi | Tidak hanya subjek dan lembaga PDP: bisa juga regulator sektoral dan penegak hukum. Susun matriks penerima dan tenggat dari [[Matriks kewajiban lintas regulasi BI OJK PDP]] dan catatan terkait ([[Penunjuk - pemeriksaan laporan berkala dan komunikasi dengan regulator]]) |
| Pemicu | Definisi "kegagalan pelindungan data pribadi" ditulis di runbook; keraguan mengarah ke eskalasi, bukan ke penundaan |
| Linimasa | Jam "diketahui" dicatat; keputusan klasifikasi dicatat dengan siapa dan kapan |
| Isi notifikasi | Disusun dari templat yang diperiksa hukum; fakta yang belum pasti ditandai belum pasti |
| Peran | Komandan insiden, keamanan, hukum, humas, pelindungan data; pemilik keputusan notifikasi jelas |
| Pihak ketiga | Kontrak vendor memuat kewajiban memberi tahu kita lebih cepat daripada tenggat kita |
| Pasca insiden | Tinjauan akar masalah, perbaikan, pembaruan RoPA dan DPIA ([[DBA - respons insiden database dan pemulihan]]) |
| Latihan | Simulasi tahunan dengan skenario pemberitahuan multi-penerima |

Bila catatan regulasi memuat tenggat yang berbeda untuk penerima yang sama, itu keputusan terbuka untuk kepatuhan dan hukum (cek bagian "yang belum terkonfirmasi" di catatan regulasi); pakai yang terketat sampai ada keputusan.

### Peran pejabat atau pengelola pelindungan data
| Aspek | Praktik |
|---|---|
| Penunjukan | Dasar dan kriteria penunjukan dibaca dari catatan regulasi; apakah wajib adalah penilaian hukum, termasuk bagi penyelenggara jasa keuangan |
| Independensi | Tidak menilai pekerjaannya sendiri; akses langsung ke direksi |
| Tugas | Memberi nasihat, memantau kepatuhan, menangani DPIA, menjadi kontak otoritas dan subjek |
| Sumber daya | Waktu, anggaran, dan akses ke RoPA dan sistem |
| Konflik kepentingan | Hindari merangkap kepala TI atau kepala pemasaran |
| Hubungan dengan kepatuhan | Cantumkan di RACI program ([[IT compliance - program kepatuhan TI]]) |

### Transfer data lintas negara
| Langkah | Isi |
|---|---|
| Peta aliran | Dari RoPA dan peta sistem: aliran mana yang keluar yurisdiksi, termasuk akses dukungan vendor dari luar negeri dan cadangan awan |
| Dasar transfer | Per aliran, dasar dibaca dari catatan regulasi (ada beberapa rumusan di rezim berbeda) |
| Aturan lokasi data sektor | Pusat data dan DRC bagi bank dan penyelenggara pembayaran punya aturan sendiri; baca di catatan OJK dan BI |
| Kontrak dan kontrol teknis | Klausul, enkripsi, pembatasan akses, pencatatan |
| Keputusan | Kepatuhan dan hukum menyetujui; catat di register |

### Pemrosesan oleh pihak ketiga
| Praktik | Catatan |
|---|---|
| Peran | Tentukan pengendali, prosesor, atau pengendali bersama per hubungan |
| Perjanjian pemrosesan | Instruksi tertulis, keamanan, sub-prosesor, bantuan hak subjek, notifikasi insiden, penghapusan atau pengembalian |
| Sub-prosesor | Daftar dan persetujuan perubahan |
| Pemantauan | Tinjauan berkala sesuai kritikalitas ([[Manajemen risiko pihak ketiga dan alih daya TI]]) |

### Retensi dan penghapusan
| Praktik | Catatan |
|---|---|
| Jadwal retensi per kategori data | Dasarnya adalah kewajiban retensi sektor keuangan, pajak, dan perjanjian; masa dibaca dari register kewajiban. Kewajiban menyimpan dan kewajiban menghapus harus didamaikan lewat keputusan hukum |
| Pemicu penghapusan | Tujuan selesai, penarikan persetujuan, masa simpan habis |
| Cakupan penghapusan | Basis data utama, replika, indeks pencarian, cache, backup (sesuai jadwal rotasi), data analitik, vendor ([[Metode arsip rotasi dan siklus hidup data]]) |
| Bukti | Log penghapusan, laporan berkala; penghapusan yang gagal masuk tiket |
| Anonimisasi | Hanya bila benar-benar tak dapat diidentifikasi ulang; kajian oleh pelindungan data |

### Metrik program privasi
| Metrik | Gunanya |
|---|---|
| Persentase proses dengan RoPA terkini | Cakupan |
| DPIA tuntas sebelum rilis fitur berisiko tinggi | Privacy by design berjalan |
| Waktu rata-rata penanganan hak subjek | Keandalan alur |
| Insiden data pribadi dan waktu klasifikasi | Kesiapan respons |
| Vendor pemroses data dengan perjanjian pemrosesan | Kontrol pihak ketiga |
| Data kedaluwarsa yang belum dihapus | Kepatuhan retensi |

### Anti-pattern
- RoPA dibuat sekali untuk audit lalu tak diperbarui.
- Persetujuan "satu kotak untuk semua tujuan" dan tanpa bukti versi.
- Alur hak subjek manual lewat email pribadi staf tanpa tiket.
- Notifikasi insiden hanya ke satu penerima, melupakan regulator sektoral.
- Menyalin angka dan pasal dari ringkasan ke dokumen internal tanpa mengecek status verifikasinya.
- Menunjuk pejabat pelindungan data tanpa waktu dan wewenang.

### Kapan jangan
- Jangan membangun otomasi hak subjek sebelum RoPA dan peta sistem memadai; otomasi akan melewatkan sistem tak terdata.
- Jangan menjadikan butir yang bersumber catatan `verified: belum` sebagai syarat keras tanpa keputusan kepatuhan dan hukum.
- Jangan memakai anonimisasi sebagai jalan pintas untuk melewati kewajiban retensi atau hak subjek tanpa kajian.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| Metode RoPA, alur hak subjek, runbook insiden, peran DPO, peta transfer | tak terverifikasi (metode umum) | - |
| Kewajiban PDP, tenggat, pasal | tidak dikutip; sumbernya catatan regulasi di kit (cek `verified` masing-masing, sebagian masih belum) | - |
| Status Lembaga PDP dan peraturan pelaksana | tak terverifikasi di catatan ini (merujuk catatan regulasi yang melaporkan statusnya per 2026-10-30) | - |

Catatan ini rujukan metode, bukan nasihat hukum atau pernyataan kepatuhan; status patuh ditetapkan pejabat kepatuhan dan hukum.

## Verifikasi (2026-11-05): belum
Mengutip ISO 22301 yang belum pasti, dan 'PCI DSS SOC 2 NIS' yang masih memuat SOC 2 dan rujukan NIS yang belum jelas.
Status `verified` tetap belum sampai alasan ini tertutup.

## Verifikasi (2026-11-06): pembaruan
Pembaruan: ISO 22301 dan ISO 27701 sudah cocok. Yang masih belum: 'NIS' dalam daftar rujukan belum jelas maksudnya.

## Verifikasi (2026-11-06)
Koreksi (2026-11-06): 'NIS' yang disebut sebelumnya adalah artefak pemotongan pada pencarian saya. Teks aslinya 'NIST CSF', yaitu NIST Cybersecurity Framework 2.0 (NIST CSWP 29, 26 Februari 2024), dan sudah cocok.
Kriteria: setiap standar yang dikutip dicek ke sumber resmi atau katalog.
- ISO 22301:2019/Amd 1:2024 (status Current): https://www.iso.org/standard/88412.html
- ISO/IEC 27701:2025: https://www.iso.org/standard/27701
- AICPA, 2017 Trust Services Criteria (revised points of focus 2022): https://www.aicpa-cima.com/resources/download/2017-trust-services-criteria-with-revised-points-of-focus-2022
- NIST CSF 2.0 (NIST CSWP 29, 26 Februari 2024): https://csrc.nist.gov/pubs/cswp/29/the-nist-cybersecurity-framework-csf-20/final
- PCI DSS v4.0.1 (11 Juni 2024): https://secureframe.com/blog/pci-dss-4.0.1
