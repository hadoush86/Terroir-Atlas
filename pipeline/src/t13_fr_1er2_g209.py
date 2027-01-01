"""Tier 13, France Burgundy Premier Cru Umbrella Layers II (M–V),
group 209 (1 Jan 2027): +15 curated guides (2,525 curated total; all 31/31 Burgundy premier cru umbrella layers complete).

Covers the final 15 M–V collective Burgundy AOC "premier cru" umbrella parcel layers
from INAO's Délimitation Parcellaire des AOC Viticoles:
  Morey-Saint-Denis premier cru, Nuits-Saint-Georges premier cru,
  Pernand-Vergelesses premier cru, Pommard premier cru,
  Pouilly-Fuissé premier cru, Pouilly-Loché premier cru,
  Pouilly-Vinzelles premier cru, Puligny-Montrachet premier cru,
  Rully premier cru, Saint-Aubin premier cru, Santenay premier cru,
  Savigny-lès-Beaune premier cru, Volnay premier cru,
  Vosne-Romanée premier cru, Vougeot premier cru.

Sources (official INAO cahiers des charges, Légifrance, BO Agri, eAmbrosia, EUR-Lex; accessed 2027-01-01).
Run before build_curated.py. Safe to run again: idempotent.
"""
import json

from batch9_usa import ROOT
import batch11_spain_italy as b11

ACC = '2027-01-01'


def _s(url, title, publisher):
    return {'url': url, 'title': title, 'publisher': publisher, 'accessed': ACC, 'tier': 'official'}


