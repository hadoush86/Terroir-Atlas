"""Batch 12 (Georgia, Lebanon, Hungary, Romania, Croatia, 22 Dec 2026): facts read from the rule books and the wine bodies.

G holds areas without an EU rule book (Georgia keeps its own specifications, Lebanon has no appellation law): history and land.
R holds the EU areas; they go through the same steps as Batch 11. Also corrects “Obaideh”, which pointed to Chardonnay.
Safe to run again: every value is set, not appended. Run after batch11_spain_italy and before build_curated.
"""
import json
import batch8_portugal_greece as b8
import batch11_spain_italy as b11
from batch9_usa import ROOT, S, RULE, load
from batch11_spain_italy import style, wine, norm, STILL, SPARK, FORT, OXI

NWA = 'National Wine Agency of Georgia'
KA_PC = S('https://assets.publishing.service.gov.uk/media/641461b6d3bf7f79dbd3db34/Kakheti__Kakhuri_wine.pdf', 'Product specification: Kakheti (Kakhuri)', NWA + '; copy in the UK register')
AT_PC = S('https://assets.publishing.service.gov.uk/media/64145fad8fa8f5556ef304a5/Ateni__Atenuri_wine.pdf', 'Product specification: Ateni (Atenuri)', NWA + '; copy in the UK register')
GE_R = S('https://wine.gov.ge/En/WineMakingRegions', 'Winemaking regions', NWA)
GE_Q = S('https://wine.gov.ge/En/KvevriWine', 'Qvevri wine', NWA)
LB_H = S('https://shs.hal.science/halshs-00759834v1/document', 'Aux origines de la viticulture méditerranéenne : le vignoble du Mont Liban (R. Harfouche, 2012, in French)', 'HAL open archive (CNRS)', 'scholarly')
LB_B = S('https://shs.hal.science/halshs-00992404/document', 'Food-processing industry and local development: wine in the Bekaa (L. Bou-Antoun, 2014)', 'HAL open archive (CNRS)', 'scholarly')
LB_D = S('https://www.mdpi.com/2073-4425/15/12/1617', 'Exploring Lost Autochthonous Vitis vinifera Varieties in Lebanon (Genes, 2024)', 'MDPI', 'scholarly')

b8.LANG.update(hu='Hungarian', ro='Romanian', hr='Croatian')
MA = 'Ministry of Agriculture of Hungary'
TO_PC = S('https://boraszat.kormany.hu/download/b/85/53000/TOKAJ%20term%C3%A9kle%C3%ADr%C3%A1s%20%2810%20v%C3%A1ltozat%29%20kn.pdf', 'Tokaj: product specification, version 10, for grapes picked after 1 August 2025 (in Hungarian)', MA)
EG_PC = S('https://boraszat.kormany.hu/download/d/c7/63000/Eger_OEM_term%C3%A9kle%C3%ADr%C3%A1s_v6.pdf', 'Eger: product specification, version 6, from the 2023 harvest (in Hungarian)', MA)
EG_BK = S('https://gi.kormany.hu/download/2/30/73000/EGRI%20BIKAV%C3%89R%20term%C3%A9kle%C3%ADr%C3%A1s_honlapra.pdf', 'Egri Bikavér: product specification, 2023 (in Hungarian)', MA)
EG_CS = S('https://gi.kormany.hu/download/4/30/73000/EGRI%20CSILLAG%20term%C3%A9kle%C3%ADr%C3%A1s_honlapra.pdf', 'Egri Csillag: product specification, 2023 (in Hungarian)', MA)
VI_PC = S('https://boraszat.kormany.hu/download/6/6c/62000/VILL%C3%81NY_term%C3%A9kle%C3%ADr%C3%A1s%205-v%C3%A1ltozat%20kn.pdf', 'Villány: product specification, version 5, for grapes picked after 1 August 2019 (in Hungarian)', MA)
BOR = lambda slug, title: S(f'https://bor.hu/en/{slug}/', title, 'Wines of Hungary (bor.hu, Hungarian wine marketing agency)')
TO_B, EG_B = BOR('tokaji-wine-district', 'Tokaj wine district'), BOR('egri-wine-district', 'Eger wine district')
VI_B = S('https://bor.hu/en/?p=9679', 'Villány wine district', 'Wines of Hungary (bor.hu, Hungarian wine marketing agency)')
EG_W = S('https://www.egriborvidek.hu/en/eger-wine-region/', 'Eger wine region', 'Eger wine region (Egri Borvidék)')

