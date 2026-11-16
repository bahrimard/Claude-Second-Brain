---
node_id: skema-database-household-lama-2019
node_para: resource
title: Skema database household lama 2019
type: resource
status: aktif
source: hasil
updated: 2026-11-16
summary: Skema MariaDB prototipe household (dump Oktober 2019, 9 tabel, tanpa data) dan alasan ia tidak cocok jadi fondasi PRD v1.0.
hub: ya
relates: [PRD Family Household Management Platform v1.0, Fondasi platform household, MVP akuntansi rumah tangga, Tinjauan PRD household v1.0]
---
#household #skema-lama
## Inti
- **Isi**: `database/household.sql` di repo `bahrimard/household` (MariaDB 10.4.8, Oktober 2019): 9 tabel, hanya struktur tanpa data.
- **Tidak cocok jadi fondasi**: `users.house_id` membatasi satu user ke satu house; ID `int(11)` bukan UUID; `accounts.balance` disimpan langsung; `journals` tanpa status posted atau void; soft delete di `journal_details`; presisi desimal bercampur.
- **Bug kemungkinan**: `houses.name` bertipe `int`.
- **Berguna sebagai referensi**: tabel `currencies` (ISO 4217) dan pemisahan `master_accounts` dari `accounts`.
- **Usulan asisten**: PRD sebagai penulisan ulang, skema ini referensi saja; keputusan akhir di pemilik.
- Repo aplikasinya baru kerangka (`index.html` kosong).

## Cakupan
Detail perbandingan per butir PRD ada di `Tinjauan PRD household v1.0`. Salinan repo ada di `kit/knowledge/02-areas/_repos/household` (di-gitignore).

## Dipakai oleh
- `Fondasi platform household` dan `MVP akuntansi rumah tangga` sebagai bahan perbandingan desain data.
