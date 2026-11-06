---
node_id: met-devops-cicd-gitops
node_para: resource
title: Pelaksanaan CI/CD dan GitOps - pipeline, deploy progresif, rollback, dan provenance
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-06
summary: Cara menjalankan pipeline: tahapan, artefak sekali bangun, promosi dan persetujuan, rolling, blue-green, canary, flag, rollback teruji, push vs pull (GitOps), migrasi DB, rahasia, SLSA, dan jejak audit.
part_of: [DevOps cloud container dan IaC]
relates: [CI-CD dan manajemen rilis, Git - integrasi CI-CD tag rilis SemVer dan hotfix, Test automation - CI pipeline paralelisasi retry dan pengelolaan uji flaky, DBA - perubahan skema migrasi data dan upgrade versi, Secure SDLC - keamanan dalam siklus pengembangan, Git - keamanan repo - secret rantai pasok tanda tangan dan cadangan, Git - tata kelola repo peran branch protection dan akses, SRE dan observabilitas (SLI SLO alert postmortem), DevOps - Infrastructure as Code state modul dan drift, DevOps - container OCI image registry dan hardening, DevOps - Kubernetes objek inti keamanan dan kapan jangan dipakai, DevOps - keamanan cloud dan rantai pasok perangkat lunak, DevOps - implementasi observabilitas (metrik log trace SLO on-call), DevOps - keandalan dan DR di cloud, DevOps - fondasi cloud landing zone IAM jaringan dan biaya, Operasi dan perbaikan berkelanjutan]
---
## Inti
- **Kebijakan rilis ada di [[CI-CD dan manajemen rilis]]**; catatan ini cara menjalankannya.
- **Bangun sekali, promosikan artefak yang sama** (dikenali lewat digest, bukan tag yang bisa bergeser); hanya konfigurasi yang berbeda antar-lingkungan.
- **Pilih strategi deploy dari kemampuan observabilitas dan rollback**, bukan tren: rolling murah, blue-green cepat balik tetapi kapasitas ganda, canary butuh metrik terpercaya.
- **Rollback hanya ada bila sudah dilatih**; migrasi database penghalang utamanya: pakai expand/contract dan gerbang H16.
- **GitOps (model pull)**: Git menyatakan keadaan yang diinginkan, agen di kluster mencocokkannya; audit lewat riwayat Git.
- **Pipeline sasaran serangan bernilai tinggi**: kredensial singkat, hak minimal, aksi pihak ketiga dipin, provenance build.
- **Membuat tag, rilis, dan MR oleh asisten tetap butuh konfirmasi pemilik tiap kali (H18).**

## Detail
### Tahapan pipeline
Gerbang tahap sudah dirinci di [[CI-CD dan manajemen rilis]]; di bawah ini sisi pelaksanaannya.
| Tahap | Pelaksanaan | Catatan |
|---|---|---|
| Pemicu | Push dan MR menjalankan pipeline cepat dan penuh; tag menjalankan pipeline rilis; jadwal untuk pemindaian ([[Git - integrasi CI-CD tag rilis SemVer dan hotfix]]) | Merge queue atau cabang terbarukan agar hasil gabungan teruji |
| Build | Lingkungan build bersih dan dapat diulang, dependensi terkunci (H12) | Cache hanya untuk kecepatan, tidak boleh menentukan hasil |
| Uji | Piramida: unit, komponen, integrasi, kontrak, lalu e2e terbatas ([[Test automation - CI pipeline paralelisasi retry dan pengelolaan uji flaky]]) | Tes flaky dikarantina dengan pemilik dan tenggat |
| Keamanan | SAST, SCA, pemindai rahasia, pemindai image dan IaC ([[Secure SDLC - keamanan dalam siklus pengembangan]], [[DevOps - keamanan cloud dan rantai pasok perangkat lunak]]) | Ambang gagal jelas |
| Publikasi artefak | Image atau paket ke registry internal, tak berubah, ditandatangani, dengan SBOM dan provenance ([[DevOps - container OCI image registry dan hardening]]) | Satu digest per rilis |
| Deploy lingkungan rendah | Otomatis setelah merge | Bangun kebiasaan "main selalu bisa dirilis" |
| Promosi | Digest yang sama dipromosikan; konfigurasi dari luar artefak | Tidak ada build ulang |
| Produksi | Strategi progresif, smoke test, jendela pengamatan, rollback otomatis atau manual | Sesuai risiko dan jadwal beku |

