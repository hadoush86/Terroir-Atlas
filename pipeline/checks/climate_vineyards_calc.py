"""How pipeline/content/climate_vineyards.json was worked out (10.182). Run by hand; the routine rebuild only reads the result.

The climate of a terrain tile averages the whole area. For the 80 areas named in the content file that average took in mountains
or cold land without vines. This works out averages over the mapped vineyards instead:
  parcels   vineyard outlines inside each official boundary (Overture Maps release 2026-12-16.0, from OpenStreetMap, ODbL)
  grids     TerraClimate v1.1 for each year 1991 to 2020 (about 4 km) and CHELSA V2.1 (about 1 km), cut to each area
  altitude  height of the vineyards (Copernicus GLO-90)
  write     averages, station comparison, content file
In every TerraClimate square with vineyards the monthly temperatures are moved by the difference that CHELSA gives between the
vineyards and the whole square; squares are weighted by the vineyard area in them. TerraClimate v1.1 is built on CHELSA, so the
two are not independent: the only outside check is the comparison with weather stations. Rain is not published: moved the same
way it came out far above two of the three stations read (rain_check), and a Köppen type is given only where it is the same
with 30 % less and 20 % more rain, 0.7 °C more or less all year and 2 °C more or less in the three coldest months.

Usage: WORK=/some/empty/folder python climate_vineyards_calc.py parcels|grids|altitude|write
"""
import concurrent.futures as cf, io, json, math, os, pathlib, pickle, re, sys, time
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / 'pipeline/content/climate_vineyards.json'
W = pathlib.Path(os.environ.get('WORK', '/tmp/climate_vineyards'))
sys.path.insert(0, str(ROOT / 'pipeline/src'))
import climate as C  # noqa: E402

S3 = 'https://overturemaps-us-west-2.s3.us-west-2.amazonaws.com/'
RELEASE = 'release/2026-12-16.0/theme%3Dbase/type%3Dland_use/'
DAYS = np.array(C.DAYS)
SIZE = 1 / 30   # TerraClimate square, degrees
MIN_PARCELS, MIN_HA = 5, 100   # left off below both


def content():
    return json.loads(OUT.read_text('utf8'))


def ids():
    c = content()
    return sorted({*c['areas'], *c['left_off']})


def outlines(names):
    """Official outline per area; areas that share one outline are worked out once (first name)."""
    from shapely import make_valid
    from shapely.geometry import shape
    out, same = {}, {}
    for i in names:
        loc = json.loads((ROOT / f'data/regions/{i}.json').read_text('utf8'))['location']
        if not loc.get('boundary_file'):
            continue
        g = make_valid(shape(json.loads((ROOT / 'data' / loc['boundary_file']).read_text('utf8'))['features'][0]['geometry']))
        twin = next((k for k, o in out.items() if o.bounds == g.bounds and o.equals(g)), None)
        if twin: same[i] = twin
        else: out[i] = g
    return out, same


def km2(g):
    return g.area * 111.32 * 110.574 * math.cos(math.radians(g.centroid.y))


def parts(i):
    u = pickle.load(open(W / f'v_{i}.pkl', 'rb'))
    return list(getattr(u, 'geoms', [u])) if u is not None else []


# ---------------------------------------------------------------- parcels
class Remote(io.RawIOBase):
    """A file on the open bucket, read in ranges."""
    def __init__(self, key, size):
        import requests
        self.url, self.size, self.at, self.http = S3 + key.replace('=', '%3D'), size, 0, requests.Session()
    def seekable(self): return True
    def readable(self): return True
    def tell(self): return self.at
    def seek(self, o, w=0):
        self.at = o if w == 0 else self.at + o if w == 1 else self.size + o
        return self.at
    def readinto(self, b):
        d = self.read(len(b)); b[:len(d)] = d
        return len(d)
    def read(self, n=-1):
        import requests
        n = self.size - self.at if n < 0 else n
        if n == 0 or self.at >= self.size: return b''
        for t in range(5):
            try:
                r = self.http.get(self.url, headers={'Range': f'bytes={self.at}-{min(self.at + n, self.size) - 1}'}, timeout=120)
                r.raise_for_status(); break
            except requests.RequestException:
                if t == 4: raise
                time.sleep(2 * (t + 1))
        self.at += len(r.content)
        return r.content


