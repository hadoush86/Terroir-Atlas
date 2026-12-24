"""Batch 13 (England and Canada, 22 Dec 2026): facts read from the rule books, the wine bodies and the wineries.

NEW holds areas that had no page yet. Each one is a single approximate point (GeoNames), without an outline, like the areas in me_regions.py.
A is every area of the batch: history, land, rules and search names. Safe to run again: every value is set, not appended.
Run after batch12_east and before build_curated.
"""
if __name__ == '__main__':  # before the imports: these need packages the check may not have
    from published import base_step
    base_step(__file__)
import json
from batch9_usa import ROOT, S, RULE, load
import batch8_portugal_greece as b8
from batch11_spain_italy import style, wine, norm, STILL, SPARK

GOV = 'DEFRA, UK geographical indications register (GOV.UK)'
SX_PC = S('https://assets.publishing.service.gov.uk/media/64198e2ce90e0769f47f4755/Product_specification_for_Sussex_final_.docx', 'Product specification for Sussex', 'Sussex Wine Producers, via ' + GOV)
SX_R = S('https://www.gov.uk/protected-food-drink-names/sussex', 'UK register: Sussex', GOV)
EN_PC = S('https://assets.publishing.service.gov.uk/media/5fd361f48fa8f54d6545da82/pfn-english-wine-pdo.pdf', 'English wine: protected designation of origin (2011)', GOV)
KD_V = S('https://kentdowns.org.uk/blog/2025/06/vineyards-of-the-kent-downs/', 'Vineyards of the Kent Downs', 'Kent Downs National Landscape')
KD_A = S('https://kentdowns.org.uk/wp-content/uploads/2021/07/Appendix-XI-Viticulture-Test-and-Trial-Opportunities-for-Public-Goods-in-Protected-Landscapes-June-2020.pdf', 'Viticulture test and trial, June 2020 (Vinescapes)', 'Kent Downs National Landscape')
BID = S('https://biddendenvineyards.com/pages/our-story', 'Our story', 'Biddenden Vineyards (Kent)', 'secondary')
D_KENT = S('https://www.decanter.com/wine-travel/kent-wine-tour-top-wineries-to-visit-412661/', 'Kent wine tour: top wineries to visit', 'Decanter', 'secondary')
D_HANTS = S('https://www.decanter.com/premium/regional-profile-six-of-hampshires-finest-sparkling-wines-to-try-558458', 'Regional profile: Hampshire', 'Decanter', 'secondary')
VH = S('https://www.visit-hampshire.co.uk/food-and-drink/vineyards', 'Vineyards in Hampshire', 'Visit Hampshire (tourist board)')

VQA = 'Ontario Wine Appellation Authority (VQA Ontario)'
V_STD = S('https://vqaontario.ca/vqa-wine-program/wine-standards/', 'Wine standards', VQA)
V_LAB = S('https://vqaontario.ca/vqa-wine-program/wine-categories-and-labelling/', 'Wine categories and labelling', VQA)
V_NIA = S('https://vqaontario.ca/ontario-appellations/niagara-peninsula/', 'Niagara Peninsula', VQA)
V_PEC = S('https://vqaontario.ca/ontario-appellations/prince-edward-county/', 'Prince Edward County', VQA)
LCBO = S('https://www.lcbo.com/content/lcbo/en/food-and-drink/ontario-wine-country.html', 'Ontario wine country', 'LCBO, Food & Drink', 'secondary')
GRV = S('https://grapevinemagazine.ca/?p=387', 'PEC’s oldest winery celebrates a birthday', 'Grapevine Magazine (Prince Edward County)', 'secondary')
D_ON = S('https://www.destinationontario.com/en-ca/articles/the-wine-lovers-guide-prince-edward-county', 'The wine lover’s guide to Prince Edward County', 'Destination Ontario (tourist board)')
NS_R = S('https://winesofnovascotia.ca/nova-scotia-wine-regions/', 'Nova Scotia wine regions', 'Wine Growers Nova Scotia')
NS_S = S('https://winesofnovascotia.ca/nova-scotia-wine-story/', 'Nova Scotia wine story', 'Wine Growers Nova Scotia')
NS_T = S('https://winesofnovascotia.ca/discover-nova-scotia-wine/tidal-bay/', 'Tidal Bay', 'Wine Growers Nova Scotia')
NS_W = S('https://winesofnovascotia.ca/wineries/', 'Explore Nova Scotia wineries', 'Wine Growers Nova Scotia')
D_NS = S('https://www.decanter.com/premium/regional-profile-nova-scotia-wines-426262/', 'Regional profile: Nova Scotia', 'Decanter', 'secondary')

