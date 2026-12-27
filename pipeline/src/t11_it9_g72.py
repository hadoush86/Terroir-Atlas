"""Tier 11, eleventh list (Italy 413), group 72 (27 Dec 2026): Italy IX — ninth 25 of 413 remaining Italian PDOs/PGIs (1,322 curated total — crosses 1,300 curated; Eleventh List 9/17).

Run after t11_it8_g71.py, before build_curated.py. Safe to run again: every value is set, not appended.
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

EU_LESS = EAMB('PDO-IT-A1191', 'Lessona')
EU_LEVE = EAMB('PDO-IT-A0563', 'Leverano')
EU_LLEV = EAMB('PGI-IT-A0363', 'Liguria di Levante')
EU_LIPU = EAMB('PGI-IT-A0665', 'Lipuda')
EU_LISO = EAMB('PDO-IT-A0457', 'Lison')
EU_LPRA = EAMB('PDO-IT-A0459', 'Lison-Pramaggiore')
EU_LIZZ = EAMB('PDO-IT-A0551', 'Lizzano')
EU_LOAZ = EAMB('PDO-IT-A1192', 'Loazzolo')
EU_LOCO = EAMB('PDO-IT-A0552', 'Locorotondo')
EU_LOCR = EAMB('PGI-IT-A0644', 'Locride')
EU_MLIP = EAMB('PDO-IT-A0782', 'Malvasia delle Lipari')
EU_MBOS = EAMB('PDO-IT-A0907', 'Malvasia di Bosa')
EU_MCAS = EAMB('PDO-IT-A1194', "Malvasia di Casorzo d'Asti")
EU_MCDB = EAMB('PDO-IT-A1201', 'Malvasia di Castelnuovo Don Bosco')
EU_MAME = EAMB('PDO-IT-A0783', 'Mamertino')
EU_MAND = EAMB('PDO-IT-A1171', 'Mandrolisai')
EU_MTRE = EAMB('PGI-IT-A0520', 'Marca Trevigiana')
EU_MARC = EAMB('PGI-IT-A0484', 'Marche')
EU_MARM = EAMB('PGI-IT-A0789', 'Marmilla')
EU_MART = EAMB('PDO-IT-A0553', 'Martina')
EU_MATI = EAMB('PDO-IT-A0554', 'Matino')
EU_MELI = EAMB('PDO-IT-A0619', 'Melissa')
EU_MENF = EAMB('PDO-IT-A0786', 'Menfi')
EU_MERL = EAMB('PDO-IT-A0440', 'Merlara')
EU_MITT = EAMB('PGI-IT-A0295', 'Mitterberg')

G72 = {
    'it-lessona': {
        'year': None,
        'history': (
            'Lessona is an Alto Piemonte red-wine DOC on the acidic marine-sand hills of Lessona in Biella Province (EU PDO-IT-A1191). Built on Nebbiolo (Spanna) with Vespolina and Uva Rara, it ages at least 22 months and 46 months for Riserva.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1191)')],
            [EU_LESS]
        ),
        'search': ['Lessona', 'Lessona DOC'],
    },
    'it-leverano': {
        'year': None,
        'history': (
            'Leverano is a Salento DOC in Lecce Province, Puglia (EU PDO-IT-A0563). Its specification covers dry whites, Negroamaro-led reds (with Superiore and Riserva tiers) and golden passito.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0563)')],
            [EU_LEVE]
        ),
        'search': ['Leverano', 'Leverano DOC'],
    },
    'it-liguria-di-levante': {
        'year': None,
        'history': (
            'Liguria di Levante is an eastern Ligurian IGT covering La Spezia Province (EU PGI-IT-A0363). It produces fresh dry whites, ruby reds including Vermentino Nero and honeyed sweet passiti.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0363)')],
            [EU_LLEV]
        ),
        'search': ['Liguria di Levante', 'Liguria di Levante IGT'],
    },
    'it-lipuda': {
        'year': None,
        'history': (
            'Lipuda is a Calabrian IGT in Crotone Province along the Ionian coast (EU PGI-IT-A0665). Its range covers dry savoury whites, delicate rosés, reds and fruity novello.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0665)')],
            [EU_LIPU]
        ),
        'search': ['Lipuda', 'Lipuda IGT'],
    },
    'it-lison': {
        'year': None,
        'history': (
            'Lison is a Veneto–Friuli white-wine DOCG straddling eastern Venice and Pordenone provinces (EU PDO-IT-A0457). Dedicated to Tai (Friulano), it produces dry, velvety straw-yellow whites released from 1 January after harvest.',
            [('EU PDO', 'Italian DOCG registered on EU eAmbrosia (PDO-IT-A0457)')],
            [EU_LISO]
        ),
        'search': ['Lison', 'Lison DOCG'],
    },
    'it-lison-pramaggiore': {
        'year': None,
        'history': (
            'Lison-Pramaggiore is a Veneto–Friuli coastal-plain DOC spanning eastern Venice, Treviso and Pordenone provinces (EU PDO-IT-A0459). It covers dry varietal whites and reds, Verduzzo and Refosco passiti and spumante.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0459)')],
            [EU_LPRA]
        ),
        'search': ['Lison-Pramaggiore', 'Lison-Pramaggiore DOC'],
    },
    'it-lizzano': {
        'year': None,
        'history': (
            'Lizzano is a Taranto-province DOC in Puglia (EU PDO-IT-A0551). Its specification spans Negroamaro and Malvasia Nera reds, fresh rosés, dry pale whites and spumanti.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0551)')],
            [EU_LIZZ]
        ),
        'search': ['Lizzano', 'Lizzano DOC'],
    },
    'it-loazzolo': {
        'year': None,
        'history': (
            'Loazzolo is a tiny Piedmontese sweet-wine DOC in Asti Province (EU PDO-IT-A1192). Made from late-harvest, dried and sometimes botrytised Moscato Bianco grapes, it ages at least two years including six months in small wood.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1192)')],
            [EU_LOAZ]
        ),
        'search': ['Loazzolo', 'Loazzolo DOC'],
    },
    'it-locorotondo': {
        'year': None,
        'history': (
            'Locorotondo is a Valle d’Itria white-wine DOC in Bari and Brindisi provinces, Puglia (EU PDO-IT-A0552). Built on Verdeca and Bianco d’Alessano, it includes Riserva, spumante and sweet passito.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0552)')],
            [EU_LOCO]
        ),
        'search': ['Locorotondo', 'Locorotondo DOC'],
    },
    'it-locride': {
        'year': None,
        'history': (
            'Locride is a Calabrian IGT in Reggio Calabria Province along the Ionian coast (EU PGI-IT-A0644). It covers dry whites, rosés, reds, novello and sweet Montonico passito.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0644)')],
            [EU_LOCR]
        ),
        'search': ['Locride', 'Locride IGT'],
    },
    'it-malvasia-delle-lipari': {
        'year': None,
        'history': (
            'Malvasia delle Lipari is a volcanic-island sweet-wine DOC across the Aeolian Islands in Messina Province, Sicily (EU PDO-IT-A0782). Based on Malvasia di Lipari with Corinto Nero, it is made as aromatic sweet still wine, passito and fortified liquoroso.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0782)')],
            [EU_MLIP]
        ),
        'search': ['Malvasia delle Lipari', 'Malvasia delle Lipari DOC'],
    },
    'it-malvasia-di-bosa': {
        'year': None,
        'history': (
            'Malvasia di Bosa is a western Sardinian white-wine DOC around Bosa in Oristano Province (EU PDO-IT-A0907). Built on Malvasia di Sardegna, it covers amabile/dolce, a two-year Riserva (one year in wood), spumante and golden passito.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0907)')],
            [EU_MBOS]
        ),
        'search': ['Malvasia di Bosa', 'Malvasia di Bosa DOC'],
    },
    'it-malvasia-di-casorzo-d-asti': {
        'year': None,
        'history': (
            'Malvasia di Casorzo d’Asti (also Malvasia di Casorzo or Casorzo) is a Piedmontese sweet red-wine DOC across Asti and Alessandria provinces (EU PDO-IT-A1194). Made from Malvasia di Casorzo, it spans sweet still wine, pink spumante and deep-ruby passito.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1194)')],
            [EU_MCAS]
        ),
        'search': ["Malvasia di Casorzo d'Asti", 'Malvasia di Casorzo', 'Casorzo DOC'],
    },
    'it-malvasia-di-castelnuovo-don-bosco': {
        'year': None,
        'history': (
            'Malvasia di Castelnuovo Don Bosco is a Piedmontese sweet aromatic red-wine DOC in northwestern Asti Province (EU PDO-IT-A1201). Based on Malvasia di Schierano and Malvasia Nera Lunga, it covers low-alcohol sweet red and pink spumante.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1201)')],
            [EU_MCDB]
        ),
        'search': ['Malvasia di Castelnuovo Don Bosco', 'Malvasia di Castelnuovo Don Bosco DOC'],
    },
    'it-mamertino': {
        'year': None,
        'history': (
            'Mamertino (also Mamertino di Milazzo) is a northeastern Sicilian DOC around Milazzo in Messina Province (EU PDO-IT-A0783). It pairs Grillo-Inzolia-Catarratto whites with Nero d’Avola and Nocera reds, including 24-month Riservas.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0783)')],
            [EU_MAME]
        ),
        'search': ['Mamertino', 'Mamertino di Milazzo', 'Mamertino DOC'],
    },
    'it-mandrolisai': {
        'year': None,
        'history': (
            'Mandrolisai is an inland central Sardinian DOC across Nuoro and Oristano provinces (EU PDO-IT-A1171). Blended from Bovale Sardo, Cannonau and Monica, it produces dry reds (two-year Superiore) and cerasuolo rosato.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1171)')],
            [EU_MAND]
        ),
        'search': ['Mandrolisai', 'Mandrolisai DOC'],
    },
    'it-marca-trevigiana': {
        'year': None,
        'history': (
            'Marca Trevigiana is a Veneto IGT covering Treviso Province (EU PGI-IT-A0520). Its specification covers still and frizzante whites, rosés and reds plus red novello across single-variety and two-variety bottlings.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0520)')],
            [EU_MTRE]
        ),
        'search': ['Marca Trevigiana', 'Marca Trevigiana IGT'],
    },
    'it-marche': {
        'year': None,
        'history': (
            'Marche is the region-wide IGT covering the Marche provinces along the Adriatic coast and Apennine foothills (EU PGI-IT-A0484). It spans dry whites, rosés and reds plus frizzante, spumante and sweet passito.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0484)')],
            [EU_MARC]
        ),
        'search': ['Marche', 'Marche IGT'],
    },
    'it-marmilla': {
        'year': None,
        'history': (
            'Marmilla is a south-central Sardinian IGT covering Oristano and Medio Campidano provinces (EU PGI-IT-A0789). It spans dry-to-sweet still and frizzante whites, rosés and reds.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0789)')],
            [EU_MARM]
        ),
        'search': ['Marmilla', 'Marmilla IGT'],
    },
    'it-martina': {
        'year': None,
        'history': (
            'Martina (also Martina Franca) is a Valle d’Itria white-wine DOC across Taranto, Bari and Brindisi provinces, Puglia (EU PDO-IT-A0553). Built on Verdeca and Bianco d’Alessano, it covers dry still whites and spumante.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0553)')],
            [EU_MART]
        ),
        'search': ['Martina', 'Martina Franca', 'Martina DOC', 'Martina Franca DOC'],
    },
    'it-matino': {
        'year': None,
        'history': (
            'Matino is a Salento red and rosé DOC in southern Lecce Province, Puglia (EU PDO-IT-A0554). Based on Negroamaro with Malvasia Nera and Sangiovese, it produces dry reds and deep-pink rosati.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0554)')],
            [EU_MATI]
        ),
        'search': ['Matino', 'Matino DOC'],
    },
    'it-melissa': {
        'year': None,
        'history': (
            'Melissa is an Ionian-coast Calabrian DOC around Melissa in Crotone Province (EU PDO-IT-A0619). It pairs dry Greco Bianco whites with Gaglioppo reds and a two-year Rosso Superiore.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0619)')],
            [EU_MELI]
        ),
        'search': ['Melissa', 'Melissa DOC'],
    },
    'it-menfi': {
        'year': None,
        'history': (
            'Menfi is a southwestern Sicilian DOC across Agrigento and Trapani provinces (EU PDO-IT-A0786). Its broad specification spans dry whites, rosés, Nero d’Avola and international reds (with Riserva), sparkling wines, late-harvest and passito.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0786)')],
            [EU_MENF]
        ),
        'search': ['Menfi', 'Menfi DOC'],
    },
    'it-merlara': {
        'year': None,
        'history': (
            'Merlara is a southern Veneto DOC across Padua and Verona provinces (EU PDO-IT-A0440). It covers dry and frizzante whites, Cabernet, Merlot and Raboso reds, plus a sweet aromatic Marzemino.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0440)')],
            [EU_MERL]
        ),
        'search': ['Merlara', 'Merlara DOC'],
    },
    'it-mitterberg': {
        'year': None,
        'history': (
            'Mitterberg is the Alto Adige regional IGT covering the Autonomous Province of Bolzano (EU PGI-IT-A0295). Its specification spans dry whites, rosés and reds plus frizzante and sweet passito wines.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0295)')],
            [EU_MITT]
        ),
        'search': ['Mitterberg', 'Mitterberg IGT'],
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
    for rid, x in G72.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in G72.items():
        apply(rid, x)
    search_names()
    print(len(G72), 'regions')
