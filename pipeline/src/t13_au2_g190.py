"""Tier 13, Australia Pack 2 — All 22 remaining South Australia (12) & Western Australia (10)
Regions and Sub-regions, group 190 (31 Dec 2026): +22 curated guides (2,263 curated total;
Australia 90/113 — South Australia & Western Australia 100% COMPLETE).

Covers all 22 uncurated South Australia & Western Australia Regions and Sub-regions on the
Wine Australia Register of Protected Geographical Indications and Other Terms (Wine Australia Act 2013):
  - South Australia (12):
      Barossa Zone (1): High Eden (Sub-region, 28 Aug 2001)
      Far North Zone (1): Southern Flinders Ranges (Region, 19 Aug 2003)
      Fleurieu Zone (3): Currency Creek (9 Apr 2001), Kangaroo Island (8 Dec 2000), Southern Fleurieu (6 Jun 2001)
      Limestone Coast Zone (3): Mount Benson (18 Mar 1997), Mount Gambier (21 Dec 2010), Robe (15 Aug 2006)
      Lower Murray Zone (1): Riverland (10 Dec 1998)
      Mount Lofty Ranges Zone (3): Adelaide Plains (25 Mar 2002), Lenswood (Sub-region, 16 Oct 1998),
        Piccadilly Valley (Sub-region, 14 Apr 2000)
  - Western Australia (10):
      Greater Perth Zone (4): Peel (4 Sep 2001), Perth Hills (25 Mar 1999), Swan District (10 Dec 1998),
        Swan Valley (Sub-region, 6 Jan 2003)
      South West Australia Zone (6): Albany (Sub-region, 28 Jul 1999), Blackwood Valley (10 Dec 1998),
        Denmark (Sub-region, 6 Jan 2003), Geographe (25 Mar 1999), Manjimup (14 Feb 2006),
        Porongurup (Sub-region, 28 Jul 1999)

Sources (official only, accessed 2026-12-31):
  - Register of Protected GIs and Other Terms: Australian geographical indications
    (Geographical Indications Committee, Wine Australia Act 2013), Wine Australia
  - Geographical Indications (Australian wine GI hierarchy), Wine Australia
  - The blending rules (85% single-GI origin rule, Wine Australia Regulations 2018), Wine Australia

Run after t13_au1_g189.py, before build_curated.py. Safe to run again: idempotent.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT
from t13_au1_g189 import AU_GI_REG, AU_NO_SINGLE_GRAPE, AU_RULE_BASE, SRCS_AU

# Each entry:
#   id, local, lvl_label, reg_date, reg_year, area_txt, try_list, aliases
AU_PACK2 = [
    # --- South Australia (12) ---
    (
        'au-high-eden', 'High Eden', 'Sub-region',
        '28 August 2001', 2001,
        'High Eden Sub-region within Eden Valley in the Barossa Zone, South Australia',
        [
            {'id': 'au-eden-valley', 'why': 'Encompassing Eden Valley Region GI'},
            {'id': 'au-barossa', 'why': 'Parent Barossa Zone GI'},
            {'id': 'au-barossa-valley', 'why': 'Adjacent Barossa Valley Region GI'},
        ],
        ['High Eden', 'High Eden Sub-region', 'High Eden GI'],
    ),
    (
        'au-southern-flinders-ranges', 'Southern Flinders Ranges', 'Region',
        '19 August 2003', 2003,
        'Southern Flinders Ranges Region within the Far North Zone, South Australia',
        [
            {'id': 'au-far-north', 'why': 'Parent Far North Zone GI'},
            {'id': 'au-clare-valley', 'why': 'Adjacent South Australian Region GI to the south'},
            {'id': 'au-south-australia', 'why': 'Encompassing South Australia State GI'},
        ],
        ['Southern Flinders Ranges', 'Southern Flinders Ranges GI', 'Flinders Ranges GI'],
    ),
    (
        'au-currency-creek', 'Currency Creek', 'Region',
        '9 April 2001', 2001,
        'Currency Creek Region within the Fleurieu Zone on the Fleurieu Peninsula, South Australia',
        [
            {'id': 'au-fleurieu', 'why': 'Parent Fleurieu Zone GI'},
            {'id': 'au-langhorne-creek', 'why': 'Adjacent Fleurieu Region GI'},
            {'id': 'au-mclaren-vale', 'why': 'Neighbouring Fleurieu Region GI'},
        ],
        ['Currency Creek', 'Currency Creek GI', 'Currency Creek SA'],
    ),
    (
        'au-kangaroo-island', 'Kangaroo Island', 'Region',
        '8 December 2000', 2000,
        'Kangaroo Island Region within the Fleurieu Zone off the South Australian coast',
        [
            {'id': 'au-fleurieu', 'why': 'Parent Fleurieu Zone GI'},
            {'id': 'au-southern-fleurieu', 'why': 'Nearest mainland Fleurieu Region GI'},
            {'id': 'au-mclaren-vale', 'why': 'Fellow Fleurieu Zone Region GI'},
        ],
        ['Kangaroo Island', 'Kangaroo Island GI', 'Kangaroo Island SA'],
    ),
    (
        'au-southern-fleurieu', 'Southern Fleurieu', 'Region',
        '6 June 2001', 2001,
        'Southern Fleurieu Region within the Fleurieu Zone on the southern Fleurieu Peninsula, South Australia',
        [
            {'id': 'au-fleurieu', 'why': 'Parent Fleurieu Zone GI'},
            {'id': 'au-currency-creek', 'why': 'Adjacent Fleurieu Region GI'},
            {'id': 'au-mclaren-vale', 'why': 'Neighbouring Fleurieu Region GI to the north'},
        ],
        ['Southern Fleurieu', 'Southern Fleurieu GI', 'Southern Fleurieu SA'],
    ),
    (
        'au-mount-benson', 'Mount Benson', 'Region',
        '18 March 1997', 1997,
        'Mount Benson Region within the Limestone Coast Zone, southeastern South Australia',
        [
            {'id': 'au-limestone-coast', 'why': 'Parent Limestone Coast Zone GI'},
            {'id': 'au-robe', 'why': 'Adjacent coastal Limestone Coast Region GI'},
            {'id': 'au-coonawarra', 'why': 'Neighbouring Limestone Coast Region GI'},
        ],
        ['Mount Benson', 'Mt Benson', 'Mount Benson GI'],
    ),
    (
        'au-mount-gambier', 'Mount Gambier', 'Region',
        '21 December 2010', 2010,
        'Mount Gambier Region within the Limestone Coast Zone, far southeastern South Australia',
        [
            {'id': 'au-limestone-coast', 'why': 'Parent Limestone Coast Zone GI'},
            {'id': 'au-coonawarra', 'why': 'Neighbouring Limestone Coast Region GI to the north'},
            {'id': 'au-wrattonbully', 'why': 'Fellow Limestone Coast Region GI'},
        ],
        ['Mount Gambier', 'Mt Gambier', 'Mount Gambier GI'],
    ),
    (
        'au-robe', 'Robe', 'Region',
        '15 August 2006', 2006,
        'Robe Region within the Limestone Coast Zone along the southeastern coast of South Australia',
        [
            {'id': 'au-limestone-coast', 'why': 'Parent Limestone Coast Zone GI'},
            {'id': 'au-mount-benson', 'why': 'Adjacent coastal Limestone Coast Region GI'},
            {'id': 'au-coonawarra', 'why': 'Inland Limestone Coast Region GI'},
        ],
        ['Robe', 'Robe GI', 'Robe South Australia'],
    ),
    (
        'au-riverland', 'Riverland', 'Region',
        '10 December 1998', 1998,
        'Riverland Region within the Lower Murray Zone along the Murray River, South Australia',
        [
            {'id': 'au-lower-murray', 'why': 'Parent Lower Murray Zone GI'},
            {'id': 'au-south-australia', 'why': 'Encompassing South Australia State GI'},
            {'id': 'au-barossa', 'why': 'Neighbouring western South Australian Zone GI'},
        ],
        ['Riverland', 'Riverland GI', 'Riverland SA'],
    ),
    (
        'au-adelaide-plains', 'Adelaide Plains', 'Region',
        '25 March 2002', 2002,
        'Adelaide Plains Region within the Mount Lofty Ranges Zone north of Adelaide, South Australia',
        [
            {'id': 'au-mount-lofty-ranges', 'why': 'Parent Mount Lofty Ranges Zone GI'},
            {'id': 'au-adelaide-hills', 'why': 'Adjacent Mount Lofty Ranges Region GI'},
            {'id': 'au-barossa-valley', 'why': 'Neighbouring Region GI to the north-east'},
        ],
        ['Adelaide Plains', 'Adelaide Plains GI', 'Adelaide Plains SA'],
    ),
    (
        'au-lenswood', 'Lenswood', 'Sub-region',
        '16 October 1998', 1998,
        'Lenswood Sub-region within Adelaide Hills in the Mount Lofty Ranges Zone, South Australia',
        [
            {'id': 'au-adelaide-hills', 'why': 'Encompassing Adelaide Hills Region GI'},
            {'id': 'au-piccadilly-valley', 'why': 'Fellow Adelaide Hills Sub-region GI'},
            {'id': 'au-mount-lofty-ranges', 'why': 'Parent Mount Lofty Ranges Zone GI'},
        ],
        ['Lenswood', 'Lenswood Sub-region', 'Lenswood GI'],
    ),
    (
        'au-piccadilly-valley', 'Piccadilly Valley', 'Sub-region',
        '14 April 2000', 2000,
        'Piccadilly Valley Sub-region within Adelaide Hills in the Mount Lofty Ranges Zone, South Australia',
        [
            {'id': 'au-adelaide-hills', 'why': 'Encompassing Adelaide Hills Region GI'},
            {'id': 'au-lenswood', 'why': 'Fellow Adelaide Hills Sub-region GI'},
            {'id': 'au-mount-lofty-ranges', 'why': 'Parent Mount Lofty Ranges Zone GI'},
        ],
        ['Piccadilly Valley', 'Piccadilly Valley Sub-region', 'Piccadilly Valley GI'],
    ),

    # --- Western Australia (10) ---
    (
        'au-peel', 'Peel', 'Region',
        '4 September 2001', 2001,
        'Peel Region within the Greater Perth Zone south of Perth, Western Australia',
        [
            {'id': 'au-greater-perth', 'why': 'Parent Greater Perth Zone GI'},
            {'id': 'au-perth-hills', 'why': 'Adjacent Greater Perth Region GI'},
            {'id': 'au-geographe', 'why': 'Adjacent South West Australia Region GI to the south'},
        ],
        ['Peel', 'Peel GI', 'Peel Western Australia'],
    ),
    (
        'au-perth-hills', 'Perth Hills', 'Region',
        '25 March 1999', 1999,
        'Perth Hills Region within the Greater Perth Zone east of Perth, Western Australia',
        [
            {'id': 'au-greater-perth', 'why': 'Parent Greater Perth Zone GI'},
            {'id': 'au-swan-district', 'why': 'Adjacent Greater Perth Region GI'},
            {'id': 'au-peel', 'why': 'Adjacent Greater Perth Region GI to the south'},
        ],
        ['Perth Hills', 'Perth Hills GI', 'Perth Hills WA'],
    ),
    (
        'au-swan-district', 'Swan District', 'Region',
        '10 December 1998', 1998,
        'Swan District Region within the Greater Perth Zone around Perth, Western Australia (encompassing Swan Valley)',
        [
            {'id': 'au-greater-perth', 'why': 'Parent Greater Perth Zone GI'},
            {'id': 'au-swan-valley', 'why': 'Constituent Swan Valley Sub-region GI'},
            {'id': 'au-perth-hills', 'why': 'Adjacent Greater Perth Region GI'},
        ],
        ['Swan District', 'Swan District GI', 'Swan District WA'],
    ),
    (
        'au-swan-valley', 'Swan Valley', 'Sub-region',
        '6 January 2003', 2003,
        'Swan Valley Sub-region within Swan District in the Greater Perth Zone, Western Australia',
        [
            {'id': 'au-swan-district', 'why': 'Encompassing Swan District Region GI'},
            {'id': 'au-greater-perth', 'why': 'Parent Greater Perth Zone GI'},
            {'id': 'au-perth-hills', 'why': 'Adjacent Greater Perth Region GI'},
        ],
        ['Swan Valley', 'Swan Valley Sub-region', 'Swan Valley GI'],
    ),
    (
        'au-albany', 'Albany', 'Sub-region',
        '28 July 1999', 1999,
        'Albany Sub-region within Great Southern in the South West Australia Zone, Western Australia',
        [
            {'id': 'au-great-southern', 'why': 'Encompassing Great Southern Region GI'},
            {'id': 'au-denmark', 'why': 'Adjacent coastal Great Southern Sub-region GI'},
            {'id': 'au-porongurup', 'why': 'Adjacent inland Great Southern Sub-region GI'},
        ],
        ['Albany', 'Albany WA', 'Albany Sub-region', 'Albany GI'],
    ),
    (
        'au-blackwood-valley', 'Blackwood Valley', 'Region',
        '10 December 1998', 1998,
        'Blackwood Valley Region within the South West Australia Zone, Western Australia',
        [
            {'id': 'au-south-west-australia', 'why': 'Parent South West Australia Zone GI'},
            {'id': 'au-geographe', 'why': 'Adjacent South West Australia Region GI to the north'},
            {'id': 'au-manjimup', 'why': 'Adjacent South West Australia Region GI to the south'},
        ],
        ['Blackwood Valley', 'Blackwood Valley GI', 'Blackwood Valley WA'],
    ),
    (
        'au-denmark', 'Denmark', 'Sub-region',
        '6 January 2003', 2003,
        'Denmark Sub-region within Great Southern in the South West Australia Zone, Western Australia',
        [
            {'id': 'au-great-southern', 'why': 'Encompassing Great Southern Region GI'},
            {'id': 'au-albany', 'why': 'Adjacent coastal Great Southern Sub-region GI'},
            {'id': 'au-mount-barker', 'why': 'Adjacent inland Great Southern Sub-region GI'},
        ],
        ['Denmark', 'Denmark (WA)', 'Denmark Sub-region', 'Denmark Western Australia'],
    ),
    (
        'au-geographe', 'Geographe', 'Region',
        '25 March 1999', 1999,
        'Geographe Region within the South West Australia Zone, Western Australia',
        [
            {'id': 'au-south-west-australia', 'why': 'Parent South West Australia Zone GI'},
            {'id': 'au-margaret-river', 'why': 'Adjacent South West Australia Region GI'},
            {'id': 'au-blackwood-valley', 'why': 'Adjacent inland South West Australia Region GI'},
        ],
        ['Geographe', 'Geographe GI', 'Geographe WA'],
    ),
    (
        'au-manjimup', 'Manjimup', 'Region',
        '14 February 2006', 2006,
        'Manjimup Region within the South West Australia Zone, Western Australia',
        [
            {'id': 'au-south-west-australia', 'why': 'Parent South West Australia Zone GI'},
            {'id': 'au-pemberton', 'why': 'Adjacent South West Australia Region GI'},
            {'id': 'au-blackwood-valley', 'why': 'Adjacent South West Australia Region GI'},
        ],
        ['Manjimup', 'Manjimup GI', 'Manjimup WA'],
    ),
    (
        'au-porongurup', 'Porongurup', 'Sub-region',
        '28 July 1999', 1999,
        'Porongurup Sub-region within Great Southern in the South West Australia Zone, Western Australia',
        [
            {'id': 'au-great-southern', 'why': 'Encompassing Great Southern Region GI'},
            {'id': 'au-mount-barker', 'why': 'Adjacent Great Southern Sub-region GI'},
            {'id': 'au-albany', 'why': 'Adjacent coastal Great Southern Sub-region GI'},
        ],
        ['Porongurup', 'Porongurup Sub-region', 'Porongurup GI'],
    ),
]


def apply_regions_and_search():
    sp = ROOT / 'data/web/search.json'
    sj = json.loads(sp.read_text('utf8'))
    by_s = {(x['k'], x['id']): x for x in sj}

    for (rid, local, lvl_label, reg_date, reg_year, area_txt, _trylist, aliases) in AU_PACK2:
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
            if rid == 'au-denmark':
                se['t'] = 'Denmark (WA)'

    sp.write_text(json.dumps(sj, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    apply_regions_and_search()
    print(f'{len(AU_PACK2)} Australia Pack 2 SA & WA Regions/Sub-regions updated')
