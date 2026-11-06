---
node_id: met-testauto-api-kontrak
node_para: resource
title: Uji API dan kontrak - REST, gRPC, skema, consumer-driven, otorisasi, idempotensi
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-03
summary: Otomasi uji API: REST dan gRPC, validasi skema OpenAPI, kontrak consumer-driven lawan provider, uji negatif, autentikasi dan otorisasi per peran dan objek, idempotensi, timeout, mock server, versi.
part_of: [Otomasi pengujian dan performance testing]
relates: [Sistem analis - kontrak API contract-first, Backend engineering, Backend - konkurensi resiliensi dan transaksi, Backend - kapan sinkron kapan asinkron kapan masuk antrean, Test automation - uji performa dan beban, Secure SDLC - keamanan dalam siklus pengembangan, Skenario uji - normal anomaly dan abnormal flow, Test automation - strategi piramida dan ROI otomasi, Test automation - uji unit komponen dan integrasi, Test automation - data uji dan lingkungan, Test automation - uji non-fungsional otomatis selain performa, Test automation - pengujian otomatis untuk sistem keuangan dan pembayaran]
---
## Inti
- **Uji API di level layanan**: lebih cepat dan stabil daripada UI; banyak E2E UI sebaiknya pindah ke sini.
- **Kontrak adalah sumber kebenaran antar-tim**: skema (OpenAPI) menjelaskan bentuk; consumer-driven membuktikan penyedia memenuhi kebutuhan konsumen.
- **Otorisasi diuji per peran dan per objek**: satu endpoint lolos cek peran tetapi bocor lintas objek (BOLA) mencederai data nasabah. Bukti untuk gerbang RULES H15.
- **Idempotensi dan ulang permintaan wajib diuji** untuk operasi yang mengubah state, terutama uang: "gagal" bisa berarti "berhasil tapi terlambat".
- **Uji negatif dan batas** memakai teknik desain tes ([[Skenario uji - normal anomaly dan abnormal flow]], [[Strategi pengujian - piramida dan teknik desain tes]]), diotomatiskan parametrik.
- Kontrak desain API di [[Sistem analis - kontrak API contract-first]]; gerbang keamanan backend di [[Backend engineering]].

## Detail
### Peta uji API
| Jenis | Menjawab | Level | Kapan jalan |
|---|---|---|---|
| Validasi skema (respons sesuai OpenAPI) | Bentuk data sesuai kontrak tertulis? | API | Tiap PR |
| Fungsional per endpoint | Aturan bisnis benar di batas HTTP atau gRPC? | API atau komponen | Tiap PR |
| Kontrak consumer-driven | Penyedia memenuhi harapan konsumen nyata? | Kontrak | Tiap PR di sisi penyedia dan konsumen |
| Negatif dan batas | Penolakan benar, tanpa efek samping? | API | Tiap PR |
| Autentikasi dan otorisasi | Hanya yang berhak boleh mengakses | API | Tiap PR dan terjadwal |
| Idempotensi dan ulang | Pengulangan aman? | API dengan DB nyata | Tiap PR (jalur uang) |
| Ketahanan (timeout, dependensi gagal) | Perilaku saat sistem lain lambat atau mati | API dengan stub galat | Terjadwal dan sebelum rilis |
| Kompatibilitas mundur | Versi baru tidak merusak klien lama | Kontrak dan skema | Tiap perubahan API |
| Beban | Latensi dan kapasitas | Beban | Lihat [[Test automation - uji performa dan beban]] |

### Uji REST
- Tes memanggil endpoint nyata dari proses uji (servis berjalan lokal atau di container) dan memeriksa **status, header penting, dan badan**.
- Periksa bukan hanya "200", tetapi **efek**: data tersimpan benar, event diterbitkan, saldo berubah, tidak ada efek samping pada kasus gagal.
- Bedakan kode status dengan tepat (praktik umum): 400 atau 422 untuk input salah, 401 untuk tidak terautentikasi, 403 untuk tidak berwenang, 404 untuk tidak ditemukan, 409 untuk konflik, 429 untuk dibatasi laju, 5xx untuk kegagalan server. Kebijakan tim yang konsisten lebih penting daripada pilihan tertentu.
- Format galat konsisten (kode galat mesin, pesan manusia, tanpa membocorkan detail internal) dan diuji.
- Tes membaca konfigurasi dari variabel lingkungan; tidak ada URL atau kredensial di repositori (RULES H11).

