"""Tier 5, fifth list, group 27 (27 Dec 2026): nine North American AVA / VQA appellations (491 curated total).

United States (8): Diamond Mountain District (CA), Chalk Hill (CA), Chalone (CA),
Ballard Canyon (CA), Chehalem Mountains (OR), Ancient Lakes of Columbia Valley (WA),
North Fork of Long Island (NY), California Shenandoah Valley (CA).
Canada (1): Pelee Island (Ontario).

Run after t5_med5.py, before build_curated.py. Safe to run again: every value is set, not appended.
All TTB / eCFR, Ontario Laws (O. Reg. 406/00 & 403/12) and UK GI register records cited here were read on 27 December 2026.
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

ECFR_DMD = ECFR('9.166', 'Diamond Mountain District')
ECFR_CHK = ECFR('9.52', 'Chalk Hill')
ECFR_CHL = ECFR('9.24', 'Chalone')
ECFR_BAL = ECFR('9.230', 'Ballard Canyon')
ECFR_CHE = ECFR('9.205', 'Chehalem Mountains')
ECFR_ANC = ECFR('9.227', 'Ancient Lakes of Columbia Valley')
ECFR_NFI = ECFR('9.113', 'North Fork of Long Island')
ECFR_SHN = ECFR('9.37', 'California Shenandoah Valley')

ON_406 = S(
    'https://www.ontario.ca/laws/regulation/r00406',
    'O. Reg. 406/00: Rules of Vintners Quality Alliance Ontario (VQA Act, 1999)',
    'Government of Ontario (e-Laws), Canada'
)
ON_403 = S(
    'https://www.ontario.ca/laws/regulation/r12403',
    'O. Reg. 403/12: Amending O. Reg. 406/00 (Lake Erie North Shore & Town of Pelee Island)',
    'Government of Ontario (e-Laws), Canada'
)

NA5 = {
    'us-diamond-mountain-district': {
        'year': None,
        'history': (
            'Diamond Mountain District occupies the steep north-eastern slopes of the Mayacamas Mountains at the northern end of Napa Valley south of Calistoga, named for glistening volcanic quartz crystals in its weathered rhyolitic tuff soils. Established as an AVA on 31 July 2001 (27 CFR § 9.166), its hillside vineyards rise from 400 to 2,200 feet above valley-floor fog.',
            [(2001, 'Established as an American Viticultural Area (27 CFR § 9.166, effective 31 July 2001)')],
            [ECFR_DMD, TTB_LIST],
        ),
        'search': ['Diamond Mountain District', 'Diamond Mountain', 'Diamond Mountain Napa'],
    },
    'us-chalk-hill': {
        'year': None,
        'history': (
            'Chalk Hill sits in the warmer north-eastern corner of Sonoma County’s Russian River Valley, named for its pale white volcanic-ash soils rather than true limestone chalk. Established as an AVA on 21 November 1983 (27 CFR § 9.52), its rolling hillsides sit slightly above the heaviest coastal fog, ripening structured Chardonnay, Sauvignon Blanc and Bordeaux red varieties.',
            [(1983, 'Established as an American Viticultural Area (27 CFR § 9.52, effective 21 November 1983)')],
            [ECFR_CHK, TTB_LIST],
        ),
        'search': ['Chalk Hill', 'Chalk Hill AVA', 'Chalk Hill Sonoma'],
    },
    'us-chalone': {
        'year': None,
        'history': (
            'Chalone is a high-elevation bench (around 1,500–2,000 feet) on the western slopes of the Gabilan Mountains beside Pinnacles National Park in Monterey and San Benito counties, where decomposed granite and rare marine limestone deposits yield low-cropping vines. One of California’s earliest AVAs, established on 14 July 1982 (27 CFR § 9.24).',
            [(1982, 'Established as an American Viticultural Area (27 CFR § 9.24, effective 14 July 1982)')],
            [ECFR_CHL, TTB_LIST],
        ),
        'search': ['Chalone', 'Chalone AVA', 'Chalone Monterey'],
    },
    'us-ballard-canyon': {
        'year': None,
        'history': (
            'Ballard Canyon is a compact north–south canyon nestled in the centre of Santa Barbara County’s Santa Ynez Valley between Buellton and Los Olivos, where afternoon ocean breezes temper warm inland sunshine over sandy clay loam and limestone-rich soils. Established on 1 November 2013 (27 CFR § 9.230), it is centred primarily on Syrah and Rhône varieties.',
            [(2013, 'Established as an American Viticultural Area (27 CFR § 9.230, effective 1 November 2013)')],
            [ECFR_BAL, TTB_LIST],
        ),
        'search': ['Ballard Canyon', 'Ballard Canyon AVA', 'Ballard Canyon Santa Barbara'],
    },
    'us-chehalem-mountains': {
        'year': None,
        'history': (
            'Chehalem Mountains forms the highest and northernmost ridge within Oregon’s Willamette Valley, stretching twenty miles northwest to southeast across Washington and Yamhill counties and encompassing all three major valley soil types—volcanic basalt (Jory), marine sedimentary (Willakenzie) and wind-blown loess (Laurelwood). Established as an AVA on 24 November 2006 (27 CFR § 9.205).',
            [(2006, 'Established as an American Viticultural Area (27 CFR § 9.205, effective 24 November 2006)')],
            [ECFR_CHE, TTB_LIST],
        ),
        'search': ['Chehalem Mountains', 'Chehalem Mountains AVA', 'Chehalem Willamette'],
    },
    'us-ancient-lakes-of-columbia-valley': {
        'year': None,
        'history': (
            'Ancient Lakes of Columbia Valley lies on the cooler northern rim of Washington’s Columbia Valley along the Columbia River in Douglas, Grant and Kittitas counties, shaped by Ice Age Missoula Floods that carved pothole lakes and deposited caliche-rich sandy soils over fractured basalt. Established on 19 November 2012 (27 CFR § 9.227), it is planted heavily to crisp white grapes.',
            [(2012, 'Established as an American Viticultural Area (27 CFR § 9.227, effective 19 November 2012)')],
            [ECFR_ANC, TTB_LIST],
        ),
        'search': ['Ancient Lakes of Columbia Valley', 'Ancient Lakes', 'Ancient Lakes AVA'],
    },
    'us-north-fork-of-long-island': {
        'year': None,
        'history': (
            'North Fork of Long Island occupies the narrow maritime peninsula in Suffolk County, New York, bordered by Long Island Sound to the north and Peconic Bay to the south, whose moderating waters extend the autumn ripening season over glacial outwash sandy-loam soils. Established as an AVA on 10 October 1986 (27 CFR § 9.113).',
            [(1986, 'Established as an American Viticultural Area (27 CFR § 9.113, effective 10 October 1986)')],
            [ECFR_NFI, TTB_LIST],
        ),
        'search': ['North Fork of Long Island', 'North Fork', 'North Fork NY'],
    },
    'us-california-shenandoah-valley': {
        'year': None,
        'history': (
            'California Shenandoah Valley sits in the Sierra Foothills of Amador and El Dorado counties at 1,200–2,000 feet elevation, where decomposed granitic Sierra soils and warm dry days followed by cool mountain nights support century-old head-trained Zinfandel alongside Barbera and Rhône grapes. Established on 27 January 1983 (27 CFR § 9.37), bearing "California" to distinguish it from Virginia’s Shenandoah Valley AVA.',
            [(1983, 'Established as an American Viticultural Area (27 CFR § 9.37, effective 27 January 1983)')],
            [ECFR_SHN, TTB_LIST],
        ),
        'search': ['California Shenandoah Valley', 'Shenandoah Valley California', 'Amador Shenandoah'],
    },
    'ca-pelee-island': {
        'year': (2000, 'Codified as a VQA Ontario Viticultural Area in O. Reg. 406/00 (filed 30 June 2000); folded into Lake Erie North Shore under O. Reg. 403/12 (effective 1 January 2013)', ON_406),
        'history': (
            'Pelee Island lies in western Lake Erie at 41.7° N—Canada’s southernmost inhabited point—where shallow lake waters create Ontario’s longest frost-free growing season over limestone bedrock and clay-loam soils. Commercial winemaking began here in the 1860s; codified under Ontario’s VQA Regulation 406/00 in 2000 and incorporated into Lake Erie North Shore under O. Reg. 403/12 (2013).',
            [(2000, 'Codified as a VQA Ontario Viticultural Area under O. Reg. 406/00 (filed 30 June 2000)'),
             (2013, 'Incorporated into Lake Erie North Shore VQA Viticultural Area under O. Reg. 403/12 (1 January 2013)'),
             (2021, 'Protected on the UK Geographical Indications register (1 April 2021)')],
            [ON_406, ON_403],
        ),
        'search': ['Pelee Island', 'Pelee Island VQA', 'Pelee Island Ontario'],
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
    for rid, x in NA5.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in NA5.items():
        apply(rid, x)
    search_names()
    print(len(NA5), 'regions')
