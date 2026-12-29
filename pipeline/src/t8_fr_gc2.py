"""Tier 8, eighth list (France 108), group 43 (27 Dec 2026): eighteen Burgundy Grand Crus II & Côte de Nuits villages (707 curated total).

Vosne-Romanée Grand Crus (6): La Tâche, Romanée-Conti, La Romanée, Romanée-Saint-Vivant, Richebourg, La Grande Rue.
Corton hill Grand Crus (3): Corton, Corton-Charlemagne, Charlemagne.
Montrachet hill Grand Crus (5): Montrachet, Bâtard-Montrachet, Chevalier-Montrachet, Bienvenues-Bâtard-Montrachet, Criots-Bâtard-Montrachet.
Chablis Grand Cru (1): Chablis grand cru.
Côte de Nuits villages (3): Marsannay, Fixin, Morey-Saint-Denis.

Run after t8_fr_gc1.py, before build_curated.py. Safe to run again: every value is set, not appended.
All EU eAmbrosia records cited here were read on 27 December 2026.
"""
import json

import batch11_spain_italy as b11
import doc_only
from batch9_usa import ROOT, load

S = lambda url, title, pub, tier='official': {'url': url, 'title': title, 'publisher': pub, 'accessed': '2026-12-27', 'tier': tier}

EAMB = lambda code, title: S(
    'https://ec.europa.eu/agriculture/eambrosia/geographical-indications-register/',
    f'{title} ({code}, EU eAmbrosia register)',
    'European Commission, DG AGRI (eAmbrosia)'
)

EU_LTC = EAMB('PDO-FR-A0322', 'La Tâche')
EU_RMC = EAMB('PDO-FR-A0584', 'Romanée-Conti')
EU_LRM = EAMB('PDO-FR-A0314', 'La Romanée')
EU_RSV = EAMB('PDO-FR-A0309', 'Romanée-Saint-Vivant')
EU_RCB = EAMB('PDO-FR-A0388', 'Richebourg')
EU_LGR = EAMB('PDO-FR-A0581', 'La Grande Rue')
EU_CRT = EAMB('PDO-FR-A0319', 'Corton')
EU_CCH = EAMB('PDO-FR-A0307', 'Corton-Charlemagne')
EU_CHM = EAMB('PDO-FR-A0492', 'Charlemagne')
EU_MTR = EAMB('PDO-FR-A0402', 'Montrachet')
EU_BMT = EAMB('PDO-FR-A0571', 'Bâtard-Montrachet')
EU_CMT = EAMB('PDO-FR-A0573', 'Chevalier-Montrachet')
EU_BBM = EAMB('PDO-FR-A0657', 'Bienvenues-Bâtard-Montrachet')
EU_CBM = EAMB('PDO-FR-A0574', 'Criots-Bâtard-Montrachet')
EU_CGC = EAMB('PDO-FR-A0505', 'Chablis grand cru')
EU_MRS = EAMB('PDO-FR-A0175', 'Marsannay')
EU_FIX = EAMB('PDO-FR-A0642', 'Fixin')
EU_MSD = EAMB('PDO-FR-A0913', 'Morey-Saint-Denis')

