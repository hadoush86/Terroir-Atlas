"""Tier 5, second list, group 1 (25 Dec 2026): nine wine areas of the southern hemisphere, from Franschhoek to Cafayate.

Run after t5_new_world.py, before build_curated.py. Safe to run again: every value is set, not appended.
The official wine sites used here were read twice, on 25 December 2026; a figure that did not match both times is left out.
"""
import json

import batch10_south as b10
import batch11_spain_italy as b11
import t2_south as t2
from batch9_usa import ROOT, RULE, load

S = lambda url, title, pub, tier='official': {'url': url, 'title': title, 'publisher': pub, 'accessed': '2026-12-25', 'tier': tier}
WOSA = lambda path, title: S(f'https://www.wosa.co.za/{path}', title, 'Wines of South Africa (WOSA)')
CHAT = lambda path, title: WOSA(f'WOSA-News/Blogs/Cape-Chatter/{path}/', title)
OWN = 'Summary, in our own words, of '

WINELANDS = WOSA('The-Industry/Winegrowing-Areas/Winelands-of-South-Africa/', 'Winelands of South Africa')
WINE_WISE = WOSA('wosadocs/WINE_WISE_English.pdf', 'Wine Wise, training book')
FRA_T, FRA_S = CHAT('Terroir-Talk-Franschhoek', 'Terroir talk: Franschhoek'), CHAT('Franschhoek-semillon', 'Franschhoek Semillon')
FRA_V = CHAT('Franschhoek-Valley-a-community-for-all', 'Franschhoek Valley, a community for all')
FRA_R = WOSA('Multimedia/Cape-Recipes/BALLOTINE-OF-FRANSCHHOEK-SALMON-TROUT-WITH-VANILLA-GREEN-OLIVE-DRESSING/', 'Recipe: ballotine of Franschhoek salmon trout')
FRA_P = S('https://franschhoek.org.za/winery-facilty/wine-tasting/', 'Wine tasting', 'Franschhoek Wine Valley (tourism body)')
ZA_TIME = S('http://wine.wosa.co.za/sa/history_timeline.php', 'History timeline', 'Wines of South Africa (WOSA)')
TUL_A, TUL_G = CHAT('Tulbagh', 'Tulbagh'), CHAT('THE-GERMAN-INFLUENCE', 'The German influence')
TUL_V = S('https://wosa.co.za/The-Industry/Vintage-Reports/Full-Beam-Ahead-in-Tulbagh-and-Swartland/', 'Full beam ahead in Tulbagh and Swartland (2007)', 'Wines of South Africa (WOSA)')
DAR_A = CHAT('Darling', 'Darling')
DAR_P = S('https://darlingtourism.co.za/wineart.php', 'Wine and art', 'Darling Tourism')
HEA_A = S('https://www.heathcotewinegrowers.com.au/our-wine-region/about', 'About our wine region', 'Heathcote Winegrowers')
HEA_P = S('https://www.heathcotewinegrowers.com.au/wineries/cellar-door', 'Wineries', 'Heathcote Winegrowers')
HEA_W = S('https://www.australianwine.com/our-places/victoria/heathcote-wine-region', 'Heathcote', 'Wine Australia')
HEA_R = S('https://www.australianwine.com/experience/articles/heathcote-idyllic-region-on-the-rise', 'Heathcote: idyllic region on the rise', 'Wine Australia')
HEA_N = S('https://www.wineaustralia.com/getmedia/2e933649-7d7f-4428-a047-c9ef32253796/MI_Heathcote-Region-Snapshot-2024-25.pdf', 'Heathcote region snapshot 2024-25', 'Wine Australia')
AUD = 'https://www.australianwine.com/getcontentasset'
GRS_G = S(f'{AUD}/efb93ad7-8bec-43a1-a2c5-4c036d60990a/2a6464f5-7547-4f96-aacf-a0c3da1718f8/awd_greatsouthern_guide.pdf', 'Great Southern region guide', 'Wine Australia (Australian Wine Discovered)')
GRS_A = S(f'{AUD}/854a5673-dc8b-41e7-ac63-57579ad0838b/2a6464f5-7547-4f96-aacf-a0c3da1718f8/awd_regions_a4_greatsouthern.pdf', 'Great Southern: region sheet', 'Wine Australia (Australian Wine Discovered)')
GRS_N = S('https://www.wineaustralia.com/getmedia/e95bdd5c-ae92-4809-8972-2c6a6da0da09/MI_Great-Southern-Region-Snapshot-2024-25.pdf', 'Great Southern region snapshot 2024-25', 'Wine Australia')
GRS_W = S('https://www.wineaustralia.com/discover-australian-wine/western-australia-wines/great-southern', 'Great Southern', 'Wine Australia')
WAI = lambda path, title: S(f'https://www.waihekewine.co.nz/{path}', title, 'Waiheke Winegrowers Association')
WAI_H, WAI_S, WAI_C = WAI('pages/history', 'History'), WAI('pages/soil', 'Soil'), WAI('pages/climate', 'Climate')
WAI_G, WAI_P = WAI('our-region/grape-varieties/', 'Grape varieties'), WAI('pages/our-vineyards', 'Our vineyards')
NZ_SY = S('https://www.nzwine.com/en/winestyles/syrah/', 'New Zealand Syrah', 'New Zealand Winegrowers')
CL_MAP = S('https://www.winesofchile.org/wine-regions-map/', 'Wine regions map', 'Wines of Chile')
CL_REG = S('https://www.winesofchile.org/winegrowing-regions/', 'Winegrowing Regions', 'Wines of Chile')
MAU_T = S('https://www.enoturismochile.cl/valles/valle-del-maule/', 'Valle del Maule (in Spanish)', 'Enoturismo Chile (national wine tourism programme)')
MAU_F = S('https://www.enoturismochile.cl/enogastronomia/enogastronomia-maipo-cachapoal-colchagua-curico-maule/', 'Food and wine: Maipo to Maule (in Spanish)', 'Enoturismo Chile (national wine tourism programme)')
MAU_V = S('http://www.vigno.org/origen-y-epicentro-del-carignan-en-chile/historia/', 'History of Carignan in Chile (in Spanish)', 'VIGNO, the Carignan growers of Maule')
ACO_T = S('https://www.enoturismochile.cl/valles/valle-del-aconcagua/', 'Valle del Aconcagua (in Spanish)', 'Enoturismo Chile (national wine tourism programme)')
CAF_S = S('https://api.winesofargentina.org/uploads/web/regiones/norte/salta/pdf/PROVINCE-SALTA-ENG.pdf', 'Province of Salta: region sheet', 'Wines of Argentina')
WAR = lambda path, title: S(f'https://blog.winesofargentina.com/destacadas/{path}/', title, 'Wines of Argentina')
CAF_V, CAF_R = WAR('the-calchaqui-valleys', 'The Calchaquí Valleys (8 April 2025)'), WAR('rediscovering-the-calchaqui-valleys', 'Rediscovering the Calchaquí Valleys (22 September 2020)')
INV_IG = S('https://www.argentina.gob.ar/sites/default/files/2022/04/i.g._y_d.o.c._de_la_republica_argentina.pdf', 'Indicaciones Geográficas y Denominaciones de Origen (in Spanish)', 'Instituto Nacional de Vitivinicultura (INV)')