### Uji gRPC
| Aspek | Uji | Catatan |
|---|---|---|
| Kode status | Setiap jalur gagal menghasilkan kode yang dimaksud: `INVALID_ARGUMENT` (input salah apa pun keadaan sistem) lawan `FAILED_PRECONDITION` (keadaan sistem belum memungkinkan); `UNAUTHENTICATED` (kredensial tak ada atau tidak valid) lawan `PERMISSION_DENIED` (dikenal tapi tak berhak) | Beberapa kode hanya dihasilkan kode aplikasi (mis. `INVALID_ARGUMENT`, `NOT_FOUND`, `ALREADY_EXISTS`, `FAILED_PRECONDITION`) |
| Deadline | Klien menetapkan deadline eksplisit (gRPC tidak menetapkan bawaan, sehingga klien bisa menunggu tanpa batas); uji bahwa panggilan lambat berakhir `DEADLINE_EXCEEDED`; server menghentikan kerja saat dibatalkan | Pada operasi yang mengubah state, `DEADLINE_EXCEEDED` bisa berarti kerja tetap berhasil, jadi rekonsiliasi dan idempotensi wajib |
| Propagasi deadline | Panggilan ke layanan hilir menghormati sisa waktu | Perilaku otomatis berbeda antar bahasa; uji di bahasa yang dipakai |
| Retry | `UNAVAILABLE` boleh diulang dengan jeda; `ABORTED` berarti ulangi di tingkat lebih tinggi (mis. baca-ubah-tulis); `FAILED_PRECONDITION` tidak membaik dengan retry | Retry hanya aman untuk operasi idempoten |
| Streaming | Pesan banyak, pembatalan di tengah, penutupan sepihak | Uji juga klien yang lambat |
| Skema (proto) | Pemeriksaan kompatibilitas mundur pada berkas proto di CI | Bidang baru opsional, jangan memakai ulang nomor bidang (praktik umum) |

### Validasi skema OpenAPI
- OpenAPI adalah format deskripsi HTTP API yang bisa dibaca mesin dan manusia; objek Schema-nya mengikuti JSON Schema (versi terbaru spesifikasi merujuk draf 2020-12).
- **Dua arah validasi**: (1) respons nyata dari penyedia dibandingkan dengan skema, (2) permintaan contoh konsumen dibandingkan dengan skema.
- Alat berbasis skema seperti Schemathesis membangkitkan tes property-based dari skema OpenAPI atau GraphQL untuk menemukan error server, respons yang melanggar skema, dan celah validasi input. Hasil bisa diekspor ke format seperti JUnit XML sehingga cocok di CI.
- Skema yang tidak dirawat adalah kontrak palsu: jadikan skema bagian PR (perubahan endpoint wajib mengubah skema) dan gagalkan build bila respons menyimpang.
- Skema menyatakan **bentuk**, bukan **perilaku**: aturan bisnis tetap diuji di tes fungsional.

### Uji kontrak: consumer-driven lawan provider
| Aspek | Consumer-driven (mis. Pact) | Berbasis skema atau provider-driven |
|---|---|---|
| Siapa yang mendefinisikan | Konsumen menuliskan apa yang ia butuhkan (contoh request dan response) lewat tesnya sendiri | Penyedia menerbitkan dokumen (mis. OpenAPI) |
| Apa yang diuji | Hanya bagian yang dipakai konsumen | Seluruh permukaan yang terdokumentasi |
| Kelebihan | Penyedia tahu persis apa yang aman diubah; deteksi dini perubahan yang merusak | Cakupan luas; bagus untuk API publik |
| Kekurangan | Hanya setajam jumlah konsumen yang menulis kontrak | Tidak membuktikan konsumen memakai API dengan benar |
| Cocok bila | Layanan internal dengan konsumen yang dikenal | API publik atau banyak konsumen tak dikenal |

