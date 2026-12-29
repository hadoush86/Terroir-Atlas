"""Tier 13, France DGC Pack 22 (Meursault), group 123 (28 Dec 2026): 19 named premier cru climats (2,676 curated total).

Parent: fr-meursault. Non-climat entries fr-meursault-premier-cru (generic level) and
fr-meursault-ou-meursault-cote-de-beaune (Côte de Beaune red-only DGC) are excluded as flagged non-guides.
Run after t13_fr18_g122.py, before build_curated.py. Safe to run again: every value is set, not appended.
All INAO / BO Agri records cited here were read on 28 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

ACC = "2026-12-28"
S = lambda u, t, p, tier="official": {"url": u, "title": t, "publisher": p, "accessed": ACC, "tier": tier}

CDC_MEU = S(
    "https://info.agriculture.gouv.fr/boagri/document_administratif-f14f68d0-cb2a-49ca-9fa5-edd6b2828624/telechargement",
    "Cahier des charges de l’AOC Meursault (homologué par arrêté du 4 juin 2026, JORF 7 juin 2026, BO Agri 11 juin 2026)",
    "Ministère de l’Agriculture / INAO, Bulletin officiel (BO Agri)",
)

# (region_id, climat_name, name_local, white_only_bool)
CLIMATS = [
    ('fr-meursault-premier-cru-blagny', 'Blagny', 'Meursault premier cru Blagny', True),
    ('fr-meursault-premier-cru-charmes', 'Charmes', 'Meursault premier cru Charmes', False),
    ('fr-meursault-premier-cru-clos-des-perrieres', 'Clos des Perrières', 'Meursault premier cru Clos des Perrières', False),
    ('fr-meursault-premier-cru-genevrieres', 'Genevrières', 'Meursault premier cru Genevrières', False),
    ('fr-meursault-premier-cru-la-jeunellotte', 'La Jeunellotte', 'Meursault premier cru La Jeunellotte', True),
    ('fr-meursault-premier-cru-la-piece-sous-le-bois', 'La Pièce sous le Bois', 'Meursault premier cru La Pièce sous le Bois', True),
    ('fr-meursault-premier-cru-le-porusot', 'Le Porusot', 'Meursault premier cru Le Porusot', False),
    ('fr-meursault-premier-cru-les-boucheres', 'Les Bouchères', 'Meursault premier cru Les Bouchères', False),
    ('fr-meursault-premier-cru-les-caillerets', 'Les Caillerets', 'Meursault premier cru Les Caillerets', False),
    ('fr-meursault-premier-cru-les-cras', 'Les Cras', 'Meursault premier cru Les Cras', False),
    ('fr-meursault-premier-cru-les-gouttes-d-or', "Les Gouttes d'Or", "Meursault premier cru Les Gouttes d'Or", False),
    ('fr-meursault-premier-cru-les-plures', 'Les Plures', 'Meursault premier cru Les Plures', True),
    ('fr-meursault-premier-cru-les-ravelles', 'Les Ravelles', 'Meursault premier cru Les Ravelles', True),
    ('fr-meursault-premier-cru-les-santenots-blancs', 'Les Santenots Blancs', 'Meursault premier cru Les Santenots Blancs', True),
    ('fr-meursault-premier-cru-les-santenots-du-milieu', 'Les Santenots du Milieu', 'Meursault premier cru Les Santenots du Milieu', True),
    ('fr-meursault-premier-cru-perrieres', 'Perrières', 'Meursault premier cru Perrières', False),
    ('fr-meursault-premier-cru-porusot', 'Porusot', 'Meursault premier cru Porusot', False),
    ('fr-meursault-premier-cru-sous-blagny', 'Sous Blagny', 'Meursault premier cru Sous Blagny', True),
    ('fr-meursault-premier-cru-sous-le-dos-d-ane', "Sous le Dos d'Ane", "Meursault premier cru Sous le Dos d'Ane", True),
]

# Collisions: Blagny -> fr-blagny; Les Caillerets -> Volnay; Les Cras -> Chambolle-Musigny
SKIP_BARE = {
    'fr-meursault-premier-cru-blagny',
    'fr-meursault-premier-cru-les-caillerets',
    'fr-meursault-premier-cru-les-cras',
}

EXTRA_ALIASES = {
    'fr-meursault-premier-cru-charmes': [
        'Meursault Les Charmes',
        'Meursault 1er Cru Les Charmes',
        'Meursault premier cru Les Charmes',
    ],
    'fr-meursault-premier-cru-genevrieres': [
        'Meursault Les Genevrières',
        'Meursault 1er Cru Les Genevrières',
        'Meursault premier cru Les Genevrières',
    ],
    'fr-meursault-premier-cru-perrieres': [
        'Meursault Les Perrières',
        'Meursault 1er Cru Les Perrières',
        'Meursault premier cru Les Perrières',
    ],
    'fr-meursault-premier-cru-les-gouttes-d-or': [
        "Goutte d'Or",
        "Meursault Goutte d'Or",
        "Meursault 1er Cru Goutte d'Or",
    ],
    'fr-meursault-premier-cru-sous-le-dos-d-ane': [
        "Meursault Sous le Dos d'Âne",
        "Meursault 1er Cru Sous le Dos d'Âne",
    ],
}


def apply_climat(rid, climat, local_name, white_only):
    p = f'data/regions/{rid}.json'
    d = load(p)
    d['classification']['year_created'] = {
        'value': None,
        'note': (
            'AOC Meursault recognised 31 July 1937; general parcel area approved by INAO 25–26 May 2000 and '
            'premier cru parcel area approved 5–6 September 2001 (cahier IV); current cahier des charges '
            'homologated by arrêté of 4 June 2026 (JORF 7 June 2026, BO Agri 11 June 2026, superseding '
            'Décret n° 2011-1689). Individual climat decree date is not stated separately in the checked documents.'
        ),
    }
    if white_only:
        d['grapes']['note'] = (
            'Still white only for this climat (cahier III per-climat list). White grapes (arrêté of 4 June 2026, '
            'cahier V): Chardonnay B and Pinot Blanc B principal, plus Aligoté B, Melon B, and Sacy B only under '
            'INAO/ODG/operator convention (≤10% planting and ≤1 ha/operator; final blend convention varieties '
            'and low-density vines ≤15%).'
        )
    else:
        d['grapes']['note'] = (
            'Still white or red for this climat (cahier III per-climat list). White (arrêté of 4 June 2026, '
            'cahier V): Chardonnay B and Pinot Blanc B principal, plus Aligoté B, Melon B, and Sacy B under '
            'INAO/ODG/operator convention. Red: Pinot Noir N principal, Chardonnay B, Pinot Blanc B, and Pinot '
            'Gris G accessory in mixed plantings (≤15% per parcel), plus César N under convention (convention '
            'varieties ≤10% planting and ≤1 ha/operator; final blend convention varieties + low-density vines ≤15%).'
        )
    d['grapes']['sources'] = [CDC_MEU]
    colour_note = 'Still white wine only under cahier III.' if white_only else 'Still white and red wines are permitted under cahier III.'
    d['history'] = {
        'text': (
            f'{local_name} is one of 19 classified premier cru climats (dénomination géographique complémentaire) '
            'within AOC Meursault (Côte de Beaune, Côte-d’Or, Burgundy). AOC Meursault was initially recognised by '
            'decree of 31 July 1937; the delimited general parcel area was approved by INAO on 25–26 May 2000, the '
            'premier cru parcel area on 5–6 September 2001, and the current cahier des charges was homologated by '
            f'arrêté of 4 June 2026 (JORF 7 June 2026, BO Agri 11 June 2026). {colour_note}'
        ),
        'key_dates': [
            {'year': 1937, 'event': 'AOC Meursault initially recognised (decree of 31 July 1937)'},
            {'year': 2000, 'event': 'Delimited general parcel area approved by INAO (25–26 May 2000)'},
            {'year': 2001, 'event': 'Premier cru parcel area approved by INAO (5–6 September 2001)'},
            {'year': 2026, 'event': 'Updated cahier des charges homologated (arrêté of 4 June 2026, JORF 7 June 2026)'},
        ],
        'sources': [CDC_MEU],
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
            f'Meursault 1er Cru {climat}',
            f'Meursault Premier Cru {climat}',
            f'Meursault {climat}',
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
