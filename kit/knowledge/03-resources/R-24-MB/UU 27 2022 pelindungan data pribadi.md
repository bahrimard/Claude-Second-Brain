---
node_id: reg-pdp-uu-27-2022
node_para: resource
title: UU 27/2022 tentang Pelindungan Data Pribadi
type: regulation
status: aktif
source: doc
updated: 2026-10-30
verified: 2026-10-30
summary: UU payung pelindungan data pribadi: hak subjek data, kewajiban pengendali dan prosesor, DPO, transfer lintas negara, sanksi administratif dan pidana. Mengikat semua penyelenggara sistem, termasuk bank dan PJP.
part_of: [Regulasi PDP ITE dan PSTE]
relates: [PP 33 2026 peraturan pelaksanaan UU PDP, Ringkasan kewajiban PDP ITE dan PSTE untuk perancang sistem keuangan, Privacy by design RoPA dan DPIA, Tata kelola data berbasis DAMA-DMBOK]
amends: []
supersedes: []
depends_on: []
---
## Inti
- **UU 27/2022 tentang Pelindungan Data Pribadi**, diundangkan 17 Oktober 2022 (LN 2022 No. 196).
- **Status berlaku**: masa penyesuaian 2 tahun (Pasal 74) berakhir 17 Oktober 2024; kewajiban mengikat.
- **Mengikat setiap orang, badan publik, dan organisasi internasional** (Pasal 2), juga di luar Indonesia bila berakibat hukum di RI; kecuali kegiatan pribadi.
- **Pengendali** menentukan tujuan; **prosesor** memproses atas nama pengendali (Pasal 1, 51 ayat 3).
- **Tenggat 3 x 24 jam**: perbaikan data (Pasal 30), akses (32), henti proses (40), penundaan (41), notifikasi kegagalan (46).
- **Denda administratif hingga 2 persen** pendapatan tahunan (Pasal 57 ayat 3); pidana 4-6 tahun, denda Rp4-6 miliar (Pasal 67-68); korporasi 10 kali (Pasal 70).
- Lembaga pengawas **belum terbentuk** per 2026-10-30; lihat [[Perpres Lembaga PDP (pembentukan lembaga pengawas UU PDP)]].

## Detail
### Kewajiban kunci untuk penyelenggara sistem
| Topik | Pasal | Isi singkat | Implikasi perancangan |
|---|---|---|---|
| Data spesifik | 4 ayat 2 | Mencakup kesehatan, biometrik, genetika, catatan kejahatan, data anak, data keuangan pribadi | Klasifikasi data; data keuangan pribadi masuk kategori spesifik, memicu DPIA |
| Hak subjek | 5-15 | Informasi, perbaikan, akses dan salinan, penghapusan, tarik persetujuan, keberatan keputusan otomatis, tunda/batasi, gugat ganti rugi, portabilitas | Kanal permohonan tercatat (Pasal 14), alur verifikasi, ekspor format terbaca mesin |
| Dasar pemrosesan | 20 | Enam dasar: persetujuan eksplisit, perjanjian, kewajiban hukum, kepentingan vital, tugas publik, kepentingan sah | Catat dasar per aktivitas pemrosesan |
| Persetujuan | 21-24 | Wajib informasi tujuan, retensi, hak; bukti persetujuan harus bisa ditunjukkan; persetujuan cacat batal demi hukum | Simpan consent record yang dapat diaudit |
| Rekam aktivitas | 31 | Perekaman seluruh kegiatan pemrosesan | Log pemrosesan, audit trail |
| DPIA | 34 | Wajib bila risiko tinggi: keputusan otomatis, data spesifik, skala besar, penskoran atau pemantauan sistematis, teknologi baru | Lihat [[Privacy by design RoPA dan DPIA]] |
| Keamanan | 35-39 | Langkah teknis, tingkat keamanan sesuai risiko, kerahasiaan, pengawasan pihak terlibat, cegah akses tidak sah | Lihat [[ISO 27001 2022 Annex A kontrol]] |
| Retensi dan penghapusan | 42-45 | Akhiri pemrosesan saat retensi habis atau tujuan tercapai; hapus dan musnahkan; beri tahu subjek | Jadwal retensi, job penghapusan; lihat [[Metode arsip rotasi dan siklus hidup data]] |
| Notifikasi kegagalan | 46 | Tertulis paling lambat 3 x 24 jam ke subjek dan lembaga; isi minimal: data terungkap, kapan dan bagaimana, upaya pemulihan; publik dalam hal tertentu | Runbook insiden; lihat [[SRE dan observabilitas (SLI SLO alert postmortem)]] |
| Prosesor | 51-52 | Bertindak atas perintah pengendali; sub-prosesor perlu persetujuan tertulis | Kontrak pemrosesan, daftar sub-prosesor |
| DPO | 53-54 | Wajib bila pelayanan publik, pemantauan sistematis skala besar, atau data spesifik/pidana skala besar | Lihat catatan MK di bawah |
| Transfer luar negeri | 56 | Negara tujuan setara atau lebih tinggi; bila tidak, perlindungan memadai dan mengikat; bila tidak, persetujuan subjek | Peta aliran data lintas batas, kontrak SCC |