### Artefak: bangun sekali, promosikan
- Rujuk artefak lewat **digest** yang tak berubah; tag mutable (mis. latest) tidak dipakai di manifes lingkungan di atas dev.
- Metadata ikut: commit, pipeline, SBOM, hasil pemindaian, provenance. Catat versi yang berjalan di tiap lingkungan.
- Konfigurasi dipisah dari artefak: variabel lingkungan, ConfigMap atau repo konfigurasi, rahasia dari pengelola rahasia (bukan dibakar ke image).
- Registry produksi hanya menerima dari pipeline; pengembang tidak mendorong manual.

### Lingkungan dan persetujuan
| Lingkungan | Pemicu | Persetujuan |
|---|---|---|
| Dev atau preview per MR | Otomatis | Tidak ada |
| Uji atau staging | Otomatis setelah merge | Gerbang uji otomatis; pemilik layanan bila perlu |
| Produksi | Manual-terpicu atau terjadwal | Pihak berbeda dari penulis (pemisahan tugas); sesuai kelas perubahan ([[CI-CD dan manajemen rilis]]) |

Platform CI menyediakan konsep lingkungan terproteksi dengan peninjau wajib: GitHub Environments mendukung peninjau wajib, timer tunggu, pembatasan branch atau tag, serta opsi mencegah peninjau menyetujui run yang ia picu sendiri; rahasia lingkungan baru terbuka setelah aturan lolos. GitLab punya deployment approvals untuk lingkungan terproteksi (tier berbayar tertentu) dan secara bawaan pemicu tidak bisa menyetujui deploy-nya sendiri. Aktifkan opsi anti-persetujuan-sendiri; cek tier dan setelan di instans masing-masing.

Perubahan darurat memakai jalur cepat yang tetap melewati pipeline, tetap dicatat dan ditinjau sesudahnya. Hindari puncak transaksi dan periode beku.

### Strategi deploy: trade-off
| Strategi | Cara kerja | Kelebihan | Kekurangan | Butuh |
|---|---|---|---|---|
| Recreate | Matikan lama, nyalakan baru | Sederhana, tanpa dua versi | Ada henti | Layanan yang boleh henti (batch, admin) |
| Rolling | Ganti instans bertahap (bawaan Deployment Kubernetes) | Murah, tanpa kapasitas ganda | Dua versi hidup bersamaan; balik lambat | Kompatibilitas versi n dan n-1 |
| Blue-green | Dua lingkungan penuh, alihkan trafik | Balik hampir seketika | Kapasitas ganda; DB harus kompatibel dengan kedua versi | Router atau layanan yang bisa dialihkan |
| Canary | Sebagian kecil trafik ke versi baru, naik bertahap | Dampak ledakan kecil, keputusan berbasis metrik | Rumit; hasil bergantung kualitas metrik dan volume trafik | Observabilitas baik, SLI jelas ([[SRE dan observabilitas (SLI SLO alert postmortem)]]) |
| Progressive delivery | Canary atau blue-green otomatis dengan analisis metrik dan promosi atau batal otomatis | Mengurangi keputusan manual | Kontroler tambahan, konfigurasi analisis | Metrik yang dapat dipercaya, ambang disepakati |
| Shadow (mirroring) | Salin trafik ke versi baru tanpa efek ke pengguna | Uji beban nyata | Efek samping harus dinetralkan (jangan kirim pembayaran dua kali) | Disiplin idempotensi |

