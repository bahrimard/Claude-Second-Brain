#!/usr/bin/env python3
"""Knowledge base proyek: graf catatan di SQLite (stdlib saja, tanpa jaringan).

Tiap catatan punya node_id (slug stabil) dan node_para (jenis PARA) di frontmatter, plus tag dimensi (hashtag pada
baris pertama isi, maks 5). Relasi antar catatan memakai nama file (gaya Obsidian: kurung siku ganda); graf menyimpannya
sebagai edge antar node_id, dan node_para serta tag sebagai edge ke simpul dimensi (in_para, tagged).
Nama berspasi boleh tanpa tanda kutip: brain.py read Arsitektur IT --inti

  brain.py brief [--para P] [--all]  peta vault, satu baris per catatan; isi folder ringkasan disembunyikan kecuali --all
  brain.py ctx ID [-d N] [--dimensi]  ringkasan catatan + tetangga sampai N lompatan (default 1); ID = nama file atau node_id
  brain.py read ID [--inti | --section NAMA]
  brain.py find KATA...           cari teks penuh (FTS5)
  brain.py tanya KATA...          jalur graf dulu: catatan teratas dengan Inti dan tetangganya dalam satu keluaran;
                                  dokumen penuh tidak dibaca di sini
  brain.py path A B [--dimensi]   jalur terpendek antar dua catatan
  brain.py tag [TAG]              tag dimensi dan jumlah catatannya, atau catatan bertag TAG
  brain.py sinkron                isi node_id yang kosong dan selaraskan node_para dengan folder
  brain.py check                  validasi vault (exit 1 bila ada error)
  brain.py stats                  estimasi token: vault penuh lawan brief, ctx, inti
  brain.py build                  paksa bangun ulang graph/brain.db
  brain.py pengguna [KODE NAMA]   daftar pengguna (PENGGUNA.md), atau daftarkan pengguna baru (sekaligus jadi
                                  identitas mesin ini)
  brain.py pengguna --saya [KODE] siapa pengguna mesin ini (.identitas lokal), atau setel ke KODE terdaftar
  brain.py baru JENIS KODE NAMA   buat folder berikutnya (proyek, area, resource) beserta ringkasannya,
                                  atau folder inbox baru I-KODE-YYYYMMDD-HHMM berisi satu capture
  brain.py arsip FOLDER           pindahkan satu folder P/A/R atau inbox utuh ke 04-archives (namanya tetap)

Index dibangun ulang otomatis bila ada catatan yang lebih baru dari brain.db.
Biaya token per pertanyaan dicatat di COST.md (diisi cost.py) dan dimuat ke tabel turns dan turn_node.
"""
import argparse
import re
import shutil
import sqlite3
import sys
import unicodedata
from collections import deque
from datetime import date, datetime
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):  # konsol Windows bawaan bukan UTF-8; catatan boleh memuat karakter non-ASCII
    sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent
DB = ROOT / "graph" / "brain.db"
COST = ROOT / "COST.md"
PENGGUNA = ROOT / "PENGGUNA.md"
TEMPLATES = ROOT / "_templates"
SKIP_DIRS = {"graph", "node_modules", "dist", "build", "venv", "target", "vendor", "__pycache__", "coverage"}
PARA_DIR = {"00-inbox": "inbox", "01-projects": "project", "02-areas": "area",
            "03-resources": "resource", "04-archives": "archive"}
PARA_ORDER = ["inbox", "project", "area", "resource", "archive"]
KODE = r"[A-Z]{2,4}"
STAMP = r"\d{8}-\d{4}"  # YYYYMMDD-HHMM
FOLDER_PAT = {"inbox": re.compile(rf"I-{KODE}-{STAMP}"), "project": re.compile(rf"P-\d+-{KODE}"),
              "area": re.compile(rf"A-\d+-{KODE}"), "resource": re.compile(rf"R-\d+-{KODE}"),
              "archive": re.compile(rf"(?:[PAR]-\d+-{KODE}|I-{KODE}-{STAMP})")}
POLA = {"inbox": "I-KODE-YYYYMMDD-HHMM", "project": "P-n-KODE", "area": "A-n-KODE", "resource": "R-n-KODE",
        "archive": "P-n-KODE, A-n-KODE, R-n-KODE, atau I-KODE-YYYYMMDD-HHMM"}
IDENTITAS = ROOT / ".identitas"  # kode pengguna mesin ini; lokal, tidak masuk Git
BARU = {"proyek": ("P", "01-projects", "proyek.md"), "area": ("A", "02-areas", "area.md"),
        "resource": ("R", "03-resources", "resource.md")}
TYPES = {"project", "area", "resource", "decision", "risk", "capture", "archive",
         "regulation", "standard", "method", "glossary"}
STATUS = {"aktif", "draf", "usulan", "final", "superseded", "mentah"}
SOURCES = {"doc", "rekomendasi", "asumsi", "hasil"}
RELS = ("depends_on", "part_of", "relates", "decides", "mitigates", "blocks", "supersedes", "implements",
        "amends", "maps_to")
REQUIRED = ("node_id", "node_para", "type", "status", "source", "updated", "summary")
NODE_ID = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
TAG_LINE = re.compile(r"(?:#[a-z][a-z0-9-]*[ \t]*)+")  # baris pertama isi catatan, mis. "#idempotensi #keuangan"
TAG_ANY = re.compile(r"#([a-z][a-z0-9-]*)")
MAX_TAGS = 5
TAG_COMMON = 0.4  # tag yang dipakai lebih dari 40% catatan itu kategori, bukan dimensi
DIM_EDGES = ("in_para", "tagged")  # relasi ke simpul dimensi (para:xxx, tag:xxx)
VERIFIED_TYPES = {"regulation"}  # wajib punya 'verified': tanggal ISO terakhir dicek ke sumber resmi, atau 'belum'
STALE_DAYS = 180
CODE_SPAN = re.compile(r"```.*?```|`[^`\n]*`", re.S)
WIKI = re.compile(r"\[\[([^\[\]|#\n]+?)\s*(?:[#|][^\[\]\n]*)?\]\]")
NAME_BAD = re.compile(r'[\\/:*?"<>|#\[\]^,;]')  # terlarang di nama file (Windows, tautan Obsidian, daftar frontmatter)
MAX_SUMMARY = 220
MAX_NAME = 90


