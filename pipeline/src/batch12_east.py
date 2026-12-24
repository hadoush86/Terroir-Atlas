"""Batch 12 (Georgia, Lebanon, Hungary, Romania, Croatia, 22 Dec 2026): facts read from the rule books and the wine bodies.

G holds areas without an EU rule book (Georgia keeps its own specifications, Lebanon has no appellation law): history and land.
R holds the EU areas; they go through the same steps as Batch 11. Also corrects “Obaideh”, which pointed to Chardonnay.
Safe to run again: every value is set, not appended. Run after batch11_spain_italy and before build_curated.
"""
if __name__ == '__main__':  # before the imports: these need packages the check may not have
    from published import base_step
    base_step(__file__)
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

ONV = 'ONVPV, Romanian national office of vine and wine products'
DM_PC = S('https://www.onvpv.ro/sites/default/files/caiet_sarcini_doc_dealu_mare_modif_cf_cererii_1996_01.10.2020_toate_categ_cf_notific_945_din_12.05.2022_4.pdf', 'Dealu Mare: product specification, version of May 2022 (in Romanian)', ONV)
CO_PC = S('https://www.onvpv.ro/sites/default/files/caiet_sarcini_doc_cotnari_aprobat_rue_1913_2021_categorii_modif_cf_cerere_1316_10.07.2024_no_track_changes.pdf', 'Cotnari: product specification, version of July 2024 (in Romanian)', ONV)
IS_PC = S('https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/40080', 'Hrvatska Istra: product specification PDO-HR-A1652 (in Croatian)', 'Ministry of Agriculture of Croatia, via European Commission eAmbrosia')
IS_NN = S('https://narodne-novine.nn.hr/clanci/sluzbeni/2011_03_31_699.html', 'Regulation changing the list of protected wine names, NN 31/2011 (in Croatian)', 'Narodne novine (official gazette of Croatia)')
VIN = lambda slug, title: S(f'https://vinistra.hr/hr/{slug}', title, 'Vinistra (association of Istrian winegrowers and winemakers)')
VIN_M, VIN_T, VIN_H = VIN('malvazija-istarska', 'Malvazija istarska (in Croatian)'), VIN('teran', 'Teran (in Croatian)'), VIN('povijest-vinarstva', 'History of winemaking in Istria (in Croatian)')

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
        'steps': [{'term': 'White wine', 'min_natural_alcohol': 10.6, 'min_total_alcohol': 10.6, 'src': 'Fehér bor 10,60 […] Fehér bor: 10,60 %vol (17 °MM)'}, {'term': 'Late harvest (sugar counted as alcohol)', 'min_natural_alcohol': 13.6, 'min_total_alcohol': 13.6, 'src': 'Késői szüretelésű bor 13,60 […] 13,6 %vol (21 °MM)'},
                  {'term': 'Dry Szamorodni (sugar counted as alcohol)', 'min_total_alcohol': 12, 'wood_months': 24, 'src': 'Száraz Szamorodni 12,00 […] minimum 24 hónapig tartó érlelés fahordóban'}, {'term': 'Sweet Szamorodni (sugar counted as alcohol)', 'min_total_alcohol': 16, 'wood_months': 6, 'src': 'Édes Szamorodni 16,00 […] minimum 6 hónapig tartó érlelés fahordóban'},
                  {'term': 'Aszú (sugar counted as alcohol)', 'min_total_alcohol': 19, 'wood_months': 18, 'src': 'Aszú 19,00 […] minimum 18 hónapig tartó érlelés fahordóban'}, {'term': 'Eszencia (sugar counted as alcohol)', 'min_total_alcohol': 27.75, 'src': 'Eszencia 27,75'}],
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
    'ro-dealu-mare': {
        'spec': DM_PC, 'body': 'Asociaţia Profesională Vitivinicolă Dealu Mare (association of Dealu Mare wine producers)',
        'year': (None, 'The rule book does not say when the name was first protected. It calls a law of 1932 the first in Romania on wines with a name of origin. The EU register dates its protection from 2007.', [DM_PC]),
        'history': ('Written records of vines here go back to the 14th and 15th centuries. They name villages such as Ceptura and Valea Călugărească for the quality of their wine. Envoys of Prince Rákóczy of Transylvania came to buy it. In 1884, phylloxera, a pest that kills vines, was found here at Chițorani. The vineyards were planted again, partly with Romanian grapes. In 1892, cellars opened in the mountain town of Azuga to make sparkling wine from Dealu Mare grapes. It was poured at the coronation of King Ferdinand in 1922.',
                    [(1884, 'Phylloxera is first found in Dealu Mare, at Chițorani'), (1892, 'Cellars for sparkling wine open at Azuga'), (1932, 'First Romanian law on wines with a name of origin')], [DM_PC]),
        'wine': ('Dealu Mare is best known for full, soft red wine.\n\nThe reds taste of ripe red fruit, dried plum and dark forest fruit, sometimes with cinnamon and sweet almond. The tannins are light and velvety. The grapes used most in blends are Cabernet Sauvignon, Merlot and Fetească neagră.\n\nThe whites are fresh and fruity, with apricot, citrus and exotic fruit, and scents of acacia and jasmine. Rosé tastes of raspberry and strawberry.\n\nThere are also sparkling wines, some with the scent of Muscat grapes.',
                 'Vinurile roşii sunt caracterizate prin fineţe, taninuri lejere, catifelare și intensitate colorantă […] Sunt vinuri cu arome delicate de fructe roşii coapte, prune uscate, fructe negre de pădure, uneori de scorțișoară, migdale dulci. […] Vinurile albe au o structură echilibrată, o bună aciditate. […] note de caise, citrice, fructe exotice, discret condimentate.'),
        'link': ('Dealu Mare means “big hill”. The vines grow on a chain of hills in the south-east of Romania, about 65 km long, between the rivers Teleajen and Buzău.\n\nMost slopes face south, south-east or south-west. The Carpathian hills behind them keep out the cold north wind. The best sites lie at 280 to 300 metres.\n\nIn the west, red clay rich in iron gives deep, soft reds. In the east, stony soils with a lot of lime suit scented white grapes. The average temperature is about 11 °C, with 508 to 588 mm of rain a year.',
                 'Masivul viticol se întinde pe o lungime de cca 65 km […] Expoziţia predominantă a versanţilor este cea sudică, sud–estică şi sud–vestică. […] Arealul beneficiază de adăpostul pe care îl oferă dealurile subcarpatice […] formând un paravan împotriva curenţilor reci […] Aceste soluri, cu un conţinut ridicat în oxizi de fier, sunt foarte indicate pentru cultura soiurilor pentru vinuri roşii.'),
        'list': [style('Vin alb', 'White wine, dry to sweet', 'white', STILL), style('Vin roze', 'Rosé wine, dry to sweet', 'rose', STILL), style('Vin roșu', 'Red wine, dry to sweet', 'red', STILL),
                 style('Vin spumant de calitate', 'Quality sparkling wine: white, rosé or red', None, SPARK), style('Vin spumant de calitate de tip aromat', 'Sweet or off-dry sparkling wine from scented grapes such as Muscat Ottonel', None, SPARK),
                 style('Vin petiant', 'Lightly sparkling wine: white or rosé', None, ['semi-sparkling'])],
        'styles': {},
        'tasting': [wine('Vin roșu', 'Red', 'red', 'still', 'ruby to dark garnet', 'ripe red fruit, dried plum, dark forest fruit; sometimes cinnamon and sweet almond', 'full and round, with well-blended acidity and tannin', 'arome delicate de fructe roşii coapte, prune uscate, fructe negre de pădure, uneori de scorțișoară, migdale dulci. Gustativ sunt ample, corpolente, armonioase'),
                    wine('Fetească neagră', 'Fetească neagră', 'red', 'still', 'deep, bright garnet', 'dried plum, blackcurrant, cinnamon', 'ample, velvety and round, with soft tannin', 'mirosul de prune uscate, coacăze negre, scorţişoară. Gust: amplu, armonios, catifelat, rotund şi suficient de corpolent, bine constituit, cu taninuri moi, delicat.'),
                    wine('Cabernet Sauvignon', 'Cabernet Sauvignon', 'red', 'still', 'ruby, very deep', 'dark forest fruit and blueberry; violet and tobacco with age', 'full and firm, with green pepper; softer with age', 'aromă de fructe negre de pădure, fructe coapte şi afine […] vegetal-ierbos, rustic, ardei verde, cu astringenţă impunătoare.'),
                    wine('Merlot', 'Merlot', 'red', 'still', 'bright ruby', 'fresh raspberry, sour cherry, spice', 'soft and velvety, with a note of bitter cherry; long', 'aromă delicată de zmeură proaspătă, visine, condimente. Gust: mai puţin aspru, catifelat, moale; aminteşte de cireşe amare'),
                    wine('Vin alb', 'White', 'white', 'still', 'lemon to straw yellow with green tints', 'exotic fruit, pear, vine flower, cut hay, jasmine, acacia', 'fresh and fruity, lightly mineral, with apricot and citrus', 'arome de fructe exotice, pere, nuanțe florale de flori de viţă de vie, fân cosit, iasomie, salcâm […] proaspete, fructuoase, ușor minerale'),
                    wine('Fetească albă', 'Fetească albă', 'white', 'still', 'straw yellow with green tints', 'delicate: exotic fruit and pear', 'fine and balanced, lightly mineral, with acacia honey', 'delicat, cu un buchet interesant de fructe exotice şi pere. Gust: armonios, cu o fineţe naturală tipică, uşor mineral, miere de salcâm.'),
                    wine('Vin roze', 'Rosé', 'rose', 'still', 'light salmon to pink', 'cherry, strawberry, rose, raspberry, pomelo', 'fresh and lively, with a fruity finish', 'buchet predominant fructat – cireșe, fragi, căpșune, flori de trandafir, vișine coapte, zmeură, pomelo.'),
                    wine('Vin spumant de calitate', 'Sparkling', None, 'sparkling', 'clear, with many fine, lasting bubbles', 'fresh, typical of the grape', 'fruity, fine and balanced, with a yeasty note', 'arome proaspete, caracteristice produsului, gust plăcut, fructat, fin, echilibrat, caracter gusto-olfactiv de autolizat')],
        'steps': [{'term': 'Still wine', 'min_total_alcohol': 11, 'src': 'tărie alcoolică dobândită: minim 11 % vol.'}, {'term': 'Quality sparkling wine', 'min_total_alcohol': 10, 'src': 'tărie alcoolică dobandită, inclusiv cea rezultată prin aportul licorii de expediţie: min. 10,0 % vol.'},
                  {'term': 'Scented sparkling wine', 'min_total_alcohol': 6, 'src': 'tăria alcoolică dobândită: min. 6% vol alc.'}, {'term': 'Lightly sparkling wine', 'min_total_alcohol': 7, 'src': 'tăria alcoolică dobândita: min. 7% vol.'}],
        'somm_notes': 'The figures are for the alcohol in the wine itself. The label terms rest on the sugar in the grapes: 187 g per litre for C.M.D. (picked fully ripe), 220 g for white and 213 g for red C.T. (late harvest), 240 g for C.I.B. (noble-rot harvest).',
        'rules': {'max_yield_hl_ha': 91, 'max_yield_kg_ha': 14000, 'min_planting_density_vines_ha': 3000,
                  'ageing': [RULE('Still wine', 'The rule book sets no minimum ageing')],
                  'note': 'The yield limit depends on the grape and the harvest term. The figure shown is the highest for still wine, for Fetească regală and Syrah picked fully ripe (C.M.D.). For Fetească neagră and Cabernet Sauvignon the limit is 59 hl per hectare (C.M.D.), 52 hl (C.T.) or 46 hl (C.I.B.).'},
        'principal': ['feteasca-neagra', 'cabernet-sauvignon', 'merlot-noir', 'feteasca-alba', 'feteasca-regala'],
        'add': {'feteasca-neagra': 'Fetească neagră', 'cabernet-sauvignon': 'Cabernet Sauvignon', 'cabernet-franc': 'Cabernet Franc', 'syrah': 'Syrah', 'muscat-ottonel': 'Muscat Ottonel', 'aligote': 'Aligoté', 'grasa-de-cotnari': 'Grasă de Cotnari',
                'crimposie-selectionata': 'Crâmpoșie selecționată', 'muscat-a-petits-grains-rouges': 'Busuioacă de Bohotin', 'novac': 'Novac', 'negru-de-dragasani': 'Negru de Drăgășani', 'negru-aromat': 'Negru aromat', 'sangiovese': 'Sangiovese',
                'garnacha-tinta': 'Grenache', 'monastrell': 'Mourvèdre', 'verdot-petit': 'Petit Verdot', 'nebbiolo': 'Nebbiolo', 'barbera-nera': 'Barbera', 'babeasca-neagra': 'Băbească neagră', 'muscat-a-petits-grains-blancs': 'Moscato Bianco'},
        'grapes_note': 'The main names shown are a selection. The rule book names Cabernet Sauvignon, Merlot and Fetească neagră as the grapes most used in blends. Moscato Bianco is allowed for sparkling wine only.',
        'note': 'Read from the newest version on the site of the Romanian wine office (May 2022).',
        'summary': 'Full, soft reds with ripe red fruit, dried plum and light tannin; fresh, fruity whites and rosés; sparkling wines, some of them scented.',
    },
    'ro-cotnari': {
        'spec': CO_PC, 'body': None,
        'year': (None, 'The rule book does not say when the name was first protected. The first written record of vines in the area dates from 1384. The EU register dates its protection from 2007.', [CO_PC]),
        'history': ('The first document to name vineyards here, near Hârlău, was issued by Prince Petru Mușat in 1384. Prince Stephen the Great had a favourite residence in the area, and some of its cellars are still in use. Around 1562, under Prince Despot, a Latin school opened at Cotnari. The scholar Prince Dimitrie Cantemir wrote that he thought Cotnari the best of all the wines of Europe, perhaps even better than Tokaj. Phylloxera, a pest that kills vines, struck in 1884. The vineyards were planted again, mainly with the old local grapes. The wines won medals in Vienna, Budapest and Paris.',
                    [(1384, 'First document to name vineyards near Hârlău'), (1873, 'Cotnari wines shown at the exhibition in Vienna'), (1884, 'Phylloxera reaches the vineyards; local grapes are planted again')], [CO_PC]),
        'wine': ('Cotnari is a white wine area, famous for its sweet wine.\n\nGrasă de Cotnari is the best-known wine: raisin, apricot, honeycomb, walnut and bitter almond. It turns amber with age. In long, dry autumns a helpful mould, noble rot, dries the grapes on the vine.\n\nTămâioasă românească is scented and sweet, with basil, hay and rose-petal jam. Fetească albă is elegant and balanced. Frâncușă is the fresh one, sharp and full of fruit.\n\nThe four grapes can also be blended. The area makes a little red and rosé too, and sparkling wine.',
                 'Grasă de Cotnari […] Miros: stafide, caise, fagure de miere de albine, miez de nucă şi migdale amare; Gust: dulce, plăcut. Frâncuşă […] Gust: acid, plin de prospetime şi fructuozitate. Tămâioasă Românească […] Miros: busuioc, fân de curând cosit […] Gust: dulce (aduce a dulceaţă de petale de trandafir).'),
        'link': ('Cotnari lies in the north-east of Romania, near the northern limit for vines in this part of Europe. Most vines grow on a long east-facing hillside, in small hollows that shelter them.\n\nWarm, dry winds come over the hill from the north-west. They help in long, sunny autumns, when the grapes shrivel and noble rot grows.\n\nThe average temperature is 9 °C, with 475 mm of rain a year. The soils are mostly dark, fertile earth over marl, sand and clay from an old sea.',
                 'fenomenul local de föehnizare a maselor de aer sosite din partea de nord-vest şi care pătrund în zonă doar ca vânturi uscate şi cald. […] toamnele lungi, uscate şi puternic însorite […] asigură maturarea strugurilor cu dezvoltarea putregaiului nobil/botritizare. […] temperaturi medii anuale de 9˚C, precipitaţii medii anuale de 474,6 mm'),
        'list': [style('Vin alb', 'White wine, dry to sweet', 'white', STILL), style('Sortimentul tradițional', 'The traditional blend of four white grapes', 'white', STILL, 'Only Grasă de Cotnari, Fetească albă, Tămâioasă românească and Frâncușă', [('grasa-de-cotnari', 'Grasă de Cotnari'), ('feteasca-alba', 'Fetească albă'), (None, 'Tămâioasă românească'), ('francuse', 'Frâncușă')]),
                 style('Vin roze', 'Rosé wine', 'rose', STILL), style('Vin roșu', 'Red wine from Fetească neagră', 'red', STILL, None, [('feteasca-neagra', 'Fetească neagră')]),
                 style('Vin spumant de calitate', 'Quality sparkling wine: white or rosé', None, SPARK), style('Vin spumant de calitate de tip aromat', 'Off-dry or sweet sparkling wine from the scented Tămâioasă românească or Busuioacă de Bohotin', None, SPARK), style('Vin petiant', 'Lightly sparkling wine: white or rosé', None, ['semi-sparkling'])],
        'styles': {},
        'tasting': [wine('Grasă de Cotnari', 'Grasă de Cotnari', 'white', 'still', 'greenish yellow when young; honey and amber when old', 'raisin, apricot, honeycomb, walnut, bitter almond', 'sweet and pleasant', 'stafide, caise , fagure de miere de albine, miez de nucă şi migdale amare ; Gust: dulce, plăcut.'),
                    wine('Frâncușă', 'Frâncușă', 'white', 'still', 'greenish yellow', 'ripe grape, with strong floral notes', 'sharp, very fresh and fruity', 'strugure bine copt cu puternice nuanţe florale ; Gust : acid, plin de prospetime şi fructuozitate'),
                    wine('Tămâioasă românească', 'Tămâioasă românească', 'white', 'still', 'bright yellow; old gold with age', 'basil, freshly cut hay, scented pear', 'sweet, like rose-petal jam', 'busuioc, fân de curând cosit sau chiar pere busuioace ; Gust : dulce ( aduce a dulceaţă de petale de trandafir).'),
                    wine('Fetească albă', 'Fetească albă', 'white', 'still', 'greenish yellow to golden', 'ripe grape and vine flower', 'elegant, with sugar, alcohol and acidity in fine balance', 'strugure bine copt, viţă de vie înflorită; Gust: elegant şi plin de rafinament, cu excelenţă echilibrare a zaharurilor, alcoolului şi acidităţii.'),
                    wine('Busuioacă de Bohotin', 'Busuioacă de Bohotin', 'rose', 'still', 'pink to onion skin', 'basil and rose', 'sweet and pleasant', 'amestec de busuioc şi trandafir. Gust: dulce, plăcut.'),
                    wine('Fetească neagră', 'Fetească neagră', 'red', 'still', 'ruby when young, brick red with age', 'dried red fruit, above all plum and black cherry', 'velvety and fruity', 'fructe roşii uscate, în special prune şi cireşe negre; Gust: plăcut, catifelat, fructuos.'),
                    wine('Vin spumant de calitate', 'Sparkling', None, 'sparkling', 'greenish to straw yellow, or pink; lasting foam', 'fresh and fine, typical of the grape', 'fresh, elegant and floral, with a yeasty note', 'proaspăt, fin, caracteristic strugurilor din care provine; - gust: acid, fin, elegant, floral, caracter gusto-olfactiv de autolizat.')],
        'steps': [{'term': 'C.M.D., picked fully ripe (white and rosé)', 'min_total_alcohol': 11, 'src': 'C.M.D. : ALBE/ROZE: - tărie alcoolică dobândită minim 11 % vol.'}, {'term': 'C.M.D., picked fully ripe (red)', 'min_total_alcohol': 12, 'src': 'ROŞII - tărie alcoolică dobândită minim 12 % vol.'},
                  {'term': 'C.T., late harvest (white and rosé)', 'min_total_alcohol': 12, 'src': 'C.T. : ALBE/ROZE : - tărie alcoolică dobândită minim 12.% vol.'}, {'term': 'C.T., late harvest (red)', 'min_total_alcohol': 12.5, 'src': 'ROŞII - tărie alcoolică dobândită de minim 12,5 % vol.'},
                  {'term': 'C.I.B., noble-rot harvest (white and rosé)', 'min_total_alcohol': 12, 'src': 'C.I.B. : ALBE/ROZE : - tărie alcoolică dobândită de minim 12 % vol.'}],
        'somm_notes': 'The figures are for the alcohol in the wine itself. The grapes must hold at least 187 g of sugar per litre of juice for C.M.D., 210 g for C.T. and 240 g for C.I.B.',
        'rules': {'max_yield_hl_ha': 120, 'max_yield_kg_ha': 16000, 'min_planting_density_vines_ha': 3330,
                  'ageing': [RULE('Still wine', 'The rule book sets no minimum ageing'), RULE('Sparkling wine labelled “traditional method”', 'At least 9 months on the lees')],
                  'note': 'The yield limit depends on the grape and the harvest term. The figure shown is the highest, for Frâncușă picked fully ripe (C.M.D.). For Grasă de Cotnari it is 105 hl per hectare (C.M.D.), 90 hl (C.T.) or 75 hl (C.I.B.). In good years up to 20% more is allowed.'},
        'principal': ['grasa-de-cotnari', 'feteasca-alba', 'francuse'],
        'grapes_note': 'The four traditional grapes are Grasă de Cotnari, Fetească albă, Tămâioasă românească and Frâncușă. Tămâioasă românească has no link here, because the vine catalogue uses that name for more than one grape.',
        'note': 'Read from the newest version on the site of the Romanian wine office (July 2024).',
        'summary': 'Sweet, honeyed Grasă de Cotnari with raisin, apricot and walnut; scented Tămâioasă; fine, balanced Fetească albă; sharp, fresh Frâncușă.',
    },
    'hr-hrvatska-istra': {
        'spec': IS_PC, 'body': None,
        'year': (2011, 'A regulation of March 2011 put “Hrvatska Istra” on Croatia’s list of protected wine names. The EU register dates its protection from 2013, when Croatia joined the EU.', [IS_NN, IS_PC]),
        'history': ('In the 1st century, the Roman writer Pliny praised a wine called Pucinum, which is thought to come from Istria. He says that the empress Livia owed her 82 years to it. Vineyards are named at an assembly of 804. By 1880 the red grape Teran covered most of the land under vine. Then diseases and phylloxera, a pest that kills vines, did great harm. A wine institute opened in Poreč in 1875 and still works today. In the 20th century, white Malvazija took the lead from Teran.',
                    [(804, 'Istrian vineyards are named at the assembly of Rižana'), (1875, 'The wine institute opens in Poreč'), (1891, 'Istrian wines at the exhibition in Zagreb, with Malvazija among them'), (1994, 'First yearly Vinistra wine fair')], [IS_PC, VIN_H, VIN_M, VIN_T]),
        'wine': ('Istria makes mostly white wine, above all from the Malvazija grape.\n\nThe whites are greenish to golden yellow, medium to strong in alcohol, with balanced acidity and scents of fruit, flowers and spice.\n\nThe reds have clear fruit and medium to high acidity. The local red is Teran: ruby with violet tints, with raspberry, blueberry, forest fruit and violet. It is sharp and a little rough, but full.\n\nThere are also sweet wines from dried grapes, fortified wines and sparkling wines.',
                 'bijela vina […] kristalno bistra, zelenkasto žute do zlatno žute boje, srednje su do jako alkoholna, uravnoteženih kiselina, ekstraktna, izraženih aroma (voćnih, cvjetnih, začinskih). […] Vina proizvedena od sorte Teran su karakteristične rubin crvene boje […] (crno voće, malina, borovnica, prezrela višnja, šumsko voće te cvjetnim primjesama ljubičica).'),
        'link': ('Istria is a peninsula in the north of the Adriatic. The sea lies on three sides, so winters are mild and summers are hot and dry. The average temperature is 13.9 °C, with 907 mm of rain and about 2,400 hours of sun a year.\n\nPeople speak of three Istrias. “Red Istria”, by the west and south coast, has red clay over limestone. Most vines grow there. “Grey Istria”, in the middle, has hills of marl and sandstone. “White Istria”, in the north-east, is mountain country with few vines.',
                 'od niske vapnenačke zaravni zapadnog i južnog dijela poluotoka koja je na mnogim mjestima prekrivena crvenicom (tzv. „crvena Istra“) uzdiže se područje flišnoga pobrđa bogatog vodom (tzv. „siva Istra“) te dalje prema sjeveroistoku brdsko planinsko područje Ćićarije (tzv. „bijela Istra“). […] Srednja godišnja temperatura u Istri je 13,9 °C'),
        'list': [style('Bijelo vino', 'White wine', 'white', STILL), style('Rosé vino', 'Rosé wine', 'rose', STILL), style('Crno vino', 'Red wine', 'red', STILL), style('Desertno vino', 'Sweet wine from overripe or dried grapes, white or red', None, ['sweet']),
                 style('Likersko vino', 'Liqueur wine, made with concentrated must and wine spirit', None, ['fortified']), style('Vrhunsko pjenušavo vino', 'Sparkling wine of the top quality class', None, SPARK), style('Kvalitetno biser vino', 'Lightly sparkling wine', None, ['semi-sparkling'])],
        'styles': {},
        'tasting': [wine('Bijelo vino', 'White', 'white', 'still', 'crystal clear, greenish to golden yellow', 'fruit, flowers, spice', 'medium to strong in alcohol, with balanced acidity and good body', 'kristalno bistra, zelenkasto žute do zlatno žute boje, srednje su do jako alkoholna, uravnoteženih kiselina, ekstraktna, izraženih aroma (voćnih, cvjetnih, začinskih).'),
                    wine('Crno vino', 'Red', 'red', 'still', 'violet with blue tints to dark red', 'clear fruit', 'medium to high acidity and balanced, ripe tannin', 'od ljubičaste s modrim tonovima do tamno crvene, srednje su do jako alkoholna, umjerene do izražene kiselosti, uravnoteženog intenziteta zrelosti tanina'),
                    wine('Teran', 'Teran', 'red', 'still', 'ruby with violet tints', 'dark fruit, raspberry, blueberry, overripe sour cherry, violet; vanilla, jam and spice with age', 'high acidity and a slightly rough edge, with a full body', 'crno voće, malina, borovnica, prezrela višnja, šumsko voće te cvjetnim primjesama ljubičica […] Relativno visok sadržaj ukupnih kiselina i određena nijansa trpkosti'),
                    wine('Desertno vino', 'Sweet wine', None, 'sweet', 'whites a deeper yellow', 'complex and rich', 'stronger in alcohol, complex and rich', 'Jače su alkoholna, te kompleksnog i bogatog mirisa i okusa.'),
                    wine('Vrhunsko pjenušavo vino', 'Sparkling', None, 'sparkling', 'attractive bubbles', 'complex', 'very fresh', 'izraženom tipičnom svježinom i privlačnim perlanjem. […] kompleksnog su i privlačnog mirisa i okusa.')],
        'steps': [{'term': 'Quality wine (Kvalitetno vino KZP)', 'min_natural_alcohol': 9.5, 'min_total_alcohol': 9, 'src': 'Minimalna prirodna volumna alkoholna jakost je 9,5 %. […] Minimalna stvarna 9 % vol.'}, {'term': 'Top-quality wine (Vrhunsko vino KZP)', 'min_natural_alcohol': 11, 'min_total_alcohol': 9, 'src': 'Minimalna prirodna volumna alkoholna jakost je 11 %. […] Minimalna stvarna 9 % vol.'},
                  {'term': 'Sweet wine (Desertno vino)', 'min_natural_alcohol': 16, 'min_total_alcohol': 9, 'src': 'Za desertna vina minimalna prirodna volumna alkoholna jakost je 16 %.'}, {'term': 'Liqueur wine (Likersko vino)', 'min_natural_alcohol': 12, 'min_total_alcohol': 15, 'src': 'Minimalna prirodna alkoholna jakost 12 % vol. […] Minimalna stvarna alkoholna jakost 15 % vol.'}],
        'somm_notes': 'The figures for the wine are for the alcohol in the wine itself. Top-quality wine may not be enriched, sweetened or have its acidity changed.',
        'rules': {'max_yield_hl_ha': 84, 'max_yield_kg_ha': 12000,
                  'ageing': [RULE('Archive wine (Arhivsko vino)', 'At least 5 years in the cellar, 3 of them in bottle')],
                  'note': 'The yield limits are for quality wine. For top-quality wine: 11,000 kg of grapes and 66 hl per hectare. The rule book sets no planting density.'},
        'principal': ['malvasia-istriana', 'merlot-noir', 'terrano', 'cabernet-sauvignon', 'blaufraenkisch'],
        'grapes_note': 'The rule book names Malvazija istarska as the most important white grape, and Merlot, Teran, Cabernet Sauvignon, Refošk and Frankovka as the most important reds. Refošk has no link here, because the vine catalogue uses that name for more than one grape.',
        'note': 'Read from the rule book in the EU register. The area covers the Croatian part of the peninsula; Slovenia and Italy have their own names for theirs.',
        'summary': 'Clear, fruity and floral whites with balanced acidity, above all Malvazija; fruity reds, with sharp, dark Teran as the local speciality; sweet, fortified and sparkling wines.',
    },
}
REGION_NAMES = {'hu-tokaj': ['Tokaj', 'Tokaji', 'Tokay', 'Tokaji Aszú', 'Aszú'], 'hu-eger': ['Eger', 'Egri Bikavér', 'Bikavér', 'Egri Csillag', 'Bulls Blood'], 'hu-villany': ['Villány', 'Villányi Franc'],
                'ro-dealu-mare': ['Dealu Mare', 'Dealul Mare'], 'ro-cotnari': ['Cotnari'], 'hr-hrvatska-istra': ['Istria', 'Istra', 'Croatian Istria', 'Hrvatska Istra']}
