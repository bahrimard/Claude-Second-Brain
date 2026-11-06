---
node_id: met-itaudit-temuan-pelaporan
node_para: resource
title: Audit TI - temuan, peringkat risiko, laporan, komunikasi ke komite audit, tindak lanjut
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-05
summary: Struktur temuan (kriteria, kondisi, akar masalah, dampak, rekomendasi), peringkat risiko, tanggapan manajemen, rencana tindak lanjut, laporan audit, komunikasi ke komite audit, penutupan, pelacakan, eskalasi.
part_of: [IT audit]
relates: [Audit TI - kerangka standar independensi dan kriteria, Audit TI - perencanaan berbasis risiko scoping walkthrough dan RCM, Audit TI - bukti prosedur sampling dan kertas kerja, Audit TI - IT General Controls (akses perubahan operasi pengembangan), Audit TI - kontrol aplikasi keandalan data dan laporan EUC analitik data, Audit TI - program audit ringkas per domain, Audit TI - pihak ketiga dan alih daya laporan SOC dan ISAE 3402, IT compliance, Manajemen risiko berbasis ISO 31000]
---
## Inti
- **Temuan adalah selisih antara kriteria dan kondisi**, dengan akar masalah, dampak, dan rekomendasi. Tanpa kriteria tak ada temuan; tanpa bukti tak ada kondisi.
- **Peringkat mengikuti signifikansi risiko** (kemungkinan, dampak, kontrol yang ada, toleransi). Metodologinya ditetapkan pimpinan fungsi audit.
- **Tulis pendek dan dapat diperiksa**: satu masalah per temuan, berbukti, tanpa menyalahkan orang.
- **Manajemen memiliki perbaikan**; auditor hanya menyarankan dan memverifikasi.
- **Laporan menyebut pemilik tindakan dan tanggal target**; terbit setelah disetujui pimpinan fungsi audit.
- **Opini dan rating keseluruhan milik auditor berwenang dan komite audit.**
- **Tindak lanjut dipantau dan diverifikasi dengan bukti**; eskalasikan bila terlambat atau risiko diterima di atas toleransi.

## Detail
### Struktur temuan
| Elemen | Isi | Catatan penulisan |
|---|---|---|
| Judul | Ringkas, menyatakan masalah | Hindari kata menghakimi |
| **Kriteria** | Tolok ukur yang seharusnya (kebijakan, standar, regulasi, kontrak, praktik yang disepakati) | Sebut sumber dan versi; kriteria disepakati sejak perencanaan |
| **Kondisi** | Keadaan nyata hasil bukti | Faktual, ada angka atau contoh, rujuk kertas kerja |
| **Akar masalah** (penyebab) | Alasan mendasar mengapa selisih terjadi | Telusuri bersama manajemen "bila mungkin"; bedakan gejala dari akar |
| **Dampak** (efek) | Risiko atau eksposur akibat selisih | Kuantifikasi bila bisa; bila tidak, jelaskan skenario |
| Signifikansi dan prioritas | Peringkat berdasarkan metodologi | Lihat bagian peringkat |
| **Rekomendasi** atau rencana tindakan | Tindakan yang menutup selisih, mengurangi risiko, atau menangani akar masalah | Diskusikan dengan manajemen; satu temuan bisa punya beberapa tindakan |
| Tanggapan manajemen | Setuju atau tidak, tindakan, pemilik, tanggal | Dicatat apa adanya |
| Rujukan bukti | Nomor kertas kerja | Supaya bisa diperiksa ulang |

Contoh (fiktif) bentuk kalimat yang baik:
- Kriteria: standar pengelolaan akses internal mensyaratkan akses karyawan keluar dicabut dalam batas waktu yang ditetapkan kebijakan.
- Kondisi: dari sampel karyawan keluar, sejumlah akun masih aktif setelah tanggal berhenti, dua di antaranya masih login.
- Akar masalah: proses HR dan TI tidak terhubung; tidak ada pemicu otomatis atau rekonsiliasi rutin.
- Dampak: akses tidak sah ke data pelanggan, sulit dipertanggungjawabkan.
- Rekomendasi: integrasikan daftar pegawai keluar dengan pencabutan akses, rekonsiliasi berkala.
Contoh buruk: "Manajemen akses lemah." (tanpa kriteria, tanpa bukti, tanpa tindakan).

