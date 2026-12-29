"""Tier 12, twelfth list (remaining 388 data/wines regions), group 81 (28 Dec 2026): EU I — first 25 of 388 remaining data/wines regions (AT 4, BE 3, BG 1, CY 4, CZ 2, DE 11; 1,535 curated total — Twelfth List 1/16).

Run after t11_it17_g80.py, before build_curated.py. Safe to run again: every value is set, not appended.
All EU eAmbrosia records cited here were read on 28 December 2026.
"""
import json

import batch11_spain_italy as b11
import doc_only
from batch9_usa import ROOT, load

S = lambda url, title, pub, tier='official': {'url': url, 'title': title, 'publisher': pub, 'accessed': '2026-12-28', 'tier': tier}

EAMB = lambda code, title: S(
    'https://ec.europa.eu/agriculture/eambrosia/geographical-indications-register/',
    f'{title} ({code}, EU eAmbrosia register)',
    'European Commission, DG AGRI (eAmbrosia)'
)

EU_BERG = EAMB('PGI-AT-A0211', 'Bergland')
EU_STEI = EAMB('PGI-AT-A0213', 'Steirerland')
EU_WEIN = EAMB('PGI-AT-A0212', 'Weinland')
EU_WGMS = EAMB('PDO-AT-02593', 'Wiener Gemischter Satz')
EU_MAAS = EAMB('PDO-BE+NL-02172', 'Maasvallei Limburg')
EU_JWAL = EAMB('PGI-BE-A0010', 'Vin de pays des jardins de Wallonie')
EU_VLAA = EAMB('PGI-BE-A1429', 'Vlaamse landwijn')
EU_DUNA = EAMB('PGI-BG-A1538', 'Дунавска равнина')
EU_LARN = EAMB('PGI-CY-A1620', 'Λάρνακα')
EU_LEFK = EAMB('PGI-CY-A1621', 'Λευκωσία')
EU_LEME = EAMB('PGI-CY-A1619', 'Λεμεσός')
EU_PAFO = EAMB('PGI-CY-A1618', 'Πάφος')
EU_CESK = EAMB('PGI-CZ-A0900', 'české')
EU_MORA = EAMB('PGI-CZ-A0902', 'moravské')
EU_AHRT = EAMB('PGI-DE-A1278', 'Ahrtaler Landwein')
EU_BADL = EAMB('PGI-DE-A1279', 'Badischer Landwein')
EU_BBOD = EAMB('PGI-DE-A1280', 'Bayerischer Bodensee-Landwein')
EU_BRAN = EAMB('PGI-DE-A1281', 'Brandenburger Landwein')
EU_BURG = EAMB('PDO-DE-N1822', 'Bürgstadter Berg')
EU_GROS = EAMB('PGI-DE-02660', 'Großräschener See')
EU_LMOS = EAMB('PGI-DE-A1283', 'Landwein der Mosel')
EU_LRUW = EAMB('PGI-DE-A1288', 'Landwein der Ruwer')
EU_LSAA = EAMB('PGI-DE-A1289', 'Landwein der Saar')
EU_LMAI = EAMB('PGI-DE-A1282', 'Landwein Main')
EU_LNEC = EAMB('PGI-DE-A1284', 'Landwein Neckar')

