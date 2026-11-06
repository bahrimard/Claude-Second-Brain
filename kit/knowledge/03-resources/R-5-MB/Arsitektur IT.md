---
node_id: hub-arsitektur
node_para: resource
title: Hub arsitektur IT
type: method
status: aktif
source: rekomendasi
updated: 2026-10-29
summary: Pintu masuk perancangan sistem: dari kebutuhan bisnis ke Quality Attribute, skor, gaya arsitektur, data, cache, komunikasi, zona, HA, dan arsip. Baca alur-perancangan dulu.
hub: ya
relates: [Rekayasa sistem, Operasi dan perbaikan berkelanjutan]
---
## Inti
- **Mulai dari [[Alur perancangan arsitektur ujung ke ujung]]**: urutan langkah dan gerbang keputusannya. Catatan lain di hub ini dibaca sesuai keputusan yang sedang diambil.
- Keputusan arsitektur diturunkan dari **skor terukur**, bukan selera: [[Quality Attribute Scenario dan utility tree]] lalu [[Matriks keputusan berbobot untuk arsitektur]].
- Hasil keputusan ditulis sebagai ADR berstatus usulan sampai pemilik menyetujui (RULES H10).
- Sederhana dulu: [[Gaya arsitektur sistem dan jalur evolusinya]] memuat kapan **tidak** perlu microservices.

## Anggota
| Butuh memutuskan | Baca |
|---|---|
| Urutan dan gerbang perancangan | [[Alur perancangan arsitektur ujung ke ujung]] |
| Menerjemahkan kebutuhan jadi atribut mutu | [[Quality Attribute Scenario dan utility tree]] |
| Menghitung skor kandidat | [[Matriks keputusan berbobot untuk arsitektur]] |
| Monolit, SOA, microservices, nanoservices | [[Gaya arsitektur sistem dan jalur evolusinya]] |
| Layering di dalam service | [[Layering di dalam service dan pola antar-service]] |
| Jenis database | [[Pemilihan jenis database berdasarkan pola akses]] |
| Cache: kapan dan untuk apa | [[Metode caching - kapan di mana dan batasnya]] |
| Sync, async, antrean, pub-sub, RabbitMQ | [[Metode komunikasi sinkron dan asinkron]] |
| Firebase, bot Telegram, kanal notifikasi | [[Metode arsitektur notifikasi]] |
| Lapis gateway dan zona jaringan | [[Metode zona jaringan dan lapis gateway]] |
| HA, vertical atau horizontal scaling | [[Metode high availability dan scaling]] |
| Arsip, rotasi, retensi data | [[Metode arsip rotasi dan siklus hidup data]] |
