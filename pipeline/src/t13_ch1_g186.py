"""Tier 13, Switzerland Pack 1 — All 23 remaining Cantonal AOCs & all 11 remaining
Regional AOCs (34 federal Swiss AOCs), group 186 (31 Dec 2026): +34 curated guides
(2,154 curated total; Switzerland 41/95 — all 30 Cantonal AOCs & all 12 Regional AOCs
100% COMPLETE).

Covers 34 uncurated Swiss federal AOCs (Répertoire suisse des appellations d'origine
contrôlée, Situation au 1er janvier 2026, OFAG/BLW; Art. 25 Ordonnance sur le vin, RS 916.140):
  Cantonal AOCs (AOC cantonale, 23):
    - Aargau, Appenzell Ausserrhoden, Appenzell Innerrhoden, Basel-Landschaft, Basel-Stadt,
      Bern / Berne, Glarus, Jura, Luzern, Nidwalden, Obwalden, Schaffhausen, Schwyz,
      Solothurn, St. Gallen, Thurgau, Ticino, Bianco del Ticino, Rosato del Ticino,
      Rosso del Ticino, Uri, Zug, Zürich
  Regional AOCs (AOC régionale, 11):
    - Intercantonal (2): Vully (Vaud & Fribourg / Freiburg), Zürichsee (Zürich & Schwyz)
    - Fribourg / Freiburg (1): Cheyres
    - Bern / Berne (1): Thunersee
    - Vaud (7): Bonvillars, Calamin, Chablais, Côtes-de-l'Orbe, Dézaley, Dézaley-Marsens, La Côte

Sources (official only, accessed 2026-12-31):
  - Répertoire suisse des appellations d'origine contrôlée (AOC), Situation au 1er janvier 2026
    (Art. 25 Ordonnance sur le vin, RS 916.140), Office fédéral de l'agriculture (OFAG/BLW)
  - Wine — Swiss wine legislation and AOC register (Ordonnance sur le vin, RS 916.140),
    Federal Office for Agriculture (FOAG/BLW), Switzerland

Run after t13_cl4_g185.py, before build_curated.py. Safe to run again: idempotent.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT

ACC_CH = '2026-12-31'

CH_BLW_DIR = {
    'url': 'https://www.blw.admin.ch/dam/it/sd-web/bQQd5jj01Ivw/AOC_KUB-AOC_DOC_1er%20janvier%202026.pdf',
    'title': 'Répertoire suisse des appellations d’origine contrôlée (AOC) — Situation au 1er janvier 2026 (Art. 25 RS 916.140)',
    'publisher': 'Office fédéral de l’agriculture (OFAG/BLW), Switzerland',
    'accessed': ACC_CH,
    'tier': 'official',
}
CH_BLW_WINE = {
    'url': 'https://www.blw.admin.ch/en/wine',
    'title': 'Wine — Swiss wine legislation and AOC register (Ordonnance sur le vin, RS 916.140)',
    'publisher': 'Federal Office for Agriculture (FOAG / BLW), Switzerland',
    'accessed': ACC_CH,
    'tier': 'official',
}
SRCS_CH = [CH_BLW_DIR, CH_BLW_WINE]

CH_RULE_BASE = (
    'Registered in the Swiss Federal Directory of Wine AOCs (OFAG/BLW, 1 January 2026) under '
    'Article 25 of the Federal Wine Ordinance (Ordonnance sur le vin, RS 916.140); detailed '
    'production rules (delimited vineyard zone, permitted cultivars, minimum natural sugar, '
    'yield limits and sensory/analytical checks) are set and enforced by the relevant cantonal regulation.'
)
CH_NO_SINGLE_GRAPE_LIST = (
    'Switzerland’s federal AOC directory lists no single grape list per AOC; authorised cultivars '
    'are defined in the relevant cantonal AOC regulation under the Federal Wine Ordinance (RS 916.140).'
)

# Each entry:
#   id, local, lvl_label, canton_label, colour, area_txt, try_list, aliases
CH_PACK1 = [
    # --- 23 Cantonal AOCs (AOC cantonale) ---
    (
        'ch-aargau', 'Aargau', 'AOC cantonale', 'Canton Aargau', 'Red, white and rosé',
        'Canton of Aargau, northern Switzerland (federal AOC directory, 1 January 2026)',
        [
            {'id': 'ch-zurich', 'why': 'Neighbouring northern Swiss cantonal AOC'},
            {'id': 'ch-basel-landschaft', 'why': 'Neighbouring northwestern Swiss cantonal AOC'},
            {'id': 'ch-schaffhausen', 'why': 'Neighbouring northern Swiss cantonal AOC'},
        ],
        ['Aargau', 'Aargau AOC', 'Argovie', 'Argovie AOC'],
    ),
    (
        'ch-appenzell-ausserrhoden', 'Appenzell Ausserrhoden', 'AOC cantonale', 'Canton Appenzell Ausserrhoden',
        'Red, white and rosé',
        'Canton of Appenzell Ausserrhoden, northeastern Switzerland (federal AOC directory, 1 January 2026)',
        [
            {'id': 'ch-st-gallen', 'why': 'Encompassing neighbouring eastern Swiss cantonal AOC'},
            {'id': 'ch-appenzell-innerrhoden', 'why': 'Neighbouring Appenzell cantonal AOC'},
            {'id': 'ch-thurgau', 'why': 'Neighbouring northeastern Swiss cantonal AOC'},
        ],
        ['Appenzell Ausserrhoden', 'Appenzell Ausserrhoden AOC', 'Appenzell Rhodes-Extérieures'],
    ),
    (
        'ch-appenzell-innerrhoden', 'Appenzell Innerrhoden', 'AOC cantonale', 'Canton Appenzell Innerrhoden',
        'Red, white and rosé',
        'Canton of Appenzell Innerrhoden, northeastern Switzerland (federal AOC directory, 1 January 2026)',
        [
            {'id': 'ch-appenzell-ausserrhoden', 'why': 'Neighbouring Appenzell cantonal AOC'},
            {'id': 'ch-st-gallen', 'why': 'Encompassing neighbouring eastern Swiss cantonal AOC'},
            {'id': 'ch-thurgau', 'why': 'Neighbouring northeastern Swiss cantonal AOC'},
        ],
        ['Appenzell Innerrhoden', 'Appenzell Innerrhoden AOC', 'Appenzell Rhodes-Intérieures'],
    ),
    (
        'ch-basel-landschaft', 'Basel-Landschaft', 'AOC cantonale', 'Canton Basel-Landschaft',
        'Red, white and rosé',
        'Canton of Basel-Landschaft, northwestern Switzerland (federal AOC directory, 1 January 2026)',
        [
            {'id': 'ch-basel-stadt', 'why': 'Adjacent Basel cantonal AOC'},
            {'id': 'ch-aargau', 'why': 'Adjacent northern Swiss cantonal AOC'},
            {'id': 'ch-solothurn', 'why': 'Adjacent northwestern Swiss cantonal AOC'},
        ],
        ['Basel-Landschaft', 'Basel Landschaft', 'Basel-Landschaft AOC', 'Bâle-Campagne'],
    ),
    (
        'ch-basel-stadt', 'Basel-Stadt', 'AOC cantonale', 'Canton Basel-Stadt',
        'Red, white and rosé',
        'Canton of Basel-Stadt, northwestern Switzerland (federal AOC directory, 1 January 2026)',
        [
            {'id': 'ch-basel-landschaft', 'why': 'Adjacent Basel cantonal AOC'},
            {'id': 'ch-aargau', 'why': 'Nearby northern Swiss cantonal AOC'},
            {'id': 'ch-solothurn', 'why': 'Nearby northwestern Swiss cantonal AOC'},
        ],
        ['Basel-Stadt', 'Basel Stadt', 'Basel-Stadt AOC', 'Bâle-Ville'],
    ),
    (
        'ch-bern-berne', 'Bern / Berne', 'AOC cantonale', 'Canton Bern / Berne',
        'Red, white and rosé',
        'Canton of Bern / Berne, western-central Switzerland, alongside its regional Bielersee / Lac de Bienne and Thunersee AOCs (federal AOC directory, 1 January 2026)',
        [
            {'id': 'ch-bielersee-lac-de-bienne', 'why': 'Regional Bernese lakeside AOC'},
            {'id': 'ch-thunersee', 'why': 'Regional Lake Thun Bernese AOC'},
            {'id': 'ch-neuchatel', 'why': 'Neighbouring Three Lakes cantonal AOC'},
        ],
        ['Bern / Berne', 'Bern AOC', 'Berne AOC', 'Bern/Berne'],
    ),
    (
        'ch-glarus', 'Glarus', 'AOC cantonale', 'Canton Glarus', 'Red, white and rosé',
        'Canton of Glarus, east-central Switzerland (federal AOC directory, 1 January 2026)',
        [
            {'id': 'ch-st-gallen', 'why': 'Neighbouring eastern Swiss cantonal AOC'},
            {'id': 'ch-schwyz', 'why': 'Neighbouring central Swiss cantonal AOC'},
            {'id': 'ch-graubunden-grigioni', 'why': 'Neighbouring Alpine Swiss cantonal AOC'},
        ],
        ['Glarus', 'Glarus AOC', 'Glaris'],
    ),
    (
        'ch-jura', 'Jura', 'AOC cantonale', 'Canton Jura', 'Red, white and rosé',
        'Canton of Jura, northwestern Switzerland (federal AOC directory, 1 January 2026)',
        [
            {'id': 'ch-bern-berne', 'why': 'Adjacent Bernese cantonal AOC'},
            {'id': 'ch-neuchatel', 'why': 'Nearby western Swiss cantonal AOC'},
            {'id': 'ch-basel-landschaft', 'why': 'Adjacent northwestern Swiss cantonal AOC'},
        ],
        ['Jura Switzerland', 'Jura AOC Switzerland', 'Canton Jura AOC'],
    ),
    (
        'ch-luzern', 'Luzern', 'AOC cantonale', 'Canton Luzern', 'Red, white and rosé',
        'Canton of Luzern, central Switzerland (federal AOC directory, 1 January 2026)',
        [
            {'id': 'ch-aargau', 'why': 'Adjacent northern Swiss cantonal AOC'},
            {'id': 'ch-zug', 'why': 'Adjacent central Swiss cantonal AOC'},
            {'id': 'ch-schwyz', 'why': 'Adjacent central Swiss cantonal AOC'},
        ],
        ['Luzern', 'Lucerne', 'Luzern AOC', 'Lucerne AOC'],
    ),
    (
        'ch-nidwalden', 'Nidwalden', 'AOC cantonale', 'Canton Nidwalden', 'Red, white and rosé',
        'Canton of Nidwalden, central Switzerland (federal AOC directory, 1 January 2026)',
        [
            {'id': 'ch-obwalden', 'why': 'Adjacent central Swiss cantonal AOC'},
            {'id': 'ch-luzern', 'why': 'Adjacent central Swiss cantonal AOC'},
            {'id': 'ch-uri', 'why': 'Adjacent Alpine central Swiss cantonal AOC'},
        ],
        ['Nidwalden', 'Nidwalden AOC', 'Nidwald'],
    ),
    (
        'ch-obwalden', 'Obwalden', 'AOC cantonale', 'Canton Obwalden', 'Red, white and rosé',
        'Canton of Obwalden, central Switzerland (federal AOC directory, 1 January 2026)',
        [
            {'id': 'ch-nidwalden', 'why': 'Adjacent central Swiss cantonal AOC'},
            {'id': 'ch-luzern', 'why': 'Adjacent central Swiss cantonal AOC'},
            {'id': 'ch-bern-berne', 'why': 'Adjacent western Swiss cantonal AOC'},
        ],
        ['Obwalden', 'Obwalden AOC', 'Obwald'],
    ),
    (
        'ch-schaffhausen', 'Schaffhausen', 'AOC cantonale', 'Canton Schaffhausen', 'Red, white and rosé',
        'Canton of Schaffhausen, northern Switzerland (federal AOC directory, 1 January 2026)',
        [
            {'id': 'ch-zurich', 'why': 'Adjacent northern Swiss cantonal AOC'},
            {'id': 'ch-thurgau', 'why': 'Adjacent northeastern Swiss cantonal AOC'},
            {'id': 'ch-aargau', 'why': 'Nearby northern Swiss cantonal AOC'},
        ],
        ['Schaffhausen', 'Schaffhausen AOC', 'Schaffhouse'],
    ),
    (
        'ch-schwyz', 'Schwyz', 'AOC cantonale', 'Canton Schwyz', 'Red, white and rosé',
        'Canton of Schwyz, central Switzerland (which also shares the intercantonal Zürichsee AOC; federal AOC directory, 1 January 2026)',
        [
            {'id': 'ch-zurichsee', 'why': 'Intercantonal Lake Zürich AOC shared with Zürich'},
            {'id': 'ch-zug', 'why': 'Adjacent central Swiss cantonal AOC'},
            {'id': 'ch-glarus', 'why': 'Adjacent eastern Swiss cantonal AOC'},
        ],
        ['Schwyz', 'Schwyz AOC', 'Schwytz'],
    ),
    (
        'ch-solothurn', 'Solothurn', 'AOC cantonale', 'Canton Solothurn', 'Red, white and rosé',
        'Canton of Solothurn, northwestern Switzerland (federal AOC directory, 1 January 2026)',
        [
            {'id': 'ch-basel-landschaft', 'why': 'Adjacent northwestern Swiss cantonal AOC'},
            {'id': 'ch-aargau', 'why': 'Adjacent northern Swiss cantonal AOC'},
            {'id': 'ch-bern-berne', 'why': 'Adjacent Bernese cantonal AOC'},
        ],
        ['Solothurn', 'Solothurn AOC', 'Soleure'],
    ),
    (
        'ch-st-gallen', 'St. Gallen', 'AOC cantonale', 'Canton St. Gallen', 'Red, white and rosé',
        'Canton of St. Gallen, eastern Switzerland (federal AOC directory, 1 January 2026)',
        [
            {'id': 'ch-thurgau', 'why': 'Adjacent northeastern Swiss cantonal AOC'},
            {'id': 'ch-graubunden-grigioni', 'why': 'Adjacent Alpine Rhine Valley cantonal AOC'},
            {'id': 'ch-zurich', 'why': 'Adjacent northern Swiss cantonal AOC'},
        ],
        ['St. Gallen', 'St Gallen', 'Sankt Gallen', 'St. Gallen AOC', 'Saint-Gall'],
    ),
    (
        'ch-thurgau', 'Thurgau', 'AOC cantonale', 'Canton Thurgau', 'Red, white and rosé',
        'Canton of Thurgau, northeastern Switzerland along Lake Constance (federal AOC directory, 1 January 2026)',
        [
            {'id': 'ch-st-gallen', 'why': 'Adjacent eastern Swiss cantonal AOC'},
            {'id': 'ch-schaffhausen', 'why': 'Adjacent northern Swiss cantonal AOC'},
            {'id': 'ch-zurich', 'why': 'Adjacent northern Swiss cantonal AOC'},
        ],
        ['Thurgau', 'Thurgau AOC', 'Thurgovie'],
    ),
    (
        'ch-ticino-whether-or-not-preceded-by-rosso-del-bianco-del-or-rosato-del', 'Ticino', 'AOC cantonale',
        'Canton Ticino', 'Red, white and rosé',
        'Canton of Ticino, Italian-speaking southern Switzerland (registered alongside Rosso del Ticino, Bianco del Ticino and Rosato del Ticino DOC; federal AOC directory, 1 January 2026)',
        [
            {'id': 'ch-rosso-del-ticino', 'why': 'Red-wine Ticino cantonal DOC'},
            {'id': 'ch-bianco-del-ticino', 'why': 'White-wine Ticino cantonal DOC'},
            {'id': 'ch-graubunden-grigioni', 'why': 'Adjacent Alpine cantonal AOC'},
        ],
        ['Ticino', 'Ticino DOC', 'Ticino AOC', 'Tessin'],
    ),
    (
        'ch-bianco-del-ticino', 'Bianco del Ticino', 'AOC cantonale', 'Canton Ticino', 'White',
        'Canton of Ticino, southern Switzerland — white-wine cantonal DOC listed separately in the Swiss federal AOC directory (1 January 2026)',
        [
            {'id': 'ch-ticino-whether-or-not-preceded-by-rosso-del-bianco-del-or-rosato-del', 'why': 'Parent Ticino cantonal DOC'},
            {'id': 'ch-rosso-del-ticino', 'why': 'Red-wine Ticino cantonal DOC'},
            {'id': 'ch-rosato-del-ticino', 'why': 'Rosé-wine Ticino cantonal DOC'},
        ],
        ['Bianco del Ticino', 'Bianco del Ticino DOC', 'Bianco del Ticino AOC'],
    ),
    (
        'ch-rosato-del-ticino', 'Rosato del Ticino', 'AOC cantonale', 'Canton Ticino', 'Rosé',
        'Canton of Ticino, southern Switzerland — rosé-wine cantonal DOC listed separately in the Swiss federal AOC directory (1 January 2026)',
        [
            {'id': 'ch-ticino-whether-or-not-preceded-by-rosso-del-bianco-del-or-rosato-del', 'why': 'Parent Ticino cantonal DOC'},
            {'id': 'ch-rosso-del-ticino', 'why': 'Red-wine Ticino cantonal DOC'},
            {'id': 'ch-bianco-del-ticino', 'why': 'White-wine Ticino cantonal DOC'},
        ],
        ['Rosato del Ticino', 'Rosato del Ticino DOC', 'Rosato del Ticino AOC'],
    ),
    (
        'ch-rosso-del-ticino', 'Rosso del Ticino', 'AOC cantonale', 'Canton Ticino', 'Red',
        'Canton of Ticino, southern Switzerland — red-wine cantonal DOC listed separately in the Swiss federal AOC directory (1 January 2026)',
        [
            {'id': 'ch-ticino-whether-or-not-preceded-by-rosso-del-bianco-del-or-rosato-del', 'why': 'Parent Ticino cantonal DOC'},
            {'id': 'ch-bianco-del-ticino', 'why': 'White-wine Ticino cantonal DOC'},
            {'id': 'ch-rosato-del-ticino', 'why': 'Rosé-wine Ticino cantonal DOC'},
        ],
        ['Rosso del Ticino', 'Rosso del Ticino DOC', 'Rosso del Ticino AOC'],
    ),
    (
        'ch-uri', 'Uri', 'AOC cantonale', 'Canton Uri', 'Red, white and rosé',
        'Canton of Uri, Alpine central Switzerland (federal AOC directory, 1 January 2026)',
        [
            {'id': 'ch-schwyz', 'why': 'Adjacent central Swiss cantonal AOC'},
            {'id': 'ch-nidwalden', 'why': 'Adjacent central Swiss cantonal AOC'},
            {'id': 'ch-ticino-whether-or-not-preceded-by-rosso-del-bianco-del-or-rosato-del', 'why': 'Southern Alpine neighbouring cantonal DOC'},
        ],
        ['Uri', 'Uri AOC', 'Canton Uri'],
    ),
    (
        'ch-zug', 'Zug', 'AOC cantonale', 'Canton Zug', 'Red, white and rosé',
        'Canton of Zug, central Switzerland (federal AOC directory, 1 January 2026)',
        [
            {'id': 'ch-zurich', 'why': 'Adjacent northern cantonal AOC'},
            {'id': 'ch-schwyz', 'why': 'Adjacent central Swiss cantonal AOC'},
            {'id': 'ch-luzern', 'why': 'Adjacent central Swiss cantonal AOC'},
        ],
        ['Zug', 'Zug AOC', 'Zoug'],
    ),
    (
        'ch-zurich', 'Zürich', 'AOC cantonale', 'Canton Zürich', 'Red, white and rosé',
        'Canton of Zürich, northern Switzerland (which also shares the intercantonal Zürichsee AOC; federal AOC directory, 1 January 2026)',
        [
            {'id': 'ch-zurichsee', 'why': 'Intercantonal Lake Zürich regional AOC'},
            {'id': 'ch-schaffhausen', 'why': 'Adjacent northern Swiss cantonal AOC'},
            {'id': 'ch-aargau', 'why': 'Adjacent northern Swiss cantonal AOC'},
        ],
        ['Zürich', 'Zurich', 'Zürich AOC', 'Zurich AOC'],
    ),
    # --- 11 Regional AOCs (AOC régionale) ---
    (
        'ch-cheyres', 'Cheyres', 'AOC régionale', 'Canton Fribourg / Freiburg', 'Red, white and rosé',
        'Cheyres winegrowing area on the southeastern shore of Lake Neuchâtel, Canton Fribourg / Freiburg (federal AOC directory, 1 January 2026)',
        [
            {'id': 'ch-vully', 'why': 'Fellow Fribourg / Vaud regional Three Lakes AOC'},
            {'id': 'ch-neuchatel', 'why': 'Lake Neuchâtel cantonal AOC across the lake'},
            {'id': 'ch-vaud', 'why': 'Adjacent western Swiss cantonal AOC'},
        ],
        ['Cheyres', 'Cheyres AOC', 'Cheyres Fribourg'],
    ),
    (
        'ch-vully', 'Vully', 'AOC régionale', 'Intercantonal (Vaud & Fribourg / Freiburg)', 'Red, white and rosé',
        'Mont Vully winegrowing slopes overlooking Lake Murten / Morat, registered as an intercantonal regional AOC in both Vaud and Fribourg / Freiburg (federal AOC directory, 1 January 2026)',
        [
            {'id': 'ch-vaud', 'why': 'Co-registering Vaud cantonal AOC'},
            {'id': 'ch-cheyres', 'why': 'Fellow Fribourg regional Three Lakes AOC'},
            {'id': 'ch-neuchatel', 'why': 'Neighbouring Three Lakes cantonal AOC'},
        ],
        ['Vully', 'Vully AOC', 'Mont Vully'],
    ),
    (
        'ch-zurichsee', 'Zürichsee', 'AOC régionale', 'Intercantonal (Zürich & Schwyz)', 'Red, white and rosé',
        'Lake Zürich vineyard slopes, registered as an intercantonal regional AOC in both Zürich and Schwyz (federal AOC directory, 1 January 2026)',
        [
            {'id': 'ch-zurich', 'why': 'Co-registering Zürich cantonal AOC'},
            {'id': 'ch-schwyz', 'why': 'Co-registering Schwyz cantonal AOC'},
            {'id': 'ch-zug', 'why': 'Adjacent central Swiss cantonal AOC'},
        ],
        ['Zürichsee', 'Zurichsee', 'Zürichsee AOC', 'Lake Zurich AOC'],
    ),
    (
        'ch-thunersee', 'Thunersee', 'AOC régionale', 'Canton Bern / Berne', 'Red, white and rosé',
        'Lake Thun vineyard area in Canton Bern / Berne (federal AOC directory, 1 January 2026)',
        [
            {'id': 'ch-bern-berne', 'why': 'Parent Bern / Berne cantonal AOC'},
            {'id': 'ch-bielersee-lac-de-bienne', 'why': 'Fellow Bernese lakeside regional AOC'},
            {'id': 'ch-valais-wallis', 'why': 'Southern Alpine cantonal AOC across the Bernese Alps'},
        ],
        ['Thunersee', 'Thunersee AOC', 'Lac de Thoune', 'Lake Thun'],
    ),
    (
        'ch-bonvillars', 'Bonvillars', 'AOC régionale', 'Canton Vaud', 'Red, white and rosé',
        'Bonvillars regional winegrowing area on the northwestern shore of Lake Neuchâtel, Canton Vaud (federal AOC directory, 1 January 2026)',
        [
            {'id': 'ch-vaud', 'why': 'Parent Vaud cantonal AOC'},
            {'id': 'ch-cotes-de-l-orbe', 'why': 'Adjacent northern Vaud regional AOC'},
            {'id': 'ch-neuchatel', 'why': 'Adjacent Lake Neuchâtel cantonal AOC'},
        ],
        ['Bonvillars', 'Bonvillars AOC', 'Bonvillars Vaud'],
    ),
    (
        'ch-calamin', 'Calamin', 'AOC régionale', 'Canton Vaud', 'Red, white and rosé',
        'Calamin Grand Cru terraced vineyard area within Lavaux on Lake Geneva, Canton Vaud (federal AOC directory, 1 January 2026)',
        [
            {'id': 'ch-lavaux', 'why': 'Encompassing Lavaux regional AOC'},
            {'id': 'ch-dezaley', 'why': 'Adjacent Lavaux Grand Cru regional AOC'},
            {'id': 'ch-vaud', 'why': 'Parent Vaud cantonal AOC'},
        ],
        ['Calamin', 'Calamin AOC', 'Calamin Grand Cru'],
    ),
    (
        'ch-chablais', 'Chablais', 'AOC régionale', 'Canton Vaud', 'Red, white and rosé',
        'Vaudois Chablais alpine Rhône Valley vineyards south-east of Lake Geneva, Canton Vaud (federal AOC directory, 1 January 2026)',
        [
            {'id': 'ch-vaud', 'why': 'Parent Vaud cantonal AOC'},
            {'id': 'ch-lavaux', 'why': 'Adjacent Lake Geneva Vaud regional AOC'},
            {'id': 'ch-valais-wallis', 'why': 'Upstream Rhône Valley cantonal AOC'},
        ],
        ['Chablais', 'Chablais AOC', 'Chablais Vaud'],
    ),
    (
        'ch-cotes-de-l-orbe', 'Côtes-de-l’Orbe', 'AOC régionale', 'Canton Vaud', 'Red, white and rosé',
        'Côtes-de-l’Orbe regional winegrowing area between Lake Geneva and Lake Neuchâtel, Canton Vaud (federal AOC directory, 1 January 2026)',
        [
            {'id': 'ch-vaud', 'why': 'Parent Vaud cantonal AOC'},
            {'id': 'ch-bonvillars', 'why': 'Adjacent northern Vaud regional AOC'},
            {'id': 'ch-la-cote', 'why': 'Southern Lake Geneva Vaud regional AOC'},
        ],
        ['Côtes-de-l’Orbe', "Côtes-de-l'Orbe", 'Cotes de l Orbe', 'Cotes-de-l-Orbe AOC'],
    ),
    (
        'ch-dezaley', 'Dézaley', 'AOC régionale', 'Canton Vaud', 'Red, white and rosé',
        'Dézaley Grand Cru steep terraced vineyard slopes within Lavaux overlooking Lake Geneva, Canton Vaud (federal AOC directory, 1 January 2026)',
        [
            {'id': 'ch-lavaux', 'why': 'Encompassing Lavaux regional AOC'},
            {'id': 'ch-calamin', 'why': 'Adjacent Lavaux Grand Cru regional AOC'},
            {'id': 'ch-dezaley-marsens', 'why': 'Neighbouring Dézaley-Marsens regional AOC'},
        ],
        ['Dézaley', 'Dezaley', 'Dézaley AOC', 'Dézaley Grand Cru'],
    ),
    (
        'ch-dezaley-marsens', 'Dézaley-Marsens', 'AOC régionale', 'Canton Vaud', 'Red, white and rosé',
        'Dézaley-Marsens vineyard area within Lavaux overlooking Lake Geneva, Canton Vaud (federal AOC directory, 1 January 2026)',
        [
            {'id': 'ch-dezaley', 'why': 'Adjacent Dézaley regional AOC'},
            {'id': 'ch-lavaux', 'why': 'Encompassing Lavaux regional AOC'},
            {'id': 'ch-vaud', 'why': 'Parent Vaud cantonal AOC'},
        ],
        ['Dézaley-Marsens', 'Dezaley-Marsens', 'Dezaley Marsens AOC'],
    ),
    (
        'ch-la-cote', 'La Côte', 'AOC régionale', 'Canton Vaud', 'Red, white and rosé',
        'La Côte regional winegrowing slopes along the northern shore of Lake Geneva between Nyon and Lausanne, Canton Vaud (federal AOC directory, 1 January 2026)',
        [
            {'id': 'ch-vaud', 'why': 'Parent Vaud cantonal AOC'},
            {'id': 'ch-lavaux', 'why': 'Adjacent eastern Lake Geneva Vaud regional AOC'},
            {'id': 'ch-geneve', 'why': 'Adjacent western Lake Geneva cantonal AOC'},
        ],
        ['La Côte', 'La Cote', 'La Côte AOC', 'La Côte Vaud'],
    ),
]


def apply_regions_and_search():
    sp = ROOT / 'data/web/search.json'
    sj = json.loads(sp.read_text('utf8'))
    by_s = {(x['k'], x['id']): x for x in sj}

    for (rid, local, lvl_label, canton_label, _colour, area_txt, _trylist, aliases) in CH_PACK1:
        p = ROOT / f'data/regions/{rid}.json'
        d = json.loads(p.read_text('utf8'))
        d['history'] = {
            'text': (
                f'{local} is a statutory Swiss {lvl_label} ({canton_label}), recorded in the Swiss Federal '
                f'Directory of Wine AOCs (OFAG/BLW, 1 January 2026) under Article 25 of the Federal Wine '
                f'Ordinance (Ordonnance sur le vin, RS 916.140), covering {area_txt}.'
            ),
            'key_dates': [
                {'year': 2007, 'event': 'Federal Wine Ordinance (Ordonnance sur le vin, RS 916.140) enacted governing Switzerland’s federal AOC directory'},
            ],
            'sources': SRCS_CH,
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
            if rid == 'ch-jura':
                se['t'] = 'Jura AOC'

    if ('region', 'fr-cotes-du-jura') in by_s:
        by_s['region', 'fr-cotes-du-jura']['w'] = max(by_s['region', 'fr-cotes-du-jura'].get('w', 0), 1)
    sp.write_text(json.dumps(sj, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    apply_regions_and_search()
    print(f'{len(CH_PACK1)} Switzerland Pack 1 AOC regions updated')
