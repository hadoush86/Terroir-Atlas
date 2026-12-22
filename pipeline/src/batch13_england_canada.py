"""Batch 13 (England and Canada, 22 Dec 2026): facts read from the rule books, the wine bodies and the wineries.

NEW holds areas that had no page yet. Each one is a single approximate point (GeoNames), without an outline, like the areas in me_regions.py.
A is every area of the batch: history, land, rules and search names. Safe to run again: every value is set, not appended.
Run after batch12_east and before build_curated.
"""
import json
from batch9_usa import ROOT, S, RULE, load
import batch8_portugal_greece as b8
from batch11_spain_italy import style, wine, norm, STILL, SPARK

GOV = 'DEFRA, UK geographical indications register (GOV.UK)'
SX_PC = S('https://assets.publishing.service.gov.uk/media/64198e2ce90e0769f47f4755/Product_specification_for_Sussex_final_.docx', 'Product specification for Sussex', 'Sussex Wine Producers, via ' + GOV)
SX_R = S('https://www.gov.uk/protected-food-drink-names/sussex', 'UK register: Sussex', GOV)
EN_PC = S('https://assets.publishing.service.gov.uk/media/5fd361f48fa8f54d6545da82/pfn-english-wine-pdo.pdf', 'English wine: protected designation of origin (2011)', GOV)
KD_V = S('https://kentdowns.org.uk/blog/2025/06/vineyards-of-the-kent-downs/', 'Vineyards of the Kent Downs', 'Kent Downs National Landscape')
KD_A = S('https://kentdowns.org.uk/wp-content/uploads/2021/07/Appendix-XI-Viticulture-Test-and-Trial-Opportunities-for-Public-Goods-in-Protected-Landscapes-June-2020.pdf', 'Viticulture test and trial, June 2020 (Vinescapes)', 'Kent Downs National Landscape')
BID = S('https://biddendenvineyards.com/pages/our-story', 'Our story', 'Biddenden Vineyards (Kent)', 'secondary')
D_KENT = S('https://www.decanter.com/wine-travel/kent-wine-tour-top-wineries-to-visit-412661/', 'Kent wine tour: top wineries to visit', 'Decanter', 'secondary')
D_HANTS = S('https://www.decanter.com/premium/regional-profile-six-of-hampshires-finest-sparkling-wines-to-try-558458', 'Regional profile: Hampshire', 'Decanter', 'secondary')
VH = S('https://www.visit-hampshire.co.uk/food-and-drink/vineyards', 'Vineyards in Hampshire', 'Visit Hampshire (tourist board)')

ENGLISH_NOTE = 'The county has no protected wine name of its own. The rules shown are those of the national name “English”, which its wines may carry.'
ENGLISH = {'max_yield_hl_ha': 80, 'ageing': [RULE('Quality sparkling wine', 'Made sparkling in the bottle, with at least 9 months on the lees'), RULE('Still wine', 'The rule book sets no minimum ageing')], 'note': ENGLISH_NOTE + ' Vines must grow below 220 metres.'}


def county(name, gid, xy, half, wines, src):
    return {'name': name, 'country': 'GB', 'geonames': (gid, name), 'xy': xy, 'half': half, 'level': 'Wine-growing area', 'status': 'unregulated',
            'scheme': 'County without a protected wine name of its own', 'status_note': f'{name} is not a protected wine name. {wines}', 'sources': src}


NEW = {
    'gb-kent': county('Kent', 3333158, (0.66667, 51.16667), 0.3, 'Its wines may use the national names “English” (PDO) or “English Regional” (PGI).', [KD_V, EN_PC]),
    'gb-hampshire': county('Hampshire', 2647554, (-1.25, 51.0), 0.3, 'Its wines may use the national names “English” (PDO) or “English Regional” (PGI).', [VH, EN_PC]),
}

