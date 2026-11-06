---
node_id: met-fka-pemantauan-penyaringan
node_para: resource
title: AML - pemantauan transaksi dan penyaringan sanksi DTTOT
type: method
status: aktif
source: rekomendasi
updated: 2026-11-04
verified: 2026-11-05
summary: Metode operasi pemantauan transaksi (skenario, ambang, tuning) dan penyaringan nama (DTTOT, sanksi, PEP, adverse media), termasuk pencocokan fuzzy, false positive, pembaruan daftar, dan pembekuan.
part_of: [Fraud KYC dan AML operasi]
relates: [UU 8 Tahun 2010 pencegahan dan pemberantasan TPPU, POJK 8 Tahun 2023 program APU PPT dan PPPSPM di sektor jasa keuangan, PBI 10 2024 penerapan APU PPT dan PPPSPM, AML - penilaian risiko dan pendekatan berbasis risiko, AML - penanganan alert investigasi dan pelaporan transaksi mencurigakan, KYC - onboarding CDD EDD dan pemilik manfaat, AML - kerangka FATF dan standar internasional (penunjuk), Payment - kontrol fraud risiko dan limit transaksi, Fraud dan AML - desain sistem dan data, Fraud dan AML - tata kelola program KPI dan pengujian, Fraud KYC dan AML operasi]
---
## Inti
- **Pemantauan dan penyaringan nama adalah dua mesin berbeda**: pemantauan mencari pola menyimpang; penyaringan mencocokkan identitas dengan daftar.
- **DTTOT**: kecocokan terkonfirmasi berakibat **pemblokiran serta merta** atas dana (UU 9/2013). Saring ulang saat daftar berubah.
- **Pencocokan nama** toleran tetapi terukur; fuzzy menaikkan false positive, pakai data pembeda. Daftar putih berbatas waktu.
- **Skenario mengikuti risiko dan tipologi**; uji bayangan, lalu tuning ([[AML - penilaian risiko dan pendekatan berbasis risiko]]).
- **Hasil nol juga dilaporkan**. Keputusan kecocokan milik manusia; alur di [[AML - penanganan alert investigasi dan pelaporan transaksi mencurigakan]].
- **Blokir DTTOT** dilaporkan ke Polri (DPPSPM ke PPATK; PADG 15/2025); tenggat **belum terverifikasi**.

## Detail
### Pemantauan transaksi
| Unsur | Isi | Catatan operasi |
|---|---|---|
| Skenario (tipologi) | Aturan yang menangkap pola mencurigakan: nilai tidak sejalan dengan profil, pecah nilai, aliran masuk-keluar cepat, banyak pihak ke satu akun, pola lintas negara, perubahan mendadak | Setiap skenario punya pemilik, tujuan risiko, parameter, dan sumber tipologi (praktik umum, bukan klaim sumber) |
| Ambang | Nilai, frekuensi, jendela waktu | Dibaca dari konfigurasi berversi; ambang regulasi (mis. pelaporan tunai) dibaca dari catatan regulasi, jangan ditulis ulang di kode |
| Segmentasi | Kelompok nasabah serupa (perorangan, usaha, risiko tinggi, produk) | Ambang tunggal untuk semua segmen menghasilkan alert sia-sia pada segmen besar dan buta pada segmen kecil |
| Profil acuan | Perilaku yang diharapkan dari KYC dan riwayat | Penyimpangan dari profil adalah salah satu unsur definisi transaksi keuangan mencurigakan di pedoman PPATK (lihat jejak) |
| Tuning | Tinjau rasio alert menjadi kasus, ubah parameter, uji di bayangan sebelum aktif | Catat alasan, pemilik, tanggal; hindari menaikkan ambang hanya demi menurunkan antrean |
| Model | Skor anomali atau klasifikasi, graf relasi | Perlu dokumentasi, pemantauan drift, penjelasan fitur; aturan tetap jadi jaring dasar |
| Peninjauan berkala | Cakupan skenario terhadap tipologi dan hasil penilaian risiko | Uji dengan data sintetis atau kasus historis; lihat [[Fraud dan AML - tata kelola program KPI dan pengujian]] |

Kualitas data adalah syarat: profil, status risiko, dan relasi pemilik manfaat harus mutakhir ([[KYC - onboarding CDD EDD dan pemilik manfaat]]). Pemantauan pada dasarnya bekerja pada data yang dirancang di [[Fraud dan AML - desain sistem dan data]].

