"""Tier 13, Chile Pack 4 — Final 25 Curicó & Maule D.O.s, group 185 (31 Dec 2026):
+25 curated guides (2,120 curated total; CHILE 119/119 100% COMPLETE).

Covers all 25 remaining uncurated Chilean Denominaciones de Origen under Decreto N° 464 de 1994
(Ministerio de Agricultura, consolidated text on BCN LeyChile & SAG):
  Valle de Curicó (8):
    - Zonas (2): Valle del Lontué, Valle del Teno
    - Valle del Lontué Áreas (2): Molina (Andes, Secano Interior), Sagrada Familia (Entre Cordilleras, Secano Interior)
    - Valle del Teno Áreas (4): Licantén, Rauco (Entre Cordilleras, Secano Interior),
      Romeral (Andes, Secano Interior), Vichuquén (Costa)
  Valle del Maule (17):
    - Zonas (3): Valle del Claro, Valle del Loncomilla, Valle del Tutuvén
    - Valle del Claro Áreas (6): Curepto (Costa, Secano Interior comuna), Empedrado (Costa),
      Pencahue (Entre Cordilleras, Secano Interior), San Clemente (Andes, Secano Interior),
      San Rafael (Entre Cordilleras, Secano Interior), Talca (Entre Cordilleras, Secano Interior)
    - Valle del Loncomilla Áreas (7): Colbún (Andes), Linares (Entre Cordilleras, Secano Interior),
      Longaví (Entre Cordilleras), Parral (Entre Cordilleras, Secano Interior),
      Retiro (Entre Cordilleras), San Javier (Entre Cordilleras, Secano Interior),
      Villa Alegre (Entre Cordilleras, Secano Interior)
    - Valle del Tutuvén Área (1): Cauquenes (Entre Cordilleras, Secano Interior)

Sources (official only, accessed 2026-12-31):
  - Decreto 464 de 1994 (Ministerio de Agricultura): Zonificación Vitícola de Chile
    (consolidated text, Biblioteca del Congreso Nacional de Chile / LeyChile)
  - Decreto N° 464: Zonificación Vitícola y Denominación de Origen (Servicio Agrícola y Ganadero, SAG)

Run after t13_cl3_g184.py, before build_curated.py. Safe to run again: idempotent.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT
from t13_cl1_g182 import CL_NO_SINGLE_GRAPE_LIST, CL_RULE_BASE, SRCS_CL, _term_sentence

# Each entry:
#   id, local, lvl_label, scope_label, limit_txt, term_tag, secano_ok, try_list, aliases
CL_PACK4 = [
    # --- Valle de Curicó Zonas & Áreas (8) ---
    (
        'cl-valle-del-lontue', 'Valle del Lontué', 'Zona', 'Valle de Curicó, Valle Central',
        'Curicó, Molina and Sagrada Familia comunas (Curicó province) and Río Claro comuna (Talca province), VII Región del Maule, comprising the Molina and Sagrada Familia areas',
        None, False,
        [
            {'id': 'cl-valle-de-curico', 'why': 'Parent Valle de Curicó subregion D.O.'},
            {'id': 'cl-molina', 'why': 'Andean Valle del Lontué area D.O.'},
            {'id': 'cl-sagrada-familia', 'why': 'Entre Cordilleras Valle del Lontué area D.O.'},
        ],
        ['Valle del Lontué', 'Valle del Lontue', 'Lontué', 'Lontue', 'Lontue Valley'],
    ),
    (
        'cl-valle-del-teno', 'Valle del Teno', 'Zona', 'Valle de Curicó, Valle Central',
        'Teno, Romeral, Rauco, Hualañé, Licantén and Vichuquén comunas (Curicó province), VII Región del Maule, comprising the Rauco, Romeral, Licantén and Vichuquén areas',
        None, False,
        [
            {'id': 'cl-valle-de-curico', 'why': 'Parent Valle de Curicó subregion D.O.'},
            {'id': 'cl-romeral', 'why': 'Andean Valle del Teno area D.O.'},
            {'id': 'cl-rauco', 'why': 'Entre Cordilleras Valle del Teno area D.O.'},
        ],
        ['Valle del Teno', 'Teno', 'Teno Valley', 'Teno DO'],
    ),
    (
        'cl-molina', 'Molina', 'Área', 'Valle del Lontué, Curicó',
        'Molina, Río Claro and Curicó comunas, VII Región del Maule',
        'Andes', True,
        [
            {'id': 'cl-valle-del-lontue', 'why': 'Parent Valle del Lontué zone D.O.'},
            {'id': 'cl-sagrada-familia', 'why': 'Fellow Valle del Lontué area D.O.'},
            {'id': 'cl-secano-interior', 'why': 'Special dry-farmed Secano Interior D.O. (País & Cinsault)'},
        ],
        ['Molina', 'Molina DO', 'Molina Curico'],
    ),
    (
        'cl-sagrada-familia', 'Sagrada Familia', 'Área', 'Valle del Lontué, Curicó',
        'Sagrada Familia comuna, Curicó province, VII Región del Maule',
        'Entre Cordilleras', True,
        [
            {'id': 'cl-valle-del-lontue', 'why': 'Parent Valle del Lontué zone D.O.'},
            {'id': 'cl-molina', 'why': 'Fellow Valle del Lontué area D.O.'},
            {'id': 'cl-secano-interior', 'why': 'Special dry-farmed Secano Interior D.O. (País & Cinsault)'},
        ],
        ['Sagrada Familia', 'Sagrada Familia DO', 'Sagrada Familia Curico'],
    ),
    (
        'cl-licanten', 'Licantén', 'Área', 'Valle del Teno, Curicó',
        'Licantén comuna, Curicó province, VII Región del Maule',
        None, False,
        [
            {'id': 'cl-valle-del-teno', 'why': 'Parent Valle del Teno zone D.O.'},
            {'id': 'cl-vichuquen', 'why': 'Adjacent coastal Valle del Teno area D.O.'},
            {'id': 'cl-rauco', 'why': 'Adjacent inland Valle del Teno area D.O.'},
        ],
        ['Licantén', 'Licanten', 'Licantén DO', 'Licanten Curico'],
    ),
    (
        'cl-rauco', 'Rauco', 'Área', 'Valle del Teno, Curicó',
        'Rauco and Hualañé comunas, Curicó province, VII Región del Maule',
        'Entre Cordilleras', True,
        [
            {'id': 'cl-valle-del-teno', 'why': 'Parent Valle del Teno zone D.O.'},
            {'id': 'cl-romeral', 'why': 'Fellow Valle del Teno area D.O.'},
            {'id': 'cl-secano-interior', 'why': 'Special dry-farmed Secano Interior D.O. (País & Cinsault)'},
        ],
        ['Rauco', 'Rauco DO', 'Rauco Curico'],
    ),
    (
        'cl-romeral', 'Romeral', 'Área', 'Valle del Teno, Curicó',
        'Romeral and Teno comunas, Curicó province, VII Región del Maule',
        'Andes', True,
        [
            {'id': 'cl-valle-del-teno', 'why': 'Parent Valle del Teno zone D.O.'},
            {'id': 'cl-rauco', 'why': 'Fellow Valle del Teno area D.O.'},
            {'id': 'cl-secano-interior', 'why': 'Special dry-farmed Secano Interior D.O. (País & Cinsault)'},
        ],
        ['Romeral', 'Romeral DO', 'Romeral Curico'],
    ),
    (
        'cl-vichuquen', 'Vichuquén', 'Área', 'Valle del Teno, Curicó',
        'Vichuquén comuna, Curicó province, VII Región del Maule',
        'Costa', False,
        [
            {'id': 'cl-valle-del-teno', 'why': 'Parent Valle del Teno zone D.O.'},
            {'id': 'cl-licanten', 'why': 'Adjacent western Valle del Teno area D.O.'},
            {'id': 'cl-valle-de-curico', 'why': 'Encompassing Valle de Curicó subregion D.O.'},
        ],
        ['Vichuquén', 'Vichuquen', 'Vichuquén DO', 'Vichuquen Curico'],
    ),
    # --- Valle del Maule Zonas (3) ---
    (
        'cl-valle-del-claro', 'Valle del Claro', 'Zona', 'Valle del Maule, Valle Central',
        'Talca, San Clemente, Pencahue, Maule, Pelarco, San Rafael, Empedrado and Curepto comunas (Talca province), VII Región del Maule',
        None, False,
        [
            {'id': 'cl-valle-del-maule', 'why': 'Parent Valle del Maule subregion D.O.'},
            {'id': 'cl-talca', 'why': 'Central Valle del Claro area D.O.'},
            {'id': 'cl-pencahue', 'why': 'Dry-farmed Valle del Claro area D.O.'},
        ],
        ['Valle del Claro', 'Claro Valley', 'Valle del Claro Maule'],
    ),
    (
        'cl-valle-del-loncomilla', 'Valle del Loncomilla', 'Zona', 'Valle del Maule, Valle Central',
        'San Javier, Villa Alegre, Retiro, Parral, Linares, Yerbas Buenas, Colbún and Longaví comunas (Linares province), VII Región del Maule',
        None, False,
        [
            {'id': 'cl-valle-del-maule', 'why': 'Parent Valle del Maule subregion D.O.'},
            {'id': 'cl-san-javier', 'why': 'Northern Valle del Loncomilla area D.O.'},
            {'id': 'cl-linares', 'why': 'Central Valle del Loncomilla area D.O.'},
        ],
        ['Valle del Loncomilla', 'Loncomilla', 'Loncomilla Valley'],
    ),
    (
        'cl-valle-del-tutuven', 'Valle del Tutuvén', 'Zona', 'Valle del Maule, Valle Central',
        'Cauquenes comuna (Cauquenes province), VII Región del Maule, comprising the Cauquenes area',
        None, False,
        [
            {'id': 'cl-valle-del-maule', 'why': 'Parent Valle del Maule subregion D.O.'},
            {'id': 'cl-cauquenes', 'why': 'Sole area D.O. within Valle del Tutuvén'},
            {'id': 'cl-secano-interior', 'why': 'Special dry-farmed Secano Interior D.O. (País & Cinsault)'},
        ],
        ['Valle del Tutuvén', 'Valle del Tutuven', 'Tutuvén', 'Tutuven', 'Tutuven Valley'],
    ),
    # --- Valle del Claro Áreas (6) ---
    (
        'cl-curepto', 'Curepto', 'Área', 'Valle del Claro, Maule',
        'Curepto comuna, Talca province, VII Región del Maule',
        'Costa', True,
        [
            {'id': 'cl-valle-del-claro', 'why': 'Parent Valle del Claro zone D.O.'},
            {'id': 'cl-empedrado', 'why': 'Fellow coastal Valle del Claro area D.O.'},
            {'id': 'cl-secano-interior', 'why': 'Special dry-farmed Secano Interior D.O. (País & Cinsault)'},
        ],
        ['Curepto', 'Curepto DO', 'Curepto Maule'],
    ),
    (
        'cl-empedrado', 'Empedrado', 'Área', 'Valle del Claro, Maule',
        'Empedrado comuna, Talca province, VII Región del Maule',
        'Costa', False,
        [
            {'id': 'cl-valle-del-claro', 'why': 'Parent Valle del Claro zone D.O.'},
            {'id': 'cl-curepto', 'why': 'Fellow coastal Valle del Claro area D.O.'},
            {'id': 'cl-pencahue', 'why': 'Adjacent Valle del Claro area D.O.'},
        ],
        ['Empedrado', 'Empedrado DO', 'Empedrado Maule'],
    ),
    (
        'cl-pencahue', 'Pencahue', 'Área', 'Valle del Claro, Maule',
        'Pencahue comuna, Talca province, VII Región del Maule',
        'Entre Cordilleras', True,
        [
            {'id': 'cl-valle-del-claro', 'why': 'Parent Valle del Claro zone D.O.'},
            {'id': 'cl-talca', 'why': 'Adjacent Valle del Claro area D.O.'},
            {'id': 'cl-secano-interior', 'why': 'Special dry-farmed Secano Interior D.O. (País & Cinsault)'},
        ],
        ['Pencahue', 'Pencahue DO', 'Pencahue Maule'],
    ),
    (
        'cl-san-clemente', 'San Clemente', 'Área', 'Valle del Claro, Maule',
        'San Clemente comuna, Talca province, VII Región del Maule',
        'Andes', True,
        [
            {'id': 'cl-valle-del-claro', 'why': 'Parent Valle del Claro zone D.O.'},
            {'id': 'cl-talca', 'why': 'Adjacent Valle del Claro area D.O.'},
            {'id': 'cl-secano-interior', 'why': 'Special dry-farmed Secano Interior D.O. (País & Cinsault)'},
        ],
        ['San Clemente', 'San Clemente DO', 'San Clemente Maule'],
    ),
    (
        'cl-san-rafael', 'San Rafael', 'Área', 'Valle del Claro, Maule',
        'San Rafael comuna, Talca province, VII Región del Maule',
        'Entre Cordilleras', True,
        [
            {'id': 'cl-valle-del-claro', 'why': 'Parent Valle del Claro zone D.O.'},
            {'id': 'cl-talca', 'why': 'Adjacent Valle del Claro area D.O.'},
            {'id': 'cl-secano-interior', 'why': 'Special dry-farmed Secano Interior D.O. (País & Cinsault)'},
        ],
        ['San Rafael Chile', 'San Rafael Maule', 'San Rafael DO'],
    ),
    (
        'cl-talca', 'Talca', 'Área', 'Valle del Claro, Maule',
        'Talca, Maule and Pelarco comunas, Talca province, VII Región del Maule',
        'Entre Cordilleras', True,
        [
            {'id': 'cl-valle-del-claro', 'why': 'Parent Valle del Claro zone D.O.'},
            {'id': 'cl-san-clemente', 'why': 'Adjacent Andean Valle del Claro area D.O.'},
            {'id': 'cl-secano-interior', 'why': 'Special dry-farmed Secano Interior D.O. (País & Cinsault)'},
        ],
        ['Talca', 'Talca DO', 'Talca Maule'],
    ),
    # --- Valle del Loncomilla Áreas (7) ---
    (
        'cl-colbun', 'Colbún', 'Área', 'Valle del Loncomilla, Maule',
        'Colbún comuna, Linares province, VII Región del Maule',
        'Andes', False,
        [
            {'id': 'cl-valle-del-loncomilla', 'why': 'Parent Valle del Loncomilla zone D.O.'},
            {'id': 'cl-linares', 'why': 'Adjacent Valle del Loncomilla area D.O.'},
            {'id': 'cl-san-clemente', 'why': 'Adjacent Andean Maule area D.O.'},
        ],
        ['Colbún', 'Colbun', 'Colbún DO', 'Colbun Maule'],
    ),
    (
        'cl-linares', 'Linares', 'Área', 'Valle del Loncomilla, Maule',
        'Linares and Yerbas Buenas comunas, Linares province, VII Región del Maule',
        'Entre Cordilleras', True,
        [
            {'id': 'cl-valle-del-loncomilla', 'why': 'Parent Valle del Loncomilla zone D.O.'},
            {'id': 'cl-villa-alegre', 'why': 'Adjacent Valle del Loncomilla area D.O.'},
            {'id': 'cl-secano-interior', 'why': 'Special dry-farmed Secano Interior D.O. (País & Cinsault)'},
        ],
        ['Linares', 'Linares DO', 'Linares Maule'],
    ),
    (
        'cl-longavi', 'Longaví', 'Área', 'Valle del Loncomilla, Maule',
        'Longaví comuna, Linares province, VII Región del Maule',
        'Entre Cordilleras', False,
        [
            {'id': 'cl-valle-del-loncomilla', 'why': 'Parent Valle del Loncomilla zone D.O.'},
            {'id': 'cl-linares', 'why': 'Adjacent Valle del Loncomilla area D.O.'},
            {'id': 'cl-retiro', 'why': 'Adjacent southern Valle del Loncomilla area D.O.'},
        ],
        ['Longaví', 'Longavi', 'Longaví DO', 'Longavi Maule'],
    ),
    (
        'cl-parral', 'Parral', 'Área', 'Valle del Loncomilla, Maule',
        'Parral comuna, Linares province, VII Región del Maule',
        'Entre Cordilleras', True,
        [
            {'id': 'cl-valle-del-loncomilla', 'why': 'Parent Valle del Loncomilla zone D.O.'},
            {'id': 'cl-retiro', 'why': 'Adjacent Valle del Loncomilla area D.O.'},
            {'id': 'cl-secano-interior', 'why': 'Special dry-farmed Secano Interior D.O. (País & Cinsault)'},
        ],
        ['Parral', 'Parral DO', 'Parral Maule'],
    ),
    (
        'cl-retiro', 'Retiro', 'Área', 'Valle del Loncomilla, Maule',
        'Retiro comuna, Linares province, VII Región del Maule',
        'Entre Cordilleras', False,
        [
            {'id': 'cl-valle-del-loncomilla', 'why': 'Parent Valle del Loncomilla zone D.O.'},
            {'id': 'cl-parral', 'why': 'Adjacent Valle del Loncomilla area D.O.'},
            {'id': 'cl-longavi', 'why': 'Adjacent Valle del Loncomilla area D.O.'},
        ],
        ['Retiro', 'Retiro DO', 'Retiro Maule'],
    ),
    (
        'cl-san-javier', 'San Javier', 'Área', 'Valle del Loncomilla, Maule',
        'San Javier comuna, Linares province, VII Región del Maule',
        'Entre Cordilleras', True,
        [
            {'id': 'cl-valle-del-loncomilla', 'why': 'Parent Valle del Loncomilla zone D.O.'},
            {'id': 'cl-villa-alegre', 'why': 'Adjacent Valle del Loncomilla area D.O.'},
            {'id': 'cl-secano-interior', 'why': 'Special dry-farmed Secano Interior D.O. (País & Cinsault)'},
        ],
        ['San Javier Chile', 'San Javier Maule', 'San Javier DO'],
    ),
    (
        'cl-villa-alegre', 'Villa Alegre', 'Área', 'Valle del Loncomilla, Maule',
        'Villa Alegre comuna, Linares province, VII Región del Maule',
        'Entre Cordilleras', True,
        [
            {'id': 'cl-valle-del-loncomilla', 'why': 'Parent Valle del Loncomilla zone D.O.'},
            {'id': 'cl-san-javier', 'why': 'Adjacent Valle del Loncomilla area D.O.'},
            {'id': 'cl-secano-interior', 'why': 'Special dry-farmed Secano Interior D.O. (País & Cinsault)'},
        ],
        ['Villa Alegre', 'Villa Alegre DO', 'Villa Alegre Maule'],
    ),
    # --- Valle del Tutuvén Área (1) ---
    (
        'cl-cauquenes', 'Cauquenes', 'Área', 'Valle del Tutuvén, Maule',
        'Cauquenes comuna, Cauquenes province, VII Región del Maule',
        'Entre Cordilleras', True,
        [
            {'id': 'cl-valle-del-tutuven', 'why': 'Parent Valle del Tutuvén zone D.O.'},
            {'id': 'cl-valle-del-maule', 'why': 'Encompassing Valle del Maule subregion D.O.'},
            {'id': 'cl-secano-interior', 'why': 'Special dry-farmed Secano Interior D.O. (País & Cinsault)'},
        ],
        ['Cauquenes', 'Cauquenes DO', 'Cauquenes Maule'],
    ),
]


def apply_regions_and_search():
    sp = ROOT / 'data/web/search.json'
    sj = json.loads(sp.read_text('utf8'))
    by_s = {(x['k'], x['id']): x for x in sj}

    for (rid, local, lvl_label, scope_label, limit_txt, term_tag, secano_ok, _trylist, aliases) in CL_PACK4:
        p = ROOT / f'data/regions/{rid}.json'
        d = json.loads(p.read_text('utf8'))
        extra = _term_sentence(term_tag, secano_ok)
        d['history'] = {
            'text': (
                f'{local} is a statutory Chilean Denominación de Origen ({lvl_label}) in {scope_label}, '
                f'demarcated under Decreto N° 464 de 1994 (Ministerio de Agricultura; consolidated text, SAG/BCN) '
                f'covering {limit_txt}.{extra}'
            ),
            'key_dates': [
                {'year': 1994, 'event': 'Decreto N° 464 enacted establishing Chile’s viticultural zoning and D.O. system (published 26 May 1995)'},
            ],
            'sources': SRCS_CL,
        }
        p.write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')

        if ('region', rid) in by_s:
            se = by_s['region', rid]
            norms = list(se.get('n', []))
            for a in aliases:
                na = b11.norm(a)
                if na not in norms:
                    norms.append(na)
            if rid == 'cl-san-rafael' and 'san rafael' not in norms:
                norms.insert(0, 'san rafael')
            se['n'] = norms
    if ('region', 'ar-san-rafael-doc') in by_s:
        by_s['region', 'ar-san-rafael-doc']['w'] = max(by_s['region', 'ar-san-rafael-doc'].get('w', 0), 1)

    sp.write_text(json.dumps(sj, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    apply_regions_and_search()
    print(f'{len(CL_PACK4)} Chile Pack 4 D.O. regions updated')
