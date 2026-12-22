"""India becomes an app country (batch 14, 22 Dec 2026), made the way build_web.countries() makes the others.

Run once, after batch14_asia has written the Indian areas: python add_india.py <folder with ne_10m_admin_0_countries.shp>
(Natural Earth 10m, public domain, https://naciscdn.org/naturalearth/10m/cultural/ne_10m_admin_0_countries.zip). Needs shapely and pyshp.
"""
import json
import sys
from pathlib import Path

import shapefile
from shapely.geometry import mapping, shape

ROOT = Path(__file__).resolve().parents[2]
WEB = ROOT / 'data/web'
REG = {'status': 'official_partial', 'registers': ['Geographical Indications Registry, Intellectual Property India'],
       'note': 'One wine name is registered: Nashik Valley Wine (application 123, 4 August 2010). Karnataka is shown as a wine-growing area without a protected name.'}


def dump(p, o):
    p.write_text(json.dumps(o, ensure_ascii=False, separators=(',', ':')))


full = json.loads((ROOT / 'data/countries.json').read_text())
raw = (ROOT / 'data/countries.json').read_text()
c = next(c for c in full if c['iso2'] == 'IN')
c['region_register'] = REG
(ROOT / 'data/countries.json').write_text(json.dumps(full, ensure_ascii=False, indent=1) if raw.startswith('[\n {') else json.dumps(full, ensure_ascii=False))

rows = [r for r in json.loads((WEB / 'countries.json').read_text()) if r['iso'] != 'IN']
rows.append({'iso': 'IN', 'name': c['name']['en'], 'local': c['name']['local'], 'status': c['status'], 'world': c['world'], 'note': c.get('status_note'), 'political_note': c.get('political_note'),
             'overseas_of': c.get('overseas_of'), 'register': REG, 'oiv': c['oiv'], 'sources': c['sources']})
dump(WEB / 'countries.json', sorted(rows, key=lambda r: r['iso']))

r = shapefile.Reader(str(Path(sys.argv[1]) / 'ne_10m_admin_0_countries.shp'))
sr = next(s for s in r.iterShapeRecords() if s.record['ISO_A2_EH'] == 'IN')
g = shape(sr.shape.__geo_interface__).buffer(0).simplify(0.03, preserve_topology=True)
f = {'type': 'Feature', 'properties': {'iso': 'IN', 'name': 'India', 'local': c['name']['local'], 'status': c['status'], 'lbl': [round(sr.record['LABEL_X'], 2), round(sr.record['LABEL_Y'], 2), sr.record['LABELRANK']]},
     'geometry': json.loads(json.dumps(mapping(g)), parse_float=lambda x: round(float(x), 3))}
gj = json.loads((WEB / 'countries.geojson').read_text())
gj['features'] = [x for x in gj['features'] if x['properties']['iso'] != 'IN'] + [f]
dump(WEB / 'countries.geojson', gj)


def enc(ring):
    out, px, py = [], 0, 0
    for x, y in ring:
        ix, iy = round(x * 1000), round(y * 1000)
        out += [ix - px, iy - py]
        px, py = ix, iy
    return out


q = json.loads((WEB / 'countries.q.json').read_text())
gm = f['geometry']
polys = gm['coordinates'] if gm['type'] == 'MultiPolygon' else [gm['coordinates']]
q['f'] = [x for x in q['f'] if x['p']['iso'] != 'IN'] + [{'p': f['properties'], 'g': [[enc(ring) for ring in poly] for poly in polys]}]
dump(WEB / 'countries.q.json', q)

s = [e for e in json.loads((WEB / 'search.json').read_text()) if not (e['k'] == 'country' and e['id'] == 'IN')]
at = next(i for i, e in enumerate(s) if e['k'] == 'country' and e['t'] > 'India')
s.insert(at, {'k': 'country', 'id': 'IN', 't': 'India', 's': c['name']['local'], 'n': ['india', 'bharat', 'भारत']})
dump(WEB / 'search.json', s)
print('India:', len(polys), 'polygons')
