---
node_id: reg-bank-padk-1-2026-ti-bank-umum
node_para: resource
title: PADK OJK 1/2026 tentang Penyelenggaraan Teknologi Informasi oleh Bank Umum
type: regulation
status: aktif
source: doc
updated: 2026-10-30
verified: 2026-10-30
summary: Pelaksana POJK 11/2022, berlaku 1 Maret 2026, mencabut SEOJK 21/2017. Batang tubuh 5 pasal, isi teknis di Lampiran I (Bab I-IX), tata cara lapor dan izin di Lampiran II. Teks penuh dibaca.
part_of: [Regulasi perbankan OJK]
relates: [POJK 11-POJK.03-2022 penyelenggaraan TI oleh bank umum, SEOJK 29-SEOJK.03-2022 ketahanan dan keamanan siber bank umum, SEOJK 24-SEOJK.03-2023 penilaian maturitas digital bank umum, Metode zona jaringan dan lapis gateway, BCP dan DR (BIA RTO-RPO strategi latihan), Tata kelola data berbasis DAMA-DMBOK]
amends: []
supersedes: []
depends_on: [POJK 11-POJK.03-2022 penyelenggaraan TI oleh bank umum]
---
## Inti
- **PADK OJK 1/2026 tentang Penyelenggaraan TI oleh Bank Umum**, ditetapkan 23 Januari 2026, **berlaku 1 Maret 2026** (Pasal 5). Status aktif.
- **Mencabut SEOJK 21/SEOJK.03/2017** (Pasal 4). Melaksanakan 15 pasal POJK 11/2022.
- **Batang tubuh hanya Pasal 1-5**; kewajiban rinci di Lampiran I (Bab I-IX, tanpa pasal sendiri). Jangan mengutip "Pasal X PADK" untuk isi teknis; kutip Lampiran dan Bab.
- **Terikat bank umum** (konvensional dan syariah, termasuk KCBLN dengan keringanan tertentu); PJP non-bank terikat tidak langsung lewat kontrak bank.
- **Tidak ada sanksi di PADK**; sanksi di POJK 11/2022 (Pasal 20, 27, 33, 42, 46, 63, 66).
- **Tenggat utama (Lampiran II)**: insiden TI nonsiber 24 jam dan 5 hari kerja; LKTPTI tiap 21 Januari; LRPTI dan RSTI akhir November.

## Detail
### Batang tubuh (Pasal 1-5)
| Pasal | Isi |
|---|---|
| 1 | Lampiran I pedoman, II tata cara lapor dan izin, III format laporan dan notifikasi, IV format izin dan laporan realisasi; semuanya bagian tak terpisahkan |
| 2 | **Peralihan:** bank yang sudah memakai PPJTI sebelum PADK berlaku wajib menyesuaikan perjanjian dengan PADK. Tidak ada batas waktu tertulis di pasal ini |
| 3 | LKTPTI memakai format Lampiran III dan disampaikan lewat sistem pelaporan OJK sesuai ketentuan pelaporan bank umum konvensional atau bank umum syariah dan UUS |
| 4 | SEOJK 21/SEOJK.03/2017 dicabut |
| 5 | Berlaku 1 Maret 2026 |

