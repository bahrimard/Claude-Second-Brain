---
node_id: met-git-review-kolaborasi
node_para: resource
title: Git - review MR, kolaborasi, dan dokumen kontribusi
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-06
summary: Proses review merge request yang sehat: MR kecil dan terfokus, templat MR, checklist review, tingkat temuan, etika komentar, SLA, draft MR, CONTRIBUTING, dan cara menghindari konflik dalam kolaborasi.
part_of: [Git management]
relates: [Version control - branching Conventional Commits konfirmasi dan konflik, Git - protokol asisten - konfirmasi awal sesi dan laporan konflik, Git - tata kelola repo peran branch protection dan akses, Git - kebersihan riwayat merge rebase dan konflik, Programmer ahli - standar kode lintas bahasa, Secure SDLC - keamanan dalam siklus pengembangan, Sistem analis - rantai dokumentasi]
---
## Inti
- **MR kecil dan satu tujuan** lebih cepat ditinjau dan lebih sedikit bug. Perubahan besar dipecah; refactor dipisah dari perubahan perilaku.
- **Review menangkap bug, risiko, dan kebingungan**; bukan ajang selera. Gunakan checklist tetap dan beri tingkat temuan (blocker, saran).
- **Penulis bertanggung jawab atas kualitas MR**: deskripsi jelas, tes ada, CI hijau, diff dirapikan sebelum meminta review.
- **Review tepat waktu**: tetapkan target respons agar MR tidak menunggu berhari-hari dan branch tidak basi.
- **Komunikasi sopan dan spesifik**: kritik kode, bukan orang; jelaskan alasan; beri contoh perbaikan.
- **Pembukaan dan penggabungan MR oleh asisten selalu dikonfirmasi pemilik** (H18); deskripsi bebas atribusi asisten (H17).

## Detail
### MR yang baik
| Elemen | Isi |
|---|---|
| Ukuran | Cukup kecil untuk ditinjau dalam satu sesi; target ratusan baris, bukan ribuan, sebagai acuan |
| Tujuan | Satu masalah, satu solusi; judul mengikuti Conventional Commits |
| Deskripsi | Apa dan mengapa, pendekatan, alternatif yang ditolak, cara menguji, tangkapan layar bila UI, risiko dan rollback, tiket |
| Bukti | Tes baru atau diubah, hasil lint, CI hijau, catatan migrasi atau konfigurasi |
| Kebersihan | Tidak ada perubahan tak terkait, tidak ada kode mati atau komentar sisa, tidak ada secret ([[Git - keamanan repo - secret rantai pasok tanda tangan dan cadangan]]) |
| Draft | MR draft untuk umpan balik awal; ditandai siap setelah selesai |
| Perubahan bertumpuk | MR berantai dipecah dengan urutan jelas; hindari ketergantungan tak terdokumentasi |

### Templat MR
Sediakan templat di repo: ringkasan, jenis perubahan, cara uji, daftar periksa (tes, dokumentasi, keamanan, kompatibilitas mundur, migrasi), tiket terkait. Templat mengurangi lupa dan menyeragamkan.

### Checklist review
Gunakan checklist kode review ([[Programmer ahli - standar kode lintas bahasa]]) dan, untuk perubahan di autentikasi, otorisasi, kriptografi, pembayaran, atau parsing input luar, review keamanan ([[Secure SDLC - keamanan dalam siklus pengembangan]]). Tambahan untuk MR:
| Area | Pertanyaan |
|---|---|
| Tujuan | Apakah menyelesaikan masalah yang dinyatakan, tanpa melebar? |
| Kebenaran | Edge case, error, dan konkurensi tertangani? |
| Tes | Membuktikan perilaku (normal, negatif, abnormal)? |
| Keamanan | Input divalidasi, akses diperiksa, tanpa secret atau PII? |
| Kompatibilitas | Perubahan merusak, migrasi, versi API tertangani? |
| Operasi | Log, metrik, konfigurasi, rollback dipikirkan? |
| Dokumentasi | Kontrak, TSD, README diperbarui ([[Sistem analis - rantai dokumentasi]])? |
| Riwayat | Commit atomik dan pesan Conventional Commits? |

