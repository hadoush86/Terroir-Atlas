"""Tier 3-5 (23 Dec 2026): nine wine areas of Australia, New Zealand and South Africa. One is new: Gimblett Gravels.

Gimblett Gravels is a trademark of its growers, not a registered geographical indication; the page says so. Walker Bay's marker
stood in the bay itself and moves to Hermanus. Run after t2_south.py. Safe to run again: every value is set, not appended.
"""
if __name__ == '__main__':  # before the imports: these need packages the check may not have
    from published import base_step
    base_step(__file__)
import batch10_south as b10
import batch13_england_canada as b13
from batch9_usa import RULE
from t2_south import GIR, IPNZ, OWN, WAP, WAW, WOL, WOW

DAY = '2026-12-23'
S = lambda url, title, pub, tier='official': {'url': url, 'title': title, 'publisher': pub, 'accessed': DAY, 'tier': tier}
WA = lambda path, name: S(f'https://www.wineaustralia.com/discover-australian-wine/{path}', name, 'Wine Australia')
AWD = lambda key, slug, title: S(f'https://www.australianwine.com/getContentAsset/{key}/2a6464f5-7547-4f96-aacf-a0c3da1718f8/{slug}.pdf', title, 'Wine Australia (Australian Wine Discovered)')
WC = lambda path, name: S(f'https://www.winecompanion.com.au/wineries/{path}', name, 'Wine Companion', 'reliable')
DC = lambda path, name: S(f'https://www.decanter.com/{path}', name, 'Decanter', 'reliable')
WK = lambda page, name: S(f'https://en.wikipedia.org/wiki/{page}', name, 'Wikipedia (CC BY-SA 4.0)', 'secondary')
SETH = lambda slug, name: S(f'https://www.winewithseth.com/winewiki/{slug}/', f'{name}: wine guide', 'Wine with Seth', 'secondary')
SHOP = lambda url, title, pub: S(url, title, pub, 'secondary')
MADE = lambda url, title, pub: S(url, title, f'{pub} (producer)', 'reliable')