Alur consumer-driven yang umum:
1. Konsumen menulis tes terhadap mock penyedia; eksekusi tes menghasilkan berkas kontrak (pact).
2. Kontrak diterbitkan ke penampung bersama (mis. Pact Broker).
3. Penyedia menjalankan **verifikasi** terhadap kontrak itu di pipeline-nya sendiri.
4. Sebelum deploy, pemeriksaan "bisakah aku deploy" menanyakan ke penampung apakah versi ini sudah diverifikasi terhadap versi pasangan yang berjalan di lingkungan target (Pact Broker menyediakan `can-i-deploy` untuk ini).
5. Perubahan merusak terdeteksi di PR, bukan di produksi.

Aturan praktis:
- Kontrak memuat contoh minimum yang dibutuhkan konsumen, bukan seluruh respons.
- Gunakan pencocokan berdasar tipe atau pola untuk nilai dinamis (ID, waktu), bukan nilai persis.
- Kontrak bukan pengganti tes fungsional penyedia; ia hanya menjaga kesepakatan antarmuka.
- Setiap konsumen baru menambah kontrak; penyedia tidak mengubah yang dipakai tanpa berkoordinasi.
- Kontrak juga untuk pesan asinkron (event, antrean): lihat [[Backend - kapan sinkron kapan asinkron kapan masuk antrean]].

### Uji negatif dan batas
Turunkan dari equivalence partitioning dan boundary value ([[Strategi pengujian - piramida dan teknik desain tes]]) dan jadikan tes tabel.
| Kelas | Contoh kasus | Harapan |
|---|---|---|
| Field wajib hilang atau null | Tanpa nominal, tanpa rekening tujuan | Penolakan dengan galat per field, tanpa efek samping |
| Tipe dan format salah | Teks di field angka, tanggal tak valid | Penolakan jelas |
| Batas nilai | Nol, negatif, tepat limit, limit + 1, nilai sangat besar, presisi desimal berlebih | Sesuai aturan bisnis |
| Panjang dan karakter | String kosong, sangat panjang, karakter khusus, Unicode | Tidak crash, tidak terpotong diam-diam |
| Badan rusak | JSON tak valid, content-type salah, badan terlalu besar | 4xx terkendali, bukan 5xx |
| Parameter tak dikenal atau tambahan | Bidang tak ada di skema | Sesuai kebijakan (abaikan atau tolak), konsisten |
| Paginasi dan filter | Halaman 0, ukuran sangat besar, pengurutan tak valid | Batas dipaksakan |
| Header | Hilang atau berformat salah | Penolakan atau bawaan yang terdokumentasi |
| Injeksi | Karakter pengganggu SQL, skrip, atau path | Ditolak atau dinetralkan; bukti keamanan negatif (RULES H15) |

### Uji autentikasi dan otorisasi
| Lapisan | Uji | Contoh |
|---|---|---|
| Autentikasi | Tanpa kredensial, kredensial kedaluwarsa, tak valid, dicabut | 401, tanpa efek |
| Otorisasi fungsi (per peran) | Setiap peran memanggil setiap fungsi: yang diizinkan lolos, sisanya ditolak | Peran biasa mencoba fungsi admin diganti metode HTTP lain |
| Otorisasi objek (per objek) | Pengguna A mengakses objek milik pengguna B dengan menukar ID | Harus ditolak, bukan hanya "ID sesuai sesi" |
| Atribut dan properti | Pengguna mencoba mengubah field yang tak boleh (mis. peran sendiri, status) | Diabaikan atau ditolak |
| Tenant | Pengguna tenant X mengakses sumber daya tenant Y | Ditolak |
| Deny by default | Endpoint baru tanpa aturan akses eksplisit | Ditolak |

OWASP API Security Top 10 (edisi 2023) memberi rujukan: BOLA (API1) adalah penukaran ID objek di jalur, query, header, atau badan untuk mengakses data orang lain, dan pencegahannya mencakup pemeriksaan per objek serta **tes logika otorisasi**; BFLA (API5) adalah pengguna biasa mencapai fungsi admin, antara lain lewat pergantian metode HTTP atau penebakan jalur. Anggap kedua jenis ini sebagai matriks tes tetap.