V_LE = S('https://vqaontario.ca/ontario-appellations/lake-erie-north-shore/', 'Lake Erie North Shore', VQA)
V_SI = S('https://vqaontario.ca/ontario-appellations/lake-erie-north-shore/south-islands/', 'South Islands', VQA)
GVM = S('https://thegrapevinemagazine.net/lake-erie-northshore/', 'Lake Erie Northshore', 'The Grapevine Magazine', 'secondary')
WGBC = 'Wine Growers British Columbia'
BC_F = S('https://winebc.com/discover-bc-wine-country/fraser-valley/', 'Fraser Valley', WGBC)
BC_V = S('https://winebc.com/discover-bc-wine-country/vancouver-island/', 'Vancouver Island', WGBC)
BC_R = S('https://free.bcpublications.ca/civix/document/id/complete/statreg/168_2018', 'Wines of Marked Quality Regulation, B.C. Reg. 168/2018 (current to 15 December 2026)', 'Government of British Columbia')
BC_CH = S('https://www2.gov.bc.ca/gov/content/export-catalogue/bc-agrifood-seafood-export-catalogue/alcoholic-beverage-companies/chaberton-estate-winery', 'Chaberton Estate Winery', 'Government of British Columbia, export catalogue')
MWP_CH = S('https://mywinepal.com/2026/08/06/a-visit-to-chaberton-estate-winery-tasting-their-wines/', 'A visit to Chaberton Estate Winery', 'MyWinePal', 'secondary')
SCH = S('https://johnschreiner.blogspot.com/2025/05/cowichan-valley-wine-tasting.html', 'Cowichan Valley wine tasting', 'John Schreiner on wine', 'secondary')
ANO = S('https://wineanorak.com/?p=8591', 'Canada’s exciting western edge: the Wine Islands', 'wineanorak.com', 'secondary')

BC = {'ageing': [RULE('Grapes', 'All from British Columbia, and at least 85% from the area named on the label'), RULE('One grape on the label', 'At least 85% of that grape'), RULE('Vintage year', 'At least 85% from the year on the label'), RULE('Check', 'Trained tasters try each wine blind')],
      'note': 'These are the BC VQA rules of the province. They are the same for every area. The share of local grapes was changed to 85% in 2025.'}
BC_GRAPES = 'The rules of British Columbia set no grape list for this area alone.'

ONTARIO = {'ageing': [RULE('Grapes', 'All from Ontario, and at least 85% from the area named on the label'), RULE('Vintage year', 'At least 85% from the year on the label'), RULE('Check', 'Every wine is tested in a laboratory and by a tasting panel')],
           'note': 'These are the VQA rules of Ontario, which have the force of law. They are the same for every area of the province, and every permitted grape may be grown in every area.'}
ON_GRAPES = 'Ontario’s rules allow every permitted grape in every area, so there is no list for this area alone.'

ENGLISH_NOTE = 'The county has no protected wine name of its own. The rules shown are those of the national name “English”, which its wines may carry.'
ENGLISH = {'max_yield_hl_ha': 80, 'ageing': [RULE('Quality sparkling wine', 'Made sparkling in the bottle, with at least 9 months on the lees'), RULE('Still wine', 'The rule book sets no minimum ageing')], 'note': ENGLISH_NOTE + ' Vines must grow below 220 metres.'}


def county(name, gid, xy, half, wines, src):
    return {'name': name, 'country': 'GB', 'geonames': (gid, name), 'xy': xy, 'half': half, 'level': 'Wine-growing area', 'status': 'unregulated',
            'scheme': 'County without a protected wine name of its own', 'status_note': f'{name} is not a protected wine name. {wines}', 'sources': src}


NEW = {
    'gb-kent': county('Kent', 3333158, (0.66667, 51.16667), 0.3, 'Its wines may use the national names “English” (PDO) or “English Regional” (PGI).', [KD_V, EN_PC]),
    'ca-prince-edward-county': {'name': 'Prince Edward County', 'country': 'CA', 'geonames': (6113354, 'Prince Edward County'), 'xy': (-77.24946, 44.00012), 'half': 0.25, 'level': 'Wine-growing area', 'status': 'national_only',
        'scheme': 'VQA appellation of origin, Ontario', 'status_note': 'A regulated appellation of Ontario since 2007. It has no separate registration in the UK or EU registers.', 'body': VQA, 'sources': [V_PEC], 'grapes_why': ON_GRAPES},
    'ca-annapolis-valley': {'name': 'Annapolis Valley', 'country': 'CA', 'geonames': (5885423, 'Annapolis Valley'), 'xy': (-64.91549, 45.00015), 'half': 0.3, 'level': 'Wine-growing area', 'status': 'unregulated',
        'scheme': 'Wine region named by the Nova Scotia wine growers', 'status_note': 'The Annapolis Valley is not a protected wine name. The name “Tidal Bay”, for one style of white wine, covers the whole province of Nova Scotia.', 'body': 'Wine Growers Nova Scotia', 'sources': [NS_R],
        'grapes_why': 'No official grape list exists for this area alone.'},
    'gb-hampshire': county('Hampshire', 2647554, (-1.25, 51.0), 0.3, 'Its wines may use the national names “English” (PDO) or “English Regional” (PGI).', [VH, EN_PC]),
}

