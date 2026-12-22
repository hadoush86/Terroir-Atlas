"""Batch 7 (Germany and Austria, 22 Dec 2026): region, wine-list and grape-record facts read from the official texts and wine bodies.

Same job as batch6_france.py. The machine translations of the German official texts are replaced by plain English ones made
for the atlas; the German stays next to them. German rules follow the product specifications published by the BLE.
Safe to run again: every value is set, not appended. Run after build_regions/build_wines and before build_curated.
"""
import json, re, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
ACC = '2026-12-22'
S = lambda url, title, pub, tier='official': {'url': url, 'title': title, 'publisher': pub, 'accessed': ACC, 'tier': tier}
DWI = 'Deutsches Weininstitut (Wines of Germany)'
AREA = lambda n, slug, name: S(f'https://www.winesofgermany.com/our-regions/growing-area/{n}/{slug}', f'{name} (growing area)', DWI)
BLE = lambda name, date: S('https://www.ble.de/SharedDocs/Downloads/DE/Ernaehrung-Lebensmittel/EU-Qualitaetskennzeichen/Wein/Antraege/Bestimmte_Anbaugebiete/01_Produktspezifiaktion_Anbaugebiete/'
                           f'Produktspezifikation_{name}.pdf?__blob=publicationFile', f'Produktspezifikation {name} (file of {date})', 'Bundesanstalt für Landwirtschaft und Ernährung (BLE)')
PYR = S('https://www.winesofgermany.com/our-wine/quality-standards/quality-standard/462/new-origin-pyramid-for-qualit%C3%A4t-and-pr%C3%A4dikat-wines', 'New origin pyramid for Qualität and Prädikat wines', DWI)
VDP = S('https://www.vdp.de/de/die-weine/klassifikation', 'VDP.Klassifikation', 'VDP.Die Prädikatsweingüter')
STYLE_TAIL = ' Style names are as the specification gives them; the English labels and grape rules are our translation.'
PRAED = {'Prädikatswein': 'Wine with a Prädikat (ripeness level); no enrichment allowed'}
Oe = lambda term, v: {'term': term, 'value': v, 'unit': 'Oechsle'}
AP = 'Every wine must first pass an official test, and its test number (A.P. number) goes on the label.'
VDP_NOTE = 'The VDP growers’ association also has a classification of its own (VDP.Grosse Lage, Erste Lage, Ortswein, Gutswein). It is a private rule of the association, not wine law.'
SINGLE = lambda grapes: f'A single-vineyard name may be used only when at least 85% of the wine comes from {grapes}. For Beerenauslese, Trockenbeerenauslese and Eiswein every permitted grape will do.'


def load(p):
    return json.loads((ROOT / p).read_text())


SPEC = {'de-rheingau': BLE('Rheingau', '2011'), 'de-pfalz': BLE('Pfalz', '5 November 2025'), 'de-nahe': BLE('Nahe', '19 November 2025'),
        'de-franken': BLE('Franken', '30 July 2025'), 'de-baden': BLE('Baden', '4 December 2026'), 'de-ahr': BLE('Ahr', '2011')}
RG, PF, NA_ = AREA(69, 'rheingau', 'Rheingau'), AREA(68, 'pfalz', 'Pfalz'), AREA(73, 'nahe', 'Nahe')
PF_HIS = S('https://www.pfalz.de/wein/weinreisen/weinanbaugebiet-pfalz/weingeschichte', 'Weingeschichte der Pfalz', 'Pfalzwein (pfalz.de)')
NA_HIS = S('https://www.weinland-nahe.de/de/unsere-nahe/geschichte/index.html', 'Unsere Nahe: Geschichte', 'Weinland Nahe e.V.')
FR_, BD, AH = AREA(66, 'franken', 'Franken'), AREA(65, 'baden', 'Baden'), AREA(64, 'ahr', 'Ahr')
VDP_FR = S('https://www.vdp.de/de/die-weine/die-vdp-regionen/franken', 'VDP.Franken', 'VDP.Die Prädikatsweingüter')
DWI_SI = S('https://www.winesofgermany.com/our-wine/grape-varieties/grape-variety/108/silvaner', 'Silvaner (grape variety)', DWI)
DWI_PN = S('https://www.winesofgermany.com/our-wine/grape-varieties/grape-variety/94/sp%C3%A4tburgunder-pinot-noir', 'Spätburgunder / Pinot Noir (grape variety)', DWI)
Vol = lambda term, v: {'term': term, 'value': v, 'unit': '% vol'}
LEVELS = {'Qualitätswein': 'Quality wine from this area', 'Beerenauslese': 'Sweet wine from selected, very ripe berries', 'Trockenbeerenauslese': 'Very sweet wine from selected, shrivelled berries',
          'Eiswein': 'Ice wine, pressed from frozen grapes', 'Sekt b.A. (Sekt bestimmter Anbaugebiete)': 'Quality sparkling wine from this area', 'Winzersekt': 'Grower’s quality sparkling wine',
          'Qualitätsperlwein': 'Lightly sparkling quality wine', 'Kabinett': 'First Prädikat level', 'Spätlese': 'Late-harvest Prädikat level', 'Auslese': 'Prädikat level from selected, very ripe bunches',
          'Weißwein': 'White wine', 'Rotwein': 'Red wine', 'Roséwein': 'Rosé wine', 'Weißherbst': 'Rosé, a traditional name', 'Weissherbst': 'Rosé, a traditional name',
          'Riesling-Hochgewächs': 'Riesling-only wine from riper grapes', 'Classic': 'Traditional label term, optional', **PRAED,
          'Weißer Wein': 'White wine', 'Roter Wein': 'Red wine', 'Roséfarbener Wein': 'Rosé wine', 'Roséwein (Rosé, Weißherbst)': 'Rosé wine', 'Blanc de Noirs': 'White wine from red grapes', 'Rotling': 'Pale red wine from red and white grapes',
          'Badisch Rotgold': 'Pale red blend, a Baden speciality', 'Affentaler': 'Red from Spätburgunder, a traditional name', 'Qualitätslikörwein': 'Fortified quality wine'}


def levels(**minima):
    """English style labels, with the must-weight minimum where the rule book sets one."""
    out = dict(LEVELS)
    for k, v in minima.items():
        out[k] += f' ({v})'
    return out


