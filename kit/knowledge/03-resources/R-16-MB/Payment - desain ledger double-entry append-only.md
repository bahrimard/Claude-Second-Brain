---
node_id: met-pay-ledger-double-entry
node_para: resource
title: Payment - desain ledger double-entry append-only
type: method
status: aktif
source: rekomendasi
updated: 2026-11-03
verified: 2026-11-03
summary: Desain ledger: akun, jurnal, double-entry, append-only, saldo turunan, hold, multi mata uang, tipe uang, bagan akun penyelenggara, penutupan buku, skema SQL ilustratif, dan invarian yang diuji.
part_of: [Payment dan ledger engineering]
relates: [Payment - peta alur pembayaran pelaku mesin status dan alur dana, Payment - idempotensi dan konsistensi untuk uang, Payment - rekonsiliasi tiga arah dan penyelesaian (settlement), Sistem analis - desain database efisien, DBA - performa dan tuning berbasis bukti, DBA - perubahan skema migrasi data dan upgrade versi, DBA - replikasi high availability dan failover, Metode arsip rotasi dan siklus hidup data, Backend - konkurensi resiliensi dan transaksi, Regulasi Bank Indonesia untuk PJP, PJP Kategori 1 (kini Paket Aktivitas 1 1A dan 1B), UU 3 2011 tentang transfer dana]
---
#ledger #idempotensi
## Inti
- **Tiap perubahan uang adalah jurnal seimbang**: debit sama kredit per mata uang; jurnal tak seimbang ditolak database, bukan hanya aplikasi.
- **Ledger append-only**: tak ada UPDATE atau DELETE pada jurnal dan entri; koreksi lewat jurnal pembalik tertaut ke aslinya.
- **Entri kebenaran, saldo turunan**: saldo tersimpan diubah dalam transaksi yang sama dan diverifikasi; bila beda, entri menang.
- **Uang = bilangan bulat satuan terkecil + kode mata uang**; tanpa float, desimal per mata uang dari ISO 4217.
- **Dua tanggal**: tanggal nilai (efek ekonomi) dan waktu posting; periode tertutup tak diisi mundur.
- **Bagan akun dari "uang siapa dan di mana"**: kewajiban nasabah, dana di bank, transit, suspense.
- **Invarian ledger diuji otomatis terus-menerus**, termasuk pemisahan dana nasabah; kewajiban hukumnya dari catatan regulasi PJP.

## Detail
### Konsep dasar
| Istilah | Arti | Catatan |
|---|---|---|
| Akun | Wadah nilai bertipe (aset, kewajiban, ekuitas, pendapatan, beban) dan bermata uang tunggal | Akun nasabah adalah sub-ledger; akun kendali (control account) menjumlahkannya |
| Jurnal | Satu peristiwa keuangan utuh, atomik, bertanggal nilai, dengan kunci idempotensi | Tidak pernah setengah tersimpan |
| Entri (baris jurnal) | Satu sisi: akun, arah (debit atau kredit), jumlah positif, mata uang | Jumlah selalu positif; arah yang menentukan tanda |
| Sisi normal | Akun aset dan beban bertambah di debit; kewajiban, ekuitas, pendapatan bertambah di kredit | Saldo disimpan dalam sisi normal supaya angka positif berarti wajar |
| Jurnal pembalik | Jurnal baru yang membalik arah setiap entri jurnal lama dan merujuknya | Dibuat sebagai peristiwa baru bertanggal hari ini |

### Double-entry dan invarian
- **Invarian 1**: untuk setiap jurnal dan setiap mata uang, jumlah debit sama dengan jumlah kredit. Konsekuensinya, jurnal sah minimal dua entri.
- **Invarian 2**: seluruh ledger, per mata uang, total debit sama dengan total kredit (neraca saldo seimbang).
- Uang tidak muncul atau hilang; ia hanya berpindah antar akun. Pola ini juga dipakai database ledger khusus, mis. TigerBeetle mendeskripsikan akun, transfer, dan invarian debit sama kredit dengan transfer yang tidak dapat diubah.
- Satu pembayaran sering menghasilkan banyak entri (nilai pokok, biaya, pajak); semuanya satu jurnal supaya atomik.

