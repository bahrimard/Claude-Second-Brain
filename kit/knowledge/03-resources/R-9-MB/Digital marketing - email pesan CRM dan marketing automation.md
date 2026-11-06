---
node_id: met-dm-email-crm-automation
node_para: resource
title: Digital marketing - email, pesan, CRM, dan marketing automation
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-06
summary: Pemasaran milik sendiri: email, WhatsApp, push, segmentasi, siklus hidup pelanggan, otomasi, CRM dan lead scoring, deliverability (SPF, DKIM, DMARC), persetujuan, dan keamanan data pelanggan.
part_of: [Digital marketing]
relates: [Digital marketing - strategi funnel dan bauran kanal, Digital marketing - analitik pelacakan dan atribusi, Digital marketing - kepatuhan privasi dan etika (penunjuk ke regulasi), Metode arsitektur notifikasi, Backend - keamanan data - klasifikasi enkripsi kunci dan siklus hidup, Privacy by design RoPA dan DPIA, Digital marketing - CRO landing page dan eksperimen A-B]
---
## Inti
- **Email, pesan, dan daftar pelanggan adalah aset milik sendiri**; tidak bergantung algoritma platform.
- **Izin dulu**: kirim hanya ke pihak yang berhak dihubungi, dengan cara berhenti yang mudah ([[Digital marketing - kepatuhan privasi dan etika (penunjuk ke regulasi)]]).
- **Relevansi lewat segmentasi dan siklus hidup**, bukan blast ke semua orang.
- **Reputasi pengirim rapuh**: autentikasi domain (SPF, DKIM, DMARC), daftar bersih, keluhan rendah, volume bertahap.
- **Otomasi melayani pelanggan**: alur diuji, ada batas frekuensi, dan jalan keluar.
- **CRM sumber kebenaran pelanggan**: data bersih, tunggal, izin dan akses terjaga ([[Backend - keamanan data - klasifikasi enkripsi kunci dan siklus hidup]]).
- **Ukur dampak pada pendapatan dan retensi**, bukan hanya buka dan klik. Cek persyaratan penyedia terbaru sebelum konfigurasi.

## Detail
### Pilihan kanal pesan
| Kanal | Cocok untuk | Perhatian |
|---|---|---|
| Email | Edukasi, promosi, transaksi, lifecycle, buletin | Deliverability, izin, desain responsif dan aksesibel |
| WhatsApp dan aplikasi pesan | Notifikasi dan percakapan pelanggan | Opt-in, templat berizin, jendela layanan, jangan spam |
| SMS | OTP dan peringatan penting | Biaya; rentan intersepsi, bukan untuk data sensitif |
| Push (web dan aplikasi) | Pengingat dan peristiwa langsung | Izin pengguna, frekuensi rendah, nilai jelas |
| In-app dan di situs | Pesan kontekstual | Jangan mengganggu tugas utama ([[UX - pola interaksi form state dan microcopy]]) |

Arsitektur pengiriman (antrean, worker, kanal) mengikuti [[Metode arsitektur notifikasi]]; bedakan pesan transaksional (wajib dan penting) dari pesan pemasaran (butuh izin).

### Membangun dan merawat daftar
| Praktik | Catatan |
|---|---|
| Pendaftaran bernilai | Insentif atau konten berguna; tanyakan hanya data yang perlu |
| Persetujuan jelas | Tujuan dinyatakan, tidak dicentang sebelumnya, catat bukti dan waktu |
| Konfirmasi (double opt-in) | Mengurangi alamat salah dan keluhan; bila sesuai |
| Kebersihan | Hapus bounce keras, tangani berhenti berlangganan segera, tinjau yang tidak aktif |
| Preferensi | Biarkan pengguna memilih topik dan frekuensi daripada hanya "berhenti" |
| Akuisisi | Tidak membeli atau menyewa daftar; risiko hukum dan reputasi |

