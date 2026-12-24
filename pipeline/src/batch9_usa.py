"""Batch 9 (United States, 22 Dec 2026): AVA facts read from the Federal Register rulings, 27 CFR parts 4 and 9 and the wine bodies.

An AVA (American Viticultural Area) fixes only a boundary, so there is no grape list, yield or ageing rule to load. What the
law does say about labels goes in the Expert rules; the land and history come from the ruling that set each AVA up.
The start dates copied from the UC Davis dataset were wrong for several AVAs (publication, approval or amendment dates);
they are set here from the "effective" line of each ruling. Safe to run again: every value is set, not appended.
"""
if __name__ == '__main__':  # before the imports: these need packages the check may not have
    from published import base_step
    base_step(__file__)
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
ACC = '2026-12-22'
S = lambda url, title, pub, tier='official': {'url': url, 'title': title, 'publisher': pub, 'accessed': ACC, 'tier': tier}
FR = lambda day, cite, td: S(f'https://www.govinfo.gov/content/pkg/FR-{day}/pdf/FR-{day}.pdf', f'{td}, {cite}', 'Federal Register (US Government Publishing Office, govinfo.gov)')
CFR4 = lambda n, name: S(f'https://www.govinfo.gov/content/pkg/CFR-2025-title27-vol1/xml/CFR-2025-title27-vol1-sec4-{n}.xml', f'27 CFR § 4.{n} {name}', 'TTB, Code of Federal Regulations (govinfo.gov)')
LAW = [CFR4(23, 'Varietal (grape type) labeling'), CFR4(25, 'Appellations of origin'), CFR4(26, 'Estate bottled'), CFR4(27, 'Vintage wine')]
RULE = lambda term, rule: {'term': term, 'rule': rule}


def load(p):
    return json.loads((ROOT / p).read_text())


def label_rules(name, where):
    return [RULE(f'“{name}” on the label', f'At least 85% of the wine must come from grapes grown inside the AVA, and it must be fully finished in {where} (27 CFR 4.25).'),
            RULE('A grape name', 'At least 75% of the wine must be that grape, and all of that 75% must be grown in the AVA (27 CFR 4.23).'),
            RULE('A vintage year', 'With an AVA name, at least 95% of the wine must be from that harvest (27 CFR 4.27).'),
            RULE('“Estate bottled”', 'The winery must be in the AVA, grow all the grapes there on land it owns or controls, and make and bottle the wine without it leaving the winery (27 CFR 4.26).')]


