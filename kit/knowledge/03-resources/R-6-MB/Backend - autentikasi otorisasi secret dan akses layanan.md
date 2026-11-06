---
node_id: met-backend-keamanan-akses-identitas
node_para: resource
title: Backend - autentikasi, otorisasi, secret, dan akses layanan
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-05
summary: Identitas dan akses di backend: autentikasi standar (OIDC, OAuth2), token, otorisasi per objek (RBAC/ABAC), identitas layanan, manajemen secret, hak minimal akun database, dan hak akses manusia ke sistem.
part_of: [Backend engineering]
relates: [Secure SDLC - keamanan dalam siklus pengembangan, Backend - keamanan aplikasi dan sistem, Backend - keamanan data - klasifikasi enkripsi kunci dan siklus hidup, Backend - keamanan komunikasi data koneksi dan jaringan, Backend - standar kode ahli layering dan API, ISO 27001 2022 Annex A kontrol, Metode zona jaringan dan lapis gateway]
---
## Inti
- **Jangan membangun penyedia identitas atau kriptografi sendiri** (H13). Pakai penyedia dan pustaka teruji (OpenID Connect, OAuth 2.0).
- **Otorisasi diperiksa di server pada setiap permintaan dan setiap objek.** Menyembunyikan tombol atau id acak bukan otorisasi; cegah IDOR atau BOLA (peringkat pertama OWASP API Security Top 10 2023).
- **Hak minimal dan deny by default** untuk pengguna, layanan, akun database, dan staf.
- **Setiap layanan punya identitas sendiri**; tanpa kredensial bersama atau abadi di kode atau image.
- **Secret dikelola secret manager**, disuntikkan saat runtime, dirotasi, dipindai, dan tidak pernah di log (H11).
- **Akses sensitif butuh faktor kuat**: MFA, autentikasi ulang untuk aksi berisiko, pemisahan tugas.
- Klaim kunci **dicek ke sumber resmi 2026-11-03** (lihat Jejak verifikasi); sisanya praktik umum. Rujuk sumber resmi untuk audit.

## Detail
### Autentikasi pengguna
| Aspek | Praktik |
|---|---|
| Protokol | OIDC untuk login dan OAuth 2.0 untuk delegasi; alur authorization code dengan PKCE (wajib untuk klien publik, dianjurkan untuk semua klien); hindari implicit flow |
| Penyedia | IdP terkelola atau yang diadministrasi internal; federasi bila perlu; bukan tabel sandi buatan sendiri |
| MFA | Wajib untuk akses sensitif, administrator, dan aksi berisiko; faktor tahan phishing (kunci keamanan, passkey) lebih baik dari SMS |
| Sesi | Cookie `HttpOnly`, `Secure`, `SameSite` untuk web; id sesi diganti setelah login; timeout idle dan absolut; pencabutan saat keluar atau ubah sandi |
| Token akses | Berumur pendek; refresh token dirotasi dan dapat dicabut; penyimpanan aman ([[Frontend - keamanan di sisi klien]]) |
| Pencegahan serangan | Rate limit dan penguncian bertahap login, deteksi kredensial bocor, pesan error seragam, tanpa enumerasi akun |
| Pemulihan akun | Token reset sekali pakai berumur pendek, verifikasi kuat, notifikasi ke pemilik |

### Validasi token (JWT atau sejenis)
1. Verifikasi tanda tangan dengan kunci dari JWKS penerbit; **tetapkan algoritma yang diterima**, tolak `none` dan perubahan algoritma.
2. Periksa `iss`, `aud`, `exp`, `nbf`, dan `scope` atau klaim peran sesuai konteks.
3. Waktu hidup singkat; untuk pencabutan segera, gunakan daftar cabut atau introspeksi pada aksi berisiko.
4. Jangan menaruh data sensitif di klaim yang tak terenkripsi.
5. Kunci penandatangan di KMS dan dirotasi.

### Otorisasi
| Model | Cocok untuk | Catatan |
|---|---|---|
| RBAC (peran) | Aplikasi internal, peran jelas | Peran seminimal mungkin; hindari ledakan peran |
| ABAC (atribut) | Aturan kontekstual (tenant, kepemilikan, nilai transaksi, waktu) | Kebijakan eksplisit dan diuji |
| Berbasis kepemilikan (objek) | API multi-pengguna | Setiap akses objek dicek terhadap pemilik atau relasi |
| Scope OAuth | Akses klien pihak ketiga | Scope sempit per kebutuhan |

Aturan: otorisasi di lapisan service (bukan hanya gateway), kebijakan terpusat bila memungkinkan, **deny by default**, uji negatif untuk tiap peran dan tiap objek ([[Skenario uji - normal anomaly dan abnormal flow]]). Aksi bernilai tinggi (transfer, ubah kredensial, ekspor massal) meminta autentikasi ulang, batas nilai, dan persetujuan ganda (four-eyes) bila kebijakan menuntut.

### Identitas layanan ke layanan
| Pendekatan | Catatan |
|---|---|
| mTLS dengan sertifikat per layanan | Identitas kuat; rotasi otomatis; kebijakan izin berdasarkan identitas layanan |
| OAuth 2.0 client credentials atau token layanan berumur pendek | Scope per layanan; rahasia klien di secret manager |
| Identitas platform (workload identity, IAM role, service account) | Menghindari kunci statis; hak per peran |
| Kunci API | Hanya untuk mitra atau kasus sederhana; unik per konsumen, dapat dicabut, dibatasi laju dan IP, tidak di URL |