### Contoh jurnal untuk peristiwa umum (akun dan angka fiktif)
| Peristiwa | Debit | Kredit |
|---|---|---|
| Top up masuk lewat VA, Rp100.000 | ASET bank dana nasabah 100.000 | KEWAJIBAN dana nasabah A 100.000 |
| Bayar QR dari A ke merchant M, Rp50.000, biaya merchant Rp350 | KEWAJIBAN dana nasabah A 50.000 | KEWAJIBAN utang merchant M 49.650; PENDAPATAN biaya merchant 350 |
| Penyelesaian ke M (dana nyata keluar) | KEWAJIBAN utang merchant M 49.650 | ASET bank dana nasabah 49.650 |
| Menggeser pendapatan ke rekening operasional (sweep) | ASET bank operasional 350 | ASET bank dana nasabah 350 |
| Transfer keluar dikirim ke bank lain, Rp200.000 | KEWAJIBAN dana nasabah A 200.000 | KEWAJIBAN transit transfer keluar 200.000 |
| Transfer keluar dikonfirmasi sukses | KEWAJIBAN transit transfer keluar 200.000 | ASET bank dana nasabah 200.000 |
| Transfer keluar gagal pasti | KEWAJIBAN transit transfer keluar 200.000 | KEWAJIBAN dana nasabah A 200.000 |
| Transfer keluar tak pasti | (tidak ada jurnal baru; saldo tetap di transit sampai pasti) | |
| Refund penuh pembayaran QR | KEWAJIBAN utang merchant M (atau ASET bila sudah diselesaikan) dan PENDAPATAN biaya sesuai kebijakan | KEWAJIBAN dana nasabah A |
| Biaya mitra dibebankan | BEBAN biaya mitra | KEWAJIBAN atau ASET sesuai pelunasan |

### Append-only dan koreksi
- **Aturan**: tidak ada UPDATE atau DELETE pada jurnal dan entri, juga lewat konsol database. Dicegah berlapis: hak akses (hak ubah dan hapus dicabut dari semua peran aplikasi), trigger penolak, dan audit akses langsung.
- **Koreksi** selalu jurnal baru: pembalik penuh (membalik arah setiap entri) lalu jurnal benar, atau jurnal penyesuaian bila hanya sebagian. Pembalik menyebut jurnal asli; **satu jurnal hanya boleh dibalik sekali** (kunci unik pada kolom rujukan).
- **Tanggal pembalik adalah hari ini**, bukan tanggal jurnal asli, kecuali periode asli masih terbuka dan ada persetujuan.
- Koreksi manual wajib maker-checker, beralasan tertulis, dan mengikuti kunci idempotensi supaya tidak terjadi dua kali.
- Perubahan skema dan data pada tabel ledger produksi tunduk pada H16 ([[DBA - perubahan skema migrasi data dan upgrade versi]]).

### Saldo: turunan lawan tersimpan
| Aspek | Dihitung dari entri tiap kali | Saldo tersimpan (cache terstruktur) |
|---|---|---|
| Kebenaran | Selalu benar | Benar bila diperbarui atomik dengan entri |
| Kinerja baca | Lambat untuk akun ramai | Cepat |
| Cek batas (tak boleh minus) | Sulit dan rawan balapan | Mudah: satu baris dikunci dan dicek |
| Risiko | Beban baca | Menyimpang bila ada jalur penulisan lain |

Rekomendasi: **simpan saldo, tetapi anggap sebagai turunan.**
1. Hanya fungsi posting yang mengubahnya, dalam transaksi yang sama dengan entri.
2. Tiap entri menyimpan nomor urut per akun dan saldo sesudahnya; nomor urut unik per akun memberi urutan pasti dan pertahanan terhadap penulisan ganda.
3. Job verifikasi harian dan sampling berkala membandingkan saldo tersimpan dengan hasil hitung dari entri.
4. **Bila beda, entri yang menang.** Jangan "memperbaiki" angka dengan UPDATE bebas: telusuri penyebab, koreksi dengan jurnal bila uangnya salah, dan perbaiki cache lewat prosedur yang tercatat (H16 untuk produksi).
5. Keputusan uang (cukup atau tidak) dibaca dari primary dengan baris dikunci, bukan dari replika yang punya lag ([[DBA - replikasi high availability dan failover]]).

