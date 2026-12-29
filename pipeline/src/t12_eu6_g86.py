"""Twelfth List — Group 86 (EU VI: FR 25 data/wines regions -> 1,660 curated).

Adds official EU eAmbrosia history, key_dates and search aliases for 25 French
PDO/PGI regions. Safe to run again.
"""
import json
from pathlib import Path
import batch11_spain_italy as b11
import doc_only

ROOT = Path(__file__).resolve().parents[2]
ACC = '2026-12-28'
EU_URL = 'https://ec.europa.eu/agriculture/eambrosia/geographical-indications-register/'
EU_PUB = 'European Commission, DG AGRI (eAmbrosia)'


def eu(title):
    return {'url': EU_URL, 'title': title, 'publisher': EU_PUB, 'accessed': ACC, 'tier': 'official'}


EU_CORR = eu('Corrèze (PDO-FR-02407, EU eAmbrosia register)')
EU_CVER = eu('Côte Vermeille (PGI-FR-A1155, EU eAmbrosia register)')
EU_CENS = eu("Coteaux d'Ensérune (PGI-FR-A1168, EU eAmbrosia register)")
EU_CBEZ = eu('Coteaux de Béziers (PGI-FR-A1146, EU eAmbrosia register)')
EU_CCOI = eu('Coteaux de Coiffy (PGI-FR-A1120, EU eAmbrosia register)')
EU_CGLA = eu('Coteaux de Glanes (PGI-FR-A1216, EU eAmbrosia register)')
EU_CAIN = eu("Coteaux de l'Ain (PGI-FR-A1160, EU eAmbrosia register)")
EU_CAUX = eu("Coteaux de l'Auxois (PGI-FR-A1233, EU eAmbrosia register)")
EU_CPEY = eu('Coteaux de Peyriac (PGI-FR-A1371, EU eAmbrosia register)')
EU_CTAN = eu('Coteaux de Tannay (PGI-FR-A1134, EU eAmbrosia register)')
EU_CBAR = eu('Coteaux des Baronnies (PGI-FR-A1159, EU eAmbrosia register)')
EU_CCHE = eu("Coteaux du Cher et de l'Arnon (PGI-FR-A1129, EU eAmbrosia register)")
EU_CPGA = eu('Coteaux du Pont du Gard (PGI-FR-A1131, EU eAmbrosia register)')
EU_CCAT = eu('Côtes Catalanes (PGI-FR-A1135, EU eAmbrosia register)')
EU_CGAS = eu('Côtes de Gascogne (PGI-FR-A1162, EU eAmbrosia register)')
EU_CCHA = eu('Côtes de la Charité (PGI-FR-A1372, EU eAmbrosia register)')
EU_CMEU = eu('Côtes de Meuse (PGI-FR-A1156, EU eAmbrosia register)')
EU_CTHA = eu('Côtes de Thau (PGI-FR-A1229, EU eAmbrosia register)')
EU_CTHO = eu('Côtes de Thongue (PGI-FR-A1110, EU eAmbrosia register)')
EU_CTOU = eu('Côtes de Toul (PDO-FR-A0709, EU eAmbrosia register)')
EU_CLOT = eu('Côtes du Lot (PGI-FR-A1218, EU eAmbrosia register)')
EU_CTAR = eu('Côtes du Tarn (PGI-FR-A1161, EU eAmbrosia register)')
EU_DROM = eu('Drôme (PGI-FR-A1121, EU eAmbrosia register)')
EU_FRCO = eu('Franche-Comté (PGI-FR-A1217, EU eAmbrosia register)')
EU_GARD = eu('Gard (PGI-FR-A1130, EU eAmbrosia register)')


