"""Twelfth List — Group 84 (EU IV: ES 25 data/wines regions -> 1,610 curated).

Adds official EU eAmbrosia history, key_dates and search aliases for 25 Spanish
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


EU_IBIZ = eu('Ibiza (PGI-ES-A0110, EU eAmbrosia register)')
EU_IBAL = eu('Illes Balears (PGI-ES-A0947, EU eAmbrosia register)')
EU_MENO = eu('Isla de Menorca (PGI-ES-A0870, EU eAmbrosia register)')
EU_JARA = eu('La Jaraba (PDO-ES-01895, EU eAmbrosia register)')
EU_GENI = eu('Laderas del Genil (PGI-ES-A1409, EU eAmbrosia register)')
EU_LAUJ = eu('Laujar-Alpujarra (PGI-ES-A1410, EU eAmbrosia register)')
EU_LIEB = eu('Liébana (PGI-ES-A0130, EU eAmbrosia register)')
EU_CERR = eu('Los Cerrillos (PDO-ES-02228, EU eAmbrosia register)')
EU_PALA = eu('Los Palacios (PGI-ES-A1411, EU eAmbrosia register)')
EU_MALL = eu('Mallorca (PGI-ES-A0960, EU eAmbrosia register)')
EU_MURC = eu('Murcia (PGI-ES-A0608, EU eAmbrosia register)')
EU_NALM = eu('Norte de Almería (PGI-ES-A1412, EU eAmbrosia register)')
EU_MORR = eu('Ribeiras do Morrazo (PGI-ES-02238, EU eAmbrosia register)')
EU_ANDA = eu('Ribera del Andarax (PGI-ES-A1414, EU eAmbrosia register)')
EU_GALL = eu('Ribera del Gállego - Cinco Villas (PGI-ES-A0245, EU eAmbrosia register)')
EU_JILO = eu('Ribera del Jiloca (PGI-ES-A0244, EU eAmbrosia register)')
EU_QUEI = eu('Ribera del Queiles (PGI-ES-A0083, EU eAmbrosia register)')
EU_RNEG = eu('Río Negro (PDO-ES-03003, EU eAmbrosia register)')
EU_ROSA = eu('Rosalejo (PDO-ES-02880, EU eAmbrosia register)')
EU_TRAM = eu('Serra de Tramuntana-Costa Nord (PGI-ES-A0103, EU eAmbrosia register)')
EU_SNSE = eu('Sierra Norte de Sevilla (PGI-ES-A1415, EU eAmbrosia register)')
EU_SSJA = eu('Sierra Sur de Jaén (PGI-ES-A1416, EU eAmbrosia register)')
EU_ESTF = eu('Sierras de Las Estancias y Los Filabres (PGI-ES-A1417, EU eAmbrosia register)')
EU_NAVI = eu('Terras do Navia (PGI-ES-02787, EU eAmbrosia register)')
EU_THAR = eu('Tharsys (PDO-ES-02980, EU eAmbrosia register)')


G84 = {
    'es-ibiza': {
        'year': None,
        'history': (
            'Ibiza (Vi de la Terra d’Eivissa) is a Balearic Island PGI covering the Mediterranean island of Ibiza (EU PGI-ES-A0110, EU-protected 2004). It spans dry red, rosé and white wines anchored by Monastrell and Macabeo.',
            [('2004', 'Protected as an EU PGI on 29 June 2004 (PGI-ES-A0110)')],
            [EU_IBIZ],
        ),
        'search': ['Ibiza IGP', 'Vi de la Terra Eivissa'],
    },
    'es-illes-balears': {
        'year': None,
        'history': (
            'Illes Balears (Vi de la Terra Illes Balears) is the archipelago-wide PGI covering Mallorca, Menorca, Ibiza and Formentera (EU PGI-ES-A0947, EU-protected 2004). It spans dry white, rosé and red island wines led by Manto Negro, Callet and Moll.',
            [('2004', 'Protected as an EU PGI on 29 June 2004 (PGI-ES-A0947)')],
            [EU_IBAL],
        ),
        'search': ['Illes Balears IGP', 'Vi de la Terra Illes Balears'],
    },
    'es-isla-de-menorca': {
        'year': None,
        'history': (
            'Isla de Menorca (Vi de la Terra Illa de Menorca) is a Balearic Island PGI covering Menorca (EU PGI-ES-A0870, EU-protected 2004). It spans coastal Mediterranean red, rosé and white wines from Monastrell, Tempranillo, Syrah, Parellada and Moscatel.',
            [('2004', 'Protected as an EU PGI on 29 June 2004 (PGI-ES-A0870)')],
            [EU_MENO],
        ),
        'search': ['Isla de Menorca IGP', 'Vi de la Terra Illa de Menorca'],
    },
    'es-la-jaraba': {
        'year': None,
        'history': (
            'La Jaraba (Pago de La Jaraba) is a Spanish single-estate Vino de Pago PDO in Villarrobledo, Albacete, Castilla-La Mancha (EU PDO-ES-01895, EU-protected 2019). Permitted varieties include Tempranillo, Graciano, Cabernet Sauvignon, Merlot and Sauvignon Blanc.',
            [('2019', 'Protected as an EU PDO on 12 June 2019 (PDO-ES-01895)')],
            [EU_JARA],
        ),
        'search': ['La Jaraba DOP', 'Pago de La Jaraba'],
    },
    'es-laderas-del-genil': {
        'year': None,
        'history': (
            'Laderas del Genil is an Andalusian PGI covering hillsides along the Genil river valley in Granada province (EU PGI-ES-A1409, EU-protected 2009). It produces dry white, rosé and red wines from Vijiriego, Baladí Verdejo, Viognier, Albariño and Cabernet Sauvignon.',
            [('2009', 'Protected as an EU PGI on 1 August 2009 (PGI-ES-A1409)')],
            [EU_GENI],
        ),
        'search': ['Laderas del Genil IGP', 'Vino de la Tierra Laderas del Genil'],
    },
    'es-laujar-alpujarra': {
        'year': None,
        'history': (
            'Laujar-Alpujarra is a mountain Andalusian PGI in the eastern Alpujarras of Almería province (EU PGI-ES-A1410, EU-protected 2004). It spans high-altitude whites, rosés, young reds and aged reds from Vijariego Blanco, Jaén Blanco, Tempranillo and Cabernet Sauvignon.',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-ES-A1410)')],
            [EU_LAUJ],
        ),
        'search': ['Laujar-Alpujarra IGP', 'Vino de la Tierra Laujar Alpujarra'],
    },
    'es-liebana': {
        'year': None,
        'history': (
            'Liébana is a northern Spanish mountain-valley PGI nestled below the Picos de Europa in western Cantabria (EU PGI-ES-A0130, EU-protected 2006). It produces dry white and red wines from Mencía, Tempranillo, Garnacha Tinta, Graciano and Cabernet Sauvignon.',
            [('2006', 'Protected as an EU PGI on 26 January 2006 (PGI-ES-A0130)')],
            [EU_LIEB],
        ),
        'search': ['Liebana IGP', 'Vino de la Tierra de Liebana'],
    },
    'es-los-cerrillos': {
        'year': None,
        'history': (
            'Los Cerrillos (Pago Los Cerrillos) is a Spanish single-estate Vino de Pago PDO in Argamasilla de Alba, Ciudad Real, Castilla-La Mancha (EU PDO-ES-02228, EU-protected 2019). Its permitted varieties include Tempranillo, Cabernet Sauvignon, Merlot, Syrah, Petit Verdot and Chardonnay.',
            [('2019', 'Protected as an EU PDO on 12 June 2019 (PDO-ES-02228)')],
            [EU_CERR],
        ),
        'search': ['Los Cerrillos DOP', 'Pago Los Cerrillos'],
    },
    'es-los-palacios': {
        'year': None,
        'history': (
            'Los Palacios is an Andalusian white-wine PGI around Los Palacios y Villafranca in southern Seville province (EU PGI-ES-A1411, EU-protected 2004). It covers young and aged dry white wines anchored by Airén.',
            [('2004', 'Protected as an EU PGI on 29 June 2004 (PGI-ES-A1411)')],
            [EU_PALA],
        ),
        'search': ['Los Palacios IGP', 'Vino de la Tierra de Los Palacios'],
    },
    'es-mallorca': {
        'year': None,
        'history': (
            'Mallorca (Vi de la Terra Mallorca) is the island-wide Balearic PGI covering Mallorca (EU PGI-ES-A0960, EU-protected 1999). It spans Mediterranean dry white, rosé and red wines led by native Manto Negro and Callet.',
            [('1999', 'Protected as an EU PGI on 19 February 1999 (PGI-ES-A0960)')],
            [EU_MALL],
        ),
        'search': ['Mallorca IGP', 'Vi de la Terra Mallorca'],
    },
    'es-murcia': {
        'year': None,
        'history': (
            'Murcia (Vino de la Tierra de Murcia) is the regional PGI covering the Region of Murcia in southeastern Spain (EU PGI-ES-A0608, EU-protected 2009). It spans still white, rosé and red wines alongside liqueur wine and semi-sparkling Vino de Aguja.',
            [('2009', 'Protected as an EU PGI on 1 August 2009 (PGI-ES-A0608)')],
            [EU_MURC],
        ),
        'search': ['Murcia IGP', 'Vino de la Tierra de Murcia'],
    },
    'es-norte-de-almeria': {
        'year': None,
        'history': (
            'Norte de Almería is a high-altitude southeastern Andalusian PGI in northern Almería province (EU PGI-ES-A1412, EU-protected 2009). It spans dry white, rosé, young red and aged red wines.',
            [('2009', 'Protected as an EU PGI on 8 August 2009 (PGI-ES-A1412)')],
            [EU_NALM],
        ),
        'search': ['Norte de Almeria IGP', 'Vino de la Tierra Norte de Almeria'],
    },
    'es-ribeiras-do-morrazo': {
        'year': None,
        'history': (
            'Ribeiras do Morrazo is a Galician coastal PGI covering the Morrazo peninsula between the Ría de Vigo and Ría de Pontevedra in Pontevedra province (EU PGI-ES-02238, EU-protected 2018).',
            [('2018', 'Protected as an EU PGI on 10 January 2018 (PGI-ES-02238)')],
            [EU_MORR],
        ),
        'search': ['Ribeiras do Morrazo IGP', 'Vino de la Tierra Ribeiras do Morrazo'],
    },
    'es-ribera-del-andarax': {
        'year': None,
        'history': (
            'Ribera del Andarax is an Andalusian PGI along the Andarax river valley in Almería province (EU PGI-ES-A1414, EU-protected 2004). It spans dry white, rosé, young red and aged red wines.',
            [('2004', 'Protected as an EU PGI on 29 June 2004 (PGI-ES-A1414)')],
            [EU_ANDA],
        ),
        'search': ['Ribera del Andarax IGP', 'Vino de la Tierra Ribera del Andarax'],
    },
    'es-ribera-del-gallego-cinco-villas': {
        'year': None,
        'history': (
            'Ribera del Gállego - Cinco Villas is an Aragonese PGI in northern Zaragoza and Huesca provinces (EU PGI-ES-A0245, EU-protected 2004). It covers dry white, rosé and red wines from Garnacha, Tempranillo, Macabeo and Cabernet Sauvignon.',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-ES-A0245)')],
            [EU_GALL],
        ),
        'search': ['Ribera del Gallego IGP', 'Cinco Villas Aragon wine'],
    },
    'es-ribera-del-jiloca': {
        'year': None,
        'history': (
            'Ribera del Jiloca is an Aragonese high-altitude PGI along the Jiloca river valley in Teruel and Zaragoza provinces (EU PGI-ES-A0244, EU-protected 2006). It spans white, rosé and red wines including local Moristel, Monastrell, Tempranillo and Mazuela.',
            [('2006', 'Protected as an EU PGI on 26 January 2006 (PGI-ES-A0244)')],
            [EU_JILO],
        ),
        'search': ['Ribera del Jiloca IGP', 'Vino de la Tierra Ribera del Jiloca'],
    },
    'es-ribera-del-queiles': {
        'year': None,
        'history': (
            'Ribera del Queiles is a cross-border red-wine PGI straddling southern Navarra and northwestern Aragón along the Queiles river (EU PGI-ES-A0083, EU-protected 2004). It is dedicated to dry red wines from Tempranillo, Garnacha Tinta and Cabernet Sauvignon.',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-ES-A0083)')],
            [EU_QUEI],
        ),
        'search': ['Ribera del Queiles IGP', 'Vino de la Tierra Ribera del Queiles'],
    },
    'es-rio-negro': {
        'year': None,
        'history': (
            'Río Negro (Finca Río Negro) is a Spanish high-altitude single-estate Vino de Pago PDO in Cogolludo, Guadalajara, Castilla-La Mancha (EU PDO-ES-03003, EU-protected 2025).',
            [('2025', 'Protected as an EU PDO on 20 March 2025 (PDO-ES-03003)')],
            [EU_RNEG],
        ),
        'search': ['Rio Negro DOP', 'Finca Rio Negro Vino de Pago'],
    },
    'es-rosalejo': {
        'year': None,
        'history': (
            'Rosalejo (Pago de Rosalejo) is a Spanish single-estate Vino de Pago PDO in Castilla-La Mancha (EU PDO-ES-02880, EU-protected 2024).',
            [('2024', 'Protected as an EU PDO on 22 March 2024 (PDO-ES-02880)')],
            [EU_ROSA],
        ),
        'search': ['Rosalejo DOP', 'Pago de Rosalejo'],
    },
    'es-serra-de-tramuntana-costa-nord': {
        'year': None,
        'history': (
            'Serra de Tramuntana-Costa Nord is a terraced coastal-mountain Balearic PGI on northern Mallorca (EU PGI-ES-A0103, EU-protected 2004). It spans dry white, red and rosé wines led by Malvasía Aromática, Moll, Manto Negro and Callet.',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-ES-A0103)')],
            [EU_TRAM],
        ),
        'search': ['Serra de Tramuntana IGP', 'Tramuntana Costa Nord Mallorca'],
    },
    'es-sierra-norte-de-sevilla': {
        'year': None,
        'history': (
            'Sierra Norte de Sevilla is a mountain Andalusian PGI in the Sierra Morena uplands north of Seville (EU PGI-ES-A1415, EU-protected 2006). It spans white, rosé and red wines from Tempranillo, Cabernet Sauvignon, Syrah, Viognier and Sauvignon Blanc.',
            [('2006', 'Protected as an EU PGI on 26 January 2006 (PGI-ES-A1415)')],
            [EU_SNSE],
        ),
        'search': ['Sierra Norte de Sevilla IGP', 'Vino de la Tierra Sierra Norte de Sevilla'],
    },
    'es-sierra-sur-de-jaen': {
        'year': None,
        'history': (
            'Sierra Sur de Jaén is a mountain Andalusian PGI in southern Jaén province (EU PGI-ES-A1416, EU-protected 2004). It covers white, rosé and clarete wines alongside young and aged reds from Tempranillo, Garnacha Tinta, Syrah and Pinot Noir.',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-ES-A1416)')],
            [EU_SSJA],
        ),
        'search': ['Sierra Sur de Jaen IGP', 'Vino de la Tierra Sierra Sur de Jaen'],
    },
    'es-sierras-de-las-estancias-y-los-filabres': {
        'year': None,
        'history': (
            'Sierras de Las Estancias y Los Filabres is a mountain Andalusian PGI in central-northern Almería province (EU PGI-ES-A1417, EU-protected 2009). It spans dry white, rosé and red wines from Tempranillo, Monastrell, Cabernet Sauvignon and Syrah.',
            [('2009', 'Protected as an EU PGI on 1 August 2009 (PGI-ES-A1417)')],
            [EU_ESTF],
        ),
        'search': ['Sierras de Las Estancias IGP', 'Los Filabres Almeria wine'],
    },
    'es-terras-do-navia': {
        'year': None,
        'history': (
            'Terras do Navia is a Galician mountain-valley PGI along the Navia river in eastern Lugo province (EU PGI-ES-02787, EU-protected 2023).',
            [('2023', 'Protected as an EU PGI on 15 February 2023 (PGI-ES-02787)')],
            [EU_NAVI],
        ),
        'search': ['Terras do Navia IGP', 'Vino de la Tierra Terras do Navia'],
    },
    'es-tharsys': {
        'year': None,
        'history': (
            'Tharsys (Pago de Tharsys) is a Spanish single-estate Vino de Pago PDO in Requena, Valencia (EU PDO-ES-02980, EU-protected 2025).',
            [('2025', 'Protected as an EU PDO on 2 October 2025 (PDO-ES-02980)')],
            [EU_THAR],
        ),
        'search': ['Tharsys DOP', 'Pago de Tharsys'],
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
    for rid, x in G84.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in G84.items():
        apply(rid, x)
    search_names()
    print(len(G84), 'regions')
