"""Tier 8, eighth list (France 108), group 44 (27 Dec 2026): eighteen Burgundy village, Côte Chalonnaise & Mâconnais AOCs (725 curated total).

Côte de Nuits / Côte de Beaune (11): Vougeot, Ladoix, Pernand-Vergelesses, Savigny-lès-Beaune, Chorey-lès-Beaune,
Auxey-Duresses, Monthélie, Saint-Romain, Blagny, Santenay, Maranges.
Côte Chalonnaise (4): Bouzeron, Rully, Givry, Montagny.
Mâconnais (3): Pouilly-Loché, Pouilly-Vinzelles, Viré-Clessé.

Run after t8_fr_gc2.py, before build_curated.py. Safe to run again: every value is set, not appended.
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

EU_VOU = EAMB('PDO-FR-A0176', 'Vougeot')
EU_LAD = EAMB('PDO-FR-A0590', 'Ladoix')
EU_PVG = EAMB('PDO-FR-A0643', 'Pernand-Vergelesses')
EU_SLB = EAMB('PDO-FR-A0660', 'Savigny-lès-Beaune')
EU_CLB = EAMB('PDO-FR-A0659', 'Chorey-lès-Beaune')
EU_AXD = EAMB('PDO-FR-A0647', 'Auxey-Duresses')
EU_MTH = EAMB('PDO-FR-A0654', 'Monthélie')
EU_SRM = EAMB('PDO-FR-A0167', 'Saint-Romain')
EU_BLG = EAMB('PDO-FR-A1023', 'Blagny')
EU_SNT = EAMB('PDO-FR-A0589', 'Santenay')
EU_MRG = EAMB('PDO-FR-A0718', 'Maranges')
EU_BZR = EAMB('PDO-FR-A0576', 'Bouzeron')
EU_RUL = EAMB('PDO-FR-A0937', 'Rully')
EU_GIV = EAMB('PDO-FR-A0578', 'Givry')
EU_MTG = EAMB('PDO-FR-A0403', 'Montagny')
EU_PLH = EAMB('PDO-FR-A0652', 'Pouilly-Loché')
EU_PVZ = EAMB('PDO-FR-A0936', 'Pouilly-Vinzelles')
EU_VCL = EAMB('PDO-FR-A0661', 'Viré-Clessé')

FR_BGV = {
    'fr-vougeot': {
        'year': None,
        'history': (
            'Vougeot is a small village AOC on Burgundy’s Côte de Nuits surrounding the walled Clos de Vougeot between Chambolle-Musigny and Vosne-Romanée. Initially recognised by decree on 8 December 1936 (EU PDO-FR-A0176), it covers dry red Pinot Noir and a small volume of dry white Chardonnay.',
            [(1936, 'Recognised as an AOC by decree of 8 December 1936 (EU PDO-FR-A0176)')],
            [EU_VOU],
        ),
        'search': ['Vougeot', 'Vougeot AOC'],
    },
    'fr-ladoix': {
        'year': None,
        'history': (
            'Ladoix is the northernmost village AOC of the Côte de Beaune, situated at the foot of the hill of Corton in Ladoix-Serrigny. Initially recognised by decree on 31 July 1937 (EU PDO-FR-A0590), it produces dry red Pinot Noir and crisp dry white Chardonnay.',
            [(1937, 'Recognised as an AOC by decree of 31 July 1937 (EU PDO-FR-A0590)')],
            [EU_LAD],
        ),
        'search': ['Ladoix', 'Ladoix AOC', 'Ladoix-Serrigny'],
    },
    'fr-pernand-vergelesses': {
        'year': None,
        'history': (
            'Pernand-Vergelesses is a hillside village AOC on the western flank of the hill of Corton in the northern Côte de Beaune (EU PDO-FR-A0643). It produces crisp, mineral dry white Chardonnay and fresh-acid dry red Pinot Noir.',
            [],
            [EU_PVG],
        ),
        'search': ['Pernand-Vergelesses', 'Pernand Vergelesses'],
    },
    'fr-savigny-les-beaune': {
        'year': None,
        'history': (
            'Savigny-lès-Beaune occupies a valley notch in the northern Côte de Beaune just northwest of Beaune (EU PDO-FR-A0660). Facing both south and north across gravelly limestone slopes, it produces predominantly dry red Pinot Noir alongside a small share of dry white Chardonnay.',
            [],
            [EU_SLB],
        ),
        'search': ['Savigny-lès-Beaune', 'Savigny-les-Beaune', 'Savigny les Beaune'],
    },
    'fr-chorey-les-beaune': {
        'year': None,
        'history': (
            'Chorey-lès-Beaune is a village AOC lying on gently sloping alluvial plains east of Savigny-lès-Beaune and Aloxe-Corton in the Côte de Beaune (EU PDO-FR-A0659). It produces supple, fruit-forward dry red Pinot Noir and a small volume of dry white Chardonnay.',
            [],
            [EU_CLB],
        ),
        'search': ['Chorey-lès-Beaune', 'Chorey-les-Beaune', 'Chorey les Beaune'],
    },
    'fr-auxey-duresses': {
        'year': None,
        'history': (
            'Auxey-Duresses sits in a side valley behind Meursault and Monthélie in the southern Côte de Beaune. Initially recognised by decree on 31 July 1937 (EU PDO-FR-A0647), its limestone slopes yield balanced dry red Pinot Noir and crisp dry white Chardonnay.',
            [(1937, 'Recognised as an AOC by decree of 31 July 1937 (EU PDO-FR-A0647)')],
            [EU_AXD],
        ),
        'search': ['Auxey-Duresses', 'Auxey Duresses'],
    },
    'fr-monthelie': {
        'year': None,
        'history': (
            'Monthélie is a hillside village AOC wedged between Volnay and Meursault in the Côte de Beaune (EU PDO-FR-A0654). It produces aromatic, red-fruited Pinot Noir reds alongside a small quantity of mineral dry white Chardonnay.',
            [],
            [EU_MTH],
        ),
        'search': ['Monthélie', 'Monthelie', 'Monthélie AOC'],
    },
    'fr-saint-romain': {
        'year': None,
        'history': (
            'Saint-Romain is an elevated village AOC tucked beneath limestone cliffs behind Auxey-Duresses in the Côte de Beaune. Initially recognised by decree on 14 October 1947 (EU PDO-FR-A0167), its cooler marl-limestone slopes yield crisp dry white Chardonnay and bright dry red Pinot Noir.',
            [(1947, 'Recognised as an AOC by decree of 14 October 1947 (EU PDO-FR-A0167)')],
            [EU_SRM],
        ),
        'search': ['Saint-Romain', 'Saint Romain', 'Saint-Romain AOC'],
    },
    'fr-blagny': {
        'year': None,
        'history': (
            'Blagny is a high-slope village AOC straddling the border between Meursault and Puligny-Montrachet in the Côte de Beaune. Initially recognised by decree on 31 July 1937 (EU PDO-FR-A1023), the Blagny name applies to its red Pinot Noir wines, while white Chardonnay from the same hamlet is sold as Meursault or Puligny-Montrachet.',
            [(1937, 'Recognised as an AOC by decree of 31 July 1937 (EU PDO-FR-A1023)')],
            [EU_BLG],
        ),
        'search': ['Blagny', 'Blagny AOC'],
    },
    'fr-santenay': {
        'year': None,
        'history': (
            'Santenay is a village AOC at the southern end of the Côte de Beaune directly below Chassagne-Montrachet. Initially recognised by decree on 8 December 1936 (EU PDO-FR-A0589), it yields firm dry red Pinot Noir alongside a smaller share of dry white Chardonnay.',
            [(1936, 'Recognised as an AOC by decree of 8 December 1936 (EU PDO-FR-A0589)')],
            [EU_SNT],
        ),
        'search': ['Santenay', 'Santenay AOC'],
    },
    'fr-maranges': {
        'year': None,
        'history': (
            'Maranges is the southernmost village AOC of the Côte de Beaune, uniting the three communes of Cheilly-lès-Maranges, Dezize-lès-Maranges and Sampigny-lès-Maranges (EU PDO-FR-A0718). It produces predominantly dry red Pinot Noir alongside a small volume of dry white Chardonnay.',
            [],
            [EU_MRG],
        ),
        'search': ['Maranges', 'Maranges AOC'],
    },
    'fr-bouzeron': {
        'year': None,
        'history': (
            'Bouzeron is the northernmost village AOC of Burgundy’s Côte Chalonnaise. Recognised as an AOC by decree on 17 February 1998 (EU PDO-FR-A0576), it is the only village appellation in Burgundy dedicated exclusively to dry white wine from Aligoté.',
            [(1998, 'Recognised as an AOC by decree of 17 February 1998 (EU PDO-FR-A0576)')],
            [EU_BZR],
        ),
        'search': ['Bouzeron', 'Bouzeron Aligoté', 'Bouzeron AOC'],
    },
    'fr-rully': {
        'year': None,
        'history': (
            'Rully is a village AOC in the northern Côte Chalonnaise between Bouzeron and Mercurey. Initially recognised by decree on 13 June 1939 (EU PDO-FR-A0937), it produces crisp dry white Chardonnay and supple dry red Pinot Noir on limestone and clay-marl slopes.',
            [(1939, 'Recognised as an AOC by decree of 13 June 1939 (EU PDO-FR-A0937)')],
            [EU_RUL],
        ),
        'search': ['Rully', 'Rully AOC'],
    },
    'fr-givry': {
        'year': None,
        'history': (
            'Givry is a village AOC in the central Côte Chalonnaise south of Mercurey. Initially recognised by decree on 8 February 1946 (EU PDO-FR-A0578), it produces predominantly structured dry red Pinot Noir alongside a smaller quantity of dry white Chardonnay.',
            [(1946, 'Recognised as an AOC by decree of 8 February 1946 (EU PDO-FR-A0578)')],
            [EU_GIV],
        ),
        'search': ['Givry', 'Givry AOC'],
    },
    'fr-montagny': {
        'year': None,
        'history': (
            'Montagny is the southernmost village AOC of the Côte Chalonnaise, spanning Montagny-lès-Buxy, Buxy, Jully-lès-Buxy and Saint-Vallerin. Initially recognised by decree on 11 September 1936 (EU PDO-FR-A0403), it is devoted exclusively to dry white wine from Chardonnay.',
            [(1936, 'Recognised as an AOC by decree of 11 September 1936 (EU PDO-FR-A0403)')],
            [EU_MTG],
        ),
        'search': ['Montagny', 'Montagny AOC'],
    },
    'fr-pouilly-loche': {
        'year': None,
        'history': (
            'Pouilly-Loché is a small white village AOC in the southern Mâconnais bordering Pouilly-Fuissé and Pouilly-Vinzelles. Initially recognised by decree on 27 April 1940 (EU PDO-FR-A0652), it produces dry white Chardonnay on east-facing clay-limestone slopes.',
            [(1940, 'Recognised as an AOC by decree of 27 April 1940 (EU PDO-FR-A0652)')],
            [EU_PLH],
        ),
        'search': ['Pouilly-Loché', 'Pouilly-Loche', 'Pouilly Loche'],
    },
    'fr-pouilly-vinzelles': {
        'year': None,
        'history': (
            'Pouilly-Vinzelles is a white village AOC in the southern Mâconnais immediately north of Pouilly-Loché and east of Pouilly-Fuissé. Initially recognised by decree on 27 April 1940 (EU PDO-FR-A0936), it yields rounded, mineral dry white Chardonnay.',
            [(1940, 'Recognised as an AOC by decree of 27 April 1940 (EU PDO-FR-A0936)')],
            [EU_PVZ],
        ),
        'search': ['Pouilly-Vinzelles', 'Pouilly Vinzelles'],
    },
    'fr-vire-clesse': {
        'year': None,
        'history': (
            'Viré-Clessé is a white village AOC in the eastern Mâconnais uniting Viré, Clessé, Laizé and Montbellet above the Saône valley. Recognised by decree on 26 February 1999 (EU PDO-FR-A0661), it produces floral, dry white Chardonnay on limestone and marl slopes.',
            [(1999, 'Recognised as an AOC by decree of 26 February 1999 (EU PDO-FR-A0661)')],
            [EU_VCL],
        ),
        'search': ['Viré-Clessé', 'Vire-Clesse', 'Vire Clesse'],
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
    for rid, x in FR_BGV.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in FR_BGV.items():
        apply(rid, x)
    search_names()
    print(len(FR_BGV), 'regions')
