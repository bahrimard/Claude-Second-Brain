---
node_id: met-pay-sengketa-refund-chargeback
node_para: resource
title: Payment - sengketa, refund, reversal, dan chargeback
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-06
summary: Metode menangani sengketa pembayaran: beda istilah refund, reversal, return, chargeback; alur dan status, batas waktu internal, bukti, jurnal pembalik di ledger, dampak ke saldo, pengaduan, SLA, pencegahan.
part_of: [Payment dan ledger engineering]
relates: [Payment - peta alur pembayaran pelaku mesin status dan alur dana, Payment - desain ledger double-entry append-only, Payment - idempotensi dan konsistensi untuk uang, Payment - rekonsiliasi tiga arah dan penyelesaian (settlement), Payment - kontrol fraud risiko dan limit transaksi, Payment - integrasi dengan infrastruktur dan standar pembayaran Indonesia, Payment - operasi pemantauan insiden uang DR dan pengujian, Backend - kapan sinkron kapan asinkron kapan masuk antrean, Sistem analis - kontrak API contract-first, SRE dan observabilitas (SLI SLO alert postmortem), Standar teknis dan keamanan SNAP versi 1.0.2, PBI 6 2026 pelindungan konsumen Bank Indonesia, PADG 32 2026 tata cara pelindungan konsumen Bank Indonesia, POJK 22 Tahun 2023 pelindungan konsumen dan masyarakat di sektor jasa keuangan, UU 3 2011 tentang transfer dana, Regulasi Bank Indonesia untuk PJP, Matriks kewajiban lintas regulasi BI OJK PDP, Privacy by design RoPA dan DPIA]
---
## Inti
- **Refund, reversal, return, chargeback berbeda** (pemrakarsa, waktu, jalur uang, jurnal); menyamakannya sumber salah saldo.
- **Refund** oleh merchant; **chargeback** oleh penerbit kartu lewat skema; **reversal** membatalkan transaksi belum final; **return** mengembalikan transfer.
- **Pembalikan di ledger = jurnal baru** yang menunjuk jurnal asal, tidak mengedit transaksi lama ([[Payment - desain ledger double-entry append-only]]), idempoten ([[Payment - idempotensi dan konsistensi untuk uang]]).
- **Sengketa mesin status dengan batas waktu**; tenggat eksternal dari sumbernya.
- **Bukti dikumpulkan sejak transaksi**, bukan setelah sengketa.
- **Pengaduan konsumen** adalah kewajiban operasional; kategori dan tenggat dari catatan regulasi.
- **Pencegahan** (deskripsi tagihan jelas, refund mudah, kontrol fraud [[Payment - kontrol fraud risiko dan limit transaksi]]) menekan sengketa.

## Detail
### Istilah: jangan dicampur
| Istilah | Siapa memulai | Kapan | Arus uang | Catatan |
|---|---|---|---|---|
| **Void / pembatalan** | Pengirim atau merchant | Sebelum transaksi final (otorisasi belum ditangkap atau belum disettle) | Otorisasi dilepas; uang belum benar-benar pindah | Cepat dan murah, tanpa jalur settlement |
| **Reversal** | Sistem atau pihak yang mengirim | Transaksi gagal atau tak pasti (timeout), duplikat, atau dibatalkan sebelum final | Mengembalikan efek ke keadaan sebelum | Dipakai untuk menyelesaikan kasus "tidak jelas" lewat status inquiry |
| **Refund** | Merchant atau penyelenggara | Setelah transaksi sukses dan disettle | Uang keluar dari merchant (atau penyelenggara) ke pembayar lewat transaksi baru | Boleh penuh atau sebagian; punya biaya dan jadwal sendiri |
| **Return** | Bank atau pihak penerima | Transfer masuk yang tak bisa dikreditkan atau ditolak (rekening tutup, salah data) | Dikembalikan ke pengirim | Lazimnya otomatis; nama kodenya per jalur |
| **Chargeback** | Penerbit (kartu) atas klaim pemegang kartu | Sesudah transaksi, dalam jendela jalur sengketa | Penarikan paksa dari penerima (acquirer lalu merchant) ke penerbit | Ada hak menjawab (representment) dan eskalasi |
| **Sengketa / dispute** | Nasabah atau pembayar | Kapan saja dalam masa yang berlaku | Belum ada uang bergerak sampai diputuskan | Payung untuk klaim "tidak saya lakukan", "tidak diterima", "salah jumlah" |
| **Penyesuaian (adjustment)** | Operasi internal | Setelah analisis (lihat [[Payment - rekonsiliasi tiga arah dan penyelesaian (settlement)]]) | Koreksi saldo | Berbeda dari refund karena tidak ada transaksi bisnis asal |
| **Penarikan balik (recall)** | Pengirim, lewat bank | Salah transfer | Permintaan ke penerima atau banknya | Tidak otomatis; butuh persetujuan atau dasar hukum |

