"""Batch 15 (France and Italy, third round, 22 Dec 2026): facts read from the rule books and the wine bodies.

Same job as batch11_spain_italy.py, whose run() it uses. The machine translations of the official texts are replaced by plain
English ones made for the atlas; the original stays next to them. Safe to run again: every value is set.
Run after batch14_asia.py and before build_curated.py.
"""
if __name__ == '__main__':  # before the imports: these need packages the check may not have
    from published import base_step
    base_step(__file__)
import json
import batch11_spain_italy as b11
from batch6_france import CDC
from batch9_usa import ROOT, S, RULE, load

b11.b8.LANG.update(fr='French')
style, wine = b11.style, b11.wine
STILL, SPARK = b11.STILL, b11.SPARK
LOIRE = 'Vins de Loire (InterLoire)'
AN_PC = CDC(5342, 'Anjou')
AN_L = S('https://www.vinsdeloire.fr/en/wine/anjou', 'Anjou', LOIRE)
HACH = lambda n, slug, name: S(f'https://www.hachette-vins.com/tout-sur-le-vin/appellations-vins/{n}/{slug}', f'AOC {name} (in French)', 'Hachette Vins (wine guide)', 'secondary')
AN_H, CH_H, CA_H, MD_H = HACH(466, 'anjou', 'Anjou'), HACH(491, 'chinon', 'Chinon'), HACH(291, 'cahors', 'Cahors'), HACH(307, 'madiran', 'Madiran')
CH_PC = CDC(4335, 'Chinon')
CA_PC = CDC(3920, 'Cahors')
CA_HI = S('https://vindecahors.fr/en/cahors-vineyard/history/', 'History of Cahors wine', 'Union Interprofessionnelle du Vin de Cahors (UIVC)')
CA_V = S('https://vindecahors.fr/en/cahors-vineyard', 'Cahors vineyard', 'Union Interprofessionnelle du Vin de Cahors (UIVC)')

MD_PC = S('https://info.agriculture.gouv.fr/boagri/document_administratif-394c9c74-735a-4ba0-a779-2e713e1a1801/telechargement', 'Cahier des charges: Madiran, 26 November 2025 (in French)', "Ministère de l'Agriculture (BO Agri)")
LG_PC = S('https://info.agriculture.gouv.fr/gedei/site/bo-agri/document_administratif-0b3e8099-c716-4fba-aa3a-bf1572cf9fab/telechargement', 'Cahier des charges: Languedoc, 6 December 2019 (in French)', "Ministère de l'Agriculture (BO Agri)")
LG_C = S('https://www.languedoc-wines.com/en/aoc/languedoc', 'AOP Languedoc (in French)', 'Conseil Interprofessionnel des Vins du Languedoc (CIVL)')
PR_PC = CDC(3911, 'Côtes de Provence')
PR_C = S('https://www.vinsdeprovence.com/en/appellations/cotes-de-provence', 'Côtes de Provence', 'Conseil Interprofessionnel des Vins de Provence (CIVP)')
PR_T = S('https://www.tastefrance.com/essentials/wine-and-spirits/cotes-de-provence', 'Côtes de Provence', 'Taste France (French Ministry of Agriculture)')
LG_H, PR_H = HACH(270, 'languedoc', 'Languedoc'), HACH(281, 'cotes-de-provence', 'Côtes de Provence')
GR, SY, MO, CI, CA = ('garnacha-tinta', 'Grenache'), ('syrah', 'Syrah'), ('monastrell', 'Mourvèdre'), ('cinsaut', 'Cinsaut'), ('carignan-noir', 'Carignan')
LL, CL = ('garnacha-peluda', 'Lledoner Pelut'), ('clairette-blanche', 'Clairette')
CF, CS, CHEN, CHAR, SAUV = ('cabernet-franc', 'Cabernet franc'), ('cabernet-sauvignon', 'Cabernet-sauvignon'), ('chenin-blanc', 'Chenin'), ('chardonnay-blanc', 'Chardonnay'), ('sauvignon-blanc', 'Sauvignon')

EAMB = lambda n, name: S(f'https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/{n}', f'{name}: single document (in Italian)', 'European Commission, DG AGRI (eAmbrosia)')
IWC = lambda path, name: S(f'https://italianwinecentral.com/{path}', name, 'Italian Wine Central', 'secondary')
UM_PC, UM_I, UM_R = EAMB(23557, 'Umbria'), IWC('denomination/igp-umbria/', 'IGP Umbria'), IWC('region/umbria/', 'Umbria')
UM_D = S('https://www.decanter.com/features/the-essence-of-umbria-regional-profile-248118/', 'The essence of Umbria: regional profile', 'Decanter', 'secondary')
AB_PC = S('https://aisitalia.it/Disciplinari/Abruzzo/DOC/Abruzzo.pdf', 'Disciplinare di produzione: Abruzzo, as amended on 31 July 2024 (in Italian)', 'Associazione Italiana Sommelier', 'reliable')
AB_D = S('https://www.decanter.com/features/regional-profile-abruzzo-245788/', 'Regional profile: Abruzzo', 'Decanter', 'secondary')
PU_PC, PU_I, PU_R = EAMB(24816, 'Puglia'), IWC('denomination/igp-puglia/', 'IGP Puglia'), IWC('region/puglia/', 'Puglia')
PU_D = S('https://www.decanter.com/magazine/italy-southern-stars-wine-revolution-249760/', 'Italy: southern stars of the wine revolution', 'Decanter', 'secondary')
FRIZZ, SWEET = ['semi_sparkling'], ['sweet']

