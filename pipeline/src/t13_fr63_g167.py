"""Tier 13, France Creations — Named Single #11: Latour-de-France (Côtes du Roussillon Villages),
group 167 (30 Dec 2026): +1 newly created official geographic denomination (1,791 curated total;
all 5/5 Côtes du Roussillon Villages DGCs complete).

Creates the remaining missing official Côtes du Roussillon Villages DGC (Pyrénées-Orientales):
  - fr-cotes-du-roussillon-villages-latour-de-france: Côtes du Roussillon Villages Latour-de-France [2.6498, 42.7701]
  - Parent: fr-cotes-du-roussillon-villages (now 5/5 official DGCs complete)
  - Colour: still dry red only (arrêté du 26 novembre 2025, cahier III)
  - Boundary: clearly labelled marker pin in Latour-de-France commune (approx=True, boundary_file=None,
    boundary_source_tier='approx', bsrc='approx') — a marker, NOT the parcel boundary.

Sources (official only, accessed 2026-12-28 / 2026-12-30):
  - Cahier des charges de l’AOC « Côtes du Roussillon Villages » (arrêté du 26 novembre 2025,
    JORF 3 décembre 2025, BO Agri 11 décembre 2025, AGRT2526031A), Ministère de l’Agriculture (BO Agri) / INAO
  - Arrêté du 26 novembre 2025 homologuant le cahier des charges de l’AOC « Côtes du Roussillon Villages »
    (JORF n°0283, 3 décembre 2025), Légifrance / Journal officiel

Run after t13_fr62_g166.py, before build_curated.py. Safe to run again: idempotent.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT
from t13_fr46_g150 import CDC_CRV, JO_CRV_2025

PARENT_ID = 'fr-cotes-du-roussillon-villages'
SRCS = [CDC_CRV, JO_CRV_2025]

RID = 'fr-cotes-du-roussillon-villages-latour-de-france'
DGC_NAME = 'Latour-de-France'
LOCAL_NAME = 'Côtes du Roussillon Villages Latour-de-France'
XY = [2.6498, 42.7701]
RK = 3684

PERMITTED = ['carignan-noir', 'garnacha-tinta', 'monastrell', 'syrah', 'garnacha-peluda']
GRAPE_SHORT = 'Grenache, Carignan, Syrah'
GRAPES_NOTE = (
    'Still dry red only (cahier III, V.1–V.2, IX.1a): principals Carignan N, Grenache N, Mourvèdre N and '
    'Syrah N (≥80% of holding; largest principal ≤70%, Carignan N ≤60%; Mourvèdre N + Syrah N together or '
    'separately ≥30%), accessory Lledoner Pelut N (≤20% in blend). At least 2 varieties in holding and blend '
    '(largest ≤80% in blend); small non-vinifying growers (<1.50 ha, ≥50% principals) exempt from holding proportions.'
)
COMMUNES_TXT = (
    '5 communes in Pyrénées-Orientales (cahier IV.1c & IV.2c, 2024 Official Geographic Code): Latour-de-France '
    'in full, plus specified lieux-dits in Cassagnes (10 lieux-dits), Estagel (Roubials), Montner (4 lieux-dits) '
    'and Planèzes (6 lieux-dits).'
)
SITE_TXT = (
    'Cahier X.3 places Latour-de-France at the outlet of the Agly valley on warm soils suited to Grenache N '
    'and sunny hillsides suited to Carignan N, with Syrah N on cooler soils adding a spicy aromatic touch.'
)
TASTE_TXT = (
    'Cahier X.2 describes wild, spicy notes on balanced, powerful, flavoursome reds with strong keeping aptitude '
    '(no numbered keeping years stated).'
)
STYLE_EXTRA = 'No compulsory carbonic maceration for Carignan N (unlike Caramany and Lesquerde).'
ELEVAGE_TXT = (
    'Élevage at least until 31 January of the year after harvest, consumer release from 15 February '
    '(circulation between approved warehouses from 15 December of harvest year, IX.2 & IX.5).'
)
YEAR_NOTE = (
    'AOC Côtes du Roussillon Villages initially recognised by decree of 28 March 1977 (cahier I); cahier X.1b '
    'notes Latour-de-France held DGC status at the 1977 recognition and records geographic-area approval on '
    '20 October 1976 (IV.1c; current cahier homologated by arrêté of 26 November 2025, JORF 3 December 2025).'
)
ALIASES = [
    LOCAL_NAME,
    'Cotes du Roussillon Villages Latour-de-France',
    'Côtes du Roussillon Villages Latour de France',
    'Cotes du Roussillon Villages Latour de France',
    'Latour-de-France',
    'Latour de France',
]


def make_region():
    marker_note = (
        'Marker pin in Latour-de-France commune (Pyrénées-Orientales) (a marker, not the parcel boundary). '
        'The official INAO parcel boundary of this geographic denomination is not available in this atlas.'
    )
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
                'value': 1977,
                'unit': 'year',
                'note': YEAR_NOTE,
                'sources': SRCS,
            },
            'governing_body': 'INAO',
            'status_note': 'Complementary geographical name within the AOC Côtes du Roussillon Villages',
        },
        'identity_sources': SRCS,
        'location': {
            'boundary_file': None,
            'boundary_source_tier': 'approx',
            'approx': True,
            'resolution': 'approx',
            'centroid': XY,
            'bbox': [XY[0], XY[1], XY[0], XY[1]],
            'sources': SRCS,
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
            'note': GRAPES_NOTE,
            'sources': SRCS,
        },
        'styles': {
            'colours': ['red'],
            'colours_source': CDC_CRV,
        },
        'history': {
            'text': (
                f'{DGC_NAME} is one of 5 official geographic denominations (DGCs) of AOC Côtes du Roussillon Villages '
                f'(cahier II; all 5 official DGCs have pages in this atlas). {SITE_TXT} Latour-de-France held DGC '
                'status at the 1977 recognition (geographic area approved 20 October 1976). Parent AOC Côtes du '
                'Roussillon Villages was initially recognised by decree of 28 March 1977 (cahier homologated by arrêté '
                'of 26 November 2025, JORF 3 December 2025, BO Agri 11 December 2025).'
            ),
            'key_dates': [
                {'year': 1976, 'event': 'Latour-de-France geographic area approved by INAO (20 October 1976, cahier IV.1c)'},
                {'year': 1977, 'event': 'AOC Côtes du Roussillon Villages and DGC Latour-de-France recognised (decree of 28 March 1977)'},
                {'year': 2025, 'event': 'Current cahier homologated (arrêté of 26 November 2025, JORF 3 December 2025)'},
            ],
            'sources': SRCS,
        },
    }
    (ROOT / f'data/regions/{RID}.json').write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')


def update_parent_and_web():
    # 1. Parent data/regions/fr-cotes-du-roussillon-villages.json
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
        'xy': XY,
        'bbox': [XY[0], XY[1], XY[0], XY[1]],
        'bsrc': 'approx',
        'tile': None,
        'bs': ['languedoc-roussillon'],
        'rk': RK,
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
    se = {
        'k': 'region',
        'id': RID,
        't': LOCAL_NAME,
        's': 'Dénomination géographique complémentaire (DGC) · France',
        'n': list(dict.fromkeys(b11.norm(n) for n in ALIASES)),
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
        'sk': ['black'],
    }
    fp.write_text(json.dumps(fj, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    make_region()
    update_parent_and_web()
    print('1 Côtes du Roussillon Villages DGC created:', RID)
