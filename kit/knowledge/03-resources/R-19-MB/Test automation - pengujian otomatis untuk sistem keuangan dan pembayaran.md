---
node_id: met-testauto-uji-domain-keuangan
node_para: resource
title: Test automation - pengujian otomatis untuk sistem keuangan dan pembayaran
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-03
summary: Uji otomatis domain uang: invarian ledger, property-based testing, idempotensi, status tak pasti, rekonsiliasi sintetis, cut-off dan zona waktu, pembulatan, limit, corporate action, bukti audit, regresi regulasi.
part_of: [Otomasi pengujian dan performance testing]
relates: [Otomasi pengujian dan performance testing, Test automation - strategi piramida dan ROI otomasi, Test automation - uji unit komponen dan integrasi, Test automation - uji API dan kontrak, Test automation - data uji dan lingkungan, Test automation - CI pipeline paralelisasi retry dan pengelolaan uji flaky, Test automation - uji non-fungsional otomatis selain performa, Test automation - uji performa dan beban, Payment dan ledger engineering, Payment - operasi pemantauan insiden uang DR dan pengujian, Payment - desain ledger double-entry append-only, Payment - idempotensi dan konsistensi untuk uang, Payment - rekonsiliasi tiga arah dan penyelesaian (settlement), Payment - kontrol fraud risiko dan limit transaksi, Payment - integrasi dengan infrastruktur dan standar pembayaran Indonesia, Pasar modal, Pasar modal - Valuasi efek haircut dan LTV untuk produk jaminan, Pasar modal - Saham dan corporate action, Pasar modal - kliring dan penyelesaian transaksi, Regulasi Bank Indonesia untuk PJP, IT audit, IT compliance, Audit TI - bukti prosedur sampling dan kertas kerja, Skenario uji - normal anomaly dan abnormal flow, Risk-based testing untuk QA Lead, QA Lead dan manajemen pengujian]
---
## Inti
- **Uji sistem uang mengarah ke invarian, bukan contoh**: debit sama kredit, saldo sama jumlah entri, dana tak hilang, untuk semua urutan.
- **Property-based testing cocok untuk logika uang** (alokasi, pembulatan, idempotensi); contoh gagal jadi uji regresi.
- **Periksa keadaan akhir, bukan kode respons**: ledger, status, dan sisi mitra. Respons 200 dengan ledger salah tetap bug.
- **Uji paling bernilai adalah yang tidak nyaman**: pesan ulang, timeout, callback ganda, jam berganti hari, berkas kotor.
- **Uang tidak pernah float**: bilangan bulat satuan terkecil atau desimal eksak, pembulatan eksplisit.
- **Aturan bergantung tanggal** diuji dengan jam terkendali dan parameter berversi.
- **Hasil uji adalah bukti audit**: terlacak (siapa, kapan, versi), tanpa PII, dapat diulang.

## Detail
### Peta: apa diuji di lapisan mana
| Hal yang dibuktikan | Lapisan terbaik | Catatan |
|---|---|---|
| Aritmetika uang, alokasi, pembulatan | Unit dan properti ([[Test automation - uji unit komponen dan integrasi]]) | Cepat, banyak, tanpa DB |
| Invarian ledger | Properti pada logika, integrasi dengan DB sungguhan | Ledger sebagai sumber kebenaran ([[Payment - desain ledger double-entry append-only]]) |
| Idempotensi, konkurensi | Integrasi dengan DB sungguhan, paralel | Mock tidak bisa membuktikan locking atau unique constraint |
| Status tak pasti, timeout | Integrasi dengan simulator mitra yang dapat diprogram | Kontrak mitra diuji terpisah ([[Test automation - uji API dan kontrak]]) |
| Rekonsiliasi | Integrasi dengan berkas sintetis | Hasil break sebagai oracle |
| Cut-off, zona waktu | Unit dan integrasi dengan jam disuntik | Hindari `sleep` dan jam sistem ([[Test automation - CI pipeline paralelisasi retry dan pengelolaan uji flaky]]) |
| Alur bisnis utama | E2E sedikit saja ([[Test automation - strategi piramida dan ROI otomasi]]) | Aturan detail sudah dibuktikan di bawah |
| Beban dan lonjakan | [[Test automation - uji performa dan beban]] | Mitra disimulasikan |

