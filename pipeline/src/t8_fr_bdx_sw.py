"""Tier 8, eighth list (France 108), group 45 (27 Dec 2026): eighteen Bordeaux & South-West AOCs (743 curated total).

Bordeaux (15): Bordeaux supérieur, Fronsac, Lalande-de-Pomerol, Listrac-Médoc, Moulis,
Saint-Emilion Grand Cru, Lussac Saint-Emilion, Montagne-Saint-Emilion, Puisseguin Saint-Emilion,
Saint-Georges-Saint-Emilion, Cadillac, Cérons, Loupiac, Sainte-Croix-du-Mont, Bourg.
South-West (3): Pécharmant, Buzet, Fronton.

Run after t8_fr_bgv.py, before build_curated.py. Safe to run again: every value is set, not appended.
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

EU_BSU = EAMB('PDO-FR-A0306', 'Bordeaux supérieur')
EU_FRN = EAMB('PDO-FR-A1103', 'Fronsac')
EU_LDP = EAMB('PDO-FR-A0171', 'Lalande-de-Pomerol')
EU_LSM = EAMB('PDO-FR-A0276', 'Listrac-Médoc')
EU_MOU = EAMB('PDO-FR-A0731', 'Moulis')
EU_SEG = EAMB('PDO-FR-A0993', 'Saint-Emilion Grand Cru')
EU_LSE = EAMB('PDO-FR-A1200', 'Lussac Saint-Emilion')
EU_MSE = EAMB('PDO-FR-A0990', 'Montagne-Saint-Emilion')
EU_PSE = EAMB('PDO-FR-A0992', 'Puisseguin Saint-Emilion')
EU_SSE = EAMB('PDO-FR-A0991', 'Saint-Georges-Saint-Emilion')
EU_CAD = EAMB('PDO-FR-A0686', 'Cadillac')
EU_CER = EAMB('PDO-FR-A0668', 'Cérons')
EU_LOU = EAMB('PDO-FR-A0170', 'Loupiac')
EU_SCM = EAMB('PDO-FR-A0714', 'Sainte-Croix-du-Mont')
EU_BRG = EAMB('PDO-FR-A0828', 'Bourg')
EU_PEC = EAMB('PDO-FR-A0823', 'Pécharmant')
EU_BUZ = EAMB('PDO-FR-A0148', 'Buzet')
EU_FRO = EAMB('PDO-FR-A0595', 'Fronton')

FR_BDX_SW = {
    'fr-bordeaux-superieur': {
        'year': None,
        'history': (
            'Bordeaux supérieur is a regional Bordeaux AOC covering the same geographical area as Bordeaux but imposing stricter vineyard density, yield and ageing requirements. Initially recognised by decree on 14 October 1943 (EU PDO-FR-A0306), it covers structured red blends and sweet white wines.',
            [(1943, 'Recognised as an AOC by decree of 14 October 1943 (EU PDO-FR-A0306)')],
            [EU_BSU],
        ),
        'search': ['Bordeaux supérieur', 'Bordeaux superieur', 'Bordeaux Supérieur AOC'],
    },
    'fr-fronsac': {
        'year': None,
        'history': (
            'Fronsac is a Right Bank Bordeaux AOC on the hills overlooking the confluence of the Dordogne and Isle rivers west of Libourne. Initially recognised by decree on 4 March 1937 (EU PDO-FR-A1103), its clay-limestone slopes yield structured Merlot-led dry red wines.',
            [(1937, 'Recognised as an AOC by decree of 4 March 1937 (EU PDO-FR-A1103)')],
            [EU_FRN],
        ),
        'search': ['Fronsac', 'Fronsac AOC'],
    },
    'fr-lalande-de-pomerol': {
        'year': None,
        'history': (
            'Lalande-de-Pomerol is a Right Bank Bordeaux AOC situated immediately north of Pomerol across the Barbanne stream, covering Lalande-de-Pomerol and Néac. Initially recognised by decree on 8 December 1936 (EU PDO-FR-A0171), it produces Merlot-dominated dry red wines on gravel, sand and clay soils.',
            [(1936, 'Recognised as an AOC by decree of 8 December 1936 (EU PDO-FR-A0171)')],
            [EU_LDP],
        ),
        'search': ['Lalande-de-Pomerol', 'Lalande de Pomerol'],
    },
    'fr-listrac-medoc': {
        'year': None,
        'history': (
            'Listrac-Médoc is an inland communal AOC on the limestone ridge of the central Haut-Médoc on Bordeaux’s Left Bank. Initially recognised by decree on 8 June 1957 (EU PDO-FR-A0276), it produces firm, cellar-worthy Cabernet Sauvignon and Merlot dry red blends.',
            [(1957, 'Recognised as an AOC by decree of 8 June 1957 (EU PDO-FR-A0276)')],
            [EU_LSM],
        ),
        'search': ['Listrac-Médoc', 'Listrac-Medoc', 'Listrac'],
    },
    'fr-moulis': {
        'year': None,
        'history': (
            'Moulis (Moulis-en-Médoc) is a small inland communal AOC between Margaux and Saint-Julien in the Haut-Médoc. Initially recognised by decree on 14 May 1938 (EU PDO-FR-A0731), its gravel ridges and clay-limestone slopes yield balanced Cabernet Sauvignon and Merlot dry red blends.',
            [(1938, 'Recognised as an AOC by decree of 14 May 1938 (EU PDO-FR-A0731)')],
            [EU_MOU],
        ),
        'search': ['Moulis', 'Moulis-en-Médoc', 'Moulis-en-Medoc'],
    },
    'fr-saint-emilion-grand-cru': {
        'year': None,
        'history': (
            'Saint-Emilion Grand Cru shares the geographical area of Saint-Emilion on Bordeaux’s Right Bank while applying stricter yield, minimum alcohol and ageing rules. Initially recognised by decree on 7 October 1954 (EU PDO-FR-A0993), it covers Merlot-led dry red wines.',
            [(1954, 'Recognised as an AOC by decree of 7 October 1954 (EU PDO-FR-A0993)')],
            [EU_SEG],
        ),
        'search': ['Saint-Emilion Grand Cru', 'Saint-Émilion Grand Cru', 'St Emilion Grand Cru'],
    },
    'fr-lussac-saint-emilion': {
        'year': None,
        'history': (
            'Lussac Saint-Emilion is a satellite AOC north of Saint-Emilion on Bordeaux’s Right Bank. Initially recognised by decree on 14 November 1936 (EU PDO-FR-A1200), it produces supple, structured Merlot-led dry red wines on clay-limestone and sandy soils.',
            [(1936, 'Recognised as an AOC by decree of 14 November 1936 (EU PDO-FR-A1200)')],
            [EU_LSE],
        ),
        'search': ['Lussac Saint-Emilion', 'Lussac-Saint-Émilion', 'Lussac'],
    },
    'fr-montagne-saint-emilion': {
        'year': None,
        'history': (
            'Montagne-Saint-Emilion is the largest of the four Saint-Emilion satellite AOCs, positioned directly north of Saint-Emilion across the Barbanne stream. Initially recognised by decree on 14 November 1936 (EU PDO-FR-A0990), it yields Merlot-led dry red wines.',
            [(1936, 'Recognised as an AOC by decree of 14 November 1936 (EU PDO-FR-A0990)')],
            [EU_MSE],
        ),
        'search': ['Montagne-Saint-Emilion', 'Montagne-Saint-Émilion', 'Montagne Saint Emilion'],
    },
    'fr-puisseguin-saint-emilion': {
        'year': None,
        'history': (
            'Puisseguin Saint-Emilion is a satellite AOC northeast of Saint-Emilion on Bordeaux’s Right Bank. Initially recognised by decree on 14 November 1936 (EU PDO-FR-A0992), its elevated limestone plateau and clay slopes support Merlot-led dry red blends.',
            [(1936, 'Recognised as an AOC by decree of 14 November 1936 (EU PDO-FR-A0992)')],
            [EU_PSE],
        ),
        'search': ['Puisseguin Saint-Emilion', 'Puisseguin-Saint-Émilion', 'Puisseguin'],
    },
    'fr-saint-georges-saint-emilion': {
        'year': None,
        'history': (
            'Saint-Georges-Saint-Emilion is the smallest of the four Saint-Emilion satellite AOCs, lying on a limestone-clay ridge immediately northeast of Montagne-Saint-Emilion. Initially recognised by decree on 14 November 1936 (EU PDO-FR-A0991), it yields concentrated Merlot-led dry red wines.',
            [(1936, 'Recognised as an AOC by decree of 14 November 1936 (EU PDO-FR-A0991)')],
            [EU_SSE],
        ),
        'search': ['Saint-Georges-Saint-Emilion', 'Saint-Georges-Saint-Émilion'],
    },
    'fr-cadillac': {
        'year': None,
        'history': (
            'Cadillac is a sweet white wine AOC on the right bank of the Garonne River in Bordeaux opposite Barsac and Sauternes (EU PDO-FR-A0686). Its morning river mists encourage botrytis on Sémillon, Sauvignon Blanc and Muscadelle grapes.',
            [],
            [EU_CAD],
        ),
        'search': ['Cadillac', 'Cadillac AOC'],
    },
    'fr-cerons': {
        'year': None,
        'history': (
            'Cérons is a sweet white wine AOC on the left bank of the Garonne River nestled inside Graves just north of Barsac and Sauternes (EU PDO-FR-A0668). It produces botrytised sweet wines from Sémillon, Sauvignon Blanc and Muscadelle.',
            [],
            [EU_CER],
        ),
        'search': ['Cérons', 'Cerons', 'Cérons AOC'],
    },
    'fr-loupiac': {
        'year': None,
        'history': (
            'Loupiac is a sweet white wine AOC on the right bank of the Garonne River directly across from Barsac and Sauternes (EU PDO-FR-A0170). South-facing limestone-clay slopes ripen botrytised Sémillon, Sauvignon Blanc and Muscadelle.',
            [],
            [EU_LOU],
        ),
        'search': ['Loupiac', 'Loupiac AOC'],
    },
    'fr-sainte-croix-du-mont': {
        'year': None,
        'history': (
            'Sainte-Croix-du-Mont is a sweet white wine AOC on the right bank of the Garonne River overlooking Sauternes from oyster-fossil limestone cliffs (EU PDO-FR-A0714). It produces botrytised sweet wines from Sémillon, Sauvignon Blanc and Muscadelle.',
            [],
            [EU_SCM],
        ),
        'search': ['Sainte-Croix-du-Mont', 'Sainte Croix du Mont'],
    },
    'fr-bourg': {
        'year': None,
        'history': (
            'Bourg (Côtes de Bourg) is a Right Bank Bordeaux AOC on the hills above the Gironde estuary confluence south of Blaye. Initially recognised by decree on 11 September 1936 (EU PDO-FR-A0828), it produces predominantly Merlot-led dry red wines alongside a small volume of dry whites.',
            [(1936, 'Recognised as an AOC by decree of 11 September 1936 (EU PDO-FR-A0828)')],
            [EU_BRG],
        ),
        'search': ['Bourg', 'Côtes de Bourg', 'Cotes de Bourg'],
    },
    'fr-pecharmant': {
        'year': None,
        'history': (
            'Pécharmant is a red-only AOC occupying south-facing iron-rich gravel-clay hillsides northeast of Bergerac in South-West France. Initially recognised by decree on 12 March 1946 (EU PDO-FR-A0823), it yields structured blends of Cabernet Sauvignon, Merlot, Cabernet Franc and Malbec.',
            [(1946, 'Recognised as an AOC by decree of 12 March 1946 (EU PDO-FR-A0823)')],
            [EU_PEC],
        ),
        'search': ['Pécharmant', 'Pecharmant', 'Pécharmant AOC'],
    },
    'fr-buzet': {
        'year': None,
        'history': (
            'Buzet is an AOC along the left bank of the Garonne River between Bordeaux and Agen in South-West France. Initially recognised by decree on 19 April 1973 (EU PDO-FR-A0148), it produces predominantly Merlot, Cabernet Sauvignon and Cabernet Franc reds alongside rosé and dry white wines.',
            [(1973, 'Recognised as an AOC by decree of 19 April 1973 (EU PDO-FR-A0148)')],
            [EU_BUZ],
        ),
        'search': ['Buzet', 'Buzet AOC'],
    },
    'fr-fronton': {
        'year': None,
        'history': (
            'Fronton is a red and rosé AOC situated along the Tarn River terraces north of Toulouse in South-West France. Initially recognised by decree on 7 February 1975 (EU PDO-FR-A0595), it is defined by the local Négrette grape blended with Syrah, Cabernet Franc and Cabernet Sauvignon.',
            [(1975, 'Recognised as an AOC by decree of 7 February 1975 (EU PDO-FR-A0595)')],
            [EU_FRO],
        ),
        'search': ['Fronton', 'Fronton AOC'],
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
    for rid, x in FR_BDX_SW.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


WINE_NOTES = {
    'fr-fronton': 'From the 2023 Livret Fronton list.',
    'fr-listrac-medoc': 'From the 2020 Guide des Vins du Médoc list.',
    'fr-moulis': 'From the 2020 Guide des Vins du Médoc list.',
    'fr-saint-emilion-grand-cru': 'From the 2022 Saint-Émilion classification list.',
}


def wine_notes():
    for rid, add_note in WINE_NOTES.items():
        wp = f'data/wines/{rid}.json'
        w = load(wp)
        old_n = w['producers'].get('note') or ''
        if add_note not in old_n:
            w['producers']['note'] = (old_n + ' ' + add_note).strip()
            (ROOT / wp).write_text(json.dumps(w, ensure_ascii=False, indent=1), 'utf8')


if __name__ == '__main__':
    for rid, x in FR_BDX_SW.items():
        apply(rid, x)
    wine_notes()
    search_names()
    print(len(FR_BDX_SW), 'regions')
