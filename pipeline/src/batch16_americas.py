"""Batch 16 (rest of the Americas, 22 Dec 2026): history, land and label rules for nine wine areas in Argentina, Brazil and Chile,
from the wine laws and the national wine bodies. Adds the grape Moscatel Rosado. Safe to run again: every value is set, not appended.
"""
import batch10_south as b10
import batch13_england_canada as b13
import batch14_asia as b14
from batch9_usa import S
from batch10_south import AR_RULES, INVL, UCOB, WOFA

INVS = S('https://argentina.gob.ar/sites/default/files/2018/10/anuario_superficie_2024.pdf', 'Informe anual de superficie 2024 (in Spanish)', 'Instituto Nacional de Vitivinicultura (INV), Argentina')
INVI = S('https://www.argentina.gob.ar/sites/default/files/2022/04/i.g._y_d.o.c._de_la_republica_argentina.pdf', 'Indicaciones Geográficas y Denominaciones de Origen (in Spanish)', 'Instituto Nacional de Vitivinicultura (INV), Argentina')
PATP = S('https://eeeuu.cancilleria.gob.ar/userfiles/treasure_hunting_for_wines_in_patagonia_0.pdf', 'Treasure hunting for wines in Patagonia (slides)', 'Embassy of Argentina in the United States')
PATV = WOFA('destacadas/patagonia', 'Patagonian valleys, the last southern frontier')
SJB = S('https://blog.winesofargentina.com/?p=13664', 'The wines of San Juan: the road to freshness (in Spanish)', 'Wines of Argentina')
SJP = S('https://api.winesofargentina.org/uploads/web/regiones/cuyo/san-juan/pdf/PROVINCE-SAN-JUAN-ENG.pdf', 'San Juan (INV figures, end of 2024)', 'Wines of Argentina')
LRB = S('https://blog.winesofargentina.com/?p=20980', 'La Rioja and the Famatina Valley', 'Wines of Argentina')
LRV = S('https://blog.winesofargentina.com/?p=15342', 'The valleys of La Rioja', 'Wines of Argentina')
LRP = S('https://api.winesofargentina.org/uploads/web/regiones/cuyo/la-rioja/pdf/PROVINCE-LA-RIOJA-ENG.pdf', 'La Rioja (INV figures, end of 2024)', 'Wines of Argentina')

NEW_GRAPES = {
    'moscatel-rosado': {'prime': 'MOSCATEL ROSADO', 'name': 'Moscatel Rosado', 'vivc': 8040, 'colour': 'rose', 'country': 'ARGENTINA', 'species': 'VITIS VINIFERA LINNÉ SUBSP. SATIVA (DE CANDOLLE) HEGI', 'cls': 'vinifera',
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
}
KNOWN_AS = {'criolla-grande-sanjuanina': ['Criolla Grande Sanjuanina', 'Criolla Sanjuanina'], 'pedro-gimenez': ['Pedro Jiménez'], 'moscatel-rosado': ['Moscatel Rosada', 'Moscatel Rosada de Talca']}

if __name__ == '__main__':
    for gid, x in NEW_GRAPES.items():
        b14.new_grape(gid, x)
    for rid, x in R.items():
        b10.apply(rid, x)
    b13.A, b13.KNOWN_AS = R, KNOWN_AS
    b13.names()
    print(len(R), 'regions')
