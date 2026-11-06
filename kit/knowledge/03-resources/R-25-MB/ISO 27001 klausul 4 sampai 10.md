---
node_id: std-iso27001-klausul
node_para: resource
title: ISO/IEC 27001 klausul 4 sampai 10
type: standard
status: aktif
source: rekomendasi
updated: 2026-10-29
summary: Persyaratan klausul 4-10 ISO/IEC 27001 (konteks sampai perbaikan), informasi terdokumentasi yang wajib secara umum, dan apa yang dicari auditor.
part_of: [ISO 27001]
relates: [ISO 27001 2022 ringkasan ISMS, ISO 27001 2022 Annex A kontrol, Manajemen risiko berbasis ISO 31000, Perbaikan berkelanjutan (PDCA PIR tech debt KPI)]
verified: 2026-11-05
---
## Inti
- Klausul 4 sampai 10 **tidak bisa dikecualikan**; hanya kontrol Annex A yang boleh dinyatakan tidak berlaku (dengan alasan).
- Jantungnya adalah **klausul 6.1.2 dan 6.1.3**: asesmen risiko berulang dan perlakuan risiko yang menghasilkan SoA.
- Kepemimpinan (klausul 5) diaudit lewat **bukti keterlibatan nyata**: kebijakan ditandatangani, sumber daya, hadir di tinjauan manajemen.
- **Audit internal dan tinjauan manajemen (klausul 9) harus sudah terlaksana sebelum audit sertifikasi.**
- Temuan terbanyak di lapangan: ruang lingkup kabur, risiko tanpa pemilik, sasaran keamanan tidak terukur, audit internal formalitas.
- Informasi terdokumentasi dibuktikan lewat rekaman (bukan hanya kebijakan): tanpa rekaman, kontrol dianggap tidak berjalan.

## Detail
### Ringkasan per klausul
| Klausul | Isi | Keluaran lazim |
|---|---|---|
| 4 Konteks | Isu internal dan eksternal, pihak berkepentingan dan persyaratannya, ruang lingkup, ISMS | Analisis konteks, daftar pihak berkepentingan, pernyataan ruang lingkup |
| 5 Kepemimpinan | Komitmen manajemen puncak, kebijakan keamanan informasi, peran, tanggung jawab, wewenang | Kebijakan, struktur organisasi keamanan, RACI |
| 6 Perencanaan | 6.1 risiko dan peluang (6.1.2 asesmen risiko, 6.1.3 perlakuan risiko dan SoA), 6.2 sasaran keamanan, perencanaan perubahan | Metodologi risiko, register risiko, rencana perlakuan, SoA, sasaran terukur |
| 7 Dukungan | Sumber daya, kompetensi, kesadaran, komunikasi, informasi terdokumentasi | Matriks kompetensi, rekaman pelatihan, rencana komunikasi, kendali dokumen |
| 8 Operasi | Perencanaan dan pengendalian operasi, asesmen risiko berkala, pelaksanaan perlakuan risiko | Rekaman asesmen ulang, bukti kontrol berjalan |
| 9 Evaluasi kinerja | 9.1 pemantauan dan pengukuran, 9.2 audit internal, 9.3 tinjauan manajemen | Metrik, program audit, laporan audit, notulen tinjauan |
| 10 Perbaikan | Perbaikan berkelanjutan, nonconformity dan tindakan korektif | Register temuan, analisis akar masalah, bukti penutupan |

### Informasi terdokumentasi yang wajib (secara umum)
Dokumen: ruang lingkup ISMS, kebijakan keamanan informasi, proses asesmen risiko, proses perlakuan risiko, SoA, sasaran keamanan informasi.
Rekaman: hasil asesmen dan perlakuan risiko, bukti kompetensi, bukti pemantauan dan pengukuran, program dan hasil audit internal, hasil tinjauan manajemen, nonconformity dan tindakan korektif. Daftar rinci dan penomorannya (perlu verifikasi) ada di teks resmi.

### Apa yang dicari auditor
| Klausul | Pertanyaan khas auditor | Bukti yang menenangkan |
|---|---|---|
| 4 | Mengapa ruang lingkup berhenti di sini? Antarmuka ke luar ruang lingkup? | Diagram ruang lingkup, daftar antarmuka, pembenaran |
| 5 | Siapa yang menyetujui kebijakan? Apa yang berubah karena arahan manajemen? | Tanda tangan, notulen, alokasi anggaran |
| 6 | Bagaimana kriteria penerimaan risiko ditetapkan? Siapa pemilik risiko? | Kriteria tertulis, pemilik per risiko, persetujuan risiko residual |
| 7 | Bagaimana tahu staf paham? | Hasil pelatihan, uji kesadaran, onboarding |
| 8 | Kapan terakhir risiko dinilai ulang? | Rekaman ulang setelah perubahan besar atau berkala |
| 9 | Apa tren metrik? Apa tindak lanjut audit lalu? | Dasbor, temuan yang ditutup, keputusan tinjauan |
| 10 | Akar masalah dan efektivitas koreksi? | Analisis akar masalah, verifikasi efektivitas |

### Anti-pattern
- Kebijakan disalin dari templat tanpa menyesuaikan konteks bank atau PJP.
- Satu orang keamanan memegang seluruh peran; manajemen puncak tidak terlibat.
- Sasaran keamanan seperti "meningkatkan keamanan" tanpa ukuran. Contoh sasaran terukur (contoh): waktu patch kerentanan kritis dan persentase staf lulus uji kesadaran.
- Audit internal dilakukan oleh pemilik proses yang sama (konflik kepentingan).
- Risiko ditulis sekali lalu tidak ditinjau setelah perubahan arsitektur; lihat [[Manajemen risiko berbasis ISO 31000]] untuk disiplin risiko dan [[Perbaikan berkelanjutan (PDCA PIR tech debt KPI)]] untuk siklus perbaikan.

### Kaitan
Gambaran besar dan alur sertifikasi: [[ISO 27001 2022 ringkasan ISMS]]. Kontrol yang dipilih dari hasil klausul 6: [[ISO 27001 2022 Annex A kontrol]].

Ringkasan dari pengetahuan umum, belum dicocokkan ke teks resmi berlisensi. Rujuk dokumen resmi untuk audit atau sertifikasi.

## Verifikasi (2026-11-05)
Klaim yang dikutip dicek ke sumber resmi atau sumber sekunder yang konsisten. Isi praktik umum dalam catatan ditulis dari praktik umum, bukan dikutip dari standar.
- ISO/IEC 27001:2022 (93 kontrol Annex A)
- ISO 31000:2018