FR_1ER2 = [
    {
        'id': 'fr-morey-saint-denis-premier-cru',
        'local': 'Morey-Saint-Denis premier cru',
        'parent': 'fr-morey-saint-denis',
        'parent_name': 'Morey-Saint-Denis',
        'wine': 'Morey-Saint-Denis premier cru (Côte de Nuits 1er Cru Red & White)',
        'colour': 'Red and white',
        'tmode': 'mix',
        'grape': 'Pinot Noir, Chardonnay',
        'climats': 20,
        'year': 1982,
        'year_note': 'General and premier cru parcel areas approved by INAO on 3–4 November 1982; current cahier homologated by Décret n° 2011-1803 of 6 December 2011.',
        'style': (
            'Collective premier cru mention of AOC Morey-Saint-Denis covering still red and white wines produced from '
            'any of its 20 classified premier cru climats. Single-climat bottlings may append the climat name; blends '
            'across classified premier cru parcels are labelled Morey-Saint-Denis premier cru.'
        ),
        'grapes': (
            'Parent AOC Morey-Saint-Denis premier cru rules (Décret n° 2011-1803, cahier V): white — Chardonnay B '
            'and Pinot Blanc B; red — Pinot Noir N principal, with Chardonnay B, Pinot Blanc B, and Pinot Gris G '
            'accessory in mixed plantings only (total max 15% per parcel).'
        ),
        'levels': (
            'Collective premier cru tier of AOC Morey-Saint-Denis (Décret n° 2011-1803 of 6 December 2011, JORF '
            '8 December 2011; general and premier cru parcel areas approved 3–4 November 1982; 20 classified climats). '
            'Premier cru minimums: 187 g/l sugar / 11.5% natural alcohol (white), 189 g/l / 11.0% (red); base yield '
            '55 hl/ha white, 48 hl/ha red (ceilings 62 / 56 hl/ha); max 14.0% total alcohol after enrichment; wood '
            'pieces, continuous presses, and irrigation prohibited; min density 9,000 vines/ha; élevage until at '
            'least 15 June after harvest (container temperature ≤25 °C), consumer release from 30 June (ageing before '
            'sale, not a keeping claim).'
        ),
        'area': (
            'Collective delimited premier cru parcel area of AOC Morey-Saint-Denis (20 classified climats) in the '
            'commune of Morey-Saint-Denis, Côte-d’Or, Côte de Nuits, Burgundy.'
        ),
        'hist': (
            'The Morey-Saint-Denis premier cru parcel area (20 classified climats) was approved by INAO on '
            '3–4 November 1982 and is governed by the AOC Morey-Saint-Denis cahier des charges homologated by '
            'Décret n° 2011-1803 of 6 December 2011.'
        ),
        'dates': [
            {'year': 1982, 'event': 'Morey-Saint-Denis premier cru parcel area approved by INAO (3–4 November 1982)'},
            {'year': 2011, 'event': 'AOC Morey-Saint-Denis cahier des charges homologated by Décret n° 2011-1803 (6 December 2011)'},
        ],
        'srcs': [
            _s(
                'https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/7017',
                'Cahier des charges de l’AOC Morey-Saint-Denis (homologué par décret n° 2011-1803 du 6 décembre 2011, JORF 8 décembre 2011)',
                'INAO / Ministère de l’Agriculture, via European Commission eAmbrosia',
            ),
        ],
        'try': [
            {'id': 'fr-morey-saint-denis', 'why': 'Parent village appellation encompassing all 20 premier cru climats'},
            {'id': 'fr-gevrey-chambertin-premier-cru', 'why': 'Immediate northern Côte de Nuits neighbour'},
            {'id': 'fr-chambolle-musigny-premier-cru', 'why': 'Immediate southern Côte de Nuits neighbour'},
        ],
        'aliases': ['Morey-Saint-Denis premier cru', 'Morey-Saint-Denis 1er cru', 'Morey Saint Denis premier cru', 'Morey Saint Denis 1er cru'],
    },
    {
        'id': 'fr-nuits-saint-georges-premier-cru',
        'local': 'Nuits-Saint-Georges premier cru',
        'parent': 'fr-nuits-saint-georges',
        'parent_name': 'Nuits-Saint-Georges',
        'wine': 'Nuits-Saint-Georges premier cru (Côte de Nuits 1er Cru Red & White)',
        'colour': 'Red and white',
        'tmode': 'mix',
        'grape': 'Pinot Noir, Chardonnay',
        'climats': 41,
        'year': 2024,
        'year_note': 'Updated premier cru parcel area approved by INAO on 25 June 2024; current cahier homologated by arrêté of 24 December 2024 (JORF 3 January 2025).',
        'style': (
            'Collective premier cru mention of AOC Nuits-Saint-Georges covering still red and white wines produced '
            'from any of its 41 classified premier cru climats across Nuits-Saint-Georges and Premeaux-Prissey. '
            'Single-climat bottlings may append the climat name; blends across classified premier cru parcels are '
            'labelled Nuits-Saint-Georges premier cru.'
        ),
        'grapes': (
            'Parent AOC Nuits-Saint-Georges premier cru rules (arrêté of 24 December 2024, cahier V): red — Pinot '
            'Noir N principal, with Chardonnay B, Pinot Blanc B and Pinot Gris G accessory (interplanted only, max '
            '15% combined per parcel); white — Chardonnay B and Pinot Blanc B (no shares set, no accessory variety).'
        ),
        'levels': (
            'Collective premier cru tier of AOC Nuits-Saint-Georges (arrêté of 24 December 2024, JORF 3 January 2025, '
            'BO MASA 27 February 2025; premier cru parcel area approved 25 June 2024; 41 classified climats). Premier '
            'cru minimums: 189 g/l sugar / 11.0% natural alcohol (red), 187 g/l / 11.5% (white); base yield 48 hl/ha '
            'red, 55 hl/ha white (ceilings 56 / 62 hl/ha); max 14.0% total alcohol after enrichment; wood pieces, '
            'continuous presses and irrigation prohibited; min density 9,000 vines/ha; élevage until at least 15 June '
            'after harvest, consumer release from 30 June (ageing before sale, not a keeping claim).'
        ),
        'area': (
            'Collective delimited premier cru parcel area of AOC Nuits-Saint-Georges (41 classified climats) across '
            'the communes of Nuits-Saint-Georges and Premeaux-Prissey, Côte-d’Or, Côte de Nuits, Burgundy.'
        ),
        'hist': (
            'The Nuits-Saint-Georges premier cru parcel area (41 classified climats) was re-approved by INAO on '
            '25 June 2024 and is governed by the AOC Nuits-Saint-Georges cahier des charges homologated by arrêté of '
            '24 December 2024 (JORF 3 January 2025).'
        ),
        'dates': [
            {'year': 2024, 'event': 'Premier cru parcel area approved (25 June 2024) and amended cahier homologated (24 December 2024)'},
        ],
        'srcs': [
            _s(
                'https://info.agriculture.gouv.fr/boagri/document_administratif-b1623bde-4ee9-46cb-806e-556ec29a84a4/telechargement',
                'Cahier des charges de l’AOC Nuits-Saint-Georges (homologué par arrêté du 24 décembre 2024, JORF 3 janvier 2025, BO MASA 27 février 2025)',
                'Ministère de l’agriculture, Bulletin officiel (INAO cahier des charges)',
            ),
            _s(
                'https://www.inao.gouv.fr/produit/nuits-saint-georges-rouge-22276',
                'Nuits-Saint-Georges rouge (in French)',
                'INAO',
            ),
        ],
        'try': [
            {'id': 'fr-nuits-saint-georges', 'why': 'Parent village appellation encompassing all 41 premier cru climats'},
            {'id': 'fr-vosne-romanee-premier-cru', 'why': 'Immediate northern Côte de Nuits neighbour'},
            {'id': 'fr-ladoix-premier-cru', 'why': 'Nearby northern Côte de Beaune neighbour to the south'},
        ],
        'aliases': ['Nuits-Saint-Georges premier cru', 'Nuits-Saint-Georges 1er cru', 'Nuits Saint Georges premier cru', 'Nuits Saint Georges 1er cru'],
    },
    {
        'id': 'fr-pernand-vergelesses-premier-cru',
        'local': 'Pernand-Vergelesses premier cru',
        'parent': 'fr-pernand-vergelesses',
        'parent_name': 'Pernand-Vergelesses',
        'wine': 'Pernand-Vergelesses premier cru (Côte de Beaune 1er Cru White & Red)',
        'colour': 'White and red',
        'tmode': 'mix',
        'grape': 'Chardonnay, Pinot Noir',
        'climats': 8,
        'year': 1936,
        'year_note': 'AOC Pernand-Vergelesses recognised 8 December 1936 (cahier X cites 1937); parcel areas approved 5–6 September 2001; cahier Décret n° 2011-1790 of 5 December 2011.',
        'style': (
            'Collective premier cru mention of AOC Pernand-Vergelesses covering still white and red wines produced '
            'from its 8 classified premier cru climats (cahier III designates specific climats as white-only and '
            'others as white or red). Single-climat bottlings may append the climat name; multi-climat blends are '
            'labelled Pernand-Vergelesses premier cru.'
        ),
        'grapes': (
            'Parent AOC Pernand-Vergelesses premier cru rules (Décret n° 2011-1790, cahier V & IX.1a): whites — '
            'Chardonnay B and Pinot Blanc B principal, Pinot Gris G accessory (≤10% encépagement, ≤30% assemblage); '
            'reds — Pinot Noir N principal, Chardonnay B, Pinot Blanc B, and Pinot Gris G accessories in mixed '
            'plantings only (≤15% total per parcel).'
        ),
        'levels': (
            'Collective premier cru tier of AOC Pernand-Vergelesses (AOC recognised 8 December 1936; cahier X cites '
            '1937; parcel areas approved 5–6 September 2001; 8 classified climats; cahier Décret n° 2011-1790 of '
            '5 December 2011): base yield 55 hl/ha white (ceiling 62), 48 hl/ha red (ceiling 56); min sugar 187 g/l '
            '(11.5% potential) white, 189 g/l (11.0%) red; max total alcohol after enrichment 14.0%; élevage until '
            'at least 15 June following harvest (≤25 °C) and consumer release from 30 June (ageing before sale).'
        ),
        'area': (
            'Collective delimited premier cru parcel area of AOC Pernand-Vergelesses (8 classified climats) in the '
            'commune of Pernand-Vergelesses, Côte-d’Or, Côte de Beaune, Burgundy (cahier IV.1).'
        ),
        'hist': (
            'AOC Pernand-Vergelesses was recognised on 8 December 1936, with parcel areas approved on 5–6 September '
            '2001; the current cahier des charges was homologated by Décret n° 2011-1790 of 5 December 2011.'
        ),
        'dates': [
            {'year': 1936, 'event': 'AOC Pernand-Vergelesses recognised (8 December 1936)'},
            {'year': 2001, 'event': 'Pernand-Vergelesses parcel areas approved by INAO (5–6 September 2001)'},
            {'year': 2011, 'event': 'Cahier des charges homologated by Décret n° 2011-1790 (5 December 2011)'},
        ],
        'srcs': [
            _s(
                'https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/5478',
                'Cahier des charges de l’AOC « Pernand-Vergelesses » (décret n° 2011-1790 du 5 décembre 2011, JORF 7 décembre 2011, eAmbrosia attachment 5478)',
                'INAO / Ministère de l’Agriculture, via European Commission eAmbrosia',
            ),
            _s(
                'https://www.legifrance.gouv.fr/jorf/jo/2011/12/07/0283',
                'JORF n° 0283 du 7 décembre 2011 — Décret n° 2011-1790 du 5 décembre 2011 relatif à l’AOC « Pernand-Vergelesses »',
                'Légifrance / Journal officiel',
            ),
        ],
        'try': [
            {'id': 'fr-pernand-vergelesses', 'why': 'Parent village appellation encompassing all 8 premier cru climats'},
            {'id': 'fr-aloxe-corton-premier-cru', 'why': 'Immediate eastern neighbour on the hill of Corton'},
            {'id': 'fr-savigny-les-beaune-premier-cru', 'why': 'Immediate southern Côte de Beaune neighbour'},
        ],
        'aliases': ['Pernand-Vergelesses premier cru', 'Pernand-Vergelesses 1er cru', 'Pernand Vergelesses premier cru', 'Pernand Vergelesses 1er cru'],
    },
    {
        'id': 'fr-pommard-premier-cru',
        'local': 'Pommard premier cru',
        'parent': 'fr-pommard',
        'parent_name': 'Pommard',
        'wine': 'Pommard premier cru (Côte de Beaune 1er Cru Red)',
        'colour': 'Red',
        'tmode': 'red',
        'grape': 'Pinot Noir',
        'climats': 28,
        'year': 1982,
        'year_note': 'General and premier cru parcel areas approved by INAO on 16 September 1982; current cahier homologated by Décret n° 2011-1510 of 10 November 2011.',
        'style': (
            'Collective premier cru mention of AOC Pommard covering still red wines produced from any of its 28 '
            'classified premier cru climats. Single-climat bottlings may append the climat name; blends across '
            'classified premier cru parcels are labelled Pommard premier cru.'
        ),
        'grapes': (
            'Parent AOC Pommard premier cru rules (Décret n° 2011-1510, cahier V): Pinot Noir N principal, with '
            'Chardonnay B, Pinot Blanc B and Pinot Gris G permitted only as interplanted accessory varieties '
            '(mélange de plants), max 15% total per parcel (still red wine only).'
        ),
        'levels': (
            'Collective premier cru tier of AOC Pommard (Décret n° 2011-1510 of 10 November 2011, JORF 15 November '
            '2011; general and premier cru parcel areas approved 16 September 1982; 28 classified climats). Premier '
            'cru minimums: 189 g/l sugar / 11.0% natural alcohol; base yield 48 hl/ha (ceiling 56 hl/ha); max 14.0% '
            'total alcohol after enrichment; wood pieces, continuous presses and irrigation prohibited; min density '
            '9,000 vines/ha; max average parcel load 9,000 kg/ha; élevage until at least 15 June after harvest '
            '(container temperature ≤25 °C), consumer release from 30 June (ageing before sale, not a keeping claim).'
        ),
        'area': (
            'Collective delimited premier cru parcel area of AOC Pommard (28 classified climats) in the single '
            'commune of Pommard, Côte-d’Or, Côte de Beaune, Burgundy.'
        ),
        'hist': (
            'The Pommard premier cru parcel area (28 classified climats) was approved by INAO on 16 September 1982 '
            'and is governed by the AOC Pommard cahier des charges homologated by Décret n° 2011-1510 of 10 November 2011.'
        ),
        'dates': [
            {'year': 1982, 'event': 'Pommard premier cru parcel area approved by INAO (16 September 1982)'},
            {'year': 2011, 'event': 'AOC Pommard cahier des charges homologated by Décret n° 2011-1510 (10 November 2011)'},
        ],
        'srcs': [
            _s(
                'https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/2743',
                'Cahier des charges de l’AOC Pommard (homologué par décret n° 2011-1510 du 10 novembre 2011, JORF 15 novembre 2011)',
                'INAO / Ministère de l’agriculture, via European Commission eAmbrosia',
            ),
            _s(
                'https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000024796207',
                'Décret n° 2011-1510 du 10 novembre 2011 relatif à l’AOC Pommard',
                'Légifrance, République française',
            ),
        ],
        'try': [
            {'id': 'fr-pommard', 'why': 'Parent village appellation encompassing all 28 premier cru climats'},
            {'id': 'fr-beaune-premier-cru', 'why': 'Immediate northern Côte de Beaune neighbour'},
            {'id': 'fr-volnay-premier-cru', 'why': 'Immediate southern Côte de Beaune neighbour'},
        ],
        'aliases': ['Pommard premier cru', 'Pommard 1er cru'],
    },
    {
        'id': 'fr-pouilly-fuisse-premier-cru',
        'local': 'Pouilly-Fuissé premier cru',
        'parent': 'fr-pouilly-fuisse',
        'parent_name': 'Pouilly-Fuissé',
        'wine': 'Pouilly-Fuissé premier cru (Mâconnais 1er Cru White)',
        'colour': 'White',
        'tmode': 'white',
        'grape': 'Chardonnay',
        'climats': 22,
        'year': 2020,
        'year_note': 'Pouilly-Fuissé premier cru parcel area approved by INAO on 14 November 2019; premier cru classification homologated by arrêté of 5 November 2020 (JORF 21 November 2020).',
        'style': (
            'Collective premier cru mention of AOC Pouilly-Fuissé covering still dry white Chardonnay wines produced '
            'from any of its 22 classified premier cru climats across Fuissé, Solutré-Pouilly, Vergisson and Chaintré. '
            'Single-climat bottlings may append the climat name; blends across classified premier cru parcels are '
            'labelled Pouilly-Fuissé premier cru.'
        ),
        'grapes': (
            'Parent AOC Pouilly-Fuissé premier cru rule (arrêté of 5 November 2020, cahier V): 100% Chardonnay B; '
            'no accessory varieties.'
        ),
        'levels': (
            'Collective premier cru tier of AOC Pouilly-Fuissé (arrêté of 5 November 2020, JORF 21 November 2020, '
            'BO agri 26 November 2020; premier cru parcel area approved 14 November 2019; 22 classified climats). '
            'Premier cru minimums: 195 g/l sugar / 12.0% natural alcohol; max average parcel load 9,500 kg/ha; base '
            'yield 56 hl/ha (ceiling 62 hl/ha); max 13.5% total alcohol after enrichment; wood pieces, continuous '
            'presses, and irrigation prohibited; min density 8,000 vines/ha; élevage until at least 1 July after '
            'harvest, consumer release from 15 July (ageing before sale, not a keeping claim).'
        ),
        'area': (
            'Collective delimited premier cru parcel area of AOC Pouilly-Fuissé (22 classified climats) across the '
            'four Mâconnais communes of Chaintré, Fuissé, Solutré-Pouilly and Vergisson, Saône-et-Loire, Burgundy.'
        ),
        'hist': (
            'The Pouilly-Fuissé premier cru parcel area (22 classified climats) was approved by INAO on '
            '14 November 2019 and officially introduced into the AOC cahier des charges by arrêté of 5 November 2020 '
            '(EU standard amendment C 258/21 of 2 July 2021).'
        ),
        'dates': [
            {'year': 2019, 'event': 'Pouilly-Fuissé premier cru parcel area approved by INAO (14 November 2019)'},
            {'year': 2020, 'event': 'Pouilly-Fuissé premier cru tier homologated by arrêté (5 November 2020)'},
        ],
        'srcs': [
            _s(
                'https://www.cavb.fr/wp-content/uploads/2021/11/CDC-Pouilly-Fuisse-V2020-BO-Agri.pdf',
                'Cahier des charges de l’AOC Pouilly-Fuissé (homologué par arrêté du 5 novembre 2020, JORF 21 novembre 2020, BO agri 26 novembre 2020)',
                'Ministère de l’Agriculture / INAO (BO agri text via CAVB)',
            ),
            _s(
                'https://eur-lex.europa.eu/legal-content/FR/TXT/PDF/?from=FI&uri=CELEX:52021XC0702(02)',
                'EU Official Journal C 258/21 (2 July 2021): Standard amendment PDO-FR-A0653-AM01 Pouilly-Fuissé',
                'European Commission, EUR-Lex',
            ),
        ],
        'try': [
            {'id': 'fr-pouilly-fuisse', 'why': 'Parent village appellation encompassing all 22 premier cru climats'},
            {'id': 'fr-pouilly-vinzelles-premier-cru', 'why': 'Adjacent Mâconnais premier cru tier immediately east'},
            {'id': 'fr-pouilly-loche-premier-cru', 'why': 'Adjacent Mâconnais premier cru tier immediately southeast'},
        ],
        'aliases': ['Pouilly-Fuissé premier cru', 'Pouilly-Fuisse premier cru', 'Pouilly-Fuissé 1er cru', 'Pouilly-Fuisse 1er cru'],
    },
    {
        'id': 'fr-pouilly-loche-premier-cru',
        'local': 'Pouilly-Loché premier cru',
        'parent': 'fr-pouilly-loche',
        'parent_name': 'Pouilly-Loché',
        'wine': 'Pouilly-Loché premier cru (Mâconnais 1er Cru White)',
        'colour': 'White',
        'tmode': 'white',
        'grape': 'Chardonnay',
        'climats': 1,
        'year': 2024,
        'year_note': 'AOC Pouilly-Loché recognised 27 April 1940; premier cru parcel area approved 25 June 2024; premier cru tier homologated by arrêté of 18 November 2024 (JORF 21 November 2024).',
        'style': (
            'Premier cru tier of AOC Pouilly-Loché covering still dry white Chardonnay wines from its classified '
            'premier cru parcel area (1 classified climat, Les Mûres) in Loché (commune of Mâcon). Hand-harvested '
            'with chemical weeding prohibited.'
        ),
        'grapes': (
            'Still dry white only (arrêté of 18 November 2024, cahier III & V): Chardonnay B exclusively (100%).'
        ),
        'levels': (
            'Premier cru tier of AOC Pouilly-Loché (AOC 27 April 1940; premier cru parcel area approved 25 June 2024; '
            'cahier arrêté 18 November 2024, JORF 21 November 2024, BO Agri 28 November 2024; 1 classified climat): '
            'yield 58 hl/ha (ceiling 66) vs village 60 (70), parcel load ≤9,500 kg/ha (village 10,500), density '
            '≥8,000 vines/ha, irrigation banned; hand-harvested (4-harvest mechanical transition, XI.3); chemical '
            'weeding banned including biocontrol and 3-year fallow before replanting (VI.2); must sugar ≥195 g/l '
            '(≥12.0% natural; village 178 / 11.0%); max alcohol after enrichment 13.5%; élevage at least until '
            '1 July following harvest (containers ≤25 °C), release from 15 July (minimum before sale, not a keeping duration).'
        ),
        'area': (
            'Delimited premier cru parcel area of AOC Pouilly-Loché in the sole commune of Mâcon (former Loché), '
            'Saône-et-Loire, Mâconnais, Burgundy (cahier IV.1, 2023 code; approved 25 June 2024).'
        ),
        'hist': (
            'AOC Pouilly-Loché was recognised on 27 April 1940; its premier cru parcel area was approved by INAO on '
            '25 June 2024 and introduced into the cahier des charges by arrêté of 18 November 2024 (JORF 21 November 2024).'
        ),
        'dates': [
            {'year': 1940, 'event': 'AOC Pouilly-Loché recognised (27 April 1940)'},
            {'year': 2024, 'event': 'Premier cru parcel area approved (25 June 2024) and homologated by arrêté (18 November 2024)'},
        ],
        'srcs': [
            _s(
                'https://info.agriculture.gouv.fr/boagri/document_administratif-e3cbcf4c-2303-4444-a37e-ec66b3910e6b/telechargement',
                'Cahier des charges de l’AOP « Pouilly-Loché » (arrêté du 18 novembre 2024, JORF 21 novembre 2024, BO Agri 28 novembre 2024)',
                'Ministère de l’Agriculture (BO Agri) / INAO',
            ),
            _s(
                'https://www.legifrance.gouv.fr/jorf/jo/2024/11/21/0275',
                'JORF n°0275 du 21 novembre 2024 (arrêté du 18 novembre 2024 homologuant le cahier des charges « Pouilly-Loché »)',
                'Légifrance / Journal officiel',
            ),
        ],
        'try': [
            {'id': 'fr-pouilly-loche', 'why': 'Parent Mâconnais village appellation'},
            {'id': 'fr-pouilly-vinzelles-premier-cru', 'why': 'Immediate northern sister premier cru tier'},
            {'id': 'fr-pouilly-fuisse-premier-cru', 'why': 'Adjacent Mâconnais premier cru neighbour to the west'},
        ],
        'aliases': ['Pouilly-Loché premier cru', 'Pouilly-Loche premier cru', 'Pouilly-Loché 1er cru', 'Pouilly-Loche 1er cru'],
    },
    {
        'id': 'fr-pouilly-vinzelles-premier-cru',
        'local': 'Pouilly-Vinzelles premier cru',
        'parent': 'fr-pouilly-vinzelles',
        'parent_name': 'Pouilly-Vinzelles',
        'wine': 'Pouilly-Vinzelles premier cru (Mâconnais 1er Cru White)',
        'colour': 'White',
        'tmode': 'white',
        'grape': 'Chardonnay',
        'climats': 3,
        'year': 2024,
        'year_note': 'AOC Pouilly-Vinzelles recognised 27 April 1940; premier cru parcel area approved 25 June 2024; premier cru tier homologated by arrêté of 18 November 2024 (EU PDO-FR-A0936-AM01).',
        'style': (
            'Collective premier cru mention of AOC Pouilly-Vinzelles covering still dry white Chardonnay wines '
            'produced from any of its 3 classified premier cru climats in Vinzelles. Hand-harvested with chemical '
            'weeding prohibited.'
        ),
        'grapes': (
            'Still dry white only (arrêté of 18 November 2024, cahier III & V): Chardonnay B exclusively (100%).'
        ),
        'levels': (
            'Collective premier cru tier of AOC Pouilly-Vinzelles (AOC recognised 27 April 1940; premier cru parcel '
            'area approved 25 June 2024; 3 classified climats; introduced by arrêté 18 November 2024, JORF '
            '20 November 2024; EU PDO-FR-A0936-AM01 C/2025/5776): hand-harvested (4-harvest mechanical transition, '
            'XI.3); chemical weeding banned; yield 58 hl/ha (ceiling 66), parcel load ≤9,500 kg/ha, density '
            '≥8,000 vines/ha; must sugar ≥195 g/l (≥12.0% natural), max total alcohol after enrichment 13.5%; wood '
            'pieces and continuous presses prohibited; élevage until at least 1 July (≤25 °C) and consumer release '
            'from 15 July following harvest (ageing before sale).'
        ),
        'area': (
            'Collective delimited premier cru parcel area of AOC Pouilly-Vinzelles (3 classified climats) in the sole '
            'commune of Vinzelles, Saône-et-Loire, Mâconnais, Burgundy (2023 Official Geographic Code, cahier IV.1).'
        ),
        'hist': (
            'AOC Pouilly-Vinzelles was recognised on 27 April 1940; its premier cru parcel area (3 classified '
            'climats) was approved by INAO on 25 June 2024 and introduced by arrêté of 18 November 2024 '
            '(EU standard amendment C/2025/5776 of 7 August 2025).'
        ),
        'dates': [
            {'year': 1940, 'event': 'AOC Pouilly-Vinzelles recognised (27 April 1940)'},
            {'year': 2024, 'event': 'Premier cru parcel area approved (25 June 2024) and homologated by arrêté (18 November 2024)'},
        ],
        'srcs': [
            _s(
                'https://info.agriculture.gouv.fr/boagri/document_administratif-5a8ac97a-e1f0-44bd-87fd-3e0602b468d2/telechargement',
                'Cahier des charges de l’AOP « Pouilly-Vinzelles » (arrêté du 18 novembre 2024, JORF 20 novembre 2024, BO Agri 28 novembre 2024)',
                'Ministère de l’Agriculture (BO Agri) / INAO',
            ),
            _s(
                'https://eur-lex.europa.eu/eli/C/2025/5776/oj/eng',
                'Communication of approval of a standard amendment, ‘Pouilly-Vinzelles’, PDO-FR-A0936-AM01 (C/2025/5776, 7 August 2025)',
                'European Commission, EUR-Lex',
            ),
        ],
        'try': [
            {'id': 'fr-pouilly-vinzelles', 'why': 'Parent Mâconnais village appellation encompassing all 3 premier cru climats'},
            {'id': 'fr-pouilly-loche-premier-cru', 'why': 'Immediate southern sister premier cru tier'},
            {'id': 'fr-pouilly-fuisse-premier-cru', 'why': 'Adjacent Mâconnais premier cru neighbour to the west'},
        ],
        'aliases': ['Pouilly-Vinzelles premier cru', 'Pouilly-Vinzelles 1er cru', 'Pouilly Vinzelles premier cru', 'Pouilly Vinzelles 1er cru'],
    },
    {
        'id': 'fr-puligny-montrachet-premier-cru',
        'local': 'Puligny-Montrachet premier cru',
        'parent': 'fr-puligny-montrachet',
        'parent_name': 'Puligny-Montrachet',
        'wine': 'Puligny-Montrachet premier cru (Côte de Beaune 1er Cru White & Red)',
        'colour': 'White and red',
        'tmode': 'mix',
        'grape': 'Chardonnay, Pinot Noir',
        'climats': 17,
        'year': 1984,
        'year_note': 'Puligny-Montrachet premier cru parcel area approved by INAO on 17–18 May 1984; current cahier homologated by Décret n° 2011-1298 of 12 October 2011.',
        'style': (
            'Collective premier cru mention of AOC Puligny-Montrachet covering still white and red wines produced '
            'from its 17 classified premier cru climats (cahier III designates specific climats as white-only and '
            'others as white or red). Single-climat bottlings may append the climat name; multi-climat blends are '
            'labelled Puligny-Montrachet premier cru.'
        ),
        'grapes': (
            'Parent AOC Puligny-Montrachet premier cru rules (Décret n° 2011-1298, cahier V): white — Chardonnay B '
            'and Pinot Blanc B; red — Pinot Noir N principal, with Chardonnay B, Pinot Blanc B, and Pinot Gris G '
            'accessory in mixed plantings only (≤15% per parcel).'
        ),
        'levels': (
            'Collective premier cru tier of AOC Puligny-Montrachet (Décret n° 2011-1298 of 12 October 2011, JORF '
            '14 October 2011; premier cru parcel area approved 17–18 May 1984; 17 classified climats). Premier cru '
            'minimums: 187 g/l sugar / 11.5% natural alcohol (white), 189 g/l / 11.0% (red); max load 10,500 kg/ha '
            'white, 9,000 kg/ha red; base yield 55 hl/ha white, 48 hl/ha red (ceilings 62 / 56 hl/ha); max 14.0% '
            'total alcohol after enrichment; wood pieces, continuous presses, and irrigation prohibited; min density '
            '9,000 vines/ha; élevage until at least 15 June after harvest, consumer release from 30 June (ageing '
            'before sale, not a keeping claim).'
        ),
        'area': (
            'Collective delimited premier cru parcel area of AOC Puligny-Montrachet (17 classified climats) in the '
            'commune of Puligny-Montrachet, Côte-d’Or, Côte de Beaune, Burgundy.'
        ),
        'hist': (
            'The Puligny-Montrachet premier cru parcel area (17 classified climats) was approved by INAO on '
            '17–18 May 1984 and is governed by the AOC Puligny-Montrachet cahier des charges homologated by '
            'Décret n° 2011-1298 of 12 October 2011.'
        ),
        'dates': [
            {'year': 1984, 'event': 'Puligny-Montrachet premier cru parcel area approved by INAO (17–18 May 1984)'},
            {'year': 2011, 'event': 'AOC Puligny-Montrachet cahier des charges homologated by Décret n° 2011-1298 (12 October 2011)'},
        ],
        'srcs': [
            _s(
                'https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/4419',
                'Cahier des charges de l’AOC Puligny-Montrachet (homologué par décret n° 2011-1298 du 12 octobre 2011, JORF 14 octobre 2011)',
                'INAO / Ministère de l’Agriculture, via European Commission eAmbrosia',
            ),
        ],
        'try': [
            {'id': 'fr-puligny-montrachet', 'why': 'Parent village appellation encompassing all 17 premier cru climats'},
            {'id': 'fr-meursault-premier-cru', 'why': 'Immediate northern Côte de Beaune neighbour'},
            {'id': 'fr-chassagne-montrachet-premier-cru', 'why': 'Immediate southern Côte de Beaune neighbour'},
        ],
        'aliases': ['Puligny-Montrachet premier cru', 'Puligny-Montrachet 1er cru', 'Puligny Montrachet premier cru', 'Puligny Montrachet 1er cru'],
    },
    {
        'id': 'fr-rully-premier-cru',
        'local': 'Rully premier cru',
        'parent': 'fr-rully',
        'parent_name': 'Rully',
        'wine': 'Rully premier cru (Côte Chalonnaise 1er Cru White & Red)',
        'colour': 'White and red',
        'tmode': 'mix',
        'grape': 'Chardonnay, Pinot Noir',
        'climats': 23,
        'year': 2005,
        'year_note': 'General and premier cru parcel areas approved by INAO on 9–10 November 2005; current cahier homologated by Décret n° 2011-1704 of 30 November 2011.',
        'style': (
            'Collective premier cru mention of AOC Rully covering still white and red wines produced from any of its '
            '23 classified premier cru climats in Côte Chalonnaise. Single-climat bottlings may append the climat '
            'name; blends across classified premier cru parcels are labelled Rully premier cru.'
        ),
        'grapes': (
            'Parent AOC Rully premier cru rules (Décret n° 2011-1704, cahier V): white — Chardonnay B principal, '
            'with Pinot Gris G accessory (interplanted only, max 15% per parcel; no Pinot Blanc); red — Pinot Noir N '
            'principal, with Chardonnay B and Pinot Gris G accessory (interplanted only, max 15% total per parcel; '
            'no Pinot Blanc).'
        ),
        'levels': (
            'Collective premier cru tier of AOC Rully (Décret n° 2011-1704 of 30 November 2011, JORF 2 December 2011; '
            'general and premier cru parcel areas approved 9–10 November 2005; 23 classified climats). Premier cru '
            'minimums: 187 g/l sugar / 11.5% natural alcohol (white), 189 g/l / 11.0% (red); base yield 58 hl/ha '
            'white, 52 hl/ha red (ceilings 62 / 56 hl/ha); max 14.0% total alcohol after enrichment; wood pieces and '
            'continuous presses prohibited; min density 8,000 vines/ha; élevage until at least 1 April after harvest '
            '(container temperature ≤25 °C), consumer release from 15 April (ageing before sale, not a keeping claim).'
        ),
        'area': (
            'Collective delimited premier cru parcel area of AOC Rully (23 classified climats) across the communes '
            'of Rully and Chagny, Saône-et-Loire, Côte Chalonnaise, Burgundy.'
        ),
        'hist': (
            'The Rully premier cru parcel area (23 classified climats) was approved by INAO on 9–10 November 2005 '
            'and is governed by the AOC Rully cahier des charges homologated by Décret n° 2011-1704 of 30 November 2011.'
        ),
        'dates': [
            {'year': 2005, 'event': 'Rully premier cru parcel area approved by INAO (9–10 November 2005)'},
            {'year': 2011, 'event': 'AOC Rully cahier des charges homologated by Décret n° 2011-1704 (30 November 2011)'},
        ],
        'srcs': [
            _s(
                'https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/6352',
                'Cahier des charges de l’AOC Rully (homologué par décret n° 2011-1704 du 30 novembre 2011, JORF 2 décembre 2011)',
                'INAO / Ministère de l’agriculture, via European Commission eAmbrosia',
            ),
        ],
        'try': [
            {'id': 'fr-rully', 'why': 'Parent village appellation encompassing all 23 premier cru climats'},
            {'id': 'fr-mercurey-premier-cru', 'why': 'Immediate southern Côte Chalonnaise neighbour'},
            {'id': 'fr-bouzeron', 'why': 'Immediate northern Côte Chalonnaise Aligoté neighbour'},
        ],
        'aliases': ['Rully premier cru', 'Rully 1er cru'],
    },
    {
        'id': 'fr-saint-aubin-premier-cru',
        'local': 'Saint-Aubin premier cru',
        'parent': 'fr-saint-aubin',
        'parent_name': 'Saint-Aubin',
        'wine': 'Saint-Aubin premier cru (Côte de Beaune 1er Cru White & Red)',
        'colour': 'White and red',
        'tmode': 'mix',
        'grape': 'Chardonnay, Pinot Noir',
        'climats': 30,
        'year': 1977,
        'year_note': 'Saint-Aubin premier cru parcel area approved by INAO on 9–10 February 1977; current cahier homologated by Décret n° 2011-1764 (modified by Décret n° 2013-1111).',
        'style': (
            'Collective premier cru mention of AOC Saint-Aubin covering still white and red wines produced from any '
            'of its 30 classified premier cru climats in the commune of Saint-Aubin. Single-climat bottlings may '
            'append the climat name; blends across classified premier cru parcels are labelled Saint-Aubin premier cru.'
        ),
        'grapes': (
            'Parent AOC Saint-Aubin premier cru rules (Décret n° 2011-1764 / 2013-1111, cahier V): white — Chardonnay '
            'B and Pinot Blanc B (no principal or accessory roles stated); red — Pinot Noir N principal, with '
            'Chardonnay B, Pinot Blanc B and Pinot Gris G accessory (interplanted only, max 15% total per parcel).'
        ),
        'levels': (
            'Collective premier cru tier of AOC Saint-Aubin (Décret n° 2011-1764 of 2 December 2011, modified by '
            'Décret n° 2013-1111 of 2 December 2013; premier cru parcel area approved 9–10 February 1977; 30 '
            'classified climats). Premier cru minimums: 187 g/l sugar / 11.5% natural alcohol (white), 189 g/l / '
            '11.0% (red); base yield 55 hl/ha white, 48 hl/ha red (ceilings 62 / 56 hl/ha); max 14.0% total alcohol '
            'after enrichment; wood pieces and continuous presses prohibited; min density 9,000 vines/ha; élevage '
            'until at least 15 March after harvest (container temperature ≤25 °C), consumer release from 31 March '
            '(ageing before sale, not a keeping claim).'
        ),
        'area': (
            'Collective delimited premier cru parcel area of AOC Saint-Aubin (30 classified climats) in the single '
            'commune of Saint-Aubin, Côte-d’Or, Côte de Beaune, Burgundy.'
        ),
        'hist': (
            'The Saint-Aubin premier cru parcel area (30 classified climats) was approved by INAO on 9–10 February '
            '1977 and is governed by the AOC Saint-Aubin cahier des charges homologated by Décret n° 2011-1764 '
            '(modified by Décret n° 2013-1111 of 2 December 2013).'
        ),
        'dates': [
            {'year': 1977, 'event': 'Saint-Aubin premier cru parcel area approved by INAO (9–10 February 1977)'},
            {'year': 2011, 'event': 'AOC Saint-Aubin cahier des charges homologated by Décret n° 2011-1764 (amended 2013)'},
        ],
        'srcs': [
            _s(
                'https://info.agriculture.gouv.fr/boagri/document_administratif-ebbf3fef-7ba9-449c-bbeb-75e54f694efb/telechargement',
                'Cahier des charges de l’AOC Saint-Aubin (homologué par décret n° 2011-1764 du 2 décembre 2011, modifié par décret n° 2013-1111 du 2 décembre 2013, JORF 5 décembre 2013, BO MAAF n° 49 du 6 décembre 2013)',
                'Ministère de l’agriculture, Bulletin officiel (INAO cahier des charges)',
            ),
            _s(
                'https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000024924115',
                'Décret n° 2011-1764 du 2 décembre 2011 relatif à l’AOC Saint-Aubin (NOR AGRT1122633D, modifié par décret n° 2013-1111 du 2 décembre 2013)',
                'Légifrance, République française',
            ),
        ],
        'try': [
            {'id': 'fr-saint-aubin', 'why': 'Parent village appellation encompassing all 30 premier cru climats'},
            {'id': 'fr-chassagne-montrachet-premier-cru', 'why': 'Immediate eastern Côte de Beaune neighbour'},
            {'id': 'fr-puligny-montrachet-premier-cru', 'why': 'Immediate northeastern Côte de Beaune neighbour'},
        ],
        'aliases': ['Saint-Aubin premier cru', 'Saint-Aubin 1er cru', 'Saint Aubin premier cru', 'Saint Aubin 1er cru'],
    },
    {
        'id': 'fr-santenay-premier-cru',
        'local': 'Santenay premier cru',
        'parent': 'fr-santenay',
        'parent_name': 'Santenay',
        'wine': 'Santenay premier cru (Côte de Beaune 1er Cru Red & White)',
        'colour': 'Red and white',
        'tmode': 'mix',
        'grape': 'Pinot Noir, Chardonnay',
        'climats': 12,
        'year': 1984,
        'year_note': 'Santenay premier cru parcel area approved by INAO on 20 September 1984; current cahier homologated by Décret n° 2011-1765 of 2 December 2011.',
        'style': (
            'Collective premier cru mention of AOC Santenay covering still red and white wines produced from any of '
            'its 12 classified premier cru climats across Santenay and Remigny. Single-climat bottlings may append '
            'the climat name; blends across classified premier cru parcels are labelled Santenay premier cru.'
        ),
        'grapes': (
            'Parent AOC Santenay premier cru rules (Décret n° 2011-1765, cahier V): white — Chardonnay B and Pinot '
            'Blanc B; red — Pinot Noir N principal, with Chardonnay B, Pinot Blanc B, and Pinot Gris G accessory in '
            'mixed plantings only (≤15% total per parcel).'
        ),
        'levels': (
            'Collective premier cru tier of AOC Santenay (Décret n° 2011-1765 of 2 December 2011, JORF 6 December '
            '2011; premier cru parcel area approved 20 September 1984; 12 classified climats). Premier cru minimums: '
            '187 g/l sugar / 11.5% natural alcohol (white), 189 g/l / 11.0% (red); base yield 55 hl/ha white, 48 hl/ha '
            'red (ceilings 62 / 56 hl/ha); max 14.0% total alcohol after enrichment; wood pieces, continuous presses, '
            'and irrigation prohibited; min density 9,000 vines/ha; élevage until at least 15 March after harvest '
            '(≤25 °C), consumer release from 31 March (ageing before sale, not a keeping claim).'
        ),
        'area': (
            'Collective delimited premier cru parcel area of AOC Santenay (12 classified climats) across the communes '
            'of Santenay (Côte-d’Or) and Remigny (Saône-et-Loire), southern Côte de Beaune, Burgundy.'
        ),
        'hist': (
            'The Santenay premier cru parcel area (12 classified climats) was approved by INAO on 20 September 1984 '
            'and is governed by the AOC Santenay cahier des charges homologated by Décret n° 2011-1765 of 2 December 2011.'
        ),
        'dates': [
            {'year': 1984, 'event': 'Santenay premier cru parcel area approved by INAO (20 September 1984)'},
            {'year': 2011, 'event': 'AOC Santenay cahier des charges homologated by Décret n° 2011-1765 (2 December 2011)'},
        ],
        'srcs': [
            _s(
                'https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/4582',
                'Cahier des charges de l’AOC Santenay (homologué par décret n° 2011-1765 du 2 décembre 2011, JORF 6 décembre 2011, PDO-FR-A0589)',
                'INAO / Ministère de l’Agriculture, via European Commission eAmbrosia',
            ),
            _s(
                'https://www.inao.gouv.fr/node/587',
                'Fiche produit INAO : Santenay (12 lieux-dits classés premier cru, communes de Santenay et Remigny)',
                'Institut national de l’origine et de la qualité (INAO)',
            ),
        ],
        'try': [
            {'id': 'fr-santenay', 'why': 'Parent village appellation encompassing all 12 premier cru climats'},
            {'id': 'fr-chassagne-montrachet-premier-cru', 'why': 'Immediate northern Côte de Beaune neighbour'},
            {'id': 'fr-maranges-premier-cru', 'why': 'Immediate southern Côte de Beaune neighbour'},
        ],
        'aliases': ['Santenay premier cru', 'Santenay 1er cru'],
    },
    {
        'id': 'fr-savigny-les-beaune-premier-cru',
        'local': 'Savigny-lès-Beaune premier cru',
        'parent': 'fr-savigny-les-beaune',
        'parent_name': 'Savigny-lès-Beaune',
        'wine': 'Savigny-lès-Beaune premier cru (Côte de Beaune 1er Cru Red & White)',
        'colour': 'Red and white',
        'tmode': 'mix',
        'grape': 'Pinot Noir, Chardonnay',
        'climats': 22,
        'year': 1985,
        'year_note': 'General and premier cru parcel areas approved by INAO on 14 February 1985; current cahier homologated by Décret n° 2011-1792 of 5 December 2011.',
        'style': (
            'Collective premier cru mention of AOC Savigny-lès-Beaune covering still red and white wines produced '
            'from any of its 22 classified premier cru climats. Single-climat bottlings may append the climat name; '
            'blends across classified premier cru parcels are labelled Savigny-lès-Beaune premier cru.'
        ),
        'grapes': (
            'Parent AOC Savigny-lès-Beaune premier cru rules (Décret n° 2011-1792, cahier V): white — Chardonnay B '
            'and Pinot Blanc B (no principal/accessory split stated); red — Pinot Noir N principal, with Chardonnay B, '
            'Pinot Blanc B, and Pinot Gris G accessory (interplanted only, total max 15% per parcel).'
        ),
        'levels': (
            'Collective premier cru tier of AOC Savigny-lès-Beaune (Décret n° 2011-1792 of 5 December 2011, JORF '
            '7 December 2011; general and premier cru parcel areas approved 14 February 1985; 22 classified climats). '
            'Premier cru minimums: 187 g/l sugar / 11.5% natural alcohol (white), 189 g/l / 11.0% (red); base yield '
            '55 hl/ha white, 48 hl/ha red (ceilings 62 / 56 hl/ha); max 14.0% total alcohol after enrichment; wood '
            'pieces and continuous presses prohibited; min density 9,000 vines/ha; élevage until at least 15 April '
            '(white) or 15 May (red) after harvest (container temperature ≤25 °C), consumer release from 30 April '
            '(white) or 31 May (red) (ageing before sale, not a keeping claim).'
        ),
        'area': (
            'Collective delimited premier cru parcel area of AOC Savigny-lès-Beaune (22 classified climats) in the '
            'commune of Savigny-lès-Beaune, Côte-d’Or, Côte de Beaune, Burgundy.'
        ),
        'hist': (
            'The Savigny-lès-Beaune premier cru parcel area (22 classified climats) was approved by INAO on '
            '14 February 1985 and is governed by the AOC Savigny-lès-Beaune cahier des charges homologated by '
            'Décret n° 2011-1792 of 5 December 2011.'
        ),
        'dates': [
            {'year': 1985, 'event': 'Savigny-lès-Beaune premier cru parcel area approved by INAO (14 February 1985)'},
            {'year': 2011, 'event': 'AOC Savigny-lès-Beaune cahier des charges homologated by Décret n° 2011-1792 (5 December 2011)'},
        ],
        'srcs': [
            _s(
                'https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/5370',
                'Cahier des charges de l’AOC Savigny-lès-Beaune (homologué par décret n° 2011-1792 du 5 décembre 2011, JORF 7 décembre 2011)',
                'INAO / Ministère de l’agriculture, via European Commission eAmbrosia',
            ),
            _s(
                'https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000024926335/2011-12-07',
                'Décret n° 2011-1792 du 5 décembre 2011 homologuant le cahier des charges de l’AOC Savigny-lès-Beaune (JORF 7 décembre 2011)',
                'Légifrance, République française',
            ),
        ],
        'try': [
            {'id': 'fr-savigny-les-beaune', 'why': 'Parent village appellation encompassing all 22 premier cru climats'},
            {'id': 'fr-beaune-premier-cru', 'why': 'Immediate southern Côte de Beaune neighbour'},
            {'id': 'fr-pernand-vergelesses-premier-cru', 'why': 'Immediate northern Côte de Beaune neighbour'},
        ],
        'aliases': ['Savigny-lès-Beaune premier cru', 'Savigny-les-Beaune premier cru', 'Savigny-lès-Beaune 1er cru', 'Savigny-les-Beaune 1er cru'],
    },
    {
        'id': 'fr-volnay-premier-cru',
        'local': 'Volnay premier cru',
        'parent': 'fr-volnay',
        'parent_name': 'Volnay',
        'wine': 'Volnay premier cru (Côte de Beaune 1er Cru Red)',
        'colour': 'Red',
        'tmode': 'red',
        'grape': 'Pinot Noir',
        'climats': 29,
        'year': 1984,
        'year_note': 'Volnay premier cru parcel area approved by INAO on 20 September 1984 and 9–10 November 2005; current cahier homologated by arrêté of 20 February 2026 (BO AGRI 5 March 2026).',
        'style': (
            'Collective premier cru mention of AOC Volnay covering still red wines produced from any of its 29 '
            'classified premier cru climats across Volnay and Meursault (including Santenots). Single-climat '
            'bottlings may append the climat name; blends across classified premier cru parcels are labelled Volnay premier cru.'
        ),
        'grapes': (
            'Parent AOC Volnay premier cru rules (arrêté of 20 February 2026, cahier V): Pinot Noir N principal, with '
            'Chardonnay B, Pinot Blanc B and Pinot Gris G permitted only as interplanted accessory varieties '
            '(mélange de plants), max 15% total per parcel (still red wine only).'
        ),
        'levels': (
            'Collective premier cru tier of AOC Volnay (arrêté of 20 February 2026, JORF 25 February 2026, BO AGRI '
            '5 March 2026; premier cru parcel area approved 20 September 1984 and 9–10 November 2005; 29 classified '
            'climats). Premier cru minimums: 189 g/l sugar / 11.0% natural alcohol; base yield 48 hl/ha (ceiling '
            '56 hl/ha); max 14.0% total alcohol after enrichment; wood pieces, continuous presses, irrigation and '
            'chemical weeding (including biocontrol) prohibited in premier cru parcels; min density 9,000 vines/ha; '
            'élevage until at least 15 June after harvest (container temperature ≤25 °C), consumer release from '
            '30 June (ageing before sale, not a keeping claim).'
        ),
        'area': (
            'Collective delimited premier cru parcel area of AOC Volnay (29 classified climats) across the communes '
            'of Volnay and Meursault, Côte-d’Or, Côte de Beaune, Burgundy.'
        ),
        'hist': (
            'The Volnay premier cru parcel area (29 classified climats) was approved by INAO on 20 September 1984 '
            '(updated 9–10 November 2005) and is governed by the AOC Volnay cahier des charges homologated by '
            'arrêté of 20 February 2026.'
        ),
        'dates': [
            {'year': 1984, 'event': 'Volnay premier cru parcel area approved by INAO (20 September 1984; updated 2005)'},
            {'year': 2026, 'event': 'Amended AOC Volnay cahier des charges homologated by arrêté (20 February 2026)'},
        ],
        'srcs': [
            _s(
                'https://info.agriculture.gouv.fr/boagri/document_administratif-3c0ee7f6-d1d2-4a6f-b5ef-592027ddaf01/telechargement',
                'Cahier des charges de l’AOC Volnay (homologué par arrêté du 20 février 2026, JORF 25 février 2026, BO AGRI 5 mars 2026)',
                'Ministère de l’agriculture, Bulletin officiel (INAO cahier des charges)',
            ),
            _s(
                'https://www.inao.gouv.fr/produit/volnay-24736',
                'Volnay (in French)',
                'INAO',
            ),
        ],
        'try': [
            {'id': 'fr-volnay', 'why': 'Parent village appellation encompassing all 29 premier cru climats'},
            {'id': 'fr-pommard-premier-cru', 'why': 'Immediate northern Côte de Beaune neighbour'},
            {'id': 'fr-meursault-premier-cru', 'why': 'Immediate southern Côte de Beaune neighbour'},
        ],
        'aliases': ['Volnay premier cru', 'Volnay 1er cru'],
    },
    {
        'id': 'fr-vosne-romanee-premier-cru',
        'local': 'Vosne-Romanée premier cru',
        'parent': 'fr-vosne-romanee',
        'parent_name': 'Vosne-Romanée',
        'wine': 'Vosne-Romanée premier cru (Côte de Nuits 1er Cru Red)',
        'colour': 'Red',
        'tmode': 'red',
        'grape': 'Pinot Noir',
        'climats': 14,
        'year': 1988,
        'year_note': 'Parcel approvals 1988 and 11 September 2024; current cahier homologated by arrêté of 24 December 2024 (JORF 1 January 2025, BO Agri 27 March 2025).',
        'style': (
            'Collective premier cru mention of AOC Vosne-Romanée covering still red wines produced from any of its '
            '14 classified premier cru climats across Vosne-Romanée and Flagey-Echézeaux. Single-climat bottlings '
            'may append the climat name; blends across classified premier cru parcels are labelled Vosne-Romanée premier cru.'
        ),
        'grapes': (
            'Parent AOC Vosne-Romanée premier cru rules (arrêté of 24 December 2024, cahier V): Pinot Noir N '
            'principal; Chardonnay B, Pinot Blanc B, and Pinot Gris G accessory in mixed plantings only (≤15% per parcel).'
        ),
        'levels': (
            'Collective premier cru tier of AOC Vosne-Romanée (still red only under cahier III; arrêté of 24 December '
            '2024, JORF 1 January 2025, BO Agri 27 March 2025; parcel approvals 1988 / 11 September 2024; 14 '
            'classified climats). Premier cru minimums: 189 g/l sugar / 11.0% natural alcohol; base yield 48 hl/ha '
            '(ceiling 56 hl/ha); max 14.0% total alcohol after enrichment; wood pieces, continuous presses, and '
            'irrigation prohibited; min density 9,000 vines/ha; élevage until at least 15 June after harvest '
            '(≤25 °C), consumer release from 30 June (ageing before sale, not a keeping claim).'
        ),
        'area': (
            'Collective delimited premier cru parcel area of AOC Vosne-Romanée (14 classified climats) across the '
            'communes of Vosne-Romanée and Flagey-Echézeaux, Côte-d’Or, Côte de Nuits, Burgundy.'
        ),
        'hist': (
            'The Vosne-Romanée premier cru parcel area (14 classified climats) was approved in 1988 (re-approved '
            '11 September 2024) and is governed by the AOC Vosne-Romanée cahier des charges homologated by arrêté of '
            '24 December 2024 (JORF 1 January 2025).'
        ),
        'dates': [
            {'year': 1988, 'event': 'Vosne-Romanée premier cru parcel area approved by INAO (1988)'},
            {'year': 2024, 'event': 'Parcel area updated (11 September 2024) and amended cahier homologated (24 December 2024)'},
        ],
        'srcs': [
            _s(
                'https://info.agriculture.gouv.fr/boagri/document_administratif-aa3dec41-6530-42d2-b806-f02074478fba/telechargement',
                'Cahier des charges de l’AOC Vosne-Romanée (homologué par arrêté du 24 décembre 2024, JORF 1er janvier 2025, BO Agri 27 mars 2025)',
                'Ministère de l’Agriculture / INAO, Bulletin officiel (BO Agri)',
            ),
        ],
        'try': [
            {'id': 'fr-vosne-romanee', 'why': 'Parent village appellation encompassing all 14 premier cru climats'},
            {'id': 'fr-nuits-saint-georges-premier-cru', 'why': 'Immediate southern Côte de Nuits neighbour'},
            {'id': 'fr-vougeot-premier-cru', 'why': 'Immediate northern Côte de Nuits neighbour'},
        ],
        'aliases': ['Vosne-Romanée premier cru', 'Vosne-Romanee premier cru', 'Vosne-Romanée 1er cru', 'Vosne-Romanee 1er cru'],
    },
    {
        'id': 'fr-vougeot-premier-cru',
        'local': 'Vougeot premier cru',
        'parent': 'fr-vougeot',
        'parent_name': 'Vougeot',
        'wine': 'Vougeot premier cru (Côte de Nuits 1er Cru Red & White)',
        'colour': 'Red and white',
        'tmode': 'mix',
        'grape': 'Pinot Noir, Chardonnay, Pinot Blanc',
        'climats': 4,
        'year': 1943,
        'year_note': 'AOC Vougeot recognised 8 December 1936; premier cru list 1943; parcel areas approved 1–2 June 1988; cahier Décret n° 2011-1456 of 4 November 2011.',
        'style': (
            'Collective premier cru mention of AOC Vougeot covering still red and white wines produced from any of '
            'its 4 classified premier cru climats in the commune of Vougeot (separate from Grand Cru AOC Clos de '
            'Vougeot). Single-climat bottlings may append the climat name; blends across classified premier cru '
            'parcels are labelled Vougeot premier cru.'
        ),
        'grapes': (
            'Parent AOC Vougeot premier cru rules (Décret n° 2011-1456, cahier V): white — Chardonnay B and Pinot '
            'Blanc B; red — Pinot Noir N principal, with accessory Chardonnay B, Pinot Blanc B and Pinot Gris G '
            'permitted only interplanted in the vines, ≤15% in total per parcel.'
        ),
        'levels': (
            'Collective premier cru tier of AOC Vougeot (AOC recognised 8 December 1936 per cahier I — cahier X '
            'notes 11 September 1936; premier cru list 1943; 4 classified climats; parcel areas approved 1–2 June '
            '1988; cahier Décret n° 2011-1456 of 4 November 2011, JORF 8 November 2011): yield white 55 hl/ha '
            '(ceiling 62), red 48 (ceiling 56); density ≥9,000 vines/ha, irrigation prohibited; must sugar white '
            '187 g/l (11.5% natural), red 189 g/l (11.0% natural); max total alcohol after enrichment 14.0%; '
            'finished sugar red ≤2 g/l, white ≤3 g/l (≤4 g/l if total acidity ≥55.10 meq/l); élevage until at least '
            '15 June (≤25 °C) and consumer release from 30 June following harvest (ageing before sale).'
        ),
        'area': (
            'Collective delimited premier cru parcel area of AOC Vougeot (4 classified climats) in the sole commune '
            'of Vougeot, Côte-d’Or, Côte de Nuits, Burgundy, adjoining Grand Cru AOC Clos de Vougeot.'
        ),
        'hist': (
            'AOC Vougeot was recognised on 8 December 1936, with its premier cru list established in 1943 and parcel '
            'areas approved on 1–2 June 1988; the current cahier des charges was homologated by Décret n° 2011-1456 '
            'of 4 November 2011.'
        ),
        'dates': [
            {'year': 1936, 'event': 'AOC Vougeot recognised (8 December 1936)'},
            {'year': 1943, 'event': 'Vougeot premier cru list established (1943)'},
            {'year': 1988, 'event': 'Vougeot premier cru parcel area approved by INAO (1–2 June 1988)'},
            {'year': 2011, 'event': 'Cahier des charges homologated by Décret n° 2011-1456 (4 November 2011)'},
        ],
        'srcs': [
            _s(
                'https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/2699',
                'Cahier des charges de l’AOC « Vougeot » (décret n° 2011-1456 du 4 novembre 2011, JORF 8 novembre 2011, PDO-FR-A0176)',
                'INAO / Ministère de l’Agriculture, via European Commission eAmbrosia',
            ),
            _s(
                'https://www.legifrance.gouv.fr/jorf/jo/2011/11/08/0259',
                'JORF n° 0259 du 8 novembre 2011 — Décret n° 2011-1456 du 4 novembre 2011 relatif à l’AOC « Vougeot »',
                'Légifrance / Journal officiel',
            ),
        ],
        'try': [
            {'id': 'fr-vougeot', 'why': 'Parent village appellation encompassing all 4 premier cru climats'},
            {'id': 'fr-clos-de-vougeot', 'why': 'Adjoining walled red-only Grand Cru in Vougeot'},
            {'id': 'fr-vosne-romanee-premier-cru', 'why': 'Immediate southern Côte de Nuits neighbour'},
        ],
        'aliases': ['Vougeot premier cru', 'Vougeot 1er cru'],
    },
]