# ---- chunk 1: Australia and New Zealand ----
AH_GD = AWD('4facfcf7-403d-466d-afb5-67dc6a3d5c7b', 'AWD_AdelaideHills_Guide', 'Adelaide Hills region guide')
AH_WA = WA('south-australia-wines/adelaide-hills', 'Adelaide Hills')
AH_CE = SHOP('https://www.cellars.com.au/?p=94839', 'Shaw + Smith Sauvignon Blanc', 'Cellars (wine shop)')
AH_QW = SHOP('https://wine.qantas.com/p/shaw-and-smith-shaw-and-smith-sauvignon-blanc-2025/SHAWSMSBL25', 'Shaw + Smith Sauvignon Blanc 2025', 'Qantas Wine (wine shop)')
EV_WA = WA('south-australia-wines/eden-valley', 'Eden Valley')
EV_WC = WC('south-australia/eden-valley', 'Eden Valley')
EV_JE = SHOP('https://jeroboams.co.uk/advice-centre/buyers-guide/eden-valley-wine-guide/', 'Eden Valley wine guide', 'Jeroboams (wine merchant)')
EV_DC = DC('premium/pewsey-vale-eden-valley-riesling-393442/', 'Pewsey Vale, Eden Valley Riesling')
EV_CO = SHOP('https://www.wine.com/product/pewsey-vale-museum-reserve-the-contours-riesling-2016/1484070', 'Pewsey Vale The Contours Riesling 2016', 'Wine.com (wine shop)')
MP_GD = AWD('2c45f1a8-5213-4896-8b4a-6720fd8407ab', 'AWD_Regions_A4_Mornington', 'Mornington Peninsula: map and facts')
MP_WA = WA('victoria-wines/mornington-peninsula', 'Mornington Peninsula')
MP_AW = S('https://www.australianwine.com/our-places/victoria/mornington-peninsula-wine-region', 'Mornington Peninsula wine region', 'Wine Australia (australianwine.com)')
MP_WK = WK('Mornington_Peninsula_wine_region', 'Mornington Peninsula wine region')
MP_WC = WC('victoria/mornington-peninsula', 'Mornington Peninsula')
MP_DC = DC('premium/ocean-drive-the-cool-climate-wines-of-mornington-peninsula-563320', 'The cool-climate wines of Mornington Peninsula')
MP_MO = MADE('https://montalto.com.au/collections/pinot-noir/products/22pnme', 'Pinot Noir: serving and food', 'Montalto')
WA_DC = DC('premium/regional-profile-wairarapa-446280/', 'Regional profile: Wairarapa')
GG_DC = DC('premium/gimblett-gravels-from-wasteland-to-celebrated-wine-region-543220', 'Gimblett Gravels: from wasteland to celebrated wine region')
GG_AS = S('https://thegimblettgravels.com/terroir/', 'Terroir', 'Gimblett Gravels Winegrowers Association')
GG_MAP = S('https://thegimblettgravels.com/wp-content/uploads/2024/09/Gimblett-Gravels-map-2024.pdf', 'Gimblett Gravels map 2024', 'Gimblett Gravels Winegrowers Association')
GG_SE = SETH('gimblett-gravels', 'Gimblett Gravels')
GG_CR = MADE('https://www.craggyrange.com/product/syrah-gimblett-gravels-vineyard-hawkes-bay/', 'Syrah, Gimblett Gravels Vineyard', 'Craggy Range')
GG_LS = MADE('https://craggyrange.com/product/le-sol-gimblett-gravels-hawkes-bay/', 'Le Sol, Gimblett Gravels', 'Craggy Range')
GG_WK = WK('Hawke%27s_Bay_wine_region', 'Hawke’s Bay wine region')
GG_GT = S('https://www.geotrips.org.nz/trip.html?id=542', 'Gimblett Gravels', 'GeoTrips, GNS Science', 'reliable')

# ---- chunk 2: South Africa ----
RB_DC = DC('features/robertson-rank-outsider-248028/', 'Robertson: rank outsider')
RB_SE = SETH('robertson', 'Robertson')
RB_BI = SHOP('https://bibendum-wine.co.uk/news-stories/articles/discover/discover-robertson-with-graham-beck-and-springfield', 'Discover Robertson with Graham Beck and Springfield', 'Bibendum (wine merchant)')
RB_WW = SHOP('https://www.woolworths.co.za/content/5-ways/wcellar/great-chardonnay/_/A-cmp213278?isFromPLP=true', 'Great Chardonnay', 'Woolworths (shop)')
RB_WK = WK('Robertson,_Western_Cape', 'Robertson, Western Cape')
EL_WE = S('https://www.winesofelgin.co.za/terroir-talk-the-elgin-valley/', 'Terroir talk: the Elgin Valley', 'Wines of Elgin')
EL_DC = DC('premium/elgin-wine-region-names-know-wines-try-421136/', 'Elgin wine region: names to know and wines to try')
SC_DC = DC('wine/south-africa/the-winemakers-of-south-africas-south-coast-capturing-the-oceans-imprint/', 'The winemakers of South Africa’s south coast')
EL_WA = S('https://www.wineanorak.com/southafrica/Elgin_1_introduction.htm', 'Elgin: introduction', 'Wineanorak (Jamie Goode)', 'reliable')
EL_WK = WK('Elgin,_Western_Cape', 'Elgin, Western Cape')
EL_PC = MADE('https://www.meridianwines.co.za/uploads/files/paul-cl%C3%BCver-riesling-1177ff26-20260221-112937.pdf', 'Paul Clüver Riesling: tasting sheet', 'Paul Clüver')
WB_FA = S('https://www.falstaff.com/en/regions/south-africa-walker-bay', 'Walker Bay', 'Falstaff', 'reliable')
WB_SE = SETH('walker-bay', 'Walker Bay')
WB_HE = WK('Hermanus', 'Hermanus')
HE_WA = S('https://wineanorak.com/southafrica/hemelenaarde1intro.htm', 'Hemel-en-Aarde: introduction', 'Wineanorak (Jamie Goode)', 'reliable')
HE_DC = DC('premium/south-africas-hemel-en-aarde-a-chardonnay-paradise-524145', 'South Africa’s Hemel-en-Aarde: a Chardonnay paradise')
HE_WS = SHOP('https://www.thewinesociety.com/discover/explore/regional-guides/into-the-fold/', 'Into the fold: Hemel-en-Aarde', 'The Wine Society (wine merchant)')
HE_BB = SHOP('https://broadbent.com/stories/bot-river-walker-bay-robertson-a-deep-dive-into-south-africas-cape-south-coast/', 'Bot River, Walker Bay and Robertson', 'Broadbent Selections (importer)')
HE_BF = MADE('https://prod-media.redcarnationhotels.com/media/bb1piwal/galpin-peak-pinot-noir-2023-tasting-notes.pdf', 'Galpin Peak Pinot Noir 2023: tasting notes', 'Bouchard Finlayson')

