"""Twelfth List — Group 92 (EU XII: GR 25 data/wines regions -> 1,810 curated).

Adds official EU eAmbrosia history, key_dates and search aliases for 25 Greek
PGI regions (15 Retsina PGIs + 10 regional/local PGIs). Safe to run again.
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


EU_RATT = eu('Ρετσίνα Αττικής / Retsina Attikis (PGI-GR-A1428, EU eAmbrosia register)')
EU_RCHA = eu('Ρετσίνα Χαλκίδας (Ευβοίας) / Retsina Chalkidas (Evvoias) (PGI-GR-A1420, EU eAmbrosia register)')
EU_REVV = eu('Ρετσίνα Εύβοιας / Retsina Evvoias (PGI-GR-A1476, EU eAmbrosia register)')
EU_RGIA = eu('Ρετσίνα Γιάλτρων / Retsina Gialtron (PGI-GR-A1052, EU eAmbrosia register)')
EU_RKAR = eu('Ρετσίνα Καρύστου / Retsina Karystou (PGI-GR-A1020, EU eAmbrosia register)')
EU_RKOR = eu('Ρετσίνα Κορωπίου / Retsina Koropiou (PGI-GR-A1595, EU eAmbrosia register)')
EU_RMAR = eu('Ρετσίνα Μαρκόπουλου (Αττικής) / Retsina Markopoulou (Attikis) (PGI-GR-A1226, EU eAmbrosia register)')
EU_RMEG = eu('Ρετσίνα Μεγάρων / Retsina Megaron (PGI-GR-A1596, EU eAmbrosia register)')
EU_RMES = eu('Ρετσίνα Μεσογείων (Αττικής) / Retsina Mesogeion (Attikis) (PGI-GR-A1091, EU eAmbrosia register)')
EU_RPAI = eu('Ρετσίνα Παιανίας / Retsina Paianias (PGI-GR-A1597, EU eAmbrosia register)')
EU_RPAL = eu('Ρετσίνα Παλλήνης / Retsina Pallinis (PGI-GR-A1600, EU eAmbrosia register)')
EU_RPIK = eu('Ρετσίνα Πικερμίου / Retsina Pikermiou (PGI-GR-A1599, EU eAmbrosia register)')
EU_RSPA = eu('Ρετσίνα Σπάτων / Retsina Spaton (PGI-GR-A1594, EU eAmbrosia register)')
EU_RTHI = eu('Ρετσίνα Θηβών (Βοιωτίας) / Retsina Thivon (Voiotias) (PGI-GR-A1004, EU eAmbrosia register)')
EU_RVOI = eu('Ρετσίνα Βοιωτίας / Retsina Voiotias (PGI-GR-A1572, EU eAmbrosia register)')
EU_RITS = eu('Ριτσώνα / Ritsona (PGI-GR-A1527, EU eAmbrosia register)')
EU_SERR = eu('Σέρρες / Serres (PGI-GR-A1090, EU eAmbrosia register)')
EU_SIAT = eu('Σιάτιστα / Siatista (PGI-GR-A1326, EU eAmbrosia register)')
EU_SITH = eu('Σιθωνία / Sithonia (PGI-GR-A0989, EU eAmbrosia register)')
EU_SPAT = eu('Σπάτα / Spata (PGI-GR-A0831, EU eAmbrosia register)')
EU_STER = eu('Στερεά Ελλάδα / Sterea Ellada (PGI-GR-A1609, EU eAmbrosia register)')
EU_TEGE = eu('Τεγέα / Tegea (PGI-GR-A0123, EU eAmbrosia register)')
EU_THAP = eu('Θαψανά / Thapsana (PGI-GR-A1039, EU eAmbrosia register)')
EU_THAS = eu('Θάσος / Thasos (PGI-GR-A0121, EU eAmbrosia register)')
EU_THES = eu('Θεσσαλία / Thessalia (PGI-GR-A1601, EU eAmbrosia register)')


G92 = {
    'gr-retsina-attikis': {
        'year': None,
        'history': (
            'Retsina Attikis (Ρετσίνα Αττικής) is the regional Attica PGI for dry white and dry rosé Retsina fermented with Aleppo pine resin (EU PGI-GR-A1428, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-GR-A1428)')],
            [EU_RATT],
        ),
        'search': ['PGI Retsina Attikis', 'Retsina Attikis', 'Retsina of Attica'],
    },
    'gr-retsina-chalkidas-evvoias': {
        'year': None,
        'history': (
            'Retsina Chalkidas (Ρετσίνα Χαλκίδας Ευβοίας) is an Evia PGI around Halkida for dry white and dry rosé Retsina fermented with Aleppo pine resin (EU PGI-GR-A1420, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-GR-A1420)')],
            [EU_RCHA],
        ),
        'search': ['PGI Retsina Chalkidas', 'Retsina Chalkidas', 'Retsina of Halkida'],
    },
    'gr-retsina-evvoias': {
        'year': None,
        'history': (
            'Retsina Evvoias (Ρετσίνα Εύβοιας) is the island-wide Evia PGI for dry white and dry rosé Retsina fermented with Aleppo pine resin (EU PGI-GR-A1476, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-GR-A1476)')],
            [EU_REVV],
        ),
        'search': ['PGI Retsina Evvoias', 'Retsina Evvoias', 'Retsina of Evia'],
    },
    'gr-retsina-gialtron': {
        'year': None,
        'history': (
            'Retsina Gialtron (Ρετσίνα Γιάλτρων) is a northern Evia PGI for dry white and dry rosé Retsina fermented with Aleppo pine resin (EU PGI-GR-A1052, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-GR-A1052)')],
            [EU_RGIA],
        ),
        'search': ['PGI Retsina Gialtron', 'Retsina Gialtron', 'Retsina of Gialtra'],
    },
    'gr-retsina-karystou': {
        'year': None,
        'history': (
            'Retsina Karystou (Ρετσίνα Καρύστου) is a southern Evia PGI in Karystia for dry white and dry rosé Retsina fermented with Aleppo pine resin (EU PGI-GR-A1020, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-GR-A1020)')],
            [EU_RKAR],
        ),
        'search': ['PGI Retsina Karystou', 'Retsina Karystou', 'Retsina of Karystos'],
    },
    'gr-retsina-koropiou': {
        'year': None,
        'history': (
            'Retsina Koropiou (Ρετσίνα Κορωπίου) is an eastern Attica Mesogeia PGI for dry white and dry rosé Retsina fermented with Aleppo pine resin (EU PGI-GR-A1595, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-GR-A1595)')],
            [EU_RKOR],
        ),
        'search': ['PGI Retsina Koropiou', 'Retsina Koropiou', 'Retsina of Koropi'],
    },
    'gr-retsina-markopoulou-attikis': {
        'year': None,
        'history': (
            'Retsina Markopoulou (Ρετσίνα Μαρκόπουλου Αττικής) is a southeastern Attica PGI for dry white and dry rosé Retsina fermented with Aleppo pine resin (EU PGI-GR-A1226, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-GR-A1226)')],
            [EU_RMAR],
        ),
        'search': ['PGI Retsina Markopoulou', 'Retsina Markopoulou', 'Retsina of Markopoulo'],
    },
    'gr-retsina-megaron': {
        'year': None,
        'history': (
            'Retsina Megaron (Ρετσίνα Μεγάρων) is a western Attica PGI around Megara for dry white and dry rosé Retsina fermented with Aleppo pine resin (EU PGI-GR-A1596, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-GR-A1596)')],
            [EU_RMEG],
        ),
        'search': ['PGI Retsina Megaron', 'Retsina Megaron', 'Retsina of Megara'],
    },
    'gr-retsina-mesogeion-attikis': {
        'year': None,
        'history': (
            'Retsina Mesogeion (Ρετσίνα Μεσογείων Αττικής) is an eastern Attica Mesogeia plain PGI dedicated strictly to dry white Retsina fermented with Aleppo pine resin (EU PGI-GR-A1091, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-GR-A1091)')],
            [EU_RMES],
        ),
        'search': ['PGI Retsina Mesogeion', 'Retsina Mesogeion', 'Retsina of Mesogeia'],
    },
    'gr-retsina-paianias': {
        'year': None,
        'history': (
            'Retsina Paianias (Ρετσίνα Παιανίας) is an eastern Attica PGI around Paiania for dry white and dry rosé Retsina fermented with Aleppo pine resin (EU PGI-GR-A1597, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-GR-A1597)')],
            [EU_RPAI],
        ),
        'search': ['PGI Retsina Paianias', 'Retsina Paianias', 'Retsina of Paiania'],
    },
    'gr-retsina-pallinis': {
        'year': None,
        'history': (
            'Retsina Pallinis (Ρετσίνα Παλλήνης) is an eastern Attica PGI around Pallini for dry white and dry rosé Retsina fermented with Aleppo pine resin (EU PGI-GR-A1600, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-GR-A1600)')],
            [EU_RPAL],
        ),
        'search': ['PGI Retsina Pallinis', 'Retsina Pallinis', 'Retsina of Pallini'],
    },
    'gr-retsina-pikermiou': {
        'year': None,
        'history': (
            'Retsina Pikermiou (Ρετσίνα Πικερμίου) is an eastern Attica PGI around Pikermi for dry white and dry rosé Retsina fermented with Aleppo pine resin (EU PGI-GR-A1599, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-GR-A1599)')],
            [EU_RPIK],
        ),
        'search': ['PGI Retsina Pikermiou', 'Retsina Pikermiou', 'Retsina of Pikermi'],
    },
    'gr-retsina-spaton': {
        'year': None,
        'history': (
            'Retsina Spaton (Ρετσίνα Σπάτων) is an eastern Attica Mesogeia PGI around Spata for dry white and dry rosé Retsina fermented with Aleppo pine resin (EU PGI-GR-A1594, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-GR-A1594)')],
            [EU_RSPA],
        ),
        'search': ['PGI Retsina Spaton', 'Retsina Spaton', 'Retsina of Spata'],
    },
    'gr-retsina-thivon-voiotias': {
        'year': None,
        'history': (
            'Retsina Thivon (Ρετσίνα Θηβών Βοιωτίας) is a Boeotia PGI around Thebes for dry white and dry rosé Retsina fermented with Aleppo pine resin (EU PGI-GR-A1004, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-GR-A1004)')],
            [EU_RTHI],
        ),
        'search': ['PGI Retsina Thivon', 'Retsina Thivon', 'Retsina of Thebes'],
    },
    'gr-retsina-voiotias': {
        'year': None,
        'history': (
            'Retsina Voiotias (Ρετσίνα Βοιωτίας) is the regional Boeotia PGI for dry white and dry rosé Retsina fermented with Aleppo pine resin (EU PGI-GR-A1572, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-GR-A1572)')],
            [EU_RVOI],
        ),
        'search': ['PGI Retsina Voiotias', 'Retsina Voiotias', 'Retsina of Boeotia'],
    },
    'gr-ritsona': {
        'year': None,
        'history': (
            'Ritsona (Ριτσώνα) is a mainland Evia PGI in Avlida near Chalkida covering dry, semi-dry and semi-sweet white, red and rosé wines (EU PGI-GR-A1527, EU-protected 2009).',
            [('2009', 'Protected as an EU PGI on 1 August 2009 (PGI-GR-A1527)')],
            [EU_RITS],
        ),
        'search': ['PGI Ritsona', 'Ritsona'],
    },
    'gr-serres': {
        'year': None,
        'history': (
            'Serres (Σέρρες) is a Central Macedonia PGI covering dry, semi-dry and semi-sweet white, red and rosé wines (EU PGI-GR-A1090, EU-protected 2009).',
            [('2009', 'Protected as an EU PGI on 1 August 2009 (PGI-GR-A1090)')],
            [EU_SERR],
        ),
        'search': ['PGI Serres', 'Serres'],
    },
    'gr-siatista': {
        'year': None,
        'history': (
            'Siatista (Σιάτιστα) is a highland Western Macedonia PGI covering dry white, red and rosé plus Liastos sweet sun-dried red and rosé wine (EU PGI-GR-A1326, EU-protected 2007).',
            [('2007', 'Protected as an EU PGI on 28 April 2007 (PGI-GR-A1326)')],
            [EU_SIAT],
        ),
        'search': ['PGI Siatista', 'Siatista'],
    },
    'gr-sithonia': {
        'year': None,
        'history': (
            'Sithonia (Σιθωνία) is a Chalkidiki peninsula PGI in Central Macedonia covering Malagousia-based dry white and Syrah-based dry red wines (EU PGI-GR-A0989, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-GR-A0989)')],
            [EU_SITH],
        ),
        'search': ['PGI Sithonia', 'Sithonia'],
    },
    'gr-spata': {
        'year': None,
        'history': (
            'Spata (Σπάτα) is an eastern Attica Mesogeia PGI dedicated strictly to Savatiano-based dry white wine (EU PGI-GR-A0831, EU-protected 2009).',
            [('2009', 'Protected as an EU PGI on 1 August 2009 (PGI-GR-A0831)')],
            [EU_SPAT],
        ),
        'search': ['PGI Spata', 'Spata'],
    },
    'gr-sterea-ellada': {
        'year': None,
        'history': (
            'Sterea Ellada (Στερεά Ελλάδα, Central Greece) is the broad Central Greek regional PGI covering dry-to-sweet still wines, liqueur wines and sun-dried grape wine (EU PGI-GR-A1609, EU-protected 2009).',
            [('2009', 'Protected as an EU PGI on 1 August 2009 (PGI-GR-A1609)')],
            [EU_STER],
        ),
        'search': ['PGI Sterea Ellada', 'Sterea Ellada', 'Central Greece'],
    },
    'gr-tegea': {
        'year': None,
        'history': (
            'Tegea (Τεγέα) is an Arcadia highland PGI in the central Peloponnese dedicated strictly to dry red wine (EU PGI-GR-A0123, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-GR-A0123)')],
            [EU_TEGE],
        ),
        'search': ['PGI Tegea', 'Tegea'],
    },
    'gr-thapsana': {
        'year': None,
        'history': (
            'Thapsana (Θαψανά) is a highland Paros PGI in the Cyclades at 400–600 m covering dry white and dry red wines (EU PGI-GR-A1039, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-GR-A1039)')],
            [EU_THAP],
        ),
        'search': ['PGI Thapsana', 'Thapsana'],
    },
    'gr-thasos': {
        'year': None,
        'history': (
            'Thasos (Θάσος) is a North Aegean island PGI dedicated strictly to dry white, dry red and dry rosé wines (EU PGI-GR-A0121, EU-protected 2011).',
            [('2011', 'Protected as an EU PGI on 21 November 2011 (PGI-GR-A0121)')],
            [EU_THAS],
        ),
        'search': ['PGI Thasos', 'Thasos', 'Thassos'],
    },
    'gr-thessalia': {
        'year': None,
        'history': (
            'Thessalia (Θεσσαλία, Thessaly) is the broad central-northern Greek regional PGI covering dry-to-sweet still wines plus quality sparkling, aromatic sparkling and semi-sparkling wines (EU PGI-GR-A1601, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-GR-A1601)')],
            [EU_THES],
        ),
        'search': ['PGI Thessalia', 'Thessalia', 'Thessaly'],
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
    for rid, x in G92.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in G92.items():
        apply(rid, x)
    search_names()
    print(len(G92), 'regions')
