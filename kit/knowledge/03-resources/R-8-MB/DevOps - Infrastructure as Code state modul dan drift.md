---
node_id: met-devops-iac
node_para: resource
title: Infrastructure as Code (IaC) - state, modul, pipeline, drift, dan perlindungan
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-06
summary: Cara membangun dan menjalankan IaC: deklaratif vs imperatif, state jarak jauh dan rahasia, modul, pemisahan lingkungan, plan-review-apply, drift, impor, policy as code, uji, dan proteksi penghancuran.
part_of: [DevOps cloud container dan IaC]
relates: [CI-CD dan manajemen rilis, DevOps - pelaksanaan CI-CD dan GitOps, DevOps - fondasi cloud landing zone IAM jaringan dan biaya, DevOps - keamanan cloud dan rantai pasok perangkat lunak, DevOps - platform engineering metrik DORA dan jalur emas, DevOps - Kubernetes objek inti keamanan dan kapan jangan dipakai, Secure SDLC - keamanan dalam siklus pengembangan, Backend - keamanan data - klasifikasi enkripsi kunci dan siklus hidup, Git - keamanan repo - secret rantai pasok tanda tangan dan cadangan, Test automation - data uji dan lingkungan, BCP dan DR (BIA RTO-RPO strategi latihan), DBA - backup restore PITR dan uji pemulihan, Operasi dan perbaikan berkelanjutan]
---
## Inti
- **Infrastruktur adalah kode** lewat pipeline; perubahan manual di produksi adalah insiden.
- **Deklaratif untuk sebagian besar infrastruktur**; imperatif hanya untuk sekali jalan.
- **State paling sensitif**: jarak jauh, terkunci, terenkripsi; anggap memuat rahasia.
- **Plan, review manusia, lalu apply dari pipeline**; apply dari laptop tidak dipakai di produksi.
- **Sumber daya stateful** (database, volume, bucket, kunci) wajib persetujuan dan proteksi.
- **Drift dideteksi terjadwal**; tiap drift dikembalikan ke kode atau diserap ke kode.
- **Setiap komponen punya pemilik tim**; blast radius dibatasi per lingkungan dan domain.

Kebijakan rilis di [[CI-CD dan manajemen rilis]] ([[Operasi dan perbaikan berkelanjutan]]); pipeline di [[DevOps - pelaksanaan CI-CD dan GitOps]]; fondasi cloud di [[DevOps - fondasi cloud landing zone IAM jaringan dan biaya]].

## Detail
### Deklaratif lawan imperatif
| Aspek | Deklaratif | Imperatif |
|---|---|---|
| Yang ditulis | Keadaan akhir yang diinginkan | Urutan perintah |
| Idempotensi | Datang dari alat (hitung selisih) | Harus ditulis sendiri di skrip |
| Pratinjau | Natural (plan, change set) | Sulit; perlu mode dry-run buatan sendiri |
| Drift | Dapat dibandingkan dengan keadaan nyata | Tidak ada model "seharusnya" |
| Cocok untuk | Jaringan, IAM, database terkelola, kluster | Migrasi sekali jalan, bootstrap, glue code |
| Risiko | Salah baca selisih, penggantian sumber daya | Eksekusi ganda, keadaan setengah jadi |

Pola campuran umum: alat deklaratif membangun infrastruktur, lalu konfigurasi di dalam mesin atau kluster diurus lewat manajemen konfigurasi atau GitOps ([[DevOps - pelaksanaan CI-CD dan GitOps]], [[DevOps - Kubernetes objek inti keamanan dan kapan jangan dipakai]]).

