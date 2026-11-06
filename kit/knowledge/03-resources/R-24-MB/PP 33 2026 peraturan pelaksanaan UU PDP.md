---
node_id: reg-pdp-pp-33-2026
node_para: resource
title: PP 33/2026 tentang Peraturan Pelaksanaan UU Pelindungan Data Pribadi
type: regulation
status: aktif
source: asumsi
updated: 2026-10-30
verified: belum
summary: PP pelaksana UU PDP, ditetapkan 16 Juli 2026, berlaku 16 Januari 2027 (LN 2026 No. 88, dari pihak ketiga). Teks resmi belum didapat di JDIH per 2026-11-05; pasal belum terkonfirmasi.
part_of: [Regulasi PDP ITE dan PSTE]
relates: [UU 27 2022 pelindungan data pribadi, Ringkasan kewajiban PDP ITE dan PSTE untuk perancang sistem keuangan, Perpres Lembaga PDP (pembentukan lembaga pengawas UU PDP), Privacy by design RoPA dan DPIA]
amends: []
supersedes: []
depends_on: [UU 27 2022 pelindungan data pribadi]
---
## Inti
- **PP 33/2026 tentang Peraturan Pelaksanaan UU 27/2022 PDP**: menurut katalog hukum pihak ketiga, ditetapkan dan diundangkan 16 Juli 2026, berlaku 16 Januari 2027 (LN 2026 No. 88, 12 bab, 225 pasal).
- **Status: terbit, belum efektif per 2026-10-30.** Siapkan kepatuhan sekarang.
- **Teks primer belum terbaca**: isi berasal dari ringkasan sekunder; nomor pasal tidak boleh dikutip ke dokumen resmi.
- **Lembaga PDP belum terbentuk**: hal yang diserahkan ke lembaga belum bisa berjalan penuh ([[Perpres Lembaga PDP (pembentukan lembaga pengawas UU PDP)]]).
- Mengikat pengendali dan prosesor; prinsip UU diterjemahkan menjadi kontrak, catatan, penilaian, dan prosedur.
- Sanksi administratif hingga 2 persen pendapatan tahunan (menurut sumber sekunder, Pasal 185), selaras batas UU (Pasal 57 ayat 3).

## Detail
### Kewajiban kunci untuk penyelenggara sistem
Semua baris: menurut sumber sekunder, belum diverifikasi ke teks primer. Pasal dalam kurung dari ringkasan sekunder yang berbeda-beda dan bisa keliru (urutannya pun janggal: prosesor Pasal 13-16 mendahului dasar pemrosesan Pasal 30; perlakukan semua sebagai tidak andal).

| Topik | Isi menurut sumber sekunder | Implikasi perancangan |
|---|---|---|
| Dasar pemrosesan | Wajib punya dasar sebelum memproses (Pasal 30 ayat 1 menurut satu katalog); enam dasar tetap; perjanjian harus benar-benar diperlukan; kepentingan sah didukung penilaian terdokumentasi | Simpan LIA per aktivitas |
| Hak subjek | Pembaruan, akses, salinan, tarik persetujuan, pembatasan dalam 3 x 24 jam (selaras UU); verifikasi identitas pemohon (Pasal 20-27 menurut satu sumber) | Kanal dan verifikasi, SLA |
| Prosesor | Perjanjian memuat cakupan, tujuan, jangka waktu, hak-kewajiban, audit; sub-prosesor perlu persetujuan tertulis (Pasal 13-16) | Kontrak pemrosesan |
| DPIA | Wajib sebelum pemrosesan berisiko tinggi; "skala besar" kontekstual tanpa angka; teknologi baru memicu; diperbarui bila risiko berubah (Pasal 120-122) | [[Privacy by design RoPA dan DPIA]] |
| Notifikasi kegagalan | Tertulis ke subjek dan lembaga paling lambat 3 x 24 jam (Pasal 114); publik bila berdampak serius (Pasal 115) | Runbook insiden, log forensik |
| DPO (PPDP) | Ditunjuk bila kriteria terpenuhi, selaras putusan MK 151/PUU-XXII/2024 (Pasal 142-147); definisi PPDP di Pasal 1 angka 25 menurut satu katalog | Struktur organisasi |
| Transfer lintas negara | Tiga jalur: kecukupan, perlindungan memadai (SCC atau BCR), persetujuan terbatas (Pasal 160-166) | Peta aliran data, kontrak |
| Merger dan akuisisi | Diatur khusus (Pasal 131-137 menurut satu sumber) | Proses korporasi |
| Sanksi | Peringatan tertulis, henti sementara, hapus/musnahkan data, denda (Pasal 184-185) | Daftar risiko kepatuhan |