A = {
    'gb-sussex': {
        'history': ('Sussex was a Saxon kingdom, set up around 477. It is now two counties, East and West Sussex. Wine skills grew fast in recent years, helped by Plumpton College near Brighton, which teaches wine making up to master’s level. In 2021 the growers asked the government to protect the name. The United Kingdom registered it in July 2022, and the EU in January 2025.',
                    [(2021, 'Sussex Wine Producers apply for a protected name'), (2022, 'The United Kingdom registers “Sussex” (5 July)'), (2025, 'The EU adds “Sussex” to its register (31 January)')], [SX_PC, SX_R]),
        'year': (2022, 'The United Kingdom registered the name on 5 July 2022. The application dates from 15 April 2021.', [SX_R]),
        'body': 'Sussex Wine Producers (SWP)',
        'land': ('Most vineyards lie on the chalk of the South Downs, or on the greensand, a sandy rock rich in minerals, to the north of them. The chalk is part of the same band that runs under northern France.\n\nChalk soaks up water like a sponge and gives it back slowly, so the vines can drink even in a dry summer.\n\nSussex is one of the driest and warmest parts of England, with 600 to 850 mm of rain a year. Warm days, cool evenings and a long season keep the wines fresh.', [SX_PC]),
        'wine': ('Sussex makes sparkling and still wine.\n\nSparkling wines made mainly from Chardonnay are crisp, with lemon and green apple. Those led by the Pinots taste of red berries and baked apple. Time in the bottle adds brioche, toast and honey.\n\nStill whites are light, with lemon, elderflower, apple, pear and gooseberry. Rosé is delicate. Reds are light, with soft tannin.', [SX_PC]),
        'styles': {'eu_categories': ['Wine', 'Quality Sparkling Wine'], 'rules': {
            'max_yield_hl_ha': 80, 'max_yield_kg_ha': 12000,
            'ageing': [RULE('Sparkling wine', 'At least 15 months in the bottle before sale, 12 of them on the lees'), RULE('Still wine', 'The rule book sets no minimum ageing')],
            'note': 'The limit of 80 hl per hectare is for sparkling wine. In special cases up to 14,000 kg of grapes per hectare may be allowed. Grapes for sparkling wine must be picked by hand. A wine named after one grape must hold at least 90% of it if it is sparkling. Every wine is tasted by a panel before it may use the name.'}, 'sources': [SX_PC]},
        'list': [style('Sussex sparkling', 'Sparkling wine made by the traditional method: white, rosé or red', None, SPARK, 'Only Chardonnay, Pinot Noir, Meunier, Arbane, Pinot Gris, Pinot Blanc, Petit Meslier and Pinot Noir Précoce',
                       [('chardonnay-blanc', 'Chardonnay'), ('pinot-noir', 'Pinot Noir'), ('pinot-meunier', 'Pinot Meunier'), ('arbane', 'Arbane'), ('pinot-gris', 'Pinot Gris'), ('pinot-blanc', 'Pinot Blanc'), ('meslier-petit', 'Petit Meslier'), ('pinot-precoce-noir', 'Pinot Noir Précoce')]),
                 style('Sussex still', 'Still wine: white, rosé or red', None, STILL, 'Any of the 26 grapes allowed for still wine')],
        'list_note': 'Read from the rule book in the UK register.',
        'grapes': {'acolon': 'Acolon', 'alvarinho': 'Albariño', 'auxerrois': 'Auxerrois', 'bacchus-weiss': 'Bacchus', 'dornfelder': 'Dornfelder', 'gamay-noir': 'Gamay', 'huxelrebe': 'Huxelrebe', 'mueller-thurgau-weiss': 'Müller-Thurgau', 'orion': 'Orion', 'ortega': 'Ortega',
                   'regent': 'Regent', 'regner': 'Regner', 'reichensteiner': 'Reichensteiner', 'riesling-weiss': 'Riesling', 'rondo': 'Rondo', 'veltliner-rot': 'Roter Veltliner', 'sauvignon-blanc': 'Sauvignon Blanc', 'schoenburger': 'Schönburger', 'siegerrebe': 'Siegerrebe', 'solaris': 'Solaris'},
        'grapes_note': 'The rule book has two lists: eight grapes for sparkling wine and 26 for still wine. Both are shown together here.',
        'search': ['Sussex', 'East Sussex', 'West Sussex'],
    },
    'gb-kent': {
        'history': ('Kent is called the Garden of England, for its fruit. Its modern wine story began in 1969, when the Barnes family of Biddenden planted a third of an acre of vines in an apple orchard. Their first wine was bottled in 1972. Newer names followed, among them Simpsons in 2014. Domaine Evremond, near Canterbury, was set up by the Champagne house Taittinger with British partners. Eight producers now work together as the Wine Garden of England.',
                    [(1969, 'Biddenden plants its first vines'), (1972, 'The first Biddenden wine is bottled'), (2014, 'Simpsons plants its first vines')], [BID, KD_V, D_KENT]),
        'land': ('Kent is the south-east corner of England, with sea on much of its edge. It gets more sun and warmth than much of the country.\n\nThe chalk hills of the Kent Downs run across the county. The same chalk passes under the sea to northern France. It drains well and lets roots grow deep.\n\nIn 2020, 36 vineyards with 685 hectares stood in or beside the Kent Downs.', [KD_V, KD_A, D_KENT]),
        'styles': {'rules': ENGLISH, 'sources': [EN_PC]},
        'producers': (['Balfour', 'Biddenden', 'Chapel Down', 'Domaine Evremond', 'Gusbourne', 'Simpsons', 'Squerryes', 'Westwell'], D_KENT, 'The eight members of the Wine Garden of England group, in alphabetical order. This is not a ranking.'),
        'search': ['Kent', 'Wine Garden of England', 'Kent Downs'],
    },
    'gb-hampshire': {
        'history': ('In 1952, Major-General Sir Guy Salisbury-Jones planted vines on the chalk slopes around his house in the village of Hambledon. It was England’s first commercial vineyard of modern times. Newer estates followed, such as Hattingley Valley in 2008. Today the county is known for sparkling wine.',
                    [(1952, 'Hambledon, England’s first modern commercial vineyard, is planted'), (2008, 'Hattingley Valley is founded')], [D_HANTS]),
        'land': ('Hampshire lies in the middle of southern England. Most vineyards are in the chalky east, in the South Downs National Park, and others in the Test Valley and the New Forest.\n\nMost vines grow at 50 to 150 metres. The soils are chalk, greensand, clay and sandy loam. The best-known chalk is of the same type as in the Côte des Blancs in Champagne.\n\nThe climate is mild and shaped by the sea. Spring frost is the main danger, and grapes ripen a little less easily than further east.', [D_HANTS, VH]),
        'styles': {'rules': ENGLISH, 'sources': [EN_PC]},
        'producers': (['Black Chalk', 'Exton Park', 'Hambledon', 'Hattingley Valley', 'Louis Pommery England', 'Raimes'], D_HANTS, 'A selection, not a ranking; each one is named in the source shown under it.'),
        'search': ['Hampshire', 'Hambledon', 'Test Valley'],
    },
}
RENAME = [('bacchus-weiss', 'Bacchus Weiss', 'Bacchus')]
KNOWN_AS = {'bacchus-weiss': ['Bacchus Weiss', 'English Bacchus']}


