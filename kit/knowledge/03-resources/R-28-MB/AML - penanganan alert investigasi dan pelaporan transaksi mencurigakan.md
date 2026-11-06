---
node_id: met-fka-alert-investigasi-str
node_para: resource
title: AML - penanganan alert, investigasi, dan pelaporan transaksi mencurigakan
type: method
status: aktif
source: rekomendasi
updated: 2026-11-04
verified: 2026-11-05
summary: Alur dari alert ke kasus, isi dokumentasi investigasi, keputusan melapor atau tidak, pelaporan TKM ke PPATK lewat goAML, larangan tipping-off, tindak lanjut hubungan usaha, retensi, dan kualitas laporan.
part_of: [Fraud KYC dan AML operasi]
relates: [UU 8 Tahun 2010 pencegahan dan pemberantasan TPPU, POJK 8 Tahun 2023 program APU PPT dan PPPSPM di sektor jasa keuangan, PBI 10 2024 penerapan APU PPT dan PPPSPM, AML - pemantauan transaksi dan penyaringan sanksi DTTOT, AML - penilaian risiko dan pendekatan berbasis risiko, KYC - onboarding CDD EDD dan pemilik manfaat, Rahasia bank - UU Perbankan dan POJK 44 Tahun 2024, Matriks kewajiban lintas regulasi BI OJK PDP, Operasionalisasi kepatuhan pelindungan data pribadi, Fraud - scam akun mule dan pengambilalihan akun pola dan respons, Fraud dan AML - tata kelola program KPI dan pengujian, Fraud dan AML - desain sistem dan data, Fraud KYC dan AML operasi]
---
## Inti
- **Alert bukan kecurigaan**; kecurigaan adalah kesimpulan investigasi. Alur: alert, triase, investigasi level 1 dan 2, keputusan, tindak lanjut.
- **Keputusan melapor milik pejabat berwenang**, bukan sistem atau analis sendirian. Keputusan **tidak melapor** juga dicatat beserta alasannya.
- **TKM** dirumuskan di pedoman PPATK (menyimpang dari profil, menghindari pelaporan, dari tindak pidana); pakai sebagai daftar periksa.
- **Pelaporan lewat goAML**. Tenggat dan sanksi dibaca dari [[UU 8 Tahun 2010 pencegahan dan pemberantasan TPPU]], bukan dari catatan ini.
- **Anti tipping-off sejak alert pertama**; tindak lanjut tidak otomatis penutupan akun.
- **Kualitas laporan diukur**: kelengkapan identitas dan transaksi, uraian naratif, indikasi tindak pidana asal.

## Detail
### Dari alert ke kasus
| Tahap | Tujuan | Keluaran | Catatan |
|---|---|---|---|
| Triase | Pisahkan alert yang jelas bukan masalah dari yang perlu dilihat | Disposisi singkat: tutup dengan alasan, atau buka kasus | Alasan penutupan baku (pilihan terbatas), bukan teks bebas saja |
| Investigasi level 1 | Kumpulkan fakta: profil KYC, riwayat transaksi, tujuan dana, relasi, hasil penyaringan | Ringkasan temuan dan rekomendasi: tutup, eskalasi, atau minta data | Gunakan data yang sudah ada dulu; permintaan informasi ke nasabah hati-hati terhadap tipping-off |
| Investigasi level 2 | Analisis mendalam: rantai dana, pihak berelasi, pola lintas rekening, informasi publik, bantuan unit fraud | Kesimpulan terdokumentasi dan usulan keputusan | Untuk kasus kompleks, nilai besar, nasabah berisiko tinggi, atau PEP |
| Eskalasi | Sampaikan kepada pejabat berwenang untuk keputusan | Keputusan: lapor, tidak lapor, pantau, tutup hubungan | Pemisahan tugas: pemutus bukan analis yang sama |
| Pelaporan | Susun dan kirim laporan | Bukti kirim, nomor rujukan | Lihat bagian pelaporan |
| Tindak lanjut | Pantau, batasi, tutup hubungan, tanggapi permintaan resmi | Catatan keputusan dan tanggal | Lihat bagian tindak lanjut |

Ukuran waktu internal (umur alert, waktu di tiap tahap, kasus yang melewati tenggat internal) ditampilkan ke pemilik proses; angka tenggat dibuat dari kebijakan Anda dan tenggat regulasi sebagai batas luar.

