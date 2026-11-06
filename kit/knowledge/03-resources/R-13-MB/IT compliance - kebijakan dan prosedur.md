---
node_id: met-itcomp-kebijakan-prosedur
node_para: resource
title: IT compliance - kebijakan dan prosedur
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-05
summary: Hierarki dokumen (kebijakan, standar, prosedur, panduan), siklus hidup, versi dan kepemilikan, pengecualian berbatas waktu, atestasi, kebijakan yang bisa dijalankan dan diuji, serta anti-pattern.
part_of: [IT compliance]
relates: [IT compliance - program kepatuhan TI, IT compliance - kerangka kontrol terpadu dan pemetaan, IT compliance - register kewajiban dan perubahan regulasi, Bukti kepatuhan kesiapan audit dan continuous compliance, ISO 27001, ISO 27001 klausul 4 sampai 10, Tata kelola risiko data dan privasi, IT Service Management, Siklus hidup IT service ujung ke ujung, Git management, Secure SDLC - keamanan dalam siklus pengembangan]
---
## Inti
- **Kebijakan niat, standar syarat terukur, prosedur langkah, panduan saran**; kekuatan mengikatnya berbeda.
- **Kebijakan tak bisa dijalankan dan diuji hanyalah dokumen**; tiap "harus" butuh cara kerja, pemilik, bukti.
- **Tiap dokumen punya pemilik, versi, penyetuju, tanggal efektif, dan tanggal tinjau**; dokumen yatim adalah celah.
- **Pengecualian berbatas waktu** dengan pemilik dan kontrol kompensasi; tanpa tanggal akhir, ia jadi kebijakan baru diam-diam.
- **Atestasi dan kesadaran** adalah bukti komunikasi, juga ke mitra bila relevan.
- **Kebijakan menjawab kewajiban**: tunjuk kewajiban di register dan kontrol yang menjalankannya ([[IT compliance - register kewajiban dan perubahan regulasi]], [[IT compliance - kerangka kontrol terpadu dan pemetaan]]).
- **Status patuh atau tidak patuh** ditetapkan pejabat kepatuhan dan hukum, bukan pembuat dokumen atau asisten.

## Detail
### Hierarki dokumen
| Lapis | Isi | Contoh | Pembaca | Penyetuju umum |
|---|---|---|---|---|
| Kebijakan | Niat, prinsip, tanggung jawab tingkat tinggi; stabil | Kebijakan keamanan informasi, kebijakan privasi, kebijakan pihak ketiga | Semua personel | Direksi atau komite |
| Standar | Syarat wajib terukur untuk menjalankan kebijakan | Standar kata sandi dan autentikasi, standar enkripsi, standar logging | Pemilik teknis | Pejabat kepatuhan atau keamanan dan pemilik domain |
| Prosedur | Langkah demi langkah, siapa mengerjakan apa | Prosedur pencabutan akses karyawan keluar, prosedur uji restore | Pelaksana | Pemilik proses |
| Panduan (guideline) | Saran dan contoh, tidak wajib | Panduan memilih pustaka aman | Praktisi | Pemilik domain |
| Templat dan formulir | Alat yang mengumpulkan bukti | Formulir pengecualian, checklist tinjauan | Pelaksana | Pemilik proses |

Aturan praktis: bila isinya berubah sering, bukan kebijakan; bila isinya tidak pernah bisa dipaksa, bukan standar; bila tidak ada langkah yang bisa diikuti, bukan prosedur.

### Siklus hidup
| Tahap | Isi | Keluaran |
|---|---|---|
| Penyusunan | Tentukan kewajiban dan kontrol yang dijawab; konsultasi pemilik proses, hukum, keamanan | Draf |
| Telaah | Kelayakan dijalankan, kejelasan, selaras dengan dokumen lain, bisa diuji | Catatan telaah |
| Persetujuan | Penyetuju sesuai lapis; keputusan dicatat | Versi disetujui |
| Penerbitan | Satu lokasi resmi, tanggal efektif, ringkasan perubahan | Versi terbit |
| Komunikasi dan pelatihan | Beritahu yang terdampak; pelatihan bila perubahan material | Bukti komunikasi |
| Penerapan | Kontrol dan alat disesuaikan | Kontrol berjalan |
| Tinjauan berkala | Sesuai jadwal dan saat pemicu (regulasi, insiden, perubahan organisasi, temuan) | Versi baru atau konfirmasi |
| Penarikan | Dokumen tidak berlaku diarsipkan, bukan dihapus; tautan diganti | Arsip dan catatan alasan |

