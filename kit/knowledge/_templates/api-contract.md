# Kontrak API: {nama-layanan}

<!-- Ringkasan kontrak yang mudah dibaca manusia. Sumber kebenaran bisa berupa spesifikasi OpenAPI; bila ada, dokumen ini hanya merujuk dan merangkum, dan bila berbeda maka OpenAPI yang menang. Template ini bukan catatan graf. Jangan taruh kredensial atau data pribadi nyata di contoh. -->

- Versi kontrak: {v1}
- Pemilik: {nama}
- Status: draf / disepakati / berlaku
- Sumber kebenaran: {OpenAPI di repositori {nama-repo} atau dokumen ini}

## 1. Ringkasan resource
| Resource | Fungsi | Pemilik data |
|---|---|---|
| {pesanan} | {satu kalimat} | {layanan} |

## 2. Tabel endpoint
<!-- Idempotency: ya bila pengulangan permintaan aman (GET, PUT, DELETE, atau POST dengan kunci idempotensi). -->
| Metode | Path | Deskripsi | Auth | Idempotency |
|---|---|---|---|---|
| GET | /v1/{resource} | {daftar} | {peran atau scope} | ya |
| GET | /v1/{resource}/{id} | {detail} | {peran} | ya |
| POST | /v1/{resource} | {buat} | {peran} | ya dengan header {Idempotency-Key} |
| PUT | /v1/{resource}/{id} | {ganti} | {peran} | ya |
| DELETE | /v1/{resource}/{id} | {hapus} | {peran} | ya |

## 3. Format request dan response
- Tipe konten: {JSON, UTF-8}
- Penamaan field: {snake_case atau camelCase, satu saja}
- Format waktu: {ISO 8601, zona waktu UTC}
- Header wajib: {nama header, tanpa nilai}

Skema {resource}:
| Field | Tipe | Wajib | Aturan |
|---|---|---|---|
| {id} | {string} | ya | {format} |
| {nama-field} | {tipe} | {ya/tidak} | {panjang, rentang, enum} |

## 4. Model error
Satu bentuk untuk semua error:
```json
{
  "kode": "{KODE_ERROR}",
  "pesan": "{pesan untuk manusia}",
  "detail": [{ "field": "{nama-field}", "alasan": "{alasan}" }],
  "id_korelasi": "{id-untuk-pelacakan}"
}
```
| Status | Kode | Arti | Boleh di-retry? |
|---|---|---|---|
| 400 | {VALIDASI_GAGAL} | {input tidak valid} | tidak |
| 401 | {TIDAK_TERAUTENTIKASI} | {kredensial hilang atau salah} | tidak |
| 403 | {DILARANG} | {tidak berhak} | tidak |
| 404 | {TIDAK_DITEMUKAN} | {resource tidak ada} | tidak |
| 409 | {KONFLIK} | {bentrok versi atau duplikat} | tergantung |
| 429 | {TERLALU_BANYAK} | {melewati batas laju} | ya, setelah jeda |
| 500 | {GALAT_INTERNAL} | {kegagalan server} | ya |

## 5. Pagination
- Gaya: {cursor atau offset}
- Parameter: {limit, cursor}
- Batas: bawaan {N}, maksimum {M}
- Urutan bawaan: {field dan arah}
- Bentuk respons: {data, tautan halaman berikutnya}

## 6. Versioning
- Skema: {versi di path}
- Perubahan yang tidak merusak: {tambah field opsional, tambah endpoint}
- Perubahan yang merusak: {versi baru, masa transisi {N} bulan}
- Kebijakan deprecation: {pemberitahuan dan tenggat}

## 7. Rate limit
| Kelas klien | Batas | Jendela | Perilaku saat lewat |
|---|---|---|---|
| {internal} | {N} permintaan | {per menit} | {429 dengan petunjuk jeda} |

## 8. Timeout dan retry
- Timeout server: {N} detik
- Timeout yang disarankan untuk klien: {N} detik
- Retry: {eksponensial dengan jitter, maksimum {N} kali, hanya untuk permintaan idempotent atau berkunci idempotensi}

## 9. Contoh
Request:
```
POST /v1/{resource}
Idempotency-Key: {kunci-unik}
Content-Type: application/json

{ "{field}": "{nilai-contoh}" }
```
Response sukses ({201}):
```json
{ "id": "{id-contoh}", "{field}": "{nilai-contoh}" }
```
Response gagal ({400}): {contoh sesuai model error}

## 10. Catatan kompatibilitas
- Konsumen yang terdampak: {daftar}
- Field yang boleh diabaikan klien: {aturan toleransi field tak dikenal}
- Rencana perubahan mendatang: {daftar}
- Riwayat perubahan kontrak: {tanggal, versi, ringkasan}
