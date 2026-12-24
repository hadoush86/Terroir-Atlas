"""Food, serving temperature, taste, glass and a few other rows that used to rest on a shop, a producer or a wine guide.

Asked for on 24 Dec 2026: every such row gets an official page, a labelled general guide, or an honest "Not available".
Three kinds of row:
  own(text, source …)     a fact about this region, in our own words, from the page named beside it
  trim(text, source …)    the old row cut back to what its good sources say: apply() keeps those, with their own reading dates,
                          and drops the shop, producer and wine guide pages; like='area' also takes the good sources of that row
  guide(text, source …)   general advice by grape or by kind of wine; the page shows it with the label "general guide"
Food advice comes with the tags used by the food filter (FOOD_TAGS in build_curated.py); a page whose row changes gets new tags.
"""
import copy

ACC = '2026-12-24'


def S(url, title, publisher, tier='official'): return {'url': url, 'title': title, 'publisher': publisher, 'accessed': ACC, 'tier': tier}
def own(text, *src): return {'text': text, 'src': list(src)}
def guide(text, *src): return {'text': text, 'src': list(src), 'general': True}
def trim(text, *src, like='', drop=()): return {'text': text, 'src': list(src), 'trim': True, 'like': like, 'drop': drop}
def none(text): return {'na': 'Not available: ' + text}


# ---------------------------------------------------------------- general guides
BIVB_T = S('https://www.bourgogne-wines.com/tips-and-tastings/choosing-and-serving-wine/serving-wine/what-temperature/serving-temperature-revealing-aromas,3465,17603.html',
           'Serving temperature, revealing aromas (general guide by wine type)', 'BIVB, bourgogne-wines.com')
LOIRE_T = S('https://www.vinsdeloire.fr/en/wine-encyclopedia/conservation/uncork-refresh-and-decant-loire-wine', 'Uncork, refresh and decant a Loire wine', 'InterLoire (Vins de Loire)')
RED = guide('General guide for red wine: 16–17 °C.', BIVB_T)
WHITE = guide('General guide for white wine: 10–12 °C for lively whites, 12–14 °C for fuller ones.', BIVB_T)
WHITE_FULL = guide('General guide for fuller white wine: 12–14 °C.', BIVB_T)
BOTH = guide('General guide: 10–12 °C for lively whites, 12–14 °C for fuller whites, 16–17 °C for reds.', BIVB_T)
ALL3 = guide('General guide: 10–12 °C for lively whites and rosés, 12–14 °C for fuller whites, 16–17 °C for reds.', BIVB_T)

WAUS = S('https://www.wineaustralia.com/getmedia/598f7973-7adc-4706-be7e-54e5e35dac13/DIGI_Web_Discover-booklet-E.pdf', 'Discover Australian Wine: grape varieties, with food (booklet)', 'Wine Australia')
WOSA = S('https://www.wosa.co.za/wosadocs/WINE_WISE_English.pdf', 'Wine Wise, training book: grapes and food', 'Wines of South Africa')
WBC = S('https://winebc.com/our-wines/wine-food-pairing/', 'Wine and food pairing (general guide)', 'Wines of British Columbia')
WCO_F = S('https://winecountryontario.ca/food-pairings/', 'Food pairings (general guide)', 'Wine Country Ontario')
WCO_V = S('https://winecountryontario.ca/signature-varieties/', 'Signature varieties', 'Wine Country Ontario')


def EUR(n, title): return S(f'https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/{n}', title, 'European Commission, eAmbrosia')
def WF(slug, name, part='grapes'): return S(f'https://winefolly.com/{part}/{slug}/', f'{name}: taste and food', 'Wine Folly', 'reliable')


# name: (food, tags, taste, source)
GRAPE = {
    'Riesling': ('oysters, goat’s cheese, salads and light fish', 'seafood cheese veg', '', WAUS),
    'Sauvignon Blanc': ('shellfish, white fish, chicken and goat’s cheese', 'seafood poultry cheese', '', WAUS),
    'Chardonnay': ('white fish, prawns, crab, chicken and pork', 'seafood poultry pork', '', WAUS),
    'Syrah': ('grilled or roast lamb, beef, game and firm aged cheese', 'meat cheese', '', WAUS),
    'Grenache': ('grilled meat, game, cold meats and lightly spiced dishes', 'meat pork', '', WAUS),
    'Cabernet Sauvignon': ('lamb, beef, game and firm cheese', 'meat cheese', '', WAUS),
    'Pinot Noir': ('pork, chicken, game birds, beef and salmon', 'pork poultry meat seafood', '', WAUS),
    'Malbec': ('lean red meat, burgers and blue cheese', 'meat cheese', 'plum and blackberry', WF('malbec', 'Malbec')),
    'Torrontés': ('chicken, fish, tofu and dishes with spices or fresh herbs', 'poultry seafood veg', 'lemon, peach and rose', WF('torrontes', 'Torrontés')),
    'Grüner Veltliner': ('Wiener schnitzel, tonkatsu, ramen and creamy dishes', 'poultry pork', '', WF('gruner-veltliner', 'Grüner Veltliner')),
    'Monastrell': ('smoked meat and barbecue', 'meat', 'blackberry, black pepper and cocoa', WF('monastrell-mourvedre', 'Monastrell (Mourvèdre)')),
    'Cabernet Franc': ('tomato dishes, poultry and cheese, or roast red meat when the wine is fuller', 'veg poultry cheese meat', '', WF('cabernet-franc', 'Cabernet Franc')),
    'Merlot': ('pizza and barbecue chicken', 'poultry', 'cherry and plum', WF('merlot', 'Merlot')),
    'Nebbiolo': ('rich dishes with butter, cream or cheese', 'cheese', '', WF('nebbiolo', 'Nebbiolo')),
    'Negroamaro': ('pulled pork, teriyaki dishes and barbecue chicken pizza', 'pork poultry', '', WF('negroamaro', 'Negroamaro')),
    'Bobal': ('roast chicken with pomegranate, or chicken with orange', 'poultry', '', WF('bobal', 'Bobal')),
    'Pinot Gris': ('seafood, salads and mild cheese, or roast chicken and pork when the wine is fuller', 'seafood veg cheese poultry pork', '', WF('pinot-gris', 'Pinot Gris')),
    'Viognier': ('scallops, mild chicken tagine and dishes with fruit, almonds or herbs', 'seafood poultry', 'tangerine, peach, mango, honeysuckle and rose', WF('viognier', 'Viognier')),
    'Chenin Blanc': ('sweet and sour dishes, roast chicken and turkey', 'poultry', 'quince, yellow apple, pear, chamomile and honey', WF('chenin-blanc', 'Chenin Blanc')),
    'Alicante Bouschet': ('barbecue, teriyaki, grilled beef and grilled vegetables', 'meat veg', '', WF('alicante-bouschet', 'Alicante Bouschet')),
    'Trebbiano Toscano': ('hard Italian cheese, seafood pasta, pizza without tomato and roast chicken', 'cheese seafood pasta poultry', '', WF('trebbiano-toscano', 'Trebbiano Toscano')),
    'Grechetto': ('tuna and other firm fish', 'seafood', '', WF('grechetto', 'Grechetto')),
    'Friulano': ('salads, artichokes, green beans and other green vegetables', 'veg', '', WF('friulano', 'Friulano')),
    'Nero d’Avola': ('braised meat, beef stew and oxtail soup', 'meat', '', WF('nero-davola', 'Nero d’Avola')),
    'Cinsault': ('snails, stews and beef cooked in red wine', 'meat', 'raspberry, redcurrant, tart cherry and violet', WF('cinsault', 'Cinsault')),
    'País': ('tapas, oily fish, duck, chicken, mushrooms and grilled vegetables', 'seafood poultry veg', 'cherry, anise and sage', WF('pais', 'País')),
    'Carmenère': ('lean grilled meat with herb sauces, poultry and vegetable dishes', 'meat poultry veg', '', WF('carmenere', 'Carmenère')),
    'Montepulciano': ('sausages and meat pizza', 'pork', '', WF('montepulciano', 'Montepulciano')),
    'Gamay': ('salmon, beef stroganoff and tempeh', 'seafood meat veg', '', WF('gamay', 'Gamay')),
    'Tannat': ('barbecued meat, steak and grilled porcini mushrooms', 'meat veg', 'blackcurrant, plum, liquorice and smoke', WF('tannat', 'Tannat')),
    'Bonarda': ('empanadas, pork tacos and curried potatoes', 'pork veg', 'plum, cherry and cardamom', WF('bonarda', 'Bonarda')),
    'Marsanne': ('prawns and Thai or Vietnamese dishes', 'seafood', '', WF('marsanne', 'Marsanne')),
    'Roussanne': ('lobster, crab and pâté', 'seafood pork', '', WF('roussanne', 'Roussanne')),
}
# Wines of South Africa's own advice, for the South African pages
CAPE = {
    'Sauvignon Blanc': ('seafood, goat’s cheese, green salads, asparagus and smoked fish', 'seafood cheese veg', 'asparagus, kiwi, lemon, lime, passion fruit and gooseberry', WOSA),
    'Chardonnay': ('fish, oysters, chicken, pork and creamy pasta', 'seafood poultry pork pasta', 'lime, green apple, pear and melon, with butter, toast and vanilla from oak', WOSA),
    'Cabernet Sauvignon': ('steak, lamb, venison, short ribs and hard cheese', 'meat cheese', 'blackcurrant, plum, black cherry and green pepper', WOSA),
    'Shiraz': ('grilled pork ribs, sausages, aubergine with feta and aged cheddar', 'pork veg cheese', 'black pepper, blackberry, plum, violet and black olive', WOSA),
}


