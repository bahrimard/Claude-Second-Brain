# Panduan dan Kerangka Diagram Mermaid

<!-- Kerangka untuk flowchart proses, sequence diagram, dan ERD. Salin blok, ganti isinya. Template ini bukan catatan graf. Aturan proyek: jangan memakai kurung siku ganda di mana pun, termasuk di dalam diagram. -->

## Kapan memakai yang mana
| Kebutuhan | Diagram |
|---|---|
| Urutan keputusan dan langkah proses | Flowchart |
| Siapa memanggil siapa, dan urutannya | Sequence diagram |
| Struktur data dan relasinya | ERD |

## 1. Flowchart proses
Arah: LR untuk alur pendek, TD untuk alur yang bercabang. Persegi untuk langkah, belah ketupat untuk keputusan.

```mermaid
flowchart TD
    mulai([Mulai]) --> input[Terima permintaan]
    input --> valid{Data valid?}
    valid -- ya --> simpan[Simpan data]
    valid -- tidak --> tolak[Kembalikan error]
    simpan --> selesai([Selesai])
    tolak --> selesai
```

## 2. Sequence diagram
Peserta ditulis dari kiri ke kanan sesuai urutan pertama muncul. Panah penuh untuk panggilan, panah putus-putus untuk balasan.

```mermaid
sequenceDiagram
    actor Pengguna
    participant App as Aplikasi
    participant DB as Basisdata
    Pengguna->>App: Kirim pesanan
    App->>DB: Simpan pesanan
    DB-->>App: Berhasil
    App-->>Pengguna: Konfirmasi pesanan
```

## 3. ERD
Notasi relasi: `||` tepat satu, `o|` nol atau satu, `}o` nol atau banyak, `}|` satu atau banyak. Tandai kunci dengan PK dan FK.

```mermaid
erDiagram
    PELANGGAN ||--o{ PESANAN : membuat
    PESANAN ||--|{ ITEM_PESANAN : berisi
    PELANGGAN {
        string id PK
        string nama
    }
    PESANAN {
        string id PK
        string pelanggan_id FK
        date tanggal
    }
    ITEM_PESANAN {
        string id PK
        string pesanan_id FK
        int jumlah
    }
```

## Tips keterbacaan
- Satu diagram, satu pesan. Pecah bila lebih dari sekitar 12 node.
- Beri judul atau kalimat pengantar di atas blok, dan sebut tujuannya.
- Label singkat dengan kata kerja untuk langkah, kata benda untuk entitas.
- Jaga satu arah alur (kiri ke kanan atau atas ke bawah), hindari garis bersilang.
- Beri label pada setiap cabang keputusan (ya, tidak).
- Gunakan id node pendek tanpa spasi, dan teks tampilan di dalam kurung siku tunggal.
- Teks dengan tanda baca khusus ditaruh dalam tanda kutip ganda.
- Hindari kurung siku ganda di dalam diagram, karena memicu galat dan dilarang aturan proyek.
- Nama entitas ERD huruf besar tanpa spasi; pakai garis bawah.
- Tampilkan hanya atribut yang penting (kunci dan field yang dibahas).
- Jangan taruh data pribadi, secret, atau nama host nyata di diagram.
- Uji render sebelum menyimpan, dan simpan sumber teks diagram bersama dokumennya.