G81 = {
    'at-bergland': {
        'year': None,
        'history': (
            'Bergland is an Austrian PGI (Landwein) covering the Alpine federal states of Upper Austria, Salzburg, Carinthia, Tyrol and Vorarlberg (EU PGI-AT-A0211). It spans Landwein, Sturm, Gemischter Satz, Heuriger and Bergwein.',
            [('EU PGI', 'Austrian Landwein PGI registered on EU eAmbrosia (PGI-AT-A0211)')],
            [EU_BERG]
        ),
        'search': ['Bergland', 'Bergland Landwein', 'Bergland PGI'],
    },
    'at-steirerland': {
        'year': None,
        'history': (
            'Steirerland is an Austrian PGI (Landwein) covering the federal state of Styria (Steiermark) in southeastern Austria (EU PGI-AT-A0213). It spans Landwein, Sturm, Schilcher rosé, Gemischter Satz, Heuriger and Bergwein.',
            [('EU PGI', 'Austrian Landwein PGI registered on EU eAmbrosia (PGI-AT-A0213)')],
            [EU_STEI]
        ),
        'search': ['Steirerland', 'Steirerland Landwein', 'Steirerland PGI'],
    },
    'at-weinland': {
        'year': None,
        'history': (
            'Weinland is an Austrian PGI (Landwein) covering Lower Austria, Burgenland and Vienna in eastern Austria (EU PGI-AT-A0212). It encompasses Landwein, Sturm, Gemischter Satz, Heuriger and Bergwein across Austria’s core eastern wine belt.',
            [('EU PGI', 'Austrian Landwein PGI registered on EU eAmbrosia (PGI-AT-A0212)')],
            [EU_WEIN]
        ),
        'search': ['Weinland', 'Weinland Landwein', 'Weinland PGI'],
    },
    'at-wiener-gemischter-satz': {
        'year': None,
        'history': (
            'Wiener Gemischter Satz is a Viennese white-wine DAC (PDO) dedicated to co-planted, co-harvested and co-fermented field blends grown within the city of Vienna (EU PDO-AT-02593). It requires at least three white quality varieties with no single grape exceeding 50%.',
            [('EU PDO', 'Austrian DAC registered on EU eAmbrosia (PDO-AT-02593)')],
            [EU_WGMS]
        ),
        'search': ['Wiener Gemischter Satz', 'Wiener Gemischter Satz DAC'],
    },
    'be-maasvallei-limburg': {
        'year': None,
        'history': (
            'Maasvallei Limburg is a cross-border Belgian–Dutch PDO straddling the Meuse (Maas) valley across Belgian and Dutch Limburg (EU PDO-BE+NL-02172). Sitting on gravelly river terraces, it covers cool-climate still whites, rosés and reds.',
            [('EU PDO', 'Belgian–Dutch cross-border PDO registered on EU eAmbrosia (PDO-BE+NL-02172)')],
            [EU_MAAS]
        ),
        'search': ['Maasvallei Limburg', 'Maasvallei Limburg PDO', 'Maasvallei Limburg BOB'],
    },
    'be-vin-de-pays-des-jardins-de-wallonie': {
        'year': None,
        'history': (
            'Vin de pays des jardins de Wallonie is the regional Walloon PGI covering southern Belgium (EU PGI-BE-A0010). It spans cool-climate still dry-to-off-dry white, rosé and red wines across Wallonia.',
            [('EU PGI', 'Belgian PGI registered on EU eAmbrosia (PGI-BE-A0010)')],
            [EU_JWAL]
        ),
        'search': ['Vin de pays des jardins de Wallonie', 'Jardins de Wallonie', 'Jardins de Wallonie IGP'],
    },
    'be-vlaamse-landwijn': {
        'year': None,
        'history': (
            'Vlaamse landwijn is the regional Flemish PGI covering the Flemish Region of northern Belgium (EU PGI-BE-A1429). It produces crisp cool-climate white and red still wines from authorised Belgian varieties.',
            [('EU PGI', 'Belgian PGI registered on EU eAmbrosia (PGI-BE-A1429)')],
            [EU_VLAA]
        ),
        'search': ['Vlaamse landwijn', 'Vlaamse Landwijn BGA', 'Vlaamse Landwijn PGI'],
    },
    'bg-dunavska-ravnina': {
        'year': None,
        'history': (
            'Dunavska Ravnina (Дунавска равнина, Danube Plain) is a northern Bulgarian PGI spanning the Danube Plain north of the Balkan Mountains (EU PGI-BG-A1538). It covers dry-to-sweet whites, rosés and reds from local and international varieties.',
            [('EU PGI', 'Bulgarian PGI registered on EU eAmbrosia (PGI-BG-A1538)')],
            [EU_DUNA]
        ),
        'search': ['Dunavska Ravnina', 'Danube Plain', 'Dunavska Ravnina PGI'],
    },
    'cy-larnaka': {
        'year': None,
        'history': (
            'Larnaka (Λάρνακα) is a Cypriot PGI covering the Larnaca district of southeastern Cyprus (EU PGI-CY-A1620). It spans Mediterranean dry whites, rosés and reds from local Xynisteri, Maratheftiko and Lefkada alongside international varieties.',
            [('EU PGI', 'Cypriot PGI registered on EU eAmbrosia (PGI-CY-A1620)')],
            [EU_LARN]
        ),
        'search': ['Larnaka', 'Larnaca', 'Larnaka PGI'],
    },
    'cy-lefkosia': {
        'year': None,
        'history': (
            'Lefkosia (Λευκωσία) is a Cypriot PGI covering the Nicosia district across central Cyprus and the Troodos foothills (EU PGI-CY-A1621). It covers still whites, rosés and reds from indigenous and international grapes.',
            [('EU PGI', 'Cypriot PGI registered on EU eAmbrosia (PGI-CY-A1621)')],
            [EU_LEFK]
        ),
        'search': ['Lefkosia', 'Nicosia', 'Lefkosia PGI'],
    },
    'cy-lemesos': {
        'year': None,
        'history': (
            'Lemesos (Λεμεσός) is a Cypriot PGI covering the Limassol district on the southern slopes of the Troodos Mountains (EU PGI-CY-A1619). It spans dry whites, rosés, reds and sun-dried sweet wines.',
            [('EU PGI', 'Cypriot PGI registered on EU eAmbrosia (PGI-CY-A1619)')],
            [EU_LEME]
        ),
        'search': ['Lemesos', 'Limassol', 'Lemesos PGI'],
    },
    'cy-pafos': {
        'year': None,
        'history': (
            'Pafos (Πάφος) is a Cypriot PGI covering the Paphos district in western Cyprus (EU PGI-CY-A1618). It produces Mediterranean whites, rosés, reds and sun-dried sweet wines from highland and coastal vineyards.',
            [('EU PGI', 'Cypriot PGI registered on EU eAmbrosia (PGI-CY-A1618)')],
            [EU_PAFO]
        ),
        'search': ['Pafos', 'Paphos', 'Pafos PGI'],
    },
    'cz-ceske': {
        'year': None,
        'history': (
            'České (české zemské víno) is the Bohemian PGI covering the Bohemia wine region of the Czech Republic (EU PGI-CZ-A0900). It covers still white, rosé and red country wines alongside sparkling and liqueur wines.',
            [('EU PGI', 'Czech PGI registered on EU eAmbrosia (PGI-CZ-A0900)')],
            [EU_CESK]
        ),
        'search': ['Ceske', 'České', 'Ceske zemske vino', 'Bohemian PGI'],
    },
    'cz-moravske': {
        'year': None,
        'history': (
            'Moravské (moravské zemské víno) is the Moravian PGI covering the Moravia wine region of the southeastern Czech Republic (EU PGI-CZ-A0902). It spans still white, rosé and red country wines as well as sparkling and liqueur wines.',
            [('EU PGI', 'Czech PGI registered on EU eAmbrosia (PGI-CZ-A0902)')],
            [EU_MORA]
        ),
        'search': ['Moravske', 'Moravské', 'Moravske zemske vino', 'Moravian PGI'],
    },
    'de-ahrtaler-landwein': {
        'year': None,
        'history': (
            'Ahrtaler Landwein is a German PGI (Landwein) for the Ahr valley in northern Rhineland-Palatinate (EU PGI-DE-A1278). It covers dry and off-dry red, rosé and white country wines led by Spätburgunder, Portugieser and Riesling.',
            [('EU PGI', 'German Landwein PGI registered on EU eAmbrosia (PGI-DE-A1278)')],
            [EU_AHRT]
        ),
        'search': ['Ahrtaler Landwein', 'Ahrtaler Landwein PGI'],
    },
    'de-badischer-landwein': {
        'year': None,
        'history': (
            'Badischer Landwein is a German PGI (Landwein) covering Baden in Baden-Württemberg (EU PGI-DE-A1279). It spans dry and off-dry white, rosé, red, Blanc de Noirs and Rotling country wines.',
            [('EU PGI', 'German Landwein PGI registered on EU eAmbrosia (PGI-DE-A1279)')],
            [EU_BADL]
        ),
        'search': ['Badischer Landwein', 'Badischer Landwein PGI'],
    },
    'de-bayerischer-bodensee-landwein': {
        'year': None,
        'history': (
            'Bayerischer Bodensee-Landwein is a German PGI (Landwein) for the Bavarian shore of Lake Constance around Lindau (EU PGI-DE-A1280). It covers white, red, rosé, Blanc de Noirs and Rotling country wines.',
            [('EU PGI', 'German Landwein PGI registered on EU eAmbrosia (PGI-DE-A1280)')],
            [EU_BBOD]
        ),
        'search': ['Bayerischer Bodensee-Landwein', 'Bodensee Landwein'],
    },
    'de-brandenburger-landwein': {
        'year': None,
        'history': (
            'Brandenburger Landwein is an eastern German PGI (Landwein) covering vineyards in the state of Brandenburg (EU PGI-DE-A1281). It produces crisp northern-latitude white, rosé and red country wines.',
            [('EU PGI', 'German Landwein PGI registered on EU eAmbrosia (PGI-DE-A1281)')],
            [EU_BRAN]
        ),
        'search': ['Brandenburger Landwein', 'Brandenburg Landwein'],
    },
    'de-burgstadter-berg': {
        'year': None,
        'history': (
            'Bürgstadter Berg is a German single-site PDO in Churfranken along the Main river in Bavaria (EU PDO-DE-N1822). Perched on weathered red Buntsandstein sandstone slopes above Bürgstadt, it is known for dry Spätburgunder and Riesling.',
            [('EU PDO', 'German PDO registered on EU eAmbrosia (PDO-DE-N1822)')],
            [EU_BURG]
        ),
        'search': ['Burgstadter Berg', 'Bürgstadter Berg', 'Bürgstadter Berg PDO'],
    },
    'de-grossraschener-see': {
        'year': None,
        'history': (
            'Großräschener See is a Lusatian German PGI around Lake Großräschen in southern Brandenburg (EU PGI-DE-02660). Planted on reclaimed lakeside slopes, it covers cool-climate still whites, rosés and reds.',
            [('EU PGI', 'German PGI registered on EU eAmbrosia (PGI-DE-02660)')],
            [EU_GROS]
        ),
        'search': ['Grossraschener See', 'Großräschener See', 'Großräschener See PGI'],
    },
    'de-landwein-der-mosel': {
        'year': None,
        'history': (
            'Landwein der Mosel is a German PGI (Landwein) covering the Mosel river valley across Rhineland-Palatinate and Saarland (EU PGI-DE-A1283). It spans dry and off-dry white, rosé and red country wines.',
            [('EU PGI', 'German Landwein PGI registered on EU eAmbrosia (PGI-DE-A1283)')],
            [EU_LMOS]
        ),
        'search': ['Landwein der Mosel', 'Mosel Landwein'],
    },
    'de-landwein-der-ruwer': {
        'year': None,
        'history': (
            'Landwein der Ruwer is a German PGI (Landwein) covering the Ruwer tributary valley in Rhineland-Palatinate (EU PGI-DE-A1288). It produces crisp dry and off-dry white, rosé and red country wines.',
            [('EU PGI', 'German Landwein PGI registered on EU eAmbrosia (PGI-DE-A1288)')],
            [EU_LRUW]
        ),
        'search': ['Landwein der Ruwer', 'Ruwer Landwein'],
    },
    'de-landwein-der-saar': {
        'year': None,
        'history': (
            'Landwein der Saar is a German PGI (Landwein) covering the lower Saar valley in Rhineland-Palatinate (EU PGI-DE-A1289). It produces cool-climate dry and off-dry white, rosé and red country wines.',
            [('EU PGI', 'German Landwein PGI registered on EU eAmbrosia (PGI-DE-A1289)')],
            [EU_LSAA]
        ),
        'search': ['Landwein der Saar', 'Saar Landwein'],
    },
    'de-landwein-main': {
        'year': None,
        'history': (
            'Landwein Main is a German PGI (Landwein) covering Franconia along the Main river in Bavaria (EU PGI-DE-A1282). It spans white, red, rosé, Blanc de Noirs and Rotling country wines.',
            [('EU PGI', 'German Landwein PGI registered on EU eAmbrosia (PGI-DE-A1282)')],
            [EU_LMAI]
        ),
        'search': ['Landwein Main', 'Main Landwein'],
    },
    'de-landwein-neckar': {
        'year': None,
        'history': (
            'Landwein Neckar is a German PGI (Landwein) covering the Württemberg Neckar valley in Baden-Württemberg (EU PGI-DE-A1284). It spans white, red, rosé, Blanc de Noir, Rotling and seasonal Federweißer.',
            [('EU PGI', 'German Landwein PGI registered on EU eAmbrosia (PGI-DE-A1284)')],
            [EU_LNEC]
        ),
        'search': ['Landwein Neckar', 'Neckar Landwein'],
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
    doc_only.history(rid, d)
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1) + '\n', 'utf8')


def search_names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, x in G81.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in G81.items():
        apply(rid, x)
    search_names()
    print(len(G81), 'regions')
