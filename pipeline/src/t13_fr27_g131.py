"""Tier 13, France DGC Pack 30 (Bourgogne), group 131 (28 Dec 2026): 14 named regional DGCs (2,798 curated total).

Parent: fr-bourgogne. All 14 repo DGC children are dénominations géographiques complémentaires (not premier
cru climats). Vézelay was removed by arrêté of 30 Oct 2017 (separate AOC fr-vezelay).
Run after t13_fr26_g130.py, before build_curated.py. Safe to run again: every value is set, not appended.
All INAO / Légifrance / BO Agri records cited here were read on 28 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

ACC = "2026-12-28"
S = lambda u, t, p, tier="official": {"url": u, "title": t, "publisher": p, "accessed": ACC, "tier": tier}

CDC_BGN = S(
    "https://extranet.inao.gouv.fr/fichier/pno-cdc-Bourgogne-cn260618.pdf",
    "Cahier des charges de l’AOC Bourgogne (PNO CN INAO du 18 juin 2026; homologué par arrêté du 27 octobre 2026)",
    "Institut national de l’origine et de la qualité (INAO)",
)
ARR_BGN_2026 = S(
    "https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000055023649",
    "Arrêté du 27 octobre 2026 homologuant le cahier des charges de l’AOC Bourgogne (JORF 29 octobre 2026)",
    "Légifrance / Ministère de l’Agriculture",
)
ARR_BGN_2017 = S(
    "https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000035988988",
    "Arrêté du 30 octobre 2017 modifiant le cahier des charges AOC Bourgogne (ajoute Côte d’Or, retire Vézelay)",
    "Légifrance / Ministère de l’Agriculture",
)

# (region_id, dgc_name, name_local, group_key, communes_summary, density_note)
# group_key: 'wrr_yonne', 'wrr', 'wrr_hc', 'wrr_ld', 'wr_cor', 'wr_couchois', 'rr_yonne', 'w_tonnerre'
DGCS = [
    ('fr-bourgogne-chitry', 'Chitry', 'Bourgogne Chitry', 'wrr_yonne', 'Chitry (Yonne)', '≥7,000 vines/ha'),
    ('fr-bourgogne-coulanges-la-vineuse', 'Coulanges-la-Vineuse', 'Bourgogne Coulanges-la-Vineuse', 'wrr_yonne', '7 communes in Yonne (Charentenay, Coulanges-la-Vineuse, Escolives-Sainte-Camille, Jussy, Migé, Mouffy, Val-de-Mercy)', '≥7,000 vines/ha'),
    ('fr-bourgogne-cote-chalonnaise', 'Côte Chalonnaise', 'Bourgogne Côte Chalonnaise', 'wrr', '44 communes in Saône-et-Loire (incl. Remigny southern part)', '≥7,000 vines/ha'),
    ('fr-bourgogne-cote-saint-jacques', 'Côte Saint-Jacques', 'Bourgogne Côte Saint-Jacques', 'wrr_yonne', 'Joigny (Yonne; lieu-dit of limited surface, still a DGC, not premier cru)', '≥7,000 vines/ha'),
    ('fr-bourgogne-cote-d-or', "Côte d'Or", "Bourgogne Côte d'Or", 'wr_cor', '40 communes (19 whole + 17 in part in Côte-d’Or, 4 in part in Saône-et-Loire)', '≥9,000 vines/ha'),
    ('fr-bourgogne-cotes-d-auxerre', "Côtes d'Auxerre", "Bourgogne Côtes d'Auxerre", 'wrr_yonne', '5 communes in Yonne (Augy, Auxerre, Quenne, Saint-Bris-le-Vineux, Vincelottes)', '≥7,000 vines/ha'),
    ('fr-bourgogne-cotes-du-couchois', 'Côtes du Couchois', 'Bourgogne Côtes du Couchois', 'wr_couchois', '6 communes in Saône-et-Loire (Couches, Dracy-lès-Couches, Saint-Jean-de-Trézy, Saint-Maurice-lès-Couches, Saint-Pierre-de-Varennes, Saint-Sernin-du-Plain)', '≥7,000 vines/ha'),
    ('fr-bourgogne-epineuil', 'Epineuil', 'Bourgogne Epineuil', 'rr_yonne', 'Epineuil (Yonne)', '≥7,000 vines/ha'),
    ('fr-bourgogne-hautes-cotes-de-beaune', 'Hautes Côtes de Beaune', 'Bourgogne Hautes Côtes de Beaune', 'wrr_hc', '29 communes (Côte-d’Or: 11 whole + 11 in part; Saône-et-Loire: 4 whole + 3 in part)', '≥4,000 vines/ha'),
    ('fr-bourgogne-hautes-cotes-de-nuits', 'Hautes Côtes de Nuits', 'Bourgogne Hautes Côtes de Nuits', 'wrr_hc', '20 communes in Côte-d’Or (14 whole + 6 in part)', '≥4,000 vines/ha'),
    ('fr-bourgogne-la-chapelle-notre-dame', 'La Chapelle Notre-Dame', 'Bourgogne La Chapelle Notre-Dame', 'wrr_ld', 'Ladoix-Serrigny (Côte-d’Or; lieu-dit of limited surface, still a DGC, not premier cru)', '≥9,000 vines/ha'),
    ('fr-bourgogne-le-chapitre', 'Le Chapitre', 'Bourgogne Le Chapitre', 'wrr_ld', 'Chenôve (Côte-d’Or; lieu-dit of limited surface, still a DGC, not premier cru)', '≥9,000 vines/ha'),
    ('fr-bourgogne-montrecul-ou-montre-cul-ou-en-montre-cul', 'Montrecul ou Montre-Cul ou En Montre-Cul', 'Bourgogne Montrecul ou Montre-Cul ou En Montre-Cul', 'wrr_ld', 'Dijon (Côte-d’Or; lieu-dit of limited surface, still a DGC, not premier cru)', '≥9,000 vines/ha'),
    ('fr-bourgogne-tonnerre', 'Tonnerre', 'Bourgogne Tonnerre', 'w_tonnerre', '6 communes in Yonne (Dannemoine, Epineuil, Junay, Molosmes, Tonnerre, Vézinnes)', '≥7,000 vines/ha'),
]

EXTRA_ALIASES = {
    'fr-bourgogne-cotes-d-auxerre': [
        "Côte d'Auxerre",
        "Bourgogne Côte d'Auxerre",
    ],
    'fr-bourgogne-epineuil': [
        'Épineuil',
        'Bourgogne Épineuil',
    ],
    'fr-bourgogne-montrecul-ou-montre-cul-ou-en-montre-cul': [
        'Montrecul',
        'Montre-Cul',
        'En Montre-Cul',
        'Bourgogne Montrecul',
        'Bourgogne Montre-Cul',
        'Bourgogne En Montre-Cul',
    ],
    'fr-bourgogne-hautes-cotes-de-beaune': [
        'Bourgogne Hautes-Côtes de Beaune',
        'Hautes-Côtes de Beaune',
    ],
    'fr-bourgogne-hautes-cotes-de-nuits': [
        'Bourgogne Hautes-Côtes de Nuits',
        'Hautes-Côtes de Nuits',
    ],
}

GRAPE_NOTES = {
    'wrr_yonne': (
        'Still white, red, or rosé (cahier III & V, IX.1a). White: Chardonnay B and Pinot Blanc B principal, '
        'Pinot Gris G accessory (≤30% planting and blend). Red: Pinot Noir N principal, Chardonnay/Pinot Blanc/'
        'Pinot Gris accessories in mixed plantings (≤15%/parcel), César N accessory (Yonne only, ≤10% planting / '
        '≤49% blend). Rosé: Pinot Noir N and Pinot Gris G principal, Pinot Blanc/Chardonnay mixed (≤15%), César N '
        '(Yonne only, ≤10%/≤49%). Gamay N not permitted.'
    ),
    'wrr': (
        'Still white, red, or rosé (cahier III & V, IX.1a). White: Chardonnay B and Pinot Blanc B principal, '
        'Pinot Gris G accessory (≤30% planting and blend). Red: Pinot Noir N principal, Chardonnay/Pinot Blanc/'
        'Pinot Gris accessories in mixed plantings (≤15%/parcel). Rosé: Pinot Noir N and Pinot Gris G principal, '
        'Pinot Blanc/Chardonnay mixed (≤15%). César N and Gamay N not permitted.'
    ),
    'wrr_hc': (
        'Still white, red, or rosé (cahier III & V, IX.1a). White: Chardonnay B and Pinot Blanc B principal, '
        'Pinot Gris G accessory (≤30% planting and blend). Red: Pinot Noir N principal, Chardonnay/Pinot Blanc/'
        'Pinot Gris accessories in mixed plantings (≤15%/parcel). Rosé: Pinot Noir N and Pinot Gris G principal, '
        'Pinot Blanc/Chardonnay mixed (≤15%). César N and Gamay N not permitted.'
    ),
    'wrr_ld': (
        'Still white, red, or rosé (cahier III & V, IX.1a). White: Chardonnay B and Pinot Blanc B principal, '
        'Pinot Gris G accessory (≤30% planting and blend). Red: Pinot Noir N principal, Chardonnay/Pinot Blanc/'
        'Pinot Gris accessories in mixed plantings (≤15%/parcel). Rosé: Pinot Noir N and Pinot Gris G principal, '
        'Pinot Blanc/Chardonnay mixed (≤15%). César N and Gamay N not permitted.'
    ),
    'wr_cor': (
        'Still white or red, no rosé (arrêté of 30 October 2017; cahier III & V, IX.1a). White: Chardonnay B and '
        'Pinot Blanc B principal, Pinot Gris G accessory (≤30% planting and blend). Red: Pinot Noir N principal, '
        'Chardonnay/Pinot Blanc/Pinot Gris accessories in mixed plantings (≤15%/parcel). César N and Gamay N not permitted.'
    ),
    'wr_couchois': (
        'Still white or red, no rosé (white newly authorised in arrêté of 27 October 2026; red-only in earlier '
        'versions; cahier III & V, IX.1a). White: Chardonnay B and Pinot Blanc B principal, Pinot Gris G accessory '
        '(≤30% planting and blend). Red: Pinot Noir N principal, Chardonnay/Pinot Blanc/Pinot Gris accessories in '
        'mixed plantings (≤15%/parcel). César N and Gamay N not permitted.'
    ),
    'rr_yonne': (
        'Still red or rosé, no white (cahier III & V, IX.1a). Red: Pinot Noir N principal, Chardonnay/Pinot Blanc/'
        'Pinot Gris accessories in mixed plantings (≤15%/parcel), César N accessory (Yonne only, ≤10% planting / '
        '≤49% blend). Rosé: Pinot Noir N and Pinot Gris G principal, Pinot Blanc/Chardonnay mixed (≤15%), César N '
        '(Yonne only, ≤10%/≤49%). Gamay N not permitted.'
    ),
    'w_tonnerre': (
        'Still white only (cahier III & V, IX.1a): Chardonnay B and Pinot Blanc B principal, Pinot Gris G '
        'accessory (≤30% planting and blend).'
    ),
}

COLOUR_SUMMARIES = {
    'wrr_yonne': 'Still white, red, and rosé wines are permitted (César allowed in Yonne reds/rosés).',
    'wrr': 'Still white, red, and rosé wines are permitted.',
    'wrr_hc': 'Still white, red, and rosé wines are permitted (élevage until at least 1 March, release from 15 March).',
    'wrr_ld': 'Still white, red, and rosé wines are permitted (lieu-dit of limited surface, still a DGC, not premier cru).',
    'wr_cor': 'Still white and red wines only (no rosé; added by arrêté of 30 October 2017).',
    'wr_couchois': 'Still white and red wines only (no rosé; white newly authorised by arrêté of 27 October 2026).',
    'rr_yonne': 'Still red and rosé wines only (no white; César allowed in Yonne reds/rosés).',
    'w_tonnerre': 'Still white wine only.',
}


def apply_dgc(rid, dgc, local_name, gkey, communes, density_note):
    p = f'data/regions/{rid}.json'
    d = load(p)
    if gkey == 'wr_cor':
        yc_note = (
            'AOC Bourgogne initially recognised 31 July 1937; DGC Côte d’Or added by arrêté of 30 October 2017 '
            '(JORF 9 November 2017; geographic area approved 12 February 2015); current cahier homologated by '
            'arrêté of 27 October 2026 (JORF 29 October 2026).'
        )
        key_dates = [
            {'year': 1937, 'event': 'AOC Bourgogne initially recognised (decree of 31 July 1937)'},
            {'year': 2017, 'event': 'DGC Côte d’Or added (arrêté of 30 October 2017, JORF 9 November 2017)'},
            {'year': 2026, 'event': 'Current cahier homologated (arrêté of 27 October 2026, JORF 29 October 2026)'},
        ]
        srcs = [CDC_BGN, ARR_BGN_2026, ARR_BGN_2017]
    else:
        yc_note = (
            'AOC Bourgogne initially recognised 31 July 1937; current cahier homologated by arrêté of '
            '27 October 2026 (JORF 29 October 2026). Individual DGC creation decree date is not stated '
            'separately in the checked documents.'
        )
        key_dates = [
            {'year': 1937, 'event': 'AOC Bourgogne initially recognised (decree of 31 July 1937)'},
            {'year': 2026, 'event': 'Current cahier homologated (arrêté of 27 October 2026, JORF 29 October 2026)'},
        ]
        srcs = [CDC_BGN, ARR_BGN_2026]
    d['classification']['year_created'] = {'value': None, 'note': yc_note}
    d['grapes']['note'] = GRAPE_NOTES[gkey]
    d['grapes']['sources'] = srcs
    d['history'] = {
        'text': (
            f'{local_name} is one of 14 dénominations géographiques complémentaires (DGCs) within regional AOC '
            f'Bourgogne (not a premier cru climat), covering {communes} (cahier IV; {density_note}). AOC Bourgogne '
            'was initially recognised by decree of 31 July 1937, and the current cahier des charges was homologated '
            f'by arrêté of 27 October 2026 (JORF 29 October 2026). {COLOUR_SUMMARIES[gkey]}'
        ),
        'key_dates': key_dates,
        'sources': srcs,
    }
    d['completeness']['missing'] = [
        m for m in d['completeness']['missing'] if m in ('boundary', 'hierarchy')
    ] + ['sommelier layer', 'soil units from an official soil map']
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')


def search_names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, dgc, local_name, _gk, _comm, _dens in DGCS:
        e = by['region', rid]
        cands = [local_name]
        if rid != 'fr-bourgogne-montrecul-ou-montre-cul-ou-en-montre-cul':
            cands.append(dgc)
        cands += EXTRA_ALIASES.get(rid, [])
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in cands) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, dgc, local_name, gkey, communes, density_note in DGCS:
        apply_dgc(rid, dgc, local_name, gkey, communes, density_note)
    search_names()
    print(len(DGCS), 'regions')
