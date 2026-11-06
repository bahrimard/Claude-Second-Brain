---
node_id: met-devops-kubernetes
node_para: resource
title: Kubernetes - objek inti, keamanan, operasi, dan kapan jangan memakainya
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-06
summary: Praktik Kubernetes: objek inti, probe, requests dan limits, HPA, namespace, RBAC, network policy, Pod Security Standards, StatefulSet, pembaruan klaster, terkelola lawan swakelola, kesalahan umum, dan alternatif.
part_of: [DevOps cloud container dan IaC]
relates: [DevOps - platform engineering metrik DORA dan jalur emas, DevOps - container OCI image registry dan hardening, DevOps - Infrastructure as Code state modul dan drift, DevOps - pelaksanaan CI-CD dan GitOps, DevOps - fondasi cloud landing zone IAM jaringan dan biaya, DevOps - keamanan cloud dan rantai pasok perangkat lunak, DevOps - implementasi observabilitas (metrik log trace SLO on-call), DevOps - keandalan dan DR di cloud, Administrasi database (DBA), DBA - praktik per engine dan terkelola lawan self-hosted, Metode high availability dan scaling, Metode zona jaringan dan lapis gateway, Backend - autentikasi otorisasi secret dan akses layanan, Backend - keamanan komunikasi data koneksi dan jaringan, Kapasitas dan biaya operasi (capacity planning FinOps)]
---
## Inti
- **Kubernetes bukan PaaS lengkap**: CI/CD, logging, pemantauan, dan rahasia tetap tanggung jawab kita.
- **Probe dan requests/limits wajib di setiap beban**: readiness mengatur lalu lintas, liveness hanya untuk proses macet.
- **Default-nya terbuka, kita yang menutup**: tanpa NetworkPolicy semua lalu lintas diterima, Secret tidak terenkripsi default, RBAC aditif.
- **Namespace bukan batas keamanan penuh**; multi-tenancy keras butuh isolasi tambahan atau klaster terpisah.
- **Database di Kubernetes bukan default**; HA, backup, dan upgrade tetap pekerjaan DBA ([[Administrasi database (DBA)]]).
- **Utamakan klaster terkelola**; pembaruan berkala, terencana, dengan PodDisruptionBudget.
- **Jangan pakai Kubernetes bila tak dibutuhkan**: PaaS atau layanan container terkelola sering cukup. Versi tidak diklaim di sini.

## Detail
### Objek inti
| Objek | Fungsi | Catatan praktik |
|---|---|---|
| Pod | Satuan terkecil, satu atau lebih container berbagi jaringan dan volume | Jangan dibuat langsung untuk beban jangka panjang; pakai Deployment atau StatefulSet |
| Deployment | Pembaruan deklaratif Pod dan ReplicaSet | Perubahan pod template memicu rollout dan revisi baru; rollback kembali ke revisi sebelumnya |
| Service | Alamat dan load balancing stabil untuk sekumpulan Pod | Tipe sesuai kebutuhan; tidak mengekspos ke luar tanpa alasan |
| Ingress | Aturan HTTP masuk, butuh Ingress controller | Proyek Kubernetes menyatakan API Ingress dibekukan dan menyarankan Gateway untuk kebutuhan baru |
| Gateway API | Gateway, HTTPRoute, GRPCRoute: perutean lebih ekspresif dan berorientasi peran | Add-on; ketersediaan tergantung implementasi yang dipasang; posisi zona di [[Metode zona jaringan dan lapis gateway]] |
| ConfigMap | Konfigurasi non-rahasia | Versi dan rollout konfigurasi harus terkontrol |
| Secret | Data sensitif untuk Pod | Lihat bagian Secret; bukan brankas |
| Namespace | Pengelompokan dan cakupan kebijakan | Satu per beban atau tim, bukan satu untuk semua |
| Job dan CronJob | Beban batch | Untuk tugas admin sekali jalan, termasuk migrasi (tunduk H16 untuk database produksi) |

Semua manifes disimpan di Git dan diterapkan lewat pipeline atau GitOps, bukan `kubectl apply` manual ([[DevOps - pelaksanaan CI-CD dan GitOps]]).

### Contoh Deployment yang sehat
Ilustratif; image dipin ke digest (H12), tanpa rahasia, placeholder dipakai.

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: api-pembayaran
  namespace: pembayaran
