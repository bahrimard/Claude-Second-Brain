---
node_id: met-privasi-dpia
node_para: resource
title: Privacy by design, RoPA, dan DPIA
type: method
status: aktif
source: rekomendasi
updated: 2026-11-04
summary: Metode privasi praktis: privacy by design dan default, prinsip pemrosesan, inventaris pemrosesan (RoPA), kapan dan bagaimana DPIA, serta peran ISO/IEC 27701; ketentuan regulasi dipetakan terpisah.
part_of: [Tata kelola risiko data dan privasi]
relates: [Tata kelola data berbasis DAMA-DMBOK, Manajemen risiko berbasis ISO 31000, ISO 27001 2022 ringkasan ISMS, Secure SDLC - keamanan dalam siklus pengembangan, Keluarga standar ISO dan PCI DSS terkait]
---
## Inti
- **Privacy by design**: privasi persyaratan sejak desain. **Privacy by default**: pengaturan awal paling protektif, pengguna tidak perlu memilih.
- Prinsip pemrosesan: **dasar yang sah, pembatasan tujuan, minimisasi, akurasi, pembatasan penyimpanan, keamanan, akuntabilitas, transparansi**.
- **RoPA** (inventaris pemrosesan): tanpa inventaris, DPIA dan permintaan hak subjek data tidak bisa dijalankan.
- **DPIA** wajib dipertimbangkan bila berisiko tinggi: skala besar, data sensitif, profiling, pemantauan sistematis, teknologi baru. Dimiliki pemilik proses bisnis, dibantu fungsi pelindungan data dan keamanan.
- **ISO/IEC 27701** adalah standar sistem manajemen privasi; edisi 2025 (14 Oktober 2025) berdiri sendiri, tidak lagi ekstensi 27001 (sumber sekunder DNV, 2026-11-04).
- Ketentuan UU PDP **dipetakan terpisah**; catatan ini hanya menyebut "regulasi yang berlaku".

## Detail
### Privacy by design: praktik
| Praktik | Contoh penerapan |
|---|---|
| Minimisasi | Kumpulkan hanya field yang dipakai; hapus field "jaga-jaga" |
| Pembatasan tujuan | Tujuan tercatat per field; pemakaian baru butuh kajian |
| Default protektif | Berbagi data opsional mati secara default |
| Pseudonimisasi | Pisahkan identitas dari data analitik |
| Retensi | Masa simpan per kelas, penghapusan otomatis terjadwal |
| Keamanan | Enkripsi, kontrol akses, log akses data pribadi |
| Transparansi | Pemberitahuan privasi yang bisa dipahami |

### RoPA: langkah praktis
1. Daftar proses bisnis yang memakai data pribadi (onboarding, pembayaran, layanan pelanggan, pemasaran).
2. Per proses catat: tujuan, kategori data, kategori subjek, sumber, penerima internal dan eksternal, lokasi penyimpanan, transfer lintas negara, masa retensi, kontrol keamanan, pemilik.
3. Tandai pemroses pihak ketiga dan pastikan ada perjanjian pemrosesan.
4. Tinjau berkala (contoh: tahunan) dan saat ada produk atau vendor baru.

### DPIA: kapan perlu
| Pemicu | Perlu DPIA? |
|---|---|
| Fitur baru memproses data sensitif skala besar | Ya |
| Profiling atau keputusan otomatis berdampak pada individu | Ya |
| Pemantauan sistematis (mis. pelacakan perilaku) | Ya |
| Migrasi ke penyedia cloud baru dengan data pribadi | Ya |
| Perubahan UI tanpa perubahan pemrosesan data | Tidak, catat alasannya |

### DPIA: langkah dan isi
| Langkah | Isi |
|---|---|
| 1. Deskripsi | Pemrosesan, tujuan, data, aliran, pihak terlibat (dari RoPA) |
| 2. Kebutuhan dan proporsionalitas | Dasar sah, mengapa data ini perlu, alternatif lebih ringan |
| 3. Penilaian risiko ke individu | Kemungkinan x dampak ke subjek data (skala di [[Manajemen risiko berbasis ISO 31000]]) |
| 4. Mitigasi | Kontrol desain, teknis, organisasi |
| 5. Risiko residual | Disetujui pemilik proses; bila tinggi, konsultasikan ke fungsi pelindungan data atau pihak berwenang sesuai regulasi yang berlaku |
| 6. Tinjau | Jadwal tinjau ulang dan pemicu perubahan |

Pemilik: pemilik proses bisnis (akuntabel), fungsi pelindungan data (menasihati), keamanan informasi (kontrol teknis), arsitek (desain).

### Peran ISO/IEC 27701
Persyaratan dan panduan sistem manajemen informasi privasi (PIMS) untuk pengendali dan pemroses data. Edisi 2019 adalah perluasan 27001/27002; edisi 2025 berdiri sendiri (dirilis 14 Okt 2025, sumber sekunder DNV), disusun dari elemen 27701:2019 dan 27001:2022 serta 27002:2022 sehingga masih mudah dipadukan. Berguna sebagai kerangka bukti bagi audit dan pelanggan korporat; tidak otomatis memenuhi regulasi nasional (perlu verifikasi pemetaan). Lihat juga [[Keluarga standar ISO dan PCI DSS terkait]].

### Integrasi ke siklus pengembangan
Pemicu DPIA ditaruh di gerbang desain pada [[Secure SDLC - keamanan dalam siklus pengembangan]]. Klasifikasi dan retensi data memakai [[Tata kelola data berbasis DAMA-DMBOK]].

### Anti-pattern
- DPIA dibuat setelah rilis sebagai formalitas.
- RoPA hanya daftar sistem, tanpa tujuan dan retensi.
- Persetujuan pengguna dipakai sebagai satu-satunya dasar untuk segala hal.
- Data produksi dipakai untuk pengujian tanpa masking.
- Vendor memroses data tanpa perjanjian pemrosesan.
