"""Tier 5, third list, group 11 (26 Dec 2026): nine wine areas of the United States.

Anderson Valley, Calistoga, Spring Mountain District, Santa Ynez Valley, Lodi (California);
Eola-Amity Hills, Ribbon Ridge (Oregon); Yakima Valley, Horse Heaven Hills (Washington).

Run after t5_iberia3.py, before build_curated.py. Safe to run again: every value is set, not appended.
All official winegrower association, Wine Institute (Capstone California), Oregon and Washington wine
body pages cited here were read on 26 December 2026. Existing TTB effective dates and CFR citations stay
as they are.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import LAW, ROOT, label_rules, load

S = lambda url, title, pub, tier='official': {'url': url, 'title': title, 'publisher': pub, 'accessed': '2026-12-26', 'tier': tier}
OWN = 'Summary, in our own words, of '

AV_HOME = S('https://avwines.com/', 'Anderson Valley Winegrowers Association', 'Anderson Valley Winegrowers Association')
AV_ALS = S('https://avwines.com/blog/alsatiangrapehistoryandersonvalley/', 'Alsatian grape history in Anderson Valley', 'Anderson Valley Winegrowers Association')
AV_WIN = S('https://avwines.com/wineries/', 'Wineries', 'Anderson Valley Winegrowers Association')

NVV = lambda slug, title: S(f'https://napavintners.com/napa_valley/appellations/{slug}/', title, 'Napa Valley Vintners')
CAL_N = NVV('calistoga-ava', 'Calistoga AVA')
SMD_N = NVV('spring-mountain-district-ava', 'Spring Mountain District AVA')

SB_AVAS = S('https://sbcountywines.com/region/areas-avas/', 'Areas & AVAs — Santa Barbara Wine Country', 'Santa Barbara County Vintners')
SB_SRH = S('https://sbcountywines.com/portfolio_page/sta-rita-hills-2/', 'Sta. Rita Hills AVA', 'Santa Barbara County Vintners')
SB_LOD = S('https://sbcountywines.com/portfolio_page/los-olivos-district/', 'Los Olivos District AVA', 'Santa Barbara County Vintners')

CAP = lambda path, title: S(f'https://capstonecalifornia.com/study-guides/{path}', title, 'Capstone California (Wine Institute)')
LODI_T = CAP('regions/inland_valleys/lodi_and_the_delta/terroir', 'Lodi and the Delta: local terroir')
LODI_H = CAP('regions/inland_valleys/lodi_and_the_delta/history', 'Lodi and the Delta: history')

WV = lambda slug, title: S(f'https://www.willamettewines.com/about-the-valley/ava-overviews/{slug}/', title, 'Willamette Valley Wineries Association')
EAH_W = WV('eola-amity-hills', 'Eola-Amity Hills AVA')
RR_W = WV('ribbon-ridge', 'Ribbon Ridge AVA')

WA_360 = S('https://www.washingtonwine.org/resource/wa-wine-360/', 'WA Wine 360', 'Washington State Wine Commission')
WA_101 = S('https://www.washingtonwine.org/wp-content/uploads/2021/05/WA-WINE-101_CURRENT-MASTER_June-2022.pdf', 'Washington Wine 101', 'Washington State Wine Commission')
WA_IMP = S('https://www.washingtonwine.org/wp-content/uploads/2020/04/CAI.Washington-Wine-Impacts-2020-Update.FINAL-REPORT.2020-04161.pdf', 'Washington Wine Impacts (2020 Update)', 'Washington State Wine Commission')
WA_IMW = S('https://www.washingtonwine.org/imw-study-week-wines/', 'IMW Study Week — AVAs', 'Washington State Wine Commission')

USA3 = {
    'us-anderson-valley': {
        'name': 'Anderson Valley', 'where': 'California',
        'history': (
            'Modern viticulture in Anderson Valley began in the late 1960s, when growers recognised the cool coastal climate along Highway 128 for Pinot Noir, Chardonnay and aromatic white grapes from Alsace. The Anderson Valley AVA took effect in September 1983.',
            [(1968, 'Modern cool-climate vineyards begin in the late 1960s'), (1983, 'Anderson Valley takes effect as an AVA')],
            [AV_HOME, AV_ALS],
        ),
        'land': (
            OWN + 'the pages of the Anderson Valley Winegrowers Association.\n\n'
            'A 15-mile (24 km) valley along Highway 128 in western Mendocino County, close to the Pacific Ocean. Dense marine fog and coastal winds keep the average annual temperature around 53 °F (12 °C), with day-to-night swings of up to 50 °F (28 °C).',
            [AV_HOME, AV_ALS],
        ),
        'search': ['anderson valley', 'anderson valley mendocino'],
    },
    'us-calistoga': {
        'name': 'Calistoga', 'where': 'California',
        'history': (
            'At the northern tip of Napa Valley, Calistoga’s growers petitioned for a separate appellation based on its volcanic soils and hot days followed by cold nights. The AVA petition was approved in 2009 and the rule took effect on 7 January 2010.',
            [(2009, 'Calistoga AVA petition approved'), (2010, 'Calistoga takes effect as an AVA')],
            [CAL_N],
        ),
        'land': (
            OWN + 'the Napa Valley Vintners appellation page.\n\n'
            'The northernmost and hottest valley-floor AVA in Napa Valley, from 300 to 1,200 feet (92 to 370 m). Soils are almost entirely volcanic: rocky loam on the hillsides, gravelly alluvial fans and clay-silt in the valley centre. Summer highs exceed 100 °F (38 °C), while Pacific air through the Chalk Hill Gap drops nights into the low 40s °F (about 6 °C). Annual rainfall reaches up to 60 inches (1,520 mm).',
            [CAL_N],
        ),
        'search': ['calistoga', 'calistoga napa'],
    },
    'us-spring-mountain-district': {
        'name': 'Spring Mountain District', 'where': 'California',
        'history': (
            'Named for the natural mountain springs on the eastern slopes of the Mayacamas range above St. Helena, the district grew into a cluster of hillside estates. It became a federal AVA in June 1993 and is home to more than 30 winegrowers.',
            [(1993, 'Spring Mountain District takes effect as an AVA')],
            [SMD_N],
        ),
        'land': (
            OWN + 'the Napa Valley Vintners appellation page.\n\n'
            'Hillside vineyards on the eastern slopes of the Mayacamas Mountains west of St. Helena. Pacific exposure makes it the coolest and wettest AVA in Napa Valley, with cooler days and warmer nights than the valley floor below. Soils are mainly weathered sedimentary sandstone and shale—loamy, friable, well drained and low in fertility—with pockets of loose volcanic material.',
            [SMD_N],
        ),
        'search': ['spring mountain', 'spring mountain district'],
    },
    'us-santa-ynez-valley': {
        'name': 'Santa Ynez Valley', 'where': 'California',
        'history': (
            'Established as an AVA in May 1983, Santa Ynez Valley became the overarching appellation of central Santa Barbara County. As growers mapped its sharp east-to-west climate shift, four nested AVAs were later carved out inside it: Sta. Rita Hills, Ballard Canyon, Los Olivos District and Happy Canyon of Santa Barbara.',
            [(1983, 'Santa Ynez Valley takes effect as an AVA'), (2001, 'Sta. Rita Hills sub-AVA is established in the cool west')],
            [SB_AVAS, SB_SRH],
        ),
        'land': (
            OWN + 'the pages of the Santa Barbara County Vintners.\n\n'
            'An east-west valley in Santa Barbara County whose climate changes dramatically with distance from the Pacific. The western end (Sta. Rita Hills) gets foggy mornings and cool ocean breezes suited to Pinot Noir and Chardonnay; moving east through Ballard Canyon and the alluvial terraces of Los Olivos District to Happy Canyon, temperatures warm for Rhône and Bordeaux grapes.',
            [SB_AVAS, SB_SRH, SB_LOD],
        ),
        'search': ['santa ynez', 'santa ynez valley'],
    },
    'us-lodi': {
        'name': 'Lodi', 'where': 'California',
        'history': (
            'Settlers arrived in the Mokelumne River area in 1846. The Lodi AVA took effect in March 1986 with 42,000 acres (17,000 ha) of vines, and the Lodi Winegrape Commission was founded in 1991. In August 2006 seven nested AVAs were approved inside Lodi: Alta Mesa, Borden Ranch, Clements Hills, Cosumnes River, Jahant, Mokelumne River and Sloughhouse. By 2018 plantings reached 105,000 acres (42,492 ha).',
            [(1846, 'First European-descent settlers arrive'), (1986, 'Lodi takes effect as an AVA'), (1991, 'Lodi Winegrape Commission is founded'), (2006, 'Seven nested AVAs are approved inside Lodi')],
            [LODI_H, LODI_T],
        ),
        'land': (
            OWN + 'the Capstone California (Wine Institute) study guides.\n\n'
            'Located directly east of the Sacramento–San Joaquin River Delta, Lodi receives a cooling “Delta Breeze” that gives it a warm Mediterranean climate (mainly Region IV). Its seven sub-AVAs reflect three main soils: deep, fine alluvial Tokay sandy loam in Mokelumne River; gravelly red volcanic Redding clay loam on the eastern rolling hills (Clements Hills, Borden Ranch, Sloughhouse); and shallow San Joaquin sandy clay loam over hardpan (Jahant, Cosumnes River, Alta Mesa).',
            [LODI_T],
        ),
        'search': ['lodi', 'lodi california'],
    },
    'us-eola-amity-hills': {
        'name': 'Eola-Amity Hills', 'where': 'Oregon',
        'history': (
            'Part of the Willamette Valley spanning Polk and Yamhill Counties, Eola-Amity Hills was approved as a nested AVA on 17 July 2006 and took effect on 16 August 2006. Today it counts 125 vineyards and 33 wineries.',
            [(2006, 'Eola-Amity Hills becomes an AVA')],
            [EAH_W],
        ),
        'land': (
            OWN + 'the Willamette Valley Wineries Association AVA overview.\n\n'
            'Covering 39,045 total acres (15,801 ha), with 3,059 acres (1,238 ha) planted to vines. Late-afternoon Pacific winds pour through the Van Duzer Corridor directly across these hills, dropping temperatures sharply and helping grapes keep firm natural acidity.',
            [EAH_W],
        ),
        'search': ['eola amity', 'eola amity hills', 'eola-amity hills'],
    },
    'us-ribbon-ridge': {
        'name': 'Ribbon Ridge', 'where': 'Oregon',
        'history': (
            'Nested inside the Chehalem Mountains AVA in northern Yamhill County, Ribbon Ridge became a federal AVA on 1 June 2005. It is one of the smallest appellations in the Willamette Valley, with 34 vineyards and 10 wineries.',
            [(2005, 'Ribbon Ridge takes effect as an AVA')],
            [RR_W],
        ),
        'land': (
            OWN + 'the Willamette Valley Wineries Association AVA overview.\n\n'
            'A compact ridge of 3,500 total acres (1,416 ha), with 650 acres (263 ha) planted. Uniform ocean marine-sedimentary soils cover the ridge, which is sheltered by surrounding landmasses. Because local aquifers are sparse, most vineyards are dry-farmed.',
            [RR_W],
        ),
        'search': ['ribbon ridge', 'ribbon ridge oregon'],
    },
    'us-yakima-valley': {
        'name': 'Yakima Valley', 'where': 'Washington',
        'history': (
            'William Bridgman planted wine grapes in the Yakima Valley in 1914 and opened Upland Winery after Prohibition ended in 1933. In April 1983 Yakima Valley became Washington’s first federally approved AVA.',
            [(1914, 'William Bridgman plants wine grapes'), (1933, 'Upland Winery opens after Prohibition'), (1983, 'Yakima Valley becomes Washington’s first AVA')],
            [WA_IMP, WA_360],
        ),
        'land': (
            OWN + 'the Washington State Wine Commission guides.\n\n'
            'In south-central Washington inside the Columbia Valley, spanning about 708,710 total acres (286,804 ha) with 18,924 acres (7,658 ha) of vineyards—roughly a third of Washington’s planted vines. It is arid, averaging 8 inches (200 mm) of rain a year, with deep silt-loam soils over basalt bedrock and gravel.',
            [WA_360, WA_101, WA_IMW],
        ),
        'search': ['yakima', 'yakima valley'],
    },
    'us-horse-heaven-hills': {
        'name': 'Horse Heaven Hills', 'where': 'Washington',
        'history': (
            'Wine grapes have been grown in the Horse Heaven Hills since 1972. The region became a federal AVA inside the Columbia Valley in August 2005 and now holds more than a quarter of Washington’s planted vineyard area.',
            [(1972, 'Wine grapes planted in the Horse Heaven Hills'), (2005, 'Horse Heaven Hills takes effect as an AVA')],
            [WA_IMP, WA_101],
        ),
        'land': (
            OWN + 'the Washington State Wine Commission guides.\n\n'
            'Located in south-central Washington along the north bank of the Columbia River, Horse Heaven Hills is a warm, windy appellation with steep south-facing slopes that extend sun exposure. Well-drained deep silt-loam soils sit over basalt bedrock and gravel, and rainfall averages about 8 inches (200 mm) a year.',
            [WA_360, WA_101, WA_IMP],
        ),
        'search': ['horse heaven hills', 'horse heaven'],
    },
}

SHORT = {
    'us-anderson-valley': 'An unranked selection of wineries from the Anderson Valley Winegrowers Association directory, read in December 2026; the directory carries no publication date. Each name shows its own source.',
    'us-lodi': 'An unranked selection of wineries from the Lodi Winegrape Commission (LoCA) directory, read in December 2026; the directory carries no publication date. Each name shows its own source.',
}


def apply(rid, x):
    p = f'data/regions/{rid}.json'
    d = load(p)
    text, dates, src = x['history']
    d['history'] = {'text': text, 'key_dates': [{'year': a, 'event': b} for a, b in dates], 'sources': src}
    d['official_texts']['link'] = {'text': x['land'][0], 'lang': 'en', 'machine_translated': False, 'sources': x['land'][1]}
    d['styles'] = {
        **(d.get('styles') or {}),
        'rules': {'ageing': label_rules(x['name'], x['where']), 'note': 'The AVA law sets no grape list, yield or ageing time.'},
        'sources': LAW,
    }
    d['completeness']['missing'] = ['sommelier layer', 'soil units from an official soil map']
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')


def producers():
    for rid, note in SHORT.items():
        p = ROOT / f'data/wines/{rid}.json'
        w = json.loads(p.read_text('utf8'))
        w['producers']['selection_note'] = note
        p.write_text(json.dumps(w, ensure_ascii=False, separators=(',', ':')), 'utf8')


def search_names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, x in USA3.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in USA3.items():
        apply(rid, x)
    producers()
    search_names()
    print(len(USA3), 'regions')
