"""Batch 6 (France, 22 Dec 2026): region, wine-list and grape-record facts read from the wine bodies and official texts.

Same job as batch5_italy.py: the machine translations of the EU single documents for these regions are replaced by plain
English translations made for the atlas from the French original, which stays next to them.
Safe to run again: every value is set, not appended. Run after build_regions/build_wines and before build_curated.
"""
import json, re, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
ACC = '2026-12-22'
S = lambda url, title, pub, tier='official': {'url': url, 'title': title, 'publisher': pub, 'accessed': ACC, 'tier': tier}
CDC = lambda n, name: S(f'https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/{n}', f'Cahier des charges: {name}', "INAO / Ministère de l'Agriculture, via European Commission eAmbrosia")
STYLE_TAIL = ' Style names are as the specification gives them; the English labels and grape rules are our translation.'


MONTHS = dict(zip('janvier février mars avril mai juin juillet août septembre octobre novembre décembre'.split(), 'January February March April May June July August September October November December'.split()))


def english_months(o):
    """English month names in the notes and version lines (the original French texts are left alone)."""
    if isinstance(o, dict):
        return {k: v if k == 'original' else english_months(v) for k, v in o.items()}
    if isinstance(o, list):
        return [english_months(v) for v in o]
    if isinstance(o, str):
        return re.sub(r'\b(' + '|'.join(MONTHS) + r') (?=\d{4}\b)', lambda m: MONTHS[m[1]] + ' ', o)
    return o


def load(p):
    return json.loads((ROOT / p).read_text())


# ---------------------------------------------------------------- Chunk 1: Chablis, Sancerre, Alsace
BIVB = 'BIVB (Bureau Interprofessionnel des Vins de Bourgogne)'
BIVC = 'Bureau Interprofessionnel des Vins du Centre-Loire (BIVC)'
SAN = S('https://www.vins-centre-loire.com/en/les-vins-de-sancerre/', 'Sancerre wines', BIVC)
CIVA = 'Conseil Interprofessionnel des Vins d’Alsace (CIVA)'
AL_AOC = S('https://www.vinsalsace.com/en/tastes-and-colours/aoc/', 'The appellations', CIVA)
AL_HIS = S('https://www.vinsalsace.com/en/vignoble-route-des-vins/histoire-et-culture/', 'A historic land for great wines', CIVA)

