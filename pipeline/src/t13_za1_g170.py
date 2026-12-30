"""Tier 13, South Africa Pack 1 — Geographical Units & Regions,
group 170 (30 Dec 2026): +15 curated guides (1,808 curated total; all 8 ZA Wine of Origin
Geographical Units and all 7 ZA Wine of Origin Regions complete).

Covers all 15 top-level South African Wine of Origin production areas (Liquor Products Act 60 of 1989):
  Geographical Units (8):
    1. za-greater-cape (Overarching Geographical Unit — Groter Kaap)
    2. za-western-cape (Geographical Unit — Wes-Kaap)
    3. za-northern-cape (Geographical Unit — Noord-Kaap)
    4. za-eastern-cape (Geographical Unit — Oos-Kaap)
    5. za-free-state (Geographical Unit — Vrystaat)
    6. za-kwazulu-natal (Geographical Unit)
    7. za-limpopo (Geographical Unit)
    8. za-north-west (Geographical Unit)
  Regions (7):
    9. za-cape-coast (Overarching Region — Kaap Kus)
   10. za-coastal-region (Region — Kusstreek)
   11. za-cape-south-coast (Region — Kaap Suidkus)
   12. za-breede-river-valley (Region — Breërivier Vallei)
   13. za-klein-karoo (Region)
   14. za-olifants-river (Region — Olifantsrivier)
   15. za-karoo-hoogland (Region)

Sources (official only, accessed 2026-12-30):
  - Production areas defined in terms of the Wine of Origin Scheme (February 2026),
    Wine Certification Authority / SAWIS (via Wines of South Africa, WOSA)
  - Wine Law: Liquor Products Act 60 of 1989, Regulations & Wine of Origin Scheme, SAWIS
  - Wine of Origin scheme & Winelands of South Africa, Wines of South Africa (WOSA)

Run after t13_fr65_g169.py, before build_curated.py. Safe to run again: idempotent.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

ACC = '2026-12-30'

ZA_PROD_FEB26 = {
    'url': 'https://www.wosa.co.za/DocumentLibrary/DownloadDoc/32B8A60F-4513-476E-9CDE-D567DB3B5249',
    'title': 'Production areas defined in terms of the Wine of Origin Scheme (February 2026)',
    'publisher': 'Wine Certification Authority / SAWIS (via WOSA)',
    'accessed': ACC,
    'tier': 'official',
}
ZA_WO_LAW = {
    'url': 'https://www.sawis.co.za/winelaw/southafrica.php',
    'title': 'Wine Law: Liquor Products Act 60 of 1989, Regulations and Wine of Origin Scheme',
    'publisher': 'South African Wine Industry Information & Systems (SAWIS)',
    'accessed': ACC,
    'tier': 'official',
}
ZA_WOSA_SCHEME = {
    'url': 'https://www.wosa.co.za/The-Industry/Wines-Of-Origin/Wine-Of-Origin-scheme/',
    'title': 'Wine of Origin scheme',
    'publisher': 'Wines of South Africa (WOSA)',
    'accessed': ACC,
    'tier': 'official',
}
ZA_WOSA_WL = {
    'url': 'https://www.wosa.co.za/The-Industry/Winegrowing-Areas/Winelands-of-South-Africa/',
    'title': 'Winelands of South Africa',
    'publisher': 'Wines of South Africa (WOSA)',
    'accessed': ACC,
    'tier': 'official',
}

SRCS_BASE = [ZA_PROD_FEB26, ZA_WO_LAW, ZA_WOSA_SCHEME]
SRCS_WL = [ZA_PROD_FEB26, ZA_WO_LAW, ZA_WOSA_SCHEME, ZA_WOSA_WL]

WO_RULE_BASE = (
    'South Africa’s Wine of Origin Scheme (instituted 1973 under the Liquor Products Act 60 of 1989; '
    'geographical units added on 2 April 1993) requires 100% of the grapes in a certified wine to come '
    'from the stated demarcated production area, and at least 85% from a stated cultivar or vintage.'
)
NO_SINGLE_GRAPE_LIST = (
    'South African Wine of Origin law (Liquor Products Act 60 of 1989) sets no exclusive grape list per '
    'demarcated area; any designated vine cultivar under the Regulations may be used, and a stated '
    'cultivar on the label requires at least 85% of that variety.'
)

# Each entry:
#   id, local, alt_label, level_label, colour, grape_short, grapes_txt, style_txt,
#   levels_txt, area_txt, history_txt, try_list, aliases, srcs
ZA_PACK1 = [
    (
        'za-greater-cape', 'Greater Cape', 'Groter Kaap', 'WO overarching geographical unit',
        'Red, white and rosé', 'Any designated WO cultivar',
        NO_SINGLE_GRAPE_LIST,
        'Overarching Wine of Origin geographical unit encompassing the Western Cape, Northern Cape and Eastern Cape geographical units so certified wines may blend grapes across all three Cape provinces under a single origin name.',
        f'Greater Cape / Groter Kaap WO overarching geographical unit (February 2026 official production areas list): encompasses 3 geographical units (Western Cape, Northern Cape and Eastern Cape). {WO_RULE_BASE}',
        'Covers the Western Cape, Northern Cape and Eastern Cape Wine of Origin geographical units across southern and western South Africa.',
        'Greater Cape (Afrikaans: Groter Kaap) is South Africa’s overarching Wine of Origin geographical unit under the Liquor Products Act 60 of 1989, grouping the Western Cape, Northern Cape and Eastern Cape geographical units in the February 2026 SAWIS/WOSA list of production areas.',
        [
            {'id': 'za-western-cape', 'why': 'Primary Cape winegrowing geographical unit within Greater Cape'},
            {'id': 'za-northern-cape', 'why': 'Inland Orange River and Karoo geographical unit within Greater Cape'},
            {'id': 'za-eastern-cape', 'why': 'Easternmost Cape geographical unit within Greater Cape'},
        ],
        ['Greater Cape', 'Greater Cape WO', 'Groter Kaap'],
        SRCS_BASE,
    ),
    (
        'za-western-cape', 'Western Cape', 'Wes-Kaap', 'WO geographical unit',
        'Red, white and rosé', 'Any designated WO cultivar',
        NO_SINGLE_GRAPE_LIST,
        'South Africa’s core Wine of Origin geographical unit, spanning maritime coastal winelands and inland valleys under a Mediterranean-influenced climate; producers may bottle single-area wines or blend across any of its five regions, districts and wards.',
        f'Western Cape / Wes-Kaap WO geographical unit (within Greater Cape; February 2026 list): includes the Cape Coast overarching region (Coastal Region and Cape South Coast), Breede River Valley, Klein Karoo and Olifants River regions, plus the Ceres Plateau, Nuveld-Karoo and Prince Albert districts and the Cederberg, Leipoldtville-Sandveld and Nieuwoudtville wards. {WO_RULE_BASE}',
        'Western Cape province, South Africa — encompasses the five main regions (Coastal Region, Cape South Coast, Breede River Valley, Klein Karoo and Olifants River) plus standalone districts and wards.',
        'Western Cape (Afrikaans: Wes-Kaap) is South Africa’s principal Wine of Origin geographical unit within Greater Cape, demarcated under the Wine of Origin Scheme (geographical units introduced 2 April 1993) and covering all five main Cape wine regions in the February 2026 list.',
        [
            {'id': 'za-coastal-region', 'why': 'Flagship maritime region including Stellenbosch, Paarl and Swartland'},
            {'id': 'za-cape-south-coast', 'why': 'Cool Atlantic-influenced southern region including Walker Bay and Elgin'},
            {'id': 'za-breede-river-valley', 'why': 'Major inland river-valley region including Robertson, Worcester and Breedekloof'},
        ],
        ['Western Cape', 'Western Cape WO', 'Wes-Kaap'],
        SRCS_WL,
    ),
    (
        'za-northern-cape', 'Northern Cape', 'Noord-Kaap', 'WO geographical unit',
        'Red, white and rosé', 'Any designated WO cultivar',
        NO_SINGLE_GRAPE_LIST,
        'Inland South African Wine of Origin geographical unit under Greater Cape, spanning the Orange River irrigation districts and the high-altitude Karoo-Hoogland region; WO law sets no single wine style.',
        f'Northern Cape / Noord-Kaap WO geographical unit (within Greater Cape; February 2026 list): includes the Karoo-Hoogland region (Sutherland-Karoo district), the Douglas and Lower Orange River / Central Orange River districts, and the Hartswater and Prieska wards. {WO_RULE_BASE}',
        'Northern Cape province, South Africa — stretches from the Orange River districts (Lower/Central Orange River and Douglas) and Prieska/Hartswater wards to the Karoo-Hoogland region.',
        'Northern Cape (Afrikaans: Noord-Kaap) is a Wine of Origin geographical unit within Greater Cape under the Liquor Products Act 60 of 1989, encompassing the Karoo-Hoogland region, Douglas, Lower/Central Orange River, Hartswater and Prieska in the February 2026 production areas list.',
        [
            {'id': 'za-karoo-hoogland', 'why': 'High-altitude Northern Cape region containing Sutherland-Karoo'},
            {'id': 'za-greater-cape', 'why': 'Overarching Cape geographical unit containing Northern Cape'},
            {'id': 'za-western-cape', 'why': 'Neighbouring Cape geographical unit to the south'},
        ],
        ['Northern Cape', 'Northern Cape WO', 'Noord-Kaap'],
        SRCS_WL,
    ),
    (
        'za-eastern-cape', 'Eastern Cape', 'Oos-Kaap', 'WO geographical unit',
        'Red, white and rosé', 'Any designated WO cultivar',
        NO_SINGLE_GRAPE_LIST,
        'Wine of Origin geographical unit within Greater Cape covering Eastern Cape province; WO law sets no single wine style or colour.',
        f'Eastern Cape / Oos-Kaap WO geographical unit (within Greater Cape; February 2026 list): includes the St Francis Bay ward. {WO_RULE_BASE}',
        'Eastern Cape province, South Africa — includes the coastal St Francis Bay Wine of Origin ward.',
        'Eastern Cape (Afrikaans: Oos-Kaap) is a Wine of Origin geographical unit within Greater Cape under the Liquor Products Act 60 of 1989, listing the St Francis Bay ward in the February 2026 official production areas register.',
        [
            {'id': 'za-greater-cape', 'why': 'Overarching Cape geographical unit containing Eastern Cape'},
            {'id': 'za-cape-south-coast', 'why': 'Neighbouring southern coastal region immediately to the west'},
            {'id': 'za-western-cape', 'why': 'Neighbouring Cape geographical unit to the west'},
        ],
        ['Eastern Cape', 'Eastern Cape WO', 'Oos-Kaap'],
        SRCS_WL,
    ),
    (
        'za-free-state', 'Free State', 'Vrystaat', 'WO geographical unit',
        'Red, white and rosé', 'Any designated WO cultivar',
        NO_SINGLE_GRAPE_LIST,
        'Inland South African Wine of Origin geographical unit covering Free State province; WO law sets no single wine style or colour.',
        f'Free State / Vrystaat WO geographical unit (standalone geographical unit; February 2026 list): includes the Rietrivier FS ward. {WO_RULE_BASE}',
        'Free State province in central South Africa — includes the Rietrivier FS Wine of Origin ward.',
        'Free State (Afrikaans: Vrystaat) is a standalone Wine of Origin geographical unit under the Liquor Products Act 60 of 1989, encompassing the Rietrivier FS ward in the February 2026 SAWIS/WOSA list of production areas.',
        [
            {'id': 'za-northern-cape', 'why': 'Neighbouring inland geographical unit to the west'},
            {'id': 'za-kwazulu-natal', 'why': 'Neighbouring eastern South African geographical unit'},
            {'id': 'za-eastern-cape', 'why': 'Neighbouring geographical unit to the south'},
        ],
        ['Free State', 'Free State WO', 'Vrystaat'],
        SRCS_WL,
    ),
    (
        'za-kwazulu-natal', 'Kwazulu-Natal', None, 'WO geographical unit',
        'Red, white and rosé', 'Any designated WO cultivar',
        NO_SINGLE_GRAPE_LIST,
        'High-altitude eastern South African Wine of Origin geographical unit; WOSA notes emerging viticulture across elevations up to 1,500 m, with no single mandatory style under WO law.',
        f'KwaZulu-Natal WO geographical unit (standalone geographical unit; February 2026 list): includes the Central Drakensberg and Lions River districts. {WO_RULE_BASE}',
        'KwaZulu-Natal province, South Africa — WOSA describes the unit as stretching from Greytown to Oribi Flats and the Midlands at altitudes up to 1,500 m, encompassing the Central Drakensberg and Lions River districts.',
        'KwaZulu-Natal is a standalone Wine of Origin geographical unit under the Liquor Products Act 60 of 1989, stretching from Greytown to Oribi Flats and the Midlands at elevations up to 1,500 m and containing the Central Drakensberg and Lions River districts in the February 2026 list.',
        [
            {'id': 'za-free-state', 'why': 'Neighbouring inland geographical unit to the west'},
            {'id': 'za-eastern-cape', 'why': 'Neighbouring coastal geographical unit to the south'},
            {'id': 'za-limpopo', 'why': 'Northern South African geographical unit'},
        ],
        ['KwaZulu-Natal', 'Kwazulu-Natal', 'KwaZulu-Natal WO', 'Kwazulu Natal'],
        SRCS_WL,
    ),
    (
        'za-limpopo', 'Limpopo', None, 'WO geographical unit',
        'Red, white and rosé', 'Any designated WO cultivar',
        NO_SINGLE_GRAPE_LIST,
        'Northernmost South African Wine of Origin geographical unit with no nested regions, districts or wards; WO law sets no single wine style or colour.',
        f'Limpopo WO geographical unit (standalone geographical unit; February 2026 list): demarcated at geographical-unit level with no sub-areas listed. {WO_RULE_BASE}',
        'Limpopo province in northern South Africa.',
        'Limpopo is a standalone Wine of Origin geographical unit under the Liquor Products Act 60 of 1989, listed without nested districts or wards in the February 2026 SAWIS/WOSA production areas register.',
        [
            {'id': 'za-north-west', 'why': 'Neighbouring northern South African geographical unit'},
            {'id': 'za-kwazulu-natal', 'why': 'Eastern South African geographical unit'},
            {'id': 'za-free-state', 'why': 'Central South African geographical unit'},
        ],
        ['Limpopo', 'Limpopo WO'],
        SRCS_WL,
    ),
    (
        'za-north-west', 'North West', None, 'WO geographical unit',
        'Red, white and rosé', 'Any designated WO cultivar',
        NO_SINGLE_GRAPE_LIST,
        'Standalone northern South African Wine of Origin geographical unit with no nested regions, districts or wards; WO law sets no single wine style or colour.',
        f'North West WO geographical unit (standalone geographical unit; February 2026 list): demarcated at geographical-unit level with no sub-areas listed. {WO_RULE_BASE}',
        'North West province in northern South Africa.',
        'North West is a standalone Wine of Origin geographical unit under the Liquor Products Act 60 of 1989, listed without nested districts or wards in the February 2026 SAWIS/WOSA production areas register.',
        [
            {'id': 'za-limpopo', 'why': 'Neighbouring northern South African geographical unit'},
            {'id': 'za-northern-cape', 'why': 'Neighbouring geographical unit to the southwest'},
            {'id': 'za-free-state', 'why': 'Neighbouring geographical unit to the south'},
        ],
        ['North West', 'North West WO', 'North West South Africa'],
        SRCS_WL,
    ),
    (
        'za-cape-coast', 'Cape Coast', 'Kaap Kus', 'WO overarching region',
        'Red, white and rosé', 'Any designated WO cultivar',
        NO_SINGLE_GRAPE_LIST,
        'Demarcated as an overarching maritime region so producers may blend wines from the Coastal Region and Cape South Coast and market them under one maritime origin name (WOSA Wine of Origin scheme).',
        f'Cape Coast / Kaap Kus WO overarching region (within Western Cape; February 2026 list): encompasses the Coastal Region and Cape South Coast regions. {WO_RULE_BASE}',
        'Coastal belt of the Western Cape, South Africa — spans both the Coastal Region (Atlantic west coast and Cape Winelands) and the Cape South Coast.',
        'Cape Coast (Afrikaans: Kaap Kus) is South Africa’s overarching Wine of Origin region within the Western Cape, demarcated under the Liquor Products Act 60 of 1989 so producers can blend maritime-climate wines across the Coastal Region and Cape South Coast under one origin name.',
        [
            {'id': 'za-coastal-region', 'why': 'Western maritime region within Cape Coast'},
            {'id': 'za-cape-south-coast', 'why': 'Southern maritime region within Cape Coast'},
            {'id': 'za-western-cape', 'why': 'Parent Western Cape geographical unit'},
        ],
        ['Cape Coast', 'Cape Coast WO', 'Kaap Kus'],
        SRCS_BASE,
    ),
    (
        'za-coastal-region', 'Coastal Region', 'Kusstreek', 'WO region',
        'Red, white and rosé', 'Any designated WO cultivar',
        NO_SINGLE_GRAPE_LIST,
        'Demarcated to enable producers to blend wines from maritime-influenced districts across the Cape Winelands and West Coast under a single regional origin name (WOSA Wine of Origin scheme).',
        f'Coastal Region / Kusstreek WO region (within Cape Coast, Western Cape; February 2026 list): encompasses 9 districts (Cape Town, Darling, Franschhoek Valley/Franschhoek, Lutzville Valley, Paarl, Stellenbosch, Swartland, Tulbagh and Wellington) and 2 standalone wards (Bamboesbaai/Bamboo Bay and Lamberts Bay). {WO_RULE_BASE}',
        'Maritime-influenced belt of the Western Cape, South Africa — stretches from Cape Town, Stellenbosch, Paarl, Franschhoek, Wellington, Tulbagh, Darling and Swartland northward to Lutzville Valley, Lamberts Bay and Bamboesbaai.',
        'Coastal Region (Afrikaans: Kusstreek) is a flagship Wine of Origin region within Cape Coast and the Western Cape, demarcated under the Liquor Products Act 60 of 1989 to unite South Africa’s maritime-influenced Cape Winelands and West Coast districts under one origin name.',
        [
            {'id': 'za-stellenbosch', 'why': 'Flagship Coastal Region district for Cabernet Sauvignon and Cape blends'},
            {'id': 'za-swartland', 'why': 'Dry-farmed Coastal Region district known for Chenin Blanc and Shiraz'},
            {'id': 'za-paarl', 'why': 'Historic Coastal Region district northeast of Cape Town'},
        ],
        ['Coastal Region', 'Coastal Region WO', 'Kusstreek'],
        SRCS_WL,
    ),
    (
        'za-cape-south-coast', 'Cape South Coast', 'Kaap Suidkus', 'WO region',
        'Red, white and rosé', 'Any designated WO cultivar',
        NO_SINGLE_GRAPE_LIST,
        'Cool southern maritime Wine of Origin region within Cape Coast spanning Atlantic- and Indian-Ocean-influenced districts from Elgin and Walker Bay to Cape Agulhas, Swellendam and Plettenberg Bay; WO law sets no single wine style.',
        f'Cape South Coast / Kaap Suidkus WO region (within Cape Coast, Western Cape; February 2026 list): encompasses 8 districts (Cape Agulhas, Elgin, Lower Duivenhoks River, Overberg, Plettenberg Bay, Still Bay, Swellendam and Walker Bay) and 2 standalone wards (Herbertsdale and Napier). {WO_RULE_BASE}',
        'Southern coastal belt of the Western Cape, South Africa — spans Elgin, Overberg, Walker Bay, Cape Agulhas, Swellendam, Lower Duivenhoks River, Still Bay and Plettenberg Bay plus the Herbertsdale and Napier wards.',
        'Cape South Coast (Afrikaans: Kaap Suidkus) is a Wine of Origin region within Cape Coast and the Western Cape under the Liquor Products Act 60 of 1989, uniting South Africa’s cool southern coastal districts and wards in the February 2026 official production areas list.',
        [
            {'id': 'za-walker-bay', 'why': 'Cool maritime Cape South Coast district famous for Pinot Noir and Chardonnay'},
            {'id': 'za-elgin', 'why': 'High-altitude cool-climate basin district in Cape South Coast'},
            {'id': 'za-cape-agulhas', 'why': 'Southernmost coastal district in Cape South Coast'},
        ],
        ['Cape South Coast', 'Cape South Coast WO', 'Kaap Suidkus'],
        SRCS_WL,
    ),
    (
        'za-breede-river-valley', 'Breede River Valley', 'Breërivier Vallei', 'WO region',
        'Red, white and rosé', 'Any designated WO cultivar',
        NO_SINGLE_GRAPE_LIST,
        'Major inland Western Cape Wine of Origin region defined along the Breede River basin and its tributaries, encompassing the Breedekloof, Worcester and Robertson districts; WO law sets no single wine style.',
        f'Breede River Valley / Breërivier Vallei WO region (within Western Cape; February 2026 list): encompasses 3 districts (Breedekloof, Robertson and Worcester) and their constituent wards. {WO_RULE_BASE}',
        'Inland Western Cape, South Africa — follows the Breede River Valley and its tributaries across the Breedekloof, Worcester and Robertson districts.',
        'Breede River Valley (Afrikaans: Breërivier Vallei) is one of the five main Wine of Origin regions of the Western Cape under the Liquor Products Act 60 of 1989, uniting the Breedekloof, Worcester and Robertson districts in the February 2026 official production areas list.',
        [
            {'id': 'za-robertson', 'why': 'Limestone-rich Breede River Valley district known for Chardonnay and sparkling wines'},
            {'id': 'za-western-cape', 'why': 'Parent Western Cape geographical unit'},
            {'id': 'za-klein-karoo', 'why': 'Neighbouring mountain-enclosed region to the east'},
        ],
        ['Breede River Valley', 'Breede River Valley WO', 'Breërivier Vallei', 'Breerivier Vallei'],
        SRCS_WL,
    ),
    (
        'za-klein-karoo', 'Klein Karoo', None, 'WO region',
        'Red, white, sweet and fortified', 'Chenin Blanc, Chardonnay, Shiraz',
        'South African Wine of Origin law sets no exclusive grape list per area. WOSA notes that Muscat varieties flourished here historically for sweet wines and potstill brandies, with growing focus on Chenin Blanc, Chardonnay, Sauvignon Blanc, Pinot Noir, Shiraz and red varieties typically used for port-style wines.',
        'Mountain-enclosed Western Cape region historically known for Muscat sweet wines and potstill brandies, alongside dry whites (Chenin Blanc, Chardonnay, Sauvignon Blanc), Pinot Noir, Shiraz and port-style red varieties (WOSA).',
        f'Klein Karoo WO region (within Western Cape; February 2026 list): encompasses 2 districts (Calitzdorp and Langeberg-Garcia) and 7 standalone wards (Cango Valley, Koo Plateau, Montagu, Outeniqua, Tradouw, Tradouw Highlands and Upper Langkloof). {WO_RULE_BASE}',
        'Stretches along Route 62 in the Western Cape from Montagu via Barrydale and Ladismith toward Calitzdorp, Oudtshoorn and the Langkloof, enclosed by Table Mountain sandstone ranges of the Cape Fold Belt over Bokkeveld shale valleys (WOSA).',
        'Klein Karoo is one of the five main Wine of Origin regions of the Western Cape under the Liquor Products Act 60 of 1989, stretching along Route 62 from Montagu to Calitzdorp, Oudtshoorn and the Langkloof and historically noted for Muscat sweet wines and potstill brandies (WOSA).',
        [
            {'id': 'za-calitzdorp', 'why': 'Flagship Klein Karoo district known for fortified and dry Portuguese-varietal reds'},
            {'id': 'za-breede-river-valley', 'why': 'Neighbouring Western Cape region immediately to the west'},
            {'id': 'za-western-cape', 'why': 'Parent Western Cape geographical unit'},
        ],
        ['Klein Karoo', 'Klein Karoo WO', 'Little Karoo'],
        SRCS_WL,
    ),
    (
        'za-olifants-river', 'Olifants River', 'Olifantsrivier', 'WO region',
        'Red, white and rosé', 'Any designated WO cultivar',
        NO_SINGLE_GRAPE_LIST,
        'North–south river-valley region in the northern Western Cape with low rainfall, warm-to-cool summers and sandy to red clay-loam soils; WOSA notes careful canopy management and modern winemaking for accessible wines alongside higher-lying mountain wards.',
        f'Olifants River / Olifantsrivier WO region (within Western Cape; February 2026 list): encompasses 2 districts (Citrusdal Mountain, including Piekenierskloof ward, and Citrusdal Valley) and 2 standalone wards (Spruitdrift and Vredendal). {WO_RULE_BASE}',
        'Runs north–south along the broad Olifants River valley in the northern Western Cape from the Citrusdal valley and Clanwilliam dam northward through Vredendal and Spruitdrift (WOSA).',
        'Olifants River (Afrikaans: Olifantsrivier) is one of the five main Wine of Origin regions of the Western Cape under the Liquor Products Act 60 of 1989, extending north–south along the Olifants River valley across Citrusdal Mountain, Citrusdal Valley, Spruitdrift and Vredendal.',
        [
            {'id': 'za-piekenierskloof', 'why': 'High-altitude old-vine ward within Citrusdal Mountain in Olifants River'},
            {'id': 'za-cederberg', 'why': 'High-elevation mountain ward east of the Olifants River valley'},
            {'id': 'za-western-cape', 'why': 'Parent Western Cape geographical unit'},
        ],
        ['Olifants River', 'Olifants River WO', 'Olifantsrivier'],
        SRCS_WL,
    ),
    (
        'za-karoo-hoogland', 'Karoo-Hoogland', None, 'WO region',
        'Red, white and rosé', 'Any designated WO cultivar',
        NO_SINGLE_GRAPE_LIST,
        'High-altitude inland Wine of Origin region within the Northern Cape geographical unit; WO law sets no single wine style or colour.',
        f'Karoo-Hoogland WO region (within Northern Cape, Greater Cape; February 2026 list): encompasses the Sutherland-Karoo district. {WO_RULE_BASE}',
        'Karoo-Hoogland plateau in the Northern Cape province of South Africa, encompassing the Sutherland-Karoo district.',
        'Karoo-Hoogland is the demarcated Wine of Origin region within South Africa’s Northern Cape geographical unit under the Liquor Products Act 60 of 1989, encompassing the Sutherland-Karoo district in the February 2026 SAWIS/WOSA production areas register.',
        [
            {'id': 'za-northern-cape', 'why': 'Parent Northern Cape geographical unit'},
            {'id': 'za-western-cape', 'why': 'Neighbouring Cape geographical unit to the south'},
            {'id': 'za-greater-cape', 'why': 'Overarching Cape geographical unit'},
        ],
        ['Karoo-Hoogland', 'Karoo Hoogland', 'Karoo-Hoogland WO'],
        SRCS_WL,
    ),
]


def apply_regions_and_search():
    sp = ROOT / 'data/web/search.json'
    sj = json.loads(sp.read_text('utf8'))
    by_s = {(x['k'], x['id']): x for x in sj}

    for (rid, local, alt_label, level_label, _colour, _gshort, _gtxt, _stxt,
         _ltxt, _atxt, hist_txt, _trylist, aliases, srcs) in ZA_PACK1:
        p = ROOT / f'data/regions/{rid}.json'
        d = json.loads(p.read_text('utf8'))
        # Clean up stale build-environment note in classification.year_created
        yc = d.setdefault('classification', {}).setdefault('year_created', {})
        yc['value'] = None
        yc['note'] = (
            'Exact demarcation date not stated in the February 2026 SAWIS/WOSA production areas list '
            '(South Africa’s Wine of Origin Scheme was instituted in 1973; geographical units were added on 2 April 1993).'
        )
        yc['sources'] = srcs
        d['history'] = {
            'text': hist_txt,
            'key_dates': [
                {'year': 1973, 'event': 'South African Wine of Origin Scheme instituted'},
                {'year': 1993, 'event': 'Wine of Origin Scheme amended (2 April 1993) to provide for geographical units'},
            ],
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
    print(f'{len(ZA_PACK1)} ZA Geographical Units & Regions updated')
