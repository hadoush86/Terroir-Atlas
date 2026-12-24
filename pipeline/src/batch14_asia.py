"""Batch 14 (Asia, 22 Dec 2026): Japan, China and India, from the rule books, the tax agency, the wine bodies and the wineries.

It uses the helpers of batch 13 (new_area, area, put). NEW holds areas that had no page yet: one approximate point each, no outline.
Run after batch13_england_canada and before build_curated. Safe to run again: every value is set, not appended.
"""
if __name__ == '__main__':  # before the imports: these need packages the check may not have
    from published import base_step
    base_step(__file__)
import json
import batch13_england_canada as b13
from batch9_usa import ROOT, S, RULE, load
from batch11_spain_italy import style, norm, STILL, SPARK
from batch13_england_canada import save, put

GOV = b13.GOV
NTA = 'National Tax Agency, Japan'
NTA_G = S('https://www.nta.go.jp/english/taxes/liquor_administration/geographical/02.htm', 'Information on GIs protected in Japan', NTA)
YM_T = S('https://www.nta.go.jp/about/organization/tokyo/sake/pdf/04220318_01.pdf', 'Introduction to GI Yamanashi wine', 'Tokyo Regional Taxation Bureau')
YM_P = S('https://www.pref.yamanashi.jp/bishubiken/en/wine.html', 'Yamanashi wine', 'Yamanashi Prefecture')
YM_D = S('https://www.decanter.com/wine/japan/yamanashi-regional-profile-six-star-wines-to-try/', 'Yamanashi: regional profile', 'Decanter', 'secondary')
KO_D = S('https://www.decanter.com/premium/experts-choice-koshu-504252/', 'Expert’s choice: Koshu', 'Decanter', 'secondary')
KIRIN = S('https://www.kirinholdings.com/en/journal/alcohol/stories/20220427_01/', 'Growing with regions: Mercian', 'Kirin Holdings (owner of Château Mercian)', 'secondary')
NG_PC = S('https://assets.publishing.service.gov.uk/media/673a8590abe1d74ea7dade5c/Nagano__wine__product_specification.pdf', 'Product specification: Nagano (wine)', 'Nagano Appellation Control Committee, via ' + GOV)
NG_GO = S('https://www.go-nagano.net/en/trip-idea/wineries-in-nagano', 'Exploring the many great wineries of Nagano', 'Go! Nagano (tourist board)')
HK_PC = S('https://assets.publishing.service.gov.uk/media/62bd9347e90e075f1f32b8fb/product_specification_hokkaido.pdf', 'Product specification: Hokkaido', 'GI Hokkaido Use Management Committee, via ' + GOV)
HK_Y = S('https://www.town.yoichi.hokkaido.jp/wine-tourism/en/winery/', 'Wineries of Yoichi', 'Yoichi Town (Hokkaido)')
HK_N = S('https://www.nippon.com/en/japan-topics/g02526/', 'The seven samurai of Yoichi’s wine world', 'Nippon.com', 'secondary')
EA = 'https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/'
VIA = ', via European Commission eAmbrosia'
HL_PC = S(EA + '65625', 'Technical specifications: Helanshan Dong Lu Pu Tao Jiu (Wine in Helan Mountain East Region)', 'People’s Government of Ningxia Hui Autonomous Region' + VIA)
SC_PC = S(EA + '65636', 'Technical specifications: Shacheng Pu Tao Jiu (Shacheng Wine)', 'People’s Government of Huailai County' + VIA)
NX_D = S('https://www.decanter.com/premium/ningxia-chinas-rapidly-emerging-fine-wine-region-535584', 'Ningxia: China’s rapidly emerging fine wine region', 'Decanter', 'secondary')
NX_P = S('https://en.people.cn/n3/2026/0804/c90000-20484958.html', 'Vineyards along the eastern foothills of Helan Mountain', 'Xinhua, via People’s Daily Online', 'secondary')
NX_F = S('https://en.people.cn/n3/2026/0202/c90000-20421461.html', 'China’s leading wine-producing region spurs wine economy via wine pairing', 'Xinhua, via People’s Daily Online', 'secondary')
WYNN = lambda page, title: S('https://www.wynnresortsmacau.com/en/wynn-signature/chinese-wine-awards/chinese-wine-regions/' + page, title, 'Wynn Signature Chinese Wine Awards', 'secondary')
NX_W, XJ_W, HB_W = WYNN('ningxia', 'Chinese wine region: Ningxia'), WYNN('xinjiang', 'Chinese wine region: Xinjiang'), WYNN('jingjinji', 'Chinese wine region: Beijing, Hebei and Inner Mongolia')
XJ_T = S('https://www.awri.com.au/wp-content/uploads/2018/07/Turpan.pdf', 'Vineyards of the world: the Turpan Depression', 'Peter Dry, Wine Industry Journal (1999), via the Australian Wine Research Institute', 'secondary')
XJ_C = S('https://news.cgtn.com/news/2021-08-28/Vibrant-Xinjiang-The-desert-vineyards-of-Turpan-135cP2u0DgA/index.html', 'The desert vineyards of Turpan', 'CGTN', 'secondary')
XJ_G = S('https://www.decanterchina.com/en/news/first-xinjiang-wine-regions-expected-to-receive-geographic-indication-protection', 'First Xinjiang wine regions expected to receive geographic indication protection', 'Decanter China', 'secondary')
XJ_D = S('https://www.decanter.com/sponsored/china-producer-profile-tiansai-vineyards-yanqi-basin-541338/', 'Producer profile: Tiansai Vineyards, Yanqi Basin', 'Decanter (sponsored)', 'secondary')
HB_S = S('https://www.jamessuckling.com/wine-tasting-reports/poised-and-elegant-chinese-wines-huailai-could-hold-key-to-unlocking-greatness/', 'Poised and elegant Chinese wines: Huailai', 'JamesSuckling.com', 'secondary')
LY_D = S('https://www.decanterchina.com/en/columns/demeis-view-wine-communication-from-a-chinese-winemaker/dragon-eyes', 'Dragon Eyes (Longyan), by Li Demei', 'Decanter China', 'secondary')
HR_PC = S(EA + '65626', 'Technical specifications: Huanren Bing Jiu (Huanren Icewine)', 'People’s Government of Huanren Manchu Autonomous County' + VIA)
HR_W = WYNN('northeastern-china', 'Chinese wine region: north-eastern China')
HR_D = S('https://www.decanter.com/sponsored/china-producer-profile-golden-icewine-valley-huanren-541341/', 'Producer profile: Golden Icewine Valley, Huanren', 'Decanter (sponsored)', 'secondary')
IN_GI = S('https://search.ipindia.gov.in/GIRPublicSearch/Application/Details/123', 'GI application 123: Nashik Valley Wine', 'Geographical Indications Registry, Intellectual Property India')
IN_D = S('https://www.decanter.com/premium/an-introduction-to-indian-wine-533603/', 'An introduction to Indian wine', 'Decanter', 'secondary')
NS_W = S('https://en.wikipedia.org/wiki/Nashik_valley_wine', 'Nashik valley wine', 'Wikipedia', 'secondary')
NS_S = S('https://sulavineyards.com/pdf/The-wines-of-sula-vineyards.pdf', 'The wines of Sula Vineyards', 'Sula Vineyards (winery)', 'secondary')
IN_B = S('https://businesstoday.in/magazine/food/story/five-indian-wines-for-indian-food-38099-2013-02-21', 'Five Indian wines for Indian food', 'Business Today (India)', 'secondary')
KA_T = S('https://karnatakatourism.org/en/experiences/grover-zampa-vineyards', 'Grover Zampa Vineyards', 'Karnataka Tourism')
KA_V = S('https://www.deccanherald.com/content/532363/nandi-valley-set-wine-tourism.html', 'Nandi valley set for wine tourism', 'Deccan Herald', 'secondary')
KA_I = S('https://www.karnataka.com/industry/wine/', 'Wine industry in Karnataka', 'Karnataka.com', 'secondary')
BC_N = S('https://news.bjd.com.cn/2022/09/29/10171903.shtml', 'The team behind the “Beijing grapes” (in Chinese)', 'Beijing Daily', 'secondary')
BC_I = S('https://ishs.org/ishs-article/754_8/', 'Grape breeding at the Institute of Botany, Chinese Academy of Sciences', 'S.H. Li and others, Acta Horticulturae 754 (ISHS)', 'scholarly')

