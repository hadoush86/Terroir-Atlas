"""Tier 13, France DGC Pack 17 (Rully), group 118 (28 Dec 2026): 23 named premier cru climats (2,569 curated total).

Parent: fr-rully. Generic entry fr-rully-premier-cru is flagged non-guide (level entry, not a climat) and excluded.
Run after t13_fr13_g117.py, before build_curated.py. Safe to run again: every value is set, not appended.
All INAO / eAmbrosia records cited here were read on 28 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

ACC = "2026-12-28"
S = lambda u, t, p, tier="official": {"url": u, "title": t, "publisher": p, "accessed": ACC, "tier": tier}

CDC_RUL = S(
    "https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/6352",
    "Cahier des charges de l’AOC Rully (homologué par décret n° 2011-1704 du 30 novembre 2011, JORF 2 décembre 2011)",
    "INAO / Ministère de l’agriculture, via European Commission eAmbrosia",
)

CLIMATS = [
    ('fr-rully-premier-cru-agneux', 'Agneux', 'Rully premier cru Agneux'),
    ('fr-rully-premier-cru-champs-cloux', 'Champs Cloux', 'Rully premier cru Champs Cloux'),
    ('fr-rully-premier-cru-chapitre', 'Chapitre', 'Rully premier cru Chapitre'),
    ('fr-rully-premier-cru-clos-st-jacques', 'Clos St Jacques', 'Rully premier cru Clos St Jacques'),
    ('fr-rully-premier-cru-clos-du-chaigne', 'Clos du Chaigne', 'Rully premier cru Clos du Chaigne'),
    ('fr-rully-premier-cru-cloux', 'Cloux', 'Rully premier cru Cloux'),
    ('fr-rully-premier-cru-gresigny', 'Grésigny', 'Rully premier cru Grésigny'),
    ('fr-rully-premier-cru-la-bressande', 'La Bressande', 'Rully premier cru La Bressande'),
    ('fr-rully-premier-cru-la-fosse', 'La Fosse', 'Rully premier cru La Fosse'),
    ('fr-rully-premier-cru-la-pucelle', 'La Pucelle', 'Rully premier cru La Pucelle'),
    ('fr-rully-premier-cru-la-renarde', 'La Renarde', 'Rully premier cru La Renarde'),
    ('fr-rully-premier-cru-le-meix-cadot', 'Le Meix Cadot', 'Rully premier cru Le Meix Cadot'),
    ('fr-rully-premier-cru-le-meix-caillet', 'Le Meix Caillet', 'Rully premier cru Le Meix Caillet'),
    ('fr-rully-premier-cru-les-pierres', 'Les Pierres', 'Rully premier cru Les Pierres'),
    ('fr-rully-premier-cru-margotes', 'Margotés', 'Rully premier cru Margotés'),
    ('fr-rully-premier-cru-marissou', 'Marissou', 'Rully premier cru Marissou'),
    ('fr-rully-premier-cru-molesme', 'Molesme', 'Rully premier cru Molesme'),
    ('fr-rully-premier-cru-montpalais', 'Montpalais', 'Rully premier cru Montpalais'),
    ('fr-rully-premier-cru-pillot', 'Pillot', 'Rully premier cru Pillot'),
    ('fr-rully-premier-cru-preaux', 'Préaux', 'Rully premier cru Préaux'),
    ('fr-rully-premier-cru-rabource', 'Rabourcé', 'Rully premier cru Rabourcé'),
    ('fr-rully-premier-cru-raclot', 'Raclot', 'Rully premier cru Raclot'),
    ('fr-rully-premier-cru-vauvry', 'Vauvry', 'Rully premier cru Vauvry'),
]

SKIP_BARE = {'fr-rully-premier-cru-clos-st-jacques'}

EXTRA_ALIASES = {
    'fr-rully-premier-cru-clos-st-jacques': [
        'Rully premier cru Clos Saint-Jacques',
        'Rully 1er Cru Clos Saint-Jacques',
        'Rully Clos Saint-Jacques',
    ],
    'fr-rully-premier-cru-clos-du-chaigne': [
        'Clos du Chaigne (à Jean de France)',
        'Clos du Chaigne à Jean de France',
        'Rully premier cru Clos du Chaigne (à Jean de France)',
        'Rully 1er Cru Clos du Chaigne à Jean de France',
    ],
}


def apply_climat(rid, climat, local_name):
    p = f'data/regions/{rid}.json'
    d = load(p)
    d['classification']['year_created'] = {
        'value': None,
        'note': (
            'AOC Rully recognised 13 June 1939; premier cru climat list recognised 1943 (cahier X); general and '
            'premier cru parcel areas approved by INAO 9–10 November 2005 (cahier IV.2); homologated cahier des '
            'charges Décret n° 2011-1704 of 30 November 2011 (JORF 2 December 2011). Individual climat decree '
            'date is not stated separately in the checked documents.'
        ),
    }
    d['grapes']['note'] = (
        'Still white and red (cahier III). White: Chardonnay B principal, Pinot Gris G accessory (interplanted '
        'only, max 15% per parcel; no Pinot Blanc). Red: Pinot Noir N principal, Chardonnay B and Pinot Gris G '
        'accessory (interplanted only, max 15% total per parcel; no Pinot Blanc) (Décret n° 2011-1704, cahier V).'
    )
    d['grapes']['sources'] = [CDC_RUL]
    d['history'] = {
        'text': (
            f'{local_name} is one of 23 classified premier cru climats (dénomination géographique complémentaire) '
            'within AOC Rully (Côte Chalonnaise, Saône-et-Loire, Burgundy). AOC Rully was initially recognised by '
            'decree of 13 June 1939, the premier cru climat list was recognised in 1943, the delimited general and '
            'premier cru parcel areas were approved by INAO on 9–10 November 2005, and the current cahier des '
            'charges was homologated by Décret n° 2011-1704 of 30 November 2011 (JORF 2 December 2011). Still '
            'white and red wines are permitted at both village and premier cru level.'
        ),
        'key_dates': [
            {'year': 1939, 'event': 'AOC Rully initially recognised (decree of 13 June 1939)'},
            {'year': 1943, 'event': 'Premier cru climat list recognised (cahier X)'},
            {'year': 2005, 'event': 'Delimited general and premier cru parcel areas approved by INAO (9–10 November 2005)'},
            {'year': 2011, 'event': 'Homologated cahier des charges approved (Décret n° 2011-1704 of 30 November 2011, JORF 2 December 2011)'},
        ],
        'sources': [CDC_RUL],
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
            f'Rully 1er Cru {climat}',
            f'Rully Premier Cru {climat}',
            f'Rully {climat}',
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