### Penyaringan nama
| Daftar | Sifat | Catatan |
|---|---|---|
| DTTOT | Wajib, akibat hukum pemblokiran serta merta | Dipublikasikan PPATK dalam bentuk PDF dan Excel; lihat bagian di bawah |
| DPPSPM (daftar pendanaan proliferasi senjata pemusnah massal) | Wajib, kewajiban terpisah | Disebut di halaman PPATK; pelaporan blokir ke PPATK menurut halaman BI untuk PADG 15/2025 |
| Daftar sanksi PBB (1267 dan lain-lain) | Sumber nama bagi DTTOT; dasar sanksi finansial terarah | Sanksi PBB 1267 berupa pembekuan aset, larangan perjalanan, dan embargo senjata; tersedia mekanisme penghapusan lewat Ombudsperson dan focal point |
| Daftar sanksi negara lain (mis. OFAC, UE) | Kebijakan internal dan tuntutan bank koresponden | Bukan kewajiban hukum Indonesia per se; keputusan kebijakan dan kontrak (asumsi) |
| PEP (orang yang terpapar politik) | Risiko tinggi, memicu EDD, bukan larangan | Definisi dan perlakuan dibaca dari [[PBI 10 2024 penerapan APU PPT dan PPPSPM]] dan [[POJK 8 Tahun 2023 program APU PPT dan PPPSPM di sektor jasa keuangan]] |
| Adverse media | Informasi negatif dari sumber terbuka | Sumber dan kriteria ditetapkan kebijakan; hasil perlu penilaian manusia, bukan penolakan otomatis |

**Kapan menyaring**: calon nasabah dan pemilik manfaat saat onboarding, penerima atau pengirim pada transaksi (terutama transfer), penyaringan ulang basis nasabah saat daftar atau data nasabah berubah, serta pihak berelasi (pengurus, pemilik manfaat, penerima kuasa).

### Pencocokan nama dan false positive
| Teknik | Fungsi | Risiko bila salah |
|---|---|---|
| Normalisasi (huruf besar-kecil, tanda baca, gelar, awalan seperti "bin/binti", "al-") | Menyamakan bentuk sebelum dibandingkan | Terlalu agresif membuat nama berbeda tampak sama |
| Transliterasi dan kamus varian ejaan (mis. Muhammad, Mohammad, Muhamad) | Menjangkau variasi Arab-Latin dan ejaan daerah | Daftar varian yang tidak dikelola menjadi beban |
| Pencocokan fuzzy (jarak edit, fonetik, token terbalik) | Menangkap salah ketik dan urutan berbeda | Menaikkan false positive; perlu ambang per jenis nama |
| Nama tunggal atau sangat pendek | Banyak nama Indonesia hanya satu kata | Ambang khusus dan wajib data pembeda |
| Data pembeda (tanggal lahir, tempat lahir, kewarganegaraan, nomor identitas) | Menurunkan kecocokan palsu | Jika data nasabah kosong atau salah, hasil tak dapat dibedakan |
| Daftar putih (good guy list) | Menekan alert berulang pada pasangan nasabah-entri daftar yang sudah dinyatakan bukan sama | Harus per pasangan dan berbatas waktu; **dicabut otomatis bila entri daftar atau data nasabah berubah** |
| Tingkat kecocokan (skor) | Pemisah kecocokan kuat, lemah, tak cocok | Ambang ditetapkan dari uji dengan nama nyata yang disamarkan; dokumentasikan |

Disposisi tiap alert dicatat: alasan, bukti pembeda, pemutus, waktu. Alert DTTOT yang tidak dapat dibedakan cepat diperlakukan sebagai kecocokan sampai terbukti bukan, selama proses; kebijakan internal harus menetapkan waktu maksimum dan jalur eskalasi (praktik umum).

