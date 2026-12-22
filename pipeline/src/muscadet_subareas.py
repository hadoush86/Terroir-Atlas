"""Muscadet's own-name areas on their current rules (22 Dec 2026).

Muscadet Sèvre et Maine, Coteaux de la Loire and Côtes de Grandlieu each got a new specification by an arrêté of 26 November
2025 (Bulletin officiel Agri, 11 December 2025); the EU register's copies date from 2011. Clisson, Gorges and Le Pallet are
complementary names inside the Sèvre et Maine text. The French quoted here is copied from those three texts ([…] marks a cut);
the English is a plain translation made for the atlas.
Safe to run again: every value is set, not appended. Run after spec_sommelier/build_regions/build_wines and batch6_france.
"""
import json
from batch6_france import ROOT, ACC, BO, FVN, STYLE_TAIL, load, spec, english_months

PAGE = {'sm': ('55d03fa0-d4a5-4687-81e0-55c6353e73e2', 'Muscadet Sèvre et Maine', 'JORF 29 November 2025', 'PDO-FR-A0494'),
        'cl': ('1c85e139-c8cd-4ce4-aa5e-22fc6f165a6d', 'Muscadet Coteaux de la Loire', 'JORF 29 November 2025', 'PDO-FR-A0495'),
        'cg': ('33ac9578-546c-4866-920e-fbd175089d7a', 'Muscadet Côtes de Grandlieu', 'JORF 3 December 2025', 'PDO-FR-A0496')}
SRC = {k: BO(uid, f'{name} (arrêté of 26 November 2025)') for k, (uid, name, _, _) in PAGE.items()}
VERSION = {k: f'Cahier des charges approved by the arrêté of 26 November 2025 ({jo})' for k, (_, _, jo, _) in PAGE.items()}
ORIG_NOTE = 'Published in the Bulletin officiel on 11 December 2025. Translated for this atlas from the official French text; the original is shown alongside.'

SURLIE_FR = 'Les vins bénéficiant de la mention « sur lie » présentent généralement un équilibre en bouche orienté davantage vers la rondeur, un bouquet olfactif plus complexe et ils peuvent présenter un léger perlant dû au gaz carbonique résiduel formé lors de la fermentation alcoolique.'
SURLIE_EN = 'Wines labelled “sur lie” (aged on their lees) are usually rounder on the palate, with a more complex nose. They can have a slight prickle, from carbon dioxide left over from fermentation.'
ANALYSIS_FR = 'Les vins présentent, après fermentation, une teneur maximale en sucres fermentescibles (glucose et fructose) de 3 grammes par litre. […] Les vins ne dépassent pas, après enrichissement, le titre alcoométrique volumique total de 12 %.'
ANALYSIS_EN = 'Analysis: fermentable sugar (glucose and fructose) is at most 3 g/L, and total alcohol after enrichment at most 12% vol.'
LEES_RULE = 'All the wines stay on their fine lees until at least 1 March after the harvest. “Sur lie” wines spend no more than one summer in tank or barrel and are bottled between 1 March after the harvest and 30 June of the second year after it.'
SURLIE_BOTTLE_FR = 'les vins susceptibles de bénéficier de la mention « sur lie » sont conditionnés en bouteilles dans l’aire géographique ou l’aire de proximité […] entre le 1er mars de l’année qui suit celle de la récolte et le 30 juin de la deuxième année qui suit celle de la récolte.'
SEVEN = 'Château-Thébaud, Clisson, Gorges, Goulaine, Monnières–Saint-Fiacre, Mouzillon–Tillières and Le Pallet'