### Riwayat dan hubungan
- Melaksanakan UU 27/2022, yang di banyak pasalnya memerintahkan PP (Pasal 10, 12, 13, 34, 48, 54, 56, 57, 61 menurut catatan lama; belum dicek ulang). Tidak mengubah prinsip UU.
- Masa transisi: pemrosesan tetap boleh selama tidak bertentangan dengan PP (Pasal 223 menurut sumber sekunder).
- Perbedaan "ditetapkan" vs "diundangkan": satu katalog menyebut keduanya 16 Juli 2026; belum terkonfirmasi dari Lembaran Negara.

### Implikasi arsitektur dan operasi
- Backlog kepatuhan sebelum 16 Januari 2027: inventori pemrosesan (ROPA), LIA, DPIA, kontrak prosesor, runbook notifikasi 3 x 24 jam, peta transfer lintas negara.
- Runbook insiden terhubung ke [[SRE dan observabilitas (SLI SLO alert postmortem)]] dan [[BCP dan DR (BIA RTO-RPO strategi latihan)]]; kontrol keamanan ke [[ISO 27001 2022 Annex A kontrol]].
- Jangan mengunci rancangan pada pasal tertentu sebelum salinan resmi dibaca.

### Yang belum terkonfirmasi
- Judul resmi dari Lembaran Negara, tanggal ditetapkan dan diundangkan, tanggal berlaku, LN dan TLN, jumlah pasal (225 menurut satu katalog; katalog lain menampilkan "120 pasal", kemungkinan cuplikan), semua nomor pasal di atas.
- Retensi dan penghapusan: asas hapus setelah retensi atau atas permintaan subjek terlihat di Pasal 9 menurut satu katalog; ketentuan rinci tidak ditemukan. ROPA hanya disebut sepintas.
- Ketentuan khusus sektor keuangan: belum terlihat. Apakah PP ini mencabut Permenkominfo 20/2016: tidak diketahui.
- Putaran 2 (2026-10-30): teks primer dicari dan TIDAK ditemukan di: portal peraturan BPK (pencarian nomor 33 tahun 2026 hanya menampilkan Perpres 33/2026 tentang hal lain); JDIH Setneg (daftar PP 2026 berhenti di PP 31/2026 bertanggal 2 Juli 2026, jadi indeksnya tertinggal); portal peraturan Kemenkum (berkas PP 31/2026 ada, PP 32 sampai 34 tidak); JDIH Komdigi (hanya produk kementerian). Ketiadaan di portal bukan bukti PP tidak ada: kantor hukum, media dan katalog pihak ketiga konsisten melaporkannya. Tautan PDF pada katalog pihak ketiga bukan portal resmi dan tidak dipakai.
- Kompas 27 Juli 2026 melaporkan Komdigi menyebut dua peraturan yang belum ditetapkan tanpa menamai (mungkin Perpres lembaga); tidak mengandung PP 33/2026. Belum terjelaskan.

Sumber dibaca: ringkasan sekunder (Allen and Gledhill, SIP Law Firm, Veritask, Bisnis.com, Katadata, katalog hukum pihak ketiga) dan pencarian portal BPK, JDIH Setneg, portal peraturan Kemenkum, JDIH Komdigi (PP tidak ditemukan), diakses 2026-10-30.

## Verifikasi (2026-11-06): pembaruan lanjutan
Pembaruan (2026-11-06): riset lanjutan tidak menemukan teks PP 33/2026 di BPK, JDIH Setneg, maupun Komdigi. Pasal dan nomor tetap dari sumber sekunder dan jangan dikutip. PP 17/2025 (pelindungan anak) dan PP 31/2026 yang muncul di indeks resmi bukan peraturan PDP dan tidak boleh dijadikan dasar PDP. Label PP 8/2026 di satu artikel JDIH Jakarta keliru dan tidak dipakai. Tetap belum.

