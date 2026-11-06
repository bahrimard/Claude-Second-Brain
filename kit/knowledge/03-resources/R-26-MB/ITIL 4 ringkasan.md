---
node_id: std-itil4-ringkasan
node_para: resource
title: ITIL 4 ringkasan
type: standard
status: aktif
source: rekomendasi
updated: 2026-10-29
summary: ITIL 4: Service Value System, empat dimensi, tujuh prinsip, rantai nilai enam aktivitas, 34 praktik, model perbaikan berkelanjutan, alasan memilih dan batasannya.
part_of: [IT Service Management]
relates: [Praktik ITIL 4 kunci untuk operasi, ISO-IEC 20000-1 dan pemetaan ke ITIL serta 27001, Siklus hidup IT service ujung ke ujung, Perbaikan berkelanjutan (PDCA PIR tech debt KPI)]
verified: 2026-11-05
---
## Inti
- ITIL 4 adalah **kerangka praktik terbaik manajemen layanan TI** berorientasi **co-creation** nilai antara penyedia dan konsumen.
- Kerangka utama **Service Value System (SVS)**: prinsip, tata kelola, rantai nilai, praktik, dan perbaikan berkelanjutan, digerakkan oleh peluang atau permintaan.
- **4 dimensi**: organisasi dan orang; informasi dan teknologi; mitra dan pemasok; aliran nilai dan proses.
- **7 prinsip panduan**; **rantai nilai 6 aktivitas**; **34 praktik** (14 umum, 17 layanan, 3 teknis).
- **ITIL adalah panduan, bukan standar yang diaudit.** Untuk sertifikasi organisasi, gunakan ISO/IEC 20000-1 ([[ISO-IEC 20000-1 dan pemetaan ke ITIL serta 27001]]).
- Praktis untuk tim produk; selaras Agile, DevOps, dan SRE; tidak memaksa proses berat.
- Edisi ITIL yang lebih baru dari ITIL 4 **PERLU DIVERIFIKASI** sebelum dipakai sebagai acuan kurikulum atau kontrak.

## Detail
### Tujuh prinsip panduan
1. Focus on value. 2. Start where you are. 3. Progress iteratively with feedback. 4. Collaborate and promote visibility. 5. Think and work holistically. 6. Keep it simple and practical. 7. Optimize and automate.
Prinsip ini dipakai sebagai uji keputusan: proses baru yang menambah langkah tanpa nilai melanggar prinsip 1 dan 6.

### Rantai nilai layanan
| Aktivitas | Fungsi | Contoh keluaran (contoh) |
|---|---|---|
| Plan | Arah, portofolio, arsitektur | Roadmap layanan |
| Improve | Perbaikan di semua aktivitas | Backlog perbaikan |
| Engage | Memahami kebutuhan pemangku kepentingan | Kebutuhan terprioritas, kanal komunikasi |
| Design and transition | Merancang dan memindahkan ke produksi | Desain layanan, rencana rilis |
| Obtain/build | Pengadaan dan pembangunan komponen | Komponen teruji |
| Deliver and support | Operasi dan dukungan | Layanan berjalan, insiden tertangani |

### 34 praktik (nama)
- **Manajemen umum (14)**: architecture management, continual improvement, information security management, knowledge management, measurement and reporting, organizational change management, portfolio management, project management, relationship management, risk management, service financial management, strategy management, supplier management, workforce and talent management.
- **Manajemen layanan (17)**: availability management, business analysis, capacity and performance management, change enablement, incident management, IT asset management, monitoring and event management, problem management, release management, service catalogue management, service configuration management, service continuity management, service design, service desk, service level management, service request management, service validation and testing.
- **Manajemen teknis (3)**: deployment management, infrastructure and platform management, software development and management.
Rincian praktik kunci untuk operasi bank dan PJP: [[Praktik ITIL 4 kunci untuk operasi]].

### Model perbaikan berkelanjutan
Tujuh langkah: apa visinya; di mana posisi sekarang; ke mana ingin pergi; bagaimana mencapainya; ambil tindakan; apakah sudah tercapai; bagaimana menjaga momentum. Terapannya di operasi: [[Perbaikan berkelanjutan (PDCA PIR tech debt KPI)]].

### Kenapa ITIL 4 dan batasannya
| Aspek | Penilaian |
|---|---|
| Kecocokan | Selaras dengan siklus hidup iteratif ([[Siklus hidup IT service ujung ke ujung]]), DevOps, dan SRE |
| Fleksibilitas | Praktik diadopsi bertahap sesuai risiko dan ukuran organisasi |
| Batasan | Tidak preskriptif; tidak menghasilkan sertifikat organisasi; kualitas bergantung pada interpretasi |
| Risiko | "ITIL-washing": nama praktik dipakai tetapi tanpa metrik dan kepemilikan |

### Kapan dipakai dan kapan jangan
- **Pakai** sebagai kosakata bersama dan kerangka kematangan operasi layanan (insiden, perubahan, kesinambungan).
- **Jangan** diadopsi seluruh 34 praktik sekaligus; mulai dari insiden, perubahan, konfigurasi, dan monitoring yang paling terkait risiko layanan pembayaran.
- **Jangan** menjadikan ITIL pengganti bukti audit: bila bank atau mitra meminta sertifikasi, tempuh jalur 20000-1.

Ringkasan dari pengetahuan umum, belum dicocokkan ke teks resmi berlisensi. Rujuk dokumen resmi untuk audit atau sertifikasi.

## Verifikasi (2026-11-05)
Klaim yang dikutip dicek ke sumber resmi atau sumber sekunder yang konsisten. Isi praktik umum dalam catatan ditulis dari praktik umum, bukan dikutip dari standar.
- ITIL 4 (diluncurkan Februari 2019, dimiliki PeopleCert sejak 2021) - sumber sekunder
- ISO/IEC 20000-1:2018
