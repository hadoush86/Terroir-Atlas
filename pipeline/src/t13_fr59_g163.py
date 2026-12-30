"""Tier 13, France Creations — Named Singles #2–#4: Pézenas, Sommières (Languedoc DGCs) & Montpeyroux (standalone AOC),
group 163 (30 Dec 2026): +3 newly created official entries (1,784 curated total; all 9/9 Languedoc 2026 DGCs complete).

Creates:
  1. fr-languedoc-pezenas (Languedoc Pézenas) — official DGC of AOC Languedoc (red only, 15 communes in Hérault,
     recognised 2006; parent fr-languedoc). Marker pin at Pézenas (Hérault) [3.425, 43.460].
  2. fr-languedoc-sommieres (Languedoc Sommières) — official DGC of AOC Languedoc (red only, 18 communes in Gard,
     recognised 2010; parent fr-languedoc). Marker pin at Sommières (Gard) [4.089, 43.783].
  3. fr-montpeyroux (Montpeyroux) — standalone AOC promoted from Languedoc DGC by arrêté of 11 August 2026
     (JORF 15 August 2026, BO Agri 20 August 2026, AGRT2607509A; red only, 4 communes in Hérault: Arboras, Lagamas,
     Montpeyroux, Saint-Jean-de-Fos; parent None). Marker pin at Montpeyroux (Hérault) [3.506, 43.695].

Boundaries: clearly labelled marker pins (approx=True, boundary_file=None, boundary_source_tier='approx',
bsrc='approx') — markers, NOT parcel boundaries.

Sources (official only, accessed 2026-12-28 / 2026-12-30):
  - Cahier des charges AOC « Languedoc » (arrêté du 11 août 2026, JORF 15 août 2026, BO Agri 20 août 2026, AGRT2607507A)
  - Cahier des charges AOC « Languedoc » (arrêté du 14 mai 2024, JORF 23 mai 2024, BO MASA 30 mai 2024, AGRT2405848A)
  - Cahier des charges AOC « Montpeyroux » (arrêté du 11 août 2026, JORF 15 août 2026, BO Agri 20 août 2026, AGRT2607509A)

Run after t13_fr58_g162.py, before build_curated.py. Safe to run again: idempotent.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT
from t13_fr35_g139 import BO_LNG_2026, CDC_LNG

CDC_LNG_2024 = {
    'url': 'https://info.agriculture.gouv.fr/boagri/document_administratif-0b8f0e08-a73c-40ac-9b15-30d4cd5191b3/telechargement',
    'title': 'Cahier des charges de l’AOC « Languedoc » (arrêté du 14 mai 2024, JORF 23 mai 2024, BO MASA 30 mai 2024, AGRT2405848A)',
    'publisher': 'Ministère de l’Agriculture (BO Agri) / INAO',
    'accessed': '2026-12-30',
    'tier': 'official',
}

CDC_MTP = {
    'url': 'https://info.agriculture.gouv.fr/boagri/document_administratif-2128d40f-f2c2-436a-8d1c-cd993626aa30/telechargement',
    'title': 'Cahier des charges de l’AOC « Montpeyroux » (arrêté du 11 août 2026, JORF 15 août 2026, BO Agri 20 août 2026, AGRT2607509A)',
    'publisher': 'Ministère de l’Agriculture (BO Agri) / INAO',
    'accessed': '2026-12-30',
    'tier': 'official',
}

PARENT_LNG = 'fr-languedoc'

NEW_ENTRIES = [
    {
        'id': 'fr-languedoc-pezenas',
        'local': 'Languedoc Pézenas',
        'parent': PARENT_LNG,
        'level': 'Dénomination géographique complémentaire (DGC)',
        'register_id': 'INAO denom Languedoc Pézenas',
        'status_note': 'Complementary geographical name within the AOC Languedoc',
        'year_created': {
            'value': 2006,
            'note': (
                'Pézenas recognised as a Languedoc DGC in 2006 (parent AOC initially recognised 24 December 1985 as '
                'Coteaux du Languedoc, renamed AOC Languedoc by decree of 30 April 2007). Current cahier homologated '
                'by arrêté of 11 August 2026 (JORF 15 August 2026, BO Agri 20 August 2026, AGRT2607507A).'
            ),
        },
        'xy': [3.425, 43.460],
        'marker_note': (
            'Marker pin at Pézenas commune (Hérault) (a marker, not the parcel boundary). The official INAO parcel '
            'boundary of this complementary geographical name is not available in this atlas.'
        ),
        'permitted': ['garnacha-tinta', 'monastrell', 'syrah', 'carignan-noir', 'cinsaut'],
        'grapes_note': (
            'Still red only (cahier III & V): Grenache N, Mourvèdre N and Syrah N principal; '
            'Carignan N and Cinsaut N accessory. Planting rules (V.2): principal varieties ≥70%; '
            'each principal variety ≤75%; Mourvèdre + Syrah ≥20%; Grenache ≥20% if Carignan is planted.'
        ),
        'history_text': (
            'Languedoc Pézenas is one of 9 named geographical designations (dénomination géographique '
            'complémentaire, not a premier cru) within AOC Languedoc, recognised in 2006 and covering 15 communes in '
            'the Hérault department (Adissan, Aspiran, Caux, Fontès, Fouzilhon, Gabian, Lieuran-Cabrières, '
            'Montesquieu, Neffiès, Nizas, Paulhan, Péret, Pézenas, Roujan and Vailhan). Still red only (cahier III).'
        ),
        'key_dates': [
            {'year': 1985, 'event': 'Parent AOC Coteaux du Languedoc recognised (decree of 24 December 1985)'},
            {'year': 2006, 'event': 'Pézenas recognised as a complementary geographical designation'},
            {'year': 2007, 'event': 'Parent AOC renamed Languedoc (decree of 30 April 2007)'},
            {'year': 2026, 'event': 'Current AOC Languedoc cahier des charges homologated (arrêté of 11 August 2026, BO Agri 20 August 2026)'},
        ],
        'sources': [CDC_LNG, CDC_LNG_2024, BO_LNG_2026],
        'aliases': ['Languedoc Pézenas', 'Pézenas'],
        'search_sub': 'Dénomination géographique complémentaire (DGC) · France',
        'rk': 2266,
    },
    {
        'id': 'fr-languedoc-sommieres',
        'local': 'Languedoc Sommières',
        'parent': PARENT_LNG,
        'level': 'Dénomination géographique complémentaire (DGC)',
        'register_id': 'INAO denom Languedoc Sommières',
        'status_note': 'Complementary geographical name within the AOC Languedoc',
        'year_created': {
            'value': 2010,
            'note': (
                'Sommières recognised as a Languedoc DGC in 2010 (parent AOC initially recognised 24 December 1985 as '
                'Coteaux du Languedoc, renamed AOC Languedoc by decree of 30 April 2007). Current cahier homologated '
                'by arrêté of 11 August 2026 (JORF 15 August 2026, BO Agri 20 August 2026, AGRT2607507A).'
            ),
        },
        'xy': [4.089, 43.783],
        'marker_note': (
            'Marker pin at Sommières commune (Gard) (a marker, not the parcel boundary). The official INAO parcel '
            'boundary of this complementary geographical name is not available in this atlas.'
        ),
        'permitted': ['garnacha-tinta', 'monastrell', 'syrah', 'carignan-noir', 'cinsaut'],
        'grapes_note': (
            'Still red only (cahier III & V): Grenache N, Mourvèdre N and Syrah N principal; Carignan N and Cinsaut N '
            'accessory. Planting rules (V.2): ≥2 principal varieties; Grenache + Syrah ≥50%; Syrah ≥20%; Grenache and '
            'Syrah each ≤75%; Grenache + Mourvèdre + Syrah ≥70%; Grenache ≥20% if Carignan is planted.'
        ),
        'history_text': (
            'Languedoc Sommières is one of 9 named geographical designations (dénomination géographique '
            'complémentaire, not a premier cru) within AOC Languedoc, recognised in 2010 and covering 18 communes in '
            'the Gard department (Aspères, Brouzet-lès-Quissac, Calvisson, Carnas, Crespian, Fontanès, Gailhan, Junas, '
            'Langlade, Lecques, Montmirat, Nîmes, Saint-Clément, Salinelles, Sardan, Sommières, Souvignargues and '
            'Vic-le-Fesq). Still red only (cahier III).'
        ),
        'key_dates': [
            {'year': 1985, 'event': 'Parent AOC Coteaux du Languedoc recognised (decree of 24 December 1985)'},
            {'year': 2007, 'event': 'Parent AOC renamed Languedoc (decree of 30 April 2007)'},
            {'year': 2010, 'event': 'Sommières recognised as a complementary geographical designation'},
            {'year': 2026, 'event': 'Current AOC Languedoc cahier des charges homologated (arrêté of 11 August 2026, BO Agri 20 August 2026)'},
        ],
        'sources': [CDC_LNG, CDC_LNG_2024, BO_LNG_2026],
        'aliases': ['Languedoc Sommières', 'Sommières'],
        'search_sub': 'Dénomination géographique complémentaire (DGC) · France',
        'rk': 2267,
    },
    {
        'id': 'fr-montpeyroux',
        'local': 'Montpeyroux',
        'parent': None,
        'level': 'AOC/AOP',
        'register_id': 'INAO AOC Montpeyroux (AGRT2607509A)',
        'status_note': 'Standalone French AOC recognised on 11 August 2026 (formerly a Languedoc DGC)',
        'year_created': {
            'value': 2026,
            'note': (
                'Standalone AOC Montpeyroux cahier des charges homologated by arrêté of 11 August 2026 (JORF 15 August '
                '2026, BO Agri 20 August 2026, AGRT2607509A); formerly a complementary geographical designation within '
                'AOC Languedoc. Parcel delimitation approved by INAO national committee on 12 June 2025.'
            ),
        },
        'xy': [3.506, 43.695],
        'marker_note': (
            'Marker pin at Montpeyroux commune (Hérault) (a marker, not the parcel boundary). The official INAO parcel '
            'boundary approved on 12 June 2025 is not available in this atlas.'
        ),
        'permitted': ['garnacha-tinta', 'monastrell', 'syrah', 'carignan-noir', 'cinsaut', 'counoise', 'graciano'],
        'grapes_note': (
            'Still red only (2026 cahier III & V): Grenache N, Mourvèdre N, Syrah N and Carignan N principal (≥75% of '
            'planting; each ≤70%; Mourvèdre + Syrah ≥20%); Cinsaut N, Counoise N and Morrastel N accessory (Counoise + '
            'Morrastel ≤10%); ≥3 varieties in planting. Blend (IX.1a): ≥3 varieties including ≥2 principal; principal '
            '≥70%; no single variety >70%.'
        ),
        'history_text': (
            'Montpeyroux is a standalone still red AOC in the Hérault department (formerly a Languedoc DGC), whose '
            'cahier des charges was homologated by arrêté of 11 August 2026 (JORF 15 August 2026, BO Agri 20 August '
            '2026, AGRT2607509A). Its geographical area covers four communes at the southern foothills of the Larzac '
            'plateau below Mont Baudille (848 m): Arboras, Lagamas, Montpeyroux and Saint-Jean-de-Fos.'
        ),
        'key_dates': [
            {'year': 1985, 'event': 'Former parent AOC Coteaux du Languedoc recognised (decree of 24 December 1985)'},
            {'year': 2025, 'event': 'INAO national committee approved Montpeyroux parcel delimitation (12 June 2025)'},
            {'year': 2026, 'event': 'Standalone AOC Montpeyroux cahier des charges homologated (arrêté of 11 August 2026, JORF 15 August 2026)'},
        ],
        'sources': [CDC_MTP, BO_LNG_2026],
        'aliases': ['Montpeyroux', 'Languedoc Montpeyroux'],
        'search_sub': 'AOC/AOP · France',
        'rk': 2268,
    },
]


def make_regions():
    for e in NEW_ENTRIES:
        rid = e['id']
        xy = e['xy']
        d = {
            'id': rid,
            'name': {'local': e['local']},
            'country': 'FR',
            'parent': e['parent'],
            'children': [],
            'classification': {
                'scheme': 'French AOC (INAO)',
                'level': e['level'],
                'eu_type': None,
                'register_id': e['register_id'],
                'status': 'national_only',
                'year_created': e['year_created'],
                'governing_body': 'INAO',
                'status_note': e['status_note'],
            },
            'identity_sources': [e['sources'][0]],
            'location': {
                'boundary_file': None,
                'boundary_source_tier': 'approx',
                'approx': True,
                'resolution': 'approx',
                'centroid': xy,
                'bbox': [xy[0], xy[1], xy[0], xy[1]],
                'sources': [e['sources'][0]],
                'boundary_note': e['marker_note'],
            },
            'completeness': {
                'phase': 'index',
                'expert_reviewed': False,
                'missing': ['boundary', 'sommelier layer', 'soil units from an official soil map'],
            },
            'grapes': {
                'permitted': e['permitted'],
                'unresolved': [],
                'note': e['grapes_note'],
                'sources': [e['sources'][0]],
            },
            'styles': {
                'colours': ['red'],
                'colours_source': e['sources'][0],
            },
            'history': {
                'text': e['history_text'],
                'key_dates': e['key_dates'],
                'sources': e['sources'],
            },
        }
        (ROOT / f'data/regions/{rid}.json').write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')


def update_parent_and_web():
    new_lng_kids = [e['id'] for e in NEW_ENTRIES if e['parent'] == PARENT_LNG]

    # 1. Parent data/regions/fr-languedoc.json
    pp = ROOT / f'data/regions/{PARENT_LNG}.json'
    pd = json.loads(pp.read_text('utf8'))
    pd['children'] = sorted(set(pd.get('children', [])) | set(new_lng_kids))
    pp.write_text(json.dumps(pd, ensure_ascii=False, indent=1), 'utf8')

    # 2. data/web/regions.json
    rp = ROOT / 'data/web/regions.json'
    rj = json.loads(rp.read_text('utf8'))
    by_r = {x['id']: x for x in rj}
    for e in NEW_ENTRIES:
        rid = e['id']
        xy = e['xy']
        entry = {
            'id': rid,
            'local': e['local'],
            'en': None,
            'tr': None,
            'alt': None,
            'c': 'FR',
            'lvl': e['level'],
            'eu': None,
            'st': 'national_only',
            'parent': e['parent'],
            'kids': [],
            'xy': xy,
            'bbox': [xy[0], xy[1], xy[0], xy[1]],
            'bsrc': 'approx',
            'tile': None,
            'bs': ['languedoc-roussillon'],
            'rk': e['rk'],
            'th': None,
        }
        if rid in by_r:
            rj[rj.index(by_r[rid])] = entry
        else:
            rj.append(entry)
            by_r[rid] = entry
    pe = by_r[PARENT_LNG]
    pe['kids'] = sorted(set(pe.get('kids', [])) | set(new_lng_kids))
    rj.sort(key=lambda x: x['id'])
    rp.write_text(json.dumps(rj, ensure_ascii=False, separators=(',', ':')), 'utf8')

    # 3. data/web/search.json
    sp = ROOT / 'data/web/search.json'
    sj = json.loads(sp.read_text('utf8'))
    by_s = {(x['k'], x['id']): x for x in sj}
    for e in NEW_ENTRIES:
        rid = e['id']
        aliases = list(dict.fromkeys(b11.norm(n) for n in e['aliases']))
        se = {
            'k': 'region',
            'id': rid,
            't': e['local'],
            's': e['search_sub'],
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
    for e in NEW_ENTRIES:
        fj[e['id']] = {
            'lvl': e['level'],
            'w': 'old',
            'g': e['permitted'],
            'sk': ['black'],
        }
    fp.write_text(json.dumps(fj, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    make_regions()
    update_parent_and_web()
    print('3 regions created:', [e['id'] for e in NEW_ENTRIES])