def parcels():
    import pyarrow.compute as pc, pyarrow.parquet as pq, requests
    from shapely import STRtree, from_wkb, make_valid
    from shapely.ops import unary_union
    geo, _ = outlines(ids())
    boxes = [g.bounds for g in geo.values()]
    hit = lambda a: any(a[0] <= q[2] and a[2] >= q[0] and a[1] <= q[3] and a[3] >= q[1] for q in boxes)
    listing = requests.get(f'{S3}?list-type=2&prefix={RELEASE}', timeout=60).text
    files = [(a, int(b)) for a, b in re.findall(r'<Key>(.*?)</Key>.*?<Size>(\d+)</Size>', listing)]

    def job(kn):
        f = pq.ParquetFile(Remote(*kn)); m = f.metadata; out = []
        nm = [m.schema.column(j).path for j in range(m.num_columns)]
        ix, ci = [nm.index('bbox.' + c) for c in ('xmin', 'ymin', 'xmax', 'ymax')], nm.index('class')
        for r in range(m.num_row_groups):
            rg = m.row_group(r); st = [rg.column(j).statistics for j in ix]; cs = rg.column(ci).statistics
            if not hit((st[0].min, st[1].min, st[2].max, st[3].max)) or (cs and cs.has_min_max and (cs.min > 'vineyard' or cs.max < 'vineyard')): continue
            t = f.read_row_group(r, columns=['geometry', 'bbox', 'class']); t = t.filter(pc.equal(t['class'], 'vineyard'))
            out += [w for w, b in zip(t['geometry'].to_pylist(), t['bbox'].to_pylist()) if hit((b['xmin'], b['ymin'], b['xmax'], b['ymax']))]
        return out
    with cf.ThreadPoolExecutor(12) as ex:
        v = [make_valid(from_wkb(w)) for o in ex.map(job, files) for w in o]
    tree, share = STRtree(v), {}
    for i, a in geo.items():
        p = [v[j] if a.contains(v[j]) else v[j].intersection(a) for j in tree.query(a, predicate='intersects')]
        p = [q for q in p if q.area > 0]; u = unary_union(p) if p else None
        share[i] = {'n': len(p), 'ha': round(km2(u) * 100, 1) if u else 0}
        pickle.dump(u, open(W / f'v_{i}.pkl', 'wb'))
    (W / 'share.json').write_text(json.dumps(share))
    print(len(v), 'vineyard outlines read,', len(share), 'areas')


# ---------------------------------------------------------------- grids
def grid(i):
    from shapely.ops import unary_union
    tc, ch = W / 'tc' / f'{i}.pkl', W / 'ch2' / f'{i}.pkl'
    u = unary_union(parts(i))
    if not tc.exists():
        try: g = C.terraclimate_fetch(u.bounds, u.centroid.y)
        except Exception: g = same_squares(u)
        pickle.dump(g, open(tc, 'wb'))
    if not ch.exists():
        f = pickle.load(open(tc, 'rb')); m = .02   # CHELSA must cover the edge squares fully
        pickle.dump(C.chelsa_fetch((f['lon'].min() - m, f['lat'].min() - m, f['lon'].max() + m, f['lat'].max() + m), f['lat_ref']), open(ch, 'wb'))
    return i


def same_squares(u):
    """Some years come back one row or column longer than others: cut every year to the same squares."""
    w, s, e, n = u.bounds; p = .05; get = C._ncss_grid
    la = np.array([(k + .5) * SIZE for k in range(-2700, 2700) if s - p <= (k + .5) * SIZE <= n + p])[::-1]
    lo = np.array([(k + .5) * SIZE for k in range(-5400, 5400) if w - p <= (k + .5) * SIZE <= e + p])
    def cut(v, y, bb):
        a, A, O = get(v, y, (w - p - SIZE, s - p - SIZE, e + p + SIZE, n + p + SIZE))
        y_, x_ = [int(np.abs(A - x).argmin()) for x in la], [int(np.abs(O - x).argmin()) for x in lo]
        assert max(abs(A[y_] - la).max(), abs(O[x_] - lo).max()) < 2e-3
        return a[:, y_][:, :, x_], la, lo
    C._ncss_grid = cut
    try: return C.terraclimate_fetch(u.bounds, u.centroid.y)
    finally: C._ncss_grid = get