Prinsip menulis: bahasa sederhana yang dimengerti manajemen unit yang diaudit, jelaskan selisih kondisi dan kriteria, dukung dengan bukti terdokumentasi, hindari jargon dan menyalahkan individu.

### Akar masalah
| Pendekatan | Isi |
|---|---|
| Tanya "mengapa" berulang | Sampai tiba di penyebab yang bisa ditindak |
| Kategori umum | Orang (kompetensi, beban), proses (tak ada atau tak diikuti), teknologi (alat tak mendukung), kebijakan, tata kelola dan pengawasan |
| Pola | Temuan serupa di beberapa penugasan menunjukkan akar yang sistemik; laporkan sebagai tema |
| Hati-hati | Akar masalah yang terlalu cepat dipersempit ke "kelalaian orang" biasanya melewatkan perbaikan proses |
Akar masalah sering berkaitan dengan defisiensi kontrol: kontrol tidak ada, tidak dirancang memadai, atau tidak dijalankan. Bedakan agar rekomendasi tepat.

### Peringkat risiko temuan
Prinsip: nilai signifikansi dari kemungkinan terjadi dan dampak pada tata kelola, manajemen risiko, atau proses kontrol; pertimbangkan toleransi risiko dan faktor lain yang penting bagi organisasi; nilai kontrol yang ada (desain dan efektivitas) dan risiko residual. Skala ditentukan metodologi fungsi audit; contoh berikut hanya bentuk, silakan disesuaikan.

| Peringkat (contoh) | Gambaran | Contoh penilaian untuk TI |
|---|---|---|
| Tinggi | Risiko signifikan terhadap tujuan, kewajiban, atau data penting; kontrol kunci tak ada atau tak efektif | Akses hak istimewa tak terkontrol pada sistem inti; backup tak pernah teruji untuk sistem kritikal |
| Sedang | Risiko berarti tetapi ada kontrol kompensasi atau dampak terbatas | Tinjau akses terlambat dan tak lengkap |
| Rendah | Risiko kecil; perbaikan efisiensi atau praktik | Dokumentasi tertinggal dari konfigurasi |
Ambang kuantitatif, tenggat per peringkat, dan definisi dampak finansial: TBD oleh kebijakan fungsi audit dan persetujuan komite, jangan dikarang.

Faktor yang dipertimbangkan:
| Faktor | Pertanyaan |
|---|---|
| Dampak | Finansial, regulasi, operasional, reputasi, data pribadi |
| Kemungkinan | Seberapa sering atau mudah terjadi? Ada kejadian nyata? |
| Kontrol kompensasi | Ada kontrol lain yang menahan risiko? |
| Luas | Satu sistem atau banyak (pervasif)? |
| Berulang | Pernah ditemukan sebelumnya dan belum ditutup? |
Peringkat per temuan berbeda dengan opini atau rating keseluruhan penugasan. Rating keseluruhan, bila dipakai, mengikuti skala kebijakan (contoh skala: memuaskan, sebagian memuaskan, perlu perbaikan, tidak memuaskan) dan tetap keputusan auditor berwenang.

### Tanggapan manajemen
| Aspek | Praktik |
|---|---|
| Waktu | Dibahas dulu dengan pemilik proses sebelum draf resmi; periksa kebenaran fakta |
| Isi | Setuju atau tidak; tindakan konkret; pemilik bernama atau jabatan; tanggal target; bila tidak setuju, alasan |
| Perbedaan pendapat | Gunakan mekanisme yang ditetapkan fungsi audit; kedua pihak mencatat posisi; pernyataan formal dapat dilampirkan pada laporan |
| Kelayakan | Diskusikan biaya dan manfaat, dan apakah tindakan menurunkan risiko ke tingkat yang bisa diterima |
| Tanggung jawab | Manajemen melaksanakan; auditor tidak mengambil alih |
| Tindakan sebelum laporan | Bila sudah dikerjakan, akui di laporan |
| Penerimaan risiko | Dicatat lengkap: risiko, alasan, siapa menerima, tanggal. Penerimaan di atas toleransi dieskalasikan (lihat eskalasi) |

