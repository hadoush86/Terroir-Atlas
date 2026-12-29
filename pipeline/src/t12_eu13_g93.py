"""Twelfth List — Group 93 (EU XIII: GR 8 completing Greece + HR 4 + HU 13 -> 1,835 curated).

Adds official EU eAmbrosia history, key_dates and search aliases for 25 European
PDO/PGI regions across Greece (8), Croatia (4) and Hungary (13). Safe to run again.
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


EU_THLK = eu('Θεσσαλονίκη / Thessaloniki (PGI-GR-A0126, EU eAmbrosia register)')
EU_THIV = eu('Θήβα / Thiva (PGI-GR-A1195, EU eAmbrosia register)')
EU_THRA = eu('Θράκη / Thraki (PGI-GR-A1611, EU eAmbrosia register)')
EU_TRIF = eu('Τριφυλία / Trifylia (PGI-GR-A0063, EU eAmbrosia register)')
EU_TYRN = eu('Τύρναβος / Tyrnavos (PGI-GR-A0122, EU eAmbrosia register)')
EU_VELV = eu('Βελβεντό / Velvento (PGI-GR-A1529, EU eAmbrosia register)')
EU_VERN = eu('Βερντέα Ζακύνθου / Verntea Zakynthou (PGI-GR-A1050, EU eAmbrosia register)')
EU_ZAKY = eu('Ζάκυνθος / Zakynthos (PGI-GR-A0945, EU eAmbrosia register)')
EU_BUJE = eu('Buje (PDO-HR-03445, EU eAmbrosia register)')
EU_LUMB = eu('Lumbarda (PDO-HR-02869, EU eAmbrosia register)')
EU_MMOM = eu('Muškat momjanski (PDO-HR-02109, EU eAmbrosia register)')
EU_PONI = eu('Ponikve (PDO-HR-02087, EU eAmbrosia register)')
EU_BALA = eu('Balaton (PGI-HU-A1507, EU eAmbrosia register)')
EU_BMEL = eu('Balatonmelléki (PGI-HU-A1508, EU eAmbrosia register)')
EU_CSOP = eu('Csopak (PDO-HU-02378, EU eAmbrosia register)')
EU_DTIS = eu('Duna-Tisza-közi (PGI-HU-A1342, EU eAmbrosia register)')
EU_DUNA = eu('Dunántúli (PGI-HU-A1351, EU eAmbrosia register)')
EU_ETYE = eu('Etyeki Pezsgő (PDO-HU-02772, EU eAmbrosia register)')
EU_FELS = eu('Felső-Magyarország (PGI-HU-A1329, EU eAmbrosia register)')
EU_FURE = eu('Füred (PDO-HU-03043, EU eAmbrosia register)')
EU_KOSZ = eu('Kőszeg (PDO-HU-02804, EU eAmbrosia register)')
EU_MONO = eu('Monor (PDO-HU-N1638, EU eAmbrosia register)')
EU_MURA = eu('Mura (PDO-HU-02817, EU eAmbrosia register)')
EU_NIVE = eu('Nivegy-völgy (PDO-HU-02816, EU eAmbrosia register)')
EU_SOLT = eu('Soltvadkerti (PDO-HU-02171, EU eAmbrosia register)')


G93 = {
    'gr-thessaloniki': {
        'year': None,
        'history': (
            'Thessaloniki (Θεσσαλονίκη) is a Central Macedonia PGI spanning coastal Epanomi (50 m) to Mount Vertiskos (800 m), dedicated strictly to dry white, dry red and dry rosé wines (EU PGI-GR-A0126, EU-protected 2007).',
            [('2007', 'Protected as an EU PGI on 28 April 2007 (PGI-GR-A0126)')],
            [EU_THLK],
        ),
        'search': ['PGI Thessaloniki', 'Thessaloniki'],
    },
    'gr-thiva': {
        'year': None,
        'history': (
            'Thiva (Θήβα, Thebes) is a Boeotia PGI in Central Greece reaching 700 m on Mount Helicon covering dry-to-sweet white and red wines (EU PGI-GR-A1195, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-GR-A1195)')],
            [EU_THIV],
        ),
        'search': ['PGI Thiva', 'Thiva', 'Thebes Greece'],
    },
    'gr-thraki': {
        'year': None,
        'history': (
            'Thraki (Θράκη, Thrace) is the northeastern Greek regional PGI covering dry-to-sweet still white, red and rosé wines plus liqueur wine (EU PGI-GR-A1611, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-GR-A1611)')],
            [EU_THRA],
        ),
        'search': ['PGI Thraki', 'Thraki', 'Thrace'],
    },
    'gr-trifylia': {
        'year': None,
        'history': (
            'Trifylia (Τριφυλία) is a coastal Messinia PGI in the southwestern Peloponnese covering dry, semi-dry and semi-sweet white, red and rosé wines (EU PGI-GR-A0063, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-GR-A0063)')],
            [EU_TRIF],
        ),
        'search': ['PGI Trifylia', 'Trifylia'],
    },
    'gr-tyrnavos': {
        'year': None,
        'history': (
            'Tyrnavos (Τύρναβος) is a Larissa PGI in Thessaly covering dry/semi-dry whites, dry-to-semi-sweet reds and rosés, and lightly sparkling rosé (EU PGI-GR-A0122, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-GR-A0122)')],
            [EU_TYRN],
        ),
        'search': ['PGI Tyrnavos', 'Tyrnavos'],
    },
    'gr-velvento': {
        'year': None,
        'history': (
            'Velvento (Βελβεντό) is a Kozani highland PGI in Western Macedonia dedicated strictly to dry white, dry red and dry rosé wines (EU PGI-GR-A1529, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-GR-A1529)')],
            [EU_VELV],
        ),
        'search': ['PGI Velvento', 'Velvento'],
    },
    'gr-verntea-zakynthou': {
        'year': None,
        'history': (
            'Verntea Zakynthou (Βερντέα Ζακύνθου, Verdea of Zakynthos) is a traditional Ionian island PGI dedicated strictly to a multi-grape dry white led by at least 50% Skiadopoulo (EU PGI-GR-A1050, EU-protected 2009).',
            [('2009', 'Protected as an EU PGI on 1 August 2009 (PGI-GR-A1050)')],
            [EU_VERN],
        ),
        'search': ['PGI Verntea Zakynthou', 'Verntea Zakynthou', 'Verdea Zakynthos'],
    },
    'gr-zakynthos': {
        'year': None,
        'history': (
            'Zakynthos (Ζάκυνθος) is an Ionian island PGI covering dry, semi-dry, semi-sweet and sweet white, red and rosé wines (EU PGI-GR-A0945, EU-protected 2011).',
            [('2011', 'Protected as an EU PGI on 19 December 2011 (PGI-GR-A0945)')],
            [EU_ZAKY],
        ),
        'search': ['PGI Zakynthos', 'Zakynthos', 'Zante'],
    },
    'hr-buje': {
        'year': None,
        'history': (
            'Buje is an Istrian wine designation in northwestern Croatia entered in the EU eAmbrosia register under PDO-HR-03445 (status: applied).',
            [],
            [EU_BUJE],
        ),
        'search': ['PDO Buje', 'Buje Croatia'],
    },
    'hr-lumbarda': {
        'year': None,
        'history': (
            'Lumbarda is a Korčula island wine designation in Dalmatia, Croatia, entered in the EU eAmbrosia register under PDO-HR-02869 (status: published).',
            [],
            [EU_LUMB],
        ),
        'search': ['PDO Lumbarda', 'Lumbarda'],
    },
    'hr-muskat-momjanski': {
        'year': None,
        'history': (
            'Muškat momjanski is an Istrian PDO around Momjan in northwestern Croatia protected in the EU eAmbrosia register (EU PDO-HR-02109, EU-protected 2021).',
            [('2021', 'Protected as an EU PDO on 2 August 2021 (PDO-HR-02109)')],
            [EU_MMOM],
        ),
        'search': ['PDO Muskat momjanski', 'Muskat momjanski', 'Moscato di Momiano'],
    },
    'hr-ponikve': {
        'year': None,
        'history': (
            'Ponikve is a Pelješac peninsula PDO in southern Dalmatia, Croatia, protected in the EU eAmbrosia register (EU PDO-HR-02087, EU-protected 2021).',
            [('2021', 'Protected as an EU PDO on 10 February 2021 (PDO-HR-02087)')],
            [EU_PONI],
        ),
        'search': ['PDO Ponikve', 'Ponikve'],
    },
    'hu-balaton': {
        'year': None,
        'history': (
            'Balaton is the umbrella Lake Balaton wine designation spanning Badacsony, Balatonboglár, Balaton-felvidék, Balatonfüred-Csopak, Nagy-Somló and Zala (EU PGI-HU-A1507, EU-protected 2006).',
            [('2006', 'Protected in the EU eAmbrosia register on 17 February 2006 (PGI-HU-A1507)')],
            [EU_BALA],
        ),
        'search': ['Balaton wine', 'Lake Balaton'],
    },
    'hu-balatonmelleki': {
        'year': None,
        'history': (
            'Balatonmelléki is a Hungarian regional tájbor PGI covering classed vineyards of Fejér, Somogy, Veszprém and Zala counties around Lake Balaton (EU PGI-HU-A1508, EU-protected 2007).',
            [('2007', 'Protected as an EU PGI on 28 April 2007 (PGI-HU-A1508)')],
            [EU_BMEL],
        ),
        'search': ['PGI Balatonmelleki', 'Balatonmelleki'],
    },
    'hu-csopak': {
        'year': None,
        'history': (
            'Csopak is a north-shore Lake Balaton PDO in Hungary protected in the EU eAmbrosia register (EU PDO-HU-02378, EU-protected 2020).',
            [('2020', 'Protected as an EU PDO on 20 July 2020 (PDO-HU-02378)')],
            [EU_CSOP],
        ),
        'search': ['PDO Csopak', 'Csopak'],
    },
    'hu-duna-tisza-kozi': {
        'year': None,
        'history': (
            'Duna-Tisza-közi is a Great Plain regional tájbor PGI between the Danube and Tisza rivers across Bács-Kiskun, Csongrád, Jász-Nagykun-Szolnok and Pest counties (EU PGI-HU-A1342, EU-protected 2006).',
            [('2006', 'Protected as an EU PGI on 26 January 2006 (PGI-HU-A1342)')],
            [EU_DTIS],
        ),
        'search': ['PGI Duna-Tisza-kozi', 'Duna-Tisza-kozi'],
    },
    'hu-dunantuli': {
        'year': None,
        'history': (
            'Dunántúli (Transdanubia) is a western Hungarian regional tájbor PGI spanning nine counties west of the Danube (EU PGI-HU-A1351, EU-protected 2007).',
            [('2007', 'Protected as an EU PGI on 28 April 2007 (PGI-HU-A1351)')],
            [EU_DUNA],
        ),
        'search': ['PGI Dunantuli', 'Dunantuli', 'Transdanubia'],
    },
    'hu-etyeki-pezsgo': {
        'year': None,
        'history': (
            'Etyeki Pezsgő is a sparkling-wine PDO west of Budapest in Hungary protected in the EU eAmbrosia register (EU PDO-HU-02772, EU-protected 2025).',
            [('2025', 'Protected as an EU PDO on 5 November 2025 (PDO-HU-02772)')],
            [EU_ETYE],
        ),
        'search': ['PDO Etyeki Pezsgo', 'Etyeki Pezsgo'],
    },
    'hu-felso-magyarorszag': {
        'year': None,
        'history': (
            'Felső-Magyarország (Upper Hungary) is a northern Hungarian regional PGI along the North Hungarian Mountains covering dry-to-sweet white, rosé, red and muscat wines (EU PGI-HU-A1329, EU-protected 2006).',
            [('2006', 'Protected as an EU PGI on 26 January 2006 (PGI-HU-A1329)')],
            [EU_FELS],
        ),
        'search': ['PGI Felso-Magyarorszag', 'Felso-Magyarorszag', 'Upper Hungary'],
    },
    'hu-fured': {
        'year': None,
        'history': (
            'Füred is a north-shore Lake Balaton PDO around Balatonfüred in Hungary protected in the EU eAmbrosia register (EU PDO-HU-03043, EU-protected 2025).',
            [('2025', 'Protected as an EU PDO on 11 November 2025 (PDO-HU-03043)')],
            [EU_FURE],
        ),
        'search': ['PDO Fured', 'Fured Hungary'],
    },
    'hu-koszeg': {
        'year': None,
        'history': (
            'Kőszeg is a western Hungarian foothill PDO near the Austrian border protected in the EU eAmbrosia register (EU PDO-HU-02804, EU-protected 2025).',
            [('2025', 'Protected as an EU PDO on 18 July 2025 (PDO-HU-02804)')],
            [EU_KOSZ],
        ),
        'search': ['PDO Koszeg', 'Koszeg'],
    },
    'hu-monor': {
        'year': None,
        'history': (
            'Monor is a central Hungarian PDO southeast of Budapest protected in the EU eAmbrosia register (EU PDO-HU-N1638, EU-protected 2018).',
            [('2018', 'Protected as an EU PDO on 17 February 2018 (PDO-HU-N1638)')],
            [EU_MONO],
        ),
        'search': ['PDO Monor', 'Monor'],
    },
    'hu-mura': {
        'year': None,
        'history': (
            'Mura is a southwestern Hungarian PDO in the Zala/Mura valley protected in the EU eAmbrosia register (EU PDO-HU-02817, EU-protected 2026).',
            [('2026', 'Protected as an EU PDO on 22 July 2026 (PDO-HU-02817)')],
            [EU_MURA],
        ),
        'search': ['PDO Mura', 'Mura Hungary'],
    },
    'hu-nivegy-volgy': {
        'year': None,
        'history': (
            'Nivegy-völgy is a Lake Balaton upland PDO in Hungary protected in the EU eAmbrosia register (EU PDO-HU-02816, EU-protected 2026).',
            [('2026', 'Protected as an EU PDO on 21 September 2026 (PDO-HU-02816)')],
            [EU_NIVE],
        ),
        'search': ['PDO Nivegy-volgy', 'Nivegy-volgy'],
    },
    'hu-soltvadkerti': {
        'year': None,
        'history': (
            'Soltvadkerti is a Kunság Great Plain PDO in Bács-Kiskun, Hungary, protected in the EU eAmbrosia register (EU PDO-HU-02171, EU-protected 2020).',
            [('2020', 'Protected as an EU PDO on 13 November 2020 (PDO-HU-02171)')],
            [EU_SOLT],
        ),
        'search': ['PDO Soltvadkerti', 'Soltvadkerti'],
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
    for rid, x in G93.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in G93.items():
        apply(rid, x)
    search_names()
    print(len(G93), 'regions')