REGIONS = {
    'fr-muscadet-sevre-et-maine': {
        'spec': 'sm', 'year': (1936, 'AOC recognised by the decree of 14 November 1936.'),
        'history': ('Saint Martin, the monk who founded the abbey of Vertou in the 6th century, was the first to organise vine growing on the slopes of the Sèvre and the Maine. Through the Middle Ages the vineyard spread along the stretches of these rivers that boats could use. From the 16th century, encouraged by the international merchants of Nantes, the Melon grape took hold for good. The name Muscadet first appears in 1635, on a lease kept in Gorges. The vineyard was wrecked in the wars of the Vendée in 1793–1794 and hit again by phylloxera, then replanted in rows. In 2023 about 390 growers worked some 6,000 hectares, and more than half of the wine was labelled “sur lie”.',
                    [(1635, 'The name Muscadet first appears, on a lease kept in Gorges'), (1793, 'The wars of the Vendée damage the vineyard (1793–1794)'), (1925, 'Growers around La Haie-Fouassière win a court case to use the name “Muscadet Grands Crus de Sèvre et Maine”'), (1936, 'AOC Muscadet Sèvre et Maine'), (1977, 'The rules for “sur lie” are set')]),
        'wine_fr': 'Les vins de l’appellation d’origine contrôlée « Muscadet Sèvre et Maine » sont blancs, secs et tranquilles. Ils présentent un équilibre gustatif subtil, entre rondeur et fraîcheur, et développent un bouquet complexe d’arômes à dominante fruitée ou florale. Ils sont conditionnés soigneusement en bouteilles pour préserver et amplifier l’expression de leur richesse aromatique.\n\n' + SURLIE_FR + ' […]\n\nUn élevage prolongé confère parfois aux vins une bonne aptitude au vieillissement, comme pour les vins bénéficiant d’une dénomination géographique complémentaire […]\n\n' + ANALYSIS_FR,
        'wine_en': 'Muscadet Sèvre et Maine is a still, dry white wine. Its balance is subtle, between roundness and freshness, with a complex bouquet that is mostly fruity or floral. It is bottled with care, to keep and bring out its aromas.\n\n' + SURLIE_EN + '\n\nLong ageing on the lees sometimes gives wines that keep well, such as those carrying one of the seven named-area labels.\n\n' + ANALYSIS_EN,
        'link_fr': 'Le vignoble de l’appellation d’origine contrôlée « Muscadet Sèvre et Maine » est caractérisé par un relief tourmenté lié à un réseau hydrographique particulièrement dense. A l’est de la ville de Nantes, sur les pentes qui surplombent la Loire et le marais de Goulaine, ou plus au sud sur les versants de la Sèvre, de la Maine et de leurs affluents, les parcelles de vigne occupent les coteaux et modèlent les paysages. Ce territoire constitue la partie centrale de la zone géographique de l’appellation d’origine contrôlée « Muscadet » et s’étend sur une partie des départements de la Loire-Atlantique, de Maine-et-Loire et de la Vendée.\n\nFortement influencé par la proximité de l’océan Atlantique, le climat de la zone géographique présente cependant quelques nuances. Ainsi, les températures hivernales, généralement très douces, sont particulièrement tempérées au nord, à proximité de la Loire et du marais de Goulaine […] ainsi que dans l’ouest de la zone […] Elles sont sensiblement plus froides vers le sud-est […] Les étés restent généralement frais sous l’effet des brises océaniques, avec des précipitations déficitaires et un ensoleillement important.\n\nLa structure géologique de la zone géographique montre une grande diversité de roches mises en place à l’ère Primaire : les micaschistes dominent au nord et au nord-est, associés, sur les pourtours du marais de Goulaine, à des gneiss entrecoupés de filons de roches vertes […] ; à l’est, se trouve un important massif de gabbros […] ; la partie occidentale de la zone géographique repose sur un substratum composé surtout d’orthogneiss, ainsi que de gneiss peu acides et d’une granodiorite […] ; au sud, une faille isole un massif de granite à gros grains […]\n\nDes sédiments sablo-argileux plus ou moins riches en galets recouvrent localement le socle primaire. Malgré leur diversité, ces formations sont le plus souvent à l’origine de sols bruns filtrants, sableux et caillouteux, parfois enrichis en argiles sur les sous-sols composés de gabbros.',
        'link_en': 'Many rivers and streams cut through this land, so the relief is broken. East of Nantes, vines cover the slopes above the Loire and the Goulaine marsh; further south they follow the sides of the Sèvre, the Maine and their streams. This is the central part of the Muscadet area, in parts of the Loire-Atlantique, Maine-et-Loire and Vendée.\n\nThe Atlantic is close and shapes the climate, with some differences. Winters are generally very mild, above all in the north, near the Loire and the Goulaine marsh, and in the west. They are clearly colder towards the south-east. Summers usually stay cool thanks to sea breezes, with little rain and plenty of sun.\n\nThe rocks are old and varied. Mica schist leads in the north and north-east, with gneiss and veins of green rock around the Goulaine marsh. A large mass of gabbro lies in the east. The west rests mostly on gneiss and granodiorite, and a fault in the south marks off a block of coarse-grained granite.\n\nSandy clay with pebbles covers the old rock in places. Even so, the soils are mostly brown, sandy and stony, and drain well; over gabbro they can hold more clay.',
        'styles': [('Muscadet Sèvre et Maine', 'Dry white, aged on its fine lees until at least 1 March after the harvest'),
                   ('Muscadet Sèvre et Maine sur lie', 'Dry white, still on its lees when bottled, between 1 March after the harvest and 30 June of the second year after it')]
                  + [(f'Muscadet Sèvre et Maine {n}', f'Dry white from the {n} area, aged on its lees until at least 1 October of the second year after the harvest')
                     for n in ('Château-Thébaud', 'Clisson', 'Gorges', 'Goulaine', 'Monnières – Saint-Fiacre', 'Mouzillon – Tillières', 'Le Pallet')],
        'note': 'Melon is the only grape allowed. Seven complementary geographical names have stricter rules of their own; the atlas has a boundary and a page for three of them (Clisson, Gorges and Le Pallet).',
        'yields': [('Muscadet Sèvre et Maine, with or without “sur lie”', 55.0, 66.0), ('the seven complementary geographical names', 45.0, 50.0)],
        'rules_note': LEES_RULE + f' Wines from {SEVEN} stay on their lees until at least 1 October of the second year after the harvest, are bottled at the winery where they were made, and are sold from the 60th day after bottling.',
        'somm': {
            'wines': [{'name': 'Muscadet Sèvre et Maine', 'name_en': 'White', 'colour': 'white', 'kind': 'still', 'nose': 'complex bouquet, mostly fruity or floral', 'palate': 'dry; a subtle balance between roundness and freshness',
                       'src': 'Ils présentent un équilibre gustatif subtil, entre rondeur et fraîcheur, et développent un bouquet complexe d’arômes à dominante fruitée ou florale.'}, 'SURLIE',
                      'DGC'],
            'summary': 'Dry, still whites from Melon alone, balanced between roundness and freshness, with mostly fruity or floral aromas. Wines aged “sur lie” are rounder and can have a slight prickle.',
            'ladder': ['BASE', 'CRU']}},
    'fr-muscadet-coteaux-de-la-loire': {
        'spec': 'cl', 'year': (1936, 'AOC recognised by the decree of 14 November 1936.'),
        'history': ('Vines have grown at Nantes since the first centuries of our era, and spread along the Loire and its tributaries in the Middle Ages. Abbey records of the 11th and 12th centuries mention them on the slopes of Varades, Oudon, Ancenis and Saint-Florent-le-Vieil. A real trade began in the 16th century, to supply the Dutch merchants of Nantes. Melon settled in the region then, and was called Muscadet by the middle of the 17th century. The port of Ancenis shipped the wines to Nantes, and being grown downstream of the customs barrier they were taxed less than wines from further up the river. After phylloxera the vineyard was replanted in rows. In 2023 it covered about 95 hectares, worked by some 24 growers, and most of the wine was labelled “sur lie”.',
                    [(1936, 'AOC Muscadet Coteaux de la Loire'), (1977, 'The rules for “sur lie” are set')]),
        'wine_fr': 'Les vins de l’appellation d’origine contrôlée « Muscadet Coteaux de la Loire » sont blancs, secs et tranquilles. Ils présentent des arômes délicats, souvent à dominante florale, avec parfois quelques notes minérales, ainsi qu’un équilibre gustatif globalement orienté vers la fraîcheur. Un élevage prolongé peut leur conférer davantage de richesse en bouche et une bonne aptitude au vieillissement. Ils sont soigneusement conditionnés en bouteilles pour préserver et amplifier l’expression de leur richesse aromatique.\n\n' + SURLIE_FR + ' […]\n\n' + ANALYSIS_FR.replace('fermentation, une', 'fermentation une'),
        'wine_en': 'Muscadet Coteaux de la Loire is a still, dry white wine. Its aromas are delicate, often floral, sometimes with a mineral note, and freshness leads the balance on the palate. Longer ageing can make it richer and help it keep well. It is bottled with care, to keep and bring out its aromas.\n\n' + SURLIE_EN + '\n\n' + ANALYSIS_EN,
        'link_fr': 'Le vignoble de l’appellation d’origine contrôlée « Muscadet Coteaux de la Loire » est essentiellement implanté sur les coteaux primaires de la Loire, ou s’éloigne parfois légèrement du fleuve pour occuper les versants de ses affluents, dont les principaux sont la Divatte, l’Èvre et l’Erdre. La zone géographique est caractérisée par un relief accentué, avec des pentes régulièrement comprises entre 5 % et 10 %. Elle se situe à l’est de la ville de Nantes et constitue la partie la plus orientale de la zone géographique plus large de l’appellation d’origine contrôlée « Muscadet ». Elle s’étend sur une partie des départements de la Loire-Atlantique et de Maine-et-Loire. […]\n\nLa zone géographique bénéficie d’un climat océanique particulièrement doux et tempéré. […] La pénétration des brises océaniques est facilitée par l’orientation sud-ouest / nord-est du cours du fleuve, qui coïncide avec l’axe des vents dominants. Pour ces mêmes raisons, les précipitations sont sensiblement plus faibles sur les bords de la Loire que sur les plateaux situés à quelques kilomètres. Par conséquent, l’ensoleillement estival est important pour cette latitude […]\n\nLe sous-sol de la zone géographique est composé essentiellement de roches métamorphiques, surtout des micaschistes, avec davantage de gneiss à l’ouest et de schistes à l’est. Ces roches, le plus souvent désagrégées ou peu altérées, portent des sols bruns particulièrement superficiels constitués d’une forte proportion d’éléments grossiers, sables ou cailloux. Naturellement bien drainés, ces sols se réchauffent rapidement au printemps.',
        'link_en': 'Most of the vines stand on the old slopes of the Loire itself. Some lie a little way from the river, on the sides of its tributaries, mainly the Divatte, the Èvre and the Erdre. The relief is marked, with slopes regularly between 5% and 10%. The area lies east of Nantes, in parts of the Loire-Atlantique and Maine-et-Loire, and is the easternmost part of Muscadet.\n\nThe oceanic climate is especially mild. The river runs from north-east to south-west, in line with the main winds, and lets sea breezes reach far inland. Less rain falls beside the Loire than on the plateaus a few kilometres away, so summers are sunny for this latitude.\n\nBelow lie rocks changed by heat and pressure, above all mica schist, with more gneiss in the west and more schist in the east. They carry very shallow brown soils with a lot of sand and stones, which drain well and warm up quickly in spring.',
        'styles': [('Muscadet Coteaux de la Loire', 'Dry white, aged on its fine lees until at least 1 March after the harvest'),
                   ('Muscadet Coteaux de la Loire sur lie', 'Dry white, still on its lees when bottled, between 1 March after the harvest and 30 June of the second year after it')],
        'note': 'Melon is the only grape allowed.', 'yields': [('all wines', 55.0, 66.0)], 'rules_note': LEES_RULE,
        'somm': {
            'wines': [{'name': 'Muscadet Coteaux de la Loire', 'name_en': 'White', 'colour': 'white', 'kind': 'still', 'nose': 'delicate aromas, often floral, sometimes with mineral notes', 'palate': 'dry; balance led by freshness; longer ageing can add richness',
                       'src': 'Ils présentent des arômes délicats, souvent à dominante florale, avec parfois quelques notes minérales, ainsi qu’un équilibre gustatif globalement orienté vers la fraîcheur. Un élevage prolongé peut leur conférer davantage de richesse en bouche et une bonne aptitude au vieillissement.'}, 'SURLIE'],
            'summary': 'Dry, still whites from Melon alone, with delicate, often floral aromas and a fresh balance. Wines aged “sur lie” are rounder and can have a slight prickle.',
            'pairings': [{'dish': 'Seafood', 'src': 'Ils font merveille avec les fruits de mer'}, {'dish': 'Fish in beurre blanc, a butter sauce created on the banks of the Loire in the 19th century', 'src': 'et plus encore avec les poissons « au beurre blanc » dont la recette a été créée sur les rives du fleuve au XIXème siècle.'}],
            'ladder': ['BASE']}},
    'fr-muscadet-cotes-de-grandlieu': {
        'spec': 'cg', 'year': (1994, 'AOC recognised by the decree of 29 December 1994.'),
        'history': ('In the Middle Ages the salt route from the bay of Bourgneuf and Noirmoutier already passed the lake of Grandlieu to pick up wine, and trade with Ireland and the Celtic lands went on from there. The abbeys of Buzay and Villeneuve extended the vineyard. From the 14th century the northern European fleets in the bay of Bourgneuf made it a commercial one, and in the 16th century Dutch merchants asked for white wine. Melon settled in the region then, and was called Muscadet by the middle of the 17th century. The village of Saint-Philbert alone had up to 750 hectares of vines under the Second Empire. The best sites became AOC Muscadet in 1937; growers asked for a name of their own in 1955 and again in 1979, and got it in 1994. In 2023 about 30 growers worked some 220 hectares.',
                    [(1937, 'The best sites are recognised as AOC Muscadet'), (1955, 'Growers first ask for their own AOC'), (1994, 'AOC Muscadet Côtes de Grandlieu')]),
        'wine_fr': 'Les vins de l’appellation d’origine contrôlée « Muscadet Côtes de Grandlieu » sont des vins blancs tranquilles secs. Ils présentent des arômes intenses à dominante fruitée, agrémentés parfois de notes iodées, et un équilibre gustatif globalement orienté vers la fraîcheur. Un élevage prolongé peut leur conférer davantage de richesse en bouche et une bonne aptitude au vieillissement. Ils sont soigneusement conditionnés en bouteilles pour préserver et amplifier l’expression de leur richesse aromatique.\n\n' + SURLIE_FR + ' […]\n\n' + ANALYSIS_FR.replace('fermentation, une', 'fermentation une'),
        'wine_en': 'Muscadet Côtes de Grandlieu is a still, dry white wine. Its aromas are intense and mostly fruity, sometimes with a hint of iodine, like sea air, and freshness leads the balance on the palate. Longer ageing can make it richer and help it keep well. It is bottled with care, to keep and bring out its aromas.\n\n' + SURLIE_EN + '\n\n' + ANALYSIS_EN,
        'link_fr': 'Le vignoble de l’appellation d’origine contrôlée « Muscadet Côtes de Grandlieu » est essentiellement localisé sur les coteaux qui ceinturent le lac de Grandlieu et sur les flancs des cours d’eau qui l’alimentent, dont les rivières Logne, Boulogne et Ognon, ainsi que sur les versants de l’Acheneau qui lui sert d’exutoire et rejoint l’estuaire de la Loire entre Nantes et Saint-Nazaire. La zone géographique s’étend sur une partie du territoire des départements de la Loire-Atlantique et de la Vendée, au sud de la ville de Nantes, non loin des rives de l’océan Atlantique. Elle constitue la partie la plus occidentale de la zone géographique de l’appellation d’origine contrôlée « Muscadet ». […]\n\nLa zone géographique bénéficie d’un climat océanique particulièrement tempéré, avec des amplitudes thermiques très réduites sur l’année, compte tenu de la proximité du littoral. En hiver, le lac de Grandlieu constitue la plus vaste étendue d’eau douce de France métropolitaine et contribue à accentuer la douceur de l’air, réduisant fortement la fréquence des gelées. L’absence de tout relief significatif entre la côte et le vignoble favorise une circulation rapide des entrées maritimes porteuses de nuages, induisant alors une faible pluviométrie au sein de la zone géographique et un ensoleillement plus important qu’à l’intérieur des terres. […]\n\nL’ossature géologique de la zone géographique est composée surtout de roches métamorphiques, micaschistes et gneiss principalement, ainsi que de larges filons de roches basiques, amphibolites, éclogites et prasinites. Dans les zones basses, situées au pourtour du lac de Grandlieu, le socle primaire est parfois recouvert de sédiments tertiaires, composés surtout de sables avec une proportion variable d’argiles et de galets. Les sols qui se développent sur ces différentes formations sont en général des sols bruns sains, portants et filtrants.',
        'link_en': 'The vines grow mainly on the slopes around the lake of Grandlieu and along the rivers that feed it, among them the Logne, the Boulogne and the Ognon. They also line the Acheneau, which drains the lake towards the Loire estuary. The area lies south of Nantes, close to the Atlantic, in parts of the Loire-Atlantique and Vendée. It is the westernmost part of Muscadet.\n\nSo near the coast, temperatures change very little through the year. In winter the lake is the largest body of fresh water in mainland France; it makes the air milder and frosts much rarer. No real hills stand between the sea and the vines, so clouds pass quickly, leaving little rain and more sun than further inland.\n\nThe bedrock is mostly mica schist and gneiss, with wide veins of dark rocks such as amphibolite and eclogite. Low ground around the lake is covered in places by younger sand with some clay and pebbles. The soils are generally healthy, firm brown ones that drain well.',
        'styles': [('Muscadet Côtes de Grandlieu', 'Dry white, aged on its fine lees until at least 1 March after the harvest'),
                   ('Muscadet Côtes de Grandlieu sur lie', 'Dry white, still on its lees when bottled, between 1 March after the harvest and 30 June of the second year after it')],
        'note': 'Melon is the only grape allowed.', 'yields': [('all wines', 55.0, 66.0)], 'rules_note': LEES_RULE,
        'somm': {
            'wines': [{'name': 'Muscadet Côtes de Grandlieu', 'name_en': 'White', 'colour': 'white', 'kind': 'still', 'nose': 'intense, mostly fruity aromas, sometimes with iodine notes', 'palate': 'dry; balance led by freshness; longer ageing can add richness',
                       'src': 'Ils présentent des arômes intenses à dominante fruitée, agrémentés parfois de notes iodées, et un équilibre gustatif globalement orienté vers la fraîcheur. Un élevage prolongé peut leur conférer davantage de richesse en bouche et une bonne aptitude au vieillissement.'}, 'SURLIE'],
            'summary': 'Dry, still whites from Melon alone, with intense, mostly fruity aromas, sometimes a hint of iodine, and a fresh balance. Wines aged “sur lie” are rounder and can have a slight prickle.',
            'pairings': [{'dish': 'Shellfish, crustaceans, fish and other seafood', 'src': 'la fraîcheur des vins se marie harmonieusement avec les coquillages, les crustacés, les poissons et tous les produits de la mer.'}],
            'ladder': ['BASE']}},
}

