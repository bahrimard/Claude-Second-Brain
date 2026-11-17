---
node_id: 2026-11-18-endpoint-aktif-setelah-deploy
node_para: inbox
title: Capture, endpoint aktif setelah deploy
type: capture
status: mentah
source: hasil
updated: 2026-11-18
summary: Kebiasaan baru: tiap selesai deploy, asisten menyebut URL dan endpoint yang aktif. Daftar hasil deploy lokal master 217a662 (setelah merge PR 2) dicatat di sini sebagai contoh dan acuan.
relates: [DevOps dan infrastruktur household]
---
#endpoint #deploy
## Inti
- **Pemilik memutuskan**: setelah setiap deploy, asisten selalu memberi tahu URL dan endpoint yang aktif dan bisa diakses, lalu mencatatnya di second brain.
- **Deploy lokal terakhir**: `master` di `217a662` (merge PR 2 di repo aplikasi), mode dev, Docker Compose. Sehat: `/health` melaporkan database, Redis, dan antrean ok.
- **Aktif dan bisa dibuka**: aplikasi di port 8080 dan Mailpit di port 8025 (host `localhost`). Layanan lain hanya jalan di jaringan Docker.
- **Tidak aktif**: MinIO (image sudah tidak dipublikasikan, media memakai disk lokal lewat `MEDIA_DISK=local` di `.env` lokal), server dev Vite di 5173, dan port database atau Redis ke host.
- **Hati-hati**: tombol dan rute reset database (`/dev/reset`) ikut aktif di deploy lokal ini karena `APP_ENV=local` dan `APP_DEBUG=true`. Di luar itu tidak terdaftar.

## Mentah
Diperiksa 2026-11-18 sekitar 00:30 WIB lewat permintaan HTTP langsung dan `php artisan route:list`.

| Alamat | Fungsi | Hasil uji |
|---|---|---|
| `http://localhost:8080/` | aplikasi, mengarah ke login bila belum masuk | 302 |
| `http://localhost:8080/login` | halaman masuk | 200 |
| `http://localhost:8080/register` | halaman daftar | 200 |
| `http://localhost:8080/health` | status database, Redis, antrean | 200 |
| `http://localhost:8080/up` | cek hidup bawaan Laravel | 200 |
| `http://localhost:8025/` | Mailpit, kotak surat uji (email verifikasi, undangan, reset kata sandi) | 200 |
| `http://localhost:8080/api/v1/...` | API, butuh token Sanctum dan header `X-Household-Id`; contoh `reference/regions`, `finance/accounts`, `assets`, `me` | tidak diuji tanpa login |

- **Bagian aplikasi (web, setelah login)**: finance (paling banyak, 24 rute GET), assets, gallery, activities, family, chat, notes, documents, calendar, will, legacy, location, reference, settings, reports, search, notifications, households, invitations. Total 317 rute terdaftar.
- **Hanya di jaringan Docker (tidak dipublikasikan ke host)**: `app`, `worker`, `scheduler` (php-fpm di 9000), `postgres` (5432), `redis` (6379).
- Kredensial dan isi `.env` sengaja tidak dicatat (H11); hanya nama variabel yang disebut.
- Detail cara deploy lokal dan produksi ada di `README.md` dan `deploy/README.md` repo aplikasi (`bahrimard/household`).

## Tindak lanjut saat review
Pertimbangkan memindahkannya ke area `DevOps dan infrastruktur household` sebagai bagian tetap (daftar endpoint per lingkungan), dan menambah aturan di `RULES.md` bila pemilik ingin memformalkannya. `RULES.md` belum diubah.
