---
node_id: met-devops-keamanan-cloud-rantai-pasok
node_para: resource
title: DevOps - keamanan cloud dan rantai pasok perangkat lunak
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: belum
summary: Mengamankan cloud dan rantai pasok: IAM hak minimal, peran lawan kunci panjang, rahasia dan KMS, segmentasi, log audit, postur, kerentanan, SBOM, tanda tangan, SLSA, CI/CD aman, dan respons insiden.
part_of: [DevOps cloud container dan IaC]
relates: [Backend - keamanan aplikasi dan sistem, Backend - keamanan data - klasifikasi enkripsi kunci dan siklus hidup, Backend - keamanan komunikasi data koneksi dan jaringan, Backend - autentikasi otorisasi secret dan akses layanan, Git - keamanan repo - secret rantai pasok tanda tangan dan cadangan, Secure SDLC - keamanan dalam siklus pengembangan, Audit TI - program audit ringkas per domain, CI-CD dan manajemen rilis, BCP dan DR (BIA RTO-RPO strategi latihan), DBA - backup restore PITR dan uji pemulihan, DBA - respons insiden database dan pemulihan, Metode zona jaringan dan lapis gateway, IT compliance, DevOps - container OCI image registry dan hardening, DevOps - Kubernetes objek inti keamanan dan kapan jangan dipakai, DevOps - Infrastructure as Code state modul dan drift, DevOps - pelaksanaan CI-CD dan GitOps, DevOps - fondasi cloud landing zone IAM jaringan dan biaya, DevOps - implementasi observabilitas (metrik log trace SLO on-call)]
---
## Inti
- **Kunci bocor lebih berbahaya daripada server diretas**: kredensial dengan hak luas bisa membangun, menghapus, atau mengeksfiltrasi lewat API.
- **Identitas adalah perimeter**: manusia lewat federasi dan MFA, beban kerja lewat peran sementara; kunci jangka panjang hanya pengecualian tercatat.
- **Hak minimal adalah proses**, bukan konfigurasi sekali: mulai dari yang cukup, persempit dari pemakaian nyata.
- **Log kontrol plane aktif di semua akun**, dikirim ke akun terpisah, dan tak bisa diubah pihak yang dicatat.
- **Rantai pasok seperti kode produksi**: dependensi dan image dipin, artefak ditandatangani, provenance diverifikasi (RULES H12).
- **Pipeline CI/CD target bernilai tinggi**: token berumur pendek, izin minimal, aksi pihak ketiga dipin.
- Gerbang empat domain (RULES H15) tetap berlaku; catatan ini menambah lapisan platform.

## Detail
### Pembagian dengan catatan lain
| Topik | Ada di | Catatan ini membahas |
|---|---|---|
| Validasi input, injeksi, hardening proses | [[Backend - keamanan aplikasi dan sistem]] | Hardening host, image, runtime di sisi platform |
| Enkripsi data, tokenisasi, PII | [[Backend - keamanan data - klasifikasi enkripsi kunci dan siklus hidup]] | Pengelolaan kunci (KMS) dan enkripsi at-rest lapisan cloud |
| TLS, mTLS, zona, egress | [[Backend - keamanan komunikasi data koneksi dan jaringan]] | Segmentasi jaringan cloud dan kontrol egress |
| OIDC, token, RBAC aplikasi | [[Backend - autentikasi otorisasi secret dan akses layanan]] | IAM cloud untuk manusia dan beban kerja |
| Secret di repo, hook, tanda tangan commit | [[Git - keamanan repo - secret rantai pasok tanda tangan dan cadangan]] | Secret di CI dan di runtime |
| SAST, SCA, DAST, gerbang rilis | [[Secure SDLC - keamanan dalam siklus pengembangan]] | Rantai pasok artefak dan provenance |
| Cara audit domain cloud | [[Audit TI - program audit ringkas per domain]] | Bukti teknis yang bisa disiapkan untuk auditor |