# name: (wine FR, wine EN, nose, palate, summary, land FR, land EN, history)
DGC = {
    'Clisson': {
        'wine_fr': '« Clisson », dont les vins sont caractérisés généralement par une bouche très concentrée et par des arômes intenses, surtout fruités (fruits mûrs, fruits cuits)',
        'wine_en': 'Wines from Clisson are generally very concentrated on the palate, with intense and mostly fruity aromas of ripe and cooked fruit.',
        'nose': 'intense, mostly fruity aromas: ripe fruit, cooked fruit', 'palate': 'very concentrated',
        'summary': 'Dry, still whites from Melon alone, very concentrated, with intense aromas of ripe and cooked fruit. They spend a long time on their lees.',
        'link_fr': 'au sud, une faille isole un massif de granite à gros grains caractéristique de la zone géographique de la dénomination géographique complémentaire « Clisson ». […]\n\n« Clisson », où les interactions entre un climat relativement tardif, des sols sableux peu profonds hérités du granite, des pentes marquées sur les versants de la Sèvre ou de la Maine et des pratiques orientées vers la recherche de fortes maturités et d’élevages longs sur les lies fines de vinification, apportent aux vins leur richesse en bouche et leurs arômes fruités caractéristiques',
        'link_en': 'In the south of Sèvre et Maine, a fault marks off a block of coarse-grained granite: this is the land of Clisson.\n\nGrapes ripen fairly late here. The soils are sandy and shallow, formed from the granite, and the slopes along the Sèvre and the Maine are marked. Growers look for very ripe grapes and age the wines for a long time on their fine lees. Together this gives the wines their rich palate and typical fruity aromas.'},
    'Gorges': {
        'wine_fr': '« Gorges », dont les vins se distinguent, le plus souvent, par leur puissante attaque en bouche, soutenue par l’acidité et l’amertume, et par des arômes minéraux ou mentholés',
        'wine_en': 'Wines from Gorges usually stand out for a powerful first impression on the palate, carried by acidity and bitterness, and for mineral or menthol aromas.',
        'nose': 'mineral or menthol aromas', 'palate': 'powerful attack, carried by acidity and bitterness',
        'summary': 'Dry, still whites from Melon alone, with a powerful, lively palate and mineral or menthol aromas. They spend a long time on their lees.',
        'link_fr': 'à l’est, se trouve un important massif de gabbros, qui constitue l’ossature géologique de la dénomination géographique complémentaire « Gorges » […]\n\n« Gorges », dont les sols argileux formés par l’altération des gabbros et le climat local relativement tardif, couplés à des usages visant à récolter les raisins avant complète maturité technologique puis à élever les vins longuement en milieu réducteur sur leurs lies fines de vinification, sont à l’origine du caractère vif des vins en bouche et de leur minéralité très fraîche au nez',
        'link_en': 'Gorges stands on a large mass of gabbro, a dark, coarse-grained rock, in the east of Sèvre et Maine.\n\nThe gabbro has broken down into clay soils, and the local climate is fairly late. Growers pick before the grapes are fully ripe, then age the wines for a long time on their fine lees, away from air. This gives the lively palate and the very fresh, mineral nose.',
        'history': ('The name Muscadet first appears in 1635, on a lease kept in Gorges.', [(1635, 'The name Muscadet first appears, on a lease kept in Gorges')])},
    'Le Pallet': {
        'wine_fr': '« Le Pallet », dont les vins se différencient fréquemment par leur équilibre suave en bouche et par leur bouquet aromatique très fin, dominé par la composante florale',
        'wine_en': 'Wines from Le Pallet often differ by their smooth balance on the palate and their very fine bouquet, in which floral notes lead.',
        'nose': 'very fine bouquet, led by floral notes', 'palate': 'smooth balance',
        'summary': 'Dry, still whites from Melon alone, smooth on the palate, with a very fine, mostly floral bouquet. They spend a long time on their lees.',
        'link_fr': 'au centre de la zone géographique, la dénomination géographique complémentaire « Le Pallet » est située dans un secteur où les roches sont peu altérées et fortement fissurées […]\n\n« Le Pallet », où la longue tradition viticole et la cohésion des producteurs ont permis d’asseoir un savoir-faire qui exploite au mieux le potentiel de raisins récoltés à pleine maturité sur des sols caillouteux et fissurés, déterminant l’harmonie gustative des vins et la finesse de leurs arômes floraux.',
        'link_en': 'Le Pallet lies in the centre of Sèvre et Maine, where the rock is little weathered and full of cracks.\n\nWine has long been made here and the growers work closely together. They pick fully ripe grapes on stony, cracked ground, which gives the wines their harmony and fine floral aromas.'},
}

