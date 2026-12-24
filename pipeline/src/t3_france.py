"""Tier 3-1 (23 Dec 2026): nine wine areas of the Loire, the Rhône and Languedoc.

Run after t2_west.py and before build_curated.py. Safe to run again: every value is set, not appended.
The French documents are the rule books of 2011 in the EU register. Crozes-Hermitage, Picpoul de Pinet and Minervois have no
such file there, so their pages rest on the INAO product pages (INAO keeps the French list of protected names).
"""
import json
import re

import batch8_portugal_greece as b8
import batch11_spain_italy as b11
import batch15_france_italy as b15
from batch9_usa import ROOT, S, RULE, load

b8.LANG.update({'fr': 'French'})
style, wine, STILL = b11.style, b11.wine, b11.STILL
CC = lambda n, name: S(f'https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/{n}', f'Cahier des charges: {name}, 2011 (in French)', 'INAO / French Ministry of Agriculture, via European Commission eAmbrosia')
IN = lambda n, name: S(f'https://www.inao.gouv.fr/node/{n}/printable/pdf', f'{name}: product page (in French)', 'INAO (French institute of protected names)')
TF = lambda path, name: S(f'https://www.tastefrance.com/{path}', name, 'Taste France (French Ministry of Agriculture)')
WK = lambda page, name: S(f'https://en.wikipedia.org/wiki/{page}', name, 'Wikipedia (CC BY-SA 4.0)', 'secondary')
VT = lambda path, name: S(f'https://www.vinatis.com/conseils/{path}', f'{name}: food and wine guide (in French)', 'Vinatis (wine shop)', 'secondary')

# Loire
VO_CC, VO_IN, VO_TF, VO_WK = CC(3037, 'Vouvray'), IN(5929, 'Vouvray'), TF('us/french-products/wine-spirits/vouvray-pdo', 'Vouvray PDO'), WK('Vouvray_(wine)', 'Vouvray')
PF_CC, PF_IN, PF_TF = CC(4094, 'Pouilly-Fumé and Pouilly-sur-Loire'), IN(33932, 'Pouilly-Fumé'), TF('us/french-products/wine-spirits/pouilly-fume-pdo', 'Pouilly-Fumé PDO')
PF_GR = S('https://www.pouilly-fume.com/en/?p=4163', 'Pouilly-Fumé: tasting and food', 'Growers of Pouilly-Fumé', 'reliable')
# northern Rhône
CZ_IR, CZ_IW, CZ_WK = IN(31888, 'Crozes-Hermitage'), IN(31887, 'Crozes-Hermitage'), WK('Crozes-Hermitage', 'Crozes-Hermitage')
CZ_WS = S('https://www.wineandspiritsmagazine.com/free-reads/crozes-hermitage-nord-sud', 'Crozes-Hermitage, north and south', 'Wine & Spirits Magazine', 'reliable')
CZ_GU = S('https://www.guigal.com/wp-content/uploads/FT_EN_Crozes-Hermitage-Red.pdf', 'Crozes-Hermitage red (technical sheet)', 'E. Guigal (producer)', 'secondary')
CZ_JA = S('https://jaboulet.com/storage/2024/02/Crozes-Hermitage-%E2%80%98Domaine-de-Thalabert-2022.pdf', 'Domaine de Thalabert 2022, Crozes-Hermitage (technical sheet)', 'Paul Jaboulet Aîné (producer)', 'secondary')
CZ_CM = S('https://www.comptoirdesmillesimes.com/blog/quels-plats-avec-vin-crozes-hermitage/', 'Dishes for Crozes-Hermitage (in French)', 'Comptoir des Millésimes (wine merchant)', 'secondary')
SJ_CC, SJ_IN, SJ_WK = CC(2374, 'Saint-Joseph'), IN(33851, 'Saint-Joseph'), WK('Saint-Joseph_AOC', 'Saint-Joseph AOC')
SJ_VT = VT('les-meilleurs-accords-mets-et-vin-du-saint-joseph', 'Saint-Joseph')

