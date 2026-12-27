"""Tier 9, ninth list (France 132), group 53 (27 Dec 2026): seventeen Alsace Grand Cru AOCs II (894 curated total).

Run after t9_fr_g52.py, before build_curated.py. Safe to run again: every value is set, not appended.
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

EU_KAN = EAMB('PDO-FR-A0410', 'Alsace grand cru Kanzlerberg')
EU_KAS = EAMB('PDO-FR-A0419', 'Alsace grand cru Kastelberg')
EU_KES = EAMB('PDO-FR-A0414', 'Alsace grand cru Kessler')
EU_KBA = EAMB('PDO-FR-A0343', 'Alsace grand cru Kirchberg de Barr')
EU_KRI = EAMB('PDO-FR-A0339', 'Alsace grand cru Kirchberg de Ribeauvillé')
EU_KIT = EAMB('PDO-FR-A0335', 'Alsace grand cru Kitterlé')
EU_MAM = EAMB('PDO-FR-A0411', 'Alsace grand cru Mambourg')
EU_MAN = EAMB('PDO-FR-A0334', 'Alsace grand cru Mandelberg')
EU_MAR = EAMB('PDO-FR-A0333', 'Alsace grand cru Marckrain')
EU_MOE = EAMB('PDO-FR-A0383', 'Alsace grand cru Moenchberg')
EU_MUE = EAMB('PDO-FR-A0417', 'Alsace grand cru Muenchberg')
EU_OLL = EAMB('PDO-FR-A0413', 'Alsace grand cru Ollwiller')
EU_OST = EAMB('PDO-FR-A0412', 'Alsace grand cru Osterberg')
EU_PFE = EAMB('PDO-FR-A0374', 'Alsace grand cru Pfersigberg')
EU_PFI = EAMB('PDO-FR-A0387', 'Alsace grand cru Pfingstberg')
EU_PRA = EAMB('PDO-FR-A0381', 'Alsace grand cru Praelatenberg')
EU_RAN = EAMB('PDO-FR-A0386', 'Alsace grand cru Rangen')

FR_G53 = {
    'fr-alsace-grand-cru-kanzlerberg': {
        'year': None,
        'history': (
            'Alsace grand cru Kanzlerberg is a compact single-vineyard white AOC on marl, gypsum and limestone slopes in Bergheim, Haut-Rhin (EU PDO-FR-A0410). It produces concentrated, mineral dry and aromatic white wines from Riesling, Gewurztraminer, Pinot Gris or Muscat, plus Vendanges tardives and Sélection de grains nobles.',
            [('EU PDO', 'Alsace Grand Cru single-site AOC registered on EU eAmbrosia (PDO-FR-A0410)')],
            [EU_KAN]
        ),
        'search': ['Kanzlerberg', 'Grand Cru Kanzlerberg'],
    },
    'fr-alsace-grand-cru-kastelberg': {
        'year': None,
        'history': (
            'Alsace grand cru Kastelberg is a single-vineyard white AOC on steep dark-schist slopes in Andlau, Bas-Rhin (EU PDO-FR-A0419). Its dark schist soils yield taut, smoky-mineral white wines from Riesling, Gewurztraminer, Pinot Gris or Muscat, plus Vendanges tardives and Sélection de grains nobles.',
            [('EU PDO', 'Alsace Grand Cru single-site AOC registered on EU eAmbrosia (PDO-FR-A0419)')],
            [EU_KAS]
        ),
        'search': ['Kastelberg', 'Grand Cru Kastelberg'],
    },
    'fr-alsace-grand-cru-kessler': {
        'year': None,
        'history': (
            'Alsace grand cru Kessler is a single-vineyard white AOC in a sheltered south-facing pink-sandstone amphitheatre above Guebwiller, Haut-Rhin (EU PDO-FR-A0414). It produces aromatic, finely structured white wines from Riesling, Gewurztraminer, Pinot Gris or Muscat, plus Vendanges tardives and Sélection de grains nobles.',
            [('EU PDO', 'Alsace Grand Cru single-site AOC registered on EU eAmbrosia (PDO-FR-A0414)')],
            [EU_KES]
        ),
        'search': ['Kessler', 'Grand Cru Kessler'],
    },
    'fr-alsace-grand-cru-kirchberg-de-barr': {
        'year': None,
        'history': (
            'Alsace grand cru Kirchberg de Barr is a single-vineyard white AOC on steep south-facing limestone-marl slopes above Barr, Bas-Rhin (EU PDO-FR-A0343). It yields full-bodied, spice-tinged white wines from Riesling, Gewurztraminer, Pinot Gris or Muscat, plus Vendanges tardives and Sélection de grains nobles.',
            [('EU PDO', 'Alsace Grand Cru single-site AOC registered on EU eAmbrosia (PDO-FR-A0343)')],
            [EU_KBA]
        ),
        'search': ['Kirchberg de Barr', 'Grand Cru Kirchberg de Barr'],
    },
    'fr-alsace-grand-cru-kirchberg-de-ribeauville': {
        'year': None,
        'history': (
            'Alsace grand cru Kirchberg de Ribeauvillé is a single-vineyard white AOC on steep south-facing marl-limestone slopes in Ribeauvillé, Haut-Rhin (EU PDO-FR-A0339). It produces racy, structured white wines from Riesling, Gewurztraminer, Pinot Gris or Muscat, plus Vendanges tardives and Sélection de grains nobles.',
            [('EU PDO', 'Alsace Grand Cru single-site AOC registered on EU eAmbrosia (PDO-FR-A0339)')],
            [EU_KRI]
        ),
        'search': ['Kirchberg de Ribeauville', 'Kirchberg de Ribeauvillé', 'Grand Cru Kirchberg de Ribeauville'],
    },
    'fr-alsace-grand-cru-kitterle': {
        'year': None,
        'history': (
            'Alsace grand cru Kitterlé is a single-vineyard white AOC on steep terraced volcanic-sandstone slopes above Guebwiller, Haut-Rhin (EU PDO-FR-A0335). Three-way sun exposure yields intensely mineral, age-worthy white wines from Riesling, Gewurztraminer, Pinot Gris or Muscat, plus Vendanges tardives and Sélection de grains nobles.',
            [('EU PDO', 'Alsace Grand Cru single-site AOC registered on EU eAmbrosia (PDO-FR-A0335)')],
            [EU_KIT]
        ),
        'search': ['Kitterle', 'Kitterlé', 'Grand Cru Kitterle'],
    },
    'fr-alsace-grand-cru-mambourg': {
        'year': None,
        'history': (
            'Alsace grand cru Mambourg is a single-vineyard white AOC on warm south-facing marl-limestone slopes in Sigolsheim, Haut-Rhin (EU PDO-FR-A0411). It produces rich, generous white wines from Riesling, Gewurztraminer, Pinot Gris or Muscat, plus Vendanges tardives and Sélection de grains nobles.',
            [('EU PDO', 'Alsace Grand Cru single-site AOC registered on EU eAmbrosia (PDO-FR-A0411)')],
            [EU_MAM]
        ),
        'search': ['Mambourg', 'Grand Cru Mambourg'],
    },
    'fr-alsace-grand-cru-mandelberg': {
        'year': None,
        'history': (
            'Alsace grand cru Mandelberg is a single-vineyard white AOC on warm south-facing calcareous-marl hills in Mittelwihr and Beblenheim, Haut-Rhin (EU PDO-FR-A0334). It yields aromatic, supple white wines from Riesling, Gewurztraminer, Pinot Gris or Muscat, plus Vendanges tardives and Sélection de grains nobles.',
            [('EU PDO', 'Alsace Grand Cru single-site AOC registered on EU eAmbrosia (PDO-FR-A0334)')],
            [EU_MAN]
        ),
        'search': ['Mandelberg', 'Grand Cru Mandelberg'],
    },
    'fr-alsace-grand-cru-marckrain': {
        'year': None,
        'history': (
            'Alsace grand cru Marckrain is a single-vineyard white AOC on south-facing marl-limestone slopes in Bennwihr and Sigolsheim, Haut-Rhin (EU PDO-FR-A0333). It produces full-bodied, fragrant white wines from Riesling, Gewurztraminer, Pinot Gris or Muscat, plus Vendanges tardives and Sélection de grains nobles.',
            [('EU PDO', 'Alsace Grand Cru single-site AOC registered on EU eAmbrosia (PDO-FR-A0333)')],
            [EU_MAR]
        ),
        'search': ['Marckrain', 'Grand Cru Marckrain'],
    },
    'fr-alsace-grand-cru-moenchberg': {
        'year': None,
        'history': (
            'Alsace grand cru Moenchberg is a single-vineyard white AOC on south-facing marl-limestone and sandstone slopes in Andlau and Eichhoffen, Bas-Rhin (EU PDO-FR-A0383). It produces floral, well-balanced white wines from Riesling, Gewurztraminer, Pinot Gris or Muscat, plus Vendanges tardives and Sélection de grains nobles.',
            [('EU PDO', 'Alsace Grand Cru single-site AOC registered on EU eAmbrosia (PDO-FR-A0383)')],
            [EU_MOE]
        ),
        'search': ['Moenchberg', 'Grand Cru Moenchberg'],
    },
    'fr-alsace-grand-cru-muenchberg': {
        'year': None,
        'history': (
            'Alsace grand cru Muenchberg is a single-vineyard white AOC in a south-facing volcanic-sedimentary and pink-sandstone amphitheatre in Nothalten, Bas-Rhin (EU PDO-FR-A0417). It yields finely textured, mineral white wines from Riesling, Gewurztraminer, Pinot Gris or Muscat, plus Vendanges tardives and Sélection de grains nobles.',
            [('EU PDO', 'Alsace Grand Cru single-site AOC registered on EU eAmbrosia (PDO-FR-A0417)')],
            [EU_MUE]
        ),
        'search': ['Muenchberg', 'Grand Cru Muenchberg'],
    },
    'fr-alsace-grand-cru-ollwiller': {
        'year': None,
        'history': (
            'Alsace grand cru Ollwiller is a single-vineyard white AOC on southeast-facing sandstone and limestone-marl hillsides in Wuenheim, Haut-Rhin (EU PDO-FR-A0413). It produces crisp, structured white wines from Riesling, Gewurztraminer, Pinot Gris or Muscat, plus Vendanges tardives and Sélection de grains nobles.',
            [('EU PDO', 'Alsace Grand Cru single-site AOC registered on EU eAmbrosia (PDO-FR-A0413)')],
            [EU_OLL]
        ),
        'search': ['Ollwiller', 'Grand Cru Ollwiller'],
    },
    'fr-alsace-grand-cru-osterberg': {
        'year': None,
        'history': (
            'Alsace grand cru Osterberg is a single-vineyard white AOC on east-facing stony marl-limestone slopes in Ribeauvillé, Haut-Rhin (EU PDO-FR-A0412). Cool morning exposure yields taut, aromatic white wines from Riesling, Gewurztraminer, Pinot Gris or Muscat, plus Vendanges tardives and Sélection de grains nobles.',
            [('EU PDO', 'Alsace Grand Cru single-site AOC registered on EU eAmbrosia (PDO-FR-A0412)')],
            [EU_OST]
        ),
        'search': ['Osterberg', 'Grand Cru Osterberg'],
    },
    'fr-alsace-grand-cru-pfersigberg': {
        'year': None,
        'history': (
            'Alsace grand cru Pfersigberg is a single-vineyard white AOC on warm southeast-facing calcareous-sandstone and conglomerate slopes in Eguisheim and Wettolsheim, Haut-Rhin (EU PDO-FR-A0374). It produces ripe, finely balanced white wines from Riesling, Gewurztraminer, Pinot Gris or Muscat, plus Vendanges tardives and Sélection de grains nobles.',
            [('EU PDO', 'Alsace Grand Cru single-site AOC registered on EU eAmbrosia (PDO-FR-A0374)')],
            [EU_PFE]
        ),
        'search': ['Pfersigberg', 'Grand Cru Pfersigberg'],
    },
    'fr-alsace-grand-cru-pfingstberg': {
        'year': None,
        'history': (
            'Alsace grand cru Pfingstberg is a single-vineyard white AOC on south-facing micaceous-sandstone and marl slopes in Orschwihr and Soultzmatt, Haut-Rhin (EU PDO-FR-A0387). It yields aromatic, crisp white wines from Riesling, Gewurztraminer, Pinot Gris or Muscat, plus Vendanges tardives and Sélection de grains nobles.',
            [('EU PDO', 'Alsace Grand Cru single-site AOC registered on EU eAmbrosia (PDO-FR-A0387)')],
            [EU_PFI]
        ),
        'search': ['Pfingstberg', 'Grand Cru Pfingstberg'],
    },
    'fr-alsace-grand-cru-praelatenberg': {
        'year': None,
        'history': (
            'Alsace grand cru Praelatenberg is a single-vineyard white AOC on east-facing gneiss and granite hillsides in Kintzheim and Orschwiller, Bas-Rhin (EU PDO-FR-A0381). It produces crisp, stony-mineral white wines from Riesling, Gewurztraminer, Pinot Gris or Muscat, plus Vendanges tardives and Sélection de grains nobles.',
            [('EU PDO', 'Alsace Grand Cru single-site AOC registered on EU eAmbrosia (PDO-FR-A0381)')],
            [EU_PRA]
        ),
        'search': ['Praelatenberg', 'Grand Cru Praelatenberg'],
    },
    'fr-alsace-grand-cru-rangen': {
        'year': None,
        'history': (
            'Alsace grand cru Rangen is the southernmost Alsace Grand Cru AOC, set on steep dark volcanic greywacke slopes above the Thur river in Thann and Vieux-Thann, Haut-Rhin (EU PDO-FR-A0386). Its volcanic soils yield smoky, deeply mineral white wines from Riesling, Gewurztraminer, Pinot Gris or Muscat, plus Vendanges tardives and Sélection de grains nobles.',
            [('EU PDO', 'Alsace Grand Cru single-site AOC registered on EU eAmbrosia (PDO-FR-A0386)')],
            [EU_RAN]
        ),
        'search': ['Rangen', 'Grand Cru Rangen', 'Rangen de Thann'],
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
    for rid, x in FR_G53.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in FR_G53.items():
        apply(rid, x)
    search_names()
    print(len(FR_G53), 'regions')
