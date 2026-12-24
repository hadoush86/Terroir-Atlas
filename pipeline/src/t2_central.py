"""Tier 2-4 (22 Dec 2026): eight wine areas from Switzerland to Bulgaria.

Two Swiss areas (no EU document) and one leading region each for Luxembourg, Slovenia, Czechia, Slovakia, Cyprus and Bulgaria.
Run after t2_south.py. Safe to run again: every value is set, not appended.
"""
if __name__ == '__main__':  # before the imports: these need packages the check may not have
    from published import base_step
    base_step(__file__)
import json
import re

import batch8_portugal_greece as b8
import batch11_spain_italy as b11
import batch12_east as b12
from batch9_usa import ROOT, S, RULE, load

b8.LANG.update({'lu': 'French', 'si': 'Slovenian', 'cz': 'Czech', 'sk': 'Slovak', 'cy': 'Greek', 'bg': 'Bulgarian'})
EA = lambda n, name, lang: S(f'https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/{n}', f'{name}: official single document (in {lang})', 'European Commission, eAmbrosia')
OWN = 'Summary, in our own words, of '

# Switzerland
VSW = S('https://www.swisswine.com/en/swiss-wine-regions/valais-wine-region', 'Valais wine region', 'Swiss Wine')
VSB = S('https://swisswinevalais.ch/media/kzlhowem/ivv-brochure-2023-fr-web.pdf', 'Valais wines, brochure 2023 (in French)', 'Interprofession de la vigne et du vin du Valais')
VSF = S('https://old.lesvinsduvalais.ch/en/cepage/le-fendant-chasselas', 'Fendant (Chasselas)', 'Les Vins du Valais')
VSP = S('https://old.lesvinsduvalais.ch/en/cepage/petite-arvine', 'Petite Arvine', 'Les Vins du Valais')
VST = S('https://www.valais.ch/en/taste/valais-specialties/wine', 'Valais wine', 'Valais tourism office')
VDW = S('https://www.swisswine.com/en/swiss-wine-regions/vaud-wine-region', 'Vaud wine region', 'Swiss Wine')
VDA = S('https://www.myvaud.ch/en/Z14230/the-vaudois-wine-regions-and-their-aoc-wines', 'The Vaudois wine regions and their AOC wines', 'Vaud tourism office')
LVT = S('https://myvaud.ch/en/Z14243', 'Lavaux, vineyard terraces', 'Vaud tourism office')
LVF = S('https://www.bak.admin.ch/dam/bak/en/dokumente/baukultur/archaelogie-denkmalpflege/factsheet-lavaux.pdf.download.pdf/40_50_00_05-Lavaux%20vignoble%20en%20terrasses%20EN.pdf', 'Lavaux, Vineyard Terraces: World Heritage fact sheet', 'Federal Office of Culture, Switzerland')
DZV = S('https://www.vinum.eu/fileadmin/user_upload/Reportagen/2019/1911/1911_INT/1911_REPO_Dezaley/1911_Dezaley_Facts.pdf', 'Dézaley: facts (2019)', 'VINUM', 'reliable')
DZC = S('https://www.vaud.ch/en/tourism/activites/dezaley-grand-cru-aoc', 'Dézaley Grand Cru AOC', 'Vaud tourism office')
DZT = S('https://terresdelavaux.squarespace.com/lavaux-wines/p/dezaley', 'Dézaley', 'Terres de Lavaux (producer)', 'secondary')

