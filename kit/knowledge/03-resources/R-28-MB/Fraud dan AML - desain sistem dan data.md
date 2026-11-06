---
node_id: met-fka-desain-sistem-data
node_para: resource
title: Fraud dan AML - desain sistem dan data
type: method
status: aktif
source: rekomendasi
updated: 2026-11-04
verified: 2026-11-05
summary: Desain sistem KYC, AML, dan fraud: komponen, model data, aliran peristiwa, keputusan sinkron lawan asinkron, jejak audit, retensi lawan hak subjek data, akses, anti tipping-off, observabilitas, dan uji bayangan.
part_of: [Fraud KYC dan AML operasi]
relates: [Payment dan ledger engineering, Payment - desain ledger double-entry append-only, Backend engineering, Backend - keamanan data - klasifikasi enkripsi kunci dan siklus hidup, Backend - kapan sinkron kapan asinkron kapan masuk antrean, Payment - kontrol fraud risiko dan limit transaksi, Fraud dan AML - tata kelola program KPI dan pengujian, Fraud - strategi anti fraud dan kerangka regulasi, Matriks kewajiban lintas regulasi BI OJK PDP, Ringkasan kewajiban PDP ITE dan PSTE untuk perancang sistem keuangan, UU 27 2022 pelindungan data pribadi, PP 33 2026 peraturan pelaksanaan UU PDP, Operasionalisasi kepatuhan pelindungan data pribadi, Privacy by design RoPA dan DPIA, Rahasia bank - UU Perbankan dan POJK 44 Tahun 2024, UU 8 Tahun 2010 pencegahan dan pemberantasan TPPU, PBI 10 2024 penerapan APU PPT dan PPPSPM, POJK 8 Tahun 2023 program APU PPT dan PPPSPM di sektor jasa keuangan, POJK 21 Tahun 2023 tentang Layanan Digital oleh Bank Umum, Fraud KYC dan AML operasi]
---

## Inti
- **Pisahkan sumber peristiwa, mesin keputusan, dan alur kasus.** Mesin hanya menyarankan atau menahan; manusia yang melapor atau membekukan ([[Fraud KYC dan AML operasi]]).
- **Sinkron hanya untuk yang harus menghentikan transaksi sebelum selesai**; sisanya asinkron. Sikap saat deteksi gagal diputuskan pemilik risiko.
- **Setiap keputusan menyimpan masukan, versi aturan, skor, dan alasan** di penyimpanan append-only.
- **Peristiwa ledger lewat outbox ke stream**, idempoten dan terurut per pihak; deteksi tidak membaca tabel produksi.
- **Retensi AML dan hak subjek data PDP bertarik**; mesin tidak memutuskannya.
- **Anti tipping-off**: status penyelidikan tidak tampak bagi pihak tak berhak. Aturan baru berjalan di bayangan dulu.

## Detail
### Komponen dan alur
Diagram teks ilustratif (praktik umum):
```
Onboarding  --> Layanan identitas/KYC --> Penyaringan (sanksi, PEP) --+
Transaksi/Ledger --outbox--> Stream peristiwa --> Mesin aturan+skor --+--> Keputusan --> Alert --> Manajemen kasus --> Pelaporan
                                  |                                   |                                   |
                                  +--> Penyimpanan fitur/profil       +--> Log keputusan (append-only)    +--> Penyimpanan bukti
```
| Komponen | Tugas | Catatan desain |
|---|---|---|
| Layanan onboarding | Mengumpulkan identitas, memanggil verifikasi, mencatat hasil dan peringkat risiko | Hasil verifikasi dan alasan disimpan; alur nasabah tidak membocorkan alasan internal. Tuntutan onboarding digital bank di [[POJK 21 Tahun 2023 tentang Layanan Digital oleh Bank Umum]] |
| Penyaringan | Mencocokkan nama dan atribut dengan daftar sanksi dan PEP, saat onboarding dan berkala | Sumber daftar, kesegaran, dan penanganan kecocokan sebagian dibaca di [[AML - pemantauan transaksi dan penyaringan sanksi DTTOT]] |
| Mesin aturan dan skor | Menghitung keputusan dari peristiwa dan fitur | Aturan terversi dan dapat dijelaskan lebih dulu, skor sesudah ada data berlabel ([[Payment - kontrol fraud risiko dan limit transaksi]]) |
| Manajemen kasus | Antrean alert, penugasan, catatan, keputusan, eskalasi, pelaporan | Status, SLA internal, pemilik, riwayat tak terubah |
| Penyimpanan bukti | Dokumen identitas, tangkapan layar, hasil verifikasi, lampiran kasus | Terenkripsi, akses terbatas, hash integritas |
| Pelaporan | Menyusun laporan ke otoritas oleh pejabat berwenang | Alur, tenggat, dan format dibaca dari [[AML - penanganan alert investigasi dan pelaporan transaksi mencurigakan]] dan catatan regulasi |
| Profil dan fitur | Agregat perilaku (frekuensi, nilai, perangkat) | Pseudonim berkunci, retensi pendek, tanpa PII mentah di fitur |