b13.LIKE.update({'CN': ('cn-shacheng-pu-tao-jiu', 'China'), 'IN': ('cn-shacheng-pu-tao-jiu', 'India')})

# names as the registers and the wine bodies write them in Latin letters
LATIN = {'jp-shan-li': ('山梨', 'Yamanashi'), 'jp-nagano-wine': ('長野', 'Nagano'), 'jp-osaka': ('大阪', 'Osaka'), 'jp-shan-xing': ('山形', 'Yamagata'),
         'cn-helanshan-dong-lu-pu-tao-jiu': ('贺兰山东麓葡萄酒', 'Ningxia (Helan Mountain East)'), 'cn-shacheng-pu-tao-jiu': ('沙城葡萄酒', 'Shacheng (Hebei)'),
         'cn-huanren-bing-jiu': ('桓仁冰酒', 'Huanren Icewine'), 'cn-yantai-pu-tao-jiu': ('烟台葡萄酒', 'Yantai (Shandong)')}
COUNTRY = {'jp': 'Japan', 'cn': 'China'}

# grapes without a page until now, from the vine catalogue (VIVC)
NEW_GRAPES = {
    'longyan': {'prime': 'LONGYAN', 'name': 'Longyan', 'vivc': 6896, 'colour': 'rouge', 'country': 'CHINA', 'species': 'VITIS VINIFERA LINNÉ SUBSP. SATIVA (DE CANDOLLE) HEGI', 'cls': 'vinifera',
                'syn': ['CZHI-PU-TAO', 'DRACHENAUGE', 'DRAGON EYES', 'HINPY TAO', 'HUN-JUAN-SIN', 'LON YE', 'LONG YAN', 'LOUN IAGNE', 'LOUNIAN', 'LUN JAN', 'LUNGYEN', 'OEIL DE DRAGON', 'RYUGAN']},
    'beichun': {'prime': 'BEICHUN', 'name': 'Beichun', 'vivc': 1086, 'colour': 'noir', 'country': 'CHINA', 'species': 'VITIS INTERSPECIFIC CROSSING', 'cls': 'interspecific', 'use': 'WINE GRAPE', 'syn': ['BEI CHUN'],
                'parents': ['MUSCAT HAMBURG', 'VITIS AMURENSIS'], 'pedigree': 'MUSCAT HAMBURG X VITIS AMURENSIS', 'breeder': 'Beijing Botanical Garden', 'year': 1954},
}
# grapes a summary sheet names that can now be linked: area -> {grape: name in the sheet}
LINK = {'cn-helanshan-dong-lu-pu-tao-jiu': {'longyan': 'Longyan'}, 'cn-shacheng-pu-tao-jiu': {'longyan': 'Longan', 'trebbiano-toscano': 'Ugni Blanc'}}