A = {
    'gb-sussex': {
        'history': ('Sussex was a Saxon kingdom, set up around 477. It is now two counties, East and West Sussex. Wine skills grew fast in recent years, helped by Plumpton College near Brighton, which teaches wine making up to master’s level. In 2021 the growers asked the government to protect the name. The United Kingdom registered it in July 2022, and the EU in January 2025.',
                    [(2021, 'Sussex Wine Producers apply for a protected name'), (2022, 'The United Kingdom registers “Sussex” (5 July)'), (2025, 'The EU adds “Sussex” to its register (31 January)')], [SX_PC, SX_R]),
        'year': (2022, 'The United Kingdom registered the name on 5 July 2022. The application dates from 15 April 2021.', [SX_R]),
        'body': 'Sussex Wine Producers (SWP)',
        'land': ('Most vineyards lie on the chalk of the South Downs, or on the greensand, a sandy rock rich in minerals, to the north of them. The chalk is part of the same band that runs under northern France.\n\nChalk soaks up water like a sponge and gives it back slowly, so the vines can drink even in a dry summer.\n\nSussex is one of the driest and warmest parts of England, with 600 to 850 mm of rain a year. Warm days, cool evenings and a long season keep the wines fresh.', [SX_PC]),
        'wine': ('Sussex makes sparkling and still wine.\n\nSparkling wines made mainly from Chardonnay are crisp, with lemon and green apple. Those led by the Pinots taste of red berries and baked apple. Time in the bottle adds brioche, toast and honey.\n\nStill whites are light, with lemon, elderflower, apple, pear and gooseberry. Rosé is delicate. Reds are light, with soft tannin.', [SX_PC]),
        'styles': {'eu_categories': ['Wine', 'Quality Sparkling Wine'], 'rules': {
            'max_yield_hl_ha': 80, 'max_yield_kg_ha': 12000,
            'ageing': [RULE('Sparkling wine', 'At least 15 months in the bottle before sale, 12 of them on the lees'), RULE('Still wine', 'The rule book sets no minimum ageing')],
            'note': 'The limit of 80 hl per hectare is for sparkling wine. In special cases up to 14,000 kg of grapes per hectare may be allowed. Grapes for sparkling wine must be picked by hand. A wine named after one grape must hold at least 90% of it if it is sparkling. Every wine is tasted by a panel before it may use the name.'}, 'sources': [SX_PC]},
        'list': [style('Sussex sparkling', 'Sparkling wine made by the traditional method: white, rosé or red', None, SPARK, 'Only Chardonnay, Pinot Noir, Meunier, Arbane, Pinot Gris, Pinot Blanc, Petit Meslier and Pinot Noir Précoce',
                       [('chardonnay-blanc', 'Chardonnay'), ('pinot-noir', 'Pinot Noir'), ('pinot-meunier', 'Pinot Meunier'), ('arbane', 'Arbane'), ('pinot-gris', 'Pinot Gris'), ('pinot-blanc', 'Pinot Blanc'), ('meslier-petit', 'Petit Meslier'), ('pinot-precoce-noir', 'Pinot Noir Précoce')]),
                 style('Sussex still', 'Still wine: white, rosé or red', None, STILL, 'Any of the 26 grapes allowed for still wine')],
        'list_note': 'Read from the rule book in the UK register.',
        'grapes': {'acolon': 'Acolon', 'alvarinho': 'Albariño', 'auxerrois': 'Auxerrois', 'bacchus-weiss': 'Bacchus', 'dornfelder': 'Dornfelder', 'gamay-noir': 'Gamay', 'huxelrebe': 'Huxelrebe', 'mueller-thurgau-weiss': 'Müller-Thurgau', 'orion': 'Orion', 'ortega': 'Ortega',
                   'regent': 'Regent', 'regner': 'Regner', 'reichensteiner': 'Reichensteiner', 'riesling-weiss': 'Riesling', 'rondo': 'Rondo', 'veltliner-rot': 'Roter Veltliner', 'sauvignon-blanc': 'Sauvignon Blanc', 'schoenburger': 'Schönburger', 'siegerrebe': 'Siegerrebe', 'solaris': 'Solaris'},
        'grapes_note': 'The rule book has two lists: eight grapes for sparkling wine and 26 for still wine. Both are shown together here.',
        'search': ['Sussex', 'East Sussex', 'West Sussex'],
    },
    'gb-kent': {
        'history': ('Kent is called the Garden of England, for its fruit. Its modern wine story began in 1969, when the Barnes family of Biddenden planted a third of an acre of vines in an apple orchard. Their first wine was bottled in 1972. Newer names followed, among them Simpsons in 2014. Domaine Evremond, near Canterbury, was set up by the Champagne house Taittinger with British partners. Eight producers now work together as the Wine Garden of England.',
                    [(1969, 'Biddenden plants its first vines'), (1972, 'The first Biddenden wine is bottled'), (2014, 'Simpsons plants its first vines')], [BID, KD_V, D_KENT]),
        'land': ('Kent is the south-east corner of England, with sea on much of its edge. It gets more sun and warmth than much of the country.\n\nThe chalk hills of the Kent Downs run across the county. The same chalk passes under the sea to northern France. It drains well and lets roots grow deep.\n\nIn 2020, 36 vineyards with 685 hectares stood in or beside the Kent Downs.', [KD_V, KD_A, D_KENT]),
        'styles': {'rules': ENGLISH, 'sources': [EN_PC]},
        'producers': (['Balfour', 'Biddenden', 'Chapel Down', 'Domaine Evremond', 'Gusbourne', 'Simpsons', 'Squerryes', 'Westwell'], D_KENT, 'The eight members of the Wine Garden of England group, in alphabetical order. This is not a ranking.'),
        'search': ['Kent', 'Wine Garden of England', 'Kent Downs'],
    },
    'gb-hampshire': {
        'history': ('In 1952, Major-General Sir Guy Salisbury-Jones planted vines on the chalk slopes around his house in the village of Hambledon. It was England’s first commercial vineyard of modern times. Newer estates followed, such as Hattingley Valley in 2008. Today the county is known for sparkling wine.',
                    [(1952, 'Hambledon, England’s first modern commercial vineyard, is planted'), (2008, 'Hattingley Valley is founded')], [D_HANTS]),
        'land': ('Hampshire lies in the middle of southern England. Most vineyards are in the chalky east, in the South Downs National Park, and others in the Test Valley and the New Forest.\n\nMost vines grow at 50 to 150 metres. The soils are chalk, greensand, clay and sandy loam. The best-known chalk is of the same type as in the Côte des Blancs in Champagne.\n\nThe climate is mild and shaped by the sea. Spring frost is the main danger, and grapes ripen a little less easily than further east.', [D_HANTS, VH]),
        'styles': {'rules': ENGLISH, 'sources': [EN_PC]},
        'producers': (['Black Chalk', 'Exton Park', 'Hambledon', 'Hattingley Valley', 'Louis Pommery England', 'Raimes'], D_HANTS, 'A selection, not a ranking; each one is named in the source shown under it.'),
        'search': ['Hampshire', 'Hambledon', 'Test Valley'],
    },
    'ca-niagara-peninsula': {
        'history': ('For a long time, few people believed that European vines could live through a Canadian winter. From 1944 to 1961, Adhémar de Chaunac tested them here for Brights Wines, and showed that they could. In 1975 Inniskillin received the first new winery licence in Ontario since 1929. In 1991 it won a top prize at the Vinexpo fair in Bordeaux, and the world noticed.',
                    [(1944, 'Adhémar de Chaunac begins research at Brights Wines'), (1975, 'Inniskillin receives a winery licence'), (1991, 'Inniskillin wins the Grand Prix d’Honneur at Vinexpo')], [LCBO]),
        'body': VQA,
        'land': ('The Niagara Peninsula lies between Lake Ontario, the Niagara River and the Welland River. It has the largest vineyard area in Canada, about 5,500 hectares (13,600 acres).\n\nA long cliff, the Niagara Escarpment, crosses it and rises to 177 metres. Wind from the deep lake moves round between the water and the cliff. In autumn it keeps the vines warm. In spring it holds back the buds until the frost has passed.\n\nGlaciers left many soils here: clay, silt and sand. The area has two regional names, Niagara Escarpment and Niagara-on-the-Lake, and ten smaller ones.', [V_NIA]),
        'styles': {'rules': ONTARIO, 'sources': [V_STD, V_LAB]}, 'grapes_why': ON_GRAPES,
        'search': ['Niagara Peninsula', 'VQA Niagara Peninsula'],
    },
    'ca-prince-edward-county': {
        'history': ('In the early 1990s, Ed Neuser and Rita Kaimins planted half an acre of vines at Waupoos, to see if they could live through the winter. They did. Growers learned to cover their vines with earth every autumn and to uncover them every spring. In June 2001 Waupoos sold the first wine made from grapes of the County. The official name followed in 2007.',
                    [(1993, 'Vines are growing at Waupoos'), (2001, 'Waupoos sells its first bottle (15 June)'), (2007, 'Prince Edward County becomes an official VQA name')], [GRV, LCBO, V_PEC]),
        'year': (2007, 'Officially defined in 2007 as a VQA appellation of origin.', [V_PEC]),
        'land': ('People here just call it the County. It lies in Lake Ontario, cut off from the mainland by the Bay of Quinte, and it is the most northern wine area of Ontario.\n\nThe vines grow in thin, stony clay over limestone. Water runs away through the broken rock in spring, and the rock then works like a wet sponge in summer. The roots go deep and give few but concentrated grapes.\n\nWind from the lake keeps summer days at about 22 °C on average.', [V_PEC]),
        'styles': {'rules': ONTARIO, 'sources': [V_STD, V_LAB]},
        'producers': (['Closson Chase', 'Hinterland', 'Huff Estates', 'Karlo Estates', 'Lighthall', 'Rosehall Run', 'Sandbanks', 'Waupoos'], D_ON, 'A selection, not a ranking; each one is named in the source shown under it.'),
        'search': ['Prince Edward County', 'The County', 'PEC', 'VQA Prince Edward County'],
    },
    'ca-annapolis-valley': {
        'history': ('French settlers planted vines in Nova Scotia in the early 1600s. The modern story began much later. Roger Dial set up Grand Pré, the first commercial winery of the province, in 1979. He gave a new local grape the name L’Acadie Blanc, after the Acadians who once settled here. In 2012 the wineries launched Tidal Bay, a fresh white wine that shows the style of the province.',
                    [(1979, 'Grand Pré, the first commercial winery of Nova Scotia, is founded'), (2012, 'The first Tidal Bay wines are launched')], [NS_S, D_NS, NS_T]),
        'land': ('The valley lies between two ridges, the North Mountain and the South Mountain, which keep out the cold sea wind. The Bay of Fundy, with the highest tides in the world, makes the air milder. Grapes can ripen until the end of October.\n\nStill, winters are hard and late spring frost is a serious danger. In 2018 it destroyed 40% of the crop of Nova Scotia. That is why strong hybrid vines matter here.\n\nMost wineries of the province are in this valley and in the small Gaspereau Valley beside it.', [D_NS, NS_R, NS_S]),
        'styles': {'rules': {'ageing': [RULE('Tidal Bay: grapes', 'All from Nova Scotia; the blend is led by L’Acadie Blanc, Seyval Blanc, Vidal Blanc or Geisenheim 318'), RULE('Tidal Bay: strength', '9% to 11% alcohol, and at most 20 g of sugar per litre'), RULE('Tidal Bay: check', 'A blind tasting every year')],
                             'note': 'There are no rules for the name Annapolis Valley itself. These rules are for Tidal Bay, a white wine that any winery in Nova Scotia may make.'}, 'sources': [NS_T, D_NS]},
        'producers': (['Blomidon Estate', 'Domaine de Grand Pré', 'Lightfoot & Wolfville', 'Mercator', 'Planters Ridge'], NS_W, 'Wineries that the growers’ association lists under Annapolis Valley, in alphabetical order. This is not a ranking.'),
        'search': ['Annapolis Valley', 'Nova Scotia', 'Tidal Bay'],
    },
    'ca-fraser-valley': {
        'history': ('Claude and Inge Violet sold their winery in France and began again near Vancouver. They found that south Langley had the right climate for early grapes. Vines of Bacchus were planted there in 1984, and the winery, now called Chaberton, opened in 1991. It is one of the oldest and largest in the valley. The Violets sold it in 2005.',
                    [(1984, 'Bacchus vines are planted at Chaberton'), (1991, 'The Chaberton winery is set up in Langley')], [BC_CH, MWP_CH]),
        'body': 'BC Wine Authority',
        'land': ('The Fraser Valley lies beside Vancouver, between the Coast Mountains and the Cascade Mountains. The Fraser River runs through it.\n\nThe Pacific Ocean is close, so the climate is mild and wetter than in the inland valleys of British Columbia. Days and nights differ little in temperature.\n\nThe soils are silty and rich, and they hold water. Early grapes such as Bacchus and Siegerrebe do well.', [BC_F]),
        'styles': {'rules': BC, 'sources': [BC_R]}, 'grapes_why': BC_GRAPES,
        'producers': (['Backyard Vineyards', 'Cannon Estate Winery', 'Chaberton Estate Winery', 'Glass House Estate Winery', 'Lulu Island Winery', 'Singletree Winery', 'Whispering Horse Winery'], BC_F, 'A selection, not a ranking; each one is named in the source shown under it.'),
        'search': ['Fraser Valley', 'Langley'],
    },
    'ca-lake-erie-north-shore': {
        'history': ('This is where the wine trade of Canada began. In 1866, a group of men from Kentucky planted vines on Pelee Island and built Vin Villa, the first commercial winery of the country. Later, most growers changed to tobacco and tomatoes. Wine came back in 1980, when the Colio winery was set up on the shore and Pelee Island was planted again. The islands got a name of their own, South Islands, in 2015.',
                    [(1866, 'Vin Villa, Canada’s first commercial winery, opens on Pelee Island'), (1980, 'Colio is founded, and Pelee Island is planted again'), (2015, 'South Islands becomes a named part of the area')], [V_SI, LCBO, GVM]),
        'body': VQA,
        'land': ('The area follows the shore of Lake Erie, in the far south-west of Ontario. Water lies on almost every side.\n\nLake Erie is shallow and warms up quickly. The area gets more warmth than any other wine area of Ontario. Picking often starts at the end of August.\n\nThe land is gentle, at 172 to 196 metres. The soils near the shore are sandy loam and gravel over limestone, and water drains away well.\n\nPelee Island and eight smaller islands belong to the area too.', [V_LE, V_SI]),
        'styles': {'rules': ONTARIO, 'sources': [V_STD, V_LAB]}, 'grapes_why': ON_GRAPES,
        'producers': (['Colio Estate Wines', 'Hounds of Erie Winery', 'Pelee Island Winery'], GVM, 'A selection, not a ranking; each one is named in the source shown under it.'),
        'search': ['Lake Erie North Shore', 'VQA Lake Erie North Shore', 'South Islands'],
    },
    'ca-vancouver-island': {
        'history': ('Settlers from Europe tried to grow grapes on the island in the 1800s. The modern story began with the Duncan Project, a trial paid for by the province. In 1983, 31 kinds of vine were planted on the farm of Dennis Zanatta, south of Duncan. Pinot Gris, Auxerrois and Ortega did well. In 1992 the Zanatta family opened the first new commercial winery on the island in 65 years.',
                    [(1983, 'The Duncan Project plants 31 kinds of vine'), (1992, 'Vigneti Zanatta opens'), (2020, 'Cowichan Valley becomes a named part of the island')], [BC_V, SCH, BC_F, BC_R]),
        'body': 'BC Wine Authority',
        'land': ('Most vineyards are in the south-east of the island. High mountains in the middle keep off the rain from the west.\n\nWinters are wet, and summers are warm and dry. The wine growers call it the only maritime Mediterranean climate in Canada.\n\nGlaciers, volcanoes and the sea left many kinds of soil, and most drain well. The best-known part is the Cowichan Valley, near Duncan. Its name means “the warm land”.', [BC_V, ANO]),
        'styles': {'rules': BC, 'sources': [BC_R]}, 'grapes_why': BC_GRAPES,
        'producers': (['40 Knots Winery', 'Beaufort Vineyard & Estate Winery', 'Blue Grouse Estate Winery', 'Church & State Wines', 'Unsworth Vineyards'], BC_V, 'A selection, not a ranking; each one is named in the source shown under it.'),
        'search': ['Vancouver Island', 'Cowichan Valley', 'Wine Islands'],
    },
}
# areas that had a page but no place on the map: a village inside the area
PLACE = {'ca-lake-erie-north-shore': (5971462, 'Harrow', (-82.91654, 42.03339), 0.1)}
RENAME = [('l-acadie-blanc', "L'Acadie blanc", 'L’Acadie Blanc'), ('marechal-foch', 'Marechal Foch', 'Maréchal Foch'), ('bacchus-weiss', 'Bacchus Weiss', 'Bacchus')]
KNOWN_AS = {'marquette': ['Marquette'], 'solaris': ['Solaris'], 'marechal-foch': ['Foch', 'Maréchal Foch', 'Marechal Foch'], 'baco-noir': ['Baco'], 'l-acadie-blanc': ['L’Acadie', "L'Acadie Blanc", 'Acadie Blanc'], 'bacchus-weiss': ['Bacchus Weiss', 'English Bacchus']}


