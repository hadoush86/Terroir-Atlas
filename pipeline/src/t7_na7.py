"""Tier 7, seventh list, group 40 (27 Dec 2026): eighteen North American AVAs (653 curated total).

United States (18): Oak Knoll District of Napa Valley (CA), Chiles Valley (CA), Rockpile (CA),
Bennett Valley (CA), Moon Mountain District Sonoma County (CA), Yorkville Highlands (CA),
Livermore Valley (CA), Carmel Valley (CA), Los Olivos District (CA), Temecula Valley (CA),
Rogue Valley (OR), Umpqua Valley (OR), Laurelwood District (OR), Lake Chelan (WA),
Grand Valley (CO), Sonoita (AZ), Cayuga Lake (NY), Old Mission Peninsula (MI).

Run after t7_cee_med_asia7.py, before build_curated.py. Safe to run again: every value is set, not appended.
All TTB / eCFR 27 CFR Part 9 records cited here were read on 27 December 2026.
"""
import us_origin
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

S = lambda url, title, pub, tier='official': {'url': url, 'title': title, 'publisher': pub, 'accessed': '2026-12-27', 'tier': tier}

ECFR = lambda sec, name: S(
    f'https://www.ecfr.gov/current/title-27/chapter-I/subchapter-A/part-9/subpart-C/section-{sec}',
    f'27 CFR § {sec} {name}',
    'Alcohol and Tobacco Tax and Trade Bureau (TTB), Electronic Code of Federal Regulations'
)
TTB_LIST = S(
    'https://www.ttb.gov/regulated-commodities/beverage-alcohol/wine/established-avas',
    'Established American Viticultural Areas',
    'Alcohol and Tobacco Tax and Trade Bureau (TTB), US Department of the Treasury'
)
ECFR_425 = S(
    'https://www.ecfr.gov/current/title-27/chapter-I/subchapter-A/part-4/subpart-C/section-4.25',
    '27 CFR § 4.25 Appellations of origin (85% AVA rule)',
    'Alcohol and Tobacco Tax and Trade Bureau (TTB), Electronic Code of Federal Regulations'
)

ECFR_OKD = ECFR('9.161', 'Oak Knoll District of Napa Valley')
ECFR_CHV = ECFR('9.154', 'Chiles Valley')
ECFR_RKP = ECFR('9.173', 'Rockpile')
ECFR_BNV = ECFR('9.142', 'Bennett Valley')
ECFR_MMD = ECFR('9.231', 'Moon Mountain District Sonoma County')
ECFR_YVH = ECFR('9.159', 'Yorkville Highlands')
ECFR_LMV = ECFR('9.46', 'Livermore Valley')
ECFR_CMV = ECFR('9.58', 'Carmel Valley')
ECFR_LOD = ECFR('9.253', 'Los Olivos District')
ECFR_TMV = ECFR('9.50', 'Temecula Valley')
ECFR_RGV = ECFR('9.132', 'Rogue Valley')
ECFR_UMV = ECFR('9.89', 'Umpqua Valley')
ECFR_LWD = ECFR('9.269', 'Laurelwood District')
ECFR_LCH = ECFR('9.215', 'Lake Chelan')
ECFR_GRV = ECFR('9.137', 'Grand Valley')
ECFR_SON = ECFR('9.97', 'Sonoita')
ECFR_CYL = ECFR('9.127', 'Cayuga Lake')
ECFR_OMP = ECFR('9.114', 'Old Mission Peninsula')

