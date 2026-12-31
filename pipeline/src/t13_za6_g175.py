"""Tier 13, South Africa Pack 6 — Final 18 ZA WO Wards (Northern Cape, Western Cape,
Olifants River, Eastern Cape, Free State & standalone Lanseria),
group 175 (31 Dec 2026): +18 curated guides (1,920 curated total; SOUTH AFRICA 153/153 100% COMPLETE).

Covers the final 18 remaining South African WO Wards (February 2026 SAWIS/WOSA list):
  Northern Cape (7):
    - Lower/Central Orange River district (5): Groblershoop, Grootdrink, Kakamas, Keimoes, Upington
    - Standalone Northern Cape (2): Hartswater, Prieska
  Western Cape (6):
    - Ceres Plateau district (1): Ceres
    - Prince Albert district (3): Kweekvallei, Prince Albert Valley (Prince Albert Vallei), Swartberg
    - Standalone Western Cape (2): Leipoldtville-Sandveld, Nieuwoudtville
  Olifants River (2): Spruitdrift, Vredendal
  Eastern Cape (1): St Francis Bay
  Free State (1): Rietrivier FS (Rietrivier VS)
  Standalone WO Ward (no Geographical Unit) (1): Lanseria

Sources (official only, accessed 2026-12-30 / 2026-12-31):
  - Production areas defined in terms of the Wine of Origin Scheme (February 2026),
    Wine Certification Authority / SAWIS (via WOSA)
  - Wine Law: Liquor Products Act 60 of 1989, Regulations & Wine of Origin Scheme, SAWIS
  - Wine of Origin scheme & Winelands of South Africa, Wines of South Africa (WOSA)

Run after t13_za5_g174.py, before build_curated.py. Safe to run again: idempotent.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT
from t13_za1_g170 import NO_SINGLE_GRAPE_LIST, SRCS_BASE, SRCS_WL, WO_RULE_BASE
from t13_za3_g172 import WARD_DEF

# Each entry:
#   id, local, area_scope, parent_label, alt_afr, try_list, aliases, use_wl
ZA_PACK6 = [
    # Northern Cape — Central Orange River (5)
    (
        'za-groblershoop', 'Groblershoop', 'Northern Cape', 'Central Orange River district, Northern Cape', None,
        [
            {'id': 'za-lower-orange-river-central-orange-river', 'why': 'Parent Lower/Central Orange River WO district'},
            {'id': 'za-grootdrink', 'why': 'Fellow Central Orange River WO ward'},
            {'id': 'za-upington', 'why': 'Fellow Central Orange River WO ward'},
        ],
        ['Groblershoop', 'Groblershoop WO'], False,
    ),
    (
        'za-grootdrink', 'Grootdrink', 'Northern Cape', 'Central Orange River district, Northern Cape', None,
        [
            {'id': 'za-lower-orange-river-central-orange-river', 'why': 'Parent Lower/Central Orange River WO district'},
            {'id': 'za-groblershoop', 'why': 'Fellow Central Orange River WO ward'},
            {'id': 'za-upington', 'why': 'Fellow Central Orange River WO ward'},
        ],
        ['Grootdrink', 'Grootdrink WO'], False,
    ),
    (
        'za-kakamas', 'Kakamas', 'Northern Cape', 'Central Orange River district, Northern Cape', None,
        [
            {'id': 'za-lower-orange-river-central-orange-river', 'why': 'Parent Lower/Central Orange River WO district'},
            {'id': 'za-keimoes', 'why': 'Adjacent Central Orange River WO ward'},
            {'id': 'za-upington', 'why': 'Fellow Central Orange River WO ward'},
        ],
        ['Kakamas', 'Kakamas WO'], False,
    ),
    (
        'za-keimoes', 'Keimoes', 'Northern Cape', 'Central Orange River district, Northern Cape', None,
        [
            {'id': 'za-lower-orange-river-central-orange-river', 'why': 'Parent Lower/Central Orange River WO district'},
            {'id': 'za-kakamas', 'why': 'Adjacent Central Orange River WO ward'},
            {'id': 'za-upington', 'why': 'Adjacent Central Orange River WO ward'},
        ],
        ['Keimoes', 'Keimoes WO'], False,
    ),
    (
        'za-upington', 'Upington', 'Northern Cape', 'Central Orange River district, Northern Cape', None,
        [
            {'id': 'za-lower-orange-river-central-orange-river', 'why': 'Parent Lower/Central Orange River WO district'},
            {'id': 'za-keimoes', 'why': 'Adjacent Central Orange River WO ward'},
            {'id': 'za-grootdrink', 'why': 'Fellow Central Orange River WO ward'},
        ],
        ['Upington', 'Upington WO'], False,
    ),
    # Northern Cape — Standalone (2)
    (
        'za-hartswater', 'Hartswater', 'Northern Cape', 'Northern Cape geographical unit (standalone ward)', None,
        [
            {'id': 'za-northern-cape', 'why': 'Parent Northern Cape WO geographical unit'},
            {'id': 'za-douglas', 'why': 'Northern Cape WO district'},
            {'id': 'za-prieska', 'why': 'Fellow standalone Northern Cape WO ward'},
        ],
        ['Hartswater', 'Hartswater WO'], False,
    ),
    (
        'za-prieska', 'Prieska', 'Northern Cape', 'Northern Cape geographical unit (standalone ward)', None,
        [
            {'id': 'za-northern-cape', 'why': 'Parent Northern Cape WO geographical unit'},
            {'id': 'za-douglas', 'why': 'Northern Cape WO district'},
            {'id': 'za-hartswater', 'why': 'Fellow standalone Northern Cape WO ward'},
        ],
        ['Prieska', 'Prieska WO'], False,
    ),
    # Western Cape — Ceres Plateau (1)
    (
        'za-ceres', 'Ceres', 'Western Cape', 'Ceres Plateau district, Western Cape', None,
        [
            {'id': 'za-ceres-plateau', 'why': 'Parent Ceres Plateau WO district'},
            {'id': 'za-western-cape', 'why': 'Parent Western Cape WO geographical unit'},
            {'id': 'za-tulbagh', 'why': 'Neighbouring Coastal Region WO district'},
        ],
        ['Ceres', 'Ceres WO', 'Ceres South Africa'], False,
    ),
    # Western Cape — Prince Albert (3)
    (
        'za-kweekvallei', 'Kweekvallei', 'Western Cape', 'Prince Albert district, Western Cape', None,
        [
            {'id': 'za-prince-albert', 'why': 'Parent Prince Albert WO district'},
            {'id': 'za-prince-albert-valley', 'why': 'Fellow Prince Albert WO ward'},
            {'id': 'za-swartberg', 'why': 'Fellow Prince Albert WO ward'},
        ],
        ['Kweekvallei', 'Kweekvallei WO'], False,
    ),
    (
        'za-prince-albert-valley', 'Prince Albert Valley', 'Western Cape', 'Prince Albert district, Western Cape', 'Prince Albert Vallei',
        [
            {'id': 'za-prince-albert', 'why': 'Parent Prince Albert WO district'},
            {'id': 'za-kweekvallei', 'why': 'Fellow Prince Albert WO ward'},
            {'id': 'za-swartberg', 'why': 'Fellow Prince Albert WO ward'},
        ],
        ['Prince Albert Valley', 'Prince Albert Valley WO', 'Prince Albert Vallei'], False,
    ),
    (
        'za-swartberg', 'Swartberg', 'Western Cape', 'Prince Albert district, Western Cape', None,
        [
            {'id': 'za-prince-albert', 'why': 'Parent Prince Albert WO district'},
            {'id': 'za-prince-albert-valley', 'why': 'Fellow Prince Albert WO ward'},
            {'id': 'za-klein-karoo', 'why': 'Neighbouring Klein Karoo WO region across the Swartberg'},
        ],
        ['Swartberg', 'Swartberg WO'], False,
    ),
    # Western Cape — Standalone (2)
    (
        'za-leipoldtville-sandveld', 'Leipoldtville-Sandveld', 'Western Cape', 'Western Cape geographical unit (standalone ward)', None,
        [
            {'id': 'za-western-cape', 'why': 'Parent Western Cape WO geographical unit'},
            {'id': 'za-olifants-river', 'why': 'Adjacent Olifants River WO region'},
            {'id': 'za-lamberts-bay', 'why': 'Neighbouring West Coast WO ward'},
        ],
        ['Leipoldtville-Sandveld', 'Leipoldtville Sandveld', 'Leipoldtville-Sandveld WO'], False,
    ),
    (
        'za-nieuwoudtville', 'Nieuwoudtville', 'Western Cape', 'Western Cape geographical unit (standalone ward)', None,
        [
            {'id': 'za-western-cape', 'why': 'Parent Western Cape WO geographical unit'},
            {'id': 'za-olifants-river', 'why': 'Neighbouring Olifants River WO region'},
            {'id': 'za-cederberg', 'why': 'Fellow standalone Western Cape WO ward'},
        ],
        ['Nieuwoudtville', 'Nieuwoudtville WO'], False,
    ),
    # Olifants River (2)
    (
        'za-spruitdrift', 'Spruitdrift', 'Olifants River', 'Olifants River region, Western Cape (standalone ward)', None,
        [
            {'id': 'za-olifants-river', 'why': 'Parent Olifants River WO region'},
            {'id': 'za-vredendal', 'why': 'Fellow Olifants River WO ward'},
            {'id': 'za-lutzville-valley', 'why': 'Adjacent Coastal Region WO district'},
        ],
        ['Spruitdrift', 'Spruitdrift WO'], True,
    ),
    (
        'za-vredendal', 'Vredendal', 'Olifants River', 'Olifants River region, Western Cape (standalone ward)', None,
        [
            {'id': 'za-olifants-river', 'why': 'Parent Olifants River WO region'},
            {'id': 'za-spruitdrift', 'why': 'Fellow Olifants River WO ward'},
            {'id': 'za-lutzville-valley', 'why': 'Adjacent Coastal Region WO district'},
        ],
        ['Vredendal', 'Vredendal WO'], True,
    ),
    # Eastern Cape (1)
    (
        'za-st-francis-bay', 'St Francis Bay', 'Eastern Cape', 'Eastern Cape geographical unit (standalone ward)', None,
        [
            {'id': 'za-eastern-cape', 'why': 'Parent Eastern Cape WO geographical unit'},
            {'id': 'za-plettenberg-bay', 'why': 'Neighbouring Cape South Coast WO district to the west'},
            {'id': 'za-greater-cape', 'why': 'Overarching Greater Cape WO geographical unit'},
        ],
        ['St Francis Bay', 'St Francis Bay WO', 'Saint Francis Bay'], False,
    ),
    # Free State (1)
    (
        'za-rietrivier-fs', 'Rietrivier FS', 'Free State', 'Free State geographical unit (standalone ward)', 'Rietrivier VS',
        [
            {'id': 'za-free-state', 'why': 'Parent Free State WO geographical unit'},
            {'id': 'za-northern-cape', 'why': 'Neighbouring Northern Cape WO geographical unit'},
            {'id': 'za-douglas', 'why': 'Neighbouring Northern Cape WO district'},
        ],
        ['Rietrivier FS', 'Rietrivier FS WO', 'Rietrivier VS', 'Rietrivier'], False,
    ),
    # Standalone outside any Geographical Unit (1)
    (
        'za-lanseria', 'Lanseria', 'South Africa', 'standalone WO ward (outside any geographical unit)', None,
        [
            {'id': 'za-north-west', 'why': 'Neighbouring northern South African WO geographical unit'},
            {'id': 'za-limpopo', 'why': 'Northern South African WO geographical unit'},
            {'id': 'za-free-state', 'why': 'Central South African WO geographical unit'},
        ],
        ['Lanseria', 'Lanseria WO'], False,
    ),
]


def apply_regions_and_search():
    sp = ROOT / 'data/web/search.json'
    sj = json.loads(sp.read_text('utf8'))
    by_s = {(x['k'], x['id']): x for x in sj}

    for (rid, local, _scope, parent_label, alt_afr, _trylist, aliases, use_wl) in ZA_PACK6:
        srcs = SRCS_WL if use_wl else SRCS_BASE
        p = ROOT / f'data/regions/{rid}.json'
        d = json.loads(p.read_text('utf8'))
        yc = d.setdefault('classification', {}).setdefault('year_created', {})
        yc['value'] = None
        yc['note'] = (
            'Exact demarcation date not stated in the February 2026 SAWIS/WOSA production areas list '
            '(South Africa’s Wine of Origin Scheme was instituted in 1973 under the Liquor Products Act).'
        )
        yc['sources'] = srcs
        afr_part = f' (Afrikaans: {alt_afr})' if alt_afr and alt_afr not in local else ''
        d['history'] = {
            'text': (
                f'{local}{afr_part} is a demarcated Wine of Origin ward ({parent_label}) '
                f'under South Africa’s Liquor Products Act 60 of 1989 '
                f'(February 2026 SAWIS/WOSA official production areas list).'
            ),
            'key_dates': [
                {'year': 1973, 'event': 'South African Wine of Origin Scheme instituted'},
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
    apply_regions_and_search()
    print(f'{len(ZA_PACK6)} final ZA WO Wards updated')
