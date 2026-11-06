---
node_id: reg-bi-pbi-6-2026-pelindungan-konsumen
node_para: resource
title: PBI 6/2026 tentang Pelindungan Konsumen Bank Indonesia
type: regulation
status: aktif
source: doc
updated: 2026-10-30
verified: 2026-10-30
summary: Pengganti PBI 3/2023 (dicabut Pasal 126). Berlaku bagi PSP, pasar uang dan valas, penyelenggara lain. 7 prinsip, unit khusus, uji kepatuhan perjanjian baku, pelindungan data, pengaduan, sanksi.
part_of: [Regulasi Bank Indonesia untuk PJP]
relates: [PADG 32 2026 tata cara pelindungan konsumen Bank Indonesia, PBI 3 2023 pelindungan konsumen Bank Indonesia (dicabut PBI 6 2026), PBI 10 2025 pengaturan industri sistem pembayaran, PBI 2 2024 dan PADG 24 2024 keamanan sistem informasi dan ketahanan siber, Privacy by design RoPA dan DPIA, SRE dan observabilitas (SLI SLO alert postmortem)]
amends: []
supersedes: [PBI 3 2023 pelindungan konsumen Bank Indonesia (dicabut PBI 6 2026)]
depends_on: []
---
## Inti
- **PBI 6/2026 tentang Pelindungan Konsumen BI**, ditetapkan 24 Juni 2026, **berlaku pada tanggal diundangkan** (Pasal 127). Tanggal pengundangan kosong di salinan BI; 30 Juni 2026 dari sumber sekunder (belum terkonfirmasi).
- **Menggantikan penuh PBI 3/2023** (Pasal 126); ketentuan pelaksananya tetap berlaku sepanjang tidak bertentangan (Pasal 125).
- **Terikat** (Pasal 8): penyelenggara sistem pembayaran (bank dan bukan bank, termasuk PJP), pasar uang dan valas, dan lainnya lewat PADG; proporsional.
- **7 prinsip** (Pasal 5), termasuk **persaingan sehat** yang baru dibanding 8 prinsip lama.
- **Peralihan** (Pasal 124): penyesuaian perjanjian baku, unit khusus, dan kewajiban penyelenggara baru paling lama **6 bulan**.
- **Sanksi**: teguran, pembatasan, penghentian sementara, rekomendasi pemberhentian pengurus, pencabutan izin; **denda hanya** untuk keterlambatan laporan (Pasal 119).

