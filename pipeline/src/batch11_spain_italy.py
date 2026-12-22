"""Batch 11 (Spain and Italy, second round, 22 Dec 2026): facts read from the current rule books and the wine bodies.

Same job as batch8_portugal_greece.py, whose apply() it uses. Several rule books are newer than the EU single documents loaded
before, so tasting words, ageing steps and alcohol minimums are read again from them (data/somm). The machine translations are
replaced by plain English ones made for the atlas; the original stays next to them. Safe to run again: every value is set.
Run after batch10_south.py and before build_curated.py.
"""
import json, re, unicodedata
import batch8_portugal_greece as b8
from batch9_usa import ROOT, S, RULE, load

b8.LANG.update(es='Spanish', it='Italian')
INCAVI = 'Institut Català de la Vinya i el Vi (INCAVI)'
PLEC = 'https://incavi.gencat.cat/content/dam/incavi/home/normativa/plecs-de-condicions-de-les-do-catalanes/'
RU_PC = S('https://dorueda.com/download/pliego-de-condiciones-d-o-p-rueda-2025/?wpdmdl=9419', 'Pliego de condiciones de la DOP Rueda, revision 4 (in Spanish)', 'Consejo Regulador DO Rueda')
RU_H = S('https://dorueda.com/historia/', 'Historia D.O. Rueda (in Spanish)', 'Consejo Regulador DO Rueda')
RU_O = S('https://dorueda.com/origen/', 'Origen (in Spanish)', 'Consejo Regulador DO Rueda')
CA_PC = S('https://www.mapa.gob.es/es/alimentacion/temas/calidad-diferenciada/pliegodecondicionesdopcava_tcm30-564756.pdf', 'Pliego de condiciones DOP Cava, last changed 9 January 2026 (in Spanish)', 'Ministerio de Agricultura, Pesca y Alimentación (MAPA)')
MO_PC = S(PLEC + 'do-montsant/PLECS_CTROL_CANVIS_MONTSANT_07102026_ROSAT.pdf', 'Pliego de condiciones DOP Montsant, version of October 2026 with changes marked (in Spanish)', INCAVI)
MO_H = S('https://www.domontsant.com/historia-i-tradicio/', 'Història i tradició (in Catalan)', 'Consell Regulador DO Montsant')
MO_I = S('https://incavi.gencat.cat/ca/coneix-el-vi-catala/denominacions-dorigen-catalanes/do-montsant', 'DO Montsant (in Catalan)', INCAVI)
AGACAL = 'Axencia Galega da Calidade Alimentaria (Xunta de Galicia)'
VA_PC = S('https://agacal.xunta.gal/sites/default/files/calidade-alimentaria/vinos/DOP_VALDEORRAS_Pliego_Condiciones_octubre_2024_ES.pdf', 'Pliego de condiciones DOP Valdeorras, October 2024 (in Spanish)', AGACAL)
VA_H = S('https://dovaldeorras.gal/en/do/', 'The D.O.', 'Consejo Regulador DO Valdeorras')
VA_T = S('https://dovaldeorras.gal/en/territorio/', 'Territory', 'Consejo Regulador DO Valdeorras')
GE_C = 'Consejo Regulador DO Getariako Txakolina'
GE_PC = S('https://www.getariakotxakolina.eus/wp-content/uploads/2025/07/r83766_pliego-cr-gt.pdf', 'Pliego de condiciones DOP Getariako Txakolina (in Spanish)', GE_C)
GE_O = S('https://www.getariakotxakolina.eus/en/designation-of-origin/', 'Designation of Origin', GE_C)
GE_D = S('https://www.getariakotxakolina.eus/en/the-d-o-in-data/', 'The D.O. in data', GE_C)
GE_M = S('https://www.getariakotxakolina.eus/en/', 'Getariako Txakolina', GE_C)
CO_PC = S(PLEC + 'do-conca-barbera/Conca-de-Barbera-modificacio-PC-AM05-2024.pdf', 'Pliego de condiciones DOP Conca de Barberà, version 2024 (in Spanish)', INCAVI)
CO_C = 'Consejo Regulador DO Conca de Barberà'
CO_D = S('https://www.doconcadebarbera.com/d-o-conca-de-barbera/?lang=es', 'D.O. Conca de Barberà (in Spanish)', CO_C)
CO_H = S('https://www.doconcadebarbera.com/la-d-o-en-la-historia/?lang=es', 'La D.O. en la historia (in Spanish)', CO_C)
CO_I = S('https://incavi.gencat.cat/ca/coneix-el-vi-catala/denominacions-dorigen-catalanes/do-conca-de-barbera', 'DO Conca de Barberà (in Catalan)', INCAVI)
AIS = lambda path, title: S(f'https://aisitalia.it/Disciplinari/{path}.pdf', title + ' (in Italian; ministry text, copy kept by the Italian sommelier association)', "Ministero dell'agricoltura, della sovranità alimentare e delle foreste (MASAF)")
MF_PC = AIS('Umbria/DOC/Montefalco', 'Disciplinare di produzione: Montefalco, 2023')
SG_PC = AIS('Umbria/DOCG/Montefalco%20Sagrantino', 'Disciplinare di produzione: Montefalco Sagrantino')
CV_PC = AIS('Sicilia/DOCG/Cerasuolo%20di%20Vittoria', 'Disciplinare di produzione: Cerasuolo di Vittoria, 2020')
CV_GU = S('https://www.gazzettaufficiale.it/eli/gu/2023/06/07/131/sg/pdf', 'Decree of 29 May 2023 confirming the consortium of Cerasuolo di Vittoria and Vittoria (in Italian)', 'Gazzetta Ufficiale della Repubblica Italiana, no. 131')
VT_PC = AIS('Sicilia/DOC/Vittoria', 'Disciplinare di produzione: Vittoria')
GA_LINK = AIS('Piemonte/DOCG/Gavi%20o%20Cortese%20di%20Gavi', 'Disciplinare di produzione: Gavi')
MF_C = 'Consorzio Tutela Vini Montefalco'
MF_D = S('https://www.consorziomontefalco.it/en/montefalco-doc/', 'Montefalco DOC', MF_C)
SG_D = S('https://www.consorziomontefalco.it/en/montefalco-sagrantino-docg/', 'Montefalco Sagrantino DOCG', MF_C)
GA_C = 'Consorzio Tutela del Gavi'
GA_PC = S('https://www.consorziogavi.com/wp-content/uploads/disciplinare-2021.pdf', 'Disciplinare di produzione: Gavi o Cortese di Gavi, 2021 (in Italian)', GA_C)
GA_T = S('https://www.consorziogavi.com/wp-content/uploads/timeline-gavi-.pdf', 'La storia della viticoltura a Gavi (in Italian)', GA_C)
GA_D = S('https://www.consorziogavi.com/en/gavi-docg/', 'Gavi DOCG', GA_C)
GA_D2 = S('https://www.consorziogavi.com/en/gavi-docg-2/', 'Gavi: the territory', GA_C)
GA_V = S('https://www.consorziogavi.com/en/viticoltura/', 'Viticulture', GA_C)
STILL, SPARK, FORT, OXI = ['still'], ['sparkling'], ['fortified'], ['fortified', 'oxidative']


def style(name, en, colour, kinds, rule=None, grapes=()):
    return {'name': name, 'name_en': en, 'colour': colour, 'kinds': kinds, 'grapes': [{'id': i, 'name': n} for i, n in grapes], 'grapes_rule': rule}


def wine(name, en, colour, kind, look, nose, palate, src):
    return {k: v for k, v in dict(name=name, name_en=en, colour=colour, kind=kind, appearance=look, nose=nose, palate=palate, src=src).items() if v}


