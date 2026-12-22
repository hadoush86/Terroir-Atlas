"""Split the terrain tiles between the two GitHub Pages sites and write data/web/tile_sites.json for the app.

Main site (hadoush86/Terroir-Atlas, gh-pages): the tiles listed in pipeline/config/main_site_tiles.json (tiles
built up to 12 Dec 2026, less the 20 Chilean ones moved on 22 Dec 2026) plus the app and data. Moved tiles stay in git.
Second site (hadoush86/Terroir-Atlas-Tiles, gh-pages): every other baked tile, at the same full quality. GitHub Pages
limits each site to 1 GB, which is why the tiles are split (Hadoush's decision, 12 Dec 2026).

Both sites are on hadoush86.github.io, so the app fetches the second site's tiles from the same origin: no CORS
setup, and the service worker caches them like local tiles. app/util.js tileBase() reads the list.

Usage: python3 tools/tile_sites.py            (writes data/web/tile_sites.json, prints the split)
       python3 tools/tile_sites.py --remote   (prints the second site's tile ids, one per line, for deploy_tiles.sh)
       python3 tools/tile_sites.py --manifest (records the second site's files and sizes from this checkout, which must hold
                                               them all, in pipeline/config/tile_site_manifest.json; tests/tile_gate.mjs reads it)
       python3 tools/tile_sites.py --missing  (second-site tiles absent from this checkout; exit code 1 if any)
"""
import json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TILES = ROOT / "data/web/tiles"
REMOTE_BASE = "https://hadoush86.github.io/Terroir-Atlas-Tiles/tiles/"


def split():
    """Second-site tiles are not in git, so a checkout without them would see almost none. The list already in
    data/web/tile_sites.json is kept and only extended: a tile once on the second site stays listed (13 Dec 2026, a deploy
    from such a checkout listed 3 instead of 610 and broke terrain loading for those regions)."""
    main = set(json.loads((ROOT / "pipeline/config/main_site_tiles.json").read_text())["tiles"])
    baked = sorted(d.name for d in TILES.iterdir() if d.is_dir() and not d.name.endswith(".partial") and (d / "meta.json").exists())
    f = ROOT / "data/web/tile_sites.json"
    known = set(json.loads(f.read_text()).get("remote", [])) if f.exists() else set()
    return [t for t in baked if t in main], sorted((set(baked) - main) | (known - main))


def missing_local():
    """Second-site tiles that this checkout does not have (deploy_tiles.sh must not run then)."""
    return [t for t in split()[1] if not (TILES / t / "meta.json").exists()]


if __name__ == "__main__":
    main, remote = split()
    if "--missing" in sys.argv:
        m = missing_local()
        if m:
            print("\n".join(m))
        sys.exit(1 if m else 0)
    if "--manifest" in sys.argv:
        if missing_local():
            sys.exit("this checkout lacks second-site tiles; manifest not written")
        def not_json(c):
            raise ValueError(f"{c} is not JSON; browsers cannot read this file")
        for t in remote:
            files = json.loads((TILES / t / "meta.json").read_text(), parse_constant=not_json).get("files", {})
            lost = [f for f in files.values() if not (TILES / t / f).exists()]
            if lost:
                sys.exit(f"{t}: {lost} named in meta.json but missing; manifest not written")
        man = {t: {f.name: f.stat().st_size for f in sorted((TILES / t).iterdir()) if f.is_file()} for t in remote}
        (ROOT / "pipeline/config/tile_site_manifest.json").write_text(json.dumps(man, separators=(",", ":")).replace("},", "},\n") + "\n")
        print(f"manifest: {len(man)} tiles")
        sys.exit(0)
    if "--remote" in sys.argv:
        if remote:
            print("\n".join(remote))
        sys.exit(0)
    (ROOT / "data/web/tile_sites.json").write_text(json.dumps({"remote_base": REMOTE_BASE, "remote": remote}, separators=(",", ":")))
    print(f"main site: {len(main)} tiles; second site: {len(remote)} tiles")
