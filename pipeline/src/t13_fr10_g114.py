"""Tier 13, France DGC Pack 13 (Beaujolais), group 114 (28 Dec 2026): 28 mapped commune-name entries (2,468 curated total).

Parent: fr-beaujolais. Mention entry fr-beaujolais-villages (38-commune Villages level) is flagged non-commune and
excluded; missing official communes Chânes and Saint-Symphorien-d'Ancelles (Saône-et-Loire) are held for a separate
creation group.
Run after t13_fr9_g113.py, before build_curated.py. Safe to run again: every value is set, not appended.
All INAO / BOAgri / Légifrance records cited here were read on 28 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

ACC = "2026-12-28"
S = lambda u, t, p, tier="official": {"url": u, "title": t, "publisher": p, "accessed": ACC, "tier": tier}

CDC_BJ26 = S(
    "https://info.agriculture.gouv.fr/boagri/document_administratif-587d5ea5-ef21-44d1-ad87-80a5851ec807/telechargement",
    "Cahier des charges de l’AOC Beaujolais (homologué par arrêté du 5 août 2026, JORF 13 août 2026, BO Agri 20 août 2026, NOR AGRT2620041A)",
    "Ministère de l’agriculture, Bulletin officiel (INAO cahier des charges)",
)
JORF_BJ26 = S(
    "https://www.legifrance.gouv.fr/loda/id/JORFTEXT000054673145",
    "Arrêté du 5 août 2026 homologuant le cahier des charges de l’AOC Beaujolais (NOR AGRT2620041A)",
    "Légifrance, République française",
)

# (id, commune_name, local_name, department)
COMMUNES = [
    ('fr-beaujolais-beaujeu', 'Beaujeu', 'Beaujolais Beaujeu', 'Rhône'),
    ('fr-beaujolais-blace', 'Blacé', 'Beaujolais Blacé', 'Rhône'),
    ('fr-beaujolais-cercie', 'Cercié', 'Beaujolais Cercié', 'Rhône'),
    ('fr-beaujolais-charentay', 'Charentay', 'Beaujolais Charentay', 'Rhône'),
    ('fr-beaujolais-denice', 'Denicé', 'Beaujolais Denicé', 'Rhône'),
    ('fr-beaujolais-emeringes', 'Emeringes', 'Beaujolais Emeringes', 'Rhône'),
    ('fr-beaujolais-jullie', 'Jullié', 'Beaujolais Jullié', 'Rhône'),
    ('fr-beaujolais-la-chapelle-de-guinchay', 'La Chapelle-de-Guinchay', 'Beaujolais La Chapelle-de-Guinchay', 'Saône-et-Loire'),
    ('fr-beaujolais-lancie', 'Lancié', 'Beaujolais Lancié', 'Rhône'),
    ('fr-beaujolais-lantignie', 'Lantignié', 'Beaujolais Lantignié', 'Rhône'),
    ('fr-beaujolais-le-perreon', 'Le Perréon', 'Beaujolais Le Perréon', 'Rhône'),
    ('fr-beaujolais-les-ardillats', 'Les Ardillats', 'Beaujolais Les Ardillats', 'Rhône'),
    ('fr-beaujolais-leynes', 'Leynes', 'Beaujolais Leynes', 'Saône-et-Loire'),
    ('fr-beaujolais-marchampt', 'Marchampt', 'Beaujolais Marchampt', 'Rhône'),
    ('fr-beaujolais-montmelas-saint-sorlin', 'Montmelas-Saint-Sorlin', 'Beaujolais Montmelas-Saint-Sorlin', 'Rhône'),
    ('fr-beaujolais-odenas', 'Odenas', 'Beaujolais Odenas', 'Rhône'),
    ('fr-beaujolais-pruzilly', 'Pruzilly', 'Beaujolais Pruzilly', 'Saône-et-Loire'),
    ('fr-beaujolais-quincie-en-beaujolais', 'Quincié-en-Beaujolais', 'Beaujolais Quincié-en-Beaujolais', 'Rhône'),
    ('fr-beaujolais-rivolet', 'Rivolet', 'Beaujolais Rivolet', 'Rhône'),
    ('fr-beaujolais-romaneche-thorins', 'Romanèche-Thorins', 'Beaujolais Romanèche-Thorins', 'Saône-et-Loire'),
    ('fr-beaujolais-saint-didier-sur-beaujeu', 'Saint-Didier-sur-Beaujeu', 'Beaujolais Saint-Didier-sur-Beaujeu', 'Rhône'),
    ('fr-beaujolais-saint-etienne-des-oullieres', 'Saint-Etienne-des-Oullières', 'Beaujolais Saint-Etienne-des-Oullières', 'Rhône'),
    ('fr-beaujolais-saint-etienne-la-varenne', 'Saint-Etienne-la-Varenne', 'Beaujolais Saint-Etienne-la-Varenne', 'Rhône'),
    ('fr-beaujolais-saint-julien', 'Saint-Julien', 'Beaujolais Saint-Julien', 'Rhône'),
    ('fr-beaujolais-saint-lager', 'Saint-Lager', 'Beaujolais Saint-Lager', 'Rhône'),
    ('fr-beaujolais-salles-arbuissonnas-en-beaujolais', 'Salles-Arbuissonnas-en-Beaujolais', 'Beaujolais Salles-Arbuissonnas-en-Beaujolais', 'Rhône'),
    ('fr-beaujolais-vaux-en-beaujolais', 'Vaux-en-Beaujolais', 'Beaujolais Vaux-en-Beaujolais', 'Rhône'),
    ('fr-beaujolais-vauxrenard', 'Vauxrenard', 'Beaujolais Vauxrenard', 'Rhône'),
]

EXTRA_ALIASES = {
    'fr-beaujolais-emeringes': ['Beaujolais Émeringes', 'Émeringes'],
    'fr-beaujolais-saint-etienne-des-oullieres': ['Beaujolais Saint-Étienne-des-Oullières', 'Saint-Étienne-des-Oullières'],
    'fr-beaujolais-saint-etienne-la-varenne': ['Beaujolais Saint-Étienne-la-Varenne', 'Saint-Étienne-la-Varenne'],
}


def apply_commune(rid, commune, local_name, dept):
    p = f'data/regions/{rid}.json'
    d = load(p)
    d['classification']['year_created'] = {
        'value': None,
        'note': (
            'AOC Beaujolais recognised 12 September 1937; 31 northern communes authorised to add their commune name '
            'in 1943 and grouped under the Villages mention on 21 April 1950 (cahier X.1b); parcel area approvals '
            '1972–2010 (cahier IV.2); current homologated cahier des charges arrêté du 5 août 2026 (JORF 13 août '
            '2026; BO Agri 20 août 2026). Individual commune-name decree date is not stated separately in the '
            'checked documents.'
        ),
    }
    d['grapes']['note'] = (
        'White: Chardonnay B only (cahier V.1a; Aligoté transitional expired harvest 2024). Red and rosé: Gamay N '
        'principal, with Aligoté B, Chardonnay B, Gamay de Bouze N, Gamay de Chaudenay N, Melon B, Pinot Gris G '
        'and Pinot Noir N as accessories (Bouze + Chaudenay max 10% planting and blend; other accessories '
        'interplanted only, max 15% total per parcel) (arrêté of 5 August 2026, cahier V).'
    )
    d['grapes']['sources'] = [CDC_BJ26]
    d['history'] = {
        'text': (
            f'{local_name} is one of 30 authorised commune-of-origin designations (cahier II.3, IV.1c; 24 in Rhône '
            f'and 6 in Saône-et-Loire) within AOC Beaujolais, located in the commune of {commune} ({dept}). AOC '
            'Beaujolais was initially recognised by decree of 12 September 1937, northern communes were authorised '
            'to add their commune name in 1943 and grouped under the Villages mention on 21 April 1950, and the '
            'current cahier des charges was homologated by arrêté of 5 August 2026 (BO Agri 20 August 2026). '
            'Commune-name wines meet Villages conditions in still red, rosé and white, and may not carry the '
            'primeur or nouveau mention.'
        ),
        'key_dates': [
            {'year': 1937, 'event': 'AOC Beaujolais initially recognised (decree of 12 September 1937)'},
            {'year': 1943, 'event': 'Northern communes authorised to add their commune name to AOC Beaujolais (cahier X.1b)'},
            {'year': 1950, 'event': 'Communes grouped under the Beaujolais Villages mention (21 April 1950)'},
            {'year': 2026, 'event': 'Homologated cahier des charges approved (arrêté of 5 August 2026, BO Agri 20 August 2026)'},
        ],
        'sources': [CDC_BJ26, JORF_BJ26],
    }
    d['completeness']['missing'] = [
        m for m in d['completeness']['missing'] if m in ('boundary', 'hierarchy')
    ] + ['sommelier layer', 'soil units from an official soil map']
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')


def search_names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, commune, local_name, _ in COMMUNES:
        e = by['region', rid]
        cands = [
            local_name,
            f'Beaujolais-{commune}',
        ]
        # Avoid bare "Saint-Julien" collision with Bordeaux AOC fr-saint-julien
        if rid != 'fr-beaujolais-saint-julien':
            cands.append(commune)
        cands += EXTRA_ALIASES.get(rid, [])
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in cands) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, commune, local_name, dept in COMMUNES:
        apply_commune(rid, commune, local_name, dept)
    search_names()
    print(len(COMMUNES), 'regions')