G = {
    'ge-kakheti-kakhuri': {
        'history': ('Research and digs show that people have made wine in Georgia for 8,000 years. The first important written study of Kakheti’s vines dates from the 18th century. In the 19th century, princely estates such as that of A. Chavchavadze became famous. Phylloxera, a pest that kills vines, then struck, and growers replanted with grafted vines from the 1920s. A research station opened at Gurjaani in 1922. In 2013, UNESCO listed the Georgian way of making wine in qvevri, large clay jars buried in the ground.',
                    [(1922, 'A wine research station opens in Kakheti'), (2007, 'Kakheti is registered as an appellation of origin'), (2013, 'UNESCO lists qvevri winemaking as living heritage')], [KA_PC, GE_Q]),
        'land': ('Kakheti is the south-east corner of Georgia. The Caucasus mountains close it off to the north-east. Vines grow at 200 to 750 metres, along two rivers, the Alazani and the Iori.\n\nSummers are hot, and their second half is often dry. Winters are mild, with little snow. Rainfall is 400 to 800 mm a year.\n\nSoils change from place to place: dark, rich earth, brown earth, and river soils that can be stony.', [KA_PC, GE_R]),
        'search': ['kakheti', 'kakhetia', 'kacheti'],
    },
    'ge-atenuri': {
        'history': ('A “royal vineyard” is known at Ateni from the 11th century. An 18th-century writer called Ateni’s wine the best in Georgia. The juice fermented slowly in clay jars in a cold cellar, which kept natural bubbles in the wine. A modern winery opened in the 1950s and closed in the early 1990s. Winemaking in the gorge began to grow again in 2010.',
                    [(2007, 'Atenuri is registered as an appellation of origin'), (2010, 'Winemaking returns to the Ateni gorge')], [AT_PC]),
        'land': ('Ateni is a gorge south of the city of Gori, in the heart of the Kartli wine region. Vines grow at 580 to 750 metres, on brown and river soils.\n\nSummers are hot and winters cold. August averages 22 °C and January −1.5 °C. Rainfall is about 560 mm a year. July and August are so dry that the vines need watering. Hills on both sides keep strong winds out.', [AT_PC, GE_R]),
        'search': ['kartli', 'shida kartli', 'ateni', 'inner kartli'],
    },
    'lb-bekaa-valley': {
        'history': ('The Roman temple of Bacchus at Baalbek shows how old wine is in this valley. Under Ottoman rule, wine was allowed only for religious use. In 1857 Jesuit priests founded a house at Ksara, near Zahlé, and planted vines for their own wine. The first commercial wine followed about ten years later, made by a French engineer, François-Eugène Brun. Trade grew from 1920, when many French soldiers were stationed here.',
                    [(1857, 'Jesuit priests found Ksara and plant vines'), (1868, 'The first commercial winery opens at Chtaura'), (1920, 'Wine sales grow under the French mandate')], [LB_H, LB_B]),
        'land': ('The Bekaa is a high plain, and the large vineyards lie on the slopes at its edges, at 900 to 1,400 metres. Near Aïnata, in the district of Baalbek, vines grow even at 1,700 metres.\n\nMost vines today are western varieties, first brought by the Jesuits. Syrah and Cabernet Sauvignon are gaining ground. Grapes are still picked by hand.', [LB_H]),
        'search': ['bekaa', 'beqaa', 'bekaa valley', 'beqaa valley', 'obaideh', 'obeideh', 'obeidi', 'obeidy'],
    },
}

TOK = 'Furmint, Hárslevelű, Sárgamuskotály, Zéta, Kövérszőlő, Kabar'
TOG = [('furmint', 'Furmint'), ('harslevelue', 'Hárslevelű'), ('muscat-a-petits-grains-blancs', 'Sárgamuskotály'), ('zeta', 'Zéta'), ('grasa-de-cotnari', 'Kövérszőlő'), ('kabar', 'Kabar')]

