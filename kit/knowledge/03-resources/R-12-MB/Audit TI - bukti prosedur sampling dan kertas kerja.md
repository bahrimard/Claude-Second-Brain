---
node_id: met-itaudit-bukti-sampling
node_para: resource
title: Audit TI - bukti, prosedur, sampling, dan kertas kerja
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-05
summary: Bukti audit (jenis, keandalan, kecukupan), prosedur (inquiry sampai analitik data), sampling, populasi lengkap dan akurat (IPE), kertas kerja yang dapat diulang, serta penyimpanan dan kerahasiaan bukti.
part_of: [IT audit]
relates: [Audit TI - kerangka standar independensi dan kriteria, Audit TI - perencanaan berbasis risiko scoping walkthrough dan RCM, Audit TI - IT General Controls (akses perubahan operasi pengembangan), Audit TI - kontrol aplikasi keandalan data dan laporan EUC analitik data, Audit TI - temuan peringkat risiko laporan dan tindak lanjut, Privacy by design RoPA dan DPIA, Tata kelola data berbasis DAMA-DMBOK]
---
## Inti
- **Bukti harus relevan, andal, dan cukup**: terkait tujuan, faktual dan terkini, dan cukup agar auditor lain sampai kesimpulan sama.
- **Keandalan naik bila** diperoleh langsung auditor, dari sumber independen, dikuatkan silang, atau dari sistem berkontrol. **Wawancara saja tidak cukup.**
- **Prosedur sesuai pertanyaan**; TI menambah inspeksi konfigurasi dan analitik seluruh populasi.
- **Populasi dulu, sampel kemudian**: uji kelengkapan dan keakuratan laporan sumber (IPE) sebelum sampling.
- **Sampling adalah keputusan metodologis** yang ditulis di program kerja, bukan saat lapangan.
- **Kertas kerja dapat diulang dan ditinjau**; kepala audit menyetujui, simpan sesuai hukum dan kebijakan.
- **Bukti sering memuat data sensitif**: minimalkan, samarkan, batasi akses. Kesimpulan milik auditor berwenang; asisten hanya menyajikan metode.

## Detail
### Jenis bukti dan keandalannya
| Jenis | Contoh TI | Keandalan relatif |
|---|---|---|
| Fisik atau observasi langsung | Menyaksikan proses restore, ruang server | Tinggi, tetapi hanya berlaku pada saat diamati |
| Dokumen eksternal | Laporan SOC, konfirmasi pihak ketiga, sertifikat | Lebih tinggi (sumber independen) |
| Dokumen dan data internal dari sistem | Log, konfigurasi, ekspor basis data, tiket | Tergantung kontrol atas sistem sumbernya |
| Dokumen internal buatan pihak yang diaudit | Kebijakan, ringkasan, laporan manual | Lebih rendah, perlu dikuatkan |
| Pengakuan lisan | Wawancara | Terendah; tidak boleh berdiri sendiri |

Contoh: tangkapan layar daftar admin yang diambil auditor langsung dari konsol lebih andal daripada berkas yang dikirim pemilik sistem. Bila terpaksa memakai berkas dari pemilik, minta dikeluarkan dengan sumber, waktu, dan parameter terdokumentasi, lalu uji kelengkapannya.

### Prosedur audit
| Prosedur | Isi | Contoh TI | Batas |
|---|---|---|---|
| Inquiry (tanya) | Bertanya pada personel | Siapa yang menyetujui perubahan? | Tidak cukup sendiri; harus dikuatkan |
| Observation | Menyaksikan proses | Melihat petugas menjalankan restore | Hanya titik waktu pengamatan |
| Inspection | Memeriksa catatan, dokumen, atau aset | Memeriksa konfigurasi kata sandi, tiket, persetujuan | Keandalan tergantung sumber |
| Confirmation | Jawaban tertulis langsung dari pihak ketiga | Konfirmasi dari penyedia layanan | Perlu kontrol atas proses permintaan |
| Recalculation | Memeriksa akurasi aritmetika | Menghitung ulang bunga atau denda dalam aplikasi | Hanya untuk perhitungan |
| Reperformance | Menjalankan ulang secara independen prosedur atau kontrol | Menjalankan ulang rekonsiliasi atau laporan | Perlu akses dan data yang sama |
| Analytical procedures | Menelaah hubungan data, menyelidiki selisih dari ekspektasi | Tren login gagal, anomali waktu perubahan | Perlu ekspektasi yang beralasan |
| CAAT dan analitik data | Skrip atau alat atas seluruh populasi | Menguji 100 persen akun, pasangan peran bertentangan | Data sumber harus andal |

Pada TI, tambahan umum: inspeksi konfigurasi langsung di sistem (bukan dokumen tentang konfigurasi), pemeriksaan kueri dan skrip, tinjauan log, dan uji teknis seperti pemindaian oleh pihak yang berwenang. Pengujian teknis intrusif (uji penetrasi, pemindaian) memerlukan izin tertulis dan jendela waktu; jangan dilakukan sendiri tanpa persetujuan pemilik sistem.

