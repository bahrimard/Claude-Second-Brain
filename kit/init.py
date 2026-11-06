#!/usr/bin/env python3
"""Isi placeholder boilerplate, lalu bangun graf dan validasi (stdlib saja, tanpa jaringan).

Jalankan sekali dari akar proyek, setelah isi folder kit/ disalin ke sana:

  python3 init.py --proyek "Nama" --deskripsi "Satu kalimat" --asisten "Nama" --pemilik "Nama"
                  [--bahasa "Indonesia santai"] [--kondisi "Tenggat, tujuan, keputusan usulan"]

Argumen yang tidak diberikan ditanya satu per satu. Nilai hanya ditulis ke CLAUDE.md dan knowledge/README.md.
Jangan memasukkan URL, kredensial, atau data pribadi (RULES H11).
"""
import argparse
import re
import subprocess
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):  # konsol Windows bawaan bukan UTF-8
    sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent
FILES =[ROOT / "CLAUDE.md", ROOT / "knowledge" / "README.md"]
FIELDS = [  # (argumen, placeholder, pertanyaan, bawaan)
    ("proyek", "{{NAMA_PROYEK}}", "Nama proyek", None),
    ("deskripsi", "{{DESKRIPSI_PROYEK}}", "Deskripsi proyek, satu kalimat", None),
    ("asisten", "{{NAMA_ASISTEN}}", "Nama panggilan asisten", "Asisten"),
    ("pemilik", "{{NAMA_PEMILIK}}", "Nama pemilik proyek (penyetuju ADR)", None),
    ("bahasa", "{{BAHASA_KERJA}}", "Bahasa kerja", "Indonesia santai"),
    ("kondisi", "{{KONDISI_PROYEK}}", "Kondisi proyek (tenggat, tujuan, keputusan usulan)", "Belum diisi."),
]


HOOK_NOTE = """[kit belum diinisialisasi] CLAUDE.md dan knowledge/README.md masih berisi placeholder.
Langkah 1: tawarkan dulu ke user untuk menginisialisasi kit sekarang, dan tunggu jawabannya. Jangan menjalankan init.py atau mengubah file kit sebelum user setuju.
Langkah 2, hanya bila user setuju: tanyakan (jangan mengarang nilainya) nama proyek, deskripsi satu kalimat, nama panggilan asisten, nama pemilik proyek (penyetuju ADR), dan opsional bahasa kerja serta kondisi proyek. Lalu jalankan dari akar proyek: sh .claude/pyrun.sh init.py --proyek "..." --deskripsi "..." --asisten "..." --pemilik "..." [--bahasa "..."] [--kondisi "..."]  (peluncur memilih interpreter Python 3 yang berfungsi; python3 init.py hanya bila python3 memang jalan)
Jangan memasukkan URL, kredensial, atau data pribadi (RULES H11). Setelah init.py selesai tanpa error, lanjutkan permintaan user.
Bila user menolak atau menunda: jangan menjalankan apa pun, jangan tanya lagi di sesi ini, dan kerjakan permintaan user seperti biasa."""

IDENTITY_ASK = """[identitas] Nama pengguna mesin ini belum dikenal. Sebelum mengerjakan apa pun, tanyakan nama pengguna (RULES H20), cocokkan dengan knowledge/PENGGUNA.md (brain.py pengguna), lalu setel atau daftarkan, dan beri tahu bahwa ini penting: kodenya (mis. MB) menjadi bagian nama folder miliknya (P-1-MB, I-MB-20261104-1058) dan pengenal kolaborasi. Lewati hanya bila pengguna sudah menyebut namanya di sesi ini."""
IDENTITY_KNOWN = """[identitas] Pengguna mesin ini: {nama} ({kode}), dari knowledge/.identitas. Sapa dengan nama itu dan lanjutkan tanpa bertanya lagi, kecuali pengguna mengaku orang lain (RULES H20)."""


def identity_note():
    """Pengingat H20: hanya meminta nama bila identitas lokal belum ada atau kodenya tidak terdaftar."""
    know = ROOT / "knowledge"
    try:
        kode = (know / ".identitas").read_text(encoding="utf-8").strip()
        for line in (know / "PENGGUNA.md").read_text(encoding="utf-8").splitlines():
            m = re.match(r"\|\s*([A-Z]{2,4})\s*\|\s*([^|]+?)\s*\|", line)
            if m and m.group(1) == kode:
                return IDENTITY_KNOWN.format(nama=m.group(2), kode=kode)
    except OSError:
        pass
    return IDENTITY_ASK


def ask(question, default):
    if not sys.stdin.isatty():
        return default
    suffix = f" [{default}]" if default else ""
    while True:
        try:
            answer = input(f"{question}{suffix}: ").strip() or (default or "")
        except EOFError:  # Windows menganggap NUL sebagai terminal: isatty() True tapi tidak ada yang bisa dibaca
            return default
        if answer:
            return answer


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for name, _, _, _ in FIELDS:
        ap.add_argument(f"--{name}")
    ap.add_argument("--hook", action="store_true", help="dipanggil hook SessionStart: diam bila sudah terisi")
    args = ap.parse_args()

    texts = {p: p.read_text(encoding="utf-8") for p in FILES if p.exists()}
    pending = [f for f in FIELDS if any(f[1] in t for t in texts.values())]
    if args.hook:
        if pending:
            print(HOOK_NOTE)
        print(identity_note())
        return
    if not pending:
        sys.exit("Tidak ada placeholder tersisa: kit sudah diinisialisasi.")

    values = {}
    for name, placeholder, question, default in pending:
        value = getattr(args, name) or ask(question, default)
        if not value:
            sys.exit(f"--{name} wajib diisi (tidak ada nilai bawaan)")
        values[placeholder] = " ".join(value.split())

    for path, text in texts.items():
        for placeholder, value in values.items():
            text = text.replace(placeholder, value)
        path.write_text(text, encoding="utf-8")
    print(f"{len(values)} placeholder diisi di {', '.join(str(p.relative_to(ROOT)) for p in texts)}")

    brain = ROOT / "knowledge" / "brain.py"
    code = subprocess.run([sys.executable, str(brain), "check"]).returncode
    if code:
        sys.exit("brain.py check gagal, perbaiki dulu")
    print("\nSelesai. Berikutnya: buat proyek pertamamu (brain.py baru proyek KODE 'Nama') dan isi RULES H9.")
    print("init.py boleh dihapus dari proyek (pengingat identitas H20 tetap datang dari RULES.md).")


if __name__ == "__main__":
    main()
