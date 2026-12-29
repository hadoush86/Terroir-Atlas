"""Tier 13, France DGC Pack 47 (Pouilly-Vinzelles), group 148 (29 Dec 2026): 3 premier cru climats (1,725 curated total).

Parent: fr-pouilly-vinzelles (withdrawn in ta-v10-343; left untouched).
Curates all 3 official premier cru climats (3/3 match both directions, exact spelling 3/3; generic
fr-pouilly-vinzelles-premier-cru excluded as flagged non-climat entry): Les Longeays, Les Pétaux, Les Quarts.
Still dry white only, 100% Chardonnay B exclusively; premier cru introduced by arrêté of 18 November 2024
(JORF 20 November 2024, BO Agri 28 November 2024; EU PDO-FR-A0936-AM01 C/2025/5776, 7 August 2025), sole
commune Vinzelles (Mâcon/Loché removed).
Run after t13_fr43_g147.py, before build_curated.py. Safe to run again: every value is set, not appended.
All BO Agri, Légifrance and EUR-Lex records cited here were read on 28 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

ACC = "2026-12-28"
S = lambda u, t, p, tier="official": {"url": u, "title": t, "publisher": p, "accessed": ACC, "tier": tier}

CDC_PV = S(
    "https://info.agriculture.gouv.fr/boagri/document_administratif-5a8ac97a-e1f0-44bd-87fd-3e0602b468d2/telechargement",
    "Cahier des charges de l’AOP « Pouilly-Vinzelles » (arrêté du 18 novembre 2024, JORF 20 novembre 2024, BO Agri 28 novembre 2024)",
    "Ministère de l’Agriculture (BO Agri) / INAO",
)
ARR_PV_2024 = S(
    "https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000050614992/",
    "Arrêté du 18 novembre 2024 homologuant le cahier des charges de l’AOP « Pouilly-Vinzelles » (JORF n° 0274, 20 novembre 2024)",
    "Légifrance / Journal officiel",
)
EU_PV_AM01 = S(
    "https://eur-lex.europa.eu/eli/C/2025/5776/oj/eng",
    "Communication of approval of a standard amendment, ‘Pouilly-Vinzelles’, PDO-FR-A0936-AM01 (C/2025/5776, 7 August 2025)",
    "European Commission, EUR-Lex",
)

# (region_id, climat_name, local_name, aliases)
CLIMATS = [
    (
        'fr-pouilly-vinzelles-premier-cru-les-longeays',
        'Les Longeays',
        'Pouilly-Vinzelles premier cru Les Longeays',
        ['Pouilly-Vinzelles premier cru Les Longeays', 'Pouilly-Vinzelles 1er cru Les Longeays', 'Pouilly-Vinzelles Les Longeays', 'Les Longeays'],
    ),
    (
        'fr-pouilly-vinzelles-premier-cru-les-petaux',
        'Les Pétaux',
        'Pouilly-Vinzelles premier cru Les Pétaux',
        ['Pouilly-Vinzelles premier cru Les Pétaux', 'Pouilly-Vinzelles 1er cru Les Pétaux', 'Pouilly-Vinzelles Les Pétaux', 'Les Pétaux', 'Les Petaux'],
    ),
    (
        'fr-pouilly-vinzelles-premier-cru-les-quarts',
        'Les Quarts',
        'Pouilly-Vinzelles premier cru Les Quarts',
        ['Pouilly-Vinzelles premier cru Les Quarts', 'Pouilly-Vinzelles 1er cru Les Quarts', 'Pouilly-Vinzelles Les Quarts', 'Les Quarts'],
    ),
]


def apply_climat(rid, climat, local_name, _aliases):
    p = f'data/regions/{rid}.json'
    d = load(p)
    srcs = [CDC_PV, ARR_PV_2024, EU_PV_AM01]
    d['classification']['year_created'] = {
        'value': 2024,
        'note': (
            'AOP Pouilly-Vinzelles recognised by decree of 27 April 1940 (cahier I); premier cru mention and the '
            '3 climats introduced by arrêté of 18 November 2024 (JORF 20 November 2024, BO Agri 28 November 2024; '
            'particular parcel area approved 25 June 2024; EU PDO-FR-A0936-AM01 C/2025/5776).'
        ),
    }
    d['grapes']['permitted'] = ['chardonnay-blanc']
    d['grapes']['note'] = (
        'Still dry white only (cahier III, V & IX.1a): Chardonnay B exclusively (100%). Finished wine ≤3 g/l '
        'fermentable sugar (or ≤4 g/l if total acidity ≥55.10 meq/l).'
    )
    d['grapes']['sources'] = srcs
    d['history'] = {
        'text': (
            f'{climat} is one of 3 official premier cru climats of AOP Pouilly-Vinzelles (cahier II; 3/3 mapped), '
            'all in the sole commune of Vinzelles, Saône-et-Loire (Mâcon/Loché was removed by the 2024 cahier). '
            'AOC Pouilly-Vinzelles was recognised by decree of 27 April 1940; the premier cru mention and its 3 '
            'climats were introduced by arrêté of 18 November 2024 (JORF 20 November 2024, EU PDO-FR-A0936-AM01).'
        ),
        'key_dates': [
            {'year': 1940, 'event': 'AOC Pouilly-Vinzelles initially recognised (decree of 27 April 1940)'},
            {'year': 2018, 'event': 'Appellation parcel area approved (6 September 2018)'},
            {'year': 2024, 'event': 'Premier cru parcel area approved (25 June 2024) and premier cru mention introduced (arrêté of 18 November 2024, JORF 20 November 2024)'},
            {'year': 2025, 'event': 'EU standard amendment approved (PDO-FR-A0936-AM01, C/2025/5776, 7 August 2025)'},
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
    for rid, _cl, _ln, aliases in CLIMATS:
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in aliases) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for row in CLIMATS:
        apply_climat(*row)
    search_names()
    print(len(CLIMATS), 'regions')
