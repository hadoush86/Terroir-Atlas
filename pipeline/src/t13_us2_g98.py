"""Tier 13, thirteenth list (United States 200 AVAs), group 98 (28 Dec 2026): US II — 25 AVAs (1,948 curated total).

United States (25): Cienega Valley (CA), Clarksburg (CA), Clear Lake (CA), Clements Hills (CA),
Cole Ranch (CA), Comptche (CA), Contra Costa (CA), Cosumnes River (CA), Covelo (CA),
Crest of the Blue Ridge Henderson County (NC), Creston District (CA), Crystal Springs of Napa Valley (CA),
Cucamonga Valley (CA), Cumberland Valley (MD/PA), Dahlonega Plateau (GA), Diablo Grande (CA),
Dos Rios (CA), Dunnigan Hills (CA), Eagle Foothills (ID), Eagle Peak Mendocino County (CA),
Eastern Connecticut Highlands (CT), El Dorado (CA), El Pomar District (CA), Elkton Oregon (OR),
Escondido Valley (TX).

Run after t13_us1_g97.py, before build_curated.py. Safe to run again: every value is set, not appended.
All TTB / eCFR 27 CFR Part 9 records cited here were read on 28 December 2026.
"""
import us_origin
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load
from t13_us1_g97 import S, ECFR, TTB_LIST, ECFR_425

ECFR_PART9 = S(
    'https://www.ecfr.gov/current/title-27/chapter-I/subchapter-A/part-9',
    '27 CFR part 9, American Viticultural Areas',
    'Alcohol and Tobacco Tax and Trade Bureau (TTB), Electronic Code of Federal Regulations'
)

ECFR_CNV = ECFR('9.38', 'Cienega Valley')
ECFR_CLK = ECFR('9.95', 'Clarksburg')
ECFR_CLL = ECFR('9.99', 'Clear Lake')
ECFR_CLH = ECFR('9.197', 'Clements Hills')
ECFR_CLR = ECFR('9.42', 'Cole Ranch')
ECFR_CMP = ECFR_PART9
ECFR_CCO = ECFR('9.291', 'Contra Costa')
ECFR_CSR = ECFR('9.198', 'Cosumnes River')
ECFR_COV = ECFR('9.187', 'Covelo')
ECFR_CBR = ECFR('9.266', 'Crest of the Blue Ridge Henderson County')
ECFR_CRD = ECFR('9.239', 'Creston District')
ECFR_CSN = ECFR('9.296', 'Crystal Springs of Napa Valley')
ECFR_CUC = ECFR('9.150', 'Cucamonga Valley')
ECFR_CMB = ECFR('9.105', 'Cumberland Valley')
ECFR_DHP = ECFR('9.263', 'Dahlonega Plateau')
ECFR_DBG = ECFR('9.156', 'Diablo Grande')
ECFR_DSR = ECFR('9.175', 'Dos Rios')
ECFR_DNH = ECFR('9.145', 'Dunnigan Hills')
ECFR_EGF = ECFR('9.252', 'Eagle Foothills')
ECFR_EGP = ECFR('9.237', 'Eagle Peak Mendocino County')
ECFR_ECH = ECFR('9.267', 'Eastern Connecticut Highlands')
ECFR_ELD = ECFR('9.61', 'El Dorado')
ECFR_ELP = ECFR('9.240', 'El Pomar District')
ECFR_EKO = ECFR('9.229', 'Elkton Oregon')
ECFR_ESV = ECFR('9.141', 'Escondido Valley')

