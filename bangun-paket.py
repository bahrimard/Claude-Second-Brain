#!/usr/bin/env python3
"""Bangun paket distribusi (zip, atau tar.gz dengan --tar) dari folder ini.

Kenapa skrip ini ada: zip yang dibuat dari working directory di Windows membawa artefak lokal
(.identitas, desktop.ini, graph/brain.db, Zone.Identifier) dan entri direktorinya tanpa permission
Unix, sehingga hasil ekstrak di Linux/WSL tidak bisa ditulisi. Skrip ini memakai daftar kecualian
yang sama dengan .gitignore dan menulis permission Unix yang benar (direktori 755, skrip 755, lainnya 644).

Pakai (stdlib saja, jalan di Windows/Linux/Mac):
    python bangun-paket.py            # dist/claude-brain-kit.zip
    python bangun-paket.py --tar      # dist/claude-brain-kit.tar.gz
Skrip ini sendiri dan folder dist/ tidak ikut masuk paket.
"""
import argparse
import fnmatch
import sys
import tarfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TOP = "claude-brain-kit"
INCLUDE = ("README.md", "HOWTO.md", "kit")
EXCLUDE_NAMES = ("desktop.ini", ".identitas", "brain.db", "COST.md", "COST-lama.md", ".abaikan", "*Zone.Identifier", "*.pyc", "Thumbs.db", ".DS_Store")
EXCLUDE_DIRS = ("__pycache__", "graph", ".git")
EXEC_SUFFIX = (".py", ".sh")


def skipped(p: Path) -> bool:
    if any(part in EXCLUDE_DIRS for part in p.relative_to(ROOT).parts):
        return True
    return any(fnmatch.fnmatch(p.name, pat) for pat in EXCLUDE_NAMES)


def entries():
    """(path, arcname, is_dir), diurutkan, tanpa artefak."""
    out = []
    for item in INCLUDE:
        base = ROOT / item
        if not base.exists():
            sys.exit(f"tidak ada: {base}")
        for p in [base, *sorted(base.rglob("*"))] if base.is_dir() else [base]:
            if skipped(p):
                continue
            out.append((p, f"{TOP}/{p.relative_to(ROOT).as_posix()}", p.is_dir()))
    return out


def mode_of(p: Path, is_dir: bool) -> int:
    if is_dir or p.suffix in EXEC_SUFFIX:
        return 0o755
    return 0o644


def build_zip(dest: Path, items) -> None:
    with zipfile.ZipFile(dest, "w", zipfile.ZIP_DEFLATED) as z:
        # create_system=3 (Unix): tanpa ini unzip di Linux mengabaikan bit permission dan memakai default FAT
        top = zipfile.ZipInfo(f"{TOP}/")
        top.create_system = 3
        top.external_attr = ((0o40000 | 0o755) << 16) | 0x10
        z.writestr(top, "")
        for p, arc, is_dir in items:
            if is_dir:
                info = zipfile.ZipInfo(arc + "/")
                info.create_system = 3
                info.external_attr = ((0o40000 | 0o755) << 16) | 0x10
                z.writestr(info, "")
            else:
                info = zipfile.ZipInfo.from_file(p, arc)
                info.create_system = 3
                info.compress_type = zipfile.ZIP_DEFLATED
                info.external_attr = (0o100000 | mode_of(p, False)) << 16
                z.writestr(info, p.read_bytes())


def build_tar(dest: Path, items) -> None:
    with tarfile.open(dest, "w:gz") as t:
        for p, arc, is_dir in items:
            info = t.gettarinfo(str(p), arc)
            info.mode, info.uid, info.gid, info.uname, info.gname = mode_of(p, is_dir), 0, 0, "", ""
            if is_dir:
                t.addfile(info)
            else:
                with p.open("rb") as f:
                    t.addfile(info, f)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--tar", action="store_true", help="tar.gz, bukan zip")
    args = ap.parse_args()
    dest_dir = ROOT / "dist"
    dest_dir.mkdir(exist_ok=True)
    items = entries()
    dest = dest_dir / (f"{TOP}.tar.gz" if args.tar else f"{TOP}.zip")
    (build_tar if args.tar else build_zip)(dest, items)
    files = sum(1 for _, _, d in items if not d)
    print(f"{dest.relative_to(ROOT)}: {files} berkas, {dest.stat().st_size / 1024:.0f} KB")


if __name__ == "__main__":
    main()