SVV = lambda path, title: S(f'https://sonomavalleywine.com/{path}/', title, 'Sonoma Valley Vintners & Growers Alliance')
PASO = lambda path, title: S(f'https://pasowine.com/paso-robles/{path}/', title, 'Paso Robles Wine Country Alliance')
OWB = lambda path, title: S(f'https://www.oregonwine.org/discover/{path}/', title, 'Oregon Wine Board')
WSW = lambda path, title: S(f'https://www.washingtonwine.org/resource/{path}/', title, 'Washington State Wine Commission')
WWV = lambda path, title: S(f'https://www.wallawallawine.com/{path}/', title, 'Walla Walla Valley Wine Alliance')
NYS = S('https://newyorkwines.org/wp-content/uploads/2023/08/NYW-One-Sheet-Fingerlakes-M3-HR.pdf', 'Finger Lakes one-sheet', 'New York Wine & Grape Foundation')
NYL = S('https://newyorkwines.org/wp-content/uploads/2023/08/NYW-One-Sheet-Long-Island-M3-HR.pdf', 'Long Island one-sheet', 'New York Wine & Grape Foundation')
THC = lambda path, title: S(f'https://texashillcountrywineries.org/pages/{path}', title, 'Texas Hill Country Wineries')
R = {
    # ---- chunk 1 ----
    'us-sonoma-valley': {
        'name': 'Sonoma Valley', 'where': 'California',
        'effective': (1982, '4 January 1982', 'T.D. ATF-96, published 4 December 1981'), 'fr': [FR('1981-12-04', '46 FR 59237', 'T.D. ATF-96, Sonoma Valley viticultural area')],
        'history': ('The first vines went in around 1825 at the Mission San Francisco de Solano in Sonoma, the last and northernmost of the California missions. General Vallejo enlarged the vineyard from 1834. The first big plantings of European wine grapes followed in the 1850s, and by 1900 the valley had about 4,000 acres (1,600 ha) of vines. It became an official wine area in 1982.',
                    [(1825, 'First grapes at the Sonoma mission'), (1834, 'General Vallejo enlarges the vineyard'), (1982, 'Sonoma Valley becomes an AVA')], [SVV('history', 'History')]),
        'land': 'Summary, in our own words, of the federal ruling that set up the AVA.\n\nThe valley lies between the Sonoma Mountains in the west and the Mayacamas Mountains in the east. The Sonoma Mountains keep out much of the fog that comes in past Petaluma. San Pablo Bay, at the southern end, keeps temperatures mild. The valley gets less rain than the land north of Santa Rosa.',
        'extra': [RULE('“Sonoma County”', 'State law also asks for “Sonoma County” on the label of wine from any AVA inside the county, in type at least 2 mm high. It has applied since 1 January 2011, with three years to adapt (Sonoma County Vintners).')],
        'extra_src': [S('https://sonomawine.com/decoding-a-sonoma-county-wine-label/', 'Decoding a Sonoma County wine label', 'Sonoma County Vintners')],
        'note': 'The AVA law sets no grape list, yield or ageing time. Sonoma County is not itself an AVA; Sonoma Valley is one of the AVAs within it.',
        'search': ['sonoma'],
    },
    'us-paso-robles': {
        'name': 'Paso Robles', 'where': 'California',
        'effective': (1983, '3 November 1983', 'T.D. ATF-148, published 4 October 1983; enlarged in 1996 and 2009'), 'fr': [FR('1983-10-04', '48 FR 45239', 'T.D. ATF-148, Paso Robles viticultural area')],
        'history': ('Grapes came with Mission San Miguel at the end of the 18th century. Andrew York started a winery in 1882 and planted some of the area’s first Zinfandel. In the 1920s the Polish pianist Ignace Paderewski planted Petite Sirah and Zinfandel here. Large plantings of Cabernet Sauvignon followed from the late 1960s. The AVA dates from 1983 and has been enlarged twice since.',
                    [(1882, 'Andrew York’s winery, with early Zinfandel'), (1983, 'Paso Robles becomes an AVA'), (2014, 'Eleven smaller AVAs are approved inside it')], [PASO('region-history', 'Region History'), PASO('ava', 'AVA')]),
        'land': 'Summary, in our own words, of the federal ruling that set up the AVA.\n\nThe Santa Lucia Mountains shut out the sea fog, so summer days are hot. Nights are cool: the temperature drops by 40 to 50 °F (22 to 28 °C). Rain is 10 to 25 inches (250 to 640 mm) a year. The growing season is warm, at 3,001 to 3,500 degree days (°F, Region III). Most of the land lies 600 to 1,000 feet (180 to 300 m) above the sea.',
        'extra': [RULE('A smaller AVA on the label', 'State law (AB 87, 2007) also asks for “Paso Robles” on wine from any of the smaller AVAs inside it (Paso Robles Wine Country Alliance).')],
        'extra_src': [PASO('region-history', 'Region History')],
        'note': 'The AVA law sets no grape list, yield or ageing time.',
        'search': ['paso'],
    },
    'us-willamette-valley': {
        'name': 'Willamette Valley', 'where': 'Oregon',
        'effective': (1984, '3 January 1984', 'T.D. ATF-162, published 1 December 1983; boundary changed in 2016'), 'fr': [FR('1983-12-01', '48 FR 54220', 'T.D. ATF-162, Willamette Valley viticultural area')],
        'history': ('In February 1965 David Lett planted the valley’s first Pinot noir, against the advice of the time. Charles Coury was another early believer. By 1983 the valley had 27 wineries and about 2,000 acres (800 ha) of vines. David Adelsheim asked for the official wine area, which began in January 1984.',
                    [(1965, 'David Lett plants Pinot noir'), (1984, 'Willamette Valley becomes an AVA')], [OWB('oregon-wine-varieties', 'Oregon Wine Varieties')]),
        'land': 'Summary, in our own words, of the federal ruling that set up the AVA.\n\nThe valley runs from the Columbia River in the north to the Calapooya Mountains in the south, between the Coast Range and the Cascades. The AVA covered 5,200 square miles (13,500 km²) when it began. Vines grow on land up to 1,000 feet (300 m). The climate is mild: on average about 40 °F (4 °C) in winter and 68 °F (20 °C) in summer, with some 40 inches (1,000 mm) of rain. Soils are silty loams and clay loams.',
        'note': 'The AVA law sets no grape list, yield or ageing time. State wine laws may add to the federal rules; they have not been loaded here.',
        'search': ['willamette'],
    },
    # ---- chunk 2 ----
    'us-columbia-valley': {
        'name': 'Columbia Valley', 'where': 'Washington or Oregon',
        'effective': (1984, '13 December 1984', 'T.D. ATF-190, published 13 November 1984; boundary changed later, last in 2016'), 'fr': [FR('1984-11-13', '49 FR 44895', 'T.D. ATF-190, Columbia Valley viticultural area')],
        'history': ('The valley is named after its river, and the river after the ship of Captain Robert Gray, the first to sail up it, in 1792. The oldest European wine grapes noted in the federal ruling were planted in 1871 near Union Gap. The wine area was requested by Walter Clore, a Washington grape scientist working for Chateau Ste. Michelle, and by William Blosser of Sokol Blosser in Oregon. It began in December 1984.',
                    [(1871, 'European wine grapes planted near Union Gap'), (1984, 'Columbia Valley becomes an AVA')], [WSW('columbia-valley-ava', 'Columbia Valley AVA')]),
        'land': 'Summary, in our own words, of the federal ruling that set up the AVA.\n\nThis is a very large, dry basin of about 18,000 square miles (46,600 km²) when the AVA began, mostly in Washington with a part in Oregon. It has more than 150 days without frost, more than 2,000 degree days (°F), and 15 inches (380 mm) of rain a year or less. Because it is so dry, most vineyards are irrigated.',
        'note': 'The AVA law sets no grape list, yield or ageing time. The area lies in two States, so the wine may be finished in either. State wine laws may add to the federal rules; they have not been loaded here.',
    },
    'us-walla-walla-valley': {
        'name': 'Walla Walla Valley', 'where': 'Washington or Oregon',
        'effective': (1984, '7 March 1984', 'T.D. ATF-165, published 6 February 1984; enlarged in 2001'), 'fr': [FR('1984-02-06', '49 FR 4374', 'T.D. ATF-165, Walla Walla Valley viticultural area'), FR('2001-02-26', '66 FR 11542', 'T.D. ATF-441, Walla Walla Valley expansion')],
        'history': ('Italian immigrants planted the first wine grapes in the 1850s. Prohibition ended winemaking here. In 1974 Gary Figgins began planting again, and in 1977 his Leonetti Cellar became the first commercial winery. The wine area followed in 1984. From about 20 wineries in 1998 the valley passed 100 in 2010.',
                    [(1977, 'Leonetti Cellar, the first commercial winery'), (1984, 'Walla Walla Valley becomes an AVA'), (2015, 'The Rocks District of Milton-Freewater is approved inside it')], [WWV('wine-region/about-the-ava', 'About the Appellation and Valley')]),
        'land': 'Summary, in our own words, of the federal ruling that set up the AVA.\n\nThe valley lies at the foot of the Blue Mountains, partly in Washington and partly in Oregon. The growing season is 190 to 220 days long, and about 12.5 inches (320 mm) of rain falls in a year. The soils are mostly loess, a fine dust laid down by the wind.',
        'note': 'The AVA law sets no grape list, yield or ageing time. The area lies in two States, so the wine may be finished in either. State wine laws may add to the federal rules; they have not been loaded here.',
        'search': ['walla walla'],
    },
    'us-finger-lakes': {
        'name': 'Finger Lakes', 'where': 'New York',
        'effective': (1982, '1 October 1982', 'T.D. ATF-113, published 1 September 1982'), 'fr': [FR('1982-09-01', '47 FR 38516', 'T.D. ATF-113, Finger Lakes viticultural area')],
        'history': ('Vines were planted at Hammondsport on Keuka Lake in 1829. In 1936 the Frenchman Charles Fournier brought in hybrids, crosses of French and American vines that could stand the cold. In 1953 Dr Konstantin Frank, a Ukrainian winemaker, showed that European grapes could grow here too. In the 1960s and 1970s the Rieslings began to win attention abroad.',
                    [(1829, 'First vines at Hammondsport'), (1953, 'Dr Konstantin Frank begins with European grapes'), (1982, 'Finger Lakes becomes an AVA')], [NYS]),
        'land': 'Summary, in our own words, of the federal ruling that set up the AVA.\n\nEleven long, narrow lakes in western New York give the area its name. The deep water warms and cools slowly. This “lake effect” protects the vines on the slopes from sudden cold and stretches the growing season. The AVA covers a little under 4,000 square miles (10,400 km²).',
        'note': 'The AVA law sets no grape list, yield or ageing time. State wine laws may add to the federal rules; they have not been loaded here.',
        'search': ['finger lakes new york'],
    },
    # ---- chunk 3 ----
    'us-texas-hill-country': {
        'name': 'Texas Hill Country', 'where': 'Texas',
        'effective': (1991, '30 December 1991', 'T.D. ATF-318, published 29 November 1991; changed in 1993'), 'fr': [FR('1991-11-29', '56 FR 60920', 'T.D. ATF-318, Texas Hill Country viticultural area')],
        'history': ('People have grown grapes and made wine here on a small scale for about 150 years, but European wine grapes only since the mid-1970s. When the wine area began in 1991 it had 10 wineries and 37 vineyards. Today it has more than 100 wineries. Two smaller areas inside it are older: Bell Mountain (1986) and Fredericksburg (1988).',
                    [(1986, 'Bell Mountain becomes an AVA, the first in Texas'), (1991, 'Texas Hill Country becomes an AVA')], [THC('about-texas-wine', 'About Texas wine')]),
        'land': 'Summary, in our own words, of the federal ruling that set up the AVA.\n\nThe area takes in the eastern two-thirds of the Edwards Plateau, about 15,000 square miles (39,000 km²) west of Austin and San Antonio. A line of hills, the Balcones Fault, marks its edge. The land rises from about 650 to 2,550 feet (200 to 780 m). The rocks are limestone, sandstone and granite, under chalky sandy and clay loams. Rain is 24 to 28 inches (610 to 710 mm) a year.',
        'note': 'The AVA law sets no grape list, yield or ageing time. State wine laws may add to the federal rules; they have not been loaded here.',
        'producers': ([('Becker Vineyards', 'https://www.beckervineyards.com/'), ('Bending Branch Winery', 'https://www.bendingbranchwinery.com/'), ('Duchman Family Winery', 'https://duchmanwinery.com/'), ('Pedernales Cellars', 'https://www.pedernalescellars.com/'), ('Perissos Vineyard and Winery', 'https://www.perissosvineyards.com/')], THC('winery-listing-page', 'Winery listing')),
        'search': ['texas'],
    },
    'us-monticello': {
        'name': 'Monticello', 'where': 'Virginia',
        'effective': (1984, '22 February 1984', 'T.D. ATF-164, published 23 January 1984; enlarged on 14 January 2019'), 'fr': [FR('1984-01-23', '49 FR 2757', 'T.D. ATF-164, Monticello viticultural area'), S('https://www.govinfo.gov/content/pkg/FR-2018-12-14/pdf/2018-27125.pdf', 'T.D. TTB-154, Expansion of the Monticello viticultural area, 83 FR 64272', 'Federal Register (US Government Publishing Office, govinfo.gov)')],
        'history': ('The area is named after Monticello, the home of President Thomas Jefferson, who planted wine grapes there. Between 1873 and 1920 the Monticello Wine Company of Charlottesville won medals in Europe. The modern wine area dates from 1984. The local wine trail calls it the “Birthplace of American Wine”.',
                    [(1873, 'The Monticello Wine Company’s medal years begin'), (1984, 'Monticello becomes an AVA'), (2019, 'The AVA is enlarged into Fluvanna County')], [S('https://monticellowinetrail.com/', 'Monticello Wine Trail', 'Monticello Wine Trail')]),
        'land': 'Summary, in our own words, of the federal rulings on the AVA.\n\nMonticello lies around Charlottesville, on the eastern side of the Blue Ridge Mountains, in Albemarle, Greene, Nelson, Orange and Fluvanna counties. It covers about 1,320 square miles (3,400 km²). The season lasts 190 to 200 days, and some 42 inches (1,080 mm) of rain falls in a year. Soils are silty loams, known locally as Nason, Manteo, Tatum and Louisburg.',
        'note': 'The AVA law sets no grape list, yield or ageing time. State wine laws may add to the federal rules; they have not been loaded here.',
        'producers': ([('Barboursville Vineyards', 'https://www.bbvwine.com/'), ('Hark Vineyards', 'https://www.harkvineyards.com/'), ('Pollak Vineyards', 'https://pollakvineyards.com/'), ('Valley Road Vineyards', 'https://valleyroadwines.com/')], S('https://monticellowinetrail.com/members', 'Members', 'Monticello Wine Trail')),
        'search': ['monticello virginia', 'virginia'],
    },
    'us-long-island': {
        'name': 'Long Island', 'where': 'New York',
        'effective': (2001, '16 July 2001', 'T.D. ATF-453, published 15 May 2001'), 'fr': [FR('2001-05-15', '66 FR 26789', 'T.D. ATF-453, Long Island viticultural area')],
        'history': ('Moses Fournier, a French immigrant, brought wine grapes to eastern Long Island in the 18th century. The modern story begins with Louisa and Alex Hargrave. In 1972 they bought a potato farm on the North Fork, and planted 17 acres (7 ha) of Cabernet Sauvignon, Pinot Noir and Sauvignon Blanc. In 1979 the South Fork followed. The whole island became a wine area in 2001.',
                    [(1973, 'First vineyard on the North Fork'), (1979, 'First European grapes on the South Fork'), (2001, 'Long Island becomes an AVA')], [NYL]),
        'land': 'Summary, in our own words, of the federal ruling that set up the AVA.\n\nThe AVA covers Nassau and Suffolk counties, 1,170 square miles (3,030 km²) of island surrounded by salt water. Ice-age glaciers left sandy, well-drained loam. The sea keeps the climate mild, with about 204 days without frost and 42 inches (1,070 mm) of rain a year.',
        'note': 'The AVA law sets no grape list, yield or ageing time. State wine laws may add to the federal rules; they have not been loaded here.',
        'producers': ([('Channing Daughters Winery', 'https://www.channingdaughters.com/'), ('Lenz Winery', 'https://lenzwine.com/'), ('Paumanok Vineyards', 'https://www.paumanok.com/'), ('Wölffer Estate Vineyard', 'https://www.wolffer.com/')], S('https://liwines.com/visit/', 'Visit: member wineries', 'Long Island Wine Country')),
        'search': ['long island new york'],
    },
}
# names people search for that VIVC files as synonyms of another prime name
KNOWN_AS = {'primitivo': ['Zinfandel'], 'durif': ['Petite Sirah'], 'cynthiana': ['Norton']}


