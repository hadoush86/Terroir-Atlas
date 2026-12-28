"""Tier 13, France DGC Pack 08 (Mâcon), group 109 (28 Dec 2026): 27 official village DGCs (2,312 curated total).

Parent: fr-macon. 11 colour-exclusif parcel subsets and 2 Villages mention entries are flagged non-guides and excluded.
Mâcon DGCs are village denominations, NOT premier cru climats.
Run after t13_fr4_g108.py, before build_curated.py. Safe to run again: every value is set, not appended.
All INAO / BOAgri / Légifrance records cited here were read on 28 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

ACC = "2026-12-28"
S = lambda u, t, p, tier="official": {"url": u, "title": t, "publisher": p, "accessed": ACC, "tier": tier}

CDC_MAC26 = S(
    "https://info.agriculture.gouv.fr/boagri/document_administratif-6dd3dd0c-592f-43d0-a6a2-baf46dd570b8/telechargement",
    "Cahier des charges de l’AOC Mâcon (homologué par arrêté du 7 août 2026, JORF 13 août 2026, BO Agri 20 août 2026)",
    "Ministère de l’agriculture, Bulletin officiel (INAO cahier des charges)",
)
JORF_MAC26 = S(
    "https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000054673158",
    "Arrêté du 7 août 2026 homologuant le cahier des charges de l’AOP Mâcon (NOR AGRT2619419A)",
    "Légifrance, République française",
)

# (rid, village, local_name, colour_mode, communes_iv1c)
DGCS = [
    ('fr-macon-aze', 'Azé', 'Mâcon Azé', 'all', 'Azé'),
    ('fr-macon-bray', 'Bray', 'Mâcon Bray', 'all', 'Blanot, Bray, Chissey-lès-Mâcon, Cortambert'),
    ('fr-macon-burgy', 'Burgy', 'Mâcon Burgy', 'all', 'Burgy'),
    ('fr-macon-bussieres', 'Bussières', 'Mâcon Bussières', 'all', 'Bussières'),
    ('fr-macon-chaintre', 'Chaintré', 'Mâcon Chaintré', 'all', 'Chaintré, Chânes, Crêches-sur-Saône'),
    ('fr-macon-chardonnay', 'Chardonnay', 'Mâcon Chardonnay', 'all', 'Chardonnay, Ozenay, Plottes, and Tournus in part'),
    ('fr-macon-charnay-les-macon', 'Charnay-lès-Mâcon', 'Mâcon Charnay-lès-Mâcon', 'all', 'Charnay-lès-Mâcon'),
    ('fr-macon-cruzille', 'Cruzille', 'Mâcon Cruzille', 'all', 'Grevilly, Martailly-lès-Brancion, and Cruzille in part'),
    ('fr-macon-davaye', 'Davayé', 'Mâcon Davayé', 'all', 'Davayé'),
    ('fr-macon-fuisse', 'Fuissé', 'Mâcon Fuissé', 'white', 'Fuissé'),
    ('fr-macon-ige', 'Igé', 'Mâcon Igé', 'all', 'Igé'),
    ('fr-macon-la-roche-vineuse', 'La Roche-Vineuse', 'Mâcon La Roche-Vineuse', 'all', 'Chevagny-lès-Chevrières, Hurigny, La Roche-Vineuse'),
    ('fr-macon-loche', 'Loché', 'Mâcon Loché', 'white', 'Mâcon'),
    ('fr-macon-lugny', 'Lugny', 'Mâcon Lugny', 'all', 'Bissy-la-Mâconnaise, Lugny, Saint-Gengoux-de-Scissé, and Cruzille in part'),
    ('fr-macon-mancey', 'Mancey', 'Mâcon Mancey', 'all', 'Boyer, La Chapelle-sous-Brancion, Étrigny, Jugy, Laives, Mancey, Montceaux-Ragny, Nanton, Royer, Sennecey-le-Grand, Vers, and Tournus in part'),
    ('fr-macon-milly-lamartine', 'Milly-Lamartine', 'Mâcon Milly-Lamartine', 'all', 'Berzé-la-Ville, Berzé-le-Châtel, Milly-Lamartine, Sologny'),
    ('fr-macon-montbellet', 'Montbellet', 'Mâcon Montbellet', 'white', 'Montbellet'),
    ('fr-macon-pierreclos', 'Pierreclos', 'Mâcon Pierreclos', 'all', 'Pierreclos'),
    ('fr-macon-prisse', 'Prissé', 'Mâcon Prissé', 'all', 'Prissé'),
    ('fr-macon-peronne', 'Péronne', 'Mâcon Péronne', 'all', 'Péronne, Saint-Maurice-de-Satonnay, and Clessé in part'),
    ('fr-macon-saint-gengoux-le-national', 'Saint-Gengoux-le-National', 'Mâcon Saint-Gengoux-le-National', 'all', 'Ameugny, Bissy-sous-Uxelles, Bonnay-Saint-Ythaire, Bresse-sur-Grosne, Burnand, Champagny-sous-Uxelles, Chapaize, Cortevaix, Curtil-sous-Burnand, Lournand, Malay, Saint-Gengoux-le-National, Salornay-sur-Guye, Savigny-sur-Grosne, Sigy-le-Châtel, La Vineuse-sur-Frégande (former Massy and La Vineuse parts only)'),
    ('fr-macon-serrieres', 'Serrières', 'Mâcon Serrières', 'red_rose', 'Serrières'),
    ('fr-macon-solutre-pouilly', 'Solutré-Pouilly', 'Mâcon Solutré-Pouilly', 'white', 'Solutré-Pouilly'),
    ('fr-macon-uchizy', 'Uchizy', 'Mâcon Uchizy', 'white', 'Uchizy'),
    ('fr-macon-vergisson', 'Vergisson', 'Mâcon Vergisson', 'white', 'Vergisson'),
    ('fr-macon-verze', 'Verzé', 'Mâcon Verzé', 'all', 'Verzé'),
    ('fr-macon-vinzelles', 'Vinzelles', 'Mâcon Vinzelles', 'white', 'Vinzelles'),
]

COLOUR_DESC = {
    'all': 'Still white, red and rosé wines are permitted (cahier III).',
    'white': 'Still white wines only are permitted (cahier III).',
    'red_rose': 'Still red and rosé wines only are permitted (cahier III).',
}


def apply_dgc(rid, village, local_name, cmode, communes):
    p = f'data/regions/{rid}.json'
    d = load(p)
    d['classification']['year_created'] = {
        'value': None,
        'note': (
            'AOC Mâcon recognised 31 July 1937; DGC geographic areas approved by INAO national committee '
            '9–10 March 2005 (cahier IV.1c); latest parcel delimitation approval 8 January 2026; homologated '
            'cahier des charges arrêté du 7 août 2026 (JORF 13 août 2026; BO Agri 20 août 2026). '
            'Individual DGC decree date is not stated separately in the checked documents.'
        ),
    }
    d['history'] = {
        'text': (
            f'{local_name} is one of 27 official village denominations (dénomination géographique complémentaire) '
            f'of AOC Mâcon in Saône-et-Loire (Mâconnais, Burgundy) — not a premier cru climat. Delimited communes '
            f'(cahier IV.1c): {communes}. AOC Mâcon was initially recognised by decree of 31 July 1937, DGC '
            'geographic areas were approved on 9–10 March 2005, and the current cahier des charges was homologated '
            f'by arrêté of 7 August 2026 (BO Agri 20 August 2026). {COLOUR_DESC[cmode]}'
        ),
        'key_dates': [
            {'year': 1937, 'event': 'AOC Mâcon initially recognised (decree of 31 July 1937)'},
            {'year': 2005, 'event': 'DGC village geographic areas approved by INAO national committee (9–10 March 2005)'},
            {'year': 2026, 'event': 'Parcel delimitation updated (8 January 2026) and cahier homologated (arrêté of 7 August 2026)'},
        ],
        'sources': [CDC_MAC26, JORF_MAC26],
    }
    d['completeness']['missing'] = [
        m for m in d['completeness']['missing'] if m in ('boundary', 'hierarchy')
    ] + ['sommelier layer', 'soil units from an official soil map']
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')


def search_names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, village, local_name, _, _ in DGCS:
        e = by['region', rid]
        cands = [
            local_name,
            f'Mâcon-{village}',
            f'Macon {village}',
            f'Macon-{village}',
        ]
        # Avoid bare "Chardonnay" collision with the Chardonnay grape entry
        if rid != 'fr-macon-chardonnay':
            cands.append(village)
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in cands) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, village, local_name, cmode, communes in DGCS:
        apply_dgc(rid, village, local_name, cmode, communes)
    search_names()
    print(len(DGCS), 'regions')
