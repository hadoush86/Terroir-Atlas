"""Tier 2-5 (22 Dec 2026): nine wine areas in Portugal, Spain, Austria, Germany and Burgundy.

Run after t2_central.py. Safe to run again: every value is set, not appended.
"""
if __name__ == '__main__':  # before the imports: these need packages the check may not have
    from published import base_step
    base_step(__file__)
import json
import re

import batch8_portugal_greece as b8
import batch11_spain_italy as b11
import batch15_france_italy as b15
from batch9_usa import ROOT, S, RULE, load

b8.LANG.update({'es': 'Spanish', 'at': 'German', 'de': 'German', 'fr': 'French'})
EA = lambda n, name, lang: S(f'https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/{n}', f'{name}: official single document (in {lang})', 'European Commission, eAmbrosia')
WOP = lambda path, name: S(f'https://winesofportugal.com/en/discover/wine-regions/{path}/', name, 'Wines of Portugal (ViniPortugal)')
FWS = lambda path, title: S(f'https://www.foodswinesfromspain.com/en/wine/{path}', title, 'Foods and Wines from Spain (ICEX)')

# Portugal
BA_SD, BA_WP = EA(11155, 'Bairrada', 'Portuguese'), WOP('bairrada', 'Bairrada')
BA_DC = S('https://www.decanter.com/premium/regional-profile-bairrada-plus-top-wines-worth-seeking-out-446871/', 'Regional profile: Bairrada', 'Decanter', 'reliable')
BA_BG = S('https://www.decanter.com/wine/wine-regions/baga-for-beginners-486126/', 'Baga for beginners', 'Decanter', 'reliable')
BA_WF = S('https://winefolly.com/baga/', 'Baga', 'Wine Folly', 'secondary')
BA_CP = S('https://centerofportugal.com/poi/bairrada-wines', 'Bairrada wines', 'Centro de Portugal tourism office')
BA_IW = S('https://www.intowine.com/bairrada-home-portugals-baga-grape', 'Bairrada, home of Portugal’s Baga grape', 'IntoWine', 'secondary')
BA_PE = S('https://www.portugalexpert.de/en-portugal-bairrada-wine-guide-grapes-terroir-wine-tourism/', 'Bairrada wine guide', 'Portugal Expert', 'secondary')
LX_SD, LX_WP = EA(22310, 'Lisboa', 'Portuguese'), WOP('lisboa', 'Lisboa')
LX_WA = S('https://wineanorak.com/2022/12/30/the-lisboa-wine-region-portugal-a-mini-study-with-six-wines/', 'The Lisboa wine region: a mini study with six wines', 'The Wine Anorak', 'reliable')
LX_EN = S('https://en.wikipedia.org/wiki/Lisboa_VR', 'Lisboa VR', 'Wikipedia (CC BY-SA 4.0)', 'secondary')
LX_SB = S('https://www.systembolaget.se/produkt/vin/7431241', 'LAB Reserva, Lisboa (product page, in Swedish)', 'Systembolaget (Swedish alcohol monopoly)', 'reliable')
LX_AL = S('https://alko.fi/en/products/white-wine/lisboa/clams-mussels-scallops-and-oysters', 'White wines from Lisboa', 'Alko (Finnish alcohol monopoly)', 'reliable')
LX_BU = S('https://www.visitlisboa.com/en/p/lisbon-flavours/wine/bucelas', 'Bucelas', 'Visit Lisboa (tourism office)')
LX_NG = S('https://www.nationalgeographic.com/travel/article/paid-content-guide-to-lisboa-wine-region', 'A guide to the Lisboa wine region (paid content)', 'National Geographic, for the Lisboa wine region', 'secondary')
# Spain
AL_SD, AL_FW = EA(31224, 'Alicante', 'Spanish'), FWS('regions/the-mediterranean-coast/alicante-do', 'Alicante DO')
AL_HI = S('https://vinosalicantedop.org/historical-summary/?lang=en', 'Historical summary', 'Consejo Regulador, Vinos Alicante DOP')
AL_FP = S('https://vinosalicantedop.org/fondillon/en/pairing/', 'Fondillón: pairing', 'Consejo Regulador, Vinos Alicante DOP')
AL_MO = FWS('articles/2020/july/alicante-wines-monastrell', 'Alicante wines and Monastrell')
AL_WF = S('https://winefolly.com/grapes/monastrell-mourvedre/', 'Monastrell (Mourvèdre)', 'Wine Folly', 'secondary')
CA_SD = EA(29796, 'Calatayud', 'Spanish')
CA_SP = S('https://assets.publishing.service.gov.uk/media/6682b7cb5b0d63b556a4b545/Calatayud_DOP_20.pdf', 'Calatayud: product specification (in Spanish)', 'UK Government register of protected names')
CA_FW = FWS('regions/ebro-river-valley/calatayud_do', 'Calatayud DO')
CA_AR = S('https://www.aragon.es/documents/20127/674325/CALATAYUD_25_ANOS_PUBLICACION.pdf/d7025cfa-8136-f8f8-48fe-8c8e7b3678f0', 'Calatayud, 25 years (in Spanish)', 'Government of Aragon')
CA_RG = S('https://cdn.shopify.com/s/files/1/0604/5702/5674/files/Ficha_tecnica_Garnacha_Esp-Eng_compressed.pdf', 'Raíces Garnacha, Calatayud (technical sheet)', 'Producer', 'secondary')

