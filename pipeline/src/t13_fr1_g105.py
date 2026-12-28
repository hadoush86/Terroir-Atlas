"""Tier 13, France DGC Pack 01+02 (Chassagne-Montrachet), group 105 (28 Dec 2026): 55 named premier cru climats (2,153 curated total).

Parent: fr-chassagne-montrachet. Generic entry fr-chassagne-montrachet-premier-cru is flagged non-guide (level entry, not a climat) and excluded.
Run after t13_us8_g104.py, before build_curated.py. Safe to run again: every value is set, not appended.
All INAO / eAmbrosia / Légifrance / BIVB-hosted cahier des charges records cited here were read on 28 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

ACC = "2026-12-28"
S = lambda u, t, p, tier="official": {"url": u, "title": t, "publisher": p, "accessed": ACC, "tier": tier}

INAO_CM = S(
    "https://www.inao.gouv.fr/produit/chassagne-montrachet-rouge-ou-chassagne-montrachet-cote-de-beaune-9835",
    "Chassagne-Montrachet rouge ou Chassagne-Montrachet Côte de Beaune (INAO product page)",
    "Institut national de l’origine et de la qualité (INAO)",
)
EAMB_CM = S(
    "https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/11332",
    "Single document PDO-FR-A1021 Chassagne-Montrachet, Ref. Ares(2011)1378354",
    "European Commission, DG AGRI (eAmbrosia)",
)
CDC_CM = S(
    "https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/6898",
    "Cahier des charges de l’AOC Chassagne-Montrachet (homologué par décret n° 2011-1753 du 2 décembre 2011)",
    "INAO / Ministère de l’Agriculture, via European Commission eAmbrosia",
)
JORF_CM = S(
    "https://www.legifrance.gouv.fr/jorf/jo/2011/12/06/0282",
    "JORF n° 0282 du 6 décembre 2011 — Décret n° 2011-1753 relatif à l’AOC Chassagne-Montrachet",
    "Légifrance, République française",
)

CLIMATS = [
    ('fr-chassagne-montrachet-premier-cru-abbaye-de-morgeot', 'Abbaye de Morgeot', 'Chassagne-Montrachet premier cru Abbaye de Morgeot'),
    ('fr-chassagne-montrachet-premier-cru-blanchot-dessus', 'Blanchot dessus', 'Chassagne-Montrachet premier cru Blanchot dessus'),
    ('fr-chassagne-montrachet-premier-cru-bois-de-chassagne', 'Bois de Chassagne', 'Chassagne-Montrachet premier cru Bois de Chassagne'),
    ('fr-chassagne-montrachet-premier-cru-cailleret', 'Cailleret', 'Chassagne-Montrachet premier cru Cailleret'),
    ('fr-chassagne-montrachet-premier-cru-champs-jendreau', 'Champs Jendreau', 'Chassagne-Montrachet premier cru Champs Jendreau'),
    ('fr-chassagne-montrachet-premier-cru-chassagne', 'Chassagne', 'Chassagne-Montrachet premier cru Chassagne'),
    ('fr-chassagne-montrachet-premier-cru-chassagne-du-clos-saint-jean', 'Chassagne du Clos Saint-Jean', 'Chassagne-Montrachet premier cru Chassagne du Clos Saint-Jean'),
    ('fr-chassagne-montrachet-premier-cru-clos-chareau', 'Clos Chareau', 'Chassagne-Montrachet premier cru Clos Chareau'),
    ('fr-chassagne-montrachet-premier-cru-clos-pitois', 'Clos Pitois', 'Chassagne-Montrachet premier cru Clos Pitois'),
    ('fr-chassagne-montrachet-premier-cru-clos-saint-jean', 'Clos Saint-Jean', 'Chassagne-Montrachet premier cru Clos Saint-Jean'),
    ('fr-chassagne-montrachet-premier-cru-dent-de-chien', 'Dent de Chien', 'Chassagne-Montrachet premier cru Dent de Chien'),
    ('fr-chassagne-montrachet-premier-cru-en-cailleret', 'En Cailleret', 'Chassagne-Montrachet premier cru En Cailleret'),
    ('fr-chassagne-montrachet-premier-cru-en-remilly', 'En Remilly', 'Chassagne-Montrachet premier cru En Remilly'),
    ('fr-chassagne-montrachet-premier-cru-en-virondot', 'En Virondot', 'Chassagne-Montrachet premier cru En Virondot'),
    ('fr-chassagne-montrachet-premier-cru-ez-crets', 'Ez Crets', 'Chassagne-Montrachet premier cru Ez Crets'),
    ('fr-chassagne-montrachet-premier-cru-ez-crottes', 'Ez Crottes', 'Chassagne-Montrachet premier cru Ez Crottes'),
    ('fr-chassagne-montrachet-premier-cru-francemont', 'Francemont', 'Chassagne-Montrachet premier cru Francemont'),
    ('fr-chassagne-montrachet-premier-cru-guerchere', 'Guerchère', 'Chassagne-Montrachet premier cru Guerchère'),
    ('fr-chassagne-montrachet-premier-cru-la-boudriotte', 'La Boudriotte', 'Chassagne-Montrachet premier cru La Boudriotte'),
    ('fr-chassagne-montrachet-premier-cru-la-cardeuse', 'La Cardeuse', 'Chassagne-Montrachet premier cru La Cardeuse'),
    ('fr-chassagne-montrachet-premier-cru-la-chapelle', 'La Chapelle', 'Chassagne-Montrachet premier cru La Chapelle'),
    ('fr-chassagne-montrachet-premier-cru-la-grande-borne', 'La Grande Borne', 'Chassagne-Montrachet premier cru La Grande Borne'),
    ('fr-chassagne-montrachet-premier-cru-la-grande-montagne', 'La Grande Montagne', 'Chassagne-Montrachet premier cru La Grande Montagne'),
    ('fr-chassagne-montrachet-premier-cru-la-maltroie', 'La Maltroie', 'Chassagne-Montrachet premier cru La Maltroie'),
    ('fr-chassagne-montrachet-premier-cru-la-romanee', 'La Romanée', 'Chassagne-Montrachet premier cru La Romanée'),
    ('fr-chassagne-montrachet-premier-cru-la-roquemaure', 'La Roquemaure', 'Chassagne-Montrachet premier cru La Roquemaure'),
    ('fr-chassagne-montrachet-premier-cru-les-baudines', 'Les Baudines', 'Chassagne-Montrachet premier cru Les Baudines'),
    ('fr-chassagne-montrachet-premier-cru-les-boirettes', 'Les Boirettes', 'Chassagne-Montrachet premier cru Les Boirettes'),
    ('fr-chassagne-montrachet-premier-cru-les-bondues', 'Les Bondues', 'Chassagne-Montrachet premier cru Les Bondues'),
    ('fr-chassagne-montrachet-premier-cru-les-brussonnes', 'Les Brussonnes', 'Chassagne-Montrachet premier cru Les Brussonnes'),
    ('fr-chassagne-montrachet-premier-cru-les-champs-gain', 'Les Champs gain', 'Chassagne-Montrachet premier cru Les Champs gain'),
    ('fr-chassagne-montrachet-premier-cru-les-chaumes', 'Les Chaumes', 'Chassagne-Montrachet premier cru Les Chaumes'),
    ('fr-chassagne-montrachet-premier-cru-les-chaumees', 'Les Chaumées', 'Chassagne-Montrachet premier cru Les Chaumées'),
    ('fr-chassagne-montrachet-premier-cru-les-chenevottes', 'Les Chenevottes', 'Chassagne-Montrachet premier cru Les Chenevottes'),
    ('fr-chassagne-montrachet-premier-cru-les-combards', 'Les Combards', 'Chassagne-Montrachet premier cru Les Combards'),
    ('fr-chassagne-montrachet-premier-cru-les-commes', 'Les Commes', 'Chassagne-Montrachet premier cru Les Commes'),
    ('fr-chassagne-montrachet-premier-cru-les-embazees', 'Les Embazées', 'Chassagne-Montrachet premier cru Les Embazées'),
    ('fr-chassagne-montrachet-premier-cru-les-fairendes', 'Les Fairendes', 'Chassagne-Montrachet premier cru Les Fairendes'),
    ('fr-chassagne-montrachet-premier-cru-les-grandes-ruchottes', 'Les Grandes Ruchottes', 'Chassagne-Montrachet premier cru Les Grandes Ruchottes'),
    ('fr-chassagne-montrachet-premier-cru-les-grands-clos', 'Les Grands Clos', 'Chassagne-Montrachet premier cru Les Grands Clos'),
    ('fr-chassagne-montrachet-premier-cru-les-macherelles', 'Les Macherelles', 'Chassagne-Montrachet premier cru Les Macherelles'),
    ('fr-chassagne-montrachet-premier-cru-les-murees', 'Les Murées', 'Chassagne-Montrachet premier cru Les Murées'),
    ('fr-chassagne-montrachet-premier-cru-les-pasquelles', 'Les Pasquelles', 'Chassagne-Montrachet premier cru Les Pasquelles'),
    ('fr-chassagne-montrachet-premier-cru-les-petites-fairendes', 'Les Petites Fairendes', 'Chassagne-Montrachet premier cru Les Petites Fairendes'),
    ('fr-chassagne-montrachet-premier-cru-les-petits-clos', 'Les Petits Clos', 'Chassagne-Montrachet premier cru Les Petits Clos'),
    ('fr-chassagne-montrachet-premier-cru-les-places', 'Les Places', 'Chassagne-Montrachet premier cru Les Places'),
    ('fr-chassagne-montrachet-premier-cru-les-rebichets', 'Les Rebichets', 'Chassagne-Montrachet premier cru Les Rebichets'),
    ('fr-chassagne-montrachet-premier-cru-les-vergers', 'Les Vergers', 'Chassagne-Montrachet premier cru Les Vergers'),
    ('fr-chassagne-montrachet-premier-cru-morgeot', 'Morgeot', 'Chassagne-Montrachet premier cru Morgeot'),
    ('fr-chassagne-montrachet-premier-cru-petingeret', 'Petingeret', 'Chassagne-Montrachet premier cru Petingeret'),
    ('fr-chassagne-montrachet-premier-cru-tonton-marcel', 'Tonton Marcel', 'Chassagne-Montrachet premier cru Tonton Marcel'),
    ('fr-chassagne-montrachet-premier-cru-tete-du-clos', 'Tête du Clos', 'Chassagne-Montrachet premier cru Tête du Clos'),
    ('fr-chassagne-montrachet-premier-cru-vide-bourse', 'Vide Bourse', 'Chassagne-Montrachet premier cru Vide Bourse'),
    ('fr-chassagne-montrachet-premier-cru-vigne-blanche', 'Vigne Blanche', 'Chassagne-Montrachet premier cru Vigne Blanche'),
    ('fr-chassagne-montrachet-premier-cru-vigne-derriere', 'Vigne Derrière', 'Chassagne-Montrachet premier cru Vigne Derrière'),
]


def apply_climat(rid, climat, local_name):
    p = f'data/regions/{rid}.json'
    d = load(p)
    d['classification']['year_created'] = {
        'value': None,
        'note': (
            'AOC Chassagne-Montrachet recognised 31 July 1937; premier cru climat list recognised 1943 (eAmbrosia); '
            'homologated cahier des charges Décret n° 2011-1753 du 2 décembre 2011. '
            'Individual climat decree date is not stated separately in the checked documents.'
        ),
    }
    d['history'] = {
        'text': (
            f'{local_name} is one of 55 classified premier cru climats (dénomination géographique complémentaire) '
            'within AOC Chassagne-Montrachet (Côte de Beaune, Burgundy). AOC Chassagne-Montrachet was initially '
            'recognised by decree of 31 July 1937, its premier cru climat list was recognised in 1943 (eAmbrosia), '
            'and its homologated cahier des charges was approved by Décret n° 2011-1753 of 2 December 2011 '
            '(premier cru parcel area approved 9 June 2010). Both still white and still red wines are covered at '
            'premier cru level; no per-climat colour restriction is stated in the checked official documents.'
        ),
        'key_dates': [
            {'year': 1937, 'event': 'AOC Chassagne-Montrachet initially recognised (decree of 31 July 1937)'},
            {'year': 1943, 'event': 'Chassagne-Montrachet premier cru climat list recognised (eAmbrosia)'},
            {'year': 2011, 'event': 'Homologated cahier des charges approved (Décret n° 2011-1753, 2 December 2011)'},
        ],
        'sources': [CDC_CM, EAMB_CM, JORF_CM, INAO_CM],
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
            f'Chassagne-Montrachet 1er Cru {climat}',
            f'Chassagne Montrachet Premier Cru {climat}',
            f'Chassagne-Montrachet {climat}',
            climat,
        ]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in cands) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, climat, local_name in CLIMATS:
        apply_climat(rid, climat, local_name)
    search_names()
    print(len(CLIMATS), 'regions')
