---
node_id: met-itcomp-bukti-continuous-compliance
node_para: resource
title: Bukti kepatuhan, kesiapan audit, dan continuous compliance
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-06
summary: Metode mengelola bukti kepatuhan (jenis, pemilik, kecukupan, retensi), uji kontrol lini 1-2, continuous control monitoring, compliance as code, integritas bukti, dan jebakan kepatuhan sesaat.
part_of: [IT compliance]
relates: [IT compliance - program kepatuhan TI, IT compliance - kerangka kontrol terpadu dan pemetaan, IT compliance - register kewajiban dan perubahan regulasi, IT compliance - kebijakan dan prosedur, Manajemen risiko pihak ketiga dan alih daya TI, Standar industri yang sering diminta - PCI DSS SOC 2 NIST CSF ISO 27701 ISO 22301, IT audit, Audit TI - IT General Controls (akses perubahan operasi pengembangan), Audit TI - temuan peringkat risiko laporan dan tindak lanjut, Secure SDLC - keamanan dalam siklus pengembangan, SRE dan observabilitas (SLI SLO alert postmortem), CI-CD dan manajemen rilis, Manajemen risiko berbasis ISO 31000]
---
## Inti
- **Kontrol tanpa bukti dianggap tidak berjalan.** Bukti adalah produk sampingan operasi, dirancang sejak kontrol ditulis.
- **Satu kontrol, satu pemilik bukti, satu lokasi sumber.** Bukti bergantung ingatan orang hilang saat ia pindah.
- **Bukti dinilai kecukupannya**: relevan, lengkap untuk periode, akurat, tepat waktu, dan sulit dipalsukan. Satu tangkapan layar jarang cukup.
- **Point-in-time lawan berkelanjutan**: lolos audit tahunan tidak berarti kontrol hidup di bulan ke-7; pantau dan lihat tren.
- **Tiga lapis uji**: lini pertama menguji kontrolnya, lini kedua menguji independen, audit internal menilai keseluruhan ([[IT audit]]).
- **Otomasi hanya untuk kontrol yang definisinya jelas**; kontrol kabur menghasilkan bukti kabur lebih cepat.
- **Penentuan "patuh" bukan di sini**: milik pejabat kepatuhan dan hukum; catatan ini hanya metode mengumpulkan dan menyajikan bukti.

## Detail
### Jenis bukti dan pemiliknya
| Jenis | Contoh | Sumber terbaik | Pemilik tipikal | Risiko mutu |
|---|---|---|---|---|
| Dokumen kebijakan dan prosedur | Kebijakan terbit, versi, persetujuan, bukti sosialisasi | Repositori dokumen berversi ([[IT compliance - kebijakan dan prosedur]]) | Pemilik kebijakan | Ada dokumen tetapi tak pernah dijalankan |
| Konfigurasi sistem | Pengaturan enkripsi, kebijakan password, aturan firewall | Ekspor konfigurasi atau pemindaian otomatis | Tim platform atau keamanan | Tangkapan layar tanpa tanggal atau tanpa sistem yang jelas |
| Log dan jejak audit | Log akses, perubahan hak akses, log admin | Sistem log terpusat ([[SRE dan observabilitas (SLI SLO alert postmortem)]]) | Tim operasi atau keamanan | Log tidak lengkap, retensi terlalu pendek, waktu tak sinkron |
| Tiket dan alur kerja | Perubahan, insiden, permintaan akses, persetujuan | Sistem tiket, riwayat status tak bisa diedit | Pemilik proses ITSM ([[IT Service Management]]) | Persetujuan diberikan setelah kejadian |
| Hasil uji | Pentest, pemindaian kerentanan, uji restore, uji DR | Laporan penguji plus tiket perbaikan | Pemilik uji | Temuan tanpa tindak lanjut |
| Catatan kegiatan | Pelatihan, tinjauan hak akses berkala, rapat komite | Daftar hadir, notulen, hasil tinjauan bertanda tangan | Pemilik kegiatan | Tinjauan sekadar "setuju semua" |
| Laporan pihak ketiga | Laporan SOC, sertifikat, hasil asesmen vendor | Penyedia ([[Audit TI - pihak ketiga dan alih daya laporan SOC dan ISAE 3402]]) | Pemilik hubungan vendor | Cakupan atau periode laporan tidak cocok |

