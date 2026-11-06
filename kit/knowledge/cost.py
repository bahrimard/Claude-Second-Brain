#!/usr/bin/env python3
"""Biaya token per pertanyaan dan per catatan, dicatat di COST.md dan dihubungkan ke graf (stdlib saja, tanpa jaringan).

  cost.py sync [--hook] [--dari FOLDER ...]  baca transkrip sesi, perbarui COST.md. Folder vault dicari otomatis;
                                         --dari menambah folder proyek lain (sesi native, tanpa vault)
  cost.py top [-n N] [--by KUNCI]        pertanyaan termahal (bobot|baru|cache|output|calls)
  cost.py nodes [-n N] [--by KUNCI]      catatan paling banyak makan token baca (tok|baca|eskal|ukuran)
  cost.py node ID                        turn yang menyentuh satu catatan, dengan mode bacanya
  cost.py topik [KATA] [-n N]            kata pencarian (brain.py find) lawan catatan yang dibaca sesudahnya
  cost.py summary                        total, per hari, per modus, per alasan, dan per sesi

Sumber: ~/.claude/projects/<folder proyek>/*.jsonl. Token per pertanyaan angka nyata dari API. Token baca per
catatan adalah PERKIRAAN (karakter hasil tool / 3,5), karena API tidak memberi angka per tool call.
Yang disalin hanya angka, waktu, id catatan, kata pencarian, dan label pertanyaan (80 karakter, disamarkan).
COST.md adalah sumbernya, tabel turns, turn_node, dan turn_topic di graph/brain.db dibangun darinya oleh brain.py.
"""
import argparse
import json
import re
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # supaya jalan juga dengan python3 -I
import brain

# Asumsi rasio harga (cache baca ~0,1x, output ~5x masukan), BUKAN tarif resmi. Ubah di sini bila berbeda.
W_BARU, W_CACHE, W_OUT = 1.0, 0.1, 5.0
BOBOT = f"(baru * {W_BARU} + cache * {W_CACHE} + output * {W_OUT})"
LABEL_MAX = 80
BRAIN = re.compile(r"brain\.py\s+(read|ctx)\s+(.+?)(?=\s+--?[a-z]|\s*[|;&\n]|\s*$)([^|;&\n]*)")
FIND = re.compile(r"brain\.py\s+find\s+([^|;&\n]*)")
WRITERS = ("Edit", "Write", "NotebookEdit")
BRAIN_VERB = re.compile(r"brain\.py\s+(\w+)")
BACA_VERBA = ("tanya", "read", "ctx", "find", "brief", "path")
HEADER = """# COST: pemakaian token per pertanyaan

Dibuat otomatis oleh `python3 knowledge/cost.py sync` dari transkrip sesi. Jangan diedit tangan dan jangan dibaca mentah: pakai `cost.py top`, `nodes`, `node ID`, `topik`.

- **turn**: satu pertanyaan pemilik proyek sampai jawaban selesai (id sesi-urutan). **panggilan**: jumlah panggilan API di turn itu, tiap tool call menambah satu.
- **baru**: token masukan baru (input + tulis cache). **cache_baca**: token yang dibaca ulang dari cache (murah). **output**: token keluaran, termasuk thinking. Ketiganya angka nyata dari API.
- **dibaca**: `catatan:mode:token:jumlah`. Mode: `ctx`, `inti`, `bagian`, `penuh` (lewat brain.py), `mentah` (tool Read langsung, melewati graf), `sebut` (hanya disebut di perintah, token 0). Token adalah PERKIRAAN (karakter hasil tool / 3,5).
- **ditulis**: catatan yang diubah. **cari**: kata yang dicari lewat `brain.py find` di turn itu.
- Peringkat memakai bobot asumsi (bukan tarif resmi): baru x 1 + cache_baca x 0,1 + output x 5. Ubah di `cost.py`.
- **modus**: `sb+graf` = turn menjalankan brain.py; `sb` = di dalam vault tetapi tanpa brain.py (baca mentah atau tanpa baca); `native` = sesi di folder di luar vault (diambil lewat `sync --dari`). Ditentukan dari folder transkrip dan perintah yang dijalankan, bukan dari isi percakapan.
- **alasan**: jejak perilaku yang terekam di turn, BUKAN alasan yang dinyatakan Claude. `graf:verba,...` = perintah brain.py yang dipakai, berurutan. `mulai-bukan-tanya` = jalur graf tidak dimulai dari `tanya` (melanggar H1). `mentah:N` = N catatan dibaca lewat Read (H1: hanya untuk verifikasi). `cari-mentah` = Grep/Glob ke knowledge tanpa brain.py. `tanpa-baca` = sb tanpa membaca catatan. `luar-vault` = native. Alasan kosong = tidak ada jejak khusus.
- Turn terakhir bisa belum final sampai sync berikutnya. Subagen dan sesi di luar folder proyek tidak tercatat.
- Label pertanyaan dipotong 80 karakter dan disamarkan (email, token panjang). Jangan menaruh secret di prompt."""


