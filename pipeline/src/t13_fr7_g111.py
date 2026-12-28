"""Tier 13, France DGC Pack 10 (Mercurey), group 111 (28 Dec 2026): 32 named premier cru climats (2,381 curated total).

Parent: fr-mercurey. Generic entry fr-mercurey-premier-cru is flagged non-guide (level entry, not a climat) and excluded.
Run after t13_fr6_g110.py, before build_curated.py. Safe to run again: every value is set, not appended.
All INAO / BOAgri / Légifrance records cited here were read on 28 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

ACC = "2026-12-28"
S = lambda u, t, p, tier="official": {"url": u, "title": t, "publisher": p, "accessed": ACC, "tier": tier}

CDC_MER25 = S(
    "https://info.agriculture.gouv.fr/boagri/document_administratif-84e3b2df-7c1c-489f-8058-fc3b3babba25/telechargement",
    "Cahier des charges de l’AOC Mercurey (homologué par arrêté du 1er septembre 2025, JORF 3 septembre 2025, BO MASA 11 septembre 2025)",
    "Ministère de l’agriculture, Bulletin officiel (INAO cahier des charges)",
)
JORF_MER25 = S(
    "https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000052180580",
    "Arrêté du 1er septembre 2025 homologuant le cahier des charges de l’AOC Mercurey (NOR AGRT2519864A)",
    "Légifrance, République française",
)
INAO_MER = S(
    "https://www.inao.gouv.fr/node/35604/printable/pdf",
    "Mercurey premier cru Les Croichots rouge (in French)",
    "INAO",
)

CLIMATS = [
    ('fr-mercurey-premier-cru-clos-de-paradis', 'Clos de Paradis', 'Mercurey premier cru Clos de Paradis'),
    ('fr-mercurey-premier-cru-clos-des-barraults', 'Clos des Barraults', 'Mercurey premier cru Clos des Barraults'),
    ('fr-mercurey-premier-cru-clos-des-grands-voyens', 'Clos des grands Voyens', 'Mercurey premier cru Clos des grands Voyens'),
    ('fr-mercurey-premier-cru-clos-des-montaigus', 'Clos des Montaigus', 'Mercurey Premier Cru Clos des Montaigus'),
    ('fr-mercurey-premier-cru-clos-des-myglands', 'Clos des Myglands', 'Mercurey premier cru Clos des Myglands'),
    ('fr-mercurey-premier-cru-clos-du-chateau-de-montaigu', 'Clos du Château de Montaigu', 'Mercurey Premier Cru Clos du Château de Montaigu'),
    ('fr-mercurey-premier-cru-clos-marcilly', 'Clos Marcilly', 'Mercurey premier cru Clos Marcilly'),
    ('fr-mercurey-premier-cru-clos-tonnerre', 'Clos Tonnerre', 'Mercurey premier cru Clos Tonnerre'),
    ('fr-mercurey-premier-cru-clos-voyens', 'Clos Voyens', 'Mercurey premier cru Clos Voyens'),
    ('fr-mercurey-premier-cru-grand-clos-fortoul', 'Grand Clos Fortoul', 'Mercurey premier cru Grand Clos Fortoul'),
    ('fr-mercurey-premier-cru-grifferes', 'Griffères', 'Mercurey premier cru Griffères'),
    ('fr-mercurey-premier-cru-la-bondue', 'La Bondue', 'Mercurey premier cru La Bondue'),
    ('fr-mercurey-premier-cru-la-cailloute', 'La Cailloute', 'Mercurey premier cru La Cailloute'),
    ('fr-mercurey-premier-cru-la-chassiere', 'La Chassière', 'Mercurey premier cru La Chassière'),
    ('fr-mercurey-premier-cru-la-levriere', 'La Levrière', 'Mercurey premier cru La Levrière'),
    ('fr-mercurey-premier-cru-la-mission', 'La Mission', 'Mercurey premier cru La Mission'),
    ('fr-mercurey-premier-cru-le-clos-du-roy', 'Le Clos du Roy', 'Mercurey premier cru Le Clos du Roy'),
    ('fr-mercurey-premier-cru-le-clos-l-eveque', "Le Clos l'Evêque", "Mercurey premier cru Le Clos l'Evêque"),
    ('fr-mercurey-premier-cru-les-byots', 'Les Byots', 'Mercurey premier cru Les Byots'),
    ('fr-mercurey-premier-cru-les-champs-martin', 'Les Champs Martin', 'Mercurey premier cru Les Champs Martin'),
    ('fr-mercurey-premier-cru-les-combins', 'Les Combins', 'Mercurey premier cru Les Combins'),
    ('fr-mercurey-premier-cru-les-croichots', 'Les Croichots', 'Mercurey premier cru Les Croichots'),
    ('fr-mercurey-premier-cru-les-crets', 'Les Crêts', 'Mercurey premier cru Les Crêts'),
    ('fr-mercurey-premier-cru-les-fourneaux', 'Les Fourneaux', 'Mercurey premier cru Les Fourneaux'),
    ('fr-mercurey-premier-cru-les-montaigus', 'Les Montaigus', 'Mercurey premier cru Les Montaigus'),
    ('fr-mercurey-premier-cru-les-naugues', 'Les Naugues', 'Mercurey premier cru Les Naugues'),
    ('fr-mercurey-premier-cru-les-puillets', 'Les Puillets', 'Mercurey premier cru Les Puillets'),
    ('fr-mercurey-premier-cru-les-ruelles', 'Les Ruelles', 'Mercurey premier cru Les Ruelles'),
    ('fr-mercurey-premier-cru-les-saumonts', 'Les Saumonts', 'Mercurey premier cru Les Saumonts'),
    ('fr-mercurey-premier-cru-les-vasees', 'Les Vasées', 'Mercurey premier cru Les Vasées'),
    ('fr-mercurey-premier-cru-les-velley', 'Les Velley', 'Mercurey premier cru Les Velley'),
    ('fr-mercurey-premier-cru-sazenay', 'Sazenay', 'Mercurey premier cru Sazenay'),
]

EXTRA_ALIASES = {
    'fr-mercurey-premier-cru-clos-des-grands-voyens': ['Mercurey premier cru Clos des Grands Voyens', 'Clos des Grands Voyens'],
    'fr-mercurey-premier-cru-clos-des-montaigus': ['Mercurey premier cru Clos des Montaigus'],
    'fr-mercurey-premier-cru-clos-du-chateau-de-montaigu': ['Mercurey premier cru Clos du Château de Montaigu'],
    'fr-mercurey-premier-cru-le-clos-l-eveque': ['Mercurey premier cru Le Clos l’Evêque', 'Le Clos l’Evêque', "Le Clos l'Évêque"],
}


def apply_climat(rid, climat, local_name):
    p = f'data/regions/{rid}.json'
    d = load(p)
    d['classification']['year_created'] = {
        'value': None,
        'note': (
            'AOC Mercurey recognised 11 September 1936; first premier cru climats recognised 1943 (cahier X); '
            'premier cru parcel area approved 7–8 November 1990, 5–6 November 1997 and 26–27 February 2003; '
            'homologated cahier des charges arrêté du 1er septembre 2025 (JORF 3 septembre 2025; BO MASA 11 septembre '
            '2025). Individual climat decree date is not stated separately in the checked documents.'
        ),
    }
    d['history'] = {
        'text': (
            f'{local_name} is one of 32 classified premier cru climats (dénomination géographique complémentaire) '
            'within AOC Mercurey (Côte Chalonnaise, Saône-et-Loire, Burgundy). AOC Mercurey was initially recognised '
            'by decree of 11 September 1936, the first premier cru climats were recognised in 1943, the premier cru '
            'parcel area was approved in 1990, 1997 and 2003, and the current cahier des charges was homologated by '
            'arrêté of 1 September 2025 (abrogating Décret n° 2011-1295). Still red and white wines are permitted at '
            'premier cru level.'
        ),
        'key_dates': [
            {'year': 1936, 'event': 'AOC Mercurey initially recognised (decree of 11 September 1936)'},
            {'year': 1943, 'event': 'First premier cru climats recognised (cahier X)'},
            {'year': 2003, 'event': 'Premier cru parcel area approvals completed (1990, 1997, 26–27 February 2003)'},
            {'year': 2025, 'event': 'Homologated cahier des charges approved (arrêté of 1 September 2025, BO MASA 11 September 2025)'},
        ],
        'sources': [CDC_MER25, JORF_MER25, INAO_MER],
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
            f'Mercurey 1er Cru {climat}',
            f'Mercurey Premier Cru {climat}',
            f'Mercurey {climat}',
            climat,
        ] + EXTRA_ALIASES.get(rid, [])
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in cands) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, climat, local_name in CLIMATS:
        apply_climat(rid, climat, local_name)
    search_names()
    print(len(CLIMATS), 'regions')
