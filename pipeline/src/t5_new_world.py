"""Tier 5-5 (24 Dec 2026): nine wine areas of the New World, from Russian River Valley to Durbanville.

Run after t5_grapes.py, before build_curated.py. Safe to run again: every value is set, not appended.
These laws fix a boundary and the share of grapes behind a label claim; none sets a grape list, yield or ageing time for one area.
The land and history of the five AVAs come from the federal rulings that set them up; the others from the national and regional wine bodies.
"""
import json

import batch9_usa as b9
import batch10_south as b10
import batch11_spain_italy as b11
from batch9_usa import ROOT, RULE, load

S = lambda url, title, pub, tier='official': {'url': url, 'title': title, 'publisher': pub, 'accessed': '2026-12-24', 'tier': tier}
TTB = lambda f, title: S(f'https://www.ttb.gov/system/files/2025-01/{f}_final_rule.pdf', title, 'Alcohol and Tobacco Tax and Trade Bureau (TTB), copy of the Federal Register')
FED = lambda path, title: S(f'https://www.federalregister.gov/documents/{path}', title, 'Federal Register (US Government)')
NVA = lambda path, title: S(f'https://napavintners.com/napa_valley/{path}-ava/', title, 'Napa Valley Vintners')
RRV_FR = FED('2011/11/16/2011-29519/expansions-of-the-russian-river-valley-and-northern-sonoma-viticultural-areas', 'T.D. TTB-97, 16 November 2011: expansion of the Russian River Valley viticultural area')
RRV_H = S('https://russianrivervalley.org/about/history/', 'History', 'Russian River Valley Winegrowers')
OAK_FR, OAK_V = TTB('Oakville', 'T.D. ATF-343, 58 FR 35877: Oakville viticultural area'), NVA('oakville', 'Oakville AVA')
OAK_G = S('https://oakvillewinegrowers.com/About', 'About Oakville', 'Oakville Winegrowers')
RUT_FR, RUT_V = TTB('Rutherford', 'T.D. ATF-342, 58 FR 35865: Rutherford viticultural area'), NVA('rutherford', 'Rutherford AVA')
RUT_H = S('https://www.rutherforddust.org/history/', 'History', 'Rutherford Dust Society')
SLD_FR, SLD_V = TTB('Stags_Leap', 'T.D. ATF-281, 54 FR 4009: Stags Leap District viticultural area'), NVA('stags-leap-district', 'Stags Leap District AVA')
SLD_H = S('https://stagsleapdistrict.com/history', 'History', 'Stags Leap District Winegrowers')
SRH_FR = FED('2001/05/31/01-13645/establishment-of-santa-rita-hills-viticultural-area-98r-129-p', 'T.D. ATF-454, 66 FR 29476: Santa Rita Hills viticultural area')
SRH_NM = FED('2005/12/07/05-23682/santa-rita-hills-viticultural-area-name-abbreviation-to-sta-rita-hills-2003r-091p', 'T.D. TTB-37: Santa Rita Hills becomes Sta. Rita Hills')
SRH_X = FED('2016/08/22/2016-19998/expansion-of-the-sta-rita-hills-viticultural-area', 'T.D. TTB-141: expansion of the Sta. Rita Hills viticultural area')
SRH_A = S('https://staritahills.com/a-unique-region', 'A unique region', 'Sta. Rita Hills Wine Alliance')
WAR = lambda path, title: S(f'https://blog.winesofargentina.com/destacadas/{path}/', title, 'Wines of Argentina')
LUJ_A, LUJ_B = WAR('doc-lujan-de-cuyo', 'D.O.C. Luján de Cuyo (25 October 2021)'), WAR('doc-lujan-de-cuyo-2', 'D.O.C. Luján de Cuyo (25 April 2023)')
LUJ_C = S('https://www.greatwinecapitals.com/wine-stories/d-o-c-lujan-de-cuyo-showcases-its-terroir-through-science-history-and-wine/', 'D.O.C. Luján de Cuyo showcases its terroir (10 August 2026)', 'Great Wine Capitals (network of wine cities, Mendoza among them)', 'reliable')
LUJ_M = S('https://www.mendoza.gov.ar/prensa/encuentro-anual-de-las-bodegas-nucleadas-en-denominacion-de-origen-controlada-lujan-de-cuyo/', 'Annual meeting of the wineries of the D.O.C. Luján de Cuyo (2 November 2023, in Spanish)', 'Government of Mendoza')
LUJ_INV = S('https://www.argentina.gob.ar/sites/default/files/2022/04/i.g._y_d.o.c._de_la_republica_argentina.pdf', 'Indicaciones Geográficas y Denominaciones de Origen (in Spanish)', 'Instituto Nacional de Vitivinicultura (INV)')
LEY_M = S('https://www.winesofchile.org/wine-tourism-throughout-chile-vineyards-amid-history-and-nature/', 'Wine tourism throughout Chile', 'Wines of Chile')
LEY_R = S('https://www.winesofchile.org/winegrowing-regions/', 'Winegrowing Regions', 'Wines of Chile')
RUG_W = S('https://wineaustralia.com/getmedia/494f076c-7919-4181-b7a2-405aea97ebf8/AWD_InfoSheets_Rutherglen-A4.pdf', 'Rutherglen: region sheet', 'Wine Australia')
RUG_H = S('https://winemakers.com.au/history-and-heritage/', 'History and heritage', 'Winemakers of Rutherglen')
DUR = lambda path, title: S(f'https://durbanvillewine.co.za/{path}', title, 'Durbanville Wine Valley')
DUR_H, DUR_B = DUR('', 'Durbanville Wine Valley: home page'), DUR('information-brochure/', 'Information brochure')
WOSA_SB = S('https://www.wosa.co.za/WOSA-News/Blogs/Cape-Chatter/Six-Ways-Sauvignon-Blanc-Might-Surprise-You/', 'Six ways Sauvignon Blanc might surprise you', 'Wines of South Africa (WOSA)')
WOSA_W = S('https://www.wosa.co.za/The-Industry/Winegrowing-Areas/Winelands-of-South-Africa/', 'Winelands of South Africa: Cape Town', 'Wines of South Africa (WOSA)')