def by_grape(col, names, table, label, after):
    parts, src = [], []
    for n in names:
        shown, key = (n if isinstance(n, tuple) else (n, n)); g = table.get(key) or GRAPE[key]
        parts.append(f'{shown}: {g[col]}.'); src += [g[3]] if g[3] not in src else []
    return guide(f'{label} {" ".join(parts)}{after}', *src)


def _tags(names, table): return sorted({t for n in names for t in (table.get(n[1] if isinstance(n, tuple) else n) or GRAPE[n[1] if isinstance(n, tuple) else n])[1].split()})


def food(*names, table={}, after=''):
    """Food by grape, with the food tags. A pair (name on the page, name in the guide) shows the local name."""
    return {'food': by_grape(0, names, table, 'General guide by grape, not a rule of the region.', after), 'foods': _tags(names, table)}


def taste(*names, table={}, after=''): return by_grape(2, names, table, 'General guide by grape, not a rule of the region.', after)
def eat(row, tags): return {'food': row, 'foods': sorted(tags.split())}


SHIRAZ, GARNACHA = ('Shiraz', 'Syrah'), ('Garnacha', 'Grenache')
MOURVEDRE = ('Mourvèdre', 'Monastrell')
ICE = S('https://winefolly.com/wines/ice-wine/', 'Ice wine: taste, food and how to serve', 'Wine Folly', 'reliable')
WIKT = lambda word: S(f'https://en.wiktionary.org/wiki/{word}', f'{word} (pronunciation)', 'Wiktionary (CC BY-SA 4.0)', 'reliable')
NO_SAY = lambda name: [{'text': name, 'na': 'No checked source gives a pronunciation of this name.'}]

ROWS310 = {}


def put(page, *parts, **rows):
    p = ROWS310.setdefault(page, {})
    for x in (*parts, rows):
        assert not set(p) & set(x), f'{page}: written twice: {set(p) & set(x)}'
        p.update(x)


# ================================================================ France
put('fr-aloxe-corton',
    eat(own('Rib steak, braised lamb, roast or glazed poultry, couscous with meat, or soft cheeses such as Époisses and Livarot.', AC := S('https://www.bourgogne-wines.com/wine-and-terroir/bourgogne-and-its-appellations/gallery_files/site/321/402/57644/57646.pdf', 'Aloxe-Corton: fact sheet', 'BIVB, bourgogne-wines.com')), 'meat poultry cheese'),
    taste=own('Young wines: raspberry, strawberry, blackcurrant and blackberry. Older ones: peony, prune, leather and mushroom.', AC),
    temp=own('15–16 °C.', AC))
put('fr-anjou',
    eat(trim('White: asparagus and Comté cheese. Red: Tomme de Savoie, young Comté and beetroot.'), 'veg cheese'),
    temp=own('White: 10 °C. For reds, a general guide for Loire wine: 14–16 °C when light, 15–17 °C when firm.', S('https://www.vinsdeloire.fr/en/wine/anjou', 'Anjou', 'InterLoire (Vins de Loire)'), LOIRE_T))
put('fr-bourgueil',
    eat(own('Seared duck breast, poultry, barbecued tuna, local goat’s cheese or a fruity Comté.', S('https://www.vinsdeloire.fr/en/loire-wines/bourgueil', 'Bourgueil', 'InterLoire (Vins de Loire)')), 'poultry seafood cheese'),
    style=trim('Dry reds and a little dry rosé. Wines from gravel are supple and ready early. Wines from the chalk slopes are fuller.'),
    temp=guide('General guide for Loire wine: rosé 6–8 °C, light reds 14–16 °C, firmer reds 15–17 °C.', LOIRE_T))
put('fr-cahors',
    eat(own('Young wines with cold meats. After 3–5 years, duck confit or cassoulet, a bean and meat stew. Also rack of lamb, beef stew, mushrooms or hard mountain cheese.', S('https://vindecahors.fr/accords-mets-vins-les-vins-du-sud-ouest/', 'Matching food with the wines of the south-west (in French)', 'UIVC, the Cahors wine body (vindecahors.fr)')), 'pork poultry meat veg cheese'),
    taste=trim('Red and black fruit with spice, and firm tannin. With age, dried fruit and truffle, and the tannin softens.'),
    temp=RED)
put('fr-chateau-grillet', area=trim('About 3.5 hectares of steep terraces, just south of Condrieu, in the villages of Saint-Michel-sur-Rhône and Vérin.'))
put('fr-chinon',
    eat(own('Red: red meat, Comté cheese, even dark chocolate cake. White: fish from the Loire.', CHI := S('https://www.vinsdeloire.fr/en/loire-wines/chinon', 'Chinon', 'InterLoire (Vins de Loire)')), 'meat cheese seafood'),
    taste=trim('Red: small red and black fruit, then smoke, cocoa and spice with age. White: fruit and flowers, later honey, toasted almond and quince. Rosé: red and white fruit, with citrus or pepper.'),
    temp=own('Red: 14 °C. For dry whites and rosés, a general guide for Loire wine: 6–8 °C.', CHI, LOIRE_T))
put('fr-condrieu',
    eat(trim('Fish, shellfish, poultry, or the local goat’s cheese Rigotte de Condrieu.'), 'seafood poultry cheese'),
    temp=WHITE_FULL)
put('fr-corbieres',
    levels=own('Corbières, and Corbières-Boutenac, a stricter red from ten villages. It ages for at least 15 months before sale.', S('https://www.inao.gouv.fr/produit/boutenac-18976', 'Corbières-Boutenac (in French)', 'INAO')),
    temp=ALL3)
put('fr-cornas', food('Syrah'),
    taste=own('Black fruit when young, then spice, liquorice, cocoa, leather and truffle.', S('https://www.vins-rhone.com/en/cotes-du-rhone-cru-aoc-cornas', 'Cornas', 'Inter Rhône (Vins Rhône)')),
    temp=RED)
put('fr-cotes-de-provence',
    eat(trim('Rosé: cured salmon, eggs with asparagus and baked vegetables. Red: lamb with herbs, grilled beef and beef stew. White: raw tuna and scallops.'), 'seafood veg meat'),
    area=trim('About 20,300 hectares, mostly in the Var and Bouches-du-Rhône, from the sea to the hills. Limestone in the north and west, crystalline rock in the south and east.'),
    taste=trim('Rosé: citrus, flowers, red fruit and exotic fruit. Red: cherry, strawberry, raspberry and blackcurrant, then spice. White: fruit, white flowers and herbs.'),
    temp=ALL3)