# grapes a rule book names, for areas that had no list
LISTS = {
    'jp-shan-li': ({'koshu': 'Koshu', 'muscat-bailey-a': 'Muscat Bailey A', 'cabernet-sauvignon': 'Cabernet Sauvignon', 'chardonnay-blanc': 'Chardonnay'},
                   'The rules allow 42 grapes. The official English leaflet names only these four.', [YM_T]),
    'jp-nagano-wine': ({'merlot-noir': 'Merlot', 'chardonnay-blanc': 'Chardonnay', 'cabernet-sauvignon': 'Cabernet Sauvignon', 'pinot-noir': 'Pinot Noir', 'kerner': 'Kerner', 'sauvignon-blanc': 'Sauvignon blanc',
                        'pinot-blanc': 'Pinot Blanc', 'cabernet-franc': 'Cabernet Franc', 'semillon': 'Semillon', 'mueller-thurgau-weiss': 'Muller Thurgau', 'sangiovese': 'Sangiovese', 'syrah': 'Syrah', 'viognier': 'Viognier',
                        'barbera-nera': 'Barbera', 'pinot-gris': 'Pinot Gris', 'gewuerztraminer': 'Gewurztraminer', 'riesling-weiss': 'Riesling', 'bacchus-weiss': 'Bacchus', 'cot': 'Malbec', 'verdot-petit': 'Petit Verdot',
                        'tannat': 'Tannat', 'manseng-petit-blanc': 'Petit Manseng', 'alvarinho': 'Albarino', 'marselan': 'Marselan', 'chenin-blanc': 'Chenin blanc', 'schoenburger': 'Schonburger',
                        'zweigeltrebe-blau': 'Zweigelt-Rebe', 'dornfelder': 'Dornfelder', 'cascade': 'Seibel 13053', 'verdelet': 'Seibel 9110', 'delaware': 'Delaware', 'concord': 'Concord', 'niagara': 'Niagara',
                        'muscat-bailey-a': 'Muscat Bailey A', 'koshu': 'Koshu'},
                       'Every grape of the rule book that has a page in the atlas. The book also names Japanese crossings such as Black Queen, Shokoshi, Shinano Riesling and Ryugan, which have no page yet.', [NG_PC]),
    'jp-hokkaido': ({'mueller-thurgau-weiss': 'Muller Thurgau', 'kerner': 'Kerner', 'bacchus-weiss': 'Bacchus', 'perle': 'Perle', 'gewuerztraminer': 'Gewurztraminer', 'riesling-weiss': 'Riesling', 'morio-muskat': 'Morio-Muscat',
                     'siegerrebe': 'Siegerrebe', 'irsai-oliver': 'Irsai Olivér', 'chardonnay-blanc': 'Chardonnay', 'sauvignon-blanc': 'Sauvignon Blanc', 'pinot-blanc': 'Pinot Blanc', 'pinot-gris': 'Pinot Gris',
                     'muscat-ottonel': 'Muscat (Muscat Ottonel)', 'auxerrois': 'Auxerrois', 'zweigeltrebe-blau': 'Zweigelt', 'blaufraenkisch': 'Lemberger', 'schiava-grossa': 'Trollinger', 'dornfelder': 'Dornfelder',
                     'pinot-noir': 'Pinot-Noir (Spätburgunder)', 'merlot-noir': 'Merlot', 'cabernet-sauvignon': 'Cabernet Sauvignon', 'cabernet-franc': 'Cabernet Franc', 'cabernet-cubin': 'Cabernet Cubin',
                     'cabernet-mitos': 'Cabernet Mitos', 'cabernet-dorsa': 'Cabernet Dorsa', 'acolon': 'Acolon', 'palas': 'Palas', 'niagara': 'Niagara', 'delaware': 'Delaware', 'new-york-muscat': 'New York Muscat',
                     'concord': 'Concord', 'verdelet': 'Seibel 9110', 'aurore': 'Seibel 5279', 'cascade': 'Seibel 13053', 'rondo': 'Rondo', 'regent': 'Regent'},
                    'Every grape of the rule book that has a page in the atlas. The book also names Muskateller, Portland, Campbell Early, wild vines and local crossings such as Kiyomi and Yamasachi.', [HK_PC]),
}

NEW = {
    'cn-xinjiang': {'name': 'Xinjiang', 'country': 'CN', 'geonames': (1529031, 'Yanqi'), 'xy': (86.57185, 42.06321), 'half': 0.4, 'level': 'Wine-growing area', 'status': 'none_found',
        'scheme': 'Autonomous region of China; its wine areas are described by the wine trade',
        'status_note': 'No checked source shows a protected wine name for Xinjiang as a whole. Two smaller areas, Turpan and Hoxud, applied for one in China. The result is not in the checked sources.',
        'sources': [XJ_W, XJ_G], 'grapes_why': 'No official grape list was found for Xinjiang.'},
    'in-nashik': {'name': 'Nashik', 'country': 'IN', 'geonames': (1261731, 'Nashik'), 'xy': (73.79096, 19.99727), 'half': 0.3, 'level': 'Geographical indication (India)', 'status': 'national_only',
        'scheme': 'Geographical indication, India (application 123)', 'status_note': '“Nashik Valley Wine” is a registered geographical indication of India since 4 August 2010.', 'body': 'National Horticulture Board and Nashik Valley Wine Producers Association (applicants)',
        'sources': [IN_GI], 'grapes_why': 'The public register page shows no grape list.'},
    'in-karnataka': {'name': 'Karnataka', 'country': 'IN', 'geonames': (6640022, 'Nandi Hills'), 'xy': (77.68278, 13.36833), 'half': 0.4, 'level': 'Wine-growing area', 'status': 'none_found',
        'scheme': 'State of India; the Karnataka Wine Board names its wine valleys', 'status_note': 'No checked source shows a protected wine name for Karnataka. The Karnataka Wine Board names three wine valleys: Nandi, Krishna and Hampi.', 'body': 'Karnataka Wine Board',
        'sources': [KA_V, KA_I], 'grapes_why': 'No official grape list was found for Karnataka.'},
}

