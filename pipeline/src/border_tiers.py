"""Add each outline's boundary type to the map's border files (Phase 5 border rework, 17 Dec 2026).

t = 'o' official legal boundary, 'm' delimited from the municipalities the specification lists (scholarly or municipal
reconstruction), 'a' estimated position. The map draws them solid, dashed and dotted, with a legend.
Run after build_borders.py: python3 pipeline/src/border_tiers.py
"""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
T = {}
for f in (ROOT / 'data/regions').glob('*.json'):
    d = json.loads(f.read_text())
    if isinstance(d, dict) and 'location' in d:
        t = d['location'].get('boundary_source_tier')
        T[d['id']] = 'o' if t == 'official' else 'a' if t == 'approx' else 'm'
n = 0
for f in [ROOT / 'data/web/borders/world.json', *(ROOT / 'data/web/borders/cells').glob('*.json')]:
    fc = json.loads(f.read_text())
    for ft in fc['features']:
        ft['properties']['t'] = T.get(ft['properties'].get('id'), 'a')
    f.write_text(json.dumps(fc, separators=(',', ':'), ensure_ascii=False))
    n += 1
print(n, 'files tagged')
