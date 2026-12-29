"""Tier 13, thirteenth list (United States 200 AVAs), group 100 (28 Dec 2026): US IV — 25 AVAs (1,998 curated total).

United States (25): Lake Wisconsin (WI), Lamorinda (CA), Lancaster Valley (PA), Lehigh Valley (PA),
Leona Valley (CA), Lewis-Clark Valley (ID/WA), Lime Kiln Valley (CA), Linganore (MD),
Loess Hills District (IA/MO), Long Valley-Lake County (CA), Loramie Creek (OH), Lower Long Tom (OR),
Madera (CA), Malibu Coast (CA), Malibu-Newton Canyon (CA), Manton Valley (CA), Martha's Vineyard (MA),
McDowell Valley (CA), McMinnville (OR), Mendocino (CA), Merritt Island (CA), Mesilla Valley (NM/TX),
Middle Rio Grande Valley (NM), Middleburg Virginia (VA), Mimbres Valley (NM).

Run after t13_us3_g99.py, before build_curated.py. Safe to run again: every value is set, not appended.
All TTB / eCFR 27 CFR Part 9 records cited here were read on 28 December 2026.
"""
import us_origin
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load
from t13_us1_g97 import S, ECFR, TTB_LIST, ECFR_425

ECFR_LKW = ECFR('9.146', 'Lake Wisconsin')
ECFR_LAM = ECFR('9.254', 'Lamorinda')
ECFR_LNV = ECFR('9.41', 'Lancaster Valley')
ECFR_LHV = ECFR('9.210', 'Lehigh Valley')
ECFR_LEO = ECFR('9.212', 'Leona Valley')
ECFR_LCV = ECFR('9.256', 'Lewis-Clark Valley')
ECFR_LKV = ECFR('9.27', 'Lime Kiln Valley')
ECFR_LNG = ECFR('9.63', 'Linganore')
ECFR_LHD = ECFR('9.255', 'Loess Hills District')
ECFR_LVL = ECFR('9.289', 'Long Valley-Lake County')
ECFR_LRC = ECFR('9.62', 'Loramie Creek')
ECFR_LLT = ECFR('9.281', 'Lower Long Tom')
ECFR_MAD = ECFR('9.92', 'Madera')
ECFR_MLC = ECFR('9.235', 'Malibu Coast')
ECFR_MNC = ECFR('9.152', 'Malibu-Newton Canyon')
ECFR_MTV = ECFR('9.236', 'Manton Valley')
ECFR_MVY = ECFR('9.73', "Martha's Vineyard")
ECFR_MCD = ECFR('9.36', 'McDowell Valley')
ECFR_MCM = ECFR('9.181', 'McMinnville')
ECFR_MND = ECFR('9.93', 'Mendocino')
ECFR_MRI = ECFR('9.68', 'Merritt Island')
ECFR_MSV = ECFR('9.100', 'Mesilla Valley')
ECFR_MRG = ECFR('9.119', 'Middle Rio Grande Valley')
ECFR_MBV = ECFR('9.225', 'Middleburg Virginia')
ECFR_MMV = ECFR('9.103', 'Mimbres Valley')

