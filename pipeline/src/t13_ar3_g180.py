"""Tier 13, Argentina Pack 3 — All 24 remaining North / Northwest Argentina I.G.s,
group 180 (31 Dec 2026): +24 curated guides (2,001 curated total; La Rioja, Catamarca,
Jujuy, Salta, Tucumán & Valles Calchaquíes 100% COMPLETE).

Covers all 24 remaining uncurated North / Northwest Indicaciones Geográficas in the INV
register (Indicaciones Geográficas y Denominaciones de Origen reconocidas y protegidas
de la República Argentina, actualizado a septiembre 2025):
  La Rioja (10):
    - Arauco, Castro Barros, Chilecito, Felipe Varela, General Lamadrid,
      San Blas de los Sauces, Sanagasta, Vinchina (all INV Res. C.32/2002)
    - Valle de Chañarmuyo (Famatina, La Rioja; INV Res. C.28/2014)
    - Valles del Famatina / Famatina Valleys (La Rioja; INV Res. C.29/2004)
  Catamarca (5, all INV Res. C.32/2002):
    - Catamarca, Belén, Pomán, Santa María, Tinogasta
  Jujuy (3):
    - Jujuy (INV Res. C.32/2002), Quebrada de Humahuaca (INV Res. C.39/2015),
      Valles Templados (INV RESOL-2025-28-APN-INV#MEC)
  Salta (3):
    - Molinos (INV Res. C.32/2002), San Carlos (Salta; INV Res. C.32/2002),
      Valle de Pucará - Salta (San Carlos, Salta; INV RESOL-2025-8-APN-INV#MEC)
  Tucumán & Interprovincial (3):
    - Tucumán (INV Res. C.32/2002), Tafí (INV Res. C.32/2002),
      Valles Calchaquíes / Valle Calchaquí (INV Res. C.37/2002; synonym INV Res. C.16/2010)

Sources (official only, accessed 2026-12-31):
  - Indicaciones Geográficas y Denominaciones de Origen reconocidas y protegidas de la
    República Argentina (listado completo, actualizado a septiembre 2025), INV
  - Ley 25.163: Normas generales para la designación y presentación de vinos y bebidas
    espirituosas de origen vínico de la Argentina, Congreso de la Nación Argentina
  - Resolución C.19/2012 — Procedimientos para la elaboración de vino con Indicación Geográfica, INV

Run after t13_ar_huaco_g178.py, before build_curated.py. Safe to run again: idempotent.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT
from t13_ar1_g176 import IG_NO_SINGLE_GRAPE_LIST, IG_RULE_BASE, SRCS_IG

# Each entry:
#   id, local, scope_label, location_label, year, reg_id, alt_label, try_list, aliases
AR_PACK3 = [
    # --- La Rioja (10) ---
    (
        'ar-arauco', 'Arauco', 'La Rioja', 'Arauco department, La Rioja',
        2002, 'INV Res. C.32/2002', None,
        [
            {'id': 'ar-la-rioja-argentina', 'why': 'Parent La Rioja Argentina province I.G.'},
            {'id': 'ar-castro-barros', 'why': 'Adjacent La Rioja department I.G.'},
            {'id': 'ar-san-blas-de-los-sauces', 'why': 'Adjacent La Rioja department I.G.'},
        ],
        ['Arauco', 'Arauco IG', 'Arauco La Rioja'],
    ),
    (
        'ar-castro-barros', 'Castro Barros', 'La Rioja', 'Castro Barros department, La Rioja',
        2002, 'INV Res. C.32/2002', None,
        [
            {'id': 'ar-la-rioja-argentina', 'why': 'Parent La Rioja Argentina province I.G.'},
            {'id': 'ar-arauco', 'why': 'Adjacent La Rioja department I.G.'},
            {'id': 'ar-sanagasta', 'why': 'Adjacent La Rioja department I.G.'},
        ],
        ['Castro Barros', 'Castro Barros IG', 'Castro Barros La Rioja'],
    ),
    (
        'ar-chilecito', 'Chilecito', 'La Rioja', 'Chilecito department, La Rioja',
        2002, 'INV Res. C.32/2002', None,
        [
            {'id': 'ar-la-rioja-argentina', 'why': 'Parent La Rioja Argentina province I.G.'},
            {'id': 'ar-valles-del-famatina', 'why': 'Encompassing La Rioja valley I.G.'},
            {'id': 'ar-famatina', 'why': 'Adjacent La Rioja department I.G.'},
        ],
        ['Chilecito', 'Chilecito IG', 'Chilecito La Rioja'],
    ),
    (
        'ar-felipe-varela', 'Felipe Varela', 'La Rioja', 'Coronel Felipe Varela department, La Rioja',
        2002, 'INV Res. C.32/2002', None,
        [
            {'id': 'ar-la-rioja-argentina', 'why': 'Parent La Rioja Argentina province I.G.'},
            {'id': 'ar-general-lamadrid', 'why': 'Adjacent western La Rioja department I.G.'},
            {'id': 'ar-chilecito', 'why': 'Adjacent La Rioja department I.G.'},
        ],
        ['Felipe Varela', 'Felipe Varela IG', 'Coronel Felipe Varela', 'Felipe Varela La Rioja'],
    ),
    (
        'ar-general-lamadrid', 'General Lamadrid', 'La Rioja', 'General Lamadrid department, La Rioja',
        2002, 'INV Res. C.32/2002', None,
        [
            {'id': 'ar-la-rioja-argentina', 'why': 'Parent La Rioja Argentina province I.G.'},
            {'id': 'ar-vinchina', 'why': 'Adjacent northwestern La Rioja department I.G.'},
            {'id': 'ar-felipe-varela', 'why': 'Adjacent western La Rioja department I.G.'},
        ],
        ['General Lamadrid', 'General Lamadrid IG', 'General Lamadrid La Rioja'],
    ),
    (
        'ar-san-blas-de-los-sauces', 'San Blas de los Sauces', 'La Rioja', 'San Blas de los Sauces department, La Rioja',
        2002, 'INV Res. C.32/2002', None,
        [
            {'id': 'ar-la-rioja-argentina', 'why': 'Parent La Rioja Argentina province I.G.'},
            {'id': 'ar-famatina', 'why': 'Adjacent La Rioja department I.G.'},
            {'id': 'ar-arauco', 'why': 'Adjacent La Rioja department I.G.'},
        ],
        ['San Blas de los Sauces', 'San Blas de los Sauces IG', 'San Blas de los Sauces La Rioja'],
    ),
    (
        'ar-sanagasta', 'Sanagasta', 'La Rioja', 'Sanagasta department, La Rioja',
        2002, 'INV Res. C.32/2002', None,
        [
            {'id': 'ar-la-rioja-argentina', 'why': 'Parent La Rioja Argentina province I.G.'},
            {'id': 'ar-huaco', 'why': 'Sub-departmental I.G. within Sanagasta'},
            {'id': 'ar-castro-barros', 'why': 'Adjacent La Rioja department I.G.'},
        ],
        ['Sanagasta', 'Sanagasta IG', 'Sanagasta La Rioja'],
    ),
    (
        'ar-vinchina', 'Vinchina', 'La Rioja', 'Vinchina department, La Rioja',
        2002, 'INV Res. C.32/2002', None,
        [
            {'id': 'ar-la-rioja-argentina', 'why': 'Parent La Rioja Argentina province I.G.'},
            {'id': 'ar-general-lamadrid', 'why': 'Adjacent western La Rioja department I.G.'},
            {'id': 'ar-famatina', 'why': 'Adjacent La Rioja department I.G.'},
        ],
        ['Vinchina', 'Vinchina IG', 'Vinchina La Rioja'],
    ),
    (
        'ar-valle-de-chanarmuyo', 'Valle de Chañarmuyo', 'Famatina, La Rioja', 'Famatina department, La Rioja',
        2014, 'INV Res. C.28/2014', None,
        [
            {'id': 'ar-famatina', 'why': 'Encompassing Famatina department I.G.'},
            {'id': 'ar-valles-del-famatina', 'why': 'Regional Famatina Valleys I.G.'},
            {'id': 'ar-la-rioja-argentina', 'why': 'Encompassing La Rioja Argentina province I.G.'},
        ],
        ['Valle de Chañarmuyo', 'Valle de Chanarmuyo', 'Chañarmuyo', 'Chanarmuyo', 'Valle de Chanarmuyo IG'],
    ),
    (
        'ar-valles-del-famatina', 'Valles del Famatina', 'La Rioja',
        'multi-locality viticultural valleys in La Rioja province',
        2004, 'INV Res. C.29/2004', 'Famatina Valleys',
        [
            {'id': 'ar-la-rioja-argentina', 'why': 'Encompassing La Rioja Argentina province I.G.'},
            {'id': 'ar-famatina', 'why': 'Core Famatina department I.G.'},
            {'id': 'ar-chilecito', 'why': 'Key Chilecito department I.G. in the valley'},
        ],
        ['Valles del Famatina', 'Valles del Famatina IG', 'Famatina Valleys', 'Famatina Valleys IG'],
    ),
    # --- Catamarca (5, all INV Res. C.32/2002) ---
    (
        'ar-catamarca', 'Catamarca', 'Catamarca', 'Catamarca province',
        2002, 'INV Res. C.32/2002', None,
        [
            {'id': 'ar-tinogasta', 'why': 'Western Catamarca department I.G.'},
            {'id': 'ar-santa-maria', 'why': 'Northern Catamarca department I.G.'},
            {'id': 'ar-valles-calchaquies', 'why': 'Interprovincial Calchaquíes Valleys I.G.'},
        ],
        ['Catamarca', 'Catamarca IG', 'Provincia de Catamarca'],
    ),
    (
        'ar-belen', 'Belén', 'Catamarca', 'Belén department, Catamarca',
        2002, 'INV Res. C.32/2002', None,
        [
            {'id': 'ar-catamarca', 'why': 'Parent Catamarca province I.G.'},
            {'id': 'ar-tinogasta', 'why': 'Adjacent Catamarca department I.G.'},
            {'id': 'ar-santa-maria', 'why': 'Adjacent Catamarca department I.G.'},
        ],
        ['Belén', 'Belen', 'Belén IG', 'Belen IG', 'Belen Catamarca'],
    ),
    (
        'ar-poman', 'Pomán', 'Catamarca', 'Pomán department, Catamarca',
        2002, 'INV Res. C.32/2002', None,
        [
            {'id': 'ar-catamarca', 'why': 'Parent Catamarca province I.G.'},
            {'id': 'ar-belen', 'why': 'Adjacent Catamarca department I.G.'},
            {'id': 'ar-tinogasta', 'why': 'Neighbouring Catamarca department I.G.'},
        ],
        ['Pomán', 'Poman', 'Pomán IG', 'Poman IG', 'Poman Catamarca'],
    ),
    (
        'ar-santa-maria', 'Santa María', 'Catamarca', 'Santa María department, Catamarca',
        2002, 'INV Res. C.32/2002', None,
        [
            {'id': 'ar-catamarca', 'why': 'Parent Catamarca province I.G.'},
            {'id': 'ar-valles-calchaquies', 'why': 'Interprovincial Calchaquíes Valleys I.G.'},
            {'id': 'ar-belen', 'why': 'Adjacent Catamarca department I.G.'},
        ],
        ['Santa María', 'Santa Maria', 'Santa María IG', 'Santa Maria IG', 'Santa Maria Catamarca'],
    ),
    (
        'ar-tinogasta', 'Tinogasta', 'Catamarca', 'Tinogasta department, Catamarca',
        2002, 'INV Res. C.32/2002', None,
        [
            {'id': 'ar-catamarca', 'why': 'Parent Catamarca province I.G.'},
            {'id': 'ar-belen', 'why': 'Adjacent Catamarca department I.G.'},
            {'id': 'ar-la-rioja-argentina', 'why': 'Neighbouring La Rioja province I.G. to the south'},
        ],
        ['Tinogasta', 'Tinogasta IG', 'Tinogasta Catamarca'],
    ),
    # --- Jujuy (3) ---
    (
        'ar-jujuy', 'Jujuy', 'Jujuy', 'Jujuy province',
        2002, 'INV Res. C.32/2002', None,
        [
            {'id': 'ar-quebrada-de-humahuaca', 'why': 'High-altitude Jujuy valley I.G.'},
            {'id': 'ar-valles-templados', 'why': 'Temperate Jujuy valley I.G.'},
            {'id': 'ar-salta', 'why': 'Neighbouring northern province I.G.'},
        ],
        ['Jujuy', 'Jujuy IG', 'Provincia de Jujuy'],
    ),
    (
        'ar-quebrada-de-humahuaca', 'Quebrada de Humahuaca', 'Jujuy', 'Quebrada de Humahuaca, Jujuy',
        2015, 'INV Res. C.39/2015', None,
        [
            {'id': 'ar-jujuy', 'why': 'Parent Jujuy province I.G.'},
            {'id': 'ar-valles-templados', 'why': 'Fellow Jujuy valley I.G.'},
            {'id': 'ar-salta', 'why': 'Neighbouring Salta province I.G.'},
        ],
        ['Quebrada de Humahuaca', 'Quebrada de Humahuaca IG', 'Humahuaca'],
    ),
    (
        'ar-valles-templados', 'Valles Templados', 'Jujuy', 'Valles Templados, Jujuy',
        2025, 'INV RESOL-2025-28-APN-INV#MEC', None,
        [
            {'id': 'ar-jujuy', 'why': 'Parent Jujuy province I.G.'},
            {'id': 'ar-quebrada-de-humahuaca', 'why': 'Fellow Jujuy valley I.G.'},
            {'id': 'ar-salta', 'why': 'Neighbouring Salta province I.G.'},
        ],
        ['Valles Templados', 'Valles Templados IG', 'Valles Templados Jujuy'],
    ),
    # --- Salta (3) ---
    (
        'ar-molinos', 'Molinos', 'Salta', 'Molinos department, Salta',
        2002, 'INV Res. C.32/2002', None,
        [
            {'id': 'ar-salta', 'why': 'Parent Salta province I.G.'},
            {'id': 'ar-cachi', 'why': 'Adjacent northern Salta Calchaquí department I.G.'},
            {'id': 'ar-san-carlos-salta', 'why': 'Adjacent southern Salta Calchaquí department I.G.'},
        ],
        ['Molinos', 'Molinos IG', 'Molinos Salta'],
    ),
    (
        'ar-san-carlos-salta', 'San Carlos', 'Salta', 'San Carlos department, Salta',
        2002, 'INV Res. C.32/2002', None,
        [
            {'id': 'ar-salta', 'why': 'Parent Salta province I.G.'},
            {'id': 'ar-valle-de-pucara-salta', 'why': 'Sub-departmental I.G. within San Carlos, Salta'},
            {'id': 'ar-cafayate', 'why': 'Adjacent Salta Calchaquí department I.G.'},
        ],
        ['San Carlos Salta', 'San Carlos IG Salta'],
    ),
    (
        'ar-valle-de-pucara-salta', 'Valle de Pucará - Salta', 'San Carlos, Salta', 'San Carlos department, Salta',
        2025, 'INV RESOL-2025-8-APN-INV#MEC', None,
        [
            {'id': 'ar-san-carlos-salta', 'why': 'Encompassing San Carlos (Salta) department I.G.'},
            {'id': 'ar-salta', 'why': 'Encompassing Salta province I.G.'},
            {'id': 'ar-valles-calchaquies', 'why': 'Interprovincial Calchaquíes Valleys I.G.'},
        ],
        ['Valle de Pucará - Salta', 'Valle de Pucara - Salta', 'Valle de Pucará', 'Valle de Pucara', 'Valle de Pucara IG'],
    ),
    # --- Tucumán & Interprovincial (3) ---
    (
        'ar-tucuman', 'Tucumán', 'Tucumán', 'Tucumán province',
        2002, 'INV Res. C.32/2002', None,
        [
            {'id': 'ar-tafi', 'why': 'Tafí department I.G. within Tucumán'},
            {'id': 'ar-valles-calchaquies', 'why': 'Interprovincial Calchaquíes Valleys I.G.'},
            {'id': 'ar-salta', 'why': 'Neighbouring Salta province I.G.'},
        ],
        ['Tucumán', 'Tucuman', 'Tucumán IG', 'Tucuman IG', 'Provincia de Tucuman'],
    ),
    (
        'ar-tafi', 'Tafí', 'Tucumán', 'Tafí del Valle department, Tucumán',
        2002, 'INV Res. C.32/2002', None,
        [
            {'id': 'ar-tucuman', 'why': 'Parent Tucumán province I.G.'},
            {'id': 'ar-valles-calchaquies', 'why': 'Interprovincial Calchaquíes Valleys I.G.'},
            {'id': 'ar-cafayate', 'why': 'Neighbouring Salta Calchaquí valley I.G.'},
        ],
        ['Tafí', 'Tafi', 'Tafí IG', 'Tafi IG', 'Tafi Tucuman'],
    ),
    (
        'ar-valles-calchaquies', 'Valles Calchaquíes', 'Interprovincial (Salta, Catamarca & Tucumán)',
        'interprovincial viticultural valleys spanning Salta, Catamarca and Tucumán',
        2002, 'INV Res. C.37/2002 (synonym Valle Calchaquí recognised by INV Res. C.16/2010)',
        'Valle Calchaquí / Calchaquíes Valleys',
        [
            {'id': 'ar-cafayate', 'why': 'Signature Salta Calchaquí valley I.G.'},
            {'id': 'ar-cachi', 'why': 'High-altitude northern Salta Calchaquí I.G.'},
            {'id': 'ar-tafi', 'why': 'Tucumán Calchaquí valley department I.G.'},
        ],
        ['Valles Calchaquíes', 'Valles Calchaquies', 'Valle Calchaquí', 'Valle Calchaqui', 'Calchaquíes Valleys', 'Calchaquies Valleys'],
    ),
]


def apply_regions_and_search():
    sp = ROOT / 'data/web/search.json'
    sj = json.loads(sp.read_text('utf8'))
    by_s = {(x['k'], x['id']): x for x in sj}

    for (rid, local, _scope, loc_label, yr, reg_id, alt_label, _trylist, aliases) in AR_PACK3:
        p = ROOT / f'data/regions/{rid}.json'
        d = json.loads(p.read_text('utf8'))
        alt_part = f' (also listed as {alt_label})' if alt_label else ''
        kd = [
            {'year': 1999, 'event': 'Ley 25.163 enacted establishing Argentina’s I.G. and D.O.C. system'},
            {'year': yr, 'event': f'Recognised as Indicación Geográfica (I.G.) by {reg_id}'},
        ]
        if rid == 'ar-valles-calchaquies':
            kd.append({'year': 2010, 'event': 'Synonym Valle Calchaquí formally recognised by INV Res. C.16/2010'})
        d['history'] = {
            'text': (
                f'{local}{alt_part} is a recognised Indicación Geográfica (I.G.) in {loc_label}, Argentina, '
                f'protected under Ley 25.163 and registered by the Instituto Nacional de Vitivinicultura (INV) '
                f'under {reg_id} ({yr}).'
            ),
            'key_dates': kd,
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
    print(f'{len(AR_PACK3)} North/Northwest AR I.G. regions updated')