R = {
    'de-rheingau': {
        'year': (1936, 'The specification names a wine-labelling notice of 7 January 1936 as the national decision behind the protected name. The name itself is older.', [SPEC['de-rheingau']]), 'body': None,
        'history': ('In 1775 the monks of Johannisberg discovered what a late harvest could do, and the hill is known as the birthplace of Spätlese. The Cistercian abbey of Kloster Eberbach is one of the best-preserved medieval monasteries in Germany; wine auctions are still held there. The research institute at Geisenheim still works on wine quality today.',
                    [(1775, 'Late harvest at Johannisberg, the beginning of Spätlese'), (1936, 'Notice of 7 January on the labelling of wine, named in the rule book')], [RG, SPEC['de-rheingau']]),
        'wine': ('The wines reflect where they grow, with its rocks, land forms and climate, and the grower’s work in vineyard and cellar. Whites are light green to yellowish and often smell of peach, apricot or citrus. Reds are light to dark red, marked by cherry or dark berries. Weißherbst and rosé wines are pale to light red and mostly recall red berries. How strong the aromas and the mineral side are depends on the site and the grape.\n\nNo other wine landscape in the world, the rule book says, has tied its success so closely to a single grape as the Rheingau has to Riesling.',
                 'Die Weine spiegeln ihren Standort mit seinen geologischen, morphologischen und natürlichen Einflüssen […] sowie die Arbeit des Winzers in Weinberg und Keller wider. Weißweine zeigen hellgrüne bis gelbliche Farbtöne und weisen oft Pfirsich-, Aprikosen- oder Zitrusaromen auf. Rotweine sind von hell- bis dunkelroter Farbe und werden durch Kirscharomen oder den Aromen dunkler Beerenfrüchte geprägt. Weißherbste und Roséweine sind von heller bis blassroter Farbe, ihre Aromen erinnern meist an rötliche Beerenfrüchte. Je nach Standort und Rebsorte sind die aromatischen und mineralischen Komponenten unterschiedlich stark ausgeprägt.\n\nKeine andere Weinlandschaft der Welt hat ihren wirtschaftlichen Erfolg, und damit auch ihre sozialen und gesellschaftlichen Strukturen so mit einer einzigen Rebsorte verbunden, wie der Rheingau mit dem Riesling.'),
        'link': 'The Rheingau belongs to the Rhine-Main lowlands. It lies on the right bank of the Rhine, mostly west of the river’s bend at Wiesbaden: a narrow strip of gentle hills running from the ridge of the Taunus down to the water. Here the Rhine leaves its northward course for 30 kilometres and flows west as far as the narrows at Bingen, so most slopes face south. The area also takes in the steep valley from there to Lorch and Lorchhausen, the vineyards of Wiesbaden, and those on the north bank of the Main from Flörsheim and Hochheim to Frankfurt and Felsberg.\n\nUnder the upper and middle Rheingau lie loose sands and clays left by a Tertiary sea. The old river terraces of the Rhine and Main make up the largest part of the area; they are covered with deep loess and loess loam. The foothills below the Taunus ridge are phyllite. In the lower Rheingau, where the river breaks through the hills, the rocks are quartzite, quartzitic sandstone, phyllite and slate, and the soils are mostly stony.\n\nThe climate is very mild, with warm, dry summers and mild winters. The wooded hills keep off the rain, and the forests slow the cold night air that flows down towards the vines. Because the river runs west as far as Rüdesheim, the slopes face south and take in a great deal of sun.',
        'styles': levels(Qualitätswein='white from 57° Oechsle, red from 62°, Spätburgunder from 66°', Kabinett='white from 75° Oechsle, red from 80°', Spätlese='white and rosé from 85° Oechsle, red from 90°',
                         Auslese='Riesling from 95° Oechsle, other whites and rosé 100°, red 105°', Beerenauslese='from 125° Oechsle', Trockenbeerenauslese='from 150° Oechsle', Eiswein='from 125° Oechsle'),
        'spec_year': 2011, 'yield': 100.0,
        'must': [Oe('Qualitätswein, white', 57), Oe('Qualitätswein, Spätburgunder red', 66), Oe('Qualitätswein, other red and rosé', 62), Oe('Kabinett, white', 75), Oe('Kabinett, red', 80), Oe('Spätlese, white and rosé', 85), Oe('Spätlese, red', 90),
                 Oe('Auslese, Riesling', 95), Oe('Auslese, other white and rosé', 100), Oe('Auslese, red', 105), Oe('Beerenauslese and Eiswein', 125), Oe('Trockenbeerenauslese', 150)],
        'rules': {'enrichment': 'Qualitätswein may be enriched, up to 15% vol of total alcohol. Wines with a Prädikat may not.', 'sweetening': 'Only with grape must.',
                  'prohibited_for_praedikat': 'Enrichment, concentration, partial removal of alcohol, and oak chips.', 'note': AP + ' ' + VDP_NOTE},
        'note': 'Must weight (degrees Oechsle) measures how much sugar the grape juice holds. Wines labelled Erstes Gewächs and Großes Gewächs come from classified sites and are dry.',
    },
    'de-pfalz': {
        'year': (1993, 'In 1993 the area took the name Pfalz; until then it was called Rheinpfalz.', [PF_HIS]), 'body': 'Schutzgemeinschaft Pfalz',
        'history': ('Finds from Celtic princely graves near Bad Dürkheim show that wine was imported here some 2,500 years ago. The Romans brought organised wine growing; the remains of a Roman press house can be seen at Ungstein. Monasteries led the way in the Middle Ages. Around 1800, under French rule, church vineyards passed into private hands. In Deidesheim, Andreas Jordan then began to bottle his best sites one by one. The Bavarian kingdom graded the vineyards into 65 classes from 1828. The German Wine Route opened in 1935, under the Nazis, who used it for propaganda while Jewish wine merchants were driven out of business.',
                    [(1828, 'The Bavarian state begins to grade the vineyards for tax'), (1898, 'First growers’ cooperative of the Pfalz, in Deidesheim'), (1935, 'The German Wine Route opens'), (1993, 'The area is renamed from Rheinpfalz to Pfalz')], [PF_HIS]),
        'wine': ('Whites usually smell fresh and fruity, sometimes exotic. Depending on the grape and the way they are made, green, spicy, smoky or mineral notes join in, and wood can add vanilla, toast and coconut. Sweetness and acidity are in balance, the body is mostly full, and the acidity moderate to marked. The colour runs from pale yellow with green glints to straw and golden yellow.\n\nReds are marked by berries and red fruit. Wood ageing can add vanilla, toast, chocolate and coconut. Most are full-bodied, with mild to noticeable acidity, and light cherry red to deep elderberry in colour.\n\nRosé, Weißherbst and Blanc de Noir are pressed pale from red grapes. They mostly smell fresh and fruity, of berries and of red and yellow fruit. Rotling is made from red and white grapes together and is much like rosé.',
                 'In der Regel weisen Weißweine fruchtig frische bis hin zu exotisch fruchtige Aromen auf. Je nach Rebsorte und Ausbaustil treten grüne Aromen, würzige Aspekte und rauchige sowie mineralische Noten auf. […] Sie zeichnen sich durch eine ausgewogene Säure-Süße Balance aus, bei meist kräftigem Körper in Verbindung mit einer ausgeprägten bis moderaten Säure. Die Farbgebung ist meist von einem blassen Gelb mit grünen Reflexen bis hin zu strohgelben und goldgelber Ausprägung. […]\n\nRotweine zeichnen sich insbesondere durch Aromen nach Beeren und roten Früchten aus. […] Die meist körperbetonten Weine zeichnen sich durch eine milde bis spürbare Säure aus. Die rote Farbgebung ist meist leicht kirschrot bis hin zu tiefdunklem Holunderfarben.\n\n[Roséwein, Weißherbst, Blanc de Noir:] Diese Weintypen werden aus roten Rebsorten hell gekeltert. […] Der Verschnitt roter und weißer Trauben oder Maischen erzielt Weine, die sich sensorisch eng an die Spezifikationen von Roséweinen anlehnen.'),
        'link': 'The Haardt edge and the lowland in front of it belong to the Upper Rhine Graben, a long trench where the earth’s crust has sunk. Vines grow from the edge of the Pfälzerwald forest in the west, over the Haardt edge, down to the lowland in the centre and east. The vineyards lie at about 170 metres on average. The steepest slopes, up to 60%, are in the west by the forest. On the loess-covered ridges and plateaus the land is mostly flat, and the average slope is only about 4.5%.\n\nThe Haardt edge is the actual fault zone. It is only a few kilometres wide and its rocks are very mixed. A large part of the vines stands on loess or loess loam. River loams, sands and gravels come next, then limestone and marl from the Tertiary. Sandstone (Rotliegend and Buntsandstein) covers little land. Shell limestone, Keuper and Jurassic rocks are rarer still, and volcanic rock turns up in single spots.\n\nLoess is the most important material for the soils. On the river deposits the soils are mainly raw or brown earths.',
        'styles': levels(Qualitätswein='from 60° Oechsle for Riesling, Portugieser and Morio-Muskat, 68° for Dornfelder, 62° for others', Kabinett='from 73° Oechsle for Riesling, Müller-Thurgau and Silvaner, 76° for others', Spätlese='Riesling from 85° Oechsle, others 90°',
                         Auslese='Riesling from 92° Oechsle, others 100°', Beerenauslese='from 120° Oechsle', Trockenbeerenauslese='from 150° Oechsle', Eiswein='from 120° Oechsle'),
        'spec_year': 2025, 'yield': 105.0,
        'must': [Oe('Qualitätswein: Riesling, Portugieser, Morio-Muskat', 60), Oe('Qualitätswein: Dornfelder (65 in exceptional years)', 68), Oe('Qualitätswein: other grapes', 62), Oe('Kabinett: Riesling, Müller-Thurgau, Silvaner', 73), Oe('Kabinett: other grapes', 76), Oe('Spätlese: Riesling', 85), Oe('Spätlese: other grapes', 90),
                 Oe('Auslese: Riesling', 92), Oe('Auslese: other grapes', 100), Oe('Beerenauslese and Eiswein', 120), Oe('Trockenbeerenauslese', 150)],
        'rules': {'enrichment': 'General wine law applies. Wines with a Prädikat may not be enriched. Wine made without enrichment may hold more than 15% vol of total alcohol.',
                  'single_vineyard': SINGLE('Chardonnay, Gewürztraminer (Roter Traminer), Pinot Gris, Pinot Blanc, Riesling, Pinot Noir or Dornfelder'), 'note': AP + ' ' + VDP_NOTE},
        'note': 'Must weight (degrees Oechsle) measures how much sugar the grape juice holds. The rule book also describes Blanc de Noir and Rotling, and allows the terms Liebfraumilch and Weißherbst.',
    },
    'de-nahe': {
        'year': (1971, 'The Nahe has been a wine region of its own since 1971; before that its wine was sold as Rhine wine.', [NA_HIS]), 'body': 'Schutzgemeinschaft Nahe',
        'history': ('Roman glasses and vine knives found at Bad Kreuznach show that wine was enjoyed here in antiquity. From the early Middle Ages the monasteries ran the vineyards; a charter of Lorsch abbey from 766 names the village of Norheim. The first wine known to be exported was the “fire wine” of Monzingen, around 1500, shipped down the Rhine. From 1901 a Prussian state estate at Niederhausen worked to raise quality. Only in 1971 did the Nahe become a wine region in its own right.',
                    [(766, 'A charter of Lorsch abbey names Norheim'), (1500, 'Wine from Monzingen is shipped down the Rhine (around 1500)'), (1901, 'The Prussian state estate at Niederhausen begins work'), (1971, 'The Nahe becomes a wine region of its own')], [NA_HIS]),
        'wine': ('Whites are pale yellow, sometimes with green glints, to straw and golden yellow. Fresh fruit leads the scent: apple, gooseberry, peach, citrus, pear, apricot, quince, sometimes tropical fruit. Flowers, spice or herbs can join in, with earthy, mineral notes (such as slate) that depend on the soil. The taste runs from light, delicate and lively wines through powerful ones to complex sweet and noble-sweet wines. Riesling shows the different Nahe soils especially well. Marked acidity and minerality are the rule.\n\nReds run from light red to almost black. They smell of cherry, red and black berries, blackcurrant or dried fruit. Medium-weight wines are very fruity, with mild to noticeable acidity and restrained tannin; fuller ones have a softer acidity but a firmer tannin frame, and often fine toast from the barrel.',
                 'Die Farben reichen in der Regel von blassgelb mit zum Teil grünen Reflexen über grünlich-gelb bis hin zu strohgelb und goldgelb. […] Je nach Rebsorte erinnert der Duft insbesondere an (exotisch) fruchtig frische Primäraromen (z. B. Apfel, Stachelbeere, Pfirsich, Zitrusfrüchte Birne, Aprikose, Quitte […]) […] untermalt je nach Bodenart auf dem die Reben gewachsen sind mit erdig mineralischen Noten (z. B. Schiefer). […] Das geschmackliche Spektrum reicht in der Regel von leichten, filigranen, frischen, spritzigen, über kräftige, gehaltvolle Gewächse mit feinen Röstaromen bis hin zu komplexen, fruchtsüßen und edelsüßen Weinen. Weine aus der Rebsorte Riesling sind besonders geeignet um die Unterschiede der verschiedenen Terroirs der Nahe widerzuspiegeln. Die Weine sind in der Regel von prägnanter Säure und Mineralität geprägt.\n\n[Rotweine:] Je nach Rebsorte und Ausbaustil reichen die Farben der Rotweine meist von hellrot über rubin- und granatrot bis schwarzrot […]. Weine mit einem mittleren Gehalt haben meist eine milde bis spürbare Säure und zurückhaltende Tanninstruktur bei hoher Fruchtigkeit.'),
        'link': 'Put simply, the Nahe area lies in the triangle between Bingen, Alsenz and Monzingen. It touches three landscapes: the last hills of the Hunsrück (Soonwald) in the far north-east, the northern Upper Rhine lowland in the north, and the hills between the Saar and the Nahe in the south. The vineyards lie at about 210 metres on average, with a mean slope of 12.5%. Some are steep or very steep, such as the Rotenfels at Bad Münster am Stein and the Steinberg at Niederhausen.\n\nThe oldest rocks are Devonian: hardened sea deposits (sandstone, slate, quartzite) and changed rocks (greenschist and phyllite). By far the most widespread are rocks of the Rotliegend, among them volcanic ones (latite, andesite and basalt). Vines also root in Tertiary river sands, coastal sands and marine marl.\n\nThe mean temperature is 9.3 °C, and 13.8 °C in the growing season. About 580 mm of rain falls in a year, 60% of it while the vines are growing.\n\nMany plots are large and joined up, so machines can be used. Growers like to plant many grape varieties, which the varied soils allow. A growing number of young leading producers has given the region new energy in the past 20 years, on top of a wine-growing tradition that goes back centuries.',
        'styles': levels(Qualitätswein='from 57° Oechsle for Riesling, 68° for Dornfelder, 60° for others', Kabinett='from 73° Oechsle', Spätlese='Riesling from 78° Oechsle, Müller-Thurgau, Silvaner and reds 82°, other whites 87°',
                         Auslese='Riesling from 85° Oechsle, Müller-Thurgau, Silvaner and reds 92°, other whites 95°', Beerenauslese='from 120° Oechsle', Trockenbeerenauslese='from 150° Oechsle', Eiswein='from 120° Oechsle'),
        'spec_year': 2025, 'yield': 105.0,
        'must': [Oe('Qualitätswein: Riesling', 57), Oe('Qualitätswein: Dornfelder (65 in exceptional years)', 68), Oe('Qualitätswein: other grapes', 60), Oe('Kabinett', 73), Oe('Spätlese: Riesling', 78), Oe('Spätlese: Müller-Thurgau, Silvaner, red grapes', 82), Oe('Spätlese: other white grapes', 87),
                 Oe('Auslese: Riesling', 85), Oe('Auslese: Müller-Thurgau, Silvaner, red grapes', 92), Oe('Auslese: other white grapes', 95), Oe('Beerenauslese and Eiswein', 120), Oe('Trockenbeerenauslese', 150)],
        'rules': {'enrichment': 'General wine law applies. Wines with a Prädikat may not be enriched.',
                  'single_vineyard': SINGLE('Pinot Noir, Chardonnay, Silvaner, Pinot Gris, Sauvignon Blanc, Pinot Blanc or Riesling'), 'note': AP + ' ' + VDP_NOTE},
        'note': 'Must weight (degrees Oechsle) measures how much sugar the grape juice holds.',
    },
    'de-franken': {
        'year': (None, 'No founding year is given: neither the specification nor the German Wine Institute names one. The EU register dates the protection from 18 September 1973.', [SPEC['de-franken'], FR_]), 'body': None,
        'history': ('Wine has been grown in Franken for over 1,200 years, above all along the Main. The first Silvaner vines on record in Germany were planted at Castell in 1659, and the grape is still the region’s hallmark. The Würzburger Stein vineyard gave Goethe one of his favourite wines. The flat, round-bellied Bocksbeutel bottle is Franken’s trademark.',
                    [(1659, 'First recorded planting of Silvaner in Germany, at Castell'), (1955, 'Leading estates found the forerunner of today’s VDP.Franken')], [FR_, DWI_SI, VDP_FR]),
        'wine': ('Most whites show fine fruit, but spice, herbs and even flowers occur too. Wood can add vanilla, toast and nuts; some wines smell of flint, smoke or wet stone. They run from pale green-yellow to golden yellow. The taste is usually true to the grape, with a marked mineral side, substance and at times a certain austerity. The acidity is in harmony. Wines run from dry to sweet.\n\nReds are mostly elegant and fine-fruited, with a velvety feel and restrained tannin. Powerful ones smell strongly of ripe berries and have a marked tannin frame.\n\nRosé wines, Blanc de Noirs and Rotling show clear fruit and a pleasant freshness.\n\nWines with a Prädikat always have a clearly noticeable sweetness.',
                 'Die Weißweine zeichnen sich meist durch eine feine Fruchtausprägung aus, aber auch würzige, kräutrige bis hin zu floralen Aromen. […] Das Farbspektrum der Weißweine reicht von blass-gelbgrün über gelb bis goldgelb. […] Der Geschmack zeigt meist eine rebsortenspezifische Fruchtausprägung mit hoher Mineralität und Stoffigkeit sowie unter Umständen einer gewissen Kargheit. […] Die Säurestruktur ist harmonisch. Die Weine sind trocken bis süß.\n\nDie Rotweine sind überwiegend geprägt von eleganten feinfruchtigen Aromen und einer samtigen Struktur mit dezenten Tanninen. Kräftige Rotweine zeichnen sich auch durch intensive Aromen von reifen Beerenfrüchten und einer ausgeprägten Phenolstruktur aus. […]\n\n[Prädikatsweine:] Die Prädikatsweine zeichnen sich dadurch aus, dass es sich ausschließlich um Weine handelt, die eine deutlich wahrnehmbare Restsüße zeigen.'),
        'link': 'Franken lies in the north of Bavaria, framed by the hills of the Spessart, Odenwald, Rhön, Hassberge and Steigerwald. The river Main and its tributaries drain the whole area and are its landmark.\n\nIn the far west, in the foothills of the Spessart, the soils come from gneiss and mica schist. Everywhere else three rocks of the Triassic shape the land and the wine: coloured sandstone (Buntsandstein), shell limestone (Muschelkalk) and Keuper. They step down from west to east. The flat plateaus between them, covered with wind-blown loess, are mostly farmland; the vines stand on the three rocks themselves. The rule book calls this side-by-side of Triassic rocks unique in wine growing. The Main valley also has sandy river soils.\n\nThe winding Main and its side rivers have cut the steep slopes that mark this landscape. They mostly face south to west and are curved like a hollow mirror. Gullies break them up into many small sites, each with its own microclimate. In the Steigerwald, the clay layers of the Keuper form natural steps for the vines, also facing south and west.\n\nThe climate shifts from cool and moderate in the west to more continental in the east. Summers are dry and hot, and with less than 550 mm of rain a year this is the driest part of Bavaria. In winter, cold air from the east can bring hard frosts, and late frosts in spring.',
        'styles': levels(**{'Qualitätswein': 'from 8.3% vol natural alcohol, 9.8% in a Bocksbeutel', 'Kabinett': 'from 11% vol natural alcohol; noticeably sweet', 'Spätlese': 'from 12% vol natural alcohol; sweet', 'Auslese': 'from 13.8% vol natural alcohol; sweet',
                         'Beerenauslese': 'from 16.8% vol natural alcohol', 'Trockenbeerenauslese': 'from 19.6% vol natural alcohol', 'Eiswein': 'from 16.8% vol natural alcohol', 'Sekt b.A. (Sekt bestimmter Anbaugebiete)': 'from 8.3% vol natural alcohol', 'Qualitätsperlwein': 'from 8.3% vol natural alcohol', 'Qualitätslikörwein': 'from 12% vol natural alcohol'}),
        'rule': {'Roséwein (Rosé, Weißherbst)': 'Weißherbst: from a single red variety, at least 95% pale-pressed must', 'Blanc de Noirs': 'Only red varieties', 'Rotling': 'Blend of white and red grapes (also as mash)',
                 'Kabinett': 'Only Riesling, Rieslaner, Scheurebe and Gewürztraminer (Roter Traminer)', **{k: 'The grapes allowed for single-vineyard wines (see the rules)' for k in ('Spätlese', 'Auslese', 'Beerenauslese', 'Trockenbeerenauslese', 'Eiswein')}},
        'spec_year': 2025, 'yield': 90.0,
        'must': [Vol('Qualitätswein', 8.3), Vol('Qualitätswein in a Bocksbeutel', 9.8), Vol('Erstes Gewächs', 11.0), Vol('Kabinett', 11.0), Vol('Spätlese', 12.0), Vol('Auslese', 13.8), Vol('Beerenauslese and Eiswein', 16.8), Vol('Trockenbeerenauslese', 19.6)],
        'rules': {'enrichment': 'General wine law applies. Wines with a Prädikat may not be enriched.',
                  'single_vineyard': 'Only for dry Qualitätswein or for wines with a Prädikat, from Silvaner, Riesling, Pinot Blanc, Pinot Gris, Scheurebe, Gewürztraminer (Roter Traminer), Rieslaner, Chardonnay, Domina, Blaufränkisch, Pinot Noir or Frühburgunder. The yield limit is 70 hl/ha. Spätlese and the levels above it must name a single vineyard or a plot, and must be medium-sweet or sweet.',
                  'note': 'Kabinett may have at most 11.5% vol of alcohol and must hold at least 12 g/l of sugar. Erstes Gewächs is dry; its yield limit is 60 hl/ha, or 70 hl/ha on slopes of 30% and more. ' + AP + ' ' + VDP_NOTE},
        'note': 'Franken states the ripeness of its grapes as natural alcohol (% vol), not in degrees Oechsle.',
    },
    'de-baden': {
        'year': (None, 'No founding year is given: neither the specification nor the German Wine Institute names one. The specification says that wine growing here is on record since the year 720. The EU register dates the protection from 18 September 1973.', [SPEC['de-baden'], BD]), 'body': 'Schutzgemeinschaft der g.U. Baden',
        'history': ('Wine growing in Baden is on record since the year 720. Emperor Charles the Fat is said to have brought Pinot Noir to Lake Constance in 884, and it is still the leading grape. Land was long divided equally among all heirs, so many vineyards, above all on slopes, are small. That is why most growers work through cooperatives. Baden is the only German region in the EU’s wine zone B, where grapes have to be riper.',
                    [(720, 'First record of wine growing in the area'), (884, 'Charles the Fat brings Pinot Noir to Lake Constance')], [SPEC['de-baden'], DWI_PN, BD]),
        'wine': ('Whites are mostly light yellow to golden, with green, silver or slightly reddish glints. They usually smell fresh and fruity, sometimes of flowers, green plants or spice. Depending on how they are made, they can also have some tannin, toast or wood and a creamy finish. The acidity is elegant to mild.\n\nReds are medium to dark red. They recall cherry and light to dark berries, with spice and at times strong toast or wood. They are delicate to substantial, with moderate acidity.\n\nRosé and Weißherbst are pale pink to light red, gently fruity and mild. Badisch Rotgold, a blend of Pinot Gris and Pinot Noir, is pale pink to light red, slightly full to substantial, mostly mild, and recalls blossom, fruit and spice.',
                 'Die Weißweine weisen eine meist hellgelbe bis goldene Farbe mit grünlichen, silbernen oder leicht rötlichen Reflexen auf. Ihre Aromen sind meist frisch und fruchtbetont, können aber auch florale bis vegetativ-würzige Noten aufweisen. […] Die Weißweine weisen üblicherweise eine elegante bis milde Säurestruktur auf.\n\nDie Rotweine weisen je nach Rebsorte meist ein mittleres bis dunkles Rot […] auf. Ihre Aromatik erinnert an Kirsche sowie helle bis dunkle Beerenfrüchte und kann auch würzige Noten bis hin zu kräftigen Röst- oder Holznoten aufweisen. […] Sie zeigen oft ein filigranes bis gehaltvolles Geschmacksbild mit moderater Säurestruktur.\n\n[Badisch Rotgold:] Ist eine Cuvée der Sorten Grauburgunder und Spätburgunder. […] Die Weine sind leicht füllig bis stoffig und weisen meist eine milde Säure auf und bestechen mit Aromen, die an Blüten, Früchte und Gewürze erinnern.'),
        'link': 'Baden stretches between Lake Constance, the High Rhine, the Upper Rhine Graben, the Bergstrasse and Tauberfranken. The vines grow between about 115 and 520 metres. In the river valleys and in the higher foothills of the Black Forest, slopes of up to about 60% are mostly worked with machines driving straight up and down. On the Upper Rhine, on the Tuniberg and in the Kaiserstuhl, most vines stand on terraces of different sizes.\n\nThe soils mainly come from weathered granite, gneiss, shell limestone or volcanic rock, mostly covered with loess of varying depth.\n\nFreiburg has a mean temperature of 10.8 °C, 955 mm of rain and 1,740 hours of sun a year. Dry, hot spells alternate with warm, damp weather. That is why the Pinot grapes are grown so widely here.\n\nWine growing has shaped the culture and landscape of Baden since it was first recorded in 720. Because land was divided among all heirs, small and very small plots are common on the slopes, though larger blocks now lie between them. Machines are of limited use, so much of the work is done by hand.\n\nThanks to the climate, many Qualitätsweine need only a little enrichment. Wines with a Prädikat usually go well beyond their minimum.',
        'styles': levels(**{'Kabinett': 'Riesling and Gutedel from 76° Oechsle, Spätburgunder 85°', 'Spätlese': 'Riesling and Gutedel from 86° Oechsle, Spätburgunder 95°', 'Auslese': 'Riesling and Gutedel from 102° Oechsle, Spätburgunder 105°',
                         'Beerenauslese': 'from 128° Oechsle', 'Trockenbeerenauslese': 'from 154° Oechsle', 'Eiswein': 'from 128° Oechsle', 'Sekt b.A. (Sekt bestimmter Anbaugebiete)': 'from 8% vol natural alcohol'}),
        'rule': {'Rotling': 'Blend of red and white grapes (also as mash)', 'Badisch Rotgold': 'Grauburgunder and Spätburgunder (both named on the label)', 'Affentaler': 'Spätburgunder', 'Riesling-Hochgewächs': '100% Riesling'},
        'spec_year': 2026, 'yield': 90.0,
        'must': [Oe('Qualitätswein: Riesling, Gutedel, Trollinger', 63), Oe('Qualitätswein: Spätburgunder, Pinot Blanc, Chardonnay', 69), Oe('Qualitätswein: Pinot Gris, Gewürztraminer (Roter Traminer)', 72), Oe('Kabinett: Riesling, Gutedel', 76), Oe('Kabinett: Spätburgunder', 85), Oe('Spätlese: Riesling, Gutedel', 86), Oe('Spätlese: Spätburgunder', 95),
                 Oe('Auslese: Riesling, Gutedel', 102), Oe('Auslese: red grapes', 105), Oe('Beerenauslese and Eiswein', 128), Oe('Trockenbeerenauslese', 154)],
        'rules': {'enrichment': 'General wine law applies. Wines with a Prädikat may not be enriched. Wine made without enrichment may hold more than 15% vol of total alcohol.',
                  'note': 'The minimum figures are for the districts from Markgräflerland to the Badische Bergstrasse; Lake Constance and Tauberfranken have lower ones for most levels. In exceptional years the growers’ body may move the yield limit by up to 10 hl/ha. The Bocksbeutel bottle is allowed for the Tauber valley, the Schüpfergrund and four villages of Baden-Baden. ' + AP + ' ' + VDP_NOTE},
        'note': 'Must weight (degrees Oechsle) measures how much sugar the grape juice holds. Minimum figures are for the main group of districts.',
    },
    'de-ahr': {
        'year': (1936, 'The specification names a wine-labelling notice of 7 January 1936 as the national decision behind the protected name. The name itself is older.', [SPEC['de-ahr']]), 'body': None,
        'history': ('The Romans already knew how mild the Ahr valley is and planted the first vines here. Pinot Noir is said to have come from Burgundy in the 18th century, and today it is the king of the valley. The region also looks after its old Frühburgunder (Pinot Noir Précoce) vineyards, which have become rare. The state wine estate has its seat in the 12th-century monastery of Marienthal.',
                    [(1936, 'Notice of 7 January on the labelling of wine, named in the rule book')], [AH, DWI_PN, SPEC['de-ahr']]),
        'wine': ('The Ahr makes mainly red wine, and by tradition also rosé and white.\n\nReds are light to dark ruby. They recall blueberry, dried fruit, strawberry and cherry, and are notably dense in taste. Rosé wines, pressed pale from red grapes, are pale to light red, fresher and lighter than the reds, with less tannin. Whites are light green to yellow and recall peach and citrus, with clearly noticeable acidity.',
                 'An der Ahr werden insbesondere Rotweine und daneben auch traditionell Rosé- und Weißweine hergestellt. […]\n\nDer Rotwein der „Ahr“ ist in der Farbe hell- bis dunkel rubinrot. Die Fruchtaromen erinnern an Blaubeeren, Trockenfrüchte, Erdbeere und Kirsche. Im Geschmack entstehen hier Weine von besonderer Dichte. […] Der Roséwein der Ahr wird aus roten Rebsorten hell gekeltert. Er ist von heller bis blassroter Farbe. Er unterscheidet sich vom Rotwein durch seine frische, leichtere Art und seinen geringeren Taningehalt. […] Der Weißwein der Ahr hat hellgrün bis gelbe Farbe. Er erinnert an Pfirsich- und Zitrusaromen. Die Säure ist geschmacklich deutlich wahrnehmbar.'),
        'link': 'The Ahr lies in the Rhenish Slate Mountains, in the north of the East Eifel. Vines grow along about 18 km of the river between Altenahr and Bad Neuenahr. The valley floor is at about 150 metres in the west and 100 metres in the east. In the west it is only 50 to 150 metres wide, between Rech and Dernau 200 to 250 metres, with steep to very steep sides 150 to 200 metres high. In the east most vineyards lie on gentle slopes and high river terraces; the Lohrsdorfer Kopf and the Landskrone are steep exceptions. In all, 69% of the vineyards slope more than 30%.\n\nThe rock is mostly sandstone (greywacke) with some slate from the Lower Devonian. In the west it is hard and grey; in the east it has weathered deeply into softer, often colourful material. Many vineyards also stand on the gravel and loam of the valley floor and the old river terraces, which are often covered with deep loess and loess loam.\n\nThe mean temperature is 9.8 °C, with about 650 mm of rain and 1,450 hours of sun a year.\n\nPlots are small and steep, so machines are of little use and much work is done by hand. That care keeps yields steady and helps ripeness, aroma and balance. A long growing season, the shape of the land, small local climates and the soils give the wines their type: clear but fine aromas that stay true to the grape.',
        'styles': levels(**{'Qualitätswein': 'from 55° Oechsle for Riesling, 65° for the Pinot grapes, 68° for Dornfelder, 60° for others', 'Kabinett': 'white from 76° Oechsle, red from 80°', 'Spätlese': 'Riesling, Pinot Blanc and Müller-Thurgau from 80° Oechsle, other whites 87°, red 85°',
                         'Auslese': 'Riesling, Pinot Blanc and Müller-Thurgau from 88° Oechsle, other whites 93°, red 90°', 'Beerenauslese': 'from 110° Oechsle', 'Trockenbeerenauslese': 'from 150° Oechsle', 'Eiswein': 'from 110° Oechsle',
                         'Sekt b.A. (Sekt bestimmter Anbaugebiete)': 'Riesling from 51° Oechsle, others 57°', 'Winzersekt': 'Riesling from 51° Oechsle, others 57°'}),
        'rule': {'Roséwein': 'Red grapes, pressed pale', 'Riesling-Hochgewächs': 'Riesling'},
        'spec_year': 2011, 'yield': 100.0,
        'must': [Oe('Qualitätswein: Riesling', 55), Oe('Qualitätswein: Spätburgunder, Frühburgunder, Pinot Blanc, Pinot Gris, Pinot Meunier', 65), Oe('Qualitätswein: Dornfelder', 68), Oe('Qualitätswein: other grapes', 60), Oe('Kabinett, white', 76), Oe('Kabinett, red', 80),
                 Oe('Spätlese: Riesling, Pinot Blanc, Müller-Thurgau', 80), Oe('Spätlese: other white grapes', 87), Oe('Spätlese, red', 85), Oe('Auslese: Riesling, Pinot Blanc, Müller-Thurgau', 88), Oe('Auslese: other white grapes', 93), Oe('Auslese, red', 90), Oe('Beerenauslese and Eiswein', 110), Oe('Trockenbeerenauslese', 150)],
        'rules': {'enrichment': 'Qualitätswein may be enriched, up to 15% vol of alcohol. Wines with a Prädikat may not.', 'sweetening': 'Only with grape must.',
                  'prohibited_for_praedikat': 'Enrichment, concentration, partial removal of alcohol, and oak chips.', 'note': 'Red and white grapes may be mixed only to make Rotling. ' + AP + ' ' + VDP_NOTE},
        'note': 'Must weight (degrees Oechsle) measures how much sugar the grape juice holds.',
    },
}

