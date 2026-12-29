"""Tier 13, France DGC Pack 21 (Morey-Saint-Denis), group 122 (28 Dec 2026): 20 named premier cru climats (2,657 curated total).

Parent: fr-morey-saint-denis. Generic entry fr-morey-saint-denis-premier-cru is excluded as a flagged non-guide.
Run after t13_fr17_g121.py, before build_curated.py. Safe to run again: every value is set, not appended.
All INAO / eAmbrosia records cited here were read on 28 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

ACC = "2026-12-28"
S = lambda u, t, p, tier="official": {"url": u, "title": t, "publisher": p, "accessed": ACC, "tier": tier}

CDC_MSD = S(
    "https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/7017",
    "Cahier des charges de l’AOC Morey-Saint-Denis (homologué par décret n° 2011-1803 du 6 décembre 2011, JORF 8 décembre 2011)",
    "INAO / Ministère de l’Agriculture, via European Commission eAmbrosia",
)

CLIMATS = [
    ('fr-morey-saint-denis-premier-cru-aux-charmes', 'Aux Charmes', 'Morey-Saint-Denis premier cru Aux Charmes'),
    ('fr-morey-saint-denis-premier-cru-aux-cheseaux', 'Aux Cheseaux', 'Morey-Saint-Denis premier cru Aux Cheseaux'),
    ('fr-morey-saint-denis-premier-cru-clos-baulet', 'Clos Baulet', 'Morey-Saint-Denis premier cru Clos Baulet'),
    ('fr-morey-saint-denis-premier-cru-clos-des-ormes', 'Clos des Ormes', 'Morey-Saint-Denis premier cru Clos des Ormes'),
    ('fr-morey-saint-denis-premier-cru-clos-sorbe', 'Clos Sorbè', 'Morey-Saint-Denis premier cru Clos Sorbè'),
    ('fr-morey-saint-denis-premier-cru-cote-rotie', 'Côte Rotie', 'Morey-Saint-Denis premier cru Côte Rotie'),
    ('fr-morey-saint-denis-premier-cru-la-bussiere', 'La Bussière', 'Morey-Saint-Denis premier cru La Bussière'),
    ('fr-morey-saint-denis-premier-cru-la-riotte', 'La Riotte', 'Morey-Saint-Denis premier cru La Riotte'),
    ('fr-morey-saint-denis-premier-cru-le-village', 'Le Village', 'Morey-Saint-Denis premier cru Le Village'),
    ('fr-morey-saint-denis-premier-cru-les-blanchards', 'Les Blanchards', 'Morey-Saint-Denis premier cru Les Blanchards'),
    ('fr-morey-saint-denis-premier-cru-les-chaffots', 'Les Chaffots', 'Morey-Saint-Denis premier cru Les Chaffots'),
    ('fr-morey-saint-denis-premier-cru-les-charrieres', 'Les Charrières', 'Morey-Saint-Denis premier cru Les Charrières'),
    ('fr-morey-saint-denis-premier-cru-les-chenevery', 'Les Chenevery', 'Morey-Saint-Denis premier cru Les Chenevery'),
    ('fr-morey-saint-denis-premier-cru-les-faconnieres', 'Les Faconnières', 'Morey-Saint-Denis premier cru Les Faconnières'),
    ('fr-morey-saint-denis-premier-cru-les-genavrieres', 'Les Genavrières', 'Morey-Saint-Denis premier cru Les Genavrières'),
    ('fr-morey-saint-denis-premier-cru-les-gruenchers', 'Les Gruenchers', 'Morey-Saint-Denis premier cru Les Gruenchers'),
    ('fr-morey-saint-denis-premier-cru-les-millandes', 'Les Millandes', 'Morey-Saint-Denis premier cru Les Millandes'),
    ('fr-morey-saint-denis-premier-cru-les-ruchots', 'Les Ruchots', 'Morey-Saint-Denis premier cru Les Ruchots'),
    ('fr-morey-saint-denis-premier-cru-les-sorbes', 'Les Sorbès', 'Morey-Saint-Denis premier cru Les Sorbès'),
    ('fr-morey-saint-denis-premier-cru-monts-luisants', 'Monts Luisants', 'Morey-Saint-Denis premier cru Monts Luisants'),
]

# Collisions: Côte Rotie -> fr-cote-rotie; Le Village -> Volnay; Les Gruenchers -> Chambolle-Musigny
SKIP_BARE = {
    'fr-morey-saint-denis-premier-cru-cote-rotie',
    'fr-morey-saint-denis-premier-cru-le-village',
    'fr-morey-saint-denis-premier-cru-les-gruenchers',
}

EXTRA_ALIASES = {
    'fr-morey-saint-denis-premier-cru-clos-sorbe': [
        'Morey-Saint-Denis premier cru Clos Sorbé',
        'Morey-Saint-Denis 1er Cru Clos Sorbé',
        'Morey-Saint-Denis Clos Sorbé',
    ],
    'fr-morey-saint-denis-premier-cru-cote-rotie': [
        'Morey-Saint-Denis premier cru Côte Rôtie',
        'Morey-Saint-Denis 1er Cru Côte Rôtie',
        'Morey-Saint-Denis Côte Rôtie',
    ],
    'fr-morey-saint-denis-premier-cru-les-faconnieres': [
        'Les Façonnières',
        'Morey-Saint-Denis premier cru Les Façonnières',
        'Morey-Saint-Denis 1er Cru Les Façonnières',
    ],
}


def apply_climat(rid, climat, local_name):
    p = f'data/regions/{rid}.json'
    d = load(p)
    d['classification']['year_created'] = {
        'value': None,
        'note': (
            'AOC Morey-Saint-Denis recognised 8 December 1936; premier cru climat list established 1943 (cahier X); '
            'general and premier cru parcel areas approved by INAO 3–4 November 1982 (cahier IV); homologated '
            'cahier des charges Décret n° 2011-1803 of 6 December 2011 (JORF 8 December 2011). Individual climat '
            'decree date is not stated separately in the checked documents.'
        ),
    }
    if rid == 'fr-morey-saint-denis-premier-cru-monts-luisants':
        d['grapes']['note'] = (
            'Still white and red (cahier III; no per-climat colour restriction). White: Chardonnay B and Pinot '
            'Blanc B, plus official per-climat exception permitting Aligoté B for whites from Monts Luisants '
            'parcels (cahier V.1b; old local usage, cahier X). Red: Pinot Noir N principal, with Chardonnay B, '
            'Pinot Blanc B, and Pinot Gris G accessory in mixed plantings only, total max 15% per parcel '
            '(Décret n° 2011-1803, cahier V).'
        )
    else:
        d['grapes']['note'] = (
            'Still white and red (cahier III; no per-climat colour restriction). White: Chardonnay B and Pinot '
            'Blanc B. Red: Pinot Noir N principal, with Chardonnay B, Pinot Blanc B, and Pinot Gris G accessory '
            'in mixed plantings only, total max 15% per parcel (Décret n° 2011-1803, cahier V).'
        )
    d['grapes']['sources'] = [CDC_MSD]
    d['history'] = {
        'text': (
            f'{local_name} is one of 20 classified premier cru climats (dénomination géographique complémentaire) '
            'within AOC Morey-Saint-Denis (Côte de Nuits, Côte-d’Or, Burgundy). AOC Morey-Saint-Denis was '
            'initially recognised by decree of 8 December 1936, the premier cru climat list was established in '
            '1943, the delimited general and premier cru parcel areas were approved by INAO on 3–4 November 1982, '
            'and the current cahier des charges was homologated by Décret n° 2011-1803 of 6 December 2011 (JORF '
            '8 December 2011). Still white and red wines are permitted at both village and premier cru level.'
        ),
        'key_dates': [
            {'year': 1936, 'event': 'AOC Morey-Saint-Denis initially recognised (decree of 8 December 1936)'},
            {'year': 1943, 'event': 'Premier cru climat list established (cahier X)'},
            {'year': 1982, 'event': 'Delimited general and premier cru parcel areas approved by INAO (3–4 November 1982)'},
            {'year': 2011, 'event': 'Homologated cahier des charges approved (Décret n° 2011-1803 of 6 December 2011, JORF 8 December 2011)'},
        ],
        'sources': [CDC_MSD],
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
            f'Morey-Saint-Denis 1er Cru {climat}',
            f'Morey-Saint-Denis Premier Cru {climat}',
            f'Morey-Saint-Denis {climat}',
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
