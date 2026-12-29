"""Tier 13, France DGC Pack 29 (Santenay), group 130 (28 Dec 2026): 12 named premier cru climats (2,784 curated total).

Parent: fr-santenay. Non-climat entries fr-santenay-premier-cru (generic level) and
fr-santenay-ou-santenay-cote-de-beaune (Côte de Beaune red-only DGC) are excluded as flagged non-guides.
Run after t13_fr25_g129.py, before build_curated.py. Safe to run again: every value is set, not appended.
All INAO / eAmbrosia records cited here were read on 28 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

ACC = "2026-12-28"
S = lambda u, t, p, tier="official": {"url": u, "title": t, "publisher": p, "accessed": ACC, "tier": tier}

CDC_SNT = S(
    "https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/4582",
    "Cahier des charges de l’AOC Santenay (homologué par décret n° 2011-1765 du 2 décembre 2011, JORF 6 décembre 2011, PDO-FR-A0589)",
    "INAO / Ministère de l’Agriculture, via European Commission eAmbrosia",
)
INAO_SNT = S(
    "https://www.inao.gouv.fr/node/587",
    "Fiche produit INAO : Santenay (12 lieux-dits classés premier cru, communes de Santenay et Remigny)",
    "Institut national de l’origine et de la qualité (INAO)",
)

# (region_id, climat_name, name_local) — all 12 permit still white or red (cahier III)
CLIMATS = [
    ('fr-santenay-premier-cru-beauregard', 'Beauregard', 'Santenay premier cru Beauregard'),
    ('fr-santenay-premier-cru-beaurepaire', 'Beaurepaire', 'Santenay premier cru Beaurepaire'),
    ('fr-santenay-premier-cru-clos-faubard', 'Clos Faubard', 'Santenay premier cru Clos Faubard'),
    ('fr-santenay-premier-cru-clos-rousseau', 'Clos Rousseau', 'Santenay premier cru Clos Rousseau'),
    ('fr-santenay-premier-cru-clos-de-tavannes', 'Clos de Tavannes', 'Santenay premier cru Clos de Tavannes'),
    ('fr-santenay-premier-cru-clos-des-mouches', 'Clos des Mouches', 'Santenay premier cru Clos des Mouches'),
    ('fr-santenay-premier-cru-grand-clos-rousseau', 'Grand Clos Rousseau', 'Santenay premier cru Grand Clos Rousseau'),
    ('fr-santenay-premier-cru-la-comme', 'La Comme', 'Santenay premier cru La Comme'),
    ('fr-santenay-premier-cru-la-maladiere', 'La Maladière', 'Santenay premier cru La Maladière'),
    ('fr-santenay-premier-cru-les-gravieres', 'Les Gravières', 'Santenay premier cru Les Gravières'),
    ('fr-santenay-premier-cru-les-gravieres-clos-de-tavannes', 'Les Gravières-Clos de Tavannes', 'Santenay premier cru Les Gravières-Clos de Tavannes'),
    ('fr-santenay-premier-cru-passetemps', 'Passetemps', 'Santenay premier cru Passetemps'),
]

# Shared bare names elsewhere: Beauregard (Chablis), Clos des Mouches (Beaune)
SKIP_BARE = {
    'fr-santenay-premier-cru-beauregard',
    'fr-santenay-premier-cru-clos-des-mouches',
}

EXTRA_ALIASES = {
    'fr-santenay-premier-cru-les-gravieres': [
        'Gravières',
        'Santenay Gravières',
        'Santenay 1er Cru Gravières',
    ],
    'fr-santenay-premier-cru-passetemps': [
        'Passe temps',
        'Santenay Passe temps',
        'Santenay 1er Cru Passe temps',
        'Santenay premier cru Passe temps',
    ],
}


def apply_climat(rid, climat, local_name):
    p = f'data/regions/{rid}.json'
    d = load(p)
    d['classification']['year_created'] = {
        'value': None,
        'note': (
            'AOC Santenay initially recognised by decree of 8 December 1936 (officialised 1937 per cahier X/INAO); '
            'premier cru climat list recognised 1943; delimited parcel area approved 2–3 November 1978 and '
            '4–5 November 1997, premier cru parcel area approved 20 September 1984 (cahier IV.2); current cahier '
            'des charges homologated by Décret n° 2011-1765 of 2 December 2011 (JORF 6 December 2011). Individual '
            'climat decree date is not stated separately in the checked documents.'
        ),
    }
    d['grapes']['note'] = (
        'Still white or red permitted (Décret n° 2011-1765, cahier III, no per-climat colour restriction). '
        'White (cahier V.1a): Chardonnay B and Pinot Blanc B. Red (cahier V.1b, V.2): Pinot Noir N principal, '
        'with Chardonnay B, Pinot Blanc B, and Pinot Gris G accessory in mixed plantings only (≤15% per parcel).'
    )
    d['grapes']['sources'] = [CDC_SNT, INAO_SNT]
    d['history'] = {
        'text': (
            f'{local_name} is one of 12 classified premier cru climats (dénomination géographique complémentaire) '
            'within AOC Santenay (Côte de Beaune, Burgundy; communes of Santenay, Côte-d’Or, and Remigny, '
            'Saône-et-Loire). AOC Santenay was initially recognised by decree of 8 December 1936 (officialised '
            '1937 per cahier X/INAO), its premier cru climat list was recognised in 1943, the premier cru parcel '
            'area was approved on 20 September 1984, and the current cahier des charges was homologated by '
            'Décret n° 2011-1765 of 2 December 2011 (JORF 6 December 2011). Still white and red wines are '
            'permitted with no per-climat colour restriction.'
        ),
        'key_dates': [
            {'year': 1936, 'event': 'AOC Santenay initially recognised (decree of 8 December 1936; officialised 1937)'},
            {'year': 1943, 'event': 'Premier cru climat list recognised'},
            {'year': 1984, 'event': 'Premier cru parcel area approved by INAO (20 September 1984)'},
            {'year': 2011, 'event': 'Cahier des charges homologated by Décret n° 2011-1765 (2 December 2011, JORF 6 December 2011)'},
        ],
        'sources': [CDC_SNT, INAO_SNT],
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
            f'Santenay 1er Cru {climat}',
            f'Santenay Premier Cru {climat}',
            f'Santenay {climat}',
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