### Segmentasi dan siklus hidup
| Dimensi | Contoh |
|---|---|
| Demografi dan firmografi | Wilayah, peran, ukuran perusahaan |
| Perilaku | Halaman dilihat, produk, riwayat transaksi, keterlibatan |
| Tahap siklus hidup | Prospek baru, calon, pelanggan baru, aktif, berisiko pergi, tidak aktif |
| Nilai | Kontribusi margin, potensi |

Alur siklus hidup yang umum: **sambutan**, **onboarding dan aktivasi**, **keranjang atau permohonan terbengkalai**, **pasca-pembelian**, **upsell dan cross-sell**, **reaktivasi**, **umpan balik dan ulasan**, **rujukan**. Mulai dari alur bernilai tertinggi dan ukur dampaknya.

### Marketing automation
1. Rancang alur sebagai diagram (pemicu, kondisi, aksi, penundaan, keluar) dan dokumentasikan ([[Sistem analis - rantai dokumentasi]]).
2. Pemicu dari peristiwa nyata (data perilaku dan transaksi); kualitas data menentukan kualitas otomasi.
3. **Batas frekuensi dan peredam** (suppression) agar satu orang tidak menerima banyak pesan bersamaan.
4. Uji sebelum aktif: skenario normal, negatif, dan abnormal (pengguna ganda, data kosong, zona waktu) ([[Skenario uji - normal anomaly dan abnormal flow]]).
5. Pantau alur; matikan cepat bila ada kesalahan; tinjau berkala.
6. Personalisasi bermakna dan aman; jangan menampilkan data sensitif dalam pesan atau pratinjau.

### CRM dan lead management
| Hal | Praktik |
|---|---|
| Data | Satu profil pelanggan, deduplikasi, sumber dan izin tercatat, bidang minimal |
| Tahap prospek | Definisi bersama marketing dan penjualan: lead, MQL, SQL, peluang, pelanggan |
| Lead scoring | Skor dari kecocokan profil dan perilaku; **dikalibrasi terhadap hasil nyata**, bukan tebakan; tinjau berkala |
| Serah terima | SLA tindak lanjut antara marketing dan penjualan; umpan balik kualitas lead |
| Integrasi | Kontrak data antar sistem ([[Sistem analis - kontrak API contract-first]]); sinkron aman dan idempoten |
| Retensi dan hak subjek data | Aturan penyimpanan, penghapusan, dan permintaan data pribadi ([[Privacy by design RoPA dan DPIA]]) |

### Deliverability dan teknis email
| Area | Praktik |
|---|---|
| Autentikasi | SPF, DKIM, DMARC dikonfigurasi dan dipantau; kebijakan DMARC dinaikkan bertahap |
| Reputasi | Domain atau subdomain khusus pengiriman massal; pemanasan bertahap; kebersihan daftar |
| Keluhan dan berhenti | Tautan berhenti jelas dan satu klik; permintaan diproses cepat; persyaratan pengirim massal dari penyedia kotak surat besar diperiksa dan dipenuhi |
| Konten | Teks dan gambar seimbang, tautan ke domain sendiri, hindari pola spam, ada versi teks |
| Desain | Responsif, kontras, teks alternatif, mode gelap ([[Aksesibilitas - WCAG 2.2 untuk desain dan kode]]) |
| Pemantauan | Bounce, keluhan, penempatan kotak masuk, daftar hitam, reputasi domain |
| Keamanan | Cegah spoofing domain, tautan pelacakan aman, jangan kirim sandi atau data sensitif lewat email |

### Ukuran
| Metrik | Catatan |
|---|---|
| Penghantaran, bounce, keluhan, berhenti berlangganan | Kesehatan daftar dan reputasi |
| Klik dan konversi per pesan | Lebih bermakna dari buka |
| Buka | **Kurang andal** karena perlindungan privasi pada klien email; pakai sebagai sinyal pendukung |
| Pendapatan per penerima, pendapatan per alur | Dampak bisnis |
| Retensi dan nilai pelanggan per kohort | Dampak jangka panjang |
| Pertumbuhan daftar bersih | Aset yang tumbuh |

