"""Typical grapes by planted area, for areas whose rules do not list grapes.

What this builds
  data/typical/<region-id>.json for New World areas, from official
  vineyard statistics. These are *typical* (what is planted), never legal
  rules, and every file says which administrative area the figures cover:
  statistics are published per county / department, which is usually
  larger than the wine area itself.

Sources (both free to reuse)
  - USDA NASS, California Grape Acreage Report, 2025 crop (published
    April 2026), Tables 6 and 7: acreage by variety and county.
    US Government work, public domain.
  - Instituto Nacional de Vitivinicultura (INV), "Superficie con viñedos
    2025", datos.magyp.gob.ar, Creative Commons Attribution 4.0.
  AVA -> county: UC Davis Library AVA project (CC0), avas.geojson.

Run
  python3 pipeline/src/build_typical.py <download dir>
  where the dir holds ca2025/*.xlsx, ar2025.csv and avas.geojson.
"""
import csv, json, os, re, sys, unicodedata
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'data', 'typical')
ACCESSED = '2026-12-16'
TOP = 8          # grapes listed by name
MIN_PCT = 1.0    # below this a grape is folded into "other"

SRC_CA = {
    'url': 'https://www.nass.usda.gov/Statistics_by_State/California/Publications/Specialty_and_Other_Releases/Grapes/Acreage/',
    'title': 'California Grape Acreage Report, 2025 crop (Tables 6 and 7: wine grape acreage by variety and county)',
    'publisher': 'USDA National Agricultural Statistics Service, Pacific Regional Field Office',
    'licence': 'Public domain (US Government work)',
    'accessed': ACCESSED, 'tier': 'official'}
SRC_AVA = {
    'url': 'https://github.com/UCDavisLibrary/ava',
    'title': 'American Viticultural Areas, digitised boundaries (county list per AVA)',
    'publisher': 'UC Davis Library, AVA Digitizing Project',
    'licence': 'CC0', 'accessed': ACCESSED, 'tier': 'scholarly'}
SRC_AR = {
    'url': 'https://datos.magyp.gob.ar/dataset/superficie-implantada-con-vinedos-republica-argentina',
    'title': 'Superficie con viñedos 2025 (vineyard area by variety, department and locality)',
    'publisher': 'Instituto Nacional de Vitivinicultura (INV), Argentina',
    'licence': 'CC BY 4.0', 'accessed': ACCESSED, 'tier': 'official'}

AC_TO_HA = 0.40468564224
# NASS names that are VIVC synonyms of the atlas's prime names (checked against data/grapes/<id>.json synonyms)
CA_ALIAS = {'zinfandel': 'primitivo', 'petite sirah': 'durif', 'carignane': 'carignan-noir', 'french colombard': 'colombard',
            'white riesling': 'riesling-weiss', 'muscat blanc': 'muscat-a-petits-grains-blancs', 'mission': 'listan-prieto'}