Status transaksi pada standar API pembayaran nasional sudah mengenal keadaan seperti refunded dan canceled; makna persisnya dibaca dari [[Standar teknis dan keamanan SNAP versi 1.0.2]] dan spesifikasi yang dipakai, bukan ditebak.

### Alur dan status sengketa
```
DITERIMA -> TRIAGE -> BUTUH_BUKTI -> DITINJAU -> {DITERIMA_KLAIM | DITOLAK_KLAIM | SEBAGIAN}
                                         |            |
                                     ESKALASI     DIBAYARKAN -> DITUTUP
                                         |
                              (jalur skema/mitra/lembaga luar)
```
| Status | Arti | Pemilik | Keluaran wajib |
|---|---|---|---|
| Diterima | Klaim tercatat, identitas nasabah terverifikasi, transaksi ditautkan | Layanan nasabah | Nomor kasus, transaksi terkait, kategori awal |
| Triage | Penentuan jenis (tidak saya lakukan, tidak diterima, jumlah salah, duplikat, kualitas barang), prioritas, dan apakah mungkin fraud | Analis sengketa | Jenis, prioritas, rujukan ke tim fraud bila perlu |
| Butuh bukti | Meminta dokumen dari nasabah atau merchant dan menarik log internal | Analis | Daftar bukti dan tenggat |
| Ditinjau | Menilai bukti terhadap aturan jenis sengketa | Analis, penyetuju bila di atas ambang | Keputusan dan alasan |
| Diterima, ditolak, atau sebagian | Hasil keputusan | Penyetuju | Jumlah, alasan, dasar |
| Dibayarkan | Jurnal pengembalian dibuat, dana dikembalikan | Operasi keuangan | Referensi jurnal dan transaksi pengembalian |
| Eskalasi | Perlu jalur luar (chargeback skema, mitra, bank penerima) | Spesialis | Berkas yang dikirim, tenggat eksternal |
| Ditutup | Selesai, ada notifikasi ke nasabah | Analis | Ringkasan dan arsip |

Aturan mesin status: transisi yang sah ditulis eksplisit (tabel transisi), setiap transisi tercatat (siapa, kapan, mengapa), dan status tidak bisa mundur kecuali lewat peristiwa yang tercatat (mis. mitra membuka kembali). Pemrosesan transisi idempoten dan lewat antrean bila ada langkah asinkron ([[Backend - kapan sinkron kapan asinkron kapan masuk antrean]]).

### Batas waktu internal
Dua jenis tenggat yang tidak boleh dicampur:
| Jenis | Sumber | Cara menyimpan |
|---|---|---|
| **Eksternal** (skema kartu, mitra, jalur transfer, regulator) | Peraturan atau perjanjian yang berlaku; berubah antar versi | Data berversi: jenis sengketa, jalur, tenggat, tanggal berlaku, sumber, pemeriksa; **tidak dikutip dari catatan ini** |
| **Internal** | Kebijakan sendiri yang lebih ketat dari eksternal agar ada ruang | Parameter dengan pemilik; selalu mendahului tenggat eksternal |

Contoh pola internal (angka fiktif, atur sendiri): diterima ke triage dalam beberapa jam kerja; permintaan bukti ke nasabah dikirim di hari yang sama; pengingat otomatis sebelum bukti kedaluwarsa; keputusan internal minimal beberapa hari sebelum tenggat jalur luar; kasus yang melewati ambang waktu naik ke supervisor. **Alarm dihitung mundur dari tenggat eksternal**, bukan dari tanggal klaim saja.

