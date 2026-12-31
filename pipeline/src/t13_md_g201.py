"""Tier 13, Republic of Moldova — final 4 AGEPI Protected Designations of Origin (DOP),
group 201 (31 Dec 2026): +4 curated guides (2,427 curated total; MOLDOVA 7/7 100% COMPLETE).

Covers the final 4 uncurated Moldovan wine appellations registered by AGEPI (Law 66/2008):
  - Ciumai (DO-7, registered 13 Oct 1999; Taraclia district)
  - Dealul Craveţ (DO-14, registered 28 May 2022; Teleneşti district)
  - Romăneşti (DO-1, registered 9 Nov 1998, amended 20 Jan 2026; Străşeni district)
  - Tigheci (DO-16, registered 13 Apr 2026; Leova & Cantemir districts, within Valul lui Traian)

Sources (official only, accessed 2026-12-31):
  - AGEPI State Agency on Intellectual Property of the Republic of Moldova (db.agepi.md)
  - DEFRA UK Protected geographical food and drink names register (gov.uk) for Ciumai, Dealul Craveţ, Romăneşti

Run before build_curated.py. Safe to run again: idempotent.
"""
import json

from batch9_usa import ROOT
import batch11_spain_italy as b11

ACC = '2026-12-31'
AGEPI_PUB = 'AGEPI, State Agency on Intellectual Property of the Republic of Moldova'
UK_PUB = 'Department for Environment, Food & Rural Affairs (DEFRA), GOV.UK'


def md_srcs(agepi_url, reg_id, name, uk_url=None):
    srcs = [
        {
            'url': agepi_url,
            'title': f'AGEPI national register of appellations of origin: {name} ({reg_id})',
            'publisher': AGEPI_PUB,
            'accessed': ACC,
            'tier': 'official',
        }
    ]
    if uk_url:
        srcs.append({
            'url': uk_url,
            'title': f'Protected geographical food and drink names: {name} (GOV.UK)',
            'publisher': UK_PUB,
            'accessed': ACC,
            'tier': 'official',
        })
    return srcs