# main grapes the older import could not match because the single document numbers them ("01 Weißer Riesling")
NUMBERED = {'01 Weißer Riesling': 'riesling-weiss', '03 Blauer Spätburgunder': 'pinot-noir', '05 Grüner Silvaner': 'silvaner-gruen', '06 Ruländer': 'pinot-gris', '08 Weißer Burgunder': 'pinot-blanc'}
SOMM = {  # one-line taste summaries, where the current specification differs from the older single document
    'de-pfalz': 'Whites are mostly fresh and fruity, sometimes exotic, with a full body and balanced acidity. Reds are full and show berries and red fruit. Rosés are fresh and fruity.',
    'de-nahe': 'Mostly whites with marked acidity and a mineral side: apple, gooseberry, peach and citrus lead. Reds show cherry, dark berries and dried fruit; rosés are fresh.',
    'de-franken': 'Whites show fine fruit, spice or herbs, a marked mineral side and harmonious acidity. Reds are mostly elegant, fine-fruited and velvety. Rosés and Rotling are fruity and fresh.',
}
# Franken: the ripeness steps of the current specification (the older single document gave Qualitätswein only)
FRANKEN_LADDER = [('Qualitätswein', 8.3, 'Qualitätswein alle Rebsorten 8,3 Vol.-%'), ('Kabinett', 11.0, 'Kabinett 11,0 Vol.-%'), ('Spätlese', 12.0, 'Spätlese 12,0 Vol.-%'), ('Auslese', 13.8, 'Auslese 13,8 Vol.-%'),
                  ('Beerenauslese', 16.8, 'Beerenauslese 16,8 Vol.-%'), ('Eiswein', 16.8, 'Eiswein 16,8 Vol.-%'), ('Trockenbeerenauslese', 19.6, 'Trockenbeerenauslese 19,6 Vol.-%')]


