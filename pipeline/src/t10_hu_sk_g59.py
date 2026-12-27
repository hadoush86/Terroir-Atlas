"""Tier 10, tenth list (Non-Italy EU 186), group 59 (27 Dec 2026): Hungary & Slovakia — final 17 Hungary + 3 Slovakia PDOs (999 curated total — completes all HU & SK data/somm regions).

Run after t10_gr_g58.py, before build_curated.py. Safe to run again: every value is set, not appended.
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

EU_BFV = EAMB('PDO-HU-A1509', 'Balaton-felvidék')
EU_BUK = EAMB('PDO-HU-A1500', 'Bükk')
EU_CSO = EAMB('PDO-HU-A1383', 'Csongrád')
EU_DEB = EAMB('PDO-HU-A1373', 'Debrői Hárslevelű')
EU_DUN = EAMB('PDO-HU-A1345', 'Duna')
EU_HAJ = EAMB('PDO-HU-A1388', 'Hajós-Baja')
EU_IZS = EAMB('PDO-HU-A1341', 'Izsáki Arany Sárfehér')
EU_KAL = EAMB('PDO-HU-A1505', 'Káli')
EU_KUN = EAMB('PDO-HU-A1332', 'Kunság')
EU_MOR = EAMB('PDO-HU-A1333', 'Mór')
EU_NES = EAMB('PDO-HU-A1335', 'Neszmély')
EU_PAN = EAMB('PDO-HU-A1380', 'Pannon')
EU_PHA = EAMB('PDO-HU-A1338', 'Pannonhalma')
EU_PEC = EAMB('PDO-HU-A1385', 'Pécs')
EU_TIH = EAMB('PDO-HU-A1503', 'Tihany')
EU_TOL = EAMB('PDO-HU-A1353', 'Tolna')
EU_ZAL = EAMB('PDO-HU-A1502', 'Zala')
EU_KPE = EAMB('PDO-SK-A1598', 'Karpatská perla')
EU_STR = EAMB('PDO-SK-A1355', 'Stredoslovenská')
EU_VYC = EAMB('PDO-SK-A1354', 'Východoslovenská')

G59 = {
    'hu-balaton-felvidek': {
        'year': None,
        'history': (
            'Balaton-felvidék is a northern Lake Balaton volcanic-hillside PDO in western Hungary (EU PDO-HU-A1509). Mineral, white-flower Olaszrizling, Furmint and Chardonnay whites sit alongside acid-driven, spicy Kékfrankos and Zweigelt reds, unoaked rosés and lively semi-sparkling wines.',
            [('EU PDO', 'Hungarian PDO registered on EU eAmbrosia (PDO-HU-A1509)')],
            [EU_BFV]
        ),
        'search': ['Balaton-felvidék', 'Balaton-felvidek', 'Balaton Uplands'],
    },
    'hu-bukk': {
        'year': None,
        'history': (
            'Bükk is a northern Hungarian foothill PDO along the southern slopes of the Bükk Mountains east of Eger (EU PDO-HU-A1500). Cool foothill vineyards yield fresh, lively whites (dry to sweet), crisp rosés and velvety, spiced Kékfrankos, Zweigelt and Cabernet reds.',
            [('EU PDO', 'Hungarian PDO registered on EU eAmbrosia (PDO-HU-A1500)')],
            [EU_BUK]
        ),
        'search': ['Bükk', 'Bukk', 'Bükki'],
    },
    'hu-csongrad': {
        'year': None,
        'history': (
            'Csongrád is a Great Plain PDO along the Tisza river in southeastern Hungary (EU PDO-HU-A1383). Sandy plain vineyards produce fresh, unoaked floral whites (dry to sweet), light rosés and early-drinking fruity Kadarka, Kékfrankos and Zweigelt reds.',
            [('EU PDO', 'Hungarian PDO registered on EU eAmbrosia (PDO-HU-A1383)')],
            [EU_CSO]
        ),
        'search': ['Csongrád', 'Csongrad', 'Csongrádi'],
    },
    'hu-debroi-harslevelu': {
        'year': None,
        'history': (
            'Debrői Hárslevelű is a white-only PDO around Aldebrő and Feldebrő on the foothills of the Mátra in northern Hungary (EU PDO-HU-A1373). Focused on Hárslevelű, its Classicus and fuller Superior tiers span dry to sweet styles with linden blossom, ripe apricot and honey.',
            [('EU PDO', 'Hungarian PDO registered on EU eAmbrosia (PDO-HU-A1373)')],
            [EU_DEB]
        ),
        'search': ['Debrői Hárslevelű', 'Debroi Harslevelu'],
    },
    'hu-duna': {
        'year': None,
        'history': (
            'Duna is a broad regional PDO across Hungary’s Danube–Tisza interfluve plains (EU PDO-HU-A1345). It covers fresh whites, light rosés, siller and velvety reds from dry to sweet across native varieties such as Cserszegi Fűszeres, Ezerjó, Kadarka and Kékfrankos alongside international grapes.',
            [('EU PDO', 'Hungarian PDO registered on EU eAmbrosia (PDO-HU-A1345)')],
            [EU_DUN]
        ),
        'search': ['Duna', 'Dunai', 'Duna PDO'],
    },
    'hu-hajos-baja': {
        'year': None,
        'history': (
            'Hajós-Baja is a southern Great Plain loess-ridge PDO in Bács-Kiskun county, southern Hungary (EU PDO-HU-A1388). Vineyards yield floral, soft-acid whites, unoaked fruity rosés, youthful to barrel-aged Cabernet, Kékfrankos and Kadarka reds, and fresh sparkling wines.',
            [('EU PDO', 'Hungarian PDO registered on EU eAmbrosia (PDO-HU-A1388)')],
            [EU_HAJ]
        ),
        'search': ['Hajós-Baja', 'Hajos-Baja'],
    },
    'hu-izsaki-arany-sarfeher': {
        'year': None,
        'history': (
            'Izsáki Arany Sárfehér is a single-variety white PDO around Izsák in Hungary’s Great Plain (EU PDO-HU-A1341). Native Arany Sárfehér produces pale, crisp dry and medium-dry whites with discreet quince, wild-pear and meadow-flower notes and lively acidity.',
            [('EU PDO', 'Hungarian PDO registered on EU eAmbrosia (PDO-HU-A1341)')],
            [EU_IZS]
        ),
        'search': ['Izsáki Arany Sárfehér', 'Izsaki Arany Sarfeher'],
    },
    'hu-kali': {
        'year': None,
        'history': (
            'Káli is a volcanic basin PDO within the northern Lake Balaton uplands of western Hungary (EU PDO-HU-A1505). Basanite and volcanic soils lend a saline, almond-bitter finish to dry whites, rosés and reds, capped by barrel-aged Királyi and sweet Királyi Főbor tiers.',
            [('EU PDO', 'Hungarian PDO registered on EU eAmbrosia (PDO-HU-A1505)')],
            [EU_KAL]
        ),
        'search': ['Káli', 'Kali', 'Káli Basin'],
    },
    'hu-kunsag': {
        'year': None,
        'history': (
            'Kunság is Hungary’s largest Great Plain PDO between the Danube and Tisza rivers (EU PDO-HU-A1332). Sandy soils produce light, fresh whites, rosés, siller and youthful reds alongside late-harvest, shrivelled-grape, ice and sparkling wines.',
            [('EU PDO', 'Hungarian PDO registered on EU eAmbrosia (PDO-HU-A1332)')],
            [EU_KUN]
        ),
        'search': ['Kunság', 'Kunsag', 'Kunsági'],
    },
    'hu-mor': {
        'year': None,
        'history': (
            'Mór is a cool, breezy Transdanubian foothill PDO between the Vértes and Bakony hills in northwestern Hungary (EU PDO-HU-A1333). Native Ezerjó, Olaszrizling and Zöld Veltelini yield crisp, unoaked whites and, in ripe vintages, high-acid golden dessert wines alongside light rosés and primeur reds.',
            [('EU PDO', 'Hungarian PDO registered on EU eAmbrosia (PDO-HU-A1333)')],
            [EU_MOR]
        ),
        'search': ['Mór', 'Mor', 'Móri'],
    },
    'hu-neszmely': {
        'year': None,
        'history': (
            'Neszmély is a Danube-bend hillside PDO in northern Transdanubia, Hungary (EU PDO-HU-A1335). Cool river breezes shape crisp, unoaked aromatic whites alongside fresh rosés, youthful reds and bottle-fermented white sparkling wines.',
            [('EU PDO', 'Hungarian PDO registered on EU eAmbrosia (PDO-HU-A1335)')],
            [EU_NES]
        ),
        'search': ['Neszmély', 'Neszmely', 'Neszmélyi'],
    },
    'hu-pannon': {
        'year': None,
        'history': (
            'Pannon is a southern Transdanubian regional PDO encompassing the warmer wine hills of southwestern Hungary (EU PDO-HU-A1380). Permitted varieties span Kékfrankos, Kadarka, Cabernet, Merlot, Olaszrizling, Rajnai Rizling and Cirfandli.',
            [('EU PDO', 'Hungarian PDO registered on EU eAmbrosia (PDO-HU-A1380)')],
            [EU_PAN]
        ),
        'search': ['Pannon', 'Pannon PDO'],
    },
    'hu-pannonhalma': {
        'year': None,
        'history': (
            'Pannonhalma is a hillside PDO around the historic abbey hills south of Győr in northwestern Hungary (EU PDO-HU-A1338). Loess and clay hills yield peach-and-citrus whites, fresh low-tannin rosés, berry-to-plum reds, plus ice wine and noble-rot Főbor.',
            [('EU PDO', 'Hungarian PDO registered on EU eAmbrosia (PDO-HU-A1338)')],
            [EU_PHA]
        ),
        'search': ['Pannonhalma', 'Pannonhalmi'],
    },
    'hu-pecs': {
        'year': None,
        'history': (
            'Pécs is a warm southern Transdanubian PDO on the southern slopes of the Mecsek Mountains in Hungary (EU PDO-HU-A1385). Sun-drenched hillsides produce full-bodied whites—including local Cirfandli and Furmint—fresh rosés and lively, Mediterranean-toned reds.',
            [('EU PDO', 'Hungarian PDO registered on EU eAmbrosia (PDO-HU-A1385)')],
            [EU_PEC]
        ),
        'search': ['Pécs', 'Pecs', 'Mecsekalja'],
    },
    'hu-tihany': {
        'year': None,
        'history': (
            'Tihany is a red-and-rosé volcanic peninsula PDO jutting into Lake Balaton in western Hungary (EU PDO-HU-A1503). Lake-moderated slopes yield crisp, pale rosés and skin-fermented, barrel-aged Kékfrankos, Zweigelt, Pinot Noir, Merlot and Cabernet reds.',
            [('EU PDO', 'Hungarian PDO registered on EU eAmbrosia (PDO-HU-A1503)')],
            [EU_TIH]
        ),
        'search': ['Tihany', 'Tihanyi'],
    },
    'hu-tolna': {
        'year': None,
        'history': (
            'Tolna is a rolling loess-hill PDO in southern Transdanubia north of Szekszárd, Hungary (EU PDO-HU-A1353). It produces fruity, varietal whites (dry to sweet), unoaked rosés and smooth to velvety red-and-black-berry Kékfrankos, Kadarka, Zweigelt and Cabernet reds.',
            [('EU PDO', 'Hungarian PDO registered on EU eAmbrosia (PDO-HU-A1353)')],
            [EU_TOL]
        ),
        'search': ['Tolna', 'Tolnai'],
    },
    'hu-zala': {
        'year': None,
        'history': (
            'Zala is a hilly western Hungarian PDO west of Lake Balaton (EU PDO-HU-A1502). Vineyards yield light, fresh whites and fuller cellar-aged whites, fruity rosés and siller, cherry-and-plum to barrel-aged reds, plus sparkling and semi-sparkling wines.',
            [('EU PDO', 'Hungarian PDO registered on EU eAmbrosia (PDO-HU-A1502)')],
            [EU_ZAL]
        ),
        'search': ['Zala', 'Zalai'],
    },
    'sk-karpatska-perla': {
        'year': None,
        'history': (
            'Karpatská perla is a Slovak PDO for blended still white, rosé and red wines plus bottle- or tank-fermented sparkling wines (EU PDO-SK-A1598). Traditional Carpathian varieties include Veltlínske zelené, Rizling rýnsky, Rizling vlašský, Frankovka modrá and Svätovavrinecké.',
            [('EU PDO', 'Slovak PDO registered on EU eAmbrosia (PDO-SK-A1598)')],
            [EU_KPE]
        ),
        'search': ['Karpatská perla', 'Karpatska perla'],
    },
    'sk-stredoslovenska': {
        'year': None,
        'history': (
            'Stredoslovenská is the Central Slovak wine-region PDO along southern volcanic foothills and river valleys (EU PDO-SK-A1355). It spans quality, Kabinett, late-harvest and selected-bunch still whites, rosés and reds plus fresh, fine-bubbled Sekts.',
            [('EU PDO', 'Slovak wine-region PDO registered on EU eAmbrosia (PDO-SK-A1355)')],
            [EU_STR]
        ),
        'search': ['Stredoslovenská', 'Stredoslovenska', 'Central Slovakia wine'],
    },
    'sk-vychodoslovenska': {
        'year': None,
        'history': (
            'Východoslovenská is the Eastern Slovak wine-region PDO along the Vihorlat volcanic hills and eastern plains (EU PDO-SK-A1354). Ripe-fruited, fresh-acid quality and predicate whites, rosés and reds sit alongside harmonious, fine-perlage Sekts.',
            [('EU PDO', 'Slovak wine-region PDO registered on EU eAmbrosia (PDO-SK-A1354)')],
            [EU_VYC]
        ),
        'search': ['Východoslovenská', 'Vychodoslovenska', 'Eastern Slovakia wine'],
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
    for rid, x in G59.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in G59.items():
        apply(rid, x)
    search_names()
    print(len(G59), 'regions')
