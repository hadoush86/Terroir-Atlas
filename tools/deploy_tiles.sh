#!/usr/bin/env bash
# Deploy the terrain tiles that live on the second (hadoush86/Terroir-Atlas-Tiles) or third (hadoush86/Terroir-Atlas-Tiles-2)
# GitHub Pages site, force-pushed to its orphan gh-pages branch like tools/deploy_pages.sh does for the main site. Which tiles go there: tools/tile_sites.py.
# Order: third, second, then tools/deploy_pages.sh. A tile that moves to the third site must answer there before the second
# site drops it, so "second" first asks the third site for every one of its tiles.
# Run tools/deploy_tiles.sh BEFORE tools/deploy_pages.sh, so the app never lists a tile that is not online yet.
# One-time setup by the account owner: the repository must be public, with Settings -> Pages -> Source = gh-pages (root).
# Usage: tools/deploy_tiles.sh second|third [--dry-run]
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
SITE="${1:-}"
[ $# -le 1 ] || [ "$2" = "--dry-run" ] || { echo "unknown option: $2" >&2; exit 2; }
case "$SITE" in
  second) REPO=Terroir-Atlas-Tiles ;;
  third) REPO=Terroir-Atlas-Tiles-2 ;;
  *) echo "Usage: tools/deploy_tiles.sh second|third [--dry-run]" >&2; exit 2 ;;
esac
OUT="${TMPDIR:-/tmp}/terroir-atlas-tiles-$SITE"
REMOTE="${TILES_REMOTE:-https://github.com/hadoush86/$REPO}"
rm -rf "$OUT" && mkdir -p "$OUT/tiles"
cd "$ROOT"
python3 tools/tile_sites.py
# most tiles of the tile sites are not in git: a checkout without all of them would publish a site with tiles missing
if ! python3 tools/tile_sites.py --missing >/dev/null; then
  echo "This checkout lacks $(python3 tools/tile_sites.py --missing | wc -l) tiles of the tile sites; not deploying the tile site." >&2; exit 1; fi
python3 tools/tile_sites.py --site "$SITE" | while read -r t; do [ -n "$t" ] || continue; cp -r "data/web/tiles/$t" "$OUT/tiles/"; done
python3 tools/tile_sites.py --manifest   # what the tile sites hold; commit it, tests/tile_gate.mjs checks against it
if [ "$SITE" = second ]; then node tests/tile_gate.mjs --online=third; else node tests/tile_gate.mjs; fi
N=$(ls "$OUT/tiles" | wc -l)
cat > "$OUT/index.html" <<EOF
<!doctype html><meta charset="utf-8"><title>Terroir Atlas terrain tiles</title>
<p>Terrain tiles for <a href="https://hadoush86.github.io/Terroir-Atlas/">Terroir Atlas</a> ($N tiles). Copernicus DEM,
Sentinel-2 imagery, SoilGrids; sources and licences are listed in each tile's meta.json.</p>
EOF
touch "$OUT/.nojekyll"
find "$OUT" -name .DS_Store -delete
du -sh "$OUT"
SIZE_MB=$(du -sm "$OUT" | cut -f1)
if [ "$SIZE_MB" -gt 950 ]; then echo "Tile site is ${SIZE_MB} MB: over the GitHub Pages 1 GB limit, aborting." >&2; exit 1; fi
[ "${2:-}" = "--dry-run" ] && { echo "dry run: tile site assembled in $OUT ($N tiles)"; exit 0; }
cd "$OUT"
git init -q -b gh-pages
git add -A
git -c user.name="$(git -C "$ROOT" config user.name || echo deploy)" -c user.email="$(git -C "$ROOT" config user.email || echo deploy@localhost)" \
  commit -q -m "Deploy Terroir Atlas terrain tiles ($N) from $(git -C "$ROOT" rev-parse --short HEAD)"
git push -f "$REMOTE" gh-pages:gh-pages
echo "Pushed $N tiles to $REMOTE gh-pages."
