---
node_id: met-testauto-unit-komponen-integrasi
node_para: resource
title: Uji unit, komponen, dan integrasi - test double, cakupan, mutation, determinisme
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-03
summary: Otomasi uji unit, komponen, dan integrasi: batas unit, test double, builder data, uji perilaku, dependensi nyata di container, cakupan, mutation dan property-based testing, determinisme, kecepatan.
part_of: [Otomasi pengujian dan performance testing]
relates: [Strategi pengujian - piramida dan teknik desain tes, Skenario uji - normal anomaly dan abnormal flow, Programmer ahli - standar kode lintas bahasa, Backend - standar kode ahli layering dan API, Backend - konkurensi resiliensi dan transaksi, Test automation - strategi piramida dan ROI otomasi, Test automation - uji API dan kontrak, Test automation - data uji dan lingkungan, Test automation - CI pipeline paralelisasi retry dan pengelolaan uji flaky, Frontend - strategi tes UI]
---
## Inti
- **Unit** adalah yang tim sepakati; cepat, menguji perilaku, bukan detail implementasi.
- **Uji perilaku yang terlihat dari luar**, bukan urutan panggilan; tes yang patah tiap refactor terlalu terikat.
- **Test double di batas sistem** (jaringan, DB, waktu, acak, pihak ketiga); bedakan dummy, stub, spy, mock, fake.
- **Dependensi nyata di container lebih jujur daripada mock DB**; fake bila tak bisa dijalankan lokal.
- **Cakupan menemukan kode tak tersentuh, bukan mutu tes**; mutation testing menguji apakah asersi bisa gagal.
- **Determinisme dulu**: waktu, acak, urutan dikendalikan injeksi; tes flaky adalah bug ([[Test automation - CI pipeline paralelisasi retry dan pengelolaan uji flaky]]).
- Kebijakan: [[Strategi pengujian - piramida dan teknik desain tes]], [[Test automation - strategi piramida dan ROI otomasi]]; skenario: [[Skenario uji - normal anomaly dan abnormal flow]].

## Detail
### Batas unit dan gaya uji
| Gaya | Arti | Pakai bila |
|---|---|---|
| Solitary | Kolaborator diganti test double, sehingga kegagalan hanya dari unit itu | Kolaborator lambat, nondeterministik, atau punya efek luar |
| Sociable | Kolaborator nyata dipakai | Kolaborator cepat, murni, dan stabil; lebih tahan refactor |

Fowler menyebut kedua gaya sah; pilih yang memberi keyakinan lebih. Praktik aman: gunakan kolaborator nyata bila cepat dan murni, ganti dengan double yang melintasi batas I/O.

### Test double
| Jenis | Fungsi | Contoh fintech | Hati-hati |
|---|---|---|---|
| Dummy | Pengisi parameter, tidak dipakai | Objek konteks kosong untuk konstruktor | Bila dipakai, berarti bukan dummy |
| Stub | Mengembalikan jawaban tertentu | Kurs valas tetap, status akun aktif | Jangan menambah logika di stub |
| Spy | Stub yang juga mencatat pemanggilan | Menghitung berapa notifikasi dikirim | Asersi jumlah panggilan = keterikatan implementasi |
| Mock | Berisi ekspektasi panggilan dan menggagalkan bila tak sesuai | Memastikan "kirim pesan" dipanggil sekali untuk efek yang memang kontrak | Mock berlebih menghasilkan tes implementasi |
| Fake | Implementasi bekerja dengan jalan pintas | Repositori dalam memori, antrean dalam memori | Perilakunya bisa menyimpang dari yang asli; uji juga dengan versi nyata di level integrasi |

Catatan istilah: pustaka dan dokumentasi tidak selalu konsisten memakai kata ini. Dokumentasi .NET Microsoft sendiri mencatat bahwa pemakaiannya berbeda dari literatur xUnit klasik. Sepakati kosakata dalam tim dan konsisten.

Kapan memakai apa:
| Situasi | Pilihan |
|---|---|
| Butuh data atau jawaban tertentu dari dependensi | Stub |
| Efek keluar yang memang bagian kontrak (kirim notifikasi, publikasi event) | Spy atau mock secukupnya |
| Dependensi stateful (penyimpanan) | Fake dalam memori, plus uji kontrak fake terhadap yang asli |
| Pihak ketiga tak terkendali | Stub atau fake di batas, uji kontrak terpisah ([[Test automation - uji API dan kontrak]]) |
| Dependensi cepat dan murni | Pakai yang nyata |

### Builder dan data uji
- Gunakan **builder** atau fungsi pabrik dengan nilai default valid; tes hanya menimpa field yang relevan dengan perilakunya.
- Data input paling sederhana yang cukup untuk perilaku itu; hindari properti tak relevan.
- Nilai uang pakai satuan terkecil bilangan bulat atau tipe desimal, bukan floating point; sertakan mata uang.
- Data sintetis tanpa PII (RULES H11); detail data dan seed ada di [[Test automation - data uji dan lingkungan]].
- Hindari angka ajaib: beri nama konstanta pada nilai batas.