SURLIE = {'name': 'sur lie', 'name_en': 'White, sur lie', 'colour': 'white', 'kind': 'still', 'nose': 'more complex', 'palate': 'rounder, sometimes with a slight prickle from natural carbon dioxide', 'src': SURLIE_FR}
DGC_ALL = {'name': 'complementary geographical names', 'name_en': 'White, the seven named areas', 'colour': 'white', 'kind': 'still', 'nose': 'rich bouquet', 'palate': 'long lees ageing; the wines can keep well',
           'src': 'Un élevage prolongé confère parfois aux vins une bonne aptitude au vieillissement, comme pour les vins bénéficiant d’une dénomination géographique complémentaire […] préserver leur riche bouquet aromatique'}
BASE = lambda name: {'term': name + ', with or without “sur lie”', 'min_natural_alcohol': 10, 'min_must_weight': {'value': 161, 'unit': 'g/l sugar'}, 'release': 'from 8 March of the year after the harvest',
                     'src': '161 […] titre alcoométrique volumique naturel minimum de […] 10 % […] mis en marché à destination du consommateur à partir du 8 mars de l’année qui suit celle de la récolte.'}
CRU = lambda term: {'term': term, 'min_natural_alcohol': 11, 'min_must_weight': {'value': 178, 'unit': 'g/l sugar'}, 'release': 'from the 60th day after bottling, once aged on the lees until at least 1 October of the second year after the harvest',
                    'src': 'Dénominations géographiques complémentaires « Château-Thébaud », « Clisson », « Gorges », « Goulaine », « Monnières – Saint-Fiacre », « Mouzillon – Tillières » et « Le Pallet » : 178 […] 11 % […] élevage sur leurs lies fines de vinification au moins jusqu’au 1er octobre de la 2ème année qui suit celle de la récolte […] mis en marché à destination du consommateur à partir du 60ème jour qui suit celui du conditionnement.'}
