"""Twelfth List — Group 91 (EU XI: GR 25 data/wines regions -> 1,785 curated).

Adds official EU eAmbrosia history, key_dates and search aliases for 25 Greek
PGI regions. Safe to run again.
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


EU_MART = eu('Μαρτίνο / Martino (PGI-GR-A1531, EU eAmbrosia register)')
EU_MESS = eu('Μεσσηνία / Messinia (PGI-GR-A1009, EU eAmbrosia register)')
EU_META = eu('Μεταξάτων / Metaxaton (PGI-GR-A1019, EU eAmbrosia register)')
EU_METE = eu('Μετέωρα / Meteora (PGI-GR-A1530, EU eAmbrosia register)')
EU_METS = eu('Μέτσοβο / Metsovo (PGI-GR-A0942, EU eAmbrosia register)')
EU_NMES = eu('Νέα Μεσημβρία / Nea Mesimvria (PGI-GR-A1574, EU eAmbrosia register)')
EU_OPOU = eu('Οπούντια Λοκρίδας / Opountia Lokridas (PGI-GR-A1562, EU eAmbrosia register)')
EU_PALL = eu('Παλλήνη / Pallini (PGI-GR-A0265, EU eAmbrosia register)')
EU_PANG = eu('Παγγαίο / Pangaio (PGI-GR-A0865, EU eAmbrosia register)')
EU_PARN = eu('Παρνασσός / Parnassos (PGI-GR-A1026, EU eAmbrosia register)')
EU_PELL = eu('Πέλλα / Pella (PGI-GR-A0425, EU eAmbrosia register)')
EU_PELO = eu('Πελοπόννησος / Peloponnisos (PGI-GR-A1606, EU eAmbrosia register)')
EU_PIER = eu('Πιερία / Pieria (PGI-GR-A0869, EU eAmbrosia register)')
EU_PISA = eu('Πισάτις / Pisatis (PGI-GR-A0269, EU eAmbrosia register)')
EU_PAIG = eu('Πλαγιές Αιγιαλείας / Plagies Aigialeias (PGI-GR-A1563, EU eAmbrosia register)')
EU_PAIN = eu('Πλαγιές Αίνου / Plagies Ainou (PGI-GR-A1578, EU eAmbrosia register)')
EU_PAMP = eu('Πλαγιές Αμπέλου / Plagies Ampelou (PGI-GR-A0841, EU eAmbrosia register)')
EU_PKIT = eu('Πλαγιές Κιθαιρώνα / Plagies Kithairona (PGI-GR-A1603, EU eAmbrosia register)')
EU_PKNI = eu('Πλαγιές Κνημίδας / Plagies Knimidas (PGI-GR-A1553, EU eAmbrosia register)')
EU_PPAI = eu('Πλαγιές Πάικου / Plagies Paikou (PGI-GR-A1088, EU eAmbrosia register)')
EU_PPAR = eu('Πλαγιές Πάρνηθας / Plagies Parnithas (PGI-GR-A1327, EU eAmbrosia register)')
EU_PPEN = eu('Πλαγιές Πεντελικού / Plagies Pentelikou (PGI-GR-A0863, EU eAmbrosia register)')
EU_PVER = eu('Πλαγιές Βερτίσκου / Plagies Vertiskou (PGI-GR-A0266, EU eAmbrosia register)')
EU_PYLI = eu('Πυλία / Pylia (PGI-GR-A1033, EU eAmbrosia register)')
EU_RETH = eu('Ρέθυμνο / Rethymno (PGI-GR-A1060, EU eAmbrosia register)')


G91 = {
    'gr-martino': {
        'year': None,
        'history': (
            'Martino (Μαρτίνο) is a southeastern Fthiotida PGI at 150–300 m covering dry-to-sweet whites and reds plus dry-to-semi-sweet rosés (EU PGI-GR-A1531, EU-protected 2006).',
            [('2006', 'Protected as an EU PGI on 26 January 2006 (PGI-GR-A1531)')],
            [EU_MART],
        ),
        'search': ['PGI Martino', 'Martino Greece'],
    },
    'gr-messinia': {
        'year': None,
        'history': (
            'Messinia (Μεσσηνία) is a southwestern Peloponnese PGI for dry white and dry red wines from vineyards above 50 metres (EU PGI-GR-A1009, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-GR-A1009)')],
            [EU_MESS],
        ),
        'search': ['PGI Messinia', 'Messinia'],
    },
    'gr-metaxaton': {
        'year': None,
        'history': (
            'Metaxaton (Μεταξάτων) is a coastal Kefalonia island PGI in the Ionian Sea dedicated strictly to dry, semi-dry and semi-sweet red wine (EU PGI-GR-A1019, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-GR-A1019)')],
            [EU_META],
        ),
        'search': ['PGI Metaxaton', 'Metaxaton', 'Metaxata'],
    },
    'gr-meteora': {
        'year': None,
        'history': (
            'Meteora (Μετέωρα) is a Thessaly highland PGI at 150–800 m covering still white, rosé and red wines plus quality sparkling and quality aromatic sparkling wine (EU PGI-GR-A1530, EU-protected 2007).',
            [('2007', 'Protected as an EU PGI on 28 April 2007 (PGI-GR-A1530)')],
            [EU_METE],
        ),
        'search': ['PGI Meteora', 'Meteora'],
    },
    'gr-metsovo': {
        'year': None,
        'history': (
            'Metsovo (Μέτσοβο) is an alpine Epirus PGI above 500 metres in the Pindus range covering dry-to-sweet white wines and dry red wine (EU PGI-GR-A0942, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-GR-A0942)')],
            [EU_METS],
        ),
        'search': ['PGI Metsovo', 'Metsovo'],
    },
    'gr-nea-mesimvria': {
        'year': None,
        'history': (
            'Nea Mesimvria (Νέα Μεσημβρία) is a hillside Central Macedonia PGI northwest of Thessaloniki covering dry and semi-dry white and red wines (EU PGI-GR-A1574, EU-protected 2009).',
            [('2009', 'Protected as an EU PGI on 1 August 2009 (PGI-GR-A1574)')],
            [EU_NMES],
        ),
        'search': ['PGI Nea Mesimvria', 'Nea Mesimvria'],
    },
    'gr-opountia-lokridas': {
        'year': None,
        'history': (
            'Opountia Lokridas (Οπούντια Λοκρίδας) is a Central Greek PGI in Fthiotida around Atalanti covering dry-to-sweet whites and reds plus dry-to-semi-sweet rosés (EU PGI-GR-A1562, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-GR-A1562)')],
            [EU_OPOU],
        ),
        'search': ['PGI Opountia Lokridas', 'Opountia Lokridas', 'Opuntian Locris'],
    },
    'gr-pallini': {
        'year': None,
        'history': (
            'Pallini (Παλλήνη) is an Attica PGI east of Athens dedicated strictly to dry white wine (EU PGI-GR-A0265, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-GR-A0265)')],
            [EU_PALL],
        ),
        'search': ['PGI Pallini', 'Pallini'],
    },
    'gr-pangaio': {
        'year': None,
        'history': (
            'Pangaio (Παγγαίο) is an Eastern Macedonia hillside PGI in Kavala at 50–500 m covering dry and sweet whites plus dry and semi-dry reds and rosés (EU PGI-GR-A0865, EU-protected 2007).',
            [('2007', 'Protected as an EU PGI on 28 April 2007 (PGI-GR-A0865)')],
            [EU_PANG],
        ),
        'search': ['PGI Pangaio', 'Pangaio', 'Paggaio'],
    },
    'gr-parnassos': {
        'year': None,
        'history': (
            'Parnassos (Παρνασσός) is a Central Greek mountain-slope PGI at 350–550 m dedicated strictly to dry white, dry rosé and dry red wines (EU PGI-GR-A1026, EU-protected 2007).',
            [('2007', 'Protected as an EU PGI on 28 April 2007 (PGI-GR-A1026)')],
            [EU_PARN],
        ),
        'search': ['PGI Parnassos', 'Parnassos', 'Parnassus'],
    },
    'gr-pella': {
        'year': None,
        'history': (
            'Pella (Πέλλα) is a Central Macedonia PGI at 30–400 m covering dry and semi-dry white, red and rosé wines (EU PGI-GR-A0425, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-GR-A0425)')],
            [EU_PELL],
        ),
        'search': ['PGI Pella', 'Pella Greece'],
    },
    'gr-peloponnisos': {
        'year': None,
        'history': (
            'Peloponnisos (Πελοπόννησος, Peloponnese) is the broad southern Greek regional PGI covering dry-to-sweet still white, red and rosé wines plus semi-sparkling wine (EU PGI-GR-A1606, EU-protected 2009).',
            [('2009', 'Protected as an EU PGI on 1 August 2009 (PGI-GR-A1606)')],
            [EU_PELO],
        ),
        'search': ['PGI Peloponnisos', 'Peloponnisos', 'Peloponnese'],
    },
    'gr-pieria': {
        'year': None,
        'history': (
            'Pieria (Πιερία) is a Central Macedonia PGI on the Olympus and Pierian foothills covering dry-to-sweet still whites and reds, dry-to-semi-sweet rosés and liqueur wine (EU PGI-GR-A0869, EU-protected 2009).',
            [('2009', 'Protected as an EU PGI on 8 August 2009 (PGI-GR-A0869)')],
            [EU_PIER],
        ),
        'search': ['PGI Pieria', 'Pieria'],
    },
    'gr-pisatis': {
        'year': None,
        'history': (
            'Pisatis (Πισάτις) is a western Peloponnese PGI in Ilia dedicated strictly to dry white wine (EU PGI-GR-A0269, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-GR-A0269)')],
            [EU_PISA],
        ),
        'search': ['PGI Pisatis', 'Pisatis'],
    },
    'gr-plagies-aigialeias': {
        'year': None,
        'history': (
            'Plagies Aigialeias (Πλαγιές Αιγιαλείας, Slopes of Aigialeia) is a north-facing Achaia PGI above the Gulf of Corinth covering dry still white, red and rosé plus lightly sparkling whites (EU PGI-GR-A1563, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-GR-A1563)')],
            [EU_PAIG],
        ),
        'search': ['PGI Plagies Aigialeias', 'Plagies Aigialeias', 'Slopes of Aigialeia'],
    },
    'gr-plagies-ainou': {
        'year': None,
        'history': (
            'Plagies Ainou (Πλαγιές Αίνου, Slopes of Ainos) is a Mount Ainos limestone PGI on Kefalonia covering dry-to-sweet white, red and rosé wines (EU PGI-GR-A1578, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-GR-A1578)')],
            [EU_PAIN],
        ),
        'search': ['PGI Plagies Ainou', 'Plagies Ainou', 'Slopes of Ainos'],
    },
    'gr-plagies-ampelou': {
        'year': None,
        'history': (
            'Plagies Ampelou (Πλαγιές Αμπέλου, Slopes of Ampelos) is a Samos island PGI dedicated strictly to aromatic dry white wine from Moschato Aspro (EU PGI-GR-A0841, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-GR-A0841)')],
            [EU_PAMP],
        ),
        'search': ['PGI Plagies Ampelou', 'Plagies Ampelou', 'Slopes of Ampelos'],
    },
    'gr-plagies-kithairona': {
        'year': None,
        'history': (
            'Plagies Kithairona (Πλαγιές Κιθαιρώνα, Slopes of Kithaironas) is a western Attica PGI up to 340 m covering dry, semi-dry and semi-sweet whites and reds plus dry and semi-dry rosés (EU PGI-GR-A1603, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-GR-A1603)')],
            [EU_PKIT],
        ),
        'search': ['PGI Plagies Kithairona', 'Plagies Kithairona', 'Slopes of Kithaironas'],
    },
    'gr-plagies-knimidas': {
        'year': None,
        'history': (
            'Plagies Knimidas (Πλαγιές Κνημίδας, Slopes of Knimida) is a Fthiotida PGI on Mount Kallidromo covering dry-to-sweet whites and reds plus dry-to-semi-sweet rosés (EU PGI-GR-A1553, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-GR-A1553)')],
            [EU_PKNI],
        ),
        'search': ['PGI Plagies Knimidas', 'Plagies Knimidas', 'Slopes of Knimida'],
    },
    'gr-plagies-paikou': {
        'year': None,
        'history': (
            'Plagies Paikou (Πλαγιές Πάικου, Slopes of Paiko) is a Kilkis PGI in Central Macedonia covering dry-to-sweet whites and reds plus dry-to-semi-sweet rosés (EU PGI-GR-A1088, EU-protected 2009).',
            [('2009', 'Protected as an EU PGI on 1 August 2009 (PGI-GR-A1088)')],
            [EU_PPAI],
        ),
        'search': ['PGI Plagies Paikou', 'Plagies Paikou', 'Slopes of Paiko'],
    },
    'gr-plagies-parnithas': {
        'year': None,
        'history': (
            'Plagies Parnithas (Πλαγιές Πάρνηθας, Slopes of Parnitha) is an Attica–Boeotia border PGI at 280–540 m covering dry, semi-dry and semi-sweet whites and reds plus dry and semi-dry rosés (EU PGI-GR-A1327, EU-protected 2009).',
            [('2009', 'Protected as an EU PGI on 1 August 2009 (PGI-GR-A1327)')],
            [EU_PPAR],
        ),
        'search': ['PGI Plagies Parnithas', 'Plagies Parnithas', 'Slopes of Parnitha'],
    },
    'gr-plagies-pentelikou': {
        'year': None,
        'history': (
            'Plagies Pentelikou (Πλαγιές Πεντελικού, Slopes of Pentelikon) is a north-facing Attica PGI above 300 m dedicated strictly to dry white wine built on Chardonnay (EU PGI-GR-A0863, EU-protected 2009).',
            [('2009', 'Protected as an EU PGI on 1 August 2009 (PGI-GR-A0863)')],
            [EU_PPEN],
        ),
        'search': ['PGI Plagies Pentelikou', 'Plagies Pentelikou', 'Slopes of Pentelikon'],
    },
    'gr-plagies-vertiskou': {
        'year': None,
        'history': (
            'Plagies Vertiskou (Πλαγιές Βερτίσκου, Slopes of Vertiskos) is a highland Thessaloniki PGI above 500 m dedicated strictly to dry white, dry red and dry rosé wines (EU PGI-GR-A0266, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-GR-A0266)')],
            [EU_PVER],
        ),
        'search': ['PGI Plagies Vertiskou', 'Plagies Vertiskou', 'Slopes of Vertiskos'],
    },
    'gr-pylia': {
        'year': None,
        'history': (
            'Pylia (Πυλία) is a Messinia PGI in the southwestern Peloponnese dedicated strictly to dry white wine from Assyrtiko, Roditis and Chardonnay (EU PGI-GR-A1033, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-GR-A1033)')],
            [EU_PYLI],
        ),
        'search': ['PGI Pylia', 'Pylia'],
    },
    'gr-rethymno': {
        'year': None,
        'history': (
            'Rethymno (Ρέθυμνο) is a central Cretan PGI covering dry-to-sweet still white, red and rosé wines plus sun-dried grape wine and liqueur wine (EU PGI-GR-A1060, EU-protected 2011).',
            [('2011', 'Protected as an EU PGI on 20 December 2011 (PGI-GR-A1060)')],
            [EU_RETH],
        ),
        'search': ['PGI Rethymno', 'Rethymno', 'Rethymnon'],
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
    for rid, x in G91.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in G91.items():
        apply(rid, x)
    search_names()
    print(len(G91), 'regions')