R = {
    'fr-chablis': {
        'year': (1938, 'AOC recognised by the decree of 13 January 1938.', [CDC(5287, 'Chablis')]),
        'body': BIVB,
        'wine': 'Chablis is a still, dry white wine.\n\nAnalysis: natural alcohol at least 10% vol; total alcohol after enrichment at most 13% vol. Finished wines hold at most 3 g/L of fermentable sugar (glucose and fructose), or 4 g/L when total acidity is at least 55.10 milliequivalents per litre.\n\nChablis is lively and fruity, and known for its minerality. With age it gains aromatic complexity and finesse, while acidity and minerality keep it fresh.',
        'link': 'The area covers a group of hills in the Auxerrois plateau country, in the Paris Basin. The Chablisien is small and narrow: the slopes along the valley of the Serein, a tributary of the Yonne, in the middle of the Côte des Bars. It takes in 17 communes of the Yonne département, east of Auxerre.\n\nThe Côte des Bars is a ridge of Upper Jurassic rock. A cap of hard limestone, the Calcaire du Barrois, stands above a long slope of compact, watertight marl, the Marnes à Exogyra virgula, named after the small comma-shaped oysters they contain. Below the marl, a band of Calcaire à Astartes limestone makes a small step near the valley floor. Loose scree of mixed fine and coarse limestone covers most of the marl slope. The ridge rises 120–130 m above the valley, and the plateau never passes 320 m.\n\nThe landscape is very distinctive: broad, slightly hollow vine slopes under a wooded limestone rim. Many small side valleys, often dry, cut the hills and turn them in different directions; their steepest sides are wooded and vines keep to the best-exposed slopes. The chosen plots lie on the sides of the Serein valley and its side valleys, mostly on well-drained marl slopes, and in places reach the limestone above or below. Soils are always limy: thin, very stony and well drained on limestone, richer in clay on marl. The scree over the marl drains well and warms up well, and its changing thickness adds nuance.',
        'styles': {'Chablis': 'Dry white', 'Chablis premier cru': 'Dry white from listed premier cru climats (named vineyard sites)'},
        'rule': '100% Chardonnay',
        'note': 'Petit Chablis and Chablis Grand Cru are separate appellations with pages of their own.', 'more_src': [CDC(5287, 'Chablis')],
    },
    'fr-sancerre': {
        'year': (1936, 'AOC recognised by the decree of 14 November 1936 for the whites; reds and rosés followed in 1959.', [CDC(1403, 'Sancerre'), SAN]),
        'body': BIVC,
        'history': ('Gregory of Tours wrote of the wines of Sancerre in the 6th century. In the 12th century the Augustinian monks of Saint-Satur and the counts of Sancerre developed the vineyard. The wine was then famous for its Pinot Noir and travelled down the Loire; Duke Jean de Berry thought it the finest in the kingdom. In the Renaissance it was shipped from the river port of Saint-Thibault to Flanders and England. Phylloxera destroyed the vines at the end of the 19th century, and growers replanted mostly with Sauvignon Blanc. In 1931 a court limited the name to wines from Sauvignon and Pinot Noir grown in the area.',
                    [('582', 'First written evidence of the vineyard, according to the wine body'), ('1921', 'Growers form the Union Viticole Sancerroise'), ('1931', 'Court ruling of 20 July defines the grapes and communes'), ('1936', 'AOC for the white wines'), ('1959', 'AOC for the reds and rosés')], [SAN, CDC(1403, 'Sancerre')]),
        'wine': 'Sancerre: still white, red and rosé wines\n\nAnalysis: natural alcohol at least 10.5% vol; total alcohol after enrichment at most 13% vol. Fermentable sugar (glucose and fructose) is at most 4 g/L in whites and rosés and 2.5 g/L in reds. Reds hold at most 0.3 g/L of malic acid when ready for sale.\n\nThe wines are dry, round on the palate, with a fresh and well-balanced finish. They can be enjoyed young, but some vintages keep well. Whites are often pale gold, with aromas from citrus and exotic fruit to white flowers. Rosés open on delicate, fruity aromas.',
        'link': 'Sancerre lies on the south-eastern edge of the Paris Basin, on a chain of hills between 200 and 400 m high on the left bank of the Loire. Fourteen communes of the Cher département share large, curving slopes that face many directions. Vines grow between 180 and 350 m, often on steep ground: in places the slope passes 50%.\n\nNorth–south faults, an after-effect of the rise of the Alps, cross the region. The two best known, the faults of Sancerre and Thauvenay, run right through the vineyard and bring younger Cretaceous and Eocene layers up against the Jurassic rocks of the west.\n\nErosion has laid bare three main soils. Marls called terres blanches (“white earths”), of Kimmeridgian age, lie mostly on the steepest slopes and are full of tiny comma-shaped oyster shells. Limestone soils called caillottes or cris are of Oxfordian and Portlandian age. Flinty clay soils called chailloux or silex are of Cenomanian and Eocene age.\n\nThe climate is oceanic, weakened by distance from the sea. The Pays Fort hills to the west, up to 435 m, shelter the vineyard from wet winds: about 650 mm of rain falls here against more than 750 mm on those hills. The Loire evens out temperatures by drawing cold air out of the side valleys.',
        'styles': {'Sancerre blanc': 'Dry white', 'Sancerre rouge': 'Dry red, sold from 15 March after the harvest', 'Sancerre rosé': 'Dry rosé'},
        'rule': {'Sancerre blanc': '100% Sauvignon Blanc', 'Sancerre rouge': '100% Pinot Noir', 'Sancerre rosé': '100% Pinot Noir'},
        'note': 'The grape rules and the red wine’s sale date are from the cahier des charges.', 'more_src': [CDC(1403, 'Sancerre')],
    },
    'fr-alsace': {
        'year': (1962, 'AOC Alsace recognised in 1962, after an ordinance of 2 November 1945 first defined the name and its rules.', [AL_AOC, AL_HIS, CDC(3120, 'Alsace')]),
        'body': CIVA,
        'history': ('Vine growing here took off under the Romans. Around 160 villages had vines by the year 1000, and in the 16th century, the golden age, Alsace shipped wine all over Europe by the Ill and the Rhine. The Thirty Years’ War (1618–1648) ruined the villages and vineyards. Over-planting on the plain, German rule from 1870 and phylloxera followed, and by 1948 the vineyard had shrunk to 9,500 ha. Growers then returned to the hillsides and to the finer grape varieties.',
                    [('1945', 'Ordinance of 2 November defines the Alsace appellation'), ('1962', 'AOC Alsace'), ('1972', 'Bottling in the region becomes compulsory (law of 5 July)'), ('1975', 'AOC Alsace Grand Cru'), ('1976', 'AOC Crémant d’Alsace'), ('1984', 'Rules for Vendanges Tardives and Sélection de Grains Nobles'), ('2011', 'Each of the 51 Grands Crus becomes its own AOC; commune and named-site wines defined')], [AL_HIS, AL_AOC, CDC(3120, 'Alsace'), S('https://www.vinsalsace.com/en/terroirs/terroir-genius/', 'Terroir genius', CIVA)]),
        'wine': 'Alsace or Vin d’Alsace: still white, rosé and red wines\n\nNatural alcohol, minimum: 9.5% vol for whites, 10% for rosés, 11% for reds. Total alcohol after enrichment, maximum: 15% vol for whites, 13% for rosés, 14.5% for reds.\n\nWines labelled Riesling must be dry: at most 6 g/L of fermentable sugar if the wine was enriched, otherwise at most 9 g/L, or 12 g/L when total acidity (as tartaric acid) is above 6 g/L. This rule does not apply to Riesling sold as Vendanges Tardives or Sélection de Grains Nobles, or with the name of a sub-region, commune or named site.',
        'link': 'One of the most northerly vineyards of France and Europe, Alsace lies in the Rhine valley, mainly on the eastern foot of the Vosges, in 119 communes of the Bas-Rhin and Haut-Rhin. It is 120 km long and often less than 1 km wide, from an outlying pocket near Cleebourg in the north, then from Marlenheim, level with Strasbourg, down to Thann, level with Mulhouse.\n\nThe vines grow on a row of foothills cut by deep valleys, mostly between 200 and 400 m, facing many directions.\n\nThe climate is semi-continental, with cold winters (January average 1.9 °C) and hot, dry summers (July average above 20 °C). Grapes ripen through warm days and cool nights. The Vosges shield the vineyard from ocean weather, and a foehn effect strengthens this in autumn: Colmar has 1,800 hours of sun a year, and the vineyard gets 500–650 mm of rain against about 2,000 mm on the summits.\n\nThe geology is complex. The sinking of the Rhine rift broke the land into a mosaic of small blocks separated by faults, so soils change over short distances.',
        'styles': {"Alsace / Vin d'Alsace blanc": 'White; often labelled with one grape variety, and then made only from it', "Alsace / Vin d'Alsace rosé": 'Rosé', "Alsace / Vin d'Alsace rouge": 'Red', 'Edelzwicker': 'White blend of varieties', 'Clairet / Schillerwein': 'Light, fresh red or rosé', 'Vendanges tardives': 'Late harvest: from over-ripe, hand-picked grapes, aged at least 18 months', 'Sélection de grains nobles': 'Noble-rot selection: sweet, from hand-picked grapes, aged at least 18 months'},
        'rule': {"Alsace / Vin d'Alsace blanc": 'One or more of Auxerrois, Chasselas, Gewürztraminer, Muscat, Pinot Blanc, Pinot Gris, Pinot Noir, Riesling and Sylvaner; Savagnin Rose only in Klevener de Heiligenstein', "Alsace / Vin d'Alsace rosé": '100% Pinot Noir', "Alsace / Vin d'Alsace rouge": '100% Pinot Noir', 'Edelzwicker': 'One or more of the grapes allowed for white Alsace', 'Clairet / Schillerwein': '100% Pinot Noir', 'Vendanges tardives': 'Gewürztraminer, Muscat, Pinot Gris or Riesling; the variety must be named', 'Sélection de grains nobles': 'Gewürztraminer, Muscat, Pinot Gris or Riesling; the variety must be named'},
        'note': 'Commune and named-site wines are not listed as styles. The 51 Alsace Grands Crus and Crémant d’Alsace are separate appellations.', 'more_src': [CDC(3120, 'Alsace')],
    },
}