put('fr-crozes-hermitage', food('Syrah', 'Marsanne', 'Roussanne'),
    grapes=trim('Reds come mostly from Syrah. Whites come from Marsanne and Roussanne.'),
    taste=trim('Reds: fresh fruit when young, sometimes with flowers and spice. Whites: fresh and flowery.'),
    temp=BOTH)
put('fr-gigondas', food('Grenache', 'Syrah', MOURVEDRE), temp=RED)
put('fr-languedoc',
    eat(own('Local examples: red Montpeyroux with rack of lamb, red Saint-Christol with grilled lamb chops, and white Picpoul with raclette, a melted cheese.', CIVL_E := S('https://languedoc-wines.com/vins-repas-de-paques/', 'Wines for the Easter meal (in French)', 'CIVL (Conseil Interprofessionnel des Vins du Languedoc)'), CIVL_W := S('https://languedoc-wines.com/quel-vin-du-languedoc-avec-les-plats-dhiver/', 'Which Languedoc wine with winter dishes? (in French)', 'CIVL (Conseil Interprofessionnel des Vins du Languedoc)')), 'meat cheese'),
    taste=trim('Red: red and black fruit, with spicy and toasted notes. White: citrus, exotic fruit and white flowers. Rosé: round and full of flavour.'),
    temp=ALL3)
MAD = S('https://www.inao.gouv.fr/node/37689/printable/pdf', 'Madiran (in French)', 'INAO')
put('fr-madiran',
    eat(own('Duck, as confit or as grilled breast. A general guide for its grape, Tannat, adds steak and barbecued meat.', MAD, GRAPE['Tannat'][3]), 'poultry meat'),
    style=own('Always a dry red wine, mostly from Tannat. It is powerful and tannic, and keeps very well.', MAD),
    taste=own('Red and black fruit, then spice and candied fruit. Powerful, with firm tannin.', MAD),
    temp=RED)
LIV = S('https://www.inao.gouv.fr/produit/la-liviniere-18966', 'Minervois-La Livinière (in French)', 'INAO')
put('fr-minervois',
    eat(own('Red Minervois-La Livinière: rack or leg of lamb, game, rabbit with olives, or cheese.', LIV, CIVL_E), 'meat cheese'),
    grapes=own('The stricter reds, Minervois-La Livinière, are blended from Grenache, Syrah and Mourvèdre.', LIV),
    levels=own('Minervois, and one step up, Minervois-La Livinière. That name is for reds from six villages, aged for at least 15 months.', LIV),
    temp=ALL3)
put('fr-morgon', eat(trim('Beef ribs, pork chops, grilled white meat, or soft cheeses such as Camembert, Brie and Munster.'), 'meat pork poultry cheese'))
put('fr-picpoul-de-pinet',
    eat(trim('Oysters above all. The region’s wine body also suggests raclette, a melted cheese.', CIVL_W), 'seafood cheese'), temp=WHITE)
put('fr-saint-joseph', food('Syrah', 'Marsanne', 'Roussanne'), temp=BOTH)
SCH = S('https://www.vinsdeloire.fr/en/loire-wines/saumur-champigny', 'Saumur-Champigny', 'InterLoire (Vins de Loire)')
put('fr-saumur-champigny',
    eat(own('Dry sausage, duck breast, Livarot cheese, or even apple pie.', SCH), 'pork poultry cheese'), temp=own('16–18 °C.', SCH),
    say=[{'text': 'Saumur', 'ipa': '/somyʁ/', 'easy': 'soh-MEWR', 'src': [{**S('https://en.wikipedia.org/wiki/Saumur_(wine)', 'Saumur (wine) (pronunciation)', 'Wikipedia (CC BY-SA 4.0)', 'reliable'), 'accessed': '2026-12-22'}]},
         {'text': 'Champigny', 'na': 'No checked source gives a pronunciation of the second part of the name.'}])
put('fr-vacqueyras', food('Grenache', 'Syrah', MOURVEDRE), temp=ALL3)
put('fr-vouvray', style=trim('One grape, many styles: dry to sweet, still, lightly sparkling and sparkling. On a still wine, the word sec means dry.'))

# ================================================================ Spain
put('es-alicante', temp=BOTH)
put('es-almansa', food(('Garnacha Tintorera', 'Alicante Bouschet'), 'Monastrell'), temp=RED)
put('es-bullas',
    eat(trim('Local wines are served with cured goat’s cheese. A general guide for Monastrell adds smoked meat and barbecue.', GRAPE['Monastrell'][3]), 'cheese meat'),
    taste=trim('Reds: fruity and full, with smooth tannin. Rosés: red fruit. Whites: flowers and fruit.'), temp=ALL3)
put('es-calatayud', eat(own('Garnacha from Calatayud: Serrano ham with quince paste and Manchego cheese, pork ribs, or chicken with chorizo and paprika.', S('https://garnachagrenache.com/garnacha-calatayud/', 'Garnacha from Calatayud', 'Garnacha Origen (growers’ association, EU co-funded)')), 'pork cheese poultry'))
put('es-campo-de-borja',
    eat(trim('Locals pair it with roast lamb, or with chilindrón, a chicken and pepper stew.'), 'meat poultry'),
    taste=trim('Reds: ripe fruit and flowers, smooth and full. Whites and rosés: fresh and fruity.'), temp=ALL3)
put('es-jumilla', food('Monastrell'), taste=own('Reds: fresh or ripe fruit; older ones add spice, balsam and a hint of oak. Rosés and whites: fruity and balanced. Sweet reds: candied and dried fruit.', EUR(26908, 'Jumilla: product specification (in Spanish)')), temp=ALL3)
put('es-la-mancha', area=trim('The largest wine area with its own denomination in Spain, with about 164,500 hectares. It is a dry plain south of Madrid, about 700 metres high.', drop=('guiapenin',)))
put('es-manchuela', food('Bobal'), temp=RED)
put('es-utiel-requena', food('Bobal', after=' Dishes of the area include ajoarriero, a cod and garlic paste, and morteruelo, a warm meat pâté.'),
    taste=trim('Reds: red and black fruit, with body and lively acidity. Rosés: strawberry and raspberry. Whites: flowers and white fruit.'), temp=ALL3)
ROWS310['es-utiel-requena']['food']['src'].append(S('https://utielrequena.org/wp-content/uploads/2026/02/Libro-corporativo-DO-UR.pdf', 'Book of the denomination (in Spanish)', 'Consejo Regulador DO Utiel-Requena'))
put('es-yecla',
    eat(own('Red Monastrell with gazpachos yeclanos, a local stew, or with rice, rabbit and snails. White or rosé with fried cheese and tomato.', S('https://www.spain.info/en/oenology/wine-route-yecla/', 'Yecla wine route', 'Turespaña (spain.info)'), S('https://turismo.yecla.es/wp-content/uploads/folleto_gastronomia_ES_2024_web.pdf', 'Food in Yecla, 2024 (in Spanish)', 'Yecla tourist office')), 'meat cheese'),
    taste=own('Reds: fruity, full and warm, with tannin but a smooth feel. Rosés: very fruity and fresh. For still whites, the rules describe only the colour.', EUR(29956, 'Yecla: product specification (in Spanish)')), temp=ALL3)

# ================================================================ Italy
CB = lambda slug, title: S(f'https://consorziobardolino.it/en/the-wines-of-the-consortium/{slug}/', title, 'Consorzio di Tutela Bardolino')
put('it-abruzzo', food('Montepulciano', 'Trebbiano Toscano', after=' No food guide was found for Trebbiano Abruzzese.'),
    taste=own('Red: red fruit and spice. White Pecorino: fruity, flowery and fresh.', S('https://www.vinidabruzzo.it/wp-content/uploads/2024/04/ABRUZZO-o-DABRUZZO-DOC.pdf', 'Abruzzo DOC: rules (in Italian)', 'Consorzio Tutela Vini d’Abruzzo')), temp=BOTH)
