"""Tier 5, third list, group 12 (26 Dec 2026): nine wine regions of Australia and New Zealand.

Canberra District, Beechworth, King Valley, Geelong, Orange, Frankland River (Australia);
Canterbury, Nelson, Gisborne (New Zealand).

Run after t5_usa3.py, before build_curated.py. Safe to run again: every value is set, not appended.
All Wine Australia, Australian Wine, Great Southern Wine Producers Association and New Zealand
Winegrowers pages cited here were read on 26 December 2026. Existing GI registration years stay as they are.
"""
import json

import batch10_south as b10
import batch11_spain_italy as b11
import t2_south as t2
from batch9_usa import ROOT, load

S = lambda url, title, pub, tier='official': {'url': url, 'title': title, 'publisher': pub, 'accessed': '2026-12-26', 'tier': tier}
OWN = 'Summary, in our own words, of '

AU_GI = S('https://www.wineaustralia.com/australias-wine-sector/geographical-indications', 'Australian Geographical Indications', 'Wine Australia')
AU_DISC = S('https://www.wineaustralia.com/getmedia/598f7973-7adc-4706-be7e-54e5e35dac13/DIGI_Web_Discover-booklet-E.pdf', 'Discover Australian Wine Regions', 'Wine Australia')

CAN_W = S('https://www.australianwine.com/our-places/new-south-wales/canberra-district-wine-region', 'Canberra District wine region', 'Wine Australia')
BEE_W = S('https://www.australianwine.com/our-places/victoria/beechworth-wine-region', 'Beechworth wine region', 'Wine Australia')
BEE_S = S('https://www.wineaustralia.com/getmedia/712fa12c-180a-406d-95bb-e611c60f15c2/Beechworth-Snapshot-2021-22_1.pdf', 'Regional snapshot 2021-22 — Beechworth', 'Wine Australia')
KV_W = S('https://www.australianwine.com/our-places/victoria/king-valley-wine-region', 'King Valley wine region', 'Wine Australia')
KV_S = S('https://wineaustralia.com/getmedia/326b1777-7071-4953-9334-7c8066914824/King-Valley-Regional-Snapshot-2020.pdf', 'Regional snapshot 2020 — King Valley', 'Wine Australia')
GEE_W = S('https://www.australianwine.com/our-places/victoria/geelong-wine-region', 'Geelong wine region', 'Wine Australia')
GEE_S = S('https://wineaustralia.com/getmedia/cfecd620-2b57-424d-97cc-8ea65386172a/Geelong-Regional-Snapshot-2020.pdf', 'Regional snapshot 2020 — Geelong', 'Wine Australia')
ORA_W = S('https://www.australianwine.com/our-places/new-south-wales/orange-wine-region', 'Orange wine region', 'Wine Australia')
ORA_S = S('https://www.wineaustralia.com/getmedia/0b5b1de6-802c-4aa6-8df1-161cc1fa88b3/Orange-Snapshot-2021-22_2.pdf', 'Regional snapshot 2021-22 — Orange', 'Wine Australia')
FR_GSW = S('https://greatsouthernwine.org.au/frankland-river/', 'Frankland River', 'Great Southern Wine Producers Association')

NZ_NC = S('https://www.nzwine.com/en/regions/northcanterbury/', 'North Canterbury wine region', 'New Zealand Winegrowers')
NZ_NEL = S('https://www.nzwine.com/en/regions/nelson/', 'Nelson wine region', 'New Zealand Winegrowers')
NZ_GIS = S('https://www.nzwine.com/en/regions/gisborne/', 'Gisborne wine region', 'New Zealand Winegrowers')
NZ_CHD = S('https://www.nzwine.com/media/zwqn1nsq/chardonnay.pdf', 'New Zealand Chardonnay', 'New Zealand Winegrowers')
NZ_WST = S('https://www.nzwine.com/en/media/story/white-wine-stats/', 'New Zealand white wine fast stats & facts', 'New Zealand Winegrowers')

