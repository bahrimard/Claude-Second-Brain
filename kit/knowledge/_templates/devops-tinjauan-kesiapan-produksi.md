# Tinjauan Kesiapan Produksi: {nama-layanan}

<!-- Daftar tinjauan sebelum layanan baru atau perubahan besar masuk produksi (production readiness review). Diisi tim pemilik bersama peninjau dari platform, keamanan, dan operasi. Template ini bukan catatan graf. Isi dengan bukti (tautan ke dasbor, repositori, hasil uji, tiket), bukan hanya centang. Item yang tidak berlaku ditulis "tidak berlaku" beserta alasan, bukan dihapus. Jangan menulis secret, kredensial, PII, atau alamat nyata; sebut nama variabel atau nama penyimpanan rahasia saja. Panduan metode ada di DevOps cloud container dan IaC. -->

- Tanggal tinjauan: {YYYY-MM-DD}
- Versi layanan atau rilis yang ditinjau: {x.y}
- Jenis tinjauan: {layanan baru / perubahan besar / migrasi / tinjauan berkala}
- Peninjau: {nama dan peran}
- Status akhir: {siap / siap bersyarat / belum siap}

Cara mengisi kolom Status: **Ya** (ada dan terbukti), **Sebagian** (ada, belum terbukti atau belum lengkap; tulis tindak lanjut), **Tidak** (belum ada), **N/A** (tidak berlaku; tulis alasan).

## 1. Kepemilikan
| Item | Status | Bukti atau keterangan |
|---|---|---|
| Pemilik layanan dan cadangannya tercatat | {Ya/Sebagian/Tidak} | {nama, kanal} |
| Tim on-call dan jadwal rotasi ada | | {tautan jadwal} |
| Tingkat kritis (tier) layanan ditetapkan | | {tier dan dasar, mis. hasil BIA} |
| Pemilik bisnis dan pemilik risiko tercatat | | {nama} |
| Daftar kontak eskalasi dan vendor terkini | | {lokasi} |

## 2. Arsitektur
| Item | Status | Bukti atau keterangan |
|---|---|---|
| Diagram arsitektur dan alur data terkini | | {tautan} |
| Titik gagal tunggal (SPOF) diidentifikasi dan diterima atau dimitigasi | | {daftar} |
| Layanan stateless; state di penyimpanan yang dirancang untuk itu | | {catatan} |
| Operasi aman diulang (idempoten), timeout dan retry dengan batas | | {catatan} |
| Keputusan arsitektur utama tercatat (ADR) | | {tautan; ingat ADR usulan bukan keputusan sampai disetujui pemilik} |
| Infrastruktur didefinisikan sebagai kode dan dapat dibangun ulang | | {repositori IaC} |

## 3. Kapasitas dan kinerja
| Item | Status | Bukti atau keterangan |
|---|---|---|
| Baseline beban dan proyeksi pertumbuhan | | {angka dan sumber} |
| Uji beban dan uji tahan (soak) dijalankan | | {tanggal, hasil, tautan} |
| Headroom dan batas kuota (akun, wilayah, layanan terkelola) diperiksa | | {kuota dan batas} |
| Penskalaan (otomatis atau manual) diuji | | {cara, batas atas} |
| Estimasi biaya dan pemilik anggaran | | {perkiraan, pemilik} |

## 4. Observabilitas dan SLO
| Item | Status | Bukti atau keterangan |
|---|---|---|
| SLI dan SLO ditetapkan dan disetujui pemilik | | {SLI, target, jendela} |
| Metrik, log terstruktur, dan trace aktif; id korelasi diteruskan | | {tautan dasbor} |
| Log bebas PII, secret, dan nomor kartu atau rekening penuh (diuji) | | {hasil pemindaian} |
| Peringatan berbasis SLO atau gejala; tiap peringatan punya pemilik dan runbook | | {daftar} |
| Peringatan sinyal diam (heartbeat) untuk job dan antrean | | {daftar} |
| Dasbor ringkasan dan diagnosis ada; rilis ditandai di grafik | | {tautan} |
| Kardinalitas metrik dan volume log ditinjau; retensi ditetapkan | | {catatan} |
| Peringatan pernah diuji (benar-benar berbunyi dan sampai ke on-call) | | {tanggal} |

## 5. Keamanan dan akses
| Item | Status | Bukti atau keterangan |
|---|---|---|
| Gerbang keamanan empat domain (sistem, data, komunikasi, akses dan jaringan) terjawab | | {tautan; domain terbuka dicatat di bagian 12} |
| Identitas beban kerja memakai peran dengan hak minimal; tanpa kunci jangka panjang | | {daftar peran} |
| Akses manusia ke produksi lewat federasi, MFA, dan akses berbatas waktu | | {catatan} |
| Rahasia di brankas; tidak ada rahasia di kode, image, IaC, atau log | | {nama penyimpanan} |
| Enkripsi in-transit dan at-rest; pengelolaan kunci jelas | | {catatan} |
| Segmentasi jaringan dan egress dibatasi | | {catatan} |
| Log audit kontrol plane dan akses data aktif dan retensinya sesuai kebijakan | | {catatan} |
| Dependensi dipin, dipindai, dan punya SBOM; image dipin ke digest | | {hasil pemindaian} |
| Artefak ditandatangani dan diverifikasi di gerbang deploy (bila berlaku) | | {catatan} |
| Temuan kerentanan terbuka punya pemilik, tenggat, dan pengecualian tertulis | | {daftar} |
| Uji keamanan (SAST, SCA, DAST, uji otorisasi) lolos | | {tautan hasil} |