G = {
    'ch-valais-wallis': {
        'history': ('Valais keeps very old local grapes. Rèze and Humagne Blanc are named in a document of 1313, Heida in 1586 and Petite Arvine in 1602. In 1848 Chasselas and Pinot Noir arrived from the neighbouring canton of Vaud. Chasselas became Fendant, the best-known white wine here, and the red blend Dôle followed in the 1850s. The protected name, or AOC, was brought in from 1990.',
                    [(1313, 'Rèze and Humagne Blanc are named'), (1602, 'Petite Arvine is named'), (1848, 'Chasselas and Pinot Noir arrive from Vaud'), (1990, 'The AOC rules begin')], [VSB]),
        'land': (OWN + 'the pages and brochure of the Swiss and Valais wine bodies.\n\nValais is the upper valley of the Rhône, high in the Alps. It is the largest wine canton of Switzerland, with 4,636 hectares, about a third of all Swiss vines. The mountains keep rain away: only about 650 mm falls each year, with around 2,500 hours of sun. A warm, dry wind called the foehn helps the grapes ripen. At Visperterminen vines climb to 1,100 metres.\n\nSoils change along the valley. Lower down, from Martigny to Saillon, there is granite under fine wind-blown dust. From Sion to Sierre the ground is very chalky. There are also slate, old glacier stones, and fans of gravel such as the one at Chamoson.', [VSW, VSB]),
        'search': ['valais', 'wallis'],
    },
    'ch-lavaux': {
        'history': ('Vines are old here, but the great terraces go back to the 11th century, when Benedictine and Cistercian monks owned the land. Many generations of growers have kept up the stone walls since. In 2007 UNESCO put the terraces of Lavaux on the World Heritage list.',
                    [(2007, 'Lavaux becomes a UNESCO World Heritage site')], [LVF, LVT]),
        'land': (OWN + 'the pages of Swiss Wine, the Vaud tourism office and the Federal Office of Culture, and a fact sheet by the wine magazine VINUM.\n\nLavaux is a strip of steep, south-facing slopes above Lake Geneva. It runs for about 30 km, from the edge of Lausanne to Chillon Castle. There are about 800 hectares of vines. Growers speak of “three suns”: the one in the sky, the one mirrored by the lake, and the heat that the stone walls give back.\n\nTwo small places inside Lavaux have protected names of their own: Dézaley (about 54 hectares) and Calamin (about 16). In Dézaley vines grow at 385 to 550 metres. About 1,100 mm of rain falls each year and the average is 10.5 °C. The ground is chalky, with marl, sandstone and a natural concrete of pebbles left by the Rhône glacier.', [VDW, VDA, LVT, LVF, DZV]),
        'search': ['lavaux terraces', 'lavaux vineyard terraces'],
    },
}

# Luxembourg
LU_SD = EA(21271, 'Moselle Luxembourgeoise', 'French')
LU_BR = S('https://aop.public.lu/dam-assets/publications/20150429-depliant-aop-gb.pdf', 'AOP Moselle Luxembourgeoise, leaflet of 2015', 'Government of Luxembourg')
LU_VC = S('https://vins-cremants.lu/en/moselle/', 'The Moselle', 'Vins et Crémants Luxembourg')
LU_GV = S('https://luxembourg.public.lu/en/visit/flavours/moselle-a-grape-and-wine-growing-region.html', 'The Moselle, a grape and wine-growing region', 'Government of Luxembourg')
LU_CR = S('https://luxembourg.public.lu/en/society-and-culture/culinary-delights/cremant-de-luxembourg.html', 'Crémant de Luxembourg', 'Government of Luxembourg')

# Slovenia
SI_SD = EA(15961, 'Goriška Brda', 'Slovenian')
SI_JR = S('https://jancisrobinson.com/articles/rebularibolla-living-borderline', 'Rebula/Ribolla: living on the borderline', 'JancisRobinson.com', 'reliable')
SI_BR = S('https://www.brda.si/taste/wine/2012101211105403/Rebula/', 'Rebula', 'Brda tourism office')
SI_KB = S('https://irp.cdn-website.com/89b04f2f/files/uploaded/deBaguer_Single_Vineyard_rebula.pdf', 'De Baguer single-vineyard Rebula', 'Klet Brda (producer)', 'reliable')
SI_DC = S('https://www.decanter.com/sponsored/brdas-rebula-a-cinderella-story-541907/', 'Brda’s Rebula: a Cinderella story (sponsored article)', 'Decanter', 'secondary')
# Czechia
CZ_SD = EA(17075, 'Morava', 'Czech')
CZ_VC = S('https://vinarskecentrum.cz/en/o-vine/historie-a-soucasnost', 'History and present', 'National Wine Centre, Valtice')
CZ_MW = S('https://www.visitczechia.com/en-us/campaigns/2024/wine-tourism-in-czechia/moravia-wine-region', 'Moravia wine region', 'CzechTourism')
CZ_FD = S('https://visitczechia.com/en-us/campaigns/2024/wine-tourism-in-czechia/wine-and-gastronomy', 'Wine and gastronomy', 'CzechTourism')
CZ_WF = S('https://www.vinazmoravyvinazcech.cz/en/encyclopedia/how-to-enjoy-wine/wine-and-health/how-to-enjoy-white-wine', 'How to enjoy white wine', 'Wines from Moravia and Bohemia (Wine Fund)')
# Slovakia
SK_SD = EA(11792, 'Malokarpatská', 'Slovak')
SK_WR = S('https://slovakia.travel/en/little-carpathian-wine-route', 'Little Carpathian wine route', 'Slovakia Travel (national tourism)')
SK_SM = S('https://slovakia.travel/en/small-carpathians-smell-of-wine-and-craftsmanship', 'The Small Carpathians smell of wine and craftsmanship', 'Slovakia Travel (national tourism)')
SK_RA = S('https://staryweb.raca.sk/5149-en/viticulture-and-winemaking', 'Viticulture and winemaking', 'Bratislava-Rača (city district)')
SK_DV = S('https://www.decanter.com/sponsored/slovakias-viajur-where-the-past-meets-the-future-526774/', 'Slovakia’s ViaJur (sponsored article)', 'Decanter', 'secondary')
SK_DH = S('https://www.decanter.com/wine/central-eastern-europe/the-little-carpathian-wine-region-the-history-behind-the-glass/', 'The Little Carpathian wine region: the history behind the glass', 'Decanter', 'secondary')
SK_DW = S('https://www.decanter.com/wine/central-eastern-europe/the-little-carpathian-wine-region-slovak-wineries-to-watch/', 'The Little Carpathian wine region: Slovak wineries to watch', 'Decanter', 'secondary')

