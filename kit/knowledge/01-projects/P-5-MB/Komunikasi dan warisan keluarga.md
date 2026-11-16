---
node_id: komunikasi-dan-warisan-keluarga
node_para: project
title: Komunikasi dan warisan keluarga
type: project
status: draf
source: doc
updated: 2026-11-16
summary: Fase 4 PRD: chat keluarga, catatan rahasia, manajemen dokumen, repositori wasiat, dan alur akses darurat yang teraudit; belum berjadwal.
hub: ya
mulai:
selesai:
relates: [PRD Family Household Management Platform v1.0, Fondasi platform household, Keamanan dan privasi household, Tata kelola data household]
---
#household #warisan
## Inti
- **Tujuan**: keluarga dapat berkomunikasi dan menyimpan catatan rahasia serta dokumen warisan dengan akses terkontrol dan teraudit.
- **Mulai dan selesai**: belum ditentukan, status `draf`. Bergantung pada Fase 0.
- **Selesai bila** (kriteria keluar Fase 4 PRD):
  - [ ] Percakapan punya keanggotaan eksplisit.
  - [ ] Catatan rahasia tidak dapat diakses tanpa otorisasi.
  - [ ] Dokumen wasiat berversi dan akses-terkontrol.
  - [ ] Akses darurat dapat diaudit.
- **Di luar batas**: modul ini tidak membuat wasiat yang otomatis sah secara hukum.

## Tujuan
Menjaga catatan paling sensitif keluarga: percakapan, catatan pribadi, dan dokumen warisan.

## Ruang lingkup
### Masuk
- MOD-05 dan MOD-06, serta menu Documents.
### Keluar
- Pembuatan wasiat sah hukum; penyimpanan password mentah atau PIN bank.

## Kebutuhan
Chat dan catatan rahasia ada di [[Kebutuhan komunikasi dan catatan rahasia household]]. Wasiat dan akses darurat ada di [[Kebutuhan wasiat dan warisan household]].

## Jadwal dan tonggak
| Tonggak | Tanggal | Status |
|---|---|---|
| Jadwal belum ditetapkan | | draf |

## Risiko dan keputusan terbuka
- E2EE catatan rahasia bertabrakan dengan akses darurat yang tidak boleh melewati enkripsi: mekanisme kunci belum ditentukan ([[Tinjauan PRD household v1.0]]).
- Validitas hukum wasiat dan waris harus diverifikasi profesional hukum sebelum rilis komersial.
- Menu Documents belum punya modul sendiri di PRD.

## Hasil (Express)
Belum ada.
