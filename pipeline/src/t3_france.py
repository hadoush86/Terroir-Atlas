"""Tier 3-1 (23 Dec 2026): nine wine areas of the Loire, the Rhône and Languedoc.

Run after t2_west.py and before build_curated.py. Safe to run again: every value is set, not appended.
The French documents are the rule books of 2011 in the EU register. Crozes-Hermitage, Picpoul de Pinet and Minervois have no
such file there, so their pages rest on the INAO product pages (INAO keeps the French list of protected names).
"""
import json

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

SY, MA, RO = ('syrah', 'Syrah'), ('marsanne', 'Marsanne'), ('roussanne', 'Roussanne')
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
}

NAMES = {'fr-vouvray': ['vouvray sec', 'vouvray petillant', 'vouvray mousseux'], 'fr-pouilly-fume': ['pouilly fume', 'blanc fume', 'blanc fume de pouilly'],
         'fr-crozes-hermitage': ['crozes', 'crozes ermitage'], 'fr-saint-joseph': ['saint joseph', 'st joseph']}

# where the text on the land was read, for pages with no document in the EU register
LAND = {'fr-crozes-hermitage': [CZ_IR, CZ_WS]}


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
    names()
    print(len(R), 'regions')