US4 = {
    'us-lake-wisconsin': {
        'history': (
            'Lake Wisconsin sits on glacial river bluffs along the Wisconsin River and Lake Wisconsin in Columbia and Dane counties, south-central Wisconsin. Established on 5 January 1994 (27 CFR § 9.146), river-valley air drainage and lake moderation extend the season for cold-hardy Maréchal Foch, Marquette, La Crescent and Riesling.',
            [(1994, 'Established as an American Viticultural Area (27 CFR § 9.146, effective 5 January 1994)')],
            [ECFR_LKW, TTB_LIST],
        ),
        'search': ['Lake Wisconsin', 'Lake Wisconsin AVA'],
    },
    'us-lamorinda': {
        'history': (
            'Lamorinda covers residential-fringed oak-woodland hills around Lafayette, Moraga and Orinda east of the Berkeley Hills in Contra Costa County, California, nested within San Francisco Bay and Central Coast AVAs. Established on 25 March 2016 (27 CFR § 9.254), sheltered hillside slopes support Cabernet Sauvignon, Merlot, Syrah and Chardonnay.',
            [(2016, 'Established as an American Viticultural Area (27 CFR § 9.254, effective 25 March 2016)')],
            [ECFR_LAM, TTB_LIST],
        ),
        'search': ['Lamorinda', 'Lamorinda AVA', 'Lamorinda California'],
    },
    'us-lancaster-valley': {
        'history': (
            'Lancaster Valley spans fertile limestone-valley farmland across Lancaster and Chester counties in southeastern Pennsylvania. Established on 12 May 1982 (27 CFR § 9.41), moderate Mid-Atlantic summers and rolling limestone slopes support Chardonnay, Cabernet Franc, Chambourcin and Vidal Blanc.',
            [(1982, 'Established as an American Viticultural Area (27 CFR § 9.41, effective 12 May 1982)')],
            [ECFR_LNV, TTB_LIST],
        ),
        'search': ['Lancaster Valley', 'Lancaster Valley AVA', 'Lancaster Valley Pennsylvania'],
    },
    'us-lehigh-valley': {
        'history': (
            'Lehigh Valley covers rolling hills and limestone-and-shale ridges across Lehigh, Northampton, Berks, Schuylkill, Carbon and Monroe counties in eastern Pennsylvania. Established on 11 March 2008 (27 CFR § 9.210), elevated valley slopes favour Chambourcin, Cabernet Franc, Vidal Blanc, Grüner Veltliner and Riesling.',
            [(2008, 'Established as an American Viticultural Area (27 CFR § 9.210, effective 11 March 2008)')],
            [ECFR_LHV, TTB_LIST],
        ),
        'search': ['Lehigh Valley', 'Lehigh Valley AVA', 'Lehigh Valley Pennsylvania'],
    },
    'us-leona-valley': {
        'history': (
            'Leona Valley sits in an elevated San Andreas Fault valley at 2,800–3,700 feet in northern Los Angeles County, California. Established on 28 November 2008 (27 CFR § 9.212), mountain elevation and sharp desert-edge diurnal swings shape structured Syrah, Cabernet Sauvignon, Zinfandel and Viognier.',
            [(2008, 'Established as an American Viticultural Area (27 CFR § 9.212, effective 28 November 2008)')],
            [ECFR_LEO, TTB_LIST],
        ),
        'search': ['Leona Valley', 'Leona Valley AVA', 'Leona Valley California'],
    },
    'us-lewis-clark-valley': {
        'history': (
            'Lewis-Clark Valley occupies deep, warm river canyons at the confluence of the Snake and Clearwater rivers across Nez Perce, Lewis, Clearwater and Latah counties in northern Idaho and Asotin, Garfield and Whitman counties in southeastern Washington. Established on 20 May 2016 (27 CFR § 9.256), low-elevation canyon benches favour Syrah, Cabernet Sauvignon, Merlot and Riesling.',
            [(2016, 'Established as an American Viticultural Area (27 CFR § 9.256, effective 20 May 2016)')],
            [ECFR_LCV, TTB_LIST],
        ),
        'search': ['Lewis-Clark Valley', 'Lewis Clark Valley AVA'],
    },
    'us-lime-kiln-valley': {
        'history': (
            'Lime Kiln Valley occupies a small limestone-and-dolomite pocket in the Gabilan Mountains of San Benito County, California, nested within Cienega Valley, San Benito and Central Coast AVAs. Established on 6 July 1982 (27 CFR § 9.27), mineral-rich soils and cool coastal breezes favour Zinfandel, Mourvèdre, Cabernet Sauvignon and Pinot Noir.',
            [(1982, 'Established as an American Viticultural Area (27 CFR § 9.27, effective 6 July 1982)')],
            [ECFR_LKV, TTB_LIST],
        ),
        'search': ['Lime Kiln Valley', 'Lime Kiln Valley AVA', 'Lime Kiln San Benito'],
    },
    'us-linganore': {
        'history': (
            'Linganore spans rolling Piedmont hills across Frederick and Carroll counties east of Frederick in central Maryland. Established on 18 August 1983 (27 CFR § 9.63), slate-and-schist slopes with reliable air drainage support Cabernet Franc, Chambourcin, Albariño, Chardonnay and Vidal Blanc.',
            [(1983, 'Established as an American Viticultural Area (27 CFR § 9.63, effective 18 August 1983)')],
            [ECFR_LNG, TTB_LIST],
        ),
        'search': ['Linganore', 'Linganore AVA', 'Linganore Maryland'],
    },
    'us-loess-hills-district': {
        'history': (
            'Loess Hills District stretches along windblown silt bluffs east of the Missouri River across western Iowa and northwestern Missouri. Established on 3 March 2016 (27 CFR § 9.255), deep well-drained loess soils and hillside air drainage suit cold-hardy Marquette, Frontenac, Brianna, Edelweiss and La Crescent.',
            [(2016, 'Established as an American Viticultural Area (27 CFR § 9.255, effective 3 March 2016)')],
            [ECFR_LHD, TTB_LIST],
        ),
        'search': ['Loess Hills District', 'Loess Hills District AVA', 'Loess Hills Iowa'],
    },
    'us-long-valley-lake-county': {
        'history': (
            'Long Valley-Lake County occupies a narrow northwest-trending valley east of Clear Lake in Lake County, California. Established on 5 July 2023 (27 CFR § 9.289), alluvial valley floors and flanking volcanic benches at roughly 1,300 feet favour Cabernet Sauvignon, Petite Sirah, Syrah and Sauvignon Blanc.',
            [(2023, 'Established as an American Viticultural Area (27 CFR § 9.289, effective 5 July 2023)')],
            [ECFR_LVL, TTB_LIST],
        ),
        'search': ['Long Valley-Lake County', 'Long Valley AVA', 'Long Valley Lake County'],
    },
    'us-loramie-creek': {
        'history': (
            'Loramie Creek lies along Loramie Creek in Shelby County, west-central Ohio. Established on 27 December 1982 (27 CFR § 9.62), gently rolling glacial-till farmland supports cold-hardy French-American and American hybrid grapes including Chambourcin, Seyval Blanc and Vidal Blanc.',
            [(1982, 'Established as an American Viticultural Area (27 CFR § 9.62, effective 27 December 1982)')],
            [ECFR_LRC, TTB_LIST],
        ),
        'search': ['Loramie Creek', 'Loramie Creek AVA', 'Loramie Creek Ohio'],
    },
    'us-lower-long-tom': {
        'history': (
            'Lower Long Tom covers rolling marine-sediment hills along the Long Tom River in Benton and Lane counties in the southern Willamette Valley, Oregon, nested within Willamette Valley AVA. Established on 10 December 2021 (27 CFR § 9.281), rain-shadowed Coast Range slopes produce Pinot Noir, Pinot Gris and Chardonnay.',
            [(2021, 'Established as an American Viticultural Area (27 CFR § 9.281, effective 10 December 2021)')],
            [ECFR_LLT, TTB_LIST],
        ),
        'search': ['Lower Long Tom', 'Lower Long Tom AVA', 'Lower Long Tom Oregon'],
    },
    'us-madera': {
        'history': (
            'Madera spans broad alluvial plains between the Fresno and San Joaquin rivers across Madera and Fresno counties in California’s Central Valley. Established on 7 January 1985 (27 CFR § 9.92), long hot summers yield ripe Zinfandel, Cabernet Sauvignon, Ruby Cabernet, French Colombard and fortified dessert wines.',
            [(1985, 'Established as an American Viticultural Area (27 CFR § 9.92, effective 7 January 1985)')],
            [ECFR_MAD, TTB_LIST],
        ),
        'search': ['Madera', 'Madera AVA', 'Madera California'],
    },
    'us-malibu-coast': {
        'history': (
            'Malibu Coast runs along the Santa Monica Mountains overlooking the Pacific Ocean across western Los Angeles and southeastern Ventura counties, California, containing Malibu-Newton Canyon and Saddle Rock-Malibu AVAs. Established on 18 August 2014 (27 CFR § 9.235), coastal canyon breezes temper mountain sunshine for Cabernet Sauvignon, Syrah, Merlot and Chardonnay.',
            [(2014, 'Established as an American Viticultural Area (27 CFR § 9.235, effective 18 August 2014)')],
            [ECFR_MLC, TTB_LIST],
        ),
        'search': ['Malibu Coast', 'Malibu Coast AVA', 'Malibu California'],
    },
    'us-malibu-newton-canyon': {
        'history': (
            'Malibu-Newton Canyon occupies a compact, south-facing coastal-mountain bowl in the Santa Monica Mountains of western Los Angeles County, California, nested within Malibu Coast AVA. Established on 13 June 1996 (27 CFR § 9.152), marine air funnelling up the canyon balances warm sunshine for Cabernet Sauvignon, Merlot, Syrah and Chardonnay.',
            [(1996, 'Established as an American Viticultural Area (27 CFR § 9.152, effective 13 June 1996)')],
            [ECFR_MNC, TTB_LIST],
        ),
        'search': ['Malibu-Newton Canyon', 'Malibu Newton Canyon AVA'],
    },
    'us-manton-valley': {
        'history': (
            'Manton Valley sits on volcanic ridges between 2,000 and 3,500 feet on the southwestern flank of Mount Lassen across Shasta and Tehama counties in northern California. Established on 2 September 2014 (27 CFR § 9.236), high elevation and volcanic loams favour Cabernet Sauvignon, Zinfandel, Syrah and Viognier.',
            [(2014, 'Established as an American Viticultural Area (27 CFR § 9.236, effective 2 September 2014)')],
            [ECFR_MTV, TTB_LIST],
        ),
        'search': ['Manton Valley', 'Manton Valley AVA', 'Manton Valley California'],
    },
    'us-marthas-vineyard': {
        'history': (
            'Martha’s Vineyard covers the island of Martha’s Vineyard off the southern coast of Cape Cod in Dukes County, Massachusetts, nested within Southeastern New England AVA. Established on 3 January 1985 (27 CFR § 9.73), Atlantic maritime moderation extends the season for Chardonnay, Cabernet Sauvignon, Merlot and Pinot Noir.',
            [(1985, 'Established as an American Viticultural Area (27 CFR § 9.73, effective 3 January 1985)')],
            [ECFR_MVY, TTB_LIST],
        ),
        'search': ["Martha's Vineyard", 'Marthas Vineyard AVA'],
    },
    'us-mcdowell-valley': {
        'history': (
            'McDowell Valley occupies a high, warm mountain-rimmed basin east of Hopland in southeastern Mendocino County, California, nested within Mendocino and North Coast AVAs. Established on 4 January 1982 (27 CFR § 9.36), historic dry-farmed vineyards on gravelly alluvial soils favour Syrah, Grenache, Petite Sirah and Viognier.',
            [(1982, 'Established as an American Viticultural Area (27 CFR § 9.36, effective 4 January 1982)')],
            [ECFR_MCD, TTB_LIST],
        ),
        'search': ['McDowell Valley', 'McDowell Valley AVA', 'McDowell Valley Mendocino'],
    },
    'us-mcminnville': {
        'history': (
            'McMinnville occupies Coast Range foothills west and southwest of McMinnville in Yamhill and Polk counties, Oregon, nested within Willamette Valley AVA. Established on 21 March 2005 (27 CFR § 9.181), shallow uplifted marine-sediment and basalt soils exposed to cool Van Duzer Corridor winds shape structured Pinot Noir and crisp Chardonnay.',
            [(2005, 'Established as an American Viticultural Area (27 CFR § 9.181, effective 21 March 2005)')],
            [ECFR_MCM, TTB_LIST],
        ),
        'search': ['McMinnville', 'McMinnville AVA', 'McMinnville Oregon'],
    },
    'us-mendocino': {
        'history': (
            'Mendocino encompasses the main interior and coastal-valley grape-growing basins of Mendocino County, California, nested within North Coast AVA and containing seven nested sub-AVAs. Established on 16 July 1984 (27 CFR § 9.93), diverse coastal and inland valleys produce Pinot Noir, Chardonnay, Zinfandel, Cabernet Sauvignon and Petite Sirah.',
            [(1984, 'Established as an American Viticultural Area (27 CFR § 9.93, effective 16 July 1984)')],
            [ECFR_MND, TTB_LIST],
        ),
        'search': ['Mendocino', 'Mendocino AVA', 'Mendocino County'],
    },
    'us-merritt-island': {
        'history': (
            'Merritt Island sits on a low alluvial island bounded by the Sacramento River and Elk Slough in Yolo County, California, nested within Clarksburg AVA. Established on 16 June 1983 (27 CFR § 9.68), cool Delta winds and deep river-silt soils favour Chenin Blanc, Chardonnay, Petite Sirah and Pinot Grigio.',
            [(1983, 'Established as an American Viticultural Area (27 CFR § 9.68, effective 16 June 1983)')],
            [ECFR_MRI, TTB_LIST],
        ),
        'search': ['Merritt Island', 'Merritt Island AVA', 'Merritt Island Clarksburg'],
    },
    'us-mesilla-valley': {
        'history': (
            'Mesilla Valley follows the Rio Grande floodplain around Las Cruces in Doña Ana County, southern New Mexico, extending into El Paso County, Texas. Established on 14 February 1985 (27 CFR § 9.100), high-desert sunshine at roughly 3,900 feet and cool desert nights favour Cabernet Sauvignon, Syrah, Tempranillo, Malbec and Chenin Blanc.',
            [(1985, 'Established as an American Viticultural Area (27 CFR § 9.100, effective 14 February 1985)')],
            [ECFR_MSV, TTB_LIST],
        ),
        'search': ['Mesilla Valley', 'Mesilla Valley AVA', 'Mesilla Valley New Mexico'],
    },
    'us-middle-rio-grande-valley': {
        'history': (
            'Middle Rio Grande Valley stretches along the Rio Grande corridor around Albuquerque and Socorro in central New Mexico. Established on 3 March 1988 (27 CFR § 9.119), high-altitude desert benches between 4,600 and 5,200 feet support Chardonnay, Pinot Noir for sparkling wines, Cabernet Sauvignon, Syrah and Mission.',
            [(1988, 'Established as an American Viticultural Area (27 CFR § 9.119, effective 3 March 1988)')],
            [ECFR_MRG, TTB_LIST],
        ),
        'search': ['Middle Rio Grande Valley', 'Middle Rio Grande Valley AVA', 'Middle Rio Grande New Mexico'],
    },
    'us-middleburg-virginia': {
        'history': (
            'Middleburg Virginia spans rolling Piedmont hills between the Blue Ridge and Bull Run mountains across Loudoun and Fauquier counties in northern Virginia. Established on 13 September 2012 (27 CFR § 9.225), well-drained granitic-and-greenstone slopes favour Cabernet Franc, Petit Verdot, Viognier, Chardonnay and Petit Manseng.',
            [(2012, 'Established as an American Viticultural Area (27 CFR § 9.225, effective 13 September 2012)')],
            [ECFR_MBV, TTB_LIST],
        ),
        'search': ['Middleburg Virginia', 'Middleburg Virginia AVA', 'Middleburg VA'],
    },
    'us-mimbres-valley': {
        'history': (
            'Mimbres Valley occupies a high-desert basin around Deming in Luna and Grant counties, southwestern New Mexico. Established on 21 November 1985 (27 CFR § 9.103), arid sunshine at roughly 4,300 feet and wide diurnal shifts produce Cabernet Sauvignon, Syrah, Riesling, Chardonnay and sparkling-wine base.',
            [(1985, 'Established as an American Viticultural Area (27 CFR § 9.103, effective 21 November 1985)')],
            [ECFR_MMV, TTB_LIST],
        ),
        'search': ['Mimbres Valley', 'Mimbres Valley AVA', 'Mimbres Valley New Mexico'],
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
    for rid, x in US4.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in US4.items():
        apply(rid, x)
    search_names()
    print(len(US4), 'regions')
