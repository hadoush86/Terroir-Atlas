"""Tier 3-3 (23 Dec 2026): nine wine areas of Spain, from Somontano to La Mancha. Also moves the map marker of Marino in Italy.

Run after t3_italy.py and before build_curated.py. Safe to run again: every value is set, not appended.
The official documents are the Spanish single documents in the EU register (about 2011 to 2014). Newer changes are in the register
for seven of the nine; they were not read, and the pages say so.
"""
import json

import batch8_portugal_greece as b8
import batch15_france_italy as b15
import t3_france as f3
import t2_west as w2
from batch9_usa import S, RULE

b8.LANG.update({'es': 'Spanish'})
WK, FWS = f3.WK, w2.FWS
EA = lambda n, name: w2.EA(n, name, 'Spanish')
DC = lambda path, name: S(f'https://www.decanter.com/{path}', name, 'Decanter', 'reliable')
PEN = lambda slug, name: S(f'https://guiapenin.wine/en-{slug}-do-dop', f'{name}: guide to the area', 'Guía Peñín', 'reliable')
UKS = lambda path, name: S(f'https://assets.publishing.service.gov.uk/media/{path}', f'{name}: product specification (in Spanish)', 'UK Government register of protected names')
SHOP = lambda url, title, pub: S(url, title, pub, 'secondary')
NEWER = 'Read from the single document in the EU register. Newer changes stand in the register and were not read.'
READ = 'Read from the single document in the EU register.'

# ---- chunk 1: Aragon and Murcia ----
SO_SD, SO_WK = EA(29230, 'Somontano'), WK('Somontano', 'Somontano')
SO_HI = S('https://dosomontano.com/d-o-p-somontano-en/history/?lang=en', 'History of Somontano', 'Consejo Regulador DOP Somontano')
SO_FW = FWS('regions/ebro-river-valley/Somontano_DO', 'Somontano DO')
SO_DC = DC('wine-reviews-tastings/somontano-regional-profile-plus-10-top-wines-worth-seeking-out-453405', 'Somontano: regional profile')
SO_EN = S('https://www.enate.es/en/wp-content/uploads/sites/4/2025/07/ENATE-Cabernet-Sauvignon-Merlot-2022_eng.pdf', 'Cabernet Sauvignon-Merlot 2022: wine sheet', 'Enate (producer)', 'reliable')
SO_ER = S('https://www.enate.es/wp-content/uploads/2025/12/ENATE-Rosado-2025_eng.pdf', 'Rosado 2025: wine sheet', 'Enate (producer)', 'reliable')
SO_VV = S('https://www.gonzalezbyass.com/sites/default/files/2021-11/VdVRobleCabernetSauvignonMerlot_2020ENG_Internacional.Corcho.pdf', 'Viñas del Vero Roble 2020: wine sheet', 'González Byass (producer)', 'reliable')
CB_SD = EA(29570, 'Campo de Borja')
CB_UK = UKS('6682b82f5b0d63b556a4b546/Campo_de_Borja_DOP_20.pdf', 'Campo de Borja')
CB_DO = S('https://docampodeborja.com/wp-content/uploads/2019/09/DOSSIER-INFORMATIVO-2018_EN.pdf', 'Information dossier 2018', 'Consejo Regulador DO Campo de Borja')
CB_WK = WK('Campo_de_Borja_(DO)', 'Campo de Borja (DO)')
CB_BB = SHOP('https://www.bodeboca.com/vino/borsao-tres-picos-2015-x6', 'Borsao Tres Picos 2015', 'Bodeboca (wine shop)')
CB_BO = SHOP('https://boutinot.com/wines/tres-picos-garnacha/', 'Tres Picos Garnacha', 'Boutinot (importer)')
JU_SD, JU_WK, JU_PE = EA(26908, 'Jumilla'), WK('Jumilla', 'Jumilla'), PEN('jumilla', 'Jumilla')
JU_UK = UKS('6682cc347d26b2be17a4b534/Jumilla_DOP_20.pdf', 'Jumilla')
JU_DC = DC('premium/regional-profile-jumilla-plus-10-wines-worth-seeking-out-488804', 'Jumilla: regional profile')
JU_LU = SHOP('https://www.vinissimus.com/en/wine/luzon-coleccion-joven-monastrell-2017', 'Luzón Colección Joven Monastrell 2017', 'Vinissimus (wine shop)')
JU_BS = S('https://www.bsi.es/wp-content/uploads/2013/11/BSI_San_Isidro_Reserva-ing.pdf', 'San Isidro Reserva: wine sheet', 'BSI (producer)', 'reliable')
JU_GR = S('https://jumilla.wine/en/our-grape-varieties/', 'Jumilla grape varieties: Monastrell (Mourvèdre) and more', 'Consejo Regulador DOP Jumilla (jumilla.wine)')
YE_SD, YE_WK, YE_TOWN, YE_PE = EA(29956, 'Yecla'), WK('Yecla_(DO)', 'Yecla (DO)'), WK('Yecla', 'Yecla'), PEN('yecla', 'Yecla')
YE_FW = FWS('regions/the-mediterranean-coast/yecla-do', 'Yecla DO')
YE_CA = SHOP('https://www.vinissimus.com/en/wine/castano-ecologico-monastrell', 'Castaño Ecológico Monastrell', 'Vinissimus (wine shop)')
YE_HE = SHOP('https://www.libertywines.co.uk/our-portfolio/CA408-hecula-organic-monastrell', 'Hécula Organic Monastrell', 'Liberty Wines (importer)')
BU_SD, BU_WK, BU_PE = EA(29948, 'Bullas'), WK('Bullas_(DO)', 'Bullas (DO)'), PEN('bullas', 'Bullas')
BU_FW = FWS('regions/the-mediterranean-coast/bullas-do', 'Bullas DO')
BU_SP = S('https://spain.info/en/oenology/wine-route-bullas', 'Bullas wine route', 'Turespaña (spain.info)', 'reliable')
BU_LA = SHOP('https://privateceller.com/en/red-wine/4556903-red-wine-lavia-young-do-bullas-region-of-murcia-spain-syrah-monastrell-75-cl-8437006612265.html', 'Lavia young red', 'Private Celler (wine shop)')
BU_FL = SHOP('https://www.firstleaf.com/a/wine-directory/product/valles-de-lavia-venta-del-pino', 'Valles de Lavia Venta del Pino', 'Firstleaf (wine shop)')

