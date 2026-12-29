"""Tier 13, France DGC Pack 26 (Vin de Savoie), group 127 (28 Dec 2026): 16 named communal DGCs (2,744 curated total).

Parent: fr-vin-de-savoie. All 16 repo DGC children are named communal crus (dénominations géographiques
complémentaires); no generic or excluded entries.
Run after t13_fr22_g126.py, before build_curated.py. Safe to run again: every value is set, not appended.
All INAO / BO Agri records cited here were read on 28 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

ACC = "2026-12-28"
S = lambda u, t, p, tier="official": {"url": u, "title": t, "publisher": p, "accessed": ACC, "tier": tier}

CDC_SAV = S(
    "https://info.agriculture.gouv.fr/boagri/document_administratif-1713c806-226b-49c7-b55f-d02eee72b717/telechargement",
    "Cahier des charges de l’AOC Vin de Savoie ou Savoie (homologué par arrêté du 14 juin 2023, JORF 22 juin 2023, BO Agri 6 juillet 2023)",
    "Ministère de l’Agriculture / INAO, Bulletin officiel (BO Agri)",
)

# (region_id, dgc_name, name_local, group_key, communes_str)
# group_key: 'jacquere_isere', 'jacquere', 'chasselas', 'roussanne', 'ayze', 'mondeuse', 'white_red'
DGCS = [
    ('fr-vin-de-savoie-abymes-ou-les-abymes', 'Abymes ou Les Abymes', 'Vin de Savoie Abymes ou Les Abymes', 'jacquere_isere', 'Apremont (part), Myans, Porte-de-Savoie (Les Marches part) in Savoie, and Chapareillan in Isère'),
    ('fr-vin-de-savoie-apremont', 'Apremont', 'Vin de Savoie Apremont', 'jacquere', 'Apremont (part), Porte-de-Savoie (Les Marches part), and Saint-Baldoph (part) in Savoie'),
    ('fr-vin-de-savoie-arbin', 'Arbin', 'Vin de Savoie Arbin', 'mondeuse', 'Arbin, Cruet (part), and Montmélian (part) in Savoie'),
    ('fr-vin-de-savoie-ayze', 'Ayze', 'Vin de Savoie Ayze', 'ayze', 'Ayse, Bonneville, and Marignier in Haute-Savoie'),
    ('fr-vin-de-savoie-chautagne', 'Chautagne', 'Vin de Savoie Chautagne', 'white_red', 'Chindrieux, Motz, Ruffieux, and Serrières-en-Chautagne in Savoie'),
    ('fr-vin-de-savoie-chignin', 'Chignin', 'Vin de Savoie Chignin', 'white_red', 'Chignin in Savoie'),
    ('fr-vin-de-savoie-chignin-bergeron', 'Chignin-Bergeron', 'Vin de Savoie Chignin-Bergeron', 'roussanne', 'Chignin, Montmélian, and Porte-de-Savoie (Francin part) in Savoie'),
    ('fr-vin-de-savoie-crepy', 'Crépy', 'Vin de Savoie Crépy', 'chasselas', 'Ballaison, Douvaine, and Loisin in Haute-Savoie'),
    ('fr-vin-de-savoie-cruet', 'Cruet', 'Vin de Savoie Cruet', 'jacquere', 'Cruet in Savoie'),
    ('fr-vin-de-savoie-jongieux', 'Jongieux', 'Vin de Savoie Jongieux', 'white_red', 'Billième, Jongieux, Lucey, Saint-Jean-de-Chevelu, and Yenne in Savoie'),
    ('fr-vin-de-savoie-marignan', 'Marignan', 'Vin de Savoie Marignan', 'chasselas', 'Sciez in Haute-Savoie'),
    ('fr-vin-de-savoie-marin', 'Marin', 'Vin de Savoie Marin', 'chasselas', 'Marin and Publier in Haute-Savoie'),
    ('fr-vin-de-savoie-montmelian', 'Montmélian', 'Vin de Savoie Montmélian', 'jacquere', 'Montmélian and Porte-de-Savoie (Francin part) in Savoie'),
    ('fr-vin-de-savoie-ripaille', 'Ripaille', 'Vin de Savoie Ripaille', 'chasselas', 'Thonon-les-Bains in Haute-Savoie'),
    ('fr-vin-de-savoie-saint-jean-de-la-porte', 'Saint-Jean-de-la-Porte', 'Vin de Savoie Saint-Jean-de-la-Porte', 'mondeuse', 'Saint-Jean-de-la-Porte in Savoie'),
    ('fr-vin-de-savoie-saint-jeoire-prieure', 'Saint-Jeoire-Prieuré', 'Vin de Savoie Saint-Jeoire-Prieuré', 'jacquere', 'Saint-Jeoire-Prieuré in Savoie'),
]

# Collision: Montmélian -> grape synonym for Corbeau / Dolcetto
SKIP_BARE = {
    'fr-vin-de-savoie-montmelian',
}

EXTRA_ALIASES = {
    'fr-vin-de-savoie-abymes-ou-les-abymes': [
        'Abymes',
        'Les Abymes',
        'Vin de Savoie Abymes',
        'Vin de Savoie Les Abymes',
        'Savoie Abymes',
        'Savoie Les Abymes',
    ],
    'fr-vin-de-savoie-saint-jean-de-la-porte': [
        'St-Jean-de-la-Porte',
        'Vin de Savoie St-Jean-de-la-Porte',
        'Savoie St-Jean-de-la-Porte',
    ],
    'fr-vin-de-savoie-saint-jeoire-prieure': [
        'St-Jeoire-Prieuré',
        'Vin de Savoie St-Jeoire-Prieuré',
        'Savoie St-Jeoire-Prieuré',
    ],
}

GRAPE_NOTES = {
    'jacquere_isere': (
        'Still white only (arrêté of 14 June 2023, cahier III & V): Jacquère B principal (≥80% of holding); '
        'accessories Aligoté B, Altesse B, Chardonnay B, Mondeuse Blanche B, and Velteliner Rouge Précoce Rs '
        '(plus Marsanne B and Verdesse B in Isère ≤10%).'
    ),
    'jacquere': (
        'Still white only (arrêté of 14 June 2023, cahier III & V): Jacquère B principal (≥80% of holding); '
        'accessories Aligoté B, Altesse B, Chardonnay B, Mondeuse Blanche B, and Velteliner Rouge Précoce Rs.'
    ),
    'chasselas': (
        'Still white only (arrêté of 14 June 2023, cahier III & V): Chasselas B principal (≥80% of holding); '
        'accessories Aligoté B, Altesse B, Chardonnay B, Gringet B, Mondeuse Blanche B, Roussette d’Ayze B, '
        'and Velteliner Rouge Précoce Rs.'
    ),
    'roussanne': (
        'Still white only (arrêté of 14 June 2023, cahier III & V): Roussanne B exclusively (locally known as Bergeron).'
    ),
    'ayze': (
        'Still white and quality sparkling white (arrêté of 14 June 2023, cahier III & V): Gringet B principal '
        '(≥50%); accessories Altesse B and Roussette d’Ayze B (each ≤30%). Excluded from Crémant de Savoie.'
    ),
    'mondeuse': (
        'Still red only (arrêté of 14 June 2023, cahier III & V): Mondeuse N exclusively.'
    ),
    'white_red': (
        'Still white and red (arrêté of 14 June 2023, cahier III & V). White: Jacquère B principal (≥80% of '
        'holding) with Savoie white accessories. Red: Gamay N, Mondeuse N, and Pinot Noir N principals (≥90% '
        'together); accessories Cabernet Franc N, Cabernet Sauvignon N, and Persan N.'
    ),
}

COLOUR_SUMMARIES = {
    'jacquere_isere': 'Still white wine only under cahier III (Jacquère principal ≥80%).',
    'jacquere': 'Still white wine only under cahier III (Jacquère principal ≥80%).',
    'chasselas': 'Still white wine only under cahier III (Chasselas principal ≥80%).',
    'roussanne': 'Still white wine only under cahier III (Roussanne exclusively).',
    'ayze': 'Still white and quality sparkling white wines under cahier III (Gringet principal ≥50%).',
    'mondeuse': 'Still red wine only under cahier III (Mondeuse exclusively).',
    'white_red': 'Still white (Jacquère ≥80%) and still red (Gamay/Mondeuse/Pinot Noir ≥90%) wines under cahier III.',
}


def apply_dgc(rid, dgc, local_name, gkey, communes):
    p = f'data/regions/{rid}.json'
    d = load(p)
    d['classification']['year_created'] = {
        'value': None,
        'note': (
            'AOC Vin de Savoie / Savoie initially recognised by decree of 4 September 1973; DGC parcel areas '
            'approved across 1951–2015 (cahier IV); current cahier des charges homologated by arrêté of '
            '14 June 2023 (JORF 22 June 2023, BO Agri 6 July 2023). Individual DGC recognition date is not '
            'stated separately in the checked documents.'
        ),
    }
    d['grapes']['note'] = GRAPE_NOTES[gkey]
    d['grapes']['sources'] = [CDC_SAV]
    d['history'] = {
        'text': (
            f'{local_name} is one of 16 communal dénominations géographiques complémentaires (DGCs) within AOC '
            f'Vin de Savoie / Savoie, covering {communes} (cahier IV.1d). AOC Vin de Savoie was initially '
            'recognised by decree of 4 September 1973, and the current cahier des charges was homologated by '
            f'arrêté of 14 June 2023 (JORF 22 June 2023, BO Agri 6 July 2023). {COLOUR_SUMMARIES[gkey]}'
        ),
        'key_dates': [
            {'year': 1973, 'event': 'AOC Vin de Savoie / Savoie initially recognised (decree of 4 September 1973)'},
            {'year': 2023, 'event': 'Current cahier des charges homologated (arrêté of 14 June 2023, JORF 22 June 2023)'},
        ],
        'sources': [CDC_SAV],
    }
    d['completeness']['missing'] = [
        m for m in d['completeness']['missing'] if m in ('boundary', 'hierarchy')
    ] + ['sommelier layer', 'soil units from an official soil map']
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')


def search_names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, dgc, local_name, _gk, _comm in DGCS:
        e = by['region', rid]
        cands = [
            local_name,
            f'Savoie {dgc}',
        ]
        if rid not in SKIP_BARE:
            cands.append(dgc)
        cands += EXTRA_ALIASES.get(rid, [])
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in cands) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, dgc, local_name, gkey, communes in DGCS:
        apply_dgc(rid, dgc, local_name, gkey, communes)
    search_names()
    print(len(DGCS), 'regions')
