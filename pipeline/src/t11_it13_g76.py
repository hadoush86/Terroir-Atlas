"""Tier 11, eleventh list (Italy 413), group 76 (27 Dec 2026): Italy XIII — thirteenth 25 of 413 remaining Italian PDOs/PGIs (1,422 curated total — crosses 1,400 curated; Eleventh List 13/17).

Run after t11_it12_g75.py, before build_curated.py. Safe to run again: every value is set, not appended.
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

EU_RDOL = EAMB('PDO-IT-A0358', 'Rossese di Dolceacqua')
EU_RCER = EAMB('PDO-IT-A0566', 'Rosso di Cerignola')
EU_RMTC = EAMB('PDO-IT-A1456', 'Rosso di Montalcino')
EU_RMTP = EAMB('PDO-IT-A1458', 'Rosso di Montepulciano')
EU_RORV = EAMB('PDO-IT-A0847', 'Rosso Orvietano')
EU_ROTA = EAMB('PGI-IT-A0688', 'Rotae')
EU_RUBI = EAMB('PGI-IT-A0525', 'Rubicone')
EU_RCAN = EAMB('PDO-IT-A1234', 'Rubino di Cantavenna')
EU_RUCH = EAMB('PDO-IT-A1258', 'Ruchè di Castagnole Monferrato')
EU_SANN = EAMB('PDO-IT-A0629', 'S. Anna di Isola Capo Rizzuto')
EU_SABB = EAMB('PGI-IT-A1082', 'Sabbioneta')
EU_SALA = EAMB('PDO-IT-A0795', 'Salaparuta')
EU_SALE = EAMB('PGI-IT-A0602', 'Salento')
EU_SALI = EAMB('PGI-IT-A0809', 'Salina')
EU_SAMB = EAMB('PDO-IT-A0797', 'Sambuca di Sicilia')
EU_SCOL = EAMB('PDO-IT-A1054', 'San Colombano al Lambro')
EU_SGIM = EAMB('PDO-IT-A1464', 'San Gimignano')
EU_SGIN = EAMB('PDO-IT-A0426', 'San Ginesio')
EU_SMBA = EAMB('PDO-IT-A1318', 'San Martino della Battaglia')
EU_SSEV = EAMB('PDO-IT-A0568', 'San Severo')
EU_STOR = EAMB('PDO-IT-A1488', 'San Torpè')
EU_SGIU = EAMB('PDO-IT-A0979', 'Sangue di Giuda')
EU_SNIO = EAMB('PDO-IT-A0281', 'Sannio')
EU_SANT = EAMB('PDO-IT-A1486', "Sant'Antimo")
EU_SMBE = EAMB('PDO-IT-A0798', 'Santa Margherita di Belice')

G76 = {
    'it-rossese-di-dolceacqua': {
        'year': None,
        'history': (
            'Rossese di Dolceacqua (also Dolceacqua) is a western Ligurian red-wine DOC in Imperia Province near the French border (EU PDO-IT-A0358). Built on Rossese, it produces aromatic, warm ruby reds and a Superiore.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0358)')],
            [EU_RDOL]
        ),
        'search': ['Rossese di Dolceacqua', 'Rossese di Dolceacqua DOC', 'Dolceacqua DOC'],
    },
    'it-rosso-di-cerignola': {
        'year': None,
        'history': (
            'Rosso di Cerignola is a northern Puglian red-wine DOC in Foggia Province (EU PDO-IT-A0566). Built on at least 55% Uva di Troia with Negroamaro, it produces dry savoury reds and a Riserva aged two years in wooden casks.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0566)')],
            [EU_RCER]
        ),
        'search': ['Rosso di Cerignola', 'Rosso di Cerignola DOC'],
    },
    'it-rosso-di-montalcino': {
        'year': None,
        'history': (
            'Rosso di Montalcino is a southern Tuscan red-wine DOC across the Montalcino hills of Siena Province (EU PDO-IT-A1456). Made from 100% Sangiovese, it is released from 1 September of the year after harvest.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1456)')],
            [EU_RMTC]
        ),
        'search': ['Rosso di Montalcino', 'Rosso di Montalcino DOC'],
    },
    'it-rosso-di-montepulciano': {
        'year': None,
        'history': (
            'Rosso di Montepulciano is a southeastern Tuscan red-wine DOC in Siena Province (EU PDO-IT-A1458). Built on at least 70% Sangiovese (locally Prugnolo Gentile), it is released from 1 March after the harvest year.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1458)')],
            [EU_RMTP]
        ),
        'search': ['Rosso di Montepulciano', 'Rosso di Montepulciano DOC'],
    },
    'it-rosso-orvietano': {
        'year': None,
        'history': (
            'Rosso Orvietano (also Orvietano Rosso) is a southwestern Umbrian red-wine DOC around Orvieto in Terni Province (EU PDO-IT-A0847). It spans multi-variety blends and varietal reds from Sangiovese, Aleatico, Cabernet, Merlot, Pinot Nero, Canaiolo and Ciliegiolo.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0847)')],
            [EU_RORV]
        ),
        'search': ['Rosso Orvietano', 'Orvietano Rosso', 'Rosso Orvietano DOC'],
    },
    'it-rotae': {
        'year': None,
        'history': (
            'Rotae is a Molise IGT covering western Campobasso Province (EU PGI-IT-A0688). It spans dry fresh whites, soft reds, floral rosés, frizzante, novello, single-variety wines and a sweet white passito.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0688)')],
            [EU_ROTA]
        ),
        'search': ['Rotae', 'Rotae IGT'],
    },
    'it-rubicone': {
        'year': None,
        'history': (
            'Rubicone is a broad Romagna IGT across eastern Emilia-Romagna (EU PGI-IT-A0525). It covers dry-to-sweet whites, reds and rosés across still, vivace, frizzante, spumante, passito and single-variety styles.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0525)')],
            [EU_RUBI]
        ),
        'search': ['Rubicone', 'Rubicone IGT'],
    },
    'it-rubino-di-cantavenna': {
        'year': None,
        'history': (
            'Rubino di Cantavenna is a Monferrato Casalese Piedmont red-wine DOC in Alessandria Province (EU PDO-IT-A1234). Built on at least 75% Barbera with Grignolino and Freisa, it includes 24-month Riserva and wood-aged Superiore.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1234)')],
            [EU_RCAN]
        ),
        'search': ['Rubino di Cantavenna', 'Rubino di Cantavenna DOC'],
    },
    'it-ruche-di-castagnole-monferrato': {
        'year': None,
        'history': (
            'Ruchè di Castagnole Monferrato is an Asti-province Piedmont red-wine DOCG in the Monferrato hills (EU PDO-IT-A1258). Built on at least 90% aromatic Ruchè, it produces dry spicy ruby reds and a 24-month Riserva (12 in wood).',
            [('EU PDO', 'Italian DOCG registered on EU eAmbrosia (PDO-IT-A1258)')],
            [EU_RUCH]
        ),
        'search': ['Ruchè di Castagnole Monferrato', 'Ruche di Castagnole Monferrato', 'Ruchè di Castagnole Monferrato DOCG'],
    },
    'it-s-anna-di-isola-capo-rizzuto': {
        'year': None,
        'history': (
            'S. Anna di Isola Capo Rizzuto is an Ionian-coast Calabrian DOC in Crotone Province (EU PDO-IT-A0629). Built on 40%–60% Gaglioppo with Nocera, Nerello and Malvasia, it produces dry harmonious reds and rosés.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0629)')],
            [EU_SANN]
        ),
        'search': ['S. Anna di Isola Capo Rizzuto', 'Sant Anna di Isola Capo Rizzuto', 'S. Anna di Isola Capo Rizzuto DOC'],
    },
    'it-sabbioneta': {
        'year': None,
        'history': (
            'Sabbioneta is a southeastern Lombardy IGT around Sabbioneta in Mantua Province (EU PGI-IT-A1082). It covers still whites, rosés, reds, novello and single-variety bottlings including Lambrusco, Cabernet, Trebbiano and Riesling.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A1082)')],
            [EU_SABB]
        ),
        'search': ['Sabbioneta', 'Sabbioneta IGT'],
    },
    'it-salaparuta': {
        'year': None,
        'history': (
            'Salaparuta is a western Sicilian DOC in the Belice valley of Trapani Province (EU PDO-IT-A0795). It pairs Catarratto-led whites with Nero d’Avola reds (two-year wood-aged Riserva), novello and single-variety wines.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0795)')],
            [EU_SALA]
        ),
        'search': ['Salaparuta', 'Salaparuta DOC'],
    },
    'it-salento': {
        'year': None,
        'history': (
            'Salento is a southern Puglian IGT spanning Brindisi, Lecce and Taranto provinces (EU PGI-IT-A0602). It covers whites, reds and rosés across still, frizzante, spumante, late-harvest, passito and single-variety styles.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0602)')],
            [EU_SALE]
        ),
        'search': ['Salento', 'Salento IGT'],
    },
    'it-salina': {
        'year': None,
        'history': (
            'Salina is an Aeolian-islands Sicilian IGT centered on Salina in Messina Province (EU PGI-IT-A0809). It covers dry-to-sweet whites, reds, rosés and single-variety wines.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0809)')],
            [EU_SALI]
        ),
        'search': ['Salina', 'Salina IGT'],
    },
    'it-sambuca-di-sicilia': {
        'year': None,
        'history': (
            'Sambuca di Sicilia is a southwestern Sicilian DOC in Agrigento Province (EU PDO-IT-A0797). It spans Ansonica-led whites, Nero d’Avola reds and rosés, two-year wood-aged Riserva, varietals and Ansonica passito.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0797)')],
            [EU_SAMB]
        ),
        'search': ['Sambuca di Sicilia', 'Sambuca di Sicilia DOC'],
    },
    'it-san-colombano-al-lambro': {
        'year': None,
        'history': (
            'San Colombano al Lambro (also San Colombano) is a Lombardy DOC on the isolated hill between Milan, Lodi and Pavia (EU PDO-IT-A1054). It pairs Croatina–Barbera reds (two-year Riserva) with Chardonnay–Pinot Nero whites.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1054)')],
            [EU_SCOL]
        ),
        'search': ['San Colombano al Lambro', 'San Colombano DOC', 'San Colombano al Lambro DOC'],
    },
    'it-san-gimignano': {
        'year': None,
        'history': (
            'San Gimignano is a central Tuscan DOC around San Gimignano in Siena Province covering reds, rosato and Vin Santo alongside Vernaccia di San Gimignano (EU PDO-IT-A1464). Built on Sangiovese and varietal reds, it includes 24-month Riserva, Vin Santo and Occhio di Pernice.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1464)')],
            [EU_SGIM]
        ),
        'search': ['San Gimignano', 'San Gimignano DOC'],
    },
    'it-san-ginesio': {
        'year': None,
        'history': (
            'San Ginesio is a central Marche DOC in Macerata Province (EU PDO-IT-A0426). It pairs a dry Sangiovese-led ruby red with dry and sweet sparkling red Vernaccia Nera spumanti.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0426)')],
            [EU_SGIN]
        ),
        'search': ['San Ginesio', 'San Ginesio DOC'],
    },
    'it-san-martino-della-battaglia': {
        'year': None,
        'history': (
            'San Martino della Battaglia is a southern Lake Garda white-wine DOC straddling Brescia (Lombardy) and Verona (Veneto) (EU PDO-IT-A1318). Built on at least 80% Tocai Friulano, it produces a dry almond-tinged white and a fortified sweet liquoroso.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1318)')],
            [EU_SMBA]
        ),
        'search': ['San Martino della Battaglia', 'San Martino della Battaglia DOC'],
    },
    'it-san-severo': {
        'year': None,
        'history': (
            'San Severo is a northern Puglian DOC in Foggia Province (EU PDO-IT-A0568). It covers Bombino Bianco and Trebbiano whites (still, frizzante and spumante), Falanghina and Malvasia varietals, rosati and structured reds (18-month Riserva).',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0568)')],
            [EU_SSEV]
        ),
        'search': ['San Severo', 'San Severo DOC'],
    },
    'it-san-torpe': {
        'year': None,
        'history': (
            'San Torpè is a western Tuscan DOC in Pisa Province (EU PDO-IT-A1488). It spans dry Trebbiano-led whites, Chardonnay, Sauvignon and Vermentino varietals, Sangiovese rosato and wood-aged Vin Santo.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1488)')],
            [EU_STOR]
        ),
        'search': ['San Torpè', 'San Torpe', 'San Torpè DOC'],
    },
    'it-sangue-di-giuda': {
        'year': None,
        'history': (
            "Sangue di Giuda (also Sangue di Giuda dell'Oltrepò Pavese) is a southern Lombardy sweet red DOC in Pavia Province (EU PDO-IT-A0979). Built on Barbera and Croatina, it produces deeply coloured sweet still, frizzante and spumante reds.",
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0979)')],
            [EU_SGIU]
        ),
        'search': ['Sangue di Giuda', "Sangue di Giuda dell'Oltrepò Pavese", 'Sangue di Giuda DOC'],
    },
    'it-sannio': {
        'year': None,
        'history': (
            'Sannio is a Benevento-province Campania DOC covering the hills of the Sannio area (EU PDO-IT-A0281). It spans Trebbiano–Malvasia whites, Sangiovese and Aglianico reds (two-year Riservas), varietals, passiti and sparkling wines.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0281)')],
            [EU_SNIO]
        ),
        'search': ['Sannio', 'Sannio DOC'],
    },
    'it-sant-antimo': {
        'year': None,
        'history': (
            "Sant'Antimo is a southern Tuscan DOC overlapping the Montalcino commune in Siena Province (EU PDO-IT-A1486). It covers dry whites, reds, international varietals (Chardonnay, Sauvignon, Cabernet, Merlot, Pinot Nero), Vin Santo and Occhio di Pernice.",
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1486)')],
            [EU_SANT]
        ),
        'search': ["Sant'Antimo", 'Sant Antimo', "Sant'Antimo DOC"],
    },
    'it-santa-margherita-di-belice': {
        'year': None,
        'history': (
            'Santa Margherita di Belice is a southwestern Sicilian DOC in Agrigento Province (EU PDO-IT-A0798). It pairs Ansonica, Grecanico and Catarratto dry whites with structured Nero d’Avola, Sangiovese and Cabernet Sauvignon reds.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0798)')],
            [EU_SMBE]
        ),
        'search': ['Santa Margherita di Belice', 'Santa Margherita di Belice DOC'],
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
    for rid, x in G76.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')



def fix_wines():
    p = ROOT / 'data/wines/it-rosso-di-montalcino.json'
    w = json.loads(p.read_text('utf8'))
    w['producers']['selection_note'] = 'A selection of well-known producers; each one is named on the official source shown under it. The producer map dates from 2024.'
    p.write_text(json.dumps(w, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in G76.items():
        apply(rid, x)
    search_names()
    fix_wines()
    print(len(G76), 'regions')