R = {
    # ---- chunk 1 ----
    'fr-anjou': {
        'spec': AN_PC, 'body': 'InterLoire (Interprofession des Vins du Val de Loire)',
        'year': (1964, 'The present rules go back to the decree of 9 May 1964 (rule book, chapter I).', [AN_PC]),
        'history': ('Vines have grown in Anjou since Roman times. The wine became famous in the 12th century, when King Henry II ruled over both Anjou and England. From the 16th century, Dutch traders bought it for their country and their colonies. War and taxes ruined the trade, and then the vine pest phylloxera came. White wine from Chenin had made the name of Anjou. After the pest, growers planted Cabernet Franc, and the rosés Cabernet d’Anjou and Rosé d’Anjou became well known.',
                    [(1881, 'The vineyard covers 45,000 hectares'), (1893, 'After phylloxera, 10,000 hectares are left'), (1964, 'Decree on the name Anjou (9 May)')], [AN_PC]),
        'wine': 'White wine is mostly dry, but it can also be off-dry or sweet. It smells of flowers, such as hawthorn, lilac and lime blossom, and of citrus, plum and pear. It is round and full, with a fresh and fine finish.\n\nRed wine has a rather strong scent of red fruit. It has some tannin, but it must stay light. It is best within three years. Reds called Anjou Gamay are fresh, lively and easy to drink young.\n\nSparkling wine is fine, fruity and light.\n\nRosé is sold under two other names: Rosé d’Anjou and Cabernet d’Anjou.',
        'link': 'Anjou lies mostly in the south of the département of Maine-et-Loire, on the slopes above the Loire and its side rivers.\n\nTwo kinds of rock meet here. In the west lies old, dark schist and slate: people call it “black Anjou”. In the east lies soft, pale chalk, called tuffeau: “white Anjou”.\n\nThe Atlantic keeps the weather mild. People speak of the “sweetness of Anjou”. Hills in the west stop much of the rain. Late autumn sun on the slopes lets Chenin ripen fully.',
        'version': '15 November 2011',
        'roles': [('blancs', 'white wines', [CHEN], [CHAR, SAUV]), ('rouges', 'red wines', [CF, CS], [('grolleau-noir', 'Grolleau'), ('pineau-d-aunis', "Pineau d'Aunis")]), ('gamay', 'Anjou Gamay', [('gamay-noir', 'Gamay')], [])],
        'styles': {'Anjou blanc': 'White wine, mostly dry', 'Anjou rouge': 'Red wine, sold from 15 January after the harvest', 'Anjou Gamay': 'Red wine from Gamay', 'Anjou primeur / nouveau': 'Young red wine from Gamay, sold in the autumn of the harvest',
                   'Anjou mousseux blanc': 'White sparkling wine, second fermentation in the bottle', 'Anjou mousseux rosé': 'Rosé sparkling wine, second fermentation in the bottle'},
        'rule': {'Anjou blanc': 'At least 80% Chenin', 'Anjou rouge': 'At least 70% Cabernet Franc and Cabernet Sauvignon; at most 10% Grolleau', 'Anjou mousseux blanc': 'At least 70% Chenin; at most 10% Chardonnay'},
        'rules': {'ageing': [RULE('Red', 'Aged until at least 15 January after the harvest'), RULE('Sparkling', 'At least 9 months from the bottling for the second fermentation'), RULE('Yield', 'At most 65 hl per hectare for white and red, 72 for Anjou Gamay and 76 for sparkling wine')],
                  'note': 'The shares of the grapes for white and red are rules for the vineyard, and the wine must follow the same shares.'},
        'note': 'Rosé d’Anjou and Cabernet d’Anjou stand in the same rule book, but they are names of their own.',
        'summary': 'Round whites with flowers, citrus and pear, mostly dry; light reds with red fruit; light sparkling wines.',
    },
    'fr-chinon': {
        'spec': CH_PC, 'body': 'InterLoire (Interprofession des Vins du Val de Loire)',
        'year': (1937, 'AOC recognised on 31 July 1937.', [CH_PC]),
        'history': ('Vines have grown around Chinon since Roman times. The town lies on two rivers, so wine could travel to Nantes by boat. Under the Plantagenet kings, in the Middle Ages, it was served at the royal court. The writer Rabelais came from this land. In his book “Gargantua”, he praised the “good Breton wine”: Breton is the local name of Cabernet Franc, which came up the Loire from Nantes. Growers dug cellars in the soft chalk under the slopes.',
                    [(1534, 'Rabelais praises the wine in “Gargantua”'), (1937, 'Growers found their association (24 May); AOC recognised (31 July)'), (2009, 'The vineyard has grown from 550 to 2,400 hectares')], [CH_PC, CH_H]),
        'wine': 'Chinon is always still and dry. About 90% is red, 8% rosé and 2% white.\n\nReds are dark ruby to deep garnet. They are elegant and smell of small red and black fruit. There is often clear but soft tannin. Some fuller wines gain from a few years of rest and then show light notes of smoke, cocoa or spice.\n\nRosés are fresh, with red and white fruit and sometimes citrus or pepper.\n\nWhites are fresh and fruity when young. With age they can remind you of honey, roasted almond or quince.',
        'link': 'The vineyard follows the river Vienne, and it also lies on the left banks of the Indre and the Loire. On both sides of the Vienne, vines grow on slopes and on the edge of the plateau. Where the two rivers meet, the land is flat and open.\n\nThis is the west end of Touraine. It is warmer and drier than the rest. Spring is mild, so the vines start early. Fig trees and palms grow here too.\n\nTwo kinds of soil make two kinds of wine. Chalk slopes give reds with good tannin. Sand and gravel give lighter, fruity reds.',
        'version': '15 November 2011', 'roles': [('rouges et rosés', 'red and rosé wines', [CF], [CS]), ('blancs', 'white wines', [CHEN], [])],
        'styles': {'Chinon rouge': 'Dry red wine, sold from 1 January after the harvest', 'Chinon rosé': 'Dry rosé wine', 'Chinon blanc': 'Dry white wine'},
        'rule': {'Chinon rouge': 'Mainly Cabernet Franc; Cabernet Sauvignon up to 10% of the vineyard', 'Chinon rosé': 'Mainly Cabernet Franc; Cabernet Sauvignon up to 10% of the vineyard', 'Chinon blanc': '100% Chenin'},
        'rules': {'ageing': [RULE('Red', 'Aged until at least 14 December of the harvest year; on sale from 1 January'), RULE('Yield', 'At most 67 hl per hectare for red and rosé, 69 for white')]},
        'note': 'Read from the rule book of 2011.',
        'summary': 'Elegant dry reds from Cabernet Franc, with small red and black fruit and soft tannin; fresh rosés; a little white from Chenin.',
    },
    'fr-cahors': {
        'spec': CA_PC, 'body': 'Union Interprofessionnelle du Vin de Cahors (UIVC)',
        'year': (1971, 'AOC recognised on 15 April 1971.', [CA_PC, CA_HI]),
        'history': ('The Romans brought vines to this land, called Quercy. In the 7th century, the bishop of Verdun thanked the bishop of Cahors for a gift of ten jars of wine. For centuries, boats took the wine down the river Lot to Bordeaux, and on to Holland, Germany and Russia. In the 19th century, this was one of the largest vineyards of France. Then phylloxera killed almost all of it, and in 1956 and 1957 frost struck. A few growers did not give up.',
                    [(1531, 'King Francis I takes vines from Cahors to Fontainebleau'), (1876, 'Phylloxera arrives'), (1956, 'Hard frost destroys many vines'), (1971, 'Cahors becomes an AOC (15 April)')], [CA_PC, CA_HI]),
        'wine': 'Cahors is a still red wine, mostly from Malbec. The young wine is very dark.\n\nIt smells and tastes of red or black fruit, with spices. The tannins can be strong. Some wines are fruity and easy, others have more structure: it depends on the place and on the grower.\n\nCahors ages well. Older wines smell of dried fruit and truffle, and the tannins turn soft and round.',
        'link': 'The area lies on both sides of the river Lot, which has cut a deep, winding valley into a chalky plateau, the causse. It covers 45 villages.\n\nVines grow in three places: on river terraces in the valley, on the high limestone hills, up to about 300 metres, and on the pale marl of “white Quercy” in the south.\n\nThe weather mixes Atlantic rain, cold winters and hot, sunny summers. A warm, dry wind from the south-east, the Autan, helps the grapes to ripen at the end of summer.',
        'version': '24 October 2011', 'roles': [('rouges', 'all wines', [('cot', 'Cot')], [('merlot-noir', 'Merlot'), ('tannat', 'Tannat')])],
        'styles': {'Cahors': 'Dry red wine, sold from 15 March after the harvest'},
        'rule': {'Cahors': 'At least 70% Malbec; Merlot and Tannat for the rest'},
        'rules': {'ageing': [RULE('All wines', 'Aged until at least 1 March after the harvest; on sale from 15 March'), RULE('Making', 'The berries must be taken off their stems')]},
        'note': 'Read from the rule book of 2011.',
        'summary': 'Dark reds from Malbec with black fruit and spice and often strong tannin; with age, dried fruit and truffle.',
    },
    # ---- chunk 2 ----
    'fr-madiran': {
        'spec': MD_PC, 'body': 'Section Madiran of the Interprofession des Vins du Sud-Ouest (IVSO)',
        'year': (1948, 'Recognised by the decree of 10 July 1948.', [MD_PC]),
        'history': ('The papers of the priory of Madiran show vines everywhere at the start of the 13th century. From the 15th century, the wine went up the valley to the people of the Pyrenees, who wanted dark, strong red wine. They paid with wood and later with building stone. In the 17th century, the wine also sailed to the French Antilles. It was strong enough for the long, hot journey. Tannat joined the older grapes in the 18th century. In the 20th century, plant disease, two wars and maize fields made the vineyard small. Since the 1980s it has slowly grown again.',
                    [(1744, 'The wine is first called “Madiran” in writing'), (1906, 'Growers of Madiran found their association'), (1948, 'Madiran is recognised (10 July)'), (1950, 'The co-operative cellar of Crouseilles opens')], [MD_PC]),
        'wine': 'Madiran is a still red wine, made mostly from Tannat.\n\nThe berries are taken off their stems, and the wine must rest until 15 April. This makes the tannins softer before the wine is sold.\n\nThe young wine often smells of red and black fruit. It is fresh and fruity. Later it shows candied fruit and spices. It is round and rich, but the finish is always fresh. It has the structure to age well.',
        'link': 'The area lies south and west of the river Adour, at the foot of the Pyrenees. Five long ridges run from north to south. It covers 37 villages in three départements.\n\nThe weather is mild and rather wet, with cool springs. Summers and autumns are warm and often dry. In late summer and autumn, a warm, dry wind blows from the south about one day in three.\n\nThe steep slopes face west and have clay and limestone soils. The gentle slopes and the tops have acidic, silty soils, with pebbles in some places. Vines grow in small plots between woods and maize fields.',
        'version': '26 November 2025', 'roles': [('rouges', 'all wines', [('tannat', 'Tannat')], [CF, CS, ('fer', 'Fer'), ('manseng-noir', 'Manseng Noir')])],
        'add': {'manseng-noir': 'Manseng Noir'},
        'styles': {'Madiran': 'Dry red wine, sold from 1 May after the harvest'},
        'rule': {'Madiran': 'At least 60% Tannat; Cabernet Franc, Cabernet Sauvignon, Fer and Manseng Noir for the rest'},
        'rules': {'ageing': [RULE('All wines', 'Aged until at least 15 April after the harvest; on sale from 1 May'), RULE('Making', 'The berries must be taken off their stems')]},
        'note': 'Read from the rule book of November 2025.',
        'shares': [{'wine': 'all wines (red)', 'grapes': [{'name': 'Tannat', 'min': 60, 'role': 'principal'}, *[{'name': n, 'role': 'accessory'} for n in ('Cabernet Franc', 'Cabernet Sauvignon', 'Fer', 'Manseng Noir')]], 'basis': 'blend', 'src': 'Le cépage tannat N représente au moins 60 % de l’assemblage des vins.'}],
        'tasting': [wine('Madiran', 'Red', 'red', 'still', None, 'red and black fruit, fresh and fruity; later candied fruit and spices', 'round and rich, always with a fresh finish; keeps well', 'Leur profil aromatique souvent marqué par les fruits rouges et noirs donne des vins frais et fruités. Il évolue généralement vers des arômes complexes de fruits confits, d’épices. Ils possèdent un bon potentiel de garde, grâce à leur structure. En bouche, ces vins allient rondeur et richesse, mais toujours avec une finale fraîche.')],
        'steps': [], 'somm_notes': 'Tasting words and shares read from the rule book of November 2025.',
        'summary': 'Reds led by Tannat with red and black fruit, later candied fruit and spice; rich, with a fresh finish, and made to keep.',
    },
    'fr-languedoc': {
        'spec': LG_PC, 'body': 'Conseil Interprofessionnel des Vins du Languedoc (CIVL)',
        'year': (1985, 'First recognised on 24 December 1985 as Coteaux du Languedoc. A decree of 30 April 2007 gave it the name Languedoc and a larger area.', [LG_PC, LG_C]),
        'history': ('Greeks brought vines here about seven centuries before our era, close to ports such as Agde. Then the Roman road Via Domitia passed through, and Roman jars show a busy wine trade. From 1680, a canal, the Canal du Midi, took wine to new markets, and in the 19th century the railway did. The plains filled with vines. Then phylloxera came, and in the early 20th century wine sold badly. Growers built co-operative cellars. From 1951, the best hill villages planted Grenache, Mourvèdre and Syrah again.',
                    [(1680, 'Wine begins to travel on the Canal du Midi'), (1951, 'The first hill villages win the quality label VDQS (1951–1955)'), (1985, 'Recognised as Coteaux du Languedoc (24 December)'), (2007, 'New name, Languedoc, and a larger area (30 April)')], [LG_PC]),
        'wine': 'Languedoc can be red, rosé or white. All are dry blends of two or more grapes.\n\nReds have a medium to deep colour. They smell of red and black fruit, spice and toast, and the tannins are ripe. Most keep for two to five years. Reds with a village or area name on the label are more concentrated and must age before they are sold.\n\nRosés are bright, tasty and round. Syrah, Cinsaut and Grenache are the main grapes.\n\nWhites are pale and round, with exotic fruit, citrus, white flowers or dried fruit.',
        'link': 'The area follows the Mediterranean Sea for 200 kilometres, from Nîmes to the Spanish border. Mountains stand behind it, from the Cévennes to the Pyrenees.\n\nSummers are hot and dry, and winters are mild. Rain falls mostly in autumn: 400 millimetres a year in the driest places, 900 near the mountains. The winds Mistral, Cers and Tramontane bring sun. Damp air from the sea cools the grapes before the harvest.\n\nThere are many kinds of ground: river terraces, schist and limestone. The soils are poor and stony, and water drains away well. Around the vines grow pines, green oaks, olive trees and the wild herbs of the garrigue.',
        'version': '6 December 2019',
        'roles': [('rouges', 'red wines', [GR, LL, MO, SY], [CA, CI, ('counoise', 'Counoise'), ('garnacha-roja', 'Grenache Gris'), ('graciano', 'Morrastel'), ('piquepoul-noir', 'Piquepoul Noir'), ('aspiran-noir', 'Rivairenc'), ('terret-noir', 'Terret Noir'), ('agiorgitiko', 'Agiorgitiko'), ('calabrese', 'Calabrese'), ('marselan', 'Marselan')]),
                  ('blancs', 'white wines', [('bourboulenc', 'Bourboulenc'), CL, ('garnacha-blanca', 'Grenache Blanc'), ('marsanne', 'Marsanne'), ('piquepoul-blanc', 'Piquepoul Blanc'), ('roussanne', 'Roussanne'), ('tourbat', 'Tourbat'), ('vermentino', 'Vermentino')],
                   [('carignan-blanc', 'Carignan Blanc'), ('garnacha-roja', 'Grenache Gris'), ('viura', 'Macabeu'), ('muscat-a-petits-grains-blancs', 'Muscat À Petits Grains'), ('terret-blanc', 'Terret Blanc'), ('viognier', 'Viognier'), ('assyrtiko', 'Assyrtiko')])],
        'list': [style('Languedoc rouge', 'Dry red wine', 'red', STILL, 'Two or more grapes; at least 40% Grenache, Lledoner Pelut, Mourvèdre and Syrah together, and none above 80%', [GR, SY, MO, CA, CI]),
                 style('Languedoc rosé', 'Dry rosé wine', 'rose', STILL, 'Two or more grapes; at least 40% Grenache, Lledoner Pelut, Mourvèdre and Syrah together, and none above 80%', [GR, SY, CI, MO]),
                 style('Languedoc blanc', 'Dry white wine', 'white', STILL, 'At least two main white grapes, and none above 80%', [CL, ('garnacha-blanca', 'Grenache Blanc'), ('marsanne', 'Marsanne'), ('roussanne', 'Roussanne'), ('vermentino', 'Vermentino')])],
        'styles': {},
        'rules': {'ageing': [RULE('Primeur', 'The word “primeur” or “nouveau” may stand on young wines of the year'), RULE('Village and area names', 'Red wine with one of these names must age longer, for most until 15 May or 15 August after the harvest'), RULE('Yield', 'At most 60 hl per hectare for red and rosé, 70 for white')]},
        'grapes_note': 'Every variety the rule book permits, with its part in the wine shown below.',
        'note': 'Read from the rule book of 2019. Village and area names such as Pézenas, Cabrières or Sommières have stricter rules of their own.',
        'summary': 'Dry blends: spicy reds with ripe tannin, round rosés, and round whites with citrus, white flowers and exotic fruit.',
        'tasting': [wine('Languedoc rouge', 'Red', 'red', 'still', 'medium to deep colour', 'red and black fruit to spicy and toasted notes', 'firm structure with ripe tannins; keeps two to five years on average', 'une couleur d’intensité moyenne à profonde, une palette d’arômes allant des fruits rouges et noirs jusqu’aux notes épicées et torréfiées et une structure soutenue avec des tanins mûrs'),
                    wine('Languedoc rosé', 'Rosé', 'rose', 'still', 'bright', 'complex', 'tasty and round', 'leur robe est naturellement brillante. Ils affichent une complexité aromatique, et sont friands et ronds au goût'),
                    wine('Languedoc blanc', 'White', 'white', 'still', 'pale', 'exotic fruit, citrus, white flowers or dried fruit', 'dry and round', 'Ils présentent le plus souvent une robe claire, une rondeur typiquement languedocienne et des arômes qui évoquent les fruits exotiques, les agrumes, les fleurs blanches ou les fruits secs')],
        'steps': [], 'somm_notes': 'Tasting words read from the rule book of 2019, part X.',
    },
    'fr-cotes-de-provence': {
        'spec': PR_PC, 'body': 'Conseil Interprofessionnel des Vins de Provence (CIVP)',
        'year': (1977, 'AOC recognised on 24 October 1977.', [PR_PC]),
        'history': ('Greek sailors, the Phocaeans, planted the first vines about 600 years before our era. Under the Romans the vineyard grew. Divers in the bay of Toulon have found wine jars from the 2nd century that carry the name of the seller. After phylloxera, villages rebuilt their vineyards and founded co-operative cellars. From 1936, workers in France had paid holidays. Many came to the coast in summer and learned to love the fresh rosé.',
                    [(1858, 'The name “Côtes de Provence” is first used officially'), (1951, 'Côtes de Provence becomes a VDQS wine'), (1955, 'A list of 23 estates may use the words “cru classé”'), (1977, 'AOC recognised (24 October)')], [PR_PC, PR_T]),
        'wine': 'Almost nine bottles in ten are rosé. The colour is pale pink. The scent can be white fruit, citrus, exotic fruit, red fruit or flowers. The wine is round and lively at the same time.\n\nThere are two kinds of red. Some are fruity and best young. Others are made to keep: they smell of black fruit, cocoa and spices, and their tannins are strong but silky.\n\nWhites are dry, with citrus, white flowers, resin or honey.',
        'link': 'The area runs from the limestone of lower Provence in the west to old crystalline rock in the east, the hills of the Maures and the Tanneron near the sea.\n\nVines grow in very different places: by the coast, in the valley inland, on terraces in the hills behind it, and at the foot of the mountain Sainte-Victoire.\n\nThe climate is Mediterranean, but it changes from place to place. The strong wind Mistral blows hard in the west. Because each grape reacts differently to heat and drought, growers mix many of them.',
        'version': '22 September 2011',
        'roles': [('rouges et rosés', 'red and rosé wines', [CI, GR, MO, SY, ('tibouren', 'Tibouren')], [CS, CA, CL, ('semillon', 'Semillon'), ('trebbiano-toscano', 'Ugni Blanc'), ('vermentino', 'Vermentino')]), ('blancs', 'white wines', [CL, ('semillon', 'Semillon'), ('trebbiano-toscano', 'Ugni Blanc'), ('vermentino', 'Vermentino')], [])],
        'styles': {'Côtes de Provence rosé': 'Dry rosé wine', 'Côtes de Provence rouge': 'Dry red wine', 'Côtes de Provence blanc': 'Dry white wine'},
        'rule': {'Côtes de Provence rosé': 'At least 70% of the vines are main grapes: Cinsaut, Grenache, Mourvèdre, Syrah, Tibouren', 'Côtes de Provence rouge': 'At least 70% of the vines are main grapes: Cinsaut, Grenache, Mourvèdre, Syrah, Tibouren', 'Côtes de Provence blanc': 'Clairette, Semillon, Ugni Blanc and Vermentino (Rolle)'},
        'rules': {'ageing': [RULE('Vineyard', 'Main grapes make up at least 70% of the vines, and none more than 90%'), RULE('Sub-areas', 'Sainte-Victoire, Fréjus, La Londe and Pierrefeu may stand on the label under stricter rules')]},
        'note': 'Read from the rule book of 2011. “Cru classé” is an old word for certain estates, not a style.',
        'summary': 'Pale dry rosés with fruit and flowers; reds for early drinking or for keeping; dry whites with citrus and white flowers.',
    },
    # ---- chunk 3 ----
    'it-umbria': {
        'spec': UM_PC, 'body': 'Regione Umbria (regional government), which applied for the name',
        'year': (1995, 'Established as an IGT in 1995, says Italian Wine Central. The EU document does not give the year.', [UM_I]),
        'history': ('The Etruscans already took great care of their vines in Umbria. Their ways of pruning stayed in use for a long time. In the 1st century, the Roman writer Pliny the Elder described how far local winegrowing had come. In the early 1960s, Giorgio Lungarotti planted vineyards and made Umbrian wine known abroad. In the 1970s, many farmers turned from wheat to vines.',
                    [(1995, 'Umbria becomes an IGT')], [UM_PC, UM_D, UM_I]),
        'wine': ('White wine is straw yellow, with a pleasant scent. It is fresh and lightly fruity.\n\nRed wine is ruby. It has a delicate, winy scent, good body and a savoury taste.\n\nBoth can be dry, sweet or anything between. When a grape is named on the label, the wine should show the character of that grape.',
                 'Vino Bianco: colore: giallo paglierino; odore: gradevole, caratteristico; sapore: dall’asciutto al dolce, fresco, di gusto leggermente fruttato; Vino Rosso: colore: rosso rubino più o meno intenso; odore: vinoso, delicato, con profumo caratteristico; sapore: dall’asciutto al dolce, sapido, di buon corpo.'),
        'link': ('The name covers the whole region of Umbria: the provinces of Perugia and Terni.\n\nThe land has many kinds of soil, because the rocks, the slopes and the height change from place to place.\n\nVines have been part of the Umbrian countryside for many centuries.',
                 'La Regione Umbria è caratterizzata da numerosi tipi di suolo come conseguenza delle diverse litologie affioranti, della morfologia e dell’altimetria. […] La coltivazione della vite caratterizza da molti secoli il paesaggio agrario umbro.'),
        'styles': {}, 'eu_categories': ['Wine', 'Semi-Sparkling Wine'],
        'rules': {'ageing': [RULE('Grape named on the label', 'At least 85% of that grape'), RULE('Yield', 'At most 17,000 kg of grapes per hectare for red, and 14,000 when a grape is named')],
                  'note': 'The rules set no minimum ageing, says Italian Wine Central.'},
        'grapes_note': 'Every variety the EU document names for this wine. The rules do not say which of them must lead.',
        'note': 'Read from the document in the EU register, sent in 2014.',
        'summary': 'Straw-yellow whites, fresh and lightly fruity; ruby reds, savoury and of good body. From dry to sweet.',
    },
    'it-abruzzo': {
        'spec': AB_PC, 'body': None,
        'year': (2010, 'Approved as a DOC by decree of 9 August 2010.', [AB_PC]),
        'history': ('The Greek historian Polybius told how Hannibal’s army came here after the battle of Cannae in 216 BC. He praised the local wine, because it healed the wounded and gave the men new strength. In 1792 Michele Torcia wrote for the first time about the Montepulciano grape in Abruzzo. From the early 1900s, that grape became the symbol of the region. After the Second World War, Trebbiano replaced many old white grapes. Some of them, such as Pecorino and Passerina, have now come back.',
                    [(1596, 'Andrea Bacci writes about the wines of Sulmona'), (1792, 'First record of Montepulciano in Abruzzo'), (2010, 'Abruzzo becomes a DOC (9 August)'), (2024, 'Latest change of the rules (31 July)')], [AB_PC]),
        'wine': ('White wine is straw yellow, with a fruity and delicate scent. It is fresh.\n\nRed wine is ruby, sometimes with a violet tint. It smells of red fruit and spice, and it has some tannin.\n\nRosé smells of red fruit, flowers and spice.\n\nWhites named after Pecorino, Passerina, Cococciola or Montonico are dry. There are also sparkling wines, and wines from dried grapes (passito), from dry to sweet.',
                 '“Abruzzo” bianco: colore: giallo paglierino più o meno intenso; odore: fruttato, caratteristico, delicato, gradevole; sapore: da secco ad abboccato, fresco, armonico; […] “Abruzzo” rosso: colore: rosso rubino anche intenso con possibili sfumature violacee, tendente al granato con l’invecchiamento; odore: profumi di frutti rossi, spezie, intenso, etereo; sapore: da secco ad abboccato, armonico, giustamente tannico'),
        'link': ('The area is a belt of hills between the Adriatic Sea and the mountains. It is about 25 kilometres wide and 125 kilometres long, with some high valleys inland. It covers about a third of the region.\n\nMost soils are a loose mix of sand and clay, with more clay in the north. Vines may grow up to 1,000 metres.\n\nJuly and August are hot and dry. The high mountains Gran Sasso and Maiella bring cool nights and wind. This keeps the grapes healthy and full of scent.',
                 'La zona geografica delimitata dall’art.3 comprende l’intera fascia collinare costiera e pedemontana della regione Abruzzo […] Notevoli anche le escursioni termiche tra giorno e notte, favorite dalla vicinanza dei massicci del Gran Sasso e della Maiella, così come la ventilazione che determinano le condizioni ottimali per la sanità delle uve e l’accumulo di sostanze aromatiche.'),
        'list': [style('Abruzzo Bianco', 'White wine', 'white', STILL, 'At least 85% Trebbiano (Abruzzese or Toscano)', [('trebbiano-abruzzese', 'Trebbiano Abruzzese'), ('trebbiano-toscano', 'Trebbiano Toscano')]),
                 style('Abruzzo Rosso', 'Red wine', 'red', STILL, 'At least 85% Montepulciano', [('montepulciano', 'Montepulciano')]),
                 style('Abruzzo Rosato', 'Rosé wine', 'rose', STILL, 'At least 85% Montepulciano', [('montepulciano', 'Montepulciano')]),
                 *[style(f'Abruzzo {n}', f'White wine from {n}', 'white', STILL, f'At least 85% {n}', [(i, n)]) for n, i in (('Cococciola', 'cococciola'), ('Montonico', 'montonico-bianco'), ('Passerina', 'passerina'), ('Pecorino', 'pecorino'))],
                 style('Abruzzo Malvasia', 'White wine from Malvasia', 'white', STILL, 'At least 85% Malvasia (di Candia, Bianca Lunga or Istriana)'),
                 style('Abruzzo Spumante Bianco', 'White sparkling wine, by tank or classic method', 'white', SPARK, 'At least 60% Trebbiano, Chardonnay, Cococciola, Montonico, Passerina, Pecorino and Pinot Nero, alone or together'),
                 style('Abruzzo Spumante Rosé', 'Rosé sparkling wine, by tank or classic method', 'rose', SPARK, 'At least 60% Montepulciano and Pinot Nero, alone or together', [('montepulciano', 'Montepulciano'), ('pinot-noir', 'Pinot Nero')]),
                 style('Abruzzo Passito Bianco', 'White wine from dried grapes, dry to sweet', 'white', STILL, 'At least 60% from a list of white grapes, such as Malvasia, Moscato, Passerina and Pecorino'),
                 style('Abruzzo Passito Rosso', 'Red wine from dried grapes, dry to sweet', 'red', STILL, 'At least 85% Montepulciano', [('montepulciano', 'Montepulciano')])],
        'styles': {},
        'rules': {'max_yield_hl_ha': 140, 'max_yield_kg_ha': 20000, 'min_planting_density_vines_ha': 2400,
                  'ageing': [RULE('Yield', 'Red and rosé: at most 18,500 kg of grapes per hectare. White named after a grape: 18,000 kg'), RULE('Height', 'Vines grow at 1,000 metres at most'), RULE('Superiore and Riserva', 'Only for wines from the four sub-areas: Terre di Chieti, Terre Aquilane, Colline Pescaresi and Colline Teramane')],
                  'note': 'The yield above is for the plain white. The density is for new vines in rows; vines on a pergola need 1,600.'},
        'note': 'Read from the rule book as amended in 2024. Older texts give lower yields. Montepulciano d’Abruzzo, Trebbiano d’Abruzzo and Cerasuolo d’Abruzzo are names of their own.',
        'summary': 'Fresh, fruity whites from Trebbiano or from local grapes; ruby reds with red fruit and spice; rosé, sparkling and dried-grape wines.',
        'principal': ['montepulciano', 'trebbiano-abruzzese', 'trebbiano-toscano', 'pecorino', 'passerina', 'cococciola', 'montonico-bianco', 'malvasia-bianca-di-candia', 'malvasia-bianca-lunga', 'malvasia-istriana'],
    },
    'it-puglia': {
        'spec': PU_PC, 'body': None,
        'year': (1995, 'Established as an IGT in 1995, says Italian Wine Central. The EU document does not give the year.', [PU_I]),
        'history': ('Wine and olive oil have marked this land since ancient times, and old wine jars prove it. For a long time, Puglia made huge amounts of simple wine, and most was sold in bulk. The winemaker Severino Garofano helped to change that with fine wine in bottle. At the end of the 20th century, small growers began to make good wine from local grapes, and big names from Tuscany came to plant vines.',
                    [(1995, 'Puglia becomes an IGT')], [PU_PC, PU_D, PU_I]),
        'wine': ('White wine is straw yellow, delicate and fresh.\n\nRosé smells of fruit and is well balanced.\n\nRed wine is ruby to garnet, with a pleasant scent.\n\nAll three can be dry, sweet or anything between. The rules also allow fully and lightly sparkling wine, young wine (novello), and sweet or strong wine from very ripe or dried grapes.',
                 'IGT “Puglia”, Bianco: Colore: giallo paglierino più o meno intenso; Odore: gradevole, delicato; Sapore: fresco, da secco a dolce; Rosato: Odore: caratteristico, fruttato; Sapore: da secco a dolce, armonico; Rosso: Colore: dal rosso rubino al granato; Odore: gradevole, caratteristico; Sapore: da secco a dolce, armonico;'),
        'link': ('The name covers the whole region of Puglia. It has six provinces: Bari, Barletta-Andria-Trani, Brindisi, Foggia, Lecce and Taranto.\n\nVines and olive trees have grown here since very old times. Old papers and finds of wine jars prove it.\n\nOver the centuries, people have passed on how to grow vines and make wine.',
                 'Il vino, con la vite, ha origini antichissime, un legame che da sempre ha caratterizzato unitamente all’olio e all’olivo la cultura e la tradizione di questa regione, documenti, reperti storici, il ritrovamento di anfore vinarie'),
        'styles': {'Puglia Bianco spumante': 'White sparkling wine', 'Puglia Bianco Frizzante': 'Lightly sparkling white', 'Puglia Rosato spumante': 'Rosé sparkling wine', 'Puglia Rosato Frizzante': 'Lightly sparkling rosé', 'Puglia Rosso Frizzante': 'Lightly sparkling red'},
        'eu_categories': ['Wine', 'Sparkling Wine', 'Semi-Sparkling Wine', 'Wine Of Overripe Grapes'],
        'rules': {'max_yield_hl_ha': 208, 'max_yield_kg_ha': 26000,
                  'ageing': [RULE('Grape named on the label', 'At least 85% of that grape'), RULE('Primitivo and Aleatico', 'At most 22,000 kg of grapes (176 hl) per hectare')], 'note': 'The rules set no minimum ageing, says Italian Wine Central.'},
        'grapes_note': 'Every variety the EU document names for this wine. The rules do not say which of them must lead.',
        'note': 'Read from the document in the EU register.',
        'summary': 'Delicate, fresh whites; fruity rosés; ruby to garnet reds. From dry to sweet, also sparkling, novello and dried-grape wines.',
    },
}
A = {}
KNOWN_AS = {'clairette-blanche': ['Clairette'], 'grolleau-noir': ['Groslot', 'Grolleau Noir'], 'tannat': ['Harriague'], 'carignan-noir': ['Cariñena', 'Carignane', 'Carignano', 'Mazuelo', 'Samsó'], 'uva-di-troia': ['Nero di Troia'], 'negro-amaro': ['Negro Amaro']}
REGION_NAMES = {'fr-anjou': ['Loire Anjou'], 'fr-cotes-de-provence': ['Provence'], 'it-puglia': ['Apulia']}