ZA_LAW = [dict(b10.WO(p, t), accessed='2026-12-25') for p, t in (('scheme', 'Wine of Origin scheme'), ('cultivar', 'Wine of Origin: cultivar'), ('vintage', 'Wine of Origin: vintage'), ('seal', 'The certification seal'))]
CL_DATES = [(1994, 'Decreto 464 sets up Chile’s wine zones'), (2018, 'Decreto 56 sets the present wording for this area')]

SOUTH = {
    'za-franschhoek-valley-franschhoek': {
        'history': ('In 1688 some 150 French Huguenots, Protestants who had left France, came to the Cape. Many settled in this valley, and the place still has a French character. Seven of South Africa’s oldest Semillon vineyards grow here. The oldest was planted in 1902.',
                    [(1688, 'French Huguenots come to the Cape'), (1902, 'The oldest Semillon vineyard is planted'), (1932, 'Bush vines of Cinsault are planted')], [ZA_TIME, WINELANDS, FRA_S, FRA_T]),
        'land': (OWN + 'the descriptions by Wines of South Africa.\n\nHigh mountains close the valley on three sides. One winemaker here gives 700 to 1,000 mm of rain in an average year, and up to 15 °C between day and night. The soils are granite, shale and sandstone. About 1,200 ha are planted, with more than forty grapes. Vines more than 35 years old cover about 97 ha.', [WINELANDS, FRA_T, FRA_V, FRA_S]),
        'rules': b10.ZA_RULES('Franschhoek'), 'law': ZA_LAW, 'search': ['franschhoek', 'franschhoek valley'],
    },
    'za-tulbagh': {
        'history': ('Twee Jonge Gezellen, one of the oldest family farms in the country, dates from 1710. In the 1950s its owner, N.C. Krone, was a pioneer of cold fermentation, which changed South African white wine. The farm later turned to picking at night, and built the country’s first underground cellar for Cap Classique, sparkling wine made in the bottle. Tulbagh drew its own boundaries for the Wine of Origin scheme in 1972.',
                    [(1710, 'The farm Twee Jonge Gezellen begins'), (1972, 'Tulbagh sets its boundaries')], [TUL_V, TUL_G, TUL_A]),
        'land': (OWN + 'the descriptions by Wines of South Africa.\n\nMountains stand around the valley like a horseshoe. Cold night air is caught between them, a “cold trap”, so hot days are followed by cool nights. In winter there can be snow on the mountain tops, and the vines rest fully. The ground is rocky, and the soils change a lot from place to place. There were some 12 wineries when the page was written.', [WINELANDS, TUL_A]),
        'rules': b10.ZA_RULES('Tulbagh'), 'law': ZA_LAW, 'search': ['tulbagh', 'tulbagh south africa'],
    },
    'za-darling': {
        'history': ('The town of Darling was founded in 1853, and the land around it is mostly farmland. Groenekloof became an official ward in 1978, then part of Swartland. The winemaker Neil Ellis released his first Groenekloof Sauvignon Blanc in 1993. In 2003 Darling was separated from Swartland and became a district of its own.',
                    [(1853, 'The town of Darling is founded'), (1978, 'Groenekloof becomes a ward'), (1993, 'First Groenekloof Sauvignon Blanc by Neil Ellis'), (2003, 'Darling becomes a district')], [DAR_A]),
        'land': (OWN + 'the descriptions by Wines of South Africa.\n\nDarling lies about 75 km north of Cape Town, on the West Coast. The Atlantic is very close: about 5 km from the farm Groote Post. It cools the vines. One winemaker has measured 10 °C in the evening in February, high summer here. Groenekloof, the ward inside the district, is one of the closest to the sea.', [DAR_A, WINELANDS]),
        'rules': b10.ZA_RULES('Darling'), 'law': ZA_LAW, 'search': ['darling', 'darling south africa'],
    },
    'au-heathcote': {
        'history': ('The town grew up in the gold rush of 1851. Henning Rathjen planted vines in the 1850s, near Colbinabbin. Later the vine louse phylloxera destroyed the vines. Wine came back from the 1960s. Ron and Elva Laughton made their first vintage in 1982, and in 2008 the Chalmers family bought 80 ha, where it now grows 24 grape varieties.',
                    [(1851, 'The gold rush begins'), (1982, 'First vintage of the Laughtons'), (2002, 'Heathcote is registered as a geographical indication'), (2008, 'The Chalmers family buys land here')], [HEA_A, HEA_R]),
        'land': (OWN + 'the descriptions by the Heathcote Winegrowers and Wine Australia.\n\nHeathcote lies less than two hours north of Melbourne. Most vines stand on very old red soil, made from a rock called greenstone. It is deep and holds water well. The growers give 160 to 380 m above the sea; Wine Australia gives 112 to 599 m for the whole area. A cool wind blows from the south. About 279 mm of rain falls in the growing season. About 1,836 ha are planted.', [HEA_A, HEA_W, HEA_R, HEA_N]),
        'rules': b10.AU_RULES('Heathcote'), 'law': [b10.AUBL], 'search': ['heathcote', 'heathcote shiraz'],
    },
    'au-great-southern': {
        'history': ('George Egerton-Warburton planted the first vines in 1859, near Mount Barker. In 1956 Professor Harold Olmo, invited by the state government, reported that Mount Barker and Frankland River showed promise for table wine. A trial vineyard followed at Forest Hill in 1965, and its first wine in 1972. The region was registered in 1996, and its five smaller areas between 1997 and 2003.',
                    [(1859, 'First vines, near Mount Barker'), (1956, 'The Olmo report'), (1965, 'The Forest Hill vineyard is planted'), (1996, 'Great Southern is registered as a geographical indication'), (2003, 'Denmark becomes the fifth smaller area')], [GRS_G]),
        'land': (OWN + 'the region guide and sheet by Wine Australia.\n\nWine Australia calls it the country’s largest wine region and the coolest in Western Australia. There are five parts. Albany and Denmark lie near the sea, with vineyards at about 75 to 150 m. Frankland River, Mount Barker and Porongurup lie inland, at about 180 to 380 m. The average in January is 20.1 °C, and about 240 mm of rain falls from October to April. The soils are gravelly sand and loam over clay, with deep loam at Porongurup. About 2,545 ha are planted.', [GRS_G, GRS_A, GRS_N]),
        'rules': b10.AU_RULES('Great Southern'), 'law': [b10.AUBL], 'search': ['great southern', 'great southern western australia'],
    },
    'nz-waiheke-island': {
        'history': ('In the 1950s the Gradiska family made a strong fortified wine at Ostend. The Goldwaters planted their first vines in 1977. Stephen White followed at Stonyridge in 1982, and the Hamiltons at Peninsula Estate in 1984. By 1997 the growers’ association had 22 vineyards. Blends led by Cabernet made the name; later some growers turned to Syrah.',
                    [(1977, 'The Goldwaters plant their first vines'), (1982, 'Stephen White plants Stonyridge'), (1997, 'The association has 22 vineyards'), (2018, 'Waiheke Island is registered as a geographical indication')], [WAI_H, dict(t2.IPNZ)]),
        'land': (OWN + 'the pages of the Waiheke Winegrowers Association.\n\nWaiheke is an island close to Auckland. The sea shapes its climate. Most of the ground is old, hard rock that has weathered to stiff clay, with a layer of fine dust blown in by the wind. The ground shrinks and cracks, then swells again, as the seasons change. At Stony Batter, in the east, the soils are volcanic ash.', [WAI_C, WAI_S]),
        'rules': b10.NZ_RULES('Waiheke Island'), 'law': [b10.NZT], 'search': ['waiheke', 'waiheke auckland'],
    },
    'cl-valle-del-maule': {
        'history': ('The Spanish brought the grape País to Chile in the 16th century, and it is still widely grown here. After the earthquake of 1939 the first cuttings of Carignan probably arrived, to give local red wine more colour, body and freshness. The vines were grown as free-standing bushes without watering. Today these old vineyards give small producers a place of their own.',
                    [(1939, 'Earthquake of Chillán; the first Carignan probably follows'), *CL_DATES], [MAU_F, MAU_V, MAU_T, b10.CLBCN]),
        'land': (OWN + 'the wine zoning decree and of the descriptions by Wines of Chile and Enoturismo Chile.\n\nThe legal area is the province of Talca without Río Claro, the province of Linares, and the municipality of Cauquenes. Maule is Chile’s largest wine region, with more than 30,000 ha, and one of its most varied. The climate is Mediterranean. The sea has no influence, but a cold wind from the Andes blows at night, so the grapes ripen slowly. Some of the oldest vineyards in the country are here, many of them never watered.', [b10.CLBCN, CL_REG, MAU_T]),
        'rules': b10.CL_RULES('Valle del Maule'), 'law': [b10.CLLAW], 'search': ['maule', 'maule valley'],
    },
    'cl-valle-del-aconcagua': {
        'history': ('Wine has been made here since the first half of the 19th century. The old cellar of Viña Errázuriz dates from 1870. The best-known reds come from Panquehue and San Felipe, inland. More recently the vineyards near the sea, called Aconcagua Costa, have made a name too.',
                    [(1870, 'The cellar of Viña Errázuriz'), *CL_DATES], [ACO_T, CL_REG, b10.CLBCN]),
        'land': (OWN + 'the wine zoning decree and of the descriptions by Wines of Chile and Enoturismo Chile.\n\nThe legal area is the provinces of San Felipe de Aconcagua, Los Andes and Quillota. The Aconcagua River runs through it from the Andes to the Pacific and has left terraces of river soil. Little rain falls. Mornings are cool. In the afternoon heat gathers on the rocky slopes, and a cold wind along the river keeps it in check.', [b10.CLBCN, CL_REG, ACO_T]),
        'rules': b10.CL_RULES('Valle del Aconcagua'), 'law': [b10.CLLAW], 'search': ['aconcagua', 'aconcagua valley'],
    },
    'ar-cafayate': {
        'history': ('Until the early 2000s nearly all the wine of the Calchaquí Valleys came from Cafayate, which still has the most vines. Its strong, deep reds and flowery Torrontés made the north-west of Argentina known. The red grape Tannat came from the province of Entre Ríos in the 19th century, and Miguel Hurtado, the first trained winemaker from Salta, saw in 1928 what it could do.',
                    [(1928, 'Miguel Hurtado sees the promise of Tannat'), (2002, 'Cafayate is registered as a geographical indication (I.G.)')], [CAF_R, CAF_V, INV_IG]),
        'land': (OWN + 'the region sheet by Wines of Argentina.\n\nCafayate lies in the Calchaquí Valleys, in the province of Salta, and holds about 60% of the vineyards of the I.G. Valle Calchaquí. Vines grow at 1,500 to 2,020 m. The average for the whole year is 16.2 °C, and only about 186 mm of rain falls. The soils are sandy loam with gravel. About 2,765 ha were planted at the end of 2024.', [CAF_S]),
        'rules': [RULE('“Valle de Cafayate” on the label', 'Only this form of the name may be used. “Cafayate” alone is a registered trade mark in Argentina (INV, Disposición 08/2005).'), *b10.AR_RULES('Valle de Cafayate')[1:]],
        'law': [b10.INVL, INV_IG], 'search': ['cafayate', 'valle de cafayate', 'cafayate salta'],
    },
}