Kubernetes menyediakan RollingUpdate (parameter maxSurge dan maxUnavailable) dan riwayat revisi untuk undo; canary dan blue-green lengkap dengan analisis biasanya memakai kontroler tambahan atau service mesh (Argo Rollouts adalah salah satu contoh; detail kluster di [[DevOps - Kubernetes objek inti keamanan dan kapan jangan dipakai]]). Untuk transaksi keuangan: pilih jendela pengamatan yang mencakup pola siklus transaksi (mis. kliring harian), bukan hanya menit pertama; canary tidak boleh memecah satu transaksi lintas versi tanpa idempotensi.

Contoh ambang canary (ilustratif; sesuaikan dengan SLO):
```text
tahap: 5% -> 25% -> 50% -> 100%
tiap tahap: tahan >= 30 menit dan >= N transaksi
batal otomatis bila: error_rate > 2x baseline ATAU p99 latency > ambang SLO
```

### Feature flag
| Aspek | Praktik |
|---|---|
| Pisahkan deploy dan rilis | Kode masuk produksi dimatikan, dinyalakan bertahap |
| Jenis | Rilis (jangka pendek), eksperimen, operasional (kill switch), izin (jangka panjang) |
| Pemilik dan tenggat | Setiap flag rilis punya pemilik dan tanggal hapus; utang flag ditinjau berkala |
| Kontrol akses | Perubahan flag produksi dicatat dan ditinjau, setara perubahan produksi |
| Ketahanan | Nilai bawaan aman bila layanan flag mati; evaluasi lokal dengan cache |
| Uji | Kombinasi flag kritis diuji; jangan ledakan kombinasi |
| Keuangan | Flag yang mengubah perilaku uang (biaya, limit, penjurnalan) tidak dinyalakan tanpa persetujuan pemilik proses bisnis |

### Rollback yang teruji
| Elemen | Praktik |
|---|---|
| Definisi | Apa yang dikembalikan: versi artefak, konfigurasi, flag, skema, data |
| Tindakan cepat | Matikan flag, alihkan balik trafik (blue-green), batal canary, deploy digest sebelumnya, atau revert di Git lalu biarkan GitOps menyinkronkan |
| Latihan | Rollback dilatih di staging dan sesekali di produksi untuk layanan kritis; ukur waktu pulih |
| Syarat | Digest rilis sebelumnya masih ada di registry; konfigurasi sebelumnya terversi; migrasi kompatibel mundur |
| Batas | Rollback kode tidak membalikkan data yang sudah ditulis; rencanakan koreksi data bersama DBA ([[DBA - perubahan skema migrasi data dan upgrade versi]]) |
| Putusan | Kriteria rollback ditulis sebelum rilis (ambang metrik, siapa memutuskan), bukan diperdebatkan saat insiden |
| Roll-forward | Kadang lebih aman dari rollback (mis. setelah migrasi data); tetapkan kapan memilihnya |

Jangan menghapus tag atau menulis ulang riwayat untuk "membatalkan" rilis ([[Git - integrasi CI-CD tag rilis SemVer dan hotfix]]). Riwayat revisi di kluster terbatas jumlahnya; menyetelnya ke nol menghilangkan kemampuan undo bawaan.

### Model push lawan pull (GitOps)
| Aspek | Push (pipeline menerapkan) | Pull (agen di kluster mencocokkan, GitOps) |
|---|---|---|
| Kredensial | Pipeline memegang akses ke kluster atau akun | Agen berada di dalam, hanya perlu akses baca ke Git atau registry; pipeline tak perlu akses ke kluster |
| Drift | Baru terkoreksi pada deploy berikut | Terdeteksi dan dapat dikoreksi terus-menerus |
| Audit | Log pipeline | Riwayat Git sebagai sumber kebenaran; kluster mengikuti |
| Rollback | Jalankan ulang pipeline | Revert commit; agen menyinkronkan |
| Multi-kluster | Pipeline harus menjangkau semua | Tiap kluster menarik sendiri; sebaran lebih mudah |
| Kompleksitas | Rendah, cocok untuk non-Kubernetes | Perlu agen dan struktur repo; paling alami untuk Kubernetes |
| Kapan cocok | VM, fungsi, infrastruktur (IaC), tim kecil | Kubernetes, banyak kluster, tuntutan audit dan koreksi drift |