### Kewajiban kunci (Lampiran I, dengan Bab dan pasal POJK yang dirujuk)
| Topik | Isi | Rujukan | Implikasi perancangan |
|---|---|---|---|
| Tata kelola TI | Pertimbangkan 7 faktor (strategi, ukuran, peran TI, pengadaan, risiko, standar, regulasi); 7 aspek (proses bisnis, struktur organisasi, kebijakan-standar-prosedur, alur informasi/SIM, SDM, budaya TI, infrastruktur-aplikasi). Contoh siklus kaji ulang 5/2/1 tahun adalah contoh, bukan kewajiban | Bab II.A; POJK Pasal 2-3 | Dokumen kebijakan bertingkat, jadwal kaji ulang tertulis |
| Peran Direksi, Dewan Komisaris, komite pengarah TI, satuan kerja TI | Komite pengarah wajib ada (KCBLN boleh memakai fungsi kantor pusat), punya charter, rapat berkala dengan risalah, memberi rekomendasi RSTI, prioritas proyek kritikal (mis. ganti core banking), efektivitas biaya. Pemimpin satuan TI bertanggung jawab antara lain atas SLA dan tindak lanjut temuan audit | Bab II.B-C; POJK Pasal 4-8 | Bahan rapat komite dan pelaporan kinerja TI berkala |
| Arsitektur TI | Arsitektur data, aplikasi, teknologi; tahap perencanaan, desain, implementasi, kontrol; current dan future state; living document; 9 prinsip contoh | Bab III.A; POJK Pasal 11 | Inventaris data dan aplikasi, matriks interaksi antaraplikasi |
| RSTI | Periode mengikuti rencana korporasi (contoh 5 tahun); isi minimal 6 unsur termasuk gap analysis dan roadmap; ubah bila rencana korporasi atau regulasi berubah signifikan | Bab III.B; POJK Pasal 12 | Roadmap TI terhubung ke rencana bisnis |
| Manajemen risiko TI | Identifikasi, ukur, pantau, kendali | Bab IV.A; POJK Pasal 15 | Risk register terhubung aset dan insiden |
| Keamanan informasi | Kebijakan, standar (password, enkripsi, server, jaringan, endpoint, logging, aplikasi), prosedur aset, SDM, fisik, akses, pengembangan dan operasional, pemantauan, insiden. Autentikasi what you know/have/are sesuai risiko, tinjau hak akses oleh satuan independen, log dilindungi | Bab IV.B.1; POJK Pasal 16-17 | Kontrol akses, logging, hardening sebagai bukti audit |
| Pusat data dan DRC | Operasional DC menjamin kelangsungan: akses fisik terkunci, tanpa papan penanda, buku tamu; listrik cadangan dengan automatic switching, UPS, genset, deteksi api. DRC punya profil risiko lokasi berbeda dari DC, listrik dan telekomunikasi sendiri, kompatibel dengan DC, area terbatas | Bab II.C.3.a; Bab IV.B.3.a | Desain DC/DR dan pemilihan lokasi |
| Rencana Pemulihan Bencana | Berbasis BIA (kritikalitas, MTD, RTO, RPO, kebutuhan sumber daya minimum); tiga jenis prosedur (tanggap darurat, pemulihan sistem, sinkronisasi data); backup off-site, diuji, berlabel, ada prosedur pemusnahan. **Uji min 1 kali setahun** untuk seluruh sistem atau aplikasi kritikal, melibatkan pengguna TI dan PPJTI; hasil dilaporkan ke Direksi; uji ulang bila gagal | Bab IV.B.3; POJK Pasal 18 | RTO/RPO per sistem, jadwal uji DR tahunan |
| PPJTI | Kebijakan: identifikasi kebutuhan, pemilihan (13 butir uji tuntas), kontrak dengan 16 butir standar (SLA, subkontrak atas persetujuan tertulis, akses OJK, pelaporan kejadian kritis oleh PPJTI, alih pengetahuan, klausul terminasi termasuk atas perintah OJK), penilaian kinerja. Escrow kode sumber bila bank tidak memegang source code. **Kondisi tertentu (PPJTI insolven, pelanggaran rahasia bank dan PDP, dst.) dilaporkan ke OJK maks 3 hari kerja**; ada rencana penghentian yang teruji | Bab V; POJK Pasal 29-32 | Klausul wajib kontrak vendor dan mitra |
| Penilaian ulang materialitas PPJTI | Saat kepemilikan atau kondisi keuangan PPJTI berubah signifikan; kebijakan memuat evaluasi, waktu, rencana tindak | Bab V.D; POJK Pasal 31 | Pemantauan perubahan kepemilikan vendor |
| Penempatan sistem elektronik | Wajib di DC/DRC di Indonesia; luar negeri perlu izin. Sistem manajemen intern boleh di luar negeri (kepegawaian, remunerasi, audit intern, dokumen internal, kolaborasi internal, knowledge management termasuk yang memakai AI) | Bab VI.A; POJK Pasal 35-36 | Batas jelas untuk SaaS internal |
| Pemrosesan transaksi | Wajib di Indonesia; boleh oleh PPJTI di Indonesia; luar negeri perlu izin. Bank tetap bertanggung jawab | Bab VI.B; POJK Pasal 39 | Larangan default pemrosesan offshore |
| Data dan PDP | Kebijakan kepemilikan dan kepengurusan data, 7 dimensi kualitas, klasifikasi data dengan enkripsi/RBAC/key management, siklus hidup sampai pemusnahan, metadata. **Persetujuan eksplisit terdokumentasi, tanpa kotak centang pra-terisi, per tujuan, bisa ditarik**; DPIA untuk teknologi baru, pelacakan lokasi/perilaku, dst.; perjanjian pertukaran data minimal 6 butir | Bab VII; POJK Pasal 43-44 | Consent management, DPIA, klasifikasi data |
| Penyediaan jasa TI oleh bank | Hanya ke LJK yang diawasi OJK (atau pengawas setempat di luar negeri); aplikasi ke LJK nonbank hanya bila satu grup dan untuk operasional umum; pangkalan data penyedia dan pengguna dipisah | Bab VIII; POJK Pasal 48 | Berlaku bila bank menjual platform |
| Audit dan kendali intern | Audit TI atas seluruh aspek berbasis risiko **min 1 kali setahun**; jejak audit tersedia; auditor ekstern boleh bila kompeten dan independen | Bab IX; POJK Pasal 54 | Audit trail sebagai syarat desain |
| Siber dan maturitas digital | Tidak diatur ulang; Bab I menyatakan pedoman siber mengacu SEOJK Siber dan maturitas digital mengacu SEOJK DMAB | Bab I | Lihat catatan SEOJK 29/2022 dan 24/2023 |

