"""Tier 7, seventh list, group 39 (27 Dec 2026): eighteen Central/Eastern Europe, Med, Caucasus & Asia appellations (635 curated total).

Austria (2): Rosalia, Steiermark. Germany (1): Würzburger Stein-Berg. Switzerland (1): Bielersee / Lac de Bienne.
Hungary (2): Mátra, Balatonboglár. Slovenia (1): Dolenjska. Croatia (1): Srednja i Južna Dalmacija.
Czechia (1): Velkopavlovická. Slovakia (1): Južnoslovenská. Romania (1): Târnave. Bulgaria (1): Chernomorski rayon.
Greece (2): Patra, Siteia. Cyprus (1): Laona Akama. Georgia (1): Gurjaani. Moldova (1): Stefan Voda. Japan (1): Osaka.

Run after t7_iberia_eu7.py, before build_curated.py. Safe to run again: every value is set, not appended.
All official registers cited here were read on 27 December 2026.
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
BLW_CH = S(
    'https://www.blw.admin.ch/en/wine',
    'Swiss wine AOC register — Bern (Bielersee / Lac de Bienne)',
    'Federal Office for Agriculture (FOAG / BLW), Switzerland'
)
GE_SAK = S(
    'https://www.sakpatenti.gov.ge/en/state_registry/',
    'Gurjaani PDO (Sakpatenti AO No. 5, registered 2005)',
    'National Intellectual Property Center of Georgia (Sakpatenti)'
)
MD_AGE = S(
    'https://db.agepi.md/GeogrIndications/Details/4',
    'Stefan Voda PGI (AGEPI IG-4, registered 2013)',
    'State Agency on Intellectual Property of the Republic of Moldova (AGEPI)'
)
JP_NTA = S(
    'https://www.nta.go.jp/english/taxes/liquor/gi/index.htm',
    'Geographical Indications for Liquor — Osaka Wine GI (National Tax Agency, Japan)',
    'National Tax Agency (NTA), Japan'
)

EU_ROS = EAMB('PDO-AT-02594', 'Rosalia')
EU_STE = EAMB('PDO-AT-A0225', 'Steiermark')
EU_WSB = EAMB('PDO-DE-02403', 'Würzburger Stein-Berg')
EU_MAT = EAMB('PDO-HU-A1368', 'Mátra')
EU_BBG = EAMB('PDO-HU-A1378', 'Balatonboglár')
EU_DOL = EAMB('PDO-SI-A0871', 'Dolenjska')
EU_SJD = EAMB('PDO-HR-A1661', 'Srednja i Južna Dalmacija')
EU_VPA = EAMB('PDO-CZ-A0896', 'Velkopavlovická')
EU_JSL = EAMB('PDO-SK-A1356', 'Južnoslovenská')
EU_TAR = EAMB('PDO-RO-A0365', 'Târnave')
EU_CHR = EAMB('PDO-BG-A1392', 'Черноморски район (Chernomorski rayon)')
EU_PAT = EAMB('PDO-GR-A1239', 'Πάτρα (Patra)')
EU_SIT = EAMB('PDO-GR-A1613', 'Σητεία (Siteia)')
EU_LAK = EAMB('PDO-CY-A1626', 'Λαόνα Ακάμα (Laona Akama)')

CEE_MED_ASIA7 = {
    'at-rosalia': {
        'year': (2018, 'Rosalia DAC recognised in Austria (2018); EU PDO-AT-02594 registered 19 December 2022', EU_ROS),
        'history': (
            'Rosalia is Austria’s smallest DAC wine region, nestled on the western foothills of the Rosalia Mountains in northern Burgenland near Mattersburg. Recognised as a DAC in 2018 and registered in the EU in 2022 (PDO-AT-02594), it focuses on fruit-driven Blaufränkisch and Zweigelt reds plus dry Rosalia DAC Rosé.',
            [(2018, 'Rosalia recognised as an Austrian DAC'),
             (2022, 'Registered as an EU Protected Designation of Origin (PDO-AT-02594)')],
            [EU_ROS],
        ),
        'search': ['Rosalia', 'Rosalia DAC', 'Burgenland Rosalia'],
    },
    'at-steiermark': {
        'year': None,
        'history': (
            'Steiermark (Styria) is southern Austria’s alpine-and-Illyrian hillside wine region, uniting Südsteiermark, Vulkanland Steiermark and Weststeiermark. Protected in the EU register (PDO-AT-A0225), nearly 70% of its output is crisp, aromatic white wine—from fresh Steirischer Junker to structured single-vineyard Sauvignon Blanc, Morillon and Welschriesling.',
            [(1999, 'EU Protected Designation of Origin protection recorded (PDO-AT-A0225)')],
            [EU_STE],
        ),
        'search': ['Steiermark', 'Styria', 'Steiermark wine'],
    },
    'de-wurzburger-stein-berg': {
        'year': (2020, 'Registered as an EU Protected Designation of Origin on 24 November 2020 (PDO-DE-02403)', EU_WSB),
        'history': (
            'Würzburger Stein-Berg is a historic, single-vineyard-level EU PDO overlooking the Main river north of Würzburg in Franconia (Franken), Germany, carved into warm, steep shell-limestone (Muschelkalk) terraces. Registered in 2020 (PDO-DE-02403), it is restricted to low-yield dry Riesling, Silvaner and Weissburgunder (Pinot Blanc).',
            [(2020, 'Registered as an EU Protected Designation of Origin (24 November 2020, PDO-DE-02403)')],
            [EU_WSB],
        ),
        'search': ['Wurzburger Stein-Berg', 'Würzburger Stein-Berg', 'Stein-Berg Franken'],
    },
    'ch-bielersee-lac-de-bienne': {
        'year': None,
        'history': (
            'Bielersee (Lac de Bienne) sits along the sunlit, south-east-facing Jurassic limestone slopes above Lake Biel in the canton of Bern, Switzerland. Part of the Swiss Three Lakes wine area, it is governed under Canton Bern AOC rules and is centred on crisp Chasselas and refined Pinot Noir.',
            [],
            [BLW_CH],
        ),
        'search': ['Bielersee', 'Lac de Bienne', 'Lake Biel wine'],
    },
    'hu-matra': {
        'year': None,
        'history': (
            'Mátra is Hungary’s largest hillside wine region, spread along the southern volcanic slopes of the Mátra Mountains north-east of Budapest. Protected in the EU register (PDO-HU-A1368), it excels in fresh, aromatic unoaked whites, crisp rosés and supple, balanced reds.',
            [(2006, 'EU Protected Designation of Origin protection recorded (PDO-HU-A1368)')],
            [EU_MAT],
        ),
        'search': ['Matra', 'Mátra', 'Matra wine Hungary'],
    },
    'hu-balatonboglar': {
        'year': None,
        'history': (
            'Balatonboglár occupies the gently rolling loess and sandy-clay hills along the southern shore of Lake Balaton in western Hungary. Protected in the EU register (PDO-HU-A1378), the lake moderates temperatures to yield spicy, fruity whites, vibrant rosés, silky red-berry reds and crisp sparkling wines.',
            [(2006, 'EU Protected Designation of Origin protection recorded (PDO-HU-A1378)')],
            [EU_BBG],
        ),
        'search': ['Balatonboglar', 'Balatonboglár', 'Balatonboglar PDO'],
    },
    'si-dolenjska': {
        'year': None,
        'history': (
            'Dolenjska is a continental river-valley wine district in south-eastern Slovenia along the Krka and Sava valleys, known for its historic pale-ruby Cviček blend alongside Dolenjsko belo whites. Protected in the EU register (PDO-SI-A0871), it produces light, brisk, food-friendly wines.',
            [(2006, 'EU Protected Designation of Origin protection recorded (PDO-SI-A0871)')],
            [EU_DOL],
        ),
        'search': ['Dolenjska', 'Dolenjska PTP', 'Cvicek Slovenia'],
    },
    'hr-srednja-i-juzna-dalmacija': {
        'year': None,
        'history': (
            'Srednja i Južna Dalmacija spans the sun-drenched Adriatic coast, karst hillsides and offshore islands of central and southern Dalmatia in Croatia, from Šibenik and Split down through Pelješac, Korčula and Hvar to Dubrovnik. Protected in the EU register since 2013 (PDO-HR-A1661), it showcases indigenous Plavac Mali, Pošip, Grk and Babić.',
            [(2013, 'EU Protected Designation of Origin protection recorded (1 July 2013, PDO-HR-A1661)')],
            [EU_SJD],
        ),
        'search': ['Srednja i Juzna Dalmacija', 'Srednja i Južna Dalmacija', 'Central and Southern Dalmatia'],
    },
    'cz-velkopavlovicka': {
        'year': None,
        'history': (
            'Velkopavlovická is a major Moravian wine sub-region in southern Czechia surrounding Velké Pavlovice and Brno, planted on deep loess, calcareous clay and sandstone slopes. Protected in the EU register (PDO-CZ-A0896), it is known for floral-fruity aromatic whites, cherry-scented rosés and vibrant Pinot Noir and Frankovka reds.',
            [(2006, 'EU Protected Designation of Origin protection recorded (PDO-CZ-A0896)')],
            [EU_VPA],
        ),
        'search': ['Velkopavlovicka', 'Velkopavlovická', 'Velke Pavlovice wine'],
    },
    'sk-juznoslovenska': {
        'year': None,
        'history': (
            'Južnoslovenská is Slovakia’s warmest wine-growing region, stretching along the northern bank of the Danube near the Hungarian border. Protected in the EU register (PDO-SK-A1356), its long sunshine hours yield extract-rich, aromatic whites, structured reds and traditional sparkling Sekts.',
            [(2006, 'EU Protected Designation of Origin protection recorded (PDO-SK-A1356)')],
            [EU_JSL],
        ),
        'search': ['Juznoslovenska', 'Južnoslovenská', 'South Slovak wine'],
    },
    'ro-tarnave': {
        'year': None,
        'history': (
            'Târnave is the historic heart of Transylvanian white wine in central Romania, set along the Târnava Mare and Târnava Mică river valleys. Protected in the EU register (PDO-RO-A0365), its cool misty autumns preserve bright acidity in Fetească Regală, Fetească Albă, Muscat Ottonel, Traminer and Riesling.',
            [(2007, 'EU Protected Designation of Origin protection recorded (PDO-RO-A0365)')],
            [EU_TAR],
        ),
        'search': ['Tarnave', 'Târnave', 'Tarnave DOC Romania'],
    },
    'bg-chernomorski-rayon': {
        'year': None,
        'history': (
            'Chernomorski rayon (Black Sea Region) spans Bulgaria’s eastern coastal strip and rolling Dobruja hills moderated by maritime breezes. Protected in the EU register (PDO-BG-A1392), it produces crisp white wines from Dimyat, Rkatsiteli and Misket alongside light rosés and varietal reds.',
            [(2007, 'EU Protected Designation of Origin protection recorded (PDO-BG-A1392)')],
            [EU_CHR],
        ),
        'search': ['Chernomorski rayon', 'Black Sea Region Bulgaria', 'Черноморски район'],
    },
    'gr-patra': {
        'year': None,
        'history': (
            'Patra (Πάτρα) is a white-only Greek PDO overlooking the Gulf of Patras in the north-western Peloponnese, dedicated exclusively to the pink-skinned Roditis grape. Protected in the EU register since Greece’s accession (PDO-GR-A1239), it delivers crisp, citrus-and-melon dry to semi-sweet wines.',
            [(1981, 'EU Protected Designation of Origin protection recorded (PDO-GR-A1239)')],
            [EU_PAT],
        ),
        'search': ['Patra', 'Patras PDO', 'Πάτρα'],
    },
    'gr-siteia': {
        'year': None,
        'history': (
            'Siteia (Σητεία) occupies the sun-baked eastern tip of Crete around Sitia on dry limestone hillsides cooled by Aegean winds. Protected in the EU register since 1981 (PDO-GR-A1613), it pairs austerely mineral Vilana whites with Liatiko-led dry and sun-dried sweet reds.',
            [(1981, 'EU Protected Designation of Origin protection recorded (PDO-GR-A1613)')],
            [EU_SIT],
        ),
        'search': ['Siteia', 'Sitia PDO', 'Σητεία'],
    },
    'cy-laona-akama': {
        'year': None,
        'history': (
            'Laona Akama (Λαόνα Ακάμα) covers the high limestone plateau overlooking the Akamas peninsula and Mediterranean Sea in north-western Paphos, Cyprus. Protected in the EU register (PDO-CY-A1626), its elevated vineyards produce crisp, citrus-and-exotic-fruit Xynisteri whites alongside indigenous Maratheftiko reds.',
            [(2006, 'EU Protected Designation of Origin protection recorded (PDO-CY-A1626)')],
            [EU_LAK],
        ),
        'search': ['Laona Akama', 'Λαόνα Ακάμα', 'Akamas Cyprus wine'],
    },
    'ge-gurjaani': {
        'year': None,
        'history': (
            'Gurjaani is a historic white-wine Protected Designation of Origin along the right bank of the Alazani river in Kakheti, eastern Georgia. Registered by Sakpatenti in 2005 (AO No. 5), it produces dry white wines crafted from Rkatsiteli and Kakhuri Mtsvane, including traditional amber qvevri expressions.',
            [(2005, 'Registered as Gurjaani PDO (Sakpatenti AO No. 5)')],
            [GE_SAK],
        ),
        'search': ['Gurjaani', 'Gurjaani PDO', 'გურჯაანი'],
    },
    'md-stefan-voda': {
        'year': None,
        'history': (
            'Stefan Voda is a south-eastern Moldovan Protected Geographical Indication along the lower Dniester river near the Black Sea, where maritime breezes moderate the continental steppe climate. Registered by AGEPI in 2013 (IG-4), it yields ripe, structured reds—including Fetească Neagră and Cabernet Sauvignon—alongside crisp dry whites.',
            [(2013, 'Registered as Stefan Voda PGI (AGEPI IG-4)')],
            [MD_AGE],
        ),
        'search': ['Stefan Voda', 'Ştefan Vodă', 'Stefan Voda PGI Moldova'],
    },
    'jp-osaka': {
        'year': (2021, 'Designated as Japanese Geographical Indication GI “大阪 (Osaka)” for wine by the National Tax Agency on 30 June 2021. The UK register followed on 20 December 2024.', JP_NTA),
        'history': (
            'Osaka is one of Japan’s oldest commercial wine-growing prefectures, centred on the sunny south-west hillsides of the Kongō and Ikoma mountain ranges in southern Osaka. Recognised under Japan’s National Tax Agency Liquor GI system (Osaka Wine), it showcases Delaware, Koshu and Muscat Bailey A alongside European varieties.',
            [(2021, 'Designated as Japanese Geographical Indication GI “大阪 (Osaka)” for wine by the National Tax Agency on 30 June 2021')],
            [JP_NTA],
        ),
        'search': ['Osaka', 'Osaka Wine GI', '大阪ワイン'],
    },
}


def apply(rid, x):
    p = f'data/regions/{rid}.json'
    d = load(p)
    text, dates, src = x['history']
    d['history'] = {'text': text, 'key_dates': [{'year': a, 'event': b} for a, b in dates], 'sources': src}
    if x['year']:
        y, note, s = x['year']
        d['classification']['year_created'] = {'value': y, 'unit': 'year', 'sources': [s], 'note': note}
        if isinstance(d.get('gaps'), dict) and isinstance(d['gaps'].get('items'), list):
            d['gaps']['items'] = [g for g in d['gaps']['items'] if g.get('what') != 'Year the name was first recognised']
    d['completeness']['missing'] = [m for m in d['completeness']['missing'] if m in ('boundary', 'hierarchy')] + ['sommelier layer', 'soil units from an official soil map']
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')


def search_names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, x in CEE_MED_ASIA7.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in CEE_MED_ASIA7.items():
        apply(rid, x)
    search_names()
    print(len(CEE_MED_ASIA7), 'regions')
