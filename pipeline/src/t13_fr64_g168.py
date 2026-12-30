"""Tier 13, France Creations — Named Single #12: Sainte-Foy (Côtes de Bordeaux),
group 168 (30 Dec 2026): +1 newly created official geographic denomination (1,792 curated total;
all 5/5 Côtes de Bordeaux DGCs complete).

Creates the remaining missing official Côtes de Bordeaux DGC (Gironde):
  - fr-cotes-de-bordeaux-sainte-foy: Côtes de Bordeaux Sainte-Foy [0.2171, 44.8407] (Sainte-Foy-la-Grande commune)
  - Parent: fr-cotes-de-bordeaux (now 5/5 official DGCs complete: Blaye, Cadillac, Castillon, Francs, Sainte-Foy)
  - Colours: still red, still dry white, still medium-sweet white (« moelleux », unique to Sainte-Foy among the
    5 DGCs) and still sweet white (« liquoreux ») (arrêté du 4 juin 2026, cahier III)
  - Boundary: clearly labelled marker pin in Sainte-Foy-la-Grande commune (approx=True, boundary_file=None,
    boundary_source_tier='approx', bsrc='approx') — a marker, NOT the parcel boundary.
  - Legacy entry fr-sainte-foy-bordeaux is left intact; 'sainte foy cotes de bordeaux' alias is moved from
    fr-sainte-foy-bordeaux to fr-cotes-de-bordeaux-sainte-foy in search.json so exact-name search returns each #1.

Sources (official only, accessed 2026-12-28 / 2026-12-30):
  - Cahier des charges de l’AOC « Côtes de Bordeaux » (arrêté du 4 juin 2026, AGRT2605255A,
    JORF 7 juin 2026, BO Agri 11 juin 2026), Ministère de l’Agriculture (BO Agri) / INAO
  - JORF n°0132 du 7 juin 2026 (arrêté du 4 juin 2026 homologuant le cahier des charges « Côtes de Bordeaux »),
    Légifrance / Journal officiel

Run after t13_fr63_g167.py, before build_curated.py. Safe to run again: idempotent.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT
from t13_fr47_g151 import CDC_CDB, JO_CDB_2026, RED_IDS, WHITE_IDS, RED_GRAPES_TXT, WHITE_GRAPES_TXT

PARENT_ID = 'fr-cotes-de-bordeaux'
SRCS = [CDC_CDB, JO_CDB_2026]

RID = 'fr-cotes-de-bordeaux-sainte-foy'
DGC_NAME = 'Sainte-Foy'
LOCAL_NAME = 'Côtes de Bordeaux Sainte-Foy'
XY = [0.2171, 44.8407]
RK = 3685

PERMITTED = RED_IDS + WHITE_IDS
GRAPE_SHORT = 'Merlot, Sémillon, Sauvignon Blanc'
GRAPES_TXT = f'{RED_GRAPES_TXT} {WHITE_GRAPES_TXT}'
STYLE_TXT = (
    'Still red, still dry white, still medium-sweet white « moelleux » (unique to Sainte-Foy among the 5 '
    'Côtes de Bordeaux DGCs) and still sweet white « liquoreux » (cahier III & XII.2d). Reds: malolactic '
    'fermentation compulsory (malic acid ≤0.3 g/l). Dry white: fermentable sugar ≤4 g/l. Moelleux: fermentable '
    'sugar 17–45 g/l (must carry « moelleux » on the label). Liquoreux: noble rot and/or passerillage, '
    'hand-picked in successive passes, fermentable sugar ≥51 g/l, no enrichment.'
)
LEVELS_TXT = (
    'Côtes de Bordeaux DGC (parent AOC recognised 29 October 2009; Sainte-Foy geographic area approved '
    '8 June 2016, parcel identification criteria 13 February 2014; cahier arrêté 4 June 2026, AGRT2605255A, '
    'JORF 7 June 2026, BO Agri 11 June 2026): density ≥4,500 vines/ha; max pruning 12 buds/vine (DGC red). '
    'Red: yield 52 hl/ha (base 55; ceiling 65 across Vins rouges in VIII.2), parcel load ≤8,500 kg/ha / 15 '
    'bunches, must sugar ≥198 g/l Merlot / ≥189 g/l others (≥11.5% natural), max alcohol after enrichment '
    '13.5%, élevage until 15 March / release 31 March. Dry white: yield 62 hl/ha (ceiling 72), load '
    '≤9,500 kg/ha / 17 bunches, sugar ≥178 g/l Sauvignon/Sauvignon Gris / ≥170 g/l others (≥10.5% natural), '
    'max alcohol 13.0%, release under D.645-17. Moelleux: yield 45 hl/ha (ceiling 55), load ≤8,000 kg/ha / '
    '17 bunches, sugar ≥221 g/l, ≥13.5% natural / ≥11.5% acquired, max alcohol 15.0%, élevage until 15 '
    'December of harvest year / release 1 January. Liquoreux: yield 37 hl/ha (ceiling 40), load ≤8,000 kg/ha '
    '/ 17 bunches, sugar ≥255 g/l, ≥15.0% natural / ≥12.0% acquired, no enrichment, élevage until 15 March / '
    'release 31 March.'
)
COMMUNES_TXT = (
    '19 communes in Gironde (cahier IV.1f, 2025 Official Geographic Code): Caplong, Eynesse, Gensac, '
    'Landerrouat, Les Lèves-et-Thoumeyragues, Ligueux, Margueron, Massugas, Pellegrue, Pessac-sur-Dordogne, '
    'Pineuilh, Riocaud, La Roquille, Saint-André-et-Appelles, Saint-Avit-de-Soulège, Saint-Avit-Saint-Nazaire, '
    'Saint-Philippe-du-Seignal, Saint-Quentin-de-Caplong and Sainte-Foy-la-Grande (parcel identification '
    'criteria 13 February 2014; transitional pre-1 December 2014 parcels to grubbing-up, XI.1b).'
)
TASTE_TXT = (
    'Cahier X.2 describes Sainte-Foy reds as deeply coloured with red-fruit aromatics, balanced with freshness '
    'on entry, astringency on the finish, and complexity and structure from Cabernet Franc and Cabernet '
    'Sauvignon; dry whites show white flowers and fresh fruit (Sémillon + Muscadelle), round with light '
    'acidity, long, flavoursome and rich with an exotic-fruit finish; residual-sugar whites show richness, '
    'sweetness and finesse.'
)
AGE_DICT = {
    'na': (
        'Not available: no checked source states how many years Côtes de Bordeaux Sainte-Foy keeps '
        '(minimum élevage until 15 December for moelleux and 15 March for red and liquoreux is before sale).'
    )
}
ALIASES = [
    LOCAL_NAME,
    'Cotes de Bordeaux Sainte-Foy',
    'Côtes de Bordeaux Sainte Foy',
    'Cotes de Bordeaux Sainte Foy',
    'Sainte-Foy Côtes de Bordeaux',
    'Sainte-Foy Cotes de Bordeaux',
    'Sainte-Foy',
    'Sainte Foy',
]


def make_region():
    marker_note = (
        'Marker pin in Sainte-Foy-la-Grande commune (Gironde) (a marker, not the parcel boundary). '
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
                'value': 2009,
                'unit': 'year',
                'note': (
                    'AOC Côtes de Bordeaux recognised by decree of 29 October 2009 (cahier I; X.1b also cites '
                    'homologation decree of 31 October 2009); Sainte-Foy geographic area approved 8 June 2016 '
                    '(parcel identification criteria 13 February 2014). Former Sainte-Foy-Bordeaux AOC '
                    '(31 July 1937). Current cahier homologated by arrêté of 4 June 2026 (JORF 7 June 2026, '
                    'BO Agri 11 June 2026).'
                ),
                'sources': SRCS,
            },
            'governing_body': 'INAO',
            'status_note': 'Complementary geographical name within the AOC Côtes de Bordeaux',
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
            'colours': ['red', 'white', 'sweet'],
            'colours_source': CDC_CDB,
        },
        'history': {
            'text': (
                f'{DGC_NAME} is one of 5 official geographic denominations (DGCs) of AOC Côtes de Bordeaux '
                '(cahier II; all 5 official DGCs have pages in this atlas). Former Sainte-Foy-Bordeaux AOC '
                '(31 July 1937; region first distinguished by Tribunal Civil de la Gironde judgment of 24 May '
                '1928). United into AOC Côtes de Bordeaux by decree of 29 October 2009 (Sainte-Foy area '
                'approved 8 June 2016; cahier homologated by arrêté of 4 June 2026, JORF 7 June 2026, '
                'BO Agri 11 June 2026).'
            ),
            'key_dates': [
                {'year': 1928, 'event': 'Sainte-Foy region distinguished from Entre-deux-Mers (Tribunal Civil de la Gironde, 24 May 1928)'},
                {'year': 1937, 'event': 'Former Sainte-Foy-Bordeaux AOC recognised (31 July 1937)'},
                {'year': 2009, 'event': 'AOC Côtes de Bordeaux recognised (decree of 29 October 2009)'},
                {'year': 2016, 'event': 'Sainte-Foy geographic area approved within Côtes de Bordeaux (8 June 2016)'},
                {'year': 2026, 'event': 'Current cahier homologated (arrêté of 4 June 2026, JORF 7 June 2026)'},
            ],
            'sources': SRCS,
        },
    }
    (ROOT / f'data/regions/{RID}.json').write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')


def update_parent_and_web():
    # 1. Parent data/regions/fr-cotes-de-bordeaux.json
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
        'bs': ['aquitaine'],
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
    # Disambiguate legacy fr-sainte-foy-bordeaux so 'sainte foy cotes de bordeaux' returns the DGC #1
    if ('region', 'fr-sainte-foy-bordeaux') in by_s:
        legacy = by_s['region', 'fr-sainte-foy-bordeaux']
        legacy['n'] = [k for k in legacy['n'] if k != 'sainte foy cotes de bordeaux']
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
        'sk': ['black', 'grey/pink', 'white'],
    }
    fp.write_text(json.dumps(fj, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    make_region()
    update_parent_and_web()
    print('1 Côtes de Bordeaux DGC created:', RID)
