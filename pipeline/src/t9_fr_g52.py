"""Tier 9, ninth list (France 132), group 52 (27 Dec 2026): seventeen Alsace Grand Cru AOCs I (877 curated total).

Run after t9_fr_g51.py, before build_curated.py. Safe to run again: every value is set, not appended.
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

EU_ABB = EAMB('PDO-FR-A0349', 'Alsace grand cru Altenberg de Bergbieten')
EU_ABH = EAMB('PDO-FR-A0915', 'Alsace grand cru Altenberg de Bergheim')
EU_ABW = EAMB('PDO-FR-A0348', 'Alsace grand cru Altenberg de Wolxheim')
EU_BRA = EAMB('PDO-FR-A0340', 'Alsace grand cru Brand')
EU_BRU = EAMB('PDO-FR-A0336', 'Alsace grand cru Bruderthal')
EU_EIC = EAMB('PDO-FR-A0338', 'Alsace grand cru Eichberg')
EU_ENG = EAMB('PDO-FR-A0385', 'Alsace grand cru Engelberg')
EU_FLO = EAMB('PDO-FR-A0298', 'Alsace grand cru Florimont')
EU_FRA = EAMB('PDO-FR-A0346', 'Alsace grand cru Frankstein')
EU_FRO = EAMB('PDO-FR-A0384', 'Alsace grand cru Froehn')
EU_FUR = EAMB('PDO-FR-A0378', 'Alsace grand cru Furstentum')
EU_GEI = EAMB('PDO-FR-A0379', 'Alsace grand cru Geisberg')
EU_GLO = EAMB('PDO-FR-A0377', 'Alsace grand cru Gloeckelberg')
EU_GOL = EAMB('PDO-FR-A0373', 'Alsace grand cru Goldert')
EU_HAT = EAMB('PDO-FR-A0372', 'Alsace grand cru Hatschbourg')
EU_HEN = EAMB('PDO-FR-A0376', 'Alsace grand cru Hengst')
EU_KAE = EAMB('PDO-FR-A0914', 'Alsace grand cru Kaefferkopf')

FR_G52 = {
    'fr-alsace-grand-cru-altenberg-de-bergbieten': {
        'year': None,
        'history': (
            'Alsace grand cru Altenberg de Bergbieten is a single-vineyard white AOC on south-facing marl-limestone slopes in Bergbieten, Bas-Rhin (EU PDO-FR-A0349). Made from Riesling, Gewurztraminer, Pinot Gris or Muscat, it also produces late-harvest Vendanges tardives and botrytised Sélection de grains nobles.',
            [('EU PDO', 'Alsace Grand Cru single-site AOC registered on EU eAmbrosia (PDO-FR-A0349)')],
            [EU_ABB]
        ),
        'search': ['Altenberg de Bergbieten', 'Grand Cru Altenberg de Bergbieten'],
    },
    'fr-alsace-grand-cru-altenberg-de-bergheim': {
        'year': None,
        'history': (
            'Alsace grand cru Altenberg de Bergheim is a single-vineyard white AOC on warm south-facing marl-limestone slopes in Bergheim, Haut-Rhin (EU PDO-FR-A0915). Alongside single-varietal noble whites, its specification uniquely authorizes field and varietal blends (assemblage de cépages) as well as Vendanges tardives and Sélection de grains nobles.',
            [('EU PDO', 'Alsace Grand Cru single-site AOC registered on EU eAmbrosia (PDO-FR-A0915)')],
            [EU_ABH]
        ),
        'search': ['Altenberg de Bergheim', 'Grand Cru Altenberg de Bergheim'],
    },
    'fr-alsace-grand-cru-altenberg-de-wolxheim': {
        'year': None,
        'history': (
            'Alsace grand cru Altenberg de Wolxheim is a single-vineyard white AOC on south-facing marl-limestone slopes in Wolxheim, Bas-Rhin (EU PDO-FR-A0348). It produces structured dry and aromatic white wines from Riesling, Gewurztraminer, Pinot Gris or Muscat, plus Vendanges tardives and Sélection de grains nobles.',
            [('EU PDO', 'Alsace Grand Cru single-site AOC registered on EU eAmbrosia (PDO-FR-A0348)')],
            [EU_ABW]
        ),
        'search': ['Altenberg de Wolxheim', 'Grand Cru Altenberg de Wolxheim'],
    },
    'fr-alsace-grand-cru-brand': {
        'year': None,
        'history': (
            'Alsace grand cru Brand is a single-vineyard white AOC on steep south-facing granitic slopes above Turckheim in Haut-Rhin (EU PDO-FR-A0340). Sun-exposed granite yields concentrated, mineral white wines from Riesling, Gewurztraminer, Pinot Gris or Muscat, plus Vendanges tardives and Sélection de grains nobles.',
            [('EU PDO', 'Alsace Grand Cru single-site AOC registered on EU eAmbrosia (PDO-FR-A0340)')],
            [EU_BRA]
        ),
        'search': ['Grand Cru Brand', 'Brand Turckheim'],
    },
    'fr-alsace-grand-cru-bruderthal': {
        'year': None,
        'history': (
            'Alsace grand cru Bruderthal is a single-vineyard white AOC on southeast-facing limestone-marl slopes in Molsheim, Bas-Rhin (EU PDO-FR-A0336). It produces crisp, age-worthy white wines from Riesling, Gewurztraminer, Pinot Gris or Muscat, alongside Vendanges tardives and Sélection de grains nobles.',
            [('EU PDO', 'Alsace Grand Cru single-site AOC registered on EU eAmbrosia (PDO-FR-A0336)')],
            [EU_BRU]
        ),
        'search': ['Bruderthal', 'Grand Cru Bruderthal'],
    },
    'fr-alsace-grand-cru-eichberg': {
        'year': None,
        'history': (
            'Alsace grand cru Eichberg is a single-vineyard white AOC on southeast-facing marl-limestone and conglomerate slopes in Eguisheim, Haut-Rhin (EU PDO-FR-A0338). It produces rich, structured white wines from Riesling, Gewurztraminer, Pinot Gris or Muscat, plus Vendanges tardives and Sélection de grains nobles.',
            [('EU PDO', 'Alsace Grand Cru single-site AOC registered on EU eAmbrosia (PDO-FR-A0338)')],
            [EU_EIC]
        ),
        'search': ['Eichberg', 'Grand Cru Eichberg'],
    },
    'fr-alsace-grand-cru-engelberg': {
        'year': None,
        'history': (
            'Alsace grand cru Engelberg is a single-vineyard white AOC on stony limestone slopes in Dahlenheim and Scharrachbergheim-Irmstett, Bas-Rhin (EU PDO-FR-A0385). It yields lively, airy white wines from Riesling, Gewurztraminer, Pinot Gris or Muscat, plus Vendanges tardives and Sélection de grains nobles.',
            [('EU PDO', 'Alsace Grand Cru single-site AOC registered on EU eAmbrosia (PDO-FR-A0385)')],
            [EU_ENG]
        ),
        'search': ['Engelberg', 'Grand Cru Engelberg'],
    },
    'fr-alsace-grand-cru-florimont': {
        'year': None,
        'history': (
            'Alsace grand cru Florimont is a single-vineyard white AOC on warm limestone-marl slopes in Ingersheim and Katzenthal, Haut-Rhin (EU PDO-FR-A0298). Sheltered by the Vosges rain shadow, it produces aromatic white wines from Riesling, Gewurztraminer, Pinot Gris or Muscat, plus Vendanges tardives and Sélection de grains nobles.',
            [('EU PDO', 'Alsace Grand Cru single-site AOC registered on EU eAmbrosia (PDO-FR-A0298)')],
            [EU_FLO]
        ),
        'search': ['Florimont', 'Grand Cru Florimont'],
    },
    'fr-alsace-grand-cru-frankstein': {
        'year': None,
        'history': (
            'Alsace grand cru Frankstein is a single-vineyard white AOC on steep granitic slopes in Dambach-la-Ville, Bas-Rhin (EU PDO-FR-A0346). Granitic sand produces taut, mineral white wines from Riesling, Gewurztraminer, Pinot Gris or Muscat, alongside Vendanges tardives and Sélection de grains nobles.',
            [('EU PDO', 'Alsace Grand Cru single-site AOC registered on EU eAmbrosia (PDO-FR-A0346)')],
            [EU_FRA]
        ),
        'search': ['Frankstein', 'Grand Cru Frankstein'],
    },
    'fr-alsace-grand-cru-froehn': {
        'year': None,
        'history': (
            'Alsace grand cru Froehn is a single-vineyard white AOC on steep marl hillsides in Zellenberg, Haut-Rhin (EU PDO-FR-A0384). Its deep marl soils yield full-bodied, expressive white wines from Riesling, Gewurztraminer, Pinot Gris or Muscat, plus Vendanges tardives and Sélection de grains nobles.',
            [('EU PDO', 'Alsace Grand Cru single-site AOC registered on EU eAmbrosia (PDO-FR-A0384)')],
            [EU_FRO]
        ),
        'search': ['Froehn', 'Grand Cru Froehn'],
    },
    'fr-alsace-grand-cru-furstentum': {
        'year': None,
        'history': (
            'Alsace grand cru Furstentum is a single-vineyard white AOC on steep south-facing calcareous-sandstone and marl slopes in Kientzheim and Sigolsheim, Haut-Rhin (EU PDO-FR-A0378). It produces richly aromatic, age-worthy white wines from Riesling, Gewurztraminer, Pinot Gris or Muscat, plus Vendanges tardives and Sélection de grains nobles.',
            [('EU PDO', 'Alsace Grand Cru single-site AOC registered on EU eAmbrosia (PDO-FR-A0378)')],
            [EU_FUR]
        ),
        'search': ['Furstentum', 'Grand Cru Furstentum'],
    },
    'fr-alsace-grand-cru-geisberg': {
        'year': None,
        'history': (
            'Alsace grand cru Geisberg is a compact single-vineyard white AOC on steep terraced limestone-marl and sandstone slopes in Ribeauvillé, Haut-Rhin (EU PDO-FR-A0379). It produces tense, mineral white wines from Riesling, Gewurztraminer, Pinot Gris or Muscat, plus Vendanges tardives and Sélection de grains nobles.',
            [('EU PDO', 'Alsace Grand Cru single-site AOC registered on EU eAmbrosia (PDO-FR-A0379)')],
            [EU_GEI]
        ),
        'search': ['Geisberg', 'Grand Cru Geisberg'],
    },
    'fr-alsace-grand-cru-gloeckelberg': {
        'year': None,
        'history': (
            'Alsace grand cru Gloeckelberg is a single-vineyard white AOC on granitic and sandstone-marl slopes in Rodern and Saint-Hippolyte, Haut-Rhin (EU PDO-FR-A0377). It produces crisp, aromatic white wines from Riesling, Gewurztraminer, Pinot Gris or Muscat, plus Vendanges tardives and Sélection de grains nobles.',
            [('EU PDO', 'Alsace Grand Cru single-site AOC registered on EU eAmbrosia (PDO-FR-A0377)')],
            [EU_GLO]
        ),
        'search': ['Gloeckelberg', 'Grand Cru Gloeckelberg'],
    },
    'fr-alsace-grand-cru-goldert': {
        'year': None,
        'history': (
            'Alsace grand cru Goldert is a single-vineyard white AOC on east-facing oolitic limestone and marl slopes in Gueberschwihr, Haut-Rhin (EU PDO-FR-A0373). It produces aromatic, fruity and rich white wines from Riesling, Gewurztraminer, Pinot Gris or Muscat, plus Vendanges tardives and Sélection de grains nobles.',
            [('EU PDO', 'Alsace Grand Cru single-site AOC registered on EU eAmbrosia (PDO-FR-A0373)')],
            [EU_GOL]
        ),
        'search': ['Goldert', 'Grand Cru Goldert'],
    },
    'fr-alsace-grand-cru-hatschbourg': {
        'year': None,
        'history': (
            'Alsace grand cru Hatschbourg is a single-vineyard white AOC on marl-limestone and loess-covered slopes in Hattstatt and Voegtlinshoffen, Haut-Rhin (EU PDO-FR-A0372). It yields broad, fragrant white wines from Riesling, Gewurztraminer, Pinot Gris or Muscat, plus Vendanges tardives and Sélection de grains nobles.',
            [('EU PDO', 'Alsace Grand Cru single-site AOC registered on EU eAmbrosia (PDO-FR-A0372)')],
            [EU_HAT]
        ),
        'search': ['Hatschbourg', 'Grand Cru Hatschbourg'],
    },
    'fr-alsace-grand-cru-hengst': {
        'year': None,
        'history': (
            'Alsace grand cru Hengst is a single-vineyard white AOC on warm southeast-facing calcareous-marl and conglomerate slopes in Wintzenheim, Haut-Rhin (EU PDO-FR-A0376). It produces powerful, structured white wines from Riesling, Gewurztraminer, Pinot Gris or Muscat, plus Vendanges tardives and Sélection de grains nobles.',
            [('EU PDO', 'Alsace Grand Cru single-site AOC registered on EU eAmbrosia (PDO-FR-A0376)')],
            [EU_HEN]
        ),
        'search': ['Hengst', 'Grand Cru Hengst'],
    },
    'fr-alsace-grand-cru-kaefferkopf': {
        'year': None,
        'history': (
            'Alsace grand cru Kaefferkopf is a single-vineyard white AOC on granite and limestone-marl hillsides in Ammerschwihr, Haut-Rhin (EU PDO-FR-A0914). Alongside single-varietal noble whites, its specification permits Gewurztraminer-led blends (vins d’assemblage), as well as Vendanges tardives and Sélection de grains nobles.',
            [('EU PDO', 'Alsace Grand Cru single-site AOC registered on EU eAmbrosia (PDO-FR-A0914)')],
            [EU_KAE]
        ),
        'search': ['Kaefferkopf', 'Grand Cru Kaefferkopf'],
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
    for rid, x in FR_G52.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in FR_G52.items():
        apply(rid, x)
    search_names()
    print(len(FR_G52), 'regions')