Pemilihan skenario dari risiko: [[Risk-based testing untuk QA Lead]] dan [[Skenario uji - normal anomaly dan abnormal flow]]. Daftar uji sistem pembayaran dari sisi operasi (simulator mitra, uji timeout, DR) sudah ada di [[Payment - operasi pemantauan insiden uang DR dan pengujian]]; catatan ini menambahkan **cara mengotomasi dan mengorganisasinya** tanpa menyalin daftar itu.

### Invarian yang diuji
| Invarian | Bunyi uji | Titik periksa |
|---|---|---|
| Keseimbangan jurnal | Untuk setiap jurnal, jumlah debit sama dengan jumlah kredit pada mata uang yang sama | Setelah tiap operasi dan pada keseluruhan buku |
| Saldo konsisten | Saldo akun sama dengan jumlah entri akun itu | Setelah urutan operasi acak |
| Saldo tak negatif | Akun yang dilarang minus tidak pernah negatif, termasuk saat dua permintaan bersamaan | Paralel; satu ditolak |
| Konservasi dana | Total dana masuk sama dengan saldo ditambah dana keluar ditambah biaya ditambah dana dalam perjalanan | Per periode dan per skenario |
| Entri tidak berubah | Tidak ada update atau delete pada entri terposting; koreksi lewat entri pembalik | Uji terhadap API dan izin DB |
| Satu transaksi satu efek | Transaksi dengan status akhir sukses punya tepat satu jurnal; tidak ada jurnal tanpa transaksi yatim | Cek silang tabel transaksi dan ledger |
| Status monoton | Status akhir tidak bisa mundur atau berubah dua kali | Mesin status, callback ganda |
| Mata uang tidak tercampur | Satu jurnal tidak mencampur mata uang tanpa konversi eksplisit | Tipe uang yang membawa mata uang |

Invarian ditulis sekali sebagai fungsi pemeriksa dan dipanggil dari semua jenis uji (unit, properti, integrasi, dan pemeriksaan pasca-uji di lingkungan uji), supaya satu sumber kebenaran.

### Property-based testing untuk logika uang
Pustaka seperti Hypothesis (Python) dan fast-check (JavaScript dan TypeScript) menghasilkan input acak dalam rentang yang ditentukan, menjalankan uji pada ratusan kasus secara bawaan, dan fast-check memperkecil input gagal ke bentuk terkecil agar penyebab mudah dilihat. Hypothesis juga menyediakan **uji stateful**: mesin aturan yang menghasilkan *urutan operasi* lalu memeriksa invarian setelah tiap langkah, dan yang gagal dicetak sebagai urutan pemanggilan yang bisa diulang.

| Properti | Contoh |
|---|---|
| Alokasi | Membagi total ke N pihak: jumlah bagian sama dengan total, selisih antar bagian paling banyak satu satuan terkecil, tak ada bagian negatif |
| Urutan | Menerapkan sekumpulan transfer dalam urutan berbeda menghasilkan saldo akhir sama (bila memang tidak bergantung urutan) |
| Idempotensi | Menerapkan operasi yang sama dua kali dengan kunci sama menghasilkan keadaan sama dengan sekali |
| Round trip | Serialisasi lalu deserialisasi uang tidak mengubah nilai |
| Monotonik | Menambah jaminan tidak menaikkan rasio pinjaman terhadap nilai |
| Konservasi | Setelah urutan operasi acak, total dana sistem tetap |

```python
from hypothesis import given, strategies as st

def alokasi(total_minor: int, n: int) -> list[int]:
    dasar, sisa = divmod(total_minor, n)
    return [dasar + 1 if i < sisa else dasar for i in range(n)]

@given(total=st.integers(min_value=0, max_value=10**12),
       n=st.integers(min_value=1, max_value=50))
def test_alokasi_tepat_dan_adil(total, n):
    bagian = alokasi(total, n)
    assert sum(bagian) == total
    assert max(bagian) - min(bagian) <= 1
    assert all(b >= 0 for b in bagian)
```

