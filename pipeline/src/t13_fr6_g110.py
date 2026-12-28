"""Tier 13, France DGC Pack 09 (Givry), group 110 (28 Dec 2026): 37 mapped named premier cru climats (2,349 curated total).

Parent: fr-givry. Generic entry fr-givry-premier-cru is flagged non-guide (level entry, not a climat) and excluded.
Official climat Le Vernoy (38th climat in cahier II) has no repo region file and is held for the separate missing-creation group.
Run after t13_fr5_g109.py, before build_curated.py. Safe to run again: every value is set, not appended.
All INAO / eAmbrosia / Légifrance records cited here were read on 28 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

ACC = "2026-12-28"
S = lambda u, t, p, tier="official": {"url": u, "title": t, "publisher": p, "accessed": ACC, "tier": tier}

CDC_GIV = S(
    "https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/3546",
    "Cahier des charges de l’AOC Givry (homologué par décret n° 2011-1497 du 9 novembre 2011)",
    "INAO / Ministère de l’Agriculture, via European Commission eAmbrosia (PDO-FR-A0578)",
)
JORF_GIV = S(
    "https://www.legifrance.gouv.fr/loda/id/LEGIARTI000024779520/2011-11-12",
    "Décret n° 2011-1497 du 9 novembre 2011 relatif à l’AOC Givry",
    "Légifrance, République française",
)
INAO_GIV = S(
    "https://www.inao.gouv.fr/produit/givry-premier-cru-les-grandes-vignes-rouge-8561",
    "Givry premier cru Les Grandes Vignes rouge (in French)",
    "INAO",
)

CLIMATS = [
    ('fr-givry-premier-cru-a-vigne-rouge', 'A Vigne Rouge', 'Givry premier cru A Vigne Rouge'),
    ('fr-givry-premier-cru-champ-nalot', 'Champ Nalot', 'Givry premier cru Champ Nalot'),
    ('fr-givry-premier-cru-clos-charle', 'Clos Charlé', 'Givry premier cru Clos Charlé'),
    ('fr-givry-premier-cru-clos-jus', 'Clos Jus', 'Givry premier cru Clos Jus'),
    ('fr-givry-premier-cru-clos-marceaux', 'Clos Marceaux', 'Givry premier cru Clos Marceaux'),
    ('fr-givry-premier-cru-clos-marole', 'Clos Marole', 'Givry premier cru Clos Marole'),
    ('fr-givry-premier-cru-clos-salomon', 'Clos Salomon', 'Givry premier cru Clos Salomon'),
    ('fr-givry-premier-cru-clos-de-la-baraude', 'Clos de la Baraude', 'Givry premier cru Clos de la Baraude'),
    ('fr-givry-premier-cru-clos-du-cellier-aux-moines', 'Clos du Cellier aux Moines', 'Givry premier cru Clos du Cellier aux Moines'),
    ('fr-givry-premier-cru-clos-du-cras-long', 'Clos du Cras long', 'Givry premier cru Clos du Cras long'),
    ('fr-givry-premier-cru-clos-du-vernoy', 'Clos du Vernoy', 'Givry premier cru Clos du Vernoy'),
    ('fr-givry-premier-cru-clos-saint-paul', 'Clos-Saint-Paul', 'Givry premier cru Clos-Saint-Paul'),
    ('fr-givry-premier-cru-clos-saint-pierre', 'Clos-Saint-Pierre', 'Givry premier cru Clos-Saint-Pierre'),
    ('fr-givry-premier-cru-crausot', 'Crausot', 'Givry premier cru Crausot'),
    ('fr-givry-premier-cru-cremillons', 'Crémillons', 'Givry premier cru Crémillons'),
    ('fr-givry-premier-cru-en-choue', 'En Choué', 'Givry premier cru En Choué'),
    ('fr-givry-premier-cru-en-veau', 'En Veau', 'Givry premier cru En Veau'),
    ('fr-givry-premier-cru-la-brulee', 'La Brûlée', 'Givry premier cru La Brûlée'),
    ('fr-givry-premier-cru-la-grande-berge', 'La Grande Berge', 'Givry premier cru La Grande Berge'),
    ('fr-givry-premier-cru-la-matrosse', 'La Matrosse', 'Givry premier cru La Matrosse'),
    ('fr-givry-premier-cru-la-petite-berge', 'La Petite Berge', 'Givry premier cru La Petite Berge'),
    ('fr-givry-premier-cru-la-plante', 'La Plante', 'Givry premier cru La Plante'),
    ('fr-givry-premier-cru-le-champ-lalot', 'Le Champ Lalot', 'Givry premier cru Le Champ Lalot'),
    ('fr-givry-premier-cru-le-medenchot', 'Le Médenchot', 'Givry premier cru Le Médenchot'),
    ('fr-givry-premier-cru-le-paradis', 'Le Paradis', 'Givry premier cru Le Paradis'),
    ('fr-givry-premier-cru-le-petit-pretan', 'Le Petit Prétan', 'Givry premier cru Le Petit Prétan'),
    ('fr-givry-premier-cru-le-pied-de-chaume', 'Le Pied de Chaume', 'Givry premier cru Le Pied de Chaume'),
    ('fr-givry-premier-cru-le-pied-du-clou', 'Le Pied du Clou', 'Givry premier cru Le Pied du Clou'),
    ('fr-givry-premier-cru-le-vigron', 'Le Vigron', 'Givry premier cru Le Vigron'),
    ('fr-givry-premier-cru-les-bois-chevaux', 'Les Bois Chevaux', 'Givry premier cru Les Bois Chevaux'),
    ('fr-givry-premier-cru-les-bois-gautiers', 'Les Bois Gautiers', 'Givry premier cru Les Bois Gautiers'),
    ('fr-givry-premier-cru-les-combes', 'Les Combes', 'Givry premier cru Les Combes'),
    ('fr-givry-premier-cru-les-galaffres', 'Les Galaffres', 'Givry premier cru Les Galaffres'),
    ('fr-givry-premier-cru-les-grandes-vignes', 'Les Grandes Vignes', 'Givry premier cru Les Grandes Vignes'),
    ('fr-givry-premier-cru-les-grands-pretans', 'Les Grands Prétans', 'Givry premier cru Les Grands Prétans'),
    ('fr-givry-premier-cru-petit-marole', 'Petit Marole', 'Givry premier cru Petit Marole'),
    ('fr-givry-premier-cru-servoisine', 'Servoisine', 'Givry premier cru Servoisine'),
]

EXTRA_ALIASES = {
    'fr-givry-premier-cru-clos-du-cras-long': ['Givry premier cru Clos du Cras Long', 'Clos du Cras Long'],
    'fr-givry-premier-cru-clos-saint-paul': ['Givry premier cru Clos Saint-Paul', 'Clos Saint-Paul'],
    'fr-givry-premier-cru-clos-saint-pierre': ['Givry premier cru Clos Saint-Pierre', 'Clos Saint-Pierre'],
    'fr-givry-premier-cru-le-pied-de-chaume': ['Givry premier cru Pied de Chaume', 'Pied de Chaume'],
}


def apply_climat(rid, climat, local_name):
    p = f'data/regions/{rid}.json'
    d = load(p)
    d['classification']['year_created'] = {
        'value': None,
        'note': (
            'AOC Givry recognised 8 February 1946; premier cru parcel area approved by INAO national committee '
            '6 March 1997 and 16 November 2010; homologated cahier des charges Décret n° 2011-1497 du 9 novembre '
            '2011 (38 classified climats). Individual climat decree date is not stated separately in the checked documents.'
        ),
    }
    d['history'] = {
        'text': (
            f'{local_name} is one of 38 classified premier cru climats (dénomination géographique complémentaire) '
            'within AOC Givry (Côte Chalonnaise, Saône-et-Loire, Burgundy). AOC Givry was initially recognised by '
            'decree of 8 February 1946, the premier cru parcel area was approved by the INAO national committee on '
            '6 March 1997 and 16 November 2010, and the current cahier des charges was homologated by Décret n° '
            '2011-1497 of 9 November 2011. Still red and white wines are permitted at premier cru level.'
        ),
        'key_dates': [
            {'year': 1946, 'event': 'AOC Givry initially recognised (decree of 8 February 1946)'},
            {'year': 1997, 'event': 'Premier cru parcel area approved by INAO national committee (6 March 1997)'},
            {'year': 2010, 'event': 'Updated premier cru parcel area approved by INAO national committee (16 November 2010)'},
            {'year': 2011, 'event': 'Homologated cahier des charges approved (Décret n° 2011-1497, 9 November 2011; 38 climats)'},
        ],
        'sources': [CDC_GIV, JORF_GIV, INAO_GIV],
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
            f'Givry 1er Cru {climat}',
            f'Givry Premier Cru {climat}',
            f'Givry {climat}',
            climat,
        ] + EXTRA_ALIASES.get(rid, [])
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in cands) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, climat, local_name in CLIMATS:
        apply_climat(rid, climat, local_name)
    search_names()
    print(len(CLIMATS), 'regions')
