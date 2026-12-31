"""Tier 13, South Africa Pack 2 — All 19 Remaining WO Districts & 3 UK-Registered PGIs,
group 171 (30 Dec 2026): +22 curated guides (1,830 curated total; ZA now 63/153 curated —
all Geographical Units, Regions, Districts and PGIs complete).

Covers all 19 remaining South African WO Districts (February 2026 SAWIS/WOSA list):
  1. za-breedekloof (Breede River Valley)
  2. za-cape-town (Coastal Region)
  3. za-central-drakensberg (KwaZulu-Natal)
  4. za-citrusdal-mountain (Olifants River)
  5. za-citrusdal-valley (Olifants River)
  6. za-douglas (Northern Cape)
  7. za-langeberg-garcia (Klein Karoo)
  8. za-lions-river (KwaZulu-Natal)
  9. za-lower-duivenhoks-river (Cape South Coast)
 10. za-lower-orange-river-central-orange-river (Northern Cape)
 11. za-lutzville-valley (Coastal Region)
 12. za-nuveld-karoo (Western Cape)
 13. za-overberg (Cape South Coast)
 14. za-plettenberg-bay (Cape South Coast)
 15. za-prince-albert (Western Cape)
 16. za-still-bay (Cape South Coast)
 17. za-sutherland-karoo (Karoo-Hoogland, Northern Cape)
 18. za-swellendam (Cape South Coast)
 19. za-worcester (Breede River Valley)

And all 3 UK GI register PGIs (DEFRA, registered 31 December 2020; not on the Feb 2026 WO list):
 20. za-boberg
 21. za-stilbaai-east
 22. za-tygerberg

Sources (official only, accessed 2026-12-30):
  - Production areas defined in terms of the Wine of Origin Scheme (February 2026),
    Wine Certification Authority / SAWIS (via WOSA)
  - Wine Law: Liquor Products Act 60 of 1989, Regulations & Wine of Origin Scheme, SAWIS
  - Wine of Origin scheme & Winelands of South Africa, Wines of South Africa (WOSA)
  - UK Geographical Indications Register (DEFRA, GOV.UK) for Boberg, Stilbaai East & Tygerberg

Run after t13_za1_g170.py, before build_curated.py. Safe to run again: idempotent.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT
from t13_za1_g170 import (
    ACC,
    NO_SINGLE_GRAPE_LIST,
    SRCS_BASE,
    SRCS_WL,
    WO_RULE_BASE,
    ZA_PROD_FEB26,
)


def _uk_gi(slug, name):
    return {
        'url': f'https://www.gov.uk/protected-food-drink-names/{slug}',
        'title': f'UK GI register: {name}',
        'publisher': 'DEFRA, UK geographical indications register (GOV.UK)',
        'accessed': ACC,
        'tier': 'official',
    }


UK_BOBERG = _uk_gi('boberg', 'Boberg')
UK_STILBAAI = _uk_gi('stilbaai-east', 'Stilbaai East')
UK_TYGERBERG = _uk_gi('tygerberg', 'Tygerberg')

ZA_GG_BOBERG_2019 = {
    'url': 'https://www.gov.za/sites/default/files/gcis_document/201902/42217bon13.pdf',
    'title': 'Board Notice 13 of 2019: Repeals Production Area: Boberg (Government Gazette No. 42217, 8 February 2019)',
    'publisher': 'Wine and Spirit Board / Government Gazette of South Africa (gov.za)',
    'accessed': '2026-12-31',
    'tier': 'official',
}
ZA_SAWIS_2018 = {
    'url': 'https://www.sawis.co.za/cert/download/Production_areas_-_Jul2018.pdf',
    'title': 'Production areas defined in terms of the Wine of Origin Scheme (20 April 2018, noting Tygerberg repealed 26 May 2017)',
    'publisher': 'SAWIS (South African Wine Industry Information & Systems)',
    'accessed': '2026-12-31',
    'tier': 'official',
}
ZA_GG_STILLBAY_2026 = {
    'url': 'https://www.gov.za/sites/default/files/gcis_document/202603/54417bn897.pdf',
    'title': 'Board Notice 897 of 2026: Defining of Production Area: Still Bay/Stilbaai and Repealing of Still Bay East/Stilbaai-Oos (Government Gazette No. 54417, 27 March 2026)',
    'publisher': 'Wine Certification Authority / Government Gazette of South Africa (gov.za)',
    'accessed': '2026-12-31',
    'tier': 'official',
}

# Each entry:
#   id, local, level_label, colour, grape_short, grapes_txt, style_txt,
#   levels_txt, area_txt, history_txt, try_list, aliases, srcs, is_pgi
ZA_PACK2 = [
    (
        'za-breedekloof', 'Breedekloof', 'WO district',
        'Red, white and rosé', 'Any designated WO cultivar',
        NO_SINGLE_GRAPE_LIST,
        'Inland Breede River Valley district characterised by vineyards on alluvial valley soils over river stones with varied mesoclimates across its river valleys; WO law sets no single wine style (WOSA).',
        f'Breedekloof WO district (within Breede River Valley, Western Cape; February 2026 list): incorporates 2 wards (Goudini and Slanghoek). {WO_RULE_BASE}',
        'Covers a large portion of the Breede River Valley and its tributaries in the Western Cape, including the Goudini and Slanghoek wards (WOSA).',
        'Breedekloof is a demarcated Wine of Origin district in South Africa’s Breede River Valley (Western Cape) under the Liquor Products Act 60 of 1989, incorporating the Goudini and Slanghoek wards on alluvial river-stone valley soils (WOSA; February 2026 production areas list).',
        [
            {'id': 'za-breede-river-valley', 'why': 'Parent Breede River Valley WO region'},
            {'id': 'za-worcester', 'why': 'Neighbouring Breede River Valley WO district'},
            {'id': 'za-robertson', 'why': 'Downstream Breede River Valley WO district'},
        ],
        ['Breedekloof', 'Breedekloof WO'],
        SRCS_WL, False,
    ),
    (
        'za-cape-town', 'Cape Town', 'WO district',
        'Red, white and rosé', 'Sauvignon Blanc, Chardonnay, Cabernet Sauvignon',
        'South African Wine of Origin law sets no exclusive grape list per area. WOSA notes Sauvignon Blanc and Semillon in cool maritime Cape Point/Constantia pockets alongside Sauvignon Blanc, Chardonnay, Merlot, Cabernet Sauvignon and red blends in Durbanville and Philadelphia.',
        'Cool maritime Coastal Region district around Cape Town encompassing Constantia (historic dessert and cool-climate white wines), Cape Point, Hout Bay, Durbanville and Philadelphia (WOSA).',
        f'Cape Town / Kaapstad WO district (within Coastal Region, Western Cape; February 2026 list): incorporates 4 wards (Constantia, Durbanville, Hout Bay and Philadelphia). {WO_RULE_BASE}',
        'Western Cape around Cape Town — extends up to 36 km from the Cape Town CBD across Constantia, Hout Bay, Durbanville and Philadelphia, moderated by False Bay and Atlantic sea breezes (WOSA).',
        'Cape Town (Afrikaans: Kaapstad) is a demarcated Wine of Origin district in South Africa’s Coastal Region under the Liquor Products Act 60 of 1989, uniting the Constantia, Durbanville, Hout Bay and Philadelphia wards (WOSA; February 2026 list).',
        [
            {'id': 'za-constantia', 'why': 'Historic Constantia ward within Cape Town WO district'},
            {'id': 'za-durbanville', 'why': 'Cool northern hills ward within Cape Town WO district'},
            {'id': 'za-coastal-region', 'why': 'Parent Coastal Region WO region'},
        ],
        ['Cape Town', 'Cape Town WO', 'Kaapstad'],
        SRCS_WL, False,
    ),
    (
        'za-central-drakensberg', 'Central Drakensberg', 'WO district',
        'Red, white and rosé', 'Any designated WO cultivar',
        NO_SINGLE_GRAPE_LIST,
        'Demarcated Wine of Origin district in the KwaZulu-Natal geographical unit with no nested wards; WO law sets no single wine style or colour.',
        f'Central Drakensberg / Sentraal-Drakensberg WO district (within KwaZulu-Natal geographical unit; February 2026 list): no nested wards listed. {WO_RULE_BASE}',
        'Central Drakensberg area within the KwaZulu-Natal Wine of Origin geographical unit, eastern South Africa.',
        'Central Drakensberg (Afrikaans: Sentraal-Drakensberg) is a demarcated Wine of Origin district within South Africa’s KwaZulu-Natal geographical unit under the Liquor Products Act 60 of 1989 (February 2026 SAWIS/WOSA production areas list).',
        [
            {'id': 'za-kwazulu-natal', 'why': 'Parent KwaZulu-Natal WO geographical unit'},
            {'id': 'za-lions-river', 'why': 'Fellow KwaZulu-Natal WO district'},
            {'id': 'za-free-state', 'why': 'Neighbouring inland WO geographical unit'},
        ],
        ['Central Drakensberg', 'Central Drakensberg WO', 'Sentraal-Drakensberg'],
        SRCS_BASE, False,
    ),
    (
        'za-citrusdal-mountain', 'Citrusdal Mountain', 'WO district',
        'Red, white and rosé', 'Any designated WO cultivar',
        NO_SINGLE_GRAPE_LIST,
        'Mountainous Wine of Origin district within the Olifants River region incorporating the higher-lying Piekenierskloof ward; WO law sets no single wine style.',
        f'Citrusdal Mountain / Citrusdalberg WO district (within Olifants River, Western Cape; February 2026 list): incorporates 1 ward (Piekenierskloof). {WO_RULE_BASE}',
        'Mountain slopes above the southern Olifants River valley in the Western Cape, including the Piekenierskloof ward (WOSA).',
        'Citrusdal Mountain (Afrikaans: Citrusdalberg) is a demarcated Wine of Origin district in South Africa’s Olifants River region under the Liquor Products Act 60 of 1989, encompassing the elevated Piekenierskloof ward (February 2026 SAWIS/WOSA list).',
        [
            {'id': 'za-piekenierskloof', 'why': 'High-altitude ward within Citrusdal Mountain WO district'},
            {'id': 'za-olifants-river', 'why': 'Parent Olifants River WO region'},
            {'id': 'za-citrusdal-valley', 'why': 'Adjacent valley-floor WO district in Olifants River'},
        ],
        ['Citrusdal Mountain', 'Citrusdal Mountain WO', 'Citrusdalberg'],
        SRCS_WL, False,
    ),
    (
        'za-citrusdal-valley', 'Citrusdal Valley', 'WO district',
        'Red, white and rosé', 'Any designated WO cultivar',
        NO_SINGLE_GRAPE_LIST,
        'Southern Olifants River valley district on sandy alluvial soils from surrounding Table Mountain sandstone mountains, irrigated from the Clanwilliam dam; WO law sets no single wine style (WOSA).',
        f'Citrusdal Valley / Citrusdal Vallei WO district (within Olifants River, Western Cape; February 2026 list): no nested wards listed. {WO_RULE_BASE}',
        'Southern reaches of the Olifants River valley up to Clanwilliam in the Western Cape, on sandy alluvial soils derived from Table Mountain sandstone (WOSA).',
        'Citrusdal Valley (Afrikaans: Citrusdal Vallei) is a demarcated Wine of Origin district in South Africa’s Olifants River region under the Liquor Products Act 60 of 1989, lying along the southern Olifants River valley up to Clanwilliam (WOSA; February 2026 list).',
        [
            {'id': 'za-olifants-river', 'why': 'Parent Olifants River WO region'},
            {'id': 'za-citrusdal-mountain', 'why': 'Adjacent mountainous WO district in Olifants River'},
            {'id': 'za-cederberg', 'why': 'High-elevation mountain ward east of the Citrusdal valley'},
        ],
        ['Citrusdal Valley', 'Citrusdal Valley WO', 'Citrusdal Vallei'],
        SRCS_WL, False,
    ),
    (
        'za-douglas', 'Douglas', 'WO district',
        'Red, white and rosé', 'Any designated WO cultivar',
        NO_SINGLE_GRAPE_LIST,
        'Inland Northern Cape Wine of Origin district with no nested wards; WO law sets no single wine style or colour.',
        f'Douglas WO district (within Northern Cape geographical unit; February 2026 list): no nested wards listed. {WO_RULE_BASE}',
        'Douglas area within the Northern Cape Wine of Origin geographical unit, South Africa.',
        'Douglas is a demarcated Wine of Origin district within South Africa’s Northern Cape geographical unit under the Liquor Products Act 60 of 1989 (February 2026 SAWIS/WOSA production areas list).',
        [
            {'id': 'za-northern-cape', 'why': 'Parent Northern Cape WO geographical unit'},
            {'id': 'za-lower-orange-river-central-orange-river', 'why': 'Fellow Northern Cape river-valley WO district'},
            {'id': 'za-karoo-hoogland', 'why': 'Northern Cape WO region'},
        ],
        ['Douglas', 'Douglas WO', 'Douglas Northern Cape'],
        SRCS_BASE, False,
    ),
    (
        'za-langeberg-garcia', 'Langeberg-Garcia', 'WO district',
        'Red, white and rosé', 'Any designated WO cultivar',
        NO_SINGLE_GRAPE_LIST,
        'Demarcated Wine of Origin district within the Klein Karoo region with no nested wards; WO law sets no single wine style or colour.',
        f'Langeberg-Garcia WO district (within Klein Karoo, Western Cape; February 2026 list): no nested wards listed. {WO_RULE_BASE}',
        'Langeberg-Garcia area within the Klein Karoo Wine of Origin region, Western Cape, South Africa.',
        'Langeberg-Garcia is a demarcated Wine of Origin district in South Africa’s Klein Karoo region (Western Cape) under the Liquor Products Act 60 of 1989 (February 2026 SAWIS/WOSA production areas list).',
        [
            {'id': 'za-klein-karoo', 'why': 'Parent Klein Karoo WO region'},
            {'id': 'za-calitzdorp', 'why': 'Fellow Klein Karoo WO district'},
            {'id': 'za-swellendam', 'why': 'Neighbouring Cape South Coast WO district across the Langeberg'},
        ],
        ['Langeberg-Garcia', 'Langeberg Garcia', 'Langeberg-Garcia WO'],
        SRCS_BASE, False,
    ),
    (
        'za-lions-river', 'Lions River', 'WO district',
        'Red, white and rosé', 'Any designated WO cultivar',
        NO_SINGLE_GRAPE_LIST,
        'Demarcated Wine of Origin district in the KwaZulu-Natal geographical unit with no nested wards; WO law sets no single wine style or colour.',
        f'Lions River WO district (within KwaZulu-Natal geographical unit; February 2026 list): no nested wards listed. {WO_RULE_BASE}',
        'Lions River area in the Midlands of KwaZulu-Natal, eastern South Africa.',
        'Lions River is a demarcated Wine of Origin district within South Africa’s KwaZulu-Natal geographical unit under the Liquor Products Act 60 of 1989 (February 2026 SAWIS/WOSA production areas list).',
        [
            {'id': 'za-kwazulu-natal', 'why': 'Parent KwaZulu-Natal WO geographical unit'},
            {'id': 'za-central-drakensberg', 'why': 'Fellow KwaZulu-Natal WO district'},
            {'id': 'za-free-state', 'why': 'Neighbouring inland WO geographical unit'},
        ],
        ['Lions River', 'Lions River WO'],
        SRCS_BASE, False,
    ),
    (
        'za-lower-duivenhoks-river', 'Lower Duivenhoks River', 'WO district',
        'Red, white and rosé', 'Any designated WO cultivar',
        NO_SINGLE_GRAPE_LIST,
        'Demarcated Wine of Origin district in the Cape South Coast region with no nested wards; WO law sets no single wine style or colour.',
        f'Lower Duivenhoks River / Benede Duivenhoksrivier WO district (within Cape South Coast, Western Cape; February 2026 list): no nested wards listed. {WO_RULE_BASE}',
        'Lower Duivenhoks River area in the Cape South Coast region, Western Cape, South Africa.',
        'Lower Duivenhoks River (Afrikaans: Benede Duivenhoksrivier) is a demarcated Wine of Origin district in South Africa’s Cape South Coast region under the Liquor Products Act 60 of 1989 (February 2026 SAWIS/WOSA list).',
        [
            {'id': 'za-cape-south-coast', 'why': 'Parent Cape South Coast WO region'},
            {'id': 'za-still-bay', 'why': 'Neighbouring Cape South Coast WO district to the east'},
            {'id': 'za-swellendam', 'why': 'Neighbouring Cape South Coast WO district to the west'},
        ],
        ['Lower Duivenhoks River', 'Lower Duivenhoks River WO', 'Benede Duivenhoksrivier'],
        SRCS_BASE, False,
    ),
    (
        'za-lower-orange-river-central-orange-river', 'Lower Orange River/Central Orange River', 'WO district',
        'Red, white and rosé', 'Any designated WO cultivar',
        NO_SINGLE_GRAPE_LIST,
        'Inland Northern Cape river-valley Wine of Origin district encompassing five Orange River wards; WO law sets no single wine style or colour.',
        f'Central Orange River / Sentraal-Oranjerivier (Lower Orange River) WO district (within Northern Cape geographical unit; February 2026 list): incorporates 5 wards (Groblershoop, Grootdrink, Kakamas, Keimoes and Upington). {WO_RULE_BASE}',
        'Along the Orange River in the Northern Cape province of South Africa, covering the Groblershoop, Grootdrink, Kakamas, Keimoes and Upington wards.',
        'Central Orange River (Afrikaans: Sentraal-Oranjerivier; also listed as Lower Orange River/Central Orange River) is a demarcated Wine of Origin district in South Africa’s Northern Cape geographical unit under the Liquor Products Act 60 of 1989, encompassing Groblershoop, Grootdrink, Kakamas, Keimoes and Upington (February 2026 list).',
        [
            {'id': 'za-northern-cape', 'why': 'Parent Northern Cape WO geographical unit'},
            {'id': 'za-douglas', 'why': 'Fellow Northern Cape WO district'},
            {'id': 'za-karoo-hoogland', 'why': 'Northern Cape WO region'},
        ],
        ['Lower Orange River', 'Central Orange River', 'Lower Orange River/Central Orange River', 'Sentraal-Oranjerivier'],
        SRCS_BASE, False,
    ),
    (
        'za-lutzville-valley', 'Lutzville Valley', 'WO district',
        'Red, white and rosé', 'Any designated WO cultivar',
        NO_SINGLE_GRAPE_LIST,
        'Atlantic-influenced West Coast district within the Coastal Region incorporating the cool Koekenaap ward for slow-ripening grapes; WO law sets no single wine style (WOSA).',
        f'Lutzville Valley / Lutzville Vallei WO district (within Coastal Region, Western Cape; February 2026 list): incorporates 1 ward (Koekenaap). {WO_RULE_BASE}',
        'Northern West Coast within the Coastal Region, Western Cape, incorporating the cool coastal Koekenaap ward near the cold Atlantic Ocean (WOSA).',
        'Lutzville Valley (Afrikaans: Lutzville Vallei) is a demarcated Wine of Origin district in South Africa’s Coastal Region under the Liquor Products Act 60 of 1989, incorporating the sea-influenced Koekenaap ward (WOSA; February 2026 list).',
        [
            {'id': 'za-coastal-region', 'why': 'Parent Coastal Region WO region'},
            {'id': 'za-olifants-river', 'why': 'Adjacent Olifants River WO region immediately inland'},
            {'id': 'za-swartland', 'why': 'Coastal Region WO district further south'},
        ],
        ['Lutzville Valley', 'Lutzville Valley WO', 'Lutzville Vallei'],
        SRCS_WL, False,
    ),
    (
        'za-nuveld-karoo', 'Nuveld-Karoo', 'WO district',
        'Red, white and rosé', 'Any designated WO cultivar',
        NO_SINGLE_GRAPE_LIST,
        'Standalone Western Cape Wine of Origin district outside the five main regions, with no nested wards; WO law sets no single wine style or colour.',
        f'Nuveld-Karoo WO district (directly within Western Cape geographical unit; February 2026 list): no nested wards listed. {WO_RULE_BASE}',
        'Nuveld-Karoo area directly within the Western Cape Wine of Origin geographical unit, South Africa.',
        'Nuveld-Karoo is a standalone Wine of Origin district directly within South Africa’s Western Cape geographical unit under the Liquor Products Act 60 of 1989 (February 2026 SAWIS/WOSA production areas list).',
        [
            {'id': 'za-western-cape', 'why': 'Parent Western Cape WO geographical unit'},
            {'id': 'za-prince-albert', 'why': 'Fellow standalone Karoo-edge district in Western Cape'},
            {'id': 'za-karoo-hoogland', 'why': 'Neighbouring Karoo-Hoogland WO region in Northern Cape'},
        ],
        ['Nuveld-Karoo', 'Nuveld Karoo', 'Nuveld-Karoo WO'],
        SRCS_BASE, False,
    ),
    (
        'za-overberg', 'Overberg', 'WO district',
        'Red, white and rosé', 'Any designated WO cultivar',
        NO_SINGLE_GRAPE_LIST,
        'Southerly Cape South Coast Wine of Origin district encompassing five cool-to-temperate inland and coastal wards including Klein River near Stanford and Elandskloof; WO law sets no single wine style (WOSA).',
        f'Overberg WO district (within Cape South Coast, Western Cape; February 2026 list): incorporates 5 wards (Elandskloof/Kaaimansgat, Greyton, Klein River/Kleinrivier, Shaw’s Mountain and Theewater). {WO_RULE_BASE}',
        'Southerly Western Cape within the Cape South Coast region, encompassing the Elandskloof, Greyton, Klein River, Shaw’s Mountain and Theewater wards (WOSA; February 2026 list).',
        'Overberg is a demarcated Wine of Origin district in South Africa’s Cape South Coast region under the Liquor Products Act 60 of 1989, incorporating Elandskloof/Kaaimansgat, Greyton, Klein River, Shaw’s Mountain and Theewater (WOSA; February 2026 list).',
        [
            {'id': 'za-cape-south-coast', 'why': 'Parent Cape South Coast WO region'},
            {'id': 'za-walker-bay', 'why': 'Adjacent coastal Cape South Coast WO district'},
            {'id': 'za-elgin', 'why': 'Adjacent high-altitude Cape South Coast WO district'},
        ],
        ['Overberg', 'Overberg WO'],
        SRCS_WL, False,
    ),
    (
        'za-plettenberg-bay', 'Plettenberg Bay', 'WO district',
        'Red, white and rosé', 'Sauvignon Blanc',
        'South African Wine of Origin law sets no exclusive grape list per area. WOSA notes that the cool coastal climate and high-carbon soils are proving ideal for Sauvignon Blanc.',
        'Easternmost Cape South Coast pioneering cool coastal district (first vines planted in 2000), ~3 km from the sea in mountainous terrain; WOSA highlights Sauvignon Blanc (WO law sets no single mandatory style).',
        f'Plettenberg Bay / Plettenbergbaai WO district (within Cape South Coast, Western Cape; February 2026 list): no nested wards listed. {WO_RULE_BASE}',
        'Mountainous coastal terrain about 20 km east of Plettenberg Bay and ~3 km from the sea along the eastern Cape South Coast, Western Cape (WOSA).',
        'Plettenberg Bay (Afrikaans: Plettenbergbaai) is a demarcated Wine of Origin district in South Africa’s Cape South Coast region under the Liquor Products Act 60 of 1989; WOSA notes first vines were planted in 2000 in this easternmost coastal district.',
        [
            {'id': 'za-cape-south-coast', 'why': 'Parent Cape South Coast WO region'},
            {'id': 'za-still-bay', 'why': 'Cape South Coast WO district further west'},
            {'id': 'za-eastern-cape', 'why': 'Adjacent Eastern Cape WO geographical unit to the east'},
        ],
        ['Plettenberg Bay', 'Plettenberg Bay WO', 'Plettenbergbaai'],
        SRCS_WL, False,
    ),
    (
        'za-prince-albert', 'Prince Albert', 'WO district',
        'Red, white and rosé', 'Any designated WO cultivar',
        NO_SINGLE_GRAPE_LIST,
        'Standalone Western Cape Wine of Origin district incorporating three wards around the Swartberg foothills; WO law sets no single wine style or colour.',
        f'Prince Albert WO district (directly within Western Cape geographical unit; February 2026 list): incorporates 3 wards (Kweekvallei, Prince Albert Valley/Vallei and Swartberg). {WO_RULE_BASE}',
        'Prince Albert area directly within the Western Cape geographical unit, encompassing the Kweekvallei, Prince Albert Valley and Swartberg wards.',
        'Prince Albert is a standalone Wine of Origin district directly within South Africa’s Western Cape geographical unit under the Liquor Products Act 60 of 1989, incorporating Kweekvallei, Prince Albert Valley and Swartberg (February 2026 list).',
        [
            {'id': 'za-western-cape', 'why': 'Parent Western Cape WO geographical unit'},
            {'id': 'za-klein-karoo', 'why': 'Neighbouring Klein Karoo WO region across the Swartberg'},
            {'id': 'za-nuveld-karoo', 'why': 'Fellow standalone Western Cape Karoo WO district'},
        ],
        ['Prince Albert', 'Prince Albert WO'],
        SRCS_BASE, False,
    ),
    (
        'za-still-bay', 'Still Bay', 'WO district',
        'Red, white and rosé', 'Any designated WO cultivar',
        NO_SINGLE_GRAPE_LIST,
        'Coastal Cape South Coast Wine of Origin district incorporating the Goukou River Valley ward; WO law sets no single wine style or colour.',
        f'Still Bay / Stilbaai WO district (within Cape South Coast, Western Cape; February 2026 list): incorporates 1 ward (Goukou River Valley). {WO_RULE_BASE}',
        'Still Bay coastal area in the Cape South Coast region, Western Cape, incorporating the Goukou River Valley ward.',
        'Still Bay (Afrikaans: Stilbaai) is a demarcated Wine of Origin district in South Africa’s Cape South Coast region under the Liquor Products Act 60 of 1989, incorporating the Goukou River Valley ward (February 2026 SAWIS/WOSA list).',
        [
            {'id': 'za-cape-south-coast', 'why': 'Parent Cape South Coast WO region'},
            {'id': 'za-lower-duivenhoks-river', 'why': 'Adjacent Cape South Coast WO district to the west'},
            {'id': 'za-plettenberg-bay', 'why': 'Cape South Coast WO district further east'},
        ],
        ['Still Bay', 'Still Bay WO', 'Stilbaai'],
        SRCS_BASE, False,
    ),
    (
        'za-sutherland-karoo', 'Sutherland-Karoo', 'WO district',
        'Red, white and rosé', 'Any designated WO cultivar',
        NO_SINGLE_GRAPE_LIST,
        'High-altitude semi-arid Northern Cape district centred around Sutherland (South Africa’s coldest town, WOSA); WO law sets no single wine style or colour.',
        f'Sutherland-Karoo WO district (within Karoo-Hoogland, Northern Cape; February 2026 list): no nested wards listed. {WO_RULE_BASE}',
        'High-altitude semi-arid plateau around Sutherland in the Karoo-Hoogland region, Northern Cape, South Africa (WOSA).',
        'Sutherland-Karoo is a demarcated Wine of Origin district in the Karoo-Hoogland region of South Africa’s Northern Cape under the Liquor Products Act 60 of 1989, centred around Sutherland (WOSA; February 2026 list).',
        [
            {'id': 'za-karoo-hoogland', 'why': 'Parent Karoo-Hoogland WO region'},
            {'id': 'za-northern-cape', 'why': 'Parent Northern Cape WO geographical unit'},
            {'id': 'za-nuveld-karoo', 'why': 'Neighbouring Western Cape Karoo WO district'},
        ],
        ['Sutherland-Karoo', 'Sutherland Karoo', 'Sutherland-Karoo WO'],
        SRCS_WL, False,
    ),
    (
        'za-swellendam', 'Swellendam', 'WO district',
        'Red, white and rosé', 'Any designated WO cultivar',
        NO_SINGLE_GRAPE_LIST,
        'Cape South Coast Wine of Origin district incorporating the Buffeljags, Malgas and Stormsvlei wards; WO law sets no single wine style or colour.',
        f'Swellendam WO district (within Cape South Coast, Western Cape; February 2026 list): incorporates 3 wards (Buffeljags, Malgas and Stormsvlei). {WO_RULE_BASE}',
        'Swellendam area in the Cape South Coast region, Western Cape, encompassing the Buffeljags, Malgas and Stormsvlei wards.',
        'Swellendam is a demarcated Wine of Origin district in South Africa’s Cape South Coast region under the Liquor Products Act 60 of 1989, incorporating the Buffeljags, Malgas and Stormsvlei wards (February 2026 SAWIS/WOSA list).',
        [
            {'id': 'za-cape-south-coast', 'why': 'Parent Cape South Coast WO region'},
            {'id': 'za-overberg', 'why': 'Adjacent Cape South Coast WO district to the west'},
            {'id': 'za-lower-duivenhoks-river', 'why': 'Adjacent Cape South Coast WO district to the east'},
        ],
        ['Swellendam', 'Swellendam WO'],
        SRCS_BASE, False,
    ),
    (
        'za-worcester', 'Worcester', 'WO district',
        'Red, white and rosé', 'Any designated WO cultivar',
        NO_SINGLE_GRAPE_LIST,
        'Major Breede River Valley district noted by WOSA as South Africa’s most important brandy-producing area alongside cellars bottling still wines under their own labels; WO law sets no single wine style.',
        f'Worcester WO district (within Breede River Valley, Western Cape; February 2026 list): incorporates 7 wards (Hex River Valley, Keeromsberg, Moordkuil, Nuy, Rooikrans, Scherpenheuvel and Stettyn). {WO_RULE_BASE}',
        'Centred on the historic town of Worcester in the Breede River Valley, Western Cape, comprising 7 wards: Hex River Valley, Keeromsberg, Moordkuil, Nuy, Rooikrans, Scherpenheuvel and Stettyn (WOSA; February 2026 list).',
        'Worcester is a demarcated Wine of Origin district in South Africa’s Breede River Valley (Western Cape) under the Liquor Products Act 60 of 1989, comprising seven wards and noted by WOSA as South Africa’s leading brandy-producing hub.',
        [
            {'id': 'za-breede-river-valley', 'why': 'Parent Breede River Valley WO region'},
            {'id': 'za-breedekloof', 'why': 'Adjacent upstream Breede River Valley WO district'},
            {'id': 'za-robertson', 'why': 'Adjacent downstream Breede River Valley WO district'},
        ],
        ['Worcester', 'Worcester WO'],
        SRCS_WL, False,
    ),
    (
        'za-boberg', 'Boberg', 'PGI (UK GI register)',
        'Fortified', 'Any designated WO cultivar',
        'Protected as a South African wine GI in the UK Geographical Indications Register (DEFRA, registered 31 December 2020); no single grape list is specified in the checked UK register entry.',
        'Historical South African fortified-wine geographical indication registered in the UK GI register (31 December 2020); not listed as an active production area on the February 2026 SAWIS/WOSA WO register.',
        'Boberg PGI (UK GI register, DEFRA, registered 31 December 2020; does not appear on the February 2026 SAWIS/WOSA list of active Wine of Origin production areas). Its South African Wine of Origin production area designation was repealed on 8 February 2019 (Board Notice 13 of 2019, Government Gazette No. 42217).',
        'Western Cape, South Africa (traditionally spanning the Paarl, Franschhoek, Tulbagh and Wellington area; approximate map marker only).',
        'Boberg is protected as a South African wine Geographical Indication on the UK GI register (DEFRA, registered 31 December 2020); it does not appear on the February 2026 SAWIS/WOSA list of active Wine of Origin production areas. Its South African Wine of Origin production area designation was repealed on 8 February 2019 (Board Notice 13 of 2019, Government Gazette No. 42217).',
        [
            {'id': 'za-paarl', 'why': 'Coastal Region WO district in the historical Boberg area'},
            {'id': 'za-wellington', 'why': 'Coastal Region WO district in the historical Boberg area'},
            {'id': 'za-tulbagh', 'why': 'Coastal Region WO district in the historical Boberg area'},
        ],
        ['Boberg', 'Boberg PGI', 'Boberg WO'],
        [UK_BOBERG, ZA_GG_BOBERG_2019, ZA_PROD_FEB26], True,
    ),
    (
        'za-stilbaai-east', 'Stilbaai East', 'PGI (UK GI register)',
        'Red, white and rosé', 'Any designated WO cultivar',
        'Protected as a South African wine GI in the UK Geographical Indications Register (DEFRA, registered 31 December 2020); no single grape list is specified in the checked UK register entry.',
        'South African wine geographical indication registered in the UK GI register (31 December 2020); not listed separately on the February 2026 SAWIS/WOSA WO register (which lists Still Bay/Stilbaai district).',
        'Stilbaai East PGI (UK GI register, DEFRA, registered 31 December 2020; not listed separately on the February 2026 SAWIS/WOSA WO production areas list). Its South African Wine of Origin designation (Still Bay East/Stilbaai-Oos) was repealed and superseded by the Still Bay/Stilbaai Wine of Origin district on 27 March 2026 (Board Notice 897 of 2026, Government Gazette No. 54417).',
        'Still Bay / Stilbaai area on the Cape South Coast, Western Cape, South Africa (approximate map marker only).',
        'Stilbaai East is protected as a South African wine Geographical Indication on the UK GI register (DEFRA, registered 31 December 2020); the February 2026 SAWIS/WOSA WO register lists the Still Bay/Stilbaai district. Its South African Wine of Origin designation (Still Bay East/Stilbaai-Oos) was repealed and superseded by the Still Bay/Stilbaai Wine of Origin district on 27 March 2026 (Board Notice 897 of 2026, Government Gazette No. 54417).',
        [
            {'id': 'za-still-bay', 'why': 'Active Cape South Coast Still Bay / Stilbaai WO district'},
            {'id': 'za-cape-south-coast', 'why': 'Encompassing Cape South Coast WO region'},
            {'id': 'za-lower-duivenhoks-river', 'why': 'Neighbouring Cape South Coast WO district'},
        ],
        ['Stilbaai East', 'Stilbaai East PGI', 'Still Bay East'],
        [UK_STILBAAI, ZA_GG_STILLBAY_2026, ZA_PROD_FEB26], True,
    ),
    (
        'za-tygerberg', 'Tygerberg', 'PGI (UK GI register)',
        'Red, white and rosé', 'Any designated WO cultivar',
        'Protected as a South African wine GI in the UK Geographical Indications Register (DEFRA, registered 31 December 2020); no single grape list is specified in the checked UK register entry.',
        'South African wine geographical indication registered in the UK GI register (31 December 2020); not listed on the February 2026 SAWIS/WOSA WO register (Durbanville and Philadelphia now sit in Cape Town WO district).',
        'Tygerberg PGI (UK GI register, DEFRA, registered 31 December 2020; not listed as an active production area on the February 2026 SAWIS/WOSA WO list). Its South African Wine of Origin designation was repealed on 26 May 2017 (SAWIS Production Areas Defined in Terms of the Wine of Origin Scheme).',
        'Northern Cape Town / Tygerberg hills area, Western Cape, South Africa (approximate map marker only).',
        'Tygerberg is protected as a South African wine Geographical Indication on the UK GI register (DEFRA, registered 31 December 2020); it does not appear on the February 2026 SAWIS/WOSA list of active WO production areas. Its South African Wine of Origin designation was repealed on 26 May 2017 (SAWIS Production Areas Defined in Terms of the Wine of Origin Scheme).',
        [
            {'id': 'za-cape-town', 'why': 'Active Coastal Region WO district covering Durbanville and Philadelphia'},
            {'id': 'za-durbanville', 'why': 'Cool northern Cape Town WO ward in the Tygerberg hills'},
            {'id': 'za-coastal-region', 'why': 'Encompassing Coastal Region WO region'},
        ],
        ['Tygerberg', 'Tygerberg PGI', 'Tygerberg WO'],
        [UK_TYGERBERG, ZA_SAWIS_2018, ZA_PROD_FEB26], True,
    ),
]


def apply_regions_and_search():
    sp = ROOT / 'data/web/search.json'
    sj = json.loads(sp.read_text('utf8'))
    by_s = {(x['k'], x['id']): x for x in sj}

    for (rid, local, _lvl, _colour, _gshort, _gtxt, _stxt,
         _ltxt, _atxt, hist_txt, _trylist, aliases, srcs, is_pgi) in ZA_PACK2:
        p = ROOT / f'data/regions/{rid}.json'
        d = json.loads(p.read_text('utf8'))
        yc = d.setdefault('classification', {}).setdefault('year_created', {})
        yc['value'] = None
        if is_pgi:
            yc['note'] = (
                'National demarcation date not stated in the UK GI register (registered in the UK on 31 December 2020; '
                'not listed on the February 2026 SAWIS/WOSA WO production areas list).'
            )
            kd = [{'year': 2020, 'event': 'Protected on the UK Geographical Indications Register (DEFRA, 31 December 2020)'}]
            if rid == 'za-boberg':
                kd.insert(0, {'year': 2019, 'event': 'South African Wine of Origin production area Boberg repealed (Board Notice 13 of 2019, 8 February 2019)'})
            elif rid == 'za-tygerberg':
                kd.insert(0, {'year': 2017, 'event': 'South African Wine of Origin designation Tygerberg repealed (26 May 2017, SAWIS)'})
            elif rid == 'za-stilbaai-east':
                kd.append({'year': 2026, 'event': 'South African Wine of Origin designation Still Bay East/Stilbaai-Oos repealed and superseded by the Still Bay/Stilbaai district (Board Notice 897 of 2026, 27 March 2026)'})
        else:
            yc['note'] = (
                'Exact demarcation date not stated in the February 2026 SAWIS/WOSA production areas list '
                '(South Africa’s Wine of Origin Scheme was instituted in 1973 under the Liquor Products Act).'
            )
            kd = [{'year': 1973, 'event': 'South African Wine of Origin Scheme instituted'}]
            if rid == 'za-plettenberg-bay':
                kd.append({'year': 2000, 'event': 'First vineyards planted in Plettenberg Bay (WOSA)'})
        yc['sources'] = srcs
        d['history'] = {
            'text': hist_txt,
            'key_dates': kd,
            'sources': srcs,
        }
        p.write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')

        if ('region', rid) in by_s:
            se = by_s['region', rid]
            norms = list(se.get('n', []))
            for a in aliases:
                na = b11.norm(a)
                if na not in norms:
                    norms.append(na)
            se['n'] = norms

    sp.write_text(json.dumps(sj, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    apply_regions_and_search()
    print(f'{len(ZA_PACK2)} ZA Districts & PGIs updated')