```python
from hypothesis import strategies as st
from hypothesis.stateful import RuleBasedStateMachine, rule, invariant

class MesinLedger(RuleBasedStateMachine):
    def __init__(self):
        super().__init__()
        self.ledger = LedgerContoh(modal_awal=[10_000, 10_000, 10_000])  # sistem yang diuji

    @rule(a=st.integers(0, 2), b=st.integers(0, 2), jumlah=st.integers(1, 20_000))
    def transfer(self, a, b, jumlah):
        self.ledger.transfer(a, b, jumlah)      # boleh ditolak; tidak boleh merusak invarian

    @invariant()
    def total_dana_tetap(self):
        assert self.ledger.total_saldo() == 30_000

    @invariant()
    def saldo_tak_negatif(self):
        assert all(s >= 0 for s in self.ledger.semua_saldo())

TestMesinLedger = MesinLedger.TestCase
```

Aturan praktis:
1. Hasilkan **nilai batas dan nilai ganjil** (nol, satu satuan terkecil, nilai sangat besar, limit tepat) secara sengaja di samping acak murni.
2. **Contoh gagal diubah jadi uji regresi berbasis contoh** setelah diperbaiki; catat contoh atau urutannya (dan seed bila pustaka mendukung) supaya dapat diputar ulang.
3. Properti yang membutuhkan DB sungguhan jalan lebih lambat; batasi jumlah contoh di CI dan jalankan lebih banyak terjadwal.
4. Properti bukan pengganti uji contoh: contoh bernama menjelaskan niat bisnis, properti mencari yang tidak terpikirkan. Keduanya dipakai.
5. Jangan mengulang rumus produksi di uji sebagai oracle; pakai invarian, sifat aljabar, atau perhitungan independen (mis. spreadsheet).

### Uji idempotensi dan ulang pesan
Rancangan idempotensi dan konsistensi ada di [[Payment - idempotensi dan konsistensi untuk uang]]; berikut yang diotomasi.

| Uji | Cara | Dibuktikan |
|---|---|---|
| Kirim ulang berurutan | Permintaan sama dengan kunci sama dikirim N kali | Satu efek; respons ulang sama dengan respons awal |
| Kirim ulang bersamaan | Permintaan sama dikirim paralel dari banyak worker | Tidak ada efek ganda, tidak ada deadlock atau galat unik |
| Kunci sama, parameter beda | Nominal atau tujuan berbeda untuk kunci yang sama | Ditolak, bukan diproses sebagai baru |
| Kunci kedaluwarsa | Kirim setelah masa kunci habis | Perilaku sesuai kebijakan, tercatat |
| Pesan antrean ganda | Konsumer menerima pesan yang sama dua kali atau lebih | Efek sekali; pengakuan benar |
| Callback ganda, terlambat, tak berurutan | Simulator mengirim urutan sulit | Mesin status menolak transisi tidak sah; status akhir benar |
| Gagal di tengah | Matikan proses antara menyimpan kunci dan mengeksekusi | Setelah pulih, tidak ada setengah efek |

Periksa: jumlah entri ledger, status transaksi, dan keadaan di simulator mitra (berapa kali mitra menerima perintah).

### Uji status tak pasti dan timeout
| Titik injeksi | Skenario | Hasil diharapkan |
|---|---|---|
| Sebelum permintaan ke mitra terkirim | Gagal lokal | Status gagal pasti; tidak ada uang bergerak |
| Setelah terkirim, sebelum jawaban | Timeout | Status tak pasti; **tidak** dikirim ulang buta; dicek lewat inquiry |
| Mitra menjawab setelah kita menyerah | Jawaban terlambat | Status disinkronkan; tidak ada kredit ganda |
| Setelah jawaban, sebelum commit lokal | Proses mati | Pemulihan dari log atau antrean; ledger konsisten |
| Mitra menjawab sukses lalu callback gagal sukses | Kontradiksi | Aturan prioritas sumber kebenaran diuji |
| Inquiry juga timeout | Tidak ada kepastian | Tetap tak pasti, terhitung di metrik tertahan, jatuh ke rekonsiliasi |

