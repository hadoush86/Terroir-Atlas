"""Twelfth List — Group 96 (EU XVI: RO 4 + SI 3 + SK 4 + UA 2 -> 1,898 curated).

Final batch of the Twelfth List, completing 100% of all 1,757 data/wines regions.
Adds official EU eAmbrosia history, key_dates and search aliases for 13 European
PDO/PGI regions completing Romania (4), Slovenia (3), Slovakia (4) and Ukraine (2).
Safe to run again.
"""
import json
from pathlib import Path
import batch11_spain_italy as b11
import doc_only

ROOT = Path(__file__).resolve().parents[2]
ACC = '2026-12-28'
EU_URL = 'https://ec.europa.eu/agriculture/eambrosia/geographical-indications-register/'
EU_PUB = 'European Commission, DG AGRI (eAmbrosia)'


def eu(title):
    return {'url': EU_URL, 'title': title, 'publisher': EU_PUB, 'accessed': ACC, 'tier': 'official'}


EU_STRU = eu('Strunga (PDO-RO-03446, EU eAmbrosia register)')
EU_TDUN = eu('Terasele Dunării (PGI-RO-A1077, EU eAmbrosia register)')
EU_VCAR = eu('Viile Caraşului (PGI-RO-A0032, EU eAmbrosia register)')
EU_VTIM = eu('Viile Timişului (PGI-RO-A0108, EU eAmbrosia register)')
EU_PODR = eu('Podravje (PGI-SI-A0995, EU eAmbrosia register)')
EU_POSA = eu('Posavje (PGI-SI-A1061, EU eAmbrosia register)')
EU_PRIM = eu('Primorska (PGI-SI-A1094, EU eAmbrosia register)')
EU_RFRA = eu('Račanská frankovka (PDO-SK-03435, EU eAmbrosia register)')
EU_SRUB = eu('Skalický rubín (PDO-SK-01899, EU eAmbrosia register)')
EU_SLOV = eu('Slovenská (PGI-SK-A1361, EU eAmbrosia register)')
EU_TOKS = eu('TOKAJSKÉ VÍNO zo slovenskej oblasti (PDO-SK-02856, EU eAmbrosia register)')
EU_AABA = eu('Аша-Aбаг / Acha-Abag (PGI-UA-03461, EU eAmbrosia register)')
EU_CHAB = eu('Шабаг / Chabag (PDO-UA-03439, EU eAmbrosia register)')