### IAM
| Praktik | Isi | Catatan |
|---|---|---|
| Federasi untuk manusia | Login lewat penyedia identitas pusat, kredensial sementara, MFA tahan phishing bila tersedia | Tidak ada akun lokal berpassword di cloud selain akun darurat |
| Peran untuk beban kerja | Peran terikat ke komputasi (VM, pod, fungsi); kredensial dikirim platform | Untuk CI di luar cloud, pakai federasi token OIDC alih-alih kunci statis |
| Kunci jangka panjang | Hanya bila tak ada alternatif; satu pemilik, rotasi terjadwal, alarm bila dipakai dari lokasi tak lazim | Daftarkan di inventaris; hapus saat pemilik pergi |
| Hak minimal | Aksi spesifik, sumber daya spesifik, kondisi (mis. wajib TLS, sumber jaringan) | Kebijakan terkelola bawaan penyedia biasanya terlalu luas untuk produksi |
| Pagar pengaman multi-akun | Kebijakan tingkat organisasi yang membatasi apa yang boleh dilakukan akun anggota | Pagar tidak memberi hak; hak tetap lewat kebijakan identitas atau sumber daya |
| Batas delegasi | Batas hak maksimum bagi pembuat peran di dalam akun | Mencegah eskalasi hak lewat pembuatan peran baru |
| Tinjauan akses | Kuartalan: pengguna, peran, kunci, akses lintas akun dan publik; hapus yang tidak terpakai | Pakai data "terakhir dipakai" dan alat analisis akses penyedia |
| Akun root atau pemilik langganan | Dikunci, MFA, tanpa kunci akses, dipakai hanya untuk tugas yang memang wajib | Pemulihan darurat diuji dan dicatat |
| Pemisahan tugas | Yang menulis IaC tidak otomatis boleh menyetujui dan menerapkan ke produksi | Selaras kontrol di [[CI-CD dan manajemen rilis]] |

Contoh kebijakan hak minimal (ilustratif; nama dan sintaks bergantung penyedia):

```json
{
  "Effect": "Allow",
  "Action": ["objectstore:GetObject"],
  "Resource": "arn:partition:objectstore:::bucket-laporan-contoh/harian/*",
  "Condition": { "Bool": { "transport:secure": "true" } }
}
```

Perhatikan: aksi dan sumber daya dipersempit, ada kondisi, dan tidak ada wildcard di aksi.

### Rahasia, KMS, dan enkripsi
- **Rahasia di brankas, bukan di kode, image, variabel lingkungan CI yang terbaca semua orang, atau IaC** (RULES H11). Beban kerja mengambil rahasia saat jalan lewat identitasnya; rotasi otomatis bila didukung.
- **Enkripsi amplop:** KMS menyimpan kunci tingkat atas; data dienkripsi dengan kunci data yang dibungkus kunci tersebut. Hasilnya, akses ke data dan akses ke kunci dapat diatur terpisah dan setiap pemakaian kunci tercatat di log audit.
- **Kunci terkelola pelanggan lawan terkelola penyedia:** kunci terkelola pelanggan memberi kontrol siklus hidup dan kebijakan kunci, dengan harga tanggung jawab operasional. Pilih per klasifikasi data, bukan seragam.
- **Konteks enkripsi** (pasangan kunci-nilai yang ikut diautentikasi) membantu membatasi dan melacak pemakaian kunci.
- Pisahkan peran **administrator kunci** dari peran **pemakai kunci**. Backup dienkripsi dan kuncinya tidak boleh hanya berada di akun yang sama dengan data yang dilindungi ([[DBA - backup restore PITR dan uji pemulihan]]).
- Enkripsi in-transit: TLS di semua jalur, termasuk antar layanan internal; lihat [[Backend - keamanan komunikasi data koneksi dan jaringan]]. Jangan menulis kriptografi sendiri (RULES H13).

