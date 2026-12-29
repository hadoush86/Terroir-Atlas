"""Tier 13, thirteenth list (United States 200 AVAs), group 99 (28 Dec 2026): US III — 25 AVAs (1,973 curated total).

United States (25): Fair Play (CA), Fennville (MI), Fiddletown (CA), Fort Ross-Seaview (CA),
Fountaingrove District (CA), Fredericksburg in the Texas Hill Country (TX), Gabilan Mountains (CA),
Goose Gap (WA), Grand River Valley (OH), Green Valley of Russian River Valley (CA), Guenoc Valley (CA),
Hames Valley (CA), Haw River Valley (NC), Hermann (MO), High Valley (CA), Hudson River Region (NY),
Indiana Uplands (IN), Inwood Valley (CA), Isle St. George (OH), Jahant (CA), Kanawha River Valley (WV),
Kelsey Bench-Lake County (CA), Knights Valley (CA), Lake Erie (NY/OH/PA), Lake Michigan Shore (MI).

Run after t13_us2_g98.py, before build_curated.py. Safe to run again: every value is set, not appended.
All TTB / eCFR 27 CFR Part 9 records cited here were read on 28 December 2026.
"""
import us_origin
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load
from t13_us1_g97 import S, ECFR, TTB_LIST, ECFR_425

ECFR_FPL = ECFR('9.168', 'Fair Play')
ECFR_FNV = ECFR('9.33', 'Fennville')
ECFR_FID = ECFR('9.81', 'Fiddletown')
ECFR_FRS = ECFR('9.221', 'Fort Ross-Seaview')
ECFR_FGD = ECFR('9.250', 'Fountaingrove District')
ECFR_FBT = ECFR('9.125', 'Fredericksburg in the Texas Hill Country')
ECFR_GAB = ECFR('9.288', 'Gabilan Mountains')
ECFR_GGP = ECFR('9.277', 'Goose Gap')
ECFR_GRV = ECFR('9.87', 'Grand River Valley')
ECFR_GVR = ECFR('9.57', 'Green Valley of Russian River Valley')
ECFR_GNV = ECFR('9.26', 'Guenoc Valley')
ECFR_HMV = ECFR('9.147', 'Hames Valley')
ECFR_HRV = ECFR('9.214', 'Haw River Valley')
ECFR_HRM = ECFR('9.71', 'Hermann')
ECFR_HVL = ECFR('9.189', 'High Valley')
ECFR_HUD = ECFR('9.47', 'Hudson River Region')
ECFR_INU = ECFR('9.228', 'Indiana Uplands')
ECFR_INW = ECFR('9.226', 'Inwood Valley')
ECFR_ISG = ECFR('9.51', 'Isle St. George')
ECFR_JAH = ECFR('9.199', 'Jahant')
ECFR_KRV = ECFR('9.111', 'Kanawha River Valley')
ECFR_KBL = ECFR('9.233', 'Kelsey Bench-Lake County')
ECFR_KNV = ECFR('9.76', 'Knights Valley')
ECFR_LER = ECFR('9.83', 'Lake Erie')
ECFR_LMS = ECFR('9.79', 'Lake Michigan Shore')