def save(p, d, indent=None):
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1) if indent else json.dumps(d, ensure_ascii=False, separators=(',', ':')))


def put(rows, row):
    """Replace the row with this id, or add it at the end."""
    at = next((i for i, x in enumerate(rows) if x['id'] == row['id'] and x.get('k') == row.get('k')), None)
    if at is None:
        rows.append(row)
    else:
        rows[at] = {**rows[at], **row}


def new_area(rid, x):
    (lon, lat), h = x['xy'], x['half']
    gsrc = {**S(f"https://www.geonames.org/{x['geonames'][0]}", x['geonames'][1], 'GeoNames (CC BY 4.0)', 'secondary')}
    box = [round(lon - h, 5), round(lat - h, 5), round(lon + h, 5), round(lat + h, 5)]
    save(f'data/regions/{rid}.json', {
        'id': rid, 'name': {'local': x['name']}, 'country': x['country'], 'parent': None, 'children': [],
        'classification': {'scheme': x['scheme'], 'level': x['level'], 'eu_type': None, 'status': x['status'], 'status_note': x['status_note'], 'governing_body': x.get('body')},
        'identity_sources': x['sources'], 'completeness': {'phase': 'index', 'expert_reviewed': False, 'missing': ['boundary', 'soil units from an official soil map']},
        'location': {'boundary_file': None, 'boundary_source_tier': 'approx', 'approx': True, 'resolution': 'approx', 'centroid': [lon, lat], 'bbox': box, 'sources': [gsrc],
                     'boundary_note': f"Point at the place the area is named after (GeoNames: {x['geonames'][1]}); position approximate, no outline in the data."},
        'gaps': {'items': [{'what': 'Grape varieties', 'why': x.get('grapes_why', 'No official grape list exists for this area alone; the national rules apply.')}], 'checks': [], 'checked': '2026-12-22'}}, 1)
    ix = load('data/regions/index.json')
    put(ix, {'id': rid, 'name': x['name'], 'alt': None, 'translit': None, 'country': x['country'], 'type': x['level'], 'status': x['status'], 'register_id': None})
    (ROOT / 'data/regions/index.json').write_text(json.dumps(ix, ensure_ascii=False, indent=0))
    regs = load('data/web/regions.json')
    like = next(r for r in regs if r['id'] == {'GB': 'gb-sussex', 'CA': 'ca-niagara-peninsula'}[x['country']])
    put(regs, {'id': rid, 'local': x['name'], 'en': None, 'tr': None, 'alt': None, 'c': x['country'], 'lvl': x['level'], 'eu': None, 'st': x['status'], 'parent': None, 'kids': [],
               'xy': [lon, lat], 'bbox': box, 'bsrc': 'approx', 'tile': None, 'rk': like['rk']})
    save('data/web/regions.json', sorted(regs, key=lambda r: r['id'] + '.json'))
    lab = load('data/web/borders/labels.json')
    z = next(f for f in lab['features'] if f['properties']['id'] == like['id'])['properties']['z']
    lab['features'] = [f for f in lab['features'] if f['properties']['id'] != rid] + [{'type': 'Feature', 'properties': {'id': rid, 'n': x['name'], 'c': x['country'], 'l': x['level'], 'd': 0, 'rk': like['rk'], 'z': z, 'o': 0},
                                                                                         'geometry': {'type': 'Point', 'coordinates': [lon, lat]}}]
    save('data/web/borders/labels.json', lab)
    fc = load('data/web/facets.json')
    fc[rid] = {'lvl': x['level'], 'w': fc[like['id']]['w']}
    save('data/web/facets.json', fc)
    s = load('data/web/search.json')
    put(s, {'k': 'region', 'id': rid, 't': x['name'], 's': f"{x['level']} · {({'GB': 'United Kingdom', 'CA': 'Canada'})[x['country']]}", 'n': [norm(x['name'])]})
    save('data/web/search.json', s)


