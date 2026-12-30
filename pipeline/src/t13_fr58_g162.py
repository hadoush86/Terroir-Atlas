"""Tier 13, France Creations — Named Single #1: Visan (Côtes du Rhône Villages), group 162 (30 Dec 2026):
+1 newly created official named village DGC (1,781 curated total; all 21/21 Côtes du Rhône Villages DGCs complete).

Creates the missing official DGC « Visan » within AOC Côtes du Rhône Villages:
  - Region ID: fr-cotes-du-rhone-villages-visan
  - Local name: Côtes du Rhône Villages Visan
  - Parent: fr-cotes-du-rhone-villages (now 21/21 official named village DGCs)
  - Colours: still white, red, and rosé (2026 cahier III.2)
  - Commune: Visan (Département du Vaucluse) (2026 cahier IV.1b)
  - Boundary: clearly labelled marker pin at Visan commune (Vaucluse) (approx=True, boundary_file=None,
    boundary_source_tier='approx', bsrc='approx') — a marker, NOT the parcel boundary.

Sources (official only, accessed 2026-12-28 / 2026-12-30):
  - Cahier des charges AOC « Côtes du Rhône Villages » (arrêté du 27 novembre 2026, JORF 2 décembre 2026,
    BO Agri 10 décembre 2026)
  - EU Official Journal (19 March 2025): Standard amendment PDO-FR-A0664-AM08 (removal of Laudun DGC)

Run after t13_fr57_g161.py, before build_curated.py. Safe to run again: idempotent.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load
from t13_fr20_g124 import CDC_CDRV, EU_CDRV_AM08

PARENT_ID = 'fr-cotes-du-rhone-villages'
RID = 'fr-cotes-du-rhone-villages-visan'
DGC = 'Visan'
LOCAL_NAME = 'Côtes du Rhône Villages Visan'
COMMUNES = 'Visan (Vaucluse)'
MARKER_XY = [4.951, 44.314]
MARKER_NOTE = (
    'Marker pin at Visan commune (Vaucluse) (a marker, not the parcel boundary). The official INAO parcel '
    'boundary of this complementary geographical name is not available in this atlas.'
)

PERMITTED = [
    'bourboulenc',
    'brun-argente',
    'caladoc',
    'carignan-noir',
    'cinsaut',
    'clairette-blanche',
    'clairette-rose',
    'counoise',
    'garnacha-blanca',
    'garnacha-roja',
    'garnacha-tinta',
    'marsanne',
    'marselan',
    'monastrell',
    'muscardin',
    'piquepoul-blanc',
    'piquepoul-noir',
    'plant-de-couston',
    'roussanne',
    'syrah',
    'terret-noir',
    'trebbiano-toscano',
    'vermentino',
    'viognier',
]

CDC_CDRV_23 = {
    'url': 'https://info.agriculture.gouv.fr/boagri/document_administratif-74366017-ee33-4789-9d4b-725123bcefc2/telechargement',
    'title': 'Cahier des charges: Côtes du Rhône Villages (arrêté of 27 November 2026)',
    'publisher': 'INAO / Ministère de l’Agriculture (Bulletin officiel)',
    'accessed': '2026-12-23',
    'tier': 'official',
}

RULE_UPDATES = [
    {
        'status': 'in_force',
        'title': 'Vermentino (Rolle) is allowed',
        'text': (
            'The rules of 27 November 2026 make Vermentino, known in France as Rolle, an accessory grape for white, '
            'red and rosé wines. Before, it was only a trial grape, listed under the name Rolle. In whites the six '
            'main grapes must fill at least 60% of the vineyard, down from 80%, so accessory grapes together stay at '
            '40% or less. In reds and rosés, white grapes may fill at most 10%. On the label: EU law lets only wines '
            'from Italy, Australia, the United States and Croatia name the grape Vermentino. The EU table does not '
            'mention the name Rolle, so whether a label may use it is not settled here.'
        ),
        'sources': [
            CDC_CDRV_23,
            {
                'url': 'https://extranet.inao.gouv.fr/fichier/PNO2024CotesduRhoneVillages.pdf',
                'title': 'Côtes du Rhône Villages: the earlier rules and their 2024 changes (Rolle as a trial grape; main white grapes at least 80%)',
                'publisher': 'INAO (national opposition procedure)',
                'accessed': '2026-12-23',
                'tier': 'official',
            },
            {
                'url': 'https://eur-lex.europa.eu/eli/reg_del/2019/33/oj',
                'title': 'Delegated Regulation (EU) 2019/33, article 50(4) and Annex IV, part B',
                'publisher': 'European Union, EUR-Lex',
                'accessed': '2026-12-23',
                'tier': 'official',
            },
        ],
        'checked': '2026-12-23',
    },
    {
        'status': 'in_force',
        'title': 'Caladoc, Couston and Marselan for reds and rosés',
        'text': (
            'The rules of 27 November 2026 list Caladoc, Couston and Marselan among the accessory grapes for red and '
            'rosé wines. The main grapes, Grenache, Syrah and Mourvèdre, must fill at least 80% of the vineyard.'
        ),
        'sources': [CDC_CDRV_23],
        'checked': '2026-12-23',
    },
]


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
                    'AOC Côtes du Rhône Villages initially recognised by decree of 2 November 1966; current cahier des '
                    'charges homologated by arrêté of 27 November 2026 (JORF 2 December 2026, BO Agri 10 December 2026; '
                    '21 named village DGCs, extending still white wine to all 21 DGCs). Individual DGC recognition date '
                    'is not stated separately in the checked documents.'
                ),
            },
            'governing_body': 'INAO',
            'status_note': 'Complementary geographical name within the AOC Côtes du Rhône Villages',
        },
        'identity_sources': [CDC_CDRV],
        'location': {
            'boundary_file': None,
            'boundary_source_tier': 'approx',
            'approx': True,
            'resolution': 'approx',
            'centroid': MARKER_XY,
            'bbox': [MARKER_XY[0], MARKER_XY[1], MARKER_XY[0], MARKER_XY[1]],
            'sources': [CDC_CDRV],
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
                'Still white, red, and rosé (2026 cahier III.2). Reds and rosés: Grenache N, Mourvèdre N, and Syrah N '
                'principal (≥80% of planting; red blend ≥2 varieties incl. Grenache with principal ≥66%; rosé blend '
                '≥2 varieties), with southern Rhône accessory varieties (white grapes ≤10% of planting) and VIFA '
                '(Carignan blanc, Floréal, Vidoc) under convention. Whites: Bourboulenc B, Clairette B, Grenache '
                'blanc B, Marsanne B, Roussanne B, and Viognier B principal (≥60% of planting; majority in blend), '
                'with Clairette rose, Grenache gris, Piquepoul blanc, Ugni blanc, and Vermentino B accessory plus '
                'VIFA (Carignan blanc, Floréal) under convention (arrêté of 27 November 2026, cahier V & IX).'
            ),
            'sources': [CDC_CDRV],
        },
        'rule_updates': RULE_UPDATES,
        'styles': {
            'colours': ['red', 'white', 'rose'],
            'colours_source': CDC_CDRV_23,
        },
        'history': {
            'text': (
                f'{LOCAL_NAME} is one of 21 named village geographical designations (dénomination géographique '
                f'complémentaire, not a premier cru) within AOC Côtes du Rhône Villages, covering {COMMUNES}. '
                'AOC Côtes du Rhône Villages was initially recognised by decree of 2 November 1966 (following '
                'AOC Côtes du Rhône in 1937); the current cahier des charges was homologated by arrêté of '
                '27 November 2026 (JORF 2 December 2026, BO Agri 10 December 2026). Still white, red, and rosé '
                '(2026 cahier III.2).'
            ),
            'key_dates': [
                {'year': 1937, 'event': 'Parent regional AOC Côtes du Rhône recognised'},
                {'year': 1966, 'event': 'AOC Côtes du Rhône Villages initially recognised (decree of 2 November 1966)'},
                {'year': 2025, 'event': 'Laudun removed as DGC upon standalone AOC recognition (EU amendment PDO-FR-A0664-AM08, 19 March 2025)'},
                {'year': 2026, 'event': 'Updated cahier des charges homologated, extending white wine to all 21 DGCs (arrêté of 27 November 2026, JORF 2 December 2026)'},
            ],
            'sources': [CDC_CDRV, EU_CDRV_AM08],
        },
    }
    (ROOT / f'data/regions/{RID}.json').write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')


def update_parent_and_web():
    # 1. Parent data/regions/fr-cotes-du-rhone-villages.json
    pp = ROOT / f'data/regions/{PARENT_ID}.json'
    pd = json.loads(pp.read_text('utf8'))
    pd['children'] = sorted(set(pd.get('children', [])) | {RID})
    pp.write_text(json.dumps(pd, ensure_ascii=False, indent=1), 'utf8')

    # 2. data/web/regions.json
    rp = ROOT / 'data/web/regions.json'
    rj = json.loads(rp.read_text('utf8'))
    by_r = {e['id']: e for e in rj}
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
        'bs': ['vallee-du-rhone-provence'],
        'rk': 2265,
        'th': None,
    }
    if RID in by_r:
        rj[rj.index(by_r[RID])] = entry
    else:
        rj.append(entry)
        by_r[RID] = entry
    pe = by_r[PARENT_ID]
    pe['kids'] = sorted(set(pe.get('kids', [])) | {RID})
    rj.sort(key=lambda e: e['id'])
    rp.write_text(json.dumps(rj, ensure_ascii=False, separators=(',', ':')), 'utf8')

    # 3. data/web/search.json
    sp = ROOT / 'data/web/search.json'
    sj = json.loads(sp.read_text('utf8'))
    by_s = {(e['k'], e['id']): e for e in sj}
    aliases = list(dict.fromkeys(b11.norm(n) for n in (LOCAL_NAME, f'Côtes du Rhône {DGC}', DGC)))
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
