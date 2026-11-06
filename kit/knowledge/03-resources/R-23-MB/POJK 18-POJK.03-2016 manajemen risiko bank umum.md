---
node_id: reg-bank-manajemen-risiko-bank-umum
node_para: resource
title: POJK 18/POJK.03/2016 tentang Penerapan Manajemen Risiko bagi Bank Umum (dan SEOJK 34/SEOJK.03/2016)
type: regulation
status: aktif
source: doc
updated: 2026-10-30
verified: 2026-10-30
summary: Kerangka manajemen risiko bank umum konvensional: 8 jenis risiko, komite dan SKMR independen, profil risiko triwulanan, BCM di bawah risiko operasional. Belum dicabut; Pasal 20-24 sebagian dicabut 2021.
part_of: [Regulasi perbankan OJK]
relates: [POJK 17 Tahun 2023 tentang Penerapan Tata Kelola bagi Bank Umum, POJK 11-POJK.03-2022 penyelenggaraan TI oleh bank umum, SEOJK 29-SEOJK.03-2022 ketahanan dan keamanan siber bank umum, Manajemen risiko berbasis ISO 31000, BCP dan DR (BIA RTO-RPO strategi latihan)]
amends: []
supersedes: []
depends_on: []
---
## Inti
- **POJK 18/POJK.03/2016** tentang Manajemen Risiko bagi Bank Umum, diundangkan 22 Maret 2016, berlaku sejak diundangkan (Pasal 35). Mencabut PBI 5/8/PBI/2003 dan PBI 11/25/PBI/2009.
- **Masih berlaku, tidak diganti** (POJK 17/2023 Pasal 141). **Pasal 20, 21, 22, dan 24** (produk dan aktivitas baru) dicabut POJK 13/POJK.03/2021.
- **Terikat**: bank umum konvensional, termasuk kantor cabang bank asing. PJP non-bank kena lewat bank.
- **Pilar (Pasal 2)**: pengawasan Direksi dan Dekom, kebijakan dan limit, SIMR, pengendalian intern. **8 risiko (Pasal 4)**: kredit, pasar, likuiditas, operasional, hukum, reputasi, stratejik, kepatuhan.
- **Pelaksana: SEOJK 34/SEOJK.03/2016**; isi teknis TI dan BCM ada di Lampiran I.

## Detail
### Kewajiban kunci untuk penyelenggara sistem
| Kewajiban | Pasal | Implikasi perancangan |
|---|---|---|
| Kebijakan MR memuat penetapan risiko produk/transaksi, metode ukur dan SIMR, limit dan toleransi, **rencana darurat (contingency plan) skenario terburuk** | 8 | Skenario gangguan sistem masuk kebijakan |
| Limit risiko: keseluruhan, per jenis risiko, per aktivitas fungsional | 9 | Sistem memantau limit secara terstruktur |
| Identifikasi, ukur, pantau, kendali risiko material; didukung **SIM tepat waktu** dan laporan akurat | 10-12 | Data risiko terkini, bukan batch lambat |
| Sistem pengendalian intern deteksi kelemahan dan penyimpangan tepat waktu | 13-15 | Log dan jejak audit |
| Komite MR (mayoritas Direksi) dan **SKMR independen** terhadap unit bisnis, lapor ke direktur utama | 16-19 | Pemisahan akses risk-taking vs risk control |
| **Laporan profil risiko ke OJK triwulanan** (posisi Mar/Jun/Sep/Des), paling lambat 15 hari kerja setelah akhir bulan | 23 | Pipeline data risiko dan kalender pelaporan |
| OJK dapat menilai; bank wajib menyediakan data | 28-29 | Data risiko siap diaudit |
| Pengungkapan MR dalam laporan tahunan | 30 | - |
| Sanksi: denda Rp1 juta per hari terlambat laporan, Rp50 juta bila lewat 1 bulan; sanksi administratif umum: teguran, turun tingkat kesehatan, pembekuan kegiatan tertentu, daftar tidak lulus, pemberhentian pengurus | 31-32 | Pelanggaran sistem berdampak pada pengurus |