### Bukti
| Bukti | Disimpan sejak | Untuk |
|---|---|---|
| Rekam transaksi lengkap: waktu, jumlah, referensi, status, jalur | Transaksi | Semua jenis |
| Log otorisasi dan autentikasi (metode, hasil, perangkat, IP, waktu), tanpa PII mentah | Transaksi | "Tidak saya lakukan", pembelaan chargeback |
| Konfirmasi nasabah (OTP berhasil, biometrik, persetujuan di aplikasi) | Transaksi | Pembelaan; bukti keterlibatan nasabah |
| Notifikasi yang dikirim ke nasabah dan statusnya | Transaksi | Bahwa nasabah diberi tahu |
| Bukti layanan atau pengiriman dari merchant | Dari merchant | "Barang tidak diterima" |
| Kebijakan refund dan syarat yang disetujui nasabah | Saat onboarding | Sengketa kebijakan |
| Korespondensi dan keputusan | Selama kasus | Audit dan pengaduan lanjutan |
| Hasil dari tim fraud (skor, sinyal) | Saat keputusan | Konsistensi keputusan ([[Payment - kontrol fraud risiko dan limit transaksi]]) |

Simpan bukti yang tidak dapat diubah (hash), dengan retensi sesuai kebijakan, dan batasi akses karena memuat data pribadi ([[Privacy by design RoPA dan DPIA]]).

### Penanganan per jenis pembayaran (konseptual)
Catatan ini tidak mengutip aturan skema kartu atau aturan Bank Indonesia. Tenggat, kode alasan, dan hak pihak dibaca dari aturan yang berlaku.

| Jenis | Cara sengketa umumnya bergerak | Hal khusus |
|---|---|---|
| **Transfer** (antarbank, BI-FAST, RTGS) | Dana sudah masuk ke rekening penerima; penarikan balik butuh kerja sama bank penerima dan persetujuan atau dasar hukum, tidak seperti chargeback otomatis | Salah transfer dan penipuan memakai jalur recall atau permintaan pembekuan; kecepatan menentukan peluang; jalur komunikasi antar penyelenggara perlu disiapkan di muka |
| **QR** | Transaksi diteruskan lewat penyelenggara jasa ke merchant; sengketa melibatkan penyelenggara pengelola merchant (acquirer) dan penerbit | Refund QR lazimnya ditangani merchant atau penyelenggara; jalur sengketa mengikuti ketentuan jaringan QR yang dipakai, ditunjuk di [[Regulasi Bank Indonesia untuk PJP]] |
| **Kartu** | Jalur skema: chargeback oleh penerbit, jawaban dari sisi acquirer (representment), lalu pra-arbitrase dan arbitrase bila tidak selesai | Setiap skema punya buku aturan, kode alasan, dan jendela waktu masing-masing |
| **Dompet atau saldo internal** | Dalam satu ledger; pembalikan lewat jurnal | Paling cepat dan paling terkendali; tetap perlu kontrol fraud |
| **Debit otomatis** | Klaim tidak sah oleh pemilik rekening | Pembalikan mengikuti aturan mandat |

Secara konsep, siklus chargeback pada kartu Mastercard dalam dokumentasi pengembangnya terdiri dari chargeback pertama oleh penerbit, representment oleh acquirer, pra-arbitrase, dan arbitrase; skema lain memiliki istilah dan tahap sendiri yang tidak diverifikasi di sini (lihat Jejak verifikasi).

### Pencatatan di ledger
Prinsip: setiap perubahan uang punya jurnal sendiri, menunjuk transaksi asal, dan idempoten. Dasar teknis di [[Payment - desain ledger double-entry append-only]].

Contoh fiktif (angka ilustrasi, tanpa biaya dan pajak untuk kesederhanaan):
| Peristiwa | Debit | Kredit | Jumlah | Catatan |
|---|---|---|---|---|
| Pembayaran awal (sudah ada) | Dana pembayar | Utang ke merchant | 100.000 | Jurnal asal |
| Refund penuh disetujui | Utang ke merchant | Dana pembayar | 100.000 | Menunjuk jurnal asal; kunci idempoten refund |
| Refund sebagian | Utang ke merchant | Dana pembayar | 30.000 | Total refund tidak boleh melebihi asal |
| Chargeback masuk | Piutang chargeback (menunggu penyelesaian) | Dana penerbit atau akun tahan | 100.000 | Tahan sampai hasil akhir |
| Chargeback dimenangkan (representment sukses) | Dana penerbit atau akun tahan | Piutang chargeback | 100.000 | Jurnal pembalik |
| Chargeback kalah | Beban sengketa atau piutang merchant | Piutang chargeback | 100.000 | Ditagih ke merchant atau ditanggung |
| Biaya penanganan | Beban atau piutang biaya | Pendapatan biaya sengketa | tetap per kasus | Ditentukan kontrak |