put('it-alto-adige', area=own('Italy’s northernmost wine area, sheltered by the Alps. Vines grow from 200 to 1,000 metres high, with about 300 sunny days a year.', S('https://www.bolzano-bozen.it/images/pdf/alto-adige-wines-leaf-through.pdf', 'Alto Adige wines (brochure, 2018)', 'Alto Adige Wine / IDM Südtirol')))
put('it-bardolino',
    eat(own('Red: pasta with tomato, light white meat, fresh cheese, pizza and mild risotto. Chiaretto, the rosé: fish, risotto with herbs, grilled vegetables and spicy dishes.', BD := CB('bardolino', 'Bardolino'), CH := CB('chiaretto-di-bardolino', 'Chiaretto di Bardolino')), 'pasta poultry cheese seafood veg'),
    levels=trim('No ranks. Classico comes from six villages by Lake Garda and just behind it, Bardolino and Lazise among them. Since 2021, three sub-zones may stand on the label: La Rocca, Montebaldo and Sommacampagna.', CB('sottozone', 'The sub-zones')),
    say=NO_SAY('Bardolino'),
    taste=own('Red: cherry, raspberry and other small red fruit, light and fresh. Chiaretto: citrus, peach, apricot and herbs, with a salty touch.', BD, CH))
SARD = S('https://www.sardegnaturismo.it/it/node/29001', 'Cannonau di Sardegna (in Italian)', 'Sardegna Turismo, Region of Sardinia')
put('it-cannonau-di-sardegna',
    eat(own('Game, roast meat, pecorino and goat’s cheese.', SARD), 'meat cheese'),
    grapes=trim('Cannonau, the same grape as Grenache.', EUR(24413, 'Cannonau di Sardegna: product specification (in Italian)')),
    levels=trim('One name for the whole island. Classico comes only from the provinces of Nuoro and Ogliastra. There is also a Riserva.'),
    style=trim('Warm reds with medium to full body, soft acidity and light tannins. A little is sweet or fortified.'),
    taste=own('Soft and full-bodied, with a savoury taste. The official sources name no single fruit.', SARD, EUR(24413, 'Cannonau di Sardegna: product specification (in Italian)')), temp=RED)
put('it-cerasuolo-di-vittoria', food('Nero d’Avola', after=' No guide was checked for the blend with Frappato.'))
COL = lambda slug, n: S(f'https://www.collio.it/en/vino/{slug}/', n, 'Consorzio Tutela Vini Collio')
put('it-collio-goriziano', food('Friulano'), say=NO_SAY('Collio'),
    taste=own('Friulano: delicate, with an almond note and a slightly bitter finish. Collio Bianco: delicate, dry and fresh. Collio Rosso: dry and full, with a light herbal note.', _c1 := COL('friulano', 'Friulano'), _c2 := COL('collio-bianco', 'Collio Bianco'), _c3 := COL('collio-rosso', 'Collio Rosso')),
    temp=own('Friulano and Collio Bianco: 10–12 °C. Collio Rosso: 16–18 °C.', _c1, _c2, _c3))
put('it-custoza', temp=WHITE)
put('it-dogliani',
    eat(trim('Filled pasta such as plin, egg pasta with meat sauce or truffle, white meat, cold cuts and fresh cheese.'), 'pasta poultry pork cheese'),
    area=trim('Twenty-one villages around Dogliani, in the south of the Langhe hills. It is the highest and coolest part of the Langhe, on sandstone and clay.'),
    temp=trim('16–20 °C.'))
ARS = S('https://www.arsial.it/wp-content/uploads/2026/04/Volume-Vini-2026.pdf', 'The wines of Lazio, 2026 (in Italian)', 'ARSIAL, Region of Lazio')
put('it-frascati', food('Trebbiano Toscano', after=' It is a partner in the blend. No food guide was found for Malvasia, the main grape.'),
    area=trim('The north side of the Alban Hills, in the province of Rome, at 70 to 500 metres.', S('https://www.arsial.it/app/uploads/page/frascati_doc.pdf', 'Frascati DOC (in Italian)', 'ARSIAL, Region of Lazio'), drop=('25364',)),
    grapes=own('At least 70% Malvasia, of two kinds. Trebbiano, Bellone, Bombino and Greco may make up the rest.', ARS),
    levels=own('Frascati is the simple wine. Frascati Superiore and the sweet Cannellino di Frascati are separate names with the top rank, DOCG.', ARS),
    style=trim('Soft and savoury. Most is dry; some is medium-dry or medium-sweet, and a little is sparkling.'),
    taste=own('Soft and savoury, with a delicate scent. The official documents name no fruit or flowers.', ARS), temp=WHITE)
put('it-gattinara', food('Nebbiolo'), temp=RED)
put('it-ghemme', food('Nebbiolo'), temp=RED)
put('it-lugana',
    levels=trim('One protected name. Superiore is aged for at least one year and Riserva for two.'), say=NO_SAY('Lugana'), temp=WHITE)
put('it-marino', food('Trebbiano Toscano', after=' It is a partner in the blend. No food guide was found for Malvasia, the main grape.'),
    area=own('The north-west side of the Alban Hills, just south of Rome, on volcanic soil.', ARS),
    grapes=own('At least half is Malvasia Bianca di Candia. Other white grapes make up the rest. Marino Bellone holds at least 85% Bellone.', ARS),
    levels=own('One name with the Italian rank DOC. Classico comes from the oldest part. Superiore has more alcohol, at least 12%.', ARS),
    say=[{'text': 'Marino', 'ipa': '/maˈri.no/ (Italian)', 'easy': 'mah-REE-no', 'src': [WIKT('Marino')]}],
    style=own('White wine from dry to sweet. Some is lightly sparkling or sparkling, and a little comes from late or dried grapes.', ARS),
    taste=own('Fruity and velvety, sometimes with a slightly bitter finish.', ARS), temp=WHITE)
put('it-orvieto', food('Trebbiano Toscano', 'Grechetto'),
    area=trim('Hills around the rock town of Orvieto, in Umbria, with a part in Lazio.', ARS),
    grapes=own('At least 60% Trebbiano Toscano, called Procanico here, and Grechetto together. Other white grapes make up the rest.', ARS),
    levels=trim('Classico comes from the land around the town. Superiore has a lower yield and more alcohol.'),
    style=trim('Mostly known dry, with a light bitter finish. It can also be medium-dry, medium-sweet or sweet.', ARS), temp=WHITE)
PUG = S('https://www.regione.puglia.it/en/web/produzioni-di-qualita/-/puglia-igp', 'Puglia IGP', 'Region of Puglia')
PUG_R = S('https://www.regione.puglia.it/documents/2096627/0/IGT+Puglia.pdf/84d4984d-56fa-6a03-71df-c5a66801e12d?t=1654795782769', 'Puglia IGT: rules (in Italian)', 'Region of Puglia')
put('it-puglia', food('Negroamaro', 'Montepulciano', 'Trebbiano Toscano', after=' These are three of the many grapes allowed.'),
    area=trim('The whole region, the heel of Italy, with all six of its provinces.', PUG_R),
    grapes=trim('Any grape allowed in Puglia, such as Negroamaro, Primitivo, Nero di Troia (Uva di Troia) and Susumaniello for red. A grape named on the label is at least 85% of the wine.', PUG_R),
    levels=own('This is a regional wine with broad rules. It has no steps, but it can be white, red, rosé, sparkling, sweet (passito) or new wine (novello).', PUG),
    taste=own('Red: complex and fruity. White: fruity, dry and savoury. Rosé: strongly scented and dry.', PUG), temp=ALL3)
