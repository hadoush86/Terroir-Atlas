"""Tier 13, thirteenth list (United States 200 AVAs), group 97 (28 Dec 2026): US I — 25 AVAs (1,923 curated total).

United States (25): Adelaida District (CA), Alexandria Lakes (MN), Alisos Canyon (CA),
Alta Mesa (CA), Altus (AR), Antelope Valley of the California High Desert (CA),
Appalachian High Country (NC/TN/VA), Applegate Valley (OR), Arkansas Mountain (AR),
Arroyo Seco (CA), Atlas Peak (CA), Augusta (MO), Bell Mountain (TX),
Ben Lomond Mountain (CA), Benmore Valley (CA), Beverly Washington (WA),
Big Valley District-Lake County (CA), Borden Ranch (CA), Candy Mountain (WA),
Capay Valley (CA), Cape May Peninsula (NJ), Catoctin (MD), Central Coast (CA),
Central Delaware Valley (NJ/PA), Champlain Valley of New York (NY).

Run after t12_eu16_g96.py, before build_curated.py. Safe to run again: every value is set, not appended.
All TTB / eCFR 27 CFR Part 9 records cited here were read on 28 December 2026.
"""
import us_origin
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

S = lambda url, title, pub, tier='official': {'url': url, 'title': title, 'publisher': pub, 'accessed': '2026-12-28', 'tier': tier}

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

ECFR_ADL = ECFR('9.238', 'Adelaida District')
ECFR_ALX = ECFR('9.177', 'Alexandria Lakes')
ECFR_ALC = ECFR('9.270', 'Alisos Canyon')
ECFR_ALM = ECFR('9.195', 'Alta Mesa')
ECFR_ALT = ECFR('9.77', 'Altus')
ECFR_AVH = ECFR('9.219', 'Antelope Valley of the California High Desert')
ECFR_AHC = ECFR('9.260', 'Appalachian High Country')
ECFR_APV = ECFR('9.165', 'Applegate Valley')
ECFR_ARM = ECFR('9.112', 'Arkansas Mountain')
ECFR_ARS = ECFR('9.59', 'Arroyo Seco')
ECFR_ATP = ECFR('9.140', 'Atlas Peak')
ECFR_AUG = ECFR('9.22', 'Augusta')
ECFR_BLM = ECFR('9.55', 'Bell Mountain')
ECFR_BNL = ECFR('9.118', 'Ben Lomond Mountain')
ECFR_BNM = ECFR('9.138', 'Benmore Valley')
ECFR_BEV = ECFR('9.297', 'Beverly Washington')
ECFR_BVL = ECFR('9.232', 'Big Valley District-Lake County')
ECFR_BDR = ECFR('9.196', 'Borden Ranch')
ECFR_CNM = ECFR('9.272', 'Candy Mountain')
ECFR_CPV = ECFR('9.176', 'Capay Valley')
ECFR_CMP = ECFR('9.262', 'Cape May Peninsula')
ECFR_CAT = ECFR('9.67', 'Catoctin')
ECFR_CCO = ECFR('9.75', 'Central Coast')
ECFR_CDV = ECFR('9.49', 'Central Delaware Valley')
ECFR_CHV = ECFR('9.258', 'Champlain Valley of New York')