# Austria
KR_SD = EA(11380, 'Kremstal', 'German')
KR_WP = S('https://magazine.wein.plus/great-vineyards-between-high-culture-and-lustiness-wine-growing-regions-in-austria-kremstal', 'Wine-growing regions in Austria: Kremstal', 'wein.plus magazine', 'reliable')
KR_GL = S('https://glossary.wein.plus/kremstal-dac-2', 'Kremstal DAC', 'wein.plus wine glossary', 'reliable')
KR_FA = S('https://falstaff.com/en/regions/austria-kremstal', 'Kremstal', 'Falstaff', 'reliable')
KR_DC = S('https://www.decanter.com/wine-news/austrias-kremstal-adopts-dac-appellation-85640', 'Austria’s Kremstal adopts DAC appellation', 'Decanter', 'reliable')
KR_WK = S('https://www.winzerkrems.at/en/range/white-wine/gruener-veltliner-kremstal-dac-reserve', 'Grüner Veltliner Kremstal DAC Reserve', 'Winzer Krems (producer)', 'secondary')
SS_SD = EA(11012, 'Südsteiermark', 'German')
SS_WB = S('https://steiermark.wine/en/original/winegrowing-regions/sudsteiermark/', 'Südsteiermark', 'Wein Steiermark (regional wine body)')
SS_DE = S('https://www.ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2018_II_299/BGBLA_2018_II_299.pdfsig', 'Decree on the Styrian DAC wines, Federal Law Gazette II No. 299/2018 (in German)', 'Rechtsinformationssystem des Bundes (RIS), Republic of Austria')
SS_GL = S('https://glossary.wein.plus/south-styria-dac', 'South Styria DAC', 'wein.plus wine glossary', 'reliable')
SS_FA = S('https://falstaff.com/en/regions/austria-southern-styria', 'Southern Styria', 'Falstaff', 'reliable')
SS_SJ = S('https://sommjournal.com/alpine-sauvignon-blancs-of-styria/', 'Alpine Sauvignon Blancs of Styria', 'The SOMM Journal', 'reliable')
SS_ST = S('https://www.steiermark.com/de/Magazin/Wissenswertes-ueber-den-steirischen-Wein_mad_87641112', 'About Styrian wine (in German)', 'Styria tourism office')
# Germany
DWI = 'Deutsches Weininstitut (Wines of Germany)'
MR_SD = EA(11672, 'Mittelrhein', 'German')
MR_DW = S('https://www.winesofgermany.com/our-regions/growing-area/71/mittelrhein/', 'Mittelrhein (growing area)', DWI)
MR_VD = S('https://www.vdp.de/en/the-wines/the-vdpregions/mittelrhein', 'Mittelrhein', 'VDP, the association of leading German estates')
MR_GO = S('https://gold.rlp.de/en/wine/middle-rhine', 'Middle Rhine', 'State of Rhineland-Palatinate')
MR_EN = S('https://en.wikipedia.org/wiki/Mittelrhein_(wine_region)', 'Mittelrhein (wine region)', 'Wikipedia (CC BY-SA 4.0)', 'secondary')
HB_SD = EA(11671, 'Hessische Bergstraße', 'German')
HB_DW = S('https://www.winesofgermany.com/our-regions/growing-area/67/hessische-bergstrasse', 'Hessische Bergstraße (growing area)', DWI)
HB_LO = S('https://www.winesofgermany.com/our-regions/highlight-of-wine-culture/152/lorsch-abbey', 'Lorsch Abbey', DWI)
HB_HE = S('https://heppenheim.de/en/heppenheim-erleben/weinbau', 'Wine growing', 'Town of Heppenheim')
HB_FA = S('https://www.falstaff.com/en/regions/germany-hessian-mountain-road', 'Hessian Mountain Road', 'Falstaff', 'reliable')
HB_WG = S('https://www.heppenheim.de/pdf/heppenheim-erleben/tourismus/broschueren/23-weinfuehrer-bergstrasse.pdf?cid=8j', 'Bergstrasse wine guide (in German)', 'Town of Heppenheim')
# Burgundy
AC_SD = EA(11573, 'Aloxe-Corton', 'French')
AC_CC = EA(6074, 'Aloxe-Corton rule book', 'French')
AC_EN = S('https://en.wikipedia.org/wiki/Aloxe-Corton_wine', 'Aloxe-Corton wine', 'Wikipedia (CC BY-SA 4.0)', 'secondary')
AC_BR = S('https://www.burgundy-report.com/discover-burgundy/9-an-a-z-of-burgundian-appellations/aoc-aloxe-corton/', 'AOC Aloxe-Corton', 'Burgundy Report', 'reliable')
AC_IN = S('https://www.inao.gouv.fr/node/2139/printable/pdf', 'Aloxe-Corton (in French)', 'INAO')
AC_LL = S('https://louislatour.com/en/wines/231/aloxe-corton/2014', 'Aloxe-Corton 2014', 'Maison Louis Latour (producer)', 'secondary')
AC_AB = S('https://www.albert-bichot.com/en/aloxe-corton_151', 'Aloxe-Corton', 'Albert Bichot (producer)', 'secondary')