spec:
  replicas: 3
  selector:
    matchLabels: { app: api-pembayaran }
  template:
    metadata:
      labels: { app: api-pembayaran }
    spec:
      automountServiceAccountToken: false
      containers:
        - name: api
          image: registry.example.internal/pembayaran/api@sha256:<digest>
          ports: [{ containerPort: 8080 }]
          resources:
            requests: { cpu: 250m, memory: 256Mi }
            limits: { memory: 512Mi }
          readinessProbe:
            httpGet: { path: /siap, port: 8080 }
            periodSeconds: 5
          livenessProbe:
            httpGet: { path: /hidup, port: 8080 }
            periodSeconds: 10
            failureThreshold: 3
          securityContext:
            allowPrivilegeEscalation: false
            readOnlyRootFilesystem: true
            runAsNonRoot: true
            capabilities: { drop: ["ALL"] }
          volumeMounts:
            - { name: tmp, mountPath: /tmp }
      volumes:
        - { name: tmp, emptyDir: {} }
```

Beberapa pilihan di atas disengaja: `limits.cpu` tidak diisi (lihat di bawah), `automountServiceAccountToken: false` karena aplikasi tidak memanggil API Kubernetes, dan `/tmp` diberi volume karena filesystem root hanya-baca.

### Probe
| Probe | Fungsi | Bila gagal | Pegangan |
|---|---|---|---|
| Readiness | Apakah Pod siap menerima lalu lintas | Pod dikeluarkan dari endpoint Service, tidak di-restart | Periksa kesiapan sendiri dan dependensi yang memang wajib; tahan lalu lintas sampai siap |
| Liveness | Apakah container macet dan perlu restart | Container dimatikan dan dimulai ulang | Ringan dan lokal; **jangan** bergantung pada database atau layanan lain, sebab dependensi turun dapat merestart semua replika serentak |
| Startup | Melindungi aplikasi yang start lambat | Container di-restart bila gagal melewati ambang; liveness dan readiness ditahan selama berjalan | Pakai ini, bukan `initialDelaySeconds` besar di liveness |

Tipe probe: exec, httpGet (status 200 sampai 399 dianggap sukses), tcpSocket, dan grpc. Atur timeout, periode, dan ambang agar tidak flapping. Pasangkan dengan penghentian rapi: tangani SIGTERM dan beri waktu selesai sebelum dipaksa mati ([[DevOps - container OCI image registry dan hardening]]).

### Requests dan limits
| Hal | Perilaku (menurut dokumentasi) | Praktik |
|---|---|---|
| Requests | Dipakai penjadwal untuk memilih node dan dicadangkan kubelet; container boleh memakai lebih bila node longgar | Isi dari data pengukuran (uji beban, profil produksi), bukan tebakan |
| Limit CPU | Ditegakkan dengan throttling | Banyak tim memilih tidak memasang limit CPU agar tak terkena throttling; ini praktik umum dan perlu dipertimbangkan sesuai kebijakan klaster |
| Limit memori | Ditegakkan lewat OOM kill secara reaktif saat tekanan memori | Pasang limit memori; samakan atau dekati requests memori untuk beban kritis |
| Limit tanpa request | Request diambil sama dengan limit bila tak ada default dari admisi | Selalu isi keduanya secara sadar |
| Kelas QoS (Guaranteed, Burstable, BestEffort) | Menentukan prioritas saat node kekurangan sumber daya | Dokumentasi QoS tidak diverifikasi di sesi ini; baca halaman resminya |

Kuota per namespace (ResourceQuota) dan batas bawaan (LimitRange) membantu mencegah tetangga bising; kapasitas dan biaya dibahas di [[Kapasitas dan biaya operasi (capacity planning FinOps)]] dan [[DevOps - fondasi cloud landing zone IAM jaringan dan biaya]].

### Autoscaling (HPA)
- HorizontalPodAutoscaler mengubah jumlah replika target (Deployment, StatefulSet) berdasarkan metrik, lewat loop pengendali periodik.
- **Utilisasi dihitung terhadap requests**; bila request tak diisi pada kontainer terkait, HPA tidak bertindak untuk metrik itu. Isi requests dulu.
- Metrik sumber daya biasanya disediakan Metrics Server yang dipasang terpisah; metrik kustom dan eksternal lewat adapter (misalnya antrean) dan lebih cocok untuk beban pembayaran dibanding CPU semata.
- Autoscaling node (penambahan node saat Pod tak terjadwal) adalah mekanisme terpisah; pastikan keduanya selaras dan ada batas atas untuk biaya ([[Metode high availability dan scaling]]).
- Menggabungkan HPA dengan penyesuai vertikal pada metrik yang sama berpotensi saling bertabrakan (tak terverifikasi, praktik umum).
- Uji skala sebelum puncak (akhir bulan, gajian, promo) dan jangan mengandalkan autoscaler untuk lonjakan yang lebih cepat dari waktu start Pod.

### Namespace dan multi-tenancy
| Pendekatan | Isolasi | Cocok untuk |
|---|---|---|
| Namespace per beban atau tim dalam satu klaster | Lunak: RBAC, kuota, network policy, PSA per namespace; berbagi node, kernel, dan sumber daya klaster | Tim yang saling percaya, satu organisasi |
| Node pool khusus per beban sensitif | Lebih kuat: pemisahan node | Beban berbeda tingkat risiko |
| Klaster terpisah (per lingkungan, per beban sangat sensitif, atau per pelanggan) | Kuat | Tenant tak saling percaya, atau regulasi menuntut pemisahan |

Dokumentasi Kubernetes menggambarkan multi-tenancy sebagai spektrum (lunak sampai keras) dan menyarankan klaster per tenant bila isolasi tak bisa dibuat cukup kuat; ia juga menyarankan satu namespace per beban. Minimal: lingkungan produksi dan non-produksi tidak berbagi klaster; beban inti pembayaran tidak berbagi namespace dengan beban eksperimen.

### RBAC
- Role (per namespace) dan ClusterRole (seluruh klaster) bersifat aditif, tanpa aturan "tolak". Binding memberi peran kepada pengguna, grup, atau service account.
- **Hak minimal**: pakai RoleBinding bukan ClusterRoleBinding bila memungkinkan; hindari wildcard; jangan pakai `cluster-admin` kecuali perlu; jangan menambah orang ke `system:masters`.
- **`list` dan `watch` pada Secret sama sensitifnya dengan `get`**; siapa pun yang boleh membuat Pod di namespace secara tak langsung dapat membaca Secret di sana.
- Service account: hindari token terpasang otomatis bila tak perlu; beri izin sesempit mungkin; satu service account per beban.
- Autentikasi manusia lewat penyedia identitas perusahaan, bukan kredensial statis; akses admin sementara dan tercatat ([[Backend - autentikasi otorisasi secret dan akses layanan]]).
- Tinjau RBAC berkala dan hapus pengguna dan binding yang tak dipakai.

Contoh Role sempit (ilustratif):

```yaml
apiVersion: rbac.authorization.k8s.io/v1
kind: Role
metadata:
  name: pembaca-pod
  namespace: pembayaran