A = {
    'jp-shan-li': {
        'history': ('Yamanashi is called the birthplace of Japanese wine. Hironori Yamada and Norihisa Takuma of Kofu made wine here around 1870, from mountain grapes and Koshu. In 1877, the first private winery of Japan opened in Katsunuma. Today the region has about 90 wineries, more than any other, and makes about 30% of the wine grown in Japan. In 2013 its name became the first protected wine name of the country.',
                    [(1870, 'Two men from Kofu start to make wine (around this year)'), (1877, 'The first private winery of Japan opens in Katsunuma'), (2013, 'Yamanashi becomes the first protected wine name of Japan (16 July)'), (2017, 'The rules are made stricter')], [YM_P, YM_T, KIRIN, NTA_G]),
        'year': (2013, 'Japan protected the name on 16 July 2013. The UK register followed in 2021.', [NTA_G]),
        'body': 'GI Yamanashi Management Commission',
        'land': ('Yamanashi lies west of Tokyo, at the foot of Mount Fuji. Most vineyards are on the floor and the slopes of the Kofu Basin.\n\nHigh mountains stand all around and hold back some of the rain and the typhoons. Days are hot, and nights and mornings are cool. Rain still falls in early summer and at harvest, so growers often train the vines on high roofs of leaves and cover the bunches with small paper hats.\n\nThe soils are deep and loose, over granite and andesite. On the slopes, water drains away well.', [YM_T, YM_D, KO_D]),
        'styles': {'rules': {'ageing': [RULE('Grapes', 'Only the 42 allowed grapes, all grown in Yamanashi, with at least a set level of sugar'), RULE('Making', 'Made, stored and bottled in Yamanashi'), RULE('Alcohol', 'At least 8.5% for dry wine and 4.5% for sweet wine'),
                                          RULE('Added sugar and acid', 'Allowed, within limits'), RULE('Check', 'A commission checks the quality and the label of every wine')],
                             'note': 'Read from the leaflet of the tax office in Tokyo. It does not print the exact sugar levels.'}, 'sources': [YM_T]},
        'list': [style('GI Yamanashi', 'Wine, dry or sweet, that has passed the check', None, STILL, 'Any of the 42 allowed grapes', [('koshu', 'Koshu'), ('muscat-bailey-a', 'Muscat Bailey A')])],
        'list_note': 'Read from the leaflet of the tax office in Tokyo.',
        'producers': (['Château Mercian', 'Fujiclair', 'Grace Wine', 'Iwasaki Jyozo', 'Lumière', 'Suntory Tomi no Oka Winery'], YM_D, 'A selection, not a ranking; each one is named in the source shown under it.'),
        'search': ['Yamanashi', 'GI Yamanashi', 'Katsunuma', 'Kofu', 'Koshu Valley'],
    },
    'jp-nagano-wine': {
        'history': ('People near Matsumoto already grew Koshu grapes in the Edo period. American vines came in 1879, and from 1890 many Concord vines were planted at Kikyogahara, in Shiojiri. The wine was sweet and simple. Goichi Hayashi began to grow Merlot there in 1951. In 1989, a Merlot from this plateau, made by Château Mercian, won a top medal abroad, and the place became famous.',
                    [(1879, 'An American vine is grown with success near Matsumoto'), (1890, 'Concord is planted on a larger scale at Kikyogahara'), (1951, 'Goichi Hayashi starts to grow Merlot'), (1989, 'A Merlot from Kikyogahara wins a top medal in Ljubljana'), (2021, 'Japan protects the wine name Nagano (30 June)')], [NG_PC, KIRIN]),
        'year': (2021, 'Japan protected the name for wine on 30 June 2021. The UK register followed on 20 December 2024.', [NG_PC, NTA_G]),
        'body': 'Nagano Appellation Control Committee',
        'land': ('Nagano is a land of mountains in the middle of Japan. The Japanese Alps stand around it, with peaks of 2,000 to 3,000 metres.\n\nThe vineyards lie in valleys, mostly above 500 metres. It is generally cool there, with warm days and cold nights. About 1,000 mm of rain falls in a year, which is little for Japan. Water runs off fast through soils of sand and pebbles.\n\nThe region has four wine valleys: Kikyogahara, Chikumagawa, Japan Alps and Tenryugawa.', [NG_PC]),
        'wine': ('Red wines are deep in colour, with firm tannin and moderate acidity. White wines show the scent of their grape clearly and have fresh, lively acidity. “Nagano Wine Premium” follows stricter rules. It has a rich scent and a long finish.', [NG_PC]),
        'styles': {'rules': {'ageing': [RULE('Grapes', 'Only the grapes on the list, all grown in Nagano'), RULE('Making', 'Made, stored and bottled in Nagano, with no added water'), RULE('Nagano Wine: sugar in the grapes', 'At least 17% for most European grapes, 16% for Koshu and Ryugan, 15% for Concord, Niagara and Delaware'),
                                          RULE('Nagano Wine Premium: sugar in the grapes', 'At least 19% for Merlot and Chardonnay, 18% for most other European grapes, 17% for Koshu'), RULE('Nagano Wine Premium: added acid', 'At most 2 g/L, and only to keep the wine stable'),
                                          RULE('Added sugar', 'Allowed within limits; the wine must then stay below 15% alcohol')],
                             'note': 'In a year of bad weather, each sugar level may be 1 point lower.'}, 'sources': [NG_PC]},
        'list': [style('Nagano Wine', 'Still or sparkling wine', None, STILL, 'Any grape on the list'), style('Nagano Wine Premium', 'Still wine under stricter rules', None, STILL, 'Any grape on the list, picked riper')],
        'list_note': 'Read from the rule book in the UK register.',
        'producers': (['Kusunoki Winery', 'Manns Wines Komoro Winery', 'Noranorah', 'St. Cousair', 'Villa d’Est'], NG_GO, 'A selection, not a ranking; each one is named in the source shown under it.'),
        'search': ['Nagano', 'GI Nagano', 'Kikyogahara', 'Shiojiri', 'Chikumagawa', 'Shinshu'],
    },
    'jp-hokkaido': {
        'history': ('American vines reached Sapporo in 1875, and a government winery followed in 1876. It worked with wild grapes and Concord, and closed in 1913. New trials with vines for cold places began around 1965. In 1983, apple farmers in Yoichi could no longer live from apples. Seven of them agreed to plant wine grapes instead. Domaine Takahiko, set up there in 2010, made Yoichi Pinot Noir famous.',
                    [(1876, 'The first winery is set up in Sapporo'), (1983, 'Seven apple farmers in Yoichi agree to plant wine grapes'), (2010, 'Domaine Takahiko is set up in Yoichi'), (2018, 'Japan protects the wine name Hokkaido (28 June)')], [HK_PC, HK_N]),
        'year': (2018, 'Japan protected the name for wine on 28 June 2018. The UK register followed on 8 March 2024.', [HK_PC, NTA_G]),
        'body': 'Management Commission for GI “Hokkaido”',
        'land': ('Hokkaido is the cold northern island of Japan. The main wine areas are Yoichi, Iwamizawa, Furano and Ikeda.\n\nIt is cooler and drier than the other wine regions of Japan, so vines suffer less from mould. The grapes keep a lot of acidity, even near sea level.\n\nWinters are hard. Where much snow falls, growers train the vines at a slant, so that the snow covers them and does not break them. In places with little snow, they bury the vines in the soil.', [HK_PC]),
        'wine': ('White wines are almost clear or pale yellow, with scents of flowers, green apple or orange, and rich acidity. Red wines are mostly light in colour, fruity or spicy, with clear acidity and mild tannin. Rosé wines are fruity and crisp. Dry and sweet wines are both light.', [HK_PC]),
        'styles': {'rules': {'ageing': [RULE('Grapes', 'Only the grapes on the list, all grown in Hokkaido'), RULE('Sugar in the grapes', 'At least 16% for European grapes, 13% for American grapes and 15% for hybrids; 1 point lower in a bad year'), RULE('Making', 'Made, stored and bottled in Hokkaido, as a rule without added water or alcohol'),
                                          RULE('Added sugar', 'No more than the sugar the grapes had themselves'), RULE('Added acid', 'Not allowed as a rule, because the grapes are fresh enough')],
                             'note': 'A commission tests each wine before it may use the name.'}, 'sources': [HK_PC]},
        'list': [style('Hokkaido white', 'White wine, dry or sweet', 'white', STILL, 'Any grape on the list'), style('Hokkaido red', 'Red wine', 'red', STILL, 'Any grape on the list'), style('Hokkaido rosé', 'Rosé wine, dry or sweet', 'rosé', STILL, 'Any grape on the list'), style('Hokkaido sparkling', 'Sparkling wine', None, SPARK, 'Any grape on the list')],
        'list_note': 'Read from the rule book in the UK register.',
        'producers': (['Domaine Atsushi Suzuki', 'Domaine Takahiko', 'Hirakawa Winery', 'Nobori Jozo Winery', 'OcciGabi Winery', 'Rita Farm & Winery', 'Yoichi Winery'], HK_Y, 'Wineries in the town of Yoichi; a selection, not a ranking. Each one is named in the source shown under it.'),
        'search': ['Hokkaido', 'GI Hokkaido', 'Yoichi', 'Furano'],
    },
    'cn-helanshan-dong-lu-pu-tao-jiu': {
        'history': ('Vines have grown in this part of China for about 2,000 years, but the wine region is young. In 1998, about 3,000 hectares of wine grapes were planted on poor, stony land between the mountain and the Yellow River. In 2011, a red wine from Helan Qingxue won a top trophy in London. That surprised the wine world, and many new wineries followed. Today about 40,000 hectares are planted or being prepared.',
                    [(1998, 'About 3,000 hectares of wine grapes are planted'), (2011, 'China protects the name (30 January)'), (2011, 'A wine from Helan Qingxue wins a top trophy in London'), (2013, 'Ningxia starts to rank its wineries, as Bordeaux does'), (2021, 'The EU adds the name to its register (1 March)')], [NX_D, NX_P, HL_PC]),
        'year': (2011, 'China protected the name on 30 January 2011 (AQSIQ Notice (2011) No. 14). The EU register followed on 1 March 2021.', [HL_PC]),
        'body': 'People’s Government of Ningxia Hui Autonomous Region (applicant)',
        'land': ('The vineyards lie in a long strip in the north of China, with Helan Mountain to the west and the Yellow River to the east. The mountain keeps out the desert storms.\n\nThe climate is dry and sunny. Only about 193 mm of rain falls in a year, so growers water the vines with river water. In late summer, days are 10–15 °C warmer than nights.\n\nThe soils are sandy, with gravel, and hold little plant food. Winters can fall below -20 °C, so growers bury the vines in autumn and dig them out in spring.', [HL_PC, NX_D]),
        'wine': ('White wines are almost clear to golden and taste fresh and balanced. Red wines are deep purple to deep ruby. They taste rich and round. The scent of the grape is clear and strong.', [HL_PC]),
        'styles': {'rules': {'ageing': [RULE('Grapes', 'Only the 22 grapes on the list, all grown in the area'), RULE('Sugar in the grapes', 'At least 190 g/L'), RULE('Alcohol, white wine', '11–14%'), RULE('Alcohol, red wine', '12–15%'),
                                          RULE('Ageing', 'White wine at least 6 months, red wine at least 18 months, below 18 °C'), RULE('Red wine', 'Fermented on the skins; the second, softening fermentation is required'), RULE('Making', 'Made and bottled inside the area')],
                             'note': 'Read from the English text in the EU register. In another part, the text gives “fresh” red wine a shorter time: 6 months to 2 years.'}, 'sources': [HL_PC]},
        'list': [style('Helan Mountain East white', 'Dry white wine', 'white', STILL, 'Ten white grapes on the list', [('chardonnay-blanc', 'Chardonnay'), ('welschriesling', 'Italian Riesling')]), style('Helan Mountain East red', 'Dry red wine', 'red', STILL, 'Twelve red grapes on the list', [('cabernet-sauvignon', 'Cabernet Sauvignon'), ('marselan', 'Marselan')])],
        'list_note': 'Read from the English text in the EU register.',
        'producers': (['Changyu Longyu Estate', 'Helan Qingxue', 'Lansai Winery', 'Silver Heights', 'Xige Estate'], NX_D, 'A selection, not a ranking; each one is named in the source shown under it.'),
        'search': ['Ningxia', 'Helan Mountain', 'Helan Mountain East', 'Helanshan', 'Yinchuan', '宁夏'],
    },
    'cn-xinjiang': {
        'history': ('Grapes have grown in Xinjiang for more than 2,000 years. The old Silk Road ran through it. Most of the grapes became raisins, and many still do. In 1959, a first modern winery was built in Turpan. Large vineyards for wine followed from 1997 on.',
                    [(1959, 'The first modern winery is built in Turpan'), (1964, 'A winery opens in the Ili Valley'), (1997, 'Large-scale wine growing begins'), (2010, 'Tiansai Vineyards is set up in the Yanqi Basin')], [XJ_W, XJ_T, XJ_D]),
        'land': ('Xinjiang is the far north-west of China, a land of deserts and high mountains. The Tianshan range cuts it in two.\n\nThere are four wine areas: the north foot of the Tianshan, which is the largest, the Ili Valley, the Yanqi Basin, and Turpan and Hami in the east.\n\nTurpan is one of the hottest and driest places in China, and part of it lies below sea level. Less than 16 mm of rain falls there in a year. Water comes from the mountains, through old tunnels called karez. Winters are bitterly cold.', [XJ_W, XJ_T, XJ_C]),
        'styles': {'rules': {'ageing': [], 'note': 'No wine rules for Xinjiang as a whole were found in the checked sources.'}, 'sources': [XJ_W]},
        'producers': (['Tiansai Vineyards'], XJ_D, 'The one winery with a full profile in the checked sources; not a ranking.'),
        'search': ['Xinjiang', 'Turpan', 'Yanqi', 'Yanqi Basin', 'Ili Valley', 'Manas', 'Tianshan', '新疆'],
    },
    'cn-shacheng-pu-tao-jiu': {
        'history': ('Huailai, the county around Shacheng, has grown grapes for more than 1,200 years. Its Longyan grapes once went to the emperor’s court. In 1978, experts chose it for a national wine project. The first dry white wine of China came from here in 1979, made from Longyan. In 1999, China and France set up a model vineyard. The first Marselan vines of China were planted here in 2001.',
                    [(1978, 'Experts choose Huailai for a national wine project'), (1979, 'Great Wall makes the first dry white wine of China'), (1999, 'China and France set up a model vineyard, now Domaine Franco-Chinois'), (2001, 'Marselan arrives in China'), (2002, 'China protects the name Shacheng (9 December)'), (2021, 'The EU adds the name to its register (1 March)')], [HB_W, LY_D, HB_S, SC_PC]),
        'year': (2002, 'China protected the name on 9 December 2002 (AQSIQ Notice (2002) No. 125). The EU register followed on 1 March 2021.', [SC_PC]),
        'body': 'People’s Government of Huailai County (applicant)',
        'land': ('Shacheng lies north-west of Beijing, in Hebei province. The vineyards fill a basin between two mountain ranges, where two rivers meet. They cover 26 towns in the counties of Huailai and Zhuolu.\n\nMost vines grow on flat land or gentle south slopes, about 700 metres high. The soil is slightly alkaline.\n\nSeptember and October are sunny, cool and dry, so the grapes ripen slowly. A large lake, the Guanting Reservoir, keeps the air moist. Winters are freezing, and growers bury the vines.', [SC_PC, HB_S]),
        'wine': ('White wines are almost clear to golden, fruity and fresh. Red wines are purple to ruby, with a rich body. Rosé wines are pink, soft and fruity.', [SC_PC]),
        'styles': {'rules': {'ageing': [RULE('Grapes', 'Only the grapes on the list'), RULE('Alcohol, white wine', 'At least 10%'), RULE('Alcohol, rosé wine', 'At least 8%'), RULE('Alcohol, red wine', 'At least 11%'), RULE('Area', '26 towns in Huailai and Zhuolu counties')],
                             'note': 'Read from the English text in the EU register.'}, 'sources': [SC_PC]},
        'list': [style('Shacheng white', 'White wine', 'white', STILL, 'Any white grape on the list, and Pinot Noir', [('longyan', 'Longan')]), style('Shacheng red', 'Red wine', 'red', STILL, 'Any red grape on the list', [('cabernet-sauvignon', 'Cabernet Sauvignon'), ('marselan', 'Marselen')]),
                 style('Shacheng rosé', 'Rosé wine', 'rosé', STILL, 'Cabernet Sauvignon, Merlot, Muscat, Longyan or Pinot Noir')],
        'list_note': 'Read from the English text in the EU register.',
        'producers': (['Amethyard', 'Canaan Winery', 'Chateau Sungod', 'Domaine Franco-Chinois', 'Martin Vineyard'], HB_S, 'A selection, not a ranking; each one is named in the source shown under it.'),
        'search': ['Shacheng', 'Hebei', 'Huailai', '河北', '怀来'],
    },
    'cn-huanren-bing-jiu': {
        'history': ('The first vineyards for ice wine were planted in Huanren only in 2001. The big wine company Changyu was one of the first to come. It built its own estate, Golden Icewine Valley, in 2006. China protected the name in the same year. Today a large share of the ice wine of the world comes from here, though few bottles reach the West.',
                    [(2001, 'The first vineyards for ice wine are planted'), (2006, 'Changyu builds the estate Golden Icewine Valley'), (2006, 'China protects the name (31 December)'), (2021, 'The EU adds the name to its register (1 March)')], [HR_D, HR_PC]),
        'year': (2006, 'China protected the name on 31 December 2006 (AQSIQ Notice (2006) No. 221). The EU register followed on 1 March 2021.', [HR_PC]),
        'body': 'People’s Government of Huanren Manchu Autonomous County (applicant)',
        'land': ('Huanren lies in Liaoning, in the cold north-east of China. The vines grow on gentle slopes around a lake, the Huanlong Lake.\n\nWinters are cold but not dry, and that is rare. Every year it gets cold enough, -8 °C, to freeze the grapes on the vine. The damp air keeps juice in the berries.\n\nThe soils are rich in plant food and minerals.', [HR_PC, HR_W]),
        'wine': ('The wine is golden and clear. It smells of honey, peach and apricot. It is full and mellow, with a good balance of sweet and sour, and a long finish.', [HR_PC]),
        'styles': {'rules': {'ageing': [RULE('Grape', 'Only Vidal'), RULE('Frost', 'The grapes freeze on the vine for more than 6 hours at -8 °C, then they are pressed'), RULE('Sugar in the juice', 'At least 36%'), RULE('Alcohol', '9–13%'), RULE('Sugar in the wine', 'At least 150 g/L'),
                                          RULE('Fermentation', 'Slow and cool, at 10–15 °C'), RULE('Making', 'Grown, pressed, made, bottled and stored inside the area')],
                             'note': 'Read from the English text in the EU register.'}, 'sources': [HR_PC]},
        'list': [style('Huanren Icewine', 'Sweet white wine from frozen grapes', 'white', STILL, 'Vidal', [('vidal-blanc', 'Vidal')])],
        'list_note': 'Read from the English text in the EU register.',
        'producers': (['Changyu Golden Icewine Valley'], HR_D, 'The winery with a full profile in the checked source; not a ranking.'),
        'search': ['Huanren', 'Huanren Ice Wine', 'Liaoning', '辽宁'],
    },
    'in-nashik': {
        'history': ('Grapes have grown around Nashik since the 1950s, mostly to eat. A co-operative made some wine from 1987. Rajeev Samant came home from California, planted wine grapes in 1996 and founded Sula Vineyards. The first Sula wines came out in 2000. Many others followed, and people now call Nashik the wine capital of India.',
                    [(1987, 'The co-operative Pimpane begins to make wine'), (1996, 'Rajeev Samant plants wine grapes'), (2000, 'The first Sula wines go on sale'), (2010, 'India protects the name Nashik Valley Wine (4 August)')], [NS_W, IN_D, IN_GI]),
        'year': (2010, 'India registered the name on 4 August 2010. The application dates from 22 April 2008.', [IN_GI]),
        'land': ('Nashik lies in the state of Maharashtra, about 180 km north-east of Mumbai. The land is hilly, 610–730 metres high, so it stays cooler.\n\nVines never sleep here, because there is no cold winter. Heavy monsoon rain falls in summer. Growers prune when the rain ends, between late August and early October. The grapes then grow through the dry, mild winter and are picked from late December on: first those for sparkling wine, then the whites, then the reds.', [NS_W, IN_D]),
        'styles': {'rules': {'ageing': [RULE('Grapes', 'At least 80% must come from the Nashik district')], 'note': 'As told by Wikipedia from the journal of the Indian register. The public register page itself does not print the rules.'}, 'sources': [NS_W, IN_GI]},
        'producers': (['Charosa Vineyards', 'Grover Zampa', 'Sula Vineyards', 'Vallonné Vineyards'], IN_D, 'A selection, not a ranking; each one is named in the source shown under it.'),
        'search': ['Nashik', 'Nasik', 'Nashik Valley', 'Nashik Valley Wine', 'Dindori', 'Maharashtra'],
    },
    'in-karnataka': {
        'history': ('Kanwal Grover, a businessman, fell in love with wine on trips to France. He set up vineyards in the Nandi Hills near Bengaluru in 1988, with help from Champagne. The first wines came out in 1996. In 2008, the state wrote its own wine policy, to help growers and wineries.',
                    [(1988, 'Grover starts its vineyards in the Nandi Hills'), (1996, 'The first Grover wines go on sale'), (2008, 'The state adopts a wine policy')], [IN_D, KA_T, KA_I]),
        'land': ('Karnataka is a large state in the south-west of India. The best-known vineyards lie in the Nandi Hills, about 920 metres high and an hour by car from Bengaluru. The height keeps them mild.\n\nFarther north, around Bijapur, the land is lower. The grapes get riper there, and the wines are fuller.\n\nThere is no cold winter, so the vines never sleep. Harvest runs from February to April.', [IN_D, KA_T, KA_I]),
        'styles': {'rules': {'ageing': [], 'note': 'No wine rules for Karnataka were found in the checked sources.'}, 'sources': [KA_I]},
        'producers': (['Grover Zampa Vineyards'], KA_T, 'The winery shown by the state tourist board; not a ranking.'),
        'search': ['Karnataka', 'Nandi Hills', 'Nandi Valley', 'Bangalore', 'Bengaluru'],
    },
}
YANTAI_NAMES = ['Yantai', 'Shandong', 'Penglai', '山东']
RENAME = [('koshu', 'Kōshū', 'Koshu')]
KNOWN_AS = {'koshu': ['Kōshū', 'Koshu'], 'muscat-bailey-a': ['MBA', 'Muscat Bailey'], 'kerner': ['Kerner'], 'longyan': ['Dragon Eyes', 'Ryugan', '龙眼'], 'beichun': ['Bei Chun', '北醇'], 'welschriesling': ['Graševina', 'Olaszrizling', 'Italian Riesling', 'Laški Rizling'], 'delaware': ['Delaware'], 'marselan': ['Marselan'], 'manseng-petit-blanc': ['Petit Manseng']}


