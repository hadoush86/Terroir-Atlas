"""Tier 13, France Creations — Chablis premier cru climats (2 of 2), group 161 (30 Dec 2026):
+15 newly created official premier cru climats (1,780 curated total; all 40/40 Chablis premier cru climats complete).

Creates the remaining 15 subordinate official Chablis premier cru climats absent from the repo:
  Les Fourneaux group (2): Côte des Prés-Girots, Morein.
  Montée de Tonnerre group (3): Chapelot, Côte de Bréchain, Pied d'Aloup.
  Montmains group (2): Butteaux, Forêts.
  Vaillons group (7): Beugnons, Chatains, Les Épinottes, Les Lys, Mélinots, Roncières, Sécher.
  Vau de Vey group (1): Vaux Ragons.

Boundaries: each uses a clearly labelled marker pin at AOC Chablis centre (approx=True, boundary_file=None,
boundary_source_tier='approx', bsrc='approx') — a marker, NOT the parcel boundary. Never draw an invented boundary.

Sources (official only, accessed 2026-12-28):
  - Cahier des charges AOC « Chablis », arrêté 10 Sept 2025, JORF 12 Sept 2025, BO Agri 18 Sept 2025
  - Arrêté du 10 septembre 2025 (JORFTEXT000052235330)
  - EU standard amendment PDO-FR-A0736-AM02 (6 Nov 2025, C/2026/744)

Run after t13_fr56_g160.py, before build_curated.py. Safe to run again: idempotent.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

ACC = "2026-12-28"
S = lambda u, t, p, tier="official": {"url": u, "title": t, "publisher": p, "accessed": ACC, "tier": tier}

CDC_CHB = S(
    "https://info.agriculture.gouv.fr/boagri/document_administratif-567c3bd8-0c51-425b-a397-05e3b4b23cf0/telechargement",
    "Cahier des charges de l’AOC « Chablis » (arrêté du 10 septembre 2025, JORF 12 septembre 2025, BO Agri 18 septembre 2025)",
    "Ministère de l’Agriculture (BO Agri) / INAO",
)
ARR_CHB_2025 = S(
    "https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000052235330",
    "Arrêté du 10 septembre 2025 homologuant le cahier des charges de l’AOC « Chablis » (JORF 12 septembre 2025)",
    "Légifrance / Ministère de l’Agriculture",
)
EURL_CHB_AM02 = S(
    "https://eur-lex.europa.eu/eli/C/2026/744/oj/eng",
    "EU standard amendment communication, ‘Chablis’ PDO-FR-A0736-AM02 (6 November 2025, C/2026/744)",
    "European Commission, EUR-Lex / eAmbrosia",
)

PARENT_ID = 'fr-chablis'
MARKER_XY = [3.85199, 47.8027]
MARKER_NOTE = (
    'Marker pin at AOC Chablis centre (a marker, not the parcel boundary). The official INAO parcel '
    'boundary of this premier cru climat is not available in this atlas.'
)

# (region_id, climat_name, name_local, role_note)
CLIMATS = [
    ('fr-chablis-premier-cru-cote-des-pres-girots', 'Côte des Prés-Girots', 'Chablis premier cru Côte des Prés-Girots',
     'Subordinate climat in the « Les Fourneaux » group (II.4): wines may be labelled « Côte des Prés-Girots » or with the principal name « Les Fourneaux ».'),
    ('fr-chablis-premier-cru-morein', 'Morein', 'Chablis premier cru Morein',
     'Subordinate climat in the « Les Fourneaux » group (II.4): wines may be labelled « Morein » or with the principal name « Les Fourneaux ».'),
    ('fr-chablis-premier-cru-chapelot', 'Chapelot', 'Chablis premier cru Chapelot',
     'Subordinate climat in the « Montée de Tonnerre » group (II.4): wines may be labelled « Chapelot » or with the principal name « Montée de Tonnerre ».'),
    ('fr-chablis-premier-cru-cote-de-brechain', 'Côte de Bréchain', 'Chablis premier cru Côte de Bréchain',
     'Subordinate climat in the « Montée de Tonnerre » group (II.4): wines may be labelled « Côte de Bréchain » or with the principal name « Montée de Tonnerre ».'),
    ('fr-chablis-premier-cru-pied-d-aloup', "Pied d'Aloup", "Chablis premier cru Pied d'Aloup",
     "Subordinate climat in the « Montée de Tonnerre » group (II.4): wines may be labelled « Pied d'Aloup » or with the principal name « Montée de Tonnerre »."),
    ('fr-chablis-premier-cru-butteaux', 'Butteaux', 'Chablis premier cru Butteaux',
     'Subordinate climat in the « Montmains » group (II.4): wines may be labelled « Butteaux » or with the principal name « Montmains ».'),
    ('fr-chablis-premier-cru-forets', 'Forêts', 'Chablis premier cru Forêts',
     'Subordinate climat in the « Montmains » group (II.4): wines may be labelled « Forêts » or with the principal name « Montmains ».'),
    ('fr-chablis-premier-cru-beugnons', 'Beugnons', 'Chablis premier cru Beugnons',
     'Subordinate climat in the « Vaillons » group (II.4): wines may be labelled « Beugnons » or with the principal name « Vaillons ».'),
    ('fr-chablis-premier-cru-chatains', 'Chatains', 'Chablis premier cru Chatains',
     'Subordinate climat in the « Vaillons » group (II.4): wines may be labelled « Chatains » or with the principal name « Vaillons ».'),
    ('fr-chablis-premier-cru-les-epinottes', 'Les Épinottes', 'Chablis premier cru Les Épinottes',
     'Subordinate climat in the « Vaillons » group (II.4): wines may be labelled « Les Épinottes » (also written « les Épinottes » in cahier II) or with the principal name « Vaillons ».'),
    ('fr-chablis-premier-cru-les-lys', 'Les Lys', 'Chablis premier cru Les Lys',
     'Subordinate climat in the « Vaillons » group (II.4): wines may be labelled « Les Lys » or with the principal name « Vaillons ».'),
    ('fr-chablis-premier-cru-melinots', 'Mélinots', 'Chablis premier cru Mélinots',
     'Subordinate climat in the « Vaillons » group (II.4): wines may be labelled « Mélinots » or with the principal name « Vaillons ».'),
    ('fr-chablis-premier-cru-roncieres', 'Roncières', 'Chablis premier cru Roncières',
     'Subordinate climat in the « Vaillons » group (II.4): wines may be labelled « Roncières » or with the principal name « Vaillons ».'),
    ('fr-chablis-premier-cru-secher', 'Sécher', 'Chablis premier cru Sécher',
     'Subordinate climat in the « Vaillons » group (II.4): wines may be labelled « Sécher » or with the principal name « Vaillons ».'),
    ('fr-chablis-premier-cru-vaux-ragons', 'Vaux Ragons', 'Chablis premier cru Vaux Ragons',
     'Subordinate climat in the « Vau de Vey » group (II.4): wines may be labelled « Vaux Ragons » or with the principal name « Vau de Vey ».'),
]


def make_region(rid, climat, local_name, role_note):
    srcs = [CDC_CHB, ARR_CHB_2025, EURL_CHB_AM02]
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
            'register_id': f'INAO Chablis premier cru {climat}',
            'status': 'national_only',
            'year_created': {
                'value': 1938,
                'note': (
                    'AOC Chablis initially recognised by decree of 13 January 1938; premier cru parcel area approved '
                    '31 January 1978 (cahier IV.2). Current cahier homologated by arrêté of 10 September 2025 '
                    '(JORF 12 September 2025; EU amendment PDO-FR-A0736-AM02, 6 November 2025).'
                ),
            },
            'governing_body': 'INAO',
            'status_note': 'Official premier cru climat within AOC Chablis (cahier II)',
            'national_tier': 'Premier cru climat',
            'tier_note': "Named as such in INAO's official name for it; legally a dénomination géographique complémentaire (DGC) of its AOC.",
        },
        'identity_sources': [CDC_CHB, ARR_CHB_2025],
        'location': {
            'boundary_file': None,
            'boundary_source_tier': 'approx',
            'approx': True,
            'resolution': 'approx',
            'centroid': MARKER_XY,
            'bbox': [MARKER_XY[0], MARKER_XY[1], MARKER_XY[0], MARKER_XY[1]],
            'sources': [CDC_CHB],
            'boundary_note': MARKER_NOTE,
        },
        'completeness': {
            'phase': 'index',
            'expert_reviewed': False,
            'missing': ['boundary', 'sommelier layer', 'soil units from an official soil map'],
        },
        'grapes': {
            'permitted': ['chardonnay-blanc'],
            'unresolved': [],
            'note': (
                'Still dry white only (cahier III, V & IX.1a): Chardonnay B exclusively (100%, no accessory varieties). '
                'Finished wine ≤3 g/l fermentable sugar (or ≤4 g/l if total acidity ≥55.10 meq/l).'
            ),
            'sources': [CDC_CHB, ARR_CHB_2025],
        },
        'history': {
            'text': (
                f'{climat} is one of 40 official premier cru climats in 17 principal-name groups under AOC Chablis '
                f'(cahier II; all 40 official climats have individual pages in this atlas). {role_note} AOC Chablis '
                'was recognised by decree of 13 January 1938 (premier cru parcel area approved 31 January 1978), and '
                'the current cahier was homologated by arrêté of 10 September 2025 (JORF 12 September 2025; EU AM02 '
                '6 November 2025). Still dry white only, 100% Chardonnay.'
            ),
            'key_dates': [
                {'year': 1938, 'event': 'AOC Chablis initially recognised (decree of 13 January 1938)'},
                {'year': 1978, 'event': 'Chablis and premier cru parcel areas approved (31 January 1978)'},
                {'year': 2025, 'event': 'Current cahier homologated (arrêté of 10 September 2025; EU AM02 6 November 2025)'},
            ],
            'sources': srcs,
        },
    }
    (ROOT / f'data/regions/{rid}.json').write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')


def update_parent_and_web():
    new_ids = [r[0] for r in CLIMATS]

    # 1. Parent data/regions/fr-chablis.json
    pp = ROOT / f'data/regions/{PARENT_ID}.json'
    pd = json.loads(pp.read_text('utf8'))
    pd['children'] = sorted(set(pd.get('children', [])) | set(new_ids))
    pp.write_text(json.dumps(pd, ensure_ascii=False, indent=1), 'utf8')

    # 2. data/web/regions.json
    rp = ROOT / 'data/web/regions.json'
    rj = json.loads(rp.read_text('utf8'))
    by_r = {e['id']: e for e in rj}
    for rid, climat, local_name, _rn in CLIMATS:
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
            'xy': MARKER_XY,
            'bbox': [MARKER_XY[0], MARKER_XY[1], MARKER_XY[0], MARKER_XY[1]],
            'bsrc': 'approx',
            'tile': None,
            'bs': [],
            'rk': 2300,
            'th': None,
        }
        if rid in by_r:
            idx = rj.index(by_r[rid])
            rj[idx] = entry
        else:
            rj.append(entry)
            by_r[rid] = entry
    pe = by_r[PARENT_ID]
    pe['kids'] = sorted(set(pe.get('kids', [])) | set(new_ids))
    rj.sort(key=lambda e: e['id'])
    rp.write_text(json.dumps(rj, ensure_ascii=False, separators=(',', ':')), 'utf8')

    # 3. data/web/search.json
    sp = ROOT / 'data/web/search.json'
    sj = json.loads(sp.read_text('utf8'))
    by_s = {(e['k'], e['id']): e for e in sj}
    for rid, climat, local_name, _rn in CLIMATS:
        aliases = list(dict.fromkeys(b11.norm(n) for n in (local_name, climat)))
        entry = {
            'k': 'region',
            'id': rid,
            't': local_name,
            's': 'Dénomination géographique complémentaire (DGC) · France',
            'n': aliases,
        }
        if ('region', rid) in by_s:
            idx = sj.index(by_s['region', rid])
            sj[idx] = entry
        else:
            sj.append(entry)
            by_s['region', rid] = entry
    sp.write_text(json.dumps(sj, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for row in CLIMATS:
        make_region(*row)
    update_parent_and_web()
    print(len(CLIMATS), 'regions created')