### Risiko operasional, TI, dan BCM (SEOJK 34/2016 Lampiran I)
- Definisi risiko operasional (Pasal 1) mencakup **kegagalan sistem**, proses internal, kesalahan manusia, dan kejadian eksternal.
- Pengendalian TI: bank memastikan keamanan pemrosesan data elektronik; penilaian berkala keamanan sistem informasi dengan tindakan korektif; prosedur back-up dan rencana darurat; pengujian sebelum sistem informasi manajemen baru; klausul pemeliharaan dan antisipasi gangguan pada kontrak alih daya pengembangan perangkat lunak (menurut cuplikan Lampiran I yang terbaca).
- **BCM**: bank harus punya kebijakan Business Continuity Management yang minimal memuat **BIA, penilaian risiko operasional akibat gangguan, strategi pemulihan per bentuk gangguan, dokumentasi (rencana pemulihan bencana dan kontijensi), dan pengujian berkala**. Kebijakan rencana kelangsungan usaha juga melibatkan banyak satuan kerja, fleksibel untuk skenario tak terduga, diuji dan dikaji ulang berkala oleh Direksi.
- **Tidak ada POJK/SEOJK BCM tersendiri** yang ditemukan (pencarian OJK dan BI putaran 2). Rincian TI ada di POJK 11/2022 dan PADK 1/2026 ([[POJK 11-POJK.03-2022 penyelenggaraan TI oleh bank umum]]).

### Riwayat dan hubungan
- Dilengkapi PADK OJK 10/2026 tentang Penerapan Manajemen Risiko Country Risk dan Transfer Risk bagi Bank Umum (ditetapkan 21 September 2026, berlaku saat ditetapkan; melaksanakan Pasal 33 POJK 18/2016 dan Pasal 87-88 POJK 17/2023). Ketentuan country/transfer risk di SEOJK 34/2016 dan SEOJK 14/SEOJK.03/2025 tetap berlaku sepanjang tidak bertentangan; isi lainnya tidak dibaca tuntas.
- POJK 17/2023 Pasal 85 mewajibkan sistem peringatan dini dan evaluasi berkala, serta GRC terintegrasi yang didukung digitalisasi ([[POJK 17 Tahun 2023 tentang Penerapan Tata Kelola bagi Bank Umum]]).
- Pasal 99 POJK 17/2023 menyerahkan TI ke POJK TI bank umum, sehingga risiko TI diaudit lewat [[POJK 11-POJK.03-2022 penyelenggaraan TI oleh bank umum]] dan siber lewat [[SEOJK 29-SEOJK.03-2022 ketahanan dan keamanan siber bank umum]].

### Implikasi arsitektur dan operasi
- Risiko dan BCM: [[Manajemen risiko berbasis ISO 31000]], [[BCP dan DR (BIA RTO-RPO strategi latihan)]] (BIA, RTO/RPO, uji berkala); kontrol operasional: [[SRE dan observabilitas (SLI SLO alert postmortem)]].
- Hubungan dengan PJP: **melalui bank**: vendor kritikal dinilai dalam risiko operasional dan BCM bank, termasuk klausul gangguan dan uji bersama.

### Yang belum terkonfirmasi
- Status POJK 13/2021 sendiri (mungkin diganti aturan 2024-2025) dan dampaknya ke Pasal 20-24 POJK 18/2016: tidak dicek.
- Lampiran I SEOJK 34/2016 hanya dibaca sebagian (bagian TI dan BCM risiko operasional); nomor butir lampiran tidak dicatat. Perubahan SEOJK 34/2016 setelah 2016: tidak dicek.
- Isi PADK 10/2026 selain pertimbangan dan ketentuan peralihan tidak dibaca; SEOJK 14/SEOJK.03/2025 hanya diketahui lewat PADK itu dan hasil pencarian.
- Putaran 2 (2026-10-30): status POJK 18/2016 (tidak dicabut, parsial dicabut 2021), pasal MR, BCM, dan hubungan dengan POJK 17/2023 dicek ke teks primer.

Sumber dibaca: OJK/BPK, POJK 18/POJK.03/2016 teks lengkap; OJK, SEOJK 34/SEOJK.03/2016 batang tubuh dan sebagian Lampiran I; OJK, POJK 17/2023 teks lengkap (Pasal 85, 87-88, 141); OJK, PADK 10/2026 (pertimbangan dan peralihan); BPK, POJK 13/POJK.03/2021 Pasal 37; BPK halaman metadata POJK 18/2016 dan POJK 12/2021; diakses 2026-10-30.