### Uji kecukupan bukti (lima pertanyaan)
| Pertanyaan | Tanda bukti kurang |
|---|---|
| Relevan: apakah bukti ini benar-benar menunjukkan kontrol berjalan? | Bukti menunjukkan fitur ada, bukan fitur dipakai |
| Lengkap: mencakup seluruh periode dan populasi, atau hanya contoh terbaik? | Sampel dipilih sendiri oleh pemilik kontrol |
| Akurat: asalnya dari sistem sumber, bukan ketikan ulang? | Tabel disalin manual ke spreadsheet |
| Tepat waktu: dihasilkan saat kontrol berjalan, bukan direkonstruksi? | Tanda tangan persetujuan bertanggal setelah audit diumumkan |
| Tak berubah: bisa dibuktikan tidak diubah sejak dikumpulkan? | Berkas di folder bersama yang siapa pun dapat menimpa |

### Retensi bukti
| Pertanyaan | Cara memutuskan |
|---|---|
| Berapa lama bukti disimpan? | Ambil yang terpanjang dari: siklus audit internal dan eksternal, masa retensi dalam aturan sektor, dan kebutuhan sengketa. Masa minimum dibaca dari [[IT compliance - register kewajiban dan perubahan regulasi]] dan catatan regulasi terkait, bukan dari ingatan. |
| Bagaimana bila bukti memuat data pribadi? | Minimalkan (masking, kolom seperlunya), batasi akses, dan sertakan dalam jadwal penghapusan ([[Operasionalisasi kepatuhan pelindungan data pribadi]]) |
| Di mana disimpan? | Repositori bukti terpisah dari sistem produksi, akses baca untuk auditor, tulis terbatas, ada catatan akses |
| Kapan dihapus? | Saat masa retensi habis dan tidak ada penahanan hukum (legal hold); penghapusan dicatat |

### Kesiapan audit (audit readiness)
| Langkah | Isi |
|---|---|
| Kalender kontrol | Daftar kontrol, frekuensi uji, bukti yang akan dihasilkan, pemilik; satu sumber kebenaran ([[IT compliance - kerangka kontrol terpadu dan pemetaan]]) |
| Pelacak permintaan bukti | Setiap permintaan auditor atau regulator dicatat: peminta, tanggal, pemilik, status, tenggat |
| Paket bukti per kontrol | Folder baku: deskripsi kontrol, bukti periode, hasil uji, pengecualian, tindak lanjut |
| Uji coba (dry run) | Simulasi permintaan bukti 4 sampai 8 minggu sebelum audit; ukur berapa lama bukti ditemukan |
| Kamus istilah dan peta sistem | Auditor tidak harus menebak nama sistem; sediakan diagram ringkas dan daftar akun layanan |
| Pengelolaan temuan | Temuan lama harus punya status dan rencana; temuan berulang adalah sinyal kegagalan program ([[Audit TI - temuan peringkat risiko laporan dan tindak lanjut]]) |
| Juru bicara | Satu orang mengoordinasi jawaban agar tidak saling bertentangan; kepatuhan atau hukum meninjau sebelum dikirim |

### Uji kontrol berkala
| Lapis | Siapa | Apa | Frekuensi (usulan, sesuaikan dengan risiko) |
|---|---|---|---|
| Lini 1: uji sendiri (control self-assessment) | Pemilik kontrol atau timnya | Menjalankan prosedur uji standar, mengunggah bukti, menandai pengecualian | Sesuai kritikalitas; kontrol berisiko tinggi lebih sering |
| Lini 2: uji independen | Kepatuhan, manajemen risiko, atau keamanan informasi | Sampling hasil lini 1, uji ulang kontrol berisiko tinggi, menilai kualitas bukti | Tahunan atau semesteran, berbasis risiko |
| Lini 3: audit internal | Audit internal | Penilaian independen terhadap rancangan dan operasi | Mengikuti rencana audit ([[Audit TI - IT General Controls (akses perubahan operasi pengembangan)]]) |