R = {
    # ---- chunk 2 ----
    'hu-tokaj': {
        'spec': TO_PC, 'body': 'Tokaji Borvidék Hegyközségi Tanácsa (council of the Tokaj wine district)',
        'year': (1737, 'A royal decree of 1737 set the borders of the wine area. The name was entered in the international register of the Lisbon Agreement in 1970. The EU register dates its protection from 2006.', [TO_PC, TO_B]),
        'history': ('Written records of vines here go back to the 13th century, when people also began to dig the cellars. The first record of aszú, the sweet wine from shrivelled grapes, dates from 1571. In 1631 the priest Máté Szepsi Laczkó made an aszú from the Oremus vineyard. Louis XIV of France is said to have called it “the king of wines, and the wine of kings”. In 1737 a royal decree fixed the borders of the wine area, one of the first such rules in the world. From 1886, phylloxera, a pest that kills vines, destroyed 90% of the vineyards within ten years. In 2002, UNESCO made the area a World Heritage Site.',
                    [(1571, 'First written record of aszú wine'), (1737, 'A royal decree fixes the borders of the area'), (1886, 'Phylloxera arrives and destroys 90% of the vines in ten years'), (2002, 'UNESCO World Heritage Site')], [TO_PC, TO_B]),
        'wine': ('Tokaj makes both dry and very sweet white wines.\n\nThe sweet ones come from grapes that shrivel on the vine, helped by a mould called noble rot. Aszú is the most famous: the shrivelled berries are picked one by one and soaked in must or wine. It tastes of honey, flowers and dried fruit, with fine acidity.\n\nEszencia is the thick juice that runs from the berries by itself. It has almost no taste of alcohol. Szamorodni is made from whole bunches, dry or sweet. The dry one ages under a layer of yeast and can taste of walnut.\n\nThe ordinary white wine is fresh, with flowers and fruit, a full body and lively acidity.',
                 'Aszú. Illata: a primer szőlőaromák (friss virágok, mézes jegyek), valamint az erjedés és érlelés során képződő szekunder (aszalt gyümölcsös) jegyek és az aszú (Botrytisz) jelleg komplex keveréke jellemzi […] Édes olajosság, finom savak. Fehér bor. Illata: üde, virágos, gyümölcsös […] Íze: testes […] Élénk, kerek savak, gazdag, telt ízek.'),
        'link': ('Tokaj lies in north-east Hungary, on the southern edge of the Zemplén mountains. Vines grow at 100 to 300 metres.\n\nTwo rivers, the Bodrog and the Tisza, bring mist in autumn. The mist helps noble rot to grow on the grapes. The mountains shelter the vines from the north.\n\nThe rocks and soils vary a lot, and many of them come from old volcanoes. The average temperature is 10.8 °C over the year, with 525 mm of rain and about 2,000 hours of sun.',
                 'a térség klímája, mikroklímája, amelyet jelentősen alakítanak a térséget érintő folyók (Bodrog, Tisza) […] rendkívül fontos az őszi, aszúsodást segítő időjárási feltételek rendszeres kialakulása […] a borvidék domborzata, klimatikusan védett elhelyezkedése a Zempléni-hegység déli, dél-keleti szegélyén […] rendkívül színes, jelentős mértékben vulkanikus eredetű kőzet és talaj összetétele […] Éves hőmérsékleti átlag 10,8 °C'),
        'list': [style('Eszencia', 'Juice that runs from noble-rot berries by itself, barely fermented; at least 450 g of sugar per litre', 'white', ['sweet'], TOK, TOG),
                 style('Aszú', 'Sweet wine from noble-rot berries soaked in must or wine; at least 120 g of sugar per litre and 18 months in barrel', 'white', ['sweet'], TOK, TOG),
                 style('Száraz Szamorodni', 'Dry Szamorodni: whole bunches, some with noble rot; at least 24 months in barrel', 'white', STILL, TOK, TOG),
                 style('Édes Szamorodni', 'Sweet Szamorodni: whole bunches, some with noble rot; at least 6 months in barrel', 'white', ['sweet'], TOK, TOG),
                 style('Fordítás', 'Sweet wine from must or wine poured over pressed aszú paste; at least 6 months in barrel', 'white', ['sweet'], TOK, TOG),
                 style('Máslás', 'Sweet wine from must or wine poured over the lees of aszú or szamorodni; at least 6 months in barrel', 'white', ['sweet'], TOK, TOG),
                 style('Késői szüretelésű bor', 'Late-harvest wine; at least 45 g of sugar per litre', 'white', ['sweet'], TOK, TOG),
                 style('Fehér bor', 'White wine, most often dry', 'white', STILL, TOK, TOG),
                 style('Pezsgő', 'Sparkling wine with its second fermentation in the bottle; at least 9 months in bottle', 'white', SPARK, TOK, TOG)],
        'styles': {},
        'tasting': [wine('Eszencia', 'Eszencia', 'white', 'sweet', 'light gold to deep amber', 'very concentrated: honey and dried fruit', 'thick and oily, with hardly any taste of alcohol; very sweet, balanced by lively acidity', 'Illata: rendkívül koncentrált, gazdag botrytiszes szőlő mézes, aszalt gyümölcsös jegyeit […] Íze: sűrű, olajos textúrájú, komplex szinte észrevehetetlen alkoholtartalommal'),
                    wine('Aszú', 'Aszú', 'white', 'sweet', 'light gold to deep amber', 'fresh flowers, honey and dried fruit', 'complex: flowers, honey and fruit; sweet and oily, with fine acidity', 'a primer szőlőaromák (friss virágok, mézes jegyek), valamint […] (aszalt gyümölcsös) jegyek […] Édes olajosság, finom savak.'),
                    wine('Száraz Szamorodni', 'Dry Szamorodni', 'white', 'still', 'light gold to deep gold', 'noble rot and ageing', 'complex and smooth, with lively acidity; can taste of walnut from ageing under yeast', 'Élénk savtartalma ellenére sima struktúra, amit a hátyaélesztő alatti érlési ízek kialakulása egészít ki (pl. diós jelleg).'),
                    wine('Édes Szamorodni', 'Sweet Szamorodni', 'white', 'sweet', 'light gold to deep gold', 'noble rot and ageing', 'honey and fruit, with notes from ageing', 'meghatározóak a botrytiszből származó mézes, gyümölcsös jegyek, valamint az érlelés során képződő aromák.'),
                    wine('Fordítás', 'Fordítás', 'white', 'sweet', 'greenish yellow to deep gold', 'noble rot and ageing', 'honey and fruit, with clear tannin from the skins of the aszú berries', 'az aszúszemek héjából származó magas cserzőanyag tartalom meghatározó sajátossága a bornak. Édes bor.'),
                    wine('Máslás', 'Máslás', 'white', 'sweet', 'greenish yellow to deep gold', 'noble rot and ageing', 'honey and fruit, with a yeasty note from the lees', 'az aszúseprőből származó élesztős jegyek is meghatározó sajátosságai a bornak. Édes bor.'),
                    wine('Késői szüretelésű bor', 'Late harvest', 'white', 'sweet', 'light gold to deep gold', 'intense: flowers, fruit and spice', 'fresh and dried fruit, honey and flowers; oily, with a fine balance', 'Olajos textura. […] (friss, szárított gyümölcsös, mézes, virágos jegyek). Komplex, finom savcukor-alkohol egyensúly.'),
                    wine('Fehér bor', 'White', 'white', 'still', 'pale greenish yellow to gold', 'fresh: flowers and fruit', 'full-bodied, with lively, round acidity', 'Illata: üde, virágos, gyümölcsös […] Íze: testes […] Élénk, kerek savak, gazdag, telt ízek.'),
                    wine('Pezsgő', 'Sparkling', 'white', 'sparkling', 'pale and bright', 'clean, medium-intense fruit', 'lively acidity and rich fruit, with yeasty notes from ageing', 'élénk savtartalom, tiszta szőlőzamat, gazdag gyümölöcsösség érlelt, élesztős jegyekkel')],
        'steps': [{'term': 'White wine', 'min_natural_alcohol': 10.6, 'min_total_alcohol': 10.6, 'src': 'Fehér bor 10,60 […] Fehér bor: 10,60 %vol (17 °MM)'}, {'term': 'Late harvest', 'min_natural_alcohol': 13.6, 'min_total_alcohol': 13.6, 'src': 'Késői szüretelésű bor 13,60 […] 13,6 %vol (21 °MM)'},
                  {'term': 'Dry Szamorodni', 'min_total_alcohol': 12, 'wood_months': 24, 'src': 'Száraz Szamorodni 12,00 […] minimum 24 hónapig tartó érlelés fahordóban'}, {'term': 'Sweet Szamorodni', 'min_total_alcohol': 16, 'wood_months': 6, 'src': 'Édes Szamorodni 16,00 […] minimum 6 hónapig tartó érlelés fahordóban'},
                  {'term': 'Aszú', 'min_total_alcohol': 19, 'wood_months': 18, 'src': 'Aszú 19,00 […] minimum 18 hónapig tartó érlelés fahordóban'}, {'term': 'Eszencia', 'min_total_alcohol': 27.75, 'src': 'Eszencia 27,75'}],
        'somm_notes': 'Total alcohol counts the alcohol in the wine plus what its sugar could still become. Actual alcohol is lower: at least 9% for aszú and only 1.2 to 8% for Eszencia.',
        'rules': {'max_yield_hl_ha': 100, 'max_yield_kg_ha': 14000, 'min_planting_density_vines_ha': 4000,
                  'must_weight': [{'term': 'Aszú berries for Eszencia and Aszú: minimum sugar', 'value': 26.08, 'unit': '% potential alcohol'}],
                  'ageing': [RULE('Eszencia and Aszú', 'On sale from 1 January of the third year after the harvest at the earliest. Aszú needs at least 18 months in barrel.'),
                             RULE('Dry Szamorodni', 'At least 24 months in barrel (Hungarian rule book, for grapes picked from August 2025); the EU text published in 2026 gives 6 months. On sale from 1 January of the third year after the harvest'),
                             RULE('Sweet Szamorodni, Fordítás and Máslás', 'At least 6 months in barrel; on sale from 1 January of the second year after the harvest'),
                             RULE('Sparkling wine', 'At least 9 months in bottle, 90 days of it on the lees')],
                  'note': 'The yield limits are for white wine. Other wines are limited to 10,000 kg of grapes and 70 hl per hectare. “6 puttonyos” may be shown only on aszú with at least 150 g of sugar per litre. All wines must show their vintage.'},
        'principal': ['furmint', 'harslevelue', 'muscat-a-petits-grains-blancs', 'zeta', 'grasa-de-cotnari', 'kabar'],
        'grapes_note': 'Six grapes are allowed: Furmint, Hárslevelű, Sárgamuskotály (Yellow Muscat), Zéta, Kövérszőlő and Kabar. The last three are far less planted.',
        'note': 'Read from version 10 of the rule book. Aszúeszencia is no longer a wine type of its own.',
        'summary': 'White wines from bone dry to extremely sweet. The dry whites are fresh and full-bodied. The noble-rot wines taste of honey, flowers and dried fruit, with fine, lively acidity.',
    },
    'hu-eger': {
        'spec': EG_PC, 'body': 'Egri Borvidék Hegyközségi Tanácsa (council of the Eger wine district)',
        'year': (1970, 'Entered in the international register of the Lisbon Agreement on 15 September 1970. The EU register dates its protection from 2006.', [EG_PC]),
        'history': ('King Stephen gave the wine tithe of the Eger valley to the bishops of Eger, as a charter of 1261 recalls. After the Mongol invasion of 1241, settlers from Wallonia probably brought French ways of growing vines and storing wine in barrels. Serbs who fled the Ottomans brought the Kadarka grape and taught people to make red wine. The name Bikavér, “bull’s blood”, is first found in a document of 1851. The blend as we know it dates from the early 20th century. In 2023 Egri Bikavér and the white Egri Csillag got rule books of their own.',
                    [(1261, 'A royal charter recalls the gift of the wine tithe to the bishops'), (1851, 'Oldest known document that names Bikavér from Eger'), (1970, 'International registration of the name Eger'), (2023, 'Egri Bikavér and Egri Csillag get rule books of their own')], [EG_PC, EG_W, EG_B]),
        'wine': ('Eger is a cool area that makes both red and white wine.\n\nThe reds have fairly little tannin, long flavour and notes of sour cherry, raspberry, spice and chocolate. The whites are fresh, with more acidity than whites from further south.\n\nThe most famous wine is Egri Bikavér, or “bull’s blood”. It is a dry red blend of at least four grapes, led by Kékfrankos. No single grape may stand out. Its white partner is Egri Csillag, “Star of Eger”.\n\nThere are three quality steps: Classicus, Superior and Grand Superior.',
                 'A vörösborok viszonylag kevés tannintartalommal rendelkeznek, […] hosszú ízekkel, különböző erőteljes gyümölcs és fűszeres aromákkal bíró hosszú idejű érlelésre is alkalmas borok. […] a borvidék a házasított borok, kiemelten az Egri Bikavér hazája.'),
        'link': ('Eger lies in north-east Hungary, at the foot of the Bükk mountains. Most vines grow on flat ridges and on gentle slopes that face south, west or east.\n\nThe mountains protect the vines from winter frost. After hot days, a wind from the hills brings cool nights. This keeps acidity and fresh fruit in the wine.\n\nMost soils lie on volcanic rock called rhyolite tuff. The steep Nagy-Eged hill is different: it is limestone from an old sea. The average temperature is 10.65 °C, with 593 mm of rain a year.',
                 'A borvidék általános klimatikus adottságait a Bükk-hegység közelsége alakítja leginkább. Ebből fakad a téli fagyok elleni védettség, a meleg nyári és őszi napok után pedig a „hegyi szélnek” köszönhető hűvös éjszakák biztosítják szőlőinkben a finom elegáns savak és az elsődleges gyümölcs aromák megmaradását.'),
        'list': [style('Classicus muskotály', 'Muscat-scented white wine, dry to sweet', 'white', STILL), style('Classicus siller', 'Siller: a light red wine, darker than rosé; dry', 'red', STILL), style('Classicus rozé', 'Rosé wine', 'rose', STILL),
                 style('Classicus fehér', 'White wine, dry to sweet', 'white', STILL), style('Classicus vörös', 'Red wine, dry to sweet', 'red', STILL), style('Superior fehér', 'Riper, longer white wine from a smaller crop', 'white', STILL),
                 style('Superior vörös', 'Deeper red wine with clear notes of ageing, from a smaller crop', 'red', STILL), style('Superior késői szüretelésű', 'Late-harvest wine, white or red', None, ['sweet']),
                 style('Grand Superior fehér', 'Top white wine from one named vineyard; aged at least 6 months', 'white', STILL), style('Grand Superior vörös', 'Top red wine from one named vineyard, long aged', 'red', STILL),
                 style('Egri Bikavér', '“Bull’s blood”: dry red blend of at least four grapes, 30 to 65% Kékfrankos; under its own rule book since 2023', 'red', STILL, 'At least four grapes, each above 5%; Kékfrankos 30 to 65% and always the largest share', [('blaufraenkisch', 'Kékfrankos')]),
                 style('Egri Csillag', '“Star of Eger”: dry white blend of at least four grapes; under its own rule book since 2023', 'white', STILL, 'At least four grapes')],
        'styles': {},
        'tasting': [wine('Egri Bikavér Classicus', 'Bikavér Classicus', 'red', 'still', 'garnet to deep ruby', 'rich spice and fruit, both fresh and aged', 'dry, without much tannin; no single grape stands out', 'Kékfrankos alapú, száraz vörösbor házasítás, amely gazdag fűszeres, valamint gyümölcs jelleget mutató illat- és íz világgal rendelkezik, tanninhangsúly nélkül.'),
                    wine('Egri Bikavér Superior', 'Bikavér Superior', 'red', 'still', 'deeper garnet to deep ruby', 'rich spice and fruit', 'dry, ripe and full-bodied from long ageing in barrel and bottle', 'a hosszú hordós és palackos érlelés következtében érett, testes bor.'),
                    wine('Egri Csillag Classicus', 'Csillag Classicus', 'white', 'still', 'greenish white to yellow', 'fruit, flowers or both', 'dry and fresh, with intense fruit; no single grape or oak stands out', 'friss üde jellegű, gyümölcsillatokat és/vagy virágillatokat magában hordozó, intenzív gyümölcs ízekkel rendelkező száraz fehérbor'),
                    wine('Classicus fehér', 'White', 'white', 'still', 'greenish white to yellow', 'fruit typical of the grape', 'fresh and long; dry to sweet', 'friss, üde jellegű, hosszú ízű bor, amely fajtabor esetében a fajtára jellemző gyümölcs és egyéb illatokkal, ízekkel rendelkezik.'),
                    wine('Classicus vörös', 'Red', 'red', 'still', 'garnet to deep ruby', 'sour cherry, raspberry, walnut, currant; cinnamon, vanilla, chocolate, tobacco', 'velvety, with rounded acidity', 'Bársonyos ízzel, testességgel rendelkező borok, amelyek gyümölcs (meggy, málna, dió, ribizli stb.) és fűszeres (fahéj, vanília, csokoládé, dohány stb.) aromákkal bírnak'),
                    wine('Classicus rozé', 'Rosé', 'rose', 'still', 'onion skin to pink', 'raspberry, peach, sour cherry, currant; sometimes flowers', 'light and fresh, with lively acidity', 'gyümölcs ízekkel (málna, őszibarack, meggy, ribizli, szamóca stb.), esetleg virág aromákkal rendelkező könnyed, élénk savakkal bíró friss bor.'),
                    wine('Classicus siller', 'Siller', 'red', 'still', 'light red with orange glints', 'fruit and spice', 'dry, fuller and drier in the mouth than rosé', 'világos vörös színárnyalatú bor. Narancssárga reflexekkel, teltebb, fanyarabb ízekkel bíró száraz bor'),
                    wine('Superior késői szüretelésű', 'Late harvest', None, 'sweet', 'greenish white to yellow, or garnet to deep ruby', 'overripe grapes, such as raisin; sometimes noble rot', None, 'a túlérett szőlőre utaló illatok és zamatok (pl. a mazsola) uralkodnak, de megjelenhetnek a nemes rothadás által képződött ún. „botrytiszes” aromák is.')],
        'steps': [{'term': 'Classicus (white)', 'min_natural_alcohol': 9.83, 'min_total_alcohol': 11, 'src': 'Classicus fehér 11,0 […] 9,83 %vol (16 °MM)'}, {'term': 'Classicus (red)', 'min_natural_alcohol': 10.6, 'min_total_alcohol': 11, 'src': 'Classicus vörös 11,0 […] 10,60 %vol (17 °MM)'},
                  {'term': 'Superior (white and red)', 'min_natural_alcohol': 12.83, 'min_total_alcohol': 12.5, 'src': 'Superior fehér 12,5 […] 12,83 %vol (20 MM°) minden szőlőfajta esetében'}, {'term': 'Grand Superior (white and red)', 'min_natural_alcohol': 12.83, 'min_total_alcohol': 12.5, 'src': 'Grand superior fehér 12,5 […] 12,83 %vol (20 MM°)'},
                  {'term': 'Egri Bikavér Classicus', 'min_total_alcohol': 12, 'wood_months': 6, 'src': 'Classicus 12,0 […] a bort legalább 6 hónapig fahordóban kell érlelni'}, {'term': 'Egri Bikavér Superior and Grand Superior', 'min_total_alcohol': 12.5, 'wood_months': 12, 'src': 'Superior 12,5 […] a bort legalább 12 hónapig fahordóban kell érlelni'}],
        'shares': [{'wine': 'Egri Bikavér', 'grapes': [{'name': 'Kékfrankos', 'min': 30, 'max': 65}], 'others': 'at least three other permitted grapes, each above 5%', 'basis': 'blend', 'src': 'legalább négy szőlőfajta bora házasítása kötelező […] a Kékfrankos fajta arányának 30 és 65% között kell lennie'}],
        'somm_notes': 'Bikavér may hold at most 5 g of sugar per litre. Some grapes need riper fruit than the minimum shown for Classicus: 12.08% for Cabernet Franc, Merlot, Pinot Noir and Syrah, for example.',
        'rules': {'max_yield_hl_ha': 100, 'max_yield_kg_ha': 13600, 'min_planting_density_vines_ha': 3700,
                  'ageing': [RULE('Grand Superior (white)', 'At least 6 months'), RULE('Egri Bikavér Classicus', 'At least 6 months in barrel, except for wine from Blauburger, Kadarka, Kékoportó, Turán and Zweigelt; at least 8 days on the skins'),
                             RULE('Egri Bikavér Superior and Grand Superior', 'At least 12 months in barrel; at least 14 days on the skins')],
                  'note': 'The yield limits are for Classicus wines. Superior: 60 hl per hectare; Grand Superior: 35 hl. A vineyard name may be shown only on Grand Superior wines, and there it must be. Bikavér and Csillag follow their own rule books of 2023.'},
        'principal': ['blaufraenkisch', 'harslevelue', 'kadarka-kek', 'cabernet-franc', 'merlot-noir', 'welschriesling', 'chardonnay-blanc'],
        'grapes_note': 'The rule book allows almost 50 grapes. The main names shown are a selection made for this atlas.',
        'note': 'Read from version 6 of the rule book (2023), and from the separate rule books of Egri Bikavér and Egri Csillag.',
        'summary': 'Fresh whites and spicy, fruity reds with fairly little tannin. Bikavér is a dry red blend led by Kékfrankos; Csillag is its dry white partner.',
    },
    'hu-villany': {
        'spec': VI_PC, 'body': 'Villányi Borvidék Hegyközségi Tanácsa (council of the Villány wine district)',
        'year': (2005, 'Villány brought in its own system of protection in 2005, required from the 2006 harvest. The EU register dates its protection from 2006.', [VI_PC, VI_B]),
        'history': ('The Romans grew vines here: an altar stone records the planting of a vineyard of about 50 hectares. A charter of 1249 names vineyards at Harsány. From the 15th century, Serb settlers brought the Kadarka grape and the skill of making red wine. From the 1740s, German settlers brought Portugieser. After phylloxera, a pest that kills vines, growers planted French grapes such as Cabernet Franc. In 2005 Villány was quick to set its own quality rules. The top level, for Cabernet Franc only, came in 2014.',
                    [(1249, 'A royal charter names vineyards at Harsány'), (2005, 'Villány sets its own quality rules'), (2014, 'The top level, Super Premium, is added for Cabernet Franc')], [VI_PC, VI_B]),
        'wine': ('Villány is best known for red wine.\n\nThe simple reds are fruity and soft. Classicus reds taste of blue and red berries, such as plum, blackberry and blackcurrant, with fine tannin. Premium reds are full and concentrated, with cherry, jam, spice and chocolate, and at least a year in barrel.\n\nThe top wine, Super Premium, is pure Cabernet Franc. On the label it is called Villányi Franc. It tastes of sloe, wild strawberry and plum, and it is made to age.\n\nWhite and rosé wines are fresh and fruity.',
                 'A Villányi super premium borok, amelyek 100%-ban Cabernet franc fajtából készülnek […] Nagy formátumú bor, testes, vastag, komplex bor, elegáns, amelyben megjelenik a Villányra jellemző kedvesség, kerekség, gyümölcsösség. A bor hosszú utóízzel bír és hosszabb távú érlelésre is alkalmas.'),
        'link': ('Villány is the southernmost wine area in Hungary. The vines cover the south slopes of the Villány hills for about 25 km.\n\nThe hills keep cold air out from the north, and the climate is partly Mediterranean. Spring comes here first in Hungary. Winters are mild. The average temperature is about 11 °C, with 700 mm of rain a year.\n\nThe hills are limestone and dolomite. On top lies loess, a fine yellow earth blown in by the wind, rich in lime.',
                 'A borvidék Magyarország legdélebbre fekvő borvidéke. A helyi éghajlatot a kontinentális és a mediterrán hatás határozza meg. Magyarországon itt köszönt be először a tavasz és a napsütéses órák száma is magasabb az országos átlagnál. […] középső-triász kori mészkőből és dolomitból […] mészben gazdag agyagos lösz'),
        'list': [style('Fehér', 'White wine', 'white', STILL), style('Rozé', 'Rosé wine', 'rose', STILL), style('Vörös', 'Red wine', 'red', STILL), style('Késői szüretelésű', 'Late-harvest white wine', 'white', ['sweet']),
                 style('Classicus fehér', 'Classicus white: from a smaller crop, not sweetened', 'white', STILL), style('Classicus rozé', 'Classicus rosé: from a smaller crop, not sweetened', 'rose', STILL), style('Classicus vörös', 'Classicus red: from a smaller crop, not sweetened', 'red', STILL),
                 style('Classicus vörös Redy', 'Redy: a young, light, fruity red blend led by Portugieser', 'red', STILL, '51 to 66% Portugieser (Kékoportó); 20 to 49% Blauburger, Kadarka, Kékfrankos and Zweigelt; up to 14% other grapes', [('portugieser-blau', 'Kékoportó')]),
                 style('Classicus késői szüretelésű', 'Classicus late-harvest white wine', 'white', ['sweet']), style('Premium fehér', 'Premium white: ripe, creamy and aged in barrel', 'white', STILL),
                 style('Premium vörös', 'Premium red: at least 1 year in barrel (6 months for wines sold as Kadarka or Portugieser)', 'red', STILL), style('Premium késői szüretelésű', 'Premium late-harvest white wine', 'white', ['sweet']),
                 style('Super Premium vörös (Villányi Franc)', 'Top red wine: at least 2 years of ageing, 1 of them in barrel', 'red', STILL, '100% Cabernet Franc', [('cabernet-franc', 'Cabernet Franc')]),
                 style('Pezsgő', 'Sparkling wine, white or rosé', None, SPARK), style('Gyöngyözőbor', 'Lightly sparkling wine with added carbon dioxide, white or rosé', None, ['semi-sparkling'])],
        'styles': {},
        'tasting': [wine('Vörös', 'Red', 'red', 'still', 'pale red to deep red', 'fruit and spice', 'full-bodied, with soft, balanced acidity', 'Színe halványpirostól mélyvörösig változhat, testesek, komplex ízvilágúak, ahol a gyümölcsös és fűszeres aromák egyaránt jelen lehetnek. Harmonikus, lágy savak jellemzik.'),
                    wine('Classicus vörös', 'Classicus red', 'red', 'still', 'light ruby to deep red', 'plum, blackberry, blackcurrant and raspberry; spice', 'velvety to full, with silky acidity, fine tannin and a long finish', '(szilva, szeder, fekete ribizli, málna stb. jellemző) […] Karakterük a bársonyostól a testesig terjedhet selymes savakkal és finom tanninokkal.'),
                    wine('Classicus vörös Redy', 'Redy', 'red', 'still', 'purple or ruby, medium deep', 'red and black berries, with a hint of flowers and spice', 'dry, light to medium-bodied, lively and fruity', 'az elsődleges piros és feketebogyós gyümölcsök a meghatározók […] könnyed-maximum közepes test'),
                    wine('Premium vörös', 'Premium red', 'red', 'still', 'light ruby to very dark red, even violet', 'cherry, sour cherry, raspberry, plum, blackcurrant; dried fruit, jam, spice, chocolate', 'full and concentrated, marked by the barrel', '(cseresznye, meggy, málna, szamóca, szilva, fekete ribizli, szeder stb.) […] akár csokoládés íz és zamatanyagokkal.'),
                    wine('Super Premium vörös', 'Super Premium red (Villányi Franc)', 'red', 'still', 'deep red, even violet', 'sloe, wild strawberry and plum; dried fruit and jam', 'full, thick and elegant, with a long finish and notes of the barrel', 'a cabernet franc-ra jellemző kökény, erdei szamóca, szilva íz- és zamatanyagok dominálnak […] Nagyformátumú, elegáns bor.'),
                    wine('Fehér', 'White', 'white', 'still', 'white to gold, with green and yellow tints', 'fresh: citrus, flowers, honey; sometimes spice', 'fine, soft acidity', '(citrusfélék, virág, mézillatok stb.). Savai finomak, harmonikusan lágyak.'),
                    wine('Premium fehér', 'Premium white', 'white', 'still', 'light yellow to gold', 'very complex: fruit and cream', 'full and aged, marked by the barrel', 'Illat és zamatanyagai igen összetettek, elegáns, gyümölcsös és krémes jellemzőkkel. Testes, érlelt borok'),
                    wine('Rozé', 'Rosé', 'rose', 'still', 'onion skin to light red', 'fruit', 'fresh and light, with no taste of the barrel', 'Friss, gyümölcsös zamatú, üde, könnyed borok. Fahordós érlelés jegyei sem ízében, sem illatában nem érződnek')],
        'steps': [{'term': 'Villány', 'min_natural_alcohol': 9, 'min_total_alcohol': 9, 'src': '14,9 MM° - 9 V/V%'}, {'term': 'Classicus', 'min_natural_alcohol': 9, 'min_total_alcohol': 9, 'src': 'Classicus vörös 14,9 MM° - 9 V/V%'},
                  {'term': 'Premium (white)', 'min_total_alcohol': 11.3, 'src': 'Premium fehér 11,3'}, {'term': 'Premium (red)', 'min_total_alcohol': 10.9, 'wood_months': 12, 'src': 'Premium vörös 10,9 […] Legalább 1 évig fahordóban kell érlelni.'},
                  {'term': 'Super Premium (red)', 'min_natural_alcohol': 12.83, 'min_total_alcohol': 12.83, 'min_ageing_months': 24, 'wood_months': 12, 'src': 'Legalább 2 évig kell érlelni, amelyből a fahordóban történő érlelés ideje legalább 1 év'}],
        'shares': [{'wine': 'Classicus Redy', 'grapes': [{'name': 'Kékoportó (Portugieser)', 'min': 51, 'max': 66}], 'others': '20 to 49% Blauburger, Kadarka, Kékfrankos and Zweigelt; up to 14% other grapes', 'basis': 'blend', 'src': 'a Kékoportó szőlőfajta arányának 51-66% között kell lennie'}],
        'somm_notes': 'Only six grapes may give off-dry or sweet still wine: Hárslevelű, Muscat Ottonel, Olaszrizling, Riesling, Yellow Muscat and Tramini. The sugar must come from the grapes. For Premium wines the ripeness needed depends on the grape.',
        'rules': {'max_yield_hl_ha': 100, 'max_yield_kg_ha': 14000, 'min_planting_density_vines_ha': 3300,
                  'ageing': [RULE('Premium red', 'At least 1 year in barrel; 6 months for wines sold as Kadarka or Portugieser'), RULE('Super Premium red', 'At least 2 years, 1 of them in barrel')],
                  'note': 'The yield limits are for the basic wines. Classicus: 90 hl per hectare; Premium: 60 hl; Super Premium: 35 hl. The planting density is for vineyards planted since August 2012.'},
        'principal': ['cabernet-franc', 'portugieser-blau', 'merlot-noir', 'cabernet-sauvignon', 'blaufraenkisch', 'kadarka-kek', 'welschriesling', 'harslevelue'],
        'grapes_note': 'The main names shown are a selection, taken from the grapes that the rule book and the wine body describe as important here.',
        'note': 'Read from version 5 of the rule book (2019), the newest found on the ministry’s site.',
        'summary': 'Red wine first: soft and fruity basic wines, velvety Classicus, and concentrated, barrel-aged Premium. Villányi Franc, pure Cabernet Franc, is the top wine.',
    },
    # ---- chunk 3 ----
}
REGION_NAMES = {'hu-tokaj': ['Tokaj', 'Tokaji', 'Tokay', 'Tokaji Aszú', 'Aszú'], 'hu-eger': ['Eger', 'Egri Bikavér', 'Bikavér', 'Egri Csillag', 'Bulls Blood'], 'hu-villany': ['Villány', 'Villányi Franc']}
KNOWN_AS = {'harslevelue': ['Hárslevelű', 'Harslevelu', 'Lipovina'], 'kadarka-kek': ['Kadarka', 'Gamza']}