### Pelaporan, perizinan, dan tenggat (Lampiran II)
| Objek | Tenggat dan ketentuan |
|---|---|
| RSTI | Akhir November tahun sebelum periode mulai. Contoh teks sendiri: RSTI 2027-2031 paling lambat akhir November 2026. Perubahan RSTI sewaktu-waktu bila kondisi signifikan; daring lewat sistem pelaporan OJK |
| LRPTI (rencana pengembangan TI 1 tahun, Format 3.1) | Akhir November tahun sebelumnya. Ubah paling banyak 1 kali, paling lambat akhir Juni, dengan syarat dan persetujuan OJK (POJK Pasal 58) |
| LRPTI untuk produk bank lanjutan berbasis TI | **Paling banyak 3 kali, akhir Maret, Juni, September** tahun berjalan, satu kali per tahap. Ini kasus khusus, bukan aturan umum |
| LKTPTI (Format 3.2) | Setiap 21 Januari tahun berikutnya (contoh teks: LKTPTI 2027 paling lambat 21 Januari 2028). POJK Pasal 59 menyebut 15 hari kerja setelah akhir tahun pelaporan |
| Hasil audit intern TI (Format 3.3) | Bagian dari laporan audit intern dan kaji ulang pihak ekstern independen (POJK Pasal 55 ayat 3) |
| **Insiden TI nonsiber** | Berlaku bila berpotensi atau telah menimbulkan kerugian signifikan atau mengganggu operasional. **Notifikasi awal maks 24 jam** (tertulis, elektronik, ke pengawas bank, pastikan diterima), **laporan maks 5 hari kerja** lewat sistem pelaporan OJK. Insiden siber mengikuti SEOJK Siber. Bila otoritas lain mensyaratkan lebih cepat, lapor ke OJK bersamaan; bila lebih lambat, tetap ikut POJK |
| Izin DC/DRC luar negeri, pemrosesan transaksi luar negeri, penyediaan jasa TI | Via sistem perizinan dan registrasi terintegrasi OJK; **OJK memutus maks 3 bulan** setelah lengkap; realisasi **maks 6 bulan** sejak izin atau izin tidak berlaku; laporan realisasi maks 3 bulan setelah implementasi. Lampiran IV Format 4.1: ringkasan hasil audit TI independen atas pengamanan DC/DRC hanya bila pertama kali menempatkan sistem di lokasi itu |