### Analitik data (CAAT)
| Langkah | Praktik |
|---|---|
| Tujuan | Tentukan pertanyaan dan kriteria sebelum menulis skrip |
| Sumber | Ekspor langsung dari sistem, bukan salinan yang dimodifikasi; catat query, waktu, pengambil data |
| Kelengkapan dan akurasi | Cocokkan jumlah baris dan total kendali; bandingkan dengan sumber lain |
| Pengujian | Seleksi pengecualian (mis. akun tanpa persetujuan, perubahan di luar jendela), duplikat, celah urutan |
| Verifikasi hasil | Telusuri pengecualian ke bukti dasar; hasil skrip bukan temuan sebelum diverifikasi |
| Dokumentasi | Simpan skrip, versi, parameter, dan keluaran agar dapat diulang |
| Keamanan | Data pribadi disamarkan atau dibatasi; skrip dijalankan di lingkungan terkontrol |

Keuntungan: seluruh populasi dapat dicakup. Risiko: data sumber yang cacat menghasilkan kesimpulan cacat; tanpa pembuktian pengecualian, laporan penuh positif palsu.

### Pengambilan sampel
| Keputusan | Opsi |
|---|---|
| Pendekatan | Statistik: seleksi acak dan teori probabilitas untuk mengevaluasi hasil dan mengukur risiko sampling. Non-statistik: pendekatan lain; lebih bergantung pertimbangan auditor |
| Unit sampel | Transaksi, akun, tiket, hari, server |
| Seleksi | Acak, sistematis (interval), blok, berbasis risiko (pilih target) |
| Ukuran | Dari tingkat risiko, frekuensi kontrol, toleransi penyimpangan, hasil uji sebelumnya |
| Pengecualian | Tentukan apa yang dianggap penyimpangan dan tindakan bila ditemukan (perluas sampel, ganti, atau simpulkan kontrol gagal) |

Contoh pendekatan interval: populasi 1.200 tiket perubahan, sampel 30; interval 40; mulai dari angka acak 1 sampai 40, lalu setiap tiket ke-40.

Contoh ukuran sampel non-statistik dalam praktik umum (bukan standar; tetapkan di metodologi dan beri alasan):
| Frekuensi kontrol | Contoh ukuran sampel |
|---|---|
| Tahunan | 1 |
| Triwulanan | 2 |
| Bulanan | 2 sampai 5 |
| Mingguan | 5 sampai 15 |
| Harian | 20 sampai 40 |
| Berkali-kali per hari | 25 sampai 60 |
Kontrol otomatis yang bergantung ITGC efektif biasanya diuji dengan sampel kecil (satu atau beberapa kasus) plus pengujian ITGC; lihat [[Audit TI - IT General Controls (akses perubahan operasi pengembangan)]].

Aturan: sampel dari populasi yang hanya sebagian tidak mewakili apa pun. Periode populasi harus sesuai periode yang disimpulkan, dan pemilihan tidak dilakukan oleh pihak yang diaudit.

### Populasi lengkap dan akurat (IPE)
IPE (information produced by the entity) adalah laporan atau data dari sistem yang dipakai sebagai dasar pengujian.
| Pertanyaan | Prosedur |
|---|---|
| Dari sistem apa, oleh siapa, kapan? | Catat sumber, tanggal dan waktu, parameter, pembuat |
| Lengkapkah? | Cocokkan dengan sumber lain, total kendali, nomor urut, jumlah baris |
| Akurat? | Telusuri sampel catatan ke dokumen dasar; uji logika laporan atau kueri |
| Parameter benar? | Periksa filter tanggal, status, entitas |
| Kontrol atas sistem sumber? | Andalkan hasil ITGC; bila ITGC lemah, uji lebih langsung ([[Audit TI - kontrol aplikasi keandalan data dan laporan EUC analitik data]]) |
| Dimodifikasi? | Ekspor langsung oleh auditor atau pantau pembuatannya |

Contoh: sampel perubahan produksi dipilih dari ekspor sistem tiket. Untuk membuktikan kelengkapan, bandingkan dengan daftar rilis atau log deploy; perubahan yang masuk produksi tanpa tiket adalah populasi tersembunyi.

### Kertas kerja dan dokumentasi
| Elemen | Isi |
|---|---|
| Identitas | Penugasan, tujuan, periode, nomor referensi |
| Sumber | Dari mana data atau dokumen, siapa pemberi, tanggal |
| Prosedur | Langkah yang dilakukan, alat, versi skrip |
| Populasi dan sampel | Ukuran, cara seleksi, daftar sampel |
| Hasil | Pengecualian, pengamatan, rujukan bukti |
| Kesimpulan kertas kerja | Pernyataan terbatas pada lingkup pengujian (kesimpulan akhir oleh pihak berwenang) |
| Tinjauan | Nama atau inisial pelaksana dan peninjau, tanggal |
| Referensi silang | Ke program kerja, RCM, temuan |

