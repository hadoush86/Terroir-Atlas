"""Tier 13, France Creations — Named Singles #8, #9 & #10: Fréjus, Pierrefeu & Notre-Dame des Anges (Côtes de Provence),
group 166 (30 Dec 2026): +3 newly created official geographic denominations (1,790 curated total;
all 5/5 Côtes de Provence DGCs complete).

Creates the remaining 3 missing official Côtes de Provence DGCs (Var):
  - fr-cotes-de-provence-frejus: Côtes de Provence Fréjus [6.7848, 43.4553] (Fréjus commune)
  - fr-cotes-de-provence-pierrefeu: Côtes de Provence Pierrefeu [6.1798, 43.2351] (Pierrefeu-du-Var commune)
  - fr-cotes-de-provence-notre-dame-des-anges: Côtes de Provence Notre-Dame des Anges [6.3621, 43.3117] (Les Mayons commune)
  - Parent: fr-cotes-de-provence (now 5/5 official DGCs complete)
  - Colours: still red and rosé only for all 3 (arrêté du 28 juillet 2025, cahier III.2)
  - Boundaries: clearly labelled marker pins in each DGC (approx=True, boundary_file=None,
    boundary_source_tier='approx', bsrc='approx') — markers, NOT parcel boundaries.

Sources (official only, accessed 2026-12-28 / 2026-12-30):
  - Cahier des charges de l’AOP « Côtes de Provence » (arrêté du 28 juillet 2025, AGRT2515047A,
    JORF 30 juillet 2025, BO Agri 7 août 2025), Ministère de l’Agriculture (BO Agri) / INAO
  - Journal officiel n° 0175 du 30 juillet 2025 (texte 52), Légifrance / Journal officiel

Run after t13_fr61_g165.py, before build_curated.py. Safe to run again: idempotent.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT
from t13_fr52_g156 import CDC_CDP, JO_CDP_2025

PARENT_ID = 'fr-cotes-de-provence'
SRCS = [CDC_CDP, JO_CDP_2025]

# (rid, dgc_name, local_name, marker_commune, xy, rk, yr, yr_note, permitted_ids, sk,
#  grape_short, grapes_txt, style_txt, levels_txt, communes_txt, taste_txt, elevage_note, extra_aliases)
NEW_DGCS = [
    (
        'fr-cotes-de-provence-frejus',
        'Fréjus',
        'Côtes de Provence Fréjus',
        'Fréjus',
        [6.7848, 43.4553],
        3681,
        2005,
        (
            'Geographic area approved 8–9 June 2005 (parcel identification criteria fixed 3–4 November 2004); '
            'current cahier arrêté 28 July 2025 (AGRT2515047A, JORF 30 July 2025, BO Agri 7 August 2025). '
            'Parent AOC Côtes de Provence recognised by decree of 24 October 1977 (PDO-FR-A0392).'
        ),
        ['garnacha-tinta', 'monastrell', 'syrah', 'tibouren', 'cinsaut'],
        ['black'],
        'Grenache, Syrah, Tibouren',
        (
            'Still red and rosé only (cahier III.2 & V; no white varieties): red uses Grenache N, Mourvèdre N and '
            'Syrah N (each ≤60% of vineyard; blend ≥50% Syrah N); rosé principals Grenache N, Mourvèdre N, Syrah N '
            'and Tibouren N, accessory Cinsaut N (vineyard principals ≥80%, ≥2 principals, none >60%, Tibouren N ≥20%; '
            'blend ≥70% principals with Grenache N + Tibouren N ≥50%, IX.1a).'
        ),
        (
            'Still red and rosé only (cahier III.2 & IX): finished fermentable sugar ≤3 g/l for both rosé and red; '
            'red malic acid ≤0.4 g/l at bottling, no carbonic maceration of whole bunches. Charcoal banned for DGC '
            'rosés. Labels may add « Vin de Provence » (XII.2b).'
        ),
        (
            'Côtes de Provence DGC (parent AOC decree 24 October 1977, PDO-FR-A0392; Fréjus area approved '
            '8–9 June 2005, parcel identification criteria 3–4 November 2004; cahier arrêté 28 July 2025, AGRT2515047A, '
            'JORF 30 July 2025, BO Agri 7 August 2025): yield 50 hl/ha (ceiling 55, and ≥5 hl/ha below appellation '
            'yield); max load 8,500 kg/ha (6,500 kg/ha irrigated DGC); young-vine entry 3rd year; irrigation may be '
            'authorised (VI.3). Ripeness: rosé 187 g/l (11.5% natural); red 207 g/l (12.0% natural). Red élevage at '
            'least until 15 October after harvest, including at least 6 months in oak barrels, release from 1 November '
            '(minimum before sale); rosé release per D.645-17 (no cahier date).'
        ),
        (
            '8 communes in Var (cahier IV.1c): 6 in full (Fréjus, La Motte, Le Muy, Puget-sur-Argens, '
            'Roquebrune-sur-Argens, Saint-Raphaël) and 2 in part (Callas, Trans-en-Provence).'
        ),
        (
            'North-east end of the Permian Depression opening to the Mediterranean on altered Permian rock and stony '
            'colluvium (rhyolite pebbles, limestone colluvium) ventilated by the local Montagnère wind (cahier X): '
            'rosés are pale salmon-pink with mineral, yellow-fleshed and exotic fruit, honey, quince paste, candied '
            'melon, almond paste and spice notes, balanced and very round with a rich feel; reds are light-to-medium '
            'garnet with garrigue, mineral and spice aromas and fine, silky tannins.'
        ),
        'red élevage until 15 October after harvest, including at least 6 months in oak barrels, is a minimum before sale',
        ['Côtes de Provence Frejus', 'Cotes de Provence Frejus', 'Frejus'],
    ),
    (
        'fr-cotes-de-provence-pierrefeu',
        'Pierrefeu',
        'Côtes de Provence Pierrefeu',
        'Pierrefeu-du-Var',
        [6.1798, 43.2351],
        3682,
        2012,
        (
            'Geographic area approved 29 June 2012 (parcel identification criteria fixed 3 November 2011); '
            'current cahier arrêté 28 July 2025 (AGRT2515047A, JORF 30 July 2025, BO Agri 7 August 2025). '
            'Parent AOC Côtes de Provence recognised by decree of 24 October 1977 (PDO-FR-A0392).'
        ),
        [
            'garnacha-tinta', 'monastrell', 'syrah', 'cinsaut',
            'cabernet-sauvignon', 'carignan-noir', 'tibouren',
            'clairette-blanche', 'semillon', 'trebbiano-toscano', 'vermentino',
        ],
        ['black', 'white'],
        'Grenache, Syrah, Cinsaut',
        (
            'Still red and rosé only (cahier III.2 & V; no white): red principals Grenache N, Mourvèdre N and Syrah N, '
            'accessories Cabernet Sauvignon N and Carignan N (vineyard principals ≥80%, ≥2 principals, none >80%; '
            'blend max 70% of each principal present, IX.1a); rosé principals Cinsaut N, Grenache N and Syrah N, '
            'accessories Mourvèdre N, Tibouren N, Clairette B, Sémillon B, Ugni Blanc B and Vermentino B (vineyard '
            'principals ≥80%, ≥2 principals, none >80%; Clairette + Ugni Blanc + Sémillon ≤10%, ≤20% with Vermentino).'
        ),
        (
            'Still red and rosé only (cahier III.2 & IX): rosé finished fermentable sugar ≤3 g/l (≤4 g/l if natural '
            'alcohol >13%); red ≤3 g/l (≤4 g/l if natural alcohol >14%), malic acid ≤0.4 g/l at bottling, no carbonic '
            'maceration of whole bunches. Charcoal banned for DGC rosés. Labels may add « Vin de Provence » (XII.2b).'
        ),
        (
            'Côtes de Provence DGC (parent AOC decree 24 October 1977, PDO-FR-A0392; Pierrefeu area approved '
            '29 June 2012, parcel identification criteria 3 November 2011; cahier arrêté 28 July 2025, AGRT2515047A, '
            'JORF 30 July 2025, BO Agri 7 August 2025): yield 45 hl/ha for red and 50 hl/ha for rosé (ceiling 55, '
            'and ≥5 hl/ha below appellation yield); max load 8,500 kg/ha (6,500 kg/ha irrigated DGC); young-vine '
            'entry 5th year for red, 3rd year for rosé; irrigation may be authorised (VI.3). Ripeness: rosé 187 g/l '
            '(11.5% natural); red 207 g/l (12.0% natural). Red élevage at least until 15 October after harvest, '
            'release from 1 November (minimum before sale); rosé release per D.645-17 (no cahier date).'
        ),
        (
            '12 communes in Var (cahier IV.1e): 9 in full (Carqueiranne, Cuers, La Farlède, La Garde, '
            'Pierrefeu-du-Var, Le Pradet, Puget-Ville, Solliès-Pont, La Valette-du-Var) and 3 in part '
            '(Carnoules, Collobrières, La Crau).'
        ),
        (
            'South-west end of the Permian Depression and western Maures schist border on stony, well-drained slope '
            'soils open to the Mediterranean (cahier X): rosés are pale and fruity with firm structure supporting '
            'alcohol (up to 13–13.5%); reds are deep dark red with intense fruity aromas of blackberry, cherry and/or '
            'prune, sometimes spicy, full-bodied, structured and rich in alcohol (easily reaching 13.5%).'
        ),
        'red élevage until 15 October after harvest is a minimum before sale',
        ['Cotes de Provence Pierrefeu', 'Pierrefeu-du-Var'],
    ),
    (
        'fr-cotes-de-provence-notre-dame-des-anges',
        'Notre-Dame des Anges',
        'Côtes de Provence Notre-Dame des Anges',
        'Les Mayons',
        [6.3621, 43.3117],
        3683,
        2019,
        (
            'Geographic area approved 14 February 2019 (parcel identification criteria fixed 6 September 2018); '
            'current cahier arrêté 28 July 2025 (AGRT2515047A, JORF 30 July 2025, BO Agri 7 August 2025). '
            'Parent AOC Côtes de Provence recognised by decree of 24 October 1977 (PDO-FR-A0392).'
        ),
        [
            'cinsaut', 'garnacha-tinta', 'syrah',
            'cabernet-sauvignon', 'carignan-noir', 'clairette-blanche',
            'monastrell', 'semillon', 'tibouren', 'trebbiano-toscano', 'vermentino',
        ],
        ['black', 'white'],
        'Grenache, Cinsaut, Syrah',
        (
            'Still red and rosé only (cahier III.2 & V; no white): principals Cinsaut N, Grenache N and Syrah N; '
            'accessories Cabernet Sauvignon N, Carignan N, Clairette B, Mourvèdre N, Sémillon B, Tibouren N, Ugni '
            'Blanc B and Vermentino B. Vineyard: principals ≥80%, ≥2 principals, none >80%; Carignan N ≤10%; '
            'Clairette + Sémillon + Ugni Blanc ≤10% (≤20% with Vermentino). Blend (IX.1a): rosé ≥2 principals ≥60%, '
            'Cabernet Sauvignon N ≤5%; red ≥2 varieties with Grenache N + Syrah N ≥50%.'
        ),
        (
            'Still red and rosé only (cahier III.2 & IX): rosé finished fermentable sugar ≤3 g/l (≤4 g/l if natural '
            'alcohol >13%); red ≤3 g/l (≤4 g/l if natural alcohol >14%), malic acid ≤0.4 g/l at bottling, no carbonic '
            'maceration of whole bunches. Charcoal banned for DGC rosés. Labels may add « Vin de Provence » (XII.2b).'
        ),
        (
            'Côtes de Provence DGC (parent AOC decree 24 October 1977, PDO-FR-A0392; Notre-Dame des Anges area '
            'approved 14 February 2019, parcel identification criteria 6 September 2018; cahier arrêté 28 July 2025, '
            'AGRT2515047A, JORF 30 July 2025, BO Agri 7 August 2025): yield 50 hl/ha (ceiling 55, and ≥5 hl/ha below '
            'appellation yield); max load 8,500 kg/ha (6,500 kg/ha irrigated DGC); young-vine entry 3rd year; '
            'irrigation may be authorised (VI.3). Ripeness: rosé 187 g/l (11.5% natural); red 207 g/l (12.0% natural). '
            'Red élevage at least until 15 August after harvest, release from 1 September (minimum before sale); '
            'rosé release per D.645-17 (no cahier date).'
        ),
        (
            '10 communes in Var (cahier IV.1f): 1 in full (Les Mayons) and 9 in part (Les Arcs-sur-Argens, '
            'Le Cannet-des-Maures, Carnoules, La Garde-Freinet, Gonfaron, Le Luc, Pignans, Taradeau, Vidauban).'
        ),
        (
            'Central Permian Depression between the Triassic limestone cornice and Massif des Maures, with a more '
            'continental climate (no maritime opening) and draining Permian sandstone, pelite and schist colluvial '
            'soils (cahier X): rosés are pale salmon-pink with red and exotic fruit, balancing crisp acidity with '
            'alcoholic power and long persistence; reds show intense colour, tannic structure and alcoholic power, '
            'revealing small red and black fruit with spice after élevage.'
        ),
        'red élevage until 15 August after harvest is a minimum before sale',
        ['Cotes de Provence Notre-Dame des Anges', 'Notre Dame des Anges', 'Cotes de Provence Notre Dame des Anges'],
    ),
]


def make_region(row):
    (rid, dgc, local_name, marker_commune, xy, _rk, yr, yr_note, permitted_ids, _sk,
     _gs, grapes_txt, _st, _lv, _ct, _tt, _en, _extra) = row
    marker_note = (
        f'Marker pin in {marker_commune} commune (Var) (a marker, not the parcel boundary). '
        'The official INAO parcel identification boundary of this geographic denomination is not available in this atlas.'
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
                'value': yr,
                'unit': 'year',
                'note': yr_note,
                'sources': SRCS,
            },
            'governing_body': 'INAO',
            'status_note': 'Complementary geographical name within the AOC Côtes de Provence',
        },
        'identity_sources': SRCS,
        'location': {
            'boundary_file': None,
            'boundary_source_tier': 'approx',
            'approx': True,
            'resolution': 'approx',
            'centroid': xy,
            'bbox': [xy[0], xy[1], xy[0], xy[1]],
            'sources': SRCS,
            'boundary_note': marker_note,
        },
        'completeness': {
            'phase': 'index',
            'expert_reviewed': False,
            'missing': ['boundary', 'sommelier layer', 'soil units from an official soil map'],
        },
        'grapes': {
            'permitted': permitted_ids,
            'unresolved': [],
            'note': grapes_txt,
            'sources': SRCS,
        },
        'styles': {
            'colours': ['red', 'rose'],
            'colours_source': CDC_CDP,
        },
        'history': {
            'text': (
                f'{dgc} is one of 5 official geographic denominations (DGCs) of AOC Côtes de Provence (PDO-FR-A0392; '
                'all 5 official DGCs have pages in this atlas). Parent AOC Côtes de Provence was recognised on '
                '24 October 1977; current cahier arrêté 28 July 2025 (AGRT2515047A, JORF 30 July 2025, BO Agri 7 August 2025).'
            ),
            'key_dates': [
                {'year': 1977, 'event': 'AOC Côtes de Provence recognised (decree of 24 October 1977)'},
                {'year': yr, 'event': f'DGC {dgc} geographic area approved'},
                {'year': 2025, 'event': 'Current cahier homologated (arrêté of 28 July 2025, JORF 30 July 2025)'},
            ],
            'sources': SRCS,
        },
    }
    (ROOT / f'data/regions/{rid}.json').write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')


def update_parent_and_web():
    new_ids = {row[0] for row in NEW_DGCS}

    # 1. Parent data/regions/fr-cotes-de-provence.json
    pp = ROOT / f'data/regions/{PARENT_ID}.json'
    pd = json.loads(pp.read_text('utf8'))
    pd['children'] = sorted(set(pd.get('children', [])) | new_ids)
    pp.write_text(json.dumps(pd, ensure_ascii=False, indent=1), 'utf8')

    # 2. data/web/regions.json
    rp = ROOT / 'data/web/regions.json'
    rj = json.loads(rp.read_text('utf8'))
    by_r = {x['id']: x for x in rj}
    for row in NEW_DGCS:
        rid, _dgc, local_name, _mc, xy, rk = row[0], row[1], row[2], row[3], row[4], row[5]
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
            'bs': ['vallee-du-rhone-provence'],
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
    for row in NEW_DGCS:
        rid, dgc, local_name, extra = row[0], row[1], row[2], row[-1]
        cands = [local_name, dgc] + extra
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
    for row in NEW_DGCS:
        rid, permitted_ids, sk = row[0], row[8], row[9]
        fj[rid] = {
            'lvl': 'Dénomination géographique complémentaire (DGC)',
            'w': 'old',
            'g': permitted_ids,
            'sk': sk,
        }
    fp.write_text(json.dumps(fj, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for row in NEW_DGCS:
        make_region(row)
    update_parent_and_web()
    print(len(NEW_DGCS), 'Côtes de Provence DGCs created')
