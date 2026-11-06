---
node_id: met-operasi-cicd-release
node_para: resource
title: CI/CD dan manajemen rilis
type: method
status: aktif
source: rekomendasi
updated: 2026-10-29
summary: Pipeline CI/CD, strategi cabang, IaC, strategi rilis dan rollback, migrasi database expand/contract, kesetaraan lingkungan, pemisahan tugas produksi, catatan rilis, dan kaitan dengan change enablement.
part_of: [Operasi dan perbaikan berkelanjutan]
relates: [Praktik ITIL 4 kunci untuk operasi, Secure SDLC - keamanan dalam siklus pengembangan, Strategi pengujian - piramida dan teknik desain tes, Sistem analis - desain database efisien, SRE dan observabilitas (SLI SLO alert postmortem)]
---
## Inti
- **Satu artefak, dibangun sekali, dipromosikan lintas lingkungan.** Jangan membangun ulang per lingkungan; yang berbeda hanya konfigurasi.
- **Rilis (release) dan deploy dipisahkan**: kode boleh sudah di produksi tetapi dimatikan lewat feature flag.
- Strategi rilis dipilih dari risiko dan kemampuan rollback: rolling untuk risiko rendah, blue-green untuk pindah cepat, canary untuk perubahan berisiko.
- **Rollback harus dirancang dan diuji sebelum rilis**, bukan dipikirkan saat insiden. Perubahan skema database adalah penghalang rollback utama.
- **Migrasi database aman memakai expand/contract**: tambah dulu, pindah, hapus belakangan, dalam rilis terpisah.
- **Pembuat perubahan tidak menyetujui sendiri perubahan produksi** (pemisahan tugas); persetujuan dan jejaknya dicatat otomatis oleh pipeline.
- Gerbang keamanan dan kualitas otomatis di pipeline; pipeline gagal berarti tidak rilis.

## Detail
### Pipeline
| Tahap | Isi | Gerbang (kriteria) |
|---|---|---|
| Commit/build | Kompilasi, unit test, lint | Semua lulus, build dapat diulang |
| Analisis | SAST, pemindaian dependensi dan secret, lisensi | Tanpa temuan tinggi atau kritis |
| Artefak | Image atau paket bertanda tangan, SBOM, versi tak berubah | Tersimpan di registry internal |
| Uji integrasi | Integrasi, kontrak API, uji keamanan dinamis | Lulus di lingkungan uji |
| Staging | Uji regresi, kinerja ringan, smoke test | Persetujuan sesuai risiko |
| Produksi | Rilis bertahap, smoke test, pemantauan | Metrik sehat selama jendela pengamatan |

Detail gerbang keamanan: [[Secure SDLC - keamanan dalam siklus pengembangan]]. Strategi uji: [[Strategi pengujian - piramida dan teknik desain tes]]. Dependensi mengikuti aturan proyek (versi dipin, instalasi terkunci).

### Strategi cabang
| Pendekatan | Cocok bila | Hindari bila |
|---|---|---|
| Trunk-based (cabang pendek, feature flag) | Tim matang, uji otomatis kuat, rilis sering | Uji manual dominan, tim baru |
| Release branch | Beberapa versi produksi didukung, rilis terjadwal, sertifikasi per versi | Hanya satu versi produksi dan butuh kecepatan |
| Gitflow penuh | Produk berversi dengan siklus panjang (jarang cocok untuk layanan web) | Layanan yang di-deploy kontinu |

Aturan umum: cabang hidup tidak lebih dari beberapa hari (contoh), pull request wajib ditinjau, cabang utama terlindungi.

### Infrastructure as code
Semua infrastruktur didefinisikan dalam kode, disimpan di repositori, ditinjau, diuji (plan atau dry-run), diterapkan lewat pipeline. Larang perubahan manual di produksi; deteksi drift berkala. State dan secret disimpan aman (H11 proyek: nilai tidak ditulis di catatan). Modul dipakai ulang antar lingkungan.

### Strategi rilis
| Strategi | Cara | Rollback | Biaya/risiko |
|---|---|---|---|
| Rolling | Ganti instance bertahap | Rolling balik, lambat | Murah; dua versi hidup bersamaan |
| Blue-green | Dua lingkungan, alihkan trafik | Alihkan balik, cepat | Kapasitas ganda sementara |
| Canary | Sebagian kecil trafik ke versi baru (contoh 1, 5, 25, 100 persen) | Hentikan dan tarik | Butuh observabilitas baik |
| Feature flag | Fitur dimatikan atau dinyalakan tanpa deploy | Matikan flag | Utang flag; bersihkan yang usang |

Canary otomatis berhenti bila SLI memburuk ([[SRE dan observabilitas (SLI SLO alert postmortem)]]). Untuk transaksi keuangan, hindari perubahan saat jam puncak dan akhir bulan atau periode beku (change freeze, contoh).

### Migrasi database: expand/contract
1. **Expand**: tambah kolom atau tabel baru yang kompatibel mundur; kode lama tetap jalan.
2. **Migrate**: tulis ke keduanya (dual write), isi data lama secara bertahap.
3. **Switch**: baca dari struktur baru; versi lama kode sudah tidak aktif.
4. **Contract**: hapus struktur lama pada rilis berikutnya.

Aturan: setiap rilis kompatibel dengan skema sebelumnya dan sesudahnya; migrasi besar dipecah dan dapat diulang; ada backup dan uji pada salinan data produksi yang dianonimkan. Anti-pattern: rename kolom langsung, migrasi destruktif bersamaan dengan rilis kode. Rancangan: [[Sistem analis - desain database efisien]].

### Kesetaraan lingkungan
Dev, uji, staging, dan produksi memakai definisi sama (IaC, versi OS, runtime, topologi), berbeda pada skala dan data. Data uji dianonimkan atau sintetis; data produksi nyata tidak dipakai di lingkungan rendah. Jurang konfigurasi adalah sumber utama "jalan di staging, gagal di produksi".

### Pemisahan tugas dan persetujuan
- Pengembang tidak punya akses tulis langsung ke produksi; deploy lewat pipeline dengan identitas layanan.
- Persetujuan produksi oleh pihak berbeda dari penulis kode (peninjau, pemilik layanan, atau change authority menurut risiko).
- Perubahan darurat: jalur cepat, tetap tercatat dan ditinjau setelah kejadian.
- Log pipeline dan persetujuan disimpan sebagai bukti audit.

### Catatan rilis dan change enablement
Catatan rilis: versi, tanggal, perubahan bagi pengguna, perubahan skema, risiko, langkah rollback, pemilik, tautan tiket. Perubahan terklasifikasi (standar, normal, darurat) dengan jalur persetujuan sesuai risiko, selaras praktik change enablement di [[Praktik ITIL 4 kunci untuk operasi]]. Perubahan standar berisiko rendah yang terotomasi sebaiknya pra-disetujui agar tidak menjadi hambatan.

### Kapan jangan
Jangan menerapkan canary tanpa metrik yang dapat dipercaya; jangan blue-green bila database tidak bisa dibagi dua versi; jangan memaksa trunk-based tanpa uji otomatis.