def tok(chars):
    """Perkiraan kasar token (teks Indonesia, sekitar 3,5 karakter per token)."""
    return round(chars / 3.5)


def parse(text):
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---", 4)
    if end < 0:
        return None, text
    meta = {}
    for line in text[4:end].splitlines():
        key, sep, val = line.partition(":")
        if not sep or line.startswith("#"):
            continue
        key, val = key.strip(), val.strip()
        if val.startswith("[") and val.endswith("]"):
            meta[key] = [x.strip().strip("\"'") for x in val[1:-1].split(",") if x.strip()]
        else:
            meta[key] = val.strip("\"'")
    return meta, text[end + 4:].lstrip("\n")


def skipped(path):
    rel = path.relative_to(ROOT)
    return any(p.startswith(("_", ".")) or p in SKIP_DIRS for p in rel.parts)


def tags_of(body):
    """Tag dimensi = hashtag pada baris pertama isi catatan (setelah frontmatter). Hashtag di tempat lain tidak dihitung."""
    first = body.split("\n", 1)[0].strip()
    return TAG_ANY.findall(first) if TAG_LINE.fullmatch(first) else []


def load_notes():
    """Catatan = berkas .md berfrontmatter. Kunci graf = node_id (slug stabil di frontmatter); relasi antar catatan
    memakai nama file, diselesaikan ke node_id. node_para disimpan di frontmatter untuk graf, tetapi kebenarannya
    diturunkan dari folder tingkat pertama (meta['para']); check menyoroti bila keduanya berbeda."""
    notes, errors, names = {}, [], {}
    for p in sorted(ROOT.rglob("*.md")):
        if skipped(p):
            continue
        text = p.read_text(encoding="utf-8")
        meta, body = parse(text)
        if meta is None:
            continue
        rel = p.relative_to(ROOT)
        raw = meta.get("node_id")
        nid = raw if raw and NODE_ID.fullmatch(raw) else p.stem  # kosong atau tak valid: sementara pakai nama file, check melaporkan
        if nid in notes:
            errors.append(f"node_id ganda: {nid} ({rel.as_posix()} dan {notes[nid]['path']})")
            continue
        if p.stem in names:
            errors.append(f"nama file ganda: {p.stem} ({rel.as_posix()} dan {names[p.stem]})")
            continue
        names[p.stem] = rel.as_posix()
        meta["para"] = PARA_DIR.get(rel.parts[0], "")
        notes[nid] = {"meta": meta, "body": body, "path": rel.as_posix(), "chars": len(text),
                      "name": p.stem, "tags": tags_of(body)}
    return notes, errors


def canon_of(notes):
    """Penyelesai tautan: nama file persis, lalu tanpa beda huruf besar kecil (seperti Obsidian), awalan folder dibuang.
    Hasilnya node_id. Target yang tidak dikenal dikembalikan apa adanya (dilaporkan check sebagai link putus)."""
    by_name = {n["name"]: i for i, n in notes.items()}
    lower = {}
    for name, i in by_name.items():
        lower.setdefault(name.lower(), i)

    def canon(target):
        t = target.strip().rsplit("/", 1)[-1].strip()
        return by_name.get(t) or lower.get(t.lower()) or (t if t in notes else t)
    return canon


def edges_of(nid, note, canon=lambda t: t):
    out = set()
    for rel in RELS:
        val = note["meta"].get(rel, [])
        for dst in val if isinstance(val, list) else [val]:
            if dst:
                out.add((canon(dst), rel))
    for dst in WIKI.findall(CODE_SPAN.sub("", note["body"])):
        out.add((canon(dst), "link"))
    return {(d, r) for d, r in out if d != nid}


def read_cost_rows():
    """Baris tabel COST.md (satu per turn). Baris yang bukan data, termasuk header, dilewati."""
    rows = []
    if not COST.exists():
        return rows
    for line in COST.read_text(encoding="utf-8").splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")] if line.startswith("|") else []
        if len(cells) not in (9, 10, 11, 12, 13) or not cells[3].isdigit():
            continue
        tid, ts, label, calls, baru, cache, output, baca, tulis, *rest = cells
        rows.append({"id": tid, "ts": ts, "label": label, "calls": int(calls), "baru": int(baru),
                     "cache": int(cache), "output": int(output),
                     "baca": [read_entry(x) for x in baca.split(",") if x.strip()],
                     "tulis": [x.strip() for x in tulis.split(",") if x.strip()],
                     "cari": [x.strip() for x in (rest[0] if rest else "").split(",") if x.strip()],
                     "mode": rest[1] if len(rest) > 1 else "",
                     "durasi": int(rest[2]) if len(rest) > 2 and rest[2].isdigit() else 0,
                     "alasan": rest[3] if len(rest) > 3 else ""})
    return rows


def read_entry(text):
    """'catatan:mode:token:jumlah' menjadi (id, mode, token, jumlah). Bagian setelah id boleh kosong."""
    p = text.strip().split(":")
    num = lambda i, d: int(p[i]) if len(p) > i and p[i].isdigit() else d
    return (p[0], p[1] if len(p) > 1 else "baca", num(2, 0), num(3, 1))


def read_users():
    """PENGGUNA.md: tabel kode, nama. Kode (2 sampai 4 huruf kapital) adalah pengenal pemilik di nama folder."""
    users = {}
    if PENGGUNA.exists():
        for line in PENGGUNA.read_text(encoding="utf-8").splitlines():
            m = re.match(rf"\|\s*({KODE})\s*\|\s*([^|]+?)\s*\|", line)
            if m:
                users[m.group(1)] = m.group(2)
    return users


