"""Tier 13, South Africa Pack 3 — All 27 Coastal Region WO Wards,
group 172 (30 Dec 2026): +27 curated guides (1,857 curated total; ZA now 90/153 curated —
all Coastal Region districts and wards 100% complete).

Covers all 27 remaining Coastal Region WO Wards (February 2026 SAWIS/WOSA list):
  Cape Town (2): Hout Bay, Philadelphia
  Darling (1): Groenekloof
  Lutzville Valley (1): Koekenaap
  Paarl (3): Agter-Paarl, Simonsberg-Paarl, Voor Paardeberg
  Stellenbosch (5): Bottelary, Devon Valley, Jonkershoek Valley, Papegaaiberg, Vlottenburg
  Swartland (8): Malmesbury, Paardeberg, Paardeberg South, Piket-Bo-Berg, Porseleinberg,
                 Riebeekberg, Riebeeksrivier, St Helena Bay
  Wellington (5): Blouvlei, Bovlei, Groenberg, Limietberg, Mid-Berg River
  Standalone Coastal Region (2): Bamboesbaai/Bamboo Bay, Lamberts Bay

Sources (official only, accessed 2026-12-30):
  - Production areas defined in terms of the Wine of Origin Scheme (February 2026),
    Wine Certification Authority / SAWIS (via WOSA)
  - Wine Law: Liquor Products Act 60 of 1989, Regulations & Wine of Origin Scheme, SAWIS
  - Wine of Origin scheme & Winelands of South Africa, Wines of South Africa (WOSA)

Run after t13_za2_g171.py, before build_curated.py. Safe to run again: idempotent.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT
from t13_za1_g170 import NO_SINGLE_GRAPE_LIST, SRCS_WL, WO_RULE_BASE

WARD_DEF = (
    'Under South Africa’s Wine of Origin Scheme, a ward is a relatively small demarcated viticultural area '
    'with a relatively homogeneous pattern of natural factors (soil, climate and geography) that influence wine character (WOSA).'
)

# Each entry:
#   id, local, parent_id, parent_name, alt_afr, colour, grape_short, grapes_txt, style_txt,
#   area_txt, try_list, aliases
ZA_PACK3 = [
    (
        'za-agter-paarl', 'Agter-Paarl', 'za-paarl', 'Paarl district', None,
        'Red, white and rosé', 'Any designated WO cultivar', NO_SINGLE_GRAPE_LIST,
        'Demarcated Wine of Origin ward within the Paarl district of the Coastal Region; WO law sets no single wine style or colour.',
        'Agter-Paarl ward within the Paarl district, Coastal Region, Western Cape, South Africa (February 2026 SAWIS/WOSA list).',
        [
            {'id': 'za-paarl', 'why': 'Parent Paarl WO district'},
            {'id': 'za-voor-paardeberg', 'why': 'Fellow Paarl WO ward'},
            {'id': 'za-simonsberg-paarl', 'why': 'Fellow Paarl WO ward on the Simonsberg foothills'},
        ],
        ['Agter-Paarl', 'Agter Paarl', 'Agter-Paarl WO'],
    ),
    (
        'za-bamboesbaai-bamboo-bay', 'Bamboesbaai/Bamboo Bay', 'za-coastal-region', 'Coastal Region (standalone ward)', 'Bamboesbaai',
        'Red, white and rosé', 'Sauvignon Blanc',
        'South African Wine of Origin law sets no exclusive grape list per area. WOSA highlights Bamboes Bay along the West Coast especially for Sauvignon Blanc.',
        'Standalone West Coast maritime ward in the Coastal Region; WOSA highlights Sauvignon Blanc from this cool Atlantic coast ward (WO law sets no single mandatory style).',
        'Standalone West Coast ward directly within the Coastal Region, Western Cape, south of Lutzville Valley along the Atlantic coast (WOSA; February 2026 list).',
        [
            {'id': 'za-coastal-region', 'why': 'Parent Coastal Region WO region'},
            {'id': 'za-lamberts-bay', 'why': 'Fellow standalone West Coast ward in Coastal Region'},
            {'id': 'za-lutzville-valley', 'why': 'Neighbouring West Coast WO district'},
        ],
        ['Bamboesbaai/Bamboo Bay', 'Bamboesbaai', 'Bamboo Bay', 'Bamboes Bay', 'Bamboesbaai WO'],
    ),
    (
        'za-blouvlei', 'Blouvlei', 'za-wellington', 'Wellington district', None,
        'Red, white and rosé', 'Any designated WO cultivar', NO_SINGLE_GRAPE_LIST,
        'Demarcated Wine of Origin ward within the Wellington district of the Coastal Region; WO law sets no single wine style or colour.',
        'Blouvlei ward within the Wellington district, Coastal Region, Western Cape, South Africa (February 2026 SAWIS/WOSA list).',
        [
            {'id': 'za-wellington', 'why': 'Parent Wellington WO district'},
            {'id': 'za-bovlei', 'why': 'Fellow Wellington WO ward'},
            {'id': 'za-groenberg', 'why': 'Fellow Wellington WO ward'},
        ],
        ['Blouvlei', 'Blouvlei WO'],
    ),
    (
        'za-bottelary', 'Bottelary', 'za-stellenbosch', 'Stellenbosch district', None,
        'Red, white and rosé', 'Any designated WO cultivar', NO_SINGLE_GRAPE_LIST,
        'Demarcated Wine of Origin ward within the Stellenbosch district of the Coastal Region; WO law sets no single wine style or colour.',
        'Bottelary ward in the western/northern hills of the Stellenbosch district, Coastal Region, Western Cape, South Africa (WOSA; February 2026 list).',
        [
            {'id': 'za-stellenbosch', 'why': 'Parent Stellenbosch WO district'},
            {'id': 'za-devon-valley', 'why': 'Adjacent Stellenbosch WO ward'},
            {'id': 'za-polkadraai-hills', 'why': 'Fellow western Stellenbosch WO ward'},
        ],
        ['Bottelary', 'Bottelary WO', 'Bottelary Hills'],
    ),
    (
        'za-bovlei', 'Bovlei', 'za-wellington', 'Wellington district', None,
        'Red, white and rosé', 'Any designated WO cultivar', NO_SINGLE_GRAPE_LIST,
        'Demarcated Wine of Origin ward within the Wellington district of the Coastal Region; WO law sets no single wine style or colour.',
        'Bovlei ward within the Wellington district, Coastal Region, Western Cape, South Africa (February 2026 SAWIS/WOSA list).',
        [
            {'id': 'za-wellington', 'why': 'Parent Wellington WO district'},
            {'id': 'za-blouvlei', 'why': 'Fellow Wellington WO ward'},
            {'id': 'za-limietberg', 'why': 'Fellow Wellington WO ward'},
        ],
        ['Bovlei', 'Bovlei WO'],
    ),
    (
        'za-devon-valley', 'Devon Valley', 'za-stellenbosch', 'Stellenbosch district', 'Devon Vallei',
        'Red, white and rosé', 'Any designated WO cultivar', NO_SINGLE_GRAPE_LIST,
        'Demarcated Wine of Origin ward within the Stellenbosch district of the Coastal Region; WO law sets no single wine style or colour.',
        'Devon Valley (Afrikaans: Devon Vallei) ward within the Stellenbosch district, Coastal Region, Western Cape, South Africa (WOSA; February 2026 list).',
        [
            {'id': 'za-stellenbosch', 'why': 'Parent Stellenbosch WO district'},
            {'id': 'za-bottelary', 'why': 'Adjacent Stellenbosch WO ward'},
            {'id': 'za-vlottenburg', 'why': 'Adjacent Stellenbosch WO ward'},
        ],
        ['Devon Valley', 'Devon Valley WO', 'Devon Vallei'],
    ),
    (
        'za-groenberg', 'Groenberg', 'za-wellington', 'Wellington district', None,
        'Red, white and rosé', 'Any designated WO cultivar', NO_SINGLE_GRAPE_LIST,
        'Demarcated Wine of Origin ward within the Wellington district of the Coastal Region; WO law sets no single wine style or colour.',
        'Groenberg ward within the Wellington district, Coastal Region, Western Cape, South Africa (February 2026 SAWIS/WOSA list).',
        [
            {'id': 'za-wellington', 'why': 'Parent Wellington WO district'},
            {'id': 'za-bovlei', 'why': 'Fellow Wellington WO ward'},
            {'id': 'za-mid-berg-river', 'why': 'Fellow Wellington WO ward'},
        ],
        ['Groenberg', 'Groenberg WO'],
    ),
    (
        'za-groenekloof', 'Groenekloof', 'za-darling', 'Darling district', None,
        'Red, white and rosé', 'Sauvignon Blanc',
        'South African Wine of Origin law sets no exclusive grape list per area. WOSA notes that Groenekloof is known for the quality of its Sauvignon Blanc.',
        'Cool Atlantic-influenced Darling ward noted by WOSA as one of the closest wards to the cooling ocean and known for Sauvignon Blanc (WO law sets no single mandatory style).',
        'Groenekloof ward within the Darling district, Coastal Region, Western Cape, close to the cooling Atlantic Ocean about an hour from Cape Town (WOSA; February 2026 list).',
        [
            {'id': 'za-darling', 'why': 'Parent Darling WO district'},
            {'id': 'za-coastal-region', 'why': 'Encompassing Coastal Region WO region'},
            {'id': 'za-swartland', 'why': 'Neighbouring Coastal Region WO district inland'},
        ],
        ['Groenekloof', 'Groenekloof WO'],
    ),
    (
        'za-hout-bay', 'Hout Bay', 'za-cape-town', 'Cape Town district', 'Houtbaai',
        'Red, white and rosé', 'Any designated WO cultivar', NO_SINGLE_GRAPE_LIST,
        'Coastal Wine of Origin ward within the Cape Town district of the Coastal Region; WO law sets no single wine style or colour.',
        'Hout Bay (Afrikaans: Houtbaai) ward on the Cape Peninsula within the Cape Town district, Coastal Region, Western Cape, South Africa (WOSA; February 2026 list).',
        [
            {'id': 'za-cape-town', 'why': 'Parent Cape Town WO district'},
            {'id': 'za-constantia', 'why': 'Adjacent Cape Peninsula WO ward in Cape Town'},
            {'id': 'za-durbanville', 'why': 'Fellow Cape Town WO ward'},
        ],
        ['Hout Bay', 'Hout Bay WO', 'Houtbaai'],
    ),
    (
        'za-jonkershoek-valley', 'Jonkershoek Valley', 'za-stellenbosch', 'Stellenbosch district', 'Jonkershoek Vallei',
        'Red, white and rosé', 'Any designated WO cultivar', NO_SINGLE_GRAPE_LIST,
        'Mountain-valley Wine of Origin ward within the Stellenbosch district of the Coastal Region; WO law sets no single wine style or colour.',
        'Jonkershoek Valley (Afrikaans: Jonkershoek Vallei) ward in the eastern mountains of the Stellenbosch district, Coastal Region, Western Cape, South Africa (WOSA; February 2026 list).',
        [
            {'id': 'za-stellenbosch', 'why': 'Parent Stellenbosch WO district'},
            {'id': 'za-banghoek', 'why': 'Adjacent eastern Stellenbosch mountain WO ward'},
            {'id': 'za-simonsberg-stellenbosch', 'why': 'Fellow Stellenbosch WO ward'},
        ],
        ['Jonkershoek Valley', 'Jonkershoek Valley WO', 'Jonkershoek Vallei'],
    ),
    (
        'za-koekenaap', 'Koekenaap', 'za-lutzville-valley', 'Lutzville Valley district', None,
        'Red, white and rosé', 'Any designated WO cultivar', NO_SINGLE_GRAPE_LIST,
        'Cool, sea-influenced West Coast ward within Lutzville Valley where proximity to the cold Atlantic Ocean supports slow grape ripening (WOSA; WO law sets no single mandatory style).',
        'Koekenaap ward within the Lutzville Valley district, Coastal Region, Western Cape, lying close to the cold Atlantic Ocean (WOSA; February 2026 list).',
        [
            {'id': 'za-lutzville-valley', 'why': 'Parent Lutzville Valley WO district'},
            {'id': 'za-bamboesbaai-bamboo-bay', 'why': 'Neighbouring West Coast ward in Coastal Region'},
            {'id': 'za-coastal-region', 'why': 'Encompassing Coastal Region WO region'},
        ],
        ['Koekenaap', 'Koekenaap WO'],
    ),
    (
        'za-lamberts-bay', 'Lamberts Bay', 'za-coastal-region', 'Coastal Region (standalone ward)', 'Lambertsbaai',
        'Red, white and rosé', 'Any designated WO cultivar', NO_SINGLE_GRAPE_LIST,
        'Standalone Atlantic West Coast ward directly within the Coastal Region; WO law sets no single wine style or colour (WOSA).',
        'Lamberts Bay (Afrikaans: Lambertsbaai) standalone coastal ward directly within the Coastal Region along the West Coast, Western Cape, South Africa (WOSA; February 2026 list).',
        [
            {'id': 'za-coastal-region', 'why': 'Parent Coastal Region WO region'},
            {'id': 'za-bamboesbaai-bamboo-bay', 'why': 'Fellow standalone West Coast ward in Coastal Region'},
            {'id': 'za-lutzville-valley', 'why': 'Neighbouring West Coast WO district to the north'},
        ],
        ['Lamberts Bay', 'Lamberts Bay WO', 'Lambertsbaai'],
    ),
    (
        'za-limietberg', 'Limietberg', 'za-wellington', 'Wellington district', None,
        'Red, white and rosé', 'Any designated WO cultivar', NO_SINGLE_GRAPE_LIST,
        'Demarcated Wine of Origin ward within the Wellington district of the Coastal Region; WO law sets no single wine style or colour.',
        'Limietberg ward within the Wellington district, Coastal Region, Western Cape, South Africa (February 2026 SAWIS/WOSA list).',
        [
            {'id': 'za-wellington', 'why': 'Parent Wellington WO district'},
            {'id': 'za-bovlei', 'why': 'Fellow Wellington WO ward'},
            {'id': 'za-groenberg', 'why': 'Fellow Wellington WO ward'},
        ],
        ['Limietberg', 'Limietberg WO'],
    ),
    (
        'za-malmesbury', 'Malmesbury', 'za-swartland', 'Swartland district', None,
        'Red, white and rosé', 'Any designated WO cultivar', NO_SINGLE_GRAPE_LIST,
        'Demarcated Wine of Origin ward within the Swartland district of the Coastal Region; WO law sets no single wine style or colour.',
        'Malmesbury ward within the Swartland district, Coastal Region, Western Cape, South Africa (WOSA; February 2026 list).',
        [
            {'id': 'za-swartland', 'why': 'Parent Swartland WO district'},
            {'id': 'za-paardeberg', 'why': 'Fellow Swartland WO ward'},
            {'id': 'za-riebeekberg', 'why': 'Fellow Swartland WO ward'},
        ],
        ['Malmesbury', 'Malmesbury WO'],
    ),
    (
        'za-mid-berg-river', 'Mid-Berg River', 'za-wellington', 'Wellington district', 'Mid-Bergrivier',
        'Red, white and rosé', 'Any designated WO cultivar', NO_SINGLE_GRAPE_LIST,
        'Demarcated Wine of Origin ward within the Wellington district of the Coastal Region; WO law sets no single wine style or colour.',
        'Mid-Berg River (Afrikaans: Mid-Bergrivier) ward within the Wellington district, Coastal Region, Western Cape, South Africa (February 2026 SAWIS/WOSA list).',
        [
            {'id': 'za-wellington', 'why': 'Parent Wellington WO district'},
            {'id': 'za-blouvlei', 'why': 'Fellow Wellington WO ward'},
            {'id': 'za-groenberg', 'why': 'Fellow Wellington WO ward'},
        ],
        ['Mid-Berg River', 'Mid Berg River', 'Mid-Berg River WO', 'Mid-Bergrivier'],
    ),
    (
        'za-paardeberg', 'Paardeberg', 'za-swartland', 'Swartland district', 'Perdeberg',
        'Red, white and rosé', 'Any designated WO cultivar', NO_SINGLE_GRAPE_LIST,
        'Demarcated Wine of Origin ward on the Paardeberg mountain within the Swartland district of the Coastal Region; WO law sets no single wine style or colour.',
        'Paardeberg (Afrikaans: Perdeberg) ward within the Swartland district, Coastal Region, Western Cape, South Africa (WOSA; February 2026 list).',
        [
            {'id': 'za-swartland', 'why': 'Parent Swartland WO district'},
            {'id': 'za-paardeberg-south', 'why': 'Adjacent southern Paardeberg WO ward'},
            {'id': 'za-malmesbury', 'why': 'Fellow Swartland WO ward'},
        ],
        ['Paardeberg', 'Paardeberg WO', 'Perdeberg'],
    ),
    (
        'za-paardeberg-south', 'Paardeberg South', 'za-swartland', 'Swartland district', 'Perdeberg-Suid',
        'Red, white and rosé', 'Any designated WO cultivar', NO_SINGLE_GRAPE_LIST,
        'Demarcated Wine of Origin ward on the southern slopes of the Paardeberg within the Swartland district; WO law sets no single wine style or colour.',
        'Paardeberg South (Afrikaans: Perdeberg-Suid) ward within the Swartland district, Coastal Region, Western Cape, South Africa (February 2026 SAWIS/WOSA list).',
        [
            {'id': 'za-swartland', 'why': 'Parent Swartland WO district'},
            {'id': 'za-paardeberg', 'why': 'Adjacent Paardeberg WO ward'},
            {'id': 'za-voor-paardeberg', 'why': 'Neighbouring Paarl WO ward on the southern Paardeberg flanks'},
        ],
        ['Paardeberg South', 'Paardeberg South WO', 'Perdeberg-Suid'],
    ),
    (
        'za-papegaaiberg', 'Papegaaiberg', 'za-stellenbosch', 'Stellenbosch district', None,
        'Red, white and rosé', 'Any designated WO cultivar', NO_SINGLE_GRAPE_LIST,
        'Demarcated Wine of Origin ward within the Stellenbosch district of the Coastal Region; WO law sets no single wine style or colour.',
        'Papegaaiberg ward within the Stellenbosch district, Coastal Region, Western Cape, South Africa (WOSA; February 2026 list).',
        [
            {'id': 'za-stellenbosch', 'why': 'Parent Stellenbosch WO district'},
            {'id': 'za-devon-valley', 'why': 'Fellow Stellenbosch WO ward'},
            {'id': 'za-vlottenburg', 'why': 'Fellow Stellenbosch WO ward'},
        ],
        ['Papegaaiberg', 'Papegaaiberg WO'],
    ),
    (
        'za-philadelphia', 'Philadelphia', 'za-cape-town', 'Cape Town district', None,
        'Red, white and rosé', 'Cabernet Sauvignon, Merlot',
        'South African Wine of Origin law sets no exclusive grape list per area. WOSA notes Cabernet Sauvignon, Merlot and red blends emerging from Philadelphia.',
        'Hilly Atlantic-influenced Cape Town ward north of Durbanville (vineyards up to 260 m) with wide day-night temperature shifts for slower ripening; WOSA highlights Cabernet Sauvignon, Merlot and red blends.',
        'Philadelphia ward north of Durbanville within the Cape Town district, Coastal Region, Western Cape, with hilly vineyards reaching 260 m above sea level (WOSA; February 2026 list).',
        [
            {'id': 'za-cape-town', 'why': 'Parent Cape Town WO district'},
            {'id': 'za-durbanville', 'why': 'Adjacent Cape Town WO ward immediately south'},
            {'id': 'za-swartland', 'why': 'Neighbouring Coastal Region WO district to the north'},
        ],
        ['Philadelphia', 'Philadelphia WO', 'Philadelphia South Africa'],
    ),
    (
        'za-piket-bo-berg', 'Piket-Bo-Berg', 'za-swartland', 'Swartland district', None,
        'Red, white and rosé', 'Any designated WO cultivar', NO_SINGLE_GRAPE_LIST,
        'Elevated mountain-top Wine of Origin ward within the Swartland district of the Coastal Region; WO law sets no single wine style or colour.',
        'Piket-Bo-Berg ward in the northern Swartland district, Coastal Region, Western Cape, South Africa (February 2026 SAWIS/WOSA list).',
        [
            {'id': 'za-swartland', 'why': 'Parent Swartland WO district'},
            {'id': 'za-st-helena-bay', 'why': 'Fellow northern Swartland WO ward'},
            {'id': 'za-riebeekberg', 'why': 'Fellow Swartland WO ward'},
        ],
        ['Piket-Bo-Berg', 'Piket Bo Berg', 'Piket-Bo-Berg WO'],
    ),
    (
        'za-porseleinberg', 'Porseleinberg', 'za-swartland', 'Swartland district', None,
        'Red, white and rosé', 'Any designated WO cultivar', NO_SINGLE_GRAPE_LIST,
        'Demarcated Wine of Origin ward within the Swartland district of the Coastal Region; WO law sets no single wine style or colour.',
        'Porseleinberg ward within the Swartland district, Coastal Region, Western Cape, South Africa (WOSA; February 2026 list).',
        [
            {'id': 'za-swartland', 'why': 'Parent Swartland WO district'},
            {'id': 'za-riebeekberg', 'why': 'Fellow Swartland WO ward'},
            {'id': 'za-riebeeksrivier', 'why': 'Fellow Swartland WO ward'},
        ],
        ['Porseleinberg', 'Porseleinberg WO'],
    ),
    (
        'za-riebeekberg', 'Riebeekberg', 'za-swartland', 'Swartland district', None,
        'Red, white and rosé', 'Any designated WO cultivar', NO_SINGLE_GRAPE_LIST,
        'Demarcated Wine of Origin ward around the Riebeek mountain within the Swartland district; WO law sets no single wine style or colour.',
        'Riebeekberg ward within the Swartland district, Coastal Region, Western Cape, South Africa (WOSA; February 2026 list).',
        [
            {'id': 'za-swartland', 'why': 'Parent Swartland WO district'},
            {'id': 'za-riebeeksrivier', 'why': 'Adjacent Swartland WO ward'},
            {'id': 'za-porseleinberg', 'why': 'Fellow Swartland WO ward'},
        ],
        ['Riebeekberg', 'Riebeekberg WO'],
    ),
    (
        'za-riebeeksrivier', 'Riebeeksrivier', 'za-swartland', 'Swartland district', None,
        'Red, white and rosé', 'Any designated WO cultivar', NO_SINGLE_GRAPE_LIST,
        'Demarcated Wine of Origin ward within the Swartland district of the Coastal Region; WO law sets no single wine style or colour.',
        'Riebeeksrivier ward within the Swartland district, Coastal Region, Western Cape, South Africa (WOSA; February 2026 list).',
        [
            {'id': 'za-swartland', 'why': 'Parent Swartland WO district'},
            {'id': 'za-riebeekberg', 'why': 'Adjacent Swartland WO ward'},
            {'id': 'za-malmesbury', 'why': 'Fellow Swartland WO ward'},
        ],
        ['Riebeeksrivier', 'Riebeeksrivier WO'],
    ),
    (
        'za-simonsberg-paarl', 'Simonsberg-Paarl', 'za-paarl', 'Paarl district', None,
        'Red, white and rosé', 'Any designated WO cultivar', NO_SINGLE_GRAPE_LIST,
        'Demarcated Wine of Origin ward on the foothills of the Simonsberg within the Paarl district (WOSA); WO law sets no single wine style or colour.',
        'Simonsberg-Paarl ward on the northern/eastern foothills of the Simonsberg within the Paarl district, Coastal Region, Western Cape, South Africa (WOSA; February 2026 list).',
        [
            {'id': 'za-paarl', 'why': 'Parent Paarl WO district'},
            {'id': 'za-simonsberg-stellenbosch', 'why': 'Adjacent Simonsberg ward across the district boundary in Stellenbosch'},
            {'id': 'za-agter-paarl', 'why': 'Fellow Paarl WO ward'},
        ],
        ['Simonsberg-Paarl', 'Simonsberg Paarl', 'Simonsberg-Paarl WO'],
    ),
    (
        'za-st-helena-bay', 'St Helena Bay', 'za-swartland', 'Swartland district', 'St Helenabaai',
        'Red, white and rosé', 'Any designated WO cultivar', NO_SINGLE_GRAPE_LIST,
        'Coastal Wine of Origin ward within the Swartland district of the Coastal Region; WO law sets no single wine style or colour.',
        'St Helena Bay (Afrikaans: St Helenabaai) ward within the Swartland district along the Atlantic coast, Coastal Region, Western Cape, South Africa (WOSA; February 2026 list).',
        [
            {'id': 'za-swartland', 'why': 'Parent Swartland WO district'},
            {'id': 'za-piket-bo-berg', 'why': 'Fellow northern Swartland WO ward'},
            {'id': 'za-darling', 'why': 'Coastal WO district to the south'},
        ],
        ['St Helena Bay', 'St Helena Bay WO', 'St Helenabaai'],
    ),
    (
        'za-vlottenburg', 'Vlottenburg', 'za-stellenbosch', 'Stellenbosch district', None,
        'Red, white and rosé', 'Any designated WO cultivar', NO_SINGLE_GRAPE_LIST,
        'Demarcated Wine of Origin ward within the Stellenbosch district of the Coastal Region; WO law sets no single wine style or colour.',
        'Vlottenburg ward within the Stellenbosch district, Coastal Region, Western Cape, South Africa (WOSA; February 2026 list).',
        [
            {'id': 'za-stellenbosch', 'why': 'Parent Stellenbosch WO district'},
            {'id': 'za-polkadraai-hills', 'why': 'Adjacent western Stellenbosch WO ward'},
            {'id': 'za-devon-valley', 'why': 'Adjacent Stellenbosch WO ward'},
        ],
        ['Vlottenburg', 'Vlottenburg WO'],
    ),
    (
        'za-voor-paardeberg', 'Voor Paardeberg', 'za-paarl', 'Paarl district', None,
        'Red, white and rosé', 'Any designated WO cultivar', NO_SINGLE_GRAPE_LIST,
        'Demarcated Wine of Origin ward within the Paarl district of the Coastal Region; WO law sets no single wine style or colour.',
        'Voor Paardeberg ward within the Paarl district, Coastal Region, Western Cape, South Africa (WOSA; February 2026 list).',
        [
            {'id': 'za-paarl', 'why': 'Parent Paarl WO district'},
            {'id': 'za-agter-paarl', 'why': 'Fellow Paarl WO ward'},
            {'id': 'za-paardeberg-south', 'why': 'Neighbouring Swartland ward on the Paardeberg'},
        ],
        ['Voor Paardeberg', 'Voor-Paardeberg', 'Voor Paardeberg WO'],
    ),
]


def apply_regions_and_search():
    sp = ROOT / 'data/web/search.json'
    sj = json.loads(sp.read_text('utf8'))
    by_s = {(x['k'], x['id']): x for x in sj}

    for (rid, local, _pid, parent_name, alt_afr, _colour, _gshort, _gtxt, _stxt,
         _atxt, _trylist, aliases) in ZA_PACK3:
        p = ROOT / f'data/regions/{rid}.json'
        d = json.loads(p.read_text('utf8'))
        yc = d.setdefault('classification', {}).setdefault('year_created', {})
        yc['value'] = None
        yc['note'] = (
            'Exact demarcation date not stated in the February 2026 SAWIS/WOSA production areas list '
            '(South Africa’s Wine of Origin Scheme was instituted in 1973 under the Liquor Products Act).'
        )
        yc['sources'] = SRCS_WL
        afr_part = f' (Afrikaans: {alt_afr})' if alt_afr else ''
        d['history'] = {
            'text': (
                f'{local}{afr_part} is a demarcated Wine of Origin ward in {parent_name} '
                f'(Coastal Region, Western Cape) under South Africa’s Liquor Products Act 60 of 1989 '
                f'(February 2026 SAWIS/WOSA official production areas list).'
            ),
            'key_dates': [
                {'year': 1973, 'event': 'South African Wine of Origin Scheme instituted'},
            ],
            'sources': SRCS_WL,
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
    print(f'{len(ZA_PACK3)} ZA Coastal Region WO Wards updated')
