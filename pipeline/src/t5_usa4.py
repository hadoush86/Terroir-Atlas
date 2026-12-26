"""Tier 5, fourth list, group 18 (26 Dec 2026): nine wine areas of North America (US AVAs + BC GI).

Sierra Foothills, Santa Maria Valley, Edna Valley, Mendocino Ridge, Petaluma Gap (California);
Yamhill-Carlton (Oregon); Wahluke Slope (Washington); Columbia Gorge (Oregon/Washington);
Similkameen Valley (British Columbia, Canada).

Run after t5_iberia4.py, before build_curated.py. Safe to run again: every value is set, not appended.
All official Wine Institute (Capstone California / Discover California Wines), Federal Register (GovInfo),
Oregon Wine Board, Washington State Wine Commission and Wine Growers British Columbia pages cited here
were read on 26 December 2026. Existing TTB effective dates and CFR citations stay as they are.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import LAW, ROOT, label_rules, load

S = lambda url, title, pub, tier='official': {'url': url, 'title': title, 'publisher': pub, 'accessed': '2026-12-26', 'tier': tier}
OWN = 'Summary, in our own words, of '

CAP = lambda path, title: S(f'https://capstonecalifornia.com/study-guides/{path}', title, 'Capstone California (Wine Institute)')
SF_NEV = CAP('regions/sierra_foothills/nevada/local_terroir', 'Sierra Foothills: local terroir')
SF_SYR = CAP('varieties/red/syrah/wine_growing_areas', 'Syrah wine growing areas in California')
SF_DCW = S('https://discovercaliforniawines.com/blog/exploring-wines-from-the-northern-sierra-foothills/',
           'Exploring wines from the Northern Sierra Foothills', 'Wine Institute (discovercaliforniawines.com)')
SLO_TER = CAP('regions/central_coast/san_luis_obispo_county/local_terroir', 'San Luis Obispo County & Central Coast: local terroir')
CA_PN = CAP('varieties/red/pinot_noir/wine_growing_areas', 'Pinot Noir in California: wine growing areas')
MEND_TER = CAP('regions/north_coast/mendocino_county/terroir', 'Mendocino County: terroir')
MEND_FR = S('https://www.govinfo.gov/content/pkg/FR-2026-12-07/xhtml/FR-2026-12-07.html',
            'T.D. TTB-207 (91 FR 79898, 7 December 2026): Renaming of the Mendocino Ridge Viticultural Area (effective 6 January 2027)',
            'Alcohol and Tobacco Tax and Trade Bureau (TTB), via GovInfo Federal Register')
SON_OV = CAP('regions/north_coast/sonoma_county', 'Sonoma County overview')
WSC_OV = CAP('regions/north_coast/west_sonoma_coast', 'West Sonoma Coast overview')

OR_YC = S('https://www.oregonwine.org/regions/willamette-valley/yamhill-carlton-ava/', 'Yamhill-Carlton AVA', 'Oregon Wine Board')
OR_CG = S('https://www.oregonwine.org/regions/columbia-gorge/', 'Columbia Gorge AVA', 'Oregon Wine Board')
WA_WS = S('https://www.washingtonwine.org/resource/wahluke-slope-ava/', 'Wahluke Slope AVA', 'Washington State Wine Commission')
WA_WS_PDF = S('https://www.washingtonwine.org/wp-content/uploads/2021/01/AVA-Profiles_Wahluke-Slope.pdf', 'Wahluke Slope AVA Profile', 'Washington State Wine Commission')
BC_SIM = S('https://winebc.com/wine-regions/similkameen-valley/', 'Similkameen Valley Wine Region', 'Wine Growers British Columbia')

USA4 = {
    'us-sierra-foothills': {
        'kind': 'ava', 'name': 'Sierra Foothills', 'where': 'California',
        'history': (
            'Stretching along the lower western slope of the Sierra Nevada across eight counties, the Sierra Foothills AVA was established in 1987, encompassing historic Gold Rush winegrowing districts including El Dorado, Amador and Calaveras.',
            [(1987, 'Sierra Foothills takes effect as an AVA')],
            [SF_NEV, SF_DCW],
        ),
        'land': (
            OWN + 'the Capstone California (Wine Institute) study guides.\n\n'
            'Rises from 1,000 feet (305 m) above the Central Valley floor up to 4,000 feet (1,220 m) on the western slope of the Sierra Nevada. Residual soils derive from granitic, volcanic and older metamorphic rock. Dry, sunny, fog-free summers moderated by Delta air and cool nighttime mountain breezes yield grapes with bright acidity; winter rainfall averages 15 to 40 inches (380–1,020 mm).',
            [SF_NEV],
        ),
        'search': ['sierra foothills', 'sierra foothills ava'],
    },
    'us-santa-maria-valley': {
        'kind': 'ava', 'name': 'Santa Maria Valley', 'where': 'California',
        'history': (
            'Established in 1981 on the northern edge of Santa Barbara County (extending into southern San Luis Obispo County), Santa Maria Valley was among California’s earliest federally recognised AVAs and is home to historic cool-climate coastal vineyards.',
            [(1981, 'Santa Maria Valley takes effect as an AVA')],
            [SLO_TER, CA_PN],
        ),
        'land': (
            OWN + 'the Capstone California (Wine Institute) study guides.\n\n'
            'Occupying the northern perimeter of Santa Barbara County on California’s Central Coast with 2,696 vineyard acres (1,091 ha), the valley opens directly to Pacific marine air, giving cool growing conditions and long hang times suited to Pinot Noir, Chardonnay and Syrah.',
            [SLO_TER, CA_PN],
        ),
        'search': ['santa maria valley', 'santa maria valley ava'],
    },
    'us-edna-valley': {
        'kind': 'ava', 'name': 'Edna Valley', 'where': 'California',
        'history': (
            'Named for the small community of Edna established circa 1883 in San Luis Obispo County, Edna Valley was recognised as a federal AVA in 1982 for its cool, marine-moderated Central Coast climate.',
            [(1883, 'Community of Edna established'), (1982, 'Edna Valley takes effect as an AVA')],
            [SLO_TER],
        ),
        'land': (
            OWN + 'the Capstone California (Wine Institute) study guide.\n\n'
            'A 22,400-acre (9,065 ha) northwest-to-southeast valley just 5 miles (8 km) from the Pacific Ocean between the Santa Lucia and San Luis Ranges, at 238–480 feet (72.5–146.3 m) elevation. Cool breezes and morning fog funnel unimpeded from Morro Bay through Los Osos Valley, creating one of California’s longest growing seasons (Winkler Region I–II, ~20 inches / 508 mm winter rain) on sandy clay loam and calcareous clay soils.',
            [SLO_TER],
        ),
        'search': ['edna valley', 'edna valley ava'],
    },
    'us-mendocino-ridge': {
        'kind': 'ava', 'name': 'Mendocino Ridge', 'where': 'California',
        'history': (
            'Established in 1997 as a non-contiguous coastal mountain AVA in Mendocino County inside the North Coast AVA, Mendocino Ridge groups high-elevation ridgetop sites rising above the coastal marine layer. On 7 December 2026 (T.D. TTB-207, 91 FR 79898), TTB published a final rule renaming the AVA to “Mendocino Coast Ridge”, scheduled to take effect on 6 January 2027 (not yet in force as of 26 December 2026), with no boundary change and a two-year label transition through 8 January 2029.',
            [(1997, 'Mendocino Ridge takes effect as an AVA'), (2026, 'TTB publishes final rule (7 December) to rename the AVA to Mendocino Coast Ridge, effective 6 January 2027')],
            [MEND_TER, MEND_FR],
        ),
        'land': (
            OWN + 'the Capstone California (Wine Institute) study guide and TTB Federal Register notice.\n\n'
            'Situated in the rugged coastal mountains of western Mendocino County inside the North Coast AVA, pairing cool Pacific influence with ridgetop sun exposure on weathered sedimentary sandstone and gravelly loam soils.',
            [MEND_TER, MEND_FR],
        ),
        'expert_rule_note': (
            'The AVA law sets no grape list, yield or ageing time. Scheduled regulatory update (not yet in force as of 26 December 2026): T.D. TTB-207 (91 FR 79898, published 7 December 2026) renames the “Mendocino Ridge” AVA (27 CFR 9.158) to “Mendocino Coast Ridge”, effective 6 January 2027, without altering its size or boundaries, with a two-year label transition period until 8 January 2029.',
            MEND_FR,
        ),
        'search': ['mendocino ridge', 'mendocino ridge ava', 'mendocino coast ridge'],
    },
    'us-petaluma-gap': {
        'kind': 'ava', 'name': 'Petaluma Gap', 'where': 'California',
        'history': (
            'Approved by TTB in December 2017 and effective in January 2018 as Sonoma County’s eighteenth AVA (also extending into Marin County), Petaluma Gap defines the wind-funnelled coastal corridor linking the Pacific Ocean to San Pablo Bay.',
            [(2017, 'Petaluma Gap AVA approved by TTB'), (2018, 'Petaluma Gap takes effect as an AVA')],
            [SON_OV, CA_PN],
        ),
        'land': (
            OWN + 'the Capstone California (Wine Institute) study guides.\n\n'
            'Part of the true coastal band of southern Sonoma County south of West Sonoma Coast, where a break in the coastal mountains channels cool Pacific wind and fog inland, yielding crisp cool-climate Pinot Noir, Chardonnay and Syrah.',
            [SON_OV, WSC_OV, CA_PN],
        ),
        'search': ['petaluma gap', 'petaluma gap ava'],
    },
    'us-yamhill-carlton': {
        'kind': 'ava', 'name': 'Yamhill-Carlton', 'where': 'Oregon',
        'history': (
            'Pioneering vineyards were planted in 1974 by Pat and Joe Campbell (Elk Cove Vineyard) and Roy and Betty Wahle (Wahle Vineyard). Nested inside the northern Willamette Valley, Yamhill-Carlton was established as a federal AVA in 2004.',
            [(1974, 'First modern vineyards planted (Elk Cove and Wahle)'), (2004, 'Yamhill-Carlton established as an AVA')],
            [OR_YC],
        ),
        'land': (
            OWN + 'the Oregon Wine Board AVA profile.\n\n'
            'Horseshoe-shaped low ridges surrounding the towns of Yamhill and Carlton along the North Yamhill River, spanning 58,100 total acres (23,500 ha) with 2,405 acres (970 ha) planted on ancient marine sedimentary soils (Willakenzie series).',
            [OR_YC],
        ),
        'search': ['yamhill carlton', 'yamhill-carlton ava', 'yamhill-carlton district'],
    },
    'us-wahluke-slope': {
        'kind': 'ava', 'name': 'Wahluke Slope', 'where': 'Washington',
        'history': (
            'Taking its name from a Native American term meaning “watering place”, Wahluke Slope was designated as a sub-appellation of the Columbia Valley in 2006 and today accounts for roughly 15% of Washington’s total vineyard acreage.',
            [(2006, 'Wahluke Slope designated as an AVA')],
            [WA_WS, WA_WS_PDF],
        ),
        'land': (
            OWN + 'the Washington State Wine Commission AVA profile.\n\n'
            'An isolated 81,000-acre (32,780 ha) giant ancestral alluvial fan near Mattawa in south-central Washington (8,932 acres under vine), bounded by the Columbia River, Saddle Mountains and Hanford Reach National Monument. One of Washington’s warmest, driest AVAs (~6 inches annual precipitation), sloping uniformly south from 1,480 down to 425 feet (most vines below 1,000 feet) on wind-blown sand.',
            [WA_WS, WA_WS_PDF],
        ),
        'search': ['wahluke slope', 'wahluke slope ava'],
    },
    'us-columbia-gorge': {
        'kind': 'ava', 'name': 'Columbia Gorge', 'where': 'Oregon and Washington',
        'history': (
            'Straddling the Columbia River along the Oregon–Washington border 60 miles east of Portland, the Columbia Gorge AVA was established in 2004 to recognise its steep, transitional climatic corridor.',
            [(2004, 'Columbia Gorge established as an AVA')],
            [OR_CG],
        ),
        'land': (
            OWN + 'the Oregon Wine Board AVA profile.\n\n'
            'Covers 186,610 total acres (75,520 ha; 120,010 acres in Oregon) with 925 acres (375 ha) planted across volcanic, lahar, loess, silt and sand soils. Its dramatic west-to-east transitional climate shifts rapidly from cool marine-influenced slopes to arid eastern hills, yielding wines riper than western Oregon yet brighter in acidity than eastern Columbia Valley.',
            [OR_CG],
        ),
        'search': ['columbia gorge', 'columbia gorge ava'],
    },
    'ca-similkameen-valley': {
        'kind': 'gi', 'name': 'Similkameen Valley', 'where': 'British Columbia',
        'history': (
            'An interior river valley immediately southwest of the Okanagan in southern British Columbia, Similkameen Valley is a protected British Columbia Geographical Indication (BC VQA) with 768 acres planted across more than 20 grape varieties.',
            [(2021, 'Similkameen Valley PGI registered in the UK GI register (1 April)')],
            [BC_SIM],
        ),
        'land': (
            OWN + 'the Wine Growers British Columbia regional profile.\n\n'
            'A wind-swept interior valley of stone, gravel and silty loam soils deposited by glacial activity and rushing rivers, where marked diurnal temperature swings support both bold reds and crisp, aromatic whites across 768 planted acres.',
            [BC_SIM],
        ),
        'search': ['similkameen', 'similkameen valley bc', 'similkameen valley gi'],
    },
}

SHORT = {
    'us-santa-maria-valley': 'Five wineries from the undated Santa Maria Valley Wine Trail directory of the Santa Barbara Vintners Association, read on 13 December 2026. This is a small selection, not a ranking.',
}


def apply(rid, x):
    p = f'data/regions/{rid}.json'
    d = load(p)
    text, dates, src = x['history']
    d['history'] = {'text': text, 'key_dates': [{'year': a, 'event': b} for a, b in dates], 'sources': src}
    d.setdefault('official_texts', {})['link'] = {'text': x['land'][0], 'lang': 'en', 'machine_translated': False, 'sources': x['land'][1]}
    if x['kind'] == 'ava':
        rnote = x['expert_rule_note'][0] if x.get('expert_rule_note') else 'The AVA law sets no grape list, yield or ageing time.'
        srcs = list(LAW) + ([x['expert_rule_note'][1]] if x.get('expert_rule_note') else [])
        d['styles'] = {
            **(d.get('styles') or {}),
            'rules': {'ageing': label_rules(x['name'], x['where']), 'note': rnote},
            'sources': srcs,
        }
        d['completeness']['missing'] = ['sommelier layer', 'soil units from an official soil map']
    else:
        d['completeness']['missing'] = [m for m in d['completeness']['missing'] if m in ('boundary', 'hierarchy')] + ['sommelier layer', 'soil units from an official soil map']
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')


def producers():
    for rid, note in SHORT.items():
        p = ROOT / f'data/wines/{rid}.json'
        w = json.loads(p.read_text('utf8'))
        w['producers']['selection_note'] = note
        p.write_text(json.dumps(w, ensure_ascii=False, separators=(',', ':')), 'utf8')


def search_names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, x in USA4.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in USA4.items():
        apply(rid, x)
    producers()
    search_names()
    print(len(USA4), 'regions')
