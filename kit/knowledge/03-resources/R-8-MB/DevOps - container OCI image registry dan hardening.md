---
node_id: met-devops-container
node_para: resource
title: Container (OCI) - image, Dockerfile, registry, pemindaian, dan hardening runtime
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-05
summary: Membangun dan menjalankan container: image berlapis, Dockerfile multi-stage non-root, tag lawan digest, registry, SBOM dan tanda tangan, hardening runtime, healthcheck, logging, dan kapan database jangan di container.
part_of: [DevOps cloud container dan IaC]
relates: [DevOps - platform engineering metrik DORA dan jalur emas, DevOps - Kubernetes objek inti keamanan dan kapan jangan dipakai, DevOps - pelaksanaan CI-CD dan GitOps, DevOps - keamanan cloud dan rantai pasok perangkat lunak, DevOps - implementasi observabilitas (metrik log trace SLO on-call), CI-CD dan manajemen rilis, Secure SDLC - keamanan dalam siklus pengembangan, Backend - keamanan aplikasi dan sistem, DBA - praktik per engine dan terkelola lawan self-hosted, DBA - backup restore PITR dan uji pemulihan, Git - keamanan repo - secret rantai pasok tanda tangan dan cadangan]
---
## Inti
- **Container adalah proses terisolasi, bukan mesin virtual mini**; ia berbagi kernel host, sehingga hardening runtime wajib.
- **Build sekali, tandai digest, promosikan.** Tag bisa dipindah, digest tidak; produksi memakai digest (RULES H12).
- **Dockerfile non-root, basis minimal, tanpa rahasia di lapis mana pun**: lapis yang pernah berisi rahasia tetap tersimpan. Rahasia build lewat secret mount, bukan `ARG` atau `ENV`.
- **Pindai, buat SBOM, tanda tangani, lalu verifikasi sebelum jalan**; pemindaian tanpa gerbang tidak mengubah apa pun.
- **Hardening runtime**: root filesystem hanya-baca, capability dibuang, tanpa privileged, ada batas memori dan CPU.
- **Database di container hanya setelah pertimbangan matang** ([[DBA - praktik per engine dan terkelola lawan self-hosted]]).

## Detail
### Konsep: OCI, image, dan lapis
Open Container Initiative (OCI) memelihara tiga spesifikasi: runtime (cara menjalankan bundle filesystem), image (manifes, arsip lapis filesystem, dan konfigurasi seperti perintah dan variabel lingkungan), dan distribution (API distribusi image). Karena standar ini, image yang dibangun satu alat dapat dijalankan runtime lain.

| Konsep | Penjelasan | Dampak praktik |
|---|---|---|
| Lapis (layer) | Setiap instruksi pembentuk filesystem menambah lapis; lapis bersifat baca-saja dan dibagi antar image | Lapis yang berisi rahasia tetap tersimpan walau dihapus di lapis berikutnya |
| Manifes dan config | Daftar lapis dan metadata (entrypoint, env, user) | Periksa `USER` dan `ENTRYPOINT` hasil build, bukan hanya Dockerfile |
| Digest | Hash isi image atau manifes | Identitas yang tak berubah; dasar promosi dan penandatanganan |
| Tag | Label yang bisa dipindahkan | Praktis untuk manusia, tidak untuk jaminan |
| Registry | Penyimpan dan distribusi image | Registry internal dengan kontrol akses dan retensi |

### Dockerfile yang baik
Contoh ilustratif (Node sebagai misal; prinsipnya sama untuk stack lain). Placeholder digest diganti dengan digest nyata hasil promosi tim.

```dockerfile
# Tahap build: alat lengkap, tidak ikut ke image akhir
FROM registry.example.internal/basis/node-build@sha256:<digest> AS build
WORKDIR /src
COPY package.json package-lock.json ./
RUN npm ci --ignore-scripts
COPY . .
RUN npm run build && npm prune --omit=dev

# Tahap akhir: basis minimal, tanpa kompilator dan shell bila memungkinkan
FROM registry.example.internal/basis/node-runtime@sha256:<digest>
WORKDIR /app
COPY --from=build --chown=10001:10001 /src/dist ./dist
COPY --from=build --chown=10001:10001 /src/node_modules ./node_modules
USER 10001:10001
EXPOSE 8080
ENTRYPOINT ["node", "dist/server.js"]
```