# an area whose map rank a new area borrows, and the country name shown in search
LIKE = {'GB': ('gb-sussex', 'United Kingdom'), 'CA': ('ca-niagara-peninsula', 'Canada')}


def save(p, d, indent=None):
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1) if indent else json.dumps(d, ensure_ascii=False, separators=(',', ':')))


def put(rows, row):
    """Replace the row with this id, or add it at the end."""
    at = next((i for i, x in enumerate(rows) if x['id'] == row['id'] and x.get('k') == row.get('k')), None)
    if at is None:
        rows.append(row)
    else:
        rows[at] = {**rows[at], **row}


def new_area(rid, x):
    (lon, lat), h = x['xy'], x['half']
    gsrc = {**S(f"https://www.geonames.org/{x['geonames'][0]}", x['geonames'][1], 'GeoNames (CC BY 4.0)', 'secondary')}
    box = [round(lon - h, 5), round(lat - h, 5), round(lon + h, 5), round(lat + h, 5)]
    save(f'data/regions/{rid}.json', {
        'id': rid, 'name': {'local': x['name']}, 'country': x['country'], 'parent': None, 'children': [],
        'classification': {'scheme': x['scheme'], 'level': x['level'], 'eu_type': None, 'status': x['status'], 'status_note': x['status_note'], 'governing_body': x.get('body')},
        'identity_sources': x['sources'], 'completeness': {'phase': 'index', 'expert_reviewed': False, 'missing': ['boundary', 'soil units from an official soil map']},
        'location': {'boundary_file': None, 'boundary_source_tier': 'approx', 'approx': True, 'resolution': 'approx', 'centroid': [lon, lat], 'bbox': box, 'sources': [gsrc],
                     'boundary_note': f"Point at the place the area is named after (GeoNames: {x['geonames'][1]}); position approximate, no outline in the data."},
        'gaps': {'items': [{'what': 'Grape varieties', 'why': x.get('grapes_why', 'No official grape list exists for this area alone; the national rules apply.')}], 'checks': [], 'checked': '2026-12-22'}}, 1)
    ix = load('data/regions/index.json')
    put(ix, {'id': rid, 'name': x['name'], 'alt': None, 'translit': None, 'country': x['country'], 'type': x['level'], 'status': x['status'], 'register_id': None})
    (ROOT / 'data/regions/index.json').write_text(json.dumps(ix, ensure_ascii=False, indent=0))
    regs = load('data/web/regions.json')
    like = next(r for r in regs if r['id'] == LIKE[x['country']][0])
    put(regs, {'id': rid, 'local': x['name'], 'en': None, 'tr': None, 'alt': None, 'c': x['country'], 'lvl': x['level'], 'eu': None, 'st': x['status'], 'parent': None, 'kids': [],
               'xy': [lon, lat], 'bbox': box, 'bsrc': 'approx', 'tile': None, 'rk': like['rk']})
    save('data/web/regions.json', sorted(regs, key=lambda r: r['id'] + '.json'))
    lab = load('data/web/borders/labels.json')
    z = next(f for f in lab['features'] if f['properties']['id'] == like['id'])['properties']['z']
    lab['features'] = [f for f in lab['features'] if f['properties']['id'] != rid] + [{'type': 'Feature', 'properties': {'id': rid, 'n': x['name'], 'c': x['country'], 'l': x['level'], 'd': 0, 'rk': like['rk'], 'z': z, 'o': 0},
                                                                                         'geometry': {'type': 'Point', 'coordinates': [lon, lat]}}]
    save('data/web/borders/labels.json', lab)
    fc = load('data/web/facets.json')
    fc[rid] = {'lvl': x['level'], 'w': fc[like['id']]['w']}
    save('data/web/facets.json', fc)
    s = load('data/web/search.json')
    put(s, {'k': 'region', 'id': rid, 't': x['name'], 's': f"{x['level']} · {LIKE[x['country']][1]}", 'n': [norm(x['name'])]})
    save('data/web/search.json', s)


