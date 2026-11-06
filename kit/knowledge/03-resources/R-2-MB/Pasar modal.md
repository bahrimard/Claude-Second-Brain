---
node_id: hub-pasar-modal
node_para: resource
title: Hub pasar modal (kerangka dengan anggota instrumen dan alur)
type: method
status: draf
source: asumsi
updated: 2026-11-03
summary: Kerangka domain pasar modal dengan 8 anggota instrumen dan alur (saham, obligasi, SBN, reksa dana, kliring, kustodi, valuasi), semua draf dan verified belum. Catatan regulasi pasar modal belum ada.
hub: ya
relates: [Gadai saham (kerangka), Pemetaan regulasi ke standar dan metode, Regulasi perbankan OJK, Regulasi PDP ITE dan PSTE, Tata kelola risiko data dan privasi, QA Lead dan manajemen pengujian, UU 4 Tahun 2023 pengembangan dan penguatan sektor keuangan (P2SK), UU 4 Tahun 2026 perubahan atas UU P2SK, POJK 6 Tahun 2024 pembiayaan transaksi efek dan short selling, POJK 40-POJK.03-2017 kredit kepada perusahaan efek dengan agunan saham, Pohon keputusan regulasi yang berlaku untuk sistem, Manajemen risiko berbasis ISO 31000, Skenario uji - normal anomaly dan abnormal flow, Urutan prioritas ITSM - regulasi standar best practice]
---
## Inti
- **Hub kerangka** pasar modal dengan 8 catatan anggota (draf, `verified: belum`). **Catatan regulasi pasar modal belum ada**; klaim Indonesia hanya sebagian dicek. Jangan kutip pasal atau angka dari hub ini.
- **Sebelumnya** kit hanya punya [[Gadai saham (kerangka)]]; obligasi, sukuk, reksa dana, dan infrastruktur belum ada catatannya.
- **Jangan dibaca bila tugas tidak menyentuh pasar modal**; catatan anggota dibuat just-in-time.
- **Langkah pertama**: tentukan peran entitas, instrumen, dan aktivitas; itu menentukan regulator ([[Pohon keputusan regulasi yang berlaku untuk sistem]]).
- Beda dengan [[Gadai saham (kerangka)]]: itu jaminan saham, hub ini induk instrumen dan infrastruktur. Saling rujuk, jangan saling salin.
- Tiga tingkat prioritas ([[Urutan prioritas ITSM - regulasi standar best practice]]); belum dikonfirmasi berlaku di luar ITSM.

## Detail
### Peta domain (asumsi, diverifikasi saat dipakai)
| Segmen | Isi umum | Pelaku yang lazim disebut |
|---|---|---|
| Penawaran umum (pasar perdana) | Penerbitan saham, obligasi, atau sukuk ke publik | Emiten, penjamin emisi, penasihat hukum dan pendukung, regulator |
| Perdagangan (pasar sekunder) | Jual-beli efek di bursa atau di luar bursa | Perusahaan efek (perantara), bursa, investor |
| Kliring dan penyelesaian | Mencocokkan transaksi dan menukar efek dengan dana | Lembaga kliring dan penjaminan, lembaga penyelesaian |
| Kustodi | Penyimpanan dan pencatatan kepemilikan efek | Lembaga penyimpanan, bank kustodian |
| Pengelolaan investasi | Reksa dana dan pengelolaan portofolio | Manajer investasi, bank kustodian, agen penjual |
| Pembiayaan berbasis efek | Margin, repo, efek sebagai jaminan | Perusahaan efek, bank, pemberi pinjaman (lihat [[Gadai saham (kerangka)]]) |
| Pengawasan dan perlindungan investor | Perizinan, pelaporan, pencegahan penyalahgunaan pasar | Regulator, bursa dan lembaga pendukung (SRO) |
| Surat Berharga Negara | Obligasi dan sukuk negara, penerbitan dan perdagangan | Pemerintah sebagai penerbit, bank sentral, dealer utama (peran diverifikasi) |

### Instrumen (konsep umum, asumsi)
| Instrumen | Sifat dasar | Hal yang biasanya diperlukan saat merancang sistem |
|---|---|---|
| Saham | Kepemilikan ekuitas, harga berubah menurut pasar | Harga, lot, corporate action (dividen, split, rights), suspensi |
| Obligasi korporasi | Surat utang berkupon, jatuh tempo, peringkat | Kupon, tenor, harga bersih dan kotor, bunga berjalan, peringkat, pelunasan |
| Surat Berharga Negara | Utang negara (konvensional dan syariah) | Jenis seri, kupon, tenor, penerbitan ritel dan pasar sekunder |
| Sukuk | Surat berharga syariah berbasis aset atau akad | Struktur akad, imbal hasil, kepatuhan syariah |
| Reksa dana | Wadah dana kolektif dikelola manajer investasi | NAB, subscription dan redemption, biaya, jenis (pasar uang, pendapatan tetap, campuran, saham) |
| Efek lain (ETF, derivatif) | Produk turunan atau tercatat khusus | Cakupan ditentukan bila tugas menyentuh |

