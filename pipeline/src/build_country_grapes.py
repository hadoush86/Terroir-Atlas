"""Signature grapes per EU country: the five varieties with the most vineyard area in the latest survey year (2020, else 2015), from Eurostat's
vineyard survey (dataset vit_t4, "Main vine varieties by age group", hectares, all ages). Eurostat data: CC BY 4.0.
Shares are of the country's total for its surveyed main varieties. Output: data/web/country_grapes.json.

Run: python3 pipeline/src/build_country_grapes.py [path to a saved vit_t4 JSON for 2020]
"""
import json, pathlib, sys, unicodedata, urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[2]
URL = 'https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/vit_t4?format=JSON&lang=EN&unit=HA&age=TOTAL'
GEO = {'EL': 'GR', 'UK': 'GB'}
SRC = {'url': 'https://ec.europa.eu/eurostat/databrowser/view/vit_t4/default/table?lang=en',
       'title': 'Main vine varieties by age group (vit_t4), vineyard surveys 2015 and 2020, hectares', 'publisher': 'Eurostat (CC BY 4.0)',
       'accessed': '2026-12-16', 'tier': 'official'}


def norm(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    return ' '.join(s.replace('-', ' ').split())


def main():
    d = json.load(open(sys.argv[1])) if len(sys.argv) > 1 else json.load(urllib.request.urlopen(urllib.request.Request(URL, headers={'User-Agent': 'TerroirAtlas/1.0'})))
    dims, size, val = d['id'], d['size'], d['value']
    idx = {k: d['dimension'][k]['category']['index'] for k in dims}
    lab = d['dimension']['vinevar']['category']['label']

    def get(**kw):
        pos = 0
        for k, n in zip(dims, size):
            pos = pos * n + idx[k][kw[k]]
        return val.get(str(pos))
    grapes = json.loads((ROOT / 'data/web/grapes.json').read_text())
    by = {}
    for gid, names in grapes.items():
        for n in (x for x in names if isinstance(x, str)):
            by.setdefault(norm(n), gid)
    out = {}
    for geo in idx['geo']:
        if len(geo) != 2 or geo == 'EU':
            continue
        for yr in sorted(idx['time'], reverse=True):
            base = dict(freq='A', age='TOTAL', unit='HA', geo=geo, time=yr)
            tot = get(vinevar='VIM_TOT', **base)
            if tot:
                break
        else:
            continue
        rows = []
        for v in idx['vinevar']:
            if v.endswith('_TOT') or not v.startswith('VI'):
                continue
            ha = get(vinevar=v, **base)
            if ha:
                name = lab[v].rsplit(' (', 1)[0]
                skin = 'red' if lab[v].endswith('(R)') else 'white' if lab[v].endswith('(W)') else None
                slug = norm(name.replace('ü', 'ue').replace('ö', 'oe').replace('ä', 'ae')).replace(' ', '-')
                gid = by.get(norm(name)) or (slug if slug in grapes else None) or by.get(norm(name.rsplit(' ', 1)[0]))
                rows.append({'name': grapes[gid][0] if gid else name, 'source_name': name, 'id': gid, 'skin': skin, 'ha': round(ha), 'pct': round(100 * ha / tot, 1)})
        rows.sort(key=lambda r: -r['ha'])
        out[GEO.get(geo, geo)] = {'year': int(yr), 'total_ha': round(tot), 'grapes': rows[:5]}
    (ROOT / 'data/web/country_grapes.json').write_text(json.dumps({'source': SRC, 'countries': out}, ensure_ascii=False))
    print(len(out), 'countries'); print({k: [g['name'] for g in v['grapes'][:3]] for k, v in out.items()})


main()