def latin():
    """Show Japanese names in Latin letters first, with the Japanese name beside them."""
    regs, lab, s, ix = load('data/web/regions.json'), load('data/web/borders/labels.json'), load('data/web/search.json'), load('data/regions/index.json')
    for rid, (local, en) in LATIN.items():
        d = load(f'data/regions/{rid}.json')
        d['name'] = {'local': local, 'translit': en, **({'alt': a} if (a := [n for n in d['name'].get('alt') or [] if n != en]) else {})}
        save(f'data/regions/{rid}.json', d, 1)
        next(r for r in regs if r['id'] == rid).update(local=local, tr=en)
        next(r for r in ix if r['id'] == rid).update(name=local, translit=en)
        for f in lab['features']:
            if f['properties']['id'] == rid:
                f['properties']['n'] = en
        next(e for e in s if e['k'] == 'region' and e['id'] == rid).update(t=en, s=f'PGI · {COUNTRY[rid[:2]]} · {local}')
    save('data/web/regions.json', regs)
    save('data/web/borders/labels.json', lab)
    save('data/web/search.json', s)
    (ROOT / 'data/regions/index.json').write_text(json.dumps(ix, ensure_ascii=False, indent=0))


def countryCase(c):
    """'UNITED STATES OF AMERICA' -> 'United States of America'"""
    return c.title().replace(' Of ', ' of ').replace(' And ', ' and ').replace(' The ', ' the ')