### Isi dokumentasi investigasi
| Unsur | Isi |
|---|---|
| Identitas kasus | Nomor, tanggal alert, tanggal buka dan tutup, pemilik, skenario pemicu |
| Profil | Hasil KYC, tingkat risiko, pemilik manfaat, tujuan hubungan usaha, sumber dana yang diketahui |
| Transaksi | Daftar transaksi yang dianalisis, rentang waktu, nilai, pihak lawan, kanal |
| Analisis | Mengapa menyimpang dari profil; hipotesis pembanding (penjelasan sah) dan hasil pengujiannya |
| Bukti | Dokumen dan tangkapan data yang dipakai, dengan asal dan waktu |
| Penyaringan | Hasil terhadap DTTOT, sanksi, PEP, adverse media |
| Keputusan | Lapor, tidak lapor, pantau; **alasan**; pemutus; tanggal |
| Tindak lanjut | Rencana dan hasil (pemantauan, batasan, penutupan, permintaan resmi) |
| Jejak akses | Siapa membuka kasus dan kapan (untuk kerahasiaan) |

Prinsipnya: orang lain yang membaca dokumen enam bulan kemudian dapat mengikuti penalaran tanpa bertanya. Data pribadi di dokumen kasus dibatasi dan diakses seperlunya ([[Operasionalisasi kepatuhan pelindungan data pribadi]]).

### Keputusan melapor atau tidak
| Pertimbangan | Pertanyaan |
|---|---|
| Ada penjelasan sah yang terbukti? | Dokumen pendukung, tujuan usaha, riwayat konsisten |
| Rumusan TKM terpenuhi? | Salah satu unsur di pedoman PPATK (menyimpang dari profil, menghindari pelaporan, diduga dari tindak pidana, diminta PPATK) |
| Perilaku berulang atau berpola? | Beberapa alert serupa memperkuat |
| Ada indikasi tindak pidana asal? | Untuk kolom indikasi di laporan |
| Kecurigaan sudah timbul walau transaksi batal atau ditolak? | Definisi TKM di halaman PPATK mencakup transaksi yang dilakukan atau batal dilakukan |
| Ada kewajiban lain terpicu? | Mis. kecocokan DTTOT (blokir serta merta, lihat [[AML - pemantauan transaksi dan penyaringan sanksi DTTOT]]) |

Bila ragu, eskalasi, jangan menutup sendiri. Keputusan tidak melapor dicatat dengan alasan yang dapat diuji ulang. Keputusan melapor tidak bergantung pada kepastian bahwa kejahatan terjadi; ukurannya adalah kecurigaan yang beralasan sesuai rumusan di peraturan.

### Pelaporan ke PPATK
| Hal | Isi menurut sumber | Catatan |
|---|---|---|
| Kanal | Laporan LTKM, LTKT, LTKL, dan LT wajib dilakukan elektronik lewat aplikasi goAML; pelaporan non-elektronik hanya dalam empat kondisi (mis. fasilitas belum tersedia di daerah pelapor, atau gangguan sistem PPATK) | Halaman pedoman pelaporan PPATK |
| Dasar tata cara | Peraturan Kepala PPATK 1/2021: tata cara LTKM, LTKT, LTKL bagi PJK lewat goAML; 2/2021 untuk penyedia barang dan jasa; 3/2021 untuk profesi | Judul yang tertera di halaman PPATK; teks pasal tidak dibaca |
| Pedoman identifikasi | PER-04/1.02/PPATK/03/2014 (perubahan PER-11/1.02/PPATK/06/2013) bagi PJK; KEP-13/1.02.2/PPATK/02/08 untuk TKM terkait pendanaan terorisme; PER-02/1.02/PPATK/02/15 untuk profil, negara, bisnis, produk, atau jasa berisiko tinggi | Halaman PPATK memuat peringatan bahwa beberapa nomor tidak konsisten dengan tautan; cek versi terbaru di JDIH PPATK |
| Tenggat TKM | Baca catatan [[UU 8 Tahun 2010 pencegahan dan pemberantasan TPPU]] (lapor TKM dalam 3 hari kerja) | Halaman pedoman PPATK yang dibaca tidak memuat tenggat LTKM; hanya transfer dana dari dan ke luar negeri 14 hari kerja sejak tanggal transaksi |
| Pelapor BI | PJP non-bank melapor ke BI dan PPATK menurut PBI 10/2024 (Pasal 60-61) | Lihat [[PBI 10 2024 penerapan APU PPT dan PPPSPM]] |
| Pelapor OJK | PJK melapor menurut POJK 8/2023 | Lihat [[POJK 8 Tahun 2023 program APU PPT dan PPPSPM di sektor jasa keuangan]] |
| Sanksi keterlambatan | Ada peraturan PPATK 1/2024 tentang sanksi administratif atas pelanggaran kewajiban pelaporan | Teksnya tidak terbaca; jangan mengutip angka |

