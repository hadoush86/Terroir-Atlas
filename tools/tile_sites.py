"""Split the terrain tiles between the three GitHub Pages sites and write data/web/tile_sites.json for the app.

Main site (hadoush86/Terroir-Atlas, gh-pages): the tiles listed in pipeline/config/main_site_tiles.json plus the app and data.
Third site (hadoush86/Terroir-Atlas-Tiles-2, gh-pages): the tiles listed in pipeline/config/third_site_tiles.json.
Second site (hadoush86/Terroir-Atlas-Tiles, gh-pages): every other baked tile. All at the same full quality; tiles that moved
away from the main site stay in git. GitHub Pages limits each site to 1 GB, which is why the tiles are split (Hadoush's
decisions, 12 and 22 Dec 2026).

All sites are on hadoush86.github.io, so the app fetches every tile from the same origin: no CORS setup, and the service
worker caches them like local tiles. app/util.js tileBase() reads the list.

Usage: python3 tools/tile_sites.py               (writes data/web/tile_sites.json, prints the split)
       python3 tools/tile_sites.py --remote      (prints the ids of all tiles not on the main site, one per line)
       python3 tools/tile_sites.py --site third  (prints one site's tile ids: second or third, for deploy_tiles.sh)
       python3 tools/tile_sites.py --manifest    (records both tile sites' files and sizes from this checkout, which must hold
                                                  them all, in pipeline/config/tile_site_manifest.json; tests/tile_gate.mjs reads it)
       python3 tools/tile_sites.py --missing     (tiles of the tile sites absent from this checkout; exit code 1 if any)
"""
import json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TILES = ROOT / "data/web/tiles"
REMOTE_BASE = "https://hadoush86.github.io/Terroir-Atlas-Tiles/tiles/"
THIRD_BASE = "https://hadoush86.github.io/Terroir-Atlas-Tiles-2/tiles/"


def split():
    """(main, second, third). Most second- and third-site tiles are not in git, so a checkout without them would see almost
    none. The lists already in data/web/tile_sites.json are kept and only extended: a tile once on a tile site stays listed
    (13 Dec 2026, a deploy from such a checkout listed 3 instead of 610 and broke terrain loading for those regions)."""
    main = set(json.loads((ROOT / "pipeline/config/main_site_tiles.json").read_text())["tiles"])
    third = set(json.loads((ROOT / "pipeline/config/third_site_tiles.json").read_text())["tiles"])
    if main & third:
        sys.exit(f"listed for both the main and the third site: {sorted(main & third)[:5]}")
    baked = {d.name for d in TILES.iterdir() if d.is_dir() and not d.name.endswith(".partial") and (d / "meta.json").exists()}
    f = ROOT / "data/web/tile_sites.json"
    old = json.loads(f.read_text()) if f.exists() else {}
    known = set(old.get("remote", [])) | set(old.get("third", []))
    return sorted(baked & main), sorted((baked | known) - main - third), sorted(third)


def missing_local():
    """Second- and third-site tiles that this checkout does not have (deploy_tiles.sh must not run then)."""
    _, second, third = split()
    return [t for t in second + third if not (TILES / t / "meta.json").exists()]


if __name__ == "__main__":
    main, second, third = split()
    remote = sorted(second + third)
    if "--missing" in sys.argv:
        m = missing_local()
        if m:
            print("\n".join(m))
        sys.exit(1 if m else 0)
    if "--manifest" in sys.argv:
        if missing_local():
            sys.exit("this checkout lacks tiles of the tile sites; manifest not written")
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
    if "--site" in sys.argv:
        print("\n".join({"second": second, "third": third}[sys.argv[sys.argv.index("--site") + 1]]))
        sys.exit(0)
    (ROOT / "data/web/tile_sites.json").write_text(json.dumps(
        {"remote_base": REMOTE_BASE, "remote": second, "third_base": THIRD_BASE, "third": third}, separators=(",", ":")))
    print(f"main site: {len(main)} tiles; second site: {len(second)} tiles; third site: {len(third)} tiles")
