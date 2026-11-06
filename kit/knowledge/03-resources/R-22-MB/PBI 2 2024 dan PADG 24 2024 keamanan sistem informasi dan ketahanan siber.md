---
node_id: reg-bi-pbi-2-2024-kks-padg-24-2024
node_para: resource
title: PBI 2/2024 dan PADG 24/2024 tentang Keamanan Sistem Informasi dan Ketahanan Siber (diubah PADG 29/2026)
type: regulation
status: aktif
source: doc
updated: 2026-10-30
verified: 2026-10-30
summary: KKS bagi PJP (bank dan non-bank), PIP, pelaku pasar uang/valas: notifikasi insiden 1 jam sejak diketahui, laporan 3 hari kalender, lapor tahunan 31 Januari. PADG 29/2026 merinci sanksi dan infrastruktur vital.
part_of: [Regulasi Bank Indonesia untuk PJP]
relates: [PADG 32 2025 pengaturan industri sistem pembayaran, PBI 10 2025 pengaturan industri sistem pembayaran, Secure SDLC - keamanan dalam siklus pengembangan, SRE dan observabilitas (SLI SLO alert postmortem), ISO 27001 2022 Annex A kontrol]
amends: []
supersedes: []
depends_on: []
---
## Inti
- **PBI 2/2024** tentang KKS bagi PSP, pelaku pasar, dan pihak lain diatur BI; berlaku saat diundangkan (22 April 2024).
- **PADG 24/2024** (pelaksana), **diubah PADG 29/2026** (sanksi, infrastruktur vital).
- **Status aktif**: PADG 32/2025 Pasal 170 merujuk KKS.
- **Terikat**: bank umum penyedia jasa pembayaran dan PJP non-bank sama-sama (kesimpulan dari definisi).
- **Insiden** (PADG Pasal 45): notifikasi awal **maks 1 jam**; laporan **maks 3 hari kalender**.
- **Laporan tahunan** paling lambat **31 Januari**; tidak diterima sampai 15 Februari dianggap tidak menyampaikan (denda Rp5 juta).
- **Sanksi** (PBI Pasal 55): teguran, denda maks Rp5 juta per laporan, pencabutan izin.

## Detail
### Kewajiban kunci untuk penyelenggara sistem
| Kewajiban | Rujukan | Implikasi perancangan |
|---|---|---|
| Notifikasi awal insiden: kontak pelapor, informasi umum, asesmen awal dampak; maks 1 jam sejak diketahui | PADG Pasal 45 ayat 2-3 | Runbook dengan jam mulai "diketahui", kontak pengawas, templat notifikasi |
| Laporan insiden: kontak, informasi umum, analisis komprehensif dampak, forensik, kesimpulan, tindak lanjut perbaikan; maks 3 hari kalender sejak terjadi | PADG Pasal 45 ayat 2, 4 | Log dan forensik memadai; catat waktu kejadian dan waktu diketahui |
| Tim tanggap insiden diaktifkan, pendalaman (sumber, jenis, waktu, dampak, forensik), mitigasi, eskalasi | PADG Pasal 45 ayat 2 | Peran, eskalasi, dan simulasi (Pasal 44) |
| Laporan tahunan: tingkat kematangan KKS dan hasil identifikasi infrastruktur informasi vital; batas **31 Januari** untuk tahun sebelumnya; dengan lampiran bukti (mis. laporan audit KKS dan uji penetrasi); pertama Januari 2026 untuk 2025 | PBI Pasal 54 ayat 4; PADG Pasal 52-53, 65 | Penilaian kematangan dan bukti audit tiap tahun |
| Audit KKS berkala paling sedikit 1 kali setahun | PADG Pasal 12 ayat 1 | Jadwal audit dan pemindaian kerentanan |
| Penyampaian lewat sistem pelaporan BI (daring); luring bila sistem belum tersedia | PADG Pasal 55 | Akun dan PIC pelaporan |
| PADG 29/2026: tahunan terlambat (diterima 31 Jan sampai 15 Feb) dikenai **teguran tertulis**; tidak diterima sampai 15 Feb dinyatakan tidak menyampaikan, denda Rp5 juta, dan tetap wajib melapor; tidak melapor lebih dari 3 tahun berturut-turut penghentian kegiatan, lebih dari 5 tahun pencabutan izin | PADG Pasal 53 ayat 5-7, 56A ayat 1 | Kalender pelaporan dengan margin |
| PADG 29/2026: insidental, denda Rp5 juta bila notifikasi awal lebih dari 1 jam sejak diketahui atau laporan lebih dari 3 hari kalender sejak terjadi (terlambat atau tidak disampaikan) | PADG Pasal 56A ayat 2 | Alarm tenggat otomatis |
| PADG 29/2026: BI menetapkan penyelenggara, sistem aplikasi/infrastruktur, dan peta jalan perlindungan sebagai infrastruktur informasi vital sektor keuangan; kriteria minimal ukuran, keterhubungan, ketergantian, kompleksitas | PADG Pasal 54 | Inventaris dan klasifikasi sistem kritikal |

### Riwayat dan hubungan
- Pelaksana PBI 2/2024: PADG 24/2024; diubah PADG 29/2026. Bersambung dengan standar siber lama PBI 23/6/2021 Pasal 72 (dari catatan lain, tidak dicek ulang di sini); kini diatur terpisah.
- Dirujuk oleh [[PADG 32 2025 pengaturan industri sistem pembayaran]] (Pasal 170) dan Juknis 2.11.3 (framework KKS untuk persyaratan minimum). Rezim induk: [[PBI 10 2025 pengaturan industri sistem pembayaran]].

### Implikasi arsitektur dan operasi
- SOC, deteksi, pemantauan: [[SRE dan observabilitas (SLI SLO alert postmortem)]]; siklus pengembangan aman dan secure coding: [[Secure SDLC - keamanan dalam siklus pengembangan]].
- Kontrol teknis dan pengujian: [[ISO 27001 2022 Annex A kontrol]]; segmentasi: [[Metode zona jaringan dan lapis gateway]]; pemulihan dan RTO/RPO analisis dampak bisnis: [[BCP dan DR (BIA RTO-RPO strategi latihan)]].

### Yang belum terkonfirmasi
- Ukuran tingkat kematangan KKS (PADG Pasal 10 ayat 2 dan pedoman BI) tidak dibaca; juga petunjuk teknis pelaporan KKS eksternal BI.
- Klasifikasi PJP untuk tingkat penerapan (PBI Pasal 62, dirujuk ke PBI PJP dan PBI sistem pembayaran) tidak dirinci; bank umum tetap diatur OJK untuk aspek lain, tidak dikaji.
- Naskah PBI 2/2024 dibaca dalam terjemahan Inggris resmi BI; PADG 29/2026 dibaca tanpa tanda pengundangan (Berita Negara).
- Putaran 2 (2026-10-30): membaca teks primer PBI 2/2024, PADG 24/2024, PADG 29/2026; memeriksa tenggat insiden dan subjek yang terikat.

Sumber dibaca: Bank Indonesia, PBI 2/2024 (teks resmi terjemahan Inggris), PADG 24/2024 (teks lengkap dan penjelasan), PADG 29/2026 (batang tubuh dan penjelasan), diakses 2026-10-30; sebelumnya FAQ PADG 24/2024.
