"""Twelfth List — Group 83 (EU III: DK 1 + ES 24 = 25 data/wines regions -> 1,585 curated).

Adds official EU eAmbrosia history, key_dates and search aliases for 25 European
PDO/PGI regions (Denmark 1, Spain 24). Safe to run again.
"""
import json
from pathlib import Path
import batch11_spain_italy as b11

ROOT = Path(__file__).resolve().parents[2]
ACC = '2026-12-28'
EU_URL = 'https://ec.europa.eu/agriculture/eambrosia/geographical-indications-register/'
EU_PUB = 'European Commission, DG AGRI (eAmbrosia)'


def eu(title):
    return {'url': EU_URL, 'title': title, 'publisher': EU_PUB, 'accessed': ACC, 'tier': 'official'}


EU_SJAE = eu('Sjælland (PGI-DK-A1245, EU eAmbrosia register)')
EU_3RIB = eu('3 Riberas (PGI-ES-A0128, EU eAmbrosia register)')
EU_ABAD = eu('Abadía Retuerta (PDO-ES-02481, EU eAmbrosia register)')
EU_ALTI = eu('Altiplano de Sierra Nevada (PGI-ES-A1402, EU eAmbrosia register)')
EU_BAIL = eu('Bailén (PGI-ES-A1404, EU eAmbrosia register)')
EU_BAJO = eu('Bajo Aragón (PGI-ES-A1362, EU eAmbrosia register)')
EU_BARB = eu('Barbanza e Iria (PGI-ES-A1255, EU eAmbrosia register)')
EU_BETA = eu('Betanzos (PGI-ES-A1257, EU eAmbrosia register)')
EU_BOLA = eu('Bolandin (PDO-ES-N1876, EU eAmbrosia register)')
EU_CADI = eu('Cádiz (PGI-ES-A1405, EU eAmbrosia register)')
EU_CALA = eu('Campo de Calatrava (PDO-ES-02870, EU eAmbrosia register)')
EU_CART = eu('Campo de Cartagena (PGI-ES-A0607, EU eAmbrosia register)')
EU_CAST = eu('Castelló (PGI-ES-A1173, EU eAmbrosia register)')
EU_CLM  = eu('Castilla (PGI-ES-A0059, EU eAmbrosia register)')
EU_CYL  = eu('Castilla y León (PGI-ES-A0948, EU eAmbrosia register)')
EU_CERC = eu('Cercado de la Huerta Nueva (PDO-ES-N1875, EU eAmbrosia register)')
EU_CHOZ = eu('Chozas Carrascal (PDO-ES-N1637, EU eAmbrosia register)')
EU_CORD = eu('Córdoba (PGI-ES-A1406, EU eAmbrosia register)')
EU_CANT = eu('Costa de Cantabria (PGI-ES-A0129, EU eAmbrosia register)')
EU_GUAD = eu('Cumbres del Guadalfeo (PGI-ES-A1407, EU eAmbrosia register)')
EU_DEHE = eu('Dehesa Peñalba (PDO-ES-02592, EU eAmbrosia register)')
EU_ALME = eu('Desierto de Almería (PGI-ES-A1408, EU eAmbrosia register)')
EU_VICA = eu('El Vicario (PDO-ES-N1634, EU eAmbrosia register)')
EU_EXTR = eu('Extremadura (PGI-ES-A1300, EU eAmbrosia register)')
EU_FORM = eu('Formentera (PGI-ES-A0875, EU eAmbrosia register)')