### Rencana tindak lanjut dan tenggat
| Elemen | Isi |
|---|---|
| Tindakan | Spesifik, terukur, dapat diverifikasi (apa bentuk buktinya) |
| Pemilik | Individu atau jabatan yang punya wewenang |
| Tanggal target | Realistis sesuai peringkat; tenggat per peringkat ditetapkan kebijakan (TBD), bukan angka tetap di sini |
| Tonggak | Untuk tindakan panjang: tonggak antara |
| Dependensi | Anggaran, vendor, perubahan sistem |
| Bukti penutupan | Apa yang akan ditunjukkan sebagai tanda selesai |
| Sementara | Mitigasi sementara untuk risiko tinggi sambil menunggu perbaikan permanen |

### Laporan audit
Isi minimal laporan akhir untuk penugasan assurance: tujuan, lingkup, temuan dengan signifikansi dan prioritasnya, rekomendasi atau rencana tindakan, penjelasan keterbatasan lingkup bila ada, kesimpulan tentang efektivitas tata kelola, manajemen risiko, dan kontrol atas aktivitas yang ditinjau, serta pemilik tindakan dan tanggal target. Komponen tambahan yang lazim: judul, latar belakang, apresiasi atas hal yang baik, daftar distribusi.

| Aspek | Praktik |
|---|---|
| Kualitas komunikasi | Akurat, objektif, jelas, ringkas, konstruktif, lengkap, tepat waktu |
| Struktur | Ringkasan eksekutif, lingkup dan pendekatan, kesimpulan, temuan (urut prioritas), tanggapan manajemen, lampiran |
| Bahasa | Indonesia baku tetapi lugas; istilah teknis dijelaskan; hindari menyalahkan |
| Ringkasan eksekutif | Satu halaman; apa yang dinilai, temuan utama, risiko, tindakan yang diminta |
| Kesimpulan, opini, atau rating | Hanya bila kebijakan menuntut; skala dan kriterianya jelas; milik auditor berwenang |
| Peninjauan | Ditinjau dan disetujui pimpinan fungsi audit sebelum terbit; dibahas dengan auditee untuk kebenaran fakta |
| Pernyataan kesesuaian standar | Dicantumkan hanya bila didukung hasil supervisi dan penjaminan mutu; ketidaksesuaian diungkapkan (standar yang tidak dipenuhi, alasan, dampak) |
| Versi untuk audiens berbeda | Boleh ada versi ringkas atau rinci sesuai pembaca |
| Penyebaran | Pimpinan fungsi audit menentukan penerima; rujuk penasihat hukum bila dirilis keluar organisasi |
Templat temuan: `knowledge\_templates\audit-temuan.md`. Program kerja: `knowledge\_templates\audit-program-kontrol.md`.

### Komunikasi ke komite audit
| Isi | Catatan |
|---|---|
| Hasil per penugasan dan secara berkala | Ringkas, berfokus keputusan |
| Temuan signifikan dan tren | Sorot tema lintas penugasan (akar masalah berulang) |
| Status tindak lanjut | Terbuka, lewat tenggat, tertutup; umur |
| Risiko yang diterima manajemen di atas toleransi | Wajib dikomunikasikan dan dieskalasikan |
| Keterbatasan lingkup dan sumber daya | Jujur tentang apa yang tidak dicakup |
| Kejadian mendesak | Tidak menunggu rapat terjadwal |
Format: satu halaman ringkas plus lampiran; detail teknis di lampiran. Kesimpulan tingkat organisasi (bila diminta) memuat ringkasan permintaan, kriteria, lingkup, dan batasan, dan harus didukung bukti yang cukup.

