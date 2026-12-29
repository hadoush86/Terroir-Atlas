"""Tier 13, thirteenth list (United States 200 AVAs), group 101 (28 Dec 2026): US V — 25 AVAs (2,023 curated total).

United States (25): Mississippi Delta (LA/MS/TN), Mokelumne River (CA), Monterey (CA),
Mount Pisgah, Polk County, Oregon (OR), Mt. Harlan (CA), Mt. Veeder (CA), Naches Heights (WA),
Niagara Escarpment (NY), North Coast (CA), North Fork of Roanoke (VA), North Yuba (CA),
Northern Neck George Washington Birthplace (VA), Northern Sonoma (CA), Ohio River Valley (IN/KY/OH/WV),
Outer Coastal Plain (NJ), Ozark Highlands (MO), Ozark Mountain (AR/MO/OK), Pacheco Pass (CA),
Paicines (CA), Palos Verdes Peninsula (CA), Paso Robles Estrella District (CA),
Paso Robles Geneseo District (CA), Paso Robles Highlands District (CA),
Paso Robles Willow Creek District (CA), Paulsell Valley (CA).

Run after t13_us4_g100.py, before build_curated.py. Safe to run again: every value is set, not appended.
All TTB / eCFR 27 CFR Part 9 records cited here were read on 28 December 2026.
"""
import us_origin
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load
from t13_us1_g97 import S, ECFR, TTB_LIST, ECFR_425

ECFR_MSD = ECFR('9.96', 'Mississippi Delta')
ECFR_MKR = ECFR('9.200', 'Mokelumne River')
ECFR_MNT = ECFR('9.98', 'Monterey')
ECFR_MPG = ECFR('9.284', 'Mount Pisgah, Polk County, Oregon')
ECFR_MTH = ECFR('9.131', 'Mt. Harlan')
ECFR_MTV = ECFR('9.123', 'Mt. Veeder')
ECFR_NCH = ECFR('9.222', 'Naches Heights')
ECFR_NGE = ECFR('9.186', 'Niagara Escarpment')
ECFR_NCS = ECFR('9.30', 'North Coast')
ECFR_NFR = ECFR('9.65', 'North Fork of Roanoke')
ECFR_NYB = ECFR('9.106', 'North Yuba')
ECFR_NNG = ECFR('9.109', 'Northern Neck George Washington Birthplace')
ECFR_NSN = ECFR('9.70', 'Northern Sonoma')
ECFR_ORV = ECFR('9.78', 'Ohio River Valley')
ECFR_OCP = ECFR('9.207', 'Outer Coastal Plain')
ECFR_OZH = ECFR('9.115', 'Ozark Highlands')
ECFR_OZM = ECFR('9.108', 'Ozark Mountain')
ECFR_PCP = ECFR('9.88', 'Pacheco Pass')
ECFR_PAI = ECFR('9.39', 'Paicines')
ECFR_PVP = ECFR('9.274', 'Palos Verdes Peninsula')
ECFR_PRE = ECFR('9.241', 'Paso Robles Estrella District')
ECFR_PRG = ECFR('9.242', 'Paso Robles Geneseo District')
ECFR_PRH = ECFR('9.243', 'Paso Robles Highlands District')
ECFR_PRW = ECFR('9.244', 'Paso Robles Willow Creek District')
ECFR_PSV = ECFR('9.285', 'Paulsell Valley')

