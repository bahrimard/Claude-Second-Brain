---
node_id: reg-bank-pojk-17-2023-tata-kelola-bank-umum
node_para: resource
title: POJK 17 Tahun 2023 tentang Penerapan Tata Kelola bagi Bank Umum
type: regulation
status: aktif
source: doc
updated: 2026-10-30
verified: 2026-10-30
summary: Payung tata kelola bank umum (143 pasal): GRC terintegrasi, komite pengarah TI, manajemen risiko, anti fraud, APU-PPT, data konsumen. Berlaku 14 Sep 2023; denda Rp2-50 miliar. Aturan lama banyak tetap berlaku.
part_of: [Regulasi perbankan OJK]
relates: [POJK 11-POJK.03-2022 penyelenggaraan TI oleh bank umum, POJK 8 Tahun 2023 program APU PPT dan PPPSPM di sektor jasa keuangan, UU 4 Tahun 2023 pengembangan dan penguatan sektor keuangan (P2SK), POJK 18-POJK.03-2016 manajemen risiko bank umum, Rahasia bank - UU Perbankan dan POJK 44 Tahun 2024, Manajemen risiko berbasis ISO 31000, Tata kelola risiko data dan privasi]
amends: []
supersedes: []
depends_on: []
---
## Inti
- **POJK 17/2023** tentang Penerapan Tata Kelola bagi Bank Umum, 143 pasal, **berlaku sejak diundangkan 14 September 2023** (Pasal 143). Mencabut POJK 55/2016 (Pasal 142); payung, banyak aturan lama tetap berlaku (Pasal 141), antara lain POJK 18/2016 dan POJK 11/2022. POJK 39/2019 anti fraud kini dicabut POJK 12/2024 (lihat [[Fraud - strategi anti fraud dan kerangka regulasi]]).
- **Yang terikat: bank umum.** PJP non-bank tidak terikat; kena melalui bank (pengadaan, anti fraud, kerja sama, risiko pihak ketiga).
- **TI dan data**: komite pengarah TI wajib dibentuk (Pasal 62 ayat 2); penyelenggaraan TI mengikuti POJK TI bank umum (Pasal 99); pengelolaan data dan rahasia bank (Pasal 27).
- **Sanksi** bertingkat, plus **denda Rp2 miliar sampai Rp50 miliar per pelanggaran** untuk bank dan/atau pemegang saham pengendali pada banyak pasal (mis. Pasal 91).

## Detail
### Kewajiban kunci untuk penyelenggara sistem
| Kewajiban | Pasal | Implikasi perancangan |
|---|---|---|
| Direksi menyediakan data dan informasi akurat, relevan, tepat waktu, termasuk ke Dekom; kelola data sesuai tata kelola | 27 | Dashboard dan data untuk Dekom |
| Komite Direksi minimal: manajemen risiko, kebijakan kredit, kredit, **pengarah TI**; komite Dekom: audit, pemantau risiko, remunerasi dan nominasi | 62-63 | Keputusan TI lewat komite; bukti rapat |
| Fungsi audit intern independen; komunikasi dengan OJK min 1 kali setahun; laporan temuan yang membahayakan kelangsungan usaha | 83 | Log dan akses audit |
| Manajemen risiko dan pengendalian intern; **sistem peringatan dini**; evaluasi berkala; **GRC terintegrasi didukung digitalisasi dan inovasi teknologi** | 85 | Satu register risiko dan kontrol lintas fungsi |
| Program APU-PPT-PPPSPM sesuai POJK 8/2023; denda Rp2-50 miliar menambah sanksi | 86 | Rujuk [[POJK 8 Tahun 2023 program APU PPT dan PPPSPM di sektor jasa keuangan]] |
| Country risk dan transfer risk dalam manajemen risiko; strategi, limit, laporan profil risiko, stress testing | 87-88 | Pelaksana PADK 10/2026 |
| Transparansi kondisi keuangan dan nonkeuangan; laporan sesuai POJK transparansi; **transparansi produk dan penggunaan data konsumen** | 94-95 | Informasi data nasabah terdokumentasi |
| Laporan terstruktur dan tidak terstruktur ke OJK lewat sistem pelaporan OJK | 97 | - |
| **Penyelenggaraan TI wajib mengikuti POJK TI bank umum** | 99 | [[POJK 11-POJK.03-2022 penyelenggaraan TI oleh bank umum]] |
| Pelaporan internal memadai didukung sistem informasi manajemen | 100 | - |
| **Strategi anti fraud** termasuk sistem manajemen anti penyuapan dan unit atau fungsi khusus | 113 | Kontrol fraud pada sistem |

### Riwayat dan hubungan
- Mencabut POJK 55/POJK.03/2016. Pelaksana: **SEOJK 14/SEOJK.03/2025 tentang Penerapan Tata Kelola bagi Bank Umum** (menurut pencarian OJK: ditetapkan 24 Juni 2025, mencabut SEOJK 13/SEOJK.03/2017; 16 faktor penilaian, penilaian sendiri berkala; teks tidak dibaca langsung).
- PADK OJK 10/2026 melaksanakan Pasal 87-88 untuk country risk dan transfer risk ([[POJK 18-POJK.03-2016 manajemen risiko bank umum]]).
- Rahasia bank: [[Rahasia bank - UU Perbankan dan POJK 44 Tahun 2024]]. Dasar UU: [[UU 4 Tahun 2023 pengembangan dan penguatan sektor keuangan (P2SK)]] (POJK 17/2023 tidak menyebut tegas pasalnya yang terbaca).

### Implikasi arsitektur dan operasi
- Hubungan dengan PJP: **melalui bank**; PJP sebagai vendor dinilai dalam manajemen risiko dan anti fraud bank.
- Risiko: [[Manajemen risiko berbasis ISO 31000]]; tata kelola: [[Tata kelola risiko data dan privasi]].
- **Kesinambungan bisnis**: POJK 17/2023 tidak mengatur BCM; BCM ada di SEOJK 34/2016 Lampiran I (risiko operasional) dan DRP di POJK 11/2022 Pasal 18; lihat [[POJK 18-POJK.03-2016 manajemen risiko bank umum]] dan [[BCP dan DR (BIA RTO-RPO strategi latihan)]].

### Yang belum terkonfirmasi
- Nomor bab selain Bab X (manajemen risiko, Pasal 85-91) dan Bab XIII (integritas pelaporan dan sistem TI, Pasal 94-102): tidak dicatat. Catatan versi awal menyebut "Bab V" dan "Bab XVI" dari ringkasan; dibuang karena pasal yang benar (62 dan 113) kini terbaca.
- Isi SEOJK 14/SEOJK.03/2025 (sumber hanya halaman dan FAQ OJK lewat pencarian; tanggal berlaku 24 Juni atau 24 Juli 2025 berbeda antar sumber).
- Pasal 1-26, 28-61, 64-82, 103-140 tidak dirinci; hanya pasal di tabel yang dibaca.
- Perubahan POJK 17/2023 setelah 2023: tidak ditemukan, tidak dicek menyeluruh.
- Putaran 2 (2026-10-30): teks lengkap POJK 17/2023 (96 halaman, salinan OJK) dibaca; Pasal 2, 27, 62-63, 83-91, 94-102, 113, 141-143 dicek.

Sumber dibaca: OJK, POJK 17 Tahun 2023 tentang Penerapan Tata Kelola bagi Bank Umum (teks lengkap dan penjelasan), FAQ POJK 17/2023; OJK, PADK 10/2026 (pertimbangan); diakses 2026-10-30.