### Segmentasi jaringan dan egress
| Lapisan | Praktik |
|---|---|
| Akun atau langganan | Pisahkan produksi, non-produksi, keamanan/log, dan jaringan bersama; blast radius mengikuti batas akun |
| Jaringan | Subnet publik hanya untuk titik masuk (load balancer, gateway); aplikasi dan data di subnet privat |
| Aturan | Default deny; aturan per sumber dan port; hindari aturan terbuka ke seluruh internet untuk port manajemen |
| Layanan terkelola | Akses lewat endpoint privat bila ada, bukan rute internet |
| Egress | Default deny keluar dari beban kerja sensitif; daftar putih tujuan lewat proxy atau firewall; log aliran keluar |
| Akses manajemen | Lewat bastion atau sesi terkelola dengan rekaman, bukan SSH terbuka; akses just-in-time untuk produksi |

Egress terbuka adalah jalur utama eksfiltrasi dan komunikasi komando penyerang; di sistem uang, tujuan keluar (bank, switching, penyedia notifikasi) biasanya sedikit dan bisa didaftar putih. Pola zona: [[Metode zona jaringan dan lapis gateway]].

### Pencatatan audit dan retensi
| Sumber | Menjawab | Praktik |
|---|---|---|
| Log kontrol plane cloud | Siapa memanggil API apa, atas sumber daya apa, kapan | Aktif di seluruh akun dan wilayah; kirim ke akun log terpisah; validasi integritas bila disediakan |
| Log akses data (objek, kunci, database) | Siapa membaca data sensitif | Aktifkan selektif untuk data klasifikasi tinggi; perhatikan volume dan biaya |
| Log aliran jaringan | Siapa bicara dengan siapa | Untuk investigasi dan deteksi egress tak lazim |
| Log audit Kubernetes dan identitas | Perubahan klaster, login, perubahan peran | Hubungkan ke [[DevOps - Kubernetes objek inti keamanan dan kapan jangan dipakai]] |
| Log pipeline | Siapa menjalankan apa yang masuk produksi | Selaras jejak rilis |

- **Retensi:** riwayat bawaan layanan biasanya pendek dan hanya sebagian jenis kejadian; simpan salinan jangka panjang di penyimpanan immutable sesuai kebutuhan forensik dan audit. Lamanya mengikuti kebijakan retensi dan regulasi yang berlaku, dibaca dari catatan kepatuhan ([[IT compliance]]), bukan dari angka di catatan ini.
- **Log audit tidak boleh berisi PII atau secret** (RULES H11). Lihat praktik log di [[DevOps - implementasi observabilitas (metrik log trace SLO on-call)]].
- **Alarm pada kejadian berisiko:** login root, perubahan kebijakan IAM, penonaktifan pencatatan, perubahan kebijakan kunci, pembuatan kunci akses baru, pembukaan akses publik pada penyimpanan.

### Manajemen postur (CSPM secara konseptual)
CSPM adalah praktik (dan kategori alat) yang terus-menerus membandingkan konfigurasi cloud nyata dengan baseline: penyimpanan publik, port terbuka, enkripsi mati, pencatatan mati, akses berlebih. Nilainya di tiga hal: inventaris aset yang akurat, deteksi penyimpangan, dan prioritas berbasis risiko.
- Cegah di hulu: kebijakan sebagai kode yang memblokir konfigurasi buruk saat peninjauan IaC ([[DevOps - Infrastructure as Code state modul dan drift]]); deteksi di hilir menangkap yang lolos atau diubah manual.
- Penyimpangan akibat perubahan manual (drift) ditangani sebagai temuan: perbaiki di IaC, bukan menambal konsol.
- Temuan punya pemilik, tenggat menurut keparahan, dan pengecualian tertulis dengan masa berlaku.

### Kerentanan image dan host
| Objek | Praktik |
|---|---|
| Image kontainer | Pindai saat build dan terjadwal di registri (kerentanan baru muncul setelah build); basis image minimal; pengguna non-root; lihat [[DevOps - container OCI image registry dan hardening]] |
| Host dan node | Image host standar yang dibangun ulang berkala; tambal lewat penggantian, bukan SSH ke server; akses shell minimal |
| Dependensi aplikasi | SCA di CI; kebijakan umur dan pin ([[Secure SDLC - keamanan dalam siklus pengembangan]]) |
| Prioritas | Keparahan, ketersediaan eksploit, keterpaparan (internet atau internal), dan jalur kode yang benar-benar terpakai; bukan sekadar skor |
| Tenggat | Ditetapkan per tingkat keparahan dan keterpaparan; pengecualian tertulis, berpemilik, dan berbatas waktu |

