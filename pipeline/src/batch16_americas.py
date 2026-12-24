"""Batch 16 (rest of the Americas, 22 Dec 2026): history, land and label rules for nine wine areas in Argentina, Brazil and Chile,
from the wine laws and the national wine bodies. Adds the grape Moscatel Rosado. Safe to run again: every value is set, not appended.
"""
if __name__ == '__main__':  # before the imports: these need packages the check may not have
    from published import base_step
    base_step(__file__)
import batch10_south as b10
import batch13_england_canada as b13
import batch14_asia as b14
from batch9_usa import S
from batch9_usa import RULE
from batch10_south import AR_RULES, CL_RULES, CLBCN, CLLAW, CTR, INVL, UCOB, WOC, WOFA

INVS = S('https://argentina.gob.ar/sites/default/files/2018/10/anuario_superficie_2024.pdf', 'Informe anual de superficie 2024 (in Spanish)', 'Instituto Nacional de Vitivinicultura (INV), Argentina')
INVI = S('https://www.argentina.gob.ar/sites/default/files/2022/04/i.g._y_d.o.c._de_la_republica_argentina.pdf', 'Indicaciones Geográficas y Denominaciones de Origen (in Spanish)', 'Instituto Nacional de Vitivinicultura (INV), Argentina')
PATP = S('https://eeeuu.cancilleria.gob.ar/userfiles/treasure_hunting_for_wines_in_patagonia_0.pdf', 'Treasure hunting for wines in Patagonia (slides)', 'Embassy of Argentina in the United States')
PATV = WOFA('destacadas/patagonia', 'Patagonian valleys, the last southern frontier')
SJB = S('https://blog.winesofargentina.com/?p=13664', 'The wines of San Juan: the road to freshness (in Spanish)', 'Wines of Argentina')
SJP = S('https://api.winesofargentina.org/uploads/web/regiones/cuyo/san-juan/pdf/PROVINCE-SAN-JUAN-ENG.pdf', 'San Juan (INV figures, end of 2024)', 'Wines of Argentina')
LRB = S('https://blog.winesofargentina.com/?p=20980', 'La Rioja and the Famatina Valley', 'Wines of Argentina')
LRV = S('https://blog.winesofargentina.com/?p=15342', 'The valleys of La Rioja', 'Wines of Argentina')
LRP = S('https://api.winesofargentina.org/uploads/web/regiones/cuyo/la-rioja/pdf/PROVINCE-LA-RIOJA-ENG.pdf', 'La Rioja (INV figures, end of 2024)', 'Wines of Argentina')

BRF = S('https://www.gov.br/inpi/pt-br/servicos/indicacoes-geograficas/arquivos/fichas-tecnicas-de-indicacoes-geograficas/CampanhaGachaalteracao27maio25.pdf', 'Technical sheet: Campanha Gaúcha (in Portuguese)', 'Instituto Nacional da Propriedade Industrial (INPI), Brazil')
BRC = S('https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/1186413/1/Cap12-IGCampanha-toniettoEtal.pdf', 'Rule book of the wines of Campanha Gaúcha (in Portuguese)', 'Embrapa Uva e Vinho')
BRG = S('https://www.alice.cnptia.embrapa.br/alice/bitstream/doc/1142177/1/IGs-RS-Cap5.pdf', 'The wine names of Rio Grande do Sul, chapter 5 (in Portuguese)', 'Embrapa Uva e Vinho')
BRM = S('https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/542747/1/cir076.pdf', 'Monte Belo: the character of the area (Circular Técnica 76, in Portuguese)', 'Embrapa Uva e Vinho')
BRT = S('https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/539833/1/61232003p.9.pdf', 'A new crop of Brazilian wines (in Portuguese)', 'Jorge Tonietto, Embrapa Uva e Vinho')
BRI = S('https://www.alice.cnptia.embrapa.br/alice/bitstream/doc/543122/1/101652008p.6390.pdf', 'Grape varieties for wine and juice (in Portuguese)', 'Embrapa Uva e Vinho')
BRD = S('https://www.decanter.com/wine-travel/south-america/brazil-wineries-serra-gaucha-413347/', 'Serra Gaúcha: travel guide', 'Decanter', 'secondary')
ELW = S('https://en.wikipedia.org/wiki/Elqui_Valley_(wine_region)', 'Elqui Valley (wine region)', 'Wikipedia', 'secondary')
ELC = S('https://www.cellartours.com/chile/wine-regions/elqui', 'Elqui: wine region guide', 'Cellar Tours', 'secondary')
ELM = S('https://www.meteored.cl/noticias/ocio/vinos-de-altura-en-chile-conoce-tres-vinas-emplazadas-a-mas-de-900-metros-de-altitud.html', 'High-altitude wines of Chile (in Spanish)', 'Meteored Chile', 'secondary')
ITC = S('https://www.cellartours.com/chile/wine-regions/itata', 'Itata: wine region guide', 'Cellar Tours', 'secondary')
BBC = S('https://www.cellartours.com/chile/wine-regions/bio-bio', 'Bío Bío: wine region guide', 'Cellar Tours', 'secondary')
LMW = S('https://en.wikipedia.org/wiki/Limar%C3%AD_Valley', 'Limarí Province: the wine valley', 'Wikipedia', 'secondary')
LMM = S('https://www.emiliana.cl/cms/wp-content/uploads/2025/12/MAYCAS-CH-2023-ESP-VALLE-DEL-LIMARI-2.pdf', 'Maycas del Limarí Chardonnay 2023, data sheet (in Spanish)', 'Emiliana (producer)', 'secondary')
ADB = S('https://www.emiliana.cl/cms/wp-content/uploads/2025/06/ADOBE-PN-2023-ENG-4.pdf', 'Adobe Pinot Noir 2023, data sheet', 'Emiliana (producer)', 'secondary')