# southern Rhône
GI_CC, GI_IN = CC(2878, 'Gigondas'), IN(31889, 'Gigondas')
GI_VT = VT('les-meilleurs-accords-mets-vins-du-gigondas', 'Gigondas')
GI_GU = S('https://fells.co.uk/wp-content/uploads/Gigondas-Red-Wine-Vintages-2018-_-E.GUIGAL.pdf', 'Gigondas 2018 (technical sheet)', 'E. Guigal (producer), via Fells', 'secondary')
GI_CH = S('https://www.chapoutier.com/media/produit_ft_import/gigondas.pdf', 'Gigondas (technical sheet)', 'M. Chapoutier (producer)', 'secondary')
GI_OJ = S('https://eur-lex.europa.eu/legal-content/FR/TXT/HTML/?uri=CELEX:52023XC0616(03)', 'Gigondas: approved change to the rule book, single document, Official Journal C 211, 16 June 2023 (in French)', 'European Union, EUR-Lex') | {'accessed': '2026-12-24'}
GI_DC = S('https://www.decanter.com/wine/andrew-jefford-clairette-is-the-brother-of-grenache-and-the-perfect-variety-for-revealing-terroir-here-560428', 'Andrew Jefford on white Gigondas', 'Decanter', 'reliable')
GI_WA = S('https://wineanorak.com/?p=21873', 'White Gigondas', 'The Wine Anorak', 'reliable')
VQ_CC, VQ_IN = CC(2922, 'Vacqueyras'), IN(5769, 'Vacqueyras')
VQ_VT = VT('meilleurs-accords-mets-vin-vacqueyras', 'Vacqueyras')
VQ_DC = S('https://www.decanter.com/features/vacqueyras-the-new-kid-in-town-248515/', 'Vacqueyras: the new kid in town', 'Decanter', 'reliable')
# Languedoc
PI_IN = IN(31886, 'Picpoul de Pinet')
PI_CI = S('https://languedoc-wines.com/en/appellations/picpoul-de-pinet-pdo/', 'Picpoul de Pinet PDO', 'Conseil Interprofessionnel des Vins du Languedoc (CIVL)')
PI_MG = S('https://www.daumas-gassac.com/en/vin/picpoul-de-pinet/', 'Picpoul de Pinet', 'Moulin de Gassac (producer)', 'secondary')
PI_DC = S('https://www.decanter.com/wine-reviews-tastings/picpoul-de-pinet-pushing-onwards-and-upwards/', 'Picpoul de Pinet: pushing onwards and upwards', 'Decanter', 'reliable')
MI_IN, MI_WK, MI_VT = IN(5668, 'Minervois'), WK('Minervois', 'Minervois'), VT('meilleurs-accords-aoc-minervois', 'Minervois')
MI_DC = S('https://www.decanter.com/magazine/minervois-a-taste-of-the-south-249890/', 'Minervois: a taste of the south', 'Decanter', 'reliable')
MI_GB = S('https://www.gerard-bertrand.com/en/pages/aop-minervois-wines-steeped-in-history', 'AOP Minervois: wines steeped in history', 'Gérard Bertrand (producer)', 'secondary')
CB_SD = S('https://ec.europa.eu/agriculture/eambrosia/geographical-indications-register/', 'Corbières: official single document PDO-FR-A0671 (in French)', 'European Commission, eAmbrosia')
CB_IN, CB_TF = IN(5565, 'Corbières'), TF('essentials/wine-and-spirits/corbieres-aoc', 'Corbières AOC')
CB_WK = WK('Corbières_AOC', 'Corbières AOC')
CB_DC = S('https://www.decanter.com/features/regional-profile-corbieres-249273/', 'Regional profile: Corbières', 'Decanter', 'reliable')
CB_GB = S('https://cdn.shopify.com/s/files/1/1860/3211/files/Autrement_-_Corbieres_-_EN.pdf', 'Autrement, Corbières (technical sheet)', 'Gérard Bertrand (producer)', 'secondary')

SY, MA, RO = ('syrah', 'Syrah'), ('marsanne', 'Marsanne'), ('roussanne', 'Roussanne')
GR, MO = ('garnacha-tinta', 'Grenache'), ('monastrell', 'Mourvèdre')
CI, CA, LL = ('cinsaut', 'Cinsaut'), ('carignan-noir', 'Carignan'), ('garnacha-peluda', 'Lledoner Pelut')
BO, CLB, GB, VI = ('bourboulenc', 'Bourboulenc'), ('clairette-blanche', 'Clairette'), ('garnacha-blanca', 'Grenache Blanc'), ('viognier', 'Viognier')
MAC, VE = ('viura', 'Macabeu'), ('vermentino', 'Vermentino')
MINOR = [BO, ('brun-argente', 'Brun Argenté'), CLB, ('clairette-rose', 'Clairette Rose'), ('counoise', 'Counoise'), GB, ('garnacha-roja', 'Grenache Gris'), MA, ('muscardin', 'Muscardin'),
         ('piquepoul-noir', 'Piquepoul Noir'), RO, ('terret-noir', 'Terret Noir'), VI]
ALLW = 'Every variety the rule book permits, with its part in the wine shown below.'
OLD = 'Read from the French rule book of 2011, the version kept in the EU register. Later changes may not be shown.'