### Hold atau saldo tertahan
Hold memisahkan "saldo" dari "yang boleh dipakai" (tersedia = saldo dikurangi tertahan).

| Desain | Cara | Cocok untuk |
|---|---|---|
| A. Hold sebagai pergerakan antar akun | Jurnal memindahkan nilai dari akun tersedia ke akun tertahan | Bila hold bagian dari pembukuan (transfer keluar menunggu hasil) |
| B. Hold sebagai catatan terpisah | Tabel hold (jumlah, alasan, kedaluwarsa, status) dan kolom jumlah tertahan di saldo tersimpan | Hold singkat bervolume tinggi (otorisasi kartu) |

Aturan umum: hold punya kunci idempotensi, punya kedaluwarsa atau pemilik yang menutupnya, dan dilepas atau dikonversi menjadi jurnal tepat sekali. Cek tersedia memakai saldo dan tertahan yang dibaca dalam satu kunci baris. Hold yang menggantung adalah selisih rekonsiliasi dan metrik alarm.

### Banyak mata uang
- Akun bermata uang tunggal; entri membawa mata uang yang sama dengan akunnya (dipaksa oleh kunci asing gabungan).
- Jurnal lintas mata uang tetap seimbang **per mata uang** dengan akun konversi atau posisi valas di tiap sisi; kurs dan id sumber kurs disimpan pada jurnal.
- Jangan menjumlahkan lintas mata uang tanpa kurs eksplisit; laporan konsolidasi adalah tampilan, bukan data pembukuan.
- Selisih pembulatan konversi masuk akun khusus yang dipantau.

### Tipe uang
| Opsi | Catatan |
|---|---|
| Integer satuan terkecil (mis. bigint) plus kode mata uang | Pilihan utama: cepat, pasti, mudah diuji. Rentang bigint di PostgreSQL sekitar plus minus 9,2 x 10^18 satuan, lebih dari cukup untuk rupiah (periksa bila satuan terkecilnya sangat halus) |
| Desimal pasti (mis. numeric) | Pilihan bila perlu pecahan di luar satuan terkecil (kurs, bunga); pastikan pembulatan eksplisit |
| Float atau double | **Dilarang** untuk uang: tipe ini tidak pasti (inexact) menurut dokumentasi PostgreSQL |

Aturan tambahan:
- **Jumlah desimal tiap mata uang dari tabel ISO 4217**, yang dikelola SIX sebagai maintenance agency dan memuat informasi minor unit; jangan menanam angka dua di kode.
- JSON dan bahasa yang memakai double (mis. JavaScript) kehilangan ketepatan di atas 2 pangkat 53; kirim jumlah besar sebagai string atau integer terbatas dan hindari konversi ke float di tengah jalan (praktik umum).
- Aritmetika kurs dan bunga memakai desimal pasti, mode pembulatan tertulis, dan **alokasi sisa** saat membagi (jumlah bagian harus tepat sama dengan total).
- Jumlah entri selalu positif; tanda ditentukan oleh arah.

### Tanggal nilai lawan tanggal posting
| Waktu | Arti | Dipakai untuk |
|---|---|---|
| Tanggal nilai | Hari efek ekonomi (menurut aturan produk dan hari kerja) | Mutasi rekening, bunga, penutupan buku, rekonsiliasi |
| Waktu posting | Saat jurnal tercatat | Audit, urutan penulisan, analisis insiden |

Simpan waktu dalam UTC dengan zona, dan **hitung tanggal bisnis dengan zona dan kalender hari kerja yang tertulis** (cut-off jam sekian). Entri bertanggal nilai di periode yang sudah ditutup ditolak; bila ada kebutuhan sah, posting hari ini dengan rujukan tanggal asal, atau buka periode lewat persetujuan.

