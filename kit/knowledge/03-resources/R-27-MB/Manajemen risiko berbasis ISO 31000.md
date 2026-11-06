---
node_id: met-risiko-iso31000
node_para: resource
title: Manajemen risiko berbasis ISO 31000
type: method
status: aktif
source: rekomendasi
updated: 2026-10-29
summary: Proses manajemen risiko praktis: konteks sampai pemantauan, risk register, skala kemungkinan x dampak, opsi perlakuan, risiko residual dan penyetujunya, risiko vendor, dan kaitan dengan ISO 27001.
part_of: [Tata kelola risiko data dan privasi]
relates: [ISO 27001 2022 ringkasan ISMS, PMBOK untuk Project Manager, COBIT 2019 dan TOGAF, BCP dan DR (BIA RTO-RPO strategi latihan), Secure SDLC - keamanan dalam siklus pengembangan]
---
## Inti
- Proses: **konteks -> identifikasi -> analisis -> evaluasi -> perlakuan -> pemantauan**, dengan komunikasi dan konsultasi sepanjang proses.
- Risiko diukur sebagai **kemungkinan x dampak**; skala harus **didefinisikan tertulis** sebelum dinilai, bukan perasaan.
- Empat opsi perlakuan: **hindari, kurangi, transfer, terima**.
- **Risiko residual disetujui oleh pemilik risiko**, bukan oleh tim teknis atau tim keamanan. Pemilik adalah orang dengan wewenang atas aset atau proses dan anggarannya.
- Risk register adalah **dokumen hidup**: pemilik, tanggal tinjau, status perlakuan, risiko residual.
- **Risiko vendor dan alih daya tetap risiko organisasi**: tanggung jawab tidak ikut dialihkan walau pekerjaannya dialihkan.
- Untuk ISO 27001, asesmen risiko menjadi dasar pemilihan kontrol dan Statement of Applicability.

## Detail
### Proses
| Langkah | Pertanyaan | Hasil |
|---|---|---|
| Konteks | Tujuan, batas, selera risiko, kriteria penilaian | Kriteria risiko tertulis |
| Identifikasi | Apa yang bisa salah, penyebab, dampak | Daftar risiko bernama jelas |
| Analisis | Seberapa mungkin, seberapa parah | Skor inheren |
| Evaluasi | Di atas atau di bawah ambang selera risiko | Daftar prioritas |
| Perlakuan | Opsi mana, siapa, kapan, biaya | Rencana perlakuan |
| Pemantauan | Apakah perlakuan efektif, risiko baru muncul | Tinjauan berkala, laporan |

### Skala contoh (angka berlabel contoh)
| Skor | Kemungkinan (contoh) | Dampak (contoh) |
|---|---|---|
| 1 | Jarang, kurang dari sekali per 5 tahun | Gangguan kecil, tanpa dampak pelanggan |
| 2 | Kadang, sekali per 1-5 tahun | Gangguan internal, pemulihan dalam hari yang sama |
| 3 | Mungkin, sekali per tahun | Pelanggan terdampak terbatas |
| 4 | Sering, tiap kuartal | Layanan kritis terhenti, kerugian signifikan |
| 5 | Hampir pasti, tiap bulan | Pelanggaran regulasi atau kerugian material |

| Skor total (kemungkinan x dampak) | Tingkat | Tindakan (contoh) |
|---|---|---|
| 1-4 | Rendah | Terima, pantau |
| 5-9 | Sedang | Rencana perlakuan, tinjau per semester |
| 10-16 | Tinggi | Perlakuan wajib, tinjau per kuartal |
| 20-25 | Kritis | Eskalasi ke manajemen puncak, hentikan aktivitas bila perlu |

Ambang dan nilai di atas contoh; tetapkan sendiri sesuai selera risiko dan regulasi yang berlaku.

### Opsi perlakuan
| Opsi | Arti | Contoh | Catatan |
|---|---|---|---|
| Hindari | Hentikan aktivitas pemicu | Tidak menyimpan data kartu | Kehilangan manfaat bisnis |
| Kurangi | Turunkan kemungkinan atau dampak | MFA, segmentasi, redundansi | Biaya kontrol harus sebanding |
| Transfer | Bagi beban finansial | Asuransi, klausul kontrak | Reputasi dan kepatuhan tidak berpindah |
| Terima | Sadar menanggung | Risiko rendah, biaya kontrol lebih besar | Tercatat dan disetujui pemilik |

ISO 31000 menyebut opsi yang lebih rinci (mis. menghilangkan sumber risiko, mengambil risiko demi peluang); empat opsi di atas adalah penyederhanaan kerja.

### Risiko residual
Risiko sisa setelah kontrol berjalan. Syarat penerimaan: skor residual di bawah ambang, **tertulis, dengan nama pemilik risiko, tanggal, dan tanggal tinjau**. Risiko residual tinggi tanpa persetujuan eksplisit adalah temuan audit.

### Risiko pihak ketiga
| Tahap | Kendali |
|---|---|
| Seleksi | Uji tuntas: keamanan, keuangan, kontinuitas, lokasi data |
| Kontrak | SLA, hak audit, notifikasi insiden, exit plan, pengembalian data |
| Operasi | Tinjau laporan layanan dan sertifikasi berkala |
| Keluar | Migrasi, penghapusan data terverifikasi |
Risiko konsentrasi (satu vendor untuk banyak fungsi kritis) dicatat sebagai risiko tersendiri.

### Kaitan dengan ISO 27001
Asesmen risiko keamanan informasi memakai proses yang sama: identifikasi aset dan ancaman, nilai risiko, pilih kontrol, setujui risiko residual oleh pemilik risiko, simpan sebagai informasi terdokumentasi. Lihat [[ISO 27001 2022 ringkasan ISMS]].

### Anti-pattern
- Register diisi sekali untuk audit, tidak ditinjau.
- Risiko ditulis sebagai kontrol ("belum ada firewall") bukan peristiwa dan dampak.
- Persetujuan residual oleh pihak yang tidak punya wewenang.
- Skala tidak didefinisikan sehingga skor antar-penilai tidak sebanding.
- Transfer ke vendor dianggap menyelesaikan risiko.

Risiko juga masuk ke perencanaan proyek di [[PMBOK untuk Project Manager]] dan kontinuitas di [[BCP dan DR (BIA RTO-RPO strategi latihan)]].