Prinsip: penguji lini 1 tidak menilai buktinya sendiri tanpa tinjauan; kriteria lulus-gagal ditulis sebelum uji; kegagalan memicu pengecualian atau rencana perbaikan dengan pemilik dan tenggat.

### Continuous control monitoring (CCM)
| Aspek | Praktik |
|---|---|
| Apa yang dipantau | Indikator yang bisa ditarik otomatis: akun tanpa MFA, akun yatim, backup gagal, patch tertunda, perubahan tanpa tiket, sertifikat hampir kedaluwarsa |
| Cara | Kueri terjadwal atau aturan pada sistem log atau alat konfigurasi; hasil masuk dasbor dan tiket |
| Ambang dan eskalasi | Ambang ditentukan per kontrol; pelanggaran ambang membuat tiket dengan pemilik dan tenggat |
| Pengecualian | Ada alur pengecualian bertenggat dan disetujui, bukan memutihkan alarm |
| Metrik program | Persentase kontrol dengan bukti terkini, umur rata-rata temuan terbuka, kontrol gagal berulang |

CCM melengkapi uji berkala, tidak menggantikannya: otomasi menangkap penyimpangan teknis, manusia menilai efektivitas dan konteks.

### Compliance as code dan pengumpulan bukti otomatis
| Teknik | Contoh | Bukti yang dihasilkan |
|---|---|---|
| Kebijakan sebagai kode | Aturan mesin kebijakan di pipeline: tolak infrastruktur tanpa enkripsi atau dengan port terbuka | Log keputusan lolos atau gagal per perubahan |
| Pemindaian konfigurasi | Pemeriksaan berkala terhadap baseline pengerasan | Laporan penyimpangan dan tren |
| Gerbang CI/CD | Persyaratan peninjauan, pemindaian dependensi, tanda tangan artefak ([[Secure SDLC - keamanan dalam siklus pengembangan]], [[CI-CD dan manajemen rilis]]) | Riwayat pipeline sebagai bukti kontrol perubahan |
| Koneksi API ke sistem tiket dan IAM | Tarik daftar perubahan, persetujuan, dan akses ke repositori bukti | Bukti dari sumber, dengan stempel waktu |
| Tag kontrol pada kode dan tiket | Tiket atau aturan diberi label kontrol yang dipenuhi | Pemetaan kontrol ke bukti yang dapat dikueri |

Batasan: kode yang menerapkan kontrol harus direview seperti kode produksi; kegagalan pengumpul bukti harus berbunyi (alarm), bukan diam sehingga bukti hilang tanpa disadari.

### Otomasi dan alat GRC
| Pertimbangan | Catatan |
|---|---|
| Kapan layak | Banyak kontrol, banyak kerangka, bukti berulang, tim kepatuhan kecil |
| Yang diperiksa sebelum membeli | Integrasi ke sistem yang sudah ada, kepemilikan data dan lokasi penyimpanan (data pemilik di luar negeri perlu kajian), ekspor data, jejak audit alat itu sendiri, biaya per kontrol atau pengguna |
| Risiko | Alat dianggap sebagai program; pemetaan bawaan dipercaya tanpa dibaca; vendor lock-in; alat itu sendiri menjadi pihak ketiga yang perlu dinilai ([[Manajemen risiko pihak ketiga dan alih daya TI]]) |
| Alternatif awal | Spreadsheet berversi dan tiket cukup untuk program kecil; mulai dari templat matriks kontrol |

