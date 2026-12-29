"""Tier 13, France DGC Pack 20 (Corton), group 121 (28 Dec 2026): 24 named grand cru climats (2,637 curated total).

Parent: fr-corton. No generic/non-climat entries in repo; all 24 children are named grand cru climats (red-only mention).
Run after t13_fr16_g120.py, before build_curated.py. Safe to run again: every value is set, not appended.
All INAO / eAmbrosia records cited here were read on 28 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

ACC = "2026-12-28"
S = lambda u, t, p, tier="official": {"url": u, "title": t, "publisher": p, "accessed": ACC, "tier": tier}

CDC_CRT = S(
    "https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/3166",
    "Cahier des charges de l’AOC Corton (homologué par décret n° 2011-1390 du 26 octobre 2011, JORF 29 octobre 2011)",
    "INAO / Ministère de l’Agriculture, via European Commission eAmbrosia",
)

CLIMATS = [
    ('fr-corton-basses-mourottes', 'Basses Mourottes', 'Corton Basses Mourottes'),
    ('fr-corton-clos-des-meix', 'Clos des Meix', 'Corton Clos des Meix'),
    ('fr-corton-hautes-mourottes', 'Hautes Mourottes', 'Corton Hautes Mourottes'),
    ('fr-corton-la-toppe-au-vert', 'La Toppe au Vert', 'Corton La Toppe au Vert'),
    ('fr-corton-la-vigne-au-saint', 'La Vigne au Saint', 'Corton La Vigne au Saint'),
    ('fr-corton-le-clos-du-roi', 'Le Clos du Roi', 'Corton Le Clos du Roi'),
    ('fr-corton-le-corton', 'Le Corton', 'Corton Le Corton'),
    ('fr-corton-le-meix-lallemand', 'Le Meix Lallemand', 'Corton Le Meix Lallemand'),
    ('fr-corton-le-rognet-et-corton', 'Le Rognet et Corton', 'Corton Le Rognet et Corton'),
    ('fr-corton-les-bressandes', 'Les Bressandes', 'Corton Les Bressandes'),
    ('fr-corton-les-carrieres', 'Les Carrières', 'Corton Les Carrières'),
    ('fr-corton-les-chaumes', 'Les Chaumes', 'Corton Les Chaumes'),
    ('fr-corton-les-combes', 'Les Combes', 'Corton Les Combes'),
    ('fr-corton-les-fietres', 'Les Fiètres', 'Corton Les Fiètres'),
    ('fr-corton-les-grandes-lolieres', 'Les Grandes Lolières', 'Corton Les Grandes Lolières'),
    ('fr-corton-les-greves', 'Les Grèves', 'Corton Les Grèves'),
    ('fr-corton-les-languettes', 'Les Languettes', 'Corton Les Languettes'),
    ('fr-corton-les-marechaudes', 'Les Maréchaudes', 'Corton Les Maréchaudes'),
    ('fr-corton-les-moutottes', 'Les Moutottes', 'Corton Les Moutottes'),
    ('fr-corton-les-paulands', 'Les Paulands', 'Corton Les Paulands'),
    ('fr-corton-les-perrieres', 'Les Perrières', 'Corton Les Perrières'),
    ('fr-corton-les-pougets', 'Les Pougets', 'Corton Les Pougets'),
    ('fr-corton-les-renardes', 'Les Renardes', 'Corton Les Renardes'),
    ('fr-corton-les-vergennes', 'Les Vergennes', 'Corton Les Vergennes'),
]

# Bare names colliding with existing Burgundy 1er cru entries in search.json
SKIP_BARE = {
    'fr-corton-les-bressandes',
    'fr-corton-les-carrieres',
    'fr-corton-les-chaumes',
    'fr-corton-les-combes',
    'fr-corton-les-greves',
    'fr-corton-les-perrieres',
}


def apply_climat(rid, climat, local_name):
    p = f'data/regions/{rid}.json'
    d = load(p)
    d['classification']['year_created'] = {
        'value': None,
        'note': (
            'AOC Corton Grand Cru recognised 31 July 1937; general and climat parcel areas approved by INAO '
            '20 September 1984 (cahier IV.2); homologated cahier des charges Décret n° 2011-1390 of '
            '26 October 2011 (JORF 29 October 2011). Individual climat decree date is not stated separately '
            'in the checked documents.'
        ),
    }
    d['grapes']['note'] = (
        'Still red only for Corton + climat name (cahier III; white wine from climat parcels cannot carry a '
        'climat name under the Corton cahier). Red grapes: Pinot Noir N principal, with Chardonnay B, Pinot '
        'Blanc B, and Pinot Gris G accessory interplanted only, total max 15% per parcel '
        '(Décret n° 2011-1390, cahier V & IX.1a).'
    )
    d['grapes']['sources'] = [CDC_CRT]
    d['history'] = {
        'text': (
            f'{local_name} is one of 24 classified grand cru climats (dénomination géographique complémentaire) '
            'within AOC Corton (Côte de Beaune, Côte-d’Or, Burgundy). AOC Corton was initially recognised by '
            'decree of 31 July 1937, the delimited general and climat parcel areas were approved by INAO on '
            '20 September 1984, and the current cahier des charges was homologated by Décret n° 2011-1390 of '
            '26 October 2011 (JORF 29 October 2011). While parent AOC Corton permits both still red and still '
            'white wines, climat-named Corton wines are still red only.'
        ),
        'key_dates': [
            {'year': 1937, 'event': 'AOC Corton Grand Cru initially recognised (decree of 31 July 1937)'},
            {'year': 1984, 'event': 'Delimited general and climat parcel areas approved by INAO (20 September 1984)'},
            {'year': 2011, 'event': 'Homologated cahier des charges approved (Décret n° 2011-1390 of 26 October 2011, JORF 29 October 2011)'},
        ],
        'sources': [CDC_CRT],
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
            f'Corton Grand Cru {climat}',
        ]
        # Add short form without leading "Les " (e.g. "Corton Bressandes", "Corton Renardes")
        if climat.startswith('Les '):
            cands.append(f'Corton {climat[4:]}')
        if rid not in SKIP_BARE:
            cands.append(climat)
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in cands) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, climat, local_name in CLIMATS:
        apply_climat(rid, climat, local_name)
    search_names()
    print(len(CLIMATS), 'regions')