# Serra Gaúcha is the well-known wine region; Brazil protects smaller areas inside it, not the name itself
b13.LIKE['BR'] = ('br-pinto-bandeira', 'Brazil')
NEW = {
    'br-serra-gaucha': {'name': 'Serra Gaúcha', 'country': 'BR', 'geonames': (6319219, 'Bento Gonçalves'), 'xy': (-51.51917, -29.17139), 'half': 0.4, 'level': 'Wine-growing area', 'status': 'none_found',
        'scheme': 'Hill country in Rio Grande do Sul; Brazil registers smaller wine areas inside it',
        'status_note': 'Serra Gaúcha is the common name of the region. The protected names are smaller areas inside it: Vale dos Vinhedos, Pinto Bandeira, Altos de Pinto Bandeira, Altos Montes, Monte Belo and Farroupilha.',
        'sources': [BRG, BRM], 'grapes_why': 'Each protected area inside Serra Gaúcha has its own grape list; the region as a whole has none.'},
}

NEW_GRAPES = {
    'moscatel-rosado': {'prime': 'MOSCATEL ROSADO', 'name': 'Moscatel Rosado', 'vivc': 8040, 'colour': 'rose', 'country': '', 'species': 'VITIS VINIFERA LINNÉ SUBSP. SATIVA (DE CANDOLLE) HEGI', 'cls': 'vinifera',
                        'syn': ['MOSCATEL ROSADA', 'MOSCATEL ROSADA DE TALCA', 'MUSCAT ROSE PASTILLA'], 'parents': ['MUSCAT OF ALEXANDRIA'], 'confirmed': True},
}

