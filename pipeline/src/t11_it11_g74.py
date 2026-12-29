"""Tier 11, eleventh list (Italy 413), group 74 (27 Dec 2026): Italy XI — eleventh 25 of 413 remaining Italian PDOs/PGIs (1,372 curated total — Eleventh List 11/17).

Run after t11_it10_g73.py, before build_curated.py. Safe to run again: every value is set, not appended.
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

EU_NURA = EAMB('PDO-IT-A1164', 'Nuragus di Cagliari')
EU_NURR = EAMB('PGI-IT-A0791', 'Nurra')
EU_OGLI = EAMB('PGI-IT-A0794', 'Ogliastra')
EU_OPMC = EAMB('PDO-IT-A0958', 'Oltrepò Pavese metodo classico')
EU_OPPG = EAMB('PDO-IT-A1010', 'Oltrepò Pavese Pinot grigio')
EU_ORCI = EAMB('PDO-IT-A1442', 'Orcia')
EU_ORTA = EAMB('PDO-IT-A0558', 'Orta Nova')
EU_ORTO = EAMB('PDO-IT-A1184', 'Ortona')
EU_ORTU = EAMB('PDO-IT-A0350', 'Ortrugo dei Colli Piacentini')
EU_OSCO = EAMB('PGI-IT-A0693', 'Osco')
EU_OSTU = EAMB('PDO-IT-A0561', 'Ostuni')
EU_PAES = EAMB('PGI-IT-A0261', 'Paestum')
EU_PALI = EAMB('PGI-IT-A0645', 'Palizzi')
EU_PANT = EAMB('PDO-IT-A0792', 'Pantelleria')
EU_PARR = EAMB('PDO-IT-A1451', 'Parrina')
EU_PART = EAMB('PGI-IT-A0796', 'Parteolla')
EU_PELL = EAMB('PGI-IT-A0648', 'Pellaro')
EU_PSOR = EAMB('PDO-IT-A0280', 'Penisola Sorrentina')
EU_PISE = EAMB('PDO-IT-A0684', 'Pentro di Isernia')
EU_PERG = EAMB('PDO-IT-A0429', 'Pergola')
EU_PMAL = EAMB('PDO-IT-A0463', 'Piave Malanotte')
EU_PIAV = EAMB('PDO-IT-A0464', 'Piave')
EU_PINE = EAMB('PDO-IT-A1232', 'Pinerolese')
EU_PNOP = EAMB('PDO-IT-A1001', "Pinot nero dell'Oltrepò Pavese")
EU_PLAN = EAMB('PGI-IT-A0799', 'Planargia')

G74 = {
    'it-nuragus-di-cagliari': {
        'year': None,
        'history': (
            'Nuragus di Cagliari is a southern Sardinian white-wine DOC built on at least 85% Nuragus across the Cagliari plains and hills (EU PDO-IT-A1164). It produces pale straw-yellow dry-to-medium-sweet still whites and a delicate frizzante.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1164)')],
            [EU_NURA]
        ),
        'search': ['Nuragus di Cagliari', 'Nuragus di Cagliari DOC'],
    },
    'it-nurra': {
        'year': None,
        'history': (
            'Nurra is a northwestern Sardinian IGT covering the Nurra plain between Sassari, Alghero and Stintino (EU PGI-IT-A0791). It spans dry-to-sweet still and frizzante whites, reds, rosés, red novello and single-variety bottlings.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0791)')],
            [EU_NURR]
        ),
        'search': ['Nurra', 'Nurra IGT'],
    },
    'it-ogliastra': {
        'year': None,
        'history': (
            'Ogliastra is an eastern Sardinian IGT spanning the coastal hills and mountains of Ogliastra (EU PGI-IT-A0794). It covers dry-to-sweet still and frizzante whites, reds, rosés, red novello and single-variety wines.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0794)')],
            [EU_OGLI]
        ),
        'search': ['Ogliastra', 'Ogliastra IGT'],
    },
    'it-oltrepo-pavese-metodo-classico': {
        'year': None,
        'history': (
            'Oltrepò Pavese metodo classico is a southern Lombardy bottle-fermented sparkling DOCG in Pavia Province (EU PDO-IT-A0958). Built on at least 70% Pinot Nero (85% for Pinot Nero bottlings), it ages at least 15 months on the lees and 24 months for millesimato.',
            [('EU PDO', 'Italian DOCG registered on EU eAmbrosia (PDO-IT-A0958)')],
            [EU_OPMC]
        ),
        'search': ['Oltrepò Pavese metodo classico', 'Oltrepo Pavese metodo classico', 'Oltrepò Pavese metodo classico DOCG'],
    },
    'it-oltrepo-pavese-pinot-grigio': {
        'year': None,
        'history': (
            'Oltrepò Pavese Pinot grigio is a southern Lombardy white-wine DOC in Pavia Province (EU PDO-IT-A1010). Made from at least 85% Pinot Grigio, it produces straw-yellow to slightly coppery still and frizzante whites.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1010)')],
            [EU_OPPG]
        ),
        'search': ['Oltrepò Pavese Pinot grigio', 'Oltrepo Pavese Pinot grigio', 'Oltrepò Pavese Pinot grigio DOC'],
    },
    'it-orcia': {
        'year': None,
        'history': (
            'Orcia is a southern Tuscan DOC in the Val d’Orcia hills of Siena Province between Montalcino and Montepulciano (EU PDO-IT-A1442). It pairs Sangiovese reds (24-to-30-month wood-aged Riservas) with dry whites, rosés and Vinsanto.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1442)')],
            [EU_ORCI]
        ),
        'search': ['Orcia', 'Orcia DOC', "Val d'Orcia DOC"],
    },
    'it-orta-nova': {
        'year': None,
        'history': (
            'Orta Nova is a northern Puglian DOC on the Tavoliere plain in Foggia Province (EU PDO-IT-A0558). Built on Sangiovese with Uva di Troia and Montepulciano, it produces dry tannic reds and fresh rosés.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0558)')],
            [EU_ORTA]
        ),
        'search': ['Orta Nova', 'Orta Nova DOC'],
    },
    'it-ortona': {
        'year': None,
        'history': (
            'Ortona is a coastal Abruzzo DOC around Ortona in Chieti Province (EU PDO-IT-A1184). It pairs dry ruby reds made from at least 95% Montepulciano with dry Trebbiano-based whites.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1184)')],
            [EU_ORTO]
        ),
        'search': ['Ortona', 'Ortona DOC'],
    },
    'it-ortrugo-dei-colli-piacentini': {
        'year': None,
        'history': (
            'Ortrugo dei Colli Piacentini (also Ortrugo – Colli Piacentini) is a western Emilia-Romagna white-wine DOC in Piacenza Province (EU PDO-IT-A0350). Built on at least 90% Ortrugo, it spans still, frizzante and brut spumante whites.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0350)')],
            [EU_ORTU]
        ),
        'search': ['Ortrugo dei Colli Piacentini', 'Ortrugo Colli Piacentini', 'Ortrugo dei Colli Piacentini DOC'],
    },
    'it-osco': {
        'year': None,
        'history': (
            'Osco (also Terre degli Osci) is a Molise IGT covering Campobasso Province (EU PGI-IT-A0693). It spans dry whites, soft reds, floral rosés, frizzante styles, red novello and a sweet bianco passito.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0693)')],
            [EU_OSCO]
        ),
        'search': ['Osco', 'Osco IGT', 'Terre degli Osci', 'Terre degli Osci IGT'],
    },
    'it-ostuni': {
        'year': None,
        'history': (
            'Ostuni is a Brindisi-province Puglian DOC around Ostuni on the Adriatic side of the Murge hills (EU PDO-IT-A0561). It pairs a dry Impigno–Francavilla white with pale-ruby dry Ottavianello red.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0561)')],
            [EU_OSTU]
        ),
        'search': ['Ostuni', 'Ostuni DOC'],
    },
    'it-paestum': {
        'year': None,
        'history': (
            'Paestum is a southern Campania IGT spanning Salerno Province around the Cilento coast (EU PGI-IT-A0261). It covers dry whites, reds, rosés, frizzante, novello, single-variety wines and sweet white and red passiti.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0261)')],
            [EU_PAES]
        ),
        'search': ['Paestum', 'Paestum IGT'],
    },
    'it-palizzi': {
        'year': None,
        'history': (
            'Palizzi is a southern Calabrian IGT around Palizzi at the Ionian tip of Reggio Calabria Province (EU PGI-IT-A0645). Its specification covers deep intense reds, fruity novello and fresh rosés.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0645)')],
            [EU_PALI]
        ),
        'search': ['Palizzi', 'Palizzi IGT'],
    },
    'it-pantelleria': {
        'year': None,
        'history': (
            'Pantelleria is a volcanic-island Sicilian DOC on Pantelleria in the Strait of Sicily (EU PDO-IT-A0792). Dedicated to Zibibbo (Muscat of Alexandria), it spans Moscato, sun-dried Passito, fortified liquoroso and dorato, sweet spumante and Bianco.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0792)')],
            [EU_PANT]
        ),
        'search': ['Pantelleria', 'Pantelleria DOC', 'Passito di Pantelleria', 'Moscato di Pantelleria'],
    },
    'it-parrina': {
        'year': None,
        'history': (
            'Parrina is a southern Tuscan coastal DOC in Grosseto Province near Orbetello (EU PDO-IT-A1451). It pairs Sangiovese reds (two-year wood-aged Riserva) and rosato with Ansonica–Vermentino–Trebbiano whites, varietals and amber Vin Santo.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1451)')],
            [EU_PARR]
        ),
        'search': ['Parrina', 'Parrina DOC'],
    },
    'it-parteolla': {
        'year': None,
        'history': (
            'Parteolla is a southern Sardinian IGT in the hills north of Cagliari (EU PGI-IT-A0796). It covers dry-to-sweet still and frizzante whites, reds, rosés, red novello and single-variety wines.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0796)')],
            [EU_PART]
        ),
        'search': ['Parteolla', 'Parteolla IGT'],
    },
    'it-pellaro': {
        'year': None,
        'history': (
            'Pellaro is a southern Calabrian IGT on the Strait of Messina coast south of Reggio Calabria (EU PGI-IT-A0648). It covers full ruby reds, fruity novello and fresh rosés.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0648)')],
            [EU_PELL]
        ),
        'search': ['Pellaro', 'Pellaro IGT'],
    },
    'it-penisola-sorrentina': {
        'year': None,
        'history': (
            'Penisola Sorrentina is a coastal Campania DOC on the Sorrento peninsula in Naples Province (EU PDO-IT-A0280). Built on Falanghina whites and Piedirosso reds, it includes Sorrento subzone bottlings and Gragnano and Lettere frizzante reds.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0280)')],
            [EU_PSOR]
        ),
        'search': ['Penisola Sorrentina', 'Penisola Sorrentina DOC', 'Gragnano DOC', 'Lettere DOC'],
    },
    'it-pentro-di-isernia': {
        'year': None,
        'history': (
            'Pentro di Isernia is an inland Molise DOC in Isernia Province (EU PDO-IT-A0684). It pairs Falanghina-based dry whites with Montepulciano–Tintilia rosato and oak-aged reds (four-year Riserva with two years in oak).',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0684)')],
            [EU_PISE]
        ),
        'search': ['Pentro di Isernia', 'Pentro di Isernia DOC', 'Pentro DOC'],
    },
    'it-pergola': {
        'year': None,
        'history': (
            'Pergola is a northern Marche DOC around Pergola in Pesaro e Urbino Province (EU PDO-IT-A0429). Built on aromatic Aleatico, it spans dry-to-sweet reds (two-year Riserva), floral rosés, frizzante, spumante and velvety passito.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0429)')],
            [EU_PERG]
        ),
        'search': ['Pergola', 'Pergola DOC', 'Pergola Aleatico'],
    },
    'it-piave-malanotte': {
        'year': None,
        'history': (
            'Piave Malanotte (also Malanotte del Piave) is an eastern Veneto red-wine DOCG across Treviso and Venice provinces (EU PDO-IT-A0463). Made from Raboso Piave with 15%–30% dried grapes, it ages at least 36 months including 12 months in wood.',
            [('EU PDO', 'Italian DOCG registered on EU eAmbrosia (PDO-IT-A0463)')],
            [EU_PMAL]
        ),
        'search': ['Piave Malanotte', 'Malanotte del Piave', 'Piave Malanotte DOCG'],
    },
    'it-piave': {
        'year': None,
        'history': (
            'Piave is an eastern Veneto DOC along the Piave river in Treviso and Venice provinces (EU PDO-IT-A0464). It spans varietal reds (Merlot, Cabernet, Carmenère, Raboso), whites (Tai, Verduzzo, Chardonnay, Manzoni Bianco) and sweet passiti.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0464)')],
            [EU_PIAV]
        ),
        'search': ['Piave', 'Piave DOC', 'Vini del Piave'],
    },
    'it-pinerolese': {
        'year': None,
        'history': (
            'Pinerolese is an Alpine-foothill Piedmont DOC around Pinerolo in Turin and Cuneo provinces (EU PDO-IT-A1232). It covers Barbera, Bonarda, Freisa, Dolcetto, wood-aged Nebbiolo, Doux d’Henry rosé, Ramìe mountain reds and aromatic Malvasia.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1232)')],
            [EU_PINE]
        ),
        'search': ['Pinerolese', 'Pinerolese DOC'],
    },
    'it-pinot-nero-dell-oltrepo-pavese': {
        'year': None,
        'history': (
            "Pinot nero dell'Oltrepò Pavese is a southern Lombardy red-wine DOC in Pavia Province (EU PDO-IT-A1001). Made from at least 95% Pinot Nero, it produces dry vintage-dated reds and a two-year Riserva with six months in wood.",
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1001)')],
            [EU_PNOP]
        ),
        'search': ["Pinot nero dell'Oltrepò Pavese", "Pinot nero dell'Oltrepo Pavese", "Pinot nero dell'Oltrepò Pavese DOC"],
    },
    'it-planargia': {
        'year': None,
        'history': (
            'Planargia is a western Sardinian IGT around Bosa and the Planargia plateau in Oristano Province (EU PGI-IT-A0799). It covers dry-to-sweet still and frizzante whites, reds, rosés, red novello and single-variety wines.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0799)')],
            [EU_PLAN]
        ),
        'search': ['Planargia', 'Planargia IGT'],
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
    for rid, x in G74.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in G74.items():
        apply(rid, x)
    search_names()
    print(len(G74), 'regions')