### Peta alat (konseptual)
| Alat | Gaya | Catatan konseptual |
|---|---|---|
| Terraform dan OpenTofu | Deklaratif, bahasa konfigurasi sendiri | OpenTofu adalah fork Terraform yang dihosting di bawah Linux Foundation; format state dan provider umumnya kompatibel pada tahap awal fork. Cek lisensi dan kompatibilitas versi ke dokumen resmi sebelum memilih; catatan ini tidak mengklaim keduanya |
| Pulumi | Deklaratif lewat bahasa pemrograman umum | Program dijalankan untuk menghasilkan keadaan yang diinginkan; unit pengelolaan bernama stack |
| CloudFormation | Deklaratif, khusus satu penyedia | Change set untuk pratinjau, drift detection bawaan, kebijakan penghapusan per sumber daya |
| Alat khusus penyedia lain (mis. Bicep, Deployment Manager) | Deklaratif | Pilih bila organisasi terkunci pada satu penyedia dan ingin dukungan fitur terbaru |

Pilih berdasarkan: ekosistem provider yang dipakai, keahlian tim, kebutuhan multi-cloud (bila nyata, bukan spekulatif), dukungan uji dan policy, serta kejelasan lisensi dan dukungan jangka panjang. Satu alat utama per organisasi lebih murah daripada tiga alat "terbaik per kasus".

### Manajemen state
| Praktik | Alasan |
|---|---|
| State jarak jauh dengan backend yang mendukung penguncian | Dua apply bersamaan merusak state; penguncian hanya berlaku bila backend mendukungnya (cek tiap backend) |
| Enkripsi saat disimpan dan saat transit, akses dibatasi, log akses diaktifkan | State dan file plan tersimpan memuat nilai konfigurasi sensitif dalam teks biasa; menandai variabel sebagai sensitive hanya menyembunyikan dari keluaran |
| Hanya identitas pipeline yang boleh menulis state | Manusia cukup membaca; menulis lewat pipeline menjaga jejak audit |
| Versi bucket state aktif dan ada cadangan | Pemulihan dari state yang rusak atau terhapus |
| State dipecah per lingkungan dan per lapisan (jaringan, data, aplikasi) | Memperkecil blast radius dan waktu plan |
| Jangan commit state lokal ke Git; jangan taruh file plan di artefak yang bisa diunduh luas | Alasan sama: isinya sensitif ([[Git - keamanan repo - secret rantai pasok tanda tangan dan cadangan]]) |
| Berbagi keluaran antar-state secukupnya | Pembacaan state lain memberi akses ke isinya; kurangi dengan keluaran eksplisit atau data source |

Bucket dan identitas penyimpan state itu sendiri dibuat sekali lewat langkah bootstrap terpisah (bisa manual terdokumentasi atau state lokal sementara yang dimigrasikan). Jangan membuat lingkaran: state yang mengelola bucket state-nya sendiri tanpa jalur pemulihan.

### Modul dan komposisi
- **Modul = abstraksi arsitektur** (mis. "layanan privat dengan database dan antrean"), bukan pembungkus tipis satu sumber daya. Jika nama modul sama dengan nama tipe sumber daya, pakai sumber daya langsung.
- **Pohon modul dangkal**: komposisikan modul di lapisan atas, jangan bersarang dalam. Modul yang dangkal lebih mudah dipakai ulang dalam kombinasi berbeda.
- Modul bersama diversi (tag atau registry internal) dan dipin di pemanggil; perubahan modul bersama melewati ulasan pemilik modul.
- Antarmuka modul kecil: variabel bertipe dan tervalidasi, keluaran seperlunya, bawaan yang aman (privat, terenkripsi, logging hidup).
- Hindari modul "serba bisa" dengan puluhan flag; lebih baik dua modul sempit.

### Pemisahan lingkungan
| Pendekatan | Kelebihan | Kekurangan | Cocok bila |
|---|---|---|---|
| Direktori atau root per lingkungan, modul sama | Eksplisit, state terpisah, mudah dibaca | Sedikit duplikasi | Pilihan bawaan untuk produksi fintech |
| Workspace atau stack per lingkungan dalam satu root | Duplikasi kecil | State sama-sama dekat, salah pilih workspace berbahaya, izin sulit dibedakan | Lingkungan sementara atau sangat mirip |
| Akun atau langganan terpisah per lingkungan | Isolasi IAM dan biaya terkuat ([[DevOps - fondasi cloud landing zone IAM jaringan dan biaya]]) | Butuh landing zone | Produksi vs non-produksi |