### DTTOT: terverifikasi di sumber resmi
- **Apa itu**: halaman PPATK menyebut DTTOT sebagai daftar orang dan korporasi terduga teroris atau organisasi teroris, alat sanksi finansial terarah untuk memutus pendanaan terorisme. Dasar: Bab VII UU 9/2013 dan Peraturan Bersama 2015 yang disusun Mahkamah Agung, Kementerian Luar Negeri, Polri, BNPT, dan PPATK.
- **Penetapan**: Pengadilan Negeri Jakarta Pusat menetapkan identitas yang dicantumkan; ada prosedur pencantuman, perpanjangan, dan penghapusan; keberatan diajukan ke Pengadilan Negeri Jakarta Pusat. Nama dapat berasal dari Pemerintah RI dan dari PBB (prosedur PBB: focal point dan Ombudsperson untuk daftar 1267).
- **Penerbit dan publikasi**: PPATK mempublikasikan daftarnya (PDF dan Excel). Penegasan "dikeluarkan Kepala Polri dan ditetapkan Pengadilan Negeri Jakarta Pusat" hanya terbaca dalam cuplikan ringkasan atas dokumen OJK dan belum terbaca langsung dari teks (PDF terkompresi); jangan dikutip sebagai bunyi pasal.
- **Akibat**: UU mewajibkan **pemblokiran serta merta** atas semua dana yang dimiliki atau dikuasai, langsung maupun tidak langsung, oleh yang tercantum. Polri meneruskan DTTOT ke Bea Cukai untuk penyitaan uang tunai atau instrumen pembayaran yang dibawa oleh yang tercantum.
- **Kewajiban pelaku jasa keuangan, per sektor** (rujuk, jangan salin):
  - Sektor OJK: [[POJK 8 Tahun 2023 program APU PPT dan PPPSPM di sektor jasa keuangan]] menyatakan kewajiban freezing tanpa tunda atas DTTOT dan DPPSPM. Pedoman teknis pemblokiran di SEOJK 38/SEOJK.01/2017 sebagaimana diubah SEOJK 29/SEOJK.01/2019 (halaman OJK mengonfirmasi judul dan hubungan perubahan). OJK menyediakan **SIGAP** (Sistem Informasi Program APU PPT) dengan panduan untuk PJK edisi 2023. Rincian bahwa DTTOT dan perubahannya disampaikan OJK lewat SIGAP dan laporan blokir serta laporan nihil dikirim lewat SIGAP berasal dari ringkasan sumber sekunder (pasal.id) dan belum dari PDF resmi.
  - Sektor BI: [[PBI 10 2024 penerapan APU PPT dan PPPSPM]] (penanganan DTTOT dan DPPSPM) dan PADG 15/2025 (berlaku 30 Juni 2025): laporan pemblokiran dan/atau penolakan transaksi terkait DTTOT disampaikan ke Polri, terkait DPPSPM ke PPATK, tembusan laporan blokir dan laporan nihil ke BI.
- **Mekanisme pembaruan**: karena daftar berubah lewat penetapan pengadilan atau keputusan PBB, rancang (a) langganan resmi dari kanal regulator sektor Anda, (b) penerapan versi daftar bertanggal, (c) penyaringan ulang basis nasabah setelah tiap pembaruan, dan (d) bukti waktu pelaksanaan. Frekuensi dan saluran pembaruan khusus tiap sektor tidak terbaca sebagai angka pasti di sumber yang dibuka; baca pedoman regulator sektor.

### Pembekuan tanpa penundaan dan pelaporannya
| Langkah | Isi | Catatan |
|---|---|---|
| 1. Deteksi kecocokan | Penyaringan menemukan kecocokan DTTOT | Kecocokan kuat tidak menunggu antrean biasa |
| 2. Verifikasi cepat | Bandingkan data pembeda; pemutus dua pasang mata | Hasil "bukan sama" dicatat dan masuk daftar putih berbatas |
| 3. Blokir serta merta | Blokir dana dan akses yang dimiliki atau dikuasai langsung atau tidak langsung; tolak transaksi baru | Tahan tanpa memberi tahu nasabah selebihnya dari yang perlu; lihat tipping-off di [[AML - penanganan alert investigasi dan pelaporan transaksi mencurigakan]] |
| 4. Lapor | Laporan pemblokiran ke penerima menurut sektor (lihat bagian di atas); laporan nihil rutin bila tak ada kecocokan | Format dan tenggat dibaca dari pedoman sektor |
| 5. Lanjutan | Pertimbangkan laporan transaksi mencurigakan terkait; kelola permintaan keberatan atau pembukaan blokir lewat jalur resmi | Pembukaan blokir hanya atas dasar prosedur resmi, bukan keputusan internal |

Daftar internal PBB dan lintas yurisdiksi: bila entri sanksi PBB belum masuk DTTOT, perlakuan hukumnya dibaca dari peraturan; tetap pertimbangkan risiko dan kebijakan internal (asumsi).