def slug_of(folder):
    return re.sub(r"[^A-Za-z0-9]", "-", str(folder))


def project_dir(folder):
    return Path.home() / ".claude" / "projects" / slug_of(folder)


def vault_project_dirs():
    """Folder transkrip vault. Sesi bisa dibuka dari folder knowledge itu sendiri (kwd kit/knowledge) atau dari folder
    proyek di atasnya (mis. proyek/kit/knowledge), jadi keduanya dibaca: folder vault, plus folder induk terdekat yang punya transkrip."""
    dirs = [project_dir(brain.ROOT)]
    for anc in [brain.ROOT.parent, *brain.ROOT.parent.parents]:
        d = project_dir(anc)
        if d.is_dir() and any(d.glob("*.jsonl")):
            dirs.append(d)
            break
    return [d for d in dirs if d.is_dir()]


def label(text):
    text = re.sub(r"<system-reminder>.*?</system-reminder>", " ", text, flags=re.S)
    text = re.sub(r'@"[^"]*"', " ", text)
    text = re.sub(r"[\w.+-]+@[\w-]+\.[\w.-]+", "[email]", text)
    text = re.sub(r"\b[A-Za-z0-9_\-]{24,}\b", "[panjang]", text)
    text = " ".join(text.replace("|", "/").split())
    return text if len(text) <= LABEL_MAX else text[:LABEL_MAX - 1] + "…"


def human_text(o):
    """Teks prompt, atau None bila bukan prompt (mis. hasil tool). Prompt dari pengguna punya origin 'human'; prompt
    yang dikirim sesi lain lewat start_session tidak punya origin, dan dianggap prompt bila tidak berawalan '<' (tag sistem)."""
    if o.get("type") != "user":
        return None
    kind = (o.get("origin") or {}).get("kind")
    if kind not in (None, "human"):
        return None
    c = (o.get("message") or {}).get("content")
    if isinstance(c, str):
        text = c
    elif isinstance(c, list) and not any(isinstance(b, dict) and b.get("type") == "tool_result" for b in c):
        text = " ".join(b.get("text", "") for b in c if isinstance(b, dict) and b.get("type") == "text")
    else:
        return None
    if kind is None and text.lstrip().startswith("<"):
        return None
    return text


class Finder:
    def __init__(self):
        notes, _ = brain.load_notes()
        # nama file dan node_id sama-sama dikenali, hasilnya selalu node_id (stabil walau file diganti nama)
        self.to_id = {n["name"]: i for i, n in notes.items()} | {i: i for i in notes}
        keys = sorted(self.to_id, key=len, reverse=True)
        self.rx = re.compile(r"(?<![\w-])(" + "|".join(map(re.escape, keys)) + r")(?![\w-])") if keys else None
        self.paths = {n["path"]: i for i, n in notes.items()}  # path memakai garis miring, transkrip Windows memakai garis miring terbalik

    def in_text(self, text):
        text = text.replace("\\", "/")
        found = {i for p, i in self.paths.items() if p in text}
        return found | {self.to_id[k] for k in self.rx.findall(text)} if self.rx else found

    def by_path(self, file_path):
        file_path = file_path.replace("\\", "/")
        return {i for p, i in self.paths.items() if p in file_path}


