"""Tier 2-3 (22 Dec 2026): history, land and label rules for nine wine areas in Australia, New Zealand and South Africa.

The rules are the national ones from Batch 10: none of these laws sets a grape list, yield or ageing time for one area.
Run after t2_grapes.py. Safe to run again: every value is set, not appended.
"""
import batch10_south as b10
import batch13_england_canada as b13
from batch9_usa import S, RULE

AWD = lambda key, slug, name: S(f'https://www.australianwine.com/getContentAsset/{key}/2a6464f5-7547-4f96-aacf-a0c3da1718f8/{slug}.pdf', f'{name} region guide', 'Wine Australia (Australian Wine Discovered)')
MVG = AWD('24b48db9-4d6a-42af-a924-dd947c8be0fe', 'AWD_McLarenVale_Guide', 'McLaren Vale')
CWG = AWD('d297f575-58ac-4169-aa19-0248c22eb4ef', 'AWD_Coonawarra_Guide', 'Coonawarra')
CVG = AWD('6aec05fd-5806-48ea-bfed-edd5eeea638f', 'AWD_ClareValley_Guide', 'Clare Valley')
YVG = AWD('e072b974-964d-4f0d-973d-f240c1060497', 'AWD_YarraValley_Guide', 'Yarra Valley')
TAG = AWD('cc14b005-00bc-484e-9d8b-731b0b52c814', 'AWD_Tasmania_Guide', 'Tasmania')
GIR = S('https://wineaustralia.com/labelling/register-of-protected-gis-and-other-terms/geographical-indications', 'Register of Protected GIs', 'Wine Australia')
IPNZ = S('https://www.iponz.govt.nz/get-ip/geographical-indications/register/downloadExport', 'Geographical Indications Register', 'Intellectual Property Office of New Zealand (IPONZ)')
HBP = S('https://www.nzwine.com/en/regions/hawkes-bay', 'Hawke’s Bay', 'New Zealand Winegrowers')
HBF = S('https://www.nzwine.com/media/5ucfksng/hawkes-bay.pdf', 'Hawke’s Bay fact sheet', 'New Zealand Winegrowers')
WAP = S('https://www.nzwine.com/en/regions/wairarapa/', 'Wairarapa', 'New Zealand Winegrowers')
WAW = S('https://www.wairarapawine.co.nz/wineregion', 'The wine region', 'Wairarapa Wine Region')
DMB = S('https://www.decanter.com/wine/new-zealand/small-but-mighty-why-pinot-noir-thrives-in-martinborough/', 'Why Pinot Noir thrives in Martinborough', 'Decanter', 'reliable')
WOSA = lambda path, title: S(f'https://www.wosa.co.za/{path}/', title, 'Wines of South Africa (WOSA)')
WOW = WOSA('The-Industry/Winegrowing-Areas/Winelands-of-South-Africa', 'Winelands of South Africa')
PAT = WOSA('WOSA-News/Blogs/Cape-Chatter/Terroir-talk-The-Paarl-Wine-Valley', 'Terroir talk: the Paarl Wine Valley')
PAP = WOSA('WOSA-News/Blogs/Cape-Chatter/Theres-No-Place-Like-Paarl', 'There’s no place like Paarl')
PAJ = S('https://www.jancisrobinson.com/learn/wine-regions/south-africa/coastal-region/paarl', 'Paarl', 'JancisRobinson.com', 'reliable')
COH = S('https://constantiawineroute.com/our-history/', 'Our history', 'Constantia Wine Route')
COV = S('https://en.wikipedia.org/wiki/Vin_de_Constance', 'Vin de Constance', 'Wikipedia (CC BY-SA 4.0)', 'secondary')
COF = S('https://falstaff.com/en/regions/south-africa-constantia', 'Constantia', 'Falstaff', 'reliable')
WOL = [b10.WO('scheme', 'Wine of Origin scheme'), b10.WO('cultivar', 'Wine of Origin: cultivar'), b10.WO('vintage', 'Wine of Origin: vintage'), b10.WO('seal', 'The certification seal')]
WARD = [RULE('“W.O. Constantia” on the label', 'All of the grapes (100%) must come from the ward. Constantia is a ward inside the Cape Town district.')] + b10.ZA_RULES('Constantia')[1:]
OWN = 'Summary, in our own words, of '