Aturan: produksi dan non-produksi tidak berbagi state, kredensial pipeline, maupun akun bila bisa dihindari. Perbedaan antar-lingkungan hanya di variabel (ukuran, jumlah replika, nama), bukan di struktur kode ([[CI-CD dan manajemen rilis]], bagian kesetaraan lingkungan; data uji di [[Test automation - data uji dan lingkungan]]).

### Alur plan, review, apply
1. PR atau MR mengubah kode IaC; pipeline menjalankan format, validasi statis, pemindaian keamanan, uji, dan **plan**.
2. Hasil plan dipublikasikan di PR sebagai ringkasan (tambah, ubah, ganti, hancurkan) dan **sumber daya yang akan dihancurkan atau diganti disorot**.
3. Peninjau membaca plan, bukan hanya diff kode. Perubahan produksi disetujui oleh orang berbeda dari penulis ([[CI-CD dan manajemen rilis]], pemisahan tugas).
4. Setelah merge, pipeline **apply memakai rencana yang disimpan** (artefak plan yang sama), atau menghitung ulang dan gagal bila berbeda dari yang disetujui.
5. Identitas pipeline berhak istimewa tetapi sementara (kredensial jangka pendek lewat federasi OIDC bila platform mendukung), bukan kunci statis ([[DevOps - keamanan cloud dan rantai pasok perangkat lunak]]).
6. Pasca-apply: smoke test infrastruktur, simpan log dan plan sebagai bukti audit.

Contoh potongan pipeline (ilustratif, nama generik):
```yaml
stages: [validate, plan, approve, apply]
plan:
  script:
    - iac fmt -check && iac validate
    - iac plan -out=plan.bin          # simpan rencana
    - iac show-summary plan.bin       # ringkasan tambah/ubah/hancurkan ke PR
apply:
  needs: [approve]                    # persetujuan manusia, bukan penulis
  script:
    - iac apply plan.bin              # rencana yang sama yang disetujui
```
Plan yang disimpan itu sendiri sensitif: perlakukan sebagai artefak rahasia, masa simpan pendek, akses terbatas.

### Deteksi drift
| Sumber drift | Contoh | Tindakan |
|---|---|---|
| Perubahan manual saat insiden | Pelonggaran security group, ukuran instans | Serap ke kode lewat PR atau kembalikan; catat di postmortem |
| Layanan atau penyedia mengubah nilai bawaan | Properti yang diisi otomatis | Nyatakan eksplisit di kode atau abaikan terarah dengan komentar alasan |
| Sumber daya dibuat di luar IaC | Bucket "sementara" | Impor atau hapus |

- Jalankan plan terjadwal (mode baca-saja untuk pencocokan) dan beri kode keluar khusus bila ada selisih; kirim temuan ke saluran pemilik, bukan ke kotak surat umum.
- Alat penyedia juga punya deteksi drift bawaan, tetapi cakupannya terbatas pada tipe sumber daya yang didukung dan properti yang dinyatakan eksplisit; tipe tak didukung ditandai tak dicek.
- Jangan "memperbaiki" drift dengan apply buta di produksi: baca dulu apa yang akan hilang. Opsi ignore-changes dipakai hemat dan terdokumentasi.
- Hindari menarget sebagian sumber daya sebagai kebiasaan; itu sendiri sumber drift yang tak terlihat.

### Mengimpor sumber daya yang sudah ada
1. Inventarisasi sumber daya yang akan diambil alih; tentukan pemilik dan state tujuan.
2. Tulis blok konfigurasi (boleh dibantu generator bila alat menyediakan) dan impor secara deklaratif sehingga langkahnya ikut ditinjau, bukan perintah ad hoc di terminal.
3. Jalankan plan sampai **bersih (tanpa perubahan)** sebelum menambah perubahan lain. Pisahkan PR impor dari PR modifikasi.
4. Cadangkan state sebelum impor; impor tidak mengubah sumber daya nyata, tetapi plan lanjutan bisa.
5. Hati-hati sumber daya berstatus data: tambahkan proteksi penghancuran sebelum apply pertama.