# Cyprus
CY_SD = EA(11435, 'Koumandaria', 'Greek')
CY_WP = S('https://en.wikipedia.org/wiki/Commandaria', 'Commandaria', 'Wikipedia (CC BY-SA 4.0)', 'secondary')
CY_FW = S('https://worldoffinewine.com/travel/commandaria-ancient-sweet-cyprus-wine', 'Commandaria: the ancient sweet wine of Cyprus', 'The World of Fine Wine', 'reliable')
CY_EH = S('https://insights.ehotelier.com/insights/2024/10/21/commandaria-the-wine-for-kings-the-king-of-wines/', 'Commandaria: the wine for kings', 'eHotelier', 'secondary')
CY_CM = S('https://cyprus-mail.com/2026/12/09/what-to-pour-with-meze-a-course-by-course-guide-to-cypriot-wines', 'What to pour with meze: a guide to Cypriot wines', 'Cyprus Mail', 'reliable')
# Bulgaria
BG_SD = EA(11830, 'Trakiyska nizina', 'Bulgarian')
BG_FA = S('https://www.falstaff.com/nordics/regions/bulgaria-upper-thracian-plain', 'Upper Thracian Plain', 'Falstaff', 'reliable')
BG_WP = S('https://en.wikipedia.org/wiki/Bulgarian_wine', 'Bulgarian wine', 'Wikipedia (CC BY-SA 4.0)', 'secondary')
BG_JR = S('https://jancisrobinson.com/articles/bulgarian-wine-today', 'Bulgarian wine today', 'JancisRobinson.com', 'reliable')
BG_AO = S('https://www.atlasobscura.com/foods/mavrud-wine-bulgaria', 'Mavrud', 'Atlas Obscura', 'secondary')
BG_IM = S('https://bulgarianwine.com/?p=420', 'Mavrud', 'BulgarianWine.com (importer)', 'secondary')