### Riwayat dan hubungan
- Aturan pelaksana: [[PP 33 2026 peraturan pelaksanaan UU PDP]] (terbit Juli 2026, berlaku 16 Januari 2027 menurut sumber sekunder). Lembaga: Perpres belum terbit.
- **Putusan MK 151/PUU-XXII/2024**: tercantum di portal peraturan BPK sebagai uji materi atas Pasal 53 ayat 1 huruf b; kata "dan" dimaknai "dan/atau" secara bersyarat. Artinya satu kriteria sudah cukup memicu kewajiban DPO. Dibaca dari ringkasan portal, putusan penuh belum dibaca.
- Pasal 75: aturan PDP lama tetap berlaku sepanjang tidak bertentangan.
- **Pengecualian sektor keuangan** (pasal dibaca dari teks): hak subjek tertentu (Pasal 15 ayat 1 huruf d) dan beberapa kewajiban pengendali (Pasal 50 ayat 1 huruf d) dikecualikan untuk kepentingan pengawasan sektor jasa keuangan, moneter, sistem pembayaran dan stabilitas sistem keuangan oleh negara. Pengecualian ini untuk otoritas, bukan pembebasan umum bagi bank atau PJP.

### Implikasi arsitektur dan operasi
- Pemetaan data pribadi (inventori, klasifikasi umum vs spesifik) adalah prasyarat: [[Tata kelola data berbasis DAMA-DMBOK]], [[Privacy by design RoPA dan DPIA]].
- Rancang fitur hak subjek sejak awal: akses, koreksi, hapus, tarik persetujuan, ekspor, dengan SLA internal di bawah 3 x 24 jam. Lihat [[Sistem analis - kontrak API contract-first]].
- Retensi vs hapus: tabel retensi per kategori, mekanisme pemusnahan di replika dan cadangan; lihat [[Metode arsip rotasi dan siklus hidup data]] dan [[BCP dan DR (BIA RTO-RPO strategi latihan)]].
- Pemisahan zona data pribadi dan kontrol akses: [[Metode zona jaringan dan lapis gateway]], [[Secure SDLC - keamanan dalam siklus pengembangan]].
- Ringkasan lintas aturan: [[Ringkasan kewajiban PDP ITE dan PSTE untuk perancang sistem keuangan]].

### Yang belum terkonfirmasi
- Teks UU dibaca dari salinan PDF resmi di portal peraturan BPK (hasil ekstraksi teks, ada kesalahan OCR kecil); angka pasal di atas terbaca dari sana.
- Isi putusan MK 151/PUU-XXII/2024 belum dibaca langsung.
- Aturan pelaksana tentang keberatan keputusan otomatis, ganti rugi, dan tata cara sanksi (yang diamanatkan UU) diatur di PP 33/2026, yang belum terbaca dari teks primer.

Sumber dibaca: portal peraturan BPK (JDIH nasional), UU 27/2022 Pelindungan Data Pribadi (salinan PDF dan metadata), diakses 2026-10-30.
