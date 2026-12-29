"""Tier 13, thirteenth list (United States 200 AVAs), group 104 (28 Dec 2026): US VIII — final 25 AVAs (2,098 curated total; 200/200 US AVAs complete).

United States (25): Tracy Hills (CA), Trinity Lakes (CA), Tualatin Hills (OR), Ulupalakua (HI),
Upper Cumberland (TN), Upper Hiwassee Highlands (GA/NC), Upper Hudson (NY), Upper Lake Valley (CA),
Upper Mississippi River Valley (IL/IA/MN/WI), Verde Valley (AZ), Virginia Peninsula (VA),
Virginia's Eastern Shore (VA), Warren Hills (NJ), West Elks (CO), Western Connecticut Highlands (CT),
White Bluffs (WA), Wild Horse Valley (CA), Willcox (AZ), Willow Creek (CA), Winters Highlands (CA),
Wisconsin Ledge (WI), Yadkin Valley (NC), York Mountain (CA), Yountville (CA), Yucaipa Valley (CA).

Run after t13_us7_g103.py, before build_curated.py. Safe to run again: every value is set, not appended.
All TTB / eCFR 27 CFR Part 9 records cited here were read on 28 December 2026.
"""
import us_origin
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load
from t13_us1_g97 import S, ECFR, TTB_LIST, ECFR_425

ECFR_TRH = ECFR('9.204', 'Tracy Hills')
ECFR_TRL = ECFR('9.184', 'Trinity Lakes')
ECFR_TUH = ECFR('9.268', 'Tualatin Hills')
ECFR_ULU = ECFR('9.278', 'Ulupalakua')
ECFR_UCM = ECFR('9.294', 'Upper Cumberland')
ECFR_UHH = ECFR('9.234', 'Upper Hiwassee Highlands')
ECFR_UHD = ECFR('9.264', 'Upper Hudson')
ECFR_ULV = ECFR('9.286', 'Upper Lake Valley')
ECFR_UMR = ECFR('9.216', 'Upper Mississippi River Valley')
ECFR_VRV = ECFR('9.280', 'Verde Valley')
ECFR_VPN = ECFR('9.279', 'Virginia Peninsula')
ECFR_VES = ECFR('9.135', 'Virginia’s Eastern Shore')
ECFR_WRH = ECFR('9.121', 'Warren Hills')
ECFR_WEK = ECFR('9.172', 'West Elks')
ECFR_WCH = ECFR('9.122', 'Western Connecticut Highlands')
ECFR_WBL = ECFR('9.275', 'White Bluffs')
ECFR_WHV = ECFR('9.124', 'Wild Horse Valley')
ECFR_WLX = ECFR('9.259', 'Willcox')
ECFR_WLC = ECFR('9.85', 'Willow Creek')
ECFR_WNH = ECFR('9.290', 'Winters Highlands')
ECFR_WLG = ECFR('9.224', 'Wisconsin Ledge')
ECFR_YKV = ECFR('9.174', 'Yadkin Valley')
ECFR_YKM = ECFR('9.80', 'York Mountain')
ECFR_YNV = ECFR('9.160', 'Yountville')
ECFR_YCV = ECFR('9.293', 'Yucaipa Valley')


