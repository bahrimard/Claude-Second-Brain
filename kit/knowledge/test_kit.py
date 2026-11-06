"""Tes kit (stdlib unittest, tanpa jaringan). Jalankan dari folder knowledge/:

    python -m unittest test_kit -v

Mencakup: kolom alasan dan modus di cost.py, parser dan penulis COST.md (round trip), serta validasi vault (brain.py check).
"""
import contextlib
import io
import json
import re
import subprocess
import sys
import tempfile
import types
import unittest
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import brain  # noqa: E402
import cost  # noqa: E402


def _baris(obj):
    return json.dumps(obj, ensure_ascii=False)


def _transkrip(path, turns):
    """Tulis transkrip JSONL sintetis. turns: list of (prompt, [tool_use (nama, input)], teks_jawaban)."""
    lines, n = [], 0
    for ti, (prompt, tools, jawaban) in enumerate(turns):
        ts = f"2026-11-05T0{ti + 1}:00:00.000Z"
        lines.append(_baris({"type": "user", "timestamp": ts, "message": {"content": prompt}}))
        content, ids = [], []
        for name, inp in tools:
            n += 1
            ids.append(f"tool{n}")
            content.append({"type": "tool_use", "id": ids[-1], "name": name, "input": inp})
        content.append({"type": "text", "text": jawaban})
        lines.append(_baris({"type": "assistant", "timestamp": ts, "message": {
            "id": f"msg{ti}", "usage": {"input_tokens": 10, "cache_creation_input_tokens": 0,
                                       "cache_read_input_tokens": 100, "output_tokens": 5},
            "content": content}}))
        for tid in ids:
            lines.append(_baris({"type": "user", "timestamp": ts, "message": {"content": [
                {"type": "tool_result", "tool_use_id": tid, "content": "hasil"}]}}))
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


class AlasanTest(unittest.TestCase):
    def test_native_selalu_luar_vault(self):
        self.assertEqual(cost.alasan_of("native", [], 0, 0), "luar-vault")

    def test_sb_tanpa_baca(self):
        self.assertEqual(cost.alasan_of("sb", [], 0, 0), "tanpa-baca")

    def test_sb_cari_mentah(self):
        self.assertEqual(cost.alasan_of("sb", [], 0, 2), "cari-mentah")

    def test_sb_baca_mentah_melanggar_h1(self):
        self.assertEqual(cost.alasan_of("sb", [], 3, 0), "mentah:3")

    def test_graf_dimulai_tanya_tidak_ditandai(self):
        self.assertEqual(cost.alasan_of("sb+graf", ["tanya", "read"], 0, 0), "graf:tanya,read")

    def test_graf_mulai_bukan_tanya_ditandai(self):
        self.assertEqual(cost.alasan_of("sb+graf", ["read", "tanya"], 0, 0),
                         "graf:read,tanya; mulai-bukan-tanya")

    def test_perawatan_tidak_dihitung_sebagai_pelanggaran(self):
        # check dan build di depan bukan jawaban atas pertanyaan, jadi tidak ditandai
        self.assertEqual(cost.alasan_of("sb+graf", ["check", "tanya"], 0, 0), "graf:check,tanya")
        self.assertEqual(cost.alasan_of("sb+graf", ["build", "check"], 0, 0), "graf:build,check")

    def test_graf_dengan_baca_mentah(self):
        self.assertEqual(cost.alasan_of("sb+graf", ["tanya"], 2, 0), "graf:tanya; mentah:2")

    def test_verba_berulang_didedup(self):
        self.assertEqual(cost.alasan_of("sb+graf", ["tanya", "tanya", "find"], 0, 0), "graf:tanya,find")

    def test_graf_tanpa_verba_tidak_error(self):
        self.assertEqual(cost.alasan_of("sb+graf", [], 0, 0), "graf:")


class TurnsOfTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        self.finder = cost.Finder()

    def tearDown(self):
        self.tmp.cleanup()

    def _turns(self, turns, vault):
        path = self.dir / "sesi-uji.jsonl"
        _transkrip(path, turns)
        return cost.turns_of(path, self.finder, vault)

    def test_turn_dengan_brain_py_adalah_sb_graf(self):
        rows = self._turns([("apa itu frontend", [("Bash", {"command": "python3 knowledge/brain.py tanya frontend"})], "jawab")], vault=True)
        self.assertEqual(rows[0]["mode"], "sb+graf")
        self.assertEqual(rows[0]["alasan"], "graf:tanya")

    def test_turn_vault_tanpa_brain_py_tanpa_baca_adalah_sb(self):
        rows = self._turns([("halo", [], "halo juga")], vault=True)
        self.assertEqual(rows[0]["mode"], "sb")
        self.assertEqual(rows[0]["alasan"], "tanpa-baca")

    def test_turn_luar_vault_adalah_native_walau_tanpa_tool(self):
        rows = self._turns([("halo", [], "halo juga")], vault=False)
        self.assertEqual(rows[0]["mode"], "native")
        self.assertEqual(rows[0]["alasan"], "luar-vault")

    def test_turn_luar_vault_yang_menyebut_knowledge_tetap_native(self):
        # sebelum perbaikan, sesi di luar vault yang menyentuh 'knowledge' salah tercatat sb
        rows = self._turns([("cek", [("Grep", {"pattern": "x", "path": "knowledge/"})], "ok")], vault=False)
        self.assertEqual(rows[0]["mode"], "native")

    def test_cari_mentah_di_vault(self):
        rows = self._turns([("cari", [("Grep", {"pattern": "x", "path": "knowledge/"})], "ok")], vault=True)
        self.assertEqual(rows[0]["mode"], "sb")
        self.assertEqual(rows[0]["alasan"], "cari-mentah")

    def test_hitung_token(self):
        rows = self._turns([("halo", [], "jawab")], vault=True)
        self.assertEqual(rows[0]["baru"], 10)
        self.assertEqual(rows[0]["cache"], 100)
        self.assertEqual(rows[0]["output"], 5)


