"""Tier 13, France DGC Pack 24 (Puligny-Montrachet), group 125 (28 Dec 2026): 17 named premier cru climats (2,713 curated total).

Parent: fr-puligny-montrachet. Non-climat entries fr-puligny-montrachet-premier-cru (generic level) and
fr-puligny-montrachet-ou-puligny-montrachet-cote-de-beaune (Côte de Beaune red-only DGC) are excluded as flagged non-guides.
Run after t13_fr20_g124.py, before build_curated.py. Safe to run again: every value is set, not appended.
All INAO / eAmbrosia records cited here were read on 28 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

ACC = "2026-12-28"
S = lambda u, t, p, tier="official": {"url": u, "title": t, "publisher": p, "accessed": ACC, "tier": tier}

CDC_PM = S(
    "https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/4419",
    "Cahier des charges de l’AOC Puligny-Montrachet (homologué par décret n° 2011-1298 du 12 octobre 2011, JORF 14 octobre 2011)",
    "INAO / Ministère de l’Agriculture, via European Commission eAmbrosia",
)

# (region_id, climat_name, name_local, white_only_bool)
CLIMATS = [
    ('fr-puligny-montrachet-premier-cru-champ-canet', 'Champ Canet', 'Puligny-Montrachet premier cru Champ Canet', False),
    ('fr-puligny-montrachet-premier-cru-champ-gain', 'Champ Gain', 'Puligny-Montrachet premier cru Champ Gain', False),
    ('fr-puligny-montrachet-premier-cru-clavaillon', 'Clavaillon', 'Puligny-Montrachet premier cru Clavaillon', False),
    ('fr-puligny-montrachet-premier-cru-clos-de-la-garenne', 'Clos de la Garenne', 'Puligny-Montrachet premier cru Clos de la Garenne', False),
    ('fr-puligny-montrachet-premier-cru-clos-de-la-mouchere', 'Clos de la Mouchère', 'Puligny-Montrachet premier cru Clos de la Mouchère', False),
    ('fr-puligny-montrachet-premier-cru-hameau-de-blagny', 'Hameau de Blagny', 'Puligny-Montrachet premier cru Hameau de Blagny', True),
    ('fr-puligny-montrachet-premier-cru-la-garenne', 'La Garenne', 'Puligny-Montrachet premier cru La Garenne', True),
    ('fr-puligny-montrachet-premier-cru-la-truffiere', 'La Truffière', 'Puligny-Montrachet premier cru La Truffière', False),
    ('fr-puligny-montrachet-premier-cru-le-cailleret', 'Le Cailleret', 'Puligny-Montrachet premier cru Le Cailleret', False),
    ('fr-puligny-montrachet-premier-cru-les-chalumaux', 'Les Chalumaux', 'Puligny-Montrachet premier cru Les Chalumaux', False),
    ('fr-puligny-montrachet-premier-cru-les-combettes', 'Les Combettes', 'Puligny-Montrachet premier cru Les Combettes', False),
    ('fr-puligny-montrachet-premier-cru-les-demoiselles', 'Les Demoiselles', 'Puligny-Montrachet premier cru Les Demoiselles', False),
    ('fr-puligny-montrachet-premier-cru-les-folatieres', 'Les Folatières', 'Puligny-Montrachet premier cru Les Folatières', False),
    ('fr-puligny-montrachet-premier-cru-les-perrieres', 'Les Perrières', 'Puligny-Montrachet premier cru Les Perrières', False),
    ('fr-puligny-montrachet-premier-cru-les-pucelles', 'Les Pucelles', 'Puligny-Montrachet premier cru Les Pucelles', False),
    ('fr-puligny-montrachet-premier-cru-les-referts', 'Les Referts', 'Puligny-Montrachet premier cru Les Referts', False),
    ('fr-puligny-montrachet-premier-cru-sous-le-puits', 'Sous le Puits', 'Puligny-Montrachet premier cru Sous le Puits', True),
]

# Collisions: Les Perrières -> Beaune/Montagny/Nuits-Saint-Georges/Saint-Aubin;
# Hameau de Blagny, La Garenne, Sous le Puits -> shared with Blagny (red) climats
SKIP_BARE = {
    'fr-puligny-montrachet-premier-cru-hameau-de-blagny',
    'fr-puligny-montrachet-premier-cru-la-garenne',
    'fr-puligny-montrachet-premier-cru-les-perrieres',
    'fr-puligny-montrachet-premier-cru-sous-le-puits',
}

EXTRA_ALIASES = {
    'fr-puligny-montrachet-premier-cru-hameau-de-blagny': [
        'Puligny-Montrachet Blagny',
        'Puligny-Montrachet 1er Cru Blagny',
    ],
    'fr-puligny-montrachet-premier-cru-le-cailleret': [
        'Puligny-Montrachet Cailleret',
        'Puligny-Montrachet 1er Cru Cailleret',
        'Puligny-Montrachet Les Caillerets',
    ],
    'fr-puligny-montrachet-premier-cru-les-chalumaux': [
        'Les Chalumeaux',
        'Puligny-Montrachet Les Chalumeaux',
        'Puligny-Montrachet 1er Cru Les Chalumeaux',
        'Puligny-Montrachet premier cru Les Chalumeaux',
    ],
    'fr-puligny-montrachet-premier-cru-les-combettes': [
        'Puligny-Montrachet Combettes',
        'Puligny-Montrachet 1er Cru Combettes',
    ],
    'fr-puligny-montrachet-premier-cru-les-folatieres': [
        'Puligny-Montrachet Folatières',
        'Puligny-Montrachet 1er Cru Folatières',
    ],
    'fr-puligny-montrachet-premier-cru-les-perrieres': [
        'Puligny-Montrachet Perrières',
        'Puligny-Montrachet 1er Cru Perrières',
    ],
    'fr-puligny-montrachet-premier-cru-les-pucelles': [
        'Puligny-Montrachet Pucelles',
        'Puligny-Montrachet 1er Cru Pucelles',
    ],
    'fr-puligny-montrachet-premier-cru-les-referts': [
        'Puligny-Montrachet Referts',
        'Puligny-Montrachet 1er Cru Referts',
    ],
}


def apply_climat(rid, climat, local_name, white_only):
    p = f'data/regions/{rid}.json'
    d = load(p)
    d['classification']['year_created'] = {
        'value': None,
        'note': (
            'AOC Puligny-Montrachet recognised 31 July 1937; general parcel area approved by INAO 18 February 1982 '
            'and premier cru parcel area approved 17–18 May 1984 (cahier IV); current cahier des charges homologated '
            'by Décret n° 2011-1298 of 12 October 2011 (JORF 14 October 2011). Individual climat decree date is not '
            'stated separately in the checked documents.'
        ),
    }
    if white_only:
        d['grapes']['note'] = (
            'Still white only for this climat (cahier III per-climat list; Blagny parcel area). White grapes '
            '(Décret n° 2011-1298, cahier V): Chardonnay B and Pinot Blanc B.'
        )
    else:
        d['grapes']['note'] = (
            'Still white or red for this climat (cahier III per-climat list). White (Décret n° 2011-1298, '
            'cahier V): Chardonnay B and Pinot Blanc B. Red: Pinot Noir N principal, with Chardonnay B, Pinot '
            'Blanc B, and Pinot Gris G accessory in mixed plantings only (≤15% per parcel).'
        )
    d['grapes']['sources'] = [CDC_PM]
    colour_note = 'Still white wine only under cahier III.' if white_only else 'Still white and red wines are permitted under cahier III.'
    d['history'] = {
        'text': (
            f'{local_name} is one of 17 classified premier cru climats (dénomination géographique complémentaire) '
            'within AOC Puligny-Montrachet (Côte de Beaune, Côte-d’Or, Burgundy). AOC Puligny-Montrachet was '
            'initially recognised by decree of 31 July 1937; the delimited general parcel area was approved by '
            'INAO on 18 February 1982, the premier cru parcel area on 17–18 May 1984, and the current cahier des '
            f'charges was homologated by Décret n° 2011-1298 of 12 October 2011 (JORF 14 October 2011). {colour_note}'
        ),
        'key_dates': [
            {'year': 1937, 'event': 'AOC Puligny-Montrachet initially recognised (decree of 31 July 1937)'},
            {'year': 1982, 'event': 'Delimited general parcel area approved by INAO (18 February 1982)'},
            {'year': 1984, 'event': 'Premier cru parcel area approved by INAO (17–18 May 1984)'},
            {'year': 2011, 'event': 'Cahier des charges homologated by Décret n° 2011-1298 (12 October 2011, JORF 14 October 2011)'},
        ],
        'sources': [CDC_PM],
    }
    d['completeness']['missing'] = [
        m for m in d['completeness']['missing'] if m in ('boundary', 'hierarchy')
    ] + ['sommelier layer', 'soil units from an official soil map']
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')


def search_names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, climat, local_name, _wo in CLIMATS:
        e = by['region', rid]
        cands = [
            local_name,
            f'Puligny-Montrachet 1er Cru {climat}',
            f'Puligny-Montrachet Premier Cru {climat}',
            f'Puligny-Montrachet {climat}',
        ]
        if rid not in SKIP_BARE:
            cands.append(climat)
        cands += EXTRA_ALIASES.get(rid, [])
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in cands) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, climat, local_name, white_only in CLIMATS:
        apply_climat(rid, climat, local_name, white_only)
    search_names()
    print(len(CLIMATS), 'regions')
