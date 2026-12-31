"""Tier 13, Argentina Completeness Sweep — Proper Creation: Huaco / Valle de Huaco I.G. (Sanagasta, La Rioja),
group 178 (31 Dec 2026): +1 newly created official Argentine I.G. (1,977 curated total; 122 AR designations:
120 I.G. + 2 D.O.C.).

Argentina INV Register Completeness Sweep (Sept 2025 official PDF + 2026 INV resolutions):
  - Sept 2025 INV official register PDF (i.g._y_d.o.c._de_la_republica_argentina.pdf): 121/121 exact
    1-to-1 match with data/regions/ar-*.json (0 missing, 0 extra).
  - Gualtallary (Tupungato, Mendoza): NOT a registered INV I.G. or D.O.C. (appears only on the
    preliminary Padrón Básico, INV Res. C.18/2012 amending Res. C.23/99); no duplicate/fabricated I.G. created.
  - Post-Sept 2025 official INV I.G. creation:
    - ar-huaco: Huaco (official synonym: Valle de Huaco), Departamento Sanagasta, Provincia de La Rioja.
      Recognised, protected and registered by INV Resolución 6/2026 (RESOL-2026-6-APN-INV#MEC),
      sanctioned 16 October 2026, published in Boletín Oficial 22 October 2026.
    - Parent: ar-sanagasta (updated children=['ar-huaco'])
    - Boundary: clearly labelled marker pin at [-67.08310, -29.20602] in Departamento Sanagasta, La Rioja
      (approx=True, boundary_file=None, boundary_source_tier='approx', bsrc='approx') — a marker, NOT the
      delimited polygon boundary.

Sources (official only, accessed 2026-12-31):
  - Resolución 6/2026 (RESOL-2026-6-APN-INV#MEC) — Área de Huaco y Valle de Huaco: Reconócese, protégese
    y regístrase como Indicación Geográfica (IG), INV (16 October 2026, BO 22 October 2026)
  - Ley 25.163 — Normas generales para la designación y presentación de vinos y bebidas espirituosas de
    origen vínico de la Argentina, Congreso de la Nación Argentina
  - Resolución C.19/2012 — Procedimientos para la elaboración de vino con Indicación Geográfica, INV

Run after t13_ar2_g177.py, before build_curated.py. Safe to run again: idempotent.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT
from t13_ar1_g176 import AR_LEY_25163, AR_RES_19_2012, IG_NO_SINGLE_GRAPE_LIST, IG_RULE_BASE

ACC = '2026-12-31'

AR_RES_6_2026 = {
    'url': 'https://www.argentina.gob.ar/normativa/nacional/norma-431487/texto',
    'title': 'Resolución 6/2026 (RESOL-2026-6-APN-INV#MEC) — Área de Huaco y Valle de Huaco: Indicación Geográfica (in Spanish)',
    'publisher': 'Instituto Nacional de Vitivinicultura (INV)',
    'accessed': ACC,
    'tier': 'official',
}

SRCS_HUACO = [AR_RES_6_2026, AR_LEY_25163, AR_RES_19_2012]

RID = 'ar-huaco'
LOCAL_NAME = 'Huaco'
ALT_NAME = 'Valle de Huaco'
PARENT_ID = 'ar-sanagasta'
XY = [-67.08310, -29.20602]
RK = 3687

ALIASES = [
    'Huaco',
    'Valle de Huaco',
    'Huaco IG',
    'Valle de Huaco IG',
    'Huaco La Rioja',
    'Huaco Sanagasta',
]


def make_region():
    marker_note = (
        'Marker pin in Departamento Sanagasta, La Rioja (from INV Resolución 6/2026 map centre; '
        'a marker, not the delimited polygon boundary). The official INV polygon boundary of Huaco / Valle de Huaco '
        'is not stored as a vector polygon in this atlas.'
    )
    d = {
        'id': RID,
        'name': {
            'local': LOCAL_NAME,
            'alt': [ALT_NAME],
        },
        'country': 'AR',
        'parent': PARENT_ID,
        'children': [],
        'classification': {
            'scheme': 'Ley 25.163 (Argentina): Indicación Geográfica / Denominación de Origen Controlada',
            'level': 'I.G.',
            'eu_type': None,
            'register_id': 'INV RESOL-2026-6-APN-INV#MEC',
            'status': 'registered',
            'year_created': {
                'value': 2026,
                'unit': 'year',
                'sources': [AR_RES_6_2026],
                'note': 'Sanctioned 16 October 2026 and published in the Boletín Oficial on 22 October 2026 (INV Resolución 6/2026).',
            },
            'governing_body': 'Instituto Nacional de Vitivinicultura (INV)',
            'status_note': (
                'Location per INV Resolución 6/2026: Departamento Sanagasta, Provincia de La Rioja. '
                'Recognised under the name "Huaco" and its official synonym "Valle de Huaco" (RESOL-2026-6-APN-INV#MEC). '
                'Parent set by geographic containment; Argentine law has two categories, I.G. and D.O.C., not nested legal tiers.'
            ),
        },
        'identity_sources': [AR_RES_6_2026],
        'completeness': {
            'phase': 'index',
            'expert_reviewed': False,
            'missing': [
                'boundary (INV Resolución 6/2026 references an external map polygon)',
                'permitted varieties per IG (Argentine I.G.s set no exclusive grape list)',
                'sommelier layer',
                'soil units from an official soil map',
            ],
        },
        'location': {
            'boundary_file': None,
            'boundary_source_tier': 'approx',
            'approx': True,
            'resolution': 'approx',
            'centroid': XY,
            'bbox': [XY[0], XY[1], XY[0], XY[1]],
            'sources': [AR_RES_6_2026],
            'boundary_note': marker_note,
        },
        'gaps': {
            'items': [
                {
                    'what': 'Grape varieties',
                    'why': 'An Argentine geographical indication (I.G.) certifies where the grapes were grown; it sets no grape list of its own.',
                }
            ],
            'checks': [],
            'checked': ACC,
        },
        'history': {
            'text': (
                'Huaco (official synonym: Valle de Huaco) is a recognised Indicación Geográfica (I.G.) in '
                'Departamento Sanagasta, La Rioja, Argentina, protected under Ley 25.163 and registered by the '
                'Instituto Nacional de Vitivinicultura (INV) under Resolución 6/2026 (RESOL-2026-6-APN-INV#MEC, '
                'sanctioned 16 October 2026, published in the Boletín Oficial 22 October 2026).'
            ),
            'key_dates': [
                {'year': 1999, 'event': 'Ley 25.163 enacted establishing Argentina’s I.G. and D.O.C. system'},
                {'year': 2026, 'event': 'Recognised as Indicación Geográfica (I.G.) “Huaco” / “Valle de Huaco” by INV RESOL-2026-6-APN-INV#MEC (16 October 2026)'},
            ],
            'sources': SRCS_HUACO,
        },
    }
    (ROOT / f'data/regions/{RID}.json').write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')


def update_parent_and_web():
    # 1. Parent data/regions/ar-sanagasta.json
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
        'alt': [ALT_NAME],
        'c': 'AR',
        'lvl': 'I.G.',
        'eu': None,
        'st': 'registered',
        'parent': PARENT_ID,
        'kids': [],
        'xy': XY,
        'bbox': [XY[0], XY[1], XY[0], XY[1]],
        'bsrc': 'approx',
        'tile': None,
        'rk': RK,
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
        's': 'I.G. · Sanagasta, La Rioja, Argentina',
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
        'lvl': 'I.G.',
        'w': 'new',
    }
    fp.write_text(json.dumps(fj, ensure_ascii=False, separators=(',', ':')), 'utf8')

    # 5. data/web/countries.json — update Argentina register count note (119 -> 120 I.G., 2 D.O.C.)
    cp = ROOT / 'data/web/countries.json'
    cj = json.loads(cp.read_text('utf8'))
    for c in cj:
        if c.get('iso') == 'AR' and isinstance(c.get('register'), dict):
            c['register']['note'] = (
                '120 I.G. and 2 D.O.C. (Luján de Cuyo, San Rafael) under Ley 25.163 '
                '(INV September 2025 register plus INV RESOL-2026-6-APN-INV#MEC for Huaco / Valle de Huaco). '
                'Boundaries and per-IG varieties pending.'
            )
            regs = list(c['register'].get('registers', []))
            r6 = 'INV Resolución 6/2026 (RESOL-2026-6-APN-INV#MEC) — Huaco / Valle de Huaco I.G. - https://www.argentina.gob.ar/normativa/nacional/norma-431487/texto'
            if r6 not in regs:
                regs.append(r6)
            c['register']['registers'] = regs
    cp.write_text(json.dumps(cj, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    make_region()
    update_parent_and_web()
    print('ar-huaco (Huaco / Valle de Huaco I.G.) created and indexed')
