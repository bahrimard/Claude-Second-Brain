---
node_id: met-dba-keamanan-akses
node_para: resource
title: DBA - keamanan database: akses, enkripsi, audit, dan hardening
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-05
summary: Pengamanan database dari sisi administrasi: akun dan peran hak minimal, autentikasi, akses istimewa, enkripsi transit dan diam, audit, masking, isolasi jaringan, hardening, patching, dan data non-produksi.
part_of: [Administrasi database (DBA)]
relates: [Backend - keamanan data - klasifikasi enkripsi kunci dan siklus hidup, Backend - autentikasi otorisasi secret dan akses layanan, Backend - keamanan komunikasi data koneksi dan jaringan, Secure SDLC - keamanan dalam siklus pengembangan, Metode zona jaringan dan lapis gateway, ISO 27001 2022 Annex A kontrol, Privacy by design RoPA dan DPIA, DBA - backup restore PITR dan uji pemulihan, DBA - praktik per engine dan terkelola lawan self-hosted]
---
## Inti
- **Database target bernilai tertinggi**; keamanan berlapis: jaringan, identitas, hak, enkripsi, audit.
- **Hak minimal, deny by default** tiap akun; akun aplikasi bukan pemilik skema atau superuser.
- **Akses DBA terpisah dari akun harian**: bastion, MFA, persetujuan, durasi terbatas, sesi tercatat.
- **Tak ada akun bersama atau bawaan aktif**; tindakan ditelusuri ke satu orang atau layanan.
- **Database tak terjangkau internet**; hanya zona aplikasi dan jalur manajemen ([[Metode zona jaringan dan lapis gateway]]).
- **Enkripsi transit dan diam**, kunci terpisah ([[Backend - keamanan data - klasifikasi enkripsi kunci dan siklus hidup]]). **Audit aksi penting** tersimpan terpisah dan tak bisa diubah.
- **Kredensial dari pengelola rahasia**, dirotasi (RULES H11); kripto sendiri dilarang (H13). Fitur per engine: [[DBA - praktik per engine dan terkelola lawan self-hosted]].

## Detail
### Model akun dan peran
| Jenis akun | Hak | Catatan |
|---|---|---|
| Akun aplikasi (per layanan) | Hanya operasi dan objek yang dibutuhkan (DML pada tabel tertentu, eksekusi prosedur) | Bukan owner, tanpa DDL, tanpa akses lintas skema yang tak perlu |
| Akun migrasi skema | DDL pada skema aplikasi | Dipakai hanya saat migrasi; kredensial terpisah |
| Akun pelaporan | Baca saja, tampilan atau replika | Batasi kolom sensitif; tidak ke produksi utama bila beban berat |
| Akun pemantauan | Metrik dan statistik, bukan data | Hak minimal bawaan engine untuk monitoring |
| Akun DBA individu | Hak administratif sesuai peran | Perorangan, MFA, bastion, sesi tercatat |
| Akun darurat (break glass) | Akses penuh sementara | Disimpan di brankas, penggunaan memicu alarm dan tinjauan |
| Akun pihak ketiga | Hak minimal, masa berlaku | Dicabut saat selesai |

Gunakan **peran (role)** untuk mengelompokkan hak dan beri pengguna peran, bukan hak langsung. Tinjau akses berkala dan cabut yang tak terpakai ([[Backend - autentikasi otorisasi secret dan akses layanan]]).

### Autentikasi
| Aspek | Praktik |
|---|---|
| Metode | Autentikasi terpusat (direktori atau IdP) bila didukung; sertifikat atau token berumur pendek untuk layanan; sandi kuat dan dirotasi bila terpaksa |
| Manusia | MFA untuk akses administratif, melalui bastion |
| Layanan | Identitas layanan unik, kredensial dari pengelola rahasia, rotasi terjadwal |
| Akun bawaan | Ganti sandi, nonaktifkan, atau ganti nama; hapus akun contoh dan basis data contoh |
| Penguncian | Batas percobaan gagal, peringatan pada anomali |
| Sandi | Kebijakan kekuatan, tidak ditanam di skrip, tidak ditampilkan di log atau riwayat perintah |

### Enkripsi
| Lapisan | Praktik |
|---|---|
| Saat transit | TLS modern untuk klien dan replikasi; verifikasi sertifikat; tolak koneksi tanpa enkripsi bila memungkinkan ([[Backend - keamanan komunikasi data koneksi dan jaringan]]) |
| Saat disimpan | Enkripsi volume atau fitur bawaan (enkripsi data transparan) sebagai dasar; backup juga terenkripsi ([[DBA - backup restore PITR dan uji pemulihan]]) |
| Tingkat kolom atau aplikasi | Untuk data sangat sensitif; kunci terpisah dari database |
| Kunci | Pengelola kunci (KMS atau HSM), rotasi, pembagian tugas, pencadangan kunci terpisah |
| Log dan dump | Tidak memuat data sensitif tanpa perlindungan |

