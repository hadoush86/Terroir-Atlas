"""Tier 13, France Mâcon Parcel-Colour & Collective Villages Layers,
group 211 (1 Jan 2027): +13 curated guides (2,548 curated total).

Covers all 13 remaining INAO delimitation layers under parent AOC Mâcon (Saône-et-Loire, Mâconnais, Burgundy):
  - 10 red-only village DGC parcel layers (Mâcon Azé, Bray, Chaintré, Cruzille, La Roche-Vineuse, Lugny,
    Mancey, Milly-Lamartine, Prissé, Saint-Gengoux-le-National - rouge exclusif)
  - 1 white-only village DGC parcel layer (Mâcon Fuissé - blanc exclusif)
  - 2 collective Mâcon Villages layers (Mâcon Villages, Mâcon Villages (Blanc))

Each layer is labelled as what it is (Red-only parcel layer / White-only parcel layer / Collective village tier)
in classification.national_tier, data/web/regions.json (nt), data/web/search.json (s), and body copy — never as
a single vineyard or premier cru climat.

Sources: official 7 August 2026 AOC Mâcon cahier des charges (BO Agri 20 August 2026, JORF 13 August 2026,
NOR AGRT2619419A) and eAmbrosia PDO-FR-A0649. Accessed 2027-01-01.
Run before build_curated.py. Safe to run again: idempotent.
"""
import json

from batch9_usa import ROOT
import batch11_spain_italy as b11

ACC = '2027-01-01'


def _s(url, title, publisher):
    return {'url': url, 'title': title, 'publisher': publisher, 'accessed': ACC, 'tier': 'official'}


CDC_MAC26 = _s(
    'https://info.agriculture.gouv.fr/boagri/document_administratif-6dd3dd0c-592f-43d0-a6a2-baf46dd570b8/telechargement',
    'Cahier des charges de l’AOC Mâcon (homologué par arrêté du 7 août 2026, JORF 13 août 2026, BO Agri 20 août 2026)',
    'Ministère de l’agriculture, Bulletin officiel (INAO cahier des charges)',
)
JORF_MAC26 = _s(
    'https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000054673158',
    'Arrêté du 7 août 2026 homologuant le cahier des charges de l’AOP Mâcon (NOR AGRT2619419A)',
    'Légifrance, République française',
)
SRCS_MAC = [CDC_MAC26, JORF_MAC26]

RED_VILLAGES = [
    ('fr-macon-aze-rouge-exclusif', 'fr-macon-aze', 'Azé', 'Mâcon Azé - rouge exclusif',
     'Azé'),
    ('fr-macon-bray-rouge-exclusif', 'fr-macon-bray', 'Bray', 'Mâcon Bray - rouge exclusif',
     'Blanot, Bray, Chissey-lès-Mâcon, Cortambert'),
    ('fr-macon-chaintre-rouge-exclusif', 'fr-macon-chaintre', 'Chaintré', 'Mâcon Chaintré - rouge exclusif',
     'Chaintré, Chânes, Crêches-sur-Saône'),
    ('fr-macon-cruzille-rouge-exclusif', 'fr-macon-cruzille', 'Cruzille', 'Mâcon Cruzille - rouge exclusif',
     'Grevilly, Martailly-lès-Brancion, and Cruzille in part'),
    ('fr-macon-la-roche-vineuse-rouge-exclusif', 'fr-macon-la-roche-vineuse', 'La Roche-Vineuse',
     'Mâcon La Roche-Vineuse - rouge exclusif',
     'Chevagny-lès-Chevrières, Hurigny, La Roche-Vineuse'),
    ('fr-macon-lugny-rouge-exclusif', 'fr-macon-lugny', 'Lugny', 'Mâcon Lugny - rouge exclusif',
     'Bissy-la-Mâconnaise, Lugny, Saint-Gengoux-de-Scissé, and Cruzille in part'),
    ('fr-macon-mancey-rouge-exclusif', 'fr-macon-mancey', 'Mancey', 'Mâcon Mancey - rouge exclusif',
     'Boyer, La Chapelle-sous-Brancion, Étrigny, Jugy, Laives, Mancey, Montceaux-Ragny, Nanton, Royer, Sennecey-le-Grand, Vers, and Tournus in part'),
    ('fr-macon-milly-lamartine-rouge-exclusif', 'fr-macon-milly-lamartine', 'Milly-Lamartine',
     'Mâcon Milly-Lamartine - rouge exclusif',
     'Berzé-la-Ville, Berzé-le-Châtel, Milly-Lamartine, Sologny'),
    ('fr-macon-prisse-rouge-exclusif', 'fr-macon-prisse', 'Prissé', 'Mâcon Prissé - rouge exclusif',
     'Prissé'),
    ('fr-macon-saint-gengoux-le-national-rouge-exclusif', 'fr-macon-saint-gengoux-le-national',
     'Saint-Gengoux-le-National', 'Mâcon Saint-Gengoux-le-National - rouge exclusif',
     'Ameugny, Bissy-sous-Uxelles, Bonnay-Saint-Ythaire, Bresse-sur-Grosne, Burnand, Champagny-sous-Uxelles, Chapaize, Cortevaix, Curtil-sous-Burnand, Lournand, Malay, Saint-Gengoux-le-National, Salornay-sur-Guye, Savigny-sur-Grosne, Sigy-le-Châtel, and La Vineuse-sur-Frégande (former Massy and La Vineuse parts only)'),
]

