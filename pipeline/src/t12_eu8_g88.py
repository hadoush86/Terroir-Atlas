"""Twelfth List — Group 88 (EU VIII: FR 18 + GB 2 + GR 5 = 25 data/wines regions -> 1,710 curated).

Completes all remaining French and UK data/wines regions and starts Greece.
Adds official EU eAmbrosia history, key_dates and search aliases. Safe to run again.
"""
import json
from pathlib import Path
import batch11_spain_italy as b11
import doc_only

ROOT = Path(__file__).resolve().parents[2]
ACC = '2026-12-28'
EU_URL = 'https://ec.europa.eu/agriculture/eambrosia/geographical-indications-register/'
EU_PUB = 'European Commission, DG AGRI (eAmbrosia)'


def eu(title):
    return {'url': EU_URL, 'title': title, 'publisher': EU_PUB, 'accessed': ACC, 'tier': 'official'}


EU_PUYD = eu('Puy-de-Dôme (PGI-FR-A1211, EU eAmbrosia register)')
EU_RSAV = eu('Roussette de Savoie (PDO-FR-A0173, EU eAmbrosia register)')
EU_SCAM = eu('Sable de Camargue (PDO-FR-02848, EU eAmbrosia register)')
EU_SGUI = eu('Saint-Guilhem-le-Désert (PGI-FR-A1143, EU eAmbrosia register)')
EU_SMLB = eu('Sainte-Marie-la-Blanche (PGI-FR-A1113, EU eAmbrosia register)')
EU_SAON = eu('Saône-et-Loire (PGI-FR-A1212, EU eAmbrosia register)')
EU_TMID = eu('Terres du Midi (PGI-FR-02484, EU eAmbrosia register)')
EU_THEZ = eu('Thézac-Perricard (PGI-FR-A1204, EU eAmbrosia register)')
EU_URFE = eu('Urfé (PGI-FR-A1116, EU eAmbrosia register)')
EU_VLOI = eu('Val de Loire (PGI-FR-A1225, EU eAmbrosia register)')
EU_VPAR = eu('Vallée du Paradis (PGI-FR-A1141, EU eAmbrosia register)')
EU_VTOR = eu('Vallée du Torgan (PGI-FR-A1112, EU eAmbrosia register)')
EU_VARR = eu('Var (PGI-FR-A1145, EU eAmbrosia register)')
EU_VAUC = eu('Vaucluse (PGI-FR-A1209, EU eAmbrosia register)')
EU_VEZE = eu('Vézelay (PDO-FR-02406, EU eAmbrosia register)')
EU_VAUM = eu("Vicomté d'Aumelas (PGI-FR-A1107, EU eAmbrosia register)")
EU_VALL = eu('Vin des Allobroges (PGI-FR-A1144, EU eAmbrosia register)')
EU_YONN = eu('Yonne (PGI-FR-A1117, EU eAmbrosia register)')
EU_ENGR = eu('English Regional (PGI-GB-A1589, EU eAmbrosia register)')
EU_WELR = eu('Welsh Regional (PGI-GB-A1590, EU eAmbrosia register)')
EU_ACHA = eu('Αχαΐα / Achaia (PGI-GR-A1568, EU eAmbrosia register)')
EU_AGOR = eu('Άγιο Όρος / Agio Oros (PGI-GR-A0873, EU eAmbrosia register)')
EU_AGRA = eu('Αγορά / Agora (PGI-GR-A0267, EU eAmbrosia register)')
EU_AIGA = eu('Αιγαίο Πέλαγος / Aigaio Pelagos (PGI-GR-A1602, EU eAmbrosia register)')
EU_ANAV = eu('Ανάβυσσος / Anavyssos (PGI-GR-A0859, EU eAmbrosia register)')