ROE = S('https://www.visitlmr.it/it/vini/roero-docg', 'Roero DOCG (in Italian)', 'Langhe Monferrato Roero tourist board')
ARN = S('https://www.visitlmr.it/en/vini/roero-arneis-docg', 'Roero Arneis DOCG', 'Langhe Monferrato Roero tourist board')
put('it-roero',
    eat(own('White: delicate fish, light starters such as veal in tuna sauce, soups and mild pasta. Red: filled pasta, risotto and white meat, then roasts and game with age.', ARN, ROE, S('https://www.consorziodelroero.it/blog/abbinamenti-roero/abbinamenti-roero-docg-rosso-roero-docg-bianco-la-guida-definitiva/', 'Food with red and white Roero (in Italian)', 'Consorzio di Tutela Roero')), 'seafood poultry pasta meat veg'),
    grapes=own('White is at least 95% Arneis. Red is at least 95% Nebbiolo.', ARN, ROE),
    levels=trim('One name with the top Italian rank, DOCG. Red Riserva is aged for at least 32 months. A named vineyard area may stand on the label.', ROE),
    style=trim('Whites are dry, delicate and fresh. Reds are fruity and dry, with good body and sometimes some tannin. There is some sparkling Arneis too.'),
    taste=own('White: white flowers, apple, peach and hazelnut, with a slightly bitter finish. Red: fruity, dry and full.', S('https://natura.provincia.cuneo.it/prodotti-tipici/vini/roero-arneis/?lang=en', 'Roero Arneis', 'Province of Cuneo'), ROE),
    temp=own('White: 8–10 °C. Red: 16–18 °C.', ARN, ROE))
SAL_R = S('https://www.regione.puglia.it/documents/2096627/0/Salice+Salentino.pdf/acae3ad0-5c5e-4ef0-1f12-d5ec3861c7e9?t=1654793687108', 'Salice Salentino DOP: rules (in Italian)', 'Region of Puglia')
put('it-salice-salentino', food('Negroamaro'),
    grapes=own('Red and rosé are at least 75% Negroamaro, or 90% when the label names it. Other red grapes make up the rest.', SAL_R),
    levels=own('One protected name. Riserva is aged for at least two years, six months of it in wood.', SAL_R), temp=ALL3)
TAU = S('https://agricoltura.regione.campania.it/pubblicazioni/pdf/DOCGTAU1.PDF', 'Taurasi DOCG (in Italian)', 'Region of Campania, agriculture')
put('it-taurasi',
    eat(own('Game, roast red meat, and strong or spicy cheese.', TAU), 'meat cheese'),
    grapes=own('Mostly Aglianico. Up to 15% of other red grapes may join it.', TAU),
    levels=trim('One name with the top Italian rank, DOCG. It is aged for at least three years, and Riserva for at least four.'), temp=RED)
MZM = S('https://vinideltrentino.com/en/portfolio/marzemino-2/', 'Marzemino', 'Consorzio Vini del Trentino')
MTG = S('https://vinideltrentino.com/en/portfolio/muller-thurgau-2/', 'Müller Thurgau', 'Consorzio Vini del Trentino')
put('it-trentino',
    eat(own('Marzemino: polenta with mushrooms, roast pork, braised beef or veal, and trout. Müller Thurgau: delicate fish, shellfish and asparagus.', MZM, MTG), 'veg pork meat poultry seafood'),
    taste=own('Marzemino: violet, plum and small berries. Müller Thurgau: scented and fresh.', MZM, MTG),
    temp=own('Marzemino: 16–18 °C. For whites, a general guide: 10–12 °C when lively, 12–14 °C when fuller.', MZM, BIVB_T))
put('it-umbria', food('Grechetto', 'Montepulciano', 'Trebbiano Toscano', after=' These are three of the many grapes allowed.'),
    area=trim('The whole region of Umbria, in the centre of Italy: the provinces of Perugia and Terni.'),
    grapes=trim('Many grapes are allowed, among them Sangiovese, Montepulciano and Merlot for red, and Grechetto, Trebbiano and Chardonnay for white.', like='area'),
    levels=trim('This is a regional wine with broad rules and no steps.'),
    style=trim('White and red wines, dry to sweet. The rules also allow lightly sparkling and dried-grape (passito) wines.'),
    taste=trim('Red: savoury, with good body and the scent of its grape. White: fresh and lightly fruity.'), temp=BOTH)
VLT = S('https://www.vinidivaltellina.it/vini/denominazioni/', 'The protected names of Valtellina (in Italian)', 'Consorzio Tutela Vini di Valtellina')
put('it-valtellina-superiore', food('Nebbiolo'),
    grapes=trim('At least 90% Nebbiolo. People here call it Chiavennasca.'),
    levels=trim('Superiore is aged for at least two years and Riserva for three. Five smaller areas may stand on the label: Sassella, Grumello, Inferno, Valgella and Maroggia.', VLT), temp=RED)
put('it-verdicchio-dei-castelli-di-jesi',
    area=trim('Hills along the river Esino in the Marche, in the provinces of Ancona and Macerata.'),
    grapes=trim('Verdicchio is the main grape.'),
    levels=trim('Three steps for still wine: the simple wine, Classico, and Classico Superiore, which has a lower yield. There are sweet (passito) and sparkling wines too.'), temp=WHITE)

# ================================================================ Argentina, Brazil, Chile
put('ar-la-rioja-argentina', food(('Torrontés Riojano', 'Torrontés'), 'Malbec', 'Cabernet Sauvignon'), temp=BOTH)
put('ar-patagonia', food('Malbec', 'Merlot', 'Pinot Noir'),
    grapes=trim('Malbec and Merlot are named for all four provinces, and Pinot Noir for three. Chardonnay, Torrontés and Sauvignon Blanc are among the whites.', like='style', drop=('anuario',)),
    style=trim('Elegant, balanced wines. There is a lot of sun and a big difference between day and night, and the grapes ripen slowly.'),
    taste=taste('Malbec', 'Merlot', after=' No official page describes the taste of the region’s Pinot Noir.'))
put('ar-san-juan', food('Malbec', 'Bonarda', 'Syrah'), taste=trim('Syrah: deep and concentrated, yet fresh. White Chardonnay from Pedernal: fresh, with citrus and white pear.'), temp=BOTH)
EMB = S('https://www.alice.cnptia.embrapa.br/alice/bitstream/doc/1142177/1/IGs-RS-Cap5.pdf', 'Wine regions with a protected name in Rio Grande do Sul, chapter 5 (in Portuguese)', 'Embrapa')
put('br-campanha-gaucha', food('Tannat', 'Cabernet Sauvignon', 'Chardonnay'))
put('br-serra-gaucha', food('Merlot', 'Chardonnay', 'Pinot Noir'),
    area=own('Hills in the north-east of Rio Grande do Sul, in the far south of Brazil. Vines grow up to about 900 metres.', EMB),
    grapes=trim('Many European grapes grow here, among them Merlot, Chardonnay, Riesling Itálico and Pinot Noir. American grapes such as Isabella go into grape juice and simple table wine.', EMB),
    style=trim('Known for sparkling wine since the 1980s. The Pinot Noir for it is picked early. Merlot leads the reds of the Vale dos Vinhedos.', EMB))
put('cl-valle-del-biobio', food('Pinot Noir', 'Chardonnay', 'País'),
    area=trim('A cool, windy and rainy valley in the south of Chile, on the river Biobío.'),
    style=trim('Fresh, elegant cool-climate wines. Riesling and Sauvignon Blanc grow south of the river.'),
    taste=trim('Fresh and elegant. The official page names no flavours.', like='area'))
put('cl-valle-del-elqui', food('Syrah', 'Sauvignon Blanc', 'Chardonnay'),
    area=trim('A dry valley in the north of Chile, famous for its clear skies and observatories.'),
    grapes=trim('Syrah leads the reds and Sauvignon Blanc the whites.'),
    style=trim('Spicy, complex Syrah and fresh whites from a dry, sunny valley.'),
    taste=trim('Syrah: spicy and complex. The official page names no fruit.', like='area'))
put('cl-valle-del-itata', food('País', 'Cinsault', after=' No food guide was checked for Muscat of Alexandria.'),
    area=trim('A green, humid valley in the south of Chile. It is one of the oldest wine areas of the country.'),
    style=trim('Easy, fresh and fruity Cinsault, reds from País, and white wine from Muscat of Alexandria.', like='area'),
    taste=taste('País', 'Cinsault'), temp=BOTH)