def area(rid, x):
    p = ROOT / f'data/regions/{rid}.json'
    d = json.loads(p.read_text())
    text, dates, src = x['history']
    d['history'] = {'text': text, 'key_dates': [{'year': a, 'event': b} for a, b in dates], 'sources': src}
    text, src = x['land']
    d['official_texts'] = {**(d.get('official_texts') or {}), 'link': {'text': text, 'lang': 'en', 'machine_translated': False, 'sources': src}}
    if 'all content groups' in d['completeness'].get('missing', []):
        d['completeness'] = {**d['completeness'], 'missing': ['boundary', 'grape list set by law (there is none)', 'soil units from an official soil map']}
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1))


HU = {'harslevelue': 'Hárslevelű', 'grasa-de-cotnari': 'Kövérszőlő', 'muscat-a-petits-grains-blancs': 'Sárgamuskotály', 'cserszegi-fueszeres': 'Cserszegi fűszeres',
      'csoka-szoeloe': 'Csókaszőlő', 'ezerfuertue': 'Ezerfürtű', 'zengoe': 'Zengő', 'veltliner-gruen': 'Zöld veltelíni'}


def hungarian_letters():
    """The source table lost the Hungarian letters ő and ű in grape names."""
    for rid in ('hu-tokaj', 'hu-eger', 'hu-villany'):
        p = ROOT / f'data/regions/{rid}.json'
        d = json.loads(p.read_text())
        sn = d['grapes']['spec_names']
        sn.update({g: n for g, n in HU.items() if g in sn})
        linked = {'Cabernet sauv.', 'Cserszegi fűszeres', 'Ezerfürtű', 'Sárgamuskotály', 'Fűszeres tramini', 'Sauvignon'}  # all are in the permitted list
        for i in d['gaps']['items']:
            if i.get('names'):
                i['names'] = [n for n in i['names'] if n not in linked and not n.startswith('Ügyiratszám')]
        d['gaps']['items'] = [i for i in d['gaps']['items'] if i.get('names') != []]
        p.write_text(json.dumps(d, ensure_ascii=False, indent=1))


