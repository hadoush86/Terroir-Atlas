"""Tier 13, Chile Pack 2 — All 16 remaining Aconcagua Áreas & all 11 remaining Maipo Áreas
(27 D.O.s), group 183 (31 Dec 2026): +27 curated guides (2,076 curated total; Chile 75/119 —
Región Vitícola de Aconcagua & Valle del Maipo 100% COMPLETE).

Covers 27 uncurated Chilean Denominaciones de Origen under Decreto N° 464 de 1994
(Ministerio de Agricultura, consolidated text on BCN LeyChile & SAG):
  Región Vitícola de Aconcagua standalone Áreas (2):
    - Valle del Marga-Marga (Costa), Zapallar (Costa)
  Valle del Aconcagua Áreas (9):
    - Calle Larga (Andes), Catemu (Entre Cordilleras), Hijuelas (Entre Cordilleras),
      Llaillay (Entre Cordilleras), Panquehue (Entre Cordilleras), Quillota (Costa),
      San Esteban (Andes), San Felipe (Entre Cordilleras), Santa María (Andes)
  Valle de San Antonio & Valle de Leyda Áreas (5):
    - Algarrobo (Costa), Cartagena (Costa), Lo Abarca, San Juan (Costa), Santo Domingo (Costa)
  Valle del Maipo Áreas (11):
    - Alhué (Entre Cordilleras), Buin (Andes), Calera de Tango (Entre Cordilleras),
      Colina (Entre Cordilleras), Isla de Maipo (Entre Cordilleras), Lampa (Entre Cordilleras),
      María Pinto (Entre Cordilleras), Melipilla (Entre Cordilleras), Santiago (Andes),
      Talagante (Entre Cordilleras), Til Til (Entre Cordilleras)

Sources (official only, accessed 2026-12-31):
  - Decreto 464 de 1994 (Ministerio de Agricultura): Zonificación Vitícola de Chile
    (consolidated text, Biblioteca del Congreso Nacional de Chile / LeyChile)
  - Decreto N° 464: Zonificación Vitícola y Denominación de Origen (Servicio Agrícola y Ganadero, SAG)

Run after t13_cl1_g182.py, before build_curated.py. Safe to run again: idempotent.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT
from t13_cl1_g182 import CL_NO_SINGLE_GRAPE_LIST, CL_RULE_BASE, SRCS_CL, _term_sentence

# Each entry:
#   id, local, lvl_label, scope_label, limit_txt, term_tag, secano_ok, try_list, aliases
CL_PACK2 = [
    # --- Aconcagua standalone Áreas (2) ---
    (
        'cl-valle-del-marga-marga', 'Valle del Marga-Marga', 'Área', 'Región Vitícola de Aconcagua',
        'Quilpué comuna, V Región de Valparaíso',
        'Costa', False,
        [
            {'id': 'cl-region-aconcagua', 'why': 'Parent Aconcagua viticultural region D.O.'},
            {'id': 'cl-valle-de-casablanca', 'why': 'Neighbouring coastal Aconcagua subregion D.O.'},
            {'id': 'cl-zapallar', 'why': 'Fellow standalone coastal Aconcagua area D.O.'},
        ],
        ['Valle del Marga-Marga', 'Valle del Marga Marga', 'Marga-Marga', 'Marga Marga'],
    ),
    (
        'cl-zapallar', 'Zapallar', 'Área', 'Región Vitícola de Aconcagua',
        'Zapallar comuna, V Región de Valparaíso',
        'Costa', False,
        [
            {'id': 'cl-region-aconcagua', 'why': 'Parent Aconcagua viticultural region D.O.'},
            {'id': 'cl-valle-del-marga-marga', 'why': 'Fellow standalone coastal Aconcagua area D.O.'},
            {'id': 'cl-quillota', 'why': 'Nearby coastal Valle del Aconcagua area D.O.'},
        ],
        ['Zapallar', 'Zapallar DO', 'Zapallar Chile'],
    ),
    # --- Valle del Aconcagua Áreas (9) ---
    (
        'cl-calle-larga', 'Calle Larga', 'Área', 'Valle del Aconcagua',
        'Calle Larga comuna, Los Andes province, V Región de Valparaíso',
        'Andes', False,
        [
            {'id': 'cl-valle-del-aconcagua', 'why': 'Parent Valle del Aconcagua subregion D.O.'},
            {'id': 'cl-san-esteban', 'why': 'Fellow Andean Valle del Aconcagua area D.O.'},
            {'id': 'cl-santa-maria', 'why': 'Fellow Andean Valle del Aconcagua area D.O.'},
        ],
        ['Calle Larga', 'Calle Larga DO', 'Calle Larga Aconcagua'],
    ),
    (
        'cl-catemu', 'Catemu', 'Área', 'Valle del Aconcagua',
        'Catemu comuna, San Felipe de Aconcagua province, V Región de Valparaíso',
        'Entre Cordilleras', False,
        [
            {'id': 'cl-valle-del-aconcagua', 'why': 'Parent Valle del Aconcagua subregion D.O.'},
            {'id': 'cl-panquehue', 'why': 'Adjacent Valle del Aconcagua area D.O.'},
            {'id': 'cl-llaillay', 'why': 'Adjacent Valle del Aconcagua area D.O.'},
        ],
        ['Catemu', 'Catemu DO', 'Catemu Aconcagua'],
    ),
    (
        'cl-hijuelas', 'Hijuelas', 'Área', 'Valle del Aconcagua',
        'Hijuelas comuna, Quillota province, V Región de Valparaíso',
        'Entre Cordilleras', False,
        [
            {'id': 'cl-valle-del-aconcagua', 'why': 'Parent Valle del Aconcagua subregion D.O.'},
            {'id': 'cl-quillota', 'why': 'Adjacent coastal Valle del Aconcagua area D.O.'},
            {'id': 'cl-llaillay', 'why': 'Adjacent inland Valle del Aconcagua area D.O.'},
        ],
        ['Hijuelas', 'Hijuelas DO', 'Hijuelas Aconcagua'],
    ),
    (
        'cl-llaillay', 'Llaillay', 'Área', 'Valle del Aconcagua',
        'Llaillay comuna, San Felipe de Aconcagua province, V Región de Valparaíso',
        'Entre Cordilleras', False,
        [
            {'id': 'cl-valle-del-aconcagua', 'why': 'Parent Valle del Aconcagua subregion D.O.'},
            {'id': 'cl-catemu', 'why': 'Adjacent Valle del Aconcagua area D.O.'},
            {'id': 'cl-hijuelas', 'why': 'Adjacent Valle del Aconcagua area D.O.'},
        ],
        ['Llaillay', 'Llay-Llay', 'Llay Llay', 'Llaillay DO'],
    ),
    (
        'cl-panquehue', 'Panquehue', 'Área', 'Valle del Aconcagua',
        'Panquehue comuna, San Felipe de Aconcagua province, V Región de Valparaíso',
        'Entre Cordilleras', False,
        [
            {'id': 'cl-valle-del-aconcagua', 'why': 'Parent Valle del Aconcagua subregion D.O.'},
            {'id': 'cl-san-felipe', 'why': 'Adjacent Valle del Aconcagua area D.O.'},
            {'id': 'cl-catemu', 'why': 'Adjacent Valle del Aconcagua area D.O.'},
        ],
        ['Panquehue', 'Panquehue DO', 'Panquehue Aconcagua'],
    ),
    (
        'cl-quillota', 'Quillota', 'Área', 'Valle del Aconcagua',
        'Quillota comuna, Quillota province, V Región de Valparaíso',
        'Costa', False,
        [
            {'id': 'cl-valle-del-aconcagua', 'why': 'Parent Valle del Aconcagua subregion D.O.'},
            {'id': 'cl-hijuelas', 'why': 'Adjacent Valle del Aconcagua area D.O.'},
            {'id': 'cl-zapallar', 'why': 'Fellow coastal Aconcagua area D.O.'},
        ],
        ['Quillota', 'Quillota DO', 'Quillota Aconcagua'],
    ),
    (
        'cl-san-esteban', 'San Esteban', 'Área', 'Valle del Aconcagua',
        'San Esteban comuna, Los Andes province, V Región de Valparaíso',
        'Andes', False,
        [
            {'id': 'cl-valle-del-aconcagua', 'why': 'Parent Valle del Aconcagua subregion D.O.'},
            {'id': 'cl-calle-larga', 'why': 'Fellow Andean Valle del Aconcagua area D.O.'},
            {'id': 'cl-santa-maria', 'why': 'Fellow Andean Valle del Aconcagua area D.O.'},
        ],
        ['San Esteban', 'San Esteban DO', 'San Esteban Aconcagua'],
    ),
    (
        'cl-san-felipe', 'San Felipe', 'Área', 'Valle del Aconcagua',
        'San Felipe comuna, San Felipe de Aconcagua province, V Región de Valparaíso',
        'Entre Cordilleras', False,
        [
            {'id': 'cl-valle-del-aconcagua', 'why': 'Parent Valle del Aconcagua subregion D.O.'},
            {'id': 'cl-panquehue', 'why': 'Adjacent Valle del Aconcagua area D.O.'},
            {'id': 'cl-santa-maria', 'why': 'Adjacent Andean Valle del Aconcagua area D.O.'},
        ],
        ['San Felipe', 'San Felipe DO', 'San Felipe Aconcagua'],
    ),
    (
        'cl-santa-maria', 'Santa María', 'Área', 'Valle del Aconcagua',
        'Santa María comuna, San Felipe de Aconcagua province, V Región de Valparaíso',
        'Andes', False,
        [
            {'id': 'cl-valle-del-aconcagua', 'why': 'Parent Valle del Aconcagua subregion D.O.'},
            {'id': 'cl-san-felipe', 'why': 'Adjacent Valle del Aconcagua area D.O.'},
            {'id': 'cl-san-esteban', 'why': 'Fellow Andean Valle del Aconcagua area D.O.'},
        ],
        ['Santa María Chile', 'Santa Maria Chile', 'Santa María Aconcagua', 'Santa Maria DO'],
    ),
    # --- Valle de San Antonio & Valle de Leyda Áreas (5) ---
    (
        'cl-algarrobo', 'Algarrobo', 'Área', 'Valle de San Antonio, Aconcagua',
        'Algarrobo comuna, San Antonio province, V Región de Valparaíso',
        'Costa', False,
        [
            {'id': 'cl-valle-de-san-antonio', 'why': 'Parent Valle de San Antonio subregion D.O.'},
            {'id': 'cl-cartagena', 'why': 'Adjacent coastal Valle de San Antonio area D.O.'},
            {'id': 'cl-valle-de-casablanca', 'why': 'Neighbouring coastal subregion D.O.'},
        ],
        ['Algarrobo', 'Algarrobo DO', 'Algarrobo San Antonio'],
    ),
    (
        'cl-cartagena', 'Cartagena', 'Área', 'Valle de San Antonio, Aconcagua',
        'Cartagena comuna, San Antonio province, V Región de Valparaíso',
        'Costa', False,
        [
            {'id': 'cl-valle-de-san-antonio', 'why': 'Parent Valle de San Antonio subregion D.O.'},
            {'id': 'cl-lo-abarca', 'why': 'Rural locality area D.O. within Cartagena comuna'},
            {'id': 'cl-algarrobo', 'why': 'Adjacent coastal Valle de San Antonio area D.O.'},
        ],
        ['Cartagena', 'Cartagena DO', 'Cartagena Chile', 'Cartagena San Antonio'],
    ),
    (
        'cl-lo-abarca', 'Lo Abarca', 'Área', 'Valle de San Antonio, Aconcagua',
        'Lo Abarca rural locality in Cartagena comuna, San Antonio province, V Región de Valparaíso',
        None, False,
        [
            {'id': 'cl-valle-de-san-antonio', 'why': 'Parent Valle de San Antonio subregion D.O.'},
            {'id': 'cl-cartagena', 'why': 'Encompassing Cartagena comuna area D.O.'},
            {'id': 'cl-valle-de-leyda', 'why': 'Adjacent coastal San Antonio zone D.O.'},
        ],
        ['Lo Abarca', 'Lo Abarca DO', 'Lo Abarca San Antonio'],
    ),
    (
        'cl-san-juan', 'San Juan', 'Área', 'Valle de Leyda, San Antonio',
        'San Antonio comuna, San Antonio province, V Región de Valparaíso',
        'Costa', False,
        [
            {'id': 'cl-valle-de-leyda', 'why': 'Parent Valle de Leyda zone D.O.'},
            {'id': 'cl-santo-domingo', 'why': 'Fellow coastal Valle de Leyda area D.O.'},
            {'id': 'cl-valle-de-san-antonio', 'why': 'Encompassing Valle de San Antonio subregion D.O.'},
        ],
        ['San Juan Chile', 'San Juan Leyda', 'San Juan DO Chile'],
    ),
    (
        'cl-santo-domingo', 'Santo Domingo', 'Área', 'Valle de Leyda, San Antonio',
        'Santo Domingo comuna, San Antonio province, V Región de Valparaíso',
        'Costa', False,
        [
            {'id': 'cl-valle-de-leyda', 'why': 'Parent Valle de Leyda zone D.O.'},
            {'id': 'cl-san-juan', 'why': 'Fellow coastal Valle de Leyda area D.O.'},
            {'id': 'cl-valle-de-san-antonio', 'why': 'Encompassing Valle de San Antonio subregion D.O.'},
        ],
        ['Santo Domingo', 'Santo Domingo DO', 'Santo Domingo Leyda'],
    ),
    # --- Valle del Maipo Áreas (11) ---
    (
        'cl-alhue', 'Alhué', 'Área', 'Valle del Maipo, Valle Central',
        'Alhué comuna, Melipilla province, Región Metropolitana',
        'Entre Cordilleras', False,
        [
            {'id': 'cl-valle-del-maipo', 'why': 'Parent Valle del Maipo subregion D.O.'},
            {'id': 'cl-melipilla', 'why': 'Adjacent western Maipo area D.O.'},
            {'id': 'cl-isla-de-maipo', 'why': 'Central Maipo area D.O.'},
        ],
        ['Alhué', 'Alhue', 'Alhué DO', 'Alhue Maipo'],
    ),
    (
        'cl-buin', 'Buin', 'Área', 'Valle del Maipo, Valle Central',
        'Buin, Paine and San Bernardo comunas, Maipo province, Región Metropolitana',
        'Andes', False,
        [
            {'id': 'cl-valle-del-maipo', 'why': 'Parent Valle del Maipo subregion D.O.'},
            {'id': 'cl-pirque', 'why': 'Adjacent Andean Maipo area D.O.'},
            {'id': 'cl-puente-alto', 'why': 'Adjacent Andean Maipo area D.O.'},
        ],
        ['Buin', 'Buin DO', 'Buin Maipo'],
    ),
    (
        'cl-calera-de-tango', 'Calera de Tango', 'Área', 'Valle del Maipo, Valle Central',
        'Calera de Tango comuna, Maipo province, Región Metropolitana',
        'Entre Cordilleras', False,
        [
            {'id': 'cl-valle-del-maipo', 'why': 'Parent Valle del Maipo subregion D.O.'},
            {'id': 'cl-buin', 'why': 'Adjacent Maipo area D.O.'},
            {'id': 'cl-talagante', 'why': 'Adjacent Maipo area D.O.'},
        ],
        ['Calera de Tango', 'Calera de Tango DO', 'Calera de Tango Maipo'],
    ),
    (
        'cl-colina', 'Colina', 'Área', 'Valle del Maipo, Valle Central',
        'Colina comuna, Chacabuco province, Región Metropolitana',
        'Entre Cordilleras', False,
        [
            {'id': 'cl-valle-del-maipo', 'why': 'Parent Valle del Maipo subregion D.O.'},
            {'id': 'cl-lampa', 'why': 'Adjacent northern Maipo area D.O.'},
            {'id': 'cl-til-til', 'why': 'Adjacent northern Maipo area D.O.'},
        ],
        ['Colina', 'Colina DO', 'Colina Maipo'],
    ),
    (
        'cl-isla-de-maipo', 'Isla de Maipo', 'Área', 'Valle del Maipo, Valle Central',
        'Isla de Maipo comuna, Talagante province, Región Metropolitana',
        'Entre Cordilleras', False,
        [
            {'id': 'cl-valle-del-maipo', 'why': 'Parent Valle del Maipo subregion D.O.'},
            {'id': 'cl-talagante', 'why': 'Adjacent central Maipo area D.O.'},
            {'id': 'cl-melipilla', 'why': 'Adjacent western Maipo area D.O.'},
        ],
        ['Isla de Maipo', 'Isla de Maipo DO'],
    ),
    (
        'cl-lampa', 'Lampa', 'Área', 'Valle del Maipo, Valle Central',
        'Lampa comuna, Chacabuco province, Región Metropolitana',
        'Entre Cordilleras', False,
        [
            {'id': 'cl-valle-del-maipo', 'why': 'Parent Valle del Maipo subregion D.O.'},
            {'id': 'cl-colina', 'why': 'Adjacent northern Maipo area D.O.'},
            {'id': 'cl-til-til', 'why': 'Adjacent northern Maipo area D.O.'},
        ],
        ['Lampa', 'Lampa DO', 'Lampa Maipo'],
    ),
    (
        'cl-maria-pinto', 'María Pinto', 'Área', 'Valle del Maipo, Valle Central',
        'María Pinto comuna, Melipilla province, Región Metropolitana',
        'Entre Cordilleras', False,
        [
            {'id': 'cl-valle-del-maipo', 'why': 'Parent Valle del Maipo subregion D.O.'},
            {'id': 'cl-melipilla', 'why': 'Adjacent western Maipo area D.O.'},
            {'id': 'cl-talagante', 'why': 'Adjacent central Maipo area D.O.'},
        ],
        ['María Pinto', 'Maria Pinto', 'María Pinto DO', 'Maria Pinto Maipo'],
    ),
    (
        'cl-melipilla', 'Melipilla', 'Área', 'Valle del Maipo, Valle Central',
        'Melipilla and San Pedro comunas, Melipilla province, Región Metropolitana',
        'Entre Cordilleras', False,
        [
            {'id': 'cl-valle-del-maipo', 'why': 'Parent Valle del Maipo subregion D.O.'},
            {'id': 'cl-maria-pinto', 'why': 'Adjacent western Maipo area D.O.'},
            {'id': 'cl-alhue', 'why': 'Adjacent southwestern Maipo area D.O.'},
        ],
        ['Melipilla', 'Melipilla DO', 'Melipilla Maipo'],
    ),
    (
        'cl-santiago', 'Santiago', 'Área', 'Valle del Maipo, Valle Central',
        'Peñalolén and La Florida comunas, Santiago province, Región Metropolitana',
        'Andes', False,
        [
            {'id': 'cl-valle-del-maipo', 'why': 'Parent Valle del Maipo subregion D.O.'},
            {'id': 'cl-puente-alto', 'why': 'Adjacent Andean Maipo area D.O.'},
            {'id': 'cl-pirque', 'why': 'Adjacent Andean Maipo area D.O.'},
        ],
        ['Santiago', 'Santiago DO', 'Santiago Maipo'],
    ),
    (
        'cl-talagante', 'Talagante', 'Área', 'Valle del Maipo, Valle Central',
        'Talagante, Peñaflor, El Monte and Padre Hurtado comunas, Talagante province, Región Metropolitana',
        'Entre Cordilleras', False,
        [
            {'id': 'cl-valle-del-maipo', 'why': 'Parent Valle del Maipo subregion D.O.'},
            {'id': 'cl-isla-de-maipo', 'why': 'Adjacent central Maipo area D.O.'},
            {'id': 'cl-calera-de-tango', 'why': 'Adjacent central Maipo area D.O.'},
        ],
        ['Talagante', 'Talagante DO', 'Talagante Maipo'],
    ),
    (
        'cl-til-til', 'Til Til', 'Área', 'Valle del Maipo, Valle Central',
        'Til Til comuna, Chacabuco province, Región Metropolitana',
        'Entre Cordilleras', False,
        [
            {'id': 'cl-valle-del-maipo', 'why': 'Parent Valle del Maipo subregion D.O.'},
            {'id': 'cl-colina', 'why': 'Adjacent northern Maipo area D.O.'},
            {'id': 'cl-lampa', 'why': 'Adjacent northern Maipo area D.O.'},
        ],
        ['Til Til', 'Tiltil', 'Til Til DO', 'Til Til Maipo'],
    ),
]


def apply_regions_and_search():
    sp = ROOT / 'data/web/search.json'
    sj = json.loads(sp.read_text('utf8'))
    by_s = {(x['k'], x['id']): x for x in sj}

    for (rid, local, lvl_label, scope_label, limit_txt, term_tag, secano_ok, _trylist, aliases) in CL_PACK2:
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
    print(f'{len(CL_PACK2)} Chile Pack 2 D.O. regions updated')
