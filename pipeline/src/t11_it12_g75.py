"""Tier 11, eleventh list (Italy 413), group 75 (27 Dec 2026): Italy XII — twelfth 25 of 413 remaining Italian PDOs/PGIs (1,397 curated total — Eleventh List 12/17).

Run after t11_it11_g74.py, before build_curated.py. Safe to run again: every value is set, not appended.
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

EU_POMI = EAMB('PDO-IT-A1453', 'Pomino')
EU_POMP = EAMB('PGI-IT-A0262', 'Pompeiano')
EU_PORN = EAMB('PDO-IT-A0356', 'Pornassio')
EU_PORT = EAMB('PDO-IT-A0355', 'Portofino')
EU_PMDN = EAMB('PDO-IT-A0535', 'Primitivo di Manduria Dolce Naturale')
EU_PMAN = EAMB('PGI-IT-A1078', 'Provincia di Mantova')
EU_PNUO = EAMB('PGI-IT-A0808', 'Provincia di Nuoro')
EU_PPAV = EAMB('PGI-IT-A1015', 'Provincia di Pavia')
EU_QUIS = EAMB('PGI-IT-A1081', 'Quistello')
EU_RAMA = EAMB('PDO-IT-A0939', 'Ramandolo')
EU_RAVE = EAMB('PGI-IT-A0523', 'Ravenna')
EU_RVAL = EAMB('PDO-IT-A0441', 'Recioto della Valpolicella')
EU_RGAM = EAMB('PDO-IT-A0470', 'Recioto di Gambellara')
EU_RSOA = EAMB('PDO-IT-A0465', 'Recioto di Soave')
EU_REGG = EAMB('PDO-IT-A0351', 'Reggiano')
EU_RENO = EAMB('PDO-IT-A0506', 'Reno')
EU_RIES = EAMB('PDO-IT-A0793', 'Riesi')
EU_RIMI = EAMB('PDO-IT-A0297', 'Rimini')
EU_RBRE = EAMB('PDO-IT-A0471', 'Riviera del Brenta')
EU_RGCL = EAMB('PDO-IT-A1137', 'Riviera del Garda Classico')
EU_ROCC = EAMB('PGI-IT-A0263', 'Roccamonfina')
EU_ROMA = EAMB('PGI-IT-A0812', 'Romangia')
EU_RBRC = EAMB('PGI-IT-A1265', 'Ronchi di Brescia')
EU_RVAR = EAMB('PGI-IT-A1037', 'Ronchi Varesini')
EU_ROSA = EAMB('PDO-IT-A0367', 'Rosazzo')

G75 = {
    'it-pomino': {
        'year': None,
        'history': (
            'Pomino is a high-elevation Tuscan DOC east of Florence in the Rufina hills (EU PDO-IT-A1453). It spans Pinot Bianco–Chardonnay whites, Sangiovese–Pinot Nero–Merlot reds (two-year Riserva), bottle-fermented spumante, late-harvest and Vin Santo.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1453)')],
            [EU_POMI]
        ),
        'search': ['Pomino', 'Pomino DOC'],
    },
    'it-pompeiano': {
        'year': None,
        'history': (
            'Pompeiano is a coastal Campania IGT in Naples Province around the Vesuvian plain (EU PGI-IT-A0262). It covers dry whites, reds, floral rosés, single-variety bottlings and sweet white and red passiti.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0262)')],
            [EU_POMP]
        ),
        'search': ['Pompeiano', 'Pompeiano IGT'],
    },
    'it-pornassio': {
        'year': None,
        'history': (
            'Pornassio (also Ormeasco di Pornassio) is a mountain Ligurian DOC in Imperia Province (EU PDO-IT-A0356). Built on at least 95% Ormeasco (Dolcetto), it spans dry reds, Sciac-trà rosé, 12-month Superiore, Passito and fortified Passito Liquoroso.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0356)')],
            [EU_PORN]
        ),
        'search': ['Pornassio', 'Pornassio DOC', 'Ormeasco di Pornassio'],
    },
    'it-portofino': {
        'year': None,
        'history': (
            'Portofino is an eastern Ligurian coastal DOC in Genoa Province around the Tigullio gulf (EU PDO-IT-A0355). It covers Vermentino and Bianchetta Genovese whites, Ciliegiolo–Dolcetto reds and rosés, frizzante, spumante and sweet Moscato passito.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0355)')],
            [EU_PORT]
        ),
        'search': ['Portofino', 'Portofino DOC'],
    },
    'it-primitivo-di-manduria-dolce-naturale': {
        'year': None,
        'history': (
            'Primitivo di Manduria Dolce Naturale is a southern Puglian sweet red DOCG across Taranto and Brindisi provinces (EU PDO-IT-A0535). Made from 100% Primitivo, it yields deep garnet-tinted naturally sweet, velvety reds.',
            [('EU PDO', 'Italian DOCG registered on EU eAmbrosia (PDO-IT-A0535)')],
            [EU_PMDN]
        ),
        'search': ['Primitivo di Manduria Dolce Naturale', 'Primitivo di Manduria Dolce Naturale DOCG'],
    },
    'it-provincia-di-mantova': {
        'year': None,
        'history': (
            'Provincia di Mantova is a southeastern Lombardy IGT covering Mantua Province (EU PGI-IT-A1078). It spans still and frizzante whites, rosés and reds, novello, white and red passiti and a wide set of varietal bottlings.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A1078)')],
            [EU_PMAN]
        ),
        'search': ['Provincia di Mantova', 'Provincia di Mantova IGT', 'Mantova IGT'],
    },
    'it-provincia-di-nuoro': {
        'year': None,
        'history': (
            'Provincia di Nuoro is a central-eastern Sardinian IGT covering Nuoro Province (EU PGI-IT-A0808). It spans dry-to-sweet still and frizzante whites, reds, rosés, red novello and single-variety wines.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0808)')],
            [EU_PNUO]
        ),
        'search': ['Provincia di Nuoro', 'Provincia di Nuoro IGT', 'Nuoro IGT'],
    },
    'it-provincia-di-pavia': {
        'year': None,
        'history': (
            'Provincia di Pavia is a southwestern Lombardy IGT spanning Pavia Province (EU PGI-IT-A1015). It covers dry-to-sweet still and frizzante whites, reds and rosés, novello, velvety passiti and varietal bottlings.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A1015)')],
            [EU_PPAV]
        ),
        'search': ['Provincia di Pavia', 'Provincia di Pavia IGT', 'Pavia IGT'],
    },
    'it-quistello': {
        'year': None,
        'history': (
            'Quistello is a southeastern Lombardy IGT in the lower Po plain of Mantua Province (EU PGI-IT-A1081). It covers whites, rosés, savoury ruby reds, novello and single-variety bottlings.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A1081)')],
            [EU_QUIS]
        ),
        'search': ['Quistello', 'Quistello IGT'],
    },
    'it-ramandolo': {
        'year': None,
        'history': (
            'Ramandolo is a northern Friuli-Venezia Giulia sweet white DOCG in the hills of Nimis and Tarcento, Udine Province (EU PDO-IT-A0939). Made from 100% Verduzzo Friulano (Verduzzo Giallo), it produces golden, velvety, lightly tannic dessert wines and a Riserva.',
            [('EU PDO', 'Italian DOCG registered on EU eAmbrosia (PDO-IT-A0939)')],
            [EU_RAMA]
        ),
        'search': ['Ramandolo', 'Ramandolo DOCG'],
    },
    'it-ravenna': {
        'year': None,
        'history': (
            'Ravenna is a Romagna IGT covering Ravenna Province in eastern Emilia-Romagna (EU PGI-IT-A0523). It spans still, vivace, frizzante, spumante and passito whites, reds and rosés plus numerous regional and international varietals.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0523)')],
            [EU_RAVE]
        ),
        'search': ['Ravenna', 'Ravenna IGT'],
    },
    'it-recioto-della-valpolicella': {
        'year': None,
        'history': (
            'Recioto della Valpolicella is a Verona-province Veneto sweet red DOCG made from dried Valpolicella grapes (EU PDO-IT-A0441). Built on Corvina, Corvinone and Rondinella, it produces deep velvety sweet reds and a sweet spumante.',
            [('EU PDO', 'Italian DOCG registered on EU eAmbrosia (PDO-IT-A0441)')],
            [EU_RVAL]
        ),
        'search': ['Recioto della Valpolicella', 'Recioto della Valpolicella DOCG'],
    },
    'it-recioto-di-gambellara': {
        'year': None,
        'history': (
            'Recioto di Gambellara is a Vicenza-province Veneto sweet white DOCG made from dried Garganega grapes (EU PDO-IT-A0470). Produced from 100% Garganega, it spans medium-sweet to sweet Classico and a fruity spumante.',
            [('EU PDO', 'Italian DOCG registered on EU eAmbrosia (PDO-IT-A0470)')],
            [EU_RGAM]
        ),
        'search': ['Recioto di Gambellara', 'Recioto di Gambellara DOCG'],
    },
    'it-recioto-di-soave': {
        'year': None,
        'history': (
            'Recioto di Soave is a Verona-province Veneto sweet white DOCG made from dried Garganega and Trebbiano di Soave grapes (EU PDO-IT-A0465). It produces golden, velvety sweet still wines and a full-bodied spumante.',
            [('EU PDO', 'Italian DOCG registered on EU eAmbrosia (PDO-IT-A0465)')],
            [EU_RSOA]
        ),
        'search': ['Recioto di Soave', 'Recioto di Soave DOCG'],
    },
    'it-reggiano': {
        'year': None,
        'history': (
            'Reggiano is a Reggio Emilia DOC in central Emilia-Romagna centered on Lambrusco, Ancellotta and Fogarina (EU PDO-IT-A0351). It spans dry-to-sweet still, frizzante and spumante reds and rosés, a white spumante from red grapes, and Fogarina passito.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0351)')],
            [EU_REGG]
        ),
        'search': ['Reggiano', 'Reggiano DOC', 'Lambrusco Reggiano'],
    },
    'it-reno': {
        'year': None,
        'history': (
            'Reno is an Emilia-Romagna white-wine DOC along the Reno plain between Bologna and Modena (EU PDO-IT-A0506). Built on Montù (Montuni) and Albana–Trebbiano Romagnolo blends, it covers dry-to-sweet still, frizzante and spumante whites.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0506)')],
            [EU_RENO]
        ),
        'search': ['Reno', 'Reno DOC', 'Reno Montuni'],
    },
    'it-riesi': {
        'year': None,
        'history': (
            'Riesi is a south-central Sicilian DOC in Caltanissetta Province (EU PDO-IT-A0793). It pairs Nero d’Avola and Cabernet Sauvignon reds (two-to-three-year wood-aged Superiore and Riserva) with rosato, Insolia–Chardonnay whites, spumante and sweet late harvest.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0793)')],
            [EU_RIES]
        ),
        'search': ['Riesi', 'Riesi DOC'],
    },
    'it-rimini': {
        'year': None,
        'history': (
            'Rimini is an Adriatic Romagna DOC across Rimini Province in southeastern Emilia-Romagna (EU PDO-IT-A0297). It spans Sangiovese and Cabernet Sauvignon reds (two-year Riservas), dry Trebbiano, Biancame and Grechetto Gentile (Rebola) whites, and sweet Rebola passito.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0297)')],
            [EU_RIMI]
        ),
        'search': ['Rimini', 'Rimini DOC', 'Rimini Rebola'],
    },
    'it-riviera-del-brenta': {
        'year': None,
        'history': (
            'Riviera del Brenta is a Veneto DOC along the Brenta canal between Padua and Venice (EU PDO-IT-A0471). It covers Tocai Friulano, Chardonnay and Pinot whites, Merlot, Cabernet, Raboso and Refosco reds (two-year Riservas), rosé, frizzante, spumante and novello.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0471)')],
            [EU_RBRE]
        ),
        'search': ['Riviera del Brenta', 'Riviera del Brenta DOC'],
    },
    'it-riviera-del-garda-classico': {
        'year': None,
        'history': (
            'Riviera del Garda Classico is a western Lake Garda DOC in Brescia Province, Lombardy (EU PDO-IT-A1137). Built on Groppello for savoury reds, Chiaretto rosés and sparkling rosés, it also produces fresh Riesling-led whites.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1137)')],
            [EU_RGCL]
        ),
        'search': ['Riviera del Garda Classico', 'Riviera del Garda Classico DOC'],
    },
    'it-roccamonfina': {
        'year': None,
        'history': (
            'Roccamonfina is a northern Campania IGT on the volcanic slopes of Caserta Province (EU PGI-IT-A0263). It covers dry floral whites, tannic reds, rosés, single-variety wines and white and red passiti.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0263)')],
            [EU_ROCC]
        ),
        'search': ['Roccamonfina', 'Roccamonfina IGT'],
    },
    'it-romangia': {
        'year': None,
        'history': (
            'Romangia is a northern Sardinian IGT along the Gulf of Asinara around Sorso and Sennori in Sassari Province (EU PGI-IT-A0812). It covers dry-to-sweet still and frizzante whites, reds and rosés, novello, overripe-grape and passito wines.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0812)')],
            [EU_ROMA]
        ),
        'search': ['Romangia', 'Romangia IGT'],
    },
    'it-ronchi-di-brescia': {
        'year': None,
        'history': (
            'Ronchi di Brescia is a Lombardy IGT on the terraced hills around Brescia (EU PGI-IT-A1265). It spans savoury whites, Marzemino and Bordeaux-variety reds, novello and a sweet Invernenga-based passito.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A1265)')],
            [EU_RBRC]
        ),
        'search': ['Ronchi di Brescia', 'Ronchi di Brescia IGT'],
    },
    'it-ronchi-varesini': {
        'year': None,
        'history': (
            'Ronchi Varesini is a northwestern Lombardy IGT across the Prealpine hills of Varese Province (EU PGI-IT-A1037). It covers dry savoury whites (still and frizzante), Barbera–Merlot–Nebbiolo–Croatina reds and bright rosés.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A1037)')],
            [EU_RVAR]
        ),
        'search': ['Ronchi Varesini', 'Ronchi Varesini IGT'],
    },
    'it-rosazzo': {
        'year': None,
        'history': (
            'Rosazzo is an eastern Friuli-Venezia Giulia white-wine DOCG on the abbey hills of Rosazzo in Udine Province (EU PDO-IT-A0367). It produces a dry, harmonious white blend led by at least 50% Friulano with Sauvignon, Pinot Bianco/Chardonnay and Ribolla Gialla.',
            [('EU PDO', 'Italian DOCG registered on EU eAmbrosia (PDO-IT-A0367)')],
            [EU_ROSA]
        ),
        'search': ['Rosazzo', 'Rosazzo DOCG'],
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
    for rid, x in G75.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in G75.items():
        apply(rid, x)
    search_names()
    print(len(G75), 'regions')