GG = 'nz-gimblett-gravels'
HEA = 'za-hemel-en-aarde-valley'
GG_NOTE = 'Gimblett Gravels is a trademark that its growers’ association has owned since 2001. It is not a registered geographical indication. The registered name for the wider area is Hawke’s Bay.'
NEW = {GG: {'name': 'Gimblett Gravels', 'country': 'NZ', 'geonames': (0, 'not used'), 'xy': (176.7529, -39.6086), 'half': 0.05, 'level': 'Wine-growing area', 'status': 'unregulated',
            'scheme': 'Trademark of the Gimblett Gravels Winegrowers Association', 'status_note': GG_NOTE, 'body': 'Gimblett Gravels Winegrowers Association', 'sources': [GG_AS, GG_MAP],
            'grapes_why': 'The association’s mark covers soil and origin. It sets no official grape list.'}}

R = {
    'au-adelaide-hills': {
        'history': ('John Barton Hack planted the first vines here in 1840. In 1843 a case of the wine was sent to Queen Victoria. More than 200 growers and winemakers worked in the hills between 1840 and 1900, but by the 1930s the vines were gone. Leigh and Jan Verrall planted again in 1971. In 1976 Brian Croser founded Petaluma. Today more than 90 labels are made here.',
                    [(1840, 'John Barton Hack plants the first vines'), (1843, 'A case of wine goes to Queen Victoria'), (1971, 'Leigh and Jan Verrall plant vines again'), (1976, 'Brian Croser founds Petaluma'), (1998, 'Adelaide Hills is registered as a geographical indication')], [AH_GD, GIR]),
        'land': (OWN + 'the region guide by Wine Australia.\n\nThe hills start less than half an hour east of Adelaide and run for about 75 km, from Mount Pleasant to Macclesfield. Most vineyards lie at 230 to 650 m. Height makes them cool: the average in January is 20.4 °C, and nights are much colder than days. About 268 mm of rain falls from October to April. The soils are mostly grey-brown or brown loamy sand over clay, with stony hilltops. Lenswood and Piccadilly Valley are named parts of the region.', [AH_GD, AH_WA]),
        'rules': b10.AU_RULES('Adelaide Hills'), 'law': [b10.AUBL], 'search': ['adelaide hills', 'lenswood', 'piccadilly valley'],
    },
    'au-eden-valley': {
        'history': ('Captain Joseph Gilbert planted Pewsey Vale in 1847; it was Eden Valley’s first Riesling vineyard. It was pulled up in 1929. The Henschke family bottled two famous single-vineyard Shiraz wines here for the first time: Mount Edelstone in 1952 and Hill of Grace in 1958. Yalumba planted Pewsey Vale again from 1961, and its first Riesling for sale came in 1969.',
                    [(1847, 'Captain Joseph Gilbert plants Pewsey Vale'), (1929, 'The vines at Pewsey Vale are pulled up'), (1952, 'Mount Edelstone is first bottled'), (1958, 'Hill of Grace is first bottled'), (1961, 'Pewsey Vale is planted again'), (1997, 'Eden Valley is registered as a geographical indication')], [EV_WC, EV_DC, GIR]),
        'land': (OWN + 'the pages of Wine Australia and Wine Companion.\n\nEden Valley lies high in the hills beside Barossa Valley, and is cooler. The average in January is 19.4 °C. Wine Australia gives heights from 219 to 632 m; Wine Companion puts the vineyards at 380 to 550 m. About 230 to 280 mm of rain falls in the growing season, depending on the source. The soils run from grey to brown, from loamy sand to clay loam, with ironstone and quartz gravel. High Eden, the highest part, has a registered name of its own.', [EV_WA, EV_WC, EV_JE]),
        'rules': b10.AU_RULES('Eden Valley'), 'law': [b10.AUBL], 'search': ['eden valley', 'eden', 'pewsey vale'],
    },
    'au-mornington-peninsula': {
        'history': ('Vines were planted here in 1886, and six vineyards were known in 1891. By the 1920s they had been given up. The modern story began in 1972, when Baillieu Myer planted Elgee Park. Nat and Rosalie White founded Main Ridge, the first commercial winery, a few years later. Since 2003 the growers have held a well-known event for Pinot Noir.',
                    [(1886, 'First vines'), (1972, 'Baillieu Myer plants Elgee Park'), (1978, 'Main Ridge, the first commercial winery, is founded'), (1997, 'Mornington Peninsula is registered as a geographical indication'), (2003, 'First Pinot Noir Celebration')], [MP_WK, MP_WC, GIR]),
        'land': (OWN + 'the facts sheet and pages of Wine Australia, with an article in Decanter.\n\nThe peninsula lies about an hour south of Melbourne. No vineyard is more than 7 km from the coast. The average in January is 19.3 °C, frost is rare, and about 371 mm of rain falls in the growing season. Most vines grow at 10 to 260 m. Growers speak of “up the hill” and “down the hill”: Red Hill and Main Ridge are higher and cooler, with red volcanic soil. Lower down there is yellow and brown soil over clay, with deep sand in the north.', [MP_GD, MP_WA, MP_DC, MP_WC]),
        'rules': b10.AU_RULES('Mornington Peninsula'), 'law': [b10.AUBL], 'search': ['mornington', 'mornington peninsula', 'red hill', 'main ridge'],
    },
    'nz-wairarapa': {
        'history': ('The Māori name means “glistening waters”. The first vines were planted near Masterton in 1883, but a movement against alcohol ended the trade in 1905. Vines came back in the late 1970s. Today the region is known above all for Pinot Noir.',
                    [(1883, 'First vines'), (1905, 'A movement against alcohol ends the wine trade'), (2018, 'Wairarapa is registered as a geographical indication')], [WAP, WAW, IPNZ]),
        'land': (OWN + 'the regional wine bodies and an article in Decanter.\n\nWairarapa is in the south-east of the North Island, not far from Wellington. Summers are warm, winters are cold, and the wind is strong. It has three main parts. Martinborough is cool and dry, with silt over deep gravel. Gladstone lies on river terraces, with stony silt and some clay. Masterton, in the north, has hot summers and early frost; its Opaki area has limestone too. The region makes only about 1% of New Zealand’s wine.', [WAP, WAW, WA_DC]),
        'rules': b10.NZ_RULES('Wairarapa'), 'law': [b10.NZT], 'search': ['wairarapa', 'masterton', 'opaki'],
        'producers': ([('Johner Estate', None), ('Matahiwi Estate', None), ('Schubert Wines', None), ('Urlar', None)], WA_DC),
    },
    GG: {
        'history': ('In 1867 a great flood moved the Ngaruroro River and left its old bed dry. For a long time the stones were thought useless: there was a rifle range here, and a rubbish tip. Chris Pask planted the first vines in 1981, and Alan Limmer started Stonecroft in 1982. In 1992 the growers won a fight against a company that wanted to dig up the gravel. In 2001 they set up an association and marked out the area.',
                    [(1867, 'A flood moves the river and leaves the gravel dry'), (1981, 'Chris Pask plants the first vines'), (1992, 'The growers win against a gravel company'), (2001, 'The association and its trademark are set up')], [GG_DC]),
        'land': (OWN + 'the growers’ association and an article in Decanter.\n\nGimblett Gravels is a stony plain of 800 hectares around Roys Hill, near Hastings in Hawke’s Bay. It lies about 15 km from the sea and only about 30 m high. The ground is almost pure gravel. It is poor and drains fast, so the vines need watering. Stones hold the heat: the association says that summer days are 2 to 3 °C warmer than in many other parts of Hawke’s Bay. The borders follow the soil: nearly all of it must be of three gravel types.', [GG_AS, GG_MAP, GG_DC]),
        'rules': [RULE('“Gimblett Gravels” on the label', 'A rule of the growers’ association, not a law: at least 95% of the grapes must come from the area.'),
                  RULE('The soil', 'At least 95% of a vineyard’s soil must be of the three gravel types that define the area.'), *b10.NZ_RULES('Hawke’s Bay')],
        'law': [GG_DC, b10.NZT], 'search': ['gimblett gravels', 'gimblett', 'gimblett road', 'gimblet gravels', 'roys hill'],
        'producers': ([('Church Road', None), ('Craggy Range', None), ('Elephant Hill', None), ('Smith & Sheth', None), ('Stonecroft', None), ('Trinity Hill', None)], GG_DC),
    },
    'za-robertson': {
        'history': ('The town was founded in 1853 and is named after Dr William Robertson. Ostrich farming paid well here until it collapsed after the First World War; many farmers then turned to wine and fruit. Robertson Winery was founded in 1941. A wine guide says that De Wetshof was the first in the area to sell a Chardonnay, in 1981, and that Graham Beck arrived in 1983.',
                    [(1853, 'The town is founded'), (1941, 'Robertson Winery is founded'), (1981, 'De Wetshof sells its first Chardonnay'), (1983, 'Graham Beck arrives')], [RB_WK, RB_DC, RB_SE]),
        'land': (OWN + 'the page of Wines of South Africa, an article in Decanter and a wine guide.\n\nRobertson lies in the valley of the Breede River, about 160 km east of Cape Town, between the Langeberg and Riviersonderend mountains. Summers are long, warm and dry: days can reach 35 °C, but nights fall to about 18 °C. South-easterly winds bring moist air. Only 250 to 400 mm of rain falls in a year, so the vines need water from the river. The soils are rich in lime, which is rare in the Cape. The district has 14 wards; Bonnievale is one of them.', [WOW, RB_DC, RB_SE, HE_BB]),
        'rules': b10.ZA_RULES('Robertson'), 'law': WOL, 'search': ['robertson', 'robertson valley', 'robertson south africa'],
    },
    'za-elgin': {
        'history': ('Elgin was apple country first. The Clüver family has farmed here since 1896. Paul Clüver planted the first vines, Riesling, in 1986 (one source says 1987). In 1990 Neil Ellis made the first wine with Elgin on the label. Elgin was then a ward, and became a district of its own in 2011.',
                    [(1896, 'The Clüver family starts to farm here'), (1986, 'Paul Clüver plants vines (one source says 1987)'), (1990, 'Neil Ellis makes the first wine labelled Elgin'), (2011, 'Elgin becomes a district')], [EL_WE, EL_DC, SC_DC, WOW]),
        'land': (OWN + 'the growers’ association, Wines of South Africa and articles in Decanter.\n\nElgin is a high bowl ringed by mountains, about 70 km east of Cape Town. Vines grow at 250 to 500 m. It is one of the coolest wine areas of the Cape: the summer average stays below 20 °C, helped by mist and cloud. Rain is plentiful, at 800 to 1,200 mm a year. The soils come from shale and sandstone. The growers count 721 ha of vines; Decanter gives 739 ha.', [EL_WE, WOW, EL_DC, SC_DC, EL_WA]),
        'rules': b10.ZA_RULES('Elgin'), 'law': WOL, 'search': ['elgin', 'elgin valley', 'elgin south africa'],
    },
    'za-walker-bay': {
        'history': ('Tim Hamilton Russell bought land near Hermanus in 1975 and planted vines a year later. The first wine followed in 1981. Bouchard Finlayson came next, in 1989 or 1991, depending on the source. Walker Bay became a wine district in 2004.',
                    [(1975, 'Tim Hamilton Russell buys land'), (1976, 'First modern vines'), (1981, 'First wine'), (2004, 'Walker Bay becomes a district')], [WB_SE, HE_WA, HE_DC]),
        'land': (OWN + 'Wines of South Africa, Falstaff and a wine guide.\n\nThe district lies around the seaside town of Hermanus, about 100 km south-east of Cape Town. Wind from the ocean keeps it cool. One guide gives about 850 mm of rain a year. The soils are weathered shale, sandstone and granite. There are seven wards: Bot River, three with the name Hemel-en-Aarde, Springfontein Rim, Stanford Foothills and Sunday’s Glen.', [WOW, WB_FA, WB_SE]),
        'rules': b10.ZA_RULES('Walker Bay'), 'law': WOL, 'search': ['walker bay', 'walkerbaai', 'hermanus'],
    },
    HEA: {
        'history': ('The Afrikaans name means “heaven and earth”. The Wine Society says that a Moravian missionary gave it. Tim Hamilton Russell bought 170 ha here in 1975. The first modern vines went in in 1976, and the first wine was the 1981. Bouchard Finlayson followed in 1989 or 1991, depending on the source. In 2006 the area became two wards, Hemel-en-Aarde Valley and Upper Hemel-en-Aarde Valley. Hemel-en-Aarde Ridge joined them in 2009.',
                    [(1975, 'Tim Hamilton Russell buys 170 ha'), (1976, 'First modern vines'), (1981, 'First vintage'), (2006, 'Hemel-en-Aarde Valley becomes a ward'), (2009, 'Hemel-en-Aarde Ridge becomes the third ward')], [HE_WS, HE_DC, HE_WA, WB_SE]),
        'land': (OWN + 'articles in Decanter and Wineanorak, with The Wine Society.\n\nThis ward is the lowest of three in a valley behind Hermanus. It begins about 2 km from the sea, at 50 to 100 m. The soil is shale rich in clay and iron. Cool breezes and fog come from the ocean and its cold Benguela Current. About 750 mm of rain falls in a year.\n\nFarther inland, Upper Hemel-en-Aarde Valley lies at 150 to 350 m, mostly on broken-down granite. Hemel-en-Aarde Ridge is the highest, at 300 to 400 m. Each has its own page.', [HE_DC, HE_WA, HE_WS]),
        'rules': [RULE('“W.O. Hemel-en-Aarde Valley” on the label', 'All of the grapes (100%) must come from the ward.'), *b10.ZA_RULES('Hemel-en-Aarde Valley')[1:]],
        'law': WOL, 'search': ['hemel en aarde', 'hemel en aarde valley', 'hemel and aarde', 'hemel'],
    },
}
WALKER = (19.24, -34.413)  # Hermanus: Wikipedia gives 34°25′S 19°15′E, rounded to the shoreline; this is on the town, read from the satellite picture