SHARES = [{'wine': 'all wines', 'grapes': [{'name': 'melon B', 'min': 100}], 'basis': 'blend', 'src': 'Les vins sont issus du seul cépage melon B.'}]
DGC_NOTE = ('The wine stays on its fine lees until at least 1 October of the second year after the harvest, and is bottled at the winery where it was made. Vines count from their fifth year after planting. '
            'A plot may carry at most 7,000 kg of grapes per hectare, against 10,000 for Sèvre et Maine as a whole.')


def text(key, en, fr):
    return {'text': en, 'original': fr, 'lang': 'fr', 'machine_translated': True, 'translated_by': 'editorial', 'sources': [{**SRC[key], 'note': ORIG_NOTE}]}


def write(p, d, indent=None):
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, **({'indent': 1} if indent else {'separators': (',', ':')})))


def somm(rid, key, wines, summary, ladder, pairings=None, notes=None):
    """One data/somm file in the shape spec_sommelier.py writes, and its flags in the index."""
    uid, name, _, reg = PAGE[key]
    d = {'id': rid, 'source': {k: SRC[key][k] for k in ('url', 'publisher', 'title', 'accessed')} | {'register_id': reg},
         'about': 'Read from the official text named in source; each entry quotes the words it rests on (src). Colours, kinds and English renderings were added by reading those words.',
         'wines': wines, 'summary': summary, **({'pairings': pairings} if pairings else {}), 'shares': SHARES, 'ladder': ladder, 'notes': notes}
    write(f'data/somm/{rid}.json', d)
    return 'tsl' + ('p' if pairings else '')


