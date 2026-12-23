#!/usr/bin/env python3
"""Round photos cut over the area itself (ta-v10-146). make_thumbs.py cuts the middle of a terrain tile; on a tile shared
by many areas, or round an island, that middle can be sea or a neighbour. For the areas listed in tools/area_thumbs.json
this cuts the same tile image (Copernicus Sentinel-2) round the area's own point instead: data/web/thumbs/a-<id>.webp,
and sets "th" in data/web/regions.json, which app/look.js shows first.
Run: python3 tools/area_thumbs.py [--only id,id] [--out dir]   (--out: write there and leave regions.json alone)"""
import argparse, concurrent.futures as cf, io, json, math, pathlib, urllib.request
import threading
from PIL import Image, ImageEnhance

ROOT = pathlib.Path(__file__).resolve().parents[1]
WEB = ROOT / 'data/web'
ap = argparse.ArgumentParser(); ap.add_argument('--only', default=''); ap.add_argument('--out', default=''); a = ap.parse_args()
raw = (WEB / 'regions.json').read_text(encoding='utf-8'); regs = json.loads(raw); by = {r['id']: r for r in regs}
cfg = json.loads((ROOT / 'tools/area_thumbs.json').read_text(encoding='utf-8'))    # id -> {} or {"km": side, "xy": [lon, lat], "tile": another tile that covers it}
todo = [i for i in cfg if not a.only or i in a.only.split(',')]
sites = json.loads((WEB / 'tile_sites.json').read_text())
base = {**{t: sites['remote_base'] for t in sites['remote']}, **{t: sites['third_base'] for t in sites['third']}}
out = pathlib.Path(a.out) if a.out else WEB / 'thumbs'
cache = pathlib.Path('/tmp/area_thumbs'); cache.mkdir(exist_ok=True)


def get(t, name):
    loc = WEB / 'tiles' / t / name
    if loc.exists():
        return loc.read_bytes()
    own = ROOT / 'tools/thumb_src' / t / name      # a view baked only for a photo (bake_sat_light.py), where the tile had cloud or no data
    if own.exists():
        return own.read_bytes()
    c = cache / f'{t}-{name}'
    if not c.exists():
        with urllib.request.urlopen(urllib.request.Request(base[t] + t + '/' + name, headers={'User-Agent': 'terroir-atlas-build'}), timeout=60) as r:
            tmp = c.with_name(f'{c.name}.{threading.get_ident()}'); tmp.write_bytes(r.read()); tmp.replace(c)  # never half a file
    return c.read_bytes()


def utm(lon, lat, epsg):
    """WGS84 to UTM metres (Krueger series; well under a metre off, no library needed)."""
    zone, south = epsg % 100, epsg // 100 == 327
    n = 1 / 298.257223563 / (2 - 1 / 298.257223563); A = 6378137 / (1 + n) * (1 + n * n / 4 + n ** 4 / 64)
    al = (n / 2 - 2 * n * n / 3 + 5 * n ** 3 / 16, 13 * n * n / 48 - 3 * n ** 3 / 5, 61 * n ** 3 / 240)
    ph, la = math.radians(lat), math.radians(lon - (zone * 6 - 183)); k = 2 * math.sqrt(n) / (1 + n)
    t = math.sinh(math.atanh(math.sin(ph)) - k * math.atanh(k * math.sin(ph)))
    xi, eta = math.atan2(t, math.cos(la)), math.atanh(math.sin(la) / math.sqrt(1 + t * t))
    E = eta + sum(c * math.cos(2 * (j + 1) * xi) * math.sinh(2 * (j + 1) * eta) for j, c in enumerate(al))
    N = xi + sum(c * math.sin(2 * (j + 1) * xi) * math.cosh(2 * (j + 1) * eta) for j, c in enumerate(al))
    return 500000 + 0.9996 * A * E, 0.9996 * A * N + (1e7 if south else 0)


def one(i):
    try:
        r, o = by[i], cfg[i]
        t = o.get('tile') or r.get('tile') or r.get('sat')
        m = json.loads(get(t, 'meta.json')); x0, y0, x1, y1 = m['bounds_utm']
        im = Image.open(io.BytesIO(get(t, 'image.webp'))).convert('RGB'); W, H = im.size
        lon, lat = o.get('xy') or r['xy']; b = r.get('bbox')
        X, Y = utm(lon, lat, int(str(m['crs']).split(':')[-1]))
        res = (x1 - x0) / W
        span = max((b[2] - b[0]) * 111320 * math.cos(math.radians(lat)), (b[3] - b[1]) * 110570) if b else 12000
        side = o['km'] * 1000 if o.get('km') else max(1.1 * span, 8000, 110 * res)
        side = min(side, x1 - x0, y1 - y0)
        X0 = min(max(X - side / 2, x0), x1 - side); Y1 = max(min(Y + side / 2, y1), y0 + side)
        if not (x0 <= X <= x1 and y0 <= Y <= y1):
            return i, 'OUTSIDE TILE', t
        box = ((X0 - x0) / res, (y1 - Y1) / res, (X0 - x0 + side) / res, (y1 - Y1 + side) / res)
        c = im.crop(tuple(round(v) for v in box)).resize((192, 192), Image.LANCZOS)
        px = list(c.resize((24, 24)).get_flattened_data()); blue = sum(1 for R, G, B in px if B > R * 1.25 and B >= G * 1.02) / 576
        c = ImageEnhance.Contrast(ImageEnhance.Color(c).enhance(1.12)).enhance(1.06)
        c.save(out / f'a-{i}.webp', 'WEBP', quality=72, method=6)
        return i, 'ok', t, round(side / 1000, 1), round(box[2] - box[0]), round(blue, 2), round(sum(sum(p) for p in px) / 1728)
    except Exception as e:
        return i, 'FAIL', repr(e)[:120]


with cf.ThreadPoolExecutor(10) as ex:
    res = list(ex.map(one, todo))
if a.out:
    (out / 'log.json').write_text(json.dumps(res))
else:
    for x in res:
        if x[1] == 'ok':
            by[x[0]]['th'] = 'a-' + x[0]
    new = json.dumps(regs, ensure_ascii=False, separators=(',', ':')) + ('\n' if raw.endswith('\n') else '')
    (WEB / 'regions.json').write_text(new, encoding='utf-8')
print({k: sum(x[1] == k for x in res) for k in ('ok', 'OUTSIDE TILE', 'FAIL')}); print([x for x in res if x[1] != 'ok'][:20])
