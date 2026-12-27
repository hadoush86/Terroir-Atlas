"""Tier 9, ninth list (France 132), group 49 (27 Dec 2026): twenty-two Loire Valley & Centre AOCs/crus (821 curated total).

Run after t9_fr_g48.py, before build_curated.py. Safe to run again: every value is set, not appended.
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

INAO_MSM = S(
    'https://www.inao.gouv.fr/',
    'Muscadet Sèvre et Maine complementary geographical denominations (INAO specification)',
    'INAO'
)

EU_ANB = EAMB('PDO-FR-A0259', 'Anjou Brissac')
EU_ACL = EAMB('PDO-FR-A0405', 'Anjou-Coteaux de la Loire')
EU_ANV = EAMB('PDO-FR-A0493', 'Anjou Villages')
EU_CDA = EAMB('PDO-FR-A1005', "Cabernet d'Anjou")
EU_CDS = EAMB('PDO-FR-A0257', 'Cabernet de Saumur')
EU_CHM = EAMB('PDO-FR-A0154', 'Châteaumeillant')
EU_CAN = EAMB('PDO-FR-A0928', "Coteaux d'Ancenis")
EU_CAUB = EAMB('PDO-FR-A0149', "Coteaux de l'Aubance")
EU_CSA = EAMB('PDO-FR-A0179', 'Coteaux de Saumur')
EU_CVE = EAMB('PDO-FR-A0166', 'Coteaux du Vendômois')
EU_HPO = EAMB('PDO-FR-A0726', 'Haut-Poitou')
EU_MCL = EAMB('PDO-FR-A0495', 'Muscadet Coteaux de la Loire')
EU_ORL = EAMB('PDO-FR-A0303', 'Orléans')
EU_ORC = EAMB('PDO-FR-A0400', 'Orléans-Cléry')
EU_PSL = EAMB('PDO-FR-A0825', 'Pouilly-sur-Loire')
EU_RDA = EAMB('PDO-FR-A1007', "Rosé d'Anjou")
EU_RDL = EAMB('PDO-FR-A0150', 'Rosé de Loire')
EU_TNJ = EAMB('PDO-FR-A0594', 'Touraine Noble Joué')
EU_VAL = EAMB('PDO-FR-A0320', 'Valençay')

FR_G49 = {
    'fr-anjou-brissac': {
        'year': None,
        'history': (
            'Anjou Brissac (formerly Anjou-Villages Brissac) is a red-only Anjou AOC south of Angers around Brissac-Quincé. Initially recognised by decree on 17 February 1998 (EU PDO-FR-A0259), it produces structured dry reds from Cabernet Franc and Cabernet Sauvignon.',
            [(1998, 'Recognised as an AOC by decree of 17 February 1998 (EU PDO-FR-A0259)')],
            [EU_ANB],
        ),
        'search': ['Anjou Brissac', 'Anjou-Villages Brissac', 'Anjou Villages Brissac'],
    },
    'fr-anjou-coteaux-de-la-loire': {
        'year': (1946, 'AOC initially recognised by decree of 26 August 1946.', EU_ACL),
        'history': (
            'Anjou-Coteaux de la Loire is a sweet white-only AOC along steep schist slopes of the Loire River west of Angers. Initially recognised by decree on 26 August 1946 (EU PDO-FR-A0405), it produces late-harvest and botrytised Chenin Blanc.',
            [(1946, 'Recognised as an AOC by decree of 26 August 1946 (EU PDO-FR-A0405)')],
            [EU_ACL],
        ),
        'search': ['Anjou-Coteaux de la Loire', 'Anjou Coteaux de la Loire'],
    },
    'fr-anjou-villages': {
        'year': None,
        'history': (
            'Anjou Villages is a red-only Loire Valley AOC covering selected communes across Anjou on schist and limestone soils. Initially recognised by decree on 14 November 1991 (EU PDO-FR-A0493), it produces dry red blends of Cabernet Franc and Cabernet Sauvignon.',
            [(1991, 'Recognised as an AOC by decree of 14 November 1991 (EU PDO-FR-A0493)')],
            [EU_ANV],
        ),
        'search': ['Anjou Villages', 'Anjou-Villages'],
    },
    'fr-cabernet-d-anjou': {
        'year': None,
        'history': (
            'Cabernet d’Anjou is a rosé-only Anjou AOC spanning Maine-et-Loire, Deux-Sèvres and Vienne. Initially recognised by decree on 9 May 1964 (EU PDO-FR-A1005), it produces aromatic, off-dry rosés from Cabernet Franc and Cabernet Sauvignon.',
            [(1964, 'Recognised as an AOC by decree of 9 May 1964 (EU PDO-FR-A1005)')],
            [EU_CDA],
        ),
        'search': ["Cabernet d'Anjou", 'Cabernet d Anjou', 'Cabernet d’Anjou'],
    },
    'fr-cabernet-de-saumur': {
        'year': (1964, 'AOC initially recognised by decree of 9 May 1964.', EU_CDS),
        'history': (
            'Cabernet de Saumur is a rosé-only AOC overlapping the Saumur area of the middle Loire Valley. Initially recognised by decree on 9 May 1964 (EU PDO-FR-A0257), it produces dry-to-off-dry rosés from Cabernet Franc and Cabernet Sauvignon.',
            [(1964, 'Recognised as an AOC by decree of 9 May 1964 (EU PDO-FR-A0257)')],
            [EU_CDS],
        ),
        'search': ['Cabernet de Saumur', 'Cabernet-de-Saumur'],
    },
    'fr-chateaumeillant': {
        'year': (1965, 'Initially recognised on 18 February 1965 (INAO).', EU_CHM),
        'history': (
            'Châteaumeillant is a southern Centre-Loire AOC straddling the Cher and Indre departments south of Bourges. Initially recognised on 18 February 1965 (EU PDO-FR-A0154), it produces Gamay- and Pinot Noir-based reds and pale vin gris rosés.',
            [(1965, 'Recognised (INAO; EU PDO-FR-A0154)')],
            [EU_CHM],
        ),
        'search': ['Châteaumeillant', 'Chateaumeillant'],
    },
    'fr-coteaux-d-ancenis': {
        'year': (1973, 'Initially recognised on 27 August 1973 (INAO).', EU_CAN),
        'history': (
            'Coteaux d’Ancenis is a Pays Nantais AOC along the Loire River east of Nantes. Initially recognised on 27 August 1973 (EU PDO-FR-A0928), it produces single-variety wines chiefly from Gamay, Cabernet Franc, Malvoisie (Pinot Gris) and Chenin Blanc.',
            [(1973, 'Recognised (INAO; EU PDO-FR-A0928)')],
            [EU_CAN],
        ),
        'search': ["Coteaux d'Ancenis", 'Coteaux d Ancenis', 'Coteaux d’Ancenis'],
    },
    'fr-coteaux-de-l-aubance': {
        'year': None,
        'history': (
            'Coteaux de l’Aubance is a sweet white-only Anjou AOC along the Aubance tributary south of Angers (EU PDO-FR-A0149). Set on schist and slate hillsides, it produces late-harvest and botrytised Chenin Blanc wines.',
            [],
            [EU_CAUB],
        ),
        'search': ["Coteaux de l'Aubance", 'Coteaux de l Aubance', 'Coteaux de l’Aubance'],
    },
    'fr-coteaux-de-saumur': {
        'year': None,
        'history': (
            'Coteaux de Saumur is a sweet white-only AOC along tuffeau limestone slopes of the Saumur region in the middle Loire. Initially recognised by decree on 21 April 1962 (EU PDO-FR-A0179), it produces late-harvest and botrytised Chenin Blanc.',
            [(1962, 'Recognised as an AOC by decree of 21 April 1962 (EU PDO-FR-A0179)')],
            [EU_CSA],
        ),
        'search': ['Coteaux de Saumur', 'Coteaux-de-Saumur'],
    },
    'fr-coteaux-du-vendomois': {
        'year': None,
        'history': (
            'Coteaux du Vendômois is a Loir Valley AOC surrounding Vendôme in the Loir-et-Cher department. Initially recognised by decree on 2 May 2001 (EU PDO-FR-A0166), it is noted for Pineau d’Aunis reds and vin gris alongside Chenin Blanc whites.',
            [(2001, 'Recognised as an AOC by decree of 2 May 2001 (EU PDO-FR-A0166)')],
            [EU_CVE],
        ),
        'search': ['Coteaux du Vendômois', 'Coteaux du Vendomois'],
    },
    'fr-haut-poitou': {
        'year': None,
        'history': (
            'Haut-Poitou is a southern Loire Valley AOC spanning clay-limestone plains and slopes around Poitiers in the Vienne department (EU PDO-FR-A0726). It produces crisp Sauvignon Blanc and Chardonnay whites alongside Cabernet Franc-, Gamay- and Pinot Noir-based reds and rosés.',
            [],
            [EU_HPO],
        ),
        'search': ['Haut-Poitou', 'Haut Poitou'],
    },
    'fr-muscadet-coteaux-de-la-loire': {
        'year': None,
        'history': (
            'Muscadet Coteaux de la Loire is a white-only Pays Nantais AOC lining both banks of the Loire east of Nantes. Initially recognised by decree on 14 November 1936 (EU PDO-FR-A0495), it produces dry wines exclusively from Melon de Bourgogne.',
            [(1936, 'Recognised as an AOC by decree of 14 November 1936 (EU PDO-FR-A0495)')],
            [EU_MCL],
        ),
        'search': ['Muscadet Coteaux de la Loire', 'Muscadet-Coteaux de la Loire'],
    },
    'fr-orleans': {
        'year': None,
        'history': (
            'Orléans is a central-Loire AOC along the Loire bend near Orléans in the Loiret department. Initially recognised by decree on 23 November 2006 (EU PDO-FR-A0303), it produces Chardonnay whites and Pinot Meunier–Pinot Noir reds and rosés.',
            [(2006, 'Recognised as an AOC by decree of 23 November 2006 (EU PDO-FR-A0303)')],
            [EU_ORL],
        ),
        'search': ['Orléans', 'Orleans', 'Orléans AOC'],
    },
    'fr-orleans-clery': {
        'year': None,
        'history': (
            'Orléans-Cléry is a red-only AOC on sandy-gravel and clay-limestone left-bank parcels near Cléry-Saint-André south of Orléans. Initially recognised by decree on 23 November 2006 (EU PDO-FR-A0400), it is made exclusively from Cabernet Franc.',
            [(2006, 'Recognised as an AOC by decree of 23 November 2006 (EU PDO-FR-A0400)')],
            [EU_ORC],
        ),
        'search': ['Orléans-Cléry', 'Orleans Clery', 'Orléans Cléry'],
    },
    'fr-pouilly-sur-loire': {
        'year': None,
        'history': (
            'Pouilly-sur-Loire is a white-only Centre-Loire AOC overlapping the Pouilly-Fumé area on the right bank of the Loire in the Nièvre department. Initially recognised by decree on 31 July 1937 (EU PDO-FR-A0825), it produces crisp, light dry whites from Chasselas.',
            [(1937, 'Recognised as an AOC by decree of 31 July 1937 (EU PDO-FR-A0825)')],
            [EU_PSL],
        ),
        'search': ['Pouilly-sur-Loire', 'Pouilly sur Loire'],
    },
    'fr-rose-d-anjou': {
        'year': None,
        'history': (
            'Rosé d’Anjou is a rosé-only Anjou AOC producing gently off-dry wines across Maine-et-Loire, Deux-Sèvres and Vienne. Initially recognised by decree on 9 May 1964 (EU PDO-FR-A1007), it is led by Grolleau blended with Cabernet Franc, Cabernet Sauvignon and Gamay.',
            [(1964, 'Recognised as an AOC by decree of 9 May 1964 (EU PDO-FR-A1007)')],
            [EU_RDA],
        ),
        'search': ["Rosé d'Anjou", 'Rose d Anjou', 'Rosé d’Anjou'],
    },
    'fr-rose-de-loire': {
        'year': None,
        'history': (
            'Rosé de Loire is a dry rosé-only AOC spanning Anjou, Saumur and Touraine along the middle Loire Valley. Initially recognised by decree on 4 September 1974 (EU PDO-FR-A0150), it is blended from Cabernet Franc, Cabernet Sauvignon, Gamay, Grolleau and Pineau d’Aunis.',
            [(1974, 'Recognised as an AOC by decree of 4 September 1974 (EU PDO-FR-A0150)')],
            [EU_RDL],
        ),
        'search': ['Rosé de Loire', 'Rose de Loire'],
    },
    'fr-touraine-noble-joue': {
        'year': None,
        'history': (
            'Touraine Noble Joué is a pale rosé (vin gris) AOC south of Tours between the Cher and Indre rivers. Initially recognised by decree on 19 April 2001 (EU PDO-FR-A0594), it is blended from Pinot Meunier, Pinot Noir and Pinot Gris.',
            [(2001, 'Recognised as an AOC by decree of 19 April 2001 (EU PDO-FR-A0594)')],
            [EU_TNJ],
        ),
        'search': ['Touraine Noble Joué', 'Touraine Noble Joue', 'Noble Joué'],
    },
    'fr-valencay': {
        'year': None,
        'history': (
            'Valençay is a Centre-Loire AOC spanning limestone and flint-clay hills south of the Cher River in the Indre department (EU PDO-FR-A0320). It produces Sauvignon Blanc-led whites and Gamay–Pinot Noir–Malbec reds and rosés.',
            [],
            [EU_VAL],
        ),
        'search': ['Valençay', 'Valencay'],
    },
    'fr-muscadet-sevre-et-maine-clisson': {
        'year': None,
        'history': (
            'Muscadet Sèvre et Maine Clisson is a complementary geographical denomination (communal cru) within Muscadet Sèvre et Maine on granite subsoils south of Nantes (INAO specification). It produces dry, extended-lees-aged Melon de Bourgogne.',
            [],
            [INAO_MSM],
        ),
        'search': ['Muscadet Sèvre et Maine Clisson', 'Clisson'],
    },
    'fr-muscadet-sevre-et-maine-gorges': {
        'year': None,
        'history': (
            'Muscadet Sèvre et Maine Gorges is a complementary geographical denomination (communal cru) within Muscadet Sèvre et Maine on gabbro rock subsoils southeast of Nantes (INAO specification). It produces dry, extended-lees-aged Melon de Bourgogne.',
            [],
            [INAO_MSM],
        ),
        'search': ['Muscadet Sèvre et Maine Gorges', 'Gorges'],
    },
    'fr-muscadet-sevre-et-maine-le-pallet': {
        'year': None,
        'history': (
            'Muscadet Sèvre et Maine Le Pallet is a complementary geographical denomination (communal cru) within Muscadet Sèvre et Maine on gneiss and gabbro subsoils southeast of Nantes (INAO specification). It produces dry, extended-lees-aged Melon de Bourgogne.',
            [],
            [INAO_MSM],
        ),
        'search': ['Muscadet Sèvre et Maine Le Pallet', 'Le Pallet'],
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
    for rid, x in FR_G49.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


WINE_NOTES = {
    'fr-coteaux-de-l-aubance': 'From the InterLoire directory (no publication year given; accessed 2026-12-13).',
    'fr-pouilly-sur-loire': 'From the BIVC directory (no publication year given; accessed 2026-12-13).',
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
    for rid, x in FR_G49.items():
        apply(rid, x)
    wine_notes()
    search_names()
    print(len(FR_G49), 'regions')