Menyematkan image ke digest memberi reproduktibilitas tetapi berarti menolak pembaruan keamanan otomatis; imbangi dengan otomasi yang membuka usulan pembaruan terjadwal sehingga ada jejak tinjauan.

### Rantai pasok perangkat lunak
| Kontrol | Fungsi | Praktik |
|---|---|---|
| Pin dependensi | Build yang sama menghasilkan masukan yang sama | Versi persis, lockfile, instalasi terkunci di CI, rilis berumur 14 hari ke atas, skrip instalasi mati (RULES H12) |
| Pin image dan aksi CI | Tag bisa dipindah; digest dan SHA tidak | Dasar image dipin ke digest; aksi CI pihak ketiga dipin ke SHA penuh dan diverifikasi berasal dari repositori yang dimaksud |
| SBOM | Daftar komponen yang menyusun artefak | Hasilkan saat build, simpan bersama artefak, dan pakai untuk menjawab "apakah kita terdampak" saat kerentanan baru diumumkan; format terbuka yang umum adalah SPDX dan CycloneDX |
| Penandatanganan artefak | Membuktikan artefak ini dibuat oleh pipeline kita dan tidak diubah | Tanda tangan identitas (tanpa kunci jangka panjang) atau kunci di KMS; pemverifikasi mengecek identitas penanda dan penerbit |
| Provenance | Catatan bagaimana, di mana, dan dari apa artefak dibangun | Dihasilkan platform build, ditandatangani, diverifikasi di gerbang deploy |
| Gerbang deploy | Menolak artefak tak dikenal | Admission control atau pemeriksaan pipeline: hanya digest yang tertanda tangan dan lolos kebijakan |
| Registri privat dan mirror | Mengurangi risiko paket hilang atau diracun | Sumber dependensi yang diizinkan terdaftar; paket internal memakai namespace terlindung agar tidak tertimpa paket publik bernama sama |

**SLSA** (Supply-chain Levels for Software Artifacts) adalah kerangka tingkat kematangan. Pada spesifikasi v1.0 jalur Build: L1 provenance ada (boleh tidak lengkap atau tak bertanda tangan), L2 build di platform terhosting dengan provenance bertanda tangan, L3 build terisolasi antarjalankan dan materi penandatanganan tak terjangkau langkah buatan pengguna. Mulai dari L1 lalu naik; jangan mengklaim tingkat tanpa memverifikasi provenance di sisi konsumen. Halaman spesifikasi menyebut v1.2 sebagai versi terkini; cek tingkat pada versi yang berlaku saat dipakai.

**Sigstore** menyediakan penandatanganan tanpa kunci jangka panjang: kunci sementara, sertifikat berumur pendek yang mengikat identitas penanda (dari token OIDC), dan catatan di log transparansi yang hanya bisa ditambah. Verifikasi mensyaratkan identitas penanda dan penerbit yang diharapkan, bukan sekadar "ada tanda tangan". Ilustrasi (tanpa nilai nyata):

```sh
# tanda tangan artefak (identitas berasal dari token OIDC pipeline)
cosign sign <registri>/<image>@sha256:<digest>

# verifikasi: identitas penanda dan penerbit WAJIB sesuai ekspektasi
cosign verify <registri>/<image>@sha256:<digest> \
  --certificate-identity=<identitas-pipeline> \
  --certificate-oidc-issuer=<penerbit-oidc>
```

**NIST SSDF (SP 800-218)** memetakan praktik pengembangan aman dalam empat kelompok: menyiapkan organisasi, melindungi perangkat lunak, memproduksi perangkat lunak yang aman, dan merespons kerentanan. Berguna sebagai daftar periksa tingkat organisasi; padanan operasional ada di [[Secure SDLC - keamanan dalam siklus pengembangan]].