# every name on the source's own list, in its order; hubs, trams and hotels that are not makers are left out
CHILE_NOTE = lambda n, where: f'The {n} wineries that Wines of Chile shows for {where} on its regions map, read in December 2026; the map itself carries no date. Other wineries make wine here too.'
PRODUCERS = {
    'za-franschhoek-valley-franschhoek': (['Mel Wines', 'Black Elephant Vintners', 'Grande Provence', 'Old Road Wine Co.', 'Paserene', 'Le Lude', 'Mullineux & Leeu Family Wines', 'Babylonstoren', 'Rupert & Rothschild Vignerons', 'Rickety Bridge', 'Noble Hill', 'Mont Rochelle', 'Maison Franschhoek', 'Leopard’s Leap', 'Le Manoir de Brendel', 'La Motte', 'La Chataigne', 'La Bri', 'Haute Cabrière', 'GlenWood', 'Eikehof', 'Dieu Donné Vineyards', 'Chamonix', 'Boekenhoutskloof', 'Anthonij Rupert Wyne'], FRA_P,
                                          'The cellars on the wine tasting list of the valley’s own tourism body, read in December 2026; the list itself carries no date. It is a list of members, so a few may lie outside the legal area.'),
    'za-darling': (['Cloof', 'Groote Post', 'Darling Cellars', 'Ormonde', 'Tukulu', 'Withington Wines'], DAR_P,
                   'The wine farms named by Darling Tourism, read in December 2026; the page itself carries no date.'),
    'au-heathcote': (['Argyle Forest Estate', 'Armstead Estate & ECK', 'Barfold Estate', 'Burke & Wills Winery', 'Carlei Wines', 'Chalmers', 'Coliban Valley Wines', 'Condie Estate', 'Devil’s Cave Vineyard', 'Domaine Asmara', 'Ellis Wines', 'Flynn’s Wines', 'Hanging Rock Winery', 'Heathcote II', 'Heathcote Winery', 'Humis Vineyard', 'Idavue Estate', 'Jasper Hill Vineyard', 'M. Chapoutier Australia', 'Mia Valley Estate', 'Munari Wines', 'Noble Red', 'Paul Osicka Wines', 'Peregrine Ridge', 'Red Edge', 'Sanguine Estate', 'Shiraz Republic', 'Silver Spoon Estate', 'She Oak Hill Vineyard', 'Tar & Roses', 'Tellurian Wines', 'The Bridge Vineyard', 'Vinea Marson', 'Whistling Eagle', 'Wild Duck Creek Estate', 'Wren Estate', 'Buckshot Vineyard', 'Colbinabbin Estate', 'Farmer & The Scientist', 'Heathcote Estate', 'Kennedy Vintners', 'Lake Cooper Estate', 'Merindoc Vintners', 'Mundy Gully', 'Sutherland Wine', 'Rogues Lane'], HEA_P,
                     'The wineries on the Heathcote Winegrowers’ own list, read in December 2026; the list itself carries no date. First those with a cellar door, then those without.'),
    'au-great-southern': (['Alkoomi', 'Castelli Estate', 'Castle Rock Estate', 'Duke’s Vineyard', 'Forest Hill Vineyard', 'Frankland Estate', 'Galafrey', 'Gilberts', 'Harewood Estate', 'Houghton', 'Howard Park', 'La Violetta', 'Larry Cherubino Wines', 'Marchand & Burch', 'Plantagenet', 'Poacher’s Ridge', 'Rockcliffe', 'Rosenthal Wines', 'Singlefile', 'Swinney', 'Trevelen Farm', 'West Cape Howe', 'Wignalls', 'Willoughby Park'], GRS_G,
                          'The producers that Wine Australia’s region guide names for their wines, read in December 2026; the guide itself carries no year. In alphabetical order; the region has many more.'),
    'nz-waiheke-island': (['Awaroa', 'Batch Winery', 'Cable Bay', 'Casita Miro', 'Destiny Bay', 'Goldie Estate', 'Kauaroa Bay', 'Kennedy Point', 'Jasper Ridge', 'Jurassic Ridge', 'Man O’ War', 'Mawhitipana', 'Mudbrick', 'Obsidian', 'Owhanake', 'Passage Rock', 'Poderi Crisci', 'Postage Stamp', 'SOHO', 'Stonyridge', 'Tantalus Estate', 'Te Motu', 'Tūāpae', 'Wild Estate', 'Woodside Hill'], WAI_P,
                          'The vineyards on the Waiheke Winegrowers Association’s own list, read in December 2026; the list itself carries no date.'),
    'cl-valle-del-maule': (['J. Bouchon', 'TerraNoble', 'Viña Las Veletas', 'Viña Alto de Quilipin', 'El Aromo', 'Via Wines', 'Gillmore', 'Balduzzi', 'Invina', 'Kod Kod'], CL_MAP, CHILE_NOTE('ten', 'Maule')),
    'cl-valle-del-aconcagua': (['San Esteban', 'Viña Von Siebenthal'], CL_MAP, CHILE_NOTE('two', 'Aconcagua')),
}