FR_MACON = []

for rid, village_id, village, local_name, communes in RED_VILLAGES:
    FR_MACON.append({
        'id': rid,
        'local': local_name,
        'national_tier': 'Red-only parcel layer',
        'status_note': f'INAO red-only parcel delimitation layer within village DGC Mâcon {village} (AOC Mâcon)',
        'tier_note': (
            f'INAO red-only parcel layer (« rouge exclusif ») within village DGC Mâcon {village} (AOC Mâcon); '
            'maps parcels reserved exclusively for still red wine, not a standalone single vineyard or premier cru climat.'
        ),
        'parent': 'fr-macon',
        'parent_name': 'Mâcon',
        'wine': f'Mâcon {village} (Red-Only Parcel Layer)',
        'colour': 'Red',
        'tmode': 'red',
        'grape': 'Gamay, Pinot Noir',
        'taste': (
            f'No separate tasting profile is stated for the red-only parcel subset of Mâcon {village} in the '
            'checked 7 August 2026 AOC Mâcon cahier des charges; see parent AOC Mâcon for the general red-wine profile.'
        ),
        'style': (
            f'INAO red-only parcel delimitation layer (« rouge exclusif ») within the official village denomination '
            f'(DGC) Mâcon {village} of AOC Mâcon — not a single vineyard or premier cru climat. While the broader '
            f'Mâcon {village} DGC permits white, red and rosé wines, this parcel subset is restricted to still dry '
            'red wines under the 7 August 2026 cahier des charges (cahier III & IV): minimum grape sugar 180 g/L must, '
            'minimum natural alcohol 10.5% vol. (maximum 13.5% total after enrichment), finished fermentable sugar '
            '≤2 g/L, malic acid ≤0.4 g/L at packaging, base yield 58 hl/ha (ceiling 65 hl/ha), minimum planting '
            'density 5,000 vines/ha, and irrigation prohibited.'
        ),
        'grapes': (
            'Still red wine rules under the 7 August 2026 AOC Mâcon cahier des charges (cahier V): Gamay N and '
            'Pinot Noir N are permitted, with no statutory minimum or maximum blend proportion set between the two '
            'varieties in the general encépagement rules.'
        ),
        'levels': (
            f'Red-only parcel layer of village DGC Mâcon {village} within AOC Mâcon (PDO-FR-A0649; not a premier cru '
            'climat). AOC Mâcon was initially recognised on 31 July 1937, DGC village geographic areas were approved '
            'by INAO on 9–10 March 2005, parcel delimitations were updated on 30 November 2022 and 8 January 2026, '
            'and the current cahier des charges was homologated by arrêté of 7 August 2026 (JORF 13 August 2026; '
            'BO Agri 20 August 2026).'
        ),
        'area': (
            f'INAO red-only parcel subset within the delimited village DGC Mâcon {village} in Saône-et-Loire '
            f'(Mâconnais, southern Burgundy). Delimited communes for Mâcon {village} (cahier IV.1c): {communes}.'
        ),
        'year': None,
        'year_note': (
            'AOC Mâcon recognised 31 July 1937; DGC village geographic areas approved by INAO 9–10 March 2005; '
            'parcel delimitation updated 30 November 2022 and 8 January 2026; cahier homologated by arrêté of '
            '7 August 2026 (JORF 13 August 2026). Individual parcel-layer creation date is not stated separately.'
        ),
        'hist': (
            f'{local_name} is INAO’s red-only parcel delimitation layer within village DGC Mâcon {village} of '
            f'AOC Mâcon (Saône-et-Loire, Mâconnais, Burgundy) — not a single vineyard or premier cru climat. '
            f'Delimited communes (cahier IV.1c): {communes}. AOC Mâcon was recognised on 31 July 1937, village DGC '
            'areas were approved on 9–10 March 2005, parcel delimitations were updated on 8 January 2026, and the '
            'current cahier des charges was homologated on 7 August 2026.'
        ),
        'dates': [
            {'year': 1937, 'event': 'AOC Mâcon initially recognised (decree of 31 July 1937)'},
            {'year': 2005, 'event': 'DGC village geographic areas approved by INAO national committee (9–10 March 2005)'},
            {'year': 2026, 'event': 'Parcel delimitation updated (8 January 2026) and cahier homologated (arrêté of 7 August 2026)'},
        ],
        'srcs': SRCS_MAC,
        'try': [
            {'id': village_id, 'why': f'Full village DGC Mâcon {village} (white, red and rosé)'},
            {'id': 'fr-macon', 'why': 'Parent regional AOC Mâcon'},
            {'id': 'fr-macon-villages', 'why': 'Collective white-only Mâcon Villages tier across 80 communes'},
        ],
        'aliases': [
            local_name,
            f'Mâcon {village} rouge exclusif',
            f'Macon {village} rouge exclusif',
            f'Mâcon-{village} rouge exclusif',
        ],
    })