put('cl-valle-del-limari', food('Chardonnay', 'Syrah', 'Pinot Noir'),
    taste=own('Chardonnay: a mineral note, with toasted hazelnut when it is aged in oak.', S('https://www.winesofchile.org/winegrowing-regions/', 'Winegrowing regions', 'Wines of Chile')))

# ================================================================ Australia, New Zealand
put('au-adelaide-hills', food('Sauvignon Blanc', 'Chardonnay', 'Pinot Noir'))
put('au-clare-valley', food('Riesling', SHIRAZ, 'Cabernet Sauvignon'), temp=BOTH)
put('au-coonawarra', food('Cabernet Sauvignon', SHIRAZ, 'Merlot'))
EDEN = S('https://www.australianwine.com/getcontentasset/5d648b69-9224-4a2d-a149-5082b63b9b71/2a6464f5-7547-4f96-aacf-a0c3da1718f8/awd_infosheets_edenvalley-a4.pdf', 'Eden Valley: information sheet', 'Wine Australia')
put('au-eden-valley', food('Riesling', SHIRAZ, 'Cabernet Sauvignon'),
    style=own('Riesling is usually very dry and can age for decades. Shiraz is more elegant and scented than in the nearby Barossa Valley.', EDEN),
    taste=own('Riesling: lemon and blossom, with high acidity. Shiraz: scented and fresh, with firm structure.', EDEN))
put('au-mclaren-vale', food(SHIRAZ, 'Cabernet Sauvignon', 'Grenache'))
HB = S('https://www.nzwine.com/media/19386/hawkes-bay.pdf', 'Hawke’s Bay: fact sheet', 'New Zealand Winegrowers')
put('nz-gimblett-gravels', food('Merlot', 'Syrah', 'Cabernet Sauvignon'),
    levels=own('A trademark of the growers’ association, used only by its members. At least 95% of the grapes must come from the district, which lies in Hawke’s Bay.', S('https://thegimblettgravels.com/about-us/the-association/', 'The association and its rules', 'Gimblett Gravels Winegrowers Association'), HB),
    say=NO_SAY('Gimblett Gravels'),
    style=own('Bold reds with firm tannin from stony, well-drained soil. Merlot and Cabernet Sauvignon are blended, and Syrah is scented and elegant. The best keep well.', HB),
    taste=own('Syrah: ripe fruit and spice. Merlot: soft and fleshy. Cabernet Sauvignon: black cherry and blackcurrant.', HB))

# ================================================================ Canada, USA
OLD = 'General guide for Ontario wine by grape.'
def ontario(text, tags): return eat(guide(f'{OLD} {text}', WCO_F), tags)
NS = S('https://winesofnovascotia.ca/nova-scotia-wine-regions/', 'Nova Scotia wine regions', 'Wines of Nova Scotia')
put('ca-annapolis-valley',
    grapes=trim('Nova Scotia’s wine body praises its Pinot Noir, but gives no ranking of the grapes.'),
    taste=trim('Tidal Bay: citrus and orchard fruit, light scent, lively acidity and a mineral finish. Sparkling wine: vibrant and crisp.', NS))
put('ca-fraser-valley', taste=own('Fresh, scented and delicate, with lots of fruit and natural acidity.', S('https://winebc.com/wine-regions/fraser-valley/', 'Fraser Valley', 'Wines of British Columbia')))
put('ca-lake-erie-north-shore', ontario('Riesling: green curry, pad thai and roast chicken with lemon. Cabernet Franc: lasagna and small Middle Eastern dishes (mezze). Cabernet and Merlot blends: grilled steak.', 'poultry pasta veg meat'))
put('ca-niagara-peninsula',
    ontario('Riesling: green curry, pad thai and roast chicken with lemon. Cabernet Franc: lasagna and small Middle Eastern dishes (mezze). Pinot Noir: crispy duck and mushroom risotto. Sparkling wine: sushi or fried chicken.', 'poultry pasta veg seafood'),
    style=trim('Cool-climate wines with strong, layered flavours. Icewine, a very sweet wine, comes from Riesling and Cabernet Franc.', WCO_V),
    taste=own('Riesling: citrus, peach and flowers, with lively acidity. Cabernet Franc: redcurrant, raspberry and herbs. Pinot Noir: cherry, with earthy notes.', WCO_V))
put('ca-prince-edward-county', ontario('Pinot Noir: crispy duck and mushroom risotto. Pinot Gris: quiche, or tomato and mozzarella salad. Sparkling wine: sushi or fried chicken.', 'poultry veg cheese seafood'),
    taste=trim('Whites: flowers, sometimes herbs, with balanced acidity. Pinot Noir: elegant, with a mineral finish.'))
put('ca-vancouver-island', eat(guide('General guide for British Columbia wine by grape. Pinot Gris: Asian and Latin American dishes. Pinot Noir: fish, game birds, grilled beef and lamb. Sparkling wine: oysters, smoked salmon and sushi.', WBC), 'seafood poultry meat'),
    taste=trim('Lively acidity and delicate scent. The local wine body names no flavours.'))
put('us-columbia-valley', eat(own('Cabernet Sauvignon with braised beef ribs, Merlot with baked aubergine and cheese, Chardonnay with grilled salmon. These are ideas from Washington’s wine body.', S('https://www.washingtonwine.org/kicking-off-football-season-with-washington-wine/', 'Kicking off football season with Washington wine', 'Washington State Wine Commission')), 'meat veg cheese seafood'))

# ================================================================ South Africa
WL = 'Winelands-of-South-Africa'
def cape(*names, after=''): return food(*names, table=CAPE, after=after)
put('za-constantia', cape('Sauvignon Blanc', 'Merlot', after=' Sweet wine: blue cheese, or a dessert that is less sweet than the wine.'),
    style=trim('Best known for Sauvignon Blanc and for a historic dessert wine. Vin de Constance is naturally sweet, not fortified, and made from ripe Muscat grapes.', like='area'),
    taste=taste('Sauvignon Blanc', table=CAPE, after=' No checked official page describes the taste of the sweet Muscat wine.'))
ROWS310['za-constantia']['food']['src'].reverse()
put('za-elgin', area=trim('A high, cool area about an hour east of Cape Town. It is one of the coolest wine areas of South Africa.', drop=('winesofelgin',)))
HEM = S('https://www.wosa.co.za/WOSA-News/Blogs/Cape-Chatter/Hemel-en-Aarde-Past-Present-and-Future/', 'Hemel-en-Aarde: past, present and future', 'Wines of South Africa (WOSA)')
put('za-hemel-en-aarde-valley',
    area=own('A valley behind the seaside town of Hermanus, in the Walker Bay district. Ocean winds cool the vineyards. The Afrikaans name means “heaven and earth”.', S('https://www.wosa.co.za/WOSA-News/Blogs/Cape-Chatter/Finding-heaven-and-earth-in-the-Hemel-en-Aarde-Valley/', 'Finding heaven and earth in the Hemel-en-Aarde Valley', 'Wines of South Africa (WOSA)'), S('https://www.wosa.co.za/The-Industry/Winegrowing-Areas/Winelands-of-South-Africa/', 'Winelands of South Africa', 'Wines of South Africa (WOSA)')),
    grapes=own('Pinot Noir and Chardonnay lead: about 105 and 85 hectares in the three Hemel-en-Aarde wards together.', HEM),
    style=trim('Known for the two grapes of Burgundy, Pinot Noir and Chardonnay. The first vines came in 1975.', HEM))
put('za-paarl', taste=taste('Shiraz', 'Cabernet Sauvignon', 'Chenin Blanc', table=CAPE))
put('za-robertson', cape('Chardonnay', 'Sauvignon Blanc', 'Shiraz'),
    area=trim('A valley along the Breede River, east of Cape Town, with soil rich in lime.'),
    grapes=trim('Chardonnay, Sauvignon Blanc, Shiraz and Cabernet Sauvignon are the names to know. The area also makes fortified dessert wine.'),
    style=trim('Known for Chardonnay from lime-rich soil. There are reds from Shiraz and Cabernet Sauvignon too, and sweet fortified wines, the old speciality of the area.'),
    taste=taste('Chardonnay', 'Sauvignon Blanc', 'Shiraz', table=CAPE))