R = {
    # ---- chunk 1: Loire and northern Rhône ----
    'fr-vouvray': {
        'spec': VO_CC, 'body': None, 'version': 'June 2011',
        'year': (1936, 'The protected name was created in 1936.', [VO_CC]),
        'history': ('A legend says that monks from the abbey of Marmoutier planted the first vines here, and that the donkey of Saint Martin taught them to prune by eating the shoots. In the 16th century Rabelais praised the wine. Dutch merchants later shipped much of it abroad. In the 1840s makers began to try sparkling wine, helped by the cool caves cut into the soft rock. Growers formed a union in 1906 to defend the name, and a court fixed the area in 1929.',
                    [(1840, 'First trials of sparkling wine, during the 1840s'), (1906, 'The growers form a union'), (1929, 'A court ruling fixes the area'), (1936, 'The AOC is created'), (1953, 'A co-operative cellar opens')], [VO_CC]),
        'wine': 'Vouvray is always white, but it can be still, lightly sparkling or fully sparkling.\n\nDry still wines smell of fruit and flowers when young. With age come honey and lime blossom.\n\nWines with some sweetness are often richer and keep longer. Exotic and dried fruit is common, and toasted almond, honey or quince may follow.\n\nSparkling wines have a fine, light mousse, with fruit, citrus and a hint of brioche. Those with softer bubbles, called pétillant, taste more like still wine.',
        'link': 'Vouvray lies on the north bank of the Loire, close to the city of Tours. Vines cover the edge of a plateau at 85 to 110 metres, cut by small valleys that run down to the river.\n\nThe rock below is tuffeau, a soft chalk. On the slopes it gives clay soils full of lime. The edge of the plateau has clay with flint.\n\nAbout 680 mm of rain falls in a year. Caves cut into the chalk stay cool all year, which suits the slow making of sparkling wine.',
        'styles': {'Vouvray sec': 'Dry still white wine', 'Vouvray (with residual sugar)': 'Still white wine with some sweetness, sometimes from shrivelled grapes or noble rot', 'Vouvray mousseux': 'Sparkling white wine, with a second fermentation in the bottle and at least 12 months on its lees', 'Vouvray pétillant': 'Lightly sparkling white wine, with a second fermentation in the bottle'},
        'rule': {n: 'Chenin Blanc, with at most 5% Orbois' for n in ('Vouvray sec', 'Vouvray (with residual sugar)', 'Vouvray mousseux', 'Vouvray pétillant')},
        'roles': [('', 'all wines', [('chenin-blanc', 'Chenin Blanc')], [('arbois-blanc', 'Orbois')])],
        'rules': {'ageing': [RULE('Still wine', 'Aged at least until 15 January after the harvest, and sold from 1 February'), RULE('Sparkling wine', 'At least 12 months on its lees in the bottle')],
                  'note': 'Natural alcohol of at least 11% for still wine and 9.5% for the base of sparkling wine. Dry wine holds at most 8 g of sugar per litre. Orbois may take up at most 5% of the vines.'},
        'grapes_note': ALLW, 'principal': ['chenin-blanc'],
        'note': OLD, 'summary': None,
        'somm_notes': 'The wines with some sweetness may come from grapes dried on the vine or touched by noble rot. The lowest alcohol for sparkling wine applies to the still base wine.',
        'ladder': {'Vouvray (vins tranquilles)': {'term': 'Vouvray (still wines)'}, 'Vouvray (vins mousseux et pétillants)': {'term': 'Vouvray (sparkling and lightly sparkling wines)'}},
    },
    'fr-pouilly-fume': {
        'spec': PF_CC, 'body': None, 'version': '2011',
        'year': (1937, 'The protected name was created by a decree of 31 July 1937.', [PF_CC]),
        'history': ('The name Pouilly goes back to a Roman estate, Pauliacum. In the Middle Ages the Benedictine monks of La Charité owned vines here, and a hillside is still called Loge aux Moines. From 1642 a canal carried the wine to Paris and on to England. In the 19th century most growers sold Chasselas as table grapes to Paris by train. Phylloxera ended that in 1890, and Sauvignon Blanc took over. A court ruled on the names in 1923.',
                    [(1642, 'The Briare canal opens the way to Paris'), (1890, 'Phylloxera reaches the vines'), (1923, 'A court rules on the names'), (1937, 'The AOC is created (31 July)'), (1948, 'A co-operative cellar is founded')], [PF_CC]),
        'wine': 'Pouilly-Fumé is a dry, still white wine, pale yellow to gold.\n\nIt smells of citrus and white flowers, with the typical scent of its grape and a stony note.\n\nThe taste is complex, fine and generous, and always fresh.',
        'link': 'The vines follow the right bank of the Loire for about 20 kilometres, across the river from Sancerre. They grow on hills of up to 270 metres, in seven villages.\n\nThere are four main soils. “Terres blanches”, white clay full of small fossil shells, give powerful wines with citrus. “Caillottes”, small limestone pebbles, give elegant wines with white flowers. “Silex”, or flint, gives fresh, stony wines. At Tracy there is also clay with sand.\n\nThe hills give shelter from the west wind, and the river softens the weather. About 600 mm of rain falls in a year.',
        'styles': {'Pouilly-Fumé / Blanc Fumé de Pouilly': 'Dry still white wine'},
        'rule': {'Pouilly-Fumé / Blanc Fumé de Pouilly': 'Only Sauvignon Blanc'},
        'roles': [('', 'all wines', [('sauvignon-blanc', 'Sauvignon Blanc')], [])],
        'rules': {'note': 'Natural alcohol of at least 10.5%, and at most 13% in total after any added sugar. At most 4 g of sugar per litre. A few old plots of Sauvignon Gris may be used until they are pulled up.'},
        'grapes_note': 'Pouilly-Fumé is made only from Sauvignon Blanc. Chasselas is listed because the rule book also covers Pouilly-sur-Loire, a different wine from the same villages.',
        'principal': ['sauvignon-blanc'],
        'note': OLD, 'summary': None,
        'somm_notes': 'The rule book also covers Pouilly-sur-Loire, made from Chasselas. Only the facts on Pouilly-Fumé are used here.',
    },
    'fr-crozes-hermitage': {
        'spec': CZ_IR, 'body': None,
        'year': (1937, 'The protected name was created in 1937, says INAO. The area grew in 1952, when more villages joined.', [CZ_IR, CZ_WS]),
        'history': ('The village of Crozes stands behind the famous hill of Hermitage. In 1834 the Jaboulet family bought the Thalabert vineyard. The protected name came in 1937, first for a small area. In 1952 it spread to more villages, much of it flat land south of the hill, where work is easier. In 1985 Alain Graillot made a first vintage here and showed how good these wines can be.',
                    [(1834, 'The Jaboulet family buys Thalabert'), (1937, 'The AOC is created'), (1952, 'The area grows to 11 villages'), (1985, 'Alain Graillot’s first vintage')], [CZ_IR, CZ_WS, CZ_WK]),
        'wine': ('Reds are dark garnet and full of scent. The structure runs from medium to firm.\n\nWhites are loved for their freshness and floral scent.',
                 'Les vins rouges, grenat foncé, sont aromatiques, de structure moyenne à plus marquée. Les vins blancs sont surtout recherchés pour leur fraîcheur et leurs arômes floraux.'),
        'link': 'Crozes-Hermitage lies on the left bank of the Rhône, in the Drôme, around the hill of Hermitage. It covers 11 villages and is the largest protected area of the northern Rhône.\n\nNorth of the hill the slopes are granite. The wines there are firmer and keep longer. South of it lies flatter land with clay, lime and round stones from the river. The wines there are softer and more fruity.',
        'list': [style('Crozes-Hermitage rouge', 'Dry red wine', 'red', STILL, 'Syrah, with up to 15% Marsanne and Roussanne, says Wikipedia', [SY, MA, RO]),
                 style('Crozes-Hermitage blanc', 'Dry white wine', 'white', STILL, 'Marsanne and Roussanne', [MA, RO])],
        'styles': {}, 'rules': {'note': 'The EU register holds no rule book for this name. The figures here come from a table of French rules made in 2021.'},
        'grapes_note': 'Every variety the rules permit. Reds come from Syrah. Whites come from Marsanne and Roussanne.',
        'principal': ['syrah', 'marsanne', 'roussanne'],
        'note': 'Read from the INAO product pages. The EU register holds no rule book for this name.',
        'summary': 'Dark garnet Syrah reds, from soft and fruity to firm and spicy, and fresh, floral whites.',
        'tasting': [wine('Crozes-Hermitage rouge', 'Red', 'red', 'still', 'dark garnet', 'full of scent', 'medium to firm structure', 'Les vins rouges, grenat foncé, sont aromatiques, de structure moyenne à plus marquée.'),
                    wine('Crozes-Hermitage blanc', 'White', 'white', 'still', None, 'floral', 'fresh', 'Les vins blancs sont surtout recherchés pour leur fraîcheur et leurs arômes floraux.')],
        'steps': [], 'somm_notes': 'Tasting words read from the INAO product page, because the EU register holds no rule book for this name.',
    },
    'fr-saint-joseph': {
        'spec': SJ_CC, 'body': None, 'version': '25 October 2011',
        'year': (1956, 'The protected name was created by a decree of 15 June 1956, for six villages. More villages joined in 1969.', [SJ_CC]),
        'history': ('Romans probably planted the first vines here. Around 1560 a writer said that no wine was finer than that of Mauves and Tournon, and that it was sold in Rome. Victor Hugo names the wine of Mauves in “Les Misérables”. The Jesuits of Tournon used the name Saint-Joseph in the 17th century, after a hillside in the town. In 1956 six villages took it as their protected name. In 1969 the area grew by 20 villages. Later the growers cut it back by about half, to return the vines to the steep slopes.',
                    [(1560, 'The wines of Mauves and Tournon are praised in a manuscript (about 1560)'), (1956, 'The AOC is created for six villages (15 June)'), (1969, 'The area grows by 20 villages')], [SJ_CC, SJ_IN]),
        'wine': 'Reds are elegant and fine. They often recall fruit, spice, liquorice and the forest floor. The tannins are velvety, but firmer on soils with lime.\n\nWhites are dry and full of scent, with white flowers and honey. They feel rich rather than sharp.\n\nAbout 90% of the wine is red.',
        'link': 'Saint-Joseph is a long, narrow strip on the right bank of the Rhône. It runs for about 60 kilometres through 26 villages, from Condrieu in the north almost to Valence in the south.\n\nMost vines stand on steep slopes of granite, gneiss and schist, held up by dry-stone walls that the growers call “cheys”. The soils are light, warm and poor. A few plots have limestone or loess.\n\nSummers are hot. A cold north wind, the bise, keeps the vines dry.',
        'styles': {'Saint-Joseph rouge': 'Dry red wine', 'Saint-Joseph blanc': 'Dry white wine'},
        'rule': {'Saint-Joseph rouge': 'At least 90% Syrah in the vineyard, with up to 10% Marsanne and Roussanne', 'Saint-Joseph blanc': 'Marsanne and Roussanne. In practice Marsanne makes up about 95% of the white vines'},
        'roles': [('rouges', 'red wines', [SY], [MA, RO]), ('blancs', 'white wines', [MA, RO], [])],
        'rules': {'note': 'Natural alcohol of at least 10.5%, and at most 13% in total after any added sugar. Wood chips are not allowed. The usual yield is 40 hl per hectare.'},
        'grapes_note': ALLW, 'principal': ['syrah', 'marsanne', 'roussanne'],
        'note': OLD, 'summary': None,
        'somm_notes': 'The rule book gives no date before which the wine may not be sold. That Marsanne makes up 95% of the white vines is a description, not a rule.',
    },
    # ---- chunk 2: southern Rhône and Languedoc ----
    'fr-gigondas': {
        'spec': GI_CC, 'body': None, 'version': '10 November 2011',
        'year': (1971, 'The protected name was created by a decree of 6 January 1971.', [GI_CC]),
        'history': ('Soldiers of the Roman Second Legion are said to have settled here. The old name, Jucunditas, means joy. In 1771 a rule already set the date of the harvest. In the 19th century Eugène Raspail did much for the vines. In 1956 a hard frost killed the olive trees, and vines took their place. After years of work the village won a name of its own in 1971. White Gigondas was approved in 2022, and the first vintage is 2023.',
                    [(1771, 'A rule sets the date of the harvest'), (1956, 'Frost kills the olive trees, and vines spread'), (1971, 'The AOC is created (6 January)'), (2023, 'First vintage of white Gigondas')], [GI_CC, GI_DC, GI_WA]),
        'wine': 'Red Gigondas runs from ruby to dark garnet. It is firm and generous, with very ripe red and black fruit. With age come forest floor and truffle. It is made to keep.\n\nRosé is rare. It has a deep pink colour, smells of almond and small cooked fruit, and feels strong but balanced.\n\nWhite wine was added in 2023. It has at least 12% natural alcohol and at least 70% Clairette Blanche. It is pale with green tints, more golden with age, and mineral and fresh.',
        'link': 'Gigondas is a single village in the Vaucluse, at the foot of the jagged limestone peaks called the Dentelles de Montmirail. The peaks hold back the morning sun, so grapes ripen slowly.\n\nVines climb from 160 to about 400 metres and face west or north-west. The upper land has sand and limestone. The lower terraces of the river Ouvèze have red clay and stones.\n\nThe weather is Mediterranean: hot, dry and sunny. A strong north wind, the Mistral, keeps the vines healthy.',
        'list': [style('Gigondas rouge', 'Dry red wine', 'red', STILL, 'At least 50% Grenache, and at least 15% Syrah and Mourvèdre together. These three make up at least 90% of the vines', [GR, SY, MO]),
                 style('Gigondas rosé', 'Dry rosé wine', 'rose', STILL, 'The same rule as for the red', [GR, SY, MO]),
                 style('Gigondas blanc', 'Dry white wine, since the 2023 vintage', 'white', STILL, 'At least 70% Clairette Blanche', [CLB])],
        'styles': {},
        'roles': [('', 'red and rosé wines', [GR, SY, MO], [i for i in MINOR[:9]] + [CI, ('piquepoul-blanc', 'Piquepoul Blanc')] + MINOR[9:] + [('trebbiano-toscano', 'Ugni Blanc')])],
        'rules': {'ageing': [RULE('Red', 'Sold from 31 March after the harvest'), RULE('Rosé', 'Sold from 15 January after the harvest')],
                  'note': 'Natural alcohol of at least 12.5%, and at most 14.5% in total after any added sugar.'},
        'grapes_note': 'Every variety the rule book permits. Grenache leads, and Syrah and Mourvèdre are its official partners. The list is from 2011, before white wine was allowed.',
        'principal': ['garnacha-tinta', 'syrah', 'monastrell'],
        'note': OLD + ' White wine was added later: its rules come from the EU notice of 16 June 2023.', 'summary': None,
        'somm_notes': 'The words on taste cover red and rosé. The EU notice of 2023 calls the white pale with green tints, mineral and fresh.',
        'ladder': {'Gigondas (rosé)': {'release': 'from 15 January after the harvest'}, 'Gigondas (red)': {'release': 'from 31 March after the harvest'}},
    },
    'fr-vacqueyras': {
        'spec': VQ_CC, 'body': None, 'version': '14 November 2011',
        'year': (1990, 'The protected name was created in August 1990. The rule book gives both 9 and 15 August as the date of the decree.', [VQ_CC]),
        'history': ('A Roman farm found here grew olives first and vines later. In 1521 the village had 85 plots of vines. By 1724 it paid a guard to watch them. The wine was first sold as plain Côtes du Rhône. It became one of the Côtes du Rhône villages in 1955, could show its own name from 1967, and became a cru, one of the named top areas, in 1990.',
                    [(1521, 'A land register counts 85 plots of vines'), (1724, 'The village pays a guard for the vineyard'), (1955, 'One of the Côtes du Rhône villages'), (1967, 'The village name may go on the label'), (1990, 'The AOC is created')], [VQ_CC]),
        'wine': 'Nearly all Vacqueyras is red. It is powerful, round and full of red or black fruit, often very ripe or like jam. The tannins are firm but not hard. With age come spice, leather and game.\n\nRosés are rich and full of fruit.\n\nWhites smell of flowers, with some citrus, and the taste lasts long.',
        'link': 'Vacqueyras lies in the Vaucluse, between Gigondas and Beaumes de Venise. It covers the villages of Vacqueyras and Sarrians.\n\nMost vines grow at 60 to 160 metres on wide terraces of the river Ouvèze. The best known, called the Garrigues, has red clay with round stones. Around the village the soil is sandy. An old name for the place means “valley of stones”.\n\nThe climate is hot and dry, with 600 to 800 mm of rain a year. The Mistral, a strong north wind, blows on more than 100 days.',
        'styles': {'Vacqueyras rouge': 'Dry red wine', 'Vacqueyras rosé': 'Dry rosé wine', 'Vacqueyras blanc': 'Dry white wine'},
        'rule': {'Vacqueyras rouge': 'At least 50% Grenache, and at least 20% Syrah and Mourvèdre together. These three make up at least 90% of the vines', 'Vacqueyras rosé': 'Grenache, Syrah, Mourvèdre and Cinsaut, none above 80%, and at most 10% of other grapes', 'Vacqueyras blanc': 'Bourboulenc, Clairette, Grenache Blanc, Marsanne, Roussanne and Viognier, none above 80%'},
        'roles': [('rouges', 'red wines', [GR, SY, MO], MINOR + [CA, CI]), ('rosés', 'rosé wines', [CI, GR, MO, SY], MINOR + [CA]), ('blancs', 'white wines', [BO, CLB, GB, MA, RO, VI], [])],
        'rules': {'ageing': [RULE('Red', 'Sold from 31 January after the harvest'), RULE('White and rosé', 'Sold from 15 January after the harvest')],
                  'note': 'Natural alcohol of at least 12.5% for reds and 12% for whites and rosés, and at most 14% in total after any added sugar.'},
        'grapes_note': ALLW + ' In reds, Grenache leads, and Syrah and Mourvèdre are its official partners.',
        'principal': ['garnacha-tinta', 'syrah', 'monastrell'],
        'note': OLD, 'summary': None,
        'somm_notes': 'Many reds age for longer before they are sold, though the rules do not ask for it.',
    },
    'fr-picpoul-de-pinet': {
        'spec': PI_IN, 'body': 'Conseil Interprofessionnel des Vins du Languedoc (CIVL)',
        'year': (2013, 'A protected name of its own since 2013. Before that it was a named area of Coteaux du Languedoc, from 1985.', [PI_IN]),
        'history': ('The farm writer Olivier de Serres already named the Piquepoul grape in 1608. The wine won the quality label VDQS in 1954 and became part of Coteaux du Languedoc in 1985. Since 1995 many growers have used the same tall green bottle, called Neptune. In 2013 Picpoul de Pinet became a protected name of its own.',
                    [(1608, 'Olivier de Serres names the grape'), (1954, 'The label VDQS'), (1985, 'Part of Coteaux du Languedoc'), (1995, 'The Neptune bottle appears'), (2013, 'An AOC of its own')], [PI_IN, PI_DC]),
        'wine': ('Picpoul de Pinet is a dry white wine, bright and pale gold.\n\nThe scent is fine. It recalls lime blossom, hawthorn, grapefruit and lemon.\n\nThe taste is fresh, with a touch of acidity.',
                 'Les vins présentent une robe brillante, de couleur or pâle. Leur nez est fin, élégant, floral avec tilleul et aubépine ainsi que fruité avec pamplemousse et citron.'),
        'link': 'The vines grow in the Hérault, around the Thau lagoon, close to the Mediterranean Sea. The lagoon is famous for its oysters. There are six villages: Pinet, Mèze, Florensac, Castelnau-de-Guers, Montagnac and Pomérols.\n\nThe land rises gently to about 100 metres. The soil is clay with limestone.\n\nSummers are hot and dry. Sea breezes cool the vines, and a dry wind from inland, the Cers, keeps them healthy.',
        'list': [style('Picpoul de Pinet', 'Dry white wine', 'white', STILL, 'Only Piquepoul Blanc', [('piquepoul-blanc', 'Piquepoul Blanc')])],
        'styles': {}, 'rules': {'note': 'The EU register holds no rule book for this name. The figures here come from a table of French rules made in 2021.'},
        'grapes_note': 'Only Piquepoul Blanc is allowed. On the label the grape is spelt Picpoul.', 'principal': ['piquepoul-blanc'],
        'note': 'Read from the INAO product page. The EU register holds no rule book for this name.',
        'summary': 'A bright, pale gold, dry white with lime blossom, hawthorn, grapefruit and lemon, fresh with a touch of acidity.',
        'tasting': [wine('Picpoul de Pinet', 'White', 'white', 'still', 'bright, pale gold', 'fine: lime blossom, hawthorn, grapefruit and lemon', 'fresh, with a touch of acidity', 'Les vins présentent une robe brillante, de couleur or pâle. Leur nez est fin, élégant, floral avec tilleul et aubépine ainsi que fruité avec pamplemousse et citron.')],
        'steps': [], 'somm_notes': 'Tasting words read from the INAO product page, because the EU register holds no rule book for this name.',
    },
    'fr-minervois': {
        'spec': MI_IN, 'body': 'Conseil Interprofessionnel des Vins du Languedoc (CIVL)',
        'year': (1985, 'The protected name was created in 1985.', [MI_IN]),
        'history': ('Vines have grown here since Roman times. In the year 92 the emperor Domitian banned new vineyards in the province, to limit competition. In 1907 Marcellin Albert, from the village of Argeliers, led a great revolt of poor growers against fake wine. The protected name came in 1985. In 1999 the best-known part, La Livinière, got a name of its own.',
                    [(92, 'Emperor Domitian bans new vineyards'), (1907, 'Marcellin Albert leads the growers’ revolt'), (1985, 'The AOC is created'), (1999, 'Minervois-La Livinière gets its own name')], [MI_IN, MI_GB]),
        'wine': ('Most Minervois is red. It is purple with violet glints, warm, powerful and fruity, with spice or liquorice. It can keep.\n\nRosés are salmon pink and fresh, with plenty of red fruit.\n\nWhites are pale gold, often lively and floral. Richer ones recall peach or exotic fruit.',
                 'Les vins rouges ont une robe pourpre à reflets violine … ils sont fruités, chaleureux, puissants, épicés ou réglissés, et se prêtent à la garde. Les rosés, saumonés sont frais, riches de fruits rouges et idéaux pour un repas estival. Les blancs vêtus d’or pâle, sont souvent vifs et floraux'),
        'link': 'Minervois looks like a wide theatre that opens to the south. The dark hills of the Montagne Noire stand behind it, and the Canal du Midi runs along the bottom. About three quarters of it is in the Aude, and the rest is in the Hérault.\n\nVines grow on terraces, between dry heath with holm oaks and pines. Small round hills called “mourels” mark the centre.\n\nThe climate is Mediterranean. The mountains touch the north, and the west feels some weather from the Atlantic.',
        'list': [style('Minervois rouge', 'Dry red wine', 'red', STILL, 'Two or more grapes. At least 60% Grenache, Syrah, Mourvèdre and Lledoner Pelut together, says Wikipedia', [SY, GR, MO, CA, CI]),
                 style('Minervois rosé', 'Dry rosé wine', 'rose', STILL, 'The page of INAO gives no rule on the grapes', [SY, GR, CI]),
                 style('Minervois blanc', 'Dry white wine', 'white', STILL, 'The page of INAO gives no rule on the grapes', [GB, MA, RO, VE])],
        'styles': {}, 'rules': {'note': 'The EU register holds no rule book for this name. The figures here come from a table of French rules made in 2021.'},
        'grapes_note': 'Every variety the rules permit. Which ones lead is taken from Wikipedia, because the EU register holds no rule book for this name.',
        'principal': ['syrah', 'garnacha-tinta', 'monastrell', 'garnacha-peluda'],
        'add': {'viura': 'Macabeu'}, 'resolved': ['Maccabeu B'],
        'note': 'Read from the INAO product page. The EU register holds no rule book for this name.',
        'summary': 'Purple, warm and spicy red blends, fresh salmon-pink rosés, and lively, floral whites.',
        'tasting': [wine('Minervois rouge', 'Red', 'red', 'still', 'purple with violet glints', 'fruit, spice or liquorice', 'warm and powerful; can keep', 'Les vins rouges ont une robe pourpre à reflets violine … ils sont fruités, chaleureux, puissants, épicés ou réglissés, et se prêtent à la garde.'),
                    wine('Minervois rosé', 'Rosé', 'rose', 'still', 'salmon pink', 'red fruit', 'fresh', 'Les rosés, saumonés sont frais, riches de fruits rouges et idéaux pour un repas estival.'),
                    wine('Minervois blanc', 'White', 'white', 'still', 'pale gold', 'floral; in richer wines peach or exotic fruit', 'often lively', 'Les blancs vêtus d’or pâle, sont souvent vifs et floraux')],
        'steps': [], 'somm_notes': 'Tasting words read from the INAO product page, because the EU register holds no rule book for this name.',
    },
    'fr-corbieres': {
        'spec': CB_SD, 'body': 'Conseil Interprofessionnel des Vins du Languedoc (CIVL)',
        'year': (1985, 'The protected name was created in 1985.', [CB_IN]),
        'history': ('The abbeys of Lagrasse and Fontfroide grew vines here in the Middle Ages. From 1680 the Canal du Midi took the wine to new buyers. The protected name came in 1985. In 1991 the growers divided the large area into eleven parts, by land and weather. One of them, Boutenac, got a protected name of its own in 2005.',
                    [(1680, 'The Canal du Midi opens new markets'), (1985, 'The AOC is created'), (1991, 'Eleven parts are described'), (2005, 'Corbières-Boutenac gets its own name')], [CB_IN, CB_DC, CB_WK]),
        'wine': 'Reds are dry blends, firm and powerful but balanced. They often recall bright red fruit and spice.\n\nRosés are dry and fine, with flowers and fruit. They start fresh and end round.\n\nWhites are dry, with fine scents of white flowers and a round, delicate taste.',
        'link': 'Corbières is wild hill country in the Aude, between the Pyrenees, the river Aude and the Mediterranean Sea. It takes in 87 villages. Peaks reach 1,230 metres in the west, and the land falls to sea level in the east.\n\nThe ground is very mixed. Most vineyard soil is clay with limestone, thin, stony and dry.\n\nIt is warm and sunny, and the wind almost never stops. The coast gets less than 450 mm of rain a year, and the hills more than 700. Vines share the land with dry heath and a few olive trees.',
        'styles': {'Corbières rouge': 'Dry red wine', 'Corbières rosé': 'Dry rosé wine', 'Corbières blanc': 'Dry white wine'},
        'rule': {'Corbières rouge': 'Two or more grapes. Grenache, Syrah, Mourvèdre and Lledoner Pelut make up most of the vines, and Carignan at most 50%', 'Corbières rosé': 'The same rule as for the red, with Cinsaut up to 75%', 'Corbières blanc': 'The document names no lead grapes for the white'},
        'rules': {'note': 'Natural alcohol of at least 12% for reds and 11.5% for whites and rosés. At most 60 hl per hectare.'},
        'grapes_note': 'Every variety the rules permit. The main grapes of the red wine lead the list.',
        'principal': ['garnacha-tinta', 'syrah', 'monastrell', 'garnacha-peluda'],
        'note': 'Read from the single document in the EU register. Later changes may not be shown.', 'summary': None,
        'somm_notes': 'The single document gives no date before which the wine may not be sold.',
    },
}

