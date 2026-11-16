---
node_id: fondasi-platform-household
node_para: project
title: Fondasi platform household
type: project
status: draf
source: doc
updated: 2026-11-16
summary: Fase 0 PRD: autentikasi, RBAC, household, identitas Person, mesin relasi, audit log, dan konvensi database; belum berjadwal.
hub: ya
mulai:
selesai:
relates: [PRD Family Household Management Platform v1.0, Skema database household lama 2019, Arsitektur perangkat lunak household, Keamanan dan privasi household, Tata kelola data household]
---
#household #fondasi
## Inti
- **Tujuan**: pengguna dapat mendaftar, masuk, membuat household, mengundang anggota, dan membangun relasi keluarga kompleks, dengan otorisasi ditegakkan di server.
- **Mulai dan selesai**: belum ditentukan (roadmap PRD tanpa tanggal), jadi status `draf`.
- **Selesai bila** (kriteria keluar Fase 0 PRD):
  - [ ] Pengguna dapat mendaftar dan terautentikasi.
  - [ ] Pengguna dapat membuat household.
  - [ ] Pengguna dapat mengundang anggota.
  - [ ] Pengguna dapat membangun relasi kompleks.
  - [ ] Izin bekerja di sisi server.
- **Di luar batas**: akuntansi, aset, media, chat, lokasi.

## Tujuan
Membangun fondasi yang dipakai semua modul lain: identitas, hak akses, model keluarga, dan jejak audit. Keputusan teknologi masih usulan ([[Keputusan terbuka PRD household OD-001 sampai OD-015]]).

## Ruang lingkup
### Masuk
- MOD-01 Identity and Access Management dan MOD-02 Family and Household Relationship.
- Audit log dan konvensi database (UUID, UTC, desimal tetap).
### Keluar
- Semua modul Fase 1 sampai 5.

## Kebutuhan
Autentikasi, profil, dan kontrol akses ada di [[Kebutuhan identitas dan akses household]]. Person, relasi, household, pohon keluarga, dan undangan ada di [[Kebutuhan relasi keluarga dan household]].

## Jadwal dan tonggak
| Tonggak | Tanggal | Status |
|---|---|---|
| Jadwal belum ditetapkan | | draf |

## Risiko dan keputusan terbuka
- Skema 2019 membatasi satu user ke satu house, jadi tidak bisa dipakai ulang ([[Skema database household lama 2019]]).
- Model relasi harus mendukung beberapa pasangan dan orang tua; hukum pernikahan per yurisdiksi belum diputuskan.
- Pilihan framework dan database belum disetujui.

## Hasil (Express)
Belum ada.
