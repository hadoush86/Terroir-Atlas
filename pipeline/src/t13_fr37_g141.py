"""Tier 13, France DGC Pack 40 (Chablis Grand Cru), group 141 (29 Dec 2026): 7 grand cru climats (2,888 curated total).

Parent: fr-chablis-grand-cru. Curates all 7 official grand cru climats (7/7 match both directions,
exact spelling 7/7, no generic child needed — unclimated wine is the parent AOC): Blanchot, Bougros,
Grenouilles, Les Clos, Preuses, Valmur, Vaudésir. Still dry white only, 100% Chardonnay B exclusively
(arrêté of 24 October 2024, JORF 9 November 2024, BO MASAF 28 November 2024).
Run after t13_fr36_g140.py, before build_curated.py. Safe to run again: every value is set, not appended.
All CAVB/BO MASAF and Légifrance records cited here were read on 28 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

ACC = "2026-12-28"
S = lambda u, t, p, tier="official": {"url": u, "title": t, "publisher": p, "accessed": ACC, "tier": tier}

CDC_CGC = S(
    "https://www.cavb.fr/wp-content/uploads/2025/02/CDC_Chablisgrandcru_24.pdf",
    "Cahier des charges de l’AOC « Chablis grand cru » (arrêté du 24 octobre 2024, JORF 9 novembre 2024, BO MASAF 28 novembre 2024)",
    "Ministère de l’Agriculture (BO MASAF) via CAVB",
)
ARR_CGC_2024 = S(
    "https://www.legifrance.gouv.fr/jorf/jo/2024/11/9/0266",
    "JORF n° 0266 du 9 novembre 2024 (item 39) — Arrêté du 24 octobre 2024 homologuant le cahier des charges de l’AOC « Chablis grand cru »",
    "Légifrance / Journal officiel",
)

# (region_id, climat_name, name_local, extra_note, extra_aliases)
CLIMATS = [
    ('fr-chablis-grand-cru-blanchot', 'Blanchot', 'Chablis Grand Cru Blanchot',
     'Official cahier II spelling is singular « Blanchot » (not Blanchots); distinct from Chassagne-Montrachet premier cru Blanchot dessus.',
     ['Chablis Grand Cru Blanchots', 'Blanchots']),
    ('fr-chablis-grand-cru-bougros', 'Bougros', 'Chablis Grand Cru Bougros', '', []),
    ('fr-chablis-grand-cru-grenouilles', 'Grenouilles', 'Chablis Grand Cru Grenouilles',
     'Official cahier II spelling is « Grenouilles » without « Les ».',
     ['Chablis Grand Cru Les Grenouilles', 'Les Grenouilles']),
    ('fr-chablis-grand-cru-les-clos', 'Les Clos', 'Chablis Grand Cru Les Clos',
     'Official cahier II spelling includes the article « Les Clos ».',
     []),
    ('fr-chablis-grand-cru-preuses', 'Preuses', 'Chablis Grand Cru Preuses',
     'Official cahier II spelling is « Preuses » without « Les ».',
     ['Chablis Grand Cru Les Preuses', 'Les Preuses']),
    ('fr-chablis-grand-cru-valmur', 'Valmur', 'Chablis Grand Cru Valmur', '', []),
    ('fr-chablis-grand-cru-vaudesir', 'Vaudésir', 'Chablis Grand Cru Vaudésir',
     'Official cahier II spelling carries the acute accent « Vaudésir ».',
     []),
]


def apply_climat(rid, climat, local_name, extra_note, _aliases):
    p = f'data/regions/{rid}.json'
    d = load(p)
    srcs = [CDC_CGC, ARR_CGC_2024]
    d['classification']['year_created'] = {
        'value': 1938,
        'note': (
            'AOC Chablis grand cru initially recognised by decree of 13 January 1938 (cahier I); parcel area and '
            'climat particular parcel areas approved 30 November 2023 (IV.2, replacing 31 January 1978). Current '
            'cahier homologated by arrêté of 24 October 2024 (JORF 9 November 2024, BO MASAF 28 November 2024).'
        ),
    }
    d['grapes']['permitted'] = ['chardonnay-blanc']
    d['grapes']['note'] = (
        'Still dry white only (cahier III, V & IX.1a): Chardonnay B exclusively (100%, locally beaunois; no '
        'accessory varieties). Finished wine ≤3 g/l fermentable sugar (or ≤4 g/l if total acidity ≥55.10 meq/l).'
    )
    d['grapes']['sources'] = srcs
    note_part = f' {extra_note}' if extra_note else ''
    d['history'] = {
        'text': (
            f'{climat} is one of 7 official grand cru climats of AOC Chablis grand cru (cahier II; 7/7 mapped; '
            f'each climat name indicates origin from that climat’s particular parcel area only, IV.2b).{note_part} '
            'AOC Chablis grand cru was recognised by decree of 13 January 1938 on 7 historic lieux-dits in the '
            'commune of Chablis (parcel areas approved 30 November 2023; current cahier homologated by arrêté '
            'of 24 October 2024, JORF 9 November 2024). Still dry white only, 100% Chardonnay.'
        ),
        'key_dates': [
            {'year': 1938, 'event': 'AOC Chablis grand cru initially recognised on 7 historic lieux-dits (decree of 13 January 1938)'},
            {'year': 2023, 'event': 'Parcel area and climat particular parcel areas approved (30 November 2023)'},
            {'year': 2024, 'event': 'Current cahier homologated (arrêté of 24 October 2024, JORF 9 November 2024)'},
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
    for rid, climat, local_name, _en, extra_aliases in CLIMATS:
        e = by['region', rid]
        cands = [local_name, climat, f'Chablis {climat}'] + extra_aliases
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in cands) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for row in CLIMATS:
        apply_climat(*row)
    search_names()
    print(len(CLIMATS), 'regions')
