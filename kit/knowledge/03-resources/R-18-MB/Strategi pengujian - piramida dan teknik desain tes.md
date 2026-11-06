---
node_id: met-testing-strategi
node_para: resource
title: Strategi pengujian - piramida dan teknik desain tes
type: method
status: aktif
source: rekomendasi
updated: 2026-10-29
summary: Strategi tes berlapis: piramida, unit test yang baik, integration, contract, end-to-end, non-fungsional, teknik desain tes, cakupan bermakna, dan data uji tanpa PII asli.
part_of: [Rekayasa sistem]
relates: [Skenario uji - normal anomaly dan abnormal flow, Programmer ahli - standar kode lintas bahasa, Secure SDLC - keamanan dalam siklus pengembangan, CI-CD dan manajemen rilis]
---
## Inti
- **Piramida tes**: banyak unit test cepat, lebih sedikit integration, sedikit end-to-end. Terbalik (banyak E2E) berarti lambat, rapuh, dan mahal.
- **Unit test yang baik: pola AAA, terisolasi, deterministik, cepat, tanpa ketergantungan eksternal, mock secukupnya.**
- Contract test menjaga kesepakatan antar-layanan tanpa menjalankan seluruh sistem.
- Tes non-fungsional (performa, keamanan, ketahanan) direncanakan sejak awal, bukan menjelang rilis.
- **Cakupan diukur dari risiko dan skenario, bukan sekadar persen baris.**
- **Data uji tidak boleh berisi PII asli**; gunakan data sintetis atau yang sudah dianonimkan.
- Skenario normal, negatif, dan abnormal diturunkan sistematis (lihat Skenario uji - normal anomaly dan abnormal flow).

## Detail
### Lapisan tes
| Lapisan | Menguji | Kecepatan | Ketergantungan | Kapan dijalankan |
|---|---|---|---|---|
| Unit | Satu fungsi/kelas, logika bisnis | Milidetik | Tidak ada (I/O diganti stub) | Setiap commit |
| Integration | Komponen dengan DB, antrean, atau layanan nyata (lokal/container) | Detik | Infrastruktur uji | Setiap PR |
| Contract | Kesesuaian penyedia dan konsumen dengan kontrak | Detik | Berkas kontrak | Setiap PR |
| End-to-end | Alur pengguna lintas sistem | Menit | Lingkungan lengkap | Per rilis, subset kritis |
| Non-fungsional | Performa, keamanan, ketahanan | Menit sampai jam | Lingkungan menyerupai produksi | Terjadwal dan sebelum rilis |

### Unit test yang baik
| Sifat | Praktik | Anti-pattern |
|---|---|---|
| AAA | Arrange, Act, Assert terpisah jelas; satu perilaku per tes | Tes panjang dengan banyak asersi tak terkait |
| Terisolasi | Tiap tes mandiri, urutan bebas | Tes bergantung hasil tes lain |
| Deterministik | Waktu, acak, dan urutan dikendalikan | Bergantung jam sistem, tes kadang gagal (flaky) |
| Cepat | Seluruh suite unit dalam hitungan detik sampai menit | I/O nyata di unit test |
| Tanpa eksternal | Jaringan, DB, dan file diganti | Memanggil layanan pihak ketiga sungguhan |
| Mock secukupnya | Mock hanya batas sistem; jangan memock logika sendiri | Tes memverifikasi implementasi (urutan panggilan), bukan hasil |
| Nama bermakna | Menyebut kondisi dan hasil | test1, test2 |

### Tes non-fungsional
| Jenis | Tujuan | Ukuran contoh |
|---|---|---|
| Performa (load) | Beban normal dan puncak terpenuhi | Latensi persentil 95 dan TPS sesuai target kebutuhan |
| Stress dan soak | Titik patah dan kebocoran sumber daya | Berjalan berjam-jam, memori stabil |
| Keamanan | Kerentanan dan akses tak sah | Lihat Secure SDLC - keamanan dalam siklus pengembangan |
| Ketahanan (resilience) | Perilaku saat dependensi gagal | Matikan DB/antrean, sistem degradasi terkendali |

### Teknik desain tes
| Teknik | Pakai bila | Contoh |
|---|---|---|
| Equivalence partitioning | Input punya kelas nilai yang berperilaku sama | Nominal valid, nol, negatif: satu wakil per kelas |
| Boundary value | Ada batas rentang | Limit transfer: batas bawah, tepat batas, di atas batas |
| Decision table | Kombinasi kondisi menentukan hasil | Status akun x saldo x limit harian |
| State transition | Objek punya siklus status | Pesanan: dibuat, dibayar, dibatalkan, dikembalikan |
| Pairwise | Banyak parameter, kombinasi penuh terlalu banyak | Peramban x OS x peran pengguna |

### Cakupan yang bermakna
| Ukuran | Fungsi | Batasan |
|---|---|---|
| Cakupan baris/cabang | Menemukan kode tak tersentuh | Persen tinggi tidak membuktikan asersi bermutu |
| Cakupan kebutuhan | Setiap kebutuhan punya tes | Tidak menjamin kedalaman |
| Cakupan skenario | Normal, negatif, abnormal per kebutuhan | Butuh disiplin analisis |
| Mutation testing (bila tersedia) | Menguji kualitas asersi | Mahal; pakai pada modul kritis |

Aturan praktis: modul keuangan dan keamanan dituntut cakupan cabang dan skenario tinggi (target ditetapkan tim, contoh 85 persen ke atas), tetapi gerbang utamanya adalah semua kebutuhan dan abnormal flow kritis punya tes.

### Data uji
- Data sintetis dibangkitkan dengan seed tetap agar dapat diulang.
- Bila memakai salinan produksi: anonimkan atau masking dulu; akses dibatasi sama ketatnya.
- Nomor kartu, rekening, dan identitas dalam tes memakai nilai uji resmi atau rekaan, bukan milik nasabah.
- Bersihkan data uji setelah tes atau jalankan di lingkungan sekali pakai.

### Kapan jangan
Jangan menulis E2E untuk logika yang bisa diuji di unit; jangan mengejar 100 persen cakupan pada kode generik tanpa risiko; jangan menonaktifkan tes flaky tanpa ticket perbaikan.
