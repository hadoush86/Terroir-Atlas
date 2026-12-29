"""Tier 11, eleventh list (Italy 413), group 78 (27 Dec 2026): Italy XV — fifteenth 25 of 413 remaining Italian PDOs/PGIs (1,472 curated total — Eleventh List 15/17).

Run after t11_it14_g77.py, before build_curated.py. Safe to run again: every value is set, not appended.
All EU eAmbrosia records cited here were read on 27 December 2026.
"""
import json

import batch11_spain_italy as b11
import doc_only
from batch9_usa import ROOT, load

S = lambda url, title, pub, tier='official': {'url': url, 'title': title, 'publisher': pub, 'accessed': '2026-12-27', 'tier': tier}

EAMB = lambda code, title: S(
    'https://ec.europa.eu/agriculture/eambrosia/geographical-indications-register/',
    f'{title} ({code}, EU eAmbrosia register)',
    'European Commission, DG AGRI (eAmbrosia)'
)

EU_TABR = EAMB('PGI-IT-02874', 'Terre Abruzzesi')
EU_TALF = EAMB('PDO-IT-A1241', 'Terre Alfieri')
EU_TAQU = EAMB('PGI-IT-A0898', 'Terre Aquilane')
EU_TCOL = EAMB('PDO-IT-A1358', 'Terre del Colleoni')
EU_TVOL = EAMB('PGI-IT-A0264', 'Terre del Volturno')
EU_TAVA = EAMB('PDO-IT-A0530', "Terre dell'Alta Val d'Agri")
EU_TCAS = EAMB('PDO-IT-A1493', 'Terre di Casole')
EU_TOFF = EAMB('PDO-IT-A0479', 'Terre di Offida')
EU_TPIS = EAMB('PDO-IT-A1495', 'Terre di Pisa')
EU_TVEL = EAMB('PGI-IT-A0529', 'Terre di Veleja')
EU_TLAR = EAMB('PGI-IT-A1069', 'Terre Lariane')
EU_TSIC = EAMB('PGI-IT-A0810', 'Terre Siciliane')
EU_TTOL = EAMB('PDO-IT-A0742', 'Terre Tollesi')
EU_THAR = EAMB('PGI-IT-A0814', 'Tharros')
EU_TINT = EAMB('PDO-IT-A0677', 'Tintilia del Molise')
EU_TODI = EAMB('PDO-IT-A0849', 'Todi')
EU_TORG = EAMB('PDO-IT-A0851', 'Torgiano')
EU_TROR = EAMB('PDO-IT-A0834', 'Torgiano Rosso Riserva')
EU_TOSC = EAMB('PGI-IT-A1517', 'Toscano')
EU_TREB = EAMB('PDO-IT-A0728', "Trebbiano d'Abruzzo")
EU_TREV = EAMB('PGI-IT-A0862', 'Trevenezie')
EU_TREX = EAMB('PGI-IT-A0815', 'Trexenta')
EU_VARB = EAMB('PDO-IT-A1496', "Val d'Arbia")
EU_VADS = EAMB('PDO-IT-A1497', "Val d'Arno di Sopra")
EU_VCOR = EAMB('PDO-IT-A1498', 'Val di Cornia')