US1 = {
    'us-adelaida-district': {
        'history': (
            'Adelaida District covers rugged, calcareous hills in the northwestern Santa Lucia Range within Paso Robles and Central Coast AVAs, California. Established on 10 November 2014 (27 CFR § 9.238), its steep slopes and coastal-gap breezes shape structured Syrah, Grenache, Mourvèdre, Cabernet Sauvignon and Zinfandel.',
            [(2014, 'Established as an American Viticultural Area (27 CFR § 9.238, effective 10 November 2014)')],
            [ECFR_ADL, TTB_LIST],
        ),
        'search': ['Adelaida District', 'Adelaida District AVA', 'Adelaida Paso Robles'],
    },
    'us-alexandria-lakes': {
        'history': (
            'Alexandria Lakes covers glacial moraine slopes surrounding a chain of deep lakes in Douglas County, west-central Minnesota. Established on 1 August 2005 (27 CFR § 9.177), surrounding lake water moderates spring and autumn frosts for cold-hardy hybrid grapes.',
            [(2005, 'Established as an American Viticultural Area (27 CFR § 9.177, effective 1 August 2005)')],
            [ECFR_ALX, TTB_LIST],
        ),
        'search': ['Alexandria Lakes', 'Alexandria Lakes AVA', 'Alexandria Lakes Minnesota'],
    },
    'us-alisos-canyon': {
        'history': (
            'Alisos Canyon sits in a narrow east-west corridor in northern Santa Barbara County between Los Alamos and Santa Maria Valley within Central Coast AVA, California. Established on 24 September 2020 (27 CFR § 9.270), its transitional marine-inland climate favours Syrah, Grenache, Mourvèdre and Viognier.',
            [(2020, 'Established as an American Viticultural Area (27 CFR § 9.270, effective 24 September 2020)')],
            [ECFR_ALC, TTB_LIST],
        ),
        'search': ['Alisos Canyon', 'Alisos Canyon AVA', 'Alisos Canyon Santa Barbara'],
    },
    'us-alta-mesa': {
        'history': (
            'Alta Mesa occupies elevated, gravelly tableland in the northern part of Lodi AVA, Sacramento County, California. Established on 16 August 2006 (27 CFR § 9.195), warmer daytime temperatures and ancient alluvial terrace soils support Zinfandel, Cabernet Sauvignon, Merlot and Portuguese varieties.',
            [(2006, 'Established as an American Viticultural Area (27 CFR § 9.195, effective 16 August 2006)')],
            [ECFR_ALM, TTB_LIST],
        ),
        'search': ['Alta Mesa', 'Alta Mesa AVA', 'Alta Mesa Lodi'],
    },
    'us-altus': {
        'history': (
            'Altus sits on high river terraces above the Arkansas River in Franklin and Johnson counties, northwestern Arkansas, nested within Arkansas Mountain and Ozark Mountain AVAs. Established on 30 May 1984 (27 CFR § 9.77), it centres on historic Swiss-German vineyard settlements growing Cynthiana (Norton), Muscadine and French-American hybrids.',
            [(1984, 'Established as an American Viticultural Area (27 CFR § 9.77, effective 30 May 1984)')],
            [ECFR_ALT, TTB_LIST],
        ),
        'search': ['Altus', 'Altus AVA', 'Altus Arkansas'],
    },
    'us-antelope-valley-of-the-california-high-desert': {
        'history': (
            'Antelope Valley of the California High Desert occupies a high-elevation arid basin at the western edge of the Mojave Desert in northern Los Angeles and southern Kern counties, California. Established on 23 June 2011 (27 CFR § 9.219), intense sunshine and wide diurnal shifts shape ripe Syrah, Tempranillo, Zinfandel and Barbera.',
            [(2011, 'Established as an American Viticultural Area (27 CFR § 9.219, effective 23 June 2011)')],
            [ECFR_AVH, TTB_LIST],
        ),
        'search': ['Antelope Valley of the California High Desert', 'Antelope Valley AVA'],
    },
    'us-appalachian-high-country': {
        'history': (
            'Appalachian High Country spans high-elevation Blue Ridge mountain slopes across northwestern North Carolina, northeastern Tennessee and southwestern Virginia. Established on 27 October 2016 (27 CFR § 9.260), cool mountain summers at 2,200–4,600 feet favour cold-hardy hybrids alongside Riesling and Cabernet Franc.',
            [(2016, 'Established as an American Viticultural Area (27 CFR § 9.260, effective 27 October 2016)')],
            [ECFR_AHC, TTB_LIST],
        ),
        'search': ['Appalachian High Country', 'Appalachian High Country AVA'],
    },
    'us-applegate-valley': {
        'history': (
            'Applegate Valley follows the Applegate River through the Siskiyou Mountains in Josephine and Jackson counties, southwestern Oregon, nested within Rogue Valley and Southern Oregon AVAs. Established on 14 December 2000 (27 CFR § 9.165), warm dry summers and cool nights produce Merlot, Cabernet Sauvignon, Syrah and Chardonnay.',
            [(2000, 'Established as an American Viticultural Area (27 CFR § 9.165, effective 14 December 2000)')],
            [ECFR_APV, TTB_LIST],
        ),
        'search': ['Applegate Valley', 'Applegate Valley AVA', 'Applegate Oregon'],
    },
    'us-arkansas-mountain': {
        'history': (
            'Arkansas Mountain spans the Boston Mountains and Arkansas River valley hills in northwestern Arkansas, nested within Ozark Mountain AVA and containing Altus AVA. Established on 26 September 1986 (27 CFR § 9.112), elevated sandstone-and-shale ridges support Cynthiana (Norton), Seyval Blanc, Chambourcin and Vignoles.',
            [(1986, 'Established as an American Viticultural Area (27 CFR § 9.112, effective 26 September 1986)')],
            [ECFR_ARM, TTB_LIST],
        ),
        'search': ['Arkansas Mountain', 'Arkansas Mountain AVA'],
    },
    'us-arroyo-seco': {
        'history': (
            'Arroyo Seco lies on a gravelly alluvial fan and sheltered canyon off the Salinas Valley in Monterey County, California, nested within Monterey and Central Coast AVAs. Established on 16 May 1983 (27 CFR § 9.59), strong afternoon winds from Monterey Bay cool cobble-strewn vineyards of Chardonnay, Riesling and Pinot Noir.',
            [(1983, 'Established as an American Viticultural Area (27 CFR § 9.59, effective 16 May 1983)')],
            [ECFR_ARS, TTB_LIST],
        ),
        'search': ['Arroyo Seco', 'Arroyo Seco AVA', 'Arroyo Seco Monterey'],
    },
    'us-atlas-peak': {
        'history': (
            'Atlas Peak rises above the fog line on the western slopes of the Vaca Mountains east of the Napa Valley floor in California, nested within Napa Valley and North Coast AVAs. Established on 24 February 1992 (27 CFR § 9.140), shallow volcanic basalt soils and mountain elevations yield structured Cabernet Sauvignon, Sangiovese and Chardonnay.',
            [(1992, 'Established as an American Viticultural Area (27 CFR § 9.140, effective 24 February 1992)')],
            [ECFR_ATP, TTB_LIST],
        ),
        'search': ['Atlas Peak', 'Atlas Peak AVA', 'Atlas Peak Napa'],
    },
    'us-augusta': {
        'history': (
            'Augusta overlooks the Missouri River bluffs in St. Charles County, eastern Missouri. Established on 20 June 1980 (27 CFR § 9.22), it was the first American Viticultural Area formally recognised by the federal government, centred on Norton (Cynthiana), Vignoles, Vidal Blanc and Chambourcin.',
            [(1980, 'Established as the first American Viticultural Area (27 CFR § 9.22, effective 20 June 1980)')],
            [ECFR_AUG, TTB_LIST],
        ),
        'search': ['Augusta', 'Augusta AVA', 'Augusta Missouri'],
    },
    'us-bell-mountain': {
        'history': (
            'Bell Mountain occupies south-facing granite and sandstone slopes in Gillespie County north of Fredericksburg, nested within Texas Hill Country AVA. Established on 10 November 1986 (27 CFR § 9.55), it was Texas’s first AVA, growing Cabernet Sauvignon, Tempranillo, Sangiovese and Viognier.',
            [(1986, 'Established as an American Viticultural Area (27 CFR § 9.55, effective 10 November 1986)')],
            [ECFR_BLM, TTB_LIST],
        ),
        'search': ['Bell Mountain', 'Bell Mountain AVA', 'Bell Mountain Texas'],
    },
    'us-ben-lomond-mountain': {
        'history': (
            'Ben Lomond Mountain rises above Monterey Bay and the Pacific coast in Santa Cruz County, California, nested within Santa Cruz Mountains AVA. Established on 8 January 1988 (27 CFR § 9.118), cool maritime air and sandy granite-derived soils shape crisp Chardonnay, Pinot Noir and Cabernet Sauvignon.',
            [(1988, 'Established as an American Viticultural Area (27 CFR § 9.118, effective 8 January 1988)')],
            [ECFR_BNL, TTB_LIST],
        ),
        'search': ['Ben Lomond Mountain', 'Ben Lomond Mountain AVA'],
    },
    'us-benmore-valley': {
        'history': (
            'Benmore Valley occupies a small, isolated mountain valley in western Lake County, California, nested within North Coast AVA. Established on 18 November 1991 (27 CFR § 9.138), its sheltered basin at roughly 2,000 feet experiences sharp diurnal temperature swings.',
            [(1991, 'Established as an American Viticultural Area (27 CFR § 9.138, effective 18 November 1991)')],
            [ECFR_BNM, TTB_LIST],
        ),
        'search': ['Benmore Valley', 'Benmore Valley AVA', 'Benmore Valley Lake County'],
    },
    'us-beverly-washington': {
        'history': (
            'Beverly Washington covers elevated benches and sandy windblown slopes east of the Columbia River in southwestern Grant County, Washington. Established on 29 October 2024 (27 CFR § 9.297), arid sunshine and persistent winds favour Cabernet Sauvignon, Syrah, Merlot and Chardonnay.',
            [(2024, 'Established as an American Viticultural Area (27 CFR § 9.297, effective 29 October 2024)')],
            [ECFR_BEV, TTB_LIST],
        ),
        'search': ['Beverly Washington', 'Beverly Washington AVA', 'Beverly WA'],
    },
    'us-big-valley-district-lake-county': {
        'history': (
            'Big Valley District-Lake County covers the flat, fertile lake-basin floor southwest of Clear Lake in Lake County, California, nested within Clear Lake and North Coast AVAs. Established on 1 November 2013 (27 CFR § 9.232), afternoon lake breezes and deep alluvial loams suit Sauvignon Blanc, Chardonnay and Cabernet Sauvignon.',
            [(2013, 'Established as an American Viticultural Area (27 CFR § 9.232, effective 1 November 2013)')],
            [ECFR_BVL, TTB_LIST],
        ),
        'search': ['Big Valley District-Lake County', 'Big Valley District AVA', 'Big Valley Lake County'],
    },
    'us-borden-ranch': {
        'history': (
            'Borden Ranch spans rolling Sierra foothills and ancient cobble-strewn river terraces in northeastern Lodi AVA, Sacramento and San Joaquin counties, California. Established on 16 August 2006 (27 CFR § 9.196), well-drained volcanic-cobble soils yield concentrated Cabernet Sauvignon, Zinfandel, Merlot and Petite Sirah.',
            [(2006, 'Established as an American Viticultural Area (27 CFR § 9.196, effective 16 August 2006)')],
            [ECFR_BDR, TTB_LIST],
        ),
        'search': ['Borden Ranch', 'Borden Ranch AVA', 'Borden Ranch Lodi'],
    },
    'us-candy-mountain': {
        'history': (
            'Candy Mountain covers southwest-facing slopes just southeast of Red Mountain in Benton County, Washington, nested within Yakima Valley and Columbia Valley AVAs. Established on 26 October 2020 (27 CFR § 9.272), warm, wind-scoured Missoula Flood sediments produce structured Cabernet Sauvignon, Syrah and Merlot.',
            [(2020, 'Established as an American Viticultural Area (27 CFR § 9.272, effective 26 October 2020)')],
            [ECFR_CNM, TTB_LIST],
        ),
        'search': ['Candy Mountain', 'Candy Mountain AVA', 'Candy Mountain Washington'],
    },
    'us-capay-valley': {
        'history': (
            'Capay Valley follows Cache Creek between the Blue Ridge and Capay Hills in northwestern Yolo County, California. Established on 18 February 2003 (27 CFR § 9.176), warm inland days and cool mountain-gap evenings favour Syrah, Tempranillo, Cabernet Sauvignon and Viognier.',
            [(2003, 'Established as an American Viticultural Area (27 CFR § 9.176, effective 18 February 2003)')],
            [ECFR_CPV, TTB_LIST],
        ),
        'search': ['Capay Valley', 'Capay Valley AVA', 'Capay Valley Yolo'],
    },
    'us-cape-may-peninsula': {
        'history': (
            'Cape May Peninsula occupies the southern tip of New Jersey between the Atlantic Ocean and Delaware Bay, nested within Outer Coastal Plain AVA. Established on 6 April 2018 (27 CFR § 9.262), surrounding coastal waters extend the frost-free growing season for Cabernet Franc, Merlot, Chardonnay and Albariño.',
            [(2018, 'Established as an American Viticultural Area (27 CFR § 9.262, effective 6 April 2018)')],
            [ECFR_CMP, TTB_LIST],
        ),
        'search': ['Cape May Peninsula', 'Cape May Peninsula AVA', 'Cape May New Jersey'],
    },
    'us-catoctin': {
        'history': (
            'Catoctin covers the Middletown Valley and flanking Catoctin and South Mountain ridges in Frederick and Washington counties, central Maryland. Established on 13 October 1983 (27 CFR § 9.67), elevated Piedmont slopes with good air drainage support Cabernet Franc, Chambourcin, Chardonnay and Vidal Blanc.',
            [(1983, 'Established as an American Viticultural Area (27 CFR § 9.67, effective 13 October 1983)')],
            [ECFR_CAT, TTB_LIST],
        ),
        'search': ['Catoctin', 'Catoctin AVA', 'Catoctin Maryland'],
    },
    'us-central-coast': {
        'history': (
            'Central Coast is a broad coastal California appellation stretching from San Francisco Bay and Alameda County south through Monterey, San Luis Obispo and Santa Barbara counties. Established on 24 October 1985 (27 CFR § 9.75), it encompasses 44 nested sub-AVAs shaped by Pacific marine fog and coastal valleys.',
            [(1985, 'Established as an American Viticultural Area (27 CFR § 9.75, effective 24 October 1985)')],
            [ECFR_CCO, TTB_LIST],
        ),
        'search': ['Central Coast', 'Central Coast AVA', 'Central Coast California'],
    },
    'us-central-delaware-valley': {
        'history': (
            'Central Delaware Valley straddles the Delaware River across Hunterdon and Mercer counties in New Jersey and Bucks County in Pennsylvania. Established on 19 March 1984 (27 CFR § 9.49), river-moderated rolling hills support Chardonnay, Cabernet Franc, Chambourcin and Vidal Blanc.',
            [(1984, 'Established as an American Viticultural Area (27 CFR § 9.49, effective 19 March 1984)')],
            [ECFR_CDV, TTB_LIST],
        ),
        'search': ['Central Delaware Valley', 'Central Delaware Valley AVA'],
    },
    'us-champlain-valley-of-new-york': {
        'history': (
            'Champlain Valley of New York runs along the western shore of Lake Champlain between the Adirondack Mountains and the Vermont border in Clinton and Essex counties, northeastern New York. Established on 22 August 2016 (27 CFR § 9.258), lake moderation and a short northern growing season centre on cold-hardy Marquette, Frontenac and La Crescent.',
            [(2016, 'Established as an American Viticultural Area (27 CFR § 9.258, effective 22 August 2016)')],
            [ECFR_CHV, TTB_LIST],
        ),
        'search': ['Champlain Valley of New York', 'Champlain Valley AVA', 'Champlain Valley NY'],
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
    for rid, x in US1.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in US1.items():
        apply(rid, x)
    search_names()
    print(len(US1), 'regions')