def events(name, inp, size, finder):
    """Satu tool call menjadi (baca, tulis, cari). baca = [(catatan, mode, karakter hasil)]."""
    baca, tulis, cari = [], [], []
    if name == "Bash":
        cmd = inp.get("command", "")
        hits = [(v, finder.to_id[n.strip("\"'")], r) for v, n, r in BRAIN.findall(cmd) if n.strip("\"'") in finder.to_id]
        for verb, nid, rest in hits:
            mode = "ctx" if verb == "ctx" else "inti" if "--inti" in rest else "bagian" if "--section" in rest else "penuh"
            baca.append((nid, mode, size / len(hits)))
        for m in FIND.findall(cmd):
            cari += re.findall(r"\w+", re.sub(r"--limit\s+\d+", " ", m).lower())
        done = {b[0] for b in baca}
        baca += [(i, "sebut", 0) for i in sorted(finder.in_text(cmd) - done)]
    elif name == "Read":
        baca = [(i, "mentah", size) for i in sorted(finder.by_path(inp.get("file_path", "")))]
    elif name in WRITERS:
        tulis = sorted(finder.by_path(inp.get("file_path", "") or inp.get("notebook_path", "")))
    return baca, tulis, cari


def parse_ts(s):
    """Stempel waktu transkrip (ISO, UTC) menjadi datetime; None bila kosong."""
    try:
        return datetime.fromisoformat(s.replace("Z", "+00:00")) if s else None
    except ValueError:
        return None


def alasan_of(modus, verba, mentah, cari_mentah):
    """Jejak perilaku yang terekam di turn, BUKAN alasan yang dinyatakan Claude. Dipakai memeriksa aturan H1 (RULES.md)."""
    if modus == "native":
        return "luar-vault"
    bagian = []
    if modus == "sb+graf":
        bagian.append("graf:" + ",".join(dict.fromkeys(verba)))
        baca = [v for v in verba if v in BACA_VERBA]  # perawatan (check, build, sinkron) tidak dihitung
        if baca and baca[0] != "tanya":  # H1: jalur graf untuk menjawab dimulai dari tanya
            bagian.append("mulai-bukan-tanya")
    if mentah:  # H1: Read mentah hanya untuk memverifikasi satu klaim
        bagian.append(f"mentah:{mentah}")
    elif modus == "sb":
        bagian.append("cari-mentah" if cari_mentah else "tanpa-baca")
    return "; ".join(bagian)


