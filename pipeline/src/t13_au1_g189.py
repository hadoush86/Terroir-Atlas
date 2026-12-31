"""Tier 13, Australia Pack 1 — All 33 remaining State, Super Zone & Zone GIs,
group 189 (31 Dec 2026): +33 curated guides (2,241 curated total; Australia 68/113 —
all 8 State/Territory GIs, both Super Zones & all 26 Zones 100% COMPLETE).

Covers all 33 uncurated top-level Australian Geographical Indications on the Wine Australia
Register of Protected Geographical Indications and Other Terms (Wine Australia Act 2013):
  - State / Territory GIs (7, entered 26 January 1994; Tasmania already curated):
      Australian Capital Territory, New South Wales, Northern Territory, Queensland,
      South Australia, Victoria, Western Australia
  - Super Zone GIs (2, entered 1996):
      Adelaide (27 December 1996), South Eastern Australia (1 May 1996)
  - Zone GIs (24, entered 1996; Hunter Valley & Gippsland already curated):
      Barossa, Big Rivers, Central Ranges, Central Victoria, Central Western Australia,
      Eastern Plains Inland and North of Western Australia, Far North, Fleurieu,
      Greater Perth, Limestone Coast, Lower Murray, Mount Lofty Ranges,
      North East Victoria, North West Victoria, Northern Rivers, Northern Slopes,
      Port Phillip, South Coast, South West Australia, Southern New South Wales,
      The Peninsulas, West Australian South East Coastal, Western Plains, Western Victoria

Sources (official only, accessed 2026-12-31):
  - Register of Protected GIs and Other Terms: Australian geographical indications
    (Geographical Indications Committee, Wine Australia Act 2013), Wine Australia
  - Geographical Indications (Australian wine GI hierarchy), Wine Australia
  - The blending rules (85% single-GI origin rule, Wine Australia Regulations 2018), Wine Australia

Run after t13_ch3_g188.py, before build_curated.py. Safe to run again: idempotent.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT

ACC_AU = '2026-12-31'

AU_GI_REG = {
    'url': 'https://wineaustralia.com/labelling/register-of-protected-gis-and-other-terms/geographical-indications',
    'title': 'Register of Protected GIs and Other Terms: Australian geographical indications',
    'publisher': 'Wine Australia (Geographical Indications Committee)',
    'accessed': ACC_AU,
    'tier': 'official',
}
AU_GI_INFO = {
    'url': 'https://www.wineaustralia.com/australias-wine-sector/geographical-indications',
    'title': 'Geographical Indications — Australian wine GI system (Wine Australia Act 2013)',
    'publisher': 'Wine Australia',
    'accessed': ACC_AU,
    'tier': 'official',
}
AU_BLEND = {
    'url': 'https://www.wineaustralia.com/labelling/further-information/the-blending-rules',
    'title': 'The blending rules — 85% single-GI origin rule (Wine Australia Regulations 2018)',
    'publisher': 'Wine Australia',
    'accessed': ACC_AU,
    'tier': 'official',
}
SRCS_AU = [AU_GI_REG, AU_GI_INFO, AU_BLEND]

AU_RULE_BASE = (
    'Registered on the Wine Australia Register of Protected Geographical Indications and Other Terms '
    'under the Wine Australia Act 2013. Under the Wine Australia Regulations 2018 (Label Integrity '
    'Program), a wine bearing a single Australian GI must contain at least 85% grapes grown within '
    'that GI; Australian GI law defines geographical origin only and sets no restriction on grape '
    'varieties, yields or winemaking styles.'
)

AU_NO_SINGLE_GRAPE = (
    'Australian Geographical Indication law (Wine Australia Act 2013) defines geographical origin '
    'only and sets no prescribed grape list for this GI; any Vitis vinifera variety may be used '
    'subject to the 85% origin rule.'
)

# Each entry:
#   id, local, lvl_label, reg_date, reg_year, area_txt, try_list, aliases
AU_PACK1 = [
    # --- 7 State / Territory GIs (entered 26 January 1994) ---
    (
        'au-australian-capital-territory', 'Australian Capital Territory', 'State GI',
        '26 January 1994', 1994,
        'Australian Capital Territory, southeastern Australia (encompassing the ACT portion of the Canberra District)',
        [
            {'id': 'au-canberra-district', 'why': 'Key cool-climate wine region straddling the ACT and NSW'},
            {'id': 'au-new-south-wales', 'why': 'Surrounding New South Wales State GI'},
            {'id': 'au-southern-new-south-wales', 'why': 'Surrounding Southern New South Wales Zone GI'},
        ],
        ['Australian Capital Territory', 'ACT GI', 'Australian Capital Territory GI'],
    ),
    (
        'au-new-south-wales', 'New South Wales', 'State GI',
        '26 January 1994', 1994,
        'State of New South Wales, southeastern Australia',
        [
            {'id': 'au-hunter-valley', 'why': 'Historic New South Wales Zone GI'},
            {'id': 'au-orange', 'why': 'High-altitude Central Ranges Region GI in NSW'},
            {'id': 'au-south-eastern-australia', 'why': 'Encompassing South Eastern Australia Super Zone GI'},
        ],
        ['New South Wales', 'NSW', 'New South Wales GI'],
    ),
    (
        'au-northern-territory', 'Northern Territory', 'State GI',
        '26 January 1994', 1994,
        'Northern Territory, central and northern Australia',
        [
            {'id': 'au-south-australia', 'why': 'Adjacent South Australia State GI'},
            {'id': 'au-western-australia', 'why': 'Adjacent Western Australia State GI'},
            {'id': 'au-queensland', 'why': 'Adjacent Queensland State GI'},
        ],
        ['Northern Territory', 'Northern Territory GI'],
    ),
    (
        'au-queensland', 'Queensland', 'State GI',
        '26 January 1994', 1994,
        'State of Queensland, northeastern Australia (including Granite Belt and South Burnett)',
        [
            {'id': 'au-granite-belt', 'why': 'High-altitude Queensland Region GI'},
            {'id': 'au-new-south-wales', 'why': 'Adjacent southern State GI'},
            {'id': 'au-south-eastern-australia', 'why': 'Super Zone GI covering southern Queensland'},
        ],
        ['Queensland', 'QLD', 'Queensland GI'],
    ),
    (
        'au-south-australia', 'South Australia', 'State GI',
        '26 January 1994', 1994,
        'State of South Australia (encompassing Barossa, Fleurieu, Limestone Coast, Mount Lofty Ranges, Lower Murray, Far North and The Peninsulas zones)',
        [
            {'id': 'au-barossa-valley', 'why': 'Flagship South Australian Region GI'},
            {'id': 'au-mclaren-vale', 'why': 'Flagship Fleurieu Region GI in South Australia'},
            {'id': 'au-coonawarra', 'why': 'Flagship Limestone Coast Region GI in South Australia'},
        ],
        ['South Australia', 'South Australia GI'],
    ),
    (
        'au-victoria', 'Victoria', 'State GI',
        '26 January 1994', 1994,
        'State of Victoria, southeastern Australia (encompassing Port Phillip, Central, North East, North West, Western Victoria and Gippsland zones)',
        [
            {'id': 'au-yarra-valley', 'why': 'Flagship Port Phillip Region GI in Victoria'},
            {'id': 'au-mornington-peninsula', 'why': 'Cool-climate Port Phillip Region GI in Victoria'},
            {'id': 'au-heathcote', 'why': 'Flagship Central Victoria Region GI'},
        ],
        ['Victoria', 'Victoria Australia', 'Victoria GI'],
    ),
    (
        'au-western-australia', 'Western Australia', 'State GI',
        '26 January 1994', 1994,
        'State of Western Australia (encompassing South West Australia, Greater Perth, Central WA, Eastern Plains Inland & North, and WA South East Coastal zones)',
        [
            {'id': 'au-margaret-river', 'why': 'Flagship South West Australia Region GI'},
            {'id': 'au-great-southern', 'why': 'Cool-climate South West Australia Region GI'},
            {'id': 'au-south-west-australia', 'why': 'Primary Western Australian Zone GI'},
        ],
        ['Western Australia', 'WA GI', 'Western Australia GI'],
    ),

    # --- 2 Super Zone GIs (entered 1996) ---
    (
        'au-adelaide', 'Adelaide', 'Super zone',
        '27 December 1996', 1996,
        'Adelaide Super Zone in South Australia, encompassing the Barossa, Fleurieu and Mount Lofty Ranges zones',
        [
            {'id': 'au-barossa', 'why': 'Constituent Barossa Zone GI'},
            {'id': 'au-fleurieu', 'why': 'Constituent Fleurieu Zone GI'},
            {'id': 'au-mount-lofty-ranges', 'why': 'Constituent Mount Lofty Ranges Zone GI'},
        ],
        ['Adelaide', 'Adelaide Super Zone', 'Adelaide GI'],
    ),
    (
        'au-south-eastern-australia', 'South Eastern Australia', 'Super zone',
        '1 May 1996', 1996,
        'South Eastern Australia Super Zone spanning New South Wales, Victoria, Tasmania, the ACT, and parts of South Australia and Queensland',
        [
            {'id': 'au-south-australia', 'why': 'Major State GI overlapping South Eastern Australia'},
            {'id': 'au-victoria', 'why': 'Constituent Victoria State GI'},
            {'id': 'au-new-south-wales', 'why': 'Constituent New South Wales State GI'},
        ],
        ['South Eastern Australia', 'South Eastern Australia Super Zone', 'SEA GI'],
    ),

    # --- 24 Zone GIs (entered 1996) ---
    (
        'au-barossa', 'Barossa', 'Zone',
        '27 December 1996', 1996,
        'Barossa Zone in South Australia, uniting the Barossa Valley and Eden Valley regions (including High Eden)',
        [
            {'id': 'au-barossa-valley', 'why': 'Constituent Barossa Valley Region GI'},
            {'id': 'au-eden-valley', 'why': 'Constituent Eden Valley Region GI'},
            {'id': 'au-adelaide', 'why': 'Encompassing Adelaide Super Zone GI'},
        ],
        ['Barossa', 'Barossa Zone', 'Barossa GI'],
    ),
    (
        'au-big-rivers', 'Big Rivers', 'Zone',
        '1 May 1996', 1996,
        'Big Rivers Zone in southwestern New South Wales (including Murray Darling, Perricoota, Riverina and Swan Hill)',
        [
            {'id': 'au-new-south-wales', 'why': 'Encompassing New South Wales State GI'},
            {'id': 'au-north-west-victoria', 'why': 'Adjacent Murray River Zone GI in Victoria'},
            {'id': 'au-lower-murray', 'why': 'Downstream Murray River Zone GI in South Australia'},
        ],
        ['Big Rivers', 'Big Rivers Zone', 'Big Rivers NSW'],
    ),
    (
        'au-central-ranges', 'Central Ranges', 'Zone',
        '1 May 1996', 1996,
        'Central Ranges Zone in central New South Wales (including Cowra, Mudgee and Orange)',
        [
            {'id': 'au-orange', 'why': 'Constituent high-altitude Orange Region GI'},
            {'id': 'au-mudgee', 'why': 'Constituent Mudgee Region GI'},
            {'id': 'au-new-south-wales', 'why': 'Encompassing New South Wales State GI'},
        ],
        ['Central Ranges', 'Central Ranges Zone', 'Central Ranges NSW'],
    ),
    (
        'au-central-victoria', 'Central Victoria', 'Zone',
        '1 May 1996', 1996,
        'Central Victoria Zone (including Bendigo, Goulburn Valley, Heathcote, Nagambie Lakes, Strathbogie Ranges and Upper Goulburn)',
        [
            {'id': 'au-heathcote', 'why': 'Constituent Heathcote Region GI'},
            {'id': 'au-goulburn-valley', 'why': 'Constituent Goulburn Valley Region GI'},
            {'id': 'au-victoria', 'why': 'Encompassing Victoria State GI'},
        ],
        ['Central Victoria', 'Central Victoria Zone', 'Central Victoria GI'],
    ),
    (
        'au-central-western-australia', 'Central Western Australia', 'Zone',
        '1 May 1996', 1996,
        'Central Western Australia Zone in inland southwestern Western Australia',
        [
            {'id': 'au-western-australia', 'why': 'Encompassing Western Australia State GI'},
            {'id': 'au-greater-perth', 'why': 'Adjacent coastal Greater Perth Zone GI'},
            {'id': 'au-south-west-australia', 'why': 'Adjacent South West Australia Zone GI'},
        ],
        ['Central Western Australia', 'Central Western Australia Zone'],
    ),
    (
        'au-eastern-plains-inland-and-north-of-western-australia',
        'Eastern Plains, Inland and North of Western Australia', 'Zone',
        '1 May 1996', 1996,
        'Eastern Plains, Inland and North of Western Australia Zone covering interior and northern Western Australia',
        [
            {'id': 'au-western-australia', 'why': 'Encompassing Western Australia State GI'},
            {'id': 'au-central-western-australia', 'why': 'Adjacent Central Western Australia Zone GI'},
            {'id': 'au-west-australian-south-east-coastal', 'why': 'Adjacent WA South East Coastal Zone GI'},
        ],
        ['Eastern Plains, Inland and North of Western Australia', 'Eastern Plains Inland and North of Western Australia'],
    ),
    (
        'au-far-north', 'Far North', 'Zone',
        '27 December 1996', 1996,
        'Far North Zone in northern South Australia (including Southern Flinders Ranges)',
        [
            {'id': 'au-south-australia', 'why': 'Encompassing South Australia State GI'},
            {'id': 'au-clare-valley', 'why': 'Neighbouring South Australian Region GI immediately south'},
            {'id': 'au-mount-lofty-ranges', 'why': 'Adjacent Mount Lofty Ranges Zone GI'},
        ],
        ['Far North', 'Far North Zone', 'Far North South Australia'],
    ),
    (
        'au-fleurieu', 'Fleurieu', 'Zone',
        '27 December 1996', 1996,
        'Fleurieu Zone in South Australia (including Currency Creek, Kangaroo Island, Langhorne Creek, McLaren Vale and Southern Fleurieu)',
        [
            {'id': 'au-mclaren-vale', 'why': 'Constituent McLaren Vale Region GI'},
            {'id': 'au-langhorne-creek', 'why': 'Constituent Langhorne Creek Region GI'},
            {'id': 'au-adelaide', 'why': 'Encompassing Adelaide Super Zone GI'},
        ],
        ['Fleurieu', 'Fleurieu Zone', 'Fleurieu Peninsula GI'],
    ),
    (
        'au-greater-perth', 'Greater Perth', 'Zone',
        '1 May 1996', 1996,
        'Greater Perth Zone in Western Australia (including Peel, Perth Hills, Swan District and Swan Valley)',
        [
            {'id': 'au-western-australia', 'why': 'Encompassing Western Australia State GI'},
            {'id': 'au-south-west-australia', 'why': 'Adjacent South West Australia Zone GI'},
            {'id': 'au-margaret-river', 'why': 'Major Western Australian Region GI to the south'},
        ],
        ['Greater Perth', 'Greater Perth Zone', 'Greater Perth GI'],
    ),
    (
        'au-limestone-coast', 'Limestone Coast', 'Zone',
        '27 December 1996', 1996,
        'Limestone Coast Zone in southeastern South Australia (including Coonawarra, Mount Benson, Mount Gambier, Padthaway, Robe and Wrattonbully)',
        [
            {'id': 'au-coonawarra', 'why': 'Constituent Coonawarra Region GI'},
            {'id': 'au-padthaway', 'why': 'Constituent Padthaway Region GI'},
            {'id': 'au-wrattonbully', 'why': 'Constituent Wrattonbully Region GI'},
        ],
        ['Limestone Coast', 'Limestone Coast Zone', 'Limestone Coast GI'],
    ),
    (
        'au-lower-murray', 'Lower Murray', 'Zone',
        '7 December 1996', 1996,
        'Lower Murray Zone in eastern South Australia (including the Riverland Region)',
        [
            {'id': 'au-south-australia', 'why': 'Encompassing South Australia State GI'},
            {'id': 'au-barossa', 'why': 'Adjacent western South Australian Zone GI'},
            {'id': 'au-north-west-victoria', 'why': 'Adjacent upstream Murray River Zone GI'},
        ],
        ['Lower Murray', 'Lower Murray Zone', 'Lower Murray GI'],
    ),
    (
        'au-mount-lofty-ranges', 'Mount Lofty Ranges', 'Zone',
        '27 December 1996', 1996,
        'Mount Lofty Ranges Zone in South Australia (including Adelaide Hills, Adelaide Plains, Clare Valley, Lenswood and Piccadilly Valley)',
        [
            {'id': 'au-adelaide-hills', 'why': 'Constituent Adelaide Hills Region GI'},
            {'id': 'au-clare-valley', 'why': 'Constituent Clare Valley Region GI'},
            {'id': 'au-adelaide', 'why': 'Encompassing Adelaide Super Zone GI'},
        ],
        ['Mount Lofty Ranges', 'Mount Lofty Ranges Zone', 'Mt Lofty Ranges'],
    ),
    (
        'au-north-east-victoria', 'North East Victoria', 'Zone',
        '1 May 1996', 1996,
        'North East Victoria Zone (including Alpine Valleys, Beechworth, Glenrowan, King Valley and Rutherglen)',
        [
            {'id': 'au-rutherglen', 'why': 'Constituent Rutherglen Region GI'},
            {'id': 'au-beechworth', 'why': 'Constituent Beechworth Region GI'},
            {'id': 'au-king-valley', 'why': 'Constituent King Valley Region GI'},
        ],
        ['North East Victoria', 'North East Victoria Zone', 'Northeast Victoria'],
    ),
    (
        'au-north-west-victoria', 'North West Victoria', 'Zone',
        '1 May 1996', 1996,
        'North West Victoria Zone along the Murray River in northwestern Victoria',
        [
            {'id': 'au-victoria', 'why': 'Encompassing Victoria State GI'},
            {'id': 'au-big-rivers', 'why': 'Adjacent Murray River Zone GI across the NSW border'},
            {'id': 'au-lower-murray', 'why': 'Adjacent downstream Murray River Zone GI in South Australia'},
        ],
        ['North West Victoria', 'North West Victoria Zone', 'Northwest Victoria'],
    ),
    (
        'au-northern-rivers', 'Northern Rivers', 'Zone',
        '1 May 1996', 1996,
        'Northern Rivers Zone in coastal northeastern New South Wales (including Hastings River)',
        [
            {'id': 'au-new-south-wales', 'why': 'Encompassing New South Wales State GI'},
            {'id': 'au-northern-slopes', 'why': 'Adjacent inland Northern Slopes Zone GI'},
            {'id': 'au-hunter-valley', 'why': 'Neighbouring coastal NSW Zone GI to the south'},
        ],
        ['Northern Rivers', 'Northern Rivers Zone', 'Northern Rivers NSW'],
    ),
    (
        'au-northern-slopes', 'Northern Slopes', 'Zone',
        '1 May 1996', 1996,
        'Northern Slopes Zone in inland northern New South Wales (including New England Australia)',
        [
            {'id': 'au-new-south-wales', 'why': 'Encompassing New South Wales State GI'},
            {'id': 'au-northern-rivers', 'why': 'Adjacent coastal Northern Rivers Zone GI'},
            {'id': 'au-granite-belt', 'why': 'Adjacent high-altitude Queensland Region GI to the north'},
        ],
        ['Northern Slopes', 'Northern Slopes Zone', 'Northern Slopes NSW'],
    ),
    (
        'au-port-phillip', 'Port Phillip', 'Zone',
        '1 May 1996', 1996,
        'Port Phillip Zone surrounding Melbourne in southern Victoria (including Geelong, Macedon Ranges, Mornington Peninsula, Sunbury and Yarra Valley)',
        [
            {'id': 'au-yarra-valley', 'why': 'Constituent Yarra Valley Region GI'},
            {'id': 'au-mornington-peninsula', 'why': 'Constituent Mornington Peninsula Region GI'},
            {'id': 'au-geelong', 'why': 'Constituent Geelong Region GI'},
        ],
        ['Port Phillip', 'Port Phillip Zone', 'Port Phillip GI'],
    ),
    (
        'au-south-coast', 'South Coast', 'Zone',
        '1 May 1996', 1996,
        'South Coast Zone in coastal southeastern New South Wales (including Shoalhaven Coast and Southern Highlands)',
        [
            {'id': 'au-new-south-wales', 'why': 'Encompassing New South Wales State GI'},
            {'id': 'au-southern-new-south-wales', 'why': 'Adjacent inland Southern New South Wales Zone GI'},
            {'id': 'au-hunter-valley', 'why': 'Coastal NSW Zone GI to the north'},
        ],
        ['South Coast', 'South Coast (NSW)', 'South Coast Zone', 'South Coast NSW'],
    ),
    (
        'au-south-west-australia', 'South West Australia', 'Zone',
        '1 May 1996', 1996,
        'South West Australia Zone in southwestern Western Australia (including Margaret River, Great Southern, Pemberton, Blackwood Valley, Geographe and Manjimup)',
        [
            {'id': 'au-margaret-river', 'why': 'Constituent Margaret River Region GI'},
            {'id': 'au-great-southern', 'why': 'Constituent Great Southern Region GI'},
            {'id': 'au-pemberton', 'why': 'Constituent Pemberton Region GI'},
        ],
        ['South West Australia', 'South West Australia Zone', 'Southwest Australia'],
    ),
    (
        'au-southern-new-south-wales', 'Southern New South Wales', 'Zone',
        '1 May 1996', 1996,
        'Southern New South Wales Zone in southern inland NSW (including Canberra District, Gundagai, Hilltops and Tumbarumba)',
        [
            {'id': 'au-canberra-district', 'why': 'Constituent Canberra District Region GI'},
            {'id': 'au-tumbarumba', 'why': 'Constituent cool-climate Tumbarumba Region GI'},
            {'id': 'au-hilltops', 'why': 'Constituent Hilltops Region GI'},
        ],
        ['Southern New South Wales', 'Southern NSW', 'Southern New South Wales Zone'],
    ),
    (
        'au-the-peninsulas', 'The Peninsulas', 'Zone',
        '27 December 1996', 1996,
        'The Peninsulas Zone in South Australia covering the Eyre and Yorke peninsulas',
        [
            {'id': 'au-south-australia', 'why': 'Encompassing South Australia State GI'},
            {'id': 'au-fleurieu', 'why': 'Coastal South Australian Zone GI across Gulf St Vincent'},
            {'id': 'au-far-north', 'why': 'Adjacent northern South Australian Zone GI'},
        ],
        ['The Peninsulas', 'The Peninsulas Zone', 'Peninsulas South Australia'],
    ),
    (
        'au-west-australian-south-east-coastal', 'West Australian South East Coastal', 'Zone',
        '1 May 1996', 1996,
        'West Australian South East Coastal Zone along the southeastern coast of Western Australia',
        [
            {'id': 'au-western-australia', 'why': 'Encompassing Western Australia State GI'},
            {'id': 'au-south-west-australia', 'why': 'Adjacent western South West Australia Zone GI'},
            {'id': 'au-great-southern', 'why': 'Neighbouring southern coastal Region GI'},
        ],
        ['West Australian South East Coastal', 'WA South East Coastal', 'West Australian South East Coastal Zone'],
    ),
    (
        'au-western-plains', 'Western Plains', 'Zone',
        '1 May 1996', 1996,
        'Western Plains Zone in central-western New South Wales',
        [
            {'id': 'au-new-south-wales', 'why': 'Encompassing New South Wales State GI'},
            {'id': 'au-central-ranges', 'why': 'Adjacent eastern Central Ranges Zone GI'},
            {'id': 'au-big-rivers', 'why': 'Adjacent southern Big Rivers Zone GI'},
        ],
        ['Western Plains', 'Western Plains Zone', 'Western Plains NSW'],
    ),
    (
        'au-western-victoria', 'Western Victoria', 'Zone',
        '1 May 1996', 1996,
        'Western Victoria Zone (including Grampians, Great Western, Henty and Pyrenees)',
        [
            {'id': 'au-grampians', 'why': 'Constituent Grampians Region GI'},
            {'id': 'au-pyrenees', 'why': 'Constituent Pyrenees Region GI'},
            {'id': 'au-victoria', 'why': 'Encompassing Victoria State GI'},
        ],
        ['Western Victoria', 'Western Victoria Zone', 'Western Victoria GI'],
    ),
]


def apply_regions_and_search():
    sp = ROOT / 'data/web/search.json'
    sj = json.loads(sp.read_text('utf8'))
    by_s = {(x['k'], x['id']): x for x in sj}

    for (rid, local, lvl_label, reg_date, reg_year, area_txt, _trylist, aliases) in AU_PACK1:
        p = ROOT / f'data/regions/{rid}.json'
        d = json.loads(p.read_text('utf8'))
        d['history'] = {
            'text': (
                f'{local} is a statutory Australian {lvl_label} entered on the Wine Australia Register of '
                f'Protected Geographical Indications and Other Terms on {reg_date} under Australia’s GI '
                f'system (Wine Australia Act 2013), covering {area_txt}.'
            ),
            'key_dates': [
                {'year': reg_year, 'event': f'Entered on the Wine Australia Register of Protected Geographical Indications ({reg_date})'},
                {'year': 2013, 'event': 'Wine Australia Act 2013 enacted continuing statutory protection of Australian Geographical Indications'},
            ],
            'sources': SRCS_AU,
        }
        p.write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')

        if ('region', rid) in by_s:
            se = by_s['region', rid]
            norms = list(se.get('n', []))
            for a in aliases:
                na = b11.norm(a)
                if na not in norms:
                    norms.append(na)
            se['n'] = norms
            if rid == 'au-south-coast':
                se['t'] = 'South Coast (NSW)'

    sp.write_text(json.dumps(sj, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    apply_regions_and_search()
    print(f'{len(AU_PACK1)} Australia Pack 1 State/Super Zone/Zone GIs updated')
