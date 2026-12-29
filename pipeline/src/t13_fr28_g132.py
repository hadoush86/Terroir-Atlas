"""Tier 13, France DGC Pack 31 (Ladoix), group 132 (29 Dec 2026): 11 named premier cru climats (2,809 curated total).

Parent: fr-ladoix. All 11 official premier cru climats match repo children 11/11 with exact spelling:
5 white-or-red (Basses Mourottes, Hautes Mourottes, La Corvée, La Micaude, Le Clou d'Orge),
3 red-only (Bois Roussot, Les Buis, Les Joyeuses), and 3 white-only (En Naget, Le Rognet et Corton,
Les Grêchons et Foutrières). Excluded non-climat entries (consistent with Groups 123, 125, and 130):
fr-ladoix-premier-cru (generic premier cru level entry) and fr-ladoix-ou-ladoix-cote-de-beaune
(red-only « Côte de Beaune » DGC entry).
Run after t13_fr27_g131.py, before build_curated.py. Safe to run again: every value is set, not appended.
All INAO / Légifrance records cited here were read on 28 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

ACC = "2026-12-28"
S = lambda u, t, p, tier="official": {"url": u, "title": t, "publisher": p, "accessed": ACC, "tier": tier}

CDC_LDX = S(
    "https://extranet.inao.gouv.fr/fichier/pno-CDC-Ladoix-cn260212.pdf",
    "Cahier des charges de l’AOC Ladoix (PNO CN INAO du 12 février 2026; homologué par arrêté du 2 septembre 2026)",
    "Institut national de l’origine et de la qualité (INAO)",
)
JORF_LDX_2026 = S(
    "https://www.legifrance.gouv.fr/jorf/jo/id/JORFCONT000054796555",
    "JORF n° 0207 du 5 septembre 2026 (arrêté du 2 septembre 2026 homologuant le cahier des charges de l’AOC Ladoix)",
    "Légifrance / Ministère de l’Agriculture",
)
DEC_LDX_2011 = S(
    "https://www.legifrance.gouv.fr/loda/id/JORFTEXT000024810292/",
    "Décret n° 2011-1559 du 15 novembre 2011 relatif à l’AOC « Ladoix » (tableau des climats et communes)",
    "Légifrance / Ministère de l’Agriculture",
)

# (region_id, climat_name, name_local, colour_key, extra_note)
# colour_key: 'wr' (white or red), 'r' (red only), 'w' (white only)
CLIMATS = [
    ('fr-ladoix-premier-cru-basses-mourottes', 'Basses Mourottes', 'Ladoix premier cru Basses Mourottes', 'wr',
     '2011 climat table lists lieudits Les Carrières (en partie) and Basses Mourottes (en partie).'),
    ('fr-ladoix-premier-cru-bois-roussot', 'Bois Roussot', 'Ladoix premier cru Bois Roussot', 'r', ''),
    ('fr-ladoix-premier-cru-en-naget', 'En Naget', 'Ladoix premier cru En Naget', 'w', ''),
    ('fr-ladoix-premier-cru-hautes-mourottes', 'Hautes Mourottes', 'Ladoix premier cru Hautes Mourottes', 'wr',
     '2026 cahier XI: 3-year transitional premier cru rights for parcels section AH 112 en partie, 113, and 116 from the 2026 harvest (commune of section AH not stated in text read).'),
    ('fr-ladoix-premier-cru-la-corvee', 'La Corvée', 'Ladoix premier cru La Corvée', 'wr', ''),
    ('fr-ladoix-premier-cru-la-micaude', 'La Micaude', 'Ladoix premier cru La Micaude', 'wr', ''),
    ('fr-ladoix-premier-cru-le-clou-d-orge', "Le Clou d'Orge", "Ladoix premier cru Le Clou d'Orge", 'wr', ''),
    ('fr-ladoix-premier-cru-le-rognet-et-corton', 'Le Rognet et Corton', 'Ladoix premier cru Le Rognet et Corton', 'w',
     'Cahier X records 1921 history on the Montagne de Corton, but states no entitlement relationship to Corton grand cru AOC; « Corton » here is part of the climat name only.'),
    ('fr-ladoix-premier-cru-les-buis', 'Les Buis', 'Ladoix premier cru Les Buis', 'r', ''),
    ('fr-ladoix-premier-cru-les-grechons-et-foutrieres', 'Les Grêchons et Foutrières', 'Ladoix premier cru Les Grêchons et Foutrières', 'w',
     'Official full cahier name (some BIVB sheets shorten this to Les Grêchons).'),
    ('fr-ladoix-premier-cru-les-joyeuses', 'Les Joyeuses', 'Ladoix premier cru Les Joyeuses', 'r', ''),
]

# Skip bare aliases that collide with existing Corton grand cru / other village entries in search.json
SKIP_BARE = {
    'fr-ladoix-premier-cru-basses-mourottes',      # collides with fr-corton-basses-mourottes
    'fr-ladoix-premier-cru-hautes-mourottes',      # collides with fr-corton-hautes-mourottes
    'fr-ladoix-premier-cru-le-rognet-et-corton',   # collides with fr-corton-le-rognet-et-corton
}

EXTRA_ALIASES = {
    'fr-ladoix-premier-cru-les-grechons-et-foutrieres': [
        'Ladoix premier cru Les Grêchons',
        'Ladoix premier cru Les Grechons',
        'Les Grêchons',
        'Les Grechons',
    ],
    'fr-ladoix-premier-cru-le-clou-d-orge': [
        "Ladoix premier cru Le Clou d'Orge",
        "Le Clou d'Orge",
    ],
}

GRAPE_NOTES = {
    'wr': (
        'Still white or red (cahier III & V, IX.1°a). White: Chardonnay B and Pinot Blanc B principal, '
        'Pinot Gris G accessory (≤10% encépagement at holding level, ≤30% in white assemblage). '
        'Red: Pinot Noir N principal, Chardonnay B, Pinot Blanc B, and Pinot Gris G accessories in '
        'mixed plantings only (≤15% total per parcel).'
    ),
    'r': (
        'Still red only (cahier III & V). Pinot Noir N principal, with Chardonnay B, Pinot Blanc B, '
        'and Pinot Gris G accessories in mixed plantings only (≤15% total per parcel).'
    ),
    'w': (
        'Still white only (cahier III & V, IX.1°a). Chardonnay B and Pinot Blanc B principal, '
        'Pinot Gris G accessory (≤10% encépagement at holding level, ≤30% in white assemblage).'
    ),
}

COLOUR_SUMMARIES = {
    'wr': 'Still white or red wine is permitted under cahier III.',
    'r': 'Still red wine only is permitted under cahier III.',
    'w': 'Still white wine only is permitted under cahier III.',
}


def apply_climat(rid, climat, local_name, ckey, extra_note):
    p = f'data/regions/{rid}.json'
    d = load(p)
    srcs = [CDC_LDX, JORF_LDX_2026, DEC_LDX_2011]
    d['classification']['year_created'] = {
        'value': 1943,
        'note': (
            'AOC Ladoix recognised 31 July 1937; premier cru climat list approved by INAO national committee '
            'in 1943 (cahier X). Current cahier homologated by arrêté of 2 September 2026 (JORF 5 September 2026), '
            'amending Décret n° 2011-1559 of 15 November 2011.'
        ),
    }
    if ckey == 'w':
        d['grapes']['permitted'] = ['chardonnay-blanc', 'pinot-blanc', 'pinot-gris']
    elif ckey == 'r':
        d['grapes']['permitted'] = ['pinot-noir', 'chardonnay-blanc', 'pinot-blanc', 'pinot-gris']
    d['grapes']['note'] = GRAPE_NOTES[ckey]
    d['grapes']['sources'] = srcs
    note_tail = f' {extra_note}' if extra_note else ''
    d['history'] = {
        'text': (
            f'{climat} is one of 11 classified premier cru climats of AOC Ladoix (2011 table: commune of '
            'Ladoix-Serrigny; 2026 parent geographic area adds Magny-les-Villers without restating per-climat '
            'communes). AOC Ladoix was recognised by decree of 31 July 1937, the premier cru list was approved '
            'in 1943, and the current cahier was homologated by arrêté of 2 September 2026 (JORF 5 September 2026). '
            f'{COLOUR_SUMMARIES[ckey]}{note_tail}'
        ),
        'key_dates': [
            {'year': 1937, 'event': 'AOC Ladoix recognised (decree of 31 July 1937)'},
            {'year': 1943, 'event': 'Premier cru climat list approved by INAO national committee'},
            {'year': 2011, 'event': 'Décret n° 2011-1559 (15 November 2011) published climat/commune/colour table'},
            {'year': 2026, 'event': 'Amended cahier homologated (arrêté of 2 September 2026, JORF 5 September 2026)'},
        ],
        'sources': srcs,
    }
    d['completeness']['missing'] = [
        m for m in d['completeness']['missing'] if m in ('boundary', 'hierarchy')
    ] + ['sommelier layer', 'soil units from an official soil map']
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')


def search_names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, climat, local_name, _ck, _en in CLIMATS:
        e = by['region', rid]
        cands = [local_name]
        if rid not in SKIP_BARE:
            cands.append(climat)
        cands += EXTRA_ALIASES.get(rid, [])
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in cands) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, climat, local_name, ckey, extra_note in CLIMATS:
        apply_climat(rid, climat, local_name, ckey, extra_note)
    search_names()
    print(len(CLIMATS), 'regions')
