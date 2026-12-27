"""Tier 9, ninth list (France 132), group 54 (27 Dec 2026): seventeen Alsace Grand Cru AOCs III (911 curated total — completes all French data/somm regions).

Run after t9_fr_g53.py, before build_curated.py. Safe to run again: every value is set, not appended.
All EU eAmbrosia records cited here were read on 27 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

S = lambda url, title, pub, tier='official': {'url': url, 'title': title, 'publisher': pub, 'accessed': '2026-12-27', 'tier': tier}

EAMB = lambda code, title: S(
    'https://ec.europa.eu/agriculture/eambrosia/geographical-indications-register/',
    f'{title} ({code}, EU eAmbrosia register)',
    'European Commission, DG AGRI (eAmbrosia)'
)

EU_ROS = EAMB('PDO-FR-A0341', 'Alsace grand cru Rosacker')
EU_SAE = EAMB('PDO-FR-A0375', 'Alsace grand cru Saering')
EU_SCL = EAMB('PDO-FR-A0415', 'Alsace grand cru Schlossberg')
EU_SHO = EAMB('PDO-FR-A0418', 'Alsace grand cru Schoenenbourg')
EU_SOM = EAMB('PDO-FR-A0416', 'Alsace grand cru Sommerberg')
EU_SON = EAMB('PDO-FR-A0625', 'Alsace grand cru Sonnenglanz')
EU_SPI = EAMB('PDO-FR-A0345', 'Alsace grand cru Spiegel')
EU_SPO = EAMB('PDO-FR-A0628', 'Alsace grand cru Sporen')
EU_STE = EAMB('PDO-FR-A0344', 'Alsace grand cru Steinert')
EU_STG = EAMB('PDO-FR-A0630', 'Alsace grand cru Steingrubler')
EU_STK = EAMB('PDO-FR-A0636', 'Alsace grand cru Steinklotz')
EU_VOR = EAMB('PDO-FR-A0632', 'Alsace grand cru Vorbourg')
EU_WIE = EAMB('PDO-FR-A0638', 'Alsace grand cru Wiebelsberg')
EU_WIN = EAMB('PDO-FR-A0633', 'Alsace grand cru Wineck-Schlossberg')
EU_WZB = EAMB('PDO-FR-A0641', 'Alsace grand cru Winzenberg')
EU_ZIN = EAMB('PDO-FR-A0635', 'Alsace grand cru Zinnkoepflé')
EU_ZOT = EAMB('PDO-FR-A0916', 'Alsace grand cru Zotzenberg')

FR_G54 = {
    'fr-alsace-grand-cru-rosacker': {
        'year': None,
        'history': (
            'Alsace grand cru Rosacker is a single-vineyard white AOC on east-facing dolomitic limestone and marl slopes in Hunawihr, Haut-Rhin (EU PDO-FR-A0341). It produces taut, stony-mineral dry and aromatic white wines from Riesling, Gewurztraminer, Pinot Gris or Muscat, plus Vendanges tardives and Sélection de grains nobles.',
            [('EU PDO', 'Alsace Grand Cru single-site AOC registered on EU eAmbrosia (PDO-FR-A0341)')],
            [EU_ROS]
        ),
        'search': ['Rosacker', 'Grand Cru Rosacker'],
    },
    'fr-alsace-grand-cru-saering': {
        'year': None,
        'history': (
            'Alsace grand cru Saering is a single-vineyard white AOC on southeast-facing marl-limestone and sandstone slopes in Guebwiller, Haut-Rhin (EU PDO-FR-A0375). It yields crisp, finely poised white wines from Riesling, Gewurztraminer, Pinot Gris or Muscat, plus Vendanges tardives and Sélection de grains nobles.',
            [('EU PDO', 'Alsace Grand Cru single-site AOC registered on EU eAmbrosia (PDO-FR-A0375)')],
            [EU_SAE]
        ),
        'search': ['Saering', 'Grand Cru Saering'],
    },
    'fr-alsace-grand-cru-schlossberg': {
        'year': None,
        'history': (
            'Alsace grand cru Schlossberg is a single-vineyard white AOC on steep terraced south-facing biotite-granite slopes in Kaysersberg and Kientzheim, Haut-Rhin (EU PDO-FR-A0415). Granitic sand produces incisive, floral-mineral white wines from Riesling, Gewurztraminer, Pinot Gris or Muscat, plus Vendanges tardives and Sélection de grains nobles.',
            [('EU PDO', 'Alsace Grand Cru single-site AOC registered on EU eAmbrosia (PDO-FR-A0415)')],
            [EU_SCL]
        ),
        'search': ['Schlossberg', 'Grand Cru Schlossberg'],
    },
    'fr-alsace-grand-cru-schoenenbourg': {
        'year': None,
        'history': (
            'Alsace grand cru Schoenenbourg is a single-vineyard white AOC on steep south-facing gypsum-marl and sandstone slopes in Riquewihr and Zellenberg, Haut-Rhin (EU PDO-FR-A0418). It yields deep, long-lived mineral and aromatic white wines from Riesling, Gewurztraminer, Pinot Gris or Muscat, plus Vendanges tardives and Sélection de grains nobles.',
            [('EU PDO', 'Alsace Grand Cru single-site AOC registered on EU eAmbrosia (PDO-FR-A0418)')],
            [EU_SHO]
        ),
        'search': ['Schoenenbourg', 'Grand Cru Schoenenbourg'],
    },
    'fr-alsace-grand-cru-sommerberg': {
        'year': None,
        'history': (
            'Alsace grand cru Sommerberg is a single-vineyard white AOC on steep south-facing granitic slopes in Niedermorschwihr and Katzenthal, Haut-Rhin (EU PDO-FR-A0416). Sun-drenched granite produces racy, crystalline white wines from Riesling, Gewurztraminer, Pinot Gris or Muscat, plus Vendanges tardives and Sélection de grains nobles.',
            [('EU PDO', 'Alsace Grand Cru single-site AOC registered on EU eAmbrosia (PDO-FR-A0416)')],
            [EU_SOM]
        ),
        'search': ['Sommerberg', 'Grand Cru Sommerberg'],
    },
    'fr-alsace-grand-cru-sonnenglanz': {
        'year': None,
        'history': (
            'Alsace grand cru Sonnenglanz is a single-vineyard white AOC on southeast-facing limestone-conglomerate and marl hills in Beblenheim, Haut-Rhin (EU PDO-FR-A0625). It produces ripe, spice-accented white wines from Riesling, Gewurztraminer, Pinot Gris or Muscat, plus Vendanges tardives and Sélection de grains nobles.',
            [('EU PDO', 'Alsace Grand Cru single-site AOC registered on EU eAmbrosia (PDO-FR-A0625)')],
            [EU_SON]
        ),
        'search': ['Sonnenglanz', 'Grand Cru Sonnenglanz'],
    },
    'fr-alsace-grand-cru-spiegel': {
        'year': None,
        'history': (
            'Alsace grand cru Spiegel is a single-vineyard white AOC on east-facing sandstone-clay and marl slopes in Bergholtz and Guebwiller, Haut-Rhin (EU PDO-FR-A0345). It produces fresh, rounded white wines from Riesling, Gewurztraminer, Pinot Gris or Muscat, plus Vendanges tardives and Sélection de grains nobles.',
            [('EU PDO', 'Alsace Grand Cru single-site AOC registered on EU eAmbrosia (PDO-FR-A0345)')],
            [EU_SPI]
        ),
        'search': ['Spiegel', 'Grand Cru Spiegel'],
    },
    'fr-alsace-grand-cru-sporen': {
        'year': None,
        'history': (
            'Alsace grand cru Sporen is a single-vineyard white AOC on deep clay-marl slopes south of Riquewihr in Haut-Rhin (EU PDO-FR-A0628). Its rich marl soils yield opulent, spice-laden white wines from Riesling, Gewurztraminer, Pinot Gris or Muscat, plus Vendanges tardives and Sélection de grains nobles.',
            [('EU PDO', 'Alsace Grand Cru single-site AOC registered on EU eAmbrosia (PDO-FR-A0628)')],
            [EU_SPO]
        ),
        'search': ['Sporen', 'Grand Cru Sporen'],
    },
    'fr-alsace-grand-cru-steinert': {
        'year': None,
        'history': (
            'Alsace grand cru Steinert is a single-vineyard white AOC on stony east-to-southeast-facing oolitic limestone slopes in Pfaffenheim and Westhalten, Haut-Rhin (EU PDO-FR-A0344). It produces crisp, chalky-mineral white wines from Riesling, Gewurztraminer, Pinot Gris or Muscat, plus Vendanges tardives and Sélection de grains nobles.',
            [('EU PDO', 'Alsace Grand Cru single-site AOC registered on EU eAmbrosia (PDO-FR-A0344)')],
            [EU_STE]
        ),
        'search': ['Steinert', 'Grand Cru Steinert'],
    },
    'fr-alsace-grand-cru-steingrubler': {
        'year': None,
        'history': (
            'Alsace grand cru Steingrubler is a single-vineyard white AOC on southeast-facing marl-limestone and granite-alluvium slopes in Wettolsheim, Haut-Rhin (EU PDO-FR-A0630). It produces balanced, floral-mineral white wines from Riesling, Gewurztraminer, Pinot Gris or Muscat, plus Vendanges tardives and Sélection de grains nobles.',
            [('EU PDO', 'Alsace Grand Cru single-site AOC registered on EU eAmbrosia (PDO-FR-A0630)')],
            [EU_STG]
        ),
        'search': ['Steingrubler', 'Grand Cru Steingrubler'],
    },
    'fr-alsace-grand-cru-steinklotz': {
        'year': None,
        'history': (
            'Alsace grand cru Steinklotz is the northernmost Alsace Grand Cru AOC, set on south-facing dolomitic limestone slopes in Marlenheim, Bas-Rhin (EU PDO-FR-A0636). It yields structured, lively white wines from Riesling, Gewurztraminer, Pinot Gris or Muscat, plus Vendanges tardives and Sélection de grains nobles.',
            [('EU PDO', 'Alsace Grand Cru single-site AOC registered on EU eAmbrosia (PDO-FR-A0636)')],
            [EU_STK]
        ),
        'search': ['Steinklotz', 'Grand Cru Steinklotz'],
    },
    'fr-alsace-grand-cru-vorbourg': {
        'year': None,
        'history': (
            'Alsace grand cru Vorbourg is a single-vineyard white AOC on warm south-to-southeast-facing calcareous-marl and sandstone slopes in Rouffach and Westhalten, Haut-Rhin (EU PDO-FR-A0632). It produces full-bodied, aromatic white wines from Riesling, Gewurztraminer, Pinot Gris or Muscat, plus Vendanges tardives and Sélection de grains nobles.',
            [('EU PDO', 'Alsace Grand Cru single-site AOC registered on EU eAmbrosia (PDO-FR-A0632)')],
            [EU_VOR]
        ),
        'search': ['Vorbourg', 'Grand Cru Vorbourg'],
    },
    'fr-alsace-grand-cru-wiebelsberg': {
        'year': None,
        'history': (
            'Alsace grand cru Wiebelsberg is a single-vineyard white AOC on south-facing pink Vosges sandstone slopes in Andlau, Bas-Rhin (EU PDO-FR-A0638). Light, warm sandstone yields delicate, citrus-scented white wines from Riesling, Gewurztraminer, Pinot Gris or Muscat, plus Vendanges tardives and Sélection de grains nobles.',
            [('EU PDO', 'Alsace Grand Cru single-site AOC registered on EU eAmbrosia (PDO-FR-A0638)')],
            [EU_WIE]
        ),
        'search': ['Wiebelsberg', 'Grand Cru Wiebelsberg'],
    },
    'fr-alsace-grand-cru-wineck-schlossberg': {
        'year': None,
        'history': (
            'Alsace grand cru Wineck-Schlossberg is a single-vineyard white AOC on steep south-facing granitic slopes in Katzenthal and Ammerschwihr, Haut-Rhin (EU PDO-FR-A0633). It produces floral, mineral white wines from Riesling, Gewurztraminer, Pinot Gris or Muscat, plus Vendanges tardives and Sélection de grains nobles.',
            [('EU PDO', 'Alsace Grand Cru single-site AOC registered on EU eAmbrosia (PDO-FR-A0633)')],
            [EU_WIN]
        ),
        'search': ['Wineck-Schlossberg', 'Wineck Schlossberg', 'Grand Cru Wineck-Schlossberg'],
    },
    'fr-alsace-grand-cru-winzenberg': {
        'year': None,
        'history': (
            'Alsace grand cru Winzenberg is a single-vineyard white AOC on south-facing granitic hillsides in Blienschwiller, Bas-Rhin (EU PDO-FR-A0641). It yields crisp, finely aromatic white wines from Riesling, Gewurztraminer, Pinot Gris or Muscat, plus Vendanges tardives and Sélection de grains nobles.',
            [('EU PDO', 'Alsace Grand Cru single-site AOC registered on EU eAmbrosia (PDO-FR-A0641)')],
            [EU_WZB]
        ),
        'search': ['Winzenberg', 'Grand Cru Winzenberg'],
    },
    'fr-alsace-grand-cru-zinnkoepfle': {
        'year': None,
        'history': (
            'Alsace grand cru Zinnkoepflé is a high-elevation single-vineyard white AOC in a south-facing calcareous-sandstone amphitheatre in Soultzmatt and Westhalten, Haut-Rhin (EU PDO-FR-A0635). It produces intensely aromatic, vibrant white wines from Riesling, Gewurztraminer, Pinot Gris or Muscat, plus Vendanges tardives and Sélection de grains nobles.',
            [('EU PDO', 'Alsace Grand Cru single-site AOC registered on EU eAmbrosia (PDO-FR-A0635)')],
            [EU_ZIN]
        ),
        'search': ['Zinnkoepfle', 'Zinnkoepflé', 'Grand Cru Zinnkoepfle'],
    },
    'fr-alsace-grand-cru-zotzenberg': {
        'year': None,
        'history': (
            'Alsace grand cru Zotzenberg is a single-vineyard white AOC on marl-limestone slopes in Mittelbergheim, Bas-Rhin (EU PDO-FR-A0916). It is the only Alsace Grand Cru specification that authorizes Sylvaner alongside Riesling, Gewurztraminer and Pinot Gris, producing dry, aromatic and late-harvest white wines.',
            [('EU PDO', 'Alsace Grand Cru single-site AOC registered on EU eAmbrosia (PDO-FR-A0916)')],
            [EU_ZOT]
        ),
        'search': ['Zotzenberg', 'Grand Cru Zotzenberg'],
    },
}


def apply(rid, x):
    p = f'data/regions/{rid}.json'
    d = load(p)
    text, dates, src = x['history']
    d['history'] = {'text': text, 'key_dates': [{'year': a, 'event': b} for a, b in dates], 'sources': src}
    if x['year'] is not None:
        y, note, s = x['year']
        d['classification']['year_created'] = {'value': y, 'unit': 'year', 'sources': [s], 'note': note}
        if isinstance(d.get('gaps'), dict) and isinstance(d['gaps'].get('items'), list):
            d['gaps']['items'] = [g for g in d['gaps']['items'] if g.get('what') != 'Year the name was first recognised']
    d['completeness']['missing'] = [m for m in d['completeness']['missing'] if m in ('boundary', 'hierarchy')] + ['sommelier layer', 'soil units from an official soil map']
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')


def search_names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, x in FR_G54.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in FR_G54.items():
        apply(rid, x)
    search_names()
    print(len(FR_G54), 'regions')