US2 = {
    'us-cienega-valley': {
        'history': (
            'Cienega Valley follows the San Andreas Fault zone in the Gabilan Mountains south of Hollister in San Benito County, California, nested within San Benito and Central Coast AVAs. Established on 20 September 1982 (27 CFR § 9.38), limestone-rich hillside soils and coastal breezes favour Pinot Noir, Zinfandel, Cabernet Sauvignon and Chardonnay.',
            [(1982, 'Established as an American Viticultural Area (27 CFR § 9.38, effective 20 September 1982)')],
            [ECFR_CNV, TTB_LIST],
        ),
        'search': ['Cienega Valley', 'Cienega Valley AVA', 'Cienega Valley San Benito'],
    },
    'us-clarksburg': {
        'history': (
            'Clarksburg sits along the Sacramento River and Delta channels just south of Sacramento in Yolo, Sacramento and Solano counties, California. Established on 22 February 1984 (27 CFR § 9.95), afternoon marine breezes off San Francisco Bay cool river-silt vineyards of Chenin Blanc, Petite Sirah, Chardonnay and Pinot Grigio.',
            [(1984, 'Established as an American Viticultural Area (27 CFR § 9.95, effective 22 February 1984)')],
            [ECFR_CLK, TTB_LIST],
        ),
        'search': ['Clarksburg', 'Clarksburg AVA', 'Clarksburg California'],
    },
    'us-clear-lake': {
        'history': (
            'Clear Lake surrounds California’s largest natural freshwater lake in Lake County, nested within North Coast AVA and containing five nested sub-AVAs. Established on 7 June 1984 (27 CFR § 9.99), high elevation and lake-moderated volcanic soils favour Sauvignon Blanc, Cabernet Sauvignon and Petite Sirah.',
            [(1984, 'Established as an American Viticultural Area (27 CFR § 9.99, effective 7 June 1984)')],
            [ECFR_CLL, TTB_LIST],
        ),
        'search': ['Clear Lake', 'Clear Lake AVA', 'Clear Lake California'],
    },
    'us-clements-hills': {
        'history': (
            'Clements Hills occupies rolling Sierra foothill terrain along the Mokelumne River in southeastern Lodi AVA, San Joaquin County, California. Established on 16 August 2006 (27 CFR § 9.197), older volcanic clay-loam soils and slightly higher rainfall than the valley floor yield structured Cabernet Sauvignon, Zinfandel, Syrah and Merlot.',
            [(2006, 'Established as an American Viticultural Area (27 CFR § 9.197, effective 16 August 2006)')],
            [ECFR_CLH, TTB_LIST],
        ),
        'search': ['Clements Hills', 'Clements Hills AVA', 'Clements Hills Lodi'],
    },
    'us-cole-ranch': {
        'history': (
            'Cole Ranch is a compact single-valley appellation in the Russian River watershed between Ukiah and Boonville in Mendocino County, California, nested within Mendocino and North Coast AVAs. Established on 16 May 1983 (27 CFR § 9.42), its elevated bowl traps cool night air for Riesling, Cabernet Sauvignon and Merlot.',
            [(1983, 'Established as an American Viticultural Area (27 CFR § 9.42, effective 16 May 1983)')],
            [ECFR_CLR, TTB_LIST],
        ),
        'search': ['Cole Ranch', 'Cole Ranch AVA', 'Cole Ranch Mendocino'],
    },
    'us-comptche': {
        'history': (
            'Comptche sits in a coastal redwood-ringed basin inland from Mendocino town in Mendocino County, California, nested within North Coast AVA. Established on 8 May 2024 (27 CFR part 9), marine fog and cool Pacific breezes shape crisp Pinot Noir and Chardonnay.',
            [(2024, 'Established as an American Viticultural Area (27 CFR part 9, effective 8 May 2024)')],
            [ECFR_CMP, TTB_LIST],
        ),
        'search': ['Comptche', 'Comptche AVA', 'Comptche Mendocino'],
    },
    'us-contra-costa': {
        'history': (
            'Contra Costa covers sandy alluvial plains and rolling hills east of Mount Diablo along the Sacramento–San Joaquin Delta in Contra Costa County, California. Established on 15 April 2024 (27 CFR § 9.291), deep windblown Oakley sands and Delta breezes sustain old-vine Zinfandel, Mourvèdre, Carignan and Petite Sirah.',
            [(2024, 'Established as an American Viticultural Area (27 CFR § 9.291, effective 15 April 2024)')],
            [ECFR_CCO, TTB_LIST],
        ),
        'search': ['Contra Costa', 'Contra Costa AVA', 'Contra Costa County'],
    },
    'us-cosumnes-river': {
        'history': (
            'Cosumnes River spans the low, flat floodplain of the Cosumnes River in northwestern Lodi AVA, Sacramento County, California. Established on 16 August 2006 (27 CFR § 9.198), cool Delta breezes and deep alluvial soils favour Sauvignon Blanc, Chardonnay, Pinot Grigio and Merlot.',
            [(2006, 'Established as an American Viticultural Area (27 CFR § 9.198, effective 16 August 2006)')],
            [ECFR_CSR, TTB_LIST],
        ),
        'search': ['Cosumnes River', 'Cosumnes River AVA', 'Cosumnes River Lodi'],
    },
    'us-covelo': {
        'history': (
            'Covelo occupies the elevated Round Valley floor ringed by the Mendocino National Forest in northern Mendocino County, California. Established on 20 March 2006 (27 CFR § 9.187), sharp continental day-night swings at roughly 1,400 feet shape crisp Riesling, Pinot Noir and Cabernet Sauvignon.',
            [(2006, 'Established as an American Viticultural Area (27 CFR § 9.187, effective 20 March 2006)')],
            [ECFR_COV, TTB_LIST],
        ),
        'search': ['Covelo', 'Covelo AVA', 'Covelo Mendocino'],
    },
    'us-crest-of-the-blue-ridge-henderson-county': {
        'history': (
            'Crest of the Blue Ridge Henderson County sits along the Eastern Continental Divide in Henderson County, western North Carolina. Established on 19 July 2019 (27 CFR § 9.266), mountain elevations between 1,800 and 3,000 feet moderate summer heat for Cabernet Franc, Merlot, Chardonnay and Vidal Blanc.',
            [(2019, 'Established as an American Viticultural Area (27 CFR § 9.266, effective 19 July 2019)')],
            [ECFR_CBR, TTB_LIST],
        ),
        'search': ['Crest of the Blue Ridge Henderson County', 'Crest of the Blue Ridge AVA'],
    },
    'us-creston-district': {
        'history': (
            'Creston District covers rolling upland terraces and alluvial fans in southeastern Paso Robles within Central Coast AVA, San Luis Obispo County, California. Established on 10 November 2014 (27 CFR § 9.239), cooling air drawn through the Templeton Gap tempers warm days for Cabernet Sauvignon, Syrah, Zinfandel and Petite Sirah.',
            [(2014, 'Established as an American Viticultural Area (27 CFR § 9.239, effective 10 November 2014)')],
            [ECFR_CRD, TTB_LIST],
        ),
        'search': ['Creston District', 'Creston District AVA', 'Creston Paso Robles'],
    },
    'us-crystal-springs-of-napa-valley': {
        'history': (
            'Crystal Springs of Napa Valley occupies western hillside slopes of the Vaca Mountains between St. Helena and Calistoga below Howell Mountain in Napa County, California. Established on 14 November 2024 (27 CFR § 9.296), fractured volcanic hillside soils between 400 and 1,400 feet favour Cabernet Sauvignon, Zinfandel and Petite Sirah.',
            [(2024, 'Established as an American Viticultural Area (27 CFR § 9.296, effective 14 November 2024)')],
            [ECFR_CSN, TTB_LIST],
        ),
        'search': ['Crystal Springs of Napa Valley', 'Crystal Springs AVA', 'Crystal Springs Napa'],
    },
    'us-cucamonga-valley': {
        'history': (
            'Cucamonga Valley lies on sandy alluvial fans at the foot of the San Gabriel Mountains east of Los Angeles in San Bernardino and Riverside counties, California. Established on 1 May 1995 (27 CFR § 9.150), warm dry summers and deep sandy soils sustain historic dry-farmed Zinfandel, Grenache, Mourvèdre and Syrah.',
            [(1995, 'Established as an American Viticultural Area (27 CFR § 9.150, effective 1 May 1995)')],
            [ECFR_CUC, TTB_LIST],
        ),
        'search': ['Cucamonga Valley', 'Cucamonga Valley AVA', 'Cucamonga California'],
    },
    'us-cumberland-valley': {
        'history': (
            'Cumberland Valley spans the Great Appalachian Valley between Blue Mountain and South Mountain across south-central Pennsylvania and Washington County, Maryland. Established on 23 July 1985 (27 CFR § 9.105), limestone-and-shale valley slopes support Cabernet Franc, Chambourcin, Chardonnay and Vidal Blanc.',
            [(1985, 'Established as an American Viticultural Area (27 CFR § 9.105, effective 23 July 1985)')],
            [ECFR_CMB, TTB_LIST],
        ),
        'search': ['Cumberland Valley', 'Cumberland Valley AVA'],
    },
    'us-dahlonega-plateau': {
        'history': (
            'Dahlonega Plateau covers elevated foothills of the Blue Ridge Mountains across Lumpkin and White counties in northern Georgia. Established on 29 June 2018 (27 CFR § 9.263), rocky metamorphic hillsides at 1,300–1,800 feet moderate southern heat for Cabernet Franc, Petit Manseng, Viognier and Chambourcin.',
            [(2018, 'Established as an American Viticultural Area (27 CFR § 9.263, effective 29 June 2018)')],
            [ECFR_DHP, TTB_LIST],
        ),
        'search': ['Dahlonega Plateau', 'Dahlonega Plateau AVA', 'Dahlonega Georgia'],
    },
    'us-diablo-grande': {
        'history': (
            'Diablo Grande sits on high coastal-range ridges in the eastern Diablo Range of western Stanislaus County, California. Established on 21 August 1998 (27 CFR § 9.156), elevated slopes above the Central Valley fog belt favour Cabernet Sauvignon, Syrah, Sangiovese and Chardonnay.',
            [(1998, 'Established as an American Viticultural Area (27 CFR § 9.156, effective 21 August 1998)')],
            [ECFR_DBG, TTB_LIST],
        ),
        'search': ['Diablo Grande', 'Diablo Grande AVA'],
    },
    'us-dos-rios': {
        'history': (
            'Dos Rios occupies steep canyon walls above the confluence of the Eel River and Middle Fork Eel River in northern Mendocino County, California. Established on 14 November 2005 (27 CFR § 9.175), marine wind funnelled up the river gorge cools hillside vineyards of Cabernet Sauvignon, Syrah and Sauvignon Blanc.',
            [(2005, 'Established as an American Viticultural Area (27 CFR § 9.175, effective 14 November 2005)')],
            [ECFR_DSR, TTB_LIST],
        ),
        'search': ['Dos Rios', 'Dos Rios AVA', 'Dos Rios Mendocino'],
    },
    'us-dunnigan-hills': {
        'history': (
            'Dunnigan Hills covers low rolling hills along the western Sacramento Valley margin in northern Yolo County, California. Established on 14 June 1993 (27 CFR § 9.145), warm sunny days and evening breezes off the Coast Range suit Syrah, Viognier, Cabernet Sauvignon and Chardonnay.',
            [(1993, 'Established as an American Viticultural Area (27 CFR § 9.145, effective 14 June 1993)')],
            [ECFR_DNH, TTB_LIST],
        ),
        'search': ['Dunnigan Hills', 'Dunnigan Hills AVA', 'Dunnigan Hills Yolo'],
    },
    'us-eagle-foothills': {
        'history': (
            'Eagle Foothills occupies granitic foothills north of the Boise River in Ada and Gem counties, southwestern Idaho, nested within Snake River Valley AVA. Established on 25 November 2015 (27 CFR § 9.252), high-elevation slopes at 2,490–3,400 feet produce Syrah, Cabernet Sauvignon, Tempranillo and Riesling.',
            [(2015, 'Established as an American Viticultural Area (27 CFR § 9.252, effective 25 November 2015)')],
            [ECFR_EGF, TTB_LIST],
        ),
        'search': ['Eagle Foothills', 'Eagle Foothills AVA', 'Eagle Foothills Idaho'],
    },
    'us-eagle-peak-mendocino-county': {
        'history': (
            'Eagle Peak Mendocino County covers steep, rugged coastal-range hillsides northwest of Ukiah in Mendocino County, California, nested within North Coast AVA. Established on 10 November 2014 (27 CFR § 9.237), shallow upland soils and persistent mountain winds shape Pinot Noir, Syrah, Cabernet Sauvignon and Chardonnay.',
            [(2014, 'Established as an American Viticultural Area (27 CFR § 9.237, effective 10 November 2014)')],
            [ECFR_EGP, TTB_LIST],
        ),
        'search': ['Eagle Peak Mendocino County', 'Eagle Peak AVA', 'Eagle Peak Mendocino'],
    },
    'us-eastern-connecticut-highlands': {
        'history': (
            'Eastern Connecticut Highlands covers glaciated upland hills across northeastern and east-central Connecticut. Established on 11 October 2019 (27 CFR § 9.267), elevated ridges with stony glacial-till soils and cool continental winters favour Cabernet Franc, Chardonnay, Cayuga White and Marquette.',
            [(2019, 'Established as an American Viticultural Area (27 CFR § 9.267, effective 11 October 2019)')],
            [ECFR_ECH, TTB_LIST],
        ),
        'search': ['Eastern Connecticut Highlands', 'Eastern Connecticut Highlands AVA'],
    },
    'us-el-dorado': {
        'history': (
            'El Dorado spans high-elevation volcanic and granitic slopes of the Sierra Nevada east of Sacramento in El Dorado County, California, nested within Sierra Foothills AVA and containing Fair Play AVA. Established on 14 November 1983 (27 CFR § 9.61), mountain elevations from 1,200 to 3,500 feet favour Zinfandel, Syrah, Barbera, Cabernet Sauvignon and Viognier.',
            [(1983, 'Established as an American Viticultural Area (27 CFR § 9.61, effective 14 November 1983)')],
            [ECFR_ELD, TTB_LIST],
        ),
        'search': ['El Dorado', 'El Dorado AVA', 'El Dorado California'],
    },
    'us-el-pomar-district': {
        'history': (
            'El Pomar District occupies rolling calcareous terraces southeast of Paso Robles town within Paso Robles and Central Coast AVAs, San Luis Obispo County, California. Established on 10 November 2014 (27 CFR § 9.240), marine breezes drawn through the Templeton Gap cool structured Cabernet Sauvignon, Merlot, Syrah and Zinfandel.',
            [(2014, 'Established as an American Viticultural Area (27 CFR § 9.240, effective 10 November 2014)')],
            [ECFR_ELP, TTB_LIST],
        ),
        'search': ['El Pomar District', 'El Pomar District AVA', 'El Pomar Paso Robles'],
    },
    'us-elkton-oregon': {
        'history': (
            'Elkton Oregon sits in a cool coastal-range river valley along the Umpqua River in northern Douglas County, Oregon, nested within Umpqua Valley and Southern Oregon AVAs. Established on 7 March 2013 (27 CFR § 9.229), marine air from the Pacific makes it the coolest part of Umpqua Valley for Pinot Noir, Pinot Gris and Riesling.',
            [(2013, 'Established as an American Viticultural Area (27 CFR § 9.229, effective 7 March 2013)')],
            [ECFR_EKO, TTB_LIST],
        ),
        'search': ['Elkton Oregon', 'Elkton Oregon AVA', 'Elkton AVA'],
    },
    'us-escondido-valley': {
        'history': (
            'Escondido Valley occupies a high-desert mesa and limestone valley east of Fort Stockton in Pecos County, West Texas. Established on 15 June 1992 (27 CFR § 9.141), arid sunshine and wide desert diurnal swings shape warm-fruited Cabernet Sauvignon, Chenin Blanc, Chardonnay and Sauvignon Blanc.',
            [(1992, 'Established as an American Viticultural Area (27 CFR § 9.141, effective 15 June 1992)')],
            [ECFR_ESV, TTB_LIST],
        ),
        'search': ['Escondido Valley', 'Escondido Valley AVA', 'Escondido Valley Texas'],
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
    for rid, x in US2.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in US2.items():
        apply(rid, x)
    search_names()
    print(len(US2), 'regions')
