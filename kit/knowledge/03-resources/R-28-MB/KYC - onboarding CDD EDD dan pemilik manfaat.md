---
node_id: met-fka-kyc-onboarding
node_para: resource
title: KYC - onboarding CDD EDD dan pemilik manfaat
type: method
status: aktif
source: rekomendasi
updated: 2026-11-04
verified: 2026-11-05
summary: Cara mengoperasikan dan merancang alur KYC: identifikasi, verifikasi, e-KYC, penyaringan, peringkat risiko, CDD/EDD, pemilik manfaat, PEP, re-KYC, penolakan, dan penyimpanan bukti.
part_of: [Fraud KYC dan AML operasi]
relates: [UU 8 Tahun 2010 pencegahan dan pemberantasan TPPU, POJK 8 Tahun 2023 program APU PPT dan PPPSPM di sektor jasa keuangan, PBI 10 2024 penerapan APU PPT dan PPPSPM, POJK 21 Tahun 2023 tentang Layanan Digital oleh Bank Umum, UU 27 2022 pelindungan data pribadi, Privacy by design RoPA dan DPIA, AML - kerangka FATF dan standar internasional (penunjuk), AML - penilaian risiko dan pendekatan berbasis risiko, AML - pemantauan transaksi dan penyaringan sanksi DTTOT, AML - penanganan alert investigasi dan pelaporan transaksi mencurigakan, Fraud - scam akun mule dan pengambilalihan akun pola dan respons, Fraud dan AML - desain sistem dan data]
---

# KYC - onboarding CDD EDD dan pemilik manfaat

Catatan ini membahas cara kerja dan cara merancang alur KYC. Pasal, ambang, dan tenggat ada di catatan regulasi yang ditunjuk; di sini hanya hal operasional dan hal baru yang sempat dicek.

## Inti

- **Onboarding adalah pipa berurutan dengan gerbang keputusan**; verifikasi pemilik manfaat selesai **sebelum** hubungan usaha dibuka (ringkasan OJK).
- **Intensitas mengikuti risiko**: CDD sederhana (risiko rendah), standar, dan EDD (risiko tinggi, PEP). Peringkat dari [[AML - penilaian risiko dan pendekatan berbasis risiko]].
- **Pemilik manfaat selalu orang perseorangan**; CDD atasnya berlaku untuk semua nasabah, termasuk emiten dan lembaga negara.
- **e-KYC adalah rantai kontrol**; tiap mata rantai punya tingkat gagal dan wajib jalur manual.
- **Pihak ketiga boleh membantu verifikasi**, tanggung jawab tetap di lembaga (ringkasan OJK).
- **KYC berlanjut**: pemantauan dan pengkinian berbasis pemicu dirancang sejak awal.
- **Tiap tahap memproses data sensitif**; rancang minimisasi dan retensi bersama [[Privacy by design RoPA dan DPIA]].

## Detail

### 1. Alur operasional onboarding

| Tahap | Tujuan | Keluaran dan keputusan | Catatan rancangan |
|---|---|---|---|
| Identifikasi | Mengumpulkan data calon nasabah dan tujuan hubungan | Profil: identitas, pekerjaan atau usaha, tujuan, perkiraan aktivitas, sumber dana bila perlu | Perkiraan aktivitas menjadi pembanding pemantauan transaksi kelak |
| Verifikasi dokumen | Memastikan dokumen asli, utuh, dan milik pemohon | Lulus, gagal, atau perlu tinjauan manual | Deteksi manipulasi gambar, kesesuaian format, kedaluwarsa |
| Verifikasi biometrik | Mengikat orang ke identitas | Skor kecocokan wajah dan skor liveness | Tetapkan ambang per kanal; simpan skor, bukan hanya lulus atau gagal |
| Pencocokan data kependudukan | Mencocokkan NIK dan atribut ke sumber otoritatif | Cocok, cocok sebagian, tidak cocok, sumber tidak tersedia | Putuskan di muka perlakuan cocok sebagian dan galat teknis (antrean manual, bukan lolos otomatis) |
| Penyaringan | Mencocokkan nama dan pemilik manfaat ke daftar sanksi, DTTOT, PEP, dan media negatif | Tanpa kecocokan, kecocokan potensial, kecocokan pasti | Detail penyaringan di [[AML - pemantauan transaksi dan penyaringan sanksi DTTOT]] |
| Pemeringkatan risiko | Menentukan tingkat risiko awal | Rendah, menengah, tinggi, atau tidak dapat diterima | Metodologi di [[AML - penilaian risiko dan pendekatan berbasis risiko]] |
| Keputusan | Terima, terima bersyarat, tolak, eskalasi | Keputusan tercatat dengan alasan dan pemutus | Risiko tinggi dan PEP butuh persetujuan pejabat yang ditetapkan kebijakan |

