"""Tier 13, France DGC Pack 11 (Saint-Aubin), group 112 (28 Dec 2026): 30 named premier cru climats (2,411 curated total).

Parent: fr-saint-aubin. Non-climat entries fr-saint-aubin-premier-cru (generic level/mention) and
fr-saint-aubin-ou-saint-aubin-cote-de-beaune (DGC Côte de Beaune) are flagged non-guides and excluded.
Run after t13_fr7_g111.py, before build_curated.py. Safe to run again: every value is set, not appended.
All INAO / BOAgri / Légifrance records cited here were read on 28 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

ACC = "2026-12-28"
S = lambda u, t, p, tier="official": {"url": u, "title": t, "publisher": p, "accessed": ACC, "tier": tier}

CDC_SA = S(
    "https://info.agriculture.gouv.fr/boagri/document_administratif-ebbf3fef-7ba9-449c-bbeb-75e54f694efb/telechargement",
    "Cahier des charges de l’AOC Saint-Aubin (homologué par décret n° 2011-1764 du 2 décembre 2011, modifié par décret n° 2013-1111 du 2 décembre 2013, JORF 5 décembre 2013, BO MAAF n° 49 du 6 décembre 2013)",
    "Ministère de l’agriculture, Bulletin officiel (INAO cahier des charges)",
)
JORF_SA = S(
    "https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000024924115",
    "Décret n° 2011-1764 du 2 décembre 2011 relatif à l’AOC Saint-Aubin (NOR AGRT1122633D, modifié par décret n° 2013-1111 du 2 décembre 2013)",
    "Légifrance, République française",
)
INAO_SA = S(
    "https://www.inao.gouv.fr/produit/saint-aubin-rouge-ou-saint-aubin-cote-de-beaune-9988",
    "Saint-Aubin rouge ou Saint-Aubin Côte de Beaune (in French)",
    "INAO",
)

CLIMATS = [
    ('fr-saint-aubin-premier-cru-bas-de-vermarain-a-l-est', "Bas de Vermarain à l'Est", "Saint-Aubin premier cru Bas de Vermarain à l'Est"),
    ('fr-saint-aubin-premier-cru-derriere-chez-edouard', 'Derrière Chez Edouard', 'Saint-Aubin premier cru Derrière Chez Edouard'),
    ('fr-saint-aubin-premier-cru-derriere-la-tour', 'Derrière la Tour', 'Saint-Aubin premier cru Derrière la Tour'),
    ('fr-saint-aubin-premier-cru-echaille', 'Echaille', 'Saint-Aubin premier cru Echaille'),
    ('fr-saint-aubin-premier-cru-en-creot', 'En Créot', 'Saint-Aubin premier cru En Créot'),
    ('fr-saint-aubin-premier-cru-en-la-ranche', 'En la Ranché', 'Saint-Aubin premier cru En la Ranché'),
    ('fr-saint-aubin-premier-cru-en-montceau', 'En Montceau', 'Saint-Aubin premier cru En Montceau'),
    ('fr-saint-aubin-premier-cru-en-remilly', 'En Remilly', 'Saint-Aubin premier cru En Remilly'),
    ('fr-saint-aubin-premier-cru-en-vollon-a-l-est', "En Vollon à l'Est", "Saint-Aubin premier cru En Vollon à l'Est"),
    ('fr-saint-aubin-premier-cru-es-champs', 'Es Champs', 'Saint-Aubin premier cru Es Champs'),
    ('fr-saint-aubin-premier-cru-la-chateniere', 'La Chatenière', 'Saint-Aubin premier cru La Chatenière'),
    ('fr-saint-aubin-premier-cru-le-bas-de-gamay-a-l-est', "Le Bas de Gamay à l'Est", "Saint-Aubin premier cru Le Bas de Gamay à l'Est"),
    ('fr-saint-aubin-premier-cru-le-charmois', 'Le Charmois', 'Saint-Aubin premier cru Le Charmois'),
    ('fr-saint-aubin-premier-cru-le-puits', 'Le Puits', 'Saint-Aubin premier cru Le Puits'),
    ('fr-saint-aubin-premier-cru-les-castets', 'Les Castets', 'Saint-Aubin premier cru Les Castets'),
    ('fr-saint-aubin-premier-cru-les-champlots', 'Les Champlots', 'Saint-Aubin premier cru Les Champlots'),
    ('fr-saint-aubin-premier-cru-les-combes', 'Les Combes', 'Saint-Aubin premier cru Les Combes'),
    ('fr-saint-aubin-premier-cru-les-combes-au-sud', 'Les Combes au Sud', 'Saint-Aubin premier cru Les Combes au Sud'),
    ('fr-saint-aubin-premier-cru-les-cortons', 'Les Cortons', 'Saint-Aubin premier cru Les Cortons'),
    ('fr-saint-aubin-premier-cru-les-frionnes', 'Les Frionnes', 'Saint-Aubin premier cru Les Frionnes'),
    ('fr-saint-aubin-premier-cru-les-murgers-des-dents-de-chien', 'Les Murgers des dents de chien', 'Saint-Aubin premier cru Les Murgers des dents de chien'),
    ('fr-saint-aubin-premier-cru-les-perrieres', 'Les Perrières', 'Saint-Aubin premier cru Les Perrières'),
    ('fr-saint-aubin-premier-cru-les-travers-de-marinot', 'Les Travers de Marinot', 'Saint-Aubin premier cru Les Travers de Marinot'),
    ('fr-saint-aubin-premier-cru-marinot', 'Marinot', 'Saint-Aubin premier cru Marinot'),
    ('fr-saint-aubin-premier-cru-pitangeret', 'Pitangeret', 'Saint-Aubin premier cru Pitangeret'),
    ('fr-saint-aubin-premier-cru-sous-roche-dumay', 'Sous Roche Dumay', 'Saint-Aubin premier cru Sous Roche Dumay'),
    ('fr-saint-aubin-premier-cru-sur-gamay', 'Sur Gamay', 'Saint-Aubin premier cru Sur Gamay'),
    ('fr-saint-aubin-premier-cru-sur-le-sentier-du-clou', 'Sur le sentier du Clou', 'Saint-Aubin premier cru Sur le sentier du Clou'),
    ('fr-saint-aubin-premier-cru-vignes-moingeon', 'Vignes Moingeon', 'Saint-Aubin premier cru Vignes Moingeon'),
    ('fr-saint-aubin-premier-cru-village', 'Village', 'Saint-Aubin premier cru Village'),
]

EXTRA_ALIASES = {
    'fr-saint-aubin-premier-cru-bas-de-vermarain-a-l-est': ['Bas de Vermarain à l’Est', 'Saint-Aubin premier cru Bas de Vermarain à l’Est'],
    'fr-saint-aubin-premier-cru-derriere-chez-edouard': ['Derrière Chez Édouard', 'Saint-Aubin premier cru Derrière Chez Édouard'],
    'fr-saint-aubin-premier-cru-echaille': ['Échaille', 'Saint-Aubin premier cru Échaille'],
    'fr-saint-aubin-premier-cru-en-la-ranche': ['En la Ranche', 'Saint-Aubin premier cru En la Ranche', 'Saint-Aubin 1er Cru En la Ranche'],
    'fr-saint-aubin-premier-cru-en-vollon-a-l-est': ['En Vollon à l’Est', 'Saint-Aubin premier cru En Vollon à l’Est'],
    'fr-saint-aubin-premier-cru-es-champs': ['Saint-Aubin premier cru Les Champs', 'Saint-Aubin 1er Cru Les Champs', 'Saint-Aubin Les Champs'],
    'fr-saint-aubin-premier-cru-la-chateniere': ['La Châtenière', 'Saint-Aubin premier cru La Châtenière'],
    'fr-saint-aubin-premier-cru-le-bas-de-gamay-a-l-est': ['Le Bas de Gamay à l’Est', 'Saint-Aubin premier cru Le Bas de Gamay à l’Est'],
    'fr-saint-aubin-premier-cru-les-murgers-des-dents-de-chien': ['Les Murgers des Dents de Chien', 'Murgers des Dents de Chien', 'Saint-Aubin 1er Cru Murgers des Dents de Chien'],
    'fr-saint-aubin-premier-cru-sur-le-sentier-du-clou': ['Sur le Sentier du Clou', 'Saint-Aubin premier cru Sur le Sentier du Clou'],
}


def apply_climat(rid, climat, local_name):
    p = f'data/regions/{rid}.json'
    d = load(p)
    d['classification']['year_created'] = {
        'value': None,
        'note': (
            'AOC Saint-Aubin recognised 31 July 1937; premier cru climat list established 1943 (cahier X); '
            'premier cru parcel area approved by INAO national committee 9–10 February 1977 (cahier IV.2b); '
            'homologated cahier des charges Décret n° 2011-1764 of 2 December 2011, modified by Décret n° 2013-1111 '
            'of 2 December 2013 (JORF 5 December 2013; BO MAAF n° 49 of 6 December 2013). Individual climat decree '
            'date is not stated separately in the checked documents.'
        ),
    }
    d['history'] = {
        'text': (
            f'{local_name} is one of 30 classified premier cru climats (dénomination géographique complémentaire) '
            'within AOC Saint-Aubin (Côte de Beaune, Côte-d’Or, Burgundy). AOC Saint-Aubin was initially recognised '
            'by decree of 31 July 1937, the premier cru climat list was established in 1943, the delimited general '
            'and premier cru parcel areas were approved by INAO on 9–10 February 1977, and the current cahier des '
            'charges was homologated by Décret n° 2011-1764 of 2 December 2011 (modified by Décret n° 2013-1111 of '
            '2 December 2013). Still white and red wines are permitted at premier cru level.'
        ),
        'key_dates': [
            {'year': 1937, 'event': 'AOC Saint-Aubin initially recognised (decree of 31 July 1937)'},
            {'year': 1943, 'event': 'Premier cru climat list established (cahier X)'},
            {'year': 1977, 'event': 'Delimited general and premier cru parcel areas approved by INAO (9–10 February 1977)'},
            {'year': 2013, 'event': 'Homologated cahier des charges in force (Décret n° 2011-1764, modified by Décret n° 2013-1111 of 2 December 2013)'},
        ],
        'sources': [CDC_SA, JORF_SA, INAO_SA],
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
            f'Saint-Aubin 1er Cru {climat}',
            f'Saint-Aubin Premier Cru {climat}',
            f'Saint-Aubin {climat}',
        ]
        # Avoid bare "Village" collision with generic queries
        if rid != 'fr-saint-aubin-premier-cru-village':
            cands.append(climat)
        cands += EXTRA_ALIASES.get(rid, [])
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in cands) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, climat, local_name in CLIMATS:
        apply_climat(rid, climat, local_name)
    search_names()
    print(len(CLIMATS), 'regions')
