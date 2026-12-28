"""Tier 13, France DGC Pack 12 (Volnay), group 113 (28 Dec 2026): 29 named premier cru climats (2,440 curated total).

Parent: fr-volnay. Generic entry fr-volnay-premier-cru is flagged non-guide (level entry, not a climat) and excluded.
Run after t13_fr8_g112.py, before build_curated.py. Safe to run again: every value is set, not appended.
All INAO / BOAgri records cited here were read on 28 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

ACC = "2026-12-28"
S = lambda u, t, p, tier="official": {"url": u, "title": t, "publisher": p, "accessed": ACC, "tier": tier}

CDC_VOL = S(
    "https://info.agriculture.gouv.fr/boagri/document_administratif-3c0ee7f6-d1d2-4a6f-b5ef-592027ddaf01/telechargement",
    "Cahier des charges de l’AOC Volnay (homologué par arrêté du 20 février 2026, JORF 25 février 2026, BO AGRI 5 mars 2026)",
    "Ministère de l’agriculture, Bulletin officiel (INAO cahier des charges)",
)
INAO_VOL = S(
    "https://www.inao.gouv.fr/produit/volnay-24736",
    "Volnay (in French)",
    "INAO",
)

CLIMATS = [
    ('fr-volnay-premier-cru-carelle-sous-la-chapelle', 'Carelle sous la Chapelle', 'Volnay premier cru Carelle sous la Chapelle'),
    ('fr-volnay-premier-cru-champans', 'Champans', 'Volnay premier cru Champans'),
    ('fr-volnay-premier-cru-clos-de-l-audignac', "Clos de l'Audignac", "Volnay premier cru Clos de l'Audignac"),
    ('fr-volnay-premier-cru-clos-de-la-barre', 'Clos de la Barre', 'Volnay premier cru Clos de la Barre'),
    ('fr-volnay-premier-cru-clos-de-la-bousse-d-or', "Clos de la Bousse-d'Or", "Volnay premier cru Clos de la Bousse-d'Or"),
    ('fr-volnay-premier-cru-clos-de-la-cave-des-ducs', 'Clos de la Cave des Ducs', 'Volnay premier cru Clos de la Cave des Ducs'),
    ('fr-volnay-premier-cru-clos-de-la-chapelle', 'Clos de la Chapelle', 'Volnay premier cru Clos de la Chapelle'),
    ('fr-volnay-premier-cru-clos-de-la-rougeotte', 'Clos de la Rougeotte', 'Volnay premier cru Clos de la Rougeotte'),
    ('fr-volnay-premier-cru-clos-des-60-ouvrees', 'Clos des 60 ouvrées', 'Volnay premier cru Clos des 60 ouvrées'),
    ('fr-volnay-premier-cru-clos-des-chenes', 'Clos des Chênes', 'Volnay premier cru Clos des Chênes'),
    ('fr-volnay-premier-cru-clos-des-ducs', 'Clos des Ducs', 'Volnay premier cru Clos des Ducs'),
    ('fr-volnay-premier-cru-clos-du-chateau-des-ducs', 'Clos du Château des Ducs', 'Volnay premier cru Clos du Château des Ducs'),
    ('fr-volnay-premier-cru-clos-du-verseuil', 'Clos du Verseuil', 'Volnay premier cru Clos du Verseuil'),
    ('fr-volnay-premier-cru-en-chevret', 'En Chevret', 'Volnay premier cru En Chevret'),
    ('fr-volnay-premier-cru-fremiets', 'Frémiets', 'Volnay premier cru Frémiets'),
    ('fr-volnay-premier-cru-fremiets-clos-de-la-rougeotte', 'Frémiets - Clos de la Rougeotte', 'Volnay premier cru Frémiets - Clos de la Rougeotte'),
    ('fr-volnay-premier-cru-la-gigotte', 'La Gigotte', 'Volnay premier cru La Gigotte'),
    ('fr-volnay-premier-cru-lassolle', 'Lassolle', 'Volnay premier cru Lassolle'),
    ('fr-volnay-premier-cru-le-ronceret', 'Le Ronceret', 'Volnay premier cru Le Ronceret'),
    ('fr-volnay-premier-cru-le-village', 'Le Village', 'Volnay premier cru Le Village'),
    ('fr-volnay-premier-cru-les-angles', 'Les Angles', 'Volnay premier cru Les Angles'),
    ('fr-volnay-premier-cru-les-brouillards', 'Les Brouillards', 'Volnay premier cru Les Brouillards'),
    ('fr-volnay-premier-cru-les-caillerets', 'Les Caillerets', 'Volnay premier cru Les Caillerets'),
    ('fr-volnay-premier-cru-les-lurets', 'Les Lurets', 'Volnay premier cru Les Lurets'),
    ('fr-volnay-premier-cru-les-mitans', 'Les Mitans', 'Volnay premier cru Les Mitans'),
    ('fr-volnay-premier-cru-pitures-dessus', 'Pitures Dessus', 'Volnay premier cru Pitures Dessus'),
    ('fr-volnay-premier-cru-robardelle', 'Robardelle', 'Volnay premier cru Robardelle'),
    ('fr-volnay-premier-cru-santenots', 'Santenots', 'Volnay premier cru Santenots'),
    ('fr-volnay-premier-cru-taille-pieds', 'Taille Pieds', 'Volnay premier cru Taille Pieds'),
]

EXTRA_ALIASES = {
    'fr-volnay-premier-cru-clos-de-l-audignac': ['Clos de l’Audignac', 'Volnay premier cru Clos de l’Audignac'],
    'fr-volnay-premier-cru-clos-de-la-bousse-d-or': ["Clos de la Bousse d'Or", 'Clos de la Bousse-d’Or', 'Clos de la Bousse d’Or', 'Bousse d’Or'],
    'fr-volnay-premier-cru-clos-des-60-ouvrees': ['Clos des 60 Ouvrées', 'Volnay premier cru Clos des 60 Ouvrées', 'Clos des Soixante Ouvrées', 'Volnay 1er Cru Clos des Soixante Ouvrées'],
    'fr-volnay-premier-cru-fremiets-clos-de-la-rougeotte': ['Frémiets Clos de la Rougeotte', 'Volnay premier cru Frémiets Clos de la Rougeotte'],
    'fr-volnay-premier-cru-les-caillerets': ['Caillerets', 'Volnay Caillerets', 'Volnay 1er Cru Caillerets'],
    'fr-volnay-premier-cru-santenots': ['Volnay-Santenots', 'Volnay 1er Cru Santenots'],
    'fr-volnay-premier-cru-taille-pieds': ['Taillepieds', 'Volnay Taillepieds', 'Volnay 1er Cru Taillepieds', 'Volnay Premier Cru Taillepieds'],
}


def apply_climat(rid, climat, local_name):
    p = f'data/regions/{rid}.json'
    d = load(p)
    d['classification']['year_created'] = {
        'value': None,
        'note': (
            'AOC Volnay recognised 9 September 1937; premier cru climat list established 1943 (cahier X); '
            'premier cru parcel area approved by INAO 20 September 1984 and 9–10 November 2005 (general area '
            '16 September 1982, cahier IV.2); homologated cahier des charges arrêté du 20 février 2026 (JORF '
            '25 février 2026; BO AGRI 5 mars 2026). Individual climat decree date is not stated separately in '
            'the checked documents.'
        ),
    }
    d['grapes']['note'] = (
        'Still red only (cahier III). Pinot Noir N principal; Chardonnay B, Pinot Blanc B and Pinot Gris G '
        'permitted only as interplanted accessory varieties (mélange de plants), max 15% total per parcel (cahier V).'
    )
    d['grapes']['sources'] = [CDC_VOL]
    d['history'] = {
        'text': (
            f'{local_name} is one of 29 classified premier cru climats (dénomination géographique complémentaire) '
            'within AOC Volnay (Côte de Beaune, Côte-d’Or, Burgundy). AOC Volnay was initially recognised by decree '
            'of 9 September 1937, the premier cru climat list was established in 1943, the delimited premier cru '
            'parcel area was approved by INAO on 20 September 1984 and 9–10 November 2005, and the current cahier '
            'des charges was homologated by arrêté of 20 February 2026 (BO AGRI 5 March 2026). Still red wine only '
            'is permitted at both village and premier cru level.'
        ),
        'key_dates': [
            {'year': 1937, 'event': 'AOC Volnay initially recognised (decree of 9 September 1937)'},
            {'year': 1943, 'event': 'Premier cru climat list established (cahier X)'},
            {'year': 2005, 'event': 'Premier cru parcel area approvals completed (20 September 1984 and 9–10 November 2005)'},
            {'year': 2026, 'event': 'Homologated cahier des charges approved (arrêté of 20 February 2026, BO AGRI 5 March 2026)'},
        ],
        'sources': [CDC_VOL, INAO_VOL],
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
            f'Volnay 1er Cru {climat}',
            f'Volnay Premier Cru {climat}',
            f'Volnay {climat}',
            climat,
        ] + EXTRA_ALIASES.get(rid, [])
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in cands) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, climat, local_name in CLIMATS:
        apply_climat(rid, climat, local_name)
    search_names()
    print(len(CLIMATS), 'regions')