### Bagan akun penyelenggara pembayaran (konsep)
| Kelompok | Akun contoh | Fungsi |
|---|---|---|
| Aset | Bank dana nasabah; bank operasional; piutang dari mitra dan switching; piutang biaya | Dana nyata dan klaim kepada pihak luar |
| Kewajiban | Dana nasabah per nasabah (sub-ledger) dengan akun kendali; utang merchant; transit transfer keluar dan masuk; dana tertahan; suspense untuk dana masuk yang belum teridentifikasi; utang pajak atas biaya | Apa yang penyelenggara berutang |
| Ekuitas | Modal, laba ditahan | Di luar cakupan operasi pembayaran harian |
| Pendapatan | Biaya admin, biaya diskon pedagang, selisih kurs positif | Hak penyelenggara atas biaya |
| Beban | Biaya mitra dan switching, selisih kurs negatif, selisih pembulatan | Biaya menjalankan layanan |

Akun **transit dan suspense wajib dipantau** (umur dan saldo): saldo yang menumpuk di sana berarti ada transaksi tak pasti atau salah identifikasi ([[Payment - rekonsiliasi tiga arah dan penyelesaian (settlement)]]). Daftar ini konsep; bagan akun final disepakati dengan akuntansi dan kepatuhan.

### Pemisahan dana nasabah (konsep)
Ledger harus bisa menjawab setiap saat tiga hal: (a) total kewajiban dana nasabah (jumlah semua sub-akun, sama dengan akun kendali), (b) saldo aset nyata di rekening bank yang menopangnya, (c) selisihnya, yang harus nol atau terjelaskan. Praktiknya:
- Dana nasabah dan dana milik penyelenggara berada di akun dan rekening bank berbeda; **perpindahan dari satu ke yang lain hanya lewat jurnal eksplisit** (mis. sweep pendapatan), tidak lewat penyesuaian saldo.
- Biaya yang menjadi hak penyelenggara dikeluarkan dari dana nasabah secara terjadwal dan tercatat.
- Laporan harian membandingkan akun kendali dengan saldo bank (rekonsiliasi eksternal) dan menyimpannya sebagai bukti.

**Kewajiban hukumnya tidak dibahas di sini.** Untuk **dana float uang elektronik**, ketentuannya sudah dibaca dari teks resmi dan dicatat di [[Dana float uang elektronik PJP]] (titipan milik pengguna, penempatan minimal 30% kas atau giro bank KBMI 4 dan maksimal 70% SBN atau BI, rekening terpisah dari operasional; sumber utama kini PADG 32/2025 (berlaku 31 Maret 2026), dan perlindungan kepailitan merujuk dana yang "telah dipisahkan", sehingga ledger sebaiknya bisa membuktikan pemisahan itu setiap hari). Untuk aktivitas lain (remitansi, payment gateway, pemrosesan transaksi), pencarian kata kunci di PBI 23/6/2021 tidak menemukan ketentuan penempatan atau pemisahan yang setara, jadi itu tetap celah terbuka: baca [[Regulasi Bank Indonesia untuk PJP]], [[PJP Kategori 1 (kini Paket Aktivitas 1 1A dan 1B)]], dan [[UU 3 2011 tentang transfer dana]], lalu konfirmasi ke kepatuhan atau penasihat hukum.

### Penutupan buku harian, snapshot, jejak audit
- **Penutupan harian**: pada batas waktu tertulis, hitung neraca saldo per mata uang, simpan **snapshot saldo harian** (tanggal, akun, saldo, nomor urut terakhir), dan tandai periode tertutup. Posting ke periode tertutup ditolak.
- Snapshot mempercepat laporan mutasi dan rekonsiliasi (mulai dari snapshot, tambah entri sesudahnya) dan menjadi titik uji verifikasi ulang.
- **Jejak audit**: siapa atau layanan apa memposting (identitas, bukan akun bersama), dari permintaan mana (id korelasi), penyebab, dan persetujuan untuk koreksi manual. Akses baca ke data nasabah di ledger dicatat dan dibatasi ([[Backend - keamanan data - klasifikasi enkripsi kunci dan siklus hidup]]).
- Retensi dan arsip data ledger mengikuti ketentuan yang berlaku dan kebijakan arsip ([[Metode arsip rotasi dan siklus hidup data]]); angka retensi dibaca dari catatan regulasi atau kepatuhan, bukan dari catatan ini.