Gunakan **simulator mitra yang dapat diprogram** (menunda, menjatuhkan, menggandakan, dan mengacak urutan respons) sehingga uji deterministik dan tanpa `sleep`; kedaluwarsa diuji dengan jam yang digeser, bukan menunggu. Kontrak dan pemetaan status mitra: [[Payment - integrasi dengan infrastruktur dan standar pembayaran Indonesia]].

### Uji rekonsiliasi dengan data penyelesaian sintetis
Metode rekonsiliasi: [[Payment - rekonsiliasi tiga arah dan penyelesaian (settlement)]]. Konteks penyelesaian efek: [[Pasar modal - kliring dan penyelesaian transaksi]].

| Kasus pada berkas sintetis | Hasil diharapkan |
|---|---|
| Cocok penuh | Tanpa break |
| Selisih jumlah (kecil dan besar) | Break terklasifikasi jumlah |
| Selisih status | Break status |
| Ada hanya di ledger atau hanya di mitra | Break sesuai arah |
| Baris ganda atau berkas ganda | Tidak diproses dua kali |
| Baris rusak, format berubah, kolom hilang | Ditolak atau dikarantina dengan pesan jelas, bukan diam |
| Transaksi sekitar cut-off | Masuk periode yang benar |
| Transaksi in-transit | Tidak dihitung sebagai selisih permanen |

Teknik:
- **Bangkitkan berkas dari transaksi sintetis** yang sudah diketahui, lalu sisipkan cacat tertentu; hasil break menjadi oracle yang pasti.
- **Metamorphic test**: menambah baris yang cocok tidak mengubah break yang ada; mengocok urutan baris tidak mengubah hasil.
- **Golden file berversi** untuk format mitra; perubahan format mitra memicu uji gagal terlihat.
- Berkas sintetis memakai penanda eksplisit, tanpa data nyata ([[Test automation - data uji dan lingkungan]]).

### Uji batas waktu: cut-off, hari libur, zona waktu
| Kasus | Yang diuji |
|---|---|
| Sebelum, tepat, dan sesudah cut-off | Masuk siklus hari itu atau berikutnya sesuai aturan; batas inklusif atau eksklusif dinyatakan eksplisit |
| Pergantian hari lokal lawan UTC | Tanggal bisnis dihitung dalam zona yang ditetapkan; penyimpanan konsisten |
| Tiga zona waktu Indonesia (WIB, WITA, WIT) | Pengguna di zona berbeda, satu aturan bisnis |
| Akhir pekan dan hari libur (termasuk libur berurutan dan cuti bersama) | Hari kerja berikutnya dihitung benar; kalender libur dibaca dari data berversi, bukan dari kode |
| Akhir bulan, akhir tahun, tahun kabisat | Penutupan buku dan periode |
| Mundur atau maju tanggal sistem | Jam disuntik; tidak ada ketergantungan pada jam mesin |
| Kedaluwarsa dan masa berlaku | Digeser dengan jam uji |

Kalender bursa dan hari bursa ada dalam konteks [[Pasar modal]]; kalender operasi pembayaran dibahas di [[Payment - operasi pemantauan insiden uang DR dan pengujian]]. Isi aturan resmi dibaca dari sumber yang ditunjuk, bukan ditulis dari ingatan.

### Uji pembulatan dan presisi uang
Binary floating point tidak dapat merepresentasikan banyak pecahan desimal secara eksak (mis. 0,1), sehingga perbandingan dan penjumlahan bisa menyimpang dan kesalahan menumpuk. Karena itu uang disimpan sebagai bilangan bulat satuan terkecil atau tipe desimal eksak. Tipe desimal pada Python menyediakan beberapa mode pembulatan dan konteks presisi yang bisa diatur; mode bawaannya membulatkan setengah ke angka genap, jadi **mode pembulatan produk dipilih eksplisit oleh kebijakan produk dan diuji**, bukan mengandalkan bawaan.

