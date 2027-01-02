"""Tier 13, France Côte de Beaune Complementary Geographical Denomination (« Côte de Beaune ») Layers,
group 210 (1 Jan 2027): +10 curated guides (2,535 curated total; all 10/10 Côte de Beaune optional-mention DGC layers complete).

Covers all 10 INAO delimitation layers for Burgundy Côte de Beaune village AOCs whose cahier des charges
authorises adding the complementary geographical denomination « Côte de Beaune » to red wines:
  Auxey-Duresses ou Auxey-Duresses Côte de Beaune,
  Chorey-lès-Beaune ou Chorey-lès-Beaune Côte de Beaune,
  Ladoix ou Ladoix Côte de Beaune,
  Maranges ou Maranges Côte de Beaune,
  Meursault ou Meursault Côte de Beaune,
  Puligny-Montrachet ou Puligny-Montrachet Côte de Beaune,
  Saint-Aubin ou Saint-Aubin Côte de Beaune,
  Saint-Romain ou Saint-Romain Côte de Beaune,
  Santenay ou Santenay Côte de Beaune,
  Savigny-lès-Beaune ou Savigny-lès-Beaune Côte de Beaune.

Sources (official INAO cahiers des charges, Légifrance, BO Agri, eAmbrosia; accessed 2027-01-01).
Run before build_curated.py. Safe to run again: idempotent.
"""
import json

from batch9_usa import ROOT
import batch11_spain_italy as b11

ACC = '2027-01-01'


def _s(url, title, publisher):
    return {'url': url, 'title': title, 'publisher': publisher, 'accessed': ACC, 'tier': 'official'}


