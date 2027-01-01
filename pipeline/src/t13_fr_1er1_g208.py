"""Tier 13, France Burgundy Premier Cru Umbrella Layers I (A–M),
group 208 (1 Jan 2027): +16 curated guides (2,510 curated total).

Covers the 16 A–M collective Burgundy AOC "premier cru" umbrella parcel layers
from INAO's Délimitation Parcellaire des AOC Viticoles:
  Aloxe-Corton premier cru, Auxey-Duresses premier cru, Beaune premier cru,
  Blagny premier cru, Chablis premier cru, Chambolle-Musigny premier cru,
  Chassagne-Montrachet premier cru, Fixin premier cru,
  Gevrey-Chambertin premier cru, Givry premier cru, Ladoix premier cru,
  Maranges premier cru, Mercurey premier cru, Meursault premier cru,
  Montagny premier cru, Monthélie premier cru.

Sources (official INAO cahiers des charges, Légifrance, BO Agri, eAmbrosia; accessed 2027-01-01).
Run before build_curated.py. Safe to run again: idempotent.
"""
import json

from batch9_usa import ROOT
import batch11_spain_italy as b11

ACC = '2027-01-01'


def _s(url, title, publisher):
    return {'url': url, 'title': title, 'publisher': publisher, 'accessed': ACC, 'tier': 'official'}