def german_note(s):
    if s.get('note'):
        s['note'] = re.sub(r'Machine translation \(Argos Translate, offline\) of the official German text;', 'Translated for this atlas from the official German text;', s['note'])
    return s


def german(rid, x):
    """German areas: rules of the current specification, numbered main grapes, the two official texts."""
    p = f'data/regions/{rid}.json'
    d = load(p)
    cl, sp = d['classification'], SPEC[rid]
    y, note, src = x['year']
    cl['year_created'] = {'value': y, **({'unit': 'year'} if y else {}), 'sources': src, 'note': note}
    cl['governing_body'] = x['body']
    cl['spec_version'] = {'text': sp['title'], 'year': x['spec_year'], 'sources': [sp]}
    text, dates, src = x['history']
    d['history'] = {'text': text, 'key_dates': [{'year': a, 'event': b} for a, b in dates], 'sources': src}
    ot = d['official_texts']
    en, de = x['wine']
    ot['wine'] = {'text': en, 'original': de, 'lang': 'de', 'machine_translated': True, 'translated_by': 'editorial', 'sources': [{**sp, 'note': 'Translated for this atlas from the official German text; the original is shown alongside.'}]}
    ot['link'].update(text=x['link'], translated_by='editorial')
    ot['link']['sources'] = [german_note(s) for s in ot['link']['sources']]
    d['styles']['rules'] = {'max_yield_hl_ha': x['yield'], 'must_weight': x['must'], **x['rules']}
    d['styles']['sources'] = [sp, PYR, VDP]
    g = d['grapes']
    names = [n for n in g.pop('principal_unresolved', [])]
    if names:
        assert set(names) <= set(NUMBERED), names
        out = [i for i in reversed(g['principal']) if i not in NUMBERED.values()]  # stored last to first
        for n in ['01 Weißer Riesling'] + sorted(set(names) - {'01 Weißer Riesling'}):  # back to the numbered place
            absent = [m for m in NUMBERED if m not in names and m != '01 Weißer Riesling' and m < n]  # numbers this area leaves out
            out.insert(int(n[:2]) - 1 - len(absent), NUMBERED[n])
        g['principal'] = out
        g['note'] = 'Main grapes as the single document lists them; the full list is every variety the product specification permits.'
    d['gaps']['items'] = [i for i in d['gaps']['items'] if i['what'] != 'Year the name was first recognised' and not any(n in NUMBERED for n in i.get('names', []))]
    d['gaps']['checked'] = ACC
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1))
    p = f'data/wines/{rid}.json'
    w = load(p)
    for s in w['styles']['list']:
        s['name_en'] = x['styles'][s['name']]
        s['grapes_rule'] = (x.get('rule') or {}).get(s['name'], 'Any grape the specification permits')
    w['styles']['note'] = x['note'] + STYLE_TAIL
    w['styles']['sources'] = [sp]
    (ROOT / p).write_text(json.dumps(w, ensure_ascii=False, separators=(',', ':')))
    if rid in SOMM:
        p = f'data/somm/{rid}.json'
        s = load(p)
        s['summary'] = SOMM[rid]
        if rid == 'de-franken':
            s['ladder'] = [{'term': t, 'min_natural_alcohol': v, 'src': q} for t, v, q in FRANKEN_LADDER]
            s['notes'] = 'The ripeness steps follow the specification published by the BLE (file of 30 July 2025); the taste words come from the older single document in the EU register.'
        (ROOT / p).write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')))