### Kualitas dan integritas bukti
| Ancaman | Pencegahan |
|---|---|
| Bukti diubah setelah pengumpulan | Simpan salinan baca-saja, catat hash atau ID versi, batasi hak tulis, gunakan penyimpanan dengan kunci retensi bila tersedia |
| Bukti tidak bisa ditelusuri asalnya | Catat sumber, kueri atau perintah, waktu, dan akun pengambil |
| Bukti dibuat belakangan | Stempel waktu dari sistem, bukan dari tangan; tolak persetujuan bertanggal mundur |
| Bukti memuat rahasia atau data pribadi | Masking sebelum disimpan; jangan menaruh kredensial di bukti |
| Sampel bias | Populasi diambil sistem, sampel acak, dan ukuran sampel ditulis di metode |
| Tangkapan layar | Boleh sebagai pelengkap; sertakan tanggal, URL atau nama sistem, akun, dan jangan jadi satu-satunya bukti |

### Anti-pattern
- Mengumpulkan bukti dua minggu sebelum audit lalu membersihkannya setelahnya (kepatuhan musiman).
- Satu orang kepatuhan menjadi "pemilik semua bukti" sehingga pemilik kontrol tidak merasa bertanggung jawab.
- Dasbor hijau karena ambang diubah, bukan karena kontrol membaik.
- Mengotomasi pengumpulan bukti tanpa memeriksa apakah kontrolnya sendiri efektif.
- Repositori bukti dapat diedit oleh pemilik kontrol tanpa riwayat.
- Menyatakan "patuh" dari dasbor tanpa tinjauan pejabat kepatuhan dan hukum.

### Kapan jangan
- Jangan membangun otomasi bukti untuk kontrol yang belum stabil atau akan dihapus; stabilkan dulu prosesnya.
- Jangan membeli alat GRC sebelum ada daftar kontrol, pemilik, dan frekuensi yang disepakati.
- Jangan memperlakukan satu hasil uji hijau sebagai bukti efektivitas jangka panjang; lihat tren dan cakupan periode.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| Praktik pengelolaan bukti, tiga lapis uji, CCM, compliance as code, kriteria kecukupan bukti | tak terverifikasi (metode umum, bukan klaim bernomor dari standar tertentu) | - |
| Masa retensi bukti | tak terverifikasi (sengaja tidak dituliskan; dibaca dari register kewajiban dan catatan regulasi) | - |
| Frekuensi uji per lapis | tak terverifikasi (usulan, harus disesuaikan dengan risiko dan kebijakan organisasi) | - |

Catatan ini rujukan metode, bukan nasihat hukum atau pernyataan kepatuhan; status patuh ditetapkan pejabat kepatuhan dan hukum.

## Verifikasi (2026-11-05): belum
Masih mengutip SOC 2 (sumber AICPA belum dibaca langsung), ISO 22301 (edisi dan status belum pasti), dan 'NIS' yang belum jelas rujukannya.
Status `verified` tetap belum sampai alasan ini tertutup.

## Verifikasi (2026-11-06): pembaruan
Pembaruan: ISO 22301, ISO 27701, dan ISO 31000 sudah cocok. Yang masih belum: 'NIS' dalam daftar rujukan belum jelas maksudnya.

## Verifikasi (2026-11-06)
Koreksi (2026-11-06): 'NIS' yang disebut sebelumnya adalah artefak pemotongan pada pencarian saya. Teks aslinya 'NIST CSF', yaitu NIST Cybersecurity Framework 2.0 (NIST CSWP 29, 26 Februari 2024), dan sudah cocok.
Kriteria: setiap standar yang dikutip dicek ke sumber resmi atau katalog.
- ISO 22301:2019/Amd 1:2024 (status Current): https://www.iso.org/standard/88412.html
- ISO/IEC 27701:2025: https://www.iso.org/standard/27701
- ISO 31000:2018: https://scc-ccn.ca/standardsdb/standards/8164398
- AICPA, 2017 Trust Services Criteria (revised points of focus 2022): https://www.aicpa-cima.com/resources/download/2017-trust-services-criteria-with-revised-points-of-focus-2022
- NIST CSF 2.0 (NIST CSWP 29, 26 Februari 2024): https://csrc.nist.gov/pubs/cswp/29/the-nist-cybersecurity-framework-csf-20/final
- PCI DSS v4.0.1 (11 Juni 2024): https://secureframe.com/blog/pci-dss-4.0.1