- **Biaya**: biaya transaksi asal sering tidak dikembalikan atau dikembalikan sebagian tergantung kontrak; biaya chargeback ditarik terpisah. Simpan kebijakan biaya sebagai data berversi per merchant dan jalur.
- **Pajak** dan komponen lain mengikuti kebijakan keuangan; jangan dihitung ulang ad hoc.
- **Kendali refund**: refund hanya terhadap transaksi sukses, dengan jumlah kumulatif tidak melebihi jumlah asal, dalam periode yang ditentukan, oleh peran yang diizinkan, dengan batas nilai per peran.
- **Sumber refund**: dari saldo merchant (potong dari settlement berikut) atau dari dana penyelenggara; tentukan dan tampilkan, karena memengaruhi arus kas.

### Dampak ke saldo dan settlement
| Dampak | Penanganan |
|---|---|
| Saldo tersedia pembayar atau penerima berubah mendadak | Tahan (hold) sebagian saldo saat sengketa terbuka sesuai kebijakan; tampilkan jelas ke nasabah |
| Merchant dengan saldo kurang untuk refund atau chargeback | Potong settlement berikut, pegang saldo cadangan (reserve), atau tagih; ada batas dan pemantauan |
| Refund atau chargeback lintas hari settlement | Hitung di batch settlement yang berlaku; dasar pengurangan terlihat di laporan settlement |
| Rekonsiliasi | Sengketa muncul sebagai komponen laporan mitra; cocokkan lawan jurnal sendiri ([[Payment - rekonsiliasi tiga arah dan penyelesaian (settlement)]]) |
| Ketidakcocokan status | Mitra mencatat refund selesai, ledger belum (atau sebaliknya): break status |
| Risiko merchant | Rasio sengketa tinggi memicu tinjauan, reserve, atau pembatasan sesuai kebijakan |

### Pengaduan konsumen sebagai kewajiban operasional
Sengketa dari nasabah hampir selalu juga **pengaduan**. Pengaduan punya kewajiban sendiri (sarana, penerimaan, verifikasi, tenggat, pelaporan, ganti rugi, arsip). Catatan ini tidak mengutip pasal atau angka; baca catatan regulasi yang ada dan terapkan sebagai desain alur:
- Kerangka pelindungan konsumen Bank Indonesia: [[PBI 6 2026 pelindungan konsumen Bank Indonesia]] (status `verified`) dan tata cara pelaksanaannya [[PADG 32 2026 tata cara pelindungan konsumen Bank Indonesia]] (status `verified`): kategori pengaduan, tenggat penyelesaian, pelaporan.
- Untuk penyelenggara berstatus bank: [[POJK 22 Tahun 2023 pelindungan konsumen dan masyarakat di sektor jasa keuangan]] (status `verified`).
- Dasar hukum transfer dana (tanggung jawab, bukti elektronik): [[UU 3 2011 tentang transfer dana]] (status `verified`).
- Peta lintas rezim dan celahnya: [[Matriks kewajiban lintas regulasi BI OJK PDP]]; peta industri: [[Regulasi Bank Indonesia untuk PJP]].

Terjemahan ke sistem (rancangan, bukan kutipan aturan):
| Kebutuhan | Rancangan |
|---|---|
| Sarana pengaduan mudah diakses | Kanal dan nomor tiket yang sama dengan sengketa; satu nomor untuk satu pengaduan |
| Kategori dan tenggat yang berbeda | Atribut kategori pada kasus; tenggat dihitung otomatis dari tabel kategori berversi |
| Pemisahan tugas | Orang yang terlibat dalam transaksi tidak memproses pengaduannya sendiri |
| Respons dengan analisis | Template hasil yang memuat masalah, bukti, keputusan, dan alasan |
| Pelaporan berkala | Data kasus dapat diekstrak per periode dan kategori tanpa kerja manual |
| Ganti rugi | Alur persetujuan dan jurnal ganti rugi yang tercatat |
| Pengaduan terindikasi fraud | Rujukan ke tim fraud dengan prioritas lebih tinggi ([[Payment - kontrol fraud risiko dan limit transaksi]]) |
| Arsip | Retensi dengan kontrol akses dan penghapusan terjadwal |