| Uji | Isi |
|---|---|
| Representasi | Tidak ada `float` di jalur uang; pemeriksaan statis atau uji tipe |
| Mode pembulatan | Kasus tepat di tengah (mis. ...5) pada tiap mode yang dipakai; hasil sesuai kebijakan |
| Urutan pembulatan | Membulatkan di tiap langkah versus di akhir memberi hasil berbeda; aturan produk ditulis dan diuji |
| Akumulasi | Menjumlahkan banyak kecil nilai tidak menyimpang; total sama dengan penjumlahan eksak |
| Alokasi sisa | Sisa satuan terkecil dibagikan sesuai aturan (lihat contoh properti) |
| Persentase dan biaya | Bunga, biaya, pajak, dan diskon dengan nilai batas |
| Konversi mata uang | Pembulatan dua arah, selisih konversi pergi-pulang diperlakukan sesuai kebijakan |
| Eksponen mata uang | Jumlah desimal per mata uang diambil dari tabel referensi (ISO 4217) dan keputusan produk, tidak diketik keras sebagai "dua" di mana-mana |
| Serialisasi | Uang di JSON dan antarmuka dikirim sebagai string atau bilangan bulat; parser yang memaksa angka jadi float diuji |
| Basis data | Tipe numerik presisi tetap; round trip simpan dan baca tak berubah |

### Uji limit dan aturan risiko
Aturan limit dan risiko: [[Payment - kontrol fraud risiko dan limit transaksi]].

| Uji | Isi |
|---|---|
| Nilai batas | Limit minus satu, tepat limit, plus satu satuan terkecil |
| Akumulasi | Limit harian atau bulanan lintas kanal dan lintas transaksi; reset jendela waktu pada pergantian periode |
| Konkurensi | Dua transaksi paralel yang masing-masing masih di bawah limit tetapi bersama melampaui |
| Hierarki | Limit per pengguna, per produk, dan per mitra; yang paling ketat berlaku sesuai aturan |
| Parameter berversi | Perubahan limit berlaku mulai tanggal efektif; transaksi sebelum dan sesudahnya diuji |
| Aturan risiko sebagai data | Tabel kasus keputusan (masukan, keputusan diharapkan) dijalankan sebagai uji; menambah aturan menambah baris |
| Penolakan bermakna | Kode dan pesan penolakan tepat, tanpa efek samping pada ledger |
| Kendali penonaktifan | Saklar hentikan pembayaran diuji bekerja ([[Payment - operasi pemantauan insiden uang DR dan pengujian]]) |

Menilai apakah aturan risiko menangkap penipuan sungguhan (false positive dan false negative) adalah analisis model dan data, bukan tugas uji regresi otomatis.

### Corporate action dan valuasi untuk produk efek
Konsep dan aturan ada di [[Pasar modal - Saham dan corporate action]] (corporate action) dan [[Pasar modal - Valuasi efek haircut dan LTV untuk produk jaminan]] (nilai agunan, haircut, LTV); keduanya masih berstatus draf dan belum terverifikasi, jadi **angka dan aturan resmi dibaca dari sumber yang ditunjuk, bukan dari catatan ini**. Dari sisi otomasi uji:

| Uji | Isi |
|---|---|
| Tabel kasus per jenis corporate action | Dividen, pemecahan, penggabungan, saham bonus, hak memesan efek: masukan (posisi, harga, tanggal) dan keluaran (posisi, harga acuan, agunan) dengan nilai hitungan tangan sebagai oracle |
| Tanggal kunci | Posisi sebelum dan sesudah tanggal-tanggal penentu (cum, ex, pencatatan); sistem memakai tanggal yang benar |
| Idempotensi penerapan | Menjalankan corporate action dua kali tidak menggandakan efek |
| Properti nilai | Pada aksi murni (mis. pemecahan tanpa pecahan) nilai total posisi tidak berubah selain efek pembulatan pecahan |
| Pecahan dan pembulatan | Sisa pecahan saham ditangani sesuai aturan, tercatat |
| Valuasi | Harga naik tidak menaikkan rasio pinjaman terhadap nilai; haircut berbeda per kategori; batas pemicu margin call diuji pada nilai batas |
| Data harga | Harga usang, tidak tersedia, atau efek disuspensi: perilaku sesuai kebijakan, bukan galat diam |
| Konsentrasi | Batas konsentrasi pada nilai batas |
| Jejak audit | Setiap penyesuaian meninggalkan catatan yang dapat ditelusuri |