R = {
    'es-somontano': {
        'spec': SO_SD, 'body': 'Consejo Regulador de la DOP Somontano',
        'year': (1984, 'Approved as a denomination in 1984. The EU register dates its protection from 13 June 1986.', [SO_HI, SO_FW, SO_SD]),
        'history': ('Vines grew in the Ebro valley by 500 BC, and wine had spread across this area by the 2nd century BC. In the Middle Ages the monasteries kept vineyards. In the 19th century the Lalanne family came from Bordeaux and planted Chardonnay, Merlot and Cabernet. A growers’ cooperative followed in the 1960s, and the denomination in 1984.',
                    [(1894, 'Bodegas Lalanne is founded'), (1984, 'Somontano becomes a denomination'), (1997, 'Gewürztraminer is added to the list of grapes'), (2009, 'Riesling is added')], [SO_HI, SO_DC]),
        'wine': 'White wines run from straw yellow to gold, with scents of fruit or flowers.\n\nRosé is violet pink to strawberry pink, and fruity.\n\nReds run from violet red to cherry red. They smell fresh and fruity, and they have balanced acidity and a medium to long finish.\n\nThere are also sparkling, naturally sweet, late harvest and fortified wines.',
        'link': 'The area takes in 43 municipalities in the province of Huesca, around towns such as Barbastro, Alquézar and Graus.\n\nIn August and September the days are warm and the nights are cool. That contrast helps the scent of the wine.\n\nThe soils give wines with plenty of alcohol, a fruity character and high acidity. The official document adds that the wines can age.',
        'styles': {'Blancos': 'White wines', 'Rosados': 'Rosé wines', 'Tintos': 'Red wines'},
        'rule': {},
        'rules': {'ageing': [], 'note': 'At least 1,500 vines per hectare. The limit is 56 hectolitres per hectare for red grapes and 63 for white.'}, 'note': READ,
        'grapes_note': None, 'summary': None,
    },
    'es-campo-de-borja': {
        'spec': CB_SD, 'body': 'Consejo Regulador de la DOP Campo de Borja',
        'year': (1980, 'Denomination since 1980, says the full rule book; first rules followed from 1978. Wikipedia gives 1977. The EU register dates its protection from 13 June 1986.', [CB_UK, CB_WK, CB_SD]),
        'history': ('The first paper on these vineyards dates from 1203. It passes vines at Magallón to the monastery of Veruela. The monks looked after the vineyards for centuries, until 1835. The oldest Garnacha plots standing today date from 1890. Six cooperatives were founded in the 1950s, and the denomination came in 1980.',
                    [(1203, 'Vineyards at Magallón appear in a paper of the Veruela monastery'), (1453, 'The abbots buy Ainzón'), (1835, 'The monks leave Veruela'), (1890, 'The oldest Garnacha plots still standing are planted'), (1980, 'Campo de Borja becomes a denomination')], [CB_UK]),
        'wine': 'White wine is green-yellow, with scents of flowers and fruit.\n\nRosé is clear pink, floral and fruity.\n\nRed is cherry coloured, with ripe fruit and flowers. It is long, smooth and fleshy.\n\nThere are also sparkling, naturally sweet, late harvest and fortified wines.',
        'link': 'The vineyards lie at the foot of the Moncayo mountain, in the province of Zaragoza.\n\nLittle rain falls, and a strong, dry wind called the cierzo takes water out of the soil. The vines grow weakly and the grapes ripen very slowly. That gives scent and deep colour.\n\nThe rule book describes three levels. The low vineyards, at 350 to 450 metres, give warm, powerful wines. The middle ones, up to 550 metres, give fleshy, structured wines. The highest, up to 700 metres, give fine and elegant wines.',
        'styles': {'Blancos': 'White wines', 'Rosados': 'Rosé wines', 'Tintos': 'Red wines'},
        'rule': {},
        'rules': {'ageing': [RULE('Oak-aged red', 'More than 90 days in oak'), RULE('Oak-aged white', 'More than 45 days in oak'), RULE('Sparkling wine', 'At least 9 months'), RULE('Fortified wine', 'At least 24 months, 18 of them in oak')],
                  'note': 'Between 1,500 and 4,000 vines per hectare. The limit in the document read is 49 hectolitres per hectare for red grapes and 56 for white. Ageing times come from the fuller rule book.'}, 'note': NEWER,
        'grapes_note': None, 'summary': None,
    },
    'es-jumilla': {
        'spec': JU_SD, 'body': 'Consejo Regulador D.O. “Jumilla”',
        'year': (None, 'Sources disagree: the full rule book says the Ministry recognised the name in 1961, and Decanter gives 1966. The EU register dates its protection from 13 June 1986.', [JU_UK, JU_DC, JU_SD]),
        'history': ('Grape seeds more than 5,000 years old have been found here. In 1910 the town got its own wine research station. Sandy soil held back phylloxera, the insect that kills vine roots, so it arrived only in 1989. About 1,000 hectares of vines still stand on their own roots. Growers call them pie franco.',
                    [(1910, 'A wine research station opens in Jumilla'), (1989, 'Phylloxera arrives')], [JU_UK, JU_DC]),
        'wine': 'Red Monastrell is violet to cherry red when young, with fresh or ripe fruit. Aged wines turn ruby or brick red and add spice, balsamic notes and oak.\n\nRosé is violet pink to strawberry pink, fruity and balanced.\n\nWhite is pale straw to golden, and fruity.\n\nSweet and fortified reds are dark, almost opaque, with candied and dried fruit.',
        'link': 'The area covers Jumilla, in Murcia, and six municipalities in the province of Albacete: Fuente-Álamo, Albatana, Ontur, Hellín, Tobarra and Montealegre del Castillo.\n\nDrought, hot summers and spring frosts make life hard for a vine. Monastrell is tough and stands up to all three.\n\nIt gives full, fleshy wines with plenty of alcohol, good acidity and ripe fruit. The other grapes add colour, acidity and the ability to age.',
        'styles': {'Jumilla dulce tinto': 'Sweet red', 'Jumilla Rosado': 'Rosé', 'Jumilla dulce rosado': 'Sweet rosé', 'Jumilla Blanco': 'White', 'Jumilla dulce blanco': 'Sweet white'},
        'rule': {'Jumilla Monastrell Tinto': 'At least 85% Monastrell', 'Jumilla Monastrell Rosado': 'At least 85% Monastrell', 'Tinto Monastrell (vino de licor)': 'Only Monastrell'},
        'rules': {'ageing': [], 'note': 'Ageing is counted from 1 October. The document read gives no minimum months for Crianza or Reserva. Dry vineyards may give 28 hectolitres per hectare of red and 31.5 of white. Closely planted vineyards may give 49.'}, 'note': NEWER,
        'grapes_note': None, 'summary': None,
    },
    'es-yecla': {
        'spec': YE_SD, 'body': 'Consejo Regulador de la Denominación de Origen “Yecla”',
        'year': (1975, 'Denomination since 1975. The EU register dates its protection from 13 June 1986.', [YE_FW, YE_WK, YE_SD]),
        'history': ('Digs show that vines grew here in the 1st century BC. Trade grew in the late 19th century, when French merchants came to buy wine. The denomination followed in 1975. About 95% of the wine is sold abroad.',
                    [(1975, 'Yecla becomes a denomination')], [YE_SD, YE_WK, YE_FW]),
        'wine': 'Reds are cherry violet with garnet tones. They are fruity, fleshy and warm, with soft tannin and much extract.\n\nRosé is raspberry or cherry pink, fresh and very fruity.\n\nWhites run from straw yellow with green glints to gold.\n\nFortified wine is sweet, full and smooth, with a very long finish. There is sparkling wine in all three colours too.',
        'link': 'One municipality has a denomination to itself: Yecla, in the north of Murcia.\n\nIt sits on a high plain, 535 to 700 metres up in the official document. Summers are hot and winters are very cold. About 300 millimetres of rain fall in a year, against more than 3,000 hours of sun.\n\nThe soils are deep and chalky. They drain well and hold little organic matter.',
        'styles': {'Vinos Blancos': 'White wines', 'Vinos Rosados': 'Rosé wines', 'Vinos Tintos': 'Red wines'},
        'rule': {},
        'rules': {'ageing': [], 'note': 'Vineyards without watering may give 28 hectolitres per hectare of red and 31.5 of white. With watering the limits are 49 and 63.'}, 'note': NEWER,
        'grapes_note': None, 'principal': ['monastrell'], 'summary': None,
    },
    'es-bullas': {
        'spec': BU_SD, 'body': 'Consejo Regulador de la Denominación de Origen “Bullas”',
        'year': (1994, 'Denomination since 1994. The EU register shows an earlier date, 20 June 1992.', [BU_WK, BU_SD]),
        'history': ('Remains of a Roman town from the 1st century BC show that wine is old here. More than 200 traditional cellars survive in Bullas, and one became a wine museum. Until the 1980s the wine left in bulk. The denomination came in 1994, and sales abroad began in 1999.',
                    [(1994, 'Bullas becomes a denomination'), (1999, 'Exports begin')], [BU_SP, BU_WK, BU_FW]),
        'wine': 'Reds are deep cherry coloured, with strong scents of ripe or candied fruit and touches of spice. They are powerful and warm, with firm tannin and a long finish.\n\nWhites are straw yellow to gold, with flowers and fruit.\n\nRosé is pale to strawberry pink, fresh, with red fruit.\n\nFortified wine comes only from Monastrell, and ageing in oak gives it cocoa, coffee and spice.',
        'link': 'The vineyards lie inland in Murcia. They take in Bullas, Cehegín, Mula, Pliego and Ricote, and parts of six more municipalities.\n\nHeight, chalky soil and a dry climate shape the reds. They are broad, fleshy and deep in colour, with high alcohol and balanced acidity.\n\nWhites, rosés and sparkling wines are lighter. Growers often pick their grapes early and keep the cellar cool.',
        'styles': {'Vino blanco': 'White wine', 'Vino rosado': 'Rosé wine', 'Vino tinto': 'Red wine'},
        'rule': {'Vino de licor': 'Only Monastrell'},
        'rules': {'ageing': [RULE('Sparkling wine', 'At least 9 months in bottle')], 'note': 'At least 1,000 vines per hectare on dry land and 1,800 with watering, says the document read.'}, 'note': READ,
        'grapes_note': None, 'summary': None,
    },
}