Matriks akses (dijadikan tes parametrik):
| Peran \ Fungsi | Lihat milik sendiri | Lihat milik orang lain | Ubah | Fungsi admin |
|---|---|---|---|---|
| Anonim | Tolak | Tolak | Tolak | Tolak |
| Pengguna A | Izin | Tolak | Izin (milik sendiri) | Tolak |
| Pengguna B | Izin | Tolak (milik A) | Izin (milik sendiri) | Tolak |
| Operator | Sesuai kebijakan | Sesuai kebijakan | Sesuai kebijakan | Tolak |
| Admin | Izin | Izin | Izin | Izin |

Contoh tes (Python, ilustratif; klien uji dari fixture):
```python
@pytest.mark.parametrize("metode,jalur", [("GET", "/v1/rekening/{id}"), ("DELETE", "/v1/rekening/{id}")])
def test_pengguna_a_tidak_bisa_akses_objek_pengguna_b(klien_a, rekening_b, metode, jalur):
    r = klien_a.request(metode, jalur.format(id=rekening_b.id))
    assert r.status_code in (403, 404)       # kebijakan tim: samakan satu pilihan
    assert rekening_b.id not in r.text       # tidak membocorkan data
```
Pastikan data uji sintetis tanpa PII (RULES H11) dan token uji dibangkitkan oleh fixture, tidak ditulis di repositori.

### Uji idempotensi dan ulang permintaan
Metode idempoten menurut RFC 9110: PUT, DELETE, dan metode aman (GET, HEAD, OPTIONS, TRACE); klien boleh mengirim ulang permintaan idempoten bila koneksi putus sebelum respons terbaca. Permintaan tidak idempoten (mis. POST) tidak boleh diulang otomatis kecuali diketahui efektif idempoten. Untuk membuat POST dan PATCH aman diulang, banyak API memakai kunci idempotensi dari klien. Ada Internet-Draft IETF untuk header `Idempotency-Key` (statusnya draf per akses 2026-11-03, bukan standar).
| Kasus | Uji | Harapan |
|---|---|---|
| Ulang dengan kunci sama dan badan sama | Kirim dua kali | Hasil sama, efek hanya sekali (satu transaksi, satu mutasi saldo) |
| Kunci sama dengan badan berbeda | Kirim dengan payload lain | Ditolak (draf menyarankan 422) |
| Ulang saat yang pertama masih berjalan | Kirim bersamaan | Tidak ada efek ganda (draf menyarankan 409 untuk yang kedua) |
| Ulang setelah timeout klien | Server sempat berhasil | Klien dapat hasil asli, tanpa duplikasi |
| Kedaluwarsa kunci | Ulang setelah masa berlaku | Sesuai kebijakan terdokumentasi |
| Konkurensi | Banyak permintaan sama bersamaan | Tepat satu efek; uji dengan beban kecil paralel |
| Idempotensi PUT dan DELETE | Kirim berulang | Keadaan akhir sama |
| Ulang pesan asinkron | Konsumer menerima pesan sama dua kali | Efek sekali ([[Backend - kapan sinkron kapan asinkron kapan masuk antrean]]) |

Detail khusus transaksi uang (ledger, saldo, rekonsiliasi) ada di [[Test automation - pengujian otomatis untuk sistem keuangan dan pembayaran]].

### Timeout, kode galat, dan ketahanan
| Skenario | Cara menguji | Harapan |
|---|---|---|
| Dependensi lambat | Stub dengan latensi buatan | Klien memutus di batas waktu, bukan menunggu selamanya |
| Dependensi mati atau menolak koneksi | Stub galat koneksi | Degradasi terkendali, galat ke klien yang jelas |
| Respons rusak atau tak lengkap dari dependensi | Stub mengirim badan cacat | Tidak crash, tidak menyimpan data separuh |
| Retry | Dependensi gagal sementara lalu pulih | Retry terbatas dengan jeda, tanpa badai retry |
| Circuit breaker atau batas laju | Banjir panggilan gagal | Pemutus aktif dan pulih |
| Kode galat per sebab | Tiap jalur gagal | Kode dan pesan sesuai kontrak; tidak membocorkan detail internal |
Aspek ketahanan lain di [[Backend - konkurensi resiliensi dan transaksi]] dan [[Test automation - uji non-fungsional otomatis selain performa]].