Contoh builder (Python, ilustratif):
```python
def buat_transfer(**timpa):
    dasar = dict(nominal=100_000, mata_uang="IDR", rekening_asal="A-TEST-1", rekening_tujuan="A-TEST-2")
    return Transfer(**{**dasar, **timpa})

def test_transfer_di_atas_limit_ditolak():
    transfer = buat_transfer(nominal=LIMIT_HARIAN + 1)
    hasil = validasi(transfer, terpakai_hari_ini=0)
    assert hasil.ditolak and hasil.alasan == "LIMIT_HARIAN"
```

### Uji perilaku lawan implementasi
| Tes sehat | Tes rapuh |
|---|---|
| Memanggil API publik, memeriksa hasil dan efek bermakna | Memeriksa urutan panggilan internal |
| Nama menyatakan kondisi dan hasil | Nama `test1` atau meniru nama metode |
| Satu perilaku, satu alasan gagal | Banyak asersi tak terkait |
| Tidak menguji metode privat langsung; lewat metode publik | Membuka akses privat demi tes |
| Tidak mengunci struktur internal (nama kelas pembantu) | Patah saat refactor murni |

Aturan uji: **refactor murni tidak boleh mematahkan tes.** Bila patah, tes terlalu terikat implementasi.

### Contoh idiomatis lintas bahasa
| Bahasa | Pustaka umum | Idiom ringkas |
|---|---|---|
| Python | pytest | Fixture dengan cakupan dan teardown lewat `yield`; parametrisasi |
| Java | JUnit (Jupiter) | Tes parametrik dan `@Nested`; `Clock` disuntik |
| Go | paket `testing` | Tes tabel dengan subtes `t.Run`; `t.Cleanup` dan `t.TempDir` |
| JavaScript atau TypeScript | Jest (atau pelari serupa) | `test` dan `expect`; mock function untuk batas |
| .NET | xUnit | `[Fact]` dan `[Theory]` dengan `[InlineData]`; hindari logika di dalam tes |

Contoh Go (tes tabel):
```go
func TestBiayaAdmin(t *testing.T) {
    kasus := []struct {
        nama     string
        nominal  int64
        harapan  int64
    }{
        {"nol", 0, 0},
        {"batas bawah", 1, 2500},
        {"batas atas", 1_000_000, 2500},
    }
    for _, k := range kasus {
        t.Run(k.nama, func(t *testing.T) {
            if got := BiayaAdmin(k.nominal); got != k.harapan {
                t.Fatalf("got %d want %d", got, k.harapan)
            }
        })
    }
}
```

Contoh .NET (hindari perulangan dalam tes):
```csharp
[Theory]
[InlineData(0, 0)]
[InlineData(1, 2500)]
public void BiayaAdmin_Nominal_MengembalikanBiayaTetap(long nominal, long harapan)
{
    Assert.Equal(harapan, Biaya.Admin(nominal));
}
```

Fixture pytest dengan teardown:
```python
@pytest.fixture
def repo():
    r = RepoDalamMemori()
    yield r
    r.bersihkan()
```

### Determinisme: waktu, acak, urutan
| Sumber nondeterminisme | Pengendalian |
|---|---|
| Waktu | Suntikkan sumber waktu (mis. `Clock` di Java dengan `Clock.fixed`, atau antarmuka penyedia waktu); jangan memanggil jam sistem langsung di logika |
| Acak | Suntikkan generator dengan seed tetap; cetak seed saat gagal agar dapat diulang |
| Urutan tes | Tiap tes mandiri; jalankan acak urutan secara berkala untuk menangkap kebergantungan tersembunyi |
| Urutan elemen (peta, himpunan) | Jangan mengandalkan urutan yang tidak dijamin; urutkan sebelum membandingkan |
| Zona waktu dan locale | Tetapkan eksplisit; uji lintas zona untuk logika tanggal |
| Konkurensi | Hindari `sleep`; tunggu kondisi dengan batas waktu; uji bagian kritis dengan skenario terkendali |
| Jaringan | Tak ada di tes unit; di integrasi pakai container atau fake lokal |

Contoh Java:
```java
Clock tetap = Clock.fixed(Instant.parse("2030-01-15T10:00:00Z"), ZoneOffset.UTC);
var layanan = new LayananJatuhTempo(tetap);
```