Prinsip rancangan: pisahkan "gagal teknis" dari "gagal substansi" agar penolakan tidak keliru dicatat sebagai indikasi kejahatan, dan sebaliknya.

### 2. CDD standar, sederhana, dan EDD

| Aspek | CDD sederhana | CDD standar | EDD |
|---|---|---|---|
| Pemicu | Area berisiko rendah menurut penilaian lembaga | Risiko menengah atau default | Risiko tinggi, PEP, geografi atau produk berisiko, pola janggal |
| Data dan verifikasi | Lebih ringan, tetap ada identifikasi dan verifikasi | Identitas, pemilik manfaat, tujuan hubungan | Tambahan: sumber dana dan sumber kekayaan, bukti pendukung, kunjungan atau wawancara |
| Persetujuan | Otomatis sesuai kebijakan | Petugas atau otomatis | Pejabat senior |
| Pemantauan | Tetap ada, ambang lebih longgar | Standar | Lebih ketat dan sering |
| Tinjauan ulang | Lebih jarang | Berkala | Paling sering |

Batas penting: pemangkasan langkah untuk risiko rendah harus dapat dibenarkan oleh penilaian tertulis. Standar FATF sejak pembaruan Februari 2025 mendorong tindakan sederhana pada skenario berisiko lebih rendah dan memperlakukan bisnis tanpa tatap muka sebagai potensial berisiko tinggi hanya bila mitigasinya tidak memadai (lihat [[AML - kerangka FATF dan standar internasional (penunjuk)]]). Untuk PJP non-bank, aturan Bank Indonesia yang berlaku ada di [[PBI 10 2024 penerapan APU PPT dan PPPSPM]]; untuk bank dan LJK di bawah OJK lihat [[POJK 8 Tahun 2023 program APU PPT dan PPPSPM di sektor jasa keuangan]].

### 3. e-KYC dan liveness: rantai kontrol

| Lapisan | Fungsi | Titik lemah yang dirancang | Mitigasi umum |
|---|---|---|---|
| Pencocokan data kependudukan | Mengonfirmasi NIK dan atribut ke sumber resmi | Data cocok tidak membuktikan pemohon adalah pemiliknya | Gabungkan dengan biometrik dan sinyal perangkat |
| Pencocokan wajah | Mengikat wajah swafoto ke foto otoritatif | Foto kualitas buruk, kembar, perubahan wajah | Jalur banding manual, ambang per segmen |
| Liveness | Membedakan orang hadir dari foto, video, atau topeng | Serangan presentasi dan injeksi kamera, media sintetis | Liveness aktif atau pasif, deteksi virtual camera dan perangkat teremulasi, pengujian berkala |
| Sinyal perangkat dan jaringan | Mengaitkan banyak akun ke satu perangkat atau pola | Perangkat bersama yang sah | Gunakan sebagai sinyal risiko, bukan penolakan otomatis |
| Verifikasi tatap muka elektronik | Petugas bertemu calon nasabah secara real-time dan online | Mutu proses petugas | Skrip, rekaman sesuai kebijakan, pelatihan |

Menurut ringkasan atas teks POJK 8/2023 yang tersedia, aturan itu membedakan tiga cara verifikasi (tatap muka langsung, tatap muka elektronik, tanpa tatap muka elektronik) dan, untuk yang tanpa tatap muka, meminta faktor keaslian tambahan; naskah PDF tidak terbaca penuh, jadi baca catatan POJK 8 sebelum bersandar pada rinciannya. PPATK menyebut deepfake dan pemalsuan identitas sebagai ancaman baru dalam NRA 2026 (sumber sekunder, lihat jejak), sehingga uji ketahanan liveness dan pemantauan tingkat penerimaan mencurigakan layak masuk program pengujian di [[Fraud dan AML - tata kelola program KPI dan pengujian]]. Pola pengambilalihan akun pasca onboarding ada di [[Fraud - scam akun mule dan pengambilalihan akun pola dan respons]]. Kerangka layanan digital bank: [[POJK 21 Tahun 2023 tentang Layanan Digital oleh Bank Umum]].

