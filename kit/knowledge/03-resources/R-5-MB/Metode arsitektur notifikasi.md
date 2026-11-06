---
node_id: met-arsitektur-notifikasi
node_para: resource
title: Metode arsitektur notifikasi
type: method
status: aktif
source: rekomendasi
updated: 2026-10-29
summary: Memilih kanal notifikasi (push, email, SMS, WhatsApp, in-app, webhook), kapan Firebase dibenarkan, dan merancang bot Telegram operasional yang aman serta tahan gagal.
part_of: [Arsitektur IT]
relates: [Metode komunikasi sinkron dan asinkron, SRE dan observabilitas (SLI SLO alert postmortem), BCP dan DR (BIA RTO-RPO strategi latihan), Metode zona jaringan dan lapis gateway]
depends_on: []
maps_to: []
---
## Inti
- Pilih kanal dari **kebutuhan pesan** (urgensi, audiens, sensitivitas, bukti kirim), bukan dari teknologi yang sedang tren.
- **Firebase Cloud Messaging** dibenarkan bila ada aplikasi mobile atau web yang memang butuh push; bila tidak, email, in-app, atau webhook sudah cukup dan lebih sedikit ketergantungan.
- **Bot Telegram** cocok untuk notifikasi operasional dasar: node mati, backup gagal, **dan juga pulih atau berhasil**.
- Arsitektur: **aplikasi, antrean, worker notifikasi, kanal**. Aplikasi tidak memanggil kanal langsung.
- Token bot disimpan di secret manager atau variabel lingkungan; **jangan kirim data sensitif atau PII ke Telegram**.
- Notifikasi bisa gagal sendiri; sediakan kanal cadangan dan **heartbeat atau dead-man switch**.

## Detail
### Pemilihan kanal
| Kanal | Cocok untuk | Perhatian |
|---|---|---|
| Push (FCM) | Aplikasi mobile atau web terpasang, pemberitahuan ringan | Tidak terjamin sampai; jangan isi data sensitif; token perangkat harus dikelola |
| Email | Bukti, laporan, tautan reset, pesan panjang | Lambat, spam; kontrol SPF, DKIM, DMARC |
| SMS | OTP dan peringatan penting tanpa aplikasi | Biaya per pesan; rentan intersepsi, bukan untuk data sensitif |
| WhatsApp | Notifikasi pelanggan dengan templat resmi | Perlu penyedia dan templat berizin; ada opt-in |
| In-app | Pesan di dalam sesi, status transaksi | Hanya terbaca saat pengguna masuk |
| Webhook | Notifikasi mesin ke mesin ke mitra | Tanda tangan, retry, idempotency, validasi sumber |
| Telegram bot | Alert operasional internal tim | Pihak ketiga; hanya data non-sensitif |

### Kapan Firebase dibenarkan
- **Dibenarkan**: ada aplikasi mobile atau PWA, perlu menjangkau pengguna saat aplikasi tertutup, pesan tidak sensitif.
- **Tidak perlu**: sistem internal tanpa aplikasi mobile, notifikasi yang harus punya bukti kirim kuat (pakai email atau webhook), atau kebijakan melarang data lewat layanan pihak ketiga tertentu (periksa regulasi yang berlaku dan kebijakan institusi).
- Muatan push cukup pemicu singkat; detail diambil aplikasi dari server setelah autentikasi.

### Bot Telegram untuk operasional
| Aspek | Rancangan |
|---|---|
| Pesan | Pola tetap: severity, lingkungan, layanan, ringkasan satu baris, waktu, tautan runbook internal |
| Severity | INFO, WARN, CRIT; hanya CRIT boleh membangunkan orang |
| Pulih | Kirim pesan **RESOLVED** saat kondisi normal, agar tim tahu insiden selesai |
| Dedup | Kelompokkan alert sama dalam jendela waktu (contoh 5 menit); satu pesan dengan hitungan |
| Throttling | Batas pesan per menit; ringkasan periodik saat badai alert |
| Grup | **Satu grup atau channel per lingkungan** (dev, staging, prod) agar prod tidak tenggelam |
| Token | Simpan di secret manager atau env (nama variabel, contoh TELEGRAM_BOT_TOKEN dan TELEGRAM_CHAT_ID); jangan di repositori; rotasi bila bocor |
| Larangan | **Tanpa PII, nomor rekening, kredensial, isi transaksi**; cukup identitas sistem dan kode kejadian |

### Arsitektur
Aplikasi atau monitor mengirim peristiwa ke antrean; worker notifikasi mengambil, menerapkan dedup dan throttling, memilih kanal, mengirim dengan retry dan backoff, serta mencatat hasil kirim. Gagal berulang masuk DLQ. Pemisahan ini membuat gangguan kanal tidak menjatuhkan aplikasi (lihat komunikasi sinkron dan asinkron).

### Kegagalan notifikasi itu sendiri
- **Kanal cadangan**: bila Telegram gagal, jatuh ke email atau SMS untuk CRIT.
- **Heartbeat atau dead-man switch**: pemantau mengirim sinyal berkala ke layanan pihak lain; **bila sinyal berhenti, alarm berbunyi**. Ini menangkap kasus monitor atau kanal mati diam-diam.
- Pantau antrean notifikasi (panjang, umur pesan tertua) dan tingkat gagal kirim.
- Uji alur alert berkala (drill) agar kanal terbukti hidup.

### Anti-pattern
- Setiap layanan memanggil API kanal langsung dan menyimpan token sendiri.
- Satu grup untuk semua lingkungan; alert tanpa dedup sehingga tim mengabaikannya.
- Hanya mengirim kegagalan, tidak pernah pulih.
- Mengirim isi error mentah yang memuat data pengguna.