### Data yang dikumpulkan
| Data | Tujuan | Kehati-hatian |
|---|---|---|
| Id kasus, tanggal, kanal, kategori, jenis sengketa | Pelacakan dan pelaporan | Wajib konsisten |
| Referensi transaksi, jumlah, mata uang, jalur | Penautan | Hanya referensi, bukan nomor kartu atau akun mentah |
| Identitas pelapor (terverifikasi) | Otorisasi dan komunikasi | Minimal; simpan terpisah |
| Alasan nasabah dan kronologi | Penilaian | Teks bebas dapat memuat PII; sanitasi di log |
| Bukti dan hash | Keputusan dan audit | Akses terbatas, retensi |
| Keputusan, alasan, penyetuju, jumlah | Akuntabilitas | Tidak dapat diubah |
| Waktu tiap status | SLA dan metrik | Zona waktu seragam |
| Hasil akhir dan penyebab akar | Pencegahan | Dikelompokkan dalam taksonomi tetap |

### SLA internal dan metrik
| Metrik | Arti |
|---|---|
| Waktu ke respons pertama | Dari klaim sampai nasabah menerima konfirmasi |
| Waktu penyelesaian (median dan P90) per kategori | Kinerja alur |
| Kasus melewati tenggat internal atau eksternal | Harus nol; alarm sebelum terlewat |
| Persentase menang pada jalur luar (representment, pembelaan) | Kualitas bukti dan kebijakan |
| Rasio sengketa per merchant dan per jalur | Risiko dan kualitas layanan |
| Kasus berulang pada merchant atau pola sama | Sasaran pencegahan |
| Nilai kerugian dan biaya sengketa | Dampak keuangan |

### Pencegahan
- **Deskripsi tagihan yang dikenali nasabah** (nama merchant, referensi), karena klaim "tidak kenal transaksi" sering berasal dari deskripsi yang membingungkan.
- **Kebijakan refund jelas dan mudah**: refund cepat murah, sedangkan sengketa lambat mahal.
- **Notifikasi seketika** atas transaksi dan atas perubahan data penting ([[Payment - peta alur pembayaran pelaku mesin status dan alur dana]]).
- **Autentikasi yang sesuai risiko** dan bukti kuat atas persetujuan ([[Payment - kontrol fraud risiko dan limit transaksi]]).
- **Idempotensi** agar transaksi ganda tidak terjadi ([[Payment - idempotensi dan konsistensi untuk uang]]).
- **Status inquiry** untuk transaksi tak pasti, supaya tidak ada klaim "uang hilang".
- **Pemantauan merchant**: tinjau merchant dengan rasio sengketa tinggi, siapkan edukasi atau pembatasan.
- **Ulasan akar masalah** berkala atas sengketa terbesar; masukkan temuan ke produk.

### Anti-pattern
Menghapus atau mengedit transaksi asal untuk "membatalkan"; refund tanpa batas kumulatif terhadap jumlah asal; menghitung tenggat dari tanggal klaim saja; menyimpan tenggat skema sebagai konstanta dalam kode; mencampur tiket dukungan biasa dengan pengaduan resmi; mengumpulkan bukti hanya setelah sengketa muncul; menyimpan nomor kartu atau PII mentah dalam catatan kasus; menjanjikan hasil ke nasabah sebelum keputusan; satu orang meminta, menyetujui, dan membayar refund.

### Kapan jangan
- Jangan memakai catatan ini untuk menetapkan tenggat, kode alasan, atau hak pihak pada sengketa kartu atau transfer; ambil dari aturan skema, mitra, dan regulator yang berlaku.
- Jangan membuka jalur refund otomatis bernilai besar tanpa batas dan pengendali fraud.
- Jangan memakai alur pengaduan sebagai satu-satunya jalur fraud; kasus terindikasi fraud perlu penanganan tim fraud segera.