def place(rid, gid, name, xy, h):
    (lon, lat), box = xy, [round(xy[0] - h, 5), round(xy[1] - h, 5), round(xy[0] + h, 5), round(xy[1] + h, 5)]
    d = load(f'data/regions/{rid}.json')
    d['location'] = {'boundary_file': None, 'boundary_source_tier': 'approx', 'approx': True, 'resolution': 'approx', 'centroid': [lon, lat], 'bbox': box,
                     'sources': [S(f'https://www.geonames.org/{gid}', name, 'GeoNames (CC BY 4.0)', 'secondary')],
                     'boundary_note': f'Point at {name}, a place inside the area (GeoNames); position approximate, no outline in the data.'}
    save(f'data/regions/{rid}.json', d, 1)
    regs = load('data/web/regions.json')
    r = next(r for r in regs if r['id'] == rid)
    r.update(xy=[lon, lat], bbox=box, bsrc='approx')
    save('data/web/regions.json', regs)
    lab = load('data/web/borders/labels.json')
    lab['features'] = [f for f in lab['features'] if f['properties']['id'] != rid] + [{'type': 'Feature', 'properties': {'id': rid, 'n': r['tr'] or r['local'], 'c': r['c'], 'l': r['lvl'], 'd': 0, 'rk': r['rk'], 'z': 9.0, 'o': 0},
                                                                                         'geometry': {'type': 'Point', 'coordinates': [lon, lat]}}]
    save('data/web/borders/labels.json', lab)


