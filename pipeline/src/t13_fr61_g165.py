"""Tier 13, France Creations — Named Singles #6 & #7: Chânes & Saint-Symphorien-d'Ancelles (Beaujolais),
group 165 (30 Dec 2026): +2 newly created official commune-of-origin designations (1,787 curated total;
all 30/30 Beaujolais commune-of-origin designations complete).

Creates the remaining 2 missing official Beaujolais commune-of-origin DGCs (Saône-et-Loire):
  - fr-beaujolais-chanes: Beaujolais Chânes [4.75691, 46.25109]
  - fr-beaujolais-saint-symphorien-d-ancelles: Beaujolais Saint-Symphorien-d'Ancelles [4.77010, 46.19265]
  - Parent: fr-beaujolais (now 30/30 authorised communes + Beaujolais Villages = 31 children)
  - Colours: still red, rosé and white (arrêté du 5 août 2026, cahier II.3 / IV.1c; primeur/nouveau prohibited)
  - Boundaries: clearly labelled marker pins in each commune (approx=True, boundary_file=None,
    boundary_source_tier='approx', bsrc='approx') — markers, NOT parcel boundaries.

Sources (official only, accessed 2026-12-28 / 2026-12-30):
  - Cahier des charges de l'AOC Beaujolais (arrêté du 5 août 2026, JORF 13 août 2026, BO Agri 20 août 2026, NOR AGRT2620041A)
  - INAO product records for Beaujolais Chânes rouge (25381) and Beaujolais Saint-Symphorien-d'Ancelles rosé (25494)

Run after t13_fr60_g164.py, before build_curated.py. Safe to run again: idempotent.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT
from t13_fr10_g114 import CDC_BJ26, JORF_BJ26

PARENT_ID = 'fr-beaujolais'

INAO_CHANES = {
    'url': 'https://www.inao.gouv.fr/produit/beaujolais-chanes-rouge-25381',
    'title': 'Beaujolais Chânes rouge (in French)',
    'publisher': 'INAO',
    'accessed': '2026-12-30',
    'tier': 'official',
}
INAO_SSA = {
    'url': 'https://www.inao.gouv.fr/produit/beaujolais-saint-symphorien-dancelles-rose-25494',
    'title': "Beaujolais Saint-Symphorien-d'Ancelles rosé (in French)",
    'publisher': 'INAO',
    'accessed': '2026-12-30',
    'tier': 'official',
}

PERMITTED = [
    'aligote',
    'chardonnay-blanc',
    'gamay-noir',
    'gamay-teinturier-de-bouze',
    'gamay-teinturier-de-chaudenay',
    'melon',
    'pinot-gris',
    'pinot-noir',
]

# (rid, commune, local_name, dept, xy, rk, inao_src, extra_aliases)
NEW_COMMUNES = [
    (
        'fr-beaujolais-chanes',
        'Chânes',
        'Beaujolais Chânes',
        'Saône-et-Loire',
        [4.75691, 46.25109],
        3679,
        INAO_CHANES,
        ['Beaujolais Chanes', 'Chanes'],
    ),
    (
        'fr-beaujolais-saint-symphorien-d-ancelles',
        "Saint-Symphorien-d'Ancelles",
        "Beaujolais Saint-Symphorien-d'Ancelles",
        'Saône-et-Loire',
        [4.77010, 46.19265],
        3680,
        INAO_SSA,
        [
            'Beaujolais Saint Symphorien d Ancelles',
            'Saint Symphorien d Ancelles',
            'Beaujolais Saint-Symphorien-dAncelles',
            'Saint-Symphorien-dAncelles',
        ],
    ),
]


def make_region(rid, commune, local_name, dept, xy, inao_src):
    marker_note = (
        f'Marker pin in {commune} commune ({dept}) (a marker, not the parcel boundary). '
        'The official INAO parcel boundary of this commune designation is not available in this atlas.'
    )
    d = {
        'id': rid,
        'name': {'local': local_name},
        'country': 'FR',
        'parent': PARENT_ID,
        'children': [],
        'classification': {
            'scheme': 'French AOC (INAO)',
            'level': 'Dénomination géographique complémentaire (DGC)',
            'eu_type': None,
            'register_id': f'INAO denom {local_name}',
            'status': 'national_only',
            'year_created': {
                'value': None,
                'note': (
                    'AOC Beaujolais recognised 12 September 1937; 31 northern communes authorised to add their commune '
                    'name in 1943 and grouped under the Villages mention on 21 April 1950 (cahier X.1b); parcel area '
                    'approvals 1972–2010 (cahier IV.2); current homologated cahier des charges arrêté du 5 août 2026 '
                    '(JORF 13 août 2026; BO Agri 20 août 2026). Individual commune-name decree date is not stated '
                    'separately in the checked documents.'
                ),
            },
            'governing_body': 'INAO',
            'status_note': 'Complementary geographical name within the AOC Beaujolais',
        },
        'identity_sources': [CDC_BJ26, inao_src],
        'location': {
            'boundary_file': None,
            'boundary_source_tier': 'approx',
            'approx': True,
            'resolution': 'approx',
            'centroid': xy,
            'bbox': [xy[0], xy[1], xy[0], xy[1]],
            'sources': [CDC_BJ26, inao_src],
            'boundary_note': marker_note,
        },
        'completeness': {
            'phase': 'index',
            'expert_reviewed': False,
            'missing': ['boundary', 'sommelier layer', 'soil units from an official soil map'],
        },
        'grapes': {
            'permitted': PERMITTED,
            'unresolved': [],
            'note': (
                'White: Chardonnay B only (cahier V.1a; Aligoté transitional expired harvest 2024). Red and rosé: '
                'Gamay N principal, with Aligoté B, Chardonnay B, Gamay de Bouze N, Gamay de Chaudenay N, Melon B, '
                'Pinot Gris G and Pinot Noir N as accessories (Bouze + Chaudenay max 10% planting and blend; other '
                'accessories interplanted only, max 15% total per parcel) (arrêté of 5 August 2026, cahier V).'
            ),
            'sources': [CDC_BJ26],
        },
        'styles': {
            'colours': ['red', 'white', 'rose'],
            'colours_source': CDC_BJ26,
        },
        'history': {
            'text': (
                f'{local_name} is one of 30 authorised commune-of-origin designations (cahier II.3, IV.1c; 24 in Rhône '
                f'and 6 in Saône-et-Loire) within AOC Beaujolais, located in the commune of {commune} ({dept}). AOC '
                'Beaujolais was initially recognised by decree of 12 September 1937, northern communes were authorised '
                'to add their commune name in 1943 and grouped under the Villages mention on 21 April 1950, and the '
                'current cahier des charges was homologated by arrêté of 5 August 2026 (BO Agri 20 August 2026). '
                'Commune-name wines meet Villages conditions in still red, rosé and white, and may not carry the '
                'primeur or nouveau mention.'
            ),
            'key_dates': [
                {'year': 1937, 'event': 'AOC Beaujolais initially recognised (decree of 12 September 1937)'},
                {'year': 1943, 'event': 'Northern communes authorised to add their commune name to AOC Beaujolais (cahier X.1b)'},
                {'year': 1950, 'event': 'Communes grouped under the Beaujolais Villages mention (21 April 1950)'},
                {'year': 2026, 'event': 'Homologated cahier des charges approved (arrêté of 5 August 2026, BO Agri 20 August 2026)'},
            ],
            'sources': [CDC_BJ26, JORF_BJ26, inao_src],
        },
    }
    (ROOT / f'data/regions/{rid}.json').write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')


def update_parent_and_web():
    new_ids = {row[0] for row in NEW_COMMUNES}

    # 1. Parent data/regions/fr-beaujolais.json
    pp = ROOT / f'data/regions/{PARENT_ID}.json'
    pd = json.loads(pp.read_text('utf8'))
    pd['children'] = sorted(set(pd.get('children', [])) | new_ids)
    pp.write_text(json.dumps(pd, ensure_ascii=False, indent=1), 'utf8')

    # 2. data/web/regions.json
    rp = ROOT / 'data/web/regions.json'
    rj = json.loads(rp.read_text('utf8'))
    by_r = {x['id']: x for x in rj}
    for rid, commune, local_name, dept, xy, rk, inao_src, extra in NEW_COMMUNES:
        entry = {
            'id': rid,
            'local': local_name,
            'en': None,
            'tr': None,
            'alt': None,
            'c': 'FR',
            'lvl': 'Dénomination géographique complémentaire (DGC)',
            'eu': None,
            'st': 'national_only',
            'parent': PARENT_ID,
            'kids': [],
            'xy': xy,
            'bbox': [xy[0], xy[1], xy[0], xy[1]],
            'bsrc': 'approx',
            'tile': None,
            'bs': ['bourgogne-beaujolais-savoie-jura'],
            'rk': rk,
            'th': None,
        }
        if rid in by_r:
            rj[rj.index(by_r[rid])] = entry
        else:
            rj.append(entry)
            by_r[rid] = entry
    pe = by_r[PARENT_ID]
    pe['kids'] = sorted(set(pe.get('kids', [])) | new_ids)
    rj.sort(key=lambda x: x['id'])
    rp.write_text(json.dumps(rj, ensure_ascii=False, separators=(',', ':')), 'utf8')

    # 3. data/web/search.json
    sp = ROOT / 'data/web/search.json'
    sj = json.loads(sp.read_text('utf8'))
    by_s = {(x['k'], x['id']): x for x in sj}
    for rid, commune, local_name, dept, xy, rk, inao_src, extra in NEW_COMMUNES:
        cands = [
            local_name,
            f'Beaujolais-{commune}',
            commune,
        ] + extra
        aliases = list(dict.fromkeys(b11.norm(n) for n in cands))
        se = {
            'k': 'region',
            'id': rid,
            't': local_name,
            's': 'Dénomination géographique complémentaire (DGC) · France',
            'n': aliases,
        }
        if ('region', rid) in by_s:
            sj[sj.index(by_s['region', rid])] = se
        else:
            sj.append(se)
    sp.write_text(json.dumps(sj, ensure_ascii=False, separators=(',', ':')), 'utf8')

    # 4. data/web/facets.json
    fp = ROOT / 'data/web/facets.json'
    fj = json.loads(fp.read_text('utf8'))
    for rid, *_ in NEW_COMMUNES:
        fj[rid] = {
            'lvl': 'Dénomination géographique complémentaire (DGC)',
            'w': 'old',
            'g': PERMITTED,
            'sk': ['black', 'grey/pink', 'white'],
        }
    fp.write_text(json.dumps(fj, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, commune, local_name, dept, xy, rk, inao_src, extra in NEW_COMMUNES:
        make_region(rid, commune, local_name, dept, xy, inao_src)
    update_parent_and_web()
    print(len(NEW_COMMUNES), 'regions created:', [r[0] for r in NEW_COMMUNES])
