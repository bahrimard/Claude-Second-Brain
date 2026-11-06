# Matriks Keputusan: {pertanyaan keputusan}

<!-- Matriks berbobot untuk membandingkan kandidat secara transparan. Template ini bukan catatan graf. Hasil akhir dicatat sebagai ADR. -->

- Tanggal: {YYYY-MM-DD}
- Pemutus: {nama}
- Konteks singkat: {masalah dan batasan, dengan angka}

## 1. Gerbang veto

<!-- Syarat mutlak. Kandidat yang gagal satu saja langsung gugur, tidak dinilai. Isi sebelum memberi skor. -->

| Syarat veto | {Kandidat A} | {Kandidat B} | {Kandidat C} |
|---|---|---|---|
| {syarat 1, mis. wajib dapat dijalankan di lingkungan sendiri} | lolos / gugur | lolos / gugur | lolos / gugur |
| {syarat 2} | lolos / gugur | lolos / gugur | lolos / gugur |

## 2. Matriks berbobot

<!-- Bobot kriteria 1 sampai 5 (5 paling penting). Skor kandidat 0 sampai 5 (5 paling baik). Terbobot = bobot x skor. -->

| Kriteria | Bobot (1-5) | Skor A (0-5) | Terbobot A | Skor B (0-5) | Terbobot B | Skor C (0-5) | Terbobot C |
|---|---|---|---|---|---|---|---|
| {kriteria 1} | {1-5} | {0-5} | {bobot x skor} | {0-5} | {bobot x skor} | {0-5} | {bobot x skor} |
| {kriteria 2} | {1-5} | {0-5} | {bobot x skor} | {0-5} | {bobot x skor} | {0-5} | {bobot x skor} |
| {kriteria 3} | {1-5} | {0-5} | {bobot x skor} | {0-5} | {bobot x skor} | {0-5} | {bobot x skor} |
| **Total** | {jumlah bobot} | | **{jumlah terbobot A}** | | **{jumlah terbobot B}** | | **{jumlah terbobot C}** |

**Rumus**: terbobot = bobot x skor, total kandidat = jumlah semua terbobot. Skor maksimum = 5 x jumlah bobot. Persentase = total dibagi skor maksimum.

<!-- Beri bukti singkat untuk tiap skor (uji coba, dokumen, pengalaman). Skor tanpa dasar ditandai asumsi. -->

## 3. Dasar skor

| Kriteria | Alasan skor tiap kandidat | Sumber (doc / hasil / asumsi) |
|---|---|---|
| {kriteria 1} | {A: ..., B: ..., C: ...} | {sumber} |

## 4. Uji sensitivitas

<!-- Ubah bobot kriteria yang paling diperdebatkan (naik atau turun {1-2} poin) dan lihat apakah peringkat berubah. -->

| Skenario | Perubahan bobot | Peringkat hasil | Pemenang berubah? |
|---|---|---|---|
| Dasar | tidak ada | {A > B > C} | tidak |
| {skenario 1} | {kriteria X naik 2} | {urutan} | ya / tidak |
| {skenario 2} | {kriteria Y turun 2} | {urutan} | ya / tidak |

Kesimpulan sensitivitas: {keputusan stabil atau rapuh, dan terhadap kriteria apa}.

## 5. Keputusan

- Pilihan: {kandidat terpilih}
- Alasan utama: {satu atau dua kalimat}
- Risiko yang diterima: {daftar}
- Ditinjau ulang bila: {pemicu jelas}
- Tautan ADR: {adr-NNN-judul}
