# ADR-0001: Strategi branching dan format commit

## Inti
- **Status**: usulan. Belum disetujui pemilik; belum menjadi keputusan (RULES H10). Diusulkan oleh asisten pada 6 November 2026, keputusan ada di pemilik repo.
- **Konteks**: repo ini berisi kit boilerplate dengan satu pemilik. Belum ada CI, belum ada rilis berversi ganda, dan perubahan biasanya kecil (satu skillset, satu aturan, atau satu perbaikan). Commit pertama (`15b875c`) sudah masuk langsung ke `main` karena repo remote masih kosong; itu pengecualian sekali, dan keputusan ini berlaku sejak commit berikutnya.
- **Keputusan usulan**: GitHub Flow. `main` selalu dalam kondisi siap pakai. Perubahan dikerjakan di branch pendek dengan nama `jenis/ringkasan-singkat` (mis. `feat/skillset-x`, `fix/link-putus`, `docs/adr-xxxx`), lalu digabung ke `main` lewat merge request. Format commit mengikuti Conventional Commits tanpa atribusi Claude atau asisten lain (RULES H17).
- **Perlindungan `main` (usulan)**: tanpa push langsung, merge request wajib, tanpa force push. Persetujuan reviewer dan CI menyusul ketika repo punya CI.

## Konsekuensi
- **Didapat**: `main` selalu bisa dipakai, riwayat mudah ditelusuri, dan setiap perubahan punya satu tujuan yang jelas.
- **Hilang**: perubahan kecil pun perlu branch dan merge request, sehingga ada langkah tambahan.
- **Risiko diterima**: selama belum ada CI, `main` hanya dilindungi oleh aturan dan konfirmasi pemilik (H18), bukan oleh pemeriksaan otomatis.

## Alternatif yang ditolak
- **Git Flow** (`develop`, `release`, `hotfix`): beban struktur tidak sebanding, karena belum ada rilis berversi terjadwal atau versi lama yang perlu didukung.
- **Trunk-based**: butuh CI dan tes otomatis yang kuat serta disiplin tinggi. Repo ini belum punya keduanya.
- **Langsung ke `main` terus-menerus**: bertentangan dengan perlindungan `main` dan membuat riwayat sulit ditinjau.

## Kapan ditinjau ulang
- Repo mulai punya CI dan tes otomatis (pertimbangkan perlindungan dengan pemeriksaan CI wajib).
- Ada kebutuhan rilis berversi atau patch untuk versi lama (pertimbangkan release branch di atas GitHub Flow).
- Tim bertambah dan perlu aturan review yang lebih ketat.
