"""Twelfth List — Group 94 (EU XIV: HU 2 + IT 2 + MT 1 + NL 18 + PL 2 -> 1,860 curated).

Adds official EU eAmbrosia history, key_dates and search aliases for 25 European
PDO/PGI regions completing Hungary, Italy, Malta, the Netherlands and Poland.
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


EU_SUME = eu('Sümeg (PDO-HU-02823, EU eAmbrosia register)')
EU_ZEMP = eu('Zemplén (PGI-HU-A1375, EU eAmbrosia register)')
EU_CPON = eu('Casavecchia di Pontelatone (PDO-IT-A0241, EU eAmbrosia register)')
EU_ROMA = eu('Romagna (PDO-IT-A0507, EU eAmbrosia register)')
EU_MTIS = eu('Maltese Islands (PGI-MT-A1631, EU eAmbrosia register)')
EU_VOER = eu('De Voerendaalse Bergen (PDO-NL-02776, EU eAmbrosia register)')
EU_DREN = eu('Drenthe (PGI-NL-A0969, EU eAmbrosia register)')
EU_FLEV = eu('Flevoland (PGI-NL-A0380, EU eAmbrosia register)')
EU_FRIE = eu('Friesland (PGI-NL-A0972, EU eAmbrosia register)')
EU_GELD = eu('Gelderland (PGI-NL-A0962, EU eAmbrosia register)')
EU_GRON = eu('Groningen (PGI-NL-A0970, EU eAmbrosia register)')
EU_LIMB = eu('Limburg (PGI-NL-A0961, EU eAmbrosia register)')
EU_NBRA = eu('Noord-Brabant (PGI-NL-A0964, EU eAmbrosia register)')
EU_NHOL = eu('Noord-Holland (PGI-NL-A0966, EU eAmbrosia register)')
EU_OOLD = eu('Oolde (PDO-NL-02230, EU eAmbrosia register)')
EU_OVER = eu('Overijssel (PGI-NL-A0968, EU eAmbrosia register)')
EU_RIVI = eu('Rivierenland (PDO-NL-02774, EU eAmbrosia register)')
EU_SCHO = eu('Schouwen-Duiveland (PDO-NL-02775, EU eAmbrosia register)')
EU_TWEN = eu('Twente (PDO-NL-02873, EU eAmbrosia register)')
EU_UTRE = eu('Utrecht (PGI-NL-A0967, EU eAmbrosia register)')
EU_VIJL = eu('Vijlen (PDO-NL-02168, EU eAmbrosia register)')
EU_ZEEL = eu('Zeeland (PGI-NL-A0963, EU eAmbrosia register)')
EU_ZHOL = eu('Zuid-Holland (PGI-NL-A0965, EU eAmbrosia register)')
EU_DDOD = eu('Dolina Dolnej Odry (PGI-PL-03491, EU eAmbrosia register)')
EU_KAZI = eu('Kazimierz Dolny (PDO-PL-03502, EU eAmbrosia register)')


G94 = {
    'hu-sumeg': {
        'year': None,
        'history': (
            'Sümeg is a western Hungarian PDO north of Lake Balaton in Veszprém county protected in the EU eAmbrosia register (EU PDO-HU-02823, EU-protected 2026).',
            [('2026', 'Protected as an EU PDO on 28 October 2026 (PDO-HU-02823)')],
            [EU_SUME],
        ),
        'search': ['PDO Sumeg', 'Sumeg'],
    },
    'hu-zemplen': {
        'year': None,
        'history': (
            'Zemplén is a northern Hungarian white-only regional tájbor PGI on the hills of Borsod-Abaúj-Zemplén county, including hand-picked ice wine (EU PGI-HU-A1375, EU-protected 2006).',
            [('2006', 'Protected as an EU PGI on 26 January 2006 (PGI-HU-A1375)')],
            [EU_ZEMP],
        ),
        'search': ['PGI Zemplen', 'Zemplen'],
    },
    'it-casavecchia-di-pontelatone': {
        'year': None,
        'history': (
            'Casavecchia di Pontelatone is a Campanian DOC/PDO in Caserta dedicated to full-bodied, tannic dry red wine from the local Casavecchia grape (EU PDO-IT-A0241, EU-protected 2011).',
            [('2011', 'Protected as an EU PDO on 5 December 2011 (PDO-IT-A0241)')],
            [EU_CPON],
        ),
        'search': ['DOC Casavecchia di Pontelatone', 'Casavecchia di Pontelatone'],
    },
    'it-romagna': {
        'year': None,
        'history': (
            'Romagna is a broad Emilia-Romagna DOC/PDO covering varietal Sangiovese, Trebbiano, Albana Spumante, Pagadebit (Bombino Bianco) and Cagnina (Terrano) wines (EU PDO-IT-A0507, EU-protected 2011).',
            [('2011', 'Protected as an EU PDO on 13 December 2011 (PDO-IT-A0507)')],
            [EU_ROMA],
        ),
        'search': ['DOC Romagna', 'Romagna DOC'],
    },
    'mt-maltese-islands': {
        'year': None,
        'history': (
            'Maltese Islands is the archipelago-wide Mediterranean IGT/PGI of Malta and Gozo covering still, sparkling and semi-sparkling wines (EU PGI-MT-A1631, EU-protected 2009).',
            [('2009', 'Protected as an EU PGI on 8 August 2009 (PGI-MT-A1631)')],
            [EU_MTIS],
        ),
        'search': ['IGT Maltese Islands', 'Maltese Islands IGT'],
    },
    'nl-de-voerendaalse-bergen': {
        'year': None,
        'history': (
            'De Voerendaalse Bergen is a southern Limburg chalk-hill PDO in the Netherlands protected in the EU eAmbrosia register (EU PDO-NL-02776, EU-protected 2023).',
            [('2023', 'Protected as an EU PDO on 2 May 2023 (PDO-NL-02776)')],
            [EU_VOER],
        ),
        'search': ['BOB De Voerendaalse Bergen', 'De Voerendaalse Bergen', 'Voerendaalse Bergen'],
    },
    'nl-drenthe': {
        'year': None,
        'history': (
            'Drenthe is a northeastern Dutch provincial PGI on Ice Age sandy soils and boulder clay covering still and sparkling white and red wines (EU PGI-NL-A0969, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-NL-A0969)')],
            [EU_DREN],
        ),
        'search': ['BGA Drenthe', 'Drenthe wine'],
    },
    'nl-flevoland': {
        'year': None,
        'history': (
            'Flevoland is a central Dutch polder PGI on reclaimed IJsselmeer sea-clay soils covering still and sparkling white and red wines (EU PGI-NL-A0380, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-NL-A0380)')],
            [EU_FLEV],
        ),
        'search': ['BGA Flevoland', 'Flevoland wine'],
    },
    'nl-friesland': {
        'year': None,
        'history': (
            'Friesland is a northern Dutch coastal provincial PGI on sea-clay, peat and sandy soils covering still and sparkling white and red wines (EU PGI-NL-A0972, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-NL-A0972)')],
            [EU_FRIE],
        ),
        'search': ['BGA Friesland', 'Friesland wine'],
    },
    'nl-gelderland': {
        'year': None,
        'history': (
            'Gelderland is an eastern Dutch provincial PGI spanning the Betuwe river clays, Veluwe sands and Achterhoek covering still and sparkling wines (EU PGI-NL-A0962, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-NL-A0962)')],
            [EU_GELD],
        ),
        'search': ['BGA Gelderland', 'Gelderland wine'],
    },
    'nl-groningen': {
        'year': None,
        'history': (
            'Groningen is a far-northern Dutch provincial PGI on coastal sea clay and sandy soils covering still and sparkling white and red wines (EU PGI-NL-A0970, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-NL-A0970)')],
            [EU_GRON],
        ),
        'search': ['BGA Groningen', 'Groningen wine'],
    },
    'nl-limburg': {
        'year': None,
        'history': (
            'Limburg is a southern Dutch provincial PGI spanning the Maas valley and the southern Limburg hills covering still and sparkling wines (EU PGI-NL-A0961, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-NL-A0961)')],
            [EU_LIMB],
        ),
        'search': ['BGA Limburg', 'Limburg Netherlands'],
    },
    'nl-noord-brabant': {
        'year': None,
        'history': (
            'Noord-Brabant is a southern Dutch provincial PGI on wind-blown loamy sand and northwestern sea clay covering still and sparkling wines (EU PGI-NL-A0964, EU-protected 2007).',
            [('2007', 'Protected as an EU PGI on 28 April 2007 (PGI-NL-A0964)')],
            [EU_NBRA],
        ),
        'search': ['BGA Noord-Brabant', 'Noord-Brabant', 'North Brabant'],
    },
    'nl-noord-holland': {
        'year': None,
        'history': (
            'Noord-Holland is a northwestern Dutch provincial PGI from the Gooi glacial sands to coastal polders covering still and sparkling wines (EU PGI-NL-A0966, EU-protected 2007).',
            [('2007', 'Protected as an EU PGI on 28 April 2007 (PGI-NL-A0966)')],
            [EU_NHOL],
        ),
        'search': ['BGA Noord-Holland', 'Noord-Holland', 'North Holland'],
    },
    'nl-oolde': {
        'year': None,
        'history': (
            'Oolde is an Achterhoek estate-area PDO in Gelderland, the Netherlands, protected in the EU eAmbrosia register (EU PDO-NL-02230, EU-protected 2018).',
            [('2018', 'Protected as an EU PDO on 12 November 2018 (PDO-NL-02230)')],
            [EU_OOLD],
        ),
        'search': ['BOB Oolde', 'Oolde'],
    },
    'nl-overijssel': {
        'year': None,
        'history': (
            'Overijssel is an eastern Dutch provincial PGI on wind-blown sandy and boulder-clay soils covering still and sparkling white and red wines (EU PGI-NL-A0968, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-NL-A0968)')],
            [EU_OVER],
        ),
        'search': ['BGA Overijssel', 'Overijssel'],
    },
    'nl-rivierenland': {
        'year': None,
        'history': (
            'Rivierenland is a Dutch river-delta PDO in Gelderland protected in the EU eAmbrosia register (EU PDO-NL-02774, EU-protected 2022).',
            [('2022', 'Protected as an EU PDO on 19 December 2022 (PDO-NL-02774)')],
            [EU_RIVI],
        ),
        'search': ['BOB Rivierenland', 'Rivierenland'],
    },
    'nl-schouwen-duiveland': {
        'year': None,
        'history': (
            'Schouwen-Duiveland is a Zeeland coastal island PDO in the southwestern Netherlands protected in the EU eAmbrosia register (EU PDO-NL-02775, EU-protected 2023).',
            [('2023', 'Protected as an EU PDO on 13 October 2023 (PDO-NL-02775)')],
            [EU_SCHO],
        ),
        'search': ['BOB Schouwen-Duiveland', 'Schouwen-Duiveland'],
    },
    'nl-twente': {
        'year': None,
        'history': (
            'Twente is an eastern Overijssel PDO in the Netherlands protected in the EU eAmbrosia register (EU PDO-NL-02873, EU-protected 2024).',
            [('2024', 'Protected as an EU PDO on 8 July 2024 (PDO-NL-02873)')],
            [EU_TWEN],
        ),
        'search': ['BOB Twente', 'Twente'],
    },
    'nl-utrecht': {
        'year': None,
        'history': (
            'Utrecht is a central Dutch provincial PGI around the Utrechtse Heuvelrug glacial ridge covering still and sparkling white and red wines (EU PGI-NL-A0967, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-NL-A0967)')],
            [EU_UTRE],
        ),
        'search': ['BGA Utrecht', 'Utrecht wine'],
    },
    'nl-vijlen': {
        'year': None,
        'history': (
            'Vijlen is a southern Limburg hill-village PDO in the Netherlands protected in the EU eAmbrosia register (EU PDO-NL-02168, EU-protected 2018).',
            [('2018', 'Protected as an EU PDO on 12 November 2018 (PDO-NL-02168)')],
            [EU_VIJL],
        ),
        'search': ['BOB Vijlen', 'Vijlen'],
    },
    'nl-zeeland': {
        'year': None,
        'history': (
            'Zeeland is a southwestern Dutch coastal-island provincial PGI on sea clay and dune sands covering still and sparkling wines (EU PGI-NL-A0963, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-NL-A0963)')],
            [EU_ZEEL],
        ),
        'search': ['BGA Zeeland', 'Zeeland wine'],
    },
    'nl-zuid-holland': {
        'year': None,
        'history': (
            'Zuid-Holland is a western Dutch coastal and river-delta provincial PGI covering still and sparkling wines (EU PGI-NL-A0965, EU-protected 2007).',
            [('2007', 'Protected as an EU PGI on 28 April 2007 (PGI-NL-A0965)')],
            [EU_ZHOL],
        ),
        'search': ['BGA Zuid-Holland', 'Zuid-Holland', 'South Holland'],
    },
    'pl-dolina-dolnej-odry': {
        'year': None,
        'history': (
            'Dolina Dolnej Odry (Lower Oder Valley) is a northwestern Polish wine designation entered in the EU eAmbrosia register under PGI-PL-03491 (status: applied).',
            [],
            [EU_DDOD],
        ),
        'search': ['PGI Dolina Dolnej Odry', 'Dolina Dolnej Odry', 'Lower Oder Valley'],
    },
    'pl-kazimierz-dolny': {
        'year': None,
        'history': (
            'Kazimierz Dolny is an eastern Polish Vistula-gorge wine designation entered in the EU eAmbrosia register under PDO-PL-03502 (status: applied).',
            [],
            [EU_KAZI],
        ),
        'search': ['PDO Kazimierz Dolny', 'Kazimierz Dolny'],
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
    for rid, x in G94.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in G94.items():
        apply(rid, x)
    search_names()
    print(len(G94), 'regions')
