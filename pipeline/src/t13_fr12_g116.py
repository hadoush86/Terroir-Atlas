"""Tier 13, France DGC Pack 15 (Gevrey-Chambertin), group 116 (28 Dec 2026): 26 named premier cru climats (2,522 curated total).

Parent: fr-gevrey-chambertin. Generic entry fr-gevrey-chambertin-premier-cru is flagged non-guide (level entry, not a climat) and excluded.
Run after t13_fr11_g115.py, before build_curated.py. Safe to run again: every value is set, not appended.
All INAO / eAmbrosia records cited here were read on 28 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

ACC = "2026-12-28"
S = lambda u, t, p, tier="official": {"url": u, "title": t, "publisher": p, "accessed": ACC, "tier": tier}

CDC_GEV = S(
    "https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/2697",
    "Cahier des charges de l’AOC Gevrey-Chambertin (homologué par décret n° 2011-1381 du 25 octobre 2011, JORF 28 octobre 2011)",
    "INAO / Ministère de l’agriculture, via European Commission eAmbrosia",
)
INAO_GEV = S(
    "https://www.inao.gouv.fr/produit/gevrey-chambertin-7700",
    "Gevrey-Chambertin (in French)",
    "INAO",
)

CLIMATS = [
    ('fr-gevrey-chambertin-premier-cru-au-closeau', 'Au Closeau', 'Gevrey-Chambertin premier cru Au Closeau'),
    ('fr-gevrey-chambertin-premier-cru-aux-combottes', 'Aux Combottes', 'Gevrey-Chambertin premier cru Aux Combottes'),
    ('fr-gevrey-chambertin-premier-cru-bel-air', 'Bel Air', 'Gevrey-Chambertin premier cru Bel Air'),
    ('fr-gevrey-chambertin-premier-cru-champeaux', 'Champeaux', 'Gevrey-Chambertin premier cru Champeaux'),
    ('fr-gevrey-chambertin-premier-cru-champonnet', 'Champonnet', 'Gevrey-Chambertin premier cru Champonnet'),
    ('fr-gevrey-chambertin-premier-cru-cherbaudes', 'Cherbaudes', 'Gevrey-Chambertin premier cru Cherbaudes'),
    ('fr-gevrey-chambertin-premier-cru-clos-prieur', 'Clos Prieur', 'Gevrey-Chambertin premier cru Clos Prieur'),
    ('fr-gevrey-chambertin-premier-cru-clos-saint-jacques', 'Clos Saint-Jacques', 'Gevrey-Chambertin premier cru Clos Saint-Jacques'),
    ('fr-gevrey-chambertin-premier-cru-clos-des-varoilles', 'Clos des Varoilles', 'Gevrey-Chambertin premier cru Clos des Varoilles'),
    ('fr-gevrey-chambertin-premier-cru-clos-du-chapitre', 'Clos du Chapitre', 'Gevrey-Chambertin premier cru Clos du Chapitre'),
    ('fr-gevrey-chambertin-premier-cru-combe-au-moine', 'Combe au Moine', 'Gevrey-Chambertin premier cru Combe au Moine'),
    ('fr-gevrey-chambertin-premier-cru-craipillot', 'Craipillot', 'Gevrey-Chambertin premier cru Craipillot'),
    ('fr-gevrey-chambertin-premier-cru-en-ergot', 'En Ergot', 'Gevrey-Chambertin premier cru En Ergot'),
    ('fr-gevrey-chambertin-premier-cru-estournelles-saint-jacques', 'Estournelles-Saint-Jacques', 'Gevrey-Chambertin premier cru Estournelles-Saint-Jacques'),
    ('fr-gevrey-chambertin-premier-cru-fonteny', 'Fonteny', 'Gevrey-Chambertin premier cru Fonteny'),
    ('fr-gevrey-chambertin-premier-cru-issarts', 'Issarts', 'Gevrey-Chambertin premier cru Issarts'),
    ('fr-gevrey-chambertin-premier-cru-la-bossiere', 'La Bossière', 'Gevrey-Chambertin premier cru La Bossière'),
    ('fr-gevrey-chambertin-premier-cru-la-perriere', 'La Perrière', 'Gevrey-Chambertin premier cru La Perrière'),
    ('fr-gevrey-chambertin-premier-cru-la-romanee', 'La Romanée', 'Gevrey-Chambertin premier cru La Romanée'),
    ('fr-gevrey-chambertin-premier-cru-lavaut-saint-jacques', 'Lavaut Saint-Jacques', 'Gevrey-Chambertin premier cru Lavaut Saint-Jacques'),
    ('fr-gevrey-chambertin-premier-cru-les-cazetiers', 'Les Cazetiers', 'Gevrey-Chambertin premier cru Les Cazetiers'),
    ('fr-gevrey-chambertin-premier-cru-les-corbeaux', 'Les Corbeaux', 'Gevrey-Chambertin premier cru Les Corbeaux'),
    ('fr-gevrey-chambertin-premier-cru-les-goulots', 'Les Goulots', 'Gevrey-Chambertin premier cru Les Goulots'),
    ('fr-gevrey-chambertin-premier-cru-petite-chapelle', 'Petite Chapelle', 'Gevrey-Chambertin premier cru Petite Chapelle'),
    ('fr-gevrey-chambertin-premier-cru-petits-cazetiers', 'Petits Cazetiers', 'Gevrey-Chambertin premier cru Petits Cazetiers'),
    ('fr-gevrey-chambertin-premier-cru-poissenot', 'Poissenot', 'Gevrey-Chambertin premier cru Poissenot'),
]

SKIP_BARE = {'fr-gevrey-chambertin-premier-cru-la-romanee'}

EXTRA_ALIASES = {
    'fr-gevrey-chambertin-premier-cru-aux-combottes': ['Combottes', 'Gevrey-Chambertin Combottes', 'Gevrey-Chambertin 1er Cru Combottes'],
    'fr-gevrey-chambertin-premier-cru-clos-saint-jacques': ['Clos St-Jacques', 'Clos St Jacques', 'Gevrey-Chambertin Clos St-Jacques'],
    'fr-gevrey-chambertin-premier-cru-estournelles-saint-jacques': ['Estournelles Saint-Jacques', 'Gevrey-Chambertin 1er Cru Estournelles Saint-Jacques'],
    'fr-gevrey-chambertin-premier-cru-lavaut-saint-jacques': ['Lavaux Saint-Jacques', 'Lavaux-Saint-Jacques', 'Gevrey-Chambertin Lavaux Saint-Jacques', 'Gevrey-Chambertin 1er Cru Lavaux Saint-Jacques'],
    'fr-gevrey-chambertin-premier-cru-les-cazetiers': ['Cazetiers', 'Gevrey-Chambertin Cazetiers', 'Gevrey-Chambertin 1er Cru Cazetiers'],
    'fr-gevrey-chambertin-premier-cru-les-corbeaux': ['Corbeaux', 'Gevrey-Chambertin Corbeaux'],
    'fr-gevrey-chambertin-premier-cru-les-goulots': ['Goulots', 'Gevrey-Chambertin Goulots'],
}


def apply_climat(rid, climat, local_name):
    p = f'data/regions/{rid}.json'
    d = load(p)
    d['classification']['year_created'] = {
        'value': None,
        'note': (
            'AOC Gevrey-Chambertin initially recognised 11 September 1936 (cahier I; cahier X refers to 1937); '
            'premier cru climat list recognised 1943 (cahier X); general parcel area approved 15 September 1983 '
            'and premier cru parcel area approved 17–18 February 1987 (cahier IV.2); homologated cahier des '
            'charges Décret n° 2011-1381 of 25 October 2011 (JORF 28 October 2011). Individual climat decree date '
            'is not stated separately in the checked documents.'
        ),
    }
    d['grapes']['note'] = (
        'Still red only (cahier III). Pinot Noir N principal; Chardonnay B, Pinot Blanc B and Pinot Gris G '
        'permitted only as interplanted accessory varieties (mélange de plants), max 15% total per parcel (cahier V).'
    )
    d['grapes']['sources'] = [CDC_GEV]
    d['history'] = {
        'text': (
            f'{local_name} is one of 26 classified premier cru climats (dénomination géographique complémentaire) '
            'within AOC Gevrey-Chambertin (Côte de Nuits, Côte-d’Or, Burgundy). AOC Gevrey-Chambertin was '
            'initially recognised by decree of 11 September 1936 (cahier I; following 1929–1930 court rulings), '
            'the premier cru climat list was recognised in 1943, the delimited premier cru parcel area was '
            'approved by INAO on 17–18 February 1987 (general area 15 September 1983), and the current cahier des '
            'charges was homologated by Décret n° 2011-1381 of 25 October 2011 (JORF 28 October 2011). Still red '
            'wine only is permitted at both village and premier cru level.'
        ),
        'key_dates': [
            {'year': 1936, 'event': 'AOC Gevrey-Chambertin initially recognised (decree of 11 September 1936, cahier I)'},
            {'year': 1943, 'event': 'Premier cru climat list recognised (cahier X)'},
            {'year': 1987, 'event': 'Delimited premier cru parcel area approved by INAO (17–18 February 1987)'},
            {'year': 2011, 'event': 'Homologated cahier des charges approved (Décret n° 2011-1381 of 25 October 2011, JORF 28 October 2011)'},
        ],
        'sources': [CDC_GEV, INAO_GEV],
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
            f'Gevrey-Chambertin 1er Cru {climat}',
            f'Gevrey-Chambertin Premier Cru {climat}',
            f'Gevrey-Chambertin {climat}',
        ]
        if rid not in SKIP_BARE:
            cands.append(climat)
        cands += EXTRA_ALIASES.get(rid, [])
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in cands) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, climat, local_name in CLIMATS:
        apply_climat(rid, climat, local_name)
    search_names()
    print(len(CLIMATS), 'regions')
