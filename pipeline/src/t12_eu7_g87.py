"""Twelfth List — Group 87 (EU VII: FR 25 data/wines regions -> 1,685 curated).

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


EU_GERS = eu('Gers (PGI-FR-A1221, EU eAmbrosia register)')
EU_GMON = eu('Grés de Montpellier (PDO-FR-03288, EU eAmbrosia register)')
EU_HMAR = eu('Haute-Marne (PGI-FR-A1150, EU eAmbrosia register)')
EU_HAUD = eu("Haute Vallée de l'Aude (PGI-FR-A1126, EU eAmbrosia register)")
EU_HORB = eu("Haute Vallée de l'Orb (PGI-FR-A1163, EU eAmbrosia register)")
EU_HVIE = eu('Haute-Vienne (PGI-FR-A1157, EU eAmbrosia register)')
EU_HALP = eu('Hautes-Alpes (PGI-FR-A1208, EU eAmbrosia register)')
EU_IBEA = eu('Île de Beauté (PGI-FR-A1166, EU eAmbrosia register)')
EU_IFRA = eu('Île-de-France (PGI-FR-02624, EU eAmbrosia register)')
EU_ISER = eu('Isère (PGI-FR-A1153, EU eAmbrosia register)')
EU_CLAP = eu('La Clape (PDO-FR-02113, EU eAmbrosia register)')
EU_LAND = eu('Landes (PGI-FR-A1219, EU eAmbrosia register)')
EU_LAUD = eu('Laudun (PDO-FR-03408, EU eAmbrosia register)')
EU_LAVI = eu('Lavilledieu (PGI-FR-A1136, EU eAmbrosia register)')
EU_PCAT = eu('Le Pays Cathare (PGI-FR-A1374, EU eAmbrosia register)')
EU_LORR = eu('Lorraine (PGI-FR-02815, EU eAmbrosia register)')
EU_MAUR = eu('Maures (PGI-FR-A1152, EU eAmbrosia register)')
EU_MEDI = eu('Méditerranée (PGI-FR-A1154, EU eAmbrosia register)')
EU_MCAU = eu('Mont Caume (PGI-FR-A1206, EU eAmbrosia register)')
EU_PHER = eu("Pays d'Hérault (PGI-FR-A1370, EU eAmbrosia register)")
EU_PDOC = eu("Pays d'Oc (PGI-FR-A1367, EU eAmbrosia register)")
EU_PBRI = eu('Pays de Brive (PGI-FR-A1127, EU eAmbrosia register)')
EU_PBDR = eu('Pays des Bouches-du-Rhône (PGI-FR-A1223, EU eAmbrosia register)')
EU_PERI = eu('Périgord (PGI-FR-A1105, EU eAmbrosia register)')
EU_PSLO = eu('Pic Saint-Loup (PDO-FR-02354, EU eAmbrosia register)')


G87 = {
    'fr-gers': {
        'year': None,
        'history': (
            'Gers is a Gascon departmental IGP in southwest France covering still red, rosé and white wines alongside quality sparkling wines and wines from overripe grapes (EU PGI-FR-A1221, EU-protected 1978).',
            [('1978', 'Protected as an EU PGI on 17 March 1978 (PGI-FR-A1221)')],
            [EU_GERS],
        ),
        'search': ['IGP Gers', 'Vin de Pays du Gers'],
    },
    'fr-gres-de-montpellier': {
        'year': None,
        'history': (
            'Grés de Montpellier is a Languedoc still-wine AOC in the Hérault department around Montpellier, listed in the EU eAmbrosia register under application PDO-FR-03288.',
            [('2026', 'Listed in the EU eAmbrosia register as an applied PDO (PDO-FR-03288)')],
            [EU_GMON],
        ),
        'search': ['AOC Gres de Montpellier', 'AOP Gres de Montpellier', 'Languedoc Gres de Montpellier'],
    },
    'fr-haute-marne': {
        'year': None,
        'history': (
            'Haute-Marne is a northeastern French departmental IGP in Grand Est covering still red, rosé and white wines plus quality sparkling wines (EU PGI-FR-A1150, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-FR-A1150)')],
            [EU_HMAR],
        ),
        'search': ['IGP Haute-Marne', 'Vin de Pays de la Haute-Marne'],
    },
    'fr-haute-vallee-de-l-aude': {
        'year': None,
        'history': (
            "Haute Vallée de l'Aude is a cooler upper-valley IGP in the Aude department of Occitanie covering still red, rosé, gris and white wines (EU PGI-FR-A1126, EU-protected 1978).",
            [('1978', 'Protected as an EU PGI on 17 March 1978 (PGI-FR-A1126)')],
            [EU_HAUD],
        ),
        'search': ["IGP Haute Vallee de l'Aude", "Vin de Pays de la Haute Vallee de l'Aude"],
    },
    'fr-haute-vallee-de-l-orb': {
        'year': None,
        'history': (
            "Haute Vallée de l'Orb is an inland Languedoc IGP in the upper Orb valley of Hérault covering still red, rosé and white wines, overripe-grape wines and quality sparkling wines (EU PGI-FR-A1163, EU-protected 1983).",
            [('1983', 'Protected as an EU PGI on 9 December 1983 (PGI-FR-A1163)')],
            [EU_HORB],
        ),
        'search': ["IGP Haute Vallee de l'Orb", "Vin de Pays de la Haute Vallee de l'Orb"],
    },
    'fr-haute-vienne': {
        'year': None,
        'history': (
            'Haute-Vienne is a departmental IGP in the Limousin area of Nouvelle-Aquitaine covering still red, rosé and white wines (EU PGI-FR-A1157, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-FR-A1157)')],
            [EU_HVIE],
        ),
        'search': ['IGP Haute-Vienne', 'Vin de Pays de la Haute-Vienne'],
    },
    'fr-hautes-alpes': {
        'year': None,
        'history': (
            'Hautes-Alpes is an Alpine departmental IGP in southeastern France covering still red, rosé and white wines and quality sparkling wines (EU PGI-FR-A1208, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-FR-A1208)')],
            [EU_HALP],
        ),
        'search': ['IGP Hautes-Alpes', 'Vin de Pays des Hautes-Alpes'],
    },
    'fr-ile-de-beaute': {
        'year': None,
        'history': (
            'Île de Beauté is the island-wide Corsican IGP spanning Haute-Corse and Corse-du-Sud for still red, rosé and white wines (EU PGI-FR-A1166, EU-protected 1978).',
            [('1978', 'Protected as an EU PGI on 17 March 1978 (PGI-FR-A1166)')],
            [EU_IBEA],
        ),
        'search': ['IGP Ile de Beaute', 'Vin de Pays de l Ile de Beaute'],
    },
    'fr-ile-de-france': {
        'year': None,
        'history': (
            'Île-de-France is a regional French IGP covering vineyards across the Paris basin around the capital (EU PGI-FR-02624, EU-protected 2021).',
            [('2021', 'Protected as an EU PGI on 4 November 2021 (PGI-FR-02624)')],
            [EU_IFRA],
        ),
        'search': ['IGP Ile-de-France', 'IGP Ile de France'],
    },
    'fr-isere': {
        'year': None,
        'history': (
            'Isère is an Alpine foothill departmental IGP in Auvergne-Rhône-Alpes covering still white, sweet white (liquoreux), red and rosé wines (EU PGI-FR-A1153, EU-protected 1978).',
            [('1978', 'Protected as an EU PGI on 17 March 1978 (PGI-FR-A1153)')],
            [EU_ISER],
        ),
        'search': ['IGP Isere', 'Vin de Pays de l Isere'],
    },
    'fr-la-clape': {
        'year': None,
        'history': (
            'La Clape is a coastal Languedoc AOC/PDO on the limestone massif between Narbonne and the Mediterranean Sea in the Aude department (EU PDO-FR-02113, EU-protected 2017).',
            [('2017', 'Protected as an EU PDO on 15 December 2017 (PDO-FR-02113)')],
            [EU_CLAP],
        ),
        'search': ['AOC La Clape', 'AOP La Clape', 'Languedoc La Clape'],
    },
    'fr-landes': {
        'year': None,
        'history': (
            'Landes is a southwestern Atlantic departmental IGP in Nouvelle-Aquitaine covering still red, rosé and white wines, quality sparkling wines, white overripe-grape wines and primeur releases (EU PGI-FR-A1219, EU-protected 1978).',
            [('1978', 'Protected as an EU PGI on 17 March 1978 (PGI-FR-A1219)')],
            [EU_LAND],
        ),
        'search': ['IGP Landes', 'Vin de Pays des Landes'],
    },
    'fr-laudun': {
        'year': None,
        'history': (
            'Laudun is a southern Rhône right-bank still-wine AOC in the Gard department, listed in the EU eAmbrosia register under application PDO-FR-03408.',
            [('2026', 'Listed in the EU eAmbrosia register as an applied PDO (PDO-FR-03408)')],
            [EU_LAUD],
        ),
        'search': ['AOC Laudun', 'AOP Laudun', 'Cotes du Rhone Villages Laudun'],
    },
    'fr-lavilledieu': {
        'year': None,
        'history': (
            'Lavilledieu is a southwestern French IGP in Tarn-et-Garonne dedicated strictly to dry blended still red and rosé wines (EU PGI-FR-A1136, EU-protected 1973).',
            [('1973', 'Protected as an EU PGI on 18 September 1973 (PGI-FR-A1136)')],
            [EU_LAVI],
        ),
        'search': ['IGP Lavilledieu', 'Vin de Pays de Lavilledieu'],
    },
    'fr-le-pays-cathare': {
        'year': None,
        'history': (
            'Le Pays Cathare is a southern French IGP spanning parts of the Aude and Ariège departments for blended still red, rosé and white wines plus primeur styles (EU PGI-FR-A1374, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-FR-A1374)')],
            [EU_PCAT],
        ),
        'search': ['IGP Le Pays Cathare', 'IGP Pays Cathare', 'Vin de Pays Cathare'],
    },
    'fr-lorraine': {
        'year': None,
        'history': (
            'Lorraine is a northeastern French regional IGP in Grand Est registered at EU level in 2024 (EU PGI-FR-02815, EU-protected 2024).',
            [('2024', 'Protected as an EU PGI on 7 October 2024 (PGI-FR-02815)')],
            [EU_LORR],
        ),
        'search': ['IGP Lorraine', 'Vins de Lorraine'],
    },
    'fr-maures': {
        'year': None,
        'history': (
            'Maures is a Provençal IGP in the Var department around the Massif des Maures covering rosé, red and white still wines, quality sparkling wines and primeur wines (EU PGI-FR-A1152, EU-protected 1978).',
            [('1978', 'Protected as an EU PGI on 17 March 1978 (PGI-FR-A1152)')],
            [EU_MAUR],
        ),
        'search': ['IGP Maures', 'Vin de Pays des Maures'],
    },
    'fr-mediterranee': {
        'year': None,
        'history': (
            'Méditerranée is a broad southeastern French regional IGP covering still and quality sparkling red, rosé and white wines across Mediterranean departments (EU PGI-FR-A1154, EU-protected 2009).',
            [('2009', 'Protected as an EU PGI on 8 August 2009 (PGI-FR-A1154)')],
            [EU_MEDI],
        ),
        'search': ['IGP Mediterranee', 'Vin de Pays de Mediterranee'],
    },
    'fr-mont-caume': {
        'year': None,
        'history': (
            'Mont Caume is a coastal Provençal IGP in the western Var around Toulon covering still and quality sparkling red, rosé and white wines (EU PGI-FR-A1206, EU-protected 1983).',
            [('1983', 'Protected as an EU PGI on 9 December 1983 (PGI-FR-A1206)')],
            [EU_MCAU],
        ),
        'search': ['IGP Mont Caume', 'Vin de Pays du Mont Caume'],
    },
    'fr-pays-d-herault': {
        'year': None,
        'history': (
            "Pays d'Hérault is a Languedoc departmental IGP covering the Hérault department for still red, rosé and white wines (EU PGI-FR-A1370, EU-protected 1978).",
            [('1978', 'Protected as an EU PGI on 17 March 1978 (PGI-FR-A1370)')],
            [EU_PHER],
        ),
        'search': ["IGP Pays d'Herault", 'IGP Herault', "Vin de Pays de l'Herault"],
    },
    'fr-pays-d-oc': {
        'year': None,
        'history': (
            "Pays d'Oc is the regional Languedoc-Roussillon IGP spanning Aude, Gard, Hérault, Lozère and Pyrénées-Orientales, covering still, gris, quality sparkling and overripe-grape wines (EU PGI-FR-A1367, EU-protected 1978).",
            [('1978', 'Protected as an EU PGI on 17 March 1978 (PGI-FR-A1367)')],
            [EU_PDOC],
        ),
        'search': ["IGP Pays d'Oc", "Vin de Pays d'Oc"],
    },
    'fr-pays-de-brive': {
        'year': None,
        'history': (
            'Pays de Brive is a Corrèze IGP in Nouvelle-Aquitaine whose specification covers Vins de la Corrèze still, sparkling, overripe-grape and dried-grape Vin paillé wines (EU PGI-FR-A1127, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-FR-A1127)')],
            [EU_PBRI],
        ),
        'search': ['IGP Pays de Brive', 'Vins de la Correze', 'IGP Correze'],
    },
    'fr-pays-des-bouches-du-rhone': {
        'year': None,
        'history': (
            'Pays des Bouches-du-Rhône (protected as Bouches-du-Rhône) is a Provençal departmental IGP covering still and quality sparkling red, rosé and white wines (EU PGI-FR-A1223, EU-protected 1978).',
            [('1978', 'Protected as an EU PGI on 17 March 1978 (PGI-FR-A1223)')],
            [EU_PBDR],
        ),
        'search': ['IGP Bouches-du-Rhone', 'IGP Pays des Bouches-du-Rhone', 'Vin de Pays des Bouches-du-Rhone'],
    },
    'fr-perigord': {
        'year': None,
        'history': (
            'Périgord is a southwestern French IGP spanning Dordogne and parts of Lot for still red, rosé and dry white wines, including the Vin de Domme geographical unit (EU PGI-FR-A1105, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-FR-A1105)')],
            [EU_PERI],
        ),
        'search': ['IGP Perigord', 'Vin de Pays du Perigord', 'Vin de Domme'],
    },
    'fr-pic-saint-loup': {
        'year': None,
        'history': (
            'Pic Saint-Loup is a Languedoc still-wine AOC/PDO north of Montpellier in the Hérault department at the foot of the Cévennes (EU PDO-FR-02354, EU-protected 2023).',
            [('2023', 'Protected as an EU PDO on 7 July 2023 (PDO-FR-02354)')],
            [EU_PSLO],
        ),
        'search': ['AOC Pic Saint-Loup', 'AOP Pic Saint-Loup', 'Languedoc Pic Saint-Loup'],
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
    for rid, x in G87.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in G87.items():
        apply(rid, x)
    search_names()
    print(len(G87), 'regions')
