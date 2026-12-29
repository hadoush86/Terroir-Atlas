"""Tier 13, France DGC Pack 53 (Pouilly-Loché), group 154 (29 Dec 2026): 1 premier cru climat (1,743 curated total).

Parent: fr-pouilly-loche (withdrawn in ta-v10-343; left untouched).
Generic entry fr-pouilly-loche-premier-cru excluded (mention level sharing the same parcel area as Les Mûres).
Curates the sole official premier cru climat « Les Mûres » (still dry white only, 100% Chardonnay B; premier cru
introduced by arrêté of 18 November 2024, JORF 21 November 2024, BO Agri 28 November 2024; PDO-FR-A0652).
Case fix: name.local and search title updated from 'les Mûres' (INAO PNO draft) to 'Les Mûres' (final BO cahier).
Run after t13_fr49_g153.py, before build_curated.py. Safe to run again: every value is set, not appended.
All BO Agri / Légifrance records cited here were read on 28 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

ACC = "2026-12-28"
S = lambda u, t, p, tier="official": {"url": u, "title": t, "publisher": p, "accessed": ACC, "tier": tier}

CDC_PL = S(
    "https://info.agriculture.gouv.fr/boagri/document_administratif-e3cbcf4c-2303-4444-a37e-ec66b3910e6b/telechargement",
    "Cahier des charges de l’AOP « Pouilly-Loché » (arrêté du 18 novembre 2024, JORF 21 novembre 2024, BO Agri 28 novembre 2024)",
    "Ministère de l’Agriculture (BO Agri) / INAO",
)
JO_PL_2024 = S(
    "https://www.legifrance.gouv.fr/jorf/jo/2024/11/21/0275",
    "JORF n°0275 du 21 novembre 2024 (arrêté du 18 novembre 2024 homologuant le cahier des charges « Pouilly-Loché »)",
    "Légifrance / Journal officiel",
)

CLIMATS = [
    (
        'fr-pouilly-loche-premier-cru-les-mures',
        'Les Mûres',
        'Pouilly-Loché premier cru Les Mûres',
        ['Pouilly-Loché premier cru Les Mûres', 'Pouilly-Loché premier cru les Mûres', 'Pouilly-Loché Les Mûres', 'Les Mûres'],
    ),
]


def apply_climat(rid, climat, local_name, _aliases):
    p = f'data/regions/{rid}.json'
    d = load(p)
    srcs = [CDC_PL, JO_PL_2024]
    d['name']['local'] = local_name
    d['classification']['year_created'] = {
        'value': 2024,
        'unit': 'year',
        'note': (
            'Premier cru status introduced for Pouilly-Loché by arrêté of 18 November 2024 (JORF 21 November 2024, '
            'BO Agri 28 November 2024; premier cru parcel area approved 25 June 2024). AOC Pouilly-Loché was '
            'initially recognised by decree of 27 April 1940 (village parcel area approved 23 November 2016).'
        ),
        'sources': srcs,
    }
    d['grapes']['permitted'] = ['chardonnay-blanc']
    d['grapes']['note'] = 'Still dry white only (cahier III & V): Chardonnay B exclusively (100%), village and premier cru alike.'
    d['grapes']['sources'] = srcs
    d['history'] = {
        'text': (
            f'{climat} is the sole official premier cru climat of AOP Pouilly-Loché (cahier II; sole commune '
            'Mâcon, former Loché, Saône-et-Loire). Recognised by judgment in 1931 and by AOC decree of '
            '27 April 1940; premier cru introduced by arrêté of 18 November 2024 (parcel area approved '
            '25 June 2024, JORF 21 November 2024, BO Agri 28 November 2024).'
        ),
        'key_dates': [
            {'year': 1940, 'event': 'AOC Pouilly-Loché recognised (decree of 27 April 1940)'},
            {'year': 2024, 'event': 'Premier cru introduced (arrêté of 18 November 2024, JORF 21 November 2024; parcel area 25 June 2024)'},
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
    for rid, _climat, local_name, aliases in CLIMATS:
        e = by['region', rid]
        e['t'] = local_name
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in aliases) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for row in CLIMATS:
        apply_climat(*row)
    search_names()
    print(len(CLIMATS), 'regions')