def build():
    notes, errors = load_notes()
    canon = canon_of(notes)
    DB.parent.mkdir(exist_ok=True)
    tmp = DB.with_suffix(".tmp")
    tmp.unlink(missing_ok=True)
    con = sqlite3.connect(tmp)
    con.executescript("""
        CREATE TABLE nodes(id TEXT PRIMARY KEY, title TEXT, type TEXT, para TEXT, status TEXT,
                           source TEXT, updated TEXT, summary TEXT, path TEXT, chars INTEGER,
                           verified TEXT, hub TEXT, name TEXT);
        CREATE TABLE dim(id TEXT PRIMARY KEY, kind TEXT, label TEXT);
        CREATE TABLE edges(src TEXT, dst TEXT, rel TEXT, PRIMARY KEY(src, dst, rel));
        CREATE VIRTUAL TABLE fts USING fts5(id UNINDEXED, title, summary, body,
                                            tokenize='unicode61 remove_diacritics 2');
        CREATE TABLE turns(id TEXT PRIMARY KEY, ts TEXT, label TEXT, calls INTEGER,
                           baru INTEGER, cache INTEGER, output INTEGER, mode TEXT, durasi INTEGER, alasan TEXT);
        CREATE TABLE turn_node(turn TEXT, node TEXT, rel TEXT, mode TEXT, tok INTEGER, n INTEGER,
                               PRIMARY KEY(turn, node, rel, mode));
        CREATE TABLE turn_topic(turn TEXT, term TEXT, PRIMARY KEY(turn, term));
    """)
    for p in PARA_ORDER:  # simpul dimensi para selalu ada; tag dibuat sesuai pemakaian
        con.execute("INSERT INTO dim VALUES(?,?,?)", (f"para:{p}", "para", p))
    for nid, n in notes.items():
        m = n["meta"]
        title = m.get("title") or n["name"]
        con.execute("INSERT INTO nodes VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?)",
                    (nid, title, m.get("type", ""), m.get("para", ""), m.get("status", ""),
                     m.get("source", ""), m.get("updated", ""), m.get("summary", ""), n["path"], n["chars"],
                     m.get("verified", ""), m.get("hub", ""), n["name"]))
        con.execute("INSERT INTO fts VALUES(?,?,?,?)",
                    (nid, f"{title} {n['name']} {nid} {' '.join(n['tags'])}", m.get("summary", ""), n["body"]))
        for dst, rel in edges_of(nid, n, canon):
            con.execute("INSERT OR IGNORE INTO edges VALUES(?,?,?)", (nid, dst, rel))
        if m.get("para"):
            con.execute("INSERT OR IGNORE INTO edges VALUES(?,?,?)", (nid, f"para:{m['para']}", "in_para"))
        for tag in n["tags"]:
            con.execute("INSERT OR IGNORE INTO dim VALUES(?,?,?)", (f"tag:{tag}", "tag", tag))
            con.execute("INSERT OR IGNORE INTO edges VALUES(?,?,?)", (nid, f"tag:{tag}", "tagged"))
    for r in read_cost_rows():
        con.execute("INSERT OR REPLACE INTO turns VALUES(?,?,?,?,?,?,?,?,?,?)",
                    (r["id"], r["ts"], r["label"], r["calls"], r["baru"], r["cache"], r["output"], r["mode"], r["durasi"], r["alasan"]))
        for nid, mode, tokens, n in r["baca"]:
            con.execute("INSERT OR REPLACE INTO turn_node VALUES(?,?,?,?,?,?)", (r["id"], nid, "baca", mode, tokens, n))
        for nid in r["tulis"]:
            con.execute("INSERT OR REPLACE INTO turn_node VALUES(?,?,?,?,?,?)", (r["id"], nid, "tulis", "tulis", 0, 1))
        for term in r["cari"]:
            con.execute("INSERT OR IGNORE INTO turn_topic VALUES(?,?)", (r["id"], term))
    con.commit()
    con.close()
    tmp.replace(DB)
    return notes, errors


def connect():
    newest = max([p.stat().st_mtime for p in ROOT.rglob("*.md") if not skipped(p)]
                 + [Path(__file__).stat().st_mtime], default=0)
    if not DB.exists() or DB.stat().st_mtime < newest:
        build()
    return sqlite3.connect(DB)


def adjacency(con, dims=False):
    """Tetangga antar catatan. Relasi ke simpul para dan tag (in_para, tagged) hanya ikut bila dims: para menghubungkan
    ratusan catatan sekaligus, jadi telusur biasa tidak melewatinya."""
    ids = {r[0] for r in con.execute("SELECT id FROM nodes")}
    if dims:
        ids |= {r[0] for r in con.execute("SELECT id FROM dim")}
    adj = {}
    for s, d, r in con.execute("SELECT src, dst, rel FROM edges"):
        if s in ids and d in ids:
            adj.setdefault(s, []).append((d, r, "->"))
            adj.setdefault(d, []).append((s, r, "<-"))
    return adj


def bfs(adj, start, depth):
    seen = {start: (0, None)}
    queue = deque([start])
    while queue:
        cur = queue.popleft()
        dist = seen[cur][0]
        if dist == depth:
            continue
        for nb, rel, arrow in adj.get(cur, []):
            if nb not in seen:
                seen[nb] = (dist + 1, (cur, rel, arrow))
                queue.append(nb)
    return seen


def node(con, nid):
    """Catatan menurut node_id atau nama file (huruf besar kecil tidak dibedakan). Simpul dimensi (para:xxx, tag:xxx)
    dikembalikan sebagai catatan sintetis."""
    nid = " ".join(nid) if isinstance(nid, list) else nid
    nid = nid.strip().strip("\"'")
    d = con.execute("SELECT id, kind, label FROM dim WHERE id=?", (nid,)).fetchone()
    if d:
        n = con.execute("SELECT COUNT(*) FROM edges WHERE dst=?", (d[0],)).fetchone()[0]
        label = f"#{d[2]}" if d[1] == "tag" else f"para {d[2]}"
        return {"id": d[0], "name": label, "title": label, "type": d[1], "para": "", "status": "aktif", "source": "hasil",
                "summary": f"Simpul dimensi {label}: {n} catatan terhubung", "path": "", "chars": 0, "verified": ""}
    cols = "id, title, type, para, status, source, summary, path, chars, name, verified"
    row = None
    for where in ("id=?", "name=?", "lower(name)=lower(?)", "lower(id)=lower(?)"):
        row = con.execute(f"SELECT {cols} FROM nodes WHERE {where}", (nid,)).fetchone()
        if row:
            break
    if not row:
        sys.exit(f"catatan tidak ditemukan: {nid} (coba: brain.py find KATA)")
    return dict(zip(("id", "title", "type", "para", "status", "source", "summary", "path", "chars", "name", "verified"), row))


def tags_db(con, nid):
    return [r[0][4:] for r in con.execute("SELECT dst FROM edges WHERE src=? AND rel='tagged' ORDER BY dst", (nid,))]


def folder_of(path):
    """Folder P/A/R/I tingkat kedua, mis. 03-resources/R-5-MB. Kosong untuk berkas di luar pola."""
    parts = path.split("/")
    return "/".join(parts[:2]) if len(parts) >= 3 else ""