def area(rid, x):
    p = f'data/regions/{rid}.json'
    d = load(p)
    text, dates, src = x['history']
    d['history'] = {'text': text, 'key_dates': [{'year': a, 'event': b} for a, b in dates], 'sources': src}
    for k, key in (('wine', 'wine'), ('land', 'link')):
        if k in x:
            text, src = x[k]
            d['official_texts'] = {**(d.get('official_texts') or {}), key: {'text': text, 'lang': 'en', 'machine_translated': False, 'sources': src}}
    d['styles'] = x['styles']
    if 'year' in x:
        y, note, src = x['year']
        d['classification']['year_created'] = {'value': y, **({'unit': 'year'} if y else {}), 'sources': src, 'note': note}
        d['gaps']['items'] = [i for i in d['gaps']['items'] if i['what'] != 'Year the name was first recognised']
    if 'body' in x:
        d['classification']['governing_body'] = x['body']
    if 'grapes' in x:
        g = d['grapes']
        for gid, n in x['grapes'].items():
            assert (ROOT / f'data/grapes/{gid}.json').exists(), gid
            g['permitted'] = sorted({*g['permitted'], gid})
            g['spec_names'][gid] = n
        g['note'] = x['grapes_note']
        g['sources'] = x['styles']['sources'] + [s for s in g['sources'] if s['url'] != x['styles']['sources'][0]['url']]
    d['completeness']['missing'] = ['boundary', 'soil units from an official soil map']
    d['gaps']['checked'] = '2026-12-22'
    save(p, d, 1)
    if 'grapes' in x:
        b8.grape_indexes(rid, x['grapes'])
    if 'list' in x or 'producers' in x:
        p = f'data/wines/{rid}.json'
        w = load(p) if (ROOT / p).exists() else {'id': rid}
        if 'list' in x:
            w['styles'] = {'list': json.loads(json.dumps(x['list'])), 'main_grapes': [], 'note': x['list_note'], 'sources': x['styles']['sources']}
        if 'producers' in x:
            names_, src, note = x['producers']
            w['producers'] = {'list': [{'name': n, 'website': None, 'photo': None, 'source': {k: src[k] for k in ('url', 'title', 'publisher', 'accessed')}} for n in names_], 'selection_note': note, 'note': None}
        save(p, w)
        ix = load('data/web/wines.json')
        ix[rid] = {'s': len((w.get('styles') or {}).get('list') or []), **({'p': len(w['producers']['list'])} if w.get('producers') else {'p': 0})}
        save('data/web/wines.json', dict(sorted(ix.items())))


