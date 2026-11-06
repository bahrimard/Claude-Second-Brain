---
node_id: reg-bank-pojk-11-2022-ti-bank-umum
node_para: resource
title: POJK 11/POJK.03/2022 tentang Penyelenggaraan Teknologi Informasi oleh Bank Umum
type: regulation
status: aktif
source: doc
updated: 2026-10-30
verified: 2026-10-30
summary: Aturan induk OJK untuk TI bank umum: tata kelola, manajemen risiko, siber, pihak penyedia jasa TI, lokasi pusat data/DRC, data pribadi, pelaporan. Mengikat bank, bukan PJP non-bank. Aktif.
part_of: [Regulasi perbankan OJK]
relates: [PADK OJK 1 2026 penyelenggaraan TI oleh bank umum, SEOJK 29-SEOJK.03-2022 ketahanan dan keamanan siber bank umum, SEOJK 24-SEOJK.03-2023 penilaian maturitas digital bank umum, POJK 21 Tahun 2023 tentang Layanan Digital oleh Bank Umum, BCP dan DR (BIA RTO-RPO strategi latihan), ISO 27001 2022 Annex A kontrol]
amends: []
supersedes: []
depends_on: []
---
## Inti
- **POJK 11/POJK.03/2022 tentang Penyelenggaraan TI oleh Bank Umum**, ditetapkan 6 Juli 2022, diundangkan 7 Juli 2022 (LN 2022 No. 5/OJK).
- **Berlaku 3 bulan setelah diundangkan** (Pasal 73); dipakai teks pasal, bukan tanggal di halaman OJK.
- **Status aktif**: mencabut POJK 38/2016 dan perubahannya POJK 13/2020 (Pasal 72); ketentuan pelaksana lama berlaku bila tak bertentangan (Pasal 71). SEOJK 21/2017 dicabut PADK 1/2026.
- **Yang terikat bank umum** (konvensional dan syariah); PJP non-bank tak terikat langsung.
- **Sembilan blok**: tata kelola, arsitektur, manajemen risiko, siber, PPJTI, penempatan sistem, data dan PDP, penyediaan jasa TI, pelaporan dan maturitas digital.
- **Sanksi garis besar**: teguran tertulis; bila belum dipenuhi, larangan produk baru, pembekuan kegiatan tertentu, dan/atau penurunan faktor tata kelola (Pasal 20, 27, 33, 42, 46, 63, 66).

## Detail
### Kewajiban kunci untuk penyelenggara sistem
| Kewajiban | Pasal | Implikasi perancangan |
|---|---|---|
| Tata kelola TI yang baik, kebijakan/standar/prosedur dikaji berkala | 2-3 | Dokumentasi dan kontrol perubahan harus bisa diaudit |
| Manajemen risiko TI: identifikasi, ukur, pantau, kendali; sistem informasi manajemen risiko memadai | 15 | Risk register terhubung ke inventaris aset dan insiden |
| Pengamanan informasi (SDM, proses, teknologi, fisik) dan jaringan C-I-A | 16-17 | Zona jaringan, enkripsi, kontrol akses |
| Rencana Pemulihan Bencana; uji aplikasi kritikal sesuai BIA minimal 1 kali setahun dengan pengguna TI; kaji ulang minimal 1 kali setahun | 18 | Latihan DR terjadwal dan terbukti |
| Ketahanan siber: identifikasi, pelindungan, deteksi, penanggulangan dan pemulihan; unit siber independen dari pengelola TI | 21, 26 | SOC/IR terpisah dari tim operasi |
| Penilaian sendiri maturitas siber tahunan (posisi Desember, Pasal 22); uji kerentanan berkala (Pasal 24); **uji skenario minimal 1 kali setahun** (Pasal 25 ayat 1), laporan ke OJK maks 10 hari kerja setelah selesai (Pasal 25 ayat 3). Pasal 25 adalah satu-satunya sumber frekuensi uji skenario; SEOJK siber tidak mengulangnya | 22-25 | Pentest dan simulasi sebagai siklus tahunan |
| Kebijakan PPJTI, kontrak minimal memuat kerahasiaan, audit independen berkala, subkontrak atas persetujuan bank, pelaporan kejadian kritis, penghentian, akses OJK | 29-30 | Klausul wajib untuk vendor dan mitra |
| Penilaian ulang materialitas bila organisasi PPJTI berubah signifikan; kondisi tertentu (kinerja buruk, insolven, pelanggaran rahasia bank/PDP) wajib dilaporkan ke OJK maks 3 hari kerja; rencana keluar (exit plan) | 31-32 | Desain portabilitas data dan exit |
| Sistem elektronik di pusat data/DRC di Indonesia; luar negeri perlu izin OJK; implementasi maks 6 bulan sejak izin | 35-36, 41 | Lokasi hosting adalah keputusan regulatori |
| Pemrosesan transaksi berbasis TI di Indonesia; oleh PPJTI luar negeri perlu izin OJK | 39 | Larangan default untuk pemrosesan offshore |
| Pengelolaan data; prinsip pelindungan data pribadi; penilaian dampak bila risiko meningkat; ketentuan pertukaran data pribadi | 43-45 | Klasifikasi data dan DPIA |
| Bank menyediakan jasa TI ke LJK lain hanya dengan izin OJK dan syarat tertentu | 48 | Berlaku bila bank menjual platform ke pihak lain |
| Insiden TI yang berpotensi atau telah menimbulkan kerugian signifikan atau mengganggu operasional: notifikasi awal maks 24 jam (tertulis, elektronik, ke OJK), laporan maks 5 hari kerja; bila otoritas lain mensyaratkan lebih cepat, dilaporkan ke OJK bersamaan dan dianggap memenuhi (ayat 4-5). Terlambat notifikasi awal disanksi Pasal 63 | 60, 63 | Runbook insiden dengan jam tenggat |
| Laporan: rencana pengembangan TI paling lambat akhir November tahun sebelumnya, ubah maks 1 kali paling lambat akhir Juni (Pasal 58); kondisi terkini TI maks 15 hari kerja setelah akhir tahun pelaporan (Pasal 59); laporan realisasi (Pasal 61); semua daring lewat sistem pelaporan OJK (Pasal 62); sanksi administratif atas pelanggaran pelaporan mengikuti ketentuan pelaporan bank (Pasal 62 ayat 2-3, Pasal 64) | 58-59, 61-65 | Kalender pelaporan; tanggal kalender rinci kini di PADK 1/2026 Lampiran II |
| Penilaian sendiri maturitas digital minimal 1 kali setahun, dilaporkan dalam laporan kondisi terkini TI | 66 | Tata caranya di [[SEOJK 24-SEOJK.03-2023 penilaian maturitas digital bank umum]] |
| Peralihan: penilaian maturitas siber, uji kerentanan, uji skenario, dan maturitas digital dilaksanakan pertama kali setelah ketentuan pelaksananya ditetapkan OJK | 70 | Tahun pertama sudah lewat (SEOJK 29/2022 dan 24/2023 terbit) |