def brief_text(con, para=None, full=False):
    """Peta satu baris per catatan, diberi kode folder (pemilik). Isi satu folder P/A/R disembunyikan di balik
    ringkasannya (hub: ya) kecuali full, supaya peta tidak membengkak; ringkasan menampilkan jumlah isinya."""
    rows = con.execute("SELECT id, para, status, summary, chars, hub, path, name FROM nodes").fetchall()
    rows.sort(key=lambda r: [int(x) if x.isdigit() else x for x in re.split(r"(\d+)", r[6])])  # R-2 sebelum R-10
    hubs = {folder_of(r[6]): r[0] for r in rows if r[5] == "ya" and r[6].count("/") == 2}
    count = {}
    for r in rows:
        f = folder_of(r[6])
        if f in hubs and r[0] != hubs[f]:
            count[hubs[f]] = count.get(hubs[f], 0) + 1
    lines, hidden = [], 0
    for p in PARA_ORDER:
        group = [r for r in rows if r[1] == p and (para in (None, p))]
        if not group:
            continue
        lines.append(f"## {p}")
        for nid, _, status, summary, chars, hub, path, name in group:
            f = folder_of(path)
            if not full and f in hubs and nid != hubs[f]:
                hidden += 1
                continue
            flag = "" if status in ("aktif", "final") else f" [{status}]"
            code = f"[{f.split('/')[-1]}] " if f else ""
            extra = f" (ringkasan, {count.get(nid, 0)} isi)" if nid in count and not full else ""
            lines.append(f"{code}{name}{flag}{extra} ~{tok(chars)}t: {summary}")
    if hidden:
        lines.append(f"\n({hidden} catatan isi folder disembunyikan: brain.py ctx RINGKASAN untuk isinya, brief --all untuk semua)")
    return "\n".join(lines)


def ctx_text(con, adj, nid, depth):
    seen = bfs(adj, nid, depth)
    lines = []
    for cur, (dist, via) in sorted(seen.items(), key=lambda kv: (kv[1][0], kv[0])):
        n = node(con, cur)
        tag = f"{n['type']}/{n['status']}/{n['source']}"
        head = f"[{dist}] {n['name']} ({tag}, ~{tok(n['chars'])}t)"
        if via:
            head += f" {via[2]}{via[1]} {node(con, via[0])['name']}"
        lines.append(f"{head}\n    {n['summary']}")
        if dist == 0 and not cur.startswith(("para:", "tag:")):
            tags = tags_db(con, cur)
            lines.append(f"    node_id {cur}; para {n['para']}" + (f"; tag {' '.join('#' + t for t in tags)}" if tags else ""))
    return "\n".join(lines)


def section(body, name):
    m = re.search(rf"^##\s+{re.escape(name)}\b.*$", body, re.M | re.I)
    if not m:
        return None
    rest = body[m.end():]
    nxt = re.search(r"^##\s", rest, re.M)
    return (m.group(0) + (rest[:nxt.start()] if nxt else rest)).strip()


def cmd_build(_):
    notes, errors = build()
    print(f"{len(notes)} catatan, {DB.relative_to(ROOT)} dibangun")
    for e in errors:
        print("ERROR", e)
    return 1 if errors else 0


def cmd_brief(a):
    con = connect()
    text = brief_text(con, a.para, a.all)
    print(text)
    print(f"\n(~{tok(len(text))} token. ~Nt per catatan = perkiraan token bila dibaca penuh)")


def cmd_ctx(a):
    con = connect()
    n = node(con, a.id)
    text = ctx_text(con, adjacency(con, a.dimensi), n["id"], a.depth)
    print(text)
    print(f"\n(~{tok(len(text))} token. Isi penuh: brain.py read {n['name']})")


def cmd_read(a):
    con = connect()
    n = node(con, a.id)
    path = (ROOT / n["path"]).resolve()
    if not path.is_relative_to(ROOT):
        sys.exit("path di luar vault")
    _, body = parse(path.read_text(encoding="utf-8"))
    name = "Inti" if a.inti else a.section
    if name:
        sec = section(body, name)
        if sec is None:
            sys.exit(f"bagian '{name}' tidak ada di {n['name']}")
        print(f"# {n['title']} ({n['name']}), ~{tok(len(sec))} token dari ~{tok(n['chars'])} penuh\n{n['summary']}\n\n{sec}")
    else:
        print(f"# {n['title']} ({n['name']}), ~{tok(n['chars'])} token\n\n{body}")


def cmd_find(a):
    con = connect()
    terms = re.findall(r"\w+", " ".join(a.words))
    if not terms:
        sys.exit("kata kunci kosong")
    query = " ".join(f'"{t}"*' for t in terms)
    rows = con.execute(
        "SELECT id, snippet(fts, 3, '<<', '>>', '...', 14) FROM fts WHERE fts MATCH ? "
        "ORDER BY bm25(fts, 0.0, 5.0, 3.0, 1.0) LIMIT ?", (query, a.limit)).fetchall()
    if not rows:
        print("tidak ada hasil")
    for nid, snip in rows:
        n = node(con, nid)
        print(f"{n['name']}: {n['summary']}\n    {snip.strip()}")


MAX_INTI = 900  # karakter Inti per catatan pada jalur tanya; Inti lebih panjang dipotong di tanya (kecilkan biaya, pertaruhannya ada bagian yang tidak tampil)


STOP = {"apa", "apakah", "dan", "atau", "yang", "beda", "bedanya", "siapa", "bagaimana", "berperan", "dengan",
        "untuk", "di", "ke", "dari", "itu", "ini", "saja", "cara", "jelaskan", "dalam", "adalah", "dapat"}


