# Program Kerja Audit TI — [Nama Penugasan / Proses / Sistem]

> Templat program kerja audit dengan matriks risiko dan kontrol (RCM). Isian dengan `TBD` harus
> dipastikan bersama pemilik penugasan dan auditee, jangan diisi angka karangan. Hapus bagian yang
> tidak relevan. Opini, rating, dan kesimpulan audit milik auditor yang berwenang dan komite audit;
> templat ini hanya struktur kerja. Auditor tidak merancang atau memiliki kontrol yang diaudit.

| Item | Isi |
|---|---|
| Versi / tanggal / penyusun | |
| Penugasan (nomor rencana tahunan) | |
| Pimpinan audit / reviewer | Nama, peran, tanggal persetujuan program |
| Periode yang diaudit | Dari – sampai |
| Status | ☐ Draf ☐ Disetujui ☐ Direvisi (alasan dan persetujuan perubahan lingkup dicatat) |

## 1. Konteks dan lingkup
- Tujuan penugasan:
- Lingkup **in** (proses, sistem, lokasi, entitas):
- Lingkup **out** (dan alasan):
- Jenis penugasan: ☐ Assurance ☐ Konsultasi — catatan independensi:
- Kriteria (kebijakan internal, standar, kontrak, regulasi, kerangka; sebut id dan versi, jangan mengutip pasal dari ingatan):
- Regulasi yang berlaku (id catatan regulasi, status `verified`, atau "belum dicek"):
- Pihak terkait: pemilik proses, pemilik sistem, kontak auditee, pihak ketiga:
- Sumber daya audit, keahlian khusus, jadwal, anggaran:

## 2. Pemahaman proses dan penilaian risiko
| Langkah | Hasil | Rujukan kertas kerja |
|---|---|---|
| Walkthrough satu transaksi ujung ke ujung | | |
| Inventaris sistem, aplikasi, antarmuka, pihak ketiga | | |
| Risiko utama penugasan (dari penilaian risiko rencana) | | |
| Ketergantungan pada ITGC, kontrol aplikasi, IPE, laporan SOC | | |
| Materialitas atau ambang yang disepakati | TBD | |

## 3. Matriks risiko dan kontrol (RCM)
Jenis kontrol: **P** pencegahan · **D** deteksi · **K** korektif. Sifat: **O** otomatis · **M** manual · **S** semi (review manual atas laporan sistem).

| ID | Risiko (kejadian → akibat) | Kontrol (siapa, apa, kapan, bukti) | Pemilik kontrol | Jenis kontrol (P/D/K; O/M/S) | Frekuensi | Uji desain (prosedur dan hasil) | Uji efektivitas (prosedur) | Sampel (populasi, ukuran, dasar) | Bukti yang diminta | Hasil (Efektif / Ada pengecualian / Tidak efektif / Belum diuji) | Rujukan kertas kerja |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | | | | | | | | | | | |

Catatan pengisian:
- Hasil diisi oleh auditor setelah bukti ada. Tanpa bukti tulis "Belum diuji", bukan menebak.
- Ukuran sampel mengikuti metodologi sampling fungsi audit (TBD); populasi harus diuji lengkap dan akurat dulu.

## 4. Program pengujian per kontrol kunci
| ID kontrol | Langkah | Prosedur (inquiry / observasi / inspeksi / reperform / analitik data) | Bukti | Dikerjakan oleh, tanggal | Hasil dan catatan |
|---|---|---|---|---|---|
| | 1 | | | | |

## 5. Keandalan data dan laporan (IPE)
| Laporan atau data yang dipakai | Sumber dan parameter | Uji kelengkapan | Uji akurasi | Hasil | Rujukan |
|---|---|---|---|---|---|

## 6. Pemanfaatan laporan pihak ketiga (SOC / ISAE 3402)
| Penyedia | Jenis laporan (SOC 1/2/3, ISAE 3402; Type 1/2) | Periode dan cakupan | Opini dan pengecualian | CUEC dan pemenuhannya | Subservice (carve-out / inclusive) | Celah yang diuji sendiri |
|---|---|---|---|---|---|---|

## 7. Ringkasan hasil uji
| ID kontrol | Desain memadai? | Operasi efektif? | Pengecualian | Calon temuan (nomor) |
|---|---|---|---|---|

## 8. Daftar calon temuan (rinci di templat temuan)
| No | Ringkasan | Kontrol terkait | Peringkat usulan | Status pembahasan dengan auditee |
|---|---|---|---|---|

## 9. Batasan, perubahan lingkup, dan persetujuan
- Batasan lingkup (data tak tersedia, akses ditolak, waktu):
- Perubahan lingkup (alasan, siapa menyetujui, tanggal):
- Persetujuan program awal dan revisi:

## 10. Kertas kerja dan penyimpanan bukti
- Struktur folder dan penamaan:
- Penyimpanan bukti dan akses (minimalkan data sensitif; tidak ada secret atau PII mentah tanpa kebutuhan):
- Jadwal pembersihan bukti sesuai kebijakan retensi:

<!--
Petunjuk
- Kriteria dulu: tanpa kriteria yang disepakati tidak ada temuan yang sah. Sepakati dengan manajemen saat perencanaan.
- Satu baris RCM = satu risiko dan satu kontrol kunci. Risiko tanpa kontrol dicatat sebagai celah desain; kontrol tanpa risiko dicatat dan ditinjau relevansinya.
- Uji desain dan uji efektivitas adalah dua hal berbeda; kontrol yang dirancang baik tapi tidak dijalankan tetap temuan.
- Kontrol otomatis bergantung pada ITGC (perubahan, akses, operasi): nilai ITGC dulu dan catat ketergantungannya.
- Uji negatif (input yang seharusnya ditolak) hanya di lingkungan uji atau dengan persetujuan tertulis pemilik sistem.
- Jangan memasukkan pasal atau angka regulasi dari ingatan; rujuk id catatan regulasi yang `verified` bertanggal.
- Kolom "Hasil" dan kesimpulan akhir adalah keputusan auditor penanggung jawab; asisten tidak mengisinya untuk sistem nyata tanpa bukti.
-->