### Tindak lanjut dan penutupan temuan
| Langkah | Isi |
|---|---|
| Tanyakan kemajuan | Periodik ke pemilik tindakan |
| Verifikasi berbasis risiko | Tinggi: uji bukti dan efektivitas; rendah: bukti tertulis atau pemantauan |
| Perbarui status | Di sistem pelacakan |
| Terlambat | Minta dan catat penjelasan, bahas dengan pimpinan audit |
| Alternatif | Bila manajemen mengusulkan tindakan lain dan auditor menyetujui, lacak yang baru sampai selesai |
| Tutup | Setelah bukti diverifikasi auditor, bukan hanya pernyataan lisan atau email |

Status yang disarankan: Terbuka, Dalam pelaksanaan, Menunggu verifikasi, Ditutup (terverifikasi), Ditutup (risiko diterima, disetujui pihak berwenang), Lewat tenggat, Tindakan alternatif. Perpanjangan tenggat butuh alasan, persetujuan, dan mitigasi sementara.

### Pelacakan
| Kolom register | Isi |
|---|---|
| ID temuan, penugasan, tanggal | Identitas |
| Ringkasan, peringkat, kriteria | Isi |
| Pemilik, tanggal target, tanggal revisi | Akuntabilitas |
| Status, bukti penutupan, tanggal verifikasi | Kemajuan |
| Riwayat perpanjangan | Transparansi |
Metrik: jumlah terbuka per peringkat, umur, persentase lewat tenggat, temuan berulang, waktu rata-rata penutupan. Hindari menjadikan "jumlah temuan" sebagai target kinerja auditor atau auditee.

### Eskalasi
| Pemicu | Jalur |
|---|---|
| Lewat tenggat tanpa kemajuan | Pemilik tindakan, atasannya, pimpinan unit, pimpinan fungsi audit |
| Risiko diterima di atas toleransi | Pimpinan fungsi audit membahasnya dengan manajemen senior; bila belum selesai, dieskalasikan ke komite audit atau dewan |
| Perbedaan pendapat yang tak tuntas | Mekanisme penyelesaian perbedaan; pimpinan audit dan manajemen senior |
| Temuan mendesak (fraud, pelanggaran, kebocoran) | Segera, tanpa menunggu laporan |
Auditor tidak bertugas menyelesaikan risiko; tugasnya memastikan pihak berwenang mengetahuinya.

### Anti-pattern
Temuan tanpa kriteria; kondisi tanpa bukti; akar masalah "kurang kesadaran" tanpa analisis; rekomendasi menunjuk vendor atau solusi tertentu tanpa alasan; peringkat berubah menjelang laporan karena tekanan; laporan terbit tanpa peninjauan atasan; tanggapan manajemen "akan dikaji" tanpa pemilik dan tanggal; penutupan hanya berdasarkan email; auditor mengerjakan perbaikan lalu menutup temuannya sendiri; temuan dipakai menghukum individu.

