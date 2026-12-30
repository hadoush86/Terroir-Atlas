"""Style pages: which areas make which kind of wine, from official texts only.

Writes data/web/styles.json, read by the #/s pages. An area is listed under a
style only when an official text names that style for it:
  - data/wines/<id>.json   styles read from EU single documents (colour, kinds)
  - data/regions/<id>.json styles.colours (e.g. Georgia's amber wines), INAO
                           categories in classification.status_note,
                           official wine text for dealcoholisation
  - data/web/facets.json   EU product categories (cat)
Typical (planted) colours from data/typical are kept apart and labelled.
"""
if __name__ == '__main__':  # before the imports: these need packages the check may not have
    from published import base_step
    base_step(__file__)
import us_origin
import glob, json, os, re
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
EURLEX_1308 = {'url': 'https://eur-lex.europa.eu/eli/reg/2013/1308/oj', 'title': 'Regulation (EU) No 1308/2013, Annex VII Part II: categories of grapevine products',
               'publisher': 'European Union, EUR-Lex', 'accessed': '2026-12-16', 'tier': 'official'}
EURLEX_2019_33 = {'url': 'https://eur-lex.europa.eu/eli/reg_del/2019/33/oj', 'title': 'Delegated Regulation (EU) 2019/33, Annex III Part B: sugar content terms (dry, medium dry, medium sweet, sweet)',
                  'publisher': 'European Union, EUR-Lex', 'accessed': '2026-12-16', 'tier': 'official'}
EURLEX_2021_2117 = {'url': 'https://eur-lex.europa.eu/eli/reg/2021/2117/oj', 'title': 'Regulation (EU) 2021/2117 (dealcoholised and partially dealcoholised wines)',
                    'publisher': 'European Union, EUR-Lex', 'accessed': '2026-12-16', 'tier': 'official'}
INAO = {'url': 'https://www.inao.gouv.fr/', 'title': 'INAO product sheets: wine categories per appellation',
        'publisher': "Institut national de l'origine et de la qualité (INAO)", 'accessed': '2026-12-10', 'tier': 'official'}
GE = {'url': 'https://wine.gov.ge/En/Wine', 'title': 'Appellation of origin specifications (amber wine made in qvevri)',
      'publisher': 'National Wine Agency of Georgia', 'accessed': '2026-12-12', 'tier': 'official'}

STYLES = [
    ('red', 'Red', 'Areas whose official wine list includes a red wine.', [EURLEX_1308]),
    ('white', 'White', 'Areas whose official wine list includes a white wine.', [EURLEX_1308]),
    ('rose', 'Rosé', 'Areas whose official wine list includes a rosé wine. The EU sets no colour test for rosé; each area’s own text names it.', [EURLEX_1308]),
    ('sparkling', 'Sparkling', 'Areas whose official texts include a sparkling or quality sparkling wine (EU categories 4 to 6). Areas that make only semi-sparkling (lightly fizzy) wine are listed separately at the end.', [EURLEX_1308]),
    ('sweet', 'Sweet', 'Areas whose official texts include a sweet wine: a sweetness term such as “sweet”, a late-harvest or noble-rot wine, or wine from dried grapes. In EU labelling, “sweet” means more than 45 g of sugar per litre.', [EURLEX_2019_33, EURLEX_1308]),
    ('fortified', 'Fortified', 'Areas whose official texts include a liqueur wine: wine with grape spirit added, such as Port, Sherry or the French vins doux naturels (EU category 3).', [EURLEX_1308, INAO]),
    ('orange', 'Orange (amber)', '“Orange wine” is not a legal term in the EU. The atlas lists areas whose own rules define a skin-contact white, called amber wine in Georgia, where it is fermented on the skins in qvevri clay jars.', [GE]),
    ('pet-nat', 'Pét-nat (ancestral method)', '“Pét-nat” (pétillant naturel) is a trade name, not a legal one. The closest official term is France’s “méthode ancestrale” sparkling wine, named in the INAO categories or the wine list of the areas below.', [INAO]),
    ('low', 'Low and no alcohol', 'Since Regulation (EU) 2021/2117, EU wine may be sold “dealcoholised” (no more than 0.5% alcohol) or “partially dealcoholised” (above 0.5% but below the usual minimum for its category). An area with a protected name may allow this only if its own specification says so. Listed here: areas whose official text allows it.', [EURLEX_2021_2117]),
]
SWEET_KINDS = {'sweet', 'late-harvest', 'noble-rot', 'dried-grape'}


