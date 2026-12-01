#!/usr/bin/env bash
# render-banner.sh <banner.html> <out.png>
#   Renders the #capture element of a partner-insertion banner to PNG at 4×
#   (RENDER_SCALE overrides). The banner's #capture is 636×156 CSS px, so the PNG
#   comes out 2544×624: Substack shows it ~600 px wide and 2× looked soft on
#   retina. Logos go in as SVG or as rasters at least 4× their CSS size.
#   Chromium headless with a throwaway profile, on the Pi (chromium) and on the
#   Mac (Google Chrome).
set -euo pipefail

HTML="$(cd "$(dirname "${1:?uso: render-banner.sh <banner.html> <out.png>}")" && pwd)/$(basename "$1")"
OUT="${2:?uso: render-banner.sh <banner.html> <out.png>}"
REPO="$(cd "$(dirname "$0")/../.." && pwd)"

if [ -z "${CHROMIUM_BIN:-}" ]; then
  for b in chromium chromium-browser "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"; do
    if command -v "$b" >/dev/null 2>&1 || [ -x "$b" ]; then CHROMIUM_BIN="$b"; break; fi
  done
fi
[ -n "${CHROMIUM_BIN:-}" ] || { echo "ERRO: sem chromium/chrome"; exit 1; }
export CHROMIUM_BIN
export RENDER_SCALE="${RENDER_SCALE:-4}"

exec node "$REPO/.claude/skills/chart-post/headless-render.js" render "$HTML" "$OUT"