RULING = 'Summary, in our own words, of the federal ruling that set up the AVA'
AVA_NOTE = 'The AVA law sets no grape list, yield or ageing time.'

US = {
    'us-russian-river-valley': {
        'name': 'Russian River Valley', 'where': 'California',
        'effective': (1983, '21 November 1983', 'T.D. ATF-159, published 21 October 1983; enlarged in 2003, 2005 and 2011'), 'fr': [RRV_FR],
        'history': ('The growers’ own history starts in 1836, when Russian settlers planted vines at Graton. The Korbel brothers finished their winery in 1882, the Martinelli family planted a steep hill from 1887, and Foppiano opened in 1896. In 1959 Joe Rochioli Jr. planted Sauvignon Blanc that still bears fruit. Joseph Swan released his first Pinot Noir in 1973, and Iron Horse its first sparkling wine in 1980. It became an official wine area in 1983 and has been enlarged three times.',
                    [(1836, 'Russian settlers plant vines at Graton'), (1882, 'The Korbel winery is finished'), (1973, 'Joseph Swan releases his first Pinot Noir'), (1983, 'Russian River Valley becomes an AVA'), (2011, 'Third enlargement, to about 169,000 acres (68,400 ha)')], [RRV_H]),
        'land': 'Summary, in our own words, of the federal ruling that enlarged the AVA in 2011, which also quotes the ruling of 1983.\n\nFog from the Pacific is what ties the valley together: it moves inland along the river and through the low hills. The climate is called “coastal cool”, at 2,000 to 2,800 degree days (°F). After the last enlargement the AVA covers 169,028 acres (about 68,400 ha) of land, not all of it vines. The land added in 2011 lies in the south, from 75 to 715 feet (23 to 218 m) above the sea, partly on the flat Santa Rosa Plain.',
        'extra': [RULE('“Sonoma County”', 'State law also asks for “Sonoma County” on the label of wine from any AVA inside the county, in type at least 2 mm high. It has applied since 1 January 2011, with three years to adapt (Sonoma County Vintners).')],
        'extra_src': [S('https://sonomawine.com/decoding-a-sonoma-county-wine-label/', 'Decoding a Sonoma County wine label', 'Sonoma County Vintners')],
        'note': AVA_NOTE, 'search': ['russian river'],
    },
    'us-oakville': {
        'name': 'Oakville', 'where': 'California',
        'effective': (1993, '2 August 1993', 'T.D. ATF-343, published 2 July 1993'), 'fr': [OAK_FR],
        'history': ('Oakville had a post office in 1867 and the railway a year later. In 1868 Hamilton Crabb bought 240 acres (97 ha) here. By 1877 he had 130 acres (53 ha) of vines, and he called his vineyard To Kalon. Far Niente made its first wine in 1876. By 1880 Oakville had 430 acres (174 ha) of vines. It became an official wine area in 1993.',
                    [(1868, 'Hamilton Crabb buys the land of To Kalon'), (1876, 'First wine at Far Niente'), (1993, 'Oakville becomes an AVA')], [OAK_G]),
        'land': RULING + '.\n\nOakville crosses the floor of the Napa Valley, between Yountville to the south and Rutherford to the north. It is a little warmer than Yountville and a little cooler than Rutherford: 3,039 degree days (°F), against 3,389. Fog is stronger at the southern end. About 35 inches (890 mm) of rain fall in a year. The soils are deep and laid down by streams, and the fans at the foot of the hills carry volcanic stones. The boundary mostly follows the 500 foot line (152 m); one vineyard on the east side goes higher.',
        'note': AVA_NOTE, 'search': ['oakville napa'],
    },
    'us-rutherford': {
        'name': 'Rutherford', 'where': 'California',
        'effective': (1993, '2 August 1993', 'T.D. ATF-342, published 2 July 1993'), 'fr': [RUT_FR],
        'history': ('The name comes from Thomas Rutherford. He and his wife Elizabeth, of the family of the landowner George Yount, received 1,040 acres (420 ha) here in 1864. The railway station followed in 1868. Gustave Niebaum bought Inglenook in 1879 and made his first vintage in 1882. Georges de Latour bought a small plot next door in 1900 and called it Beaulieu, “beautiful place”. He hired the winemaker André Tchelistcheff in 1938. Rutherford became an official wine area in 1993.',
                    [(1879, 'Gustave Niebaum buys Inglenook'), (1900, 'Georges de Latour founds Beaulieu'), (1938, 'André Tchelistcheff joins Beaulieu'), (1993, 'Rutherford becomes an AVA')], [RUT_H]),
        'land': RULING + '.\n\nRutherford lies in the middle of the Napa Valley, warmer than Oakville to the south and cooler than St. Helena to the north. It counts 3,389 degree days (°F), and 35 to 40 inches (890 to 1,020 mm) of rain a year. The boundary follows the 500 foot line (152 m) on both sides of the valley. The best-known soils are deep and gravelly, washed down from the hills by streams.',
        'note': AVA_NOTE, 'search': ['rutherford napa', 'rutherford dust'],
    },
    'us-stags-leap-district': {
        'name': 'Stags Leap District', 'where': 'California',
        'effective': (1989, '27 February 1989', 'T.D. ATF-281, published 27 January 1989'), 'fr': [SLD_FR],
        'history': ('Vines have grown here since the middle of the 19th century. The Occidental Winery opened in 1878; today it is Regusci. In 1893 Horace Chase opened the first winery to carry the Stags’ Leap name, after the legend of a stag that jumped to safety over the rocks. In 1976 the 1973 Cabernet Sauvignon of Stag’s Leap Wine Cellars came first among the reds at a blind tasting in Paris. The district became an official wine area in 1989.',
                    [(1878, 'The Occidental Winery opens'), (1893, 'First winery with the Stags’ Leap name'), (1976, 'A Stags Leap Cabernet comes first in Paris'), (1989, 'Stags Leap District becomes an AVA')], [SLD_H]),
        'land': RULING + '.\n\nThe district is small: about 2,700 acres (1,090 ha) on the east side of the Napa Valley, half of it planted when the ruling was made. The soil is the main thing that sets it apart from the land around it. About 25 to 30 inches (640 to 760 mm) of rain fall in a year.',
        'note': AVA_NOTE, 'search': ['stags leap', "stag's leap"],
    },
    'us-sta-rita-hills': {
        'name': 'Sta. Rita Hills', 'where': 'California',
        'effective': (2001, '30 July 2001', 'T.D. ATF-454, published 31 May 2001, under the name Santa Rita Hills; enlarged in 2016'), 'fr': [SRH_FR],
        'history': ('The first vineyard, Sanford & Benedict, was planted in 1971. In 1997 the growers formed an alliance and asked for an official wine area. It began in 2001 as Santa Rita Hills. In 2006 the name was shortened to Sta. Rita Hills, so that nobody would confuse it with the wines of Viña Santa Rita in Chile.',
                    [(1971, 'Sanford & Benedict vineyard is planted'), (2001, 'Santa Rita Hills becomes an AVA'), (2006, 'The name becomes Sta. Rita Hills'), (2016, 'The area is enlarged')], [SRH_A, SRH_NM, SRH_X]),
        'land': RULING + '.\n\nThe area lies between Lompoc and Buellton, with the Purisima Hills to the north and the Santa Rosa Hills to the south. The valleys open to the west, so the breeze from the ocean comes straight in, and fog lies on the land late at night and early in the morning. It is a cool place, suited to grapes that need little heat. Soils are mostly loams and sandy loams. The hills rise to about 1,800 feet (550 m).',
        'note': AVA_NOTE, 'search': ['santa rita hills'],
    },
}