### Kapan jangan
- Butuh opini atau rating resmi: pihak berwenang (auditor berlisensi, pimpinan fungsi audit, komite audit).
- Butuh keputusan rilis atau defect testing: [[QA Lead dan manajemen pengujian]] dan proses defect.
- Butuh memantau kewajiban dan rencana perbaikan kepatuhan oleh lini kedua: [[IT compliance]].
- Butuh menilai besaran risiko perusahaan: [[Manajemen risiko berbasis ISO 31000]]; metodologi peringkat temuan tetap milik fungsi audit.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| Standar Audit Internal Global terbit 9 Januari 2024, berlaku 9 Januari 2025; Domain V (Melaksanakan Layanan Audit Internal); auditor bekerja sama dengan manajemen merumuskan rekomendasi dan rencana tindakan | cocok | https://www.theiia.org/en/standards/2024-standards/global-internal-audit-standards/ ; ringkasan hasil pencarian atas berkas IIA |
| Standard 14.3: setiap temuan diprioritaskan berdasarkan signifikansi memakai metodologi pimpinan audit; akar masalah dicari bersama manajemen "bila mungkin" | cocok (ringkasan hasil pencarian atas berkas IIA) | https://www.theiia.org/globalassets/site/standards/globalinternalauditstandards_2024january9.pdf (via WebSearch 2026-11-03) |
| Definisi: temuan = selisih kriteria dan kondisi; akar masalah = alasan mendasar selisih; dampak (effect) = risiko akibat selisih | cocok (ringkasan hasil pencarian atas glosarium standar) | URL IIA di atas (via WebSearch) |
| Peringkat keseluruhan laporan tidak diwajibkan, tetapi temuan individual harus diprioritaskan | cocok (ringkasan hasil pencarian atas ringkasan IIA) | https://www.theiia.org/globalassets/site/chapters/united-states/georgia/atlanta/overview-of-the-new-global-internal-audit-standards.pdf (via WebSearch) |
| Perangkat IIA memakai struktur kondisi, kriteria, penyebab, efek; artikel IIA menyebut lima komponen (kriteria, kondisi, penyebab, dampak, rekomendasi) | cocok (ringkasan hasil pencarian) | https://www.theiia.org/globalassets/site/auditing-report-writing-toolkit.pdf ; https://internalauditor.theiia.org/en/articles/2026/april/basics-persuasive-results/ (via WebSearch) |
| Standard 15.1: isi minimum komunikasi akhir (tujuan, lingkup, rekomendasi, kesimpulan; untuk assurance juga temuan dan signifikansinya, keterbatasan lingkup, kesimpulan efektivitas, pemilik dan tanggal target); tindakan yang sudah dilakukan diakui; ditinjau dan disetujui pimpinan audit; pengungkapan ketidaksesuaian; pernyataan kesesuaian hanya bila didukung QAIP | cocok (ringkasan hasil pencarian atas berkas IIA) | URL IIA di atas (via WebSearch 2026-11-03) |
| Standard 15.2: tindak lanjut lewat tanya kemajuan, penilaian berbasis risiko, pembaruan sistem pelacakan; luas prosedur menurut signifikansi | cocok (ringkasan hasil pencarian) | URL IIA di atas (via WebSearch) |
| Eskalasi penerimaan risiko: pimpinan audit ke manajemen senior, lalu ke dewan bila belum selesai; pimpinan audit tidak bertugas menyelesaikan risiko | cocok untuk pendahulunya (Standar 2600 edisi 2017); teks Standard 11.5 edisi 2024 tak terbaca lewat sumber non-PDF | https://www.theiia.org/globalassets/documents/standards/implementation-guides-gated/ig-for-standards/iia-ig---standard-2600--communicating-the-acceptance-of-risks.pdf (via WebSearch) |
| Pertimbangan penerapan 14.3 dan 14.4 (kontrol kompensasi, risiko residual, bahasa lugas, mekanisme perbedaan pendapat, pernyataan formal dilampirkan, skala contoh rating), 11.3 (tema dan komunikasi ke dewan) | tak terverifikasi (terbaca hanya dari PDF sebelum larangan membaca PDF; tidak dihitung) | URL IIA di atas |
| Skala peringkat contoh, tenggat per peringkat, daftar status, kolom register, dan metrik | tak terverifikasi (usulan penulis; metodologi sebenarnya ditetapkan fungsi audit) | - |

Catatan ini rujukan metode, bukan opini audit atau nasihat hukum.

## Verifikasi (2026-11-05)
Nama, tahun, dan status standar yang dikutip dicek ke sumber resmi atau katalog. Isi praktik umum dalam catatan ditulis dari praktik umum, bukan dikutip dari standar.
- ISAE 3402: https://www.ifac.org/system/files/publications/files/basis-for-conclusions-isae.pdf
- ISO 31000:2018: https://scc-ccn.ca/standardsdb/standards/8164398
Untuk COBIT, ISAE 3402, dan ISO/IEC 27001 sumbernya sekunder yang konsisten; teks standarnya belum dibaca langsung.