NA7 = {
    'us-oak-knoll-district-of-napa-valley': {
        'year': None,
        'history': (
            'Oak Knoll District of Napa Valley occupies the wide alluvial fan at the cool southern end of the Napa Valley floor just north of the city of Napa, California, nested within Napa Valley and North Coast AVAs. Established on 26 April 2004 (27 CFR § 9.161), San Pablo Bay marine breezes moderate summer highs for Chardonnay, Merlot and Cabernet Sauvignon.',
            [(2004, 'Established as an American Viticultural Area (27 CFR § 9.161, effective 26 April 2004)')],
            [ECFR_OKD, TTB_LIST],
        ),
        'search': ['Oak Knoll District of Napa Valley', 'Oak Knoll District AVA', 'Oak Knoll Napa'],
    },
    'us-chiles-valley': {
        'year': None,
        'history': (
            'Chiles Valley sits in a narrow eastern valley of the Vaca Mountains northeast of Rutherford and St. Helena within Napa Valley, California. Established on 19 April 1999 (27 CFR § 9.154), its higher elevation and cool eastern drainages lengthen the ripening season for Zinfandel, Cabernet Sauvignon and Sauvignon Blanc.',
            [(1999, 'Established as an American Viticultural Area (27 CFR § 9.154, effective 19 April 1999)')],
            [ECFR_CHV, TTB_LIST],
        ),
        'search': ['Chiles Valley', 'Chiles Valley AVA', 'Chiles Valley District'],
    },
    'us-rockpile': {
        'year': None,
        'history': (
            'Rockpile covers steep hillside terrain above Lake Sonoma in northwestern Sonoma County, California, nested within Dry Creek Valley and North Coast AVAs. Established on 29 April 2002 (27 CFR § 9.173), vineyards sit above the marine fog layer on shallow, rocky soils favouring concentrated Zinfandel, Petite Sirah and Cabernet Sauvignon.',
            [(2002, 'Established as an American Viticultural Area (27 CFR § 9.173, effective 29 April 2002)')],
            [ECFR_RKP, TTB_LIST],
        ),
        'search': ['Rockpile', 'Rockpile AVA', 'Rockpile Sonoma'],
    },
    'us-bennett-valley': {
        'year': None,
        'history': (
            'Bennett Valley lies in a sheltered basin southeast of Santa Rosa in Sonoma County, California, ringed by Sonoma, Taylor and Bennett mountains. Established on 29 December 2003 (27 CFR § 9.142), coastal fog entering through gaps from the Pacific Ocean cools volcanic and alluvial soils planted to Merlot, Syrah and Chardonnay.',
            [(2003, 'Established as an American Viticultural Area (27 CFR § 9.142, effective 29 December 2003)')],
            [ECFR_BNV, TTB_LIST],
        ),
        'search': ['Bennett Valley', 'Bennett Valley AVA', 'Bennett Valley Sonoma'],
    },
    'us-moon-mountain-district-sonoma-county': {
        'year': None,
        'history': (
            'Moon Mountain District Sonoma County rises along the western slopes of the Mayacamas Mountains east of Sonoma Valley, California, up to roughly 2,200 feet above the valley floor. Established on 1 November 2013 (27 CFR § 9.231), rocky volcanic soils and elevated afternoon sun produce structured Cabernet Sauvignon, Zinfandel and Syrah.',
            [(2013, 'Established as an American Viticultural Area (27 CFR § 9.231, effective 1 November 2013)')],
            [ECFR_MMD, TTB_LIST],
        ),
        'search': ['Moon Mountain District Sonoma County', 'Moon Mountain District AVA', 'Moon Mountain Sonoma'],
    },
    'us-yorkville-highlands': {
        'year': None,
        'history': (
            'Yorkville Highlands spans high-elevation benches and hillsides along Highway 128 in southern Mendocino County, California, between Anderson Valley and Alexander Valley. Established on 8 June 1998 (27 CFR § 9.159), wide diurnal swings over rocky gravelly loam support Cabernet Sauvignon, Syrah, Zinfandel and Pinot Noir.',
            [(1998, 'Established as an American Viticultural Area (27 CFR § 9.159, effective 8 June 1998)')],
            [ECFR_YVH, TTB_LIST],
        ),
        'search': ['Yorkville Highlands', 'Yorkville Highlands AVA', 'Yorkville Mendocino'],
    },
    'us-livermore-valley': {
        'year': None,
        'history': (
            'Livermore Valley lies east of San Francisco Bay in Alameda County, California, oriented east–west to funnel coastal breezes and fog across gravelly alluvial soils. Established on 1 October 1982 (27 CFR § 9.46), it is one of California’s earliest federally recognised AVAs, growing Cabernet Sauvignon, Chardonnay, Sauvignon Blanc and Petite Sirah.',
            [(1982, 'Established as an American Viticultural Area (27 CFR § 9.46, effective 1 October 1982)')],
            [ECFR_LMV, TTB_LIST],
        ),
        'search': ['Livermore Valley', 'Livermore Valley AVA', 'Livermore California'],
    },
    'us-carmel-valley': {
        'year': None,
        'history': (
            'Carmel Valley occupies the elevated mountain valley inland of Carmel-by-the-Sea in Monterey County, California, nestled within the Central Coast AVA. Established on 13 January 1983 (27 CFR § 9.58), hillsides rising above the coastal fog layer ripen Bordeaux varieties including Cabernet Sauvignon and Merlot alongside Syrah.',
            [(1983, 'Established as an American Viticultural Area (27 CFR § 9.58, effective 13 January 1983)')],
            [ECFR_CMV, TTB_LIST],
        ),
        'search': ['Carmel Valley', 'Carmel Valley AVA', 'Carmel Valley Monterey'],
    },
    'us-los-olivos-district': {
        'year': None,
        'history': (
            'Los Olivos District sits across the flat alluvial terrace in the central Santa Ynez Valley of Santa Barbara County, California, bounded between Ballard Canyon and Happy Canyon of Santa Barbara. Established on 22 February 2016 (27 CFR § 9.253), its warm-to-moderate transverse valley climate favours Rhône and Bordeaux varieties.',
            [(2016, 'Established as an American Viticultural Area (27 CFR § 9.253, effective 22 February 2016)')],
            [ECFR_LOD, TTB_LIST],
        ),
        'search': ['Los Olivos District', 'Los Olivos District AVA', 'Los Olivos Santa Barbara'],
    },
    'us-temecula-valley': {
        'year': None,
        'history': (
            'Temecula Valley lies inland in southwestern Riverside County, Southern California, nested within the South Coast AVA and cooled by marine air drawn through the Rainbow Gap. Established on 23 November 1984 (27 CFR § 9.50), decomposed granite soils support Mediterranean, Rhône, Italian and Bordeaux varieties.',
            [(1984, 'Established as an American Viticultural Area (27 CFR § 9.50, effective 23 November 1984)')],
            [ECFR_TMV, TTB_LIST],
        ),
        'search': ['Temecula Valley', 'Temecula Valley AVA', 'Temecula California'],
    },
    'us-rogue-valley': {
        'year': None,
        'history': (
            'Rogue Valley is the southernmost AVA in Oregon, spanning Jackson and Josephine counties within Southern Oregon AVA along the Rogue River and its tributaries. Established on 22 February 1991 (27 CFR § 9.132), varied microclimates from warm eastern valleys to cooler western slopes grow Syrah, Merlot, Cabernet Sauvignon, Pinot Noir and Viognier.',
            [(1991, 'Established as an American Viticultural Area (27 CFR § 9.132, effective 22 February 1991)')],
            [ECFR_RGV, TTB_LIST],
        ),
        'search': ['Rogue Valley', 'Rogue Valley AVA', 'Rogue Valley Oregon'],
    },
    'us-umpqua-valley': {
        'year': None,
        'history': (
            'Umpqua Valley spans the rolling river basins of Douglas County in Southern Oregon, linking the cool Willamette Valley corridor to warmer inland southern valleys. Established on 16 March 1984 (27 CFR § 9.89), its transitional climate and diverse soils support Pinot Noir, Pinot Gris, Tempranillo, Syrah and Riesling.',
            [(1984, 'Established as an American Viticultural Area (27 CFR § 9.89, effective 16 March 1984)')],
            [ECFR_UMV, TTB_LIST],
        ),
        'search': ['Umpqua Valley', 'Umpqua Valley AVA', 'Umpqua Valley Oregon'],
    },
    'us-laurelwood-district': {
        'year': None,
        'history': (
            'Laurelwood District occupies the northeastern slopes of the Chehalem Mountains in Washington and Yamhill counties, Oregon, nested within Chehalem Mountains and Willamette Valley AVAs. Established on 6 July 2020 (27 CFR § 9.269), it is defined by windblown basalt-derived Laurelwood loess soils suited to Pinot Noir and Chardonnay.',
            [(2020, 'Established as an American Viticultural Area (27 CFR § 9.269, effective 6 July 2020)')],
            [ECFR_LWD, TTB_LIST],
        ),
        'search': ['Laurelwood District', 'Laurelwood District AVA', 'Laurelwood Oregon'],
    },
    'us-lake-chelan': {
        'year': None,
        'history': (
            'Lake Chelan surrounds the southern end of the deep, glacially carved Lake Chelan in north-central Washington State, nested within the Columbia Valley AVA. Established on 29 May 2009 (27 CFR § 9.215), lake-effect temperature moderation and glacial-till soils ripen Syrah, Pinot Noir, Merlot, Riesling and Gewürztraminer.',
            [(2009, 'Established as an American Viticultural Area (27 CFR § 9.215, effective 29 May 2009)')],
            [ECFR_LCH, TTB_LIST],
        ),
        'search': ['Lake Chelan', 'Lake Chelan AVA', 'Lake Chelan Washington'],
    },
    'us-grand-valley': {
        'year': None,
        'history': (
            'Grand Valley lies along the Colorado River corridor around Palisade and Grand Junction in Mesa County, western Colorado, at elevations exceeding 4,500 feet. Established on 26 December 1991 (27 CFR § 9.137), warm sunny days, cool mountain air drainage and alluvial soils support Cabernet Franc, Merlot, Syrah, Riesling and Viognier.',
            [(1991, 'Established as an American Viticultural Area (27 CFR § 9.137, effective 26 December 1991)')],
            [ECFR_GRV, TTB_LIST],
        ),
        'search': ['Grand Valley', 'Grand Valley AVA', 'Grand Valley Colorado'],
    },
    'us-sonoita': {
        'year': None,
        'history': (
            'Sonoita occupies high-desert rolling grasslands in Santa Cruz and Pima counties, southern Arizona, at elevations around 4,500 to 5,200 feet. Established on 26 November 1984 (27 CFR § 9.97), it was Arizona’s first AVA, growing Tempranillo, Syrah, Graciano, Cabernet Sauvignon and Sauvignon Blanc on sandy-loam and limestone soils.',
            [(1984, 'Established as an American Viticultural Area (27 CFR § 9.97, effective 26 November 1984)')],
            [ECFR_SON, TTB_LIST],
        ),
        'search': ['Sonoita', 'Sonoita AVA', 'Sonoita Arizona'],
    },
    'us-cayuga-lake': {
        'year': None,
        'history': (
            'Cayuga Lake surrounds the deep glacial Cayuga Lake in the Finger Lakes region of central New York State, nested within the Finger Lakes AVA. Established on 25 April 1988 (27 CFR § 9.127), steep lake-facing slopes benefit from thermal lake moderation for Riesling, Chardonnay, Cabernet Franc and Pinot Noir.',
            [(1988, 'Established as an American Viticultural Area (27 CFR § 9.127, effective 25 April 1988)')],
            [ECFR_CYL, TTB_LIST],
        ),
        'search': ['Cayuga Lake', 'Cayuga Lake AVA', 'Cayuga Lake Finger Lakes'],
    },
    'us-old-mission-peninsula': {
        'year': None,
        'history': (
            'Old Mission Peninsula extends eighteen miles north into Grand Traverse Bay on Lake Michigan in northwestern Michigan. Established on 21 May 1987 (27 CFR § 9.114), surrounding deep bay waters moderate winter freezes and extend the autumn harvest for Riesling, Pinot Grigio, Chardonnay, Pinot Noir and Cabernet Franc.',
            [(1987, 'Established as an American Viticultural Area (27 CFR § 9.114, effective 21 May 1987)')],
            [ECFR_OMP, TTB_LIST],
        ),
        'search': ['Old Mission Peninsula', 'Old Mission Peninsula AVA', 'Old Mission Michigan'],
    },
}


def apply(rid, x):
    p = f'data/regions/{rid}.json'
    d = load(p)
    text, dates, src = x['history']
    d['history'] = {'text': text, 'key_dates': [{'year': a, 'event': b} for a, b in dates], 'sources': src}
    us_origin.history(rid, d)
    if x['year'] is not None:
        y, note, s = x['year']
        d['classification']['year_created'] = {'value': y, 'unit': 'year', 'sources': [s], 'note': note}
        if isinstance(d.get('gaps'), dict) and isinstance(d['gaps'].get('items'), list):
            d['gaps']['items'] = [g for g in d['gaps']['items'] if g.get('what') != 'Year the name was first recognised']
    d['completeness']['missing'] = [m for m in d['completeness']['missing'] if m in ('boundary', 'hierarchy')] + ['sommelier layer', 'soil units from an official soil map']
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')


def search_names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, x in NA7.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in NA7.items():
        apply(rid, x)
    search_names()
    print(len(NA7), 'regions')