def new_grape(gid, x):
    """A page for a grape the vine catalogue lists and the atlas did not have."""
    src = {**S(f"https://www.vivc.de/index.php?r=passport%2Fview&id={x['vivc']}", f"VIVC passport {x['vivc']} — {x['prime']}", 'Vitis International Variety Catalogue (VIVC), JKI Geilweilerhof'), 'tier': 'scholarly'}
    p = ROOT / f'data/grapes/{gid}.json'
    old = load(f'data/grapes/{gid}.json')['regions'] if p.exists() else []
    save(f'data/grapes/{gid}.json', {
        'id': gid, 'prime_name': x['prime'], 'display_name': x['name'], 'vivc': x['vivc'], 'berry_colour': x['colour'], 'utilization': x.get('use'), 'species': x['species'], 'species_class': x['cls'], 'piwi': None,
        'synonyms': [{'name': n, 'source': 'vivc', 'search': True, 'curated_note': 'uncurated VIVC synonym'} for n in x['syn']],
        'origin': {'country': x['country'], 'parents': x.get('parents', []), 'pedigree_confirmed_by_markers': x.get('confirmed'), 'pedigree_as_given': x.get('pedigree'), 'breeder': x.get('breeder'), 'year_crossed': x.get('year'), 'sources': [src]},
        'identity_sources': [src], 'regions': old, 'inclusion': {'reasons': ['named in a wine rule book or by a wine body (batch 14)']},
        'completeness': {'phase': 'index', 'expert_reviewed': False, 'missing': ['synonym curation', 'viticulture', 'area_by_country']}}, 1)
    ix = load('data/grapes/index.json')
    put(ix, {'id': gid, 'prime': x['prime'], 'name': x['name'], 'vivc': x['vivc'], 'colour': x['colour'], 'origin': x['country'], 'species': x['cls'], 'syn': x['syn'], 'n_regions': 0})
    raw = (ROOT / 'data/grapes/index.json').read_text()
    (ROOT / 'data/grapes/index.json').write_text(json.dumps(ix, ensure_ascii=False, indent=0) if raw.startswith('[\n{\n') else json.dumps(ix, ensure_ascii=False, separators=(',', ':')) if raw.startswith('[{"id":"') else json.dumps(ix, ensure_ascii=False))
    w = load('data/web/grapes.json')
    w[gid] = [x['name'], x['colour'], len(old)]
    save('data/web/grapes.json', dict(sorted(w.items())))
    s = load('data/web/search.json')
    put(s, {'k': 'grape', 'id': gid, 't': x['name'], 's': f"grape · {x['colour']} · {countryCase(x['country'])}", 'n': sorted({norm(n) for n in [x['name'], *x['syn']]}), 'w': 0})
    save('data/web/search.json', s)