### Model data (ilustratif)
| Entitas | Bidang kunci | Catatan |
|---|---|---|
| Pihak (party) | id internal, jenis (perorangan, badan), status, tingkat risiko, tanggal peringkat | Satu pihak banyak identitas; id internal dipakai lintas sistem, bukan nomor identitas |
| Identitas dan dokumen | pihak, jenis, nilai terenkripsi, hash pencarian, tanggal verifikasi, hasil | Nilai identitas terenkripsi di tingkat bidang |
| Relasi | pihak asal, pihak tujuan, jenis (pengurus, pemegang saham, kuasa), persentase, berlaku dari dan sampai | Bitemporal (waktu berlaku dan waktu tercatat) agar riwayat dapat direkonstruksi |
| Pemilik manfaat | badan, orang, dasar penetapan, persentase atau kendali, tanggal verifikasi | Metode di [[KYC - onboarding CDD EDD dan pemilik manfaat]] |
| Perangkat dan kanal | id perangkat berpseudonim, pihak terkait, waktu pertama dan terakhir, indikator | Tanpa menyimpan nilai mentah bila tidak perlu |
| Akun dan transaksi (referensi) | id akun, id transaksi, rujukan ke ledger | Detail uang tetap di ledger ([[Payment - desain ledger double-entry append-only]]) |
| Peristiwa deteksi | id peristiwa, jenis, rujukan sumber, waktu kejadian, waktu terima | Idempoten per id sumber |
| Alert | id, aturan atau skor, versi aturan, pihak, peristiwa pemicu, tingkat prioritas, waktu | Satu alert dapat bergabung ke satu kasus |
| Kasus | id, pihak terkait, alert tertaut, pemilik, status, tingkat akses, waktu buka dan tutup | Akses dibatasi per kasus |
| Keputusan | id, kasus atau alert, keputusan, alasan (kode dan teks), pembuat, penyetuju, waktu, versi aturan | Tak bisa diubah; koreksi menambah baris baru yang merujuk |
| Catatan dan lampiran | kasus, penulis, waktu, isi terenkripsi, hash | Tidak bisa dihapus dalam masa retensi |
| Pelaporan | kasus, jenis laporan, penyusun, pengirim berwenang, waktu kirim, bukti terima | Akses sempit |
| Aturan dan versi | id, versi, pemilik, pembuat, penyetuju, tanggal berlaku, status (bayangan, aktif, pensiun) | Dasar rekonstruksi keputusan |
| Penahanan hukum (legal hold) | cakupan, alasan, pemohon, tanggal mulai dan selesai | Menunda penghapusan |

Contoh skema ilustratif (bukan produksi):
```sql
-- Ilustratif: keputusan append-only dengan versi aturan
CREATE TABLE keputusan (
  id            uuid PRIMARY KEY,
  kasus_id      uuid NOT NULL,
  koreksi_dari  uuid REFERENCES keputusan(id),
  hasil         text NOT NULL,           -- mis. tahan, lepas, eskalasi, tutup
  kode_alasan   text NOT NULL,
  alasan        text NOT NULL,
  dibuat_oleh   text NOT NULL,
  disetujui_oleh text,
  versi_aturan  text NOT NULL,
  dibuat_pada   timestamptz NOT NULL DEFAULT now()
);
-- hak akses: aplikasi hanya INSERT dan SELECT; tanpa UPDATE/DELETE
REVOKE UPDATE, DELETE ON keputusan FROM aplikasi_kasus;
```