def compute():
    ids = defaultdict(set)
    facets = json.load(open(os.path.join(ROOT, 'data', 'web', 'facets.json')))
    for f in glob.glob(os.path.join(ROOT, 'data', 'wines', '*.json')):
        w = json.load(open(f))
        for x in (w.get('styles') or {}).get('list') or []:
            c, k = {'rosé': 'rose'}.get(x.get('colour'), x.get('colour')), set(x.get('kinds') or [])
            if c in ('red', 'white', 'rose'):
                ids[c].add(w['id'])
            if 'sparkling' in k:
                ids['sparkling'].add(w['id'])
            if 'semi-sparkling' in k:
                ids['semi'].add(w['id'])
            if k & SWEET_KINDS:
                ids['sweet'].add(w['id'])
            if 'fortified' in k:
                ids['fortified'].add(w['id'])
            if re.search(r'm[ée]thode ancestrale', x.get('name') or '', re.I):
                ids['pet-nat'].add(w['id'])
    for rid, v in facets.items():
        cats = set(v.get('cat') or [])
        if cats & {'Sparkling Wine', 'Quality Sparkling Wine', 'Quality Aromatic Sparkling Wine'}:
            ids['sparkling'].add(rid)
        if cats & {'Semi-Sparkling Wine', 'Aerated Semi-Sparkling Wine'}:
            ids['semi'].add(rid)
        if 'Liqueur Wine' in cats:
            ids['fortified'].add(rid)
        if cats & {'Wine From Raisined Grapes', 'Wine Of Overripe Grapes'}:
            ids['sweet'].add(rid)
    for f in glob.glob(os.path.join(ROOT, 'data', 'regions', '*.json')):
        r = json.load(open(f))
        if not isinstance(r, dict):   # data/regions/index.json
            continue
        rid, st = r['id'], r.get('styles') or {}
        for c in st.get('colours') or []:
            if c in ('red', 'white', 'rose', 'orange'):
                ids[c].add(rid)
        for t in st.get('types') or []:
            if re.search(r'\bsweet\b', t.get('sweetness') or '') and 'semi' not in (t.get('sweetness') or ''):
                ids['sweet'].add(rid)
        sn = r['classification'].get('status_note') or ''
        if sn.startswith('INAO categories:'):
            if 'Méthode ancestrale' in sn:
                ids['pet-nat'].add(rid)
            if re.search(r'Vin doux naturel|Vin de liqueur', sn):
                ids['fortified'].add(rid)
            if re.search(r'sélection de grains nobles|vendanges tardives|Vin de paille', sn):
                ids['sweet'].add(rid)
            if re.search(r'Vin mousseux', sn):
                ids['sparkling'].add(rid)
            if 'Vin pétillant' in sn:
                ids['semi'].add(rid)
        wt = ((r.get('official_texts') or {}).get('wine') or {})
        if re.search(r'en cas de désalcoolisation', wt.get('original') or '', re.I):
            ids['low'].add(rid)
    # typical (planted) colours, kept apart: areas where one colour of grape is at least half the planted area
    typ = defaultdict(list)
    for f in glob.glob(os.path.join(ROOT, 'data', 'typical', '*.json')):
        t = json.load(open(f))
        if t['id'] in us_origin.IDS:  # their pages state origin only (owner decision, 30 December 2026)
            continue
        for c, pct in t['colours'].items():
            if pct >= 50 and c in ('red', 'white'):
                typ[c].append(t['id'])
    known = {os.path.basename(f)[:-5] for f in glob.glob(os.path.join(ROOT, 'data', 'regions', '*.json'))} - {'index'}
    out = {'about': 'An area is listed under a style only when an official text names that style for it. '
                    'Typical lists come from planting statistics and are labelled as such.', 'styles': []}
    for key, name, what, src in STYLES:
        e = {'key': key, 'name': name, 'what': what, 'ids': sorted(ids[key] & known), 'sources': src}
        if key == 'sparkling':
            e['semi'] = sorted((ids['semi'] - ids['sparkling']) & known)
        if key in typ:
            e['typical'] = sorted(set(typ[key]) & known)
            e['typical_what'] = ('Also, from planting statistics (typical, not a rule): areas where '
                                 + ('red' if key == 'red' else 'white') + ' grapes are at least half of the wine-grape area. American areas whose pages state origin only are left out.')
        out['styles'].append(e)
    return out


def main():
    out = compute()
    json.dump(out, open(os.path.join(ROOT, 'data', 'web', 'styles.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
    print({e['key']: (len(e['ids']), len(e.get('semi', [])), len(e.get('typical', []))) for e in out['styles']})


if __name__ == '__main__':
    main()