R = {
    # ---- chunk 1 ----
    'ar-patagonia': {
        'history': ('Italian engineer Cesare Cipolletti planned canals for the Río Negro valley in the early 1900s. With water, the dry valley could grow fruit and wine grapes. Humberto Canale started there in 1909. Neuquén followed much later, around San Patricio del Chañar, on land watered by a new canal 20 km long. In Chubut, further south, Bernardo Weinert was the pioneer.',
                    [(1909, 'Humberto Canale starts in Río Negro'), (1998, 'Bernardo Weinert starts in Chubut'), (1999, 'Julio Viola starts in Neuquén'), (2002, 'Argentina protects the name Patagonia'), (2009, '“Patagonia Argentina” is accepted as the same name')], [PATP, INVI]),
        'land': ('Summary, in our own words, of the INV list of protected names, the INV vineyard report and a presentation on the site of the Argentine embassy in the United States.\n\nThe area covers several provinces. Neuquén has 1,499 hectares of vines, Río Negro 1,287, La Pampa 322 and Chubut 117.\n\nThe vineyards lie low for Argentina: about 30 to 400 m above the sea. The air is dry, with only 150 to 200 mm of rain a year, so the vines need river water. Summers are hot in the north of the area and winters are cold. Nights are much cooler than days. The soils are mostly river soils of sand, clay and loam.', [INVI, INVS, PATP]),
        'rules': AR_RULES('Patagonia'), 'law': [INVL], 'search': ['patagonia wine', 'patagonia argentina'],
    },
    'ar-san-juan': {
        'history': ('Wine has been made in San Juan since the 17th century. For a long time the province was known for light, scented wines for every day. In the 1990s growers planted a new, high valley, Pedernal. Since then many wineries have changed to fresher wines, and old vineyards in Calingasta have been saved.',
                    [(2002, 'Argentina protects the name San Juan'), (2007, 'The Pedernal Valley gets its own protected name')], [SJB, INVI]),
        'land': ('Summary, in our own words, of the INV vineyard report and two texts by Wines of Argentina.\n\nSan Juan has 39,684 hectares of vines, 20% of the country. Only Mendoza has more. Part of them are table grapes and raisins; 27,924 hectares are for wine.\n\nMountains cover more than 80% of the province. The vines grow in valleys from 550 m up to 2,000 m. The climate is dry, warm and very sunny, with about 150 mm of rain a year. The Tulum Valley, at about 600 m, is hot, with deep sand and clay. Pedernal, at 1,200 to 1,400 m, is cool and has soils with limestone. Calingasta is high, cool and windy.', [INVS, SJP, SJB, UCOB]),
        'rules': AR_RULES('San Juan'), 'law': [INVL], 'search': ['san juan argentina', 'san juan wine'],
    },
    'ar-la-rioja-argentina': {
        'history': ('Monks planted the first vines in the north of the province, around Anillaco. The first vineyards date from 1617. Today most of the wine comes from further south, near Chilecito. The largest producer is a cooperative, La Riojana. The white grape Torrontés Riojano comes from here and carries the name of the province.',
                    [(1617, 'First vineyards in the province, according to a local winery'), (2002, 'Argentina protects the name La Rioja Argentina')], [LRB, INVI]),
        'land': ('Summary, in our own words, of three texts by Wines of Argentina.\n\nMost vineyards lie in the Famatina Valleys, in the west of the province, between two mountain chains: the Sierra de Velasco and the Sierra de Famatina. Vines grow from 770 m up to 1,850 m. Chilecito lies at about 900 m, Chañarmuyo at about 1,600 m.\n\nThe climate is warm and dry, with about 130 mm of rain a year. The high mountains bring cool nights.', [LRP, LRV, LRB]),
        'rules': AR_RULES('La Rioja Argentina'), 'law': [INVL], 'search': ['la rioja argentina', 'famatina', 'chilecito wine'],
    },
    # ---- chunk 2 ----
    'br-campanha-gaucha': {
        'history': ('Jesuits from Spain and settlers from Portugal brought vines here long ago, for their own use. Around 1900 there was some wine in Uruguaiana and Bagé. The wine region of today began in the 1970s, when investors planted large vineyards in Santana do Livramento. After 2000 it grew quickly. The growers formed an association in 2010, and Brazil protected the name in 2020.',
                    [(1970, 'Large vineyards are planted from the 1970s on'), (2010, 'The growers form an association'), (2020, 'Brazil protects the name (5 May)'), (2025, 'The registration is changed (27 May)')], [BRG, BRC, BRF]),
        'land': ('Summary, in our own words, of two texts by Embrapa, the Brazilian farm research institute, and of the INPI sheet.\n\nThe area covers 44,365 km² in the south-west of Rio Grande do Sul, along the borders with Uruguay and Argentina. It is open grassland, called pampa, with low, round hills.\n\nMost vineyards lie on gentle slopes between 160 and 220 m. It is the warmest wine region in the south of Brazil, and drier than the others there. Summers are sunny. The vineyard soils are mostly deep, drain well and are not very fertile. In 2015 there were more than 1,500 hectares of vines.', [BRG, BRC, BRF]),
        'rules': [RULE('Grapes', 'All of them must grow inside the area. Only European wine grapes (Vitis vinifera) from the official list; no American grapes or hybrids.'), RULE('One grape or a year on the label', 'At least 85% of that grape or that harvest'),
                  RULE('Vines', 'Trained upright on wires (espaldeira)'), RULE('Check', 'Each wine must pass a laboratory test and a tasting')],
        'law': [BRC, BRF], 'search': ['campanha gaucha', 'campanha wine', 'santana do livramento'],
    },
    'cl-valle-del-elqui': {
        'history': ('In the 20th century, farmers in Elqui grew Muscat grapes for pisco, the strong drink of Chile. Vineyards for wine followed in the 1990s, when wineries looked for new places outside the centre of the country. Chile put the valley on its official wine map in 1994. Viña Falernia was one of the pioneers.',
                    [(1994, 'Chile puts Valle del Elqui on its wine map (Decreto 464)')], [ELC, ELW, CLBCN]),
        'land': ('Summary, in our own words, of texts by Wines of Chile, Cellar Tours and Wikipedia.\n\nThe narrow valley lies about 400 km north of Santiago, at the southern edge of the Atacama Desert. It runs from the Pacific Ocean up into the Andes. The skies are so clear that some of the most important observatories in the world stand here.\n\nLess than 100 mm of rain falls in a year, so the vines drink melted snow from the mountains. Days are sunny, nights are cool, and strong winds blow from the sea and the mountains. Vines grow up to about 2,000 m, and one estate goes even a little higher. Clay, silt and chalk are found in the soils, with thin granite further inland.', [WOC, ELC, ELW, ELM]),
        'rules': CL_RULES('Valle del Elqui'), 'law': [CLLAW], 'search': ['elqui', 'elqui valley'],
    },
    # ---- chunk 3 ----
    'cl-valle-del-itata': {
        'history': ('Spanish settlers planted vines here in the 16th century, near the port of Concepción. That makes Itata one of the oldest wine areas of Chile. The grapes were País and Muscat. After the great earthquake of 1939, farmers also planted Cinsault. For many years most of the wine was simple and sold in bulk. Now winemakers have found the old vines again and bottle them with care.',
                    [(1939, 'Cinsault comes after the earthquake of Chillán'), (1994, 'Chile puts Valle del Itata on its wine map (Decreto 464)')], [ITC, BBC, WOC, CTR, CLBCN]),
        'land': ('Summary, in our own words, of texts by Wines of Chile and Cellar Tours.\n\nItata lies about 400 km south of Santiago, in green, rolling hills between the Pacific Ocean and the Andes. In the language of the Mapuche people, the name means “abundant pastures”.\n\nThe climate is Mediterranean but humid, and cooler than in most other Chilean valleys. Air from the ocean softens the summer. There is enough rain to grow vines without watering them. Many soils are sandy and come from granite; there is also clay and loam.', [WOC, ITC]),
        'rules': CL_RULES('Valle del Itata'), 'law': [CLLAW], 'search': ['itata', 'itata valley'],
    },
    'cl-valle-del-biobio': {
        'history': ('The Spanish brought País and Muscat to the south of Chile in the 16th century. For a long time small farmers grew grapes here for bulk wine. The south was thought too cold and too wet for fine wine. Around the year 2000, larger wineries began to plant Pinot Noir, Chardonnay and Sauvignon Blanc, and the valley became known for fresh wines. Some very old vines are still alive.',
                    [(1994, 'Chile puts Valle del Biobío on its wine map (Decreto 464)'), (2000, 'Larger wineries start to invest around this time')], [BBC, WOC, CLBCN]),
        'land': ('Summary, in our own words, of texts by Wines of Chile and Cellar Tours.\n\nThe valley lies in the south of Chile, more than 420 km from Santiago, between the coastal hills and the Andes. It takes its name from the river Biobío.\n\nIt is cool and windy, even in summer. Up to 1,100 mm of rain falls in a year, and frost is a danger. The soils are mostly sandy and stony, with material left by the river, and there are volcanic soils too.', [WOC, BBC]),
        'rules': CL_RULES('Valle del Biobío'), 'law': [CLLAW], 'search': ['bio bio', 'bío bío', 'biobio', 'bio bio valley', 'bio-bio'],
    },
    'cl-valle-del-limari': {
        'history': ('The first vines came in the middle of the 16th century. Later the valley was best known for pisco, goat cheese and old rock drawings. In the 1990s, growers planted Chardonnay and Sauvignon Blanc, and within about 15 years Limarí became one of the best-known places for fresh Chilean Chardonnay.',
                    [(1994, 'Chile puts Valle del Limarí on its wine map (Decreto 464)')], [LMW, WOC, CLBCN]),
        'land': ('Summary, in our own words, of texts by Wines of Chile, a producer and Wikipedia.\n\nThe valley lies in the dry north of Chile, near the town of Ovalle. Only about 95 mm of rain falls in a year, so the vines need drip watering.\n\nEvery morning a sea fog called camanchaca comes in from the Pacific Ocean. It burns off later, and a sea breeze cools the afternoon. Limarí is one of the few places in Chile with chalky soils. High up near Río Hurtado, Malbec grows between 1,600 and 1,800 m.', [WOC, LMW, LMM]),
        'rules': CL_RULES('Valle del Limarí'), 'law': [CLLAW], 'search': ['limari', 'limarí', 'limari valley'],
    },
}
# the new area, in the form batch 13 uses for areas without a register entry
SG = {
    'history': ('Farmers from Germany settled here from 1824, and farmers from northern Italy from 1875. The Italians brought their wine culture, and the American grape Isabella became the base of Brazilian wine. Over time it became the largest wine region of Brazil. From the 1970s, wineries planted more European grapes for fine wine. In 2002, Vale dos Vinhedos became the first protected wine name of the country.',
                [(1875, 'Farmers from northern Italy settle in the hills'), (1970, 'More European grapes from the 1970s on'), (2002, 'Vale dos Vinhedos becomes the first protected wine name of Brazil')], [BRG, BRT, BRI, BRD, S('https://en.wikipedia.org/wiki/Serra_Ga%C3%BAcha', 'Serra Gaúcha', 'Wikipedia', 'secondary')]),
    'land': ('Summary, in our own words, of two texts by Embrapa, the Brazilian farm research institute.\n\nSerra Gaúcha is hill country in the north-east of Rio Grande do Sul, about two hours by car from Porto Alegre. The wine areas lie between about 120 and 885 m, many of them above 400 m, on hills of volcanic rock.\n\nSummers are mild and humid. About 1,770 mm of rain falls in a year, spread over all twelve months. Growers do not need to water the vines, but rain near the harvest can make a year difficult. Grapes for sparkling wine are picked early, which suits this climate.', [BRG, BRM, BRD]),
    'styles': {'rules': {'ageing': [], 'note': 'No rules exist for Serra Gaúcha as a whole. Each protected area inside it has its own rule book.'}, 'sources': [BRG]},
    'producers': (['Almaúnica', 'Casa Perini', 'Cave Geisse', 'Lidio Carraro', 'Miolo', 'Pizzato', 'Salton'], BRD, 'The wineries visited in one travel guide, in A–Z order; not a ranking.'),
    'search': ['Serra Gaucha', 'Bento Gonçalves', 'Bento Goncalves', 'Garibaldi', 'Caxias do Sul'],
}
KNOWN_AS = {'criolla-grande-sanjuanina': ['Criolla Grande Sanjuanina', 'Criolla Sanjuanina'], 'pedro-gimenez': ['Pedro Jiménez'], 'moscatel-rosado': ['Moscatel Rosada', 'Moscatel Rosada de Talca'],
            'isabella': ['Isabel', 'Uva Fragola'], 'niagara': ['Niágara Branca'], 'ancellotta': ['Lancellotta'],
            'alicante-henri-bouschet': ['Tintorera', 'Garnacha Tintorera']}

if __name__ == '__main__':
    for gid, x in NEW_GRAPES.items():
        b14.new_grape(gid, x)
    # the vine catalogue names no country for Moscatel Rosado
    s = b14.load('data/web/search.json')
    for e in s:
        if e['id'] in NEW_GRAPES:
            e['s'] = e['s'].removesuffix(' · ')
    b14.save('data/web/search.json', s)
    for rid, x in R.items():
        b10.apply(rid, x)
    for rid, x in NEW.items():
        b13.new_area(rid, x)
    b13.area('br-serra-gaucha', SG)
    b13.A, b13.KNOWN_AS = {**R, 'br-serra-gaucha': SG, 'es-rioja': {'search': ['La Rioja']}}, KNOWN_AS
    b13.names()
    print(len(R) + len(NEW), 'regions')
