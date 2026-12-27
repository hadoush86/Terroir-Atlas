"""Tier 10, tenth list (Non-Italy EU 186), group 57 (27 Dec 2026): Austria, Belgium & Cyprus — final 6 Austria + 5 Belgium + 3 Cyprus PDOs (958 curated total — completes all AT, BE & CY data/somm regions).

Run after t10_iberia_g56.py, before build_curated.py. Safe to run again: every value is set, not appended.
All EU eAmbrosia records cited here were read on 27 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

S = lambda url, title, pub, tier='official': {'url': url, 'title': title, 'publisher': pub, 'accessed': '2026-12-27', 'tier': tier}

EAMB = lambda code, title: S(
    'https://ec.europa.eu/agriculture/eambrosia/geographical-indications-register/',
    f'{title} ({code}, EU eAmbrosia register)',
    'European Commission, DG AGRI (eAmbrosia)'
)

EU_KAR = EAMB('PDO-AT-A0218', 'Kärnten')
EU_NOE = EAMB('PDO-AT-A0221', 'Niederösterreich')
EU_OOE = EAMB('PDO-AT-A0223', 'Oberösterreich')
EU_SBG = EAMB('PDO-AT-A0224', 'Salzburg')
EU_TIR = EAMB('PDO-AT-A0230', 'Tirol')
EU_VBG = EAMB('PDO-AT-A0231', 'Vorarlberg')
EU_CDW = EAMB('PDO-BE-A0012', 'Crémant de Wallonie')
EU_HAS = EAMB('PDO-BE-A1492', 'Haspengouwse wijn')
EU_HEU = EAMB('PDO-BE-A1426', 'Heuvellandse wijn')
EU_VMW = EAMB('PDO-BE-A0011', 'Vin mousseux de qualité de Wallonie')
EU_VMK = EAMB('PDO-BE-A1430', 'Vlaamse mousserende kwaliteitswijn')
EU_AFA = EAMB('PDO-CY-A1623', 'Κρασοχώρια Λεμεσού - Αφάμης (Krasochoria Lemesou - Afamis)')
EU_LAO = EAMB('PDO-CY-A1624', 'Κρασοχώρια Λεμεσού - Λαόνα (Krasochoria Lemesou - Laona)')
EU_VPA = EAMB('PDO-CY-A1625', 'Βουνί Παναγιάς – Αμπελίτης (Vouni Panagias – Ampelitis)')

G57 = {
    'at-karnten': {
        'year': None,
        'history': (
            'Kärnten (Carinthia) is a southern Austrian federal-state PDO covering Alpine valley and hillside vineyards (EU PDO-AT-A0218). The specification centres on fruity, dry and aromatic Qualitätswein alongside Kabinett, Prädikatswein and Qualitätsschaumwein.',
            [('EU PDO', 'Austrian Qualitätswein PDO registered on EU eAmbrosia (PDO-AT-A0218)')],
            [EU_KAR]
        ),
        'search': ['Kärnten', 'Karnten', 'Carinthia'],
    },
    'at-niederosterreich': {
        'year': None,
        'history': (
            'Niederösterreich (Lower Austria) is Austria’s broad federal-state PDO along the Danube and its tributaries (EU PDO-AT-A0221). Nearly four-fifths of output is white—led by peppery, fresh Grüner Veltliner and wood-aged whites—alongside fruity Zweigelt and spicy Blaufränkisch reds.',
            [('EU PDO', 'Austrian Qualitätswein PDO registered on EU eAmbrosia (PDO-AT-A0221)')],
            [EU_NOE]
        ),
        'search': ['Niederösterreich', 'Niederosterreich', 'Lower Austria'],
    },
    'at-oberosterreich': {
        'year': None,
        'history': (
            'Oberösterreich (Upper Austria) is an Austrian federal-state PDO spanning small vineyard sites along the Danube and northern Alpine foothills (EU PDO-AT-A0223). It covers Qualitätswein, Kabinett, Prädikatswein and Qualitätsschaumwein with Grüner Veltliner and Zweigelt named as main varieties.',
            [('EU PDO', 'Austrian Qualitätswein PDO registered on EU eAmbrosia (PDO-AT-A0223)')],
            [EU_OOE]
        ),
        'search': ['Oberösterreich', 'Oberosterreich', 'Upper Austria'],
    },
    'at-salzburg': {
        'year': None,
        'history': (
            'Salzburg is a small Alpine Austrian federal-state PDO composed of scattered cool-climate parcels (EU PDO-AT-A0224). Wide day-to-night temperature swings build crisp acidity across Qualitätswein, Prädikatswein and Qualitätsschaumwein.',
            [('EU PDO', 'Austrian Qualitätswein PDO registered on EU eAmbrosia (PDO-AT-A0224)')],
            [EU_SBG]
        ),
        'search': ['Salzburg', 'Salzburg wine'],
    },
    'at-tirol': {
        'year': None,
        'history': (
            'Tirol (Tyrol) is an Alpine Austrian federal-state PDO covering small mountain-valley vineyard plots (EU PDO-AT-A0230). Its specification spans Qualitätswein, Kabinett, Prädikatswein and Qualitätsschaumwein with Grüner Veltliner listed as a main variety.',
            [('EU PDO', 'Austrian Qualitätswein PDO registered on EU eAmbrosia (PDO-AT-A0230)')],
            [EU_TIR]
        ),
        'search': ['Tirol', 'Tyrol'],
    },
    'at-vorarlberg': {
        'year': None,
        'history': (
            'Vorarlberg is Austria’s westernmost federal-state PDO near Lake Constance and the Rhine valley (EU PDO-AT-A0231). Small sheltered plots produce Qualitätswein, Kabinett, Prädikatswein and Qualitätsschaumwein under national quality-wine rules.',
            [('EU PDO', 'Austrian Qualitätswein PDO registered on EU eAmbrosia (PDO-AT-A0231)')],
            [EU_VBG]
        ),
        'search': ['Vorarlberg'],
    },
    'be-cremant-de-wallonie': {
        'year': None,
        'history': (
            'Crémant de Wallonie is a Belgian traditional-method sparkling PDO in southern Belgium’s Wallonia region (EU PDO-BE-A0012). Whole-bunch pressing and at least nine months on lees yield crisp, fine-bubbled white and rosé brut, sec and demi-sec wines.',
            [('EU PDO', 'Belgian traditional-method sparkling PDO registered on EU eAmbrosia (PDO-BE-A0012)')],
            [EU_CDW]
        ),
        'search': ['Crémant de Wallonie', 'Cremant de Wallonie'],
    },
    'be-haspengouwse-wijn': {
        'year': None,
        'history': (
            'Haspengouwse wijn is a Flemish still-wine PDO on the rolling loam and marl hills of Haspengouw in eastern Belgium (EU PDO-BE-A1492). Loam lends roundness while underlying marl contributes mineral structure and lively acidity.',
            [('EU PDO', 'Belgian still-wine PDO registered on EU eAmbrosia (PDO-BE-A1492)')],
            [EU_HAS]
        ),
        'search': ['Haspengouwse wijn', 'Haspengouw'],
    },
    'be-heuvellandse-wijn': {
        'year': None,
        'history': (
            'Heuvellandse wijn is a West Flanders hill-country PDO in western Belgium (EU PDO-BE-A1426). Maritime-cooled slopes yield aromatic, mineral whites and reds with spicy, floral lift alongside bottle-fermented sparkling wines.',
            [('EU PDO', 'Belgian PDO registered on EU eAmbrosia (PDO-BE-A1426)')],
            [EU_HEU]
        ),
        'search': ['Heuvellandse wijn', 'Heuvelland'],
    },
    'be-vin-mousseux-de-qualite-de-wallonie': {
        'year': None,
        'history': (
            'Vin mousseux de qualité de Wallonie is Wallonia’s traditional-method quality sparkling PDO in southern Belgium (EU PDO-BE-A0011). Cool northern vineyards produce lively white and rosé brut, sec and demi-sec sparkling wines with fine bubbles and mineral finish.',
            [('EU PDO', 'Belgian quality sparkling PDO registered on EU eAmbrosia (PDO-BE-A0011)')],
            [EU_VMW]
        ),
        'search': ['Vin mousseux de qualité de Wallonie', 'Vin mousseux de qualite de Wallonie'],
    },
    'be-vlaamse-mousserende-kwaliteitswijn': {
        'year': None,
        'history': (
            'Vlaamse mousserende kwaliteitswijn is Flanders’ bottle-fermented quality sparkling PDO across northern Belgium (EU PDO-BE-A1430). Chardonnay, Pinot varieties, Riesling, Auxerrois and Kerner yield fresh, fruit-driven sparkling wines.',
            [('EU PDO', 'Belgian quality sparkling PDO registered on EU eAmbrosia (PDO-BE-A1430)')],
            [EU_VMK]
        ),
        'search': ['Vlaamse mousserende kwaliteitswijn'],
    },
    'cy-krasochoria-lemesou-afamis': {
        'year': None,
        'history': (
            'Krasochoria Lemesou - Afamis is a mountain sub-zone PDO on the southern Troodos slopes above Limassol in Cyprus (EU PDO-CY-A1623). High-altitude vineyards yield citrus-bright Xynisteri whites and structured Maratheftiko and Mavro reds aged at least six months in bottle.',
            [('EU PDO', 'Cypriot PDO sub-zone registered on EU eAmbrosia (PDO-CY-A1623)')],
            [EU_AFA]
        ),
        'search': ['Krasochoria Lemesou - Afamis', 'Krasochoria Lemesou Afamis', 'Afamis'],
    },
    'cy-krasochoria-lemesou-laona': {
        'year': None,
        'history': (
            'Krasochoria Lemesou - Laona is a high-elevation PDO sub-zone in the Limassol wine villages of Cyprus (EU PDO-CY-A1624). Limestone mountain terraces produce intense, lemon-fresh Xynisteri whites and concentrated, bottle-aged Maratheftiko, Mavro and international reds.',
            [('EU PDO', 'Cypriot PDO sub-zone registered on EU eAmbrosia (PDO-CY-A1624)')],
            [EU_LAO]
        ),
        'search': ['Krasochoria Lemesou - Laona', 'Krasochoria Lemesou Laona'],
    },
    'cy-vouni-panagias-ampelitis': {
        'year': None,
        'history': (
            'Vouni Panagias – Ampelitis is a high-altitude mountain PDO in the Paphos district of western Cyprus (EU PDO-CY-A1625). Mountain slopes produce aromatic, balanced reds from Maratheftiko, Mavro, Lefkada and international grapes aged at least six months in bottle, alongside white and rosé wines.',
            [('EU PDO', 'Cypriot mountain PDO registered on EU eAmbrosia (PDO-CY-A1625)')],
            [EU_VPA]
        ),
        'search': ['Vouni Panagias - Ampelitis', 'Vouni Panagias Ampelitis', 'Vouni Panagias'],
    },
}


def apply(rid, x):
    p = f'data/regions/{rid}.json'
    d = load(p)
    text, dates, src = x['history']
    d['history'] = {'text': text, 'key_dates': [{'year': a, 'event': b} for a, b in dates], 'sources': src}
    if x['year'] is not None:
        y, note, s = x['year']
        d['classification']['year_created'] = {'value': y, 'unit': 'year', 'sources': [s], 'note': note}
        if isinstance(d.get('gaps'), dict) and isinstance(d['gaps'].get('items'), list):
            d['gaps']['items'] = [g for g in d['gaps']['items'] if g.get('what') != 'Year the name was first recognised']
    d['completeness']['missing'] = [m for m in d['completeness']['missing'] if m in ('boundary', 'hierarchy')] + ['sommelier layer', 'soil units from an official soil map']
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')


def search_names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, x in G57.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in G57.items():
        apply(rid, x)
    search_names()
    print(len(G57), 'regions')