rules:
  - apiGroups: [""]
    resources: ["pods", "pods/log"]
    verbs: ["get", "list", "watch"]
```

### Network policy
- NetworkPolicy mengatur lalu lintas L3/L4 antar pod, namespace, dan blok IP. **Hanya berlaku bila plugin jaringan klaster menegakkannya**; tanpa itu, objeknya tidak berefek.
- **Pod yang tidak dipilih kebijakan apa pun menerima dan mengirim semua lalu lintas.** Begitu sebuah kebijakan memilih Pod untuk suatu arah, hanya yang diizinkan yang lewat. Aturan bersifat aditif (gabungan), dan koneksi butuh izin dari dua sisi (egress sumber dan ingress tujuan).
- Mulai dengan default-deny per namespace, lalu buka aliran yang eksplisit, termasuk DNS dan egress yang perlu.

```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: default-deny
  namespace: pembayaran
spec:
  podSelector: {}
  policyTypes: ["Ingress", "Egress"]
```

Zona dan segmentasi tingkat arsitektur ada di [[Metode zona jaringan dan lapis gateway]] dan [[Backend - keamanan komunikasi data koneksi dan jaringan]]; network policy tidak menggantikan mTLS atau kontrol di cloud.

### Pod Security Standards dan Admission
- Tiga profil kumulatif: **privileged** (tanpa pembatasan), **baseline** (mencegah eskalasi hak yang dikenal; antara lain melarang namespace host, container privileged, dan volume HostPath), dan **restricted** (pengerasan sesuai praktik terbaik terkini).
- Penegakan oleh Pod Security Admission bawaan lewat label namespace untuk mode `enforce` (tolak), `audit` (catat), dan `warn` (peringatan), masing-masing dengan level sendiri.
- Strategi bertahap: mulai `warn` dan `audit` di `restricted`, perbaiki beban, lalu `enforce`. Beban sistem yang butuh hak lebih ditaruh di namespace terpisah.
- Pembatasan lain (kebijakan kustom, tanda tangan image, larangan `latest`) memakai controller kebijakan admisi ([[DevOps - keamanan cloud dan rantai pasok perangkat lunak]]).

Contoh label namespace:

```yaml
metadata:
  name: pembayaran
  labels:
    pod-security.kubernetes.io/enforce: baseline
    pod-security.kubernetes.io/audit: restricted
    pod-security.kubernetes.io/warn: restricted