def fts_ids(con, terms, limit):
    """Catatan teratas dari FTS. Kata tanya dibuang dulu. Urutan: makin banyak kata yang cocok di judul atau ringkasan,
    makin atas; lalu makin banyak kata yang cocok di seluruh isi; lalu skor bm25. Dulu hanya skor bm25, sehingga catatan
    yang sekadar sering menyebut kata bisa mengalahkan catatan yang judulnya memuat dua kata tanya (lihat _uji/golden-tanya.json)."""
    terms = [t for t in terms if t.lower() not in STOP] or terms
    query = " OR ".join(f'"{t}"*' for t in terms)
    pool = [r[0] for r in con.execute(
        "SELECT id FROM fts WHERE fts MATCH ? ORDER BY bm25(fts, 0.0, 5.0, 3.0, 1.0) LIMIT 200", (query,))]
    if not pool:
        return []
    judul = {t: {r[0] for r in con.execute("SELECT id FROM fts WHERE fts MATCH ? LIMIT 1000", (f'{{title summary}} : "{t}"*',))}
             for t in terms}
    isi = {t: {r[0] for r in con.execute("SELECT id FROM fts WHERE fts MATCH ? LIMIT 1000", (f'"{t}"*',))} for t in terms}
    urut = {nid: k for k, nid in enumerate(pool)}
    pool.sort(key=lambda i: (-sum(i in judul[t] for t in terms), -sum(i in isi[t] for t in terms), urut[i]))
    return pool[:limit]


def cmd_tanya(a):
    """Jalur graf dulu: catatan teratas dari FTS, masing-masing dengan Inti dan tetangga langsungnya, dalam satu keluaran.
    Dokumen penuh tidak dibaca di sini; bila jawabannya belum ada, baru buka bagian yang ditunjuk."""
    con = connect()
    terms = re.findall(r"\w+", " ".join(a.words))
    if not terms:
        sys.exit("kata kunci kosong")
    hits = fts_ids(con, terms, a.limit)
    if not hits:
        print("tidak ada di graf. Cari simpul terdekat dengan brain.py find KATA, lalu baca bagian yang diperlukan saja.")
        return 1
    adj = adjacency(con)
    out = []
    for nid in hits:
        n = node(con, nid)
        body = parse((ROOT / n["path"]).read_text(encoding="utf-8"))[1]
        inti = (section(body, "Inti") or "").replace("## Inti", "", 1).strip()
        if len(inti) > MAX_INTI:
            inti = inti[:MAX_INTI].rstrip() + " ..."
        nb = [f"{arrow}{rel} {node(con, d)['name']}" for d, rel, arrow in adj.get(nid, [])
              if not d.startswith(("para:", "tag:"))]
        belum = " [belum diverifikasi]" if str(n["verified"] or "") == "belum" else ""
        out.append(f"[{n['name']}]{belum} ({n['type']}/{n['status']}/{n['source']}) {n['summary']}\n"
                   f"    {inti or '(tanpa Inti)'}\n    tetangga: {', '.join(nb[:6]) or '-'}")
    text = "\n\n".join(out)
    print(text)
    print(f"\n(~{tok(len(text))} token. Dokumen penuh hanya bila Inti tidak cukup: brain.py read NAMA --section BAGIAN)")


def cmd_path(a):
    con = connect()
    a.a, a.b = node(con, a.a)["id"], node(con, a.b)["id"]
    adj = adjacency(con, a.dimensi)
    parent = {a.a: None}
    queue = deque([a.a])
    while queue:
        cur = queue.popleft()
        if cur == a.b:
            break
        for nb, rel, arrow in adj.get(cur, []):
            if nb not in parent:
                parent[nb] = (cur, rel, arrow)
                queue.append(nb)
    if a.b not in parent:
        print("tidak ada jalur")
        return 1
    chain, cur = [], a.b
    while parent[cur]:
        prev, rel, arrow = parent[cur]
        chain.append(f"{node(con, prev)['name']} {arrow}{rel} {node(con, cur)['name']}")
        cur = prev
    print("\n".join(reversed(chain)) or f"{node(con, a.a)['name']} (sama)")


def cmd_tag(a):
    """Tag dimensi: tanpa argumen daftar tag dan jumlah catatannya; dengan TAG daftar catatannya."""
    con = connect()
    if not a.tag:
        rows = con.execute("SELECT d.label, COUNT(e.src) FROM dim d LEFT JOIN edges e ON e.dst = d.id AND e.rel='tagged' "
                           "WHERE d.kind='tag' GROUP BY d.id ORDER BY 2 DESC, 1").fetchall()
        print("\n".join(f"#{t}\t{c}" for t, c in rows) or "belum ada tag")
        return
    tag = a.tag.lstrip("#").lower()
    rows = con.execute("SELECT n.name, n.summary FROM edges e JOIN nodes n ON n.id = e.src "
                       "WHERE e.dst=? AND e.rel='tagged' ORDER BY n.path", (f"tag:{tag}",)).fetchall()
    print("\n".join(f"{n}: {s}" for n, s in rows) or f"tidak ada catatan bertag #{tag}")


def check_structure(notes, canon, errors, warns):
    """Aturan folder PARA: P-n-KODE, A-n-KODE, R-n-KODE, I-KODE-timestamp; tanpa file lepas; satu ringkasan per folder."""
    users, folders = read_users(), []
    for top, para in PARA_DIR.items():
        d = ROOT / top
        if not d.is_dir():
            continue
        for c in sorted(d.iterdir()):
            if c.name.startswith((".", "_")):
                continue
            if c.is_file():
                if c.suffix == ".md":
                    errors.append(f"{top}/{c.name}: file lepas, taruh di dalam folder berpola {POLA[para]}")
                continue
            if not FOLDER_PAT[para].fullmatch(c.name):
                errors.append(f"{top}/{c.name}: nama folder harus berpola {POLA[para]}")
                continue
            code = re.match(rf"[PARI]-(?:\d+-)?({KODE})", c.name).group(1)
            if code not in users:
                errors.append(f"{top}/{c.name}: kode {code} belum terdaftar di PENGGUNA.md (brain.py pengguna)")
            if para != "inbox" and not c.name.startswith("I-"):
                folders.append(f"{top}/{c.name}")
    groups = {}
    for nid, n in notes.items():
        f = folder_of(n["path"])
        if f:
            groups.setdefault(f, []).append(nid)
    for f in folders:
        if f not in groups:
            errors.append(f"{f}: folder tanpa catatan, minimal harus ada satu ringkasan (hub: ya)")
    for f in folders:
        members = groups.get(f, [])
        if not members:
            continue
        hubs = [i for i in members if notes[i]["meta"].get("hub") == "ya" and notes[i]["path"].count("/") == 2]
        if len(hubs) != 1:
            errors.append(f"{f}: harus tepat satu ringkasan (hub: ya) di tingkat folder, ditemukan {len(hubs)}")
            continue
        linked = {d for d, _ in edges_of(hubs[0], notes[hubs[0]], canon)}
        for i in sorted(set(members) - {hubs[0]} - linked):
            warns.append(f"{notes[i]['name']}: tidak ditautkan dari ringkasan {notes[hubs[0]]['name']} (taruh tautan di kalimat ringkasannya)")


