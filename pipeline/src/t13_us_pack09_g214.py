"""Tier 13, US Pack 09 Creations — 4 newly established American Viticultural Areas,
group 214 (1 Jan 2027): +4 newly created official US AVAs (2,573 curated total; 280 US AVAs).

Creates four official TTB-established AVAs grounded in their published Federal Register final rules:
  1. us-tryon-foothills — Tryon Foothills AVA (27 CFR § 9.298; 90 FR 46471; T.D. TTB-202;
     published 29 September 2025, effective 29 October 2025; Polk County, NC; standalone).
  2. us-nashoba-valley — Nashoba Valley AVA (27 CFR § 9.299; 91 FR 13967; T.D. TTB-204;
     published 24 March 2026, effective 23 April 2026; Worcester County, MA; standalone).
  3. us-nine-lakes-of-east-tennessee — Nine Lakes of East Tennessee AVA (27 CFR § 9.300;
     91 FR 13970; T.D. TTB-205; published 24 March 2026, effective 23 April 2026;
     14 counties in northeastern Tennessee; standalone).
  4. us-columbia-hills — Columbia Hills AVA (27 CFR § 9.301; 91 FR 53191; T.D. TTB-206;
     published 17 August 2026, effective 16 September 2026; Klickitat County, WA;
     located entirely within the established Columbia Valley AVA, parent=us-columbia-valley).

Boundaries:
  - No official vector boundary polygons are published yet in the UC Davis Library AVA Digitizing
    Project for these four 2025–2026 AVAs, so each is placed with an explicitly labelled interior
    marker pin (approx=True, boundary_file=None, bsrc='approx') and carries the published TTB
    narrative boundary description from 27 CFR part 9. No invented boundary polygons.

Curated guides:
  - Follows the owner-locked origin-only model for US AVAs (27 CFR § 4.25 sets no grape list,
    tasting profile, or quality tier; official TTB / Federal Register / eCFR sources only;
    no prices, no invented facts).

Run before build_curated.py. Safe to run again: idempotent.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT

ACC = '2027-01-01'

S425 = {
    'url': 'https://www.ecfr.gov/current/title-27/chapter-I/subchapter-A/part-4/subpart-C/section-4.25',
    'title': '27 CFR § 4.25 Appellations of origin',
    'publisher': 'Alcohol and Tobacco Tax and Trade Bureau (TTB), Electronic Code of Federal Regulations',
    'accessed': ACC,
    'tier': 'official',
}

TTB_LIST = {
    'url': 'https://www.ttb.gov/regulated-commodities/beverage-alcohol/wine/established-avas',
    'title': 'Established American Viticultural Areas',
    'publisher': 'Alcohol and Tobacco Tax and Trade Bureau (TTB), US Department of the Treasury',
    'accessed': ACC,
    'tier': 'official',
}


def _fr(url, title):
    return {
        'url': url,
        'title': title,
        'publisher': 'Alcohol and Tobacco Tax and Trade Bureau (TTB), Federal Register',
        'accessed': ACC,
        'tier': 'official',
    }


def _ecfr(sec, name):
    return {
        'url': f'https://www.ecfr.gov/current/title-27/chapter-I/subchapter-A/part-9/subpart-C/section-{sec}',
        'title': f'27 CFR § {sec} {name}',
        'publisher': 'Alcohol and Tobacco Tax and Trade Bureau (TTB), Electronic Code of Federal Regulations',
        'accessed': ACC,
        'tier': 'official',
    }


FR_TRYON = _fr(
    'https://www.federalregister.gov/documents/2025/09/29/2025-18879/establishment-of-the-tryon-foothills-viticultural-area',
    'Establishment of the Tryon Foothills Viticultural Area (90 FR 46471; T.D. TTB-202, 29 September 2025)',
)
ECFR_TRYON = _ecfr('9.298', 'Tryon Foothills')

FR_NASHOBA = _fr(
    'https://www.federalregister.gov/documents/2026/03/24/2026-05730/establishment-of-the-nashoba-valley-viticultural-area',
    'Establishment of the Nashoba Valley Viticultural Area (91 FR 13967; T.D. TTB-204, 24 March 2026)',
)
ECFR_NASHOBA = _ecfr('9.299', 'Nashoba Valley')

FR_NINE_LAKES = _fr(
    'https://www.federalregister.gov/documents/2026/03/24/2026-05731/establishment-of-the-nine-lakes-of-east-tennessee-viticultural-area',
    'Establishment of the Nine Lakes of East Tennessee Viticultural Area (91 FR 13970; T.D. TTB-205, 24 March 2026)',
)
ECFR_NINE_LAKES = _ecfr('9.300', 'Nine Lakes of East Tennessee')

FR_COLUMBIA_HILLS = _fr(
    'https://www.federalregister.gov/documents/2026/08/17/2026-16701/establishment-of-the-columbia-hills-viticultural-area',
    'Establishment of the Columbia Hills Viticultural Area (91 FR 53191; T.D. TTB-206, 17 August 2026)',
)
ECFR_COLUMBIA_HILLS = _ecfr('9.301', 'Columbia Hills')

GRAPE_NOTE = (
    'An AVA sets no list of grape varieties. How much of a wine must come from grapes grown inside '
    'the AVA is set by federal labelling rules, and the wine must be fully finished in the State, '
    'or one of the States, where the AVA lies (27 CFR 4.25(e)(3)).'
)

US_PACK09 = [
    {
        'id': 'us-tryon-foothills',
        'local': 'Tryon Foothills',
        'en': 'Tryon Foothills',
        'alt': [],
        'states': ['NC'],
        'parent': None,
        'cfr': '27 CFR § 9.298',
        'sec': '9.298',
        'year': 2025,
        'eff_iso': '2025-10-29',
        'eff_human': '29 October 2025',
        'pub_human': '29 September 2025',
        'fr_cite': '90 FR 46471 (T.D. TTB-202)',
        'fr_src': FR_TRYON,
        'ecfr_src': ECFR_TRYON,
        'xy': [-82.1971, 35.2532],
        'rk': 3723,
        'marker_note': (
            'Marker pin near Columbus in Polk County, North Carolina, inside the published 27 CFR § 9.298 '
            'boundary (a marker, not the delimited polygon boundary). No official digitised polygon is stored '
            'in this atlas; TTB’s narrative description in 90 FR 46471 and the 10 listed USGS 1:24,000 maps '
            'define the legal boundary.'
        ),
        'area': (
            'Approximately 176 square miles in Polk County, North Carolina, on the western edge of the '
            'Inner Piedmont of the Blue Ridge Mountains (elevations 712–1,656 feet, average 988 feet), '
            'bounded by the Polk–Rutherford County line, the North Carolina–South Carolina State line, '
            'and the 1,200-foot elevation contour. It does not lie within, nor contain, any other AVA.'
        ),
        'levels': (
            'Tryon Foothills AVA (27 CFR § 9.298; 90 FR 46471, T.D. TTB-202, effective 29 October 2025): '
            'standalone AVA in Polk County, North Carolina, not located within any other AVA. How much of '
            'a wine must come from the AVA is set by federal labelling rules (27 CFR § 4.25).'
        ),
        'story': (
            'Approximately 176 square miles on the western edge of the Inner Piedmont in Polk County, '
            'North Carolina, characterised in the TTB final rule by low mountains and rolling hills '
            '(712–1,656 feet) forming a nighttime thermal belt and a 200–210 day growing season. '
            'Established as an American Viticultural Area by T.D. TTB-202 (90 FR 46471, published '
            '29 September 2025, effective 29 October 2025).'
        ),
        'boundary_text': (
            'The Tryon Foothills viticultural area is located in Polk County, North Carolina. '
            'Approved maps (10 USGS 1:24,000): Lake Lure, Shingle Hollow, Pea Ridge, Rutherfordton South, '
            'Fingerville East, Fingerville West, Landrum, Saluda, Cliffield Mountain, and Mill Spring.\n\n'
            '(1) Beginning on the Lake Lure map at the intersection of the 1,200-foot elevation contour and '
            'the shared Polk-Rutherford County line just west of State Highway 9 and north of Owl Hollow Road, '
            'proceed clockwise along the shared Polk-Rutherford County line across the Shingle Hollow, Pea Ridge, '
            'Rutherford South, and Fingerville East maps to the North Carolina-South Carolina State line; then\n\n'
            '(2) Proceed west along the North Carolina-South Carolina State line across the Fingerville East, '
            'Fingerville West, Landrum, and Saluda maps to the 1,200-foot elevation contour north of Dug Hill Road; then\n\n'
            '(3) Proceed generally northerly along the meandering 1,200-foot elevation contour across the Landrum, '
            'Saluda, Mill Spring, Cliffield Mountain, Mill Spring, and Lake Lure maps, returning to the beginning point.'
        ),
        'try': [
            {'id': 'us-crest-of-the-blue-ridge-henderson-county', 'why': 'Adjacent mountain AVA immediately west in Henderson County, North Carolina.'},
            {'id': 'us-yadkin-valley', 'why': 'Established AVA to the northeast in western North Carolina.'},
        ],
        'aliases': [
            'Tryon Foothills',
            'Tryon Foothills AVA',
            'Tryon Foothills North Carolina',
            'Tryon Foothills NC',
            'Polk County NC AVA',
        ],
    },
    {
        'id': 'us-nashoba-valley',
        'local': 'Nashoba Valley',
        'en': 'Nashoba Valley',
        'alt': [],
        'states': ['MA'],
        'parent': None,
        'cfr': '27 CFR § 9.299',
        'sec': '9.299',
        'year': 2026,
        'eff_iso': '2026-04-23',
        'eff_human': '23 April 2026',
        'pub_human': '24 March 2026',
        'fr_cite': '91 FR 13967 (T.D. TTB-204)',
        'fr_src': FR_NASHOBA,
        'ecfr_src': ECFR_NASHOBA,
        'xy': [-71.6200, 42.4300],
        'rk': 3724,
        'marker_note': (
            'Marker pin near Bolton in Worcester County, Massachusetts, inside the published 27 CFR § 9.299 '
            'boundary (a marker, not the delimited polygon boundary). No official digitised polygon is stored '
            'in this atlas; TTB’s narrative description in 91 FR 13967 and the 2 listed USGS 1:100,000 maps '
            '(Hudson, MA and Clinton, MA) define the legal boundary.'
        ),
        'area': (
            'Approximately 18,367 acres in Worcester County, Massachusetts, bounded by I-495, Route 62, '
            'Route 70, Route 110, South Meadow Road, Moffett Street, Chace Hill Road, Chocksett Road, '
            'Pratts Junction Road, I-190, and Route 117 across Hudson, Clinton, Lancaster, Sterling, '
            'Bolton, and Leominster. It does not lie within, nor contain, any other AVA.'
        ),
        'levels': (
            'Nashoba Valley AVA (27 CFR § 9.299; 91 FR 13967, T.D. TTB-204, effective 23 April 2026): '
            'standalone AVA in Worcester County, Massachusetts, not located within any other AVA. How much '
            'of a wine must come from the AVA is set by federal labelling rules (27 CFR § 4.25).'
        ),
        'story': (
            'Approximately 18,367 acres in Worcester County, Massachusetts, distinguished in the TTB final '
            'rule by well-drained glacial till and alluvial soils (led by the Paxton series) and a Winkler '
            'Region III climate moderated by spring and summer breezes. Established as an American '
            'Viticultural Area by T.D. TTB-204 (91 FR 13967, published 24 March 2026, effective 23 April 2026).'
        ),
        'boundary_text': (
            'The Nashoba Valley viticultural area is located in Worcester County, Massachusetts. '
            'Approved maps (2 USGS 1:100,000): Hudson, MA (2021) and Clinton, MA (2021).\n\n'
            '(1) Beginning on the Hudson map at Route 62 (Central Street) and I-495 in Hudson, proceed '
            'southwest then westerly on Route 62 for 4.5 miles onto the Clinton map to Route 70 (Boylston Street); '
            '(2) north on Route 70/62 for 2.09 miles to Route 110/Main Street in Clinton; '
            '(3) south on Route 110/West Boylston Road for 1 mile to South Meadow Road; '
            '(4) north on South Meadow Road for 0.95 mile to Moffett Street in Lancaster; '
            '(5)–(9) northwest on Moffett Street, northeast on Chace Hill Road, northwesterly on Sterling Street/Route 62, '
            'Chocksett Road, and Pratts Junction Road to I-190; '
            '(10) northerly on I-190 for 2.35 miles to Route 117 in Leominster; '
            '(11) southeasterly on Route 117 for 7.8 miles onto the Hudson map to I-495; '
            '(12) southerly along I-495 to the beginning point.'
        ),
        'try': [
            {'id': 'us-southeastern-new-england', 'why': 'Larger established AVA in southeastern Massachusetts and southern New England.'},
        ],
        'aliases': [
            'Nashoba Valley',
            'Nashoba Valley AVA',
            'Nashoba Valley Massachusetts',
            'Nashoba Valley MA',
            'Worcester County MA AVA',
        ],
    },
    {
        'id': 'us-nine-lakes-of-east-tennessee',
        'local': 'Nine Lakes of East Tennessee',
        'en': 'Nine Lakes of East Tennessee',
        'alt': ['Nine Lakes'],
        'states': ['TN'],
        'parent': None,
        'cfr': '27 CFR § 9.300',
        'sec': '9.300',
        'year': 2026,
        'eff_iso': '2026-04-23',
        'eff_human': '23 April 2026',
        'pub_human': '24 March 2026',
        'fr_cite': '91 FR 13970 (T.D. TTB-205)',
        'fr_src': FR_NINE_LAKES,
        'ecfr_src': ECFR_NINE_LAKES,
        'xy': [-83.9207, 35.9606],
        'rk': 3725,
        'marker_note': (
            'Marker pin in Knox County (Knoxville), near the geographic centre of the 14-county '
            'published 27 CFR § 9.300 boundary (a marker, not the delimited polygon boundary). No official '
            'digitised polygon is stored in this atlas; TTB’s 32-step narrative description in 91 FR 13970 '
            'and the 6 listed USGS 1:100,000 maps define the legal boundary.'
        ),
        'area': (
            'Approximately 4,064 square miles (2,601,390 acres) across all or parts of 14 counties in '
            'northeastern Tennessee (Anderson, Blount, Campbell, Claiborne, Cocke, Grainger, Hamblen, '
            'Jefferson, Knox, Loudon, Monroe, Roane, Sevier, and Union) in the Valley and Ridge Province '
            'surrounding the nine TVA reservoir lakes. It does not lie within, nor contain, any other AVA.'
        ),
        'levels': (
            'Nine Lakes of East Tennessee AVA (27 CFR § 9.300; 91 FR 13970, T.D. TTB-205, effective '
            '23 April 2026): standalone AVA in northeastern Tennessee, not located within any other AVA. '
            'How much of a wine must come from the AVA is set by federal labelling rules (27 CFR § 4.25).'
        ),
        'story': (
            'Approximately 4,064 square miles in the Valley and Ridge Province of northeastern Tennessee '
            'across 14 counties surrounding the nine Tennessee Valley Authority lakes, marked by folded '
            'Paleozoic sedimentary ridges (1,100–1,500 feet) and valleys (700–1,000 feet), Ultisol soils, '
            'and a Winkler Region IV climate (212.8-day mean growing season). Established by T.D. TTB-205 '
            '(91 FR 13970, published 24 March 2026, effective 23 April 2026).'
        ),
        'boundary_text': (
            'The Nine Lakes of East Tennessee viticultural area is located in Anderson, Blount, Campbell, '
            'Claiborne, Cocke, Grainger, Hamblen, Jefferson, Knox, Loudon, Monroe, Roane, Sevier, and Union '
            'Counties, Tennessee. Approved maps (6 USGS 1:100,000): Middlesboro (1977), Morristown (1981), '
            'Knoxville (1983), Oak Ridge (1979), Watts Bar Lake (1981), and Cleveland (1981).\n\n'
            'Defined in 32 paragraphs in 27 CFR § 9.300(c) (91 FR 13973–13974): beginning at the Hancock-Claiborne '
            'County line and Virginia-Tennessee State line on the Middlesboro map, running west along the State line '
            'to Cumberland Gap National Historical Park, southwest along the 500-meter elevation contour past Lafollette '
            'to I-75, south along Campbell-Anderson, Anderson-Morgan, Roane-Morgan, Roane-Rhea, Roane-Meigs, '
            'Loudon-McMinn, and McMinn-Monroe County lines to State Road 39, northeast along the Cherokee National '
            'Forest and Great Smoky Mountains National Park boundaries, across Cocke County via I-40 and Highway 321 '
            'to the Greene-Cocke, Hamblen-Greene, Hawkins-Hamblen, Hawkins-Grainger, Grainger-Hancock, and '
            'Hancock-Claiborne County lines back to the beginning point.'
        ),
        'try': [
            {'id': 'us-appalachian-high-country', 'why': 'Adjacent Appalachian mountain AVA along the Tennessee–North Carolina–Virginia border.'},
        ],
        'aliases': [
            'Nine Lakes of East Tennessee',
            'Nine Lakes of East Tennessee AVA',
            'Nine Lakes',
            'Nine Lakes AVA',
            'East Tennessee AVA',
        ],
    },
    {
        'id': 'us-columbia-hills',
        'local': 'Columbia Hills',
        'en': 'Columbia Hills',
        'alt': [],
        'states': ['WA'],
        'parent': 'us-columbia-valley',
        'cfr': '27 CFR § 9.301',
        'sec': '9.301',
        'year': 2026,
        'eff_iso': '2026-09-16',
        'eff_human': '16 September 2026',
        'pub_human': '17 August 2026',
        'fr_cite': '91 FR 53191 (T.D. TTB-206)',
        'fr_src': FR_COLUMBIA_HILLS,
        'ecfr_src': ECFR_COLUMBIA_HILLS,
        'xy': [-120.8170, 45.6847],
        'rk': 3726,
        'marker_note': (
            'Marker pin near Maryhill in Klickitat County, Washington, inside the published 27 CFR § 9.301 '
            'boundary (a marker, not the delimited polygon boundary). No official digitised polygon is stored '
            'in this atlas; TTB’s narrative description in 91 FR 53191 and the 2 listed USGS 1:100,000 maps '
            '(Hood River OR-WA and Goldendale WA-OR) define the legal boundary.'
        ),
        'area': (
            '29,387 acres in Klickitat County, Washington, on the south-facing slopes and ice-age flood '
            'terraces of the Columbia Hills ridgeline along the north bank of the Columbia River between '
            'Rowena Gap / Cold Spring and Rock Creek, located entirely within the established Columbia Valley AVA.'
        ),
        'levels': (
            'Columbia Hills AVA (27 CFR § 9.301; 91 FR 53191, T.D. TTB-206, effective 16 September 2026): '
            'within the Columbia Valley AVA (27 CFR § 9.74). How much of a wine must come from the AVA '
            'is set by federal labelling rules (27 CFR § 4.25).'
        ),
        'story': (
            '29,387 acres on the south-facing hillslopes and ice-age flood-carved terraces of the Columbia Hills '
            'in Klickitat County, Washington, with 80 percent of the land within one mile of the Columbia River '
            'and coarse, well-drained basalt, loess, and wind-deposited sand soils. Established within the '
            'Columbia Valley AVA by T.D. TTB-206 (91 FR 53191, published 17 August 2026, effective 16 September 2026).'
        ),
        'boundary_text': (
            'The Columbia Hills viticultural area is located in Klickitat County, Washington. '
            'Approved maps (2 USGS 1:100,000): Hood River OR-WA (1982) and Goldendale, WA-OR (1980).\n\n'
            '(1) Beginning on the Hood River map at the intersection of the northern shoreline of the Columbia River '
            'and an unnamed creek due east of the marked “Cold Spring,” proceed northerly along the unnamed creek '
            'to its intersection with the 300-meter elevation contour; then\n\n'
            '(2) Proceed east along the 300-meter elevation contour to the eastern boundary of the Hood River map; then\n\n'
            '(3) Proceed north along the map boundary for approximately 400 feet; then\n\n'
            '(4) Proceed east onto the 320-meter elevation contour on the Goldendale map and continue east along the '
            '320-meter elevation contour to its intersection with the boundary between Range 18 East and Range 19 East, '
            'south of Sand Spring Canyon; then\n\n'
            '(5) Proceed southeast in a straight line for 9,000 feet (1.7 miles) to the intersection of the boundary '
            'between sections 31 and 32, T3N/R19E and the northern shoreline of the Columbia River; then\n\n'
            '(6) Proceed west along the northern shoreline of the Columbia River, returning to the beginning point.'
        ),
        'try': [
            {'id': 'us-columbia-valley', 'why': 'A larger AVA it lies in.'},
            {'id': 'us-columbia-gorge', 'why': 'Adjacent established AVA immediately to the west along the Columbia River.'},
            {'id': 'us-the-burn-of-columbia-valley', 'why': 'Adjacent established AVA immediately to the east across Rock Creek, also inside Columbia Valley.'},
        ],
        'aliases': [
            'Columbia Hills',
            'Columbia Hills AVA',
            'Columbia Hills Washington',
            'Columbia Hills WA',
            'Klickitat County AVA',
        ],
    },
]


def make_regions():
    for row in US_PACK09:
        rid = row['id']
        srcs = [row['fr_src'], row['ecfr_src']]
        d = {
            'id': rid,
            'name': {
                'local': row['local'],
                'en': row['en'],
                **({'alt': row['alt']} if row['alt'] else {}),
            },
            'country': 'US',
            'parent': row['parent'],
            'children': [],
            'classification': {
                'scheme': 'United States: American Viticultural Areas (27 CFR part 9)',
                'level': 'AVA',
                'eu_type': None,
                'register_id': row['cfr'],
                'status': 'registered',
                'year_created': {
                    'value': row['year'],
                    'unit': 'year',
                    'sources': srcs,
                    'note': f'Established by {row["fr_cite"]} (published {row["pub_human"]}); took effect on {row["eff_iso"]}.',
                },
                'governing_body': 'Alcohol and Tobacco Tax and Trade Bureau (TTB), US Department of the Treasury',
                'us_states': row['states'],
            },
            'identity_sources': srcs,
            'completeness': {
                'phase': 'partial',
                'expert_reviewed': False,
                'missing': [
                    'boundary (official digitised polygon not yet published; marker pin only)',
                    'sommelier layer',
                    'soil units from an official soil map',
                ],
            },
            'location': {
                'boundary_file': None,
                'boundary_source_tier': 'approx',
                'approx': True,
                'resolution': 'approx',
                'centroid': row['xy'],
                'bbox': [row['xy'][0], row['xy'][1], row['xy'][0], row['xy'][1]],
                'sources': srcs,
                'boundary_note': row['marker_note'],
            },
            'grapes': {
                'permitted': [],
                'unresolved': [],
                'note': GRAPE_NOTE,
                'sources': [S425],
            },
            'official_texts': {
                'boundary': {
                    'text': row['boundary_text'],
                    'lang': 'en',
                    'machine_translated': False,
                    'sources': srcs,
                },
            },
            'gaps': {
                'items': [
                    {
                        'what': 'Grape varieties',
                        'why': 'An American Viticultural Area (AVA) certifies only where the grapes were grown; federal rules set no grape list for it.',
                    }
                ],
                'checks': [],
                'checked': ACC,
            },
            'history': {
                'text': row['story'],
                'key_dates': [
                    {
                        'year': row['year'],
                        'event': f'Established as an American Viticultural Area ({row["cfr"]}; {row["fr_cite"]}, effective {row["eff_human"]})',
                    }
                ],
                'sources': [row['fr_src'], row['ecfr_src'], TTB_LIST],
            },
        }
        (ROOT / f'data/regions/{rid}.json').write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')


def update_parents_and_web():
    # 1. Parent data/regions/us-columbia-valley.json
    cv_p = ROOT / 'data/regions/us-columbia-valley.json'
    cv = json.loads(cv_p.read_text('utf8'))
    cv['children'] = sorted(set(cv.get('children', [])) | {'us-columbia-hills'})
    cv_p.write_text(json.dumps(cv, ensure_ascii=False, indent=1), 'utf8')

    # 2. data/web/regions.json
    rp = ROOT / 'data/web/regions.json'
    rj = json.loads(rp.read_text('utf8'))
    by_r = {x['id']: x for x in rj}
    for row in US_PACK09:
        rid = row['id']
        entry = {
            'id': rid,
            'local': row['local'],
            'en': row['en'],
            'tr': None,
            'alt': row['alt'],
            'c': 'US',
            'lvl': 'AVA',
            'eu': None,
            'st': 'registered',
            'parent': row['parent'],
            'kids': [],
            'xy': row['xy'],
            'bbox': [row['xy'][0], row['xy'][1], row['xy'][0], row['xy'][1]],
            'bsrc': 'approx',
            'tile': None,
            'rk': row['rk'],
        }
        if rid in by_r:
            rj[rj.index(by_r[rid])] = entry
        else:
            rj.append(entry)
            by_r[rid] = entry
    pe = by_r['us-columbia-valley']
    pe['kids'] = sorted(set(pe.get('kids', [])) | {'us-columbia-hills'})
    rj.sort(key=lambda x: x['id'])
    rp.write_text(json.dumps(rj, ensure_ascii=False, separators=(',', ':')), 'utf8')

    # 3. data/web/search.json
    sp = ROOT / 'data/web/search.json'
    sj = json.loads(sp.read_text('utf8'))
    by_s = {(x['k'], x['id']): x for x in sj}
    for row in US_PACK09:
        rid = row['id']
        se = {
            'k': 'region',
            'id': rid,
            't': row['local'],
            's': 'AVA · United States',
            'n': list(dict.fromkeys(b11.norm(a) for a in row['aliases'])),
        }
        if ('region', rid) in by_s:
            sj[sj.index(by_s['region', rid])] = se
        else:
            sj.append(se)
    sp.write_text(json.dumps(sj, ensure_ascii=False, separators=(',', ':')), 'utf8')

    # 4. data/web/facets.json
    fp = ROOT / 'data/web/facets.json'
    fj = json.loads(fp.read_text('utf8'))
    for row in US_PACK09:
        fj[row['id']] = {'lvl': 'AVA', 'w': 'new'}
    fp.write_text(json.dumps(fj, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    make_regions()
    update_parents_and_web()
    print(f'{len(US_PACK09)} US Pack 09 AVAs created and indexed (Tryon Foothills, Nashoba Valley, Nine Lakes of East Tennessee, Columbia Hills)')