FR_MACON.append({
    'id': 'fr-macon-fuisse-blanc-exclusif',
    'local': 'Mâcon Fuissé - blanc exclusif',
    'national_tier': 'White-only parcel layer',
    'status_note': 'INAO white-only parcel delimitation layer within village DGC Mâcon Fuissé (AOC Mâcon)',
    'tier_note': (
        'INAO white-only parcel layer (« blanc exclusif ») for village DGC Mâcon Fuissé (AOC Mâcon); '
        'maps parcels reserved exclusively for still white wine, not a standalone single vineyard or premier cru climat.'
    ),
    'parent': 'fr-macon',
    'parent_name': 'Mâcon',
    'wine': 'Mâcon Fuissé (White-Only Parcel Layer)',
    'colour': 'White',
    'tmode': 'white',
    'grape': 'Chardonnay',
    'taste': (
        'No separate tasting profile is stated for the white-only parcel layer of Mâcon Fuissé in the checked '
        '7 August 2026 AOC Mâcon cahier des charges; see parent AOC Mâcon for the general white-wine profile.'
    ),
    'style': (
        'INAO white-only parcel delimitation layer (« blanc exclusif ») for the official village denomination '
        '(DGC) Mâcon Fuissé of AOC Mâcon — not a single vineyard or premier cru climat. Under the 7 August 2026 '
        'cahier des charges (cahier III & IV), Mâcon Fuissé is restricted to still dry white wines only: minimum '
        'grape sugar 178 g/L must, minimum natural alcohol 11.0% vol. (maximum 13.5% total after enrichment), '
        'finished fermentable sugar ≤3 g/L (or ≤4 g/L if total acidity ≥55.10 meq/L), base yield 66 hl/ha '
        '(ceiling 77 hl/ha), minimum planting density 5,000 vines/ha, and wood chips and irrigation prohibited.'
    ),
    'grapes': (
        'White-wine rules under the 7 August 2026 AOC Mâcon cahier des charges (cahier V): Chardonnay B principal '
        '(≥90% of vineyard); Aligoté B, Pinot Blanc B, and Pinot Gris G accessory (≤10% combined or separately in '
        'the vineyard, ≤15% of final blend); Melon B and Sacy B permitted under INAO convention (≤5% vineyard, '
        '≤10% final blend).'
    ),
    'levels': (
        'White-only parcel layer of village DGC Mâcon Fuissé within AOC Mâcon (PDO-FR-A0649; distinct from '
        'neighbouring AOC Pouilly-Fuissé and not a premier cru climat). AOC Mâcon was initially recognised on '
        '31 July 1937, DGC village geographic areas were approved on 9–10 March 2005, parcel delimitations were '
        'updated on 30 November 2022 and 8 January 2026, and the current cahier des charges was homologated by '
        'arrêté of 7 August 2026 (JORF 13 August 2026; BO Agri 20 August 2026).'
    ),
    'area': (
        'INAO white-only parcel delimitation of village DGC Mâcon Fuissé in the sole commune of Fuissé, '
        'Saône-et-Loire (Mâconnais, southern Burgundy; cahier IV.1c).'
    ),
    'year': None,
    'year_note': (
        'AOC Mâcon recognised 31 July 1937; DGC village geographic areas approved by INAO 9–10 March 2005; '
        'parcel delimitation updated 30 November 2022 and 8 January 2026; cahier homologated by arrêté of '
        '7 August 2026 (JORF 13 August 2026). Individual parcel-layer creation date is not stated separately.'
    ),
    'hist': (
        'Mâcon Fuissé - blanc exclusif is INAO’s white-only parcel delimitation layer for village DGC Mâcon Fuissé '
        'of AOC Mâcon in the commune of Fuissé (Saône-et-Loire, Mâconnais, Burgundy) — not a single vineyard or '
        'premier cru climat. Under cahier III, Mâcon Fuissé is reserved exclusively for still white wines; the '
        'current cahier des charges was homologated on 7 August 2026.'
    ),
    'dates': [
        {'year': 1937, 'event': 'AOC Mâcon initially recognised (decree of 31 July 1937)'},
        {'year': 2005, 'event': 'DGC village geographic areas approved by INAO national committee (9–10 March 2005)'},
        {'year': 2026, 'event': 'Parcel delimitation updated (8 January 2026) and cahier homologated (arrêté of 7 August 2026)'},
    ],
    'srcs': SRCS_MAC,
    'try': [
        {'id': 'fr-macon-fuisse', 'why': 'Main village DGC Mâcon Fuissé page'},
        {'id': 'fr-pouilly-fuisse', 'why': 'Distinct village AOC in the same commune of Fuissé'},
        {'id': 'fr-macon-villages', 'why': 'Collective white-only Mâcon Villages tier'},
    ],
    'aliases': [
        'Mâcon Fuissé - blanc exclusif',
        'Mâcon Fuissé blanc exclusif',
        'Macon Fuisse blanc exclusif',
        'Mâcon-Fuissé blanc exclusif',
    ],
})