# ---------------------------------------------------------------- altitude
def altitude(i):
    import rasterio
    from rasterio.features import rasterize
    from shapely.geometry import box, mapping
    B = 1 / 120; cells = {}; rows = []
    for p in parts(i):
        x0, y0, x1, y1 = p.bounds
        for a in range(math.floor(x0 / B), math.floor(x1 / B) + 1):
            for b in range(math.floor(y0 / B), math.floor(y1 / B) + 1):
                c = box(a * B, b * B, (a + 1) * B, (b + 1) * B); q = p if c.contains(p) else p.intersection(c)
                if q.area > 0: cells.setdefault((a, b), []).append(q)
    by = {}
    for (a, b), q in cells.items(): by.setdefault((math.floor((b + .5) * B), math.floor((a + .5) * B)), []).append((a, b, q))
    with rasterio.Env(GDAL_DISABLE_READDIR_ON_OPEN='EMPTY_DIR', GDAL_HTTP_MAX_RETRY='4', GDAL_HTTP_RETRY_DELAY='1'):
        for (la, ln), l in by.items():
            n = f"Copernicus_DSM_COG_30_{'N' if la >= 0 else 'S'}{abs(la):02d}_00_{'E' if ln >= 0 else 'W'}{abs(ln):03d}_00_DEM"
            with rasterio.open(f'/vsicurl/https://copernicus-dem-90m.s3.eu-central-1.amazonaws.com/{n}/{n}.tif') as d:
                for a, b, q in l:
                    w = rasterio.windows.from_bounds(a * B, b * B, (a + 1) * B, (b + 1) * B, d.transform).round_offsets().round_lengths()
                    z = d.read(1, window=w, boundless=True, fill_value=np.nan).astype(float)
                    m = rasterize([(mapping(g), 1) for g in q], out_shape=z.shape, transform=d.window_transform(w), all_touched=True).astype(bool) & np.isfinite(z)
                    if m.any(): rows.append((sum(g.area for g in q) * math.cos(math.radians(b * B)), z[m].mean(), z[m].min(), z[m].max()))
    k = np.array(rows)
    return i, {'zvine': round(float(k[:, 0] @ k[:, 1] / k[:, 0].sum())), 'zmin': round(float(k[:, 2].min())), 'zmax': round(float(k[:, 3].max()))}


# ---------------------------------------------------------------- averages
def fine(i):
    f = pickle.load(open(W / 'ch2' / f'{i}.pkl', 'rb')); ny, nx = f['shape']; t = f['tr']
    return f, t.c + t.a * (np.arange(nx) + .5), t.f + t.e * (np.arange(ny) + .5)


def weights(P, lon, lat):
    """Vineyard area (km2) inside each square of a grid."""
    from shapely import box, bounds
    dx, dy = abs(lon[1] - lon[0]), abs(lat[1] - lat[0]); w = np.zeros((len(lat), len(lon))); l0, t0 = lon.min(), lat.min(); up = lat[1] > lat[0]
    for p, (x0, y0, x1, y1) in zip(P, bounds(np.array(P, dtype=object))):
        i0, i1, j0, j1 = (int(round(v)) for v in ((x0 - l0) / dx, (x1 - l0) / dx, (y0 - t0) / dy, (y1 - t0) / dy))
        for i in range(max(i0, 0), min(i1, len(lon) - 1) + 1):
            for j in range(max(j0, 0), min(j1, len(lat) - 1) + 1):
                cx, cy = l0 + i * dx, t0 + j * dy
                a = p.area if (i0 == i1 and j0 == j1) else p.intersection(box(cx - dx / 2, cy - dy / 2, cx + dx / 2, cy + dy / 2)).area
                w[j if up else len(lat) - 1 - j, i] += a * math.cos(math.radians(cy)) * 111.32 * 110.574
    return w


def inside(axis, at):
    return np.where(abs(axis - at) < SIZE / 2)[0]


def average(i):
    f = pickle.load(open(W / 'tc' / f'{i}.pkl', 'rb')); c, clon, clat = fine(i); w1 = weights(parts(i), clon, clat)
    lat, lon, T, ok = f['lat'], f['lon'], c['ix']['tm'], c['finite']; gs, hg = C.season_months(f['lat_ref']); K = C.huglin_k(f['lat_ref'])
    acc, used, n = None, 0, 0
    for a in range(len(lat)):
        for b in range(len(lon)):
            g = np.ix_(inside(clat, lat[a]), inside(clon, lon[b])); w = w1[g].sum()
            if w == 0: continue
            o = ok[g]; ww = w1[g] * o
            assert f['finite'][a, b] and o.sum() == 16 and ww.sum() > 0, f'{i}: a square with vineyards has no climate'
            ratio = lambda x: ((x * ww[..., None]).sum((0, 1)) / ww.sum(), x[o].mean(0))
            v, m = ratio(T[g]); pv, pm = ratio(c['pr'][g])
            y0 = f['ix']['tm'][:, a, b]; y = y0 + v - m; rain = f['pr_norm'][a, b] * pv / np.maximum(pm, 1e-6)
            heat = lambda x: (np.maximum(x[:, hg] + 3 - 10, 0) * DAYS[hg]).sum(1) * K
            hug = np.maximum(f['ix']['huglin'][:, a, b] + heat(y) - heat(y0), 0)
            row = [y[:, gs].mean(1), (np.maximum(y[:, gs] - 10, 0) * DAYS[gs]).sum(1), hug, y.mean(0), rain]
            acc = [x * w + (z if acc else 0) for x, z in zip(row, acc or row)]; used += w; n += 1
    assert abs(used / w1.sum() - 1) < 1e-6, f'{i}: vineyards lost at the edge'
    gst, gdd, hug, t, rain = [x / used for x in acc]; t = [round(float(x), 1) for x in t]; full = lambda x: int(round(float(x)))
    # A type is given only where it stays the same with 30 % less to 20 % more rain, 0.7 °C cooler or warmer all year, and the
    # three coldest months 2 °C cooler or warmer: winter months were not compared with the stations.
    cold = np.isin(np.arange(12), np.argsort(t)[:3])
    kinds = {C.koppen(np.array(t) + d + cold * c, rain * k, f['lat_ref']) for k in (.7, .8, .9, 1, 1.1, 1.2) for d, c in ((0, 0), (-.7, 0), (.7, 0), (0, -2), (0, 2))}
    return {'gst_c': round(float(gst.mean()), 1), 'gst_c_sd': round(float(gst.std()), 1), 'gdd_winkler': full(gdd.mean()), 'gdd_winkler_sd': full(gdd.std()),
            'huglin': full(hug.mean()), 'huglin_sd': full(hug.std()), 'koppen': kinds.pop() if len(kinds) == 1 else None, 'monthly_tmean_c': t, 'squares': n}


