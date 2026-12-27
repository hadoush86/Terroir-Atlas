"""Tier 10, tenth list (Non-Italy EU 186), group 63 (27 Dec 2026): Bulgaria II — final 24 Bulgarian PDOs (1,097 curated total — Tenth List 9/9 COMPLETE; all non-Italy EU data/somm regions complete).

Run after t10_bg1_g62.py, before build_curated.py. Safe to run again: every value is set, not appended.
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

EU_PLEV = EAMB('PDO-BG-A1477', 'Плевен / Pleven')
EU_PLOV = EAMB('PDO-BG-A1297', 'Пловдив / Plovdiv')
EU_POMO = EAMB('PDO-BG-A0430', 'Поморие / Pomorie')
EU_RUSE = EAMB('PDO-BG-A1425', 'Русе / Ruse')
EU_SAKA = EAMB('PDO-BG-A0013', 'Сакар / Sakar')
EU_SAND = EAMB('PDO-BG-A1006', 'Сандански / Sandanski')
EU_SEPT = EAMB('PDO-BG-A1185', 'Септември / Septemvri')
EU_SHIV = EAMB('PDO-BG-A1391', 'Шивачево / Shivachevo')
EU_SHUM = EAMB('PDO-BG-A0997', 'Шумен / Shumen')
EU_SLAV = EAMB('PDO-BG-A1008', 'Славянци / Slavyantsi')
EU_SLIV = EAMB('PDO-BG-A1190', 'Сливен / Sliven')
EU_STAM = EAMB('PDO-BG-A1487', 'Стамболово / Stambolovo')
EU_SZAG = EAMB('PDO-BG-A1394', 'Стара Загора / Stara Zagora')
EU_SUHI = EAMB('PDO-BG-A1018', 'Сухиндол / Suhindol')
EU_SUNG = EAMB('PDO-BG-A1489', 'Сунгурларе / Sungurlare')
EU_SVIS = EAMB('PDO-BG-A0957', 'Свищов / Svishtov')
EU_TARG = EAMB('PDO-BG-A1439', 'Търговище / Targovishte')
EU_VARB = EAMB('PDO-BG-A0370', 'Върбица / Varbitsa')
EU_VARN = EAMB('PDO-BG-A1032', 'Варна / Varna')
EU_VPRE = EAMB('PDO-BG-A0885', 'Велики Преслав / Veliki Preslav')
EU_VIDI = EAMB('PDO-BG-A1346', 'Видин / Vidin')
EU_VRAT = EAMB('PDO-BG-A0955', 'Враца / Vratsa')
EU_YAMB = EAMB('PDO-BG-A1179', 'Ямбол / Yambol')
EU_YCHE = EAMB('PDO-BG-A1347', 'Южно Черноморие / Yuzhno Chernomorie')

G63 = {
    'bg-pleven': {
        'year': None,
        'history': (
            'Pleven (Плевен) is a central Danubian Plain PDO in Pleven Province, northern Bulgaria (EU PDO-BG-A1477). It covers citrus-fresh Chardonnay, sweet-spiced Gamza, Merlot and Cabernet Sauvignon reds with soft tannins, and juicy cherry rosé.',
            [('EU PDO', 'Bulgarian PDO registered on EU eAmbrosia (PDO-BG-A1477)')],
            [EU_PLEV]
        ),
        'search': ['Pleven', 'Плевен'],
    },
    'bg-plovdiv': {
        'year': None,
        'history': (
            'Plovdiv (Пловдив) is a central Thracian Lowland PDO in Plovdiv Province, southern Bulgaria (EU PDO-BG-A1297). Warm alluvial and foothill sites produce Vrachanski Misket and oaked Chardonnay alongside Mavrud, Rubin, Syrah, Merlot, Cabernet Sauvignon and light Pamid.',
            [('EU PDO', 'Bulgarian PDO registered on EU eAmbrosia (PDO-BG-A1297)')],
            [EU_PLOV]
        ),
        'search': ['Plovdiv', 'Пловдив'],
    },
    'bg-pomorie': {
        'year': None,
        'history': (
            'Pomorie (Поморие) is a southern Black Sea coastal PDO in Burgas Province, eastern Bulgaria (EU PDO-BG-A0430). Maritime breezes shape mineral Chardonnay and floral Muscat Ottonel alongside structured Merlot, Cabernet Sauvignon and fresh berry rosé.',
            [('EU PDO', 'Bulgarian PDO registered on EU eAmbrosia (PDO-BG-A0430)')],
            [EU_POMO]
        ),
        'search': ['Pomorie', 'Поморие'],
    },
    'bg-ruse': {
        'year': None,
        'history': (
            'Ruse (Русе) is a northeastern Danubian Plain PDO along the Danube in Ruse Province, northern Bulgaria (EU PDO-BG-A1425). It centers on crisp white varietals — Rkatsiteli, Chardonnay, Muscat Ottonel, Dimyat, Riesling, Traminer and Sauvignon Blanc — plus strawberry-toned rosé.',
            [('EU PDO', 'Bulgarian PDO registered on EU eAmbrosia (PDO-BG-A1425)')],
            [EU_RUSE]
        ),
        'search': ['Ruse', 'Русе', 'Rousse'],
    },
    'bg-sakar': {
        'year': None,
        'history': (
            'Sakar (Сакар) is a southeastern Bulgarian PDO across the warm Sakar Mountains in Haskovo Province (EU PDO-BG-A0013). Rolling granite and alluvial slopes produce dark-fruited Merlot, Cabernet Sauvignon, Cabernet Franc, Syrah and Mavrud alongside Sauvignon Blanc, Chardonnay, Viognier and rosé.',
            [('EU PDO', 'Bulgarian PDO registered on EU eAmbrosia (PDO-BG-A0013)')],
            [EU_SAKA]
        ),
        'search': ['Sakar', 'Сакар'],
    },
    'bg-sandanski': {
        'year': None,
        'history': (
            'Sandanski (Сандански) is a southwestern Struma Valley PDO in Blagoevgrad Province, Bulgaria (EU PDO-BG-A1006). Warm Mediterranean-influenced hillsides yield deeply coloured, extractive Cabernet Sauvignon with black forest fruit and spice plus fruity strawberry-raspberry rosé.',
            [('EU PDO', 'Bulgarian PDO registered on EU eAmbrosia (PDO-BG-A1006)')],
            [EU_SAND]
        ),
        'search': ['Sandanski', 'Сандански'],
    },
    'bg-septemvri': {
        'year': None,
        'history': (
            'Septemvri (Септември) is a western Thracian Lowland red-wine PDO in Pazardzhik Province, southern Bulgaria (EU PDO-BG-A1185). It covers ruby-red Cabernet Sauvignon and Mavrud with pronounced black forest fruit, pepper, vanilla and smoke notes.',
            [('EU PDO', 'Bulgarian PDO registered on EU eAmbrosia (PDO-BG-A1185)')],
            [EU_SEPT]
        ),
        'search': ['Septemvri', 'Септември'],
    },
    'bg-shivachevo': {
        'year': None,
        'history': (
            'Shivachevo (Шивачево) is a Sub-Balkan PDO in Sliven Province, central-eastern Bulgaria (EU PDO-BG-A1391). Foothill slopes yield fresh Chardonnay, Sauvignon Blanc and Muscat Ottonel whites, strawberry-raspberry rosé, and Cabernet Sauvignon, Merlot and light Pamid reds.',
            [('EU PDO', 'Bulgarian PDO registered on EU eAmbrosia (PDO-BG-A1391)')],
            [EU_SHIV]
        ),
        'search': ['Shivachevo', 'Шивачево'],
    },
    'bg-shumen': {
        'year': None,
        'history': (
            'Shumen (Шумен) is a northeastern Bulgarian PDO on the Shumen Plateau in Shumen Province (EU PDO-BG-A0997). It produces crisp, aromatic Chardonnay, Riesling, Sauvignon Blanc and Muscat Ottonel alongside mint-and-raspberry Merlot and mocha-vanilla Cabernet Sauvignon.',
            [('EU PDO', 'Bulgarian PDO registered on EU eAmbrosia (PDO-BG-A0997)')],
            [EU_SHUM]
        ),
        'search': ['Shumen', 'Шумен'],
    },
    'bg-slavyantsi': {
        'year': None,
        'history': (
            'Slavyantsi (Славянци) is an eastern Sub-Balkan white-wine PDO in the Sungurlare valley, Burgas Province, Bulgaria (EU PDO-BG-A1008). It is dedicated to concentrated, deep-golden oak-aged Chardonnay with smoke, spice, wax, vanilla and nutty notes.',
            [('EU PDO', 'Bulgarian PDO registered on EU eAmbrosia (PDO-BG-A1008)')],
            [EU_SLAV]
        ),
        'search': ['Slavyantsi', 'Славянци'],
    },
    'bg-sliven': {
        'year': None,
        'history': (
            'Sliven (Сливен) is a Sub-Balkan PDO at the southern foot of the eastern Balkan Mountains in Sliven Province, Bulgaria (EU PDO-BG-A1190). It covers Chardonnay, Aligoté and Dimyat whites alongside soft, fruity reds from local Shevka, Pamid, Pinot Noir, Merlot and Cabernet Sauvignon.',
            [('EU PDO', 'Bulgarian PDO registered on EU eAmbrosia (PDO-BG-A1190)')],
            [EU_SLIV]
        ),
        'search': ['Sliven', 'Сливен'],
    },
    'bg-stambolovo': {
        'year': None,
        'history': (
            'Stambolovo (Стамболово) is an eastern Rhodope PDO in Haskovo Province, southern Bulgaria (EU PDO-BG-A1487). Warm southern slopes yield muscat-scented Tamyanka, strawberry rosé, light Pamid and rich, soft-tannined Cabernet Sauvignon and Merlot.',
            [('EU PDO', 'Bulgarian PDO registered on EU eAmbrosia (PDO-BG-A1487)')],
            [EU_STAM]
        ),
        'search': ['Stambolovo', 'Стамболово'],
    },
    'bg-stara-zagora': {
        'year': None,
        'history': (
            'Stara Zagora (Стара Загора) is a central Thracian Lowland PDO on the southern slopes of Sredna Gora, Bulgaria (EU PDO-BG-A1394). It produces full Rkatsiteli and oak-integrated Chardonnay, spiced rosé, and ripe-tannined Cabernet Sauvignon, Merlot, Syrah and Mavrud.',
            [('EU PDO', 'Bulgarian PDO registered on EU eAmbrosia (PDO-BG-A1394)')],
            [EU_SZAG]
        ),
        'search': ['Stara Zagora', 'Стара Загора'],
    },
    'bg-suhindol': {
        'year': None,
        'history': (
            'Suhindol (Сухиндол) is a central Danubian Plain PDO in Veliko Tarnovo Province, northern Bulgaria (EU PDO-BG-A1018). Volcanic and clay hills focus on extractive, velvety Gamza, Cabernet Sauvignon and Merlot reds plus raspberry-and-cherry rosé.',
            [('EU PDO', 'Bulgarian PDO registered on EU eAmbrosia (PDO-BG-A1018)')],
            [EU_SUHI]
        ),
        'search': ['Suhindol', 'Сухиндол'],
    },
    'bg-sungurlare': {
        'year': None,
        'history': (
            'Sungurlare (Сунгурларе) is an eastern Sub-Balkan valley PDO in Burgas Province, Bulgaria (EU PDO-BG-A1489). Mountain-sheltered slopes yield floral Misket Cherven, Sauvignon Blanc and Riesling whites, strawberry-raspberry rosé, and soft-tannined Merlot, Syrah, Pinot Noir and Cabernet Sauvignon.',
            [('EU PDO', 'Bulgarian PDO registered on EU eAmbrosia (PDO-BG-A1489)')],
            [EU_SUNG]
        ),
        'search': ['Sungurlare', 'Сунгурларе'],
    },
    'bg-svishtov': {
        'year': None,
        'history': (
            'Svishtov (Свищов) is a Danubian Plain PDO along the Danube loess hills of Veliko Tarnovo Province, northern Bulgaria (EU PDO-BG-A0957). It produces deep-ruby, supple Cabernet Sauvignon, Merlot and Gamza reds with raspberry notes plus deep-raspberry rosé.',
            [('EU PDO', 'Bulgarian PDO registered on EU eAmbrosia (PDO-BG-A0957)')],
            [EU_SVIS]
        ),
        'search': ['Svishtov', 'Свищов'],
    },
    'bg-targovishte': {
        'year': None,
        'history': (
            'Targovishte (Търговище) is a northeastern Bulgarian white-wine PDO in Targovishte Province (EU PDO-BG-A1439). Cool continental hills yield mineral, fruity whites from Sauvignon Blanc, Rkatsiteli, Muscat Ottonel, Traminer, Italian and Rhine Riesling, plus oak-aged Chardonnay and Dimyat.',
            [('EU PDO', 'Bulgarian PDO registered on EU eAmbrosia (PDO-BG-A1439)')],
            [EU_TARG]
        ),
        'search': ['Targovishte', 'Търговище'],
    },
    'bg-varbitsa': {
        'year': None,
        'history': (
            'Varbitsa (Върбица) is an eastern Balkan foothills red-wine PDO in Shumen Province, northeastern Bulgaria (EU PDO-BG-A0370). It covers a single dry, intensely ruby Cabernet Sauvignon marked by sour cherry and lingonberry fruit.',
            [('EU PDO', 'Bulgarian PDO registered on EU eAmbrosia (PDO-BG-A0370)')],
            [EU_VARB]
        ),
        'search': ['Varbitsa', 'Върбица'],
    },
    'bg-varna': {
        'year': None,
        'history': (
            'Varna (Варна) is a Black Sea coastal PDO in Varna Province, northeastern Bulgaria (EU PDO-BG-A1032). Maritime air shapes crisp Rkatsiteli, Ugni Blanc, Dimyat, Muscat Ottonel and oaked Chardonnay whites alongside full Merlot and Cabernet Sauvignon reds and berry rosé.',
            [('EU PDO', 'Bulgarian PDO registered on EU eAmbrosia (PDO-BG-A1032)')],
            [EU_VARN]
        ),
        'search': ['Varna', 'Варна'],
    },
    'bg-veliki-preslav': {
        'year': None,
        'history': (
            'Veliki Preslav (Велики Преслав) is a northeastern Bulgarian PDO in Shumen Province (EU PDO-BG-A0885). It centers on fresh citrus-and-stone-fruit Chardonnay, Sauvignon Blanc, Riesling, Dimyat, Traminer and Rkatsiteli whites alongside oaked Merlot and Cabernet Sauvignon.',
            [('EU PDO', 'Bulgarian PDO registered on EU eAmbrosia (PDO-BG-A0885)')],
            [EU_VPRE]
        ),
        'search': ['Veliki Preslav', 'Велики Преслав'],
    },
    'bg-vidin': {
        'year': None,
        'history': (
            'Vidin (Видин) is a northwestern Danubian Plain PDO along the Danube in Vidin Province, Bulgaria (EU PDO-BG-A1346). It produces floral, apple-toned Aligoté, Ugni Blanc, Muscat Ottonel, Rkatsiteli, Riesling and Chardonnay whites alongside lively rosé and soft blackcurrant Cabernet Sauvignon.',
            [('EU PDO', 'Bulgarian PDO registered on EU eAmbrosia (PDO-BG-A1346)')],
            [EU_VIDI]
        ),
        'search': ['Vidin', 'Видин'],
    },
    'bg-vratsa': {
        'year': None,
        'history': (
            'Vratsa (Враца) is a northwestern Balkan-foothill PDO in Vratsa Province, Bulgaria (EU PDO-BG-A0955). Limestone slopes yield rose-and-cinnamon scented Misket Vrachanski white alongside forest-berry Merlot and Cabernet Sauvignon reds with vanilla and chocolate notes.',
            [('EU PDO', 'Bulgarian PDO registered on EU eAmbrosia (PDO-BG-A0955)')],
            [EU_VRAT]
        ),
        'search': ['Vratsa', 'Враца'],
    },
    'bg-yambol': {
        'year': None,
        'history': (
            'Yambol (Ямбол) is an eastern Thracian Lowland PDO in Yambol Province, southeastern Bulgaria (EU PDO-BG-A1179). Warm Tundzha-valley slopes yield soft-tannined Cabernet Sauvignon, Merlot, Cabernet Franc, Petit Verdot and Syrah reds plus oaked Chardonnay, Tamyanka and Muscat Ottonel.',
            [('EU PDO', 'Bulgarian PDO registered on EU eAmbrosia (PDO-BG-A1179)')],
            [EU_YAMB]
        ),
        'search': ['Yambol', 'Ямбол'],
    },
    'bg-yuzhno-chernomorie': {
        'year': None,
        'history': (
            'Yuzhno Chernomorie (Южно Черноморие, Southern Black Sea Coast) is a coastal white-wine PDO in Burgas Province, eastern Bulgaria (EU PDO-BG-A1347). Maritime breezes shape aromatic Dimyat, Misket Cherven, Muscat Ottonel, Rkatsiteli, Sauvignon Blanc, Traminer, Chardonnay and Ugni Blanc.',
            [('EU PDO', 'Bulgarian PDO registered on EU eAmbrosia (PDO-BG-A1347)')],
            [EU_YCHE]
        ),
        'search': ['Yuzhno Chernomorie', 'Южно Черноморие', 'Southern Black Sea Coast'],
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
    for rid, x in G63.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in G63.items():
        apply(rid, x)
    search_names()
    print(len(G63), 'regions')