def walker_bay():
    """The gazetteer's “Walker Bay” is the bay itself, so the marker stood in the sea; Hermanus is the town the district centres on."""
    rid, (x, y) = 'za-walker-bay', WALKER
    box = [round(x - .05, 5), round(y - .05, 5), round(x + .05, 5), round(y + .05, 5)]
    p = f'data/regions/{rid}.json'
    d = b13.load(p)
    loc = d['location']
    loc.update(centroid=[x, y], bbox=box, sources=[loc['sources'][0], WB_HE, WB_SE],
               boundary_note='Point at Hermanus, the town the district centres on, not the Wine of Origin boundary set by the Wine Certification Authority. The published coordinates are rounded and fall on the shoreline, so the point was set on the town with the satellite picture.')
    b13.save(p, d, 1)
    regs = b13.load('data/web/regions.json')
    next(r for r in regs if r['id'] == rid).update(xy=[x, y], bbox=box)
    b13.save('data/web/regions.json', regs)
    lab = b13.load('data/web/borders/labels.json')
    next(f for f in lab['features'] if f['properties']['id'] == rid)['geometry']['coordinates'] = [x, y]
    b13.save('data/web/borders/labels.json', lab)


def jesi():
    """“Castelli di Jesi” leads to the main wine, Verdicchio dei Castelli di Jesi, before its Riserva."""
    s = b13.load('data/web/search.json')
    e = next(e for e in s if e['k'] == 'region' and e['id'] == 'it-verdicchio-dei-castelli-di-jesi')
    e['n'] += [n for n in ('castelli di jesi', 'castelli jesi', 'dei castelli di jesi', 'jesi', 'verdicchio castelli', 'verdicchio jesi', 'verdicchio di jesi') if n not in e['n']]
    b13.save('data/web/search.json', s)