### Aliran peristiwa dari ledger dan transaksi
| Isu | Pola | Catatan |
|---|---|---|
| Menghindari kehilangan atau ganda | Tulis peristiwa ke tabel outbox dalam transaksi yang sama dengan perubahan ledger; relay mengirim ke stream; konsumen idempoten dengan kunci id peristiwa | Pola outbox di [[Backend - kapan sinkron kapan asinkron kapan masuk antrean]] |
| Urutan | Partisi per pihak atau akun agar peristiwa pihak yang sama terurut | Peristiwa terlambat dan terbalik tetap ditangani; hitung dengan waktu kejadian dan waktu terima |
| Evolusi skema | Versi skema, kompatibilitas ke belakang | Perubahan lewat persetujuan |
| Replay | Stream dapat diputar ulang untuk menguji aturan baru atau memulihkan | Perhatikan retensi dan penghapusan PDP pada stream |
| Isi peristiwa | Minimum yang dibutuhkan; rujukan, bukan salinan PII | Mengikuti minimisasi di [[Privacy by design RoPA dan DPIA]] |
| Sumber kebenaran uang | Ledger tetap benar; hasil deteksi tidak mengubah ledger langsung, hanya meminta tindakan (tahan, balik) lewat jalur yang sah | [[Payment dan ledger engineering]] |

### Keputusan sinkron lawan asinkron
Pohon keputusan umum di [[Backend - kapan sinkron kapan asinkron kapan masuk antrean]]; penerapan khusus:
| Cirikan | Sinkron (sebelum selesai) | Asinkron (sesudah) |
|---|---|---|
| Contoh | Daftar blokir pasti, batas keras, perangkat atau akun terblokir, penyaringan sanksi saat onboarding atau transfer keluar yang memerlukan hasil sekarang | Pola velocity kompleks, analisis jaringan antar akun, perilaku lintas hari, perbandingan kelompok sebaya |
| Waktu | Anggaran milidetik sampai detik; bergantung data lokal atau cache | Menit sampai hari |
| Dampak ke nasabah | Penolakan atau tantangan langsung | Tahan sebagian, tinjau, pembalikan, atau pembatasan sesudah |
| Risiko | False positive menghalangi nasabah sah | Dana mungkin sudah pindah; butuh jalur penarikan atau pemulihan |
| Saat sistem gagal | Fail-closed untuk risiko tinggi, fail-open dengan kompensasi untuk risiko rendah; keputusan tertulis pemilik risiko | Antrean menumpuk; alarm umur alert |
Kewajiban BI-FAST menyebut sistem deteksi fraud di tingkat akun dan transaksi sebagai lini pertahanan pertama serta penyelidikan oleh peserta pengirim atas alert yang diteruskan (PADG 1/2025, halaman BI): rancang jalur sinkron cepat untuk sinyal itu dan jalur asinkron untuk investigasi. Penundaan transaksi untuk APU-PPT dan alurnya dibaca dari [[PBI 10 2024 penerapan APU PPT dan PPPSPM]] dan [[POJK 8 Tahun 2023 program APU PPT dan PPPSPM di sektor jasa keuangan]].

### Jejak audit tak bisa diubah
| Kebutuhan | Teknik |
|---|---|
| Tak bisa diubah | Tabel append-only, hak akses tanpa UPDATE dan DELETE, koreksi dengan baris baru |
| Tak bisa dipalsukan | Rantai hash per kasus atau per hari, jangkar hash di penyimpanan terpisah, penyimpanan satu kali tulis (WORM) untuk arsip |
| Rekonstruksi | Simpan versi aturan, masukan, skor, dan alasan per keputusan; jam sistem tersinkron |
| Siapa membaca | Catat akses baca ke data kasus dan bukti, bukan hanya perubahan |
| Pemisahan | Administrator database tidak dapat mengubah jejak; salinan ke penyimpanan terpisah |
| Pengujian | Uji berkala bahwa keputusan dapat direkonstruksi dari log |