# links the pages already had before the whole list was read (13 Dec 2026)
WEBSITES = {'Boekenhoutskloof': 'https://www.boekenhoutskloof.co.za/', 'Chamonix': 'https://chamonixestate.co.za/', 'Haute Cabrière': 'https://www.cabriere.co.za/',
            'GlenWood': 'https://www.glenwoodvineyards.co.za/', 'Jasper Hill Vineyard': 'http://www.jasperhill.com/', 'Wild Duck Creek Estate': 'http://www.wdce.com.au/',
            'Sanguine Estate': 'http://www.sanguinewines.com.au/', 'Tellurian Wines': 'http://www.tellurianwines.com.au/'}


def producers():
    ix = load('data/web/wines.json')
    for rid, (names, src, note) in PRODUCERS.items():
        assert len(names) == len(set(names)), rid
        s = {k: src[k] for k in ('url', 'title', 'publisher', 'accessed')}
        rec = {'id': rid, 'producers': {'list': [{'name': n, 'website': WEBSITES.get(n), 'photo': None, 'source': s} for n in names], 'selection_note': note, 'note': None}}
        (ROOT / f'data/wines/{rid}.json').write_text(json.dumps(rec, ensure_ascii=False, separators=(',', ':')), 'utf8')
        ix[rid] = {'s': 0, 'p': len(names)}
    (ROOT / 'data/web/wines.json').write_text(json.dumps(dict(sorted(ix.items())), ensure_ascii=False, separators=(',', ':')), 'utf8')


def search_names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, x in SOUTH.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in SOUTH.items():
        b10.apply(rid, x)
    producers()
    search_names()
    print(len(SOUTH), 'regions')
