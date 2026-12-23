"""ta-v10-108: land texts in our own words, in place of machine English.

Nine Rhône pages, the French pages of t3_leftovers.py (Alsace already had its own English) and three more pages whose
wine text still held a flattened table: Bourg, Muscat de Frontignan and Sainte-Foy-Bordeaux.
Every figure is in the French text shown beside the English. Safe to run again.
"""
import json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = '[table of figures left out]'
STOP = '\n\nOur copy of the text stops there.'
EU = 'are those of EU law'
MISTRAL = 'The Mistral, an often violent and always drying north wind, blows 120 days a year on average. It clears the sky: sunshine always passes 2,500 hours a year. The mountains and hills along the valley act as a funnel and make it stronger.'
BURG_LAND = ('The vineyards of the Yonne and the Châtillonnais, north of the Côte d’Or, lie on the ridges of the Paris Basin at 150 to 300 metres. The ground is mostly marl, with some limestone, and vines keep to the best-exposed slopes of the main valleys.\n\n'
             'From Dijon almost to Lyon, the vineyards follow an almost unbroken line of hills along the edge of the Bresse plain. The rock is mostly Jurassic limestone and marl. In places, mainly in Saône-et-Loire, granite and other old rocks give acid soils. The hills behind can reach 650 metres in the Côte d’Or and 1,000 metres in Beaujolais, but vines stay between 250 and 400 metres.\n\n'
             'Each part has its own look: broad valleys cut into limestone plateaus in the north, a thin unbroken strip between plain and plateau on the Côte, and parallel ridges running north to south in the Mâconnais.\n\n'
             'The climate is oceanic and rather cool, with moderate, regular rain and no marked summer drought.')
BURG_WHERE = 'covers the hills traditionally given to vines in four départements: Yonne, Côte-d’Or, Saône-et-Loire and Rhône. It takes in more than 300 communes and runs about 250 kilometres from north to south.'
COTE_CLIMATE = 'The climate is cool and oceanic, with some continental and southern influence along the Rhône and Saône. Rain is moderate and regular, about 750 mm a year, without a marked summer drought. The yearly average is 10.5°C.'

