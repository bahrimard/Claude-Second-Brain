---
node_id: reg-bi-uu-3-2011-transfer-dana
node_para: resource
title: UU 3/2011 tentang Transfer Dana
type: regulation
status: aktif
source: doc
updated: 2026-10-30
verified: 2026-10-30
summary: Dasar hukum transfer dana: perintah, pengaksepan, tanggung jawab dan kompensasi keterlambatan, bukti elektronik, sanksi administratif BI dan pidana. Terikat bank dan badan usaha bukan bank berizin BI.
part_of: [Regulasi Bank Indonesia untuk PJP]
relates: [PBI 10 2024 penerapan APU PPT dan PPPSPM, PBI 10 2025 pengaturan industri sistem pembayaran, PBI 23-6-2021 penyedia jasa pembayaran, PBI 3 2023 pelindungan konsumen Bank Indonesia (dicabut PBI 6 2026), Skenario uji - normal anomaly dan abnormal flow]
amends: []
supersedes: []
depends_on: []
---
## Inti
- **UU 3/2011 tentang Transfer Dana**, diundangkan 23 Maret 2011; berlaku sejak diundangkan (Pasal 91).
- **Status aktif** (BPK); belum dicek terhadap UU 4/2023 (**belum terkonfirmasi**).
- **Terikat**: bank dan badan usaha bukan bank berbadan hukum Indonesia (Pasal 1 angka 2), yang berizin BI (Pasal 69).
- **Kewajiban inti**: aksep perintah hari itu juga (Pasal 16); tanggung jawab sampai penerima akhir (Pasal 20); tetap bertanggung jawab saat bencana (Pasal 21); kompensasi (Pasal 19, 54-56); beban pembuktian pada penyelenggara (Pasal 78).
- **Tanpa pasal retensi atau kerahasiaan data nasabah** khusus (kecuali Pasal 6 dan Pasal 16 ayat 2 huruf b).
- **Sanksi**: administratif BI (Pasal 74) dan pidana (Pasal 79-88), hingga 20 tahun dan Rp20 miliar (Pasal 84).

## Detail
### Kewajiban kunci untuk penyelenggara sistem
| Kewajiban | Pasal | Implikasi perancangan |
|---|---|---|
| Pengaksepan segera pada tanggal yang sama; penyimpangan hanya dengan alasan wajar (paling lambat hari kerja berikutnya) atau kesepakatan yang terekam | 16 | Pencatatan waktu terima dan waktu aksep; SLA internal |
| Pengaksepan dianggap terjadi saat pendebitan rekening atau penerbitan perintah ke penerima | 17 | Titik komitmen: debit atau kirim, bukan hanya respons ke klien |
| Menolak dengan alasan wajar paling lambat hari kerja berikutnya; wajib memberitahu penolakan beserta alasannya pada tanggal penolakan | 19 ayat 1, 2 | Notifikasi penolakan dan kode alasan |
| Bila sudah aksep tapi tidak melaksanakan: bayar jasa, bunga, atau kompensasi sejak aksep sampai dana kembali | 19 ayat 3 | Rekonsiliasi dan penghitungan kompensasi |
| Bertanggung jawab atas pelaksanaan sampai penerima akhir mengaksep; tetap bertanggung jawab walau bencana atau kegagalan sistem kliring/transfer dana | 20, 21 | Tidak bisa berlindung di force majeure sistem; BCP dan DR |
| Penerima wajib segera melaksanakan setelah aksep (kecuali penundaan sesuai hukum atau permintaan pihak berwenang) | 41 | Jalur hold hukum |
| Keterlambatan: bayar jasa, bunga, kompensasi ke penerima; hak regres bila sebab di penyelenggara lain; kekeliruan wajib segera dikoreksi | 54, 55, 56 | Alur koreksi, pembatalan, dan regres antarpenyelenggara |
| Beban pembuktian ada pada penyelenggara dan/atau pengendali sistem transfer dana | 78 | Log transaksi yang utuh dan dapat dibuktikan |
| Informasi elektronik, dokumen elektronik, hasil cetaknya adalah alat bukti sah; tanda tangan elektronik sah | 76, 77 | Integritas dan jejak audit sebagai bukti |
| Laporan, keterangan, penjelasan kepada BI; BI memantau langsung dan tidak langsung | 72, 73 | Pelaporan berkala |
| Sanksi administratif bila tidak memenuhi pemantauan atau pelaporan: teguran tertulis, denda administratif, pembekuan sementara, pencabutan izin | 74 | Kepatuhan pelaporan |

### Pidana yang relevan bagi desain keamanan
| Perbuatan | Pasal | Ancaman maksimum |
|---|---|---|
| Menyelenggarakan tanpa izin | 79 | 3 tahun atau Rp3 miliar; wajib hentikan kegiatan |
| Membuat atau menyimpan sarana perintah transfer dana secara melawan hukum | 80 ayat 1 | 2 tahun atau Rp2 miliar |
| Memindahkan dana lewat perintah transfer dana palsu | 81 | 5 tahun atau Rp5 miliar |
| Mengubah atau menghapus informasi perintah transfer dana untuk keuntungan | 83 | 2 tahun atau Rp1 miliar |
| Merusak sistem transfer dana | 84 | 20 tahun dan Rp20 miliar |
| Pengurus atau pegawai penyelenggara pelaku Pasal 80, 81, 83 | 86 | Pidana pokok ditambah sepertiga |
| Korporasi dan/atau pengurusnya dapat dipidana (Pasal 80-85) | 87 | Pidana pokok korporasi: denda maksimum ditambah dua pertiga (ayat 4) |

### Riwayat dan hubungan
- Aturan pelaksana banyak didelegasikan ke PBI (isi perintah, tata cara, kompensasi keterlambatan, perizinan). Ketentuan transfer dana lain tetap berlaku sepanjang tidak bertentangan (Pasal 90). Peralihan: badan usaha non-badan hukum wajib berbadan hukum dalam 2 tahun (Pasal 89).
- APU-PPT pada transfer dana diatur di [[PBI 10 2024 penerapan APU PPT dan PPPSPM]] (Pasal 42-43 PBI itu); rezim industri kini di [[PBI 10 2025 pengaturan industri sistem pembayaran]]; perizinan PJP di [[PBI 23-6-2021 penyedia jasa pembayaran]]; konsumen di [[PBI 3 2023 pelindungan konsumen Bank Indonesia (dicabut PBI 6 2026)]].

### Implikasi arsitektur dan operasi
- Titik aksep (Pasal 17), jejak waktu, dan ketahanan sistem (Pasal 21) menentukan desain status transaksi dan DR: [[BCP dan DR (BIA RTO-RPO strategi latihan)]], [[Skenario uji - normal anomaly dan abnormal flow]]. Log tidak dapat diubah mendukung beban pembuktian: [[SRE dan observabilitas (SLI SLO alert postmortem)]].

### Yang belum terkonfirmasi
- Pengaruh UU 4/2023 (P2SK) dan perubahannya (disebut ada UU 4/2026) serta KUHP baru terhadap pasal pidana UU ini: **tidak diperiksa**; perlu telaah hukum.
- Tidak ada ketentuan retensi dan kerahasiaan di UU ini; angkanya ada di PBI dan UU lain (tidak dibaca di sini).
- Putaran 2 (2026-10-30): membaca teks resmi UU (JDIH Kemenkeu) dan status di basis data BPK.

Sumber dibaca: JDIH Kemenkeu, UU 3/2011 teks lengkap, diakses 2026-10-30; JDIH BPK, halaman UU 3/2011 (status, tanggal), diakses 2026-10-30.
