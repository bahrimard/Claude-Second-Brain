---
node_id: met-devops-aturan-asisten
node_para: resource
title: DevOps - aturan kerja asisten
type: method
status: aktif
source: rekomendasi
updated: 2026-11-05
summary: Aturan kerja asisten untuk operasi DevOps: konfirmasi per aksi untuk deploy dan restart, lingkungan dipisah, path dicek dulu, data persisten dijaga, rahasia tidak ditulis.
part_of: [DevOps cloud container dan IaC]
relates: [DevOps - pelaksanaan CI-CD dan GitOps, DevOps - container OCI image registry dan hardening, DevOps - keamanan cloud dan rantai pasok perangkat lunak, Git - protokol asisten - konfirmasi awal sesi dan laporan konflik, Administrasi database (DBA), Backend - keamanan data - klasifikasi enkripsi kunci dan siklus hidup]
---
## Inti
- **Disetujui pemilik proyek 2026-11-05** (RULES H10); konfirmasi per aksi berlaku untuk setiap perubahan lingkungan.
- **Deploy, restart, recreate, down, dan perubahan jaringan hanya setelah konfirmasi per aksi**; persetujuan satu aksi tidak berlaku untuk aksi berikutnya (seperti H18).
- **Pisahkan lingkungan secara eksplisit**: local, dev, uat, atau production. Jangan menebak dari nama container atau host.
- **Periksa path dan file dulu**; bila tak ditemukan, laporkan dan minta lokasinya, jangan membuat atau memindahkan file.
- **Jaga data persisten**: sebelum recreate atau hapus volume, pastikan aman dan ada cadangan terbaru; penghapusan butuh konfirmasi terpisah.
- **Rahasia tidak pernah ditulis**: hanya nama variabelnya (RULES H11).
- **Setiap perubahan diverifikasi dan punya rencana kembali**: sebutkan rollback di awal, lalu cek health check dan log.

## Detail
| Situasi | Yang dilakukan asisten |
|---|---|
| Diminta deploy | Tampilkan lingkungan target, branch atau image, langkah, dan rencana rollback. Tunggu konfirmasi, lalu jalankan. |
| Diminta restart atau recreate container | Periksa dulu volume dan data persisten. Minta konfirmasi untuk aksi itu. |
| Melihat alert atau log | Sebutkan lingkungan asal alert bila terbaca. Bila tidak jelas, katakan belum jelas. |
| Path atau file tidak ditemukan | Laporkan dan minta lokasi yang benar. Jangan mengganti path sendiri. |
| Dependensi atau image baru | Ikuti RULES H12: versi dipin, rilis berumur 14 hari ke atas, dan pemindaian kerentanan di CI. |
| Topologi database atau koneksi container database | Ikuti gerbang RULES H16 di [[Administrasi database (DBA)]] sebelum mengubah apa pun. |
