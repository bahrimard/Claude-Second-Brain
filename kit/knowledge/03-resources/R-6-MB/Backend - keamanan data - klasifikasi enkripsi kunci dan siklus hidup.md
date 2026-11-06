---
node_id: met-backend-keamanan-data
node_para: resource
title: Backend - keamanan data: klasifikasi, enkripsi, kunci, dan siklus hidup
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-06
summary: Pengamanan data di backend: klasifikasi, minimisasi, enkripsi saat transit dan diam, manajemen kunci, hashing sandi, masking dan tokenisasi, isolasi tenant, akses database, backup, retensi, dan penghapusan.
part_of: [Backend engineering]
relates: [Privacy by design RoPA dan DPIA, Tata kelola data berbasis DAMA-DMBOK, Ringkasan kewajiban PDP ITE dan PSTE untuk perancang sistem keuangan, Secure SDLC - keamanan dalam siklus pengembangan, Sistem analis - desain database efisien, Metode arsip rotasi dan siklus hidup data, BCP dan DR (BIA RTO-RPO strategi latihan), ISO 27001 2022 Annex A kontrol]
---
## Inti
- **Klasifikasi data dulu, baru kontrol**: tingkat publik sampai sangat rahasia menentukan enkripsi, akses, retensi, dan masking.
- **Minimisasi**: jangan kumpulkan atau salin data yang tidak perlu.
- **Enkripsi saat transit dan disimpan** untuk data non-publik; data sangat rahasia ditambah enkripsi tingkat field.
- **Kunci di KMS atau HSM, terpisah dari data**, dirotasi dan aksesnya tercatat; jangan menulis kriptografi sendiri (H13).
- **Sandi di-hash, bukan dienkripsi**, dengan Argon2id (lalu scrypt; bcrypt untuk sistem lawas).
- **Data pribadi di log, cache, dump, dan uji** harus dimasking atau disintesis (H11); **isolasi tenant dan akses minimal** plus retensi terbukti.
- Kewajiban PDP dibaca dari [[Ringkasan kewajiban PDP ITE dan PSTE untuk perancang sistem keuangan]] (cek `verified`); sandi **dicek ke OWASP 2026-11-03**, sisanya praktik umum.

## Detail
### Klasifikasi dan kontrol
| Tingkat | Contoh | Kontrol minimum |
|---|---|---|
| Publik | Konten pemasaran, tarif terpublikasi | Integritas, tanpa kerahasiaan |
| Internal | Konfigurasi non-rahasia, log operasional | Akses karyawan, TLS, tanpa PII |
| Rahasia | Data pribadi umum, data transaksi | Enkripsi transit dan diam, akses berbasis peran, masking di log, retensi terdefinisi |
| Sangat rahasia | Kredensial, kunci, nomor kartu, data pribadi spesifik atau finansial sensitif | Enkripsi tingkat field, kunci terpisah, akses sangat terbatas dan teraudit, tokenisasi, tanpa salinan di lingkungan non-produksi |

Klasifikasi dicatat di kamus data dan di skema ([[Tata kelola data berbasis DAMA-DMBOK]], [[Sistem analis - desain database efisien]]).

### Enkripsi
| Lapisan | Praktik |
|---|---|
| Saat transit | TLS modern untuk semua hop, termasuk ke database, cache, dan broker ([[Backend - keamanan komunikasi data koneksi dan jaringan]]) |
| Saat disimpan (disk dan basis data) | Enkripsi volume atau transparan sebagai dasar; tidak melindungi dari akses sah yang disalahgunakan |
| Tingkat field atau aplikasi | Untuk data sangat rahasia: enkripsi sebelum masuk database dengan kunci per kelas data atau tenant; pencarian lewat blind index atau hash terkunci bila perlu |
| Algoritma | Cipher standar terautentikasi (mis. AES-GCM atau ChaCha20-Poly1305), nonce unik, tanpa ECB, tanpa mode buatan sendiri |
| Backup dan ekspor | Terenkripsi dengan kunci terpisah, akses dibatasi, pemulihan diuji ([[BCP dan DR (BIA RTO-RPO strategi latihan)]]) |

