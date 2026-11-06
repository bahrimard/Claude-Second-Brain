---
node_id: met-itsm-siklus-hidup
node_para: resource
title: Siklus hidup IT service ujung ke ujung
type: method
status: aktif
source: rekomendasi
updated: 2026-10-29
summary: Siklus iteratif dari bisnis, data, desain, sistem, operasional, maintenance, evaluasi, kembali ke bisnis, dengan keluaran, catatan rujukan, gerbang evaluasi, dan peran PM dan BA.
part_of: [IT Service Management]
relates: [ITIL 4 ringkasan, Praktik ITIL 4 kunci untuk operasi, Perbaikan berkelanjutan (PDCA PIR tech debt KPI), Alur perancangan arsitektur ujung ke ujung, Analisis kebutuhan dari bisnis ke spesifikasi]
---
## Inti
- IT service dikelola sebagai **lingkaran tertutup**: bisnis, data, desain, sistem, operasional, maintenance, evaluasi, lalu kembali ke bisnis. Bukan garis lurus sekali jalan.
- Setiap tahap punya **keluaran yang bisa diperiksa** dan **catatan rujukan** di graf; tahap tanpa keluaran terdokumentasi dianggap belum selesai.
- **Gerbang evaluasi di setiap iterasi** menentukan: lanjut, ulang, atau hentikan; keputusan dicatat, bukan lisan.
- Data diletakkan **sebelum desain** karena model dan tata kelola data membatasi arsitektur dan kontrak API.
- Operasional bukan akhir: insiden, perubahan, dan metrik **memberi masukan** ke bisnis dan desain.
- PM menjaga jadwal, risiko, dan keputusan lintas tahap; BA menjaga kebutuhan tetap tertaut ke keluaran tiap tahap.

## Detail
### Tabel tahap
| Tahap | Keluaran utama | Catatan rujukan |
|---|---|---|
| Bisnis | Strategi, kebutuhan terprioritas, kriteria sukses | [[Analisis kebutuhan dari bisnis ke spesifikasi]] |
| Data | Model data, klasifikasi, kepemilikan, aturan kualitas | [[Tata kelola data berbasis DAMA-DMBOK]] |
| Desain | Arsitektur, kontrak API, desain database | [[Alur perancangan arsitektur ujung ke ujung]], [[Sistem analis - kontrak API contract-first]], [[Sistem analis - desain database efisien]] |
| Sistem | Kode teruji, pipeline, rilis terkendali | [[Strategi pengujian - piramida dan teknik desain tes]], [[CI-CD dan manajemen rilis]] |
| Operasional | SLO, penanganan insiden, perubahan, kesinambungan | [[SRE dan observabilitas (SLI SLO alert postmortem)]], [[BCP dan DR (BIA RTO-RPO strategi latihan)]], [[Praktik ITIL 4 kunci untuk operasi]] |
| Maintenance | Patch, pelunasan tech debt, perencanaan kapasitas | [[Kapasitas dan biaya operasi (capacity planning FinOps)]] |
| Evaluasi | Review, audit, KPI, backlog perbaikan | [[Perbaikan berkelanjutan (PDCA PIR tech debt KPI)]], [[ISO 27001 2022 ringkasan ISMS]] |

### Gerbang evaluasi tiap iterasi
| Pertanyaan gerbang | Bukti | Keputusan |
|---|---|---|
| Apakah kebutuhan bisnis masih berlaku dan nilai tercapai? | KPI bisnis, umpan balik pemangku kepentingan | Lanjut, ubah prioritas, atau hentikan |
| Apakah SLO terpenuhi dan insiden terkendali? | Laporan SLO, tren insiden | Perbaiki operasi sebelum fitur baru |
| Apakah risiko dan kontrol keamanan masih memadai? | Register risiko, hasil audit atau uji | Tambah kontrol, terima risiko dengan persetujuan |
| Apakah tech debt dan kapasitas aman untuk iterasi berikutnya? | Backlog debt, prakiraan kapasitas | Alokasikan kapasitas perbaikan |
| Apakah data dan kontrak tetap konsisten? | Hasil uji kontrak, kualitas data | Revisi model atau kontrak dengan versi |

Kriteria gerbang harus **ditetapkan di awal iterasi** dan angkanya berupa contoh sampai disepakati (contoh: kegagalan perubahan di bawah ambang yang disetujui).

### Peran PM dan BA per tahap
| Tahap | PM | BA |
|---|---|---|
| Bisnis | Piagam, pemangku kepentingan, anggaran | Elisitasi, prioritas, kriteria penerimaan |
| Data | Kepemilikan dan jadwal | Kamus data, aturan bisnis |
| Desain | Pengelolaan risiko desain dan keputusan | Memastikan desain menjawab kebutuhan |
| Sistem | Jadwal, dependensi, kesiapan rilis | Uji penerimaan pengguna, perubahan kebutuhan |
| Operasional | Eskalasi, komunikasi insiden besar | Analisis dampak bisnis insiden |
| Maintenance | Prioritas dan anggaran | Permintaan perubahan |
| Evaluasi | Laporan, keputusan gerbang | Analisis nilai, rekomendasi |

### Kapan dipakai dan kapan jangan
- **Pakai** sebagai peta bersama tim produk, operasi, dan kepatuhan agar tidak ada tahap yang tertinggal (sering: data dan maintenance).
- **Jangan** diubah menjadi proses berat untuk perubahan kecil; skala gerbang dengan risiko (perubahan kecil cukup gerbang ringan).
- **Anti-pattern**: operasi terpisah dari desain sehingga insiden tidak kembali sebagai perbaikan; evaluasi hanya berupa laporan tanpa keputusan; tech debt tidak pernah dijadwalkan.
- **Trade-off**: gerbang ketat menambah waktu tetapi menurunkan insiden dan kerja ulang; sesuaikan dengan kritikalitas layanan pembayaran.
- Rujukan praktik layanan: [[ITIL 4 ringkasan]] dan [[Praktik ITIL 4 kunci untuk operasi]].