MD_FINAL4 = [
    (
        'md-ciumai', 'Ciumai', 'DO-7', 1999, '13 October 1999',
        'https://www.db.agepi.md/GeogrIndications/Details.aspx?id=7',
        'https://www.gov.uk/protected-food-drink-names/ciumai-slash-chumai',
        'Ciumai S.A.',
        'Red sweet dessert wine and dry natural red wine (vin de desert dulce roşu, vin natural sec roşu).',
        'Villages of Vinogradovca, Ciumai, Chirilovca, and Mirnoe in Taraclia district, southern Republic of Moldova. Also protected in the EU (30 Aug 2014), UK (1 Jan 2021), Georgia (17 May 2023), and EFTA (1 Apr 2025).',
        [
            {'id': 'md-valul-lui-traian', 'why': 'Southern Moldovan IGP wine region encompassing Taraclia'},
            {'id': 'md-tigheci', 'why': 'Fellow southern Moldovan DOP within Valul lui Traian'},
            {'id': 'md-romanesti', 'why': 'Historic Moldovan DOP registered in 1998'},
        ],
        ['Ciumai', 'Чумай', 'Chumai', 'DOP Ciumai', 'DO-7'],
    ),
    (
        'md-dealul-cravet', 'Dealul Craveţ', 'DO-14', 2022, '28 May 2022',
        'https://www.db.agepi.md/GeogrIndications/Details.aspx?id=3838',
        'https://www.gov.uk/protected-food-drink-names/dealul-cravet',
        'Asociaţia Vitivinicolă cu Denumire de Origine Protejată „DEALUL CRAVEŢ”',
        'Wine, sparkling wine, quality sparkling wine, and aromatic quality sparkling wine (vin, vin spumant, vin spumant de calitate, vin spumant de calitate de tip aromat).',
        'Villages of Budăi and Crăsnăşeni in Teleneşti district, Republic of Moldova. Also protected under the Moldova–UK GI agreement (25 July 2025).',
        [
            {'id': 'md-codru', 'why': 'Central Moldovan IGP wine region'},
            {'id': 'md-romanesti', 'why': 'Fellow Moldovan DOP in central Moldova'},
            {'id': 'md-tigheci', 'why': 'Recent Moldovan DOP registered by AGEPI'},
        ],
        ['Dealul Craveţ', 'Dealul Cravet', 'DOP Dealul Craveţ', 'DO-14'],
    ),
    (
        'md-romanesti', 'Romăneşti', 'DO-1', 1998, '9 November 1998 (amended 20 January 2026)',
        'https://www.db.agepi.md/GeogrIndications/Details.aspx?id=1',
        'https://www.gov.uk/protected-food-drink-names/romanesti',
        'Romăneşti S.A.',
        'Dry red wine (vin roşu sec; narrowed from “vin roşu” by Decision 502 of 20 Jan 2026, BOPI 01/2026).',
        'Territory of Romăneşti S.A. including the villages of Romăneşti and Rădeni in Străşeni district, central Republic of Moldova (Zamciogi removed by Decision 502 of 20 Jan 2026). Also protected under Lisbon/Geneva AO 882 (19 Apr 2007), EU (30 Aug 2014), UK (1 Jan 2021), Georgia (17 May 2023), and EFTA (1 Apr 2025).',
        [
            {'id': 'md-codru', 'why': 'Central Moldovan IGP wine region encompassing Străşeni'},
            {'id': 'md-dealul-cravet', 'why': 'Fellow central Moldovan DOP'},
            {'id': 'md-ciumai', 'why': 'Fellow historic Moldovan DOP'},
        ],
        ['Romăneşti', 'Romanesti', 'DOP Romăneşti', 'DO-1'],
    ),
    (
        'md-tigheci', 'Tigheci', 'DO-16', 2026, '13 April 2026',
        'https://www.db.agepi.md/GeogrIndications/Details.aspx?id=6049',
        None,
        'Asociaţia Vitivinicolă cu Denumire de Origine Protejată „Tigheci”',
        'White, rosé, and red still wines; macerated (skin-contact) white wines; sparkling, quality sparkling, and aromatic quality sparkling wines; liqueur wines; raisined-grape wines; and overripe/ice wines.',
        'Tigheci viticultural centre in the “Sud” region (part of the Valul lui Traian delimited geographical area), spanning municipalities and villages in Leova and Cantemir districts, southwestern Republic of Moldova.',
        [
            {'id': 'md-valul-lui-traian', 'why': 'Parent delimited IGP region encompassing the Tigheci centre'},
            {'id': 'md-ciumai', 'why': 'Fellow southern Moldovan DOP in Valul lui Traian'},
            {'id': 'md-stefan-voda', 'why': 'Eastern Moldovan IGP wine region'},
        ],
        ['Tigheci', 'DOP Tigheci', 'DO-16'],
    ),
]


def apply_md():
    sp = ROOT / 'data/web/search.json'
    sj = json.loads(sp.read_text('utf8'))
    by_s = {(x['k'], x['id']): x for x in sj}

    for (rid, disp, reg_id, year, reg_date, agepi_url, uk_url, applicant, product, area_desc, _tl, aliases) in MD_FINAL4:
        p = ROOT / f'data/regions/{rid}.json'
        d = json.loads(p.read_text('utf8'))
        srcs = md_srcs(agepi_url, reg_id, disp, uk_url)

        d['history'] = {
            'text': (
                f'{disp} is a Protected Designation of Origin (DOP / Denumire de Origine Protejată) '
                f'in the Republic of Moldova (AGEPI {reg_id}, registered {reg_date}) under Law 66/2008. '
                f'Applicant: {applicant}. Product: {product}'
            ),
            'key_dates': [
                {'year': year, 'event': f'Registered as DOP {disp} ({reg_id}) with AGEPI on {reg_date}'},
            ],
            'sources': srcs,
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
    apply_md()
    print(f'{len(MD_FINAL4)} Moldova AGEPI DOP appellations updated (MOLDOVA 7/7 COMPLETE)')
