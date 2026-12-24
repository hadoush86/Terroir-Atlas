"""One flat satellite view (like bake_sat.py) without the GIS libraries: only numpy and Pillow (23 Dec 2026).

Same picture recipe as bake.bake_imagery: true-colour Sentinel-2 L2A, July and August of the last five years, least cloudy
scenes, cloud mask from SCL, per-pixel median, the same stretch. The Cloud-Optimized GeoTIFFs are read directly over HTTP
range requests, and the output grid is the scenes' own UTM zone, so no reprojection library is needed. An area must lie in
the UTM zone of the scenes that cover it. South of the equator the scenes are from January and February.

"bright" is for desert, which is pure white in the ready-made true-colour file: it reads the red, green and blue bands instead.

Run: python3 pipeline/src/bake_sat_light.py <region id> [zone] [bright]     (zone: only where the scenes near a zone edge are filed in the next one)
     then move the tile to a site list and run tools/make_thumbs.py
"""
import datetime as dt, json, math, struct, sys, urllib.request, zlib
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
WEB = ROOT / "data/web"
UA = {"User-Agent": "terroir-atlas-build"}
STAC = "https://earth-search.aws.element84.com/v1/search"
MAX_PX, MIN_KM, MAX_KM, PER_TILE = 1536, 12.0, 48.0, 6


def utm(lon, lat, zone):
    """WGS84 to UTM north (Krueger series, better than 1 mm inside a zone)."""
    a, f = 6378137.0, 1 / 298.257223563
    n = f / (2 - f)
    A = a / (1 + n) * (1 + n**2 / 4 + n**4 / 64)
    al = (n / 2 - 2 * n**2 / 3 + 5 * n**3 / 16, 13 * n**2 / 48 - 3 * n**3 / 5, 61 * n**3 / 240)
    p, l = math.radians(lat), math.radians(lon - (zone * 6 - 183))
    c = 2 * math.sqrt(n) / (1 + n)
    t = math.sinh(math.atanh(math.sin(p)) - c * math.atanh(c * math.sin(p)))
    xi, eta = math.atan2(t, math.cos(l)), math.atanh(math.sin(l) / math.sqrt(1 + t * t))
    E = eta + sum(al[j] * math.cos(2 * (j + 1) * xi) * math.sinh(2 * (j + 1) * eta) for j in range(3))
    N = xi + sum(al[j] * math.sin(2 * (j + 1) * xi) * math.cosh(2 * (j + 1) * eta) for j in range(3))
    return 500000 + 0.9996 * A * E, 0.9996 * A * N


def lonlat(x, y, zone):
    """Inverse of utm() by Newton steps on the forward formula."""
    lon, lat = zone * 6 - 183 + (x - 5e5) / 111320 / math.cos(math.radians(y / 110600)), y / 110600
    for _ in range(12):
        ex, ey = utm(lon, lat, zone)
        lon += (x - ex) / (111320 * math.cos(math.radians(lat)))
        lat += (y - ey) / 110900
    return lon, lat


def get(url, a, b):
    for i in range(4):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers={**UA, "Range": f"bytes={a}-{b}"}), timeout=60).read()
        except OSError:
            if i == 3:
                raise


