"""Tier 10, tenth list (Non-Italy EU 186), group 55 (27 Dec 2026): seventeen Spanish DO & Vino de Pago appellations (928 curated total).

Run after t9_fr_g54.py, before build_curated.py. Safe to run again: every value is set, not appended.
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

EU_ABO = EAMB('PDO-ES-A0975', 'Abona')
EU_AYL = EAMB('PDO-ES-A1522', 'Aylés')
EU_CAL = EAMB('PDO-ES-A0056', 'Calzadilla')
EU_CDG = EAMB('PDO-ES-A0055', 'Campo de La Guardia')
EU_CDB = EAMB('PDO-ES-A0060', 'Casa del Blanco')
EU_CDH = EAMB('PDO-ES-A1485', 'Condado de Huelva')
EU_DDC = EAMB('PDO-ES-A0054', 'Dehesa del Carrizal')
EU_DDV = EAMB('PDO-ES-A0052', 'Dominio de Valdepusa')
EU_ELT = EAMB('PDO-ES-A0940', 'El Terrerazo')
EU_FEL = EAMB('PDO-ES-A0053', 'Finca Élez')
EU_GCA = EAMB('PDO-ES-A0112', 'Gran Canaria')
EU_GUI = EAMB('PDO-ES-A0058', 'Guijoso')
EU_ICA = EAMB('PDO-ES-A1511', 'Islas Canarias')
EU_LGO = EAMB('PDO-ES-A0111', 'La Gomera')
EU_LEB = EAMB('PDO-ES-A1478', 'Lebrija')
EU_LBA = EAMB('PDO-ES-A0941', 'Los Balagueses')
EU_MON = EAMB('PDO-ES-A0048', 'Mondéjar')

ES_G55 = {
    'es-abona': {
        'year': None,
        'history': (
            'Abona is a high-altitude volcanic DO on the southern slopes of Mount Teide on Tenerife in the Canary Islands (EU PDO-ES-A0975). Vineyards climb from coastal terraces into some of Europe’s highest parcels, producing volcanic whites, rosés, reds, semi-sparkling and sparkling wines from Listán Blanco, Listán Negro and Malvasía.',
            [('EU PDO', 'Spanish DO registered on EU eAmbrosia (PDO-ES-A0975)')],
            [EU_ABO]
        ),
        'search': ['Abona', 'DO Abona', 'Abona Tenerife'],
    },
    'es-ayles': {
        'year': None,
        'history': (
            'Aylés is a single-estate Vino de Pago PDO in Mezalocha south of Zaragoza in Aragón (EU PDO-ES-A1522). It produces estate-grown dry rosés and young to barrel-aged reds from Garnacha, Tempranillo, Merlot and Cabernet Sauvignon.',
            [('EU PDO', 'Spanish Vino de Pago registered on EU eAmbrosia (PDO-ES-A1522)')],
            [EU_AYL]
        ),
        'search': ['Ayles', 'Aylés', 'Pago Ayles', 'Vino de Pago Ayles'],
    },
    'es-calzadilla': {
        'year': None,
        'history': (
            'Calzadilla is a high-altitude single-estate Vino de Pago PDO in the Rio Mayor valley of Cuenca, Castilla-La Mancha (EU PDO-ES-A0056). Limestone slopes yield estate-bottled dry reds from Tempranillo, Garnacha, Cabernet Sauvignon and Syrah.',
            [('EU PDO', 'Spanish Vino de Pago registered on EU eAmbrosia (PDO-ES-A0056)')],
            [EU_CAL]
        ),
        'search': ['Calzadilla', 'Pago Calzadilla', 'Vino de Pago Calzadilla'],
    },
    'es-campo-de-la-guardia': {
        'year': None,
        'history': (
            'Campo de La Guardia is a single-estate Vino de Pago PDO in Toledo, Castilla-La Mancha (EU PDO-ES-A0055). Continental limestone-clay soils produce structured dry reds from Tempranillo, Cabernet Sauvignon, Merlot, Syrah, Petit Verdot and Malbec alongside Chardonnay dry whites.',
            [('EU PDO', 'Spanish Vino de Pago registered on EU eAmbrosia (PDO-ES-A0055)')],
            [EU_CDG]
        ),
        'search': ['Campo de La Guardia', 'Pago Campo de La Guardia'],
    },
    'es-casa-del-blanco': {
        'year': None,
        'history': (
            'Casa del Blanco is a single-estate Vino de Pago PDO in Manzanares, Ciudad Real, Castilla-La Mancha (EU PDO-ES-A0060). Mineral-rich plateau soils yield estate dry reds from Tempranillo, Cabernet Sauvignon, Merlot, Syrah, Petit Verdot and Garnacha alongside Chardonnay and Sauvignon Blanc whites.',
            [('EU PDO', 'Spanish Vino de Pago registered on EU eAmbrosia (PDO-ES-A0060)')],
            [EU_CDB]
        ),
        'search': ['Casa del Blanco', 'Pago Casa del Blanco'],
    },
    'es-condado-de-huelva': {
        'year': None,
        'history': (
            'Condado de Huelva is an Atlantic Andalusian DO east of Huelva bordering Doñana (EU PDO-ES-A1485). Built on native Zalema alongside Palomino Fino, Garrido Fino and Moscatel, it produces crisp young whites, traditional biological and oxidative fortified styles, and reds.',
            [('EU PDO', 'Spanish DO registered on EU eAmbrosia (PDO-ES-A1485)')],
            [EU_CDH]
        ),
        'search': ['Condado de Huelva', 'DO Condado de Huelva'],
    },
    'es-dehesa-del-carrizal': {
        'year': None,
        'history': (
            'Dehesa del Carrizal is a single-estate Vino de Pago PDO in the Montes de Toledo of Ciudad Real, Castilla-La Mancha (EU PDO-ES-A0054). High-elevation quartzite-clay slopes yield barrel-aged Cabernet Sauvignon, Syrah, Petit Verdot, Merlot and Tempranillo reds alongside Chardonnay.',
            [('EU PDO', 'Spanish Vino de Pago registered on EU eAmbrosia (PDO-ES-A0054)')],
            [EU_DDC]
        ),
        'search': ['Dehesa del Carrizal', 'Pago Dehesa del Carrizal'],
    },
    'es-dominio-de-valdepusa': {
        'year': None,
        'history': (
            'Dominio de Valdepusa is a single-estate Vino de Pago PDO in Malpica de Tajo, Toledo, Castilla-La Mancha (EU PDO-ES-A0052). Limestone-clay estate vineyards produce aged single-varietal and blended dry reds from Cabernet Sauvignon, Syrah, Petit Verdot and Graciano.',
            [('EU PDO', 'Spanish Vino de Pago registered on EU eAmbrosia (PDO-ES-A0052)')],
            [EU_DDV]
        ),
        'search': ['Dominio de Valdepusa', 'Valdepusa', 'Pago Dominio de Valdepusa'],
    },
    'es-el-terrerazo': {
        'year': None,
        'history': (
            'El Terrerazo is a high-altitude single-estate Vino de Pago PDO in Utiel, Valencia (EU PDO-ES-A0940). Limestone plateau vineyards at around 800 metres produce structured dry red wines anchored by native Bobal alongside Tempranillo, Garnacha, Syrah, Cabernet Sauvignon and Merlot.',
            [('EU PDO', 'Spanish Vino de Pago registered on EU eAmbrosia (PDO-ES-A0940)')],
            [EU_ELT]
        ),
        'search': ['El Terrerazo', 'Pago El Terrerazo', 'Terrerazo'],
    },
    'es-finca-elez': {
        'year': None,
        'history': (
            'Finca Élez is a high-altitude single-estate Vino de Pago PDO in El Bonillo, Albacete, Castilla-La Mancha (EU PDO-ES-A0053). Sitting above 1,000 metres, it produces fresh and barrel-fermented Chardonnay dry whites alongside Tempranillo, Cabernet Sauvignon, Merlot and Syrah reds.',
            [('EU PDO', 'Spanish Vino de Pago registered on EU eAmbrosia (PDO-ES-A0053)')],
            [EU_FEL]
        ),
        'search': ['Finca Elez', 'Finca Élez', 'Pago Finca Elez'],
    },
    'es-gran-canaria': {
        'year': None,
        'history': (
            'Gran Canaria is an island-wide volcanic DO across Gran Canaria in the Canary Islands (EU PDO-ES-A0112). Terraced volcanic slopes yield dry whites, rosés and reds from Listán Negro, Listán Blanco, Malvasía and Albillo, alongside fortified sweet and sparkling wines.',
            [('EU PDO', 'Spanish DO registered on EU eAmbrosia (PDO-ES-A0112)')],
            [EU_GCA]
        ),
        'search': ['Gran Canaria', 'DO Gran Canaria'],
    },
    'es-guijoso': {
        'year': None,
        'history': (
            'Guijoso is a high-altitude single-estate Vino de Pago PDO in El Bonillo, Albacete, Castilla-La Mancha (EU PDO-ES-A0058). Stony calcareous soils yield estate dry whites from Chardonnay and Sauvignon Blanc and dry reds from Tempranillo, Cabernet Sauvignon, Merlot and Syrah.',
            [('EU PDO', 'Spanish Vino de Pago registered on EU eAmbrosia (PDO-ES-A0058)')],
            [EU_GUI]
        ),
        'search': ['Guijoso', 'Pago Guijoso', 'Vino de Pago Guijoso'],
    },
    'es-islas-canarias': {
        'year': None,
        'history': (
            'Islas Canarias is an archipelago-wide volcanic DO spanning the Canary Islands (EU PDO-ES-A1511). It covers dry whites, rosés, reds, sweet fortified vins de liqueur and late-harvest wines made from ungrafted volcanic vineyards of Listán Negro, Listán Blanco, Malvasía and local Canary varieties.',
            [('EU PDO', 'Spanish DO registered on EU eAmbrosia (PDO-ES-A1511)')],
            [EU_ICA]
        ),
        'search': ['Islas Canarias', 'DO Islas Canarias', 'Canary Islands DO'],
    },
    'es-la-gomera': {
        'year': None,
        'history': (
            'La Gomera is a steep terraced volcanic DO on the island of La Gomera in the Canary Islands (EU PDO-ES-A0111). Its signature Forastera Blanca dry whites sit alongside volcanic rosés and reds from Listán Negro and traditional Canary varieties.',
            [('EU PDO', 'Spanish DO registered on EU eAmbrosia (PDO-ES-A0111)')],
            [EU_LGO]
        ),
        'search': ['La Gomera', 'DO La Gomera'],
    },
    'es-lebrija': {
        'year': None,
        'history': (
            'Lebrija is a Vino de Calidad PDO in southern Seville province, Andalusia, immediately north of the Sherry triangle (EU PDO-ES-A1478). Chalky albariza soils produce Palomino-led dry whites, biologically aged Flor de Lebrija fortified white, and Tempranillo–Syrah–Cabernet reds.',
            [('EU PDO', 'Spanish Vino de Calidad registered on EU eAmbrosia (PDO-ES-A1478)')],
            [EU_LEB]
        ),
        'search': ['Lebrija', 'VC Lebrija', 'Flor de Lebrija'],
    },
    'es-los-balagueses': {
        'year': None,
        'history': (
            'Los Balagueses is a single-estate Vino de Pago PDO in Requena, Valencia (EU PDO-ES-A0941). Pine-fringed limestone slopes yield estate dry reds from Syrah, Garnacha Tintorera (Alicante Bouschet), Merlot and Tempranillo alongside Chardonnay and Sauvignon Blanc dry whites.',
            [('EU PDO', 'Spanish Vino de Pago registered on EU eAmbrosia (PDO-ES-A0941)')],
            [EU_LBA]
        ),
        'search': ['Los Balagueses', 'Pago Los Balagueses', 'Balagueses'],
    },
    'es-mondejar': {
        'year': None,
        'history': (
            'Mondéjar is a Castilla-La Mancha DO in southern Guadalajara province southeast of Madrid (EU PDO-ES-A0048). Calcareous hills produce crisp Malvar, Macabeo and Sauvignon Blanc whites, fresh rosés, and Tempranillo-led reds from carbonic-maceration joven to gran reserva.',
            [('EU PDO', 'Spanish DO registered on EU eAmbrosia (PDO-ES-A0048)')],
            [EU_MON]
        ),
        'search': ['Mondejar', 'Mondéjar', 'DO Mondejar'],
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
    for rid, x in ES_G55.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in ES_G55.items():
        apply(rid, x)
    search_names()
    print(len(ES_G55), 'regions')
