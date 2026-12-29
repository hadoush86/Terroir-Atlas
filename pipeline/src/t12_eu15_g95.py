"""Twelfth List — Group 95 (EU XV: PL 1 + PT 12 + RO 12 -> 1,885 curated).

Adds official EU eAmbrosia history, key_dates and search aliases for 25 European
PDO/PGI regions completing Poland (1) and Portugal (12) plus 12 Romanian PDO/PGIs.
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


EU_LIBI = eu('Libiąż (PDO-PL-03523, EU eAmbrosia register)')
EU_ACOR = eu('Açores (PGI-PT-A1447, EU eAmbrosia register)')
EU_ALEN = eu('Alentejano (PGI-PT-A1543, EU eAmbrosia register)')
EU_ALGA = eu('Algarve (PGI-PT-A1448, EU eAmbrosia register)')
EU_BATL = eu('Beira Atlântico (PGI-PT-02350, EU eAmbrosia register)')
EU_DURI = eu('Duriense (PGI-PT-A0124, EU eAmbrosia register)')
EU_MINH = eu('Minho (PGI-PT-A1536, EU eAmbrosia register)')
EU_PSET = eu('Península de Setúbal (PGI-PT-A1459, EU eAmbrosia register)')
EU_TBEI = eu('Terras da Beira (PGI-PT-02355, EU eAmbrosia register)')
EU_TCIS = eu('Terras de Cister (PGI-PT-02351, EU eAmbrosia register)')
EU_TDAO = eu('Terras do Dão (PGI-PT-02352, EU eAmbrosia register)')
EU_TMAD = eu('Terras Madeirenses (PGI-PT-A0040, EU eAmbrosia register)')
EU_TRAN = eu('Transmontano (PGI-PT-A1467, EU eAmbrosia register)')
EU_ADAM = eu('Adamclisi (PDO-RO-N0037, EU eAmbrosia register)')
EU_CDOB = eu('Colinele Dobrogei (PGI-RO-A0612, EU eAmbrosia register)')
EU_DCRI = eu('Dealurile Crişanei (PGI-RO-A0106, EU eAmbrosia register)')
EU_DMOL = eu('Dealurile Moldovei (PGI-RO-A1591, EU eAmbrosia register)')
EU_DMUN = eu('Dealurile Munteniei (PGI-RO-A1085, EU eAmbrosia register)')
EU_DOLT = eu('Dealurile Olteniei (PGI-RO-A1095, EU eAmbrosia register)')
EU_DSAT = eu('Dealurile Sătmarului (PGI-RO-A0107, EU eAmbrosia register)')
EU_DTRA = eu('Dealurile Transilvaniei (PGI-RO-A0288, EU eAmbrosia register)')
EU_DVRA = eu('Dealurile Vrancei (PGI-RO-A1582, EU eAmbrosia register)')
EU_DZAR = eu('Dealurile Zarandului (PGI-RO-A0031, EU eAmbrosia register)')
EU_INSU = eu('Însurăţei (PDO-RO-N1588, EU eAmbrosia register)')
EU_JIDV = eu('Jidvei (PDO-RO-02854, EU eAmbrosia register)')


G95 = {
    'pl-libiaz': {
        'year': None,
        'history': (
            'Libiąż is a Lesser Poland wine designation in Chrzanów County entered in the EU eAmbrosia register under PDO-PL-03523 (status: applied).',
            [],
            [EU_LIBI],
        ),
        'search': ['PDO Libiaz', 'Libiaz'],
    },
    'pt-acores': {
        'year': None,
        'history': (
            'Açores is the Atlantic volcanic archipelago IGP/PGI of the Azores covering still white and red wines grown on basalt and trachyte soils (EU PGI-PT-A1447, EU-protected 2006).',
            [('2006', 'Protected as an EU PGI on 26 January 2006 (PGI-PT-A1447)')],
            [EU_ACOR],
        ),
        'search': ['IGP Acores', 'Vinho Regional Acores', 'Azores IGP'],
    },
    'pt-alentejano': {
        'year': None,
        'history': (
            'Alentejano is the broad southern Portuguese Vinho Regional IGP/PGI spanning Portalegre, Évora and Beja districts (EU PGI-PT-A1543, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-PT-A1543)')],
            [EU_ALEN],
        ),
        'search': ['IGP Alentejano', 'Vinho Regional Alentejano', 'Alentejano'],
    },
    'pt-algarve': {
        'year': None,
        'history': (
            'Algarve is the southernmost Portuguese Vinho Regional IGP/PGI on limestone, sand and schist soils along the Atlantic coast (EU PGI-PT-A1448, EU-protected 1999).',
            [('1999', 'Protected as an EU PGI on 19 February 1999 (PGI-PT-A1448)')],
            [EU_ALGA],
        ),
        'search': ['IGP Algarve', 'Vinho Regional Algarve', 'Algarve'],
    },
    'pt-beira-atlantico': {
        'year': None,
        'history': (
            'Beira Atlântico is a central-coastal Portuguese Vinho Regional IGP/PGI around Bairrada and Coimbra protected in the EU eAmbrosia register (EU PGI-PT-02350, EU-protected 2024).',
            [('2024', 'Protected as an EU PGI on 26 February 2024 (PGI-PT-02350)')],
            [EU_BATL],
        ),
        'search': ['IGP Beira Atlantico', 'Beira Atlantico'],
    },
    'pt-duriense': {
        'year': None,
        'history': (
            'Duriense is the Douro basin Vinho Regional IGP/PGI covering 250,000 ha in northeastern Portugal (EU PGI-PT-A0124, EU-protected 2007).',
            [('2007', 'Protected as an EU PGI on 28 April 2007 (PGI-PT-A0124)')],
            [EU_DURI],
        ),
        'search': ['IGP Duriense', 'Vinho Regional Duriense', 'Duriense'],
    },
    'pt-minho': {
        'year': None,
        'history': (
            'Minho is the northwestern Portuguese Vinho Regional IGP/PGI below 700 m between the Minho river, Atlantic coast and Douro (EU PGI-PT-A1536, EU-protected 1999).',
            [('1999', 'Protected as an EU PGI on 19 February 1999 (PGI-PT-A1536)')],
            [EU_MINH],
        ),
        'search': ['IGP Minho', 'Vinho Regional Minho', 'Minho'],
    },
    'pt-peninsula-de-setubal': {
        'year': None,
        'history': (
            'Península de Setúbal is the coastal Portuguese Vinho Regional IGP/PGI south of Lisbon between the Tejo and Sado estuaries (EU PGI-PT-A1459, EU-protected 2009).',
            [('2009', 'Protected as an EU PGI on 1 August 2009 (PGI-PT-A1459)')],
            [EU_PSET],
        ),
        'search': ['IGP Peninsula de Setubal', 'Peninsula de Setubal'],
    },
    'pt-terras-da-beira': {
        'year': None,
        'history': (
            'Terras da Beira is an inland highland Portuguese Vinho Regional IGP/PGI covering Beira Interior protected in the EU eAmbrosia register (EU PGI-PT-02355, EU-protected 2023).',
            [('2023', 'Protected as an EU PGI on 13 October 2023 (PGI-PT-02355)')],
            [EU_TBEI],
        ),
        'search': ['IGP Terras da Beira', 'Terras da Beira'],
    },
    'pt-terras-de-cister': {
        'year': None,
        'history': (
            'Terras de Cister is a northern-interior Portuguese Vinho Regional IGP/PGI around Távora-Varosa protected in the EU eAmbrosia register (EU PGI-PT-02351, EU-protected 2023).',
            [('2023', 'Protected as an EU PGI on 17 October 2023 (PGI-PT-02351)')],
            [EU_TCIS],
        ),
        'search': ['IGP Terras de Cister', 'Terras de Cister'],
    },
    'pt-terras-do-dao': {
        'year': None,
        'history': (
            'Terras do Dão is a central-northern Portuguese Vinho Regional IGP/PGI overlapping the Dão granite plateau protected in the EU eAmbrosia register (EU PGI-PT-02352, EU-protected 2023).',
            [('2023', 'Protected as an EU PGI on 17 October 2023 (PGI-PT-02352)')],
            [EU_TDAO],
        ),
        'search': ['IGP Terras do Dao', 'Terras do Dao'],
    },
    'pt-terras-madeirenses': {
        'year': None,
        'history': (
            'Terras Madeirenses is the Madeira island Vinho Regional IGP/PGI for unfortified still wines from steep poios terraces (EU PGI-PT-A0040, EU-protected 2007).',
            [('2007', 'Protected as an EU PGI on 28 April 2007 (PGI-PT-A0040)')],
            [EU_TMAD],
        ),
        'search': ['IGP Terras Madeirenses', 'Terras Madeirenses'],
    },
    'pt-transmontano': {
        'year': None,
        'history': (
            'Transmontano is the far-northeastern Portuguese Vinho Regional IGP/PGI overlapping Trás-os-Montes (EU PGI-PT-A1467, EU-protected 2007).',
            [('2007', 'Protected as an EU PGI on 28 April 2007 (PGI-PT-A1467)')],
            [EU_TRAN],
        ),
        'search': ['IGP Transmontano', 'Vinho Regional Transmontano', 'Transmontano'],
    },
    'ro-adamclisi': {
        'year': None,
        'history': (
            'Adamclisi is a Dobrogea plateau DOC/PDO in southeastern Romania protected in the EU eAmbrosia register (EU PDO-RO-N0037, EU-protected 2020).',
            [('2020', 'Protected as an EU PDO on 30 July 2020 (PDO-RO-N0037)')],
            [EU_ADAM],
        ),
        'search': ['DOC Adamclisi', 'Adamclisi'],
    },
    'ro-colinele-dobrogei': {
        'year': None,
        'history': (
            'Colinele Dobrogei is the southeastern Romanian IG/PGI on the loess Dobrogea plateau between the Danube and the Black Sea (EU PGI-RO-A0612, EU-protected 2007).',
            [('2007', 'Protected as an EU PGI on 28 April 2007 (PGI-RO-A0612)')],
            [EU_CDOB],
        ),
        'search': ['IG Colinele Dobrogei', 'Colinele Dobrogei'],
    },
    'ro-dealurile-crisanei': {
        'year': None,
        'history': (
            'Dealurile Crişanei is a northwestern Romanian IG/PGI around the Crișul Repede valley covering 19 white and red varietals without chaptalisation (EU PGI-RO-A0106, EU-protected 2007).',
            [('2007', 'Protected as an EU PGI on 28 April 2007 (PGI-RO-A0106)')],
            [EU_DCRI],
        ),
        'search': ['IG Dealurile Crisanei', 'Dealurile Crisanei'],
    },
    'ro-dealurile-moldovei': {
        'year': None,
        'history': (
            'Dealurile Moldovei is Romania’s largest wine IG/PGI spanning nine Moldavian vineyard districts including Cotnari, Iași, Huși and Nicorești (EU PGI-RO-A1591, EU-protected 2007).',
            [('2007', 'Protected as an EU PGI on 28 April 2007 (PGI-RO-A1591)')],
            [EU_DMOL],
        ),
        'search': ['IG Dealurile Moldovei', 'Dealurile Moldovei'],
    },
    'ro-dealurile-munteniei': {
        'year': None,
        'history': (
            'Dealurile Munteniei is a southern Carpathian foothill IG/PGI between the Teleajen and Buzău rivers in Muntenia, Romania (EU PGI-RO-A1085, EU-protected 2007).',
            [('2007', 'Protected as an EU PGI on 28 April 2007 (PGI-RO-A1085)')],
            [EU_DMUN],
        ),
        'search': ['IG Dealurile Munteniei', 'Dealurile Munteniei'],
    },
    'ro-dealurile-olteniei': {
        'year': None,
        'history': (
            'Dealurile Olteniei is a southwestern Romanian IG/PGI running from the Carpathians to the Danube across sunny natural amphitheatres (EU PGI-RO-A1095, EU-protected 2007).',
            [('2007', 'Protected as an EU PGI on 28 April 2007 (PGI-RO-A1095)')],
            [EU_DOLT],
        ),
        'search': ['IG Dealurile Olteniei', 'Dealurile Olteniei'],
    },
    'ro-dealurile-satmarului': {
        'year': None,
        'history': (
            'Dealurile Sătmarului is a northwestern Romanian IG/PGI in the sheltered hills of Maramureș and Satu Mare covering 18 white and red varietals (EU PGI-RO-A0107, EU-protected 2007).',
            [('2007', 'Protected as an EU PGI on 28 April 2007 (PGI-RO-A0107)')],
            [EU_DSAT],
        ),
        'search': ['IG Dealurile Satmarului', 'Dealurile Satmarului'],
    },
    'ro-dealurile-transilvaniei': {
        'year': None,
        'history': (
            'Dealurile Transilvaniei is the central Romanian IG/PGI across the Transylvanian Plateau including the Someș and Târnave plateaus (EU PGI-RO-A0288, EU-protected 2007).',
            [('2007', 'Protected as an EU PGI on 28 April 2007 (PGI-RO-A0288)')],
            [EU_DTRA],
        ),
        'search': ['IG Dealurile Transilvaniei', 'Dealurile Transilvaniei'],
    },
    'ro-dealurile-vrancei': {
        'year': None,
        'history': (
            'Dealurile Vrancei is an eastern Carpathian foothill IG/PGI in Vrancea at 100–300 m on loess over sands and clays (EU PGI-RO-A1582, EU-protected 2007).',
            [('2007', 'Protected as an EU PGI on 28 April 2007 (PGI-RO-A1582)')],
            [EU_DVRA],
        ),
        'search': ['IG Dealurile Vrancei', 'Dealurile Vrancei'],
    },
    'ro-dealurile-zarandului': {
        'year': None,
        'history': (
            'Dealurile Zarandului is a western Romanian IG/PGI on steep, south-facing iron-rich terraced slopes of the Zarand hills (EU PGI-RO-A0031, EU-protected 2007).',
            [('2007', 'Protected as an EU PGI on 28 April 2007 (PGI-RO-A0031)')],
            [EU_DZAR],
        ),
        'search': ['IG Dealurile Zarandului', 'Dealurile Zarandului'],
    },
    'ro-insuratei': {
        'year': None,
        'history': (
            'Însurăţei is an eastern Wallachian plain DOC/PDO in Brăila county, Romania, protected in the EU eAmbrosia register (EU PDO-RO-N1588, EU-protected 2018).',
            [('2018', 'Protected as an EU PDO on 14 November 2018 (PDO-RO-N1588)')],
            [EU_INSU],
        ),
        'search': ['DOC Insuratei', 'Insuratei'],
    },
    'ro-jidvei': {
        'year': None,
        'history': (
            'Jidvei is a Târnave valley DOC/PDO in Transylvania, Romania, protected in the EU eAmbrosia register (EU PDO-RO-02854, EU-protected 2025).',
            [('2025', 'Protected as an EU PDO on 23 January 2025 (PDO-RO-02854)')],
            [EU_JIDV],
        ),
        'search': ['DOC Jidvei', 'Jidvei'],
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
    for rid, x in G95.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in G95.items():
        apply(rid, x)
    search_names()
    print(len(G95), 'regions')