### Kinerja
| Masalah | Pendekatan |
|---|---|
| Entri membengkak | Partisi tabel entri. Pada PostgreSQL, partisi mendukung range, list, dan hash, tetapi kunci utama dan kunci unik pada tabel berpartisi harus memuat kolom kunci partisi; jadi pilih kunci partisi dengan sadar. Partisi hash menurut akun menjaga keunikan (akun, nomor urut); partisi range menurut waktu memudahkan melepas partisi lama tapi menuntut kolom waktu ikut kunci unik |
| Kueri mutasi lambat | Indeks (akun, nomor urut) dan snapshot harian; paginasi berbasis nomor urut, bukan offset |
| Hot account (akun biaya, akun penyelesaian, akun kendali yang diubah tiap transaksi) | Pecah menjadi N sub-akun (shard) yang dipilih dengan hash referensi, saldo logis adalah jumlah shard; atau tulis entri tanpa menyimpan saldo untuk akun yang tak butuh cek batas lalu hitung saldo dari snapshot ditambah entri; atau agregasi per batch dengan rincian di sub-ledger |
| Kunci baris saling tunggu | Kunci akun dalam urutan konsisten (mis. menurut id akun), transaksi pendek, batas waktu kunci; deadlock dideteksi database dan transaksi korban dicoba ulang ([[Payment - idempotensi dan konsistensi untuk uang]]) |
| Beban baca saldo | Baca tersimpan dari primary untuk keputusan; replika hanya untuk tampilan yang boleh basi ([[DBA - performa dan tuning berbasis bukti]]) |

### Skema SQL ilustratif (gaya PostgreSQL)
Contoh ini ilustratif: sintaks dan perilaku wajib diuji di versi yang dipakai, dan perubahan di produksi mengikuti H16. Nama memakai bahasa Indonesia untuk kejelasan.

