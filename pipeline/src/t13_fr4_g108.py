"""Tier 13, France DGC Pack 07 (Nuits-Saint-Georges), group 108 (28 Dec 2026): 41 named premier cru climats (2,285 curated total).

Parent: fr-nuits-saint-georges. Generic entry fr-nuits-saint-georges-premier-cru is flagged non-guide (level entry, not a climat) and excluded.
Run after t13_fr3_g107.py, before build_curated.py. Safe to run again: every value is set, not appended.
All INAO / BOAgri records cited here were read on 28 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

ACC = "2026-12-28"
S = lambda u, t, p, tier="official": {"url": u, "title": t, "publisher": p, "accessed": ACC, "tier": tier}

CDC_NSG = S(
    "https://info.agriculture.gouv.fr/boagri/document_administratif-b1623bde-4ee9-46cb-806e-556ec29a84a4/telechargement",
    "Cahier des charges de l’AOC Nuits-Saint-Georges (homologué par arrêté du 24 décembre 2024, JORF 3 janvier 2025, BO MASA 27 février 2025)",
    "Ministère de l’agriculture, Bulletin officiel (INAO cahier des charges)",
)
INAO_NSG = S(
    "https://www.inao.gouv.fr/produit/nuits-saint-georges-rouge-22276",
    "Nuits-Saint-Georges rouge (in French)",
    "INAO",
)

CLIMATS = [
    ('fr-nuits-saint-georges-premier-cru-aux-argillas', 'Aux Argillas', 'Nuits-Saint-Georges premier cru Aux Argillas'),
    ('fr-nuits-saint-georges-premier-cru-aux-boudots', 'Aux Boudots', 'Nuits-Saint-Georges premier cru Aux Boudots'),
    ('fr-nuits-saint-georges-premier-cru-aux-bousselots', 'Aux Bousselots', 'Nuits-Saint-Georges premier cru Aux Bousselots'),
    ('fr-nuits-saint-georges-premier-cru-aux-chaignots', 'Aux Chaignots', 'Nuits-Saint-Georges premier cru Aux Chaignots'),
    ('fr-nuits-saint-georges-premier-cru-aux-champs-perdrix', 'Aux Champs Perdrix', 'Nuits-Saint-Georges premier cru Aux Champs Perdrix'),
    ('fr-nuits-saint-georges-premier-cru-aux-cras', 'Aux Cras', 'Nuits-Saint-Georges premier cru Aux Cras'),
    ('fr-nuits-saint-georges-premier-cru-aux-murgers', 'Aux Murgers', 'Nuits-Saint-Georges premier cru Aux Murgers'),
    ('fr-nuits-saint-georges-premier-cru-aux-perdrix', 'Aux Perdrix', 'Nuits-Saint-Georges premier cru Aux Perdrix'),
    ('fr-nuits-saint-georges-premier-cru-aux-thorey', 'Aux Thorey', 'Nuits-Saint-Georges premier cru Aux Thorey'),
    ('fr-nuits-saint-georges-premier-cru-aux-vignerondes', 'Aux Vignerondes', 'Nuits-Saint-Georges premier cru Aux Vignerondes'),
    ('fr-nuits-saint-georges-premier-cru-chaines-carteaux', 'Chaines Carteaux', 'Nuits-Saint-Georges premier cru Chaines Carteaux'),
    ('fr-nuits-saint-georges-premier-cru-chateau-gris', 'Château Gris', 'Nuits-Saint-Georges premier cru Château Gris'),
    ('fr-nuits-saint-georges-premier-cru-clos-arlot', 'Clos Arlot', 'Nuits-Saint-Georges premier cru Clos Arlot'),
    ('fr-nuits-saint-georges-premier-cru-clos-saint-marc', 'Clos Saint-Marc', 'Nuits-Saint-Georges premier cru Clos Saint-Marc'),
    ('fr-nuits-saint-georges-premier-cru-clos-de-la-marechale', 'Clos de la Maréchale', 'Nuits-Saint-Georges premier cru Clos de la Maréchale'),
    ('fr-nuits-saint-georges-premier-cru-clos-des-argillieres', 'Clos des Argillières', 'Nuits-Saint-Georges premier cru Clos des Argillières'),
    ('fr-nuits-saint-georges-premier-cru-clos-des-corvees', 'Clos des Corvées', 'Nuits-Saint-Georges premier cru Clos des Corvées'),
    ('fr-nuits-saint-georges-premier-cru-clos-des-corvees-pagets', 'Clos des Corvées Pagets', 'Nuits-Saint-Georges premier cru Clos des Corvées Pagets'),
    ('fr-nuits-saint-georges-premier-cru-clos-des-forets-saint-georges', 'Clos des Forêts Saint-Georges', 'Nuits-Saint-Georges premier cru Clos des Forêts Saint-Georges'),
    ('fr-nuits-saint-georges-premier-cru-clos-des-grandes-vignes', 'Clos des Grandes Vignes', 'Nuits-Saint-Georges premier cru Clos des Grandes Vignes'),
    ('fr-nuits-saint-georges-premier-cru-clos-des-porrets-saint-georges', 'Clos des Porrets-Saint-Georges', 'Nuits-Saint-Georges premier cru Clos des Porrets-Saint-Georges'),
    ('fr-nuits-saint-georges-premier-cru-en-la-perriere-noblot', 'En la Perrière Noblot', 'Nuits-Saint-Georges premier cru En la Perrière Noblot'),
    ('fr-nuits-saint-georges-premier-cru-la-richemone', 'La Richemone', 'Nuits-Saint-Georges premier cru La Richemone'),
    ('fr-nuits-saint-georges-premier-cru-les-argillieres', 'Les Argillières', 'Nuits-Saint-Georges premier cru Les Argillières'),
    ('fr-nuits-saint-georges-premier-cru-les-cailles', 'Les Cailles', 'Nuits-Saint-Georges premier cru Les Cailles'),
    ('fr-nuits-saint-georges-premier-cru-les-chaboeufs', 'Les Chabœufs', 'Nuits-Saint-Georges premier cru Les Chabœufs'),
    ('fr-nuits-saint-georges-premier-cru-les-crots', 'Les Crots', 'Nuits-Saint-Georges premier cru Les Crots'),
    ('fr-nuits-saint-georges-premier-cru-les-damodes', 'Les Damodes', 'Nuits-Saint-Georges premier cru Les Damodes'),
    ('fr-nuits-saint-georges-premier-cru-les-didiers', 'Les Didiers', 'Nuits-Saint-Georges premier cru Les Didiers'),
    ('fr-nuits-saint-georges-premier-cru-les-hauts-pruliers', 'Les Hauts Pruliers', 'Nuits-Saint-Georges premier cru Les Hauts Pruliers'),
    ('fr-nuits-saint-georges-premier-cru-les-perrieres', 'Les Perrières', 'Nuits-Saint-Georges premier cru Les Perrières'),
    ('fr-nuits-saint-georges-premier-cru-les-porrets-saint-georges', 'Les Porrets-Saint-Georges', 'Nuits-Saint-Georges premier cru Les Porrets-Saint-Georges'),
    ('fr-nuits-saint-georges-premier-cru-les-poulettes', 'Les Poulettes', 'Nuits-Saint-Georges premier cru Les Poulettes'),
    ('fr-nuits-saint-georges-premier-cru-les-proces', 'Les Procès', 'Nuits-Saint-Georges premier cru Les Procès'),
    ('fr-nuits-saint-georges-premier-cru-les-pruliers', 'Les Pruliers', 'Nuits-Saint-Georges premier cru Les Pruliers'),
    ('fr-nuits-saint-georges-premier-cru-les-saints-georges', 'Les Saints-Georges', 'Nuits-Saint-Georges premier cru Les Saints-Georges'),
    ('fr-nuits-saint-georges-premier-cru-les-terres-blanches', 'Les Terres Blanches', 'Nuits-Saint-Georges premier cru Les Terres Blanches'),
    ('fr-nuits-saint-georges-premier-cru-les-vallerots', 'Les Vallerots', 'Nuits-Saint-Georges premier cru Les Vallerots'),
    ('fr-nuits-saint-georges-premier-cru-les-vaucrains', 'Les Vaucrains', 'Nuits-Saint-Georges premier cru Les Vaucrains'),
    ('fr-nuits-saint-georges-premier-cru-ronciere', 'Roncière', 'Nuits-Saint-Georges premier cru Roncière'),
    ('fr-nuits-saint-georges-premier-cru-rue-de-chaux', 'Rue de Chaux', 'Nuits-Saint-Georges premier cru Rue de Chaux'),
]

EXTRA_ALIASES = {
    'fr-nuits-saint-georges-premier-cru-chaines-carteaux': ['Nuits-Saint-Georges premier cru Chaînes Carteaux', 'Chaînes Carteaux'],
    'fr-nuits-saint-georges-premier-cru-les-chaboeufs': ['Nuits-Saint-Georges premier cru Les Chaboeufs', 'Les Chaboeufs'],
    'fr-nuits-saint-georges-premier-cru-clos-des-forets-saint-georges': ['Clos des Forêts-Saint-Georges', 'Clos des Forets Saint-Georges'],
    'fr-nuits-saint-georges-premier-cru-clos-des-porrets-saint-georges': ['Clos des Porrets Saint-Georges', 'Clos des Porrets'],
    'fr-nuits-saint-georges-premier-cru-les-porrets-saint-georges': ['Les Porrets Saint-Georges', 'Les Porrets'],
    'fr-nuits-saint-georges-premier-cru-les-saints-georges': ['Nuits-Saint-Georges premier cru Les Saint-Georges', 'Les Saint-Georges'],
}


def apply_climat(rid, climat, local_name):
    p = f'data/regions/{rid}.json'
    d = load(p)
    d['classification']['year_created'] = {
        'value': None,
        'note': (
            'AOC Nuits-Saint-Georges recognised 11 September 1936; premier cru climat list recognised 1943 (cahier X); '
            'premier cru parcel area approved by INAO national committee 25 June 2024; homologated cahier des charges '
            'arrêté du 24 décembre 2024 (JORF 3 janvier 2025; BO MASA 27 février 2025). '
            'Individual climat decree date is not stated separately in the checked documents.'
        ),
    }
    d['history'] = {
        'text': (
            f'{local_name} is one of 41 classified premier cru climats (dénomination géographique complémentaire) '
            'within AOC Nuits-Saint-Georges (Côte de Nuits, Côte-d’Or, Burgundy). AOC Nuits-Saint-Georges was '
            'initially recognised by decree of 11 September 1936, premier cru climats were recognised in 1943, '
            'the premier cru parcel area was approved by the INAO national committee on 25 June 2024, and the '
            'current cahier des charges was homologated by arrêté of 24 December 2024 (BO MASA 27 February 2025). '
            'Still red and white wines are permitted at premier cru level.'
        ),
        'key_dates': [
            {'year': 1936, 'event': 'AOC Nuits-Saint-Georges initially recognised (decree of 11 September 1936)'},
            {'year': 1943, 'event': 'Premier cru climat list recognised (cahier X)'},
            {'year': 2024, 'event': 'Premier cru parcel area approved (25 June 2024) and cahier homologated (arrêté of 24 December 2024)'},
        ],
        'sources': [CDC_NSG, INAO_NSG],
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
            f'Nuits-Saint-Georges 1er Cru {climat}',
            f'Nuits-Saint-Georges Premier Cru {climat}',
            f'Nuits-Saint-Georges {climat}',
            f'Nuits St Georges {climat}',
            climat,
        ] + EXTRA_ALIASES.get(rid, [])
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in cands) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, climat, local_name in CLIMATS:
        apply_climat(rid, climat, local_name)
    search_names()
    print(len(CLIMATS), 'regions')