Prinsip: **reproduksibilitas**. Orang lain yang kompeten dapat mengulang dan mendapat hasil sama. Tinjauan berjenjang: auditor, supervisor penugasan (akurasi, relevansi, kelengkapan), kepala audit (persetujuan). Dokumentasi yang baik memuat periode, penilaian risiko, tujuan dan lingkup, program kerja, uraian analisis dan sumber data, hasil, siapa melaksanakan dan menyupervisi, serta bukti komunikasi.

### Penyimpanan dan kerahasiaan bukti
| Hal | Praktik |
|---|---|
| Penyimpanan | Repositori tertutup dengan akses berbasis peran; versi dan tanggal terdokumentasi |
| Kerahasiaan | Tidak membuka data ke pihak tidak berwenang; kelola risiko pengungkapan tak sengaja |
| Minimalisasi | Ambil hanya yang diperlukan; samarkan data pribadi, kata sandi, token; tidak menyimpan secret di kertas kerja |
| Retensi | Sesuai hukum, regulasi, kebijakan fungsi audit, dan organisasi |
| Pembuangan | Aman, dengan catatan pemusnahan |
| Pihak luar | Ahli dan penyedia alat mengikuti perlindungan yang sama |
| Pengiriman | Kanal terenkripsi; jangan lewat email biasa untuk data sensitif |
Rujuk [[Privacy by design RoPA dan DPIA]] dan [[Tata kelola data berbasis DAMA-DMBOK]] untuk data pribadi dan tata kelola data.

### Anti-pattern
Bukti hanya hasil wawancara; sampel diambil dari laporan yang diberikan pihak yang diaudit tanpa uji kelengkapan; ukuran sampel ditentukan sesudah melihat hasil; pengecualian dibuang tanpa penjelasan; kertas kerja berisi kata sandi atau data pribadi lengkap; skrip analitik tidak disimpan; bukti hilang karena disimpan di laptop pribadi; peninjauan tidak ada jejaknya.

### Kapan jangan
- Perancangan kontrol atau perbaikan: bukan peran auditor.
- Pengujian teknis intrusif tanpa izin tertulis.
- Menarik kesimpulan akhir dari sampel kecil di luar kriteria yang tertulis; eskalasikan keterbatasannya.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| Informasi harus relevan, andal (langsung, independen, dikuatkan, dari sistem berkontrol efektif), cukup (dapat diulang orang kompeten); bukti tidak cukup harus ditambah atau dicatat sebagai temuan (Standar 14.1) | cocok | https://www.theiia.org/globalassets/site/standards/editable-versions/globalinternalauditstandards_2024january9_editable.pdf |
| Dokumentasi agar dapat diulang; tinjauan oleh supervisor dan kepala audit; retensi sesuai hukum dan kebijakan; isi dokumentasi (Standar 14.6) | cocok | PDF GIAS di atas |
| Perlindungan informasi: kerahasiaan, retensi, pembuangan, risiko pengungkapan tak sengaja (Standar 5.2) | cocok | PDF GIAS di atas |
| Tujuh prosedur: inspection, observation, inquiry, confirmation, recalculation, reperformance, analytical procedures; inquiry saja tidak cukup; observasi terbatas pada titik waktu | tak terverifikasi (halaman AS 1105 ditolak 403 dan tidak ditembus; hanya ringkasan hasil pencarian, cek langsung ke sumber) | https://pcaobus.org/oversight/standards/auditing-standards/details/AS1105 |
| Definisi sampling statistik (seleksi acak dan teori probabilitas) lawan non-statistik; risiko sampling | cocok (dari ringkasan hasil pencarian atas ISA 530) | https://www.ifac.org/_flysystem/azure-private/publications/files/A028%202012%20IAASB%20Handbook%20ISA%20530.pdf |
| Panduan sampling ITAF (Performance Guideline 2208) diperbarui di edisi 5 untuk sampling berbasis data | cocok | https://www.isaca.org/about-us/newsroom/press-releases/2026/isaca-launches-future-ready-it-audit-framework-update-to-strengthen-digital-trust |
| Tabel ukuran sampel contoh, langkah IPE, alur CAAT | tak terverifikasi (praktik umum; bukan angka standar) | - |
| Istilah IPE | tak terverifikasi (istilah praktik; ISA 500 atau AS 1105 tidak diperiksa penuh) | - |

## Verifikasi (2026-11-05)
Nama, tahun, dan status standar yang dikutip dicek ke sumber resmi atau katalog. Isi praktik umum dalam catatan ditulis dari praktik umum, bukan dikutip dari standar.
- GIAS: https://www.theiia.org/en/content/communications/press-releases/2025/january/the-iia-celebrates-the-effective-date-of-the-global-internal-audit-standards/
- ITAF 5: https://www.isaca.org/about-us/newsroom/press-releases/2026/isaca-launches-future-ready-it-audit-framework-update-to-strengthen-digital-trust
Untuk COBIT, ISAE 3402, dan ISO/IEC 27001 sumbernya sekunder yang konsisten; teks standarnya belum dibaca langsung.
