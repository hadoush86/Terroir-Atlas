"""Tier 13, Argentina Pack 1 — All 31 remaining Mendoza I.G.s & Luján de Cuyo D.O.C.,
group 176 (31 Dec 2026): +31 curated guides (1,951 curated total; MENDOZA 100% COMPLETE).

Covers all 31 remaining uncurated Mendoza geographical designations in the INV register
(Indicaciones Geográficas y Denominaciones de Origen reconocidas y protegidas de la
República Argentina, actualizado a septiembre 2025):
  Denominación de Origen Controlada (1):
    - Luján de Cuyo D.O.C. (INV Res. C.15/2005)
  Mendoza departmental I.G.s (13, all INV Res. C.32/2002):
    - General Alvear, Godoy Cruz, Guaymallén, Junín, La Paz, Las Heras, Lavalle (Desierto de Lavalle),
      Maipú, Rivadavia (Mendoza), San Carlos (Mendoza), San Martín (Mendoza), Santa Rosa, Tunuyán
  Inter-departmental Mendoza I.G. (1):
    - Distrito Medrano (Rivadavia y Junín, Mendoza; INV Res. C.29/2014)
  Sub-departmental Mendoza I.G.s (16):
    - Luján de Cuyo (4): Agrelo (2005), Alto Agrelo (2025), Las Compuertas (2007), Vistalba (2022)
    - Maipú (4): Barrancas (2005), El Paraíso (2007), Lunlunta (2005), Russel (2005)
    - San Carlos (3): Cordón el Cepillo (2022), La Consulta (2014), Pampa el Cepillo (2019)
    - Tunuyán (2): San Pablo (2019), Vista Flores (2012)
    - Tupungato (1): El Peral (2022)
    - Las Heras (1): Canota - Valle de Canota (2020)
    - Rivadavia (1): Reducción (2020)

Sources (official only, accessed 2026-12-31):
  - Indicaciones Geográficas y Denominaciones de Origen reconocidas y protegidas de la
    República Argentina (listado completo, actualizado a septiembre 2025), INV
  - Ley 25.163: Normas generales para la designación y presentación de vinos y bebidas
    espirituosas de origen vínico de la Argentina, Congreso de la Nación Argentina (InfoLEG)
  - Resolución C.19/2012 — Procedimientos para la elaboración de vino con Indicación Geográfica, INV
  - Resolución C.15/2005 — Denominación de Origen Controlada (D.O.C.) Luján de Cuyo, INV

Run after t13_za6_g175.py, before build_curated.py. Safe to run again: idempotent.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT

ACC = '2026-12-31'

AR_INV_LIST = {
    'url': 'https://www.argentina.gob.ar/sites/default/files/2022/04/i.g._y_d.o.c._de_la_republica_argentina.pdf',
    'title': 'Indicaciones Geográficas y Denominaciones de Origen reconocidas y protegidas de la República Argentina (listado completo, actualizado a septiembre 2025)',
    'publisher': 'Instituto Nacional de Vitivinicultura (INV), Departamento de Protección del Origen',
    'accessed': ACC,
    'tier': 'official',
}
AR_LEY_25163 = {
    'url': 'https://www.argentina.gob.ar/normativa/nacional/norma-60510/texto',
    'title': 'Ley 25.163 — Normas generales para la designación y presentación de vinos y bebidas espirituosas de origen vínico de la Argentina (in Spanish)',
    'publisher': 'Congreso de la Nación Argentina (InfoLEG)',
    'accessed': ACC,
    'tier': 'official',
}
AR_RES_19_2012 = {
    'url': 'https://www.argentina.gob.ar/normativa/nacional/norma-196985/texto',
    'title': 'Resolución C.19/2012 — Procedimientos para la elaboración de vino con Indicación Geográfica (in Spanish)',
    'publisher': 'Instituto Nacional de Vitivinicultura (INV)',
    'accessed': ACC,
    'tier': 'official',
}
AR_RES_15_2005 = {
    'url': 'https://www.argentina.gob.ar/normativa/nacional/norma-108306/texto',
    'title': 'Resolución C.15/2005 — Denominación de Origen Controlada (D.O.C.) Luján de Cuyo (in Spanish)',
    'publisher': 'Instituto Nacional de Vitivinicultura (INV)',
    'accessed': ACC,
    'tier': 'official',
}

SRCS_IG = [AR_INV_LIST, AR_LEY_25163, AR_RES_19_2012]
SRCS_DOC_LUJAN = [AR_RES_15_2005, AR_INV_LIST, AR_LEY_25163]

IG_RULE_BASE = (
    'Under Argentina’s Ley 25.163 (Articles 4–6, implemented by Decreto 57/2004 and INV Resolución C.19/2012), '
    'an Indicación Geográfica (I.G.) is reserved for quality wines made from Vitis vinifera L. grapes wholly '
    'produced and harvested in the delimited area, with both vineyards and wineries holding INV registration '
    'and right of use; blending wines from different I.G.s forfeits the individual I.G. names, though the wine '
    'may carry a larger encompassing I.G.'
)
IG_NO_SINGLE_GRAPE_LIST = (
    'Argentine Ley 25.163 sets no exclusive grape list per individual Indicación Geográfica (I.G.); wines must '
    'be made from Vitis vinifera L. grapes wholly produced and harvested within the delimited area under '
    'Instituto Nacional de Vitivinicultura (INV) quality regulations.'
)
DOC_RULE_BASE = (
    'Under Argentina’s Ley 25.163 (Articles 13–21), a Denominación de Origen Controlada (D.O.C.) is reserved '
    'for superior-quality wines from selected Vitis vinifera L. varieties whose grapes, elaboration, ageing and '
    'bottling all take place within the delimited production area, governed by a Consejo de Promoción under its '
    'approved internal regulation (Ley 25.163, Articles 18–21).'
)

# Each entry:
#   id, local, level, scope_label, location_label, year, reg_id, extra_note, try_list, aliases
AR_PACK1 = [
    # --- Denominación de Origen Controlada (1) ---
    (
        'ar-lujan-de-cuyo-doc', 'Luján de Cuyo', 'D.O.C.', 'Mendoza',
        'Luján de Cuyo delimited production area, Mendoza', 2005, 'INV Res. C.15/2005',
        'Right of use granted to the Consejo Denominación de Origen Luján de Cuyo (sanctioned 1 July 2005, published in the Boletín Oficial 27 July 2005); one of Argentina’s two registered D.O.C.s alongside San Rafael D.O.C.',
        [
            {'id': 'ar-lujan-de-cuyo', 'why': 'Overlapping Luján de Cuyo Indicación Geográfica (I.G., 2002)'},
            {'id': 'ar-san-rafael-doc', 'why': 'Argentina’s other registered Controlled Designation of Origin (D.O.C.)'},
            {'id': 'ar-mendoza', 'why': 'Encompassing Mendoza province'},
        ],
        ['Luján de Cuyo D.O.C.', 'Luján de Cuyo DOC', 'DOC Luján de Cuyo', 'Lujan de Cuyo DOC'],
    ),
    # --- Mendoza departmental I.G.s (13, all 2002) ---
    (
        'ar-general-alvear', 'General Alvear', 'I.G.', 'Mendoza',
        'General Alvear department, Mendoza', 2002, 'INV Res. C.32/2002', None,
        [
            {'id': 'ar-mendoza', 'why': 'Parent Mendoza province I.G.'},
            {'id': 'ar-san-rafael', 'why': 'Neighbouring southern Mendoza I.G.'},
            {'id': 'ar-san-rafael-doc', 'why': 'Southern Mendoza D.O.C.'},
        ],
        ['General Alvear', 'General Alvear IG', 'General Alvear Mendoza'],
    ),
    (
        'ar-godoy-cruz', 'Godoy Cruz', 'I.G.', 'Mendoza',
        'Godoy Cruz department, Mendoza', 2002, 'INV Res. C.32/2002', None,
        [
            {'id': 'ar-mendoza', 'why': 'Parent Mendoza province I.G.'},
            {'id': 'ar-lujan-de-cuyo', 'why': 'Adjacent Mendoza department I.G. to the south'},
            {'id': 'ar-maipu', 'why': 'Adjacent Mendoza department I.G. to the east'},
        ],
        ['Godoy Cruz', 'Godoy Cruz IG', 'Godoy Cruz Mendoza'],
    ),
    (
        'ar-guaymallen', 'Guaymallén', 'I.G.', 'Mendoza',
        'Guaymallén department, Mendoza', 2002, 'INV Res. C.32/2002', None,
        [
            {'id': 'ar-mendoza', 'why': 'Parent Mendoza province I.G.'},
            {'id': 'ar-maipu', 'why': 'Adjacent Mendoza department I.G. to the south'},
            {'id': 'ar-las-heras', 'why': 'Adjacent Mendoza department I.G. to the north'},
        ],
        ['Guaymallén', 'Guaymallen', 'Guaymallén IG', 'Guaymallen IG'],
    ),
    (
        'ar-junin', 'Junín', 'I.G.', 'Mendoza',
        'Junín department, Mendoza', 2002, 'INV Res. C.32/2002', None,
        [
            {'id': 'ar-mendoza', 'why': 'Parent Mendoza province I.G.'},
            {'id': 'ar-distrito-medrano', 'why': 'Inter-departmental I.G. spanning Rivadavia and Junín'},
            {'id': 'ar-rivadavia-mendoza', 'why': 'Adjacent eastern Mendoza department I.G.'},
        ],
        ['Junín', 'Junin', 'Junín IG', 'Junin Mendoza'],
    ),
    (
        'ar-la-paz', 'La Paz', 'I.G.', 'Mendoza',
        'La Paz department, Mendoza', 2002, 'INV Res. C.32/2002', None,
        [
            {'id': 'ar-mendoza', 'why': 'Parent Mendoza province I.G.'},
            {'id': 'ar-santa-rosa', 'why': 'Adjacent eastern Mendoza department I.G.'},
            {'id': 'ar-san-martin-mendoza', 'why': 'Fellow eastern Mendoza department I.G.'},
        ],
        ['La Paz', 'La Paz IG', 'La Paz Mendoza'],
    ),
    (
        'ar-las-heras', 'Las Heras', 'I.G.', 'Mendoza',
        'Las Heras department, Mendoza', 2002, 'INV Res. C.32/2002', None,
        [
            {'id': 'ar-mendoza', 'why': 'Parent Mendoza province I.G.'},
            {'id': 'ar-canota-valle-de-canota', 'why': 'Sub-departmental I.G. within Las Heras'},
            {'id': 'ar-lavalle', 'why': 'Adjacent northern Mendoza department I.G.'},
        ],
        ['Las Heras', 'Las Heras IG', 'Las Heras Mendoza'],
    ),
    (
        'ar-lavalle', 'Lavalle', 'I.G.', 'Mendoza',
        'Lavalle department, Mendoza', 2002, 'INV Res. C.32/2002',
        'INV Resolución C.06/2009 officially recognises the synonymy between “Lavalle” and “Desierto de Lavalle”.',
        [
            {'id': 'ar-mendoza', 'why': 'Parent Mendoza province I.G.'},
            {'id': 'ar-las-heras', 'why': 'Adjacent northern Mendoza department I.G.'},
            {'id': 'ar-san-martin-mendoza', 'why': 'Adjacent Mendoza department I.G. to the south'},
        ],
        ['Lavalle', 'Lavalle IG', 'Desierto de Lavalle', 'Desierto de Lavalle IG'],
    ),
    (
        'ar-maipu', 'Maipú', 'I.G.', 'Mendoza',
        'Maipú department, Mendoza', 2002, 'INV Res. C.32/2002', None,
        [
            {'id': 'ar-mendoza', 'why': 'Parent Mendoza province I.G.'},
            {'id': 'ar-barrancas', 'why': 'Sub-departmental I.G. within Maipú'},
            {'id': 'ar-lunlunta', 'why': 'Sub-departmental I.G. within Maipú'},
        ],
        ['Maipú', 'Maipu', 'Maipú IG', 'Maipu IG', 'Maipu Mendoza'],
    ),
    (
        'ar-rivadavia-mendoza', 'Rivadavia', 'I.G.', 'Mendoza',
        'Rivadavia department, Mendoza', 2002, 'INV Res. C.32/2002', None,
        [
            {'id': 'ar-mendoza', 'why': 'Parent Mendoza province I.G.'},
            {'id': 'ar-reduccion', 'why': 'Sub-departmental I.G. within Rivadavia'},
            {'id': 'ar-distrito-medrano', 'why': 'Inter-departmental I.G. spanning Rivadavia and Junín'},
        ],
        ['Rivadavia', 'Rivadavia Mendoza', 'Rivadavia Mendoza IG', 'Rivadavia IG'],
    ),
    (
        'ar-san-carlos-mendoza', 'San Carlos', 'I.G.', 'Mendoza',
        'San Carlos department, Mendoza', 2002, 'INV Res. C.32/2002', None,
        [
            {'id': 'ar-mendoza', 'why': 'Parent Mendoza province I.G.'},
            {'id': 'ar-paraje-altamira', 'why': 'Sub-departmental I.G. within San Carlos'},
            {'id': 'ar-la-consulta', 'why': 'Sub-departmental I.G. within San Carlos'},
        ],
        ['San Carlos', 'San Carlos Mendoza', 'San Carlos Mendoza IG', 'San Carlos IG'],
    ),
    (
        'ar-san-martin-mendoza', 'San Martín', 'I.G.', 'Mendoza',
        'San Martín department, Mendoza', 2002, 'INV Res. C.32/2002', None,
        [
            {'id': 'ar-mendoza', 'why': 'Parent Mendoza province I.G.'},
            {'id': 'ar-junin', 'why': 'Adjacent eastern Mendoza department I.G.'},
            {'id': 'ar-santa-rosa', 'why': 'Adjacent eastern Mendoza department I.G.'},
        ],
        ['San Martín', 'San Martin', 'San Martín Mendoza', 'San Martin Mendoza', 'San Martin Mendoza IG'],
    ),
    (
        'ar-santa-rosa', 'Santa Rosa', 'I.G.', 'Mendoza',
        'Santa Rosa department, Mendoza', 2002, 'INV Res. C.32/2002', None,
        [
            {'id': 'ar-mendoza', 'why': 'Parent Mendoza province I.G.'},
            {'id': 'ar-san-martin-mendoza', 'why': 'Adjacent eastern Mendoza department I.G.'},
            {'id': 'ar-la-paz', 'why': 'Adjacent eastern Mendoza department I.G.'},
        ],
        ['Santa Rosa', 'Santa Rosa IG', 'Santa Rosa Mendoza'],
    ),
    (
        'ar-tunuyan', 'Tunuyán', 'I.G.', 'Mendoza',
        'Tunuyán department, Mendoza', 2002, 'INV Res. C.32/2002', None,
        [
            {'id': 'ar-valle-de-uco', 'why': 'Overarching Uco Valley Mendoza I.G.'},
            {'id': 'ar-los-chacayes', 'why': 'Sub-departmental I.G. within Tunuyán'},
            {'id': 'ar-vista-flores', 'why': 'Sub-departmental I.G. within Tunuyán'},
        ],
        ['Tunuyán', 'Tunuyan', 'Tunuyán IG', 'Tunuyan IG', 'Tunuyan Mendoza'],
    ),
    # --- Inter-departmental Mendoza I.G. (1) ---
    (
        'ar-distrito-medrano', 'Distrito Medrano', 'I.G.', 'Mendoza',
        'Rivadavia and Junín departments, Mendoza', 2014, 'INV Res. C.29/2014', None,
        [
            {'id': 'ar-rivadavia-mendoza', 'why': 'One of the two Mendoza departments spanning Distrito Medrano'},
            {'id': 'ar-junin', 'why': 'The other Mendoza department spanning Distrito Medrano'},
            {'id': 'ar-mendoza', 'why': 'Encompassing Mendoza province I.G.'},
        ],
        ['Distrito Medrano', 'Distrito Medrano IG', 'Medrano', 'Medrano IG'],
    ),
    # --- Luján de Cuyo sub-departmental I.G.s (4) ---
    (
        'ar-agrelo', 'Agrelo', 'I.G.', 'Luján de Cuyo, Mendoza',
        'Luján de Cuyo department, Mendoza', 2005, 'INV Res. C.21/2005', None,
        [
            {'id': 'ar-lujan-de-cuyo', 'why': 'Encompassing Luján de Cuyo I.G.'},
            {'id': 'ar-alto-agrelo', 'why': 'Neighbouring Luján de Cuyo sub-area I.G.'},
            {'id': 'ar-las-compuertas', 'why': 'Fellow Luján de Cuyo sub-area I.G.'},
        ],
        ['Agrelo', 'Agrelo IG', 'Agrelo Mendoza'],
    ),
    (
        'ar-alto-agrelo', 'Alto Agrelo', 'I.G.', 'Luján de Cuyo, Mendoza',
        'Luján de Cuyo department, Mendoza', 2025, 'INV RESOL-2025-27-APN-INV#MEC', None,
        [
            {'id': 'ar-lujan-de-cuyo', 'why': 'Encompassing Luján de Cuyo I.G.'},
            {'id': 'ar-agrelo', 'why': 'Adjacent Luján de Cuyo sub-area I.G.'},
            {'id': 'ar-vistalba', 'why': 'Fellow Luján de Cuyo sub-area I.G.'},
        ],
        ['Alto Agrelo', 'Alto Agrelo IG', 'Alto Agrelo Mendoza'],
    ),
    (
        'ar-las-compuertas', 'Las Compuertas', 'I.G.', 'Luján de Cuyo, Mendoza',
        'Luján de Cuyo department, Mendoza', 2007, 'INV Res. C.30/2007', None,
        [
            {'id': 'ar-lujan-de-cuyo', 'why': 'Encompassing Luján de Cuyo I.G.'},
            {'id': 'ar-vistalba', 'why': 'Fellow Luján de Cuyo sub-area I.G.'},
            {'id': 'ar-agrelo', 'why': 'Fellow Luján de Cuyo sub-area I.G.'},
        ],
        ['Las Compuertas', 'Las Compuertas IG', 'Las Compuertas Mendoza'],
    ),
    (
        'ar-vistalba', 'Vistalba', 'I.G.', 'Luján de Cuyo, Mendoza',
        'Luján de Cuyo department, Mendoza', 2022, 'INV RESOL-2022-12-APN-INV#MAGYP', None,
        [
            {'id': 'ar-lujan-de-cuyo', 'why': 'Encompassing Luján de Cuyo I.G.'},
            {'id': 'ar-las-compuertas', 'why': 'Fellow Luján de Cuyo sub-area I.G.'},
            {'id': 'ar-agrelo', 'why': 'Fellow Luján de Cuyo sub-area I.G.'},
        ],
        ['Vistalba', 'Vistalba IG', 'Vistalba Mendoza'],
    ),
    # --- Maipú sub-departmental I.G.s (4) ---
    (
        'ar-barrancas', 'Barrancas', 'I.G.', 'Maipú, Mendoza',
        'Maipú department, Mendoza', 2005, 'INV Res. C.22/2005', None,
        [
            {'id': 'ar-maipu', 'why': 'Encompassing Maipú department I.G.'},
            {'id': 'ar-lunlunta', 'why': 'Fellow Maipú sub-area I.G.'},
            {'id': 'ar-russel', 'why': 'Fellow Maipú sub-area I.G.'},
        ],
        ['Barrancas', 'Barrancas IG', 'Barrancas Maipu', 'Barrancas Mendoza'],
    ),
    (
        'ar-el-paraiso', 'El Paraíso', 'I.G.', 'Maipú, Mendoza',
        'Maipú department, Mendoza', 2007, 'INV Res. C.28/2007', None,
        [
            {'id': 'ar-maipu', 'why': 'Encompassing Maipú department I.G.'},
            {'id': 'ar-barrancas', 'why': 'Fellow Maipú sub-area I.G.'},
            {'id': 'ar-lunlunta', 'why': 'Fellow Maipú sub-area I.G.'},
        ],
        ['El Paraíso', 'El Paraiso', 'El Paraíso IG', 'El Paraiso IG'],
    ),
    (
        'ar-lunlunta', 'Lunlunta', 'I.G.', 'Maipú, Mendoza',
        'Maipú department, Mendoza', 2005, 'INV Res. C.04/2005', None,
        [
            {'id': 'ar-maipu', 'why': 'Encompassing Maipú department I.G.'},
            {'id': 'ar-barrancas', 'why': 'Fellow Maipú sub-area I.G.'},
            {'id': 'ar-russel', 'why': 'Fellow Maipú sub-area I.G.'},
        ],
        ['Lunlunta', 'Lunlunta IG', 'Lunlunta Maipu', 'Lunlunta Mendoza'],
    ),
    (
        'ar-russel', 'Russel', 'I.G.', 'Maipú, Mendoza',
        'Maipú department, Mendoza', 2005, 'INV Res. C.05/2005', None,
        [
            {'id': 'ar-maipu', 'why': 'Encompassing Maipú department I.G.'},
            {'id': 'ar-lunlunta', 'why': 'Fellow Maipú sub-area I.G.'},
            {'id': 'ar-barrancas', 'why': 'Fellow Maipú sub-area I.G.'},
        ],
        ['Russel', 'Russel IG', 'Russel Maipu', 'Russel Mendoza'],
    ),
    # --- San Carlos sub-departmental I.G.s (3) ---
    (
        'ar-cordon-el-cepillo', 'Cordón el Cepillo', 'I.G.', 'San Carlos, Mendoza',
        'San Carlos department, Mendoza', 2022, 'INV RESOL-2022-7-APN-INV#MEC', None,
        [
            {'id': 'ar-san-carlos-mendoza', 'why': 'Encompassing San Carlos department I.G.'},
            {'id': 'ar-pampa-el-cepillo', 'why': 'Adjacent San Carlos sub-area I.G.'},
            {'id': 'ar-paraje-altamira', 'why': 'Fellow San Carlos sub-area I.G.'},
        ],
        ['Cordón el Cepillo', 'Cordon el Cepillo', 'Cordón el Cepillo IG', 'Cordon el Cepillo IG'],
    ),
    (
        'ar-la-consulta', 'La Consulta', 'I.G.', 'San Carlos, Mendoza',
        'San Carlos department, Mendoza', 2014, 'INV Res. C.19/2014', None,
        [
            {'id': 'ar-san-carlos-mendoza', 'why': 'Encompassing San Carlos department I.G.'},
            {'id': 'ar-paraje-altamira', 'why': 'Fellow San Carlos sub-area I.G.'},
            {'id': 'ar-valle-de-uco', 'why': 'Overarching Uco Valley I.G.'},
        ],
        ['La Consulta', 'La Consulta IG', 'La Consulta Mendoza'],
    ),
    (
        'ar-pampa-el-cepillo', 'Pampa el Cepillo', 'I.G.', 'San Carlos, Mendoza',
        'San Carlos department, Mendoza', 2019, 'INV RESOL-2019-1-APN-INV#MAGYP', None,
        [
            {'id': 'ar-san-carlos-mendoza', 'why': 'Encompassing San Carlos department I.G.'},
            {'id': 'ar-cordon-el-cepillo', 'why': 'Adjacent San Carlos sub-area I.G.'},
            {'id': 'ar-la-consulta', 'why': 'Fellow San Carlos sub-area I.G.'},
        ],
        ['Pampa el Cepillo', 'Pampa el Cepillo IG', 'Pampa el Cepillo Mendoza'],
    ),
    # --- Tunuyán sub-departmental I.G.s (2) ---
    (
        'ar-san-pablo', 'San Pablo', 'I.G.', 'Tunuyán, Mendoza',
        'Tunuyán department, Mendoza', 2019, 'INV RESOL-2019-10-APN-INV#MAGYP', None,
        [
            {'id': 'ar-tunuyan', 'why': 'Encompassing Tunuyán department I.G.'},
            {'id': 'ar-los-chacayes', 'why': 'Fellow Tunuyán sub-area I.G.'},
            {'id': 'ar-valle-de-uco', 'why': 'Overarching Uco Valley I.G.'},
        ],
        ['San Pablo', 'San Pablo IG', 'San Pablo Tunuyan', 'San Pablo Mendoza'],
    ),
    (
        'ar-vista-flores', 'Vista Flores', 'I.G.', 'Tunuyán, Mendoza',
        'Tunuyán department, Mendoza', 2012, 'INV Res. C.11/2012', None,
        [
            {'id': 'ar-tunuyan', 'why': 'Encompassing Tunuyán department I.G.'},
            {'id': 'ar-los-chacayes', 'why': 'Fellow Tunuyán sub-area I.G.'},
            {'id': 'ar-san-pablo', 'why': 'Fellow Tunuyán sub-area I.G.'},
        ],
        ['Vista Flores', 'Vista Flores IG', 'Vista Flores Tunuyan', 'Vista Flores Mendoza'],
    ),
    # --- Tupungato, Las Heras, Rivadavia sub-departmental I.G.s (3) ---
    (
        'ar-el-peral', 'El Peral', 'I.G.', 'Tupungato, Mendoza',
        'Tupungato department, Mendoza', 2022, 'INV RESOL-2022-1-APN-INV#MEC', None,
        [
            {'id': 'ar-tupungato', 'why': 'Encompassing Tupungato department I.G.'},
            {'id': 'ar-los-chacayes', 'why': 'Neighbouring high-altitude Uco Valley I.G.'},
            {'id': 'ar-valle-de-uco', 'why': 'Overarching Uco Valley I.G.'},
        ],
        ['El Peral', 'El Peral IG', 'El Peral Tupungato', 'El Peral Mendoza'],
    ),
    (
        'ar-canota-valle-de-canota', 'Canota - Valle de Canota', 'I.G.', 'Las Heras, Mendoza',
        'Las Heras department, Mendoza', 2020, 'INV RESOL-2020-19-APN-INV#MAGYP', None,
        [
            {'id': 'ar-las-heras', 'why': 'Encompassing Las Heras department I.G.'},
            {'id': 'ar-mendoza', 'why': 'Encompassing Mendoza province I.G.'},
            {'id': 'ar-lujan-de-cuyo', 'why': 'Neighbouring northern Mendoza I.G.'},
        ],
        ['Canota - Valle de Canota', 'Canota', 'Valle de Canota', 'Canota IG', 'Valle de Canota IG'],
    ),
    (
        'ar-reduccion', 'Reducción', 'I.G.', 'Rivadavia, Mendoza',
        'Rivadavia department, Mendoza', 2020, 'INV RESOL-2020-34-APN-INV#MAGYP', None,
        [
            {'id': 'ar-rivadavia-mendoza', 'why': 'Encompassing Rivadavia department I.G.'},
            {'id': 'ar-distrito-medrano', 'why': 'Neighbouring Rivadavia / Junín I.G.'},
            {'id': 'ar-mendoza', 'why': 'Encompassing Mendoza province I.G.'},
        ],
        ['Reducción', 'Reduccion', 'Reducción IG', 'Reduccion IG', 'Reduccion Mendoza'],
    ),
]


def apply_regions_and_search():
    sp = ROOT / 'data/web/search.json'
    sj = json.loads(sp.read_text('utf8'))
    by_s = {(x['k'], x['id']): x for x in sj}

    for (rid, local, level, _scope, loc_label, yr, reg_id, extra_note, _trylist, aliases) in AR_PACK1:
        is_doc = (level == 'D.O.C.')
        srcs = SRCS_DOC_LUJAN if is_doc else SRCS_IG
        p = ROOT / f'data/regions/{rid}.json'
        d = json.loads(p.read_text('utf8'))

        cat_full = 'Denominación de Origen Controlada (D.O.C.)' if is_doc else 'Indicación Geográfica (I.G.)'
        extra_txt = f' {extra_note}' if extra_note else ''
        key_dates = [
            {'year': 1999, 'event': 'Ley 25.163 enacted establishing Argentina’s I.G. and D.O.C. system'},
            {'year': yr, 'event': f'Recognised as {cat_full} by {reg_id}'},
        ]
        if rid == 'ar-lavalle':
            key_dates.append({'year': 2009, 'event': 'INV Res. C.06/2009 recognised “Lavalle” and “Desierto de Lavalle” as synonyms'})

        d['history'] = {
            'text': (
                f'{local} is a recognised {cat_full} in {loc_label}, Argentina, '
                f'protected under Ley 25.163 and registered by the Instituto Nacional de Vitivinicultura (INV) '
                f'under {reg_id} ({yr}).{extra_txt}'
            ),
            'key_dates': key_dates,
            'sources': srcs,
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
    print(f'{len(AR_PACK1)} Mendoza AR I.G./D.O.C. regions updated')