### Retensi dan penghapusan
Rujukan, tanpa menyalin pasal: retensi dokumen dan data pengguna jasa dan tipping-off dibaca di [[UU 8 Tahun 2010 pencegahan dan pemberantasan TPPU]], [[POJK 8 Tahun 2023 program APU PPT dan PPPSPM di sektor jasa keuangan]], dan [[PBI 10 2024 penerapan APU PPT dan PPPSPM]]; hak subjek data dan penghapusan di [[UU 27 2022 pelindungan data pribadi]], [[PP 33 2026 peraturan pelaksanaan UU PDP]], dan [[Ringkasan kewajiban PDP ITE dan PSTE untuk perancang sistem keuangan]]; konflik ditandai di [[Matriks kewajiban lintas regulasi BI OJK PDP]]; rahasia bank untuk bank di [[Rahasia bank - UU Perbankan dan POJK 44 Tahun 2024]].
| Kelas data | Contoh | Dasar retensi | Mekanisme | Keputusan yang dibutuhkan |
|---|---|---|---|---|
| Data pengguna jasa dan dokumen CDD | Identitas, bukti verifikasi | Menurut catatan regulasi APU-PPT (jam mulai dari berakhirnya hubungan atau penemuan ketidaksesuaian, sesuai catatan) | Jam retensi per pihak; hapus atau anonimkan setelah selesai dan tidak ada penahanan hukum | Legal: permintaan penghapusan sebelum jam selesai |
| Data transaksi dan keputusan | Peristiwa, alert, keputusan, alasan | Retensi transaksi dan APU-PPT; jejak audit | Partisi per periode; arsip dingin terenkripsi | Legal: durasi untuk keputusan tidak melapor |
| Isi laporan mencurigakan dan kasus | Narasi, lampiran | Kerahasiaan pelaporan; retensi menurut catatan | Penyimpanan akses sempit; permintaan akses subjek diproses legal | Legal: pengecualian hak akses bila membocorkan laporan (asumsi: perlu penilaian hukum) |
| Fitur dan profil perilaku | Agregat | Tujuan deteksi; tidak dasar retensi AML | Retensi pendek; pseudonim | DPO dan pemilik: batas waktu |
| Salinan di stream, cache, cadangan, log | Peristiwa lama | Mengikuti data sumber | Retensi stream; penghapusan kriptografis (hapus kunci) untuk salinan sulit dijangkau | Teknis dan legal: cakupan cadangan |
Mekanisme umum: kebijakan retensi sebagai data (kelas data, durasi, pemicu mulai, aksi akhir), penahanan hukum yang mengalahkan penghapusan, penghapusan kriptografis, pseudonimisasi, bukti penghapusan (log yang tidak memuat data), dan permintaan subjek data ditangani sebagai alur berkasus dengan keputusan hukum tercatat. Konflik antar aturan dicatat sebagai keputusan terbuka; pakai batas terketat sementara ([[Operasionalisasi kepatuhan pelindungan data pribadi]]). Mesin tidak boleh menghapus data yang jamnya belum selesai hanya karena ada permintaan subjek.

### Pemisahan akses dan penyimpanan data sensitif
Gerbang H15 dijawab di [[Backend - keamanan data - klasifikasi enkripsi kunci dan siklus hidup]] dan [[Backend engineering]]. Khusus domain ini:
| Kontrol | Penerapan |
|---|---|
| Hak minimal per peran | Penyelidik hanya kasus yang ditugaskan; tim dukungan tidak melihat status penyelidikan; analis aturan melihat data teragregasi atau berpseudonim |
| Dua orang | Ekspor massal, perubahan ambang material, dan penyetujuan pengecualian perlu dua orang |
| Enkripsi | Tingkat bidang untuk nilai identitas; kunci terpisah per kelas data; manajemen kunci terpusat |
| Penyimpanan terpisah | Isi laporan dan bukti di penyimpanan terpisah dari data operasional; kredensial berbeda |
| Penyamaran | Tampilan masking default, buka rincian tercatat dengan alasan |
| Akun akses darurat | Break-glass dengan persetujuan dan tinjauan sesudahnya |
| Pencatatan | Semua akses baca dan ekspor tercatat dan ditinjau berkala |
Aturan rahasia bank untuk bank (siapa boleh mengakses dan alasan pengecualian) dibaca di catatan [[Rahasia bank - UU Perbankan dan POJK 44 Tahun 2024]].

### Kerahasiaan pelaporan (anti tipping-off)
Dasar hukum dibaca di catatan regulasi yang ada (UU 8/2010 dan PBI 10/2024, lihat tautan di atas). FATF Rekomendasi 21 menurut cuplikan pencarian atas fatf-gafi.org melarang mengungkap bahwa laporan ada dan melindungi pelapor beritikad baik; pembagian informasi dalam kelompok usaha diatur R.18 tanpa mengesampingkan larangan itu (teks penuh tidak dibuka).
| Titik kebocoran | Pencegahan |
|---|---|
| API dan DTO ke nasabah | Pisahkan bidang status internal dari model nasabah; tidak ada bidang "dilaporkan" atau "diselidiki" yang dapat serial ke klien |
| Pesan penolakan dan penundaan | Templat generik; alasan internal tidak dikirim; tidak mengandalkan perbedaan teks atau waktu respons yang membocorkan |
| UI dukungan | Staf dukungan melihat status generik; tombol dan tag kasus tersembunyi |
| Notifikasi dan surel otomatis | Jangan ada pemicu otomatis atas status kasus ke kanal nasabah |
| Log dan pelacakan | Tidak mencatat status kasus di log aplikasi umum; metrik tanpa pihak |
| Ekspor dan laporan internal | Akses dibatasi dan tercatat; label kerahasiaan |
| Pihak ketiga | Kontrak kerahasiaan; data minimum ke vendor |
| Permintaan hak subjek data | Diproses legal; jawaban tidak mengungkap laporan |

