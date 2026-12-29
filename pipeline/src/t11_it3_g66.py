"""Tier 11, eleventh list (Italy 413), group 66 (27 Dec 2026): Italy III — third 25 of 413 remaining Italian PDOs/PGIs (1,172 curated total — Eleventh List 3/17).

Run after t11_it2_g65.py, before build_curated.py. Safe to run again: every value is set, not appended.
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

EU_BRAC = EAMB('PDO-IT-A1382', "Brachetto d'Acqui")
EU_BREG = EAMB('PDO-IT-A0439', 'Breganze')
EU_BRIN = EAMB('PDO-IT-A0543', 'Brindisi')
EU_BUTT = EAMB('PDO-IT-A0978', "Buttafuoco dell'Oltrepò Pavese")
EU_CACC = EAMB('PDO-IT-A0544', "Cacc'e mmitte di Lucera")
EU_CALA = EAMB('PGI-IT-A0637', 'Calabria')
EU_CALO = EAMB('PDO-IT-A1118', 'Calosso')
EU_CAMA = EAMB('PGI-IT-A0805', 'Camarro')
EU_CAMP = EAMB('PGI-IT-A0253', 'Campania')
EU_CTER = EAMB('PDO-IT-A1167', 'Campidano di Terralba')
EU_CANA = EAMB('PDO-IT-A1083', 'Canavese')
EU_CAND = EAMB('PDO-IT-A1377', 'Candia dei Colli Apuani')
EU_CANE = EAMB('PDO-IT-02810', 'Canelli')
EU_CANN = EAMB('PGI-IT-A0854', 'Cannara')
EU_CFRA = EAMB('PDO-IT-A0678', 'Cannellino di Frascati')
EU_CAPA = EAMB('PDO-IT-A1379', 'Capalbio')
EU_CAPR = EAMB('PDO-IT-A0240', 'Capri')
EU_CCOL = EAMB('PDO-IT-A1124', 'Capriano del Colle')
EU_CASA = EAMB('PDO-IT-02972', 'Casauria')
EU_CAST = EAMB('PDO-IT-A0974', 'Casteggio')
EU_CMBN = EAMB('PDO-IT-A0537', 'Castel del Monte Bombino Nero')
EU_CMNT = EAMB('PDO-IT-A0538', 'Castel del Monte Nero di Troia Riserva')
EU_CMRR = EAMB('PDO-IT-A0539', 'Castel del Monte Rosso Riserva')
EU_CSLO = EAMB('PDO-IT-A0242', 'Castel San Lorenzo')
EU_CFEM = EAMB('PGI-IT-A0508', 'Castelfranco Emilia')

G66 = {
    'it-brachetto-d-acqui': {
        'year': None,
        'history': (
            "Brachetto d'Acqui (also Acqui) is a Piedmontese DOCG centred on Acqui Terme across Alessandria and Asti provinces (EU PDO-IT-A1382). Made from aromatic Brachetto, it spans dry to sweet still reds, extra brut to sweet spumante, and sweet musky passito.",
            [('EU PDO', 'Italian DOCG registered on EU eAmbrosia (PDO-IT-A1382)')],
            [EU_BRAC]
        ),
        'search': ["Brachetto d'Acqui", "Brachetto d'Acqui DOCG", 'Acqui DOCG'],
    },
    'it-breganze': {
        'year': None,
        'history': (
            'Breganze is a Veneto DOC in the Alpine foothills of Vicenza Province (EU PDO-IT-A0439). It covers round dry whites, Bordeaux-variety, Pinot Nero and Marzemino reds, and dried-grape Vespaiola Torcolato.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0439)')],
            [EU_BREG]
        ),
        'search': ['Breganze', 'Breganze DOC', 'Breganze Torcolato'],
    },
    'it-brindisi': {
        'year': None,
        'history': (
            'Brindisi is an Apulian DOC around the Adriatic port city of Brindisi in southern Italy (EU PDO-IT-A0543). Anchored by Negroamaro and Susumaniello reds (including Riserva), it also covers rosato, rosato spumante and fresh whites.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0543)')],
            [EU_BRIN]
        ),
        'search': ['Brindisi', 'Brindisi DOC'],
    },
    'it-buttafuoco-dell-oltrepo-pavese': {
        'year': None,
        'history': (
            "Buttafuoco dell'Oltrepò Pavese (Buttafuoco) is a Lombard red-wine DOC in the eastern Oltrepò Pavese hills of Pavia Province (EU PDO-IT-A0978). Blended from Barbera and Croatina with minor Uva Rara and Ughetta, it yields dry full-bodied still and frizzante reds.",
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0978)')],
            [EU_BUTT]
        ),
        'search': ["Buttafuoco dell'Oltrepò Pavese", "Buttafuoco dell'Oltrepo Pavese", 'Buttafuoco DOC'],
    },
    'it-cacc-e-mmitte-di-lucera': {
        'year': None,
        'history': (
            "Cacc'e mmitte di Lucera is a northern Apulian red-wine DOC around Lucera in Foggia Province (EU PDO-IT-A0544). It blends Uva di Troia with Montepulciano, Sangiovese and minor white grapes into a dry, full, harmonious ruby red.",
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0544)')],
            [EU_CACC]
        ),
        'search': ["Cacc'e mmitte di Lucera", 'Cacce mmitte di Lucera DOC', 'Lucera DOC'],
    },
    'it-calabria': {
        'year': None,
        'history': (
            'Calabria is the region-wide IGT of Calabria in southern Italy (EU PGI-IT-A0637). It encompasses pale dry whites, vinous reds, pink rosés, novello, sweet passiti and extra brut to dry spumanti.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0637)')],
            [EU_CALA]
        ),
        'search': ['Calabria', 'Calabria IGT'],
    },
    'it-calosso': {
        'year': None,
        'history': (
            'Calosso is a small Piedmontese red-wine DOC centred on Calosso in Asti Province (EU PDO-IT-A1118). Dedicated to the local Gamba Rossa variety, it yields aged dry reds (20 months; 30 for Riserva/Vigna) and dried-grape Passarà.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1118)')],
            [EU_CALO]
        ),
        'search': ['Calosso', 'Calosso DOC'],
    },
    'it-camarro': {
        'year': None,
        'history': (
            'Camarro is a western Sicilian IGT in Trapani Province (EU PGI-IT-A0805). It covers dry to sweet straw-yellow whites, ruby reds and cerasuolo rosés from authorised Sicilian varieties such as Ansonica and Sangiovese.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0805)')],
            [EU_CAMA]
        ),
        'search': ['Camarro', 'Camarro IGT'],
    },
    'it-campania': {
        'year': None,
        'history': (
            'Campania is the region-wide IGT of Campania in southern Italy (EU PGI-IT-A0253). It spans dry and sweet wines from regional grapes including Aglianico, Piedirosso, Primitivo, Greco, Falanghina, Fiano and Moscato.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0253)')],
            [EU_CAMP]
        ),
        'search': ['Campania', 'Campania IGT'],
    },
    'it-campidano-di-terralba': {
        'year': None,
        'history': (
            'Campidano di Terralba (Terralba) is a western Sardinian red-wine DOC on the Campidano plain in Oristano Province (EU PDO-IT-A1167). Built on Bovale, it produces dry, savoury, full-bodied reds including Superiore and two-year Riserva.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1167)')],
            [EU_CTER]
        ),
        'search': ['Campidano di Terralba', 'Terralba DOC', 'Campidano di Terralba DOC'],
    },
    'it-canavese': {
        'year': None,
        'history': (
            'Canavese is a northern Piedmontese DOC in the morainic hills around Ivrea north of Turin (EU PDO-IT-A1083). It covers dry Nebbiolo and Barbera reds, novello, rosato, fruity Erbaluce whites and brut to extra dry spumanti.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1083)')],
            [EU_CANA]
        ),
        'search': ['Canavese', 'Canavese DOC'],
    },
    'it-candia-dei-colli-apuani': {
        'year': None,
        'history': (
            'Candia dei Colli Apuani is a coastal northwestern Tuscan DOC on the steep terraced slopes of the Apuan Alps in Massa-Carrara Province (EU PDO-IT-A1377). It pairs dry and amabile Vermentino whites with reds, rosés, late-harvest wines and Vin Santo.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1377)')],
            [EU_CAND]
        ),
        'search': ['Candia dei Colli Apuani', 'Candia dei Colli Apuani DOC'],
    },
    'it-canelli': {
        'year': None,
        'history': (
            'Canelli (Canelli Moscato) is a Piedmontese DOCG centred on Canelli across Asti and Cuneo provinces (EU PDO-IT-02810). Dedicated solely to Moscato Bianco, it yields fragrant aromatic whites including a 30-month-aged Riserva.',
            [('EU PDO', 'Italian DOCG registered on EU eAmbrosia (PDO-IT-02810)')],
            [EU_CANE]
        ),
        'search': ['Canelli', 'Canelli DOCG', 'Canelli Moscato'],
    },
    'it-cannara': {
        'year': None,
        'history': (
            'Cannara is a small Umbrian red-wine IGT in Perugia Province near Assisi and Bevagna (EU PGI-IT-A0854). It covers dry, soft, ruby-to-garnet reds and a sweet, full-bodied red passito.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0854)')],
            [EU_CANN]
        ),
        'search': ['Cannara', 'Cannara IGT'],
    },
    'it-cannellino-di-frascati': {
        'year': None,
        'history': (
            'Cannellino di Frascati is a Lazio DOCG in the volcanic Castelli Romani hills southeast of Rome (EU PDO-IT-A0678). Made from late-harvested, partly dried Malvasia-led white grapes, it yields intense, delicate, fruity sweet whites.',
            [('EU PDO', 'Italian DOCG registered on EU eAmbrosia (PDO-IT-A0678)')],
            [EU_CFRA]
        ),
        'search': ['Cannellino di Frascati', 'Cannellino di Frascati DOCG'],
    },
    'it-capalbio': {
        'year': None,
        'history': (
            'Capalbio is a southern coastal Tuscan DOC in Grosseto Province near the Lazio border (EU PDO-IT-A1379). It spans Sangiovese reds (including Riserva), Cabernet Sauvignon, Vermentino and blended whites, rosato and two-year-cask Vin Santo.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1379)')],
            [EU_CAPA]
        ),
        'search': ['Capalbio', 'Capalbio DOC'],
    },
    'it-capri': {
        'year': None,
        'history': (
            'Capri is a Campanian island DOC covering the limestone slopes of Capri in the Bay of Naples (EU PDO-IT-A0240). It produces crisp, dry straw-yellow Capri Bianco and dry, savoury ruby Capri Rosso.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0240)')],
            [EU_CAPR]
        ),
        'search': ['Capri', 'Capri DOC'],
    },
    'it-capriano-del-colle': {
        'year': None,
        'history': (
            'Capriano del Colle is a Lombard DOC on the Monte Netto hill south of Brescia (EU PDO-IT-A1124). It covers dry still and frizzante Trebbiano whites (including Superiore) alongside Marzemino and Sangiovese reds, novello and two-year Riserva.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1124)')],
            [EU_CCOL]
        ),
        'search': ['Capriano del Colle', 'Capriano del Colle DOC'],
    },
    'it-casauria': {
        'year': None,
        'history': (
            'Casauria is an Abruzzo red-wine DOCG in the Pescara valley foothills of central Italy (EU PDO-IT-02972). Dedicated to Montepulciano, it produces dry, full, tannic reds aged at least 18 months (24 months for Riserva).',
            [('EU PDO', 'Italian DOCG registered on EU eAmbrosia (PDO-IT-02972)')],
            [EU_CASA]
        ),
        'search': ['Casauria', 'Casauria DOCG'],
    },
    'it-casteggio': {
        'year': None,
        'history': (
            'Casteggio is a Lombard red-wine DOC in the Oltrepò Pavese hills of Pavia Province (EU PDO-IT-A0974). Based on Barbera, it yields dry, full-bodied reds aged at least 24 months (including 12 in oak and 6 in bottle) and a three-year Riserva.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0974)')],
            [EU_CAST]
        ),
        'search': ['Casteggio', 'Casteggio DOC'],
    },
    'it-castel-del-monte-bombino-nero': {
        'year': None,
        'history': (
            'Castel del Monte Bombino Nero is an Apulian rosé DOCG on the Murgia hills northwest of Bari (EU PDO-IT-A0537). Dedicated to Bombino Nero, it yields dry, delicate, fruity pink wines.',
            [('EU PDO', 'Italian DOCG registered on EU eAmbrosia (PDO-IT-A0537)')],
            [EU_CMBN]
        ),
        'search': ['Castel del Monte Bombino Nero', 'Castel del Monte Bombino Nero DOCG'],
    },
    'it-castel-del-monte-nero-di-troia-riserva': {
        'year': None,
        'history': (
            'Castel del Monte Nero di Troia Riserva is an Apulian red-wine DOCG on the Murgia plateau (EU PDO-IT-A0538). Built on Nero di Troia, it yields harmonious, full-bodied reds aged at least two years including one year in wood.',
            [('EU PDO', 'Italian DOCG registered on EU eAmbrosia (PDO-IT-A0538)')],
            [EU_CMNT]
        ),
        'search': ['Castel del Monte Nero di Troia Riserva', 'Castel del Monte Nero di Troia Riserva DOCG'],
    },
    'it-castel-del-monte-rosso-riserva': {
        'year': None,
        'history': (
            'Castel del Monte Rosso Riserva is an Apulian red-wine DOCG in the Murgia hills around Andria (EU PDO-IT-A0539). Led by Nero di Troia, its structured reds are aged for at least two years including one year in wood.',
            [('EU PDO', 'Italian DOCG registered on EU eAmbrosia (PDO-IT-A0539)')],
            [EU_CMRR]
        ),
        'search': ['Castel del Monte Rosso Riserva', 'Castel del Monte Rosso Riserva DOCG'],
    },
    'it-castel-san-lorenzo': {
        'year': None,
        'history': (
            'Castel San Lorenzo is a southern Campanian DOC in the Cilento hills of Salerno Province (EU PDO-IT-A0242). It spans Barbera and Aglianicone reds, delicate rosato, dry whites, and sweet still, spumante and passito Moscato.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0242)')],
            [EU_CSLO]
        ),
        'search': ['Castel San Lorenzo', 'Castel San Lorenzo DOC'],
    },
    'it-castelfranco-emilia': {
        'year': None,
        'history': (
            'Castelfranco Emilia is an Emilia-Romagna white-wine IGT between Modena and Bologna (EU PGI-IT-A0508). Made from Montù, Moscato and Trebbiano, it covers dry to sweet still, frizzante and partially fermented grape-must whites.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0508)')],
            [EU_CFEM]
        ),
        'search': ['Castelfranco Emilia', 'Castelfranco Emilia IGT'],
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
    for rid, x in G66.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in G66.items():
        apply(rid, x)
    search_names()
    print(len(G66), 'regions')
