"""Tier 5, fifth list, group 24 (27 Dec 2026): nine Iberian DO/DOC appellations (464 curated total).

Spain (5): Monterrei (Galicia), Arabako Txakolina (Basque Country), Alella (Catalonia),
El Hierro (Canary Islands), Sierras de Málaga (Andalusia).
Portugal (4): Biscoitos (Azores), Carcavelos (Lisboa), Távora-Varosa (Beiras),
Palmela (Península de Setúbal).

Run after t5_italy5.py, before build_curated.py. Safe to run again: every value is set, not appended.
All BOE, Diário da República and EU eAmbrosia records cited here were read on 27 December 2026.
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
DR = lambda slug, title: S(
    f'https://diariodarepublica.pt/dr/detalhe/decreto-lei/{slug}',
    title,
    'Diário da República, Portugal'
)
EAMB = lambda code, title: S(
    'https://ec.europa.eu/agriculture/eambrosia/geographical-indications-register/',
    f'{title} ({code}, EU eAmbrosia register)',
    'European Commission, DG AGRI (eAmbrosia)'
)

BOE_MON = BOE('BOE-A-1996-2390', 'Orden de 19 de enero de 1996: Reglamento de la DO Monterrei (in Spanish)')
EU_MON = EAMB('PDO-ES-A1114', 'Monterrei')

BOE_ARA = BOE('BOE-A-2002-16730', 'Orden APA/2059/2002 (ratificando Orden de 2 de abril de 2001): DO Arabako Txakolina (in Spanish)')
EU_ARA = EAMB('PDO-ES-A0732', 'Arabako Txakolina / Txakoli de Álava')

BOE_ALE = BOE('BOE-A-2007-1333', 'Orden APA/4251/2006 (citando Orden de 22 de diciembre de 1955): DO Alella (in Spanish)')
EU_ALE = EAMB('PDO-ES-A1423', 'Alella')

BOE_HIE = BOE('BOE-A-1995-11707', 'Orden de 3 de mayo de 1995: Reglamento de la DO El Hierro (in Spanish)')
EU_HIE = EAMB('PDO-ES-A1250', 'El Hierro')

BOE_SDM = BOE('BOE-A-2001-23250', 'Orden de 22 de noviembre de 2001: Reglamento de la DO Sierras de Málaga (in Spanish)')
EU_SDM = EAMB('PDO-ES-A1480', 'Sierras de Málaga')

DR_BIS = DR('17-1994-496135', 'Decreto-Lei n.º 17/94, de 25 de janeiro: Biscoitos (in Portuguese)')
EU_BIS = EAMB('PDO-PT-A1444', 'Biscoitos')

DR_CAR = DR('246-1994-609310', 'Decreto-Lei n.º 246/94, de 29 de setembro (citando Decreto de 18 de setembro de 1908): Carcavelos (in Portuguese)')
EU_CAR = EAMB('PDO-PT-A1462', 'Carcavelos')

DR_TAV = DR('443-1999-694227', 'Decreto-Lei n.º 443/99, de 2 de novembro: Estatuto da Região Vitivinícola Távora-Varosa (in Portuguese)')
EU_TAV = EAMB('PDO-PT-A1541', 'Távora-Varosa')

DR_PAL = DR('340-1989-548782', 'Decreto-Lei n.º 340/89, de 7 de outubro: Estatutos das Zonas Vitivinícolas de Arrábida e Palmela (in Portuguese)')
EU_PAL = EAMB('PDO-PT-A1460', 'Palmela')

IBERIA5 = {
    'es-monterrei': {
        'year': (1996, 'Ratified as DO Monterrei by Orden de 19 de enero de 1996 (BOE-A-1996-2390)', BOE_MON),
        'history': (
            'Monterrei lies in the Támega river valley in south-eastern Ourense along the Galician border with Portugal, split between the valley floor and steeper slate and granite slopes. Ratified as a Denominación de Origen in January 1996, it centres on crisp Godello and Treixadura whites alongside Mencía and Merenzao reds.',
            [(1996, 'DO Monterrei ratified by Ministerial Order of 19 January 1996 (BOE-A-1996-2390)'),
             (1996, 'Registered as an EU Protected Designation of Origin (PDO-ES-A1114)')],
            [BOE_MON, EU_MON],
        ),
        'search': ['Monterrei', 'DO Monterrei', 'Monterrey Galicia'],
    },
    'es-arabako-txakolina': {
        'year': (2001, 'Approved as DO Arabako Txakolina by Basque Government Order of 2 April 2001 (ratified BOE-A-2002-16730)', BOE_ARA),
        'history': (
            'Arabako Txakolina (Txakoli de Álava) is the inland Basque txakoli appellation, centred on the Ayala (Aiara) valley in north-western Álava (Amurrio, Artziniega, Ayala, Laudio and Okondo). Approved in 2001, its Atlantic-influenced marl and clay slopes focus on brisk Hondarrabi Zuri whites.',
            [(2001, 'DO Arabako Txakolina approved by Basque Government Order of 2 April 2001'),
             (2002, 'National ratification published in BOE (Orden APA/2059/2002)'),
             (2004, 'Registered as an EU Protected Designation of Origin (PDO-ES-A0732)')],
            [BOE_ARA, EU_ARA],
        ),
        'search': ['Arabako Txakolina', 'Txakoli de Álava', 'Chacolí de Álava', 'Alava Txakoli'],
    },
    'es-alella': {
        'year': (1955, 'Created as DO Alella by Orden de 22 de diciembre de 1955 (BOE 6 January 1956, cited in BOE-A-2007-1333)', BOE_ALE),
        'history': (
            'Alella sits on coastal and inland hills immediately north of Barcelona across Maresme and Vallès Oriental, where vineyards root in decomposed granitic sand known locally as sauló. One of Catalonia’s earliest Denominaciones de Origen (created in December 1955), it is anchored by Pansa Blanca (Xarel·lo).',
            [(1955, 'DO Alella created by Ministerial Order of 22 December 1955 (BOE 6 January 1956)'),
             (1986, 'Registered as an EU Protected Designation of Origin (PDO-ES-A1423)')],
            [BOE_ALE, EU_ALE],
        ),
        'search': ['Alella', 'DO Alella', 'Pansa Blanca'],
    },
    'es-el-hierro': {
        'year': (1995, 'Ratified as DO El Hierro by Orden de 3 de mayo de 1995 (BOE-A-1995-11707)', BOE_HIE),
        'history': (
            'El Hierro is the westernmost Canary Island, where steep terraced vineyards climb basaltic volcanic slopes in El Golfo, El Pinar and Echedo under Atlantic trade winds. Ratified as a Denominación de Origen in May 1995, it preserves ungrafted local varieties including Vijariego Blanco, Baboso (Vijariego Negro) and Listán Blanco.',
            [(1995, 'DO El Hierro ratified by Ministerial Order of 3 May 1995 (BOE-A-1995-11707)'),
             (1996, 'Registered as an EU Protected Designation of Origin (PDO-ES-A1250)')],
            [BOE_HIE, EU_HIE],
        ),
        'search': ['El Hierro', 'DO El Hierro', 'Hierro Canary Islands'],
    },
    'es-sierras-de-malaga': {
        'year': (2001, 'Ratified as DO Sierras de Málaga by Orden de 22 de noviembre de 2001 (BOE-A-2001-23250)', BOE_SDM),
        'history': (
            'Sierras de Málaga was established in 2001 as the sister appellation to historic fortified DO Málaga to cover dry and unfortified still reds, whites and rosés grown across five sub-zones—including the high-elevation Serranía de Ronda, Axarquía, Montes de Málaga, Norte and Manilva.',
            [(2001, 'DO Sierras de Málaga ratified by Ministerial Order of 22 November 2001 (BOE-A-2001-23250)'),
             (2004, 'Registered as an EU Protected Designation of Origin (PDO-ES-A1480)')],
            [BOE_SDM, EU_SDM],
        ),
        'search': ['Sierras de Málaga', 'Sierras de Malaga', 'Serranía de Ronda', 'Ronda'],
    },
    'pt-biscoitos': {
        'year': (1994, 'Recognised by Decreto-Lei n.º 17/94 of 25 January 1994 (later elevated to DOC)', DR_BIS),
        'history': (
            'Biscoitos occupies a coastal band of fractured black basalt lava fields (biscoitos) on the north shore of Terceira Island in the Azores, where dry-stone volcanic currais shelter low bush vines from Atlantic salt spray. Regulated since 1994, it is dedicated to fortified Verdelho-led liqueur wines alongside Arinto dos Açores and Terrantez.',
            [(1994, 'Biscoitos regulated as VLQPRD / IPR by Decreto-Lei n.º 17/94 of 25 January 1994'),
             (1996, 'Registered as an EU Protected Designation of Origin (PDO-PT-A1444)')],
            [DR_BIS, EU_BIS],
        ),
        'search': ['Biscoitos', 'Biscoitos DOC', 'Terceira Azores'],
    },
    'pt-carcavelos': {
        'year': (1908, 'Demarcated by Decree of 18 September 1908 (restated in Decreto-Lei n.º 246/94 of 29 September 1994)', DR_CAR),
        'history': (
            'Carcavelos is a tiny historic coastal appellation just west of Lisbon across Oeiras and Cascais, demarcated in 1908 after centuries of royal and Marques de Pombal estate winemaking. Urban expansion shrank its limestone-clay vineyards to a handful of surviving parcels dedicated to amber, cask-aged fortified wine.',
            [(1908, 'Carcavelos demarcated by Decree of 18 September 1908'),
             (1991, 'Registered as an EU Protected Designation of Origin (PDO-PT-A1462)'),
             (1994, 'Modern DOC statute approved by Decreto-Lei n.º 246/94 of 29 September 1994')],
            [DR_CAR, EU_CAR],
        ),
        'search': ['Carcavelos', 'Carcavelos DOC', 'Oeiras'],
    },
    'pt-tavora-varosa': {
        'year': (1999, 'Távora-Varosa DOC statute approved by Decreto-Lei n.º 443/99 of 2 November 1999', DR_TAV),
        'history': (
            'Távora-Varosa lies on cool granitic plateaux (500–800 m) between the Douro and Dão rivers in northern Beira, where Cistercian monasteries cultivated vines from the twelfth century. Elevated to DOC in 1999, it is Portugal’s first demarcated region built primarily around traditional-method sparkling wine from Malvasia Fina, Cerceal, Gouveio, Chardonnay and Pinot Noir.',
            [(1999, 'Távora-Varosa DOC statute approved by Decreto-Lei n.º 443/99 of 2 November 1999'),
             (2004, 'Registered as an EU Protected Designation of Origin (PDO-PT-A1541)')],
            [DR_TAV, EU_TAV],
        ),
        'search': ['Távora-Varosa', 'Tavora-Varosa', 'Tavora Varosa'],
    },
    'pt-palmela': {
        'year': (1989, 'Established as a regulated wine zone by Decreto-Lei n.º 340/89 of 7 October 1989 (later elevated to DOC)', DR_PAL),
        'history': (
            'Palmela spans the sandy coastal plains and limestone foothills of the Serra da Arrábida on the Península de Setúbal south of Lisbon. Regulated since 1989, its dry reds are anchored by old-vine Castelão (Periquita), complemented by Fernão Pires and Arinto whites, sparkling and liqueur wines.',
            [(1989, 'Palmela wine zone regulated by Decreto-Lei n.º 340/89 of 7 October 1989'),
             (1991, 'Registered as an EU Protected Designation of Origin (PDO-PT-A1460)')],
            [DR_PAL, EU_PAL],
        ),
        'search': ['Palmela', 'Palmela DOC', 'Castelão Palmela'],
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
    for rid, x in IBERIA5.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in IBERIA5.items():
        apply(rid, x)
    search_names()
    print(len(IBERIA5), 'regions')
