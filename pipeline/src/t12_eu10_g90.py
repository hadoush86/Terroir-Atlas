"""Twelfth List — Group 90 (EU X: GR 25 data/wines regions -> 1,760 curated).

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


EU_ISMA = eu('Ίσμαρος / Ismaros (PGI-GR-A0423, EU eAmbrosia register)')
EU_KARD = eu('Καρδίτσα / Karditsa (PGI-GR-A1592, EU eAmbrosia register)')
EU_KARY = eu('Κάρυστος / Karystos (PGI-GR-A1334, EU eAmbrosia register)')
EU_KAST = eu('Καστοριά / Kastoria (PGI-GR-A1013, EU eAmbrosia register)')
EU_KAVA = eu('Καβάλα / Kavala (PGI-GR-A0137, EU eAmbrosia register)')
EU_KERK = eu('Κέρκυρα / Kerkyra (PGI-GR-A0141, EU eAmbrosia register)')
EU_KISS = eu('Κίσσαμος / Kissamos (PGI-GR-A0422, EU eAmbrosia register)')
EU_KLIM = eu('Κλημέντι / Klimenti (PGI-GR-A0268, EU eAmbrosia register)')
EU_KATA = eu('Κοιλάδα Αταλάντης / Koilada Atalantis (PGI-GR-A1521, EU eAmbrosia register)')
EU_KORI = eu('Κόρινθος / Korinthos (PGI-GR-A1593, EU eAmbrosia register)')
EU_KOS  = eu('Κως / Kos (PGI-GR-A0981, EU eAmbrosia register)')
EU_KOZA = eu('Κοζάνη / Kozani (PGI-GR-A1386, EU eAmbrosia register)')
EU_KRAN = eu('Κρανιά / Krania (PGI-GR-A0424, EU eAmbrosia register)')
EU_KRNN = eu('Κραννώνα / Krannona (PGI-GR-A0142, EU eAmbrosia register)')
EU_KYKL = eu('Κυκλάδες / Kyklades (PGI-GR-A1343, EU eAmbrosia register)')
EU_LAKO = eu('Λακωνία / Lakonia (PGI-GR-A1528, EU eAmbrosia register)')
EU_LASI = eu('Λασίθι / Lasithi (PGI-GR-A0830, EU eAmbrosia register)')
EU_LEFK = eu('Λευκάδα / Lefkada (PGI-GR-A0866, EU eAmbrosia register)')
EU_LESV = eu('Λέσβος / Lesvos (PGI-GR-A0125, EU eAmbrosia register)')
EU_LETR = eu('Λετρίνοι / Letrinoi (PGI-GR-A0421, EU eAmbrosia register)')
EU_LILA = eu('Ληλάντιο Πεδίο / Lilantio Pedio (PGI-GR-A0131, EU eAmbrosia register)')
EU_MAGN = eu('Μαγνησία / Magnisia (PGI-GR-A0860, EU eAmbrosia register)')
EU_MAKE = eu('Μακεδονία / Makedonia (PGI-GR-A1616, EU eAmbrosia register)')
EU_MANT = eu('Μαντζαβινάτα / Mantzavinata (PGI-GR-A0998, EU eAmbrosia register)')
EU_MARK = eu('Μαρκόπουλο / Markopoulo (PGI-GR-A0943, EU eAmbrosia register)')


G90 = {
    'gr-ismaros': {
        'year': None,
        'history': (
            'Ismaros (Ίσμαρος) is a coastal Thracian PGI in Rhodope covering dry, semi-dry and semi-sweet white, red and rosé wines (EU PGI-GR-A0423, EU-protected 2009).',
            [('2009', 'Protected as an EU PGI on 1 August 2009 (PGI-GR-A0423)')],
            [EU_ISMA],
        ),
        'search': ['PGI Ismaros', 'Ismaros'],
    },
    'gr-karditsa': {
        'year': None,
        'history': (
            'Karditsa (Καρδίτσα) is a western Thessaly PGI covering dry, semi-dry and semi-sweet white, red and rosé wines (EU PGI-GR-A1592, EU-protected 2009).',
            [('2009', 'Protected as an EU PGI on 8 August 2009 (PGI-GR-A1592)')],
            [EU_KARD],
        ),
        'search': ['PGI Karditsa', 'Karditsa'],
    },
    'gr-karystos': {
        'year': None,
        'history': (
            'Karystos (Κάρυστος) is a southern Evia PGI covering dry-to-sweet whites and reds, dry-to-semi-sweet rosés and sun-dried grape wine (EU PGI-GR-A1334, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-GR-A1334)')],
            [EU_KARY],
        ),
        'search': ['PGI Karystos', 'Karystos'],
    },
    'gr-kastoria': {
        'year': None,
        'history': (
            'Kastoria (Καστοριά) is a highland Western Macedonia PGI covering dry white, dry red and unfortified sweet white and red wines from sun- or shade-dried grapes (EU PGI-GR-A1013, EU-protected 2007).',
            [('2007', 'Protected as an EU PGI on 28 April 2007 (PGI-GR-A1013)')],
            [EU_KAST],
        ),
        'search': ['PGI Kastoria', 'Kastoria'],
    },
    'gr-kavala': {
        'year': None,
        'history': (
            'Kavala (Καβάλα) is a coastal Eastern Macedonia PGI covering dry-to-sweet white, red and rosé wines (EU PGI-GR-A0137, EU-protected 2011).',
            [('2011', 'Protected as an EU PGI on 29 November 2011 (PGI-GR-A0137)')],
            [EU_KAVA],
        ),
        'search': ['PGI Kavala', 'Kavala'],
    },
    'gr-kerkyra': {
        'year': None,
        'history': (
            'Kerkyra (Κέρκυρα, Corfu) is an Ionian island PGI dedicated strictly to dry white wine made from local Petrokoritho Lefko and Kakotrygis (EU PGI-GR-A0141, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-GR-A0141)')],
            [EU_KERK],
        ),
        'search': ['PGI Kerkyra', 'Kerkyra', 'Corfu'],
    },
    'gr-kissamos': {
        'year': None,
        'history': (
            'Kissamos (Κίσσαμος) is a northwestern Cretan PGI covering dry white, dry red and dry rosé wines (EU PGI-GR-A0422, EU-protected 2009).',
            [('2009', 'Protected as an EU PGI on 1 August 2009 (PGI-GR-A0422)')],
            [EU_KISS],
        ),
        'search': ['PGI Kissamos', 'Kissamos'],
    },
    'gr-klimenti': {
        'year': None,
        'history': (
            'Klimenti (Κλημέντι) is a highland Corinthia PGI in the northern Peloponnese covering dry white, dry red and dry rosé wines (EU PGI-GR-A0268, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-GR-A0268)')],
            [EU_KLIM],
        ),
        'search': ['PGI Klimenti', 'Klimenti'],
    },
    'gr-koilada-atalantis': {
        'year': None,
        'history': (
            'Koilada Atalantis (Κοιλάδα Αταλάντης, Atalanti Valley) is a Central Greek PGI in Fthiotida covering dry-to-sweet whites and reds plus dry-to-semi-sweet rosés (EU PGI-GR-A1521, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-GR-A1521)')],
            [EU_KATA],
        ),
        'search': ['PGI Koilada Atalantis', 'Koilada Atalantis', 'Atalanti Valley'],
    },
    'gr-korinthos': {
        'year': None,
        'history': (
            'Korinthos (Κόρινθος, Corinth) is a northeastern Peloponnese PGI strictly for dry white, dry red and dry rosé wines (EU PGI-GR-A1593, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-GR-A1593)')],
            [EU_KORI],
        ),
        'search': ['PGI Korinthos', 'Korinthos', 'Corinth'],
    },
    'gr-kos': {
        'year': None,
        'history': (
            'Kos (Κως) is a Dodecanese island PGI in the southeastern Aegean covering dry, semi-dry and semi-sweet white, red and rosé wines (EU PGI-GR-A0981, EU-protected 2009).',
            [('2009', 'Protected as an EU PGI on 1 August 2009 (PGI-GR-A0981)')],
            [EU_KOS],
        ),
        'search': ['PGI Kos', 'Kos Greece'],
    },
    'gr-kozani': {
        'year': None,
        'history': (
            'Kozani (Κοζάνη) is a highland Western Macedonia PGI covering dry, semi-dry and semi-sweet white, red and rosé wines (EU PGI-GR-A1386, EU-protected 2009).',
            [('2009', 'Protected as an EU PGI on 8 August 2009 (PGI-GR-A1386)')],
            [EU_KOZA],
        ),
        'search': ['PGI Kozani', 'Kozani'],
    },
    'gr-krania': {
        'year': None,
        'history': (
            'Krania (Κρανιά) is a Mount Olympus foothill PGI in Thessaly covering dry white and dry red wines (EU PGI-GR-A0424, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-GR-A0424)')],
            [EU_KRAN],
        ),
        'search': ['PGI Krania', 'Krania'],
    },
    'gr-krannona': {
        'year': None,
        'history': (
            'Krannona (Κραννώνα) is a Thessaly PGI near Larisa covering dry white and dry red wines (EU PGI-GR-A0142, EU-protected 2007).',
            [('2007', 'Protected as an EU PGI on 28 April 2007 (PGI-GR-A0142)')],
            [EU_KRNN],
        ),
        'search': ['PGI Krannona', 'Krannona'],
    },
    'gr-kyklades': {
        'year': None,
        'history': (
            'Kyklades (Κυκλάδες, Cyclades) is an Aegean archipelago PGI covering dry-to-sweet still wines, white and red liqueur wines and sun-dried grape wine (EU PGI-GR-A1343, EU-protected 2009).',
            [('2009', 'Protected as an EU PGI on 8 August 2009 (PGI-GR-A1343)')],
            [EU_KYKL],
        ),
        'search': ['PGI Kyklades', 'Kyklades', 'Cyclades'],
    },
    'gr-lakonia': {
        'year': None,
        'history': (
            'Lakonia (Λακωνία, Laconia) is a southeastern Peloponnese PGI covering dry-to-sweet whites and reds plus dry-to-semi-sweet rosés (EU PGI-GR-A1528, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-GR-A1528)')],
            [EU_LAKO],
        ),
        'search': ['PGI Lakonia', 'Lakonia', 'Laconia'],
    },
    'gr-lasithi': {
        'year': None,
        'history': (
            'Lasithi (Λασίθι) is an eastern Cretan PGI covering dry, semi-dry and semi-sweet white, red and rosé wines (EU PGI-GR-A0830, EU-protected 2009).',
            [('2009', 'Protected as an EU PGI on 8 August 2009 (PGI-GR-A0830)')],
            [EU_LASI],
        ),
        'search': ['PGI Lasithi', 'Lasithi', 'Lassithi'],
    },
    'gr-lefkada': {
        'year': None,
        'history': (
            'Lefkada (Λευκάδα) is an Ionian island PGI covering dry white plus dry, semi-dry and semi-sweet red and rosé wines from Vardea, Vertzami and Merlot (EU PGI-GR-A0866, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-GR-A0866)')],
            [EU_LEFK],
        ),
        'search': ['PGI Lefkada', 'Lefkada', 'Lefkas'],
    },
    'gr-lesvos': {
        'year': None,
        'history': (
            'Lesvos (Λέσβος, Lesbos) is a North Aegean island PGI covering dry-to-sweet rosé, white and red wines (EU PGI-GR-A0125, EU-protected 2011).',
            [('2011', 'Protected as an EU PGI on 25 November 2011 (PGI-GR-A0125)')],
            [EU_LESV],
        ),
        'search': ['PGI Lesvos', 'Lesvos', 'Lesbos'],
    },
    'gr-letrinoi': {
        'year': None,
        'history': (
            'Letrinoi (Λετρίνοι) is a western Peloponnese PGI around Pyrgos dedicated strictly to dry red wine (EU PGI-GR-A0421, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-GR-A0421)')],
            [EU_LETR],
        ),
        'search': ['PGI Letrinoi', 'Letrinoi', 'Letrini'],
    },
    'gr-lilantio-pedio': {
        'year': None,
        'history': (
            'Lilantio Pedio (Ληλάντιο Πεδίο, Lilantio Plain) is a central Evia PGI covering dry-to-sweet white, red and rosé wines (EU PGI-GR-A0131, EU-protected 2009).',
            [('2009', 'Protected as an EU PGI on 1 August 2009 (PGI-GR-A0131)')],
            [EU_LILA],
        ),
        'search': ['PGI Lilantio Pedio', 'Lilantio Pedio', 'Lilantio Plain'],
    },
    'gr-magnisia': {
        'year': None,
        'history': (
            'Magnisia (Μαγνησία, Magnesia) is a coastal eastern Thessaly PGI around Volos covering dry, semi-dry and semi-sweet white, red and rosé wines (EU PGI-GR-A0860, EU-protected 2009).',
            [('2009', 'Protected as an EU PGI on 8 August 2009 (PGI-GR-A0860)')],
            [EU_MAGN],
        ),
        'search': ['PGI Magnisia', 'Magnisia', 'Magnesia'],
    },
    'gr-makedonia': {
        'year': None,
        'history': (
            'Makedonia (Μακεδονία, Macedonia) is the broad northern Greek regional PGI covering dry-to-sweet still wines plus liqueur, semi-sparkling and sun-dried grape wines (EU PGI-GR-A1616, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-GR-A1616)')],
            [EU_MAKE],
        ),
        'search': ['PGI Makedonia', 'Makedonia', 'Macedonia Greece'],
    },
    'gr-mantzavinata': {
        'year': None,
        'history': (
            'Mantzavinata (Μαντζαβινάτα) is a Kefalonia island PGI in the Ionian Sea covering dry, semi-dry and semi-sweet white, rosé and red wines (EU PGI-GR-A0998, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-GR-A0998)')],
            [EU_MANT],
        ),
        'search': ['PGI Mantzavinata', 'Mantzavinata'],
    },
    'gr-markopoulo': {
        'year': None,
        'history': (
            'Markopoulo (Μαρκόπουλο) is an eastern Attica Mesogeia PGI dedicated strictly to dry white wine (EU PGI-GR-A0943, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-GR-A0943)')],
            [EU_MARK],
        ),
        'search': ['PGI Markopoulo', 'Markopoulo'],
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
    for rid, x in G90.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in G90.items():
        apply(rid, x)
    search_names()
    print(len(G90), 'regions')
