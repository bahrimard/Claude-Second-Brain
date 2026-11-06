---
node_id: met-sistem-api-contract
node_para: resource
title: Sistem analis - kontrak API contract-first
type: method
status: aktif
source: rekomendasi
updated: 2026-10-29
summary: Cara sistem analis menetapkan kontrak API: contract-first OpenAPI, resource, versioning, model error, pagination, idempotency, rate limit, timeout, keamanan pesan, dan checklist review.
part_of: [Rekayasa sistem]
relates: [Skenario uji - normal anomaly dan abnormal flow, Sistem analis - rantai dokumentasi, Secure SDLC - keamanan dalam siklus pengembangan, Metode komunikasi sinkron dan asinkron]
---
## Inti
- **Contract-first: tulis spesifikasi OpenAPI dulu, sepakati dengan konsumen, baru implementasi.** Kontrak adalah sumber kebenaran, bukan hasil sampingan kode.
- Model resource berupa kata benda; verba HTTP menyatakan aksi; kode status dipakai benar.
- **Perubahan kompatibel mundur adalah default.** Menghapus atau mengubah arti field = versi mayor baru.
- Satu model error konsisten di semua endpoint: kode mesin, pesan manusia, correlation id.
- **Operasi tulis dan pembayaran wajib idempotency key**, karena klien akan retry saat timeout.
- Setiap endpoint punya contoh request/response untuk normal, negatif, dan abnormal; kontrak diturunkan menjadi skenario uji (Skenario uji - normal anomaly dan abnormal flow).

## Detail
### Alur contract-first
1. Kumpulkan kebutuhan dan konsumen (aplikasi mobile, mitra, layanan internal).
2. Model resource dan relasi; tentukan siapa pemilik data.
3. Tulis OpenAPI: path, skema, kode error, contoh, skema keamanan.
4. Review bersama konsumen; sepakati; bekukan versi.
5. Hasilkan mock dan tes kontrak dari spesifikasi; implementasi dan konsumen berjalan paralel.
6. CI memvalidasi implementasi terhadap spesifikasi (contract test); perubahan breaking memblokir merge.

### Keputusan desain
| Topik | Praktik | Anti-pattern |
|---|---|---|
| Resource | Jamak, kata benda: transfers, accounts | Verba di path: doTransfer |
| Verba | GET aman dan idempoten; PUT idempoten; POST membuat; DELETE idempoten | GET yang mengubah data |
| Versioning | Versi mayor di path atau header; dukung versi lama dengan masa transisi tertulis | Mengubah arti field tanpa versi |
| Kompatibilitas | Menambah field opsional dan nilai enum baru (klien harus toleran) aman; hapus, ganti nama, ubah tipe tidak aman | Field wajib baru pada request lama |
| Pagination | Cursor untuk data besar dan sering berubah; offset hanya data kecil; batas ukuran halaman maksimum | Mengembalikan seluruh tabel |
| Rate limit | Per klien dan per endpoint; kembalikan status 429 dan petunjuk waktu tunggu | Tanpa batas pada endpoint mahal |
| Timeout dan retry | Timeout eksplisit di klien dan server; retry hanya untuk operasi idempoten, dengan exponential backoff dan jitter | Retry tak terbatas, retry POST tanpa idempotency key |
| Ukuran payload | Batas ukuran; field selection atau sparse fieldset; kompresi | Payload penuh untuk daftar; pola N+1 (satu panggilan per item) |

### Model error konsisten (contoh bentuk)
| Field | Isi |
|---|---|
| code | Kode mesin stabil, mis. INSUFFICIENT_FUNDS |
| message | Pesan ringkas, aman ditampilkan, tanpa detail internal |
| correlationId | Id untuk penelusuran lintas log |
| details | Daftar kesalahan per field (opsional) |
| retryable | Apakah klien boleh mengulang |

Pemetaan status: 400 validasi, 401 belum terautentikasi, 403 tidak berwenang, 404 tidak ada, 409 konflik/duplikat, 422 aturan bisnis gagal, 429 terlalu banyak permintaan, 5xx kegagalan server. Jangan membocorkan stack trace.

### Idempotency key untuk operasi tulis dan pembayaran
- Klien mengirim kunci unik per niat bisnis (mis. UUID) di header.
- Server menyimpan kunci beserta hash request dan respons selama jendela retensi (contoh: 24 jam).
- Permintaan ulang dengan kunci sama dan isi sama mengembalikan respons semula; kunci sama dengan isi berbeda ditolak (409 atau 422).
- Penyimpanan kunci dan efek bisnis harus atomik (satu transaksi), kalau tidak duplikasi tetap bisa terjadi.

### Autentikasi, otorisasi, integritas pesan
- Autentikasi lewat standar (OAuth2/OIDC untuk pengguna, mTLS atau token terikat klien untuk antar-sistem); jangan membuat skema sendiri.
- Otorisasi per scope dan per objek; periksa kepemilikan resource.
- Untuk pesan finansial, tambahkan tanda tangan atau HMAC atas body plus cap waktu dan nonce agar tamper dan replay terdeteksi. Algoritma dan pengelolaan kunci mengikuti Secure SDLC - keamanan dalam siklus pengembangan; **jangan merancang skema tanda tangan sendiri**.
- TLS wajib; data sensitif di-mask dalam log.

### Dokumentasi contoh
Tiap endpoint: contoh request dan response sukses, tiap kode error yang mungkin, header wajib, batas (rate, ukuran), dan catatan idempotensi. Template ada di berkas api-contract.md pada folder _templates.

### Checklist review kontrak
| Cek | Lulus bila |
|---|---|
| Penamaan | Konsisten, jamak, huruf kecil seragam |
| Error | Semua endpoint memakai model error yang sama |
| Kompatibilitas | Diff terhadap versi sebelumnya tanpa perubahan breaking |
| Idempotensi | Semua POST pembayaran/tulis punya kunci |
| Pagination dan batas | Ada pada semua daftar |
| Keamanan | Skema keamanan dan scope per endpoint terdefinisi |
| Contoh | Ada untuk normal, negatif, abnormal |
| Uji | Skenario di Skenario uji - normal anomaly dan abnormal flow dapat diturunkan langsung |

**Kapan jangan contract-first murni**: eksplorasi prototipe sehari-dua hari boleh code-first, tetapi kontrak harus dibekukan sebelum ada konsumen eksternal.