G78 = {
    'it-terre-abruzzesi': {
        'year': None,
        'history': (
            "Terre Abruzzesi (also Terre d'Abruzzo) is a region-wide Abruzzo IGT registered on EU eAmbrosia in 2024 (EU PGI-IT-02874). It spans dry still whites, reds, rosés, passito and single-variety bottlings across Abruzzo.",
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-02874)')],
            [EU_TABR]
        ),
        'search': ['Terre Abruzzesi', 'Terre Abruzzesi IGT', "Terre d'Abruzzo"],
    },
    'it-terre-alfieri': {
        'year': None,
        'history': (
            'Terre Alfieri is a Piedmontese DOCG straddling Asti and Cuneo provinces in the hills between the Tanaro and Borbore valleys (EU PDO-IT-A1241). It focuses on dry Arneis whites (including 6-month Superiore) and Nebbiolo reds (up to 24-month Riserva).',
            [('EU PDO', 'Italian DOCG registered on EU eAmbrosia (PDO-IT-A1241)')],
            [EU_TALF]
        ),
        'search': ['Terre Alfieri', 'Terre Alfieri DOCG'],
    },
    'it-terre-aquilane': {
        'year': None,
        'history': (
            "Terre Aquilane (also Terre de L'Aquila) is a highland Abruzzo IGT covering L'Aquila Province in the central Apennines (EU PGI-IT-A0898). It spans still, frizzante, novello, passito and single-variety whites, reds and rosés.",
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0898)')],
            [EU_TAQU]
        ),
        'search': ['Terre Aquilane', 'Terre Aquilane IGT', "Terre de L'Aquila"],
    },
    'it-terre-del-colleoni': {
        'year': None,
        'history': (
            'Terre del Colleoni (also Colleoni) is a Lombardy foothill DOC in Bergamo Province (EU PDO-IT-A1358). It covers varietal whites and reds, sweet Moscato Giallo Passito and traditional-method spumante (15 to 24 months on lees).',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1358)')],
            [EU_TCOL]
        ),
        'search': ['Terre del Colleoni', 'Terre del Colleoni DOC', 'Colleoni DOC'],
    },
    'it-terre-del-volturno': {
        'year': None,
        'history': (
            'Terre del Volturno is a northern Campanian IGT across Caserta Province along the Volturno valley (EU PGI-IT-A0264). It spans still, frizzante, amabile and passito wines alongside local Pallagrello, Casavecchia, Asprinio and Falanghina varietals.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0264)')],
            [EU_TVOL]
        ),
        'search': ['Terre del Volturno', 'Terre del Volturno IGT'],
    },
    'it-terre-dell-alta-val-d-agri': {
        'year': None,
        'history': (
            "Terre dell'Alta Val d'Agri is a highland Basilicata DOC in the upper Agri valley of Potenza Province (EU PDO-IT-A0530). Built on Merlot and Cabernet Sauvignon, it produces 12-month Rosso, 24-month wood-aged Riserva and Rosato.",
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0530)')],
            [EU_TAVA]
        ),
        'search': ["Terre dell'Alta Val d'Agri", 'Terre dell Alta Val d Agri', "Terre dell'Alta Val d'Agri DOC"],
    },
    'it-terre-di-casole': {
        'year': None,
        'history': (
            'Terre di Casole is a central Tuscan DOC around Casole d’Elsa in Siena Province (EU PDO-IT-A1493). It pairs Chardonnay-led dry whites and sweet Passito bianco with Sangiovese-led reds, Superiore and Riserva.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1493)')],
            [EU_TCAS]
        ),
        'search': ['Terre di Casole', 'Terre di Casole DOC'],
    },
    'it-terre-di-offida': {
        'year': None,
        'history': (
            'Terre di Offida is a southern Marche white-wine DOC in Ascoli Piceno and Fermo provinces built on at least 85% Passerina (EU PDO-IT-A0479). It covers sparkling spumante, 18-month Passito and 36-month Vino Santo.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0479)')],
            [EU_TOFF]
        ),
        'search': ['Terre di Offida', 'Terre di Offida DOC'],
    },
    'it-terre-di-pisa': {
        'year': None,
        'history': (
            'Terre di Pisa is a western Tuscan hill DOC across Pisa Province (EU PDO-IT-A1495). It focuses on structured Sangiovese (at least 95%) and blended reds (12 to 24 months ageing), alongside Vermentino, Bianco and Rosato.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1495)')],
            [EU_TPIS]
        ),
        'search': ['Terre di Pisa', 'Terre di Pisa DOC'],
    },
    'it-terre-di-veleja': {
        'year': None,
        'history': (
            'Terre di Veleja is an Emilia-Romagna hill IGT in Piacenza Province (EU PGI-IT-A0529). It covers Malvasia–Trebbiano whites, Barbera–Bonarda reds, Barbera–Fortana rosato, frizzante, partially fermented must and passito.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0529)')],
            [EU_TVEL]
        ),
        'search': ['Terre di Veleja', 'Terre di Veleja IGT'],
    },
    'it-terre-lariane': {
        'year': None,
        'history': (
            'Terre Lariane is a Lake Como Lombardy IGT across Como and Lecco provinces (EU PGI-IT-A1069). It spans still, frizzante, novello and passito wines alongside varietal Verdese, Chardonnay, Merlot and Barbera bottlings.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A1069)')],
            [EU_TLAR]
        ),
        'search': ['Terre Lariane', 'Terre Lariane IGT'],
    },
    'it-terre-siciliane': {
        'year': None,
        'history': (
            'Terre Siciliane is an island-wide Sicilian IGT covering all provinces of Sicily (EU PGI-IT-A0810). It encompasses still, frizzante, novello, late-harvest, passito, liquoroso and multi-varietal whites, reds and rosés.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0810)')],
            [EU_TSIC]
        ),
        'search': ['Terre Siciliane', 'Terre Siciliane IGT'],
    },
    'it-terre-tollesi': {
        'year': None,
        'history': (
            'Terre Tollesi (also Tullum) is a compact Abruzzo DOCG centred on Tollo in Chieti Province (EU PDO-IT-A0742). It produces Montepulciano-based Rosso and 24-month Riserva alongside Pecorino and Passerina varietal whites.',
            [('EU PDO', 'Italian DOCG registered on EU eAmbrosia (PDO-IT-A0742)')],
            [EU_TTOL]
        ),
        'search': ['Terre Tollesi', 'Terre Tollesi DOCG', 'Tullum', 'Tullum DOCG'],
    },
    'it-tharros': {
        'year': None,
        'history': (
            'Tharros is a western Sardinian IGT in Oristano Province on the Sinis Peninsula coast (EU PGI-IT-A0814). It covers dry-to-sweet still, frizzante and novello whites, reds, rosés and permitted varietal bottlings.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0814)')],
            [EU_THAR]
        ),
        'search': ['Tharros', 'Tharros IGT'],
    },
    'it-tintilia-del-molise': {
        'year': None,
        'history': (
            'Tintilia del Molise is a Molise DOC across Campobasso and Isernia provinces dedicated to at least 95% local Tintilia (EU PDO-IT-A0677). It produces ruby dry Rosso, 24-month Rosso Riserva and fresh Rosato.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0677)')],
            [EU_TINT]
        ),
        'search': ['Tintilia del Molise', 'Tintilia del Molise DOC'],
    },
    'it-todi': {
        'year': None,
        'history': (
            'Todi is a central Umbrian hill DOC around Todi in Perugia Province (EU PDO-IT-A0849). It highlights Grechetto whites (still, Superiore and Passito) alongside Sangiovese and Merlot reds and Superiore.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0849)')],
            [EU_TODI]
        ),
        'search': ['Todi', 'Todi DOC', 'Grechetto di Todi'],
    },
    'it-torgiano': {
        'year': None,
        'history': (
            'Torgiano is a central Umbrian DOC in Perugia Province south of Perugia (EU PDO-IT-A0851). It spans Trebbiano-led Bianco, Sangiovese-led Rosso and Rosato, varietals, 24-month Spumante, late-harvest white and 36-month Vin Santo.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0851)')],
            [EU_TORG]
        ),
        'search': ['Torgiano', 'Torgiano DOC'],
    },
    'it-torgiano-rosso-riserva': {
        'year': None,
        'history': (
            'Torgiano Rosso Riserva is an Umbrian red-wine DOCG centred on the commune of Torgiano in Perugia Province (EU PDO-IT-A0834). Made from 70–100% Sangiovese, it ages at least 36 months including 12 months in wood and 6 in bottle.',
            [('EU PDO', 'Italian DOCG registered on EU eAmbrosia (PDO-IT-A0834)')],
            [EU_TROR]
        ),
        'search': ['Torgiano Rosso Riserva', 'Torgiano Rosso Riserva DOCG'],
    },
    'it-toscano': {
        'year': None,
        'history': (
            'Toscano (also Toscana) is the region-wide Tuscan IGT spanning all provinces of Tuscany (EU PGI-IT-A1517). It covers dry, abboccato, frizzante, novello and passito whites, reds and rosés across regional and international varieties.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A1517)')],
            [EU_TOSC]
        ),
        'search': ['Toscano', 'Toscano IGT', 'Toscana IGT'],
    },
    'it-trebbiano-d-abruzzo': {
        'year': None,
        'history': (
            "Trebbiano d'Abruzzo is an Abruzzo white-wine DOC spanning the hilly coastal and inland belt of all four provinces (EU PDO-IT-A0728). Built on at least 85% Trebbiano Abruzzese and/or Trebbiano Toscano, it covers dry Bianco, Superiore and Riserva.",
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0728)')],
            [EU_TREB]
        ),
        'search': ["Trebbiano d'Abruzzo", 'Trebbiano d Abruzzo', "Trebbiano d'Abruzzo DOC"],
    },
    'it-trevenezie': {
        'year': None,
        'history': (
            'Trevenezie (also Tri Benečije) is a northeastern Italian inter-regional IGT spanning Veneto, Friuli-Venezia Giulia and Trento Province (EU PGI-IT-A0862). It covers still, frizzante, novello and single- or dual-variety whites, reds and rosés.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0862)')],
            [EU_TREV]
        ),
        'search': ['Trevenezie', 'Trevenezie IGT', 'Tri Benečije'],
    },
    'it-trexenta': {
        'year': None,
        'history': (
            'Trexenta is a southern Sardinian IGT covering the rolling grain-and-vineyard hills north of Cagliari (EU PGI-IT-A0815). It spans still, frizzante and novello whites, reds, rosés and permitted varietal bottlings.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0815)')],
            [EU_TREX]
        ),
        'search': ['Trexenta', 'Trexenta IGT'],
    },
    'it-val-d-arbia': {
        'year': None,
        'history': (
            "Val d'Arbia is a central Tuscan DOC in Siena Province southeast of Siena (EU PDO-IT-A1496). It combines Trebbiano–Malvasia dry whites, varietal whites and Sangiovese rosato with 3- to 4-year Vin Santo and Vin Santo Riserva.",
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1496)')],
            [EU_VARB]
        ),
        'search': ["Val d'Arbia", 'Val d Arbia', "Val d'Arbia DOC"],
    },
    'it-val-d-arno-di-sopra': {
        'year': None,
        'history': (
            "Val d'Arno di Sopra (also Valdarno di Sopra) is an eastern Tuscan DOC along the upper Arno valley in Arezzo and Florence provinces (EU PDO-IT-A1497). It spans Chardonnay whites, Merlot–Sangiovese reds, 48-month Rosato Spumante, Passito and Vin Santo.",
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1497)')],
            [EU_VADS]
        ),
        'search': ["Val d'Arno di Sopra", 'Valdarno di Sopra', "Val d'Arno di Sopra DOC", 'Valdarno di Sopra DOC'],
    },
    'it-val-di-cornia': {
        'year': None,
        'history': (
            'Val di Cornia is a coastal Tuscan DOC across Livorno and Pisa provinces overlooking the Tyrrhenian Sea (EU PDO-IT-A1498). It pairs Vermentino–Ansonica whites and Sangiovese rosato with structured Cabernet, Merlot, Sangiovese and Ciliegiolo reds and Passito.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1498)')],
            [EU_VCOR]
        ),
        'search': ['Val di Cornia', 'Val di Cornia DOC'],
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
    doc_only.history(rid, d)
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')


def search_names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, x in G78.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in G78.items():
        apply(rid, x)
    search_names()
    print(len(G78), 'regions')
