"""Batch 10 (Southern Hemisphere, 22 Dec 2026): history, land and label rules for nine wine areas in Chile, Argentina, South Africa,
Australia and New Zealand, from the wine laws and the national and regional wine bodies.

These laws fix a boundary and the share of grapes that a label claim needs. None sets a grape list, yield or ageing time for one
area. Also corrects small faults found in the review of v89 (search names). Safe to run again: every value is set, not appended.
"""
import json, re
from batch9_usa import ROOT, S, RULE, load

CLLAW = S('https://www.sag.gob.cl/sites/default/files/decreto_ndeg_464.pdf', 'Decreto N° 464: zonificación vitícola y denominación de origen (in Spanish)', 'Servicio Agrícola y Ganadero (SAG), Chile')
CLBCN = S('https://www.bcn.cl/leychile/navegar?idNorma=13601', 'Decreto 464 de 1994, consolidated text (in Spanish)', 'Biblioteca del Congreso Nacional de Chile (LeyChile)')
WOC = S('https://www.winesofchile.org/winegrowing-regions/', 'Winegrowing Regions', 'Wines of Chile')
CTR = S('https://chile.travel/en/blog/wine-tourism-in-chile-5-unmissable-valleys-to-discover-national-wine/', 'Wine tourism in Chile: 5 valleys', 'Chile Travel (Sernatur, national tourism service)')
INVL = S('https://www.argentina.gob.ar/inv/consultas-inv/etiquetado-de-productos-vitivinicolas', 'Etiquetado de productos vitivinícolas: Resolución 37/2025, Anexo D (in Spanish)', 'Instituto Nacional de Vitivinicultura (INV), Argentina')
WOFA = lambda path, title: S(f'https://blog.winesofargentina.com/{path}/', title, 'Wines of Argentina')
UCOB = WOFA('news/terroir-de-contrastes-valle-de-uco-y-pedernal-vs-este-de-mendoza-y-valle-de-tulum', 'Terroir of contrasts: Uco Valley and Pedernal vs. East of Mendoza and Tulum Valley')
MZAP = S('https://api.winesofargentina.org/uploads/web/regiones/cuyo/mendoza/pdf/bu/PROVINCE-MENDOZA-ENG.pdf', 'Province of Mendoza (INV figures, end of 2020)', 'Wines of Argentina')
NORP = S('https://api.winesofargentina.org/uploads/web/regiones/norte/pdf/pdf-viejos/-NORTH-REGION-ENG.pdf', 'North Region (INV figures, end of 2021)', 'Wines of Argentina')
CALB = WOFA('destacadas/the-calchaqui-valleys', 'The Calchaquí Valleys')
WO = lambda page, title: S(f'http://wine.wosa.co.za/sa/origin_{page}.php', title, 'Wines of South Africa (WOSA)')
WOSW = S('https://www.wosa.co.za/The-Industry/Winegrowing-Areas/Winelands-of-South-Africa/', 'Winelands of South Africa: Swartland', 'Wines of South Africa (WOSA)')
WOSC = S('https://www.wosa.co.za/WOSA-News/Blogs/Cape-Chatter/-Reasons-Not-to-Shy-Away-from-Swartland-Chenin-Blanc/', 'Reasons not to shy away from Swartland Chenin Blanc', 'Wines of South Africa (WOSA)')
AUBL = S('https://www.wineaustralia.com/getmedia/fb571392-5d0c-4f9e-95fd-b7501076280a/REG_BlendingRules_v2.pdf', 'The blending rules (sections 25 to 27 of the Regulations)', 'Wine Australia')
HVG = S('https://www.australianwine.com/getcontentasset/8024fe22-9aac-4aa3-8a78-9e8cdc7bdd9d/2a6464f5-7547-4f96-aacf-a0c3da1718f8/awd_huntervalley_guide.pdf', 'Hunter Valley region guide', 'Wine Australia (Australian Wine Discovered)')
MRG = S('https://www.australianwine.com/getcontentasset/619e7027-6f9d-452e-9fbe-e4586d5f5808/2a6464f5-7547-4f96-aacf-a0c3da1718f8/awd_margaretriver_guide.pdf', 'Margaret River region guide', 'Wine Australia (Australian Wine Discovered)')
MRW = lambda path, title: S(f'https://margaretriver.wine/{path}/', title, 'Margaret River Wine Association')
NZT = S('https://www.nzwine.com/media/gjcpxwb5/new-zealand-wine-textbook.pdf', 'New Zealand Wine: a comprehensive guide to the regions and varieties', 'New Zealand Winegrowers')

