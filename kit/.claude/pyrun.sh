#!/bin/sh
# Jalankan skrip Python 3 dengan interpreter pertama yang benar-benar berfungsi.
# Pakai: sh .claude/pyrun.sh path/ke/skrip.py [argumen...]
#
# Kenapa ada: nama interpreter beda per OS. Di Windows, python dan python3 di PATH sering hanya
# stub Microsoft Store (ada, tapi gagal dijalankan), dan instalasi python.org hanya menyediakan
# python dan py, bukan python3. Peluncur ini mencoba satu per satu dan memakai yang lolos uji.
ok() { "$@" -c "import sys; sys.exit(0 if sys.version_info[0] == 3 else 1)" >/dev/null 2>&1; }

for cmd in python3 python "py -3"; do
  # tanpa tanda kutip di $cmd: "py -3" harus terpecah jadi dua kata
  if ok $cmd; then exec $cmd "$@"; fi
done

# Windows: lokasi bawaan instalasi python.org bila PATH belum memuatnya
if command -v cygpath >/dev/null 2>&1; then
  for base in "$(cygpath -u "$LOCALAPPDATA" 2>/dev/null)/Programs/Python" "$(cygpath -u "$PROGRAMFILES" 2>/dev/null)"; do
    for p in "$base"/Python3*/python.exe; do
      if [ -x "$p" ] && ok "$p"; then exec "$p" "$@"; fi
    done
  done
fi

echo "pyrun.sh: Python 3 tidak ditemukan (dicoba: python3, python, py -3). Pasang Python 3." >&2
exit 127