# ---- Austria: Wachau, Kamptal, Burgenland ----
RIS = lambda n, name: S(f'https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer={n}', f'DAC-Verordnung „{name}“, consolidated text', 'Rechtsinformationssystem des Bundes (RIS), Republic of Austria')
RIS_WA, RIS_KA = RIS(20011163, 'Wachau'), RIS(20012689, 'Kamptal')
VW = lambda path, title: S(f'https://www.vinea-wachau.at/{path}', title, 'Vinea Wachau')
VW_AREA, VW_CLUB = VW('das-weinbaugebiet/die-wachau', 'Die Wachau'), VW('vinea-wachau/vinea-wachau', 'Vinea Wachau')
VW_STYLE, VW_WALL = VW('vinea-wachau/die-vinea-stilrichtungen', 'Die Vinea-Stilrichtungen'), VW('das-weinbaugebiet/trockensteinmauern', 'Trockensteinmauern')
KT = lambda path, title: S(f'https://www.weinkultur-kamptal.at/{path}', title, 'Weinkultur Kamptal')
KT_DAC, KT_SITES = KT('der-wein-im-kamptal/kamptal-dac/', 'Kamptal DAC'), KT('der-wein-im-kamptal/lagen/', 'Lagen')
WB_AREAS, WB_WINE = S('https://www.weinburgenland.at/weinbaugebiete/', 'Weinbaugebiete', 'Wein Burgenland'), S('https://www.weinburgenland.at/wein-im-burgenland/', 'Wein im Burgenland', 'Wein Burgenland')
AT_TAIL = ' Style names are as the specification gives them; the English labels and grape rules are our translation.'
KMW = lambda term, v: {'term': term, 'value': v, 'unit': 'KMW'}
AT_MUST = [KMW('Qualitätswein', 15), KMW('Kabinett', 17), KMW('Spätlese', 19)]
AT_LEVELS = {'Weißwein': 'White wine', 'Rotwein': 'Red wine', 'Qualitätswein': 'Quality wine from this area (from 15° KMW)', 'Kabinett': 'Quality wine from riper grapes (from 17° KMW)',
             'Spätlese': 'Late harvest, from fully ripe grapes (from 19° KMW)', 'Auslese': 'From carefully selected ripe bunches', 'Beerenauslese': 'Sweet wine from selected, very ripe berries', 'Ausbruch': 'Noble-sweet wine from selected berries, a term linked with Rust in Burgenland',
             'Trockenbeerenauslese': 'Very sweet wine from selected, shrivelled berries', 'Eiswein': 'Ice wine, pressed from frozen grapes', 'Strohwein': 'Straw wine, from grapes dried for at least three months', 'Schilfwein': 'Reed wine, from grapes dried for at least three months',
             'Qualitätsschaumwein': 'Quality sparkling wine', 'Reserve': 'Traditional label term, optional', 'Classic (Klassik)': 'Traditional label term, optional'}