Interval tinjauan ditetapkan per lapis (mis. kebijakan lebih jarang, prosedur lebih sering) dan dicatat; tinjauan juga dipicu perubahan. Kebijakan yang menjadi dasar pelaporan ke regulator ditinjau saat kewajibannya berubah ([[IT compliance - register kewajiban dan perubahan regulasi]]).

### Versi dan kepemilikan
Metadata minimal di kepala setiap dokumen:
| Bidang | Isi |
|---|---|
| ID dan judul | Kode stabil |
| Versi dan tanggal efektif | Penomoran jelas, riwayat perubahan |
| Pemilik | Peran, bukan nama orang |
| Penyetuju | Peran dan tanggal persetujuan |
| Klasifikasi | Publik, internal, rahasia |
| Kewajiban dan kontrol terkait | ID di register dan matriks |
| Tinjauan berikutnya | Tanggal |
| Dokumen terkait | Standar dan prosedur di bawahnya |

Simpan dokumen di repositori terkendali dengan versi; bila memakai Git, praktik cabang dan tinjauan ada di [[Git management]]. Perubahan diajukan, ditelaah, disetujui, lalu diterbitkan; bukan disunting langsung di tempat. Satu lokasi resmi; salinan cetak atau berkas lepas dianggap tidak terkendali.

### Pengecualian (exception atau waiver)
| Bidang formulir | Isi |
|---|---|
| Dokumen dan persyaratan yang dikecualikan | ID |
| Lingkup | Sistem, tim, periode |
| Alasan bisnis atau teknis | Mengapa tidak bisa dipenuhi |
| Risiko | Penilaian dampak dan kemungkinan |
| Kontrol kompensasi | Apa yang mengurangi risiko selama pengecualian |
| Pemilik pengecualian | Peran |
| Masa berlaku | Tanggal akhir pasti, tidak "sampai ada perintah" |
| Rencana penyelesaian | Langkah dan tenggat menuju kepatuhan penuh |
| Penyetuju | Setingkat risikonya; bila terkait kewajiban regulasi, melibatkan pejabat kepatuhan dan hukum |
| Peninjauan | Tanggal pengecekan sebelum habis |

Aturan: pengecualian tidak dapat memperpanjang diri otomatis; perpanjangan memerlukan persetujuan ulang. Pengecualian terhadap kewajiban regulasi dari pihak luar bukan kewenangan internal untuk membebaskan; hanya regulator atau hukum yang berwenang menjawabnya, dan itu diputuskan pejabat kepatuhan dan hukum. Daftar pengecualian aktif dilaporkan ke manajemen dan komite ([[IT compliance - program kepatuhan TI]]).

### Atestasi dan kesadaran karyawan
| Praktik | Isi |
|---|---|
| Atestasi pada onboarding dan berkala | Personel mengakui membaca dan memahami kebijakan inti; dicatat per orang dan versi |
| Atestasi per peran | Pengembang mengakui standar kode aman ([[Secure SDLC - keamanan dalam siklus pengembangan]]); operasi mengakui kebijakan akses |
| Atestasi pemilik kontrol | Pemilik menyatakan kontrolnya berjalan dan bukti terlampir; kepatuhan menguji sampel |
| Pelatihan | Berbasis peran, ringkas, bukan sekali setahun saja |
| Komunikasi perubahan | Ringkasan perubahan dengan tanggal efektif |
| Tindak lanjut | Yang belum atestasi diingatkan dan dieskalasi |
| Mitra bisnis | Kebijakan relevan dikomunikasikan kepada vendor dan mitra |

