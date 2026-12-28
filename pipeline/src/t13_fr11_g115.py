"""Tier 13, France DGC Pack 14 (Pommard), group 115 (28 Dec 2026): 28 named premier cru climats (2,496 curated total).

Parent: fr-pommard. Generic entry fr-pommard-premier-cru is flagged non-guide (level entry, not a climat) and excluded.
Run after t13_fr10_g114.py, before build_curated.py. Safe to run again: every value is set, not appended.
All INAO / eAmbrosia / Légifrance records cited here were read on 28 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

ACC = "2026-12-28"
S = lambda u, t, p, tier="official": {"url": u, "title": t, "publisher": p, "accessed": ACC, "tier": tier}

CDC_POM = S(
    "https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/2743",
    "Cahier des charges de l’AOC Pommard (homologué par décret n° 2011-1510 du 10 novembre 2011, JORF 15 novembre 2011)",
    "INAO / Ministère de l’agriculture, via European Commission eAmbrosia",
)
JORF_POM = S(
    "https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000024796207",
    "Décret n° 2011-1510 du 10 novembre 2011 relatif à l’AOC Pommard",
    "Légifrance, République française",
)
INAO_POM = S(
    "https://www.inao.gouv.fr/produit/pommard-7702",
    "Pommard (in French)",
    "INAO",
)

CLIMATS = [
    ('fr-pommard-premier-cru-clos-blanc', 'Clos Blanc', 'Pommard premier cru Clos Blanc'),
    ('fr-pommard-premier-cru-clos-de-la-commaraine', 'Clos de la Commaraine', 'Pommard premier cru Clos de la Commaraine'),
    ('fr-pommard-premier-cru-clos-de-verger', 'Clos de Verger', 'Pommard premier cru Clos de Verger'),
    ('fr-pommard-premier-cru-clos-des-epeneaux', 'Clos des Epeneaux', 'Pommard premier cru Clos des Epeneaux'),
    ('fr-pommard-premier-cru-derriere-saint-jean', 'Derrière Saint-Jean', 'Pommard premier cru Derrière Saint-Jean'),
    ('fr-pommard-premier-cru-en-largilliere', 'En Largillière', 'Pommard premier cru En Largillière'),
    ('fr-pommard-premier-cru-la-chaniere', 'La Chanière', 'Pommard premier cru La Chanière'),
    ('fr-pommard-premier-cru-la-platiere', 'La Platière', 'Pommard premier cru La Platière'),
    ('fr-pommard-premier-cru-la-refene', 'La Refène', 'Pommard premier cru La Refène'),
    ('fr-pommard-premier-cru-le-clos-micot', 'Le Clos Micot', 'Pommard premier cru Le Clos Micot'),
    ('fr-pommard-premier-cru-le-village', 'Le Village', 'Pommard premier cru Le Village'),
    ('fr-pommard-premier-cru-les-arvelets', 'Les Arvelets', 'Pommard premier cru Les Arvelets'),
    ('fr-pommard-premier-cru-les-bertins', 'Les Bertins', 'Pommard premier cru Les Bertins'),
    ('fr-pommard-premier-cru-les-boucherottes', 'Les Boucherottes', 'Pommard premier cru Les Boucherottes'),
    ('fr-pommard-premier-cru-les-chanlins-bas', 'Les Chanlins-Bas', 'Pommard premier cru Les Chanlins-Bas'),
    ('fr-pommard-premier-cru-les-chaponnieres', 'Les Chaponnières', 'Pommard premier cru Les Chaponnières'),
    ('fr-pommard-premier-cru-les-charmots', 'Les Charmots', 'Pommard premier cru Les Charmots'),
    ('fr-pommard-premier-cru-les-combes-dessus', 'Les Combes Dessus', 'Pommard premier cru Les Combes Dessus'),
    ('fr-pommard-premier-cru-les-croix-noires', 'Les Croix Noires', 'Pommard premier cru Les Croix Noires'),
    ('fr-pommard-premier-cru-les-fremiers', 'Les Fremiers', 'Pommard premier cru Les Fremiers'),
    ('fr-pommard-premier-cru-les-grands-epenots', 'Les Grands Epenots', 'Pommard premier cru Les Grands Epenots'),
    ('fr-pommard-premier-cru-les-jarolieres', 'Les Jarolières', 'Pommard premier cru Les Jarolières'),
    ('fr-pommard-premier-cru-les-petits-epenots', 'Les Petits Epenots', 'Pommard premier cru Les Petits Epenots'),
    ('fr-pommard-premier-cru-les-poutures', 'Les Poutures', 'Pommard premier cru Les Poutures'),
    ('fr-pommard-premier-cru-les-pezerolles', 'Les Pézerolles', 'Pommard premier cru Les Pézerolles'),
    ('fr-pommard-premier-cru-les-rugiens-bas', 'Les Rugiens Bas', 'Pommard premier cru Les Rugiens Bas'),
    ('fr-pommard-premier-cru-les-rugiens-hauts', 'Les Rugiens Hauts', 'Pommard premier cru Les Rugiens Hauts'),
    ('fr-pommard-premier-cru-les-saussilles', 'Les Saussilles', 'Pommard premier cru Les Saussilles'),
]

SKIP_BARE = {'fr-pommard-premier-cru-le-village', 'fr-pommard-premier-cru-les-boucherottes'}

EXTRA_ALIASES = {
    'fr-pommard-premier-cru-clos-des-epeneaux': ['Clos des Épeneaux', 'Pommard 1er Cru Clos des Épeneaux', 'Pommard Clos des Épeneaux'],
    'fr-pommard-premier-cru-les-chanlins-bas': ['Les Chanlins Bas', 'Pommard 1er Cru Les Chanlins Bas'],
    'fr-pommard-premier-cru-les-combes-dessus': ['Les Combes-Dessus', 'Pommard 1er Cru Les Combes-Dessus'],
    'fr-pommard-premier-cru-les-fremiers': ['Les Frémiers', 'Pommard 1er Cru Les Frémiers', 'Pommard Les Frémiers'],
    'fr-pommard-premier-cru-les-grands-epenots': ['Les Grands Épenots', 'Grands Epenots', 'Grands Épenots', 'Pommard 1er Cru Grands Epenots'],
    'fr-pommard-premier-cru-les-petits-epenots': ['Les Petits Épenots', 'Petits Epenots', 'Petits Épenots', 'Pommard 1er Cru Petits Epenots'],
    'fr-pommard-premier-cru-les-rugiens-bas': ['Les Rugiens-Bas', 'Rugiens Bas', 'Pommard Rugiens Bas', 'Pommard 1er Cru Rugiens Bas'],
    'fr-pommard-premier-cru-les-rugiens-hauts': ['Les Rugiens-Hauts', 'Rugiens Hauts', 'Pommard Rugiens Hauts', 'Pommard 1er Cru Rugiens Hauts'],
}


def apply_climat(rid, climat, local_name):
    p = f'data/regions/{rid}.json'
    d = load(p)
    d['classification']['year_created'] = {
        'value': None,
        'note': (
            'AOC Pommard recognised 11 September 1936; premier cru climat list recognised 1943 and updated 1982 '
            '(cahier X); general and premier cru parcel areas approved by INAO 16 September 1982 (cahier IV.2); '
            'homologated cahier des charges Décret n° 2011-1510 of 10 November 2011 (JORF 15 November 2011). '
            'Individual climat decree date is not stated separately in the checked documents.'
        ),
    }
    d['grapes']['note'] = (
        'Still red only (cahier III). Pinot Noir N principal; Chardonnay B, Pinot Blanc B and Pinot Gris G '
        'permitted only as interplanted accessory varieties (mélange de plants), max 15% total per parcel (cahier V).'
    )
    d['grapes']['sources'] = [CDC_POM]
    d['history'] = {
        'text': (
            f'{local_name} is one of 28 classified premier cru climats (dénomination géographique complémentaire) '
            'within AOC Pommard (Côte de Beaune, Côte-d’Or, Burgundy). AOC Pommard was initially recognised by '
            'decree of 11 September 1936 (following 1926 and 1932 court rulings), the premier cru climat list was '
            'recognised in 1943 and updated in 1982, the delimited general and premier cru parcel areas were '
            'approved by INAO on 16 September 1982, and the current cahier des charges was homologated by Décret '
            'n° 2011-1510 of 10 November 2011 (JORF 15 November 2011). Still red wine only is permitted at both '
            'village and premier cru level.'
        ),
        'key_dates': [
            {'year': 1936, 'event': 'AOC Pommard initially recognised (decree of 11 September 1936)'},
            {'year': 1943, 'event': 'Premier cru climat list recognised (cahier X)'},
            {'year': 1982, 'event': 'Delimited general and premier cru parcel areas approved by INAO (16 September 1982)'},
            {'year': 2011, 'event': 'Homologated cahier des charges approved (Décret n° 2011-1510 of 10 November 2011, JORF 15 November 2011)'},
        ],
        'sources': [CDC_POM, JORF_POM, INAO_POM],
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
            f'Pommard 1er Cru {climat}',
            f'Pommard Premier Cru {climat}',
            f'Pommard {climat}',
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