R = {
    'au-mclaren-vale': {
        'history': ('The first vines were planted by John Reynell in 1838 and 1839. In 1850 Thomas Hardy came to work for him, and in 1853 he started his own property. In the 1990s the growers became known for saving water: they protect the water under the ground and use cleaned waste water on the vines. A law in force since 2013 keeps the city of Adelaide from building over the vineyards.',
                    [(1838, 'The settlement is founded and the first vines follow'), (1853, 'Thomas Hardy starts his own estate'), (1997, 'McLaren Vale is registered as a geographical indication'), (1999, 'A large network for recycled water is built'), (2013, 'A law against city growth comes into force')], [MVG]),
        'land': (OWN + 'the region guide by Wine Australia.\n\nThe region lies on the Fleurieu Peninsula, about 40 km south of Adelaide. The climate is Mediterranean: the average in January is 21.3 °C, and about 226 mm of rain falls in the growing season. Vines grow at 10 to 350 m. There are more than 40 kinds of rock and soil, from about 15,000 to over 550 million years old. Sandy loams, sand and clay with lime are common, and most drain well.', [MVG]),
        'rules': b10.AU_RULES('McLaren Vale'), 'law': [b10.AUBL], 'search': ['mclaren'],
    },
    'au-yarra-valley': {
        'history': ('The Ryrie brothers planted the first vines in 1838, at what is now Yering Station. In the 1860s the de Castella and de Pury families built up three famous estates: Yering, Yeringberg and St Huberts. Then vine disease, an economic crash and new competition ended it: wine production stopped in 1921. Vines came back in 1963, and in 1973 Yarra Yering made the first wine for sale in over 50 years.',
                    [(1838, 'First vines, at today’s Yering Station'), (1921, 'Wine production stops'), (1963, 'Vines are planted again'), (1973, 'First commercial vintage in over 50 years'), (1996, 'Yarra Valley is registered as a geographical indication')], [YVG, GIR]),
        'land': (OWN + 'the region guide by Wine Australia.\n\nThe valley lies about 45 km north-east of Melbourne. It is cool for Australia: the average in January is 18.9 °C. About 559 mm of rain falls in the growing season. Vineyards lie at 30 to 400 m. In the north the soils are old, grey-brown and poor, over clay. In the south they are young, deep, red and volcanic.', [YVG]),
        'rules': b10.AU_RULES('Yarra Valley'), 'law': [b10.AUBL], 'search': ['yarra'],
    },
    'au-clare-valley': {
        'history': ('John Horrocks and Edward Gleeson planted the first vines in the 1840s. Gleeson named the town of Clare after his home county in Ireland. Jesuit priests founded the first winery, Sevenhill, in 1851 to make wine for church services, and it still works today. In 2000 a group of 13 winemakers, led by Jeffrey Grosset, chose screw caps for their best Riesling.',
                    [(1851, 'Jesuits found Sevenhill, the first winery'), (1893, 'Wendouree is founded'), (1999, 'Clare Valley is registered as a geographical indication'), (2000, '13 winemakers choose screw caps for fine Riesling')], [CVG, GIR]),
        'land': (OWN + 'the region guide by Wine Australia.\n\nThe valley lies about 130 km north of Adelaide, in the Mount Lofty Ranges. The climate is warm, with an average of 22.3 °C in January, but breezes make the nights cool. About 232 mm of rain falls in the growing season. The guide counts 11 kinds of soil, which can change within a few steps. Watervale has red earth over limestone; Polish Hill River has poor soil with broken slate.', [CVG]),
        'rules': b10.AU_RULES('Clare Valley'), 'law': [b10.AUBL], 'search': ['clare', 'watervale', 'polish hill river'],
    },
    'au-coonawarra': {
        'history': ('John Riddoch came to the area in 1861 and planted the first vines in 1891, mostly Cabernet Sauvignon and Shiraz. A bad economy from 1901 left the wine trade weak for about 50 years. In 1951 Samuel and David Wynn bought his old property and named it Wynns Coonawarra Estate, and the region began to grow again. Its exact borders were argued over for almost ten years, until 2003.',
                    [(1891, 'John Riddoch plants the first vines'), (1908, 'Bill Redman starts his own winery'), (1951, 'The Wynn family buys Riddoch’s estate'), (2003, 'Coonawarra is registered as a geographical indication')], [CWG, GIR]),
        'land': (OWN + 'the region guide by Wine Australia.\n\nCoonawarra is low and flat, at 50 to 110 m, about 80 km from the sea. Cold sea water keeps it fairly cool: the average in January is 20.1 °C, and about 260 mm of rain falls in the growing season. Its fame rests on “terra rossa”, a strip of red soil about 27 km long and 1.8 km wide. The soil is only about 50 cm deep and lies on limestone, with clean water below. Black and brown clays and sandy loams lie around it.', [CWG]),
        'rules': b10.AU_RULES('Coonawarra'), 'law': [b10.AUBL], 'search': [],
    },
    'au-tasmania': {
        'history': ('Vines first reached the island with William Bligh in 1788, but they died. Bartholomew Broughton planted the first important vineyard in 1823. The gold rush on the mainland drew people away, and the vineyards faded. The modern story began when Jean Miguet planted vines near Launceston in 1956 and Claudio Alcorso near Hobart in 1958. In 1974 Andrew Pirie founded the vineyard at Pipers River.',
                    [(1823, 'First important vineyard'), (1956, 'Jean Miguet plants vines near Launceston'), (1958, 'Claudio Alcorso plants Moorilla, near Hobart'), (1974, 'Andrew Pirie founds Pipers Brook'), (1994, 'Tasmania is registered as a geographical indication')], [TAG, GIR]),
        'land': (OWN + 'the region guide by Wine Australia.\n\nTasmania is an island south of the mainland, with sea on every side. It is Australia’s coolest wine area: the average in January is 15.6 °C. About 477 mm of rain falls in the growing season. Most vineyards lie below 100 m. The soils change from place to place: basalt gravel in the Tamar Valley, deep, loose soil at Pipers River, sandstone and schist in the Derwent Valley.', [TAG]),
        'rules': b10.AU_RULES('Tasmania'), 'law': [b10.AUBL], 'search': ['tassie', 'tamar valley', 'pipers river'],
    },
    'nz-hawke-s-bay': {
        'history': ('Catholic missionaries of the Marist order planted the first vines in 1851. Their Mission winery, at Taradale, is still there. The stony land of Gimblett Gravels was once thought too dry for vines. It was marked out as a wine area in 2001, and is now one of New Zealand’s top areas for red wine.',
                    [(1851, 'Marist missionaries plant the first vines'), (2001, 'Gimblett Gravels is marked out'), (2018, 'Hawke’s Bay is registered as a geographical indication')], [HBP, HBF, b10.NZT, IPNZ]),
        'land': (OWN + 'the pages and guide of New Zealand Winegrowers.\n\nHawke’s Bay is on the east coast of the North Island. It is sunny, with about 2,180 hours of sun and 1,051 mm of rain a year, and the sea cools the hot summer days. Four rivers left many kinds of soil: deep gravel at Gimblett Gravels, old, poor soils at Bridge Pa, clay and limestone on the hills, and gravel along the coast. Inland, in Central Hawke’s Bay, vines grow at up to 300 m, where it is cooler.', [HBP, HBF, b10.NZT]),
        'rules': b10.NZ_RULES('Hawke’s Bay'), 'law': [b10.NZT], 'search': ['hawkes bay', 'gimblett gravels', 'bridge pa triangle'],
    },
    'nz-martinborough': {
        'history': ('Vines were first planted in the wider Wairarapa in 1883, but a movement against alcohol ended the trade in 1905. Much later the soil scientist Derek Milne studied the land here and found it very like Burgundy. Dry River was planted in 1979. Around 1980 a few more growers planted on the terrace beside the village, among them Ata Rangi and Martinborough Vineyard. Their Pinot Noir made the village famous.',
                    [(1883, 'First vines in the Wairarapa'), (1905, 'The first wine trade ends'), (1979, 'Dry River is planted'), (1980, 'Ata Rangi and others plant vines'), (2018, 'Martinborough is registered as a geographical indication')], [WAP, WAW, DMB, IPNZ]),
        'land': (OWN + 'the regional wine bodies and an article in Decanter.\n\nMartinborough is a small village in the south of the Wairarapa, a region about an hour from Wellington. It is cool and dry, with a lot of sun, cool nights and cold winds from the south, which keep the crop small. The heart of the area is an old river terrace, about 5 km long and 1 km wide. The soil is thin silt over deep gravel, with clay in places, and drains very well.', [WAP, WAW, DMB, b10.NZT]),
        'rules': b10.NZ_RULES('Martinborough'), 'law': [b10.NZT], 'search': [],
    },
    'za-paarl': {
        'history': ('The first farms were given out in 1687, and French Huguenots, who had fled their country, soon planted vines here. “Paarl” means pearl, after a great granite rock that shines when it is wet. For most of the 20th century the town was the home of the KWV, the body that controlled South African wine. The estate Nederburg was an early maker of sweet Chenin Blanc from grapes with noble rot.',
                    [(1687, 'The first farms'), (1973, 'South Africa’s Wine of Origin scheme begins')], [PAT, PAP, PAJ, b10.WO('introduction', 'Wine of Origin: introduction')]),
        'land': (OWN + 'the descriptions by Wines of South Africa.\n\nPaarl lies inland, north of Stellenbosch, along the Berg River. Summers are warm and dry, winters mild and wet, with about 500 to 700 mm of rain a year. Vines in the valley usually need water in the hot weeks before the harvest; those on the eastern slopes often do not. Soils include broken-down granite, gravel, shale, sandstone and clay. The best sites are often high on the slopes of Paarl Mountain and Simonsberg, where the soil is poor.', [WOW, PAT, PAP]),
        'rules': b10.ZA_RULES('Paarl'), 'law': WOL, 'search': [],
    },
    'za-constantia': {
        'history': ('This is the cradle of Cape wine. In 1685 Simon van der Stel was given land here and named his farm Constantia. After he died in 1712 it was split into three. In the 18th and 19th centuries its sweet wine was famous across Europe. Lost trade and vine disease then ended it. Klein Constantia brought the sweet wine back in 1986, and Groot Constantia followed in 2003.',
                    [(1685, 'Simon van der Stel is given the land'), (1712, 'The estate is split'), (1986, 'Klein Constantia makes the sweet wine again')], [COH, WOW, COV]),
        'land': (OWN + 'the descriptions by Wines of South Africa and Falstaff.\n\nConstantia is a small ward inside the Cape Town district. Vineyards climb the east-facing slopes of the Constantiaberg, part of the Table Mountain range. Sea breezes from False Bay keep it cool: the average in February is 20.6 °C. About 1,000 mm of rain falls each year, so the vines need no watering. Most of the soil is broken-down granite.', [WOW, COF]),
        'rules': WARD, 'law': WOL, 'search': ['groot constantia', 'klein constantia'],
    },
}

if __name__ == '__main__':
    for rid, x in R.items():
        b10.apply(rid, x)
    b13.A, b13.KNOWN_AS = R, {}
    b13.names()
    print(len(R), 'regions')
