"""Tier 5, third list, group 13 (26 Dec 2026): nine wine regions of South America and South Africa.

Río Negro, Tupungato, Paraje Altamira (Argentina);
Valle de San Antonio, Valle de Curicó (Chile);
Elim, Bot River, Hemel-en-Aarde Ridge, Cederberg (South Africa).

Run after t5_oceania3.py, before build_curated.py. Safe to run again: every value is set, not appended.
All Wines of Argentina, INV, Wines of Chile, Enoturismo Chile and Wines of South Africa (WOSA) pages
cited here were read on 26 December 2026.
"""
import json

import batch10_south as b10
import batch11_spain_italy as b11
import t5_south2 as t5s
from batch9_usa import ROOT, load

S = lambda url, title, pub, tier='official': {'url': url, 'title': title, 'publisher': pub, 'accessed': '2026-12-26', 'tier': tier}
OWN = 'Summary, in our own words, of '

WOA_VAR = S('https://winesofargentina.org/assets/pdf/en/varieties.pdf', 'Varieties of Argentina', 'Wines of Argentina')
WOA_RN = S('https://api.winesofargentina.org/uploads/web/regiones/patagonia-y-atlantica/rio-negro/pdf/bu/PROVINCE-RIO-NEGRO-ENG.pdf', 'Province of Río Negro: region sheet', 'Wines of Argentina')
WOA_MZ = S('https://api.winesofargentina.org/uploads/web/regiones/cuyo/mendoza/pdf/bu/PROVINCE-MENDOZA-ENG.pdf', 'Province of Mendoza: region sheet', 'Wines of Argentina')
WOA_GA = S('https://blog.winesofargentina.com/news/gualtallary-versus-altamira-what-does-each-one-offer/', 'Gualtallary versus Altamira (27 October 2015)', 'Wines of Argentina')
WOA_20 = S('https://api.winesofargentina.org/uploads/2020/05/DPjyqax9UM_RepCosecha2020_ENG.pdf', 'Harvest report 2020 — Argentina', 'Wines of Argentina')

CL_SA = S('https://www.enoturismochile.cl/valles/valle-de-san-antonio-leyda/', 'Valle de San Antonio / Leyda (in Spanish)', 'Enoturismo Chile (national wine tourism programme)')
CL_CU = S('https://www.enoturismochile.cl/valles/valle-de-curico/', 'Valle de Curicó (in Spanish)', 'Enoturismo Chile (national wine tourism programme)')

WOSA_WL = S('https://www.wosa.co.za/The-Industry/Winegrowing-Areas/Winelands-of-South-Africa/', 'Winelands of South Africa', 'Wines of South Africa (WOSA)')
WOSA_GEO = S('https://wine.wosa.co.za/download/geology_and_wine_in_sa.pdf', 'Geology and wine in South Africa', 'Wines of South Africa (WOSA)')
WOSA_MAP = S('https://wine.wosa.co.za/maps/15_botrivier_elgin_hemelaarde.pdf', 'Walker Bay, Bot River, Elgin & Hemel-en-Aarde map', 'Wines of South Africa (WOSA)')

ZA_LAW = [dict(b10.WO(p, t), accessed='2026-12-26') for p, t in (
    ('scheme', 'Wine of Origin scheme'),
    ('cultivar', 'Wine of Origin: cultivar'),
    ('vintage', 'Wine of Origin: vintage'),
    ('seal', 'The certification seal'),
)]
CL_DATES = [(1994, 'Decreto 464 sets up Chile’s wine zones'), (2018, 'Decreto 56 sets the present wording for this area')]