# ---------------------------------------------------------------- Chunk 2: Saint-Émilion, Pomerol, Châteauneuf-du-Pape
BO = lambda uid, title: S(f'https://info.agriculture.gouv.fr/boagri/document_administratif-{uid}/telechargement', f'Cahier des charges: {title}', "INAO / Ministère de l'Agriculture (Bulletin officiel)")
SE_CDC = BO('2208c553-2ecb-4616-8577-5b7408762f09', 'Saint-Émilion (arrêté of 27 July 2023)')
CVSE = 'Conseil des Vins de Saint-Émilion'
SE_HIS = S('https://vins-saint-emilion.com/en/unesco-heritage/the-history-of-saint-emilion-winegrowing/', 'The history of Saint-Émilion winegrowing', CVSE)
SE_CLA = S('https://vins-saint-emilion.com/en/welcome-in-the-vineyard/saint-emilion-wine-classification/', 'Saint-Émilion wine classification', CVSE)
CIVB = 'Conseil Interprofessionnel du Vin de Bordeaux (CIVB)'
FCP = 'ODG Châteauneuf-du-Pape (Syndicat des Vignerons)'
CP_HIS = S('https://www.chateauneuf.com/appellation-chateauneuf-du-pape/histoire-chateauneuf-du-pape/', 'Histoire', FCP)


def fix_saint_emilion(d):
    """The EU register files the Saint-Émilion Grand Cru specification (attachment 5991) under plain Saint-Émilion.
    Take year, version and key rules from the right document, published by the ministry of agriculture."""
    d['classification']['spec_version'] = {'text': 'Cahier des charges approved by the arrêté of 27 July 2023 (JORF 9 August 2023)', 'year': 2023, 'sources': [SE_CDC],
        'note': 'The copy linked in the EU register under this name is the text of Saint-Émilion Grand Cru, so the ministry’s own copy is used here.'}
    d['styles']['rules'] = {'max_yield_hl_ha': 65.0, 'min_planting_density_vines_ha': 5500.0, 'irrigation': 'allowed',
        'yields': [{'wine': '', 'wine_en': 'all wines', 'base_hl_ha': 53.0, 'ceiling_hl_ha': 65.0}],
        'yields_source': {**SE_CDC, 'note': 'Version approved on 27 July 2023; later amendments may change these figures.'},
        'irrigation_rule': 'may_be_authorised_D645-5', 'irrigation_source': SE_CDC,
        'note': 'Aged until at least 31 March, and sold from 15 April, of the year after the harvest. Petit Verdot may be at most 10% of the vineyard and of the blend. Saint-Émilion Grand Cru, with stricter rules, is a separate appellation on the same land; the classified growths belong to it.'}