ZA_LAW = [dict(b10.WO(p, t), accessed='2026-12-24') for p, t in (('scheme', 'Wine of Origin scheme'), ('cultivar', 'Wine of Origin: cultivar'), ('vintage', 'Wine of Origin: vintage'), ('seal', 'The certification seal'))]
SOUTH = {
    'ar-lujan-de-cuyo': {
        'history': ('A few wineries here founded a controlled origin name (D.O.C.) for their Malbec in 1989, before Argentina had a law for it. The world wine body OIV recognised it in 1991. The province of Mendoza calls it the first in Latin America with that support. Luján de Cuyo was registered as a geographical indication (I.G.) in 2002, and the D.O.C. in 2005. The two names cover the same place but follow different rules, so the D.O.C. has a page of its own.',
                    [(1989, 'Wineries found the D.O.C. for Malbec'), (1991, 'The OIV recognises it'), (2002, 'Luján de Cuyo is registered as a geographical indication (I.G.)'), (2005, 'The D.O.C. Luján de Cuyo is registered')], [LUJ_A, LUJ_M, LUJ_INV]),
        'land': ('Summary, in our own words, of the descriptions by Wines of Argentina and Great Wine Capitals.\n\nThe department lies just south of the city of Mendoza, at the foot of the Andes. Vines grow at about 800 to 1,100 m. The climate is close to desert, with about 250 mm of rain a year, so the vines are watered. Rivers laid down the soils: gravel with lime and clay at Las Compuertas, Vistalba and Perdriel, deep clay at Agrelo, and shallower, stonier ground in the east.', [LUJ_B, LUJ_C]),
        'rules': b10.AR_RULES('Luján de Cuyo'), 'law': [b10.INVL], 'search': ['lujan', 'lujan de cuyo mendoza'],
    },
    'cl-valle-de-leyda': {
        'history': ('Leyda is part of the San Antonio Valley, which Wines of Chile calls small and fairly new. The checked sources do not say who planted the first vines here, or when.',
                    [(1994, 'Decreto 464 sets up Chile’s wine zones'), (2018, 'Decreto 56 sets the present wording for this area')], [LEY_R, b10.CLBCN]),
        'land': ('Summary, in our own words, of the wine zoning decree and of the descriptions by Wines of Chile.\n\nThe legal area is the municipalities of San Antonio and Santo Domingo. San Antonio is the wine valley closest to the sea in this part of Chile, with vineyards 3 to 14 km from the Pacific. The soils are thin and rocky. Steep hills near the coast carry white grapes and Pinot Noir; Syrah grows further inland.', [b10.CLBCN, LEY_R, LEY_M]),
        'rules': b10.CL_RULES('Valle de Leyda'), 'law': [b10.CLLAW], 'search': ['leyda', 'leyda valley'],
    },
    'au-rutherglen': {
        'history': ('The first vines were planted in 1851, and gold was found in 1860. Wines from here won medals in Vienna and London in 1873. By 1884 there were about 3,000 acres (1,200 ha) of vines in 50 vineyards. The vine louse phylloxera arrived in 1899; growers replanted on American roots, which saved the industry. François de Castella planted the first Durif in 1908.',
                    [(1851, 'First vines'), (1873, 'Medals in Vienna and London'), (1899, 'Phylloxera arrives'), (1908, 'First Durif'), (1997, 'Rutherglen is registered as a geographical indication')], [RUG_H]),
        'land': ('Summary, in our own words, of the region sheet by Wine Australia.\n\nRutherglen lies inland, beside the Murray River in the north-east of Victoria, at 122 to 592 m. Summers are hot: the average in January is 23.7 °C, with about 330 mm of rain in the growing season. Autumn is long and dry, which suits sweet fortified wine. Soils are red loam over clay, and sandier near the river. About 780 ha are planted.', [RUG_W]),
        'rules': b10.AU_RULES('Rutherglen'), 'law': [b10.AUBL], 'search': ['rutherglen muscat', 'rutherglen victoria'],
    },
    'za-durbanville': {
        'history': ('Vines have grown here since 1698, says the valley’s own wine body; the farm Groot Phesantekraal dates from that year. De Grendel stands on a farm from 1720, and the Louw family has made wine at Diemersdal for six generations.',
                    [(1698, 'First vines'), (1720, 'The farm of De Grendel begins'), (1973, 'South Africa’s Wine of Origin scheme begins')], [DUR_H, DUR_B, dict(b10.WO('introduction', 'Wine of Origin: introduction'), accessed='2026-12-24')]),
        'land': ('Summary, in our own words, of the descriptions by Wines of South Africa and the Durbanville Wine Valley.\n\nThe vineyards lie on the rolling Tygerberg Hills, about 20 minutes by car from Cape Town, some of them up to 380 m above the sea. The soils are deep; winemakers here speak of well-drained blue shale. Sea breezes and mist at night keep the vines cool. Durbanville is a ward, a small official area inside the district of Cape Town.', [WOSA_W, DUR_H, WOSA_SB]),
        'rules': [dict(r, rule=r['rule'].replace('must come from the district', 'must come from the ward')) for r in b10.ZA_RULES('Durbanville')], 'law': ZA_LAW, 'search': ['durbanville cape town'],
    },
}

