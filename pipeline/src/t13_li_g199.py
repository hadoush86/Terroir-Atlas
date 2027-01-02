"""Tier 13, Liechtenstein — all 13 Wine Appellations,
group 199 (31 Dec 2026): +13 curated guides (2,415 curated total; LIECHTENSTEIN 13/13 100% COMPLETE).

Covers all 13 Liechtenstein entries on the UK GI register (DEFRA, GOV.UK, 31 Dec 2020),
reconciled against Liechtenstein's Wine Quality Ordinance (Verordnung vom 25. April 2023
über den Rebbau und die Weinqualität; WQV, LGBl. 2023 Nr. 174, LR 910.016, amended by
LGBl. 2026 Nr. 223):
  - 11 Category 1 KUB/AOC municipal & place names (WQV Art. 17(1)(a), Arts. 32–46(1)):
    Balzers, Bendern, Eschen, Eschnerberg (slug li-eschnerburg; UK alias Eschnerburg),
    Gamprin, Mauren, Ruggell (slug li-ruggel; UK alias Ruggel), Schaan,
    Schellenberg (slug li-schellenburg; UK alias Schellenburg), Triesen, Vaduz.
  - 2 Category 2 Landwein regional names (WQV Art. 17(1)(b), Arts. 27–31, Art. 46(2)(a)):
    Liechtensteiner Oberländer Landwein, Liechtensteiner Unterländer Landwein.

Statutory notes (WQV, LR 910.016):
  - Varieties (Arts. 5 & 21): no appellation-specific grape list is set by law; any variety
    in the national Rebsortenverzeichnis kept by the Amt für Wald, Natur und Landwirtschaft
    may be used across all categories and quality levels.
  - Farming (Art. 22): ÖLN (ecological performance proof) or organic cultivation required.
  - Level nuance: all 13 names are protected as PGIs on the UK GI register (DEFRA,
    31 Dec 2020); domestically, WQV distinguishes Category 1 KUB/AOC (100% hand-harvested,
    vinified in Liechtenstein, analytical + organoleptic checks) from Category 2 Landwein.
  - Three UK-register spelling variants are corrected in the heading/title while preserving
    original slugs for link stability and keeping UK spellings as search aliases:
    Eschnerberg (Eschnerburg), Ruggell (Ruggel), Schellenberg (Schellenburg).

Run before build_curated.py. Safe to run again: idempotent.
"""
import json

from batch9_usa import ROOT
import batch11_spain_italy as b11

WQV_URL = 'https://www.gesetze.li/konso/2023174000'
WQV_TITLE = 'Verordnung vom 25. April 2023 über den Rebbau und die Weinqualität (Weinqualitätsverordnung; WQV, LGBl. 2023 Nr. 174, LR 910.016, amended LGBl. 2026 Nr. 223)'
WQV_PUB = 'Lilex — Gesetzesdatenbank des Fürstentums Liechtenstein (Rechtsdienst der Regierung)'

UK_BASE = 'https://www.gov.uk/protected-food-drink-names'
ACC = '2026-12-31'

LI_NO_GRAPE = (
    'Not available as a fixed appellation list: Liechtenstein’s Wine Quality Ordinance '
    '(WQV, LGBl. 2023 Nr. 174, Arts. 5 & 21) sets no permitted-variety list for any '
    'individual appellation. Any grape variety entered in the national Rebsortenverzeichnis '
    '(maintained by the Amt für Wald, Natur und Landwirtschaft) may be used for every '
    'category and quality level.'
)

LI_CAT1_LIMITS = (
    'Hand-harvested in full (WQV Art. 33) and vinified in Liechtenstein (Art. 34); '
    'min natural sugar 65° Öchsle (15.89° Brix) white / 75° Öchsle (18.18° Brix) red '
    '(Art. 37); max yield 1.2 kg/m² (0.96 l/m²) white / 1.0 kg/m² (0.8 l/m²) red with 5% '
    'weight tolerance (Art. 38); max 10% blending (Art. 39; rosé up to 10% white). '
    'With the optional Qualitätsprädikat “Auslese Liechtenstein” / “Sélection Liechtenstein” '
    '(Arts. 40–44): min vine age 5 years, external ÖLN/organic audit, higher sugar minimums '
    '(75–90° Öchsle by variety), max yield 0.7 kg/m² (0.56 l/m²) Chasselas/Müller-Thurgau/Solaris '
    'or 0.6 kg/m² (0.48 l/m²) others, and no blending.'
)