### Calon catatan (belum dibuat; id usulan, bukan tautan)
| Id usulan | Isi | Tingkat | Dibuat saat |
|---|---|---|---|
| `map-pasmod-penentuan-izin` | Peran dan aktivitas menjadi daftar regulasi berlaku | 1 | Tugas pertama yang menyentuh pasal |
| `reg-pasmod-undang-undang-pasar-modal` | Undang-undang pasar modal dan perubahannya lewat P2SK ([[UU 4 Tahun 2023 pengembangan dan penguatan sektor keuangan (P2SK)]], [[UU 4 Tahun 2026 perubahan atas UU P2SK]]) | 1 | Tugas menyentuh pasal |
| `reg-pasmod-...` lain | Satu catatan per aturan (efek bersifat utang dan sukuk, perusahaan efek, manajer investasi dan reksa dana, kustodian, lembaga infrastruktur), dengan `verified` | 1 | Tugas menyentuh pasal |
| `reg-pasmod-sbn` | Dasar hukum dan aturan pelaksana SBN | 1 | Tugas menyentuh SBN |
| `met-pasmod-risiko-pengawasan` | Risiko pasar, kredit, likuiditas, surveilans dan penyalahgunaan pasar | 3 | Menetapkan kebijakan risiko |
| `met-pasmod-apu-ppt-sekuritas` | APU-PPT bagi entitas pasar modal | 1 dan 3 | Bila entitas termasuk pihak pelapor (jangan menyamakan dengan PJP atau bank) |
| `met-pasmod-testing` | Skenario uji: batas harga, suspensi, gap penyelesaian, corporate action | QA | Menyusun test plan |

### Catatan anggota (dibuat 2026-11-03, instrumen dan alur)
Semua berstatus `draf` dan `verified: belum`: klaim spesifik Indonesia yang bergantung pada aturan atau praktik pasar hanya sebagian terkonfirmasi sumber resmi, dan beberapa sumber (BEI, DJPPR, KPEI) tidak dapat diakses. Baca Jejak verifikasi di tiap catatan sebelum mengandalkan angka atau nama aturan.

| Catatan | Isi | verified |
|---|---|---|
| [[Pasar modal - Obligasi korporasi dan matematika obligasi]] | Struktur obligasi korporasi, peringkat, wali amanat, pembayaran lewat KSEI, matematika harga (bersih, kotor, bunga berjalan, yield, duration) dengan contoh hitung, risiko, dan implikasi desain sistem. | belum |
| [[Pasar modal - Surat Berharga Negara (SUN dan sukuk negara)]] | SBN di Indonesia: SUN dan SBSN, seri ritel dan pasar, penerbit dan peran, pasar perdana dan sekunder, akad sukuk, beda dengan obligasi korporasi, dan implikasi desain sistem. Sumber DJPPR tak terjangkau. | belum |
| [[Pasar modal - Saham dan corporate action]] | Saham di BEI dan corporate action untuk perancang sistem: lot, fraksi, ARA/ARB, papan, suspensi, dividen, split, rights, bonus, tanggal cum-ex-recording, dampak ke posisi, harga, agunan, dan idempotensi. | belum |
| [[Pasar modal - Sistem perdagangan (OMS)]] | Rancangan OMS perusahaan efek: siklus hidup order, jenis dan validitas order BEI, pencocokan harga-waktu dan sesi, cek risiko pra-perdagangan, audit, konektivitas FIX, idempotensi, rekonsiliasi, keamanan. | belum |
| [[Pasar modal - Reksa dana (jenis NAB subscription dan redemption biaya sistem)]] | Reksa dana di Indonesia: jenis, para pihak, prospektus, hitung NAB per unit dengan contoh, cut-off dan harga unit, siklus redemption, biaya, risiko, dan implikasi desain sistem. Status regulasi terkini belum dicek. | belum |
| [[Pasar modal - Valuasi efek haircut dan LTV untuk produk jaminan]] | Metode valuasi efek sebagai jaminan: sumber harga wajar, mark-to-market, haircut dan LTV (rumus dan contoh), konsentrasi, gap risk, corporate action, suspensi, margin call, jejak audit, kualitas data. | belum |
| [[Pasar modal - kliring dan penyelesaian transaksi]] | Alur order sampai selesai: kliring (netting, penjaminan), penyelesaian efek dan dana, T+2 reguler di BEI, gagal serah, peran BEI/KPEI/KSEI/bank/OJK, rekonsiliasi, dan implikasi desain sistem. | belum |
| [[Pasar modal - kustodi pencatatan kepemilikan dan rekonsiliasi]] | Struktur kepemilikan efek di Indonesia (KSEI, rekening efek utama, sub rekening efek, SID, RDN), corporate action lewat kustodian, pembekuan efek untuk agunan, rekonsiliasi harian, kontrol, dan kegagalan umum. | belum |