G83 = {
    'dk-sjaelland': {
        'year': None,
        'history': (
            'Sjælland (Zealand) is a Danish PGI covering the island of Zealand and surrounding islands in eastern Denmark (EU PGI-DK-A1245, EU-protected 2011). It produces crisp cool-climate still white, rosé, red and sparkling wines from early-ripening varieties.',
            [('2011', 'Protected as an EU PGI on 21 December 2011 (PGI-DK-A1245)')],
            [EU_SJAE],
        ),
        'search': ['Sjaelland PGI', 'Zealand Denmark wine'],
    },
    'es-3-riberas': {
        'year': None,
        'history': (
            '3 Riberas (Vino de la Tierra 3 Riberas) is a Spanish PGI covering the Ebro, Ega and Aragón river valleys of Navarra (EU PGI-ES-A0128, EU-protected 2009). It spans still white, rosé, young red and oak-aged Roble wines.',
            [('2009', 'Protected as an EU PGI on 1 August 2009 (PGI-ES-A0128)')],
            [EU_3RIB],
        ),
        'search': ['3 Riberas IGP', 'Tres Riberas Navarra'],
    },
    'es-abadia-retuerta': {
        'year': None,
        'history': (
            'Abadía Retuerta is a Spanish single-estate Vino de Pago PDO along the Duero river in Sardón de Duero, Valladolid, Castilla y León (EU PDO-ES-02481, EU-protected 2022).',
            [('2022', 'Protected as an EU PDO on 31 May 2022 (PDO-ES-02481)')],
            [EU_ABAD],
        ),
        'search': ['Abadia Retuerta DOP', 'Abadia Retuerta Vino de Pago'],
    },
    'es-altiplano-de-sierra-nevada': {
        'year': None,
        'history': (
            'Altiplano de Sierra Nevada is a high-altitude Andalusian PGI in northern Granada province (EU PGI-ES-A1402, EU-protected 2009). It spans dry white, rosé and red wines from continental high-plain vineyards.',
            [('2009', 'Protected as an EU PGI on 1 August 2009 (PGI-ES-A1402)')],
            [EU_ALTI],
        ),
        'search': ['Altiplano de Sierra Nevada IGP', 'Vino de la Tierra Altiplano de Sierra Nevada'],
    },
    'es-bailen': {
        'year': None,
        'history': (
            'Bailén is an Andalusian PGI in Jaén province in northern Andalusia (EU PGI-ES-A1404, EU-protected 2004). It covers white, rosé, red and traditional red wines anchored by the local Molinera grape.',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-ES-A1404)')],
            [EU_BAIL],
        ),
        'search': ['Bailen IGP', 'Vino de la Tierra de Bailen'],
    },
    'es-bajo-aragon': {
        'year': None,
        'history': (
            'Bajo Aragón is an Aragonese PGI covering the lower Aragón basin across Teruel and Zaragoza provinces (EU PGI-ES-A1362, EU-protected 1999). It spans young and aged whites, rosés and reds led by Garnacha Tinta, Tempranillo and Macabeo.',
            [('1999', 'Protected as an EU PGI on 19 February 1999 (PGI-ES-A1362)')],
            [EU_BAJO],
        ),
        'search': ['Bajo Aragon IGP', 'Vino de la Tierra Bajo Aragon'],
    },
    'es-barbanza-e-iria': {
        'year': None,
        'history': (
            'Barbanza e Iria is a Galician coastal PGI on the Barbanza peninsula and Ría de Arousa shore in A Coruña and Pontevedra (EU PGI-ES-A1255, EU-protected 2008). It produces Atlantic-cooled white, red and varietal wines led by Albariño.',
            [('2008', 'Protected as an EU PGI on 12 March 2008 (PGI-ES-A1255)')],
            [EU_BARB],
        ),
        'search': ['Barbanza e Iria IGP', 'Vino de la Tierra Barbanza e Iria'],
    },
    'es-betanzos': {
        'year': None,
        'history': (
            'Betanzos is a northern Galician PGI around the Betanzos estuary in A Coruña province (EU PGI-ES-A1257, EU-protected 2004). It makes crisp Atlantic whites and light reds from indigenous varieties including Branco Lexítimo (Albarín Blanco), Godello, Mencía, Brancellao and Merenzao.',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-ES-A1257)')],
            [EU_BETA],
        ),
        'search': ['Betanzos IGP', 'Vino de la Tierra de Betanzos'],
    },
    'es-bolandin': {
        'year': None,
        'history': (
            'Bolandin (Pago de Bolandín) is a Spanish single-estate Vino de Pago PDO in Ablitas in southern Navarra (EU PDO-ES-N1876, EU-protected 2022).',
            [('2022', 'Protected as an EU PDO on 31 May 2022 (PDO-ES-N1876)')],
            [EU_BOLA],
        ),
        'search': ['Bolandin DOP', 'Pago de Bolandin'],
    },
    'es-cadiz': {
        'year': None,
        'history': (
            'Cádiz (Vino de la Tierra de Cádiz) is a southwestern Andalusian PGI covering Cádiz province (EU PGI-ES-A1405, EU-protected 1999). Distinct from fortified Sherry, it spans unfortified still white, aged white, rosé and young red wines.',
            [('1999', 'Protected as an EU PGI on 19 February 1999 (PGI-ES-A1405)')],
            [EU_CADI],
        ),
        'search': ['Cadiz IGP', 'Vino de la Tierra de Cadiz'],
    },
    'es-campo-de-calatrava': {
        'year': None,
        'history': (
            'Campo de Calatrava is a Spanish PDO covering volcanic-soil vineyards in Ciudad Real province, Castilla-La Mancha (EU PDO-ES-02870, EU-protected 2024).',
            [('2024', 'Protected as an EU PDO on 21 February 2024 (PDO-ES-02870)')],
            [EU_CALA],
        ),
        'search': ['Campo de Calatrava DOP', 'Campo de Calatrava Ciudad Real'],
    },
    'es-campo-de-cartagena': {
        'year': None,
        'history': (
            'Campo de Cartagena is a Mediterranean PGI in coastal Murcia in southeastern Spain (EU PGI-ES-A0607, EU-protected 1999). It spans dry white, rosé and red wines anchored by Monastrell, Merseguera, Macabeo and Garnacha Tinta.',
            [('1999', 'Protected as an EU PGI on 19 February 1999 (PGI-ES-A0607)')],
            [EU_CART],
        ),
        'search': ['Campo de Cartagena IGP', 'Vino de la Tierra Campo de Cartagena'],
    },
    'es-castello': {
        'year': None,
        'history': (
            'Castelló is a Valencian Mediterranean PGI covering Castellón province in eastern Spain (EU PGI-ES-A1173, EU-protected 2004). It spans still red, white, rosé, quality sparkling, liqueur and overripe-grape wines.',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-ES-A1173)')],
            [EU_CAST],
        ),
        'search': ['Castello IGP', 'Vino de la Tierra de Castello'],
    },
    'es-castilla': {
        'year': None,
        'history': (
            'Castilla (Vino de la Tierra de Castilla) is the broad regional PGI covering Castilla-La Mancha on Spain’s central Meseta (EU PGI-ES-A0059, EU-protected 2004). It encompasses still white, rosé and red wines as well as semi-sparkling and sparkling styles.',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-ES-A0059)')],
            [EU_CLM],
        ),
        'search': ['Castilla IGP', 'Vino de la Tierra de Castilla'],
    },
    'es-castilla-y-leon': {
        'year': None,
        'history': (
            'Castilla y León (Vino de la Tierra de Castilla y León) is the regional PGI covering the Duero plateau and surrounding provinces of Castilla y León in northwestern Spain (EU PGI-ES-A0948, EU-protected 2004).',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-ES-A0948)')],
            [EU_CYL],
        ),
        'search': ['Castilla y Leon IGP', 'Vino de la Tierra de Castilla y Leon'],
    },
    'es-cercado-de-la-huerta-nueva': {
        'year': None,
        'history': (
            'Cercado de la Huerta Nueva is a Spanish single-estate PDO application recorded on the EU eAmbrosia register (EU PDO-ES-N1875, status: applied).',
            [('EU PDO', 'Spanish PDO application recorded on EU eAmbrosia (PDO-ES-N1875)')],
            [EU_CERC],
        ),
        'search': ['Cercado de la Huerta Nueva DOP', 'Cercado de la Huerta Nueva Pago'],
    },
    'es-chozas-carrascal': {
        'year': None,
        'history': (
            'Chozas Carrascal is a Spanish single-estate Vino de Pago PDO in San Antonio de Requena, Valencia (EU PDO-ES-N1637, EU-protected 2020). Its permitted varieties include Bobal, Garnacha Tinta, Cabernet Sauvignon, Cabernet Franc, Merlot and Chardonnay.',
            [('2020', 'Protected as an EU PDO on 11 May 2020 (PDO-ES-N1637)')],
            [EU_CHOZ],
        ),
        'search': ['Chozas Carrascal DOP', 'Pago Chozas Carrascal'],
    },
    'es-cordoba': {
        'year': None,
        'history': (
            'Córdoba (Vino de la Tierra de Córdoba) is an Andalusian PGI covering Córdoba province (EU PGI-ES-A1406, EU-protected 2006). It covers rosé as well as young and aged red wines from Tempranillo, Cabernet Sauvignon, Syrah and Merlot.',
            [('2006', 'Protected as an EU PGI on 26 January 2006 (PGI-ES-A1406)')],
            [EU_CORD],
        ),
        'search': ['Cordoba IGP', 'Vino de la Tierra de Cordoba'],
    },
    'es-costa-de-cantabria': {
        'year': None,
        'history': (
            'Costa de Cantabria is a northern Spanish Atlantic PGI covering the coastal strip of Cantabria (EU PGI-ES-A0129, EU-protected 2006). It makes crisp coastal whites and light reds from Albariño, Hondarrabi Zuri, Godello, Riesling and Gewürztraminer.',
            [('2006', 'Protected as an EU PGI on 26 January 2006 (PGI-ES-A0129)')],
            [EU_CANT],
        ),
        'search': ['Costa de Cantabria IGP', 'Vino de la Tierra Costa de Cantabria'],
    },
    'es-cumbres-del-guadalfeo': {
        'year': None,
        'history': (
            'Cumbres del Guadalfeo is a mountain Andalusian PGI in the Alpujarras of Granada province (EU PGI-ES-A1407, EU-protected 2009). It spans high-elevation white, rosé and red wines including Vijariego Blanco, Tempranillo, Cabernet Sauvignon and Syrah.',
            [('2009', 'Protected as an EU PGI on 1 August 2009 (PGI-ES-A1407)')],
            [EU_GUAD],
        ),
        'search': ['Cumbres del Guadalfeo IGP', 'Vino de la Tierra Cumbres del Guadalfeo'],
    },
    'es-dehesa-penalba': {
        'year': None,
        'history': (
            'Dehesa Peñalba is a Spanish single-estate Vino de Pago PDO in Villabáñez, Valladolid, Castilla y León (EU PDO-ES-02592, EU-protected 2022). Its permitted red varieties are Tempranillo, Cabernet Sauvignon, Merlot and Syrah.',
            [('2022', 'Protected as an EU PDO on 28 February 2022 (PDO-ES-02592)')],
            [EU_DEHE],
        ),
        'search': ['Dehesa Penalba DOP', 'Pago Dehesa Penalba'],
    },
    'es-desierto-de-almeria': {
        'year': None,
        'history': (
            'Desierto de Almería is an arid southeastern Andalusian PGI around Tabernas in Almería province (EU PGI-ES-A1408, EU-protected 2004). It spans dry white, rosé and red wines from Tempranillo, Cabernet Sauvignon, Sauvignon Blanc and Moscatel.',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-ES-A1408)')],
            [EU_ALME],
        ),
        'search': ['Desierto de Almeria IGP', 'Vino de la Tierra Desierto de Almeria'],
    },
    'es-el-vicario': {
        'year': None,
        'history': (
            'El Vicario (Pago del Vicario) is a Spanish single-estate Vino de Pago PDO in Ciudad Real, Castilla-La Mancha (EU PDO-ES-N1634, EU-protected 2019). Its permitted varieties include Tempranillo, Garnacha Tinta, Graciano, Cabernet Sauvignon, Merlot, Chardonnay and Sauvignon Blanc.',
            [('2019', 'Protected as an EU PDO on 6 August 2019 (PDO-ES-N1634)')],
            [EU_VICA],
        ),
        'search': ['El Vicario DOP', 'Pago del Vicario'],
    },
    'es-extremadura': {
        'year': None,
        'history': (
            'Extremadura (Vino de la Tierra de Extremadura) is the regional PGI covering Badajoz and Cáceres provinces in western Spain (EU PGI-ES-A1300, EU-protected 2004). It spans still white, rosé and red wines as well as semi-sparkling and quality sparkling wines.',
            [('2004', 'Protected as an EU PGI on 16 April 2004 (PGI-ES-A1300)')],
            [EU_EXTR],
        ),
        'search': ['Extremadura IGP', 'Vino de la Tierra de Extremadura'],
    },
    'es-formentera': {
        'year': None,
        'history': (
            'Formentera is a Balearic Island PGI covering the Mediterranean island of Formentera south of Ibiza (EU PGI-ES-A0875, EU-protected 2006). It produces dry white, rosé and red island wines led by Monastrell and Moll (Prensal Blanc).',
            [('2006', 'Protected as an EU PGI on 26 January 2006 (PGI-ES-A0875)')],
            [EU_FORM],
        ),
        'search': ['Formentera IGP', 'Vino de la Tierra de Formentera'],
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
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1) + '\n', 'utf8')


def search_names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, x in G83.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in G83.items():
        apply(rid, x)
    search_names()
    print(len(G83), 'regions')