## Detail
### Kewajiban kunci untuk penyelenggara sistem
| Kewajiban | Pasal | Implikasi perancangan |
|---|---|---|
| Ringkasan informasi produk; nama atau logo dan pernyataan berizin dan diawasi BI di setiap penawaran, promosi, iklan | 23-24 | Templat ringkasan produk dan footer wajib di kanal digital |
| Perubahan informasi (fitur, biaya, S&K) diberitahukan paling lambat 30 hari kerja sebelum berlaku; konsumen boleh berhenti tanpa penalti; diam 30 hari kerja dianggap setuju | 26 | Mesin notifikasi perubahan S&K dengan jejak bukti |
| Pedoman biaya adil dan wajar; rancang produk sesuai target konsumen | 33, 37 | Review biaya dan fitur sebelum rilis |
| Mekanisme pelindungan aset, privasi, data; pengaduan: fungsi khusus, sarana resmi tersedia sepanjang waktu, kompensasi bila gangguan akibat penyelenggara; beban pembuktian kesalahan pada penyelenggara | 39, 41-47 | Sistem tiket pengaduan, jejak audit, mekanisme ganti rugi |
| Unit khusus Pelindungan Konsumen (boleh dirangkap, hindari benturan kepentingan); pelatihan SDM dan dana pelatihan | 55-56 | Peran dan RACI di organisasi |
| Perjanjian baku tertulis (elektronik boleh, dapat diakses dan disimpan konsumen, persetujuan terdokumentasi); muatan minimum; **uji kepatuhan sebelum dipakai** (klausul merugikan, keterbacaan, proporsionalitas, kewajaran biaya); larangan klausul baku tertentu | 60-67 | Alur persetujuan S&K dan versi dokumen sebagai artefak yang diuji |
| Produk berisiko lebih tinggi: perjanjian memuat keamanan transaksi dan mekanisme pemberitahuan serta penanganan insiden | 64 | Perjanjian selaras dengan runbook insiden |
| Data konsumen: persetujuan tertulis atau kewajiban hukum; tujuan disampaikan dan dipakai sesuai tujuan; tarik persetujuan; akses, salinan, koreksi, hapus; fungsi penanggung jawab, sistem informasi dan ketahanan siber andal | 70-75, 80 | Consent ledger, DSAR, retensi dan penghapusan |
| Pihak ketiga pengelola data wajib setara atau lebih tinggi; transfer ke luar negeri hanya ke negara dengan pelindungan setara atau lebih tinggi; tidak boleh kerja sama dengan pihak ketiga tanpa izin BI atau otoritas | 53, 76, 79 | Peta aliran data dan klausul vendor |
| Kegagalan pengamanan data: tangani segera dan beritahu **konsumen dan BI** | 83 ayat 2 (tenggat di PADG pelaksana) | Runbook kebocoran data |
| Informasikan konsumen bila ada gangguan layanan atau insiden keamanan | 88 | Kanal komunikasi insiden ke pengguna |
| Self-assessment berkala ke BI; laporan berkala dan insidental daring | 99, 116-117 | Kalender pelaporan konsumen |
| Manajemen risiko pelindungan konsumen: pengawasan direksi dan komisaris, kebijakan, SDM, pengendalian internal | 93-94 | Masuk penilaian manajemen risiko |

### Riwayat dan hubungan
- Mencabut [[PBI 3 2023 pelindungan konsumen Bank Indonesia (dicabut PBI 6 2026)]] (Pasal 126). Pelaksana: [[PADG 32 2026 tata cara pelindungan konsumen Bank Indonesia]].
- Konsideran: PBI 3/2023 dinilai tidak sesuai lagi dengan kebutuhan dan kerangka kebijakan pelindungan konsumen BI. Mengingat UU 23/1999 tentang BI sebagaimana diubah terakhir UU 4/2026 (P2SK).
- [[PBI 10 2025 pengaturan industri sistem pembayaran]] Pasal 135-138 memuat daftar 8 prinsip sendiri dan merujuk sanksi ke PBI pelindungan konsumen BI; daftar 7 prinsip di PBI 6/2026 berbeda. Apakah keduanya berlaku berdampingan atau PBI 10/2025 kini harus dibaca lewat PBI 6/2026 belum terkonfirmasi; rujuk teks masing-masing.
- Insiden dan kebocoran data juga tunduk pada [[PBI 2 2024 dan PADG 24 2024 keamanan sistem informasi dan ketahanan siber]].

### Implikasi arsitektur dan operasi
- Privasi dan consent: [[Privacy by design RoPA dan DPIA]]. Pelacakan pengaduan, gangguan, insiden: [[SRE dan observabilitas (SLI SLO alert postmortem)]].
- Simpan S&K dan perjanjian baku sebagai artefak berversi dengan bukti persetujuan per pengguna (Pasal 62).

### Yang belum terkonfirmasi
- Tanggal pengundangan dan nomor Lembaran Negara (kosong di salinan); tanggal efektif tepat menentukan tenggat peralihan 6 bulan.
- Daftar produk "berisiko lebih tinggi" (Pasal 64) dan daftar klausul terlarang rinci (Pasal 66) tidak dirinci di sini.
- Pasal 8 ayat 3: penetapan penyelenggara lain lewat PADG tidak diperiksa.
- Putaran 2 (2026-10-30): dibaca Bab I sampai XVII dan sebagian penjelasan dari salinan PDF BI; tabel sanksi per pasal dirangkum, bukan disalin.

Sumber dibaca: Bank Indonesia, PBI 6/2026 tentang Pelindungan Konsumen Bank Indonesia (teks PDF) dan halaman peraturan PBI 6/2026, diakses 2026-10-30.