put('za-swartland', cape('Shiraz', 'Chenin Blanc', 'Cabernet Sauvignon'))
put('za-walker-bay', cape('Pinot Noir', 'Chardonnay', 'Sauvignon Blanc'),
    area=trim('The coast and hills around the seaside town of Hermanus, with several small wards such as Bot River and Stanford Foothills.'),
    style=trim('Best known for Pinot Noir and Chardonnay, above all from Hemel-en-Aarde. Sauvignon Blanc, Pinotage, Merlot and Shiraz grow here too.'),
    taste=own('Pinot Noir: light in colour, with a clear plant-like note. Chardonnay: lime, green apple, pear and melon.', S('https://www.wosa.co.za/The-Industry/Varieties-and-Styles/Red-Wine-Varieties/', 'Red wine varieties', 'Wines of South Africa (WOSA)'), WOSA))

# ================================================================ United Kingdom
GBR = S('https://winegb.co.uk/wines/regions/', 'Wine regions of Great Britain', 'WineGB (Wines of Great Britain)')
GBW = S('https://winegb.co.uk/?p=675', 'Still white wines', 'WineGB (Wines of Great Britain)')
GBS = S('https://winegb.co.uk/wines/styles/sparkling-wines/', 'Sparkling wines', 'WineGB (Wines of Great Britain)')
GBA = S('https://winegb.co.uk/blog/the-a-to-z-of-english-wine-week-2026/', 'The A to Z of English Wine Week 2026', 'WineGB (Wines of Great Britain)')
put('gb-hampshire',
    grapes=own('Chardonnay, Pinot Noir and Meunier, the three grapes of Champagne.', GBR),
    style=trim('Sparkling wine made the traditional way, like Champagne, from the same three grapes.'),
    taste=guide('General guide for British sparkling wine made the traditional way: complex, elegant and very fresh.', GBS))
put('gb-kent',
    eat(guide('General guide for English wine. Sparkling: fish and chips. Bacchus: asparagus, seafood, and Thai or Indian dishes. Chardonnay: smoked salmon, fish and goat’s cheese.', GBA, GBW), 'seafood veg cheese'),
    area=trim('The south-east corner of England, with chalk hills called the Kent Downs and a mild climate.', like='style'),
    grapes=trim('Chardonnay does very well here. Pinot Noir and Bacchus are the other names to know. No official list exists for Kent alone.', GBR),
    style=trim('Fresh sparkling wine made the traditional way, and a newer wave of still wines from grapes such as Bacchus and Chardonnay.', GBR),
    taste=guide('General guide for English wine. Sparkling: complex, elegant and very fresh. Bacchus: grassy and herbal, or full of fruit.', GBS, GBW))
put('gb-sussex', eat(guide('General guide for English wine. Sparkling: fish and chips. Still Chardonnay: smoked salmon, seafood, salads and goat’s cheese.', GBA, GBW), 'seafood veg cheese'))

# ================================================================ India
DIN = S('https://www.decanter.com/premium/an-introduction-to-indian-wine-533603/', 'An introduction to Indian wine', 'Decanter', 'reliable')
put('in-karnataka', food('Cabernet Sauvignon', 'Syrah', 'Viognier'),
    area=trim('South-west India. The best-known vineyards are in the Nandi Hills, at about 920 metres near Bengaluru. Others are in the Hampi Hills.', DIN),
    grapes=guide('General guide from a wine magazine, not an official page: Shiraz and Cabernet Sauvignon stand out. Merlot, Chenin Blanc, Sauvignon Blanc and Chardonnay grow here too.', DIN),
    style=guide('General guide from a wine magazine, not an official page: best known for red blends of Shiraz and Cabernet Sauvignon.', DIN),
    taste=guide('General guide from a wine magazine, not an official page: Cabernet Sauvignon has raspberry, cherry and blackcurrant. Shiraz has blueberry and cherry, with a meaty note.', DIN), temp=BOTH)
FAL = S('https://www.falstaff.com/en/nd/wines-from-the-indian-subcontinent-the-nashik-valley-in-maharashtra/', 'The Nashik Valley in Maharashtra', 'Falstaff', 'reliable')
put('in-nashik', food('Chenin Blanc', 'Sauvignon Blanc', 'Syrah'),
    area=own('Hilly land in Maharashtra, in the west of India, with a cooler climate. Most of India’s wineries are here. A magazine puts the vineyards at about 550 to 670 metres.', S('https://agriexchange.apeda.gov.in/MarketReport/Wine_Production_and_Trade_Update_New_Delhi_India_8-7-2019.pdf', 'India: wine production and trade update, 2019', 'USDA Foreign Agricultural Service, on the site of APEDA, Government of India'), DIN, FAL),
    grapes=guide('General guide from a wine magazine, not an official page: Chenin Blanc is the most important white. Sauvignon Blanc, Shiraz and Cabernet Sauvignon grow here too.', DIN),
    style=guide('General guide from a wine magazine, not an official page: fresh, fruity wines. Many of the sparkling wines are based on Chenin Blanc.', DIN),
    taste=taste('Chenin Blanc', after=' Indian wine in general is fresh and full of fruit.'), temp=BOTH)
ROWS310['in-nashik']['taste']['src'].append(DIN)

# ================================================================ China, Japan
DCH = S('https://www.decanter.com/sponsored/china-around-the-regions-540147/', 'China: around the regions (sponsored article)', 'Decanter', 'reliable')
NXA = S('https://nynct.nx.gov.cn/zwgk/zfxxgkml/gsgg/202511/W020251125401549589728.pdf', 'Plan for the grape and wine sector of Ningxia, 2023 (in Chinese)', 'Department of Agriculture and Rural Affairs of Ningxia')
XJG = S('https://gxt.xinjiang.gov.cn/gxt/gfxwj/201905/45c4f8f7b4d64fa096562f6df76d1b8a/files/%E6%96%B0%E7%96%86%E7%BB%B4%E5%90%BE%E5%B0%94%E8%87%AA%E6%B2%BB%E5%8C%BA%E8%91%A1%E8%90%84%E9%85%92%E4%BA%A7%E4%B8%9A%E5%8F%91%E5%B1%95%E8%A7%84%E5%88%92%282019-2025%E5%B9%B4%29.pdf', 'Plan for the wine sector of Xinjiang, 2019 to 2025 (in Chinese)', 'Government of Xinjiang')
DNX = S('https://www.decanter.com/premium/ningxia-chinas-rapidly-emerging-fine-wine-region-535584', 'Ningxia: China’s rapidly emerging fine wine region', 'Decanter', 'reliable')
put('cn-helanshan-dong-lu-pu-tao-jiu', food('Cabernet Sauvignon', 'Chardonnay', after=' No food guide was found for Marselan.'),
    grapes=own('About 90% red. The main reds are Cabernet Sauvignon, Cabernet Gernischt and Merlot. Whites include Chardonnay, Welschriesling and Riesling.', NXA),
    levels=own('Ningxia ranks its wineries. The press says that the ranking began in 2013, on the model of Bordeaux, covered 57 wineries in 2021 and is checked every two years.', NXA, DNX, S('https://www.chinadaily.com.cn/a/202109/27/WS6151bd58a310cdd39bc6be42.html', 'Ningxia wineries ranked, 27 September 2021', 'China Daily', 'reliable')),
    style=own('Mostly dry reds. The regional plan asks for more dry white and rosé.', NXA),
    taste=trim('Reds: rich, ripe and round. Whites: fresh and balanced.'))
put('cn-huanren-bing-jiu', eat(guide('General guide for ice wine: fruit desserts, cheesecake, ice cream, Brie or Stilton cheese.', ICE), 'cheese'),
    grapes=trim('Vidal, a white grape.'), levels=trim('The rules know only one level.'))
SHA = '65636'
put('cn-shacheng-pu-tao-jiu', food('Cabernet Sauvignon', after=' No food guide was found for Longyan or Marselan.'),
    area=trim('A basin about 700 metres high in Hebei province, along the Sanggan and Yang rivers.'),
    grapes=trim('Longyan (Dragon Eyes) is the main local grape. Marselan was first planted in China here. Many French grapes are allowed too.', DCH),
    style=trim('Whites are fresh, with rich fruit. Reds are full and firm. Rosés are soft and fruity.', like='grapes'))