def station(s):
    """The same method at a weather station: its square, moved to the fine square the station stands in."""
    la, lo, v = s['lat'], s['lon'], np.array(s['monthly_apr_oct_c'])
    for p in sorted((W / 'tc').glob('*.pkl')):
        f = pickle.load(open(p, 'rb')); a, b = abs(f['lat'] - la).argmin(), abs(f['lon'] - lo).argmin()
        if abs(f['lat'][a] - la) > 1 / 59 or abs(f['lon'][b] - lo) > 1 / 59 or not f['finite'][a, b]: continue
        c, clon, clat = fine(p.stem); j, k = abs(clat - la).argmin(), abs(clon - lo).argmin(); J, I = inside(clat, f['lat'][a]), inside(clon, f['lon'][b])
        if len(J) * len(I) < 12 or abs(clat[j] - la) > .006 or abs(clon[k] - lo) > .006: continue
        T = c['ix']['tm']; m = (f['tm_norm'][a, b] + T[j, k] - T[np.ix_(J, I)].reshape(-1, 12).mean(0))[3:10]
        gdd = lambda x: int(round(float((np.maximum(x - 10, 0) * DAYS[3:10]).sum())))
        return {**s, 'difference_c': round(float(m.mean() - v.mean()), 2), 'degree_days': gdd(v), 'degree_days_worked_out': gdd(m)}
    raise SystemExit(f"{s['station']}: not on any grid")


def write():
    old = content(); share, alt = json.loads((W / 'share.json').read_text()), json.loads((W / 'dem2.json').read_text())
    _, same = outlines(ids()); areas, off = {}, {}
    few = lambda s: s['n'] < MIN_PARCELS and s['ha'] < MIN_HA
    todo = [i for i in ids() if i not in same and not few(share[i])]
    with cf.ProcessPoolExecutor(8) as ex:
        res = dict(zip(todo, ex.map(average, todo, chunksize=2))); st = list(ex.map(station, old['stations']))
    for i in ids():
        k = same.get(i, i); s = share[k]
        if few(s): off[i] = {'parcels': s['n'], 'ha': s['ha']}
        else: areas[i] = {**res[k], 'parcels': s['n'], 'ha': s['ha'], 'altitude_m': [alt[k][x] for x in ('zmin', 'zvine', 'zmax')]}
    t = json.dumps({**old, 'stations': st, 'areas': areas, 'left_off': off}, ensure_ascii=False, indent=1)
    OUT.write_text(re.sub(r'\[\s+([-\d.,\s]+?)\s+\]', lambda m: '[' + re.sub(r'\s+', ' ', m[1]) + ']', t) + '\n', 'utf8')
    print(len(areas), 'areas,', len(off), 'left off,', sum(a['koppen'] is None for a in areas.values()), 'without a Köppen type')


if __name__ == '__main__':
    step = sys.argv[1] if len(sys.argv) > 1 else ''
    for d in ('tc', 'ch2'): (W / d).mkdir(parents=True, exist_ok=True)
    if step == 'parcels': parcels()
    elif step in ('grids', 'altitude'):
        share = json.loads((W / 'share.json').read_text()); todo = sys.argv[2:] or [i for i, s in share.items() if s['n']]
        with cf.ProcessPoolExecutor(8) as ex: out = list(ex.map(grid if step == 'grids' else altitude, todo))
        if step == 'altitude' and not sys.argv[2:]: (W / 'dem2.json').write_text(json.dumps(dict(out)))
        print(step, len(out), 'areas', out[0] if sys.argv[2:] else '')
    elif step == 'write': write()
    else: sys.exit(__doc__)