R = {
    'lu-moselle-luxembourgeoise': {
        'spec': LU_SD, 'body': 'Institut viti-vinicole (IVV), Remich',
        'year': (None, 'No single year. The state quality mark, the Marque Nationale, dates from 1935, and the protected name came in the 1980s. The EU register dates its protection from 1973.', [LU_VC, LU_SD]),
        'history': ('Celts, Gauls and Romans grew vines along the Moselle, and monasteries spread them further in the Middle Ages. After the hard winter of 1709 the Moselle was once again the only wine area in the country. In the late 19th century about 90% of the vineyard was Elbling, which went to Germany for blending. In 1922 Luxembourg made a customs union with Belgium, and growers began to plant other grapes. A wine institute opened in Remich in 1925, a state quality mark followed in 1935, and the protected name came in the 1980s.',
                    [(1709, 'A hard winter leaves the Moselle as the only wine area'), (1922, 'Customs union with Belgium'), (1925, 'A state wine institute opens in Remich'), (1935, 'The Marque Nationale, a state quality mark')], [LU_VC, LU_GV]),
        'wine': 'Most wines are white and made from one grape. Elbling, Pinot Blanc and Riesling give lively wines. Rivaner, Auxerrois and Pinot Gris give rounder, more scented ones.\n\nMost whites have 11 to 13% alcohol and a little sugar, 5 to 12 g per litre. Acidity is usually 5 to 9 g per litre.\n\nReds and rosés come from Pinot Noir, Pinot Noir Précoce, Saint Laurent and Gamay. Their acidity is lower, at 4 to 6 g per litre.',
        'link': 'The vineyard lies on old rocks from the Triassic period, and it has two parts.\n\nMore than half of the vines grow in the south, mostly in the canton of Remich. The soil is deep, with gypsum and marl. Wines from here are round and soft.\n\nIn the north, in the canton of Grevenmacher, the ground is shell limestone. Wines from here are firmer when young and can become very fine with time.',
        'styles': {'Vins rouges': 'Red wines', 'Vins rosés': 'Rosé wines'},
        'rules': {'ageing': [RULE('Crémant de Luxembourg', 'Sparkling wine from hand-picked grapes; at least 9 months on the yeast in the bottle')],
                  'note': 'The document shown gives no planting density. Late-harvest, ice and straw wines follow a national rule of 2001 that is not summarised here.'},
        'note': 'Read from the single document in the EU register and the official leaflet of 2015.', 'summary': None,
        'grapes_note': 'The official document allows 15 grapes. Rivaner is the local name for Müller-Thurgau.',
    },
    'si-goriska-brda': {
        'spec': SI_SD, 'body': None,
        'year': (None, 'Not in the sources read. The EU register dates its protection from 17 February 2006.', [SI_SD]),
        'history': ('Rebula, the main grape, is first named in Brda in the record of a vineyard sale in 1336. In a land survey under Empress Maria Theresa in 1751, the best Rebula sites were valued highest. The vine pest phylloxera arrived in 1890. In 1947 a new border split these hills: most went to Yugoslavia, today Slovenia, and the rest, called Collio, stayed in Italy. A big wine cellar owned by the growers was founded in 1957.',
                    [(1336, 'Oldest record of Rebula in Brda'), (1751, 'A land survey values Rebula sites highest'), (1890, 'Phylloxera arrives'), (1947, 'A new border divides the hills'), (1957, 'The growers’ cellar Klet Brda is founded')], [SI_JR, SI_KB]),
        'wine': 'White wines are golden yellow, sometimes close to amber. They are warm, rich and long, with 12.5 to 16% alcohol. They smell of ripe and dried fruit and herbs rather than fresh flowers.\n\nIn dry, warm autumns some grapes, such as Rebula and Chardonnay, are dried on straw. The sweet wine made from them has 12 to 15% alcohol. It spends two to four years in wood before it is sold.\n\nRed wines come from very ripe grapes. They are deep in colour and high in alcohol, with tannins made to last in wood.',
        'link': 'Goriška Brda is a land of low hills in the far west of Slovenia. The tops are gently rounded and reach about 350 metres. The slopes below are mostly steep, so growers have cut terraces to stop rain washing the soil away.\n\nThe ground is flysch, thin layers of marl and sandstone from an old sea. On the steepest slopes the soil is shallow and full of stones. On gentler slopes it is more than 60 cm deep, with a good, crumbly structure.',
        'styles': {'Bela vina': 'White wines', 'Rose vina': 'Rosé wines', 'Rdeča vina': 'Red wines'},
        'rules': {'ageing': [RULE('Wine from dried grapes', 'The document says these wines spend two to four years in wood before sale. It describes this as local practice, not as a minimum.')], 'note': 'The document shown gives no planting density.'},
        'note': 'Read from the single document in the EU register.', 'summary': None,
        'grapes_note': 'Every variety the rule book permits. Rebula is the local name for Ribolla Gialla.',
    },
    'cz-morava': {
        'spec': CZ_SD, 'body': None,
        'year': (None, 'Not in the sources read. The EU register dates its protection from 17 February 2006.', [CZ_SD]),
        'history': ('The story of wine here is linked to the Roman Tenth Legion, which had a camp near today’s Mušov in the 2nd century. The great age came between the 14th and 16th centuries, when vineyards surrounded many towns and monasteries. Around 1900 the vine pest phylloxera did great damage, and early in the 20th century only 3,800 hectares were left. A wine school opened in Valtice in 1873. A new wine law came in 1995, and in 2004 the country joined the European Union.',
                    [(1873, 'A wine school opens in Valtice'), (1995, 'A new wine law'), (2004, 'The Czech Republic joins the European Union')], [CZ_VC]),
        'wine': 'White wines smell of flowers and fruit: green apple, pear, quince, meadow flowers, jasmine and a little citrus. They are delicate, with spicy acidity.\n\nRosé tastes of cherry and forest fruit, above all wild strawberry and raspberry. Reds show cherry, sour cherry and dried plum, with soft tannins.\n\nWines are ranked by how ripe the grapes were. The Czech scale, °NM, counts the kilos of sugar in 100 litres of juice: 15 for quality wine, 19 for “kabinetní víno” and 21 for “pozdní sběr”, or late harvest.',
        'link': 'Summary, in our own words, of pages by the National Wine Centre and CzechTourism. Our copy of the official document has no text on the land.\n\nMoravia is the south-east of the Czech Republic and holds about 96% of the country’s vines. It has four parts.\n\nZnojmo, in the west, is known for scented white wines. Mikulov lies around the limestone hills of Pálava. Velké Pavlovice, in the middle, is sunny and the home of red wine. Slovácko, in the east, grows many local grapes.',
        'styles': {}, 'rules': {'note': 'Our copy of the official document stops after the late-harvest wines, so rules for the higher levels are missing here.'},
        'note': 'Read from the single document in the EU register. Our copy is incomplete, so some higher levels are missing here. The document ties no grape to a single wine.', 'summary': None,
        'grapes_note': 'Every variety the rule book permits.',
    },
    'sk-malokarpatska': {
        'spec': SK_SD, 'body': None,
        'year': (None, 'Not in the sources read. The EU register dates its protection from 17 February 2006.', [SK_SD]),
        'history': ('Written records of vineyards at Rača, now part of Bratislava, begin in the 13th century. Svätý Jur is first named in 1209 and became a free royal town in 1647. In 1767 Empress Maria Theresa gave Rača the right to supply its wine to the imperial court. The best-known wine there is Frankovka, a red. In the 1950s and 1960s local researchers bred new grapes such as Devín, Hron and Váh. In the 1990s vineyards went back to private owners.',
                    [(1209, 'Svätý Jur is first named'), (1647, 'Svätý Jur becomes a free royal town'), (1767, 'Rača may supply wine to the imperial court')], [SK_RA, SK_DV, SK_DH]),
        'wine': 'The grapes get very ripe here. The wines are full and strong in flavour, with pleasant acidity, and are good for keeping. Reds can be tannic when young and turn velvety with age.\n\nWines are ranked by how ripe the grapes were, on the °NM scale, which counts the kilos of sugar in 100 litres of juice. The basic level needs 16 and quality wine 16.5. Above them come “kabinetné” at 19 and late harvest at 21. Selected grapes need 23, 26 or 28. For ice wine the grapes must be frozen on the vine, at −7 °C or colder.',
        'link': 'Summary, in our own words, of tourism pages and articles in Decanter. Our copy of the official document has no text on the land.\n\nThe vineyards follow the foot of the Small Carpathians, a chain of low, wooded hills. They run from Bratislava through Svätý Jur, Pezinok and Modra to Trnava.\n\nTo the south-east the soils are heavier loam. To the north-west they are lighter, from sandy to stony. Around Svätý Jur the vines grow on granite and sand.',
        'styles': {}, 'rules': {'note': 'The yield limit is for the basic level. The official document ties no grape to a single level, except that a wine named after a grape must be made from it.'},
        'note': 'Read from the single document in the EU register. Each level may be white, rosé or red. The document names some more sparkling and sweet types without describing them.', 'summary': None,
        'grapes_note': 'Every variety the rule book permits. Frankovka modrá is the local name for Blaufränkisch.',
    },
    'cy-koumandaria': {
        'spec': CY_SD, 'body': None,
        'year': (1990, 'A national law of 1990 fixed the 14 villages, and the yield limits were set in the same year. The EU register dates its protection from 17 February 2006.', [CY_FW, CY_SD]),
        'history': ('Sweet wine from sun-dried grapes is very old in Cyprus. The official document compares it to a method that the Greek poet Hesiod described in ancient times. Tradition says it was poured at the wedding of King Richard the Lionheart, held on the island in the 12th century. The name comes from the “Grande Commanderie”, the lands near Limassol held by crusader knights: first the Templars, then the Knights of Saint John. From the 1920s growers worked together in cooperatives.',
                    [(1312, 'The Knights of Saint John take over from the Templars'), (1571, 'The Ottomans conquer Cyprus'), (1990, 'A law fixes the 14 villages')], [CY_SD, CY_WP, CY_FW]),
        'wine': 'There are two types, and both are sweet.\n\nThe liqueur wine has alcohol added. On average it has 14.5% alcohol and 180 g of sugar per litre. It is deep in colour, full and rich, with a strong, complex smell and a very long finish.\n\nThe other type has no alcohol added. On average it has 12% alcohol and 220 g of sugar per litre. It is rich and complex too, with a finish of medium length.\n\nIn both, good acidity balances the sugar.',
        'link': 'The vineyards lie in the hills north of Limassol, at 400 to 900 metres.\n\nIn the west the slopes are gentle, on poor limestone soil. In the east they are the steep, rocky end of the Troodos mountains, on volcanic ground, and growers build terraces.\n\nSummers are hot and dry. The yearly average is 17.7 °C, and about 650 mm of rain falls, mostly from December to March. The grapes are picked very ripe and then dry in the sun, which makes the juice far sweeter.',
        'styles': {},
        'rules': {'ageing': [RULE('Both types', 'At least two years in oak barrels')], 'note': 'At harvest, Xynisteri needs at least 212 g of sugar per litre of juice and Mavro 258 g. After drying in the sun it must be 390 to 450 g.'},
        'note': 'Read from the single document in the EU register. No shares are fixed for the two grapes, and the document states no colour.', 'summary': None,
        'grapes_note': 'Only these two grapes are allowed. The document calls the red one “Ntopio Mavro”, the local Mavro.',
        'principal': ['xynisteri', 'mauro'],
    },
}