### Service virtualization dan mock server
| Alat atau pendekatan | Fungsi | Catatan |
|---|---|---|
| WireMock | Stub HTTP dan pencocokan permintaan; dapat menyimulasikan galat dan latensi; berjalan sebagai proses mandiri, di JVM, atau di container Docker | Stub bisa basi; imbangi dengan tes kontrak |
| Prism (Stoplight) | `prism mock` membangun server tiruan dari dokumen OpenAPI; `prism proxy` meneruskan lalu membandingkan dengan skema | Mock dari skema bagus untuk pengembangan paralel; bukan bukti perilaku penyedia |
| Fake buatan sendiri | Implementasi ringan layanan luar | Untuk perilaku stateful; uji kontraknya |
| Sandbox pihak ketiga | Lingkungan uji resmi penyedia | Tak stabil dan lambat; hindari di CI rutin |

Aturan:
1. Mock server dibuat dari **kontrak** (skema atau pact), agar tidak menyimpang dari kenyataan.
2. Sediakan mode galat dan latensi untuk menguji jalur gagal, bukan hanya jalur bahagia.
3. Jangan menjadikan layanan luar produksi sebagai dependensi tes otomatis.
4. Tinjau stub secara berkala terhadap kontrak terbaru.

### Versi API dan kompatibilitas mundur
| Perubahan | Biasanya kompatibel mundur? | Tes |
|---|---|---|
| Menambah field opsional di respons | Ya (klien harus mengabaikan field tak dikenal) | Klien lama masih lolos kontrak |
| Menambah endpoint | Ya | Tidak ada regresi |
| Menghapus atau mengganti nama field | Tidak | Kontrak konsumen gagal |
| Mengubah tipe field atau semantiknya | Tidak | Skema dan kontrak gagal |
| Menjadikan field opsional sebagai wajib di permintaan | Tidak | Kontrak konsumen gagal |
| Menambah nilai pada enumerasi | Bisa merusak klien yang ketat | Uji klien dengan nilai tak dikenal |
| Mengubah kode galat atau urutan sifat | Bisa merusak | Kontrak galat |
Praktik: bandingkan skema versi baru dengan versi sebelumnya secara otomatis di CI; jalankan verifikasi kontrak semua konsumen aktif; pertahankan versi lama selama masa transisi dan uji keduanya. Kebijakan versi dan deprecation ada di [[Sistem analis - kontrak API contract-first]].

### Data uji
- Data sintetis dengan seed tetap; tidak ada PII atau nilai milik nasabah (RULES H11).
- Tiap tes menyiapkan data lewat API atau pabrik uji dan membersihkannya; hindari ketergantungan antar tes dan data bersama.
- Pengguna dan token uji per peran dibangkitkan di fixture, tidak ditulis di berkas.
- Waktu dan acak disuntik (lihat [[Test automation - uji unit komponen dan integrasi]]); lingkungan dan seed di [[Test automation - data uji dan lingkungan]].
- Bila memakai salinan produksi, anonimkan terlebih dulu dan batasi akses sama ketatnya.

### Anti-pattern
| Anti-pattern | Dampak | Perbaikan |
|---|---|---|
| Hanya memeriksa status 200 | Bug di badan atau efek tidak tertangkap | Periksa badan dan efek |
| Satu token admin untuk semua tes | Celah otorisasi tak terlihat | Token per peran |
| Skema ditulis sekali lalu dibiarkan | Kontrak palsu | Skema bagian PR dan divalidasi di CI |
| Mock tanpa kontrak | Lolos di tes, gagal di integrasi | Kontrak atau skema sebagai sumber |
| Tes bergantung layanan bersama yang hidup | Flaky | Fake atau container |
| Mengabaikan uji ulang permintaan | Duplikasi uang | Tes idempotensi wajib untuk jalur uang |
| Menguji hanya jalur bahagia | Celah keamanan dan ketahanan | Matriks negatif dan peran |
| Kontrak merambat menjadi tes fungsional | Lambat dan rapuh | Kontrak hanya untuk antarmuka |