Empat prinsip GitOps (OpenGitOps): deklaratif, versi dan tak berubah, ditarik otomatis, direkonsiliasi terus-menerus. Alat umum: **Argo CD** dan **Flux**. Keduanya mencocokkan keadaan kluster dengan sumber di Git (Flux juga dapat memakai registry OCI sebagai sumber); Argo CD menandai aplikasi OutOfSync saat keadaan nyata berbeda dari target dan dapat menyinkronkan otomatis atau manual; Flux memeriksa sumber pada interval yang ditetapkan; mekanisme pemicu Argo CD (polling atau webhook) perlu dicek di dokumen alatnya.

Praktik GitOps:
- **Pisahkan repo aplikasi dan repo konfigurasi/lingkungan.** Pipeline aplikasi membangun digest lalu membuka perubahan di repo konfigurasi (PR yang ditinjau) alih-alih menyentuh kluster.
- Struktur direktori atau overlay per lingkungan; promosi = PR yang menaikkan digest dari lingkungan rendah ke tinggi, dengan persetujuan di titik produksi.
- Sinkronisasi otomatis untuk lingkungan rendah; produksi bisa otomatis dengan persetujuan di PR atau manual terkendali sesuai kebijakan.
- Koreksi otomatis atas perubahan manual (self-heal) hidup di non-produksi dulu; di produksi putuskan dengan sadar karena bisa menimpa perbaikan darurat.
- Rahasia tidak ditaruh polos di Git: pakai referensi ke pengelola rahasia atau enkripsi yang dikelola kunci terpisah.
- Hak agen di kluster dibatasi per namespace atau proyek; akses tulis ke repo konfigurasi produksi dikendalikan ([[Git - tata kelola repo peran branch protection dan akses]]).
- Kebijakan admisi dan policy as code di kluster menjadi pagar terakhir ([[DevOps - Kubernetes objek inti keamanan dan kapan jangan dipakai]], [[DevOps - Infrastructure as Code state modul dan drift]]).

Infrastruktur (IaC) umumnya tetap lewat alur plan-review-apply ([[DevOps - Infrastructure as Code state modul dan drift]]); GitOps menutup celah di sisi beban kerja kluster.

### Migrasi database dalam alur rilis
- **Urutan**: migrasi ekspansif (kompatibel mundur) dijalankan **sebelum** kode baru; kode baru dideploy; migrasi kontraktif (hapus) di rilis **terpisah** setelah semua versi lama hilang ([[DBA - perubahan skema migrasi data dan upgrade versi]], [[CI-CD dan manajemen rilis]]).
- Migrasi adalah langkah pipeline sendiri dengan identitas khusus, bukan efek samping saat aplikasi start di banyak replika (hindari balapan dan penguncian ganda).
- **Gerbang H16 berlaku untuk produksi**: backup terbaru dengan restore terbukti, uji di lingkungan setara dengan data berukuran produksi, rencana rollback, jendela dan persetujuan, serta pemantauan dan kriteria berhasil atau gagal. Pipeline tidak boleh melewatinya; jalur cepat darurat tetap dicatat dan ditinjau.
- Timeout kunci dan batas laju backfill dipasang; pantau lag replikasi.
- Rollback aplikasi harus tetap jalan di atas skema yang sudah ekspansi; uji pasangan versi n dengan skema n+1.