BG = {
    'spec': BG_SD, 'body': None, 'eu_categories': ['Wine'],
    'year': (2005, 'Bulgaria has used this wide regional name, and one for the Danube plain, since 2005. The EU register dates its protection from 28 April 2007.', [BG_JR, BG_SD]),
    'history': ('People have probably made wine in Bulgaria for about 6,000 years, and Homer wrote about the wine of ancient Thrace. In 1947 the state took over the vineyards and wineries. In the 1970s and 1980s most of the wine went to the Soviet Union. When democracy came back, many of these policies were reversed. Two wide regional names came in 2005, the Thracian Lowlands and the Danubian Plain. In 2007 Bulgaria joined the European Union.',
                [(1947, 'The state takes over the wine trade'), (2005, 'The two regional names begin'), (2007, 'Bulgaria joins the European Union')], [BG_FA, BG_WP, BG_JR, BG_AO]),
    'wine': 'White wines are golden with a green tint. The smell is strong, with flowers and sweet notes, and the taste is full and fruity.\n\nRosé smells of wild strawberry and cherry. It is fresh and juicy.\n\nReds are dark ruby. They smell of red and black fruit and are full in body, with ripe, soft tannins.\n\nEvery wine has at least 10% alcohol. Each colour may be dry, medium-dry, medium-sweet or sweet.',
    'link': 'This very large area covers the south of Bulgaria. It runs from the Struma valley in the west to the Black Sea in the east. The Balkan Mountains close it off to the north, and the Rila, Rhodope and Strandzha mountains to the south.\n\nVines grow on flat or gently rolling land at 100 to 500 metres. The northern mountains block cold air, so winters are mild, with an average of about 0 °C in January. Summers are hot and dry, at 21.5 to 24.5 °C in the warmest month. About 500 to 650 mm of rain falls each year. Warm air from the Mediterranean comes up the river valleys.\n\nThe most common soil is reddish-brown forest soil. There are also soils rich in lime, and river soils.',
    'styles': {}, 'rules': {'note': 'The document shown gives no yield limit or planting density.'},
    'note': 'Read from the single document in the EU register. White wine may also be made from the dark grapes Mavrud, Pinot Noir and Pamid.', 'summary': None,
    'grapes_note': 'The main grapes that the official document lists. The full permitted list is not in the sources read.', 'somm_notes': None,
}