def check_hubs_listed(notes, warns):
    """Tiap ringkasan folder resource terdaftar di Peta skillset (router), supaya skillset baru tidak tak terlihat."""
    peta = ROOT / "_panduan" / "Peta skillset.md"
    if not peta.exists():
        return
    text = peta.read_text(encoding="utf-8")
    for n in notes.values():
        if n["meta"]["para"] == "resource" and n["meta"].get("hub") == "ya" and n["path"].count("/") == 2 and n["name"] not in text:
            warns.append(f"{n['name']}: ringkasan resource belum terdaftar di _panduan/Peta skillset.md (tambah baris di tabel hub)")


def cmd_check(_):
    notes, errors = load_notes()
    canon = canon_of(notes)
    warns, ids, linked, lowers = [], set(notes), set(), {}
    tag_use, unverified, inti_panjang = {}, [], []
    for nid, n in notes.items():
        m, name = n["meta"], n["name"]
        if lowers.setdefault(name.lower(), name) != name:
            errors.append(f"nama bentrok beda huruf besar kecil: {name} dan {lowers[name.lower()]}")
        if NAME_BAD.search(name) or name != name.strip():
            errors.append(f"{name}: nama file memuat karakter terlarang (\\ / : * ? \" < > | # [ ] ^ , ;)")
        if len(name) > MAX_NAME:
            warns.append(f"{name}: nama file {len(name)} karakter (maks {MAX_NAME}), pendekkan")
        if not m["para"]:
            errors.append(f"{name}: di luar folder PARA ({n['path']})")
        for k in REQUIRED:
            if not m.get(k):
                errors.append(f"{name}: field '{k}' kosong" + (" (jalankan brain.py sinkron)" if k.startswith("node_") else ""))
        if m.get("node_id") and not NODE_ID.fullmatch(m["node_id"]):
            errors.append(f"{name}: node_id '{m['node_id']}' harus huruf kecil, angka, dan tanda hubung")
        if m.get("node_para") and m["para"] and m["node_para"] != m["para"]:
            errors.append(f"{name}: node_para '{m['node_para']}' tidak cocok dengan folder ({m['para']}); jalankan brain.py sinkron")
        first = n["body"].split("\n", 1)[0].strip()
        if re.match(r"#[^\s#]", first) and not TAG_LINE.fullmatch(first):
            errors.append(f"{name}: baris tag tidak valid '{first[:40]}' (hashtag huruf kecil, angka, tanda hubung, dipisah spasi)")
        if len(n["tags"]) > MAX_TAGS:
            errors.append(f"{name}: {len(n['tags'])} tag, maksimal {MAX_TAGS} (tag menjelaskan dimensi, bukan kategori)")
        if len(set(n["tags"])) != len(n["tags"]):
            errors.append(f"{name}: tag ganda")
        for t in set(n["tags"]):
            tag_use[t] = tag_use.get(t, 0) + 1
        for k, allowed in (("type", TYPES), ("status", STATUS), ("source", SOURCES)):
            if m.get(k) and m[k] not in allowed:
                errors.append(f"{name}: {k}='{m[k]}' tidak valid ({', '.join(sorted(allowed))})")
        try:
            date.fromisoformat(m.get("updated", ""))
        except ValueError:
            errors.append(f"{name}: updated bukan tanggal ISO")
        if m.get("hub") and m["hub"] != "ya":
            errors.append(f"{name}: hub='{m['hub']}' tidak valid (hanya 'ya')")
        v = m.get("verified", "")
        if m.get("type") in VERIFIED_TYPES and not v:
            errors.append(f"{name}: field 'verified' kosong (tanggal ISO, atau 'belum')")
        elif v == "belum":
            unverified.append(name)
        elif v:
            try:
                age = (date.today() - date.fromisoformat(v)).days
                if age > STALE_DAYS:
                    warns.append(f"{name}: verified {v} sudah {age} hari (batas {STALE_DAYS}), cek ulang ke sumber resmi")
            except ValueError:
                errors.append(f"{name}: verified bukan tanggal ISO atau 'belum'")
        if len(m.get("summary", "")) > MAX_SUMMARY:
            warns.append(f"{name}: summary {len(m['summary'])} karakter (maks {MAX_SUMMARY})")
        inti = (section(n["body"], "Inti") or "").replace("## Inti", "", 1).strip()
        if not re.search(r"^##\s+Inti\b", n["body"], re.M):
            warns.append(f"{name}: tidak ada bagian '## Inti'")
        elif not inti:
            warns.append(f"{name}: bagian '## Inti' kosong")
        elif len(inti) > MAX_INTI:
            inti_panjang.append(name)
        if m["para"] == "project" and m.get("hub") == "ya":
            check_project(nid, n, errors, warns)
        if m["para"] == "area" and m.get("hub") == "ya" and not section(n["body"], "Tanggung jawab"):
            warns.append(f"{name}: ringkasan area tanpa bagian '## Tanggung jawab'")
        for dst, rel in edges_of(nid, n, canon):
            if dst not in ids:
                errors.append(f"{name}: link putus {rel} -> {dst}")
            else:
                linked.update((nid, dst))
    check_structure(notes, canon, errors, warns)
    check_hubs_listed(notes, warns)
    for nid in sorted(ids - linked):
        warns.append(f"{notes[nid]['name']}: yatim (tidak ada link masuk maupun keluar)")
    stale = {x for r in read_cost_rows() for x in [b[0] for b in r["baca"]] + r["tulis"]} - ids
    for nid in sorted(stale):
        warns.append(f"COST.md: catatan '{nid}' tidak ada lagi di graf (dihapus atau node_id-nya diganti)")
    for tag, n in sorted(tag_use.items()):
        if len(notes) >= 20 and n / len(notes) > TAG_COMMON:
            warns.append(f"tag #{tag} dipakai di {n} dari {len(notes)} catatan: itu kategori, bukan dimensi; ganti dengan tag yang lebih spesifik")
    for w in warns:
        print("WARN ", w)
    for e in errors:
        print("ERROR", e)
    if unverified:
        print(f"INFO  {len(unverified)} catatan belum diverifikasi ke sumber resmi (verified: belum): brain.py verifikasi untuk daftarnya")
    if inti_panjang:
        print(f"INFO  {len(inti_panjang)} catatan punya Inti lebih dari {MAX_INTI} karakter; jalur tanya memotongnya (padatkan Inti, RULES H25)")
    print(f"{len(notes)} catatan, {len(errors)} error, {len(warns)} peringatan")
    return 1 if errors else 0