def turns_of(path, finder, vault):
    """vault: transkrip dari folder vault (sb / sb+graf). Transkrip dari folder lain (--dari) adalah native."""
    turns, sizes, cur, title = [], {}, None, None
    sess = path.stem[:8]
    with path.open(encoding="utf-8", errors="replace") as f:
        for line in f:
            try:
                o = json.loads(line)
            except ValueError:
                continue
            title = title or (o.get("customTitle") if o.get("type") == "custom-title" else None)
            text = human_text(o)
            if text is not None:
                cur = {"id": f"{sess}-{len(turns) + 1:03d}", "ts": (o.get("timestamp") or "")[:16].replace("T", " "),
                       "label": label(text), "usage": {}, "tools": {}, "mulai": parse_ts(o.get("timestamp")), "akhir": None}
                turns.append(cur)
            elif o.get("type") == "assistant":
                if cur is None:  # sesi dari start_session tidak mencatat prompt sebagai pesan pengguna: satu turn dari judulnya
                    cur = {"id": f"{sess}-{len(turns) + 1:03d}", "ts": (o.get("timestamp") or "")[:16].replace("T", " "),
                           "label": label(title or "(sesi tanpa prompt terekam)"), "usage": {}, "tools": {},
                           "mulai": parse_ts(o.get("timestamp")), "akhir": None}
                    turns.append(cur)
                cur["akhir"] = parse_ts(o.get("timestamp")) or cur["akhir"]
                m = o.get("message") or {}
                if m.get("usage"):
                    cur["usage"][m.get("id") or o.get("uuid")] = m["usage"]
                for b in m.get("content") or []:
                    if isinstance(b, dict) and b.get("type") == "tool_use":
                        cur["tools"][b.get("id")] = (b.get("name"), b.get("input") or {})
            elif o.get("type") == "user":
                c = (o.get("message") or {}).get("content")
                for b in c if isinstance(c, list) else []:
                    if isinstance(b, dict) and b.get("type") == "tool_result":
                        t = b.get("content")
                        if isinstance(t, list):
                            t = " ".join(x.get("text", "") for x in t if isinstance(x, dict))
                        sizes[b.get("tool_use_id")] = len(t or "")
    rows = []
    for t in turns:
        us = list(t["usage"].values())
        graf = any(name == "Bash" and "brain.py" in (inp.get("command") or "") for name, inp in t["tools"].values())
        modus = "sb+graf" if graf else "sb" if vault else "native"  # bukan 'mode': nama itu dipakai loop baca
        total = lambda k: sum(u.get(k) or 0 for u in us)
        agg, tulis, cari = {}, set(), set()
        for uid, (name, inp) in t["tools"].items():
            baca, wr, terms = events(name, inp, sizes.get(uid, 0), finder)
            for nid, mode, chars in baca:
                a = agg.setdefault((nid, mode), [0.0, 0])
                a[0] += chars
                a[1] += 1
            tulis |= set(wr)
            cari |= set(terms)
        verba = [m.group(1) for name, inp in t["tools"].values() if name == "Bash"
                 for m in BRAIN_VERB.finditer(inp.get("command") or "")]
        mentah = len({nid for nid, mode in agg if mode == "mentah"})
        cari_mentah = sum(1 for name, inp in t["tools"].values()
                          if name in ("Grep", "Glob") and "knowledge" in json.dumps(inp, ensure_ascii=False).lower())
        dur = round((t["akhir"] - t["mulai"]).total_seconds()) if t["akhir"] and t["mulai"] else 0
        rows.append({"id": t["id"], "ts": t["ts"], "label": t["label"], "calls": len(us),
                     "baru": total("input_tokens") + total("cache_creation_input_tokens"),
                     "cache": total("cache_read_input_tokens"), "output": total("output_tokens"),
                     "baca": sorted((n, m, round(c / 3.5), k) for (n, m), (c, k) in agg.items()),
                     "tulis": sorted(tulis), "cari": sorted(cari), "mode": modus, "durasi": dur,
                     "alasan": alasan_of(modus, verba, mentah, cari_mentah)})
    return rows