FR_MACON.append({
    'id': 'fr-macon-villages',
    'local': 'Mâcon Villages',
    'national_tier': 'Collective village tier',
    'status_note': 'Collective white-only « Villages » mention within AOC Mâcon across 80 communes of Saône-et-Loire',
    'tier_note': (
        'Collective « Villages » tier of AOC Mâcon (80 communes in Saône-et-Loire, still dry white wines only); '
        'not a single village or single vineyard.'
    ),
    'parent': 'fr-macon',
    'parent_name': 'Mâcon',
    'wine': 'Mâcon Villages (Collective White-Only Tier)',
    'colour': 'White',
    'tmode': 'white',
    'grape': 'Chardonnay',
    'taste': (
        'Per the checked INAO / eAmbrosia AOC Mâcon specification: fuller white wines with white flowers and '
        'lemon when young, developing hazelnut, honey and toast notes with age.'
    ),
    'style': (
        'Collective « Villages » tier of AOC Mâcon covering still dry white wines only across 80 communes of '
        'Saône-et-Loire — not a single village or single vineyard. Under the 7 August 2026 cahier des charges, '
        'Mâcon Villages requires stricter maturity and yield limits than generic Mâcon blanc: minimum grape sugar '
        '170 g/L must, minimum natural alcohol 10.5% vol. (maximum 13.0% total after enrichment), finished '
        'fermentable sugar ≤3 g/L (or ≤4 g/L if total acidity ≥55.10 meq/L), base yield 68 hl/ha (ceiling '
        '77 hl/ha), minimum planting density 5,000 vines/ha, and wood chips and irrigation prohibited.'
    ),
    'grapes': (
        'White-wine rules under the 7 August 2026 AOC Mâcon cahier des charges (cahier V): Chardonnay B principal '
        '(≥90% of vineyard); Aligoté B, Pinot Blanc B, and Pinot Gris G accessory (≤10% combined or separately in '
        'the vineyard, ≤15% of final blend); Melon B and Sacy B permitted under INAO convention (≤5% vineyard, '
        '≤10% final blend).'
    ),
    'levels': (
        'Collective « Villages » mention within regional AOC Mâcon (PDO-FR-A0649), sitting between generic AOC '
        'Mâcon and the 27 named village geographical denominations (DGCs). Still white wines only; governed by '
        'the unified AOC Mâcon cahier des charges homologated by arrêté of 7 August 2026 (JORF 13 August 2026; '
        'BO Agri 20 August 2026).'
    ),
    'area': (
        'Collective delimited area spanning 80 communes of Saône-et-Loire (out of 91 communes in AOC Mâcon) across '
        'the limestone and marl hills of the Mâconnais in southern Burgundy.'
    ),
    'year': 1937,
    'year_note': (
        'AOC Mâcon recognised 31 July 1937; Mâcon and Mâcon-Villages merged into one cahier des charges in '
        'October 2009; parcel delimitation updated 30 November 2022 and 8 January 2026; current cahier '
        'homologated by arrêté of 7 August 2026 (JORF 13 August 2026).'
    ),
    'hist': (
        'Mâcon Villages is the collective white-only « Villages » tier of AOC Mâcon across 80 communes of '
        'Saône-et-Loire (Mâconnais, southern Burgundy). Originally governed alongside AOC Mâcon (recognised '
        '31 July 1937) and unified into a single cahier des charges in 2009, its rules were updated on 7 August '
        '2026 (BO Agri 20 August 2026), retaining white-only eligibility while introducing accessory white grapes '
        'and lowering minimum planting density to 5,000 vines/ha.'
    ),
    'dates': [
        {'year': 1937, 'event': 'AOC Mâcon initially recognised (decree of 31 July 1937)'},
        {'year': 2009, 'event': 'Mâcon and Mâcon-Villages merged into a single AOC cahier des charges (October 2009)'},
        {'year': 2026, 'event': 'Parcel delimitation updated (8 January 2026) and cahier homologated (arrêté of 7 August 2026)'},
    ],
    'srcs': SRCS_MAC,
    'try': [
        {'id': 'fr-macon', 'why': 'Parent regional AOC Mâcon (white, red and rosé across 91 communes)'},
        {'id': 'fr-macon-villages-blanc', 'why': 'INAO colour-tagged white-only parcel layer for Mâcon Villages'},
        {'id': 'fr-macon-lugny', 'why': 'One of the 27 named village DGCs within AOC Mâcon'},
    ],
    'aliases': ['Mâcon Villages', 'Mâcon-Villages', 'Macon Villages', 'Macon-Villages'],
})

