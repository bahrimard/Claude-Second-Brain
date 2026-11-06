---
node_id: met-sistem-dokumentasi
node_para: resource
title: Sistem analis - rantai dokumentasi
type: method
status: aktif
source: rekomendasi
updated: 2026-10-29
summary: Rantai dokumen yang selalu disediakan: alur, TSD, kontrak API dan ERD, skenario uji, manual book dan runbook, lengkap dengan isi minimal, pembaca, keterlacakan, dan kapan diperbarui.
part_of: [Rekayasa sistem]
relates: [Sistem analis - kontrak API contract-first, Sistem analis - desain database efisien, Skenario uji - normal anomaly dan abnormal flow, Analisis kebutuhan dari bisnis ke spesifikasi, SRE dan observabilitas (SLI SLO alert postmortem)]
---
## Inti
- **Setiap perubahan sistem menghasilkan rantai dokumen yang sama**: diagram alur, TSD, kontrak API dan ERD, skenario uji, lalu manual book dan runbook.
- **Keterlacakan wajib**: ID kebutuhan -> bagian TSD -> skenario uji -> bagian manual book. Tanpa ID, dokumen tidak bisa diaudit.
- Tiap dokumen punya pembaca sasaran; tulis untuk pembaca itu, bukan untuk penulis.
- Dokumen diperbarui **dalam perubahan yang sama** dengan kode; dokumen usang lebih berbahaya daripada tidak ada.
- Diagram ditulis sebagai teks (Mermaid) agar bisa di-diff dan ditinjau.
- Template tersedia di folder _templates: flowchart-erd.md, tsd.md, api-contract.md, skenario-test.md, manual-book.md, runbook.md.

## Detail
### Rantai dan isi minimal
| Urutan | Dokumen | Pembaca | Isi minimal | Template |
|---|---|---|---|---|
| 1 | Flowchart / diagram alur | Bisnis, analis, developer | Aktor, langkah utama, percabangan, jalur gagal, batas sistem | flowchart-erd.md |
| 2 | Technical Specification Document (TSD) | Developer, arsitek, QA | Tujuan dan ruang lingkup, ID kebutuhan, arsitektur dan komponen, alur data, aturan bisnis, keputusan desain dan alasan, non-fungsional (performa, keamanan), asumsi, risiko, di luar cakupan | tsd.md |
| 3a | Kontrak API | Developer konsumen dan penyedia | Endpoint, skema, error, contoh, keamanan, versi | api-contract.md |
| 3b | ERD | Developer, DBA | Entitas, atribut kunci, relasi, kardinalitas, constraint, indeks utama | flowchart-erd.md |
| 4 | Skenario uji | QA, developer, auditor | Matriks normal, negatif, abnormal dengan ID kebutuhan | skenario-test.md |
| 5a | Manual book / panduan pengguna | Pengguna akhir, helpdesk | Tujuan fitur, langkah bertahap, pesan error dan tindakan, FAQ | manual-book.md |
| 5b | Runbook operasional | Tim operasi, on-call | Prasyarat, prosedur deploy dan rollback, health check, alarm dan tindakan, kontak eskalasi, pemulihan | runbook.md |

### Keterlacakan
| ID kebutuhan | Bagian TSD | Skenario uji | Bagian manual |
|---|---|---|---|
| REQ-012 (contoh) | TSD 4.2 | SC-012-N1, SC-012-X2 | Manual 3.1 |

- Penamaan ID tetap dan tidak dipakai ulang. Kebutuhan berasal dari analisis di Analisis kebutuhan dari bisnis ke spesifikasi.
- Pemeriksaan: tidak ada kebutuhan tanpa tes, tidak ada tes tanpa kebutuhan, tidak ada fitur tanpa manual.

### Kapan memperbarui
| Pemicu | Dokumen yang diperbarui |
|---|---|
| Aturan bisnis berubah | Diagram alur, TSD, skenario uji, manual |
| Field/endpoint berubah | Kontrak API, TSD, skenario uji |
| Skema DB berubah | ERD, TSD, skrip migrasi, runbook bila memengaruhi pemulihan |
| Insiden atau pelajaran operasi | Runbook, skenario abnormal baru |
| Tiap rilis | Cek bahwa nomor versi dan tanggal dokumen sesuai |

### Standar notasi
| Kebutuhan | Notasi |
|---|---|
| Alur sederhana, urutan antar-layanan | Mermaid (flowchart, sequence) |
| Proses bisnis lintas peran | BPMN |
| Struktur dan kelas, komponen, state | UML (class, component, state) |
| Data | ERD (Mermaid erDiagram atau notasi crow's foot) |

Satu notasi per jenis diagram dalam satu proyek; sertakan legenda bila memakai simbol khusus.

### Anti-pattern
| Anti-pattern | Akibat |
|---|---|
| TSD ditulis setelah kode selesai | Menjadi laporan, bukan desain; keputusan tak tercatat |
| Gambar diagram sebagai gambar bitmap tanpa sumber | Tidak bisa diperbarui atau ditinjau |
| Manual berisi tangkapan layar tanpa langkah teks | Cepat usang |
| Runbook tanpa langkah rollback | Insiden berkepanjangan |
| Dokumen tanpa pemilik dan tanggal | Tak jelas mana yang berlaku |

**Kapan boleh ringkas**: perubahan kecil tanpa dampak antarmuka cukup memperbarui bagian TSD terkait dan skenario uji; tidak perlu seluruh rantai baru.