### Keamanan CI/CD
Contoh pipeline (ilustratif, sintaks bergantung platform):

```yaml
permissions:
  contents: read          # default read-only
jobs:
  build:
    permissions:
      id-token: write     # hanya job ini yang boleh meminta token OIDC
      contents: read
    steps:
      - uses: contoh/aksi@<sha-penuh-40-karakter>   # dipin SHA, bukan tag
      - run: npm ci       # instalasi terkunci (RULES H12)
```

| Risiko | Kontrol |
|---|---|
| Token dengan hak berlebih | Izin default hanya-baca; naikkan per job; token berumur pendek |
| Kredensial statis cloud di variabel CI | Federasi OIDC ke peran cloud dengan kondisi repositori, cabang, dan lingkungan |
| Aksi atau plugin pihak ketiga dimanipulasi | Pin SHA penuh, tinjau pembaruan, daftar putih sumber |
| Injeksi lewat masukan tak tepercaya (judul PR, nama cabang) | Jangan menyisipkan masukan itu langsung ke skrip shell; teruskan sebagai variabel dan kutip |
| PR dari fork menjalankan kode dengan rahasia | Jangan beri rahasia pada job yang menjalankan kode dari fork |
| Rahasia muncul di log | Masking, jangan membungkus rahasia dalam JSON atau YAML, dan bila bocor: cabut dan putar rahasia, hapus log |
| Runner bersama atau persisten | Runner efemeral per job; pisahkan runner produksi; jangan beri runner jaringan luas |
| Cabang dan lingkungan produksi | Perlindungan cabang, persetujuan lingkungan, pemisahan tugas ([[CI-CD dan manajemen rilis]], [[DevOps - pelaksanaan CI-CD dan GitOps]]) |
| Perubahan pipeline itu sendiri | Berkas pipeline dalam kepemilikan kode (code owner) dan wajib ditinjau |

### Perlindungan runtime
- **Kontainer dan klaster:** pengguna non-root, filesystem root hanya-baca, hak istimewa dibuang, profil syscall bawaan, kebijakan admission untuk menolak pod berhak lebih; lihat [[DevOps - Kubernetes objek inti keamanan dan kapan jangan dipakai]].
- **Deteksi perilaku:** sinyal proses, jaringan, dan berkas yang tidak lazim pada host dan kontainer (shell terbuka di pod produksi, koneksi keluar ke tujuan baru, penulisan ke jalur biner).
- **Metadata layanan dan kredensial instans:** gunakan versi yang membutuhkan token sesi dan batasi akses dari kontainer, karena SSRF yang mencapai endpoint metadata adalah jalur klasik pencurian kredensial peran ([[Backend - keamanan aplikasi dan sistem]]).
- **WAF dan perlindungan DoS** di tepi: [[Backend - keamanan komunikasi data koneksi dan jaringan]].
- **Patch lewat penggantian:** infrastruktur imutabel; instance yang menyimpang diganti, bukan diperbaiki dengan tangan.

### Respons insiden di cloud
| Fase | Praktik khas cloud |
|---|---|
| Persiapan | Akun forensik dan keamanan terpisah, peran darurat dengan akses baca luas yang dijaga ketat, log aktif dan tak bisa diubah, runbook per skenario, kontak penyedia dan regulator |
| Deteksi | Alarm kejadian berisiko pada log kontrol plane, temuan CSPM, anomali biaya mendadak (penambangan kripto atau eksfiltrasi), peringatan dari penyedia |
| Pembatasan | Cabut atau nonaktifkan kredensial dan sesi yang dicurigai, tempelkan kebijakan penolakan pada identitas, isolasi instans lewat grup keamanan (jangan matikan dulu bila perlu bukti memori), putar rahasia terdampak |
| Pemberantasan | Bangun ulang dari IaC dan image bersih, bukan membersihkan di tempat; periksa persistensi (peran baru, kunci baru, pemicu terjadwal, akses lintas akun) |
| Pemulihan | Pulihkan dari backup bersih ([[DBA - respons insiden database dan pemulihan]]), verifikasi integritas sebelum membuka layanan |
| Pascainsiden | Post-mortem tanpa menyalahkan ([[DevOps - implementasi observabilitas (metrik log trace SLO on-call)]]), perbaiki celah di IaC dan kebijakan |

