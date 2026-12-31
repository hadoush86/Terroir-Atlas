"""Tier 13, Argentina Pack 2 — All 25 remaining San Juan I.G.s,
group 177 (31 Dec 2026): +25 curated guides (1,976 curated total; SAN JUAN 100% COMPLETE).

Covers all 25 remaining uncurated San Juan Indications Geográficas in the INV register
(Indicaciones Geográficas y Denominaciones de Origen reconocidas y protegidas de la
República Argentina, actualizado a septiembre 2025):
  San Juan departmental / valley I.G.s (18, all INV Res. C.32/2002):
    - 25 de Mayo, 9 de Julio, Albardón, Angaco, Caucete, Chimbas, Iglesia, Jáchal,
      Pocito, Rawson, Rivadavia (San Juan), San Martín (San Juan), Santa Lucía,
      Sarmiento (San Juan), Ullum, Valle del Tulum (Tulum Valley), Valle Fértil, Zonda
  Calingasta sub-departmental I.G.s (4):
    - Barreal (INV Res. C.42/2013), Hilario – Valle de Calingasta (INV RESOL-2023-37-APN-INV#MEC),
      Sorocayense (INV RESOL-2023-36-APN-INV#MEC), Tamberías – Valle de Calingasta (INV RESOL-2023-35-APN-INV#MEC)
  Zonda sub-departmental I.G.s (2):
    - La Ciénaga - Zonda (INV RESOL-2024-8-APN-INV#MEC), Valle de Zonda (INV Res. C.04/2015)
  Caucete sub-departmental I.G. (1):
    - Pozo de los Algarrobos (INV Res. C.33/2015)

Sources (official only, accessed 2026-12-31):
  - Indicaciones Geográficas y Denominaciones de Origen reconocidas y protegidas de la
    República Argentina (listado completo, actualizado a septiembre 2025), INV
  - Ley 25.163: Normas generales para la designación y presentación de vinos y bebidas
    espirituosas de origen vínico de la Argentina, Congreso de la Nación Argentina
  - Resolución C.19/2012 — Procedimientos para la elaboración de vino con Indicación Geográfica, INV

Run after t13_ar1_g176.py, before build_curated.py. Safe to run again: idempotent.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT
from t13_ar1_g176 import IG_NO_SINGLE_GRAPE_LIST, IG_RULE_BASE, SRCS_IG

# Each entry:
#   id, local, scope_label, location_label, year, reg_id, alt_label, try_list, aliases
AR_PACK2 = [
    # --- San Juan departmental / valley I.G.s (18, all INV Res. C.32/2002) ---
    (
        'ar-25-de-mayo', '25 de Mayo', 'San Juan', '25 de Mayo department, San Juan',
        2002, 'INV Res. C.32/2002', None,
        [
            {'id': 'ar-san-juan', 'why': 'Parent San Juan province I.G.'},
            {'id': 'ar-valle-del-tulum', 'why': 'Major San Juan valley I.G.'},
            {'id': 'ar-caucete', 'why': 'Adjacent San Juan department I.G.'},
        ],
        ['25 de Mayo', '25 de Mayo IG', '25 de Mayo San Juan', 'Veinticinco de Mayo'],
    ),
    (
        'ar-9-de-julio', '9 de Julio', 'San Juan', '9 de Julio department, San Juan',
        2002, 'INV Res. C.32/2002', None,
        [
            {'id': 'ar-san-juan', 'why': 'Parent San Juan province I.G.'},
            {'id': 'ar-valle-del-tulum', 'why': 'Major San Juan valley I.G.'},
            {'id': 'ar-santa-lucia', 'why': 'Adjacent San Juan department I.G.'},
        ],
        ['9 de Julio', '9 de Julio IG', '9 de Julio San Juan', 'Nueve de Julio'],
    ),
    (
        'ar-albardon', 'Albardón', 'San Juan', 'Albardón department, San Juan',
        2002, 'INV Res. C.32/2002', None,
        [
            {'id': 'ar-san-juan', 'why': 'Parent San Juan province I.G.'},
            {'id': 'ar-angaco', 'why': 'Adjacent San Juan department I.G.'},
            {'id': 'ar-ullum', 'why': 'Adjacent San Juan department I.G.'},
        ],
        ['Albardón', 'Albardon', 'Albardón IG', 'Albardon IG', 'Albardon San Juan'],
    ),
    (
        'ar-angaco', 'Angaco', 'San Juan', 'Angaco department, San Juan',
        2002, 'INV Res. C.32/2002', None,
        [
            {'id': 'ar-san-juan', 'why': 'Parent San Juan province I.G.'},
            {'id': 'ar-albardon', 'why': 'Adjacent San Juan department I.G.'},
            {'id': 'ar-san-martin-san-juan', 'why': 'Adjacent San Juan department I.G.'},
        ],
        ['Angaco', 'Angaco IG', 'Angaco San Juan'],
    ),
    (
        'ar-caucete', 'Caucete', 'San Juan', 'Caucete department, San Juan',
        2002, 'INV Res. C.32/2002', None,
        [
            {'id': 'ar-san-juan', 'why': 'Parent San Juan province I.G.'},
            {'id': 'ar-pozo-de-los-algarrobos', 'why': 'Sub-departmental I.G. within Caucete'},
            {'id': 'ar-25-de-mayo', 'why': 'Adjacent San Juan department I.G.'},
        ],
        ['Caucete', 'Caucete IG', 'Caucete San Juan'],
    ),
    (
        'ar-chimbas', 'Chimbas', 'San Juan', 'Chimbas department, San Juan',
        2002, 'INV Res. C.32/2002', None,
        [
            {'id': 'ar-san-juan', 'why': 'Parent San Juan province I.G.'},
            {'id': 'ar-rivadavia-san-juan', 'why': 'Adjacent San Juan department I.G.'},
            {'id': 'ar-santa-lucia', 'why': 'Adjacent San Juan department I.G.'},
        ],
        ['Chimbas', 'Chimbas IG', 'Chimbas San Juan'],
    ),
    (
        'ar-iglesia', 'Iglesia', 'San Juan', 'Iglesia department, San Juan',
        2002, 'INV Res. C.32/2002', None,
        [
            {'id': 'ar-san-juan', 'why': 'Parent San Juan province I.G.'},
            {'id': 'ar-jachal', 'why': 'Adjacent northern San Juan department I.G.'},
            {'id': 'ar-calingasta', 'why': 'Adjacent Andean San Juan department I.G. to the south'},
        ],
        ['Iglesia', 'Iglesia IG', 'Iglesia San Juan'],
    ),
    (
        'ar-jachal', 'Jáchal', 'San Juan', 'Jáchal department, San Juan',
        2002, 'INV Res. C.32/2002', None,
        [
            {'id': 'ar-san-juan', 'why': 'Parent San Juan province I.G.'},
            {'id': 'ar-iglesia', 'why': 'Adjacent northern San Juan department I.G.'},
            {'id': 'ar-valle-fertil', 'why': 'Adjacent eastern San Juan department I.G.'},
        ],
        ['Jáchal', 'Jachal', 'Jáchal IG', 'Jachal IG', 'Jachal San Juan'],
    ),
    (
        'ar-pocito', 'Pocito', 'San Juan', 'Pocito department, San Juan',
        2002, 'INV Res. C.32/2002', None,
        [
            {'id': 'ar-san-juan', 'why': 'Parent San Juan province I.G.'},
            {'id': 'ar-rawson', 'why': 'Adjacent San Juan department I.G.'},
            {'id': 'ar-sarmiento-san-juan', 'why': 'Adjacent San Juan department I.G. to the south'},
        ],
        ['Pocito', 'Pocito IG', 'Pocito San Juan'],
    ),
    (
        'ar-rawson', 'Rawson', 'San Juan', 'Rawson department, San Juan',
        2002, 'INV Res. C.32/2002', None,
        [
            {'id': 'ar-san-juan', 'why': 'Parent San Juan province I.G.'},
            {'id': 'ar-pocito', 'why': 'Adjacent San Juan department I.G.'},
            {'id': 'ar-santa-lucia', 'why': 'Adjacent San Juan department I.G.'},
        ],
        ['Rawson', 'Rawson IG', 'Rawson San Juan'],
    ),
    (
        'ar-rivadavia-san-juan', 'Rivadavia', 'San Juan', 'Rivadavia department, San Juan',
        2002, 'INV Res. C.32/2002', None,
        [
            {'id': 'ar-san-juan', 'why': 'Parent San Juan province I.G.'},
            {'id': 'ar-zonda', 'why': 'Adjacent San Juan department I.G. to the west'},
            {'id': 'ar-chimbas', 'why': 'Adjacent San Juan department I.G.'},
        ],
        ['Rivadavia San Juan', 'Rivadavia San Juan IG', 'Rivadavia'],
    ),
    (
        'ar-san-martin-san-juan', 'San Martín', 'San Juan', 'San Martín department, San Juan',
        2002, 'INV Res. C.32/2002', None,
        [
            {'id': 'ar-san-juan', 'why': 'Parent San Juan province I.G.'},
            {'id': 'ar-angaco', 'why': 'Adjacent San Juan department I.G.'},
            {'id': 'ar-caucete', 'why': 'Adjacent San Juan department I.G.'},
        ],
        ['San Martín San Juan', 'San Martin San Juan', 'San Martin San Juan IG', 'San Martín'],
    ),
    (
        'ar-santa-lucia', 'Santa Lucía', 'San Juan', 'Santa Lucía department, San Juan',
        2002, 'INV Res. C.32/2002', None,
        [
            {'id': 'ar-san-juan', 'why': 'Parent San Juan province I.G.'},
            {'id': 'ar-9-de-julio', 'why': 'Adjacent San Juan department I.G.'},
            {'id': 'ar-rawson', 'why': 'Adjacent San Juan department I.G.'},
        ],
        ['Santa Lucía', 'Santa Lucia', 'Santa Lucía IG', 'Santa Lucia IG', 'Santa Lucia San Juan'],
    ),
    (
        'ar-sarmiento-san-juan', 'Sarmiento', 'San Juan', 'Sarmiento department, San Juan',
        2002, 'INV Res. C.32/2002', None,
        [
            {'id': 'ar-san-juan', 'why': 'Parent San Juan province I.G.'},
            {'id': 'ar-valle-del-pedernal', 'why': 'High-altitude sub-departmental I.G. within Sarmiento'},
            {'id': 'ar-pocito', 'why': 'Adjacent San Juan department I.G. to the north'},
        ],
        ['Sarmiento San Juan', 'Sarmiento San Juan IG', 'Sarmiento'],
    ),
    (
        'ar-ullum', 'Ullum', 'San Juan', 'Ullum department, San Juan',
        2002, 'INV Res. C.32/2002', None,
        [
            {'id': 'ar-san-juan', 'why': 'Parent San Juan province I.G.'},
            {'id': 'ar-zonda', 'why': 'Adjacent San Juan department I.G.'},
            {'id': 'ar-albardon', 'why': 'Adjacent San Juan department I.G.'},
        ],
        ['Ullum', 'Ullum IG', 'Ullum San Juan'],
    ),
    (
        'ar-valle-del-tulum', 'Valle del Tulum', 'San Juan', 'Valle del Tulum (Tulum Valley), San Juan',
        2002, 'INV Res. C.32/2002', 'Tulum Valley',
        [
            {'id': 'ar-san-juan', 'why': 'Parent San Juan province I.G.'},
            {'id': 'ar-valle-de-zonda', 'why': 'Neighbouring San Juan valley I.G.'},
            {'id': 'ar-valle-del-pedernal', 'why': 'High-altitude southern San Juan valley I.G.'},
        ],
        ['Valle del Tulum', 'Valle del Tulum IG', 'Tulum Valley', 'Tulum Valley IG'],
    ),
    (
        'ar-valle-fertil', 'Valle Fértil', 'San Juan', 'Valle Fértil department, San Juan',
        2002, 'INV Res. C.32/2002', None,
        [
            {'id': 'ar-san-juan', 'why': 'Parent San Juan province I.G.'},
            {'id': 'ar-jachal', 'why': 'Adjacent northern San Juan department I.G.'},
            {'id': 'ar-caucete', 'why': 'Adjacent San Juan department I.G.'},
        ],
        ['Valle Fértil', 'Valle Fertil', 'Valle Fértil IG', 'Valle Fertil IG', 'Valle Fertil San Juan'],
    ),
    (
        'ar-zonda', 'Zonda', 'San Juan', 'Zonda department, San Juan',
        2002, 'INV Res. C.32/2002', None,
        [
            {'id': 'ar-san-juan', 'why': 'Parent San Juan province I.G.'},
            {'id': 'ar-valle-de-zonda', 'why': 'Sub-departmental I.G. within Zonda'},
            {'id': 'ar-la-cienaga-zonda', 'why': 'Sub-departmental I.G. within Zonda'},
        ],
        ['Zonda', 'Zonda IG', 'Zonda San Juan'],
    ),
    # --- Calingasta sub-departmental I.G.s (4) ---
    (
        'ar-barreal', 'Barreal', 'Calingasta, San Juan', 'Calingasta department, San Juan',
        2013, 'INV Res. C.42/2013', None,
        [
            {'id': 'ar-calingasta', 'why': 'Encompassing Calingasta department I.G.'},
            {'id': 'ar-sorocayense', 'why': 'Fellow Calingasta sub-area I.G.'},
            {'id': 'ar-hilario-valle-de-calingasta', 'why': 'Fellow Calingasta sub-area I.G.'},
        ],
        ['Barreal', 'Barreal IG', 'Barreal Calingasta', 'Barreal San Juan'],
    ),
    (
        'ar-hilario-valle-de-calingasta', 'Hilario – Valle de Calingasta', 'Calingasta, San Juan',
        'Calingasta department, San Juan', 2023, 'INV RESOL-2023-37-APN-INV#MEC',
        'Paraje Hilario – Valle de Calingasta',
        [
            {'id': 'ar-calingasta', 'why': 'Encompassing Calingasta department I.G.'},
            {'id': 'ar-barreal', 'why': 'Fellow Calingasta sub-area I.G.'},
            {'id': 'ar-tamberias-valle-de-calingasta', 'why': 'Fellow Calingasta sub-area I.G.'},
        ],
        ['Hilario – Valle de Calingasta', 'Hilario Valle de Calingasta', 'Paraje Hilario – Valle de Calingasta', 'Paraje Hilario', 'Hilario IG'],
    ),
    (
        'ar-sorocayense', 'Sorocayense', 'Calingasta, San Juan', 'Calingasta department, San Juan',
        2023, 'INV RESOL-2023-36-APN-INV#MEC', 'Paraje Sorocayense',
        [
            {'id': 'ar-calingasta', 'why': 'Encompassing Calingasta department I.G.'},
            {'id': 'ar-barreal', 'why': 'Fellow Calingasta sub-area I.G.'},
            {'id': 'ar-hilario-valle-de-calingasta', 'why': 'Fellow Calingasta sub-area I.G.'},
        ],
        ['Sorocayense', 'Sorocayense IG', 'Paraje Sorocayense', 'Sorocayense Calingasta'],
    ),
    (
        'ar-tamberias-valle-de-calingasta', 'Tamberías – Valle de Calingasta', 'Calingasta, San Juan',
        'Calingasta department, San Juan', 2023, 'INV RESOL-2023-35-APN-INV#MEC',
        'Paraje Tamberías – Valle de Calingasta',
        [
            {'id': 'ar-calingasta', 'why': 'Encompassing Calingasta department I.G.'},
            {'id': 'ar-hilario-valle-de-calingasta', 'why': 'Fellow Calingasta sub-area I.G.'},
            {'id': 'ar-sorocayense', 'why': 'Fellow Calingasta sub-area I.G.'},
        ],
        ['Tamberías – Valle de Calingasta', 'Tamberias Valle de Calingasta', 'Paraje Tamberías – Valle de Calingasta', 'Paraje Tamberias', 'Tamberias IG'],
    ),
    # --- Zonda sub-departmental I.G.s (2) ---
    (
        'ar-la-cienaga-zonda', 'La Ciénaga - Zonda', 'Zonda, San Juan', 'Zonda department, San Juan',
        2024, 'INV RESOL-2024-8-APN-INV#MEC', None,
        [
            {'id': 'ar-zonda', 'why': 'Encompassing Zonda department I.G.'},
            {'id': 'ar-valle-de-zonda', 'why': 'Fellow Zonda sub-area I.G.'},
            {'id': 'ar-san-juan', 'why': 'Encompassing San Juan province I.G.'},
        ],
        ['La Ciénaga - Zonda', 'La Cienaga Zonda', 'La Ciénaga', 'La Cienaga IG'],
    ),
    (
        'ar-valle-de-zonda', 'Valle de Zonda', 'Zonda, San Juan', 'Zonda department, San Juan',
        2015, 'INV Res. C.04/2015', None,
        [
            {'id': 'ar-zonda', 'why': 'Encompassing Zonda department I.G.'},
            {'id': 'ar-la-cienaga-zonda', 'why': 'Fellow Zonda sub-area I.G.'},
            {'id': 'ar-valle-del-tulum', 'why': 'Neighbouring San Juan valley I.G.'},
        ],
        ['Valle de Zonda', 'Valle de Zonda IG', 'Zonda Valley'],
    ),
    # --- Caucete sub-departmental I.G. (1) ---
    (
        'ar-pozo-de-los-algarrobos', 'Pozo de los Algarrobos', 'Caucete, San Juan',
        'Caucete department, San Juan', 2015, 'INV Res. C.33/2015', None,
        [
            {'id': 'ar-caucete', 'why': 'Encompassing Caucete department I.G.'},
            {'id': 'ar-valle-del-tulum', 'why': 'Neighbouring San Juan valley I.G.'},
            {'id': 'ar-san-juan', 'why': 'Encompassing San Juan province I.G.'},
        ],
        ['Pozo de los Algarrobos', 'Pozo de los Algarrobos IG', 'Pozo de los Algarrobos San Juan'],
    ),
]


def apply_regions_and_search():
    sp = ROOT / 'data/web/search.json'
    sj = json.loads(sp.read_text('utf8'))
    by_s = {(x['k'], x['id']): x for x in sj}

    for (rid, local, _scope, loc_label, yr, reg_id, alt_label, _trylist, aliases) in AR_PACK2:
        p = ROOT / f'data/regions/{rid}.json'
        d = json.loads(p.read_text('utf8'))
        alt_part = f' (also listed as {alt_label})' if alt_label else ''
        d['history'] = {
            'text': (
                f'{local}{alt_part} is a recognised Indicación Geográfica (I.G.) in {loc_label}, Argentina, '
                f'protected under Ley 25.163 and registered by the Instituto Nacional de Vitivinicultura (INV) '
                f'under {reg_id} ({yr}).'
            ),
            'key_dates': [
                {'year': 1999, 'event': 'Ley 25.163 enacted establishing Argentina’s I.G. and D.O.C. system'},
                {'year': yr, 'event': f'Recognised as Indicación Geográfica (I.G.) by {reg_id}'},
            ],
            'sources': SRCS_IG,
        }
        p.write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')

        if ('region', rid) in by_s:
            se = by_s['region', rid]
            norms = list(se.get('n', []))
            for a in aliases:
                na = b11.norm(a)
                if na not in norms:
                    norms.append(na)
            se['n'] = norms

    sp.write_text(json.dumps(sj, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    apply_regions_and_search()
    print(f'{len(AR_PACK2)} San Juan AR I.G. regions updated')