### Observabilitas dan kinerja
| Aspek | Ukuran |
|---|---|
| Latensi keputusan sinkron | Persentil ke-95 dan ke-99 terhadap anggaran; tingkat timeout; tingkat fail-open dan fail-closed |
| Lag konsumsi stream | Jeda peristiwa ke keputusan; alarm bila melebihi batas |
| Antrean alert | Umur, jumlah, kedatangan per jam, per aturan |
| Kesehatan aturan | Error evaluasi, hit rate, drift distribusi, aturan senyap |
| Kesegaran daftar | Umur pembaruan daftar sanksi dan sumber; alarm bila basi |
| Kapasitas | Uji beban pada volume puncak; penyaringan ulang batch dijadwalkan di luar puncak |
| Kebersihan log | Tanpa PII dan tanpa status kasus ([[Payment dan ledger engineering]] untuk operasi uang) |
| Penurunan layanan | Mode degradasi tertulis: mana yang tetap sinkron, mana ditunda, siapa memutuskan |

### Pengujian aturan di bayangan
| Langkah | Isi |
|---|---|
| Versi dan mode | Aturan baru berstatus bayangan: dievaluasi pada peristiwa nyata, hasil disimpan tetapi tidak memengaruhi keputusan |
| Bandingkan | Hasil bayangan dengan aturan aktif: selisih volume alert, tumpang tindih, presisi pada sampel yang ditinjau, dampak ke nasabah sah |
| Replay | Putar ulang periode historis (dengan data berlabel) untuk menilai tangkapan dan false positive |
| Persetujuan | Pemilik kontrol di lini kedua menyetujui; validasi independen untuk perubahan material ([[Fraud dan AML - tata kelola program KPI dan pengujian]]) |
| Rilis bertahap | Persentase kecil atau segmen kecil dulu; rollback cepat |
| Pasca rilis | Pantau KPI dan KRI; tinjau ulang dalam jangka yang ditetapkan |
| Batas | Tidak memakai data produksi mentah di lingkungan uji tanpa kontrol yang setara |

### Jejak verifikasi (2026-11-04)
| Klaim | Hasil | Sumber |
|---|---|---|
| PADG 1/2025: peserta BI-FAST wajib sistem pengelolaan fraud minimal deteksi di tingkat akun dan transaksi sebagai lini pertahanan pertama; peserta pengirim menyelidiki alert yang diteruskan | cocok (halaman BI; PDF tidak dibaca) | bi.go.id/id/publikasi/peraturan/Pages/PADG_012025.aspx |
| PBI 10/2025 Pasal 45 ayat 1: kemungkinan berbagi data tentang pihak yang melakukan tindakan merugikan ke PSP lain (relevan untuk desain berbagi data) | cocok (ringkasan di halaman BI) | bi.go.id/id/publikasi/peraturan/Pages/PBI_102025.aspx |
| FATF R.21 (larangan mengungkap laporan, perlindungan pelapor) dan R.18 (pembagian informasi dalam kelompok) | cocok pada cuplikan hasil pencarian atas domain fatf-gafi.org; teks R.18 dan R.21 tidak dibuka | fatf-gafi.org (Recommendations Februari 2025 dan panduan) |
| Ketentuan retensi, tipping-off, penundaan transaksi, dan hak subjek data | rujukan ke catatan regulasi yang ada; tidak dibaca ulang di sesi ini | catatan di vault (tidak ada pasal baru diklaim di sini) |
| Konflik retensi AML lawan hak subjek data bersifat keputusan hukum | praktik umum, bukan klaim sumber (konflik sudah ditandai di catatan matriks) | [[Matriks kewajiban lintas regulasi BI OJK PDP]] |
| Arsitektur komponen, model data, outbox dan stream, sinkron lawan asinkron, jejak audit append-only dan hash, penghapusan kriptografis, kontrol akses, observabilitas, uji bayangan | praktik umum, bukan klaim sumber | praktik rekayasa umum; contoh SQL ilustratif |

Catatan ini rujukan metode, bukan nasihat hukum atau pernyataan kepatuhan.

## Verifikasi (2026-11-05)
Klaim yang dikutip dicek ke sumber resmi atau catatan regulasi yang sudah terverifikasi. Isi praktik umum dalam catatan ditulis dari praktik umum, bukan dikutip dari standar.
- POJK 8/2023, UU 8/2010, POJK 17/2023, POJK 21/2023, POJK 44/2024 (catatan kit, status verified 2026-10-30 atau 2026-11-02): catatan di 03-resources/R-23-MB dan R-24-MB
