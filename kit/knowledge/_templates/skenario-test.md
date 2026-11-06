# Skenario Uji: {nama-fitur}

<!-- Matriks skenario uji. Satu baris per skenario, tiap baris tertaut ke kebutuhan atau acceptance criteria. Template ini bukan catatan graf. -->

- Fitur: {nama-fitur}
- Kebutuhan terkait: {REQ-NNN}
- Penulis: {nama}
- Tanggal: {YYYY-MM-DD}

## Jenis skenario
- **Normal**: alur yang benar dengan data valid.
- **Negatif atau anomaly**: input atau tindakan salah yang bisa diduga (kosong, format keliru, tidak berhak). Sistem menolak dengan pesan yang jelas.
- **Abnormal atau specific**: kondisi tidak lazim yang menguji ketahanan (batas nilai, konkurensi, gangguan jaringan, data besar, urutan terbalik, kegagalan ketergantungan).

## Matriks skenario
<!-- Prioritas: tinggi / sedang / rendah. Status: rencana / siap / lulus / gagal / diblokir. -->
| ID | Kebutuhan atau AC | Jenis | Prasyarat | Langkah | Data uji | Hasil diharapkan | Prioritas | Status |
|---|---|---|---|---|---|---|---|---|
| TC-{001} | {REQ-NNN / AC-N} | normal | {kondisi awal} | 1. {langkah} 2. {langkah} | {data valid} | {hasil yang bisa diamati} | {tinggi} | rencana |
| TC-{002} | {REQ-NNN / AC-N} | negatif | {kondisi awal} | 1. {langkah} | {data tidak valid} | {penolakan dan pesan error} | {tinggi} | rencana |
| TC-{003} | {REQ-NNN / AC-N} | abnormal | {kondisi awal} | 1. {langkah} | {data batas atau gangguan} | {sistem tetap konsisten} | {sedang} | rencana |

<!-- Data uji: gunakan data sintetis. Jangan memakai data pribadi atau kredensial nyata. -->

## Daftar periksa pemicu abnormal case

<!-- Centang tiap pemicu yang relevan, lalu buat minimal satu skenario abnormal untuk tiap yang dicentang. -->
- [ ] Nilai batas: minimum, maksimum, satu di luar batas, nol, kosong, null
- [ ] Panjang dan ukuran ekstrem: teks sangat panjang, berkas sangat besar, daftar sangat banyak
- [ ] Karakter khusus dan pengkodean: emoji, spasi di tepi, karakter kontrol, huruf berbeda
- [ ] Duplikasi: kirim dua kali, klik ganda, ulang permintaan
- [ ] Konkurensi: dua pengguna mengubah data yang sama, balapan antarproses
- [ ] Urutan tidak lazim: langkah dilompati, tombol kembali, sesi kedaluwarsa di tengah proses
- [ ] Waktu: lewat tengah malam, perubahan zona waktu, kedaluwarsa token, jam tidak sinkron
- [ ] Ketergantungan gagal: layanan lain lambat, mati, atau mengembalikan data salah
- [ ] Gangguan jaringan: putus di tengah proses, timeout, paket terlambat
- [ ] Sumber daya habis: disk penuh, antrean penuh, batas laju terlampaui
- [ ] Hak akses: peran salah, hak dicabut saat sesi berjalan, akses ke data pihak lain
- [ ] Keadaan data: data lama, data yatim, status tidak sah untuk transisi yang diminta
- [ ] Pemulihan: proses gagal separuh jalan, restart, rollback

## Ringkasan cakupan
| Kebutuhan atau AC | Normal | Negatif | Abnormal | Catatan lubang |
|---|---|---|---|---|
| {REQ-NNN} | {ID} | {ID} | {ID} | {kosong bila lengkap} |
