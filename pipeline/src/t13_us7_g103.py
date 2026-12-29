"""Tier 13, thirteenth list (United States 200 AVAs), group 103 (28 Dec 2026): US VII — 25 AVAs (2,073 curated total).

United States (25): Santa Clara Valley (CA), Santa Margarita Ranch (CA), Seiad Valley (CA),
Shawnee Hills (IL), Shenandoah Valley (VA/WV), Sierra Pelona Valley (CA), Sloughhouse (CA),
Snipes Mountain (WA), Solano County Green Valley (CA), Sonoma Mountain (CA), South Coast (CA),
Southeastern New England (CT/MA/RI), Southern Oregon (OR), Squaw Valley-Miramonte (CA),
St. Helena (CA), Suisun Valley (CA), Swan Creek (NC), Tehachapi Mountains (CA),
Templeton Gap District (CA), Texas Davis Mountains (TX), Texoma (TX), The Burn of Columbia Valley (WA),
The Hamptons, Long Island (NY), The Rocks District of Milton-Freewater (OR), Tip of the Mitt (MI).

Run after t13_us6_g102.py, before build_curated.py. Safe to run again: every value is set, not appended.
All TTB / eCFR 27 CFR Part 9 records cited here were read on 28 December 2026.
"""
import us_origin
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load
from t13_us1_g97 import S, ECFR, TTB_LIST, ECFR_425

ECFR_SCV = ECFR('9.126', 'Santa Clara Valley')
ECFR_SMR = ECFR('9.247', 'Santa Margarita Ranch')
ECFR_SVL = ECFR('9.148', 'Seiad Valley')
ECFR_SHH = ECFR('9.206', 'Shawnee Hills')
ECFR_SHV = ECFR('9.60', 'Shenandoah Valley')
ECFR_SPV = ECFR('9.218', 'Sierra Pelona Valley')
ECFR_SLH = ECFR('9.201', 'Sloughhouse')
ECFR_SNM = ECFR('9.213', 'Snipes Mountain')
ECFR_SGV = ECFR('9.44', 'Solano County Green Valley')
ECFR_SMN = ECFR('9.102', 'Sonoma Mountain')
ECFR_SOC = ECFR('9.104', 'South Coast')
ECFR_SNE = ECFR('9.72', 'Southeastern New England')
ECFR_SOR = ECFR('9.179', 'Southern Oregon')
ECFR_SQV = ECFR('9.251', 'Squaw Valley-Miramonte')
ECFR_STH = ECFR('9.149', 'St. Helena')
ECFR_SUV = ECFR('9.45', 'Suisun Valley')
ECFR_SWC = ECFR('9.211', 'Swan Creek')
ECFR_THM = ECFR('9.273', 'Tehachapi Mountains')
ECFR_TGD = ECFR('9.248', 'Templeton Gap District')
ECFR_TDM = ECFR('9.155', 'Texas Davis Mountains')
ECFR_TXM = ECFR('9.185', 'Texoma')
ECFR_BRN = ECFR('9.276', 'The Burn of Columbia Valley')
ECFR_HMP = ECFR('9.101', 'The Hamptons, Long Island')
ECFR_RKS = ECFR('9.249', 'The Rocks District of Milton-Freewater')
ECFR_TOM = ECFR('9.257', 'Tip of the Mitt')