**Penyusunan laporan**: satu laporan dapat memuat beberapa transaksi dan perlu mencantumkan indikasi tindak pidana asal (sumber: cuplikan; belum dibaca langsung, lihat jejak). Uraian naratif: ringkas, kronologis, menjawab mengapa transaksi tidak wajar menurut profil, tanpa opini yang tidak didukung. Lampirkan hanya yang diminta format. Simpan salinan, bukti kirim, dan nomor rujukan.

**Pendaftaran dan akun goAML**: pelapor baru mendaftar dan memperbarui data; kelola akun pengguna dengan pemisahan tugas dan cabut akses saat staf berpindah (praktik umum).

### Anti tipping-off dan kerahasiaan
- Larangan memberitahukan adanya laporan atau analisis dan sanksi pidananya dibaca dari [[UU 8 Tahun 2010 pencegahan dan pemberantasan TPPU]] (Pasal 12 menurut catatan itu); BI menetapkan hal serupa untuk PJP non-bank ([[PBI 10 2024 penerapan APU PPT dan PPPSPM]], Pasal 52).
- **Rancang agar mustahil bocor secara tidak sengaja**: status kasus tidak tampil di layar layanan, templat respons penolakan tidak menyebut "laporan" atau "kecurigaan", akses kasus dibatasi dan tercatat, dan staf lini depan hanya melihat instruksi tindakan ("eskalasi ke tim X") tanpa alasan.
- Pertanyaan tambahan ke nasabah (permintaan dokumen) wajar sebagai CDD atau EDD; tidak disampaikan sebagai tuduhan.
- Rahasia bank dan pengecualian pengungkapan kepada otoritas dibaca di [[Rahasia bank - UU Perbankan dan POJK 44 Tahun 2024]]; tumpang tindih dengan pelindungan data pribadi ada di [[Matriks kewajiban lintas regulasi BI OJK PDP]].

### Tindak lanjut
| Pilihan | Kapan dipertimbangkan | Catatan |
|---|---|---|
| Pemantauan ditingkatkan | Kecurigaan belum cukup atau sudah dilaporkan tetapi hubungan berlanjut | Tetapkan jangka waktu dan pemilik tinjauan |
| EDD dan peninjauan hubungan | Risiko naik atau profil perlu dikonfirmasi | Hubungkan ke [[KYC - onboarding CDD EDD dan pemilik manfaat]] |
| Pembatasan (limit, fitur) atau penolakan transaksi | Risiko tinggi tetapi belum ada dasar menutup | Penjelasan ke nasabah netral |
| Penundaan transaksi | Ada kewenangan dalam peraturan (BI menyebut penundaan transaksi di PBI 10/2024, Pasal 37; judul pedoman PPATK tentang penghentian sementara dan penundaan transaksi tercantum di halaman PPATK) | Baca peraturan; teks pedoman PPATK tidak dibaca |
| Penutupan hubungan usaha | Risiko tidak dapat dimitigasi, identitas tidak dapat diverifikasi, atau instruksi resmi | Keputusan pejabat berwenang; jaga agar tidak membocorkan laporan; atur dana yang tersisa sesuai prosedur |
| Permintaan penegak hukum atau PPATK | Surat resmi | Verifikasi keaslian dan dasar kewenangan; tanggapi lewat satu pintu dan catat; batas pengungkapan ke [[Rahasia bank - UU Perbankan dan POJK 44 Tahun 2024]] |

Konteks skala (siaran pers OJK 14 Juli 2026): hingga Mei 2026 tercatat 32.454 rekening diblokir setelah proses EDD, 51,2 ribu hubungan usaha ditutup, dan 2,8 juta calon nasabah ditolak; laporan transaksi mencurigakan dengan indikasi pidana asal judi online naik 260,03% pada 2025. Angka ini gambaran industri dari OJK, bukan target untuk organisasi Anda.

### Retensi dokumen
Dokumen identitas dan transaksi, serta catatan kasus dan keputusan, disimpan sesuai kewajiban penatausahaan (UU 8/2010: paling singkat 5 tahun sejak hubungan usaha berakhir menurut [[UU 8 Tahun 2010 pencegahan dan pemberantasan TPPU]]). Tumpang tindih dengan penghapusan data pribadi dibahas di [[Matriks kewajiban lintas regulasi BI OJK PDP]] dan diputuskan compliance/legal. Pastikan bukti pelaporan (salinan, bukti kirim) ikut disimpan dan dapat ditemukan lewat nomor kasus.

