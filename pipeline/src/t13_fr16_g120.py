"""Tier 13, France DGC Pack 19 (Pouilly-Fuissé), group 120 (28 Dec 2026): 22 named premier cru climats (2,613 curated total).

Parent: fr-pouilly-fuisse. Non-climat entries fr-pouilly-fuisse-premier-cru (generic level) and
fr-pouilly-fuisse-complete-par-une-denomination-de-climat (mention form) are excluded as flagged non-guides.
Run after t13_fr15_g119.py, before build_curated.py. Safe to run again: every value is set, not appended.
All INAO / BO agri / EUR-Lex records cited here were read on 28 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

ACC = "2026-12-28"
S = lambda u, t, p, tier="official": {"url": u, "title": t, "publisher": p, "accessed": ACC, "tier": tier}

CDC_PF = S(
    "https://www.cavb.fr/wp-content/uploads/2021/11/CDC-Pouilly-Fuisse-V2020-BO-Agri.pdf",
    "Cahier des charges de l’AOC Pouilly-Fuissé (homologué par arrêté du 5 novembre 2020, JORF 21 novembre 2020, BO agri 26 novembre 2020)",
    "Ministère de l’Agriculture / INAO (BO agri text via CAVB)",
)
EU_PF_AM01 = S(
    "https://eur-lex.europa.eu/legal-content/FR/TXT/PDF/?from=FI&uri=CELEX:52021XC0702(02)",
    "EU Official Journal C 258/21 (2 July 2021): Standard amendment PDO-FR-A0653-AM01 Pouilly-Fuissé",
    "European Commission, EUR-Lex",
)

# (region_id, climat_name, name_local, commune_from_cahier_II)
CLIMATS = [
    ('fr-pouilly-fuisse-premier-cru-au-vignerais', 'Au Vignerais', 'Pouilly-Fuissé premier cru Au Vignerais', 'Solutré-Pouilly'),
    ('fr-pouilly-fuisse-premier-cru-aux-bouthieres', 'Aux Bouthières', 'Pouilly-Fuissé premier cru Aux Bouthières', 'Solutré-Pouilly'),
    ('fr-pouilly-fuisse-premier-cru-aux-chailloux', 'Aux Chailloux', 'Pouilly-Fuissé premier cru Aux Chailloux', 'Solutré-Pouilly'),
    ('fr-pouilly-fuisse-premier-cru-aux-quarts', 'Aux Quarts', 'Pouilly-Fuissé premier cru Aux Quarts', 'Chaintré'),
    ('fr-pouilly-fuisse-premier-cru-en-france', 'En France', 'Pouilly-Fuissé premier cru En France', 'Vergisson'),
    ('fr-pouilly-fuisse-premier-cru-en-servy', 'En Servy', 'Pouilly-Fuissé premier cru En Servy', 'Solutré-Pouilly'),
    ('fr-pouilly-fuisse-premier-cru-la-frerie', 'La Frérie', 'Pouilly-Fuissé premier cru La Frérie', 'Solutré-Pouilly'),
    ('fr-pouilly-fuisse-premier-cru-la-marechaude', 'La Maréchaude', 'Pouilly-Fuissé premier cru La Maréchaude', 'Vergisson'),
    ('fr-pouilly-fuisse-premier-cru-le-clos', 'Le Clos', 'Pouilly-Fuissé premier cru Le Clos', 'Fuissé'),
    ('fr-pouilly-fuisse-premier-cru-le-clos-de-monsieur-noly', 'Le Clos de Monsieur Noly', 'Pouilly-Fuissé premier cru Le Clos de Monsieur Noly', 'Chaintré'),
    ('fr-pouilly-fuisse-premier-cru-le-clos-de-solutre', 'Le Clos de Solutré', 'Pouilly-Fuissé premier cru Le Clos de Solutré', 'Solutré-Pouilly'),
    ('fr-pouilly-fuisse-premier-cru-le-clos-reyssier', 'Le Clos Reyssier', 'Pouilly-Fuissé premier cru Le Clos Reyssier', 'Chaintré'),
    ('fr-pouilly-fuisse-premier-cru-les-brules', 'Les Brulés', 'Pouilly-Fuissé premier cru Les Brulés', 'Fuissé'),
    ('fr-pouilly-fuisse-premier-cru-les-chevrieres', 'Les Chevrières', 'Pouilly-Fuissé premier cru Les Chevrières', 'Chaintré'),
    ('fr-pouilly-fuisse-premier-cru-les-crays', 'Les Crays', 'Pouilly-Fuissé premier cru Les Crays', 'Vergisson'),
    ('fr-pouilly-fuisse-premier-cru-les-menetrieres', 'Les Ménétrières', 'Pouilly-Fuissé premier cru Les Ménétrières', 'Fuissé'),
    ('fr-pouilly-fuisse-premier-cru-les-perrieres', 'Les Perrières', 'Pouilly-Fuissé premier cru Les Perrières', 'Fuissé'),
    ('fr-pouilly-fuisse-premier-cru-les-reisses', 'Les Reisses', 'Pouilly-Fuissé premier cru Les Reisses', 'Fuissé'),
    ('fr-pouilly-fuisse-premier-cru-les-vignes-blanches', 'Les Vignes Blanches', 'Pouilly-Fuissé premier cru Les Vignes Blanches', 'Fuissé'),
    ('fr-pouilly-fuisse-premier-cru-pouilly', 'Pouilly', 'Pouilly-Fuissé premier cru Pouilly', 'Solutré-Pouilly'),
    ('fr-pouilly-fuisse-premier-cru-sur-la-roche', 'Sur la Roche', 'Pouilly-Fuissé premier cru Sur la Roche', 'Vergisson'),
    ('fr-pouilly-fuisse-premier-cru-vers-cras', 'Vers Cras', 'Pouilly-Fuissé premier cru Vers Cras', 'Fuissé and Solutré-Pouilly (listed under both communes in cahier II)'),
]

# Les Perrières collides with Beaune/Montagny/NSG/Saint-Aubin; Pouilly collides with Pouilly appellations
SKIP_BARE = {
    'fr-pouilly-fuisse-premier-cru-les-perrieres',
    'fr-pouilly-fuisse-premier-cru-pouilly',
}

EXTRA_ALIASES = {
    'fr-pouilly-fuisse-premier-cru-les-brules': [
        'Les Brûlés',
        'Pouilly-Fuissé premier cru Les Brûlés',
        'Pouilly-Fuissé 1er Cru Les Brûlés',
        'Pouilly-Fuissé Les Brûlés',
    ],
}


def apply_climat(rid, climat, local_name, commune):
    p = f'data/regions/{rid}.json'
    d = load(p)
    d['classification']['year_created'] = {
        'value': None,
        'note': (
            'AOC Pouilly-Fuissé recognised 11 September 1936; general parcel area approved by INAO '
            '7 September 2016 (cahier IV.2a); premier cru parcel area approved by INAO 14 November 2019 '
            '(cahier IV.2b); premier cru recognition homologated by arrêté of 5 November 2020 (JORF '
            '21 November 2020, BO agri 26 November 2020; EU amendment PDO-FR-A0653-AM01). Individual '
            'climat decree date is not stated separately in the checked documents.'
        ),
    }
    d['grapes']['note'] = (
        'Still white only (cahier III). Sole permitted grape: Chardonnay B; no accessory varieties '
        '(arrêté of 5 November 2020, cahier V).'
    )
    d['grapes']['sources'] = [CDC_PF]
    d['history'] = {
        'text': (
            f'{local_name} is one of 22 classified premier cru climats (dénomination géographique complémentaire) '
            f'within AOC Pouilly-Fuissé (commune of {commune}, Mâconnais, Saône-et-Loire, Burgundy). The Union des '
            'Producteurs was founded on 13 January 1929 and AOC Pouilly-Fuissé was recognised by decree of '
            '11 September 1936. The delimited general parcel area was approved by INAO on 7 September 2016, the '
            'premier cru parcel area on 14 November 2019, and the premier cru cahier des charges was homologated '
            'by arrêté of 5 November 2020 (JORF 21 November 2020, BO agri 26 November 2020; EU standard amendment '
            'PDO-FR-A0653-AM01 published 2 July 2021). Still white Chardonnay wines only.'
        ),
        'key_dates': [
            {'year': 1929, 'event': 'Union des Producteurs de Pouilly-Fuissé founded (13 January 1929)'},
            {'year': 1936, 'event': 'AOC Pouilly-Fuissé recognised (decree of 11 September 1936)'},
            {'year': 2016, 'event': 'Delimited general parcel area approved by INAO (7 September 2016)'},
            {'year': 2019, 'event': 'Premier cru parcel area approved by INAO (14 November 2019)'},
            {'year': 2020, 'event': 'Premier cru cahier des charges homologated (arrêté of 5 November 2020, JORF 21 November 2020)'},
        ],
        'sources': [CDC_PF, EU_PF_AM01],
    }
    d['completeness']['missing'] = [
        m for m in d['completeness']['missing'] if m in ('boundary', 'hierarchy')
    ] + ['sommelier layer', 'soil units from an official soil map']
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')


def search_names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, climat, local_name, _commune in CLIMATS:
        e = by['region', rid]
        cands = [
            local_name,
            f'Pouilly-Fuissé 1er Cru {climat}',
            f'Pouilly-Fuissé Premier Cru {climat}',
            f'Pouilly-Fuissé {climat}',
        ]
        if rid not in SKIP_BARE:
            cands.append(climat)
        cands += EXTRA_ALIASES.get(rid, [])
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in cands) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, climat, local_name, commune in CLIMATS:
        apply_climat(rid, climat, local_name, commune)
    search_names()
    print(len(CLIMATS), 'regions')