LAND = {
    'cotes-du-rhone-villages': 'The area is part of the natural region of the Rhône valley. It stretches from Montélimar to Avignon, on both banks of the river, across 95 communes.\n\n'
        'In the Tertiary the valley was an arm of the Mediterranean reaching up to Vienne. It left a chain of basins filled with sediment, open to the south and framed by older hills. After the sea withdrew, rain, wind and rivers carved the landscape of today: slopes and terraces. Soils are therefore very varied: on river terraces, on marl and soft limestone, or on eroded marl, sand, sandstone and molasse.\n\n'
        'In the south of the valley the climate is Mediterranean, with hot, dry summers and little rain. Rain falls mostly in autumn and late winter. While the vines grow there are only rare summer storms, so the soil slowly dries out and growth slows, then stops.\n\n'
        f'{MISTRAL}\n\nThe first vines were probably brought by Greek settlers 600 years before our era.',
    'chatillon-en-diois': 'The vineyards lie on the slopes of the Vercors regional park, south-east of Die, where the rivers Bez and Drôme meet. The Glandasse mountain, part of the Vercors cliffs, closes the area to the north. The Claps of Luc-en-Diois, a giant limestone rockfall, marks the south.\n\n'
        'The area covers 12 communes, but the vines only 36 hectares. This is a mountain vineyard: clay-limestone slopes, mostly at 500 to 650 metres, sheltered from the north wind by the cliffs. The climate is temperate, with only a faint Mediterranean touch, because of the height and the nearby Vercors.\n\n'
        'The best-known and largest vineyard is at Châtillon-en-Diois itself. It lies at about 550 metres, faces south and leans against the Glandasse, which rises to 2,000 metres.\n\n'
        'Most writers date the first vines nearby to the Roman conquest, in the 2nd century BC. Pliny the Elder mentions wines from this land of the Voconces, a Gaulish people, in AD 77.',
    'cotes-du-vivarais': 'The area lies in the south of the Massif Central, on both sides of the river Ardèche: nine communes in the Ardèche and five in the Gard. It links the Rhône valley, to the east, with the Cévennes mountains, to the west.\n\n'
        'The climate is Mediterranean, softened by height and by the Cévennes. There is plenty of sun, but near the hills it is cooler and a little wetter.\n\n'
        'Most vines grow on the plateau des Gras, at 400 metres on average. It is made of very hard Cretaceous limestone, and vines grow only in the pockets where clay has formed. The Ardèche has cut deep gorges and caves into it. Around the edge there are more acid soils near the Cévennes, at Vinezac, and marl and limestone at Barjac, Lagorce and Issirac. At Saint-Montan, in the Rhône valley, vines grow on old river terraces or on limestone scree.\n\n'
        'The region was known for its vines in Roman times. Pliny the Elder names a “Vitis Helvia” grown here, in the land then called Helvie.',
    'luberon': 'The area surrounds the Luberon, a limestone massif 55 kilometres long and 18 wide that runs from Cavaillon to Manosque. Its highest point, the Mourre Nègre, reaches 1,125 metres.\n\n'
        'It covers 36 communes of the Vaucluse. The Coulon (or Calavon) valley, beside the Ventoux appellation, is its northern limit, and the Durance valley its southern one. Vines grow on the mountainsides and hills, on both the north and the south side of the Luberon.\n\n'
        'The climate is Mediterranean with some Alpine influence: cold air in winter, sudden heat in summer, and a wide gap between day and night. The massif softens the Mistral all year. The two sides differ little: the yearly average is 12.9°C at Apt, in the north, and 13.1°C at Cucuron, in the south. With more than 2,600 hours a year, this is one of the sunniest places in France.\n\n'
        'Soils are mostly stony: old terraces, frost-broken rubble, scree, sand on molasse, and plateaus of pebbles and clay. Nearly all of them take in stones fallen from the hard limestone above.',
    'ventoux': 'The area lies east of the Rhône, from the edge of Vaison-la-Romaine in the north to Apt in the south. It runs from the Dentelles de Montmirail to the north side of the Luberon, around the foot of Mont Ventoux, the “Giant of Provence” (1,912 metres). It covers 51 communes of the Vaucluse.\n\n'
        'Hard limestone forms the frame of these hills. Soils are red Mediterranean soils, brown limestone soils and thin eroded ones, nearly all of them stony. The most typical are light and sandy, with many small stones, and come from the local “safres”, a mix of sandstone, sand and marl. Ochre sands colour the south, around Roussillon.\n\n'
        'The climate is Mediterranean, but this is where it meets the colder Alps. Carpentras has 2,800 hours of sun a year. Rain averages 700 mm a year, most of it in autumn and least in summer, while the grapes ripen. In late summer the nights are cooler than elsewhere in the Vaucluse. The Dentelles and Mont Ventoux hold back the worst of the Mistral, but its drying effect remains.',
    'rasteau': 'Rasteau leans on the south side of the hills between Cairanne and Rasteau, between the first heights and the Rhône plain. The rivers Aygues and Ouvèze frame them.\n\n'
        'The hills rise in three steps. At the top is a largely wooded plateau that reaches 360 metres, with vines on the south side up to 320 metres on sandy, silty and stony soils. Below it, between 160 and 290 metres, are the steep, broken slopes where most of the vines grow, facing south on marl that ranges from sandy clay to clayey sand. At the foot, between 120 and 160 metres, are old stony terraces.\n\n'
        'Grapes for the red wines come from Rasteau alone. Those for the fortified sweet wines (vins doux naturels) may also come from a few hectares in Cairanne and Sablet.\n\n'
        'The climate is Mediterranean: 13 to 13.5°C on average and 700 to 800 mm of rain a year, mainly in spring and autumn. The hills give some shelter from the Mistral. With south-facing slopes and very dry, stony soils, conditions are close to semi-arid.\n\n'
        'Vines have been grown at Rasteau since Roman times.',
    'costieres-de-nimes': 'A “costière” is a stony, sometimes rolling plateau. This one lies between the Vistrenque hollow near Nîmes, the plains of the Gardon and the Rhône, and the Camargue to the south. It is about 40 kilometres long and some 15 wide, with a string of low hills. The area covers 24 communes of the Gard.\n\n'
        'The climate is Mediterranean, with 2,700 hours of sun a year on average and a dry spell in summer. The Mistral blows down the Rhône valley. Cool sea breezes also come in from the nearby Camargue, drawn by the hot air rising from the stony ground. They widen the gap between day and night.\n\n'
        'Large rivers left thick layers of pebbles here, mixed with red sandy clay, at the end of the Tertiary and the start of the Quaternary. The highest and oldest of these layers makes up most of the plateau. The soils are very stony and more or less red. They hold enough water, without excess, and warm up quickly.\n\n'
        'The Greeks planted vines here about five centuries before our era, and the Romans expanded them. Wine jars made near Beaucaire have been found as far away as Italy.',
    'hermitage': 'The hill of Hermitage is a piece of granite that the Rhône cut off from the Ardèche mountains. It stands alone on the left bank, in the Drôme, and can be seen from the motorway, the railway and the river. Its southern end is the rock of Pierreaiguille, at 335 metres.\n\n'
        'Nearly all of it is in Tain-l’Hermitage, with very small parts in Crozes-Hermitage and Larnage.\n\n'
        'The soils change over a short distance. In the west, granite covered with mica schist and gneiss has broken down into fragile, sandy-clayey soils. In the east there are old river terraces from the melting of the glaciers, the oldest at the top and the youngest nearest the river. Strong north winds later added loess, a chalky wind-blown dust, which remains only on flat spots high on the hill.\n\n'
        'The hill lies across the valley, so its steep slopes shelter the vines from the north wind. It is very warm here: a few old olive trees even grow in the part called Les Beaumes.',
    'vinsobres': 'Vinsobres lies in the Drôme, in the Valréas basin and beside the Aygues. This mountain river has brought coarse stones down from the Alps for several million years. The result is a line of hills that rises to more than 500 metres, with terraces and gentle slopes facing south at its foot.\n\n'
        'The ground is marl and sandy marl, topped by marl and pebble rock rich in stones, so there are high, very stony plateaus on the hilltops. Soils are generally stony and red to brown. The commune runs from 180 to 510 metres.\n\n'
        'The climate is Mediterranean. Rain comes from September to December and from March to May; January, February and above all July are dry. The yearly average is 12.7°C. The Mistral is important here: it dries the air, but it also limits fungal disease.\n\n'
        'The area is the single commune of Vinsobres, and each vineyard plot was selected. The Latin historian Justin says that the Greeks brought the vine here. Roman legions stationed at Vaison-la-Romaine came to rest at “Vinsobrium”.',
    'ajaccio': 'The area lies in the heart of western Corsica, from the gulf of Porto to that of Valinco, and covers 36 communes of Corse-du-Sud. A series of long, steep-sided valleys, running mostly east to west, divides it into many small districts. It is open to the sea and framed by mountains.\n\n'
        'The ground is mostly granite. The soils on it are light, sandy and gravelly. They are poor and dry, drain well and hold little water.\n\n'
        'There are two parts. The coast stays below 150 to 200 metres, with sea breezes and fogs, damp autumns and winters, and small changes in temperature. The land just behind it climbs to as much as 400 metres and has more rain and more contrast.\n\n'
        'The climate is Mediterranean and strongly shaped by the sea. This is the sunniest part of Corsica, with 2,728 hours a year at Ajaccio. There is always some wind, above all the Maestrale. Spring comes early.',
    'bellet': 'The vineyard of Bellet lies on the hills above the left bank of the Var, inside the commune of Nice, in the Alpes-Maritimes.\n\n'
        'The soils come from thick layers of pebble rock left by the old delta of the Var and later lifted as high as 600 metres. They are made of rounded stones worn from the nearby Alps, held together by a sandy cement that crumbles easily. Sand makes up 80 to 90% of them, so they drain well.\n\n'
        'Vines grow at 200 to 400 metres, on the steep sides of the “collets” (hills), facing east or west and rarely on the flat tops. They stand on small terraces called “planches”, which growers keep up from one generation to the next as the city spreads around them.\n\n'
        'There are 2,820 hours of sun and about 830 mm of rain a year. The Var valley guides mountain air down from the Alps at night and in the morning, and a sea breeze up at the end of the day.',
    'bordeaux': 'The area covers 501 of the 542 communes of the Gironde. Only the south-west of the département, which is forest, is left out. It is the largest vineyard territory of any appellation in France.\n\n'
        'The Atlantic, the Gironde estuary and the Garonne and Dordogne valleys keep temperatures even. This protection against spring frost fades away from the water and near the large forests, so there are few vines in the far north and south-west.\n\n'
        'Rain is spread over the year, 700 to 800 mm on average. The end of summer varies: some years bring wet autumn weather and others a long, warm and sunny season. That is why vintages differ so much here.\n\n'
        'The two rivers meet at the Bec d’Ambès to form the estuary, which gives three parts: the north, on the right bank of the Dordogne and the estuary; the land between the two rivers; and the left bank of the Garonne and the estuary. The ground is mostly marl, molasse and limestone, with gravel and sand left by the rivers, often under a cover of silt.',
    'bourgogne': f'Bourgogne {BURG_WHERE}\n\n{BURG_LAND}',
    'bourgogne-passe-tout-grains': f'The area {BURG_WHERE}\n\n{BURG_LAND} The yearly average is 11°C.',
    'coteaux-bourguignons': f'The area {BURG_WHERE}\n\n{BURG_LAND}',
    'collioure': 'This is the southernmost vineyard in France, set “mar i mont”, Catalan for “sea and mountain”. The Pyrenees drop straight into the Mediterranean here: the land falls from 917 metres at the Pic de Sailfort to sea level over a very short distance.\n\n'
        'The area covers the four port communes of the Côte Vermeille: Banyuls-sur-Mer, Collioure, Cerbère and Port-Vendres. The mountain ridge to the south is the border with Spain.\n\n'
        'The rock is almost all brown schist, tilted upright and full of cracks. It gives poor soils that hold little water. Vines grow on terraces up to 400 metres, and in a few places on stony ground at the bottom of the valleys.\n\n'
        'There are more than 2,600 hours of sun a year. Winters are mild and summers hot and dry; the yearly average is 15°C. Rain is below 650 mm a year on average and irregular: long summer droughts, then short, violent downpours in spring and autumn.',
    'cote-de-beaune': 'The Côte de Beaune is a straight line of hills about 25 kilometres long, running from north-east to south-west. It stands between the limestone plateaus of the Hautes Côtes, at 400 to 500 metres, and the plain of Bresse, at about 200 metres. This appellation covers only the commune of Beaune, in the Côte-d’Or.\n\n'
        'The slope faces mostly east and south-east. A deep dry valley cuts it in two, and smaller ones notch it, so some plots face due south, south-west or north-east.\n\n'
        'The rock is Jurassic limestone, with a layer of marl near the top. At the foot of the slope there are spreads of limestone gravel and clay. Soils are thin, chalky and well drained.\n\n'
        f'{COTE_CLIMATE} The Morvan and the plateaus of Burgundy give shelter, so the Côte is warmer and drier than the land around it.',
    'cote-de-nuits-villages': 'The Côte de Nuits is a straight line of hills about 25 kilometres long, running north to south. It stands between the limestone plateaus of the Hautes Côtes, at 400 to 500 metres, and the plain of Bresse, at about 250 metres.\n\n'
        'The appellation covers five communes of the Côte-d’Or in two groups: Brochon and Fixin in the north, and Premeaux-Prissey, Comblanchien and Corgoloin further south.\n\n'
        'The hills are made of Jurassic limestone. The hardest, the Comblanchien limestone, is quarried as a well-known building stone. It forms the top of the slope, at 450 metres in the north but only 300 in the south, and nothing can be farmed on it. Narrow dry valleys, the “combes”, cut the slope and leave fans of limestone gravel in the plain.\n\n'
        f'Soils are thin, chalky and well drained at the top. Lower down they hold more clay and reach a depth of about 0.5 metre.\n\n{COTE_CLIMATE}',
    'morey-saint-denis': 'Morey-Saint-Denis is one commune on the Côte de Nuits, between Dijon and Nuits-Saint-Georges. The Côte is a straight line of hills about 25 kilometres long, between the limestone plateaus of the Hautes Côtes, at 400 to 500 metres, and the plain of Bresse, at about 250 metres.\n\n'
        'The slope is about 150 metres high and made of Jurassic limestone, with a band of marl low down that shows as a gentle step. A small, narrow valley cuts through it and has left a fan of stony, well-drained ground at its mouth.\n\n'
        'Soils are thin and very stony at the top, where there is also a layer of fine gravel that drains fast and is not very fertile. Lower down they hold more clay and are deeper, about 0.5 metre.\n\n'
        'Vineyard plots lie between 250 and 350 metres, on the main slope and on the fan below it.',
    'cotes-de-toul': 'The vineyard lies west of the town of Toul, along 20 kilometres of a ridge that runs north to south. There are woods on top, vines on the slope, orchards at the foot, then a plain of cereals and livestock. It covers eight communes of Meurthe-et-Moselle, in Lorraine.\n\n'
        'The slope is Jurassic marl, covered with limestone scree and clay, and stonier towards the top.\n\n'
        'The climate is temperate continental. The slopes face east and south, above the left bank of the Moselle and out of the main winds, at 245 to 380 metres. Winters are cold and dry, spring frosts are not common, summers are warm with few storms, and autumns are often very sunny.\n\n'
        'In the 10th century the chapter of Toul owned large vineyards, notably at Bruley and Lucey. Monasteries, the bishops of Toul and the dukes of Lorraine later built up the name of these wines, which were liked at foreign courts.',
    'graves-de-vayres': 'The area is on the left bank of the Dordogne, west of Libourne, and covers two communes of the Gironde: Vayres and Arveyres.\n\n'
        'The climate is oceanic. The river softens it further, and so do the steeper bank opposite and the nearby hill of Fronsac.\n\n'
        'Vines grow on a plateau at about 20 to 30 metres that slopes gently towards the river. Two streams, the Gestas and the Souloire, cut through it in damp, wooded valleys. The low plain in the bend of the river is used for poplars, cereals and pasture.\n\n'
        'The ground is sandy clay and gravel. The soils are beige and very sandy or, where the silt is thinner, gravelly and stony in an ochre clay. They drain well and are easy to work.\n\n'
        'The Romans arrived in about 50 BC and made a large country estate here, and the first vines were probably planted then. From 1154 to 1453 Vayres belonged to the English in Guyenne.',
    'limoux': 'Limoux lies in the south of the Aude, along the river Aude and the streams that feed it. The foothills of the Pyrenees close it to the south, the Chalabre and Razès hills to the west and the Corbières to the east. It opens north towards Carcassonne. The area covers 41 communes.\n\n'
        'The north has soft hills, thickly planted, at 100 to 250 metres. The south is rugged, with steep slopes and vines at 300 to 500 metres.\n\n'
        'The rise of the Pyrenees broke up the rock, so soils vary a lot. Most lie on molasse, a mix of sand, gravel and clay. In the south there is limestone with much red clay, and in a few places old river terraces.\n\n'
        'Atlantic, Mediterranean and Pyrenean weather meet here, and the text divides the area into four units. The earliest to ripen is the “Mediterranean” one, north-east of Limoux: warm, at 100 to 250 metres, with 550 to 650 mm of rain a year and dry summers.',
    'macon': 'The area is the Mâconnais, in southern Burgundy: hills with woods on top and vines on the slopes. It lies between the plain of the Saône and the valley of the Grosne, and runs on into the Beaujolais hills to the south. It covers 91 communes, 80 of which can use the word “Villages”.\n\n'
        'The hills are long parallel ridges, split by faults and tilted to the east. From west to east each one shows old granite or schist, then layers of limestone and clay. Granite is more common in the south and west.\n\n'
        'Soils vary a great deal: acid and sandy on granite, stonier with more clay on schist, limestone and sometimes very stony on slopes that face east, and silty at the foot of the hills.\n\n'
        'Most slopes face east or west. The climate is oceanic with a southern touch, as air from the Rhône comes up the Saône valley and keeps the area from being too wet.',
    'patrimonio': 'Patrimonio lies at the foot of Cap Corse, in a wide natural amphitheatre open to the gulf of Saint-Florent. A line of ridges closes it towards Bastia and the Agriates desert. The area covers seven communes of Haute-Corse, in the Nebbiu, a name that means “fog” in Corsican.\n\n'
        'Most of the vines grow in a hollow called the Conca d’Oro, a few dozen metres above the sea. They stand on the slopes or, in places, on the well-drained coastal plain. Vines take up most of the farmed land; the rest is thick scrub with wild olives and holm oaks.\n\n'
        'What sets it apart is how much the soils change with place, height and distance from the sea. Most are clay and limestone in the west; in the east, towards Poggio-d’Oletta, they are very stony, on schist.\n\n'
        'The climate is Mediterranean, softened by the sea, with moderate changes in temperature. Two winds matter: the north-west Maestrale and the south-west Libecciu.\n\n'
        'The Greeks brought the vine to Corsica six centuries before our era, and the Romans then developed trade beyond the island.',
    'bourg': 'Bourg lies on the right bank of the Dordogne and the Gironde, across 15 communes. It is a land of slopes and small valleys that rises to 92 metres. Two streams, the Brouillon and the Moron, cross it in the north and the south.\n\n'
        'The climate is mild, shaped by the Atlantic and the estuary. Compared with the Bordeaux average there is 10% more sun, it is 1 to 2°C warmer, and there is 10 to 25% less rain, depending on the year.\n\n'
        'Three soils are the most common: red silt on the plateaus, typical of this area; gravel with sand and clay on the slopes; and clay-limestone, the most widespread.\n\n'
        'A limestone cliff stands above the river. The stone cut from its tunnels was used for local houses and for some buildings in Bordeaux. Behind it, the central plateau is covered with vines, with woods only in the valleys.\n\n'
        'Bourg was already an important wine port in the Middle Ages.',
    'muscat-de-frontignan': 'The vineyard is on the coast of the Hérault, in two communes between Sète and Montpellier: Frontignan and Vic-la-Gardiole. The Gardiole hills, 234 metres high, stand to the north, and coastal lagoons lie to the south and west.\n\n'
        'The vines grow close together on the gentle slopes of the Gardiole, facing south-east to the sea. They stop where the slope becomes steep or the ground too dry. A Montpellier court ruled in 1935 that this wine can come only from generally dry, stony land that suits no other crop.\n\n'
        'The climate is Mediterranean, hot and dry in summer and mild in winter, with an average of about 14°C. Rain rarely passes 500 mm a year. The hills block the north wind, and the sea wind softens the summer sun and keeps the nights a little cool, which suits the Muscat à Petits Grains Blanc.\n\n'
        'Legend says that Hercules brought a skin of golden Frontignan wine to Zeus. Guy de Chauliac (1300 to 1368), doctor to the popes, prescribed it as a tonic.',
    'sainte-foy-bordeaux': 'The area is in the far east of the Gironde, on the left bank of the Dordogne around Sainte-Foy-la-Grande. It covers 19 communes. The river makes the air mild and damp, with night fogs at the end of summer.\n\n'
        'There are two main parts. In the valley, old gravel terraces stand several metres above the river. They are not very fertile, drain very well and seldom freeze, which suits vines. On the plateaus the soils are also poor and lie on molasse, over limestone formed in ancient lakes. The land here is close in kind to nearby Monbazillac and Duras.\n\n'
        'The plateaus are gentle, rounded rises, cut by steeper valleys. Vines share the land with woods and meadows.\n\n'
        'Vines were well established around Sainte-Foy by the 11th century. They are mentioned when Alphonse de Poitiers, brother of Saint Louis, founded the town in 1255.',
}
WINE = {  # id: [(start of a table, first words after it)], English
    'bourg': ([(r'PARAMÈTRES VINS ROUGES', r'Les teneurs en acidité totale')],
        'Bourg: still red wines and dry still white wines. Natural alcohol is at least 10.5%. If the must is enriched, total alcohol may not pass 13% for reds and 12.5% for whites.\n\n'
        'Before bottling, fermentable sugar (glucose and fructose) is at most 3 g/L in reds and 4 g/L in whites, and total sulphur dioxide at most 140 mg/L in reds and 180 mg/L in whites. '
        'Volatile acidity is at most 13.26 milliequivalents per litre; for reds the limit rises to 16.33 after 31 July of the year following the harvest. Limits for total acidity ' + EU + '.' + STOP),
    'muscat-de-frontignan': ([(r'PARAMETRE ANALYTIQU', r'c\) -Les teneurs')],
        'Muscat de Frontignan: sweet white wines of two kinds, the fortified “vin doux naturel” and the “vin de liqueur”. Both have at least 15% actual alcohol and at least 21.5% total alcohol. '
        'Fermentable sugar (glucose and fructose) is at least 110 g/L in the vin doux naturel and 185 g/L in the vin de liqueur. Limits for acidity and sulphur dioxide ' + EU + '.\n\n'
        'The vins doux naturels are rich, and often smell of exotic fruit, mint and lemon. In the mouth they are both sweet and fresh. They are best drunk young. Kept in bottle, they turn amber and develop notes of honey and of candied fruit and citrus.\n\n'
        'The vins de liqueur smell of fresh grapes and are smooth and rich in the mouth.'),
    'sainte-foy-bordeaux': ([(r'Titre alcoométrique volumique minimum naturel Vins rouges', r'-Les vins blancs doux dits')],
        'Sainte-Foy-Bordeaux: still red and white wines. The whites may be dry or keep some sugar.\n\n'
        'Natural alcohol is at least 11.5% for reds and 10.5% for dry whites. Semi-sweet whites (moelleux) need 13.5%, with at least 11.5% actual alcohol; sweet whites (liquoreux) need 15%, with at least 12%.\n\n'
        'The must of liquoreux wines is never enriched. For the others, if it is, total alcohol may not pass 13.5% for reds, 13% for dry whites and 15% for moelleux. Reds must go through malolactic fermentation.' + STOP),
}


def own(w, text):
    w.update(text=text, machine_translated=True, translated_by='editorial')  # shown as “translated for this atlas”
    for x in w['sources']:
        x['note'] = x['note'].replace('Machine translation (Argos Translate, offline) of', 'Summed up in English for this atlas from')


def main():
    for rid, text in LAND.items():
        p = ROOT / f'data/regions/fr-{rid}.json'
        raw = p.read_text()
        d = json.loads(raw)
        t = d['official_texts']
        own(t['link'], text)
        if rid in WINE:
            tables, english = WINE[rid]
            o = t['wine']['original']
            if OUT not in o:
                for start, after in tables:
                    a = re.search(start, o).start()
                    b = a + re.search(after, o[a:]).start()
                    o = o[:a] + OUT + ' ' + o[b:]
            t['wine']['original'] = o
            own(t['wine'], english)
        p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + ('\n' if raw.endswith('\n') else ''))
    print(len(LAND), 'land texts,', len(WINE), 'wine texts')


if __name__ == '__main__':
    main()
