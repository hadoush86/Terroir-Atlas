"""Where a grape is planted (typical), for the grape page: data/web/planted.json (Phase 5, 17 Dec 2026).

{grape_id: [[region_id, percent_of_planted_area], ...]} from data/typical/*.json (official planting statistics:
USDA NASS, INV Argentina), plus the curated regions' named main grape. Shown apart from, and labelled differently to,
the legal "permitted by the rules" list, so New World areas without grape rules are not silently left out.
Run: python3 pipeline/src/build_planted.py
"""
import json, pathlib, collections

ROOT = pathlib.Path(__file__).resolve().parents[2]
out = collections.defaultdict(list)
for f in sorted((ROOT / 'data/typical').glob('*.json')):
    d = json.loads(f.read_text())
    for g in d['grapes']:
        if g.get('id') and g['pct'] >= 1:
            out[g['id']].append([d['id'], round(g['pct'], 1), d.get('area', {}).get('label')])
names = {v[0].lower(): k for k, v in json.loads((ROOT / 'data/web/grapes.json').read_text()).items()}
names['shiraz'] = 'syrah'  # Australia's name for Syrah (VIVC synonym)
names['meunier'] = 'pinot-meunier'  # Champagne's name for Pinot Meunier (VIVC synonym)
import re
for f in sorted((ROOT / 'data/curated').glob('*.json')):
    c = json.loads(f.read_text())
    if c.get('kind') == 'legal':
        continue
    for n in re.split(r'[,;()]| and ', c.get('grape', '')):
        gid = names.get(n.strip().lower())
        if gid and c['id'] not in [x[0] for x in out[gid]]:
            out[gid].append([c['id'], None, None])  # main grape by the region's wine body (typical), no share given
for g in out.values():
    g.sort(key=lambda x: -(x[1] if x[1] is not None else 101))
(ROOT / 'data/web/planted.json').write_text(json.dumps(out, separators=(',', ':')))
print(len(out), 'grapes;', (ROOT / 'data/web/planted.json').stat().st_size, 'bytes')