LI_CAT2_LIMITS = (
    'Category 2 Landwein vinified in Liechtenstein from Liechtenstein grapes (WQV Art. 46(2)(a)): '
    'min natural sugar 58.5° Öchsle (14.4° Brix) white / 62° Öchsle (15.2° Brix) red (Art. 28); '
    'max yield 1.8 kg/m² white / 1.6 kg/m² red (Art. 29); max 15% blending (Art. 31). '
    'Grapes must come from parcels farmed under ÖLN or organic standards (Art. 22).'
)


def li_srcs(uk_slug, uk_name):
    return [
        {
            'url': f'{UK_BASE}/{uk_slug}',
            'title': f'Protected geographical food and drink names: {uk_name} (Wines PGI, registered 31 December 2020)',
            'publisher': 'Department for Environment, Food & Rural Affairs (DEFRA), GOV.UK',
            'accessed': ACC,
            'tier': 'official',
        },
        {
            'url': WQV_URL,
            'title': WQV_TITLE,
            'publisher': WQV_PUB,
            'accessed': ACC,
            'tier': 'official',
        },
        {
            'url': UK_BASE,
            'title': 'Protected geographical food and drink names register (Wines, Liechtenstein)',
            'publisher': 'Department for Environment, Food & Rural Affairs (DEFRA), GOV.UK',
            'accessed': ACC,
            'tier': 'official',
        },
    ]