G96 = {
    'ro-strunga': {
        'year': None,
        'history': (
            'Strunga is a Moldavian hill wine designation in Iași county, eastern Romania, entered in the EU eAmbrosia register under PDO-RO-03446 (status: applied).',
            [],
            [EU_STRU],
        ),
        'search': ['DOC Strunga', 'Strunga'],
    },
    'ro-terasele-dunarii': {
        'year': None,
        'history': (
            'Terasele Dunării is a southern Romanian IG/PGI following the left bank of the Danube from Zimnicea to Însurăței (EU PGI-RO-A1077, EU-protected 2007).',
            [('2007', 'Protected as an EU PGI on 28 April 2007 (PGI-RO-A1077)')],
            [EU_TDUN],
        ),
        'search': ['IG Terasele Dunarii', 'Terasele Dunarii', 'Danube Terraces'],
    },
    'ro-viile-carasului': {
        'year': None,
        'history': (
            'Viile Caraşului is a Banat hill IG/PGI in southwestern Romania by the Dognecea mountains at 110–240 m (EU PGI-RO-A0032, EU-protected 2007).',
            [('2007', 'Protected as an EU PGI on 28 April 2007 (PGI-RO-A0032)')],
            [EU_VCAR],
        ),
        'search': ['IG Viile Carasului', 'Viile Carasului'],
    },
    'ro-viile-timisului': {
        'year': None,
        'history': (
            'Viile Timişului is a western Romanian Banat IG/PGI in Timiș county protected in the EU eAmbrosia register (EU PGI-RO-A0108, EU-protected 2007).',
            [('2007', 'Protected as an EU PGI on 28 April 2007 (PGI-RO-A0108)')],
            [EU_VTIM],
        ),
        'search': ['IG Viile Timisului', 'Viile Timisului'],
    },
    'si-podravje': {
        'year': None,
        'history': (
            'Podravje is Slovenia’s northeastern Deželno vino PGO/PGI running from Pohorje to the Lendava hills along the Drava and Mura basins (EU PGI-SI-A0995, EU-protected 2006).',
            [('2006', 'Protected as an EU PGI on 26 January 2006 (PGI-SI-A0995)')],
            [EU_PODR],
        ),
        'search': ['PGO Podravje', 'Podravje'],
    },
    'si-posavje': {
        'year': None,
        'history': (
            'Posavje is Slovenia’s southeastern Deželno vino PGO/PGI uniting Bela Krajina, Bizeljsko-Sremič and Dolenjska along the Sava river (EU PGI-SI-A1061, EU-protected 2006).',
            [('2006', 'Protected as an EU PGI on 26 January 2006 (PGI-SI-A1061)')],
            [EU_POSA],
        ),
        'search': ['PGO Posavje', 'Posavje'],
    },
    'si-primorska': {
        'year': None,
        'history': (
            'Primorska is Slovenia’s western Adriatic-to-Alpine Deželno vino PGO/PGI uniting Vipava Valley, Goriška Brda, Kras and Slovenian Istria (EU PGI-SI-A1094, EU-protected 2006).',
            [('2006', 'Protected as an EU PGI on 26 January 2006 (PGI-SI-A1094)')],
            [EU_PRIM],
        ),
        'search': ['PGO Primorska', 'Primorska'],
    },
    'sk-racanska-frankovka': {
        'year': None,
        'history': (
            'Račanská frankovka is a Little Carpathians wine designation in Rača (Bratislava), Slovakia, entered in the EU eAmbrosia register under PDO-SK-03435 (status: published).',
            [],
            [EU_RFRA],
        ),
        'search': ['PDO Racanska frankovka', 'Racanska frankovka'],
    },
    'sk-skalicky-rubin': {
        'year': None,
        'history': (
            'Skalický rubín is a western Slovakian red-wine PDO around Skalica in the Little Carpathians protected in the EU eAmbrosia register (EU PDO-SK-01899, EU-protected 2017).',
            [('2017', 'Protected as an EU PDO on 15 December 2017 (PDO-SK-01899)')],
            [EU_SRUB],
        ),
        'search': ['PDO Skalicky rubin', 'Skalicky rubin'],
    },
    'sk-slovenska': {
        'year': None,
        'history': (
            'Slovenská is Slovakia’s nationwide regional wine PGI covering white, rosé and red wines from 100–350 m slopes and plains across the country (EU PGI-SK-A1361, EU-protected 2011).',
            [('2011', 'Protected as an EU PGI on 21 December 2011 (PGI-SK-A1361)')],
            [EU_SLOV],
        ),
        'search': ['PGI Slovenska', 'Slovenska wine'],
    },
    'sk-tokajske-vino-zo-slovenskej-oblasti': {
        'year': None,
        'history': (
            'TOKAJSKÉ VÍNO zo slovenskej oblasti is the Slovakian Tokaj PDO in southeastern Slovakia protected in the EU eAmbrosia register (EU PDO-SK-02856, EU-protected 2025).',
            [('2025', 'Protected as an EU PDO on 3 July 2025 (PDO-SK-02856)')],
            [EU_TOKS],
        ),
        'search': ['Tokajske vino zo slovenskej oblasti', 'Slovak Tokaj'],
    },
    'ua-acha-abag': {
        'year': None,
        'history': (
            'Acha-Abag (Аша-Абаг) is a Black Sea coastal wine designation in Shabo, Odesa Oblast, southern Ukraine, entered in the EU eAmbrosia register under PGI-UA-03461 (status: applied).',
            [],
            [EU_AABA],
        ),
        'search': ['PGI Acha-Abag', 'Acha-Abag', 'Asha-Abag'],
    },
    'ua-chabag': {
        'year': None,
        'history': (
            'Chabag (Шабаг) is a Black Sea coastal wine designation in Shabo, Odesa Oblast, southern Ukraine, entered in the EU eAmbrosia register under PDO-UA-03439 (status: applied).',
            [],
            [EU_CHAB],
        ),
        'search': ['PDO Chabag', 'Chabag', 'Shabag'],
    },
}


def load(p):
    return json.loads((ROOT / p).read_text('utf8'))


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
    for rid, x in G96.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in G96.items():
        apply(rid, x)
    search_names()
    print(len(G96), 'regions')