### Riwayat dan hubungan
- Mencabut POJK 38/POJK.03/2016 dan POJK 13/POJK.03/2020.
- Pelaksana: [[PADK OJK 1 2026 penyelenggaraan TI oleh bank umum]] (TI umum, berlaku 1 Maret 2026) dan [[SEOJK 29-SEOJK.03-2022 ketahanan dan keamanan siber bank umum]] (siber).
- Dirujuk oleh [[POJK 21 Tahun 2023 tentang Layanan Digital oleh Bank Umum]] (Pasal 20: bank penyelenggara layanan digital wajib menerapkan POJK ini).
- Pelaksana tambahan: [[SEOJK 24-SEOJK.03-2023 penilaian maturitas digital bank umum]] (Pasal 66). Pasal 18(5), 28, 47, 65 dan lain-lain menyerahkan ketentuan lebih lanjut ke OJK; PADK 1/2026 melaksanakan Pasal 10-12, 15-18, 34, 38, 39, 43, 47, 52, 57, 65.

### Implikasi arsitektur dan operasi
- Hubungan dengan PJP: **langsung** bila PJP adalah bank; **melalui bank** bila PJP non-bank menjadi mitra atau vendor. Bank wajib memuat klausul Pasal 30 dalam kontrak, sehingga mitra akan diminta bukti audit independen, hak akses OJK, dan persetujuan subkontrak.
- Zona dan segmentasi: [[Metode zona jaringan dan lapis gateway]]; DR dan latihan: [[BCP dan DR (BIA RTO-RPO strategi latihan)]]; ketersediaan: [[Metode high availability dan scaling]].
- Kontrol keamanan: [[ISO 27001 2022 Annex A kontrol]], siklus pengembangan aman: [[Secure SDLC - keamanan dalam siklus pengembangan]], observabilitas insiden: [[SRE dan observabilitas (SLI SLO alert postmortem)]].
- Data pribadi: [[Privacy by design RoPA dan DPIA]], tata kelola data: [[Tata kelola data berbasis DAMA-DMBOK]].

### Yang belum terkonfirmasi
- Perubahan POJK 11/2022: halaman OJK tidak mencantumkan "diubah oleh" dan beberapa pencarian (termasuk 2026) tidak menemukan POJK perubahan; daftar regulasi OJK dinamis dan tidak bisa dipindai penuh, jadi "tidak ditemukan" belum sama dengan "tidak ada".
- Tanggal berlaku efektif persis (7 Oktober 2022 menurut hitungan tiga bulan dari 7 Juli 2022) tidak tertulis; halaman OJK menulis 7 Juli 2022 yang bertentangan dengan Pasal 73. Hitungan ini turunan saya.
- Putaran 2 (2026-10-30): nomor pasal 18, 20-28, 30-33, 36, 39, 41, 42, 46, 48, 58-66, 70-73 dicocokkan ulang ke teks POJK dari portal OJK dan semuanya benar; tambah Pasal 58-59, 62-64, 70. Lampiran pelaksana pelaporan kini di PADK 1/2026 yang sudah dibaca.
Sumber dibaca: peraturan.go.id (salinan Lembaran Negara), POJK 11/POJK.03/2022 Penyelenggaraan Teknologi Informasi oleh Bank Umum, teks lengkap termasuk penjelasan, diakses 2026-10-30; OJK, teks POJK 11/POJK.03/2022 (cek ulang pasal), diakses 2026-10-30; halaman regulasi OJK topik yang sama, diakses 2026-10-30.