### Perbandingan dengan SEOJK 21/2017 (dicabut)
- Dasar perbandingan masih FAQ OJK (putaran 1); teks SEOJK 21/2017 tidak dibaca. Menurut FAQ perubahan utama ada di PPJTI, standar penyediaan jasa TI oleh bank, pengendalian intern, serta format laporan dan izin, dengan tambahan tata kelola, arsitektur, data dan PDP.
- Yang kini terbukti dari teks PADK: ada bahasan baru tentang kepemimpinan dan budaya digital (Bab II.B), prinsip pengelolaan data dan metadata (Bab VII), penilaian ulang materialitas PPJTI (Bab V.D), serta contoh sistem manajemen intern yang boleh di luar negeri termasuk yang memakai AI (Bab VI.A).

### Riwayat dan hubungan
- Pelaksana [[POJK 11-POJK.03-2022 penyelenggaraan TI oleh bank umum]]; menggantikan SEOJK 21/SEOJK.03/2017 (tanpa catatan terpisah).
- SEOJK siber ([[SEOJK 29-SEOJK.03-2022 ketahanan dan keamanan siber bank umum]]) dan SEOJK maturitas digital ([[SEOJK 24-SEOJK.03-2023 penilaian maturitas digital bank umum]]) tetap menjadi rujukan; tidak ada pencabutan yang ditemukan.

### Implikasi arsitektur dan operasi
- Lokasi hosting dan DR adalah keputusan regulatori: [[Metode zona jaringan dan lapis gateway]], [[BCP dan DR (BIA RTO-RPO strategi latihan)]]. Pindah lokasi DC/DRC ke lokasi yang sudah disetujui cukup notifikasi menurut FAQ; ke lokasi baru tetap izin (teks pasalnya tidak ditemukan di Lampiran II, cek lagi).
- Hubungan dengan PJP: **langsung** bila PJP adalah bank; **melalui bank** untuk PJP non-bank pemasok TI (klausul Bab V, akses OJK, persetujuan subkontrak, pelaporan kejadian kritis ke bank).
- Data: [[Tata kelola data berbasis DAMA-DMBOK]].

### Yang belum terkonfirmasi
- Perbandingan baris-per-baris dengan SEOJK 21/2017: belum (hanya FAQ).
- Batas waktu penyesuaian perjanjian PPJTI lama (Pasal 2): tidak tertulis; tanyakan ke pengawas atau legal.
- Isi Lampiran III (format laporan) dan formulir Lampiran IV selain Format 4.1 tidak dibaca rinci.
- Aturan pindah lokasi DC/DRC (notifikasi vs izin) hanya dari FAQ.
- Putaran 2 (2026-10-30): teks penuh batang tubuh dan Lampiran I-II dibaca; PADK tidak mengubah sanksi dan tidak mengatur ulang pelaporan insiden siber; klaim FAQ "LRPTI maks 3 kali" dikoreksi menjadi khusus produk berbasis TI.
Sumber dibaca: OJK, PADK 1 Tahun 2026 Penyelenggaraan Teknologi Informasi oleh Bank Umum, teks salinan lengkap dengan Lampiran I-IV, diakses 2026-10-30; OJK, halaman regulasi dan FAQ PADK 1/2026, diakses 2026-10-30.
