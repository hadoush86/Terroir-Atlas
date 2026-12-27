"""Tier 10, tenth list (Non-Italy EU 186), group 60 (27 Dec 2026): Czechia, Croatia & Slovenia — final 7 Czechia + 10 Croatia + 7 Slovenia PDOs (1,023 curated total — completes all CZ, HR & SI data/somm regions).

Run after t10_hu_sk_g59.py, before build_curated.py. Safe to run again: every value is set, not appended.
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

EU_CECH = EAMB('PDO-CZ-A0888', 'Čechy')
EU_LITO = EAMB('PDO-CZ-A0894', 'Litoměřická')
EU_MELN = EAMB('PDO-CZ-A0895', 'Mělnická')
EU_NOVO = EAMB('PDO-CZ-A1321', 'Novosedelské Slámové víno')
EU_SLOV = EAMB('PDO-CZ-A0890', 'Slovácká')
EU_SOBE = EAMB('PDO-CZ-A1089', 'Šobes')
EU_ZNOJ = EAMB('PDO-CZ-A0892', 'Znojemská')
EU_DZAG = EAMB('PDO-HR-A1648', 'Dalmatinska zagora')
EU_HPRI = EAMB('PDO-HR-A1650', 'Hrvatsko primorje')
EU_IKHR = EAMB('PDO-HR-A1651', 'Istočna kontinentalna Hrvatska')
EU_MOSL = EAMB('PDO-HR-A1653', 'Moslavina')
EU_POKU = EAMB('PDO-HR-A1656', 'Pokuplje')
EU_PBIL = EAMB('PDO-HR-A1657', 'Prigorje-Bilogora')
EU_PHRV = EAMB('PDO-HR-A1658', 'Primorska Hrvatska')
EU_SDAL = EAMB('PDO-HR-A1659', 'Sjeverna Dalmacija')
EU_ZMED = EAMB('PDO-HR-A1662', 'Zagorje – Međimurje')
EU_ZKHR = EAMB('PDO-HR-A1663', 'Zapadna kontinentalna Hrvatska')
EU_BELO = EAMB('PDO-SI-A1576', 'Belokranjec')
EU_BIZC = EAMB('PDO-SI-A1520', 'Bizeljčan')
EU_BIZS = EAMB('PDO-SI-A0772', 'Bizeljsko Sremič')
EU_CVIC = EAMB('PDO-SI-A1561', 'Cviček')
EU_METL = EAMB('PDO-SI-A1579', 'Metliška črnina')
EU_PREK = EAMB('PDO-SI-A0769', 'Prekmurje')
EU_TERA = EAMB('PDO-SI-A1581', 'Teran')

G60 = {
    'cz-cechy': {
        'year': None,
        'history': (
            'Čechy (Bohemia) is the northern Czech wine-region PDO along the Elbe and Vltava valleys (EU PDO-CZ-A0888). Cool continental slopes yield delicate, piquant-acid whites, wild-strawberry rosés and cherry-and-plum reds across quality and predicate tiers.',
            [('EU PDO', 'Czech wine-region PDO registered on EU eAmbrosia (PDO-CZ-A0888)')],
            [EU_CECH]
        ),
        'search': ['Čechy', 'Cechy', 'Bohemia wine'],
    },
    'cz-litomericka': {
        'year': None,
        'history': (
            'Litoměřická is the northwestern Bohemian wine-subregion PDO along the lower Elbe and Ohře valleys in Czechia (EU PDO-CZ-A0894). Basalt and limestone slopes produce crisp, aromatic quality whites, fresh rosés, red-fruit reds and fortified liqueur wines.',
            [('EU PDO', 'Czech wine-subregion PDO registered on EU eAmbrosia (PDO-CZ-A0894)')],
            [EU_LITO]
        ),
        'search': ['Litoměřická', 'Litomericka'],
    },
    'cz-melnicka': {
        'year': None,
        'history': (
            'Mělnická is the central Bohemian wine-subregion PDO around Mělník at the confluence of the Elbe and Vltava rivers (EU PDO-CZ-A0895). Cool river slopes yield crisp, mineral late-harvest whites, cherry-toned reds and strawberry-fresh rosés.',
            [('EU PDO', 'Czech wine-subregion PDO registered on EU eAmbrosia (PDO-CZ-A0895)')],
            [EU_MELN]
        ),
        'search': ['Mělnická', 'Melnicka', 'Melnik wine'],
    },
    'cz-novosedelske-slamove-vino': {
        'year': None,
        'history': (
            'Novosedelské Slámové víno is a sweet straw-wine PDO around Novosedly in South Moravia, Czechia (EU PDO-CZ-A1321). White and red grapes dried on straw for four to six months yield concentrated, honeyed dessert wines balanced by piquant acidity.',
            [('EU PDO', 'Czech straw-wine PDO registered on EU eAmbrosia (PDO-CZ-A1321)')],
            [EU_NOVO]
        ),
        'search': ['Novosedelské Slámové víno', 'Novosedelske Slamove vino'],
    },
    'cz-slovacka': {
        'year': None,
        'history': (
            'Slovácká is the southeastern Moravian wine-subregion PDO bordering Slovakia along the Morava river valley (EU PDO-CZ-A0890). Diverse hills yield aromatic orchard-and-meadow-flower whites, refreshing rosés and light ruby reds across quality and predicate tiers.',
            [('EU PDO', 'Czech wine-subregion PDO registered on EU eAmbrosia (PDO-CZ-A0890)')],
            [EU_SLOV]
        ),
        'search': ['Slovácká', 'Slovacka'],
    },
    'cz-sobes': {
        'year': None,
        'history': (
            'Šobes is a single-vineyard PDO on a south-facing rocky meander of the Dyje river inside Podyjí National Park, South Moravia (EU PDO-CZ-A1089). Warm stony slopes yield varietally expressive, mineral whites and velvety, bottle-ageing reds.',
            [('EU PDO', 'Czech single-vineyard PDO registered on EU eAmbrosia (PDO-CZ-A1089)')],
            [EU_SOBE]
        ),
        'search': ['Šobes', 'Sobes', 'Šobeské víno'],
    },
    'cz-znojemska': {
        'year': None,
        'history': (
            'Znojemská is the westernmost Moravian wine-subregion PDO along the Austrian border in Czechia (EU PDO-CZ-A0892). Cool river breezes produce aromatic, piquant-acid whites with apple, quince and meadow-flower notes alongside fresh rosés and firm-tannin reds.',
            [('EU PDO', 'Czech wine-subregion PDO registered on EU eAmbrosia (PDO-CZ-A0892)')],
            [EU_ZNOJ]
        ),
        'search': ['Znojemská', 'Znojemska'],
    },
    'hr-dalmatinska-zagora': {
        'year': None,
        'history': (
            'Dalmatinska zagora is the karst hinterland PDO inland behind the Dalmatian coast in southern Croatia (EU PDO-HR-A1648). Diurnal mountain-basin swings yield crisp pale whites, ripe harmonious reds and traditional dried-grape dessert and liqueur wines.',
            [('EU PDO', 'Croatian PDO registered on EU eAmbrosia (PDO-HR-A1648)')],
            [EU_DZAG]
        ),
        'search': ['Dalmatinska zagora', 'Dalmatian Hinterland'],
    },
    'hr-hrvatsko-primorje': {
        'year': None,
        'history': (
            'Hrvatsko primorje is the northern Adriatic coastal and Kvarner-island PDO of Croatia (EU PDO-HR-A1650). Sea-cooled slopes produce light, fresh greenish-yellow whites, medium-bodied aromatic reds, dried-grape dessert wines, liqueur wines and sparkling wines.',
            [('EU PDO', 'Croatian PDO registered on EU eAmbrosia (PDO-HR-A1650)')],
            [EU_HPRI]
        ),
        'search': ['Hrvatsko primorje', 'Croatian Littoral'],
    },
    'hr-istocna-kontinentalna-hrvatska': {
        'year': None,
        'history': (
            'Istočna kontinentalna Hrvatska is the Eastern Continental Croatia regional PDO covering Slavonija and the Danube valley (EU PDO-HR-A1651). Continental plains and hills yield crisp to full aromatic whites, fruity ruby reds and dense noble-rot predikat wines.',
            [('EU PDO', 'Croatian regional PDO registered on EU eAmbrosia (PDO-HR-A1651)')],
            [EU_IKHR]
        ),
        'search': ['Istočna kontinentalna Hrvatska', 'Istocna kontinentalna Hrvatska'],
    },
    'hr-moslavina': {
        'year': None,
        'history': (
            'Moslavina is a central Croatian hillside PDO southeast of Zagreb on the slopes of Moslavačka Gora (EU PDO-HR-A1653). Continental hills produce fresh yellow-green whites, fruity ruby reds and golden late-harvest and noble-rot predikat wines.',
            [('EU PDO', 'Croatian PDO registered on EU eAmbrosia (PDO-HR-A1653)')],
            [EU_MOSL]
        ),
        'search': ['Moslavina', 'PDO Moslavina'],
    },
    'hr-pokuplje': {
        'year': None,
        'history': (
            'Pokuplje is a central Croatian river-valley PDO along the Kupa river southwest of Zagreb (EU PDO-HR-A1656). Gently rolling slopes yield crisp, aromatic yellow-green whites, fruity ruby reds and sweet predikat wines.',
            [('EU PDO', 'Croatian PDO registered on EU eAmbrosia (PDO-HR-A1656)')],
            [EU_POKU]
        ),
        'search': ['Pokuplje', 'PDO Pokuplje'],
    },
    'hr-prigorje-bilogora': {
        'year': None,
        'history': (
            'Prigorje-Bilogora is a northwestern Croatian hillside PDO stretching east from Zagreb across the Bilogora hills (EU PDO-HR-A1657). Vineyards produce high-extract yellow-green whites, aromatic ruby reds, dense predikat wines and fresh sparkling wines.',
            [('EU PDO', 'Croatian PDO registered on EU eAmbrosia (PDO-HR-A1657)')],
            [EU_PBIL]
        ),
        'search': ['Prigorje-Bilogora', 'Prigorje Bilogora'],
    },
    'hr-primorska-hrvatska': {
        'year': None,
        'history': (
            'Primorska Hrvatska is the overarching Coastal Croatia regional PDO stretching from Istria and Kvarner down to southern Dalmatia (EU PDO-HR-A1658). It encompasses fresh northern coastal whites and reds, full-bodied southern Dalmatian reds, dried-grape dessert wines, liqueur wines and sparkling wines.',
            [('EU PDO', 'Croatian regional PDO registered on EU eAmbrosia (PDO-HR-A1658)')],
            [EU_PHRV]
        ),
        'search': ['Primorska Hrvatska', 'Coastal Croatia'],
    },
    'hr-sjeverna-dalmacija': {
        'year': None,
        'history': (
            'Sjeverna Dalmacija is the Northern Dalmatia coastal PDO around Zadar and Šibenik in Croatia (EU PDO-HR-A1659). Stony karst slopes yield aromatic yellow whites, full-bodied Babić and Plavina/Crljenak reds, dried-grape dessert wines and liqueur wines.',
            [('EU PDO', 'Croatian PDO registered on EU eAmbrosia (PDO-HR-A1659)')],
            [EU_SDAL]
        ),
        'search': ['Sjeverna Dalmacija', 'Northern Dalmatia'],
    },
    'hr-zagorje-medimurje': {
        'year': None,
        'history': (
            'Zagorje – Međimurje is Croatia’s northernmost hillside PDO bordering Slovenia and Hungary (EU PDO-HR-A1662). Steep, cool slopes produce brisk, aromatic yellow-green whites, fruity ruby reds and sweet predikat wines up to ice wine.',
            [('EU PDO', 'Croatian PDO registered on EU eAmbrosia (PDO-HR-A1662)')],
            [EU_ZMED]
        ),
        'search': ['Zagorje – Međimurje', 'Zagorje - Medimurje', 'Zagorje Medimurje'],
    },
    'hr-zapadna-kontinentalna-hrvatska': {
        'year': None,
        'history': (
            'Zapadna kontinentalna Hrvatska is the Western Continental Croatia regional PDO covering the uplands around Zagreb, Plešivica, Moslavina and Zagorje (EU PDO-HR-A1663). Cool slopes yield crisp aromatic whites, fruity reds, dense predikat wines and fresh sparkling wines.',
            [('EU PDO', 'Croatian regional PDO registered on EU eAmbrosia (PDO-HR-A1663)')],
            [EU_ZKHR]
        ),
        'search': ['Zapadna kontinentalna Hrvatska', 'Western Continental Croatia'],
    },
    'si-belokranjec': {
        'year': None,
        'history': (
            'Belokranjec is a traditional white-blend PDO from Bela krajina in southeastern Slovenia (EU PDO-SI-A1576). Blended from Kraljevina, Laški Rizling, Beli Pinot, Chardonnay, Renski Rizling and Sauvignon so no single variety dominates, it offers fresh, mild first-year drinkability.',
            [('EU PDO', 'Slovenian traditional-term PDO registered on EU eAmbrosia (PDO-SI-A1576)')],
            [EU_BELO]
        ),
        'search': ['Belokranjec', 'PTP Belokranjec'],
    },
    'si-bizeljcan': {
        'year': None,
        'history': (
            'Bizeljčan is a traditional-blend PDO from Bizeljsko Sremič in eastern Slovenia (EU PDO-SI-A1520). Made as both a dry light-ruby red blend (which may include white grapes) and a dry fresh white blend where no single variety dominates.',
            [('EU PDO', 'Slovenian traditional-term PDO registered on EU eAmbrosia (PDO-SI-A1520)')],
            [EU_BIZC]
        ),
        'search': ['Bizeljčan', 'Bizeljcan', 'PTP Bizeljcan'],
    },
    'si-bizeljsko-sremic': {
        'year': None,
        'history': (
            'Bizeljsko Sremič is an eastern Slovenian Posavje PDO along the Sotla and Sava hills bordering Croatia (EU PDO-SI-A0772). Known for fresh blended whites, varietal whites and reds, traditional light-ruby red-and-white blends and sparkling wines.',
            [('EU PDO', 'Slovenian PDO registered on EU eAmbrosia (PDO-SI-A0772)')],
            [EU_BIZS]
        ),
        'search': ['Bizeljsko Sremič', 'Bizeljsko Sremic'],
    },
    'si-cvicek': {
        'year': None,
        'history': (
            'Cviček is a traditional low-alcohol dry light-red blend PDO from Dolenjska in southeastern Slovenia (EU PDO-SI-A1561). Blended from red Žametovka and Modra Frankinja with white Kraljevina and Laški Rizling, it is crisp, berry-fruited and lightly tannic.',
            [('EU PDO', 'Slovenian traditional-term PDO registered on EU eAmbrosia (PDO-SI-A1561)')],
            [EU_CVIC]
        ),
        'search': ['Cviček', 'Cvicek', 'PTP Cvicek'],
    },
    'si-metliska-crnina': {
        'year': None,
        'history': (
            'Metliška črnina is a traditional dry red-blend PDO from Bela krajina around Metlika in southeastern Slovenia (EU PDO-SI-A1579). Blended from Modra Frankinja, Žametovka, Modri Pinot, Gamay, Portugalka and Zweigelt, it shows intense ruby colour and balanced, moderately rich tannins.',
            [('EU PDO', 'Slovenian traditional-term PDO registered on EU eAmbrosia (PDO-SI-A1579)')],
            [EU_METL]
        ),
        'search': ['Metliška črnina', 'Metliska crnina', 'PTP Metliska crnina'],
    },
    'si-prekmurje': {
        'year': None,
        'history': (
            'Prekmurje is Slovenia’s northeasternmost Podravje PDO in the Goričko and Lendava hills bordering Austria and Hungary (EU PDO-SI-A0769). Vineyards yield fresh, aromatic high-extract whites alongside late-harvest, ice and noble-rot sweet selections and reds.',
            [('EU PDO', 'Slovenian PDO registered on EU eAmbrosia (PDO-SI-A0769)')],
            [EU_PREK]
        ),
        'search': ['Prekmurje', 'PDO Prekmurje'],
    },
    'si-teran': {
        'year': None,
        'history': (
            'Teran is a traditional dry red PDO made exclusively from Refošk on the iron-rich red terra rossa soils of the Kras plateau in western Slovenia (EU PDO-SI-A1581). Intense ruby-violet wines show forest-fruit aromas, high polyphenols and characteristic lactic-acid freshness.',
            [('EU PDO', 'Slovenian traditional-term PDO registered on EU eAmbrosia (PDO-SI-A1581)')],
            [EU_TERA]
        ),
        'search': ['Teran Kras', 'Kras Teran', 'PTP Teran'],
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
    for rid, x in G60.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in G60.items():
        apply(rid, x)
    search_names()
    print(len(G60), 'regions')