### Rahasia di pipeline
| Praktik | Alasan |
|---|---|
| Kredensial cloud jangka pendek lewat federasi identitas (OIDC) dari platform CI, bukan kunci statis | Tidak ada rahasia berumur panjang untuk dicuri; GitHub Actions dan platform sejenis mendukungnya ([[DevOps - keamanan cloud dan rantai pasok perangkat lunak]]) |
| Rahasia lingkungan hanya terbuka bagi job yang memakai lingkungan terproteksi | Terbatas pada persetujuan |
| Hak token pipeline minimal; bawaan hanya-baca, naik per job | Membatasi dampak kompromi |
| Rahasia diambil saat runtime dari pengelola rahasia, bukan variabel di repo (H11) | Tidak ada di Git |
| Log pipeline disaring dari rahasia; jangan cetak variabel lingkungan | Log sering dibaca banyak orang |
| MR dari fork tidak mendapat rahasia; hindari pemicu berhak istimewa yang memeriksa kode tak tepercaya ([[Git - integrasi CI-CD tag rilis SemVer dan hotfix]]) | Eksfiltrasi lewat PR jahat |
| Rotasi dan pencabutan terjadwal, ada runbook bila bocor | Kesiapan insiden |

### Keamanan pipeline dan provenance
- **Hak minimal dan isolasi**: runner efemeral untuk build produksi, jaringan keluar terbatas, runner untuk produksi terpisah dari runner umum.
- **Aksi atau plugin pihak ketiga dipin ke commit penuh** (tag dapat dipindah), diperbarui lewat PR; pinning ke SHA adalah fallback bila tak ada lockfile alur kerja.
- **Pipeline sebagai kode, ditinjau** dan dilindungi CODEOWNERS; perubahan definisi pipeline dianggap perubahan sensitif ([[Git - keamanan repo - secret rantai pasok tanda tangan dan cadangan]]).
- **Provenance dan SLSA**: SLSA v1.0 berfokus pada jalur Build dengan tiga level. L1: provenance ada. L2: build di platform terhosting yang menandatangani provenance. L3: platform build diperkeras, antar-run terisolasi, rahasia penandatangan tak dapat disentuh langkah build buatan pengguna. Provenance adalah catatan yang dapat diverifikasi tentang di mana dan bagaimana artefak dibuat (identitas pembangun, sumber, parameter build, digest artefak). Targetkan level yang realistis dulu dan verifikasi provenance di sisi deploy (admisi) bila sudah siap.
- **Tanda tangan artefak dan SBOM** diverifikasi sebelum deploy; hanya artefak dari pipeline resmi yang boleh masuk produksi.
- **Pemisahan tugas**: pembuat perubahan tidak dapat menyetujui sendiri; admin pipeline tidak dapat mengubah gerbang tanpa jejak.
- Hubungan ke rantai pasok yang lebih luas (SBOM, pemindaian, registry) ada di [[DevOps - keamanan cloud dan rantai pasok perangkat lunak]] dan [[DevOps - container OCI image registry dan hardening]].

### Gerbang kualitas
| Gerbang | Aturan |
|---|---|
| Unit dan komponen | Wajib hijau; cakupan sebagai sinyal, bukan satu-satunya target |
| Integrasi dan kontrak | Wajib untuk perubahan antarmuka; lihat [[Test automation - CI pipeline paralelisasi retry dan pengelolaan uji flaky]] |
| Pemindaian keamanan | Temuan tinggi atau kritis memblokir ([[Secure SDLC - keamanan dalam siklus pengembangan]]) |
| Kinerja ringan | Smoke performa pada jalur kritis; beban penuh terjadwal |
| Pemeriksaan IaC dan kebijakan | Plan lolos policy as code ([[DevOps - Infrastructure as Code state modul dan drift]]) |
| Status check wajib | Merge hanya bila check hijau dan peninjau menyetujui ([[Git - integrasi CI-CD tag rilis SemVer dan hotfix]], [[Git - tata kelola repo peran branch protection dan akses]]) |
| Pascadeploy | Smoke test dan SLI sehat sepanjang jendela pengamatan ([[DevOps - implementasi observabilitas (metrik log trace SLO on-call)]]) |

