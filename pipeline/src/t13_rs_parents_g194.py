"""Tier 13, Serbia Creations Pack 1 — All 10 Missing Official Serbian Parents
(3 Regioni + 7 Rejoni, incl. Tri Morave & Šumadija established PDOs),
group 194 (31 Dec 2026): +10 newly created official Serbian appellations (2,323 curated total).

Creates all 10 missing top- and middle-tier official Serbian wine-growing areas from
Prilog 2 of Serbia's 2015 rejonizacija (Sl. glasnik RS, br. 45/2015 & 18/2024), parents
before children, and wires parent/children links for all 22 official Serbian rejoni and
the 19 current live Pack 1 vinogorja:
  3 Regioni (PGI-level, G.I.):
    1. rs-centralna-srbija     — Centralna Srbija (1)
    2. rs-vojvodina            — Vojvodina (2)
    3. rs-kosovo-i-metohija    — Kosovo i Metohija (3)
  7 Missing Rejoni (PDO-level, K.P.K. / K.G.P.K.):
    4. rs-tri-morave           — Rejon Tri Morave / Tri Morave (1.11, established PDO)
    5. rs-sumadija             — Šumadijski rejon / Šumadija (1.13, established PDO)
    6. rs-telecka              — Rejon Telečka / Telečka (2.3, PDO-level eligible)
    7. rs-potiski-tisa         — Potiski rejon / Tisa (2.4, PDO-level eligible)
    8. rs-backi-backa          — Bački rejon / Bačka (2.7, PDO-level eligible)
    9. rs-severna-metohija     — Severnometohijski rejon / Severna Metohija (3.1, PDO-level eligible)
   10. rs-juzna-metohija       — Južnometohijski rejon / Južna Metohija (3.2, PDO-level eligible)

All 10 creations use clearly labelled approximate marker pins (approx=True, boundary_file=None,
boundary_source_tier='approx', bsrc='approx') because no official vector boundary polygons are
published in the loaded sources.

Sources (official Serbian sources only, accessed 2026-12-31):
  - Prilog 2: Nazivi vinogradarskih geografskih proizvodnih područja u Republici Srbiji koji
    mogu da se koriste kao oznake geografskog porekla (Pravilnik o rejonizaciji, Sl. glasnik
    RS, br. 45/2015 & 18/2024), Ministry of Agriculture of the Republic of Serbia (via FAOLEX)
  - Pravilnik o uslovima za priznavanje, postupku priznavanja oznaka za mirna vina i neka
    specijalna vina sa geografskim poreklom (Sl. glasnik RS, br. 121/2012 & 102/2014), FAOLEX
  - Informator o radu Ministarstva poljoprivrede, šumarstva i vodoprivrede (minpolj.gov.rs)
    confirming established PDO wines for Šumadija and Tri Morave

Run after t13_rs1_g192.py, before build_curated.py. Safe to run again: idempotent.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT
from t13_rs1_g192 import ACC_RS, RS_GI_FAO, RS_LEVEL_RULE, RS_REJ_FAO

RS_MINPOLJ_EST = {
    'url': 'https://www.minpolj.gov.rs/download/Informator_2.pdf',
    'title': 'Informator o radu Ministarstva poljoprivrede, šumarstva i vodoprivrede (established Serbian wine PDOs including Šumadija and Tri Morave)',
    'publisher': 'Ministry of Agriculture, Forestry and Water Management of the Republic of Serbia (minpolj.gov.rs)',
    'accessed': ACC_RS,
    'tier': 'official',
}

RS_SCHEME = (
    'Serbian Wine GI System (Sl. glasnik RS, br. 121/2012, 102/2014, 45/2015 & 18/2024): '
    'G.I. (PGI-level, regioni) / K.P.K. & K.G.P.K. (PDO-level, rejoni & vinogorja)'
)

SRCS_RS_OFFICIAL = [RS_REJ_FAO, RS_GI_FAO]
SRCS_RS_ESTABLISHED = [RS_REJ_FAO, RS_GI_FAO, RS_MINPOLJ_EST]

# Each entry:
#   id, local_name, alt_names, code, kind ('region'|'rejon'), established (bool),
#   parent_id, xy [lon, lat], rk, marker_place, search_sub, try_list, aliases
RS_PARENTS = [
    (
        'rs-centralna-srbija', 'Centralna Srbija',
        ['Vinogradarski region Centralna Srbija', 'Central Serbia'],
        '1', 'region', False, None, [21.10, 43.95], 3688,
        'central Serbia',
        'PGI (G.I.) · Wine-growing region, Serbia',
        [
            {'id': 'rs-sumadija', 'why': 'Established PDO rejon within Centralna Srbija'},
            {'id': 'rs-tri-morave', 'why': 'Established PDO rejon within Centralna Srbija'},
            {'id': 'rs-vojvodina', 'why': 'Northern Serbian PGI-level wine-growing region'},
        ],
        ['Centralna Srbija', 'Vinogradarski region Centralna Srbija', 'Central Serbia', 'Централна Србија'],
    ),
    (
        'rs-vojvodina', 'Vojvodina',
        ['Vinogradarski region Vojvodina'],
        '2', 'region', False, None, [20.00, 45.25], 3689,
        'Vojvodina, northern Serbia',
        'PGI (G.I.) · Wine-growing region, Serbia',
        [
            {'id': 'rs-frushkogorsko', 'why': 'Fruška gora vinogorje in Vojvodina'},
            {'id': 'rs-banatski-banat', 'why': 'Banatski rejon in Vojvodina'},
            {'id': 'rs-centralna-srbija', 'why': 'Central Serbian PGI-level wine-growing region'},
        ],
        ['Vojvodina', 'Vinogradarski region Vojvodina', 'Војводина'],
    ),
    (
        'rs-kosovo-i-metohija', 'Kosovo i Metohija',
        ['Vinogradarski region Kosovo i Metohija'],
        '3', 'region', False, None, [20.75, 42.55], 3690,
        'Kosovo i Metohija as listed in Prilog 2',
        'PGI (G.I.) · Wine-growing region, Serbia',
        [
            {'id': 'rs-severna-metohija', 'why': 'Severnometohijski rejon within Kosovo i Metohija'},
            {'id': 'rs-juzna-metohija', 'why': 'Južnometohijski rejon within Kosovo i Metohija'},
            {'id': 'rs-centralna-srbija', 'why': 'Centralna Srbija PGI-level wine-growing region'},
        ],
        ['Kosovo i Metohija', 'Vinogradarski region Kosovo i Metohija', 'Косово и Метохија'],
    ),
    (
        'rs-tri-morave', 'Tri Morave',
        ['Rejon Tri Morave'],
        '1.11', 'rejon', True, 'rs-centralna-srbija', [21.26, 43.78], 3691,
        'the Morava valleys around Jagodina and Kruševac, Centralna Srbija',
        'PDO (K.P.K./K.G.P.K., established) · Centralna Srbija, Serbia',
        [
            {'id': 'rs-jagodinski-jagodina', 'why': 'Jagodinsko vinogorje within Rejon Tri Morave'},
            {'id': 'rs-jovachko-jovac', 'why': 'Jovačko vinogorje within Rejon Tri Morave'},
            {'id': 'rs-sumadija', 'why': 'Neighbouring established PDO rejon in Centralna Srbija'},
        ],
        ['Tri Morave', 'Rejon Tri Morave', 'Три Мораве'],
    ),
    (
        'rs-sumadija', 'Šumadija',
        ['Šumadijski rejon'],
        '1.13', 'rejon', True, 'rs-centralna-srbija', [20.73, 44.20], 3692,
        'Šumadija (Topola–Kragujevac area), Centralna Srbija',
        'PDO (K.P.K./K.G.P.K., established) · Centralna Srbija, Serbia',
        [
            {'id': 'rs-tri-morave', 'why': 'Neighbouring established PDO rejon in Centralna Srbija'},
            {'id': 'rs-beogradski-belgrade', 'why': 'Neighbouring Beogradski rejon to the north'},
            {'id': 'rs-centralna-srbija', 'why': 'Parent PGI-level region Centralna Srbija'},
        ],
        ['Šumadija', 'Sumadija', 'Šumadijski rejon', 'Sumadijski rejon', 'Шумадија', 'Шумадијски рејон'],
    ),
    (
        'rs-telecka', 'Telečka',
        ['Rejon Telečka'],
        '2.3', 'rejon', False, 'rs-vojvodina', [19.63, 45.82], 3693,
        'the Telečka loess plateau around Bačka Topola, Vojvodina',
        'PDO-level eligible (K.P.K./K.G.P.K.) · Vojvodina, Serbia',
        [
            {'id': 'rs-vojvodina', 'why': 'Parent PGI-level region Vojvodina'},
            {'id': 'rs-potiski-tisa', 'why': 'Neighbouring Potiski rejon in Vojvodina'},
            {'id': 'rs-backi-backa', 'why': 'Neighbouring Bački rejon in Vojvodina'},
        ],
        ['Telečka', 'Telecka', 'Rejon Telečka', 'Телечка'],
    ),
    (
        'rs-potiski-tisa', 'Tisa',
        ['Potiski rejon'],
        '2.4', 'rejon', False, 'rs-vojvodina', [20.05, 45.75], 3694,
        'the Tisa river valley (Potisje), Vojvodina',
        'PDO-level eligible (K.P.K./K.G.P.K.) · Vojvodina, Serbia',
        [
            {'id': 'rs-vojvodina', 'why': 'Parent PGI-level region Vojvodina'},
            {'id': 'rs-banatski-banat', 'why': 'Neighbouring Banatski rejon across the Tisa'},
            {'id': 'rs-telecka', 'why': 'Neighbouring Rejon Telečka in Vojvodina'},
        ],
        ['Tisa', 'Potiski rejon', 'Potisje', 'Потиски рејон', 'Тиса'],
    ),
    (
        'rs-backi-backa', 'Bačka',
        ['Bački rejon'],
        '2.7', 'rejon', False, 'rs-vojvodina', [19.45, 45.45], 3695,
        'Bačka, Vojvodina',
        'PDO-level eligible (K.P.K./K.G.P.K.) · Vojvodina, Serbia',
        [
            {'id': 'rs-vojvodina', 'why': 'Parent PGI-level region Vojvodina'},
            {'id': 'rs-telecka', 'why': 'Neighbouring Rejon Telečka in northern Bačka'},
            {'id': 'rs-frushkogorsko', 'why': 'Fruška gora vinogorje across the Danube'},
        ],
        ['Bačka', 'Backa', 'Bački rejon', 'Backi rejon', 'Бачка', 'Бачки рејон'],
    ),
    (
        'rs-severna-metohija', 'Severna Metohija',
        ['Severnometohijski rejon'],
        '3.1', 'rejon', False, 'rs-kosovo-i-metohija', [20.38, 42.72], 3696,
        'northern Metohija (Peć–Istok area, Prilog 2)',
        'PDO-level eligible (K.P.K./K.G.P.K.) · Kosovo i Metohija, Serbia',
        [
            {'id': 'rs-kosovo-i-metohija', 'why': 'Parent PGI-level region Kosovo i Metohija'},
            {'id': 'rs-juzna-metohija', 'why': 'Neighbouring Južnometohijski rejon'},
            {'id': 'rs-centralna-srbija', 'why': 'Centralna Srbija PGI-level wine-growing region'},
        ],
        ['Severna Metohija', 'Severnometohijski rejon', 'Северна Метохија', 'Севернометохијски рејон'],
    ),
    (
        'rs-juzna-metohija', 'Južna Metohija',
        ['Južnometohijski rejon'],
        '3.2', 'rejon', False, 'rs-kosovo-i-metohija', [20.66, 42.34], 3697,
        'southern Metohija (Orahovac–Prizren–Đakovica area, Prilog 2)',
        'PDO-level eligible (K.P.K./K.G.P.K.) · Kosovo i Metohija, Serbia',
        [
            {'id': 'rs-kosovo-i-metohija', 'why': 'Parent PGI-level region Kosovo i Metohija'},
            {'id': 'rs-severna-metohija', 'why': 'Neighbouring Severnometohijski rejon'},
            {'id': 'rs-centralna-srbija', 'why': 'Centralna Srbija PGI-level wine-growing region'},
        ],
        ['Južna Metohija', 'Juzna Metohija', 'Južnometohijski rejon', 'Juznometohijski rejon', 'Јужна Метохија', 'Јужнометохијски рејон'],
    ),
]

# Parent links for all existing official Prilog 2 rejoni (15) -> their 3 regioni,
# plus all 19 current live Pack 1 vinogorja -> their parent rejoni.
PARENT_WIRING = {
    # 11 existing Centralna Srbija rejoni -> rs-centralna-srbija
    'rs-potserski-cer': 'rs-centralna-srbija',
    'rs-krajinski-krajina': 'rs-centralna-srbija',
    'rs-knjazhevachki-knjazevac': 'rs-centralna-srbija',
    'rs-mlavski': 'rs-centralna-srbija',
    'rs-toplichki': 'rs-centralna-srbija',
    'rs-nishki': 'rs-centralna-srbija',
    'rs-nishavski': 'rs-centralna-srbija',
    'rs-leskovachki-leskovac': 'rs-centralna-srbija',
    'rs-vranjski-vranje': 'rs-centralna-srbija',
    'rs-chachanski': 'rs-centralna-srbija',
    'rs-beogradski-belgrade': 'rs-centralna-srbija',
    # 4 existing Vojvodina rejoni -> rs-vojvodina
    'rs-sremski-srem': 'rs-vojvodina',
    'rs-subotichko-khorgoshka-peshchara': 'rs-vojvodina',
    'rs-banatski-banat': 'rs-vojvodina',
    'rs-juzhnobanatski-southern-banat': 'rs-vojvodina',
    # 19 live Pack 1 vinogorja -> their parent rejoni
    'rs-aleksinachki-aleksinac': 'rs-nishki',
    'rs-babichko-babicko': 'rs-leskovachki-leskovac',
    'rs-babushnichko-babusnica': 'rs-nishavski',
    'rs-belopalanachko-bela-palanka': 'rs-nishavski',
    'rs-belotsrkvansko-bela-crkva': 'rs-juzhnobanatski-southern-banat',
    'rs-boljevachko-boljevac': 'rs-knjazhevachki-knjazevac',
    'rs-borsko-bor': 'rs-knjazhevachki-knjazevac',
    'rs-branichevsko-branicevo': 'rs-mlavski',
    'rs-brzopalanachko-brza-palanka': 'rs-krajinski-krajina',
    'rs-bushtranjsko-bustranje': 'rs-vranjski-vranje',
    'rs-deliblatska-peshchara-deliblato-sands': 'rs-juzhnobanatski-southern-banat',
    'rs-dubonsko-dubona': 'rs-beogradski-belgrade',
    'rs-frushkogorsko': 'rs-sremski-srem',
    'rs-grochansko-grocka': 'rs-beogradski-belgrade',
    'rs-jagodinski-jagodina': 'rs-tri-morave',
    'rs-jelichko-jelica': 'rs-chachanski',
    'rs-jovachko-jovac': 'rs-tri-morave',
    'rs-khorgoshko': 'rs-subotichko-khorgoshka-peshchara',
    'rs-kljuchko-kljuc': 'rs-krajinski-krajina',
}


def make_regions_and_wire():
    # 1. Create the 10 new data/regions/<rid>.json files
    for (rid, local, alts, code, kind, established, parent_id, xy, rk, marker_place, _sub, _trylist, _aliases) in RS_PARENTS:
        lvl = 'PGI' if kind == 'region' else 'PDO'
        srcs = SRCS_RS_ESTABLISHED if established else SRCS_RS_OFFICIAL
        official_full = f'{alts[0]} / {local}'
        marker_note = (
            f'Approximate marker pin in {marker_place}; a marker only, not an official delimited '
            f'polygon boundary. No official vector boundary polygon is published in the loaded Serbian rulebooks.'
        )
        if kind == 'region':
            status_note = (
                f'Official Serbian wine-growing region ({official_full}, Prilog 2 code {code}): '
                f'PGI-level designation (G.I.) under Serbia’s GI rulebook (Sl. glasnik RS, br. 121/2012 & 102/2014) '
                f'and 2015 rejonizacija (Sl. glasnik RS, br. 45/2015 & 18/2024).'
            )
            hist_text = (
                f'{official_full} (Prilog 2 code {code}) is one of the three official wine-growing regions '
                f'(regioni) of the Republic of Serbia designated at PGI level (G.I.) under Serbia’s '
                f'wine GI rulebook (Sl. glasnik RS, br. 121/2012 & 102/2014) and 2015 rejonizacija '
                f'(Sl. glasnik RS, br. 45/2015 & 18/2024).'
            )
            key_dates = [
                {'year': 2012, 'event': 'Serbian wine GI rulebook enacted defining the three regioni as PGI-level (G.I.) designations (Sl. glasnik RS, br. 121/2012)'},
                {'year': 2015, 'event': f'Listed as {official_full} (code {code}) in Prilog 2 of Serbia’s wine rejonizacija (Sl. glasnik RS, br. 45/2015)'},
            ]
        elif established:
            status_note = (
                f'Official Serbian wine-growing rejon ({official_full}, Prilog 2 code {code}): '
                f'established PDO (K.P.K. / K.G.P.K.) confirmed by the Ministry of Agriculture of the Republic of Serbia.'
            )
            hist_text = (
                f'{official_full} (Prilog 2 code {code}) is an official wine-growing rejon in Centralna Srbija '
                f'and an established Serbian PDO (K.P.K. / K.G.P.K.) confirmed by the Ministry of Agriculture '
                f'of the Republic of Serbia (minpolj.gov.rs), listed in Prilog 2 of the 2015 rejonizacija '
                f'(Sl. glasnik RS, br. 45/2015 & 18/2024).'
            )
            key_dates = [
                {'year': 2015, 'event': f'Listed as {official_full} (code {code}) in Prilog 2 of Serbia’s wine rejonizacija (Sl. glasnik RS, br. 45/2015); confirmed established PDO (K.P.K./K.G.P.K.) by the Ministry of Agriculture'},
            ]
        else:
            status_note = (
                f'Official Serbian wine-growing rejon ({official_full}, Prilog 2 code {code}): '
                f'PDO-level eligible name (K.P.K. / K.G.P.K.) under Prilog 2 of the 2015 rejonizacija '
                f'(eligibility does not by itself signify an established PDO).'
            )
            hist_text = (
                f'{official_full} (Prilog 2 code {code}) is an official wine-growing rejon listed in Prilog 2 '
                f'of Serbia’s 2015 rejonizacija (Sl. glasnik RS, br. 45/2015 & 18/2024) as a PDO-level eligible '
                f'name (K.P.K. / K.G.P.K.); listing in Prilog 2 establishes eligibility for PDO establishment '
                f'(ustanovljavanje) by Ministry decision rather than an established PDO.'
            )
            key_dates = [
                {'year': 2015, 'event': f'Listed as a PDO-level eligible rejon ({official_full}, code {code}) in Prilog 2 of Serbia’s wine rejonizacija (Sl. glasnik RS, br. 45/2015)'},
            ]

        d = {
            'id': rid,
            'name': {
                'local': local,
                'alt': alts,
            },
            'country': 'RS',
            'parent': parent_id,
            'children': [],
            'classification': {
                'scheme': RS_SCHEME,
                'level': lvl,
                'eu_type': None,
                'register_id': f'RS Prilog 2 ({code})',
                'status': 'registered',
                'year_created': {
                    'value': 2015,
                    'unit': 'year',
                    'sources': [RS_REJ_FAO],
                    'note': 'Listed in Prilog 2 of the 2015 Serbian wine rejonizacija (Sl. glasnik RS, br. 45/2015, amended br. 18/2024).',
                },
                'governing_body': 'Ministry of Agriculture, Forestry and Water Management of the Republic of Serbia',
                'status_note': status_note,
            },
            'identity_sources': srcs,
            'completeness': {
                'phase': 'index',
                'expert_reviewed': False,
                'missing': [
                    'boundary (official vector polygon not published in loaded rulebooks)',
                    'sommelier layer',
                    'soil units from an official soil map',
                ],
            },
            'location': {
                'boundary_file': None,
                'boundary_source_tier': 'approx',
                'approx': True,
                'resolution': 'approx',
                'centroid': xy,
                'bbox': [xy[0], xy[1], xy[0], xy[1]],
                'sources': [RS_REJ_FAO],
                'boundary_note': marker_note,
            },
            'gaps': {
                'items': [
                    {
                        'what': 'Grape varieties',
                        'why': 'Prilog 2 of Serbia’s 2015 rejonizacija lists eligible geographical names without prescribing a fixed grape variety list per area.',
                    }
                ],
                'checks': [],
                'checked': ACC_RS,
            },
            'history': {
                'text': hist_text,
                'key_dates': key_dates,
                'sources': srcs,
            },
        }
        (ROOT / f'data/regions/{rid}.json').write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')

    # 2. Wire parent/children across data/regions/*.json (both new rejoni -> regioni and PARENT_WIRING)
    all_links = dict(PARENT_WIRING)
    for row in RS_PARENTS:
        rid, parent_id = row[0], row[6]
        if parent_id:
            all_links[rid] = parent_id

    kids_map = {}
    for child_id, parent_id in all_links.items():
        kids_map.setdefault(parent_id, set()).add(child_id)
        cp = ROOT / f'data/regions/{child_id}.json'
        cd = json.loads(cp.read_text('utf8'))
        cd['parent'] = parent_id
        cp.write_text(json.dumps(cd, ensure_ascii=False, indent=1), 'utf8')

    for parent_id, kids in kids_map.items():
        pp = ROOT / f'data/regions/{parent_id}.json'
        pd = json.loads(pp.read_text('utf8'))
        pd['children'] = sorted(set(pd.get('children', [])) | kids)
        pp.write_text(json.dumps(pd, ensure_ascii=False, indent=1), 'utf8')

    # 3. Update data/web/regions.json
    rp = ROOT / 'data/web/regions.json'
    rj = json.loads(rp.read_text('utf8'))
    by_r = {x['id']: x for x in rj}

    for (rid, local, alts, code, kind, established, parent_id, xy, rk, _mp, _sub, _trylist, _aliases) in RS_PARENTS:
        lvl = 'PGI' if kind == 'region' else 'PDO'
        entry = {
            'id': rid,
            'local': local,
            'en': None,
            'tr': None,
            'alt': alts,
            'c': 'RS',
            'lvl': lvl,
            'eu': None,
            'st': 'registered',
            'parent': parent_id,
            'kids': sorted(kids_map.get(rid, set())),
            'xy': xy,
            'bbox': [xy[0], xy[1], xy[0], xy[1]],
            'bsrc': 'approx',
            'tile': None,
            'rk': rk,
        }
        if rid in by_r:
            rj[rj.index(by_r[rid])] = entry
            by_r[rid] = entry
        else:
            rj.append(entry)
            by_r[rid] = entry

    for child_id, parent_id in all_links.items():
        if child_id in by_r:
            by_r[child_id]['parent'] = parent_id
        if parent_id in by_r:
            by_r[parent_id]['kids'] = sorted(set(by_r[parent_id].get('kids', [])) | {child_id})

    rj.sort(key=lambda x: x['id'])
    rp.write_text(json.dumps(rj, ensure_ascii=False, separators=(',', ':')), 'utf8')

    # 4. Update data/web/search.json
    sp = ROOT / 'data/web/search.json'
    sj = json.loads(sp.read_text('utf8'))
    by_s = {(x['k'], x['id']): x for x in sj}
    for (rid, local, _alts, _code, _kind, _est, _pid, _xy, _rk, _mp, sub, _trylist, aliases) in RS_PARENTS:
        se = {
            'k': 'region',
            'id': rid,
            't': local,
            's': sub,
            'n': list(dict.fromkeys(b11.norm(n) for n in aliases)),
        }
        if ('region', rid) in by_s:
            sj[sj.index(by_s['region', rid])] = se
        else:
            sj.append(se)
            by_s['region', rid] = se
    sp.write_text(json.dumps(sj, ensure_ascii=False, separators=(',', ':')), 'utf8')

    # 5. Update data/web/facets.json
    fp = ROOT / 'data/web/facets.json'
    fj = json.loads(fp.read_text('utf8'))
    for (rid, _local, _alts, _code, kind, _est, _pid, _xy, _rk, _mp, _sub, _trylist, _aliases) in RS_PARENTS:
        fj[rid] = {
            'lvl': 'PGI' if kind == 'region' else 'PDO',
            'w': 'old',
        }
    fp.write_text(json.dumps(fj, ensure_ascii=False, separators=(',', ':')), 'utf8')

    # 6. Update data/web/countries.json for RS
    cp = ROOT / 'data/web/countries.json'
    cj = json.loads(cp.read_text('utf8'))
    for c in cj:
        if c.get('iso') == 'RS' and isinstance(c.get('register'), dict):
            c['register']['note'] = (
                'Official Serbian wine rejonizacija (Prilog 2, Sl. glasnik RS 45/2015 & 18/2024: '
                '3 PGI-level regioni, 22 PDO-level eligible rejoni including established PDOs Šumadija and Tri Morave, '
                'and 77 PDO-level eligible vinogorja) plus legacy UK-registered PGIs (DEFRA, 20 May 2021). '
                'Since 21 October 2026 Serbia is party to the Geneva Act of the Lisbon Agreement, so its wine '
                'appellations of origin and geographical indications can be protected internationally through WIPO.'
            )
            regs = list(c['register'].get('registers', []))
            r_serb = 'Serbian wine rejonizacija Prilog 2 (Sl. glasnik RS 45/2015 & 18/2024) via FAOLEX - https://faolex.fao.org/docs/pdf/srb142166-1.pdf'
            r_wipo = 'WIPO Lisbon System — Geneva Act of the Lisbon Agreement (in force for Serbia 21 October 2026) - https://www.wipo.int/wipolex/en/treaties/notifications/details/treaty_lisbon_69'
            if r_serb not in regs:
                regs.append(r_serb)
            if r_wipo not in regs:
                regs.append(r_wipo)
            c['register']['registers'] = regs
            srcs = list(c.get('sources', []))
            wipo_url = 'https://www.wipo.int/wipolex/en/treaties/notifications/details/treaty_lisbon_69'
            if not any(s.get('url') == wipo_url for s in srcs):
                srcs.append({
                    'url': wipo_url,
                    'title': 'Lisbon Notification No. 69: Accession by the Republic of Serbia to the Geneva Act of the Lisbon Agreement (entry into force 21 October 2026)',
                    'publisher': 'World Intellectual Property Organization (WIPO Lisbon System)',
                    'accessed': '2027-01-01',
                    'tier': 'official',
                })
                c['sources'] = srcs
    cp.write_text(json.dumps(cj, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    make_regions_and_wire()
    print(f'{len(RS_PARENTS)} Serbia parent appellations created and hierarchy wired')
