"""Tier 13, France DGC Pack 27 (Vosne-Romanée), group 128 (28 Dec 2026): 14 named premier cru climats (2,758 curated total).

Parent: fr-vosne-romanee. Generic premier cru entry fr-vosne-romanee-premier-cru is excluded as a flagged non-guide.
Run after t13_fr23_g127.py, before build_curated.py. Safe to run again: every value is set, not appended.
All INAO / BO Agri records cited here were read on 28 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

ACC = "2026-12-28"
S = lambda u, t, p, tier="official": {"url": u, "title": t, "publisher": p, "accessed": ACC, "tier": tier}

CDC_VR = S(
    "https://info.agriculture.gouv.fr/boagri/document_administratif-aa3dec41-6530-42d2-b806-f02074478fba/telechargement",
    "Cahier des charges de l’AOC Vosne-Romanée (homologué par arrêté du 24 décembre 2024, JORF 1er janvier 2025, BO Agri 27 mars 2025)",
    "Ministère de l’Agriculture / INAO, Bulletin officiel (BO Agri)",
)

# (region_id, official_climat_name, display_local_name) — all 14 still red only (cahier III)
# Note: repo ID fr-vosne-romanee-premier-cru-les-petis-monts retains its slug; official 2024 cahier spelling is Les Petits Monts.
CLIMATS = [
    ('fr-vosne-romanee-premier-cru-au-dessus-des-malconsorts', 'Au-dessus des Malconsorts', 'Vosne-Romanée premier cru Au-dessus des Malconsorts'),
    ('fr-vosne-romanee-premier-cru-aux-brulees', 'Aux Brulées', 'Vosne-Romanée premier cru Aux Brulées'),
    ('fr-vosne-romanee-premier-cru-aux-malconsorts', 'Aux Malconsorts', 'Vosne-Romanée premier cru Aux Malconsorts'),
    ('fr-vosne-romanee-premier-cru-aux-raignots', 'Aux Raignots', 'Vosne-Romanée premier cru Aux Raignots'),
    ('fr-vosne-romanee-premier-cru-clos-des-reas', 'Clos des Réas', 'Vosne-Romanée premier cru Clos des Réas'),
    ('fr-vosne-romanee-premier-cru-cros-parantoux', 'Cros Parantoux', 'Vosne-Romanée premier cru Cros Parantoux'),
    ('fr-vosne-romanee-premier-cru-en-orveaux', 'En Orveaux', 'Vosne-Romanée premier cru En Orveaux'),
    ('fr-vosne-romanee-premier-cru-la-croix-rameau', 'La Croix Rameau', 'Vosne-Romanée premier cru La Croix Rameau'),
    ('fr-vosne-romanee-premier-cru-les-beaux-monts', 'Les Beaux Monts', 'Vosne-Romanée premier cru Les Beaux Monts'),
    ('fr-vosne-romanee-premier-cru-les-chaumes', 'Les Chaumes', 'Vosne-Romanée premier cru Les Chaumes'),
    ('fr-vosne-romanee-premier-cru-les-gaudichots', 'Les Gaudichots', 'Vosne-Romanée premier cru Les Gaudichots'),
    ('fr-vosne-romanee-premier-cru-les-petis-monts', 'Les Petits Monts', 'Vosne-Romanée premier cru Les Petits Monts'),
    ('fr-vosne-romanee-premier-cru-les-rouges', 'Les Rouges', 'Vosne-Romanée premier cru Les Rouges'),
    ('fr-vosne-romanee-premier-cru-les-suchots', 'Les Suchots', 'Vosne-Romanée premier cru Les Suchots'),
]

# Collision: Les Chaumes -> Chassagne-Montrachet / Corton
SKIP_BARE = {
    'fr-vosne-romanee-premier-cru-les-chaumes',
}

EXTRA_ALIASES = {
    'fr-vosne-romanee-premier-cru-aux-brulees': [
        'Brulées',
        'Vosne-Romanée Brulées',
        'Vosne-Romanée 1er Cru Brulées',
    ],
    'fr-vosne-romanee-premier-cru-aux-malconsorts': [
        'Malconsorts',
        'Vosne-Romanée Malconsorts',
        'Vosne-Romanée 1er Cru Malconsorts',
    ],
    'fr-vosne-romanee-premier-cru-aux-raignots': [
        'Raignots',
        'Vosne-Romanée Raignots',
        'Vosne-Romanée 1er Cru Raignots',
    ],
    'fr-vosne-romanee-premier-cru-les-beaux-monts': [
        'Beaux Monts',
        'Les Beaumonts',
        'Vosne-Romanée Beaux Monts',
        'Vosne-Romanée 1er Cru Beaux Monts',
        'Vosne-Romanée Les Beaumonts',
    ],
    'fr-vosne-romanee-premier-cru-les-chaumes': [
        'Vosne-Romanée Chaumes',
        'Vosne-Romanée 1er Cru Chaumes',
    ],
    'fr-vosne-romanee-premier-cru-les-gaudichots': [
        'Gaudichots',
        'Vosne-Romanée Gaudichots',
        'Vosne-Romanée 1er Cru Gaudichots',
    ],
    'fr-vosne-romanee-premier-cru-les-petis-monts': [
        'Les Petis Monts',
        'Petits Monts',
        'Vosne-Romanée Les Petis Monts',
        'Vosne-Romanée 1er Cru Les Petis Monts',
        'Vosne-Romanée premier cru Les Petis Monts',
    ],
    'fr-vosne-romanee-premier-cru-les-suchots': [
        'Suchots',
        'Vosne-Romanée Suchots',
        'Vosne-Romanée 1er Cru Suchots',
    ],
}


def apply_climat(rid, climat, local_name):
    p = f'data/regions/{rid}.json'
    d = load(p)
    d['classification']['year_created'] = {
        'value': None,
        'note': (
            'AOC Vosne-Romanée recognised 11 September 1936; premier cru climat list recognised 1943; delimited '
            'parcel area approved 1988 and updated 11 September 2024 (cahier IV); current cahier des charges '
            'homologated by arrêté of 24 December 2024 (JORF 1 January 2025, BO Agri 27 March 2025). Individual '
            'climat decree date is not stated separately in the checked documents.'
        ),
    }
    d['grapes']['note'] = (
        'Still red only (arrêté of 24 December 2024, cahier III & V): Pinot Noir N principal; Chardonnay B, '
        'Pinot Blanc B, and Pinot Gris G accessory in mixed plantings only (≤15% per parcel).'
    )
    d['grapes']['sources'] = [CDC_VR]
    d['history'] = {
        'text': (
            f'{local_name} is one of 14 classified premier cru climats (dénomination géographique complémentaire) '
            'within AOC Vosne-Romanée (Côte de Nuits, Côte-d’Or, Burgundy; communes of Vosne-Romanée and '
            'Flagey-Echézeaux). AOC Vosne-Romanée was initially recognised by decree of 11 September 1936, its '
            'premier cru climat list was recognised in 1943, parcel approvals were updated on 11 September 2024, '
            'and the current cahier des charges was homologated by arrêté of 24 December 2024 (JORF 1 January '
            '2025, BO Agri 27 March 2025). Still red wine only.'
        ),
        'key_dates': [
            {'year': 1936, 'event': 'AOC Vosne-Romanée initially recognised (decree of 11 September 1936)'},
            {'year': 1943, 'event': 'Premier cru climat list recognised'},
            {'year': 2024, 'event': 'Parcel approvals updated (11 September 2024) and cahier homologated (arrêté of 24 December 2024, JORF 1 January 2025)'},
        ],
        'sources': [CDC_VR],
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
            f'Vosne-Romanée 1er Cru {climat}',
            f'Vosne-Romanée Premier Cru {climat}',
            f'Vosne-Romanée {climat}',
        ]
        if rid not in SKIP_BARE:
            cands.append(climat)
        cands += EXTRA_ALIASES.get(rid, [])
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in cands) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, climat, local_name in CLIMATS:
        apply_climat(rid, climat, local_name)
    search_names()
    print(len(CLIMATS), 'regions')
