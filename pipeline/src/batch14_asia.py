"""Batch 14 (Asia, 22 Dec 2026): Japan, China and India, from the rule books, the tax agency, the wine bodies and the wineries.

It uses the helpers of batch 13 (new_area, area, put). NEW holds areas that had no page yet: one approximate point each, no outline.
Run after batch13_england_canada and before build_curated. Safe to run again: every value is set, not appended.
"""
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

b13.LIKE.update({'CN': ('cn-shacheng-pu-tao-jiu', 'China'), 'IN': ('cn-shacheng-pu-tao-jiu', 'India')})

# names as the registers and the wine bodies write them in Latin letters
LATIN = {'jp-shan-li': ('山梨', 'Yamanashi'), 'jp-nagano-wine': ('長野', 'Nagano'), 'jp-osaka': ('大阪', 'Osaka'), 'jp-shan-xing': ('山形', 'Yamagata')}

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

NEW = {}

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
}
RENAME = [('koshu', 'Kōshū', 'Koshu')]
KNOWN_AS = {'koshu': ['Kōshū', 'Koshu'], 'muscat-bailey-a': ['MBA', 'Muscat Bailey'], 'kerner': ['Kerner']}


def latin():
    """Show Japanese names in Latin letters first, with the Japanese name beside them."""
    regs, lab, s, ix = load('data/web/regions.json'), load('data/web/borders/labels.json'), load('data/web/search.json'), load('data/regions/index.json')
    for rid, (local, en) in LATIN.items():
        d = load(f'data/regions/{rid}.json')
        d['name'] = {'local': local, 'translit': en, **({'alt': a} if (a := [n for n in d['name'].get('alt') or [] if n != en]) else {})}
        save(f'data/regions/{rid}.json', d, 1)
        next(r for r in regs if r['id'] == rid).update(local=local, tr=en)
        next(r for r in ix if r['id'] == rid).update(name=local, translit=en)
        next(f for f in lab['features'] if f['properties']['id'] == rid)['properties']['n'] = en
        next(e for e in s if e['k'] == 'region' and e['id'] == rid).update(t=en, s=f'PGI · Japan · {local}')
    save('data/web/regions.json', regs)
    save('data/web/borders/labels.json', lab)
    save('data/web/search.json', s)
    (ROOT / 'data/regions/index.json').write_text(json.dumps(ix, ensure_ascii=False, indent=0))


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
    for rid, x in NEW.items():
        b13.new_area(rid, x)
    for rid, x in LISTS.items():
        grape_list(rid, *x)
    for rid, x in A.items():
        b13.area(rid, x)
    b13.A, b13.RENAME, b13.KNOWN_AS = A, RENAME, KNOWN_AS
    b13.plain_names()
    b13.names()
    print(len(A), 'regions,', len(NEW), 'of them new')