NAMES = {'fr-vouvray': ['vouvray sec', 'vouvray petillant', 'vouvray mousseux'], 'fr-pouilly-fume': ['pouilly fume', 'blanc fume', 'blanc fume de pouilly'],
         'fr-crozes-hermitage': ['crozes', 'crozes ermitage'], 'fr-saint-joseph': ['saint joseph', 'st joseph'],
         'fr-gigondas': ['gigondas blanc'], 'fr-vacqueyras': ['vacqueras'], 'fr-picpoul-de-pinet': ['picpoul', 'picpoul pinet'],
         'fr-minervois': ['minervois la liviniere', 'la liviniere'], 'fr-corbieres': ['corbiere']}

# where the text on the land was read, for pages with no document in the EU register
LAND = {'fr-crozes-hermitage': [CZ_IR, CZ_WS], 'fr-picpoul-de-pinet': [PI_IN, PI_CI], 'fr-minervois': [MI_IN]}


def edit(rid, fn, folder='regions'):
    p = ROOT / f'data/{folder}/{rid}.json'
    d = json.loads(p.read_text())
    fn(d)
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1) if folder == 'regions' else json.dumps(d, ensure_ascii=False, separators=(',', ':')))


def prepare():
    """Small faults in the older records, put right before the shared code runs."""
    def vouvray(d):  # the list of banned clones had run into the grape names
        d['grapes']['spec_names'].update({'chenin-blanc': 'Chenin Blanc', 'arbois-blanc': 'Orbois'})
    edit('fr-vouvray', vouvray)

    def minervois(d):  # Macabeu is now linked to its variety
        d['gaps']['items'] = [i for i in d['gaps']['items'] if i['what'] != 'Grape names not linked to a variety']
    edit('fr-minervois', minervois)

    def vacqueyras(d):  # the table of figures in the French text had come through as a jumble of cut words
        w = d['official_texts']['wine']
        w['original'] = re.sub(r'-Normes analytiques : TENEUR EN SUCRES.*?(?=-Les vins ne dépassent pas)', '[table of figures left out] ', w['original'], flags=re.S)
    edit('fr-vacqueyras', vacqueyras)


def names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, ns in NAMES.items():
        e = by['region', rid]
        e['n'] += [k for k in (b11.norm(n) for n in ns) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')))


if __name__ == '__main__':
    prepare()
    b15.run(R)
    for rid, src in LAND.items():
        edit(rid, lambda d: d['official_texts']['link'].update(sources=src))
    edit('fr-minervois', lambda d: d['grapes'].update(principal_source=MI_WK))
    # the EU notice of 2023 holds the description in force, white wine included; our older copy said red and rosé only
    edit('fr-gigondas', lambda d: d['official_texts']['wine'].update(
        original=(ROOT / 'pipeline/text/official/fr-gigondas_wine_C_2023_211.fr.txt').read_text('utf8').strip(),
        sources=[{**GI_OJ, 'note': 'Translated for this atlas from this text; the original is shown alongside.'}]))
    p = ROOT / 'data/wines/fr-gigondas.json'
    w = json.loads(p.read_text('utf8'))
    w['styles']['sources'] = [x for x in w['styles']['sources'] if x['url'] != GI_OJ['url']] + [GI_OJ]
    p.write_text(json.dumps(w, ensure_ascii=False, separators=(',', ':')), 'utf8')
    names()
    print(len(R), 'regions')
