"""Village search (Phase 5, 17 Dec 2026): data/web/villages.json, so a French village name (e.g. "Épernay") finds the
official wine areas whose boundary contains it.

Communes: pipeline/raw/fr_basins/communes.json (INSEE code -> name, lon, lat; Wikidata, CC0). Areas: the official
boundaries of French appellations (official maps, or outlines built from the official list of villages; estimated outlines never place a village).
A village is listed under the two smallest areas whose boundary contains its centre (the village itself, then the larger
appellation), smallest first. Pure Python point-in-polygon with a bounding-box pre-filter.
Output: {"v": [[name, [region ids]], ...]}
Run: python3 pipeline/src/build_villages.py
"""
import json, pathlib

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
    areas.append((r['id'], bb, (bb[2] - bb[0]) * (bb[3] - bb[1]), polys))
print(len(areas), 'official French areas')
out = []
for code, (name, x, y) in com.items():
    hits = [(a[2], a[0]) for a in areas if a[1][0] <= x <= a[1][2] and a[1][1] <= y <= a[1][3] and inside(x, y, a[3])]
    if hits:
        hits.sort()
        out.append([name, [h[1] for h in hits[:2]]])
out.sort()
(ROOT / 'data/web/villages.json').write_text(json.dumps({'about': 'French villages inside official appellation boundaries (communes: Wikidata, CC0; boundaries: INAO).', 'v': out}, ensure_ascii=False, separators=(',', ':')))
print(len(out), 'villages;', (ROOT / 'data/web/villages.json').stat().st_size, 'bytes')
