"""Tier 5, second list, group 2 (25 Dec 2026): nine wine areas of the United States, from the Sonoma Coast to the Dundee Hills.

Run after t5_south2.py, before build_curated.py. Safe to run again: every value is set, not appended.
The official wine sites used here were read twice, on 25 December 2026; a figure that did not match both times is left out.
The federal rulings themselves were not read for this list; the dates on which the AVAs took effect are the ones the pages already had.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import LAW, ROOT, RULE, label_rules, load

S = lambda url, title, pub, tier='official': {'url': url, 'title': title, 'publisher': pub, 'accessed': '2026-12-25', 'tier': tier}
CAP = lambda path, title: S(f'https://capstonecalifornia.com/study-guides/{path}', title, 'Capstone California (Wine Institute)')
SCW = lambda path, title: S(f'https://sonomawinegrape.org/{path}/', title, 'Sonoma County Winegrowers')
DCV = lambda path, title: S(f'https://www.drycreekvalley.org/{path}', title, 'Winegrowers of Dry Creek Valley')
NVV = lambda path, title: S(f'https://napavintners.com/napa_valley/{path}/', title, 'Napa Valley Vintners')
CAR = lambda path, title: S(f'https://www.carneros.com/{path}', title, 'Carneros Wine Alliance')
SLH = lambda path, title: S(f'https://www.santaluciahighlands.com/{path}', title, 'Santa Lucia Highlands Wine Artisans')
OWN = 'Summary, in our own words, of '

SCO_T = SCW('visit/sonoma-county-terroir', 'Sonoma County terroir')
SCO_V = S('https://sonomawine.com/appellations/', 'Appellations', 'Sonoma County Vintners')
SCO_W = S('https://sonomawine.com/sonoma-county-wineries/', 'Sonoma County wineries', 'Sonoma County Vintners')
SCO_H = CAP('regions/north_coast/sonoma_county/history', 'Sonoma County: history')
WSC_H = CAP('regions/north_coast/west_sonoma_coast/history', 'West Sonoma Coast: history')
WSC_P = S('https://westsonomacoast.com/press/californias-newest-sonoma-ava-the-west-sonoma-coast', 'California’s newest Sonoma AVA: the West Sonoma Coast (press release, May 2022)', 'West Sonoma Coast Vintners')
DCV_A, DCV_H = DCV('dry-creek-valley/', 'Discover Dry Creek Valley'), DCV('dry-creek-valley/history/', 'Dry Creek Valley history')
DCV_Z = DCV('wines-of-dry-creek-valley/zinfandel/', 'Dry Creek Valley Zinfandel')
DCV_P = SCW('dry-creek-valleys-past-and-present', 'Dry Creek Valley’s past and present')
Y1983 = SCW('1983-a-busy-year-for-appellations', '1983: a busy year for appellations')
AXV_T = S('https://alexandervalley.org/terroir/', 'Terroir', 'Alexander Valley Winegrowers')
AXV_H = SCW('the-beauty-and-history-of-alexander-valley-cabernet-sauvignon', 'The beauty and history of Alexander Valley Cabernet Sauvignon')
CAR_H, CAR_T = CAR('history', 'History'), CAR('technical-info', 'Technical information')
CAR_N, HOW_N = NVV('los-carneros-ava', 'Los Carneros AVA'), NVV('howell-mountain-ava', 'Howell Mountain AVA')
HOW_F = S('https://howellmountain.org/facts/', 'Facts', 'Howell Mountain Vintners & Growers Association')
SCM_C, SCM_H = CAP('regions/central_coast/santa_cruz_mountains', 'Santa Cruz Mountains'), CAP('regions/central_coast/santa_cruz_mountains/history', 'Santa Cruz Mountains: history')
SCM_PUB = 'Santa Cruz Mountains Winegrowers Association (Wines of the Santa Cruz Mountains)'
SCM_A = S('https://winesofthesantacruzmountains.com/about-the-santa-cruz-mountains-wine-region-history/', 'About the Santa Cruz Mountains wine region', SCM_PUB)
SCM_W = S('https://winesofthesantacruzmountains.com/wineries', 'Wineries', SCM_PUB)
SLH_H, SLH_C = SLH('about/history', 'History and heritage'), SLH('about/climate', 'Climate, wind and geography')
SLH_G, SLH_J = SLH('about/in-the-glass', 'In the glass'), SLH('press/santa-lucia-highlands-packs-a-punch/', 'Santa Lucia Highlands packs a punch')
SLH_L = SLH('llms.txt', 'Site listing: wineries')
MON_A = S('https://montereywines.org/vineyards/avas', 'The AVAs of Monterey County', 'Monterey County Vintners & Growers Association')
RED_A, RED_V = S('https://redmountainava.com/theava', 'The AVA', 'Red Mountain AVA Alliance'), S('https://redmountainava.com/visit', 'Visit: wineries', 'Red Mountain AVA Alliance')
RED_W = S('https://www.washingtonwine.org/resource/red-mountain/', 'Red Mountain AVA', 'Washington State Wine Commission')
DUN_O = S('https://www.oregonwine.org/regions/willamette-valley/dundee-hills-ava/', 'Dundee Hills AVA', 'Oregon Wine Board')
DUN_T = S('https://trade.oregonwine.org/resources/dundee-hills/', 'Dundee Hills (trade pages)', 'Oregon Wine Board')
DUN_W = S('https://www.willamettewines.com/about-the-valley/ava-overviews/dundee-hills/', 'Dundee Hills AVA', 'Willamette Valley Wineries Association')

SON = [RULE('“Sonoma County”', 'State law also asks for “Sonoma County” on the label of wine from any AVA inside the county, in type at least 2 mm high. It has applied since 1 January 2011, with three years to adapt (Sonoma County Vintners).')]
SON_CAR = [RULE('“Sonoma County”', 'For grapes from the Sonoma side, state law also asks for “Sonoma County” on the label, in type at least 2 mm high. It has applied since 1 January 2011, with three years to adapt (Sonoma County Vintners).')]
SON_SRC = [S('https://sonomawine.com/decoding-a-sonoma-county-wine-label/', 'Decoding a Sonoma County wine label', 'Sonoma County Vintners')]

USA2 = {
    'us-sonoma-coast': {
        'name': 'Sonoma Coast', 'where': 'California',
        'history': ('Russian settlers founded Fort Ross on this coast in 1812. In 1817 they planted the first wine grapes in California north of San Francisco Bay. In 1836 the Russian farming expert Yegor Chernykh planted a large vineyard further inland, between today’s Occidental and Graton. The Sonoma Coast became an official wine area in 1987. Smaller areas inside it followed: Fort Ross-Seaview, Petaluma Gap and West Sonoma Coast.',
                    [(1812, 'Fort Ross is founded'), (1817, 'First wine grapes north of San Francisco Bay'), (1836, 'Chernykh plants a large vineyard'), (1987, 'Sonoma Coast becomes an AVA'), (2011, 'Fort Ross-Seaview becomes an AVA'), (2018, 'Petaluma Gap becomes an AVA'), (2022, 'West Sonoma Coast becomes an AVA')], [WSC_H, SCO_H, WSC_P, SCO_T]),
        'land': (OWN + 'the pages of the Sonoma County Winegrowers and the West Sonoma Coast Vintners.\n\nThe area runs from San Pablo Bay in the south to the border with Mendocino County in the north. It gets more than twice as much rain as its inland neighbours. The climate is cool, but most vineyards stand above the fog, so the grapes still ripen. Closest to the ocean, in the West Sonoma Coast, vines grow on steep ridges at 400 to 1,800 feet (120 to 550 m).', [SCO_T, SCO_V, WSC_P]),
        'extra': SON, 'extra_src': SON_SRC, 'search': ['sonoma coast'],
    },
    'us-dry-creek-valley': {
        'name': 'Dry Creek Valley', 'where': 'California',
        'history': ('Samuel Heaton, who settled here in 1855, planted the first sizeable vineyard. Georges Bloch from Alsace and Alexandre Colson from France later built the valley’s first commercial winery. By the late 1880s there were nine wineries and 883 acres (357 ha) of vines, about half of them Zinfandel. Prohibition stopped that first boom, and the valley came back in the 1970s. The Dry Creek Valley Association asked for the wine area, which began in September 1983.',
                    [(1855, 'Samuel Heaton settles in the valley'), (1933, 'Prohibition ends; few wineries are left'), (1983, 'Dry Creek Valley becomes an AVA')], [DCV_P, DCV_H, Y1983]),
        'land': (OWN + 'the pages of the Winegrowers of Dry Creek Valley and the Sonoma County Winegrowers.\n\nThe valley is about 16 miles (26 km) long and 2 miles (3 km) wide. The floor has gravelly and sandy loam. The benches and hills are rocky, with red, gravelly clay loam. The uplands are made of a gravel called Dry Creek Conglomerate, which is found nowhere else in Sonoma County. Days are warm. Cold air and fog from the coast come in at night and cool the vines.', [DCV_A, DCV_P, Y1983]),
        'extra': SON, 'extra_src': SON_SRC, 'search': ['dry creek', 'dry creek valley'],
    },
    'us-alexander-valley': {
        'name': 'Alexander Valley', 'where': 'California',
        'history': ('The valley is named after Cyrus Alexander, who grew the first vines here in the 1840s. Simi and Italian Swiss Colony started here in the wine boom of the 1880s. In 1974 Rodney Strong made Sonoma County’s first Cabernet Sauvignon that carried the name of a single vineyard, from grapes grown here. The wine area dates from 1984.',
                    [(1974, 'First single-vineyard Cabernet Sauvignon of the county'), (1984, 'Alexander Valley becomes an AVA')], [AXV_H, SCO_H, SCO_T]),
        'land': (OWN + 'the pages of the Alexander Valley Winegrowers and the Sonoma County Winegrowers.\n\nThe area is about 20 miles (32 km) long and 8 miles (13 km) wide. It covers 76,915 acres (31,100 ha), of which about 15,000 (6,100 ha) are planted. Some vineyards on the slopes stand as high as 2,500 feet (760 m). Four in five vineyards lie on the benches, the raised steps beside the valley floor, where the soil is gravelly, sandy loam and drains well. The floor is more fertile. The south is cooled by air from the Pacific; the north is warmer.', [AXV_H, AXV_T, SCO_T]),
        'extra': SON, 'extra_src': SON_SRC, 'search': ['alexander valley'],
    },
    'us-los-carneros': {
        'name': 'Los Carneros', 'where': 'California',
        'history': ('William Winter built the first winery in the early 1870s. The vine pest phylloxera and then Prohibition nearly ended winemaking here. John Garetto opened the first new winery after Prohibition in 1935. Beaulieu Vineyard and a few growers planted again in the 1960s, and Carneros Creek Winery followed in 1972. In 1983 Carneros became the first wine area in California to be drawn by climate and not by political borders. It is still the only one that reaches across Napa and Sonoma counties.',
                    [(1935, 'First new winery after Prohibition'), (1972, 'Carneros Creek Winery'), (1983, 'Los Carneros becomes an AVA'), (1985, 'The Carneros Wine Alliance is formed')], [CAR_H, Y1983]),
        'land': (OWN + 'the pages of the Carneros Wine Alliance and the Napa Valley Vintners.\n\nCarneros lies at the northern edge of San Pablo Bay and rises from sea level to 700 feet (213 m). It covers 37,213 acres (15,060 ha), of which 10,040 (4,063 ha) are planted. Wind from the bay keeps it cool: summer days rarely pass 80 °F (27 °C). Rain is about 25 inches (64 cm) a year. The soils are shallow. A hard layer of clay below keeps the roots from going deep, so the vines give small crops.', [CAR_T, CAR_N]),
        'extra': SON_CAR, 'extra_src': SON_SRC, 'search': ['carneros', 'los carneros'],
    },
    'us-howell-mountain': {
        'name': 'Howell Mountain', 'where': 'California',
        'history': ('The mountain is named after the family of Isaac Howell, who came in 1846. Jean Brun and Jean Chaix planted vines here in 1877, and their wine won a bronze medal in Paris in 1889. Wine by another grower, Keyes, won prizes in Paris and St. Louis. Phylloxera and Prohibition then stopped winemaking, and interest came back in the 1960s. It was the first mountain area inside the Napa Valley to become a wine area of its own. The growers give the year as 1983; the rule took effect on 30 January 1984.',
                    [(1846, 'The Howell family settles'), (1877, 'Brun and Chaix plant vines'), (1889, 'Bronze medal in Paris'), (1904, 'Keyes wins a prize in St. Louis'), (1984, 'Howell Mountain takes effect as an AVA')], [HOW_F, HOW_N]),
        'land': (OWN + 'the pages of the Howell Mountain growers and the Napa Valley Vintners.\n\nThe area lies on the north-east side of the Napa Valley. Its border follows the line of 1,400 feet (427 m) above the sea, about where the fog stops, so the vines above it stand in the sun. Vineyards reach 2,600 feet (792 m). About 1,500 of 14,000 acres are planted (610 of 5,670 ha). There are two main soils, volcanic ash called tufa and red clay rich in iron. Both are shallow and poor, and water drains away fast.', [HOW_F, HOW_N]),
        'extra': [], 'extra_src': [], 'search': ['howell mountain', 'howell mountain napa'],
    },
    'us-santa-cruz-mountains': {
        'name': 'Santa Cruz Mountains', 'where': 'California',
        'history': ('Spanish missionaries planted the first vines in the late 1700s. In 1853 John Burns planted the first commercial vineyard, in mountains he named Ben Lomond after a range in his native Scotland. In 1896 Paul Masson from Burgundy planted 40 acres (16 ha) above Saratoga. Ridge Vineyards was founded in 1962. This was the first California AVA to be drawn by the shape of the land. The growers give the year as 1981; the rule took effect on 4 January 1982.',
                    [(1853, 'John Burns plants the first commercial vines'), (1896, 'Paul Masson plants above Saratoga'), (1962, 'Ridge Vineyards is founded'), (1982, 'Santa Cruz Mountains takes effect as an AVA'), (1988, 'Ben Lomond Mountain, a smaller AVA inside it, takes effect')], [SCM_H, SCM_A]),
        'land': (OWN + 'the pages of the area’s growers and of Capstone California, the study programme of the Wine Institute.\n\nThe mountains look out over the Pacific. On the ocean side the area begins at about 400 feet (122 m), on the inland side at 800 feet (244 m), and the highest vineyards reach 2,700 feet (823 m). Fog comes in every day, but most vines stand above it. The coast is cool and the inland side is warm and sunny. The soils are mixed and very old, and part of them was once sea floor. Less than 1% of the land is planted: 1,898 acres (768 ha) at the end of 2025.', [SCM_C, SCM_A]),
        'extra': [], 'extra_src': [], 'search': ['santa cruz mountains'],
    },
    'us-santa-lucia-highlands': {
        'name': 'Santa Lucia Highlands', 'where': 'California',
        'history': ('Spanish missionaries planted the first wine grapes here in 1790. For most of the next two centuries the land was used mainly for vegetables. New vineyards came in the 1970s, and Gary Pisoni planted his first vines in 1982. The growers say that the area won its AVA in 1991; the rule took effect on 15 June 1992.',
                    [(1973, 'New vineyards are planted'), (1982, 'Gary Pisoni plants his first vineyard'), (1992, 'Santa Lucia Highlands takes effect as an AVA')], [SLH_J, SLH_H, MON_A]),
        'land': (OWN + 'the pages of the area’s growers and of the Monterey County vintners.\n\nThe vineyards stand on terraces above the Salinas Valley, in Monterey County, in a strip 18 miles (29 km) long. Fog cools the mornings. In the afternoon wind blows in from Monterey Bay at 10 to 15 miles an hour (16 to 24 km/h), with gusts of up to 25 (40 km/h). Only 10 to 12 inches (25 to 30 cm) of rain falls in a year. The soils are thin, sandy and gravelly loams with weathered granite.', [SLH_C, SLH_H, MON_A]),
        'extra': [], 'extra_src': [], 'search': ['santa lucia highlands', 'slh'],
    },
    'us-red-mountain': {
        'name': 'Red Mountain', 'where': 'Washington',
        'history': ('John Williams and Jim Holmes first walked this dry hillside in 1972. It had no roads, wells or power lines. In 1975 they planted the first ten acres (4 ha) of vines, and in 1980 the first winery opened. Red Mountain became an official wine area in 2001.',
                    [(1975, 'First ten acres of vines'), (1980, 'First winery'), (2001, 'Red Mountain becomes an AVA')], [RED_A, RED_W]),
        'land': (OWN + 'the pages of the Red Mountain growers and the Washington State Wine Commission.\n\nRed Mountain is a slope that faces south-west, and one of the smallest AVAs in the state: 4,040 acres (1,635 ha). The Commission puts it at about 500 to 1,500 feet (150 to 460 m). It is very dry, with around 5 to 6 inches (13 to 15 cm) of rain a year, and almost none while the grapes grow. Summer days average 90 °F (32 °C), and nights fall below 50 °F (10 °C). Strong winds blow often. Huge ice-age floods left sandy loam and gravel, rich in lime.', [RED_A, RED_W]),
        'extra': [], 'extra_src': [], 'search': ['red mountain', 'red mountain washington'],
    },
    'us-dundee-hills': {
        'name': 'Dundee Hills', 'where': 'Oregon',
        'history': ('David Lett planted the first Pinot noir of these hills in 1966, at the Eyrie Vineyards. Dick Erath, the Sokol Blossers and others followed. In 1979 Eyrie’s Pinot noir was placed among top Burgundies at a tasting in France. Oregon’s wine bodies give 30 November 2004 as the start of the wine area; the rule took effect on 31 January 2005.',
                    [(1966, 'David Lett plants Pinot noir'), (1979, 'Eyrie does well at the Gault-Millau tasting in France'), (2005, 'Dundee Hills takes effect as an AVA')], [DUN_T, DUN_W, DUN_O]),
        'land': (OWN + 'the pages of the Oregon Wine Board and the Willamette Valley Wineries Association.\n\nThe hills lie inside the Willamette Valley, about 28 miles (45 km) south-west of Portland and 40 miles (64 km) from the Pacific. They begin at 200 feet (60 m) and rise to 1,067 feet (325 m). Of 12,500 acres (5,100 ha), 2,225 (900 ha) are planted. The red volcanic soil, called Jory, is 4 to 6 feet (1.2 to 1.8 m) deep and drains well. The Coast Range to the west shields the hills from big swings in the climate, and the seasons are a little warmer than in most of the Willamette Valley.', [DUN_T, DUN_W]),
        'extra': [], 'extra_src': [], 'search': ['dundee hills', 'dundee hills oregon'],
    },
}

SCO_NOTE = lambda where, more='': f'The wineries that the Sonoma County Vintners list for {where}, read in December 2026; the list itself carries no date. It holds members only, and some of them have their cellar elsewhere.{more}'
# every name on the source's own list, in its order; tasting rooms listed twice and vineyards that make no wine are left out
PRODUCERS = {
    'us-sonoma-coast': (['32 Winds', 'Landmark Vineyards', 'Littorai Wines', 'Three Sticks Wines', 'Tongue Dancer Wines', 'Comstock Wines', 'DuMOL', 'Naidu Wines', 'Furthermore Wines', 'Anaba Wines', 'Auteur Wines', 'Sosie Wines', 'Lombardi Wines', 'Sean Minor Wines', 'Hirsch Vineyards', 'Fort Ross Vineyard & Winery', 'Peay Vineyards', 'Platt Vineyard'], SCO_W,
                        SCO_NOTE('the Sonoma Coast', ' The last four are listed under smaller areas inside it: Fort Ross-Seaview and West Sonoma Coast.')),
    'us-dry-creek-valley': (['Dutcher Crossing Winery', 'Bella Vineyards & Wine Caves', 'Dry Creek Vineyard', 'Seghesio Family Vineyards', 'Tongue Dancer Wines', 'B.R. Cohn', 'Comstock Wines', 'Viansa', 'Mill Creek Vineyards & Winery', 'Marchelle Wines', 'A. Rafanelli', 'Christopher Creek Winery', 'Ridge Vineyards', 'ACTA'], SCO_W, SCO_NOTE('the Dry Creek Valley')),
    'us-alexander-valley': (['Alexander Valley Vineyards', 'Aperture Cellars / Devil Proof Vineyards', 'Eco Terreno Wines', 'Medlock Ames', 'Seghesio Family Vineyards', 'Silver Oak', 'Skipstone', 'Trentadue Winery', 'Comstock Wines', 'North Coast Wine Co.', 'deLormier Winery', 'Garden Creek Vineyards & Winery', 'ACTA', 'Auteur Wines'], SCO_W, SCO_NOTE('the Alexander Valley')),
    'us-santa-cruz-mountains': (['Mount Eden Vineyards', 'Madson Wines', 'Roberts Ranch Vineyards', 'Maison Areion', 'Gali Vineyards', 'Thomas Fogarty Winery & Vineyards', 'Woodside Vineyards', 'Nicholson Vineyards', 'Sandar & Hem Wines', 'MJA Vineyards', 'Wargin Wines', 'Neely Family Vineyards', 'Lago Lomita Vineyard', 'Silver Mountain Vineyards', 'Assiduous Wines', 'Hallcrest Vineyards', 'Ser Winery', 'DeVincenzi Cellars', 'Pelican Ranch Winery', 'Sones Cellars', 'Martin Ranch Winery', 'Domaine Eden', 'Burrell School Vineyards & Winery', 'Regan Vineyards & Winery', 'El Vaquero Winery', 'Muns Vineyard', 'Inversion Wines', 'Griffin Hill Vineyards', 'Soquel Vineyards', 'Sante Arcangeli Family Wines', 'Cooper-Garrod Vineyards at Garrod Farms', 'Kathryn Kennedy Winery', 'Testarossa Winery', 'David Bruce Winery', 'Regale Winery and Vineyards', 'Naumann Vineyards', 'Ridge Vineyards', 'Beauregard Vineyards', 'Vidovich Vineyards', 'Saison Cellars', 'Roudon-Smith Winery', 'Anatum Wines', 'Farm Cottage Wines', 'Big Basin Vineyards', 'Ferrari Ranch Wines', 'Kissed by an Angel Wines', 'Byington Vineyard & Winery', 'Rexford Winery', 'Rhys Vineyards', 'McCarthy Family Estate Vineyards', 'Samuel Louis Wines', 'House Family Vineyards', 'Fernwood Cellars', 'Integrity Wines', 'Dome Vineyards', 'Hwy 9 Winery', 'Bottle Jack Winery', 'Margins Wine', 'La Vida Bella Vineyard', 'Rosscienda Vineyard', 'Wrights Station Vineyard & Winery', 'Portola Vineyards', 'Birichino Winery', 'Alfaro Family Vineyards & Winery', 'Four Gates Wine', 'Bargetto Winery', 'Florez Wines', 'Storrs Winery', 'Clos de la Tech', 'Full Circle Wines', 'Windy Oaks Estate Vineyards & Winery', 'Twelve Stones Winery', 'Lester Estate Wines', 'Picchetti Winery', 'Santa Cruz Mountain Vineyard', 'McHenry Vineyard', 'Charmant Vineyards', 'The Mountain Winery', 'Kings Mountain Vineyards'], SCM_W,
                                'The wineries on the winegrowers’ association’s own list, read in December 2026; the list itself carries no date. It is a list of members, so a few may lie outside the legal area.'),
    'us-santa-lucia-highlands': (['Belle Glos', 'Bernardus Winery', 'Bruliam Wines', 'Capiaux Cellars', 'Caraccioli Cellars', 'Cattleya', 'Clarice Wine Company', 'Claudio Family Cellars', 'Corral Wine Co.', 'CRU Winery', 'Dawn’s Dream Winery', 'Delicato Family Wines', 'Emergence Wine Co.', 'Folktale Winery', 'Grail & Convene by Dan Kosta', 'Hahn Wines', 'hope & grace wines', 'I. Brand & Family Wines', 'J. Lohr Vineyards & Wines', 'Joyce Wine Company', 'Kosta Browne Winery', 'La Crema Winery', 'Landmark Vineyards', 'Lucia by Pisoni', 'Lucia Highlands', 'Lucy Wines', 'Luli Wines', 'McIntyre Family Wines', 'Mer Soleil Wines', 'Miner Family Winery', 'Mooney Family', 'Moret Brealynn Wines', 'Morgan Winery', 'Odonata Wines', 'Patz & Hall', 'Pessagno Winery', 'Pisoni Estate', 'Poppy Wines', 'Private Property Wines', 'Puma Road', 'Red Stitch Wines', 'Rexford Winery', 'Riboli Family Wines', 'ROAR Wines', 'Rombauer Vineyards', 'Rustique', 'Sarah’s Vineyard', 'Scheid Vineyards', 'Siduri Wines', 'Talbott Vineyards', 'Testarossa Winery', 'Theopolis Vineyards', 'Three Furies', 'Tondre Wines', 'Truckee River Winery', 'Walt Wines', 'Wrath Wines'], SLH_L,
                                 'The wineries on the list of the Santa Lucia Highlands Wine Artisans, the growers’ own group, read in December 2026 in a copy of 29 November 2026. In alphabetical order. Many of them have their cellar elsewhere and buy grapes here.'),
    'us-red-mountain': (['Avennia Estate', 'Col Solare Winery', 'Domaine Magdalena', 'Elk Haven Winery', 'Fidélitas Wines', 'Hedges Family Estate', 'Hightower Cellars', 'Kiona Vineyards & Winery', 'Palencia Family Estate', 'Upchurch Vineyard'], RED_V,
                        'The wineries on Red Mountain that the Red Mountain AVA Alliance lists for visits, read in December 2026; the list itself carries no date. In alphabetical order.'),
}
WEBSITES = {'Avennia Estate': 'https://avennia.com/', 'Col Solare Winery': 'https://www.colsolare.com/', 'Domaine Magdalena': 'https://www.domainemagdalena.com/', 'Elk Haven Winery': 'https://elkhavenwinery.com/',
            'Fidélitas Wines': 'https://www.fidelitaswines.com/', 'Hedges Family Estate': 'https://hedgesfamilyestate.com/', 'Hightower Cellars': 'https://www.hightowercellars.com/', 'Kiona Vineyards & Winery': 'https://kionawine.com/',
            'Palencia Family Estate': 'https://www.palenciawine.com/', 'Upchurch Vineyard': 'https://upchurchvineyard.com/',
            'Aperture Cellars / Devil Proof Vineyards': 'https://www.aperture-cellars.com/'}
# three areas keep the short lists they had, each name with its own official source (13 Dec 2026); only the words above them change
SHORT = {'us-los-carneros': 'A selection from two official lists, one for the Napa side and one for the Sonoma side, read in December 2026. Each name shows its own source.',
         'us-howell-mountain': 'A selection of members of the Howell Mountain growers’ association, read in December 2026. Each name shows its own source.',
         'us-dundee-hills': 'A selection of members of the Dundee Hills growers’ association, read in December 2026. Each name shows its own source.'}


def apply(rid, x):
    p = f'data/regions/{rid}.json'
    d = load(p)
    text, dates, src = x['history']
    d['history'] = {'text': text, 'key_dates': [{'year': a, 'event': b} for a, b in dates], 'sources': src}
    d['official_texts']['link'] = {'text': x['land'][0], 'lang': 'en', 'machine_translated': False, 'sources': x['land'][1]}
    d['styles'] = {**(d.get('styles') or {}), 'rules': {'ageing': label_rules(x['name'], x['where']) + x['extra'], 'note': 'The AVA law sets no grape list, yield or ageing time.'}, 'sources': LAW + x['extra_src']}
    d['completeness']['missing'] = ['sommelier layer', 'soil units from an official soil map']
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')


def producers():
    ix = load('data/web/wines.json')
    for rid, (names, src, note) in PRODUCERS.items():
        assert len(names) == len(set(names)), rid
        p = ROOT / f'data/wines/{rid}.json'
        old = {e['name']: e for e in json.loads(p.read_text('utf8'))['producers']['list']} if p.exists() else {}
        s = {k: src[k] for k in ('url', 'title', 'publisher', 'accessed')}
        row = lambda n: {'name': n, 'website': WEBSITES.get(n) or old.get(n, {}).get('website'), 'photo': old.get(n, {}).get('photo'), 'source': s}
        p.write_text(json.dumps({'id': rid, 'producers': {'list': [row(n) for n in names], 'selection_note': note, 'note': None}}, ensure_ascii=False, separators=(',', ':')), 'utf8')
        ix[rid] = {**ix.get(rid, {'s': 0}), 'p': len(names)}
    for rid, note in SHORT.items():
        p = ROOT / f'data/wines/{rid}.json'
        w = json.loads(p.read_text('utf8'))
        w['producers']['selection_note'] = note
        p.write_text(json.dumps(w, ensure_ascii=False, separators=(',', ':')), 'utf8')
    (ROOT / 'data/web/wines.json').write_text(json.dumps(dict(sorted(ix.items())), ensure_ascii=False, separators=(',', ':')), 'utf8')


def search_names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, x in USA2.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in USA2.items():
        apply(rid, x)
    producers()
    search_names()
    print(len(USA2), 'regions')