US8 = {
    'us-tracy-hills': {
        'history': (
            'Tracy Hills sits on alluvial fans along the eastern base of the Diablo Range in San Joaquin and Stanislaus counties, California. Established on 8 December 2006 (27 CFR § 9.204), rain-shadowed, wind-swept slopes near the Altamont Pass sustain Cabernet Sauvignon, Zinfandel, Merlot and Chardonnay.',
            [(2006, 'Established as an American Viticultural Area (27 CFR § 9.204, effective 8 December 2006)')],
            [ECFR_TRH, TTB_LIST],
        ),
        'search': ['Tracy Hills', 'Tracy Hills AVA'],
    },
    'us-trinity-lakes': {
        'history': (
            'Trinity Lakes covers high mountain valleys surrounding Trinity and Lewiston lakes in Trinity County, northwestern California. Established on 29 April 2005 (27 CFR § 9.184), lake-moderated sites at roughly 2,000–3,000 feet support Pinot Noir, Syrah, Cabernet Sauvignon and Sauvignon Blanc.',
            [(2005, 'Established as an American Viticultural Area (27 CFR § 9.184, effective 29 April 2005)')],
            [ECFR_TRL, TTB_LIST],
        ),
        'search': ['Trinity Lakes', 'Trinity Lakes AVA'],
    },
    'us-tualatin-hills': {
        'history': (
            'Tualatin Hills occupies the northernmost rolling foothills of the Willamette Valley in Washington and Multnomah counties, Oregon, nested within Willamette Valley AVA. Established on 6 July 2020 (27 CFR § 9.268), deep windblown Laurelwood loess soils over basalt sustain Pinot Noir, Pinot Gris and Chardonnay.',
            [(2020, 'Established as an American Viticultural Area (27 CFR § 9.268, effective 6 July 2020)')],
            [ECFR_TUH, TTB_LIST],
        ),
        'search': ['Tualatin Hills', 'Tualatin Hills AVA', 'Tualatin Hills Willamette'],
    },
    'us-ulupalakua': {
        'history': (
            'Ulupalakua covers cool, high-elevation volcanic slopes on the southern flank of Haleakalā on Maui, Hawaii. Established on 2 August 2021 (27 CFR § 9.278), Hawaii’s first AVA sits at roughly 1,600–2,000 feet with trade-wind cooling for Syrah, Malbec, Grenache and Chenin Blanc.',
            [(2021, 'Established as an American Viticultural Area (27 CFR § 9.278, effective 2 August 2021)')],
            [ECFR_ULU, TTB_LIST],
        ),
        'search': ['Ulupalakua', 'Ulupalakua AVA', 'Ulupalakua Maui'],
    },
    'us-upper-cumberland': {
        'history': (
            'Upper Cumberland spans the Highland Rim and western Cumberland Plateau across eight counties in north-central Tennessee. Established on 15 May 2024 (27 CFR § 9.294), elevated limestone and sandstone ridges favour Muscadine, Chambourcin, Seyval Blanc, Vidal Blanc and Cabernet Franc.',
            [(2024, 'Established as an American Viticultural Area (27 CFR § 9.294, effective 15 May 2024)')],
            [ECFR_UCM, TTB_LIST],
        ),
        'search': ['Upper Cumberland', 'Upper Cumberland AVA', 'Upper Cumberland Tennessee'],
    },
    'us-upper-hiwassee-highlands': {
        'history': (
            'Upper Hiwassee Highlands straddles the Blue Ridge Mountains along the Hiwassee River basin in northern Georgia and southwestern North Carolina. Established on 18 August 2014 (27 CFR § 9.234), elevated mountain valleys and cool nights support Cabernet Franc, Merlot, Chambourcin and Chardonnay.',
            [(2014, 'Established as an American Viticultural Area (27 CFR § 9.234, effective 18 August 2014)')],
            [ECFR_UHH, TTB_LIST],
        ),
        'search': ['Upper Hiwassee Highlands', 'Upper Hiwassee Highlands AVA'],
    },
    'us-upper-hudson': {
        'history': (
            'Upper Hudson spans the upper Hudson and Mohawk river valleys across seven counties in eastern New York north of Albany. Established on 7 January 2019 (27 CFR § 9.264), short northern growing seasons and river-valley soils centre on cold-hardy Marquette, Frontenac, La Crescent and Riesling.',
            [(2019, 'Established as an American Viticultural Area (27 CFR § 9.264, effective 7 January 2019)')],
            [ECFR_UHD, TTB_LIST],
        ),
        'search': ['Upper Hudson', 'Upper Hudson AVA', 'Upper Hudson New York'],
    },
    'us-upper-lake-valley': {
        'history': (
            'Upper Lake Valley occupies the northernmost basin above Clear Lake in Lake County, California, nested within Clear Lake and North Coast AVAs. Established on 5 July 2022 (27 CFR § 9.286), mountain air drainage and deep alluvial soils favour Sauvignon Blanc, Cabernet Sauvignon and Zinfandel.',
            [(2022, 'Established as an American Viticultural Area (27 CFR § 9.286, effective 5 July 2022)')],
            [ECFR_ULV, TTB_LIST],
        ),
        'search': ['Upper Lake Valley', 'Upper Lake Valley AVA', 'Upper Lake Clear Lake'],
    },
    'us-upper-mississippi-river-valley': {
        'history': (
            'Upper Mississippi River Valley spans the Driftless Area and Mississippi River bluffs across southeastern Minnesota, southwestern Wisconsin, northeastern Iowa and northwestern Illinois, containing one nested sub-AVA. Established on 22 July 2009 (27 CFR § 9.216), cold-hardy Marquette, Frontenac, La Crescent and Brianna anchor plantings.',
            [(2009, 'Established as an American Viticultural Area (27 CFR § 9.216, effective 22 July 2009)')],
            [ECFR_UMR, TTB_LIST],
        ),
        'search': ['Upper Mississippi River Valley', 'Upper Mississippi River Valley AVA'],
    },
    'us-verde-valley': {
        'history': (
            'Verde Valley occupies a high-desert river basin at 3,000–5,000 feet south of the Mogollon Rim in Yavapai County, central Arizona. Established on 10 December 2021 (27 CFR § 9.280), intense high-desert sun and cool river-corridor nights favour Syrah, Malvasia Bianca, Sangiovese and Cabernet Sauvignon.',
            [(2021, 'Established as an American Viticultural Area (27 CFR § 9.280, effective 10 December 2021)')],
            [ECFR_VRV, TTB_LIST],
        ),
        'search': ['Verde Valley', 'Verde Valley AVA', 'Verde Valley Arizona'],
    },
    'us-virginia-peninsula': {
        'history': (
            'Virginia Peninsula covers the historic coastal peninsula between the James and York rivers in southeastern Virginia. Established on 24 September 2021 (27 CFR § 9.279), Chesapeake Bay moderation and sandy-loam coastal plain soils favour Chardonnay, Viognier, Petit Verdot and Cabernet Franc.',
            [(2021, 'Established as an American Viticultural Area (27 CFR § 9.279, effective 24 September 2021)')],
            [ECFR_VPN, TTB_LIST],
        ),
        'search': ['Virginia Peninsula', 'Virginia Peninsula AVA'],
    },
    'us-virginias-eastern-shore': {
        'history': (
            'Virginia’s Eastern Shore occupies the southern tip of the Delmarva Peninsula between Chesapeake Bay and the Atlantic Ocean in Accomack and Northampton counties, Virginia. Established in 1991, by a final rule published on 2 January 1991 (27 CFR § 9.135), maritime breezes and sandy coastal soils favour Chardonnay, Merlot, Cabernet Franc and Petit Verdot.',
            [(1991, 'Established as an American Viticultural Area (27 CFR § 9.135, final rule published 2 January 1991)')],
            [ECFR_VES, TTB_LIST],
        ),
        'search': ['Virginia’s Eastern Shore', "Virginia's Eastern Shore", 'Virginias Eastern Shore AVA'],
    },
    'us-warren-hills': {
        'history': (
            'Warren Hills spans limestone-underlain ridges and glacial valleys in Warren County, northwestern New Jersey. Established in 1988, by a final rule published on 8 August 1988 (27 CFR § 9.121), cooler inland elevations and well-drained calcareous soils favour Cabernet Franc, Chardonnay, Riesling and Chambourcin.',
            [(1988, 'Established as an American Viticultural Area (27 CFR § 9.121, final rule published 8 August 1988)')],
            [ECFR_WRH, TTB_LIST],
        ),
        'search': ['Warren Hills', 'Warren Hills AVA', 'Warren Hills New Jersey'],
    },
    'us-west-elks': {
        'history': (
            'West Elks sits in the North Fork of the Gunnison River valley at 5,400–6,400 feet in Delta County, western Colorado. Established on 7 May 2001 (27 CFR § 9.172), among the highest wine-growing areas in North America, crisp alpine nights favour Pinot Noir, Riesling, Gewürztraminer and Chardonnay.',
            [(2001, 'Established as an American Viticultural Area (27 CFR § 9.172, effective 7 May 2001)')],
            [ECFR_WEK, TTB_LIST],
        ),
        'search': ['West Elks', 'West Elks AVA', 'West Elks Colorado'],
    },
    'us-western-connecticut-highlands': {
        'history': (
            'Western Connecticut Highlands covers rolling glacial-till uplands across Litchfield, Fairfield, New Haven and Hartford counties in western Connecticut. Established on 10 March 1988 (27 CFR § 9.122), cooler inland hills favour Chardonnay, Seyval Blanc, Vidal Blanc, Cabernet Franc and Marquette.',
            [(1988, 'Established as an American Viticultural Area (27 CFR § 9.122, effective 10 March 1988)')],
            [ECFR_WCH, TTB_LIST],
        ),
        'search': ['Western Connecticut Highlands', 'Western Connecticut Highlands AVA'],
    },
    'us-white-bluffs': {
        'history': (
            'White Bluffs covers an elevated sedimentary plateau overlooking the Columbia River north of Pasco in Franklin County, Washington, nested within Columbia Valley AVA. Established on 19 July 2021 (27 CFR § 9.275), caliche-rich Ringold Formation soils and long frost-free seasons favour Cabernet Sauvignon, Merlot, Syrah and Riesling.',
            [(2021, 'Established as an American Viticultural Area (27 CFR § 9.275, effective 19 July 2021)')],
            [ECFR_WBL, TTB_LIST],
        ),
        'search': ['White Bluffs', 'White Bluffs AVA', 'White Bluffs Washington'],
    },
    'us-wild-horse-valley': {
        'history': (
            'Wild Horse Valley occupies a cool, high mountain basin east of the town of Napa straddling Napa and Solano counties, California, nested within Napa Valley and North Coast AVAs. Established on 30 December 1988 (27 CFR § 9.124), San Pablo Bay fog and 850–2,100-foot elevation favour Pinot Noir, Chardonnay and Syrah.',
            [(1988, 'Established as an American Viticultural Area (27 CFR § 9.124, effective 30 December 1988)')],
            [ECFR_WHV, TTB_LIST],
        ),
        'search': ['Wild Horse Valley', 'Wild Horse Valley AVA', 'Wild Horse Valley Napa'],
    },
    'us-willcox': {
        'history': (
            'Willcox occupies a high-altitude basin at roughly 4,100–4,500 feet around the Willcox Playa in Cochise and Graham counties, southeastern Arizona. Established on 12 October 2016 (27 CFR § 9.259), high desert sun and cool mountain nights favour Syrah, Grenache, Mourvèdre, Tempranillo and Malvasia Bianca.',
            [(2016, 'Established as an American Viticultural Area (27 CFR § 9.259, effective 12 October 2016)')],
            [ECFR_WLX, TTB_LIST],
        ),
        'search': ['Willcox', 'Willcox AVA', 'Willcox Arizona'],
    },
    'us-willow-creek': {
        'history': (
            'Willow Creek sits along the Trinity River valley straddling Humboldt and Trinity counties in far northwestern California. Established on 19 September 1983 (27 CFR § 9.85), warmer inland river benches above coastal fog favour Cabernet Sauvignon, Merlot, Syrah and Chardonnay.',
            [(1983, 'Established as an American Viticultural Area (27 CFR § 9.85, effective 19 September 1983)')],
            [ECFR_WLC, TTB_LIST],
        ),
        'search': ['Willow Creek', 'Willow Creek AVA', 'Willow Creek Humboldt'],
    },
    'us-winters-highlands': {
        'history': (
            'Winters Highlands occupies rolling foothill slopes at the eastern edge of the Vaca Mountains in Solano and Yolo counties, California. Established on 29 August 2023 (27 CFR § 9.290), warm daytime sun cooled by coastal breezes through Putah Creek canyon favour Petite Sirah, Cabernet Sauvignon, Tempranillo and Sauvignon Blanc.',
            [(2023, 'Established as an American Viticultural Area (27 CFR § 9.290, effective 29 August 2023)')],
            [ECFR_WNH, TTB_LIST],
        ),
        'search': ['Winters Highlands', 'Winters Highlands AVA'],
    },
    'us-wisconsin-ledge': {
        'history': (
            'Wisconsin Ledge follows the Niagara Escarpment limestone ridge along Lake Michigan and Green Bay across eleven counties in eastern Wisconsin. Established on 23 April 2012 (27 CFR § 9.224), lake-effect moderation and glacial-till slopes favour Marquette, Frontenac, La Crescent, Brianna and Riesling.',
            [(2012, 'Established as an American Viticultural Area (27 CFR § 9.224, effective 23 April 2012)')],
            [ECFR_WLG, TTB_LIST],
        ),
        'search': ['Wisconsin Ledge', 'Wisconsin Ledge AVA'],
    },
    'us-yadkin-valley': {
        'history': (
            'Yadkin Valley spans the Yadkin River watershed in the western Piedmont and Blue Ridge foothills across seven counties in North Carolina, containing one nested sub-AVA. Established on 9 December 2002 (27 CFR § 9.174), North Carolina’s first AVA produces Cabernet Franc, Merlot, Chardonnay, Viognier and Chambourcin.',
            [(2002, 'Established as an American Viticultural Area (27 CFR § 9.174, effective 9 December 2002)')],
            [ECFR_YKV, TTB_LIST],
        ),
        'search': ['Yadkin Valley', 'Yadkin Valley AVA', 'Yadkin Valley North Carolina'],
    },
    'us-york-mountain': {
        'history': (
            'York Mountain sits on cool, steep eastern slopes of the Santa Lucia Range between Paso Robles and the Pacific coast in San Luis Obispo County, California, nested within Central Coast AVA. Established on 23 September 1983 (27 CFR § 9.80), marine fog and higher rainfall shape Pinot Noir, Chardonnay, Syrah and Zinfandel.',
            [(1983, 'Established as an American Viticultural Area (27 CFR § 9.80, effective 23 September 1983)')],
            [ECFR_YKM, TTB_LIST],
        ),
        'search': ['York Mountain', 'York Mountain AVA', 'York Mountain Central Coast'],
    },
    'us-yountville': {
        'history': (
            'Yountville occupies the gravelly valley floor and alluvial fans around the town of Yountville in southern Napa Valley, Napa County, California, nested within Napa Valley and North Coast AVAs. Established on 18 May 1999 (27 CFR § 9.160), cool San Pablo Bay fog tempers warm days for structured Cabernet Sauvignon, Merlot and Sauvignon Blanc.',
            [(1999, 'Established as an American Viticultural Area (27 CFR § 9.160, effective 18 May 1999)')],
            [ECFR_YNV, TTB_LIST],
        ),
        'search': ['Yountville', 'Yountville AVA', 'Yountville Napa'],
    },
    'us-yucaipa-valley': {
        'history': (
            'Yucaipa Valley occupies elevated foothill benches at 2,000–4,600 feet at the base of the San Bernardino Mountains in San Bernardino County, Southern California. Established on 28 May 2024 (27 CFR § 9.293), cool mountain-air nights and granitic soils favour Cabernet Sauvignon, Syrah, Zinfandel and Petite Sirah.',
            [(2024, 'Established as an American Viticultural Area (27 CFR § 9.293, effective 28 May 2024)')],
            [ECFR_YCV, TTB_LIST],
        ),
        'search': ['Yucaipa Valley', 'Yucaipa Valley AVA'],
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
    for rid, x in US8.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in US8.items():
        apply(rid, x)
    search_names()
    print(len(US8), 'regions')
