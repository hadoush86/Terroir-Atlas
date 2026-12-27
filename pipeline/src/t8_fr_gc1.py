"""Tier 8, eighth list (France 108), group 42 (27 Dec 2026): eighteen Côte de Nuits Grand Crus (689 curated total).

Gevrey-Chambertin (9): Chambertin, Chambertin-Clos de Bèze, Chapelle-Chambertin, Charmes-Chambertin,
Griotte-Chambertin, Latricières-Chambertin, Mazis-Chambertin, Mazoyères-Chambertin, Ruchottes-Chambertin.
Morey-Saint-Denis (4): Clos de la Roche, Clos Saint-Denis, Clos des Lambrays, Clos de Tart.
Chambolle-Musigny (2): Bonnes-Mares, Musigny.
Vougeot / Flagey-Echézeaux (3): Clos de Vougeot, Echezeaux, Grands-Echezeaux.

Run after t7_south7.py, before build_curated.py. Safe to run again: every value is set, not appended.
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

EU_CHM = EAMB('PDO-FR-A0313', 'Chambertin')
EU_CCB = EAMB('PDO-FR-A0311', 'Chambertin-Clos de Bèze')
EU_CPC = EAMB('PDO-FR-A0316', 'Chapelle-Chambertin')
EU_CRC = EAMB('PDO-FR-A0560', 'Charmes-Chambertin')
EU_GRC = EAMB('PDO-FR-A0562', 'Griotte-Chambertin')
EU_LTC = EAMB('PDO-FR-A0564', 'Latricières-Chambertin')
EU_MZC = EAMB('PDO-FR-A0315', 'Mazis-Chambertin')
EU_MYC = EAMB('PDO-FR-A0317', 'Mazoyères-Chambertin')
EU_RCC = EAMB('PDO-FR-A0559', 'Ruchottes-Chambertin')
EU_CLR = EAMB('PDO-FR-A0580', 'Clos de la Roche')
EU_CSD = EAMB('PDO-FR-A0323', 'Clos Saint-Denis')
EU_CDL = EAMB('PDO-FR-A0324', 'Clos des Lambrays')
EU_CDT = EAMB('PDO-FR-A0491', 'Clos de Tart')
EU_BNM = EAMB('PDO-FR-A0490', 'Bonnes-Mares')
EU_MUS = EAMB('PDO-FR-A0582', 'Musigny')
EU_CDV = EAMB('PDO-FR-A0310', 'Clos de Vougeot')
EU_ECH = EAMB('PDO-FR-A0321', 'Echezeaux')
EU_GEC = EAMB('PDO-FR-A0583', 'Grands-Echezeaux')

FR_GC1 = {
    'fr-chambertin': {
        'year': None,
        'history': (
            'Chambertin is a Grand Cru AOC in the commune of Gevrey-Chambertin on the mid-slope of Burgundy’s Côte de Nuits. Initially recognised by decree on 31 July 1937 (EU PDO-FR-A0313), its east-facing limestone and clay-marl slopes produce structured dry red wines from Pinot Noir.',
            [(1937, 'Recognised as an AOC by decree of 31 July 1937 (EU PDO-FR-A0313)')],
            [EU_CHM],
        ),
        'search': ['Chambertin', 'Chambertin Grand Cru', 'AOC Chambertin'],
    },
    'fr-chambertin-clos-de-beze': {
        'year': None,
        'history': (
            'Chambertin-Clos de Bèze is a Grand Cru AOC in Gevrey-Chambertin immediately north of Chambertin along the Côte de Nuits mid-slope (EU PDO-FR-A0311). Wines grown on its east-facing limestone and marl parcels may be bottled as either Chambertin-Clos de Bèze or Chambertin.',
            [],
            [EU_CCB],
        ),
        'search': ['Chambertin-Clos de Bèze', 'Clos de Bèze', 'Clos de Beze'],
    },
    'fr-chapelle-chambertin': {
        'year': None,
        'history': (
            'Chapelle-Chambertin is a Grand Cru AOC in Gevrey-Chambertin situated directly below Chambertin-Clos de Bèze on the Côte de Nuits. Initially recognised by decree on 31 July 1937 (EU PDO-FR-A0316), it covers dry red wines from Pinot Noir on well-drained limestone-clay soils.',
            [(1937, 'Recognised as an AOC by decree of 31 July 1937 (EU PDO-FR-A0316)')],
            [EU_CPC],
        ),
        'search': ['Chapelle-Chambertin', 'Chapelle Chambertin'],
    },
    'fr-charmes-chambertin': {
        'year': None,
        'history': (
            'Charmes-Chambertin is a Grand Cru AOC in Gevrey-Chambertin positioned directly east and downslope of Chambertin on the Côte de Nuits. Initially recognised by decree on 31 July 1937 (EU PDO-FR-A0560), it produces supple, aromatic dry red Pinot Noir wines.',
            [(1937, 'Recognised as an AOC by decree of 31 July 1937 (EU PDO-FR-A0560)')],
            [EU_CRC],
        ),
        'search': ['Charmes-Chambertin', 'Charmes Chambertin'],
    },
    'fr-griotte-chambertin': {
        'year': None,
        'history': (
            'Griotte-Chambertin is a small Grand Cru AOC in Gevrey-Chambertin lying directly below Chambertin-Clos de Bèze and south of Chapelle-Chambertin. Initially recognised by decree on 31 July 1937 (EU PDO-FR-A0562), it covers red wines from Pinot Noir on shallow limestone soils.',
            [(1937, 'Recognised as an AOC by decree of 31 July 1937 (EU PDO-FR-A0562)')],
            [EU_GRC],
        ),
        'search': ['Griotte-Chambertin', 'Griotte Chambertin'],
    },
    'fr-latricieres-chambertin': {
        'year': None,
        'history': (
            'Latricières-Chambertin is a Grand Cru AOC in southern Gevrey-Chambertin adjoining Chambertin to the north and the border of Morey-Saint-Denis to the south. Initially recognised by decree on 31 July 1937 (EU PDO-FR-A0564), it produces fine, mineral dry red Pinot Noir wines.',
            [(1937, 'Recognised as an AOC by decree of 31 July 1937 (EU PDO-FR-A0564)')],
            [EU_LTC],
        ),
        'search': ['Latricières-Chambertin', 'Latricieres-Chambertin', 'Latricieres Chambertin'],
    },
    'fr-mazis-chambertin': {
        'year': None,
        'history': (
            'Mazis-Chambertin is a Grand Cru AOC at the northern end of the Gevrey-Chambertin Grand Cru slope above Chapelle-Chambertin. Initially recognised by decree on 31 July 1937 (EU PDO-FR-A0315), it yields structured, age-worthy dry red wines from Pinot Noir.',
            [(1937, 'Recognised as an AOC by decree of 31 July 1937 (EU PDO-FR-A0315)')],
            [EU_MZC],
        ),
        'search': ['Mazis-Chambertin', 'Mazis Chambertin', 'Mazy-Chambertin'],
    },
    'fr-mazoyeres-chambertin': {
        'year': None,
        'history': (
            'Mazoyères-Chambertin is a Grand Cru AOC in Gevrey-Chambertin lying directly east and south of Charmes-Chambertin on the lower mid-slope. Initially recognised by decree on 31 July 1937 (EU PDO-FR-A0317), its Pinot Noir wines may also be labelled as Charmes-Chambertin.',
            [(1937, 'Recognised as an AOC by decree of 31 July 1937 (EU PDO-FR-A0317)')],
            [EU_MYC],
        ),
        'search': ['Mazoyères-Chambertin', 'Mazoyeres-Chambertin', 'Mazoyeres Chambertin'],
    },
    'fr-ruchottes-chambertin': {
        'year': None,
        'history': (
            'Ruchottes-Chambertin is a high-slope Grand Cru AOC at the northern end of Gevrey-Chambertin, positioned above Mazis-Chambertin on thin limestone soil. Initially recognised by decree on 31 July 1937 (EU PDO-FR-A0559), it produces aromatic, fresh-acid dry red Pinot Noir wines.',
            [(1937, 'Recognised as an AOC by decree of 31 July 1937 (EU PDO-FR-A0559)')],
            [EU_RCC],
        ),
        'search': ['Ruchottes-Chambertin', 'Ruchottes Chambertin'],
    },
    'fr-clos-de-la-roche': {
        'year': None,
        'history': (
            'Clos de la Roche is the northernmost and largest Grand Cru AOC in Morey-Saint-Denis on Burgundy’s Côte de Nuits, bordering Gevrey-Chambertin. Initially recognised by decree on 8 December 1936 (EU PDO-FR-A0580), its rocky limestone slopes produce structured dry red Pinot Noir wines.',
            [(1936, 'Recognised as an AOC by decree of 8 December 1936 (EU PDO-FR-A0580)')],
            [EU_CLR],
        ),
        'search': ['Clos de la Roche', 'Clos de la Roche Grand Cru'],
    },
    'fr-clos-saint-denis': {
        'year': None,
        'history': (
            'Clos Saint-Denis is a Grand Cru AOC in Morey-Saint-Denis lying immediately south of Clos de la Roche on the mid-slope of the Côte de Nuits. Initially recognised by decree on 8 December 1936 (EU PDO-FR-A0323), it covers aromatic, finely textured dry red wines from Pinot Noir.',
            [(1936, 'Recognised as an AOC by decree of 8 December 1936 (EU PDO-FR-A0323)')],
            [EU_CSD],
        ),
        'search': ['Clos Saint-Denis', 'Clos Saint Denis'],
    },
    'fr-clos-des-lambrays': {
        'year': None,
        'history': (
            'Clos des Lambrays is a Grand Cru AOC in Morey-Saint-Denis sitting south of Clos Saint-Denis and immediately north of Clos de Tart. Initially recognised by decree on 27 April 1981 (EU PDO-FR-A0324), it produces structured, spiced dry red Pinot Noir wines on clay-limestone marls.',
            [(1981, 'Recognised as an AOC by decree of 27 April 1981 (EU PDO-FR-A0324)')],
            [EU_CDL],
        ),
        'search': ['Clos des Lambrays', 'Clos des Lambrays Grand Cru'],
    },
    'fr-clos-de-tart': {
        'year': None,
        'history': (
            'Clos de Tart is a walled monopole Grand Cru AOC in Morey-Saint-Denis lying between Clos des Lambrays and Bonnes-Mares. Initially recognised by decree on 4 January 1939 (EU PDO-FR-A0491), its south- and east-facing limestone-marl slopes produce concentrated dry red Pinot Noir wines.',
            [(1939, 'Recognised as an AOC by decree of 4 January 1939 (EU PDO-FR-A0491)')],
            [EU_CDT],
        ),
        'search': ['Clos de Tart', 'Clos de Tart Grand Cru'],
    },
    'fr-bonnes-mares': {
        'year': None,
        'history': (
            'Bonnes-Mares is a Grand Cru AOC straddling the boundary between Chambolle-Musigny and Morey-Saint-Denis on Burgundy’s Côte de Nuits (EU PDO-FR-A0490). Its contrasting white-marl and red-clay parcels yield firm, age-worthy dry red wines from Pinot Noir.',
            [],
            [EU_BNM],
        ),
        'search': ['Bonnes-Mares', 'Bonnes Mares'],
    },
    'fr-musigny': {
        'year': None,
        'history': (
            'Musigny is a Grand Cru AOC in southern Chambolle-Musigny overlooking Clos de Vougeot on Burgundy’s Côte de Nuits (EU PDO-FR-A0582). Unlike most Côte de Nuits Grand Crus, it covers both perfumed dry red Pinot Noir and a tiny quantity of dry white Chardonnay.',
            [],
            [EU_MUS],
        ),
        'search': ['Musigny', 'Musigny Grand Cru', 'Le Musigny'],
    },
    'fr-clos-de-vougeot': {
        'year': None,
        'history': (
            'Clos de Vougeot is a large walled Grand Cru AOC in the commune of Vougeot between Chambolle-Musigny and Vosne-Romanée. Initially recognised by decree on 31 July 1937 (EU PDO-FR-A0310), its stone-walled hillside spans limestone top slopes to deeper clay soils below, producing dry red Pinot Noir.',
            [(1937, 'Recognised as an AOC by decree of 31 July 1937 (EU PDO-FR-A0310)')],
            [EU_CDV],
        ),
        'search': ['Clos de Vougeot', 'Clos Vougeot'],
    },
    'fr-echezeaux': {
        'year': None,
        'history': (
            'Echezeaux is a Grand Cru AOC in the commune of Flagey-Echézeaux on the Côte de Nuits, wrapping around Grands-Echezeaux west of Clos de Vougeot (EU PDO-FR-A0321). Its varied limestone and clay-gravel lieux-dits produce supple, aromatic dry red Pinot Noir wines.',
            [],
            [EU_ECH],
        ),
        'search': ['Echezeaux', 'Échézeaux', 'Echezeaux Grand Cru'],
    },
    'fr-grands-echezeaux': {
        'year': None,
        'history': (
            'Grands-Echezeaux is a Grand Cru AOC in Flagey-Echézeaux situated immediately below Echezeaux and southwest of Clos de Vougeot (EU PDO-FR-A0583). Its consistent clay-limestone mid-slope soils produce dense, velvety dry red Pinot Noir wines.',
            [],
            [EU_GEC],
        ),
        'search': ['Grands-Echezeaux', 'Grands Échézeaux', 'Grands Echezeaux'],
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
    for rid, x in FR_GC1.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in FR_GC1.items():
        apply(rid, x)
    search_names()
    print(len(FR_GC1), 'regions')
