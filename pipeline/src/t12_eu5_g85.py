"""Twelfth List — Group 85 (EU V: ES 10 + FR 15 = 25 data/wines regions -> 1,635 curated).

Adds official EU eAmbrosia history, key_dates and search aliases for 25 European
PDO/PGI regions (Spain 10, France 15). Safe to run again.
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


EU_TORR = eu('Torreperogil (PGI-ES-A1418, EU eAmbrosia register)')
EU_URBE = eu('Urbezo (PDO-ES-02585, EU eAmbrosia register)')
EU_URUE = eu('Urueña (PDO-ES-02485, EU eAmbrosia register)')
EU_VALJ = eu('Valdejalón (PGI-ES-A0246, EU eAmbrosia register)')
EU_CINC = eu('Valle del Cinca (PGI-ES-A0181, EU eAmbrosia register)')
EU_MINO = eu('Valle del Miño-Ourense (PGI-ES-A1259, EU eAmbrosia register)')
EU_VALG = eu('Vallegarcía (PDO-ES-02085, EU eAmbrosia register)')
EU_SADA = eu('Valles de Sadacia (PGI-ES-A0511, EU eAmbrosia register)')
EU_VERA = eu('Vera de Estenas (PDO-ES-N1665, EU eAmbrosia register)')
EU_VILL = eu('Villaviciosa de Córdoba (PGI-ES-A1419, EU eAmbrosia register)')
EU_AGEN = eu('Agenais (PGI-FR-A1207, EU eAmbrosia register)')
EU_AHPR = eu('Alpes-de-Haute-Provence (PGI-FR-A1115, EU eAmbrosia register)')
EU_AMAR = eu('Alpes-Maritimes (PGI-FR-A1148, EU eAmbrosia register)')
EU_ALPI = eu('Alpilles (PGI-FR-A1197, EU eAmbrosia register)')
EU_ARDE = eu('Ardèche (PGI-FR-A1198, EU eAmbrosia register)')
EU_ARIE = eu('Ariège (PGI-FR-A1109, EU eAmbrosia register)')
EU_ATLA = eu('Atlantique (PGI-FR-A1365, EU eAmbrosia register)')
EU_AUDE = eu('Aude (PGI-FR-A1215, EU eAmbrosia register)')
EU_AVEY = eu('Aveyron (PGI-FR-A1149, EU eAmbrosia register)')
EU_CALV = eu('Calvados (PGI-FR-A1222, EU eAmbrosia register)')
EU_CEVE = eu('Cévennes (PGI-FR-A1151, EU eAmbrosia register)')
EU_CHAR = eu('Charentais (PGI-FR-A1196, EU eAmbrosia register)')
EU_CRHO = eu('Collines Rhodaniennes (PGI-FR-A1125, EU eAmbrosia register)')
EU_CTOL = eu('Comté Tolosan (PGI-FR-A1231, EU eAmbrosia register)')
EU_CRHS = eu('Comtés Rhodaniens (PGI-FR-A1230, EU eAmbrosia register)')


G85 = {
    'es-torreperogil': {
        'year': None,
        'history': (
            'Torreperogil is an Andalusian PGI in La Loma comarca of Jaén province (EU PGI-ES-A1418, EU-protected 2009). It spans dry white, rosé and red wines from Tempranillo, Garnacha Tinta, Pedro Ximénez and Jaén Blanco (Pardina).',
            [('2009', 'Protected as an EU PGI on 8 August 2009 (PGI-ES-A1418)')],
            [EU_TORR],
        ),
        'search': ['Torreperogil IGP', 'Vino de la Tierra Torreperogil'],
    },
    'es-urbezo': {
        'year': None,
        'history': (
            'Urbezo (Pago de Urbezo) is a Spanish single-estate Vino de Pago PDO in Cariñena, Zaragoza, Aragón (EU PDO-ES-02585, EU-protected 2024).',
            [('2024', 'Protected as an EU PDO on 25 October 2024 (PDO-ES-02585)')],
            [EU_URBE],
        ),
        'search': ['Urbezo DOP', 'Pago de Urbezo'],
    },
    'es-uruena': {
        'year': None,
        'history': (
            'Urueña is a Spanish single-estate Vino de Pago PDO in Urueña, Valladolid, Castilla y León (EU PDO-ES-02485, EU-protected 2021). Its permitted red varieties are Tempranillo, Cabernet Sauvignon, Merlot and Syrah.',
            [('2021', 'Protected as an EU PDO on 4 November 2021 (PDO-ES-02485)')],
            [EU_URUE],
        ),
        'search': ['Uruena DOP', 'Pago de Uruena'],
    },
    'es-valdejalon': {
        'year': None,
        'history': (
            'Valdejalón is an Aragonese PGI along the Jalón river valley in Zaragoza province (EU PGI-ES-A0246, EU-protected 1999). It spans dry white, rosé, red and liqueur wines from Tempranillo, Mazuela, Macabeo, Moscatel and Syrah.',
            [('1999', 'Protected as an EU PGI on 19 February 1999 (PGI-ES-A0246)')],
            [EU_VALJ],
        ),
        'search': ['Valdejalon IGP', 'Vino de la Tierra Valdejalon'],
    },
    'es-valle-del-cinca': {
        'year': None,
        'history': (
            'Valle del Cinca is an Aragonese PGI along the Cinca river valley in Huesca province (EU PGI-ES-A0181, EU-protected 2004). It produces dry white, rosé and red wines from Tempranillo, Mazuela, Alarije, Moscatel, Syrah and Cabernet Sauvignon.',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-ES-A0181)')],
            [EU_CINC],
        ),
        'search': ['Valle del Cinca IGP', 'Vino de la Tierra Valle del Cinca'],
    },
    'es-valle-del-mino-ourense': {
        'year': None,
        'history': (
            'Valle del Miño-Ourense is a Galician PGI along the Miño valley around Ourense (EU PGI-ES-A1259, EU-protected 1999). It spans white and red wines led by Albariño, Treixadura, Godello and Mencía.',
            [('1999', 'Protected as an EU PGI on 19 February 1999 (PGI-ES-A1259)')],
            [EU_MINO],
        ),
        'search': ['Valle del Mino-Ourense IGP', 'Val do Mino Ourense'],
    },
    'es-vallegarcia': {
        'year': None,
        'history': (
            'Vallegarcía (Pago de Vallegarcía) is a Spanish single-estate Vino de Pago PDO in the Montes de Toledo of Ciudad Real, Castilla-La Mancha (EU PDO-ES-02085, EU-protected 2019). Permitted varieties include Cabernet Sauvignon, Cabernet Franc, Merlot, Syrah, Petit Verdot and Viognier.',
            [('2019', 'Protected as an EU PDO on 12 June 2019 (PDO-ES-02085)')],
            [EU_VALG],
        ),
        'search': ['Vallegarcia DOP', 'Pago de Vallegarcia'],
    },
    'es-valles-de-sadacia': {
        'year': None,
        'history': (
            'Valles de Sadacia is a white-wine PGI in eastern La Rioja covering the Cidacos, Linares, Alhama and Iregua valleys (EU PGI-ES-A0511, EU-protected 2004). It focuses on dry, semi-sweet and sweet white wines from Moscatel de Grano Menudo and Moscatel de Alejandría.',
            [('2004', 'Protected as an EU PGI on 29 June 2004 (PGI-ES-A0511)')],
            [EU_SADA],
        ),
        'search': ['Valles de Sadacia IGP', 'Vino de la Tierra Valles de Sadacia'],
    },
    'es-vera-de-estenas': {
        'year': None,
        'history': (
            'Vera de Estenas is a Spanish single-estate Vino de Pago PDO in Utiel, Valencia (EU PDO-ES-N1665, EU-protected 2019). Permitted varieties include Bobal, Tempranillo, Cabernet Sauvignon, Merlot and Chardonnay.',
            [('2019', 'Protected as an EU PDO on 11 November 2019 (PDO-ES-N1665)')],
            [EU_VERA],
        ),
        'search': ['Vera de Estenas DOP', 'Pago Vera de Estenas'],
    },
    'es-villaviciosa-de-cordoba': {
        'year': None,
        'history': (
            'Villaviciosa de Córdoba is an Andalusian white-wine PGI in the Sierra Morena north of Córdoba (EU PGI-ES-A1419, EU-protected 2009). It spans young whites and biologically aged whites matured under flor (velo de flor) from Airén, Pedro Ximénez, Palomino Fino and Verdejo.',
            [('2009', 'Protected as an EU PGI on 8 August 2009 (PGI-ES-A1419)')],
            [EU_VILL],
        ),
        'search': ['Villaviciosa de Cordoba IGP', 'Vino de la Tierra Villaviciosa de Cordoba'],
    },
    'fr-agenais': {
        'year': None,
        'history': (
            'Agenais is a southwestern French IGP covering the Lot-et-Garonne hills around Agen (EU PGI-FR-A1207, EU-protected 1983). It spans still red, rosé and white wines alongside sparkling wines and late-harvest or botrytised whites.',
            [('1983', 'Protected as an EU PGI on 9 December 1983 (PGI-FR-A1207)')],
            [EU_AGEN],
        ),
        'search': ['IGP Agenais', 'Vin de Pays de l Agenais'],
    },
    'fr-alpes-de-haute-provence': {
        'year': None,
        'history': (
            'Alpes-de-Haute-Provence is a Provençal alpine-foothill IGP covering the department of Alpes-de-Haute-Provence (EU PGI-FR-A1115, EU-protected 2009). It spans dry red, rosé and white wines grown in high-elevation Mediterranean-alpine valleys.',
            [('2009', 'Protected as an EU PGI on 1 August 2009 (PGI-FR-A1115)')],
            [EU_AHPR],
        ),
        'search': ['IGP Alpes-de-Haute-Provence', 'Vin de Pays Alpes de Haute Provence'],
    },
    'fr-alpes-maritimes': {
        'year': None,
        'history': (
            'Alpes-Maritimes is a southeastern French IGP covering the coastal and mountain vineyards of Alpes-Maritimes between Nice, Grasse and the Italian border (EU PGI-FR-A1148, EU-protected 2009). It covers still red, rosé, white and quality sparkling wines.',
            [('2009', 'Protected as an EU PGI on 1 August 2009 (PGI-FR-A1148)')],
            [EU_AMAR],
        ),
        'search': ['IGP Alpes-Maritimes', 'Vin de Pays des Alpes Maritimes'],
    },
    'fr-alpilles': {
        'year': None,
        'history': (
            'Alpilles is a Provençal IGP covering the limestone massif of the Alpilles around Saint-Rémy-de-Provence and Les Baux in Bouches-du-Rhône (EU PGI-FR-A1197, EU-protected 2008). It produces still Mediterranean red, rosé and white wines.',
            [('2008', 'Protected as an EU PGI on 12 March 2008 (PGI-FR-A1197)')],
            [EU_ALPI],
        ),
        'search': ['IGP Alpilles', 'Vin de Pays des Alpilles'],
    },
    'fr-ardeche': {
        'year': None,
        'history': (
            'Ardèche is a departmental IGP covering the Ardèche hillsides west of the Rhône river in Auvergne-Rhône-Alpes (EU PGI-FR-A1198, EU-protected 1978). It spans still red, rosé and white wines alongside quality sparkling wines.',
            [('1978', 'Protected as an EU PGI on 17 March 1978 (PGI-FR-A1198)')],
            [EU_ARDE],
        ),
        'search': ['IGP Ardeche', 'Vin de Pays de l Ardeche'],
    },
    'fr-ariege': {
        'year': None,
        'history': (
            'Ariège is a Pyrenean foothill IGP covering the department of Ariège in southern Occitanie (EU PGI-FR-A1109, EU-protected 2004). It spans still red, rosé and white wines as well as late-harvest wines from overripe grapes.',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-FR-A1109)')],
            [EU_ARIE],
        ),
        'search': ['IGP Ariege', 'Vin de Pays de l Ariege'],
    },
    'fr-atlantique': {
        'year': None,
        'history': (
            'Atlantique is a broad southwestern French coastal IGP spanning Gironde, Dordogne, Lot-et-Garonne and the Charentes (EU PGI-FR-A1365, EU-protected 2011). It covers still maritime-influenced red, rosé and white wines.',
            [('2011', 'Protected as an EU PGI on 21 December 2011 (PGI-FR-A1365)')],
            [EU_ATLA],
        ),
        'search': ['IGP Atlantique', 'Vin de Pays Atlantique'],
    },
    'fr-aude': {
        'year': None,
        'history': (
            'Aude is a Languedoc departmental IGP covering the Aude department between Carcassonne, Narbonne and Limoux (EU PGI-FR-A1215, EU-protected 1978). It spans Mediterranean still red, rosé and white wines.',
            [('1978', 'Protected as an EU PGI on 17 March 1978 (PGI-FR-A1215)')],
            [EU_AUDE],
        ),
        'search': ['IGP Aude', 'Vin de Pays de l Aude'],
    },
    'fr-aveyron': {
        'year': None,
        'history': (
            'Aveyron is a southwestern French upland IGP covering the Aveyron department on the southern edge of the Massif Central (EU PGI-FR-A1149, EU-protected 1978). It produces still red, rosé and white wines featuring Fer Servadou, Duras, Cabernet Sauvignon, Chenin and Chardonnay.',
            [('1978', 'Protected as an EU PGI on 17 March 1978 (PGI-FR-A1149)')],
            [EU_AVEY],
        ),
        'search': ['IGP Aveyron', 'Vin de Pays de l Aveyron'],
    },
    'fr-calvados': {
        'year': None,
        'history': (
            'Calvados is a northern French IGP for grape wines grown in the Calvados department of Normandy (EU PGI-FR-A1222, EU-protected 2004). Distinct from the apple brandy AOC, it covers still red, rosé, gris and white wines.',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-FR-A1222)')],
            [EU_CALV],
        ),
        'search': ['IGP Calvados', 'Vin de Pays du Calvados'],
    },
    'fr-cevennes': {
        'year': None,
        'history': (
            'Cévennes is a Languedoc-foothill IGP covering the Cévennes slopes of Gard department (EU PGI-FR-A1151, EU-protected 2004). It spans still red, rosé and white wines alongside quality sparkling and late-harvest styles.',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-FR-A1151)')],
            [EU_CEVE],
        ),
        'search': ['IGP Cevennes', 'Vin de Pays des Cevennes'],
    },
    'fr-charentais': {
        'year': None,
        'history': (
            'Charentais is a western French maritime IGP covering Charente and Charente-Maritime around Cognac and the Atlantic islands (EU PGI-FR-A1196, EU-protected 1983). It covers still red, rosé, white and primeur wines.',
            [('1983', 'Protected as an EU PGI on 9 December 1983 (PGI-FR-A1196)')],
            [EU_CHAR],
        ),
        'search': ['IGP Charentais', 'Vin de Pays Charentais'],
    },
    'fr-collines-rhodaniennes': {
        'year': None,
        'history': (
            'Collines Rhodaniennes is a northern Rhône valley IGP spanning hillsides from Lyon to Valence across Rhône, Loire, Isère, Ardèche and Drôme (EU PGI-FR-A1125, EU-protected 1983). It covers still red, rosé, white and sparkling wines including Viognier and northern Rhône varieties.',
            [('1983', 'Protected as an EU PGI on 9 December 1983 (PGI-FR-A1125)')],
            [EU_CRHO],
        ),
        'search': ['IGP Collines Rhodaniennes', 'Vin de Pays des Collines Rhodaniennes'],
    },
    'fr-comte-tolosan': {
        'year': None,
        'history': (
            'Comté Tolosan is the regional southwestern French IGP spanning twelve departments across Occitanie and Nouvelle-Aquitaine around Toulouse (EU PGI-FR-A1231, EU-protected 1983). It spans still red, rosé and white wines, quality sparkling wines and late-harvest styles.',
            [('1983', 'Protected as an EU PGI on 9 December 1983 (PGI-FR-A1231)')],
            [EU_CTOL],
        ),
        'search': ['IGP Comte Tolosan', 'Vin de Pays du Comte Tolosan'],
    },
    'fr-comtes-rhodaniens': {
        'year': None,
        'history': (
            'Comtés Rhodaniens is the broad regional Rhône–Alpine IGP spanning departments from Ain and Savoie down to Ardèche and Drôme (EU PGI-FR-A1230, EU-protected 2004). It covers still red, rosé, white and quality sparkling wines.',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-FR-A1230)')],
            [EU_CRHS],
        ),
        'search': ['IGP Comtes Rhodaniens', 'Vin de Pays des Comtes Rhodaniens'],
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
    for rid, x in G85.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in G85.items():
        apply(rid, x)
    search_names()
    print(len(G85), 'regions')
