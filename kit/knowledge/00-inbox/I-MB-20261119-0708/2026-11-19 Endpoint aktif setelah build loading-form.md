---
node_id: 2026-11-19-endpoint-aktif-setelah-build-loading-form
node_para: inbox
title: Capture, endpoint aktif setelah build loading-form
type: capture
status: mentah
source: hasil
updated: 2026-11-19
summary: Deploy lokal setelah pull master ke 103c6ae (merge PR 4, loading-form) dan build frontend lewat service node. App di 8080 dan Mailpit di 8025 aktif, MinIO tidak.
relates: [DevOps dan infrastruktur household]
---
#endpoint #deploy
## Inti
- **Deploy lokal terakhir**: `master` di `103c6ae` (merge PR 4 dari `feat/loading-form`, umpan balik proses pada form dan perpindahan halaman), mode dev, Docker Compose.
- **Aktif dan bisa dibuka**: aplikasi `http://localhost:8080` (`/login` membalas 200 dan memuat aset hasil build baru) dan Mailpit `http://localhost:8025`.
- **Tidak aktif**: MinIO (image tidak bisa di-pull, `pull access denied`), server dev Vite di 5173, dan port database atau Redis ke host. Layanan app, web, worker, scheduler, postgres, redis, dan mailpit jalan.

## Mentah
- Diperiksa 2026-11-19 sekitar 07:10 WIB. Docker Desktop sempat mati dan semua kontainer berstatus Exited (255); dinyalakan ulang.
- Build frontend: `docker compose --profile tools run --rm node sh -c "npm ci && npm run build"` (npm dan node tidak terpasang di Windows host). `public/build` tidak masuk git.
- `docker compose up -d` penuh gagal di MinIO, jadi layanan dinyalakan satu per satu tanpa MinIO: `up -d --no-deps postgres redis mailpit app web worker scheduler`.
- Aset yang disajikan: `app-DS6TRMO_.css` dan `app-eWlDneDp.js`.
- Tampilan loading-form belum dicoba di browser.
