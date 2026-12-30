"""Tier 13, France Creations — Named Single #5: Le Vernoy (Givry), group 164 (30 Dec 2026):
+1 newly created official premier cru climat (1,785 curated total; all 38/38 Givry premier cru climats complete).

Creates the missing 38th official premier cru climat « Le Vernoy » within AOC Givry:
  - Region ID: fr-givry-premier-cru-le-vernoy
  - Local name: Givry premier cru Le Vernoy
  - Parent: fr-givry (now 38/38 classified premier cru climats + generic level entry)
  - Colours: still red and still white (Décret n° 2011-1497; INAO product records for rouge & blanc)
  - Boundary: clearly labelled marker pin in Givry (Saône-et-Loire) [4.724, 46.774] (approx=True,
    boundary_file=None, boundary_source_tier='approx', bsrc='approx') — a marker, NOT the parcel boundary.

Sources (official only, accessed 2026-12-28 / 2026-12-30):
  - Cahier des charges de l’AOC Givry (homologué par décret n° 2011-1497 du 9 novembre 2011, EU PDO-FR-A0578)
  - Décret n° 2011-1497 du 9 novembre 2011 relatif à l’AOC Givry (Légifrance)
  - INAO: Givry premier cru Le Vernoy rouge (8690) & blanc (8689)

Run after t13_fr59_g163.py, before build_curated.py. Safe to run again: idempotent.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT
from t13_fr6_g110 import CDC_GIV, JORF_GIV

INAO_LV_R = {
    'url': 'https://www.inao.gouv.fr/produit/givry-premier-cru-le-vernoy-rouge-8690',
    'title': 'Givry premier cru Le Vernoy rouge (in French)',
    'publisher': 'INAO',
    'accessed': '2026-12-30',
    'tier': 'official',
}

PARENT_ID = 'fr-givry'
RID = 'fr-givry-premier-cru-le-vernoy'
CLIMAT = 'Le Vernoy'
LOCAL_NAME = 'Givry premier cru Le Vernoy'
MARKER_XY = [4.724, 46.774]
MARKER_NOTE = (
    'Marker pin in Givry commune (Saône-et-Loire) (a marker, not the parcel boundary). The official INAO parcel '
    'boundary of this premier cru climat is not available in this atlas.'
)
PERMITTED = ['chardonnay-blanc', 'pinot-blanc', 'pinot-gris', 'pinot-noir']


def make_region():
    d = {
        'id': RID,
        'name': {'local': LOCAL_NAME},
        'country': 'FR',
        'parent': PARENT_ID,
        'children': [],
        'classification': {
            'scheme': 'French AOC (INAO)',
            'level': 'Dénomination géographique complémentaire (DGC)',
            'eu_type': None,
            'register_id': f'INAO denom {LOCAL_NAME}',
            'status': 'national_only',
            'year_created': {
                'value': None,
                'note': (
                    'AOC Givry recognised 8 February 1946; premier cru parcel area approved by INAO national '
                    'committee 6 March 1997 and 16 November 2010; homologated cahier des charges Décret n° 2011-1497 '
                    'du 9 novembre 2011 (38 classified climats). Individual climat decree date is not stated '
                    'separately in the checked documents.'
                ),
            },
            'governing_body': 'INAO',
            'status_note': 'Complementary geographical name within the AOC Givry',
            'national_tier': 'Premier cru climat',
            'tier_note': "Named as such in INAO's official name for it; legally a dénomination géographique complémentaire (DGC) of its AOC.",
        },
        'identity_sources': [CDC_GIV, INAO_LV_R],
        'location': {
            'boundary_file': None,
            'boundary_source_tier': 'approx',
            'approx': True,
            'resolution': 'approx',
            'centroid': MARKER_XY,
            'bbox': [MARKER_XY[0], MARKER_XY[1], MARKER_XY[0], MARKER_XY[1]],
            'sources': [CDC_GIV, INAO_LV_R],
            'boundary_note': MARKER_NOTE,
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
                'Parent AOC Givry premier cru rules (Décret n° 2011-1497, cahier V): red — Pinot Noir N principal, '
                'with Chardonnay B and Pinot Gris G accessory (interplanted only, max 15% per parcel); white — '
                'Chardonnay B principal, with Pinot Blanc B and Pinot Gris G accessory (interplanted only, max 15% per parcel).'
            ),
            'sources': [CDC_GIV, JORF_GIV],
        },
        'styles': {
            'colours': ['red', 'white'],
            'colours_source': CDC_GIV,
        },
        'history': {
            'text': (
                f'{LOCAL_NAME} is one of 38 classified premier cru climats (dénomination géographique complémentaire) '
                'within AOC Givry (Côte Chalonnaise, Saône-et-Loire, Burgundy). AOC Givry was initially recognised by '
                'decree of 8 February 1946, the premier cru parcel area was approved by the INAO national committee on '
                '6 March 1997 and 16 November 2010, and the current cahier des charges was homologated by Décret '
                'n° 2011-1497 of 9 November 2011. Still red and white wines are permitted at premier cru level.'
            ),
            'key_dates': [
                {'year': 1946, 'event': 'AOC Givry initially recognised (decree of 8 February 1946)'},
                {'year': 1997, 'event': 'Premier cru parcel area approved by INAO national committee (6 March 1997)'},
                {'year': 2010, 'event': 'Updated premier cru parcel area approved by INAO national committee (16 November 2010)'},
                {'year': 2011, 'event': 'Homologated cahier des charges approved (Décret n° 2011-1497, 9 November 2011; 38 climats)'},
            ],
            'sources': [CDC_GIV, JORF_GIV, INAO_LV_R],
        },
    }
    (ROOT / f'data/regions/{RID}.json').write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')


def update_parent_and_web():
    # 1. Parent data/regions/fr-givry.json
    pp = ROOT / f'data/regions/{PARENT_ID}.json'
    pd = json.loads(pp.read_text('utf8'))
    pd['children'] = sorted(set(pd.get('children', [])) | {RID})
    pp.write_text(json.dumps(pd, ensure_ascii=False, indent=1), 'utf8')

    # 2. data/web/regions.json
    rp = ROOT / 'data/web/regions.json'
    rj = json.loads(rp.read_text('utf8'))
    by_r = {x['id']: x for x in rj}
    entry = {
        'id': RID,
        'local': LOCAL_NAME,
        'en': None,
        'tr': None,
        'alt': None,
        'c': 'FR',
        'lvl': 'Dénomination géographique complémentaire (DGC)',
        'eu': None,
        'st': 'national_only',
        'parent': PARENT_ID,
        'kids': [],
        'xy': MARKER_XY,
        'bbox': [MARKER_XY[0], MARKER_XY[1], MARKER_XY[0], MARKER_XY[1]],
        'bsrc': 'approx',
        'tile': None,
        'bs': ['bourgogne-beaujolais-savoie-jura'],
        'rk': 2953,
        'th': None,
    }
    if RID in by_r:
        rj[rj.index(by_r[RID])] = entry
    else:
        rj.append(entry)
        by_r[RID] = entry
    pe = by_r[PARENT_ID]
    pe['kids'] = sorted(set(pe.get('kids', [])) | {RID})
    rj.sort(key=lambda x: x['id'])
    rp.write_text(json.dumps(rj, ensure_ascii=False, separators=(',', ':')), 'utf8')

    # 3. data/web/search.json
    sp = ROOT / 'data/web/search.json'
    sj = json.loads(sp.read_text('utf8'))
    by_s = {(x['k'], x['id']): x for x in sj}
    aliases = list(dict.fromkeys(b11.norm(n) for n in (
        LOCAL_NAME,
        f'Givry 1er cru {CLIMAT}',
        f'Givry {CLIMAT}',
        CLIMAT,
    )))
    se = {
        'k': 'region',
        'id': RID,
        't': LOCAL_NAME,
        's': 'Dénomination géographique complémentaire (DGC) · France',
        'n': aliases,
    }
    if ('region', RID) in by_s:
        sj[sj.index(by_s['region', RID])] = se
    else:
        sj.append(se)
    sp.write_text(json.dumps(sj, ensure_ascii=False, separators=(',', ':')), 'utf8')

    # 4. data/web/facets.json
    fp = ROOT / 'data/web/facets.json'
    fj = json.loads(fp.read_text('utf8'))
    fj[RID] = {
        'lvl': 'Dénomination géographique complémentaire (DGC)',
        'w': 'old',
        'g': PERMITTED,
        'sk': ['black', 'grey/pink', 'white'],
    }
    fp.write_text(json.dumps(fj, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    make_region()
    update_parent_and_web()
    print('1 region created:', RID)