# every name on the source's own list, in its order; the venue Loch Lynne on Durbanville's list makes no wine and is left out
PRODUCERS = {
    'ar-lujan-de-cuyo': (['Lagarde', 'Luigi Bosca', 'Nieto Senetiner', 'Norton', 'Bressia', 'Mendel', 'Terrazas de los Andes', 'Vistalba', 'Trivento', 'Otero Ramos', 'Casarena', 'Weinert', 'Renacer'], LUJ_M,
                         'The thirteen members of the D.O.C. Luján de Cuyo council, as named by the government of Mendoza in November 2023; this is not a ranking, and other wineries make wine here too.'),
    'za-durbanville': (['Canto Wines', 'D’Aria', 'De Grendel', 'Diemersdal', 'Durbanville Hills', 'Groot Phesantekraal', 'Hillcrest', 'Klein Roosboom', 'Maastricht', 'Meerendal', 'Mellish Family Vineyards', 'Nitida'], DUR_B,
                       'The wine farms on the Durbanville Wine Valley’s own list, read in December 2026; the list itself carries no date. In alphabetical order, not a ranking.'),
}


def producers():
    ix = load('data/web/wines.json')
    for rid, (names, src, note) in PRODUCERS.items():
        s = {k: src[k] for k in ('url', 'title', 'publisher', 'accessed')}
        rec = {'id': rid, 'producers': {'list': [{'name': n, 'website': None, 'photo': None, 'source': s} for n in names], 'selection_note': note, 'note': None}}
        (ROOT / f'data/wines/{rid}.json').write_text(json.dumps(rec, ensure_ascii=False, separators=(',', ':')), 'utf8')
        ix[rid] = {'s': 0, 'p': len(names)}
    (ROOT / 'data/web/wines.json').write_text(json.dumps(dict(sorted(ix.items())), ensure_ascii=False, separators=(',', ':')), 'utf8')


def search_names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, x in {**US, **SOUTH}.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in US.items():
        b9.apply(rid, x)
    for rid, x in SOUTH.items():
        b10.apply(rid, x)
    producers()
    search_names()
    print(len(US) + len(SOUTH), 'regions')