Larang: satu akun untuk semua layanan, kredensial di kode atau variabel build, token tanpa kedaluwarsa, "service admin" untuk semua.

### Manajemen secret
1. **Satu tempat**: secret manager atau vault; akses berdasarkan identitas dan hak minimal; log akses.
2. **Disuntikkan saat runtime** (variabel lingkungan dari manager, berkas sementara, atau dipanggil via API), bukan ditanam di image atau repo.
3. **Rotasi terjadwal** dan segera setelah dugaan bocor; aplikasi mendukung penggantian tanpa downtime (dua secret aktif).
4. **Pemindaian secret** di pre-commit dan CI; temuan bocor dianggap insiden dan secret dicabut.
5. Catatan proyek hanya menyebut **nama variabel**, tidak nilainya (H11).
6. Secret per lingkungan berbeda; secret produksi tidak ada di lingkungan lain.

### Akses ke database dan sistem pendukung
| Hal | Aturan |
|---|---|
| Akun aplikasi | Satu akun per layanan, hak minimal (tabel dan operasi yang perlu), bukan owner skema |
| Migrasi skema | Akun terpisah, hanya dipakai saat migrasi |
| Pelaporan | Akun baca-saja atau replika |
| Akses manusia | Akun individu, melalui bastion, dengan persetujuan, durasi terbatas, sesi dicatat |
| Cache dan broker | Akun atau ACL per layanan, izin per antrean atau namespace ([[Backend - message broker - memilih memakai dan mengamankan]], [[Backend - mengapa dan bagaimana meng-cache dengan aman]]) |
| Pihak ketiga | Akun khusus, masa berlaku, hak minimal, dicabut saat selesai |

### Akses staf dan siklus hidup identitas
- Joiner, mover, leaver: akses diberi berdasarkan peran, ditinjau berkala, dicabut segera saat keluar atau pindah.
- Akses istimewa (admin) terpisah dari akun harian, dengan MFA dan pencatatan sesi.
- Tinjau hak akses berkala dan catat sebagai bukti kontrol ([[ISO 27001 2022 Annex A kontrol]]).
- Pemisahan tugas untuk aksi kritis (yang mengajukan bukan yang menyetujui).

### Audit dan deteksi
Catat login, kegagalan, perubahan hak, penggunaan hak istimewa, akses data sensitif, dan penolakan otorisasi dengan id korelasi dan tanpa PII atau token ([[Backend - keamanan aplikasi dan sistem]]). Alarm untuk anomali: banyak gagal login, login dari lokasi tak lazim, lonjakan 403, penggunaan kredensial layanan dari tempat tak terduga.

### Anti-pattern
Otorisasi hanya di UI atau gateway; kepercayaan pada id di URL tanpa cek kepemilikan; peran admin untuk semua; kredensial layanan bersama dan abadi; secret di repo, image, atau log; JWT tanpa verifikasi `aud` dan algoritma; membuat sistem login dan sandi sendiri; tidak ada pencabutan akses saat staf keluar; akun database aplikasi berhak owner.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| BOLA/IDOR adalah API1:2023 pada OWASP API Security Top 10, "sangat umum" (diubah dari "paling sering") | dikoreksi | https://api-security.owasp.org/editions/2023/en/0xa1-broken-object-level-authorization |
| ID acak bukan otorisasi: OWASP hanya menyarankan GUID acak sebagai tambahan, di samping cek akses per objek | cocok | https://api-security.owasp.org/editions/2023/en/0xa1-broken-object-level-authorization |
| PKCE wajib untuk klien publik, dianjurkan untuk klien rahasia (diperjelas) | dikoreksi | https://www.rfc-editor.org/rfc/rfc9700.html |
| Implicit flow tidak boleh dipakai (SHOULD NOT) menurut OAuth 2.0 Security BCP | cocok | https://www.rfc-editor.org/rfc/rfc9700.html |
| Refresh token klien publik harus dirotasi atau sender-constrained | cocok | https://www.rfc-editor.org/rfc/rfc9700.html |
| JWT: tetapkan algoritma yang diterima, none hanya bila diminta eksplisit, validasi iss dan aud | cocok | https://www.rfc-editor.org/rfc/rfc8725.html |
| JWT: exp wajib ditolak bila lewat, nbf ditolak bila belum waktunya | cocok | https://www.rfc-editor.org/rfc/rfc7519.html |
| Sesi: cookie Secure, HttpOnly, SameSite; ID sesi diganti setelah login; timeout idle dan absolut di server | cocok | https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html |
| OIDC/IdP, MFA tahan phishing, client credentials, mTLS antar-layanan, kunci API, RBAC/ABAC | tak terverifikasi | (acuan umum; cek OpenID Connect Core, NIST SP 800-63B, dan dokumentasi produk yang dipakai) |

## Verifikasi (2026-11-05)
Klaim yang dikutip dicek ke sumber resmi atau sumber sekunder yang konsisten. Isi praktik umum dalam catatan ditulis dari praktik umum, bukan dikutip dari standar.
- ISO/IEC 27001:2022: https://www.kiwa.com/en/news/changes--to-isoiec-270012022/ (sumber sekunder yang konsisten)
- OWASP Top 10:2025 (A01 Broken Access Control di peringkat pertama) - sumber sekunder: https://owasp.org/Top10/ (halaman resmi belum dibuka langsung)
- OWASP API Security Top 10 2023 (BOLA, BFLA, SSRF sebagai API7) - sumber sekunder: https://apisecurity.io/owasp-api-security-top-10/
- NIST SP 800-63B Rev. 4 (final 2025): https://csrc.nist.gov/pubs/sp/800/63/b/4/final
