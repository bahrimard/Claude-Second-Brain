---
node_id: met-analisis-kebutuhan
node_para: resource
title: Analisis kebutuhan dari bisnis ke spesifikasi
type: method
status: aktif
source: rekomendasi
updated: 2026-10-29
summary: Langkah praktis dari masalah bisnis ke spesifikasi teruji: pemangku kepentingan, penggalian, klasifikasi, Given/When/Then, prioritas, keterlacakan, dan checklist kebutuhan cacat.
part_of: [Manajemen proyek dan analisis bisnis]
relates: [BABOK Guide v3 untuk Business Analyst, Quality Attribute Scenario dan utility tree, Skenario uji - normal anomaly dan abnormal flow, PMBOK untuk Project Manager, Sistem analis - rantai dokumentasi]
---
## Inti
- Urutan kerja: **tujuan dan masalah bisnis -> pemangku kepentingan -> penggalian -> klasifikasi -> acceptance criteria -> prioritas -> keterlacakan**.
- Kebutuhan yang baik **tunggal, terukur, tak ambigu, dan dapat diuji**. Satu kalimat, satu pernyataan, satu cara membuktikan.
- Lima kelas: bisnis, pemangku kepentingan, solusi fungsional, solusi non-fungsional, transisi.
- Acceptance criteria memakai format **Given/When/Then** dan menjadi dasar skenario uji.
- **Kebutuhan yang diusulkan belum disetujui sampai pemilik menyetujuinya.** Status "diusulkan" tidak boleh dibangun atau dijanjikan.
- Kebutuhan non-fungsional (kinerja, ketersediaan, keamanan) diubah menjadi Quality Attribute Scenario di [[Quality Attribute Scenario dan utility tree]] sebelum desain.
- Setiap kebutuhan terlacak dua arah: ke tujuan bisnis di atas dan ke uji di bawah.

## Detail
### Langkah
| # | Langkah | Hasil | Pemeriksaan |
|---|---|---|---|
| 1 | Rumuskan masalah dan tujuan bisnis | Pernyataan masalah, ukuran sukses (contoh: waktu proses turun dari 3 hari ke 1 hari) | Ada angka dasar dan target |
| 2 | Petakan pemangku kepentingan | Daftar pemilik, pengguna, pihak terdampak, regulator internal | Setiap kebutuhan akan punya pemilik |
| 3 | Gali kebutuhan | Catatan wawancara, workshop, observasi, dokumen proses | Dikonfirmasi tertulis ke sumber |
| 4 | Klasifikasi | Daftar kebutuhan per kelas | Tidak ada kebutuhan tanpa kelas |
| 5 | Tulis acceptance criteria | Given/When/Then per kebutuhan fungsional | Bisa diuji tanpa tafsir |
| 6 | Prioritaskan | MoSCoW atau skor nilai dan risiko | Must tidak lebih dari separuh daftar (contoh batas kerja) |
| 7 | Lacak | Matriks kebutuhan - desain - uji | Tidak ada kebutuhan yatim |
| 8 | Setujui | Persetujuan pemilik tercatat | Status berubah dari usulan ke disetujui |

### Klasifikasi
| Kelas | Contoh |
|---|---|
| Bisnis | Mengurangi tingkat gagal transaksi |
| Pemangku kepentingan | Supervisor perlu melihat antrean persetujuan harian |
| Solusi fungsional | Sistem menolak transfer melebihi limit pengguna |
| Solusi non-fungsional | Persetujuan tampil dalam waktu tertentu pada beban puncak (nilai ditetapkan dengan pemilik) |
| Transisi | Migrasi data riwayat dan pelatihan pengguna sebelum go-live |

### Format Given/When/Then (contoh)
- Given pengguna berperan maker dengan limit harian terpakai penuh
- When ia mengajukan transfer baru
- Then sistem menolak dan menampilkan alasan "limit harian terlampaui" serta mencatat percobaan di log audit

Satu skenario menguji satu perilaku. Tambahkan skenario negatif dan batas (tepat di limit, di atas limit).

### Dari non-fungsional ke Quality Attribute Scenario
Ubah kalimat samar ("sistem harus cepat") menjadi enam bagian: sumber stimulus, stimulus, artefak, lingkungan, respons, ukuran respons. Kebutuhan tanpa ukuran dikembalikan ke pemilik, bukan ditebak tim teknis.

### Kualitas kebutuhan
| Atribut | Uji cepat |
|---|---|
| Tunggal | Mengandung kata "dan" atau "serta"? Pecah |
| Terukur | Ada angka atau kondisi benar/salah? |
| Tak ambigu | Dua pembaca menafsirkan sama? |
| Dapat diuji | QA bisa menulis uji tanpa bertanya? |

### Checklist kebutuhan cacat
- Kata kabur: "cepat", "mudah", "user friendly", "secepatnya", "dll".
- Solusi menyamar sebagai kebutuhan (menyebut produk atau teknologi tanpa alasan).
- Tanpa pemilik atau tanpa tujuan bisnis.
- Bertentangan dengan kebutuhan lain atau regulasi yang berlaku.
- Tidak ada acceptance criteria atau tidak ada ukuran non-fungsional.
- Status usulan tapi sudah dikerjakan.
- Prioritas semua Must.

### Anti-pattern
- Menggali kebutuhan hanya dari satu pemangku kepentingan.
- Menulis acceptance criteria setelah kode jadi.
- Mengubah kebutuhan lewat percakapan informal tanpa catatan perubahan.

Latar teori ada di [[BABOK Guide v3 untuk Business Analyst]]; skenario uji turunannya di [[Skenario uji - normal anomaly dan abnormal flow]].
