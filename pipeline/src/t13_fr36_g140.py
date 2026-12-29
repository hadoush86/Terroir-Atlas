"""Tier 13, France DGC Pack 39 (Blagny), group 140 (29 Dec 2026): 7 named premier cru climats (2,881 curated total).

Parent: fr-blagny. Curates all 7 official named premier cru climats (7/7 match both directions,
exact spelling 7/7) per arrêté of 8 June 2026 (JORF 11 June 2026, BO Agri 25 June 2026; EU AM01 13 July 2026).
Still red only for all 7: Pinot noir N principal, Chardonnay B / Pinot blanc B / Pinot gris G accessories
(mixed plantings only, ≤15% per parcel), plus convention-only César N (≤10% / 1 ha, ≤15% blend cap).
Every climat shares parcels with a white-only Meursault (4) or Puligny-Montrachet (3) counterpart — all bare
climat aliases are skipped in search.json to disambiguate by appellation/colour.
Excluded non-climat entry: fr-blagny-premier-cru (generic premier cru level entry).
Also flagged: labelling DGC « Côte de Beaune » (II.4) has no repo child (not a climat).
Run after t13_fr35_g139.py, before build_curated.py. Safe to run again: every value is set, not appended.
All BO Agri / Légifrance / EUR-Lex records cited here were read on 28 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

ACC = "2026-12-28"
S = lambda u, t, p, tier="official": {"url": u, "title": t, "publisher": p, "accessed": ACC, "tier": tier}

CDC_BLG = S(
    "https://info.agriculture.gouv.fr/boagri/document_administratif-8014d4a0-f691-4399-b6d4-ca4ad830e24e/telechargement",
    "Cahier des charges de l’AOC « Blagny » (arrêté du 8 juin 2026, JORF 11 juin 2026, BO Agri 25 juin 2026)",
    "Ministère de l’Agriculture (BO Agri) / INAO",
)
ARR_BLG_2026 = S(
    "https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000054228981",
    "Arrêté du 8 juin 2026 homologuant le cahier des charges de l’AOP « Blagny » (JORF n° 0135 du 11 juin 2026)",
    "Légifrance / Journal officiel",
)
EURL_BLG_AM01 = S(
    "https://eur-lex.europa.eu/eli/C/2026/5246/oj/eng",
    "EU standard amendment communication, ‘Blagny’ PDO-FR-A1023-AM01 (13 July 2026, C/2026/5246)",
    "European Commission, EUR-Lex / eAmbrosia",
)

# (region_id, climat_name, name_local, counterpart_id, counterpart_label, commune_note)
CLIMATS = [
    (
        'fr-blagny-premier-cru-hameau-de-blagny',
        'Hameau de Blagny',
        'Blagny premier cru Hameau de Blagny',
        'fr-puligny-montrachet-premier-cru-hameau-de-blagny',
        'Puligny-Montrachet premier cru Hameau de Blagny (white-only counterpart on the same parcels)',
        'Puligny-Montrachet side of the hamlet of Blagny (parent AOC communes: Meursault and Puligny-Montrachet, Côte-d’Or).',
    ),
    (
        'fr-blagny-premier-cru-la-garenne-ou-sur-la-garenne',
        'La Garenne ou sur la Garenne',
        'Blagny premier cru La Garenne ou sur la Garenne',
        'fr-puligny-montrachet-premier-cru-la-garenne',
        'Puligny-Montrachet premier cru La Garenne (white-only counterpart on the same parcels; distinct from Clos de la Garenne)',
        'Puligny-Montrachet side of the hamlet of Blagny (parent AOC communes: Meursault and Puligny-Montrachet, Côte-d’Or).',
    ),
    (
        'fr-blagny-premier-cru-la-jeunellotte',
        'La Jeunellotte',
        'Blagny premier cru La Jeunellotte',
        'fr-meursault-premier-cru-la-jeunellotte',
        'Meursault premier cru La Jeunellotte (white-only counterpart on the same parcels)',
        'Meursault side of the hamlet of Blagny (parent AOC communes: Meursault and Puligny-Montrachet, Côte-d’Or).',
    ),
    (
        'fr-blagny-premier-cru-la-piece-sous-le-bois',
        'La Pièce sous le Bois',
        'Blagny premier cru La Pièce sous le Bois',
        'fr-meursault-premier-cru-la-piece-sous-le-bois',
        'Meursault premier cru La Pièce sous le Bois (white-only counterpart on the same parcels)',
        'Meursault side of the hamlet of Blagny (parent AOC communes: Meursault and Puligny-Montrachet, Côte-d’Or).',
    ),
    (
        'fr-blagny-premier-cru-sous-blagny',
        'Sous Blagny',
        'Blagny premier cru Sous Blagny',
        'fr-meursault-premier-cru-sous-blagny',
        'Meursault premier cru Sous Blagny (white-only counterpart on the same parcels; distinct from wider Meursault premier cru Blagny)',
        'Meursault side of the hamlet of Blagny (parent AOC communes: Meursault and Puligny-Montrachet, Côte-d’Or).',
    ),
    (
        'fr-blagny-premier-cru-sous-le-dos-d-ane',
        "Sous le Dos d'Ane",
        "Blagny premier cru Sous le Dos d'Ane",
        'fr-meursault-premier-cru-sous-le-dos-d-ane',
        "Meursault premier cru Sous le Dos d'Ane (white-only counterpart on the same parcels; official spelling has no circumflex on Ane)",
        'Meursault side of the hamlet of Blagny (parent AOC communes: Meursault and Puligny-Montrachet, Côte-d’Or).',
    ),
    (
        'fr-blagny-premier-cru-sous-le-puits',
        'Sous le Puits',
        'Blagny premier cru Sous le Puits',
        'fr-puligny-montrachet-premier-cru-sous-le-puits',
        'Puligny-Montrachet premier cru Sous le Puits (white-only counterpart on the same parcels)',
        'Puligny-Montrachet side of the hamlet of Blagny (parent AOC communes: Meursault and Puligny-Montrachet, Côte-d’Or).',
    ),
]


def apply_climat(rid, climat, local_name, counterpart_id, counterpart_label, commune_note):
    p = f'data/regions/{rid}.json'
    d = load(p)
    srcs = [CDC_BLG, ARR_BLG_2026, EURL_BLG_AM01]
    d['classification']['year_created'] = {
        'value': 1937,
        'note': (
            'AOC Blagny initially recognised by decree of 31 July 1937 (cahier I); premier cru climat list '
            'recognised 1943 (X); premier cru parcel area approved 14–15 March 1979 (IV.2). Current cahier '
            'homologated by arrêté of 8 June 2026 (JORF 11 June 2026, BO Agri 25 June 2026; EU AM01 13 July 2026).'
        ),
    }
    d['grapes']['permitted'] = ['pinot-noir', 'chardonnay-blanc', 'pinot-blanc', 'pinot-gris', 'cesar']
    d['grapes']['note'] = (
        'Still red only (cahier III & V): Pinot noir N principal; Chardonnay B, Pinot blanc B and Pinot gris G '
        'accessories (mixed plantings only, ≤15% of vines per parcel). New in 2026: César N under signed '
        'INAO/ODG/operator convention (≤10% of planting, ≤1 ha per holding; ≤15% final-blend cap combined with '
        '5,000–9,000 vines/ha convention-density grapes). White wine from the same parcels is Meursault or Puligny-Montrachet.'
    )
    d['grapes']['sources'] = [CDC_BLG, EURL_BLG_AM01]
    d['history'] = {
        'text': (
            f'{climat} is one of 7 official premier cru climats of AOC Blagny (cahier II; 7/7 mapped; still red only). '
            f'Same-parcel white counterpart: {counterpart_label} — separate colour-split appellations, do not merge. '
            'AOC Blagny was recognised by decree of 31 July 1937 (premier cru climat list 1943; premier cru parcel '
            'area approved 14–15 March 1979), with the current cahier homologated by arrêté of 8 June 2026 '
            '(BO Agri 25 June 2026; EU AM01 13 July 2026).'
        ),
        'key_dates': [
            {'year': 1937, 'event': 'AOC Blagny initially recognised (decree of 31 July 1937)'},
            {'year': 1943, 'event': 'Premier cru climat list recognised (cahier X)'},
            {'year': 1979, 'event': 'Parcel and premier cru parcel areas approved (14–15 March 1979; village revised 25–26 May 2000)'},
            {'year': 2026, 'event': 'Current cahier homologated (arrêté of 8 June 2026; EU AM01 13 July 2026, adding convention César N)'},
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
    for rid, climat, local_name, _cid, _clbl, _cn in CLIMATS:
        e = by['region', rid]
        # Appellation-qualified aliases only (skip bare climat names to disambiguate from Meursault/Puligny-Montrachet)
        cands = [
            local_name,
            f'Blagny 1er cru {climat}',
            f'Blagny {climat}',
        ]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in cands) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for row in CLIMATS:
        apply_climat(*row)
    search_names()
    print(len(CLIMATS), 'regions')