Tes flaky: jangan diulang-ulang sampai hijau; karantina, perbaiki, atau hapus ([[Test automation - CI pipeline paralelisasi retry dan pengelolaan uji flaky]]). Pipeline yang gagal berarti tidak rilis; "merah tapi dirilis" harus menjadi pengecualian tercatat, bukan kebiasaan.

### Jejak audit
| Bukti | Sumber |
|---|---|
| Siapa mengubah apa dan kapan | Riwayat Git, MR, dan log audit platform |
| Siapa menyetujui produksi | Catatan persetujuan lingkungan terproteksi |
| Apa yang berjalan di produksi | Digest di manifes (repo konfigurasi) dan status agen GitOps |
| Dari mana artefak berasal | Provenance, SBOM, tanda tangan |
| Hasil gerbang | Log pipeline, laporan uji dan pemindaian |
| Rollback dan insiden | Tiket, catatan rilis, postmortem |

Simpan dengan masa retensi sesuai kebijakan; pastikan log tidak dapat diubah oleh pelaksana yang diaudit. Bukti ini juga bahan audit TI ([[CI-CD dan manajemen rilis]] bagian pemisahan tugas).

### Catatan asisten (RULES H18)
Asisten **tidak** membuat tag, rilis, push, atau MR/PR atas inisiatif sendiri: setiap aksi itu dikonfirmasi pemilik dulu, tiap kali, dengan menampilkan branch, ringkasan, judul atau pesan, dan tujuan. Pesan commit dan deskripsi MR tidak memuat atribusi asisten (H17). Pipeline yang memicu rilis otomatis dari tag tetap tunduk: pembuatan tag itu yang menunggu konfirmasi.

### Anti-pattern
- Build ulang per lingkungan; tag mutable (latest) di manifes produksi.
- Persetujuan produksi oleh penulis sendiri; opsi anti-persetujuan-sendiri dimatikan.
- Kunci akses statis di variabel CI yang bisa dibaca semua job.
- Aksi pihak ketiga dipanggil lewat tag bergerak; pipeline mengambil kode dari fork tak tepercaya dengan hak istimewa.
- Migrasi skema dijalankan otomatis oleh tiap replika saat start; rename kolom bersamaan dengan rilis kode.
- Canary tanpa metrik yang dipercaya; blue-green dengan database yang tak kompatibel dua versi.
- Rollback tak pernah dilatih; riwayat revisi dinolkan.
- GitOps dengan satu repo untuk semua dan rahasia polos di dalamnya; self-heal dinyalakan di produksi tanpa memahami dampaknya.
- Flag menumpuk tanpa pemilik.

