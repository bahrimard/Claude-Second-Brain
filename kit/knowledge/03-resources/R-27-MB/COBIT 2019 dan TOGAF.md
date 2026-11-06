---
node_id: std-cobit-togaf
node_para: resource
title: COBIT 2019 dan TOGAF
type: standard
status: aktif
source: rekomendasi
updated: 2026-10-29
summary: Ringkasan COBIT 2019 (tata kelola lawan manajemen, lima domain) dan TOGAF (fase ADM), kapan memakai tiap kerangka, kapan terlalu berat, dan peta garis besar ke ITSM serta ISO 27001.
part_of: [Tata kelola risiko data dan privasi]
relates: [ITIL 4 ringkasan, ISO 27001 2022 ringkasan ISMS, Manajemen risiko berbasis ISO 31000, Alur perancangan arsitektur ujung ke ujung, ISO-IEC 20000-1 dan pemetaan ke ITIL serta 27001]
verified: 2026-11-06
---
## Inti
- **COBIT 2019 = kerangka tata kelola dan manajemen TI perusahaan**: menjawab "apakah TI dikendalikan dan menghasilkan nilai". **TOGAF = metode arsitektur enterprise**: menjawab "bagaimana merancang dan mengarahkan perubahan arsitektur".
- COBIT membedakan **tata kelola (EDM: evaluate, direct, monitor) oleh dewan dan manajemen puncak** dari **manajemen (APO, BAI, DSS, MEA) oleh eksekutif dan operasional**.
- Domain COBIT: **EDM, APO, BAI, DSS, MEA**. Jumlah objective sekitar 40 (perlu verifikasi).
- TOGAF berpusat pada **ADM**: siklus fase dari visi sampai manajemen perubahan, dengan manajemen kebutuhan di tengah.
- Pakai bila ada **mandat audit, komite tata kelola, atau program transformasi lintas unit**. Untuk tim satu produk, cukup ambil bagian yang relevan.
- Keduanya **komplementer, bukan alternatif**: COBIT mengendalikan, TOGAF merancang.

## Detail
### COBIT 2019
| Domain | Kepanjangan | Isi garis besar |
|---|---|---|
| EDM | Evaluate, Direct and Monitor | Tata kelola: pengaturan kerangka, manfaat, risiko, sumber daya, pemangku kepentingan |
| APO | Align, Plan and Organize | Strategi, arsitektur, inovasi, anggaran, SDM, vendor, mutu, risiko, keamanan |
| BAI | Build, Acquire and Implement | Program, kebutuhan, perubahan, aset, konfigurasi, pengetahuan |
| DSS | Deliver, Service and Support | Operasi, insiden, masalah, kontinuitas, layanan keamanan |
| MEA | Monitor, Evaluate and Assess | Kinerja, pengendalian internal, kepatuhan, jaminan |

**Design factors** (sekitar sebelas, perlu verifikasi jumlah): strategi perusahaan, sasaran, profil risiko, isu TI, lanskap ancaman, tuntutan kepatuhan, peran TI, model sumber daya (alih daya atau internal), metode implementasi TI, strategi adopsi teknologi, ukuran perusahaan. Fungsinya menyesuaikan (tailor) sistem tata kelola, bukan memakai semua objective sekaligus.

### TOGAF
| Fase ADM | Hasil umum |
|---|---|
| Preliminary | Prinsip arsitektur, kapabilitas arsitektur |
| A. Architecture Vision | Visi, ruang lingkup, Statement of Architecture Work |
| B. Business Architecture | Model proses dan kapabilitas bisnis |
| C. Information Systems | Arsitektur data dan aplikasi |
| D. Technology | Arsitektur teknologi dan infrastruktur |
| E. Opportunities and Solutions | Kandidat proyek, gap |
| F. Migration Planning | Roadmap dan urutan |
| G. Implementation Governance | Pengawasan kepatuhan terhadap arsitektur |
| H. Architecture Change Management | Pengelolaan perubahan dan pembaruan |

Artefak umum: Architecture Vision, Architecture Definition Document, Architecture Requirements Specification, Roadmap, katalog, matriks, dan diagram. Penyimpanan hasil di Architecture Repository.

### Kapan dipakai
| Situasi | Pilihan |
|---|---|
| Audit tata kelola TI, kebutuhan assurance dewan | COBIT (pilih objective relevan) |
| Program transformasi lintas banyak sistem | TOGAF atau ADM yang dipangkas |
| Satu produk, tim kecil | Alur perancangan ringan di [[Alur perancangan arsitektur ujung ke ujung]] |
| Layanan operasional harian | ITSM, lihat [[ITIL 4 ringkasan]] |
| Sistem manajemen keamanan terkelola | [[ISO 27001 2022 ringkasan ISMS]] |

### Kapan terlalu berat
- Seluruh 40 objective diadopsi tanpa tailoring.
- ADM penuh untuk perubahan satu aplikasi.
- Dokumen arsitektur dibuat demi kepatuhan, tidak dipakai mengambil keputusan.
- Tidak ada pemilik yang menegakkan arsitektur (fase G kosong).

### Peta garis besar
| Kebutuhan | COBIT | ITSM | ISO 27001 |
|---|---|---|---|
| Insiden dan masalah | DSS | Praktik incident dan problem | Pengelolaan insiden keamanan |
| Risiko | EDM, APO | Manajemen risiko layanan | Asesmen dan perlakuan risiko |
| Perubahan | BAI | Change enablement | Kendali perubahan |
| Kontinuitas | DSS | Service continuity | Kontinuitas keamanan informasi |
| Kinerja dan kepatuhan | MEA | Perbaikan berkelanjutan | Audit internal, tinjauan manajemen |

Pemetaan ITSM terstruktur ada di [[ISO-IEC 20000-1 dan pemetaan ke ITIL serta 27001]]; metode risiko di [[Manajemen risiko berbasis ISO 31000]].

Ringkasan dari pengetahuan umum, belum dicocokkan ke teks resmi berlisensi. Rujuk dokumen resmi untuk audit atau sertifikasi.

## Verifikasi (2026-11-05): belum
COBIT 2019 sudah cocok. Fase ADM TOGAF baru dikonfirmasi secara umum dari sumber sekunder; nama fase dan versi resmi dari The Open Group belum dicek.
Status `verified` tetap belum sampai alasan ini tertutup.

## Verifikasi (2026-11-06)
Kriteria praktik umum: referensi resmi atau terkemuka menjelaskan topik ini sebagai praktik umum. Detail spesifik organisasi ini tidak diverifikasi dan tetap menjadi praktik internal.
- COBIT 2019 (ISACA), lima domain tata kelola dan manajemen - sumber sekunder: https://www.helpnetsecurity.com/2018/11/14/isaca-cobit-2019-framework/
- TOGAF, Architecture Development Method (The Open Group pocket guide): https://pubs.opengroup.org/pocket-guides/togaf-pocket-guide/main/chap06.html