Uji A/B pada subjek, penawaran, waktu kirim, dan format, dengan ukuran sampel dan jangka cukup ([[Digital marketing - CRO landing page dan eksperimen A-B]]).

### Keamanan dan privasi
Data pelanggan dienkripsi, akses CRM dan alat email berhak minimal dengan MFA, vendor dinilai (perjanjian pemrosesan data), ekspor dibatasi dan diaudit, pengiriman data ke pihak ketiga dibatasi sesuai persetujuan, dan insiden mengikuti runbook ([[Backend - keamanan data - klasifikasi enkripsi kunci dan siklus hidup]]).

### Anti-pattern
Mengirim tanpa izin atau ke daftar belian; satu pesan untuk semua; frekuensi tanpa batas; tanpa autentikasi domain; tanpa cara berhenti yang mudah; otomasi tak teruji dan tak dipantau; mengukur hanya buka; data pelanggan tersebar di spreadsheet pribadi; data sensitif di pesan.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| Gmail: pengirim massal (lebih dari 5.000 pesan per hari ke Gmail) wajib SPF, DKIM, DMARC dan berhenti berlangganan satu klik (RFC 8058) untuk email pemasaran; semua pengirim menjaga laju spam di bawah 0,3% (disarankan di bawah 0,10%) | cocok (halaman Google tidak konsisten soal "lebih dari" atau "sama dengan" 5.000) | https://support.google.com/a/answer/81126 |
| Yahoo: pengirim massal wajib SPF, DKIM, DMARC (minimal p=none), header List-Unsubscribe satu klik, laju spam di bawah 0,3%, proses berhenti berlangganan dalam 2 hari | cocok (Yahoo tidak mendefinisikan ambang volume) | https://senders.yahooinc.com/best-practices/ |
| Kebijakan DMARC dinaikkan bertahap | cocok (Google menyarankan p=none, lalu quarantine dengan pct bertahap, lalu reject) | https://support.google.com/a/answer/10032473 |
| Angka buka kurang andal karena perlindungan privasi klien email | cocok (Apple Mail Privacy Protection menghentikan pengirim memakai piksel tak terlihat untuk mengetahui kapan email dibuka) | https://www.apple.com/newsroom/2021/06/apple-advances-its-privacy-leadership-with-ios-15-ipados-15-macos-monterey-and-watchos-8/ |
| WhatsApp: hanya kirim ke pengguna yang opt-in; templat untuk memulai kontak; jendela layanan 24 jam untuk pesan non-templat | cocok | https://developers.facebook.com/docs/whatsapp/pricing |
| Domain atau subdomain khusus pengiriman massal, pemanasan (warm-up) bertahap | tak terverifikasi (dokumentasi Google tidak menyebut subdomain khusus; ini praktik umum) | - |
| Konfirmasi (double opt-in) mengurangi alamat salah dan keluhan | tak terverifikasi (praktik, bukan persyaratan penyedia) | - |
| Standar RFC 7208 (SPF), 6376 (DKIM), 7489 (DMARC, sudah digantikan RFC 9989) | RFC 9989 menyatakan obsolete terhadap RFC 7489 (rfc-editor.org/info/rfc9989); RFC 7208 dan 6376 cocok | https://www.rfc-editor.org/info/rfc9989 |

## Verifikasi (2026-11-05): belum
Mengutip RFC 7208 (SPF) yang belum dikonfirmasi dari sumber IETF. Klaim Google soal kebijakan DMARC (p=) juga belum pasti karena sumber vendor berbeda.
Status `verified` tetap belum sampai alasan ini tertutup.

## Verifikasi (2026-11-06): pembaruan
Pembaruan: RFC 7208 (SPF) dan RFC 8058 sudah cocok. Yang masih belum: klaim Google soal kebijakan DMARC (p=) belum pasti.