NAMES = {'cy-koumandaria': ['commandaria', 'koumandaria', 'cyprus sweet wine'],
         'bg-trakiyska-nizina': ['thracian lowlands', 'thracian valley', 'thracian plain', 'upper thracian plain', 'thrace', 'trakia'],
         'si-goriska-brda': ['brda', 'goriska brda', 'brda hills'], 'cz-morava': ['moravia', 'mikulov', 'znojmo', 'velke pavlovice', 'slovacko'],
         'sk-malokarpatska': ['small carpathians', 'little carpathians', 'male karpaty', 'pezinok', 'modra'], 'lu-moselle-luxembourgeoise': ['luxembourg moselle', 'moselle luxembourg', 'cremant de luxembourg']}


def prepare():
    """Small faults in the older records, put right before the shared code runs."""
    p = ROOT / 'data/regions/lu-moselle-luxembourgeoise.json'
    d = json.loads(p.read_text())
    for t in d['official_texts'].values():  # the document is in French, not German
        t['lang'] = 'fr'
        for s in t['sources']:
            s['note'] = s.get('note', '').replace('official German text', 'official French text')
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1))
    for rid, src in (('cz-morava', [CZ_MW, CZ_VC]), ('sk-malokarpatska', [SK_WR, SK_DV])):  # the saved documents have no text on the land
        p = ROOT / f'data/regions/{rid}.json'
        d = json.loads(p.read_text())
        d['official_texts']['link'] = {'text': '', 'lang': 'en', 'machine_translated': False, 'sources': src}
        p.write_text(json.dumps(d, ensure_ascii=False, indent=1))
    p = ROOT / 'data/regions/cy-koumandaria.json'
    d = json.loads(p.read_text())
    d['grapes'].pop('principal_unresolved', None)  # “Ntopio Mavro” is Mavro, which the list already has
    d['grapes']['spec_names'] = {'xynisteri': 'Xynisteri', 'mauro': 'Ntopio Mavro'}
    d['gaps']['items'] = [i for i in d['gaps']['items'] if i['what'] != 'Grape names not linked to a variety']
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1))
    p = ROOT / 'data/regions/bg-trakiyska-nizina.json'
    d = json.loads(p.read_text())
    num = lambda n: re.sub(r'^\d+ ', '', n)
    d['grapes']['spec_names'] = {k: num(v) for k, v in d['grapes']['spec_names'].items()}
    d['grapes']['principal_unresolved'] = [num(n) for n in d['grapes']['principal_unresolved']]
    for i in d['gaps']['items']:
        if i.get('names'):
            i['names'] = [num(n) for n in i['names']]
    d['completeness']['missing'] = [m for m in d['completeness']['missing'] if m != 'all content groups']
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1))
    # list numbers and stray law text that the extract kept as grape names
    linked = {'Tramín červený', 'Tramín Cervený', 'Tramín Cervený B', 'Sauvignon'}  # Gewürztraminer and Sauvignon Blanc, already in both lists
    for rid in ('cz-morava', 'sk-malokarpatska'):
        p = ROOT / f'data/regions/{rid}.json'
        d = json.loads(p.read_text())
        clean = lambda ns: [m for m in (re.sub(r'^\d+ ', '', n) for n in ns) if m not in linked and not m.startswith('smyslu článku')]
        d['grapes']['principal_unresolved'] = clean(d['grapes'].get('principal_unresolved', []))
        for i in d['gaps']['items']:
            if i.get('names'):
                i['names'] = clean(i['names'])
        d['gaps']['items'] = [i for i in d['gaps']['items'] if i.get('names') != []]
        p.write_text(json.dumps(d, ensure_ascii=False, indent=1))


def names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, ns in [*((r, x['search']) for r, x in G.items()), *NAMES.items()]:
        e = by['region', rid]
        e['n'] += [k for k in (b11.norm(n) for n in ns) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')))


if __name__ == '__main__':
    prepare()
    for rid, x in G.items():
        b12.area(rid, x)
    b11.run(R)
    b8.apply('bg-trakiyska-nizina', BG)
    names()
    print(len(G) + len(R) + 1, 'regions')