R = {
    # ---- chunk 1 ----
    'es-rueda': {
        'spec': RU_PC, 'body': 'Consejo Regulador de la Denominación de Origen Rueda',
        'year': (1980, 'The first rules were approved by an order of 12 January 1980. It was the first denomination of origin in Castilla y León.', [RU_H, RU_O]),
        'history': ('White wine from the “Land of Medina” was already well known in the 15th century, and its most famous wine was the golden Dorado. Trade moved with the fairs of Medina del Campo, then with the road and the railway to the north. The vine pest phylloxera struck in the 19th century. In the 1970s the winery Marqués de Riscal came to the area to make a white wine of quality and chose the local grape, Verdejo. Rueda became a denomination of origin in 1980.',
                    [(1494, 'First local rules to protect the vineyards'), (1970, 'Marqués de Riscal arrives and chooses Verdejo'), (1980, 'Rueda becomes a denomination of origin'), (2019, 'New rule book; “Gran Vino de Rueda” is created')], [RU_H, RU_O]),
        'wine': ('White wines are pale yellow to amber. They smell of fruit, flowers and herbs, and are fresh, with medium to full body. Those fermented or aged in oak have a deeper colour and a stronger taste, with some tannin.\n\nRosé is strawberry pink to onion-skin, with red fruit. Young reds have violet tints and black or red fruit.\n\nThere are two traditional strong wines. Dorado is golden and rich, with nuts, toast and spice from ageing in contact with air. Pálido is pale and dry, with almonds and bread yeast; it ages under a layer of yeast.\n\nSparkling wines have fine bubbles and flowers or fruit, with light notes of bread and toast.',
                 'Vino Blanco: Fase visual: color amarillo pálido a ámbar con tonos dorados o verdosos. Fase olfativa: Franco. De intensidad media donde predominen aromas primarios a fruta y/o, florales y/o herbáceos. Fase gustativa: Franco, fresco y con cuerpo de intensidad media a alta. […] Dorado: Color amarillo dorado o dorado […] aromas terciarios aportados por la madera, como los tostados y/o, ahumados y/o especiados y/o frutos secos. […] Pálido: Color amarillo pajizo a dorado pálido […] crianza biológica (almendras y/o levadura de pan y/o especiados).'),
        'link': ('Rueda lies on a high plain south of the river Duero, mostly in the south of Valladolid province, with parts of Segovia and Ávila. The land is flat but high, between 700 and 870 metres.\n\nWinters are long and cold, late frosts are common in spring, and summers are hot and dry. Only 400 to 430 mm of rain falls in a year, so the vines must send their roots deep. Warm days and cool nights are the key to the wine: the sun gives the grapes sugar, and the cool nights keep their acidity.\n\nMany of the best-known vineyards stand on stony ground, with rounded quartzite pebbles over reddish sandy clay. The local grape, Verdejo, is well suited to this place.',
                 'La D.O. Rueda se eleva entre 700 y 870 metros sobre el nivel del mar, con tierras llanas pero altas, que soportan inviernos fríos y muy largos, primaveras cortas con heladas tardías y veranos calurosos y secos, sólo alterados por inoportunas tormentas. […] la diferencia de temperaturas entre el día y la noche, es el secreto del equilibrio entre el azúcar que la uva gana con el sol y la acidez que no pierde durante la fresca nocturnidad.'),
        'list': [style('Rueda (blanco)', 'White wine', 'white', STILL, 'At least 75% of the main white grapes: Verdejo, Sauvignon Blanc, Viura, Chardonnay and Viognier', [('verdejo-blanco', 'Verdejo'), ('sauvignon-blanc', 'Sauvignon Blanc')]),
                 style('Gran Vino de Rueda', 'White wine from vines more than 30 years old, with a lower yield', 'white', STILL, 'The rules for white Rueda'),
                 style('Fermentado en barrica', 'White wine fermented and aged on its lees in oak barrels', 'white', STILL, 'The rules for white Rueda'),
                 style('Dorado', 'Golden strong wine, aged at least 4 years in contact with air, the last 2 in oak', 'white', OXI, 'Palomino Fino and/or Verdejo', [('palomino-fino', 'Palomino Fino'), ('verdejo-blanco', 'Verdejo')]),
                 style('Pálido', 'Pale, dry strong wine, aged under a layer of yeast, at least 3 years in oak', 'white', FORT, 'Palomino Fino and/or Verdejo', [('palomino-fino', 'Palomino Fino'), ('verdejo-blanco', 'Verdejo')]),
                 style('Espumoso', 'White or rosé quality sparkling wine', None, SPARK, 'At least 75% of the main grapes'),
                 style('Rosado', 'Rosé wine', 'rose', STILL, 'At least 50% red grapes'),
                 style('Tinto', 'Red wine, young or oak-aged', 'red', STILL, 'Permitted red grapes only', [('tempranillo-tinto', 'Tempranillo')])],
        'styles': {},
        'rules': {'max_yield_kg_ha': 12000.0, 'max_yield_hl_ha': 86.4, 'min_planting_density_vines_ha': 1100.0,
                  'ageing': [RULE('Dorado', 'At least 4 years, ageing in contact with air; the last 2 years in oak'), RULE('Pálido', 'Aged under a layer of yeast; at least the last 3 years in oak'),
                             RULE('Gran Vino de Rueda', 'Vines more than 30 years old, at most 6,500 kg of grapes per hectare; not on sale before 15 October of the year after the harvest'),
                             RULE('Vino de … (with a village name)', 'At least 85% of the grapes come from that village'),
                             RULE('Vino Generoso', 'Dry wine from white grapes, aged on average at least 2 years in oak under a layer of yeast')],
                  'note': 'The highest yield is for Viura on wires. Verdejo on wires may give 10,000 kg (72 hl) per hectare, bush vines 8,000 kg, and red grapes 7,000 kg. Yields may be 20% higher for grapes grown only for sparkling wine. The density rule is for vineyards planted since 2019.'},
        'add': {'riesling-weiss': 'Riesling', 'garnacha-blanca': 'Garnacha Blanca', 'muscat-a-petits-grains-blancs': 'Moscatel de grano menudo', 'muscat-of-alexandria': 'Moscatel de Alejandría', 'gewuerztraminer': 'Gewürztraminer', 'alfrocheiro': 'Bruñal'},
        'grapes_note': 'The rule book also permits the red grape Cenicienta, which has no page in this atlas yet.',
        'note': 'Read from revision 4 of the rule book, approved on 30 August 2024. The terms Crianza, Reserva, Gran Reserva and Roble may be used under general law and are not defined in it.',
        'summary': 'Whites with fruit, flowers and herbs, fresh and with some body; golden, nutty Dorado and pale, yeasty Pálido; sparkling wines with light notes of bread and toast.',
        'tasting': [wine('Vino Blanco', 'White', 'white', 'still', 'pale yellow to amber, with golden or greenish tints', 'medium intensity, mostly fruit, flowers and herbs', 'fresh, with medium to full body', 'Color amarillo pálido a ámbar con tonos dorados o verdosos. […] aromas primarios a fruta y/o, florales y/o herbáceos. […] Franco, fresco y con cuerpo de intensidad media a alta.'),
                    wine('Dorado', 'Dorado', 'white', 'fortified', 'golden yellow or gold', 'intense: bread and yeast, with toast, smoke, spice or nuts from the wood', 'rounded, with an aftertaste of nuts, toast or spice', 'Color amarillo dorado o dorado. […] aromas secundarios (panadería, levaduras) junto con aromas terciarios aportados por la madera, como los tostados y/o, ahumados y/o especiados y/o frutos secos.'),
                    wine('Pálido', 'Pálido', 'white', 'fortified', 'straw yellow to pale gold', 'intense: almonds, bread yeast or spice', 'rounded, with an aftertaste of ageing under yeast', 'Color amarillo pajizo a dorado pálido. […] crianza biológica (almendras y/o levadura de pan y/o especiados).'),
                    wine('Vino Espumoso de Calidad', 'Sparkling, white or rosé', None, 'sparkling', 'clear, with fine bubbles', 'mainly flowers and fruit, with bread and yeast', 'fresh, with well-blended bubbles and light notes of bread and toast', 'Burbuja fina y con persistencia media a alta. […] aromas primarios (florales y/o frutales) y secundarios (panadería y/o levaduras). […] Fresco, con gas carbónico (burbuja) bien integrada.'),
                    wine('Vino Rosado', 'Rosé', 'rose', 'still', 'strawberry pink to onion skin', 'red fruit', 'balanced and fresh', 'Color rosa fresa a piel de cebolla. […] aromas primarios a fruta roja. […] Equilibrio en boca y fresco.'),
                    wine('Vino Tinto del año', 'Young red', 'red', 'still', 'ruby to black-cherry red with violet tints', 'black or red fruit', None, 'Color rojo rubí a rojo picota con tonos violáceos. […] aromas primarios a fruta negra y/o roja.')],
        'steps': [{'term': 'White and rosé', 'min_total_alcohol': 11, 'src': 'Grado alcohólico total y adquirido (% Vol): BLANCO ≥ 11º […] ROSADO ≥ 11º'}, {'term': 'Red', 'min_natural_alcohol': 12, 'min_total_alcohol': 12, 'src': 'TINTO DEL AÑO ≥ 12º […] graduación alcohólica volumétrica potencial mínima […] 12% Vol. para las variedades tintas'},
                  {'term': 'Sparkling', 'min_natural_alcohol': 9.5, 'min_total_alcohol': 9.5, 'src': 'ESPUMOSO ≥ 9,5% […] vinos espumosos de calidad será admitida una graduación alcohólica volumétrica potencial mínima de 9,5% Vol.'},
                  {'term': 'Dorado', 'min_total_alcohol': 15, 'min_ageing_months': 48, 'wood_months': 24, 'src': 'crianza oxidativa con una duración mínima de cuatro años, debiendo permanecer el vino en envase de roble durante, al menos, los dos últimos años antes de su comercialización'},
                  {'term': 'Pálido', 'min_total_alcohol': 15, 'wood_months': 36, 'src': 'crianza biológica, debiendo permanecer el vino en barrica de roble durante, al menos, los tres últimos años antes de su comercialización'}],
        'somm_notes': 'Alcohol figures are the minimums in the finished wine. White grapes for still wine must reach 10.5% potential alcohol.',
    },
    'es-cava': {
        'spec': CA_PC, 'body': 'Consejo Regulador de la Denominación de Origen Protegida Cava',
        'year': (1986, 'Cava was set up as a denomination of origin in the first months of 1986. A regulatory council for sparkling wines had existed since 1972.', [CA_PC]),
        'history': ('In the second half of the 19th century, wine families near Barcelona began to make sparkling wine as in Champagne, with a second fermentation in the bottle. The first bottles were made in Sant Sadurní d’Anoia in 1872. They rested in cool underground cellars, called “cavas”, and in time the wine took that name. A regulatory council followed in 1972 and the denomination of origin in 1986.',
                    [(1872, 'First bottles made in Sant Sadurní d’Anoia'), (1972, 'A council for sparkling wines is set up'), (1986, 'Cava becomes a denomination of origin'), (2026, 'Latest change to the rule book, on single-place Cava')], [CA_PC]),
        'wine': ('Cava is a sparkling wine that ferments a second time in the bottle in which it is aged. It can be white or rosé. It is clear and bright, with small bubbles that rise in a steady stream.\n\nWhite Cava is pale to straw yellow. It smells of fresh fruit, with a light trace of yeast from its time in the bottle, and is fresh and balanced.\n\nGran Reserva is more complex. It has ripe fruit, nuts and toast from long contact with the yeast.\n\nThe rarest kind, “Paraje Calificado”, comes from one small named place. It has nuts and toast, and is creamy with well-balanced acidity.',
                 'Se caracteriza por aromas frutales, frescos y limpios. Sin aromas de reducción u oxidación, con un recuerdo de la crianza con lías en la botella. Serán vinos frescos y equilibrados. […] Gran Reserva: Serán vinos equilibrados, con recuerdos a fruta madura, frutos secos, tostados […] Paraje Calificado: Se distinguirán por la complejidad de sus aromas de frutos secos y tostados perfectamente ensamblados. El paso de boca denotará un perfecto equilibrio en su estructura, cremosidad y acidez.'),
        'link': ('Cava does not come from one block of land. Its villages lie in four zones: Comtats de Barcelona, the Ebro Valley, Viñedos de Almendralejo and Requena.\n\nThe soils are mostly chalky, with some clay and little sand, and are not rich. The climate is Mediterranean, between the mild coast and the harsher inland. There are about 2,500 hours of sun a year and about 500 mm of rain, mostly in autumn and spring.\n\nMost Cava is made from three local grapes: Macabeo, Xarel·lo and Parellada. Together they make up about 85% of the grapes used. The cellars matter too: they are cool, humid and still, so the second fermentation is slow.',
                 'Los suelos de la zona geográfica del “Cava” son en su mayoría de naturaleza calcárea, poco arenosos y relativamente arcillosos. […] Las variedades de vid más cultivadas en la DOP “Cava” son: "Macabeo" "Xarello" y "Parellada", que representan aproximadamente el 85% de las uvas que se dedican a la elaboración del Cava.'),
        'list': [style('Cava (Cava de Guarda)', 'White or rosé sparkling wine, at least 9 months in the bottle', None, SPARK, 'Rosé: at least 25% red grapes', [('viura', 'Macabeo'), ('xarello', 'Xarel·lo'), ('parellada', 'Parellada')]),
                 style('Reserva', 'White or rosé, at least 18 months in the bottle', None, SPARK, 'The rules for Cava; organic vines at least 10 years old'),
                 style('Gran Reserva', 'White or rosé, at least 30 months in the bottle', None, SPARK, 'The rules for Cava; organic vines at least 10 years old'),
                 style('Paraje Calificado', 'From one small named place, at least 36 months in the bottle', None, SPARK, 'The rules for Cava; organic vines at least 10 years old, picked by hand')],
        'styles': {},
        'rules': {'ageing': [RULE('Cava', 'At least 9 months on the lees, in the same bottle'), RULE('Reserva', 'At least 18 months'), RULE('Gran Reserva', 'At least 30 months, all in the same winery'), RULE('Paraje Calificado', 'At least 36 months; at most 8,000 kg of grapes per hectare, picked by hand'),
                             RULE('Cava de Guarda Superior', 'The group name for Reserva, Gran Reserva and Paraje Calificado. The vines must be at least 10 years old and certified organic')],
                  'note': 'The figure above is for basic Cava. Reserva and Gran Reserva may give at most 10,000 kg (66.66 hl) per hectare. Vineyards may have at most 3,500 vines per hectare. Sweetness, in grams of sugar per litre: Brut Nature under 3, Extra Brut up to 6, Brut under 12, Extra Seco 12–17, Seco 17–32, Semi-Seco 32–50, Dulce over 50.'},
        'note': 'Read from the rule book as changed on 9 January 2026.',
        'summary': 'Clear sparkling wines with a steady stream of small bubbles; fresh fruit and a trace of yeast, with ripe fruit, nuts and toast in Gran Reserva.',
        'tasting': [wine('Cava, blanco o rosado', 'White or rosé', None, 'sparkling', 'pale to straw yellow, or pink; small bubbles in a steady stream', 'fresh, clean fruit, with a trace of ageing on the lees', 'fresh and balanced, with a light yeasty note', 'Se caracteriza por aromas frutales, frescos y limpios. […] con un recuerdo de la crianza con lías en la botella. Serán vinos frescos y equilibrados.'),
                    wine('Cava Gran Reserva', 'Gran Reserva', None, 'sparkling', 'yellow of various shades, or pink', 'complex and clean, from long contact with the yeast', 'balanced, with ripe fruit, nuts and toast', 'aromas complejos y limpios, así como del prolongado contacto con las levaduras. […] Serán vinos equilibrados, con recuerdos a fruta madura, frutos secos, tostados'),
                    wine('Cava de Paraje Calificado', 'From one small named place', None, 'sparkling', None, 'nuts and toast, well blended', 'creamy, with balanced structure and acidity', 'Se distinguirán por la complejidad de sus aromas de frutos secos y tostados perfectamente ensamblados. El paso de boca denotará un perfecto equilibrio en su estructura, cremosidad y acidez.')],
        'steps': [{'term': 'Cava', 'min_natural_alcohol': 8.5, 'min_total_alcohol': 10.8, 'min_ageing_months': 9, 'src': 'El vino debe permanecer, al menos, nueve meses en contacto con las lías y en la misma botella […] Graduación alcohólica adquirida Mín. 10,8% vol.'}, {'term': 'Reserva', 'min_ageing_months': 18, 'src': '“Reserva”, cuyo proceso de elaboración, desde el momento del tiraje, hasta el degüelle, no sea inferior a 18 meses.'},
                  {'term': 'Gran Reserva', 'min_ageing_months': 30, 'src': '“Gran Reserva”, cuyo proceso de elaboración, desde el momento del tiraje, hasta el degüelle, no sea inferior a 30 meses, se haya realizado en la misma bodega'}, {'term': 'Paraje Calificado', 'min_ageing_months': 36, 'src': '“Paraje Calificado”, la duración mínima del proceso de elaboración desde el tiraje al degüelle, será de 36 meses.'}],
        'somm_notes': 'Ageing is counted from the filling of the bottle until the yeast is removed.',
    },
    'es-montsant': {
        'spec': MO_PC, 'body': 'Consell Regulador de la Denominació d’Origen Montsant',
        'year': (2001, 'Created in 2001. Before that, the area was the “Falset” sub-zone of the DO Tarragona.', [MO_PC, MO_I]),
        'history': ('Wine was made here in Roman times: wine jars were found at Marçà. In the Middle Ages the monks of Scala Dei brought new ways to grow vines. In the 19th century much wine went to France. Then the vine pest phylloxera ruined many growers, and they formed cooperatives. Two of their fine winery buildings, at Falset and Cornudella, date from 1919 and still work. In 2001 Montsant got its own denomination of origin.',
                    [(1194, 'The monastery of Scala Dei is founded'), (1919, 'Cooperative wineries at Falset and Cornudella'), (2001, 'Montsant becomes a denomination of origin')], [MO_H, MO_PC]),
        'wine': ('White wines are greenish yellow to copper. They can smell of fresh or ripe fruit, plants and flowers. Older ones may show wood.\n\nReds range from violet red to brown, with a medium to deep colour. They can smell of fresh or ripe fruit, flowers, spice and balsamic herbs.\n\nRosé runs from raspberry pink to reddish brown, with fruit.\n\n“Brisat” whites ferment with the grape skins. They are yellow to old gold, with fruit, flowers and herbs.\n\nSweet strong wines are an old tradition here. They have flowers, fruit, honey and nuts. The dry-to-sweet Rancio has nuts, toast and spice.',
                 'Blanco: Límpido, con tonalidades que van del amarillo verdoso al amarillo cobrizo. […] Aromas de fruta fresca y/o vegetales, fruta madura, florales. […] Tinto: Intensidad de color de media-baja a alta. […] Aromas de fruta fresca y/o vegetales, fruta madura, lácticos, florales, especiados, balsámicos. […] Rancio: Complejo, con notas de especias y/o frutos secos, tostados, miel, y notas oxidativas.'),
        'link': ('Montsant is ringed by mountains, which open in the south towards the river Ebro. The land is rough and steep, and gentler in the south.\n\nThe ground changes like a mosaic. There are three main kinds of soil: compact chalky ground, loose granite sand around Falset, and poor stony slate, known here as “llicorella”.\n\nThe climate is Mediterranean, but the mountains keep out part of the sea’s influence. Summers are dry and hot, winters cold. Days are warm and nights cool when the grapes ripen. Damp sea winds on summer afternoons help the vines. Rainfall is about 500 to 600 mm a year.\n\nReds are the leading wines. Old Garnacha and Carignan vines give wines with a lot of body.',
                 'La orografía de la DOP Montsant es variada, accidentada y abrupta en general […] En el caso de Montsant, este terreno accidentado y el predominio de variedades como la garnacha o la cariñena contribuyen a dibujar vinos con mucho cuerpo y una marcada personalidad. […] Los vinos tintos son, sin ningún tipo de duda, los reyes de la DOP.'),
        'list': [style('Tinto', 'Red wine', 'red', STILL, None, [('garnacha-tinta', 'Garnacha tinta'), ('carignan-noir', 'Cariñena')]), style('Blanco', 'White wine', 'white', STILL, None, [('garnacha-blanca', 'Garnacha blanca'), ('viura', 'Macabeo')]),
                 style('Blanco brisado', 'White wine fermented with the grape skins', 'white', STILL), style('Rosado', 'Rosé wine', 'rose', STILL),
                 style('Garnacha', 'Sweet strong wine', None, FORT, 'Garnacha tinta, peluda, roja or blanca', [('garnacha-tinta', 'Garnacha tinta'), ('garnacha-blanca', 'Garnacha blanca')]),
                 style('Rancio', 'Strong wine aged in contact with air in wood, or outdoors in sun and night air', None, OXI), style('Mistela blanca, Mistela negra', 'Sweet strong wine from grape juice and wine alcohol, white or black', None, FORT),
                 style('Vino dulce natural', 'Sweet strong wine from partly fermented juice', None, FORT), style('Vimblanc', 'Sweet strong wine made without soaking the skins', None, FORT)],
        'styles': {},
        'rules': {'ageing': [RULE('Minimum-intervention wine', 'Organic grapes picked by hand; natural yeast only, no winemaking additives, at most a light filtering')],
                  'note': 'The figures above are for white grapes. Red grapes may give at most 10,000 kg (74 hl) per hectare. The rule book sets no ageing times of its own for still wines.'},
        'add': {'garnacha-roja': 'Garnacha roja', 'muscat-a-petits-grains-blancs': 'Moscatel de grano menudo'},
        'note': 'Read from the version of October 2026 on INCAVI’s website. It marks proposed and past changes, and the page does not say whether the latest ones are in force yet.',
        'summary': 'Reds with fresh or ripe fruit, flowers, spice and herbs; whites with fruit and flowers; traditional sweet strong wines with fruit, honey and nuts.',
        'tasting': [wine('Tinto', 'Red', 'red', 'still', 'violet red to brown, medium to deep', 'fresh or ripe fruit, flowers, spice, herbs; wood in aged wines', None, 'tonalidades que van del rojo violáceo al marrón. […] Aromas de fruta fresca y/o vegetales, fruta madura, lácticos, florales, especiados, balsámicos.'),
                    wine('Blanco', 'White', 'white', 'still', 'greenish to coppery yellow', 'fresh or ripe fruit, plants, flowers', None, 'tonalidades que van del amarillo verdoso al amarillo cobrizo. […] Aromas de fruta fresca y/o vegetales, fruta madura, florales.'),
                    wine('Blanco brisado', 'White fermented on the skins', 'white', 'still', 'greenish yellow to old gold', 'flowers; fresh, ripe, dried or candied fruit; balsamic herbs', None, 'Aromas de fruta fresca y/o vegetales, florales, fruta madura, desecada o confitada, balsámicos.'),
                    wine('Rosado', 'Rosé', 'rose', 'still', 'raspberry pink to reddish brown', 'fresh or ripe fruit', None, 'tonalidades que van del rosado frambuesa al marrón rojizo. […] Aromas de fruta fresca y/o vegetales, fruta madura y/o lácticos.'),
                    wine('Garnacha', 'Sweet strong wine', None, 'fortified', 'orange to ruby', 'flowers or fruit, honey, nuts', 'sweet and balanced', 'Con notas florales y/o afrutadas, miel, frutos secos, evolución. […] Dulce y equilibrado.'),
                    wine('Rancio', 'Aged in contact with air', None, 'fortified', 'clear and bright', 'spice, nuts, toast, honey', 'complex, dry to sweet', 'Complejo, con notas de especias y/o frutos secos, tostados, miel, y notas oxidativas […] Complejo, y más o menos dulce según su contenido de azúcares.')],
        'steps': [{'term': 'White', 'min_natural_alcohol': 10, 'min_total_alcohol': 11, 'src': 'Blanco ≥11,0 […] graduación alcohólica volumétrica natural igual o superior al 10% vol. para los vinos'}, {'term': 'Rosé', 'min_natural_alcohol': 10, 'min_total_alcohol': 11.5, 'src': 'Rosado ≥11,5'}, {'term': 'Red', 'min_natural_alcohol': 10, 'min_total_alcohol': 12, 'src': 'Tinto ≥12,0'},
                  {'term': 'Garnacha (sweet strong wine)', 'min_natural_alcohol': 12, 'min_total_alcohol': 15.5, 'src': 'encabeza con alcohol vínico hasta llegar a un mínimo de 15,5% vol.'}, {'term': 'Other strong wines', 'min_natural_alcohol': 12, 'min_total_alcohol': 15, 'src': 'Rancio ≥15 Mistela blanca ≥15 Mistela negra ≥15 […] Vino dulce natural ≥15 Vimblanc ≥15'}],
        'somm_notes': 'Alcohol figures are the minimums in the finished wine.',
    },
    # ---- chunk 2 ----
    'es-valdeorras': {
        'spec': VA_PC, 'body': 'Consejo Regulador de la Denominación de Origen Valdeorras',
        'year': (1945, 'The regulatory council gives 1945, by ministerial decree. The current rule book says that the wines were declared protected as a denomination of origin in 1957. The two official sources differ.', [VA_H, VA_PC]),
        'history': ('The Romans came here for gold and brought the vine with them. A grape seed from the 4th century, found near Vilamartín, shows that vines grew here. More than 1,000 small old cellars, called “covas”, are still in the area. In 1882 the vine pest phylloxera destroyed thousands of hectares, and growers replanted with vines that gave big crops but plain wine. From the 1970s the “Revival” programme brought the local grapes back, above all Godello, which had almost been lost.',
                    [(1882, 'Phylloxera destroys the vineyards'), (1945, 'Valdeorras is recognised by ministerial decree'), (1974, 'The idea of the “Revival” programme for local grapes is born'), (2024, 'Current rule book')], [VA_H, VA_PC]),
        'wine': ('White wines are pale yellow, with green or amber tints. They have clear, strong fruit, and are balanced and long. Godello is the leading grape. Its wines have good structure, and a natural acidity that keeps them fresh and elegant.\n\nReds are deep purple-cherry to ruby. They smell of red fruit and are balanced and long. Mencía is the main red grape.\n\nRosés are pink to cherry red, with red fruit.\n\nA rare sweet wine, Tostado, is made from grapes dried under cover for at least 30 days. It has fruit, honey, caramel and raisins. There is also sparkling wine, with fresh fruit.',
                 'En los blancos destaca la variedad godello, propia de la zona, que da lugar a vinos de colores amarillo-pálido con matices verdosos con aromas primarios limpios, afrutados de intensidad media. En boca se muestran perfectamente estructurados, con una acidez natural que los hace frescos y elegantes, resultando vinos plenos, con postgusto largo y satisfactorio.'),
        'link': ('Valdeorras is the natural gateway to Galicia from the east. The river Sil crosses it from east to west, in a deep, bright valley of granite and slate. The slopes on the left bank are very steep. Those on the right are gentler. Many vines grow on terraces held up by walls.\n\nThere are five kinds of soil: slate, limestone, granite, clay with iron, and river soils. Slate is shallow and warm, and gives riper, more complex grapes. Limestone gives wines that age well. Granite gives more floral wines.\n\nThe climate is Mediterranean with Atlantic influence. Winters are cold and summers warm. Rainfall is 850 to 1,000 mm a year, and the vines grow at 300 to 700 metres.',
                 'Está moldeada por un profundo valle fértil y luminoso por el que discurre el río Sil, dominando un paisaje de granito y pizarra. […] El clima de la comarca es mediterráneo-oceánico (con influencia atlántica), con inviernos fríos, veranos cálidos y otoños y primaveras suaves, con temperaturas mínimas de 8 ºC y máximas de 33 ºC. La temperatura media es de 11 ºC y el índice de lluvias oscila entre los 850 y los 1.000 mm anuales.'),
        'list': [style('Valdeorras Godello', 'White wine from Godello alone', 'white', STILL, '100% Godello', [('godello', 'Godello')]),
                 style('Valdeorras Mencía', 'Red wine led by Mencía', 'red', STILL, 'At least 85% Mencía', [('mencia', 'Mencía')]),
                 style('Castes Nobres / Variedades Nobles (blanco)', 'White wine from the preferred local grapes', 'white', STILL, 'At least 85% preferred white grapes: Godello, Loureira, Treixadura, Dona Branca, Albariño, Torrontés and Lado', [('godello', 'Godello')]),
                 style('Castes Nobres / Variedades Nobles (tinto)', 'Red wine from the preferred local grapes', 'red', STILL, 'At least 85% preferred red grapes, such as Mencía, Merenzao, Brancellao, Sousón and Caíño tinto', [('mencia', 'Mencía')]),
                 style('Vino blanco', 'White wine', 'white', STILL), style('Vino tinto', 'Red wine', 'red', STILL), style('Vino rosado', 'Rosé wine', 'rose', STILL),
                 style('Valdeorras Espumoso', 'Quality sparkling wine', None, SPARK, 'White: at least 85% Godello', [('godello', 'Godello')]),
                 style('Valdeorras Tostado', 'Sweet wine from dried grapes, white or red', None, ['sweet'], 'Godello alone, or permitted red grapes', [('godello', 'Godello')])],
        'styles': {},
        'rules': {'ageing': [RULE('Tostado', 'Grapes dried under cover for at least 30 days; at most 40 litres of wine from 100 kg of dried grapes; no added sugar or alcohol'),
                             RULE('Producción controlada', 'Red wine or white Godello from registered low-yield vineyards; at least 12.5% alcohol'),
                             RULE('Barrica, Crianza, Reserva, Gran Reserva', 'For white and red wine aged in oak, as the general Spanish and EU rules set; Crianza, Reserva and Gran Reserva need at least 12.5% alcohol')],
                  'note': 'The figure above is for the other grapes. The preferred grapes, among them Godello and Mencía, may give at most 12,500 kg (90 hl) per hectare.'},
        'add': {'borracal': 'Caíño tinto', 'siria': 'Dona Branca', 'palomino-fino': 'Palomino', 'mouraton': 'Mouratón'}, 'resolved': ['Caíño Tinto N'],
        'grapes_note': 'The rule book also names Torrontés, a white Galician grape. Several different varieties carry that name, so it is not linked to one here.',
        'note': 'Read from the rule book of October 2024.',
        'summary': 'Pale whites with clear fruit, good structure and fresh acidity; reds with red fruit; a rare sweet wine, Tostado, with honey, caramel and raisins.',
        'tasting': [wine('Valdeorras Godello', 'White', 'white', 'still', 'pale yellow with green tints', 'clean fruit of medium intensity', 'good structure, fresh and elegant, with a long finish', 'colores amarillo-pálido con matices verdosos con aromas primarios limpios, afrutados de intensidad media. En boca se muestran perfectamente estructurados, con una acidez natural que los hace frescos y elegantes'),
                    wine('Vino tinto', 'Red', 'red', 'still', 'purple-cherry red to ruby, deep', 'intense red fruit', 'red fruit, balanced and long', 'Color desde rojo picota morado a rubí, limpio, brillante con capa. […] Aromas a frutos rojos con intensidad. […] equilibrado en su estructura y persistente.'),
                    wine('Vino rosado', 'Rosé', 'rose', 'still', 'pink to cherry red', 'red fruit', 'red fruit, long and balanced', 'Colores de rosáceos a rojo cereza, limpio y brillante. […] Aromas a frutos rojos'),
                    wine('Valdeorras Tostado', 'Sweet, from dried grapes', None, 'sweet', 'yellow with golden tints, or intense red with violet tints', 'fruit, with honey, caramel or raisins', 'balanced, sweet and long', 'recuerdo a miel, caramelo o uva pasificada, con intensidad. […] Equilibrado paso de boca con dulzor y persistencia.'),
                    wine('Valdeorras Espumoso', 'Sparkling', None, 'sparkling', 'yellow, cherry red or pink', 'fresh fruit', 'fruity, long and balanced, with well-blended bubbles', 'Afrutado, persistente, equilibrado en su estructura y con carbónico bien integrado.')],
        'steps': [{'term': 'White, red or rosé', 'min_total_alcohol': 10.5, 'src': 'Grado alcohólico volumétrico adquirido mínimo (en % vol.): 10,5'}, {'term': 'Godello, Mencía, Castes Nobres', 'min_total_alcohol': 11.5, 'src': 'Grado alcohólico volumétrico adquirido mínimo (en % vol): 11,5'},
                  {'term': 'Producción controlada, Crianza, Reserva, Gran Reserva', 'min_total_alcohol': 12.5, 'src': 'tendrán una graduación alcohólica mínima de 12,5.'}, {'term': 'Tostado and sparkling wine', 'min_total_alcohol': 11, 'src': 'Grado alcohólico volumétrico adquirido mínimo (en % vol): 11'}],
        'shares': [{'wine': 'Valdeorras Godello', 'grapes': [{'name': 'Godello', 'min': 100}], 'basis': 'blend', 'src': 'En los Valdeorras "godello" se empleará exclusivamente esta variedad'}, {'wine': 'Valdeorras Mencía', 'grapes': [{'name': 'Mencía', 'min': 85}], 'basis': 'blend', 'src': 'en los “mencía”, al menos un 85 % de dicha variedad.'},
                   {'wine': 'White sparkling wine', 'grapes': [{'name': 'Godello', 'min': 85}], 'basis': 'blend', 'src': 'Los espumosos blancos se elaborarán al menos con un 85% de godello.'}],
        'somm_notes': 'Alcohol figures are the minimums in the finished wine.',
    },
    'es-getariako-txakolina': {
        'spec': GE_PC, 'body': 'Consejo Regulador de la Denominación de Origen Getariako Txakolina',
        'year': (1989, 'Recognised in 1989. The national order with its rules is dated 6 April 1990. Since 2007 the area has covered the whole province of Gipuzkoa.', [GE_O, GE_PC]),
        'history': ('Vines were already protected here in the Middle Ages: the province’s laws of 1397 threatened anyone who destroyed them with death. By the 19th century the vines survived only near the coast, on about 250 hectares. New rules, foreign wines and vine diseases then almost ended them, and by the 1980s only 21 hectares were left. A few growers of Getaria and Zarautz saved the wine. It was recognised as a denomination of origin in 1989, and vines now cover 458 hectares.',
                    [(1397, 'Provincial laws protect the vines'), (1520, 'A court record names “chacolín”, the local wine'), (1989, 'Recognised as a denomination of origin'), (2007, 'The area grows to the whole of Gipuzkoa')], [GE_O, GE_D, GE_PC]),
        'wine': ('Almost all the wine is white. It is pale greenish yellow to gold. It smells fresh, of green fruit and plants. It has balanced acidity, a light sparkle and a slightly bitter finish.\n\nRosé is bright pink to fuchsia, with citrus, green fruit and tart red fruit.\n\nThe rare red smells of woodland fruit, blackberry and raspberry. It has light acidity and small bubbles.\n\nWhite wine fermented in barrel is yellow to gold, with notes of new wood.',
                 'Txakoli blanco: Fase visual: color amarillo verde pálido a dorado. Fase olfativa: fresco con aromas a frutas verdes, herbáceo. Fase gustativa: armónico con un toque de equilibrada acidez, fina sensación de carbónico con cierto postgusto amargo.'),
        'link': ('This is wine from the edge of the sea. The vines grow on slopes that are sheltered from the north-west wind and face the sun.\n\nThe Atlantic climate is mild, with no spring frost. It is also very wet: about 1,600 mm of rain a year, on 185 days. So most vines are trained on high pergolas. The bunches hang in the air, away from the damp ground, and growers remove leaves so that the grapes ripen well.\n\nThe rain explains the fresh acidity of the wine. In early autumn, warm, dry winds from the south help the grapes to ripen. The wine rests on its yeast and keeps some of the gas from its fermentation, which gives the light sparkle.',
                 'La acidez en tartárico superior a 7 gr./l. es debida principalmente a la alta pluviometría de la zona con 1.600 mm anuales […] En este tipo de formación en parral, los racimos quedan colgando, aireados y alejados de la humedad del suelo, de cara a conseguir una óptima maduración. […] Tradicionalmente se ha elaborado sobre las propias lías con un control de la temperatura en todo el proceso, conservando parte del CO2 natural producto de la fermentación.'),
        'list': [style('Txakoli blanco', 'White wine, fresh and lightly sparkling', 'white', STILL, 'Mainly Hondarrabi Zuri; the other permitted grapes fill at most 20% of a winery’s vineyards', [('courbu-blanc', 'Hondarrabi Zuri')]),
                 style('Txakoli blanco fermentado en barrica', 'White wine fermented in barrel', 'white', STILL, 'The rules for white Txakoli', [('courbu-blanc', 'Hondarrabi Zuri')]),
                 style('Txakoli rosado', 'Rosé wine', 'rose', STILL, 'At least 50% Hondarrabi Beltza', [('ondarrabi-beltza', 'Hondarrabi Beltza')]), style('Txakoli tinto', 'Red wine', 'red', STILL, None, [('ondarrabi-beltza', 'Hondarrabi Beltza')]),
                 style('Vendimia tardía', 'Late-harvest wine from very ripe grapes', None, ['sweet'], 'At least 12% alcohol'), style('Espumoso', 'Sparkling wine made in the area’s own wineries', None, SPARK)],
        'styles': {},
        'rules': {'ageing': [RULE('Wine with a grape name', 'At least 85% of that grape, which must be Hondarrabi Zuri or Hondarrabi Beltza'), RULE('Fermentado en barrica', 'The juice must ferment in barrels'), RULE('Vendimia tardía', 'Late harvest: very ripe grapes and at least 12% alcohol')],
                  'note': 'The council may raise the yield limit by up to 25% in a given year. All wine must be bottled in the area. The rule book sets no ageing times.'},
        'note': 'Read from the rule book on the regulatory council’s website. Its text carries no date.',
        'summary': 'Pale, fresh white wine with green fruit, lively acidity, a light sparkle and a slightly bitter finish.',
        'tasting': [wine('Txakoli blanco', 'White', 'white', 'still', 'pale greenish yellow to gold', 'fresh, with green fruit and plants', 'balanced acidity, a light sparkle, a slightly bitter finish', 'color amarillo verde pálido a dorado […] fresco con aromas a frutas verdes, herbáceo […] armónico con un toque de equilibrada acidez, fina sensación de carbónico con cierto postgusto amargo.'),
                    wine('Txakoli rosado', 'Rosé', 'rose', 'still', 'bright pink to fuchsia', 'citrus and green fruit', 'tart red fruit and a light sparkle', 'tonos rosados a fucsia, brillante, cristalino […] notas cítricas, frutas verdes […] armonioso con recuerdos a frutas rojas ácida, sensación carbónico'),
                    wine('Txakoli tinto', 'Red', 'red', 'still', 'garnet red with small bubbles', 'woodland fruit, blackberry, raspberry', 'light acidity and a light sparkle', 'rojos-granate, apreciándose pequeñas burbujas de carbónico […] aromas a frutos del bosque, mora, frambuesa […] ligera acidez y presencia de carbónico'),
                    wine('Txakoli blanco fermentado en barrica', 'White, fermented in barrel', 'white', 'still', 'yellow to gold', 'medium intensity', 'balanced, with new wood', 'amarillo a tonos dorados […] intensidad media […] equilibrado con notas de madera nueva')],
        'steps': [{'term': 'All wines', 'min_total_alcohol': 9.5, 'src': 'Graduación alcohólica adquirida mínima: 9,5 % vol'}, {'term': 'Vendimia tardía', 'min_total_alcohol': 12, 'src': 'vendimia tardía […] con una graduación alcohólica adquirida (mínima) de 12% vol.'}],
        'shares': [{'wine': 'Rosé', 'grapes': [{'name': 'Hondarrabi Beltza', 'min': 50}], 'basis': 'blend', 'src': 'La elaboración de vinos rosados se efectuará con un mínimo del 50% de la variedad tinta recomendada en este Pliego de Condiciones.'}],
        'somm_notes': 'The rule book says that the usual strength is 11% to 11.5% alcohol.',
    },
    'es-conca-de-barbera': {
        'spec': CO_PC, 'body': 'Consejo Regulador de la Denominación de Origen Conca de Barberà',
        'year': (1985, 'The first rules were approved by the Catalan government on 19 November 1985. The Spanish ministry confirmed them on 14 December 1989.', [CO_D]),
        'history': ('Wine jars from Roman times were found in this basin. In the 12th century the monks of Poblet and the Knights Templar taught growers how to make better wine. Exports to northern Europe and America later made the vine almost the only crop. When the vine pest phylloxera struck, growers joined forces. In 1894 they founded a union at Barberà to make wine together, and in 1903 they built the first cooperative winery in Spain. The fine wineries of 1912 to 1919 are known as “wine cathedrals”.',
                    [(1894, 'Growers at Barberà join to make wine together'), (1903, 'First purpose-built cooperative winery in Spain'), (1985, 'First rules of the denomination of origin'), (1989, 'Confirmed for the whole of Spain')], [CO_H, CO_PC, CO_D]),
        'wine': ('Young whites are light and fresh, with fruit and flowers. Those from the barrel are richer, with vanilla or toast.\n\nRosés are bright red to onion-skin, with clear fruit and flowers. They are light and fresh.\n\nYoung reds are light and tasty, with clean fruit. Barrel-aged reds are rounder and longer, with vanilla, toast and spice.\n\nThe local red grape Trepat gives rosé, red and pink sparkling wines with a character of their own.\n\nSparkling wines are fresh and creamy. There are also sweet strong wines, with raisins, honey and ripe fruit.',
                 'Vino blanco: […] En boca es ligero y fresco, en su versión de vino joven […] Vino rosado: […] En nariz será franco, con intensas notas frutales y/o florales en su juventud […] Vino tinto: […] Los jóvenes serán sabrosos y ligeros en boca. […] Como la variedad trepat es autóctona y prácticamente exclusiva de la Conca de Barberà ha servido tradicionalmente para elaborar vinos rosados y tintos, espumosos de calidad rosados y de aguja rosados con una personalidad única.'),
        'link': ('“Conca” means basin. The rivers Francolí and Anguera carved this one out, and mountains ring it on every side.\n\nThe climate is between that of the mild coast and that of the harsher inland plain. Damp, mild winds reach it through a gap in the hills. Winters are cold and summers not too hot, and nights are much cooler than days. Rainfall is 450 to 550 mm a year.\n\nThere are three kinds of land. The centre has chalky clay, which gives body. River terraces with many pebbles give softer whites and rosés. Slate on the slopes of the Prades mountains gives reds more colour and structure.',
                 'Conca de Barberà, como bien dice su nombre, es una depresión excavada en las rocas blandas del margen oriental de la depresión del Ebro […] Los cursos fluviales que han excavado la zona son el Francolí y su afluente, el Anguera. […] Este hecho hace que exista un diferencial térmico notable entre el día y la noche, con unos inviernos fríos y unos veranos no demasiado calurosos.'),
        'list': [style('Vino blanco', 'White wine', 'white', STILL, None, [('viura', 'Macabeo'), ('parellada', 'Parellada')]), style('Vino blanco brisado', 'White wine fermented with the grape skins', 'white', STILL),
                 style('Vino rosado', 'Rosé wine', 'rose', STILL, None, [('trepat', 'Trepat')]), style('Vino tinto', 'Red wine', 'red', STILL, None, [('trepat', 'Trepat')]),
                 style('Vino espumoso de calidad', 'Sparkling wine, by the traditional or the ancestral method', None, SPARK), style('Vino de aguja', 'Lightly sparkling wine', None, ['semi-sparkling']),
                 style('Vino dulce natural, Mistela', 'Sweet strong wine', None, FORT), style('Vino rancio', 'Dry strong wine aged in wood in contact with air', None, OXI)],
        'styles': {},
        'rules': {'ageing': [RULE('Crianza', 'Red: 24 months, at least 6 in oak. White and rosé: 18 months, at least 6 in oak'), RULE('Reserva', 'Red: 36 months, at least 12 in oak. White and rosé: 24 months, at least 6 in oak'), RULE('Gran Reserva', 'Red: 60 months, at least 24 in oak and 36 in bottle'), RULE('Quality sparkling wine', 'At least 9 months on the lees')],
                  'note': 'The oak barrels for Crianza, Reserva and Gran Reserva may hold at most 330 litres. Ageing is counted from 1 December of the harvest year.'},
        'add': {'muscat-a-petits-grains-blancs': 'Moscatel de grano menudo', 'muscat-of-alexandria': 'Moscatel de Alejandría', 'carignan-noir': 'Samsó', 'garro': 'Garró (Mandó)', 'tempranillo-tinto': 'Ull de Llebre', 'chenin-blanc': 'Chenin'},
        'grapes_note': 'The rule book also permits the rare red grape Querol, which has no page in this atlas yet.',
        'note': 'Read from the 2024 version of the rule book (amendment 5).',
        'summary': 'Light, fresh whites and rosés with fruit and flowers; light young reds, and rounder barrel-aged reds with vanilla, toast and spice.',
        'tasting': [wine('Vino rosado', 'Rosé', 'rose', 'still', 'bright red with violet tints to onion skin', 'intense fruit and flowers', 'balanced, fresh and light', 'el color podrá oscilar entre el rojo vivo con matices violáceos y los tonos de piel de cebolla […] con intensas notas frutales y/o florales en su juventud […] Equilibrado en boca fresco y ligero.'),
                    wine('Vino tinto', 'Red', 'red', 'still', 'deep cherry with a violet rim to ruby', 'clean fruit; vanilla, toast and spice with age', 'young: tasty and light; aged: round, soft and longer', 'Presentará aromas limpios e intensos, claramente frutales los jóvenes, y con más toques avainillados, tostados y sazonados […] Los jóvenes serán sabrosos y ligeros en boca. Redondos suaves, estructurados y con más persistencia los que fermentan y/o tienen un envejecimiento en barrica.'),
                    wine('Vino blanco', 'White', 'white', 'still', 'pale greenish yellow to deep gold', 'fruit and flowers; vanilla or toast from wood', 'young: light and fresh; barrel-aged: richer', 'Con notas frutales y/o florales cuando sea joven […] En boca es ligero y fresco, en su versión de vino joven, y más untuoso'),
                    wine('Vino espumoso de calidad', 'Sparkling', None, 'sparkling', None, 'fresh fruit', 'fresh, creamy and balanced', 'Presentan aromas frescos y de fruta […] En boca son frescos, cremosos y tienen un buen equilibrio entre dulzura, acidez y alcohol.'),
                    wine('Vino dulce natural, Mistela', 'Sweet strong wine', None, 'fortified', None, 'raisins, honey, ripe fruit', 'warm, silky and long', 'Son vinos sedosos con aromas a pasas, miel, frutas maduras […] En boca acostumbran a ser cálidos, untosos y persistentes.'),
                    wine('Vino rancio', 'Aged in contact with air', None, 'fortified', 'amber with copper glints', 'toasted nuts', 'dry and intense', 'De colores ámbar con reflejos de cobre. Con aromas y sabor a frutos secos tostados. En boca son secos e intensos.')],
        'steps': [{'term': 'White and rosé', 'min_total_alcohol': 10, 'src': 'Blanc 10 10 […] Rosat 10 10'}, {'term': 'Red', 'min_total_alcohol': 10.5, 'src': 'Negre 10,5 10,5'},
                  {'term': 'Red Crianza', 'min_ageing_months': 24, 'wood_months': 6, 'src': 'Crianza: el proceso de envejecimiento para los vinos tintos será de veinticuatro meses (dos años), con una permanencia mínima de seis meses en barrica de madera de roble'},
                  {'term': 'Red Reserva', 'min_ageing_months': 36, 'wood_months': 12, 'src': 'Reserva: el proceso de envejecimiento para los vinos tintos no será inferior a los treinta y seis meses (tres años), con una permanencia mínima de doce meses en barrica'},
                  {'term': 'Red Gran Reserva', 'min_ageing_months': 60, 'wood_months': 24, 'bottle_months': 36, 'src': 'Gran reserva: […] no será inferior a los 60 meses (cinco años), con una permanencia mínima de veinticuatro meses en barrica de madera de roble […] y un envejecimiento en botella, como mínimo, de treinta y seis meses.'},
                  {'term': 'Sparkling wine', 'min_total_alcohol': 9.5, 'min_ageing_months': 9, 'src': 'una duración de nueve meses de envejecimiento, contado desde la fecha del tiraje hasta el degüelle'}],
        'somm_notes': 'White and rosé Crianza and Reserva have shorter times, given under the legal rules.',
    },
    # ---- chunk 3 ----
    'it-montefalco': {
        'spec': MF_PC, 'body': 'Consorzio Tutela Vini Montefalco',
        'year': (1979, 'Approved as a DOC by decree of 30 October 1979.', [MF_PC]),
        'history': ('Vines on this hill are recorded as early as 1088. From the first half of the 14th century, town laws protected them. In 1622 a cardinal even threatened anyone who cut a vine with the gallows. At a wine show in 1925, Montefalco was called the most important wine town in Umbria. The wine became a DOC in 1979.',
                    [(1088, 'First record of land planted with vines'), (1622, 'Cutting a vine may be punished with the gallows'), (1925, 'Named the leading wine town of Umbria'), (1979, 'Montefalco becomes a DOC'), (2023, 'Current rule book')], [MF_PC]),
        'wine': ('Montefalco Rosso is a blend led by Sangiovese, with support from powerful Sagrantino. It is deep, bright ruby with violet tints. It smells of woodland fruit, raspberry and blueberry, with vanilla from the wood. It is full and slightly tannic. Kept well, it can develop in bottle for five years or more.\n\nThe Riserva is intense and fruity, sometimes with spice and balsamic notes. It has good structure and a long finish.\n\nBianco is straw yellow. It smells of yellow fruit, citrus, tropical fruit and flowers. It is fresh and savoury, with a pleasant slight bitterness at the end.\n\nGrechetto smells of apple, pear and peach, with hawthorn flowers. It is fresh, with good structure and a slight bitterness. Both whites are good young and keep for two or three years.',
                 'Il Montefalco Rosso è un blend che vede come protagonista il Sangiovese sostenuto dalla struttura possente del Sagrantino, il vitigno protagonista del territorio. […] L’aroma è molto persistente al naso con tipici sentori di frutti di bosco, lampone e mirtillo che si legano perfettamente con la vaniglia data dal legno. Il gusto è pieno e leggermente tannico. Il “Montefalco” rosso è un vino con capacità di invecchiamento che può evolvere in bottiglia, se ben conservato, per 5 e più anni.'),
        'link': ('The area lies in the centre of Umbria. It covers all of the town of Montefalco and part of four towns nearby. The hills are gentle, and vines grow at 220 to 472 metres.\n\nSummers are hot but not sticky. Winters are fairly cold and rainy. Rainfall is 750 to 1,300 mm a year, mostly in autumn.\n\nMost vines grow on chalky clay with few stones. The soil holds water well, so the vines can stand dry summers. Harvest is usually late, because the local grapes ripen slowly.',
                 'La fascia altimetrica di coltivazione oscilla tra i 220 ed i 472 metri dei rilievi collinari più elevati […] Il clima presenta caratteri sostanzialmente mediterranei – sub continentali, con estati calde ma non afose e inverni abbastanza freddi e discretamente piovosi. […] i terreni maggiormente coltivati a vite all’interno dell’areale sono di chiara matrice argilloso calcarea, con una presenza di scheletro comunque contenuta.'),
        'list': [style('Montefalco Rosso', 'Red wine, aged at least 18 months', 'red', STILL, '60–80% Sangiovese and 10–25% Sagrantino; other red grapes allowed in Umbria may join', [('sangiovese', 'Sangiovese'), ('sagrantino', 'Sagrantino')]),
                 style('Montefalco Rosso Riserva', 'Red wine, aged at least 30 months, 12 of them in wood', 'red', STILL, 'As for Montefalco Rosso', [('sangiovese', 'Sangiovese'), ('sagrantino', 'Sagrantino')]),
                 style('Montefalco Bianco', 'White wine', 'white', STILL, 'At least 50% Trebbiano Spoletino; other white grapes allowed in Umbria may join', [('trebbiano-spoletino', 'Trebbiano Spoletino')]),
                 style('Montefalco Grechetto', 'White wine led by Grechetto', 'white', STILL, 'At least 85% Grechetto')],
        'styles': {}, 'add': {'sangiovese': 'Sangiovese'}, 'principal': ['sangiovese', 'sagrantino', 'trebbiano-spoletino'],
        'rules': {'max_yield_hl_ha': 84, 'max_yield_kg_ha': 12000, 'ageing': [RULE('Rosso', 'At least 18 months; on sale from 1 May of the second year after the harvest'), RULE('Rosso Riserva', 'At least 30 months, 12 in wood; on sale from 1 May of the third year after the harvest')],
                  'note': 'The figure above is for the whites. Reds may give at most 11,000 kg (77 hl) per hectare. Ageing is counted from 1 November of the harvest year.'},
        'note': 'Read from the rule book of 2023. It changed the white: older texts still describe a blend led by Grechetto.',
        'summary': 'Reds led by Sangiovese with powerful Sagrantino: woodland fruit, raspberry and vanilla, full and slightly tannic. Fresh, savoury whites.',
    },
    'it-cerasuolo-di-vittoria': {
        'spec': CV_PC, 'body': 'Consorzio di tutela Cerasuolo di Vittoria DOCG e Vittoria DOC',
        'year': (1973, 'DOC by decree of 29 May 1973; raised to DOCG by decree of 13 September 2005. The ministry confirmed the consortium in its role on 29 May 2023.', [CV_PC, CV_GU]),
        'history': ('Greek settlers brought the vine to this part of Sicily. A rolled lead sheet from the 3rd century BC records the sale of a vineyard here, to a woman who owned a wine shop. In 1606 Vittoria Colonna Henriquez, Countess of Modica, decided to found the town of Vittoria. She gave the first 75 settlers a hectare of land each, on condition that they planted another with vines. By 1860 the area exported 300,000 hectolitres. The vine pest phylloxera then ruined thousands of small growers. Lighter, fragrant table wines followed, the forerunners of today’s Cerasuolo.',
                    [(1606, 'The town of Vittoria is founded; settlers must plant vines'), (1860, 'Exports reach 300,000 hectolitres'), (1973, 'Recognised as a DOC'), (2005, 'Raised to DOCG')], [CV_PC]),
        'wine': ('Cerasuolo di Vittoria is a dry red wine. It is cherry red to violet, and smells of flowers and fruit.\n\nCerasuolo di Vittoria Classico is cherry red, turning to garnet. It smells of cherry. With age it can also show dried plum, chocolate, leather and tobacco.\n\nBoth are full, soft and balanced.',
                 '«Cerasuolo di Vittoria»: colore: da rosso ciliegia a violaceo; odore: da floreale a fruttato; sapore: secco, pieno, morbido, armonico; «Cerasuolo di Vittoria Classico»: colore: rosso ciliegia tendente al granato; odore: di ciliegia, che nei vini invecchiati può tendere anche a note sensoriali di prugna secca, cioccolato, cuoio, tabacco; sapore: secco, pieno, morbido, armonico;'),
        'link': ('The area lies in south-east Sicily, between the Mediterranean and the Iblei hills. There is a coastal strip, a middle belt at 200 to 350 metres, and higher hills above that.\n\nThe climate is hot and dry, with almost no rain in summer. In July and August, days are much hotter than nights, most of all in the middle belt.\n\nBright red, shallow earth rich in iron lies over chalky rock. Where the two meet, the roots find a little coolness and water. This helps the grapes to ripen without stress. Harvest on the coast comes two to three weeks before harvest in the high hills.',
                 'I suoli che si formano sui calcarei sono infatti, quasi sempre , poco profondi , di colore rosso vivo, ricchi di ferro e di minerali metallici; le radici della vite si approfondiscono sino a raggiungere il calcare ed, al contatto fra questo e la terra rossa , trovano un po’ di frescura e un grado maggiore di umidità'),
        'list': [style('Cerasuolo di Vittoria', 'Red wine', 'red', STILL, '50–70% Nero d’Avola and 30–50% Frappato', [('calabrese', "Nero d'Avola"), ('frappato-di-vittoria', 'Frappato')]),
                 style('Cerasuolo di Vittoria Classico', 'Red wine, released later', 'red', STILL, '50–70% Nero d’Avola and 30–50% Frappato', [('calabrese', "Nero d'Avola"), ('frappato-di-vittoria', 'Frappato')])],
        'styles': {}, 'principal': ['calabrese', 'frappato-di-vittoria'],
        'rules': {'ageing': [RULE('Cerasuolo di Vittoria', 'On sale from 1 June of the year after the harvest'), RULE('Classico', 'On sale from 31 March of the second year after the harvest')]},
        'note': 'Read from the rule book as amended in 2020.',
        'summary': 'Cherry-red wine that smells of strawberry, cherry and flowers; dry, full and soft. Aged Classico can show dried plum, chocolate and leather.',
    },
    'it-gavi': {
        'spec': GA_PC, 'body': 'Consorzio Tutela del Gavi',
        'year': (1974, 'DOC by decree of 26 June 1974; raised to DOCG by decree of 29 July 1998.', [GA_PC]),
        'history': ('A document of 3 June 972 records that the bishop of Genoa rented out vineyards at Gavi. The first mention of vines “all of Cortese” dates from 1659, in letters between the castle of Montaldeo and the Marquis Doria. In 1782 the marquis planned to ship the wine to South America. Great families of Genoa had summer homes here, and the white wine went well with their fish dishes. A guide of 1924 already spoke of “whites of the Gavi type”.',
                    [(972, 'Vineyards at Gavi are rented out by the bishop of Genoa'), (1659, 'First mention of vines “all of Cortese”'), (1974, 'Recognised as a DOC'), (1998, 'Raised to DOCG'), (2021, 'Current rule book')], [GA_T, GA_D, GA_D2, GA_PC]),
        'wine': ('Gavi is a white wine from Cortese alone. It is straw yellow, with a delicate scent. The taste is dry, fresh and balanced.\n\nThere are still, lightly sparkling and fully sparkling wines. The Riserva is aged for a year. A sparkling Riserva, made by the classic method, ages for two years.',
                 'Tipologia tranquillo: colore: giallo paglierino più o meno intenso; odore: caratteristico, delicato; sapore: secco, gradevole, di gusto fresco ed armonico;'),
        'link': ('Gavi lies in the far south-east of Piedmont, where the great plain meets the mountains and the sea is not far away.\n\nWinters are long and cold, often with snow. Summers are cooler and windier than on the plain nearby.\n\nThere are three bands of land: red earth, then layers of marl and sandstone, then white clay marl in the south. The mix gives the Cortese grape its different shades. Vines on the valley floor are not allowed.',
                 'Il clima può essere considerato di transizione, moderatamente continentale e caratterizzato da inverni lunghi e rigidi, con nevicate abbastanza frequenti ed abbondanti […] la stagione estiva, in compenso, rispetto alla vicina area sub-padana, è più fresca e ventilata. […] Il terroir dal punto di vista geologico si divide in tre fasce: le terre rosse, un’alternanza di marne e arenarie, e una terza fascia nella parte meridionale, composta da marne argillose bianche.'),
        'list': [style('Gavi Tranquillo', 'Still white wine', 'white', STILL, '100% Cortese', [('cortese', 'Cortese')]), style('Gavi Frizzante', 'Lightly sparkling white wine', 'white', ['semi-sparkling'], '100% Cortese', [('cortese', 'Cortese')]),
                 style('Gavi Spumante', 'Sparkling white wine, bone dry to off-dry', 'white', SPARK, '100% Cortese', [('cortese', 'Cortese')]), style('Gavi Riserva', 'White wine, aged at least 1 year, 6 months of it in bottle', 'white', STILL, '100% Cortese', [('cortese', 'Cortese')]),
                 style('Gavi Riserva Spumante Metodo Classico', 'Classic-method sparkling wine, aged at least 2 years, 18 months of it on the lees', 'white', SPARK, '100% Cortese', [('cortese', 'Cortese')])],
        'styles': {},
        'rules': {'ageing': [RULE('Riserva', 'At least 1 year, 6 months of it in bottle'), RULE('Riserva Spumante Metodo Classico', 'At least 2 years, 18 months of it on the lees in bottle')],
                  'note': 'Riserva wines have a lower yield limit: 45.5 hl per hectare, the producers’ body says. Ageing is counted from 15 October after the harvest.'},
        'note': 'Read from the rule book of 2021. A single vineyard (“vigna”) may be named under extra rules.',
        'summary': 'Straw-yellow, delicate white wine with fresh fruit, white flowers, citrus and bitter almond; dry, fresh and balanced.',
    },
}
# well-known names that must find the page first
REGION_NAMES = {'es-getariako-txakolina': ['Txakoli', 'Txakolina', 'Chacolí', 'Txakoli de Getaria', 'Getaria']}
KNOWN_AS = {'borracal': ['Caíño', 'Caíño Tinto', 'Borraçal'], 'courbu-blanc': ['Hondarrabi Zuri', 'Ondarrabi Zuri', 'Hondarribi Zuri', 'Courbu Blanc'], 'viura': ['Macabeo', 'Viura', 'Macabeu'], 'xarello': ['Xarel·lo', 'Xarello', 'Pansa Blanca']}