def cmd_verifikasi(_):
    """Daftar catatan berstatus verified: belum, dipisah dari check supaya peringatan lain tidak tenggelam."""
    notes, _ = load_notes()
    todo = sorted(n["name"] for n in notes.values() if n["meta"].get("verified") == "belum")
    for name in todo:
        print(name)
    print(f"{len(todo)} catatan belum diverifikasi ke sumber resmi")


def check_project(nid, n, errors, warns):
    """Proyek berjangka dan bertujuan jelas. Yang belum jelas berstatus draf (belum menjadi proyek)."""
    m, name = n["meta"], n["name"]
    if m.get("status") == "aktif":
        try:
            start, end = date.fromisoformat(m.get("mulai", "")), date.fromisoformat(m.get("selesai", ""))
        except ValueError:
            errors.append(f"{name}: proyek aktif wajib punya mulai dan selesai (tanggal ISO); belum jelas berarti status draf")
            return
        if end < start:
            errors.append(f"{name}: selesai {end} lebih awal dari mulai {start}")
        elif end < date.today():
            warns.append(f"{name}: tenggat {end} sudah lewat, perpanjang atau arsipkan (brain.py arsip)")
    for need in ("Tujuan", "Ruang lingkup"):
        if not section(n["body"], need):
            warns.append(f"{name}: ringkasan proyek tanpa bagian '## {need}'")


def cmd_stats(_):
    notes, _ = build()
    con = connect()
    adj = adjacency(con)
    total = sum(n["chars"] for n in notes.values())
    brief = len(brief_text(con))
    ctx1 = [len(ctx_text(con, adj, i, 1)) for i in notes]
    inti = [len(section(n["body"], "Inti") or "") + len(n["meta"].get("summary", "")) for n in notes.values()]
    avg = lambda xs: sum(xs) / len(xs)
    rows = [("Seluruh vault dibaca mentah", total), ("brief (peta semua catatan)", brief),
            ("ctx -d 1 (rata-rata)", avg(ctx1)), ("read --inti (rata-rata)", avg(inti)),
            ("read penuh (rata-rata)", total / len(notes))]
    print(f"{len(notes)} catatan, {con.execute('SELECT COUNT(*) FROM edges').fetchone()[0]} edge")
    for label, chars in rows:
        print(f"{label:34} ~{tok(chars):>6} token")
    print(f"\nPerkiraan kasar (karakter / 3,5). Hemat: brief + 1 ctx + 2 inti sekitar "
          f"{tok(brief + avg(ctx1) + 2 * avg(inti))} token lawan {tok(total)} token mentah.")


def cmd_pengguna(a):
    users = read_users()
    if a.saya is not None:
        if a.saya == "?":
            kode = IDENTITAS.read_text(encoding="utf-8").strip() if IDENTITAS.exists() else ""
            print(f"{kode}\t{users[kode]}" if kode in users else "belum diketahui: tanyakan nama pengguna (RULES H20)")
            return
        if a.saya not in users:
            sys.exit(f"kode {a.saya} belum terdaftar: brain.py pengguna {a.saya} \"Nama Lengkap\"")
        IDENTITAS.write_text(a.saya + "\n", encoding="utf-8")
        print(f"pengguna mesin ini: {a.saya} = {users[a.saya]}")
        return
    if not a.kode:
        for k, v in users.items():
            print(f"{k}\t{v}")
        if not users:
            print("belum ada pengguna terdaftar")
        return
    nama = " ".join(a.nama).strip()
    if not re.fullmatch(KODE, a.kode):
        sys.exit("kode harus 2 sampai 4 huruf kapital A-Z (mis. MB; bila bentrok MAR atau BAH)")
    if a.kode in users:
        sys.exit(f"kode {a.kode} sudah dipakai {users[a.kode]}")
    if not nama or "|" in nama:
        sys.exit("nama kosong atau memuat '|'")
    if not PENGGUNA.exists():
        PENGGUNA.write_text("# Pengguna terdaftar\n\n| Kode | Nama | Sejak |\n|---|---|---|\n", encoding="utf-8")
    text = PENGGUNA.read_text(encoding="utf-8")
    PENGGUNA.write_text(text.rstrip("\n") + f"\n| {a.kode} | {nama} | {date.today().isoformat()} |\n", encoding="utf-8")
    IDENTITAS.write_text(a.kode + "\n", encoding="utf-8")
    print(f"terdaftar: {a.kode} = {nama} (juga jadi pengguna mesin ini)")


def slug(name):
    """node_id dari nama file: huruf kecil ASCII, angka, tanda hubung."""
    s = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s[:60].rstrip("-") or "catatan"


def unique_id(base, taken):
    cand, i = base, 2
    while cand in taken:
        cand, i = f"{base}-{i}", i + 1
    return cand


def sync_notes():
    """Isi node_id yang kosong (slug dari nama file, unik) dan selaraskan node_para dengan folder, di frontmatter
    tiap catatan. Mengembalikan daftar berkas yang diubah."""
    notes, _ = load_notes()
    taken = {i for i in notes}  # kunci yang valid; yang kosong atau tak valid memakai nama file dan akan diganti
    changed = []
    for n in notes.values():
        path = ROOT / n["path"]
        text = path.read_text(encoding="utf-8")
        end = text.find("\n---", 4)
        keep = [l for l in text[4:end].splitlines() if not re.match(r"node_(id|para):", l)]
        cur = n["meta"].get("node_id", "")
        nid = cur if cur and NODE_ID.fullmatch(cur) else unique_id(slug(n["name"]), taken)
        taken.add(nid)
        new = "---\n" + "\n".join([f"node_id: {nid}", f"node_para: {n['meta']['para']}"] + keep) + text[end:]
        if new != text:
            path.write_text(new, encoding="utf-8", newline="\n")
            changed.append(n["path"])
    return changed


def cmd_sinkron(_):
    changed = sync_notes()
    print(f"{len(changed)} catatan diselaraskan (node_id terisi, node_para sesuai folder)")