R.update({
    'fr-saint-emilion': {
        'year': (1936, 'AOC recognised by the decree of 14 November 1936. (The decree of 7 October 1954 created the separate Saint-Émilion Grand Cru.)', [SE_CDC, SE_HIS]),
        'body': CVSE,
        'history': ('Vines probably arrived with the Romans, and the poet Ausonius is thought to have lived here. The town takes its name from the monk Émilion, a hermit who died in the 8th century. In 1152 Eleanor of Aquitaine’s marriage brought the region under English rule; the Charter of Falaise of 1199 gave the town its rights and its council, the Jurade, and trade with England made the vineyard grow. The port of Libourne opened the way for shipping from 1269. English and Dutch demand doubled the vineyard in the early 18th century. In 1884 growers founded the first wine-growers’ union in France here.',
                    [('1199', 'Charter of Falaise; the Jurade is founded'), ('1884', 'First wine-growers’ union in France'), ('1931', 'First cooperative winery in the Bordeaux region'), ('1936', 'AOC Saint-Émilion'), ('1954', 'Saint-Émilion Grand Cru becomes an appellation of its own'), ('1955', 'First classification of the estates'), ('1999', 'UNESCO lists the Jurisdiction of Saint-Émilion as World Heritage')], [SE_CDC, SE_HIS, SE_CLA]),
        'wine': 'Saint-Émilion is a still, dry red wine.\n\nAnalysis: natural alcohol at least 11% vol; total alcohol after enrichment at most 13.5% vol. Wine sold in bulk or bottled holds at most 0.30 g/L of malic acid and at most 3 g/L of fermentable sugar (glucose and fructose). In wine sold in bulk, volatile acidity is at most 0.79 g/L, expressed as acetic acid, and total sulphur dioxide at most 140 mg/L.\n\nMerlot, by far the main variety, gives the wine its deep red colour, richness, complex aromas of red and black fruit, and suppleness, roundness and silky tannins.',
        'link': 'The area lies east of Libourne, around the town of Saint-Émilion: a limestone plateau above the Dordogne to the south, bounded by the Barbanne stream to the north. It covers eight communes and part of Libourne, in the Gironde.\n\nAlong the Dordogne valley stands a first line of steep slopes, cut by combes, valleys shaped like amphitheatres. The medieval limestone town was built in one of them, facing south. The rim of the plateau reaches 100 m.\n\nIn the middle lies a plateau of Tertiary starfish limestone (calcaire à astéries). Its soils vary: thin, light limestone soils west of the town, mostly thin clay-limestone to the east, and a rather thick silty clay cover in the centre. Around it, the soft rock called molasse du Fronsadais crops out on the slopes, steeper to the south and west, usually under limestone soils of clay and silt.\n\nIn the north-west the ground is sandy, with subsoils that are in places extremely rich in clay. Near Pomerol, on the Figeac terrace, there is a series of gravel ridges. In the south, by the Dordogne, lie gravels, sands and silts.\n\nStone has always been quarried here, leaving about 100 km of galleries under the town and its plateaus. Many serve as cellars: a constant 12 to 16 °C and the right humidity suit wine well.',
        'styles': {'Saint-Emilion': 'Dry red'},
        'rule': 'Mainly Cabernet Franc, Cabernet Sauvignon, Carmenère, Malbec (Cot) and Merlot, with Merlot by far the most used; Petit Verdot at most 10%',
        'note': 'Saint-Émilion Grand Cru is a separate appellation with a page of its own.', 'more_src': [SE_CDC], 'fix': [fix_saint_emilion],
    },
    'fr-pomerol': {
        'year': (1936, 'AOC recognised by the decree of 8 December 1936.', [CDC(3329, 'Pomerol')]),
        'body': CIVB,
        'history': ('Two Roman roads crossed the plateau, but the vineyard really grew from the 12th century, when the Knights Hospitaller of Saint John set up a house here. Its hospice was a stop for pilgrims to Santiago de Compostela. The Hundred Years’ War destroyed the vines. In the middle of the 18th century growers renewed the vineyard: a report of 7 May 1761 shows a Libourne merchant replacing white grapes with Malbec, Cabernet Franc and Merlot. After phylloxera, at the end of the 19th century, Merlot became dominant. Merchants from the Corrèze and the Libourne–Paris railway then carried the wines to northern France and Belgium.',
                    [('1761', 'Report describes a vineyard replanted with red grapes'), ('1900', 'Growers form the Syndicat Viticole et Agricole'), ('1928', 'Court ruling of 29 December sets the limits of the name'), ('1936', 'AOC Pomerol')], [CDC(3329, 'Pomerol')]),
        'wine': 'Pomerol is a still, dry red wine.\n\nAnalysis: natural alcohol at least 11% vol; total alcohol after enrichment at most 13.5% vol. Wine sold in bulk or bottled holds at most 0.30 g/L of malic acid and at most 2 g/L of fermentable sugar (glucose and fructose). In wine sold in bulk, volatile acidity, expressed as acetic acid, is at most 0.79 g/L until 31 July of the year after the harvest and at most 0.97 g/L after that; total sulphur dioxide is at most 140 mg/L.',
        'link': 'The area takes in the commune of Pomerol and the northern part of Libourne, in the north-east of the Gironde. It borders Saint-Émilion to the south-east, and the Barbanne stream separates it from Lalande-de-Pomerol to the north.\n\nThe land is rather flat and slopes gently towards the valley of the Isle, where that river meets the Dordogne. The Isle once wore away the older limestone completely, then left layers of gravel and sand from the Massif Central, in terraces running north to south. The high terrace, at 30 to 40 m, has reddened sand, grit and pebbles over clays rich in smectite. The middle terraces, at 20 to 25 m, hold sand, grit and pebbles in sandy clay. The slopes below carry sandy-clay and gravelly material washed down from above.\n\nThe climate is temperate and oceanic, with small swings in temperature, evened out further by the two rivers. Being in the north-east of the Gironde adds a continental touch: warmer summers and autumns, which help the grapes ripen.\n\nThe landscape is plain and even, covered in vines on gentle ground, dotted with châteaux and humbler houses of white limestone, under the spire of the village church.\n\nTwo Roman roads crossed the plateau. That period marks the start of wine drinking in Gaul and the planting of vines.',
        'styles': {'Pomerol': 'Dry red, aged until at least 1 November of the year after the harvest'},
        'rule': 'Cabernet Franc, Cabernet Sauvignon, Malbec (Cot), Merlot and Petit Verdot; no shares are set',
        'note': 'The grape list and ageing rule are from the cahier des charges. Pomerol has no official classification.', 'more_src': [CDC(3329, 'Pomerol')],
    },
    'fr-chateauneuf-du-pape': {
        'year': (1936, 'AOC recognised by the decree of 15 May 1936.', [CDC(3028, 'Châteauneuf-du-Pape')]),
        'body': FCP,
        'history': ('The vineyard probably goes back at least to the 11th century. It grew in the 14th century, when the popes lived in Avignon; John XXII (1316–1334) built the castle whose ruins still stand, and helped make the wine known. Trade took off in the 18th century, with wine sent across France and to Italy, Germany, England and the United States. In 1923 the growers and Baron Le Roy de Boiseaumarié formed a union to defend the name. In 1929 a court in Avignon fixed the area, the grapes, the minimum strength and the sorting of the harvest: a model for the French appellation system.',
                    [('1817', 'The village council bans mixing in grapes from elsewhere'), ('1870', 'Around this year, Joseph Ducos studies what each grape variety brings'), ('1923', 'First growers’ union, with Baron Le Roy'), ('1929', 'Avignon court ruling of 28 June sets the rules'), ('1936', 'AOC Châteauneuf-du-Pape'), ('1937', 'The embossed bottle is created')], [CDC(3028, 'Châteauneuf-du-Pape'), CP_HIS]),
        'wine': 'Châteauneuf-du-Pape is a still, dry wine, red or white.\n\nAnalysis: natural alcohol at least 12.5% vol; whites may not pass 14.5% vol total alcohol after enrichment. Fermentable sugar (glucose and fructose) is at most 3 g/L when natural alcohol is below 14% vol, and at most 4 g/L from 14% up. Reds hold at most 0.4 g/L of malic acid when bottled, at most 18.37 milliequivalents per litre of volatile acidity, and a modified colour intensity of at least 4.\n\nThe wines come from a list of eighteen grape varieties, often planted together in the same plot.',
        'link': 'The area lies in the Rhône corridor, on the left bank of the river, about 15 km north of Avignon and west of the Comtat Venaissin plain. It covers five communes of the Vaucluse: Bédarrides, Châteauneuf-du-Pape, Courthézon, Orange and Sorgues.\n\nIt rests on marine molasse, a soft Miocene rock, set against thick Urgonian limestone in the west, which forms a plateau at about 100 m. At the end of the Pliocene the Rhône covered this plateau with coarse deposits. These “Villafranchian terraces”, the emblem of Châteauneuf-du-Pape, are made of rounded stones from the Alps, often large and often in deep layers. The soils are stony, with many rounded pebbles in reddish clay. In the north-east the molasse comes to the surface as sandy soils (safres) and red sandstone.\n\nThe climate is Mediterranean, under the influence of the Mistral, a cold, dry north wind that clears the sky and cuts the rain to less than 650 mm a year. This is one of the driest parts of the Rhône valley, with about 2,800 hours of sun a year.\n\nThe vineyard probably goes back at least to the 11th century. It spread from the 14th century, when the popes settled in Avignon, above all under John XXII (1316–1334), who had the castle built and did much for the vineyard and the name of its wines.',
        'styles': {'Châteauneuf-du-Pape rouge': 'Dry red', 'Châteauneuf-du-Pape blanc': 'Dry white'},
        'rule': {'Châteauneuf-du-Pape rouge': 'Any of the 18 permitted varieties; Grenache dominates the vineyard (no shares are set)', 'Châteauneuf-du-Pape blanc': 'Mainly Grenache Blanc, Clairette and Roussanne (no shares are set)'},
        'note': 'The specification lists one set of 18 varieties for both colours.', 'more_src': [CDC(3028, 'Châteauneuf-du-Pape')],
    },
})

