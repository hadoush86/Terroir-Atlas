"""Tier 11, eleventh list (Italy 413), group 79 (27 Dec 2026): Italy XVI — sixteenth 25 of 413 remaining Italian PDOs/PGIs (1,497 curated total — Eleventh List 16/17).

Run after t11_it15_g78.py, before build_curated.py. Safe to run again: every value is set, not appended.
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

EU_VCRR = EAMB('PDO-IT-A1262', 'Val di Cornia Rosso')
EU_VMAG = EAMB('PGI-IT-A1431', 'Val di Magra')
EU_VNET = EAMB('PGI-IT-A0655', 'Val di Neto')
EU_VPOL = EAMB('PDO-IT-A0359', 'Val Polcèvera')
EU_VTID = EAMB('PGI-IT-A0532', 'Val Tidone')
EU_VCAL = EAMB('PDO-IT-A1366', 'Valcalepio')
EU_VCAM = EAMB('PGI-IT-A1317', 'Valcamonica')
EU_VTDF = EAMB('PDO-IT-A0475', 'Valdadige Terradeiforti')
EU_VDAM = EAMB('PGI-IT-A0658', 'Valdamato')
EU_VCHT = EAMB('PDO-IT-A1510', 'Valdichiana toscana')
EU_VNIE = EAMB('PDO-IT-A1512', 'Valdinievole')
EU_VLAG = EAMB('PGI-IT-A0756', 'Vallagarina')
EU_VBEL = EAMB('PGI-IT-A0811', 'Valle Belice')
EU_VITR = EAMB('PGI-IT-A0604', "Valle d'Itria")
EU_VTIR = EAMB('PGI-IT-A0816', 'Valle del Tirso')
EU_VPPN = EAMB('PGI-IT-A0817', 'Valli di Porto Pino')
EU_VOSS = EAMB('PDO-IT-A1242', 'Valli Ossolane')
EU_VSUS = EAMB('PDO-IT-A1243', 'Valsusa')
EU_VROS = EAMB('PDO-IT-A1323', 'Valtellina rosso')
EU_VELL = EAMB('PDO-IT-A0762', 'Velletri')
EU_VENE = EAMB('PGI-IT-A0521', 'Veneto')
EU_VORI = EAMB('PGI-IT-A0522', 'Veneto Orientale')
EU_VGIU = EAMB('PGI-IT-A0977', 'Venezia Giulia')
EU_VMAR = EAMB('PDO-IT-A0480', 'Verdicchio di Matelica Riserva')
EU_VSAR = EAMB('PDO-IT-A1169', 'Vermentino di Sardegna')

G79 = {
    'it-val-di-cornia-rosso': {
        'year': None,
        'history': (
            'Val di Cornia Rosso (also Rosso della Val di Cornia) is a coastal Tuscan red-wine DOCG across Livorno and Pisa provinces (EU PDO-IT-A1262). Built on at least 40% Sangiovese with Cabernet Sauvignon and Merlot, it includes an 18-month wood-aged Riserva.',
            [('EU PDO', 'Italian DOCG registered on EU eAmbrosia (PDO-IT-A1262)')],
            [EU_VCRR]
        ),
        'search': ['Val di Cornia Rosso', 'Val di Cornia Rosso DOCG', 'Rosso della Val di Cornia'],
    },
    'it-val-di-magra': {
        'year': None,
        'history': (
            'Val di Magra is a northern Tuscan IGT along the Magra valley in Massa-Carrara Province bordering Liguria (EU PGI-IT-A1431). It covers Vermentino–Albarola–Trebbiano whites alongside Pollera–Ciliegiolo reds and rosato.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A1431)')],
            [EU_VMAG]
        ),
        'search': ['Val di Magra', 'Val di Magra IGT'],
    },
    'it-val-di-neto': {
        'year': None,
        'history': (
            'Val di Neto is an Ionian Calabrian IGT in Crotone Province along the Neto river valley (EU PGI-IT-A0655). It spans dry still whites, reds, rosés, novello, passito and single-variety bottlings.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0655)')],
            [EU_VNET]
        ),
        'search': ['Val di Neto', 'Val di Neto IGT'],
    },
    'it-val-polcevera': {
        'year': None,
        'history': (
            'Val Polcèvera is a Ligurian coastal-valley DOC on the hills north of Genoa (EU PDO-IT-A0359). It spans Vermentino–Bianchetta Genovese–Albarola whites (including the Coronata subzone), Dolcetto–Sangiovese–Ciliegiolo reds, frizzante and passito.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0359)')],
            [EU_VPOL]
        ),
        'search': ['Val Polcevera', 'Val Polcèvera', 'Val Polcevera DOC', 'Coronata'],
    },
    'it-val-tidone': {
        'year': None,
        'history': (
            'Val Tidone is a western Emilia-Romagna IGT along the Tidone valley in Piacenza Province (EU PGI-IT-A0532). It covers Malvasia–Moscato–Trebbiano whites, Barbera–Bonarda reds, frizzante, partially fermented must and varietals.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0532)')],
            [EU_VTID]
        ),
        'search': ['Val Tidone', 'Val Tidone IGT'],
    },
    'it-valcalepio': {
        'year': None,
        'history': (
            'Valcalepio is a Lombardy foothill DOC in Bergamo Province between Lake Iseo and the Adda river (EU PDO-IT-A1366). It pairs Pinot Bianco–Chardonnay–Pinot Grigio whites with Merlot–Cabernet Sauvignon reds (up to 36-month Riserva) and sweet Moscato Passito.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1366)')],
            [EU_VCAL]
        ),
        'search': ['Valcalepio', 'Valcalepio DOC'],
    },
    'it-valcamonica': {
        'year': None,
        'history': (
            'Valcamonica is an Alpine Lombardy IGT along the Oglio river valley north of Lake Iseo in Brescia Province (EU PGI-IT-A1317). It covers Riesling–Incrocio Manzoni–Müller-Thurgau whites (plus passito) and Marzemino–Merlot reds.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A1317)')],
            [EU_VCAM]
        ),
        'search': ['Valcamonica', 'Valcamonica IGT'],
    },
    'it-valdadige-terradeiforti': {
        'year': None,
        'history': (
            'Valdadige Terradeiforti (also Terradeiforti) is an Adige-corridor DOC straddling Verona Province in Veneto and Trento Province (EU PDO-IT-A0475). It highlights local Enantio and Casetta reds (including 36-month Riservas) alongside Pinot Grigio.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0475)')],
            [EU_VTDF]
        ),
        'search': ['Valdadige Terradeiforti', 'Terradeiforti', 'Valdadige Terradeiforti DOC'],
    },
    'it-valdamato': {
        'year': None,
        'history': (
            'Valdamato is a central Calabrian IGT along the Amato river valley in Catanzaro Province (EU PGI-IT-A0658). It spans still whites, reds, rosés, spumante, novello, passito and single-variety wines.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0658)')],
            [EU_VDAM]
        ),
        'search': ['Valdamato', 'Valdamato IGT'],
    },
    'it-valdichiana-toscana': {
        'year': None,
        'history': (
            'Valdichiana toscana is an eastern Tuscan DOC across Arezzo and Siena provinces along the Chiana valley (EU PDO-IT-A1510). It covers Trebbiano–Chardonnay–Grechetto whites (still, frizzante and spumante), Sangiovese reds, rosato and 3- to 4-year Vin Santo.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1510)')],
            [EU_VCHT]
        ),
        'search': ['Valdichiana toscana', 'Valdichiana', 'Valdichiana toscana DOC'],
    },
    'it-valdinievole': {
        'year': None,
        'history': (
            'Valdinievole is a northern Tuscan DOC in Pistoia Province west of Florence (EU PDO-IT-A1512). It produces Trebbiano-led Bianco and Superiore, Sangiovese–Canaiolo Rosso and Superiore, varietal Sangiovese and 3-year Vinsanto.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1512)')],
            [EU_VNIE]
        ),
        'search': ['Valdinievole', 'Valdinievole DOC'],
    },
    'it-vallagarina': {
        'year': None,
        'history': (
            'Vallagarina is an Alpine-valley IGT along the lower Adige across Trento and Verona provinces (EU PGI-IT-A0756). It spans still, frizzante, novello and varietal whites, reds and rosés alongside quality spumante.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0756)')],
            [EU_VLAG]
        ),
        'search': ['Vallagarina', 'Vallagarina IGT'],
    },
    'it-valle-belice': {
        'year': None,
        'history': (
            'Valle Belice is a western Sicilian IGT across the Belice river valley in Trapani, Agrigento and Palermo provinces (EU PGI-IT-A0811). It covers still, frizzante, novello and single- or dual-variety whites, reds and rosés.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0811)')],
            [EU_VBEL]
        ),
        'search': ['Valle Belice', 'Valle Belice IGT'],
    },
    'it-valle-d-itria': {
        'year': None,
        'history': (
            "Valle d'Itria is a central Puglian IGT on the Murgia plateau across Bari, Brindisi and Taranto provinces (EU PGI-IT-A0604). It spans dry still, frizzante, spumante, late-harvest, passito and varietal whites, reds and rosés.",
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0604)')],
            [EU_VITR]
        ),
        'search': ["Valle d'Itria", 'Valle d Itria', "Valle d'Itria IGT"],
    },
    'it-valle-del-tirso': {
        'year': None,
        'history': (
            'Valle del Tirso is a central-western Sardinian IGT along the Tirso river valley in Oristano Province (EU PGI-IT-A0816). It covers still, frizzante, novello and permitted single-variety whites, reds and rosés.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0816)')],
            [EU_VTIR]
        ),
        'search': ['Valle del Tirso', 'Valle del Tirso IGT'],
    },
    'it-valli-di-porto-pino': {
        'year': None,
        'history': (
            'Valli di Porto Pino is a southwestern Sardinian coastal IGT in the Sulcis area around Sant’Anna Arresi (EU PGI-IT-A0817). It spans still, frizzante, novello and permitted varietal whites, reds and rosés.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0817)')],
            [EU_VPPN]
        ),
        'search': ['Valli di Porto Pino', 'Valli di Porto Pino IGT'],
    },
    'it-valli-ossolane': {
        'year': None,
        'history': (
            'Valli Ossolane is a northernmost Piedmontese Alpine DOC in Verbano-Cusio-Ossola Province (EU PDO-IT-A1242). It pairs Chardonnay-led Bianco with Nebbiolo (Prünent), Croatina and Merlot reds, including 13-month wood-aged Nebbiolo Superiore.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1242)')],
            [EU_VOSS]
        ),
        'search': ['Valli Ossolane', 'Valli Ossolane DOC'],
    },
    'it-valsusa': {
        'year': None,
        'history': (
            'Valsusa is a western Piedmontese Alpine DOC along the Susa valley west of Turin (EU PDO-IT-A1243). It focuses on mountain reds built on Avanà, Barbera, Becuet, Dolcetto and Neretta Cuneese alongside local Baratuciat whites.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1243)')],
            [EU_VSUS]
        ),
        'search': ['Valsusa', 'Valsusa DOC', 'Val di Susa'],
    },
    'it-valtellina-rosso': {
        'year': None,
        'history': (
            'Valtellina rosso (also Rosso di Valtellina) is an Alpine Lombardy red-wine DOC on the terraced slopes of Sondrio Province (EU PDO-IT-A1323). Made from at least 90% Nebbiolo (Chiavennasca), it ages at least 6 months before release.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1323)')],
            [EU_VROS]
        ),
        'search': ['Valtellina rosso', 'Valtellina Rosso DOC', 'Rosso di Valtellina'],
    },
    'it-velletri': {
        'year': None,
        'history': (
            'Velletri is a volcanic Castelli Romani DOC southeast of Rome across Rome and Latina provinces (EU PDO-IT-A0762). It covers Malvasia–Trebbiano dry whites (Superiore and spumante) alongside Montepulciano–Sangiovese–Cesanese reds and 24-month Riserva.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0762)')],
            [EU_VELL]
        ),
        'search': ['Velletri', 'Velletri DOC'],
    },
    'it-veneto': {
        'year': None,
        'history': (
            'Veneto is the region-wide Veneto IGT spanning all seven provinces of the Veneto region (EU PGI-IT-A0521). It covers still, frizzante, novello, passito and single- or dual-variety whites, reds and rosés.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0521)')],
            [EU_VENE]
        ),
        'search': ['Veneto IGT', 'Veneto'],
    },
    'it-veneto-orientale': {
        'year': None,
        'history': (
            'Veneto Orientale is an eastern Veneto plain-and-coastal IGT across Venice, Treviso and Padua provinces (EU PGI-IT-A0522). It spans still, frizzante, novello and varietal whites, reds and rosés including Chardonnay, Malvasia and Cabernet.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0522)')],
            [EU_VORI]
        ),
        'search': ['Veneto Orientale', 'Veneto Orientale IGT'],
    },
    'it-venezia-giulia': {
        'year': None,
        'history': (
            'Venezia Giulia is a northeastern Italian IGT spanning Friuli-Venezia Giulia across Gorizia, Pordenone, Trieste and Udine provinces (EU PGI-IT-A0977). It covers still, frizzante, novello and varietal whites, reds and rosés.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0977)')],
            [EU_VGIU]
        ),
        'search': ['Venezia Giulia', 'Venezia Giulia IGT'],
    },
    'it-verdicchio-di-matelica-riserva': {
        'year': None,
        'history': (
            'Verdicchio di Matelica Riserva is an inland Apennine-valley white-wine DOCG in Macerata and Ancona provinces, Marche (EU PDO-IT-A0480). Made from at least 85% Verdicchio, it requires at least 18 months of ageing before release.',
            [('EU PDO', 'Italian DOCG registered on EU eAmbrosia (PDO-IT-A0480)')],
            [EU_VMAR]
        ),
        'search': ['Verdicchio di Matelica Riserva', 'Verdicchio di Matelica Riserva DOCG'],
    },
    'it-vermentino-di-sardegna': {
        'year': None,
        'history': (
            'Vermentino di Sardegna is an island-wide Sardinian white-wine DOC built on at least 85% Vermentino (EU PDO-IT-A1169). It produces dry still coastal-to-hill whites alongside crisp frizzante and spumante bottlings.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1169)')],
            [EU_VSAR]
        ),
        'search': ['Vermentino di Sardegna', 'Vermentino di Sardegna DOC'],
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
    for rid, x in G79.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in G79.items():
        apply(rid, x)
    search_names()
    print(len(G79), 'regions')