### Kapan jangan
Jangan menulis tes kontrak untuk API yang hanya dipakai satu modul dalam proses yang sama; jangan memakai mock skema sebagai pengganti uji integrasi penyedia; jangan mengotomatiskan uji terhadap API pihak ketiga produksi; jangan menunda uji otorisasi karena "nanti dicek penguji keamanan".

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| Pact: contract testing berpusat pada konsumen; kontrak dihasilkan dari tes konsumen; hanya bagian yang dipakai konsumen yang diuji | cocok | https://docs.pact.io/ |
| Fowler: CDC test, konsumen menulis dan menerbitkan, penyedia menjalankan terus-menerus; Pact sebagai alat | cocok | https://martinfowler.com/articles/practical-test-pyramid.html |
| Pact Broker `can-i-deploy` memeriksa Matrix hasil verifikasi terhadap versi di lingkungan target | cocok | https://docs.pact.io/pact_broker/can_i_deploy |
| Kontrak lawan tes skema (kontrak dihasilkan dari kode, kedua sisi disepakati) | cocok sebagian: sumber adalah blog vendor Pactflow, dipakai hanya sebagai petunjuk | https://pactflow.io/blog/what-is-contract-testing/ |
| OpenAPI sebagai format deskripsi HTTP API; objek Schema mengikuti JSON Schema draf 2020-12 | cocok (tanpa klaim nomor versi OpenAPI) | https://spec.openapis.org/oas/latest.html |
| Schemathesis membangkitkan tes property-based dari skema OpenAPI atau GraphQL; memeriksa error server, pelanggaran skema, celah validasi; ekspor JUnit XML | cocok | https://schemathesis.readthedocs.io/en/stable/ |
| WireMock: stubbing, pencocokan permintaan, simulasi galat dan latensi, berjalan mandiri atau Docker | cocok | https://wiremock.org/docs/ |
| Prism: `prism mock` dan `prism proxy`, dari OpenAPI | cocok | https://github.com/stoplightio/prism |
| Metode idempoten RFC 9110 (PUT, DELETE, metode aman); klien boleh mengirim ulang permintaan idempoten; POST tidak otomatis diulang | cocok | https://www.rfc-editor.org/rfc/rfc9110.html (bagian 9.2.2) |
| Daftar kode status HTTP spesifik (400, 401, 403, 404, 409, 422, 429, 5xx) | praktik umum, bukan klaim sumber (tidak dicek satu per satu pada RFC) | rekomendasi penulis |
| Idempotency-Key: Internet-Draft IETF (bukan RFC), 422 untuk kunci dipakai ulang dengan badan lain, 409 untuk permintaan awal masih berjalan | cocok (status draf per akses 2026-11-03) | https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header/ |
| OWASP API1:2023 BOLA: penukaran ID objek, pencegahan termasuk pemeriksaan per objek dan tes otorisasi | cocok | https://api-security.owasp.org/editions/2023/en/0xa1-broken-object-level-authorization |
| OWASP API5:2023 BFLA: pergantian metode HTTP atau penebakan jalur untuk fungsi admin; deny by default | cocok | https://api-security.owasp.org/editions/2023/en/0xa5-broken-function-level-authorization |
| gRPC: tidak ada deadline bawaan, `DEADLINE_EXCEEDED`, server perlu menghentikan kerja, propagasi deadline | cocok | https://grpc.io/docs/guides/deadlines/ |
| gRPC: pembedaan kode status (INVALID_ARGUMENT lawan FAILED_PRECONDITION; UNAUTHENTICATED lawan PERMISSION_DENIED; UNAVAILABLE retry; ABORTED), kode yang hanya dihasilkan aplikasi | cocok | https://grpc.io/docs/guides/status-codes/ |
| Kompatibilitas proto (jangan pakai ulang nomor bidang), tabel kompatibilitas mundur, matriks akses, format galat | praktik umum, bukan klaim sumber | rekomendasi penulis |
