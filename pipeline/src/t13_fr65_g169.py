"""Tier 13, France Creations — Named Single #13: Puy-Notre-Dame (Saumur),
group 169 (30 Dec 2026): +1 newly created official geographic denomination (1,793 curated total;
final France named single complete).

Creates the official Saumur geographic denomination (Maine-et-Loire & Vienne):
  - fr-saumur-puy-notre-dame: Saumur Puy-Notre-Dame [-0.2281, 47.1142] (Le Puy-Notre-Dame commune)
  - Parent: fr-saumur (now 2 children: fr-saumur-mousseux, fr-saumur-puy-notre-dame)
  - Colour: still red only (arrêté du 13 mai 2026, cahier III.2)
  - Boundary: clearly labelled marker pin in Le Puy-Notre-Dame commune (approx=True, boundary_file=None,
    boundary_source_tier='approx', bsrc='approx') — a marker, NOT the parcel boundary.

Sources (official only, accessed 2026-12-30):
  - Cahier des charges de l’AOC « Saumur » (homologué par arrêté du 13 mai 2026, JORF 19 mai 2026,
    BO Agri 21 mai 2026), Ministère de l’Agriculture (BO Agri) / INAO
  - Arrêté du 13 mai 2026 homologuant le cahier des charges de l’AOC « Saumur » (JORFTEXT000054110730,
    JORF 19 mai 2026), Légifrance / Journal officiel

Run after t13_fr64_g168.py, before build_curated.py. Safe to run again: idempotent.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT

ACC = '2026-12-30'

CDC_SAUMUR = {
    'url': 'https://info.agriculture.gouv.fr/boagri/document_administratif-8acb7143-49ca-4e68-a032-d947fa576460/telechargement',
    'title': 'Cahier des charges de l’AOC « Saumur » (homologué par arrêté du 13 mai 2026, JORF 19 mai 2026, BO Agri 21 mai 2026) (in French)',
    'publisher': 'Ministère de l’Agriculture (BO Agri) / INAO',
    'accessed': ACC,
    'tier': 'official',
}
JO_SAUMUR_2026 = {
    'url': 'https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000054110730',
    'title': 'Arrêté du 13 mai 2026 homologuant le cahier des charges de l’AOC « Saumur » (JORF 19 mai 2026) (in French)',
    'publisher': 'Légifrance / Journal officiel',
    'accessed': ACC,
    'tier': 'official',
}

PARENT_ID = 'fr-saumur'
SRCS = [CDC_SAUMUR, JO_SAUMUR_2026]

RID = 'fr-saumur-puy-notre-dame'
DGC_NAME = 'Puy-Notre-Dame'
LOCAL_NAME = 'Saumur Puy-Notre-Dame'
XY = [-0.2281, 47.1142]
RK = 3686

PERMITTED = ['cabernet-franc', 'cabernet-sauvignon']
GRAPE_SHORT = 'Cabernet Franc, Cabernet Sauvignon'
GRAPES_TXT = (
    'Principal variety: Cabernet Franc N; accessory variety: Cabernet Sauvignon N (≤15% of the holding’s '
    'encépagement and ≤15% of the blend; cahier V.1, V.2 & IX.1a).'
)
STYLE_TXT = (
    'Still red only (cahier III.2). Malolactic fermentation compulsory (malic acid ≤0.4 g/l); fermentable '
    'sugar ≤3 g/l; all enrichment prohibited; wood chips prohibited; élevage at least until 1 June of the '
    'year after harvest and consumer release from 1 June of the year after harvest; vintage year mandatory '
    'on the label (100% of stated harvest); may carry the larger geographic unit « Vin de Loire » (cahier IX & XII).'
)
LEVELS_TXT = (
    'Saumur DGC « Puy-Notre-Dame » (recognised 2007; parcel identification criteria fixed by INAO 29 May 2008; '
    'current cahier arrêté 13 May 2026, JORF 19 May 2026, BO Agri 21 May 2026): annual pre-31 January parcel '
    'declaration and vineyard signposting required (Chap II.I.1°); density ≥4,500 vines/ha (row spacing ≤2.20 m, '
    'in-row ≥0.90 m, or ≥0.80 m on >10% slope); pruning max 9 buds/vine (or +2 buds if ≤9 fruiting shoots at '
    '11–12 leaves); max parcel load 8,500 kg/ha; shoot thinning mandatory by 15 July; controlled inter-row '
    'cover crop or soil tillage mandatory; irrigation prohibited; must sugar ≥216 g/l, natural alcohol ≥12.0%; '
    'yield 50 hl/ha, ceiling 56 hl/ha; young-vine entry 3rd year after planting; all enrichment and wood chips '
    'prohibited; élevage and consumer release from 1 June of the year after harvest; vintage mandatory on label.'
)
COMMUNES_TXT = (
    '10 communes across 2 departments (cahier IV.1, COG 2023) with parcel identification (IV.2b) — '
    'Maine-et-Loire (6): Brossay, Doué-en-Anjou (communes déléguées Meigné and Les Verchers-sur-Layon only), '
    'Épieds, Le Puy-Notre-Dame, Les Ulmes, Vaudelnay; Vienne (4): Berrie, Pouançay, '
    'Saint-Léger-de-Montbrillais, Saix. Map shows a marker pin in Le Puy-Notre-Dame commune '
    '(a marker, not the parcel boundary).'
)
TASTE_TXT = (
    'Cahier X.2 and X.3 describe Saumur Puy-Notre-Dame from clay-limestone hillside parcels ("vins dits de '
    'tuffe") as structured reds with deep, sustained colour and greater aromatic complexity showing very ripe '
    'red fruit and black fruit, built for ageing.'
)
AGE_DICT = {
    'na': (
        'Not available: no checked source states how many years Saumur Puy-Notre-Dame keeps '
        '(minimum élevage until 1 June of the year after harvest is before sale).'
    )
}
ALIASES = [
    LOCAL_NAME,
    'Saumur Puy Notre Dame',
    'Puy-Notre-Dame',
    'Puy Notre Dame',
    'Le Puy-Notre-Dame',
    'Le Puy Notre Dame',
]


def make_region():
    marker_note = (
        'Marker pin in Le Puy-Notre-Dame commune (Maine-et-Loire) (a marker, not the parcel boundary). '
        'The official INAO parcel identification boundary of this geographic denomination is not available in this atlas.'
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
                'value': 2007,
                'unit': 'year',
                'note': (
                    'DGC « Puy-Notre-Dame » recognised in 2007 (cahier X.3); parcel identification criteria '
                    'fixed by INAO national committee 29 May 2008 (cahier IV.2b). Parent AOC Saumur recognised '
                    '14 November 1936 (white), 9 September 1937 (red/rosé), 14 May 1938 (sparkling white) and '
                    '31 December 1957 (sparkling rosé). Current cahier homologated by arrêté of 13 May 2026 '
                    '(JORF 19 May 2026, BO Agri 21 May 2026).'
                ),
                'sources': SRCS,
            },
            'governing_body': 'INAO',
            'status_note': 'Complementary geographical name within the AOC Saumur (PDO-FR-A0260)',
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
            'note': GRAPES_TXT,
            'sources': SRCS,
        },
        'styles': {
            'colours': ['red'],
            'colours_source': CDC_SAUMUR,
        },
        'history': {
            'text': (
                'Puy-Notre-Dame is the official geographic denomination (DGC) of AOC Saumur for still red wines '
                '(cahier II & III.2), recognised in 2007 on clay-limestone hillside parcels ("vins dits de tuffe") '
                'with parcel identification criteria fixed by INAO on 29 May 2008 (IV.2b, X.3). Parent AOC Saumur '
                'was recognised for red wine on 9 September 1937 (cahier I). Current cahier homologated by arrêté '
                'of 13 May 2026 (JORF 19 May 2026, BO Agri 21 May 2026).'
            ),
            'key_dates': [
                {'year': 1937, 'event': 'Parent AOC Saumur recognised for red and rosé wine (9 September 1937)'},
                {'year': 2007, 'event': 'DGC « Puy-Notre-Dame » recognised within AOC Saumur (cahier X.3)'},
                {'year': 2008, 'event': 'Parcel identification criteria fixed by INAO national committee (29 May 2008)'},
                {'year': 2026, 'event': 'Current cahier homologated (arrêté of 13 May 2026, JORF 19 May 2026)'},
            ],
            'sources': SRCS,
        },
    }
    (ROOT / f'data/regions/{RID}.json').write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')


def update_parent_and_web():
    # 1. Parent data/regions/fr-saumur.json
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
        'bs': ['val-de-loire-centre'],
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
    print('1 Saumur DGC created:', RID)
