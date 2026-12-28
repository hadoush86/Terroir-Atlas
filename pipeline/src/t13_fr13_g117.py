"""Tier 13, France DGC Pack 16 (Chambolle-Musigny), group 117 (28 Dec 2026): 24 named premier cru climats (2,546 curated total).

Parent: fr-chambolle-musigny. Generic entry fr-chambolle-musigny-premier-cru is flagged non-guide (level entry, not a climat) and excluded.
Run after t13_fr12_g116.py, before build_curated.py. Safe to run again: every value is set, not appended.
All INAO / eAmbrosia / Légifrance records cited here were read on 28 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

ACC = "2026-12-28"
S = lambda u, t, p, tier="official": {"url": u, "title": t, "publisher": p, "accessed": ACC, "tier": tier}

CDC_CMU = S(
    "https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/6884",
    "Cahier des charges de l’AOC Chambolle-Musigny (homologué par décret n° 2011-1545 du 14 novembre 2011, JORF 17 novembre 2011)",
    "INAO / Ministère de l’agriculture, via European Commission eAmbrosia",
)
JORF_CMU = S(
    "https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000024805047",
    "Décret n° 2011-1545 du 14 novembre 2011 relatif à l’AOC Chambolle-Musigny",
    "Légifrance, République française",
)
INAO_CMU = S(
    "https://www.inao.gouv.fr/produit/chambolle-musigny-7683",
    "Chambolle-Musigny (in French)",
    "INAO",
)

CLIMATS = [
    ('fr-chambolle-musigny-premier-cru-aux-beaux-bruns', 'Aux Beaux Bruns', 'Chambolle-Musigny premier cru Aux Beaux Bruns'),
    ('fr-chambolle-musigny-premier-cru-aux-combottes', 'Aux Combottes', 'Chambolle-Musigny premier cru Aux Combottes'),
    ('fr-chambolle-musigny-premier-cru-aux-echanges', 'Aux Echanges', 'Chambolle-Musigny premier cru Aux Echanges'),
    ('fr-chambolle-musigny-premier-cru-derriere-la-grange', 'Derrière la Grange', 'Chambolle-Musigny premier cru Derrière la Grange'),
    ('fr-chambolle-musigny-premier-cru-la-combe-d-orveau', "La Combe d'Orveau", "Chambolle-Musigny premier cru La Combe d'Orveau"),
    ('fr-chambolle-musigny-premier-cru-les-amoureuses', 'Les Amoureuses', 'Chambolle-Musigny premier cru Les Amoureuses'),
    ('fr-chambolle-musigny-premier-cru-les-baudes', 'Les Baudes', 'Chambolle-Musigny premier cru Les Baudes'),
    ('fr-chambolle-musigny-premier-cru-les-borniques', 'Les Borniques', 'Chambolle-Musigny premier cru Les Borniques'),
    ('fr-chambolle-musigny-premier-cru-les-carrieres', 'Les Carrières', 'Chambolle-Musigny premier cru Les Carrières'),
    ('fr-chambolle-musigny-premier-cru-les-chabiots', 'Les Chabiots', 'Chambolle-Musigny premier cru Les Chabiots'),
    ('fr-chambolle-musigny-premier-cru-les-charmes', 'Les Charmes', 'Chambolle-Musigny premier cru Les Charmes'),
    ('fr-chambolle-musigny-premier-cru-les-chatelots', 'Les Chatelots', 'Chambolle-Musigny premier cru Les Chatelots'),
    ('fr-chambolle-musigny-premier-cru-les-combottes', 'Les Combottes', 'Chambolle-Musigny premier cru Les Combottes'),
    ('fr-chambolle-musigny-premier-cru-les-cras', 'Les Cras', 'Chambolle-Musigny premier cru Les Cras'),
    ('fr-chambolle-musigny-premier-cru-les-feusselottes-ou-les-feusselotes', 'Les Feusselottes ou Les Feusselotes', 'Chambolle-Musigny premier cru Les Feusselottes ou Les Feusselotes'),
    ('fr-chambolle-musigny-premier-cru-les-fuees', 'Les Fuées', 'Chambolle-Musigny premier cru Les Fuées'),
    ('fr-chambolle-musigny-premier-cru-les-groseilles', 'Les Groseilles', 'Chambolle-Musigny premier cru Les Groseilles'),
    ('fr-chambolle-musigny-premier-cru-les-gruenchers', 'Les Gruenchers', 'Chambolle-Musigny premier cru Les Gruenchers'),
    ('fr-chambolle-musigny-premier-cru-les-hauts-doix', 'Les Hauts Doix', 'Chambolle-Musigny premier cru Les Hauts Doix'),
    ('fr-chambolle-musigny-premier-cru-les-lavrottes', 'Les Lavrottes', 'Chambolle-Musigny premier cru Les Lavrottes'),
    ('fr-chambolle-musigny-premier-cru-les-noirots', 'Les Noirots', 'Chambolle-Musigny premier cru Les Noirots'),
    ('fr-chambolle-musigny-premier-cru-les-plantes', 'Les Plantes', 'Chambolle-Musigny premier cru Les Plantes'),
    ('fr-chambolle-musigny-premier-cru-les-sentiers', 'Les Sentiers', 'Chambolle-Musigny premier cru Les Sentiers'),
    ('fr-chambolle-musigny-premier-cru-les-veroilles', 'Les Véroilles', 'Chambolle-Musigny premier cru Les Véroilles'),
]

SKIP_BARE = {'fr-chambolle-musigny-premier-cru-aux-combottes'}

EXTRA_ALIASES = {
    'fr-chambolle-musigny-premier-cru-aux-echanges': ['Aux Échanges', 'Chambolle-Musigny 1er Cru Aux Échanges'],
    'fr-chambolle-musigny-premier-cru-la-combe-d-orveau': ['La Combe d’Orveau', "Combe d'Orveau", 'Chambolle-Musigny Combe d’Orveau'],
    'fr-chambolle-musigny-premier-cru-les-amoureuses': ['Amoureuses', 'Chambolle-Musigny Amoureuses', 'Chambolle-Musigny 1er Cru Amoureuses'],
    'fr-chambolle-musigny-premier-cru-les-chatelots': ['Les Châtelots', 'Chambolle-Musigny 1er Cru Les Châtelots'],
    'fr-chambolle-musigny-premier-cru-les-feusselottes-ou-les-feusselotes': [
        'Les Feusselottes', 'Les Feusselotes',
        'Chambolle-Musigny Les Feusselottes', 'Chambolle-Musigny 1er Cru Les Feusselottes',
        'Chambolle-Musigny premier cru Les Feusselottes', 'Chambolle-Musigny Les Feusselotes',
        'Chambolle-Musigny 1er Cru Les Feusselotes',
    ],
    'fr-chambolle-musigny-premier-cru-les-hauts-doix': ['Les Hauts-Doix', 'Chambolle-Musigny 1er Cru Les Hauts-Doix'],
}


def apply_climat(rid, climat, local_name):
    p = f'data/regions/{rid}.json'
    d = load(p)
    d['classification']['year_created'] = {
        'value': None,
        'note': (
            'AOC Chambolle-Musigny recognised 11 September 1936; premier cru climat list established 1943 (cahier X); '
            'premier cru parcel area approved 1–2 June 1988 and general parcel area approved 4–5 November 1997 '
            '(cahier IV.2); homologated cahier des charges Décret n° 2011-1545 of 14 November 2011 (JORF 17 November '
            '2011). Individual climat decree date is not stated separately in the checked documents.'
        ),
    }
    d['grapes']['note'] = (
        'Still red only (cahier III). Pinot Noir N principal; Chardonnay B, Pinot Blanc B and Pinot Gris G '
        'permitted only as interplanted accessory varieties (mélange de plants), max 15% total per parcel (cahier V).'
    )
    d['grapes']['sources'] = [CDC_CMU]
    d['history'] = {
        'text': (
            f'{local_name} is one of 24 classified premier cru climats (dénomination géographique complémentaire) '
            'within AOC Chambolle-Musigny (Côte de Nuits, Côte-d’Or, Burgundy). AOC Chambolle-Musigny was initially '
            'recognised by decree of 11 September 1936 (following 1929–1930 court rulings), the premier cru climat '
            'list was established in 1943, the delimited premier cru parcel area was approved by INAO on 1–2 June '
            '1988 (general area 4–5 November 1997), and the current cahier des charges was homologated by Décret '
            'n° 2011-1545 of 14 November 2011 (JORF 17 November 2011). Still red wine only is permitted at both '
            'village and premier cru level.'
        ),
        'key_dates': [
            {'year': 1936, 'event': 'AOC Chambolle-Musigny initially recognised (decree of 11 September 1936)'},
            {'year': 1943, 'event': 'Premier cru climat list established (cahier X)'},
            {'year': 1988, 'event': 'Delimited premier cru parcel area approved by INAO (1–2 June 1988)'},
            {'year': 2011, 'event': 'Homologated cahier des charges approved (Décret n° 2011-1545 of 14 November 2011, JORF 17 November 2011)'},
        ],
        'sources': [CDC_CMU, JORF_CMU, INAO_CMU],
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
            f'Chambolle-Musigny 1er Cru {climat}',
            f'Chambolle-Musigny Premier Cru {climat}',
            f'Chambolle-Musigny {climat}',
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