FR_MACON.append({
    'id': 'fr-macon-villages-blanc',
    'local': 'Mâcon Villages (Blanc)',
    'national_tier': 'Collective village tier (white)',
    'status_note': 'INAO colour-tagged white-only parcel layer for the collective « Villages » tier of AOC Mâcon',
    'tier_note': (
        'INAO colour-tagged parcel layer for the collective white-only « Villages » tier of AOC Mâcon (80 communes '
        'in Saône-et-Loire); not a single village or single vineyard.'
    ),
    'parent': 'fr-macon',
    'parent_name': 'Mâcon',
    'wine': 'Mâcon Villages (Blanc) (Collective White-Only Parcel Layer)',
    'colour': 'White',
    'tmode': 'white',
    'grape': 'Chardonnay',
    'taste': (
        'Per the checked INAO / eAmbrosia AOC Mâcon specification: fuller white wines with white flowers and '
        'lemon when young, developing hazelnut, honey and toast notes with age.'
    ),
    'style': (
        'INAO colour-tagged parcel delimitation layer for the collective white-only « Villages » tier of AOC '
        'Mâcon — not a single village or single vineyard. Because the « Villages » mention is legally reserved '
        'for still dry white wines only, this layer reflects the same statutory production rules as Mâcon '
        'Villages under the 7 August 2026 cahier des charges: minimum grape sugar 170 g/L must, minimum natural '
        'alcohol 10.5% vol. (maximum 13.0% total after enrichment), finished fermentable sugar ≤3 g/L (or ≤4 g/L '
        'if total acidity ≥55.10 meq/L), base yield 68 hl/ha (ceiling 77 hl/ha), minimum planting density 5,000 '
        'vines/ha, and wood chips and irrigation prohibited.'
    ),
    'grapes': (
        'White-wine rules under the 7 August 2026 AOC Mâcon cahier des charges (cahier V): Chardonnay B principal '
        '(≥90% of vineyard); Aligoté B, Pinot Blanc B, and Pinot Gris G accessory (≤10% combined or separately in '
        'the vineyard, ≤15% of final blend); Melon B and Sacy B permitted under INAO convention (≤5% vineyard, '
        '≤10% final blend).'
    ),
    'levels': (
        'Colour-tagged INAO parcel layer for the collective « Villages » mention within AOC Mâcon (PDO-FR-A0649; '
        'still dry white wines only). Governed by the AOC Mâcon cahier des charges homologated by arrêté of '
        '7 August 2026 (JORF 13 August 2026; BO Agri 20 August 2026).'
    ),
    'area': (
        'Collective white-wine delimited parcel area spanning 80 communes of Saône-et-Loire (out of 91 communes '
        'in AOC Mâcon) across the Mâconnais hills in southern Burgundy.'
    ),
    'year': 1937,
    'year_note': (
        'AOC Mâcon recognised 31 July 1937; Mâcon and Mâcon-Villages merged into one cahier des charges in '
        'October 2009; parcel delimitation updated 30 November 2022 and 8 January 2026; current cahier '
        'homologated by arrêté of 7 August 2026 (JORF 13 August 2026).'
    ),
    'hist': (
        'Mâcon Villages (Blanc) is INAO’s colour-tagged parcel delimitation layer for the collective white-only '
        '« Villages » tier of AOC Mâcon across 80 communes of Saône-et-Loire (Mâconnais, southern Burgundy). '
        'AOC Mâcon was recognised on 31 July 1937, unified with Mâcon-Villages in October 2009, and its current '
        'cahier des charges was homologated on 7 August 2026 (BO Agri 20 August 2026).'
    ),
    'dates': [
        {'year': 1937, 'event': 'AOC Mâcon initially recognised (decree of 31 July 1937)'},
        {'year': 2009, 'event': 'Mâcon and Mâcon-Villages merged into a single AOC cahier des charges (October 2009)'},
        {'year': 2026, 'event': 'Parcel delimitation updated (8 January 2026) and cahier homologated (arrêté of 7 August 2026)'},
    ],
    'srcs': SRCS_MAC,
    'try': [
        {'id': 'fr-macon-villages', 'why': 'Main collective Mâcon Villages tier page'},
        {'id': 'fr-macon', 'why': 'Parent regional AOC Mâcon'},
        {'id': 'fr-macon-fuisse-blanc-exclusif', 'why': 'White-only village DGC parcel layer in Fuissé'},
    ],
    'aliases': ['Mâcon Villages (Blanc)', 'Mâcon Villages Blanc', 'Mâcon-Villages Blanc', 'Macon Villages Blanc'],
})