Jaga bukti: ambil snapshot volume dan salin log ke penyimpanan terpisah sebelum bangun ulang. Kewajiban pelaporan insiden dan data pribadi dibaca dari catatan regulasi yang `verified`, bukan dari ingatan ([[IT compliance]]). Untuk kerangka siklus respons, NIST menerbitkan SP 800-61 Rev. 3 (April 2025) yang menggantikan Rev. 2.

### Anti-pattern
- Kunci akses pengembang atau CI berumur tahunan dengan hak admin.
- Satu akun cloud untuk semua lingkungan; log audit disimpan di akun yang sama dengan yang diretas.
- Penyimpanan objek atau snapshot dibuka publik "sementara" lalu terlupa.
- Memindai kerentanan sekali saat build, lalu tidak pernah lagi.
- Tag mutabel (`latest`, tag versi aksi CI) dianggap sebagai pin.
- Tanda tangan yang tidak pernah diverifikasi: menandatangani tanpa gerbang yang menolak artefak tak bertanda tangan sama dengan tidak menandatangani.
- Mengklaim "patuh SLSA" atau "ada SBOM" tanpa dipakai untuk keputusan apa pun.
- Pengecualian keamanan tanpa pemilik dan tanpa tanggal kedaluwarsa.
- Rahasia di variabel lingkungan dalam manifes IaC yang masuk repositori.

### Kapan jangan
- Jangan mengejar SLSA L3 atau admission control penuh untuk layanan internal berisiko rendah sebelum dasar-dasar beres: federasi, log audit, pin, pemindaian.
- Jangan menyalakan pencatatan akses data pada semua objek tanpa menghitung volume dan biaya; pilih data klasifikasi tinggi.
- Jangan menandatangani artefak tanpa menyiapkan sisi verifikasi dan proses rotasi atau pencabutan identitas penanda.
- Jangan memakai egress default deny di seluruh lingkungan sekaligus; mulai dari mode catat, pelajari tujuan nyata, lalu blokir bertahap.