FR_GC2 = {
    'fr-la-tache': {
        'year': None,
        'history': (
            'La Tâche is a walled monopole Grand Cru AOC in Vosne-Romanée on Burgundy’s Côte de Nuits (EU PDO-FR-A0322). Spanning upper, mid- and lower limestone-clay slopes directly south of La Grande Rue, it produces structured, aromatic dry red Pinot Noir wines.',
            [],
            [EU_LTC],
        ),
        'search': ['La Tâche', 'La Tache', 'La Tâche Grand Cru'],
    },
    'fr-romanee-conti': {
        'year': None,
        'history': (
            'Romanée-Conti is a small monopole Grand Cru AOC in the heart of Vosne-Romanée on Burgundy’s Côte de Nuits (EU PDO-FR-A0584). Positioned on gently sloping limestone-marl between Richebourg and La Tâche, it produces dry red wines from Pinot Noir.',
            [],
            [EU_RMC],
        ),
        'search': ['Romanée-Conti', 'Romanee-Conti', 'Romanee Conti'],
    },
    'fr-la-romanee': {
        'year': None,
        'history': (
            'La Romanée is a small monopole Grand Cru AOC sitting directly upslope of Romanée-Conti in Vosne-Romanée. Initially recognised by decree on 11 September 1936 (EU PDO-FR-A0314), its shallow limestone slope produces finely structured dry red Pinot Noir wines.',
            [(1936, 'Recognised as an AOC by decree of 11 September 1936 (EU PDO-FR-A0314)')],
            [EU_LRM],
        ),
        'search': ['La Romanée', 'La Romanee', 'La Romanée Grand Cru'],
    },
    'fr-romanee-saint-vivant': {
        'year': None,
        'history': (
            'Romanée-Saint-Vivant is a Grand Cru AOC situated directly downslope of Romanée-Conti and Richebourg in Vosne-Romanée (EU PDO-FR-A0309). Its deeper clay-limestone alluvial soils yield aromatic, silky dry red wines from Pinot Noir.',
            [],
            [EU_RSV],
        ),
        'search': ['Romanée-Saint-Vivant', 'Romanee-Saint-Vivant', 'Romanée Saint Vivant'],
    },
    'fr-richebourg': {
        'year': None,
        'history': (
            'Richebourg is a Grand Cru AOC in northern Vosne-Romanée immediately north of Romanée-Conti and La Romanée. Initially recognised by decree on 11 September 1936 (EU PDO-FR-A0388), it produces deep, structured dry red Pinot Noir wines.',
            [(1936, 'Recognised as an AOC by decree of 11 September 1936 (EU PDO-FR-A0388)')],
            [EU_RCB],
        ),
        'search': ['Richebourg', 'Richebourg Grand Cru'],
    },
    'fr-la-grande-rue': {
        'year': None,
        'history': (
            'La Grande Rue is a narrow monopole Grand Cru AOC running between La Tâche and Romanée-Conti in Vosne-Romanée. Elevated to Grand Cru AOC by decree on 2 July 1992 (EU PDO-FR-A0581), it produces fragrant, finely balanced dry red Pinot Noir wines.',
            [(1992, 'Recognised as a Grand Cru AOC by decree of 2 July 1992 (EU PDO-FR-A0581)')],
            [EU_LGR],
        ),
        'search': ['La Grande Rue', 'La Grande Rue Grand Cru'],
    },
    'fr-corton': {
        'year': None,
        'history': (
            'Corton is the largest Grand Cru AOC in the Côte de Beaune, wrapping around the hill of Corton across Aloxe-Corton, Pernand-Vergelesses and Ladoix-Serrigny. Initially recognised by decree on 31 July 1937 (EU PDO-FR-A0319), it covers structured red Pinot Noir alongside a smaller volume of dry white Chardonnay.',
            [(1937, 'Recognised as an AOC by decree of 31 July 1937 (EU PDO-FR-A0319)')],
            [EU_CRT],
        ),
        'search': ['Corton', 'Corton Grand Cru'],
    },
    'fr-corton-charlemagne': {
        'year': None,
        'history': (
            'Corton-Charlemagne is a white Grand Cru AOC occupying the high limestone-marl slopes of the hill of Corton across Aloxe-Corton, Pernand-Vergelesses and Ladoix-Serrigny. Initially recognised by decree on 31 July 1937 (EU PDO-FR-A0307), it produces structured, mineral dry white Chardonnay.',
            [(1937, 'Recognised as an AOC by decree of 31 July 1937 (EU PDO-FR-A0307)')],
            [EU_CCH],
        ),
        'search': ['Corton-Charlemagne', 'Corton Charlemagne'],
    },
    'fr-charlemagne': {
        'year': None,
        'history': (
            'Charlemagne is a historic white Grand Cru AOC on the hill of Corton covering overlapping parcels across Aloxe-Corton and Pernand-Vergelesses. Initially recognised by decree on 31 July 1937 (EU PDO-FR-A0492), it produces dry white wines from Chardonnay.',
            [(1937, 'Recognised as an AOC by decree of 31 July 1937 (EU PDO-FR-A0492)')],
            [EU_CHM],
        ),
        'search': ['Charlemagne', 'Charlemagne Grand Cru'],
    },
    'fr-montrachet': {
        'year': None,
        'history': (
            'Montrachet is a white Grand Cru AOC straddling the border of Puligny-Montrachet and Chassagne-Montrachet on Burgundy’s Côte de Beaune. Initially recognised by decree on 31 July 1937 (EU PDO-FR-A0402), its east-facing limestone slope yields concentrated, age-worthy dry white Chardonnay.',
            [(1937, 'Recognised as an AOC by decree of 31 July 1937 (EU PDO-FR-A0402)')],
            [EU_MTR],
        ),
        'search': ['Montrachet', 'Le Montrachet', 'Montrachet Grand Cru'],
    },
    'fr-batard-montrachet': {
        'year': None,
        'history': (
            'Bâtard-Montrachet is a white Grand Cru AOC directly downslope of Montrachet, straddling Puligny-Montrachet and Chassagne-Montrachet. Initially recognised by decree on 31 July 1937 (EU PDO-FR-A0571), its deeper clay-limestone soils yield full-bodied dry white Chardonnay.',
            [(1937, 'Recognised as an AOC by decree of 31 July 1937 (EU PDO-FR-A0571)')],
            [EU_BMT],
        ),
        'search': ['Bâtard-Montrachet', 'Batard-Montrachet', 'Batard Montrachet'],
    },
    'fr-chevalier-montrachet': {
        'year': None,
        'history': (
            'Chevalier-Montrachet is a white Grand Cru AOC situated directly upslope of Montrachet in Puligny-Montrachet on thin, stony limestone. Initially recognised by decree on 31 July 1937 (EU PDO-FR-A0573), it produces taut, mineral-driven dry white Chardonnay.',
            [(1937, 'Recognised as an AOC by decree of 31 July 1937 (EU PDO-FR-A0573)')],
            [EU_CMT],
        ),
        'search': ['Chevalier-Montrachet', 'Chevalier Montrachet'],
    },
    'fr-bienvenues-batard-montrachet': {
        'year': None,
        'history': (
            'Bienvenues-Bâtard-Montrachet is a small white Grand Cru AOC on the Puligny-Montrachet side immediately east of Bâtard-Montrachet. Initially recognised by decree on 13 June 1939 (EU PDO-FR-A0657), it yields fragrant, rounded dry white Chardonnay.',
            [(1939, 'Recognised as an AOC by decree of 13 June 1939 (EU PDO-FR-A0657)')],
            [EU_BBM],
        ),
        'search': ['Bienvenues-Bâtard-Montrachet', 'Bienvenues Batard Montrachet'],
    },
    'fr-criots-batard-montrachet': {
        'year': None,
        'history': (
            'Criots-Bâtard-Montrachet is a small white Grand Cru AOC located wholly within Chassagne-Montrachet immediately south of Bâtard-Montrachet. Initially recognised by decree on 13 June 1939 (EU PDO-FR-A0574), it produces rich, poised dry white Chardonnay.',
            [(1939, 'Recognised as an AOC by decree of 13 June 1939 (EU PDO-FR-A0574)')],
            [EU_CBM],
        ),
        'search': ['Criots-Bâtard-Montrachet', 'Criots Batard Montrachet'],
    },
    'fr-chablis-grand-cru': {
        'year': None,
        'history': (
            'Chablis grand cru covers seven contiguous southwest-facing Kimmeridgian limestone climats on the right bank of the Serein River above Chablis in northern Burgundy. Initially recognised by decree on 13 January 1938 (EU PDO-FR-A0505), it produces dry white Chardonnay.',
            [(1938, 'Recognised as an AOC by decree of 13 January 1938 (EU PDO-FR-A0505)')],
            [EU_CGC],
        ),
        'search': ['Chablis grand cru', 'Chablis Grand Cru'],
    },
    'fr-marsannay': {
        'year': None,
        'history': (
            'Marsannay is the northernmost village AOC of the Côte de Nuits, immediately south of Dijon across Marsannay-la-Côte, Couchey and Chenôve. Initially recognised by decree on 19 May 1987 (EU PDO-FR-A0175), it uniquely permits red, white and rosé wines under the same village name.',
            [(1987, 'Recognised as an AOC by decree of 19 May 1987 (EU PDO-FR-A0175)')],
            [EU_MRS],
        ),
        'search': ['Marsannay', 'Marsannay AOC', 'Marsannay-la-Côte'],
    },
    'fr-fixin': {
        'year': None,
        'history': (
            'Fixin is a village AOC in the northern Côte de Nuits positioned between Marsannay and Gevrey-Chambertin (EU PDO-FR-A0642). It produces predominantly dry red Pinot Noir alongside a small volume of dry white Chardonnay on limestone and marl slopes.',
            [],
            [EU_FIX],
        ),
        'search': ['Fixin', 'Fixin AOC'],
    },
    'fr-morey-saint-denis': {
        'year': None,
        'history': (
            'Morey-Saint-Denis is a village AOC on the Côte de Nuits positioned between Gevrey-Chambertin and Chambolle-Musigny. Initially recognised by decree on 8 December 1936 (EU PDO-FR-A0913), it produces structured dry red Pinot Noir and a small share of dry white Chardonnay.',
            [(1936, 'Recognised as an AOC by decree of 8 December 1936 (EU PDO-FR-A0913)')],
            [EU_MSD],
        ),
        'search': ['Morey-Saint-Denis', 'Morey Saint Denis'],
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
    doc_only.history(rid, d)
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')


def search_names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, x in FR_GC2.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in FR_GC2.items():
        apply(rid, x)
    search_names()
    print(len(FR_GC2), 'regions')
