"""Tier 6, sixth list, group 31 (27 Dec 2026): nine Iberian DO/DOC appellations (527 curated total).

Spain (5): Cangas (Asturias), Sierra de Salamanca (Castilla y León), Pla de Bages (Catalonia),
Cebreros (Ávila / Sierra de Gredos), La Palma (Canary Islands).
Portugal (4): Óbidos (Lisboa), Alenquer (Lisboa), Lafões (Beiras), Graciosa (Azores).

Run after t6_italy6.py, before build_curated.py. Safe to run again: every value is set, not appended.
All BOE, EUR-Lex, Diário da República and EU eAmbrosia records cited here were read on 27 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

S = lambda url, title, pub, tier='official': {'url': url, 'title': title, 'publisher': pub, 'accessed': '2026-12-27', 'tier': tier}

BOE = lambda boe_id, title: S(
    f'https://www.boe.es/diario_boe/txt.php?id={boe_id}',
    title,
    'Boletín Oficial del Estado (BOE), Spain'
)
DR = lambda url, title: S(
    url,
    title,
    'Diário da República, Portugal'
)
EAMB = lambda code, title: S(
    'https://ec.europa.eu/agriculture/eambrosia/geographical-indications-register/',
    f'{title} ({code}, EU eAmbrosia register)',
    'European Commission, DG AGRI (eAmbrosia)'
)

BOE_CAN = BOE('BOE-A-2009-9529', 'Resolución de 4 de mayo de 2009: Reglamento del Vino de Calidad de Cangas (in Spanish)')
EU_CAN = EAMB('PDO-ES-A0119', 'Cangas')

BOE_SDS = BOE('BOE-A-2011-20517', 'Resolución publicada en BOE núm. 313 de 29 de diciembre de 2011: Sierra de Salamanca (in Spanish)')
EU_SDS = EAMB('PDO-ES-A0631', 'Sierra de Salamanca')

BOE_PDB = BOE('BOE-A-1997-15175', 'Orden de 20 de junio de 1997: Reglamento de la DO Pla de Bages (in Spanish)')
EU_PDB = EAMB('PDO-ES-A1557', 'Pla de Bages')

BOE_CEB = BOE('BOE-B-2017-30219', 'Anuncio BOE núm. 117 de 17 de mayo de 2017: DOP Vino de Calidad de Cebreros (in Spanish)')
EUR_CEB = S(
    'https://eur-lex.europa.eu/legal-content/ES/TXT/HTML/?uri=CELEX:52021XC0112(01)',
    'Single document publication for PDO Cebreros (OJ C 12, 12 January 2021)',
    'EUR-Lex / Official Journal of the European Union'
)
EU_CEB = EAMB('PDO-ES-02348', 'Cebreros')

BOE_LPA = BOE('BOE-A-1994-15711', 'Orden de 17 de junio de 1994: Reglamento de la DO La Palma (in Spanish)')
EU_LPA = EAMB('PDO-ES-A0510', 'La Palma')

DR_OBI = DR('https://diariodarepublica.pt/dr/detalhe/diario-republica/233-1989-95073', 'Decreto-Lei n.º 342/89, de 10 de outubro: Estatutos da Zona Vitivinícola de Óbidos (in Portuguese)')
EU_OBI = EAMB('PDO-PT-A1469', 'Óbidos')

DR_ALE = DR('https://diariodarepublica.pt/dr/detalhe/aviso/175-2022-177148577', 'Aviso n.º 175/2022 (e Decreto-Lei n.º 116/99 de 14 de abril): DO Alenquer (in Portuguese)')
EU_ALE = EAMB('PDO-PT-A1468', 'Alenquer')

DR_LAF = DR('https://diariodarepublica.pt/dr/detalhe/decreto-lei/296-1990-554796', 'Decreto-Lei n.º 296/90, de 22 de setembro: Estatutos da Zona Vitivinícola de Lafões (in Portuguese)')
EU_LAF = EAMB('PDO-PT-A1455', 'Lafões')

DR_GRA = DR('https://diariodarepublica.pt/dr/detalhe/decreto-lei/17-1994-496135', 'Decreto-Lei n.º 17/94, de 25 de janeiro: Região Vitivinícola dos Açores / Graciosa (in Portuguese)')
EU_GRA = EAMB('PDO-PT-A1446', 'Graciosa')

IBERIA6 = {
    'es-cangas': {
        'year': (2009, 'Recognised as Vino de Calidad de Cangas in 2009 (BOE-A-2009-9529); later elevated to DO Vinos de Cangas', BOE_CAN),
        'history': (
            'Cangas occupies steep, hand-worked slate mountain slopes along the Narcea river valley in south-western Asturias, where Benedictine monasteries documented viticulture from the Middle Ages. Recognised as a Vino de Calidad in 2009 and subsequently promoted to Denominación de Origen, it preserves native Asturian grapes including Albarín Blanco, Albarín Negro, Carrasquín and Verdejo Negro.',
            [(2009, 'Vino de Calidad de Cangas regulated (BOE-A-2009-9529)'),
             (2009, 'Registered as an EU Protected Designation of Origin (PDO-ES-A0119)')],
            [BOE_CAN, EU_CAN],
        ),
        'search': ['Cangas', 'Vinos de Cangas', 'Cangas del Narcea', 'DO Cangas'],
    },
    'es-sierra-de-salamanca': {
        'year': (2011, 'Recognised as Vino de Calidad de Sierra de Salamanca (BOE-A-2011-20517; EU PDO-ES-A0631)', BOE_SDS),
        'history': (
            'Sierra de Salamanca lies in the Alagón river valley and foothills of the Sierra de Francia in southern Salamanca (Castilla y León), where old bush-trained vineyards sit on terraced granite and slate soils at 400–900 m. Recognised in 2011, it is anchored by the indigenous red grape Rufete alongside Rufete Serrano Blanco and Aragonez.',
            [(2011, 'Sierra de Salamanca PDO regulation published in BOE (BOE-A-2011-20517)'),
             (2011, 'Registered as an EU Protected Designation of Origin (PDO-ES-A0631)')],
            [BOE_SDS, EU_SDS],
        ),
        'search': ['Sierra de Salamanca', 'DOP Sierra de Salamanca', 'Rufete'],
    },
    'es-pla-de-bages': {
        'year': (1997, 'Ratified as DO Pla de Bages by Orden de 20 de junio de 1997 (BOE-A-1997-15175)', BOE_PDB),
        'history': (
            'Pla de Bages sits in an inland basin north-west of Barcelona ringed by Montserrat and the pre-Pyrenees, dotted with historic dry-stone vineyard huts (barraques de vinya) and stone fermentation vats (tines). Ratified as a Denominación de Origen in 1997, it champions the native white Picapoll Blanc and recovered red Mandó.',
            [(1997, 'DO Pla de Bages ratified by Ministerial Order of 20 June 1997 (BOE-A-1997-15175)'),
             (1998, 'Registered as an EU Protected Designation of Origin (PDO-ES-A1557)')],
            [BOE_PDB, EU_PDB],
        ),
        'search': ['Pla de Bages', 'DO Pla de Bages', 'Picapoll'],
    },
    'es-cebreros': {
        'year': (2017, 'Recognised as DOP Vino de Calidad de Cebreros in 2017 (BOE-B-2017-30219); EU PDO-ES-02348', BOE_CEB),
        'history': (
            'Cebreros spans high-elevation granitic and slate slopes (650–1,200 m) across the Alberche and Tiétar valleys in the Sierra de Gredos of southern Ávila. Recognised in 2017 and registered as an EU PDO in 2019–2021, it showcases old-vine bush-trained Garnacha Tinta and Albillo Real.',
            [(2017, 'DOP Vino de Calidad de Cebreros published in BOE (BOE-B-2017-30219)'),
             (2021, 'EU single document published for PDO-ES-02348 (OJ C 12, 12 January 2021)')],
            [BOE_CEB, EUR_CEB, EU_CEB],
        ),
        'search': ['Cebreros', 'DOP Cebreros', 'DO Cebreros', 'Sierra de Gredos'],
    },
    'es-la-palma': {
        'year': (1994, 'Ratified as DO La Palma by Orden de 17 de junio de 1994 (BOE-A-1994-15711)', BOE_LPA),
        'history': (
            'La Palma is a steep volcanic Canary Island split into three subzones—Hoyo de Mazo, Fuencaliente and Norte de La Palma—where ungrafted vines grow on black basalt ash up to 1,400 m. Ratified as a DO in 1994, it produces dry volcanic whites and reds, historic sweet Malvasía Aromática, and pine-cask-aged Vinos de Tea.',
            [(1994, 'DO La Palma ratified by Ministerial Order of 17 June 1994 (BOE-A-1994-15711)'),
             (1996, 'Registered as an EU Protected Designation of Origin (PDO-ES-A0510)')],
            [BOE_LPA, EU_LPA],
        ),
        'search': ['La Palma', 'DO La Palma', 'Vinos de Tea', 'La Palma Canary Islands'],
    },
    'pt-obidos': {
        'year': (1989, 'Statutes of Zona Vitivinícola de Óbidos approved by Decreto-Lei n.º 342/89 of 10 October 1989 (elevated to VQPRD/DOC in 1999)', DR_OBI),
        'history': (
            'Óbidos lies on the cool, wind-swept Atlantic coast of the Lisboa wine region around the medieval walled town of Óbidos, Caldas da Rainha and Bombarral. Regulated since 1989 and elevated to DOC in 1999, its maritime climate favours crisp, high-acid whites, light ruby reds and traditional-method sparkling wines.',
            [(1989, 'Zona Vitivinícola de Óbidos statutes approved (Decreto-Lei n.º 342/89, 10 October 1989)'),
             (1999, 'Elevated to VQPRD / DOC under Decreto-Lei n.º 116/99 of 14 April 1999')],
            [DR_OBI, EU_OBI],
        ),
        'search': ['Óbidos', 'Obidos', 'DOC Óbidos', 'Obidos Lisboa'],
    },
    'pt-alenquer': {
        'year': (1989, 'Regulated alongside Estremadura wine zones in 1989 and elevated to VQPRD / DOC by Decreto-Lei n.º 116/99 of 14 April 1999', DR_ALE),
        'history': (
            'Alenquer sits inland in the Lisboa region sheltered from direct Atlantic winds by the Serra de Montejunto, creating warmer, drier hillside microclimates on clay-limestone soils. Regulated since 1989 and elevated to DOC in 1999, it produces fuller-bodied, ripe whites and structured, age-worthy reds.',
            [(1989, 'Alenquer regulated as an Estremadura wine zone'),
             (1999, 'Elevated to VQPRD / DOC by Decreto-Lei n.º 116/99 of 14 April 1999')],
            [DR_ALE, EU_ALE],
        ),
        'search': ['Alenquer', 'DOC Alenquer', 'Alenquer Lisboa'],
    },
    'pt-lafoes': {
        'year': (1990, 'Statutes of Zona Vitivinícola de Lafões approved by Decreto-Lei n.º 296/90 of 22 September 1990', DR_LAF),
        'history': (
            'Lafões occupies the granite Vouga river valley between the Dão and Vinho Verde regions in northern Beira (São Pedro do Sul, Oliveira de Frades and Vouzela). Regulated since 1990 and certified by the Comissão Vitivinícola Regional do Dão, it makes crisp, low-alcohol, briskly acidic whites and reds often showing a light natural spritz (agulha).',
            [(1990, 'Zona Vitivinícola de Lafões statutes approved (Decreto-Lei n.º 296/90, 22 September 1990)'),
             (1991, 'Registered as an EU Protected Designation of Origin (PDO-PT-A1455)')],
            [DR_LAF, EU_LAF],
        ),
        'search': ['Lafões', 'Lafoes', 'DOC Lafões', 'Lafoes Beira'],
    },
    'pt-graciosa': {
        'year': (1994, 'Recognised by Decreto-Lei n.º 17/94 of 25 January 1994 (EU PDO-PT-A1446)', DR_GRA),
        'history': (
            'Graciosa is the northernmost of the central Azores islands, where low basalt-stone walls (currais) protect coastal vineyards from Atlantic salt winds on volcanic soils. Regulated since 1994, DOC Graciosa is dedicated to fresh, saline dry white wines aged at least nine months, led by Verdelho, Arinto dos Açores and Terrantez do Pico.',
            [(1994, 'Graciosa regulated as an Azores wine zone (Decreto-Lei n.º 17/94, 25 January 1994)'),
             (1996, 'Registered as an EU Protected Designation of Origin (PDO-PT-A1446)')],
            [DR_GRA, EU_GRA],
        ),
        'search': ['Graciosa', 'DOC Graciosa', 'Graciosa Azores'],
    },
}


def apply(rid, x):
    p = f'data/regions/{rid}.json'
    d = load(p)
    text, dates, src = x['history']
    d['history'] = {'text': text, 'key_dates': [{'year': a, 'event': b} for a, b in dates], 'sources': src}
    y, note, s = x['year']
    d['classification']['year_created'] = {'value': y, 'unit': 'year', 'sources': [s], 'note': note}
    if isinstance(d.get('gaps'), dict) and isinstance(d['gaps'].get('items'), list):
        d['gaps']['items'] = [g for g in d['gaps']['items'] if g.get('what') != 'Year the name was first recognised']
    d['completeness']['missing'] = [m for m in d['completeness']['missing'] if m in ('boundary', 'hierarchy')] + ['sommelier layer', 'soil units from an official soil map']
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')


def search_names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, x in IBERIA6.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in IBERIA6.items():
        apply(rid, x)
    search_names()
    print(len(IBERIA6), 'regions')