FR_1ER1 = [
    {
        'id': 'fr-aloxe-corton-premier-cru',
        'local': 'Aloxe-Corton premier cru',
        'parent': 'fr-aloxe-corton',
        'parent_name': 'Aloxe-Corton',
        'wine': 'Aloxe-Corton premier cru (Côte de Beaune 1er Cru Red & White)',
        'colour': 'Red and white',
        'tmode': 'mix',
        'grape': 'Pinot Noir, Chardonnay',
        'subregion': 'Côte de Beaune, Côte-d’Or, Burgundy',
        'climats': 14,
        'year': 1982,
        'year_note': 'Premier cru parcel area approved by INAO on 18 February 1982; current cahier homologated by Décret n° 2011-1369 of 24 October 2011.',
        'style': (
            'Collective premier cru mention of AOC Aloxe-Corton covering wines produced from any of its 14 classified '
            'premier cru climats (still red or white under cahier III). Wines from a single climat may append the climat '
            'name; blends across classified premier cru parcels are labelled simply Aloxe-Corton premier cru.'
        ),
        'grapes': (
            'Parent AOC Aloxe-Corton premier cru rules (Décret n° 2011-1369, cahier V & IX): red — Pinot Noir N '
            'principal, Chardonnay B, Pinot Blanc B, and Pinot Gris G accessory in mixed plantings only (≤15% per '
            'parcel); white — Chardonnay B principal, Pinot Blanc B accessory (≤10% encépagement, ≤30% blend).'
        ),
        'levels': (
            'Collective premier cru tier of AOC Aloxe-Corton (Décret n° 2011-1369 of 24 October 2011, JORF 27 October '
            '2011; premier cru parcel area approved 18 February 1982; 14 classified climats). Premier cru minimums: '
            '187 g/l sugar / 11.5% natural alcohol (white), 189 g/l / 11.0% (red); base yield 55 hl/ha white, 48 hl/ha '
            'red (ceilings 62 / 56 hl/ha); max 14.0% total alcohol after enrichment; wood pieces, continuous presses, '
            'and irrigation prohibited; min density 9,000 vines/ha; élevage until at least 15 June after harvest '
            '(≤25 °C), consumer release from 30 June (ageing before sale, not a keeping claim).'
        ),
        'area': (
            'Collective delimited premier cru parcel area of AOC Aloxe-Corton (14 classified climats) in Côte-d’Or, '
            'Côte de Beaune, Burgundy (geographic area covers Aloxe-Corton, Ladoix-Serrigny, and Pernand-Vergelesses).'
        ),
        'hist': (
            'The Aloxe-Corton premier cru parcel area (14 classified climats) was approved by INAO on 18 February 1982 '
            'and is governed by the AOC Aloxe-Corton cahier des charges homologated by Décret n° 2011-1369 of 24 October 2011.'
        ),
        'dates': [
            {'year': 1982, 'event': 'Aloxe-Corton premier cru parcel area approved by INAO (18 February 1982)'},
            {'year': 2011, 'event': 'AOC Aloxe-Corton cahier des charges homologated by Décret n° 2011-1369 (24 October 2011)'},
        ],
        'srcs': [
            _s(
                'https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/6074',
                'Cahier des charges de l’AOC Aloxe-Corton (homologué par décret n° 2011-1369 du 24 octobre 2011, JORF 27 octobre 2011)',
                'INAO / Ministère de l’Agriculture, via European Commission eAmbrosia',
            ),
        ],
        'try': [
            {'id': 'fr-aloxe-corton', 'why': 'Parent village appellation encompassing all 14 premier cru climats'},
            {'id': 'fr-corton', 'why': 'Grand Cru on the same hill above Aloxe-Corton'},
            {'id': 'fr-ladoix-premier-cru', 'why': 'Adjoining Côte de Beaune premier cru tier immediately northeast'},
        ],
        'aliases': ['Aloxe-Corton premier cru', 'Aloxe-Corton 1er cru', 'Aloxe Corton premier cru', 'Aloxe Corton 1er cru'],
    },
    {
        'id': 'fr-auxey-duresses-premier-cru',
        'local': 'Auxey-Duresses premier cru',
        'parent': 'fr-auxey-duresses',
        'parent_name': 'Auxey-Duresses',
        'wine': 'Auxey-Duresses premier cru (Côte de Beaune 1er Cru Red & White)',
        'colour': 'Red and white',
        'tmode': 'mix',
        'grape': 'Pinot Noir, Chardonnay',
        'subregion': 'Côte de Beaune, Côte-d’Or, Burgundy',
        'climats': 9,
        'year': 1943,
        'year_note': 'AOC Auxey-Duresses recognised 31 July 1937; first premier cru list 1943; parcel areas approved 4–5 November 1981; cahier Décret n° 2011-1776 of 5 December 2011.',
        'style': (
            'Collective premier cru mention of AOC Auxey-Duresses covering wines produced from any of its 9 classified '
            'premier cru climats (still red or white under cahier III). Single-climat bottlings may append the climat '
            'name; blends across classified premier cru parcels are labelled Auxey-Duresses premier cru.'
        ),
        'grapes': (
            'Parent AOC Auxey-Duresses premier cru rules (Décret n° 2011-1776, cahier V): whites — Chardonnay B and '
            'Pinot Blanc B; reds — Pinot Noir N principal, Chardonnay B, Pinot Blanc B, and Pinot Gris G accessories '
            'in mixed plantings only (≤15% total per parcel).'
        ),
        'levels': (
            'Collective premier cru tier of AOC Auxey-Duresses (AOC recognised 31 July 1937; first premier cru list '
            '1943; parcel areas approved 4–5 November 1981; 9 classified climats; cahier Décret n° 2011-1776 of '
            '5 December 2011): base yield 55 hl/ha white (ceiling 62), 48 hl/ha red (ceiling 56); min sugar 187 g/l '
            '(11.5% potential) white, 189 g/l (11.0%) red; max total alcohol after enrichment 14.0%; élevage until '
            'at least 15 June following harvest (≤25 °C) and consumer release from 30 June (ageing before sale).'
        ),
        'area': (
            'Collective delimited premier cru parcel area of AOC Auxey-Duresses (9 classified climats) in the commune '
            'of Auxey-Duresses, Côte-d’Or, Côte de Beaune, Burgundy (cahier IV.1).'
        ),
        'hist': (
            'AOC Auxey-Duresses was recognised on 31 July 1937, with its first premier cru list established in 1943 '
            'and parcel areas approved on 4–5 November 1981; the current cahier des charges was homologated by '
            'Décret n° 2011-1776 of 5 December 2011.'
        ),
        'dates': [
            {'year': 1937, 'event': 'AOC Auxey-Duresses recognised (31 July 1937)'},
            {'year': 1943, 'event': 'First Auxey-Duresses premier cru list established (1943)'},
            {'year': 1981, 'event': 'Auxey-Duresses parcel areas approved by INAO (4–5 November 1981)'},
            {'year': 2011, 'event': 'Cahier des charges homologated by Décret n° 2011-1776 (5 December 2011)'},
        ],
        'srcs': [
            _s(
                'https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/5441',
                'Cahier des charges de l’AOC « Auxey-Duresses » (décret n° 2011-1776 du 5 décembre 2011, JORF 7 décembre 2011, eAmbrosia attachment 5441)',
                'INAO / Ministère de l’Agriculture, via European Commission eAmbrosia',
            ),
            _s(
                'https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000024926335/2011-12-07',
                'Décret n° 2011-1776 du 5 décembre 2011 relatif à l’AOC « Auxey-Duresses » (JORF n° 0283 du 7 décembre 2011)',
                'Légifrance / Journal officiel',
            ),
        ],
        'try': [
            {'id': 'fr-auxey-duresses', 'why': 'Parent village appellation encompassing all 9 premier cru climats'},
            {'id': 'fr-meursault-premier-cru', 'why': 'Immediate eastern Côte de Beaune neighbour'},
            {'id': 'fr-monthelie-premier-cru', 'why': 'Adjoining Côte de Beaune premier cru tier'},
        ],
        'aliases': ['Auxey-Duresses premier cru', 'Auxey-Duresses 1er cru', 'Auxey Duresses premier cru', 'Auxey Duresses 1er cru'],
    },
    {
        'id': 'fr-beaune-premier-cru',
        'local': 'Beaune premier cru',
        'parent': 'fr-beaune',
        'parent_name': 'Beaune',
        'wine': 'Beaune premier cru (Côte de Beaune 1er Cru Red & White)',
        'colour': 'Red and white',
        'tmode': 'mix',
        'grape': 'Pinot Noir, Chardonnay',
        'subregion': 'Côte de Beaune, Côte-d’Or, Burgundy',
        'climats': 42,
        'year': 1987,
        'year_note': 'Beaune premier cru parcel area approved by INAO on 24–25 June 1987; current cahier homologated by Décret n° 2011-1751 of 2 December 2011.',
        'style': (
            'Collective premier cru mention of AOC Beaune covering wines produced from any of its 42 classified '
            'premier cru climats (still red or white under cahier III). Wines from a single climat may append the '
            'climat name; blends across classified premier cru parcels are labelled Beaune premier cru.'
        ),
        'grapes': (
            'Parent AOC Beaune premier cru rules (Décret n° 2011-1751, cahier V): red — Pinot Noir N principal, with '
            'Chardonnay B, Pinot Blanc B and Pinot Gris G accessory (interplanted only, max 15% combined per parcel); '
            'white — Chardonnay B and Pinot Blanc B principal, with Pinot Gris G accessory (max 10% of vineyard).'
        ),
        'levels': (
            'Collective premier cru tier of AOC Beaune (Décret n° 2011-1751 of 2 December 2011; premier cru parcel '
            'area approved 24–25 June 1987; 42 classified climats). Premier cru minimums: 189 g/l sugar / 11.0% natural '
            'alcohol (red), 187 g/l / 11.5% (white); base yield 48 hl/ha red, 55 hl/ha white (ceilings 56 / 62 hl/ha); '
            'max 14.0% total alcohol after enrichment; wood pieces, continuous presses and irrigation prohibited; min '
            'density 9,000 vines/ha; élevage until at least 15 June after harvest, consumer release after 30 June '
            '(ageing before sale, not a keeping claim).'
        ),
        'area': (
            'Collective delimited premier cru parcel area of AOC Beaune (42 classified climats) in the commune of '
            'Beaune, Côte-d’Or, Côte de Beaune, Burgundy.'
        ),
        'hist': (
            'The Beaune premier cru parcel area (42 classified climats) was approved by INAO on 24–25 June 1987 and is '
            'governed by the AOC Beaune cahier des charges homologated by Décret n° 2011-1751 of 2 December 2011.'
        ),
        'dates': [
            {'year': 1987, 'event': 'Beaune premier cru parcel area approved by INAO (24–25 June 1987)'},
            {'year': 2011, 'event': 'AOC Beaune cahier des charges homologated by Décret n° 2011-1751 (2 December 2011)'},
        ],
        'srcs': [
            _s(
                'https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/6891',
                'Cahier des charges de l’AOC Beaune (homologué par décret n° 2011-1751 du 2 décembre 2011)',
                'INAO / French Ministry of Agriculture, via European Commission eAmbrosia (PDO-FR-A1022)',
            ),
            _s(
                'https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000024923948',
                'Décret n° 2011-1751 du 2 décembre 2011 relatif à l’AOC Beaune',
                'Légifrance, République française',
            ),
        ],
        'try': [
            {'id': 'fr-beaune', 'why': 'Parent village appellation encompassing all 42 premier cru climats'},
            {'id': 'fr-pommard-premier-cru', 'why': 'Immediate southern Côte de Beaune neighbour'},
            {'id': 'fr-savigny-les-beaune-premier-cru', 'why': 'Immediate northern Côte de Beaune neighbour'},
        ],
        'aliases': ['Beaune premier cru', 'Beaune 1er cru'],
    },
    {
        'id': 'fr-blagny-premier-cru',
        'local': 'Blagny premier cru',
        'parent': 'fr-blagny',
        'parent_name': 'Blagny',
        'wine': 'Blagny premier cru (Côte de Beaune 1er Cru Red)',
        'colour': 'Red',
        'tmode': 'red',
        'grape': 'Pinot Noir',
        'subregion': 'Côte de Beaune, Côte-d’Or, Burgundy',
        'climats': 7,
        'year': 1943,
        'year_note': 'AOC Blagny recognised 31 July 1937; premier cru list 1943; premier cru parcel area approved 14–15 March 1979; cahier arrêté of 8 June 2026 (EU AM01 13 July 2026).',
        'style': (
            'Collective premier cru mention of AOC Blagny covering still red wines produced from any of its 7 '
            'classified premier cru climats across Meursault and Puligny-Montrachet (white wines from the same '
            'hamlet are claimed under Meursault or Puligny-Montrachet).'
        ),
        'grapes': (
            'Still red only (arrêté of 8 June 2026, cahier III & V): Pinot Noir N principal; Chardonnay B, Pinot Blanc '
            'B and Pinot Gris G accessories (mixed plantings only, ≤15% of vines per parcel). Under the 2026 cahier, '
            'César N is permitted under signed INAO/ODG/operator convention (≤10% / 1 ha; ≤15% final-blend cap with '
            '5,000–9,000 vines/ha convention-density grapes).'
        ),
        'levels': (
            'Collective premier cru tier of AOC Blagny (AOC recognised 31 July 1937; premier cru list 1943; premier '
            'cru parcel area approved 14–15 March 1979; 7 classified climats; cahier arrêté 8 June 2026, EU AM01 '
            '13 July 2026): base yield 48 hl/ha (ceiling 56); min sugar 189 g/l (11.0% potential); max total alcohol '
            'after enrichment 14.0%; finished wine ≤2 g/l fermentable sugar and ≤0.4 g/l malic acid; élevage until '
            'at least 15 June following harvest (≤25 °C) and consumer release from 30 June (ageing before sale).'
        ),
        'area': (
            'Collective delimited premier cru parcel area of AOC Blagny (7 classified climats) straddling the communes '
            'of Meursault and Puligny-Montrachet, Côte-d’Or, Côte de Beaune, Burgundy.'
        ),
        'hist': (
            'AOC Blagny was recognised on 31 July 1937, with its premier cru list established in 1943 and premier cru '
            'parcel area approved on 14–15 March 1979; the amended cahier des charges was homologated on 8 June 2026 '
            '(EU standard amendment C/2026/5246 of 13 July 2026).'
        ),
        'dates': [
            {'year': 1937, 'event': 'AOC Blagny recognised (31 July 1937)'},
            {'year': 1979, 'event': 'Blagny premier cru parcel area approved by INAO (14–15 March 1979)'},
            {'year': 2026, 'event': 'Amended AOC Blagny cahier des charges homologated (8 June 2026; EU AM01 13 July 2026)'},
        ],
        'srcs': [
            _s(
                'https://info.agriculture.gouv.fr/boagri/document_administratif-8014d4a0-f691-4399-b6d4-ca4ad830e24e/telechargement',
                'Cahier des charges de l’AOC « Blagny » (arrêté du 8 juin 2026, JORF 11 juin 2026, BO Agri 25 juin 2026)',
                'Ministère de l’Agriculture (BO Agri) / INAO',
            ),
            _s(
                'https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000054228981',
                'Arrêté du 8 juin 2026 homologuant le cahier des charges de l’AOP « Blagny » (JORF n° 0135 du 11 juin 2026)',
                'Légifrance / Journal officiel',
            ),
        ],
        'try': [
            {'id': 'fr-blagny', 'why': 'Parent village appellation encompassing all 7 premier cru climats'},
            {'id': 'fr-meursault-premier-cru', 'why': 'Adjoining premier cru tier sharing the northern part of Blagny'},
            {'id': 'fr-puligny-montrachet-premier-cru', 'why': 'Adjoining premier cru tier sharing the southern part of Blagny'},
        ],
        'aliases': ['Blagny premier cru', 'Blagny 1er cru'],
    },
    {
        'id': 'fr-chablis-premier-cru',
        'local': 'Chablis premier cru',
        'parent': 'fr-chablis',
        'parent_name': 'Chablis',
        'wine': 'Chablis premier cru (Northern Burgundy 1er Cru White)',
        'colour': 'White',
        'tmode': 'white',
        'grape': 'Chardonnay',
        'subregion': 'Yonne, Northern Burgundy',
        'climats': 40,
        'year': 1978,
        'year_note': 'Chablis premier cru parcel area approved 31 January 1978; current cahier homologated 10 September 2025 (EU AM02 6 November 2025).',
        'style': (
            'Collective premier cru mention of AOC Chablis covering still dry white Chardonnay wines produced from any '
            'of its 40 classified premier cru climats across the Yonne. Wines from a single climat (or grouped under a '
            'flagship climat name) may append it; multi-climat blends are labelled Chablis premier cru.'
        ),
        'grapes': (
            'Still dry white only (arrêté of 10 September 2025, cahier III, V & IX.1a): Chardonnay B exclusively '
            '(100%, no accessory varieties).'
        ),
        'levels': (
            'Collective premier cru tier of AOC Chablis (premier cru parcel area approved 31 January 1978; 40 '
            'classified climats; current cahier homologated 10 September 2025, EU AM02 6 November 2025): base yield '
            '58 hl/ha (ceiling 73); min sugar 170 g/l (10.5% potential); max total alcohol after enrichment 13.5%; '
            'finished wine ≤3 g/l fermentable sugar (≤4 g/l if total acidity ≥55.10 meq/l); no fixed cahier '
            'consumer-release date (follows rural code art. D. 645-17).'
        ),
        'area': (
            'Collective delimited premier cru parcel area of AOC Chablis (40 classified climats) across the 17 Yonne '
            'communes of AOC Chablis (2025 COG, cahier IV.1), northern Burgundy.'
        ),
        'hist': (
            'The Chablis premier cru parcel area (40 classified climats) was approved on 31 January 1978; the current '
            'cahier des charges was homologated by arrêté of 10 September 2025 (EU standard amendment C/2026/744 of '
            '6 November 2025).'
        ),
        'dates': [
            {'year': 1978, 'event': 'Chablis premier cru parcel area approved by INAO (31 January 1978)'},
            {'year': 2025, 'event': 'AOC Chablis cahier des charges homologated (10 September 2025; EU AM02 6 November 2025)'},
        ],
        'srcs': [
            _s(
                'https://info.agriculture.gouv.fr/boagri/document_administratif-567c3bd8-0c51-425b-a397-05e3b4b23cf0/telechargement',
                'Cahier des charges de l’AOC « Chablis » (arrêté du 10 septembre 2025, JORF 12 septembre 2025, BO Agri 18 septembre 2025)',
                'Ministère de l’Agriculture (BO Agri) / INAO',
            ),
            _s(
                'https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000052235330',
                'Arrêté du 10 septembre 2025 homologuant le cahier des charges de l’AOC « Chablis » (JORF 12 septembre 2025)',
                'Légifrance / Ministère de l’Agriculture',
            ),
        ],
        'try': [
            {'id': 'fr-chablis', 'why': 'Parent village appellation encompassing all 40 premier cru climats'},
            {'id': 'fr-chablis-grand-cru', 'why': 'Top-tier Kimmeridgian Grand Cru slope above Chablis'},
            {'id': 'fr-petit-chablis', 'why': 'Surrounding plateau Chardonnay appellation'},
        ],
        'aliases': ['Chablis premier cru', 'Chablis 1er cru'],
    },
    {
        'id': 'fr-chambolle-musigny-premier-cru',
        'local': 'Chambolle-Musigny premier cru',
        'parent': 'fr-chambolle-musigny',
        'parent_name': 'Chambolle-Musigny',
        'wine': 'Chambolle-Musigny premier cru (Côte de Nuits 1er Cru Red)',
        'colour': 'Red',
        'tmode': 'red',
        'grape': 'Pinot Noir',
        'subregion': 'Côte de Nuits, Côte-d’Or, Burgundy',
        'climats': 24,
        'year': 1988,
        'year_note': 'Chambolle-Musigny premier cru parcel area approved by INAO on 1–2 June 1988; current cahier homologated by Décret n° 2011-1545 of 14 November 2011.',
        'style': (
            'Collective premier cru mention of AOC Chambolle-Musigny covering still red wines produced from any of '
            'its 24 classified premier cru climats. Single-climat bottlings may append the climat name; blends across '
            'classified premier cru parcels are labelled Chambolle-Musigny premier cru.'
        ),
        'grapes': (
            'Parent AOC Chambolle-Musigny premier cru rules (Décret n° 2011-1545, cahier V): Pinot Noir N principal, '
            'with Chardonnay B, Pinot Blanc B and Pinot Gris G permitted only as interplanted accessory varieties '
            '(mélange de plants), max 15% total per parcel (still red wine only).'
        ),
        'levels': (
            'Collective premier cru tier of AOC Chambolle-Musigny (Décret n° 2011-1545 of 14 November 2011, JORF '
            '17 November 2011; premier cru parcel area approved 1–2 June 1988; 24 classified climats). Premier cru '
            'minimums: 189 g/l sugar / 11.0% natural alcohol; base yield 48 hl/ha (ceiling 56 hl/ha); max 14.0% total '
            'alcohol after enrichment; wood pieces, continuous presses and irrigation prohibited; min density 9,000 '
            'vines/ha; max average parcel load 9,000 kg/ha; élevage until at least 15 June after harvest (container '
            'temperature ≤25 °C), consumer release from 30 June (ageing before sale, not a keeping claim).'
        ),
        'area': (
            'Collective delimited premier cru parcel area of AOC Chambolle-Musigny (24 classified climats) in the '
            'single commune of Chambolle-Musigny, Côte-d’Or, Côte de Nuits, Burgundy.'
        ),
        'hist': (
            'The Chambolle-Musigny premier cru parcel area (24 classified climats) was approved by INAO on 1–2 June '
            '1988 and is governed by the AOC Chambolle-Musigny cahier des charges homologated by Décret n° 2011-1545 '
            'of 14 November 2011.'
        ),
        'dates': [
            {'year': 1988, 'event': 'Chambolle-Musigny premier cru parcel area approved by INAO (1–2 June 1988)'},
            {'year': 2011, 'event': 'AOC Chambolle-Musigny cahier des charges homologated by Décret n° 2011-1545 (14 November 2011)'},
        ],
        'srcs': [
            _s(
                'https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/6884',
                'Cahier des charges de l’AOC Chambolle-Musigny (homologué par décret n° 2011-1545 du 14 novembre 2011, JORF 17 novembre 2011)',
                'INAO / Ministère de l’agriculture, via European Commission eAmbrosia',
            ),
            _s(
                'https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000024805047',
                'Décret n° 2011-1545 du 14 novembre 2011 relatif à l’AOC Chambolle-Musigny',
                'Légifrance, République française',
            ),
        ],
        'try': [
            {'id': 'fr-chambolle-musigny', 'why': 'Parent village appellation encompassing all 24 premier cru climats'},
            {'id': 'fr-musigny', 'why': 'Flagship Grand Cru within Chambolle-Musigny'},
            {'id': 'fr-bonnes-mares', 'why': 'Grand Cru straddling northern Chambolle-Musigny and Morey-Saint-Denis'},
        ],
        'aliases': ['Chambolle-Musigny premier cru', 'Chambolle-Musigny 1er cru', 'Chambolle Musigny premier cru', 'Chambolle Musigny 1er cru'],
    },
    {
        'id': 'fr-chassagne-montrachet-premier-cru',
        'local': 'Chassagne-Montrachet premier cru',
        'parent': 'fr-chassagne-montrachet',
        'parent_name': 'Chassagne-Montrachet',
        'wine': 'Chassagne-Montrachet premier cru (Côte de Beaune 1er Cru White & Red)',
        'colour': 'White and red',
        'tmode': 'mix',
        'grape': 'Chardonnay, Pinot Noir',
        'subregion': 'Côte de Beaune, Côte-d’Or, Burgundy',
        'climats': 55,
        'year': 2010,
        'year_note': 'Chassagne-Montrachet premier cru parcel area approved by INAO on 9 June 2010; current cahier homologated by Décret n° 2011-1753 of 2 December 2011.',
        'style': (
            'Collective premier cru mention of AOC Chassagne-Montrachet covering still white and red wines produced '
            'from any of its 55 classified premier cru climats. Single-climat bottlings may append the climat name; '
            'blends across classified premier cru parcels are labelled Chassagne-Montrachet premier cru.'
        ),
        'grapes': (
            'Parent AOC Chassagne-Montrachet premier cru rules (Décret n° 2011-1753): white — Chardonnay B and Pinot '
            'Blanc B; red — Pinot Noir N principal, with Chardonnay B, Pinot Blanc B and Pinot Gris G accessory '
            '(interplanted only, max 15% combined per parcel).'
        ),
        'levels': (
            'Collective premier cru tier of AOC Chassagne-Montrachet (Décret n° 2011-1753 of 2 December 2011; premier '
            'cru parcel area approved 9 June 2010; 55 classified climats). Premier cru minimums: 187 g/l sugar / 11.5% '
            'natural alcohol (white), 189 g/l / 11.0% (red); base yield 55 hl/ha white, 48 hl/ha red (ceilings '
            '62 / 56 hl/ha); max 14.0% after enrichment; élevage until at least 15 June after harvest, consumer '
            'release from 30 June (ageing before sale, not a keeping claim).'
        ),
        'area': (
            'Collective delimited premier cru parcel area of AOC Chassagne-Montrachet (55 classified climats) across '
            'the communes of Chassagne-Montrachet and Remigny, Côte de Beaune, Burgundy.'
        ),
        'hist': (
            'The Chassagne-Montrachet premier cru parcel area (55 classified climats) was approved by INAO on 9 June '
            '2010 and is governed by the AOC Chassagne-Montrachet cahier des charges homologated by Décret n° 2011-1753 '
            'of 2 December 2011.'
        ),
        'dates': [
            {'year': 2010, 'event': 'Chassagne-Montrachet premier cru parcel area approved by INAO (9 June 2010)'},
            {'year': 2011, 'event': 'AOC Chassagne-Montrachet cahier des charges homologated by Décret n° 2011-1753 (2 December 2011)'},
        ],
        'srcs': [
            _s(
                'https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/6898',
                'Cahier des charges de l’AOC Chassagne-Montrachet (homologué par décret n° 2011-1753 du 2 décembre 2011)',
                'INAO / Ministère de l’Agriculture, via European Commission eAmbrosia',
            ),
            _s(
                'https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/11332',
                'Single document PDO-FR-A1021 Chassagne-Montrachet, Ref. Ares(2011)1378354',
                'European Commission, DG AGRI (eAmbrosia)',
            ),
        ],
        'try': [
            {'id': 'fr-chassagne-montrachet', 'why': 'Parent village appellation encompassing all 55 premier cru climats'},
            {'id': 'fr-puligny-montrachet-premier-cru', 'why': 'Immediate northern Côte de Beaune neighbour'},
            {'id': 'fr-saint-aubin-premier-cru', 'why': 'Adjoining western Côte de Beaune premier cru tier'},
        ],
        'aliases': ['Chassagne-Montrachet premier cru', 'Chassagne-Montrachet 1er cru', 'Chassagne Montrachet premier cru', 'Chassagne Montrachet 1er cru'],
    },
    {
        'id': 'fr-fixin-premier-cru',
        'local': 'Fixin premier cru',
        'parent': 'fr-fixin',
        'parent_name': 'Fixin',
        'wine': 'Fixin premier cru (Côte de Nuits 1er Cru Red & White)',
        'colour': 'Red and white',
        'tmode': 'mix',
        'grape': 'Pinot Noir, Chardonnay, Pinot Blanc',
        'subregion': 'Côte de Nuits, Côte-d’Or, Burgundy',
        'climats': 6,
        'year': 1943,
        'year_note': 'AOC Fixin recognised 8 December 1936; premier cru list 1943; parcel areas approved 25 June 2024; cahier arrêté of 19 November 2024.',
        'style': (
            'Collective premier cru mention of AOC Fixin covering still red and white wines produced from any of its '
            '6 classified premier cru climats in Brochon and Fixin. Single-climat bottlings may append the climat '
            'name; blends across classified premier cru parcels are labelled Fixin premier cru.'
        ),
        'grapes': (
            'Parent AOC Fixin premier cru rules (arrêté of 19 November 2024, cahier V): white — Chardonnay B and '
            'Pinot Blanc B; red — Pinot Noir N principal, with accessory Chardonnay B, Pinot Blanc B and Pinot Gris G '
            'permitted only as mixed plantings in the vines, ≤15% in total per parcel.'
        ),
        'levels': (
            'Collective premier cru tier of AOC Fixin (AOC recognised 8 December 1936; premier cru list 1943; 6 '
            'classified climats; parcel areas approved 25 June 2024; cahier arrêté 19 November 2024, JORF 21 November '
            '2024): yield white 55 hl/ha (ceiling 62), red 48 (ceiling 56); density ≥9,000 vines/ha, irrigation '
            'prohibited; must sugar white 187 g/l (11.5% natural), red 189 g/l (11.0% natural); max total alcohol '
            'after enrichment 14.0%; finished sugar red ≤2 g/l, white ≤3 g/l (≤4 g/l if total acidity ≥55.10 meq/l); '
            'élevage until at least 15 June (≤25 °C) and consumer release from 30 June following harvest (ageing before sale).'
        ),
        'area': (
            'Collective delimited premier cru parcel area of AOC Fixin (6 classified climats) across the communes of '
            'Brochon and Fixin, Côte-d’Or, Côte de Nuits, Burgundy (2024 Official Geographic Code, cahier IV.1).'
        ),
        'hist': (
            'AOC Fixin was recognised on 8 December 1936, with its premier cru list established in 1943; updated '
            'parcel areas were approved on 25 June 2024 and the current cahier des charges was homologated by arrêté '
            'of 19 November 2024.'
        ),
        'dates': [
            {'year': 1936, 'event': 'AOC Fixin recognised (8 December 1936)'},
            {'year': 1943, 'event': 'Fixin premier cru list established (1943)'},
            {'year': 2024, 'event': 'Parcel areas approved (25 June 2024) and amended cahier homologated (19 November 2024)'},
        ],
        'srcs': [
            _s(
                'https://info.agriculture.gouv.fr/boagri/document_administratif-5ae322f4-9fc0-4255-8b45-7f40385e17f6/telechargement',
                'Cahier des charges de l’AOC « Fixin » (arrêté du 19 novembre 2024, JORF 21 novembre 2024, BO Agri 28 novembre 2024)',
                'Ministère de l’Agriculture (BO Agri) / INAO',
            ),
            _s(
                'https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000050627173',
                'Arrêté du 19 novembre 2024 homologuant le cahier des charges de l’AOC « Fixin » (JORF n° 0275, 21 novembre 2024)',
                'Légifrance / Journal officiel',
            ),
        ],
        'try': [
            {'id': 'fr-fixin', 'why': 'Parent village appellation encompassing all 6 premier cru climats'},
            {'id': 'fr-gevrey-chambertin-premier-cru', 'why': 'Immediate southern Côte de Nuits neighbour'},
            {'id': 'fr-marsannay', 'why': 'Immediate northern Côte de Nuits neighbour'},
        ],
        'aliases': ['Fixin premier cru', 'Fixin 1er cru'],
    },
    {
        'id': 'fr-gevrey-chambertin-premier-cru',
        'local': 'Gevrey-Chambertin premier cru',
        'parent': 'fr-gevrey-chambertin',
        'parent_name': 'Gevrey-Chambertin',
        'wine': 'Gevrey-Chambertin premier cru (Côte de Nuits 1er Cru Red)',
        'colour': 'Red',
        'tmode': 'red',
        'grape': 'Pinot Noir',
        'subregion': 'Côte de Nuits, Côte-d’Or, Burgundy',
        'climats': 26,
        'year': 1987,
        'year_note': 'Gevrey-Chambertin premier cru parcel area approved by INAO on 17–18 February 1987; current cahier homologated by Décret n° 2011-1381 of 25 October 2011.',
        'style': (
            'Collective premier cru mention of AOC Gevrey-Chambertin covering still red wines produced from any of '
            'its 26 classified premier cru climats. Single-climat bottlings may append the climat name; blends across '
            'classified premier cru parcels are labelled Gevrey-Chambertin premier cru.'
        ),
        'grapes': (
            'Parent AOC Gevrey-Chambertin premier cru rules (Décret n° 2011-1381, cahier V): Pinot Noir N principal, '
            'with Chardonnay B, Pinot Blanc B and Pinot Gris G permitted only as interplanted accessory varieties '
            '(mélange de plants), max 15% total per parcel (still red wine only).'
        ),
        'levels': (
            'Collective premier cru tier of AOC Gevrey-Chambertin (Décret n° 2011-1381 of 25 October 2011, JORF '
            '28 October 2011; premier cru parcel area approved 17–18 February 1987; 26 classified climats). Premier '
            'cru minimums: 189 g/l sugar / 11.0% natural alcohol; base yield 48 hl/ha (ceiling 56 hl/ha); max 14.0% '
            'total alcohol after enrichment; wood pieces, continuous presses and irrigation prohibited; min density '
            '9,000 vines/ha; max average parcel load 9,000 kg/ha; élevage until at least 15 June after harvest '
            '(container temperature ≤25 °C), consumer release from 30 June (ageing before sale, not a keeping claim).'
        ),
        'area': (
            'Collective delimited premier cru parcel area of AOC Gevrey-Chambertin (26 classified climats) across the '
            'communes of Gevrey-Chambertin and Brochon, Côte-d’Or, Côte de Nuits, Burgundy.'
        ),
        'hist': (
            'The Gevrey-Chambertin premier cru parcel area (26 classified climats) was approved by INAO on '
            '17–18 February 1987 and is governed by the AOC Gevrey-Chambertin cahier des charges homologated by '
            'Décret n° 2011-1381 of 25 October 2011.'
        ),
        'dates': [
            {'year': 1987, 'event': 'Gevrey-Chambertin premier cru parcel area approved by INAO (17–18 February 1987)'},
            {'year': 2011, 'event': 'AOC Gevrey-Chambertin cahier des charges homologated by Décret n° 2011-1381 (25 October 2011)'},
        ],
        'srcs': [
            _s(
                'https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/2697',
                'Cahier des charges de l’AOC Gevrey-Chambertin (homologué par décret n° 2011-1381 du 25 octobre 2011, JORF 28 octobre 2011)',
                'INAO / Ministère de l’agriculture, via European Commission eAmbrosia',
            ),
            _s(
                'https://www.inao.gouv.fr/produit/gevrey-chambertin-7700',
                'Gevrey-Chambertin (in French)',
                'INAO',
            ),
        ],
        'try': [
            {'id': 'fr-gevrey-chambertin', 'why': 'Parent village appellation encompassing all 26 premier cru climats'},
            {'id': 'fr-chambertin', 'why': 'Flagship Grand Cru on the Gevrey-Chambertin slope'},
            {'id': 'fr-fixin-premier-cru', 'why': 'Immediate northern Côte de Nuits neighbour'},
        ],
        'aliases': ['Gevrey-Chambertin premier cru', 'Gevrey-Chambertin 1er cru', 'Gevrey Chambertin premier cru', 'Gevrey Chambertin 1er cru'],
    },
    {
        'id': 'fr-givry-premier-cru',
        'local': 'Givry premier cru',
        'parent': 'fr-givry',
        'parent_name': 'Givry',
        'wine': 'Givry premier cru (Côte Chalonnaise 1er Cru Red & White)',
        'colour': 'Red and white',
        'tmode': 'mix',
        'grape': 'Pinot Noir, Chardonnay',
        'subregion': 'Côte Chalonnaise, Saône-et-Loire, Burgundy',
        'climats': 38,
        'year': 1997,
        'year_note': 'Givry premier cru parcel area approved by INAO on 6 March 1997 and 16 November 2010; current cahier homologated by Décret n° 2011-1497 of 9 November 2011.',
        'style': (
            'Collective premier cru mention of AOC Givry covering still red and white wines produced from any of its '
            '38 classified premier cru climats in Côte Chalonnaise. Single-climat bottlings may append the climat '
            'name; blends across classified premier cru parcels are labelled Givry premier cru.'
        ),
        'grapes': (
            'Parent AOC Givry premier cru rules (Décret n° 2011-1497, cahier V): red — Pinot Noir N principal, with '
            'Chardonnay B and Pinot Gris G accessory (interplanted only, max 15% per parcel); white — Chardonnay B '
            'principal, with Pinot Blanc B and Pinot Gris G accessory (interplanted only, max 15% per parcel).'
        ),
        'levels': (
            'Collective premier cru tier of AOC Givry (Décret n° 2011-1497 of 9 November 2011; premier cru parcel area '
            'approved 6 March 1997 and 16 November 2010; 38 classified climats). Premier cru minimums: 189 g/l sugar / '
            '11.0% natural alcohol (red), 187 g/l / 11.5% (white); base yield 52 hl/ha red, 58 hl/ha white (ceilings '
            '56 / 62 hl/ha); max 14.0% total alcohol after enrichment; wood pieces, continuous presses and irrigation '
            'prohibited; min density 8,000 vines/ha; élevage until at least 1 April after harvest, consumer release '
            'from 15 April (ageing before sale, not a keeping claim).'
        ),
        'area': (
            'Collective delimited premier cru parcel area of AOC Givry (38 classified climats) across the communes of '
            'Dracy-le-Fort, Givry and Jambles, Saône-et-Loire, Côte Chalonnaise, Burgundy.'
        ),
        'hist': (
            'The Givry premier cru parcel area (38 classified climats) was approved by INAO on 6 March 1997 and '
            '16 November 2010 and is governed by the AOC Givry cahier des charges homologated by Décret n° 2011-1497 '
            'of 9 November 2011.'
        ),
        'dates': [
            {'year': 1997, 'event': 'Givry premier cru parcel area approved by INAO (6 March 1997; expanded 16 November 2010)'},
            {'year': 2011, 'event': 'AOC Givry cahier des charges homologated by Décret n° 2011-1497 (9 November 2011)'},
        ],
        'srcs': [
            _s(
                'https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/3546',
                'Cahier des charges de l’AOC Givry (homologué par décret n° 2011-1497 du 9 novembre 2011)',
                'INAO / Ministère de l’Agriculture, via European Commission eAmbrosia (PDO-FR-A0578)',
            ),
            _s(
                'https://www.legifrance.gouv.fr/loda/id/LEGIARTI000024779520/2011-11-12',
                'Décret n° 2011-1497 du 9 novembre 2011 relatif à l’AOC Givry',
                'Légifrance, République française',
            ),
        ],
        'try': [
            {'id': 'fr-givry', 'why': 'Parent village appellation encompassing all 38 premier cru climats'},
            {'id': 'fr-mercurey-premier-cru', 'why': 'Immediate northern Côte Chalonnaise neighbour'},
            {'id': 'fr-montagny-premier-cru', 'why': 'Southern Côte Chalonnaise premier cru neighbour'},
        ],
        'aliases': ['Givry premier cru', 'Givry 1er cru'],
    },
    {
        'id': 'fr-ladoix-premier-cru',
        'local': 'Ladoix premier cru',
        'parent': 'fr-ladoix',
        'parent_name': 'Ladoix',
        'wine': 'Ladoix premier cru (Côte de Beaune 1er Cru Red & White)',
        'colour': 'Red and white',
        'tmode': 'mix',
        'grape': 'Pinot Noir, Chardonnay',
        'subregion': 'Côte de Beaune, Côte-d’Or, Burgundy',
        'climats': 11,
        'year': 1943,
        'year_note': 'Ladoix premier cru list approved 1943; parcel delimitation re-approved 12 February 2026; amended cahier homologated 2 September 2026 (JORF 5 September 2026).',
        'style': (
            'Collective premier cru mention of AOC Ladoix covering still red and white wines produced from its 11 '
            'classified premier cru climats (per-climat colour rules vary across red, white, and red-and-white '
            'climats). Single-climat bottlings may append the climat name; multi-climat blends are labelled Ladoix premier cru.'
        ),
        'grapes': (
            'Parent AOC Ladoix premier cru rules (arrêté of 2 September 2026, cahier III, V & IX.1°a): white — '
            'Chardonnay B and Pinot Blanc B principal, Pinot Gris G accessory (≤10% holding level, ≤30% assemblage); '
            'red — Pinot Noir N principal, Chardonnay B, Pinot Blanc B, and Pinot Gris G accessories in mixed '
            'plantings only (≤15% per parcel).'
        ),
        'levels': (
            'Collective premier cru tier of AOC Ladoix (list approved 1943; 11 classified climats; parcel delimitation '
            're-approved 12 February 2026; amended cahier homologated 2 September 2026, JORF 5 September 2026): base '
            'yields 55 hl/ha white (ceiling 62) / 48 hl/ha red (ceiling 56); min sugar 187 g/l white / 189 g/l red '
            '(11.5% / 11.0% potential); max total alcohol after enrichment 14.0%; élevage until at least 15 June '
            'following harvest (≤25 °C), consumer release from 30 June (ageing before sale, not a keeping claim).'
        ),
        'area': (
            'Collective delimited premier cru parcel area of AOC Ladoix (11 classified climats) in Côte-d’Or, Côte de '
            'Beaune, Burgundy (geographic area covers Ladoix-Serrigny and, since 2026, Magny-les-Villers).'
        ),
        'hist': (
            'Ladoix’s premier cru list was established in 1943; its parcel delimitation was re-approved on '
            '12 February 2026 and the amended AOC Ladoix cahier des charges was homologated on 2 September 2026 '
            '(JORF 5 September 2026).'
        ),
        'dates': [
            {'year': 1943, 'event': 'Ladoix premier cru list established (1943)'},
            {'year': 2026, 'event': 'Parcel delimitation re-approved (12 February 2026) and amended cahier homologated (2 September 2026)'},
        ],
        'srcs': [
            _s(
                'https://extranet.inao.gouv.fr/fichier/pno-CDC-Ladoix-cn260212.pdf',
                'Cahier des charges de l’AOC Ladoix (PNO CN INAO du 12 février 2026; homologué par arrêté du 2 septembre 2026)',
                'Institut national de l’origine et de la qualité (INAO)',
            ),
            _s(
                'https://www.legifrance.gouv.fr/jorf/jo/id/JORFCONT000054796555',
                'JORF n° 0207 du 5 septembre 2026 (arrêté du 2 septembre 2026 homologuant le cahier des charges de l’AOC Ladoix)',
                'Légifrance / Ministère de l’Agriculture',
            ),
        ],
        'try': [
            {'id': 'fr-ladoix', 'why': 'Parent village appellation encompassing all 11 premier cru climats'},
            {'id': 'fr-aloxe-corton-premier-cru', 'why': 'Immediate southern Côte de Beaune neighbour'},
            {'id': 'fr-corton', 'why': 'Grand Cru on the adjoining hill of Corton'},
        ],
        'aliases': ['Ladoix premier cru', 'Ladoix 1er cru'],
    },
    {
        'id': 'fr-maranges-premier-cru',
        'local': 'Maranges premier cru',
        'parent': 'fr-maranges',
        'parent_name': 'Maranges',
        'wine': 'Maranges premier cru (Côte de Beaune 1er Cru Red & White)',
        'colour': 'Red and white',
        'tmode': 'mix',
        'grape': 'Pinot Noir, Chardonnay',
        'subregion': 'Côte de Beaune, Saône-et-Loire, Burgundy',
        'climats': 7,
        'year': 1989,
        'year_note': 'AOC Maranges recognised 23 May 1989 (premier cru list 1943; premier cru parcel area approved 14–15 September 1988); cahier Décret n° 2011-1703 of 30 November 2011.',
        'style': (
            'Collective premier cru mention of AOC Maranges covering still red and white wines produced from any of '
            'its 7 classified premier cru climats at the southern end of the Côte de Beaune. Single-climat bottlings '
            'may append the climat name; blends across classified premier cru parcels are labelled Maranges premier cru.'
        ),
        'grapes': (
            'Parent AOC Maranges premier cru rules (Décret n° 2011-1703, cahier V): whites — Chardonnay B only (no '
            'Pinot Blanc in whites); reds — Pinot Noir N principal, Chardonnay B, Pinot Blanc B, and Pinot Gris G '
            'accessories in mixed plantings only (≤15% total per parcel).'
        ),
        'levels': (
            'Collective premier cru tier of AOC Maranges (AOC recognised 23 May 1989; premier cru list 1943; premier '
            'cru parcel area approved 14–15 September 1988; 7 classified climats; cahier Décret n° 2011-1703 of '
            '30 November 2011): base yield 55 hl/ha white (ceiling 62), 48 hl/ha red (ceiling 56); min sugar 187 g/l '
            '(11.5% potential) white, 189 g/l (11.0%) red; max total alcohol after enrichment 14.0%; élevage whites '
            'until 15 March (release 30 March), reds until 15 June (release 30 June, ≤25 °C) — ageing before sale.'
        ),
        'area': (
            'Collective delimited premier cru parcel area of AOC Maranges (7 classified climats) across the communes '
            'of Cheilly-lès-Maranges, Dezize-lès-Maranges and Sampigny-lès-Maranges, Saône-et-Loire, southern Côte de Beaune.'
        ),
        'hist': (
            'AOC Maranges was recognised on 23 May 1989 following INAO approval of its premier cru parcel area on '
            '14–15 September 1988 (incorporating climats first listed in 1943); the current cahier des charges was '
            'homologated by Décret n° 2011-1703 of 30 November 2011.'
        ),
        'dates': [
            {'year': 1988, 'event': 'Maranges premier cru parcel area approved by INAO (14–15 September 1988)'},
            {'year': 1989, 'event': 'AOC Maranges recognised (23 May 1989)'},
            {'year': 2011, 'event': 'AOC Maranges cahier des charges homologated by Décret n° 2011-1703 (30 November 2011)'},
        ],
        'srcs': [
            _s(
                'https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/6015',
                'Cahier des charges de l’AOC « Maranges » (décret n° 2011-1703 du 30 novembre 2011, JORF 2 décembre 2011, eAmbrosia attachment 6015)',
                'INAO / Ministère de l’Agriculture, via European Commission eAmbrosia',
            ),
            _s(
                'https://info.agriculture.gouv.fr/boagri/document_administratif-ad444512-1fcb-4224-9e1f-3dc537bd5b88',
                'BO Agri 5/9 décembre 2011 — Cahier des charges de l’AOC « Maranges » (décret n° 2011-1703)',
                'Ministère de l’Agriculture (BO Agri)',
            ),
        ],
        'try': [
            {'id': 'fr-maranges', 'why': 'Parent village appellation encompassing all 7 premier cru climats'},
            {'id': 'fr-santenay-premier-cru', 'why': 'Immediate northern Côte de Beaune neighbour'},
            {'id': 'fr-rully-premier-cru', 'why': 'Nearby northern Côte Chalonnaise premier cru neighbour'},
        ],
        'aliases': ['Maranges premier cru', 'Maranges 1er cru'],
    },
    {
        'id': 'fr-mercurey-premier-cru',
        'local': 'Mercurey premier cru',
        'parent': 'fr-mercurey',
        'parent_name': 'Mercurey',
        'wine': 'Mercurey premier cru (Côte Chalonnaise 1er Cru Red & White)',
        'colour': 'Red and white',
        'tmode': 'mix',
        'grape': 'Pinot Noir, Chardonnay',
        'subregion': 'Côte Chalonnaise, Saône-et-Loire, Burgundy',
        'climats': 32,
        'year': 1990,
        'year_note': 'Mercurey premier cru parcel area approved by INAO in 1990, 1997 and 2003; current cahier homologated by arrêté of 1 September 2025 (BO MASA 11 September 2025).',
        'style': (
            'Collective premier cru mention of AOC Mercurey covering still red and white wines produced from any of '
            'its 32 classified premier cru climats in Côte Chalonnaise. Single-climat bottlings may append the climat '
            'name; blends across classified premier cru parcels are labelled Mercurey premier cru.'
        ),
        'grapes': (
            'Parent AOC Mercurey premier cru rules (arrêté of 1 September 2025, cahier V): red — Pinot Noir N '
            'principal, with Chardonnay B and Pinot Gris G accessory (interplanted only, max 15% per parcel; no Pinot '
            'Blanc); white — Chardonnay B principal, with Pinot Gris G accessory (interplanted only, max 15% per '
            'parcel; no Pinot Blanc).'
        ),
        'levels': (
            'Collective premier cru tier of AOC Mercurey (arrêté of 1 September 2025, BO MASA 11 September 2025; '
            'premier cru parcel area approved 1990, 1997 and 2003; 32 classified climats). Premier cru minimums: '
            '189 g/l sugar / 11.0% natural alcohol (red), 187 g/l / 11.5% (white); base yield 48 hl/ha red, 55 hl/ha '
            'white (ceilings 56 / 62 hl/ha); max 14.0% total alcohol after enrichment; wood pieces, continuous presses '
            'and irrigation prohibited; min density 8,000 vines/ha; élevage until at least 1 April after harvest, '
            'consumer release from 15 April (ageing before sale, not a keeping claim).'
        ),
        'area': (
            'Collective delimited premier cru parcel area of AOC Mercurey (32 classified climats) across the communes '
            'of Mercurey and Saint-Martin-sous-Montaigu, Saône-et-Loire, Côte Chalonnaise, Burgundy.'
        ),
        'hist': (
            'The Mercurey premier cru parcel area (32 classified climats) was approved by INAO in 1990, 1997 and 2003 '
            'and is governed by the AOC Mercurey cahier des charges homologated by arrêté of 1 September 2025 '
            '(JORF 3 September 2025).'
        ),
        'dates': [
            {'year': 1990, 'event': 'Mercurey premier cru parcel area approved by INAO (1990; updated 1997 and 2003)'},
            {'year': 2025, 'event': 'AOC Mercurey cahier des charges homologated by arrêté (1 September 2025)'},
        ],
        'srcs': [
            _s(
                'https://info.agriculture.gouv.fr/boagri/document_administratif-84e3b2df-7c1c-489f-8058-fc3b3babba25/telechargement',
                'Cahier des charges de l’AOC Mercurey (homologué par arrêté du 1er septembre 2025, JORF 3 septembre 2025, BO MASA 11 septembre 2025)',
                'Ministère de l’agriculture, Bulletin officiel (INAO cahier des charges)',
            ),
            _s(
                'https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000052180580',
                'Arrêté du 1er septembre 2025 homologuant le cahier des charges de l’AOC Mercurey (NOR AGRT2519864A)',
                'Légifrance, République française',
            ),
        ],
        'try': [
            {'id': 'fr-mercurey', 'why': 'Parent village appellation encompassing all 32 premier cru climats'},
            {'id': 'fr-givry-premier-cru', 'why': 'Immediate southern Côte Chalonnaise neighbour'},
            {'id': 'fr-rully-premier-cru', 'why': 'Immediate northern Côte Chalonnaise neighbour'},
        ],
        'aliases': ['Mercurey premier cru', 'Mercurey 1er cru'],
    },
    {
        'id': 'fr-meursault-premier-cru',
        'local': 'Meursault premier cru',
        'parent': 'fr-meursault',
        'parent_name': 'Meursault',
        'wine': 'Meursault premier cru (Côte de Beaune 1er Cru White & Red)',
        'colour': 'White and red',
        'tmode': 'mix',
        'grape': 'Chardonnay, Pinot Noir',
        'subregion': 'Côte de Beaune, Côte-d’Or, Burgundy',
        'climats': 19,
        'year': 2001,
        'year_note': 'Meursault premier cru parcel area approved by INAO on 5–6 September 2001; current cahier homologated by arrêté of 4 June 2026 (JORF 7 June 2026).',
        'style': (
            'Collective premier cru mention of AOC Meursault covering still white and red wines produced from its 19 '
            'classified premier cru climats (cahier III designates specific climats as white-only and others as white '
            'or red). Single-climat bottlings may append the climat name; multi-climat blends are labelled Meursault premier cru.'
        ),
        'grapes': (
            'Parent AOC Meursault premier cru rules (arrêté of 4 June 2026, cahier V): white — Chardonnay B and Pinot '
            'Blanc B principal, plus Aligoté B, Melon B, and Sacy B under INAO/ODG/operator convention; red — Pinot '
            'Noir N principal, Chardonnay B, Pinot Blanc B, and Pinot Gris G accessory in mixed plantings (≤15% per '
            'parcel), plus César N under convention (convention varieties ≤10% planting and ≤1 ha/operator; final '
            'blend convention varieties + low-density vines ≤15%).'
        ),
        'levels': (
            'Collective premier cru tier of AOC Meursault (arrêté of 4 June 2026, JORF 7 June 2026, BO Agri 11 June '
            '2026; premier cru parcel area approved 5–6 September 2001; 19 classified climats). Premier cru minimums: '
            '187 g/l sugar / 11.5% natural alcohol (white), 189 g/l / 11.0% (red); base yield 55 hl/ha white, 48 hl/ha '
            'red (ceilings 62 / 56 hl/ha); max 14.0% total alcohol after enrichment; wood pieces, continuous presses, '
            'and irrigation prohibited; min density 9,000 vines/ha (5,000/ha convention option ≤10%/≤1 ha); élevage '
            'until at least 15 March after harvest (container temperature ≤25 °C), consumer release from 31 March '
            '(ageing before sale, not a keeping claim).'
        ),
        'area': (
            'Collective delimited premier cru parcel area of AOC Meursault (19 classified climats) in the commune of '
            'Meursault, Côte-d’Or, Côte de Beaune, Burgundy.'
        ),
        'hist': (
            'The Meursault premier cru parcel area (19 classified climats) was approved by INAO on 5–6 September 2001 '
            'and is governed by the AOC Meursault cahier des charges homologated by arrêté of 4 June 2026 '
            '(JORF 7 June 2026).'
        ),
        'dates': [
            {'year': 2001, 'event': 'Meursault premier cru parcel area approved by INAO (5–6 September 2001)'},
            {'year': 2026, 'event': 'AOC Meursault cahier des charges homologated by arrêté (4 June 2026)'},
        ],
        'srcs': [
            _s(
                'https://info.agriculture.gouv.fr/boagri/document_administratif-f14f68d0-cb2a-49ca-9fa5-edd6b2828624/telechargement',
                'Cahier des charges de l’AOC Meursault (homologué par arrêté du 4 juin 2026, JORF 7 juin 2026, BO Agri 11 juin 2026)',
                'Ministère de l’Agriculture / INAO, Bulletin officiel (BO Agri)',
            ),
        ],
        'try': [
            {'id': 'fr-meursault', 'why': 'Parent village appellation encompassing all 19 premier cru climats'},
            {'id': 'fr-puligny-montrachet-premier-cru', 'why': 'Immediate southern Côte de Beaune neighbour'},
            {'id': 'fr-volnay-premier-cru', 'why': 'Immediate northern Côte de Beaune neighbour'},
        ],
        'aliases': ['Meursault premier cru', 'Meursault 1er cru'],
    },
    {
        'id': 'fr-montagny-premier-cru',
        'local': 'Montagny premier cru',
        'parent': 'fr-montagny',
        'parent_name': 'Montagny',
        'wine': 'Montagny premier cru (Côte Chalonnaise 1er Cru White)',
        'colour': 'White',
        'tmode': 'white',
        'grape': 'Chardonnay',
        'subregion': 'Côte Chalonnaise, Saône-et-Loire, Burgundy',
        'climats': 49,
        'year': 1991,
        'year_note': 'Montagny premier cru parcel area approved by INAO on 31 May 1991; current cahier homologated by Décret n° 2011-1530 of 14 November 2011.',
        'style': (
            'Collective premier cru mention of AOC Montagny covering still dry white Chardonnay wines produced from '
            'any of its 49 classified premier cru climats in southern Côte Chalonnaise. Single-climat bottlings may '
            'append the climat name; blends across classified premier cru parcels are labelled Montagny premier cru.'
        ),
        'grapes': (
            'Parent AOC Montagny rules (Décret n° 2011-1530, cahier V): Chardonnay B is the sole permitted grape variety.'
        ),
        'levels': (
            'Collective premier cru tier of AOC Montagny (Décret n° 2011-1530 of 14 November 2011; premier cru parcel '
            'area approved 31 May 1991; 49 classified climats). Premier cru minimums: 187 g/l sugar / 11.5% natural '
            'alcohol; base yield 58 hl/ha (ceiling 62 hl/ha); max 14.0% after enrichment; wood pieces and continuous '
            'presses prohibited; élevage until at least 1 April after harvest, consumer release from 15 April (ageing '
            'before sale, not a keeping claim).'
        ),
        'area': (
            'Collective delimited premier cru parcel area of AOC Montagny (49 classified climats) across the communes '
            'of Buxy, Jully-lès-Buxy, Montagny-lès-Buxy and Saint-Vallerin, Saône-et-Loire, Côte Chalonnaise, Burgundy.'
        ),
        'hist': (
            'The Montagny premier cru parcel area (49 classified climats) was approved by INAO on 31 May 1991 and is '
            'governed by the AOC Montagny cahier des charges homologated by Décret n° 2011-1530 of 14 November 2011.'
        ),
        'dates': [
            {'year': 1991, 'event': 'Montagny premier cru parcel area approved by INAO (31 May 1991)'},
            {'year': 2011, 'event': 'AOC Montagny cahier des charges homologated by Décret n° 2011-1530 (14 November 2011)'},
        ],
        'srcs': [
            _s(
                'https://info.agriculture.gouv.fr/boagri/document_administratif-a6d08a6a-3210-42d2-8c23-0869f0c8fd25/telechargement',
                'Cahier des charges de l’AOC Montagny (homologué par décret n° 2011-1530 du 14 novembre 2011)',
                'Ministère de l’agriculture, Bulletin officiel (INAO cahier des charges)',
            ),
            _s(
                'https://www.legifrance.gouv.fr/loda/id/LEGIARTI000024800238/2011-11-17',
                'Décret n° 2011-1530 du 14 novembre 2011 relatif à l’AOC Montagny',
                'Légifrance, République française',
            ),
        ],
        'try': [
            {'id': 'fr-montagny', 'why': 'Parent village appellation encompassing all 49 premier cru climats'},
            {'id': 'fr-givry-premier-cru', 'why': 'Northern Côte Chalonnaise premier cru neighbour'},
            {'id': 'fr-pouilly-fuisse-premier-cru', 'why': 'Mâconnais Chardonnay premier cru neighbour to the south'},
        ],
        'aliases': ['Montagny premier cru', 'Montagny 1er cru'],
    },
    {
        'id': 'fr-monthelie-premier-cru',
        'local': 'Monthélie premier cru',
        'parent': 'fr-monthelie',
        'parent_name': 'Monthélie',
        'wine': 'Monthélie premier cru (Côte de Beaune 1er Cru Red & White)',
        'colour': 'Red and white',
        'tmode': 'mix',
        'grape': 'Pinot Noir, Chardonnay',
        'subregion': 'Côte de Beaune, Côte-d’Or, Burgundy',
        'climats': 15,
        'year': 2005,
        'year_note': 'Monthélie premier cru parcel area approved by INAO on 9–10 November 2005; current cahier homologated by Décret n° 2011-1827 of 7 December 2011.',
        'style': (
            'Collective premier cru mention of AOC Monthélie covering still red and white wines produced from any of '
            'its 15 classified premier cru climats in the commune of Monthélie. Single-climat bottlings may append the '
            'climat name; blends across classified premier cru parcels are labelled Monthélie premier cru.'
        ),
        'grapes': (
            'Parent AOC Monthélie premier cru rules (Décret n° 2011-1827, cahier V): white — Chardonnay B and Pinot '
            'Blanc B; red — Pinot Noir N principal, with Chardonnay B, Pinot Blanc B, and Pinot Gris G accessory in '
            'mixed plantings only (≤15% per parcel).'
        ),
        'levels': (
            'Collective premier cru tier of AOC Monthélie (Décret n° 2011-1827 of 7 December 2011, JORF 8 December '
            '2011; premier cru parcel area approved 9–10 November 2005; 15 classified climats). Premier cru minimums: '
            '187 g/l sugar / 11.5% natural alcohol (white), 189 g/l / 11.0% (red); base yield 55 hl/ha white, 48 hl/ha '
            'red (ceilings 62 / 56 hl/ha); max 14.0% total alcohol after enrichment; wood pieces and continuous presses '
            'prohibited; min density 9,000 vines/ha; élevage until at least 15 June after harvest (≤25 °C), consumer '
            'release after 30 June (ageing before sale, not a keeping claim).'
        ),
        'area': (
            'Collective delimited premier cru parcel area of AOC Monthélie (15 classified climats) in the commune of '
            'Monthélie, Côte-d’Or, Côte de Beaune, Burgundy.'
        ),
        'hist': (
            'The Monthélie premier cru parcel area (15 classified climats) was approved by INAO on 9–10 November 2005 '
            'and is governed by the AOC Monthélie cahier des charges homologated by Décret n° 2011-1827 of 7 December 2011.'
        ),
        'dates': [
            {'year': 2005, 'event': 'Monthélie premier cru parcel area approved by INAO (9–10 November 2005)'},
            {'year': 2011, 'event': 'AOC Monthélie cahier des charges homologated by Décret n° 2011-1827 (7 December 2011)'},
        ],
        'srcs': [
            _s(
                'https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/5676',
                'Cahier des charges de l’AOC Monthélie (homologué par décret n° 2011-1827 du 7 décembre 2011, JORF 8 décembre 2011, PDO-FR-A0654)',
                'INAO / Ministère de l’Agriculture, via European Commission eAmbrosia',
            ),
            _s(
                'https://www.inao.gouv.fr/node/2783/printable/print',
                'Fiche produit INAO : Monthélie premier cru (15 lieux-dits classés premier cru, commune de Monthélie)',
                'Institut national de l’origine et de la qualité (INAO)',
            ),
        ],
        'try': [
            {'id': 'fr-monthelie', 'why': 'Parent village appellation encompassing all 15 premier cru climats'},
            {'id': 'fr-volnay-premier-cru', 'why': 'Immediate eastern Côte de Beaune neighbour'},
            {'id': 'fr-auxey-duresses-premier-cru', 'why': 'Immediate western Côte de Beaune neighbour'},
        ],
        'aliases': ['Monthélie premier cru', 'Monthelie premier cru', 'Monthélie 1er cru', 'Monthelie 1er cru'],
    },
]


def apply_fr_1er1():
    sp = ROOT / 'data/web/search.json'
    sj = json.loads(sp.read_text('utf8'))
    by_s = {(x['k'], x['id']): x for x in sj}

    rp = ROOT / 'data/web/regions.json'
    rj = json.loads(rp.read_text('utf8'))
    by_r = {x['id']: x for x in rj}

    for row in FR_1ER1:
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
    apply_fr_1er1()
    print(f'{len(FR_1ER1)} Burgundy Premier Cru umbrella layers (A–M) updated')