```

### Secret dan konfigurasi
Secret Kubernetes tidak terenkripsi secara default di penyimpan klaster (etcd); siapa pun dengan akses API atau etcd dapat membacanya. Minimal: aktifkan enkripsi at rest, RBAC sempit, batasi akses per container, dan pertimbangkan penyimpan rahasia eksternal lewat driver CSI. Rahasia tidak ditaruh di manifes Git dalam bentuk polos (H11); gunakan mekanisme terenkripsi atau referensi ke penyimpan eksternal ([[DevOps - keamanan cloud dan rantai pasok perangkat lunak]]). Base64 bukan enkripsi.

### Penyimpanan dan StatefulSet (peringatan untuk database)
| Aspek | StatefulSet memberi | Yang tetap harus dikerjakan |
|---|---|---|
| Identitas | Nama dan jaringan stabil lewat headless Service | Konfigurasi klaster database sendiri |
| Penyimpanan | PVC per replika yang bertahan antar restart; PVC tidak dihapus saat set dihapus atau diperkecil (default) | Kelas penyimpanan, performa IOPS, snapshot, retensi, restore |
| Urutan | Pembuatan dan pembaruan berurutan | Rolling update dapat macet dan butuh perbaikan manual |

Untuk database produksi pembayaran dan ledger, risiko utamanya: kehilangan data saat salah hapus, kinerja penyimpanan, failover yang tak terlatih, dan backup yang tak teruji. Default yang disarankan: database terkelola atau di luar klaster, dioperasikan sesuai [[Administrasi database (DBA)]]; bila memakai operator di klaster, perlakukan sebagai keputusan tersendiri yang disetujui DBA ([[DBA - praktik per engine dan terkelola lawan self-hosted]]) dan tunduk pada gerbang H16. Aplikasi stateless tetap di klaster.

### Pembaruan klaster
- Urutan umum menurut kebijakan version skew: **control plane lebih dulu, lalu node**; komponen node tidak boleh lebih baru dari API server dan hanya boleh tertinggal dalam batas tertentu (lihat dokumentasi untuk angkanya di versi yang dipakai). Jangan melewati versi minor.
- Sebelum memperbarui kubelet minor, kosongkan node (`kubectl drain`); pembaruan minor kubelet di tempat tidak didukung. DaemonSet butuh `--ignore-daemonsets`.
- **PodDisruptionBudget** membatasi jumlah replika yang boleh mati bersamaan akibat gangguan sukarela (drain, penurunan node); PDB tidak membatasi rolling update Deployment dan tidak mencegah gangguan tak sukarela. Pasang PDB untuk beban kritis dan atur kebijakan eviksi Pod tak sehat.
- Siapkan: pemeriksaan API yang usang di manifes, uji di pra-produksi, jendela perubahan, rencana rollback (mis. node pool paralel), dan cadangan etcd bila swakelola.
- Jadwalkan pembaruan berkala; klaster yang ditinggalkan versinya sulit dan berbahaya dikejar.

### Terkelola lawan swakelola
| Aspek | Terkelola (control plane dikelola penyedia) | Swakelola |
|---|---|---|
| Beban kita | Node, workload, add-on; bergantung pada tawaran penyedia untuk node terkelola | Semuanya: sertifikat, etcd, HA control plane, load balancer API, pembaruan |
| Ketersediaan control plane | Ditangani penyedia | Minimal tiga mesin control plane menurut panduan produksi; etcd dipisah dan dicadangkan |
| Kecepatan awal | Cepat | Lambat, butuh keahlian |
| Kendali | Terbatas oleh penyedia | Penuh |
| Cocok untuk | Hampir semua tim fintech yang tak menjual platform | On-premise yang diwajibkan atau kebutuhan khusus |

Dokumentasi produksi Kubernetes menyarankan mempertimbangkan solusi terkelola atau mitra sebelum membangun klaster sendiri. Penyedia dan opsi spesifik: [[DevOps - fondasi cloud landing zone IAM jaringan dan biaya]]; lokasi region mengikuti pemeriksaan kepatuhan lokasi data di [[DevOps cloud container dan IaC]].

### Kapan jangan memakai Kubernetes
| Situasi | Alternatif lebih sederhana |
|---|---|
| Satu atau beberapa layanan, tim kecil tanpa keahlian operasi klaster | PaaS atau layanan container terkelola milik penyedia cloud |
| Satu monolit dengan beban stabil | VM dengan penjadwal proses dan pipeline deploy yang baik |
| Beban event-driven sederhana | Fungsi serverless atau job terkelola |
| Database utama | Database terkelola |
| Mengikuti tren tanpa kebutuhan skala atau portabilitas | Tunda; adopsi bila kompleksitas terbukti layak |

Kubernetes menambah biaya belajar, operasi, keamanan, dan debugging. Adopsi bila ada banyak layanan, kebutuhan penjadwalan dan skala nyata, tim platform atau layanan terkelola yang matang, dan manfaat yang melebihi biayanya ([[DevOps - platform engineering metrik DORA dan jalur emas]]).

### Kesalahan umum
| Kesalahan | Dampak | Perbaikan |
|---|---|---|
| Tanpa requests, atau limit tak masuk akal | Penjadwalan buruk, HPA tak jalan, OOM | Ukur lalu isi |
| Liveness bergantung pada database | Restart massal saat database bermasalah | Liveness lokal, dependensi di readiness |
| Tanpa readiness | Lalu lintas ke Pod yang belum siap, error saat deploy | Readiness wajib |
| Tag `latest`, image tak dipin | Rollout tak dapat diulang | Digest |
| NetworkPolicy dibuat tetapi plugin tak menegakkan | Rasa aman palsu | Verifikasi enforcement |
| `cluster-admin` untuk semua, token service account dipasang otomatis | Pembobolan satu pod menguasai klaster | RBAC sempit, matikan token bila tak perlu |
| Rahasia di ConfigMap atau manifes Git polos | Bocor | Penyimpan rahasia terkelola, enkripsi |
| Satu klaster untuk produksi dan non-produksi | Gangguan silang, akses campur | Pisahkan klaster dan akun |
| Edit langsung via `kubectl edit` di produksi | Drift dari Git | GitOps, larang tulis manual |
| Mengabaikan pembaruan klaster | Versi tak didukung, lompatan berbahaya | Siklus pembaruan terjadwal |
| Database stateful tanpa rencana backup dan restore teruji | Kehilangan data | Ikuti H16 dan [[DBA - backup restore PITR dan uji pemulihan]] |

### Kapan jangan (ringkas)
Jangan menjalankan klaster swakelola tanpa kapasitas operasi. Jangan memberi pengembang akses tulis langsung ke produksi. Jangan menaruh beban dengan tingkat kepercayaan berbeda di namespace yang sama tanpa isolasi tambahan. Jangan mengklaim nomor versi Kubernetes di dokumen proyek; rujuk ke rilis yang dipakai dan dokumentasinya.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| Kubernetes: platform portabel, deklaratif; bukan PaaS lengkap; CI/CD, logging, pemantauan bukan bawaan | cocok | https://kubernetes.io/docs/concepts/overview/ |
| Liveness, readiness, startup: fungsi; liveness tak boleh bergantung pada dependensi eksternal; tipe probe dan status httpGet 200-399 | cocok | https://kubernetes.io/docs/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/ |
| Requests untuk penjadwalan; limit CPU throttling, limit memori OOM reaktif; limit tanpa request menjadi request | cocok | https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/ |
| Kelas QoS (Guaranteed, Burstable, BestEffort) | tak terverifikasi (bagian dokumen terpotong di alat); pengetahuan umum | https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/ |
| Limit CPU sengaja tak diisi oleh banyak tim | praktik umum, bukan klaim sumber | - |
| HPA: loop pengendali, utilisasi terhadap requests, Metrics Server terpisah, metrik kustom dan eksternal | cocok | https://kubernetes.io/docs/tasks/run-application/horizontal-pod-autoscale/ |
| HPA dan penyesuai vertikal pada metrik sama bertabrakan | tak terverifikasi; praktik umum | - |
| Multi-tenancy: spektrum lunak dan keras, namespace per beban, klaster per tenant bila isolasi kurang | cocok | https://kubernetes.io/docs/concepts/security/multi-tenancy/ |
| ResourceQuota dan LimitRange untuk tetangga bising | tak terverifikasi (di luar bagian yang terbaca); praktik umum | https://kubernetes.io/docs/concepts/security/multi-tenancy/ |
| RBAC: Role, ClusterRole, binding, aditif tanpa deny | cocok | https://kubernetes.io/docs/reference/access-authn-authz/rbac/ |
| Praktik baik RBAC: hindari wildcard dan cluster-admin, `system:masters`, list dan watch Secret sama sensitif, token service account, hak membuat Pod memberi akses Secret | cocok | https://kubernetes.io/docs/concepts/security/rbac-good-practices/ |
| NetworkPolicy: butuh plugin penegak, default non-isolated, aditif, dua sisi, selektor | cocok | https://kubernetes.io/docs/concepts/services-networking/network-policies/ |
| Pod Security Standards: privileged, baseline, restricted; rincian restricted | cocok untuk tiga profil dan baseline; rincian restricted tak terverifikasi (terpotong) | https://kubernetes.io/docs/concepts/security/pod-security-standards/ |
| Pod Security Admission bawaan; mode enforce, audit, warn; label namespace | cocok | https://kubernetes.io/docs/concepts/security/pod-security-admission/ |
| `readOnlyRootFilesystem` dan `allowPrivilegeEscalation: false` pada securityContext | cocok | https://kubernetes.io/docs/tasks/configure-pod-container/security-context/ |
| `runAsNonRoot`, `capabilities.drop`, `seccompProfile` pada securityContext | tak terverifikasi (tidak terlihat pada teks yang terbaca); pengetahuan umum | https://kubernetes.io/docs/tasks/configure-pod-container/security-context/ |
| Secret tidak terenkripsi default di etcd; langkah minimal: enkripsi at rest, RBAC, batasi per container, penyimpan eksternal | cocok | https://kubernetes.io/docs/concepts/configuration/secret/ |
| StatefulSet: identitas stabil, headless Service, PVC per replika, PVC tidak dihapus, urutan, perbaikan manual saat macet | cocok | https://kubernetes.io/docs/concepts/workloads/controllers/statefulset/ |
| Ingress dibekukan dan Gateway direkomendasikan; Ingress butuh controller | cocok | https://kubernetes.io/docs/concepts/services-networking/ingress/ |
| Gateway API: kind stabil GatewayClass, Gateway, HTTPRoute, GRPCRoute; add-on; berorientasi peran | cocok | https://kubernetes.io/docs/concepts/services-networking/gateway/ |
| Deployment: pod template memicu rollout, revisi baru, rollback | cocok | https://kubernetes.io/docs/concepts/workloads/controllers/deployment/ |
| Urutan upgrade control plane dahulu, kubelet tak boleh lebih baru, jangan lewati minor, drain sebelum upgrade kubelet minor | cocok (tanpa angka batas) | https://kubernetes.io/releases/version-skew-policy/ |
| `kubectl drain`, `--ignore-daemonsets`, interaksi PDB | cocok | https://kubernetes.io/docs/tasks/administer-cluster/safely-drain-node/ |
| PDB hanya untuk gangguan sukarela via Eviction API; tak membatasi rolling update; kebijakan eviksi pod tak sehat | cocok | https://kubernetes.io/docs/concepts/workloads/pods/disruptions/ |
| Terkelola lawan swakelola; tiga mesin control plane, etcd dipisah dan dicadangkan; lintas zona | cocok | https://kubernetes.io/docs/setup/production-environment/ |
| Hindari `latest`, digest tak berubah | cocok | https://kubernetes.io/docs/concepts/containers/images/ |
| Alternatif lebih sederhana, kesalahan umum, pilihan database di klaster, strategi bertahap PSA | praktik umum, bukan klaim sumber | - |
| Nomor versi Kubernetes | sengaja tidak diklaim | - |

## Verifikasi (2026-11-05): belum
Tidak mengutip standar atau produk tertentu. Isinya praktik umum. Perlu keputusan pemilik: diterima sebagai praktik umum, atau dicek ke dokumentasi Kubernetes.
Status `verified` tetap belum sampai alasan ini tertutup.

## Verifikasi (2026-11-06)
Kriteria praktik umum: referensi resmi atau terkemuka menjelaskan topik ini sebagai praktik umum. Detail spesifik organisasi ini tidak diverifikasi dan tetap menjadi praktik internal.
- Kubernetes 1.34, liveness, readiness, startup probes: https://v1-34.docs.kubernetes.io/docs/concepts/configuration/liveness-readiness-startup-probes/
- Kubernetes 1.34, resource management untuk pod dan container: https://v1-34.docs.kubernetes.io/docs/concepts/configuration/manage-resources-containers/
