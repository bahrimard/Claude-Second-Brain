---
node_id: std-iso27001-annex-a
node_para: resource
title: ISO/IEC 27001:2022 Annex A kontrol
type: standard
status: aktif
source: rekomendasi
updated: 2026-10-29
summary: 93 kontrol Annex A 2022 dalam 4 tema, kontrol penting bernomor, bukti yang lazim diminta auditor, dan penerapannya di arsitektur (zona, enkripsi, log, backup, akses).
part_of: [ISO 27001]
relates: [ISO 27001 2022 ringkasan ISMS, Metode zona jaringan dan lapis gateway, Secure SDLC - keamanan dalam siklus pengembangan, BCP dan DR (BIA RTO-RPO strategi latihan), Keluarga standar ISO dan PCI DSS terkait]
maps_to: [Metode zona jaringan dan lapis gateway, Secure SDLC - keamanan dalam siklus pengembangan, BCP dan DR (BIA RTO-RPO strategi latihan)]
verified: 2026-11-05
---
## Inti
- Annex A edisi 2022: **93 kontrol, 4 tema**: organisasional **37**, orang **8**, fisik **14**, teknologi **34**.
- Annex A adalah **daftar rujukan**, bukan daftar wajib: kontrol dipilih dari hasil asesmen risiko dan dicatat di SoA, tetapi pengecualian harus beralasan.
- **11 kontrol baru di 2022**: threat intelligence (5.7), layanan cloud (5.23), kesiapan TIK untuk kesinambungan (5.30), pemantauan keamanan fisik (7.4), manajemen konfigurasi (8.9), penghapusan informasi (8.10), data masking (8.11), pencegahan kebocoran data (8.12), aktivitas pemantauan (8.16), web filtering (8.23), pengkodean aman (8.28).
- Auditor menilai **bukti operasi** (log, tiket, rekaman uji), bukan keberadaan alat.
- Penomoran di bawah hanya yang diyakini; sisanya dirujuk lewat nama tema (perlu verifikasi ke teks resmi).

## Detail
### Tema organisasional (kontrol 5.x, 37 kontrol)
| Kontrol | Fokus | Bukti lazim | Penerapan arsitektur |
|---|---|---|---|
| 5.15 | Kontrol akses | Kebijakan akses, matriks peran, tinjauan hak akses berkala | Prinsip least privilege, RBAC, akses lewat gateway terpusat |
| 5.23 | Keamanan layanan cloud | Penilaian pemasok, perjanjian, pembagian tanggung jawab | Klasifikasi data sebelum ke cloud, kunci enkripsi dikelola sendiri bila risiko tinggi |
| 5.24 - 5.28 | Siklus insiden (perencanaan, penilaian, respons, pembelajaran, pengumpulan bukti) | Prosedur insiden, tiket, post-incident review | Log tak terubah, jejak waktu tersinkron untuk forensik |
| 5.30 | Kesiapan TIK untuk kesinambungan | Hasil uji pemulihan, RTO dan RPO terdokumentasi | Lihat [[BCP dan DR (BIA RTO-RPO strategi latihan)]] |
| 5.31 | Persyaratan hukum, regulasi, kontrak | Register kewajiban dan pemilik | Kontrol dipetakan ke regulasi yang berlaku |
| 5.34 | Privasi dan perlindungan PII | Inventaris data pribadi, kebijakan privasi, DPIA | Minimisasi data, masking, kontrol retensi |

### Tema orang (6.x, 8 kontrol)
Penyaringan, ketentuan kerja, kesadaran dan pelatihan, proses disipliner, tanggung jawab setelah berhenti kerja, kerahasiaan, kerja jarak jauh, pelaporan peristiwa.
- Bukti: rekaman onboarding, kehadiran dan skor pelatihan, perjanjian kerahasiaan, saluran pelaporan.
- Arsitektur: perangkat dan akses jarak jauh lewat VPN atau zero trust, pencabutan akses otomatis saat offboarding.

### Tema fisik (7.x, 14 kontrol)
Perimeter, entri fisik, pengamanan ruang dan peralatan, pemantauan fisik (7.4, baru), utilitas pendukung, kabel, pemeliharaan, pembuangan aman.
- Bukti: log akses ruang server, CCTV, berita acara pemusnahan media.
- Arsitektur: pusat data dan DR dengan kontrol fisik setara; pada cloud, bukti diambil dari laporan atestasi penyedia.

### Tema teknologi (8.x, 34 kontrol)
| Kontrol | Fokus | Bukti lazim | Penerapan arsitektur |
|---|---|---|---|
| 8.9 | Manajemen konfigurasi | Baseline, hasil pemeriksaan penyimpangan | Infrastructure as code, hardening standar |
| 8.10 | Penghapusan informasi | Kebijakan retensi, bukti penghapusan | Job purge, crypto-shredding |
| 8.11 | Data masking | Aturan masking per lingkungan | Data non-produksi disamarkan |
| 8.12 | Pencegahan kebocoran data | Kebijakan, alert DLP | Kontrol egress di zona dan gateway |
| 8.13 | Backup | Jadwal, uji restore | Backup terenkripsi, salinan terpisah (offline atau lintas lokasi) |
| 8.15 | Logging | Konfigurasi log, retensi, perlindungan | Log terpusat, tak dapat diubah, tersinkron waktu |
| 8.16 | Aktivitas pemantauan | Aturan alert, penanganan | Deteksi anomali, korelasi SIEM |
| 8.24 | Kriptografi | Kebijakan kunci, siklus hidup kunci | TLS di jalur data, enkripsi at rest, KMS atau HSM |
| 8.25 | Siklus hidup pengembangan aman | Prosedur SDLC | Lihat [[Secure SDLC - keamanan dalam siklus pengembangan]] |
| 8.28 | Pengkodean aman | Standar kode, hasil review | SAST, review kode |
| 8.29 | Pengujian keamanan | Laporan uji, retest | DAST, pentest sebelum rilis |
| 8.32 | Manajemen perubahan | Tiket perubahan, persetujuan, rollback | Pipeline dengan gerbang persetujuan |

Kontrol jaringan (mis. segregasi jaringan) dan akses istimewa juga ada di tema ini; zona, segmentasi, dan gateway dibahas di [[Metode zona jaringan dan lapis gateway]].

### Cara memilih dan membuktikan
- **Kapan dipakai**: ubah daftar kontrol ini menjadi checklist arsitektur saat desain, bukan menjelang audit.
- **Kapan jangan**: jangan menyatakan kontrol "tidak berlaku" hanya karena sulit; alasan harus berbasis risiko.
- **Anti-pattern**: kontrol ada di kebijakan tetapi tidak ada rekaman; log dikumpulkan tetapi tidak ditinjau; backup tidak pernah diuji restore.
- **Trade-off**: enkripsi dan log yang kaya menambah biaya dan latensi; tentukan berdasarkan klasifikasi data.

Ringkasan dari pengetahuan umum, belum dicocokkan ke teks resmi berlisensi. Rujuk dokumen resmi untuk audit atau sertifikasi.

## Verifikasi (2026-11-05)
Klaim yang dikutip dicek ke sumber resmi atau sumber sekunder yang konsisten. Isi praktik umum dalam catatan ditulis dari praktik umum, bukan dikutip dari standar.
- ISO/IEC 27001:2022 (93 kontrol Annex A)
