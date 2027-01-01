"""Tier 13, France Creations — Chablis premier cru climats (1 of 2), group 160 (30 Dec 2026):
+15 newly created official premier cru climats (1,765 curated total).

All 63 mapped France DGC packs are closed. Per owner direction (30 Dec 2026), creating the 30 official
Chablis premier cru climats absent from the repo in two quality-first groups of 15 (10 mapped ones were
curated in t13_fr30_g134.py).

This script creates Group 160 (the 9 missing principal/sole climats + 6 subordinate climats):
  Principal/sole (9): Beauroy, Berdiot, Côte de Léchet, Côte de Vaubarousse, Montée de Tonnerre,
    Montmains, Vaillons, Vau de Vey, Vau Ligneau.
  Subordinate (6): Côte de Savant, Troesmes, Côte de Fontenay, L'Homme Mort, Vaulorent, Côte de Cuisy.
(Remaining 15 subordinate climats follow in Group 161.)

Boundaries: no per-climat INAO parcel GeoJSON is currently imported in the repo for these 15 climats, so
each uses a clearly labelled marker pin at AOC Chablis centre (approx=True, boundary_file=None,
boundary_source_tier='approx', bsrc='approx') — marker, NOT the parcel boundary. Never draw an invented boundary.

Sources (official only, accessed 2026-12-28):
  - Cahier des charges AOC « Chablis », arrêté 10 Sept 2025, JORF 12 Sept 2025, BO Agri 18 Sept 2025
  - Arrêté du 10 septembre 2025 (JORFTEXT000052235330)
  - EU standard amendment PDO-FR-A0736-AM02 (6 Nov 2025, C/2026/744)

Run after t14_fr_entre_deux_mers.py, before build_curated.py. Safe to run again: idempotent.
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
    ('fr-chablis-premier-cru-beauroy', 'Beauroy', 'Chablis premier cru Beauroy',
     'Principal climat of its cahier II group: the name « Beauroy » may also be given to wines from Côte de Savant and Troesmes (II.4).'),
    ('fr-chablis-premier-cru-berdiot', 'Berdiot', 'Chablis premier cru Berdiot',
     'Sole climat of its cahier II group.'),
    ('fr-chablis-premier-cru-cote-de-lechet', 'Côte de Léchet', 'Chablis premier cru Côte de Léchet',
     'Sole climat of its cahier II group.'),
    ('fr-chablis-premier-cru-cote-de-vaubarousse', 'Côte de Vaubarousse', 'Chablis premier cru Côte de Vaubarousse',
     'Sole climat of its cahier II group.'),
    ('fr-chablis-premier-cru-montee-de-tonnerre', 'Montée de Tonnerre', 'Chablis premier cru Montée de Tonnerre',
     "Principal climat of its cahier II group: the name « Montée de Tonnerre » may also be given to wines from Chapelot, Côte de Bréchain and Pied d'Aloup (II.4)."),
    ('fr-chablis-premier-cru-montmains', 'Montmains', 'Chablis premier cru Montmains',
     'Principal climat of its cahier II group: the name « Montmains » may also be given to wines from Butteaux and Forêts (II.4).'),
    ('fr-chablis-premier-cru-vaillons', 'Vaillons', 'Chablis premier cru Vaillons',
     'Principal climat of its cahier II group: the name « Vaillons » may also be given to wines from Beugnons, Chatains, les Épinottes, Les Lys, Mélinots, Roncières and Sécher (II.4).'),
    ('fr-chablis-premier-cru-vau-de-vey', 'Vau de Vey', 'Chablis premier cru Vau de Vey',
     'Principal climat of its cahier II group: the name « Vau de Vey » may also be given to wines from Vaux Ragons (II.4).'),
    ('fr-chablis-premier-cru-vau-ligneau', 'Vau Ligneau', 'Chablis premier cru Vau Ligneau',
     'Sole climat of its cahier II group.'),
    ('fr-chablis-premier-cru-cote-de-savant', 'Côte de Savant', 'Chablis premier cru Côte de Savant',
     'Subordinate climat in the « Beauroy » group (II.4): wines may be labelled « Côte de Savant » or with the principal name « Beauroy ».'),
    ('fr-chablis-premier-cru-troesmes', 'Troesmes', 'Chablis premier cru Troesmes',
     'Subordinate climat in the « Beauroy » group (II.4): wines may be labelled « Troesmes » or with the principal name « Beauroy ».'),
    ('fr-chablis-premier-cru-cote-de-fontenay', 'Côte de Fontenay', 'Chablis premier cru Côte de Fontenay',
     'Subordinate climat in the « Fourchaume » group (II.4): wines may be labelled « Côte de Fontenay » or with the principal name « Fourchaume ».'),
    ('fr-chablis-premier-cru-l-homme-mort', "L'Homme Mort", "Chablis premier cru L'Homme Mort",
     "Subordinate climat in the « Fourchaume » group (II.4): wines may be labelled « L'Homme Mort » or with the principal name « Fourchaume »."),
    ('fr-chablis-premier-cru-vaulorent', 'Vaulorent', 'Chablis premier cru Vaulorent',
     'Subordinate climat in the « Fourchaume » group (II.4): wines may be labelled « Vaulorent » or with the principal name « Fourchaume ».'),
    ('fr-chablis-premier-cru-cote-de-cuisy', 'Côte de Cuisy', 'Chablis premier cru Côte de Cuisy',
     'Subordinate climat in the « Les Beauregards » group (II.4): wines may be labelled « Côte de Cuisy » or with the principal name « Les Beauregards ».'),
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
                f'(cahier II; all 40 official climats have individual pages in this atlas). {role_note} AOC Chablis was '
                'recognised by decree of 13 January 1938 (premier cru parcel area approved 31 January 1978), and the '
                'current cahier was homologated by arrêté of 10 September 2025 (JORF 12 September 2025; EU AM02 '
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
