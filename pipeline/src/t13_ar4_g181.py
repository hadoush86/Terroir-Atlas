"""Tier 13, Argentina Pack 4 — Final 21 Argentina I.G.s (Patagonia, Córdoba, Cuyo,
San Luis, Buenos Aires & Entre Ríos), group 181 (31 Dec 2026): +21 curated guides
(2,022 curated total; ARGENTINA 122/122 100% COMPLETE).

Covers all 21 remaining uncurated Indicaciones Geográficas in the INV register
(Indicaciones Geográficas y Denominaciones de Origen reconocidas y protegidas de la
República Argentina, actualizado a septiembre 2025):
  Río Negro (5):
    - Alto Valle de Río Negro (INV Res. C.37/2002), Avellaneda, General Conesa,
      General Roca, Pichimahuida (all INV Res. C.32/2002)
  Neuquén (2, both INV Res. C.32/2002):
    - Añelo, Confluencia
  Chubut (3):
    - El Hoyo (Cushamen, Chubut; INV RESOL-2023-25-APN-INV#MEC),
      Sarmiento (Chubut; INV RESOL-2023-9-APN-INV#MEC),
      Trevelin (Futaleufú, Chubut; INV RESOL-2020-28-APN-INV#MAGYP)
  Córdoba (5):
    - Córdoba Argentina, Colón, Cruz del Eje, San Javier (all INV Res. C.32/2002),
      Colonia Caroya (Colón, Córdoba; INV Res. C.36/2004)
  Cuyo, San Luis, Buenos Aires & Entre Ríos (6):
    - Cuyo (interprovincial; INV Res. C.37/2002),
      San Luis (INV RESOL-2019-10-APN-INV#MPYT),
      Balcarce (Buenos Aires; INV RESOL-2022-11-APN-INV#MAGYP),
      Tandil (Buenos Aires; INV RESOL-2024-24-APN-INV#MEC),
      Villa Ventana (Buenos Aires; INV Res. C.46/2011),
      Victoria, Entre Ríos (INV RESOL-2021-5-APN-INV#MAGYP)

Sources (official only, accessed 2026-12-31):
  - Indicaciones Geográficas y Denominaciones de Origen reconocidas y protegidas de la
    República Argentina (listado completo, actualizado a septiembre 2025), INV
  - Ley 25.163: Normas generales para la designación y presentación de vinos y bebidas
    espirituosas de origen vínico de la Argentina, Congreso de la Nación Argentina
  - Resolución C.19/2012 — Procedimientos para la elaboración de vino con Indicación Geográfica, INV

Run after t13_ar3_g180.py, before build_curated.py. Safe to run again: idempotent.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT
from t13_ar1_g176 import IG_NO_SINGLE_GRAPE_LIST, IG_RULE_BASE, SRCS_IG

# Each entry:
#   id, local, scope_label, location_label, year, reg_id, alt_label, try_list, aliases
AR_PACK4 = [
    # --- Río Negro (5) ---
    (
        'ar-alto-valle-de-rio-negro', 'Alto Valle de Río Negro', 'Río Negro',
        'Upper Río Negro Valley, Río Negro province',
        2002, 'INV Res. C.37/2002', None,
        [
            {'id': 'ar-rio-negro', 'why': 'Parent Río Negro province I.G.'},
            {'id': 'ar-general-roca', 'why': 'Core Upper Río Negro Valley department I.G.'},
            {'id': 'ar-patagonia', 'why': 'Encompassing Patagonia interprovincial I.G.'},
        ],
        ['Alto Valle de Río Negro', 'Alto Valle de Rio Negro', 'Alto Valle de Río Negro IG', 'Upper Rio Negro Valley'],
    ),
    (
        'ar-avellaneda', 'Avellaneda', 'Río Negro', 'Avellaneda department, Río Negro',
        2002, 'INV Res. C.32/2002', None,
        [
            {'id': 'ar-rio-negro', 'why': 'Parent Río Negro province I.G.'},
            {'id': 'ar-general-roca', 'why': 'Upstream Río Negro department I.G.'},
            {'id': 'ar-pichimahuida', 'why': 'Adjacent Río Negro department I.G.'},
        ],
        ['Avellaneda', 'Avellaneda IG', 'Avellaneda Rio Negro'],
    ),
    (
        'ar-general-conesa', 'General Conesa', 'Río Negro', 'Conesa department, Río Negro',
        2002, 'INV Res. C.32/2002', None,
        [
            {'id': 'ar-rio-negro', 'why': 'Parent Río Negro province I.G.'},
            {'id': 'ar-avellaneda', 'why': 'Upstream Río Negro department I.G.'},
            {'id': 'ar-patagonia', 'why': 'Encompassing Patagonia interprovincial I.G.'},
        ],
        ['General Conesa', 'General Conesa IG', 'General Conesa Rio Negro'],
    ),
    (
        'ar-general-roca', 'General Roca', 'Río Negro', 'General Roca department, Río Negro',
        2002, 'INV Res. C.32/2002', None,
        [
            {'id': 'ar-rio-negro', 'why': 'Parent Río Negro province I.G.'},
            {'id': 'ar-alto-valle-de-rio-negro', 'why': 'Alto Valle de Río Negro valley I.G.'},
            {'id': 'ar-confluencia', 'why': 'Adjacent Neuquén department I.G.'},
        ],
        ['General Roca', 'General Roca IG', 'General Roca Rio Negro'],
    ),
    (
        'ar-pichimahuida', 'Pichimahuida', 'Río Negro', 'Pichi Mahuida department, Río Negro',
        2002, 'INV Res. C.32/2002', None,
        [
            {'id': 'ar-rio-negro', 'why': 'Parent Río Negro province I.G.'},
            {'id': 'ar-avellaneda', 'why': 'Adjacent Río Negro department I.G.'},
            {'id': 'ar-general-conesa', 'why': 'Adjacent Río Negro department I.G.'},
        ],
        ['Pichimahuida', 'Pichi Mahuida', 'Pichimahuida IG', 'Pichimahuida Rio Negro'],
    ),
    # --- Neuquén (2) ---
    (
        'ar-anelo', 'Añelo', 'Neuquén', 'Añelo department, Neuquén',
        2002, 'INV Res. C.32/2002', None,
        [
            {'id': 'ar-neuquen', 'why': 'Parent Neuquén province I.G.'},
            {'id': 'ar-confluencia', 'why': 'Adjacent Neuquén department I.G.'},
            {'id': 'ar-patagonia', 'why': 'Encompassing Patagonia interprovincial I.G.'},
        ],
        ['Añelo', 'Anelo', 'Añelo IG', 'Anelo IG', 'Anelo Neuquen'],
    ),
    (
        'ar-confluencia', 'Confluencia', 'Neuquén', 'Confluencia department, Neuquén',
        2002, 'INV Res. C.32/2002', None,
        [
            {'id': 'ar-neuquen', 'why': 'Parent Neuquén province I.G.'},
            {'id': 'ar-anelo', 'why': 'Adjacent Neuquén department I.G.'},
            {'id': 'ar-general-roca', 'why': 'Adjacent Río Negro department I.G.'},
        ],
        ['Confluencia', 'Confluencia IG', 'Confluencia Neuquen'],
    ),
    # --- Chubut (3) ---
    (
        'ar-el-hoyo', 'El Hoyo', 'Cushamen, Chubut', 'Cushamen department, Chubut',
        2023, 'INV RESOL-2023-25-APN-INV#MEC', None,
        [
            {'id': 'ar-patagonia', 'why': 'Encompassing Patagonia interprovincial I.G.'},
            {'id': 'ar-trevelin', 'why': 'Fellow Andean Chubut I.G.'},
            {'id': 'ar-sarmiento-chubut', 'why': 'Fellow Chubut I.G.'},
        ],
        ['El Hoyo', 'El Hoyo IG', 'El Hoyo Chubut', 'El Hoyo Patagonia'],
    ),
    (
        'ar-sarmiento-chubut', 'Sarmiento', 'Chubut', 'Sarmiento department, Chubut',
        2023, 'INV RESOL-2023-9-APN-INV#MEC', None,
        [
            {'id': 'ar-patagonia', 'why': 'Encompassing Patagonia interprovincial I.G.'},
            {'id': 'ar-trevelin', 'why': 'Fellow Chubut I.G.'},
            {'id': 'ar-el-hoyo', 'why': 'Fellow Chubut I.G.'},
        ],
        ['Sarmiento Chubut', 'Sarmiento IG Chubut'],
    ),
    (
        'ar-trevelin', 'Trevelin', 'Futaleufú, Chubut', 'Futaleufú department, Chubut',
        2020, 'INV RESOL-2020-28-APN-INV#MAGYP', None,
        [
            {'id': 'ar-patagonia', 'why': 'Encompassing Patagonia interprovincial I.G.'},
            {'id': 'ar-el-hoyo', 'why': 'Fellow Andean Chubut I.G.'},
            {'id': 'ar-sarmiento-chubut', 'why': 'Fellow Chubut I.G.'},
        ],
        ['Trevelin', 'Trevelin IG', 'Trevelin Chubut', 'Trevelin Patagonia'],
    ),
    # --- Córdoba (5) ---
    (
        'ar-cordoba-argentina', 'Córdoba Argentina', 'Córdoba', 'Córdoba province',
        2002, 'INV Res. C.32/2002', None,
        [
            {'id': 'ar-colonia-caroya', 'why': 'Historic Córdoba sub-departmental I.G.'},
            {'id': 'ar-colon', 'why': 'Colón department I.G. in Córdoba'},
            {'id': 'ar-san-javier', 'why': 'Traslasierra Córdoba department I.G.'},
        ],
        ['Córdoba Argentina', 'Cordoba Argentina', 'Córdoba Argentina IG', 'Cordoba Argentina IG'],
    ),
    (
        'ar-colon', 'Colón', 'Córdoba', 'Colón department, Córdoba',
        2002, 'INV Res. C.32/2002', None,
        [
            {'id': 'ar-cordoba-argentina', 'why': 'Parent Córdoba Argentina province I.G.'},
            {'id': 'ar-colonia-caroya', 'why': 'Sub-departmental I.G. within Colón, Córdoba'},
            {'id': 'ar-cruz-del-eje', 'why': 'Fellow Córdoba department I.G.'},
        ],
        ['Colón', 'Colon', 'Colón IG', 'Colon Cordoba'],
    ),
    (
        'ar-cruz-del-eje', 'Cruz del Eje', 'Córdoba', 'Cruz del Eje department, Córdoba',
        2002, 'INV Res. C.32/2002', None,
        [
            {'id': 'ar-cordoba-argentina', 'why': 'Parent Córdoba Argentina province I.G.'},
            {'id': 'ar-colon', 'why': 'Fellow Córdoba department I.G.'},
            {'id': 'ar-san-javier', 'why': 'Fellow Córdoba department I.G.'},
        ],
        ['Cruz del Eje', 'Cruz del Eje IG', 'Cruz del Eje Cordoba'],
    ),
    (
        'ar-san-javier', 'San Javier', 'Córdoba', 'San Javier department, Córdoba',
        2002, 'INV Res. C.32/2002', None,
        [
            {'id': 'ar-cordoba-argentina', 'why': 'Parent Córdoba Argentina province I.G.'},
            {'id': 'ar-san-luis', 'why': 'Neighbouring San Luis province I.G.'},
            {'id': 'ar-cruz-del-eje', 'why': 'Fellow Córdoba department I.G.'},
        ],
        ['San Javier', 'San Javier IG', 'San Javier Cordoba'],
    ),
    (
        'ar-colonia-caroya', 'Colonia Caroya', 'Colón, Córdoba', 'Colón department, Córdoba',
        2004, 'INV Res. C.36/2004', None,
        [
            {'id': 'ar-colon', 'why': 'Encompassing Colón (Córdoba) department I.G.'},
            {'id': 'ar-cordoba-argentina', 'why': 'Encompassing Córdoba Argentina province I.G.'},
            {'id': 'ar-cruz-del-eje', 'why': 'Fellow Córdoba department I.G.'},
        ],
        ['Colonia Caroya', 'Colonia Caroya IG', 'Colonia Caroya Cordoba'],
    ),
    # --- Cuyo, San Luis, Buenos Aires & Entre Ríos (6) ---
    (
        'ar-cuyo', 'Cuyo', 'Interprovincial (Mendoza, San Juan & San Luis)',
        'interprovincial Cuyo viticultural region (Mendoza, San Juan and San Luis)',
        2002, 'INV Res. C.37/2002', None,
        [
            {'id': 'ar-mendoza', 'why': 'Core Cuyo province I.G.'},
            {'id': 'ar-san-juan', 'why': 'Core Cuyo province I.G.'},
            {'id': 'ar-san-luis', 'why': 'Eastern Cuyo province I.G.'},
        ],
        ['Cuyo', 'Cuyo IG', 'Región de Cuyo', 'Region de Cuyo'],
    ),
    (
        'ar-san-luis', 'San Luis', 'San Luis', 'San Luis province',
        2019, 'INV RESOL-2019-10-APN-INV#MPYT', None,
        [
            {'id': 'ar-cuyo', 'why': 'Encompassing Cuyo interprovincial I.G.'},
            {'id': 'ar-mendoza', 'why': 'Neighbouring Cuyo province I.G.'},
            {'id': 'ar-cordoba-argentina', 'why': 'Neighbouring Córdoba province I.G.'},
        ],
        ['San Luis', 'San Luis IG', 'Provincia de San Luis'],
    ),
    (
        'ar-balcarce', 'Balcarce', 'Buenos Aires', 'Balcarce partido, Buenos Aires province',
        2022, 'INV RESOL-2022-11-APN-INV#MAGYP', None,
        [
            {'id': 'ar-chapadmalal', 'why': 'Nearby coastal Buenos Aires I.G.'},
            {'id': 'ar-tandil', 'why': 'Neighbouring Sierras de Tandilia Buenos Aires I.G.'},
            {'id': 'ar-villa-ventana', 'why': 'Fellow Buenos Aires province I.G.'},
        ],
        ['Balcarce', 'Balcarce IG', 'Balcarce Buenos Aires'],
    ),
    (
        'ar-tandil', 'Tandil', 'Buenos Aires', 'Tandil partido, Buenos Aires province',
        2024, 'INV RESOL-2024-24-APN-INV#MEC', None,
        [
            {'id': 'ar-balcarce', 'why': 'Neighbouring Buenos Aires province I.G.'},
            {'id': 'ar-chapadmalal', 'why': 'Fellow Buenos Aires province I.G.'},
            {'id': 'ar-villa-ventana', 'why': 'Fellow Buenos Aires province I.G.'},
        ],
        ['Tandil', 'Tandil IG', 'Tandil Buenos Aires'],
    ),
    (
        'ar-villa-ventana', 'Villa Ventana', 'Buenos Aires', 'Tornquist partido (Sierra de la Ventana), Buenos Aires province',
        2011, 'INV Res. C.46/2011', None,
        [
            {'id': 'ar-tandil', 'why': 'Fellow Buenos Aires province I.G.'},
            {'id': 'ar-balcarce', 'why': 'Fellow Buenos Aires province I.G.'},
            {'id': 'ar-chapadmalal', 'why': 'Fellow Buenos Aires province I.G.'},
        ],
        ['Villa Ventana', 'Villa Ventana IG', 'Villa Ventana Buenos Aires'],
    ),
    (
        'ar-victoria-entre-rios', 'Victoria, Entre Ríos', 'Victoria, Entre Ríos',
        'Victoria department, Entre Ríos province',
        2021, 'INV RESOL-2021-5-APN-INV#MAGYP', None,
        [
            {'id': 'ar-cordoba-argentina', 'why': 'Central Argentina province I.G.'},
            {'id': 'ar-tandil', 'why': 'Eastern Argentina (Buenos Aires) I.G.'},
            {'id': 'ar-balcarce', 'why': 'Eastern Argentina (Buenos Aires) I.G.'},
        ],
        ['Victoria, Entre Ríos', 'Victoria Entre Rios', 'Victoria Entre Ríos IG', 'Victoria Entre Rios IG'],
    ),
]


def apply_regions_and_search():
    sp = ROOT / 'data/web/search.json'
    sj = json.loads(sp.read_text('utf8'))
    by_s = {(x['k'], x['id']): x for x in sj}

    for (rid, local, _scope, loc_label, yr, reg_id, alt_label, _trylist, aliases) in AR_PACK4:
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
    print(f'{len(AR_PACK4)} Patagonia, Córdoba & Rest AR I.G. regions updated')