# ---------------------------------------------------------------- Chunk 3: Beaujolais, Côtes du Rhône, Muscadet
IBJ = 'Inter Beaujolais'
BJ_CDC = BO('fc518a15-dce5-4d62-b5f6-18cdbc38c8f2', 'Beaujolais (arrêté of 2 September 2022)')
IRH = 'Inter Rhône'
CR_CDC = S('https://syndicat-cotesdurhone.com//upload/article/file/cdccotesdurhone1-6b117ab866f2a.pdf', 'Cahier des charges: Côtes du Rhône (arrêté of 27 November 2026)', 'INAO / Ministère de l’Agriculture (Bulletin officiel), copy at the Syndicat des Côtes du Rhône')
CR_IR = S('https://www.vins-rhone.com/en/aoc-cotes-du-rhone', 'AOC Côtes du Rhône', IRH)
FVN = 'Fédération des Vins de Nantes'
MU_CDC = BO('e435f8dc-85b9-4172-ac00-637750581682', 'Muscadet (arrêté of 26 November 2025)')
MU_AOC = S('https://www.muscadet.fr/le-lien-au-terroir/', 'AOC, le lien au terroir', FVN)


def spec(src, text, year, density, yields, irrigation, note):
    """Version, yields and density from the current specification; the register's copies date from 2011."""
    def fix(d):
        d['classification']['spec_version'] = {'text': text, 'year': year, 'sources': [src], 'note': 'Later amendments may exist.'}
        r = {'max_yield_hl_ha': max(y[2] for y in yields), 'irrigation': irrigation,
             'yields': [{'wine': '', 'wine_en': w, 'base_hl_ha': a, 'ceiling_hl_ha': b} for w, a, b in yields],
             'yields_source': {**src, 'note': f'Version of {year}; later amendments may change these figures.'}, 'note': note}
        if density:
            r['min_planting_density_vines_ha'] = density
        d['styles']['rules'] = r
        if d.get('gaps'):  # the specification does give the colours; they are now in the style labels
            d['gaps']['items'] = [g for g in d['gaps']['items'] if g['what'] != 'Wine colour']
    return fix


