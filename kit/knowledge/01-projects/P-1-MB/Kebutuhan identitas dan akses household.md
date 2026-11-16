---
node_id: kebutuhan-identitas-dan-akses-household
node_para: project
title: Kebutuhan identitas dan akses household
type: project
status: usulan
source: doc
updated: 2026-11-16
summary: Ringkasan MOD-01 PRD: autentikasi, profil, dan kontrol akses berlapis yang dievaluasi per resource dan ditegakkan di server.
part_of: [Fondasi platform household]
relates: [Keamanan dan privasi household]
---
#household #akses
## Inti
- **Autentikasi**: registrasi dan login email, verifikasi email, reset password, nomor telepon opsional, OAuth (Google kandidat awal), MFA, manajemen sesi dan perangkat, pemulihan akun.
- **Profil**: ID unik, nama lengkap dan tampilan, foto, tanggal lahir dan gender opsional, zona waktu, bahasa, pengaturan privasi, status akun. Field sensitif tidak otomatis terlihat anggota lain.
- **Akses bukan role global**: kombinasi role, keanggotaan household, relasi, kepemilikan resource, permission, klasifikasi data, dan kebijakan berbagi. Satu orang bisa admin di household A dan anggota di household B.
- **Persona**: Owner, Administrator, Member, Child/Dependent (akses terbatas, dikelola wali), Extended Family (hanya yang dibagikan eksplisit).
- **Wajib**: izin sementara, pencabutan akses langsung berlaku, audit log, data pribadi dipisah dari data bersama.

## Kriteria penerimaan (PRD §4.3)
- Satu user dapat bergabung ke banyak household dengan role berbeda.
- Pencabutan keanggotaan langsung menghapus akses ke resource terlindungi.
- Otorisasi API ditegakkan di server, bukan hanya lewat tampilan.

## Yang belum jelas
- Klasifikasi data lima level belum dipetakan ke level privasi catatan ([[Tinjauan PRD household v1.0]]).
- Pemisahan tabel Person dan akun login ada di PRD §15.4 butir 7.