OCEANIA3 = {
    'au-canberra-district': {
        'history': (
            'Centered around Australia’s national capital and spanning both the Australian Capital Territory and surrounding New South Wales, the Canberra District built a reputation for cool-climate Riesling and spicy Shiraz. It was entered in Australia’s Register of Protected Geographical Indications in 1998.',
            [(1998, 'Canberra District is registered as a geographical indication')],
            [CAN_W, AU_GI],
        ),
        'land': (
            OWN + 'the Wine Australia region guide.\n\n'
            'An elevated, hilly region surrounding Canberra across the ACT and New South Wales, with vineyards mainly at 500 to 800 m (overall GI elevation 264 to 1,419 m) and 329 ha under vine. Its continental climate brings cold, crisp winters and very warm, dry summer days followed by cool nights, with most rain falling in autumn and winter.',
            [CAN_W, AU_DISC],
        ),
        'rules': b10.AU_RULES('Canberra District'), 'law': [b10.AUBL],
        'search': ['canberra', 'canberra district'],
    },
    'au-beechworth': {
        'history': (
            'Grown around the heritage gold-mining town of Beechworth in North East Victoria, the region became known for small, independent producers crafting concentrated Chardonnay, Pinot Noir and Shiraz. Beechworth was entered in the Register of Protected Names on 8 December 2000.',
            [(2000, 'Beechworth is registered as a geographical indication')],
            [BEE_W, AU_GI],
        ),
        'land': (
            OWN + 'the Wine Australia region guide and regional snapshot.\n\n'
            'A compact hillside region at the foothills of the Victorian Alps, about three hours north-east of Melbourne, with about 134 ha of vineyards across elevations of 204 to 1,045 m. Warm, sunny summer days and cool nights pair with old sandstone, gravel and granite soils over clay that naturally restrict vine vigour.',
            [BEE_W, BEE_S],
        ),
        'rules': b10.AU_RULES('Beechworth'), 'law': [b10.AUBL],
        'search': ['beechworth', 'beechworth victoria'],
    },
    'au-king-valley': {
        'history': (
            'Shaped by Italian migrant winemaking families in Victoria’s High Country, King Valley pioneered Australian Prosecco alongside Pinot Grigio and Sangiovese. It was entered in the Register of Protected Names on 12 October 2007.',
            [(2007, 'King Valley is registered as a geographical indication')],
            [KV_W, AU_GI],
        ),
        'land': (
            OWN + 'the Wine Australia region guide and regional snapshot.\n\n'
            'Following the King River at the foothills of the Alpine National Park in North East Victoria, King Valley covers 1,535 ha of vineyards. Its continental climate shifts from cold upper slopes to warmer valley floors, with cool evening breezes sweeping down from the high country.',
            [KV_W, KV_S],
        ),
        'rules': b10.AU_RULES('King Valley'), 'law': [b10.AUBL],
        'search': ['king valley', 'king valley victoria'],
    },
    'au-geelong': {
        'history': (
            'Located just over an hour south-west of Melbourne near the Great Ocean Road, Geelong is a family-owned cool-climate region inside the Port Phillip zone. It was registered as an Australian Geographical Indication in 1996.',
            [(1996, 'Geelong is registered as a geographical indication')],
            [GEE_W, AU_GI],
        ),
        'land': (
            OWN + 'the Wine Australia region guide and regional snapshot.\n\n'
            'Stretching from coastal slopes to inland volcanic plains (0 to 396 m) with 466 ha of vineyards, Geelong has a cool, dry maritime-to-Mediterranean climate moderated by winds from Port Phillip and Corio Bay. Soils are mainly sandy loam and basalt, and low rainfall concentrates flavours.',
            [GEE_W, GEE_S],
        ),
        'rules': b10.AU_RULES('Geelong'), 'law': [b10.AUBL],
        'search': ['geelong', 'geelong victoria'],
    },
    'au-orange': {
        'history': (
            'Centred on the city of Orange three-and-a-half hours west of Sydney, this high-altitude Central Ranges region has grown to more than 60 wineries. Orange was entered in the Register of Protected Names on 31 October 1997.',
            [(1997, 'Orange is registered as a geographical indication')],
            [ORA_W, AU_GI],
        ),
        'land': (
            OWN + 'the Wine Australia region guide and regional snapshot.\n\n'
            'Dominated by the extinct volcano Mount Canobolas, Orange is one of Australia’s highest wine regions, with vineyards mostly between 600 and 900 m (total GI range up to 1,390 m) and 1,075 ha planted. Its continental climate brings warm summer days, cool nights and dry autumn ripening.',
            [ORA_W, ORA_S],
        ),
        'rules': b10.AU_RULES('Orange'), 'law': [b10.AUBL],
        'search': ['orange', 'orange nsw', 'orange new south wales'],
    },
    'au-frankland-river': {
        'history': (
            'Identified in Professor Harold Olmo’s 1956 state report as promising for table wine alongside Mount Barker, Frankland River developed into the largest-planted sub-region of Western Australia’s Great Southern. It was registered as a geographical indication in 2000.',
            [(1956, 'Olmo report highlights Frankland River for table wine'), (2000, 'Frankland River is registered as a geographical indication')],
            [FR_GSW, AU_GI],
        ),
        'land': (
            OWN + 'the Great Southern Wine Producers Association sub-region guide.\n\n'
            'An inland, northerly sub-region of the Great Southern with about 1,600 ha under vine. Long, sunny warm days and cool nights give a Mediterranean climate moderated by inland-reaching sea breezes. Soils are ironstone gravels and duplex sandy loams over clay sub-soils derived from granitic outcrops.',
            [FR_GSW],
        ),
        'rules': b10.AU_RULES('Frankland River'), 'law': [b10.AUBL],
        'search': ['frankland river', 'frankland river western australia'],
    },
    'nz-canterbury': {
        'history': (
            'Spanning the Canterbury Plains around Christchurch and the sheltered hills of North Canterbury and Waipara Valley, Canterbury grew into one of New Zealand’s key cool-climate regions for Pinot Noir, Riesling and Chardonnay. Canterbury was registered as a New Zealand Geographical Indication in 2018.',
            [(2018, 'Canterbury is registered as a geographical indication')],
            [NZ_NC, dict(t2.IPNZ)],
        ),
        'land': (
            OWN + 'the New Zealand Winegrowers regional guide.\n\n'
            'Where the Southern Alps meet the extensive lowlands around Christchurch, the Canterbury Plains have shallow, free-draining stony soils with alluvial deposits from braided rivers, while Waipara Valley to the north has gravels and clays sheltered by surrounding hills. The cool, dry, sunny climate gives a long growing season.',
            [NZ_NC],
        ),
        'rules': b10.NZ_RULES('Canterbury'), 'law': [b10.NZT],
        'search': ['canterbury', 'canterbury new zealand'],
    },
    'nz-nelson': {
        'history': (
            'At the sunny northern tip of the South Island, Nelson’s early pioneers planted vineyards in the Moutere Hills and on the coastal Waimea Plains, building a boutique wine region alongside its long horticultural tradition. Nelson was registered as a New Zealand Geographical Indication in 2018.',
            [(2018, 'Nelson is registered as a geographical indication')],
            [NZ_NEL, dict(t2.IPNZ)],
        ),
        'land': (
            OWN + 'the New Zealand Winegrowers regional guide.\n\n'
            'On the northern tip of the South Island, Nelson enjoys high sunshine hours and a sheltered, moderating coastal climate across two contrasting sub-areas: the Moutere Hills, giving structured Pinot Noir and complex Chardonnay, and the Waimea Plains, where stony alluvial soils and maritime breezes produce lighter, fresher, flinty wines.',
            [NZ_NEL],
        ),
        'rules': b10.NZ_RULES('Nelson'), 'law': [b10.NZT],
        'search': ['nelson', 'nelson new zealand'],
    },
    'nz-gisborne': {
        'history': (
            'On the East Coast of the North Island—the first place in New Zealand to see the sunrise—Gisborne became known as a leading source of ripe New Zealand Chardonnay and aromatic whites. It was registered as a New Zealand Geographical Indication in 2018.',
            [(2018, 'Gisborne is registered as a geographical indication')],
            [NZ_GIS, dict(t2.IPNZ)],
        ),
        'land': (
            OWN + 'the New Zealand Winegrowers regional guide.\n\n'
            'Regularly recording some of New Zealand’s highest sunshine hours and temperatures, Gisborne is often the first region harvested. Key sites include the free-draining, limestone-influenced “Golden Slope” escarpment for Chardonnay, and warmer inland Patutahi (about a third of the region’s vines) with low rainfall and sloping clay and silt soils suited to Gewürztraminer.',
            [NZ_GIS],
        ),
        'rules': b10.NZ_RULES('Gisborne'), 'law': [b10.NZT],
        'search': ['gisborne', 'gisborne new zealand'],
    },
}

SHORT = {
    'nz-nelson': 'An unranked selection of wineries from the New Zealand Winegrowers Nelson winery directory, read in December 2026; the directory carries no publication date. Each name shows its own source.',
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


def producers():
    for rid, note in SHORT.items():
        p = ROOT / f'data/wines/{rid}.json'
        w = json.loads(p.read_text('utf8'))
        w['producers']['selection_note'] = note
        p.write_text(json.dumps(w, ensure_ascii=False, separators=(',', ':')), 'utf8')


def search_names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, x in OCEANIA3.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in OCEANIA3.items():
        apply(rid, x)
    producers()
    search_names()
    print(len(OCEANIA3), 'regions')