CL_RULES = lambda name: [RULE(f'“{name}” on the label', 'At least 75% of the wine must come from grapes grown in the area (Decreto 464, Article 3).'),
    RULE('A grape name', 'At least 75% of the wine must be that grape, and it must be on the decree’s list for wines with a denomination of origin.'),
    RULE('A vintage year', 'At least 75% of the wine must be from that harvest (Article 5).'),
    RULE('“Embotellado en Origen” (bottled at origin)', 'The winery must own or hold the vineyards and the bottling plant, both inside the area, and make, bottle and store the wine itself in one continuous process (Article 6).')]
AR_RULES = lambda name: [RULE(f'“{name}” on the label', 'A place name may be used only if it is registered, for example as an I.G. (geographical indication), and the winery has been given the right to use it for that wine.'),
    RULE('A grape name', 'At least 85% of the wine must be that grape. Two or three grapes may be named in order of their share if together they reach 85%; any below 10% needs its percentage.'),
    RULE('A vintage year', 'At least 85% of the wine must be from that harvest.'),
    RULE('“Gran Reserva”', 'For a red, at least 18 months of ageing once the wine is stable, and at least 140 kg of listed grapes for every 100 litres of wine.')]
ZA_RULES = lambda name: [RULE(f'“W.O. {name}” on the label', 'All of the grapes (100%) must come from the district.'),
    RULE('A grape name', 'At least 85% of the wine must be that grape.'),
    RULE('A vintage year', 'At least 85% of the wine must be from that harvest, and the wine must be certified.'),
    RULE('The seal on the bottle', 'It shows that the wine was certified: what the label says about origin, grape and vintage has been checked.')]
AU_RULES = lambda name: [RULE(f'“{name}” on the label', 'At least 85% of the wine must come from grapes grown inside the registered area.'),
    RULE('A grape name', 'At least 85% of the wine must be that grape. A blend names its grapes in order of their share, and those named must reach 85% together.'),
    RULE('A vintage year', 'At least 85% of the wine must be from that harvest.')]
NZ_RULES = lambda name: [RULE(f'“{name}” on the label', 'At least 85% of the wine must come from the area.'),
    RULE('A grape name', 'At least 85% of the wine must be that grape.'),
    RULE('A vintage year', 'At least 85% of the wine must be from that harvest.')]
NOTE = 'The law sets no yield or ageing time for this area alone.'

R = {
    # ---- chunk 1 ----
    'cl-valle-del-maipo': {
        'history': ('Chile’s tourism service calls the Maipo Valley the cradle of Chilean wine: some of the country’s oldest wineries are here, close to Santiago. It made its name with red wine, above all Cabernet Sauvignon.',
                    [(1994, 'Decreto 464 sets up Chile’s wine zones'), (2018, 'Decreto 56 sets the present wording for this area')], [CTR, WOC, CLBCN]),
        'land': ('Summary, in our own words, of the wine zoning decree and of the description by Wines of Chile.\n\nThe legal area is every province of the Santiago Metropolitan Region. The eastern vineyards lie in the foothills of the Andes. The western ones reach the sandy soils of the coastal range. The climate is mild and Mediterranean, with hot, dry summers and cold, wet winters.', [CLBCN, WOC]),
        'rules': CL_RULES('Valle del Maipo'), 'law': [CLLAW], 'search': ['maipo', 'maipo valley'],
    },
    'cl-valle-de-colchagua': {
        'history': ('Over the last twenty years or so Colchagua has changed from quiet farmland into one of the largest and busiest wine areas in Chile. It is best known for red wine. Newer vineyards near the coast are planted with white grapes.',
                    [(1994, 'Decreto 464 sets up Chile’s wine zones'), (2018, 'Decreto 56 sets the present wording for this area')], [WOC, CLBCN]),
        'land': ('Summary, in our own words, of the wine zoning decree and of the description by Wines of Chile.\n\nThe legal area is the provinces of Colchagua and Cardenal Caro, the southern half of the Rapel Valley. The coastal hills are fairly low, so breezes from the Pacific come in and meet the winds from the Andes. They cool the valley and make ripening slower, which keeps the grapes fresh.', [CLBCN, WOC]),
        'rules': CL_RULES('Valle de Colchagua'), 'law': [CLLAW], 'search': ['colchagua', 'colchagua valley'],
    },
    'cl-valle-de-casablanca': {
        'history': ('Wines of Chile calls Casablanca the country’s pioneer of cool-climate wine. It lies between Santiago and Valparaíso and is now one of Chile’s leading areas for white wine. The checked sources do not say who planted the first vines, or when.',
                    [(1994, 'Decreto 464 sets up Chile’s wine zones'), (2018, 'Decreto 56 sets the present wording for this area')], [WOC, CTR, CLBCN]),
        'land': ('Summary, in our own words, of the wine zoning decree and of the description by Wines of Chile.\n\nThe legal area is the municipality of Casablanca. The Pacific brings cool fog in the morning. The soils are old granite and clay. Higher slopes are warmer and free of frost, and suit red grapes such as Merlot and Syrah. The lower, cooler land suits Sauvignon Blanc and Chardonnay.', [CLBCN, WOC]),
        'rules': CL_RULES('Valle de Casablanca'), 'law': [CLLAW], 'search': ['casablanca', 'casablanca valley'],
    },
}
# well-known second names of a grape: they count as its own name in the search
KNOWN_AS = {'syrah': ['Shiraz'], 'cayuga-white': ['Cayuga'], 'torrontes-riojano': ['Torrontés'], 'listan-prieto': ['Listán Prieto', 'Criolla Chica']}
# 'Petite Sirah' means Durif (VIVC, US label law), so Syrah gives up its old names of that kind
PETITE = re.compile(r'^petite? |^chiraz petite$', re.I)


