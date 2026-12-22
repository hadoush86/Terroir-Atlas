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
        'add': {'garnacha-roja': 'Garnacha roja'},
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
    # ---- chunk 3 ----
}
# well-known names that must find the page first
REGION_NAMES = {}
KNOWN_AS = {'viura': ['Macabeo', 'Viura', 'Macabeu'], 'xarello': ['Xarel·lo', 'Xarello', 'Pansa Blanca']}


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
    search = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in search}
    for gid, ns in KNOWN_AS.items():
        e = by['grape', gid]
        e['a'] = sorted({*e.get('a', []), *[n for n in ns if n != e['t']]})
        e['n'] += [k for k in (norm(n) for n in ns) if k not in e['n']]
    for rid, ns in REGION_NAMES.items():
        e = by['region', rid]
        e['n'] += [k for k in (norm(n) for n in ns) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(search, ensure_ascii=False, separators=(',', ':')))


if __name__ == '__main__':
    for rid, x in R.items():
        specification(rid, x)
        b8.apply(rid, x)
    names()
    print(len(R), 'regions')