### Dipakai ulang dari yang sudah ada
Jaminan saham dan pembiayaan efek: [[Gadai saham (kerangka)]], [[POJK 6 Tahun 2024 pembiayaan transaksi efek dan short selling]], [[POJK 40-POJK.03-2017 kredit kepada perusahaan efek dengan agunan saham]]. Regulasi sektor keuangan: [[Regulasi perbankan OJK]], [[UU 4 Tahun 2023 pengembangan dan penguatan sektor keuangan (P2SK)]], [[UU 4 Tahun 2026 perubahan atas UU P2SK]]. Data pribadi: [[Regulasi PDP ITE dan PSTE]]. Risiko: [[Manajemen risiko berbasis ISO 31000]]. Skenario normal, negatif, abnormal: [[Skenario uji - normal anomaly dan abnormal flow]]. Penentuan regulasi berlaku: [[Pemetaan regulasi ke standar dan metode]], [[Pohon keputusan regulasi yang berlaku untuk sistem]]. Manajemen pengujian: [[QA Lead dan manajemen pengujian]]. Tata kelola: [[Tata kelola risiko data dan privasi]].

### Pertanyaan terbuka (keputusan pemilik dan legal)
1. **Peran entitas**: perusahaan efek (perantara), manajer investasi, bank atau lembaga keuangan pemberi pinjaman, penyelenggara platform, atau pemakai instrumen sebagai jaminan?
2. **Instrumen prioritas**: saham saja, atau juga obligasi, SBN, sukuk, dan reksa dana?
3. **Aktivitas utama**: perdagangan, penawaran umum, kustodi, pengelolaan investasi, atau pembiayaan dan jaminan?
4. **Integrasi**: langsung ke lembaga infrastruktur pasar modal atau lewat mitra (perusahaan efek, kustodian)?
5. **Skala dan kebutuhan waktu nyata**: volume transaksi, kebutuhan harga langsung, jam operasional.
6. **Penanggung jawab hukum dan kepatuhan** untuk memverifikasi pasal sebelum dikutip.
7. **Hubungan dengan jalur gadai saham**: pemilik menunggu terbitnya PADK benda jaminan sebelum mengirim surat ke OJK ([[Gadai saham (kerangka)]]); pasar modal tidak mengubah keputusan itu.

### Pemicu membuat catatan anggota
Tugas menyentuh pasal pasar modal: buat `map-pasmod-penentuan-izin` dan catatan `reg-pasmod-...` yang relevan dengan `verified`. Tugas merancang sistem: buat catatan `met-pasmod-...` yang sesuai, lalu verifikasi ke sumber resmi (regulator, bursa, lembaga penyimpanan dan penyelesaian, dan penerbit SBN) sebelum dipakai sebagai acuan. Setiap anggota baru mendapat `part_of: [Pasar modal]` dan baris di tabel hub ini, lalu `brain.py check`.

### Batas
Hub ini tidak menyatakan kewajiban hukum apa pun dan bukan nasihat hukum. Peran lembaga, aturan, dan istilah yang disebut di atas adalah pengetahuan umum yang harus diverifikasi sebelum dipakai untuk keputusan.

## Verifikasi (2026-11-05): belum
UU 4/2023 sudah dicek. UU 4/2026 hanya dari sumber berita, belum dari naskah resmi. POJK 40/2017 belum dicek.
Status `verified` tetap belum sampai alasan ini tertutup.

## Verifikasi (2026-11-06): belum
UU 4/2023 sudah dicek dari teks PDF POJK 29/2025. POJK 40/2017 sudah ada. UU 4/2026 hanya dari sumber berita, belum dari naskah resmi.
Status `verified` tetap belum sampai alasan ini tertutup.