KNOWN_AS = {'harslevelue': ['Hárslevelű', 'Harslevelu', 'Lipovina'], 'kadarka-kek': ['Kadarka', 'Gamza'], 'feteasca-neagra': ['Fetească neagră', 'Feteasca Neagra'], 'feteasca-alba': ['Fetească albă', 'Feteasca Alba', 'Leányka'], 'malvasia-istriana': ['Malvazija', 'Malvazija istarska', 'Istrian Malvasia']}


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


# Wine types that the current rule books list; the EU extract had only some of them.
ROMANIAN_TYPES = {rid: ['Wine', 'Quality Sparkling Wine', 'Quality Aromatic Sparkling Wine', 'Semi-Sparkling Wine'] for rid in ('ro-dealu-mare', 'ro-cotnari')}


def romania_croatia():
    """Notes on old wine lists that no longer apply, and Istrian producers from the growers' association."""
    for rid in ('ro-dealu-mare', 'ro-cotnari', 'hr-hrvatska-istra'):
        p = ROOT / f'data/regions/{rid}.json'
        d = json.loads(p.read_text())
        d['gaps']['items'] = [i for i in d['gaps']['items'] if i['what'] not in ('Wine colour', 'Grapes named for a wine but not linked', 'Grapes named for a wine but missing from the permitted list')]
        # Older check against the shorter EU grape list; the grapes are linked now.
        d['gaps']['checks'] = [c for c in d['gaps'].get('checks') or [] if c['what'] != 'Grapes named for a wine but missing from the permitted list']
        if rid in ROMANIAN_TYPES:
            d['styles']['eu_categories'] = ROMANIAN_TYPES[rid]
        p.write_text(json.dumps(d, ensure_ascii=False, indent=1))
        p = ROOT / f'data/wines/{rid}.json'
        w = json.loads(p.read_text())
        if rid.startswith('ro-'):
            w['producers']['note'] = 'Producers not available: the national wine office (ONVPV) publishes the rule book, but no list of producers for this name was found on its page (checked 22 December 2026).'
        else:
            src = {**{k: v for k, v in VIN('nasi-clanovi', 'Our members (in Croatian)').items() if k != 'tier'}}
            w['producers'] = {'list': [{'name': n, 'website': None, 'photo': None, 'source': src} for n in ('Agrolaguna', 'Benvenuti', 'Damjanić', 'Kabola', 'Kozlović')],
                              'selection_note': 'Five of the many members that the growers’ association lists for Istria, in alphabetical order. This is not a ranking.', 'note': None}
            ip = ROOT / 'data/web/wines.json'
            ix = json.loads(ip.read_text())
            ix[rid]['p'] = len(w['producers']['list'])
            ip.write_text(json.dumps(ix, ensure_ascii=False, separators=(',', ':')))
        p.write_text(json.dumps(w, ensure_ascii=False, separators=(',', ':')))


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
    romania_croatia()
    obaideh()
    names()
    print(len(G) + len(R), 'regions')