def link_grapes(rid, names):
    """Link the names a summary sheet prints to grapes that now have a page."""
    d = load(f'data/regions/{rid}.json')
    g, done = d['grapes'], set(names.values())
    g['permitted'] += [k for k in names if k not in g['permitted']]
    g['spec_names'].update(names)
    g['unresolved'] = [u for u in g['unresolved'] if u['name'] not in done]
    for i in d['gaps']['items']:
        if i['what'] == 'Grape names not linked to a variety':
            i['names'] = [n for n in i['names'] if n not in done]
    save(f'data/regions/{rid}.json', d, 1)
    b13.b8.grape_indexes(rid, names)


def huanren():
    """The summary sheet says Vidal, the ice wine grape. An older step had linked the word to Merlot, which has a synonym “Vidal”."""
    rid = 'cn-huanren-bing-jiu'
    d = load(f'data/regions/{rid}.json')
    d['grapes'].update(permitted=['vidal-blanc'], spec_names={'vidal-blanc': 'Vidal'})
    save(f'data/regions/{rid}.json', d, 1)
    m = load('data/grapes/merlot-noir.json')
    m['regions'] = [r for r in m['regions'] if r != rid]
    save('data/grapes/merlot-noir.json', m, 1)
    web, fam, fac = load('data/web/grapes.json'), load('data/web/families.json'), load('data/web/facets.json')
    web['merlot-noir'][2] = len(m['regions'])
    for f in fam['families']:
        for x in f['members']:
            if x['id'] == 'merlot-noir':
                x['regions'] = [r for r in x['regions'] if r != rid]
    fac[rid].update(g=['vidal-blanc'], sk=['white'])
    save('data/web/grapes.json', web)
    save('data/web/families.json', fam)
    save('data/web/facets.json', fac)
    b13.b8.grape_indexes(rid, {'vidal-blanc': 'Vidal'})