| Praktik | Alasan | Catatan |
|---|---|---|
| Multi-stage | Image akhir hanya berisi yang dibutuhkan, lebih kecil dan permukaan serangan lebih sempit | Dokumentasi Docker menganjurkannya |
| Basis minimal dan tepercaya | Lebih sedikit paket berarti lebih sedikit kerentanan; gunakan sumber resmi atau dikelola internal | Image "distroless" atau slim bila stack mendukung; pertimbangkan kemudahan debug |
| Pin digest basis | Build dapat diulang dan diaudit | Konsekuensinya update keamanan tidak otomatis; gunakan alat pembaruan otomatis yang membuat PR, dengan syarat umur rilis 14 hari sesuai H12 |
| Pengguna non-root | Eksploitasi di dalam container tidak otomatis menjadi root | Gunakan UID/GID eksplisit; jangan pakai sudo; pastikan kepemilikan berkas |
| Urutan lapis untuk cache | Salin berkas dependensi dan pasang dulu, kode sumber belakangan; yang jarang berubah di atas | `.dockerignore` agar konteks kecil dan cache tidak mudah batal |
| Tanpa rahasia di image | `ARG` dan `ENV` bertahan di image dan riwayatnya | Rahasia build lewat `RUN --mount=type=secret` dan `--secret` saat build |
| Instalasi terkunci dan skrip dimatikan | Sesuai H12 (`npm ci`, `ignore-scripts`) | Untuk stack lain padanannya: lockfile, hash dependensi, tanpa skrip pasca-pasang |
| Bentuk exec untuk `ENTRYPOINT` dan `CMD` | Bentuk shell tidak meneruskan sinyal ke proses utama | Agar penghentian rapi saat rolling update |
| Satu proses utama per container | Siklus hidup, log, dan skala jelas | Sidecar untuk fungsi pendukung |

### Tag lawan digest
| Aspek | Tag | Digest |
|---|---|---|
| Sifat | Dapat dipindahkan ke isi lain | Hash isi, tak berubah |
| Risiko | Pod yang start di waktu berbeda bisa menjalankan kode berbeda | Tidak ada, kecuali image dihapus |
| Keterbacaan | Tinggi | Rendah |
| Rekomendasi | Pakai untuk manusia dan rilis, bersama digest | Pakai di manifes produksi dan referensi promosi |

Bentuk umum referensi: `nama@sha256:<digest>` (atau tag plus digest; bila keduanya ada, yang dipakai untuk menarik image adalah digest). Dokumentasi Kubernetes menyarankan menghindari `latest` di produksi karena sulit dilacak dan dirollback. Jejak: simpan pemetaan versi ke digest di catatan rilis ([[CI-CD dan manajemen rilis]]).

### Registry
- **Registry internal atau terkelola**, privat, dengan autentikasi dan hak minimal: pipeline boleh mendorong, runtime hanya menarik, manusia membaca.
- **Retensi dan imutabilitas**: tag rilis tidak boleh ditimpa; image lama dibersihkan sesuai kebijakan tetapi artefak yang masih dipakai atau perlu rollback dipertahankan.
- **Replikasi dan ketersediaan**: registry adalah dependensi rilis dan pemulihan; pertimbangkan replika atau cache di wilayah yang sama ([[DevOps - keandalan dan DR di cloud]]).
- **Pindai dan kuarantina** image baru sebelum dapat ditarik oleh produksi ([[DevOps - keamanan cloud dan rantai pasok perangkat lunak]]).
- **Image basis dari publik** dicerminkan ke registry internal setelah diperiksa, bukan ditarik langsung saat build produksi.