def next_number(letter, kode):
    """Nomor berikutnya per jenis dan per pemilik. Folder di arsip ikut dihitung: nomor tidak dipakai ulang."""
    top = 0
    for t in ("01-projects", "02-areas", "03-resources", "04-archives"):
        if (ROOT / t).is_dir():
            for c in (ROOT / t).iterdir():
                m = re.fullmatch(rf"{letter}-(\d+)-{kode}", c.name)
                if m:
                    top = max(top, int(m.group(1)))
    return top + 1


def cmd_baru(a):
    if a.kode not in read_users():
        sys.exit(f"kode {a.kode} belum terdaftar: brain.py pengguna {a.kode} \"Nama Lengkap\"")
    nama = " ".join(a.nama).strip()
    if not nama or NAME_BAD.search(nama) or len(nama) > MAX_NAME:
        sys.exit("nama kosong, terlalu panjang, atau memuat karakter terlarang (\\ / : * ? \" < > | # [ ] ^ , ;)")
    notes, _ = load_notes()
    today = date.today().isoformat()
    if a.jenis == "capture":
        folder = ROOT / "00-inbox" / f"I-{a.kode}-{datetime.now():%Y%m%d-%H%M}"
        name, tpl = f"{today} {nama}", "capture.md"
    else:
        letter, top, tpl = BARU[a.jenis]
        folder, name = ROOT / top / f"{letter}-{next_number(letter, a.kode)}-{a.kode}", nama
    target = folder / f"{name}.md"
    if any(i.lower() == name.lower() for i in notes):
        hit = next(n["path"] for i, n in notes.items() if i.lower() == name.lower())
        sys.exit(f"nama sudah dipakai: {hit} (capture hari ini: tambahkan ke berkas itu, jangan buat baru)")
    if folder.exists():
        sys.exit(f"{folder.relative_to(ROOT).as_posix()} sudah ada (menit yang sama): tunggu semenit, atau tambahkan ke capture itu")
    folder.mkdir(parents=True)
    taken = set(notes)
    para = "inbox" if a.jenis == "capture" else {"proyek": "project", "area": "area", "resource": "resource"}[a.jenis]
    text = ((TEMPLATES / tpl).read_text(encoding="utf-8").replace("{{NAMA}}", nama).replace("{{TANGGAL}}", today)
            .replace("{{NODE_ID}}", unique_id(slug(name), taken)).replace("{{NODE_PARA}}", para))
    target.write_text(text, encoding="utf-8", newline="\n")
    print(target.relative_to(ROOT).as_posix())


def cmd_arsip(a):
    src = next((ROOT / t / a.folder for t in ("00-inbox", "01-projects", "02-areas", "03-resources")
                if (ROOT / t / a.folder).is_dir()), None)
    if src is None:
        sys.exit(f"folder {a.folder} tidak ada di 00-inbox, 01-projects, 02-areas, atau 03-resources")
    dst = ROOT / "04-archives" / a.folder
    if dst.exists():
        sys.exit(f"{dst.relative_to(ROOT).as_posix()} sudah ada")
    notes, _ = load_notes()
    canon = canon_of(notes)
    inside = {i for i, n in notes.items() if n["path"].startswith(src.relative_to(ROOT).as_posix() + "/")}
    outside = sorted({i for i, n in notes.items() if i not in inside
                      for d, _ in edges_of(i, n, canon) if d in inside})
    (ROOT / "04-archives").mkdir(exist_ok=True)
    shutil.move(str(src), str(dst))
    print(f"dipindah utuh: {src.relative_to(ROOT).as_posix()} -> {dst.relative_to(ROOT).as_posix()}")
    print(f"node_para diselaraskan ke archive di {len(sync_notes())} catatan")
    if outside:
        print(f"{len(outside)} catatan di luar folder masih menautkannya (tautan tetap valid, tinjau relevansinya): "
              + ", ".join(outside[:8]) + (" ..." if len(outside) > 8 else ""))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("build").set_defaults(fn=cmd_build)
    p = sub.add_parser("brief"); p.add_argument("--para", choices=PARA_ORDER)
    p.add_argument("--all", action="store_true", help="tampilkan juga isi folder"); p.set_defaults(fn=cmd_brief)
    p = sub.add_parser("ctx"); p.add_argument("id", nargs="+"); p.add_argument("-d", "--depth", type=int, default=1)
    p.add_argument("--dimensi", action="store_true", help="telusuri juga lewat simpul para dan tag"); p.set_defaults(fn=cmd_ctx)
    p = sub.add_parser("read"); p.add_argument("id", nargs="+"); g = p.add_mutually_exclusive_group()
    g.add_argument("--inti", action="store_true"); g.add_argument("--section"); p.set_defaults(fn=cmd_read)
    p = sub.add_parser("find"); p.add_argument("words", nargs="+"); p.add_argument("--limit", type=int, default=8); p.set_defaults(fn=cmd_find)
    p = sub.add_parser("tanya"); p.add_argument("words", nargs="+"); p.add_argument("--limit", type=int, default=3); p.set_defaults(fn=cmd_tanya)
    p = sub.add_parser("path"); p.add_argument("a"); p.add_argument("b")
    p.add_argument("--dimensi", action="store_true", help="boleh lewat simpul para dan tag"); p.set_defaults(fn=cmd_path)
    p = sub.add_parser("tag"); p.add_argument("tag", nargs="?"); p.set_defaults(fn=cmd_tag)
    sub.add_parser("sinkron").set_defaults(fn=cmd_sinkron)
    sub.add_parser("check").set_defaults(fn=cmd_check)
    sub.add_parser("verifikasi").set_defaults(fn=cmd_verifikasi)
    sub.add_parser("stats").set_defaults(fn=cmd_stats)
    p = sub.add_parser("pengguna"); p.add_argument("--saya", nargs="?", const="?"); p.add_argument("kode", nargs="?"); p.add_argument("nama", nargs="*"); p.set_defaults(fn=cmd_pengguna)
    p = sub.add_parser("baru"); p.add_argument("jenis", choices=["proyek", "area", "resource", "capture"])
    p.add_argument("kode"); p.add_argument("nama", nargs="+"); p.set_defaults(fn=cmd_baru)
    p = sub.add_parser("arsip"); p.add_argument("folder"); p.set_defaults(fn=cmd_arsip)
    args = ap.parse_args()
    sys.exit(args.fn(args) or 0)


if __name__ == "__main__":
    main()
