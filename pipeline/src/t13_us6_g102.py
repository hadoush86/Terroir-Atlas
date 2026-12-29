"""Tier 13, thirteenth list (United States 200 AVAs), group 102 (28 Dec 2026): US VI — 25 AVAs (2,048 curated total).

United States (25): Pine Mountain-Cloverdale Peak (CA), Potter Valley (CA), Puget Sound (WA),
Ramona Valley (CA), Rattlesnake Hills (WA), Red Hill Douglas County, Oregon (OR),
Red Hills Lake County (CA), Redwood Valley (CA), River Junction (CA), Rocky Knob (VA),
Rocky Reach (WA), Royal Slope (WA), Saddle Rock-Malibu (CA), Salado Creek (CA),
San Antonio Valley (CA), San Benito (CA), San Bernabe (CA), San Francisco Bay (CA),
San Juan Creek (CA), San Lucas (CA), San Luis Obispo Coast (CA), San Luis Rey (CA),
San Miguel District (CA), San Pasqual Valley (CA), San Ysidro District (CA).

Run after t13_us5_g101.py, before build_curated.py. Safe to run again: every value is set, not appended.
All TTB / eCFR 27 CFR Part 9 records cited here were read on 28 December 2026.
"""
import us_origin
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load
from t13_us1_g97 import S, ECFR, TTB_LIST, ECFR_425

ECFR_PMC = ECFR('9.220', 'Pine Mountain-Cloverdale Peak')
ECFR_PTV = ECFR('9.82', 'Potter Valley')
ECFR_PGS = ECFR('9.151', 'Puget Sound')
ECFR_RMV = ECFR('9.191', 'Ramona Valley')
ECFR_RSH = ECFR('9.193', 'Rattlesnake Hills')
ECFR_RHD = ECFR('9.190', 'Red Hill Douglas County, Oregon')
ECFR_RHL = ECFR('9.169', 'Red Hills Lake County')
ECFR_RWV = ECFR('9.153', 'Redwood Valley')
ECFR_RVJ = ECFR('9.164', 'River Junction')
ECFR_RKB = ECFR('9.43', 'Rocky Knob')
ECFR_RKR = ECFR('9.287', 'Rocky Reach')
ECFR_RYS = ECFR('9.271', 'Royal Slope')
ECFR_SRM = ECFR('9.203', 'Saddle Rock-Malibu')
ECFR_SLC = ECFR('9.163', 'Salado Creek')
ECFR_SAV = ECFR('9.194', 'San Antonio Valley')
ECFR_SBN = ECFR('9.110', 'San Benito')
ECFR_SBR = ECFR('9.171', 'San Bernabe')
ECFR_SFB = ECFR('9.157', 'San Francisco Bay')
ECFR_SJC = ECFR('9.245', 'San Juan Creek')
ECFR_SLU = ECFR('9.56', 'San Lucas')
ECFR_SLO = ECFR('9.282', 'San Luis Obispo Coast')
ECFR_SLR = ECFR('9.295', 'San Luis Rey')
ECFR_SMD = ECFR('9.246', 'San Miguel District')
ECFR_SPV = ECFR('9.25', 'San Pasqual Valley')
ECFR_SYD = ECFR('9.130', 'San Ysidro District')