class Cog:
    """Full-resolution level of a tiled, deflate-compressed, 8 or 16-bit GeoTIFF."""
    SIZE = {1: 1, 2: 1, 3: 2, 4: 4, 5: 8, 12: 8, 16: 8}
    FMT = {1: "B", 3: "H", 4: "I", 12: "d", 16: "Q"}

    def __init__(self, url):
        self.url = url
        self.head = h = get(url, 0, 262143)
        e = "<" if h[:2] == b"II" else ">"
        big = struct.unpack(e + "H", h[2:4])[0] == 43
        off = struct.unpack(e + ("Q" if big else "I"), h[8:16] if big else h[4:8])[0]
        cnt = struct.unpack_from(e + ("Q" if big else "H"), h, off)[0]
        p, step, w = off + (8 if big else 2), 20 if big else 12, 8 if big else 4
        t = {}
        for i in range(cnt):
            tag, typ = struct.unpack_from(e + "HH", h, p + i * step)
            n = struct.unpack_from(e + ("Q" if big else "I"), h, p + i * step + 4)[0]
            if typ not in self.FMT:
                continue
            at, size = p + i * step + 4 + w, n * self.SIZE[typ]
            if size > w:
                at = struct.unpack_from(e + ("Q" if big else "I"), h, at)[0]
            raw = h[at:at + size] if at + size <= len(h) else get(url, at, at + size - 1)
            t[tag] = struct.unpack(e + str(n) + self.FMT[typ], raw)
        self.w, self.h, self.tw, self.th = t[256][0], t[257][0], t[322][0], t[323][0]
        self.off, self.cnt, self.n = t[324], t[325], t.get(277, (1,))[0]
        self.pred, self.planar, self.res = t.get(317, (1,))[0], t.get(284, (1,))[0], t[33550][0]
        self.x0, self.y0 = t[33922][3], t[33922][4]
        assert t[259][0] in (8, 32946), f"compression {t[259][0]}"
        self.dt = {8: np.uint8, 16: np.uint16}[t[258][0]]
        assert (self.planar == 1 or self.n == 1), "layout not supported"

    def tile(self, r, c):
        i = r * math.ceil(self.w / self.tw) + c
        out = np.zeros((self.th, self.tw, self.n), self.dt)
        if self.cnt[i]:
            d = np.frombuffer(zlib.decompress(get(self.url, self.off[i], self.off[i] + self.cnt[i] - 1)), self.dt)
            out = d.reshape(self.th, self.tw, self.n)
            if self.pred == 2:
                out = np.cumsum(out, axis=1, dtype=self.dt)
        return out

    def sample(self, xs, ys):
        """Nearest pixels at the UTM columns xs and rows ys; 0 outside the scene."""
        ci, ri = np.floor((xs - self.x0) / self.res).astype(int), np.floor((self.y0 - ys) / self.res).astype(int)
        out = np.zeros((len(ys), len(xs), self.n), self.dt)
        okc, okr = (ci >= 0) & (ci < self.w), (ri >= 0) & (ri < self.h)
        for r in np.unique(ri[okr] // self.th):
            for c in np.unique(ci[okc] // self.tw):
                t = self.tile(int(r), int(c))
                rr, cc = np.where(okr & (ri // self.th == r))[0], np.where(okc & (ci // self.tw == c))[0]
                out[np.ix_(rr, cc)] = t[np.ix_(ri[rr] - r * self.th, ci[cc] - c * self.tw)]
        return out


def main(rid, zone=None, bright=False):
    r = next(x for x in json.loads((WEB / "regions.json").read_text()) if x["id"] == rid)
    (lon, lat), b = r["xy"], r["bbox"]
    m = math.radians((b[1] + b[3]) / 2)
    side = 1000 * max(MIN_KM, min(MAX_KM, max((b[2] - b[0]) * 111.32 * math.cos(m), (b[3] - b[1]) * 110.57)))
    zone = zone or int((lon + 180) // 6) + 1
    cx, cy = utm(lon, lat, zone)
    south = 1e7 if lat < 0 else 0  # false northing of the southern UTM zones
    cy += south
    px = int(min(MAX_PX, max(768, side / 10)))
    res, x0, y1 = side / px, cx - side / 2, cy + side / 2
    cs = [lonlat(x, y - south, zone) for x in (x0, x0 + side) for y in (y1, y1 - side)]
    ll = [min(c[0] for c in cs), min(c[1] for c in cs), max(c[0] for c in cs), max(c[1] for c in cs)]
    items = {}
    Y = dt.date.today().year
    for y in range(Y - 5, Y + (1 if south else 0)):
        q = {"collections": ["sentinel-2-c1-l2a"], "bbox": ll, "datetime": f"{y}-01-01T00:00:00Z/{y}-02-28T23:59:59Z" if south else f"{y}-07-01T00:00:00Z/{y}-08-31T23:59:59Z",
             "query": {"eo:cloud_cover": {"lt": 20}}, "limit": 250}
        d = json.load(urllib.request.urlopen(urllib.request.Request(STAC, json.dumps(q).encode(), {"Content-Type": "application/json", **UA}), timeout=60))
        for it in d["features"]:
            t = it["properties"]["grid:code"]
            if t.startswith(f"MGRS-{zone}") and it["properties"].get("s2:nodata_pixel_percentage", 100) <= 50:
                items.setdefault(t, []).append(it)
    # one tile that holds the whole square is better than two: no seam where their dates differ (it shows on lakes)
    for t in sorted(items, key=lambda t: -len(items[t])):
        g = Cog(items[t][0]["assets"]["visual"]["href"])
        if len(items) > 1 and len(items[t]) >= PER_TILE and g.x0 <= x0 and g.y0 >= y1 and g.x0 + g.w * g.res >= x0 + side and g.y0 - g.h * g.res <= y1 - side:
            items = {t: items[t]}
            break
    chosen = [i for t in sorted(items) for i in sorted(items[t], key=lambda i: i["properties"]["eo:cloud_cover"] + i["properties"]["s2:nodata_pixel_percentage"])[:PER_TILE]]
    if not chosen:
        sys.exit(f"{rid}: no clear scenes in UTM zone {zone}")
    # two samples a pixel each way, averaged: the output pixel is about twice the 10 m source pixel
    fx, fy = x0 + (np.arange(px * 2) + .5) * res / 2, y1 - (np.arange(px * 2) + .5) * res / 2

    def scene(it):
        if bright:  # surface reflectance on the scale of the true-colour file, but not cut off at 255
            rgb = np.concatenate([Cog(it["assets"][b]["href"]).sample(fx, fy) for b in ("red", "green", "blue")], 2).astype(np.int32)
            rgb = np.where(rgb == 0, 0, np.maximum((rgb - 1000) * 255 // 3558, 1))
        else:
            rgb = Cog(it["assets"]["visual"]["href"]).sample(fx, fy).astype(np.uint16)
        none = (rgb.sum(2) == 0).reshape(px, 2, px, 2).any((1, 3))
        rgb = (rgb.reshape(px, 2, px, 2, 3).sum((1, 3)) / 4).round().astype(np.uint16 if bright else np.uint8)
        scl = Cog(it["assets"]["scl"]["href"]).sample(x0 + (np.arange(px) + .5) * res, y1 - (np.arange(px) + .5) * res)[..., 0]
        rgb = np.maximum(rgb, 1)
        rgb[none | np.isin(scl, (0, 1, 3, 8, 9, 10))] = 0
        return rgb

    with ThreadPoolExecutor(4) as ex:
        st = np.stack(list(ex.map(scene, chosen)))
    comp = np.zeros((px, px, 3), np.float32)
    for y in range(0, px, 128):
        k = st[:, y:y + 128].astype(np.float32)
        k[k == 0] = np.nan
        with np.errstate(all="ignore"):
            comp[y:y + 128] = np.nanmedian(k, axis=0)
    holes = ~np.isfinite(comp).all(2)
    lo, hi = np.percentile(comp[~holes], 0.5), np.percentile(comp[~holes], 99.7)
    img = (np.clip((np.nan_to_num(comp) - lo) / max(hi - lo, 1), 0, 1) ** (0.6 if bright else 0.9) * 255).astype(np.uint8)
    tid = "s-" + rid
    out = WEB / "tiles" / tid
    out.mkdir(parents=True, exist_ok=True)
    Image.fromarray(img).save(out / "image.webp", "WEBP", quality=80, method=6)
    days = sorted(i["properties"]["datetime"][:10] for i in chosen)
    meta = {"tile": tid, "flat": True, "region": rid,
            "note": "Satellite view around the area's approximate position. No official outline is available, so there is no 3D terrain.",
            "bounds": [round(v, 6) for v in ll], "crs": f"EPSG:32{7 if south else 6}{zone:02d}",
            "bounds_utm": [round(v, 2) for v in (x0, y1 - side, x0 + side, y1)],
            "grid": {"width": 64, "height": 64, "res_m": round(side / 64, 3)}, "exaggeration": 1, "z_range_m": [0, 0],
            "files": {"image": "image.webp"},
            "imagery": {"product": "Sentinel-2 L2A", "collection": "sentinel-2-c1-l2a", "file": "image.webp", "px": px,
                        "res_m": round(res, 2), "date_range": f"{days[0]}/{days[-1]}", "n_used": len(chosen),
                        "mgrs_tiles": sorted(items), "holes_pct": round(float(holes.mean()) * 100, 2)},
            "baked_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), "sources": [S2]}
    (out / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, separators=(",", ":")))
    print(tid, px, "px", round(res, 2), "m/px", len(chosen), "scenes", days, "holes %", meta["imagery"]["holes_pct"], ll)


S2 = {"url": "https://earth-search.aws.element84.com/v1/collections/sentinel-2-c1-l2a",
      "title": "Sentinel-2 L2A Collection 1 (Earth Search STAC, Element 84; COGs on AWS Open Data)",
      "publisher": "Contains modified Copernicus Sentinel data, ESA", "tier": "official", "accessed": dt.date.today().isoformat()}
if __name__ == "__main__":
    main(sys.argv[1], next((int(a) for a in sys.argv[2:] if a.isdigit()), None), "bright" in sys.argv[2:])