KMW_NOTE = 'Must weight in degrees KMW (Klosterneuburger Mostwaage) measures how much sugar the grape juice holds.'
GLASS = 'Glass bottles only; 1-litre and 2-litre bottles are not allowed.'
KA5 = [('veltliner-gruen', 'Grüner Veltliner'), ('riesling-weiss', 'Riesling'), ('chardonnay-blanc', 'Chardonnay'), ('pinot-blanc', 'Weißburgunder'), ('pinot-gris', 'Grauburgunder')]
AT = {
    'at-wachau': {
        'year': (2020, 'The year of the Wachau DAC decree (Federal Law Gazette II No. 200/2020). The name is far older: the growers’ association says it was first recorded in 830.', [RIS_WA, VW_AREA]), 'body': 'Regionales Weinkomitee Wachau',
        'history': ('The Romans already grew vines here, and wine growing had its first great period under the Carolingians. The name Wachau was first recorded in 830. Many vineyard names go back to the 13th century. In 1983 growers founded the association Vinea Wachau; its style names Steinfeder, Federspiel and Smaragd date from 1984 onwards. The dry-stone terraces are part of a UNESCO World Heritage landscape. The DAC decree followed in 2020.',
                    [(830, 'First record of the name Wachau'), (1983, 'Vinea Wachau founded'), (1984, 'First of the style names of the association'), (2020, 'Wachau DAC decree')], [VW_AREA, VW_CLUB, VW_WALL, RIS_WA]),
        'wine': 'The grape juice must reach at least 15° KMW, which equals 9.5% vol of potential alcohol. The wine must have at least 9% vol of actual alcohol and at least 4 g/l of acidity.\n\nThe wines are mostly fruity, dry, aromatic and powerful.',
        'link': 'The Danube has cut its valley through hard, ancient rock, the Gföhl gneiss. The soils on the slopes are weathered from this ancient rock. After the Ice Age, wind-blown dust settled in the lee of the hills, so many east-facing slopes carry loess. In the Middle Ages people built the stone terraces that make the steep slopes usable.\n\nTwo climates meet here: the Atlantic one from the west and the Pannonian one from the east. The stone walls store heat, and each slope has small climate zones of its own. The wide water of the Danube evens out the hot, dry summers and the severe winters. Cool winds from the Waldviertel bring large differences between day and night before the harvest, which build aroma.\n\nAbout 85% of the vineyards are white, the document says, mainly Grüner Veltliner and Riesling. Among the reds, Zweigelt leads, also dry and fruity. The rocky terraces suit Riesling; loess gives powerful, rich Grüner Veltliner. Family growers pass the style on from one generation to the next.',
        'styles': AT_LEVELS, 'must': AT_MUST,
        'rules': {'enrichment': 'Not allowed for single-vineyard wine (Riedenwein).',
                  'single_vineyard': 'A Riedenwein must come from Grüner Veltliner or Riesling. No, or hardly noticeable, oak taste. The village must be named with the vineyard, and brand names used by a single estate are not allowed.',
                  'vineyard_practice': 'All grapes for Wachau DAC must be picked by hand.',
                  'note': 'Wachau DAC has three levels. Regional wine (Gebietswein) may come from 17 grapes. Village wine (Ortswein) may come from nine: Grüner Veltliner, Riesling, Pinot Blanc, Pinot Gris, Chardonnay, Neuburger, Muskateller, Sauvignon Blanc and Traminer. Up to 15% of other quality grapes is tolerated at each level. ' + GLASS + ' Steinfeder, Federspiel and Smaragd are marks of the association Vinea Wachau, not law.'},
        'law': RIS_WA,
        'note': KMW_NOTE + ' The single document lists these terms; since 2020 the DAC decree adds the levels region, village and single vineyard.' + AT_TAIL,
        'summary': 'Mostly white, chiefly Grüner Veltliner and Riesling: fruity, dry, aromatic and powerful. Veltliner from loess is powerful and rich; Zweigelt reds are dry and fruity.',
    },
    'at-kamptal': {
        'year': (2008, 'The year of the first Kamptal DAC decree. The decree in force today dates from 2024 (Federal Law Gazette II No. 250/2024).', [KT_DAC, RIS_KA]), 'body': 'Regionales Weinkomitee Kamptal',
        'history': ('The Kamptal has been white-wine country from the beginning, and its style grew over centuries. Vineyards such as Heiligenstein, Käferberg and Loiserberg have carried their names for hundreds of years. The regional style was first written down in the DAC decree of 2008, for Grüner Veltliner and Riesling only. The decree of 2024 set it out more precisely and also admitted Chardonnay, Pinot Blanc and Pinot Gris.',
                    [(2008, 'First Kamptal DAC decree'), (2024, 'New decree: five grapes and three levels of origin'), (2025, 'From this harvest, grapes must be certified organic or sustainable (small producers excepted)')], [KT_DAC, KT_SITES, RIS_KA]),
        'wine': 'The grape juice must reach at least 15° KMW, which equals 9.5% vol of potential alcohol. The label states 12.0% or 12.5% vol of alcohol; in exceptional years the regional committee may allow 13% vol. Acidity is at least 4 g/l.\n\nUnder this document the name Kamptal may be used only for Grüner Veltliner or Riesling. The wines are mostly fruit-led and mineral.\n\nEditor’s note: this is the older document in the EU register. The Austrian decree of 2024 also admits Chardonnay, Pinot Blanc and Pinot Gris and sets new alcohol limits; see the rules on this page.',
        'link': None,
        'styles': None, 'must': [KMW('All wines', 15)],
        'rules': {'sweetening': 'Always dry in style: residual sugar in g/l may not be higher than the acidity in g/l.',
                  'single_vineyard': 'Riedenwein is medium to powerful and marked by its site. No dominant noble rot; oak from none to medium.',
                  'vineyard_practice': 'From the 2025 harvest the grapes must be certified organic or carry the “Nachhaltig Austria” sustainability certificate. Producers of less than 5,000 litres of Kamptal DAC are exempt.',
                  'varieties_note': 'Since the decree of 2024: Grüner Veltliner, Riesling, Chardonnay, Weißburgunder (Pinot Blanc) and Grauburgunder (Pinot Gris), alone or blended. The last three may be named only on the main label, the one with the legal details.',
                  'note': 'Alcohol on the label: regional wine 11.5 to 12.5% vol, village and single-vineyard wine at least 12.0% vol. Village wine goes on sale from 1 March after the harvest. Wine labelled Reserve is submitted for its official test only from 1 July of the second year after the harvest. ' + GLASS},
        'law': RIS_KA,
        'note': KMW_NOTE + ' The levels follow the decree of 2024, which replaced the rules described in the older EU document.',
        'summary': 'Dry whites, led by Grüner Veltliner (fruity, finely spicy) and Riesling (fragrant, elegant, mineral). Regional wines are light to medium, village wines medium, single-vineyard wines medium to powerful, sometimes with a touch of oak.',
    },
    'at-burgenland': {
        'year': (None, 'No founding year is given: the checked sources do not name one. The EU register dates the protection from 19 February 1999. Burgenland has no DAC of its own; its smaller areas do.', [{'url': 'https://ec.europa.eu/agriculture/eambrosia/geographical-indications-register/', 'title': 'eAmbrosia PDO-AT-A0207 — Burgenland', 'publisher': 'European Commission, DG AGRI (eAmbrosia)', 'accessed': ACC, 'tier': 'official'}, WB_AREAS]), 'body': None,
        'history': ('In 1524 the town of Rust was given the right to mark its wine barrels with a crowned “R”. In 1681 it bought its town rights from Emperor Leopold I, partly with 500 buckets of Ausbruch. That sweet wine was long the backbone of the local wine trade. From the late 1980s Burgenland’s growers were the driving force of Austria’s new red wines. Since 1989 the Mittelburgenland has called itself Blaufränkischland, after its main grape.',
                    [(1524, 'Rust receives its wine privilege'), (1681, 'Rust buys its town rights'), (1989, 'Mittelburgenland begins to use the name Blaufränkischland')], [WB_AREAS, WB_WINE]),
        'wine': 'The grape juice must reach at least 15° KMW, which equals 9.5% vol of potential alcohol. The wine must have at least 9% vol of actual alcohol and at least 4 g/l of acidity.\n\nThe range runs from lively, fruity whites through powerful, full-bodied reds to noble-sweet wines.',
        'link': 'Loess and black earth lie mainly on the north-east shore of Lake Neusiedl. The Seewinkel, east of the lake, also has gravel, sand and salty soils. The slopes of the Leitha hills are limestone and slate, and the Mittelburgenland has heavy loam.\n\nSummers are dry and hot, winters cold with little snow. High humidity and autumn fog encourage noble rot, above all in the Seewinkel and around Rust, for sweet wines such as Beerenauslese and Trockenbeerenauslese. The lake, with its water and reed belt of 300 km², evens out the climate.\n\nWhite and red wines are made in about equal parts, the document says. The main whites are Welschriesling and Grüner Veltliner. Among the reds Zweigelt leads, either classic and fruity or powerful and dense. Trockenbeerenauslese and Eiswein are important too.\n\nLoess, loam and black earth suit powerful, dense reds; sand, slate and gravel give fruity, substantial whites. The lake keeps summer nights cool, which brings out the aroma of the grapes. On the slopes of the Eisenberg, in the south, the wines take on a fine mineral note.',
        'styles': {**AT_LEVELS, 'Ausbruch': 'Noble-sweet wine from Rust, from selected berries with noble rot'}, 'must': AT_MUST,
        'rules': {'note': 'Wine sold simply as Burgenland follows these general quality-wine rules. The smaller areas Neusiedlersee, Leithaberg, Ruster Ausbruch, Rosalia, Mittelburgenland and Eisenberg have DAC rules of their own; see their pages.'},
        'law': None,
        'note': KMW_NOTE + AT_TAIL,
        'summary': None,
    },
}
KA_LINK = """Some soils of the Kamptal are 270 million years old, from the Permian period. Loess, gravel and ancient bedrock make up the rest, with volcanic rock in places.

Hot Pannonian air from the east meets cool air from the Waldviertel. Rain adds up to 550 to 600 mm a year, and the average temperature is above 9 °C. In low places late frost can strike until the middle of May.

Grüner Veltliner is fruity with fine spice; Riesling is fragrant, elegant and mineral. Reserve wines are powerful with a pronounced grape aroma, sometimes with delicate notes of noble rot or oak.

Steep terraces without loess give powerful, mineral, long-lived Riesling. Broad terraces of clay and loess give powerful, fruity Grüner Veltliner. Warm days and cool nights bring fine aroma and lively acidity."""
AT['at-kamptal']['link'] = KA_LINK
KA_LADDER = [('Gebietswein (regional wine)', 11.5, 'Der vorhandene Alkoholgehalt ist am Hauptetikett bei der Kategorie Gebietswein mit mindestens 11,5% vol. und maximal 12,5% vol. […] anzugeben.'),
             ('Ortswein (village wine)', 12.0, 'bei den Kategorien Ortswein und Riedenwein mit mindestens 12,0% vol. anzugeben.'), ('Riedenwein (single-vineyard wine)', 12.0, 'bei den Kategorien Ortswein und Riedenwein mit mindestens 12,0% vol. anzugeben.')]