SOUTH3 = {
    'ar-rio-negro': {
        'history': (
            'One of Patagonia’s historic oases along the Negro River, Río Negro developed into a cool, southern source of fresh Pinot Noir, Merlot, Malbec and aromatic whites. Río Negro was registered as an Argentine Geographical Indication (I.G.) in 2002.',
            [(2002, 'Río Negro is registered as a geographical indication (I.G.)')],
            [WOA_RN, t5s.INV_IG],
        ),
        'land': (
            OWN + 'the Wines of Argentina province sheet.\n\n'
            'Situated in northern Patagonia (37°52′ to 40°45′ S) with about 1,526 to 1,618 ha of vineyards across elevations from 4 to 370 m. The Upper Valley (Alto Valle de Río Negro) forms a 160 km-long, 10 km-wide oasis along the Negro River with fluvial clay and sandy-loam soils over stony gravel subsoils, while the Lower Valley receives Atlantic Ocean influence.',
            [WOA_RN, WOA_20],
        ),
        'rules': b10.AR_RULES('Río Negro'), 'law': [b10.INVL, t5s.INV_IG],
        'search': ['rio negro', 'río negro', 'alto valle de rio negro'],
    },
    'ar-tupungato': {
        'history': (
            'Part of a Jesuit encomienda since the 17th century and farmed with orchards and vineyards since the early 20th century, Tupungato expanded sharply onto high Andean slopes after drip irrigation arrived in the mid-1990s. Tupungato was registered as an I.G. in 2002.',
            [(1995, 'Drip irrigation opens high Andean slopes in the mid-1990s'), (2002, 'Tupungato is registered as a geographical indication (I.G.)')],
            [WOA_MZ, t5s.INV_IG],
        ),
        'land': (
            OWN + 'the Wines of Argentina province sheet and blog.\n\n'
            'The northern department of Mendoza’s Uco Valley, where rivers, winds and volcanic activity built alluvial sedimentary fans at the foot of the Andes. Vineyards climb as high as 1,600 m in corners such as Gualtallary, giving a cooler climate than lower Mendoza.',
            [WOA_MZ, WOA_GA],
        ),
        'rules': b10.AR_RULES('Tupungato'), 'law': [b10.INVL, t5s.INV_IG],
        'search': ['tupungato', 'tupungato mendoza'],
    },
    'ar-paraje-altamira': {
        'history': (
            'Recognised as a qualitative site in San Carlos from the early 20th century—though never a political district—Altamira saw rapid vineyard growth after 2000. Paraje Altamira was formally defined and registered as a Geographical Indication (I.G.) by the INV in 2013.',
            [(2000, 'Marked growth in vineyard plantings begins'), (2013, 'Paraje Altamira is registered as a geographical indication (I.G.)')],
            [WOA_MZ, t5s.INV_IG],
        ),
        'land': (
            OWN + 'the Wines of Argentina Mendoza province sheet.\n\n'
            'Located in the San Carlos department of the Uco Valley on the upper alluvial fan of the Tunuyán River, named for its panoramic high-elevation views. Heterogeneous alluvial soils rich in calcium-carbonate deposits yield red grapes noted for deep colour and natural acidity.',
            [WOA_MZ],
        ),
        'rules': b10.AR_RULES('Paraje Altamira'), 'law': [b10.INVL, t5s.INV_IG],
        'search': ['paraje altamira', 'altamira', 'altamira mendoza'],
    },
    'cl-valle-de-san-antonio': {
        'history': (
            'One of Chile’s newer coastal wine regions, San Antonio received its Denominación de Origen status in 2002 and quickly gained attention alongside its nested Leyda sub-zone for crisp coastal whites and cool-climate Pinot Noir.',
            [*CL_DATES, (2002, 'San Antonio receives Denominación de Origen status')],
            [CL_SA, b10.CLBCN],
        ),
        'land': (
            OWN + 'the descriptions by Enoturismo Chile and Wines of Chile.\n\n'
            'Located in the Valparaíso region on steep coastal hillsides directly exposed to cold breezes off the Pacific Ocean. The cool maritime climate slows ripening for aromatic Sauvignon Blanc, Chardonnay and Pinot Noir.',
            [CL_SA, t5s.CL_REG, t5s.CL_MAP],
        ),
        'rules': b10.CL_RULES('Valle de San Antonio'), 'law': [b10.CLLAW],
        'search': ['san antonio', 'san antonio valley', 'valle de san antonio'],
    },
    'cl-valle-de-curico': {
        'history': (
            'Linked to the origins of Chilean winemaking with a tradition dating back to the 19th century, Curicó is a family-vineyard valley in the Maule administrative region, 190 km south of Santiago. Its boundaries are set under Chile’s wine zoning decree.',
            CL_DATES,
            [CL_CU, t5s.CL_MAP, b10.CLBCN],
        ),
        'land': (
            OWN + 'the descriptions by Enoturismo Chile and Wines of Chile.\n\n'
            'Part of Chile’s Central Valley, 190 km south of Santiago. Wide day-to-night temperature swings suit both structured reds such as Cabernet Sauvignon and Carménère and crisp Sauvignon Blanc and sparkling wines, especially near the Coastal Range.',
            [CL_CU, t5s.CL_MAP],
        ),
        'rules': b10.CL_RULES('Valle de Curicó'), 'law': [b10.CLLAW],
        'search': ['curico', 'curicó', 'curico valley', 'valle de curico'],
    },
    'za-elim': {
        'history': (
            'Elim is a historic Moravian mission village founded in 1824 (today a national monument) near Cape Agulhas, Africa’s southernmost tip. Modern maritime viticulture turned the ward into a cool-climate benchmark for Sauvignon Blanc, Semillon and Shiraz.',
            [(1824, 'Moravian mission village of Elim is founded')],
            [WOSA_WL],
        ),
        'land': (
            OWN + 'the Wines of South Africa Winelands guide.\n\n'
            'A small maritime ward inside the Cape Agulhas district near Africa’s southernmost point. Strong, persistent cooling summer winds create a very cool ripening season well suited to Sauvignon Blanc, Semillon and Shiraz.',
            [WOSA_WL],
        ),
        'rules': b10.ZA_RULES('Elim'), 'law': ZA_LAW,
        'search': ['elim', 'elim south africa'],
    },
    'za-bot-river': {
        'history': (
            'Acting as the gateway to the Walker Bay district, the Bot River village and valley evolved into a small community of handcrafted wineries bordering the Kogelberg Biosphere.',
            [],
            [WOSA_WL],
        ),
        'land': (
            OWN + 'the Wines of South Africa Winelands guide.\n\n'
            'Stretching from the Bot River lagoon up into the foothills of the Groenlandberg and Babylonstoren mountains, Bot River enjoys a cool maritime microclimate driven by afternoon sea breezes off Walker Bay and the lagoon. Soils are mainly Bokkeveld shale and Table Mountain sandstone.',
            [WOSA_WL],
        ),
        'rules': b10.ZA_RULES('Bot River'), 'law': ZA_LAW,
        'search': ['bot river', 'botrivier'],
    },
    'za-hemel-en-aarde-ridge': {
        'history': (
            'Vineyards in the Hemel-en-Aarde area near Hermanus have been planted since the 1980s as a cool coastal home for Pinot Noir and Chardonnay. Hemel-en-Aarde Ridge is one of three distinct wards defined under the Walker Bay district.',
            [(1980, 'Cool-climate vineyards planted in the Hemel-en-Aarde area in the 1980s')],
            [WOSA_GEO, WOSA_WL],
        ),
        'land': (
            OWN + 'the Wines of South Africa guides and Walker Bay map.\n\n'
            'One of the three Hemel-en-Aarde wards in the cool coastal Walker Bay district (alongside Hemel-en-Aarde Valley and Upper Hemel-en-Aarde Valley), where maritime breezes favour Pinot Noir, Chardonnay, Sauvignon Blanc and Shiraz.',
            [WOSA_WL, WOSA_MAP, WOSA_GEO],
        ),
        'rules': b10.ZA_RULES('Hemel-en-Aarde Ridge'), 'law': ZA_LAW,
        'search': ['hemel-en-aarde ridge', 'hemel en aarde ridge'],
    },
    'za-cederberg': {
        'history': (
            'Bordering the Olifants River region in the rugged Cederberg mountains, this stand-alone Wine of Origin ward is home to some of South Africa’s remotest and highest-altitude vineyards.',
            [],
            [WOSA_WL, WOSA_GEO],
        ),
        'land': (
            OWN + 'the Wines of South Africa Winelands and geology guides.\n\n'
            'A stand-alone mountain ward bordering the Olifants River region, holding some of South Africa’s highest and remotest vineyards. Unlike surrounding acidic Table Mountain sandstone, vineyards here exploit glacial shales of the Cederberg Formation (formed about 440 million years ago).',
            [WOSA_WL, WOSA_GEO],
        ),
        'rules': b10.ZA_RULES('Cederberg'), 'law': ZA_LAW,
        'search': ['cederberg', 'cederberg south africa'],
    },
}


def apply(rid, x):
    p = f'data/regions/{rid}.json'
    d = load(p)
    text, dates, src = x['history']
    d['history'] = {'text': text, 'key_dates': [{'year': a, 'event': b} for a, b in dates], 'sources': src}
    d.setdefault('official_texts', {})['link'] = {'text': x['land'][0], 'lang': 'en', 'machine_translated': False, 'sources': x['land'][1]}
    d['styles'] = {
        **(d.get('styles') or {}),
        'rules': {'ageing': x['rules'], 'note': 'The geographical indication fixes the boundary and label rules, not a grape list, yield or ageing time.'},
        'sources': x['law'],
    }
    d['completeness']['missing'] = ['sommelier layer', 'soil units from an official soil map']
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')


def search_names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, x in SOUTH3.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in SOUTH3.items():
        apply(rid, x)
    search_names()
    print(len(SOUTH3), 'regions')