R.update({
    'fr-beaujolais': {
        'year': (1937, 'AOC recognised by the decree of 12 September 1937.', [BJ_CDC]),
        'body': IBJ,
        'history': ('Vines were settled in the Lyon area by the 3rd century. Trade in Beaujolais wine grew in the 18th century, and the landscape of today took shape. In the 19th century the south made light, fruity wine for nearby Lyon, while the north made fuller wine that kept and travelled well. The first cooperatives opened at the end of the 1920s. Selling the new wine within weeks is an old habit here: bars in Paris and Lyon bought it straight from the press. In 1951 the authorities allowed some wines to be sold before 15 December, and Beaujolais Nouveau was officially born.',
                    [('1937', 'AOC Beaujolais'), ('1950', 'The best northern communes are grouped as Beaujolais Villages'), ('1951', 'Early sale of Beaujolais Nouveau is officially allowed'), ('1985', 'Beaujolais Nouveau goes on sale on the third Thursday of November')], [BJ_CDC]),
        'wine': 'Beaujolais: still, dry red, rosé and white wines.\n\nNatural alcohol, minimum: 10% vol for reds and rosés, 10.5% for whites. Total alcohol after enrichment, maximum: 12.5% vol for reds and rosés, 13% for whites.\n\nFinished wines hold at most 3 g/L of fermentable sugar (glucose and fructose); whites may reach 4 g/L when total acidity, expressed as sulphuric acid, is at least 2.7 g/L. Volatile acidity is at most 14.17 milliequivalents per litre. Reds hold at most 0.4 g/L of malic acid when bottled.',
        'link': 'The area lies on the eastern edge of the Massif Central, above the Saône valley. The vineyard runs for 55 km between Mâcon and Lyon and is 15 to 20 km wide, between the Saône plain and the Beaujolais hills, at 180 to 550 m. It covers 85 communes of the Rhône and 11 of the Saône-et-Loire. Beaujolais Villages comes from the northern half, from 30 communes of the Rhône and 8 of the Saône-et-Loire.\n\nTwo families of rock shape the landscape. In the north, ancient rocks form rounded hills: granite, porphyry, schist and old volcanic rock. They weather into acid, sandy or clay soils. In the south, younger limestone of the Triassic and Jurassic forms bolder, longer slopes, usually with deeper soils richer in clay. At the foot of the slopes lie old river terraces and material washed down from above.\n\nWhatever the rock, the slopes mostly face east and south.\n\nThe climate is a weakened oceanic one, with continental touches (summer storms, freezing winter fog) and southern ones (summer heat, most rain in autumn and spring). The Beaujolais hills shield the vines from the west wind. The foehn effect they create dries the air, with less cloud and rain. The wide Saône valley channels southern air, adds light and evens out temperatures.',
        'styles': {'Beaujolais rouge': 'Dry red', 'Beaujolais rosé': 'Dry rosé', 'Beaujolais blanc': 'Dry white', 'Beaujolais Villages': 'Red, rosé or white from listed communes in the north', 'Beaujolais primeur / Beaujolais nouveau': 'New wine: red or rosé, sold from the third Thursday of November', 'Beaujolais Supérieur': 'Red with a lower yield limit'},
        'rule': {'Beaujolais rouge': 'Gamay; other permitted grapes only as odd vines mixed in the plot (at most 15%), and two coloured Gamays at most 10%', 'Beaujolais rosé': 'Gamay; other permitted grapes only as odd vines mixed in the plot (at most 15%)', 'Beaujolais blanc': '100% Chardonnay', 'Beaujolais Villages': 'Red and rosé: Gamay, as above; white: 100% Chardonnay', 'Beaujolais primeur / Beaujolais nouveau': 'Gamay, as for red and rosé', 'Beaujolais Supérieur': 'Gamay, as for red'},
        'note': 'Villages, Nouveau and Supérieur are terms added to the name Beaujolais. The ten Beaujolais crus, such as Morgon and Fleurie, are separate appellations.', 'more_src': [BJ_CDC],
        'fix': [spec(BJ_CDC, 'Cahier des charges approved by the arrêté of 2 September 2022 (JORF 9 September 2022)', 2022, 5000.0,
                     [('white', 68.0, 75.0), ('red and rosé', 60.0, 65.0), ('Supérieur', 58.0, 63.0), ('Villages, white', 66.0, 73.0), ('Villages, red and rosé', 58.0, 63.0)], 'prohibited',
                     'Reds other than Nouveau are aged until at least 1 January and sold from 15 January of the year after the harvest.')],
    },
    'fr-cotes-du-rhone': {
        'year': (1937, 'AOC recognised by the decree of 19 November 1937.', [CR_CDC, CR_IR]),
        'body': IRH,
        'history': ('Greek settlers probably brought the first vines, around 600 BC. The Romans then built roads, towns and estates and planted the slopes. The name comes from “la Côte du Rhône”, a district on the river’s right bank around Uzès in the 15th century. In 1737 a royal ruling ordered the letters CDR and the vintage to be branded on barrels from about ten villages, to stop fraud. By the 19th century people spoke of the Côtes du Rhône, in the plural, for vineyards on both banks.',
                    [('1615', 'First limits on planting, to protect quality'), ('1650', 'Rules introduced to guarantee that the wine is authentic'), ('1737', 'Barrels must carry the letters CDR'), ('1937', 'AOC Côtes du Rhône')], [CR_CDC, CR_IR]),
        'wine': 'Côtes du Rhône: still red, rosé and white wines.\n\nReds hold at most 0.4 g/L of malic acid when bottled.\n\nFermentable sugar (glucose and fructose), maximum: 3 g/L when natural alcohol is at most 14% vol, 4 g/L above that; red Nouveau must stay below 2 g/L.\n\nVolatile acidity, maximum: 10.2 milliequivalents per litre for wines to be sold as primeur or nouveau; 14.28 for other whites, rosés and reds until 1 December of the year after the harvest.\n\nThe original table goes on with later stages and with colour rules; our copy of the text stops there.',
        'link': 'The area is the natural region of the Rhône valley. The river is its heart, and opened this important route. It stretches from Vienne to Avignon, on both banks, across six départements.\n\nIn the Tertiary the valley was an arm of the Mediterranean reaching up to Vienne. It left a chain of basins filled with sediment, open to the south and framed by older hills. After the sea withdrew, rain, wind and rivers carved the landscape of today: slopes and terraces. Soils are therefore very varied: on river terraces, on marl and soft limestone, or on eroded marl, sand, sandstone and molasse.\n\nIn the south the climate is Mediterranean, with hot, dry summers and little rain. In the north it is temperate continental, with about the same rainfall. Rain falls mostly in autumn and late winter. While the vines grow there are only rare summer storms, so the soil slowly dries out and growth slows, then stops.\n\nThe Mistral, an often violent and always drying north wind, blows 120 days a year on average. It clears the sky: sunshine always passes 2,500 hours a year. The mountains and hills along the valley act as a funnel and make it stronger.\n\nThe first vines were probably brought by Greek settlers 600 years before our era. At the request of Greek merchants, the Romans came to secure the country.',
        'styles': {'Côtes du Rhône rouge': 'Dry red', 'Côtes du Rhône rosé': 'Dry rosé', 'Côtes du Rhône blanc': 'Dry white', 'Côtes du Rhône primeur / nouveau': 'New wine: red or rosé, to drink within months'},
        'rule': {'Côtes du Rhône rouge': 'Main grapes Grenache, Syrah and Mourvèdre, together at least 60%. South of Montélimar: at least two varieties, always with Grenache', 'Côtes du Rhône rosé': 'Main grapes Grenache, Syrah and Mourvèdre; a blend of at least two varieties', 'Côtes du Rhône blanc': 'Main grapes Bourboulenc, Clairette, Grenache Blanc, Marsanne, Roussanne and Viognier; south of Montélimar they must make up most of the blend', 'Côtes du Rhône primeur / nouveau': 'As for red and rosé'},
        'note': 'Blending rules are from the specification of 27 November 2026. Côtes du Rhône Villages and the Rhône crus are separate appellations.', 'more_src': [CR_CDC],
        'fix': [spec(CR_CDC, 'Cahier des charges approved by the arrêté of 27 November 2026 (JORF 29 November 2026)', 2026, None, [('all wines', 51.0, 60.0)], 'allowed',
                     'Each vine may take up at most 2.5 m². White grapes may be at most 10% of the vineyard for reds and rosés.')],
    },
    'fr-muscadet': {
        'year': (1937, 'AOC recognised by the decree of 23 September 1937.', [MU_CDC, MU_AOC]),
        'body': FVN,
        'history': ('Wine has been made here since the first centuries of our era. Nantes, a sea port at the mouth of the Loire, shipped it to the British Isles and northern Europe, and Dutch merchants pushed growers towards white wine and brandy. The Melon grape came from Burgundy; the first written records of it under the name Muscadet date from the mid-17th century. The terrible winter of 1709 destroyed most of the vines. Melon, which stands frost better, was then planted on the best sites. War in 1793 and phylloxera from 1884 slowed its rise but did not stop it.',
                    [('1709', 'A harsh winter destroys most of the vineyard; Melon takes over'), ('1884', 'Phylloxera arrives'), ('1936', 'AOC Muscadet Sèvre et Maine and Muscadet Coteaux de la Loire'), ('1937', 'AOC Muscadet')], [CDC(3682, 'Muscadet'), MU_AOC]),
        'wine': 'Muscadet is a still, dry white wine.\n\nAnalysis: natural alcohol at least 9.5% vol; total alcohol after enrichment at most 12% vol. Fermentable sugar (glucose and fructose) is at most 5 g/L, and volatile acidity at most 10 milliequivalents per litre. Wines with 3 to 5 g/L of sugar must have a total acidity between 61 and 112 milliequivalents per litre.\n\nThe wines have delicate aromas, mostly fruity or floral, and freshness leads the balance on the palate.',
        'link': 'Vines on slopes and mounds alternate with hedged meadows in the valleys. The finest spots are marked by old windmills or folies nantaises, country houses built around Nantes by nobles and merchants in the 18th century. The vineyards lie mainly on slopes shaped by the Loire, the Sèvre and the Maine, the Goulaine marsh, the lake of Grandlieu and their streams, south and east of Nantes.\n\nClose to the Atlantic, the area belongs to Brittany by its history and to the Loire valley by its geography. It covers 81 communes of the Loire-Atlantique, Maine-et-Loire and Vendée.\n\nThe climate is oceanic. Temperatures vary little through the year, thanks to the ocean, the Loire estuary, the lake and the marsh. Winters are very mild and summers stay cool, with sea breezes. Rain is slightly short while the vines grow, so there is plenty of sun for this latitude, though the great autumn tides sometimes bring heavy showers.\n\nThe geology is complex: ancient granite and gabbro, and rocks changed by heat and pressure, such as gneiss, mica schist, eclogite and amphibolite, covered in places by clay and pebbly sand. Even so, the soils are mostly healthy brown ones, sandy and rich in stones.\n\nOnly slopes in open landscapes, planted mainly or traditionally with vines, are included, on soils that drain well, warm up easily, hold little water and are only moderately fertile.',
        'styles': {'Muscadet': 'Dry white'},
        'rule': 'Melon de Bourgogne; Chardonnay at most 10% of the vineyard',
        'note': 'Under the present rules plain Muscadet can no longer be labelled “sur lie” (aged on its lees): it must leave the lees by 15 December of the year after the harvest. The term belongs to Muscadet Sèvre et Maine, Coteaux de la Loire and Côtes de Grandlieu.', 'more_src': [MU_CDC],
        'fix': [spec(MU_CDC, 'Cahier des charges approved by the arrêté of 26 November 2025 (JORF 3 December 2025)', 2025, 5000.0, [('all wines', 70.0, 83.0)], 'prohibited',
                     'The wine must be separated from its fine lees by 15 December of the year after the harvest.')],
    },
})

