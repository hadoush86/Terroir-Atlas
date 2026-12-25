"""Climate figures averaged over the mapped vineyards, for the areas whose terrain tile averages in mountains or cold land
without vines (10.182). Reads pipeline/content/climate_vineyards.json, writes data/web/climate.json (read by app/climate.js)
and corrects the same figures in the Filter's data/web/facets.json. Safe to repeat."""
import json, math, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
WEB = ROOT / 'data/web'
KEYS = {'gdd': 'gdd_winkler', 'hi': 'huglin', 'gst': 'gst_c', 'rain': 'rain_annual_mm', 'kop': 'koppen'}


def load():
    return json.loads((ROOT / 'pipeline/content/climate_vineyards.json').read_text('utf8'))


def facet(rid, f, src):
    """Corrects the climate values of one Filter record, or takes them out where the figures are left off."""
    a = src['areas'].get(rid)
    if a or rid in src['left_off']:
        for k, s in KEYS.items():
            if k in f:
                if a and a.get(s) is not None: f[k] = a[s]
                else: del f[k]   # rain is never given here, a Köppen type only where the errors can't change it


    elif rid in src['official_rain']: f.pop('rain', None)   # the wine body gives another rain figure, shown first on the page


def main():
    src = load()
    st = src['stations']
    rain = [[s['station'], round((s['worked_out_mm'] / s['measured_mm'] - 1) * 100)] for s in src['rain_check']['stations']]
    out = {'stations': {'n': len(st), 'max': max(abs(s['difference_c']) for s in st),
                        'gdd': math.ceil(max(abs(s['degree_days_worked_out'] / s['degree_days'] - 1) for s in st) * 100)},
           'rain': rain,
           'areas': {i: {'v': [[a[k], a[k + '_sd']] for k in ('gst_c', 'gdd_winkler', 'huglin')], 'k': a['koppen'],
                         't': a['monthly_tmean_c'], 'n': a['parcels'], 'ha': round(a['ha']), 'm': a['altitude_m']}
                     for i, a in src['areas'].items()},
           'rain_official': {i: [r['text'], r['publisher'], r['title'], r['url'], r['accessed']] for i, r in src['official_rain'].items()},
           'off': {i: [a['parcels'], a['ha']] for i, a in src['left_off'].items()}}
    (WEB / 'climate.json').write_text(json.dumps(out, ensure_ascii=False, separators=(',', ':')), 'utf8')
    raw = (WEB / 'facets.json').read_text('utf8')
    fac = json.loads(raw)
    for i, f in fac.items(): facet(i, f, src)
    new = json.dumps(fac, ensure_ascii=False, separators=(',', ':'))
    if new != raw: (WEB / 'facets.json').write_text(new, 'utf8')
    print('climate over the vineyards:', len(out['areas']), 'areas,', len(out['off']), 'left off')


if __name__ == '__main__':
    main()
