"""Tier 5, fourth list, group 19 (26 Dec 2026): nine wine areas of Oceania and South Africa.

Macedon Ranges, Grampians, Langhorne Creek, Tumbarumba, Pemberton (Australia);
North Canterbury, Waitaki Valley North Otago (New Zealand);
Piekenierskloof, Calitzdorp (South Africa).

Run after t5_usa4.py, before build_curated.py. Safe to run again: every value is set, not appended.
All Wine Australia, Australian Wine, New Zealand Winegrowers, IPONZ and Wines of South Africa pages
cited here were read on 26 December 2026. Existing GI registration years stay as they are.
"""
import json

import batch10_south as b10
import batch11_spain_italy as b11
import t2_south as t2
import t5_south2 as t5s2
from batch9_usa import ROOT, load

S = lambda url, title, pub, tier='official': {'url': url, 'title': title, 'publisher': pub, 'accessed': '2026-12-26', 'tier': tier}
OWN = 'Summary, in our own words, of '

AU_GI = S('https://www.wineaustralia.com/australias-wine-sector/geographical-indications', 'Australian Geographical Indications', 'Wine Australia')
MAC_W = S('https://www.australianwine.com/our-places/victoria/macedon-ranges-wine-region', 'Macedon Ranges wine region', 'Wine Australia')
GRA_W = S('https://www.australianwine.com/our-places/victoria/grampians-wine-region', 'Grampians wine region', 'Wine Australia')
LC_S = S('https://www.wineaustralia.com/getContentAsset/3a99a1dc-3db7-4202-b545-cefe7bf898dd/2a6464f5-7547-4f96-aacf-a0c3da1718f8/MI_Langhorne-Creek-Region-Snapshot-2025-26.pdf?language=en-AU', 'Region snapshot 2025-26 — Langhorne Creek', 'Wine Australia')
LC_GI = S('https://www.wineaustralia.com/australias-wine-sector/geographical-indications/langhorne-creek-geographical-indication', 'Langhorne Creek Geographical Indication', 'Wine Australia')
TUM_W = S('https://www.australianwine.com/our-places/new-south-wales/tumbarumba-wine-region', 'Tumbarumba wine region', 'Wine Australia')
PEM_W = S('https://www.australianwine.com/our-places/western-australia/pemberton-wine-region', 'Pemberton wine region', 'Wine Australia')

NZ_NC = S('https://www.nzwine.com/en/regions/northcanterbury/', 'North Canterbury wine region', 'New Zealand Winegrowers')
NZ_WV = S('https://www.nzwine.com/en/regions/waitakivalley/', 'Waitaki Valley wine region', 'New Zealand Winegrowers')

WOSA_WL = S('https://www.wosa.co.za/The-Industry/Winegrowing-Areas/Winelands-of-South-Africa/', 'Winelands of South Africa', 'Wines of South Africa (WOSA)')
WOSA_OR = S('https://wine.wosa.co.za/russia/origin_areas.php', 'Wine of Origin production areas', 'Wines of South Africa (WOSA)')
WOSA_TD = S('https://www.wosa.co.za/WOSA-News/Blogs/Cape-Chatter/Terroir-Driven-Wines/', 'Terroir Driven Wines (Piekenierskloof)', 'Wines of South Africa (WOSA)')
WOSA_GG = S('https://www.wosa.co.za/WOSA-News/Blogs/Cape-Chatter/The-Godfather-of-Grenache/', 'The Godfather of Grenache (Piekenierskloof)', 'Wines of South Africa (WOSA)')
WOSA_KK = S('https://www.wosa.co.za/WOSA-News/Blogs/Cape-Chatter/Terroir-talk-The-Klein-Karoo/', 'Terroir talk: The Klein Karoo (Calitzdorp)', 'Wines of South Africa (WOSA)')
WOSA_TK = S('https://www.wosa.co.za/WOSA-News/Blogs/Cape-Chatter/Taming-the-Karoo/', 'Taming the Karoo (Calitzdorp fortified wines)', 'Wines of South Africa (WOSA)')