### Uji integrasi dengan dependensi nyata
| Pendekatan | Kelebihan | Kekurangan | Pakai bila |
|---|---|---|---|
| Container sekali pakai (mis. Testcontainers, yang memulai layanan nyata dalam container Docker untuk tes) | Perilaku sama dengan produksi (DB, antrean) | Memulai container Docker; lebih lambat dari fake | Query, migrasi, transaksi, antrean |
| Fake atau in-memory | Cepat | Bisa menyimpang dari yang asli (dialek SQL, kunci, isolasi transaksi) | Logika dasar; imbangi dengan sedikit tes dengan yang nyata |
| Layanan bersama di lingkungan uji | Nyata | Data saling menimpa, tidak deterministik | Hindari untuk tes otomatis rutin |
| Stub server HTTP (mis. WireMock) untuk layanan luar | Bisa menyimulasikan galat dan latensi | Stub bisa basi dari kontrak asli | Pihak ketiga; imbangi dengan tes kontrak |

Aturan integrasi:
1. Uji **satu batas pada satu waktu** (satu DB, satu layanan luar), bukan seluruh sistem.
2. Migrasi skema dijalankan di tes terhadap DB sungguhan versi yang sama dengan produksi.
3. Tiap tes membuat dan membersihkan datanya (transaksi yang di-rollback, skema sementara, atau kontainer baru).
4. Pisahkan dari tes unit (proyek, penanda, atau tahap CI terpisah) agar umpan balik unit tetap cepat.
5. Konfigurasi koneksi dari variabel lingkungan; tanpa kredensial di repositori (RULES H11).
6. Uji juga jalur gagal: timeout, konflik unik, deadlock, koneksi putus (kaitan ke [[Backend - konkurensi resiliensi dan transaksi]]).

### Cakupan: apa yang diukur dan jebakan
JaCoCo (pustaka cakupan Java) menyebut beberapa ukuran yang berbeda: instruksi, cabang, baris, kompleksitas siklomatik, metode, dan kelas. Cabang menghitung jalur benar atau salah dari `if` dan `switch`; baris dianggap tercakup bila setidaknya satu instruksinya jalan.
| Ukuran | Berguna untuk | Jebakan |
|---|---|---|
| Baris | Menemukan kode tak tersentuh | Satu baris bisa memuat beberapa cabang |
| Cabang | Memastikan kedua sisi kondisi dijalankan | Tak menjamin asersi memeriksa hasil |
| Cakupan diff (kode yang berubah) | Gerbang PR yang realistis | Bisa digaming dengan tes tanpa asersi |
| Cakupan skenario atau risiko | Menutup kebutuhan | Butuh analisis manual |

Fowler: cakupan berguna menunjukkan kode yang tak disentuh tes, tetapi buruk sebagai ukuran mutu dan berbahaya bila menjadi target. Cakupan sangat rendah adalah tanda bahaya; cakupan tinggi tak membuktikan apa-apa. Dokumentasi .NET Microsoft juga menyatakan angka cakupan tidak menentukan kualitas kode. Praktik: pantau tren, tetapkan batas rendah pada modul kritis, dan lengkapi dengan mutation testing.