ORIGINALS = load('pipeline/src/batch15_originals.json')  # the passages behind the plain English texts, copied from the rule books


def run(areas):
    for rid, x in areas.items():
        d = load(f'data/regions/{rid}.json')
        for k in ('wine', 'link'):
            if rid in ORIGINALS and isinstance(x[k], str):
                x[k] = (x[k], ORIGINALS[rid][k])
        if x.get('roles'):  # who plays the main part, read again; the raw French table is no longer shown
            g = d['grapes']
            role = lambda ids: [{'name': g['spec_names'].get(i, n), 'id': i} for i, n in ids]
            g['roles'] = [{'wine': w, 'wine_en': en, 'principal': role(p), 'accessory': role(a)} for w, en, p, a in x['roles']]
            g.update(roles_not_in_version=[], roles_source=x['spec'], roles_version=x['version'], note='Every variety the rule book permits, with its part in the wine shown below.')
            g.pop('proportion_rules', None)
            (ROOT / f'data/regions/{rid}.json').write_text(json.dumps(d, ensure_ascii=False, indent=1))
        for k in ('wine', 'link'):  # Languedoc had no official texts at all
            d.setdefault('official_texts', {}).setdefault(k, {'sources': []})
        # areas without a list of gaps or a service record yet
        if not (ROOT / f'data/somm/{rid}.json').exists():
            (ROOT / f'data/somm/{rid}.json').write_text(json.dumps({'id': rid, 'about': 'Read from the official text named in source; each entry quotes the words it rests on (src). Colours, kinds and English renderings were added by reading those words.'}))
            ix = load('data/web/somm.json')
            ix['regions'][rid] = 't'
            ix['regions'] = dict(sorted(ix['regions'].items()))
            ix['counts']['regions'] += 1
            ix['counts']['tasting'] += 1
            (ROOT / 'data/web/somm.json').write_text(json.dumps(ix, ensure_ascii=False, separators=(',', ':')))
        if 'gaps' not in d:
            d['gaps'] = {'items': [], 'checked': '2026-12-22'}
        if x.get('list'):
            d['gaps']['items'] = [i for i in d['gaps']['items'] if i['what'] != 'Wine types']
        (ROOT / f'data/regions/{rid}.json').write_text(json.dumps(d, ensure_ascii=False, indent=1))
    b11.run(areas)


if __name__ == '__main__':
    run(R)
    b11.KNOWN_AS, b11.REGION_NAMES = KNOWN_AS, REGION_NAMES
    b11.names()
    print(len(R), 'regions')
