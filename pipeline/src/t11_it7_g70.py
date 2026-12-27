"""Tier 11, eleventh list (Italy 413), group 70 (27 Dec 2026): Italy VII — seventh 25 of 413 remaining Italian PDOs/PGIs (1,272 curated total — Eleventh List 7/17).

Run after t11_it6_g69.py, before build_curated.py. Safe to run again: every value is set, not appended.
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

EU_DUGE = EAMB('PGI-IT-A0256', 'Dugenta')
EU_ELBA = EAMB('PDO-IT-A1519', 'Elba')
EU_ELAP = EAMB('PDO-IT-A1237', 'Elba Aleatico Passito')
EU_ELOR = EAMB('PDO-IT-A0778', 'Eloro')
EU_EMRO = EAMB('PDO-IT-02770', 'Emilia-Romagna')
EU_EPOM = EAMB('PGI-IT-A0258', 'Epomeo')
EU_ERIC = EAMB('PDO-IT-A0779', 'Erice')
EU_ESIN = EAMB('PDO-IT-A0434', 'Esino')
EU_ESTM = EAMB('PDO-IT-A0705', 'Est! Est!! Est!!! di Montefiascone')
EU_FALE = EAMB('PDO-IT-A0433', 'Falerio')
EU_FMAS = EAMB('PDO-IT-A0249', 'Falerno del Massico')
EU_FARA = EAMB('PDO-IT-A1178', 'Fara')
EU_FCER = EAMB('PGI-IT-A0806', 'Fontanarossa di Cerda')
EU_FORL = EAMB('PGI-IT-A0512', 'Forlì')
EU_FTAR = EAMB('PGI-IT-A0513', 'Fortana del Taro')
EU_FRAS = EAMB('PDO-IT-A0682', 'Frascati Superiore')
EU_FAST = EAMB('PDO-IT-A1180', "Freisa d'Asti")
EU_FCHI = EAMB('PDO-IT-A1181', 'Freisa di Chieri')
EU_FANN = EAMB('PDO-IT-A0905', 'Friuli Annia')
EU_FAQU = EAMB('PDO-IT-A0950', 'Friuli Aquileia')
EU_FGRA = EAMB('PDO-IT-A0954', 'Friuli Grave')
EU_FISO = EAMB('PDO-IT-A0959', 'Friuli Isonzo')
EU_FLAT = EAMB('PDO-IT-A0976', 'Friuli Latisana')
EU_FRUS = EAMB('PGI-IT-A0770', 'Frusinate')
EU_GABI = EAMB('PDO-IT-A1183', 'Gabiano')

G70 = {
    'it-dugenta': {
        'year': None,
        'history': (
            'Dugenta is a Campania IGT in Benevento Province (EU PGI-IT-A0256). Its specification covers dry and medium-dry whites, rosés, reds and a red novello.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0256)')],
            [EU_DUGE]
        ),
        'search': ['Dugenta', 'Dugenta IGT'],
    },
    'it-elba': {
        'year': None,
        'history': (
            'Elba is a Tuscan island DOC covering the Island of Elba in Livorno Province (EU PDO-IT-A1519). Its range spans dry whites, Sangiovese reds (with a 24-month Riserva), sparkling wines, passito and wood-aged Vin Santo.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1519)')],
            [EU_ELBA]
        ),
        'search': ['Elba', 'Elba DOC'],
    },
    'it-elba-aleatico-passito': {
        'year': None,
        'history': (
            'Elba Aleatico Passito (also Aleatico Passito dell’Elba) is a Tuscan island DOCG dedicated solely to sweet red wine from dried Aleatico grapes (EU PDO-IT-A1237).',
            [('EU PDO', 'Italian DOCG registered on EU eAmbrosia (PDO-IT-A1237)')],
            [EU_ELAP]
        ),
        'search': ['Elba Aleatico Passito', "Aleatico Passito dell'Elba", 'Aleatico Passito dell’Elba', 'Elba Aleatico Passito DOCG'],
    },
    'it-eloro': {
        'year': None,
        'history': (
            'Eloro is a southeastern Sicilian DOC across coastal Syracuse and Ragusa provinces (EU PDO-IT-A0778). Built on Nero d’Avola (Calabrese), Frappato and Perricone, it includes the Pachino subzone and a grey-pink rosato.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0778)')],
            [EU_ELOR]
        ),
        'search': ['Eloro', 'Eloro DOC', 'Eloro Pachino'],
    },
    'it-emilia-romagna': {
        'year': None,
        'history': (
            'Emilia-Romagna is a regional DOC centred on Pignoletto across Emilia-Romagna (EU PDO-IT-02770). Its specification covers still, frizzante and spumante whites plus passito and late-harvest styles.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-02770)')],
            [EU_EMRO]
        ),
        'search': ['Emilia-Romagna', 'Emilia-Romagna DOC', 'Emilia Romagna DOC'],
    },
    'it-epomeo': {
        'year': None,
        'history': (
            'Epomeo is a Campania IGT named after Mount Epomeo on the island of Ischia in Naples Province (EU PGI-IT-A0258). It covers dry whites, reds, rosés and sweet passito wines.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0258)')],
            [EU_EPOM]
        ),
        'search': ['Epomeo', 'Epomeo IGT'],
    },
    'it-erice': {
        'year': None,
        'history': (
            'Erice is a western Sicilian DOC around the hills of Erice in Trapani Province (EU PDO-IT-A0779). Its specification spans dry whites and reds (with a two-year Riserva), passito, late-harvest and sweet sparkling wines.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0779)')],
            [EU_ERIC]
        ),
        'search': ['Erice', 'Erice DOC'],
    },
    'it-esino': {
        'year': None,
        'history': (
            'Esino is a Marche DOC along the Esino river valley in Ancona and Macerata provinces (EU PDO-IT-A0434). It pairs Verdicchio-based whites with Sangiovese and Montepulciano reds, plus frizzante and novello styles.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0434)')],
            [EU_ESIN]
        ),
        'search': ['Esino', 'Esino DOC'],
    },
    'it-est-est-est-di-montefiascone': {
        'year': None,
        'history': (
            'Est! Est!! Est!!! di Montefiascone is a northern Lazio white-wine DOC on the hills around Montefiascone overlooking Lake Bolsena (EU PDO-IT-A0705). Built on Trebbiano and Malvasia, it is made dry, medium-dry, medium-sweet and spumante.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0705)')],
            [EU_ESTM]
        ),
        'search': ['Est! Est!! Est!!! di Montefiascone', 'Est Est Est di Montefiascone', 'Montefiascone DOC'],
    },
    'it-falerio': {
        'year': None,
        'history': (
            'Falerio is a southern Marche white-wine DOC across Ascoli Piceno and Fermo provinces (EU PDO-IT-A0433). Its specification covers dry Trebbiano-Passerina-Pecorino blends and a varietal Pecorino.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0433)')],
            [EU_FALE]
        ),
        'search': ['Falerio', 'Falerio DOC', 'Falerio Pecorino'],
    },
    'it-falerno-del-massico': {
        'year': None,
        'history': (
            'Falerno del Massico is a northern Campania DOC on the slopes of Mount Massico in Caserta Province (EU PDO-IT-A0249). It produces Aglianico-Piedirosso and Primitivo reds (aged one year, two for Riserva) alongside dry Falanghina whites.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0249)')],
            [EU_FMAS]
        ),
        'search': ['Falerno del Massico', 'Falerno del Massico DOC', 'Falerno'],
    },
    'it-fara': {
        'year': None,
        'history': (
            'Fara is an Alto Piemonte red-wine DOC in Fara Novarese and Briona in Novara Province (EU PDO-IT-A1178). Based on Nebbiolo with Vespolina and Uva Rara, it requires 22 months of ageing (12 in wood) and 34 months for Riserva.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1178)')],
            [EU_FARA]
        ),
        'search': ['Fara', 'Fara DOC'],
    },
    'it-fontanarossa-di-cerda': {
        'year': None,
        'history': (
            'Fontanarossa di Cerda is a Sicilian IGT in the hills around Cerda in Palermo Province (EU PGI-IT-A0806). It covers still, frizzante and novello whites, rosés and reds from dry to sweet.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0806)')],
            [EU_FCER]
        ),
        'search': ['Fontanarossa di Cerda', 'Fontanarossa di Cerda IGT'],
    },
    'it-forli': {
        'year': None,
        'history': (
            'Forlì is a Romagna IGT covering Forlì-Cesena Province in Emilia-Romagna (EU PGI-IT-A0512). Its range includes still, vivace, frizzante and spumante whites, rosés and reds plus red passito and novello.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0512)')],
            [EU_FORL]
        ),
        'search': ['Forlì', 'Forli', 'Forlì IGT'],
    },
    'it-fortana-del-taro': {
        'year': None,
        'history': (
            'Fortana del Taro is an Emilia-Romagna IGT in Parma Province devoted to Fortana (EU PGI-IT-A0513). It produces light ruby reds from dry to sweet, including frizzante and novello styles.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0513)')],
            [EU_FTAR]
        ),
        'search': ['Fortana del Taro', 'Fortana del Taro IGT'],
    },
    'it-frascati-superiore': {
        'year': None,
        'history': (
            'Frascati Superiore is a Lazio white-wine DOCG on the volcanic Castelli Romani slopes around Frascati, Grottaferrata and Monte Porzio Catone (EU PDO-IT-A0682). Built on Malvasia and Trebbiano, it includes a Riserva aged at least 12 months.',
            [('EU PDO', 'Italian DOCG registered on EU eAmbrosia (PDO-IT-A0682)')],
            [EU_FRAS]
        ),
        'search': ['Frascati Superiore', 'Frascati Superiore DOCG'],
    },
    'it-freisa-d-asti': {
        'year': None,
        'history': (
            'Freisa d’Asti is a Piedmontese red-wine DOC across Asti Province dedicated to Freisa (EU PDO-IT-A1180). It covers dry to amabile still, frizzante and spumante reds plus a wood-aged Superiore.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1180)')],
            [EU_FAST]
        ),
        'search': ["Freisa d'Asti", 'Freisa d’Asti', "Freisa d'Asti DOC"],
    },
    'it-freisa-di-chieri': {
        'year': None,
        'history': (
            'Freisa di Chieri is a Piedmontese red-wine DOC on the hills around Chieri east of Turin (EU PDO-IT-A1181). Dedicated to Freisa, it spans dry Secco, Superiore, sweet, frizzante and spumante versions.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1181)')],
            [EU_FCHI]
        ),
        'search': ['Freisa di Chieri', 'Freisa di Chieri DOC'],
    },
    'it-friuli-annia': {
        'year': None,
        'history': (
            'Friuli Annia is a Friuli-Venezia Giulia DOC on the coastal plain of southern Udine Province (EU PDO-IT-A0905). It covers varietal and blended whites, rosés, reds and quality sparkling wines.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0905)')],
            [EU_FANN]
        ),
        'search': ['Friuli Annia', 'Friuli Annia DOC'],
    },
    'it-friuli-aquileia': {
        'year': None,
        'history': (
            'Friuli Aquileia is a Friuli-Venezia Giulia DOC on the alluvial plain around Aquileia in Udine Province (EU PDO-IT-A0950). Its range spans varietal and blended whites and reds (two-year Riserva), rosato, novello and Chardonnay spumante.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0950)')],
            [EU_FAQU]
        ),
        'search': ['Friuli Aquileia', 'Friuli Aquileia DOC'],
    },
    'it-friuli-grave': {
        'year': None,
        'history': (
            'Friuli Grave is a wide Friuli-Venezia Giulia DOC spanning the stony alluvial plains of Pordenone and Udine provinces (EU PDO-IT-A0954). It covers varietal and blended whites and reds (two-year Riserva), rosato, frizzante and spumante.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0954)')],
            [EU_FGRA]
        ),
        'search': ['Friuli Grave', 'Friuli Grave DOC'],
    },
    'it-friuli-isonzo': {
        'year': None,
        'history': (
            'Friuli Isonzo (also Isonzo del Friuli) is a Friuli-Venezia Giulia DOC along the Isonzo river plain in Gorizia Province (EU PDO-IT-A0959). It spans dry whites and reds, aromatic Moscato, sparkling wines and sweet late-harvest bottlings.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0959)')],
            [EU_FISO]
        ),
        'search': ['Friuli Isonzo', 'Isonzo del Friuli', 'Friuli Isonzo DOC'],
    },
    'it-friuli-latisana': {
        'year': None,
        'history': (
            'Friuli Latisana is a Friuli-Venezia Giulia DOC on the lower Tagliamento plain around Latisana in Udine Province (EU PDO-IT-A0976). It produces dry whites and reds (24-month Riserva), amabile or sweet Verduzzo, sparkling wines and Passito.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0976)')],
            [EU_FLAT]
        ),
        'search': ['Friuli Latisana', 'Friuli Latisana DOC'],
    },
    'it-frusinate': {
        'year': None,
        'history': (
            'Frusinate (also del Frusinate) is a southern Lazio IGT covering Frosinone Province (EU PGI-IT-A0770). Its specification includes dry whites, reds, cerasuolo rosés and a sweet red passito.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0770)')],
            [EU_FRUS]
        ),
        'search': ['Frusinate', 'del Frusinate', 'Frusinate IGT'],
    },
    'it-gabiano': {
        'year': None,
        'history': (
            'Gabiano is a small Monferrato red-wine DOC around Gabiano and Moncestino in Alessandria Province, Piedmont (EU PDO-IT-A1183). Based on Barbera with Freisa and Grignolino, it includes a two-year Riserva.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1183)')],
            [EU_GABI]
        ),
        'search': ['Gabiano', 'Gabiano DOC'],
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
    for rid, x in G70.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in G70.items():
        apply(rid, x)
    search_names()
    print(len(G70), 'regions')
