# TSD: {nama-sistem atau fitur}

<!-- Technical Specification Document. Ringkas dan rujuk, jangan menyalin isi dokumen lain. Template ini bukan catatan graf. -->

- Versi: {x.y}
- Penulis: {nama}
- Status: draf / ditinjau / disetujui
- Tanggal: {YYYY-MM-DD}

## 1. Ringkasan
<!-- Tiga sampai lima kalimat: masalah, solusi, hasil yang diharapkan. -->
{ringkasan}

## 2. Ruang lingkup
- Termasuk: {daftar}
- Tidak termasuk: {daftar}
- Asumsi dan batasan: {daftar, tandai asumsi}

## 3. Kebutuhan terkait
<!-- Rujuk ID, jangan salin teksnya. -->
| ID kebutuhan | Judul | Dipenuhi oleh komponen |
|---|---|---|
| {REQ-NNN} | {judul} | {komponen} |

## 4. Arsitektur
<!-- Satu diagram konteks atau komponen. Pakai Mermaid, lihat template flowchart-erd. -->
```mermaid
flowchart LR
    Pengguna --> Aplikasi
    Aplikasi --> Basisdata
```
Penjelasan singkat: {pola yang dipakai dan alasannya, rujuk ADR {adr-NNN-judul}}

## 5. Komponen
| Komponen | Tanggung jawab | Teknologi | Pemilik |
|---|---|---|---|
| {nama-komponen} | {satu kalimat} | {stack} | {nama} |

## 6. Alur proses
<!-- Alur utama dan alur alternatif. Diagram urutan atau flowchart. -->
1. {langkah 1}
2. {langkah 2}
3. {langkah 3}

## 7. API
Rujuk kontrak: {id atau nama dokumen api-contract}. Hanya sebut endpoint kunci di sini.

## 8. Model data
Rujuk ERD: {id atau nama dokumen ERD}. Sebut entitas utama, kunci, dan aturan integritas yang penting.

## 9. Keamanan
- Autentikasi dan otorisasi: {mekanisme, pakai pustaka atau layanan teruji}
- Perlindungan data: {enkripsi, masking, retensi}
- Rujuk threat model: {nama dokumen threat model}

## 10. Kebutuhan non-fungsional dan target
| Atribut | Target terukur | Cara ukur | Rujukan QAS |
|---|---|---|---|
| Performa | {angka dan satuan} | {alat atau metode} | {QAS-NNN} |
| Ketersediaan | {angka} | {metode} | {QAS-NNN} |
| Kapasitas | {angka} | {metode} | {QAS-NNN} |

## 11. Penanganan error
| Kondisi | Perilaku sistem | Pesan atau kode ke pemanggil | Dicatat di log? |
|---|---|---|---|
| {kondisi gagal} | {retry / fallback / tolak} | {kode} | ya / tidak |

## 12. Observabilitas
- Log: {apa yang dicatat, tanpa data pribadi atau secret}
- Metrik: {daftar metrik kunci}
- Trace: {cakupan}
- Alert: {rujuk runbook}

## 13. Deployment
- Lingkungan: {dev / staging / produksi}
- Pipeline: {tahap build, uji, rilis}
- Konfigurasi: {nama variabel saja, nilai tidak ditulis}
- Strategi rilis dan rollback: {bertahap / sekaligus, cara kembali}

## 14. Migrasi
<!-- Hapus bagian ini bila tidak ada migrasi. -->
- Data yang dimigrasi: {daftar}
- Langkah dan urutan: {daftar}
- Validasi hasil: {cara}
- Rencana mundur: {cara}

## 15. Risiko
| Risiko | Dampak | Kemungkinan | Mitigasi | Pemilik |
|---|---|---|---|---|
| {risiko} | {T/S/R} | {T/S/R} | {tindakan} | {nama} |

## 16. Skenario uji
Rujuk: {dokumen skenario-test}. Sebut jenis uji yang wajib: normal, negatif, abnormal, kinerja, keamanan.

## 17. Riwayat revisi
| Versi | Tanggal | Penulis | Perubahan |
|---|---|---|---|
| {0.1} | {YYYY-MM-DD} | {nama} | {perubahan} |
