"""Flat satellite views for wine areas that have a position but no 3D terrain tile (16 Dec 2026, owner request).

These areas are points only (no official outline, so no terrain bake: bake.py needs location.boundary_file). Each one
gets a square true-colour Sentinel-2 composite centred on its point, made exactly like the terrain tiles' imagery
(bake.bake_imagery: growing-season median of the least-cloudy L2A scenes of the last five years, SCL cloud mask).
The app shows it as a flat 2D view (meta.flat) with the label at the point; it never claims an outline or terrain.

Output per area, data/web/tiles/s-<region id>/:
  image.webp  up to 1536 px square, 10-30 m per pixel (Sentinel-2's native resolution is 10 m)
  meta.json   bounds, UTM grid, imagery provenance, flat: true. No "members": build_web.py must not count it as 3D.

Size of the square: the area's approximate bbox, clamped to 12-48 km (large regions get a 48 km view around the point).
Run: .venv/bin/python pipeline/src/bake_sat.py [--workers 6] [--only id,id]   then build_web_light.py and make_thumbs.py
"""
import argparse, datetime as dt, json, math, sys, traceback
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bake as B  # noqa: E402
from PIL import Image  # noqa: E402
from pyproj import Transformer  # noqa: E402
from rasterio.transform import from_origin  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
WEB = ROOT / "data/web"
MAX_PX, MIN_KM, MAX_KM = 1536, 12.0, 48.0


def side_km(r):
    b = r.get("bbox")
    if not b:
        return MIN_KM
    lat = (b[1] + b[3]) / 2
    w = (b[2] - b[0]) * 111.32 * math.cos(math.radians(lat))
    h = (b[3] - b[1]) * 110.57
    return max(MIN_KM, min(MAX_KM, max(w, h)))


def grid_for(lon, lat, side_m):
    crs = B.utm_crs(lon, lat)
    fwd = Transformer.from_crs(4326, crs, always_xy=True).transform
    inv = Transformer.from_crs(crs, 4326, always_xy=True).transform
    cx, cy = fwd(lon, lat)
    px = int(min(MAX_PX, max(768, side_m / 10)))
    res = side_m / px
    x0, y1 = cx - side_m / 2, cy + side_m / 2
    corners = [inv(x, y) for x, y in ((x0, y1 - side_m), (x0, y1), (x0 + side_m, y1 - side_m), (x0 + side_m, y1))]
    ll = (min(p[0] for p in corners), min(p[1] for p in corners), max(p[0] for p in corners), max(p[1] for p in corners))
    return {"crs": crs, "transform": from_origin(x0, y1, res, res), "width": px, "height": px, "res": res,
            "bounds_ll": ll, "bounds_utm": (x0, y1 - side_m, x0 + side_m, y1)}, px


def bake_one(r):
    tid = "s-" + r["id"]
    out = WEB / "tiles" / tid
    if (out / "meta.json").exists():
        return tid, "skip"
    lon, lat = r["xy"]
    side_m = side_km(r) * 1000
    grid, px = grid_for(lon, lat, side_m)
    img, imeta = B.bake_imagery(grid, lat, px, per_tile_n=6, fill_partial=True)
    tmp = WEB / "tiles" / (tid + ".partial")
    tmp.mkdir(parents=True, exist_ok=True)
    Image.fromarray(img).save(tmp / "image.webp", "WEBP", quality=80, method=6)
    g = 64  # the flat sheet needs only a coarse grid
    meta = {"tile": tid, "flat": True, "region": r["id"],
            "note": "Satellite view around the area's approximate position. No official outline is available, so there is no 3D terrain.",
            "bounds": [round(v, 6) for v in grid["bounds_ll"]], "crs": grid["crs"].to_string(),
            "bounds_utm": [round(v, 2) for v in grid["bounds_utm"]],
            "grid": {"width": g, "height": g, "res_m": round(side_m / g, 3)}, "exaggeration": 1, "z_range_m": [0, 0],
            "files": {"image": "image.webp"},
            "imagery": {"product": "Sentinel-2 L2A", "collection": "sentinel-2-c1-l2a", "file": "image.webp", "px": px,
                        "res_m": round(side_m / px, 2), **{k: imeta[k] for k in ("date_range", "n_used", "mgrs_tiles", "holes_pct")}},
            "baked_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), "sources": [B.src("s2")]}
    (tmp / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, separators=(",", ":")))
    tmp.rename(out)
    return tid, f"ok {px}px {meta['imagery']['res_m']} m/px {imeta['n_used']} scenes holes {imeta['holes_pct']}%"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    regs = json.loads((WEB / "regions.json").read_text())
    todo = [r for r in regs if not r.get("tile") and r.get("xy")]
    if a.only:
        keep = set(a.only.split(","))
        todo = [r for r in todo if r["id"] in keep]
    print(len(todo), "areas to bake", flush=True)
    with ProcessPoolExecutor(a.workers) as ex:
        futs = {ex.submit(bake_one, r): r["id"] for r in todo}
        for f in as_completed(futs):
            try:
                tid, msg = f.result()
                print(tid, msg, flush=True)
            except Exception as e:
                print("FAIL", futs[f], type(e).__name__, e, flush=True)
                traceback.print_exc(limit=1)


if __name__ == "__main__":
    main()