### 4. Data kependudukan sebagai sumber verifikasi

Lembaga keuangan di Indonesia telah lama memverifikasi NIK dan data biometrik wajah ke Dukcapil lewat kerja sama langsung atau platform penyelenggara; pemberitaan menyebut mitra hanya diberi akses verifikasi, bukan salinan data (sumber sekunder 2019-2021; kondisi terkini dan tarif tidak terverifikasi). Implikasi rancangan:

- Perlakukan hasil Dukcapil sebagai sinyal ketergantungan eksternal: sediakan batas waktu, percobaan ulang, dan alur manual saat layanan tidak tersedia.
- Catat versi dan waktu respons yang dipakai untuk keputusan, supaya keputusan dapat direkonstruksi.
- Dasar pemrosesan dan perjanjian pemrosesan data untuk biometrik mengikuti [[UU 27 2022 pelindungan data pribadi]] dan [[Operasionalisasi kepatuhan pelindungan data pribadi]].

### 5. Pemilik manfaat (beneficial owner) badan usaha

Pemilik manfaat selalu orang perseorangan, bukan badan hukum. Perpres 13/2018 (sumber sekunder) memuat kriteria untuk perseroan terbatas berupa kepemilikan saham atau hak suara di atas 25 persen, penerimaan laba tahunan di atas 25 persen, atau kewenangan mengangkat dan memberhentikan direksi dan komisaris; badan usaha lain memakai ukuran yang disesuaikan. Status dan teks resmi perlu dicek ke sumber hukum primer sebelum dijadikan dasar kebijakan.

Langkah operasional umum:

1. Minta dokumen pendirian, pengesahan, akta perubahan terakhir, dan struktur kepemilikan; pecah lapis demi lapis sampai orang perseorangan.
2. Bandingkan dengan sumber independen (registri korporasi, pelaporan pemilik manfaat bila dapat diakses) dan catat perbedaannya.
3. Bila tak ada orang dengan kepemilikan atau kendali melewati ambang, gunakan kriteria kendali lain lalu pejabat senior sebagai pilihan terakhir, dan dokumentasikan alasannya. Urutan ini adalah praktik umum, bukan klaim sumber; ikuti urutan pada catatan regulasi.
4. Verifikasi dan saring setiap pemilik manfaat seperti nasabah (identitas, sanksi, PEP); jika pemilik manfaat adalah PEP, perlakuan EDD berlaku (menurut ringkasan teks OJK, belum terverifikasi pasal).
5. Tinjau ulang saat ada perubahan akta, perubahan pengurus, atau pemicu lain.

Sinyal struktur yang layak perhatian tinjauan (dari panduan Wolfsberg RBA Juni 2026): rantai kepemilikan kompleks tanpa alasan bisnis jelas, pemegang saham nominee atau saham atas unjuk, entitas yang baru berdiri, dan industri padat tunai. Sinyal ini memicu pendalaman, bukan penolakan otomatis.

### 6. PEP

Panduan Wolfsberg tentang PEP menganjurkan pendekatan berbasis risiko untuk PEP asing maupun domestik, tidak memperlakukan semua PEP asing otomatis berisiko tinggi, dan menolak prinsip "sekali PEP selamanya" (lihat jejak). Rancangan praktis: sumber daftar PEP dengan kualitas data yang diuji, aturan kecocokan nama yang terdokumentasi, perluasan ke keluarga dekat dan rekan dekat sesuai definisi regulasi, persetujuan pejabat senior, dan aturan kapan status PEP dicabut atau dipertahankan. Ketentuan PEP regulasi ada di [[PBI 10 2024 penerapan APU PPT dan PPPSPM]] dan [[POJK 8 Tahun 2023 program APU PPT dan PPPSPM di sektor jasa keuangan]].

### 7. Pemantauan berkelanjutan dan re-KYC

