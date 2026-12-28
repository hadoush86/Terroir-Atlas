"""Tier 13, France DGC Pack 03+04 (Montagny), group 106 (28 Dec 2026): 49 named premier cru climats (2,202 curated total).

Parent: fr-montagny. Generic entry fr-montagny-premier-cru is flagged non-guide (level entry, not a climat) and excluded.
Run after t13_fr1_g105.py, before build_curated.py. Safe to run again: every value is set, not appended.
All INAO / BOAgri / eAmbrosia / Légifrance records cited here were read on 28 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

ACC = "2026-12-28"
S = lambda u, t, p, tier="official": {"url": u, "title": t, "publisher": p, "accessed": ACC, "tier": tier}

CDC_MTG = S(
    "https://info.agriculture.gouv.fr/boagri/document_administratif-a6d08a6a-3210-42d2-8c23-0869f0c8fd25/telechargement",
    "Cahier des charges de l’AOC Montagny (homologué par décret n° 2011-1530 du 14 novembre 2011)",
    "Ministère de l’agriculture, Bulletin officiel (INAO cahier des charges)",
)
EAMB_MTG = S(
    "https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/10798",
    "Single document PDO-FR-A0403 Montagny, Ref. Ares(2011)1336108",
    "European Commission, DG AGRI (eAmbrosia)",
)
JORF_MTG = S(
    "https://www.legifrance.gouv.fr/loda/id/LEGIARTI000024800238/2011-11-17",
    "Décret n° 2011-1530 du 14 novembre 2011 relatif à l’AOC Montagny",
    "Légifrance, République française",
)

CLIMATS = [
    ('fr-montagny-premier-cru-champ-toizeau', 'Champ Toizeau', 'Montagny premier cru Champ Toizeau'),
    ('fr-montagny-premier-cru-chazelle', 'Chazelle', 'Montagny premier cru Chazelle'),
    ('fr-montagny-premier-cru-cornevent', 'Cornevent', 'Montagny premier cru Cornevent'),
    ('fr-montagny-premier-cru-creux-de-beaux-champs', 'Creux de Beaux Champs', 'Montagny premier cru Creux de Beaux Champs'),
    ('fr-montagny-premier-cru-l-epaule', "L'Epaule", "Montagny premier cru L'Epaule"),
    ('fr-montagny-premier-cru-la-condemine-du-vieux-chateau', 'La Condemine du Vieux Château', 'Montagny premier cru La Condemine du Vieux Château'),
    ('fr-montagny-premier-cru-la-grande-piece', 'La Grande Pièce', 'Montagny premier cru La Grande Pièce'),
    ('fr-montagny-premier-cru-la-moulliere', 'La Moullière', 'Montagny premier cru La Moullière'),
    ('fr-montagny-premier-cru-le-clos-chaudron', 'Le Clos Chaudron', 'Montagny premier cru Le Clos Chaudron'),
    ('fr-montagny-premier-cru-le-cloux', 'Le Cloux', 'Montagny premier cru Le Cloux'),
    ('fr-montagny-premier-cru-le-clouzot', 'Le Clouzot', 'Montagny premier cru Le Clouzot'),
    ('fr-montagny-premier-cru-le-vieux-chateau', 'Le Vieux Château', 'Montagny premier cru Le Vieux Château'),
    ('fr-montagny-premier-cru-les-bassets', 'Les Bassets', 'Montagny premier cru Les Bassets'),
    ('fr-montagny-premier-cru-les-beaux-champs', 'Les Beaux Champs', 'Montagny premier cru Les Beaux Champs'),
    ('fr-montagny-premier-cru-les-bonneveaux', 'Les Bonneveaux', 'Montagny premier cru Les Bonneveaux'),
    ('fr-montagny-premier-cru-les-bordes', 'Les Bordes', 'Montagny premier cru Les Bordes'),
    ('fr-montagny-premier-cru-les-bouchots', 'Les Bouchots', 'Montagny premier cru Les Bouchots'),
    ('fr-montagny-premier-cru-les-burnins', 'Les Burnins', 'Montagny premier cru Les Burnins'),
    ('fr-montagny-premier-cru-les-chaniots', 'Les Chaniots', 'Montagny premier cru Les Chaniots'),
    ('fr-montagny-premier-cru-les-chaumelottes', 'Les Chaumelottes', 'Montagny premier cru Les Chaumelottes'),
    ('fr-montagny-premier-cru-les-combes', 'Les Combes', 'Montagny premier cru Les Combes'),
    ('fr-montagny-premier-cru-les-coudrettes', 'Les Coudrettes', 'Montagny premier cru Les Coudrettes'),
    ('fr-montagny-premier-cru-les-coeres', 'Les Coères', 'Montagny premier cru Les Coères'),
    ('fr-montagny-premier-cru-les-craboulettes', 'Les Craboulettes', 'Montagny premier cru Les Craboulettes'),
    ('fr-montagny-premier-cru-les-garcheres', 'Les Garchères', 'Montagny premier cru Les Garchères'),
    ('fr-montagny-premier-cru-les-gouresses', 'Les Gouresses', 'Montagny premier cru Les Gouresses'),
    ('fr-montagny-premier-cru-les-jardins', 'Les Jardins', 'Montagny premier cru Les Jardins'),
    ('fr-montagny-premier-cru-les-las', 'Les Las', 'Montagny premier cru Les Las'),
    ('fr-montagny-premier-cru-les-macles', 'Les Macles', 'Montagny premier cru Les Macles'),
    ('fr-montagny-premier-cru-les-maroques', 'Les Maroques', 'Montagny premier cru Les Maroques'),
    ('fr-montagny-premier-cru-les-paquiers', 'Les Paquiers', 'Montagny premier cru Les Paquiers'),
    ('fr-montagny-premier-cru-les-perrieres', 'Les Perrières', 'Montagny premier cru Les Perrières'),
    ('fr-montagny-premier-cru-les-pidances', 'Les Pidances', 'Montagny premier cru Les Pidances'),
    ('fr-montagny-premier-cru-les-platieres', 'Les Platières', 'Montagny premier cru Les Platières'),
    ('fr-montagny-premier-cru-les-resses', 'Les Resses', 'Montagny premier cru Les Resses'),
    ('fr-montagny-premier-cru-les-treufferes', 'Les Treuffères', 'Montagny premier cru Les Treuffères'),
    ('fr-montagny-premier-cru-les-vignes-derriere', 'Les Vignes Derrière', 'Montagny premier cru Les Vignes Derrière'),
    ('fr-montagny-premier-cru-les-vignes-des-pres', 'Les Vignes des Prés', 'Montagny premier cru Les Vignes des Prés'),
    ('fr-montagny-premier-cru-les-vignes-longues', 'Les Vignes longues', 'Montagny premier cru Les Vignes longues'),
    ('fr-montagny-premier-cru-mont-laurent', 'Mont Laurent', 'Montagny premier cru Mont Laurent'),
    ('fr-montagny-premier-cru-montcuchot', 'Montcuchot', 'Montagny premier cru Montcuchot'),
    ('fr-montagny-premier-cru-montorge', 'Montorge', 'Montagny premier cru Montorge'),
    ('fr-montagny-premier-cru-saint-ytages', 'Saint-Ytages', 'Montagny premier cru Saint-Ytages'),
    ('fr-montagny-premier-cru-sainte-morille', 'Sainte-Morille', 'Montagny premier cru Sainte-Morille'),
    ('fr-montagny-premier-cru-sous-les-feilles', 'Sous les Feilles', 'Montagny premier cru Sous les Feilles'),
    ('fr-montagny-premier-cru-vigne-du-soleil', 'Vigne du soleil', 'Montagny premier cru Vigne du soleil'),
    ('fr-montagny-premier-cru-vignes-couland', 'Vignes Couland', 'Montagny premier cru Vignes Couland'),
    ('fr-montagny-premier-cru-vignes-saint-pierre', 'Vignes Saint-Pierre', 'Montagny premier cru Vignes Saint-Pierre'),
    ('fr-montagny-premier-cru-vignes-sur-le-cloux', 'Vignes sur le Cloux', 'Montagny premier cru Vignes sur le Cloux'),
]


EXTRA_ALIASES = {
    'fr-montagny-premier-cru-sainte-morille': ['Montagny premier cru Sainte Morille', 'Sainte Morille'],
    'fr-montagny-premier-cru-creux-de-beaux-champs': ['Montagny premier cru Creux de Beaux champs', 'Creux de Beaux champs'],
    'fr-montagny-premier-cru-les-beaux-champs': ['Montagny premier cru Les Beaux champs', 'Les Beaux champs'],
    'fr-montagny-premier-cru-l-epaule': ['Montagny premier cru L’Epaule', 'L’Epaule', "L'Epaule"],
}


def apply_climat(rid, climat, local_name):
    p = f'data/regions/{rid}.json'
    d = load(p)
    d['classification']['year_created'] = {
        'value': None,
        'note': (
            'AOC Montagny recognised 11 September 1936; future premier cru climat list initiated 1943 (cahier X); '
            'premier cru parcel area approved 31 May 1991; homologated cahier des charges Décret n° 2011-1530 '
            'du 14 novembre 2011. Individual climat decree date is not stated separately in the checked documents.'
        ),
    }
    d['history'] = {
        'text': (
            f'{local_name} is one of 49 classified premier cru climats (dénomination géographique complémentaire) '
            'within AOC Montagny (Côte Chalonnaise, Burgundy). AOC Montagny was initially recognised by decree of '
            '11 September 1936, climats eligible for the premier cru mention were entered on the 1943 list, the '
            'premier cru parcel area was approved by the INAO national committee on 31 May 1991, and the current '
            'cahier des charges was homologated by Décret n° 2011-1530 of 14 November 2011. Still white Chardonnay only.'
        ),
        'key_dates': [
            {'year': 1936, 'event': 'AOC Montagny initially recognised (decree of 11 September 1936)'},
            {'year': 1943, 'event': 'Climats entered on the list eligible for the premier cru mention (cahier X)'},
            {'year': 1991, 'event': 'Premier cru parcel area approved by INAO national committee (31 May 1991)'},
            {'year': 2011, 'event': 'Homologated cahier des charges approved (Décret n° 2011-1530, 14 November 2011)'},
        ],
        'sources': [CDC_MTG, EAMB_MTG, JORF_MTG],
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
            f'Montagny 1er Cru {climat}',
            f'Montagny Premier Cru {climat}',
            f'Montagny {climat}',
            climat,
        ] + EXTRA_ALIASES.get(rid, [])
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in cands) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, climat, local_name in CLIMATS:
        apply_climat(rid, climat, local_name)
    search_names()
    print(len(CLIMATS), 'regions')