def apply_fr_macon():
    sp = ROOT / 'data/web/search.json'
    sj = json.loads(sp.read_text('utf8'))
    by_s = {(x['k'], x['id']): x for x in sj}

    rp = ROOT / 'data/web/regions.json'
    rj = json.loads(rp.read_text('utf8'))
    by_r = {x['id']: x for x in rj}

    for row in FR_MACON:
        rid = row['id']
        p = ROOT / f'data/regions/{rid}.json'
        d = json.loads(p.read_text('utf8'))

        if 'classification' in d and isinstance(d['classification'], dict):
            d['classification']['year_created'] = {
                'value': row['year'],
                'note': row['year_note'],
            }
            d['classification']['national_tier'] = row['national_tier']
            d['classification']['status_note'] = row['status_note']
            d['classification']['tier_note'] = row['tier_note']

        d['history'] = {
            'text': row['hist'],
            'key_dates': row['dates'],
            'sources': row['srcs'],
        }
        p.write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')

        if rid in by_r:
            by_r[rid]['nt'] = row['national_tier']

        if ('region', rid) in by_s:
            se = by_s['region', rid]
            se['s'] = f"{row['national_tier']} · France"
            norms = list(se.get('n', []))
            for a in row['aliases']:
                na = b11.norm(a)
                if na not in norms:
                    norms.append(na)
            se['n'] = norms

    rp.write_text(json.dumps(rj, ensure_ascii=False, separators=(',', ':')), 'utf8')
    sp.write_text(json.dumps(sj, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    apply_fr_macon()
    print(f'{len(FR_MACON)} Mâcon parcel-colour & Villages layers updated')