### Manajemen kunci
1. **Envelope encryption**: kunci data dienkripsi oleh kunci utama di KMS; aplikasi tidak memegang kunci utama.
2. **Pemisahan tugas**: yang mengelola kunci bukan yang mengelola data; akses dan pemakaian kunci tercatat.
3. **Rotasi terjadwal dan saat insiden**; desain agar data lama dapat dibaca ulang (versi kunci disimpan bersama data).
4. **Tidak ada kunci di kode, repo, image, atau log**; disuntikkan saat runtime dari secret manager ([[Backend - autentikasi otorisasi secret dan akses layanan]]).
5. Rencana pemulihan dan pencabutan: apa yang terjadi bila kunci bocor atau hilang.

### Sandi dan kredensial pengguna
| Aturan | Alasan |
|---|---|
| Hash dengan Argon2id (utama; acuan OWASP minimal m=19 MiB, t=2, p=1), scrypt, atau bcrypt untuk sistem lawas (work factor minimal 10, sandi maksimal 72 byte); PBKDF2 bila wajib FIPS-140; garam unik; angka acuan dicek ulang ke Password Storage Cheat Sheet terkini dan dapat dinaikkan | Mempersulit tebak offline |
| Jangan menyimpan, mencatat, atau mengirim sandi mentah | Pengurangan permukaan kebocoran |
| Lebih baik memakai penyedia identitas, bukan menyimpan sandi sendiri (H13) | Mengurangi risiko dan beban |
| Token reset dan OTP berumur pendek, sekali pakai, disimpan ter-hash | Cegah penyalahgunaan bila database bocor |

### Masking, tokenisasi, dan anonimisasi
| Teknik | Kapan | Catatan |
|---|---|---|
| Masking tampilan | Menampilkan data sebagian (empat digit terakhir) | Dilakukan di server, bukan hanya di UI |
| Tokenisasi | Mengganti data sangat sensitif (nomor kartu) dengan token yang tidak bermakna | Vault token dipisah dan diamankan ketat |
| Pseudonimisasi | Analitik dan uji yang perlu keterkaitan tanpa identitas | Kunci pemetaan disimpan terpisah; masih termasuk data pribadi |
| Anonimisasi | Berbagi atau analitik tanpa identitas | Pastikan benar-benar tak dapat ditelusuri balik; hati-hati re-identifikasi |
| Data sintetis | Lingkungan dev dan uji | Jangan menyalin produksi ke non-produksi |

### Akses ke database dan isolasi
- **Akun database per layanan** dengan hak minimal (baca saja untuk pelapor, tanpa DDL di aplikasi), tidak memakai akun admin untuk aplikasi.
- **Row-level security atau filter tenant** wajib untuk multi-tenant, plus tes isolasi (pengguna A tidak bisa membaca data B).
- Akses manusia ke database produksi lewat bastion, dengan persetujuan dan perekaman; tidak ada akses langsung dari laptop tanpa kontrol.
- Kueri berisiko (ekspor massal) dibatasi dan diaudit; alarm untuk pengunduhan tak wajar.
- Database tidak terjangkau dari internet ([[Metode zona jaringan dan lapis gateway]]).

### Integritas dan jejak
Constraint database untuk invarian, tanda tangan atau hash untuk dokumen penting, audit log tak dapat diubah, dan versi atau riwayat untuk data bernilai hukum. Perubahan data sensitif mencatat siapa, apa, kapan, alasan.

### Retensi, arsip, dan penghapusan
1. Tetapkan masa simpan per kelas data dari kebutuhan bisnis dan hukum ([[Metode arsip rotasi dan siklus hidup data]]); tanpa dasar, jangan menyimpan selamanya.
2. Mekanisme penghapusan dan anonimisasi yang dapat dibuktikan, termasuk di backup, cache, indeks pencarian, dan data turunan.
3. Dukungan hak subjek data (akses, koreksi, penghapusan) dirancang di kontrak API dan alur data ([[Privacy by design RoPA dan DPIA]]).
4. Residensi dan transfer data lintas negara diperiksa terhadap regulasi yang berlaku sebelum memilih layanan awan ([[Ringkasan kewajiban PDP ITE dan PSTE untuk perancang sistem keuangan]]).

