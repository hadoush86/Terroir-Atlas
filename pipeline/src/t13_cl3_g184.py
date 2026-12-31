"""Tier 13, Chile Pack 3 — Valle del Rapel + all 5 remaining Cachapoal Áreas & all 13
remaining Colchagua Áreas (19 D.O.s), group 184 (31 Dec 2026): +19 curated guides
(2,095 curated total; Chile 94/119 — Valle del Rapel, Cachapoal & Colchagua 100% COMPLETE).

Covers 19 uncurated Chilean Denominaciones de Origen under Decreto N° 464 de 1994
(Ministerio de Agricultura, consolidated text on BCN LeyChile & SAG):
  Valle del Rapel Subregión (1):
    - Valle del Rapel
  Valle del Cachapoal Áreas (5):
    - Coltauco (Entre Cordilleras), Machalí (Andes), Rancagua (Entre Cordilleras),
      Rengo (Andes), Requínoa (Andes)
  Valle de Colchagua Áreas (13):
    - Apalta, Chimbarongo (Andes), La Estrella (Entre Cordilleras), Litueche (Costa),
      Lolol (Costa), Los Lingues, Nancagua (Entre Cordilleras), Palmilla (Entre Cordilleras),
      Paredones (Costa), Peralillo (Entre Cordilleras), Pumanque (Costa),
      San Fernando (Andes), Santa Cruz (Entre Cordilleras)

Sources (official only, accessed 2026-12-31):
  - Decreto 464 de 1994 (Ministerio de Agricultura): Zonificación Vitícola de Chile
    (consolidated text, Biblioteca del Congreso Nacional de Chile / LeyChile)
  - Decreto N° 464: Zonificación Vitícola y Denominación de Origen (Servicio Agrícola y Ganadero, SAG)

Run after t13_cl2_g183.py, before build_curated.py. Safe to run again: idempotent.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT
from t13_cl1_g182 import CL_NO_SINGLE_GRAPE_LIST, CL_RULE_BASE, SRCS_CL, _term_sentence

# Each entry:
#   id, local, lvl_label, scope_label, limit_txt, term_tag, secano_ok, try_list, aliases
CL_PACK3 = [
    # --- Valle del Rapel Subregión (1) ---
    (
        'cl-valle-del-rapel', 'Valle del Rapel', 'Subregión', 'Región Vitícola del Valle Central',
        'Cachapoal, Colchagua and Cardenal Caro provinces (VI Región del Libertador General Bernardo O’Higgins), comprising the Valle del Cachapoal and Valle de Colchagua zones',
        None, False,
        [
            {'id': 'cl-valle-del-cachapoal', 'why': 'Northern Valle del Rapel zone D.O.'},
            {'id': 'cl-valle-de-colchagua', 'why': 'Southern Valle del Rapel zone D.O.'},
            {'id': 'cl-region-valle-central', 'why': 'Parent Valle Central viticultural region D.O.'},
        ],
        ['Valle del Rapel', 'Rapel', 'Rapel Valley', 'Rapel DO'],
    ),
    # --- Valle del Cachapoal Áreas (5) ---
    (
        'cl-coltauco', 'Coltauco', 'Área', 'Valle del Cachapoal, Rapel',
        'Coltauco comuna, Cachapoal province, VI Región',
        'Entre Cordilleras', False,
        [
            {'id': 'cl-valle-del-cachapoal', 'why': 'Parent Valle del Cachapoal zone D.O.'},
            {'id': 'cl-peumo', 'why': 'Adjacent western Cachapoal area D.O.'},
            {'id': 'cl-rancagua', 'why': 'Adjacent central Cachapoal area D.O.'},
        ],
        ['Coltauco', 'Coltauco DO', 'Coltauco Cachapoal'],
    ),
    (
        'cl-machali', 'Machalí', 'Área', 'Valle del Cachapoal, Rapel',
        'Machalí comuna, Cachapoal province, VI Región',
        'Andes', False,
        [
            {'id': 'cl-valle-del-cachapoal', 'why': 'Parent Valle del Cachapoal zone D.O.'},
            {'id': 'cl-rancagua', 'why': 'Adjacent Cachapoal area D.O.'},
            {'id': 'cl-requinoa', 'why': 'Fellow Andean Cachapoal area D.O.'},
        ],
        ['Machalí', 'Machali', 'Machalí DO', 'Machali Cachapoal'],
    ),
    (
        'cl-rancagua', 'Rancagua', 'Área', 'Valle del Cachapoal, Rapel',
        'Rancagua, Graneros, Mostazal, Codegua and Olivar comunas, Cachapoal province, VI Región',
        'Entre Cordilleras', False,
        [
            {'id': 'cl-valle-del-cachapoal', 'why': 'Parent Valle del Cachapoal zone D.O.'},
            {'id': 'cl-machali', 'why': 'Adjacent Andean Cachapoal area D.O.'},
            {'id': 'cl-requinoa', 'why': 'Adjacent southern Cachapoal area D.O.'},
        ],
        ['Rancagua', 'Rancagua DO', 'Rancagua Cachapoal'],
    ),
    (
        'cl-rengo', 'Rengo', 'Área', 'Valle del Cachapoal, Rapel',
        'Rengo, Malloa and Quinta de Tilcoco comunas, Cachapoal province, VI Región',
        'Andes', False,
        [
            {'id': 'cl-valle-del-cachapoal', 'why': 'Parent Valle del Cachapoal zone D.O.'},
            {'id': 'cl-requinoa', 'why': 'Fellow Andean Cachapoal area D.O.'},
            {'id': 'cl-peumo', 'why': 'Western Cachapoal area D.O.'},
        ],
        ['Rengo', 'Rengo DO', 'Rengo Cachapoal'],
    ),
    (
        'cl-requinoa', 'Requínoa', 'Área', 'Valle del Cachapoal, Rapel',
        'Requínoa comuna, Cachapoal province, VI Región',
        'Andes', False,
        [
            {'id': 'cl-valle-del-cachapoal', 'why': 'Parent Valle del Cachapoal zone D.O.'},
            {'id': 'cl-rengo', 'why': 'Fellow Andean Cachapoal area D.O.'},
            {'id': 'cl-machali', 'why': 'Fellow Andean Cachapoal area D.O.'},
        ],
        ['Requínoa', 'Requinoa', 'Requínoa DO', 'Requinoa Cachapoal'],
    ),
    # --- Valle de Colchagua Áreas (13) ---
    (
        'cl-apalta', 'Apalta', 'Área', 'Valle de Colchagua, Rapel',
        'Apalta rural locality in Santa Cruz comuna, Colchagua province, VI Región',
        None, False,
        [
            {'id': 'cl-valle-de-colchagua', 'why': 'Parent Valle de Colchagua zone D.O.'},
            {'id': 'cl-santa-cruz', 'why': 'Encompassing Santa Cruz comuna area D.O.'},
            {'id': 'cl-los-lingues', 'why': 'Fellow Colchagua sub-locality area D.O.'},
        ],
        ['Apalta', 'Apalta DO', 'Apalta Colchagua'],
    ),
    (
        'cl-chimbarongo', 'Chimbarongo', 'Área', 'Valle de Colchagua, Rapel',
        'Chimbarongo comuna, Colchagua province, VI Región',
        'Andes', False,
        [
            {'id': 'cl-valle-de-colchagua', 'why': 'Parent Valle de Colchagua zone D.O.'},
            {'id': 'cl-san-fernando', 'why': 'Fellow Andean Colchagua area D.O.'},
            {'id': 'cl-nancagua', 'why': 'Adjacent central Colchagua area D.O.'},
        ],
        ['Chimbarongo', 'Chimbarongo DO', 'Chimbarongo Colchagua'],
    ),
    (
        'cl-la-estrella', 'La Estrella', 'Área', 'Valle de Colchagua, Rapel',
        'La Estrella comuna, Cardenal Caro province, VI Región',
        'Entre Cordilleras', False,
        [
            {'id': 'cl-valle-de-colchagua', 'why': 'Parent Valle de Colchagua zone D.O.'},
            {'id': 'cl-litueche', 'why': 'Adjacent coastal Colchagua area D.O.'},
            {'id': 'cl-marchigue', 'why': 'Adjacent western Colchagua area D.O.'},
        ],
        ['La Estrella', 'La Estrella DO', 'La Estrella Colchagua'],
    ),
    (
        'cl-litueche', 'Litueche', 'Área', 'Valle de Colchagua, Rapel',
        'Litueche comuna, Cardenal Caro province, VI Región',
        'Costa', False,
        [
            {'id': 'cl-valle-de-colchagua', 'why': 'Parent Valle de Colchagua zone D.O.'},
            {'id': 'cl-la-estrella', 'why': 'Adjacent Colchagua area D.O.'},
            {'id': 'cl-paredones', 'why': 'Fellow coastal Colchagua area D.O.'},
        ],
        ['Litueche', 'Litueche DO', 'Litueche Colchagua'],
    ),
    (
        'cl-lolol', 'Lolol', 'Área', 'Valle de Colchagua, Rapel',
        'Lolol comuna, Colchagua province, VI Región',
        'Costa', False,
        [
            {'id': 'cl-valle-de-colchagua', 'why': 'Parent Valle de Colchagua zone D.O.'},
            {'id': 'cl-pumanque', 'why': 'Fellow coastal Colchagua area D.O.'},
            {'id': 'cl-santa-cruz', 'why': 'Adjacent central Colchagua area D.O.'},
        ],
        ['Lolol', 'Lolol DO', 'Lolol Colchagua'],
    ),
    (
        'cl-los-lingues', 'Los Lingues', 'Área', 'Valle de Colchagua, Rapel',
        'Los Lingues rural locality in San Fernando comuna, Colchagua province, VI Región',
        None, False,
        [
            {'id': 'cl-valle-de-colchagua', 'why': 'Parent Valle de Colchagua zone D.O.'},
            {'id': 'cl-san-fernando', 'why': 'Encompassing San Fernando comuna area D.O.'},
            {'id': 'cl-apalta', 'why': 'Fellow Colchagua sub-locality area D.O.'},
        ],
        ['Los Lingues', 'Los Lingues DO', 'Los Lingues Colchagua'],
    ),
    (
        'cl-nancagua', 'Nancagua', 'Área', 'Valle de Colchagua, Rapel',
        'Nancagua and Placilla comunas, Colchagua province, VI Región',
        'Entre Cordilleras', False,
        [
            {'id': 'cl-valle-de-colchagua', 'why': 'Parent Valle de Colchagua zone D.O.'},
            {'id': 'cl-santa-cruz', 'why': 'Adjacent central Colchagua area D.O.'},
            {'id': 'cl-san-fernando', 'why': 'Adjacent Andean Colchagua area D.O.'},
        ],
        ['Nancagua', 'Nancagua DO', 'Nancagua Colchagua'],
    ),
    (
        'cl-palmilla', 'Palmilla', 'Área', 'Valle de Colchagua, Rapel',
        'Palmilla comuna, Colchagua province, VI Región',
        'Entre Cordilleras', False,
        [
            {'id': 'cl-valle-de-colchagua', 'why': 'Parent Valle de Colchagua zone D.O.'},
            {'id': 'cl-santa-cruz', 'why': 'Adjacent central Colchagua area D.O.'},
            {'id': 'cl-peralillo', 'why': 'Adjacent central Colchagua area D.O.'},
        ],
        ['Palmilla', 'Palmilla DO', 'Palmilla Colchagua'],
    ),
    (
        'cl-paredones', 'Paredones', 'Área', 'Valle de Colchagua, Rapel',
        'Paredones comuna, Cardenal Caro province, VI Región',
        'Costa', False,
        [
            {'id': 'cl-valle-de-colchagua', 'why': 'Parent Valle de Colchagua zone D.O.'},
            {'id': 'cl-pumanque', 'why': 'Fellow coastal Colchagua area D.O.'},
            {'id': 'cl-lolol', 'why': 'Fellow coastal Colchagua area D.O.'},
        ],
        ['Paredones', 'Paredones DO', 'Paredones Colchagua'],
    ),
    (
        'cl-peralillo', 'Peralillo', 'Área', 'Valle de Colchagua, Rapel',
        'Peralillo comuna, Colchagua province, VI Región',
        'Entre Cordilleras', False,
        [
            {'id': 'cl-valle-de-colchagua', 'why': 'Parent Valle de Colchagua zone D.O.'},
            {'id': 'cl-marchigue', 'why': 'Adjacent western Colchagua area D.O.'},
            {'id': 'cl-palmilla', 'why': 'Adjacent central Colchagua area D.O.'},
        ],
        ['Peralillo', 'Peralillo DO', 'Peralillo Colchagua'],
    ),
    (
        'cl-pumanque', 'Pumanque', 'Área', 'Valle de Colchagua, Rapel',
        'Pumanque comuna, Colchagua province, VI Región',
        'Costa', False,
        [
            {'id': 'cl-valle-de-colchagua', 'why': 'Parent Valle de Colchagua zone D.O.'},
            {'id': 'cl-lolol', 'why': 'Fellow coastal Colchagua area D.O.'},
            {'id': 'cl-paredones', 'why': 'Fellow coastal Colchagua area D.O.'},
        ],
        ['Pumanque', 'Pumanque DO', 'Pumanque Colchagua'],
    ),
    (
        'cl-san-fernando', 'San Fernando', 'Área', 'Valle de Colchagua, Rapel',
        'San Fernando comuna, Colchagua province, VI Región',
        'Andes', False,
        [
            {'id': 'cl-valle-de-colchagua', 'why': 'Parent Valle de Colchagua zone D.O.'},
            {'id': 'cl-los-lingues', 'why': 'Sub-locality area D.O. within San Fernando'},
            {'id': 'cl-chimbarongo', 'why': 'Fellow Andean Colchagua area D.O.'},
        ],
        ['San Fernando', 'San Fernando DO', 'San Fernando Colchagua'],
    ),
    (
        'cl-santa-cruz', 'Santa Cruz', 'Área', 'Valle de Colchagua, Rapel',
        'Santa Cruz and Chépica comunas, Colchagua province, VI Región',
        'Entre Cordilleras', False,
        [
            {'id': 'cl-valle-de-colchagua', 'why': 'Parent Valle de Colchagua zone D.O.'},
            {'id': 'cl-apalta', 'why': 'Sub-locality area D.O. within Santa Cruz'},
            {'id': 'cl-palmilla', 'why': 'Adjacent central Colchagua area D.O.'},
        ],
        ['Santa Cruz', 'Santa Cruz DO', 'Santa Cruz Colchagua', 'Santa Cruz Chile'],
    ),
]


def apply_regions_and_search():
    sp = ROOT / 'data/web/search.json'
    sj = json.loads(sp.read_text('utf8'))
    by_s = {(x['k'], x['id']): x for x in sj}

    for (rid, local, lvl_label, scope_label, limit_txt, term_tag, secano_ok, _trylist, aliases) in CL_PACK3:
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
            se['n'] = norms

    sp.write_text(json.dumps(sj, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    apply_regions_and_search()
    print(f'{len(CL_PACK3)} Chile Pack 3 D.O. regions updated')