### Daftar periksa ringkas per layanan
- [ ] Tidak ada kunci akses jangka panjang; bila ada, tercatat dengan pemilik dan jadwal rotasi
- [ ] Peran beban kerja hak minimal, ditinjau dalam kuartal ini
- [ ] Log kontrol plane aktif, terkirim ke akun log, retensi sesuai kebijakan
- [ ] Rahasia dari brankas; tidak ada rahasia di repo, image, atau log
- [ ] Egress dan ingress terdokumentasi dan dibatasi
- [ ] Image dan dependensi dipin, dipindai, punya SBOM
- [ ] Artefak produksi ditandatangani dan diverifikasi di gerbang deploy
- [ ] Pipeline: izin minimal, aksi dipin, tanpa kredensial statis
- [ ] Runbook insiden cloud ada dan pernah dilatih

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| IAM: manusia lewat federasi dan kredensial sementara; beban kerja memakai peran; MFA (tahan phishing bila memungkinkan); kunci jangka panjang hanya bila perlu; hak minimal; tinjau dan hapus yang tidak terpakai; kondisi pada kebijakan; pagar multi-akun (SCP) tidak memberi hak; batas hak untuk delegasi | cocok | https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html (diakses 2026-11-03) |
| Log kontrol plane mencatat siapa, aksi apa, sumber daya apa, kapan; riwayat bawaan 90 hari untuk kejadian manajemen; penyimpanan jangka panjang lewat trail atau data store dengan retensi yang dipilih | cocok | https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-user-guide.html (diakses 2026-11-03) |
| Kunci KMS di puncak hierarki, kunci data dilindungi kunci KMS, konteks enkripsi ikut diautentikasi dan masuk log audit, kunci terkelola pelanggan versus terkelola penyedia | cocok | https://docs.aws.amazon.com/kms/latest/cryptographic-details/basic-concepts.html (diakses 2026-11-03) |
| SLSA v1.0 Build L1 sampai L3 sebagaimana diringkas | cocok untuk v1.0; halaman itu berstatus retired dan menyebut v1.2 sebagai terkini; rincian v1.2 tak dibaca | https://slsa.dev/spec/v1.0/levels (diakses 2026-11-03) |
| Provenance SLSA: pernyataan bertanda tangan tentang cara artefak dibuat; builder id penentu utama tingkat Build; parameter eksternal tak tepercaya dan harus diverifikasi | cocok untuk v1.0 | https://slsa.dev/spec/v1.0/provenance (diakses 2026-11-03) |
| Sigstore: cosign, Fulcio (sertifikat berumur pendek dari identitas OIDC), Rekor (log transparansi append-only), penandatanganan tanpa kunci jangka panjang | cocok | https://docs.sigstore.dev/about/overview/ (diakses 2026-11-03) |
| Verifikasi cosign tanpa kunci memakai flag identitas sertifikat dan penerbit OIDC | cocok (semua contoh di halaman memakai keduanya; halaman tidak menyatakan eksplisit bahwa keduanya wajib) | https://docs.sigstore.dev/cosign/verifying/verify/ (diakses 2026-11-03) |
| Verifikasi cosign pada referensi image berbentuk digest | tak terverifikasi (halaman tidak menyatakan eksplisit; contoh digest di atas ilustratif, uji di lingkungan sendiri) | https://docs.sigstore.dev/cosign/verifying/verify/ |
| SPDX standar terbuka SBOM, berstatus ISO/IEC 5962:2021 | cocok | https://spdx.dev/about/overview/ (diakses 2026-11-03) |
| CycloneDX: spesifikasi BOM modular dari OWASP dan Ecma, standar ECMA-424 | cocok | https://cyclonedx.org/specification/overview/ (diakses 2026-11-03) |
| NIST SP 800-218 SSDF v1.1 (Februari 2022); empat kelompok praktik PO, PS, PW, RV | cocok (kelompok dari halaman proyek SSDF; halaman publikasi tidak merincinya) | https://csrc.nist.gov/pubs/sp/800/218/final ; https://csrc.nist.gov/projects/ssdf |
| NIST SP 800-61 Rev. 3 terbit April 2025, menggantikan Rev. 2 | cocok | https://csrc.nist.gov/pubs/sp/800/61/r3/final (diakses 2026-11-03) |
| Hardening CI: pin aksi ke SHA penuh, izin token minimal dengan default hanya-baca, OIDC ke penyedia cloud, penanganan rahasia di log (cabut dan putar bila bocor) | cocok | https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions (diakses 2026-11-03) |
| Pin image ke digest memberi reproduktibilitas tetapi menolak pembaruan keamanan otomatis; imbangi dengan otomasi pembaruan | cocok | https://docs.docker.com/build/building/best-practices/ (diakses 2026-11-03) |
| Konsep CSPM, egress default deny, endpoint metadata dan SSRF, runtime protection, fase respons insiden cloud, jebakan umum, daftar periksa | praktik umum, bukan klaim sumber | - |
| Kewajiban retensi log dan pelaporan insiden menurut regulasi Indonesia | tak dikutip; dirujuk ke catatan regulasi (cek `verified` di sana) | [[IT compliance]] |

Catatan ini adalah rujukan metode, bukan nasihat hukum, pernyataan kepatuhan, atau keputusan rilis.

## Verifikasi (2026-11-05): belum
ISO/IEC 5962:2021 (SPDX), NIST SP 800-218 v1.1, dan NIST SP 800-61 Rev. 3 sudah cocok. Rujukan 'OWASP dan Ecma' dan 'NIST menerbitkan SP 800-6...' belum jelas dan belum dicek.
Status `verified` tetap belum sampai alasan ini tertutup.