US6 = {
    'us-pine-mountain-cloverdale-peak': {
        'history': (
            'Pine Mountain-Cloverdale Peak sits on steep western Mayacamas Mountain slopes between 1,600 and 3,000 feet straddling Sonoma and Mendocino counties, California, nested within Northern Sonoma and North Coast AVAs. Established on 28 November 2011 (27 CFR § 9.220), high mountain elevations above the fog line yield concentrated Cabernet Sauvignon, Merlot, Malbec and Sauvignon Blanc.',
            [(2011, 'Established as an American Viticultural Area (27 CFR § 9.220, effective 28 November 2011)')],
            [ECFR_PMC, TTB_LIST],
        ),
        'search': ['Pine Mountain-Cloverdale Peak', 'Pine Mountain Cloverdale Peak AVA'],
    },
    'us-potter-valley': {
        'history': (
            'Potter Valley occupies a high, sheltered river valley along the East Fork of the Russian River in Mendocino County, California, nested within Mendocino and North Coast AVAs. Established on 14 November 1983 (27 CFR § 9.82), cool night-time mountain air drainage favours Riesling, Sauvignon Blanc, Chardonnay and Pinot Noir.',
            [(1983, 'Established as an American Viticultural Area (27 CFR § 9.82, effective 14 November 1983)')],
            [ECFR_PTV, TTB_LIST],
        ),
        'search': ['Potter Valley', 'Potter Valley AVA', 'Potter Valley Mendocino'],
    },
    'us-puget-sound': {
        'history': (
            'Puget Sound surrounds Puget Sound and the San Juan Islands across western Washington State, Washington’s only AVA west of the Cascade Mountains. Established on 4 October 1995 (27 CFR § 9.151), cool maritime summers and glacial-till soils centre on Madeleine Angevine, Siegerrebe, Pinot Gris, Pinot Noir and Müller-Thurgau.',
            [(1995, 'Established as an American Viticultural Area (27 CFR § 9.151, effective 4 October 1995)')],
            [ECFR_PGS, TTB_LIST],
        ),
        'search': ['Puget Sound', 'Puget Sound AVA', 'Puget Sound Washington'],
    },
    'us-ramona-valley': {
        'history': (
            'Ramona Valley sits in an upland granitic basin at 1,400–1,600 feet northeast of San Diego in San Diego County, California, nested within South Coast AVA. Established on 6 January 2006 (27 CFR § 9.191), warm daytime sunshine and cool foothill nights favour Syrah, Sangiovese, Zinfandel, Cabernet Sauvignon and Viognier.',
            [(2006, 'Established as an American Viticultural Area (27 CFR § 9.191, effective 6 January 2006)')],
            [ECFR_RMV, TTB_LIST],
        ),
        'search': ['Ramona Valley', 'Ramona Valley AVA', 'Ramona San Diego'],
    },
    'us-rattlesnake-hills': {
        'history': (
            'Rattlesnake Hills covers south-facing volcanic basalt ridges along the northern margin of the Yakima Valley in Yakima County, Washington, nested within Yakima Valley and Columbia Valley AVAs. Established on 20 March 2006 (27 CFR § 9.193), elevated slopes above valley-floor frost pockets produce Cabernet Sauvignon, Merlot, Syrah, Riesling and Chardonnay.',
            [(2006, 'Established as an American Viticultural Area (27 CFR § 9.193, effective 20 March 2006)')],
            [ECFR_RSH, TTB_LIST],
        ),
        'search': ['Rattlesnake Hills', 'Rattlesnake Hills AVA', 'Rattlesnake Hills Washington'],
    },
    'us-red-hill-douglas-county-oregon': {
        'history': (
            'Red Hill Douglas County, Oregon occupies a single-ridge upland of deep red iron-rich basaltic Jory soils near Yoncalla in northern Douglas County, Oregon, nested within Umpqua Valley and Southern Oregon AVAs. Established on 14 November 2005 (27 CFR § 9.190), cool coastal-gap breezes and elevated volcanic slopes favour Pinot Noir.',
            [(2005, 'Established as an American Viticultural Area (27 CFR § 9.190, effective 14 November 2005)')],
            [ECFR_RHD, TTB_LIST],
        ),
        'search': ['Red Hill Douglas County, Oregon', 'Red Hill Douglas County AVA'],
    },
    'us-red-hills-lake-county': {
        'history': (
            'Red Hills Lake County covers steep, iron-rich red volcanic hillsides along the southwestern flank of Mount Konocti south of Clear Lake in Lake County, California, nested within Clear Lake and North Coast AVAs. Established on 10 September 2004 (27 CFR § 9.169), rocky obsidian-flecked soils at 1,350–3,000 feet produce structured Cabernet Sauvignon, Syrah, Petite Sirah and Zinfandel.',
            [(2004, 'Established as an American Viticultural Area (27 CFR § 9.169, effective 10 September 2004)')],
            [ECFR_RHL, TTB_LIST],
        ),
        'search': ['Red Hills Lake County', 'Red Hills Lake County AVA'],
    },
    'us-redwood-valley': {
        'history': (
            'Redwood Valley sits in a warm, gravelly river valley north of Ukiah at the headwaters of the Russian River in Mendocino County, California, nested within Mendocino and North Coast AVAs. Established on 21 February 1997 (27 CFR § 9.153), red gravelly soils and cool nights favour Zinfandel, Cabernet Sauvignon, Petite Sirah, Syrah and Chardonnay.',
            [(1997, 'Established as an American Viticultural Area (27 CFR § 9.153, effective 21 February 1997)')],
            [ECFR_RWV, TTB_LIST],
        ),
        'search': ['Redwood Valley', 'Redwood Valley AVA', 'Redwood Valley Mendocino'],
    },
    'us-river-junction': {
        'history': (
            'River Junction lies at the confluence of the San Joaquin and Stanislaus rivers in southern San Joaquin County, California. Established on 9 July 2001 (27 CFR § 9.164), deep sandy alluvial river soils and slightly cooler river-confluence air favour Chardonnay, Cabernet Sauvignon and Merlot.',
            [(2001, 'Established as an American Viticultural Area (27 CFR § 9.164, effective 9 July 2001)')],
            [ECFR_RVJ, TTB_LIST],
        ),
        'search': ['River Junction', 'River Junction AVA'],
    },
    'us-rocky-knob': {
        'history': (
            'Rocky Knob occupies steep eastern Blue Ridge Mountain slopes in Floyd and Patrick counties, southwestern Virginia. Established on 11 February 1983 (27 CFR § 9.43), high elevations between 1,600 and 3,500 feet and rocky metamorphic soils favour Cabernet Franc, Chardonnay, Vidal Blanc and Chambourcin.',
            [(1983, 'Established as an American Viticultural Area (27 CFR § 9.43, effective 11 February 1983)')],
            [ECFR_RKB, TTB_LIST],
        ),
        'search': ['Rocky Knob', 'Rocky Knob AVA', 'Rocky Knob Virginia'],
    },
    'us-rocky-reach': {
        'history': (
            'Rocky Reach follows cobbled river terraces along the Columbia River between Wenatchee and Chelan in Chelan and Douglas counties, central Washington, nested within Columbia Valley AVA. Established on 3 June 2022 (27 CFR § 9.287), granite-and-quartzite bedrock beneath glacial river cobbles favours Cabernet Sauvignon, Syrah, Merlot and Chardonnay.',
            [(2022, 'Established as an American Viticultural Area (27 CFR § 9.287, effective 3 June 2022)')],
            [ECFR_RKR, TTB_LIST],
        ),
        'search': ['Rocky Reach', 'Rocky Reach AVA', 'Rocky Reach Washington'],
    },
    'us-royal-slope': {
        'history': (
            'Royal Slope covers south-facing Frenchman Hills slopes across Grant and Adams counties in central Washington, nested within Columbia Valley AVA. Established on 2 October 2020 (27 CFR § 9.271), high elevation and windblown loess over fractured basalt produce Syrah, Cabernet Sauvignon, Merlot, Chardonnay and Riesling.',
            [(2020, 'Established as an American Viticultural Area (27 CFR § 9.271, effective 2 October 2020)')],
            [ECFR_RYS, TTB_LIST],
        ),
        'search': ['Royal Slope', 'Royal Slope AVA', 'Royal Slope Washington'],
    },
    'us-saddle-rock-malibu': {
        'history': (
            'Saddle Rock-Malibu occupies elevated mountain benches in the Santa Monica Mountains of western Los Angeles County, California, nested within Malibu Coast AVA. Established on 16 August 2006 (27 CFR § 9.203), coastal marine cooling above canyon fog shapes Cabernet Sauvignon, Merlot, Syrah and Chardonnay.',
            [(2006, 'Established as an American Viticultural Area (27 CFR § 9.203, effective 16 August 2006)')],
            [ECFR_SRM, TTB_LIST],
        ),
        'search': ['Saddle Rock-Malibu', 'Saddle Rock Malibu AVA'],
    },
    'us-salado-creek': {
        'history': (
            'Salado Creek lies on an alluvial fan along Salado Creek on the western margin of the San Joaquin Valley in western Stanislaus County, California. Established on 30 August 2004 (27 CFR § 9.163), warm dry summers and gravelly foothill alluvial soils suit Cabernet Sauvignon, Syrah, Zinfandel and Chardonnay.',
            [(2004, 'Established as an American Viticultural Area (27 CFR § 9.163, effective 30 August 2004)')],
            [ECFR_SLC, TTB_LIST],
        ),
        'search': ['Salado Creek', 'Salado Creek AVA'],
    },
    'us-san-antonio-valley': {
        'history': (
            'San Antonio Valley sits in a warm, sheltered mountain valley east of the Santa Lucia Range in southern Monterey County, California, nested within Central Coast AVA. Established on 10 July 2006 (27 CFR § 9.194), wide diurnal temperature shifts produce ripe Cabernet Sauvignon, Syrah, Petite Sirah, Merlot and Zinfandel.',
            [(2006, 'Established as an American Viticultural Area (27 CFR § 9.194, effective 10 July 2006)')],
            [ECFR_SAV, TTB_LIST],
        ),
        'search': ['San Antonio Valley', 'San Antonio Valley AVA', 'San Antonio Valley Monterey'],
    },
    'us-san-benito': {
        'history': (
            'San Benito covers the central valleys and Gabilan Mountain foothills of San Benito County, California, nested within Central Coast AVA and containing Cienega Valley, Lime Kiln Valley and Paicines AVAs. Established on 4 November 1987 (27 CFR § 9.110), coastal breezes and limestone-bearing soils favour Pinot Noir, Chardonnay, Zinfandel and Cabernet Sauvignon.',
            [(1987, 'Established as an American Viticultural Area (27 CFR § 9.110, effective 4 November 1987)')],
            [ECFR_SBN, TTB_LIST],
        ),
        'search': ['San Benito', 'San Benito AVA', 'San Benito County'],
    },
    'us-san-bernabe': {
        'history': (
            'San Bernabe occupies rolling windblown sandy hills in the central-southern Salinas Valley near King City in Monterey County, California, nested within Monterey and Central Coast AVAs. Established on 30 August 2004 (27 CFR § 9.171), afternoon Salinas Valley winds moderate warm days for Chardonnay, Merlot, Cabernet Sauvignon, Pinot Noir and Syrah.',
            [(2004, 'Established as an American Viticultural Area (27 CFR § 9.171, effective 30 August 2004)')],
            [ECFR_SBR, TTB_LIST],
        ),
        'search': ['San Bernabe', 'San Bernabe AVA', 'San Bernabe Monterey'],
    },
    'us-san-francisco-bay': {
        'history': (
            'San Francisco Bay rings the southern and eastern shores of San Francisco Bay across eleven California counties, nested within Central Coast AVA and containing five nested sub-AVAs. Established on 22 March 1999 (27 CFR § 9.157), marine fog and bay breezes moderate Chardonnay, Cabernet Sauvignon, Merlot, Pinot Noir and Zinfandel.',
            [(1999, 'Established as an American Viticultural Area (27 CFR § 9.157, effective 22 March 1999)')],
            [ECFR_SFB, TTB_LIST],
        ),
        'search': ['San Francisco Bay', 'San Francisco Bay AVA'],
    },
    'us-san-juan-creek': {
        'history': (
            'San Juan Creek follows the San Juan Creek alluvial valley and terraced hills in eastern Paso Robles, San Luis Obispo County, California, nested within Paso Robles and Central Coast AVAs. Established on 10 November 2014 (27 CFR § 9.245), warm days and crisp continental nights favour Cabernet Sauvignon, Merlot, Syrah and Petite Sirah.',
            [(2014, 'Established as an American Viticultural Area (27 CFR § 9.245, effective 10 November 2014)')],
            [ECFR_SJC, TTB_LIST],
        ),
        'search': ['San Juan Creek', 'San Juan Creek AVA', 'San Juan Creek Paso Robles'],
    },
    'us-san-lucas': {
        'history': (
            'San Lucas spans rolling river terraces along the southern Salinas Valley in Monterey County, California, nested within Monterey and Central Coast AVAs. Established on 2 March 1987 (27 CFR § 9.56), warm sunny afternoons and sharp night-time cooling suit Cabernet Sauvignon, Merlot, Chardonnay and Sauvignon Blanc.',
            [(1987, 'Established as an American Viticultural Area (27 CFR § 9.56, effective 2 March 1987)')],
            [ECFR_SLU, TTB_LIST],
        ),
        'search': ['San Lucas', 'San Lucas AVA', 'San Lucas Monterey'],
    },
    'us-san-luis-obispo-coast': {
        'history': (
            'San Luis Obispo Coast stretches along the Pacific-facing coastal strip and coastal valleys of San Luis Obispo County west of the Santa Lucia crest, California, nested within Central Coast AVA and encompassing Edna Valley and Arroyo Grande Valley AVAs. Established on 8 April 2022 (27 CFR § 9.282), direct Pacific marine cooling shapes crisp Pinot Noir, Chardonnay, Syrah and Albariño.',
            [(2022, 'Established as an American Viticultural Area (27 CFR § 9.282, effective 8 April 2022)')],
            [ECFR_SLO, TTB_LIST],
        ),
        'search': ['San Luis Obispo Coast', 'SLO Coast AVA', 'San Luis Obispo Coast AVA'],
    },
    'us-san-luis-rey': {
        'history': (
            'San Luis Rey covers coastal-influenced hills and valleys in northwestern San Diego County, California, nested within South Coast AVA. Established on 30 September 2024 (27 CFR § 9.295), Pacific breezes and decomposed-granite soils favour Syrah, Cabernet Sauvignon, Sangiovese, Grenache and Vermentino.',
            [(2024, 'Established as an American Viticultural Area (27 CFR § 9.295, effective 30 September 2024)')],
            [ECFR_SLR, TTB_LIST],
        ),
        'search': ['San Luis Rey', 'San Luis Rey AVA', 'San Luis Rey San Diego'],
    },
    'us-san-miguel-district': {
        'history': (
            'San Miguel District occupies warm alluvial benches along the Salinas and Estrella rivers in northwestern Paso Robles, San Luis Obispo County, California, nested within Paso Robles and Central Coast AVAs. Established on 10 November 2014 (27 CFR § 9.246), deep alluvial soils and wide diurnal shifts favour Cabernet Sauvignon, Merlot, Syrah and Petite Sirah.',
            [(2014, 'Established as an American Viticultural Area (27 CFR § 9.246, effective 10 November 2014)')],
            [ECFR_SMD, TTB_LIST],
        ),
        'search': ['San Miguel District', 'San Miguel District AVA', 'San Miguel Paso Robles'],
    },
    'us-san-pasqual-valley': {
        'history': (
            'San Pasqual Valley occupies a coastal-gap alluvial valley east of Escondido in San Diego County, California, nested within South Coast AVA. Established on 16 September 1981 (27 CFR § 9.25), warm days tempered by afternoon ocean breezes favour Syrah, Cabernet Sauvignon, Merlot, Sangiovese and Chenin Blanc.',
            [(1981, 'Established as an American Viticultural Area (27 CFR § 9.25, effective 16 September 1981)')],
            [ECFR_SPV, TTB_LIST],
        ),
        'search': ['San Pasqual Valley', 'San Pasqual Valley AVA', 'San Pasqual San Diego'],
    },
    'us-san-ysidro-district': {
        'history': (
            'San Ysidro District sits on alluvial foothills east of Gilroy in southern Santa Clara County, California, nested within Santa Clara Valley, San Francisco Bay and Central Coast AVAs. Established on 17 December 1990 (27 CFR § 9.130), afternoon winds off Monterey Bay cool Cabernet Sauvignon, Merlot, Zinfandel and Chardonnay.',
            [(1990, 'Established as an American Viticultural Area (27 CFR § 9.130, effective 17 December 1990)')],
            [ECFR_SYD, TTB_LIST],
        ),
        'search': ['San Ysidro District', 'San Ysidro District AVA'],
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
    for rid, x in US6.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in US6.items():
        apply(rid, x)
    search_names()
    print(len(US6), 'regions')