OECHSLE = 'Must weight (degrees Oechsle) measures how much sugar the grape juice holds.'
NUMBERED = {'01 Weißer Riesling': 'riesling-weiss', '03 Blauer Spätburgunder': 'pinot-noir', '05 Grüner Silvaner': 'silvaner-gruen', '06 Ruländer': 'pinot-gris', '08 Weißer Burgunder': 'pinot-blanc'}

R = {
    'pt-bairrada': {
        'spec': BA_SD, 'body': None,
        'year': (None, 'Sources disagree. Decanter says the area was marked out in 1986, and IntoWine gives 1979 for its borders. The EU register dates its protection from 24 December 1991.', [BA_DC, BA_IW, BA_SD]),
        'history': ('In 1137 Portugal’s first king, D. Afonso Henriques, allowed vines to be planted here, in return for a quarter of the wine. In the 18th century the Marquis of Pombal, the king’s powerful minister, ordered part of the vines to be pulled up. They were planted again under Queen Maria I. A wine school opened in 1887, and in 1890 came the first sparkling wine made like Champagne. Sparkling wine is still a trademark of the area. In 2003 the rules were opened to more grapes.',
                    [(1137, 'The king allows vines to be planted'), (1887, 'A wine school opens'), (1890, 'First traditional-method sparkling wine'), (2003, 'New rules allow more grapes')], [BA_WP, BA_SD, BA_IW, BA_CP, BA_DC]),
        'wine': 'Red wines have plenty of tannin and alcohol. Young ones smell of blackberry, bergamot and spice. They live very long, and with age they gain notes of wild berries, resin, honey and smoke.\n\nWhites are pale lemon in colour, sometimes with a green tint. They are fresh, with a light scent of flowers or fruit. Whites fermented in new barrels are more golden, with tropical and buttery notes.\n\nRosés are fruity and very fresh, and often show the character of Baga.\n\nSparkling wines are fresh and fruity, and turn toasty with age. The bubbles are fine.\n\nStill and sparkling wines have at least 11% alcohol, and reds called Clássico at least 12.5%.',
        'link': 'Bairrada lies between two rivers, the Vouga in the north and the Mondego in the south. The hills of Bussaco and Caramulo stand to the east, and the Atlantic to the west.\n\nThe sea is close, so nights are cool even when summer days are hot. This gives the wines their fresh acidity.\n\nThe land is low, open hills. Soils are mostly poor and run from sand to clay. Most vines grow on clay, or on clay with lime.',
        'styles': {'Bairrada branco': 'White wine', 'Bairrada tinto': 'Red wine', 'Bairrada rosado': 'Rosé wine'},
        'rules': {'ageing': [RULE('Sparkling wine', 'Second fermentation in the bottle, and at least 9 months in the cellar before sale'), RULE('Clássico (red)', 'Decanter gives 30 months of ageing before sale. The official document shown does not mention it.')],
                  'note': 'Reds may give up to 55 hl per hectare; whites, rosés and sparkling wines up to 70. Vines must be at least four years old.'},
        'note': 'Read from the single document in the EU register.', 'summary': None,
        'grapes_note': 'Every variety the rule book permits. The official document names no main grapes. Only red Clássico has a fixed share: at least 50% Baga.',
    },
    'pt-lisboa': {
        'spec': LX_SD, 'body': None, 'eu_categories': ['Wine', 'Liqueur Wine', 'Quality Sparkling Wine'],
        'year': (2009, 'The name changed from Estremadura to Lisboa in 2009. The EU register dates its protection from 8 August 2009.', [LX_WA, LX_EN, LX_SD]),
        'history': ('Vines spread here from the 12th century, thanks above all to the Cistercian monks of Alcobaça. Soldiers under the Duke of Wellington came to know the white wine of Bucelas, and in Britain it was later sold as “Lisbon Hock”. In the 1860s the vine pest phylloxera arrived in Portugal, but it could not live in the deep sand of Colares, by the sea, so old vines survived there. For many years the wide region was called Estremadura. In 2009 it became Lisboa.',
                    [(2009, 'Estremadura becomes Lisboa')], [LX_SD, LX_WP, LX_NG, LX_EN]),
        'wine': 'The wines are light and balanced, sometimes a little firm when young.\n\nWhites are lemon yellow, fruity and scented. Reds are full, with a strong scent and good alcohol, and they improve with age. Wines and sparkling wines have at least 11% alcohol.\n\n“Vinho leve” is a local light wine, with 10% alcohol at most. It is fruity or floral, and sharp and fresh in taste.\n\nLiqueur wine is stronger and has 15 to 22% alcohol.',
        'link': 'The region is a long strip beside the Atlantic, crossed by small streams. The hills of Candeeiros, Montejunto and Sintra rise behind it.\n\nIt has rocks of every age. Limestone is common on the slopes. There are also sandstone, clay, sand near the sea, river soils and some basalt.\n\nDamp winds blow in from the west, while summers are dry. So many kinds of hill, soil and grape give many kinds of wine.',
        'styles': {'Vinho branco': 'White wine', 'Vinho tinto': 'Red wine', 'Vinho rosado ou rosé': 'Rosé wine'},
        'rules': {'note': 'This is a wide regional name (PGI), so the rules are loose. The document shown gives no planting density.'},
        'note': 'Read from the single document in the EU register.', 'summary': None, 'somm_notes': None, 'steps': [],
        'tasting': [
            b11.wine('Vinho branco', 'White', 'white', 'still', 'lemon yellow', 'fruity and scented', 'light and balanced, with some length', 'Os brancos são de cor amarelo citrino, frutados, aromáticos e com alguma persistência.'),
            b11.wine('Vinho tinto', 'Red', 'red', 'still', 'red, violet or garnet', 'strongly scented', 'full, with marked alcohol; improves with age', 'Os vinhos tintos apresentam cor vermelha, violácea ou granada, são aromáticos, encorpados com sabor vinoso e força alcoólica acentuada e adquirem qualidade com o envelhecimento'),
            b11.wine('Vinho leve', 'Light wine', None, 'still', None, 'fruity, floral or both', 'low in alcohol, sharp and fresh', 'apresenta um baixo teor alcoólico, com aroma frutado e/ou floral e sabor acídulo denotando uma frescura harmoniosa.'),
        ],
        'grapes_note': 'Every variety the rule book permits. The official document gives this whole list as its main grapes, so it does not show which ones matter most.',
    },
    'es-alicante': {
        'spec': AL_SD, 'body': 'Consejo Regulador de la DOP Alicante',
        'year': (1932, 'Alicante was named as a protected area in 1932, and its board was set up in 1957. The EU register dates its protection from 13 June 1986.', [AL_HI, AL_SD]),
        'history': ('Alicante has guarded its wine trade for over 500 years. In 1510 King Ferdinand banned the sale of wine from other regions in Alicante, and in 1596 King Philip II confirmed that right. In 1834 the wine trade was made free across the province. The late 19th century was the peak, with about 93,000 hectares of vines. In 1892 a trade agreement with France ended, and there was far too much wine to sell. The area was protected in 1932, and its board began work in 1957.',
                    [(1510, 'A royal rule protects Alicante wine'), (1892, 'The trade agreement with France ends'), (1932, 'Alicante is named as a protected area'), (1957, 'The regulating board is set up')], [AL_HI]),
        'wine': 'Whites are pale yellow to amber. They smell of white flowers, citrus and fresh fruit, and taste fresh. Aged whites are more golden, with sweet fruit and a touch of wood.\n\nRosés are salmon to pink, fruity and balanced.\n\nYoung reds are deep in colour and intense. With age they add ripe fruit, herbs and mineral notes.\n\nFondillón is the great speciality. It is made only from overripe Monastrell, reaches at least 16% alcohol without any added spirit, and spends at least ten years in oak. It is mahogany in colour and tastes of nuts, wood and roasted notes.',
        'link': 'Summers bring long hours of strong sun while the grapes ripen, which gives the wines a big scent.\n\nDamp air comes in from the Mediterranean, and the soils are dry, hard and full of lime and rock. Together they make wines that are fresher and finer than those of the high plateau or other inland areas nearby.\n\nThe climate and the soils vary a lot, so the area can make many kinds of wine.',
        'styles': {'Blancos': 'White wines', 'Rosados': 'Rosé wines'},
        'rules': {'ageing': [RULE('Fondillón', 'At least 10 years in oak')], 'note': 'White grapes may give up to 9,000 kg per hectare (66.6 hl) and red grapes 7,500 kg (55.5 hl). Oak chips are not allowed, and the wine must be bottled in the area. Fondillón may use only the yeasts that live on the grapes and in the cellar.'},
        'note': 'Read from the single document in the EU register.', 'summary': None,
        'grapes_note': 'Every variety the rule book permits. Moscatel de Alejandría and Monastrell are its main grapes.',
    },
    'es-calatayud': {
        'spec': CA_SD, 'body': None,
        'year': (None, 'Sources disagree: the product specification gives 1989, while the Spanish trade office and the anniversary book give 1990. The EU register dates its protection from 20 June 1992.', [CA_SP, CA_FW, CA_AR, CA_SD]),
        'history': ('A wine press from the 2nd century BC was found at Segeda, an old Celtiberian town in this valley. The Roman poet Martial was born nearby, in Bílbilis, and wrote about the local wine. Cistercian monks settled at the Monasterio de Piedra in 1195 and grew vines. In 1922 there were 11,600 hectares, over three times as many as today. The protected name came around 1990.',
                    [(1195, 'Cistercian monks found the Monasterio de Piedra'), (1922, 'Vineyards cover 11,600 hectares')], [CA_SP, CA_AR]),
        'wine': 'Whites are pale straw yellow, sometimes with a green tint. They are fresh and fruity, with a little acidity.\n\nRosés run from strawberry to raspberry pink. They smell strongly of flowers and red fruit, such as strawberry, raspberry and rose petal.\n\nReds are fruity and fleshy, with soft tannins. Calatayud Superior is the top red: deep in colour, with notes of herbs, stone, toast and spice.\n\nSweet, late-harvest, lightly sparkling, sparkling and liqueur wines are allowed too.',
        'link': 'People have linked good wine with this place since the 2nd century BC.\n\nVines grow high up, in many different soils. The days are hot and the nights cold, which builds up scent in the grapes. They ripen slowly, and this gives colour, structure and long life.\n\nThe strong mountain sun thickens the grape skins. Thicker skins hold more colour and tannin.',
        'styles': {'Vino blanco': 'White wine', 'Vino rosado': 'Rosé wine', 'Vino tinto': 'Red wine'},
        'rules': {'ageing': [RULE('Calatayud Superior', 'At least 6 months in barrel, and sold no sooner than 10 months'), RULE('Quality sparkling wine', 'At least 9 months')],
                  'note': 'Calatayud Superior needs at least 85% Garnacha from vines over 50 years old, 14% alcohol and no more than 3,500 kg per hectare. “Viñas Viejas” means vines over 35 years old, with 4,500 kg at most.'},
        'note': 'Read from the single document in the EU register and the product specification.', 'summary': None,
        'grapes_note': 'Every variety the rule book permits. Its main grapes are Garnacha, Tempranillo, Macabeo (Viura), Garnacha Blanca and Chardonnay.',
    },
    'at-kremstal': {
        'spec': KR_SD, 'body': None,
        'year': (2007, 'Kremstal wines have carried the DAC name since the 2007 vintage. The EU register dates its protection from 15 November 1996.', [KR_DC, KR_FA, KR_GL, KR_SD]),
        'history': ('The oldest records of vineyards here date from 973. Göttweig Abbey, founded in 1072, still looks down on the valley. In 1929 Laurenz Moser III of Rohrendorf came up with a new way to train vines, which carries the family’s name. Kremstal became Austria’s fourth DAC area with the 2007 vintage, and the first bottles went on sale in February 2008.',
                    [(973, 'First record of vineyards'), (1072, 'Göttweig Abbey is founded'), (1929, 'Laurenz Moser III’s way of training vines'), (2007, 'First Kremstal DAC vintage')], [KR_GL, KR_FA, KR_DC]),
        'wine': 'Grüner Veltliner is fresh and fruity, with fine spice. Riesling is scented and elegant, with stone fruit and a mineral side.\n\nWines labelled Reserve are stronger. They may show a light touch of noble rot and oak.\n\nThe label gives 12.0% or 12.5% alcohol, and 13% in exceptional years. Reserve has at least 13%. Acidity is at least 4 g per litre.',
        'link': 'West of the town of Krems, vines grow on old, weathered rock. These wines are mineral in style. To the east lie terraces of loess, a fine, wind-blown soil, and the wines are rounder and fuller. Near the river there is also gravel.\n\nMild, dry air from the Pannonian plain meets rough air from the hills of the Waldviertel. The average temperature is 9.4 °C, and about 540 mm of rain falls in a year.',
        'styles': {}, 'rules': {'ageing': [RULE('Reserve', 'At least 13% alcohol; a light touch of noble rot and oak is allowed')], 'note': 'The grape juice must reach at least 15° KMW, the Austrian measure of sugar. wein.plus describes three levels today: regional, village and single-vineyard wine.'},
        'note': 'Read from the older single document in the EU register. The text of the Austrian decree in force today could not be read, so newer rules may be missing.', 'summary': None,
        'principal': ['veltliner-gruen', 'riesling-weiss'],
        'grapes_note': 'Kremstal DAC may come only from these two grapes, as the document in the EU register says. Other grapes that grow here are sold under wider names.',
    },
    'at-sudsteiermark': {
        'spec': SS_SD, 'body': 'Wein Steiermark',
        'year': (2018, 'The year of the decree that made Südsteiermark a DAC. The EU register dates its protection from 15 November 1996.', [SS_DE, SS_GL, SS_SD]),
        'history': ('Vines have grown here since the 4th century BC. In the 19th century Archduke Johann of Austria set up a trial vineyard near Maribor and helped to spread grapes such as Sauvignon Blanc and Morillon, the local name for Chardonnay. Towards the end of that century Lower Styria, which included land now in Slovenia, had about 35,000 hectares of vines. In 1993 a group of leading growers, the STK, came together. The DAC rules followed in 2018.',
                    [(1993, 'Leading estates form the STK group'), (2018, 'Südsteiermark DAC is created')], [SS_GL, SS_ST, SS_SJ, SS_DE]),
        'wine': 'Most of the wine is white. It runs from fresh young wines that smell of flowers to rich, powerful wines from single vineyards.\n\nThe document asks for at least 9% alcohol and 4 g of acidity per litre.\n\nSince 2018 the DAC name has had stricter rules: the wines are dry, with 4 g of sugar per litre at most, and the grapes must be picked by hand.',
        'link': 'The area lies at the southern edge of the Graz basin, sheltered by the Koralpe and Poßruck hills and open to the south-east.\n\nThe climate is warm and damp, with a Mediterranean touch and a long growing season. Cool nights help the grapes to build up scent.\n\nSoils include slate, sand, marl and limestone made from old sea shells.',
        'styles': {'Weißwein': 'White wine'},
        'rules': {'ageing': [RULE('Südsteiermark DAC regional wine', 'Welschriesling, Pinot Blanc, Chardonnay (Morillon), Pinot Gris, Riesling, Gelber Muskateller, Sauvignon Blanc, Traminer, and blends of them')],
                  'note': 'Village wines come from Kitzeck-Sausal, Eichberg, Leutschach, Gamlitz and Ehrenhausen, each with its own leading grapes. Regional wine goes on sale from 1 March after the harvest (Welschriesling earlier), village and single-vineyard wine from 1 May.'},
        'law': SS_DE,
        'note': 'Read from the older single document in the EU register and from the Austrian decree of 2018. Later changes to the decree may be missing.', 'summary': None,
        'principal': ['sauvignon-blanc', 'welschriesling', 'pinot-blanc', 'muscat-a-petits-grains-blancs', 'chardonnay-blanc'],
        'grapes_note': 'Every variety the rule book permits. The old EU document names only Grüner Veltliner as its main grape, which does not fit this area. The main grapes shown are the five most planted ones named by the regional wine body.',
    },
    'de-mittelrhein': {
        'spec': MR_SD, 'body': None,
        'year': (None, 'No founding year is given: the checked sources do not name one. The EU register dates its protection from 18 September 1973.', [MR_SD]),
        'history': ('The Romans were the first to grow vines here. Around 1900 there were about 2,200 hectares. Working the slopes by hand is hard, and many were given up, so only 439 hectares were left in 2025. The best estates joined the VDP in 1987. In 2002 UNESCO made the Upper Middle Rhine Valley, with its castles and terraces, a World Heritage Site.',
                    [(1987, 'The local VDP group is founded'), (2002, 'UNESCO lists the Upper Middle Rhine Valley')], [MR_DW, MR_EN, MR_VD]),
        'wine': 'White wines have a mineral side and firm acidity. They recall apple, citrus, grapefruit, peach and apricot. With age come honey and petrol notes, which are typical of old Riesling.\n\nRosés are fresh and light. Reds smell of red fruit or blackberry, and run from fresh to full.\n\nQuality wine has at least 7% alcohol. The very sweet wines may have as little as 5.5%.',
        'link': 'The area follows the Rhine for over 110 km, from Bingen to Bonn. Vines grow at 55 to 350 m, on slopes that face south-south-east on average.\n\nMost soils come from old slate and hard sandstone. Around Königswinter there is volcanic rock, and lower down there is loess.\n\nThe average temperature is 9.7 °C, and 14.2 °C in the growing season. About 665 mm of rain falls in a year.',
        'styles': {'Weißwein': 'White wine', 'Rotwein': 'Red wine', 'Weissherbst': 'Rosé from a single red grape', 'Classic': 'Dry-tasting wine from a typical local grape'},
        'rules': {'enrichment': 'General wine law applies. Wines with a Prädikat may not be enriched.',
                  'note': 'Lowest must weights: Qualitätswein 55° Oechsle for Riesling, 68° for Dornfelder and 60° for others; Beerenauslese and Eiswein 110°; Trockenbeerenauslese 150°. In the small part in North Rhine-Westphalia they differ slightly.'},
        'note': OECHSLE, 'summary': None,
        'grapes_note': 'Main grapes as the single document lists them; the full list is every variety the product specification permits. Riesling leads by far, with 271 of 439 hectares in 2025.',
    },
    'de-hessische-bergstrasse': {
        'spec': HB_SD, 'body': None,
        'year': (1971, 'The Hessische Bergstraße has been a wine region of its own since 1971. The EU register dates its protection from 18 September 1973.', [HB_DW, HB_SD]),
        'history': ('The Romans called the old road along these hills “strata montana”, the mountain road. Lorsch Abbey was founded in 764, and by about 850 it had vines in over 900 places, many of them along the Bergstraße. The area became a wine region of its own in 1971. The rare grape Red Riesling is a local pride: the state of Hesse licensed it in 2002.',
                    [(764, 'Lorsch Abbey is founded'), (1971, 'A wine region of its own'), (2002, 'Red Riesling is licensed in Hesse')], [HB_HE, HB_LO, HB_DW]),
        'wine': 'White wines are light green to yellow and recall peach, apricot and citrus.\n\nReds taste of cherry or dark berries. Rosés have the scent of red berries.\n\nThe wines run from dry to very sweet. The sweetest may have as little as 4.5% alcohol.',
        'link': 'Vines grow on the western side of the Odenwald hills, facing the Rhine valley, from Seeheim-Jugenheim to Heppenheim. Groß-Umstadt and Roßdorf, further north-east, belong to the area too. Many plots are steep or terraced and face south to west.\n\nSoils are very mixed: granite and other hard rocks, sandstone, wind-blown sand and loess, and even old volcanic rock.\n\nThe climate is mild, with an average of 10.8 °C, 697 mm of rain and 1,685 hours of sun a year.',
        'styles': {'Weißwein': 'White wine', 'Rotwein': 'Red wine', 'Roséwein': 'Rosé wine'},
        'rules': {'enrichment': 'General wine law applies. Wines with a Prädikat may not be enriched.',
                  'note': 'Lowest must weights: Qualitätswein 57 to 66° Oechsle, by grape; Kabinett 75 to 80°; Spätlese 85 to 90°; Auslese 95 to 105°; Beerenauslese and Eiswein 125°; Trockenbeerenauslese 150°.'},
        'note': OECHSLE, 'summary': None,
        'grapes_note': 'Main grapes as the single document lists them; the full list is every variety the product specification permits. Riesling leads with 149 of 440 hectares in 2025, and Pinot Gris follows with 56.',
    },
    'fr-aloxe-corton': {
        'spec': AC_SD, 'body': None,
        'year': (1938, 'The protected name was created by a decree of 11 March 1938.', [AC_CC]),
        'history': ('Vines here are first recorded in the 9th century. In 775, it is said, Charlemagne gave vines at Aloxe to the church of Saulieu. In the 12th century the monks of Cîteaux had an estate here. In 1862 the village of Aloxe added the name of its most famous vineyard, Corton. The growers formed a union in 1902, the protected name came in 1938, and the first list of Premier Cru sites in 1943.',
                    [(1862, 'Aloxe adds the name Corton'), (1902, 'The growers form a union'), (1938, 'The AOC is created'), (1943, 'First list of Premier Cru sites')], [AC_CC]),
        'wine': 'Reds are elegant, with some body and balanced tannins. They taste of red or black fruit.\n\nThe rare whites are mineral, with fresh fruit.\n\nBoth can keep remarkably well.',
        'link': 'Aloxe-Corton lies at the northern end of the Côte de Beaune, on the hill of Corton. The land is shared by three villages.\n\nLower down, the soil is thin, stony clay over hard limestone. Higher up there is marl, which is softer and full of lime. Woods cover the top of the hill, at about 385 m.\n\nThe average temperature is 10.5 °C, and about 750 mm of rain falls in a year.',
        'styles': {'Vin rouge': 'Red wine', 'Vin blanc': 'White wine'},
        'rules': {'ageing': [RULE('All wines', 'Aged at least until 15 June after the harvest, and sold from 30 June')], 'note': 'Natural alcohol of at least 10.5% for reds and 11% for whites. Whites may contain up to 10% Pinot Blanc.'},
        'note': 'Read from the single document and the French rule book in the EU register.', 'summary': None,
    },
}

