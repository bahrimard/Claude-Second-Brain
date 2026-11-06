---
node_id: met-uiux-proses-riset
node_para: resource
title: UX - proses, riset pengguna, dan tes kegunaan
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-05
summary: Proses UX dari memahami pengguna sampai validasi: konteks dan tujuan, persona dan JTBD secukupnya, user flow, arsitektur informasi, heuristik kegunaan, tes dengan lima pengguna, dan metrik tugas.
part_of: [Frontend dan UI-UX]
relates: [Analisis kebutuhan dari bisnis ke spesifikasi, UI - desain visual design token dan design system, UX - pola interaksi form state dan microcopy, Aksesibilitas - WCAG 2.2 untuk desain dan kode, Sistem analis - rantai dokumentasi, Skenario uji - normal anomaly dan abnormal flow]
---
## Inti
- **Mulai dari tugas pengguna, bukan layar.** Rumuskan siapa, ingin menyelesaikan apa, dalam konteks apa, dan tanda berhasilnya. Layar adalah jawaban, bukan pertanyaan.
- **Asumsi diberi label.** Tanpa riset, tulis persona atau kebutuhan sebagai asumsi dan rencanakan validasinya; jangan disajikan sebagai fakta (H5).
- **Alur sebelum tampilan**: gambar user flow, titik keputusan, dan jalur gagal dulu ([[Sistem analis - rantai dokumentasi]]).
- **Uji lebih awal dengan yang murah**: prototipe kasar dan beberapa pengguna nyata menemukan sebagian besar masalah besar sebelum kode ditulis.
- **Terukur**: tentukan metrik tugas (keberhasilan, waktu, jumlah salah, kepuasan) sebelum rilis.
- **Heuristik bukan pengganti pengguna.** Review pakar menemukan pelanggaran umum; hanya pengguna yang menunjukkan apa yang membingungkan mereka.

## Detail
### Alur proses
| Tahap | Keluaran | Cara |
|---|---|---|
| Pahami | Tujuan pengguna, konteks, batasan bisnis dan regulasi | Wawancara, observasi, data pemakaian, tiket dukungan, [[Analisis kebutuhan dari bisnis ke spesifikasi]] |
| Definisi | Masalah yang disepakati, persona ringan, skenario, kriteria sukses | Job story: "Ketika (situasi), saya ingin (tujuan), agar (hasil)" |
| Struktur | User flow, arsitektur informasi, peta navigasi | Card sorting untuk pengelompokan, tree testing untuk uji penamaan menu |
| Rancang | Wireframe lalu prototipe interaktif | Fidelitas rendah dulu; fidelitas tinggi setelah alur disetujui |
| Validasi | Temuan kegunaan berperingkat | Tes kegunaan dengan tugas nyata, sekitar 5 pengguna per putaran (kelompok pengguna yang sebanding; 3 sampai 4 per kelompok bila ada beberapa kelompok berbeda) menurut model Nielsen menemukan sekitar 85 persen masalah, jadi beberapa putaran kecil lebih baik daripada satu putaran besar |
| Bangun dan ukur | Metrik tugas, galat, umpan balik | Instrumentasi, analitik tanpa PII, survei singkat di konteks |

### Sepuluh heuristik kegunaan (ringkas, gaya Nielsen)
| Heuristik | Arti praktis |
|---|---|
| Status sistem terlihat | Beri tahu apa yang sedang terjadi: memuat, tersimpan, terkirim |
| Cocok dengan dunia nyata | Bahasa pengguna, bukan istilah internal |
| Kontrol dan kebebasan | Batalkan, kembali, keluar darurat |
| Konsistensi dan standar | Hal yang sama tampil dan bekerja sama; ikuti konvensi platform |
| Pencegahan error | Cegah sebelum menegur: batasan input, konfirmasi aksi berisiko |
| Kenali, bukan ingat | Tampilkan pilihan dan konteks, jangan menuntut hafalan |
| Fleksibel dan efisien | Jalan pintas untuk ahli, jalur jelas untuk pemula |
| Estetik dan minimalis | Hanya informasi yang relevan untuk tugas saat itu |
| Bantu kenali dan pulih dari error | Pesan bahasa jelas, sebut masalah dan solusi |
| Bantuan dan dokumentasi | Bantuan kontekstual yang singkat dan mudah dicari |

### Tes kegunaan: protokol singkat
1. Tentukan 3 sampai 5 tugas nyata dan kriteria berhasil tiap tugas.
2. Rekrut pengguna yang mewakili sasaran, bukan rekan satu tim.
3. Minta pengguna berpikir keras; fasilitator tidak membantu dan tidak membela desain.
4. Catat: berhasil atau tidak, waktu, titik bingung, kutipan langsung.
5. Beri peringkat temuan (blocker, mayor, minor), kelompokkan, lalu usulkan perbaikan.
6. Ulangi setelah perbaikan; bandingkan metrik yang sama.
7. Data peserta dilindungi: izin, anonimisasi, tanpa PII di materi bersama ([[Privacy by design RoPA dan DPIA]] bila menyangkut data pribadi).

### Metrik yang berguna
| Metrik | Arti |
|---|---|
| Keberhasilan tugas | Persentase pengguna yang menyelesaikan tugas |
| Waktu pada tugas | Seberapa lama, dibanding baseline |
| Tingkat galat | Salah klik, validasi gagal, kembali berulang |
| Pengabaian | Di langkah mana orang berhenti (funnel) |
| Kepuasan | Skala sederhana sesudah tugas, SUS untuk ukuran keseluruhan |

**Kapan jangan**: jangan memutuskan desain dari pendapat orang terkuat di ruang rapat; jangan menjalankan riset panjang bila keputusan bisa dibalik murah. Catat hasil riset sebagai capture ber-`source` jujur, lalu proses lewat review mingguan.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| Sepuluh heuristik Nielsen: daftar dan urutan nama | cocok | https://www.nngroup.com/articles/ten-usability-heuristics/ |
| 5 pengguna menemukan mayoritas masalah | dikoreksi (sekitar 85 persen per putaran; 3 sampai 4 per kelompok bila ada banyak kelompok) | https://www.nngroup.com/articles/why-you-only-need-to-test-with-5-users/ |
| Card sorting, tree testing, SUS, job story | tak terverifikasi (praktik umum) | - |

## Verifikasi (2026-11-05)
Klaim yang dikutip dicek ke dokumentasi resmi atau sumber sekunder yang konsisten. Isi praktik umum dalam catatan ditulis dari praktik umum, bukan dikutip dari standar.
- WCAG 2.2 (W3C Recommendation 5 Oktober 2023): https://www.w3.org/TR/2023/REC-WCAG22-20231005/