### Policy as code
Aturan dituliskan sebagai kode dan dievaluasi otomatis terhadap plan atau manifest sebelum apply.
| Contoh aturan (kebijakan internal, bukan kutipan regulasi) | Titik evaluasi |
|---|---|
| Tidak ada bucket atau penyimpanan publik | Plan di CI |
| Enkripsi wajib untuk database dan volume | Plan di CI |
| Tag wajib: pemilik, lingkungan, pusat biaya | Plan di CI dan kebijakan organisasi cloud |
| Tidak ada aturan jaringan masuk dari seluruh internet ke port admin | Plan di CI |
| Hanya wilayah yang diizinkan | Plan di CI dan guardrail tingkat organisasi akun ([[DevOps - fondasi cloud landing zone IAM jaringan dan biaya]]) |

Open Policy Agent (OPA) adalah mesin kebijakan serbaguna dengan bahasa kebijakan deklaratif (Rego) dan sudah dipakai untuk validasi plan IaC serta pipeline CI/CD; ada juga mesin kebijakan bawaan platform IaC komersial. Dua lapis disarankan: **cek di PR (cepat, umpan balik ke penulis)** dan **guardrail di tingkat organisasi cloud (tidak bisa dilewati pipeline)**. Pengecualian kebijakan punya pemilik, alasan, dan tanggal kedaluwarsa.

### Pengujian IaC
| Tingkat | Isi | Biaya |
|---|---|---|
| Statis | Format, validasi sintaks, linter, pemindai miskonfigurasi | Murah, setiap commit |
| Plan | Uji aturan terhadap rencana tanpa membuat apa pun (termasuk policy as code); beberapa alat mendukung mock provider | Murah, setiap PR |
| Integrasi | Terapkan modul ke akun sandbox, assert, lalu hancurkan otomatis | Sedang, per perubahan modul atau malam hari |
| Kontrak modul | Contoh pemakaian modul di repo yang selalu bisa di-plan | Murah |

Alat uji bawaan beberapa platform IaC membuat infrastruktur singkat sungguhan untuk uji tingkat integrasi dan berusaha menghancurkannya setelahnya. Pastikan ada penyapu sisa sumber daya dan pagu anggaran di akun sandbox ([[Kapasitas dan biaya operasi (capacity planning FinOps)]]).

### Rahasia
- **Jangan menaruh rahasia di kode IaC, variabel file di repo, atau nilai bawaan.** Hanya nama variabel atau rujukan ke pengelola rahasia (H11).
- Rahasia yang dibuat IaC (kata sandi awal database) tetap masuk state: ganti dengan pengelolaan rahasia terkelola dan rotasi otomatis, atau tarik nilai saat runtime dari pengelola rahasia alih-alih menuliskannya lewat IaC.
- Variabel sensitif ditandai sensitive agar tidak tercetak di log, tetapi itu tidak melindungi state; lindungi state ([[Backend - keamanan data - klasifikasi enkripsi kunci dan siklus hidup]]).
- Identitas pipeline: kredensial jangka pendek, hak minimal, terpisah per lingkungan.
- Pindai repo dan riwayat untuk rahasia yang bocor ([[Git - keamanan repo - secret rantai pasok tanda tangan dan cadangan]]).

