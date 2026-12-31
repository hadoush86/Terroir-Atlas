"""Tier 13, Chile Pack 1 — All 6 Viticultural Macro-Regions + Atacama, Coquimbo,
Sur, Austral & Rapa Nui (27 D.O.s), group 182 (31 Dec 2026): +27 curated guides
(2,049 curated total; Chile 48/119 curated — Macro-Regions, Atacama, Coquimbo,
Sur, Austral & Rapa Nui 100% COMPLETE).

Covers 27 uncurated Chilean Denominaciones de Origen under Decreto N° 464 de 1994
(Ministerio de Agricultura, consolidated text on BCN LeyChile & SAG):
  Macro-Regions (Región vitícola, 6):
    - Región Vitícola de Atacama, Región Vitícola de Coquimbo, Región Vitícola de Aconcagua,
      Región Vitícola del Valle Central, Región Vitícola del Sur, Región Vitícola Austral
  Atacama (1):
    - Valle de Copiapó (Subregión)
  Coquimbo (10):
    - Valle del Choapa (Subregión), Illapel, Salamanca (Áreas — Andes)
    - Valle del Elqui Áreas: La Serena (Costa), Paiguano (Andes), Vicuña (Andes)
    - Valle del Limarí Áreas: Monte Patria (Andes), Ovalle (Costa), Punitaqui (Entre Cordilleras),
      Río Hurtado (Andes)
  Sur (7):
    - Valle del Itata Áreas: Chillán (Entre Cordilleras), Coelemu (Costa), Portezuelo (Costa),
      Quillón (Entre Cordilleras)
    - Valle del Bío-Bío Áreas: Mulchén (Entre Cordilleras), Yumbel (Entre Cordilleras)
    - Valle del Malleco Área: Traiguén (Entre Cordilleras)
  Austral (2) & Rapa Nui (1):
    - Valle del Cautín (Subregión), Chiloé (Subregión), Rapa Nui - Isla de Pascua (Área)

Sources (official only, accessed 2026-12-31):
  - Decreto 464 de 1994 (Ministerio de Agricultura): Zonificación Vitícola de Chile
    (consolidated text, Biblioteca del Congreso Nacional de Chile / LeyChile)
  - Decreto N° 464: Zonificación Vitícola y Denominación de Origen (Servicio Agrícola y Ganadero, SAG)

Run after t13_ar4_g181.py, before build_curated.py. Safe to run again: idempotent.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT

ACC_CL = '2026-12-31'

CL_BCN_464 = {
    'url': 'https://www.bcn.cl/leychile/navegar?idNorma=13601',
    'title': 'Decreto 464 de 1994 (Ministerio de Agricultura): Zonificación Vitícola de Chile (consolidated text, in Spanish)',
    'publisher': 'Biblioteca del Congreso Nacional de Chile (LeyChile)',
    'accessed': ACC_CL,
    'tier': 'official',
}
CL_SAG_464 = {
    'url': 'https://www.sag.gob.cl/sites/default/files/decreto_ndeg_464.pdf',
    'title': 'Decreto N° 464: Zonificación Vitícola y Denominación de Origen (in Spanish)',
    'publisher': 'Servicio Agrícola y Ganadero (SAG), Chile',
    'accessed': ACC_CL,
    'tier': 'official',
}
SRCS_CL = [CL_BCN_464, CL_SAG_464]

CL_RULE_BASE = (
    'Under Chile’s Decreto N° 464 de 1994 (Ministerio de Agricultura, supervised by SAG), '
    'a wine bearing a Denominación de Origen (D.O.) must contain at least 75% grapes from the named '
    'geographical unit (75% for a stated variety or vintage) and be bottled in Chile.'
)
CL_NO_SINGLE_GRAPE_LIST = (
    'Decreto N° 464 sets no exclusive grape list per individual D.O.; any authorised Vitis vinifera '
    'cultivar listed in Article 3(b) of the decree may be labelled with the D.O. (at least 75% for '
    'single-varietal labelling; País and Cinsault are separately authorised for Secano Interior).'
)

# Each entry:
#   id, local, lvl_label, scope_label, limit_txt, term_tag, secano_ok, try_list, aliases
CL_PACK1 = [
    # --- 6 Viticultural Macro-Regions (Región vitícola) ---
    (
        'cl-region-atacama', 'Región Vitícola de Atacama', 'Región vitícola', 'Atacama (III Región)',
        'III Región Administrativa de Atacama, comprising the Valle de Copiapó and Valle del Huasco subregions',
        None, False,
        [
            {'id': 'cl-valle-de-copiapo', 'why': 'Northern Atacama subregion D.O.'},
            {'id': 'cl-valle-del-huasco', 'why': 'Southern Atacama subregion D.O.'},
            {'id': 'cl-region-coquimbo', 'why': 'Adjacent northern macro-region D.O. to the south'},
        ],
        ['Región Vitícola de Atacama', 'Region Viticola de Atacama', 'Atacama DO', 'Región de Atacama'],
    ),
    (
        'cl-region-coquimbo', 'Región Vitícola de Coquimbo', 'Región vitícola', 'Coquimbo (IV Región)',
        'IV Región Administrativa de Coquimbo, comprising the Valle del Elqui, Valle del Limarí and Valle del Choapa subregions',
        None, False,
        [
            {'id': 'cl-valle-del-elqui', 'why': 'Northern Coquimbo subregion D.O.'},
            {'id': 'cl-valle-del-limari', 'why': 'Central Coquimbo subregion D.O.'},
            {'id': 'cl-valle-del-choapa', 'why': 'Southern Coquimbo subregion D.O.'},
        ],
        ['Región Vitícola de Coquimbo', 'Region Viticola de Coquimbo', 'Coquimbo DO', 'Región de Coquimbo'],
    ),
    (
        'cl-region-aconcagua', 'Región Vitícola de Aconcagua', 'Región vitícola', 'Valparaíso (V Región)',
        'V Región Administrativa de Valparaíso, comprising the Valle del Aconcagua, Valle de Casablanca and Valle de San Antonio subregions plus the Valle del Marga-Marga and Zapallar areas',
        None, False,
        [
            {'id': 'cl-valle-del-aconcagua', 'why': 'Inland Aconcagua subregion D.O.'},
            {'id': 'cl-valle-de-casablanca', 'why': 'Cool coastal Aconcagua subregion D.O.'},
            {'id': 'cl-valle-de-san-antonio', 'why': 'Maritime Aconcagua subregion D.O.'},
        ],
        ['Región Vitícola de Aconcagua', 'Region Viticola de Aconcagua', 'Aconcagua DO', 'Región de Aconcagua'],
    ),
    (
        'cl-region-valle-central', 'Región Vitícola del Valle Central', 'Región vitícola', 'Central Valley',
        'from Chacabuco province (Región Metropolitana) south to Cauquenes and Linares provinces (VII Región del Maule), comprising the Valle del Maipo, Valle del Rapel, Valle de Curicó and Valle del Maule subregions',
        None, False,
        [
            {'id': 'cl-valle-del-maipo', 'why': 'Northern Valle Central subregion D.O.'},
            {'id': 'cl-valle-de-curico', 'why': 'Central Valle Central subregion D.O.'},
            {'id': 'cl-valle-del-maule', 'why': 'Southern Valle Central subregion D.O.'},
        ],
        ['Región Vitícola del Valle Central', 'Region Viticola del Valle Central', 'Valle Central', 'Valle Central DO', 'Central Valley Chile'],
    ),
    (
        'cl-region-sur', 'Región Vitícola del Sur', 'Región vitícola', 'Southern Chile (Ñuble to Malleco)',
        'from the provinces of Itata, Punilla and Diguillín (Región de Ñuble) south to Malleco province (IX Región de La Araucanía), comprising the Valle del Itata, Valle del Bío-Bío and Valle del Malleco subregions',
        None, False,
        [
            {'id': 'cl-valle-del-itata', 'why': 'Northern Sur subregion D.O.'},
            {'id': 'cl-valle-del-biobio', 'why': 'Central Sur subregion D.O.'},
            {'id': 'cl-valle-del-malleco', 'why': 'Southern Sur subregion D.O.'},
        ],
        ['Región Vitícola del Sur', 'Region Viticola del Sur', 'Región del Sur', 'Sur DO Chile'],
    ),
    (
        'cl-region-austral', 'Región Vitícola Austral', 'Región vitícola', 'Southernmost Chile (Cautín south)',
        'from Cautín province (La Araucanía) south as far as soil and climate allow vine cultivation, comprising the Valle del Cautín, Valle de Osorno and Chiloé subregions',
        None, False,
        [
            {'id': 'cl-valle-de-osorno', 'why': 'Osorno & Ranco subregion D.O. within Austral'},
            {'id': 'cl-valle-del-cautin', 'why': 'Northern Austral subregion D.O.'},
            {'id': 'cl-chiloe', 'why': 'Insular Austral subregion D.O.'},
        ],
        ['Región Vitícola Austral', 'Region Viticola Austral', 'Región Austral', 'Austral DO Chile'],
    ),
    # --- Atacama (1) ---
    (
        'cl-valle-de-copiapo', 'Valle de Copiapó', 'Subregión', 'Región Vitícola de Atacama',
        'Copiapó province, III Región de Atacama',
        None, False,
        [
            {'id': 'cl-region-atacama', 'why': 'Parent Atacama viticultural region D.O.'},
            {'id': 'cl-valle-del-huasco', 'why': 'Neighbouring Atacama subregion D.O.'},
            {'id': 'cl-valle-del-elqui', 'why': 'Adjacent northern Coquimbo subregion D.O.'},
        ],
        ['Valle de Copiapó', 'Valle de Copiapo', 'Copiapó', 'Copiapo', 'Copiapo Valley'],
    ),
    # --- Coquimbo (10) ---
    (
        'cl-valle-del-choapa', 'Valle del Choapa', 'Subregión', 'Región Vitícola de Coquimbo',
        'Choapa province, IV Región de Coquimbo, comprising the Salamanca and Illapel areas',
        None, False,
        [
            {'id': 'cl-region-coquimbo', 'why': 'Parent Coquimbo viticultural region D.O.'},
            {'id': 'cl-salamanca', 'why': 'Andean area D.O. within Valle del Choapa'},
            {'id': 'cl-illapel', 'why': 'Andean area D.O. within Valle del Choapa'},
        ],
        ['Valle del Choapa', 'Choapa', 'Choapa Valley', 'Valle de Choapa'],
    ),
    (
        'cl-illapel', 'Illapel', 'Área', 'Valle del Choapa, Coquimbo',
        'Illapel comuna, Choapa province, IV Región de Coquimbo',
        'Andes', False,
        [
            {'id': 'cl-valle-del-choapa', 'why': 'Parent Valle del Choapa subregion D.O.'},
            {'id': 'cl-salamanca', 'why': 'Fellow Valle del Choapa area D.O.'},
            {'id': 'cl-region-coquimbo', 'why': 'Encompassing Coquimbo viticultural region D.O.'},
        ],
        ['Illapel', 'Illapel DO', 'Illapel Choapa'],
    ),
    (
        'cl-salamanca', 'Salamanca', 'Área', 'Valle del Choapa, Coquimbo',
        'Salamanca comuna, Choapa province, IV Región de Coquimbo',
        'Andes', False,
        [
            {'id': 'cl-valle-del-choapa', 'why': 'Parent Valle del Choapa subregion D.O.'},
            {'id': 'cl-illapel', 'why': 'Fellow Valle del Choapa area D.O.'},
            {'id': 'cl-region-coquimbo', 'why': 'Encompassing Coquimbo viticultural region D.O.'},
        ],
        ['Salamanca', 'Salamanca DO', 'Salamanca Chile', 'Salamanca Choapa'],
    ),
    (
        'cl-la-serena', 'La Serena', 'Área', 'Valle del Elqui, Coquimbo',
        'La Serena comuna, Elqui province, IV Región de Coquimbo',
        'Costa', False,
        [
            {'id': 'cl-valle-del-elqui', 'why': 'Parent Valle del Elqui subregion D.O.'},
            {'id': 'cl-vicuna', 'why': 'Inland Andean Valle del Elqui area D.O.'},
            {'id': 'cl-paiguano', 'why': 'High-Andean Valle del Elqui area D.O.'},
        ],
        ['La Serena', 'La Serena DO', 'La Serena Elqui'],
    ),
    (
        'cl-paiguano', 'Paiguano', 'Área', 'Valle del Elqui, Coquimbo',
        'Paiguano comuna, Elqui province, IV Región de Coquimbo',
        'Andes', False,
        [
            {'id': 'cl-valle-del-elqui', 'why': 'Parent Valle del Elqui subregion D.O.'},
            {'id': 'cl-vicuna', 'why': 'Adjacent Valle del Elqui area D.O.'},
            {'id': 'cl-la-serena', 'why': 'Coastal Valle del Elqui area D.O.'},
        ],
        ['Paiguano', 'Paiguano DO', 'Paiguano Elqui'],
    ),
    (
        'cl-vicuna', 'Vicuña', 'Área', 'Valle del Elqui, Coquimbo',
        'Vicuña comuna, Elqui province, IV Región de Coquimbo',
        'Andes', False,
        [
            {'id': 'cl-valle-del-elqui', 'why': 'Parent Valle del Elqui subregion D.O.'},
            {'id': 'cl-paiguano', 'why': 'Adjacent high-Andean Valle del Elqui area D.O.'},
            {'id': 'cl-la-serena', 'why': 'Coastal Valle del Elqui area D.O.'},
        ],
        ['Vicuña', 'Vicuna', 'Vicuña DO', 'Vicuna Elqui'],
    ),
    (
        'cl-monte-patria', 'Monte Patria', 'Área', 'Valle del Limarí, Coquimbo',
        'Monte Patria comuna, Limarí province, IV Región de Coquimbo',
        'Andes', False,
        [
            {'id': 'cl-valle-del-limari', 'why': 'Parent Valle del Limarí subregion D.O.'},
            {'id': 'cl-ovalle', 'why': 'Coastal Valle del Limarí area D.O.'},
            {'id': 'cl-rio-hurtado', 'why': 'Fellow Andean Valle del Limarí area D.O.'},
        ],
        ['Monte Patria', 'Monte Patria DO', 'Monte Patria Limari'],
    ),
    (
        'cl-ovalle', 'Ovalle', 'Área', 'Valle del Limarí, Coquimbo',
        'Ovalle comuna, Limarí province, IV Región de Coquimbo',
        'Costa', False,
        [
            {'id': 'cl-valle-del-limari', 'why': 'Parent Valle del Limarí subregion D.O.'},
            {'id': 'cl-punitaqui', 'why': 'Entre Cordilleras Valle del Limarí area D.O.'},
            {'id': 'cl-monte-patria', 'why': 'Andean Valle del Limarí area D.O.'},
        ],
        ['Ovalle', 'Ovalle DO', 'Ovalle Limari'],
    ),
    (
        'cl-punitaqui', 'Punitaqui', 'Área', 'Valle del Limarí, Coquimbo',
        'Punitaqui comuna, Limarí province, IV Región de Coquimbo',
        'Entre Cordilleras', False,
        [
            {'id': 'cl-valle-del-limari', 'why': 'Parent Valle del Limarí subregion D.O.'},
            {'id': 'cl-ovalle', 'why': 'Coastal Valle del Limarí area D.O.'},
            {'id': 'cl-monte-patria', 'why': 'Andean Valle del Limarí area D.O.'},
        ],
        ['Punitaqui', 'Punitaqui DO', 'Punitaqui Limari'],
    ),
    (
        'cl-rio-hurtado', 'Río Hurtado', 'Área', 'Valle del Limarí, Coquimbo',
        'Río Hurtado comuna, Limarí province, IV Región de Coquimbo',
        'Andes', False,
        [
            {'id': 'cl-valle-del-limari', 'why': 'Parent Valle del Limarí subregion D.O.'},
            {'id': 'cl-monte-patria', 'why': 'Fellow Andean Valle del Limarí area D.O.'},
            {'id': 'cl-ovalle', 'why': 'Coastal Valle del Limarí area D.O.'},
        ],
        ['Río Hurtado', 'Rio Hurtado', 'Río Hurtado DO', 'Rio Hurtado Limari'],
    ),
    # --- Sur (7) ---
    (
        'cl-chillan', 'Chillán', 'Área', 'Valle del Itata, Sur',
        'Chillán, Bulnes, San Carlos, Chillán Viejo and Ñiquén comunas (Región de Ñuble)',
        'Entre Cordilleras', True,
        [
            {'id': 'cl-valle-del-itata', 'why': 'Parent Valle del Itata subregion D.O.'},
            {'id': 'cl-quillon', 'why': 'Fellow Entre Cordilleras Itata area D.O.'},
            {'id': 'cl-secano-interior', 'why': 'Special dry-farmed Secano Interior D.O. (País & Cinsault)'},
        ],
        ['Chillán', 'Chillan', 'Chillán DO', 'Chillan Itata'],
    ),
    (
        'cl-coelemu', 'Coelemu', 'Área', 'Valle del Itata, Sur',
        'Coelemu and Treguaco comunas (Región de Ñuble)',
        'Costa', True,
        [
            {'id': 'cl-valle-del-itata', 'why': 'Parent Valle del Itata subregion D.O.'},
            {'id': 'cl-portezuelo', 'why': 'Fellow coastal Valle del Itata area D.O.'},
            {'id': 'cl-secano-interior', 'why': 'Special dry-farmed Secano Interior D.O. (País & Cinsault)'},
        ],
        ['Coelemu', 'Coelemu DO', 'Coelemu Itata'],
    ),
    (
        'cl-portezuelo', 'Portezuelo', 'Área', 'Valle del Itata, Sur',
        'Portezuelo, Ninhue, Quirihue and San Nicolás comunas (Región de Ñuble)',
        'Costa', True,
        [
            {'id': 'cl-valle-del-itata', 'why': 'Parent Valle del Itata subregion D.O.'},
            {'id': 'cl-coelemu', 'why': 'Fellow coastal Valle del Itata area D.O.'},
            {'id': 'cl-secano-interior', 'why': 'Special dry-farmed Secano Interior D.O. (País & Cinsault)'},
        ],
        ['Portezuelo', 'Portezuelo DO', 'Portezuelo Itata'],
    ),
    (
        'cl-quillon', 'Quillón', 'Área', 'Valle del Itata, Sur',
        'Quillón, Ránquil and Florida comunas (Ñuble / Biobío)',
        'Entre Cordilleras', True,
        [
            {'id': 'cl-valle-del-itata', 'why': 'Parent Valle del Itata subregion D.O.'},
            {'id': 'cl-chillan', 'why': 'Fellow Entre Cordilleras Itata area D.O.'},
            {'id': 'cl-secano-interior', 'why': 'Special dry-farmed Secano Interior D.O. (País & Cinsault)'},
        ],
        ['Quillón', 'Quillon', 'Quillón DO', 'Quillon Itata'],
    ),
    (
        'cl-mulchen', 'Mulchén', 'Área', 'Valle del Bío-Bío, Sur',
        'Mulchén, Nacimiento and Negrete comunas, Biobío province',
        'Entre Cordilleras', False,
        [
            {'id': 'cl-valle-del-biobio', 'why': 'Parent Valle del Bío-Bío subregion D.O.'},
            {'id': 'cl-yumbel', 'why': 'Fellow Valle del Bío-Bío area D.O.'},
            {'id': 'cl-region-sur', 'why': 'Encompassing Sur viticultural region D.O.'},
        ],
        ['Mulchén', 'Mulchen', 'Mulchén DO', 'Mulchen Bio Bio'],
    ),
    (
        'cl-yumbel', 'Yumbel', 'Área', 'Valle del Bío-Bío, Sur',
        'Yumbel and Laja comunas, Biobío province',
        'Entre Cordilleras', True,
        [
            {'id': 'cl-valle-del-biobio', 'why': 'Parent Valle del Bío-Bío subregion D.O.'},
            {'id': 'cl-mulchen', 'why': 'Fellow Valle del Bío-Bío area D.O.'},
            {'id': 'cl-secano-interior', 'why': 'Special dry-farmed Secano Interior D.O. (País & Cinsault)'},
        ],
        ['Yumbel', 'Yumbel DO', 'Yumbel Bio Bio'],
    ),
    (
        'cl-traiguen', 'Traiguén', 'Área', 'Valle del Malleco, Sur',
        'Traiguén comuna, Malleco province (IX Región de La Araucanía)',
        'Entre Cordilleras', False,
        [
            {'id': 'cl-valle-del-malleco', 'why': 'Parent Valle del Malleco subregion D.O.'},
            {'id': 'cl-region-sur', 'why': 'Encompassing Sur viticultural region D.O.'},
            {'id': 'cl-valle-del-cautin', 'why': 'Neighbouring southern Valle del Cautín subregion D.O.'},
        ],
        ['Traiguén', 'Traiguen', 'Traiguén DO', 'Traiguen Malleco'],
    ),
    # --- Austral (2) & Rapa Nui (1) ---
    (
        'cl-valle-del-cautin', 'Valle del Cautín', 'Subregión', 'Región Vitícola Austral',
        'Perquenco and Galvarino comunas, Cautín province (La Araucanía)',
        None, False,
        [
            {'id': 'cl-region-austral', 'why': 'Parent Austral viticultural region D.O.'},
            {'id': 'cl-valle-de-osorno', 'why': 'Southern Austral subregion D.O.'},
            {'id': 'cl-valle-del-malleco', 'why': 'Adjacent northern Sur subregion D.O.'},
        ],
        ['Valle del Cautín', 'Valle del Cautin', 'Cautín', 'Cautin', 'Cautin Valley'],
    ),
    (
        'cl-chiloe', 'Chiloé', 'Subregión', 'Región Vitícola Austral',
        'the entire archipelago of Chiloé province (X Región de Los Lagos)',
        None, False,
        [
            {'id': 'cl-region-austral', 'why': 'Parent Austral viticultural region D.O.'},
            {'id': 'cl-valle-de-osorno', 'why': 'Mainland Austral subregion D.O. to the north'},
            {'id': 'cl-valle-del-cautin', 'why': 'Fellow Austral subregion D.O.'},
        ],
        ['Chiloé', 'Chiloe', 'Chiloé DO', 'Isla de Chiloé'],
    ),
    (
        'cl-rapa-nui-isla-de-pascua', 'Rapa Nui - Isla de Pascua', 'Área', 'Isla de Pascua (Valparaíso)',
        'the entire insular territory of Isla de Pascua comuna (Easter Island / Rapa Nui)',
        None, False,
        [
            {'id': 'cl-region-aconcagua', 'why': 'Valparaíso mainland viticultural region D.O.'},
            {'id': 'cl-valle-de-casablanca', 'why': 'Maritime Valparaíso subregion D.O.'},
            {'id': 'cl-chiloe', 'why': 'Fellow Chilean insular D.O. (Austral)'},
        ],
        ['Rapa Nui - Isla de Pascua', 'Rapa Nui', 'Isla de Pascua', 'Easter Island'],
    ),
]


def _term_sentence(term_tag, secano_ok):
    parts = []
    if term_tag:
        parts.append(
            f'Under Article 5 bis of Decreto N° 464, wines from this area may also carry the complementary '
            f'geographical term “{term_tag}” when at least 85% by volume comes from qualifying areas.'
        )
    if secano_ok:
        parts.append(
            'Dry-farmed País and Cinsault wines from this area also qualify for the special Secano Interior D.O. (Article 3 bis).'
        )
    return (' ' + ' '.join(parts)) if parts else ''


def apply_regions_and_search():
    sp = ROOT / 'data/web/search.json'
    sj = json.loads(sp.read_text('utf8'))
    by_s = {(x['k'], x['id']): x for x in sj}

    for (rid, local, lvl_label, scope_label, limit_txt, term_tag, secano_ok, _trylist, aliases) in CL_PACK1:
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
    print(f'{len(CL_PACK1)} Chile Pack 1 D.O. regions updated')