G86 = {
    'fr-correze': {
        'year': None,
        'history': (
            'Corrèze is a southwestern French AOC/PDO covering hillside vineyards in the Corrèze department of Nouvelle-Aquitaine (EU PDO-FR-02407, EU-protected 2023).',
            [('2023', 'Protected as an EU PDO on 22 February 2023 (PDO-FR-02407)')],
            [EU_CORR],
        ),
        'search': ['AOC Correze', 'AOP Correze'],
    },
    'fr-cote-vermeille': {
        'year': None,
        'history': (
            'Côte Vermeille is a Mediterranean coastal IGP in Pyrénées-Orientales along the rocky Roussillon coast (EU PGI-FR-A1155, EU-protected 1999). It spans still red, rosé and white wines alongside late-harvest wines from overripe grapes.',
            [('1999', 'Protected as an EU PGI on 19 February 1999 (PGI-FR-A1155)')],
            [EU_CVER],
        ),
        'search': ['IGP Cote Vermeille', 'Vin de Pays de la Cote Vermeille'],
    },
    'fr-coteaux-d-enserune': {
        'year': None,
        'history': (
            "Coteaux d'Ensérune is a Languedoc IGP around the Oppidum d'Ensérune west of Béziers in Hérault (EU PGI-FR-A1168, EU-protected 1978). It covers still Mediterranean red, rosé and white wines.",
            [('1978', 'Protected as an EU PGI on 17 March 1978 (PGI-FR-A1168)')],
            [EU_CENS],
        ),
        'search': ["IGP Coteaux d'Enserune", 'Coteaux Enserune wine'],
    },
    'fr-coteaux-de-beziers': {
        'year': None,
        'history': (
            'Coteaux de Béziers is a Languedoc IGP covering hillsides around Béziers in western Hérault (EU PGI-FR-A1146, EU-protected 1978). It covers still Mediterranean red, rosé and white wines.',
            [('1978', 'Protected as an EU PGI on 17 March 1978 (PGI-FR-A1146)')],
            [EU_CBEZ],
        ),
        'search': ['IGP Coteaux de Beziers', 'Coteaux du Libron'],
    },
    'fr-coteaux-de-coiffy': {
        'year': None,
        'history': (
            'Coteaux de Coiffy is a northeastern French IGP around Coiffy-le-Haut in Haute-Marne, Grand Est (EU PGI-FR-A1120, EU-protected 1999). It spans still red, rosé, white and quality sparkling wines.',
            [('1999', 'Protected as an EU PGI on 19 February 1999 (PGI-FR-A1120)')],
            [EU_CCOI],
        ),
        'search': ['IGP Coteaux de Coiffy', 'Vin de Pays Coteaux de Coiffy'],
    },
    'fr-coteaux-de-glanes': {
        'year': None,
        'history': (
            'Coteaux de Glanes is a small southwestern French IGP around Glanes in northern Lot, Occitanie (EU PGI-FR-A1216, EU-protected 1978). It produces still red, rosé and white wines.',
            [('1978', 'Protected as an EU PGI on 17 March 1978 (PGI-FR-A1216)')],
            [EU_CGLA],
        ),
        'search': ['IGP Coteaux de Glanes', 'Vin de Pays Coteaux de Glanes'],
    },
    'fr-coteaux-de-l-ain': {
        'year': None,
        'history': (
            "Coteaux de l'Ain is an eastern French IGP covering vineyards across the Ain department between Lyon, the Jura and the Alps (EU PGI-FR-A1160, EU-protected 2004). It spans still red, rosé, white and quality sparkling wines.",
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-FR-A1160)')],
            [EU_CAIN],
        ),
        'search': ["IGP Coteaux de l'Ain", 'Coteaux de l Ain wine'],
    },
    'fr-coteaux-de-l-auxois': {
        'year': None,
        'history': (
            "Coteaux de l'Auxois is a Burgundian hillside IGP in western Côte-d'Or around Semur-en-Auxois (EU PGI-FR-A1233, EU-protected 2004). It spans still red, rosé and white wines alongside quality sparkling and late-harvest styles.",
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-FR-A1233)')],
            [EU_CAUX],
        ),
        'search': ["IGP Coteaux de l'Auxois", 'Coteaux de l Auxois Burgundy'],
    },
    'fr-coteaux-de-peyriac': {
        'year': None,
        'history': (
            'Coteaux de Peyriac is a Languedoc IGP covering slopes around Peyriac-Minervois in Aude department (EU PGI-FR-A1371, EU-protected 1978). It covers still Mediterranean red, rosé and white wines.',
            [('1978', 'Protected as an EU PGI on 17 March 1978 (PGI-FR-A1371)')],
            [EU_CPEY],
        ),
        'search': ['IGP Coteaux de Peyriac', 'Vin de Pays Coteaux de Peyriac'],
    },
    'fr-coteaux-de-tannay': {
        'year': None,
        'history': (
            'Coteaux de Tannay is a central French IGP around Tannay in northern Nièvre, Burgundy (EU PGI-FR-A1134, EU-protected 2004). It produces crisp white, red, rosé, gris and quality sparkling wines from Chardonnay, Melon, Gamay and Pinot Noir.',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-FR-A1134)')],
            [EU_CTAN],
        ),
        'search': ['IGP Coteaux de Tannay', 'Vin de Pays Coteaux de Tannay'],
    },
    'fr-coteaux-des-baronnies': {
        'year': None,
        'history': (
            'Coteaux des Baronnies is a pre-Alpine IGP in the Baronnies hills of southern Drôme, Auvergne-Rhône-Alpes (EU PGI-FR-A1159, EU-protected 1978).',
            [('1978', 'Protected as an EU PGI on 17 March 1978 (PGI-FR-A1159)')],
            [EU_CBAR],
        ),
        'search': ['IGP Coteaux des Baronnies', 'Vin de Pays Coteaux des Baronnies'],
    },
    'fr-coteaux-du-cher-et-de-l-arnon': {
        'year': None,
        'history': (
            "Coteaux du Cher et de l'Arnon is a Loire-border IGP along the Cher and Arnon valleys across Cher and Indre departments (EU PGI-FR-A1129, EU-protected 1983). It covers still red, rosé, gris and white wines.",
            [('1983', 'Protected as an EU PGI on 9 December 1983 (PGI-FR-A1129)')],
            [EU_CCHE],
        ),
        'search': ["IGP Coteaux du Cher et de l'Arnon", 'Coteaux du Cher wine'],
    },
    'fr-coteaux-du-pont-du-gard': {
        'year': None,
        'history': (
            'Coteaux du Pont du Gard is a Gard IGP surrounding the Roman aqueduct in southern France (EU PGI-FR-A1131, EU-protected 1978). It spans still red, rosé and white wines alongside quality sparkling and late-harvest styles.',
            [('1978', 'Protected as an EU PGI on 17 March 1978 (PGI-FR-A1131)')],
            [EU_CPGA],
        ),
        'search': ['IGP Coteaux du Pont du Gard', 'Pont du Gard wine'],
    },
    'fr-cotes-catalanes': {
        'year': None,
        'history': (
            'Côtes Catalanes is a Roussillon IGP covering Pyrénées-Orientales in southernmost mainland France (EU PGI-FR-A1135, EU-protected 1983). It spans still red, rosé and white wines alongside traditional oxidative rancio.',
            [('1983', 'Protected as an EU PGI on 9 December 1983 (PGI-FR-A1135)')],
            [EU_CCAT],
        ),
        'search': ['IGP Cotes Catalanes', 'Vin de Pays des Cotes Catalanes'],
    },
    'fr-cotes-de-gascogne': {
        'year': None,
        'history': (
            'Côtes de Gascogne is a Gascon IGP covering Gers and neighbouring parts of Landes and Lot-et-Garonne in southwestern France (EU PGI-FR-A1162, EU-protected 1978). It spans crisp white, red, rosé and late-harvest white wines.',
            [('1978', 'Protected as an EU PGI on 17 March 1978 (PGI-FR-A1162)')],
            [EU_CGAS],
        ),
        'search': ['IGP Cotes de Gascogne', 'Vin de Pays des Cotes de Gascogne'],
    },
    'fr-cotes-de-la-charite': {
        'year': None,
        'history': (
            'Côtes de la Charité is a Loire-border IGP around La Charité-sur-Loire in western Nièvre (EU PGI-FR-A1372, EU-protected 1999). It spans still red, white, rosé, gris and quality sparkling wines from Chardonnay, Sauvignon Blanc, Pinot Noir and Gamay.',
            [('1999', 'Protected as an EU PGI on 19 February 1999 (PGI-FR-A1372)')],
            [EU_CCHA],
        ),
        'search': ['IGP Cotes de la Charite', 'Vin de Pays Cotes de la Charite'],
    },
    'fr-cotes-de-meuse': {
        'year': None,
        'history': (
            'Côtes de Meuse is a Lorraine IGP along the Meuse hills east of Verdun in northeastern France (EU PGI-FR-A1156, EU-protected 2008). It produces cool-climate white, rosé, gris and red wines from Auxerrois, Pinot Blanc, Pinot Gris, Chardonnay, Gamay and Pinot Noir.',
            [('2008', 'Protected as an EU PGI on 12 March 2008 (PGI-FR-A1156)')],
            [EU_CMEU],
        ),
        'search': ['IGP Cotes de Meuse', 'Vin de Pays des Cotes de Meuse'],
    },
    'fr-cotes-de-thau': {
        'year': None,
        'history': (
            'Côtes de Thau is a coastal Languedoc IGP bordering the Étang de Thau lagoon in Hérault (EU PGI-FR-A1229, EU-protected 1978). It spans still white, rosé, red and quality sparkling wines.',
            [('1978', 'Protected as an EU PGI on 17 March 1978 (PGI-FR-A1229)')],
            [EU_CTHA],
        ),
        'search': ['IGP Cotes de Thau', 'Vin de Pays des Cotes de Thau'],
    },
    'fr-cotes-de-thongue': {
        'year': None,
        'history': (
            'Côtes de Thongue is a Languedoc IGP along the Thongue valley northeast of Béziers in Hérault (EU PGI-FR-A1110, EU-protected 1978). It spans still red, rosé and white wines alongside quality sparkling and late-harvest styles.',
            [('1978', 'Protected as an EU PGI on 17 March 1978 (PGI-FR-A1110)')],
            [EU_CTHO],
        ),
        'search': ['IGP Cotes de Thongue', 'Vin de Pays des Cotes de Thongue'],
    },
    'fr-cotes-de-toul': {
        'year': None,
        'history': (
            'Côtes de Toul is a Lorraine AOC/PDO on limestone hills west of Nancy in Meurthe-et-Moselle (EU PDO-FR-A0709, EU-protected 1973). It produces pale vin gris, dry white and light red wines from Gamay, Pinot Noir, Meunier, Auxerrois and Aubin.',
            [('1973', 'Protected as an EU PDO on 18 September 1973 (PDO-FR-A0709)')],
            [EU_CTOU],
        ),
        'search': ['AOC Cotes de Toul', 'AOP Cotes de Toul'],
    },
    'fr-cotes-du-lot': {
        'year': None,
        'history': (
            'Côtes du Lot is a southwestern French IGP covering the Lot department around Cahors in Occitanie (EU PGI-FR-A1218, EU-protected 1978). It spans still red, rosé, white and quality sparkling wines.',
            [('1978', 'Protected as an EU PGI on 17 March 1978 (PGI-FR-A1218)')],
            [EU_CLOT],
        ),
        'search': ['IGP Cotes du Lot', 'Vin de Pays des Cotes du Lot'],
    },
    'fr-cotes-du-tarn': {
        'year': None,
        'history': (
            'Côtes du Tarn is a southwestern French IGP covering the Tarn department around Albi and Gaillac in Occitanie (EU PGI-FR-A1161, EU-protected 1978). It spans still red, rosé, white and late-harvest white wines.',
            [('1978', 'Protected as an EU PGI on 17 March 1978 (PGI-FR-A1161)')],
            [EU_CTAR],
        ),
        'search': ['IGP Cotes du Tarn', 'Vin de Pays des Cotes du Tarn'],
    },
    'fr-drome': {
        'year': None,
        'history': (
            'Drôme is a departmental Rhône-valley IGP covering Drôme department east of the Rhône river in Auvergne-Rhône-Alpes (EU PGI-FR-A1121, EU-protected 1978).',
            [('1978', 'Protected as an EU PGI on 17 March 1978 (PGI-FR-A1121)')],
            [EU_DROM],
        ),
        'search': ['IGP Drome', 'Vin de Pays de la Drome'],
    },
    'fr-franche-comte': {
        'year': None,
        'history': (
            'Franche-Comté is an eastern French IGP covering Doubs, Haute-Saône, Jura and Territoire de Belfort (EU PGI-FR-A1217, EU-protected 1983). It spans still red, rosé, white and quality sparkling wines.',
            [('1983', 'Protected as an EU PGI on 9 December 1983 (PGI-FR-A1217)')],
            [EU_FRCO],
        ),
        'search': ['IGP Franche-Comte', 'Vin de Pays de Franche-Comte'],
    },
    'fr-gard': {
        'year': None,
        'history': (
            'Gard is a southern French departmental IGP covering the Gard department between the Cévennes, the Rhône and the Mediterranean (EU PGI-FR-A1130, EU-protected 1978). It covers still red, rosé and white wines.',
            [('1978', 'Protected as an EU PGI on 17 March 1978 (PGI-FR-A1130)')],
            [EU_GARD],
        ),
        'search': ['IGP Gard', 'Vin de Pays du Gard'],
    },
}


def load(p):
    return json.loads((ROOT / p).read_text('utf8'))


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
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1) + '\n', 'utf8')


def search_names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, x in G86.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in G86.items():
        apply(rid, x)
    search_names()
    print(len(G86), 'regions')
