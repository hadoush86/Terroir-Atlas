"""Tier 13, France DGC Pack 05+06 (Beaune), group 107 (28 Dec 2026): 42 named premier cru climats (2,244 curated total).

Parent: fr-beaune. Generic entry fr-beaune-premier-cru is flagged non-guide (level entry, not a climat) and excluded.
Run after t13_fr2_g106.py, before build_curated.py. Safe to run again: every value is set, not appended.
All INAO / eAmbrosia / Légifrance records cited here were read on 28 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

ACC = "2026-12-28"
S = lambda u, t, p, tier="official": {"url": u, "title": t, "publisher": p, "accessed": ACC, "tier": tier}

CDC_BEA = S(
    "https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/6891",
    "Cahier des charges de l’AOC Beaune (homologué par décret n° 2011-1751 du 2 décembre 2011)",
    "INAO / French Ministry of Agriculture, via European Commission eAmbrosia (PDO-FR-A1022)",
)
JORF_BEA = S(
    "https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000024923948",
    "Décret n° 2011-1751 du 2 décembre 2011 relatif à l’AOC Beaune",
    "Légifrance, République française",
)
INAO_BEA = S(
    "https://www.inao.gouv.fr/produit/beaune-7696",
    "Beaune (in French)",
    "INAO",
)

CLIMATS = [
    ('fr-beaune-premier-cru-a-l-ecu', "A l'Ecu", "Beaune premier cru A l'Ecu"),
    ('fr-beaune-premier-cru-aux-coucherias', 'Aux Coucherias', 'Beaune premier cru Aux Coucherias'),
    ('fr-beaune-premier-cru-aux-cras', 'Aux Cras', 'Beaune premier cru Aux Cras'),
    ('fr-beaune-premier-cru-belissand', 'Belissand', 'Beaune premier cru Belissand'),
    ('fr-beaune-premier-cru-blanches-fleurs', 'Blanches Fleurs', 'Beaune premier cru Blanches Fleurs'),
    ('fr-beaune-premier-cru-champs-pimont', 'Champs Pimont', 'Beaune premier cru Champs Pimont'),
    ('fr-beaune-premier-cru-clos-de-l-ecu', "Clos de l'Ecu", "Beaune premier cru Clos de l'Ecu"),
    ('fr-beaune-premier-cru-clos-de-la-feguine', 'Clos de la Feguine', 'Beaune premier cru Clos de la Feguine'),
    ('fr-beaune-premier-cru-clos-de-la-mousse', 'Clos de la Mousse', 'Beaune premier cru Clos de la Mousse'),
    ('fr-beaune-premier-cru-clos-des-avaux', 'Clos des Avaux', 'Beaune premier cru Clos des Avaux'),
    ('fr-beaune-premier-cru-clos-des-ursules', 'Clos des Ursules', 'Beaune premier cru Clos des Ursules'),
    ('fr-beaune-premier-cru-clos-du-roi', 'Clos du Roi', 'Beaune premier cru Clos du Roi'),
    ('fr-beaune-premier-cru-clos-saint-landry', 'Clos Saint-Landry', 'Beaune premier cru Clos Saint-Landry'),
    ('fr-beaune-premier-cru-en-genet', 'En Genêt', 'Beaune premier cru En Genêt'),
    ('fr-beaune-premier-cru-en-l-orme', "En l'Orme", "Beaune premier cru En l'Orme"),
    ('fr-beaune-premier-cru-la-mignotte', 'La Mignotte', 'Beaune premier cru La Mignotte'),
    ('fr-beaune-premier-cru-le-bas-des-teurons', 'Le Bas des Teurons', 'Beaune premier cru Le Bas des Teurons'),
    ('fr-beaune-premier-cru-le-clos-des-mouches', 'Le Clos des Mouches', 'Beaune premier cru Le Clos des Mouches'),
    ('fr-beaune-premier-cru-les-aigrots', 'Les Aigrots', 'Beaune premier cru Les Aigrots'),
    ('fr-beaune-premier-cru-les-avaux', 'Les Avaux', 'Beaune premier cru Les Avaux'),
    ('fr-beaune-premier-cru-les-boucherottes', 'Les Boucherottes', 'Beaune premier cru Les Boucherottes'),
    ('fr-beaune-premier-cru-les-bressandes', 'Les Bressandes', 'Beaune premier cru Les Bressandes'),
    ('fr-beaune-premier-cru-les-cents-vignes', 'Les Cents Vignes', 'Beaune premier cru Les Cents Vignes'),
    ('fr-beaune-premier-cru-les-chouacheux', 'Les Chouacheux', 'Beaune premier cru Les Chouacheux'),
    ('fr-beaune-premier-cru-les-epenotes', 'Les Epenotes', 'Beaune premier cru Les Epenotes'),
    ('fr-beaune-premier-cru-les-feves', 'Les Fèves', 'Beaune premier cru Les Fèves'),
    ('fr-beaune-premier-cru-les-greves', 'Les Grèves', 'Beaune premier cru Les Grèves'),
    ('fr-beaune-premier-cru-les-marconnets', 'Les Marconnets', 'Beaune premier cru Les Marconnets'),
    ('fr-beaune-premier-cru-les-montrevenots', 'Les Montrevenots', 'Beaune premier cru Les Montrevenots'),
    ('fr-beaune-premier-cru-les-perrieres', 'Les Perrières', 'Beaune premier cru Les Perrières'),
    ('fr-beaune-premier-cru-les-reverses', 'Les Reversés', 'Beaune premier cru Les Reversés'),
    ('fr-beaune-premier-cru-les-sceaux', 'Les Sceaux', 'Beaune premier cru Les Sceaux'),
    ('fr-beaune-premier-cru-les-seurey', 'Les Seurey', 'Beaune premier cru Les Seurey'),
    ('fr-beaune-premier-cru-les-sizies', 'Les Sizies', 'Beaune premier cru Les Sizies'),
    ('fr-beaune-premier-cru-les-teurons', 'Les Teurons', 'Beaune premier cru Les Teurons'),
    ('fr-beaune-premier-cru-les-toussaints', 'Les Toussaints', 'Beaune premier cru Les Toussaints'),
    ('fr-beaune-premier-cru-les-tuvilains', 'Les Tuvilains', 'Beaune premier cru Les Tuvilains'),
    ('fr-beaune-premier-cru-les-vignes-franches', 'Les Vignes Franches', 'Beaune premier cru Les Vignes Franches'),
    ('fr-beaune-premier-cru-montee-rouge', 'Montée Rouge', 'Beaune premier cru Montée Rouge'),
    ('fr-beaune-premier-cru-pertuisots', 'Pertuisots', 'Beaune premier cru Pertuisots'),
    ('fr-beaune-premier-cru-sur-les-greves', 'Sur les Grèves', 'Beaune premier cru Sur les Grèves'),
    ('fr-beaune-premier-cru-sur-les-greves-clos-saint-anne', 'Sur les Grèves - Clos Saint-Anne', 'Beaune premier cru Sur les Grèves - Clos Saint-Anne'),
]

EXTRA_ALIASES = {
    'fr-beaune-premier-cru-a-l-ecu': ['Beaune premier cru A l’Ecu', 'A l’Ecu', "A l'Écu", 'Beaune premier cru À l’Écu'],
    'fr-beaune-premier-cru-belissand': ['Beaune premier cru Bélissand', 'Bélissand'],
    'fr-beaune-premier-cru-clos-de-l-ecu': ['Beaune premier cru Clos de l’Ecu', 'Clos de l’Ecu', "Clos de l'Écu"],
    'fr-beaune-premier-cru-clos-de-la-feguine': ['Beaune premier cru Clos de la Féguine', 'Clos de la Féguine'],
    'fr-beaune-premier-cru-clos-du-roi': ['Beaune premier cru Clos de roi', 'Clos de roi'],
    'fr-beaune-premier-cru-en-l-orme': ['Beaune premier cru En l’Orme', 'En l’Orme'],
    'fr-beaune-premier-cru-les-cents-vignes': ['Beaune premier cru Les Cent Vignes', 'Les Cent Vignes'],
    'fr-beaune-premier-cru-les-epenotes': ['Beaune premier cru Les Épenotes', 'Les Épenotes'],
    'fr-beaune-premier-cru-sur-les-greves-clos-saint-anne': [
        'Beaune premier cru Sur les Grèves-Clos Sainte-Anne',
        'Sur les Grèves-Clos Sainte-Anne',
        'Clos Sainte-Anne',
        'Clos Saint-Anne',
    ],
}


def apply_climat(rid, climat, local_name):
    p = f'data/regions/{rid}.json'
    d = load(p)
    d['classification']['year_created'] = {
        'value': None,
        'note': (
            'AOC Beaune recognised 11 September 1936; premier cru sites listed 1943; '
            'premier cru parcel area approved by INAO national committee 24–25 June 1987; '
            'homologated cahier des charges Décret n° 2011-1751 du 2 décembre 2011. '
            'Individual climat decree date is not stated separately in the checked documents.'
        ),
    }
    d['history'] = {
        'text': (
            f'{local_name} is one of 42 classified premier cru climats (dénomination géographique complémentaire) '
            'within AOC Beaune (Côte de Beaune, Côte-d’Or, Burgundy). AOC Beaune was initially recognised by decree of '
            '11 September 1936, premier cru climats were listed in 1943, the premier cru parcel area was approved by '
            'the INAO national committee on 24–25 June 1987, and the current cahier des charges was homologated by '
            'Décret n° 2011-1751 of 2 December 2011. Still red and white wines are permitted at premier cru level.'
        ),
        'key_dates': [
            {'year': 1936, 'event': 'AOC Beaune initially recognised (decree of 11 September 1936)'},
            {'year': 1943, 'event': 'Premier cru climats listed for AOC Beaune'},
            {'year': 1987, 'event': 'Premier cru parcel area approved by INAO national committee (24–25 June 1987)'},
            {'year': 2011, 'event': 'Homologated cahier des charges approved (Décret n° 2011-1751, 2 December 2011)'},
        ],
        'sources': [CDC_BEA, JORF_BEA, INAO_BEA],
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
            f'Beaune 1er Cru {climat}',
            f'Beaune Premier Cru {climat}',
            f'Beaune {climat}',
            climat,
        ] + EXTRA_ALIASES.get(rid, [])
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in cands) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, climat, local_name in CLIMATS:
        apply_climat(rid, climat, local_name)
    search_names()
    print(len(CLIMATS), 'regions')
