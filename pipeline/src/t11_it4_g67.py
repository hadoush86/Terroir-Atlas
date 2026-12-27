"""Tier 11, eleventh list (Italy 413), group 67 (27 Dec 2026): Italy IV — fourth 25 of 413 remaining Italian PDOs/PGIs (1,197 curated total — Eleventh List 4/17).

Run after t11_it3_g66.py, before build_curated.py. Safe to run again: every value is set, not appended.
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

EU_CLER = EAMB('PDO-IT-A0748', 'Casteller')
EU_CJVR = EAMB('PDO-IT-A0483', 'Castelli di Jesi Verdicchio Riserva')
EU_CROM = EAMB('PDO-IT-A0695', 'Castelli Romani')
EU_CMSO = EAMB('PGI-IT-A0254', 'Catalanesca del Monte Somma')
EU_CELL = EAMB('PDO-IT-A1108', 'Cellatica')
EU_CAFF = EAMB('PDO-IT-A0698', 'Cesanese di Affile')
EU_COLE = EAMB('PDO-IT-A0699', 'Cesanese di Olevano Romano')
EU_CILE = EAMB('PDO-IT-A0243', 'Cilento')
EU_CIRC = EAMB('PDO-IT-A0700', 'Circeo')
EU_CIRC2 = EAMB('PDO-IT-03209', 'Cirò Classico')
EU_CIST = EAMB('PDO-IT-A1092', "Cisterna d'Asti")
EU_CIVA = EAMB('PGI-IT-A0766', "Civitella d'Agliano")
EU_CALB = EAMB('PDO-IT-A0701', 'Colli Albani')
EU_CALT = EAMB('PDO-IT-A0838', 'Colli Altotiberini')
EU_CBER = EAMB('PDO-IT-A0450', 'Colli Berici')
EU_CBOL = EAMB('PDO-IT-A0289', 'Colli Bolognesi')
EU_CPIG = EAMB('PDO-IT-A0284', 'Colli Bolognesi Pignoletto')
EU_CCIM = EAMB('PGI-IT-A0767', 'Colli Cimini')
EU_CIMO = EAMB('PDO-IT-A0290', "Colli d'Imola")
EU_CLIM = EAMB('PGI-IT-A0788', 'Colli del Limbara')
EU_CTRA = EAMB('PDO-IT-A0839', 'Colli del Trasimeno')
EU_CSAB = EAMB('PDO-IT-A0702', 'Colli della Sabina')
EU_CTOC = EAMB('PGI-IT-A1436', 'Colli della Toscana centrale')
EU_CCON = EAMB('PDO-IT-A0453', 'Colli di Conegliano')
EU_CFAE = EAMB('PDO-IT-A0291', 'Colli di Faenza')

G67 = {
    'it-casteller': {
        'year': None,
        'history': (
            'Casteller is a Trentino red-wine DOC in the Adige valley of northern Italy (EU PDO-IT-A0748). Built on Merlot with Schiava and Lambrusco, it produces dry, harmonious ruby reds.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0748)')],
            [EU_CLER]
        ),
        'search': ['Casteller', 'Casteller DOC'],
    },
    'it-castelli-di-jesi-verdicchio-riserva': {
        'year': None,
        'history': (
            'Castelli di Jesi Verdicchio Riserva is a Marche white-wine DOCG centred on Jesi in Ancona and Macerata provinces (EU PDO-IT-A0483). Dedicated to Verdicchio, it covers aged, savoury, mineral Riserva whites including Classico.',
            [('EU PDO', 'Italian DOCG registered on EU eAmbrosia (PDO-IT-A0483)')],
            [EU_CJVR]
        ),
        'search': ['Castelli di Jesi Verdicchio Riserva', 'Castelli di Jesi Verdicchio Riserva DOCG'],
    },
    'it-castelli-romani': {
        'year': None,
        'history': (
            'Castelli Romani is a Lazio DOC across the volcanic Alban Hills southeast of Rome (EU PDO-IT-A0695). It covers fresh dry, amabile and frizzante whites, rosato, ruby reds and novello.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0695)')],
            [EU_CROM]
        ),
        'search': ['Castelli Romani', 'Castelli Romani DOC'],
    },
    'it-catalanesca-del-monte-somma': {
        'year': None,
        'history': (
            'Catalanesca del Monte Somma is a Campanian white-wine IGT on the northern volcanic slopes of Monte Somma–Vesuvius near Naples (EU PGI-IT-A0254). Made from Catalanesca, it yields dry floral whites and golden sweet passito.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0254)')],
            [EU_CMSO]
        ),
        'search': ['Catalanesca del Monte Somma', 'Catalanesca del Monte Somma IGT'],
    },
    'it-cellatica': {
        'year': None,
        'history': (
            'Cellatica is a Lombard red-wine DOC on the hills northwest of Brescia (EU PDO-IT-A1108). Blending Marzemino, Barbera, Schiava and Incrocio Terzi, it produces dry, savoury ruby reds including a Superiore tier.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1108)')],
            [EU_CELL]
        ),
        'search': ['Cellatica', 'Cellatica DOC'],
    },
    'it-cesanese-di-affile': {
        'year': None,
        'history': (
            'Cesanese di Affile (Affile) is a Lazio red-wine DOC in the hills east of Rome (EU PDO-IT-A0698). Built on Cesanese di Affile, it spans dry, soft ruby reds, a sweet version and a 24-month-aged velvety Riserva.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0698)')],
            [EU_CAFF]
        ),
        'search': ['Cesanese di Affile', 'Cesanese di Affile DOC', 'Affile DOC'],
    },
    'it-cesanese-di-olevano-romano': {
        'year': None,
        'history': (
            'Cesanese di Olevano Romano (Olevano Romano) is a Lazio red-wine DOC southeast of Rome (EU PDO-IT-A0699). Based on Cesanese, it covers dry, amabile, dolce and dolce frizzante reds plus Superiore and 24-month Riserva.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0699)')],
            [EU_COLE]
        ),
        'search': ['Cesanese di Olevano Romano', 'Cesanese di Olevano Romano DOC', 'Olevano Romano DOC'],
    },
    'it-cilento': {
        'year': None,
        'history': (
            'Cilento is a southern Campanian DOC along the hills and coast of Salerno Province (EU PDO-IT-A0243). It pairs Aglianico reds (including three-year Riserva) and blended Rosso with Fiano and blended Bianco plus fresh rosato.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0243)')],
            [EU_CILE]
        ),
        'search': ['Cilento', 'Cilento DOC'],
    },
    'it-circeo': {
        'year': None,
        'history': (
            'Circeo is a coastal southern Lazio DOC in Latina Province around Monte Circeo (EU PDO-IT-A0700). It covers Trebbiano whites, Merlot and Sangiovese reds, rosato, novello, frizzante and sparkling wines.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0700)')],
            [EU_CIRC]
        ),
        'search': ['Circeo', 'Circeo DOC'],
    },
    'it-ciro-classico': {
        'year': None,
        'history': (
            'Cirò Classico is a Calabrian red-wine DOCG on the Ionian coast of Crotone Province (EU PDO-IT-03209). Dedicated to Gaglioppo, its dry, full-bodied reds are aged for at least 36 months including 6 months in wood.',
            [('EU PDO', 'Italian DOCG registered on EU eAmbrosia (PDO-IT-03209)')],
            [EU_CIRC2]
        ),
        'search': ['Cirò Classico', 'Ciro Classico', 'Cirò Classico DOCG'],
    },
    'it-cisterna-d-asti': {
        'year': None,
        'history': (
            "Cisterna d'Asti is a Piedmontese red-wine DOC on the hills between Asti and Cuneo provinces (EU PDO-IT-A1092). Based on Croatina, it yields fruity ruby reds and a ten-month-aged dry Superiore.",
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1092)')],
            [EU_CIST]
        ),
        'search': ["Cisterna d'Asti", "Cisterna d'Asti DOC"],
    },
    'it-civitella-d-agliano': {
        'year': None,
        'history': (
            "Civitella d'Agliano is a northern Lazio IGT in Viterbo Province near the Umbrian border (EU PGI-IT-A0766). It covers still and frizzante dry whites, ruby-to-garnet reds, novello and cherry-pink rosato.",
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0766)')],
            [EU_CIVA]
        ),
        'search': ["Civitella d'Agliano", "Civitella d'Agliano IGT"],
    },
    'it-colli-albani': {
        'year': None,
        'history': (
            'Colli Albani is a Lazio white-wine DOC on the volcanic Alban Hills southeast of Rome (EU PDO-IT-A0701). Made from Malvasia and Trebbiano, it spans dry to sweet whites alongside novello, spumante and Superiore.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0701)')],
            [EU_CALB]
        ),
        'search': ['Colli Albani', 'Colli Albani DOC'],
    },
    'it-colli-altotiberini': {
        'year': None,
        'history': (
            'Colli Altotiberini is a northern Umbrian DOC in the upper Tiber valley of Perugia Province (EU PDO-IT-A0838). It covers Trebbiano and Grechetto whites (including Superiore), Sangiovese and Merlot reds (plus Riserva), rosato and novello.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0838)')],
            [EU_CALT]
        ),
        'search': ['Colli Altotiberini', 'Colli Altotiberini DOC'],
    },
    'it-colli-berici': {
        'year': None,
        'history': (
            'Colli Berici is a Veneto DOC on the limestone hills south of Vicenza (EU PDO-IT-A0450). It spans dry whites, spumante and passito alongside Bordeaux-variety reds and local Tai Rosso (Barbarano).',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0450)')],
            [EU_CBER]
        ),
        'search': ['Colli Berici', 'Colli Berici DOC'],
    },
    'it-colli-bolognesi': {
        'year': None,
        'history': (
            'Colli Bolognesi is an Emilia-Romagna hillside DOC southwest of Bologna (EU PDO-IT-A0289). It produces varietal Barbera (still, frizzante and 36-month Riserva), Merlot, Cabernet Sauvignon and dry or off-dry whites.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0289)')],
            [EU_CBOL]
        ),
        'search': ['Colli Bolognesi', 'Colli Bolognesi DOC'],
    },
    'it-colli-bolognesi-pignoletto': {
        'year': None,
        'history': (
            'Colli Bolognesi Pignoletto is an Emilia-Romagna white-wine DOCG in the hills around Bologna (EU PDO-IT-A0284). Built on Grechetto Gentile (Pignoletto), it covers floral frizzante, spumante, Superiore and Classico Superiore.',
            [('EU PDO', 'Italian DOCG registered on EU eAmbrosia (PDO-IT-A0284)')],
            [EU_CPIG]
        ),
        'search': ['Colli Bolognesi Pignoletto', 'Colli Bolognesi Pignoletto DOCG'],
    },
    'it-colli-cimini': {
        'year': None,
        'history': (
            'Colli Cimini is a northern Lazio IGT across the volcanic Cimini hills of Viterbo Province (EU PGI-IT-A0767). It covers dry to sweet whites (including late-harvest and passito), reds, novello and cerasuolo rosato.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0767)')],
            [EU_CCIM]
        ),
        'search': ['Colli Cimini', 'Colli Cimini IGT'],
    },
    'it-colli-d-imola': {
        'year': None,
        'history': (
            "Colli d'Imola is an Emilia-Romagna hillside DOC around Imola in Bologna Province (EU PDO-IT-A0290). It produces dry to sweet still and frizzante whites alongside Sangiovese and Cabernet Sauvignon reds (including 18-month Riserva).",
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0290)')],
            [EU_CIMO]
        ),
        'search': ["Colli d'Imola", "Colli d'Imola DOC"],
    },
    'it-colli-del-limbara': {
        'year': None,
        'history': (
            'Colli del Limbara is a northern Sardinian IGT around Monte Limbara in Sassari Province (EU PGI-IT-A0788). It spans dry to sweet still, frizzante and novello whites, reds and rosés.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0788)')],
            [EU_CLIM]
        ),
        'search': ['Colli del Limbara', 'Colli del Limbara IGT'],
    },
    'it-colli-del-trasimeno': {
        'year': None,
        'history': (
            'Colli del Trasimeno (Trasimeno) is a western Umbrian DOC circling Lake Trasimeno in Perugia Province (EU PDO-IT-A0839). It covers Grechetto whites, Gamay, Merlot and Cabernet reds (including two-year Riserva), rosato, sparkling and Vin Santo.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0839)')],
            [EU_CTRA]
        ),
        'search': ['Colli del Trasimeno', 'Colli del Trasimeno DOC', 'Trasimeno DOC'],
    },
    'it-colli-della-sabina': {
        'year': None,
        'history': (
            'Colli della Sabina is a Lazio DOC in the Sabine hills of Rieti and Rome provinces northeast of Rome (EU PDO-IT-A0702). It produces dry to medium-sweet Malvasia del Lazio whites and Sangiovese–Montepulciano reds.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0702)')],
            [EU_CSAB]
        ),
        'search': ['Colli della Sabina', 'Colli della Sabina DOC'],
    },
    'it-colli-della-toscana-centrale': {
        'year': None,
        'history': (
            'Colli della Toscana centrale is a central Tuscan IGT spanning Florence, Arezzo, Prato, Pistoia and Siena provinces (EU PGI-IT-A1436). It covers fresh reds and novello, pale rosati, and still and frizzante whites.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A1436)')],
            [EU_CTOC]
        ),
        'search': ['Colli della Toscana centrale', 'Colli della Toscana centrale IGT'],
    },
    'it-colli-di-conegliano': {
        'year': None,
        'history': (
            'Colli di Conegliano is a Veneto DOCG in the Treviso hills around Conegliano (EU PDO-IT-A0453). It covers dry whites, two-year-aged tannic reds, golden Torchiato di Fregona and Marzemino-based Refrontolo passito.',
            [('EU PDO', 'Italian DOCG registered on EU eAmbrosia (PDO-IT-A0453)')],
            [EU_CCON]
        ),
        'search': ['Colli di Conegliano', 'Colli di Conegliano DOCG', 'Refrontolo Passito', 'Torchiato di Fregona'],
    },
    'it-colli-di-faenza': {
        'year': None,
        'history': (
            'Colli di Faenza is an Emilia-Romagna DOC in the Apennine foothills around Faenza in Ravenna and Forlì-Cesena provinces (EU PDO-IT-A0291). It spans Pinot Bianco and Trebbiano whites alongside Cabernet–Sangiovese reds and 24-month Riserva.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0291)')],
            [EU_CFAE]
        ),
        'search': ['Colli di Faenza', 'Colli di Faenza DOC'],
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
    for rid, x in G67.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in G67.items():
        apply(rid, x)
    search_names()
    print(len(G67), 'regions')