def grape_list(rid, names, note, src):
    names = {g: n for g, n in names.items()}
    for g in names:
        assert (ROOT / f'data/grapes/{g}.json').exists(), g
    d = load(f'data/regions/{rid}.json')
    d['grapes'] = {'permitted': sorted(names), 'unresolved': [], 'spec_names': names, 'sources': src, 'note': note}
    d['gaps']['items'] = [i for i in d['gaps']['items'] if i['what'] != 'Grape varieties']
    save(f'data/regions/{rid}.json', d, 1)
    fac, gr = load('data/web/facets.json'), load('data/web/grapes.json')
    fac[rid].setdefault('g', [])
    skin = {'noir': 'black', 'blanc': 'white', 'rose': 'grey/pink', 'rouge': 'black', 'gris': 'grey/pink'}
    fac[rid]['sk'] = sorted({skin[gr[g][1]] for g in names if gr[g][1] in skin})
    save('data/web/facets.json', fac)
    b13.b8.grape_indexes(rid, names)


if __name__ == '__main__':
    latin()
    for gid, x in NEW_GRAPES.items():
        new_grape(gid, x)
    for rid, x in LINK.items():
        link_grapes(rid, x)
    huanren()
    b13.place('cn-helanshan-dong-lu-pu-tao-jiu', 1797693, 'Qingtongxia', (106.01, 37.89667), 0.3)
    for rid, x in NEW.items():
        b13.new_area(rid, x)
    for rid, x in LISTS.items():
        grape_list(rid, *x)
    for rid, x in A.items():
        b13.area(rid, x)
    b13.A, b13.RENAME, b13.KNOWN_AS = A, RENAME, KNOWN_AS
    b13.plain_names()
    b13.place('cn-xinjiang', 1529031, 'Yanqi', (86.57185, 42.06321), 0.4)
    b13.names()
    s = load('data/web/search.json')
    e = next(e for e in s if e['id'] == 'cn-yantai-pu-tao-jiu')
    e['n'] += [k for k in (norm(n) for n in YANTAI_NAMES) if k not in e['n']]
    save('data/web/search.json', s)
    print(len(A), 'regions,', len(NEW), 'of them new')
