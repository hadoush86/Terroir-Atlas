"""Tier 13, Switzerland Pack 3 — Final 32 UK-GI-protected Swiss cantonal commune & traditional
wine names, group 188 (31 Dec 2026): +32 curated guides (2,208 curated total; SWITZERLAND
95/95 100% COMPLETE).

Covers all 32 remaining uncurated Swiss entries — registered as Geographical Indications (GIs)
in the UK Protected Food and Drink Names register (DEFRA, GOV.UK, 31 December 2020, under the
UK–Switzerland trade agreement) and used in Switzerland alongside their parent cantonal AOC
(not listed as separate AOCs in the 1 January 2026 OFAG/BLW Federal Directory of Wine AOCs):
  - Neuchâtel commune / locality designations (22, parent ch-neuchatel):
      Auvernier, Bevaix, Bôle, Boudry, Champréveyres, Chez-le-Bart, Colombier,
      Corcelles-Cormondrèche, Cornaux, Cortaillod, Cressier, Entre-deux-Lacs, Fresens,
      Hauterive, La Béroche, La Coudre, Le Landeron, Peseux, Saint-Aubin-Sauges,
      Saint-Blaise, Vaumarcus, Ville de Neuchâtel
  - Valais traditional wine names (7, parent ch-valais-wallis):
      Dôle, Ermitage du Valais (Ermitage du Valais / Hermitage du Valais), Fendant, Goron,
      Johannisberg du Valais, Malvoisie du Valais, Païen (Païen / Heida)
  - Vaud traditional wine names (2, parent ch-vaud):
      Dorin, Salvagnin
  - Ticino traditional wine name (1, parent ch-ticino-...):
      Nostrano

Sources (official only, accessed 2026-12-31):
  - UK Protected geographical food and drink names register (Wines, registered 31 December 2020,
    UK–Switzerland trade agreement), Department for Environment, Food & Rural Affairs (DEFRA), GOV.UK
  - Répertoire suisse des appellations d'origine contrôlée (AOC), Situation au 1er janvier 2026
    (Art. 25 Ordonnance sur le vin, RS 916.140), Office fédéral de l'agriculture (OFAG/BLW)
  - Wine — Swiss wine legislation and AOC register (Ordonnance sur le vin, RS 916.140),
    Federal Office for Agriculture (FOAG/BLW), Switzerland

Run after t13_ch2_g187.py, before build_curated.py. Safe to run again: idempotent.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT
from t13_ch1_g186 import ACC_CH, CH_BLW_DIR, CH_BLW_WINE

TICINO_ID = 'ch-ticino-whether-or-not-preceded-by-rosso-del-bianco-del-or-rosato-del'


def uk_gi_src(slug, label):
    return {
        'url': f'https://www.gov.uk/protected-food-drink-names/{slug}',
        'title': f'Protected geographical food and drink names: {label} (Wines GI, registered 31 December 2020)',
        'publisher': 'Department for Environment, Food & Rural Affairs (DEFRA), GOV.UK',
        'accessed': ACC_CH,
        'tier': 'official',
    }


def srcs_for(slug, label):
    return [uk_gi_src(slug, label), CH_BLW_DIR, CH_BLW_WINE]


CH_UKGI_NO_GRAPE = (
    'Neither the UK Geographical Indication register (DEFRA, GOV.UK) nor the OFAG/BLW Swiss '
    'federal AOC directory lists a single grape list for this designation; authorised cultivars '
    'are set in the parent cantonal wine regulation under Switzerland’s Federal Wine Ordinance (RS 916.140).'
)

# Each entry:
#   id, local, uk_slug, uk_reg_name, kind_label, canton_label, parent_id, parent_aoc, area_txt, try_list, aliases
CH_PACK3 = [
    # --- 22 Neuchâtel commune / locality designations (parent ch-neuchatel) ---
    (
        'ch-auvernier', 'Auvernier', 'auvernier', 'Auvernier',
        'Neuchâtel commune / locality designation', 'Canton Neuchâtel', 'ch-neuchatel', 'AOC Neuchâtel',
        'Auvernier locality on the northwestern shore of Lake Neuchâtel, Canton Neuchâtel',
        [
            {'id': 'ch-neuchatel', 'why': 'Parent Canton Neuchâtel cantonal AOC'},
            {'id': 'ch-colombier', 'why': 'Adjacent Neuchâtel lakeside commune designation'},
            {'id': 'ch-cortaillod', 'why': 'Neighbouring Neuchâtel lakeside commune designation'},
        ],
        ['Auvernier', 'Auvernier Neuchâtel', 'Auvernier AOC'],
    ),
    (
        'ch-bevaix', 'Bevaix', 'bevaix', 'Bevaix',
        'Neuchâtel commune / locality designation', 'Canton Neuchâtel', 'ch-neuchatel', 'AOC Neuchâtel',
        'Bevaix locality on the shore of Lake Neuchâtel, Canton Neuchâtel',
        [
            {'id': 'ch-neuchatel', 'why': 'Parent Canton Neuchâtel cantonal AOC'},
            {'id': 'ch-cortaillod', 'why': 'Neighbouring Neuchâtel lakeside commune designation'},
            {'id': 'ch-boudry', 'why': 'Neighbouring Neuchâtel commune designation'},
        ],
        ['Bevaix', 'Bevaix Neuchâtel', 'Bevaix AOC'],
    ),
    (
        'ch-bole', 'Bôle', 'bole', 'Bôle',
        'Neuchâtel commune / locality designation', 'Canton Neuchâtel', 'ch-neuchatel', 'AOC Neuchâtel',
        'Bôle locality above Lake Neuchâtel, Canton Neuchâtel',
        [
            {'id': 'ch-neuchatel', 'why': 'Parent Canton Neuchâtel cantonal AOC'},
            {'id': 'ch-colombier', 'why': 'Adjacent Neuchâtel commune designation'},
            {'id': 'ch-boudry', 'why': 'Adjacent Neuchâtel commune designation'},
        ],
        ['Bôle', 'Bole', 'Bôle Neuchâtel', 'Bole AOC'],
    ),
    (
        'ch-boudry', 'Boudry', 'boudry', 'Boudry',
        'Neuchâtel commune / locality designation', 'Canton Neuchâtel', 'ch-neuchatel', 'AOC Neuchâtel',
        'Boudry locality in the Littoral of Canton Neuchâtel',
        [
            {'id': 'ch-neuchatel', 'why': 'Parent Canton Neuchâtel cantonal AOC'},
            {'id': 'ch-cortaillod', 'why': 'Adjacent Neuchâtel commune designation'},
            {'id': 'ch-bole', 'why': 'Adjacent Neuchâtel commune designation'},
        ],
        ['Boudry', 'Boudry Neuchâtel', 'Boudry AOC'],
    ),
    (
        'ch-champreveyres', 'Champréveyres', 'champreveyres', 'Champréveyres',
        'Neuchâtel commune / locality designation', 'Canton Neuchâtel', 'ch-neuchatel', 'AOC Neuchâtel',
        'Champréveyres locality on the shore of Lake Neuchâtel, Canton Neuchâtel',
        [
            {'id': 'ch-neuchatel', 'why': 'Parent Canton Neuchâtel cantonal AOC'},
            {'id': 'ch-hauterive', 'why': 'Adjacent Neuchâtel lakeside commune designation'},
            {'id': 'ch-saint-blaise', 'why': 'Neighbouring Neuchâtel lakeside commune designation'},
        ],
        ['Champréveyres', 'Champreveyres', 'Champréveyres Neuchâtel'],
    ),
    (
        'ch-chez-le-bart', 'Chez-le-Bart', 'chez-le-bart', 'Chez-le-Bart',
        'Neuchâtel commune / locality designation', 'Canton Neuchâtel', 'ch-neuchatel', 'AOC Neuchâtel',
        'Chez-le-Bart locality in La Béroche on Lake Neuchâtel, Canton Neuchâtel',
        [
            {'id': 'ch-neuchatel', 'why': 'Parent Canton Neuchâtel cantonal AOC'},
            {'id': 'ch-la-beroche', 'why': 'Encompassing Neuchâtel locality designation'},
            {'id': 'ch-saint-aubin-sauges', 'why': 'Adjacent La Béroche commune designation'},
        ],
        ['Chez-le-Bart', 'Chez le Bart', 'Chez-le-Bart Neuchâtel'],
    ),
    (
        'ch-colombier', 'Colombier', 'colombier', 'Colombier',
        'Neuchâtel commune / locality designation', 'Canton Neuchâtel', 'ch-neuchatel', 'AOC Neuchâtel',
        'Colombier locality on the shore of Lake Neuchâtel, Canton Neuchâtel',
        [
            {'id': 'ch-neuchatel', 'why': 'Parent Canton Neuchâtel cantonal AOC'},
            {'id': 'ch-auvernier', 'why': 'Adjacent Neuchâtel lakeside commune designation'},
            {'id': 'ch-bole', 'why': 'Adjacent Neuchâtel commune designation'},
        ],
        ['Colombier', 'Colombier Neuchâtel', 'Colombier AOC'],
    ),
    (
        'ch-corcelles-cormondreche', 'Corcelles-Cormondrèche', 'corcelles-cormondreche', 'Corcelles-Cormondrèche',
        'Neuchâtel commune / locality designation', 'Canton Neuchâtel', 'ch-neuchatel', 'AOC Neuchâtel',
        'Corcelles-Cormondrèche locality above Lake Neuchâtel, Canton Neuchâtel',
        [
            {'id': 'ch-neuchatel', 'why': 'Parent Canton Neuchâtel cantonal AOC'},
            {'id': 'ch-peseux', 'why': 'Adjacent Neuchâtel commune designation'},
            {'id': 'ch-auvernier', 'why': 'Adjacent Neuchâtel lakeside commune designation'},
        ],
        ['Corcelles-Cormondrèche', 'Corcelles-Cormondreche', 'Corcelles Cormondreche'],
    ),
    (
        'ch-cornaux', 'Cornaux', 'cornaux', 'Cornaux',
        'Neuchâtel commune / locality designation', 'Canton Neuchâtel', 'ch-neuchatel', 'AOC Neuchâtel',
        'Cornaux locality in eastern Canton Neuchâtel',
        [
            {'id': 'ch-neuchatel', 'why': 'Parent Canton Neuchâtel cantonal AOC'},
            {'id': 'ch-cressier', 'why': 'Adjacent eastern Neuchâtel commune designation'},
            {'id': 'ch-entre-deux-lacs', 'why': 'Neighbouring eastern Neuchâtel locality designation'},
        ],
        ['Cornaux', 'Cornaux Neuchâtel', 'Cornaux AOC'],
    ),
    (
        'ch-cortaillod', 'Cortaillod', 'cortaillod', 'Cortaillod',
        'Neuchâtel commune / locality designation', 'Canton Neuchâtel', 'ch-neuchatel', 'AOC Neuchâtel',
        'Cortaillod locality on the shore of Lake Neuchâtel, Canton Neuchâtel',
        [
            {'id': 'ch-neuchatel', 'why': 'Parent Canton Neuchâtel cantonal AOC'},
            {'id': 'ch-boudry', 'why': 'Adjacent Neuchâtel commune designation'},
            {'id': 'ch-bevaix', 'why': 'Adjacent Neuchâtel lakeside commune designation'},
        ],
        ['Cortaillod', 'Cortaillod Neuchâtel', 'Cortaillod AOC'],
    ),
    (
        'ch-cressier', 'Cressier', 'cressier', 'Cressier',
        'Neuchâtel commune / locality designation', 'Canton Neuchâtel', 'ch-neuchatel', 'AOC Neuchâtel',
        'Cressier locality in eastern Canton Neuchâtel',
        [
            {'id': 'ch-neuchatel', 'why': 'Parent Canton Neuchâtel cantonal AOC'},
            {'id': 'ch-cornaux', 'why': 'Adjacent eastern Neuchâtel commune designation'},
            {'id': 'ch-le-landeron', 'why': 'Adjacent eastern Neuchâtel commune designation'},
        ],
        ['Cressier', 'Cressier Neuchâtel', 'Cressier AOC'],
    ),
    (
        'ch-entre-deux-lacs', 'Entre-deux-Lacs', 'entre-deux-lacs', 'Entre-deux-Lacs',
        'Neuchâtel commune / locality designation', 'Canton Neuchâtel', 'ch-neuchatel', 'AOC Neuchâtel',
        'Entre-deux-Lacs area between Lake Neuchâtel and Lake Biel, Canton Neuchâtel',
        [
            {'id': 'ch-neuchatel', 'why': 'Parent Canton Neuchâtel cantonal AOC'},
            {'id': 'ch-cressier', 'why': 'Fellow eastern Neuchâtel commune designation'},
            {'id': 'ch-le-landeron', 'why': 'Fellow eastern Neuchâtel commune designation'},
        ],
        ['Entre-deux-Lacs', 'Entre deux Lacs', 'Entre-deux-Lacs Neuchâtel'],
    ),
    (
        'ch-fresens', 'Fresens', 'fresens', 'Fresens',
        'Neuchâtel commune / locality designation', 'Canton Neuchâtel', 'ch-neuchatel', 'AOC Neuchâtel',
        'Fresens locality in western Canton Neuchâtel (La Béroche)',
        [
            {'id': 'ch-neuchatel', 'why': 'Parent Canton Neuchâtel cantonal AOC'},
            {'id': 'ch-la-beroche', 'why': 'Encompassing western Neuchâtel locality designation'},
            {'id': 'ch-saint-aubin-sauges', 'why': 'Adjacent western Neuchâtel commune designation'},
        ],
        ['Fresens', 'Fresens Neuchâtel', 'Fresens AOC'],
    ),
    (
        'ch-hauterive', 'Hauterive', 'hauterive', 'Hauterive',
        'Neuchâtel commune / locality designation', 'Canton Neuchâtel', 'ch-neuchatel', 'AOC Neuchâtel',
        'Hauterive locality on the shore of Lake Neuchâtel, Canton Neuchâtel',
        [
            {'id': 'ch-neuchatel', 'why': 'Parent Canton Neuchâtel cantonal AOC'},
            {'id': 'ch-saint-blaise', 'why': 'Adjacent Neuchâtel lakeside commune designation'},
            {'id': 'ch-champreveyres', 'why': 'Adjacent Neuchâtel lakeside locality designation'},
        ],
        ['Hauterive', 'Hauterive Neuchâtel', 'Hauterive AOC'],
    ),
    (
        'ch-la-beroche', 'La Béroche', 'la-beroche', 'La Béroche',
        'Neuchâtel commune / locality designation', 'Canton Neuchâtel', 'ch-neuchatel', 'AOC Neuchâtel',
        'La Béroche winegrowing area in western Canton Neuchâtel',
        [
            {'id': 'ch-neuchatel', 'why': 'Parent Canton Neuchâtel cantonal AOC'},
            {'id': 'ch-saint-aubin-sauges', 'why': 'Fellow La Béroche commune designation'},
            {'id': 'ch-vaumarcus', 'why': 'Neighbouring western Neuchâtel commune designation'},
        ],
        ['La Béroche', 'La Beroche', 'La Béroche Neuchâtel'],
    ),
    (
        'ch-la-coudre', 'La Coudre', 'la-coudre', 'La Coudre',
        'Neuchâtel commune / locality designation', 'Canton Neuchâtel', 'ch-neuchatel', 'AOC Neuchâtel',
        'La Coudre locality on the eastern edge of Neuchâtel, Canton Neuchâtel',
        [
            {'id': 'ch-neuchatel', 'why': 'Parent Canton Neuchâtel cantonal AOC'},
            {'id': 'ch-ville-de-neuchatel', 'why': 'Adjacent Neuchâtel city designation'},
            {'id': 'ch-hauterive', 'why': 'Adjacent Neuchâtel lakeside commune designation'},
        ],
        ['La Coudre', 'La Coudre Neuchâtel', 'La Coudre AOC'],
    ),
    (
        'ch-le-landeron', 'Le Landeron', 'le-landeron', 'Le Landeron',
        'Neuchâtel commune / locality designation', 'Canton Neuchâtel', 'ch-neuchatel', 'AOC Neuchâtel',
        'Le Landeron locality at the eastern end of Canton Neuchâtel near Lake Biel',
        [
            {'id': 'ch-neuchatel', 'why': 'Parent Canton Neuchâtel cantonal AOC'},
            {'id': 'ch-cressier', 'why': 'Adjacent eastern Neuchâtel commune designation'},
            {'id': 'ch-bielersee-lac-de-bienne', 'why': 'Neighbouring Bernese Lake Biel regional AOC'},
        ],
        ['Le Landeron', 'Landeron', 'Le Landeron Neuchâtel'],
    ),
    (
        'ch-peseux', 'Peseux', 'peseux', 'Peseux',
        'Neuchâtel commune / locality designation', 'Canton Neuchâtel', 'ch-neuchatel', 'AOC Neuchâtel',
        'Peseux locality overlooking Lake Neuchâtel, Canton Neuchâtel',
        [
            {'id': 'ch-neuchatel', 'why': 'Parent Canton Neuchâtel cantonal AOC'},
            {'id': 'ch-corcelles-cormondreche', 'why': 'Adjacent Neuchâtel commune designation'},
            {'id': 'ch-ville-de-neuchatel', 'why': 'Adjacent Neuchâtel city designation'},
        ],
        ['Peseux', 'Peseux Neuchâtel', 'Peseux AOC'],
    ),
    (
        'ch-saint-aubin-sauges', 'Saint-Aubin-Sauges', 'saint-aubin-sauges', 'Saint-Aubin-Sauges',
        'Neuchâtel commune / locality designation', 'Canton Neuchâtel', 'ch-neuchatel', 'AOC Neuchâtel',
        'Saint-Aubin-Sauges locality in La Béroche on Lake Neuchâtel, Canton Neuchâtel',
        [
            {'id': 'ch-neuchatel', 'why': 'Parent Canton Neuchâtel cantonal AOC'},
            {'id': 'ch-la-beroche', 'why': 'Encompassing western Neuchâtel locality designation'},
            {'id': 'ch-chez-le-bart', 'why': 'Adjacent La Béroche locality designation'},
        ],
        ['Saint-Aubin-Sauges', 'Saint Aubin Sauges', 'St-Aubin-Sauges'],
    ),
    (
        'ch-saint-blaise', 'Saint-Blaise', 'saint-blaise', 'Saint-Blaise',
        'Neuchâtel commune / locality designation', 'Canton Neuchâtel', 'ch-neuchatel', 'AOC Neuchâtel',
        'Saint-Blaise locality on the northeastern shore of Lake Neuchâtel, Canton Neuchâtel',
        [
            {'id': 'ch-neuchatel', 'why': 'Parent Canton Neuchâtel cantonal AOC'},
            {'id': 'ch-hauterive', 'why': 'Adjacent Neuchâtel lakeside commune designation'},
            {'id': 'ch-cornaux', 'why': 'Neighbouring eastern Neuchâtel commune designation'},
        ],
        ['Saint-Blaise', 'Saint Blaise', 'St-Blaise', 'Saint-Blaise Neuchâtel'],
    ),
    (
        'ch-vaumarcus', 'Vaumarcus', 'vaumarcus', 'Vaumarcus',
        'Neuchâtel commune / locality designation', 'Canton Neuchâtel', 'ch-neuchatel', 'AOC Neuchâtel',
        'Vaumarcus locality at the western border of Canton Neuchâtel on Lake Neuchâtel',
        [
            {'id': 'ch-neuchatel', 'why': 'Parent Canton Neuchâtel cantonal AOC'},
            {'id': 'ch-la-beroche', 'why': 'Adjacent western Neuchâtel locality designation'},
            {'id': 'ch-bonvillars', 'why': 'Adjacent northern Vaud regional AOC'},
        ],
        ['Vaumarcus', 'Vaumarcus Neuchâtel', 'Vaumarcus AOC'],
    ),
    (
        'ch-ville-de-neuchatel', 'Ville de Neuchâtel', 'ville-de-neuchatel', 'Ville de Neuchâtel',
        'Neuchâtel commune / locality designation', 'Canton Neuchâtel', 'ch-neuchatel', 'AOC Neuchâtel',
        'City of Neuchâtel vineyard slopes along Lake Neuchâtel, Canton Neuchâtel',
        [
            {'id': 'ch-neuchatel', 'why': 'Parent Canton Neuchâtel cantonal AOC'},
            {'id': 'ch-la-coudre', 'why': 'Adjacent eastern Neuchâtel locality designation'},
            {'id': 'ch-peseux', 'why': 'Adjacent western Neuchâtel commune designation'},
        ],
        ['Ville de Neuchâtel', 'Ville de Neuchatel', 'Neuchâtel Ville'],
    ),

    # --- 7 Valais traditional wine names (parent ch-valais-wallis) ---
    (
        'ch-dole', 'Dôle', 'dole', 'Dôle',
        'Valais traditional wine name', 'Canton Valais / Wallis', 'ch-valais-wallis', 'AOC Valais',
        'Canton Valais / Wallis (upper Rhône Valley, southwestern Switzerland)',
        [
            {'id': 'ch-valais-wallis', 'why': 'Parent Valais / Wallis cantonal AOC'},
            {'id': 'ch-fendant', 'why': 'Fellow Valais traditional wine name'},
            {'id': 'ch-goron', 'why': 'Fellow Valais traditional wine name'},
        ],
        ['Dôle', 'Dole', 'Dôle du Valais', 'Dole du Valais'],
    ),
    (
        'ch-ermitage-du-valais', 'Ermitage du Valais', 'ermitage-du-valais-slash-hermitage-du-valais',
        'Ermitage du Valais / Hermitage du Valais',
        'Valais traditional wine name', 'Canton Valais / Wallis', 'ch-valais-wallis', 'AOC Valais',
        'Canton Valais / Wallis (upper Rhône Valley, southwestern Switzerland)',
        [
            {'id': 'ch-valais-wallis', 'why': 'Parent Valais / Wallis cantonal AOC'},
            {'id': 'ch-malvoisie-du-valais', 'why': 'Fellow Valais traditional wine name'},
            {'id': 'ch-johannisberg-du-valais', 'why': 'Fellow Valais traditional wine name'},
        ],
        ['Ermitage du Valais', 'Hermitage du Valais', 'Ermitage du Valais / Hermitage du Valais'],
    ),
    (
        'ch-fendant', 'Fendant', 'fendant', 'Fendant',
        'Valais traditional wine name', 'Canton Valais / Wallis', 'ch-valais-wallis', 'AOC Valais',
        'Canton Valais / Wallis (upper Rhône Valley, southwestern Switzerland)',
        [
            {'id': 'ch-valais-wallis', 'why': 'Parent Valais / Wallis cantonal AOC'},
            {'id': 'ch-dole', 'why': 'Fellow Valais traditional wine name'},
            {'id': 'ch-johannisberg-du-valais', 'why': 'Fellow Valais traditional wine name'},
        ],
        ['Fendant', 'Fendant du Valais', 'Fendant Valais'],
    ),
    (
        'ch-goron', 'Goron', 'goron', 'Goron',
        'Valais traditional wine name', 'Canton Valais / Wallis', 'ch-valais-wallis', 'AOC Valais',
        'Canton Valais / Wallis (upper Rhône Valley, southwestern Switzerland)',
        [
            {'id': 'ch-valais-wallis', 'why': 'Parent Valais / Wallis cantonal AOC'},
            {'id': 'ch-dole', 'why': 'Fellow Valais traditional wine name'},
            {'id': 'ch-fendant', 'why': 'Fellow Valais traditional wine name'},
        ],
        ['Goron', 'Goron du Valais', 'Goron Valais'],
    ),
    (
        'ch-johannisberg-du-valais', 'Johannisberg du Valais', 'johannisberg-du-valais', 'Johannisberg du Valais',
        'Valais traditional wine name', 'Canton Valais / Wallis', 'ch-valais-wallis', 'AOC Valais',
        'Canton Valais / Wallis (upper Rhône Valley, southwestern Switzerland)',
        [
            {'id': 'ch-valais-wallis', 'why': 'Parent Valais / Wallis cantonal AOC'},
            {'id': 'ch-fendant', 'why': 'Fellow Valais traditional wine name'},
            {'id': 'ch-malvoisie-du-valais', 'why': 'Fellow Valais traditional wine name'},
        ],
        ['Johannisberg du Valais', 'Johannisberg Valais'],
    ),
    (
        'ch-malvoisie-du-valais', 'Malvoisie du Valais', 'malvoisie-du-valais', 'Malvoisie du Valais',
        'Valais traditional wine name', 'Canton Valais / Wallis', 'ch-valais-wallis', 'AOC Valais',
        'Canton Valais / Wallis (upper Rhône Valley, southwestern Switzerland)',
        [
            {'id': 'ch-valais-wallis', 'why': 'Parent Valais / Wallis cantonal AOC'},
            {'id': 'ch-ermitage-du-valais', 'why': 'Fellow Valais traditional wine name'},
            {'id': 'ch-paien', 'why': 'Fellow Valais traditional wine name'},
        ],
        ['Malvoisie du Valais', 'Malvoisie Valais'],
    ),
    (
        'ch-paien', 'Païen', 'paien-slash-heida', 'Païen / Heida',
        'Valais traditional wine name', 'Canton Valais / Wallis', 'ch-valais-wallis', 'AOC Valais',
        'Canton Valais / Wallis (upper Rhône Valley, southwestern Switzerland)',
        [
            {'id': 'ch-valais-wallis', 'why': 'Parent Valais / Wallis cantonal AOC'},
            {'id': 'ch-johannisberg-du-valais', 'why': 'Fellow Valais traditional wine name'},
            {'id': 'ch-malvoisie-du-valais', 'why': 'Fellow Valais traditional wine name'},
        ],
        ['Païen', 'Paien', 'Heida', 'Païen / Heida', 'Paien / Heida'],
    ),

    # --- 2 Vaud traditional wine names (parent ch-vaud) ---
    (
        'ch-dorin', 'Dorin', 'dorin', 'Dorin',
        'Vaud traditional wine name', 'Canton Vaud', 'ch-vaud', 'AOC Vaud',
        'Canton Vaud (western Switzerland)',
        [
            {'id': 'ch-vaud', 'why': 'Parent Vaud cantonal AOC'},
            {'id': 'ch-salvagnin', 'why': 'Fellow Vaud traditional wine name'},
            {'id': 'ch-lavaux', 'why': 'Vaud Lake Geneva regional AOC'},
        ],
        ['Dorin', 'Dorin Vaud', 'Dorin AOC'],
    ),
    (
        'ch-salvagnin', 'Salvagnin', 'salvagnin', 'Salvagnin',
        'Vaud traditional wine name', 'Canton Vaud', 'ch-vaud', 'AOC Vaud',
        'Canton Vaud (western Switzerland)',
        [
            {'id': 'ch-vaud', 'why': 'Parent Vaud cantonal AOC'},
            {'id': 'ch-dorin', 'why': 'Fellow Vaud traditional wine name'},
            {'id': 'ch-la-cote', 'why': 'Vaud Lake Geneva regional AOC'},
        ],
        ['Salvagnin', 'Salvagnin Vaud', 'Salvagnin AOC'],
    ),

    # --- 1 Ticino traditional wine name (parent Ticino cantonal AOC) ---
    (
        'ch-nostrano', 'Nostrano', 'nostrano', 'Nostrano',
        'Ticino traditional wine name', 'Canton Ticino', TICINO_ID, 'AOC / DOC Ticino',
        'Canton Ticino (southern Switzerland)',
        [
            {'id': TICINO_ID, 'why': 'Parent Ticino cantonal AOC / DOC'},
            {'id': 'ch-rosso-del-ticino', 'why': 'Canton Ticino red DOC'},
            {'id': 'ch-bianco-del-ticino', 'why': 'Canton Ticino white DOC'},
        ],
        ['Nostrano', 'Nostrano Ticino', 'Ticino Nostrano'],
    ),
]


def apply_regions_and_search():
    sp = ROOT / 'data/web/search.json'
    sj = json.loads(sp.read_text('utf8'))
    by_s = {(x['k'], x['id']): x for x in sj}

    for (rid, local, slug, uk_reg, kind_lbl, canton_lbl, _pid, parent_aoc, area_txt, _trylist, aliases) in CH_PACK3:
        p = ROOT / f'data/regions/{rid}.json'
        d = json.loads(p.read_text('utf8'))
        srcs = srcs_for(slug, uk_reg)
        d['history'] = {
            'text': (
                f'{local} is a {kind_lbl} ({canton_lbl}) used together with {parent_aoc} in Switzerland '
                f'and registered in the UK Geographical Indication (GI) register for wines since '
                f'31 December 2020 under the UK–Switzerland trade agreement. It is not listed as a '
                f'separate AOC in the OFAG/BLW Swiss Federal Directory of Wine AOCs (1 January 2026, '
                f'Art. 25 Ordonnance sur le vin, RS 916.140).'
            ),
            'key_dates': [
                {'year': 2007, 'event': 'Federal Wine Ordinance (Ordonnance sur le vin, RS 916.140) enacted governing Switzerland’s federal AOC directory'},
                {'year': 2020, 'event': f'Registered as a protected wine Geographical Indication ({uk_reg}) in the UK GI register (31 December 2020, UK–Switzerland trade agreement)'},
            ],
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
    print(f'{len(CH_PACK3)} Switzerland Pack 3 UK-GI cantonal designations updated')