## Verifikasi (2026-11-06): pembaruan
Pembaruan (2026-11-06): OWASP Top 10 2025 A03 'Software Supply Chain Failures' dan OWASP SCVS (v1.0, Juni 2020) cocok. Standar Ecma yang relevan untuk SBOM adalah ECMA-424 (CycloneDX), bukan ECMA-404 (JSON). Klaim lain belum dicek.

## Verifikasi (2026-11-06): pembaruan lanjutan
Pembaruan (2026-11-06): klaim yang kini didukung:
- SLSA: halaman spesifikasi menyatakan v1.2 sebagai versi terkini dan v1.0 berstatus retired; ringkasan Build L1 sampai L3 pada v1.0 cocok (https://slsa.dev/spec/ ; https://slsa.dev/spec/v1.0/levels).
- IMDSv2: sesi berbasis token; dengan token wajib, permintaan tanpa token atau dengan token kedaluwarsa ditolak (401); hop limit bawaan respons PUT adalah 1 (https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/configuring-instance-metadata-service.html). Alasan SSRF hanya dirujuk halaman itu ke blog AWS; isi blog belum dibuka.
- GitHub Actions: untuk ekspresi di skrip inline, gunakan variabel lingkungan perantara agar masukan (mis. judul PR) tidak menjadi perintah; pull_request_target berisiko bila dipakai untuk checkout kode tak tepercaya, dan sebaiknya dihindari bila tidak perlu; runner self-hosted tidak dijamin efemeral dan sebaiknya tidak dipakai untuk repositori publik (https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions).
- Penandatanganan dengan digest: contoh `cosign sign` memakai referensi image@sha256 (https://docs.sigstore.dev/cosign/signing/signing_with_containers/).

Pembaruan (2026-11-06): yang masih belum:
- `cosign verify` dengan referensi digest belum terkonfirmasi: halaman verifikasi (https://docs.sigstore.dev/cosign/verifying/verify/) hanya memakai `<image URI>` dan tidak menunjukkan contoh digest.
- Flag identitas (`--certificate-identity`, `--certificate-oidc-issuer`) wajib: halaman hanya memakai flag itu dalam contoh identity-based tanpa menyatakan wajib.
- Konsep CSPM, egress default deny, runtime, fase respons insiden cloud, dan akun forensik belum punya rujukan standar; catatan sudah menandainya sebagai praktik umum.
- Status `verified` tetap belum.

## Verifikasi (2026-11-06): pembaruan lanjutan (3)
Pembaruan (2026-11-06): verifikasi cosign dengan referensi digest kini didukung contoh resmi: halaman "Signing Other Types" memakai `cosign verify --key cosign.pub <registri>/<artefak>@sha256:<digest>`. Halaman verifikasi utama hanya memakai contoh tag; `--certificate-identity` dan `--certificate-oidc-issuer` muncul pada verifikasi berbasis identitas, tetapi tidak dinyatakan wajib, dan contoh berbasis kunci tidak memakainya. Klaim catatan bahwa verifikasi "mensyaratkan" identitas penanda dan penerbit belum terbukti sebagai kewajiban. `verified` tetap belum.

| Klaim | Hasil | Sumber |
|---|---|---|
| `cosign verify` dengan referensi digest (image@sha256) | cocok (contoh berbasis kunci publik) | https://docs.sigstore.dev/cosign/signing/other_types/ |
| Flag identitas (`--certificate-identity`, `--certificate-oidc-issuer`) wajib | tidak didukung: tidak dinyatakan wajib | https://docs.sigstore.dev/cosign/verifying/verify/ |
| Contoh keyless CI dengan digest dan flag identitas | hanya dari hasil pencarian, belum dibuka | https://docs.sigstore.dev/quickstart/quickstart-ci/ |

## Status (2026-11-06)
Dilewati atas permintaan pemilik. Tetap `verified: belum` dan tidak dihapus: catatan ini masih dirujuk 9 catatan lain, jadi belum ada dasar penghapusan (aturan H24 mensyaratkan tidak ada keterkaitan sama sekali). Penghapusan hanya dilakukan setelah pemilik mengonfirmasi secara eksplisit.