def norm(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', ' ', s).strip()


def title_variety(v):
    """'CABERNET SAUVIGNON' -> 'Cabernet Sauvignon' (keeps the NASS name)."""
    small = {'de', 'du', 'la', 'le', 'des', 'del'}
    w = [x.lower() if x.lower() in small and i else x.capitalize() for i, x in enumerate(v.split())]
    return ' '.join(w)


_GR = None


def grape_index():
    """Wine grapes in the atlas (data/grapes holds wine varieties only): normalised prime/display name -> id."""
    global _GR
    if _GR is None:
        idx = defaultdict(set)
        for fn in os.listdir(os.path.join(ROOT, 'data', 'grapes')):
            g = json.load(open(os.path.join(ROOT, 'data', 'grapes', fn)))
            if not isinstance(g, dict):
                continue
            for n in (g.get('prime_name'), g.get('display_name')):
                if n:
                    idx[norm(n)].add(g['id'])
        _GR = {k: next(iter(v)) for k, v in idx.items() if len(v) == 1}
    return _GR


def grape_id(name, alias=None):
    k = norm(name)
    return (alias or {}).get(k) or grape_index().get(k)


def summarise(mix, area, year, sources, note, alias=None):
    """mix: {variety: (hectares, colour)} with 'other' keys allowed."""
    total = sum(h for h, _ in mix.values())
    if total <= 0:
        return None
    colours = defaultdict(float)
    for h, c in mix.values():
        colours[c] += h
    named = [(v, h, c) for v, (h, c) in mix.items() if not v.startswith('__other')]
    named.sort(key=lambda x: -x[1])
    grapes = []
    for v, h, c in named:
        pct = 100 * h / total
        if len(grapes) >= TOP or pct < MIN_PCT:
            break
        g = {'name': v, 'colour': c, 'pct': round(pct, 1), 'ha': round(h)}
        gid = grape_id(v, alias)
        if gid:
            g['id'] = gid
        grapes.append(g)
    shown = sum(g['pct'] for g in grapes)
    return {
        'basis': 'planted_area',
        'kind': 'typical',
        'area': area,
        'year': year,
        'total_ha': round(total),
        'grapes': grapes,
        'other_pct': round(max(0.0, 100 - shown), 1),
        'colours': {k: round(100 * v / total, 1) for k, v in sorted(colours.items(), key=lambda x: -x[1])},
        'note': note,
        'sources': sources,
    }


# ---------------------------------------------------------------- California
def load_ca(dl):
    import openpyxl
    out = defaultdict(dict)
    for f, colour, other in (('202604gabtb06.xlsx', 'white', 'Other white varieties'),
                             ('202604gabtb07.xlsx', 'red', 'Other red varieties')):
        ws = openpyxl.load_workbook(os.path.join(dl, 'ca2025', f), read_only=True, data_only=True).worksheets[0]
        var = None
        for r in ws.iter_rows(values_only=True):
            a = r[0]
            if a is None:
                continue
            a = str(a).strip()
            if all(x is None for x in r[1:]):
                head = re.sub(r'\s*\*|\s+\d+$', '', a).strip()
                var = head if head.isupper() else None    # 'Total Red Wine' ends the list
                continue
            if var and a != 'State Total' and isinstance(r[12], (int, float)):
                key = '__other_' + colour if var.startswith('OTHER ') else title_variety(var)
                h, _ = out[a].get(key, (0.0, colour))
                out[a][key] = (h + r[12] * AC_TO_HA, colour)
    return out


def build_ca(dl):
    counties = load_ca(dl)
    avas = json.load(open(os.path.join(dl, 'avas.geojson')))['features']
    made = 0
    for f in avas:
        p = f['properties']
        if p.get('state') != 'CA' or p.get('valid_end'):
            continue
        rid = 'us-' + re.sub(r'[^a-z0-9]+', '-', norm(p['name'])).strip('-')
        if not os.path.exists(os.path.join(ROOT, 'data', 'regions', rid + '.json')):
            continue
        cs = [c.strip() for c in (p.get('county') or '').split('|') if c.strip()]
        if not cs or any(c not in counties for c in cs):
            continue
        mix = defaultdict(lambda: (0.0, None))
        for c in cs:
            for v, (h, col) in counties[c].items():
                mix[v] = (mix[v][0] + h, col)
        label = (cs[0] + ' County') if len(cs) == 1 else (', '.join(cs[:-1]) + ' and ' + cs[-1] + ' counties')
        note = (f"Share of wine-grape area planted in {label} in 2025. Published per county, so this describes "
                f"{'the county' if len(cs) == 1 else 'these counties'} as a whole, not only {p['name']}. "
                "What is planted, not a rule: US wine areas do not restrict grape varieties.")
        doc = summarise(dict(mix), {'level': 'county', 'names': cs, 'label': label}, 2025, [SRC_CA, SRC_AVA], note, CA_ALIAS)
        if doc:
            doc['id'] = rid
            json.dump(doc, open(os.path.join(OUT, rid + '.json'), 'w'), ensure_ascii=False, indent=1)
            made += 1
    return made


# ---------------------------------------------------------------- Argentina
COL_AR = {'tinta': 'red', 'blanca': 'white', 'rosada': 'pink'}
# Argentine names that differ from the atlas's VIVC prime names. Each pair is a synonym recorded by VIVC
# (Vitis International Variety Catalogue); Bonarda in Argentina is Corbeau / Douce noir ("Bonarda de Argentina").
AR_ALIAS = {'bonarda': 'corbeau', 'pinot negro': 'pinot-noir', 'criolla chica': 'listan-prieto', 'chenin': 'chenin-blanc',
            'moscatel de alejandria': 'muscat-of-alexandria', 'ugni blanc': 'trebbiano-toscano'}
PROV_ALIAS = {'cordoba argentina': 'cordoba', 'la rioja argentina': 'la rioja', 'neuquen argentina': 'neuquen'}


def load_ar(dl):
    rows = list(csv.DictReader(open(os.path.join(dl, 'ar2025.csv'), encoding='utf-8')))
    by = {'prov': defaultdict(dict), 'dep': defaultdict(dict), 'loc': defaultdict(dict)}
    for r in rows:
        if r['estado_variedad'] != 'productiva':
            continue
        try:
            h = float(r['superficie_plantada'])
        except ValueError:
            continue
        col = COL_AR.get(r['color'])
        if not col:
            continue
        v = r['variedad'].strip()
        wine = bool(grape_id(v, AR_ALIAS))
        if not wine:
            v = '__left_out'
        P, D, L = norm(r['provincia']), norm(r['departamento']), norm(r['localidad'])
        for k, key in (('prov', P), ('dep', (P, D)), ('loc', (P, D, L))):
            hh, _ = by[k][key].get(v, (0.0, col))
            by[k][key][v] = (hh + h, col)
    return by


def build_ar(dl):
    by = load_ar(dl)
    ig = json.load(open(os.path.join(ROOT, 'pipeline', 'raw', 'ar_inv', 'ig_doc_rows.json')))[1:]
    where = {norm(re.split(r' o su sin', r[0])[0]): r[2] for r in ig}
    provs = {k: k for k in by['prov']}
    deps = defaultdict(list)
    for (P, D) in by['dep']:
        deps[D].append(P)
    made, skipped = 0, []
    for fn in sorted(os.listdir(os.path.join(ROOT, 'data', 'regions'))):
        if not fn.startswith('ar-'):
            continue
        reg = json.load(open(os.path.join(ROOT, 'data', 'regions', fn)))
        name = reg['name'].get('local') or reg['name'].get('en')
        n = norm(re.split(r' o su sin', name)[0])
        loc = where.get(n, '')
        parts = [norm(x) for x in loc.split(',')] if loc else []
        mix, area = None, None
        if n in provs or PROV_ALIAS.get(n) in provs:
            P = n if n in provs else PROV_ALIAS[n]
            mix, area = by['prov'][P], {'level': 'province', 'names': [name], 'label': f'the province of {name}'}
        elif 'departamentos de' in loc.lower():                       # e.g. Valle de Uco
            ds = [norm(x) for x in re.findall(r'(San Carlos|Tunuy[aá]n|Tupungato|Rivadavia|Jun[ií]n)', loc)]
            P = norm(loc.split('Provincia de')[-1]) if 'Provincia de' in loc else 'mendoza'
            if all((P, d) in by['dep'] for d in ds):
                mix = defaultdict(lambda: (0.0, None))
                for d in ds:
                    for v, (h, c) in by['dep'][(P, d)].items():
                        mix[v] = (mix[v][0] + h, c)
                lab = re.findall(r'(San Carlos|Tunuy[aá]n|Tupungato|Rivadavia|Jun[ií]n)', loc)
                area = {'level': 'department', 'names': lab, 'label': 'the departments of ' + ', '.join(lab[:-1]) + ' and ' + lab[-1]}
        elif len(parts) == 2 and (parts[1], parts[0]) in by['dep']:   # locality inside a department
            P, D = parts[1], parts[0]
            dname = loc.split(',')[0].strip()
            mix, area = by['dep'][(P, D)], {'level': 'department', 'names': [dname], 'label': f'the department of {dname}'}
        else:
            P0 = norm(reg.get('parent') or '').replace('ar ', '')
            cands = [P for P in deps.get(n, [])]
            if len(cands) > 1 and parts:
                cands = [P for P in cands if P in parts] or cands
            if len(cands) == 1:
                mix, area = by['dep'][(cands[0], n)], {'level': 'department', 'names': [name], 'label': f'the department of {name}'}
        if not mix:
            skipped.append(name)
            continue
        left = mix.get('__left_out', (0.0, None))[0]
        alltot = sum(h for h, _ in mix.values())
        mix = {k: v for k, v in mix.items() if k != '__left_out'}
        left_pct = round(100 * left / alltot) if alltot else 0
        same = area['label'].endswith(name) and area['level'] != 'province'
        scope = (f"the department of {name}" if same else area['label'])
        note = (f"Share of vineyard area by variety in {scope}, as registered with INV in 2025 (vines in production). "
                + ('' if same or area['level'] == 'province' else f"Published per department, so this covers more than {name} alone. ")
                + "What is planted, not a rule. Includes grapes grown for everyday and bulk wine, such as Cereza and Criolla. "
                + (f"Shares are of the varieties the atlas identifies as wine grapes; the other {left_pct}% of the registered "
                   "vineyard area (mostly table and raisin grapes, or varieties not identified) is left out." if left_pct >= 1 else ''))
        doc = summarise(dict(mix), area, 2025, [SRC_AR], note, AR_ALIAS)
        if doc:
            doc['id'] = reg['id']
            json.dump(doc, open(os.path.join(OUT, reg['id'] + '.json'), 'w'), ensure_ascii=False, indent=1)
            made += 1
    return made, skipped


if __name__ == '__main__':
    dl = sys.argv[1]
    os.makedirs(OUT, exist_ok=True)
    ca = build_ca(dl)
    ar, skipped = build_ar(dl)
    print(f'California AVAs: {ca}; Argentina IGs: {ar}; Argentina without matching statistics: {len(skipped)}')
    print('  ', ', '.join(skipped))
