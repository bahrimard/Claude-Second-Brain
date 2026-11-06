# QAS-{NNN} {Judul singkat skenario}

<!-- Quality Attribute Scenario. Satu file per skenario. Tulis angka, bukan kata sifat. Template ini bukan catatan graf. -->

| Field | Isi |
|---|---|
| ID | QAS-{NNN} |
| Atribut mutu | {performa / ketersediaan / keamanan / keterubahan / kemudahan uji / kegunaan} |
| Pemilik | {nama} |
| Status | usulan / disetujui |

## Skenario

| Bagian | Isi | Petunjuk |
|---|---|---|
| Sumber | {siapa atau apa yang memicu} | <!-- Pengguna, sistem lain, operator, penyerang. --> |
| Stimulus | {kejadian yang tiba} | <!-- Satu kejadian konkret, mis. {N} permintaan per detik. --> |
| Artefak | {bagian sistem yang dikenai} | <!-- Komponen atau layanan spesifik, bukan "sistem". --> |
| Lingkungan | {kondisi saat kejadian} | <!-- Beban normal, puncak, degradasi, masa pemeliharaan. --> |
| Respons | {apa yang dilakukan sistem} | <!-- Kata kerja yang bisa diamati. --> |
| Ukuran respons | {angka dan satuan} | <!-- Harus bisa diuji, mis. persentil ke-95 di bawah {X} ms. --> |

## Kalimat skenario

Saat {sumber} melakukan {stimulus} pada {artefak} dalam kondisi {lingkungan}, sistem {respons} dengan {ukuran respons}.

## Prioritas

| Dimensi | Nilai (Tinggi / Sedang / Rendah) | Alasan |
|---|---|---|
| Nilai bisnis | {T/S/R} | <!-- Dampak ke bisnis bila skenario gagal. --> |
| Kesulitan | {T/S/R} | <!-- Usaha teknis untuk memenuhinya. --> |

<!-- Urutkan: nilai tinggi dan kesulitan tinggi dibahas lebih dulu karena memengaruhi arsitektur. -->

## Keterkaitan
- Kebutuhan: {ID-kebutuhan}
- Keputusan arsitektur: {adr-NNN-judul}
- Skenario uji: {ID-skenario-uji}

## Catatan
{Asumsi, risiko, dan hal yang belum disepakati.}