# Each entry:
#   rid, disp, uk_name, uk_slug, kind ('aoc'|'landwein'), landscape, note, try_list, aliases
LI_ALL = [
    (
        'li-balzers', 'Balzers', 'Balzers', 'balzers', 'aoc', 'Oberland',
        'Southernmost municipality of Liechtenstein in the Oberland, bordering Graubünden (Switzerland).',
        [
            {'id': 'li-triesen', 'why': 'Neighbouring Oberland KUB/AOC municipality to the north'},
            {'id': 'li-vaduz', 'why': 'Capital KUB/AOC municipality in the Oberland'},
            {'id': 'li-liechtensteiner-oberlander-landwein', 'why': 'Regional Category 2 Landwein of the Oberland'},
        ],
        ['Balzers', 'Balzers AOC', 'Balzers KUB'],
    ),
    (
        'li-bendern', 'Bendern', 'Bendern', 'bendern', 'aoc', 'Unterland',
        'Village within the municipality of Gamprin in Liechtenstein’s Unterland; no separate statutory polygon is published beyond the non-public vineyard cadastre (Rebbaukataster, WQV Art. 10).',
        [
            {'id': 'li-gamprin', 'why': 'Municipality in which Bendern lies'},
            {'id': 'li-eschnerburg', 'why': 'Eschnerberg ridge spanning the Unterland'},
            {'id': 'li-liechtensteiner-unterlander-landwein', 'why': 'Regional Category 2 Landwein of the Unterland'},
        ],
        ['Bendern', 'Bendern AOC', 'Bendern KUB', 'Gamprin-Bendern'],
    ),
    (
        'li-eschen', 'Eschen', 'Eschen', 'eschen', 'aoc', 'Unterland',
        'Municipality in Liechtenstein’s Unterland on the slopes of the Eschnerberg ridge.',
        [
            {'id': 'li-mauren', 'why': 'Neighbouring Unterland KUB/AOC municipality'},
            {'id': 'li-eschnerburg', 'why': 'Eschnerberg ridge rising above Eschen'},
            {'id': 'li-liechtensteiner-unterlander-landwein', 'why': 'Regional Category 2 Landwein of the Unterland'},
        ],
        ['Eschen', 'Eschen AOC', 'Eschen KUB'],
    ),
    (
        'li-eschnerburg', 'Eschnerberg', 'Eschnerburg', 'eschnerburg', 'aoc', 'Unterland',
        'Hill ridge in Liechtenstein’s Unterland spanning several municipalities; no single municipal polygon is published (WQV Art. 10 leaves delimitation to the Rebbaukataster). Listed on the UK GI register as “Eschnerburg”.',
        [
            {'id': 'li-eschen', 'why': 'Unterland municipality on the southern flank of Eschnerberg'},
            {'id': 'li-schellenburg', 'why': 'Schellenberg municipality along the Eschnerberg ridge'},
            {'id': 'li-gamprin', 'why': 'Unterland municipality bordering the western Eschnerberg'},
        ],
        ['Eschnerberg', 'Eschnerburg', 'Eschnerberg AOC', 'Eschnerberg KUB'],
    ),
    (
        'li-gamprin', 'Gamprin', 'Gamprin', 'gamprin', 'aoc', 'Unterland',
        'Municipality in Liechtenstein’s Unterland along the Rhine, paired administratively with the village of Bendern.',
        [
            {'id': 'li-bendern', 'why': 'Village KUB/AOC name within Gamprin'},
            {'id': 'li-ruggel', 'why': 'Neighbouring northern Unterland KUB/AOC municipality'},
            {'id': 'li-liechtensteiner-unterlander-landwein', 'why': 'Regional Category 2 Landwein of the Unterland'},
        ],
        ['Gamprin', 'Gamprin AOC', 'Gamprin KUB', 'Gamprin-Bendern'],
    ),
    (
        'li-liechtensteiner-oberlander-landwein', 'Liechtensteiner Oberländer Landwein',
        'Liechtensteiner Oberländer Landwein', 'liechtensteiner-oberlander-landwein',
        'landwein', 'Oberland',
        'Regional Category 2 Landwein designation for wine vinified in Liechtenstein from Liechtenstein grapes associated with the historic Oberland; WQV Art. 46(2)(a) names the designation without enumerating municipalities.',
        [
            {'id': 'li-vaduz', 'why': 'Oberland capital KUB/AOC municipality'},
            {'id': 'li-balzers', 'why': 'Southernmost Oberland KUB/AOC municipality'},
            {'id': 'li-liechtensteiner-unterlander-landwein', 'why': 'Companion Category 2 Landwein for the Unterland'},
        ],
        ['Liechtensteiner Oberländer Landwein', 'Liechtensteiner Oberlander Landwein', 'Oberländer Landwein'],
    ),
    (
        'li-liechtensteiner-unterlander-landwein', 'Liechtensteiner Unterländer Landwein',
        'Liechtensteiner Unterländer Landwein', 'liechtensteiner-unterlander-landwein',
        'landwein', 'Unterland',
        'Regional Category 2 Landwein designation for wine vinified in Liechtenstein from Liechtenstein grapes associated with the historic Unterland; WQV Art. 46(2)(a) names the designation without enumerating municipalities.',
        [
            {'id': 'li-eschen', 'why': 'Unterland KUB/AOC municipality'},
            {'id': 'li-eschnerburg', 'why': 'Eschnerberg KUB/AOC ridge in the Unterland'},
            {'id': 'li-liechtensteiner-oberlander-landwein', 'why': 'Companion Category 2 Landwein for the Oberland'},
        ],
        ['Liechtensteiner Unterländer Landwein', 'Liechtensteiner Unterlander Landwein', 'Unterländer Landwein'],
    ),
    (
        'li-mauren', 'Mauren', 'Mauren', 'mauren', 'aoc', 'Unterland',
        'Municipality in Liechtenstein’s Unterland bordering Austria (Vorarlberg).',
        [
            {'id': 'li-eschen', 'why': 'Neighbouring Unterland KUB/AOC municipality'},
            {'id': 'li-schellenburg', 'why': 'Schellenberg municipality to the northwest'},
            {'id': 'li-liechtensteiner-unterlander-landwein', 'why': 'Regional Category 2 Landwein of the Unterland'},
        ],
        ['Mauren', 'Mauren AOC', 'Mauren KUB'],
    ),
    (
        'li-ruggel', 'Ruggell', 'Ruggel', 'ruggel', 'aoc', 'Unterland',
        'Northernmost municipality of Liechtenstein in the Unterland along the Rhine. Listed on the UK GI register as “Ruggel”.',
        [
            {'id': 'li-gamprin', 'why': 'Neighbouring Unterland KUB/AOC municipality to the south'},
            {'id': 'li-schellenburg', 'why': 'Neighbouring Unterland KUB/AOC municipality to the east'},
            {'id': 'li-liechtensteiner-unterlander-landwein', 'why': 'Regional Category 2 Landwein of the Unterland'},
        ],
        ['Ruggell', 'Ruggel', 'Ruggell AOC', 'Ruggell KUB'],
    ),
    (
        'li-schaan', 'Schaan', 'Schaan', 'schaan', 'aoc', 'Oberland',
        'Largest municipality by population in Liechtenstein, immediately north of Vaduz in the Oberland.',
        [
            {'id': 'li-vaduz', 'why': 'Neighbouring capital KUB/AOC municipality to the south'},
            {'id': 'li-triesen', 'why': 'Oberland KUB/AOC municipality further south'},
            {'id': 'li-liechtensteiner-oberlander-landwein', 'why': 'Regional Category 2 Landwein of the Oberland'},
        ],
        ['Schaan', 'Schaan AOC', 'Schaan KUB'],
    ),
    (
        'li-schellenburg', 'Schellenberg', 'Schellenburg', 'schellenburg', 'aoc', 'Unterland',
        'Hilltop municipality in Liechtenstein’s Unterland along the northern Eschnerberg ridge. Listed on the UK GI register as “Schellenburg”.',
        [
            {'id': 'li-mauren', 'why': 'Neighbouring Unterland KUB/AOC municipality'},
            {'id': 'li-ruggel', 'why': 'Neighbouring northernmost Unterland KUB/AOC municipality'},
            {'id': 'li-eschnerburg', 'why': 'Eschnerberg KUB/AOC ridge name'},
        ],
        ['Schellenberg', 'Schellenburg', 'Schellenberg AOC', 'Schellenberg KUB'],
    ),
    (
        'li-triesen', 'Triesen', 'Triesen', 'triesen', 'aoc', 'Oberland',
        'Municipality in Liechtenstein’s Oberland between Vaduz and Balzers along the eastern Rhine valley.',
        [
            {'id': 'li-vaduz', 'why': 'Capital KUB/AOC municipality to the north'},
            {'id': 'li-balzers', 'why': 'Southernmost Oberland KUB/AOC municipality'},
            {'id': 'li-liechtensteiner-oberlander-landwein', 'why': 'Regional Category 2 Landwein of the Oberland'},
        ],
        ['Triesen', 'Triesen AOC', 'Triesen KUB'],
    ),
    (
        'li-vaduz', 'Vaduz', 'Vaduz', 'vaduz', 'aoc', 'Oberland',
        'Capital of Liechtenstein in the Oberland, situated between Schaan and Triesen beneath Vaduz Castle.',
        [
            {'id': 'li-schaan', 'why': 'Neighbouring Oberland KUB/AOC municipality to the north'},
            {'id': 'li-triesen', 'why': 'Neighbouring Oberland KUB/AOC municipality to the south'},
            {'id': 'li-liechtensteiner-oberlander-landwein', 'why': 'Regional Category 2 Landwein of the Oberland'},
        ],
        ['Vaduz', 'Vaduz AOC', 'Vaduz KUB'],
    ),
]