NAMES = {
    'es-somontano': ['Somontano DO', 'DO Somontano', 'Barbastro'], 'es-campo-de-borja': ['Campo de Borja DO', 'DO Campo de Borja', 'Borja', 'Ainzón'],
    'es-jumilla': ['Jumilla DO', 'DO Jumilla', 'Jumilla Monastrell'], 'es-yecla': ['Yecla DO', 'DO Yecla'], 'es-bullas': ['Bullas DO', 'DO Bullas'],
}

# Marino, south of Rome: the table draws the whole city of Rome because Rome is on its list, so the marker fell in the city centre.
# It now stands at the town of Marino. The outline is unchanged.
MARINO = [12.667, 41.767]
MARINO_NOTE = (' The outline shows all of Rome, because Rome is on the list; its centre would fall in the middle of the city.'
               ' So the marker stands at the town of Marino, which gives the wine its name (coordinates: Wikipedia).')


def marker(rid, xy, note, cut):
    def fn(d):
        loc = d['location']
        loc['centroid'] = xy
        loc['boundary_note'] = loc['boundary_note'].split(cut)[0] + note
    f3.edit(rid, fn)
    for p, rows in (('data/web/regions.json', lambda o: o), ('data/web/borders/labels.json', lambda o: o['features'])):
        raw = (f3.ROOT / p).read_text()
        o = json.loads(raw)
        for e in rows(o):
            if e.get('id') == rid and 'xy' in e:
                e['xy'] = xy
            elif e.get('properties', {}).get('id') == rid:
                e['geometry']['coordinates'] = xy
        (f3.ROOT / p).write_text(json.dumps(o, ensure_ascii=False, separators=(',', ':')) + ('\n' if raw.endswith('\n') else ''))


if __name__ == '__main__':
    b15.run(R)
    marker('it-marino', MARINO, MARINO_NOTE, ' The outline shows all of Rome')
    f3.NAMES = NAMES
    f3.names()
    print(len(R), 'regions')
