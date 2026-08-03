#!/usr/bin/env bash
# Pemasang MasKonten.
#
# Menyalin semua perintah ke folder skill pribadi Claude Code, lalu menambal
# jalur berkas bersama supaya skrip tetap ketemu.
#
# Pakai:
#   bash install.sh              pasang untuk semua proyek (~/.claude/skills)
#   bash install.sh --project    pasang untuk proyek ini saja (./.claude/skills)
#   bash install.sh --uninstall  copot lagi
set -euo pipefail

ASAL="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TUJUAN="$HOME/.claude/skills"
LINGKUP="semua proyek"

for arg in "$@"; do
  case "$arg" in
    --project) TUJUAN="$(pwd)/.claude/skills"; LINGKUP="proyek ini saja" ;;
    --uninstall) COPOT=1 ;;
    *) echo "pilihan tidak dikenal: $arg"; exit 1 ;;
  esac
done

DAFTAR=()
for d in "$ASAL"/skills/*/; do
  [ -f "$d/SKILL.md" ] && DAFTAR+=("$(basename "$d")")
done

if [ "${COPOT:-0}" = "1" ]; then
  for n in "${DAFTAR[@]}"; do rm -rf "${TUJUAN:?}/$n"; done
  rm -rf "${TUJUAN:?}/maskonten-shared"
  echo "MasKonten dicopot dari $TUJUAN"
  exit 0
fi

mkdir -p "$TUJUAN"

# berkas bersama ditaruh di satu tempat, dipakai semua perintah
BERSAMA="$TUJUAN/maskonten-shared"
rm -rf "$BERSAMA"
mkdir -p "$BERSAMA"
cp -r "$ASAL/shared/." "$BERSAMA/"

# salin tiap perintah, lalu ganti ${CLAUDE_PLUGIN_ROOT}/shared dengan jalur nyata
for n in "${DAFTAR[@]}"; do
  rm -rf "${TUJUAN:?}/$n"
  cp -r "$ASAL/skills/$n" "$TUJUAN/$n"
  # jalur mutlak, tanpa ~ , supaya aman dipanggil dari folder mana pun
  python3 - "$TUJUAN/$n/SKILL.md" "$BERSAMA" <<'PY'
import sys, pathlib
berkas, bersama = pathlib.Path(sys.argv[1]), sys.argv[2]
t = berkas.read_text(encoding="utf-8")
berkas.write_text(t.replace("${CLAUDE_PLUGIN_ROOT}/shared", bersama), encoding="utf-8")
PY
done

echo "MasKonten terpasang untuk $LINGKUP."
echo "  lokasi   : $TUJUAN"
echo "  perintah : ${#DAFTAR[@]}"
for n in "${DAFTAR[@]}"; do echo "    /$n"; done
echo
echo "Buka ulang Claude Code, lalu ketik /maskonten-setup untuk mulai."
echo
echo "Perlu ini juga kalau belum ada:"
echo "  npm install playwright && npx playwright install chromium"
echo "  pip install pillow"
echo "Ragu? jalankan /maskonten-doctor, dia yang memeriksa."