US3 = {
    'us-fair-play': {
        'history': (
            'Fair Play sits on decomposed-granite ridges between 2,000 and 3,000 feet in southern El Dorado County, California, nested within El Dorado and Sierra Foothills AVAs. Established on 27 April 2001 (27 CFR § 9.168), high elevation and well-drained granitic soils favour Zinfandel, Cabernet Sauvignon, Syrah, Barbera and Petite Sirah.',
            [(2001, 'Established as an American Viticultural Area (27 CFR § 9.168, effective 27 April 2001)')],
            [ECFR_FPL, TTB_LIST],
        ),
        'search': ['Fair Play', 'Fair Play AVA', 'Fair Play El Dorado'],
    },
    'us-fennville': {
        'history': (
            'Fennville lies on sandy glacial ridges a few miles inland from Lake Michigan in Allegan County, southwestern Michigan, nested within Lake Michigan Shore AVA. Established on 19 October 1981 (27 CFR § 9.33), lake-effect snow cover and spring cooling moderate frosts for Riesling, Pinot Grigio, Chardonnay and Cabernet Franc.',
            [(1981, 'Established as an American Viticultural Area (27 CFR § 9.33, effective 19 October 1981)')],
            [ECFR_FNV, TTB_LIST],
        ),
        'search': ['Fennville', 'Fennville AVA', 'Fennville Michigan'],
    },
    'us-fiddletown': {
        'history': (
            'Fiddletown covers elevated Sierra foothill slopes east of Plymouth in Amador County, California, nested within Sierra Foothills AVA. Established on 3 November 1983 (27 CFR § 9.81), slightly cooler upland elevations at 1,500–2,500 feet shape structured Zinfandel, Barbera, Syrah and Sangiovese.',
            [(1983, 'Established as an American Viticultural Area (27 CFR § 9.81, effective 3 November 1983)')],
            [ECFR_FID, TTB_LIST],
        ),
        'search': ['Fiddletown', 'Fiddletown AVA', 'Fiddletown Amador'],
    },
    'us-fort-ross-seaview': {
        'history': (
            'Fort Ross-Seaview occupies steep coastal ridges rising above the Pacific Ocean fog layer at 920–1,800 feet in western Sonoma County, California, nested within Sonoma Coast and North Coast AVAs. Established on 14 December 2011 (27 CFR § 9.221), marine cooling and direct coastal sunshine yield tense, mineral Pinot Noir and Chardonnay.',
            [(2011, 'Established as an American Viticultural Area (27 CFR § 9.221, effective 14 December 2011)')],
            [ECFR_FRS, TTB_LIST],
        ),
        'search': ['Fort Ross-Seaview', 'Fort Ross Seaview AVA', 'Fort Ross-Seaview Sonoma'],
    },
    'us-fountaingrove-district': {
        'history': (
            'Fountaingrove District spans volcanic western slopes of the Mayacamas Mountains northeast of Santa Rosa in Sonoma County, California, nested within North Coast AVA. Established on 20 March 2015 (27 CFR § 9.250), hillside elevations and coastal cooling favour Cabernet Sauvignon, Merlot, Syrah and Chardonnay.',
            [(2015, 'Established as an American Viticultural Area (27 CFR § 9.250, effective 20 March 2015)')],
            [ECFR_FGD, TTB_LIST],
        ),
        'search': ['Fountaingrove District', 'Fountaingrove District AVA', 'Fountaingrove Sonoma'],
    },
    'us-fredericksburg-in-the-texas-hill-country': {
        'history': (
            'Fredericksburg in the Texas Hill Country surrounds the town of Fredericksburg in Gillespie County, central Texas, nested within Texas Hill Country AVA. Established on 22 December 1988 (27 CFR § 9.125), limestone-and-sandy-loam Pedernales River valley soils support Tempranillo, Mourvèdre, Viognier and Cabernet Sauvignon.',
            [(1988, 'Established as an American Viticultural Area (27 CFR § 9.125, effective 22 December 1988)')],
            [ECFR_FBT, TTB_LIST],
        ),
        'search': ['Fredericksburg in the Texas Hill Country', 'Fredericksburg AVA', 'Fredericksburg Texas'],
    },
    'us-gabilan-mountains': {
        'history': (
            'Gabilan Mountains spans high granitic and limestone-bearing ridges above 1,520 feet along the Monterey–San Benito county line in California, encompassing Chalone and Mt. Harlan AVAs. Established on 14 September 2022 (27 CFR § 9.288), mountain elevations above coastal fog yield crisp Pinot Noir, Chardonnay and Syrah.',
            [(2022, 'Established as an American Viticultural Area (27 CFR § 9.288, effective 14 September 2022)')],
            [ECFR_GAB, TTB_LIST],
        ),
        'search': ['Gabilan Mountains', 'Gabilan Mountains AVA'],
    },
    'us-goose-gap': {
        'history': (
            'Goose Gap occupies east-west folded basalt slopes of Goose Hill in Benton County, Washington, nested within Yakima Valley and Columbia Valley AVAs. Established on 2 August 2021 (27 CFR § 9.277), north- and northeast-facing slopes moderate afternoon heat for Cabernet Sauvignon, Syrah, Merlot and Chardonnay.',
            [(2021, 'Established as an American Viticultural Area (27 CFR § 9.277, effective 2 August 2021)')],
            [ECFR_GGP, TTB_LIST],
        ),
        'search': ['Goose Gap', 'Goose Gap AVA', 'Goose Gap Washington'],
    },
    'us-grand-river-valley': {
        'history': (
            'Grand River Valley follows the Grand River valley south of Lake Erie across Lake, Geauga and Ashtabula counties in northeastern Ohio, nested within Lake Erie AVA. Established on 21 November 1983 (27 CFR § 9.87), lake moderation extends autumn ripening for Riesling, Pinot Gris, Chardonnay, Pinot Noir and Cabernet Franc.',
            [(1983, 'Established as an American Viticultural Area (27 CFR § 9.87, effective 21 November 1983)')],
            [ECFR_GRV, TTB_LIST],
        ),
        'search': ['Grand River Valley', 'Grand River Valley AVA', 'Grand River Valley Ohio'],
    },
    'us-green-valley-of-russian-river-valley': {
        'history': (
            'Green Valley of Russian River Valley occupies the cool, fog-drenched southwestern corner of Russian River Valley around Sebastopol and Forestville in Sonoma County, California, nested within Russian River Valley, Sonoma Coast and North Coast AVAs. Established on 21 December 1983 (27 CFR § 9.57), sandy Goldridge soils shape bright Pinot Noir and Chardonnay.',
            [(1983, 'Established as an American Viticultural Area (27 CFR § 9.57, effective 21 December 1983)')],
            [ECFR_GVR, TTB_LIST],
        ),
        'search': ['Green Valley of Russian River Valley', 'Green Valley Sonoma AVA'],
    },
    'us-guenoc-valley': {
        'history': (
            'Guenoc Valley occupies a warm, sheltered mountain valley in southeastern Lake County extending slightly into Napa County, California, nested within North Coast AVA. Established on 21 December 1981 (27 CFR § 9.26), volcanic and alluvial valley soils favour Cabernet Sauvignon, Petite Sirah, Merlot and Sauvignon Blanc.',
            [(1981, 'Established as an American Viticultural Area (27 CFR § 9.26, effective 21 December 1981)')],
            [ECFR_GNV, TTB_LIST],
        ),
        'search': ['Guenoc Valley', 'Guenoc Valley AVA', 'Guenoc Lake County'],
    },
    'us-hames-valley': {
        'history': (
            'Hames Valley lies in the warm southern reaches of Monterey County northwest of Paso Robles, California, nested within Monterey and Central Coast AVAs. Established on 25 April 1994 (27 CFR § 9.147), wide diurnal temperature swings and sheltered hills produce ripe Cabernet Sauvignon, Syrah, Merlot and Petite Sirah.',
            [(1994, 'Established as an American Viticultural Area (27 CFR § 9.147, effective 25 April 1994)')],
            [ECFR_HMV, TTB_LIST],
        ),
        'search': ['Hames Valley', 'Hames Valley AVA', 'Hames Valley Monterey'],
    },
    'us-haw-river-valley': {
        'history': (
            'Haw River Valley spans rolling Piedmont uplands along the Haw River across six counties between Greensboro and Chapel Hill in north-central North Carolina. Established on 30 March 2009 (27 CFR § 9.214), warm summers and clay-loam soils support Chambourcin, Cabernet Franc, Merlot, Viognier and Muscadine.',
            [(2009, 'Established as an American Viticultural Area (27 CFR § 9.214, effective 30 March 2009)')],
            [ECFR_HRV, TTB_LIST],
        ),
        'search': ['Haw River Valley', 'Haw River Valley AVA', 'Haw River North Carolina'],
    },
    'us-hermann': {
        'history': (
            'Hermann overlooks the Missouri River in Gasconade County, east-central Missouri, nested within Ozark Mountain AVA. Established on 18 August 1983 (27 CFR § 9.71), nineteenth-century German-settled loess river bluffs sustain Norton (Cynthiana), Vignoles, Vidal Blanc and Chambourcin.',
            [(1983, 'Established as an American Viticultural Area (27 CFR § 9.71, effective 18 August 1983)')],
            [ECFR_HRM, TTB_LIST],
        ),
        'search': ['Hermann', 'Hermann AVA', 'Hermann Missouri'],
    },
    'us-high-valley': {
        'history': (
            'High Valley sits in a high-elevation east-west volcanic valley and flanking ridges north and east of Clear Lake in Lake County, California, nested within Clear Lake and North Coast AVAs. Under 27 CFR § 9.189 (effective 1 August 2005; boundary revision effective 5 July 2023), elevations from 1,600 to 3,000 feet cool Cabernet Sauvignon, Zinfandel, Syrah and Sauvignon Blanc.',
            [(2005, 'Established as an American Viticultural Area (27 CFR § 9.189, effective 1 August 2005)'), (2023, '27 CFR § 9.189 boundary record effective 5 July 2023 (High Valley AVA)')],
            [ECFR_HVL, TTB_LIST],
        ),
        'search': ['High Valley', 'High Valley AVA', 'High Valley Lake County'],
    },
    'us-hudson-river-region': {
        'history': (
            'Hudson River Region runs along both banks of the Hudson River from just north of New York City to south of Albany across eastern New York State. Established on 6 July 1982 (27 CFR § 9.47), river-moderated shale-and-slate slopes support Cabernet Franc, Riesling, Chardonnay, Seyval Blanc and Baco Noir.',
            [(1982, 'Established as an American Viticultural Area (27 CFR § 9.47, effective 6 July 1982)')],
            [ECFR_HUD, TTB_LIST],
        ),
        'search': ['Hudson River Region', 'Hudson River Region AVA', 'Hudson Valley wine'],
    },
    'us-indiana-uplands': {
        'history': (
            'Indiana Uplands spans unglaciated limestone and sandstone hills across south-central Indiana from south of Indianapolis to the Ohio River. Established on 5 February 2013 (27 CFR § 9.228), well-drained upland ridges favour Chambourcin, Traminette, Vidal Blanc and Vignoles.',
            [(2013, 'Established as an American Viticultural Area (27 CFR § 9.228, effective 5 February 2013)')],
            [ECFR_INU, TTB_LIST],
        ),
        'search': ['Indiana Uplands', 'Indiana Uplands AVA', 'Indiana Uplands Indiana'],
    },
    'us-inwood-valley': {
        'history': (
            'Inwood Valley occupies a volcanic valley at 1,000–3,000 feet on the western flank of Mount Lassen in Shasta County, northern California. Established on 15 October 2012 (27 CFR § 9.226), cool mountain air drainage and volcanic soils shape Zinfandel, Cabernet Sauvignon, Syrah and Chardonnay.',
            [(2012, 'Established as an American Viticultural Area (27 CFR § 9.226, effective 15 October 2012)')],
            [ECFR_INW, TTB_LIST],
        ),
        'search': ['Inwood Valley', 'Inwood Valley AVA', 'Inwood Valley Shasta'],
    },
    'us-isle-st-george': {
        'history': (
            'Isle St. George covers North Bass Island in western Lake Erie, Ottawa County, northern Ohio, nested within Lake Erie AVA. Established on 20 August 1982 (27 CFR § 9.51), surrounding lake water provides a long frost-free growing season for Catawba, Niagara, Vidal Blanc and Riesling.',
            [(1982, 'Established as an American Viticultural Area (27 CFR § 9.51, effective 20 August 1982)')],
            [ECFR_ISG, TTB_LIST],
        ),
        'search': ['Isle St. George', 'Isle St George AVA', 'North Bass Island'],
    },
    'us-jahant': {
        'history': (
            'Jahant occupies a dry, sandy-loam corridor in central Lodi AVA between Dry Creek and the Mokelumne River in Sacramento and San Joaquin counties, California. Established on 16 August 2006 (27 CFR § 9.199), Delta cooling and pinkish hardpan soils produce Zinfandel, Cabernet Sauvignon, Merlot and Chardonnay.',
            [(2006, 'Established as an American Viticultural Area (27 CFR § 9.199, effective 16 August 2006)')],
            [ECFR_JAH, TTB_LIST],
        ),
        'search': ['Jahant', 'Jahant AVA', 'Jahant Lodi'],
    },
    'us-kanawha-river-valley': {
        'history': (
            'Kanawha River Valley follows the Kanawha River floodplain and flanking hills in western West Virginia, nested within Ohio River Valley AVA. Established on 8 April 1986 (27 CFR § 9.111), sheltered river-valley microclimates support Chambourcin, Seyval Blanc, Vidal Blanc and Norton.',
            [(1986, 'Established as an American Viticultural Area (27 CFR § 9.111, effective 8 April 1986)')],
            [ECFR_KRV, TTB_LIST],
        ),
        'search': ['Kanawha River Valley', 'Kanawha River Valley AVA', 'Kanawha West Virginia'],
    },
    'us-kelsey-bench-lake-county': {
        'history': (
            'Kelsey Bench-Lake County covers elevated, gently sloping volcanic and alluvial benches south of Big Valley in Lake County, California, nested within Clear Lake and North Coast AVAs. Established on 1 November 2013 (27 CFR § 9.233), iron-rich red volcanic soils favour Cabernet Sauvignon, Zinfandel, Merlot and Sauvignon Blanc.',
            [(2013, 'Established as an American Viticultural Area (27 CFR § 9.233, effective 1 November 2013)')],
            [ECFR_KBL, TTB_LIST],
        ),
        'search': ['Kelsey Bench-Lake County', 'Kelsey Bench AVA', 'Kelsey Bench Lake County'],
    },
    'us-knights-valley': {
        'history': (
            'Knights Valley sits in a warm inland valley between Alexander Valley and Calistoga on the northwestern flank of Mount St. Helena in Sonoma County, California, nested within Northern Sonoma and North Coast AVAs. Established on 21 November 1983 (27 CFR § 9.76), gravelly volcanic alluvial soils favour Cabernet Sauvignon, Merlot, Sauvignon Blanc and Chardonnay.',
            [(1983, 'Established as an American Viticultural Area (27 CFR § 9.76, effective 21 November 1983)')],
            [ECFR_KNV, TTB_LIST],
        ),
        'search': ['Knights Valley', 'Knights Valley AVA', 'Knights Valley Sonoma'],
    },
    'us-lake-erie': {
        'history': (
            'Lake Erie stretches along the southern shore of Lake Erie across western New York, northwestern Pennsylvania and northern Ohio, containing Grand River Valley and Isle St. George AVAs. Established on 21 November 1983 (27 CFR § 9.83), lake-moderated sandy glacial-beach ridges support Riesling, Chardonnay, Cabernet Franc, Vidal Blanc and Concord.',
            [(1983, 'Established as an American Viticultural Area (27 CFR § 9.83, effective 21 November 1983)')],
            [ECFR_LER, TTB_LIST],
        ),
        'search': ['Lake Erie', 'Lake Erie AVA'],
    },
    'us-lake-michigan-shore': {
        'history': (
            'Lake Michigan Shore occupies the southwestern corner of Michigan along Lake Michigan, containing Fennville AVA. Established on 13 October 1983 (27 CFR § 9.79), prevailing westerly winds off Lake Michigan moderate winter cold and extend autumn ripening for Riesling, Pinot Grigio, Chardonnay, Pinot Noir and Cabernet Franc.',
            [(1983, 'Established as an American Viticultural Area (27 CFR § 9.79, effective 13 October 1983)')],
            [ECFR_LMS, TTB_LIST],
        ),
        'search': ['Lake Michigan Shore', 'Lake Michigan Shore AVA', 'Lake Michigan Shore Michigan'],
    },
}


def apply(rid, x):
    p = f'data/regions/{rid}.json'
    d = load(p)
    text, dates, src = x['history']
    d['history'] = {'text': text, 'key_dates': [{'year': a, 'event': b} for a, b in dates], 'sources': src}
    us_origin.history(rid, d)
    d['completeness']['missing'] = [m for m in d['completeness']['missing'] if m in ('boundary', 'hierarchy')] + ['sommelier layer', 'soil units from an official soil map']
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')


def search_names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, x in US3.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in US3.items():
        apply(rid, x)
    search_names()
    print(len(US3), 'regions')