### Insiden data
Siapkan runbook kebocoran: deteksi, pembatasan, penilaian dampak, pemberitahuan sesuai kewajiban, perbaikan akar masalah. Jangan menyimpulkan kewajiban pemberitahuan dari ingatan; baca catatan regulasi yang berlaku.

### Anti-pattern
Enkripsi dianggap cukup karena disk terenkripsi; kunci bersama data; sandi dienkripsi dua arah; PII di log, URL, analitik, atau data uji; satu akun database untuk semua; tanpa isolasi tenant; backup tanpa enkripsi; tidak ada retensi dan penghapusan; salinan produksi di laptop.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| Argon2id pilihan utama (minimal m=19 MiB, t=2, p=1), lalu scrypt (N=2^17, r=8, p=1); bcrypt untuk sistem lawas dengan work factor minimal 10 dan batas 72 byte; PBKDF2 untuk kebutuhan FIPS-140 (urutan dan parameter ditambahkan) | dikoreksi | https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html |
| Sandi di-hash dengan fungsi khusus, bukan dienkripsi dua arah; pepper disimpan terpisah | cocok | https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html |
| TLS modern untuk semua hop (TLS 1.2 batas bawah, 1.3 didukung) | cocok | https://csrc.nist.gov/pubs/sp/800/52/r2/final, https://www.rfc-editor.org/rfc/rfc8996.html |
| AES-GCM atau ChaCha20-Poly1305, envelope encryption, RLS, masking, tokenisasi, retensi, rotasi kunci | tak terverifikasi | (praktik umum; cek NIST SP 800-57, SP 800-38D, dan dokumentasi KMS yang dipakai) |

## Verifikasi (2026-11-05): belum
NIST SP 800-57 Part 1 Rev. 5 (2020) sudah cocok, tetapi klaim OWASP (misalnya batas iterasi hashing sandi) belum dicek ke klausul aslinya.
Status `verified` tetap belum sampai alasan ini tertutup.

## Verifikasi (2026-11-06)
Kriteria: klaim teknis yang bisa diperiksa dicocokkan ke dokumen resmi atau standar. Klaim tata kelola dan operasional ditandai praktik umum (lihat baris "sisanya praktik umum" di Inti).

Hasil:
- Sandi: Argon2id sebagai pilihan utama dengan minimal 19 MiB, t=2, p=1; scrypt N=2^17, r=8, p=1 sebagai cadangan; bcrypt work factor minimal 10 dan batas 72 byte, khusus sistem lawas; PBKDF2 bila wajib FIPS-140; pepper disimpan terpisah dari basis data sandi. Cocok dengan OWASP Password Storage Cheat Sheet.
- Enkripsi: AES-GCM sebagai mode terautentikasi utama; IV unik per kunci; ECB tidak dianjurkan; kunci disimpan terpisah dari data; rotasi kunci; envelope encryption (DEK dienkripsi KEK, KEK tidak meninggalkan KMS). Cocok dengan OWASP Cryptographic Storage Cheat Sheet dan dokumentasi Google Cloud KMS. OWASP tidak menyebut ChaCha20-Poly1305; RFC 8439 menyatakan ChaCha20-Poly1305 adalah AEAD.
- TLS: TLS 1.0 dan 1.1 tidak boleh dipakai (RFC 8996). NIST SP 800-52 Rev. 2 mewajibkan TLS 1.2 dan dukungan TLS 1.3 untuk sistem pemerintah AS. Cakupannya federal AS, bukan acuan umum.
- Sisanya (pemisahan tugas, masking, tokenisasi, pseudonimisasi, anonimisasi, RLS, retensi, backup, penghapusan, anti-pattern) adalah praktik umum dan tidak dikutip.

Sumber:
- https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html
- https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html
- https://docs.cloud.google.com/kms/docs/envelope-encryption
- https://www.rfc-editor.org/rfc/rfc8439
- https://www.rfc-editor.org/rfc/rfc8996.html
- https://csrc.nist.gov/pubs/sp/800/52/r2/final