KA_STYLES = [('Kamptal DAC (Gebietswein)', 'Regional wine: light to medium, no noticeable oak'), ('Kamptal DAC with a village name (Ortswein)', 'Village wine: medium-bodied, no noticeable oak'),
             ('Kamptal DAC with a vineyard name (Riedenwein)', 'Single-vineyard wine: medium to powerful, at most medium oak'), ('Reserve', 'Released later: tested only from July of the second year')]


def austrian(rid, x):
    """Austrian areas: decree rules, plain-English versions of the two official texts, levels."""
    p = f'data/regions/{rid}.json'
    d = load(p)
    cl, ot = d['classification'], d['official_texts']
    y, note, src = x['year']
    cl['year_created'] = {'value': y, **({'unit': 'year'} if y else {}), 'sources': src, 'note': note}
    cl['governing_body'] = x['body']
    text, dates, src = x['history']
    d['history'] = {'text': text, 'key_dates': [{'year': a, 'event': b} for a, b in dates], 'sources': src}
    for k in ('wine', 'link'):
        ot[k].update(text=x[k], translated_by='editorial')
        ot[k]['sources'] = [german_note(s) for s in ot[k]['sources']]
    spec = {k: v for k, v in ot['wine']['sources'][0].items() if k != 'note'}
    old = [s for s in d['styles']['sources'] if 'figshare' in s['url']]
    keep = {k: v for k, v in d['styles']['rules'].items() if k.startswith('max_yield')}
    d['styles']['rules'] = {**keep, 'must_weight': x['must'], **x['rules']}
    d['styles']['sources'] = [s for s in (x['law'], spec, *old) if s]
    g = d['grapes']
    if rid == 'at-kamptal':
        g['permitted'] = [i for i, _ in KA5]
        g['spec_names'] = {**g['spec_names'], **{i: n for i, n in KA5[2:]}}
        g['note'] = 'The five grapes of the Kamptal DAC decree of 2024. The older EU document names only Grüner Veltliner and Riesling.'
        g['sources'] = [RIS_KA] + [s for s in g['sources'] if s['url'] != RIS_KA['url']]
    if rid in ('at-kamptal', 'at-wachau'):  # both official texts name these two as the main grapes
        g['principal'] = ['veltliner-gruen', 'riesling-weiss']
    d['gaps']['items'] = [i for i in d['gaps']['items'] if i['what'] != 'Year the name was first recognised']
    d['gaps']['checked'] = ACC
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1))
    p = f'data/wines/{rid}.json'
    w = load(p)
    st = w['styles']
    if rid == 'at-kamptal':
        gr = [{'id': i, 'name': n} for i, n in KA5]
        st['list'] = [{'name': n, 'name_en': e, 'colour': 'white', 'kinds': ['still'], 'grapes': gr, 'grapes_rule': 'Grüner Veltliner, Riesling, Chardonnay, Pinot Blanc or Pinot Gris, alone or blended', 'colour_basis': 'grapes'} for n, e in KA_STYLES]
        st['main_grapes'] = gr[:2]
        st['sources'] = [RIS_KA]
    else:
        for s in st['list']:
            s['name_en'] = x['styles'][s['name']]
    st['note'] = x['note']
    if x['law'] and x['law'] not in st['sources']:
        st['sources'] = st['sources'] + [x['law']]
    (ROOT / p).write_text(json.dumps(w, ensure_ascii=False, separators=(',', ':')))
    p = f'data/somm/{rid}.json'
    s = load(p)
    if x['summary']:
        s['summary'] = x['summary']
    if rid == 'at-kamptal':
        s['ladder'] = [{'term': t, 'min_total_alcohol': v, 'src': q} for t, v, q in KA_LADDER]
        s['shares'] = [{'wine': 'all wines', 'grapes': [{'name': n} for _, n in KA5], 'others': 'alone or blended', 'basis': 'blend',
                        'src': 'Der Wein wird aus den Qualitätsweinrebsorten „Grüner Veltliner“, „Riesling“, „Chardonnay“, „Weißburgunder“ oder „Grauburgunder“ bereitet. Der Wein kann sowohl sortenrein als auch als Cuvée aus diesen Sorten ausgebaut werden.'}]
        s['notes'] = 'Levels, alcohol and grapes follow the Austrian DAC decree of 2024 (BGBl. II No. 250/2024); the alcohol is the actual alcohol stated on the label. The taste words come from the older document in the EU register.'
    (ROOT / p).write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')))