# The article-by-article layer (data/somm) was read from the 2011 text: 100% Melon and a "sur lie" term, both since changed.
MU_SOMM = {'source': {'url': 'https://info.agriculture.gouv.fr/boagri/document_administratif-e435f8dc-85b9-4172-ac00-637750581682/telechargement',
            'publisher': 'INAO / Ministère de l’Agriculture (Bulletin officiel)',
            'title': 'Cahier des charges: Muscadet (arrêté of 26 November 2025)',
            'register_id': 'PDO-FR-A0497',
            'accessed': '2026-12-22'},
 'wines': [{'name': 'Muscadet',
            'name_en': 'White',
            'colour': 'white',
            'kind': 'still',
            'nose': 'fine, delicate aromas, mostly fruity or floral',
            'palate': 'balance led by freshness',
            'src': 'Les vins de l’appellation d’origine contrôlée « Muscadet » sont blancs et tranquilles. Ils […] présentent des arômes fins et délicats, le '
                   'plus souvent dans une série fruitée ou florale, et un équilibre gustatif dominé globalement par la fraîcheur.'}],
 'summary': 'Still white wines with fine, delicate fruity or floral aromas, led by freshness. They stay on their lees only briefly, which brings out the '
            'scents of fruit and flowers.',
 'shares': [{'wine': 'all wines',
             'basis': 'vineyard',
             'grapes': [{'name': 'melon B', 'role': 'principal'}, {'name': 'chardonnay B', 'role': 'accessory', 'max': 10}],
             'src': 'cépage principal : melon B ; cépage accessoire : chardonnay B. […] La proportion du cépage accessoire est inférieure ou égale à 10 % de '
                    'l’encépagement.',
             'others': 'Chardonnay at most 10% of the vineyard'}],
 'ladder': [{'term': 'Muscadet',
             'min_natural_alcohol': 9.5,
             'min_must_weight': {'value': 153, 'unit': 'g/l sugar'},
             'src': 'inférieure à 153 grammes par litre de moût. […] Les vins présentent un titre alcoométrique volumique naturel minimum de 9,5 %.'}],
 'notes': 'Read from the specification approved on 26 November 2025, which has no “sur lie” term for plain Muscadet. The fine lees must be removed by 15 '
          'December of the year after the harvest. 12% is a maximum after enrichment.'}