### Mutation testing
- Alat membuat **mutan** (perubahan kecil pada kode, mis. membalik pembanding) lalu menjalankan tes. Mutan **terbunuh** bila ada tes yang gagal; mutan **selamat** menunjukkan celah asersi. Persentase terbunuh menjadi ukuran efektivitas tes.
- Alat umum: PIT (JVM) dan Stryker (JavaScript atau TypeScript, C#, Scala).
- Mahal: pakai pada modul kritis (hitung biaya, limit, aturan bunga) atau secara inkremental pada perubahan; jangan di setiap commit untuk seluruh basis kode.
- Mutan selamat tak selalu berarti tes buruk (mutan setara); tinjau, jangan kejar 100 persen.

### Property-based testing (ringkas)
Alih-alih contoh tetap, tulis **properti** yang selalu benar, dan pustaka membangkitkan banyak input. Hypothesis (Python) memakai *strategy* untuk menjelaskan rentang input, mengecilkan input gagal menjadi contoh yang lebih sederhana, dan menyimpan input gagal dalam basis lokal agar diulang di eksekusi berikutnya. fast-check menyediakan pendekatan properti untuk JavaScript dan TypeScript dan berjalan di dalam pelari tes seperti Jest, Mocha, dan Vitest. Go punya dukungan fuzzing bawaan lewat fungsi `FuzzXxx`.
| Properti contoh | Bidang |
|---|---|
| Penjumlahan dua bagian = total (tidak ada uang hilang saat dibagi) | Pembagian biaya, alokasi pembayaran |
| Membalik lalu membalik lagi menghasilkan input asal | Serialisasi, parser, enkripsi (via pustaka) |
| Hasil selalu dalam rentang valid | Perhitungan bunga, limit |
| Urutan operasi independen tidak mengubah hasil akhir | Pemrosesan batch |

Pakai di logika murni dengan aturan invarian yang jelas; jangan menggantikan tes contoh yang menerangkan perilaku bisnis.

### Kecepatan
| Target | Praktik |
|---|---|
| Suite unit selesai dalam detik sampai beberapa menit | Tanpa I/O; paralelisasi per proses; hindari setup besar bersama |
| Umpan balik lokal dalam hitungan detik | Jalankan subset terkait (berdasarkan perubahan) |
| Tes integrasi dalam tahap terpisah | Container dipakai ulang per suite (tetap terisolasi per tes lewat transaksi atau skema) |
| Pantau tes paling lambat | Tinjau 10 terlambat tiap sprint |
| Tak ada `sleep` tetap | Penantian bersyarat dengan batas waktu |

### Anti-pattern
| Anti-pattern | Dampak | Perbaikan |
|---|---|---|
| Mock di mana-mana, termasuk logika sendiri | Tes mengunci implementasi | Mock hanya batas; pakai kolaborator nyata yang murni |
| Tes tanpa asersi bermakna demi cakupan | Angka bagus, perlindungan kosong | Mutation testing dan peninjauan asersi |
| Logika (`if`, perulangan) di dalam tes | Bug di tes | Pecah tes atau gunakan tes parametrik |
| Setup global bersama yang menyimpan state | Tes saling bergantung | Pabrik data per tes |
| Memanggil jam sistem atau acak langsung | Flaky | Injeksi |
| DB in-memory berbeda dialek dari produksi | Lolos di tes, gagal di produksi | Container dengan mesin yang sama |
| Menguji framework, bukan perilaku sendiri | Pemborosan | Fokus ke aturan bisnis |

### Kapan jangan
Jangan menguji kode generik atau getter dan setter sepele; jangan mengejar 100 persen cakupan tanpa risiko; jangan menulis tes integrasi untuk logika yang bisa diuji sebagai unit; jangan menjalankan mutation testing seluruh basis kode di tiap commit.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| Lima jenis test double (dummy, fake, stub, spy, mock) beserta definisinya | cocok | https://martinfowler.com/bliki/TestDouble.html dan https://martinfowler.com/articles/mocksArentStubs.html |
| Solitary versus sociable; unit didefinisikan oleh tim; unit tests cepat | cocok | https://martinfowler.com/bliki/UnitTest.html |
| Terminologi fake, stub, mock dipakai tidak konsisten; praktik terbaik: AAA, tanpa logika di tes, penamaan, seam untuk waktu | cocok | https://learn.microsoft.com/en-us/dotnet/core/testing/unit-testing-best-practices |
| Testcontainers memulai layanan nyata (DB, antrean) dalam container Docker untuk tes | cocok | https://testcontainers.com/guides/getting-started-with-testcontainers-for-java/ |
| Pembeda ukuran cakupan JaCoCo (instruksi, cabang, baris, kompleksitas, metode, kelas) | cocok | https://www.jacoco.org/jacoco/trunk/doc/counters.html |
| Cakupan: berguna menemukan kode tak tersentuh, buruk sebagai target mutu | cocok | https://martinfowler.com/bliki/TestCoverage.html |
| Mutation testing: mutan terbunuh atau selamat; PIT untuk JVM | cocok | https://pitest.org/ |
| Stryker mendukung JavaScript atau TypeScript, C#, Scala | cocok | https://stryker-mutator.io/docs/ |
| Hypothesis: strategy, basis contoh gagal yang diulang, pengecilan contoh gagal | cocok | https://hypothesis.readthedocs.io/en/latest/ dan https://hypothesis.readthedocs.io/en/latest/tutorial/replaying-failures.html |
| fast-check untuk JavaScript atau TypeScript, berjalan di dalam Jest, Mocha, Vitest | cocok | https://fast-check.dev/ |
| Go: tes `TestXxx` di `_test.go`, subtes `t.Run`, `t.Cleanup`, `t.TempDir`, fuzzing bawaan | cocok | https://pkg.go.dev/testing |
| pytest fixture: cakupan, teardown lewat `yield`, parametrisasi | cocok | https://docs.pytest.org/en/stable/how-to/fixtures.html |
| JUnit memiliki Platform, Jupiter, Vintage; ada tes parametrik dan nested | cocok (tanpa klaim versi) | https://docs.junit.org/current/user-guide/ |
| `java.time.Clock` disuntik; `Clock.fixed` dan `Clock.offset` untuk tes | cocok | https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/time/Clock.html |
| Jest adalah kerangka tes JavaScript dengan `test` dan `expect` | cocok | https://jestjs.io/docs/getting-started |
| WireMock dapat menyimulasikan galat dan latensi | cocok (disebut tanpa rincian jenis galat) | https://wiremock.org/docs/ |
| Aturan integrasi, batas, anti-pattern, target kecepatan | praktik umum, bukan klaim sumber | rekomendasi penulis |