FR_CDB = [
    {
        'id': 'fr-auxey-duresses-ou-auxey-duresses-cote-de-beaune',
        'local': 'Auxey-Duresses ou Auxey-Duresses Côte de Beaune',
        'parent': 'fr-auxey-duresses',
        'parent_name': 'Auxey-Duresses',
        'wine': 'Auxey-Duresses Côte de Beaune (Côte de Beaune Red)',
        'colour': 'red',
        'tmode': 'red',
        'grape': 'Pinot Noir',
        'style': (
            'Still dry red wine from AOC Auxey-Duresses eligible to carry the optional complementary geographical '
            'denomination « Côte de Beaune » under Chapter I (II.4 & III) of the cahier des charges (Décret n° '
            '2011-1776 of 5 December 2011). White wines of AOC Auxey-Duresses are excluded from this mention. '
            'Minimum grape sugar is 180 g/L must and minimum natural alcohol is 10.5% vol. (maximum 13.5% total '
            'after enrichment), with fermentable sugars capped at 2 g/L, base yield 50 hl/ha (ceiling 58 hl/ha), '
            'minimum 9,000 vines/ha, irrigation and wood chips prohibited, and minimum ageing until 15 June of '
            'the year following harvest (market release from 30 June).'
        ),
        'grapes': (
            'Principal variety: Pinot Noir N. Accessory varieties: Chardonnay B, Pinot Blanc B, and Pinot Gris G, '
            'permitted only co-planted in the vineyard up to 15% total per parcel (cahier V).'
        ),
        'levels': (
            'Optional complementary geographical denomination (DGC) « Côte de Beaune » within village AOC '
            'Auxey-Duresses, reserved for still red wines. INAO’s delimitation layer « Auxey-Duresses ou '
            'Auxey-Duresses Côte de Beaune » maps the village-level parcel area eligible for red wines labelled '
            'under either wording.'
        ),
        'area': (
            'Delimited red-wine parcel area within the commune of Auxey-Duresses (Côte-d’Or, Côte de Beaune, '
            'Burgundy), sitting at the mouth of an east-west side valley linking the Côte de Beaune slope to the '
            'Hautes-Côtes limestone plateau.'
        ),
        'year': 1937,
        'year_note': 'AOC Auxey-Duresses recognised 31 July 1937; cahier des charges homologated by Décret n° 2011-1776 of 5 December 2011.',
        'hist': (
            'AOC Auxey-Duresses was initially recognised by decree of 31 July 1937. Its current cahier des charges '
            '(Décret n° 2011-1776 of 5 December 2011, JORF 7 December 2011) authorises still red wines of the '
            'appellation to append the complementary geographical denomination « Côte de Beaune ».'
        ),
        'dates': [
            {'year': 1937, 'event': 'AOC Auxey-Duresses recognised (31 July 1937)'},
            {'year': 2011, 'event': 'Cahier des charges homologated by Décret n° 2011-1776 (5 December 2011)'},
        ],
        'srcs': [
            _s(
                'https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/5441',
                'Cahier des charges de l’AOC « Auxey-Duresses » (décret n° 2011-1776 du 5 décembre 2011, JORF 7 décembre 2011, PDO-FR-A0647)',
                'INAO / Ministère de l’Agriculture, via European Commission eAmbrosia',
            ),
            _s(
                'https://www.inao.gouv.fr/produit/auxey-duresses-rouge-ou-auxey-duresses-cote-de-beaune-9547',
                'Fiche produit INAO : Auxey-Duresses rouge ou Auxey-Duresses Côte de Beaune',
                'Institut national de l’origine et de la qualité (INAO)',
            ),
        ],
        'try': [
            {'id': 'fr-auxey-duresses', 'why': 'Parent village AOC covering both red and white wines'},
            {'id': 'fr-auxey-duresses-premier-cru', 'why': 'Collective premier cru tier of Auxey-Duresses (9 climats)'},
            {'id': 'fr-meursault-ou-meursault-cote-de-beaune', 'why': 'Adjoining Côte de Beaune red-wine mention immediately east'},
        ],
        'aliases': ['Auxey-Duresses Côte de Beaune', 'Auxey-Duresses rouge Côte de Beaune'],
    },
    {
        'id': 'fr-chorey-les-beaune-ou-chorey-les-beaune-cote-de-beaune',
        'local': 'Chorey-lès-Beaune ou Chorey-lès-Beaune Côte de Beaune',
        'parent': 'fr-chorey-les-beaune',
        'parent_name': 'Chorey-lès-Beaune',
        'wine': 'Chorey-lès-Beaune Côte de Beaune (Côte de Beaune Red)',
        'colour': 'red',
        'tmode': 'red',
        'grape': 'Pinot Noir',
        'style': (
            'Still dry red wine from AOC Chorey-lès-Beaune eligible to carry the optional complementary '
            'geographical denomination « Côte de Beaune » under Chapter I of the cahier des charges (7 December '
            '2011, PDO-FR-A0659). White wines of Chorey-lès-Beaune are excluded from this mention, and the '
            'appellation has no premier cru climats. Minimum grape sugar is 180 g/L must and minimum natural '
            'alcohol is 10.5% vol. (maximum 13.5% total after enrichment), fermentable sugars max 2 g/L, malic '
            'acid max 0.4 g/L at packaging, base yield 50 hl/ha (ceiling 58 hl/ha), minimum 9,000 vines/ha, '
            'irrigation and wood chips prohibited, and minimum ageing until 15 June of the year following harvest (consumer release from 30 June, cahier IX.1h/IX.5b).'
        ),
        'grapes': (
            'Principal variety: Pinot Noir N. Accessory varieties: Chardonnay B, Pinot Blanc B, and Pinot Gris G, '
            'permitted only co-planted in the vineyard up to 15% total per parcel (cahier V).'
        ),
        'levels': (
            'Optional complementary geographical denomination (DGC) « Côte de Beaune » within village AOC '
            'Chorey-lès-Beaune, reserved for still red wines. INAO’s delimitation layer « Chorey-lès-Beaune ou '
            'Chorey-lès-Beaune Côte de Beaune » maps the village parcel area eligible for red wines labelled '
            'under either wording.'
        ),
        'area': (
            'Delimited parcel area within the commune of Chorey-lès-Beaune (Côte-d’Or, Côte de Beaune, Burgundy), '
            'lying on gently sloping, gravelly alluvial fans just north-east of Beaune and east of Aloxe-Corton '
            'and Savigny-lès-Beaune.'
        ),
        'year': 1970,
        'year_note': 'AOC Chorey-lès-Beaune established as a standalone village AOC in 1970 (INAO product sheet notes 1937 Côte de Beaune-Villages lineage; cahier of 7 December 2011).',
        'hist': (
            'Vines in Chorey-lès-Beaune are attested as early as 706 (testament of Ansebert, Bishop of Autun, '
            'cited on the INAO product sheet). Long sold under neighbouring appellations, Chorey-lès-Beaune '
            'gained its standalone AOC in 1970; its current cahier des charges (7 December 2011, PDO-FR-A0659) '
            'authorises still red wines to append the complementary geographical denomination « Côte de Beaune ».'
        ),
        'dates': [
            {'year': 1970, 'event': 'Standalone AOC Chorey-lès-Beaune established (1970)'},
            {'year': 2011, 'event': 'Cahier des charges homologated (7 December 2011, PDO-FR-A0659)'},
        ],
        'srcs': [
            _s(
                'https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/5624',
                'Cahier des charges de l’AOC « Chorey-lès-Beaune » (7 décembre 2011, PDO-FR-A0659, eAmbrosia attachment 5624)',
                'INAO / Ministère de l’Agriculture, via European Commission eAmbrosia',
            ),
            _s(
                'https://www.inao.gouv.fr/produit/chorey-les-beaune-rouge-ou-chorey-les-beaune-cote-de-beaune-9417',
                'Fiche produit INAO : Chorey-lès-Beaune rouge ou Chorey-lès-Beaune Côte de Beaune',
                'Institut national de l’origine et de la qualité (INAO)',
            ),
        ],
        'try': [
            {'id': 'fr-chorey-les-beaune', 'why': 'Parent village AOC Chorey-lès-Beaune'},
            {'id': 'fr-savigny-les-beaune-ou-savigny-les-beaune-cote-de-beaune', 'why': 'Immediate western Côte de Beaune red-wine mention neighbour'},
            {'id': 'fr-aloxe-corton', 'why': 'Adjoining Côte de Beaune village AOC to the north-west'},
        ],
        'aliases': ['Chorey-lès-Beaune Côte de Beaune', 'Chorey-les-Beaune Cote de Beaune'],
    },
    {
        'id': 'fr-ladoix-ou-ladoix-cote-de-beaune',
        'local': 'Ladoix ou Ladoix Côte de Beaune',
        'parent': 'fr-ladoix',
        'parent_name': 'Ladoix',
        'wine': 'Ladoix Côte de Beaune (Côte de Beaune Red)',
        'colour': 'red',
        'tmode': 'red',
        'grape': 'Pinot Noir',
        'style': (
            'Still dry red wine from AOC Ladoix eligible to carry the optional complementary geographical '
            'denomination « Côte de Beaune » under Chapter I of the AOC Ladoix cahier des charges (amended by '
            'arrêté of 2 September 2026, JORF 5 September 2026). White wines of AOC Ladoix are excluded from '
            'this mention. Minimum grape sugar is 180 g/L must and minimum natural alcohol is 10.5% vol. '
            '(maximum 13.5% total after enrichment), base yield 50 hl/ha (ceiling 58 hl/ha), minimum 9,000 '
            'vines/ha, and irrigation prohibited.'
        ),
        'grapes': (
            'Principal variety: Pinot Noir N. Accessory varieties: Chardonnay B, Pinot Blanc B, and Pinot Gris G, '
            'permitted only co-planted in the vineyard up to 15% total per parcel (cahier V).'
        ),
        'levels': (
            'Optional complementary geographical denomination (DGC) « Côte de Beaune » within village AOC Ladoix, '
            'reserved for still red wines. INAO’s delimitation layer « Ladoix ou Ladoix Côte de Beaune » maps '
            'the village parcel area eligible for red wines labelled under either wording.'
        ),
        'area': (
            'Delimited red-wine parcel area at the northern entrance to the Côte de Beaune in Côte-d’Or, '
            'Burgundy, in the commune of Ladoix-Serrigny (cahier IV.1°; Aloxe-Corton and neighbouring communes '
            'are in the IV.3° immediate proximity area for vinification/ageing, not the IV.1° harvest area).'
        ),
        'year': 1937,
        'year_note': 'AOC Ladoix initially recognised 31 July 1937; amended cahier des charges homologated by arrêté of 2 September 2026 (JORF 5 September 2026).',
        'hist': (
            'AOC Ladoix was recognised by decree of 31 July 1937. Its cahier des charges (homologated in 2011 '
            'and amended by arrêté of 2 September 2026, JORF 5 September 2026) authorises still red wines of '
            'AOC Ladoix to append the complementary geographical denomination « Côte de Beaune ».'
        ),
        'dates': [
            {'year': 1937, 'event': 'AOC Ladoix recognised (31 July 1937)'},
            {'year': 2026, 'event': 'Amended AOC Ladoix cahier des charges homologated (2 September 2026, JORF 5 September 2026)'},
        ],
        'srcs': [
            _s(
                'https://extranet.inao.gouv.fr/fichier/pno-CDC-Ladoix-cn260212.pdf',
                'Cahier des charges de l’AOC Ladoix (PNO CN INAO du 12 février 2026; homologué par arrêté du 2 septembre 2026)',
                'Institut national de l’origine et de la qualité (INAO)',
            ),
            _s(
                'https://www.legifrance.gouv.fr/jorf/jo/id/JORFCONT000054796555',
                'JORF n° 0207 du 5 septembre 2026 — Arrêté du 2 septembre 2026 homologuant le cahier des charges de l’AOC Ladoix',
                'Légifrance / Journal officiel',
            ),
        ],
        'try': [
            {'id': 'fr-ladoix', 'why': 'Parent village AOC covering both red and white wines'},
            {'id': 'fr-ladoix-premier-cru', 'why': 'Collective premier cru tier of Ladoix (11 climats)'},
            {'id': 'fr-chorey-les-beaune-ou-chorey-les-beaune-cote-de-beaune', 'why': 'Adjoining Côte de Beaune red-wine mention immediately south'},
        ],
        'aliases': ['Ladoix Côte de Beaune', 'Ladoix Cote de Beaune'],
    },
    {
        'id': 'fr-maranges-ou-maranges-cote-de-beaune',
        'local': 'Maranges ou Maranges Côte de Beaune',
        'parent': 'fr-maranges',
        'parent_name': 'Maranges',
        'wine': 'Maranges Côte de Beaune (Côte de Beaune Red)',
        'colour': 'red',
        'tmode': 'red',
        'grape': 'Pinot Noir',
        'style': (
            'Still dry red wine from AOC Maranges eligible to carry the optional complementary geographical '
            'denomination « Côte de Beaune » under Chapter I of the cahier des charges (Décret n° 2011-1703 of '
            '30 November 2011, JORF 2 December 2011, PDO-FR-A0718). White wines of AOC Maranges are excluded '
            'from this mention. Minimum grape sugar is 180 g/L must and minimum natural alcohol is 10.5% vol. '
            '(maximum 13.5% total after enrichment), base yield 50 hl/ha (ceiling 58 hl/ha), minimum 9,000 '
            'vines/ha, and irrigation prohibited.'
        ),
        'grapes': (
            'Principal variety: Pinot Noir N. Accessory varieties: Chardonnay B, Pinot Blanc B, and Pinot Gris G, '
            'permitted only co-planted in the vineyard up to 15% total per parcel (cahier V).'
        ),
        'levels': (
            'Optional complementary geographical denomination (DGC) « Côte de Beaune » within village AOC '
            'Maranges, reserved for still red wines. INAO’s delimitation layer « Maranges ou Maranges Côte de '
            'Beaune » maps the village parcel area eligible for red wines labelled under either wording.'
        ),
        'area': (
            'Delimited red-wine parcel area across the three communes of Cheilly-lès-Maranges, Dezize-lès-Maranges, '
            'and Sampigny-lès-Maranges in Saône-et-Loire, forming the southernmost village appellation of the '
            'Côte de Beaune in Burgundy.'
        ),
        'year': 1989,
        'year_note': 'AOC Maranges recognised 23 May 1989; cahier des charges homologated by Décret n° 2011-1703 of 30 November 2011.',
        'hist': (
            'AOC Maranges was recognised on 23 May 1989, uniting the vineyards of Cheilly-lès-Maranges, '
            'Dezize-lès-Maranges, and Sampigny-lès-Maranges. Its current cahier des charges (Décret n° 2011-1703 '
            'of 30 November 2011) authorises still red wines to append the complementary geographical denomination '
            '« Côte de Beaune ».'
        ),
        'dates': [
            {'year': 1989, 'event': 'AOC Maranges recognised (23 May 1989)'},
            {'year': 2011, 'event': 'Cahier des charges homologated by Décret n° 2011-1703 (30 November 2011)'},
        ],
        'srcs': [
            _s(
                'https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/6015',
                'Cahier des charges de l’AOC « Maranges » (décret n° 2011-1703 du 30 novembre 2011, JORF 2 décembre 2011, PDO-FR-A0718)',
                'INAO / Ministère de l’Agriculture, via European Commission eAmbrosia',
            ),
            _s(
                'https://info.agriculture.gouv.fr/boagri/document_administratif-ad444512-1fcb-4224-9e1f-3dc537bd5b88',
                'BO Agri 5/9 décembre 2011 — Cahier des charges de l’AOC « Maranges » (décret n° 2011-1703)',
                'Ministère de l’Agriculture, Bulletin officiel',
            ),
        ],
        'try': [
            {'id': 'fr-maranges', 'why': 'Parent village AOC covering both red and white wines'},
            {'id': 'fr-maranges-premier-cru', 'why': 'Collective premier cru tier of Maranges (7 climats)'},
            {'id': 'fr-santenay-ou-santenay-cote-de-beaune', 'why': 'Immediate northern Côte de Beaune red-wine mention neighbour'},
        ],
        'aliases': ['Maranges Côte de Beaune', 'Maranges Cote de Beaune'],
    },
    {
        'id': 'fr-meursault-ou-meursault-cote-de-beaune',
        'local': 'Meursault ou Meursault Côte de Beaune',
        'parent': 'fr-meursault',
        'parent_name': 'Meursault',
        'wine': 'Meursault Côte de Beaune (Côte de Beaune Red)',
        'colour': 'red',
        'tmode': 'red',
        'grape': 'Pinot Noir',
        'style': (
            'Still dry red wine from AOC Meursault eligible to carry the optional complementary geographical '
            'denomination « Côte de Beaune » under Chapter I (II.4 & III) of the cahier des charges (homologated '
            'by arrêté of 4 June 2026, JORF 7 June 2026). Although Meursault is overwhelmingly white (~98%), '
            'the « Côte de Beaune » mention is reserved exclusively for still red wines. Minimum grape sugar is '
            '180 g/L must and minimum natural alcohol is 10.5% vol. (maximum 13.5% total after enrichment), base '
            'yield 50 hl/ha (ceiling 58 hl/ha), minimum 9,000 vines/ha, irrigation and wood chips prohibited, '
            'and minimum ageing until 15 March of the year following harvest (market release from 31 March).'
        ),
        'grapes': (
            'Principal variety: Pinot Noir N. Accessory varieties: Chardonnay B, Pinot Blanc B, and Pinot Gris G, '
            'permitted only co-planted in the vineyard up to 15% total per parcel; under the 4 June 2026 cahier, '
            'César N may also be trialled as an adaptation variety under an INAO convention (capped at 10% of '
            'estate area and 1 ha).'
        ),
        'levels': (
            'Optional complementary geographical denomination (DGC) « Côte de Beaune » within village AOC '
            'Meursault, reserved for still red wines. INAO’s delimitation layer « Meursault ou Meursault Côte '
            'de Beaune » maps the village parcel area eligible for red wines labelled under either wording.'
        ),
        'area': (
            'Delimited red-wine parcel area within the commune of Meursault (Côte-d’Or, Côte de Beaune, '
            'Burgundy), just south of Volnay and Auxey-Duresses and north of Puligny-Montrachet.'
        ),
        'year': 1937,
        'year_note': 'AOC Meursault recognised 31 July 1937; current cahier des charges homologated by arrêté of 4 June 2026 (JORF 7 June 2026).',
        'hist': (
            'AOC Meursault was recognised by decree of 31 July 1937. Its current cahier des charges (homologated '
            'by arrêté of 4 June 2026, JORF 7 June 2026, BO Agri 11 June 2026) authorises the small share of '
            'still red wines produced in Meursault to append the complementary geographical denomination '
            '« Côte de Beaune ».'
        ),
        'dates': [
            {'year': 1937, 'event': 'AOC Meursault recognised (31 July 1937)'},
            {'year': 2026, 'event': 'Cahier des charges updated and homologated by arrêté of 4 June 2026 (JORF 7 June 2026)'},
        ],
        'srcs': [
            _s(
                'https://info.agriculture.gouv.fr/boagri/document_administratif-f14f68d0-cb2a-49ca-9fa5-edd6b2828624/telechargement',
                'Cahier des charges de l’AOC Meursault (homologué par arrêté du 4 juin 2026, JORF 7 juin 2026, BO Agri 11 juin 2026)',
                'Ministère de l’Agriculture, Bulletin officiel',
            ),
            _s(
                'https://www.inao.gouv.fr/produit/meursault-rouge-ou-meursault-cote-de-beaune-25261',
                'Fiche produit INAO : Meursault rouge ou Meursault Côte de Beaune',
                'Institut national de l’origine et de la qualité (INAO)',
            ),
        ],
        'try': [
            {'id': 'fr-meursault', 'why': 'Parent village AOC Meursault (predominantly Chardonnay white)'},
            {'id': 'fr-meursault-premier-cru', 'why': 'Collective premier cru tier of Meursault (19 climats)'},
            {'id': 'fr-auxey-duresses-ou-auxey-duresses-cote-de-beaune', 'why': 'Immediate western Côte de Beaune red-wine mention neighbour'},
        ],
        'aliases': ['Meursault Côte de Beaune', 'Meursault Cote de Beaune'],
    },
    {
        'id': 'fr-puligny-montrachet-ou-puligny-montrachet-cote-de-beaune',
        'local': 'Puligny-Montrachet ou Puligny-Montrachet Côte de Beaune',
        'parent': 'fr-puligny-montrachet',
        'parent_name': 'Puligny-Montrachet',
        'wine': 'Puligny-Montrachet Côte de Beaune (Côte de Beaune Red)',
        'colour': 'red',
        'tmode': 'red',
        'grape': 'Pinot Noir',
        'style': (
            'Still dry red wine from AOC Puligny-Montrachet eligible to carry the optional complementary '
            'geographical denomination « Côte de Beaune » under Chapter I of the cahier des charges (Décret n° '
            '2011-1298 of 12 October 2011, JORF 14 October 2011). Red wine accounts for roughly 1% of '
            'Puligny-Montrachet output, and white wines are excluded from the « Côte de Beaune » mention. '
            'Minimum grape sugar is 180 g/L must and minimum natural alcohol is 10.5% vol. (maximum 13.5% total '
            'after enrichment), base yield 50 hl/ha (ceiling 58 hl/ha), minimum 9,000 vines/ha, irrigation and '
            'wood chips prohibited, and minimum ageing until 15 June of the year following harvest (market '
            'release from 30 June).'
        ),
        'grapes': (
            'Principal variety: Pinot Noir N. Accessory varieties: Chardonnay B, Pinot Blanc B, and Pinot Gris G, '
            'permitted only co-planted in the vineyard up to 15% total per parcel (cahier V).'
        ),
        'levels': (
            'Optional complementary geographical denomination (DGC) « Côte de Beaune » within village AOC '
            'Puligny-Montrachet, reserved for still red wines. INAO’s delimitation layer « Puligny-Montrachet ou '
            'Puligny-Montrachet Côte de Beaune » maps the village parcel area eligible for red wines labelled '
            'under either wording.'
        ),
        'area': (
            'Delimited red-wine parcel area within AOC Puligny-Montrachet (Côte-d’Or, Côte de Beaune, Burgundy), '
            'between Meursault to the north and Chassagne-Montrachet to the south.'
        ),
        'year': 1937,
        'year_note': 'AOC Puligny-Montrachet recognised 31 July 1937; cahier des charges homologated by Décret n° 2011-1298 of 12 October 2011.',
        'hist': (
            'AOC Puligny-Montrachet was recognised by decree of 31 July 1937. Its current cahier des charges '
            '(Décret n° 2011-1298 of 12 October 2011, JORF 14 October 2011) authorises still red wines of the '
            'appellation to append the complementary geographical denomination « Côte de Beaune ».'
        ),
        'dates': [
            {'year': 1937, 'event': 'AOC Puligny-Montrachet recognised (31 July 1937)'},
            {'year': 2011, 'event': 'Cahier des charges homologated by Décret n° 2011-1298 (12 October 2011)'},
        ],
        'srcs': [
            _s(
                'https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/4419',
                'Cahier des charges de l’AOC Puligny-Montrachet (homologué par décret n° 2011-1298 du 12 octobre 2011, JORF 14 octobre 2011)',
                'INAO / Ministère de l’Agriculture, via European Commission eAmbrosia',
            ),
        ],
        'try': [
            {'id': 'fr-puligny-montrachet', 'why': 'Parent village AOC Puligny-Montrachet (predominantly white)'},
            {'id': 'fr-puligny-montrachet-premier-cru', 'why': 'Collective premier cru tier of Puligny-Montrachet (17 climats)'},
            {'id': 'fr-meursault-ou-meursault-cote-de-beaune', 'why': 'Immediate northern Côte de Beaune red-wine mention neighbour'},
        ],
        'aliases': ['Puligny-Montrachet Côte de Beaune', 'Puligny-Montrachet Cote de Beaune'],
    },
    {
        'id': 'fr-saint-aubin-ou-saint-aubin-cote-de-beaune',
        'local': 'Saint-Aubin ou Saint-Aubin Côte de Beaune',
        'parent': 'fr-saint-aubin',
        'parent_name': 'Saint-Aubin',
        'wine': 'Saint-Aubin Côte de Beaune (Côte de Beaune Red)',
        'colour': 'red',
        'tmode': 'red',
        'grape': 'Pinot Noir',
        'style': (
            'Still dry red wine from AOC Saint-Aubin eligible to carry the optional complementary geographical '
            'denomination « Côte de Beaune » under Chapter I of the cahier des charges (Décret n° 2011-1764 of '
            '2 December 2011, modified by Décret n° 2013-1111 of 2 December 2013). White wines of AOC Saint-Aubin '
            'are excluded from this mention. Minimum grape sugar is 180 g/L must and minimum natural alcohol is '
            '10.5% vol. (maximum 13.5% total after enrichment), base yield 50 hl/ha (ceiling 58 hl/ha), minimum '
            '9,000 vines/ha, and irrigation prohibited.'
        ),
        'grapes': (
            'Principal variety: Pinot Noir N. Accessory varieties: Chardonnay B, Pinot Blanc B, and Pinot Gris G, '
            'permitted only co-planted in the vineyard up to 15% total per parcel (cahier V).'
        ),
        'levels': (
            'Optional complementary geographical denomination (DGC) « Côte de Beaune » within village AOC '
            'Saint-Aubin, reserved for still red wines. INAO’s delimitation layer « Saint-Aubin ou Saint-Aubin '
            'Côte de Beaune » maps the village parcel area eligible for red wines labelled under either wording.'
        ),
        'area': (
            'Delimited red-wine parcel area within the commune of Saint-Aubin (Côte-d’Or, Côte de Beaune, '
            'Burgundy), tucked into a steep limestone side valley immediately west of Puligny-Montrachet and '
            'Chassagne-Montrachet.'
        ),
        'year': 1937,
        'year_note': 'AOC Saint-Aubin recognised in 1937; cahier des charges homologated by Décret n° 2011-1764 (modified by Décret n° 2013-1111 of 2 December 2013).',
        'hist': (
            'AOC Saint-Aubin was recognised in 1937. Its current cahier des charges (Décret n° 2011-1764 of '
            '2 December 2011, modified by Décret n° 2013-1111 of 2 December 2013, BO MAAF n° 49 of 6 December '
            '2013) authorises still red wines of the appellation to append the complementary geographical '
            'denomination « Côte de Beaune ».'
        ),
        'dates': [
            {'year': 1937, 'event': 'AOC Saint-Aubin recognised (1937)'},
            {'year': 2011, 'event': 'Cahier des charges homologated by Décret n° 2011-1764 (2 December 2011)'},
            {'year': 2013, 'event': 'Cahier des charges modified by Décret n° 2013-1111 (2 December 2013)'},
        ],
        'srcs': [
            _s(
                'https://info.agriculture.gouv.fr/boagri/document_administratif-ebbf3fef-7ba9-449c-bbeb-75e54f694efb/telechargement',
                'Cahier des charges de l’AOC Saint-Aubin (décret n° 2011-1764 du 2 décembre 2011, modifié par décret n° 2013-1111 du 2 décembre 2013)',
                'Ministère de l’Agriculture, Bulletin officiel',
            ),
            _s(
                'https://www.inao.gouv.fr/produit/saint-aubin-rouge-ou-saint-aubin-cote-de-beaune-9988',
                'Fiche produit INAO : Saint-Aubin rouge ou Saint-Aubin Côte de Beaune',
                'Institut national de l’origine et de la qualité (INAO)',
            ),
        ],
        'try': [
            {'id': 'fr-saint-aubin', 'why': 'Parent village AOC Saint-Aubin (white and red)'},
            {'id': 'fr-saint-aubin-premier-cru', 'why': 'Collective premier cru tier of Saint-Aubin (30 climats)'},
            {'id': 'fr-puligny-montrachet-ou-puligny-montrachet-cote-de-beaune', 'why': 'Immediate eastern Côte de Beaune red-wine mention neighbour'},
        ],
        'aliases': ['Saint-Aubin Côte de Beaune', 'Saint-Aubin Cote de Beaune'],
    },
    {
        'id': 'fr-saint-romain-ou-saint-romain-cote-de-beaune',
        'local': 'Saint-Romain ou Saint-Romain Côte de Beaune',
        'parent': 'fr-saint-romain',
        'parent_name': 'Saint-Romain',
        'wine': 'Saint-Romain Côte de Beaune (Côte de Beaune Red)',
        'colour': 'red',
        'tmode': 'red',
        'grape': 'Pinot Noir',
        'style': (
            'Still dry red wine from AOC Saint-Romain eligible to carry the optional complementary geographical '
            'denomination « Côte de Beaune » under Chapter I of the cahier des charges (Décret n° 2011-1402 of '
            '26 October 2011; amended by arrêté of 10 December 2024, BO Agri n° 7 of 13 February 2025). White '
            'wines of Saint-Romain are excluded from this mention, and the appellation has no premier cru '
            'climats. Minimum grape sugar is 180 g/L must and minimum natural alcohol is 10.5% vol. (maximum '
            '13.5% total after enrichment), base yield 50 hl/ha (ceiling 58 hl/ha), minimum 9,000 vines/ha, and '
            'irrigation prohibited.'
        ),
        'grapes': (
            'Principal variety: Pinot Noir N. Accessory varieties: Chardonnay B, Pinot Blanc B, and Pinot Gris G, '
            'permitted only co-planted in the vineyard up to 15% total per parcel (cahier V).'
        ),
        'levels': (
            'Optional complementary geographical denomination (DGC) « Côte de Beaune » within village AOC '
            'Saint-Romain, reserved for still red wines. INAO’s delimitation layer « Saint-Romain ou Saint-Romain '
            'Côte de Beaune » maps the village parcel area eligible for red wines labelled under either wording.'
        ),
        'area': (
            'Delimited parcel area within the commune of Saint-Romain (Côte-d’Or, Côte de Beaune, Burgundy), '
            'set in a high-elevation valley cut into the Hautes-Côtes limestone plateau beneath steep cliffs '
            'west of Auxey-Duresses and Meursault.'
        ),
        'year': 1947,
        'year_note': 'AOC Saint-Romain recognised 14 October 1947; cahier des charges updated by arrêté of 10 December 2024 (BO Agri n° 7 of 13 February 2025).',
        'hist': (
            'AOC Saint-Romain was initially recognised by decree of 14 October 1947. Its cahier des charges '
            '(homologated by Décret n° 2011-1402 of 26 October 2011 and updated by arrêté of 10 December 2024, '
            'published in BO Agri n° 7 of 13 February 2025) authorises still red wines to append the '
            'complementary geographical denomination « Côte de Beaune ».'
        ),
        'dates': [
            {'year': 1947, 'event': 'AOC Saint-Romain recognised (14 October 1947)'},
            {'year': 2011, 'event': 'Cahier des charges homologated by Décret n° 2011-1402 (26 October 2011)'},
            {'year': 2024, 'event': 'Updated cahier des charges homologated by arrêté of 10 December 2024 (BO Agri 13 February 2025)'},
        ],
        'srcs': [
            _s(
                'https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/2714',
                'Cahier des charges de l’AOC « Saint-Romain » (décret n° 2011-1402 du 26 octobre 2011, PDO-FR-A0167, eAmbrosia attachment 2714)',
                'INAO / Ministère de l’Agriculture, via European Commission eAmbrosia',
            ),
            _s(
                'https://www.inao.gouv.fr/produit/saint-romain-rouge-ou-saint-romain-cote-de-beaune-22286',
                'Fiche produit INAO : Saint-Romain rouge ou Saint-Romain Côte de Beaune (arrêté du 10 décembre 2024, BO Agri 13 février 2025)',
                'Institut national de l’origine et de la qualité (INAO)',
            ),
        ],
        'try': [
            {'id': 'fr-saint-romain', 'why': 'Parent village AOC Saint-Romain'},
            {'id': 'fr-auxey-duresses-ou-auxey-duresses-cote-de-beaune', 'why': 'Immediate eastern Côte de Beaune red-wine mention neighbour'},
            {'id': 'fr-saint-aubin-ou-saint-aubin-cote-de-beaune', 'why': 'Adjoining high-valley Côte de Beaune red-wine mention to the south'},
        ],
        'aliases': ['Saint-Romain Côte de Beaune', 'Saint-Romain Cote de Beaune'],
    },
    {
        'id': 'fr-santenay-ou-santenay-cote-de-beaune',
        'local': 'Santenay ou Santenay Côte de Beaune',
        'parent': 'fr-santenay',
        'parent_name': 'Santenay',
        'wine': 'Santenay Côte de Beaune (Côte de Beaune Red)',
        'colour': 'red',
        'tmode': 'red',
        'grape': 'Pinot Noir',
        'style': (
            'Still dry red wine from AOC Santenay eligible to carry the optional complementary geographical '
            'denomination « Côte de Beaune » under Chapter I of the cahier des charges (Décret n° 2011-1765 of '
            '2 December 2011, JORF 6 December 2011, PDO-FR-A0589). White wines of AOC Santenay are excluded '
            'from this mention. Minimum grape sugar is 180 g/L must and minimum natural alcohol is 10.5% vol. '
            '(maximum 13.5% total after enrichment), base yield 50 hl/ha (ceiling 58 hl/ha), minimum 9,000 '
            'vines/ha, and irrigation prohibited.'
        ),
        'grapes': (
            'Principal variety: Pinot Noir N. Accessory varieties: Chardonnay B, Pinot Blanc B, and Pinot Gris G, '
            'permitted only co-planted in the vineyard up to 15% total per parcel (cahier V).'
        ),
        'levels': (
            'Optional complementary geographical denomination (DGC) « Côte de Beaune » within village AOC '
            'Santenay, reserved for still red wines. INAO’s delimitation layer « Santenay ou Santenay Côte de '
            'Beaune » maps the village parcel area eligible for red wines labelled under either wording.'
        ),
        'area': (
            'Delimited red-wine parcel area across the communes of Santenay (Côte-d’Or) and Remigny '
            '(Saône-et-Loire) at the southern end of the Côte de Beaune, between Chassagne-Montrachet and Maranges.'
        ),
        'year': 1936,
        'year_note': 'AOC Santenay recognised 8 December 1936; cahier des charges homologated by Décret n° 2011-1765 of 2 December 2011.',
        'hist': (
            'AOC Santenay was initially recognised by decree of 8 December 1936. Its current cahier des charges '
            '(Décret n° 2011-1765 of 2 December 2011, JORF 6 December 2011, PDO-FR-A0589) authorises still red '
            'wines of the appellation to append the complementary geographical denomination « Côte de Beaune ».'
        ),
        'dates': [
            {'year': 1936, 'event': 'AOC Santenay recognised (8 December 1936)'},
            {'year': 2011, 'event': 'Cahier des charges homologated by Décret n° 2011-1765 (2 December 2011)'},
        ],
        'srcs': [
            _s(
                'https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/4582',
                'Cahier des charges de l’AOC Santenay (décret n° 2011-1765 du 2 décembre 2011, JORF 6 décembre 2011, PDO-FR-A0589)',
                'INAO / Ministère de l’Agriculture, via European Commission eAmbrosia',
            ),
            _s(
                'https://www.inao.gouv.fr/node/587',
                'Fiche produit INAO : Santenay (communes de Santenay et Remigny)',
                'Institut national de l’origine et de la qualité (INAO)',
            ),
        ],
        'try': [
            {'id': 'fr-santenay', 'why': 'Parent village AOC covering both red and white wines'},
            {'id': 'fr-santenay-premier-cru', 'why': 'Collective premier cru tier of Santenay (12 climats)'},
            {'id': 'fr-maranges-ou-maranges-cote-de-beaune', 'why': 'Immediate southern Côte de Beaune red-wine mention neighbour'},
        ],
        'aliases': ['Santenay Côte de Beaune', 'Santenay Cote de Beaune'],
    },
    {
        'id': 'fr-savigny-les-beaune-ou-savigny-les-beaune-cote-de-beaune',
        'local': 'Savigny-lès-Beaune ou Savigny-lès-Beaune Côte de Beaune',
        'parent': 'fr-savigny-les-beaune',
        'parent_name': 'Savigny-lès-Beaune',
        'wine': 'Savigny-lès-Beaune Côte de Beaune (Côte de Beaune Red)',
        'colour': 'red',
        'tmode': 'red',
        'grape': 'Pinot Noir',
        'style': (
            'Still dry red wine from AOC Savigny-lès-Beaune eligible to carry the optional complementary '
            'geographical denomination « Côte de Beaune » under Chapter I of the cahier des charges (Décret n° '
            '2011-1792 of 5 December 2011, JORF 7 December 2011, PDO-FR-A0660). White wines of AOC '
            'Savigny-lès-Beaune are excluded from this mention. Minimum grape sugar is 180 g/L must and minimum '
            'natural alcohol is 10.5% vol. (maximum 13.5% total after enrichment), base yield 50 hl/ha (ceiling '
            '58 hl/ha), minimum 9,000 vines/ha, and irrigation prohibited.'
        ),
        'grapes': (
            'Principal variety: Pinot Noir N. Accessory varieties: Chardonnay B, Pinot Blanc B, and Pinot Gris G, '
            'permitted only co-planted in the vineyard up to 15% total per parcel (cahier V).'
        ),
        'levels': (
            'Optional complementary geographical denomination (DGC) « Côte de Beaune » within village AOC '
            'Savigny-lès-Beaune, reserved for still red wines. INAO’s delimitation layer « Savigny-lès-Beaune ou '
            'Savigny-lès-Beaune Côte de Beaune » maps the village parcel area eligible for red wines labelled '
            'under either wording.'
        ),
        'area': (
            'Delimited red-wine parcel area within the commune of Savigny-lès-Beaune (Côte-d’Or, Côte de Beaune, '
            'Burgundy), occupying both sides of the Rhoin valley immediately north-west of Beaune and west of '
            'Chorey-lès-Beaune.'
        ),
        'year': 1937,
        'year_note': 'AOC Savigny-lès-Beaune recognised 31 July 1937; cahier des charges homologated by Décret n° 2011-1792 of 5 December 2011.',
        'hist': (
            'AOC Savigny-lès-Beaune was recognised in 1937, with its parcel areas approved by INAO on '
            '14 February 1985. Its current cahier des charges (Décret n° 2011-1792 of 5 December 2011, JORF '
            '7 December 2011, PDO-FR-A0660) authorises still red wines of the appellation to append the '
            'complementary geographical denomination « Côte de Beaune ».'
        ),
        'dates': [
            {'year': 1937, 'event': 'AOC Savigny-lès-Beaune recognised (31 July 1937)'},
            {'year': 1985, 'event': 'Savigny-lès-Beaune parcel areas approved by INAO (14 February 1985)'},
            {'year': 2011, 'event': 'Cahier des charges homologated by Décret n° 2011-1792 (5 December 2011)'},
        ],
        'srcs': [
            _s(
                'https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/5370',
                'Cahier des charges de l’AOC Savigny-lès-Beaune (décret n° 2011-1792 du 5 décembre 2011, JORF 7 décembre 2011, PDO-FR-A0660)',
                'INAO / Ministère de l’Agriculture, via European Commission eAmbrosia',
            ),
            _s(
                'https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000024926335/2011-12-07',
                'Décret n° 2011-1792 du 5 décembre 2011 homologuant le cahier des charges de l’AOC Savigny-lès-Beaune (JORF 7 décembre 2011)',
                'Légifrance / Journal officiel',
            ),
        ],
        'try': [
            {'id': 'fr-savigny-les-beaune', 'why': 'Parent village AOC covering both red and white wines'},
            {'id': 'fr-savigny-les-beaune-premier-cru', 'why': 'Collective premier cru tier of Savigny-lès-Beaune (22 climats)'},
            {'id': 'fr-chorey-les-beaune-ou-chorey-les-beaune-cote-de-beaune', 'why': 'Immediate eastern Côte de Beaune red-wine mention neighbour'},
        ],
        'aliases': ['Savigny-lès-Beaune Côte de Beaune', 'Savigny-les-Beaune Cote de Beaune'],
    },
]