def apply(rid, x):
    p = f'data/regions/{rid}.json'
    d = load(p)
    if x['history']:
        text, dates, src = x['history']
        d['history'] = {'text': text, 'key_dates': [{'year': a, 'event': b} for a, b in dates], 'sources': src}
    text, src = x['land']
    d['official_texts'] = {**(d.get('official_texts') or {}), 'link': {'text': text, 'lang': 'en', 'machine_translated': False, 'sources': src}}
    d['styles'] = {**(d.get('styles') or {}), 'rules': {'ageing': x['rules'], 'note': NOTE}, 'sources': x['law']}
    d['completeness'] = {**d['completeness'], 'missing': ['sommelier layer', 'soil units from an official soil map']}
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1))
    if x.get('producers'):
        lst, src = x['producers']
        rec = {'id': rid, 'producers': {'list': [{'name': n, 'website': u, 'photo': None, 'source': {k: src[k] for k in ('url', 'title', 'publisher', 'accessed')}} for n, u in lst],
               'selection_note': 'A selection, not a ranking; each one is named on the official source shown under it.', 'note': None}}
        (ROOT / f'data/wines/{rid}.json').write_text(json.dumps(rec, ensure_ascii=False, separators=(',', ':')))
        ix = load('data/web/wines.json')
        ix[rid] = {'s': 0, 'p': len(lst)}
        (ROOT / 'data/web/wines.json').write_text(json.dumps(dict(sorted(ix.items())), ensure_ascii=False, separators=(',', ':')))


def search_names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, x in list(R.items()):
        e = by['region', rid]
        e['n'] += [n for n in x['search'] if n not in e['n']]
    for gid, names in KNOWN_AS.items():
        by['grape', gid]['a'] = names
    by['grape', 'syrah']['n'] = [n for n in by['grape', 'syrah']['n'] if not PETITE.search(n)]
    by['grape', 'listan-prieto']['t'] = 'País'
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')))


def small_corrections():
    # "Petite Sirah" is Durif (VIVC and US label law), not Syrah
    d = load('data/grapes/syrah.json')
    for x in d['synonyms']:
        if PETITE.search(x['name']):
            x['search'] = False
    (ROOT / 'data/grapes/syrah.json').write_text(json.dumps(d, ensure_ascii=False, indent=1))
    # the picture credit of Assyrtiko: the same rule as plain() in grape_images.py
    for f in ('data/web/grape_images.json', 'data/web/grape_images/a.json'):
        t = (ROOT / f).read_text()
        (ROOT / f).write_text(t.replace('εγώ Original uploader was Elisavetch', 'Elisavetch'))
    # País, with its accent
    d = load('data/grapes/listan-prieto.json')
    d['display_name'] = 'País'
    (ROOT / 'data/grapes/listan-prieto.json').write_text(json.dumps(d, ensure_ascii=False, indent=1))
    t = (ROOT / 'data/grapes/index.json').read_text()
    (ROOT / 'data/grapes/index.json').write_text(t.replace('"Pais"', '"País"'))
    t = (ROOT / 'data/web/grapes.json').read_text()
    (ROOT / 'data/web/grapes.json').write_text(t.replace('"listan-prieto":["Pais"', '"listan-prieto":["País"'))


if __name__ == '__main__':
    small_corrections()
    for rid, x in list(R.items()):
        apply(rid, x)
    search_names()
    print(len(R), 'regions')