### Pemindaian kerentanan, SBOM, dan penandatanganan
| Kontrol | Fungsi | Cara |
|---|---|---|
| Pemindaian kerentanan | Menemukan paket dengan CVE di image | Di pipeline dan berkala pada image yang sudah jalan (kerentanan baru muncul setelah build); gerbang pada tingkat keparahan yang disepakati |
| SBOM | Daftar komponen dalam image untuk inventaris dan respons cepat saat CVE baru muncul | BuildKit dapat menghasilkan SBOM format SPDX saat build (`--sbom=true` atau `--attest type=sbom`) dan melampirkannya sebagai attestation |
| Tanda tangan image | Membuktikan image berasal dari pipeline kita dan tidak diubah | Alat seperti cosign (Sigstore); mode keyless mengikat tanda tangan ke identitas OIDC dengan sertifikat berumur pendek dan jejak di log transparansi |
| Verifikasi | Menolak image tak bertanda tangan | Diterapkan di cluster oleh kebijakan admisi atau di pipeline; tanpa verifikasi tanda tangan tak berguna |
| Provenance | Catatan bagaimana dan dari apa image dibangun | Attestation build; detail di [[DevOps - keamanan cloud dan rantai pasok perangkat lunak]] |

Temuan pemindaian harus punya pemilik, tenggat, dan jalur pengecualian tertulis; menumpuk temuan tanpa tindak lanjut sama dengan tidak memindai. Kerentanan di paket yang tidak dipakai runtime paling mudah dihapus dengan basis lebih kecil. Standar NIST SP 800-190 (Application Container Security Guide, final September 2017) adalah rujukan untuk risiko image, registry, orkestrator, container, dan host; isi rincinya tidak terbaca lewat alat yang diizinkan di sesi ini (lihat Jejak verifikasi).

### Hardening runtime
| Kontrol | Tujuan | Padanan Docker | Padanan Kubernetes |
|---|---|---|---|
| Pengguna non-root | Kurangi dampak eksploitasi | `USER` atau `--user` | `securityContext.runAsUser`; `runAsNonRoot` (tak terverifikasi, lihat Jejak) |
| Filesystem root hanya-baca | Cegah penulisan malware atau perubahan konfigurasi | `--read-only` plus `--tmpfs` untuk direktori yang perlu ditulis | `securityContext.readOnlyRootFilesystem` plus `emptyDir` |
| Hapus capability | Batasi kekuatan root di dalam container | `--cap-drop ALL`, tambah hanya yang dibutuhkan | `securityContext.capabilities.drop` |
| Cegah eskalasi | Larang proses mendapat hak lebih | `--security-opt no-new-privileges` (tak diverifikasi) | `allowPrivilegeEscalation: false` |
| Seccomp | Batasi syscall | Profil default adalah allowlist; jangan dinonaktifkan (`unconfined`) | `seccompProfile` (tak terverifikasi rinci) |
| Tanpa privileged dan tanpa soket Docker | Mencegah lolos ke host | Jangan `--privileged`; jangan memasang soket daemon | Dilarang oleh Pod Security Standards tingkat baseline atau restricted |
| Batas sumber daya | Cegah satu container menghabiskan host | `--memory`, `--cpus`, `--pids-limit` | `resources.requests/limits` ([[DevOps - Kubernetes objek inti keamanan dan kapan jangan dipakai]]) |
| Jaringan dan egress | Kurangi gerakan lateral dan eksfiltrasi | Jaringan khusus, tanpa publish port tak perlu | NetworkPolicy dan kontrol egress |
| Daemon tak terekspos | Daemon biasanya butuh root; kendali daemon setara akses root host | Lindungi API daemon dengan TLS atau soket; pertimbangkan mode rootless | Runtime ditangani platform |

Dokumentasi keamanan Docker mencatat bahwa container dimulai dengan set capability terbatas (allowlist) dan menyarankan menghapus semua kecuali yang diperlukan proses. Menambah capability melemahkan isolasi.