def apply_fr_1er2():
    sp = ROOT / 'data/web/search.json'
    sj = json.loads(sp.read_text('utf8'))
    by_s = {(x['k'], x['id']): x for x in sj}

    rp = ROOT / 'data/web/regions.json'
    rj = json.loads(rp.read_text('utf8'))
    by_r = {x['id']: x for x in rj}

    for row in FR_1ER2:
        rid = row['id']
        p = ROOT / f'data/regions/{rid}.json'
        d = json.loads(p.read_text('utf8'))

        if 'classification' in d and isinstance(d['classification'], dict):
            d['classification']['year_created'] = {
                'value': row['year'],
                'note': row['year_note'],
            }
            _n = row['climats']
            _pl = '' if _n == 1 else 's'
            d['classification']['national_tier'] = 'Collective premier cru tier'
            d['classification']['status_note'] = f"Collective premier cru tier within AOC {row['parent_name']}"
            d['classification']['tier_note'] = (
                f"Collective premier cru tier for AOC {row['parent_name']} (encompassing its {_n} classified "
                f"premier cru climat{_pl}, not a single climat); legally governed by the AOC cahier des charges."
            )

        d['history'] = {
            'text': row['hist'],
            'key_dates': row['dates'],
            'sources': row['srcs'],
        }
        p.write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')

        if rid in by_r:
            by_r[rid]['nt'] = 'Collective premier cru tier'

        if ('region', rid) in by_s:
            se = by_s['region', rid]
            se['s'] = 'Collective premier cru tier · France'
            norms = list(se.get('n', []))
            for a in row['aliases']:
                na = b11.norm(a)
                if na not in norms:
                    norms.append(na)
            se['n'] = norms

    rp.write_text(json.dumps(rj, ensure_ascii=False, separators=(',', ':')), 'utf8')
    sp.write_text(json.dumps(sj, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    apply_fr_1er2()
    print(f'{len(FR_1ER2)} Burgundy Premier Cru umbrella layers (M–V) updated (ALL 31/31 COMPLETE)')