Atestasi bukan jaminan perilaku; ukur dengan hasil (insiden, simulasi, pengujian) selain angka penyelesaian.

### Memastikan kebijakan dapat dijalankan dan diuji
Untuk setiap pernyataan wajib, jawab:
1. **Dapatkah dikerjakan?** Pelaku, alat, dan waktu tersedia.
2. **Siapa pemiliknya?** Satu peran.
3. **Bagaimana tahu sudah dikerjakan?** Bukti atau log yang dihasilkan.
4. **Bagaimana diuji?** Siapa, seberapa sering, sampel apa ([[Bukti kepatuhan kesiapan audit dan continuous compliance]]).
5. **Apa akibat bila tidak dikerjakan?** Eskalasi dan pengecualian.
6. **Apakah terukur?** Kata seperti "memadai" atau "secara berkala" diberi batas atau parameter di standar.

Ujilah dokumen dengan pembaca sasaran: bila pelaksana tidak bisa menjalankannya tanpa bertanya, perbaiki. Hindari menulis kebijakan yang lebih ketat dari kemampuan organisasi untuk menegakkannya; kebijakan yang rutin dilanggar merusak kredibilitas semuanya. Selaraskan dengan proses yang sudah ada seperti manajemen perubahan dan insiden ([[IT Service Management]], [[Siklus hidup IT service ujung ke ujung]]) supaya kebijakan hidup di alur kerja, bukan di folder.

### Anti-pattern
Kebijakan salinan templat dari internet tanpa disesuaikan; dokumen tanpa pemilik atau tanggal tinjau; kebijakan, standar, dan prosedur dicampur dalam satu dokumen; pernyataan tak terukur; pengecualian permanen; atestasi massal tanpa pemahaman; versi ganda beredar; kebijakan lebih ketat dari praktik nyata; penulisan oleh satu orang tanpa tinjauan pelaksana; menghapus versi lama alih-alih mengarsipkan; kebijakan baru setiap kali ada temuan padahal masalahnya di penegakan.

### Kapan jangan
Jangan membuat kebijakan baru bila standar atau prosedur yang ada hanya perlu ditegakkan atau diperjelas. Jangan memakai kebijakan untuk mengatur hal yang lebih tepat otomatis (kontrol teknis, konfigurasi yang dipaksa). Jangan memberi pengecualian pada kewajiban regulasi tanpa keputusan pejabat kepatuhan dan hukum.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| ISO 37301 meminta kebijakan dikomunikasikan langsung kepada personel dan mitra bisnis, serta pelatihan dan komunikasi bagi personel | cocok | https://committee.iso.org/files/live/sites/tc309/files/FAQ%2037301/ISO%2037301%20FAQs,%20May%202022.pdf |
| ISO 37301 meminta tujuan, tanggung jawab, dan kewenangan kepatuhan ditetapkan di setiap fungsi dan tingkat; pelaporan, pemantauan, dan tindakan korektif | cocok | sumber yang sama |
| Lini pertama memastikan kepatuhan terhadap tuntutan hukum, regulasi, dan etika; lini kedua mendukung dan menantang (model tiga lini IIA) | cocok untuk versi 2020; versi itu kini digantikan pernyataan posisi IIA Juli 2026, belum dicek ke versi baru | https://www.theiia.org/globalassets/documents/resources/the-iias-three-lines-model-an-update-of-the-three-lines-of-defense-july-2020/three-lines-model-updated-english.pdf |

Hierarki dokumen, siklus hidup, bidang formulir pengecualian, dan interval tinjauan adalah praktik rekomendasi, bukan klaim sumber. Dibaca 2026-11-03.

## Verifikasi (2026-11-05)
Nama, tahun, dan status standar yang dikutip dicek ke sumber resmi atau katalog. Isi praktik umum dalam catatan ditulis dari praktik umum, bukan dikutip dari standar.
- ISO/IEC 27001:2022: https://www.kiwa.com/en/news/changes--to-isoiec-270012022/
- ISO 37301:2021: https://committee.iso.org/sites/tc309/home/projects/published/iso-37301-compliance-management.html
