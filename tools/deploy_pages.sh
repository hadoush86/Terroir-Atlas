#!/usr/bin/env bash
# Assemble the static site and force-push it to the orphan `gh-pages` branch (no history kept, so tile binaries never
# accumulate in git). GitHub Pages serves it once the repo owner sets Settings -> Pages -> Source = gh-pages (root).
# Usage: tools/deploy_pages.sh [--dry-run]
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
OUT="${TMPDIR:-/tmp}/terroir-atlas-site"
rm -rf "$OUT" && mkdir -p "$OUT/data"
cd "$ROOT"
node tests/version.mjs        # version.json, sw.js and the app must name the same release
python3 tests/page_lock.py    # no page file changed that nobody accepted by name (tools/accept_pages.py)
python3 tests/rebuild_gate.py # a rebuild on a copy gives exactly these pages, so it cannot bring older text back
python3 tests/facts_gate.py   # guide figures, sources, dates and producer lists against the reviewed copy
node tests/offline_gate.mjs    # areas saved for offline: every file of a page is kept, and a release never clears them
node tests/plates_gate.mjs     # painted grape plates: picture, traits, sources and caption belong together
node tests/content_gate.mjs   # publish checklist: no working notes or placeholders may ship
node tests/legal_gate.mjs     # no page says that no rules are published while it gives a limit itself
python3 tools/tile_sites.py   # data/web/tile_sites.json: which tiles the second and third sites serve
node tests/tile_gate.mjs --online   # every referenced tile resolves, and the tile sites really serve their share
cp -r index.html manifest.webmanifest sw.js version.json app vendor icons "$OUT/"
cp -r data/web data/regions data/wines data/typical data/curated data/somm data/grapes data/boundaries data/countries.json "$OUT/data/"
find "$OUT/data/web/tiles" -maxdepth 1 -name "*.partial" -exec rm -rf {} +   # tiles still being baked
# tiles served by the second and third sites (tools/deploy_tiles.sh) stay out of this one
python3 tools/tile_sites.py --remote | while read -r t; do [ -n "$t" ] || continue; rm -rf "$OUT/data/web/tiles/$t"; done
# every tile a region points to must be on this site or listed for a tile site, or the app shows "did not load"
python3 - "$OUT" <<'PY'
import json, sys, pathlib
out = pathlib.Path(sys.argv[1]); web = out / "data/web"
ts = json.loads((web / "tile_sites.json").read_text()); second, third = set(ts["remote"]), set(ts["third"]); remote = second | third
regs = json.loads((web / "regions.json").read_text())
ref = {r["tile"] for r in regs if r.get("tile")} | {r["sat"] for r in regs if r.get("sat")}
lost = sorted(t for t in ref if t not in remote and not (web / "tiles" / t / "meta.json").exists())
if lost:
    sys.exit(f"{len(lost)} tiles are referenced but on none of the three sites, e.g. {lost[:5]}")
print(f"tile check: {len(ref)} referenced tiles, {len(ref & second)} on the second site, {len(ref & third)} on the third, the rest here")
PY
touch "$OUT/.nojekyll"   # serve files as-is (no Jekyll processing)
find "$OUT" -name .DS_Store -delete
du -sh "$OUT"
SIZE_MB=$(du -sm "$OUT" | cut -f1)
if [ "$SIZE_MB" -gt 950 ]; then echo "Site is ${SIZE_MB} MB: over the GitHub Pages 1 GB limit, aborting." >&2; exit 1; fi
[ "${1:-}" = "--dry-run" ] && { echo "dry run: site assembled in $OUT"; exit 0; }
REMOTE="$(git -C "$ROOT" remote get-url origin)"
cd "$OUT"
git init -q -b gh-pages
git add -A
git -c user.name="$(git -C "$ROOT" config user.name || echo deploy)" -c user.email="$(git -C "$ROOT" config user.email || echo deploy@localhost)" \
  commit -q -m "Deploy Terroir Atlas site from $(git -C "$ROOT" rev-parse --short HEAD)"
git push -f "$REMOTE" gh-pages:gh-pages
echo "Pushed gh-pages. Enable it once: Settings -> Pages -> Build and deployment -> Source: Deploy from a branch -> gh-pages / (root)."