OCEANIA4 = {
    'au-macedon-ranges': {
        'history': (
            'Less than an hour northwest of Melbourne across the Great Dividing Range and Central Victorian Highlands, the Macedon Ranges developed a small-batch cool-climate focus on Pinot Noir, Chardonnay, Riesling and peppery Shiraz. It was entered in Australia’s Register of Protected Names in 2002.',
            [(2002, 'Macedon Ranges is registered as a geographical indication')],
            [MAC_W, AU_GI],
        ),
        'land': (
            OWN + 'the Wine Australia region guide.\n\n'
            'Mainland Australia’s coolest grape-growing region, with 215 ha planted across mountainous terrain from 211 to 1,013 m elevation (mean January temperature 19.2 °C, 357 mm growing-season rain). High altitude and wind-chill keep summers cool to warm and winters cold and wet.',
            [MAC_W],
        ),
        'rules': b10.AU_RULES('Macedon Ranges'), 'law': [b10.AUBL],
        'search': ['macedon ranges', 'macedon ranges victoria'],
    },
    'au-grampians': {
        'history': (
            'Anchored by century-old cellars and rare old vines in western Victoria around three hours from Melbourne, the Grampians built its reputation on silky, cool-climate Shiraz alongside Cabernet Sauvignon, Riesling and sparkling wine. It was registered as an Australian Geographical Indication in 1997.',
            [(1997, 'Grampians is registered as a geographical indication')],
            [GRA_W, AU_GI],
        ),
        'land': (
            OWN + 'the Wine Australia region guide.\n\n'
            'A mountainous western Victorian region bordered by national park and mountain ranges across elevations of 142 to 1,161 m. Elevation and Southern Ocean influence create a moderately cool climate (mean January temperature 20.1 °C, 258 mm growing-season rain).',
            [GRA_W],
        ),
        'rules': b10.AU_RULES('Grampians'), 'law': [b10.AUBL],
        'search': ['grampians', 'grampians victoria', 'great western'],
    },
    'au-langhorne-creek': {
        'history': (
            'Located in South Australia’s Fleurieu zone south-east of Adelaide, Langhorne Creek is one of South Australia’s largest winegrowing regions (6,069 ha, 8% of South Australia’s vineyards), renowned for Shiraz and Cabernet Sauvignon. It was entered in Australia’s Register of Protected Names in 1998.',
            [(1998, 'Langhorne Creek is registered as a geographical indication')],
            [LC_S, LC_GI],
        ),
        'land': (
            OWN + 'the Wine Australia 2025–26 regional snapshot.\n\n'
            'Covers 240 km² at low elevation (0–64 m) inside the Fleurieu zone of South Australia with 6,069 ha under vine (85% red varieties). Mean January temperature is 20.9 °C (1961–1990 average) with 385 mm annual rainfall (178 mm growing-season rain).',
            [LC_S, LC_GI],
        ),
        'rules': b10.AU_RULES('Langhorne Creek'), 'law': [b10.AUBL],
        'search': ['langhorne creek', 'langhorne creek south australia'],
    },
    'au-tumbarumba': {
        'history': (
            'A young subalpine wine region in the foothills of the Snowy Mountains in southern New South Wales, Tumbarumba established its name for crisp cool-climate Chardonnay, delicate Pinot Noir and sparkling base wines. It was registered as an Australian Geographical Indication in 1998.',
            [(1998, 'Tumbarumba is registered as a geographical indication')],
            [TUM_W, AU_GI],
        ),
        'land': (
            OWN + 'the Wine Australia region guide.\n\n'
            'Nestled in the Snowy Mountains foothills of New South Wales halfway between Sydney and Melbourne, with 214 ha planted. Its subalpine mountain climate pairs crisp, sunny days with cold nights, warm summers and occasional winter snow (21.4 °C mean January temperature, 469 mm growing-season rain).',
            [TUM_W],
        ),
        'rules': b10.AU_RULES('Tumbarumba'), 'law': [b10.AUBL],
        'search': ['tumbarumba', 'tumbarumba nsw'],
    },
    'au-pemberton': {
        'history': (
            'Set among tall karri forests and misty valleys in southwestern Western Australia less than four hours south of Perth, Pemberton emerged as a cool-climate specialist for Chardonnay, Pinot Noir and Merlot. It was entered in Australia’s Register of Protected Names in 2006.',
            [(2006, 'Pemberton is registered as a geographical indication')],
            [PEM_W, AU_GI],
        ),
        'land': (
            OWN + 'the Wine Australia region guide.\n\n'
            'Surrounded by national parks and dense forest near Western Australia’s south coast, with 466 ha of vineyards across elevations of 6 to 317 m. Altitude and coastal proximity create a cool temperate climate with warm, dry summers and cool, wet winters (20.3 °C mean January temperature, 276 mm growing-season rain).',
            [PEM_W],
        ),
        'rules': b10.AU_RULES('Pemberton'), 'law': [b10.AUBL],
        'search': ['pemberton', 'pemberton western australia'],
    },
    'nz-north-canterbury': {
        'history': (
            'Anchored by the sheltered hills of Waipara Valley roughly an hour north of Christchurch alongside the surrounding plains, North Canterbury grew into a boutique South Island centre for Pinot Noir, Riesling and Chardonnay. It was registered as a New Zealand Geographical Indication in 2020.',
            [(2020, 'North Canterbury is registered as a geographical indication')],
            [NZ_NC, dict(t2.IPNZ)],
        ),
        'land': (
            OWN + 'the New Zealand Winegrowers regional guide.\n\n'
            'Where the Southern Alps meet extensive eastern lowlands, combining shallow, free-draining stony alluvial plain soils with Waipara Valley’s gravels and clays sheltered by surrounding hills. The cool, dry, sunny climate gives a long growing season.',
            [NZ_NC],
        ),
        'rules': b10.NZ_RULES('North Canterbury'), 'law': [b10.NZT],
        'search': ['north canterbury', 'north canterbury nz'],
    },
    'nz-waitaki-valley-north-otago': {
        'history': (
            'Stretching along the Waitaki River (known in Māori as Te Waitaki o Aoraki) between the Southern Alps and the Pacific Ocean on the border of South Canterbury and North Otago, this marginal cool-climate valley gained recognition for pure, finely structured Pinot Noir and aromatics. It was registered as a New Zealand Geographical Indication in 2018.',
            [(2018, 'Waitaki Valley North Otago is registered as a geographical indication')],
            [NZ_WV, dict(t2.IPNZ)],
        ),
        'land': (
            OWN + 'the New Zealand Winegrowers regional guide.\n\n'
            'Flanked by the cool South Pacific Ocean to the east and the Southern Alps to the west, tucked inside the mountains’ rain shadow. The very dry, cool climate reduces disease pressure over a long growing season, though spring and autumn frost remain constant risks.',
            [NZ_WV],
        ),
        'rules': b10.NZ_RULES('Waitaki Valley North Otago'), 'law': [b10.NZT],
        'search': ['waitaki valley', 'waitaki valley north otago', 'north otago'],
    },
    'za-piekenierskloof': {
        'history': (
            'High in the Citrusdal Mountain district of South Africa’s Olifants River region, Piekenierskloof is a defined Wine of Origin ward prized for old bush-vine Grenache and Chenin Blanc.',
            [],
            [WOSA_OR, WOSA_TD, WOSA_GG],
        ),
        'land': (
            OWN + 'the Wines of South Africa origin area guide and regional notes.\n\n'
            'An elevated mountain ward in the Citrusdal Mountain district of Olifants River, characterised by warm days and cold nights that preserve freshness in old-vine reds and whites.',
            [WOSA_OR, WOSA_TD],
        ),
        'rules': b10.ZA_RULES('Piekenierskloof'), 'law': t5s2.ZA_LAW,
        'search': ['piekenierskloof', 'piekenierskloof ward'],
    },
    'za-calitzdorp': {
        'history': (
            'Located along Route 62 in the Klein Karoo beneath the Swartberg and Outeniqua mountains, Calitzdorp became South Africa’s benchmark Wine of Origin district for Port-style fortified wines and dry reds made from Portuguese varieties led by Touriga Nacional.',
            [],
            [WOSA_WL, WOSA_KK, WOSA_TK],
        ),
        'land': (
            OWN + 'the Wines of South Africa Klein Karoo regional guides.\n\n'
            'Situated in the rugged Klein Karoo between high Western Cape mountain ranges, with cooler pockets near the Swartberg and Outeniqua slopes (such as Groenfontein) and fynbos clay, sandstone shale and calcium-carbonate soils well suited to Portuguese varieties.',
            [WOSA_WL, WOSA_KK],
        ),
        'rules': b10.ZA_RULES('Calitzdorp'), 'law': t5s2.ZA_LAW,
        'search': ['calitzdorp', 'calitzdorp klein karoo'],
    },
}


def apply(rid, x):
    p = f'data/regions/{rid}.json'
    d = load(p)
    text, dates, src = x['history']
    d['history'] = {'text': text, 'key_dates': [{'year': a, 'event': b} for a, b in dates], 'sources': src}
    d.setdefault('official_texts', {})['link'] = {'text': x['land'][0], 'lang': 'en', 'machine_translated': False, 'sources': x['land'][1]}
    d['styles'] = {
        **(d.get('styles') or {}),
        'rules': {'ageing': x['rules'], 'note': 'The geographical indication fixes the boundary and label rules, not a grape list, yield or ageing time.'},
        'sources': x['law'],
    }
    d['completeness']['missing'] = ['sommelier layer', 'soil units from an official soil map']
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')


def search_names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, x in OCEANIA4.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in OCEANIA4.items():
        apply(rid, x)
    search_names()
    print(len(OCEANIA4), 'regions')