def specification(rid, x):
    """Wines, tasting words and steps read again from the current rule book instead of the older single document."""
    p = f'data/wines/{rid}.json'
    w = load(p)
    if x.get('list'):
        w['styles']['list'] = json.loads(json.dumps(x['list']))
        w['styles']['sources'] = [s for s in w['styles']['sources'] if s['url'] == x['spec']['url']]
        (ROOT / p).write_text(json.dumps(w, ensure_ascii=False, separators=(',', ':')))
        ix = load('data/web/wines.json')
        ix[rid]['s'] = len(x['list'])
        (ROOT / 'data/web/wines.json').write_text(json.dumps(ix, ensure_ascii=False, separators=(',', ':')))
    if x.get('tasting'):
        p = f'data/somm/{rid}.json'
        s = load(p)
        s['source'] = {**{k: v for k, v in x['spec'].items() if k != 'tier'}, 'lang': rid[:2]}
        s['wines'], s['ladder'] = x['tasting'], x['steps']
        s.pop('shares', None)
        if x.get('shares'):
            s['shares'] = x['shares']
        (ROOT / p).write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')))


def norm(t):
    t = ''.join(c for c in unicodedata.normalize('NFD', t.lower()) if not unicodedata.combining(c))
    return re.sub(r'[^a-z0-9]+', ' ', t).strip()