```sql
-- Akun: bermata uang tunggal, sisi normal ditentukan tipe
CREATE TABLE akun (
  akun_id     bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  kode        text    NOT NULL UNIQUE,   -- mis. KEWAJIBAN:DANA_NASABAH:A001
  tipe        text    NOT NULL CHECK (tipe IN ('aset','kewajiban','ekuitas','pendapatan','beban')),
  sisi_normal char(1) NOT NULL CHECK (sisi_normal IN ('D','K')),
  mata_uang   char(3) NOT NULL,
  CHECK ((tipe IN ('aset','beban')) = (sisi_normal = 'D')),
  UNIQUE (akun_id, mata_uang)
);

-- Saldo tersimpan: turunan, hanya diubah oleh fungsi posting
CREATE TABLE saldo_akun (
  akun_id       bigint PRIMARY KEY REFERENCES akun,
  saldo         bigint NOT NULL DEFAULT 0,       -- sisi normal, satuan terkecil
  tertahan      bigint NOT NULL DEFAULT 0 CHECK (tertahan >= 0),
  seq           bigint NOT NULL DEFAULT 0,       -- nomor urut entri terakhir
  saldo_minimum bigint,                          -- NULL = tanpa batas bawah
  CHECK (saldo_minimum IS NULL OR saldo - tertahan >= saldo_minimum)
);

CREATE TABLE jurnal (
  jurnal_id          bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  kunci_idempotensi  text   NOT NULL UNIQUE,     -- pertahanan terakhir terhadap efek ganda
  sidik_payload      text   NOT NULL,            -- bandingkan saat kunci sama datang lagi
  jenis              text   NOT NULL,
  referensi_bisnis   text   NOT NULL,            -- id transaksi di sistem transaksi
  tanggal_nilai      date   NOT NULL,
  diposting_pada     timestamptz NOT NULL DEFAULT now(),
  jumlah_entri       int    NOT NULL CHECK (jumlah_entri >= 2),
  membalik_jurnal_id bigint UNIQUE REFERENCES jurnal(jurnal_id),  -- satu pembalik per jurnal
  CHECK (membalik_jurnal_id IS NULL OR membalik_jurnal_id <> jurnal_id)
);

CREATE TABLE entri (
  entri_id      bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  jurnal_id     bigint NOT NULL REFERENCES jurnal,
  akun_id       bigint NOT NULL,
  mata_uang     char(3) NOT NULL,
  arah          char(1) NOT NULL CHECK (arah IN ('D','K')),
  jumlah        bigint  NOT NULL CHECK (jumlah > 0),
  seq_akun      bigint  NOT NULL,
  saldo_sesudah bigint  NOT NULL,
  FOREIGN KEY (akun_id, mata_uang) REFERENCES akun (akun_id, mata_uang),
  UNIQUE (akun_id, seq_akun)
);
CREATE INDEX entri_jurnal_idx ON entri (jurnal_id);

-- Invarian 1, ditegakkan database saat commit (ditunda sampai akhir transaksi)
CREATE FUNCTION cek_jurnal_seimbang() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
  IF (SELECT count(*) FROM entri WHERE jurnal_id = NEW.jurnal_id)
     <> (SELECT jumlah_entri FROM jurnal WHERE jurnal_id = NEW.jurnal_id) THEN
    RAISE EXCEPTION 'jurnal % jumlah entri tidak sesuai', NEW.jurnal_id;
  END IF;
  IF EXISTS (SELECT 1 FROM entri WHERE jurnal_id = NEW.jurnal_id
             GROUP BY mata_uang
             HAVING sum(CASE arah WHEN 'D' THEN jumlah ELSE -jumlah END) <> 0) THEN
    RAISE EXCEPTION 'jurnal % tidak seimbang', NEW.jurnal_id;
  END IF;
  RETURN NULL;
END $$;

CREATE CONSTRAINT TRIGGER trg_jurnal_seimbang
  AFTER INSERT ON entri
  DEFERRABLE INITIALLY DEFERRED
  FOR EACH ROW EXECUTE FUNCTION cek_jurnal_seimbang();

-- Append-only: tolak ubah dan hapus (TRUNCATE ditutup lewat hak akses)
CREATE FUNCTION tolak_ubah() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
  RAISE EXCEPTION 'ledger append-only: % ditolak', TG_OP;
END $$;

CREATE TRIGGER jurnal_tolak_ubah BEFORE UPDATE OR DELETE ON jurnal
  FOR EACH ROW EXECUTE FUNCTION tolak_ubah();
CREATE TRIGGER entri_tolak_ubah BEFORE UPDATE OR DELETE ON entri
  FOR EACH ROW EXECUTE FUNCTION tolak_ubah();
REVOKE UPDATE, DELETE, TRUNCATE ON jurnal, entri FROM PUBLIC;
-- dan cabut juga dari peran aplikasi; peran pemilik skema dijaga ketat dan diaudit
```