NAMES = {'at-sudsteiermark': ['south styria', 'southern styria', 'gamlitz', 'leutschach'], 'at-kremstal': ['krems'], 'de-mittelrhein': ['middle rhine', 'bacharach', 'boppard', 'bopparder hamm'],
         'de-hessische-bergstrasse': ['hessian bergstrasse', 'heppenheim', 'bensheim'], 'fr-aloxe-corton': ['aloxe'],
         'pt-lisboa': ['lisbon', 'lisbon wine', 'estremadura', 'vinho regional lisboa'], 'es-alicante': ['fondillon', 'alacant', 'vinalopo'],
         'es-calatayud': ['calatayud superior']}


def edit(rid, fn, folder='regions'):
    p = ROOT / f'data/{folder}/{rid}.json'
    d = json.loads(p.read_text())
    fn(d)
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1) if folder == 'regions' else json.dumps(d, ensure_ascii=False, separators=(',', ':')))


def prepare():
    """Small faults in the older records, put right before the shared code runs."""
    def lisboa(d):  # the document calls all of its 90 or so grapes the main ones
        for k in ('principal', 'principal_unresolved'):
            d['grapes'].pop(k, None)
        d['gaps']['items'] = [i for i in d['gaps']['items'] if i.get('names') != ['Molar']]
        for i in d['gaps']['items']:
            if i['what'] == 'Grape names not linked to a variety':
                i['why'] = 'Named in the official list, but each fits no single variety in the atlas grape list.'
    edit('pt-lisboa', lisboa)

    def alicante(d):
        bad = 'Moscatel Aromática (Maybe Synonym Of Moscatel De Alejandria?)'
        for u in d['grapes']['unresolved']:
            u['name'] = u['name'].replace(bad, 'Moscatel Aromática')
        for i in d['gaps']['items']:
            if i.get('names'):
                i['names'] = [n.replace(bad, 'Moscatel Aromática') for n in i['names']]
    edit('es-alicante', alicante)

    def german(d):  # main grapes the older import could not match because the document numbers them
        g = d['grapes']
        for n in g.pop('principal_unresolved', None) or []:
            assert NUMBERED[n] in g['permitted'], n
            if NUMBERED[n] not in g['principal']:
                g['principal'].append(NUMBERED[n])
        d['gaps']['items'] = [i for i in d['gaps']['items'] if not str(i.get('why', '')).startswith('Named as a main grape')]
    edit('de-mittelrhein', german)
    edit('de-hessische-bergstrasse', german)


def names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, ns in NAMES.items():
        e = by['region', rid]
        e['n'] += [k for k in (b11.norm(n) for n in ns) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')))


if __name__ == '__main__':
    prepare()
    b15.run(R)
    edit('at-sudsteiermark', lambda d: d['grapes'].update(principal_source=SS_WB))
    names()
    print(len(R), 'regions')
