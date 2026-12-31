"""Tier 13, Australia Pack 3 — Final 23 New South Wales (14), Victoria (8) & Queensland (1)
Regions and Sub-regions, group 191 (31 Dec 2026): +23 curated guides (2,286 curated total;
AUSTRALIA 113/113 100% COMPLETE).

Covers all 23 remaining uncurated Australian Geographical Indications on the Wine Australia
Register of Protected Geographical Indications and Other Terms (Wine Australia Act 2013):
  - New South Wales (14):
      Big Rivers Zone (4): Murray Darling (16 Jun 1997), Perricoota (25 Mar 1999),
        Riverina (12 Nov 1998), Swan Hill (11 Jun 1996)
      Central Ranges Zone (1): Cowra (16 Oct 1998)
      Hunter Valley Zone (4): Broke Fordwich (Sub-region, 2 Sep 1997), Hunter (18 Mar 1997),
        Pokolbin (Sub-region, 29 Jul 2010), Upper Hunter Valley (Sub-region, 29 Jul 2010)
      Northern Rivers Zone (1): Hastings River (25 Mar 1999)
      Northern Slopes Zone (1): New England Australia (23 Jan 2008)
      South Coast Zone (2): Shoalhaven Coast (6 Aug 2002), Southern Highlands (25 Mar 2002)
      Southern New South Wales Zone (1): Gundagai (25 Mar 2002)
  - Victoria (8):
      Central Victoria Zone (4): Bendigo (27 Jun 2001), Nagambie Lakes (Sub-region, 9 Apr 2001),
        Strathbogie Ranges (25 Mar 2002), Upper Goulburn (14 Oct 2003)
      North East Victoria Zone (1): Glenrowan (14 Oct 2003)
      Port Phillip Zone (1): Sunbury (10 Dec 1998)
      Western Victoria Zone (2): Great Western (Sub-region, 5 Apr 2007), Henty (24 Aug 2000)
  - Queensland (1):
      Queensland State GI (1): South Burnett (8 Dec 2000)

Sources (official only, accessed 2026-12-31):
  - Register of Protected GIs and Other Terms: Australian geographical indications
    (Geographical Indications Committee, Wine Australia Act 2013), Wine Australia
  - Geographical Indications (Australian wine GI hierarchy), Wine Australia
  - The blending rules (85% single-GI origin rule, Wine Australia Regulations 2018), Wine Australia

Run after t13_au2_g190.py, before build_curated.py. Safe to run again: idempotent.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT
from t13_au1_g189 import AU_GI_REG, AU_NO_SINGLE_GRAPE, AU_RULE_BASE, SRCS_AU

# Each entry:
#   id, local, lvl_label, reg_date, reg_year, area_txt, try_list, aliases
AU_PACK3 = [
    # --- New South Wales (14) ---
    (
        'au-murray-darling', 'Murray Darling', 'Region',
        '16 June 1997', 1997,
        'Murray Darling Region straddling southwestern New South Wales (Big Rivers Zone) and northwestern Victoria along the Murray and Darling rivers',
        [
            {'id': 'au-big-rivers', 'why': 'Parent Big Rivers Zone GI'},
            {'id': 'au-swan-hill', 'why': 'Adjacent Murray River Region GI'},
            {'id': 'au-riverland', 'why': 'Downstream Murray River Region GI in South Australia'},
        ],
        ['Murray Darling', 'Murray-Darling', 'Murray Darling GI'],
    ),
    (
        'au-perricoota', 'Perricoota', 'Region',
        '25 March 1999', 1999,
        'Perricoota Region within the Big Rivers Zone along the Murray River in southern New South Wales',
        [
            {'id': 'au-big-rivers', 'why': 'Parent Big Rivers Zone GI'},
            {'id': 'au-swan-hill', 'why': 'Adjacent downstream Big Rivers Region GI'},
            {'id': 'au-goulburn-valley', 'why': 'Neighbouring Victorian Region GI across the Murray River'},
        ],
        ['Perricoota', 'Perricoota GI', 'Perricoota NSW'],
    ),
    (
        'au-riverina', 'Riverina', 'Region',
        '12 November 1998', 1998,
        'Riverina Region within the Big Rivers Zone in southwestern New South Wales',
        [
            {'id': 'au-big-rivers', 'why': 'Parent Big Rivers Zone GI'},
            {'id': 'au-gundagai', 'why': 'Adjacent Southern New South Wales Region GI to the east'},
            {'id': 'au-hilltops', 'why': 'Neighbouring Southern New South Wales Region GI'},
        ],
        ['Riverina', 'Riverina GI', 'Riverina NSW'],
    ),
    (
        'au-swan-hill', 'Swan Hill', 'Region',
        '11 June 1996', 1996,
        'Swan Hill Region straddling southwestern New South Wales (Big Rivers Zone) and northwestern Victoria along the Murray River',
        [
            {'id': 'au-big-rivers', 'why': 'Parent Big Rivers Zone GI'},
            {'id': 'au-murray-darling', 'why': 'Adjacent downstream Murray River Region GI'},
            {'id': 'au-perricoota', 'why': 'Adjacent upstream Big Rivers Region GI'},
        ],
        ['Swan Hill', 'Swan Hill GI', 'Swan Hill NSW'],
    ),
    (
        'au-cowra', 'Cowra', 'Region',
        '16 October 1998', 1998,
        'Cowra Region within the Central Ranges Zone in central New South Wales',
        [
            {'id': 'au-central-ranges', 'why': 'Parent Central Ranges Zone GI'},
            {'id': 'au-orange', 'why': 'Adjacent Central Ranges Region GI to the north'},
            {'id': 'au-hilltops', 'why': 'Adjacent Southern New South Wales Region GI to the south'},
        ],
        ['Cowra', 'Cowra GI', 'Cowra NSW'],
    ),
    (
        'au-broke-fordwich', 'Broke Fordwich', 'Sub-region',
        '2 September 1997', 1997,
        'Broke Fordwich Sub-region within the Hunter Region in the Hunter Valley Zone, New South Wales',
        [
            {'id': 'au-hunter', 'why': 'Encompassing Hunter Region GI'},
            {'id': 'au-pokolbin', 'why': 'Adjacent Hunter Sub-region GI'},
            {'id': 'au-hunter-valley', 'why': 'Parent Hunter Valley Zone GI'},
        ],
        ['Broke Fordwich', 'Broke Fordwich Sub-region', 'Broke Fordwich GI'],
    ),
    (
        'au-hunter', 'Hunter', 'Region',
        '18 March 1997', 1997,
        'Hunter Region within the Hunter Valley Zone, New South Wales (encompassing Broke Fordwich, Pokolbin and Upper Hunter Valley)',
        [
            {'id': 'au-hunter-valley', 'why': 'Parent Hunter Valley Zone GI'},
            {'id': 'au-pokolbin', 'why': 'Constituent Pokolbin Sub-region GI'},
            {'id': 'au-broke-fordwich', 'why': 'Constituent Broke Fordwich Sub-region GI'},
        ],
        ['Hunter', 'Hunter Region', 'Hunter GI'],
    ),
    (
        'au-pokolbin', 'Pokolbin', 'Sub-region',
        '29 July 2010', 2010,
        'Pokolbin Sub-region within the Hunter Region in the Hunter Valley Zone, New South Wales',
        [
            {'id': 'au-hunter', 'why': 'Encompassing Hunter Region GI'},
            {'id': 'au-broke-fordwich', 'why': 'Adjacent Hunter Sub-region GI'},
            {'id': 'au-hunter-valley', 'why': 'Parent Hunter Valley Zone GI'},
        ],
        ['Pokolbin', 'Pokolbin Sub-region', 'Pokolbin GI'],
    ),
    (
        'au-upper-hunter-valley', 'Upper Hunter Valley', 'Sub-region',
        '29 July 2010', 2010,
        'Upper Hunter Valley Sub-region within the Hunter Region in the Hunter Valley Zone, New South Wales',
        [
            {'id': 'au-hunter', 'why': 'Encompassing Hunter Region GI'},
            {'id': 'au-hunter-valley', 'why': 'Parent Hunter Valley Zone GI'},
            {'id': 'au-mudgee', 'why': 'Neighbouring Central Ranges Region GI to the west'},
        ],
        ['Upper Hunter Valley', 'Upper Hunter Valley Sub-region', 'Upper Hunter Valley GI'],
    ),
    (
        'au-hastings-river', 'Hastings River', 'Region',
        '25 March 1999', 1999,
        'Hastings River Region within the Northern Rivers Zone on the mid-north coast of New South Wales',
        [
            {'id': 'au-northern-rivers', 'why': 'Parent Northern Rivers Zone GI'},
            {'id': 'au-hunter-valley', 'why': 'Coastal NSW Zone GI to the south'},
            {'id': 'au-new-england-australia', 'why': 'Inland Northern Slopes Region GI to the west'},
        ],
        ['Hastings River', 'Hastings River GI', 'Hastings River NSW'],
    ),
    (
        'au-new-england-australia', 'New England Australia', 'Region',
        '23 January 2008', 2008,
        'New England Australia Region within the Northern Slopes Zone on the Northern Tablelands of New South Wales',
        [
            {'id': 'au-northern-slopes', 'why': 'Parent Northern Slopes Zone GI'},
            {'id': 'au-granite-belt', 'why': 'Adjacent high-altitude Queensland Region GI to the north'},
            {'id': 'au-hastings-river', 'why': 'Coastal Northern Rivers Region GI to the east'},
        ],
        ['New England Australia', 'New England Australia GI', 'New England NSW'],
    ),
    (
        'au-shoalhaven-coast', 'Shoalhaven Coast', 'Region',
        '6 August 2002', 2002,
        'Shoalhaven Coast Region within the South Coast Zone in coastal southeastern New South Wales',
        [
            {'id': 'au-south-coast', 'why': 'Parent South Coast Zone GI'},
            {'id': 'au-southern-highlands', 'why': 'Adjacent inland South Coast Region GI'},
            {'id': 'au-canberra-district', 'why': 'Inland Southern New South Wales Region GI to the west'},
        ],
        ['Shoalhaven Coast', 'Shoalhaven Coast GI', 'Shoalhaven Coast NSW'],
    ),
    (
        'au-southern-highlands', 'Southern Highlands', 'Region',
        '25 March 2002', 2002,
        'Southern Highlands Region within the South Coast Zone in elevated southeastern New South Wales',
        [
            {'id': 'au-south-coast', 'why': 'Parent South Coast Zone GI'},
            {'id': 'au-shoalhaven-coast', 'why': 'Adjacent coastal South Coast Region GI'},
            {'id': 'au-canberra-district', 'why': 'Adjacent cool-climate Region GI to the southwest'},
        ],
        ['Southern Highlands', 'Southern Highlands GI', 'Southern Highlands NSW'],
    ),
    (
        'au-gundagai', 'Gundagai', 'Region',
        '25 March 2002', 2002,
        'Gundagai Region within the Southern New South Wales Zone in southern inland NSW',
        [
            {'id': 'au-southern-new-south-wales', 'why': 'Parent Southern New South Wales Zone GI'},
            {'id': 'au-tumbarumba', 'why': 'Adjacent cool-climate Southern NSW Region GI to the south'},
            {'id': 'au-hilltops', 'why': 'Adjacent Southern NSW Region GI to the north'},
        ],
        ['Gundagai', 'Gundagai GI', 'Gundagai NSW'],
    ),

    # --- Victoria (8) ---
    (
        'au-bendigo', 'Bendigo', 'Region',
        '27 June 2001', 2001,
        'Bendigo Region within the Central Victoria Zone in central Victoria',
        [
            {'id': 'au-central-victoria', 'why': 'Parent Central Victoria Zone GI'},
            {'id': 'au-heathcote', 'why': 'Adjacent Central Victoria Region GI to the east'},
            {'id': 'au-pyrenees', 'why': 'Adjacent Western Victoria Region GI to the west'},
        ],
        ['Bendigo', 'Bendigo GI', 'Bendigo Victoria'],
    ),
    (
        'au-nagambie-lakes', 'Nagambie Lakes', 'Sub-region',
        '9 April 2001', 2001,
        'Nagambie Lakes Sub-region within Goulburn Valley in the Central Victoria Zone, Victoria',
        [
            {'id': 'au-goulburn-valley', 'why': 'Encompassing Goulburn Valley Region GI'},
            {'id': 'au-central-victoria', 'why': 'Parent Central Victoria Zone GI'},
            {'id': 'au-heathcote', 'why': 'Adjacent Central Victoria Region GI to the west'},
        ],
        ['Nagambie Lakes', 'Nagambie Lakes Sub-region', 'Nagambie Lakes GI'],
    ),
    (
        'au-strathbogie-ranges', 'Strathbogie Ranges', 'Region',
        '25 March 2002', 2002,
        'Strathbogie Ranges Region within the Central Victoria Zone in elevated central Victoria',
        [
            {'id': 'au-central-victoria', 'why': 'Parent Central Victoria Zone GI'},
            {'id': 'au-upper-goulburn', 'why': 'Adjacent Central Victoria Region GI to the south'},
            {'id': 'au-goulburn-valley', 'why': 'Adjacent Central Victoria Region GI to the west'},
        ],
        ['Strathbogie Ranges', 'Strathbogie Ranges GI', 'Strathbogie Ranges Victoria'],
    ),
    (
        'au-upper-goulburn', 'Upper Goulburn', 'Region',
        '14 October 2003', 2003,
        'Upper Goulburn Region within the Central Victoria Zone in elevated central Victoria',
        [
            {'id': 'au-central-victoria', 'why': 'Parent Central Victoria Zone GI'},
            {'id': 'au-strathbogie-ranges', 'why': 'Adjacent Central Victoria Region GI to the north'},
            {'id': 'au-yarra-valley', 'why': 'Adjacent Port Phillip Region GI to the south'},
        ],
        ['Upper Goulburn', 'Upper Goulburn GI', 'Upper Goulburn Victoria'],
    ),
    (
        'au-glenrowan', 'Glenrowan', 'Region',
        '14 October 2003', 2003,
        'Glenrowan Region within the North East Victoria Zone in northeastern Victoria',
        [
            {'id': 'au-north-east-victoria', 'why': 'Parent North East Victoria Zone GI'},
            {'id': 'au-rutherglen', 'why': 'Neighbouring North East Victoria Region GI to the north'},
            {'id': 'au-king-valley', 'why': 'Adjacent North East Victoria Region GI to the south'},
        ],
        ['Glenrowan', 'Glenrowan GI', 'Glenrowan Victoria'],
    ),
    (
        'au-sunbury', 'Sunbury', 'Region',
        '10 December 1998', 1998,
        'Sunbury Region within the Port Phillip Zone northwest of Melbourne, Victoria',
        [
            {'id': 'au-port-phillip', 'why': 'Parent Port Phillip Zone GI'},
            {'id': 'au-macedon-ranges', 'why': 'Adjacent Port Phillip Region GI to the north'},
            {'id': 'au-geelong', 'why': 'Fellow Port Phillip Region GI to the southwest'},
        ],
        ['Sunbury', 'Sunbury GI', 'Sunbury Victoria'],
    ),
    (
        'au-great-western', 'Great Western', 'Sub-region',
        '5 April 2007', 2007,
        'Great Western Sub-region within Grampians in the Western Victoria Zone, Victoria',
        [
            {'id': 'au-grampians', 'why': 'Encompassing Grampians Region GI'},
            {'id': 'au-western-victoria', 'why': 'Parent Western Victoria Zone GI'},
            {'id': 'au-pyrenees', 'why': 'Adjacent Western Victoria Region GI to the east'},
        ],
        ['Great Western', 'Great Western Sub-region', 'Great Western GI'],
    ),
    (
        'au-henty', 'Henty', 'Region',
        '24 August 2000', 2000,
        'Henty Region within the Western Victoria Zone in cool far southwestern Victoria',
        [
            {'id': 'au-western-victoria', 'why': 'Parent Western Victoria Zone GI'},
            {'id': 'au-mount-gambier', 'why': 'Adjacent Limestone Coast Region GI across the South Australian border'},
            {'id': 'au-grampians', 'why': 'Fellow Western Victoria Region GI to the north'},
        ],
        ['Henty', 'Henty GI', 'Henty Victoria'],
    ),

    # --- Queensland (1) ---
    (
        'au-south-burnett', 'South Burnett', 'Region',
        '8 December 2000', 2000,
        'South Burnett Region within the Queensland State GI in southeastern Queensland',
        [
            {'id': 'au-queensland', 'why': 'Parent Queensland State GI'},
            {'id': 'au-granite-belt', 'why': 'Fellow Queensland Region GI to the south'},
            {'id': 'au-south-eastern-australia', 'why': 'Encompassing South Eastern Australia Super Zone GI'},
        ],
        ['South Burnett', 'South Burnett GI', 'South Burnett Queensland'],
    ),
]


def apply_regions_and_search():
    sp = ROOT / 'data/web/search.json'
    sj = json.loads(sp.read_text('utf8'))
    by_s = {(x['k'], x['id']): x for x in sj}

    for (rid, local, lvl_label, reg_date, reg_year, area_txt, _trylist, aliases) in AU_PACK3:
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

    sp.write_text(json.dumps(sj, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    apply_regions_and_search()
    print(f'{len(AU_PACK3)} Australia Pack 3 NSW, VIC & QLD Regions/Sub-regions updated')
