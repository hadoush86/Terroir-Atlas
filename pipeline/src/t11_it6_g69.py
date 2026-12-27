"""Tier 11, eleventh list (Italy 413), group 69 (27 Dec 2026): Italy VI — sixth 25 of 413 remaining Italian PDOs/PGIs (1,247 curated total — Eleventh List 6/17).

Run after t11_it5_g68.py, before build_curated.py. Safe to run again: every value is set, not appended.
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

EU_CTMA = EAMB('PDO-IT-A0876', 'Colline Teramane Montepulciano d’Abruzzo')
EU_CONS = EAMB('PGI-IT-A0519', 'Conselvano')
EU_CSCL = EAMB('PDO-IT-A0775', 'Contea di Sclafani')
EU_CENT = EAMB('PDO-IT-A0776', 'Contessa Entellina')
EU_CGUE = EAMB('PDO-IT-A0879', 'Controguerra')
EU_COPE = EAMB('PDO-IT-A0547', 'Copertino')
EU_CORI = EAMB('PDO-IT-A0706', 'Cori')
EU_CAMO = EAMB('PDO-IT-A1111', "Cortese dell'Alto Monferrato")
EU_CBPA = EAMB('PDO-IT-A0456', 'Corti Benedettine del Padovano')
EU_CORT = EAMB('PDO-IT-A1518', 'Cortona')
EU_CAMA = EAMB('PDO-IT-A0278', "Costa d'Amalfi")
EU_CERO = EAMB('PGI-IT-A0768', 'Costa Etrusco Romana')
EU_CTOS = EAMB('PGI-IT-A1434', 'Costa Toscana')
EU_CVIO = EAMB('PGI-IT-A0640', 'Costa Viola')
EU_CSES = EAMB('PDO-IT-A1138', 'Coste della Sesia')
EU_CURT = EAMB('PDO-IT-A1042', 'Curtefranca')
EU_DAUN = EAMB('PGI-IT-A0599', 'Daunia')
EU_DNIV = EAMB('PDO-IT-A0777', 'Delia Nivolelli')
EU_EMIL = EAMB('PGI-IT-A0509', "dell'Emilia")
EU_DACQ = EAMB('PDO-IT-A1139', "Dolcetto d'Acqui")
EU_DALB = EAMB('PDO-IT-A1142', "Dolcetto d'Alba")
EU_DAST = EAMB('PDO-IT-A1174', "Dolcetto d'Asti")
EU_DDIA = EAMB('PDO-IT-A1324', "Dolcetto di Diano d'Alba")
EU_DOVA = EAMB('PDO-IT-A1176', 'Dolcetto di Ovada')
EU_DOVS = EAMB('PDO-IT-A1319', 'Dolcetto di Ovada Superiore')

G69 = {
    'it-colline-teramane-montepulciano-d-abruzzo': {
        'year': None,
        'history': (
            'Colline Teramane Montepulciano d’Abruzzo is a northern Abruzzo red-wine DOCG across the hills of Teramo Province (EU PDO-IT-A0876). Built on Montepulciano, it produces dry, tannic reds aged at least 12 months and a three-year Riserva including one year in wood.',
            [('EU PDO', 'Italian DOCG registered on EU eAmbrosia (PDO-IT-A0876)')],
            [EU_CTMA]
        ),
        'search': ['Colline Teramane Montepulciano d’Abruzzo', "Colline Teramane Montepulciano d'Abruzzo", 'Colline Teramane DOCG'],
    },
    'it-conselvano': {
        'year': None,
        'history': (
            'Conselvano is a Veneto IGT on the alluvial plains around Conselve south of Padua (EU PGI-IT-A0519). Its specification covers still and frizzante whites, rosés and reds.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0519)')],
            [EU_CONS]
        ),
        'search': ['Conselvano', 'Conselvano IGT'],
    },
    'it-contea-di-sclafani': {
        'year': None,
        'history': (
            "Contea di Sclafani (Valledolmo-Contea di Sclafani) is an inland Sicilian DOC across Palermo, Caltanissetta and Agrigento provinces (EU PDO-IT-A0775). It pairs Catarratto whites with structured Nero d'Avola and Perricone reds, Riserva and late-harvest wines.",
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0775)')],
            [EU_CSCL]
        ),
        'search': ['Contea di Sclafani', 'Contea di Sclafani DOC', 'Valledolmo-Contea di Sclafani'],
    },
    'it-contessa-entellina': {
        'year': None,
        'history': (
            'Contessa Entellina is a western Sicilian hillside DOC in Palermo Province (EU PDO-IT-A0776). It covers fresh Grecanico, Ansonica, Catarratto and international whites, velvety reds (including Riserva), rosé and late-harvest white.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0776)')],
            [EU_CENT]
        ),
        'search': ['Contessa Entellina', 'Contessa Entellina DOC'],
    },
    'it-controguerra': {
        'year': None,
        'history': (
            'Controguerra is a northern Abruzzo DOC on the hills of Teramo Province near the Marche border (EU PDO-IT-A0879). It spans Montepulciano reds (including Riserva and novello), dry whites, classic-method spumante and dry-to-sweet passiti.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0879)')],
            [EU_CGUE]
        ),
        'search': ['Controguerra', 'Controguerra DOC'],
    },
    'it-copertino': {
        'year': None,
        'history': (
            'Copertino is a Salento Apulian DOC in Lecce Province, southern Italy (EU PDO-IT-A0547). Built on Negroamaro, it produces dry, velvety, generous ruby reds and dry salmon-pink rosato.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0547)')],
            [EU_COPE]
        ),
        'search': ['Copertino', 'Copertino DOC'],
    },
    'it-cori': {
        'year': None,
        'history': (
            'Cori is a Lazio hillside DOC on the Lepini foothills in Latina Province southeast of Rome (EU PDO-IT-A0706). It showcases indigenous Bellone whites and Nero Buono reds (including a two-year Riserva).',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0706)')],
            [EU_CORI]
        ),
        'search': ['Cori', 'Cori DOC'],
    },
    'it-cortese-dell-alto-monferrato': {
        'year': None,
        'history': (
            "Cortese dell'Alto Monferrato is a Piedmontese white-wine DOC across the hills of Alessandria and Asti provinces (EU PDO-IT-A1111). Dedicated to Cortese, it yields dry savoury still whites alongside frizzante and brut-nature to brut spumante.",
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1111)')],
            [EU_CAMO]
        ),
        'search': ["Cortese dell'Alto Monferrato", "Cortese dell'Alto Monferrato DOC"],
    },
    'it-corti-benedettine-del-padovano': {
        'year': None,
        'history': (
            'Corti Benedettine del Padovano is a Veneto DOC on the southern plains of Padua and Venice provinces (EU PDO-IT-A0456). It spans Tai, Pinot and Chardonnay whites, Merlot, Cabernet and Raboso reds, rosato and aromatic Moscato spumante.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0456)')],
            [EU_CBPA]
        ),
        'search': ['Corti Benedettine del Padovano', 'Corti Benedettine del Padovano DOC'],
    },
    'it-cortona': {
        'year': None,
        'history': (
            'Cortona is an eastern Tuscan DOC on the hills overlooking the Val di Chiana in Arezzo Province (EU PDO-IT-A1518). Known for dry Syrah, Cabernet Sauvignon, Merlot and Sangiovese reds (with two-year Riserva), it also covers whites and long-aged Vin Santo.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1518)')],
            [EU_CORT]
        ),
        'search': ['Cortona', 'Cortona DOC'],
    },
    'it-costa-d-amalfi': {
        'year': None,
        'history': (
            "Costa d'Amalfi is a Campanian coastal DOC on the steep terraced cliffs of the Amalfi Peninsula in Salerno Province (EU PDO-IT-A0278). It covers dry whites, medium-bodied tannic reds, fresh rosato, dry-to-sweet passiti and classic-method spumante.",
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0278)')],
            [EU_CAMA]
        ),
        'search': ["Costa d'Amalfi", "Costa d'Amalfi DOC", 'Amalfi Coast DOC'],
    },
    'it-costa-etrusco-romana': {
        'year': None,
        'history': (
            'Costa Etrusco Romana is a coastal Lazio IGT along the Tyrrhenian seaboard north of Rome (EU PGI-IT-A0768). It covers dry to sweet whites (Fiano, Malvasia Puntinata, Vermentino, Chardonnay) and reds (Sangiovese, Merlot, Syrah, Cabernet Sauvignon).',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0768)')],
            [EU_CERO]
        ),
        'search': ['Costa Etrusco Romana', 'Costa Etrusco Romana IGT'],
    },
    'it-costa-toscana': {
        'year': None,
        'history': (
            'Costa Toscana is a coastal Tuscan IGT spanning the Tyrrhenian provinces of Tuscany (EU PGI-IT-A1434). It covers structured reds, soft whites, floral rosés, frizzante, novello, late-harvest and passito wines.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A1434)')],
            [EU_CTOS]
        ),
        'search': ['Costa Toscana', 'Costa Toscana IGT'],
    },
    'it-costa-viola': {
        'year': None,
        'history': (
            'Costa Viola is a coastal southwestern Calabrian IGT on the terraced Tyrrhenian cliffs of Reggio Calabria Province (EU PGI-IT-A0640). It covers dry straw-yellow whites, warm ruby reds, fresh rosés and novello.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0640)')],
            [EU_CVIO]
        ),
        'search': ['Costa Viola', 'Costa Viola IGT'],
    },
    'it-coste-della-sesia': {
        'year': None,
        'history': (
            'Coste della Sesia is a northern Piedmontese DOC spanning Biella and Vercelli provinces in Alto Piemonte (EU PDO-IT-A1138). It covers Nebbiolo (Spanna), Croatina and Vespolina reds, dry rosato and Erbaluce bianco.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1138)')],
            [EU_CSES]
        ),
        'search': ['Coste della Sesia', 'Coste della Sesia DOC'],
    },
    'it-curtefranca': {
        'year': None,
        'history': (
            'Curtefranca is a Lombard still-wine DOC sharing the Franciacorta morainic hills of Brescia Province (EU PDO-IT-A1042). It produces dry, floral-savoury Bianco and medium-bodied ruby Rosso, including single-vineyard Vigna bottlings.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1042)')],
            [EU_CURT]
        ),
        'search': ['Curtefranca', 'Curtefranca DOC'],
    },
    'it-daunia': {
        'year': None,
        'history': (
            'Daunia is a northern Apulian IGT across Foggia Province (EU PGI-IT-A0599). It spans dry to medium-dry whites, reds and rosés alongside frizzante, spumante, overripe-grape and passito wines.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0599)')],
            [EU_DAUN]
        ),
        'search': ['Daunia', 'Daunia IGT'],
    },
    'it-delia-nivolelli': {
        'year': None,
        'history': (
            'Delia Nivolelli is a western Sicilian DOC in Trapani Province (EU PDO-IT-A0777). It covers dry Grecanico, Grillo, Inzolia, Damaschino and international whites, full-bodied reds, spumante and sweet wines.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0777)')],
            [EU_DNIV]
        ),
        'search': ['Delia Nivolelli', 'Delia Nivolelli DOC'],
    },
    'it-dell-emilia': {
        'year': None,
        'history': (
            "Emilia (dell'Emilia) is a broad Emilia-Romagna IGT spanning the western and central provinces of Emilia (EU PGI-IT-A0509). It covers dry to sweet still, frizzante, sparkling, passito and partially fermented grape-must wines.",
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0509)')],
            [EU_EMIL]
        ),
        'search': ["dell'Emilia", 'Emilia IGT', "dell'Emilia IGT"],
    },
    'it-dolcetto-d-acqui': {
        'year': None,
        'history': (
            "Dolcetto d'Acqui is a Piedmontese red-wine DOC around Acqui Terme in Alessandria Province (EU PDO-IT-A1139). Made from Dolcetto, it produces dry, soft, almond-finished ruby reds including a one-year-aged Superiore.",
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1139)')],
            [EU_DACQ]
        ),
        'search': ["Dolcetto d'Acqui", "Dolcetto d'Acqui DOC"],
    },
    'it-dolcetto-d-alba': {
        'year': None,
        'history': (
            "Dolcetto d'Alba is a Piedmontese red-wine DOC across the Langhe and Roero hills around Alba in Cuneo and Asti provinces (EU PDO-IT-A1142). Dedicated to Dolcetto, it yields dry, fruity, almond-finished reds including a 12-month Superiore.",
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1142)')],
            [EU_DALB]
        ),
        'search': ["Dolcetto d'Alba", "Dolcetto d'Alba DOC"],
    },
    'it-dolcetto-d-asti': {
        'year': None,
        'history': (
            "Dolcetto d'Asti is a Piedmontese red-wine DOC across Asti Province (EU PDO-IT-A1174). Dedicated to Dolcetto, it yields bright ruby, vinous dry reds alongside a one-year-aged Superiore.",
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1174)')],
            [EU_DAST]
        ),
        'search': ["Dolcetto d'Asti", "Dolcetto d'Asti DOC"],
    },
    'it-dolcetto-di-diano-d-alba': {
        'year': None,
        'history': (
            "Dolcetto di Diano d'Alba (Diano d'Alba) is a Piedmontese red-wine DOCG centred on the commune of Diano d'Alba in the Langhe hills (EU PDO-IT-A1324). Made from Dolcetto, it yields dry, fruity, almond-finished reds including a 10-month Superiore.",
            [('EU PDO', 'Italian DOCG registered on EU eAmbrosia (PDO-IT-A1324)')],
            [EU_DDIA]
        ),
        'search': ["Dolcetto di Diano d'Alba", "Diano d'Alba", "Diano d'Alba DOCG"],
    },
    'it-dolcetto-di-ovada': {
        'year': None,
        'history': (
            'Dolcetto di Ovada is a Piedmontese red-wine DOC on the Apennine foothills around Ovada in Alessandria Province (EU PDO-IT-A1176). Made from Dolcetto, it yields dry, soft, fruity and almondy ruby reds.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1176)')],
            [EU_DOVA]
        ),
        'search': ['Dolcetto di Ovada', 'Dolcetto di Ovada DOC'],
    },
    'it-dolcetto-di-ovada-superiore': {
        'year': None,
        'history': (
            'Dolcetto di Ovada Superiore (Ovada) is a Piedmontese red-wine DOCG around Ovada in southern Alessandria Province (EU PDO-IT-A1319). Made from Dolcetto, it requires at least 12 months of ageing (20 months for single-vineyard Vigna).',
            [('EU PDO', 'Italian DOCG registered on EU eAmbrosia (PDO-IT-A1319)')],
            [EU_DOVS]
        ),
        'search': ['Dolcetto di Ovada Superiore', 'Ovada DOCG', 'Dolcetto di Ovada Superiore DOCG'],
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
    for rid, x in G69.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in G69.items():
        apply(rid, x)
    search_names()
    print(len(G69), 'regions')