def new_gimblett():
    b13.LIKE['NZ'] = ('nz-martinborough', 'New Zealand')
    b13.new_area(GG, NEW[GG])
    p = f'data/regions/{GG}.json'
    d = b13.load(p)
    d['parent'] = 'nz-hawke-s-bay'
    d['classification']['year_created'] = {'value': 2001, 'unit': 'year', 'sources': [GG_DC], 'note': 'The year of the growers’ association and its trademark; this is not a legal registration.'}
    d['location'].update(sources=[GG_GT], boundary_note='Point inside the gravel plain (from the GeoTrips page on Gimblett Gravels); position approximate, no outline in the data.')
    d['gaps']['checked'] = DAY
    b13.save(p, d, 1)
    p = 'data/regions/nz-hawke-s-bay.json'
    d = b13.load(p)
    d['children'] = sorted({*d['children'], GG})
    b13.save(p, d, 1)
    regs = b13.load('data/web/regions.json')
    for r in regs:
        if r['id'] == GG:
            r['parent'] = 'nz-hawke-s-bay'
        if r['id'] == 'nz-hawke-s-bay':
            r['kids'] = sorted({*r['kids'], GG})
    b13.save('data/web/regions.json', regs)
    s = b13.load('data/web/search.json')  # the name now leads to its own page
    hb = next(e for e in s if e['k'] == 'region' and e['id'] == 'nz-hawke-s-bay')
    hb['n'] = [n for n in hb['n'] if n != 'gimblett gravels']
    b13.save('data/web/search.json', s)


def notes():
    p = f'data/regions/{GG}.json'
    d = b13.load(p)
    d['styles']['rules']['note'] = 'The first two are rules of the growers’ association. The rest is New Zealand law for the registered name Hawke’s Bay.'
    b13.save(p, d, 1)
    for rid in (r for r in R if R[r].get('producers')):
        w = b13.load(f'data/wines/{rid}.json')
        w['producers']['selection_note'] = 'A selection, not a ranking; each one is named in the source shown under it.'
        b13.save(f'data/wines/{rid}.json', w)


if __name__ == '__main__':
    new_gimblett()
    walker_bay()
    jesi()
    for rid, x in R.items():
        b10.apply(rid, x)
    notes()
    b13.A, b13.KNOWN_AS = R, {}
    b13.names()
    print(len(R), 'regions')