G88 = {
    'fr-puy-de-dome': {
        'year': None,
        'history': (
            'Puy-de-Dôme is a volcanic Auvergne departmental IGP in central France covering still red, rosé, gris and white wines (EU PGI-FR-A1211, EU-protected 1978).',
            [('1978', 'Protected as an EU PGI on 17 March 1978 (PGI-FR-A1211)')],
            [EU_PUYD],
        ),
        'search': ['IGP Puy-de-Dome', 'Vin de Pays du Puy-de-Dome'],
    },
    'fr-roussette-de-savoie': {
        'year': None,
        'history': (
            'Roussette de Savoie is an Alpine white-wine AOC/PDO in Savoie and Haute-Savoie dedicated to Altesse (Roussette) (EU PDO-FR-A0173, EU-protected 1976).',
            [('1976', 'Protected as an EU PDO on 29 March 1976 (PDO-FR-A0173)')],
            [EU_RSAV],
        ),
        'search': ['AOC Roussette de Savoie', 'AOP Roussette de Savoie'],
    },
    'fr-sable-de-camargue': {
        'year': None,
        'history': (
            'Sable de Camargue is a coastal Mediterranean AOC/PDO on sandy dunes across Gard, Hérault and Bouches-du-Rhône (EU PDO-FR-02848, EU-protected 2023).',
            [('2023', 'Protected as an EU PDO on 18 October 2023 (PDO-FR-02848)')],
            [EU_SCAM],
        ),
        'search': ['AOC Sable de Camargue', 'AOP Sable de Camargue', 'Vin de Sable'],
    },
    'fr-saint-guilhem-le-desert': {
        'year': None,
        'history': (
            'Saint-Guilhem-le-Désert is an inland Languedoc IGP spanning parts of Hérault and Gard for still red, rosé and white wines and overripe-grape wines (EU PGI-FR-A1143, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-FR-A1143)')],
            [EU_SGUI],
        ),
        'search': ['IGP Saint-Guilhem-le-Desert', 'Vin de Pays de Saint-Guilhem-le-Desert'],
    },
    'fr-sainte-marie-la-blanche': {
        'year': None,
        'history': (
            "Sainte-Marie-la-Blanche is a small Burgundian IGP on the border of Côte-d'Or and Saône-et-Loire covering still red, rosé and white wines (EU PGI-FR-A1113, EU-protected 2004).",
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-FR-A1113)')],
            [EU_SMLB],
        ),
        'search': ['IGP Sainte-Marie-la-Blanche', 'Vin de Pays de Sainte-Marie-la-Blanche'],
    },
    'fr-saone-et-loire': {
        'year': None,
        'history': (
            'Saône-et-Loire is a southern Burgundy departmental IGP covering still red, rosé and white wines, white overripe-grape wines and quality sparkling wines (EU PGI-FR-A1212, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-FR-A1212)')],
            [EU_SAON],
        ),
        'search': ['IGP Saone-et-Loire', 'Vin de Pays de Saone-et-Loire'],
    },
    'fr-terres-du-midi': {
        'year': None,
        'history': (
            'Terres du Midi is a regional southern French IGP across Languedoc-Roussillon registered at EU level in 2023 (EU PGI-FR-02484, EU-protected 2023).',
            [('2023', 'Protected as an EU PGI on 13 October 2023 (PGI-FR-02484)')],
            [EU_TMID],
        ),
        'search': ['IGP Terres du Midi'],
    },
    'fr-thezac-perricard': {
        'year': None,
        'history': (
            'Thézac-Perricard is a small southwestern IGP in eastern Lot-et-Garonne covering still red, rosé and white wines plus late-harvest whites (EU PGI-FR-A1204, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-FR-A1204)')],
            [EU_THEZ],
        ),
        'search': ['IGP Thezac-Perricard', 'Vin de Pays de Thezac-Perricard'],
    },
    'fr-urfe': {
        'year': None,
        'history': (
            'Urfé is an upland Forez IGP in the Loire department covering still red, rosé and white wines, sparkling wines and overripe-grape wines (EU PGI-FR-A1116, EU-protected 1983).',
            [('1983', 'Protected as an EU PGI on 9 December 1983 (PGI-FR-A1116)')],
            [EU_URFE],
        ),
        'search': ['IGP Urfe', 'Vin de Pays d Urfe'],
    },
    'fr-val-de-loire': {
        'year': None,
        'history': (
            'Val de Loire is the broad regional IGP spanning 14 Loire-basin departments from the Atlantic coast to the Massif Central for still red, rosé, gris, white and primeur wines (EU PGI-FR-A1225, EU-protected 2008).',
            [('2008', 'Protected as an EU PGI on 12 March 2008 (PGI-FR-A1225)')],
            [EU_VLOI],
        ),
        'search': ['IGP Val de Loire', 'Vin de Pays du Val de Loire'],
    },
    'fr-vallee-du-paradis': {
        'year': None,
        'history': (
            'Vallée du Paradis is an Aude IGP in the southern Corbières hills covering still red, rosé, gris, gris de gris and white wines (EU PGI-FR-A1141, EU-protected 1978).',
            [('1978', 'Protected as an EU PGI on 17 March 1978 (PGI-FR-A1141)')],
            [EU_VPAR],
        ),
        'search': ['IGP Vallee du Paradis', 'Vin de Pays de la Vallee du Paradis'],
    },
    'fr-vallee-du-torgan': {
        'year': None,
        'history': (
            'Vallée du Torgan is an inland Corbières IGP in the Aude department covering still red, rosé, gris, gris de gris and white wines (EU PGI-FR-A1112, EU-protected 1978).',
            [('1978', 'Protected as an EU PGI on 17 March 1978 (PGI-FR-A1112)')],
            [EU_VTOR],
        ),
        'search': ['IGP Vallee du Torgan', 'Vin de Pays de la Vallee du Torgan'],
    },
    'fr-var': {
        'year': None,
        'history': (
            'Var is a Provençal departmental IGP in southeastern France covering still and quality sparkling rosé, red and white wines (EU PGI-FR-A1145, EU-protected 1978).',
            [('1978', 'Protected as an EU PGI on 17 March 1978 (PGI-FR-A1145)')],
            [EU_VARR],
        ),
        'search': ['IGP Var', 'Vin de Pays du Var'],
    },
    'fr-vaucluse': {
        'year': None,
        'history': (
            'Vaucluse is a southern Rhône departmental IGP covering still red, rosé and white wines across the Vaucluse department (EU PGI-FR-A1209, EU-protected 1978).',
            [('1978', 'Protected as an EU PGI on 17 March 1978 (PGI-FR-A1209)')],
            [EU_VAUC],
        ),
        'search': ['IGP Vaucluse', 'Vin de Pays de Vaucluse'],
    },
    'fr-vezelay': {
        'year': None,
        'history': (
            'Vézelay is a northern Burgundy village AOC/PDO in the Yonne department (EU PDO-FR-02406, EU-protected 2022).',
            [('2022', 'Protected as an EU PDO on 14 October 2022 (PDO-FR-02406)')],
            [EU_VEZE],
        ),
        'search': ['AOC Vezelay', 'AOP Vezelay', 'Bourgogne Vezelay'],
    },
    'fr-vicomte-d-aumelas': {
        'year': None,
        'history': (
            "Vicomté d'Aumelas is a Languedoc IGP in central Hérault west of Montpellier covering still red, rosé and white wines (EU PGI-FR-A1107, EU-protected 1978).",
            [('1978', 'Protected as an EU PGI on 17 March 1978 (PGI-FR-A1107)')],
            [EU_VAUM],
        ),
        'search': ["IGP Vicomte d'Aumelas", "Vin de Pays de la Vicomte d'Aumelas"],
    },
    'fr-vin-des-allobroges': {
        'year': None,
        'history': (
            'Vin des Allobroges is an Alpine IGP spanning Savoie, Haute-Savoie and Ain for still, quality sparkling, overripe-grape and dried-grape wines (EU PGI-FR-A1144, EU-protected 1978).',
            [('1978', 'Protected as an EU PGI on 17 March 1978 (PGI-FR-A1144)')],
            [EU_VALL],
        ),
        'search': ['IGP Vin des Allobroges', 'Vin de Pays d Allobrogie'],
    },
    'fr-yonne': {
        'year': None,
        'history': (
            'Yonne is a northern Burgundy departmental IGP covering still red, rosé and white wines, quality sparkling wines and primeur releases (EU PGI-FR-A1117, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-FR-A1117)')],
            [EU_YONN],
        ),
        'search': ['IGP Yonne', 'Vin de Pays de l Yonne'],
    },
    'gb-english-regional': {
        'year': None,
        'history': (
            'English Regional is the England-wide PGI covering still white, rosé and red wines as well as quality sparkling wines grown across England (EU PGI-GB-A1589, EU-protected 2011).',
            [('2011', 'Protected as an EU PGI on 29 December 2011 (PGI-GB-A1589)')],
            [EU_ENGR],
        ),
        'search': ['English Regional Wine', 'PGI English Regional'],
    },
    'gb-welsh-regional': {
        'year': None,
        'history': (
            'Welsh Regional is the Wales-wide PGI covering still white, rosé and red wines as well as quality sparkling wines grown across Wales (EU PGI-GB-A1590, EU-protected 2011).',
            [('2011', 'Protected as an EU PGI on 29 December 2011 (PGI-GB-A1590)')],
            [EU_WELR],
        ),
        'search': ['Welsh Regional Wine', 'PGI Welsh Regional'],
    },
    'gr-achaia': {
        'year': None,
        'history': (
            'Achaia (Αχαΐα) is a northern Peloponnese PGI covering dry-to-sweet whites and reds, dry and semi-dry rosés, and lightly sparkling semi-sweet wines (EU PGI-GR-A1568, EU-protected 2009).',
            [('2009', 'Protected as an EU PGI on 1 August 2009 (PGI-GR-A1568)')],
            [EU_ACHA],
        ),
        'search': ['PGI Achaia', 'Achaia', 'Achaea'],
    },
    'gr-agio-oros': {
        'year': None,
        'history': (
            'Agio Oros (Άγιο Όρος, Mount Athos) is a monastic peninsula PGI in Chalkidiki covering dry-to-sweet whites and reds, rosés, sun-dried wines and red liqueur wine (EU PGI-GR-A0873, EU-protected 2009).',
            [('2009', 'Protected as an EU PGI on 1 August 2009 (PGI-GR-A0873)')],
            [EU_AGOR],
        ),
        'search': ['PGI Agio Oros', 'Agio Oros', 'Mount Athos'],
    },
    'gr-agora': {
        'year': None,
        'history': (
            'Agora (Αγορά) is a northeastern Greek PGI in Drama covering dry still white, red and rosé wines (EU PGI-GR-A0267, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-GR-A0267)')],
            [EU_AGRA],
        ),
        'search': ['PGI Agora', 'Agora Drama'],
    },
    'gr-aigaio-pelagos': {
        'year': None,
        'history': (
            'Aigaio Pelagos (Αιγαίο Πέλαγος, Aegean Sea) is the island-wide Aegean PGI covering still, liqueur, sparkling, semi-sparkling and sun-dried wines (EU PGI-GR-A1602, EU-protected 2009).',
            [('2009', 'Protected as an EU PGI on 1 August 2009 (PGI-GR-A1602)')],
            [EU_AIGA],
        ),
        'search': ['PGI Aigaio Pelagos', 'Aigaio Pelagos', 'Aegean Sea'],
    },
    'gr-anavyssos': {
        'year': None,
        'history': (
            'Anavyssos (Ανάβυσσος) is a coastal Attica PGI south of Athens dedicated strictly to dry white wine (EU PGI-GR-A0859, EU-protected 2009).',
            [('2009', 'Protected as an EU PGI on 1 August 2009 (PGI-GR-A0859)')],
            [EU_ANAV],
        ),
        'search': ['PGI Anavyssos', 'Anavyssos'],
    },
}


def load(p):
    return json.loads((ROOT / p).read_text('utf8'))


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
    doc_only.history(rid, d)
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1) + '\n', 'utf8')


def search_names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, x in G88.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in G88.items():
        apply(rid, x)
    search_names()
    print(len(G88), 'regions')
