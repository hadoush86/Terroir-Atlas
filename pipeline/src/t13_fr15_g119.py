"""Tier 13, France DGC Pack 18 (Savigny-lès-Beaune), group 119 (28 Dec 2026): 22 named premier cru climats (2,591 curated total).

Parent: fr-savigny-les-beaune. Non-climat entries fr-savigny-les-beaune-premier-cru (generic level) and
fr-savigny-les-beaune-ou-savigny-les-beaune-cote-de-beaune (Côte de Beaune red-only DGC) are excluded.
Run after t13_fr14_g118.py, before build_curated.py. Safe to run again: every value is set, not appended.
All INAO / eAmbrosia / Légifrance records cited here were read on 28 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

ACC = "2026-12-28"
S = lambda u, t, p, tier="official": {"url": u, "title": t, "publisher": p, "accessed": ACC, "tier": tier}

CDC_SLB = S(
    "https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/5370",
    "Cahier des charges de l’AOC Savigny-lès-Beaune (homologué par décret n° 2011-1792 du 5 décembre 2011, JORF 7 décembre 2011)",
    "INAO / Ministère de l’agriculture, via European Commission eAmbrosia",
)
JORF_SLB = S(
    "https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000024926335/2011-12-07",
    "Décret n° 2011-1792 du 5 décembre 2011 homologuant le cahier des charges de l’AOC Savigny-lès-Beaune (JORF 7 décembre 2011)",
    "Légifrance, République française",
)

CLIMATS = [
    ('fr-savigny-les-beaune-premier-cru-aux-clous', 'Aux Clous', 'Savigny-lès-Beaune premier cru Aux Clous'),
    ('fr-savigny-les-beaune-premier-cru-aux-fourneaux', 'Aux Fourneaux', 'Savigny-lès-Beaune premier cru Aux Fourneaux'),
    ('fr-savigny-les-beaune-premier-cru-aux-gravains', 'Aux Gravains', 'Savigny-lès-Beaune premier cru Aux Gravains'),
    ('fr-savigny-les-beaune-premier-cru-aux-guettes', 'Aux Guettes', 'Savigny-lès-Beaune premier cru Aux Guettes'),
    ('fr-savigny-les-beaune-premier-cru-aux-serpentieres', 'Aux Serpentières', 'Savigny-lès-Beaune premier cru Aux Serpentières'),
    ('fr-savigny-les-beaune-premier-cru-basses-vergelesses', 'Basses Vergelesses', 'Savigny-lès-Beaune premier cru Basses Vergelesses'),
    ('fr-savigny-les-beaune-premier-cru-bataillere', 'Bataillère', 'Savigny-lès-Beaune premier cru Bataillère'),
    ('fr-savigny-les-beaune-premier-cru-champ-chevrey', 'Champ Chevrey', 'Savigny-lès-Beaune premier cru Champ Chevrey'),
    ('fr-savigny-les-beaune-premier-cru-la-dominode', 'La Dominode', 'Savigny-lès-Beaune premier cru La Dominode'),
    ('fr-savigny-les-beaune-premier-cru-les-charnieres', 'Les Charnières', 'Savigny-lès-Beaune premier cru Les Charnières'),
    ('fr-savigny-les-beaune-premier-cru-les-hauts-jarrons', 'Les Hauts Jarrons', 'Savigny-lès-Beaune premier cru Les Hauts Jarrons'),
    ('fr-savigny-les-beaune-premier-cru-les-hauts-marconnets', 'Les Hauts Marconnets', 'Savigny-lès-Beaune premier cru Les Hauts Marconnets'),
    ('fr-savigny-les-beaune-premier-cru-les-jarrons', 'Les Jarrons', 'Savigny-lès-Beaune premier cru Les Jarrons'),
    ('fr-savigny-les-beaune-premier-cru-les-lavieres', 'Les Lavières', 'Savigny-lès-Beaune premier cru Les Lavières'),
    ('fr-savigny-les-beaune-premier-cru-les-marconnets', 'Les Marconnets', 'Savigny-lès-Beaune premier cru Les Marconnets'),
    ('fr-savigny-les-beaune-premier-cru-les-narbantons', 'Les Narbantons', 'Savigny-lès-Beaune premier cru Les Narbantons'),
    ('fr-savigny-les-beaune-premier-cru-les-peuillets', 'Les Peuillets', 'Savigny-lès-Beaune premier cru Les Peuillets'),
    ('fr-savigny-les-beaune-premier-cru-les-rouvrettes', 'Les Rouvrettes', 'Savigny-lès-Beaune premier cru Les Rouvrettes'),
    ('fr-savigny-les-beaune-premier-cru-les-talmettes', 'Les Talmettes', 'Savigny-lès-Beaune premier cru Les Talmettes'),
    ('fr-savigny-les-beaune-premier-cru-les-vergelesses', 'Les Vergelesses', 'Savigny-lès-Beaune premier cru Les Vergelesses'),
    ('fr-savigny-les-beaune-premier-cru-petits-godeaux', 'Petits Godeaux', 'Savigny-lès-Beaune premier cru Petits Godeaux'),
    ('fr-savigny-les-beaune-premier-cru-redrescul', 'Redrescul', 'Savigny-lès-Beaune premier cru Redrescul'),
]

# Les Marconnets collides with fr-beaune-premier-cru-les-marconnets
SKIP_BARE = {'fr-savigny-les-beaune-premier-cru-les-marconnets'}

EXTRA_ALIASES = {
    'fr-savigny-les-beaune-premier-cru-bataillere': [
        'Bataillière',
        'Savigny-lès-Beaune premier cru Bataillière',
        'Savigny-lès-Beaune 1er Cru Bataillière',
        'Savigny-lès-Beaune Bataillière',
    ],
}


def apply_climat(rid, climat, local_name):
    p = f'data/regions/{rid}.json'
    d = load(p)
    d['classification']['year_created'] = {
        'value': None,
        'note': (
            'AOC Savigny-lès-Beaune recognised 31 July 1937; premier cru climat list recognised 1943 (cahier X); '
            'general and premier cru parcel areas approved by INAO 14 February 1985 (cahier IV.2); homologated '
            'cahier des charges Décret n° 2011-1792 of 5 December 2011 (JORF 7 December 2011). Individual climat '
            'decree date is not stated separately in the checked documents.'
        ),
    }
    d['grapes']['note'] = (
        'Still white and red (cahier III; no per-climat colour restriction stated). White: Chardonnay B and '
        'Pinot Blanc B (no principal/accessory split stated). Red: Pinot Noir N principal, with Chardonnay B, '
        'Pinot Blanc B, and Pinot Gris G accessory interplanted only, total max 15% per parcel '
        '(Décret n° 2011-1792, cahier V).'
    )
    d['grapes']['sources'] = [CDC_SLB]
    d['history'] = {
        'text': (
            f'{local_name} is one of 22 classified premier cru climats (dénomination géographique complémentaire) '
            'within AOC Savigny-lès-Beaune (Côte de Beaune, Côte-d’Or, Burgundy). Vines in Savigny-lès-Beaune are '
            'attested in the 10th century (947); AOC Savigny-lès-Beaune was initially recognised by decree of '
            '31 July 1937, the premier cru climat list was recognised in 1943, the delimited general and premier '
            'cru parcel areas were approved by INAO on 14 February 1985, and the current cahier des charges was '
            'homologated by Décret n° 2011-1792 of 5 December 2011 (JORF 7 December 2011). Still white and red '
            'wines are permitted at both village and premier cru level.'
        ),
        'key_dates': [
            {'year': 1937, 'event': 'AOC Savigny-lès-Beaune initially recognised (decree of 31 July 1937)'},
            {'year': 1943, 'event': 'Premier cru climat list recognised (cahier X)'},
            {'year': 1985, 'event': 'Delimited general and premier cru parcel areas approved by INAO (14 February 1985)'},
            {'year': 2011, 'event': 'Homologated cahier des charges approved (Décret n° 2011-1792 of 5 December 2011, JORF 7 December 2011)'},
        ],
        'sources': [CDC_SLB, JORF_SLB],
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
            f'Savigny-lès-Beaune 1er Cru {climat}',
            f'Savigny-lès-Beaune Premier Cru {climat}',
            f'Savigny-lès-Beaune {climat}',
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
