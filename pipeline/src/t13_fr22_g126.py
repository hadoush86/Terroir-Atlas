"""Tier 13, France DGC Pack 25 (Monthélie), group 126 (28 Dec 2026): 15 named premier cru climats (2,728 curated total).

Parent: fr-monthelie. Generic premier cru entry fr-monthelie-premier-cru is excluded as a flagged non-guide;
Les Hauts Brins was removed in the 2011 cahier and is deliberately absent.
Run after t13_fr21_g125.py, before build_curated.py. Safe to run again: every value is set, not appended.
All INAO / eAmbrosia records cited here were read on 28 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

ACC = "2026-12-28"
S = lambda u, t, p, tier="official": {"url": u, "title": t, "publisher": p, "accessed": ACC, "tier": tier}

CDC_MTH = S(
    "https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/5676",
    "Cahier des charges de l’AOC Monthélie (homologué par décret n° 2011-1827 du 7 décembre 2011, JORF 8 décembre 2011, PDO-FR-A0654)",
    "INAO / Ministère de l’Agriculture, via European Commission eAmbrosia",
)
INAO_MTH = S(
    "https://www.inao.gouv.fr/node/2783/printable/print",
    "Fiche produit INAO : Monthélie premier cru (15 lieux-dits classés premier cru, commune de Monthélie)",
    "Institut national de l’origine et de la qualité (INAO)",
)

# (region_id, climat_name, name_local) — all 15 permit still white or red (cahier III)
CLIMATS = [
    ('fr-monthelie-premier-cru-clos-des-toisieres', 'Clos des Toisières', 'Monthélie premier cru Clos des Toisières'),
    ('fr-monthelie-premier-cru-la-taupine', 'La Taupine', 'Monthélie premier cru La Taupine'),
    ('fr-monthelie-premier-cru-le-cas-rougeot', 'Le Cas Rougeot', 'Monthélie premier cru Le Cas Rougeot'),
    ('fr-monthelie-premier-cru-le-chateau-gaillard', 'Le Château Gaillard', 'Monthélie premier cru Le Château Gaillard'),
    ('fr-monthelie-premier-cru-le-clos-gauthey', 'Le Clos Gauthey', 'Monthélie premier cru Le Clos Gauthey'),
    ('fr-monthelie-premier-cru-le-clou-des-chenes', 'Le Clou des Chênes', 'Monthélie premier cru Le Clou des Chênes'),
    ('fr-monthelie-premier-cru-le-meix-bataille', 'Le Meix Bataille', 'Monthélie premier cru Le Meix Bataille'),
    ('fr-monthelie-premier-cru-le-village', 'Le Village', 'Monthélie premier cru Le Village'),
    ('fr-monthelie-premier-cru-les-barbieres', 'Les Barbières', 'Monthélie premier cru Les Barbières'),
    ('fr-monthelie-premier-cru-les-champs-fulliots', 'Les Champs Fulliots', 'Monthélie premier cru Les Champs Fulliots'),
    ('fr-monthelie-premier-cru-les-clous', 'Les Clous', 'Monthélie premier cru Les Clous'),
    ('fr-monthelie-premier-cru-les-duresses', 'Les Duresses', 'Monthélie premier cru Les Duresses'),
    ('fr-monthelie-premier-cru-les-riottes', 'Les Riottes', 'Monthélie premier cru Les Riottes'),
    ('fr-monthelie-premier-cru-les-vignes-rondes', 'Les Vignes Rondes', 'Monthélie premier cru Les Vignes Rondes'),
    ('fr-monthelie-premier-cru-sur-la-velle', 'Sur la Velle', 'Monthélie premier cru Sur la Velle'),
]

# Collisions: Le Village -> Volnay/Pommard/Morey-Saint-Denis; Les Duresses -> Auxey-Duresses
SKIP_BARE = {
    'fr-monthelie-premier-cru-le-village',
    'fr-monthelie-premier-cru-les-duresses',
}

EXTRA_ALIASES = {
    'fr-monthelie-premier-cru-le-chateau-gaillard': [
        'Monthélie Château Gaillard',
        'Monthélie 1er Cru Château Gaillard',
    ],
    'fr-monthelie-premier-cru-le-clou-des-chenes': [
        'Clou des Chênes',
        'Monthélie Clou des Chênes',
        'Monthélie 1er Cru Clou des Chênes',
    ],
    'fr-monthelie-premier-cru-le-meix-bataille': [
        'Monthélie Meix Bataille',
        'Monthélie 1er Cru Meix Bataille',
    ],
    'fr-monthelie-premier-cru-les-champs-fulliots': [
        'Champs Fulliot',
        'Les Champs Fulliot',
        'Monthélie Champs Fulliot',
        'Monthélie 1er Cru Champs Fulliot',
        'Monthélie Les Champs Fulliot',
    ],
    'fr-monthelie-premier-cru-les-duresses': [
        'Monthélie Duresses',
        'Monthélie 1er Cru Duresses',
    ],
}


def apply_parent():
    p = 'data/regions/fr-monthelie.json'
    d = load(p)
    d['classification']['year_created'] = {
        'value': 1937,
        'note': (
            'AOC Monthélie recognised by decree of 31 July 1937; general parcel area approved by INAO 15 September '
            '1983 and premier cru parcel area approved 9–10 November 2005; cahier des charges homologated by '
            'Décret n° 2011-1827 of 7 December 2011 (JORF 8 December 2011).'
        ),
    }
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')


def apply_climat(rid, climat, local_name):
    p = f'data/regions/{rid}.json'
    d = load(p)
    d['classification']['year_created'] = {
        'value': None,
        'note': (
            'AOC Monthélie recognised 31 July 1937; general parcel area approved by INAO 15 September 1983 and '
            'premier cru parcel area approved 9–10 November 2005 (cahier IV); current cahier des charges '
            'homologated by Décret n° 2011-1827 of 7 December 2011 (JORF 8 December 2011). Individual climat '
            'decree date is not stated separately in the checked documents.'
        ),
    }
    d['grapes']['note'] = (
        'Still white or red permitted (cahier III, no per-climat colour restriction). White (Décret n° 2011-1827, '
        'cahier V): Chardonnay B and Pinot Blanc B. Red: Pinot Noir N principal, with Chardonnay B, Pinot Blanc B, '
        'and Pinot Gris G accessory in mixed plantings only (≤15% per parcel).'
    )
    d['grapes']['sources'] = [CDC_MTH, INAO_MTH]
    d['history'] = {
        'text': (
            f'{local_name} is one of 15 classified premier cru climats (dénomination géographique complémentaire) '
            'within AOC Monthélie (Côte de Beaune, Côte-d’Or, Burgundy). AOC Monthélie was initially recognised by '
            'decree of 31 July 1937; the delimited general parcel area was approved by INAO on 15 September 1983, '
            'the premier cru parcel area on 9–10 November 2005, and the current cahier des charges was homologated '
            'by Décret n° 2011-1827 of 7 December 2011 (JORF 8 December 2011). Still white and red wines are '
            'permitted with no per-climat colour restriction.'
        ),
        'key_dates': [
            {'year': 1937, 'event': 'AOC Monthélie initially recognised (decree of 31 July 1937)'},
            {'year': 1983, 'event': 'Delimited general parcel area approved by INAO (15 September 1983)'},
            {'year': 2005, 'event': 'Premier cru parcel area approved by INAO (9–10 November 2005)'},
            {'year': 2011, 'event': 'Cahier des charges homologated by Décret n° 2011-1827 (7 December 2011, JORF 8 December 2011)'},
        ],
        'sources': [CDC_MTH, INAO_MTH],
    }
    d['completeness']['missing'] = [
        m for m in d['completeness']['missing'] if m in ('boundary', 'hierarchy')
    ] + ['sommelier layer', 'soil units from an official soil map']
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')


def search_names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, climat, local_name in CLIMATS:
        e = by['region', rid]
        cands = [
            local_name,
            f'Monthélie 1er Cru {climat}',
            f'Monthélie Premier Cru {climat}',
            f'Monthélie {climat}',
        ]
        if rid not in SKIP_BARE:
            cands.append(climat)
        cands += EXTRA_ALIASES.get(rid, [])
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in cands) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    apply_parent()
    for rid, climat, local_name in CLIMATS:
        apply_climat(rid, climat, local_name)
    search_names()
    print(len(CLIMATS), 'regions')
