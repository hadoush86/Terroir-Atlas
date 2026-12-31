"""Tier 13, South Africa Pack 4 — All 23 Breede River Valley WO Wards,
group 173 (31 Dec 2026): +23 curated guides (1,880 curated total; ZA now 113/153 curated —
Breede River Valley 100% complete).

Covers all 23 remaining Breede River Valley WO Wards (February 2026 SAWIS/WOSA list):
  Breedekloof (2): Goudini, Slanghoek
  Robertson (14): Agterkliphoogte, Ashton, Boesmansrivier/Boesmans River, Bonnievale,
                  Eilandia, Goedemoed, Goree, Goudmyn, Hoopsrivier/Hoops River,
                  Klaasvoogds, Le Chasseur, McGregor, Vinkrivier/Vink River, Zandrivier
  Worcester (7): Hex River Valley, Keeromsberg, Moordkuil, Nuy, Rooikrans,
                 Scherpenheuvel, Stettyn

Sources (official only, accessed 2026-12-30 / 2026-12-31):
  - Production areas defined in terms of the Wine of Origin Scheme (February 2026),
    Wine Certification Authority / SAWIS (via WOSA)
  - Wine Law: Liquor Products Act 60 of 1989, Regulations & Wine of Origin Scheme, SAWIS
  - Wine of Origin scheme & Winelands of South Africa, Wines of South Africa (WOSA)

Run after t13_za3_g172.py, before build_curated.py. Safe to run again: idempotent.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT
from t13_za1_g170 import NO_SINGLE_GRAPE_LIST, SRCS_BASE, SRCS_WL, WO_RULE_BASE
from t13_za3_g172 import WARD_DEF

# Each entry:
#   id, local, parent_id, parent_name, alt_afr, try_list, aliases, use_wl
ZA_PACK4 = [
    # Breedekloof (2)
    (
        'za-goudini', 'Goudini', 'za-breedekloof', 'Breedekloof district', None,
        [
            {'id': 'za-breedekloof', 'why': 'Parent Breedekloof WO district'},
            {'id': 'za-slanghoek', 'why': 'Fellow Breedekloof WO ward'},
            {'id': 'za-breede-river-valley', 'why': 'Encompassing Breede River Valley WO region'},
        ],
        ['Goudini', 'Goudini WO'], True,
    ),
    (
        'za-slanghoek', 'Slanghoek', 'za-breedekloof', 'Breedekloof district', None,
        [
            {'id': 'za-breedekloof', 'why': 'Parent Breedekloof WO district'},
            {'id': 'za-goudini', 'why': 'Fellow Breedekloof WO ward'},
            {'id': 'za-breede-river-valley', 'why': 'Encompassing Breede River Valley WO region'},
        ],
        ['Slanghoek', 'Slanghoek WO'], True,
    ),
    # Robertson (14)
    (
        'za-agterkliphoogte', 'Agterkliphoogte', 'za-robertson', 'Robertson district', None,
        [
            {'id': 'za-robertson', 'why': 'Parent Robertson WO district'},
            {'id': 'za-bonnievale', 'why': 'Fellow Robertson WO ward'},
            {'id': 'za-breede-river-valley', 'why': 'Encompassing Breede River Valley WO region'},
        ],
        ['Agterkliphoogte', 'Agterkliphoogte WO'], False,
    ),
    (
        'za-ashton', 'Ashton', 'za-robertson', 'Robertson district', None,
        [
            {'id': 'za-robertson', 'why': 'Parent Robertson WO district'},
            {'id': 'za-bonnievale', 'why': 'Adjacent Robertson WO ward'},
            {'id': 'za-klaasvoogds', 'why': 'Fellow Robertson WO ward'},
        ],
        ['Ashton', 'Ashton WO', 'Ashton Robertson'], False,
    ),
    (
        'za-boesmansrivier-boesmans-river', 'Boesmansrivier/Boesmans River', 'za-robertson', 'Robertson district', 'Boesmansrivier',
        [
            {'id': 'za-robertson', 'why': 'Parent Robertson WO district'},
            {'id': 'za-bonnievale', 'why': 'Fellow Robertson WO ward'},
            {'id': 'za-mcgregor', 'why': 'Fellow Robertson WO ward'},
        ],
        ['Boesmansrivier/Boesmans River', 'Boesmansrivier', 'Boesmans River', 'Boesmansrivier WO'], False,
    ),
    (
        'za-bonnievale', 'Bonnievale', 'za-robertson', 'Robertson district', None,
        [
            {'id': 'za-robertson', 'why': 'Parent Robertson WO district'},
            {'id': 'za-ashton', 'why': 'Adjacent Robertson WO ward'},
            {'id': 'za-zandrivier', 'why': 'Fellow Robertson WO ward'},
        ],
        ['Bonnievale', 'Bonnievale WO'], True,
    ),
    (
        'za-eilandia', 'Eilandia', 'za-robertson', 'Robertson district', None,
        [
            {'id': 'za-robertson', 'why': 'Parent Robertson WO district'},
            {'id': 'za-le-chasseur', 'why': 'Fellow Robertson WO ward'},
            {'id': 'za-vinkrivier-vink-river', 'why': 'Fellow Robertson WO ward'},
        ],
        ['Eilandia', 'Eilandia WO'], False,
    ),
    (
        'za-goedemoed', 'Goedemoed', 'za-robertson', 'Robertson district', None,
        [
            {'id': 'za-robertson', 'why': 'Parent Robertson WO district'},
            {'id': 'za-bonnievale', 'why': 'Fellow Robertson WO ward'},
            {'id': 'za-goree', 'why': 'Fellow Robertson WO ward'},
        ],
        ['Goedemoed', 'Goedemoed WO'], False,
    ),
    (
        'za-goree', 'Goree', 'za-robertson', 'Robertson district', None,
        [
            {'id': 'za-robertson', 'why': 'Parent Robertson WO district'},
            {'id': 'za-le-chasseur', 'why': 'Fellow Robertson WO ward'},
            {'id': 'za-eilandia', 'why': 'Fellow Robertson WO ward'},
        ],
        ['Goree', 'Goree WO', 'Goree Robertson'], False,
    ),
    (
        'za-goudmyn', 'Goudmyn', 'za-robertson', 'Robertson district', None,
        [
            {'id': 'za-robertson', 'why': 'Parent Robertson WO district'},
            {'id': 'za-bonnievale', 'why': 'Fellow Robertson WO ward'},
            {'id': 'za-ashton', 'why': 'Fellow Robertson WO ward'},
        ],
        ['Goudmyn', 'Goudmyn WO'], False,
    ),
    (
        'za-hoopsrivier-hoops-river', 'Hoopsrivier/Hoops River', 'za-robertson', 'Robertson district', 'Hoopsrivier',
        [
            {'id': 'za-robertson', 'why': 'Parent Robertson WO district'},
            {'id': 'za-klaasvoogds', 'why': 'Fellow Robertson WO ward'},
            {'id': 'za-mcgregor', 'why': 'Fellow Robertson WO ward'},
        ],
        ['Hoopsrivier/Hoops River', 'Hoopsrivier', 'Hoops River', 'Hoopsrivier WO'], False,
    ),
    (
        'za-klaasvoogds', 'Klaasvoogds', 'za-robertson', 'Robertson district', None,
        [
            {'id': 'za-robertson', 'why': 'Parent Robertson WO district'},
            {'id': 'za-ashton', 'why': 'Adjacent Robertson WO ward'},
            {'id': 'za-hoopsrivier-hoops-river', 'why': 'Fellow Robertson WO ward'},
        ],
        ['Klaasvoogds', 'Klaasvoogds WO'], False,
    ),
    (
        'za-le-chasseur', 'Le Chasseur', 'za-robertson', 'Robertson district', None,
        [
            {'id': 'za-robertson', 'why': 'Parent Robertson WO district'},
            {'id': 'za-eilandia', 'why': 'Fellow Robertson WO ward'},
            {'id': 'za-vinkrivier-vink-river', 'why': 'Fellow Robertson WO ward'},
        ],
        ['Le Chasseur', 'Le Chasseur WO'], False,
    ),
    (
        'za-mcgregor', 'McGregor', 'za-robertson', 'Robertson district', None,
        [
            {'id': 'za-robertson', 'why': 'Parent Robertson WO district'},
            {'id': 'za-agterkliphoogte', 'why': 'Fellow Robertson WO ward'},
            {'id': 'za-boesmansrivier-boesmans-river', 'why': 'Fellow Robertson WO ward'},
        ],
        ['McGregor', 'McGregor WO', 'McGregor South Africa'], False,
    ),
    (
        'za-vinkrivier-vink-river', 'Vinkrivier/Vink River', 'za-robertson', 'Robertson district', 'Vinkrivier',
        [
            {'id': 'za-robertson', 'why': 'Parent Robertson WO district'},
            {'id': 'za-le-chasseur', 'why': 'Fellow Robertson WO ward'},
            {'id': 'za-eilandia', 'why': 'Fellow Robertson WO ward'},
        ],
        ['Vinkrivier/Vink River', 'Vinkrivier', 'Vink River', 'Vinkrivier WO'], False,
    ),
    (
        'za-zandrivier', 'Zandrivier', 'za-robertson', 'Robertson district', None,
        [
            {'id': 'za-robertson', 'why': 'Parent Robertson WO district'},
            {'id': 'za-bonnievale', 'why': 'Fellow Robertson WO ward'},
            {'id': 'za-ashton', 'why': 'Fellow Robertson WO ward'},
        ],
        ['Zandrivier', 'Zandrivier WO'], False,
    ),
    # Worcester (7)
    (
        'za-hex-river-valley', 'Hex River Valley', 'za-worcester', 'Worcester district', 'Hexrivier Vallei',
        [
            {'id': 'za-worcester', 'why': 'Parent Worcester WO district'},
            {'id': 'za-nuy', 'why': 'Fellow Worcester WO ward'},
            {'id': 'za-keeromsberg', 'why': 'Fellow Worcester WO ward'},
        ],
        ['Hex River Valley', 'Hex River Valley WO', 'Hexrivier Vallei'], False,
    ),
    (
        'za-keeromsberg', 'Keeromsberg', 'za-worcester', 'Worcester district', None,
        [
            {'id': 'za-worcester', 'why': 'Parent Worcester WO district'},
            {'id': 'za-hex-river-valley', 'why': 'Fellow Worcester WO ward'},
            {'id': 'za-nuy', 'why': 'Fellow Worcester WO ward'},
        ],
        ['Keeromsberg', 'Keeromsberg WO'], False,
    ),
    (
        'za-moordkuil', 'Moordkuil', 'za-worcester', 'Worcester district', None,
        [
            {'id': 'za-worcester', 'why': 'Parent Worcester WO district'},
            {'id': 'za-scherpenheuvel', 'why': 'Fellow Worcester WO ward'},
            {'id': 'za-stettyn', 'why': 'Fellow Worcester WO ward'},
        ],
        ['Moordkuil', 'Moordkuil WO'], False,
    ),
    (
        'za-nuy', 'Nuy', 'za-worcester', 'Worcester district', None,
        [
            {'id': 'za-worcester', 'why': 'Parent Worcester WO district'},
            {'id': 'za-hex-river-valley', 'why': 'Fellow Worcester WO ward'},
            {'id': 'za-rooikrans', 'why': 'Fellow Worcester WO ward'},
        ],
        ['Nuy', 'Nuy WO', 'Nuy Valley'], False,
    ),
    (
        'za-rooikrans', 'Rooikrans', 'za-worcester', 'Worcester district', None,
        [
            {'id': 'za-worcester', 'why': 'Parent Worcester WO district'},
            {'id': 'za-nuy', 'why': 'Fellow Worcester WO ward'},
            {'id': 'za-scherpenheuvel', 'why': 'Fellow Worcester WO ward'},
        ],
        ['Rooikrans', 'Rooikrans WO'], False,
    ),
    (
        'za-scherpenheuvel', 'Scherpenheuvel', 'za-worcester', 'Worcester district', None,
        [
            {'id': 'za-worcester', 'why': 'Parent Worcester WO district'},
            {'id': 'za-moordkuil', 'why': 'Fellow Worcester WO ward'},
            {'id': 'za-stettyn', 'why': 'Fellow Worcester WO ward'},
        ],
        ['Scherpenheuvel', 'Scherpenheuvel WO'], False,
    ),
    (
        'za-stettyn', 'Stettyn', 'za-worcester', 'Worcester district', None,
        [
            {'id': 'za-worcester', 'why': 'Parent Worcester WO district'},
            {'id': 'za-scherpenheuvel', 'why': 'Fellow Worcester WO ward'},
            {'id': 'za-moordkuil', 'why': 'Fellow Worcester WO ward'},
        ],
        ['Stettyn', 'Stettyn WO'], False,
    ),
]


def apply_regions_and_search():
    sp = ROOT / 'data/web/search.json'
    sj = json.loads(sp.read_text('utf8'))
    by_s = {(x['k'], x['id']): x for x in sj}

    for (rid, local, _pid, parent_name, alt_afr, _trylist, aliases, use_wl) in ZA_PACK4:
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
                f'{local}{afr_part} is a demarcated Wine of Origin ward in {parent_name} '
                f'(Breede River Valley, Western Cape) under South Africa’s Liquor Products Act 60 of 1989 '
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
    print(f'{len(ZA_PACK4)} ZA Breede River Valley WO Wards updated')