Pembaruan (2026-11-06): tiga kueri baru (termasuk LN 2026 No. 88 dan peraturan.go.id) tetap tidak menemukan salinan resmi PP 33/2026. Yang didukung sumber sekunder, bukan naskah: ditetapkan dan diundangkan 16 Juli 2026, berlaku 16 Januari 2027 (Pasal 225), 225 pasal dalam 12 bab. Sumber: PwC (https://www.pwc.com/id/en/pwc-publications/services-publications/digital-publications/government-regulation-33-2026-personal-data-protection.html), Veritask (https://veritask.ai/id/artikel/pengaturan-teknis-pelindungan-data-pribadi-dan-kewajiban-pengendali-serta-prosesor-akhirnya-terbit-lewat-pp-33-2026), dan Meridian (https://meridianhukum.com/peraturan/pp-no-33-tahun-2026) yang menyebut sumber jdih.setneg.go.id tanpa tautan salinan. Konflik penomoran di JDIH Jakarta (PP 8/2026) belum tertutup. Yang masih belum: salinan resmi, nomor pasal, dan isi kewajiban. Tetap belum.

## Verifikasi (2026-11-06): pembaruan lanjutan (3)
Pembaruan (2026-11-06): jdih.go.id tidak dapat diakses (DNS gagal). Peraturan.go.id mengembalikan 404 pada berkas dugaan dan halaman pencarian. Pencarian portal BPK (kata kunci pelindungan data pribadi 2026) hanya menampilkan UU 27/2022 pada 10 hasil pertama dan tidak memuat PP 33/2026. Tiga kueri pencarian umum juga tidak menemukan salinan resmi. Sumber sekunder baru, belum dari naskah: ConventusLaw menyebut PP ditandatangani Presiden dan diundangkan oleh Sekretaris Negara pada 16 Juli 2026, dengan ketentuan pelanggaran data di Pasal 114 sampai 118 (https://conventuslaw.com/?p=139669). Nomor Pasal 185 tidak dikonfirmasi dari teks mana pun. Tetap belum.

## Verifikasi (2026-11-06): dokumen dari pengguna
Pembaruan (2026-11-06): berkas "Perpres No. 33 Tahun 2026.pdf" yang diberikan pengguna ternyata Peraturan Presiden Nomor 33 Tahun 2026 tentang hak keuangan dan fasilitas lainnya bagi pimpinan dan pejabat Badan Otorita Pengelola Pantai Utara Jawa. Teksnya tidak memuat kata "pelindungan data" sama sekali. Berkas ini bukan peraturan pelaksana UU PDP dan tidak menggantikan atau membuktikan PP 33/2026. Teks PP 33/2026 yang dimaksud catatan ini tetap belum ditemukan. Tetap belum.

## Verifikasi (2026-11-06): teks lengkap dari datahukum
Pembaruan (2026-11-06): teks PP 33/2026 kini terbaca utuh dari https://www.datahukum.com/peraturan/PP_33_Tahun_2026.html (status "Berlaku (Terkonsolidasi)"; sumber sekunder, bukan BPK atau JDIH). Dicek terhadap teks itu: judul sebagai peraturan pelaksana UU 27/2022; ditetapkan dan diundangkan 16 Juli 2026, LN 2026/88 (cocok dengan PwC dan ConventusLaw); Pasal 225 menyatakan berlaku 6 bulan sejak diundangkan, yaitu sekitar 16 Januari 2027; definisi PPDP (Pejabat atau Petugas Pelindungan Data Pribadi) di Pasal 1; penilaian dampak PDP di Pasal 120; pembaruan dan perbaikan data dalam 3 x 24 jam di Pasal 71; BAB V transfer data ke luar wilayah; sanksi administratif (peringatan tertulis, penghentian sementara, penghapusan atau pemusnahan, denda administratif). Pemberitahuan kegagalan PDP diatur dalam Peraturan Lembaga. Status tetap belum sampai JDIH atau BPK dipastikan, dan pengguna perlu memutuskan apakah teks datahukum diterima sebagai sumber.

## Status (2026-11-06)
Dilewati atas permintaan pemilik. Tetap `verified: belum` dan tidak dihapus: catatan ini masih dirujuk 10 catatan lain, jadi belum ada dasar penghapusan (aturan H24 mensyaratkan tidak ada keterkaitan sama sekali). Penghapusan hanya dilakukan setelah pemilik mengonfirmasi secara eksplisit.