### Kapan jangan
- Jangan memaksa GitOps penuh untuk beban kerja non-Kubernetes kecil bila pipeline push yang diperketat sudah cukup.
- Jangan canary untuk layanan trafik sangat rendah (sampel tak bermakna); pakai blue-green atau uji sintetis.
- Jangan sinkronisasi otomatis ke produksi tanpa gerbang persetujuan di PR atau tanpa pagar kebijakan.
- Jangan mengandalkan rollback otomatis untuk perubahan yang mengubah data; siapkan rencana roll-forward dan koreksi data.
- Jangan memaksa trunk-based dan deploy kontinu tanpa uji otomatis yang kuat ([[CI-CD dan manajemen rilis]]).

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| Empat prinsip OpenGitOps: deklaratif, versi dan tak berubah, ditarik otomatis, direkonsiliasi terus-menerus | cocok | https://opengitops.dev/ |
| Argo CD: alat CD GitOps deklaratif untuk Kubernetes; Git sebagai sumber kebenaran; status OutOfSync saat keadaan nyata berbeda; sinkronisasi manual atau otomatis; hook PreSync/Sync/PostSync; rollback ke konfigurasi di Git | cocok | https://argo-cd.readthedocs.io/en/stable/ ; https://argo-cd.readthedocs.io/en/stable/operator-manual/architecture/ |
| Argo CD menarik dari Git lewat polling atau webhook; label "pull" untuk Argo CD | tak terverifikasi: halaman arsitektur hanya menyebut API server meneruskan webhook Git dan tidak menyatakan polling atau istilah pull; label pull bersandar pada definisi OpenGitOps | https://argo-cd.readthedocs.io/en/stable/operator-manual/architecture/ |
| Flux: kumpulan kontroler, sumber (Git, OCI, bucket) dicek berinterval, kustomization dan helm release mencocokkan kluster, perubahan manual dikembalikan | cocok | https://fluxcd.io/flux/concepts/ |
| Argo Rollouts: strategi blue-green dan canary, analisis metrik dengan promosi atau pembatalan otomatis | cocok (cara konfigurasi analisis tidak diverifikasi) | https://argo-rollouts.readthedocs.io/en/stable/concepts/ |
| Kubernetes Deployment: tipe bawaan RollingUpdate, maxSurge dan maxUnavailable, riwayat revisi dan undo, revisionHistoryLimit nol menghilangkan riwayat rollback; canary di halaman ini hanya berupa panduan singkat memakai beberapa Deployment | cocok (nilai bawaan angka sengaja tidak dikutip) | https://kubernetes.io/docs/concepts/workloads/controllers/deployment/ |
| SLSA v1.0: jalur Build level 1 sampai 3 (provenance ada; platform terhosting menandatangani; build diperkeras); aspek Source dikeluarkan di v1.0 | cocok | https://slsa.dev/spec/v1.0/about ; https://slsa.dev/spec/v1.0/levels |
| Provenance SLSA: catatan verifikabel di mana dan bagaimana artefak dibuat; berisi identitas pembangun, sumber, parameter build, subjek artefak | cocok | https://slsa.dev/spec/v1.0/provenance |
| GitHub Environments: peninjau wajib, timer tunggu, pembatasan branch atau tag, anti-persetujuan-sendiri, rahasia lingkungan terbuka setelah aturan lolos | cocok | https://docs.github.com/en/actions/deployment/targeting-different-environments/using-environments-for-deployment |
| GitLab deployment approvals: blokir sampai disetujui; pemicu tak dapat menyetujui sendiri secara bawaan; tier Premium dan Ultimate | cocok | https://docs.gitlab.com/ci/environments/deployment_approvals/ |
| GitHub Actions OIDC: token akses cloud jangka pendek per job tanpa menyimpan kredensial jangka panjang | cocok | https://docs.github.com/en/actions/security-for-github-actions/security-hardening-your-deployments/about-security-hardening-with-openid-connect |
| Pin aksi pihak ketiga ke SHA penuh; GITHUB_TOKEN hak minimal dengan bawaan hanya-baca; OIDC menggantikan rahasia jangka panjang | cocok | https://docs.github.com/en/actions/reference/security/secure-use |
| Tahapan pipeline, strategi deploy dan trade-off, shadow deployment, feature flag, rollback, push vs pull (perbandingan), urutan migrasi DB, jejak audit, contoh ambang canary | praktik umum, bukan klaim sumber | - |
| Aturan H16, H17, H18, H12, H11 dan isi catatan Git/DBA/operasi tertaut | rujukan internal kit, bukan klaim eksternal | - |

Catatan ini rujukan metode, bukan nasihat hukum, pernyataan kepatuhan, atau keputusan rilis.

## Verifikasi (2026-11-05): belum
Tidak mengutip standar tertentu. SLSA disebut di ringkasan tetapi belum dirujuk ke sumber. Perlu keputusan pemilik: diterima sebagai praktik umum, atau dicek ke dokumentasi SLSA.
Status `verified` tetap belum sampai alasan ini tertutup.

## Verifikasi (2026-11-06)
Kriteria praktik umum: referensi resmi atau terkemuka menjelaskan topik ini sebagai praktik umum. Detail spesifik organisasi ini tidak diverifikasi dan tetap menjadi praktik internal.
- Google SRE, bab 8 Release Engineering (hermetic build, push on green): https://sre.google/sre-book/release-engineering/