### Perubahan berisiko dan perlindungannya
| Risiko | Perlindungan |
|---|---|
| Sumber daya stateful diganti atau dihancurkan (database, volume, bucket, kunci enkripsi) | Proteksi penghancuran di kode (mis. aturan lifecycle prevent-destroy, deletion protection di sumber daya, kebijakan penghapusan retain atau snapshot) **ditambah** pemeriksaan plan di CI yang menggagalkan bila ada hancur atau ganti pada tipe yang dilindungi |
| Menghapus blok konfigurasi memicu hancur | Aturan penghancuran di kode tidak mencegah penghancuran akibat blok dihapus; lepaskan dari state dulu bila sumber daya harus dipertahankan, dan tinjau plan |
| Perubahan nama atau pindah modul terbaca sebagai hancur lalu buat | Gunakan pernyataan pemindahan (moved) atau perintah pemindahan state agar tidak ada penghancuran |
| Salah target lingkungan | Kredensial dan backend per lingkungan, nama lingkungan di judul plan, produksi hanya lewat pipeline |
| Apply gagal di tengah | Rencana disimpan, state terkunci dan terversi, runbook pemulihan state |
| Perubahan jaringan atau IAM memutus akses | Perubahan bertahap, jalur akses darurat (break-glass) yang tidak bergantung pada komponen yang diubah |
| Data tak terpulihkan | Cadangan dan uji pemulihan ada **sebelum** perubahan ([[DBA - backup restore PITR dan uji pemulihan]], H16 untuk database produksi) |

Untuk database produksi, perubahan lewat IaC (topologi, parameter, versi) tetap melewati gerbang H16; IaC tidak menggantikan [[DBA - perubahan skema migrasi data dan upgrade versi]].

### Kepemilikan
| Hal | Praktik |
|---|---|
| Repo | CODEOWNERS per direktori modul dan per lingkungan ([[Git - keamanan repo - secret rantai pasok tanda tangan dan cadangan]]) |
| Modul bersama | Satu tim pemilik, jadwal rilis, changelog, dan kebijakan kompatibilitas |
| State dan akun | Pemilik terdaftar, rotasi akses ditinjau berkala |
| Sumber daya | Tag pemilik wajib; sumber daya tanpa pemilik dijadwalkan untuk dihapus ([[DevOps - fondasi cloud landing zone IAM jaringan dan biaya]]) |
| Platform | Tim platform menyediakan jalur emas (modul dan pipeline baku); tim layanan memakainya ([[DevOps - platform engineering metrik DORA dan jalur emas]]) |

### Anti-pattern
- Apply dari laptop ke produksi; state lokal; satu state raksasa untuk semua lingkungan.
- Plan tidak dibaca ("apply saja, plan-nya panjang"); apply tanpa rencana yang disetujui.
- Rahasia di variabel file atau di nilai bawaan; menganggap "sensitive" sama dengan terenkripsi.
- Modul pembungkus tipis dan pohon modul bersarang dalam.
- Mematikan penguncian state agar pipeline "tidak macet".
- Drift dibiarkan dan diatasi dengan apply besar saat insiden.
- Proteksi penghancuran dipasang di mana-mana sampai tak ada yang bisa diubah, lalu dilepas massal.