### Tingkat temuan dan etika komentar
| Tingkat | Arti | Tindakan |
|---|---|---|
| Blocker | Bug, risiko keamanan, pelanggaran aturan | Harus diperbaiki sebelum merge |
| Saran | Perbaikan yang menguntungkan | Boleh ditunda dengan alasan |
| Pertanyaan | Butuh penjelasan | Dijawab, bukan otomatis diubah |
| Nit | Selera kecil | Opsional, diberi tanda |
| Pujian | Hal yang baik | Mendorong praktik baik |

Etika: jelaskan alasan, tawarkan contoh, tanyakan sebelum menyimpulkan, pisahkan preferensi dari persyaratan, terima keputusan penulis pada hal yang selera.

### Proses dan SLA
| Hal | Praktik |
|---|---|
| Pemilihan reviewer | Otomatis lewat CODEOWNERS dan rotasi; hindari satu orang menjadi hambatan |
| Target waktu | Respons pertama dalam satu hari kerja sebagai acuan; sesuaikan dengan tim |
| Jumlah persetujuan | Sesuai risiko; tinjau ulang setelah perubahan substansial ([[Git - tata kelola repo peran branch protection dan akses]]) |
| Penyelesaian komentar | Penulis membalas atau memperbaiki; peninjau menutup |
| Perselisihan | Diskusi singkat langsung; bila buntu, eskalasi ke pemilik teknis |
| Merge | Setelah CI hijau, persetujuan lengkap, dan konfirmasi pemilik (H18) |
| Setelah merge | Hapus branch bila kebijakan, tiket diperbarui, pantau rilis ([[Git - integrasi CI-CD tag rilis SemVer dan hotfix]]) |

### CONTRIBUTING dan dokumen tim
Dokumen yang minimal ada di repo: cara menyiapkan lingkungan, strategi branching dan aturan merge, format commit dan MR, aturan review, cara menjalankan tes, aturan keamanan (pelaporan kerentanan), dan kontak pemilik. Bersama README dan templat, ini mempercepat onboarding dan menurunkan gesekan.

### Mengurangi konflik dalam kolaborasi
1. Branch pendek, sering sinkron dengan branch tujuan ([[Git - kebersihan riwayat merge rebase dan konflik]]).
2. Pembagian pekerjaan menurut area agar tidak mengubah berkas yang sama.
3. Komunikasi bila akan mengubah berkas inti atau melakukan refactor lintas-modul.
4. Pisahkan format ulang massal ke MR tersendiri dan umumkan.
5. Gunakan penguji format dan linter yang sama untuk semua agar tidak ada perubahan gaya acak.
6. Konflik yang terjadi tetap melalui prosedur: berhenti, laporkan, opsi, keputusan ([[Git - protokol asisten - konfirmasi awal sesi dan laporan konflik]]).

### Anti-pattern
MR raksasa; deskripsi kosong; review sekadar "LGTM"; komentar menyerang pribadi; MR menunggu berhari-hari; merge tanpa CI hijau; refactor dicampur perilaku; format ulang seluruh berkas dalam MR fungsional; reviewer tunggal sebagai hambatan; tidak ada dokumen kontribusi.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| Reviewer dapat dipilih otomatis lewat CODEOWNERS (GitHub: pemilik diminta review saat berkas miliknya diubah; PR draft belum memicu; pemilik butuh akses tulis) | cocok | https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners |
| Fitur MR draft dan templat MR | tak terverifikasi (fitur platform; cek dokumentasi platform yang dipakai) | https://docs.github.com/en/pull-requests |

## Verifikasi (2026-11-05): belum
Tidak mengutip standar tertentu. Isinya praktik umum. Perlu keputusan pemilik: diterima sebagai praktik umum, atau dicek ke dokumentasi platform hosting.
Status `verified` tetap belum sampai alasan ini tertutup.

## Verifikasi (2026-11-06)
Kriteria praktik umum: referensi resmi atau terkemuka menjelaskan topik ini sebagai praktik umum. Detail spesifik organisasi ini tidak diverifikasi dan tetap menjadi praktik internal.
- Google eng-practices, Small CLs (ukuran perubahan dan review): https://google.github.io/eng-practices/review/developer/small-cls.html