def names():
    d = load('data/grapes/borracal.json')  # the accent was on the wrong letters
    d['display_name'] = 'Caíño Tinto'
    (ROOT / 'data/grapes/borracal.json').write_text(json.dumps(d, ensure_ascii=False, indent=1))
    for f in ('data/grapes/index.json', 'data/web/grapes.json'):
        (ROOT / f).write_text((ROOT / f).read_text().replace('"Caiño tinto"', '"Caíño Tinto"'))
    search = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in search}
    by['grape', 'borracal']['t'] = 'Caíño Tinto'
    for gid, ns in KNOWN_AS.items():
        e = by['grape', gid]
        e['a'] = sorted({*e.get('a', []), *[n for n in ns if n != e['t']]})
        e['n'] += [k for k in (norm(n) for n in ns) if k not in e['n']]
    for rid, ns in REGION_NAMES.items():
        e = by['region', rid]
        e['n'] += [k for k in (norm(n) for n in ns) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(search, ensure_ascii=False, separators=(',', ':')))


def run(areas):
    for rid, x in areas.items():
        specification(rid, x)
        x.setdefault('somm_notes', load(f'data/somm/{rid}.json').get('notes'))
        b8.apply(rid, x)
        if x.get('principal'):
            d = load(f'data/regions/{rid}.json')
            d['grapes']['principal'] = x['principal']
            d['grapes']['principal_source'] = x['spec']
            (ROOT / f'data/regions/{rid}.json').write_text(json.dumps(d, ensure_ascii=False, indent=1))
        if x.get('resolved'):
            d = load(f'data/regions/{rid}.json')
            d['grapes']['unresolved'] = [u for u in d['grapes']['unresolved'] if u['name'] not in x['resolved']]
            (ROOT / f'data/regions/{rid}.json').write_text(json.dumps(d, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    run(R)
    names()
    print(len(R), 'regions')