### Kapan jangan
- Jangan memaksa IaC penuh untuk percobaan sekali buang di sandbox; cukup beri tag dan pagu biaya, lalu bersihkan.
- Jangan memilih multi-cloud abstrak demi "bebas lock-in" bila hanya satu penyedia dipakai ([[DevOps - fondasi cloud landing zone IAM jaringan dan biaya]]).
- Jangan mengimpor massal sumber daya yang tak punya pemilik; tetapkan pemilik dulu atau hapus.
- Jangan menyalin semua perubahan konsol ke kode secara otomatis tanpa tinjau; hasilnya mewarisi kesalahan konfigurasi.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| State Terraform menyimpan nilai rahasia dalam teks biasa; sensitive hanya menyembunyikan di keluaran; file plan juga memuat nilai tersebut; enkripsi at rest, akses terbatas, dan state jarak jauh direkomendasikan | cocok | https://developer.hashicorp.com/terraform/language/state/sensitive-data ; https://developer.hashicorp.com/terraform/cli/commands/plan |
| Penguncian state terjadi otomatis saat operasi yang dapat menulis state dan hanya bila backend mendukung; mematikan lock tidak disarankan | cocok | https://developer.hashicorp.com/terraform/language/state/locking |
| State jarak jauh dipakai bersama tim dan dapat membagi keluaran antar-konfigurasi | cocok (peringatan keamanan berbagi state tidak ada di halaman itu; saran "keluaran eksplisit" adalah praktik umum) | https://developer.hashicorp.com/terraform/language/state/remote |
| prevent_destroy menolak plan yang menghancurkan, tetapi tidak mencegah penghancuran bila blok konfigurasi dihapus; dipakai hemat | cocok | https://developer.hashicorp.com/terraform/language/meta-arguments/lifecycle |
| Plan dapat disimpan dengan -out lalu di-apply; plan hanya-refresh untuk mencocokkan state dengan perubahan di luar; kode keluar khusus untuk selisih; hindari target untuk deteksi drift | cocok | https://developer.hashicorp.com/terraform/cli/commands/plan |
| Impor deklaratif lewat blok import butuh blok resource yang cocok dan dapat membantu menghasilkan konfigurasi | cocok | https://developer.hashicorp.com/terraform/language/import |
| Modul: pembungkus tipis tidak direkomendasikan; pohon modul dangkal lebih baik; penggunaan berlebihan menyulitkan | cocok | https://developer.hashicorp.com/terraform/language/modules/develop |
| Perintah uji bawaan: berkas .tftest.hcl atau .tftest.json; run apply membuat infrastruktur singkat; run plan tidak | cocok (nomor versi sengaja tidak dikutip) | https://developer.hashicorp.com/terraform/language/tests |
| OpenTofu adalah fork Terraform yang dikelola di bawah Linux Foundation (LF Projects) | cocok (fork dan hosting); lisensi OpenTofu dan batas kompatibilitas versi tak terverifikasi: halaman yang dibaca tidak menyatakan lisensi | https://opentofu.org/faq/ ; https://opentofu.org/docs/intro/ |
| Pulumi mendefinisikan infrastruktur dengan bahasa pemrograman umum; unit stack per lingkungan; Pulumi Cloud sebagai backend terkelola | cocok | https://www.pulumi.com/docs/iac/concepts/ |
| CloudFormation: change set untuk pratinjau sebelum eksekusi, termasuk apa yang dihapus atau diganti | cocok | https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-changesets.html |
| CloudFormation: deteksi drift hanya untuk tipe yang mendukung dan properti yang diset eksplisit; tidak mencakup nested stack otomatis | cocok | https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-stack-drift.html |
| CloudFormation: DeletionPolicy Retain/Snapshot melindungi sumber daya saat stack dihapus atau blok dibuang, tetapi tidak saat sumber daya diganti | cocok | https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-attribute-deletionpolicy.html |
| OPA: mesin kebijakan serbaguna, bahasa Rego, ada use case CI/CD dan validasi plan Terraform | cocok | https://www.openpolicyagent.org/docs |
| Daftar contoh aturan kebijakan, dua lapis pengecekan, kredensial pipeline jangka pendek, pemisahan state per lingkungan, uji bertingkat, kepemilikan dan tag | praktik umum, bukan klaim sumber | - |
| Lisensi Terraform dan OpenTofu serta nomor versi fitur | tak terverifikasi (sengaja tidak diklaim) | https://opentofu.org/faq/ (hanya menyebut perubahan lisensi Terraform ke BUSL; lisensi OpenTofu tidak dinyatakan) |

Catatan ini rujukan metode, bukan nasihat hukum, pernyataan kepatuhan, atau keputusan rilis.

## Verifikasi (2026-11-05): belum
Tidak mengutip standar atau produk tertentu. Isinya praktik umum. Perlu keputusan pemilik: diterima sebagai praktik umum, atau dicek ke dokumentasi alat IaC yang dipakai.
Status `verified` tetap belum sampai alasan ini tertutup.

## Verifikasi (2026-11-06)
Kriteria praktik umum: referensi resmi atau terkemuka menjelaskan topik ini sebagai praktik umum. Detail spesifik organisasi ini tidak diverifikasi dan tetap menjadi praktik internal.
- Terraform, konfigurasi backend (state, remote backend, locking, migrasi): https://developer.hashicorp.com/terraform/language/v1.5.x/settings/backends/configuration