### Jejak verifikasi (2026-11-03)
Tanggal akses semua sumber: 2026-11-03. Alat yang dipakai hanya WebSearch dan WebFetch.
| Klaim | Hasil | Sumber |
|---|---|---|
| Perbedaan refund, reversal, return, void, penyesuaian, recall; mesin status sengketa; bukti; jurnal pembalik; kendali refund; SLA internal; pencegahan | praktik umum, bukan klaim sumber (contoh angka dan jurnal fiktif) | - |
| Siklus sengketa kartu pada Mastercard: chargeback oleh penerbit (boleh sebagian, total tidak melebihi jumlah transaksi), representment oleh acquirer, pra-arbitrase, arbitrase yang diputuskan Mastercard; compliance case terpisah; halaman tidak menyebut batas waktu | cocok untuk Mastercard (halaman dokumentasi pengembang resmi); skema lain termasuk Visa dan skema domestik: tak terverifikasi | https://developer.mastercard.com/mastercom-extended/documentation/dispute-resolution-cycle/ |
| Buku aturan Mastercard (Chargeback Guide) dan panduan ringkasnya, termasuk tenggat dan kode alasan | tak terverifikasi: unduhan PDF panduan ringkas ditolak server (403); hanya ringkasan hasil pencarian atas edisi 2026; tenggat tidak dikutip | https://www.mastercard.com/content/dam/mccom/shared/business/support/rules-pdfs/chargebacks-made-simple-guide.pdf (gagal diakses) |
| Pesan ISO 20022 pacs.004 (pengembalian), camt.056 (permintaan pembatalan), camt.029 (hasil investigasi) sebagai pola alur pengembalian antarbank | tak terverifikasi dari sumber resmi: hanya ringkasan hasil pencarian atas materi pelatihan bank (BNY); dokumen ECB tidak terbaca lewat WebFetch (biner). Ditulis hanya sebagai konsep umum, tidak dipakai di badan catatan | https://www.ecb.europa.eu/paym/groups/shared/docs/79b3a-item-02-2017-03-16-iso20022-message-types-and-flows-in-the-future-rtgs-services.pdf (gagal terbaca) |
| Aturan Visa dan skema kartu lain, tenggat chargeback | tak terverifikasi (tidak dicari; ditunjuk saja) | - |
| Kategori dan tenggat pengaduan, kewajiban pelaporan, tanggung jawab transfer dana, pelindungan konsumen bank | tidak diklaim di sini; ditunjuk ke catatan regulasi yang berstatus verified | [[PBI 6 2026 pelindungan konsumen Bank Indonesia]], [[PADG 32 2026 tata cara pelindungan konsumen Bank Indonesia]], [[POJK 22 Tahun 2023 pelindungan konsumen dan masyarakat di sektor jasa keuangan]], [[UU 3 2011 tentang transfer dana]] |
| Status transaksi refunded dan canceled pada API pembayaran nasional | tidak diklaim di sini; ditunjuk | [[Standar teknis dan keamanan SNAP versi 1.0.2]] |

Catatan: ini rujukan metode bagi perancang dan operator sistem, bukan nasihat hukum atau pernyataan kepatuhan; aturan skema, mitra, dan regulator wajib diverifikasi ke sumber resmi sebelum implementasi.

## Verifikasi (2026-11-05): belum
ISO 20022, PBI 6/2026, PADG 32/2025, dan POJK 22/2023 sudah ada. SNAP versi 1.0.2 dan BI-FAST belum dicek ke dokumen resmi.
Status `verified` tetap belum sampai alasan ini tertutup.

## Verifikasi (2026-11-06)
Klaim yang dikutip dicek ke sumber resmi, referensi praktik umum, atau catatan kit yang sudah terverifikasi.
- ISO 20022: https://www.iso.org/standard/20022-1
- BI-FAST (FAQ resmi Bank Indonesia): https://www.bi.go.id/id/fungsi-utama/sistem-pembayaran/ritel/infrastruktur/Documents/FAQ_BI-FAST.pdf
- SNAP versi 1.0.2 (pengumuman ASPI, September 2024): https://apidevportal.aspi-indonesia.or.id/
- PBI 6/2026, PADG 32/2025, PBI 2/2024, PADG 24/2024, POJK 22/2023, QRIS PADG 21/18/2019: catatan kit dan sumber Bank Indonesia yang sudah terverifikasi (lihat catatan terkait)

## Verifikasi (2026-11-06): SNAP 1.0.2
Pembaruan (2026-11-06): pengumuman di halaman beranda SNAP Developer Site (apidevportal.aspi-indonesia.or.id, operator ASPI) menyatakan spesifikasi SNAP, standar teknis dan keamanan, serta standar data dan spesifikasi teknis telah direvisi menjadi versi 1.0.2 September 2024. Klaim versi 1.0.2 dengan demikian cocok dengan sumber resmi operator. Koreksi atas pembaruan lain di catatan ini yang menyebut versi 1.0.2 tidak didukung: pencarian sebelumnya tidak memuat pengumuman tersebut.