def write_cost(rows):
    lines = [HEADER, "", "| turn | waktu (UTC) | pertanyaan | panggilan | baru | cache_baca | output | dibaca | ditulis | cari | mode | durasi_dtk | alasan |",
             "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in sorted(rows, key=lambda r: (r["ts"], r["id"])):
        cells = [r["id"], r["ts"], r["label"], str(r["calls"]), str(r["baru"]), str(r["cache"]), str(r["output"]),
                 ",".join(f"{n}:{m}:{t}:{k}" for n, m, t, k in r["baca"]), ",".join(r["tulis"]), ",".join(r["cari"]),
                 r["mode"], str(r["durasi"]), r.get("alasan", "")]
        lines.append("| " + " | ".join(cells) + " |")
    text = "\n".join(lines) + "\n"
    if brain.COST.exists() and brain.COST.read_text(encoding="utf-8") == text:
        return False
    tmp = brain.COST.with_suffix(".tmp")
    tmp.write_text(text, encoding="utf-8")
    tmp.replace(brain.COST)
    return True


def abaikan_ids():
    """Id turn yang tidak dihitung lagi (daftar di knowledge/.abaikan). Turn-nya dipindah ke COST-lama.md."""
    f = brain.ROOT / ".abaikan"
    return {x.strip() for x in f.read_text(encoding="utf-8").splitlines() if x.strip()} if f.exists() else set()


def cmd_sync(a):
    try:
        paths = []
        if a.hook and not sys.stdin.isatty():
            try:
                p = json.load(sys.stdin).get("transcript_path")
            except ValueError:
                p = None
            paths = [Path(p)] if p else []
        if not paths:
            dirs = vault_project_dirs() + [project_dir(d) for d in a.dari]
            paths = sorted({p for d in dirs if d.is_dir() for p in d.glob("*.jsonl")})
        finder = Finder()
        rows = {r["id"]: r for r in brain.read_cost_rows()}
        diff = 0
        abaikan = abaikan_ids()
        vault_dirs = set(vault_project_dirs())
        for p in paths:
            if p.exists():
                for r in turns_of(p, finder, p.parent in vault_dirs):
                    if r["id"] in abaikan:  # turn lama yang sudah dipindah ke COST-lama.md, tidak dihitung lagi
                        continue
                    diff += rows.get(r["id"]) != r
                    rows[r["id"]] = r
        changed = write_cost(list(rows.values()))
        if not a.hook:
            print(f"{len(rows)} turn tercatat, {diff} baru atau berubah, COST.md {'diperbarui' if changed else 'tetap'}")
    except Exception as e:
        if not a.hook:
            raise
        print(f"cost.py: {e}", file=sys.stderr)


def n(x):
    return f"{round(x):,}".replace(",", ".")


def turns_con():
    con = brain.connect()
    if not con.execute("SELECT COUNT(*) FROM turns").fetchone()[0]:
        sys.exit("Belum ada data. Jalankan: python3 knowledge/cost.py sync")
    return con


def cmd_top(a):
    con = turns_con()
    key = {"bobot": "bobot", "baru": "baru", "cache": "cache", "output": "output", "calls": "calls"}[a.by]
    q = f"SELECT id, ts, calls, baru, cache, output, {BOBOT} AS bobot, label, COALESCE(alasan, '') FROM turns ORDER BY {key} DESC LIMIT ?"
    print(f"{'turn':13} {'tanggal':10} {'bobot':>9} {'baru':>8} {'cache':>9} {'out':>7} {'call':>4}  {'alasan':24} pertanyaan")
    for tid, ts, calls, baru, cache, out, bobot, lab, alasan in con.execute(q, (a.n,)):
        print(f"{tid:13} {ts[:10]:10} {n(bobot):>9} {n(baru):>8} {n(cache):>9} {n(out):>7} {calls:>4}  {alasan[:24]:24} {lab[:44]}")


def cmd_nodes(a):
    con = turns_con()
    order = {"tok": "tok", "baca": "baca", "eskal": "eskal", "ukuran": "ukuran"}[a.by]
    q = f"""SELECT tn.node, COALESCE(n.chars, 0) AS ukuran,
              SUM(CASE WHEN tn.mode != 'sebut' THEN tn.n ELSE 0 END) AS baca, SUM(tn.tok) AS tok,
              SUM(CASE WHEN tn.mode = 'ctx' THEN tn.n ELSE 0 END), SUM(CASE WHEN tn.mode = 'inti' THEN tn.n ELSE 0 END),
              SUM(CASE WHEN tn.mode = 'bagian' THEN tn.n ELSE 0 END), SUM(CASE WHEN tn.mode = 'penuh' THEN tn.n ELSE 0 END),
              SUM(CASE WHEN tn.mode = 'mentah' THEN tn.n ELSE 0 END),
              (SELECT COUNT(DISTINCT x.turn) FROM turn_node x JOIN turn_node y ON x.turn = y.turn AND x.node = y.node
                WHERE x.node = tn.node AND x.rel = 'baca' AND y.rel = 'baca' AND x.mode = 'inti'
                  AND y.mode IN ('penuh', 'mentah')) AS eskal
           FROM turn_node tn LEFT JOIN nodes n ON n.id = tn.node WHERE tn.rel = 'baca'
           GROUP BY tn.node HAVING baca > 0 ORDER BY {order} DESC LIMIT ?"""
    rows = con.execute(q, (a.n,)).fetchall()
    if not rows:
        sys.exit("Belum ada pembacaan catatan yang tercatat.")
    print(f"{'catatan':36} {'ukuran':>6} {'baca':>4} {'tok_baca':>8} {'ctx':>3} {'inti':>4} {'bgn':>3} {'penuh':>5} {'mentah':>6} {'eskal':>5}")
    for nid, ukuran, baca, tok, ctx, inti, bagian, penuh, mentah, eskal in rows:
        print(f"{nid[:36]:36} {n(brain.tok(ukuran)):>6} {baca:>4} {n(tok):>8} {ctx:>3} {inti:>4} {bagian:>3} {penuh:>5} {mentah:>6} {eskal:>5}")
    print("\ntok_baca = perkiraan token hasil baca (karakter / 3,5). ukuran = token bila dibaca penuh. "
          "eskal = turn yang membaca Inti lalu membaca penuh atau mentah (Inti tidak cukup). mentah = lewat Read, melewati graf.")


def cmd_node(a):
    con = turns_con()
    q = f"""SELECT t.id, t.ts, group_concat(tn.rel || ':' || tn.mode || ':' || tn.tok), {BOBOT}, t.label
            FROM turns t JOIN turn_node tn ON tn.turn = t.id WHERE tn.node = ? GROUP BY t.id ORDER BY t.ts"""
    hit = con.execute("SELECT id FROM nodes WHERE id = ? OR name = ?", (a.id, a.id)).fetchone()  # node_id atau nama file
    rows = con.execute(q, (hit[0] if hit else a.id,)).fetchall()
    if not rows:
        sys.exit(f"Tidak ada turn yang menyentuh '{a.id}'")
    for tid, ts, how, bobot, lab in rows:
        print(f"{tid:13} {ts[:10]:10} bobot {n(bobot):>9}  {how[:34]:34}  {lab[:36]}")


def cmd_topik(a):
    con = turns_con()
    if a.kata:
        q = """SELECT tn.node, SUM(tn.tok) AS tok, SUM(tn.n), group_concat(DISTINCT tn.mode)
               FROM turn_topic tt JOIN turn_node tn ON tn.turn = tt.turn AND tn.rel = 'baca' AND tn.mode != 'sebut'
               WHERE tt.term = ? GROUP BY tn.node ORDER BY tok DESC LIMIT ?"""
        rows = con.execute(q, (a.kata.lower(), a.n)).fetchall()
        if not rows:
            sys.exit(f"Tidak ada pembacaan tercatat sesudah mencari '{a.kata}'")
        print(f"{'catatan':36} {'tok_baca':>8} {'baca':>4}  mode")
        for nid, tok, baca, modes in rows:
            print(f"{nid[:36]:36} {n(tok):>8} {baca:>4}  {modes}")
        return
    q = """SELECT tt.term, COUNT(DISTINCT tt.turn), COALESCE(SUM(tn.tok), 0) AS tok
           FROM turn_topic tt LEFT JOIN turn_node tn ON tn.turn = tt.turn AND tn.rel = 'baca'
           GROUP BY tt.term ORDER BY tok DESC LIMIT ?"""
    rows = con.execute(q, (a.n,)).fetchall()
    if not rows:
        sys.exit("Belum ada pencarian (brain.py find) tercatat.")
    print(f"{'kata':24} {'turn':>4} {'tok_baca':>9}")
    for term, cnt, tok in rows:
        print(f"{term:24} {cnt:>4} {n(tok):>9}")
    print("\ntok_baca = perkiraan token catatan yang dibaca di turn yang sama dengan pencarian kata itu. "
          "Hubungan kata ke catatan hanya sepengetahuan satu turn, bukan hasil pencarian itu sendiri.")


def cmd_summary(_):
    con = turns_con()
    cols = f"COUNT(*), SUM(calls), SUM(baru), SUM(cache), SUM(output), SUM({BOBOT})"
    t, c, b, k, o, w = con.execute(f"SELECT {cols} FROM turns").fetchone()
    print(f"{t} turn, {n(c)} panggilan API\nbaru {n(b)}  cache_baca {n(k)}  output {n(o)}  bobot {n(w)}")
    print(f"rata-rata per turn: {n(c / t)} panggilan, bobot {n(w / t)}\n")
    print(f"{'tanggal':10} {'turn':>4} {'bobot':>10} {'baru':>9} {'cache':>11} {'out':>8}")
    for d, cnt, bobot, baru, cache, out in con.execute(
            f"SELECT substr(ts,1,10), COUNT(*), SUM({BOBOT}), SUM(baru), SUM(cache), SUM(output) FROM turns GROUP BY 1 ORDER BY 1"):
        print(f"{d:10} {cnt:>4} {n(bobot):>10} {n(baru):>9} {n(cache):>11} {n(out):>8}")
    print(f"\n{'modus':10} {'turn':>4} {'bobot/turn':>11} {'call/turn':>9} {'baru/turn':>10} {'cache/turn':>11} {'out/turn':>9} {'dtk/turn':>9}")
    for mode, cnt, calls, bobot, baru, cache, out, dur in con.execute(
            f"SELECT COALESCE(NULLIF(mode, ''), '?'), COUNT(*), SUM(calls), SUM({BOBOT}), SUM(baru), SUM(cache), SUM(output), SUM(durasi) "
            "FROM turns GROUP BY 1 ORDER BY 1"):
        print(f"{mode:10} {cnt:>4} {n(bobot / cnt):>11} {calls / cnt:>9.1f} {n(baru / cnt):>10} {n(cache / cnt):>11} {n(out / cnt):>9} {dur / cnt:>9.0f}")
    print(f"\n{'alasan':40} {'turn':>4} {'bobot/turn':>11}")
    for alasan, cnt, bobot in con.execute(
            f"SELECT COALESCE(NULLIF(alasan, ''), '-'), COUNT(*), SUM({BOBOT}) FROM turns GROUP BY 1 ORDER BY 2 DESC, 1"):
        print(f"{alasan[:40]:40} {cnt:>4} {n(bobot / cnt):>11}")
    salah, mentah = con.execute(
        "SELECT SUM(alasan LIKE '%mulai-bukan-tanya%'), SUM(alasan LIKE '%mentah:%') FROM turns").fetchone()
    print(f"\nMelanggar H1 terekam: jalur graf tidak dimulai dari tanya {salah or 0} turn; baca mentah {mentah or 0} turn.")
    print(f"\n{'sesi':10} {'turn':>4} {'bobot/turn':>11} {'call/turn':>9} {'bobot turn terakhir':>20}")
    for sesi, cnt, bobot, calls, akhir in con.execute(
            f"SELECT substr(id, 1, 8), COUNT(*), SUM({BOBOT}), SUM(calls), "
            f"(SELECT {BOBOT} FROM turns t2 WHERE substr(t2.id, 1, 8) = substr(t.id, 1, 8) ORDER BY t2.id DESC LIMIT 1) "
            "FROM turns t GROUP BY 1 ORDER BY MAX(ts) DESC LIMIT 10"):
        print(f"{sesi:10} {cnt:>4} {n(bobot / cnt):>11} {calls / cnt:>9.1f} {n(akhir):>20}")
    print("\nSesi yang bobot per turn-nya terus naik adalah tanda konteks membesar; pertimbangkan sesi baru untuk tugas yang tidak terkait.")
    print("\nBandingkan modus hanya untuk pertanyaan yang sama. bobot = baru x 1 + cache x 0,1 + output x 5 (asumsi cost.py).")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("sync"); p.add_argument("--hook", action="store_true")
    p.add_argument("--dari", nargs="*", default=[], metavar="FOLDER", help="folder proyek lain (sesi native) yang ikut dibaca")
    p.set_defaults(fn=cmd_sync)
    p = sub.add_parser("top"); p.add_argument("-n", type=int, default=10)
    p.add_argument("--by", choices=["bobot", "baru", "cache", "output", "calls"], default="bobot"); p.set_defaults(fn=cmd_top)
    p = sub.add_parser("nodes"); p.add_argument("-n", type=int, default=10)
    p.add_argument("--by", choices=["tok", "baca", "eskal", "ukuran"], default="tok"); p.set_defaults(fn=cmd_nodes)
    p = sub.add_parser("node"); p.add_argument("id"); p.set_defaults(fn=cmd_node)
    p = sub.add_parser("topik"); p.add_argument("kata", nargs="?"); p.add_argument("-n", type=int, default=10); p.set_defaults(fn=cmd_topik)
    sub.add_parser("summary").set_defaults(fn=cmd_summary)
    args = ap.parse_args()
    sys.exit(args.fn(args) or 0)


if __name__ == "__main__":
    main()