def fix_muscadet_somm():
    p = ROOT / 'data/somm/fr-muscadet.json'
    d = json.loads(p.read_text())
    d.update(MU_SOMM)
    p.write_text(json.dumps(d, ensure_ascii=False, separators=(',', ':')))


VIVC_NONE = lambda n, name: f'Not available: VIVC (passport {n}) records no DNA-confirmed parent varieties for {name}, only that it has a parent–offspring link to another variety.'
GRAPES = {
    'viognier': VIVC_NONE(13106, 'Viognier'),
    'semillon': VIVC_NONE(11480, 'Sémillon'),
    'muscat-a-petits-grains-blancs': VIVC_NONE(8193, 'Muscat Blanc à Petits Grains'),
    'cinsaut': VIVC_NONE(2672, 'Cinsaut'),
}
# colour mutations: not a cross, so there are no two parents to name (VIVC, read 2026-12-22)
MUTATIONS = {
    'pinot-gris': 'Pinot Noir',
    'gewuerztraminer': 'Savagnin Rose',
}

if __name__ == '__main__':
    for rid, x in R.items():
        p = f'data/regions/{rid}.json'
        d = load(p)
        y, note, src = x['year']
        d['classification']['year_created'] = {'value': y, 'unit': 'year', 'sources': src, 'note': note}
        d['classification']['governing_body'] = x['body']
        if 'history' in x:
            text, dates, src = x['history']
            d['history'] = {'text': text, 'key_dates': [{'year': int(a), 'event': b} for a, b in dates], 'sources': src}
        for k in ('wine', 'link'):
            t = d['official_texts'][k]
            t['text'], t['translated_by'] = x[k], 'editorial'
            for s in t['sources']:
                if s.get('note'):
                    s['note'] = re.sub(r'Machine translation \(Argos Translate, offline\) of the official French text;', 'Translated for this atlas from the official French text;', s['note'])
        if d.get('gaps'):
            d['gaps']['items'] = [g for g in d['gaps']['items'] if g['what'] != 'Year the name was first recognised']
            d['gaps']['checked'] = ACC
        for f in x.get('fix', []):
            f(d)
        (ROOT / p).write_text(json.dumps(english_months(d), ensure_ascii=False, indent=1))
        p = f'data/wines/{rid}.json'
        w = load(p)
        for s in w['styles']['list']:
            s['name_en'] = x['styles'][s['name']]
            s['grapes_rule'] = x['rule'][s['name']] if isinstance(x['rule'], dict) else x['rule']
            if x.get('drop_grapes'):
                s['grapes'] = []  # the rule line now gives the shares
        assert len(x['styles']) == len(w['styles']['list']), rid
        w['styles']['note'] = x['note'] + STYLE_TAIL
        w['styles']['sources'] = [s for s in w['styles']['sources'] if s['title'].startswith('Single document')] + x.get('more_src', [])
        (ROOT / p).write_text(json.dumps(w, ensure_ascii=False, separators=(',', ':')))
    for gid, note in GRAPES.items():
        p = f'data/grapes/{gid}.json'
        d = load(p)
        d['origin']['pedigree_note'] = note
        (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1))
    for gid, of in MUTATIONS.items():
        p = f'data/grapes/{gid}.json'
        d = load(p)
        d['origin']['mutation_of'] = of
        (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1))
    fix_muscadet_somm()
    print(len(R), 'regions,', len(GRAPES), 'grapes')