Data harga dan corporate action untuk uji sintetis, bukan salinan data pasar berlisensi atau data nasabah ([[Test automation - data uji dan lingkungan]]).

### Bukti uji untuk audit dan kepatuhan
Auditor dan fungsi kepatuhan menilai bukti; metodenya ada di [[IT audit]], [[Audit TI - bukti prosedur sampling dan kertas kerja]], dan [[IT compliance]] (ketiganya belum terverifikasi). Yang perlu disiapkan dari sisi otomasi:

| Bukti | Isi |
|---|---|
| Keterlacakan | Kebutuhan atau kontrol terhubung ke uji, dan uji ke hasil |
| Identitas run | ID run, versi kode (hash commit), versi data parameter, lingkungan, waktu, pemicu |
| Hasil lengkap | Lulus, gagal, dilewati, dan flaky, bukan hanya ringkasan hijau |
| Perubahan uji | Siapa mengubah atau menghapus uji dan disetujui siapa; pemisahan antara penulis uji dan penyetuju rilis |
| Artefak tak berubah | Laporan diarsipkan dengan masa simpan sesuai kebijakan; terlindung dari pengubahan |
| Bebas PII dan secret | Data sintetis; log dibersihkan |
| Pengecualian | Uji yang dilewati atau dikarantina punya alasan, pemilik, dan tenggat |
| Populasi lengkap | Uji otomatis memberi hasil untuk seluruh kasus, bukan sampel; sampling berlaku bagi auditor |

Memenuhi kewajiban kepatuhan tertentu bukan hasil otomatis dari uji lulus; pemetaan ke kewajiban dilakukan fungsi kepatuhan.

### Regresi untuk perubahan regulasi (parameter berversi)
Isi kewajiban dibaca dari catatan regulasi, mulai dari peta [[Regulasi Bank Indonesia untuk PJP]] (terverifikasi 2026-10-30) dan anggotanya; catatan ini tidak mengutip pasal atau angka.

| Praktik | Isi |
|---|---|
| Parameter sebagai data berversi | Limit, tarif, jendela waktu, daftar kode ditaruh di data dengan tanggal efektif dan versi, bukan di kode |
| Uji tanggal efektif | Sebelum, tepat saat, dan sesudah tanggal efektif; versi lama dan baru memberi hasil benar pada tanggalnya |
| Uji pembaruan parameter | Perubahan berkas parameter memicu rangkaian regresi terkait secara otomatis |
| Set uji tetap | Kumpulan kasus emas per aturan dipertahankan lintas versi; perubahan harapan butuh persetujuan pemilik kepatuhan |
| Pemetaan | Aturan terkait ke uji lewat identifier, agar dampak perubahan terlihat |
| Dampak ke data lama | Transaksi lama diproses menurut aturan saat itu; uji pemrosesan ulang |
| Review | Perubahan parameter ditinjau pihak kepatuhan, bukan hanya developer |

### Matriks ringkas: skenario ke bukti
| Skenario | Lapisan | Bukti yang disimpan |
|---|---|---|
| Jurnal seimbang untuk urutan acak | Properti | Seed, contoh gagal, invarian diperiksa |
| Kirim ulang paralel | Integrasi | Jumlah entri ledger, jumlah panggilan simulator |
| Timeout setelah kirim | Integrasi dengan simulator | Status akhir, log inquiry |
| Berkas rekonsiliasi cacat | Integrasi | Daftar break diharapkan lawan aktual |
| Cut-off dan libur | Unit dan integrasi | Tanggal disuntik, versi kalender |
| Corporate action | Tabel kasus | Hitungan tangan, hasil sistem |
| Perubahan parameter | Regresi | Versi parameter, hasil sebelum dan sesudah |