def kamptal_indexes():
    """The 2024 decree adds three grapes: list Kamptal on their pages and in the web indexes too."""
    rid = 'at-kamptal'
    compact = lambda p, o: (ROOT / p).write_text(json.dumps(o, ensure_ascii=False, separators=(',', ':')))
    web = load('data/web/grapes.json')
    fam = load('data/web/families.json')
    for gid, _ in KA5:
        p = f'data/grapes/{gid}.json'
        g = load(p)
        if rid not in g['regions']:
            g['regions'] = sorted(g['regions'] + [rid])
            (ROOT / p).write_text(json.dumps(g, ensure_ascii=False, indent=1))
        web[gid][2] = len(g['regions'])
        for f in fam['families']:
            for m in f['members']:
                if m['id'] == gid and rid not in m['regions']:
                    m['regions'] = sorted(m['regions'] + [rid])
    compact('data/web/grapes.json', web)
    compact('data/web/families.json', fam)
    fac = load('data/web/facets.json')
    fac[rid]['g'] = [i for i, _ in KA5]
    compact('data/web/facets.json', fac)
    w = load('data/web/wines.json')
    w[rid]['s'] = len(KA_STYLES)
    compact('data/web/wines.json', w)


if __name__ == '__main__':
    for rid, x in R.items():
        german(rid, x)
    for rid, x in AT.items():
        austrian(rid, x)
    kamptal_indexes()
    print(len(R) + len(AT), 'regions')