Alur posting (satu transaksi, dijalankan oleh fungsi atau layanan ledger tunggal):
```sql
-- 1) Pemenang kunci ditentukan database (kunci unik). 0 baris = permintaan ulang:
--    baca jurnal lama, bandingkan sidik_payload; sama -> kembalikan hasil lama,
--    beda -> tolak sebagai penyalahgunaan kunci.
INSERT INTO jurnal (kunci_idempotensi, sidik_payload, jenis, referensi_bisnis,
                    tanggal_nilai, jumlah_entri)
VALUES ($1, $2, $3, $4, $5, $6)
ON CONFLICT (kunci_idempotensi) DO NOTHING
RETURNING jurnal_id;

-- 2) Kunci baris saldo semua akun terlibat, SATU PER SATU dalam urutan akun_id naik
--    (urutan konsisten mencegah deadlock antar posting).
SELECT saldo, tertahan, seq FROM saldo_akun WHERE akun_id = $akun FOR UPDATE;

-- 3) Untuk tiap entri: seq_baru = seq + 1; saldo_baru = saldo + (jumlah jika arah = sisi_normal, selain itu -jumlah).
INSERT INTO entri (jurnal_id, akun_id, mata_uang, arah, jumlah, seq_akun, saldo_sesudah)
VALUES ($jurnal, $akun, $mu, $arah, $jumlah, $seq_baru, $saldo_baru);

UPDATE saldo_akun SET saldo = $saldo_baru, seq = $seq_baru WHERE akun_id = $akun;
-- CHECK saldo_minimum menolak saldo di bawah batas; transaksi gagal utuh.

-- 4) COMMIT. Trigger tertunda memeriksa jumlah entri dan keseimbangan; gagal = batal semua.
```
Bila syarat saldo bisa dijaga dengan satu pernyataan, `UPDATE saldo_akun SET ... WHERE akun_id = $a AND (saldo_minimum IS NULL OR saldo - tertahan - $jumlah >= saldo_minimum)` dan cek jumlah baris terpengaruh; pada tingkat isolasi Read Committed di PostgreSQL, pembaruan yang menunggu akan mengevaluasi ulang syarat pada versi baris terbaru. Perbandingan opsi penguncian ada di [[Payment - idempotensi dan konsistensi untuk uang]].

### Invarian yang diuji
| # | Invarian | Cara uji |
|---|---|---|
| 1 | Tiap jurnal seimbang per mata uang | Kueri pencarian jurnal tak seimbang harus kosong; uji penolakan jurnal tak seimbang |
| 2 | Total debit sama dengan total kredit per mata uang | Neraca saldo harian |
| 3 | Saldo tersimpan sama dengan hasil hitung dari entri, dan seq sama dengan nomor urut tertinggi | Kueri verifikasi di bawah, dijalankan satu pernyataan supaya satu snapshot |
| 4 | Rantai saldo_sesudah konsisten (saldo_sesudah n = saldo_sesudah n-1 plus atau minus jumlah) | Window function per akun |
| 5 | Akun kendali dana nasabah sama dengan jumlah sub-akun nasabah | Kueri agregat |
| 6 | Tidak ada saldo di bawah batas minimum | Constraint dan kueri verifikasi |
| 7 | Satu jurnal paling banyak satu pembalik, dan pembalik adalah cermin | Kunci unik dan uji pembanding |
| 8 | Tidak ada entri di periode tertutup setelah penutupan | Uji periode |
| 9 | Dana nyata di bank cocok dengan akun aset bank | Rekonsiliasi eksternal ([[Payment - rekonsiliasi tiga arah dan penyelesaian (settlement)]]) |
| 10 | Posting konkuren acak (banyak pekerja, kunci duplikat, saldo mepet) tidak melanggar #1 sampai #6 | Uji properti atau uji beban dengan pemeriksaan invarian di akhir |
| 11 | Membangun ulang seluruh saldo dari entri sama dengan saldo tersimpan | Replay berkala di lingkungan uji |

```sql
-- Verifikasi invarian 3 (hasil harus kosong)
SELECT s.akun_id
FROM saldo_akun s
JOIN akun a USING (akun_id)
LEFT JOIN LATERAL (
  SELECT coalesce(sum(CASE WHEN e.arah = a.sisi_normal THEN e.jumlah ELSE -e.jumlah END), 0) AS saldo_hitung,
         coalesce(max(e.seq_akun), 0) AS seq_hitung
  FROM entri e WHERE e.akun_id = s.akun_id
) h ON true
WHERE s.saldo <> h.saldo_hitung OR s.seq <> h.seq_hitung;
```

### Anti-pattern
- Saldo hanya sebagai kolom yang di-UPDATE tanpa entri; UPDATE atau DELETE "sekali ini" untuk membetulkan data.
- Jumlah negatif di entri untuk menandai kredit, jumlah bertipe float, jumlah tanpa mata uang.
- Jurnal tak seimbang yang "akan dilengkapi nanti"; invarian hanya dicek di aplikasi.
- Satu akun sistem diubah oleh semua transaksi tanpa strategi hot account.
- Mengisi periode tertutup mundur; dua jalur penulisan saldo.
- Membaca saldo dari replika untuk keputusan uang.
- Memakai akun suspense sebagai tempat sampah tanpa pemilik dan umur.