US7 = {
    'us-santa-clara-valley': {
        'history': (
            'Santa Clara Valley stretches from southern San Francisco Bay through San Jose, Morgan Hill and Gilroy in Santa Clara, Alameda, San Mateo and San Benito counties, California, nested within San Francisco Bay and Central Coast AVAs. Established on 27 April 1989 (27 CFR § 9.126), bay breezes and gravelly alluvial fans sustain Cabernet Sauvignon, Zinfandel, Merlot, Syrah and Chardonnay.',
            [(1989, 'Established as an American Viticultural Area (27 CFR § 9.126, effective 27 April 1989)')],
            [ECFR_SCV, TTB_LIST],
        ),
        'search': ['Santa Clara Valley', 'Santa Clara Valley AVA'],
    },
    'us-santa-margarita-ranch': {
        'history': (
            'Santa Margarita Ranch occupies the southernmost, coolest basin of Paso Robles along the Santa Lucia Range in San Luis Obispo County, California, nested within Paso Robles and Central Coast AVAs. Established on 10 November 2014 (27 CFR § 9.247), ancient oyster-shell marine beds and Pacific breezes shape Cabernet Sauvignon, Merlot, Syrah and Sauvignon Blanc.',
            [(2014, 'Established as an American Viticultural Area (27 CFR § 9.247, effective 10 November 2014)')],
            [ECFR_SMR, TTB_LIST],
        ),
        'search': ['Santa Margarita Ranch', 'Santa Margarita Ranch AVA'],
    },
    'us-seiad-valley': {
        'history': (
            'Seiad Valley sits in a narrow, steep-walled Klamath River valley in northern Siskiyou County near the Oregon border, far northern California. Established on 20 June 1994 (27 CFR § 9.148), alluvial river benches at roughly 1,400 feet experience sharp mountain day-night temperature shifts.',
            [(1994, 'Established as an American Viticultural Area (27 CFR § 9.148, effective 20 June 1994)')],
            [ECFR_SVL, TTB_LIST],
        ),
        'search': ['Seiad Valley', 'Seiad Valley AVA'],
    },
    'us-shawnee-hills': {
        'history': (
            'Shawnee Hills spans unglaciated limestone and sandstone uplands between the Mississippi and Ohio rivers across eleven counties in southern Illinois. Established on 27 December 2006 (27 CFR § 9.206), elevated ridges with reliable air drainage favour Chambourcin, Norton, Vignoles, Chardonel and Seyval Blanc.',
            [(2006, 'Established as an American Viticultural Area (27 CFR § 9.206, effective 27 December 2006)')],
            [ECFR_SHH, TTB_LIST],
        ),
        'search': ['Shawnee Hills', 'Shawnee Hills AVA', 'Shawnee Hills Illinois'],
    },
    'us-shenandoah-valley': {
        'history': (
            'Shenandoah Valley runs between the Blue Ridge and Allegheny mountains across northwestern Virginia and eastern West Virginia. Established on 27 January 1983 (27 CFR § 9.60), rain-shadowed limestone ridges and lower humidity than the Piedmont favour Cabernet Franc, Petit Verdot, Chardonnay, Viognier and Riesling.',
            [(1983, 'Established as an American Viticultural Area (27 CFR § 9.60, effective 27 January 1983)')],
            [ECFR_SHV, TTB_LIST],
        ),
        'search': ['Shenandoah Valley', 'Shenandoah Valley AVA', 'Shenandoah Valley Virginia'],
    },
    'us-sierra-pelona-valley': {
        'history': (
            'Sierra Pelona Valley sits in a high mountain valley at 2,400–3,400 feet in the Sierra Pelona Mountains of northern Los Angeles County, California. Established on 23 August 2010 (27 CFR § 9.218), cooling mountain breezes and wide diurnal swings favour Syrah, Cabernet Sauvignon, Zinfandel and Viognier.',
            [(2010, 'Established as an American Viticultural Area (27 CFR § 9.218, effective 23 August 2010)')],
            [ECFR_SPV, TTB_LIST],
        ),
        'search': ['Sierra Pelona Valley', 'Sierra Pelona Valley AVA'],
    },
    'us-sloughhouse': {
        'history': (
            'Sloughhouse occupies rolling foothill terrain along the Cosumnes River in northeastern Lodi AVA, Sacramento County, California. Established on 16 August 2006 (27 CFR § 9.201), warm inland summers and rocky, gravelly soils produce ripe Cabernet Sauvignon, Zinfandel, Syrah and Petite Sirah.',
            [(2006, 'Established as an American Viticultural Area (27 CFR § 9.201, effective 16 August 2006)')],
            [ECFR_SLH, TTB_LIST],
        ),
        'search': ['Sloughhouse', 'Sloughhouse AVA', 'Sloughhouse Lodi'],
    },
    'us-snipes-mountain': {
        'history': (
            'Snipes Mountain covers a narrow, uplifted rocky anticline ridge rising above the Yakima Valley floor in Yakima County, Washington, nested within Yakima Valley and Columbia Valley AVAs. Established on 20 February 2009 (27 CFR § 9.213), ancient Columbia River cobble deposits and frost-free slopes favour Cabernet Sauvignon, Syrah, Merlot and Muscat.',
            [(2009, 'Established as an American Viticultural Area (27 CFR § 9.213, effective 20 February 2009)')],
            [ECFR_SNM, TTB_LIST],
        ),
        'search': ['Snipes Mountain', 'Snipes Mountain AVA', 'Snipes Mountain Washington'],
    },
    'us-solano-county-green-valley': {
        'history': (
            'Solano County Green Valley lies in a cool marine-gap valley just east of Napa Valley in southwestern Solano County, California, nested within North Coast AVA. Established on 28 January 1983 (27 CFR § 9.44), coastal fog and breezes off San Pablo Bay favour Pinot Noir, Chardonnay, Cabernet Sauvignon and Syrah.',
            [(1983, 'Established as an American Viticultural Area (27 CFR § 9.44, effective 28 January 1983)')],
            [ECFR_SGV, TTB_LIST],
        ),
        'search': ['Solano County Green Valley', 'Green Valley Solano AVA'],
    },
    'us-sonoma-mountain': {
        'history': (
            'Sonoma Mountain covers the cool, northeast-facing volcanic slopes of Sonoma Mountain rising above Sonoma Valley in Sonoma County, California, nested within Sonoma Valley and North Coast AVAs. Established on 22 February 1985 (27 CFR § 9.102), morning sun and afternoon Petaluma Gap cooling shape Cabernet Sauvignon, Pinot Noir, Chardonnay and Zinfandel.',
            [(1985, 'Established as an American Viticultural Area (27 CFR § 9.102, effective 22 February 1985)')],
            [ECFR_SMN, TTB_LIST],
        ),
        'search': ['Sonoma Mountain', 'Sonoma Mountain AVA', 'Sonoma Mountain Sonoma'],
    },
    'us-south-coast': {
        'history': (
            'South Coast spans coastal-influenced valleys and foothills across Los Angeles, Orange, Riverside, San Bernardino and San Diego counties in Southern California, containing four nested sub-AVAs. Established on 23 December 1985 (27 CFR § 9.104), Pacific marine air through coastal gaps tempers warm summers for Syrah, Cabernet Sauvignon, Sangiovese and Viognier.',
            [(1985, 'Established as an American Viticultural Area (27 CFR § 9.104, effective 23 December 1985)')],
            [ECFR_SOC, TTB_LIST],
        ),
        'search': ['South Coast', 'South Coast AVA', 'South Coast California'],
    },
    'us-southeastern-new-england': {
        'history': (
            'Southeastern New England follows the Atlantic coastal strip across southeastern Connecticut, Rhode Island and southeastern Massachusetts (including Martha’s Vineyard). Established on 27 April 1984 (27 CFR § 9.72), Gulf Stream and Long Island Sound moderation extends the autumn harvest for Chardonnay, Cabernet Franc, Pinot Gris and Vidal Blanc.',
            [(1984, 'Established as an American Viticultural Area (27 CFR § 9.72, effective 27 April 1984)')],
            [ECFR_SNE, TTB_LIST],
        ),
        'search': ['Southeastern New England', 'Southeastern New England AVA'],
    },
    'us-southern-oregon': {
        'history': (
            'Southern Oregon unites the Umpqua Valley and Rogue Valley watersheds across southwestern Oregon, containing five nested sub-AVAs. Established on 8 December 2004 (27 CFR § 9.179), rugged mountain valleys span cool coastal-gap Pinot Noir to warm inland Syrah, Tempranillo, Merlot and Cabernet Sauvignon.',
            [(2004, 'Established as an American Viticultural Area (27 CFR § 9.179, effective 8 December 2004)')],
            [ECFR_SOR, TTB_LIST],
        ),
        'search': ['Southern Oregon', 'Southern Oregon AVA'],
    },
    'us-squaw-valley-miramonte': {
        'history': (
            'Squaw Valley-Miramonte covers granitic Sierra Nevada foothill slopes at 1,500–3,500 feet east of Fresno in eastern Fresno County, California. Established on 8 September 2015 (27 CFR § 9.251), mountain elevation above Central Valley heat supports Cabernet Sauvignon, Zinfandel, Syrah and Barbera.',
            [(2015, 'Established as an American Viticultural Area (27 CFR § 9.251, effective 8 September 2015)')],
            [ECFR_SQV, TTB_LIST],
        ),
        'search': ['Squaw Valley-Miramonte', 'Squaw Valley Miramonte AVA'],
    },
    'us-st-helena': {
        'history': (
            'St. Helena occupies the narrow waist of the Napa Valley floor and flanking benches around St. Helena in Napa County, California, nested within Napa Valley and North Coast AVAs. Established on 11 October 1995 (27 CFR § 9.149), warm, heat-retaining gravelly alluvial fans produce concentrated Cabernet Sauvignon, Cabernet Franc, Zinfandel and Sauvignon Blanc.',
            [(1995, 'Established as an American Viticultural Area (27 CFR § 9.149, effective 11 October 1995)')],
            [ECFR_STH, TTB_LIST],
        ),
        'search': ['St. Helena', 'St Helena AVA', 'Saint Helena Napa'],
    },
    'us-suisun-valley': {
        'history': (
            'Suisun Valley occupies a sheltered coastal-gap valley immediately southeast of Napa Valley in Solano County, California, nested within North Coast AVA. Established on 27 December 1982 (27 CFR § 9.45), warm sunny days cooled by afternoon Suisun Bay breezes favour Petite Sirah, Cabernet Sauvignon, Merlot, Syrah and Sauvignon Blanc.',
            [(1982, 'Established as an American Viticultural Area (27 CFR § 9.45, effective 27 December 1982)')],
            [ECFR_SUV, TTB_LIST],
        ),
        'search': ['Suisun Valley', 'Suisun Valley AVA', 'Suisun Valley Solano'],
    },
    'us-swan-creek': {
        'history': (
            'Swan Creek covers rolling foothills of the Brushy Mountains across Yadkin, Wilkes and Iredell counties in western North Carolina, nested within Yadkin Valley AVA. Established on 27 May 2008 (27 CFR § 9.211), cool mountain-breeze evenings and mineral-rich Piedmont soils favour Cabernet Franc, Merlot, Chardonnay and Viognier.',
            [(2008, 'Established as an American Viticultural Area (27 CFR § 9.211, effective 27 May 2008)')],
            [ECFR_SWC, TTB_LIST],
        ),
        'search': ['Swan Creek', 'Swan Creek AVA', 'Swan Creek North Carolina'],
    },
    'us-tehachapi-mountains': {
        'history': (
            'Tehachapi Mountains occupies high mountain basins and granitic slopes between 3,600 and 5,400 feet in southeastern Kern County, California. Established on 21 December 2020 (27 CFR § 9.273), high altitude and persistent mountain-pass winds produce structured Syrah, Cabernet Sauvignon, Zinfandel and Primitivo.',
            [(2020, 'Established as an American Viticultural Area (27 CFR § 9.273, effective 21 December 2020)')],
            [ECFR_THM, TTB_LIST],
        ),
        'search': ['Tehachapi Mountains', 'Tehachapi Mountains AVA'],
    },
    'us-templeton-gap-district': {
        'history': (
            'Templeton Gap District sits directly in the path of Pacific marine air pouring through the Templeton Gap in southwestern Paso Robles, San Luis Obispo County, California, nested within Paso Robles and Central Coast AVAs. Established on 10 November 2014 (27 CFR § 9.248), afternoon winds and calcareous hillside soils shape balanced Zinfandel, Syrah, Cabernet Sauvignon and Grenache.',
            [(2014, 'Established as an American Viticultural Area (27 CFR § 9.248, effective 10 November 2014)')],
            [ECFR_TGD, TTB_LIST],
        ),
        'search': ['Templeton Gap District', 'Templeton Gap AVA', 'Templeton Gap Paso Robles'],
    },
    'us-texas-davis-mountains': {
        'history': (
            'Texas Davis Mountains spans high-altitude volcanic mountain basins at 4,500–8,300 feet in Jeff Davis County, far West Texas. Established on 11 March 1998 (27 CFR § 9.155), cool mountain nights and higher rainfall than the surrounding Chihuahuan Desert favour Cabernet Sauvignon, Tempranillo, Syrah and Sauvignon Blanc.',
            [(1998, 'Established as an American Viticultural Area (27 CFR § 9.155, effective 11 March 1998)')],
            [ECFR_TDM, TTB_LIST],
        ),
        'search': ['Texas Davis Mountains', 'Texas Davis Mountains AVA', 'Davis Mountains Texas'],
    },
    'us-texoma': {
        'history': (
            'Texoma covers rolling sandy-loam hills south of the Red River and Lake Texoma across four counties in north-central Texas. Established on 7 December 2005 (27 CFR § 9.185), home to historic grape breeder T.V. Munson’s work, plantings centre on Tempranillo, Cabernet Sauvignon, Blanc du Bois and Black Spanish.',
            [(2005, 'Established as an American Viticultural Area (27 CFR § 9.185, effective 7 December 2005)')],
            [ECFR_TXM, TTB_LIST],
        ),
        'search': ['Texoma', 'Texoma AVA', 'Texoma Texas'],
    },
    'us-the-burn-of-columbia-valley': {
        'history': (
            'The Burn of Columbia Valley covers gentle south-facing basalt benches along the Columbia River in Klickitat County, south-central Washington, nested within Columbia Valley AVA. Established on 19 July 2021 (27 CFR § 9.276), long sunny seasons and deep windblown loess over basalt favour Cabernet Sauvignon, Merlot, Syrah and Chardonnay.',
            [(2021, 'Established as an American Viticultural Area (27 CFR § 9.276, effective 19 July 2021)')],
            [ECFR_BRN, TTB_LIST],
        ),
        'search': ['The Burn of Columbia Valley', 'The Burn AVA', 'The Burn Washington'],
    },
    'us-the-hamptons-long-island': {
        'history': (
            'The Hamptons, Long Island occupies the South Fork of Long Island in Suffolk County, New York, nested within Long Island AVA. Established on 16 May 1985 (27 CFR § 9.101), Atlantic Ocean and Peconic Bay breezes moderate summer heat for crisp Chardonnay, Sauvignon Blanc, Merlot and Cabernet Franc.',
            [(1985, 'Established as an American Viticultural Area (27 CFR § 9.101, effective 16 May 1985)')],
            [ECFR_HMP, TTB_LIST],
        ),
        'search': ['The Hamptons, Long Island', 'The Hamptons AVA', 'Hamptons Long Island'],
    },
    'us-the-rocks-district-of-milton-freewater': {
        'history': (
            'The Rocks District of Milton-Freewater covers an ancient basalt-cobble alluvial fan of the Walla Walla River in Umatilla County, northeastern Oregon, nested within Walla Walla Valley and Columbia Valley AVAs. Established on 11 March 2015 (27 CFR § 9.249), heat-retaining basalt cobbles shape savoury, earthy Syrah, Grenache and Cabernet Sauvignon.',
            [(2015, 'Established as an American Viticultural Area (27 CFR § 9.249, effective 11 March 2015)')],
            [ECFR_RKS, TTB_LIST],
        ),
        'search': ['The Rocks District of Milton-Freewater', 'Rocks District AVA', 'Milton-Freewater'],
    },
    'us-tip-of-the-mitt': {
        'history': (
            'Tip of the Mitt spans the northern tip of Michigan’s Lower Peninsula bordered by Lakes Michigan and Huron across six northern counties. Established on 22 August 2016 (27 CFR § 9.257), Great Lakes moderation and short northern summers centre on cold-hardy Marquette, Frontenac, La Crescent, Brianna and Riesling.',
            [(2016, 'Established as an American Viticultural Area (27 CFR § 9.257, effective 22 August 2016)')],
            [ECFR_TOM, TTB_LIST],
        ),
        'search': ['Tip of the Mitt', 'Tip of the Mitt AVA', 'Tip of the Mitt Michigan'],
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
    for rid, x in US7.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in US7.items():
        apply(rid, x)
    search_names()
    print(len(US7), 'regions')