US5 = {
    'us-mississippi-delta': {
        'history': (
            'Mississippi Delta covers the broad alluvial floodplain of the Mississippi and Yazoo rivers across northwestern Mississippi, northeastern Louisiana and southwestern Tennessee. Established on 1 October 1984 (27 CFR § 9.96), long humid summers and deep alluvial silt centre on Muscadine (Carlos, Noble, Scuppernong) and Pierce’s-disease-tolerant hybrids.',
            [(1984, 'Established as an American Viticultural Area (27 CFR § 9.96, effective 1 October 1984)')],
            [ECFR_MSD, TTB_LIST],
        ),
        'search': ['Mississippi Delta', 'Mississippi Delta AVA'],
    },
    'us-mokelumne-river': {
        'history': (
            'Mokelumne River surrounds the city of Lodi on deep, sandy Tokay loam in central-southern Lodi AVA, San Joaquin County, California. Established on 16 August 2006 (27 CFR § 9.200), Delta cooling breezes and own-rooted historic vineyards sustain old-vine Zinfandel, Cabernet Sauvignon, Petite Sirah and Chardonnay.',
            [(2006, 'Established as an American Viticultural Area (27 CFR § 9.200, effective 16 August 2006)')],
            [ECFR_MKR, TTB_LIST],
        ),
        'search': ['Mokelumne River', 'Mokelumne River AVA', 'Mokelumne River Lodi'],
    },
    'us-monterey': {
        'history': (
            'Monterey spans the wind-funnelled Salinas Valley and flanking benchlands in Monterey County, California, nested within Central Coast AVA and containing four nested sub-AVAs. Established on 15 June 1984 (27 CFR § 9.98), cold upwelling from Monterey Bay Submarine Canyon drives a steep cool-to-warm gradient for Chardonnay, Pinot Noir, Riesling and Cabernet Sauvignon.',
            [(1984, 'Established as an American Viticultural Area (27 CFR § 9.98, effective 15 June 1984)')],
            [ECFR_MNT, TTB_LIST],
        ),
        'search': ['Monterey', 'Monterey AVA', 'Monterey County wine'],
    },
    'us-mount-pisgah-polk-county-oregon': {
        'history': (
            'Mount Pisgah, Polk County, Oregon covers an isolated volcanic uplift south of Dallas in the western Willamette Valley, nested within Willamette Valley AVA. Established on 3 June 2022 (27 CFR § 9.284), shallow marine-sediment and basalt slopes exposed to Van Duzer Corridor winds produce structured Pinot Noir and crisp Chardonnay.',
            [(2022, 'Established as an American Viticultural Area (27 CFR § 9.284, effective 3 June 2022)')],
            [ECFR_MPG, TTB_LIST],
        ),
        'search': ['Mount Pisgah, Polk County, Oregon', 'Mount Pisgah AVA', 'Mount Pisgah Oregon'],
    },
    'us-mt-harlan': {
        'history': (
            'Mt. Harlan sits high on limestone-and-granite ridges at 1,800–2,200 feet in the Gabilan Mountains of San Benito County, California, nested within Gabilan Mountains and Central Coast AVAs. Established on 17 December 1990 (27 CFR § 9.131), fractured limestone soils and cooling Pacific breezes yield mineral Pinot Noir, Chardonnay and Viognier.',
            [(1990, 'Established as an American Viticultural Area (27 CFR § 9.131, effective 17 December 1990)')],
            [ECFR_MTH, TTB_LIST],
        ),
        'search': ['Mt. Harlan', 'Mount Harlan AVA', 'Mt Harlan San Benito'],
    },
    'us-mt-veeder': {
        'history': (
            'Mt. Veeder occupies steep, ancient uplifted marine-seabed slopes on the western Mayacamas Mountains above southern Napa Valley in California, nested within Napa Valley and North Coast AVAs. Established on 22 March 1990 (27 CFR § 9.123), cool San Pablo Bay air and shallow rocky soils shape intensely structured Cabernet Sauvignon, Merlot and Chardonnay.',
            [(1990, 'Established as an American Viticultural Area (27 CFR § 9.123, effective 22 March 1990)')],
            [ECFR_MTV, TTB_LIST],
        ),
        'search': ['Mt. Veeder', 'Mount Veeder AVA', 'Mt Veeder Napa'],
    },
    'us-naches-heights': {
        'history': (
            'Naches Heights occupies a high volcanic andesite plateau northwest of Yakima in Yakima County, Washington, nested within Columbia Valley AVA. Established on 13 January 2012 (27 CFR § 9.222), windblown loess over volcanic bedrock at 1,200–2,100 feet favours Riesling, Syrah, Pinot Gris and Cabernet Franc.',
            [(2012, 'Established as an American Viticultural Area (27 CFR § 9.222, effective 13 January 2012)')],
            [ECFR_NCH, TTB_LIST],
        ),
        'search': ['Naches Heights', 'Naches Heights AVA', 'Naches Heights Washington'],
    },
    'us-niagara-escarpment': {
        'history': (
            'Niagara Escarpment follows the limestone ridge south of Lake Ontario across Niagara County in western New York State. Established on 11 October 2005 (27 CFR § 9.186), lake-moderated air currents across the escarpment slope support Riesling, Chardonnay, Pinot Noir, Cabernet Franc and ice wine.',
            [(2005, 'Established as an American Viticultural Area (27 CFR § 9.186, effective 11 October 2005)')],
            [ECFR_NGE, TTB_LIST],
        ),
        'search': ['Niagara Escarpment', 'Niagara Escarpment AVA', 'Niagara Escarpment New York'],
    },
    'us-north-coast': {
        'history': (
            'North Coast is California’s broad northern coastal macro-AVA spanning Napa, Sonoma, Mendocino, Lake, Marin and western Solano counties, encompassing 53 nested sub-AVAs. Established on 21 September 1983 (27 CFR § 9.30), Pacific marine cooling across coastal mountains supports Cabernet Sauvignon, Pinot Noir, Chardonnay, Sauvignon Blanc and Zinfandel.',
            [(1983, 'Established as an American Viticultural Area (27 CFR § 9.30, effective 21 September 1983)')],
            [ECFR_NCS, TTB_LIST],
        ),
        'search': ['North Coast', 'North Coast AVA', 'North Coast California'],
    },
    'us-north-fork-of-roanoke': {
        'history': (
            'North Fork of Roanoke covers elevated Appalachian valley slopes along the North Fork of the Roanoke River in Montgomery and Roanoke counties, southwestern Virginia. Established on 16 May 1983 (27 CFR § 9.65), limestone-and-shale ridges at 1,200–2,200 feet favour Cabernet Franc, Chardonnay, Vidal Blanc and Chambourcin.',
            [(1983, 'Established as an American Viticultural Area (27 CFR § 9.65, effective 16 May 1983)')],
            [ECFR_NFR, TTB_LIST],
        ),
        'search': ['North Fork of Roanoke', 'North Fork of Roanoke AVA'],
    },
    'us-north-yuba': {
        'history': (
            'North Yuba sits on steep volcanic and granitic slopes above the Yuba River in Yuba County, northern California, nested within Sierra Foothills AVA. Established on 30 August 1985 (27 CFR § 9.106), Sierra mountain elevation and rocky soils shape structured Cabernet Sauvignon, Syrah, Zinfandel and Sauvignon Blanc.',
            [(1985, 'Established as an American Viticultural Area (27 CFR § 9.106, effective 30 August 1985)')],
            [ECFR_NYB, TTB_LIST],
        ),
        'search': ['North Yuba', 'North Yuba AVA', 'North Yuba Sierra Foothills'],
    },
    'us-northern-neck-george-washington-birthplace': {
        'history': (
            'Northern Neck George Washington Birthplace covers the tidewater peninsula between the Potomac and Rappahannock rivers in eastern Virginia. Established on 21 April 1987 (27 CFR § 9.109), Chesapeake Bay and tidal river moderation extends the ripening season for Chardonnay, Vidal Blanc, Merlot, Cabernet Franc and Petit Verdot.',
            [(1987, 'Established as an American Viticultural Area (27 CFR § 9.109, effective 21 April 1987)')],
            [ECFR_NNG, TTB_LIST],
        ),
        'search': ['Northern Neck George Washington Birthplace', 'Northern Neck AVA'],
    },
    'us-northern-sonoma': {
        'history': (
            'Northern Sonoma encompasses the major northern and central winegrowing valleys of Sonoma County, California, nested within North Coast AVA and containing eight nested sub-AVAs. Established on 17 June 1985 (27 CFR § 9.70), it bridges cool Russian River fog and warm inland Alexander and Dry Creek valleys.',
            [(1985, 'Established as an American Viticultural Area (27 CFR § 9.70, effective 17 June 1985)')],
            [ECFR_NSN, TTB_LIST],
        ),
        'search': ['Northern Sonoma', 'Northern Sonoma AVA'],
    },
    'us-ohio-river-valley': {
        'history': (
            'Ohio River Valley stretches along the Ohio River watershed across southern Ohio, southern Indiana, northern Kentucky and western West Virginia, containing Kanawha River Valley AVA. Established on 7 September 1983 (27 CFR § 9.78), river-moderated limestone hills support Chambourcin, Vidal Blanc, Traminette, Cabernet Franc and Norton.',
            [(1983, 'Established as an American Viticultural Area (27 CFR § 9.78, effective 7 September 1983)')],
            [ECFR_ORV, TTB_LIST],
        ),
        'search': ['Ohio River Valley', 'Ohio River Valley AVA'],
    },
    'us-outer-coastal-plain': {
        'history': (
            'Outer Coastal Plain covers the sandy, maritime-moderated coastal plain of southern New Jersey, containing Cape May Peninsula AVA. Established on 12 March 2007 (27 CFR § 9.207), warm sandy soils and Atlantic–Delaware Bay moderation favour Cabernet Franc, Merlot, Chambourcin, Chardonnay and Albariño.',
            [(2007, 'Established as an American Viticultural Area (27 CFR § 9.207, effective 12 March 2007)')],
            [ECFR_OCP, TTB_LIST],
        ),
        'search': ['Outer Coastal Plain', 'Outer Coastal Plain AVA', 'Outer Coastal Plain New Jersey'],
    },
    'us-ozark-highlands': {
        'history': (
            'Ozark Highlands covers rolling plateau hills around St. James and Rolla in south-central Missouri, nested within Ozark Mountain AVA. Established on 30 September 1987 (27 CFR § 9.115), Italian-settled upland vineyards on gravelly soils favour Norton (Cynthiana), Vignoles, Chambourcin, Vidal Blanc and Concord.',
            [(1987, 'Established as an American Viticultural Area (27 CFR § 9.115, effective 30 September 1987)')],
            [ECFR_OZH, TTB_LIST],
        ),
        'search': ['Ozark Highlands', 'Ozark Highlands AVA', 'Ozark Highlands Missouri'],
    },
    'us-ozark-mountain': {
        'history': (
            'Ozark Mountain spans the elevated Ozark Plateau across southern Missouri, northwestern Arkansas and northeastern Oklahoma, encompassing five nested sub-AVAs. Established on 1 August 1986 (27 CFR § 9.108), limestone-and-chert hills support Norton (Cynthiana), Vignoles, Vidal Blanc, Chambourcin and Seyval Blanc.',
            [(1986, 'Established as an American Viticultural Area (27 CFR § 9.108, effective 1 August 1986)')],
            [ECFR_OZM, TTB_LIST],
        ),
        'search': ['Ozark Mountain', 'Ozark Mountain AVA'],
    },
    'us-pacheco-pass': {
        'history': (
            'Pacheco Pass sits along the Diablo Range corridor between Gilroy and Los Banos in Santa Clara and San Benito counties, California, nested within San Francisco Bay and Central Coast AVAs. Established on 11 April 1984 (27 CFR § 9.88), afternoon winds funnelled through the pass moderate warm inland temperatures for Cabernet Sauvignon, Merlot, Syrah and Chardonnay.',
            [(1984, 'Established as an American Viticultural Area (27 CFR § 9.88, effective 11 April 1984)')],
            [ECFR_PCP, TTB_LIST],
        ),
        'search': ['Pacheco Pass', 'Pacheco Pass AVA'],
    },
    'us-paicines': {
        'history': (
            'Paicines occupies a warm, dry alluvial valley south of Hollister in San Benito County, California, nested within San Benito and Central Coast AVAs. Established on 15 September 1982 (27 CFR § 9.39), afternoon breezes off Monterey Bay temper warm days for Cabernet Sauvignon, Merlot, Syrah, Zinfandel and Chardonnay.',
            [(1982, 'Established as an American Viticultural Area (27 CFR § 9.39, effective 15 September 1982)')],
            [ECFR_PAI, TTB_LIST],
        ),
        'search': ['Paicines', 'Paicines AVA', 'Paicines San Benito'],
    },
    'us-palos-verdes-peninsula': {
        'history': (
            'Palos Verdes Peninsula covers coastal marine terraces rising above the Pacific Ocean in southwestern Los Angeles County, California. Established on 19 July 2021 (27 CFR § 9.274), persistent ocean breezes and volcanic-influenced coastal soils shape balanced Pinot Noir, Chardonnay, Syrah and Cabernet Sauvignon.',
            [(2021, 'Established as an American Viticultural Area (27 CFR § 9.274, effective 19 July 2021)')],
            [ECFR_PVP, TTB_LIST],
        ),
        'search': ['Palos Verdes Peninsula', 'Palos Verdes Peninsula AVA'],
    },
    'us-paso-robles-estrella-district': {
        'history': (
            'Paso Robles Estrella District spans broad alluvial plains and rolling river terraces along the Estrella River in northern Paso Robles, San Luis Obispo County, California, nested within Paso Robles and Central Coast AVAs. Established on 10 November 2014 (27 CFR § 9.241), warm days and wide diurnal shifts favour Cabernet Sauvignon, Merlot, Syrah and Zinfandel.',
            [(2014, 'Established as an American Viticultural Area (27 CFR § 9.241, effective 10 November 2014)')],
            [ECFR_PRE, TTB_LIST],
        ),
        'search': ['Paso Robles Estrella District', 'Estrella District AVA'],
    },
    'us-paso-robles-geneseo-district': {
        'history': (
            'Paso Robles Geneseo District covers rolling calcareous hills and alluvial terraces in central-eastern Paso Robles, San Luis Obispo County, California, nested within Paso Robles and Central Coast AVAs. Established on 10 November 2014 (27 CFR § 9.242), warm ridges tempered by Templeton Gap breezes favour Cabernet Sauvignon, Zinfandel, Syrah and Merlot.',
            [(2014, 'Established as an American Viticultural Area (27 CFR § 9.242, effective 10 November 2014)')],
            [ECFR_PRG, TTB_LIST],
        ),
        'search': ['Paso Robles Geneseo District', 'Geneseo District AVA'],
    },
    'us-paso-robles-highlands-district': {
        'history': (
            'Paso Robles Highlands District occupies high, open plains and foothills at 1,160–2,086 feet in southeastern Paso Robles, San Luis Obispo County, California, nested within Paso Robles and Central Coast AVAs. Established on 10 November 2014 (27 CFR § 9.243), hot days and sharp continental night drops yield concentrated Cabernet Sauvignon, Syrah, Petite Sirah and Zinfandel.',
            [(2014, 'Established as an American Viticultural Area (27 CFR § 9.243, effective 10 November 2014)')],
            [ECFR_PRH, TTB_LIST],
        ),
        'search': ['Paso Robles Highlands District', 'Highlands District AVA Paso Robles'],
    },
    'us-paso-robles-willow-creek-district': {
        'history': (
            'Paso Robles Willow Creek District covers steep, calcareous Santa Lucia foothills in southwestern Paso Robles, San Luis Obispo County, California, nested within Paso Robles and Central Coast AVAs. Established on 10 November 2014 (27 CFR § 9.244), cool Pacific air through the Templeton Gap and chalky limestone soils favour Syrah, Grenache, Mourvèdre, Cabernet Sauvignon and Viognier.',
            [(2014, 'Established as an American Viticultural Area (27 CFR § 9.244, effective 10 November 2014)')],
            [ECFR_PRW, TTB_LIST],
        ),
        'search': ['Paso Robles Willow Creek District', 'Willow Creek District AVA'],
    },
    'us-paulsell-valley': {
        'history': (
            'Paulsell Valley occupies rolling Sierra foothill grazing land east of Oakdale in northeastern Stanislaus County, California. Established on 3 June 2022 (27 CFR § 9.285), warm inland summers and volcanic-alluvial clay loams favour Cabernet Sauvignon, Petite Sirah, Zinfandel and Syrah.',
            [(2022, 'Established as an American Viticultural Area (27 CFR § 9.285, effective 3 June 2022)')],
            [ECFR_PSV, TTB_LIST],
        ),
        'search': ['Paulsell Valley', 'Paulsell Valley AVA'],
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
    for rid, x in US5.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in US5.items():
        apply(rid, x)
    search_names()
    print(len(US5), 'regions')