| Jenis | Pemicu | Isi |
|---|---|---|
| Berkala | Siklus mengikuti tingkat risiko (lebih sering untuk risiko tinggi) | Pengkinian data, pemeriksaan dokumen kedaluwarsa, penyaringan ulang, penilaian ulang risiko |
| Berbasis pemicu | Alert pemantauan transaksi, perubahan profil atau pemilik manfaat, berita negatif, pembaruan daftar sanksi, permintaan produk baru | Tinjauan terarah, bukan seluruh KYC |
| Penyaringan terus-menerus | Pembaruan daftar | Saring ulang basis nasabah tiap daftar berubah, bukan hanya saat onboarding |

Panduan Wolfsberg RBA 2026 menyebut bahwa perilaku nasabah dinilai terhadap tujuan, perkiraan aktivitas, dan profil yang diketahui; perubahan profil berulang tanpa penjelasan dan jawaban mengelak termasuk sinyal. Siklus tinjauan dan SLA adalah praktik umum; tetapkan sendiri lewat kebijakan. Penanganan alert ada di [[AML - penanganan alert investigasi dan pelaporan transaksi mencurigakan]].

### 8. Penolakan, penghentian, dan penutupan hubungan

- **Tolak atau tunda** bila identitas tidak dapat dipastikan atau pemilik manfaat tidak teridentifikasi; kewajiban dasarnya ada di [[UU 8 Tahun 2010 pencegahan dan pemberantasan TPPU]].
- **Jangan beritahu** nasabah tentang pelaporan transaksi mencurigakan (tipping off); skrip penolakan harus netral dan tidak menyebut dugaan.
- **Pertimbangkan pelaporan** untuk percobaan transaksi atau pembukaan hubungan yang ditolak bila mencurigakan; standar FATF R.20 mencakup transaksi yang dicoba (lihat jejak).
- **Penutupan** perlu kriteria tertulis dan keputusan terdokumentasi. FATF menegaskan sejak 2014 bahwa penghentian hubungan dilakukan kasus per kasus bila risiko tidak dapat dimitigasi, bukan pemutusan massal (de-risking) satu segmen.
- **Dampak ikutan**: dana yang tersisa, pemblokiran atas DTTOT, dan permintaan aparat memerlukan prosedur terpisah. Batasan pembukaan data di [[Rahasia bank - UU Perbankan dan POJK 44 Tahun 2024]].

### 9. Penyimpanan bukti dan jejak keputusan

| Yang disimpan | Mengapa | Catatan |
|---|---|---|
| Dokumen identitas dan pemilik manfaat, hasil verifikasi | Pembuktian CDD | Jangka retensi minimum ada di catatan UU 8/2010; FATF R.11 mengatur pencatatan, rinci jangka tidak terverifikasi di sini |
| Skor biometrik, versi model, respons sumber data | Rekonstruksi keputusan | Minimalkan penyimpanan gambar sesuai dasar pemrosesan |
| Hasil penyaringan dan penyelesaian kecocokan | Bukti uji tuntas | Simpan alasan penutupan kecocokan |
| Keputusan, pemutus, waktu, alasan | Akuntabilitas | Hindari penimpaan; tambah catatan baru |
| Log akses data KYC | Pengawasan internal | Kaitkan ke kontrol akses |

Arsitektur data dan penyimpanan: [[Fraud dan AML - desain sistem dan data]]. Peta kewajiban lintas regulasi: [[Matriks kewajiban lintas regulasi BI OJK PDP]].

### Jejak verifikasi (2026-11-04)