def apply(rid, x):
    p = f'data/regions/{rid}.json'
    d = load(p)
    cl = d['classification']
    y, day, td = x['effective']
    cl['year_created'] = {'value': y, 'unit': 'year', 'sources': x['fr'], 'note': f'The AVA took effect on {day} ({td}).'}
    text, dates, src = x['history']
    d['history'] = {'text': text, 'key_dates': [{'year': a, 'event': b} for a, b in dates], 'sources': x['fr'] + src}
    d['official_texts']['link'] = {'text': x['land'], 'lang': 'en', 'machine_translated': False, 'sources': x['fr']}
    st = d.get('styles') or {}
    d['styles'] = {**st, 'rules': {'ageing': label_rules(x['name'], x['where']) + x.get('extra', []), 'note': x['note']}, 'sources': LAW + x.get('extra_src', [])}
    d['completeness']['missing'] = ['sommelier layer', 'soil units from an official soil map']
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1))
    if x.get('producers'):
        lst, src = x['producers']
        rec = {'id': rid, 'producers': {'list': [{'name': n, 'website': u, 'photo': None, 'source': {k: src[k] for k in ('url', 'title', 'publisher', 'accessed')}} for n, u in lst],
               'selection_note': 'A selection of member wineries, not a ranking; each one is named on the official source shown under it.', 'note': None}}
        (ROOT / f'data/wines/{rid}.json').write_text(json.dumps(rec, ensure_ascii=False, separators=(',', ':')))
        ix = load('data/web/wines.json')
        ix[rid] = {'s': 0, 'p': len(lst)}
        (ROOT / 'data/web/wines.json').write_text(json.dumps(dict(sorted(ix.items())), ensure_ascii=False, separators=(',', ':')))


def search_names():
    """Region short names and well-known grape names, so that the name people type comes first."""
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, x in R.items():
        e = by['region', rid]
        e['n'] += [n for n in x.get('search', []) if n not in e['n']]
    for gid, names in KNOWN_AS.items():
        by['grape', gid]['a'] = names
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')))


if __name__ == '__main__':
    for rid, x in R.items():
        apply(rid, x)
    search_names()
    print(len(R), 'regions')