def area(rid, x):
    p = f'data/regions/{rid}.json'
    d = load(p)
    text, dates, src = x['history']
    d['history'] = {'text': text, 'key_dates': [{'year': a, 'event': b} for a, b in dates], 'sources': src}
    for k, key in (('wine', 'wine'), ('land', 'link')):
        if k in x:
            text, src = x[k]
            d['official_texts'] = {**(d.get('official_texts') or {}), key: {'text': text, 'lang': 'en', 'machine_translated': False, 'sources': src}}
    d['styles'] = x['styles']
    if 'year' in x:
        y, note, src = x['year']
        d['classification']['year_created'] = {'value': y, **({'unit': 'year'} if y else {}), 'sources': src, 'note': note}
        d['gaps']['items'] = [i for i in d['gaps']['items'] if i['what'] != 'Year the name was first recognised']
    if 'body' in x:
        d['classification']['governing_body'] = x['body']
    if 'grapes' in x:
        g = d['grapes']
        for gid, n in x['grapes'].items():
            assert (ROOT / f'data/grapes/{gid}.json').exists(), gid
            g['permitted'] = sorted({*g['permitted'], gid})
            g['spec_names'][gid] = n
        g['note'] = x['grapes_note']
        g['sources'] = x['styles']['sources'] + [s for s in g['sources'] if s['url'] != x['styles']['sources'][0]['url']]
    if 'grapes_why' in x:
        d['gaps']['items'] = [{'what': 'Grape varieties', 'why': x['grapes_why']}]
    d['completeness']['missing'] = ['boundary', 'soil units from an official soil map']
    d['gaps']['checked'] = '2026-12-22'
    save(p, d, 1)
    if 'grapes' in x:
        b8.grape_indexes(rid, x['grapes'])
    if 'list' in x or 'producers' in x:
        p = f'data/wines/{rid}.json'
        w = load(p) if (ROOT / p).exists() else {'id': rid}
        if 'list' in x:
            w['styles'] = {'list': json.loads(json.dumps(x['list'])), 'main_grapes': [], 'note': x['list_note'], 'sources': x['styles']['sources']}
        if 'producers' in x:
            names_, src, note = x['producers']
            w['producers'] = {'list': [{'name': n, 'website': None, 'photo': None, 'source': {k: src[k] for k in ('url', 'title', 'publisher', 'accessed')}} for n in names_], 'selection_note': note, 'note': None}
        save(p, w)
        ix = load('data/web/wines.json')
        ix[rid] = {'s': len((w.get('styles') or {}).get('list') or []), **({'p': len(w['producers']['list'])} if w.get('producers') else {'p': 0})}
        save('data/web/wines.json', dict(sorted(ix.items())))