class CostTableTest(unittest.TestCase):
    """Round trip: write_cost menulis COST.md, brain.read_cost_rows membacanya kembali dengan kolom alasan."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.cost_file = Path(self.tmp.name) / "COST.md"
        self.patch = mock.patch.object(brain, "COST", self.cost_file)
        self.patch.start()

    def tearDown(self):
        self.patch.stop()
        self.tmp.cleanup()

    def _row(self, **kw):
        base = {"id": "sesi1-001", "ts": "2026-11-05 01:00", "label": "tes", "calls": 2, "baru": 10, "cache": 100,
                "output": 5, "baca": [("catatan-a", "bagian", 40, 1)], "tulis": ["catatan-b"], "cari": ["frontend"],
                "mode": "sb+graf", "durasi": 7, "alasan": "graf:tanya"}
        base.update(kw)
        return base

    def test_round_trip_dengan_alasan(self):
        cost.write_cost([self._row()])
        back = brain.read_cost_rows()
        self.assertEqual(len(back), 1)
        self.assertEqual(back[0]["mode"], "sb+graf")
        self.assertEqual(back[0]["alasan"], "graf:tanya")
        self.assertEqual(back[0]["durasi"], 7)
        self.assertEqual(back[0]["baca"], [("catatan-a", "bagian", 40, 1)])

    def test_alasan_dengan_titik_koma_tidak_merusak_kolom(self):
        cost.write_cost([self._row(alasan="graf:read,tanya; mulai-bukan-tanya; mentah:2")])
        back = brain.read_cost_rows()[0]
        self.assertEqual(back["alasan"], "graf:read,tanya; mulai-bukan-tanya; mentah:2")
        self.assertEqual(back["durasi"], 7)

    def test_baris_lama_tanpa_alasan_tetap_terbaca(self):
        self.cost_file.write_text(
            "| turn | waktu | pertanyaan | panggilan | baru | cache_baca | output | dibaca | ditulis | cari | mode | durasi_dtk |\n"
            "|---|---|---|---|---|---|---|---|---|---|---|---|\n"
            "| sesi1-001 | 2026-11-05 01:00 | lama | 1 | 10 | 100 | 5 |  |  |  | native | 3 |\n",
            encoding="utf-8")
        back = brain.read_cost_rows()
        self.assertEqual(len(back), 1)
        self.assertEqual(back[0]["alasan"], "")
        self.assertEqual(back[0]["mode"], "native")

    def test_header_tidak_dianggap_data(self):
        cost.write_cost([])
        self.assertEqual(brain.read_cost_rows(), [])


class RetrievalTest(unittest.TestCase):
    """Jalur tanya: pertanyaan tetap di _uji/golden-tanya.json harus menaruh catatan yang benar di tiga teratas.
    Dijalankan setelah graf dibangun ulang dari vault yang sekarang."""

    @classmethod
    def setUpClass(cls):
        brain.build()
        cls.con = brain.connect()
        cls.gold = json.loads((HERE / "_uji" / "golden-tanya.json").read_text(encoding="utf-8"))["item"]

    def test_golden_top3(self):
        gagal = []
        for it in self.gold:
            harap = it["harap"] if isinstance(it["harap"], list) else [it["harap"]]
            names = [brain.node(self.con, i)["name"] for i in brain.fts_ids(self.con, re.findall(r"\w+", it["tanya"]), 3)]
            if not any(h in names for h in harap):
                gagal.append(f"{it['tanya']!r} -> {names}")
        self.assertFalse(gagal, "retrieval meleset:\n" + "\n".join(gagal))

    def test_holdout_top3(self):
        """Pertanyaan holdout: tidak dipakai untuk menyetel urutan. Kegagalan di sini dicatat, jangan disetel."""
        holdout = json.loads((HERE / "_uji" / "holdout-tanya.json").read_text(encoding="utf-8"))["item"]
        gagal = []
        for it in holdout:
            names = [brain.node(self.con, i)["name"] for i in brain.fts_ids(self.con, re.findall(r"\w+", it["tanya"]), 3)]
            if it["harap"] not in names:
                gagal.append(f"{it['tanya']!r} -> {names}")
        self.assertFalse(gagal, "holdout meleset:\n" + "\n".join(gagal))

    def test_tanya_menandai_belum_diverifikasi(self):
        row = self.con.execute("SELECT name FROM nodes WHERE verified = 'belum' LIMIT 1").fetchone()
        if not row:
            self.skipTest("tidak ada catatan verified: belum")
        name = row[0]
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            brain.cmd_tanya(types.SimpleNamespace(words=re.findall(r"\w+", name), limit=3))
        if f"[{name}" in out.getvalue():
            self.assertIn(f"[{name}] [belum diverifikasi]", out.getvalue())


class VaultTest(unittest.TestCase):
    def test_brain_check_lulus(self):
        proc = subprocess.run([sys.executable, str(HERE / "brain.py"), "check"], capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)


if __name__ == "__main__":
    unittest.main()