def obaideh():
    """VIVC files OBAIDEH under Chardonnay; a DNA study of Lebanese vines (Genes, 2024) finds it a native variety of its own."""
    p = ROOT / 'data/grapes/chardonnay-blanc.json'
    d = json.loads(p.read_text())
    for s in d['synonyms']:
        if s['name'] == 'OBAIDEH':
            s['search'] = False
            s['curated_note'] = 'VIVC lists it here; a DNA study of 2024 finds Obeidi (Obaideh) to be a separate Lebanese variety'
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1))


def names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, ns in [*((r, x['search']) for r, x in G.items()), *REGION_NAMES.items()]:
        e = by['region', rid]
        e['n'] += [k for k in (norm(n) for n in ns) if k not in e['n']]
    for gid, ns in KNOWN_AS.items():
        e = by['grape', gid]
        e['a'] = sorted({*e.get('a', []), *[n for n in ns if n != e['t']]})
        e['n'] += [k for k in (norm(n) for n in ns) if k not in e['n']]
    ch = by['grape', 'chardonnay-blanc']
    for k in ('n', 'a'):
        if k in ch:
            ch[k] = [n for n in ch[k] if 'obaideh' not in n.lower()]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')))


if __name__ == '__main__':
    for rid, x in G.items():
        area(rid, x)
    b11.run(R)
    hungarian_letters()
    obaideh()
    names()
    print(len(G) + len(R), 'regions')
