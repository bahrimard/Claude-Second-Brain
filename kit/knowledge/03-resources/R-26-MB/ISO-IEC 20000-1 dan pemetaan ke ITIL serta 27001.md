---
node_id: std-iso20000-pemetaan
node_para: resource
title: ISO/IEC 20000-1 dan pemetaan ke ITIL serta 27001
type: standard
status: aktif
source: rekomendasi
updated: 2026-10-29
summary: ISO/IEC 20000-1 (bisa disertifikasi) lawan ITIL (panduan), pemetaan garis besar ke praktik ITIL dan kontrol 27001, integrasi ISMS dan SMS, serta kapan perlu sertifikasi.
part_of: [IT Service Management]
relates: [ITIL 4 ringkasan, Praktik ITIL 4 kunci untuk operasi, ISO 27001 2022 ringkasan ISMS, Keluarga standar ISO dan PCI DSS terkait]
maps_to: [Praktik ITIL 4 kunci untuk operasi, ISO 27001 2022 Annex A kontrol]
verified: 2026-11-05
---
## Inti
- **ISO/IEC 20000-1 adalah standar persyaratan sistem manajemen layanan (SMS) yang bisa disertifikasi; ITIL adalah panduan praktik yang tidak disertifikasi.**
- ITIL menjawab "bagaimana praktiknya"; 20000-1 menjawab "apa yang harus dibuktikan oleh sistem manajemen".
- Struktur 20000-1 mengikuti kerangka standar sistem manajemen yang sama dengan 27001 (klausul 4 sampai 10), sehingga **mudah diintegrasikan** dengan ISMS.
- Pemetaan ke ITIL dan 27001 bersifat **garis besar**; nomor kontrol dan klausul rinci perlu diverifikasi ke teks resmi.
- Sertifikasi 20000-1 bernilai bila Anda **penyedia layanan TI** dengan komitmen SLA kepada pihak lain.

## Detail
### 20000-1 lawan ITIL
| Aspek | ISO/IEC 20000-1 | ITIL 4 |
|---|---|---|
| Sifat | Persyaratan (shall), diaudit | Panduan praktik |
| Output organisasi | Sertifikat | Tidak ada sertifikat organisasi (sertifikasi individu ada) |
| Fokus | Bukti sistem manajemen berjalan | Cara membangun praktik dan nilai |
| Dipakai untuk | Kepatuhan kontraktual dan kepercayaan | Peningkatan kematangan |

### Pemetaan garis besar
| Area 20000-1 (klausul operasi) | Praktik ITIL 4 | Kontrol 27001 terkait (garis besar, perlu verifikasi) |
|---|---|---|
| Portofolio dan katalog layanan, aset, konfigurasi | Service catalogue, IT asset, service configuration | Inventaris aset, manajemen konfigurasi (8.9) |
| Hubungan dan perjanjian: relasi bisnis, service level, pemasok | Relationship, service level, supplier management | Keamanan hubungan pemasok (5.19 sampai 5.22) |
| Penawaran dan permintaan: anggaran, kapasitas | Service financial, capacity and performance | Manajemen kapasitas (8.6) |
| Desain, bangun, transisi: perubahan, rilis, deployment | Change enablement, release, deployment | Manajemen perubahan (8.32) |
| Resolusi dan pemenuhan: insiden, permintaan, masalah | Incident, service request, problem | Manajemen insiden (5.24 sampai 5.28) |
| Jaminan layanan: ketersediaan, kesinambungan, keamanan | Availability, service continuity, information security | Kesiapan TIK untuk kesinambungan (5.30), seluruh Annex A |
| Evaluasi dan perbaikan | Continual improvement, measurement and reporting | Klausul 9 dan 10 ([[ISO 27001 klausul 4 sampai 10]]) |

### Integrasi sistem manajemen (ISMS + SMS)
| Elemen | Dibagi bersama | Tetap terpisah |
|---|---|---|
| Kebijakan dan kepemimpinan | Komite pengarah, tinjauan manajemen gabungan | Sasaran khusus keamanan dan khusus layanan |
| Audit internal | Satu program, auditor lintas standar | Daftar periksa per standar |
| Informasi terdokumentasi | Kendali dokumen dan rekaman | Prosedur spesifik (mis. SoA, katalog layanan) |
| Risiko | Satu register dengan kategori | Metodologi bisa berbeda tingkat detail |
| Perbaikan | Satu register temuan dan tindakan korektif | - |

Titik temu paling kuat: **change, incident, continuity, supplier** adalah area di mana satu bukti operasi dapat memenuhi kedua standar (lihat [[Praktik ITIL 4 kunci untuk operasi]]).

### Kapan perlu sertifikasi 20000-1
| Kondisi | Rekomendasi |
|---|---|
| Menjual layanan TI terkelola dengan SLA ke bank atau lembaga lain | Pertimbangkan sertifikasi |
| Hanya internal, tanpa tuntutan kontrak | ITIL praktis saja; sertifikasi opsional |
| Sudah punya 27001 dan ingin efisiensi audit | Integrasikan, gunakan audit gabungan |
| Sumber daya terbatas | Prioritaskan 27001; tambahkan 20000-1 setelah proses insiden dan perubahan stabil |

### Anti-pattern
- Memaksakan sertifikasi sebelum ada rekaman operasi.
- Memperlakukan pemetaan tabel ini sebagai pengganti pembacaan klausul resmi.
- Dua sistem manajemen paralel dengan dokumen ganda dan tanpa pemilik bersama.

Ringkasan dari pengetahuan umum, belum dicocokkan ke teks resmi berlisensi. Rujuk dokumen resmi untuk audit atau sertifikasi.

## Verifikasi (2026-11-05)
Klaim yang dikutip dicek ke sumber resmi atau sumber sekunder yang konsisten. Isi praktik umum dalam catatan ditulis dari praktik umum, bukan dikutip dari standar.
- ISO/IEC 20000-1:2018
- ITIL 4 (diluncurkan Februari 2019, dimiliki PeopleCert sejak 2021) - sumber sekunder
- ISO/IEC 27001:2022 (93 kontrol Annex A)