def apply_li():
    rp = ROOT / 'data/web/regions.json'
    rj = json.loads(rp.read_text('utf8'))
    by_r = {x['id']: x for x in rj}

    sp = ROOT / 'data/web/search.json'
    sj = json.loads(sp.read_text('utf8'))
    by_s = {(x['k'], x['id']): x for x in sj}

    for (rid, disp, uk_name, slug, kind, landscape, note, _trylist, aliases) in LI_ALL:
        p = ROOT / f'data/regions/{rid}.json'
        d = json.loads(p.read_text('utf8'))
        srcs = li_srcs(slug, uk_name)

        # Update heading/name where UK register spelling differed
        if d.get('name', {}).get('local') != disp:
            alts = list(d.get('name', {}).get('alt') or [])
            if uk_name != disp and uk_name not in alts:
                alts.append(uk_name)
            d['name']['local'] = disp
            if alts:
                d['name']['alt'] = alts
            if rid in by_r:
                by_r[rid]['local'] = disp
                ralts = list(by_r[rid].get('alt') or [])
                if uk_name != disp and uk_name not in ralts:
                    ralts.append(uk_name)
                if ralts:
                    by_r[rid]['alt'] = ralts
            if ('region', rid) in by_s:
                by_s['region', rid]['t'] = disp

        if kind == 'aoc':
            d['history'] = {
                'text': (
                    f'{disp} ({landscape}) is governed domestically in Liechtenstein as a Category 1 '
                    f'controlled designation of origin (Kontrollierte Ursprungsbezeichnung, KUB / '
                    f'Appellation d’origine contrôlée, AOC) under the Wine Quality Ordinance '
                    f'(WQV, LGBl. 2023 Nr. 174, LR 910.016, Arts. 17, 32–46). '
                    f'Separately, it is protected as a PGI ({uk_name}) on the UK GI register '
                    f'(DEFRA, 31 December 2020) under the UK trade agreement.'
                ),
                'key_dates': [
                    {'year': 2020, 'event': f'Registered as a PGI ({uk_name}) on the UK GI register (DEFRA, 31 December 2020)'},
                    {'year': 2023, 'event': 'Liechtenstein enacted the revised Wine Quality Ordinance (WQV, LGBl. 2023 Nr. 174, LR 910.016), repealing LGBl. 2009 Nr. 213'},
                ],
                'sources': srcs,
            }
        else:
            d['history'] = {
                'text': (
                    f'{disp} is Liechtenstein’s Category 2 regional Landwein designation for wine '
                    f'vinified in Liechtenstein from Liechtenstein grapes associated with the {landscape} '
                    f'(WQV, LGBl. 2023 Nr. 174, LR 910.016, Arts. 17(1)(b), 27–31, 46(2)(a)). '
                    f'It is also registered as a PGI on the UK GI register (DEFRA, 31 December 2020).'
                ),
                'key_dates': [
                    {'year': 2020, 'event': f'Registered as a PGI ({uk_name}) on the UK GI register (DEFRA, 31 December 2020)'},
                    {'year': 2023, 'event': 'Liechtenstein enacted the revised Wine Quality Ordinance (WQV, LGBl. 2023 Nr. 174, LR 910.016), retaining the Landwein designation under Art. 46(2)(a)'},
                ],
                'sources': srcs,
            }

        cl = d['classification']
        wqv_tier_src = {
            'url': WQV_URL,
            'title': WQV_TITLE,
            'publisher': WQV_PUB,
            'accessed': '2027-01-02',
            'tier': 'official',
            'note': 'Liechtenstein Wine Quality Ordinance (WQV, LGBl. 2023 Nr. 174, LR 910.016, Art. 17): Category 1 KUB / AOC and Category 2 Landwein.',
        }
        if kind == 'aoc':
            cl['national_tier'] = 'KUB / AOC'
            cl['tier_note'] = 'Kontrollierte Ursprungsbezeichnung (KUB / AOC), Liechtenstein’s Category 1 controlled designation of origin under WQV Arts. 17(1)(a) & 32–46; protected as a PGI on the UK GI register.'
        else:
            cl['national_tier'] = 'Landwein'
            cl['tier_note'] = 'Landwein, Liechtenstein’s Category 2 regional wine designation under WQV Arts. 17(1)(b), 27–31 & 46(2)(a); protected as a PGI on the UK GI register.'
        cl['national_tier_source'] = wqv_tier_src
        p.write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')

        if ('region', rid) in by_s:
            se = by_s['region', rid]
            norms = list(se.get('n', []))
            for a in aliases:
                na = b11.norm(a)
                if na not in norms:
                    norms.append(na)
            se['n'] = norms

    rp.write_text(json.dumps(rj, ensure_ascii=False, separators=(',', ':')), 'utf8')
    sp.write_text(json.dumps(sj, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    apply_li()
    print(f'{len(LI_ALL)} Liechtenstein wine appellations updated (LIECHTENSTEIN 13/13 COMPLETE)')
