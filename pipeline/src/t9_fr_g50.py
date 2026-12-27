"""Tier 9, ninth list (France 132), group 50 (27 Dec 2026): twenty-one Bordeaux, Charentes & South-West AOCs (842 curated total).

Run after t9_fr_g49.py, before build_curated.py. Safe to run again: every value is set, not appended.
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

EU_CDBL = EAMB('PDO-FR-A0271', 'Côtes de Blaye')
EU_CBSM = EAMB('PDO-FR-A0707', 'Côtes de Bordeaux-Saint-Macaire')
EU_CRBX = EAMB('PDO-FR-A0488', 'Crémant de Bordeaux')
EU_GDV = EAMB('PDO-FR-A0927', 'Graves de Vayres')
EU_PCDB = EAMB('PDO-FR-A0274', 'Premières Côtes de Bordeaux')
EU_SFB = EAMB('PDO-FR-A0407', 'Sainte-Foy-Bordeaux')
EU_PDC = EAMB('PDO-FR-A0489', 'Pineau des Charentes')
EU_CDD = EAMB('PDO-FR-A0165', 'Côtes de Duras')
EU_MTR = EAMB('PDO-FR-A0923', 'Montravel')
EU_CDM = EAMB('PDO-FR-A0188', 'Côtes de Montravel')
EU_HMT = EAMB('PDO-FR-A0152', 'Haut-Montravel')
EU_ROS = EAMB('PDO-FR-A0163', 'Rosette')
EU_SAU = EAMB('PDO-FR-A0189', 'Saussignac')
EU_BRU = EAMB('PDO-FR-A0984', 'Brulhois')
EU_CDQ = EAMB('PDO-FR-A0499', 'Coteaux du Quercy')
EU_MRM = EAMB('PDO-FR-A0683', 'Côtes du Marmandais')
EU_GPC = EAMB('PDO-FR-A0326', 'Gaillac premières côtes')
EU_PVB = EAMB('PDO-FR-A0593', 'Pacherenc du Vic-Bilh')
EU_SMT = EAMB('PDO-FR-A0711', 'Saint-Mont')
EU_SSA = EAMB('PDO-FR-A0408', 'Saint-Sardos')
EU_TUR = EAMB('PDO-FR-A0734', 'Tursan')

FR_G50 = {
    'fr-cotes-de-blaye': {
        'year': None,
        'history': (
            'Côtes de Blaye is a white-only Right Bank Bordeaux AOC on clay-limestone slopes overlooking the Gironde estuary around Blaye. Initially recognised by decree on 11 September 1936 (EU PDO-FR-A0271), it produces dry white blends led by Colombard and Ugni Blanc alongside Sauvignon Blanc.',
            [(1936, 'Recognised as an AOC by decree of 11 September 1936 (EU PDO-FR-A0271)')],
            [EU_CDBL],
        ),
        'search': ['Côtes de Blaye', 'Cotes de Blaye'],
    },
    'fr-cotes-de-bordeaux-saint-macaire': {
        'year': None,
        'history': (
            'Côtes de Bordeaux-Saint-Macaire is a white-only Bordeaux AOC on right-bank slopes of the Garonne River east of Langon (EU PDO-FR-A0707). It produces dry, off-dry and sweet white wines from Sémillon, Sauvignon Blanc and Muscadelle.',
            [],
            [EU_CBSM],
        ),
        'search': ['Côtes de Bordeaux-Saint-Macaire', 'Cotes de Bordeaux Saint Macaire', 'Saint-Macaire'],
    },
    'fr-cremant-de-bordeaux': {
        'year': None,
        'history': (
            'Crémant de Bordeaux is the regional traditional-method sparkling wine AOC of Bordeaux. Initially recognised by decree on 3 April 1990 (EU PDO-FR-A0488), it produces white and rosé sparkling wines from Bordeaux white and red varieties.',
            [(1990, 'Recognised as an AOC by decree of 3 April 1990 (EU PDO-FR-A0488)')],
            [EU_CRBX],
        ),
        'search': ['Crémant de Bordeaux', 'Cremant de Bordeaux'],
    },
    'fr-graves-de-vayres': {
        'year': None,
        'history': (
            'Graves de Vayres is a Bordeaux AOC on gravelly alluvial terraces along the left bank of the Dordogne River west of Libourne (EU PDO-FR-A0927). It produces Merlot-led dry reds alongside dry and off-dry Sémillon–Sauvignon Blanc whites.',
            [],
            [EU_GDV],
        ),
        'search': ['Graves de Vayres', 'Graves-de-Vayres'],
    },
    'fr-premieres-cotes-de-bordeaux': {
        'year': None,
        'history': (
            'Premières Côtes de Bordeaux is a white-only AOC along steep right-bank slopes of the Garonne River southeast of Bordeaux (EU PDO-FR-A0274). Today reserved for off-dry and sweet white wines, it is blended from Sémillon, Sauvignon Blanc and Muscadelle.',
            [],
            [EU_PCDB],
        ),
        'search': ['Premières Côtes de Bordeaux', 'Premieres Cotes de Bordeaux'],
    },
    'fr-sainte-foy-bordeaux': {
        'year': None,
        'history': (
            'Sainte-Foy-Bordeaux is a Bordeaux AOC on the eastern edge of the Gironde bordering Bergerac along the Dordogne valley. Initially recognised by decree on 31 July 1937 (EU PDO-FR-A0407), it produces Merlot-led reds plus dry and sweet white wines.',
            [(1937, 'Recognised as an AOC by decree of 31 July 1937 (EU PDO-FR-A0407)')],
            [EU_SFB],
        ),
        'search': ['Sainte-Foy-Bordeaux', 'Sainte Foy Bordeaux', 'Sainte-Foy Côtes de Bordeaux'],
    },
    'fr-pineau-des-charentes': {
        'year': None,
        'history': (
            'Pineau des Charentes is a fortified mistelle (vin de liqueur) AOC produced across the Cognac region of Charente and Charente-Maritime by arresting fresh grape must with Cognac eau-de-vie. Initially recognised by decree on 12 October 1945 (EU PDO-FR-A0489), it is made in white, rosé and red styles.',
            [(1945, 'Recognised as an AOC by decree of 12 October 1945 (EU PDO-FR-A0489)')],
            [EU_PDC],
        ),
        'search': ['Pineau des Charentes', 'Pineau'],
    },
    'fr-cotes-de-duras': {
        'year': None,
        'history': (
            'Côtes de Duras is a South-West France AOC in Lot-et-Garonne immediately east of Bordeaux and south of Bergerac. Initially recognised by decree on 16 February 1937 (EU PDO-FR-A0165), it produces Bordeaux-variety dry reds, rosés and dry or sweet whites.',
            [(1937, 'Recognised as an AOC by decree of 16 February 1937 (EU PDO-FR-A0165)')],
            [EU_CDD],
        ),
        'search': ['Côtes de Duras', 'Cotes de Duras', 'Duras'],
    },
    'fr-montravel': {
        'year': None,
        'history': (
            'Montravel is a Bergerac-area AOC on limestone-clay slopes along the right bank of the Dordogne River bordering Bordeaux. Initially recognised by decree on 31 July 1937 (EU PDO-FR-A0923), it produces dry Sauvignon Blanc–Sémillon whites and Merlot-led reds.',
            [(1937, 'Recognised as an AOC by decree of 31 July 1937 (EU PDO-FR-A0923)')],
            [EU_MTR],
        ),
        'search': ['Montravel', 'Montravel AOC'],
    },
    'fr-cotes-de-montravel': {
        'year': None,
        'history': (
            'Côtes de Montravel is a white-only AOC in the western Bergerac hills above the Dordogne valley. Initially recognised by decree on 31 July 1937 (EU PDO-FR-A0188), it is dedicated to off-dry (moelleux) whites from Sémillon, Sauvignon Blanc and Muscadelle.',
            [(1937, 'Recognised as an AOC by decree of 31 July 1937 (EU PDO-FR-A0188)')],
            [EU_CDM],
        ),
        'search': ['Côtes de Montravel', 'Cotes de Montravel'],
    },
    'fr-haut-montravel': {
        'year': None,
        'history': (
            'Haut-Montravel is a sweet white-only AOC on elevated limestone plateaux in the western Bergerac region. Initially recognised by decree on 31 July 1937 (EU PDO-FR-A0152), it produces late-harvest and botrytised Sémillon, Sauvignon Blanc and Muscadelle.',
            [(1937, 'Recognised as an AOC by decree of 31 July 1937 (EU PDO-FR-A0152)')],
            [EU_HMT],
        ),
        'search': ['Haut-Montravel', 'Haut Montravel'],
    },
    'fr-rosette': {
        'year': None,
        'history': (
            'Rosette is a tiny off-dry white-only AOC on south-facing clay-gravel hillsides north of Bergerac in the Dordogne department. Initially recognised by decree on 12 March 1946 (EU PDO-FR-A0163), it blends Sémillon, Sauvignon Blanc and Muscadelle.',
            [(1946, 'Recognised as an AOC by decree of 12 March 1946 (EU PDO-FR-A0163)')],
            [EU_ROS],
        ),
        'search': ['Rosette', 'Rosette AOC'],
    },
    'fr-saussignac': {
        'year': None,
        'history': (
            'Saussignac is a sweet white-only AOC on clay-limestone slopes along the left bank of the Dordogne west of Monbazillac. Initially recognised by decree on 28 April 1982 (EU PDO-FR-A0189), it produces botrytised Sémillon, Sauvignon Blanc and Muscadelle.',
            [(1982, 'Recognised as an AOC by decree of 28 April 1982 (EU PDO-FR-A0189)')],
            [EU_SAU],
        ),
        'search': ['Saussignac', 'Saussignac AOC'],
    },
    'fr-brulhois': {
        'year': None,
        'history': (
            'Brulhois is a red and rosé South-West France AOC straddling the Garonne River between Agen and Montauban (EU PDO-FR-A0984). Known historically for deeply coloured reds, it blends Tannat, Merlot, Cabernet Franc, Cabernet Sauvignon and Malbec.',
            [],
            [EU_BRU],
        ),
        'search': ['Brulhois', 'Brulhois AOC'],
    },
    'fr-coteaux-du-quercy': {
        'year': None,
        'history': (
            'Coteaux du Quercy is a red and rosé South-West France AOC on limestone plateaux between Cahors and Montauban (EU PDO-FR-A0499). It centres on Cabernet Franc blended with Malbec, Merlot, Tannat and Gamay.',
            [],
            [EU_CDQ],
        ),
        'search': ['Coteaux du Quercy', 'Coteaux-du-Quercy', 'Quercy'],
    },
    'fr-cotes-du-marmandais': {
        'year': None,
        'history': (
            'Côtes du Marmandais is a South-West France AOC along both banks of the Garonne River around Marmande, immediately east of Bordeaux (EU PDO-FR-A0683). It pairs Bordeaux varieties with local Abouriou for reds and rosés plus Sauvignon Blanc-led whites.',
            [],
            [EU_MRM],
        ),
        'search': ['Côtes du Marmandais', 'Cotes du Marmandais', 'Marmandais'],
    },
    'fr-gaillac-premieres-cotes': {
        'year': None,
        'history': (
            'Gaillac premières côtes is a white-only AOC covering the prime limestone-clay right-bank hillsides of the Tarn valley in Gaillac. Initially recognised by decree on 21 March 1938 (EU PDO-FR-A0326), it produces dry whites from Loin de l’Oeil, Mauzac and Sauvignon Blanc.',
            [(1938, 'Recognised as an AOC by decree of 21 March 1938 (EU PDO-FR-A0326)')],
            [EU_GPC],
        ),
        'search': ['Gaillac premières côtes', 'Gaillac premieres cotes'],
    },
    'fr-pacherenc-du-vic-bilh': {
        'year': None,
        'history': (
            'Pacherenc du Vic-Bilh is a white-only Gascon AOC sharing the exact geographical area of Madiran in the Pyrenean foothills (EU PDO-FR-A0593). It produces dry and late-harvest sweet whites from Petit Courbu, Gros Manseng, Petit Manseng and Arrufiac.',
            [],
            [EU_PVB],
        ),
        'search': ['Pacherenc du Vic-Bilh', 'Pacherenc'],
    },
    'fr-saint-mont': {
        'year': None,
        'history': (
            'Saint-Mont is a Gascon AOC in the western Gers foothills north of Madiran (EU PDO-FR-A0711). It champions local Pyrenean varieties, producing Tannat–Pinenc–Cabernet reds and rosés alongside Gros Manseng–Petit Courbu–Arrufiac dry whites.',
            [],
            [EU_SMT],
        ),
        'search': ['Saint-Mont', 'Saint Mont', 'St Mont'],
    },
    'fr-saint-sardos': {
        'year': None,
        'history': (
            'Saint-Sardos is a red and rosé South-West France AOC on Garonne terraces northwest of Toulouse in Tarn-et-Garonne (EU PDO-FR-A0408). It produces supple blends anchored by Syrah, Tannat and Cabernet Franc.',
            [],
            [EU_SSA],
        ),
        'search': ['Saint-Sardos', 'Saint Sardos', 'St Sardos'],
    },
    'fr-tursan': {
        'year': None,
        'history': (
            'Tursan is a Gascon AOC on rolling clay-sand hills in southern Landes along the Adour basin (EU PDO-FR-A0734). It produces crisp Baroque- and Gros Manseng-led dry whites alongside Tannat- and Cabernet Franc-based reds and rosés.',
            [],
            [EU_TUR],
        ),
        'search': ['Tursan', 'Tursan AOC'],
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
    for rid, x in FR_G50.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


WINE_NOTES = {
    'fr-cotes-de-duras': 'From the IVBD Annuaire des vignerons directory (no publication year given; accessed 2026-12-13).',
    'fr-pacherenc-du-vic-bilh': 'From the Madiran-Pacherenc official site (no publication year given; accessed 2026-12-13).',
}


def wine_notes():
    for rid, add_note in WINE_NOTES.items():
        wp = f'data/wines/{rid}.json'
        w = load(wp)
        old_n = w['producers'].get('note') or ''
        if add_note not in old_n:
            w['producers']['note'] = (old_n + ' ' + add_note).strip()
            (ROOT / wp).write_text(json.dumps(w, ensure_ascii=False, indent=1), 'utf8')


if __name__ == '__main__':
    for rid, x in FR_G50.items():
        apply(rid, x)
    wine_notes()
    search_names()
    print(len(FR_G50), 'regions')
