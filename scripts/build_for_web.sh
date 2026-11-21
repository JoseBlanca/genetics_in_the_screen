#!/bin/sh
# Build the movies site into the folder given as the only argument.
# This is the single, stable interface used by the jblanca.net site build
# (web_jblanca/building_scripts/build_web.py). What happens inside may change
# (e.g. which ratings the charts use); the interface does not.
#   usage: build_for_web.sh OUTPUT_DIR
set -eu
[ $# -eq 1 ] || { echo "usage: $0 OUTPUT_DIR" >&2; exit 2; }
OUT=$(cd "$(dirname "$1")" 2>/dev/null && pwd)/$(basename "$1") || OUT="$1"
cd "$(dirname "$0")/.."
# The charts and evaluation sections come from the cross-checked evaluation in data/titles.
uv run --quiet scripts/build_site.py --out "$OUT"