### Anti-pattern
Uji hanya mengecek kode respons; uang bertipe float; oracle uji menyalin rumus produksi; uji paralel idempotensi dengan mock sehingga tidak menangkap race; `sleep` untuk menunggu timeout; tanggal dan hari libur di kode uji; retry untuk menghijaukan uji uang; data produksi dipakai sebagai data uji; parameter regulasi di dalam kode; uji dihapus saat aturan berubah tanpa persetujuan; bukti uji berupa tangkapan layar tanpa identitas run.

### Kapan jangan
- Belum ada uang nyata atau ledger: tetap pasang invarian dan uji idempotensi sedini mungkin, tapi tunda simulator mitra lengkap.
- Aturan bisnis belum stabil: tulis properti untuk invarian yang pasti (seimbang, konservasi), tunda tabel kasus rinci.
- Property-based testing pada kode yang sulit dibuat deterministik: perbaiki determinisme dulu ([[Test automation - CI pipeline paralelisasi retry dan pengelolaan uji flaky]]).
- Butuh keputusan kepatuhan atau tafsir regulasi: itu wewenang fungsi kepatuhan dan sumber resmi, bukan keluaran uji.

### Pembagian tanggung jawab
Catatan ini adalah rekayasa uji otomatis. Rancangan ledger, idempotensi, dan rekonsiliasi ada di [[Payment dan ledger engineering]] dan anggotanya; strategi dan risiko tes di [[QA Lead dan manajemen pengujian]]; metode audit dan kepatuhan di [[IT audit]] dan [[IT compliance]].

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| Hypothesis adalah pustaka property-based testing untuk Python; input acak (bawaan 100) sesuai strategi `@given`, `max_examples` dapat diubah; melengkapi, bukan menggantikan, uji unit | cocok | https://hypothesis.readthedocs.io/en/latest/tutorial/introduction.html |
| Hypothesis stateful: `RuleBasedStateMachine`, `@rule`, `@invariant` setelah tiap langkah, `@precondition`, bundle, urutan gagal dicetak dan bisa direproduksi, `TestCase` dijalankan lewat pytest | cocok | https://hypothesis.readthedocs.io/en/latest/stateful.html |
| fast-check: pustaka property-based testing JS dan TS, menghasilkan ratusan kasus, memperkecil (shrinking) input yang gagal | cocok | https://fast-check.dev/docs/introduction/ |
| Float biner tidak dapat merepresentasikan 0,1 eksak; 0.1+0.1+0.1 tidak sama dengan 0.3; kesalahan bisa menumpuk; `decimal` untuk aplikasi keuangan | cocok | https://docs.python.org/3/tutorial/floatingpoint.html |
| `decimal`: aritmetika desimal eksak dianjurkan untuk akuntansi, presisi bawaan 28 digit, delapan mode pembulatan, mode bawaan konteks `ROUND_HALF_EVEN`, `quantize`, `Decimal` dari float membawa kesalahan biner sehingga pakai string | cocok | https://docs.python.org/3/library/decimal.html |
| SIX adalah agen pemelihara ISO 4217 dan menyediakan daftar kode serta informasi minor unit | cocok (nilai minor unit per mata uang tidak dibaca dan tidak diklaim) | https://www.six-group.com/en/products-services/financial-information/market-reference-data/data-standards.html |
| Invarian ledger, uji idempotensi, status tak pasti, rekonsiliasi sintetis, cut-off dan zona waktu, limit, corporate action, bukti audit, regresi parameter berversi, metamorphic test | praktik umum, bukan klaim sumber | - |
| Kewajiban regulasi (pelaporan, retensi, limit, persetujuan), aturan corporate action dan haircut di Indonesia | tidak dikutip; dibaca dari catatan yang ditunjuk (Regulasi Bank Indonesia untuk PJP terverifikasi 2026-10-30; catatan pasar modal, audit, dan kepatuhan belum terverifikasi) | - |

Catatan ini rujukan metode, bukan jaminan kualitas atau keputusan rilis.
