"""Tier 13, France DGC Pack 28 (Aloxe-Corton), group 129 (28 Dec 2026): 14 named premier cru climats (2,772 curated total).

Parent: fr-aloxe-corton. Generic premier cru entry fr-aloxe-corton-premier-cru is excluded as a flagged non-guide.
Run after t13_fr24_g128.py, before build_curated.py. Safe to run again: every value is set, not appended.
All INAO / BIVB records cited here were read on 28 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

ACC = "2026-12-28"
S = lambda u, t, p, tier="official": {"url": u, "title": t, "publisher": p, "accessed": ACC, "tier": tier}

CDC_AC = S(
    "https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/6074",
    "Cahier des charges de l’AOC Aloxe-Corton (homologué par décret n° 2011-1369 du 24 octobre 2011, JORF 27 octobre 2011)",
    "INAO / Ministère de l’Agriculture, via European Commission eAmbrosia",
)

# (region_id, official_climat_name, display_local_name) — all 14 still white or red (cahier III)
# Note: repo ID fr-aloxe-corton-premier-cru-les-chaillots-blanc retains its slug; official cahier climat name is Les Chaillots (white or red).
CLIMATS = [
    ('fr-aloxe-corton-premier-cru-clos-des-marechaudes', 'Clos des Maréchaudes', 'Aloxe-Corton premier cru Clos des Maréchaudes'),
    ('fr-aloxe-corton-premier-cru-clos-du-chapitre', 'Clos du Chapitre', 'Aloxe-Corton premier cru Clos du Chapitre'),
    ('fr-aloxe-corton-premier-cru-la-coutiere', 'La Coutière', 'Aloxe-Corton premier cru La Coutière'),
    ('fr-aloxe-corton-premier-cru-la-marechaude', 'La Maréchaude', 'Aloxe-Corton premier cru La Maréchaude'),
    ('fr-aloxe-corton-premier-cru-la-toppe-au-vert', 'La Toppe au Vert', 'Aloxe-Corton premier cru La Toppe au Vert'),
    ('fr-aloxe-corton-premier-cru-les-chaillots-blanc', 'Les Chaillots', 'Aloxe-Corton premier cru Les Chaillots'),
    ('fr-aloxe-corton-premier-cru-les-fournieres', 'Les Fournières', 'Aloxe-Corton premier cru Les Fournières'),
    ('fr-aloxe-corton-premier-cru-les-guerets', 'Les Guérets', 'Aloxe-Corton premier cru Les Guérets'),
    ('fr-aloxe-corton-premier-cru-les-marechaudes', 'Les Maréchaudes', 'Aloxe-Corton premier cru Les Maréchaudes'),
    ('fr-aloxe-corton-premier-cru-les-moutottes', 'Les Moutottes', 'Aloxe-Corton premier cru Les Moutottes'),
    ('fr-aloxe-corton-premier-cru-les-paulands', 'Les Paulands', 'Aloxe-Corton premier cru Les Paulands'),
    ('fr-aloxe-corton-premier-cru-les-petites-folieres', 'Les Petites Folières', 'Aloxe-Corton premier cru Les Petites Folières'),
    ('fr-aloxe-corton-premier-cru-les-valozieres', 'Les Valozières', 'Aloxe-Corton premier cru Les Valozières'),
    ('fr-aloxe-corton-premier-cru-les-vercots', 'Les Vercots', 'Aloxe-Corton premier cru Les Vercots'),
]

# Collisions: Clos du Chapitre -> Gevrey-Chambertin/Fixin; La Maréchaude -> Pouilly-Fuissé;
# La Toppe au Vert, Les Maréchaudes, Les Moutottes, Les Paulands -> Corton grand cru climats
SKIP_BARE = {
    'fr-aloxe-corton-premier-cru-clos-du-chapitre',
    'fr-aloxe-corton-premier-cru-la-marechaude',
    'fr-aloxe-corton-premier-cru-la-toppe-au-vert',
    'fr-aloxe-corton-premier-cru-les-marechaudes',
    'fr-aloxe-corton-premier-cru-les-moutottes',
    'fr-aloxe-corton-premier-cru-les-paulands',
}

EXTRA_ALIASES = {
    'fr-aloxe-corton-premier-cru-les-chaillots-blanc': [
        'Les Chaillots blanc',
        'Aloxe-Corton Les Chaillots blanc',
        'Aloxe-Corton 1er Cru Les Chaillots blanc',
        'Aloxe-Corton premier cru Les Chaillots blanc',
        'Aloxe-Corton Chaillots',
    ],
    'fr-aloxe-corton-premier-cru-les-fournieres': [
        'Aloxe-Corton Fournières',
        'Aloxe-Corton 1er Cru Fournières',
    ],
    'fr-aloxe-corton-premier-cru-les-marechaudes': [
        'Aloxe-Corton Maréchaudes',
        'Aloxe-Corton 1er Cru Maréchaudes',
    ],
    'fr-aloxe-corton-premier-cru-les-paulands': [
        'Aloxe-Corton Paulands',
        'Aloxe-Corton 1er Cru Paulands',
    ],
    'fr-aloxe-corton-premier-cru-les-valozieres': [
        'Aloxe-Corton Valozières',
        'Aloxe-Corton 1er Cru Valozières',
    ],
    'fr-aloxe-corton-premier-cru-les-vercots': [
        'Aloxe-Corton Vercots',
        'Aloxe-Corton 1er Cru Vercots',
    ],
}


def apply_climat(rid, climat, local_name):
    p = f'data/regions/{rid}.json'
    d = load(p)
    d['classification']['year_created'] = {
        'value': None,
        'note': (
            'AOC Aloxe-Corton recognised 11 March 1938; premier cru climat list recognised 1943; delimited parcel '
            'and premier cru areas approved by INAO 18 February 1982 (cahier IV); current cahier des charges '
            'homologated by Décret n° 2011-1369 of 24 October 2011 (JORF 27 October 2011). Individual climat '
            'decree date is not stated separately in the checked documents.'
        ),
    }
    d['grapes']['note'] = (
        'Still white or red permitted (Décret n° 2011-1369, cahier III, no per-climat colour restriction). '
        'White (cahier V & IX): Chardonnay B principal, Pinot Blanc B accessory (≤10% of encépagement, ≤30% '
        'of white blend). Red: Pinot Noir N principal, with Chardonnay B, Pinot Blanc B, and Pinot Gris G '
        'accessory in mixed plantings only (≤15% per parcel).'
    )
    d['grapes']['sources'] = [CDC_AC]
    d['history'] = {
        'text': (
            f'{local_name} is one of 14 classified premier cru climats (dénomination géographique complémentaire) '
            'within AOC Aloxe-Corton (Côte de Beaune, Côte-d’Or, Burgundy). AOC Aloxe-Corton was initially '
            'recognised by decree of 11 March 1938, its premier cru climat list was recognised in 1943, the '
            'delimited parcel and premier cru areas were approved by INAO on 18 February 1982, and the current '
            'cahier des charges was homologated by Décret n° 2011-1369 of 24 October 2011 (JORF 27 October 2011). '
            'Still white and red wines are permitted with no per-climat colour restriction.'
        ),
        'key_dates': [
            {'year': 1938, 'event': 'AOC Aloxe-Corton initially recognised (decree of 11 March 1938)'},
            {'year': 1943, 'event': 'Premier cru climat list recognised'},
            {'year': 1982, 'event': 'Delimited parcel and premier cru areas approved by INAO (18 February 1982)'},
            {'year': 2011, 'event': 'Cahier des charges homologated by Décret n° 2011-1369 (24 October 2011, JORF 27 October 2011)'},
        ],
        'sources': [CDC_AC],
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
            f'Aloxe-Corton 1er Cru {climat}',
            f'Aloxe-Corton Premier Cru {climat}',
            f'Aloxe-Corton {climat}',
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