### Audit dan deteksi
1. Catat login (sukses dan gagal), perubahan hak, DDL, akses data sensitif, ekspor massal, dan aksi administratif.
2. Simpan log audit di tempat terpisah dan tak dapat diubah, dengan retensi sesuai kebijakan.
3. Jaga agar audit tidak membebani performa secara berlebihan; targetkan yang penting.
4. Alarm pada pola mencurigakan: banyak gagal login, akses di luar jam, kueri massal pada tabel sensitif, perubahan hak, penggunaan akun darurat.
5. Tinjau log berkala dan jadikan bukti kontrol ([[ISO 27001 2022 Annex A kontrol]]).

### Masking dan data non-produksi
| Hal | Praktik |
|---|---|
| Masking di tampilan | Kolom sensitif dimasking untuk akun yang tidak perlu melihat nilai penuh |
| Lingkungan non-produksi | Data sintetis atau hasil masking/anonimisasi; tidak ada salinan produksi mentah (RULES H11) |
| Ekspor dan pelaporan | Terbatas, disetujui, dan dicatat |
| Pseudonimisasi | Untuk analitik; kunci pemetaan terpisah |
| Hak subjek data | Mekanisme menemukan dan menghapus data pribadi ([[Privacy by design RoPA dan DPIA]]) |

### Isolasi jaringan dan hardening
| Area | Praktik |
|---|---|
| Jaringan | Zona data, tanpa IP publik, firewall default deny, hanya port dan sumber yang dibutuhkan ([[Metode zona jaringan dan lapis gateway]]) |
| Manajemen | Bastion atau jalur manajemen khusus, MFA, sesi dicatat |
| Konfigurasi | Matikan fitur dan protokol yang tak dipakai, batasi eksekusi perintah sistem dari database, batasi akses berkas |
| Sistem operasi | Hardening, hak minimal, pembaruan, pemantauan integritas |
| Ekstensi dan plugin | Hanya yang diperlukan dan dari sumber tepercaya |
| Layanan terkelola | Titik akhir privat, kebijakan identitas awan, pembatasan jaringan |
| Benchmark | Rujuk panduan hardening yang diakui per engine dan terapkan sesuai konteks; verifikasi ke dokumentasi resmi |

### Patching dan siklus hidup
- Pantau buletin keamanan engine dan sistem operasi; nilai dan jadwalkan patch berdasarkan risiko.
- Uji patch di lingkungan setara, terapkan lewat proses perubahan ([[DBA - perubahan skema migrasi data dan upgrade versi]]).
- Jangan mempertahankan versi yang sudah tidak didukung; rencanakan upgrade sebelum akhir dukungan.
- Patch kritis dengan eksploitasi aktif dipercepat melalui jalur darurat yang tercatat.

### Pemisahan tugas dan tata kelola
Yang meminta akses bukan yang menyetujui; yang menjalankan perubahan produksi dapat ditelusuri; peninjauan hak akses berkala; bukti kontrol dikumpulkan untuk audit ([[ISO 27001 2022 Annex A kontrol]], [[Secure SDLC - keamanan dalam siklus pengembangan]]).

### Anti-pattern
Akun aplikasi berhak admin; akun bersama; sandi di skrip; database dapat dijangkau dari internet; koneksi tanpa enkripsi; tidak ada audit; data produksi mentah di uji; akun bawaan aktif; patch ditunda tanpa batas; akses DBA tanpa MFA dan pencatatan; backup tidak terenkripsi.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| Enkripsi data transparan (TDE) sebagai fitur bawaan: ada di SQL Server (disebut kompatibel dengan Availability Groups); ketersediaan di engine lain tidak dicek | tak terverifikasi (hanya SQL Server tersirat; cek dokumentasi engine yang dipakai) | https://learn.microsoft.com/en-us/sql/database-engine/availability-groups/windows/overview-of-always-on-availability-groups-sql-server |
| Hak minimal, MFA, bastion, audit, masking, hardening | tak terverifikasi (praktik umum, bukan klaim produk) | - |

## Verifikasi (2026-11-05)
Klaim yang dikutip dicek ke dokumentasi resmi atau katalog. Isi praktik umum dalam catatan ditulis dari praktik umum, bukan dikutip dari standar.
- ISO/IEC 27001:2022: https://www.kiwa.com/en/news/changes--to-isoiec-270012022/