def plain_names():
    """Bacchus is the everyday name; the vine catalogue calls the white one Bacchus Weiss."""
    for gid, old, new in RENAME:
        d = load(f'data/grapes/{gid}.json')
        d['display_name'] = new
        save(f'data/grapes/{gid}.json', d, 1)
        ix = load('data/grapes/index.json')
        for g in ix:
            if g['id'] == gid:
                g['name'] = new
        raw = (ROOT / 'data/grapes/index.json').read_text()
        (ROOT / 'data/grapes/index.json').write_text(json.dumps(ix, ensure_ascii=False, indent=0) if raw.startswith('[\n{\n') else json.dumps(ix, ensure_ascii=False, separators=(',', ':')) if raw.startswith('[{"id":"') else json.dumps(ix, ensure_ascii=False))
        w = load('data/web/grapes.json')
        w[gid][0] = new
        save('data/web/grapes.json', w)
        s = load('data/web/search.json')
        next(e for e in s if e['k'] == 'grape' and e['id'] == gid)['t'] = new
        save('data/web/search.json', s)


def names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, x in A.items():
        e = by['region', rid]
        e['n'] += [k for k in (norm(n) for n in x['search']) if k not in e['n']]
    for gid, ns in KNOWN_AS.items():
        e = by['grape', gid]
        e['a'] = sorted({*e.get('a', []), *[n for n in ns if n != e['t']]})
        e['n'] += [k for k in (norm(n) for n in ns) if k not in e['n']]
    save('data/web/search.json', s)


if __name__ == '__main__':
    for rid, x in NEW.items():
        new_area(rid, x)
    for rid, x in A.items():
        area(rid, x)
    plain_names()
    names()
    print(len(A), 'regions,', len(NEW), 'of them new')
