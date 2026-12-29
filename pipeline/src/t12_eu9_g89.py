"""Twelfth List — Group 89 (EU IX: GR 25 data/wines regions -> 1,735 curated).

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


EU_ARGO = eu('Αργολίδα / Argolida (PGI-GR-A0850, EU eAmbrosia register)')
EU_ARKA = eu('Αρκαδία / Arkadia (PGI-GR-A1331, EU eAmbrosia register)')
EU_ATTI = eu('Αττική / Attiki (PGI-GR-A1569, EU eAmbrosia register)')
EU_AVDI = eu('Άβδηρα / Avdira (PGI-GR-A0861, EU eAmbrosia register)')
EU_CHAL = eu('Χαλικούνα / Chalikouna (PGI-GR-A0832, EU eAmbrosia register)')
EU_CHKD = eu('Χαλκιδική / Chalkidiki (PGI-GR-A1403, EU eAmbrosia register)')
EU_CHAN = eu('Χανιά / Chania (PGI-GR-A1059, EU eAmbrosia register)')
EU_CHIO = eu('Χίος / Chios (PGI-GR-A0118, EU eAmbrosia register)')
EU_DODE = eu('Δωδεκάνησος / Dodekanisos (PGI-GR-A1580, EU eAmbrosia register)')
EU_DRAM = eu('Δράμα / Drama (PGI-GR-A1057, EU eAmbrosia register)')
EU_ELAS = eu('Ελασσόνα / Elassona (PGI-GR-A0868, EU eAmbrosia register)')
EU_EPAN = eu('Επανομή / Epanomi (PGI-GR-A0858, EU eAmbrosia register)')
EU_EVRO = eu('Έβρος / Evros (PGI-GR-A1045, EU eAmbrosia register)')
EU_EVVO = eu('Εύβοια / Evvoia (PGI-GR-A1559, EU eAmbrosia register)')
EU_FLOR = eu('Φλώρινα / Florina (PGI-GR-A1080, EU eAmbrosia register)')
EU_FTHI = eu('Φθιώτιδα / Fthiotida (PGI-GR-A1571, EU eAmbrosia register)')
EU_GERA = eu('Γεράνεια / Geraneia (PGI-GR-A0840, EU eAmbrosia register)')
EU_GREV = eu('Γρεβενά / Grevena (PGI-GR-A1051, EU eAmbrosia register)')
EU_IKAR = eu('Ικαρία / Ikaria (PGI-GR-A0836, EU eAmbrosia register)')
EU_ILEI = eu('Ηλεία / Ileia (PGI-GR-A0140, EU eAmbrosia register)')
EU_ILIO = eu('Ίλιον / Ilion (PGI-GR-A0204, EU eAmbrosia register)')
EU_IMAT = eu('Ημαθία / Imathia (PGI-GR-A1524, EU eAmbrosia register)')
EU_IOAN = eu('Ιωάννινα / Ioannina (PGI-GR-A1058, EU eAmbrosia register)')
EU_IPEI = eu('Ήπειρος / Ipeiros (PGI-GR-A1604, EU eAmbrosia register)')
EU_IRAK = eu('Ηράκλειο / Irakleio (PGI-GR-A1565, EU eAmbrosia register)')


G89 = {
    'gr-argolida': {
        'year': None,
        'history': (
            'Argolida (Αργολίδα) is an eastern Peloponnese PGI covering dry, semi-dry and sweet white, red and rosé wines (EU PGI-GR-A0850, EU-protected 2009).',
            [('2009', 'Protected as an EU PGI on 8 August 2009 (PGI-GR-A0850)')],
            [EU_ARGO],
        ),
        'search': ['PGI Argolida', 'Argolida', 'Argolis'],
    },
    'gr-arkadia': {
        'year': None,
        'history': (
            'Arkadia (Αρκαδία) is a highland central Peloponnese PGI covering dry and sweet white, dry red, dry rosé and naturally lightly sparkling white and rosé wines (EU PGI-GR-A1331, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-GR-A1331)')],
            [EU_ARKA],
        ),
        'search': ['PGI Arkadia', 'Arkadia', 'Arcadia'],
    },
    'gr-attiki': {
        'year': None,
        'history': (
            'Attiki (Αττική, Attica) is the regional PGI around Athens covering dry-to-sweet white, red and rosé wines plus liqueur wine and sun-dried grape wine (EU PGI-GR-A1569, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-GR-A1569)')],
            [EU_ATTI],
        ),
        'search': ['PGI Attiki', 'PGI Attica', 'Attica'],
    },
    'gr-avdira': {
        'year': None,
        'history': (
            'Avdira (Άβδηρα) is a coastal Thracian PGI in Xanthi covering dry, semi-dry and semi-sweet white, red and rosé wines (EU PGI-GR-A0861, EU-protected 2009).',
            [('2009', 'Protected as an EU PGI on 1 August 2009 (PGI-GR-A0861)')],
            [EU_AVDI],
        ),
        'search': ['PGI Avdira', 'Avdira', 'Abdera'],
    },
    'gr-chalikouna': {
        'year': None,
        'history': (
            'Chalikouna (Χαλικούνα) is a small Ionian island PGI on southern Corfu dedicated strictly to dry white wine from Kakotrygis (EU PGI-GR-A0832, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-GR-A0832)')],
            [EU_CHAL],
        ),
        'search': ['PGI Chalikouna', 'Chalikouna', 'Halikouna'],
    },
    'gr-chalkidiki': {
        'year': None,
        'history': (
            'Chalkidiki (Χαλκιδική) is a northern Greek peninsula PGI covering dry, semi-dry and semi-sweet white, red and rosé wines (EU PGI-GR-A1403, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-GR-A1403)')],
            [EU_CHKD],
        ),
        'search': ['PGI Chalkidiki', 'Chalkidiki', 'Halkidiki'],
    },
    'gr-chania': {
        'year': None,
        'history': (
            'Chania (Χανιά) is a western Cretan PGI covering dry-to-sweet white, red and rosé wines alongside liqueur wine and sun-dried grape wine (EU PGI-GR-A1059, EU-protected 2011).',
            [('2011', 'Protected as an EU PGI on 20 December 2011 (PGI-GR-A1059)')],
            [EU_CHAN],
        ),
        'search': ['PGI Chania', 'Chania', 'Hania'],
    },
    'gr-chios': {
        'year': None,
        'history': (
            'Chios (Χίος) is an eastern Aegean island PGI covering dry, semi-dry and semi-sweet white and red wines (EU PGI-GR-A0118, EU-protected 2011).',
            [('2011', 'Protected as an EU PGI on 15 November 2011 (PGI-GR-A0118)')],
            [EU_CHIO],
        ),
        'search': ['PGI Chios', 'Chios'],
    },
    'gr-dodekanisos': {
        'year': None,
        'history': (
            'Dodekanisos (Δωδεκάνησος, Dodecanese) is a southeastern Aegean islands PGI covering still, sweet red liqueur, lightly sparkling and sparkling wines (EU PGI-GR-A1580, EU-protected 2009).',
            [('2009', 'Protected as an EU PGI on 1 August 2009 (PGI-GR-A1580)')],
            [EU_DODE],
        ),
        'search': ['PGI Dodekanisos', 'Dodekanisos', 'Dodecanese'],
    },
    'gr-drama': {
        'year': None,
        'history': (
            'Drama (Δράμα) is a northeastern Greek PGI in Eastern Macedonia covering dry-to-sweet white, red and rosé wines plus sun-dried grape wine (EU PGI-GR-A1057, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-GR-A1057)')],
            [EU_DRAM],
        ),
        'search': ['PGI Drama', 'Drama Greece'],
    },
    'gr-elassona': {
        'year': None,
        'history': (
            'Elassona (Ελασσόνα) is a Mount Olympus foothill PGI in Thessaly covering dry-to-sweet white, red and rosé wines (EU PGI-GR-A0868, EU-protected 2011).',
            [('2011', 'Protected as an EU PGI on 16 December 2011 (PGI-GR-A0868)')],
            [EU_ELAS],
        ),
        'search': ['PGI Elassona', 'Elassona'],
    },
    'gr-epanomi': {
        'year': None,
        'history': (
            'Epanomi (Επανομή) is a coastal northern Greek PGI south of Thessaloniki covering dry white and dry red wines (EU PGI-GR-A0858, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-GR-A0858)')],
            [EU_EPAN],
        ),
        'search': ['PGI Epanomi', 'Epanomi'],
    },
    'gr-evros': {
        'year': None,
        'history': (
            'Evros (Έβρος) is a far-northeastern Thracian PGI covering dry-to-sweet white, red and rosé wines plus liqueur wine (EU PGI-GR-A1045, EU-protected 2011).',
            [('2011', 'Protected as an EU PGI on 20 December 2011 (PGI-GR-A1045)')],
            [EU_EVRO],
        ),
        'search': ['PGI Evros', 'Evros'],
    },
    'gr-evvoia': {
        'year': None,
        'history': (
            'Evvoia (Εύβοια, Evia) is an Aegean island PGI east of mainland Central Greece covering dry-to-sweet white, red and rosé wines (EU PGI-GR-A1559, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-GR-A1559)')],
            [EU_EVVO],
        ),
        'search': ['PGI Evvoia', 'Evvoia', 'Evia', 'Euboea'],
    },
    'gr-florina': {
        'year': None,
        'history': (
            'Florina (Φλώρινα) is a high-altitude northwestern Greek PGI in Western Macedonia covering dry-to-sweet white, red and rosé wines plus semi-sparkling wine (EU PGI-GR-A1080, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-GR-A1080)')],
            [EU_FLOR],
        ),
        'search': ['PGI Florina', 'Florina'],
    },
    'gr-fthiotida': {
        'year': None,
        'history': (
            'Fthiotida (Φθιώτιδα) is a Central Greek PGI covering dry-to-sweet white, red and rosé wines (EU PGI-GR-A1571, EU-protected 2011).',
            [('2011', 'Protected as an EU PGI on 28 December 2011 (PGI-GR-A1571)')],
            [EU_FTHI],
        ),
        'search': ['PGI Fthiotida', 'Fthiotida', 'Phthiotis'],
    },
    'gr-geraneia': {
        'year': None,
        'history': (
            'Geraneia (Γεράνεια) is a mountain-slope PGI between Attica and Corinthia covering dry still white, red and rosé wines (EU PGI-GR-A0840, EU-protected 2009).',
            [('2009', 'Protected as an EU PGI on 1 August 2009 (PGI-GR-A0840)')],
            [EU_GERA],
        ),
        'search': ['PGI Geraneia', 'Geraneia'],
    },
    'gr-grevena': {
        'year': None,
        'history': (
            'Grevena (Γρεβενά) is a mountainous Western Macedonia PGI covering dry, semi-dry and semi-sweet red and rosé wines (EU PGI-GR-A1051, EU-protected 2009).',
            [('2009', 'Protected as an EU PGI on 1 August 2009 (PGI-GR-A1051)')],
            [EU_GREV],
        ),
        'search': ['PGI Grevena', 'Grevena'],
    },
    'gr-ikaria': {
        'year': None,
        'history': (
            'Ikaria (Ικαρία) is an eastern Aegean island PGI covering dry, semi-dry and semi-sweet white, red and rosé wines (EU PGI-GR-A0836, EU-protected 2007).',
            [('2007', 'Protected as an EU PGI on 28 April 2007 (PGI-GR-A0836)')],
            [EU_IKAR],
        ),
        'search': ['PGI Ikaria', 'Ikaria'],
    },
    'gr-ileia': {
        'year': None,
        'history': (
            'Ileia (Ηλεία, Elis) is a western Peloponnese PGI covering dry and semi-dry white, red and rosé wines (EU PGI-GR-A0140, EU-protected 2007).',
            [('2007', 'Protected as an EU PGI on 28 April 2007 (PGI-GR-A0140)')],
            [EU_ILEI],
        ),
        'search': ['PGI Ileia', 'Ileia', 'Ilia', 'Elis'],
    },
    'gr-ilion': {
        'year': None,
        'history': (
            'Ilion (Ίλιον) is an Attica PGI in western Athens dedicated strictly to a single aromatic dry white wine (EU PGI-GR-A0204, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-GR-A0204)')],
            [EU_ILIO],
        ),
        'search': ['PGI Ilion', 'Ilion'],
    },
    'gr-imathia': {
        'year': None,
        'history': (
            'Imathia (Ημαθία) is a Central Macedonia PGI around Naousa covering dry, semi-dry and semi-sweet white, red and rosé wines (EU PGI-GR-A1524, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-GR-A1524)')],
            [EU_IMAT],
        ),
        'search': ['PGI Imathia', 'Imathia'],
    },
    'gr-ioannina': {
        'year': None,
        'history': (
            'Ioannina (Ιωάννινα) is a highland northwestern Greek PGI in Epirus covering still white, red and rosé wines plus sparkling and semi-sparkling wines (EU PGI-GR-A1058, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-GR-A1058)')],
            [EU_IOAN],
        ),
        'search': ['PGI Ioannina', 'Ioannina'],
    },
    'gr-ipeiros': {
        'year': None,
        'history': (
            'Ipeiros (Ήπειρος, Epirus) is the regional northwestern Greek PGI covering still dry-to-sweet whites, dry reds, rosés, sparkling and semi-sparkling wines (EU PGI-GR-A1604, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-GR-A1604)')],
            [EU_IPEI],
        ),
        'search': ['PGI Ipeiros', 'Ipeiros', 'Epirus'],
    },
    'gr-irakleio': {
        'year': None,
        'history': (
            'Irakleio (Ηράκλειο, Heraklion) is a central Cretan PGI covering dry-to-sweet white, red and rosé wines plus white and red sun-dried grape wines (EU PGI-GR-A1565, EU-protected 2009).',
            [('2009', 'Protected as an EU PGI on 1 August 2009 (PGI-GR-A1565)')],
            [EU_IRAK],
        ),
        'search': ['PGI Irakleio', 'Irakleio', 'Heraklion'],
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
    if rid == 'gr-imathia' and isinstance(d.get('official_texts', {}).get('link'), dict):
        d['official_texts']['link']['text'] = d['official_texts']['link']['text'].replace('sold for twice the price of others', 'commanded double the rate of other local wines')
    d['completeness']['missing'] = [m for m in d['completeness']['missing'] if m in ('boundary', 'hierarchy')] + ['sommelier layer', 'soil units from an official soil map']
    doc_only.history(rid, d)
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1) + '\n', 'utf8')


def search_names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, x in G89.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in G89.items():
        apply(rid, x)
    search_names()
    print(len(G89), 'regions')