### Jejak verifikasi (2026-11-04)
| Klaim | Hasil | Sumber |
|---|---|---|
| DTTOT = daftar terduga teroris dan organisasi teroris; alat sanksi finansial terarah; dasar UU 9/2013 Bab VII dan Peraturan Bersama 2015 | cocok | ppatk.go.id/dalam_negeri/read/1400/daftar-terduga-teroris-dan-organisasi-teroris-dttot.html |
| PN Jakarta Pusat menetapkan identitas; ada prosedur pencantuman, perpanjangan, penghapusan; keberatan ke PN Jakarta Pusat | cocok | halaman PPATK DTTOT yang sama |
| Pemblokiran serta merta atas dana milik atau dikuasai langsung/tidak langsung; Polri meneruskan DTTOT ke Bea Cukai | cocok | halaman PPATK DTTOT yang sama |
| PPATK memuat daftar DTTOT dan DPPSPM dalam PDF dan Excel; ada tautan prosedur PBB (focal point, Ombudsperson) | cocok | halaman PPATK DTTOT yang sama |
| Penegasan formal siapa "penerbit" DTTOT (Kapolri dan penetapan PN) | tak terverifikasi (hanya cuplikan hasil pencarian atas dokumen OJK; SEOJK 38 dan "Penyampaian DTTOT" berupa PDF terkompresi/ECONNRESET, tidak terbaca) | ojk.go.id/apu-ppt (SEOJK 38), ojk.go.id (Penyampaian DTTOT) |
| SEOJK 29/SEOJK.01/2019 mengubah SEOJK 38/SEOJK.01/2017 tentang pemblokiran serta merta dana nasabah yang tercantum dalam DTTOT | cocok | ojk.go.id/apu-ppt/id/peraturan/seojk/Pages/seojk-29-2019.aspx |
| OJK mengoperasikan SIGAP (Sistem Informasi Program APU PPT), panduan PJK 2023 | cocok | ojk.go.id/apu-ppt/id/informasi/materi/Pages/Panduan-Penggunaan-SIGAP.aspx |
| Registrasi SIGAP wajib, DTTOT disampaikan via SIGAP, laporan blokir dan nihil via SIGAP ke Polri (Densus 88) dengan tembusan OJK | cocok pada sumber sekunder (pasal.id, label jelas); PDF resmi tak terbaca | pasal.id/peraturan/se/se-ojk-29-seojk-01-2019-2019 |
| Tenggat pemblokiran dalam jam atau hari | tak terverifikasi (teks hanya menyebut "serta merta" pada sumber sekunder; PDF resmi tak terbaca) | pasal.id (sekunder) |
| PADG BI 15/2025 berlaku 30 Juni 2025, turunan PBI 10/2024; laporan blokir DTTOT ke Polri, DPPSPM ke PPATK, tembusan ke BI | cocok | bi.go.id/id/publikasi/peraturan/Pages/PADG_152025.aspx |
| Peraturan Bersama DTTOT 2015: nomor 01/1.02/PPATK/2/15, berlaku 11 Feb 2015, diubah 2025 | tak terverifikasi (halaman JDIH PPATK gagal dibaca: Parse Error; angka hanya dari judul hasil pencarian dan cuplikan) | jdih.ppatk.go.id/dokumen/detail/666 |
| Sanksi PBB 1267 berupa pembekuan aset, larangan perjalanan, embargo senjata; ada Ombudsperson dan focal point | cocok (daftar topik halaman komite); rincian cara kerja tak terbaca | main.un.org/securitycouncil/en/sanctions/1267 |
| Rekomendasi FATF (mis. sanksi finansial terarah) | tak terverifikasi (fatf-gafi.org mengembalikan 403; tidak disiasati) | fatf-gafi.org |
| Penyimpangan dari profil/pola transaksi pengguna jasa termasuk definisi TKM menurut pedoman PPATK | cocok | ppatk.go.id/pelaporan/read/50/pedoman-pelaporan.html |
| Frekuensi pembaruan DTTOT dan saluran pasti per sektor | tak terverifikasi (tidak tertulis pada halaman yang terbaca) | ppatk.go.id, ojk.go.id |
| Teknik pencocokan fuzzy, transliterasi, daftar putih, segmentasi, tuning, adverse media | praktik umum, bukan klaim sumber | - |

Catatan ini rujukan metode, bukan nasihat hukum atau pernyataan kepatuhan.

## Verifikasi (2026-11-05)
Klaim yang dikutip dicek ke sumber resmi atau catatan regulasi yang sudah terverifikasi. Isi praktik umum dalam catatan ditulis dari praktik umum, bukan dikutip dari standar.
- POJK 8/2023, UU 8/2010, POJK 17/2023, POJK 21/2023, POJK 44/2024 (catatan kit, status verified 2026-10-30 atau 2026-11-02): catatan di 03-resources/R-23-MB dan R-24-MB