### Kualitas dan pengukuran
| Ukuran | Maksud |
|---|---|
| Alert ke kasus, kasus ke laporan | Presisi skenario; masukan tuning ([[AML - pemantauan transaksi dan penyaringan sanksi DTTOT]]) |
| Umur alert dan kasus, melewati tenggat internal | Beban dan kecukupan sumber daya |
| Sampel kendali mutu keputusan (tutup dan lapor) | Konsistensi antar analis; keputusan tidak lapor ditinjau pihak lain |
| Laporan dikembalikan atau diminta lengkapi | Kualitas isi |
| Waktu dari kecurigaan terbentuk ke laporan terkirim | Ketepatan waktu |

Tinjauan program, pelatihan, dan pengujian independen ada di [[Fraud dan AML - tata kelola program KPI dan pengujian]]; desain data dan sistem kasus di [[Fraud dan AML - desain sistem dan data]]. Bila kasus bersumber dari penipuan atau akun penampung, koordinasi dengan unit fraud mengikuti [[Fraud - scam akun mule dan pengambilalihan akun pola dan respons]].

### Jejak verifikasi (2026-11-04)
| Klaim | Hasil | Sumber |
|---|---|---|
| Pelaporan LTKM, LTKT, LTKL, LT wajib elektronik via goAML; non-elektronik hanya empat kondisi | cocok | ppatk.go.id/pelaporan/read/50/pedoman-pelaporan.html |
| Definisi TKM (menyimpang dari profil; menghindari pelaporan; harta diduga dari tindak pidana, dilakukan atau batal; diminta PPATK) | cocok | halaman PPATK yang sama |
| Peraturan Kepala PPATK 1/2021, 2/2021, 3/2021 (PJK, PBJ, Profesi via goAML); daftar pedoman identifikasi TKM | cocok (judul di halaman; halaman bertanggal 2016 tetapi memuat rujukan 2021, dan ada ketidakkonsistenan nomor, diperingatkan) | halaman PPATK yang sama |
| TKL transfer dana dari/ke luar negeri 14 hari kerja sejak tanggal transaksi | cocok | halaman PPATK yang sama |
| Tenggat LTKM 3 hari kerja | cocok pada catatan regulasi yang ada; tak terverifikasi pada halaman PPATK yang dibaca (tidak memuat tenggat LTKM) | catatan UU 8/2010; ppatk.go.id |
| Isi Peraturan PPATK 1/2021 dan 1/2024 (sanksi administratif pelaporan), angka denda dan tahapan | tak terverifikasi (JDIH 404; PDF terkompresi tak terbaca) | jdih.ppatk.go.id, ppid.ppatk.go.id |
| Satu laporan dapat memuat banyak transaksi dan wajib mengisi minimal satu indikasi tindak pidana | tak terverifikasi (hanya cuplikan hasil pencarian; dokumen tidak dibuka) | ppatk.go.id |
| PADG 15/2025: penyelenggara wajib melapor TKM ke PPATK; laporan blokir DTTOT ke Polri, tembusan ke BI | cocok (halaman memuat; tidak memuat ketentuan tipping-off dan retensi) | bi.go.id/id/publikasi/peraturan/Pages/PADG_152025.aspx |
| Tipping-off Pasal 12 UU 8/2010; retensi 5 tahun; PBI 10/2024 Pasal 37 dan 52 | cocok pada catatan regulasi yang ada (tidak diverifikasi ulang di sini) | catatan UU 8/2010 dan PBI 10/2024 |
| Angka OJK: 32.454 rekening diblokir setelah EDD, 51,2 ribu hubungan ditutup, 2,8 juta calon nasabah ditolak (hingga Mei 2026); TKM judi online naik 260,03% pada 2025 | cocok | ojk.go.id (SP 139/DKPU/OJK/VII/2026, 14 Juli 2026) |
| Alur triase, level 1/2, isi dokumentasi, keputusan tidak lapor beralasan, desain anti-bocor, ukuran kualitas | praktik umum, bukan klaim sumber | - |

Catatan ini rujukan metode, bukan nasihat hukum atau pernyataan kepatuhan.

## Verifikasi (2026-11-05)
Klaim yang dikutip dicek ke sumber resmi atau catatan regulasi yang sudah terverifikasi. Isi praktik umum dalam catatan ditulis dari praktik umum, bukan dikutip dari standar.
- POJK 8/2023, UU 8/2010, POJK 17/2023, POJK 21/2023, POJK 44/2024 (catatan kit, status verified 2026-10-30 atau 2026-11-02): catatan di 03-resources/R-23-MB dan R-24-MB