def apply_fr_cdb():
    sp = ROOT / 'data/web/search.json'
    sj = json.loads(sp.read_text('utf8'))
    by_s = {(x['k'], x['id']): x for x in sj}

    for row in FR_CDB:
        rid = row['id']
        p = ROOT / f'data/regions/{rid}.json'
        d = json.loads(p.read_text('utf8'))

        if 'classification' in d and isinstance(d['classification'], dict):
            d['classification']['year_created'] = {
                'value': row['year'],
                'note': row['year_note'],
            }
            d['classification']['status_note'] = (
                f"Red-wine complementary geographical denomination (« Côte de Beaune ») within AOC {row['parent_name']}"
            )
            d['classification']['tier_note'] = (
                f"Optional red-wine complementary geographical denomination (« Côte de Beaune ») of AOC "
                f"{row['parent_name']}; INAO’s « {row['local']} » layer maps the village parcel area eligible "
                f"for red wines labelled with or without « Côte de Beaune »."
            )

        d['history'] = {
            'text': row['hist'],
            'key_dates': row['dates'],
            'sources': row['srcs'],
        }
        p.write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')

        if ('region', rid) in by_s:
            se = by_s['region', rid]
            norms = list(se.get('n', []))
            for a in row['aliases']:
                na = b11.norm(a)
                if na not in norms:
                    norms.append(na)
            se['n'] = norms

    sp.write_text(json.dumps(sj, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    apply_fr_cdb()
    print(f'{len(FR_CDB)} Côte de Beaune complementary geographical denomination layers updated (10/10 COMPLETE)')