### Healthcheck, logging, dan sinyal
- **Healthcheck**: Dockerfile punya instruksi `HEALTHCHECK` dan Docker menyediakan opsi interval, timeout, retries, dan start period. Di Kubernetes, kesehatan dinyatakan lewat probe di manifes ([[DevOps - Kubernetes objek inti keamanan dan kapan jangan dipakai]]); anggap instruksi Dockerfile tidak digunakan oleh Kubernetes (tak terverifikasi, cek ke versi yang dipakai) dan definisikan probe di manifes. Healthcheck harus ringan dan lokal; jangan memeriksa dependensi eksternal di liveness.
- **Logging**: tulis log ke stdout dan stderr sebagai aliran peristiwa, sesuai faktor 11 dua belas faktor; pengumpulan dan retensi dilakukan platform ([[DevOps - implementasi observabilitas (metrik log trace SLO on-call)]]). Jangan tulis log ke berkas di dalam container; jangan masukkan data sensitif atau PII (H11).
- **Sinyal**: gunakan bentuk exec agar SIGTERM sampai ke proses aplikasi; aplikasi menutup koneksi dan menyelesaikan permintaan sebelum keluar (disposability).

### Reprodusibilitas build
Tujuan realistis adalah build yang dapat diulang secara fungsional: input sama menghasilkan perilaku sama, dan promosi memakai artefak yang sama. Praktiknya: digest basis dipin, dependensi terkunci dan terverifikasi hash, tanpa pengambilan "versi terbaru" saat build, `.dockerignore` yang konsisten, versi alat build dipin di pipeline, dan satu build dipromosikan lintas lingkungan, tidak dibangun ulang per lingkungan. Reprodusibilitas bit-per-bit memerlukan upaya tambahan dan tidak diwajibkan di sini.

### Keselarasan dengan RULES H12 dan H11
| Aturan | Terapan di container |
|---|---|
| H12 versi dipin persis | Digest image basis, versi paket sistem yang dipasang (atau lapis basis yang dipin), lockfile aplikasi |
| H12 rilis berumur 14 hari ke atas | Tarik basis dan dependensi baru hanya setelah 14 hari sejak rilis, lewat PR pembaruan terkontrol; pengecualian tambalan keamanan kritis lewat jalur cepat tertulis |
| H12 skrip instalasi dimatikan | `ignore-scripts=true` pada npm; padanan di stack lain |
| H12 instalasi terkunci di CI | `npm ci` atau setara |
| H11 tanpa rahasia | Tidak ada rahasia di Dockerfile, `ARG`, `ENV`, konteks build, atau lapis; `.dockerignore` mengecualikan berkas kredensial |

### Container untuk database: kapan jangan
| Lingkungan | Pendapat |
|---|---|
| Dev dan uji, data sintetis | Cocok dan praktis |
| Produksi, data transaksi | Hati-hati: butuh penyimpanan persisten andal, backup dengan restore terbukti, HA, penalaan kinerja, dan operasi yang matang ([[DBA - praktik per engine dan terkelola lawan self-hosted]], [[DBA - backup restore PITR dan uji pemulihan]], [[DBA - replikasi high availability dan failover]]) |
| Tim tanpa DBA atau SRE berpengalaman | Gunakan layanan database terkelola |

Perubahan pada database produksi tetap tunduk pada gerbang H16 ([[Administrasi database (DBA)]]).

### Anti-pattern
| Anti-pattern | Akibat | Perbaikan |
|---|---|---|
| `FROM xxx:latest` | Build tak dapat diulang | Digest dipin |
| Berjalan sebagai root, `--privileged` | Pelarian ke host mudah | Non-root, hapus capability |
| Rahasia di `ENV` atau `COPY .env` | Bocor di lapis dan registry | Secret mount, rahasia saat runtime |
| Memasukkan alat debug, kompilator, dan SSH ke image produksi | Permukaan serangan luas | Multi-stage, image debug terpisah |
| Satu image gemuk untuk semua lingkungan dengan konfigurasi tertanam | Tak dapat dipromosikan | Konfigurasi dari luar |
| Pemindaian sekali di build lalu dilupakan | Kerentanan baru tak terlihat | Pindai ulang berkala |
| Memasang soket Docker ke container | Setara akses root host | Gunakan pembangun tanpa daemon atau layanan build terpisah |

