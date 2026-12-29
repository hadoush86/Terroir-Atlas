"""Tier 6, sixth list, group 34 (27 Dec 2026): nine North American AVAs (554 curated total).

United States (9): West Sonoma Coast (CA), Coombsville (CA), Happy Canyon of Santa Barbara (CA),
Arroyo Grande Valley (CA), Van Duzer Corridor (OR), Snake River Valley (ID/OR),
Texas High Plains (TX), Seneca Lake (NY), Leelanau Peninsula (MI).

Run after t6_med6.py, before build_curated.py. Safe to run again: every value is set, not appended.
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

ECFR_WSC = ECFR('9.283', 'West Sonoma Coast')
ECFR_CMB = ECFR('9.223', 'Coombsville')
ECFR_HCS = ECFR('9.217', 'Happy Canyon of Santa Barbara')
ECFR_AGV = ECFR('9.129', 'Arroyo Grande Valley')
ECFR_VDC = ECFR('9.265', 'Van Duzer Corridor')
ECFR_SRV = ECFR('9.208', 'Snake River Valley')
ECFR_THP = ECFR('9.144', 'Texas High Plains')
ECFR_SEN = ECFR('9.128', 'Seneca Lake')
ECFR_LEE = ECFR('9.40', 'Leelanau Peninsula')

NA6 = {
    'us-west-sonoma-coast': {
        'year': None,
        'history': (
            'West Sonoma Coast spans 141,846 acres of steep coastal ridges directly facing the Pacific Ocean in western Sonoma County, California, nested within Sonoma Coast and North Coast AVAs and encompassing Fort Ross-Seaview. Established on 23 May 2022 (27 CFR § 9.283), its marine fog, cool coastal winds and fractured sandstone-shale soils define cool-climate Pinot Noir, Chardonnay and Syrah.',
            [(2022, 'Established as an American Viticultural Area (27 CFR § 9.283, effective 23 May 2022)')],
            [ECFR_WSC, TTB_LIST],
        ),
        'search': ['West Sonoma Coast', 'West Sonoma Coast AVA', 'True Sonoma Coast'],
    },
    'us-coombsville': {
        'year': None,
        'history': (
            'Coombsville occupies a horseshoe-shaped volcanic caldera east of the town of Napa at the cool southern end of Napa Valley, where San Pablo Bay breezes moderate afternoon heat over deep volcanic ash and alluvial gravel soils. Established under 27 CFR § 9.223 within Napa Valley and North Coast AVAs, it is noted for structured, fresh-acid Cabernet Sauvignon and Merlot.',
            [(2012, 'Codified as Coombsville American Viticultural Area under 27 CFR § 9.223 (TTB T.D. TTB-100)')],
            [ECFR_CMB, TTB_LIST],
        ),
        'search': ['Coombsville', 'Coombsville AVA', 'Coombsville Napa'],
    },
    'us-happy-canyon-of-santa-barbara': {
        'year': None,
        'history': (
            'Happy Canyon of Santa Barbara lies at the warm eastern end of the Santa Ynez Valley in Santa Barbara County, California, sheltered from coastal marine fog by inland hills over clay-loam and magnesium-rich serpentine soils. Established on 9 November 2009 (27 CFR § 9.217), its warmer growing degree days distinguish it as Santa Barbara’s benchmark sub-AVA for Bordeaux varieties.',
            [(2009, 'Established as an American Viticultural Area (27 CFR § 9.217, effective 9 November 2009)')],
            [ECFR_HCS, TTB_LIST],
        ),
        'search': ['Happy Canyon of Santa Barbara', 'Happy Canyon AVA', 'Happy Canyon Santa Barbara'],
    },
    'us-arroyo-grande-valley': {
        'year': None,
        'history': (
            'Arroyo Grande Valley runs roughly sixteen miles inland from the Pacific Ocean in southern San Luis Obispo County, California, nested within the Central Coast AVA just south of Edna Valley. Established on 5 February 1990 (27 CFR § 9.129), its marine-cooled western floor ripens Pinot Noir and Chardonnay while warmer inland slopes support Syrah and Zinfandel.',
            [(1990, 'Established as an American Viticultural Area (27 CFR § 9.129, effective 5 February 1990)')],
            [ECFR_AGV, TTB_LIST],
        ),
        'search': ['Arroyo Grande Valley', 'Arroyo Grande Valley AVA', 'Arroyo Grande'],
    },
    'us-van-duzer-corridor': {
        'year': None,
        'history': (
            'Van Duzer Corridor covers approximately 59,871 acres of low rolling hills in Polk and Yamhill counties at the eastern mouth of Oregon’s Coast Range wind gap within the Willamette Valley AVA. Established on 14 December 2018 (27 CFR § 9.265), persistent afternoon Pacific winds thicken grape skins over uplifted marine sedimentary siltstone soils.',
            [(2018, 'Established as an American Viticultural Area (27 CFR § 9.265, effective 14 December 2018)')],
            [ECFR_VDC, TTB_LIST],
        ),
        'search': ['Van Duzer Corridor', 'Van Duzer Corridor AVA', 'Van Duzer Willamette'],
    },
    'us-snake-river-valley': {
        'year': None,
        'history': (
            'Snake River Valley spans southwestern Idaho and eastern Oregon along the Snake River plain—ancient lakebed sediments of Lake Idaho capped by wind-blown loess and volcanic basalt at 2,200–3,000 feet elevation. Established on 9 April 2007 (27 CFR § 9.208), its high-desert sunshine and sharp diurnal temperature swings ripen Riesling, Chardonnay, Syrah and Cabernet Sauvignon.',
            [(2007, 'Established as an American Viticultural Area (27 CFR § 9.208, effective 9 April 2007)')],
            [ECFR_SRV, TTB_LIST],
        ),
        'search': ['Snake River Valley', 'Snake River Valley AVA', 'Idaho Snake River Valley'],
    },
    'us-texas-high-plains': {
        'year': None,
        'history': (
            'Texas High Plains covers a vast semi-arid plateau across the Llano Estacado of north-western Texas around Lubbock at 3,000–4,000 feet elevation, supplying the majority of Texas’s commercial winegrape acreage. Established on 2 March 1993 (27 CFR § 9.144), its sandy-loam soils over caliche and cool high-elevation nights suit Tempranillo, Sangiovese, Mourvèdre and Viognier.',
            [(1993, 'Established as an American Viticultural Area (27 CFR § 9.144, effective 2 March 1993)')],
            [ECFR_THP, TTB_LIST],
        ),
        'search': ['Texas High Plains', 'Texas High Plains AVA', 'High Plains Texas'],
    },
    'us-seneca-lake': {
        'year': None,
        'history': (
            'Seneca Lake encircles the deepest and largest of New York’s glacial Finger Lakes, whose immense thermal mass moderates winter freezes and extends the autumn growing season on shale-rich glacial till slopes. Established on 2 September 2003 (27 CFR § 9.128) within the Finger Lakes AVA, it anchors dry and off-dry Riesling, Cabernet Franc and Chardonnay.',
            [(2003, 'Established as an American Viticultural Area (27 CFR § 9.128, effective 2 September 2003)')],
            [ECFR_SEN, TTB_LIST],
        ),
        'search': ['Seneca Lake', 'Seneca Lake AVA', 'Seneca Lake Finger Lakes'],
    },
    'us-leelanau-peninsula': {
        'year': None,
        'history': (
            'Leelanau Peninsula juts northward into Lake Michigan along the 45th parallel in north-western Michigan, where deep lake waters create a moderating lake-effect microclimate and protective winter snow cover over sandy glacial moraine hills. Established on 29 April 1982 (27 CFR § 9.40), it produces crisp Riesling, Pinot Grigio, Pinot Blanc, Cabernet Franc and sparkling wines.',
            [(1982, 'Established as an American Viticultural Area (27 CFR § 9.40, effective 29 April 1982)')],
            [ECFR_LEE, TTB_LIST],
        ),
        'search': ['Leelanau Peninsula', 'Leelanau Peninsula AVA', 'Leelanau Michigan'],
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
    for rid, x in NA6.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in NA6.items():
        apply(rid, x)
    search_names()
    print(len(NA6), 'regions')