put('cn-xinjiang', food('Cabernet Sauvignon', 'Chardonnay', after=' No food guide was found for Marselan.'),
    area=own('The far north-west of China, with about a third of the country’s wine grapes in 2018. The air is dry, with long sunshine and cool nights.', XJG),
    grapes=own('Cabernet Sauvignon leads the reds, and Chardonnay leads the whites.', XJG),
    style=own('The regional plan names dry wine for the Yanqi Basin, dry wine and ice wine for the Ili Valley, and sweet and dry wine for Turpan and Hami.', XJG),
    taste=none('no official page or wine magazine we checked describes the taste of Xinjiang wine as a whole.'))
put('cn-yantai-pu-tao-jiu', food('Cabernet Sauvignon', ('Cabernet Gernischt', 'Carmenère'), 'Chardonnay', after=' Cabernet Gernischt is the same grape as Carmenère.'))
put('jp-hokkaido',
    area=trim('The large northern island of Japan. The main wine areas are Yoichi, Iwamizawa, Furano and Ikeda.'),
    grapes=trim('Many grapes are allowed. Among them are Kerner, Müller-Thurgau and Bacchus for white, and Pinot Noir and Zweigelt for red.'))
YAM = S('https://www.pref.yamanashi.jp/documents/96873/wine_en.pdf', 'Yamanashi wine (leaflet)', 'Yamanashi Prefecture')
put('jp-shan-li',
    eat(trim('Koshu: sashimi, other Japanese dishes with fish or seafood, and lightly smoked fish. Muscat Bailey A: teriyaki meat.', YAM), 'seafood meat'),
    area=trim('A basin surrounded by high mountains, next to Tokyo. Most vineyards are around the city of Kofu. Japanese winemaking began here.', YAM),
    glass=guide('General guide for white wine: a stemmed glass with a fairly narrow bowl that closes in at the top.', S('https://www.bourgogne-wines.com/tips-and-tastings/choosing-and-serving-wine/serving-wine/what-kind-of-glass/choosing-the-right-wine-glass-for-an-intense-tasting-experience,3464,17602.html', 'Choosing the right wine glass for an intense tasting experience', 'BIVB, bourgogne-wines.com')),
    style=own('Light, dry white Koshu is the classic. Koshu also comes with a light barrel note or as orange wine. Muscat Bailey A gives mild reds, rosés and sparkling wines.', YAM),
    taste=trim('White Koshu is pale, subtle and elegant, with a light tart and astringent touch. Red Muscat Bailey A smells sweet, like strawberry, and has little tannin.', YAM))

# ================================================================ the rest of Europe and the east
put('at-kremstal', food('Grüner Veltliner', 'Riesling'))
put('bg-trakiyska-nizina', food('Merlot', 'Cabernet Sauvignon', after=' No food guide was found for Mavrud.'),
    grapes=trim('Reds include Mavrud, Pamid, Merlot, Cabernet Sauvignon and Pinot Noir. Whites include Dimyat, Red Misket and Chardonnay.'),
    taste=trim('Reds: cherry, sour cherry, blackberry and plum, with spice and chocolate. Rosé: wild strawberry and cherry. Whites: flowers and fruit.'), temp=ALL3)
CHA = S('https://swisswine.com/en/swiss-vineyards/wine-grapes/chasselas-en', 'Chasselas', 'Swiss Wine')
put('ch-lavaux',
    eat(own('Chasselas: cheese dishes such as fondue and raclette, lake fish, oysters, mussels and white meat.', CHA), 'cheese seafood poultry'),
    taste=own('Chasselas: apple, pear, citrus and lime blossom, light and elegant, with a mineral touch. Older wines can be nutty.', CHA), temp=own('Chasselas: 8–10 °C.', CHA))
CYM = S('https://cyprus-mail.com/2026/12/09/what-to-pour-with-meze-a-course-by-course-guide-to-cypriot-wines', 'What to pour with meze: a course-by-course guide to Cypriot wines', 'Cyprus Mail', 'reliable')
put('cy-koumandaria',
    eat(guide('General guide from a newspaper, not a rule of the region: hard salty cheese, dark chocolate, dried fruit and sweets with walnuts.', CYM), 'cheese'),
    glass=guide('General guide from a newspaper: a small glass.', CYM), temp=guide('General guide from a newspaper: lightly chilled. No official figure was found.', CYM))
put('ge-kakheti-kakhuri', say=[{'text': 'Kakheti', 'ipa': '[kʼäχe̞tʰi] (Georgian)', 'easy': 'kah-kheh-tee (kh as in Scottish “loch”)', 'src': [WIKT('კახეთი')]}])
put('hr-hrvatska-istra',
    eat(own('Malvazija: fresh fish and seafood. Teran: dry-cured ham, pasta with a sauce of local Boškarin beef, and meat dishes.', S('https://istra.hr/en/gourmet/800', 'Wines of Istria', 'Istria Tourist Board')), 'seafood pork pasta meat'), temp=BOTH)
put('hu-eger', say=[{'text': 'Eger', 'ipa': '[ˈɛɡɛr] (Hungarian)', 'easy': 'EG-er', 'src': [WIKT('Eger')]}])
PTF = S('https://www.winesofportugal.com/us/food-and-wine/portuguese-wine-with-food/', 'Portuguese wine with food', 'ViniPortugal (Wines of Portugal)')
put('pt-bairrada',
    eat(trim('Roast suckling pig is the famous local dish with Baga. Firm Bairrada reds also suit game, meaty stews and soft goat’s cheese.', PTF), 'pork meat cheese'),
    temp=guide('General guide: sparkling 6–8 °C, lively whites 10–12 °C, fuller whites 12–14 °C, reds 16–17 °C.', BIVB_T))
put('pt-lisboa', eat(own('Fernão Pires with seafood and Indian or Thai spices. Light reds from Óbidos, and reds from Alenquer, with white meat or plainly cooked red meat.', PTF), 'seafood poultry meat'))
put('ro-cotnari', food=none('the Romanian wine and tourism pages we checked give no food advice for these grapes.'), foods=[],
    say=[{'text': 'Cotnari', 'na': 'Wiktionary has a page for this name, but writes no pronunciation.'}],
    temp=guide('General guide for white wine: 10–12 °C for lively whites, 12–14 °C for fuller ones. No figure was found for the sweet wine.', BIVB_T))
put('ro-dealu-mare', food('Merlot', 'Cabernet Sauvignon', after=' No food guide was found for Fetească neagră.'), say=NO_SAY('Dealu Mare'))
put('sk-malokarpatska',
    eat(trim('Roast goose with local wine is the classic. Smoked trout goes with a dry white such as Silvaner.'), 'poultry seafood'),
    grapes=trim('The main whites include Welschriesling, Grüner Veltliner, Riesling, Müller-Thurgau and Silvaner. The main reds are Blaufränkisch, called Frankovka modrá here, and Saint Laurent.'),
    taste=trim('Full, with a strong taste, pleasant acidity and the scent of the grape. The official document names no flavours.'))


def apply(C):
    """Put the rows on the curated pages; p4_gaps.apply() calls this right after its own rows."""
    for i, rows in ROWS310.items():
        old, new = C[i], {}
        for k, r in rows.items():
            r = copy.deepcopy(r)
            if isinstance(r, dict) and r.pop('trim', None):
                like, drop = r.pop('like'), r.pop('drop')
                kept = [s for row in (k, like) if row for s in old[row].get('src', []) if s['tier'] != 'secondary' and not any(d in s['url'] for d in drop)]
                r['src'] = [s for n, s in enumerate(kept) if s['url'] not in {x['url'] for x in (*kept[:n], *r['src'])}] + r['src']
                assert r['src'], f'{i}.{k}: nothing good is left beside the row'
            new[k] = r
        old.update(new)
        if not old.get('foods'): old.pop('foods', None)