## 6. Data dan backup
| Item | Status | Bukti atau keterangan |
|---|---|---|
| Klasifikasi data dan pemilik data tercatat | | {klasifikasi} |
| Backup berjalan sesuai RPO; salinan lintas akun atau wilayah dan immutable bila diperlukan | | {jadwal, lokasi (nama)} |
| Uji restore terakhir berhasil dan waktunya dibandingkan dengan RTO | | {tanggal, durasi} |
| Perubahan skema memakai pola yang dapat dimundurkan (mis. expand lalu contract) | | {catatan} |
| Gerbang perubahan database produksi terjawab (bila ada perubahan skema atau data) | | {tautan} |
| Retensi dan penghapusan data sesuai kebijakan | | {catatan} |

## 7. Keandalan dan DR
| Item | Status | Bukti atau keterangan |
|---|---|---|
| RTO dan RPO layanan ditetapkan dari BIA | | {RTO, RPO} |
| Tingkat strategi DR dipilih dan dibenarkan (backup-restore / pilot light / warm standby / active-active) | | {pilihan dan alasan} |
| Sebaran multi-AZ; kapasitas tetap cukup saat satu zona hilang | | {catatan} |
| Kuota di wilayah cadangan cukup untuk kapasitas penuh | | {catatan} |
| Ketergantungan bersama dipetakan (DNS, identitas, registri, pipeline, pemantauan, mitra) dan diuji tanpa mereka | | {daftar} |
| Uji failover atau game day terakhir; hasil terukur terhadap RTO dan RPO | | {tanggal, hasil} |
| Skenario kegagalan mitra eksternal dan mode degradasi didefinisikan | | {catatan} |
| Uji kerusakan terkendali (chaos) dijalankan atau alasan belum | | {catatan} |

## 8. Rilis dan rollback
| Item | Status | Bukti atau keterangan |
|---|---|---|
| Pipeline CI/CD: build berulang, pengujian otomatis, instalasi dependensi terkunci | | {tautan pipeline} |
| Pipeline memakai izin minimal dan kredensial berumur pendek | | {catatan} |
| Strategi rilis bertahap (canary, biru-hijau, atau setara) dan kriteria lanjut atau henti | | {strategi} |
| Rollback diuji dan waktunya diketahui; batas yang tak bisa dimundurkan (migrasi data) dicatat | | {tanggal uji} |
| Pemisahan tugas: penulis perubahan bukan satu-satunya penyetuju produksi | | {catatan} |
| Perubahan terekam dan terhubung ke permintaan perubahan atau tiket | | {tautan} |
| Feature flag dan tombol pemutus (kill switch) untuk fitur berisiko | | {daftar} |

## 9. Runbook dan operasi
| Item | Status | Bukti atau keterangan |
|---|---|---|
| Runbook layanan lengkap (cek kesehatan, start/stop, alert, eskalasi, backup/restore, rollback) | | {tautan} |
| Runbook diuji orang yang bukan penulisnya | | {tanggal, penguji} |
| Prosedur insiden, peran, dan kanal komunikasi dikenal tim | | {tautan} |
| Halaman status atau cara memberi tahu pemangku kepentingan | | {catatan} |
| Prosedur post-mortem tanpa menyalahkan dan register aksi | | {tautan} |
| Tugas rutin terjadwal (rotasi sertifikat, rotasi rahasia, penambalan) didefinisikan | | {daftar} |

## 10. Dependensi
| Dependensi | Jenis (hulu/hilir/eksternal) | Dampak bila gagal | Pemilik | Perilaku saat gagal (degradasi, antre, tolak) |
|---|---|---|---|---|
| {basis data} | | | | |
| {layanan internal} | | | | |
| {mitra atau penyedia eksternal} | | | | |

| Item | Status | Bukti atau keterangan |
|---|---|---|
| RTO dan SLO dependensi tidak lebih longgar dari yang dijanjikan layanan ini | | {catatan} |
| Kontrak atau SLA vendor kritis dan bukti uji DR mereka diperiksa | | {tautan} |
| Rencana keluar (exit plan) untuk vendor kritis | | {catatan} |

## 11. Kepatuhan
| Item | Status | Bukti atau keterangan |
|---|---|---|
| Kewajiban regulasi dan kebijakan internal yang berlaku diidentifikasi dari catatan regulasi yang terverifikasi (bukan dari ingatan) | | {tautan catatan dan status verifikasinya} |
| Jejak audit dan bukti kontrol tersimpan dan dapat diambil auditor | | {lokasi} |
| Pemrosesan data pribadi dinilai (pemilik data, dasar, retensi) | | {tautan} |
| Persetujuan pihak yang berwenang untuk layanan yang diatur | | {nama, tanggal} |
| Risiko tercatat di register risiko | | {tautan} |

## 12. Keputusan, risiko terbuka, dan pemilik risiko
| # | Temuan atau risiko terbuka | Dampak | Mitigasi atau tindak lanjut | Pemilik | Tenggat | Diterima oleh (pemilik risiko) |
|---|---|---|---|---|---|---|
| 1 | {temuan} | {dampak} | {tindakan} | {nama} | {YYYY-MM-DD} | {nama, tanggal, atau "belum diterima"} |

Catatan: risiko yang belum punya pemilik dan penerimaan tertulis tidak boleh dihitung sebagai "diterima". Domain keamanan yang belum terjawab dicatat di sini, bukan dilewati diam-diam.

## 13. Keputusan akhir
- Hasil: {siap / siap bersyarat (daftar syarat dan tenggat) / belum siap (alasan)}
- Syarat sebelum rilis: {daftar}
- Tinjauan ulang dijadwalkan: {YYYY-MM-DD atau pemicu, mis. perubahan besar berikutnya}
- Persetujuan: {nama, peran, tanggal}

Templat ini adalah rujukan metode, bukan keputusan rilis atau pernyataan kepatuhan; keputusan rilis tetap di pemilik layanan dan pihak berwenang.
