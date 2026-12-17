"""Village search (Phase 5, 17 Dec 2026): data/web/villages.json, so a French village name (e.g. "Épernay") finds the
official wine areas whose boundary contains it.

Communes: pipeline/raw/fr_basins/communes.json (INSEE code -> name, lon, lat; Wikidata, CC0). Areas: the official
boundaries of French appellations (official maps, or outlines built from the official list of villages; estimated outlines never place a village).
A village is listed under the two smallest areas whose boundary contains its centre (the village itself, then the larger
appellation), smallest first. Pure Python point-in-polygon with a bounding-box pre-filter.
Output: {"v": [[name, [region ids], 1 inside | 0 next to], ...]}
Run: python3 pipeline/src/build_villages.py
"""
import json, pathlib, unicodedata

ROOT = pathlib.Path(__file__).resolve().parents[2]
com = json.loads((ROOT / 'pipeline/raw/fr_basins/communes.json').read_text())['communes']


def rings(geom):
    polys = geom['coordinates'] if geom['type'] == 'MultiPolygon' else [geom['coordinates']]
    return polys


def inside(x, y, polys):
    for poly in polys:
        c = False
        for ring in poly:
            n = len(ring); j = n - 1
            for i in range(n):
                xi, yi = ring[i][0], ring[i][1]; xj, yj = ring[j][0], ring[j][1]
                if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / (yj - yi) + xi:
                    c = not c
                j = i
        if c:
            return True
    return False


def slug(n):
    n = unicodedata.normalize('NFKD', n.lower())
    return '-'.join(''.join(c if c.isalnum() else ' ' for c in n if not unicodedata.combining(c)).split())


areas = []
for f in sorted((ROOT / 'data/regions').glob('fr-*.json')):
    r = json.loads(f.read_text())
    loc = r.get('location') or {}
    if loc.get('boundary_source_tier') not in ('official', 'scholarly_municipal') or not loc.get('boundary_file'):
        continue
    try:
        g = json.loads((ROOT / 'data' / loc['boundary_file']).read_text())['features'][0]['geometry']
    except Exception:
        continue
    polys = rings(g)
    xs = [p[0] for poly in polys for ring in poly for p in ring]; ys = [p[1] for poly in polys for ring in poly for p in ring]
    bb = (min(xs), min(ys), max(xs), max(ys))
    # official maps trace the vineyard plots, so a village centre (houses, town hall) often lies just outside them:
    # the 0.01-degree grid cells (about 1 km) the outline passes through let a centre within about 1 km count as "next to"
    cells = {(int(p[0] * 100), int(p[1] * 100)) for poly in polys for ring in poly for p in ring}
    areas.append((r['id'], bb, (bb[2] - bb[0]) * (bb[3] - bb[1]), polys, cells))
print(len(areas), 'official French areas')
out = []
for code, (name, x, y) in com.items():
    vn = slug(name)
    cx, cy = int(x * 100), int(y * 100)
    near = {(cx + i, cy + j) for i in (-1, 0, 1) for j in (-1, 0, 1)}
    cand = [a for a in areas if a[1][0] - .02 <= x <= a[1][2] + .02 and a[1][1] - .02 <= y <= a[1][3] + .02]
    # order: the area named after the village first, then appellations before single premier/grand cru vineyards, smallest first
    key = lambda a: (0 if vn and vn in a[0] else 1, 1 if ('-premier-cru' in a[0] or '-grand-cru-' in a[0]) else 0, a[2])
    hits = sorted((a for a in cand if inside(x, y, a[3])), key=key)
    if hits:
        out.append([name, [h[0] for h in hits[:2]], 1])
        continue
    hits = sorted((a for a in cand if a[4] & near), key=key)
    if hits:
        out.append([name, [h[0] for h in hits[:2]], 0])  # 0: next to the area's plots, not inside its outline
out.sort()
(ROOT / 'data/web/villages.json').write_text(json.dumps({'about': 'French villages inside official appellation boundaries (communes: Wikidata, CC0; boundaries: INAO).', 'v': out}, ensure_ascii=False, separators=(',', ':')))
print(len(out), 'villages;', (ROOT / 'data/web/villages.json').stat().st_size, 'bytes')
