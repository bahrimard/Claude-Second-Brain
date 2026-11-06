---
node_id: met-itsm-prioritas-tiga-tingkat
node_para: resource
title: Urutan prioritas ITSM - regulasi, standar, best practice
type: method
status: aktif
source: rekomendasi
updated: 2026-10-30
summary: Urutan prioritas bawaan kit untuk ITSM: regulasi wajib dan utama, standar (ISO dan sejenis sesuai bidang) menjadi nilai tambah dan daya saing pasar, best practice (ITIL 4 dan sejenis) nice to have. Aturan memakainya.
part_of: [IT Service Management]
relates: [Pemetaan regulasi ke standar dan metode, ISO-IEC 20000-1 dan pemetaan ke ITIL serta 27001, ITIL 4 ringkasan, Praktik ITIL 4 kunci untuk operasi, ISO 27001, Regulasi Bank Indonesia untuk PJP, Regulasi PDP ITE dan PSTE, Regulasi perbankan OJK, Siklus hidup IT service ujung ke ujung]
---
## Inti
- **Tiga tingkat, urut prioritas**: (1) **regulasi** wajib dan utama; (2) **standar** seperti ISO sesuai bidang, nilai tambah dan daya saing di pasar; (3) **best practice** seperti ITIL 4, nice to have.
- **Sumber: usulan bawaan kit**, belum ADR dan belum invarian H9; jadikan ADR bila ingin dikunci.
- **Tingkat bawah tidak boleh mengorbankan tingkat atas.** Sertifikasi atau praktik ITIL tidak menggantikan kewajiban regulator.
- Konflik antar-regulasi tidak diputuskan di sini: tampilkan berdampingan, **perlu keputusan compliance atau legal** (lihat [[Pemetaan regulasi ke standar dan metode]]).
- **Tingkat 3 dipakai untuk menjalankan tingkat 1 dan 2**, bukan tujuan sendiri (mis. praktik insiden, perubahan, kesinambungan ITIL memenuhi kewajiban).
- Investasi tingkat 2 dan 3 mengikuti kebutuhan nyata (pasar, tender, kontrak SLA) dan risiko.

## Detail
### Tiga tingkat
| Tingkat | Sifat | Contoh | Nilai | Bukti |
|---|---|---|---|---|
| 1. Regulasi | **Wajib, utama**; tidak bisa ditawar, ada sanksi | Aturan BI untuk PJP, OJK untuk TI dan siber bank, UU PDP (hub: [[Regulasi Bank Indonesia untuk PJP]], [[Regulasi perbankan OJK]], [[Regulasi PDP ITE dan PSTE]]) | Izin dan hak beroperasi | Kepatuhan terdokumentasi per pasal, kutip hanya dari catatan regulasi ber-`verified` |
| 2. Standar | **Nilai tambah dan daya saing**; dipilih sesuai bidang | ISO/IEC 20000-1 untuk layanan ([[ISO-IEC 20000-1 dan pemetaan ke ITIL serta 27001]]), ISO/IEC 27001 untuk keamanan informasi ([[ISO 27001]]), standar lain di bidangnya | Kepercayaan pelanggan, syarat tender, pembeda di pasar | Sertifikat dan hasil audit |
| 3. Best practice | **Nice to have**; menaikkan kematangan | ITIL 4 ([[ITIL 4 ringkasan]], [[Praktik ITIL 4 kunci untuk operasi]]) dan praktik sejenis | Proses lebih rapi dan efisien | Tidak ada sertifikat organisasi; diukur lewat KPI proses |

### Aturan memakai
1. **Kerjakan berurutan.** Selesaikan penentuan regulasi berlaku lebih dulu ([[Pemetaan regulasi ke standar dan metode]], mulai dari penentuan regulasi berlaku), baru standar, lalu best practice.
2. **Jangan menukar tingkat**: mengejar sertifikat atau kematangan ITIL sambil kewajiban regulator belum tertutup adalah salah prioritas.
3. **Jangan mengklaim kepatuhan dari tingkat bawah.** Padanan regulasi ke ISO atau ITIL adalah analisis tematik, bukan klaim kepatuhan.
4. **Pilih standar tingkat 2 menurut bidang dan kebutuhan pasar**; ISO 20000-1 paling bernilai bila Anda penyedia layanan dengan komitmen SLA ke pihak lain.
5. **Tingkat 3 bertahap dan ringan.** Jangan menjadikannya proses berat untuk perubahan kecil (selaras [[Siklus hidup IT service ujung ke ujung]]).
6. **Bila ragu masuk tingkat berapa**, tanyakan pemilik; jangan menurunkan butir yang ada kaitan regulasi menjadi sekadar best practice.

### Urutan baca saat mengerjakan tugas ITSM
1. [[Pemetaan regulasi ke standar dan metode]] untuk regulasi yang berlaku dan implikasinya.
2. [[ISO-IEC 20000-1 dan pemetaan ke ITIL serta 27001]] dan [[ISO 27001]] bila menyasar sertifikasi atau nilai tambah pasar.
3. [[Praktik ITIL 4 kunci untuk operasi]] sebagai cara mengeksekusi.

### Belum diputuskan
- Apakah urutan tiga tingkat ini berlaku juga di bidang lain (keamanan, data, arsitektur). Sekarang hanya ditetapkan untuk ITSM; menunggu konfirmasi pemilik.
- Kriteria "nilai tambah" yang memicu tingkat 2 (tender, permintaan pelanggan, target pasar) belum ditetapkan: `TBD - perlu disepakati`.