### Kapan jangan
Jangan memakai container untuk beban yang butuh isolasi kuat dengan kernel berbeda tanpa sandbox tambahan. Jangan membangun image di produksi. Jangan memakai image publik tak diperiksa untuk sistem pembayaran. Jangan mengabaikan pembaruan basis karena digest dipin: pin harus disertai proses pembaruan.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| OCI memelihara spesifikasi runtime, image, dan distribution | cocok | https://opencontainers.org/about/overview/ |
| Multi-stage, pin versi dan digest (dengan konsekuensi tak ada pembaruan otomatis, disarankan alat seperti Dependabot), basis minimal, pengguna non-root dengan UID/GID eksplisit, `.dockerignore` | cocok | https://docs.docker.com/build/building/best-practices/ |
| Urutan lapis untuk cache, konteks build kecil, `.dockerignore` | cocok | https://docs.docker.com/build/cache/optimize/ |
| Rahasia build lewat secret mount dan `--secret`, bukan `ARG` atau `ENV` | cocok | https://docs.docker.com/build/building/secrets/ |
| Bentuk exec lawan shell (sinyal), `USER`, `HEALTHCHECK` ada di referensi Dockerfile | cocok | https://docs.docker.com/reference/dockerfile/ |
| `--read-only`, `--cap-drop`, `--security-opt seccomp`, `--memory`, `--cpus`, `--pids-limit`, `--tmpfs` | cocok | https://docs.docker.com/reference/cli/docker/container/run/ |
| Profil seccomp default berupa allowlist; `unconfined` menonaktifkan; sebaiknya tidak diubah | cocok | https://docs.docker.com/engine/security/seccomp/ |
| Container mulai dengan capability terbatas; hapus yang tak perlu; daemon butuh root; mode rootless ada; API daemon dilindungi TLS | cocok | https://docs.docker.com/engine/security/ |
| SBOM BuildKit format SPDX, `--sbom=true` atau `--attest type=sbom`, dilampirkan sebagai attestation | cocok | https://docs.docker.com/build/metadata/attestations/sbom/ |
| Cosign menandatangani image; keyless: sertifikat berumur pendek, identitas OIDC, log transparansi Rekor | cocok | https://docs.sigstore.dev/cosign/signing/overview/ |
| Verifikasi tanda tangan dan di mana tanda tangan disimpan | tak terverifikasi (halaman Sigstore yang dibaca tidak membahasnya); praktik umum | https://docs.sigstore.dev/cosign/signing/overview/ |
| Kubernetes menyarankan menghindari `latest`, digest tak berubah, digest yang dipakai bila tag dan digest ada | cocok | https://kubernetes.io/docs/concepts/containers/images/ |
| NIST SP 800-190: judul, cakupan abstrak, status final September 2017 | cocok (halaman CSRC) | https://csrc.nist.gov/pubs/sp/800/190/final |
| Isi rinci NIST SP 800-190 (risiko dan tindakan per komponen) | tak terverifikasi: PDF tidak terbaca lewat WebFetch (isi terkompresi); tidak diakali | https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-190.pdf |
| Instruksi `HEALTHCHECK` Dockerfile tidak dipakai Kubernetes | tak terverifikasi; praktik umum | - |
| `--security-opt no-new-privileges`; `runAsNonRoot` dan `seccompProfile` di Kubernetes | tak terverifikasi rincinya; praktik umum | https://kubernetes.io/docs/tasks/configure-pod-container/security-context/ |
| Pemindaian kerentanan, registry, hardening, reprodusibilitas, database di container, selaras H12 | praktik umum, bukan klaim sumber | - |

## Verifikasi (2026-11-05)
Klaim yang dikutip dicek ke sumber resmi atau sumber sekunder yang konsisten. Isi praktik umum dalam catatan ditulis dari praktik umum, bukan dikutip dari standar.
- NIST SP 800-190 Application Container Security Guide (final 25 September 2017): https://csrc.nist.gov/pubs/sp/800/190/final