if __name__ == '__main__':
    flags, wix = {}, load('data/web/wines.json')
    for rid, x in REGIONS.items():
        k, name = x['spec'], PAGE[x['spec']][1]
        d = load(f'data/regions/{rid}.json')
        y, note = x['year']
        d['classification']['year_created'] = {'value': y, 'unit': 'year', 'sources': [SRC[k]], 'note': note}
        d['classification']['governing_body'] = FVN
        t, dates = x['history']
        d['history'] = {'text': t, 'key_dates': [{'year': a, 'event': b} for a, b in dates], 'sources': [SRC[k]]}
        d['official_texts'].update(wine=text(k, x['wine_en'], x['wine_fr']), link=text(k, x['link_en'], x['link_fr']))
        spec(SRC[k], VERSION[k], 2025, 5000.0, x['yields'], 'prohibited', x['rules_note'])(d)
        if d.get('gaps'):
            d['gaps']['items'] = [g for g in d['gaps']['items'] if g['what'] != 'Year the name was first recognised']
            if not d['gaps']['items'] and not d['gaps']['checks']:
                del d['gaps']
        write(f'data/regions/{rid}.json', english_months(d), True)
        w = load(f'data/wines/{rid}.json')
        w['styles']['list'] = [{'name': n, 'name_en': en, 'colour': 'white', 'kinds': ['still'], 'grapes': [{'id': 'melon', 'name': 'Melon'}], 'grapes_rule': 'Melon only'} for n, en in x['styles']]
        w['styles']['note'] = x['note'] + STYLE_TAIL
        w['styles']['sources'] = [SRC[k]]
        write(f'data/wines/{rid}.json', w)
        wix[rid]['s'] = len(x['styles'])
        s = x['somm']
        flags[rid] = somm(rid, k, [{'SURLIE': SURLIE, 'DGC': DGC_ALL}.get(v, v) if isinstance(v, str) else v for v in s['wines']], s['summary'],
                          [BASE(name) if v == 'BASE' else CRU(SEVEN) for v in s['ladder']], s.get('pairings'),
                          'Read from the specification approved on 26 November 2025. ' + LEES_RULE + ' 12% is a maximum after enrichment.')
    for name, x in DGC.items():
        rid = 'fr-muscadet-sevre-et-maine-' + name.lower().replace(' ', '-')
        d = load(f'data/regions/{rid}.json')
        cl = d['classification']
        cl['year_created'] = {'value': None, 'note': 'The current specification (November 2025) names this area but does not say when the name was first recognised.'}
        if 'history' in x:
            t, dates = x['history']
            d['history'] = {'text': t, 'key_dates': [{'year': a, 'event': b} for a, b in dates], 'sources': [SRC['sm']]}
        d.setdefault('styles', {})['sources'] = [SRC['sm']]
        spec(SRC['sm'], VERSION['sm'], 2025, 5000.0, [('all wines', 45.0, 50.0)], 'prohibited', DGC_NOTE)(d)
        common = 'Un élevage prolongé confère parfois aux vins une bonne aptitude au vieillissement, comme pour les vins bénéficiant d’une dénomination géographique complémentaire : […] '
        d['official_texts'] = {'wine': text('sm', 'These are still, dry white wines. ' + x['wine_en'] + ' Long ageing on the lees can help them keep well.\n\n' + ANALYSIS_EN,
                                            'Les vins de l’appellation d’origine contrôlée « Muscadet Sèvre et Maine » sont blancs, secs et tranquilles. […] ' + common + x['wine_fr'] + ' […]\n\n' + ANALYSIS_FR),
                               'link': text('sm', x['link_en'], x['link_fr'])}
        write(f'data/regions/{rid}.json', d, True)
        flags[rid] = somm(rid, 'sm', [{'name': f'Muscadet Sèvre et Maine {name}', 'name_en': 'White', 'colour': 'white', 'kind': 'still', 'nose': x['nose'], 'palate': 'dry; ' + x['palate'], 'src': x['wine_fr']}],
                          x['summary'], [CRU(f'Muscadet Sèvre et Maine {name}')], None, 'Read from the Muscadet Sèvre et Maine specification approved on 26 November 2025, which sets the rules for this name. 12% is a maximum after enrichment.')
    write('data/web/wines.json', wix)
    ix = load('data/web/somm.json')
    ix['regions'] = dict(sorted({**ix['regions'], **flags}.items()))
    v = ix['regions'].values()
    ix['counts'] = {'regions': len(v), **{n: sum(f in x for x in v) for n, f in (('tasting', 't'), ('shares', 's'), ('ladder', 'l'), ('pairings', 'p'))}}
    write('data/web/somm.json', ix)
    print(len(flags), 'Muscadet areas;', ix['counts'])