def plain_names():
    """Bacchus is the everyday name; the vine catalogue calls the white one Bacchus Weiss."""
    for gid, old, new in RENAME:
        d = load(f'data/grapes/{gid}.json')
        d['display_name'] = new
        save(f'data/grapes/{gid}.json', d, 1)
        ix = load('data/grapes/index.json')
        for g in ix:
            if g['id'] == gid:
                g['name'] = new
        raw = (ROOT / 'data/grapes/index.json').read_text()
        (ROOT / 'data/grapes/index.json').write_text(json.dumps(ix, ensure_ascii=False, indent=0) if raw.startswith('[\n{\n') else json.dumps(ix, ensure_ascii=False, separators=(',', ':')) if raw.startswith('[{"id":"') else json.dumps(ix, ensure_ascii=False))
        w = load('data/web/grapes.json')
        w[gid][0] = new
        save('data/web/grapes.json', w)
        s = load('data/web/search.json')
        next(e for e in s if e['k'] == 'grape' and e['id'] == gid)['t'] = new
        save('data/web/search.json', s)


def names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, x in A.items():
        e = by['region', rid]
        e['n'] += [k for k in (norm(n) for n in x['search']) if k not in e['n']]
    for gid, ns in KNOWN_AS.items():
        e = by['grape', gid]
        e['a'] = sorted({*e.get('a', []), *[n for n in ns if n != e['t']]})
        e['n'] += [k for k in (norm(n) for n in ns) if k not in e['n']]
    save('data/web/search.json', s)


if __name__ == '__main__':
    for rid, x in NEW.items():
        new_area(rid, x)
    for rid, x in PLACE.items():
        place(rid, *x)
    for rid, x in A.items():
        area(rid, x)
    plain_names()
    names()
    print(len(A), 'regions,', len(NEW), 'of them new')
