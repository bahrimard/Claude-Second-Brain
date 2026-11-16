# {{NAMA_PROYEK}}

{{DESKRIPSI_PROYEK}}. Konteks lengkap ada di `knowledge/` (PARA berbentuk folder berkode pemilik, diindeks sebagai graf; peta isinya di `knowledge/README.md`). Panggil asisten "{{NAMA_ASISTEN}}". Bahasa kerja: {{BAHASA_KERJA}}. Pemilik proyek: {{NAMA_PEMILIK}} (satu-satunya yang menyetujui ADR dan mengubah `RULES.md`).

## Hukum proyek (wajib, tidak boleh dilanggar)
@knowledge/RULES.md

**Awal sesi, sebelum mengerjakan apa pun: tanyakan nama pengguna (RULES H20)** dan beri tahu bahwa kodenya penting (menjadi bagian nama folder miliknya dan pengenal kolaborasi).

## Keahlian
Untuk tugas arsitektur, rekayasa, Git dan kolaborasi kode, backend, DBA (administrasi database), IT Audit, IT Compliance, pasar modal, payment dan ledger, fraud KYC dan AML, test automation, DevOps dan cloud, frontend dan UI/UX, video animasi, digital marketing, manajemen, manajemen pengujian (QA Lead), keamanan informasi, ITSM, atau kepatuhan, baca dulu `knowledge/_panduan/Peta skillset.md`, lalu hub yang ditunjuknya. Jangan mengutip regulasi dari ingatan: hanya dari catatan regulasi yang `verified` berupa tanggal.

## Sebelum aksi yang berefek samping
Berlaku untuk git (branch, commit, push, merge, PR), perubahan database, deploy, menghapus atau menimpa file, dan mengirim sesuatu keluar. Sebelum menyentuhnya:
1. **Cocokkan tugasnya di tabel "Pra-aksi" pada `knowledge/_panduan/Peta skillset.md`**, lalu baca catatan yang ditunjuk sampai tuntas (`brain.py read NAMA`, atau `--section`). Jangan memotong keluaran `tanya` atau `read` dengan `head` atau `tail`: bagian yang terpotong bisa memuat aturan penentu.
2. **Baca konvensi repo itu sendiri, bukan hanya kit**: `git log --oneline`, `git branch -a`, `docs/adr/`, `CONTRIBUTING`, README. Strategi yang sudah ada diikuti (H17).
3. **Cek identitas git**: `git config user.name` dan `git config user.email`. Bila kosong, tanyakan pemilik; jangan menebak dan jangan mengubah konfigurasi git tanpa izin.
4. **Tampilkan rencana, lalu tunggu konfirmasi** tiap aksi (H18).

Bila sesi dibuka dari luar akar proyek ini, file ini, hook, dan pagar izin tidak termuat. Baca `knowledge/_panduan/Memakai kit dari folder lain.md`, dan anggap semua aksi berefek samping wajib konfirmasi.

## Memori Claude
Memori Claude (`MEMORY.md` dan berkas di folder memorinya) menyimpan kebiasaan dan koreksi dari pemilik; pengetahuan proyek tetap di `knowledge/`. Bila memori proyek ini masih kosong, tawarkan memasang memori awal dari `knowledge/_panduan/Memori awal Claude.md` dan tunggu persetujuan pemilik.

Perintah `python3 knowledge/...` di dokumen: bila `python3` tidak berfungsi (mis. Windows), jalankan `sh .claude/pyrun.sh knowledge/...` yang memilih interpreter Python 3 yang benar.

## Kondisi proyek
{{KONDISI_PROYEK}}
