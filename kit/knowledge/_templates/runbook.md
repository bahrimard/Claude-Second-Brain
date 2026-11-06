# Runbook: {nama-layanan}

<!-- Panduan operasional untuk orang yang sedang bertugas, sering dibaca saat tertekan. Perintah dan langkah harus bisa disalin dan dijalankan berurutan. Template ini bukan catatan graf. Jangan menulis secret, kredensial, atau alamat nyata; sebut nama variabel atau nama penyimpanan rahasia saja. -->

- Terakhir diuji: {YYYY-MM-DD}
- Versi layanan: {x.y}

## 1. Layanan
{Fungsi layanan dalam satu atau dua kalimat, dan dampak bila mati.}
- Tingkat kritis: {tinggi / sedang / rendah}
- Target ketersediaan: {angka}
- Jam kritis: {kapan paling dibutuhkan}

## 2. Pemilik
| Peran | Nama | Cara dihubungi |
|---|---|---|
| Pemilik layanan | {nama} | {kanal} |
| Cadangan | {nama} | {kanal} |

## 3. Ketergantungan
| Ketergantungan | Jenis | Dampak bila gagal | Pemilik |
|---|---|---|---|
| {basis data} | hulu | {dampak} | {nama} |
| {layanan hilir} | hilir | {dampak} | {nama} |

## 4. Cek kesehatan
| Cek | Cara | Hasil sehat | Hasil tidak sehat berarti |
|---|---|---|---|
| {proses hidup} | {perintah atau panel} | {keluaran} | {arti} |
| {endpoint kesehatan} | {perintah} | {keluaran} | {arti} |
| {antrean atau latensi} | {panel} | {ambang normal} | {arti} |

## 5. Prosedur start dan stop
Start:
1. {periksa ketergantungan hidup}
2. {perintah start}
3. {verifikasi dengan cek kesehatan}

Stop:
1. {alihkan lalu lintas atau tunggu proses selesai}
2. {perintah stop}
3. {verifikasi proses berhenti}

Urutan bila banyak layanan: {urutan start dan urutan stop}

## 6. Alert dan tindakan
| Alert | Arti dan dampak | Diagnosis awal | Tindakan | Keparahan |
|---|---|---|---|---|
| {nama-alert} | {arti} | {apa yang dicek dulu} | {langkah perbaikan} | {P1/P2/P3} |

## 7. Eskalasi
| Tingkat | Kapan naik | Ke siapa | Batas waktu respons |
|---|---|---|---|
| 1 | {alert tak teratasi dalam {N} menit} | {peran} | {N} menit |
| 2 | {dampak ke pengguna meluas} | {peran} | {N} menit |
| 3 | {insiden besar atau data terancam} | {peran} | segera |

Setelah selesai: catat insiden ({waktu, dampak, penyebab, tindakan, tindak lanjut}) di {lokasi catatan}.

## 8. Backup dan restore
- Yang dibackup: {data dan konfigurasi}
- Jadwal dan retensi: {frekuensi, lama simpan}
- Lokasi: {nama penyimpanan, bukan alamat}
- Target pemulihan: titik {RPO} dan waktu {RTO}

Restore:
1. {langkah}
2. {langkah}
3. Validasi: {cara memastikan data utuh}

Uji restore terakhir: {YYYY-MM-DD}, hasil {hasil}.

## 9. Rollback
Gunakan bila rilis baru menyebabkan {kriteria rollback}.
1. {hentikan rilis bertahap}
2. {kembalikan ke versi {versi-sebelumnya}}
3. {jalankan cek kesehatan}
4. {tangani migrasi data bila ada: {cara mundur atau catatan tidak bisa mundur}}
5. {umumkan dan catat}

## 10. Kontak
| Pihak | Untuk apa | Kanal |
|---|---|---|
| {tim}  | {keperluan} | {kanal} |