### Kapan jangan
- Jangan membangun ledger sendiri bila sistem inti perbankan atau produk ledger yang teruji sudah dipakai dan mencukupi; integrasikan dan rekonsiliasi. Bila membangun, perlakukan sebagai komponen kritis dengan uji invarian dan peninjauan.
- Jangan memakai desain satu tabel mutable untuk uang meski sistem "kecil": biaya mengoreksi sejarah yang tak tercatat selalu lebih mahal.

### Jejak verifikasi (2026-11-03)
| Klaim | Hasil | Sumber |
|---|---|---|
| Double-entry, jurnal seimbang, akun, sisi normal, bagan akun, hold, tanggal nilai lawan posting, penutupan harian | praktik umum, bukan klaim sumber | (akuntansi dan rekayasa ledger umum) |
| Model akun dan transfer immutable dengan invarian debit sama kredit; reversal lewat transfer terpisah (contoh produk) | cocok | https://docs.tigerbeetle.com/concepts/debit-credit/ (diakses 2026-11-03) |
| PostgreSQL numeric eksak (batas 131072 digit sebelum dan 16383 sesudah titik desimal); bigint rentang plus minus 9,22 x 10^18; real dan double precision tidak eksak | cocok | https://www.postgresql.org/docs/current/datatype-numeric.html (dok. PostgreSQL 18, diakses 2026-11-03) |
| ISO 4217: SIX adalah maintenance agency, tabel memuat informasi minor unit dan dapat diunduh | cocok | https://www.six-group.com/en/products-services/financial-information/market-reference-data/data-standards.html (diakses 2026-11-03) |
| Constraint trigger harus AFTER ROW, dapat ditunda sampai akhir transaksi | cocok | https://www.postgresql.org/docs/current/sql-createtrigger.html (diakses 2026-11-03) |
| Trigger BEFORE baris dapat membatalkan operasi dengan RAISE EXCEPTION; TG_OP tersedia | cocok | https://www.postgresql.org/docs/current/plpgsql-trigger.html (diakses 2026-11-03) |
| Partisi deklaratif range, list, hash; kunci utama dan unik pada tabel berpartisi harus memuat kolom kunci partisi; melepas partisi lebih cepat dari DELETE massal | cocok | https://www.postgresql.org/docs/current/ddl-partitioning.html (diakses 2026-11-03) |
| Kunci baris FOR UPDATE; urutan kunci konsisten mencegah deadlock; deadlock dideteksi dan salah satu transaksi dibatalkan | cocok | https://www.postgresql.org/docs/current/explicit-locking.html (diakses 2026-11-03) |
| Read Committed: UPDATE yang menunggu mengevaluasi ulang WHERE pada versi baris terbaru | cocok | https://www.postgresql.org/docs/current/transaction-iso.html (diakses 2026-11-03) |
| ON CONFLICT DO NOTHING dengan RETURNING (sintaks) | cocok | https://www.postgresql.org/docs/current/sql-insert.html (diakses 2026-11-03) |
| Presisi JavaScript hilang di atas 2 pangkat 53 | praktik umum, bukan klaim sumber | (IEEE 754 double, pengetahuan umum) |
| Contoh SQL di atas tidak dijalankan pada instans database di sesi ini | praktik umum, bukan klaim sumber | (ilustratif; uji di versi yang dipakai) |
| Ketentuan hukum float uang elektronik kini ada di catatan regulasi; untuk aktivitas selain uang elektronik tidak ditemukan dan tidak diisi | tak terverifikasi untuk non-uang-elektronik (celah dicatat); float uang elektronik rujuk catatan regulasi | pencarian kata kunci 2026-11-03, lalu [[Dana float uang elektronik PJP]] 2026-11-04 |