## Verifikasi (2026-11-06): pembaruan
Pembaruan (2026-11-06): syarat pengirim massal Google (di atas 5.000 pesan per hari, wajib DMARC, From align dengan SPF atau DKIM) cocok dengan support.google.com/a/answer/81126. Klaim 'Google menyarankan p=none atau lebih ketat' hanya didukung sebagian: halaman resmi mengizinkan none, tetapi tidak menyebut kebijakan minimum. Rekomendasi quarantine atau reject berasal dari vendor.

## Verifikasi (2026-11-06): pembaruan lanjutan
Pembaruan (2026-11-06): DMARC dan DKIM sudah diperiksa. Status tetap belum, karena rujukan standar DMARC di tabel jejak sudah usang.
- Didukung, rollout DMARC bertahap: panduan Google Workspace menyebut mulai dengan p=none selama satu minggu, lalu quarantine untuk sebagian kecil pesan, lalu naikkan persentasenya hingga 100%; reject boleh bila diperlukan. https://knowledge.workspace.google.com/admin/security/recommended-dmarc-rollout (URL support.google.com/a/answer/10032473 mengalihkan ke halaman ini.)
- Didukung, DKIM: RFC 6376 berstatus Internet Standard. https://www.rfc-editor.org/info/rfc6376
- Didukung, SPF dan RFC 8058 (pembaruan sebelumnya).
- Belum, DMARC: RFC 7489 yang tercantum di tabel 'Standar RFC' sudah digantikan oleh RFC 9989 (Proposed Standard) yang menyatakan obsolete terhadap RFC 7489. https://www.rfc-editor.org/info/rfc9989 ; https://www.rfc-editor.org/info/rfc7489. Tabel jejak 2026-11-03 tidak diubah; rujukan itu perlu diperbarui sebelum catatan bisa ditandai verified.
- Praktik umum: double opt-in mengurangi alamat salah dan keluhan; domain atau subdomain khusus pengiriman massal dan pemanasan bertahap. Tidak ada rujukan Google yang menyebut subdomain khusus.

## Verifikasi (2026-11-06)
Kriteria: setiap klaim yang bisa diperiksa didukung dokumentasi resmi, dan sisanya ditandai praktik umum. Diperiksa langsung hari ini: ambang pengirim massal Gmail (lebih dari 5.000 pesan per hari; halaman juga memuat "5.000 atau lebih" di judul bagian, jadi tidak konsisten), spam rate di bawah 0,3% dan disarankan di bawah 0,10%, satu klik berhenti berlangganan, serta SPF atau DKIM untuk semua pengirim dan SPF, DKIM, DMARC untuk pengirim massal. Apple Mail Privacy Protection mencegah pengirim mengetahui kapan email dibuka. WhatsApp: hanya kirim ke penerima yang memberi opt-in, pembuka percakapan memakai templat yang disetujui, dan pesan non-templat hanya dalam jendela layanan 24 jam. Dibawa dari pemeriksaan sebelumnya yang sudah cocok: Yahoo, rollout DMARC bertahap Google Workspace, RFC 7208, RFC 6376, RFC 8058, dan RFC 9989 yang menyatakan obsolete terhadap RFC 7489. Ditandai praktik umum: subdomain khusus, pemanasan, dan double opt-in.

Sumber:
- https://support.google.com/mail/answer/81126
- https://www.apple.com/newsroom/2021/06/apple-advances-its-privacy-leadership-with-ios-15-ipados-15-macos-monterey-and-watchos-8/
- https://developers.facebook.com/docs/whatsapp/pricing
- https://whatsappbusiness.com/id/policy/
- https://knowledge.workspace.google.com/admin/security/recommended-dmarc-rollout
- https://senders.yahooinc.com/best-practices/
- https://www.rfc-editor.org/info/rfc9989