| Klaim | Hasil | Sumber |
|---|---|---|
| CDD sederhana hanya untuk area berisiko rendah menurut penilaian PJK | cocok | Siaran pers OJK POJK 8/2023 (ojk.go.id/apu-ppt, dibaca via WebFetch) |
| CDD atas pemilik manfaat berlaku untuk semua jenis nasabah termasuk emiten dan lembaga negara | cocok | Siaran pers OJK yang sama |
| POJK 8/2023 menyempurnakan kerja sama dengan pihak ketiga untuk verifikasi tatap muka dan tanpa tatap muka elektronik (termasuk penyedia e-KYC) | cocok | Siaran pers OJK yang sama |
| Tiga cara verifikasi; faktor keaslian tambahan untuk tanpa tatap muka; verifikasi sebelum hubungan usaha; pemilik manfaat PEP kena EDD; hasil verifikasi milik PJK dan perjanjian memuat pelindungan data | tak terverifikasi (PDF POJK tidak terbaca lewat WebFetch; hanya kutipan dalam ringkasan WebSearch atas teks OJK) | ojk.go.id, POJK 8-2023.pdf |
| FATF R.10: CDD berlaku pula pada nasabah yang ada berdasarkan materialitas dan risiko | cocok pada ringkasan WebSearch atas dokumen FATF (halaman FATF menolak WebFetch dengan 403) | fatf-gafi.org, FATF Recommendations |
| FATF R.12: PEP asing butuh sistem manajemen risiko dan EDD pada hubungan berisiko lebih tinggi | cocok pada ringkasan WebSearch atas dokumen FATF (403 pada fetch langsung) | fatf-gafi.org, FATF Recommendations |
| FATF R.20: pelaporan mencakup transaksi yang dicoba, tanpa ambang jumlah | cocok pada ringkasan WebSearch atas dokumen FATF (403 pada fetch langsung) | fatf-gafi.org, FATF Recommendations |
| FATF R.11: pencatatan data CDD dan transaksi; jangka retensi lima tahun | tak terverifikasi (jangka tidak terbaca di sumber; pencatatan umum cocok) | fatf-gafi.org |
| Pembaruan FATF Februari 2025: tindakan sederhana didorong pada risiko rendah; non-face-to-face berisiko lebih tinggi hanya tanpa mitigasi | cocok pada ringkasan WebSearch atas halaman FATF (403 pada fetch langsung) | fatf-gafi.org, update-standards-promote-financial-conclusion-feb-2025 |
| Panduan Identitas Digital FATF (Maret 2020): onboarding jarak jauh dapat standar atau rendah risiko bila ID digital berjaminan memadai | cocok pada ringkasan WebSearch atas dokumen FATF | fatf-gafi.org, Guidance on Digital Identity |
| FATF: penghentian hubungan kasus per kasus, bukan de-risking massal (siaran Oktober 2014) | cocok pada ringkasan WebSearch atas halaman FATF | fatf-gafi.org, rba-and-de-risking |
| Wolfsberg PEP Guidance: pendekatan berbasis risiko, tidak otomatis tinggi untuk PEP asing, menolak "once a PEP always a PEP" | cocok | wolfsberg-group.org/resources/general/50 (dibaca via WebFetch) |
| Wolfsberg RBA Juni 2026: variabel tipe nasabah, industri, struktur kepemilikan, yurisdiksi, perilaku, penggunaan produk; sinyal perubahan profil berulang | cocok | wolfsberg-group.org/resources/aml-guidance/205 (WebFetch) dan ringkasan WebSearch atas PDF |
| Perpres 13/2018: kriteria pemilik manfaat PT lebih dari 25 persen saham, hak suara, atau laba, atau wewenang angkat-berhentikan direksi dan komisaris | cocok pada sumber sekunder (hukumonline, DDTC); status berlaku dan teks resmi tak terverifikasi | hasil WebSearch |
| Dukcapil melayani verifikasi NIK dan biometrik wajah untuk e-KYC; mitra hanya akses verifikasi | cocok pada sumber sekunder (bisnis.com, jpnn, industry.co.id, 2019-2021); kondisi terkini tak terverifikasi | hasil WebSearch |
| NRA 2026 menyebut deepfake, pemalsuan identitas, dan agen AI sebagai ancaman baru | cocok pada sumber sekunder (CNBC Indonesia, 28 Agustus 2026) | cnbcindonesia.com |
| Urutan alur onboarding, tahap rancangan, siklus re-KYC, desain jalur manual, penyimpanan skor | praktik umum, bukan klaim sumber | - |
| Urutan kriteria pemilik manfaat bila tak ada pemegang di atas ambang | praktik umum, bukan klaim sumber (baca catatan regulasi) | - |

Rujukan metode, bukan nasihat hukum atau pernyataan kepatuhan.

## Verifikasi (2026-11-05)
Klaim yang dikutip dicek ke sumber resmi atau catatan regulasi yang sudah terverifikasi. Isi praktik umum dalam catatan ditulis dari praktik umum, bukan dikutip dari standar.
- POJK 8/2023, UU 8/2010, POJK 17/2023, POJK 21/2023, POJK 44/2024 (catatan kit, status verified 2026-10-30 atau 2026-11-02): catatan di 03-resources/R-23-MB dan R-24-MB
