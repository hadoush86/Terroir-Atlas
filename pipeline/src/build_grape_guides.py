"""Typical guidance for grape pages (taste, food, how to say it), toward the 20 curated grapes.

Every line is TYPICAL guidance from a named wine body or reliable source, summarised in our own words, never a rule.
Where-it-is-planted and where-the-rules-allow-it come from the atlas's own data (planted.json, the permitted lists).
Read 2026-12-17. Output: data/web/grape_guides.json
"""
from urllib.parse import unquote
import json, re
from pathlib import Path

OUT = Path(__file__).resolve().parents[2] / 'data' / 'web' / 'grape_guides.json'


def S(url, title, publisher, tier='official'):
    return {'url': url, 'title': title, 'publisher': publisher, 'tier': tier, 'accessed': '2026-12-17'}


def S2(url, title, publisher, tier='official'):
    return {'url': url, 'title': title, 'publisher': publisher, 'tier': tier, 'accessed': '2026-12-18'}


def WIKT(word):
    return S(f'https://en.wiktionary.org/wiki/{word}', f'“{word.replace("_", " ")}”, pronunciation', 'Wiktionary (CC BY-SA 4.0)', 'reliable')


def WIKT2(word):
    return S2(f'https://en.wiktionary.org/wiki/{word}', f'“{word.replace("_", " ")}”, pronunciation', 'Wiktionary (CC BY-SA 4.0)', 'reliable')


CIVB_CS = S('https://www.bordeaux.com/en/grape-varieties/cabernet-sauvignon/', 'Cabernet Sauvignon (grape variety)', 'Conseil Interprofessionnel du Vin de Bordeaux (bordeaux.com)')
NAPA_CS = S('https://www.napavalley.com/blog/napa-valley-cabernet-sauvignon/', 'Napa Valley Cabernet Sauvignon: its history, character and pairings', 'Visit Napa Valley (napavalley.com)', 'reliable')
BIVB_CH = S('https://www.bourgogne-wines.com/wine-and-terroir/our-grape-varietals-our-colors/chardonnay/chardonnay-a-bourgogne-original-that-has-travelled-the-world,2797,10602.html', 'Chardonnay: the ultimate interpreter of terroir', 'Bureau Interprofessionnel des Vins de Bourgogne (BIVB)')
BIVB_BGN = S('https://www.bourgogne-wines.com/wine-and-terroir/bourgogne-and-its-appellations/bourgogne,2458,9253.html?&args=Y29tcF9pZD0yMjc4JmFjdGlvbj12aWV3RmljaGUmaWQ9MjI1Jnw%3D', 'Bourgogne (regional appellation): white wines and food', 'Bureau Interprofessionnel des Vins de Bourgogne (BIVB)')
BIVB_PN = S('https://www.bourgogne-wines.com/wine-and-terroir/our-grape-varietals-our-colors/pinot-noir/the-bourgogne-wine-region-birthplace-of-the-pinot-noir-varietal,2798,10603.html', 'Pinot Noir: the prodigal child of the Bourgogne wine region', 'Bureau Interprofessionnel des Vins de Bourgogne (BIVB)')
DWI_PN = S('https://www.winesofgermany.com/our-wine/grape-varieties/grape-variety/94/sp%C3%A4tburgunder-pinot-noir', 'Spätburgunder / Pinot Noir (grape variety)', 'Deutsches Weininstitut (Wines of Germany)')
DWI_RI = S2('https://www.winesofgermany.com/our-wine/grape-varieties/grape-variety/105/riesling', 'Riesling (grape variety)', 'Deutsches Weininstitut (Wines of Germany)')
MW_FOOD = S2('https://www.weinland-mosel.de/de/aktuelles/show/lebhafte-mitspieler-fuer-viele-speisen', 'Lebhafte Mitspieler für viele Speisen (Mosel wine with food)', 'Moselwein e.V. (weinland-mosel.de)')
CIVB_SB = S2('https://www.bordeaux.com/en/grape-varieties/sauvignon-blanc/', 'Sauvignon blanc (grape variety)', 'Conseil Interprofessionnel du Vin de Bordeaux (bordeaux.com)')
NZ_SB = S2('https://www.nzwine.com/en/winestyles/sauvignonblanc/', 'Sauvignon Blanc', 'New Zealand Winegrowers (nzwine.com)')
FR_WIKT_SB = S2('https://fr.wiktionary.org/wiki/sauvignon_blanc', '“sauvignon blanc”, pronunciation', 'Wiktionary (CC BY-SA 4.0)', 'reliable')
WP_SB = S2('https://en.wikipedia.org/wiki/Sauvignon_blanc', 'Sauvignon blanc (pronunciation)', 'Wikipedia (CC BY-SA 4.0)', 'reliable')
RJ_TEMP = S2('https://riojawine.com/en-gb/the-designation/grape-varieties/tempranillo/', 'Tempranillo (grape variety)', 'Consejo Regulador DOCa Rioja (riojawine.com)')
RJ_CR = S2('https://riojawine.com/en-gb/blog/reserva-or-crianza-how-do-they-differ/', 'Reserva or Crianza? How do they differ?', 'Consejo Regulador DOCa Rioja (riojawine.com)')
ES_WIKT_TEMP = S2('https://es.wiktionary.org/wiki/tempranillo', '“tempranillo”, pronunciation', 'Wiktionary (CC BY-SA 4.0)', 'reliable')
CIVB_ME = S2('https://www.bordeaux.com/en/grape-varieties/merlot/', 'Merlot (grape variety)', 'Conseil Interprofessionnel du Vin de Bordeaux (bordeaux.com)')
NVV_ME = S2('https://napavalley.wine/articles/the-merlot-renaissance--147', 'The Merlot Renaissance', 'Napa Valley Vintners (napavalley.wine)')
WA_ME = S2('https://www.australianwine.com/our-wines/merlot', 'Merlot', 'Wine Australia (australianwine.com)')
NZ_ME = S2('https://www.nzwine.com/en/winestyles/merlot-cabernet/', 'Merlot Cabernet Sauvignon', 'New Zealand Winegrowers (nzwine.com)')
IR_SY = S2('https://www.vins-rhone.com/en/syrah-grape-variety', 'Syrah (grape variety)', 'Inter Rhône (vins-rhone.com)')
WA_SY = S2('https://www.australianwine.com/our-wines/shiraz', 'Shiraz', 'Wine Australia (australianwine.com)')
NZ_SY = S2('https://www.nzwine.com/en/winestyles/syrah/', 'Syrah', 'New Zealand Winegrowers (nzwine.com)')
FR_WIKT_SY = S2('https://fr.wiktionary.org/wiki/syrah', '“syrah”, pronunciation', 'Wiktionary (CC BY-SA 4.0)', 'reliable')
VL_CB = S2('https://www.vinsdeloire.fr/en/grape-varieties/chenin', 'Chenin (grape variety)', 'Vins de Loire / InterLoire (vinsdeloire.fr)')
WOSA_W = S2('https://www.wosa.co.za/The-Industry/Varieties-and-Styles/White-Wine-Varieties/', 'White Wine Varieties: Chenin Blanc (Steen)', 'Wines of South Africa (WOSA)')
WP_CB = S2('https://en.wikipedia.org/wiki/Chenin_blanc', 'Chenin blanc', 'Wikipedia (CC BY-SA 4.0)', 'reliable')
FR_WIKT_CB = S2('https://fr.wiktionary.org/wiki/chenin', '“chenin”, pronunciation', 'Wiktionary (CC BY-SA 4.0)', 'reliable')
IR_GR = S2('https://www.vins-rhone.com/en/grenache-noir-grape-variety', 'Grenache noir (grape variety)', 'Inter Rhône (vins-rhone.com)')
RJ_GR = S2('https://riojawine.com/en-gb/the-designation/grape-varieties/garnacha-tinta/', 'Garnacha tinta (grape variety)', 'Consejo Regulador DOCa Rioja (riojawine.com)')
WA_GR = S2('https://www.australianwine.com/our-wines/grenache', 'Grenache', 'Wine Australia (australianwine.com)')
ES_WIKT_GR = S2('https://es.wiktionary.org/wiki/garnacha', '“garnacha”, pronunciation', 'Wiktionary (CC BY-SA 4.0)', 'reliable')
VL_CF = S2('https://www.vinsdeloire.fr/en/grape-varieties/cabernet-franc', 'Cabernet Franc (grape variety)', 'Vins de Loire / InterLoire (vinsdeloire.fr)')
VL_CHINON = S2('https://www.vinsdeloire.fr/en/loire-wines/chinon', 'Chinon', 'Vins de Loire / InterLoire (vinsdeloire.fr)')
CIVB_CF = S2('https://www.bordeaux.com/en/grape-varieties/cabernet-franc/', 'Cabernet franc (grape variety)', 'Conseil Interprofessionnel du Vin de Bordeaux (bordeaux.com)')
WBC_RED = S2('https://winebc.com/varietals/red-wines/', 'Red Wine Varietals of British Columbia', 'Wines of British Columbia (Wine Growers British Columbia)')
WBC_PAIR = S2('https://winebc.com/our-wines/wine-food-pairing/', 'Food and Wine Pairing Tips', 'Wines of British Columbia (Wine Growers British Columbia)')
FR_WIKT_CF = S2('https://fr.wiktionary.org/wiki/cabernet_franc', '“cabernet franc”, pronunciation', 'Wiktionary (CC BY-SA 4.0)', 'reliable')
CAH_HIST = S2('https://vindecahors.fr/en/cahors-vineyard/history/', 'Cahors wine history', 'Vins de Cahors (vindecahors.fr)')
CAH_TERR = S2('https://vindecahors.fr/en/cahors-vineyard/terroirs/', 'Cahors wines terroirs', 'Vins de Cahors (vindecahors.fr)')
CIVB_MB = S2('https://www.bordeaux.com/en/grape-varieties/malbec/', 'Malbec (grape variety)', 'Conseil Interprofessionnel du Vin de Bordeaux (bordeaux.com)')
WOA_MB = S2('https://winesofargentina.org/en/varieties/malbec', 'Malbec', 'Wines of Argentina (winesofargentina.org)')
FR_WIKT_COT = S2('https://fr.wiktionary.org/wiki/c%C3%B4t', '“côt”, pronunciation', 'Wiktionary (CC BY-SA 4.0)', 'reliable')
CVC_SG = S2('https://www.consorziovinochianti.it/il-sangiovese-e-la-sua-corte/', 'Il Sangiovese e la sua corte', 'Consorzio Vino Chianti (consorziovinochianti.it)')
CVC_ID = S2('https://www.consorziovinochianti.it/identikit-chianti/', 'Identikit Chianti', 'Consorzio Vino Chianti (consorziovinochianti.it)')
CC_CHAR = S2('https://www.chianticlassico.com/en/wine/characteristics/', 'Characteristics (Sangiovese and the Chianti Classico 2000 project)', 'Consorzio Vino Chianti Classico (chianticlassico.com)')
BRUN_WINES = S2('https://www.consorziobrunellodimontalcino.it/en/583/wines', 'Brunello di Montalcino and Rosso di Montalcino (characteristics, serving and pairings)', 'Consorzio del Vino Brunello di Montalcino')
BRUN_TERR = S2('https://www.consorziobrunellodimontalcino.it/en/567/territory', 'Montalcino and Brunello: Territory and History', 'Consorzio del Vino Brunello di Montalcino')
VT_CH = S2('https://www.visittuscany.com/en/flavors/chianti-docg/', 'Chianti DOCG', 'Visit Tuscany (official tourism site of the Tuscany Region)', 'reliable')
LV_NEB_VAR = S2('https://www.langhevini.it/i-vitigni-del-territorio/nebbiolo/', 'Nebbiolo (vitigno)', 'Consorzio di Tutela Barolo Barbaresco Alba Langhe e Dogliani (langhevini.it)')
LV_BAROLO = S2('https://www.langhevini.it/en/le-denominazioni-tutelate-dal-consorzio/barolo-docg/', 'Barolo DOCG', 'Consorzio di Tutela Barolo Barbaresco Alba Langhe e Dogliani (langhevini.it)')
LV_BARBARESCO = S2('https://www.langhevini.it/en/le-denominazioni-tutelate-dal-consorzio/barbaresco-docg/', 'Barbaresco DOCG', 'Consorzio di Tutela Barolo Barbaresco Alba Langhe e Dogliani (langhevini.it)')
LV_NEB_ALBA = S2('https://www.langhevini.it/en/le-denominazioni-tutelate-dal-consorzio/nebbiolo-dalba-doc/', 'Nebbiolo d’Alba DOC', 'Consorzio di Tutela Barolo Barbaresco Alba Langhe e Dogliani (langhevini.it)')
LV_LANGHE = S2('https://www.langhevini.it/en/langhe/', 'The Langhe (gastronomic pairings)', 'Consorzio di Tutela Barolo Barbaresco Alba Langhe e Dogliani (langhevini.it)')
LV_BARB_VAR = S2('https://www.langhevini.it/i-vitigni-del-territorio/barbera/', 'Barbera (vitigno)', 'Consorzio di Tutela Barolo Barbaresco Alba Langhe e Dogliani (langhevini.it)')
LV_BARB_ALBA = S2('https://www.langhevini.it/en/le-denominazioni-tutelate-dal-consorzio/barbera-dalba-doc/', 'Barbera d’Alba DOC', 'Consorzio di Tutela Barolo Barbaresco Alba Langhe e Dogliani (langhevini.it)')
CBA_DOCG = S2('https://www.viniastimonferrato.it/denominazioni/barbera-asti-docg/', 'Barbera d’Asti DOCG (grape, tasting and pairings)', 'Consorzio Barbera d’Asti e Vini del Monferrato (viniastimonferrato.it)')
IT_WIKT_BARB = S2('https://it.wiktionary.org/wiki/barbera', '“barbera”, Italian pronunciation', 'Wiktionary (CC BY-SA 4.0)', 'reliable')

G = {
    'cabernet-sauvignon': {
        'say': {'text': 'Cabernet Sauvignon', 'ipa': '/kæbə(ɹ)ˈneɪ səʊvɪˈnjɒn/', 'easy': 'kab-er-NAY soh-vin-YON', 'src': [WIKT('Cabernet_Sauvignon')]},
        'taste': {'text': 'Powerful and structured, with firm tannins. Very aromatic: blackcurrant (cassis), liquorice and mint, with a hint of forest floor as it ages. Its tannin lets it age for many years.', 'src': [CIVB_CS, NAPA_CS]},
        'history': {'text': 'An old Bordeaux variety and the natural offspring of Cabernet Franc and Sauvignon Blanc, forming a core grape of Bordeaux and Napa Valley.', 'src': [NAPA_CS, CIVB_CS]},
        'about': {'text': 'Small bunches of tiny berries; it ripens late, likes oak and does best on warm, gravelly soils.', 'src': [NAPA_CS, CIVB_CS]},
        'food': {'text': 'Rich meat such as beef and lamb (a steakhouse classic), braised lamb shank or osso buco; mushrooms and stewed beans; firm cheeses such as Cheddar, Gouda, aged Parmesan or Pecorino.', 'src': [NAPA_CS]},
    },
    'chardonnay-blanc': {
        'say': {'text': 'Chardonnay', 'ipa': '/ˌʃɑː(ɹ)dəˈneɪ/', 'easy': 'shar-duh-NAY', 'src': [WIKT('Chardonnay')]},
        'taste': {'text': 'Not strongly aromatic itself, so it shows its place. Pale gold with green glints when young, deeper gold with age or oak. In Chablis: citrus, green apple, flint (silex); in the Côte de Beaune: white-fleshed fruit with floral, creamy and oaky notes; further south: fresh fruit and nuts, with honey and vanilla after barrel ageing.', 'src': [BIVB_CH]},
        'history': {'text': 'Named after the village of Chardonnay in the Mâconnais (Burgundy), where it originated before travelling to wine regions around the world.', 'src': [BIVB_CH]},
        'about': {'text': 'Grown widely because it adapts well across climates; in Burgundy it does best on marl and limestone.', 'src': [BIVB_CH]},
        'food': {'text': 'White Bourgogne (Chardonnay) as an aperitif, with fish and shellfish, onion tart, and soft or hard cheeses such as Brie, Vacherin, Mont d’Or, Beaufort, Comté and Gruyère.', 'src': [BIVB_BGN]},
    },
    'pinot-noir': {
        'say': {'text': 'Pinot Noir', 'ipa': '/ˌpiːnəʊ ˈnwɑː(ɹ)/', 'easy': 'PEE-noh NWAHR', 'src': [WIKT('Pinot_Noir')]},
        'taste': {'text': 'Usually bright ruby, paling to brick with age. Young: red and black berries (cherry, blackcurrant, strawberry), sometimes pepper and cinnamon; with age: jam or kirsch, mushroom, truffle and leather. Rounded, with delicate tannins.', 'src': [BIVB_PN, DWI_PN]},
        'serving': {'text': '16–18 °C (the German Wine Institute’s guide for fuller Pinot Noirs).', 'src': [DWI_PN]},
        'history': {'text': 'Native to Burgundy, first written of in 1375; also grown in Germany as Spätburgunder, where it is the main red grape at about 11 % of German vineyards.', 'src': [BIVB_PN, DWI_PN]},
        'about': {'text': 'Fine-skinned, hard to grow and very prone to vine diseases, it needs a northerly climate.', 'src': [BIVB_PN]},
        'food': {'text': 'Fuller Pinot Noirs with roasts, game or a cheese platter.', 'src': [DWI_PN]},
    },
    'riesling-weiss': {
        'say': {'text': 'Riesling', 'ipa': '/ˈɹiːzlɪŋ/', 'easy': 'REEZ-ling', 'src': [WIKT2('Riesling')]},
        'taste': {'text': 'Pale yellow to greenish-yellow, with peach or apple aromas and racy acidity. Wines from slate soils often show a mineral or flint note, and older bottles can develop a petrol tone. Made across dry, off-dry, noble-sweet (Beerenauslese, Eiswein) and sparkling styles; top wines age for decades.', 'src': [DWI_RI]},
        'history': {'text': 'First documented in Germany on 13 March 1435 (Rheingau) and in 1465 (Mosel), with records in Rheinhessen and the Palatinate from the late 15th and early 16th centuries, and recommended by the state in the 17th and 18th centuries.', 'src': [DWI_RI]},
        'about': {'text': 'Slow-ripening white grape needing late autumn sun on heat-retaining slopes. Germany grows about 45 % of the world’s Riesling (24,233 ha in 2024), led by Pfalz, Rheinhessen, Mosel and Rheingau. Unrelated to Welschriesling.', 'src': [DWI_RI]},
        'food': {'text': 'Light Kabinett as an aperitif or with canapés and antipasti; dry Riesling with grilled fish, poultry without heavy sauces, salade niçoise, minestrone or vegetable lasagne; off-dry Riesling with spicy Asian dishes such as Sichuan cooking, ginger, chilli or red curry.', 'src': [MW_FOOD]},
    },
    'sauvignon-blanc': {
        'say': {'text': 'Sauvignon Blanc', 'ipa': '/so.vi.ɲɔ̃ blɑ̃/', 'easy': 'soh-vee-NYON BLAHN', 'src': [FR_WIKT_SB, WP_SB]},
        'taste': {'text': 'Pale straw-yellow, bright and zesty with lively acidity. In Bordeaux: citrus, boxwood and fig leaf with a delicate mineral edge; in New Zealand: pungently aromatic with red capsicum (bell pepper), gooseberry, cut grass, tomato stalk, grapefruit or lime, and passionfruit or tropical notes (riper stone fruit in warmer areas).', 'src': [CIVB_SB, NZ_SB]},
        'history': {'text': 'Believed to have originated in Bordeaux (44 % of Bordeaux’s white plantings, often blended with Sémillon). Commercially produced in New Zealand from the 1970s (first Marlborough vines planted in 1975), becoming New Zealand’s most widely planted variety.', 'src': [CIVB_SB, NZ_SB]},
        'about': {'text': 'Early-ripening, thick-skinned white variety with small clusters and a short vegetative cycle; sensitive to spring frost and oidium, and also sensitive to noble rot in sweet wines such as Sauternes.', 'src': [CIVB_SB]},
        'food': {'text': 'Seafood, shellfish and white fish (especially with citrus or garlic sauces), crunchy summer salads, capsicum, and tangy dishes with tomatoes or vinegar-based dressings.', 'src': [NZ_SB]},
    },
    'tempranillo-tinto': {
        'say': {'text': 'Tempranillo', 'ipa': '[t̪ẽmpɾaˈniʝo]', 'easy': 'tem-prah-NEE-yoh', 'src': [ES_WIKT_TEMP]},
        'taste': {'text': 'Aromas of red and black fruits (plum, strawberry, forest berries) with violet and wild-flower notes. Carbonic-fermented young reds show bright red fruit; oak-aged wines develop vanilla, cocoa, liquorice, and with bottle age tobacco, leather and truffle.', 'src': [RJ_TEMP, RJ_CR]},
        'history': {'text': 'Considered autochthonous to Rioja, where its name reflects its early ripening (“early grape”). It forms the core of Rioja’s red wines (79.84 % of total vineyard area, 87.78 % of reds) and is known across Spain as Cencibel, Tinto Fino, Tinto de Toro, Tinto del País and Ull de Llebre.', 'src': [RJ_TEMP]},
        'about': {'text': 'Thick-skinned black grape with a short growing cycle, sensitive to pests and diseases and low in drought resistance; versatile across rosés, young carbonic reds and long-ageing reds.', 'src': [RJ_TEMP]},
        'food': {'text': 'Younger oak-aged styles (such as Rioja Crianza) with pasta, grilled meats, soft cheeses and barbecues; older, more structured styles (such as Reserva) with more elaborate dishes and red meat.', 'src': [RJ_CR]},
    },
    'merlot-noir': {
        'say': {'text': 'Merlot', 'ipa': '/mɛɹˈloʊ/', 'easy': 'mair-LOH', 'src': [WIKT2('Merlot')]},
        'taste': {'text': 'Deep, saturated colour with hallmark notes of cherry, plum, fig and violet; supple, rounded and velvety in texture, adding touches of chocolate or coffee with age.', 'src': [CIVB_ME]},
        'serving': {'text': '17 °C (63 °F), New Zealand Winegrowers’ serving guide for Merlot and Merlot–Cabernet reds.', 'src': [NZ_ME]},
        'history': {'text': 'Originates in Southwest France with Bordeaux as its historic cradle—the natural offspring of Cabernet Franc and Magdeleine Noire des Charentes. Earliest recorded mention in 1784; named after the little blackbird (merle) for its dark berries. Now Bordeaux’s dominant red grape (60 % of the AOP’s plantings) and key in Saint-Émilion, Pomerol and Fronsac, and first planted in Australia in the 1960s (1965).', 'src': [CIVB_ME, NVV_ME, WA_ME]},
        'about': {'text': 'Early-ripening black variety adaptable to cooler soils; grown across Bordeaux’s clay-limestone slopes as well as New Zealand, Australia (8,477 ha) and Napa Valley.', 'src': [CIVB_ME, WA_ME, NZ_ME]},
        'food': {'text': 'Duck, pork sausages, meat-based pasta dishes, braises and winter casseroles; red meats, game and strong cheeses.', 'src': [WA_ME, NZ_ME]},
    },
    'syrah': {
        'say': {'text': 'Syrah (Shiraz)', 'ipa': '/si.ʁa/ · Shiraz: /ʃɪˈɹɑːz/', 'easy': 'see-RAH · shi-RAHZ', 'src': [FR_WIKT_SY, WIKT2('Shiraz')]},
        'taste': {'text': 'Tannic with moderate acidity; red and black fruits (raspberry, redcurrant, blueberry, blackberry, plum), violet and mignonette, and savoury black pepper, truffle, liquorice and menthol, evolving toward musk, truffle, leather, pepper and liquorice with age. Top Australian Shiraz ages for 20 years and beyond.', 'src': [IR_SY, WA_SY, NZ_SY]},
        'history': {'text': 'Once thought to come from Persia or Syracuse, genetic analysis shows Syrah took root in Savoie and the Ardèche in south-eastern France. Forms the backbone of the Northern Rhône crus (Côte-Rôtie, Hermitage, Crozes-Hermitage, Saint-Joseph, Cornas) and accounts for 29.11 % of Rhône vineyard area. Known as Shiraz in Australia, where first plantings date from the early 1800s (39,900 ha total).', 'src': [IR_SY, WA_SY]},
        'about': {'text': 'Forms the single red variety permitted in Northern Rhône crus such as Hermitage and Côte-Rôtie, and thrives across diverse climates from cool alpine-influenced slopes to warm Australian valleys.', 'src': [IR_SY, WA_SY]},
        'food': {'text': 'Cured meats, rare or roasted red meat, barbecued beef with full-flavoured sauces, stews and casseroles, Peking duck, tomato-based pasta or pizza, and firm aged cheeses.', 'src': [WA_SY, NZ_SY]},
    },
    'chenin-blanc': {
        'say': {'text': 'Chenin Blanc (Steen)', 'ipa': '/ʃənɛ̃ blɑ̃/ · Steen: /stɪərn/', 'easy': 'shuh-NAN BLAHN · STEERN', 'src': [FR_WIKT_CB, WP_CB]},
        'taste': {'text': 'Prized for lively acidity and notable longevity across dry, medium-dry, sparkling and sweet botrytised styles: apple, quince, greengage and white flowers (acacia) with chalky mineral notes in the Loire, and ripe pear or tropical fruit in warmer climates, gaining honey with age.', 'src': [VL_CB, WOSA_W, WP_CB]},
        'history': {'text': 'Cultivated in the Loire Valley since at least the 9th century (845 royal abbey records in Anjou) by monks, and planted around Mont Chenin in Touraine by 1496 (later studied there 1520–1535). Cuttings were sent to the Cape in 1655 under Jan van Riebeeck, where it became known as Steen until identified as Chenin blanc in 1965 and remains South Africa’s most widely cultivated variety.', 'src': [VL_CB, WOSA_W, WP_CB]},
        'about': {'text': 'Flourishes especially in Anjou and Touraine (Vouvray, Savennières, Coteaux du Layon) and across South Africa’s vineyards, where it is also used for sparkling wines, sweet wines and brandy distillation.', 'src': [VL_CB, WOSA_W]},
        'food': {'text': 'Dry styles with salads, fish and chicken; medium-dry wines with cream sauces and pâté; sweeter styles to balance spicy Asian and Hispanic dishes.', 'src': [WP_CB]},
    },
    'garnacha-tinta': {
        'say': {'text': 'Grenache / Garnacha', 'ipa': '/ɡʁə.naʃ/ · Garnacha: /ɡaɾˈnat͡ʃa/', 'easy': 'gruh-NAHSH · gar-NAH-chah', 'src': [WIKT2('grenache'), ES_WIKT_GR]},
        'taste': {'text': 'Fruity, round and generous, with weight, volume and high alcohol potential; aromas of raspberry, cherry, blackberry and dried plum with violet, pepper, spice and earth. Made across dry reds, balanced rosés and sweet Vins Doux Naturels; lighter Australian styles echo Pinot Noir and top acidic examples can age 5–10 years or more.', 'src': [IR_GR, RJ_GR, WA_GR]},
        'serving': {'text': 'Lighter summer Grenache reds can be chilled for 15 minutes before serving (Wine Australia).', 'src': [WA_GR]},
        'history': {'text': 'Originates in Spain (Aragon), where Rioja knows it as Garnacha Tinta (7.40 % of Rioja reds, 6.37 % of all Rioja vineyards; synonyms include Cannonao and Tinto Aragonés). Most widely planted variety in the Southern Rhône (41.77 % of vineyards, anchoring Châteauneuf-du-Pape, Gigondas, Vacqueyras, Rasteau and Tavel), and planted in Australia from the mid-1800s (1,507 ha today), where some of the world’s oldest continuously producing vines survive.', 'src': [IR_GR, RJ_GR, WA_GR]},
        'about': {'text': 'Vigorous, productive and resistant to drought, thriving on dry, poor soils and traditionally trained as gobelet (bush vines); sensitive to coulure (bunch drop), mildew and botrytis.', 'src': [IR_GR, RJ_GR]},
        'food': {'text': 'Cured meats, game, grilled meats, lighter Thai curries and spicy dishes, and hard cheeses such as Parmigiano (Wine Australia).', 'src': [WA_GR]},
    },
    'cabernet-franc': {
        'say': {'text': 'Cabernet Franc', 'ipa': '/ka.bɛʁ.nɛ fʁɑ̃/', 'easy': 'kab-er-NAY FRAHN', 'src': [FR_WIKT_CF]},
        'taste': {'text': 'Moderately coloured ruby; light to medium body with lively acidity and fine, supple, silky tannins. Fresh aromas of raspberry, blackcurrant, violet, green bell pepper and fresh herbs (or subtle herbaceous and tobacco notes in British Columbia); structured Loire reds such as Chinon develop stewed black fruit, sweet spices and game.', 'src': [VL_CF, CIVB_CF, WBC_RED, VL_CHINON]},
        'serving': {'text': '14 °C, Vins de Loire’s serving guide for red Chinon (Cabernet Franc).', 'src': [VL_CHINON]},
        'history': {'text': 'Originated in the Spanish Basque Country (Acheria) and likely the oldest of Bordeaux’s cépages; genetic parent of Cabernet Sauvignon with Sauvignon Blanc. Cultivated in the Loire Valley since the 11th century by the monks of Bourgueil Abbey, where it became central to Chinon, Bourgueil, Saint-Nicolas-de-Bourgueil and Saumur-Champigny. Covers 9 % of Bordeaux’s red vineyard area (roughly one-third of Saint-Émilion; called Bouchet in Libournais and Breton in the Loire) and 380 ha in British Columbia.', 'src': [CIVB_CF, VL_CF, WBC_RED]},
        'about': {'text': 'Medium clusters with small round berries, ripening between Merlot and Cabernet Sauvignon; well adapted to cooler climates and well-exposed clay-limestone or sandy soils, needing care against frost, drought and powdery mildew.', 'src': [CIVB_CF, VL_CF]},
        'food': {'text': 'Roast chicken, roasted or grilled pork, red meats, duck, sausage, lamb, veal, hearty fish dishes, Comté and other hard or soft cheeses, and dark chocolate desserts.', 'src': [WBC_PAIR, VL_CHINON]},
    },
    'cot': {
        'say': {'text': 'Malbec / Côt', 'ipa': '/ˈmæl.bɛk/ (French /mal.bɛk/) · Côt: /ko/', 'easy': 'MAL-bek · KOH', 'src': [WIKT2('malbec'), FR_WIKT_COT]},
        'taste': {'text': 'Deep, dark colour with generous fruit (cherries, strawberries, plums, raisins) alongside spice, black pepper, leather or jasmine, and coffee, vanilla or chocolate from oak. Firm, structured tannins with ageing potential in Cahors and Bordeaux; sweet, silky tannins in warm Argentine styles.', 'src': [CIVB_MB, WOA_MB]},
        'history': {'text': 'Native to Quercy and Cahors in south-west France, where its ampelographic name is Côt (also called Auxerrois or Noir de Pressac), descended from Prunelard and Magdeleine Noire des Charentes. Documented in the 16th century as grown in Cahors for at least 600 years and planted by King Francis I at Fontainebleau in 1531; reached Bordeaux in the 17th century and took the name Malbec from Monsieur Malbeck in Saint-Émilion (2.2 % of Bordeaux reds today). Cahors gained VDQS status in 1951 and AOC in 1971, while in Argentina Malbec has been the most cultivated grape since 2011.', 'src': [CAH_HIST, CIVB_MB, WOA_MB]},
        'about': {'text': 'Vigorous, early-ripening black grape with deep roots resilient to heat and water stress; grows across Lot River alluvial terraces (~60 % of AOC Cahors) and Causse limestone plateaus (~40 %), plus clay-limestone soils in Bordeaux.', 'src': [CIVB_MB, CAH_TERR]},
        'food': {'text': 'Argentine barbecue (asado) above all, and also pasta, pizza, tamales and even sushi (Wines of Argentina).', 'src': [WOA_MB]},
    },
    'sangiovese': {
        'say': {'text': 'Sangiovese', 'ipa': '/san.d͡ʒoˈve.ze/', 'easy': 'sahn-joh-VEH-zeh', 'src': [WIKT2('sangiovese')]},
        'taste': {'text': 'Translucent ruby red turning garnet with age, with marked acidity, firm tannic backbone and a refined floral nose (violet). Primary aromas of cherry, plum and red or dark berries; oak-aged and long-matured styles such as Brunello di Montalcino develop undergrowth, aromatic wood, vanilla, coffee, tobacco and jam, ageing 10–30 years or more.', 'src': [CVC_SG, CVC_ID, BRUN_WINES]},
        'serving': {'text': '18 °C for younger Sangiovese (Rosso di Montalcino) and 18–20 °C in ample rounded crystal glasses for mature Brunello di Montalcino, decanting very old bottles (Consorzio del Vino Brunello di Montalcino).', 'src': [BRUN_WINES]},
        'history': {'text': 'Native Italian black variety first documented in the 16th century by Giovan Vettorio Soderini as Sangiocheto/Sangioveto; its name is linked to San Giovanni Valdarno, early budding around St John’s Day or Latin sanguis Jovis (“blood of Jupiter”). Accounts for 11 % of Italy’s national vineyard area (Consorzio Vino Chianti) and anchors Tuscany’s flagship reds: Chianti (60–100 %), Chianti Classico (80–100 %) and 100 % Sangiovese Brunello di Montalcino (first DOCG in 1980, locally called Brunello and pioneered by Clemente Santi in the 1860s).', 'src': [CVC_SG, CC_CHAR, BRUN_TERR]},
        'about': {'text': 'A diverse family of over 100 clones (including seven “Chianti Classico 2000” clones approved after a 16-year consortium study); moderately late-ripening (mid-September to mid-October) with compact clusters needing good airflow, sun exposure and stony clay-limestone soils.', 'src': [CVC_SG, CC_CHAR]},
        'food': {'text': 'Younger Sangiovese (such as Chianti or Rosso di Montalcino) with ragù pasta, composite risottos, poultry, pork or veal with sauce and stews; structured aged wines (Riserva, Brunello) with red meats, game, mushrooms, truffles and aged cheeses such as Tuscan pecorino.', 'src': [BRUN_WINES, VT_CH]},
    },
    'nebbiolo': {
        'say': {'text': 'Nebbiolo', 'ipa': '/ˌnɛbiˈoʊloʊ/', 'easy': 'neb-ee-OH-loh', 'src': [WIKT2('Nebbiolo')]},
        'taste': {'text': 'Ruby red evolving to intense garnet, producing powerful, dry, deeply structured and long-lived wines with firm, complex tannins and high acidity. Aromas combine small red fruits (raspberry, wild strawberry, cherry in spirit, red-fruit jam) with rose, geranium and withered violet, plus spice (cinnamon, pepper, nutmeg, vanilla) and, with age, liquorice, cocoa, tobacco and leather.', 'src': [LV_BAROLO, LV_BARBARESCO, LV_NEB_ALBA, LV_NEB_VAR]},
        'history': {'text': 'Piedmont’s oldest native black grape variety; its name derives from nebbia (“fog”), linked either to the heavy bloom on its berries or to its late October harvest as autumn mists arrive. Defined as a dry, long-ageing wine in the mid-19th century around Alba—Barolo via Count Cavour and Marchioness Giulia Colbert Falletti, and Barbaresco via Prof. Domizio Cavazza—earning DOC in 1966 and DOCG in 1980 alongside Nebbiolo d’Alba across 25 municipalities on both banks of the Tanaro River.', 'src': [LV_NEB_VAR, LV_BAROLO, LV_BARBARESCO, LV_NEB_ALBA]},
        'about': {'text': 'Buds early in April and ripens late (harvested in the second half of October), making it highly sensitive to spring frost, soil and microclimate. Thrives on sunny south- to south-west-facing calcareous and tuffaceous hillsides at 200–450 m altitude, where small shifts in slope and soil yield markedly different wines.', 'src': [LV_NEB_VAR]},
        'food': {'text': 'Traditional Langhe pairings from the Consorzio di Tutela Barolo Barbaresco Alba Langhe e Dogliani: dishes with Alba white truffle, carne all’albese, vitello tonnato, tajarin egg pasta and ravioli del plin.', 'src': [LV_LANGHE]},
    },
    'barbera-nera': {
        'say': {'text': 'Barbera', 'ipa': '/barˈbɛra/', 'easy': 'bar-BEH-rah', 'src': [IT_WIKT_BARB, WIKT2('Barbera')]},
        'taste': {'text': 'Deep, bright ruby red (purplish when young) turning garnet with age, marked by vibrant natural acidity, soft ripe tannins and full-bodied drinkability. Aromas of cherry, blackberry, raspberry, plum and red-fruit jam with spicy notes of cinnamon, green pepper and, after wood ageing (Superiore), vanilla, cocoa, liquorice and coffee; ranges from fresh stainless-steel wines to structured oak-aged bottles capable of ageing 10 years or more.', 'src': [LV_BARB_ALBA, CBA_DOCG]},
        'history': {'text': 'Ancient native black variety of Piedmont’s Monferrato hills, first historically documented in 1512 and introduced to the Alba hills in the second half of the 17th century. Spread widely in the late 19th century (1860–1870 and post-phylloxera replanting) for its vigour and reliability, now accounting for roughly 30 % of Piedmont’s ~43,000 ha regional vineyard area (Consorzio Barbera d’Asti). Barbera d’Asti became DOC in 1970 and DOCG in 2008.', 'src': [CBA_DOCG, LV_BARB_VAR, LV_BARB_ALBA]},
        'about': {'text': 'Buds in April and is harvested in late September to early October; adaptable and vigorous, traditionally Guyot-trained. Shows clear sensitivity to terroir—calcareous-clay marls (“terre bianche”) in the Langhe and Monferrato give supple, structured wines whose lively acidity balances oak ageing.', 'src': [LV_BARB_VAR, LV_BARB_ALBA, CBA_DOCG]},
        'food': {'text': 'Everyday steel-fermented styles work throughout a meal; oak-aged Superiore styles pair with rich meat dishes, furred and feathered game, and aged or blue-veined cheeses (Consorzio Barbera d’Asti e Vini del Monferrato).', 'src': [CBA_DOCG]},
    },
    # ---- Batch 4, Chunk 1: Spain (2026-12-20) ----
    'monastrell': {
        'also_called': 'Mourvèdre (France), Mataro (Australia, California)',
        'say': {'text': 'Monastrell (FR Mourvèdre)', 'ipa': '/muʁ.vɛdʁ/ (French Mourvèdre)', 'easy': 'moh-nah-STREHL (Fr. moor-VEH-druh)', 'src': [{'url': 'https://fr.wiktionary.org/wiki/mourv%C3%A8dre', 'title': '“mourvèdre”, pronunciation', 'publisher': 'Wiktionary (CC BY-SA 4.0)', 'accessed': '2026-12-20', 'tier': 'reliable'}]},
        'taste': {'text': 'Deep-coloured, warm and complex reds with powerful tannins, aromatic intensity, medium acidity and a silky mouth-feel; jammy red and dark berries (blackberry, cherry, plum), Mediterranean herbs, flowers, earthy cocoa notes and spice. Also produces fruity, full-bodied rosés and dense, dried-fruit sweet wines (DO Jumilla; ICEX).', 'src': [
            {'url': 'https://jumilla.wine/en/our-grape-varieties/', 'title': 'Jumilla Grape Varieties: Monastrell (Mourvèdre) and More', 'publisher': 'Consejo Regulador DOP Jumilla (jumilla.wine)', 'accessed': '2026-12-20', 'tier': 'official'},
            {'url': 'https://www.foodswinesfromspain.com/en/wine/articles/2026/july/monastrell-is-having-a-moment', 'title': 'Monastrell Is Having a Moment', 'publisher': 'Foods and Wines from Spain (ICEX)', 'accessed': '2026-12-20', 'tier': 'official'},
        ]},
        'serving': {'text': 'General guide by style: 16–17 °C for Monastrell reds in a wide-bowled stemmed glass (above 18 °C alcohol can taste hot); serve Monastrell rosés chilled at 10–12 °C. No variety-specific serving temperature is published on DOP Jumilla’s grape page.', 'src': [
            {'url': 'https://www.bourgogne-wines.com/tips-and-tastings/choosing-and-serving-wine/serving-wine/what-temperature/serving-temperature-revealing-aromas,3465,17603.html', 'title': 'Serving temperature, revealing aromas (general guide by wine type)', 'publisher': 'BIVB, bourgogne-wines.com', 'accessed': '2026-12-16', 'tier': 'official'},
            {'url': 'https://www.bourgogne-wines.com/tips-and-tastings/choosing-and-serving-wine/serving-wine/what-kind-of-glass/choosing-the-right-wine-glass-for-an-intense-tasting-experience,3464,17602.html', 'title': 'Choosing the right wine glass (general guide)', 'publisher': 'BIVB, bourgogne-wines.com', 'accessed': '2026-12-16', 'tier': 'official'},
            {'url': 'https://jumilla.wine/en/our-grape-varieties/', 'title': 'Jumilla Grape Varieties: Monastrell (Mourvèdre) and More', 'publisher': 'Consejo Regulador DOP Jumilla (jumilla.wine)', 'accessed': '2026-12-20', 'tier': 'official'},
        ]},
        'food': {'text': 'Monastrell reds pair with lamb, game (feather and fur), stews, roasted root vegetables, black olives and charcoal-grilled meats; Monastrell rosés pair with rice dishes (paella) and marinated fish; sweet Monastrell Dulce pairs with dark chocolate and Murcian red-wine-soaked goat cheese (DOP Jumilla).', 'src': [
            {'url': 'https://jumilla.wine/en/blog/a-food-lovers-guide-to-jumilla-with-wine-pairings/', 'title': 'A Food Lover’s Guide to Jumilla (with Wine Pairings)', 'publisher': 'Consejo Regulador DOP Jumilla (jumilla.wine)', 'accessed': '2026-12-20', 'tier': 'official'},
            {'url': 'https://jumilla.wine/en/wine-tourism-and-fine-dining/', 'title': 'Wine Tourism in Jumilla: Visits, Food and Fine Dining', 'publisher': 'Consejo Regulador DOP Jumilla (jumilla.wine)', 'accessed': '2026-12-20', 'tier': 'official'},
        ]},
        'history': {'text': 'Ancestral Spanish red grape cultivated along Spain’s Mediterranean coast since around 500 BC (ICEX); known as Mourvèdre in France and Mataro in Australia and California. Today Spain’s fourth most important red variety, anchoring Jumilla (~70 % of vineyards), Yecla (80 %), Bullas (70 %), Alicante (60 %) and Almansa (~10 %). Many southeastern Spanish vineyards still survive ungrafted (“pie franco”) on sandy/limestone soils that resisted phylloxera (ICEX; DOP Jumilla).', 'src': [
            {'url': 'https://www.foodswinesfromspain.com/en/wine/articles/2026/july/monastrell-is-having-a-moment', 'title': 'Monastrell Is Having a Moment', 'publisher': 'Foods and Wines from Spain (ICEX)', 'accessed': '2026-12-20', 'tier': 'official'},
            {'url': 'https://jumilla.wine/en/our-grape-varieties/', 'title': 'Jumilla Grape Varieties: Monastrell (Mourvèdre) and More', 'publisher': 'Consejo Regulador DOP Jumilla (jumilla.wine)', 'accessed': '2026-12-20', 'tier': 'official'},
        ]},
        'about': {'text': 'Erect vine with thick, short canes, pentagonal three-lobed leaves and small-to-medium compact bunches of thick-skinned bluish-black berries. High drought resistance, deep roots in stony limestone and clay soils, and a long ripening cycle that preserves acidity as autumn nights cool; thrives with <300 mm rainfall and 3,000+ sunshine hours (DOP Jumilla; ICEX). Sensitive to downy and powdery mildew, resistant to grey rot, dead arm and grape moth.', 'src': [
            {'url': 'https://jumilla.wine/en/our-grape-varieties/', 'title': 'Jumilla Grape Varieties: Monastrell (Mourvèdre) and More', 'publisher': 'Consejo Regulador DOP Jumilla (jumilla.wine)', 'accessed': '2026-12-20', 'tier': 'official'},
            {'url': 'https://www.foodswinesfromspain.com/en/wine/articles/2026/july/monastrell-is-having-a-moment', 'title': 'Monastrell Is Having a Moment', 'publisher': 'Foods and Wines from Spain (ICEX)', 'accessed': '2026-12-20', 'tier': 'official'},
        ]},
        'try': [
            {'id': 'es-jumilla', 'why': 'DOP Jumilla (~70 % Monastrell, stony limestone soils)', 'src': [{'url': 'https://jumilla.wine/en/our-grape-varieties/', 'title': 'Jumilla Grape Varieties: Monastrell (Mourvèdre) and More', 'publisher': 'Consejo Regulador DOP Jumilla (jumilla.wine)', 'accessed': '2026-12-20', 'tier': 'official'}]},
            {'id': 'es-yecla', 'why': 'DO Yecla (~80 % Monastrell, ICEX)', 'src': [{'url': 'https://www.foodswinesfromspain.com/en/wine/articles/2026/july/monastrell-is-having-a-moment', 'title': 'Monastrell Is Having a Moment', 'publisher': 'Foods and Wines from Spain (ICEX)', 'accessed': '2026-12-20', 'tier': 'official'}]},
            {'id': 'es-bullas', 'why': 'DO Bullas (~70 % Monastrell, ICEX)', 'src': [{'url': 'https://www.foodswinesfromspain.com/en/wine/articles/2026/july/monastrell-is-having-a-moment', 'title': 'Monastrell Is Having a Moment', 'publisher': 'Foods and Wines from Spain (ICEX)', 'accessed': '2026-12-20', 'tier': 'official'}]},
            {'id': 'es-alicante', 'why': 'DO Alicante (~60 % Monastrell, ICEX)', 'src': [{'url': 'https://www.foodswinesfromspain.com/en/wine/articles/2026/july/monastrell-is-having-a-moment', 'title': 'Monastrell Is Having a Moment', 'publisher': 'Foods and Wines from Spain (ICEX)', 'accessed': '2026-12-20', 'tier': 'official'}]},
        ],
    },
    'palomino-fino': {
        'say': {'text': 'Palomino', 'ipa': '/paloˈmino/ (ES), /ˌpæləˈmiːnəʊ/ (UK), /ˌpæləˈminoʊ/ (US)', 'easy': 'pah-loh-MEE-noh', 'src': [{'url': 'https://en.wiktionary.org/wiki/palomino', 'title': '“palomino”, pronunciation', 'publisher': 'Wiktionary (CC BY-SA 4.0)', 'accessed': '2026-12-20', 'tier': 'reliable'}]},
        'taste': {'text': 'Delicate and intentionally restrained in primary varietal aroma—acting as a transparent canvas for soil and cellar ageing. Under biological ageing (flor) it yields pale, sharp, salty Fino and Manzanilla with almond, fresh dough and wild herbs; under oxidative ageing it yields rich, nutty, structured Oloroso (walnut, wood, tobacco, truffle); combining both yields elegant Amontillado and Palo Cortado.', 'src': [
            {'url': 'https://www.sherry.wine/es/noticias/palomino-la-variedad-que-define-el-caracter-del-jerez', 'title': 'Palomino: la variedad que define el carácter del jerez', 'publisher': 'Consejo Regulador Jerez-Xérès-Sherry', 'accessed': '2026-12-20', 'tier': 'official'},
            {'url': 'https://www.sherry.wine/sherry-wine/dry-sherry-wines/fino', 'title': 'Fino — Tasting, production & food pairings', 'publisher': 'Consejo Regulador Jerez-Xérès-Sherry', 'accessed': '2026-12-20', 'tier': 'official'},
            {'url': 'https://www.sherry.wine/sherry-wine/dry-sherry-wines/oloroso', 'title': 'Oloroso — Tasting, production & food pairings', 'publisher': 'Consejo Regulador Jerez-Xérès-Sherry', 'accessed': '2026-12-20', 'tier': 'official'},
        ]},
        'serving': {'text': 'Serve in a white wine glass (not a small copita): Fino/Manzanilla chilled at 5–7 °C (6–8 °C on the Fino sheet); Amontillado and Oloroso at 12–14 °C; VOS/VORS about 15 °C (Consejo Regulador Jerez).', 'src': [
            {'url': 'https://www.sherry.wine/enjoying-sherry/conservation-serving', 'title': 'Conservation & Serving', 'publisher': 'Consejo Regulador Jerez-Xérès-Sherry', 'accessed': '2026-12-20', 'tier': 'official'},
            {'url': 'https://www.sherry.wine/sherry-wine/dry-sherry-wines/fino', 'title': 'Fino — Tasting, production & food pairings', 'publisher': 'Consejo Regulador Jerez-Xérès-Sherry', 'accessed': '2026-12-20', 'tier': 'official'},
        ]},
        'food': {'text': 'In Fino style: aperitif, olives, nuts, Iberian ham, shellfish, anchovies, sashimi and cold soups. In Amontillado style: consommés, tuna, wild mushrooms, asparagus and artichokes. In Oloroso style: red meat, game, stews, wild mushrooms and cured cheeses.', 'src': [
            {'url': 'https://www.sherry.wine/sherry-wine/dry-sherry-wines/fino', 'title': 'Fino — Tasting, production & food pairings', 'publisher': 'Consejo Regulador Jerez-Xérès-Sherry', 'accessed': '2026-12-20', 'tier': 'official'},
            {'url': 'https://www.sherry.wine/sherry-wine/dry-sherry-wines/amontillado', 'title': 'Amontillado — Tasting, production & food pairings', 'publisher': 'Consejo Regulador Jerez-Xérès-Sherry', 'accessed': '2026-12-20', 'tier': 'official'},
            {'url': 'https://www.sherry.wine/sherry-wine/dry-sherry-wines/oloroso', 'title': 'Oloroso — Tasting, production & food pairings', 'publisher': 'Consejo Regulador Jerez-Xérès-Sherry', 'accessed': '2026-12-20', 'tier': 'official'},
        ]},
        'history': {'text': 'The defining white grape of Spain’s Marco de Jerez for centuries, uniquely paired with white marine-origin albariza soil and Atlantic Poniente/Levante winds. Also cultivated in northwest Spain—for example in DO Bierzo (where it represents 9 % of vineyard grapes and is known locally as Jerez or Listán).', 'src': [
            {'url': 'https://www.sherry.wine/es/noticias/palomino-la-variedad-que-define-el-caracter-del-jerez', 'title': 'Palomino: la variedad que define el carácter del jerez', 'publisher': 'Consejo Regulador Jerez-Xérès-Sherry', 'accessed': '2026-12-20', 'tier': 'official'},
            {'url': 'https://www.crdobierzo.es/es/denominacion-de-origen/variedades-de-uva/', 'title': 'Variedades de uva (DO Bierzo)', 'publisher': 'Consejo Regulador DO Bierzo', 'accessed': '2026-12-20', 'tier': 'official'},
        ]},
        'about': {'text': 'Productive white variety with medium budding and ripening, medium-to-large moderately compact clusters and yellow-green berries with uncoloured pulp (CRDO Bierzo). In Jerez’s warm, dry climate it ripens evenly on moisture-retaining calcareous albariza soils without irrigation.', 'src': [
            {'url': 'https://www.crdobierzo.es/es/denominacion-de-origen/variedades-de-uva/', 'title': 'Variedades de uva (DO Bierzo)', 'publisher': 'Consejo Regulador DO Bierzo', 'accessed': '2026-12-20', 'tier': 'official'},
            {'url': 'https://www.sherry.wine/es/noticias/que-es-la-albariza-el-suelo-que-define-al-jerez', 'title': '¿Qué es la albariza?', 'publisher': 'Consejo Regulador Jerez-Xérès-Sherry', 'accessed': '2026-12-20', 'tier': 'official'},
        ]},
        'try': [
            {'id': 'es-jerez-xeres-sherry', 'why': 'Home DO of Palomino Fino and albariza soils', 'src': [{'url': 'https://www.sherry.wine/es/noticias/palomino-la-variedad-que-define-el-caracter-del-jerez', 'title': 'Palomino: la variedad que define el carácter del jerez', 'publisher': 'Consejo Regulador Jerez-Xérès-Sherry', 'accessed': '2026-12-20', 'tier': 'official'}]},
        ],
    },
    'mencia': {
        'say': {'text': 'Mencía', 'ipa': '[menˈθiɐ] (Galician), western [menˈsiɐ]', 'easy': 'men-THEE-ah', 'src': [{'url': 'https://en.wiktionary.org/wiki/menc%C3%ADa', 'title': '“mencía”, pronunciation', 'publisher': 'Wiktionary (CC BY-SA 4.0)', 'accessed': '2026-12-20', 'tier': 'reliable'}]},
        'taste': {'text': 'Deep, dark reds combining bright acidity, exotic wildflower aromatics, red, black and blue fruits and soft, round tannins at moderate alcohol. Old-vine steep slate-slope bottles add supple texture, restraint and mineral freshness (CRDO Ribeira Sacra).', 'src': [
            {'url': 'https://ribeirasacra.org/info.php?idioma=en&id=153&sec=9', 'title': 'A love affair with Mencía wines', 'publisher': 'Consejo Regulador DO Ribeira Sacra', 'accessed': '2026-12-20', 'tier': 'official'},
        ]},
        'serving': {'text': 'Young, unoaked DO Bierzo Mencía benefits from about 30 minutes in the fridge to serve slightly chilled around 14 °C; fuller oak-aged Mencía follows the general red-wine guide of 16–17 °C in a wide-bowled stemmed glass (ICEX; BIVB).', 'src': [
            {'url': 'https://www.foodswinesfromspain.com/en/wine/news/2026/September/popular-chilled-spanish-red-wines-to-try', 'title': 'Popular Chilled Spanish Red Wines to Try', 'publisher': 'Foods and Wines from Spain (ICEX)', 'accessed': '2026-12-20', 'tier': 'official'},
            {'url': 'https://www.bourgogne-wines.com/tips-and-tastings/choosing-and-serving-wine/serving-wine/what-temperature/serving-temperature-revealing-aromas,3465,17603.html', 'title': 'Serving temperature, revealing aromas (general guide by wine type)', 'publisher': 'BIVB, bourgogne-wines.com', 'accessed': '2026-12-16', 'tier': 'official'},
            {'url': 'https://www.bourgogne-wines.com/tips-and-tastings/choosing-and-serving-wine/serving-wine/what-kind-of-glass/choosing-the-right-wine-glass-for-an-intense-tasting-experience,3464,17602.html', 'title': 'Choosing the right wine glass (general guide)', 'publisher': 'BIVB, bourgogne-wines.com', 'accessed': '2026-12-16', 'tier': 'official'},
        ]},
        'history': {'text': 'Native black variety of northwestern Spain and northern Portugal (known as Jaen in Portugal; DNA parentage confirmed by VIVC as Alfrocheiro × Patorra, disproving the old myth that it is Cabernet Franc). Main red variety of DO Bierzo (70.5 % of vineyard grapes) and Galicia’s steep Ribeira Sacra, Valdeorras, Monterrei and Ribeiro appellations, long planted on slate and schist slopes along the Sil river valley.', 'src': [
            {'url': 'https://www.crdobierzo.es/es/denominacion-de-origen/variedades-de-uva/', 'title': 'Variedades de uva (DO Bierzo)', 'publisher': 'Consejo Regulador DO Bierzo', 'accessed': '2026-12-20', 'tier': 'official'},
            {'url': 'https://ribeirasacra.org/info.php?idioma=en&id=153&sec=9', 'title': 'A love affair with Mencía wines', 'publisher': 'Consejo Regulador DO Ribeira Sacra', 'accessed': '2026-12-20', 'tier': 'official'},
            {'url': 'https://www.vivc.de/index.php?r=passport%2Fview&id=7623', 'title': 'VIVC passport 7623 — MENCIA', 'publisher': 'Vitis International Variety Catalogue (VIVC), JKI Geilweilerhof', 'accessed': '2026-12-10', 'tier': 'scholarly'},
        ]},
        'about': {'text': 'Low-yielding variety with early budding and early ripening, small moderately compact clusters and uniform medium blue-black berries with uncoloured pulp (CRDO Bierzo). Achieves full phenolic ripeness with fresh acidity and moderate alcohol on cool, steep slate and schist hillsides.', 'src': [
            {'url': 'https://www.crdobierzo.es/es/denominacion-de-origen/variedades-de-uva/', 'title': 'Variedades de uva (DO Bierzo)', 'publisher': 'Consejo Regulador DO Bierzo', 'accessed': '2026-12-20', 'tier': 'official'},
            {'url': 'https://ribeirasacra.org/info.php?idioma=en&id=153&sec=9', 'title': 'A love affair with Mencía wines', 'publisher': 'Consejo Regulador DO Ribeira Sacra', 'accessed': '2026-12-20', 'tier': 'official'},
        ]},
        'food': {'text': 'Highlighted by CRDO Ribeira Sacra as an exceptionally versatile table red across a wide range of dishes thanks to its balanced acidity, soft tannins and moderate alcohol.', 'src': [
            {'url': 'https://ribeirasacra.org/info.php?idioma=en&id=153&sec=9', 'title': 'A love affair with Mencía wines', 'publisher': 'Consejo Regulador DO Ribeira Sacra', 'accessed': '2026-12-20', 'tier': 'official'},
        ]},
        'try': [
            {'id': 'es-bierzo', 'why': 'Heartland DO where Mencía represents 70.5 % of grapes', 'src': [{'url': 'https://www.crdobierzo.es/es/denominacion-de-origen/variedades-de-uva/', 'title': 'Variedades de uva (DO Bierzo)', 'publisher': 'Consejo Regulador DO Bierzo', 'accessed': '2026-12-20', 'tier': 'official'}]},
            {'id': 'es-ribeira-sacra', 'why': 'Steep Galician river-canyon Mencía DO', 'src': [{'url': 'https://ribeirasacra.org/info.php?idioma=en&id=153&sec=9', 'title': 'A love affair with Mencía wines', 'publisher': 'Consejo Regulador DO Ribeira Sacra', 'accessed': '2026-12-20', 'tier': 'official'}]},
        ],
    },
    # ---- Batch 4, Chunk 2: Spain (2026-12-20) ----
    'alvarinho': {
        'also_called': 'Alvarinho (Portugal), Albariño (Spain)',
        'say': {'text': 'Albariño (PT Alvarinho)', 'na': 'No Wiktionary IPA entry was loaded for Albariño / Alvarinho.', 'src': [{'url': 'https://en.wiktionary.org/wiki/Albari%C3%B1o', 'title': '“Albariño”, entry', 'publisher': 'Wiktionary (CC BY-SA 4.0)', 'accessed': '2026-12-20', 'tier': 'reliable'}]},
        'taste': {'text': 'Fragrant, fresh, delicate white wines marked by high natural acidity, intense fruity and floral aromatics, balanced structure and vibrant Atlantic character—made unoaked, on lees, in granite/concrete or in barrel (CRDO Rías Baixas).', 'src': [
            {'url': 'https://doriasbaixas.com/en/rias-baixas-grape-varieties/', 'title': 'Rías Baixas grape varieties', 'publisher': 'Consejo Regulador DO Rías Baixas', 'accessed': '2026-12-20', 'tier': 'official'},
            {'url': 'https://doriasbaixas.com/los-principios-del-maridaje-perfecto-y-como-aplicarlos-con-vinos-rias-baixas/', 'title': 'Pairing principles for DO Rías Baixas wines', 'publisher': 'Consejo Regulador DO Rías Baixas', 'accessed': '2026-12-20', 'tier': 'official'},
        ]},
        'serving': {'text': 'Serve at 9–12 °C (young whites also 5–8 °C) in a long-stemmed glass; chill 1 hour in the fridge and remove 10 minutes before serving (CRDO Rías Baixas).', 'src': [
            {'url': 'https://doriasbaixas.com/debe-enfriarse-el-vino-descubre-la-temperatura-ideal-a-la-que-servirlo/', 'title': 'Ideal serving temperatures for DO Rías Baixas', 'publisher': 'Consejo Regulador DO Rías Baixas', 'accessed': '2026-12-20', 'tier': 'official'},
        ]},
        'food': {'text': 'Fish and shellfish, seafood rice/paella, spicy, salty or rich dishes (including jamón ibérico), roast poultry, cream/butter sauces, salads and creamy cheeses (CRDO Rías Baixas).', 'src': [
            {'url': 'https://doriasbaixas.com/los-principios-del-maridaje-perfecto-y-como-aplicarlos-con-vinos-rias-baixas/', 'title': 'Pairing principles for DO Rías Baixas wines', 'publisher': 'Consejo Regulador DO Rías Baixas', 'accessed': '2026-12-20', 'tier': 'official'},
        ]},
        'history': {'text': 'Flagship Atlantic white grape of northwestern Iberia—called Alvarinho in Portugal (VIVC lists Portugal as origin, e.g. Monção & Melgaço) and Albariño in Galicia. In DO Rías Baixas plantings grew from 200 ha in 1975 to over 4,000 ha today, representing 96 % of grape production and 95 % of wine (CRDO Rías Baixas).', 'src': [
            {'url': 'https://doriasbaixas.com/en/our-wines/', 'title': 'Discover our wines', 'publisher': 'Consejo Regulador DO Rías Baixas', 'accessed': '2026-12-20', 'tier': 'official'},
            {'url': 'https://doriasbaixas.com/en/rias-baixas-grape-varieties/', 'title': 'Rías Baixas grape varieties', 'publisher': 'Consejo Regulador DO Rías Baixas', 'accessed': '2026-12-20', 'tier': 'official'},
            {'url': 'https://www.vivc.de/index.php?r=passport%2Fview&id=15689', 'title': 'VIVC passport 15689 — ALVARINHO', 'publisher': 'Vitis International Variety Catalogue (VIVC), JKI Geilweilerhof', 'accessed': '2026-12-10', 'tier': 'scholarly'},
        ]},
        'about': {'text': 'Produces very small, moderately compact clusters with small berries and very early maturity (DO Valdeorras). Combines high sugar potential (>12 % vol) with unusually high natural acidity and rich aromatic compounds (CRDO Rías Baixas); traditionally pergola-trained on granitic sandy soils.', 'src': [
            {'url': 'https://doriasbaixas.com/en/rias-baixas-grape-varieties/', 'title': 'Rías Baixas grape varieties', 'publisher': 'Consejo Regulador DO Rías Baixas', 'accessed': '2026-12-20', 'tier': 'official'},
            {'url': 'https://dovaldeorras.gal/en/territorio/', 'title': 'Territorio & Grape Table', 'publisher': 'Consejo Regulador DO Valdeorras', 'accessed': '2026-12-20', 'tier': 'official'},
        ]},
        'try': [
            {'id': 'es-rias-baixas', 'why': 'Home of 96 % Albariño Atlantic whites in Galicia', 'src': [{'url': 'https://doriasbaixas.com/en/our-wines/', 'title': 'Discover our wines', 'publisher': 'Consejo Regulador DO Rías Baixas', 'accessed': '2026-12-20', 'tier': 'official'}]},
        ],
    },
    'verdejo-blanco': {
        'say': {'text': 'Verdejo', 'na': 'No Wiktionary IPA entry was loaded for Verdejo.', 'src': [{'url': 'https://en.wiktionary.org/wiki/verdejo', 'title': '“verdejo”, entry', 'publisher': 'Wiktionary (CC BY-SA 4.0)', 'accessed': '2026-12-20', 'tier': 'reliable'}]},
        'taste': {'text': 'Clean, bright straw-yellow whites with green hints; aromas of white fruit (pear, apple), tropical fruit (mango, pineapple), stone fruit (peach), anise and fresh wild scrubland herbs (monte bajo). Balanced alcohol (12.5–13.5 % vol), lively acidity, volume and a signature gentle bitter finish (CRDO Rueda).', 'src': [
            {'url': 'https://dorueda.com/vinos/blancos/verdejo/', 'title': 'Vino Verdejo — Flagship of DO Rueda', 'publisher': 'Consejo Regulador DO Rueda', 'accessed': '2026-12-20', 'tier': 'official'},
            {'url': 'https://dorueda.com/caracter-rueda/', 'title': 'Carácter Rueda', 'publisher': 'Consejo Regulador DO Rueda', 'accessed': '2026-12-20', 'tier': 'official'},
        ]},
        'serving': {'text': 'Serve chilled between 8 and 10 °C (CRDO Rueda).', 'src': [
            {'url': 'https://dorueda.com/vinos/blancos/verdejo/', 'title': 'Vino Verdejo — Flagship of DO Rueda', 'publisher': 'Consejo Regulador DO Rueda', 'accessed': '2026-12-20', 'tier': 'official'},
        ]},
        'food': {'text': 'Seafood, bivalves, grilled fish, ceviche, sushi, anchovies, cheeses and white meats (CRDO Rueda).', 'src': [
            {'url': 'https://dorueda.com/vinos/blancos/verdejo/', 'title': 'Vino Verdejo — Flagship of DO Rueda', 'publisher': 'Consejo Regulador DO Rueda', 'accessed': '2026-12-20', 'tier': 'official'},
        ]},
        'history': {'text': 'Autochthonous white grape of Spain’s DO Rueda for more than ten centuries (VIVC parentage confirmed as Castellana Blanca × Savagnin Blanc). Under DO Rueda rules, a wine labelled “Verdejo” must contain at least 75 % Verdejo, with 100 % monovarietals widely made (CRDO Rueda).', 'src': [
            {'url': 'https://dorueda.com/verdejo/', 'title': 'Verdejo grape profile', 'publisher': 'Consejo Regulador DO Rueda', 'accessed': '2026-12-20', 'tier': 'official'},
            {'url': 'https://dorueda.com/vinos/blancos/verdejo/', 'title': 'Vino Verdejo — Flagship of DO Rueda', 'publisher': 'Consejo Regulador DO Rueda', 'accessed': '2026-12-20', 'tier': 'official'},
            {'url': 'https://www.vivc.de/index.php?r=passport%2Fview&id=12949', 'title': 'VIVC passport 12949 — VERDEJO BLANCO', 'publisher': 'Vitis International Variety Catalogue (VIVC), JKI Geilweilerhof', 'accessed': '2026-12-10', 'tier': 'scholarly'},
        ]},
        'about': {'text': 'Small-to-medium pentagonal leaves, medium clusters with very short peduncle and spherical-to-elliptic berries with prominent seeds. Adapted to Rueda’s high plateau (700–931 m), stony gravelly (“cascajoso”) soils (pH 7–8), low rainfall (300–500 mm/yr) and 2,600 sunshine hours; commonly night-harvested to avoid oxidation and preserve acidity (CRDO Rueda).', 'src': [
            {'url': 'https://dorueda.com/verdejo/', 'title': 'Verdejo grape profile', 'publisher': 'Consejo Regulador DO Rueda', 'accessed': '2026-12-20', 'tier': 'official'},
            {'url': 'https://dorueda.com/caracter-rueda/', 'title': 'Carácter Rueda', 'publisher': 'Consejo Regulador DO Rueda', 'accessed': '2026-12-20', 'tier': 'official'},
        ]},
        'try': [
            {'id': 'es-rueda', 'why': 'High-altitude Duero DO and home of Verdejo', 'src': [{'url': 'https://dorueda.com/verdejo/', 'title': 'Verdejo grape profile', 'publisher': 'Consejo Regulador DO Rueda', 'accessed': '2026-12-20', 'tier': 'official'}]},
        ],
    },
    'godello': {
        'grown_in': 'Valdeorras and Bierzo, north-west Spain',
        'say': {'text': 'Godello', 'na': 'No Wiktionary IPA entry was loaded for Godello.', 'src': [{'url': 'https://dovaldeorras.gal/en/vinos/', 'title': 'Wines — DO Valdeorras', 'publisher': 'Consejo Regulador DO Valdeorras', 'accessed': '2026-12-20', 'tier': 'official'}]},
        'taste': {'text': 'Straw-yellow, perfumed, full-bodied white wines with apple, fruit and mineral notes, good palate structure and strong potential for slow evolution and barrel ageing (CRDO Rías Baixas; CRDO Valdeorras).', 'src': [
            {'url': 'https://doriasbaixas.com/en/rias-baixas-grape-varieties/', 'title': 'Rías Baixas grape varieties', 'publisher': 'Consejo Regulador DO Rías Baixas', 'accessed': '2026-12-20', 'tier': 'official'},
            {'url': 'https://dovaldeorras.gal/en/vinos/', 'title': 'Wines — DO Valdeorras', 'publisher': 'Consejo Regulador DO Valdeorras', 'accessed': '2026-12-20', 'tier': 'official'},
        ]},
        'serving': {'text': 'General guide for white wine: 10–12 °C for lively unoaked Godello and 12–14 °C for fuller lees- or barrel-aged styles, in a stemmed white-wine glass (BIVB general guide; no DO-specific serving temperature is published on DO Valdeorras’s wine page).', 'src': [
            {'url': 'https://www.bourgogne-wines.com/tips-and-tastings/choosing-and-serving-wine/serving-wine/what-temperature/serving-temperature-revealing-aromas,3465,17603.html', 'title': 'Serving temperature, revealing aromas (general guide by wine type)', 'publisher': 'BIVB, bourgogne-wines.com', 'accessed': '2026-12-16', 'tier': 'official'},
            {'url': 'https://www.bourgogne-wines.com/tips-and-tastings/choosing-and-serving-wine/serving-wine/what-kind-of-glass/choosing-the-right-wine-glass-for-an-intense-tasting-experience,3464,17602.html', 'title': 'Choosing the right wine glass (general guide)', 'publisher': 'BIVB, bourgogne-wines.com', 'accessed': '2026-12-16', 'tier': 'official'},
            {'url': 'https://dovaldeorras.gal/en/vinos/', 'title': 'Wines — DO Valdeorras', 'publisher': 'Consejo Regulador DO Valdeorras', 'accessed': '2026-12-20', 'tier': 'official'},
        ]},
        'food': {'text': 'Seafood, dishes with lime or cilantro, and richer cheeses such as Galician Queso Tetilla (ICEX).', 'src': [
            {'url': 'https://www.foodswinesfromspain.com/en/wine/articles/2021/february/getting-to-know-the-grapes-godello', 'title': 'Getting to Know the Grapes: Godello', 'publisher': 'Foods and Wines from Spain (ICEX)', 'accessed': '2026-12-20', 'tier': 'official'},
        ]},
        'history': {'text': 'Native white variety of northwestern Spain rescued from near-disappearance in DO Valdeorras around half a century ago; Valdeorras uniquely mandates 100 % Godello for its “Valdeorras Godello” label. Now also a major white pillar in DO Bierzo (16.7 % of vineyard grapes) and authorised in Rías Baixas blends.', 'src': [
            {'url': 'https://dovaldeorras.gal/en/vinos/', 'title': 'Wines — DO Valdeorras', 'publisher': 'Consejo Regulador DO Valdeorras', 'accessed': '2026-12-20', 'tier': 'official'},
            {'url': 'https://www.crdobierzo.es/es/denominacion-de-origen/variedades-de-uva/', 'title': 'Variedades de uva (DO Bierzo)', 'publisher': 'Consejo Regulador DO Bierzo', 'accessed': '2026-12-20', 'tier': 'official'},
            {'url': 'https://doriasbaixas.com/en/rias-baixas-grape-varieties/', 'title': 'Rías Baixas grape varieties', 'publisher': 'Consejo Regulador DO Rías Baixas', 'accessed': '2026-12-20', 'tier': 'official'},
        ]},
        'about': {'text': 'Low-yielding variety with early budding and very early ripening, small-to-medium compact clusters and small-to-medium yellow-green berries with little or no pulp pigmentation; well suited to slate, schist and granitic hillsides along the Sil valley (CRDO Bierzo; CRDO Valdeorras).', 'src': [
            {'url': 'https://www.crdobierzo.es/es/denominacion-de-origen/variedades-de-uva/', 'title': 'Variedades de uva (DO Bierzo)', 'publisher': 'Consejo Regulador DO Bierzo', 'accessed': '2026-12-20', 'tier': 'official'},
            {'url': 'https://dovaldeorras.gal/en/territorio/', 'title': 'Territorio & Grape Table', 'publisher': 'Consejo Regulador DO Valdeorras', 'accessed': '2026-12-20', 'tier': 'official'},
        ]},
        'try': [
            {'id': 'es-valdeorras', 'why': 'Galician DO requiring 100 % Godello on its flagship label', 'src': [{'url': 'https://dovaldeorras.gal/en/vinos/', 'title': 'Wines — DO Valdeorras', 'publisher': 'Consejo Regulador DO Valdeorras', 'accessed': '2026-12-20', 'tier': 'official'}]},
            {'id': 'es-bierzo', 'why': 'Neighbouring DO where Godello accounts for 16.7 % of grapes', 'src': [{'url': 'https://www.crdobierzo.es/es/denominacion-de-origen/variedades-de-uva/', 'title': 'Variedades de uva (DO Bierzo)', 'publisher': 'Consejo Regulador DO Bierzo', 'accessed': '2026-12-20', 'tier': 'official'}]},
        ],
    },
}

# ---- Batch 5, Chunk 1: Italy (2026-12-22) ----
S5 = lambda url, title, publisher, tier='official': {'url': url, 'title': title, 'publisher': publisher, 'accessed': '2026-12-22', 'tier': tier}
WIKT5 = lambda word: S5(f'https://en.wiktionary.org/wiki/{word}', f'“{unquote(word)}”, pronunciation', 'Wiktionary (CC BY-SA 4.0)', 'reliable')
WP5 = lambda page, name: S5(f'https://en.wikipedia.org/wiki/{page}', f'{name} (pronunciation)', 'Wikipedia (CC BY-SA 4.0)', 'reliable')
VIVC5 = lambda n, name: S5(f'https://www.vivc.de/index.php?r=passport%2Fview&id={n}', f'VIVC passport {n} — {name}', 'Vitis International Variety Catalogue (VIVC), JKI Geilweilerhof', 'scholarly')
DISC5 = lambda name: {**S5('https://www.masaf.gov.it/flex/cm/pages/ServeBLOB.php/L/IT/IDPagina/4625', f'Disciplinare di produzione: {name}', 'MASAF (Italian Ministry of Agriculture)'), 'accessed': '2026-12-13'}
SD5 = lambda reg, name: {**S5('https://ec.europa.eu/agriculture/eambrosia/geographical-indications-register/', f'eAmbrosia single document {reg} ({name})', 'European Commission, eAmbrosia (EU geographical indications register)'), 'accessed': '2026-12-12'}
BIVB_T5 = {'url': 'https://www.bourgogne-wines.com/tips-and-tastings/choosing-and-serving-wine/serving-wine/what-temperature/serving-temperature-revealing-aromas,3465,17603.html', 'title': 'Serving temperature, revealing aromas (general guide by wine type)', 'publisher': 'BIVB, bourgogne-wines.com', 'accessed': '2026-12-16', 'tier': 'official'}
BIVB_G5 = {'url': 'https://www.bourgogne-wines.com/tips-and-tastings/choosing-and-serving-wine/serving-wine/what-kind-of-glass/choosing-the-right-wine-glass-for-an-intense-tasting-experience,3464,17602.html', 'title': 'Choosing the right wine glass (general guide)', 'publisher': 'BIVB, bourgogne-wines.com', 'accessed': '2026-12-16', 'tier': 'official'}

VP5 = 'Consorzio Tutela Vini Valpolicella'
VP_VIT = S5('https://consorziovalpolicella.it/vini-di-eccellenza-con-una-qualita-certificata-garantita', 'Vitigni (grape varieties and training)', VP5)
VP_DOC = S5('https://consorziovalpolicella.it/valpolicella-doc', 'Valpolicella DOC', VP5)
VP_RIP = S5('https://consorziovalpolicella.it/valpolicella-ripasso-doc', 'Valpolicella Ripasso DOC', VP5)
VP_AMA = S5('https://consorziovalpolicella.it/amarone-della-valpolicella-docg', 'Amarone della Valpolicella DOCG', VP5)
VP_REST = S5('https://consorziovalpolicella.it/il-rito-della-messa-a-riposo-delle-uve-della-valpolicella', 'The resting (drying) of the grapes', VP5)
VP_STORIA = S5('https://consorziovalpolicella.it/storia-della-viticoltura-della-valpolicella', 'Storia della viticoltura della Valpolicella', VP5)
IRP = 'Consorzio Tutela Vini d’Irpinia'
IRP_AGL = S5('https://consorziovinidirpinia.it/vitigni/aglianico-vitigno/', 'Aglianico (vitigno)', IRP)
IRP_TAU = S5('https://consorziovinidirpinia.it/vini/taurasi-docg-vino/', 'Taurasi DOCG', IRP)
IRP_FAQ = S5('https://consorziovinidirpinia.it/faq-vini-irpinia/', 'FAQ: vini d’Irpinia (serving and food)', IRP)
GP_NERO = S5('https://www.granapadano.it/en-en/?p=34852', 'Sicilia Nero d’Avola (wine and cheese pairing)', 'Consorzio Tutela Grana Padano', 'reliable')

G.update({
    'corvina-veronese': {
        'also_called': 'Corvina Veronese, Cruina',
        'grown_in': 'Valpolicella and Bardolino, near Verona',
        'say': {'text': 'Corvina', 'na': 'Wiktionary lists Corvina as an Italian grape but gives no Italian pronunciation, and Wikipedia’s Corvina page gives none either.', 'src': [WIKT5('corvina')]},
        'taste': {'text': 'Cherry and rose with a hint of bitter almond in fresh Valpolicella. Dried for Amarone (appassimento), it turns to dried and red fruit, spice and tobacco in a full, velvety wine. The Consorzio scores it 4 out of 5 for aroma and 3 out of 5 for colour, tannin, body and acidity.', 'src': [VP_VIT, VP_DOC, VP_AMA]},
        'serving': {'text': 'By wine: Valpolicella 12–14 °C, Ripasso 14–16 °C, Amarone 16–18 °C.', 'src': [VP_DOC, VP_RIP, VP_AMA]},
        'food': {'text': 'Light Valpolicella with starters, pasta and white meat; Ripasso with grilled and cured meats; Amarone with game, stews and mature cheese.', 'src': [VP_DOC, VP_RIP, VP_AMA]},
        'history': {'text': 'One of the three native grapes, with Corvinone and Rondinella, behind every Valpolicella red, and the backbone of the blend. Drying grapes for wine is an old habit here: Cassiodorus described the area’s dried-grape wine, Acinatico, around the time of King Theodoric (489–526). The name Amarone goes back to 1936.', 'src': [VP_VIT, VP_STORIA]},
        'about': {'text': 'Corvina and/or Corvinone must make up 45–95 % of the vineyard for Valpolicella and Amarone. Grown on the traditional pergola, whose canopy shades the bunches, or on Guyot. For Amarone the hand-picked bunches rest at least 90 days and lose 30–50 % of their weight: acidity falls while polyphenols and glycerine become more concentrated.', 'src': [DISC5('Valpolicella'), DISC5('Amarone della Valpolicella'), VP_VIT, VP_REST]},
        'try': [
            {'id': 'it-valpolicella', 'why': 'The home of Corvina, from light reds to Ripasso', 'src': [VP_VIT]},
            {'id': 'it-amarone-della-valpolicella', 'why': 'Corvina’s most powerful form, from dried grapes', 'src': [VP_AMA]},
        ],
    },
    'aglianico': {
        'grown_in': 'Campania (Taurasi) and Basilicata (Vulture)',
        'say': {'text': 'Aglianico', 'ipa': '/aʎˈʎa.ni.ko/ (Italian)', 'easy': 'ah-LYAH-nee-koh', 'src': [WIKT5('aglianico')]},
        'taste': {'text': 'Firm, savoury reds with plenty of tannin and acidity. Taurasi, its best-known wine in Campania, shows red and black fruit jam, liquorice, tobacco and spice with a very long finish, turning garnet with age. Aglianico del Vulture is ruby red, intense and tannic.', 'src': [IRP_TAU, IRP_FAQ, DISC5('Aglianico del Vulture')]},
        'serving': {'text': '16–18 °C for Taurasi, in a wide Burgundy-type glass. Open it 30–60 minutes ahead, or decant younger bottles; pour wines over 10 years old gently because of sediment.', 'src': [IRP_FAQ]},
        'food': {'text': 'Red meat, game such as hare and wild boar, lamb and kid, grilled or braised, and well-aged cheese.', 'src': [IRP_TAU, IRP_FAQ]},
        'history': {'text': 'A very old grape that the Consorzio says probably came from Greece and reached Italy around the 7th–6th century BC. Taurasi, named after the town the Romans called Taurasia, was recognised as a DOC in 1970 and became southern Italy’s first DOCG in 1993.', 'src': [IRP_AGL, IRP_TAU]},
        'about': {'text': 'Buds late and ripens very late: Taurasi is picked from the second half of October to the first half of November. Medium to low vigour, small thin-skinned blue-violet berries; best on clay-limestone soils, fairly sensitive to downy mildew, resistant to rot. Taurasi must come from at least 85 % Aglianico and age 3 years (1 in wood), or 4 years (18 months in wood) for Riserva. Aglianico del Vulture is 100 % Aglianico, from the slopes of an extinct volcano.', 'src': [IRP_AGL, IRP_TAU, DISC5('Taurasi'), DISC5('Aglianico del Vulture'), SD5('PDO-IT-A0222', 'Aglianico del Vulture')]},
        'try': [
            {'id': 'it-taurasi', 'why': 'Campania’s long-lived Aglianico', 'src': [IRP_TAU]},
            {'id': 'it-aglianico-del-vulture', 'why': 'Pure Aglianico from volcanic slopes in Basilicata', 'src': [DISC5('Aglianico del Vulture')]},
        ],
    },
    'calabrese': {
        'also_called': 'Calabrese (its official name in VIVC)',
        'grown_in': 'Sicily, first of all around Avola, Noto and Vittoria in the south-east',
        'say': {'text': 'Nero d’Avola', 'ipa': '[ˈneːro ˈdaːvola] (Italian)', 'easy': 'NEH-roh DAH-voh-lah', 'src': [WP5('Nero_d%27Avola', 'Nero d’Avola')]},
        'taste': {'text': 'Deep ruby with purple lights and a full body: rose and geranium, candied orange peel, clove and roasted coffee; soft and warming on the palate, balanced by freshness and clear tannins. With Frappato, in Cerasuolo di Vittoria, it runs from cherry red to violet, floral to fruity, dry and soft.', 'src': [GP_NERO, DISC5('Cerasuolo di Vittoria')]},
        'serving': {'text': '18 °C in a wide glass.', 'src': [GP_NERO]},
        'food': {'text': 'Mature hard cheese such as long-aged Grana Padano. This pairing comes from the Grana Padano consortium; no pairing from a Sicilian wine body was available.', 'src': [GP_NERO]},
        'history': {'text': 'Named after the town of Avola in south-east Sicily. The official text for Noto, next door, says it is now established that the variety was born in that area. It is the most widely grown grape on the island and is used alone or in blends across Sicily.', 'src': [GP_NERO, SD5('PDO-IT-A0790', 'Noto')]},
        'about': {'text': 'Share required by the rules: 50–70 % in Cerasuolo di Vittoria (with 30–50 % Frappato), at least 65 % in Noto rosso, and at least 90 % for a varietal Eloro Nero d’Avola. The Noto text points to limestone soils, a hot, dry climate, little rain and wide temperature swings.', 'src': [DISC5('Cerasuolo di Vittoria'), DISC5('Noto'), DISC5('Eloro'), SD5('PDO-IT-A0790', 'Noto')]},
        'try': [
            {'id': 'it-cerasuolo-di-vittoria', 'why': 'Nero d’Avola with Frappato; Sicily’s DOCG red', 'src': [DISC5('Cerasuolo di Vittoria')]},
            {'id': 'it-eloro', 'why': 'South-eastern reds led by Nero d’Avola', 'src': [DISC5('Eloro')]},
        ],
    },
})

# ---- Batch 5, Chunk 2: Italy (2026-12-22) ----
SV5 = 'Consorzio Tutela Vini Soave'
SV_UVE = S5('https://www.ilsoave.com/le-uve/', 'Le uve (the grapes)', SV5)
SV_DEG = S5('https://www.ilsoave.com/degusta/', 'Degusta (tasting and food)', SV5)
PD5 = 'Consorzio di Tutela della DOC Prosecco'
PD_TIP = S5('https://www.prosecco.wine/prosecco/scoprire/tipologie/', 'Tipologie (types and the Glera grape)', PD5)
PD_DEG = S5('https://www.prosecco.wine/prosecco/degustare/', 'Degustare (tasting and serving)', PD5)
PD_MADE = S5('https://www.prosecco.wine/en/prosecco/discover/winemaking/', 'Winemaking', PD5)
PD_STORIA = S5('https://www.prosecco.wine/prosecco/scoprire/storia/', 'Storia (history)', PD5)
CV5 = 'Consorzio Tutela Conegliano Valdobbiadene Prosecco'
CV_FOOD = S5('https://www.prosecco.it/en/conegliano-valdobbiadene-prosecco-superiore-docg/wine-and-food-matching/', 'Wine and food matching', CV5)
CV_MAIN = S5('https://www.prosecco.it/en/conegliano-valdobbiadene-prosecco-superiore-docg/', 'Conegliano Valdobbiadene Prosecco Superiore DOCG', CV5)
IMT5 = 'Istituto Marchigiano di Tutela Vini (IMT)'
IMT_JESI = S5('https://imtdoc.it/vino/verdicchio-dei-castelli-jesi/', 'Verdicchio dei Castelli di Jesi DOC', IMT5)
IMT_RIS = S5('https://imtdoc.it/vino/castelli-jesi-verdicchio-riserva/', 'Castelli di Jesi Verdicchio Riserva DOCG', IMT5)
IMT_MAT = S5('https://imtdoc.it/vino/verdicchio-di-matelica/', 'Verdicchio di Matelica DOC', IMT5)

G.update({
    'garganega': {
        'also_called': 'Grecanico Dorato (Sicily)',
        'grown_in': 'Soave and Gambellara, between Verona and Vicenza',
        'say': {'text': 'Garganega', 'ipa': '[ɡarˈɡaːneɡa] (Italian)', 'easy': 'gar-GAH-neh-gah', 'src': [WP5('Garganega', 'Garganega')]},
        'taste': {'text': 'Delicate white wines with a slightly almondy finish. From limestone they are softer, with white flowers, apricot, sweet apple and citrus; from volcanic basalt they are sharper, more complex and mineral.', 'src': [SV_UVE]},
        'serving': {'text': 'General guide for white wine: 10–12 °C for fresh young wines, 12–14 °C for fuller ones aged on the lees, in a stemmed white-wine glass.', 'src': [BIVB_T5, BIVB_G5]},
        'food': {'text': 'As Soave: fish, vegetable dishes and chicken, or as an aperitif when young.', 'src': [SV_DEG]},
        'history': {'text': 'Grown on the hills of Soave for at least a thousand years and one of Italy’s oldest varieties, according to the Consorzio. Its vineyards run from Lake Garda to the Euganean Hills. VIVC lists the Grecanico Dorato of Sicily as the same grape.', 'src': [SV_UVE, VIVC5(4419, 'GARGANEGA')]},
        'about': {'text': 'Generous crops of large, long bunches with wide “wings”; the skins turn from bright green to golden amber by harvest in October. Healthy bunches and good acidity make it suited to drying for sweet Recioto. At least 70 % of the vineyard for Soave and Recioto di Soave, and 100 % for Recioto di Gambellara.', 'src': [SV_UVE, DISC5('Soave'), DISC5('Recioto di Soave'), DISC5('Recioto di Gambellara')]},
        'try': [
            {'id': 'it-soave', 'why': 'Garganega’s best-known home', 'src': [SV_UVE]},
            {'id': 'it-recioto-di-soave', 'why': 'Sweet wine from dried Garganega', 'src': [SV_UVE]},
        ],
    },
    'glera': {
        'also_called': 'Prosecco (listed by VIVC as another name for the grape)',
        'grown_in': 'Veneto and Friuli Venezia Giulia, north-east Italy, mostly for Prosecco',
        'say': {'text': 'Glera', 'na': 'Wiktionary and Wikipedia give no Italian pronunciation for the grape name Glera.', 'src': [WIKT5('Glera')]},
        'taste': {'text': 'Light, fresh and lively, usually sparkling: white flowers, apple and pear, with hints of citrus and white peach. The amount of sugar left in the wine sets the style, from very dry Brut Nature to sweet Demi-Sec.', 'src': [PD_DEG, PD_TIP, CV_FOOD]},
        'serving': {'text': '6–8 °C, in a fairly wide tulip glass rather than a flute, which hides the aromas. Best drunk in the year after the harvest.', 'src': [PD_DEG]},
        'food': {'text': 'Extra Brut and Brut with seafood, raw vegetables, and fish pasta or risotto; Extra Dry as an aperitif, with poultry, soups and creamy cheese; Dry with dry pastries or spicy food.', 'src': [CV_FOOD]},
        'history': {'text': 'Prosecco takes its name from a village near Trieste, and its wine was praised in Vicenza in 1754 and in the Treviso hills in 1772. Sparkling versions followed in the 19th century, helped by the wine school founded at Conegliano in 1876. The Prosecco DOC was created on 17 July 2009, when Conegliano Valdobbiadene also became a DOCG.', 'src': [PD_STORIA, CV_MAIN]},
        'about': {'text': 'White grape with hazel-brown shoots and plenty of bunches. For Prosecco DOC it is picked from the end of August to early September and must make up at least 85 % of the vineyard; the rosé takes 10–15 % Pinot Noir. The bubbles usually come from a second fermentation in a closed tank (the Martinotti method) of at least 30 days, or 60 for rosé.', 'src': [PD_TIP, PD_MADE, DISC5('Prosecco')]},
        'try': [
            {'id': 'it-prosecco', 'why': 'The wide Prosecco DOC area', 'src': [PD_TIP]},
            {'id': 'it-conegliano-valdobbiadene-prosecco', 'why': 'The steep-hill DOCG', 'src': [CV_MAIN]},
        ],
    },
    'verdicchio-bianco': {
        'also_called': 'Trebbiano di Soave, Trebbiano di Lugana, Turbiana',
        'grown_in': 'The Marche (Castelli di Jesi and Matelica); as Trebbiano di Soave or Turbiana in Veneto and by Lake Garda',
        'say': {'text': 'Verdicchio', 'ipa': '[verˈdikkjo] (Italian)', 'easy': 'vehr-DEEK-kyoh', 'src': [WP5('Verdicchio', 'Verdicchio')]},
        'taste': {'text': 'Straw yellow with green lights; apple, peach and pineapple, hawthorn and citrus. Lively acidity, a savoury, salty edge and a bitter-almond finish. With age it gains balsamic and mineral notes.', 'src': [IMT_JESI, IMT_MAT]},
        'serving': {'text': 'General guide for white wine: 10–12 °C for fresh young wines and 12–14 °C for fuller Riserva, in a stemmed white-wine glass.', 'src': [BIVB_T5, BIVB_G5]},
        'food': {'text': 'Fish dishes, which the Marche wine body recommends with the Riserva.', 'src': [IMT_RIS]},
        'history': {'text': 'Matelica’s records show it was grown there in 1579, and the first written mention near Jesi dates from 1642. Legend says the Visigoth king Alaric stopped at the Castelli di Jesi in 410 to stock up on it. In the 19th century Ubaldo Rosi was already making it sparkle.', 'src': [IMT_MAT, IMT_JESI]},
        'about': {'text': 'Early picking gives light, floral, citrus wines; full ripeness, from mid-September to early October, brings almond, broad fruit and a touch of anise. Castelli di Jesi: hills at 100–600 m open to the sea, on marl and clay with limestone. Matelica: an enclosed inland valley with vineyards at 250–700 m, cold winters and wide day–night swings, for riper sugar and high acidity. Both need at least 85 % Verdicchio.', 'src': [IMT_JESI, IMT_MAT, DISC5('Verdicchio dei Castelli di Jesi'), DISC5('Verdicchio di Matelica')]},
        'try': [
            {'id': 'it-verdicchio-dei-castelli-di-jesi', 'why': 'Verdicchio from hills open to the sea', 'src': [IMT_JESI]},
            {'id': 'it-verdicchio-di-matelica', 'why': 'Verdicchio from an inland mountain valley', 'src': [IMT_MAT]},
        ],
    },
})

# ---- Batch 6: France (2026-12-22) ----
CDC6 = lambda n, name: S5(f'https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/{n}', f'Cahier des charges: {name}', 'INAO / Ministère de l’Agriculture, via European Commission eAmbrosia')
IR6 = 'Inter Rhône (vins-rhone.com)'
IR_VIO = S5('https://www.vins-rhone.com/en/viognier-grape-variety', 'Viognier', IR6)
IR_CON = S5('https://www.vins-rhone.com/en/cotes-du-rhone-cru-aoc-condrieu', 'Côtes du Rhône Cru AOC Condrieu', IR6)
CON6 = 'Syndicat des vignerons de Condrieu (vin-condrieu.fr)'
CON_DEG = S5('https://vin-condrieu.fr/nos-condrieu/', 'Quand et comment les déguster (tasting, serving and food)', CON6)
CON_HIS = S5('https://vin-condrieu.fr/histoire-2/', 'Histoire', CON6)
CIVB6 = 'Conseil Interprofessionnel du Vin de Bordeaux (CIVB)'
CB_SEM = S5('https://www.bordeaux.com/en/grape-varieties/semillon/', 'Sémillon', CIVB6)
CB_ALL = S5('https://www.bordeaux.com/en/grape-varieties/', 'Grape varieties', CIVB6)
CB_SAU = S5('https://www.bordeaux.com/en/designations/graves-sauternes/sauternes/', 'Sauternes', CIVB6)
CB_STY = S5('https://www.bordeaux.com/en/wine-styles/', 'Wine styles', CIVB6)
IBJ = 'Inter Beaujolais (beaujolais.com)'
BJ_GAM = S5('https://www.beaujolais.com/en/cepage/gamay/', 'Gamay', IBJ)
BJ_TMP = S5('https://www.beaujolais.com/en/taste/tasting-advice/serving-temperatures/', 'Serving temperatures', IBJ)
BJ_BJ = S5('https://www.beaujolais.com/en/appellation/beaujolais/', 'Beaujolais', IBJ)
BJ_MOR = S5('https://www.beaujolais.com/en/appellation/morgon/', 'Morgon', IBJ)

G.update({
    'viognier': {
        'grown_in': 'The Rhône Valley, above all Condrieu and Château-Grillet; also California and Australia',
        'say': {'text': 'Viognier', 'ipa': '/ˌvi.oʊnˈjeɪ/', 'easy': 'vee-ohn-YAY', 'src': [WIKT5('viognier')]},
        'taste': {'text': 'Very aromatic dry white: apricot, white peach and mango, violet and iris, with gingerbread, honey and musk as it ages. Fine, supple and creamy on the palate, yet fresh.', 'src': [IR_VIO, IR_CON, CON_DEG]},
        'serving': {'text': 'As Condrieu: 11–13 °C, never ice-cold. Good young, and the top wines can keep for up to 20 years.', 'src': [CON_DEG]},
        'food': {'text': 'As Condrieu: foie gras, grilled lobster, asparagus, poultry, river fish, goat’s cheese such as Rigotte de Condrieu, or an apricot dessert.', 'src': [CON_DEG]},
        'history': {'text': 'At home on the steep slopes of the northern Rhône, where Condrieu was long a sweet wine; dry versions came in the early 20th century. War, factory work and fruit growing emptied the terraces, and in 1978 only 8 ha of Condrieu were left. A handful of growers replanted in the 1980s, and by the end of the century Viognier had spread to California and Australia.', 'src': [CON_HIS, IR_VIO]},
        'about': {'text': 'Buds early and ripens very early, with small, compact bunches of small berries. The juice is fragile and oxidises easily. It covers 1.9 % of the Rhône vineyard and is its second most planted white grape. Condrieu (AOC since 1940) and Château-Grillet are made only from Viognier; Côte-Rôtie, a red wine, may include some.', 'src': [IR_VIO, IR_CON]},
        'try': [
            {'id': 'fr-condrieu', 'why': 'Its historic home, 100 % Viognier', 'src': [IR_CON]},
            {'id': 'fr-chateau-grillet', 'why': 'A tiny appellation, also 100 % Viognier', 'src': [IR_VIO]},
        ],
    },
    'semillon': {
        'also_called': 'Chevrier, Mansois',
        'grown_in': 'Bordeaux, for sweet wines such as Sauternes and for dry white blends',
        'say': {'text': 'Sémillon', 'ipa': '[semijɔ̃] (French)', 'easy': 'seh-mee-YOHN', 'src': [WP5('S%C3%A9millon', 'Sémillon')]},
        'taste': {'text': 'Round and full, with low acidity and a long finish: pear, quince, mango and apricot, with honey and acacia blossom. In sweet wines it is silky and rich, with candied fruit and spice.', 'src': [CB_SEM, CB_STY]},
        'serving': {'text': 'General guide for white wine: 10–12 °C for lively whites, 12–14 °C for fuller ones, in a stemmed white-wine glass. Great sweet wines keep for 10–20 years or more.', 'src': [BIVB_T5, BIVB_G5, CB_STY]},
        'food': {'text': 'Sweet wines: foie gras, blue cheese, roast chicken, spiced dishes and fruit desserts. Dry, rounded blends: grilled fish, seafood, poultry and risotto.', 'src': [CB_SAU, CB_STY]},
        'history': {'text': 'The star of Bordeaux’s sweet wines. In Sauternes, morning fog from the Ciron river and afternoon sun bring noble rot, and the grapes are picked by hand in several passes. Sauternes wines are the only whites in the famous 1855 classification.', 'src': [CB_SEM, CB_SAU]},
        'about': {'text': 'Moderately vigorous and fairly early to ripen; sensitive to spring frost and summer drought. It makes up a little over 40 % of Bordeaux’s white vineyard. Noble rot (Botrytis cinerea) dries the berries and concentrates sugar and aroma: one vine then gives barely a glass of wine. Usually blended with Sauvignon Blanc, which adds freshness, and Muscadelle.', 'src': [CB_SEM, CB_ALL]},
        'try': [
            {'id': 'fr-sauternes', 'why': 'Sweet wine from noble-rot Sémillon', 'src': [CB_SAU]},
            {'id': 'fr-barsac', 'why': 'Sauternes’ neighbour, known for the same style', 'src': [CB_SEM]},
        ],
    },
    'gamay-noir': {
        'also_called': 'Gamay Noir à Jus Blanc',
        'grown_in': 'Beaujolais, home to about half of the world’s Gamay',
        'say': {'text': 'Gamay', 'ipa': '[ɡamɛ] (French)', 'easy': 'ga-MEH', 'src': [WP5('Gamay', 'Gamay')]},
        'taste': {'text': 'Bright, supple red full of raspberry, wild strawberry, blackberry and black cherry, sometimes with pepper and flowers. Light tannins and modest alcohol; the Beaujolais crus are deeper and can age.', 'src': [BJ_GAM, BJ_BJ]},
        'serving': {'text': 'Slightly cool. Beaujolais Nouveau 12 °C; Beaujolais and Beaujolais-Villages 13–14 °C; the crus 15–17 °C.', 'src': [BJ_TMP]},
        'food': {'text': 'Beaujolais: chicken, poultry terrine, andouillette sausage, veal and raw vegetables. Fuller crus such as Morgon: rib of beef, pork chops and soft cheese like Brie.', 'src': [BJ_BJ, BJ_MOR]},
        'history': {'text': 'Planted in Beaujolais since the early 17th century. Before phylloxera, Gamay was widespread in France and covered an estimated 160,000 ha; today there are about 30,000 ha worldwide, half of them in Beaujolais.', 'src': [BJ_GAM]},
        'about': {'text': 'A natural cross of Pinot Noir and Gouais Blanc, confirmed by DNA. It buds and ripens early and crops heavily, so growers prune it short, traditionally as low bushes (gobelet). Granite suits it best, but it adapts well. It makes 98 % of the Beaujolais vineyard’s plantings and runs through all 12 of its appellations.', 'src': [BJ_GAM, VIVC5(4377, 'GAMAY NOIR')]},
        'try': [
            {'id': 'fr-beaujolais', 'why': 'Gamay’s home', 'src': [BJ_GAM]},
            {'id': 'fr-morgon', 'why': 'A fuller Beaujolais cru that ages well', 'src': [BJ_MOR]},
        ],
    },
})

# Batch 6, chunk 2: Pinot Gris, Gewürztraminer, Aligoté
CIVA6 = 'Conseil Interprofessionnel des Vins d’Alsace (CIVA)'
AG = 'https://www.vinsalsace.com/en/tastes-and-colours/grapes-varieties/'
AL_PG = S5(AG + 'powerful-and-intense/pinot-gris-dalsace/', 'Pinot Gris d’Alsace', CIVA6)
AL_GW = S5(AG + 'powerful-and-intense/gewurztraminer-dalsace/', 'Gewurztraminer d’Alsace', CIVA6)
AL_BR = S5('https://www.vinsalsace.com/assets/files/pro-formateurs/6941/d8-gb-2020_bat.pdf', 'Alsace wines (brochure, 2020)', CIVA6)
AL_FD = S5('https://www.vinsalsace.com/assets/files/pro-formateurs/6935/accord_mets-vins_alsace__c10_gb.pdf', 'Alsace wines with food (chart, 2019)', CIVA6)
BV_ALI = S5('https://www.bourgogne-wines.com/wine-and-terroir/our-grape-varietals-our-colors/aligote/aligote-a-100-bourgogne-varietal,2799,10609.html', 'Aligoté: a 100% Bourgogne varietal', 'BIVB (Bureau Interprofessionnel des Vins de Bourgogne)')

G.update({
    'pinot-gris': {
        'grown_in': 'Alsace in France; also California and British Columbia',
        'say': {'text': 'Pinot Gris', 'ipa': '/ˌpiːnoʊ ˈɡriː/', 'easy': 'pee-noh GREE', 'src': [WP5('Pinot_gris', 'Pinot gris')]},
        'taste': {'text': 'As made in Alsace: full, round and velvety, with a long finish. Often smoky, with dried fruit, apricot, honey, beeswax and gingerbread, kept in balance by good acidity.', 'src': [AL_PG]},
        'serving': {'text': 'As in Alsace: 8–10 °C, in a long-stemmed tulip glass. Give it a little time in the glass to open up.', 'src': [AL_BR, AL_PG]},
        'food': {'text': 'Foie gras, roast pork or veal, duck and game, mushrooms and risotto, tagine with prunes or apricots, and rich cheeses such as Comté, Beaufort and Gruyère.', 'src': [AL_PG]},
        'history': {'text': 'Originally from Burgundy. A legend says Baron Lazare de Schwendi brought it to Alsace from Tokaj in Hungary around 1565, but grape experts doubt that his vines were Pinot Gris. The wine was long sold as Tokay d’Alsace, then Tokay Pinot Gris, and only as Pinot Gris since 1 April 2007.', 'src': [AL_PG]},
        'about': {'text': 'A natural mutation of Pinot Noir with greyish-pink to greyish-blue berries, small in tight bunches. The white wine it gives can be powerful, and can match dishes that usually call for a red.', 'src': [VIVC5(9275, 'PINOT GRIS'), AL_PG]},
        'try': [
            {'id': 'fr-alsace', 'why': 'Rich, smoky Pinot Gris, named on the label', 'src': [AL_PG]},
        ],
    },
    'gewuerztraminer': {
        'also_called': 'Gewurztraminer (the spelling used in Alsace)',
        'grown_in': 'Alsace in France; also California',
        'say': {'text': 'Gewürztraminer', 'ipa': '[ɡəˈvʏʁtstʁaˌmiːnɐ] (German)', 'easy': 'guh-VURTS-trah-mee-ner', 'src': [WP5('Gew%C3%BCrztraminer', 'Gewürztraminer')]},
        'taste': {'text': 'As made in Alsace: very aromatic, with lychee, passion fruit, pineapple, mango, rose, citrus and spice. Rich and full-bodied, with gentler freshness than other Alsace wines.', 'src': [AL_GW]},
        'serving': {'text': 'As in Alsace: 8–10 °C, in a long-stemmed tulip glass.', 'src': [AL_BR]},
        'food': {'text': 'Spicy or sweet-and-sour dishes from Asia, India, Mexico or Morocco; strong cheeses such as Munster, Maroilles and Livarot; apricot tart or crème caramel. Also good on its own as an aperitif.', 'src': [AL_GW]},
        'history': {'text': 'An especially aromatic selection of the old Traminer Rose, grown in Alsace for a very long time. In the past the wine was simply called Traminer, and was a little less powerful. The name Gewürztraminer means “spicy Traminer”.', 'src': [AL_GW]},
        'about': {'text': 'Small, pink to light red berries in rather loose, small bunches; the juice has a light musky scent. The pink skin deepens the colour of the white wine. Its close relative Savagnin Rose makes Klevener de Heiligenstein, a speciality of the Barr area.', 'src': [AL_GW, VIVC5(12609, 'GEWUERZTRAMINER')]},
        'try': [
            {'id': 'fr-alsace', 'why': 'Rich, very aromatic Gewurztraminer, named on the label', 'src': [AL_GW]},
        ],
    },
    'aligote': {
        'grown_in': 'Burgundy, with more than 1,800 of France’s 2,000 hectares',
        'say': {'text': 'Aligoté', 'ipa': '[a.li.ɡɔ.te] (French)', 'easy': 'ah-lee-goh-TAY', 'src': [S5('https://fr.wiktionary.org/wiki/aligot%C3%A9', '“aligoté”, pronunciation', 'Wiktionary (CC BY-SA 4.0)', 'reliable')]},
        'taste': {'text': 'Fresh, dry white with lively acidity and a touch of salt: white fruit and blossom, peach, lemon, green apple, hazelnut and acacia.', 'src': [BV_ALI]},
        'serving': {'text': 'General guide for lively white wine: 10–12 °C, in a stemmed white-wine glass. Lovely young, but it can be kept for a few years.', 'src': [BIVB_T5, BIVB_G5, BV_ALI]},
        'food': {'text': 'Oysters, shellfish and sea bass, poultry or roast pork, and fresh or aged cheese such as Crottin de Chavignol. A classic aperitif.', 'src': [BV_ALI]},
        'history': {'text': 'It appeared in Burgundy in the 17th century. Until phylloxera struck in the late 19th century, it grew next to Chardonnay even in Corton-Charlemagne and Montrachet. The appellation Bourgogne Aligoté was created in 1937, and in 1997 Bouzeron became the only village appellation for Aligoté alone.', 'src': [BV_ALI]},
        'about': {'text': 'A natural cross of Gouais Blanc and Pinot, which makes it a close relative of Chardonnay. Its grapes are bigger and more plentiful than Chardonnay’s. Mostly aged briefly in steel tanks, though some growers use oak.', 'src': [BV_ALI, VIVC5(312, 'ALIGOTE')]},
        'try': [
            {'id': 'fr-bouzeron', 'why': 'The only village appellation made just from Aligoté', 'src': [BV_ALI]},
            {'id': 'fr-bourgogne-aligote', 'why': 'Grown all over Burgundy', 'src': [BV_ALI]},
        ],
    },
})

FVN6 = 'Fédération des Vins de Nantes (muscadet.fr)'
BO6 = lambda uid, title: S5(f'https://info.agriculture.gouv.fr/boagri/document_administratif-{uid}/telechargement', f'Cahier des charges: {title}', 'INAO / Ministère de l’Agriculture (Bulletin officiel)')
MU_CDC6 = BO6('e435f8dc-85b9-4172-ac00-637750581682', 'Muscadet (arrêté of 26 November 2025)')
MU_FOOD = S5('https://www.muscadet.fr/a-table/inspirations/', 'À table: inspirations', FVN6)
MU_TEMP = S5('https://www.vinsdeloire.fr/en/loire-valley-wine-styles/dry-white-wine-fresh-elegant', 'Dry white wine, fresh and elegant', 'InterLoire (vinsdeloire.fr)')
IR_MUS = S5('https://www.vins-rhone.com/en/muscat-blanc-petits-grains-grape-variety', 'Muscat blanc à petits grains', IR6)
IR_BDV = S5('https://www.vins-rhone.com/en/aoc-vin-doux-naturel-muscat-de-beaumes-de-venise', 'Vin Doux Naturel AOC Muscat de Beaumes-de-Venise', IR6)
IR_DIE = S5('https://www.vins-rhone.com/en/aoc-clairette-de-die', 'AOC Clairette de Die', IR6)
IR_CIN = S5('https://www.vins-rhone.com/en/cinsault-or-cinsaut-grape-variety', 'Cinsault or Cinsaut', IR6)
IR_TAV = S5('https://www.vins-rhone.com/en/cotes-du-rhone-cru-aoc-tavel', 'Côtes du Rhône Cru AOC Tavel', IR6)
AL_MU = S5(AG + 'fresh-and-dry/muscat-dalsace/', 'Muscat d’Alsace', CIVA6)
LA_MIR = S5('https://www.languedoc-wines.com/en/appellations/pdo-muscat-de-mireval/', 'PDO Muscat de Mireval', 'Vins du Languedoc (languedoc-wines.com)')
PV_GR = S5('https://www.vinsdeprovence.com/en/le-vignoble/presentation-generale-64804f9668e62', 'The vineyard: grape varieties', 'Conseil Interprofessionnel des Vins de Provence (CIVP)')
CR_TEMP = S5('https://www.cotesdurhone.com/en/tasting/taste-wines-chilled', 'Serving temperatures', 'Syndicat Général des Vignerons des Côtes du Rhône (cotesdurhone.com)')

G.update({
    'melon': {
        'also_called': 'Melon de Bourgogne; Muscadet, after the wine',
        'grown_in': 'The Nantes area at the mouth of the Loire, France',
        'say': {'text': 'Melon de Bourgogne', 'ipa': '[məlɔ̃ də buʁɡɔɲ] (French)', 'easy': 'muh-LOHN duh boor-GON-yuh', 'src': [WP5('Melon_de_Bourgogne', 'Melon de Bourgogne')]},
        'taste': {'text': 'As made in Muscadet: light, dry and very fresh, with delicate white fruit and flowers. Wines kept longer on their lees (the spent yeast) are richer, with citrus too.', 'src': [MU_CDC6, MU_FOOD]},
        'serving': {'text': 'As for dry Loire whites: 10–12 °C.', 'src': [MU_TEMP]},
        'food': {'text': 'Seafood and fish, raw or cooked: mussels, prawns, salmon pasta, or fish and chips. Also cold chicken, vegetarian starters and grilled vegetables.', 'src': [MU_FOOD]},
        'history': {'text': 'It came from Burgundy, as its name says. The first written records of it around Nantes, under the name Muscadet, date from the mid-17th century. The terrible winter of 1709 destroyed most of the vines there. Melon stands frost better, so growers replanted with it.', 'src': [CDC6(3682, 'Muscadet')]},
        'about': {'text': 'A white grape, a cross of Gouais Blanc (Heunisch Weiss) and Pinot. The Nantes growers have favoured it on their best slopes for more than three centuries.', 'src': [VIVC5(7615, 'MELON'), MU_CDC6]},
        'try': [
            {'id': 'fr-muscadet', 'why': 'Fresh, simple and made to drink young', 'src': [MU_FOOD]},
            {'id': 'fr-muscadet-sevre-et-maine', 'why': 'Richer, aged on its lees', 'src': [MU_FOOD]},
        ],
    },
    'muscat-a-petits-grains-blancs': {
        'also_called': 'Moscato Bianco in Italy',
        'grown_in': 'The Rhône, Languedoc and Alsace in France; also Piedmont in Italy',
        'say': {'text': 'Muscat Blanc à Petits Grains', 'ipa': '[myska blɑ̃ a pəti ɡʁɛ̃] (French)', 'easy': 'moos-KAH blahn ah puh-tee GRAN', 'src': [WP5('Muscat_Blanc_%C3%A0_Petits_Grains', 'Muscat Blanc à Petits Grains')]},
        'taste': {'text': 'Intensely scented: orange, flowers, raisin and barley sugar in the sweet wines. Dry Muscat from Alsace tastes of fresh grapes.', 'src': [IR_MUS, AL_MU]},
        'serving': {'text': 'As in Alsace, for dry Muscat: 8–10 °C, in a long-stemmed tulip glass.', 'src': [AL_BR]},
        'food': {'text': 'Dry Muscat: aperitifs, asparagus or grilled fish. Sweet, fortified Muscat: a fine cheese board.', 'src': [AL_MU, LA_MIR]},
        'history': {'text': 'Probably Greek in origin. In Beaumes-de-Venise the vine is said to go back to Greek settlers; in the 1st century the Roman writer Pliny praised its lively, fruity wine and called it the “vine of the bees”. It has grown in Alsace since the early 16th century.', 'src': [IR_MUS, IR_BDV, AL_MU]},
        'about': {'text': 'One of more than 200 Muscat varieties, named for their musky scent. Its high sugar suits fortified wines such as Muscat de Beaumes-de-Venise and sweet sparkling Clairette de Die. It wakes early in spring, so frost is a risk. It mutates easily, and red-berried forms exist.', 'src': [IR_MUS, IR_DIE]},
        'try': [
            {'id': 'fr-muscat-de-beaumes-de-venise', 'why': 'Sweet and fortified, only from this Muscat', 'src': [IR_BDV]},
            {'id': 'fr-clairette-de-die', 'why': 'Sweet and sparkling; at least 75 % Muscat in the traditional style', 'src': [IR_DIE]},
            {'id': 'fr-alsace', 'why': 'Dry Muscat that tastes of fresh grapes', 'src': [AL_MU]},
        ],
    },
    'cinsaut': {
        'also_called': 'Cinsault',
        'grown_in': 'Southern France, above all the Rhône valley and Provence',
        'say': {'text': 'Cinsaut', 'ipa': '/ˈsænsoʊ/; French [sɛ̃so]', 'easy': 'SAN-soh', 'src': [WP5('Cinsaut', 'Cinsaut')]},
        'taste': {'text': 'Supple and fruity reds of medium colour, with soft tannins and moderate acidity. Rosés are fresh, delicate and fragrant.', 'src': [IR_CIN, PV_GR]},
        'serving': {'text': 'As in the Côtes du Rhône: rosé 10–13 °C, red 14–17 °C.', 'src': [CR_TEMP]},
        'food': {'na': 'the wine bodies’ pages on this grape suggest no dishes for it.', 'src': [IR_CIN, PV_GR]},
        'history': {'text': 'It comes from the south of France, where it was long also eaten as a table grape. Today it is one of the five most planted grapes in the Rhône valley, and widely used for rosé in Provence.', 'src': [IR_CIN, PV_GR]},
        'about': {'text': 'A black grape that needs heat and stands up to drought and wind. It is mostly blended: it brings fresh, delicate fruit and softens the power of other grapes.', 'src': [IR_CIN, PV_GR]},
        'try': [
            {'id': 'fr-tavel', 'why': 'Full-bodied Rhône rosé: Grenache with Cinsaut and others', 'src': [IR_TAV]},
            {'id': 'fr-cotes-de-provence', 'why': 'Pale Provence rosé, where Cinsaut is widely used', 'src': [PV_GR]},
        ],
    },
})


# ---------------------------------------------------------------- Batch 7 (22 Dec 2026): Germany and Austria
DWI5 = 'Deutsches Weininstitut (Wines of Germany)'
WIKTDE = lambda word: S5(f'https://de.wiktionary.org/wiki/{word}', f'“{unquote(word)}”, pronunciation', 'Wiktionary, German edition (CC BY-SA 4.0)', 'reliable')
DW7 = lambda path, title: S5(f'https://www.winesofgermany.com/{path}', title, DWI5)
D7 = lambda path, name: DW7(f'our-wine/grape-varieties/grape-variety/{path}', f'{name} (grape variety)')
D_TEMP = DW7('our-wine/wine-tasting/wine-tasting/170/wine-tasting', 'Wine tasting (serving temperatures)')
D_NOBLE = DW7('our-wine/wine-tasting/wine-tasting/192/noble-sweet-wines', 'Noble sweet wines')
D_SEA = DW7('our-wine/wine-and-food/wine-and-food/199/ocean-meets-wine', 'Ocean meets wine')
D_BBQ = DW7('our-wine/wine-and-food/wine-and-food/200/barbecue-wine', 'Barbecue and wine')
D_CHEESE = S5('https://www.deutscheweine.de/wein-speise/1513/k%C3%A4se-wein', 'Käse und Wein', DWI5)
D_SI, D_SCH = D7('108/silvaner', 'Silvaner'), D7('107/scheurebe', 'Scheurebe')
A7 = lambda n, slug, name: DW7(f'our-regions/growing-area/{n}/{slug}', f'{name} (growing area)')
JULI = S5('https://www.juliusspital-weingut.de/einkaufen/edelsuess/5043.2024-JULIUSSPITAL-Rieslaner-Auslese.html', '2024 Rieslaner Auslese', 'Weingut Juliusspital, Würzburg (VDP estate)', 'reliable')
WPDE_RIES = S5('https://de.wikipedia.org/wiki/Rieslaner', 'Rieslaner', 'Wikipedia, German edition (CC BY-SA 4.0)', 'reliable')

G.update({
    'silvaner-gruen': {
        'also_called': 'Grüner Silvaner; Sylvaner in Alsace',
        'grown_in': 'Germany, above all Rheinhessen and Franken',
        'say': {'text': 'Silvaner', 'ipa': '[zɪlˈvaːnɐ]', 'easy': 'zil-VAH-ner', 'src': [WIKTDE('Silvaner')]},
        'taste': {'text': 'Usually light and gently scented, with herbs, gooseberry and sometimes fresh hay, and mild acidity. From heavy soils it can be full-bodied, with ripe pear and artichoke.', 'src': [D_SI]},
        'serving': {'text': '10–12 °C.', 'src': [D_SI]},
        'food': {'text': 'Asparagus and fish are the classics. Also mussels, seafood carpaccio, whole fish with herbs, grilled vegetables, young Gouda and mild goat’s cheese.', 'src': [D_SI, D_SEA, D_BBQ, D_CHEESE]},
        'history': {'text': 'It probably came to Franken from Austria with Cistercian monks. The first vines on record in Germany were planted at Castell, near Würzburg, in 1659. Until the 1970s it was Germany’s most planted grape.', 'src': [D_SI]},
        'about': {'text': 'A white grape, a natural cross of Savagnin Blanc (Traminer) and Österreichisch Weiss. It shows its soil clearly. Germany has 4,419 ha (2022): Rheinhessen 1,932 ha, Franken 1,559 ha and Pfalz 468 ha.', 'src': [D_SI, VIVC5(11805, 'SILVANER GRUEN')]},
        'try': [
            {'id': 'de-franken', 'why': 'Its flagship home: about a quarter of the vineyards', 'src': [A7(66, 'franken', 'Franken')]},
            {'id': 'de-rheinhessen', 'why': 'The largest plantings in Germany', 'src': [D_SI]},
        ],
    },
    'rieslaner': {
        'also_called': 'Mainriesling (an old name)',
        'grown_in': 'Germany: mostly Franken, some in the Pfalz',
        'say': {'text': 'Rieslaner', 'ipa': '[ʁiːsˈlaːnɐ]', 'easy': 'rees-LAH-ner', 'src': [WIKTDE('Rieslaner')]},
        'taste': {'text': 'High acidity, and often sweet. One Würzburg estate describes its sweet Auslese as pineapple, ripe peach and citrus.', 'src': [WPDE_RIES, JULI]},
        'serving': {'na': 'no wine body gives a serving temperature for this rare grape.', 'src': [D_TEMP]},
        'food': {'text': 'No wine body names dishes for the grape itself. As it is often made sweet, the general guide for noble-sweet wines helps: fruity desserts, ice cream, sorbets or fruit cake.', 'src': [D_NOBLE]},
        'history': {'text': 'August Ziegler bred it in 1921 at the Bavarian state institute in Franken. It has been on the official list of varieties since 1957.', 'src': [VIVC5(10073, 'RIESLANER'), WPDE_RIES]},
        'about': {'text': 'A white grape, a cross of Silvaner and Riesling, confirmed by DNA tests. It is rare, ripens late and is often sold only as Spätlese or Auslese.', 'src': [VIVC5(10073, 'RIESLANER'), WPDE_RIES]},
        'try': [
            {'id': 'de-franken', 'why': 'Where it was bred and where most of it grows', 'src': [WPDE_RIES]},
            {'id': 'de-pfalz', 'why': 'Its second home', 'src': [WPDE_RIES]},
        ],
    },
    'scheurebe': {
        'also_called': 'Sämling 88; once also Dr.-Wagner-Rebe',
        'grown_in': 'Germany: Rheinhessen, Pfalz, Franken and Nahe',
        'say': {'text': 'Scheurebe', 'ipa': '[ˈʃɔɪ̯ˌʁeːbə]', 'easy': 'SHOY-ray-buh', 'src': [WIKTDE('Scheurebe')]},
        'taste': {'text': 'Very aromatic: mostly blackcurrant, sometimes mango, tangerine, lime, peach or very ripe pear, with lively acidity. Often made off-dry or sweet; noble-sweet wines keep for a long time.', 'src': [D_SCH]},
        'serving': {'text': 'No guide for this grape alone. The German Wine Institute serves young, light whites at 9–11 °C and ripe, fuller ones at 11–13 °C.', 'src': [D_TEMP]},
        'food': {'text': 'Dry to off-dry: spicy fish or poultry stews and Asian dishes such as Thai curry. Sweet: fruity desserts.', 'src': [D_SCH, D_SEA]},
        'history': {'text': 'Georg Scheu bred it in 1916 at Alzey in Rheinhessen. It was long thought to be Silvaner × Riesling. DNA tests in 2012 showed that the other parent is Bukettrebe. It took its breeder’s name after 1945.', 'src': [D_SCH]},
        'about': {'text': 'A white grape, a cross of Riesling and Bukettrebe. It wants good sites, almost as much as Riesling does. Germany has 1,499 ha (2023): Rheinhessen 743 ha, Pfalz about 328 ha, Franken 208 ha and Nahe 101 ha.', 'src': [D_SCH, VIVC5(10818, 'SCHEUREBE')]},
        'try': [
            {'id': 'de-rheinhessen', 'why': 'Where it was bred; half of the German plantings', 'src': [D_SCH]},
            {'id': 'de-pfalz', 'why': 'The second-largest plantings', 'src': [D_SCH]},
        ],
    },
})

D_PN7, D_DO, D_TRO = D7('94/sp%C3%A4tburgunder-pinot-noir', 'Spätburgunder / Pinot Noir'), D7('87/dornfelder', 'Dornfelder'), D7('96/trollinger', 'Trollinger')
D_MUSH = DW7('our-wine/wine-and-food/wine-and-food/196/mushrooms-wine', 'Mushrooms and wine')
D_GLASS = DW7('our-wine/wine-tasting/wine-tasting/188/wine-glasses', 'Wine glasses')

# Spätburgunder is Pinot Noir, not a grape of its own: the German name, facts and regions go on the Pinot Noir page
G['pinot-noir'].update({
    'also_called': 'Spätburgunder in Germany (sometimes Klevner in Baden)',
    'grown_in': 'France (above all Burgundy), Germany and many other cool regions',
    'about': {'text': 'Fine-skinned, hard to grow and very prone to vine diseases, it needs a northerly climate. Spätburgunder is the same grape under its German name: 11,519 ha in 2023, with Baden (5,029 ha) far ahead of the Pfalz and Rheinhessen. Frühburgunder (Pinot Noir Précoce), an earlier-ripening relative, has its own page.', 'src': [BIVB_PN, D_PN7, VIVC5(9279, 'PINOT NOIR')]},
    'food': {'text': 'Fuller Pinot Noirs with roasts, game or a cheese platter. Smooth ones from Baden or the Ahr suit a roast with mushrooms.', 'src': [DWI_PN, D_MUSH]},
    'try': [
        {'id': 'fr-bourgogne', 'why': 'Its historic home', 'src': [BIVB_PN]},
        {'id': 'de-baden', 'why': 'Germany’s largest plantings, as Spätburgunder', 'src': [D_PN7]},
        {'id': 'de-ahr', 'why': 'About two thirds of the vineyards, on steep slopes', 'src': [A7(64, 'ahr', 'Ahr')]},
    ],
})
G.update({
    'dornfelder': {
        'grown_in': 'Germany: mostly Rheinhessen and the Pfalz',
        'say': {'text': 'Dornfelder', 'ipa': '[ˈdɔʁnˌfɛldɐ]', 'easy': 'DORN-fell-der', 'src': [WIKTDE('Dornfelder')]},
        'taste': {'text': 'Very dark. Young wines burst with sour cherry, blackberry and elderberry. Barrel-aged ones are fuller and smoother, with less fruit and more tannin.', 'src': [D_DO]},
        'serving': {'text': 'No guide for this grape alone. The German Wine Institute serves ripe, full reds at 16–18 °C and barrel-aged, tannic ones at 18–20 °C. Fruity young Dornfelder can be slightly chilled in summer.', 'src': [D_TEMP, D_DO]},
        'food': {'text': 'Hearty roasts, game and cheese, such as medium-aged Gouda or mountain cheese. Barrel-aged: grilled lamb cutlets.', 'src': [D_DO, D_CHEESE, D_BBQ]},
        'history': {'text': 'August Herold bred it in 1955 at Weinsberg in Württemberg. It is named after Imanuel Dornfeld, who started the wine school there. At first it only gave colour to pale reds. Plantings grew from 124 ha in 1979 to 6,618 ha in 2023.', 'src': [D_DO]},
        'about': {'text': 'A black grape, a cross of Helfensteiner and Heroldrebe, and Germany’s second most important red after Pinot Noir. Rheinhessen has 3,021 ha and the Pfalz 2,454 ha (2023). It crops heavily, so careful growers cut off some bunches.', 'src': [D_DO, VIVC5(3659, 'DORNFELDER')]},
        'try': [
            {'id': 'de-rheinhessen', 'why': 'The largest plantings', 'src': [D_DO]},
            {'id': 'de-pfalz', 'why': 'The second-largest plantings', 'src': [D_DO]},
        ],
    },
    'schiava-grossa': {
        'also_called': 'Trollinger in Germany; Grossvernatsch or Vernatsch in South Tyrol',
        'grown_in': 'Germany (Württemberg) and northern Italy (South Tyrol)',
        'say': {'text': 'Trollinger', 'ipa': '[ˈtʁɔlɪŋɐ]', 'easy': 'TROLL-ing-er', 'src': [WIKTDE('Trollinger')]},
        'taste': {'text': 'As Trollinger: a light red, fresh and easy to drink, with flowers, a hint of muscat or wild cherry. The acidity is high for a red, and a little sweetness is often left in.', 'src': [D_TRO]},
        'serving': {'text': '14–16 °C, the German Wine Institute’s guide for light reds such as Trollinger.', 'src': [D_TEMP]},
        'food': {'text': 'A hearty snack, white meat or mild cream cheese. Also Brie or Camembert.', 'src': [D_TRO, D_CHEESE]},
        'history': {'text': 'Trollinger is the everyday red of Württemberg. From 1960 to 1995 German plantings grew by about 1,000 ha to some 2,500 ha; since then they have shrunk. The checked sources do not say when the grape first came to Germany.', 'src': [D_TRO]},
        'about': {'text': 'A black grape that ripens late, later than Riesling, and crops heavily. Germany has 1,888 ha (2023), nearly all of it in Württemberg (1,855 ha). Drink the wines young, from the year after the harvest.', 'src': [D_TRO, VIVC5(10823, 'SCHIAVA GROSSA')]},
        'try': [
            {'id': 'de-wurttemberg', 'why': 'Home of nearly all German Trollinger', 'src': [D_TRO]},
            {'id': 'it-alto-adige', 'why': 'South Tyrol, where it is called Vernatsch or Schiava', 'src': [D_TRO]},
        ],
    },
})

# Batch 7, chunk 3: Austria's grapes
BML = lambda slug, name: S5(f'https://www.bmluk.gv.at/themen/lebensmittel/trad-lebensmittel/getraenke/{slug}.html', f'{name} (traditional foods register)', 'Austrian Federal Ministry of Agriculture (BMLUK)')
A_GV, A_ZW, A_BF = BML('gruener_veltliner', 'Grüner Veltliner'), BML('zweigelt', 'Zweigelt'), BML('blaufraenkisch', 'Blaufränkisch')
WB7 = lambda path, title: S5(f'https://www.weinburgenland.at/{path}/', title, 'Wein Burgenland')
D_LEM = D7('89/lemberger', 'Lemberger')
G.update({
    'veltliner-gruen': {
        'also_called': 'Grüner, Veltliner or Weißgipfler; Grüner Muskateller in the past',
        'grown_in': 'Austria, above all Lower Austria (Niederösterreich); also Hungary, Czechia and Slovakia',
        'say': {'text': 'Grüner Veltliner', 'ipa': '[ˌɡʁyːnɐ fɛltˈliːnɐ]', 'easy': 'GROO-ner felt-LEE-ner', 'src': [WIKTDE('Grüner_Veltliner')]},
        'taste': {'text': 'Spicy, peppery and fruity, most often like apple, with a touch of white pepper. Very ripe wines can show mango, passion fruit or pineapple. With age come bread, nuts and almonds.', 'src': [A_GV]},
        'serving': {'text': 'General guide for white wine: 9–11 °C when young and light, 11–13 °C when ripe and full.', 'src': [D_TEMP]},
        'food': {'text': 'Wiener schnitzel, boiled beef (Tafelspitz), a cold platter or semi-hard cheese. Fuller wines suit Asian and Middle Eastern dishes; ice wine goes with dessert.', 'src': [A_GV]},
        'history': {'text': 'Records from the 18th century show it in Lower Austria under the wrong name Grüner Muskateller. By 1863 it was called the most widespread grape of Lower Austria. For a long time it was a grape for simple mass wine; lower yields changed that. In 2003 a Grüner Veltliner from the Weinviertel became Austria’s first DAC wine.', 'src': [A_GV]},
        'about': {'text': 'Austria’s most planted grape: about a third of all vineyards, some 14,600 ha (2021). Despite the name it is not closely related to Roter Veltliner. One parent is Traminer (Savagnin). Austrian researchers found the other in 2000, a single old vine at St. Georgen in Burgenland; the VIVC catalogue lists only the first.', 'src': [A_GV, VIVC5(12930, 'VELTLINER GRUEN')]},
        'try': [
            {'id': 'at-weinviertel', 'why': 'The largest plantings, and the peppery style', 'src': [A_GV]},
            {'id': 'at-wachau', 'why': 'Powerful wines from Danube terraces', 'src': [A_GV]},
            {'id': 'at-kamptal', 'why': 'Fruity wines with fine spice', 'src': [A_GV]},
        ],
    },
    'zweigeltrebe-blau': {
        'also_called': 'Blauer Zweigelt or Rotburger',
        'grown_in': 'Austria (Lower Austria and Burgenland); also Hungary and Czechia',
        'say': {'text': 'Zweigelt', 'ipa': '[ˈt͡svaɪ̯ɡl̩t]', 'easy': 'TSVYE-gelt', 'src': [WIKTDE('Zweigelt')]},
        'taste': {'text': 'Intense cherry, often sour cherry, and berries, with light spice. The acidity is pleasant and the tannin very gentle. Fruity when young, rounder with time.', 'src': [A_ZW]},
        'serving': {'text': 'General guide for red wine: 14–16 °C when light, 16–18 °C when ripe and full.', 'src': [D_TEMP]},
        'food': {'text': 'Salads, pasta, game, lamb, beef or poultry, and soft or semi-hard cheese.', 'src': [A_ZW]},
        'history': {'text': 'Friedrich Zweigelt crossed it in 1922 at the wine school in Klosterneuburg, near Vienna. The first trial vineyards were in Langenlois. It was first named Rotburger, after Klosterneuburg, but growers already knew it as Zweigelt, the name in use since 1975. After 1985 it overtook Blauer Portugieser as Austria’s leading red grape.', 'src': [A_ZW]},
        'about': {'text': 'Austria’s most planted red grape, a crossing of St. Laurent and Blaufränkisch. It covers more than 6,200 ha, about 13% of the country’s vineyards. It ripens early, resists frost and rot, and crops heavily, so careful growers keep the yield low.', 'src': [A_ZW, VIVC5(13484, 'ZWEIGELTREBE BLAU')]},
        'try': [
            {'id': 'at-neusiedlersee', 'why': 'Full, juicy Zweigelt, the area’s main grape', 'src': [WB7('wein-im-burgenland', 'Wein im Burgenland')]},
            {'id': 'at-carnuntum', 'why': 'Zweigelt from east of Vienna, alone or with Blaufränkisch', 'src': [A_ZW, A_BF]},
        ],
    },
    'blaufraenkisch': {
        'also_called': 'Lemberger or Limberger in Germany; Kékfrankos in Hungary; Frankovka in several Slavic languages',
        'grown_in': 'Austria (Burgenland and Carnuntum), Germany (Württemberg), Hungary and Slovenia',
        'say': {'text': 'Blaufränkisch', 'ipa': '[ˈblaʊ̯ˌfʁɛŋkɪʃ]', 'easy': 'BLOW-frenk-ish (blow rhymes with cow)', 'src': [WIKTDE('Blaufränkisch')]},
        'taste': {'text': 'Blackberry and sour cherry, earthy and mineral notes, sometimes chocolate. Fresh and lively, with firm tannin and a little more acidity than most Austrian reds.', 'src': [A_BF]},
        'serving': {'text': 'General guide for red wine: 16–18 °C when ripe and full, 18–20 °C for tannic or oak-aged reds.', 'src': [D_TEMP]},
        'food': {'text': 'Roast or grilled beef and lamb, game, pasta, savoury bakes, pâté and cheese. Light ones suit cold snacks or a summer barbecue.', 'src': [A_BF, D_LEM]},
        'history': {'text': 'It is on record in Austria from the late 18th century, around Vöslau south of Vienna. The name was fixed at a congress in Colmar in 1875. The German name Limberger points to the village of Limberg in Lower Austria. In the 20th century it became the main grape of the Mittelburgenland, which has called itself Blaufränkischland since 1989.', 'src': [A_BF, WB7('weinbaugebiete', 'Weinbaugebiete')]},
        'about': {'text': 'A black grape that covers about 6% of Austria’s vineyards, and 1,917 ha in Germany (2023). It is a parent of Zweigelt. One of its own parents is the old white grape Heunisch (Gouais Blanc). The other is Blaue Zimmettraube in the VIVC catalogue; the Austrian ministry calls it Sbulzina. The catalogue puts its origin in Slovenia; the ministry counts it as native to Austria.', 'src': [A_BF, D_LEM, VIVC5(1459, 'BLAUFRAENKISCH')]},
        'try': [
            {'id': 'at-mittelburgenland', 'why': 'More than half the vineyards are Blaufränkisch', 'src': [A_BF]},
            {'id': 'at-eisenberg', 'why': 'Mineral, fresh and long-lived', 'src': [A_BF, WB7('weinbaugebiete', 'Weinbaugebiete')]},
            {'id': 'de-wurttemberg', 'why': 'The German home, as Lemberger', 'src': [D_LEM]},
        ],
    },
})


# ---- Batch 8: Portugal and Greece (22 Dec 2026) ----
WOPG8 = lambda slug, name: S5(f'https://www.winesofportugal.com/en/portuguese-wines/grape-varieties-wine/{slug}/', name, 'Wines of Portugal (ViniPortugal)')
WOPS8 = S5('https://www.winesofportugal.com/en/portuguese-wines/wine-styles/', 'Wine styles', 'Wines of Portugal (ViniPortugal)')
IVVC8 = S5('https://www.ivv.gov.pt/wp-content/uploads/2026/03/Castas_continente_2025.xlsx', 'Vineyard area by grape, mainland Portugal, 2025', 'Instituto da Vinha e do Vinho (IVV)')
IVVR8 = S5('https://www.ivv.gov.pt/wp-content/uploads/2026/03/Castas_Regiao_2025.xlsx', 'Vineyard area by grape and wine region, 2025', 'Instituto da Vinha e do Vinho (IVV)')
DAOC8 = S5('https://www.cvrdao.pt/pt/castas/', 'Castas', 'Comissão Vitivinícola Regional do Dão')
VVG8 = S5('https://www.vinhoverde.pt/en/vineyard/vineyard-establishment/grape-varieties/', 'Grape varieties', 'Comissão de Viticultura da Região dos Vinhos Verdes (CVRVV)')
VVL8 = S5('https://www.vinhoverde.pt/en/region/designation-of-origin-vinho-verde/', 'Designation of Origin Vinho Verde', 'Comissão de Viticultura da Região dos Vinhos Verdes (CVRVV)')
DZW8 = S5('https://www.ivdp.pt/en/wines/douro-wines/wines/', 'The wines of the Douro', 'Instituto dos Vinhos do Douro e do Porto (IVDP)')
G['tempranillo-tinto'].update({
    'also_called': 'Tinta Roriz (Douro and Dão) and Aragonez (rest of Portugal)',
    'grown_in': 'Spain (above all Rioja and Ribera del Duero) and Portugal',
    'serving': {'text': 'Portuguese wines: young Douro reds at 13–15 °C, aged ones at 16–18 °C (IVDP guide for Douro reds).', 'src': [DZW8]},
    'about': {'text': 'Thick-skinned black grape with a short growing cycle, sensitive to pests and diseases and low in drought resistance; versatile across rosés, young carbonic reds and long-ageing reds. Tinta Roriz and Aragonez are the same grape under its Portuguese names. It is mainland Portugal’s most planted grape, with 16,706 ha in 2025, and is usually blended there with Touriga Nacional, Touriga Franca or Trincadeira.', 'src': [RJ_TEMP, WOPG8('aragonez-tinta-roriz', 'Aragonez / Tinta Roriz'), IVVC8]},
    'food': {'text': 'Younger oak-aged styles (such as Rioja Crianza) with pasta, grilled meats, soft cheeses and barbecues; older, more structured styles (such as Reserva) with more elaborate dishes and red meat. Portuguese wines: cod, oily fish or a red-meat stew.', 'src': [RJ_CR, WOPG8('aragonez-tinta-roriz', 'Aragonez / Tinta Roriz')]},
    'try': [
        {'id': 'es-rioja', 'why': 'Its historic home', 'src': [RJ_TEMP]},
        {'id': 'pt-douro', 'why': 'As Tinta Roriz, the valley’s second most planted grape', 'src': [IVVR8]},
        {'id': 'pt-alentejo', 'why': 'As Aragonez, in rich, round reds', 'src': [IVVR8, WOPS8]},
    ],
})
G.update({
    'touriga-nacional': {
        'grown_in': 'Portugal: above all the Douro and the Dão',
        'say': {'text': 'Touriga Nacional', 'ipa': '/to(w)ˈɾi.ɡɐ nɐ.sjuˈnal/', 'easy': 'toh-REE-guh nah-syoo-NAHL', 'src': [WIKT5('touriga'), WIKT5('nacional')]},
        'taste': {'text': 'Deep, dark colour. Blackcurrant, raspberry and blackberry with flowers, wild herbs and liquorice, and firm tannin.', 'src': [WOPG8('touriga-nacional', 'Touriga Nacional'), DAOC8]},
        'serving': {'text': 'Young Douro reds at 13–15 °C, aged ones at 16–18 °C (IVDP guide for Douro reds).', 'src': [DZW8]},
        'history': {'text': 'Both the Dão and the Douro claim to be its birthplace. In the Dão it was the main grape before the phylloxera pest struck in the 19th century.', 'src': [WOPG8('touriga-nacional', 'Touriga Nacional'), DAOC8]},
        'about': {'text': 'Many call it Portugal’s finest red grape. Yields are low, and thick skins give much colour and tannin. It covered 11,528 ha of mainland Portugal in 2025, about 5,180 of them in the Douro and 1,870 in the Dão.', 'src': [WOPG8('touriga-nacional', 'Touriga Nacional'), IVVC8, IVVR8]},
        'food': {'text': 'Red meat, above all beef, barbecue, charcuterie, hard cheese and rich pasta dishes.', 'src': [WOPG8('touriga-nacional', 'Touriga Nacional'), WOPS8]},
        'try': [
            {'id': 'pt-dao', 'why': 'Elegant and perfumed, from granite hills', 'src': [WOPS8]},
            {'id': 'pt-douro', 'why': 'Big blends from schist terraces', 'src': [WOPS8]},
            {'id': 'pt-alentejo', 'why': 'Riper and rounder, in the hot south', 'src': [WOPS8, IVVR8]},
        ],
    },
    'loureiro-blanco': {
        'also_called': 'Loureiro in Portugal, Loureira in Galicia (Spain)',
        'grown_in': 'Portugal: the Vinho Verde region; Spain: Galicia',
        'say': {'text': 'Loureiro', 'ipa': '/lo(w)ˈɾɐj.ɾu/', 'easy': 'loh-RAY-roo', 'src': [WIKT5('loureiro')]},
        'taste': {'text': 'Very fragrant: laurel flower, orange and lime blossom, with lemon, apple and peach. Fresh, with gentle acidity.', 'src': [WOPG8('loureiro', 'Loureiro'), VVG8]},
        'serving': {'na': 'no checked source gives a serving temperature for Loureiro.', 'src': [WOPG8('loureiro', 'Loureiro'), VVG8]},
        'history': {'text': 'The name means laurel, or bay tree. Wines of Portugal places its home in the valley of the river Lima in northern Portugal; the grape catalogue VIVC lists Spain as its origin.', 'src': [WOPG8('loureiro', 'Loureiro'), VIVC5(6912, 'LOUREIRO BLANCO')]},
        'about': {'text': 'The most planted grape of the Vinho Verde region: 24% of the vineyards, about 5,660 ha in 2025. It does best near the coast, crops well and is made alone or in blends.', 'src': [IVVR8, VVG8]},
        'food': {'text': 'As a light Vinho Verde: seafood, fish, salads and Thai dishes.', 'src': [WOPS8]},
        'try': [
            {'id': 'pt-vinho-verde', 'why': 'Its home; look for Lima on the label', 'src': [VVL8]},
            {'id': 'pt-minho', 'why': 'The regional wine of the same corner of Portugal', 'src': [VVG8]},
            {'id': 'es-rias-baixas', 'why': 'As Loureira, in Galician white blends', 'src': [S5('https://ec.europa.eu/agriculture/eambrosia/geographical-indications-register/', 'eAmbrosia register entry for Rías Baixas', 'European Commission, DG AGRI (eAmbrosia)')]},
        ],
    },
})
# chunk 2: Baga, Arinto, Assyrtiko
WOGG8 = lambda path, title: S5(f'https://winesofgreece.org/{path}/', title, 'Wines of Greece (National Inter-Professional Organization of Vine and Wine of Greece)')
# Greek spelling marks the stressed syllable, so the official Greek name shows how to stress the word
GR_SAY8 = lambda n, name, greek: S5(f'https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/{n}', f'Technical file {name}: Greek name {greek}, whose accent marks the stressed syllable', 'European Commission, DG AGRI (eAmbrosia)')
SANG8 = S5('https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/10656', 'Technical file PDO-GR-A1065 (Santorini)', 'European Commission, DG AGRI (eAmbrosia)')
G.update({
    'baga': {
        'grown_in': 'Portugal: above all Bairrada, some in the Dão',
        'say': {'text': 'Baga', 'ipa': '/ˈba.ɡɐ/', 'easy': 'BAH-guh', 'src': [WIKT5('baga')]},
        'taste': {'text': 'Berries and black plum with hints of coffee, tobacco and smoke; deep colour, much tannin and high acidity. With age it turns softer, with herbs, cedar and dried fruit.', 'src': [WOPG8('baga', 'Baga')]},
        'serving': {'na': 'no checked source gives a serving temperature for Baga.', 'src': [WOPG8('baga', 'Baga'), WOPS8]},
        'history': {'text': 'Bairrada, between Coimbra and the sea, is its famous home; nearly half of the vineyards there are still Baga. The checked sources tell nothing about its earlier past.', 'src': [WOPG8('baga', 'Baga'), IVVR8]},
        'about': {'text': 'A difficult grape: small, thick-skinned berries that ripen late and rot easily in September rain. It does best on clay in full sun. Mainland Portugal had 4,608 ha in 2025, about 4,170 of them in Bairrada. It also makes rosé and sparkling wine.', 'src': [WOPG8('baga', 'Baga'), IVVC8, IVVR8, WOPS8]},
        'food': {'text': 'Roast suckling pig and duck; also game and rich stews.', 'src': [WOPG8('baga', 'Baga'), WOPS8]},
        'try': [
            {'id': 'pt-bairrada', 'why': 'Its home, with firm reds that age well', 'src': [WOPG8('baga', 'Baga')]},
            {'id': 'pt-dao', 'why': 'Part of the blend in the hills next door', 'src': [WOPG8('baga', 'Baga'), IVVR8]},
            {'id': 'pt-beira-atlantico', 'why': 'The regional wine of the same coast', 'src': [WOPG8('baga', 'Baga')]},
        ],
    },
    'arinto': {
        'also_called': 'Pedernã in the Vinho Verde region',
        'grown_in': 'Portugal: most wine regions, above all Vinho Verde, the Alentejo and Bucelas',
        'say': {'text': 'Arinto', 'na': 'No Portuguese sound guide for Arinto was found in the checked sources.', 'src': [WIKT5('arinto')]},
        'taste': {'text': 'Green apple, lime and lemon, with lively acidity and a mineral feel. Not a strongly scented grape.', 'src': [WOPG8('arinto', 'Arinto')]},
        'serving': {'na': 'no checked source gives a serving temperature for Arinto.', 'src': [WOPG8('arinto', 'Arinto'), VVG8]},
        'history': {'text': 'Its classic home is Bucelas, near Lisbon, where it is said to reach its peak. From there to the Minho it goes by many local names. The checked sources give no date for its origin.', 'src': [WOPG8('arinto', 'Arinto'), VVG8]},
        'about': {'text': 'It keeps its acidity even in hot places, so growers use it to freshen blends and for sparkling wine. Mainland Portugal had 6,288 ha in 2025: about 2,870 in the Vinho Verde region and 1,050 in the Alentejo.', 'src': [WOPG8('arinto', 'Arinto'), IVVC8, IVVR8]},
        'food': {'text': 'Seafood, white fish, grilled chicken, salads, light pasta and Asian dishes.', 'src': [WOPG8('arinto', 'Arinto')]},
        'try': [
            {'id': 'pt-bucelas', 'why': 'Where the grape reaches its peak', 'src': [WOPG8('arinto', 'Arinto')]},
            {'id': 'pt-vinho-verde', 'why': 'As Pedernã, in light, crisp whites', 'src': [VVG8]},
            {'id': 'pt-alentejo', 'why': 'It brings freshness to the hot south', 'src': [WOPG8('arinto', 'Arinto')]},
        ],
    },
    'assyrtiko': {
        'grown_in': 'Greece: Santorini first, now most Greek wine regions',
        'say': {'text': 'Assyrtiko', 'easy': 'ah-SEER-tee-koh', 'src': [GR_SAY8('10656', 'PDO-GR-A1065 (Santorini)', 'Ασύρτικο')]},
        'taste': {'text': 'Lemon and orange peel, yellow fruit and a stony, mineral note. Full body, high alcohol and crisp acidity; more texture than perfume.', 'src': [WOGG8('varieties/assyrtiko', 'Assyrtiko'), SANG8]},
        'serving': {'na': 'no checked source gives a serving temperature for Assyrtiko.', 'src': [WOGG8('varieties/assyrtiko', 'Assyrtiko'), SANG8]},
        'history': {'text': 'It comes from Santorini, where vines have grown for at least 3,500 years. From there it spread all over Greece and became one of the country’s most important white grapes.', 'src': [WOGG8('varieties/assyrtiko', 'Assyrtiko'), SANG8]},
        'about': {'text': 'One of the rare white grapes that stay crisp in hot, dry places. Away from Santorini it shows more fruit and a lighter build. Sun-dried grapes give the sweet Vinsanto. Dry wines can age five to ten years or more.', 'src': [WOGG8('varieties/assyrtiko', 'Assyrtiko')]},
        'food': {'text': 'Grilled fish and seafood.', 'src': [WOGG8('varieties/assyrtiko', 'Assyrtiko')]},
        'try': [
            {'id': 'gr-santorini', 'why': 'Its home: lean, mineral and concentrated', 'src': [WOGG8('varieties/assyrtiko', 'Assyrtiko')]},
            {'id': 'gr-plagies-melitona', 'why': 'Dry whites from the north', 'src': [WOGG8('varieties/assyrtiko', 'Assyrtiko')]},
            {'id': 'gr-rodos', 'why': 'Part of the dry whites of Rhodes', 'src': [WOGG8('varieties/assyrtiko', 'Assyrtiko')]},
        ],
    },
})
# chunk 3: Agiorgitiko, Xinomavro, Vidiano
WONG8 = lambda page, title: S5(f'https://www.winesofnaoussa.com/en/{page}.html', title, 'Winemakers and Winegrowers Association of Naoussa')
WOCG8 = lambda path, title: S5(f'https://www.winesofcrete.gr/{path}/', title, 'Wines of Crete (Winemakers’ Network of Crete)')
NEMG8 = S5('https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/10693', 'Technical file PDO-GR-A1573 (Nemea)', 'European Commission, DG AGRI (eAmbrosia)')
NAOG8 = S5('https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/11098', 'Technical file PDO-GR-A1610 (Naoussa)', 'European Commission, DG AGRI (eAmbrosia)')
XINO8 = WONG8('xinomavro', 'Xinomavro: the grape of Naoussa PDO')
G.update({
    'agiorgitiko': {
        'also_called': 'St George (the meaning of its name)',
        'grown_in': 'Greece: Nemea first, also the rest of the Peloponnese, Attica and Macedonia',
        'say': {'text': 'Agiorgitiko', 'easy': 'ah-yor-YEE-tee-koh', 'src': [GR_SAY8('10693', 'PDO-GR-A1573 (Nemea)', 'Αγιωργίτικο')]},
        'taste': {'text': 'Fresh red fruit such as redcurrant, with medium acidity and soft tannins. Oak ageing adds sweet spice, chocolate and plum jam.', 'src': [WOGG8('varieties/agiorgitiko', 'Agiorgitiko'), NEMG8]},
        'serving': {'na': 'no checked source gives a serving temperature for Agiorgitiko.', 'src': [WOGG8('varieties/agiorgitiko', 'Agiorgitiko'), NEMG8]},
        'history': {'text': 'It is named after Agios Georgios (Saint George), the old name of the town of Nemea. The high mountains around kept it there for centuries, and only in recent decades has it spread to other parts of Greece.', 'src': [NEMG8, WOGG8('varieties/agiorgitiko', 'Agiorgitiko')]},
        'about': {'text': 'One grape, many wines: rosé, light young reds, firm oak-aged reds and sweet wines from dried grapes. It is the only grape allowed in Nemea, which has about 3,000 ha of it. Rosé cannot be called Nemea.', 'src': [WOGG8('varieties/agiorgitiko', 'Agiorgitiko'), WOGG8('regions/corinthia', 'Corinthia'), NEMG8]},
        'food': {'text': 'Wines of Greece calls it a match for a wide range of dishes and shared meals, but names no single classic.', 'src': [WOGG8('varieties/agiorgitiko', 'Agiorgitiko'), WOGG8('greek-wine-modern-gastronomy', 'Greek Wine & Modern Gastronomy')]},
        'try': [
            {'id': 'gr-nemea', 'why': 'Its home, where it is the only grape', 'src': [NEMG8]},
            {'id': 'gr-argolida', 'why': 'The regional wine of the district next door', 'src': [WOGG8('varieties/agiorgitiko', 'Agiorgitiko')]},
        ],
    },
    'xynomavro': {
        'also_called': 'Xynomavro (another spelling)',
        'grown_in': 'Greece: the north and centre, above all Naoussa, Amyntaio, Goumenissa and Rapsani',
        'say': {'text': 'Xinomavro', 'easy': 'ksee-NOH-mah-vroh', 'src': [GR_SAY8('11098', 'PDO-GR-A1610 (Naoussa)', 'Ξινόμαυρο')]},
        'taste': {'text': 'Sour cherry, strawberry, tomato, olive and spice, with vivid acidity and grippy tannins. With age: mushroom, truffle and dried fruit.', 'src': [XINO8]},
        'serving': {'na': 'no checked source gives a serving temperature for Xinomavro.', 'src': [XINO8, WOGG8('varieties/xinomavro', 'Xinomavro')]},
        'history': {'text': 'The name joins the Greek words for “sour” and “black”. Naoussa is one of its oldest homes: vineyards there are on record since 1528. People often compare it with Nebbiolo, but the two are not related.', 'src': [XINO8, NAOG8]},
        'about': {'text': 'A demanding grape: it grows strongly, falls ill easily and ripens late. Thin skins give a pale wine, yet the tannins are firm and good bottles develop for decades. It also makes rosé, sparkling and sweet wines.', 'src': [XINO8, WOGG8('varieties/xinomavro', 'Xinomavro')]},
        'food': {'text': 'Roast lamb, moussaka, grilled meat, mushrooms, aubergine and tomato sauces.', 'src': [XINO8]},
        'try': [
            {'id': 'gr-naousa', 'why': 'The classic: only Xinomavro, made to age', 'src': [XINO8]},
            {'id': 'gr-amyntaio', 'why': 'Reds, rosés and sparkling wine', 'src': [WOGG8('varieties/xinomavro', 'Xinomavro')]},
            {'id': 'gr-goumenissa', 'why': 'Blended with Negoska and softer when young', 'src': [WOGG8('varieties/xinomavro', 'Xinomavro')]},
        ],
    },
    'vidiano': {
        'grown_in': 'Greece: Crete, first of all Rethymno',
        'say': {'text': 'Vidiano', 'easy': 'vee-thyah-NOH', 'src': [WOCG8('varieties/vidiano', 'Βιδιανό (the Greek accent marks the stressed syllable)')]},
        'taste': {'text': 'Apricot and other stone fruit, flowers and sometimes sweet herbs. Creamy and full, with medium to high acidity.', 'src': [WOGG8('varieties/vidiano', 'Vidiano'), WOCG8('en/varieties/vidiano', 'Vidiano')]},
        'serving': {'na': 'no checked source gives a serving temperature for Vidiano.', 'src': [WOGG8('varieties/vidiano', 'Vidiano'), WOCG8('en/varieties/vidiano', 'Vidiano')]},
        'history': {'text': 'It comes from Rethymno on Crete and was little known until a short time ago. Commercial wines are recent, but plantings are spreading over Crete and to the Greek mainland.', 'src': [WOGG8('varieties/vidiano', 'Vidiano')]},
        'about': {'text': 'Growers are still learning how to handle it. It ripens late and loses structure when it carries too many grapes. The wines are dry, sometimes aged in oak, and seem able to age five years or more.', 'src': [WOGG8('varieties/vidiano', 'Vidiano')]},
        'food': {'text': 'Seafood pasta and charcoal-grilled fish.', 'src': [WOGG8('varieties/vidiano', 'Vidiano')]},
        'try': [
            {'id': 'gr-kriti', 'why': 'Most pure Vidiano wines carry this name', 'src': [WOGG8('varieties/vidiano', 'Vidiano')]},
            {'id': 'gr-chandakas-candia', 'why': 'A small part of the white blend', 'src': [WOGG8('varieties/vidiano', 'Vidiano')]},
            {'id': 'gr-rethymno', 'why': 'The district it comes from', 'src': [WOGG8('varieties/vidiano', 'Vidiano')]},
        ],
    },
})

# ---- Batch 9 (22 Dec 2026): United States, from state wine boards, grape associations and universities ----
MO9 = lambda slug, name: S5(f'https://missouriwine.org/education/learn-the-basics/varietals/{slug}', name, 'Missouri Wine & Grape Board')
MOP9 = S5('https://missouriwine.org/node/27806', 'A guide to varietal pairings', 'Missouri Wine & Grape Board')
ZAP9 = S5('https://zinfandel.org/learn/history/', 'History of Zinfandel', 'Zinfandel Advocates & Producers (ZAP)')
CWA9 = S5('https://www.calaveraswines.org/amp/calaveras-grape-varietal-of-the-month-zinfandel', 'Grape varietal of the month: Zinfandel', 'Calaveras Winegrape Alliance')
SCV9 = S5('https://sonomawine.com/sonoma-county-wine/', 'Sonoma County wine: grapes and styles', 'Sonoma County Vintners')
PSI9 = lambda path, title: S5(f'https://www.psiloveyou.org/{path}/', title, 'P.S. I Love You (Petite Sirah association)')
TX9 = S5('https://www.txwines.org/texas-wine-grape-varieties/', 'Texas wine grape varieties', 'Texas Wine and Grape Growers Association')
NYG9 = S5('https://newyorkwines.org/wp-content/uploads/2026/03/New-York-Wine-Reference-Guide-2026-v1.pdf', 'New York Wine Reference Guide 2026', 'New York Wine & Grape Foundation')
VIVC9 = lambda n, name: S5(f'https://www.vivc.de/index.php?r=passport%2Fview&id={n}', f'VIVC passport {n}: {name}', 'Vitis International Variety Catalogue (VIVC), JKI Geilweilerhof', 'scholarly')
UFA9 = S5('https://programs.ifas.ufl.edu/plant-breeding/grape', 'Grape breeding', 'University of Florida, IFAS')
UFN9 = S5('https://blogs.ifas.ufl.edu/news/?p=1499', 'Blanc du Bois in Texas (news release)', 'University of Florida, IFAS')
NYW9 = S5('https://newyorkwines.org/grapes/', 'The grapes of New York', 'New York Wine & Grape Foundation')
G.update({
    'primitivo': {
        'also_called': 'Zinfandel (its name in California); Tribidrag or Crljenak Kaštelanski (in Croatia)',
        'grown_in': 'California as Zinfandel (more than 39,000 acres, about 16,000 ha); southern Italy as Primitivo; also Croatia',
        'say': {'text': 'Zinfandel', 'ipa': '/ˈzɪnfn̩dɛl/', 'easy': 'ZIN-fun-del', 'src': [S5('https://en.wiktionary.org/wiki/zinfandel', '“zinfandel”, pronunciation', 'Wiktionary (CC BY-SA 4.0)', 'reliable')]},
        'taste': {'text': 'Jammy blackberry, blueberry, plum and dark cherry, with hints of cinnamon, black pepper and licorice. Full, soft and high in alcohol.', 'src': [CWA9, SCV9]},
        'serving': {'text': 'Red Zinfandel slightly cooler than room temperature: about 20 minutes in the refrigerator. Too warm, and the alcohol takes over. White Zinfandel chilled.', 'src': [CWA9]},
        'history': {'text': 'Zinfandel reached the United States in the 1820s, when George Gibbs brought vines from Vienna to Long Island. It arrived in California in the early 1850s and became a favourite of the Gold Rush years. For a long time nobody knew where it came from. DNA tests then showed that it is the same grape as Primitivo in Italy and an old Croatian grape, Tribidrag.', 'src': [ZAP9, CWA9]},
        'about': {'text': 'Zinfandel and Primitivo are one variety under two names; the grape catalogue VIVC files both under Primitivo. Bunches ripen unevenly, so raisins and green berries can hang side by side. White Zinfandel is a light, sweet pink wine from the same grape.', 'src': [CWA9, ZAP9]},
        'food': {'text': 'Saucy barbecue, caramelised vegetables and creamy cheeses.', 'src': [CWA9]},
        'try': [
            {'id': 'us-dry-creek-valley', 'why': 'Known for its Zinfandel', 'src': [S5('https://sonomawine.com/appellations/', 'Sonoma County appellations', 'Sonoma County Vintners')]},
            {'id': 'us-paso-robles', 'why': 'Calls it its heritage grape', 'src': [S5('https://pasowine.com/paso-robles/geography-climate/', 'Geography & Climate', 'Paso Robles Wine Country Alliance')]},
        ],
    },
    'durif': {
        'also_called': 'Petite Sirah (its usual name in the United States)',
        'grown_in': 'California first of all, as Petite Sirah; also a little in southern France and Portugal',
        'say': {'text': 'Petite Sirah', 'na': 'neither Wiktionary nor the grape’s own association gives a pronunciation for Petite Sirah or Durif.', 'src': [PSI9('f-a-q', 'F.A.Q.')]},
        'taste': {'text': 'Spicy and plummy, with very deep colour and plenty of tannin.', 'src': [TX9, PSI9('petite-sirah-historical-timeline', 'Petite Sirah Historical Timeline')]},
        'serving': {'na': 'no checked source gives a serving temperature for Petite Sirah.', 'src': [PSI9('f-a-q', 'F.A.Q.')]},
        'history': {'text': 'François Durif, a botanist in Montpellier, found it as a seedling of the old grape Peloursin and named it after himself. Charles McIver brought it to California in the 1880s. In 1961 Concannon in Livermore Valley made the first wine sold under the grape’s name.', 'src': [PSI9('petite-sirah-historical-timeline', 'Petite Sirah Historical Timeline')]},
        'about': {'text': 'It is not a small Syrah but a child of Syrah: DNA shows Peloursin as the other parent. Nearly all vines sold as Petite Sirah in California are Durif. Since 2011 US labels may use either name.', 'src': [PSI9('f-a-q', 'F.A.Q.'), PSI9('petite-sirah-historical-timeline', 'Petite Sirah Historical Timeline')]},
        'food': {'text': 'Grilled steak, beef burgers, short ribs, smoked brisket, steak tacos and lasagna.', 'src': [PSI9('food-recommendations', 'Food Recommendations')]},
        'try': [
            {'id': 'us-livermore-valley', 'why': 'Where the first wine labelled Petite Sirah was made', 'src': [PSI9('petite-sirah-historical-timeline', 'Petite Sirah Historical Timeline')]},
            {'id': 'us-paso-robles', 'why': 'Grown here since the 1920s', 'src': [S5('https://pasowine.com/paso-robles/region-history/', 'Region History', 'Paso Robles Wine Country Alliance')]},
        ],
    },
    'vidal-blanc': {
        'also_called': 'Vidal',
        'grown_in': 'The colder parts of the United States, such as Missouri (about 99 acres, 40 ha) and New York',
        'say': {'text': 'Vidal Blanc', 'easy': 'vee-dahl-blahnc', 'src': [MOP9]},
        'taste': {'text': 'Pear, apple and citrus, with a touch of honeysuckle. Medium-bodied, crisp and clean.', 'src': [MO9('vidal-blanc', 'Vidal Blanc'), NYG9]},
        'serving': {'text': '44–55 °F (7–13 °C).', 'src': [MO9('vidal-blanc', 'Vidal Blanc')]},
        'history': {'text': 'The French breeder Jean-Louis Vidal created it in the 1930s. It found a new home in the cold winters of North America.', 'src': [MO9('vidal-blanc', 'Vidal Blanc'), S5('https://www.vivc.de/index.php?r=passport%2Fview&id=13047', 'VIVC passport 13047: Vidal Blanc', 'Vitis International Variety Catalogue (VIVC), JKI Geilweilerhof', 'scholarly')]},
        'about': {'text': 'A hybrid: one parent is the European grape Trebbiano Toscano (Ugni Blanc), the other the hybrid Rayon d’Or. Thick skins help it through the cold. It makes dry, semi-dry, late-harvest and ice wines, and some sparkling ones.', 'src': [NYG9, MO9('vidal-blanc', 'Vidal Blanc')]},
        'food': {'text': 'Grilled chicken and seafood, sushi, mozzarella, and pasta in a cream sauce.', 'src': [MO9('vidal-blanc', 'Vidal Blanc'), MOP9]},
        'try': [
            {'id': 'us-hermann', 'why': 'In Missouri, where Vidal Blanc has a firm place', 'src': [MO9('vidal-blanc', 'Vidal Blanc')]},
            {'id': 'us-augusta', 'why': 'Also in Missouri', 'src': [MO9('vidal-blanc', 'Vidal Blanc')]},
        ],
    },
    'cayuga-white': {
        'grown_in': 'New York, above all the Finger Lakes',
        'say': {'text': 'Cayuga', 'ipa': '/kəˈjuːɡə/', 'easy': 'kuh-YOO-guh', 'src': [S5('https://en.wiktionary.org/wiki/Cayuga', '“Cayuga”, pronunciation', 'Wiktionary (CC BY-SA 4.0)', 'reliable')]},
        'taste': {'text': 'Green apple with a sweet, candy-like scent. Medium-bodied, with balancing acidity.', 'src': [NYW9]},
        'serving': {'na': 'no checked source gives a serving temperature for Cayuga White.', 'src': [NYW9, NYG9]},
        'history': {'text': 'Cornell University in New York bred it from the hybrids Seyval Blanc and Schuyler. The cross was made in 1945, and the grape was introduced in 1972.', 'src': [NYG9, VIVC9(2359, 'Cayuga White')]},
        'about': {'text': 'It ripens early, stands cold winters, resists disease and gives big crops. It makes fresh wines with a little sweetness, dry wines, oak-aged wines and sparkling wines, mostly on its own.', 'src': [NYW9]},
        'food': {'na': 'no checked source names dishes for Cayuga White.', 'src': [NYW9, NYG9]},
        'try': [
            {'id': 'us-finger-lakes', 'why': 'Its main wine area', 'src': [NYG9]},
            {'id': 'us-cayuga-lake', 'why': 'The smaller area around Cayuga Lake', 'src': [S5('https://newyorkwines.org/avas/', 'New York AVAs', 'New York Wine & Grape Foundation')]},
        ],
    },
    'traminette': {
        'grown_in': 'New York, above all the Finger Lakes; also Missouri',
        'say': {'text': 'Traminette', 'na': 'the wine boards of New York and Missouri give no pronunciation, and Wiktionary has no entry for it.', 'src': [MO9('traminette', 'Traminette'), NYW9]},
        'taste': {'text': 'Flowers and citrus, with tangy acidity and a touch of spice. Much like its parent Gewürztraminer.', 'src': [MO9('traminette', 'Traminette')]},
        'serving': {'text': '44–55 °F (7–13 °C).', 'src': [MO9('traminette', 'Traminette')]},
        'history': {'text': 'Bred at the University of Illinois in 1965 from Gewürztraminer and the French hybrid Joannes Seyve 23-416. It was released at Geneva, New York, in 1996.', 'src': [NYG9, VIVC9(14321, 'Traminette')]},
        'about': {'text': 'It buds late and ripens late, stands cold winters and resists disease. Its acidity is naturally high, so some wines keep a little sugar for balance. Styles run from dry to semi-sweet.', 'src': [NYG9, MO9('traminette', 'Traminette')]},
        'food': {'text': 'Grilled chicken, dishes with cream sauce, seafood or vegetable curry, Muenster cheese, and many Asian and Mexican dishes.', 'src': [MO9('traminette', 'Traminette')]},
        'try': [
            {'id': 'us-finger-lakes', 'why': 'Its main wine area', 'src': [NYG9]},
            {'id': 'fr-alsace', 'why': 'For its parent, Gewürztraminer', 'src': [VIVC9(14321, 'Traminette')]},
        ],
    },
    'cynthiana': {
        'also_called': 'Norton (its usual name today)',
        'grown_in': 'Missouri first of all, where it is the state grape',
        'say': {'text': 'Norton / Cynthiana', 'easy': 'nore-tuhn / sin-thee-ana', 'src': [MOP9]},
        'taste': {'text': 'Berries, ripe cherries and currants, with spice, vanilla and chocolate. Bold, full-bodied and dry.', 'src': [MO9('norton', 'Norton')]},
        'serving': {'text': '65 °F (18 °C), or cellar temperature.', 'src': [MO9('norton', 'Norton')]},
        'history': {'text': 'An American grape, found in 1835 near Richmond, Virginia, and linked with the name of D. N. Norton. Today it is the state grape of Missouri and that state’s premium red.', 'src': [MO9('norton', 'Norton'), VIVC9(3304, 'Cynthiana')]},
        'about': {'text': 'Norton and Cynthiana are one variety; the grape catalogue VIVC files it as Cynthiana. It descends from the wild American vine Vitis aestivalis with a European grape in its family. It is hardy and resists disease.', 'src': [VIVC9(3304, 'Cynthiana'), MO9('norton', 'Norton')]},
        'food': {'text': 'Lamb, venison, beef and smoked meats; Cheddar and blue cheese; barbecue and tomato sauces.', 'src': [MO9('norton', 'Norton')]},
        'try': [
            {'id': 'us-hermann', 'why': 'In Missouri, whose state grape it is', 'src': [MO9('norton', 'Norton')]},
            {'id': 'us-augusta', 'why': 'Also in Missouri', 'src': [MO9('norton', 'Norton')]},
        ],
    },
    'blanc-du-bois': {
        'grown_in': 'Texas, above all the south-east; also Florida and other warm southern States',
        'say': {'text': 'Blanc du Bois', 'na': 'the University of Florida and the Texas growers give no pronunciation.', 'src': [UFA9, TX9]},
        'taste': {'text': 'Fruity, with a strong, spicy scent. Usually a dry white.', 'src': [UFN9]},
        'serving': {'na': 'no checked source gives a serving temperature for Blanc du Bois.', 'src': [UFN9, TX9]},
        'history': {'text': 'John Mortensen of the University of Florida made the cross in 1968, and the grape was released in 1987. Lakeridge in Florida made the first wine. The name honours Emile Dubois, who made wine near Tallahassee in the late 1800s.', 'src': [UFA9, UFN9]},
        'about': {'text': 'It was bred to resist Pierce’s disease, which kills European vines in the warm, humid South. Its family includes native Florida grapes and European ones, Muscat among them. Its exact parents are not confirmed by DNA in the grape catalogue VIVC.', 'src': [UFA9, TX9, VIVC9(14458, 'Blanc du Bois')]},
        'food': {'na': 'no checked source names dishes for Blanc du Bois.', 'src': [UFN9, TX9]},
        'try': [
            {'id': 'us-texas-hill-country', 'why': 'The best-known wine area of Texas; most Blanc du Bois grows further south-east', 'src': [TX9]},
        ],
    },
    'chambourcin': {
        'grown_in': 'Eastern and central United States, such as Missouri (about 196 acres, 79 ha); also Australia',
        'say': {'text': 'Chambourcin', 'easy': 'sham-bor-san', 'src': [MOP9]},
        'taste': {'text': 'Dark cherry and plum, earthy and a little spicy. Medium-bodied, with soft tannins.', 'src': [MO9('Chambourcin', 'Chambourcin'), TX9]},
        'serving': {'text': '65 °F (18 °C), or cellar temperature.', 'src': [MO9('Chambourcin', 'Chambourcin')]},
        'history': {'text': 'A French hybrid from the breeder Joannès Seyve. It is now easier to find in the United States and Australia than in France.', 'src': [VIVC9(2436, 'Chambourcin'), TX9]},
        'about': {'text': 'Its juice is red, not clear as with most black grapes, so the wine is very dark; winemakers also use it to deepen blends. It resists fungal disease well and is a parent of the German grape Regent.', 'src': [NYG9, MO9('Chambourcin', 'Chambourcin')]},
        'food': {'text': 'Pork loin, burgers, short ribs, mushrooms, Brie and Camembert.', 'src': [MO9('Chambourcin', 'Chambourcin')]},
        'try': [
            {'id': 'us-hermann', 'why': 'In Missouri, where Chambourcin is a leading red', 'src': [MO9('Chambourcin', 'Chambourcin')]},
            {'id': 'us-augusta', 'why': 'Also in Missouri', 'src': [MO9('Chambourcin', 'Chambourcin')]},
        ],
    },
    'seyval-blanc': {
        'also_called': 'Seyval',
        'grown_in': 'New York (Finger Lakes and Hudson Valley) and Missouri (about 42 acres, 17 ha)',
        'say': {'text': 'Seyval Blanc', 'easy': 'say-vahl-blahnc', 'src': [MOP9]},
        'taste': {'text': 'Apple, pear, citrus and melon, with a fresh, herbal side. Medium-bodied, clean and crisp.', 'src': [MO9('seyval-blanc', 'Seyval Blanc'), NYG9]},
        'serving': {'text': '38–45 °F (3–7 °C).', 'src': [MO9('seyval-blanc', 'Seyval Blanc')]},
        'history': {'text': 'A French hybrid by the breeder Bertille Seyve-Villard. It became one of the grapes that made wine possible in the cold parts of North America, and it is a parent of Cayuga White.', 'src': [VIVC9(11558, 'Seyval Blanc'), NYG9]},
        'about': {'text': 'Styles run from dry to semi-dry. The New York growers compare it with Sancerre; fermented in barrel, it takes on oak and more depth.', 'src': [NYG9, MO9('seyval-blanc', 'Seyval Blanc')]},
        'food': {'text': 'Grilled chicken and fish, green vegetables, sushi, white cheeses, and pasta in a cream sauce.', 'src': [MO9('seyval-blanc', 'Seyval Blanc')]},
        'try': [
            {'id': 'us-hudson-river-region', 'why': 'One of its main homes in New York', 'src': [NYG9]},
            {'id': 'us-finger-lakes', 'why': 'Its other New York home', 'src': [NYG9]},
        ],
    },
})

# ---- Batch 10 (Southern Hemisphere), 22 Dec 2026 ----
WOC10 = S5('https://www.winesofchile.org/winegrowing-regions/', 'Winegrowing Regions', 'Wines of Chile')
WOCF10 = S5('https://www.winesofchile.org/chilean-wine-and-mediterranean-diet-an-encounter-of-flavors-for-a-healthy-lifestyle/', 'Chilean wine and Mediterranean diet', 'Wines of Chile')
MCC10 = S5('https://www.marcachile.cl/en/carmenere-un-vino-chileno-unico/', 'Carménère: a unique Chilean wine', 'Marca Chile (Fundación Imagen de Chile)')
MCT10 = S5('https://www.marcachile.cl/en/tipos-de-vino-en-chile/', 'Types of wine in Chile', 'Marca Chile (Fundación Imagen de Chile)')
INDAP10 = S5('https://www.indap.gob.cl/noticias/la-travesia-del-pipeno-invita-hacer-un-salud-con-el-mas-tradicional-de-los-vinos-chilenos', 'La Travesía del Pipeño (in Spanish)', 'INDAP, Chilean Ministry of Agriculture')
WOFA10 = lambda path, title: S5(f'https://blog.winesofargentina.com/{path}/', title, 'Wines of Argentina')
NORP10 = S5('https://api.winesofargentina.org/uploads/web/regiones/norte/pdf/pdf-viejos/-NORTH-REGION-ENG.pdf', 'North Region (INV figures, end of 2021)', 'Wines of Argentina')
VAR10 = S5('https://winesofargentina.org/assets/pdf/en/varieties.pdf', 'Argentine grape varieties (INV figures, end of 2024)', 'Wines of Argentina')
TOR10 = WOFA10('news/torrontes-argentinas-iconic-white-grape', 'Torrontés: Argentina’s iconic white grape')
TOP10 = WOFA10('destacadas/plates-with-torrontes', 'Torrontés on the plate')
EMP10 = WOFA10('news/lifestyle-news-2/the-dna-of-the-argentine-table-empanadas-paired-with-wine', 'Empanadas paired with wine')

G.update({
    'carmenere': {
        'grown_in': 'Chile, above all Colchagua (about 3,657 ha) and Maule (2,201 ha)',
        'say': {'text': 'Carménère', 'na': 'the Chilean wine bodies give no pronunciation, and Wiktionary shows none.', 'src': [WOC10, S5('https://en.wiktionary.org/wiki/carm%C3%A9n%C3%A8re', '“carménère” entry', 'Wiktionary (CC BY-SA 4.0)', 'reliable')]},
        'taste': {'text': 'Red fruit, damp earth and spices, sometimes a green, paprika-like note. Deep red, with softer tannins than Cabernet Sauvignon.', 'src': [WOC10, MCC10, MCT10]},
        'serving': {'na': 'the checked Chilean pages give no serving temperature for Carménère. One advises drinking it young.', 'src': [MCT10, WOC10]},
        'history': {'text': 'An old grape of Bordeaux. Phylloxera, a vine pest, struck France in the 1860s, and growers there gave it up; it was thought lost. Vines sent to Chile before that lived on, mistaken for Merlot, until the French vine expert Jean-Michel Boursiquot recognised them in 1994.', 'src': [MCC10, MCT10]},
        'about': {'text': 'It is now the grape that Chile is known for. It ripens late and needs many hours of sun. Picked too early, it tastes green. DNA tests of its parents do not agree, so VIVC names none.', 'src': [MCC10, VIVC9(2109, 'Carménère')]},
        'food': {'text': 'Grilled salmon, and Chilean dishes with spices.', 'src': [WOCF10, WOC10]},
        'try': [
            {'id': 'cl-valle-de-colchagua', 'why': 'The Chilean valley with the most Carménère', 'src': [WOC10]},
            {'id': 'cl-valle-del-cachapoal', 'why': 'Spicy Carménère with soft tannins', 'src': [WOCF10]},
        ],
    },
    'listan-prieto': {
        'also_called': 'Listán Prieto (Spain), Criolla Chica (Argentina), Mission (California)',
        'grown_in': 'Southern Chile, above all Maule (about 5,991 ha) and Itata (3,877 ha)',
        'say': {'text': 'País', 'ipa': '/paˈis/', 'easy': 'pah-EES', 'src': [S5('https://en.wiktionary.org/wiki/pa%C3%ADs', '“país” (Spanish), pronunciation', 'Wiktionary (CC BY-SA 4.0)', 'reliable')]},
        'taste': {'na': 'the checked official pages describe its history and vineyards but not its taste.', 'src': [WOC10, INDAP10]},
        'serving': {'na': 'no checked source gives a serving temperature for País.', 'src': [WOC10, INDAP10]},
        'history': {'text': 'It came to Chile with the Spanish missions in the 16th century: the missionaries needed a wine for mass that would keep all year. It comes from Spain, where it is called Listán Prieto. With Muscat of Alexandria it is one of the parents of Torrontés Riojano.', 'src': [WOC10, VIVC9(6860, 'Listán Prieto'), VIVC9(15162, 'Torrontés Riojano')]},
        'about': {'text': 'A hardy grape that copes with a harsh, dry climate; some vineyards are more than 200 years old. In the Itata Valley it makes pipeño, Chile’s country wine, named after the wooden “pipas” that once carried it.', 'src': [WOC10, INDAP10]},
        'food': {'na': 'no checked source names dishes for País.', 'src': [WOC10, INDAP10]},
        'try': [
            {'id': 'cl-valle-del-itata', 'why': 'Its traditional home in southern Chile', 'src': [WOC10]},
        ],
    },
    'torrontes-riojano': {
        'also_called': 'Torrontés',
        'grown_in': 'Argentina: Mendoza (about 3,207 ha), La Rioja (1,680 ha) and Salta (842 ha)',
        'say': {'text': 'Torrontés', 'na': 'Wines of Argentina gives no pronunciation; the accent mark shows that the stress is on “-tés”.', 'src': [TOR10]},
        'taste': {'text': 'Strong scents of rose, jasmine and geranium, with stone fruit and citrus. It smells sweet but is usually dry, with fresh acidity.', 'src': [VAR10, TOR10, TOP10]},
        'serving': {'na': 'the pages that could be checked give no serving temperature for Torrontés.', 'src': [VAR10, TOR10]},
        'history': {'text': 'A natural cross, born in Argentina, between Muscat of Alexandria and Criolla Chica, the grape that Chile calls País. The Spanish had brought Criolla Chica in the 16th century.', 'src': [TOR10, TOP10, VIVC9(15162, 'Torrontés Riojano')]},
        'about': {'text': 'It is Argentina’s most planted white grape and the emblem of Salta. Better vineyards and winemaking since the 1980s have made the wines fresher and less bitter. Two related grapes, Torrontés Sanjuanino and Torrontés Mendocino, are also grown.', 'src': [TOR10, NORP10, VAR10]},
        'food': {'text': 'Fish and seafood, empanadas from Tucumán, and spicy Thai, Indian, Chinese or Vietnamese dishes.', 'src': [VAR10, EMP10]},
        'try': [
            {'id': 'ar-salta', 'why': 'Its best-known home, high in the Andes', 'src': [NORP10]},
            {'id': 'ar-cafayate', 'why': 'The best-known wine town in Salta', 'src': [TOR10]},
        ],
    },
})

BON10 = WOFA10('destacadas/argentine-bonarda', 'Argentine Bonarda: the resilient variety')
BOQ10 = WOFA10('destacadas/bonarda-argentina-the-silent-queen', 'Bonarda Argentina, the silent queen')
PIN10 = lambda path, title: S5(f'https://pinotage.co.za/about/{path}/', title, 'Pinotage Association')
WOSV10 = lambda c: S5(f'https://www.wosa.co.za/The-Industry/Varieties-and-Styles/{c}-Wine-Varieties/', f'{c}-wine varieties', 'Wines of South Africa (WOSA)')

G.update({
    'corbeau': {
        'also_called': 'Bonarda or Argentine Bonarda (Argentina), Charbono (California), Douce Noire (Savoie)',
        'grown_in': 'Argentina (about 16,774 ha), four fifths of it in Mendoza; also San Juan',
        'say': {'text': 'Bonarda', 'ipa': '/boˈnaɾda/', 'easy': 'boh-NAR-dah', 'src': [WIKT5('bonarda')]},
        'taste': {'text': 'Raspberry, with a light touch of aniseed. Fruity and juicy, with good colour and gentle tannins.', 'src': [VAR10, BON10]},
        'serving': {'na': 'no checked source gives a serving temperature for Bonarda.', 'src': [VAR10, BON10]},
        'history': {'text': 'European immigrants took it to Argentina at the end of the 19th century. It was long thought to be the Bonarda of Piedmont. In 2009 it was shown to be Corbeau, a grape from Savoie in the French Alps. Argentina kept the name it knew: Argentine Bonarda.', 'src': [BON10, BOQ10]},
        'about': {'text': 'It is Argentina’s second most planted red after Malbec, and does well in hot places such as eastern Mendoza. Most wines are easy to drink; the best can age in barrels. It is not the same grape as Bonarda Piemontese in Italy.', 'src': [VAR10, BOQ10, BON10]},
        'food': {'na': 'no checked source names dishes for Bonarda.', 'src': [VAR10, BON10]},
        'try': [
            {'id': 'ar-mendoza', 'why': 'Four fifths of Argentina’s Bonarda grows here', 'src': [VAR10]},
        ],
    },
    'pinotage': {
        'grown_in': 'South Africa, such as Stellenbosch and Swartland',
        'say': {'text': 'Pinotage', 'ipa': '/ˈpɪnətɑːʒ/', 'easy': 'PIN-uh-tahzh', 'src': [WP5('Pinotage', 'Pinotage')]},
        'taste': {'text': 'Fruity and often easy to drink when young; more complex with age. Wines aged in oak can taste of chocolate.', 'src': [WOSV10('Red'), PIN10('health-and-food', 'Health and food')]},
        'serving': {'na': 'the checked pages of the Pinotage Association give no serving temperature.', 'src': [PIN10('health-and-food', 'Health and food')]},
        'history': {'text': 'Professor Abraham Perold of Stellenbosch crossed Pinot Noir with Cinsaut in 1924 and planted the seeds in 1925. Cinsaut was then called Hermitage in South Africa, hence the name. The seedlings were nearly lost. The first wine was made in 1941.', 'src': [PIN10('heritage', 'Heritage'), VIVC9(9286, 'Pinotage')]},
        'about': {'text': 'It is South Africa’s own grape: it joins the fine character of Pinot Noir with the reliability of Cinsaut. Styles run from medium-bodied and simple to full-bodied and oaky. A few vineyards exist elsewhere, for example in New Zealand and the United States.', 'src': [WOSV10('Red'), PIN10('health-and-food', 'Health and food'), PIN10('cultivation', 'Cultivation')]},
        'food': {'text': 'Lighter wines: fish, sushi, bean soup, bobotie (spiced minced meat) or curry. Fuller ones: venison, barbecued ribs or osso buco.', 'src': [PIN10('health-and-food', 'Health and food')]},
        'try': [
            {'id': 'za-stellenbosch', 'why': 'Where the grape was created', 'src': [PIN10('heritage', 'Heritage')]},
            {'id': 'za-swartland', 'why': 'Another district that grows it', 'src': [S5('https://www.wosa.co.za/The-Industry/Winegrowing-Areas/Winelands-of-South-Africa/', 'Winelands of South Africa', 'Wines of South Africa (WOSA)')]},
        ],
    },
    'muscat-of-alexandria': {
        'also_called': 'Hanepoot (South Africa), Moscatel de Alejandría (Spain, Chile, Argentina), Zibibbo (Sicily)',
        'grown_in': 'many warm countries, such as South Africa, Chile (Itata), Argentina (about 1,713 ha), Spain and southern Italy',
        'say': {'text': 'Alexandria', 'ipa': '/æləɡˈzændɹi.ə/', 'easy': 'al-ig-ZAN-dree-uh', 'src': [WIKT5('Alexandria')]},
        'taste': {'text': 'A strong scent of flowers and an intense taste of honey.', 'src': [WOSV10('White')]},
        'serving': {'na': 'no checked source gives a serving temperature for Muscat of Alexandria.', 'src': [WOSV10('White'), WOC10]},
        'history': {'text': 'DNA shows that it is a cross between Muscat Blanc à Petits Grains and Heptakilo, a Greek grape. Cuttings probably reached South Africa with Jan van Riebeeck in the 1650s.', 'src': [VIVC9(8241, 'Muscat of Alexandria'), WOSV10('White')]},
        'about': {'text': 'One of the most widely planted grapes in the world. It is used for sweet wines, dry wines, raisins and eating. With País it is a parent of Torrontés Riojano.', 'src': [WOSV10('White'), VIVC9(15162, 'Torrontés Riojano')]},
        'food': {'na': 'no checked source names dishes for Muscat of Alexandria.', 'src': [WOSV10('White'), WOC10]},
        'try': [
            {'id': 'cl-valle-del-itata', 'why': 'Old vineyards in southern Chile', 'src': [WOC10]},
            {'id': 'it-pantelleria', 'why': 'Zibibbo, its name on this Italian island', 'src': [VIVC9(8241, 'Muscat of Alexandria')]},
        ],
    },
})

FIA10 = lambda path, title: S5(f'https://consorziovinidirpinia.it/{path}/', title, 'Consorzio Tutela Vini d’Irpinia')
FIV10 = FIA10('vini/fiano-di-avellino-docg-vino', 'Fiano di Avellino DOCG (in Italian)')
FIF10 = FIA10('guide/abbinamenti-fiano-di-avellino-docg', 'Fiano di Avellino: food pairings (in Italian)')
SAR10 = S5('https://www.sardegnaturismo.it/en/vermentino-fragrance-sea-sun-and-wind', 'Vermentino, fragrance of the sea, sun and wind', 'Sardegna Turismo (Region of Sardinia)')
SAA10 = S5('https://www.sardegnaagricoltura.it/index.php?c=4402&s=45552&v=2&xsl=443', 'Vermentino (in Italian)', 'Sardegna Agricoltura (Region of Sardinia)')
ROE10 = lambda path, title: S5(f'https://www.consorziodelroero.it/blog/vino/{path}/', title, 'Consorzio Tutela Roero')
ARV10 = ROE10('scopri-roero-arneis-vino-bianco-docg-del-roero', 'Roero Arneis, the white wine of Roero (in Italian)')
ARG10 = ROE10('sicuro-conoscere-sul-vitigno-arneis', 'The Arneis grape (in Italian)')
HVW10 = S5('https://www.winecountry.com.au/wine/winestyles', 'Wine styles', 'Hunter Valley Wine & Tourism Association')

G.update({
    'fiano': {
        'grown_in': 'Campania in southern Italy, above all the hills of Avellino; also Australia, for example the Hunter Valley',
        'say': {'text': 'Fiano', 'na': 'the producers’ consortium gives no pronunciation, and Wiktionary shows none.', 'src': [FIV10]},
        'taste': {'text': 'White-fleshed fruit, yellow flowers and toasted hazelnut, with a mineral note. Fresh acidity and a nutty finish.', 'src': [FIV10]},
        'serving': {'text': '10–12 °C; 12–13 °C for a Riserva.', 'src': [FIF10]},
        'history': {'text': 'A native grape of southern Italy, tied to the hills of Irpinia, around Avellino, where Fiano di Avellino is now a wine of the top official level (DOCG). VIVC does not record its parents.', 'src': [FIV10, VIVC9(4124, 'Fiano')]},
        'about': {'text': 'Its thick skin and firm flesh suit many styles, from sparkling to oak-aged. It is one of the longest-lived Italian whites: 5 to 8 years for the basic wine, 10 to 15 or more for a Riserva, with notes of honey and beeswax.', 'src': [FIV10]},
        'food': {'text': 'Baked sea bass, grilled bream, spaghetti with clams, buffalo mozzarella and other fresh cheeses, and white meat.', 'src': [FIV10, FIF10]},
        'try': [
            {'id': 'it-fiano-di-avellino', 'why': 'Its best-known wine', 'src': [FIV10]},
            {'id': 'au-hunter-valley', 'why': 'A new home in Australia', 'src': [HVW10]},
        ],
    },
    'vermentino': {
        'also_called': 'Rolle (Provence), Pigato (Liguria), Favorita (Piedmont)',
        'grown_in': 'Sardinia above all (about 80% of Italy’s vines); also Liguria, Tuscany, Corsica and southern France',
        'say': {'text': 'Vermentino', 'na': 'the checked pages give no pronunciation, and Wiktionary shows none.', 'src': [SAR10]},
        'taste': {'text': 'Ripe white-fleshed fruit, broom flowers and herbs. Soft but fresh, with a mineral finish.', 'src': [SAA10]},
        'serving': {'text': 'Serve it cool, one or two years old. The checked pages give no temperature in degrees.', 'src': [SAR10]},
        'history': {'text': 'Its origin is uncertain. One theory is that the Greeks brought it from the Middle East to Marseille; from there it spread to Liguria, Tuscany and Corsica. It came to Sardinia from Corsica at the end of the 19th century.', 'src': [SAR10, SAA10]},
        'about': {'text': 'It thrives on poor granite soils in the wind, as in Gallura in the north-east of Sardinia. Vermentino di Gallura must have at least 95% of the grape, Vermentino di Sardegna at least 85%.', 'src': [SAR10, SAA10]},
        'food': {'text': 'Seafood starters, pasta or risotto with seafood, shellfish and roast fish; also cheese, white meat and mushrooms.', 'src': [SAR10]},
        'try': [
            {'id': 'it-vermentino-di-gallura', 'why': 'Its strictest and best-known wine', 'src': [SAR10]},
            {'id': 'it-vermentino-di-sardegna', 'why': 'The same grape from all over Sardinia', 'src': [SAR10]},
        ],
    },
    'arneis': {
        'grown_in': 'Roero, in Piedmont, north-west Italy',
        'say': {'text': 'Arneis', 'na': 'the Roero consortium gives no pronunciation, and Wiktionary has no entry for it.', 'src': [ARG10]},
        'taste': {'text': 'Flowers, sage, citrus and field fruit, sometimes tropical fruit. Dry and fresh, with a light bitter-almond finish.', 'src': [ARV10]},
        'serving': {'text': '8–10 °C.', 'src': [ARV10]},
        'history': {'text': 'The first written records date from around 1500. For centuries it made sweet wine or vermouth. It nearly died out after phylloxera, a vine pest. In the 1970s growers replanted it and began to make the dry wine known today.', 'src': [ARG10]},
        'about': {'text': 'In local speech “arneis” is an outgoing, rather rebellious person. The grape grows on the lower, warm, sandy hills and ripens in the second half of September. Alcohol is usually 12.5 to 14%.', 'src': [ARV10, ARG10]},
        'food': {'text': 'Simple fish dishes, vegetable or grain soups, and ravioli with ricotta and spinach. Also good before a meal.', 'src': [ARV10]},
        'try': [
            {'id': 'it-roero', 'why': 'Its home, where the wine is called Roero Arneis', 'src': [ARV10]},
        ],
    },
})

# ---- Batch 11 (2026-12-22) ----
from batch11_spain_italy import CA_PC, MO_PC
CAG11 = S5('https://www.cava.wine/en/origin-cava/authorised-grape-varieties/', 'Authorised grape varieties', 'Consejo Regulador DOP Cava')
MOV11 = S5('https://www.domontsant.com/vinyes-vins/', 'Vinyes i vins (in Catalan)', 'Consell Regulador DO Montsant')
PEN11 = S5('https://dopenedes.cat/en/dopenedes/', 'DO Penedès', 'Consell Regulador DO Penedès')
ICE11 = lambda path, title: S5(f'https://www.foodswinesfromspain.com/en/{path}', title, 'Foods and Wines from Spain (ICEX)')
TWELVE11 = ICE11('wine/articles/2025/twelve-grapes-for-2026--spanish-wine-spiration-for-the-holidays-', 'Twelve grapes for 2026')
WHITES11 = ICE11('wine/articles/2017/august/spanish-white-wine-grapes', 'Spanish white wine grapes')
CHEESE11 = ICE11('food/articles/2022/april/host-a-spanish-wine-and-cheese-party', 'Host a Spanish wine and cheese party')
TAULA11 = S5('https://incavi.gencat.cat/content/dam/incavi/home/coneix-el-vi-catal%C3%A0/llibres-divulgatius/a-taula-vins-catalans.pdf', 'A taula! Vins catalans, guide for restaurants (in Catalan)', 'Institut Català de la Vinya i el Vi')
COI11 = S5('https://incavi.gencat.cat/ca/coneix-el-vi-catala/denominacions-dorigen-catalanes/do-conca-de-barbera', 'DO Conca de Barberà (in Catalan)', 'Institut Català de la Vinya i el Vi')
G.update({
'xarello': {
    'also_called': 'Pansa Blanca, Pansal, Cartoixà (Catalonia)',
    'grown_in': 'Catalonia in north-east Spain, above all Penedès; the second most planted Cava grape',
    'say': {'text': 'Xarel·lo', 'ipa': '[ʃəˈɾɛl.lu] (Catalan)', 'easy': 'shuh-REL-loo', 'src': [WIKT5('xarel·lo')]},
    'taste': {'text': 'Fruity, fresh and silky when young, with good acidity and a light bitter note. Wines from old vines are fuller, with earthy and herbal notes.', 'src': [PEN11, CA_PC, TWELVE11]},
    'serving': {'text': 'Young white wine: 6–8 °C. White wine aged in oak: 10–13 °C (the Catalan wine institute’s general guide).', 'src': [TAULA11]},
    'food': {'text': 'Aged Manchego cheese with quince jelly.', 'src': [TWELVE11]},
    'food_tags': ['cheese'],
    'history': {'text': 'It comes from the Penedès area. The first written record is from Sitges, in 1785. With Macabeo and Parellada it makes the classic blend for Cava. DNA shows that its parents are Hebén and Brustiano Faux, the same as those of Macabeo.', 'src': [CAG11, VIVC9(13270, 'Xarello'), VIVC9(13127, 'Viura')]},
    'about': {'text': 'Medium-sized, loose bunches with thin skins. It gives structure and body to a blend.', 'src': [CAG11]},
    'try': [{'id': 'es-penedes', 'why': 'Its home, for still and sparkling wine', 'src': [PEN11]}, {'id': 'es-cava', 'why': 'It gives Cava structure and body', 'src': [CAG11]}],
},
'viura': {
    'also_called': 'Viura (Rioja), Macabeu (Catalonia)',
    'grown_in': 'Catalonia, Rioja and Rueda, in Spain; also in southern France',
    'say': {'text': 'Macabeo', 'ipa': '/makaˈbeo/ (Spanish)', 'easy': 'mah-kah-BEH-oh', 'src': [WIKT5('macabeo')]},
    'taste': {'text': 'Flowers, apple and other white fruit, and citrus. Light, fresh and balanced; richer and fuller when aged.', 'src': [MOV11, CAG11, CHEESE11]},
    'serving': {'text': 'Young white wine: 6–8 °C. White wine aged in oak: 10–13 °C (the Catalan wine institute’s general guide).', 'src': [TAULA11]},
    'food': {'text': 'Many kinds of cheese, such as Los Cameros, a Rioja cheese made from three milks.', 'src': [CHEESE11]},
    'food_tags': ['cheese'],
    'history': {'text': 'It is thought to come from Vilafranca, in the Penedès area, and was first mentioned in 1617. DNA shows that its parents are Hebén and Brustiano Faux. It is now the most planted grape for Cava.', 'src': [CAG11, VIVC9(13127, 'Viura')]},
    'about': {'text': 'Large, compact bunches and thin skins. It gives a big crop and ripens late. The wine does not oxidise easily, so it can be fermented and aged in oak.', 'src': [CAG11, WHITES11]},
    'try': [{'id': 'es-cava', 'why': 'The most planted of its three classic grapes', 'src': [CAG11]}, {'id': 'es-rioja', 'why': 'White Rioja, where it is called Viura', 'src': [WHITES11]}, {'id': 'es-montsant', 'why': 'Dry whites, often blended with white Garnacha', 'src': [MOV11]}],
},
'parellada': {
    'grown_in': 'Catalonia in north-east Spain, above all the higher parts of Penedès; also Conca de Barberà',
    'say': {'text': 'Parellada', 'na': 'the Cava council gives no pronunciation, and Wiktionary has no entry for it.', 'src': [CAG11]},
    'taste': {'text': 'Light flowers and fruit. Fine and smooth, with a light body and moderate acidity.', 'src': [CA_PC, CAG11]},
    'serving': {'text': 'Young white wine: 6–8 °C. White wine aged in oak: 10–13 °C (the Catalan wine institute’s general guide).', 'src': [TAULA11]},
    'food': {'na': 'the checked wine bodies name no dishes for Parellada alone.', 'src': [CAG11, WHITES11]},
    'history': {'text': 'It was grown in Spain as early as the 14th century. DNA shows that Hebén, an old Spanish grape, is one of its parents. It is the third grape of the classic Cava blend, and makes it finer and fresher.', 'src': [CAG11, VIVC9(8938, 'Parellada')]},
    'about': {'text': 'Large bunches and thick skins. The buds open early and the grapes ripen late. It does well on high ground.', 'src': [CAG11]},
    'try': [{'id': 'es-cava', 'why': 'It gives the blend softness', 'src': [CAG11]}, {'id': 'es-conca-de-barbera', 'why': 'One of its main white grapes', 'src': [COI11]}],
},
})

from batch11_spain_italy import CO_PC, CO_I, GE_PC, GE_M, VA_PC
CHILL11 = ICE11('wine/news/2026/September/popular-chilled-spanish-red-wines-to-try', 'Popular chilled Spanish red wines')
TRE11 = S5('https://www.doconcadebarbera.com/el-trepat/?lang=es', 'El Trepat (in Spanish)', 'Consejo Regulador DO Conca de Barberà')
TXA11 = ICE11('wine/articles/2024/february/txakoli--poised-to-take-its-place-amongst-the-world-s-signature-', 'Txakoli: Poised to Take its Place')
TXF11 = ICE11('wine/articles/2020/september/txakoli-spains-not-so-secret-weapon-for-food-wine-pairing', 'Txakoli and food')
MVG11 = lambda path, title: S5(f'https://museovinogalicia.xunta.gal/en/o-vino/uvas-e-vinos-de-galicia/{path}', title, 'Museo do Viño de Galicia (Xunta de Galicia)')
G.update({
'trepat': {
    'grown_in': 'Conca de Barberà in Catalonia, north-east Spain; almost nowhere else',
    'say': {'text': 'Trepat', 'ipa': '[tɾəˈpat] (Catalan)', 'easy': 'truh-PAHT', 'src': [WIKT5('trepat')]},
    'taste': {'text': 'Red berries, spice and herbs. Light and fresh, with lively acidity and moderate alcohol. As a rosé: light and fruity.', 'src': [CO_I, TRE11, CHILL11]},
    'serving': {'text': 'Around 14 °C for young red Trepat: half an hour in the fridge. Rosé: 6–8 °C.', 'src': [CHILL11, TAULA11]},
    'food': {'text': 'Mixed paella, or cold pickled skewers, with a lightly chilled red.', 'src': [CHILL11]},
    'food_tags': ['seafood'],
    'history': {'text': 'It was already recorded in Catalonia in 1871. After the vine pest phylloxera, it was replanted mainly in Conca de Barberà and vanished from the areas nearby. For a long time it made mostly rosé and pink Cava. The first red came in 1987, and reds have grown since 2004. DNA shows that Hebén, an old Spanish grape, is one of its parents.', 'src': [CO_PC, TRE11, VIVC9(12633, 'Trepat')]},
    'about': {'text': 'A strong vine with large, compact bunches. The buds open early, so spring frost can harm it, and the grapes ripen late. It likes cool soils and does not like drought.', 'src': [TRE11]},
    'try': [{'id': 'es-conca-de-barbera', 'why': 'Its home, for red and rosé', 'src': [CO_I]}, {'id': 'es-cava', 'why': 'It makes light, crisp pink Cava', 'src': [CAG11]}],
},
'courbu-blanc': {
    'also_called': 'Ondarrabi Zuri (Basque Country), Courbu Blanc (south-west France)',
    'grown_in': 'The Basque Country in northern Spain; also in south-west France',
    'say': {'text': 'Hondarrabi Zuri', 'na': 'the wine council gives no pronunciation, and Wiktionary has no entry for this name.', 'src': [GE_M]},
    'taste': {'text': 'Lemon, lime and green fruit, white flowers and a touch of sea salt. Very fresh, with lively acidity.', 'src': [TXA11, GE_PC]},
    'serving': {'text': '6–10 °C for Txakoli from Getaria.', 'src': [GE_M]},
    'food': {'text': 'Oysters, clams, grilled prawns and other fish and shellfish; light tapas.', 'src': [TXF11]},
    'food_tags': ['seafood'],
    'history': {'text': 'This is the white grape of Txakoli. It survived the 20th century on a few hectares of Basque coast. The name covers more than one variety: DNA tests on Basque vines found Courbu Blanc, Crouchen and Noah. This atlas follows the international vine catalogue, which lists the name under Courbu Blanc. Its parents are not known there.', 'src': [TXA11, GE_PC, VIVC9(3211, 'Courbu Blanc')]},
    'about': {'text': 'A very vigorous vine that needs long pruning. On the wet coast it is trained high on pergolas, so that air reaches the bunches.', 'src': [GE_PC]},
    'try': [{'id': 'es-getariako-txakolina', 'why': 'The classic Txakoli, by the sea', 'src': [GE_M]}, {'id': 'es-bizkaiko-txakolina', 'why': 'Txakoli in more varied styles, some aged on the lees', 'src': [TXA11]}],
},
'borracal': {
    'also_called': 'Caíño, Tinta Femia (Galicia), Borraçal (Portugal)',
    'grown_in': 'Galicia in north-west Spain and the north of Portugal',
    'say': {'text': 'Caíño Tinto', 'na': 'the checked pages give no pronunciation, and Wiktionary has no entry for this name.', 'src': [MVG11('caino-tinto', 'Caíño tinto')]},
    'taste': {'text': 'Young wines: strong scents of fruit and flowers, and fresh. Aged wines: cherry red, full-bodied, with ripe red berries.', 'src': [MVG11('caino-tinto', 'Caíño tinto')]},
    'serving': {'na': 'no checked wine body gives a temperature for Caíño Tinto.', 'src': [MVG11('caino-tinto', 'Caíño tinto')]},
    'food': {'na': 'no checked source names dishes for Caíño Tinto.', 'src': [MVG11('caino-tinto', 'Caíño tinto')]},
    'history': {'text': 'The wine museum of Galicia calls it native to Galicia; the international vine catalogue gives Portugal as its origin. It is usually blended with grapes that have more structure. Do not confuse it with Caíño Blanco, a different, white grape.', 'src': [MVG11('caino-tinto', 'Caíño tinto'), VIVC9(1564, 'Borraçal'), MVG11('caino-branco', 'Caíño branco')]},
    'about': {'text': 'The buds open early, so frost can harm it, and the grapes need a long season to ripen. It is sensitive to rot and mildew. The berries are round and blue-black.', 'src': [MVG11('caino-tinto', 'Caíño tinto')]},
    'try': [{'id': 'es-valdeorras', 'why': 'One of the preferred red grapes of its rule book', 'src': [VA_PC]}],
},
})

from batch11_spain_italy import MF_PC, MF_D, SG_D, SG_PC, CV_PC, VT_PC, GA_PC, GA_D, GA_D2, GA_T, GA_LINK
UMT11 = S5('https://www.umbriatourism.it/en/-/vini-doc-e-docg-montefalco-sagrantino-en', 'Montefalco Sagrantino', 'Umbriatourism, Regione Umbria')
ITS11 = S5('https://www.italia.it/en/umbria/things-to-do/enotour-umbria', 'Enotour in Umbria', 'Italia.it, Ministero del Turismo')
P3A11 = S5('https://biodiversita.umbria.parco3a.org/wp-content/uploads/2020/04/Scheda-Iscrizione-Registro-Regionale-vite-Sagrantino.pdf', 'Regional register sheet: Sagrantino (in Italian)', '3A-Parco Tecnologico Agroalimentare dell’Umbria')
TERRA11 = S5('https://terra.regione.sicilia.it/cerasuolo-di-vittoria-docg-il-rosso-non-rosso-a-slow-wine-fair-2026/', 'Cerasuolo di Vittoria DOCG: il “rosso non rosso” (in Italian)', 'Terrà, Regione Siciliana')
LMR11 = S5('https://www.visitlmr.it/en/vini/gavi-o-cortese-di-gavi-docg', 'Gavi o Cortese di Gavi DOCG', 'Ente Turismo Langhe Monferrato Roero')
G.update({
'sagrantino': {
    'grown_in': 'Umbria in central Italy, almost only around the town of Montefalco',
    'say': {'text': 'Sagrantino', 'na': 'the checked pages give no pronunciation, and Wiktionary has no entry for this name.', 'src': [UMT11]},
    'taste': {'text': 'Blackberry and other dark fruit, then chocolate, black pepper, liquorice and a hint of eucalyptus. Very strong tannins, pleasant acidity and a long finish.', 'src': [SG_PC, ITS11]},
    'serving': {'text': 'Dry: 18 °C. Sweet Passito: 12 °C.', 'src': [SG_D]},
    'food': {'text': 'Dry: aged cheese, steak, braised and stewed meat, game. Sweet Passito: aged cheese, biscuits, pies, dark chocolate.', 'src': [SG_D]},
    'food_tags': ['red meat', 'game', 'cheese'],
    'history': {'text': 'The first record of the grape at Montefalco dates from 1549. The name may come from the Latin word for “sacred”: for centuries it made a sweet wine for religious feasts. A dry version was shown in 1925, but it spread only from the 1970s. The wine became a DOCG in 1992. The grape’s parents are not known in the international vine catalogue.', 'src': [SG_PC, UMT11, VIVC9(10457, 'Sagrantino')]},
    'about': {'text': 'Small, compact bunches that ripen late. In tests from 2002 to 2004, its wines had more than twice the tannin of Sangiovese grown for comparison. The bunches are easily harmed by mildew.', 'src': [P3A11]},
    'try': [{'id': 'it-montefalco-sagrantino', 'why': 'Sagrantino alone, dry or sweet', 'src': [SG_PC]}, {'id': 'it-montefalco', 'why': 'Blended with Sangiovese', 'src': [MF_PC]}],
},
'frappato-di-vittoria': {
    'grown_in': 'South-east Sicily, around the town of Vittoria',
    'say': {'text': 'Frappato', 'na': 'the checked pages give no pronunciation, and Wiktionary shows none for this name.', 'src': [WIKT5('frappato')]},
    'taste': {'text': 'Strong scent of fruit and flowers. Dry, with moderate tannins.', 'src': [VT_PC, TERRA11]},
    'serving': {'na': 'no checked official source gives a temperature for Frappato.', 'src': [VT_PC, TERRA11]},
    'food': {'na': 'no checked official source names dishes for Frappato.', 'src': [VT_PC, TERRA11]},
    'history': {'text': 'Travellers described the grape around Vittoria in 1808 and 1812, together with Nero d’Avola. The two are still blended in Cerasuolo di Vittoria. DNA shows that Sangiovese is one of its parents.', 'src': [CV_PC, VIVC9(4225, 'Frappato')]},
    'about': {'text': 'In Cerasuolo it brings the floral scent, while Nero d’Avola brings the structure. Vines grow on red earth over chalky rock, in a hot, dry climate.', 'src': [TERRA11, CV_PC]},
    'try': [{'id': 'it-cerasuolo-di-vittoria', 'why': '30–50% Frappato, with Nero d’Avola', 'src': [CV_PC]}, {'id': 'it-vittoria', 'why': 'Frappato under its own name', 'src': [VT_PC]}],
},
'cortese': {
    'grown_in': 'Piedmont in north-west Italy, above all around Gavi',
    'say': {'text': 'Cortese', 'ipa': '/korˈte.ze/', 'easy': 'kor-TEH-zeh', 'src': [WIKT5('cortese')]},
    'taste': {'text': 'As Gavi: fresh fruit, white flowers, citrus and bitter almond. Dry, delicate and fresh.', 'src': [GA_D]},
    'serving': {'text': 'Still Gavi: 12 °C. Lightly sparkling Gavi: 6–8 °C.', 'src': [LMR11]},
    'food': {'text': 'Fish, white meat and vegetables; also thin egg pasta (tajarin) with truffles.', 'src': [LMR11, GA_D2]},
    'food_tags': ['seafood', 'poultry'],
    'history': {'text': 'Vineyards planted only with Cortese are mentioned near Gavi in 1659. In 1798 a count from Turin described the grape under its dialect name, Corteis. Its parents are not known in the international vine catalogue.', 'src': [GA_T, GA_LINK, VIVC9(2856, 'Cortese')]},
    'about': {'text': 'A white grape with fairly long bunches and rather large berries, which turn yellow when ripe. The description of 1798 already says that it gives good, plentiful wine that keeps.', 'src': [GA_LINK]},
    'try': [{'id': 'it-gavi', 'why': 'The best-known Cortese, made from this grape alone', 'src': [GA_PC]}],
},
})

# ---- Batch 12: Georgia, Lebanon, Hungary, Romania, Croatia ----
from batch12_east import KA_PC, AT_PC, GE_R, GE_Q
VWH12 = S5('https://wine.gov.ge/En/VarietyWhite', 'White grape varieties', 'National Wine Agency of Georgia')
VRE12 = S5('https://wine.gov.ge/En/VarietyRed', 'Red grape varieties', 'National Wine Agency of Georgia')
WGUK12 = lambda path, title: S5(f'https://www.winesgeorgia.uk/{path}', title, 'Wines of Georgia (UK office)')
STY12 = WGUK12('wine-styles', 'Wine styles')
AMB12 = WGUK12('blog-summary/what-is-amber-wine-supposed-to-taste-like', 'What is amber wine supposed to taste like?')
GTR12 = lambda path, title: S5(f'https://georgia.travel/{path}', title, 'Georgian National Tourism Administration')
G.update({
'saperavi': {
    'grown_in': 'Georgia, above all Kakheti in the east',
    'say': {'text': 'Saperavi', 'na': 'the checked pages give no pronunciation, and Wiktionary shows none for this name.', 'src': [WIKT5('Saperavi')]},
    'taste': {'text': 'Blackberry, plum and cherry, with liquorice, tobacco, chocolate and spice. Very dark, full and tannic, with plenty of acidity.', 'src': [VRE12, GTR12('saperavi', 'Saperavi')]},
    'serving': {'text': 'Semi-sweet Saperavi is served lightly chilled in Georgia. No checked source gives a temperature for the dry wine.', 'src': [STY12]},
    'food': {'text': 'Dry: meat grilled on skewers (mtsvadi), steak, aged cheese. Semi-sweet: spiced and grilled meat, mature cheese.', 'src': [GTR12('saperavi', 'Saperavi'), STY12]},
    'food_tags': ['red meat', 'cheese'],
    'history': {'text': 'The name means “something to colour with”. It is a very old grape, and more than a dozen forms of it have been described. It is the most planted red grape in Georgia. Its parents are not known in the international vine catalogue.', 'src': [VRE12, VIVC9(10708, 'Saperavi')]},
    'about': {'text': 'Both the skin and the juice of this grape are red. Cooler places give red berries and elegance; warmer ones give black fruit, meaty notes and more alcohol. It stands up well to cold.', 'src': [VRE12, GTR12('saperavi', 'Saperavi')]},
    'try': [{'id': 'ge-mukuzani', 'why': 'Dry, ripe and intense', 'src': [VRE12]}, {'id': 'ge-kindzmarauli', 'why': 'Semi-sweet, with fresh acidity', 'src': [VRE12]}],
},
'rkatsiteli': {
    'grown_in': 'Georgia, above all Kakheti; also Kartli',
    'say': {'text': 'Rkatsiteli', 'ipa': '/ɹəˌkɑː.tsɪˈtɛ.li/ (English)', 'easy': 'ruh-kah-tsi-TEH-lee', 'src': [WIKT5('Rkatsiteli')]},
    'taste': {'text': 'Fresh style: light flowers, citrus, quince and apple. Amber style: honey, dried orange peel, spice and apricot, with some tannin and crisp acidity.', 'src': [VWH12]},
    'serving': {'text': 'Lighter amber wines: about 10–12 °C; fuller ones a little warmer. No checked source gives a temperature for the fresh style.', 'src': [AMB12]},
    'food': {'text': 'Georgian cheese, above all sheep’s cheese, cheese bread (khachapuri), corn bread and salads. Amber wine also with roast chicken and mushrooms.', 'src': [GTR12('rkatsiteli', 'Rkatsiteli'), AMB12]},
    'food_tags': ['cheese', 'poultry'],
    'history': {'text': 'The name means “red stem”. It comes from Kakheti, but nobody knows when. It is the leading white grape of Georgia, with 43% of all vineyards. DNA links it to a parent grape that has not been found.', 'src': [VWH12, VIVC9(10116, 'Rkatsiteli')]},
    'about': {'text': 'Growers like it because it does well in many places. The grapes become very sweet but keep their acidity. It ripens late, in early October, and survives most winter frosts.', 'src': [VWH12]},
    'try': [{'id': 'ge-tsinandali', 'why': 'Rkatsiteli softened with a little Mtsvane', 'src': [VWH12]}, {'id': 'ge-kakheti-kakhuri', 'why': 'White and amber wines from its home', 'src': [KA_PC]}],
},
'chinuri': {
    'grown_in': 'Kartli in the centre of Georgia; a little in Kakheti',
    'say': {'text': 'Chinuri', 'na': 'the checked pages give no pronunciation, and Wiktionary has no entry for this name.', 'src': [VWH12]},
    'taste': {'text': 'White peach, pear, quince, mint and cut grass. Light to medium body with crisp acidity. Made with its skins, it gains dried pear and apricot, and some tannin.', 'src': [VWH12, GTR12('chinuri-the-hallmark-of-kartli', 'Chinuri: the hallmark of Kartli')]},
    'serving': {'text': 'Well chilled, the tourist board says. No checked source gives a temperature in degrees.', 'src': [GTR12('chinuri-the-hallmark-of-kartli', 'Chinuri: the hallmark of Kartli')]},
    'food': {'text': 'Fish, salads and summer fruit, above all peaches.', 'src': [GTR12('chinuri-the-hallmark-of-kartli', 'Chinuri: the hallmark of Kartli')]},
    'food_tags': ['seafood'],
    'history': {'text': 'It comes from Kartli. The name may come from an old word for “excellent”. In 1889 a Chinuri wine from the Mukhrani estate won a gold medal in Paris. DNA shows that Mskhviltvala Tetri, another Georgian grape, is one of its parents.', 'src': [VWH12, GTR12('chinuri-the-hallmark-of-kartli', 'Chinuri: the hallmark of Kartli'), VIVC9(2576, 'Chinuri')]},
    'about': {'text': 'A vine that gives large crops, resists many vine diseases and suffers less from frost than many other Georgian grapes. It keeps its acidity well, which suits sparkling wine.', 'src': [VWH12]},
    'try': [{'id': 'ge-atenuri', 'why': 'The famous sparkling wine of Kartli', 'src': [AT_PC]}],
},
})

from batch12_east import TO_PC, EG_PC, EG_BK, VI_PC, BOR, TO_B, EG_B
FUR12, HAR12, KAD12 = BOR('furmint', 'Furmint'), BOR('harslevelu', 'Hárslevelű'), BOR('kadarka', 'Kadarka')
G.update({
'furmint': {
    'grown_in': 'Hungary, above all Tokaj; also Somló and the north shore of Lake Balaton',
    'say': {'text': 'Furmint', 'na': 'Wikipedia shows no pronunciation for this name, and no other checked page does.', 'src': [S5('https://en.wikipedia.org/wiki/Furmint', 'Furmint', 'Wikipedia', 'secondary')]},
    'taste': {'text': 'Quince, peach and apricot, with a fairly full body and high acidity. Sweet wines add the honey and dried fruit of noble rot.', 'src': [FUR12, TO_PC]},
    'serving': {'text': 'Light dry wines: 8–10 °C. Serious dry wines: 10–12 °C. Sweet late-harvest wines: 8–10 °C in a small glass.', 'src': [FUR12]},
    'food': {'text': 'Dry: creamy dishes, soups, poultry, game birds, fish and pork. Late harvest: fruit salad and light, fruity desserts.', 'src': [FUR12]},
    'food_tags': ['poultry', 'seafood'],
    'history': {'text': 'It most likely comes from Tokaj, where records name it in 1571 or 1623. DNA shows that one parent is Heunisch Weiss, also called Gouais Blanc. That makes it a relative of Riesling and Chardonnay.', 'src': [FUR12, VIVC9(4292, 'Furmint')]},
    'about': {'text': 'One grape for almost every style, from bone dry to the sweetest Eszencia. Its own scent is quiet, so dry wines show the place they come from. In Slovenia it is called Šipon.', 'src': [FUR12]},
    'try': [{'id': 'hu-tokaj', 'why': 'Dry wines and the great sweet aszú', 'src': [TO_PC]}, {'id': 'hu-somloi', 'why': 'Dry wine from an old volcano', 'src': [FUR12]}],
},
'harslevelue': {
    'grown_in': 'Hungary: Tokaj, Eger and Villány',
    'say': {'text': 'Hárslevelű', 'na': 'the checked pages give no pronunciation for this name.', 'src': [HAR12]},
    'taste': {'text': 'Linden blossom, honey, pear and apricot. Silky, with medium body and soft acidity.', 'src': [HAR12]},
    'serving': {'text': 'Dry wines: 8–10 °C in a tulip-shaped glass. Sweet wines: 6–8 °C in a small glass.', 'src': [HAR12]},
    'food': {'text': 'Dry: poultry, pork and veal, also with a creamy sauce. Sweet: fruit salad, rich cakes, honey cake.', 'src': [HAR12]},
    'food_tags': ['poultry'],
    'history': {'text': 'First named in the mid-1700s in Hungary. The name means “linden leaf”. DNA shows that it is a child of Furmint and an old grape called Tsimlyanskii Belyi.', 'src': [HAR12, VIVC9(5314, 'Hárslevelű')]},
    'about': {'text': 'More scented and softer than Furmint, so the two are often blended. It goes into dry wine as well as aszú. Hungary has about 1,630 hectares.', 'src': [HAR12]},
    'try': [{'id': 'hu-debroi-harslevelu', 'why': 'A protected wine made mostly from this grape', 'src': [HAR12]}, {'id': 'hu-tokaj', 'why': 'Dry and sweet, often with Furmint', 'src': [TO_PC]}],
},
'kadarka-kek': {
    'grown_in': 'Hungary: Szekszárd and Kunság; also Bulgaria, Romania and Serbia',
    'say': {'text': 'Kadarka', 'na': 'the checked pages give no pronunciation for this name.', 'src': [KAD12]},
    'taste': {'text': 'Cherry and red berries, fresh spice, paprika and gingerbread. Pale in colour, light to medium in body, with little tannin and bright acidity.', 'src': [KAD12]},
    'serving': {'text': '14–16 °C, in a glass with a wide bowl and a narrow rim.', 'src': [KAD12]},
    'food': {'text': 'Light roast meat, vegetable dishes, stews, goulash soup, spicy fish soup, pizza, duck and goose.', 'src': [KAD12]},
    'food_tags': ['poultry', 'game'],
    'history': {'text': 'Its exact origin is unknown, but it most likely comes from the Balkans. Serbs who fled the Ottomans probably brought it to Hungary. In the 19th century it was the most common grape there. Its parents are not known in the international vine catalogue.', 'src': [KAD12, VIVC9(5898, 'Kadarka')]},
    'about': {'text': 'People often compare it to Pinot Noir because it is pale and elegant. It is hard to grow. Most bottles are best within a year or two. In Bulgaria it is called Gamza.', 'src': [KAD12]},
    'try': [{'id': 'hu-szekszard', 'why': 'Its leading home, alone or in Bikavér', 'src': [KAD12]}, {'id': 'hu-eger', 'why': 'An old part of the red wines of Eger', 'src': [EG_PC]}],
},
})

from batch12_east import DM_PC, CO_PC, IS_PC, VIN_M
REV12 = lambda slug, title: S5(f'https://revino.ro/en/{slug}.html', title, 'Revino (Romanian wine guide)', 'secondary')
FNG12, FAL12 = REV12('feteasca-neagra-grape-wine-romania-a105', 'Fetească neagră'), REV12('feteasca-alba-grape-vine-wine-romania-a114', 'Fetească albă')
MIM12 = S5('https://castelmimi.md/en/wines/feteasca-neagra-governor/', 'Fetească neagră Governor', 'Castel Mimi (winery, Moldova)', 'secondary')
COT12 = S5('https://www.cotnari.ro/?p=5393', 'Cotnari range', 'Cotnari winery', 'secondary')
AGL12 = S5('https://wineparis.com/newfront/product/77574', 'Malvazija Istarska Festigia, on the stand of Vinistra – Wines of Istria', 'Agrolaguna, via Wine Paris', 'secondary')
DEC12 = S5('https://www.decanter.com/wine/croatia/the-life-and-soul-of-istrian-winemaking/', 'The life and soul of Istrian winemaking (sponsored by Vinistra)', 'Decanter', 'secondary')
G.update({
'feteasca-neagra': {
    'grown_in': 'Romania, in most wine areas, above all in the south and east; also Moldova',
    'say': {'text': 'Fetească neagră', 'ipa': '[feˈte̯askə ˈne̯aɡrə] (Romanian)', 'easy': 'feh-TYAS-kuh NYAH-gruh', 'src': [S5('https://en.wikipedia.org/wiki/Feteasc%C4%83_neagr%C4%83', 'Fetească neagră', 'Wikipedia', 'secondary')]},
    'taste': {'text': 'Dried plum, blackberry, black cherry and cinnamon. Medium to full body, soft tannin and good acidity.', 'src': [DM_PC, FNG12]},
    'serving': {'text': '15–18 °C, says one winery in Moldova for its full, barrel-aged one.', 'src': [MIM12]},
    'food': {'text': 'Roast beef, lamb steak, wild boar or venison goulash, roast duck, coq au vin, ratatouille.', 'src': [FNG12]},
    'food_tags': ['red meat', 'game', 'poultry'],
    'history': {'text': 'It has been grown for hundreds of years in what is now eastern and southern Romania. The name means “black maiden”. Its parents are not known in the international vine catalogue.', 'src': [FNG12, VIVC9(4120, 'Fetească neagră')]},
    'about': {'text': 'The leading local red grape of Romania. The vine copes well with frost and drought but gives a small crop. It makes rosé, soft young reds and serious wines aged in oak.', 'src': [FNG12]},
    'try': [{'id': 'ro-dealu-mare', 'why': 'Soft, full reds from sunny hills', 'src': [DM_PC]}, {'id': 'ro-cotnari', 'why': 'A little red from a famous white wine area', 'src': [CO_PC]}],
},
'feteasca-alba': {
    'grown_in': 'Romania, in most wine areas; also Moldova and Hungary',
    'say': {'text': 'Fetească albă', 'ipa': '[feˈte̯askə ˈalbə] (Romanian)', 'easy': 'feh-TYAS-kuh AL-buh', 'src': [S5('https://en.wikipedia.org/wiki/Feteasc%C4%83_alb%C4%83', 'Fetească albă', 'Wikipedia', 'secondary')]},
    'taste': {'text': 'Citrus, linden blossom, pear and exotic fruit. With time come wild flowers, hay and ripe apricot. Fine and balanced.', 'src': [FAL12, DM_PC]},
    'serving': {'text': '8–10 °C, says the Cotnari winery for its own.', 'src': [COT12]},
    'food': {'text': 'White meat, fish and lightly spiced dishes, or as an aperitif. Sweeter ones: fruit, nuts, desserts and cheese.', 'src': [FAL12, COT12]},
    'food_tags': ['seafood', 'poultry'],
    'history': {'text': 'An old local grape, grown here before phylloxera, a pest that killed most vines, arrived in the 1880s. The name means “white maiden”. Its parents are not known in the international vine catalogue.', 'src': [FAL12, CO_PC, VIVC9(4119, 'Fetească albă')]},
    'about': {'text': 'An early-ripening grape that stands frost well, so it suits cool northern areas. It is one of the four traditional grapes of Cotnari. In Hungary it is called Leányka.', 'src': [FAL12, CO_PC, VIVC9(4119, 'Fetească albă')]},
    'try': [{'id': 'ro-cotnari', 'why': 'Elegant wines, dry to sweet', 'src': [CO_PC]}, {'id': 'ro-dealu-mare', 'why': 'Pear, exotic fruit and acacia honey', 'src': [DM_PC]}],
},
'malvasia-istriana': {
    'grown_in': 'Croatia: Istria; also Slovenia and north-east Italy',
    'say': {'text': 'Malvazija istarska', 'na': 'Wikipedia shows no pronunciation for this name.', 'src': [S5('https://en.wikipedia.org/wiki/Malvazija_istarska', 'Malvazija istarska', 'Wikipedia', 'secondary')]},
    'taste': {'text': 'Acacia flower, apple, plum, apricot and citrus, with a light touch of bitter almond when riper. Full and round, with medium acidity.', 'src': [VIN_M]},
    'serving': {'text': '10–12 °C, says one Istrian winery for a fresh, dry one.', 'src': [AGL12]},
    'food': {'text': 'White fish, shellfish, asparagus risotto, truffle dishes, white meat and soft cheese.', 'src': [AGL12]},
    'food_tags': ['seafood', 'poultry', 'cheese'],
    'history': {'text': 'Vine and DNA studies show that it is not the same as the other grapes called Malvasia, so it is seen as Istria’s own. The name comes from Monemvasia, a town in Greece. Its parents are not known in the international vine catalogue.', 'src': [VIN_M, VIVC9(7269, 'Malvasia Istriana')]},
    'about': {'text': 'The main white grape of Istria. Croatia has about 1,509 hectares. Most wines are drunk young and fresh, but some age in acacia wood. There are also sparkling, sweet and orange versions.', 'src': [DEC12, IS_PC]},
    'try': [{'id': 'hr-hrvatska-istra', 'why': 'Its home, on the Adriatic', 'src': [IS_PC]}, {'id': 'it-carso', 'why': 'The same grape on Italian limestone', 'src': [S5('https://en.wikipedia.org/wiki/Malvazija_istarska', 'Malvazija istarska', 'Wikipedia', 'secondary')]}],
},
})

from batch13_england_canada import SX_PC, KD_V, D_KENT
D_BAC13 = S5('https://www.decanter.com/learn/bacchus-wine-how-it-tastes-369423/', 'English Bacchus wine: how it tastes', 'Decanter', 'secondary')
GIFF13 = S5('https://giffordshall.co.uk/products/giffords-hall-english-bacchus-2023', 'Giffords Hall English Bacchus 2023', 'Giffords Hall (Suffolk winery)', 'secondary')
CDOWN13 = S5('https://chapeldown.com/pages/food-pairing', 'Food pairing', 'Chapel Down (Kent winery)', 'secondary')
DWI_ORT13 = S5('https://www.winesofgermany.com/our-wine/grape-varieties/grape-variety/119/ortega', 'Ortega', 'German Wine Institute (Wines of Germany)')
BIDO13 = S5('https://biddendenvineyards.com/product/ortega/', 'Biddenden Ortega', 'Biddenden Vineyards (Kent)', 'secondary')
BALF13 = S5('https://balfourwinery.com/journal/introducing-sages-ortega-englands-rising-star/', 'Introducing Sage’s Ortega', 'Balfour Winery (Kent)', 'secondary')
GBW13 = S5('https://www.greatbritishwine.com/grapevariety/siegerrebe', 'Siegerrebe', 'Great British Wine', 'secondary')
FUCHS13 = S5('https://weingut-fuchs.de/en/sieger.php', 'Siegerrebe', 'Weingut Fuchs (winery, Rheinhessen)', 'secondary')
CEL13 = S5('https://www.nataliemaclean.com/winepicks/wine-reviews/celista-estate-winery-siegerrebe-2021/346113', 'Celista Estate Winery Siegerrebe 2021', 'Natalie MacLean', 'secondary')
G.update({
'bacchus-weiss': {
    'grown_in': 'Germany and England',
    'say': {'text': 'Bacchus', 'ipa': '/ˈbækəs/ (English)', 'easy': 'BACK-us', 'src': [S5('https://en.wiktionary.org/wiki/Bacchus', '“Bacchus”, pronunciation', 'Wiktionary (CC BY-SA 4.0)', 'reliable')]},
    'taste': {'text': 'In England: elderflower, hedgerow, pear, gooseberry and cut grass. The style runs from light and floral to richly tropical.', 'src': [D_BAC13]},
    'serving': {'na': 'no checked source gives a serving temperature for Bacchus.', 'src': [GIFF13, D_BAC13]},
    'food': {'text': 'Prawns, oysters and white fish, salads, goat’s cheese, asparagus, and fresh Thai or Indian dishes.', 'src': [GIFF13]},
    'food_tags': ['seafood', 'vegetables', 'spicy', 'cheese'],
    'history': {'text': 'Peter Morio crossed it in Germany in 1933. Its parents are a Silvaner and Riesling cross, and Müller-Thurgau. It is named after the Roman god of wine. It came into sale only in the 1970s.', 'src': [VIVC9(851, 'Bacchus Weiss'), D_BAC13]},
    'about': {'text': 'It ripens early. In warm places it loses its freshness, but in the cool English climate it stays crisp. It has been called England’s answer to Sauvignon Blanc.', 'src': [D_BAC13]},
    'try': [{'id': 'gb-kent', 'why': 'Elderflower, grapefruit and melon', 'src': [CDOWN13]}, {'id': 'gb-sussex', 'why': 'One of the 26 grapes allowed for still wine', 'src': [SX_PC]}],
},
'ortega': {
    'grown_in': 'Germany, mainly Rheinhessen and the Pfalz; also England',
    'say': {'text': 'Ortega', 'na': 'Wikipedia shows no pronunciation for this name.', 'src': [S5('https://en.wikipedia.org/wiki/Ortega_(grape)', 'Ortega (grape)', 'Wikipedia', 'secondary')]},
    'taste': {'text': 'Peach and fine fruit. In England also green apple, grapefruit and cut grass.', 'src': [DWI_ORT13, BIDO13]},
    'serving': {'na': 'no checked source gives a serving temperature for Ortega.', 'src': [BIDO13, BALF13]},
    'food': {'text': 'Oysters, prawns and scallops, goat’s cheese, mild Thai curry, roast chicken, vegetable risotto and asparagus.', 'src': [BALF13]},
    'food_tags': ['seafood', 'poultry', 'spicy', 'vegetables', 'cheese'],
    'history': {'text': 'Hans Breider bred it in Bavaria in 1948, from Müller-Thurgau and Siegerrebe. He named it after the Spanish philosopher José Ortega y Gasset. Biddenden in Kent planted it in 1969.', 'src': [DWI_ORT13, VIVC9(8811, 'Ortega'), BIDO13]},
    'about': {'text': 'It ripens very early and with a lot of sugar, even in poor years. In warm years it soon loses its acidity. It makes dry whites and sweet wines.', 'src': [DWI_ORT13, BIDO13]},
    'try': [{'id': 'gb-kent', 'why': 'Biddenden calls it its signature wine', 'src': [BIDO13]}, {'id': 'gb-sussex', 'why': 'One of the 26 grapes allowed for still wine', 'src': [SX_PC]}],
},
'siegerrebe': {
    'grown_in': 'Germany; also England and western Canada',
    'say': {'text': 'Siegerrebe', 'na': 'Wikipedia shows no pronunciation for this name.', 'src': [S5('https://en.wikipedia.org/wiki/Siegerrebe', 'Siegerrebe', 'Wikipedia', 'secondary')]},
    'taste': {'text': 'Very scented: lychee, spice, Turkish delight and marzipan, a little like Gewürztraminer. Low in acidity.', 'src': [GBW13]},
    'serving': {'text': 'Chilled, says one winery in British Columbia. No checked source gives a temperature.', 'src': [CEL13]},
    'food': {'text': 'Glazed ham. Sweet versions: blue cheese, scented cheeses and desserts.', 'src': [CEL13, FUCHS13]},
    'food_tags': ['cheese', 'dessert'],
    'history': {'text': 'Georg Scheu bred it at Alzey in Germany in 1929. DNA confirms its parents: Madeleine Angevine and Gewürztraminer.', 'src': [VIVC9(11781, 'Siegerrebe'), FUCHS13]},
    'about': {'text': 'The berries turn pink when ripe, but the juice is white. It ripens extremely early, so it suits cool places. Wasps and birds love it, and the crop is small.', 'src': [GBW13, FUCHS13]},
    'try': [{'id': 'gb-sussex', 'why': 'One of the 26 grapes allowed for still wine', 'src': [SX_PC]}],
},
})

from batch13_england_canada import LCBO, D_NS, NS_R
UMN_F13 = S5('https://mnhardy.umn.edu/frontenac', 'Frontenac grape cultivar', 'University of Minnesota, Grape Breeding and Enology')
UMN_X13 = S5('https://extension.umn.edu/node/176216', 'Wine grape varieties for Minnesota vineyards', 'University of Minnesota Extension')
WK13 = lambda page, title: S5('https://en.wikipedia.org/wiki/' + page, title, 'Wikipedia', 'secondary')
QG13 = S5('https://www.straight.com/node/1460396', 'Quails’ Gate Old Vines Foch 2022', 'The Georgia Straight (Vancouver)', 'secondary')
GPF13 = S5('https://www.nataliemaclean.com/wine-reviews/domaine-de-grand-pre-marechal-foch-2011/209821', 'Domaine de Grand Pré Marechal Foch 2011', 'Natalie MacLean', 'secondary')
HOP13 = S5('https://www.nataliemaclean.com/wine-reviews/henry-of-pelham-baco-noir-2018/306633', 'Henry of Pelham Baco Noir 2018', 'Natalie MacLean', 'secondary')
MWP13 = S5('https://midwestwinepress.com/?p=34696', 'Food pairing with Frontenac', 'Midwest Wine Press', 'secondary')
VI13 = S5('https://winebc.com/discover-bc-wine-country/vancouver-island/', 'Vancouver Island', 'Wine Growers British Columbia')
NSR13 = S5('https://winesofnovascotia.ca/discover-nova-scotia-wine/red-wine/', 'Red wine', 'Wine Growers Nova Scotia')
G.update({
'marechal-foch': {
    'grown_in': 'Canada (Nova Scotia, Vancouver Island) and the northern United States',
    'say': {'text': 'Maréchal Foch', 'ipa': '[maʁeʃal fɔʃ] (French)', 'easy': 'ma-ray-shal FOSH', 'src': [WK13('Marechal_Foch_(grape)', 'Marechal Foch (grape)')]},
    'taste': {'text': 'Raspberry, pomegranate, earth and light coffee. Old vines and oak give darker wines, with sour cherry and spice.', 'src': [UMN_X13, QG13]},
    'serving': {'na': 'no checked source gives a serving temperature for Maréchal Foch.', 'src': [GPF13, UMN_X13]},
    'food': {'text': 'Grilled meat, lamb, pasta with tomato sauce and strong cheese.', 'src': [GPF13, QG13]},
    'food_tags': ['red meat', 'cheese'],
    'history': {'text': 'Eugène Kuhlmann bred it in Alsace, in 1911. It later took the name of Marshal Ferdinand Foch, a French leader of the First World War. It reached North America in 1946. In the 1980s many old vines in Canada were pulled out.', 'src': [VIVC9(7388, 'Marechal Foch'), WK13('Marechal_Foch_(grape)', 'Marechal Foch (grape)')]},
    'about': {'text': 'A hybrid: part European vine, part American vine. DNA shows that Goldriesling is one of its parents. It is the fourth most planted grape in Nova Scotia.', 'src': [VIVC9(7388, 'Marechal Foch'), D_NS]},
    'try': [{'id': 'ca-vancouver-island', 'why': 'One of the main grapes of the island', 'src': [VI13]}, {'id': 'ca-annapolis-valley', 'why': 'One of the established red grapes of Nova Scotia', 'src': [NSR13]}],
},
'baco-noir': {
    'grown_in': 'Canada, mainly Ontario, and the eastern United States',
    'say': {'text': 'Baco Noir', 'easy': 'BA-koh NWAR', 'src': [WK13('Baco_noir', 'Baco noir')]},
    'taste': {'text': 'Blackberry, blueberry, dark cherry and plum, with smoke. Full and smooth.', 'src': [HOP13]},
    'serving': {'na': 'no checked source gives a serving temperature for Baco Noir.', 'src': [HOP13]},
    'food': {'text': 'Grilled steak and ribs, game, beef with mustard, spicy dishes and old Cheddar.', 'src': [HOP13]},
    'food_tags': ['red meat', 'game', 'spicy', 'cheese'],
    'history': {'text': 'François Baco bred it in France in 1902, from Folle Blanche and a wild American vine. Adhémar de Chaunac helped to bring it to Canada, where he worked in Niagara.', 'src': [VIVC9(870, 'Baco Noir'), LCBO]},
    'about': {'text': 'A hybrid: part European vine, part American vine. Few old vines are left in Canada, because many were pulled out in the 1980s.', 'src': [WK13('Baco_noir', 'Baco noir')]},
    'try': [{'id': 'ca-niagara-peninsula', 'why': 'It was brought to Canada through research here', 'src': [LCBO]}, {'id': 'ca-annapolis-valley', 'why': 'One of the established red grapes of Nova Scotia', 'src': [NSR13]}],
},
'frontenac': {
    'grown_in': 'The northern United States: Minnesota, Wisconsin and Iowa',
    'say': {'text': 'Frontenac', 'na': 'Wiktionary and Wikipedia show no pronunciation for this name.', 'src': [WK13('Frontenac_(grape)', 'Frontenac (grape)'), S5('https://en.wiktionary.org/wiki/Frontenac', 'Frontenac (dictionary entry)', 'Wiktionary (CC BY-SA 4.0)', 'reliable')]},
    'taste': {'text': 'Bold cherry, with hints of black currant, plum and cocoa. High acidity and little tannin.', 'src': [UMN_F13, UMN_X13]},
    'serving': {'na': 'no checked source gives a serving temperature for Frontenac.', 'src': [UMN_F13, MWP13]},
    'food': {'text': 'Spanish-style dishes: tapas, chorizo, dry-cured ham and Manchego cheese. Also roast pork with paprika and garlic.', 'src': [MWP13]},
    'food_tags': ['red meat', 'spicy', 'cheese'],
    'history': {'text': 'Bred at the University of Minnesota in 1978 and released in 1996. It set off the planting of vineyards in Minnesota, Wisconsin and Iowa.', 'src': [VIVC9(15904, 'Frontenac'), UMN_F13]},
    'about': {'text': 'It is made for hard winters and can live through about −37 °C. It makes red, rosé and sweet wines, and even ice wine. The grapes must hang long, so that their acidity falls.', 'src': [UMN_F13]},
    'try': [{'id': 'us-upper-mississippi-river-valley', 'why': 'This large area covers parts of the states where Frontenac took off', 'src': [UMN_F13]}],
},
})

from batch13_england_canada import GVM, NS_T
UMN_M13 = S5('https://mnhardy.umn.edu/marquette', 'Marquette grape cultivar', 'University of Minnesota, Grape Breeding and Enology')
MO13 = S5('https://missouriwine.org/node/40331', 'Marquette', 'Missouri Wine and Grape Board')
PLW13 = S5('https://www.parleylakewinery.com/wines/red/marquette', 'Marquette', 'Parley Lake Winery (Minnesota)', 'secondary')
BIS13 = S5('https://bishopscellar.com/?p=1742', 'L’Acadie Blanc', 'Bishop’s Cellar (Halifax)', 'secondary')
GPA13 = S5('https://bishopscellar.com/product/grand-pre-lacadie-blanc', 'Grand Pré L’Acadie Blanc', 'Bishop’s Cellar (Halifax)', 'secondary')
COW13 = S5('https://www.circleofwinewriters.org/?p=52686', 'L’Acadie Blanc bubbling away nicely', 'Circle of Wine Writers', 'secondary')
WIN13 = S5('https://www.greatbritishwine.com/wines/winbirri-solaris-2022/', 'Winbirri Solaris 2022', 'Great British Wine', 'secondary')
G.update({
'marquette': {
    'grown_in': 'The northern United States; also a little in Ontario',
    'say': {'text': 'Marquette', 'ipa': '/mɑːˈkɛt/ (English)', 'easy': 'mar-KET', 'src': [S5('https://en.wiktionary.org/wiki/Marquette', '“Marquette”, pronunciation', 'Wiktionary (CC BY-SA 4.0)', 'reliable')]},
    'taste': {'text': 'Cherry, berries, black pepper and spice, sometimes earth and smoke. Dry and medium-bodied.', 'src': [UMN_M13, MO13]},
    'serving': {'na': 'no checked source gives a serving temperature for Marquette.', 'src': [UMN_M13, MO13]},
    'food': {'text': 'Lamb, roast duck, steak, goat’s cheese and walnuts.', 'src': [MO13, PLW13]},
    'food_tags': ['red meat', 'poultry', 'cheese'],
    'history': {'text': 'Bred at the University of Minnesota by Peter Hemstad and James Luby in 1989. It came out in 2006 and became one of the most popular grapes for cold places.', 'src': [VIVC9(22714, 'Marquette'), UMN_M13]},
    'about': {'text': 'It can live through winter cold of about −29 to −34 °C, but the buds may suffer. The buds open early, so spring frost is a risk. The wine ages well in oak.', 'src': [UMN_M13]},
    'try': [{'id': 'us-upper-mississippi-river-valley', 'why': 'This large area covers part of Minnesota, where Marquette was bred', 'src': [UMN_M13]}, {'id': 'ca-lake-erie-north-shore', 'why': 'Grown at the Hounds of Erie winery', 'src': [GVM]}],
},
'l-acadie-blanc': {
    'grown_in': 'Nova Scotia; a little in Quebec and Ontario',
    'say': {'text': 'L’Acadie', 'ipa': '/a.ka.di/ (French, for Acadie)', 'easy': 'la-ka-DEE', 'src': [S5('https://en.wiktionary.org/wiki/Acadie', '“Acadie”, pronunciation', 'Wiktionary (CC BY-SA 4.0)', 'reliable')]},
    'taste': {'text': 'Apple, pear and citrus, with light flower scents. Fresh and clean.', 'src': [BIS13, GPA13, D_NS]},
    'serving': {'na': 'no checked source gives a serving temperature for L’Acadie Blanc.', 'src': [BIS13, GPA13]},
    'food': {'text': 'Fish, seafood and Italian starters. It is also good as an aperitif.', 'src': [GPA13]},
    'food_tags': ['seafood'],
    'history': {'text': 'Ollie Bradt bred it at Vineland, Ontario, in 1953. For years it only had a number, V 53261. Roger Dial, who set up Grand Pré in Nova Scotia, named it after the Acadians, early French settlers.', 'src': [VIVC9(17638, "L'Acadie Blanc"), D_NS]},
    'about': {'text': 'The leading grape of Nova Scotia, with about 30% of the crop. It is a hybrid, made for cold and damp places. Its high acidity suits sparkling wine.', 'src': [D_NS, COW13]},
    'try': [{'id': 'ca-annapolis-valley', 'why': 'The home of its best-known sparkling and white wines', 'src': [D_NS]}],
},
'solaris': {
    'grown_in': 'Germany, England, Denmark, Sweden and other cool places',
    'say': {'text': 'Solaris', 'na': 'Wiktionary and Wikipedia show no pronunciation for this grape name.', 'src': [WK13('Solaris_(grape)', 'Solaris (grape)'), S5('https://en.wiktionary.org/wiki/Solaris', 'Solaris (dictionary entry)', 'Wiktionary (CC BY-SA 4.0)', 'reliable')]},
    'taste': {'text': 'Gooseberry, citrus and elderflower, with high acidity. English wines also show pear, honeysuckle and a hint of peach.', 'src': [WK13('Solaris_(grape)', 'Solaris (grape)'), S5('https://www.greatbritishwine.com/grapevariety/solaris', 'Solaris', 'Great British Wine', 'secondary')]},
    'serving': {'na': 'no checked source gives a serving temperature for Solaris.', 'src': [WIN13, WK13('Solaris_(grape)', 'Solaris (grape)')]},
    'food': {'text': 'Dry: fish, prawns and chicken. One reviewer liked it with sweet and salty chicken teriyaki.', 'src': [WK13('Solaris_(grape)', 'Solaris (grape)'), WIN13]},
    'food_tags': ['seafood', 'poultry'],
    'history': {'text': 'Norbert Becker bred it at Freiburg in Germany in 1975.', 'src': [VIVC9(20340, 'Solaris'), WK13('Solaris_(grape)', 'Solaris (grape)')]},
    'about': {'text': 'It resists vine disease and frost, and it ripens early and with much sugar. That is why growers in cool northern countries like it. It makes dry and sweet wines.', 'src': [WK13('Solaris_(grape)', 'Solaris (grape)')]},
    'try': [{'id': 'gb-sussex', 'why': 'One of the 26 grapes allowed for still wine', 'src': [SX_PC]}, {'id': 'de-baden', 'why': 'The region around Freiburg, where the grape was bred', 'src': [WK13('Solaris_(grape)', 'Solaris (grape)')]}],
},
})

from batch14_asia import YM_P, YM_D, KO_D, NG_PC, HK_PC, HK_Y
RIE14 = S5('https://jp.gaultmillau.com/en/news/%E3%80%90news%E3%80%91%E3%83%AA%E3%83%BC%E3%83%87%E3%83%AB%E3%81%8B%E3%82%89%E6%97%A5%E6%9C%AC%E5%9B%BA%E6%9C%89%E3%81%B6%E3%81%A9%E3%81%86%E7%A8%AE%E3%80%8C%E7%94%B2%E5%B7%9E%E3%80%8D%E3%81%AB%E3%83%99%E3%82%B9%E3%83%88%E3%83%9E%E3%83%83%E3%83%81%E3%81%AA%E3%82%B0%E3%83%A9%E3%82%B9%E3%81%8C%E7%99%BB%E5%A0%B4', 'Riedel unveils the glass that best matches “Koshu”', 'Gault&Millau Japan', 'secondary')
WCO14 = S5('https://wine-connection-web.vercel.app/en/wine-journey/varieties/muscat-bailey-a', 'Muscat Bailey A', 'Wine Connection', 'secondary')
WST14 = S5('https://www.weinstrasse.com/en/highlights/wine/wines-and-grape-varieties/kerner', 'Kerner', 'South Tyrolean Wine Road (tourist guide)', 'secondary')
KLN14 = S5('https://www.kloster-neustift.it/en/winery/wine/kerner/', 'Kerner', 'Kloster Neustift (winery, South Tyrol)', 'secondary')
KIS14 = S5('https://www.kirari-ishikari.pref.hokkaido.lg.jp/en/visit/food-en/northern-wine-cerner', 'Northern Wine Kerner', 'Hokkaido Government, Ishikari')
WK14 = lambda page, title: S5(f'https://en.wikipedia.org/wiki/{page}', title, 'Wikipedia', 'secondary')
G.update({
'koshu': {
    'grown_in': 'Japan, almost only in Yamanashi',
    'say': {'text': 'Koshu', 'na': 'The checked pages show no pronunciation. The “o” is long: the full spelling is Kōshū.', 'src': [WK14('Koshu_(grape)', 'Koshu (grape)')]},
    'taste': {'text': 'Citrus, pear and white peach. Pale, dry and delicate, with a crisp finish.', 'src': [KO_D]},
    'serving': {'text': 'Glass: an egg-shaped champagne wine glass, chosen by wine experts in Katsunuma. No checked source gives a temperature.', 'src': [RIE14]},
    'food': {'text': 'Sushi, seafood, tempura and noodles in light broth.', 'src': [KO_D, YM_P, S5('https://www.decanter.com/sponsored/discovering-the-magic-of-koshu-566300/', 'Discovering the magic of Koshu', 'Decanter (sponsored by Koshu of Japan)', 'secondary')]},
    'food_tags': ['seafood'],
    'history': {'text': 'Its European ancestors came to China along the Silk Road and crossed with a wild Asian vine. The vine reached Japan long ago and was first written about in 1186. For centuries people ate the grapes. Wine came in the late 1800s.', 'src': [KO_D, WK14('Koshu_(grape)', 'Koshu (grape)')]},
    'about': {'text': 'The skin is pink, but the wine is white. The thick skin helps against damp weather. Growers often train the vines on high roofs of leaves. In 2010 it became the first Japanese grape on the list of the world wine body, the OIV.', 'src': [KO_D, YM_D, RIE14]},
    'try': [{'id': 'jp-shan-li', 'why': 'About 96% of Koshu wine comes from here', 'src': [KO_D]}, {'id': 'jp-nagano-wine', 'why': 'The rules allow Koshu here too', 'src': [NG_PC]}],
},
'muscat-bailey-a': {
    'grown_in': 'Japan: Yamanashi, Nagano, Yamagata and other regions',
    'say': {'text': 'Muscat', 'ipa': '/ˈmʌskæt/ (English)', 'easy': 'MUS-kat', 'src': [S5('https://en.wiktionary.org/wiki/Muscat', '“Muscat”, pronunciation', 'Wiktionary (CC BY-SA 4.0)', 'reliable')]},
    'taste': {'text': 'Strawberry, cherry, raspberry and a scent of sweets. Soft, with little tannin.', 'src': [WCO14, YM_P]},
    'serving': {'text': 'Slightly cool: 14–16 °C.', 'src': [WCO14]},
    'food': {'text': 'Sweet and salty Japanese dishes: teriyaki meat, sukiyaki and yakitori (grilled chicken).', 'src': [YM_P, WCO14]},
    'food_tags': ['red meat', 'poultry'],
    'history': {'text': 'Zenbei Kawakami, called the father of Japanese wine, created it in 1927. He crossed the American grape Bailey with Muscat Hamburg.', 'src': [WCO14, YM_P]},
    'about': {'text': 'The classic red grape of Japan. In Yamanashi, some of it becomes a young wine that goes on sale every year on 3 November.', 'src': [WCO14, YM_P]},
    'try': [{'id': 'jp-shan-li', 'why': 'The main red grape of the region', 'src': [YM_P]}, {'id': 'jp-nagano-wine', 'why': 'The rules allow it here too', 'src': [NG_PC]}],
},
'kerner': {
    'grown_in': 'Germany, South Tyrol in Italy, and Hokkaido in Japan',
    'say': {'text': 'Kerner', 'na': 'Wiktionary and Wikipedia show no pronunciation for this grape name.', 'src': [S5('https://en.wiktionary.org/wiki/Kerner', 'Kerner (dictionary entry)', 'Wiktionary (CC BY-SA 4.0)', 'reliable'), WK14('Kerner_(grape)', 'Kerner (grape)')]},
    'taste': {'text': 'Apple, pear, peach and apricot. Close to Riesling, but softer and fuller.', 'src': [WST14, KLN14, WK14('Kerner_(grape)', 'Kerner (grape)')]},
    'serving': {'text': '8–10 °C, says a winery in South Tyrol.', 'src': [KLN14]},
    'food': {'text': 'Starters, fish and cheese.', 'src': [WST14, KIS14]},
    'food_tags': ['seafood', 'cheese'],
    'history': {'text': 'August Herold crossed the red grape Trollinger with Riesling in 1929, at Lauffen in Germany. The name honours Justinus Kerner, a doctor and poet who lived nearby. Growers could plant it from 1969.', 'src': [VIVC9(6123, 'Kerner'), WK14('Kerner_(grape)', 'Kerner (grape)')]},
    'about': {'text': 'It wakes up late in spring and stands cold winters well. That is why it suits the north of Japan and high valleys in the Alps.', 'src': [WK14('Kerner_(grape)', 'Kerner (grape)'), HK_PC]},
    'try': [{'id': 'jp-hokkaido', 'why': 'Yoichi Winery makes a white wine from it', 'src': [HK_Y]}, {'id': 'de-pfalz', 'why': 'One of the German regions with the most Kerner', 'src': [WK14('Kerner_(grape)', 'Kerner (grape)')]}],
},
})

from batch14_asia import HL_PC, SC_PC, NX_D, XJ_D, HB_W, LY_D
DWM14 = S5('https://www.decanter.com/decanter-world-wine-awards/marselan-day-10-wines-to-try-502502/', 'World Marselan Day', 'Decanter', 'secondary')
GAR14 = S5('https://bodegagarzon.com/en/wine/marselan-2019', 'Marselan Reserve 2019', 'Bodega Garzón (winery, Uruguay)', 'secondary')
HAM14 = S5('https://hachette-vins.com/guide-vins/actualite-vin/343/cepages-le-gros-manseng-et-le-petit-manseng', 'Gros Manseng and Petit Manseng (in French)', 'Guide Hachette des Vins', 'secondary')
HAJ14 = S5('https://www.hachette-vins.com/tout-sur-le-vin/appellations-vins/304/jurancon', 'Jurançon (in French)', 'Guide Hachette des Vins', 'secondary')
TAB14 = S5('https://blog.tablascreek.com/2017/12/petit-manseng-a-royal-heritage-and-a-new-life-in-california/', 'Petit Manseng: a royal heritage and a new life in California', 'Tablas Creek Vineyard', 'secondary')
LGR14 = lambda page, title: S5('https://www.decanterchina.com/en/wine-reviews/' + page, title, 'Decanter China', 'secondary')
LG21 = LGR14('2023-dwwa-award-winning-chinese-wines-bronze-i/china-great-wall-three-star-longyan-zhangjiakou-hebei-china-2021', 'Great Wall Three Star Longyan 2021')
LG18 = LGR14('2019-dwwa-award-winning-chinese-wines-bronze-ii/greatwall-longyan-huailai-hebei-china-2018', 'Great Wall Longyan 2018')
IWC14 = S5('https://internationalwinechallenge.com/canopy/beverage_details?wid=152778', 'Great Wall Longyan White 2019', 'International Wine Challenge', 'secondary')
G.update({
'marselan': {
    'grown_in': 'Southern France and China; also Uruguay, Brazil and Spain',
    'say': {'text': 'Marselan', 'na': 'Wikipedia and Wiktionary show no pronunciation for this grape name.', 'src': [WK14('Marselan', 'Marselan')]},
    'taste': {'text': 'Ripe red fruit, with some mint. Soft in the mouth, usually with a medium body.', 'src': [GAR14, WK14('Marselan', 'Marselan')]},
    'serving': {'text': '14–16 °C, says a winery in Uruguay.', 'src': [GAR14]},
    'food': {'text': 'Grilled lamb, roast duck, spicy stews and hard, ripe cheese.', 'src': [DWM14]},
    'food_tags': ['red meat', 'poultry', 'cheese'],
    'history': {'text': 'Paul Truel crossed Cabernet Sauvignon with Grenache in 1961, in the south of France. The berries were too small for the time, so the vine was put aside. It was allowed for sale only in 1990. China planted it first in 2001.', 'src': [WK14('Marselan', 'Marselan'), DWM14, HB_W]},
    'about': {'text': 'It takes its name from the town of Marseillan. The skins are thick, so the vine resists disease well. Many people now call it the flagship grape of China.', 'src': [WK14('Marselan', 'Marselan'), DWM14]},
    'try': [{'id': 'cn-shacheng-pu-tao-jiu', 'why': 'The first Marselan vines of China grew here', 'src': [HB_W]}, {'id': 'cn-helanshan-dong-lu-pu-tao-jiu', 'why': 'Seen as a possible star grape of Ningxia', 'src': [NX_D]}],
},
'manseng-petit-blanc': {
    'grown_in': 'South-west France, above all Jurançon; also Virginia (USA) and China',
    'say': {'text': 'Petit', 'ipa': '/pə.ti/ (French)', 'easy': 'puh-TEE', 'src': [S5('https://en.wiktionary.org/wiki/petit', '“petit”, pronunciation', 'Wiktionary (CC BY-SA 4.0)', 'reliable')]},
    'taste': {'text': 'Peach, apricot, pineapple, honey and spice. Often sweet, but always fresh.', 'src': [HAM14]},
    'serving': {'text': '10–12 °C for Jurançon.', 'src': [HAJ14]},
    'food': {'text': 'Sweet wines: foie gras, blue cheese and dessert. Dry wines: fish, shellfish and hard cheese.', 'src': [HAM14]},
    'food_tags': ['seafood', 'cheese'],
    'history': {'text': 'An old grape from the foot of the Pyrenees. The story says that a few drops of Jurançon wine touched the lips of the baby who became King Henri IV of France.', 'src': [HAM14, HAJ14]},
    'about': {'text': 'The berries are small, with thick skins. In a warm autumn they dry on the vine and turn very sweet, while the wine keeps its acidity.', 'src': [HAM14, TAB14]},
    'try': [{'id': 'fr-jurancon', 'why': 'Its most famous home', 'src': [HAM14]}, {'id': 'cn-shacheng-pu-tao-jiu', 'why': 'The rules allow it here', 'src': [SC_PC]}],
},
'longyan': {
    'grown_in': 'China, above all Hebei',
    'say': {'text': 'Longyan', 'na': 'The checked pages show no pronunciation. The Chinese name means “dragon eye”.', 'src': [LY_D]},
    'taste': {'text': 'White peach, pear, green plum or grapefruit. Light to medium body, fresh, at times a little rough at the end.', 'src': [LG18, LG21, LY_D]},
    'serving': {'na': 'Not available: no checked source gives a temperature or a glass for Longyan.', 'src': [LY_D, LG21]},
    'food': {'text': 'Spicy food, says a wine competition about a blend with Longyan.', 'src': [IWC14]},
    'food_tags': ['spicy'],
    'history': {'text': 'People in China have grown it for more than 800 years, mostly to eat. In 1979, Great Wall used it for the first dry white wine of China.', 'src': [LY_D]},
    'about': {'text': 'The skin is red, but the wine is white. The vine catalogue VIVC lists the Japanese grape Ryugan as the same variety.', 'src': [LY_D, VIVC9(6896, 'Longyan')]},
    'try': [{'id': 'cn-shacheng-pu-tao-jiu', 'why': 'Its home, where the first wine was made', 'src': [LY_D]}, {'id': 'cn-helanshan-dong-lu-pu-tao-jiu', 'why': 'The rules allow it here too', 'src': [HL_PC]}],
},
})

from batch14_asia import BC_N, BC_I, KO_D as KOD14
LIB14 = S5('https://libationswinery.com/wine-list/', 'Wine list: Delaware', 'Libations Winery (Ohio)', 'secondary')
SYS14 = S5('https://www.systembolaget.se/produkt/vin/640501', 'Graševina, Kutjevo 2025 (in Swedish)', 'Systembolaget', 'secondary')
WFG14 = S5('https://winefolly.com/grapes/grasevina/', 'Graševina', 'Wine Folly', 'secondary')
WDE14, WWE14 = WK14('Delaware_(grape)', 'Delaware (grape)'), WK14('Welschriesling', 'Welschriesling')
G.update({
'delaware': {
    'grown_in': 'North-eastern United States and Japan',
    'say': {'text': 'Delaware', 'ipa': '/ˈdɛləwɛɹ/ (English)', 'easy': 'DEL-uh-wair', 'src': [S5('https://en.wiktionary.org/wiki/Delaware', '“Delaware”, pronunciation', 'Wiktionary (CC BY-SA 4.0)', 'reliable')]},
    'taste': {'text': 'A scent of fresh grapes. Light, fruity and often a little sweet.', 'src': [LIB14]},
    'serving': {'na': 'Not available: no checked source gives a temperature or a glass for Delaware.', 'src': [LIB14, WDE14]},
    'food': {'text': 'Light food: chicken, fish, mild cheese and pasta, says a winery in Ohio.', 'src': [LIB14]},
    'food_tags': ['poultry', 'seafood', 'cheese'],
    'history': {'text': 'It was probably found in Frenchtown, New Jersey. Abram Thomson of Delaware, a town in Ohio, made it known in the 1850s, and it took the name of the town. Its parents are not known for sure.', 'src': [WDE14, VIVC9(3498, 'Delaware')]},
    'about': {'text': 'The berries are small and pink, and the wine is white or light pink. It becomes dry, sweet, sparkling and ice wine. In Japan and Korea, people also eat it fresh.', 'src': [WDE14]},
    'try': [{'id': 'jp-shan-li', 'why': 'The second white grape here, after Koshu', 'src': [KOD14]}, {'id': 'jp-hokkaido', 'why': 'The rules allow it here too', 'src': [HK_PC]}],
},
'beichun': {
    'grown_in': 'China, above all the south',
    'say': {'text': 'Beichun', 'na': 'The checked pages show no pronunciation for this grape name.', 'src': [BC_N, BC_I]},
    'taste': {'na': 'no checked source describes the taste of Beichun wine. The breeders say only that the red colour is good.', 'src': [BC_I, BC_N]},
    'serving': {'na': 'Not available: no checked source gives a temperature or a glass for Beichun.', 'src': [BC_I, BC_N]},
    'food': {'na': 'no checked source gives food for Beichun.', 'src': [BC_I, BC_N]},
    'food_tags': [],
    'history': {'text': 'Scientists in Beijing crossed Muscat Hamburg with a very hardy wild Asian vine in 1954. In the 1960s and 1970s, China had few wine grapes, and Beichun filled the gap. For a time, almost all red wine in China came from it. In 1978 it won two big science prizes.', 'src': [BC_N, VIVC9(1086, 'Beichun')]},
    'about': {'text': 'It stands cold, damp weather and disease very well. In the north of China, growers do not have to bury it in winter. Today it is also used as a root for other vines.', 'src': [BC_I, BC_N]},
    'try': [{'id': 'cn-helanshan-dong-lu-pu-tao-jiu', 'why': 'The rules here allow Beihong and Beimei, two grapes of the same family', 'src': [HL_PC]}],
},
'welschriesling': {
    'grown_in': 'Croatia, Hungary, Austria, Slovenia and Romania; also China',
    'say': {'text': 'Welschriesling', 'na': 'Wikipedia and Wiktionary show no pronunciation for this grape name.', 'src': [WWE14]},
    'taste': {'text': 'Yellow pear, gooseberry, white peach and lime. Light and very fresh.', 'src': [SYS14, WFG14]},
    'serving': {'text': '8–10 °C.', 'src': [SYS14]},
    'food': {'text': 'Fish, shellfish, sushi, cured meat and vegetable dishes.', 'src': [SYS14, WFG14]},
    'food_tags': ['seafood', 'vegetables'],
    'history': {'text': 'Nobody knows for sure where it comes from. The German name means “Roman Riesling”. The vine catalogue VIVC gives Italy, and one parent, Coccalona Nera. It reached China in the 1800s.', 'src': [WWE14, VIVC9(13217, 'Welschriesling')]},
    'about': {'text': 'In spite of its name, it is not related to the Riesling of Germany. It has many names: Graševina in Croatia, Olaszrizling in Hungary and Italian Riesling in China. It makes dry, sparkling and very sweet wines.', 'src': [WWE14, WFG14]},
    'try': [{'id': 'hr-slavonija', 'why': 'The most planted white grape of Croatia, at home around Kutjevo', 'src': [WWE14]}, {'id': 'hu-csopak', 'why': 'On Lake Balaton, a classic place for Olaszrizling', 'src': [WWE14]}, {'id': 'cn-helanshan-dong-lu-pu-tao-jiu', 'why': 'Called Italian Riesling in the rules here', 'src': [HL_PC]}],
},
})

# ---- Batch 15: France and Italy, third round ----
from batch15_france_italy import LG_PC as LGP15, AN_PC as ANJ15, CA_PC as CAH15
WPR15 = lambda page, name: S5(f'https://en.wikipedia.org/wiki/{page}', name, 'Wikipedia', 'secondary')
VGR15 = S5('https://vinsdeloire.fr/en/grape-varieties/grolleau', 'Grolleau', 'Vins de Loire (InterLoire)')
VAN15 = S5('https://www.vinsdeloire.fr/en/wine/anjou', 'Anjou', 'Vins de Loire (InterLoire)')
WGR15, WTA15, WCA15 = WPR15('Grolleau_(grape)', 'Grolleau (grape)'), WPR15('Tannat', 'Tannat'), WPR15('Carignan', 'Carignan')
TCT15 = S5('https://tablascreek.com/story/vineyard_and_winemaking/grapes/tannat', 'Tannat', 'Tablas Creek Vineyard (winery, California)', 'secondary')
WFT15 = S5('https://winefolly.com/grapes/tannat/', 'Tannat', 'Wine Folly', 'secondary')
MDH15 = S5('https://www.hachette-vins.com/tout-sur-le-vin/appellations-vins/307/madiran', 'AOC Madiran (in French)', 'Hachette Vins (wine guide)', 'secondary')
SCA15 = S5('https://www.systembolaget.se/225711', 'Carignan Vieilles Vignes 2023 (in Swedish)', 'Systembolaget', 'secondary')
IRC15 = S5('https://www.vins-rhone.com/en/carignan-grape-variety', 'Carignan', 'Inter Rhône')
G.update({
'grolleau-noir': {
    'grown_in': 'Loire Valley, France: Anjou and Touraine',
    'say': {'text': 'Grolleau', 'ipa': '[ɡʁɔlo] (French)', 'easy': 'groh-LOH', 'src': [WGR15]},
    'taste': {'text': 'Soft red fruit. The wine is light, fresh and low in alcohol.', 'src': [VAN15, WGR15]},
    'serving': {'na': 'Not available: no checked source gives a temperature or a glass for Grolleau.', 'src': [VGR15, WGR15]},
    'food': {'text': 'Good before a meal or at a picnic, says the wine body of the Loire.', 'src': [VGR15]},
    'food_tags': [],
    'history': {'text': 'The first records come from the Charente, in the early 1800s. Its name may come from “grolle”, an old French word for crow, because the berries are so dark. In the late 1900s, sweet Rosé d’Anjou made it widely planted.', 'src': [WGR15]},
    'about': {'text': 'One parent is the old white grape Gouais Blanc. It gives a lot of fruit and ripens early. Most of it becomes rosé and sparkling wine. Red Anjou may hold only a little.', 'src': [WGR15, ANJ15, VIVC9(5073, 'Grolleau noir')]},
    'try': [{'id': 'fr-rose-d-anjou', 'why': 'The light rosé that made this grape known', 'src': [VAN15]}, {'id': 'fr-touraine', 'why': 'Rosé from the land where the grape was made popular', 'src': [WGR15]}, {'id': 'fr-cremant-de-loire', 'why': 'It may be part of this sparkling wine', 'src': [WGR15]}],
},
'tannat': {
    'grown_in': 'South-west France and Uruguay',
    'say': {'text': 'Tannat', 'ipa': '[tana] (French)', 'easy': 'tah-NAH', 'src': [WTA15]},
    'taste': {'text': 'Raspberry, plum and black fruit, smoke and spice. Very dark, with a lot of tannin.', 'src': [MDH15, TCT15]},
    'serving': {'text': '16–17 °C for Madiran. Decanting: a grape guide suggests about an hour in a carafe (Wine Folly).', 'src': [MDH15, S5("https://winefolly.com/grapes/tannat/", 'Tannat: how to serve', 'Wine Folly', 'reliable')]},
    'food': {'text': 'Duck, bean stew (cassoulet), game, and sheep’s or blue cheese.', 'src': [MDH15]},
    'food_tags': ['poultry', 'meat', 'cheese'],
    'history': {'text': 'It has grown at the foot of the Pyrenees for centuries. Basque settlers brought it to Uruguay in the 1870s, and there it became the national grape.', 'src': [TCT15, WTA15]},
    'about': {'text': 'Thick skins give the tannin. In 1990, a grower in Madiran began to add tiny amounts of oxygen while making the wine, so that it became softer. Wines from Uruguay are often lighter.', 'src': [WTA15, TCT15]},
    'try': [{'id': 'fr-madiran', 'why': 'The classic home of Tannat', 'src': [MDH15, WTA15]}, {'id': 'fr-irouleguy', 'why': 'Red and rosé from the Basque mountains', 'src': [WTA15]}, {'id': 'fr-cahors', 'why': 'A small part, next to Malbec', 'src': [CAH15]}],
},
'carignan-noir': {
    'grown_in': 'Southern France and Spain; also Sardinia',
    'say': {'text': 'Carignan', 'ipa': '[kaʁiɲɑ̃] (French)', 'easy': 'kah-ree-NYAHN', 'src': [WCA15]},
    'taste': {'text': 'Blackcurrant, blueberry and cherry, with liquorice. Dark and fresh, with clear tannin.', 'src': [SCA15, IRC15]},
    'serving': {'text': '16–18 °C.', 'src': [SCA15]},
    'food': {'text': 'Grilled lamb or beef.', 'src': [SCA15]},
    'food_tags': ['meat'],
    'history': {'text': 'It probably comes from Aragón in Spain and is named after the town of Cariñena. After the vine pest of the 1800s, it spread in France. In 1988 it was the most planted grape of the country. Then the EU paid growers to pull out vines, and many were lost.', 'src': [WCA15]},
    'about': {'text': 'It needs a lot of heat, but it can live with drought and wind. Good wines come from poor, dry hillsides, often from old vines. In Rioja it is called Mazuelo, in Catalonia Samsó or Carinyena, in Sardinia Carignano.', 'src': [IRC15, WCA15]},
    'try': [{'id': 'fr-languedoc', 'why': 'Carignan is part of many red blends here', 'src': [LGP15]}, {'id': 'es-priorat', 'why': 'Strong Spanish reds with Garnacha', 'src': [WCA15]}, {'id': 'it-carignano-del-sulcis', 'why': 'The Carignan of Sardinia', 'src': [WCA15]}],
},
})

VBE15 = S5('https://hachette-vins.com/tout-sur-le-vin/appellations-vins/266/clairette-de-bellegarde', 'AOC Clairette de Bellegarde (in French)', 'Hachette Vins (wine guide)', 'secondary')
IRB15 = S5('https://www.vins-rhone.com/en/clairette-blanche-grape-variety', 'Clairette blanche', 'Inter Rhône')
WCL15, WPE15, WMO15 = WPR15('Clairette_blanche', 'Clairette blanche'), WPR15('Pecorino_(grape)', 'Pecorino (grape)'), WPR15('Montepulciano_(grape)', 'Montepulciano (grape)')
SPE15 = S5('https://www.systembolaget.se/79185', 'Boira Pecorino (in Swedish)', 'Systembolaget', 'secondary')
SMO15 = S5('https://www.systembolaget.se/9494001', 'Cirelli Montepulciano d’Abruzzo 2025 (in Swedish)', 'Systembolaget', 'secondary')
ABR15 = S5('https://aisitalia.it/Disciplinari/Abruzzo/DOC/Abruzzo.pdf', 'Disciplinare di produzione: Abruzzo (in Italian)', 'Associazione Italiana Sommelier', 'reliable')
CER15 = S5('https://www.masaf.gov.it/flex/cm/pages/ServeBLOB.php/L/IT/IDPagina/4625', 'Cerasuolo d’Abruzzo, rule books of Italian wines (in Italian)', 'MASAF, Italian Ministry of Agriculture')
MAB15 = S5('https://aisitalia.it/Disciplinari/Abruzzo/DOC/Montepulciano%20d%27Abruzzo.pdf', 'Disciplinare di produzione: Montepulciano d’Abruzzo (in Italian)', 'Associazione Italiana Sommelier', 'reliable')
G.update({
'clairette-blanche': {
    'grown_in': 'Southern France: Rhône, Languedoc and Provence',
    'say': {'text': 'Clairette', 'ipa': '[klɛʁɛt] (French)', 'easy': 'kleh-RET', 'src': [WCL15]},
    'taste': {'text': 'Apple, lime blossom, fennel, apricot and peach. Round, with low acidity and a slightly bitter end.', 'src': [IRB15, VBE15]},
    'serving': {'text': '8–10 °C for Clairette de Bellegarde.', 'src': [VBE15]},
    'food': {'text': 'Shellfish, fish in sauce, and goat’s cheese.', 'src': [VBE15]},
    'food_tags': ['seafood', 'cheese'],
    'history': {'text': 'It is one of the oldest grapes of southern France. The underside of its leaves has white hairs, and the name comes from there. It was often used to make vermouth, a wine with herbs.', 'src': [IRB15, WCL15]},
    'about': {'text': 'It likes dry land. The wine is high in alcohol and low in acidity, so growers often mix it with fresher grapes. Clairette de Bellegarde is made from Clairette alone.', 'src': [WCL15, VBE15]},
    'try': [{'id': 'fr-clairette-de-bellegarde', 'why': 'Dry white wine from Clairette alone', 'src': [VBE15]}, {'id': 'fr-clairette-du-languedoc', 'why': 'Mostly dry, sometimes sweet', 'src': [S5('https://www.hachette-vins.com/tout-sur-le-vin/appellations-vins/267/clairette-du-languedoc', 'AOC Clairette du Languedoc (in French)', 'Hachette Vins (wine guide)', 'secondary')]}, {'id': 'fr-chateauneuf-du-pape', 'why': 'One of the white grapes in a famous blend', 'src': [WCL15]}],
},
'pecorino': {
    'grown_in': 'Central Italy: Marche and Abruzzo',
    'say': {'text': 'Pecorino', 'ipa': '/pe.koˈri.no/ (Italian)', 'easy': 'peh-koh-REE-noh', 'src': [WIKT5('pecorino')]},
    'taste': {'text': 'Pear, peach, almond, white flowers and citrus.', 'src': [SPE15]},
    'serving': {'text': '8–10 °C.', 'src': [SPE15]},
    'food': {'text': 'Fish, shellfish, salads, and pasta with tomato.', 'src': [SPE15]},
    'food_tags': ['seafood', 'vegetables', 'pasta'],
    'history': {'text': 'It is an old grape from the hills around Arquata del Tronto in the Marche. In the 1980s, the grower Guido Cocci Grifoni began to use it widely. In 1997, Luigi Cataldi Madonna was the first in Abruzzo to print its name on a label.', 'src': [WPE15]},
    'about': {'text': 'The name is like that of the sheep’s cheese. People say that sheep (“pecore”) liked to eat the grapes. In 2000, only 87 hectares were left in Italy.', 'src': [WPE15]},
    'try': [{'id': 'it-offida', 'why': 'Here Pecorino is at least 85% of the wine', 'src': [WPE15]}, {'id': 'it-abruzzo', 'why': 'The rules allow a wine named after Pecorino', 'src': [ABR15]}, {'id': 'it-falerio', 'why': 'Another white of the Marche with Pecorino', 'src': [WPE15]}],
},
'montepulciano': {
    'grown_in': 'Central Italy: Abruzzo and the Marche',
    'say': {'text': 'Montepulciano', 'ipa': '[ˌmontepulˈtʃaːno] (Italian)', 'easy': 'mon-teh-pool-CHAH-noh', 'src': [WMO15]},
    'taste': {'text': 'Dark cherry, raspberry and blueberry, with spice and liquorice. Deep colour and soft acidity.', 'src': [SMO15, WMO15]},
    'serving': {'text': '16–18 °C.', 'src': [SMO15]},
    'food': {'text': 'Pork, lamb, pizza and vegetable dishes.', 'src': [SMO15]},
    'food_tags': ['meat', 'vegetables'],
    'history': {'text': 'The grape has the name of a town in Tuscany, but it probably comes from Abruzzo. Many people took it for Sangiovese, until DNA tests showed that they are different.', 'src': [WMO15]},
    'about': {'text': 'Do not mix it up with Vino Nobile di Montepulciano: that Tuscan wine is made mostly from Sangiovese. The grape ripens late, so it is rare in the cool north. In Abruzzo it also gives a pink wine, Cerasuolo.', 'src': [WMO15, CER15]},
    'try': [{'id': 'it-montepulciano-d-abruzzo', 'why': 'The best-known red from this grape', 'src': [MAB15]}, {'id': 'it-rosso-conero', 'why': 'Red from the Marche, near the sea', 'src': [WMO15]}, {'id': 'it-cerasuolo-d-abruzzo', 'why': 'The pink wine of Abruzzo', 'src': [CER15]}],
},
})

WNE15, WSU15, WTR15 = WPR15('Negroamaro', 'Negroamaro'), WPR15('Susumaniello', 'Susumaniello'), WPR15('Uva_di_Troia', 'Uva di Troia')
SNE15 = S5('https://www.systembolaget.se/9024401', 'L’Archetipo Niuru Maru Negroamaro 2024 (in Swedish)', 'Systembolaget', 'secondary')
SMS15 = S5('https://sanmarzano.wine/technical-sheet/talo-susumaniello_eng.pdf', 'Talò Susumaniello, Salento IGP: technical sheet', 'San Marzano (producer)', 'secondary')
SMN15 = S5('https://sanmarzano.wine/technical-sheet/talo-nero-di-troia_eng.pdf', 'Talò Nero di Troia, Puglia IGP: technical sheet', 'San Marzano (producer)', 'secondary')
GRO15 = S5('https://www.gamberorossointernational.com/?p=370231', 'A full Susumaniello experience', 'Gambero Rosso International', 'secondary')
TTS15 = S5('https://www.tastingtable.com/1142475/susumaniello-is-the-italian-wine-variety-youre-likely-missing-out-on', 'Susumaniello, the Italian wine variety', 'Tasting Table', 'secondary')
DIS15 = lambda path, name: S5(f'https://aisitalia.it/Disciplinari/Puglia/{path}.pdf', f'Disciplinare di produzione: {name} (in Italian)', 'Associazione Italiana Sommelier', 'reliable')
SAL15, BRI15 = DIS15('DOC/Salice%20Salentino', 'Salice Salentino'), DIS15('DOC/Brindisi', 'Brindisi')
TDO15 = DIS15('DOC/Negroamaro%20di%20Terra%20d%27Otranto', 'Negroamaro di Terra d’Otranto')
CDN15, CDR15 = DIS15('DOCG/Castel%20del%20Monte%20Nero%20di%20Troia%20Riserva', 'Castel del Monte Nero di Troia Riserva'), DIS15('DOCG/Castel%20del%20Monte%20Rosso%20Riserva', 'Castel del Monte Rosso Riserva')
PUG15 = S5('https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/24816', 'Puglia: single document (in Italian)', 'European Commission, DG AGRI (eAmbrosia)')
G.update({
'negro-amaro': {
    'grown_in': 'Puglia, in the south of Italy, most of all in Salento',
    'say': {'na': 'no checked source gives the sound of Negroamaro.', 'src': [WNE15]},
    'taste': {'text': 'Raspberry, strawberry, cherry, violet, herbs and blood orange. Often earthy, with a bitter touch.', 'src': [SNE15, WNE15]},
    'serving': {'text': '16–18 °C.', 'src': [SNE15]},
    'food': {'text': 'Lamb, beef and vegetarian dishes.', 'src': [SNE15]},
    'food_tags': ['meat', 'vegetables'],
    'history': {'text': '“Negro” means black. “Amaro” may mean bitter, or it may come from “mavro”, the Greek word for black. The grape could be thousands of years old here, but nobody knows for sure.', 'src': [WNE15]},
    'about': {'text': 'The grapes have thick, black-violet skins and stand heat and drought well. It is often mixed with Malvasia Nera, which adds scent. It also gives rosé.', 'src': [WNE15]},
    'try': [{'id': 'it-salice-salentino', 'why': 'The best-known name: at least 75% Negroamaro in the red', 'src': [SAL15]}, {'id': 'it-negroamaro-di-terra-d-otranto', 'why': 'At least 90% Negroamaro', 'src': [TDO15]}, {'id': 'it-brindisi', 'why': 'Red and rosé with at least 70% Negroamaro', 'src': [BRI15]}],
},
'susumaniello': {
    'grown_in': 'Puglia, in the south of Italy, mostly near Brindisi',
    'say': {'na': 'no checked source gives the sound of Susumaniello.', 'src': [WSU15]},
    'taste': {'text': 'Flowers, fruit, spice and light balsamic notes. Deep, bright red, with clear tannin and pleasant acidity.', 'src': [SMS15]},
    'serving': {'text': '16–18 °C.', 'src': [SMS15]},
    'food': {'text': 'Roast veal, light braised meat, lasagna, pasta with meat sauce, and medium-aged cheese.', 'src': [SMS15]},
    'food_tags': ['meat', 'pasta', 'cheese'],
    'history': {'text': 'For a long time it only gave colour to blends. In 1999, the Rubino family began to work with a few old rows of it near Brindisi. Their first wine from this grape alone was sold in 2001.', 'src': [GRO15, TTS15, S5('https://www.gamberorossointernational.com/?p=373317', 'Tenute Rubino and the Susumaniello', 'Gambero Rosso International', 'secondary')]},
    'about': {'text': 'The name is linked to the word for a little donkey: people say the vine carried as many grapes as a loaded donkey. It ripens late. It also gives rosé and sparkling wine.', 'src': [WSU15, TTS15, GRO15]},
    'try': [{'id': 'it-brindisi', 'why': 'The rules allow a wine with at least 85% Susumaniello', 'src': [BRI15]}, {'id': 'it-salento', 'why': 'Reds named after the grape', 'src': [SMS15]}, {'id': 'it-puglia', 'why': 'Red and rosé named after the grape', 'src': [PUG15]}],
},
'uva-di-troia': {
    'grown_in': 'Puglia, in the south of Italy, around Andria, Barletta and Bari',
    'say': {'na': 'no checked source gives the sound of Nero di Troia.', 'src': [WTR15]},
    'taste': {'text': 'Violet, cherry, blackberry, coriander, black pepper and liquorice. Firm but elegant tannin, and fresh acidity.', 'src': [SMN15]},
    'serving': {'text': '16–18 °C.', 'src': [SMN15]},
    'food': {'text': 'Lasagna, pasta with meat sauce, stewed veal, grilled steak and medium-aged cheese.', 'src': [SMN15]},
    'food_tags': ['pasta', 'meat', 'cheese'],
    'history': {'text': 'The name probably comes from Troia, a town near Foggia. A legend says that the Greek hero Diomedes founded the town after the fall of ancient Troy.', 'src': [WTR15]},
    'about': {'text': 'Uva di Troia and Nero di Troia are the same grape. It grows on many kinds of soil and stands the heat of Puglia well. It can stand alone or join Montepulciano and Sangiovese.', 'src': [WTR15]},
    'try': [{'id': 'it-castel-del-monte-nero-di-troia-riserva', 'why': 'At least 90% Nero di Troia', 'src': [CDN15]}, {'id': 'it-castel-del-monte-rosso-riserva', 'why': 'At least 65% Nero di Troia', 'src': [CDR15]}, {'id': 'it-barletta', 'why': 'A red where this grape leads', 'src': [WTR15]}],
},
})

INS16 = S5('https://argentina.gob.ar/sites/default/files/2018/10/anuario_superficie_2024.pdf', 'Informe anual de superficie 2024 (in Spanish)', 'Instituto Nacional de Vitivinicultura (INV), Argentina')
IVP16 = S5('https://www.argentina.gob.ar/sites/default/files/informe_variedad_pedro_gimenez_.pdf', 'Pedro Giménez: grape report (in Spanish)', 'Instituto Nacional de Vitivinicultura (INV), Argentina')
IVM16 = S5('https://www.argentina.gob.ar/sites/default/files/moscatel_rosado.pdf', 'Moscatel Rosado: grape report (in Spanish)', 'Instituto Nacional de Vitivinicultura (INV), Argentina')
PAR16 = S5('https://www.argentina.gob.ar/sites/default/files/identity_and_parentage_of_some_south_american_grapevine_cultivars_present_in_argentina.pdf', 'Identity and parentage of some South American grapevine cultivars present in Argentina', 'Aliquó and others, 2017 (copy on the site of the Argentine government)', 'scholarly')
MAR16 = S5('https://dutchwineapprentice.com/review/pedro-ximenez-2021-martino-wines/', 'Martino Wines, white from the Uco Valley 2021', 'Dutch Wine Apprentice', 'secondary')
NKD16 = S5('https://us.nakedwines.com/wines/mauricio-lorca-moscatel-rosado-2020', 'Mauricio Lorca Moscatel Rosado 2020', 'Naked Wines', 'secondary')
JAM16 = S5('https://jamaicaobserver.com/food/criolla-argentinas-historical-native-variety', 'Criolla: Argentina’s historical native variety', 'Jamaica Observer', 'secondary')
WKT16 = lambda w: S5(f'https://en.wiktionary.org/wiki/{w}', f'“{unquote(w)}”, pronunciation', 'Wiktionary (CC BY-SA 4.0)', 'reliable')
G.update({
'criolla-grande-sanjuanina': {
    'grown_in': 'Argentina, almost all of it in Mendoza (11,322 of 11,695 ha)',
    'say': {'text': 'Criolla Grande', 'ipa': '/ˈkɾjoʝa ˈɡɾande/', 'easy': 'kree-OH-yah GRAHN-day', 'src': [WKT16('criolla'), WKT16('grande')]},
    'taste': {'na': 'the checked sources describe blends, but not the taste of this grape alone.', 'src': [JAM16, VAR10]},
    'serving': {'na': 'no checked source gives a serving temperature for Criolla Grande.', 'src': [JAM16, VAR10]},
    'food': {'na': 'no checked source names dishes for Criolla Grande.', 'src': [JAM16, VAR10]},
    'history': {'text': 'It was born in Argentina. Its parents came with the Spanish: Listán Prieto, which Argentina calls Criolla Chica, and Muscat of Alexandria. For a long time it was a main grape for everyday wine. Now it is shrinking: from 2015 to 2024 it lost 4,140 hectares, more than any other wine grape in Mendoza.', 'src': [PAR16, VIVC9(3241, 'Criolla Grande Sanjuanina'), INS16]},
    'about': {'text': 'The big bunches have pink grapes, so it can give white, rosé or light red wine. It often grows side by side with Cereza, and the two are mixed. The catalogue VIVC lists the skin as dark; the Argentine wine institute lists it as pink.', 'src': [JAM16, INS16, VIVC9(3241, 'Criolla Grande Sanjuanina')]},
    'try': [{'id': 'ar-mendoza', 'why': 'Home of almost all of it', 'src': [INS16]}, {'id': 'ar-san-juan', 'why': 'A smaller share, 345 hectares', 'src': [INS16]}],
},
'pedro-gimenez': {
    'grown_in': 'Argentina: Mendoza (6,417 ha) and San Juan (1,925 ha)',
    'say': {'text': 'Giménez', 'ipa': '/xiˈmenes/', 'easy': 'hee-MEH-ness', 'src': [WKT16('Gim%C3%A9nez')]},
    'taste': {'text': 'White flowers, citrus and green apple. Light and fresh, with a slightly bitter touch.', 'src': [MAR16]},
    'serving': {'na': 'no checked source gives a serving temperature for a wine from this grape alone.', 'src': [MAR16, IVP16]},
    'food': {'text': 'Light fish dishes and vegetables, or on its own before a meal.', 'src': [MAR16]},
    'food_tags': ['seafood', 'veg'],
    'history': {'text': 'People long mixed it up with Pedro Ximénez, the sherry grape of Spain. DNA tests showed that the two are different grapes. This one was born in South America from Muscat of Alexandria and Criolla Chica.', 'src': [IVP16, VIVC9(24977, 'Pedro Giménez')]},
    'about': {'text': 'It is the most planted white wine grape in Argentina, with 8,413 hectares. It gives big crops and mostly goes into simple white wine. Some labels still write “Pedro Ximénez”. The planted area is getting smaller.', 'src': [IVP16, INS16, MAR16]},
    'try': [{'id': 'ar-mendoza', 'why': 'Three quarters of it grows here', 'src': [INS16]}, {'id': 'ar-san-juan', 'why': 'The most planted white grape of the province', 'src': [INS16]}],
},
'moscatel-rosado': {
    'also_called': 'Moscatel Rosada; Moscatel Rosada de Talca (Chile); Rosada del Perú (Peru)',
    'grown_in': 'Argentina, almost all of it in Mendoza (4,253 of 4,357 ha)',
    'say': {'text': 'Rosada', 'ipa': '/roˈsada/', 'easy': 'roh-SAH-dah', 'src': [WKT16('rosada')]},
    'taste': {'text': 'A strong, flowery Muscat scent. One white wine from Mendoza tastes of peach and pear and is light and refreshing.', 'src': [IVM16, NKD16]},
    'serving': {'na': 'no checked source gives a serving temperature for Moscatel Rosado.', 'src': [IVM16, NKD16]},
    'food': {'text': 'Sweet things with nuts: an almond, ricotta and lemon tart, or a hazelnut macaroon.', 'src': [NKD16]},
    'history': {'text': 'An old grape of South America. One parent is Muscat of Alexandria; the other is not known. In Chile it is one of the grapes allowed for pisco, a strong drink made from wine.', 'src': [PAR16, VIVC9(8040, 'Moscatel Rosado')]},
    'about': {'text': 'The big, tight bunches have pink grapes with a hard skin. People eat them fresh, but most go into simple wine. The vine cannot set fruit alone: it needs other vines nearby. In Mendoza it often grows mixed with Criolla Grande, Cereza and Pedro Giménez.', 'src': [IVM16]},
    'try': [{'id': 'ar-mendoza', 'why': 'Home of almost all of it', 'src': [INS16]}],
},
})

IVA16 = S5('https://www.argentina.gob.ar/sites/default/files/2018/10/ancellotta_2022.pdf', 'Ancellotta: grape report 2022 (in Spanish)', 'Instituto Nacional de Vitivinicultura (INV), Argentina')
ANV16 = S5('https://www.vinerra.com/education/wines/ancellotta-an-in-depth-wine-profile', 'Ancellotta: an in-depth wine profile', 'Vinerra', 'secondary')
ANW16 = S5('https://en.wikipedia.org/wiki/Ancellotta', 'Ancellotta', 'Wikipedia', 'secondary')
EMI16 = S5('https://www.alice.cnptia.embrapa.br/alice/bitstream/doc/543122/1/101652008p.6390.pdf', 'Grape varieties for wine and juice (in Portuguese)', 'Embrapa Uva e Vinho')
ISW16 = S5('https://en.wikipedia.org/wiki/Isabella_(grape)', 'Isabella (grape)', 'Wikipedia', 'secondary')
ISF16 = S5('https://lifeinitaly.com/?p=98819', 'Fragolino wine', 'Life in Italy', 'secondary')
NIW16 = S5('https://en.wikipedia.org/wiki/Niagara_(grape)', 'Niagara (grape)', 'Wikipedia', 'secondary')
NID16 = S5('https://shopsenecawine.com/pages/widmer-lake-niagara-white', 'Widmer Lake Niagara White', 'Seneca Wine and Liquor, New York', 'secondary')
CGC16 = S5('https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/1186413/1/Cap12-IGCampanha-toniettoEtal.pdf', 'Rule book of the wines of Campanha Gaúcha (in Portuguese)', 'Embrapa Uva e Vinho')
G.update({
'ancellotta': {
    'grown_in': 'Emilia-Romagna in Italy, and Argentina (2,429 ha)',
    'say': {'text': 'Ancellotta', 'na': 'The checked pages show no pronunciation for this grape name.', 'src': [ANW16, ANV16]},
    'taste': {'text': 'Plum, blackberry and blueberry, with violets and a little spice. Very dark, with ripe tannins and low acidity.', 'src': [ANV16]},
    'serving': {'text': 'About 18 °C, in a large red-wine glass.', 'src': [ANV16]},
    'food': {'text': 'Steak, slow-cooked meat, sausage casserole, lasagne, or old Parmesan cheese.', 'src': [ANV16]},
    'food_tags': ['meat', 'pork', 'pasta', 'cheese'],
    'history': {'text': 'An old grape of Emilia, in the north of Italy. It is said to be named after the Lancellotti family. In Argentina the planted area grew more than five times in Mendoza in about ten years.', 'src': [ANV16, IVA16]},
    'about': {'text': 'Winemakers use it like ink: a small part makes a pale red wine dark. In Italy it goes into some kinds of Lambrusco. In Brazil and Argentina some wineries also bottle it alone.', 'src': [ANW16, ANV16, IVA16]},
    'try': [{'id': 'it-reggiano', 'why': 'Lambrusco country; the rules allow this grape', 'src': [ANW16]}, {'id': 'ar-mendoza', 'why': 'Most of the Argentine vines, 2,043 hectares in 2022', 'src': [IVA16]}, {'id': 'br-campanha-gaucha', 'why': 'On the list of allowed grapes', 'src': [CGC16]}],
},
'isabella': {
    'also_called': 'Isabel (Brazil); Uva Fragola, “strawberry grape” (Italy)',
    'grown_in': 'Southern Brazil, above all Rio Grande do Sul',
    'say': {'text': 'Isabella', 'ipa': '/ɪzəˈbɛlə/ (English)', 'easy': 'iz-uh-BEL-uh', 'src': [WKT16('Isabella')]},
    'taste': {'text': 'Strawberry and fresh grape juice, often a little sweet. This special taste is typical of American grapes.', 'src': [ISF16, EMI16]},
    'serving': {'na': 'no reliable checked source gives a serving temperature for Isabella.', 'src': [ISF16, EMI16]},
    'food': {'na': 'no reliable checked source names dishes for Isabella.', 'src': [ISF16, EMI16]},
    'history': {'text': 'It was found in South Carolina before 1800, a natural cross of a wild American vine and a European one. DNA tests show that the European parent is Petit Meslier. It came to the south of Brazil around 1840, and Brazilian wine was built on it.', 'src': [EMI16, ISW16, VIVC9(5560, 'Isabella')]},
    'about': {'text': 'In Brazil it gives grape juice, simple red wine and table grapes. In Italy, Fragolino was made from it, and in Austria, Uhudler. France has not allowed new vines of it since the 1930s.', 'src': [EMI16, ISW16, ISF16]},
    'try': [{'id': 'br-serra-gaucha', 'why': 'The first grape of the Italian settlers', 'src': [EMI16]}, {'id': 'ar-colonia-caroya', 'why': 'A corner of Argentina where it is common', 'src': [INS16]}],
},
'niagara': {
    'also_called': 'Niágara Branca (Brazil); White Concord',
    'grown_in': 'New York State and other parts of the United States, southern Brazil and Japan',
    'say': {'text': 'Niagara', 'ipa': '/naɪˈæɡ(ə)ɹə/ (English)', 'easy': 'nye-AG-ruh', 'src': [WKT16('Niagara')]},
    'taste': {'text': 'Like fresh green grapes and white grape juice, with a little apple or pear. Often semi-sweet, with low acidity.', 'src': [NID16]},
    'serving': {'text': 'Well chilled, about 7–10 °C, says a wine shop in New York State. No special glass is needed.', 'src': [NID16]},
    'food': {'text': 'Fresh fruit with Brie or Cheddar, sweet-and-sour chicken, spicy food, or a fruit tart.', 'src': [NID16]},
    'food_tags': ['cheese', 'poultry'],
    'history': {'text': 'It was bred in Niagara County, New York, in 1868, from Concord and Cassady. It came to São Paulo in Brazil in 1894.', 'src': [EMI16, VIVC9(8537, 'Niagara')]},
    'about': {'text': 'A white American grape. It is the leading green grape of the United States for juice, jam, wine and the table. In Brazil the white kind mostly becomes wine. A pink kind, Niágara Rosada, is a popular table grape there.', 'src': [NIW16, EMI16]},
    'try': [{'id': 'us-finger-lakes', 'why': 'Home of a well-known semi-sweet Niagara', 'src': [NID16]}, {'id': 'jp-hokkaido', 'why': 'The rules of this Japanese area allow it', 'src': [HK_PC]}],
},
})

GOX16 = S5('https://connectamericas.com/sites/default/files/company_files/Uva%20goethe.pdf', 'Uva Goethe: brochure (in Portuguese)', 'ProGoethe, the association of Goethe growers', 'reliable')
GOC16 = S5('https://blogs.correiobraziliense.com.br/lianasabo/a-uva-que-so-santa-catarina-tem/', 'The grape that only Santa Catarina has (in Portuguese)', 'Correio Braziliense', 'secondary')
GOW16 = S5('https://en.wikipedia.org/wiki/Goethe_(grape)', 'Goethe (grape)', 'Wikipedia', 'secondary')
ABW16 = S5('https://en.wikipedia.org/wiki/Alicante_Bouschet', 'Alicante Bouschet', 'Wikipedia', 'secondary')
ALM16 = S5('https://denominacion-origen-almansa.com/en/garnacha-tintorera-2/', 'Garnacha Tintorera', 'Denominación de Origen Almansa')
PEN16 = S5('https://guiapenin.wine/en-garnacha-tintorera', 'Garnacha Tintorera', 'Guía Peñín', 'secondary')
SIL16 = S5('https://www.winemonthclub.com/sillares-almansa-garnacha-tintorera-2017', 'Sillares Almansa Garnacha Tintorera 2017', 'Wine of the Month Club', 'secondary')
ICE16 = S5('https://www.argentina.gob.ar/sites/default/files/cereza.pdf', 'Cereza: grape report (in Spanish)', 'Instituto Nacional de Vitivinicultura (INV), Argentina')
SAC16 = S5('https://southamericawineguide.com/a-guide-to-the-cereza-grape-variety-wines/', 'A guide to the Cereza grape variety and wines', 'South America Wine Guide', 'secondary')
CSU16 = S5('https://winereviewonline.com/?p=290141', 'Cara Sucia Cereza 2019, Mendoza', 'Wine Review Online', 'secondary')
WOC16 = S5('https://www.winesofchile.org/winegrowing-regions/', 'Winegrowing Regions', 'Wines of Chile')
G.update({
'goethe': {
    'grown_in': 'The south of Santa Catarina, Brazil (about 55 ha)',
    'say': {'text': 'Goethe', 'ipa': '/ˈɡe.t͡ʃi/ (Brazilian Portuguese)', 'easy': 'GEH-chee', 'src': [WKT16('Goethe')]},
    'taste': {'text': 'White wine with peach, passion fruit and pineapple, and some flowers and citrus. Light and fresh.', 'src': [GOX16]},
    'serving': {'na': 'no checked source gives a serving temperature for Goethe.', 'src': [GOX16, GOC16]},
    'food': {'text': 'Seafood, white meat and cheese, or Thai, Japanese and Indian food. The sparkling kind goes with sweets.', 'src': [GOX16]},
    'food_tags': ['seafood', 'poultry', 'cheese'],
    'history': {'text': 'Edward Rogers of Salem, Massachusetts, bred it in the 1850s from the American vine Carter and the European grape Schiava Grossa. It is named after the German poet. It reached Urussanga in Brazil in 1893. In 2012 its home became a protected wine name.', 'src': [GOW16, GOX16, VIVC9(4851, 'Goethe')]},
    'about': {'text': 'The grapes are green to pink, with a thin skin. In the 20th century it almost disappeared, because coal mining took over the area. Growers have brought it back. Slow Food lists it as a rare food to protect.', 'src': [GOX16, GOC16]},
    'try': [{'id': 'br-vales-da-uva-goethe', 'why': 'The protected area named after this grape', 'src': [GOX16]}],
},
'alicante-henri-bouschet': {
    'also_called': 'Tintorera (Chile); Garnacha Tintorera (Spain)',
    'grown_in': 'Spain, southern Portugal, and a little in Chile and Argentina',
    'say': {'text': 'Alicante Bouschet', 'ipa': '/alikɑ̃t buʃɛ/ (French)', 'easy': 'ah-lee-KAHNT boo-SHEH', 'src': [ABW16]},
    'taste': {'text': 'Very dark. Ripe black fruit, sometimes like jam, with a full, firm body.', 'src': [PEN16]},
    'serving': {'text': 'One Spanish wine from this grape: 13–16 °C.', 'src': [SIL16]},
    'food': {'text': 'Red meat, grilled, fried or roasted; sausages; and half-aged cheese.', 'src': [ALM16]},
    'food_tags': ['meat', 'pork', 'cheese'],
    'history': {'text': 'Henri Bouschet bred it in France from Petit Bouschet and Garnacha. The vine catalogue VIVC gives the year 1855; growers have planted it since 1866. They liked its big crops and dark juice. During Prohibition, much of it travelled by train from California to the East Coast, for wine made at home.', 'src': [ABW16, VIVC9(304, 'Alicante Henri Bouschet')]},
    'about': {'text': 'One of the few wine grapes with red flesh, not only a red skin. That is why the Spanish name means “the one that dyes”. For long it only gave colour to other wines. Today Almansa in Spain and Alentejo in Portugal bottle it alone too.', 'src': [ALM16, PEN16, ABW16]},
    'try': [{'id': 'es-almansa', 'why': 'Here it is the main grape', 'src': [ALM16]}, {'id': 'pt-alentejo', 'why': 'Its best-known home in Portugal', 'src': [ABW16]}, {'id': 'cl-valle-del-itata', 'why': 'Tintorera from the south of Chile', 'src': [WOC16]}],
},
'cereza': {
    'grown_in': 'Argentina: Mendoza (12,706 ha) and San Juan (9,748 ha)',
    'say': {'text': 'Cereza', 'ipa': '/seˈɾesa/', 'easy': 'seh-REH-sah', 'src': [WKT16('cereza')]},
    'taste': {'text': 'One light red from Mendoza: strawberry, rose and dried herbs. Light and juicy, with soft tannins.', 'src': [CSU16]},
    'serving': {'text': 'A little chilled, above all with spicy food. No checked source gives a number in degrees.', 'src': [CSU16]},
    'food': {'text': 'Spicy food of all kinds.', 'src': [CSU16]},
    'history': {'text': 'It was born in South America from two of the first grapes the Spanish brought: Muscat of Alexandria and Listán Prieto. In the 1980s Argentina had more than 40,000 hectares of it. In 2024 there were 23,803.', 'src': [SAC16, INS16, VIVC9(2390, 'Cereza')]},
    'about': {'text': 'The name is Spanish for cherry. The big, loose bunches have pink grapes, so the wine is white or rosé, rarely light red. The vine is strong and stands dry, salty soil. Most of it becomes simple wine and grape juice, and the name is almost never on a label. The catalogue VIVC lists the skin as dark.', 'src': [SAC16, ICE16, VIVC9(2390, 'Cereza')]},
    'try': [{'id': 'ar-san-juan', 'why': 'The most planted grape of the province', 'src': [INS16]}, {'id': 'ar-mendoza', 'why': 'More than half of it grows here', 'src': [INS16]}],
},
})

# T2-2 (22 Dec 2026): nine grapes, in three parts
WF_ = lambda slug, name: S5(f'https://winefolly.com/grapes/{slug}/', f'{name}: taste and how to serve', 'Wine Folly', 'secondary')
DWI_PB = S5('https://www.winesofgermany.com/our-wine/grape-varieties/grape-variety/110/pinot-blanc', 'Pinot Blanc', 'German Wine Institute (DWI)')
DWI_MT = S5('https://winesofgermany.com/our-wine/grape-varieties/grape-variety/104/m%C3%BCller-thurgau', 'Müller-Thurgau', 'German Wine Institute (DWI)')
DWI_PO = S5('https://www.winesofgermany.com/our-wine/grape-varieties/grape-variety/91/portugieser', 'Portugieser', 'German Wine Institute (DWI)')
WSTR_MT = S5('https://www.weinstrasse.com/en/highlights/wine/wines-and-grape-varieties/mueller-thurgau/', 'Müller-Thurgau in South Tyrol', 'weinstrasse.com, South Tyrol travel guide', 'secondary')
PBW = S5('https://en.wikipedia.org/wiki/Pinot_blanc', 'Pinot blanc', 'Wikipedia', 'secondary')
MTW = S5('https://en.wikipedia.org/wiki/M%C3%BCller-Thurgau', 'Müller-Thurgau', 'Wikipedia', 'secondary')
POW = S5('https://en.wikipedia.org/wiki/Blauer_Portugieser', 'Blauer Portugieser', 'Wikipedia', 'secondary')
POS = S5('https://www.fondazioneslowfood.com/en/?p=108083', 'Blauer Portugieser, Ark of Taste', 'Slow Food Foundation for Biodiversity', 'reliable')
G.update({
'pinot-blanc': {
    'also_called': 'Weißburgunder (Germany, Austria); Pinot Bianco (Italy)',
    'grown_in': 'Germany (6,318 ha), France, Italy, Austria, Switzerland and Slovenia',
    'say': {'text': 'Pinot Blanc', 'ipa': '[pino blɑ̃] (French)', 'easy': 'pee-noh BLAHN', 'src': [WP5('Pinot_blanc', 'Pinot blanc')]},
    'taste': {'text': 'Apple, pear and citrus, with a quiet nutty scent. Dry and fresh, light to full in body.', 'src': [DWI_PB, WF_('pinot-blanc', 'Pinot Blanc')]},
    'serving': {'text': 'About 7–12 °C, in a white-wine glass. No decanting.', 'src': [WF_('pinot-blanc', 'Pinot Blanc')]},
    'food': {'text': 'Fish and seafood, chicken, veal, pork, soft cheese, or a salad with a cream dressing. Wines aged in oak also suit lamb.', 'src': [DWI_PB, WF_('pinot-blanc', 'Pinot Blanc')]},
    'food_tags': ['seafood', 'poultry', 'pork', 'cheese', 'meat'],
    'history': {'text': 'A colour change of Pinot Noir: one branch of a dark-grape vine began to give white grapes. It belongs to the old Pinot family of Burgundy.', 'src': [DWI_PB, PBW, VIVC9(9272, 'Pinot Blanc')]},
    'about': {'text': 'In Germany its area has almost doubled since 2001. In Alsace it is often mixed with Auxerrois, and it is a main grape of the sparkling Crémant d’Alsace. Most bottles are for drinking within about three years.', 'src': [DWI_PB, PBW, WF_('pinot-blanc', 'Pinot Blanc')]},
    'try': [{'id': 'de-baden', 'why': 'More of it than any other German region: 1,660 hectares', 'src': [DWI_PB]}, {'id': 'fr-alsace', 'why': 'Home of most of the French vines', 'src': [PBW]}, {'id': 'de-pfalz', 'why': 'Known, with Baden, for the most powerful German ones', 'src': [PBW]}],
},
'mueller-thurgau-weiss': {
    'also_called': 'Rivaner (often used for the dry, light style)',
    'grown_in': 'Germany (10,738 ha), and Austria, the Czech Republic, Hungary, Luxembourg and northern Italy',
    'say': {'text': 'Müller-Thurgau', 'ipa': '/ˌm(j)ʊlər ˈtʊərɡaʊ/ (English)', 'easy': 'MUUL-er TOOR-gow', 'src': [WP5('M%C3%BCller-Thurgau', 'Müller-Thurgau')]},
    'taste': {'text': 'Flowers, apple and pear, with a light Muscat scent. Soft, with mild acidity.', 'src': [DWI_MT, WSTR_MT]},
    'serving': {'text': 'In South Tyrol: 10–12 °C.', 'src': [WSTR_MT]},
    'food': {'text': 'Light dishes: asparagus, starters, and boiled or roast fish. Also good before a meal.', 'src': [WSTR_MT]},
    'food_tags': ['seafood', 'veg'],
    'history': {'text': 'Hermann Müller, a scientist from Thurgau in Switzerland, bred it at Geisenheim in Germany. The German Wine Institute gives the year 1882; the vine catalogue VIVC gives 1883. For long people thought it came from Riesling and Silvaner. DNA tests show Riesling and Madeleine Royale.', 'src': [DWI_MT, MTW, VIVC9(8141, 'Müller-Thurgau')]},
    'about': {'text': 'It ripens early and gives big crops. In the 1970s it was the most planted grape in Germany. Today it is the second white grape there, after Riesling. Drink it young, within two or three years.', 'src': [DWI_MT, MTW, WSTR_MT]},
    'try': [{'id': 'de-franken', 'why': '1,375 hectares grow here', 'src': [DWI_MT]}, {'id': 'de-baden', 'why': 'Second in Germany, with 2,160 hectares', 'src': [DWI_MT]}, {'id': 'it-alto-adige', 'why': 'A fresh style from the mountains', 'src': [WSTR_MT]}],
},
'portugieser-blau': {
    'also_called': 'Portugieser; Kékoportó (old name in Hungary); Vöslauer (Austria)',
    'grown_in': 'Germany (2,196 ha), Austria, Hungary, and also Croatia, the Czech Republic and Slovenia',
    'say': {'text': 'Portugieser', 'na': 'The checked pages show no pronunciation for this grape name.', 'src': [DWI_PO, POW]},
    'taste': {'text': 'Redcurrant, raspberry, strawberry and sour cherry, with a little pepper. A light red with few tannins.', 'src': [DWI_PO]},
    'serving': {'text': 'Red: 14–16 °C. Rosé: 9–13 °C.', 'src': [DWI_PO]},
    'food': {'text': 'The German Wine Institute suggests stuffed pork rolls.', 'src': [DWI_PO]},
    'food_tags': ['pork'],
    'history': {'text': 'The name points to Portugal, but no proof was found. DNA tests show two parents from Central Europe, and it probably comes from the north-east of today’s Slovenia. It was in Austria in the 18th century and came to Germany in the 19th.', 'src': [DWI_PO, POW, VIVC9(9620, 'Blauer Portugieser')]},
    'about': {'text': 'Mostly a simple red to drink young, or a rosé. Some wines from Hungary are darker and fuller. It was once the most grown red grape in Austria. Few growers there keep it now, and Slow Food lists the old Lower Austrian vines as a food to protect.', 'src': [DWI_PO, POW, POS]},
    'try': [{'id': 'de-pfalz', 'why': 'Everyday reds and rosés', 'src': [DWI_PO, POW]}, {'id': 'hu-villany', 'why': 'Its main home in Hungary', 'src': [POW]}, {'id': 'de-ahr', 'why': 'Often mixed with Pinot Noir here', 'src': [POW]}],
},
})

TRW = S5('https://en.wikipedia.org/wiki/Trebbiano', 'Trebbiano', 'Wikipedia', 'secondary')
COG = S5('https://www.cognac.fr/en/discover/the-cognac-region/cognac-grapes-varieties/', 'Cognac grape varieties', 'Bureau National Interprofessionnel du Cognac (BNIC)')
MOW = S5('https://en.wikipedia.org/wiki/Muscat_Ottonel', 'Muscat Ottonel', 'Wikipedia', 'secondary')
MOF = S5('https://www.falstaff.com/nordics/grape-varieties/muskat-ottonel', 'Muskat-Ottonel', 'Falstaff', 'secondary')
MOH = S5('https://hachette-vins.com/tout-sur-le-vin/appellations-vins/94/alsace-muscat', 'AOC Alsace muscat (in French)', 'Le Guide Hachette des Vins', 'secondary')
MOR = S5('https://www.vins-ribeauville.com/en/muscat-alsace/', 'Muscat d’Alsace', 'Cave de Ribeauvillé, Alsace', 'secondary')
PVW = S5('https://en.wikipedia.org/wiki/Petit_Verdot', 'Petit Verdot', 'Wikipedia', 'secondary')
PVF = S5('https://www.winefolly.com/review/guide-to-petit-verdot-red-wine/', 'Guide to Petit Verdot', 'Wine Folly', 'secondary')
PVH = S5('https://www.hachette-vins.com/guide-vins/actualite-vin/606/petit-verdot-cepage-noir-origine-utilisation-particularites/', 'Petit Verdot (in French)', 'Le Guide Hachette des Vins', 'secondary')
PVD = S5('https://www.thedrinksbusiness.com/2023/03/the-monocepage-wines-of-bordeaux-part-i-petit-verdot/', 'The single-grape wines of Bordeaux: Petit Verdot', 'the drinks business', 'secondary')
G.update({
'trebbiano-toscano': {
    'also_called': 'Trebbiano Toscano (full name); Ugni Blanc (France); Procanico (Umbria); Thalia (Portugal)',
    'grown_in': 'Italy and France, and a little in Bulgaria, Portugal, Argentina and Australia',
    'say': {'text': 'Trebbiano Toscano', 'easy': 'treb-ee-ah-noe toe-scan-oh', 'src': [WF_('trebbiano-toscano', 'Trebbiano Toscano')]},
    'taste': {'text': 'Lemon, green apple and white peach, with a little basil. Dry, light and fresh, with a quiet scent.', 'src': [WF_('trebbiano-toscano', 'Trebbiano Toscano'), COG]},
    'serving': {'text': 'About 7–12 °C, in a white-wine glass. No decanting.', 'src': [WF_('trebbiano-toscano', 'Trebbiano Toscano')]},
    'food': {'text': 'Seafood pasta, pesto, white pizza, roast chicken, or hard Italian cheese.', 'src': [WF_('trebbiano-toscano', 'Trebbiano Toscano')]},
    'food_tags': ['seafood', 'pasta', 'poultry', 'cheese'],
    'history': {'text': 'The Trebbiano name is very old in Italy, and this grape comes from Tuscany. It may have come to France in the 14th century, when the popes lived in Avignon. Its parents are not known. A 2008 study found that it is a close relative of Garganega, the grape of Soave.', 'src': [TRW, COG, VIVC9(12628, 'Trebbiano Toscano')]},
    'about': {'text': 'Most of its wine is simple and for drinking young. Its sour, low-alcohol wine is just right for making brandy: it covers about 98% of the Cognac vineyard. In Italy it also goes into balsamic vinegar. Other Italian grapes share the name Trebbiano, so check the label.', 'src': [COG, TRW, VIVC9(12628, 'Trebbiano Toscano')]},
    'try': [{'id': 'it-umbria', 'why': 'Part of the white wines of Orvieto', 'src': [TRW]}, {'id': 'fr-bordeaux', 'why': 'Grown in this part of France as Ugni Blanc', 'src': [TRW]}],
},
'muscat-ottonel': {
    'also_called': 'Muskat Ottonel; Muskotály (Hungary)',
    'grown_in': 'Alsace, Austria, Hungary, Romania, Bulgaria and Moldova',
    'say': {'text': 'Muscat', 'ipa': '/ˈmʌskæt/ (English)', 'easy': 'MUS-kat', 'src': [WKT16('Muscat')]},
    'taste': {'text': 'Fresh grapes, rose, orange blossom, peach and apricot. Softer and quieter than Muscat Blanc à Petits Grains.', 'src': [MOR, MOF]},
    'serving': {'text': 'Alsace Muscat, which often holds this grape: 8–10 °C.', 'src': [MOH]},
    'food': {'text': 'Asparagus, salads, smoked salmon, seafood, Asian food and fresh cheese. Also good before a meal.', 'src': [MOH, MOR]},
    'food_tags': ['veg', 'seafood', 'cheese'],
    'history': {'text': 'It was bred at Angers on the Loire. The vine catalogue VIVC gives the year 1839; other pages say 1852. One parent is Chasselas. The other was long thought to be Muscat de Saumur; DNA tests show Ingram’s Muscat, also called Muscat d’Eisenstadt.', 'src': [VIVC9(8243, 'Muscat Ottonel'), MOF, MOW]},
    'about': {'text': 'It ripens earlier than other Muscats, so it suits cooler places. In Alsace and Hungary the wine is mostly dry. In Austria and Romania it often becomes sweet wine.', 'src': [MOF, MOW]},
    'try': [{'id': 'fr-alsace', 'why': 'Dry, and often mixed with the other Muscat', 'src': [MOR, MOW]}, {'id': 'at-burgenland', 'why': 'Sweet wines around Lake Neusiedl', 'src': [MOF, MOW]}, {'id': 'hu-eger', 'why': 'Dry Muscat from a cool part of Hungary', 'src': [MOW]}],
},
'verdot-petit': {
    'grown_in': 'Bordeaux, above all the Médoc, and Spain, Portugal, Italy, California and Australia',
    'say': {'text': 'Petit Verdot', 'easy': 'peh-tee vur-doe', 'src': [WF_('petit-verdot', 'Petit Verdot')]},
    'taste': {'text': 'Black cherry, plum and blueberry, with violets and sage. Very dark and full, with strong tannins.', 'src': [WF_('petit-verdot', 'Petit Verdot'), PVF]},
    'serving': {'text': 'About 15–20 °C, in a very large glass. Decant for about an hour.', 'src': [WF_('petit-verdot', 'Petit Verdot')]},
    'food': {'text': 'Lamb, pork, barbecued beef, mushrooms, and firm cheese such as Manchego or old Gouda.', 'src': [PVF]},
    'food_tags': ['meat', 'pork', 'veg', 'cheese'],
    'history': {'text': 'It probably came to Bordeaux from the south-west, near the Pyrenees, and has been written about since the 18th century. In the 20th century many growers changed to grapes that ripen earlier. Its parents are not known.', 'src': [PVW, PVH, PVD, VIVC9(12974, 'Petit Verdot')]},
    'about': {'text': 'The name means “small green”, because the grapes often do not ripen. In the Médoc it is a small part of the mix, and gives colour, tannin and spice. In warmer countries it ripens well, and some wineries bottle it alone. It can keep for ten years or more.', 'src': [PVW, PVH, WF_('petit-verdot', 'Petit Verdot')]},
    'try': [{'id': 'fr-bordeaux', 'why': 'Almost all the French vines are here', 'src': [PVW]}, {'id': 'fr-pauillac', 'why': 'A Médoc village; the grape is part of many Médoc blends', 'src': [PVW, PVH]}, {'id': 'pt-alentejo', 'why': 'Warm enough for it to ripen', 'src': [PVW]}],
},
})

IRM = S5('https://vins-rhone.com/en/marsanne-grape-variety', 'Marsanne', 'Inter Rhône, Vins de la Vallée du Rhône')
IRR = S5('https://www.vins-rhone.com/en/roussanne-grape-variety', 'Roussanne', 'Inter Rhône, Vins de la Vallée du Rhône')
MAW = S5('https://en.wikipedia.org/wiki/Marsanne', 'Marsanne', 'Wikipedia', 'secondary')
ROW_ = S5('https://en.wikipedia.org/wiki/Roussanne', 'Roussanne', 'Wikipedia', 'secondary')
GBW = S5('https://en.wikipedia.org/wiki/Grenache_blanc', 'Grenache blanc', 'Wikipedia', 'secondary')
GBF = S5('https://winefolly.com/deep-dive/getting-into-grenache-blanc-wine/', 'Getting into Grenache Blanc', 'Wine Folly', 'secondary')
GBA = S5('https://es.ara.cat/especiales/do-terra-alta-patria-garnacha-blanca_1_5237903.html', 'DO Terra Alta, home of Garnacha Blanca (in Spanish)', 'Diari Ara', 'secondary')
G.update({
'garnacha-blanca': {
    'also_called': 'Garnacha Blanca (Spain); Garnatxa Blanca (Catalonia)',
    'grown_in': 'North-east Spain, above all Terra Alta, and Roussillon and the Rhône Valley in France',
    'say': {'text': 'Grenache Blanc', 'ipa': '[ɡʁənaʃ blɑ̃] (French)', 'easy': 'gruh-NAHSH BLAHN', 'src': [WP5('Grenache_blanc', 'Grenache blanc')]},
    'taste': {'text': 'Green apple, pear, lime and white peach, with honeysuckle. Dry and round, high in alcohol and low in acidity.', 'src': [GBF, GBW]},
    'serving': {'text': 'About 7–12 °C, in a white-wine glass. No decanting.', 'src': [WF_('grenache-blanc', 'Grenache Blanc')]},
    'food': {'text': 'Tuna, swordfish and other firm fish, chicken, Moroccan or Indian spices, Brie or Comté.', 'src': [WF_('grenache-blanc', 'Grenache Blanc'), GBF]},
    'food_tags': ['seafood', 'poultry', 'cheese'],
    'history': {'text': 'A colour change of the red Garnacha: a vine began to give white grapes, probably in Spain. From there it crossed the Pyrenees into France.', 'src': [GBW, VIVC9(4457, 'Garnacha Blanca')]},
    'about': {'text': 'About one third of all Garnacha Blanca in the world grows in Terra Alta, a small area in Catalonia. In France it is often mixed with Roussanne, and near the sea it also makes sweet Rivesaltes. It can lose its freshness, so growers keep the crops small.', 'src': [GBA, GBW, GBF]},
    'try': [{'id': 'es-terra-alta', 'why': 'One third of the world’s vines', 'src': [GBA]}, {'id': 'es-priorat', 'why': 'Whites from the hills next door', 'src': [GBW]}],
},
'marsanne': {
    'also_called': 'Ermitage (Valais, Switzerland)',
    'grown_in': 'The Rhône Valley in France, and Valais in Switzerland and Victoria in Australia',
    'say': {'text': 'Marsanne', 'ipa': '[maʁsan] (French)', 'easy': 'mar-SAHN', 'src': [WP5('Marsanne', 'Marsanne')]},
    'taste': {'text': 'Flowers, quince and apricot, and hazelnut and honey as it gets older. Full and rich, with low acidity and a slightly bitter end.', 'src': [IRM, WF_('marsanne', 'Marsanne'), MAW]},
    'serving': {'text': 'About 7–12 °C, in a white-wine glass. No decanting.', 'src': [WF_('marsanne', 'Marsanne')]},
    'food': {'text': 'Shrimp and other rich shellfish, or Thai and Vietnamese food.', 'src': [WF_('marsanne', 'Marsanne')]},
    'food_tags': ['seafood'],
    'history': {'text': 'It most likely comes from the northern Rhône, near the village of Marsanne in the Drôme. It came to Victoria in Australia in the 1860s, and one winery there, Tahbilk, still has vines from 1927. Its parents are not known.', 'src': [MAW, VIVC9(7434, 'Marsanne')]},
    'about': {'text': 'It is often mixed with Roussanne: Marsanne gives body, Roussanne gives scent. It also makes sparkling Saint-Péray and a sweet wine from dried grapes, called straw wine. Good bottles can keep for ten years or more.', 'src': [IRM, IRR, WF_('marsanne', 'Marsanne')]},
    'try': [{'id': 'fr-hermitage', 'why': 'The main grape of its white wines', 'src': [MAW]}, {'id': 'fr-saint-peray', 'why': 'Still and sparkling white wine', 'src': [IRM]}, {'id': 'fr-crozes-hermitage', 'why': 'The larger area around Hermitage', 'src': [MAW]}],
},
'roussanne': {
    'also_called': 'Bergeron (Savoie)',
    'grown_in': 'The Rhône Valley, Provence, Languedoc-Roussillon and Savoie, and a little in Italy, California and Australia',
    'say': {'text': 'Roussanne', 'ipa': '[ʁusan] (French)', 'easy': 'roo-SAHN', 'src': [WP5('Roussanne', 'Roussanne')]},
    'taste': {'text': 'Honeysuckle, iris, apricot and pear, with a scent like herbal tea. Elegant, with honey and nuts as it gets older.', 'src': [IRR, ROW_, WF_('roussanne', 'Roussanne')]},
    'serving': {'text': 'About 7–12 °C, in a round, wide glass that catches the scent. No decanting.', 'src': [WF_('roussanne', 'Roussanne')]},
    'food': {'text': 'Rich dishes: lobster, crab, foie gras or pâté.', 'src': [WF_('roussanne', 'Roussanne')]},
    'food_tags': ['seafood'],
    'history': {'text': 'It comes from the northern Rhône. The name probably comes from the French word “roux”, red-brown, the colour of the ripe grapes. In the 1980s, vines sold as Roussanne in California turned out to be Viognier. Its parents are not known.', 'src': [IRR, ROW_, VIVC9(10258, 'Roussanne')]},
    'about': {'text': 'It is hard to grow, because it catches mildew and rot easily. It ages well, about five to ten years. In the north of the Rhône it is often mixed with Marsanne. In the south it is one of the white grapes of Châteauneuf-du-Pape.', 'src': [IRR, ROW_, WF_('roussanne', 'Roussanne')]},
    'try': [{'id': 'fr-chateauneuf-du-pape', 'why': 'One of its white grapes', 'src': [IRR]}, {'id': 'fr-hermitage', 'why': 'Mixed with Marsanne', 'src': [IRR]}, {'id': 'fr-saint-joseph', 'why': 'White wines from the northern Rhône', 'src': [IRR]}],
},
})

# Tier 3-4 (23 Dec 2026): Switzerland, the Jura and Savoy
def S23(url, title, publisher, tier='official'):
    return {'url': url, 'title': title, 'publisher': publisher, 'accessed': '2026-12-23', 'tier': tier}


WP23 = lambda page, name: S23(f'https://en.wikipedia.org/wiki/{page}', name, 'Wikipedia (CC BY-SA 4.0)', 'reliable')
VIVC23 = lambda n, name: S23(f'https://www.vivc.de/index.php?r=passport%2Fview&id={n}', f'VIVC passport {n}: {name}', 'Vitis International Variety Catalogue (VIVC), JKI Geilweilerhof', 'scholarly')
PG23 = lambda slug, name: S23(f'https://plantgrape.plantnet-project.org/en/cepage/{slug}', f'{name} (French vine catalogue)', 'PlantGrape: IFV, INRAE and Institut Agro Montpellier')
SW_CH = S23('https://www.swisswine.com/en/swiss-vineyards/wine-grapes/chasselas-en', 'Chasselas', 'Swiss Wine Promotion (swisswine.com)')
SW_PA = S23('https://www.swisswine.com/en/swiss-vineyards/wine-grapes/petite-arvine-en', 'Petite Arvine', 'Swiss Wine Promotion (swisswine.com)')
JU_G = S23('https://www.jura-vins.com/medias/nos-vins/3-guide-vins-jura/VDJ-guide2015new-V2-Anglais.pdf', 'Guide to the wines of the Jura', 'Comité Interprofessionnel des Vins du Jura (jura-vins.com)')
DC_SV = S23('https://www.decanter.com/learn/what-is-savagnin-ask-decanter-418276/', 'What is Savagnin? Ask Decanter', 'Decanter', 'reliable')
DC_AP = S23('https://www.decanter.com/wine/france/forgotten-france-the-wines-born-on-the-fallen-mountain-of-apremont/', 'Forgotten France: the wines born on the fallen mountain of Apremont', 'Decanter', 'reliable')
DC_GR = S23('https://www.decanter.com/premium/saving-gringet-haute-savoies-rarest-grape-554635', 'Saving Gringet: Haute-Savoie’s rare treasure', 'Decanter', 'reliable')
AN_GR = S23('https://wineanorak.com/2024/11/18/domaine-du-gringet-taking-over-the-reins-of-domaine-belluard-making-remarkable-savoie-wines/', 'Domaine du Gringet', 'Wine Anorak', 'reliable')
VN_GR = S23('https://www.vino.com/fr/dettaglio/vin-de-savoie-blanc-le-feu-domaine-du-gringet-2022.html', 'Le Feu 2022, Domaine du Gringet (in French)', 'Vino.com (wine shop)', 'secondary')
VT_SA = S23('https://www.vinatis.com/blog-les-cepages-des-vins-de-savoie', 'The grapes of Savoy (in French)', 'Vinatis (wine shop)', 'secondary')
JB_SA = S23('https://jeroboams.co.uk/?p=507359', 'An insider’s guide to Savoie wine', 'Jeroboams (wine shop)', 'secondary')
SG_SA = S23('https://www.hotellerie-restauration.ac-versailles.fr/IMG/pdf/La_Savoie_gourmande.pdf', 'La Savoie gourmande (in French)', 'Académie de Versailles, hotel and restaurant teaching', 'reliable')
SB_RO = S23('https://www.systembolaget.se/9416801', 'Roussette de Savoie La Dévire, Trosset 2024 (in Swedish)', 'Systembolaget (Swedish state wine shop)', 'secondary')
VP_MO = S23('https://www.ventealapropriete.com/en/vente/ficheproduit/FTR0010', 'Hors Piste, Arbin Mondeuse 2023, Domaine Fabien Trosset', 'Vente à la Propriété (wine shop)', 'secondary')
IN_RO = S23('https://www.inao.gouv.fr/node/6151/printable/pdf', 'Roussette de Savoie (in French)', 'INAO')
G.update({
'chasselas-blanc': {
    'also_called': 'Fendant (Valais); Gutedel (Germany); Perlan (Geneva)',
    'grown_in': 'Switzerland, above all around Lake Geneva, and Baden in Germany, the Loire in France, Portugal, Hungary and Romania',
    'say': {'text': 'Chasselas', 'ipa': '[ʃasla] (French)', 'easy': 'shas-LAH', 'src': [WP23('Chasselas', 'Chasselas')]},
    'taste': {'text': 'Apple, pear and lemon, with white flowers and sometimes a stony note. Light, dry and soft.', 'src': [SW_CH]},
    'serving': {'text': '8–10 °C, say the Swiss growers.', 'src': [SW_CH]},
    'food': {'text': 'Fondue, raclette, lake fish such as trout, oysters, mussels, poultry and white meat. Also good before a meal.', 'src': [SW_CH, WP23('Chasselas', 'Chasselas')]},
    'food_tags': ['cheese', 'seafood', 'poultry'],
    'history': {'text': 'DNA work from 2009 points to western Switzerland, around Lake Geneva. The French vine catalogue still says Burgundy or Switzerland. The first written mentions are from the 16th or 17th century, depending on the source. Its parents are not known.', 'src': [WP23('Chasselas', 'Chasselas'), PG23('Chasselas', 'Chasselas'), SW_CH, VIVC23(2473, 'Chasselas Blanc')]},
    'about': {'text': 'Switzerland has 3,444 hectares, 65% of them in Vaud. The wine is quiet by nature, so it shows the soil it grew in. Most of it is for drinking within 2 to 3 years, but the best can keep for ten years or more. It is also a table grape. In France the vineyard fell from 24,400 hectares in 1958 to 958 in 2018.', 'src': [SW_CH, PG23('Chasselas', 'Chasselas')]},
    'try': [{'id': 'ch-lavaux', 'why': 'Steep terraces above Lake Geneva', 'src': [SW_CH]}, {'id': 'ch-valais-wallis', 'why': 'Here it is called Fendant', 'src': [SW_CH]}, {'id': 'de-baden', 'why': 'Nearly all the German vines, under the name Gutedel', 'src': [WP23('Chasselas', 'Chasselas')]}],
},
'arvine-petite': {
    'also_called': 'Arvine',
    'grown_in': 'Valais in Switzerland, with 96% of the Swiss vines',
    'say': {'text': 'Petite Arvine', 'ipa': '[pətit aʁvin] (French)', 'easy': 'puh-TEET ar-VEEN', 'src': [WP23('Petite_Arvine', 'Petite Arvine')]},
    'taste': {'text': 'Grapefruit, rhubarb and passion fruit, with a salty finish. Fresh and lively, but almost creamy.', 'src': [SW_PA]},
    'serving': {'text': '10–12 °C, say the Swiss growers.', 'src': [SW_PA]},
    'food': {'text': 'Valais cheese, lake fish such as perch, asparagus, or Asian curry with coconut milk.', 'src': [SW_PA]},
    'food_tags': ['cheese', 'seafood', 'veg', 'spicy'],
    'history': {'text': 'It has been grown in Valais since 1602. The name may point to the valley of the river Arve in Savoy. Its parents are not known.', 'src': [WP23('Petite_Arvine', 'Petite Arvine'), VIVC23(664, 'Arvine Petite')]},
    'about': {'text': 'Switzerland has about 270 hectares. Fully and Chamoson are the best-known villages. The vine is hard to grow: spring frost and wind harm it, and it wants steep, sunny slopes that drain well. Most of the wine is dry. Sweet wines from late grapes can keep for a long time. As the wine gets older, flowers and stony notes come forward.', 'src': [SW_PA]},
    'try': [{'id': 'ch-valais-wallis', 'why': 'Almost all of it grows here', 'src': [SW_PA]}],
},
'savagnin-blanc': {
    'also_called': 'Heida or Païen (Valais); Traminer (central Europe)',
    'grown_in': 'The Jura in France, Valais in Switzerland, central Europe and Australia',
    'say': {'text': 'Savagnin', 'ipa': '[savaɲɛ̃] (French)', 'easy': 'sa-va-NYAN', 'src': [WP23('Savagnin', 'Savagnin')]},
    'taste': {'text': 'Fresh style: lemon and white flowers. Traditional style: walnut, almond, butter and spice. Powerful and dry.', 'src': [JU_G, DC_SV]},
    'serving': {'text': 'Traditional whites at 12–15 °C and vin jaune at 14–16 °C, say the Jura growers. Vin jaune can be opened and decanted a few hours ahead.', 'src': [JU_G]},
    'food': {'text': 'With vin jaune: Comté cheese, poultry, white meat or fish in cream sauce, mushrooms, crayfish and spicy dishes.', 'src': [JU_G, DC_SV]},
    'food_tags': ['cheese', 'poultry', 'seafood', 'spicy'],
    'history': {'text': 'A grape seed from the Middle Ages, found in Orléans, shows that it has grown in France for at least 900 years. Its birthplace is still debated. It is a parent of Sylvaner and of Trousseau, and Gewürztraminer is believed to be a scented form of it. Its own parents are not known.', 'src': [DC_SV, VIVC23(17636, 'Savagnin Blanc'), VIVC23(12668, 'Trousseau Noir')]},
    'about': {'text': 'Its most famous wine is vin jaune, “yellow wine”. It stays in barrel for at least six years and three months under a film of yeast, and tastes of nuts. Fresh Savagnin comes from barrels that are kept full. The grape covers about 15% of the Jura. In 2009, tests showed that most “Albariño” in Australia was really Savagnin.', 'src': [DC_SV, JU_G]},
    'try': [{'id': 'fr-chateau-chalon', 'why': 'Only vin jaune, and only from this grape', 'src': [JU_G]}, {'id': 'fr-cotes-du-jura', 'why': 'Fresh and traditional styles', 'src': [JU_G]}, {'id': 'ch-paien', 'why': 'The Swiss side, under the name Païen or Heida', 'src': [WP23('Savagnin', 'Savagnin')]}],
},
'poulsard-noir': {
    'also_called': 'Ploussard (around Pupillin)',
    'grown_in': 'The Jura in France, and a little in Bugey',
    'say': {'na': 'no checked source gives the sound of Poulsard.', 'src': [WP23('Poulsard', 'Poulsard')]},
    'taste': {'text': 'Cherry, blackcurrant, sloe and fresh pepper. Very pale, with soft tannins.', 'src': [JU_G, WP23('Poulsard', 'Poulsard')]},
    'serving': {'text': '11–13 °C, say the Jura growers. That is cool for a red.', 'src': [JU_G]},
    'food': {'text': 'Cured meats, smoked Morteau sausage or spiced dishes.', 'src': [JU_G]},
    'food_tags': ['pork', 'spicy'],
    'history': {'text': 'It is native to the Jura and has grown there since the 15th century. It was once the most planted grape of the region. Its parents are not known.', 'src': [PG23('Poulsard', 'Poulsard'), WP23('Poulsard', 'Poulsard'), VIVC23(9643, 'Poulsard Noir')]},
    'about': {'text': 'The skins hold so little colour that the red wine can look like a rosé, sometimes with an onion-skin tone. It also goes into rosé and sparkling Crémant. The vine is delicate: it buds early, so spring frost can harm it. France had 257 hectares in 2018. The growers say to drink it within 5 to 8 years.', 'src': [WP23('Poulsard', 'Poulsard'), PG23('Poulsard', 'Poulsard'), JU_G]},
    'try': [{'id': 'fr-arbois-pupillin', 'why': 'The village that calls it Ploussard', 'src': [WP23('Poulsard', 'Poulsard')]}, {'id': 'fr-arbois', 'why': 'Pale reds from the heart of the Jura', 'src': [WP23('Poulsard', 'Poulsard')]}, {'id': 'fr-bugey', 'why': 'Its small home outside the Jura', 'src': [WP23('Poulsard', 'Poulsard')]}],
},
'trousseau-noir': {
    'also_called': 'Bastardo (Portugal); Merenzao or Maturana Tinta (Spain)',
    'grown_in': 'Portugal, where most of it grows, the Jura in France, and Spain, Argentina, California and Australia',
    'say': {'text': 'Trousseau', 'ipa': '[tʁuso] (French)', 'easy': 'troo-SOH', 'src': [WP23('Trousseau_(grape)', 'Trousseau')]},
    'taste': {'text': 'Red fruit, violet and pepper. Fuller and firmer than Poulsard, with more tannin.', 'src': [JU_G, WP23('Trousseau_(grape)', 'Trousseau')]},
    'serving': {'text': '13–16 °C, say the Jura growers.', 'src': [JU_G]},
    'food': {'text': 'Grilled meat, small game in sauce or well-aged cheese.', 'src': [JU_G]},
    'food_tags': ['meat', 'game', 'cheese'],
    'history': {'text': 'It comes from eastern France. DNA tests show that one parent is Savagnin; the other is not known. It has grown in Spain and Portugal for at least 200 years, and nobody knows how it got there.', 'src': [PG23('Trousseau', 'Trousseau'), VIVC23(12668, 'Trousseau Noir'), WP23('Trousseau_(grape)', 'Trousseau')]},
    'about': {'text': 'It ripens late, so in the Jura it gets the warmest gravel soils. The wine is strong and warm, but not always dark. In Portugal, as Bastardo, it is one of the grapes of Port. Portugal has 1,218 hectares, and France had 177 in 2016. The Jura growers say to drink it within ten years.', 'src': [JU_G, PG23('Trousseau', 'Trousseau'), WP23('Trousseau_(grape)', 'Trousseau')]},
    'try': [{'id': 'fr-arbois', 'why': 'The French home of the grape', 'src': [WP23('Trousseau_(grape)', 'Trousseau')]}, {'id': 'pt-dao', 'why': 'Here it is called Bastardo', 'src': [WP23('Trousseau_(grape)', 'Trousseau')]}, {'id': 'es-ribeira-sacra', 'why': 'Here it is called Merenzao', 'src': [WP23('Trousseau_(grape)', 'Trousseau')]}],
},
'mondeuse-noire': {
    'also_called': 'Mondeuse; Gros Rouge; Maldoux (an old name)',
    'grown_in': 'Savoy in France, and a little in Switzerland, California, Australia and Argentina',
    'say': {'text': 'Mondeuse Noire', 'ipa': '[mɔ̃døz nwaʁ] (French)', 'easy': 'mon-DUHZ NWAR', 'src': [WP23('Mondeuse_noire', 'Mondeuse noire')]},
    'taste': {'text': 'Sour cherry, plum, black pepper and spice. Dark, with firm tannins and fresh acidity.', 'src': [JB_SA, VT_SA, PG23('Mondeuse', 'Mondeuse Noire')]},
    'serving': {'text': '14–16 °C for one Arbin, says a wine shop, which suggests decanting a young bottle. A French teaching guide gives 12–15 °C for the reds of Savoy.', 'src': [VP_MO, SG_SA]},
    'food': {'text': 'Savoy sausages, cured meats, red meat, hearty mountain dishes and Tomme cheese, say two wine shops.', 'src': [VP_MO, VT_SA]},
    'food_tags': ['meat', 'pork', 'cheese'],
    'history': {'text': 'The first written record is from 1731, under the name Maldoux. The vine catalogue VIVC gives its parents as Mondeuse Blanche and Tressot Noir. Other work is less sure which of the two Mondeuses is the parent. It is also related to Syrah. In California some vines were long taken for Refosco; a mistake put right in 2005.', 'src': [WP23('Mondeuse_noire', 'Mondeuse noire'), VIVC23(7921, 'Mondeuse Noire')]},
    'about': {'text': 'This is the main red of Savoy. It likes stony slopes with lime, and ripens about three weeks after Chasselas. When it does not get fully ripe, the wine can be sharp. France had 1,066 hectares in 1958, only 173 in 1988, and 298 in 2016. Good bottles age well; one shop says five years or more.', 'src': [PG23('Mondeuse', 'Mondeuse Noire'), WP23('Mondeuse_noire', 'Mondeuse noire'), VP_MO, VT_SA]},
    'try': [{'id': 'fr-vin-de-savoie-arbin', 'why': 'The best-known village for Mondeuse', 'src': [VT_SA, VP_MO]}, {'id': 'fr-vin-de-savoie-saint-jean-de-la-porte', 'why': 'The other village name for it', 'src': [VT_SA]}, {'id': 'fr-vin-de-savoie', 'why': 'The wider name, where about 12% of the vines are Mondeuse', 'src': [VT_SA]}],
},
'altesse': {
    'also_called': 'Roussette',
    'grown_in': 'Savoy and Bugey in France',
    'say': {'text': 'Altesse', 'ipa': '[altɛs] (French)', 'easy': 'al-TESS', 'src': [WP23('Altesse', 'Altesse')]},
    'taste': {'text': 'Honey, white and yellow fruit, flowers and nuts. Full and rich, but fresh.', 'src': [IN_RO, JB_SA, PG23('Altesse', 'Altesse')]},
    'serving': {'text': '10–12 °C, say a French teaching guide and the Swedish state wine shop.', 'src': [SG_SA, SB_RO]},
    'food': {'text': 'Lake fish, crayfish, poultry, grilled white meat or mature cheese, say three wine shops.', 'src': [JB_SA, VT_SA, SB_RO]},
    'food_tags': ['seafood', 'poultry', 'cheese'],
    'history': {'text': 'It has been known in Savoy since the 14th century, when its wine was kept for the tables of princes. An old story says that it came from Cyprus, but a French origin is more likely. Its parents are not known.', 'src': [IN_RO, WP23('Altesse', 'Altesse'), VIVC23(354, 'Altesse')]},
    'about': {'text': 'The name Roussette comes from the reddish colour of the ripe grapes. Wine labelled Roussette de Savoie must be Altesse only. The vine gives small crops and ripens late. France had 129 hectares in 1979 and 398 in 2016. The wine ages well, but no checked source gives a number of years.', 'src': [IN_RO, WP23('Altesse', 'Altesse'), PG23('Altesse', 'Altesse')]},
    'try': [{'id': 'fr-roussette-de-savoie', 'why': 'Always 100% Altesse', 'src': [IN_RO]}, {'id': 'fr-roussette-de-savoie-marestel', 'why': 'Riper and broader than the other village names', 'src': [IN_RO]}, {'id': 'fr-roussette-du-bugey', 'why': 'The same grape in the hills next door', 'src': [WP23('Altesse', 'Altesse')]}],
},
'jacquere': {
    'grown_in': 'Savoy in France, and a little in Bugey',
    'say': {'text': 'Jacquère', 'ipa': '[ʒakɛʁ] (French)', 'easy': 'zha-KAIR', 'src': [WP23('Jacqu%C3%A8re', 'Jacquère')]},
    'taste': {'text': 'Green apple, pear, lemon and white flowers. Very light, dry and crisp.', 'src': [VT_SA, JB_SA, DC_AP]},
    'serving': {'text': '10–12 °C for white wines from Savoy, says a French teaching guide. No checked source gives a figure for Jacquère alone.', 'src': [SG_SA]},
    'food': {'text': 'Fondue, raclette, lake fish, oysters, grilled seafood or mountain cheese. Also good before a meal.', 'src': [DC_AP, VT_SA]},
    'food_tags': ['cheese', 'seafood'],
    'history': {'text': 'In 1248 part of Mont Granier fell and buried five villages. In time, farmers found that vines, above all Jacquère, would grow on the rubble. Apremont comes from there. DNA tests show that one parent is Gouais Blanc; the other is not known.', 'src': [DC_AP, VIVC23(5604, 'Jacquère')]},
    'about': {'text': 'It is the most planted grape of Savoy, about half of the vineyard. The vine gives large crops, and the wine has only about 11% alcohol. France has about 1,000 hectares. It is also used for sparkling Crémant de Savoie.', 'src': [VT_SA, DC_AP, WP23('Jacqu%C3%A8re', 'Jacquère'), JB_SA]},
    'try': [{'id': 'fr-vin-de-savoie-apremont', 'why': 'Grown on the fallen mountain', 'src': [DC_AP]}, {'id': 'fr-vin-de-savoie-abymes-ou-les-abymes', 'why': 'Another village name for this grape', 'src': [VT_SA]}, {'id': 'fr-vin-de-savoie-chignin', 'why': 'A third village known for it', 'src': [VT_SA]}],
},
'gringet': {
    'grown_in': 'Ayze, in the Arve valley of Haute-Savoie, France',
    'say': {'na': 'no checked source gives the sound of Gringet.', 'src': [WP23('Gringet', 'Gringet')]},
    'taste': {'text': 'Pear, melon, mandarin, lime and white flowers, with a salty, stony note. Light and lively.', 'src': [AN_GR, JB_SA, PG23('Gringet', 'Gringet')]},
    'serving': {'text': '10–12 °C in a medium-sized glass, says a wine shop.', 'src': [VN_GR]},
    'food': {'text': 'Fish, shellfish, soft cheese or tartiflette, a baked dish of potato and cheese, says a wine shop.', 'src': [VN_GR]},
    'food_tags': ['seafood', 'cheese'],
    'history': {'text': 'It was first written about in 1766, but it is probably much older. People long thought it was a kind of Savagnin. DNA tests in 2007 showed that it is a grape of its own. Its parents are not known.', 'src': [DC_GR, WP23('Gringet', 'Gringet'), VIVC23(5061, 'Gringet')]},
    'about': {'text': 'It is very rare: sources give 20 to 25 hectares in the world. Before the vine louse came, Ayze alone had about 600 hectares of vineyard. For a long time Gringet went mostly into sparkling wine. Riper grapes now also give still wines. One shop says that its still wine can improve for several years.', 'src': [AN_GR, DC_GR, PG23('Gringet', 'Gringet'), VN_GR]},
    'try': [{'id': 'fr-vin-de-savoie-ayze', 'why': 'Almost all of it grows here', 'src': [DC_GR, AN_GR]}],
},
})



# Tier 4-3 (23 Dec 2026): Loire, Champagne, Alsace, the Mosel and four German crossings
DE23 = lambda path, name: S23(f'https://www.winesofgermany.com/our-wine/grape-varieties/grape-variety/{path}', f'{name} (grape variety)', DWI5)
RH23 = lambda slug, name: S23(f'https://www.rheinhessen.de/en/{slug}', name, 'Rheinhessenwein e.V. (rheinhessen.de)')
VL23 = lambda slug, name: S23(f'https://www.vinsdeloire.fr/en/grape-varieties/{slug}', f'{name} (grape variety)', 'Vins de Loire / InterLoire (vinsdeloire.fr)')
HA_CC = S23('https://www.hachette-vins.com/tout-sur-le-vin/appellations-vins/54/cour-cheverny', 'Cour-Cheverny (in French)', 'Hachette Vins', 'reliable')
HA_CV = S23('https://www.hachette-vins.com/tout-sur-le-vin/appellations-vins/498/coteaux-du-vendomois', 'Coteaux du Vendômois (in French)', 'Hachette Vins', 'reliable')
WF_RO = S23('https://worldoffinewine.com/news-features/the-new-romorantin-5014969', 'The new Romorantin', 'The World of Fine Wine', 'reliable')
BS_ME = S23('https://www.champagne-billecart.fr/en/les-rendez-vous/meunier-extra-brut', 'Les Rendez-Vous, Meunier Extra Brut', 'Champagne Billecart-Salmon (producer)', 'reliable')
RW_ME = S23('https://www.rewe.de/shop/p/lauffener-bio-rotwein-schwarzriesling-qba-trocken-0-75l/1261002', 'Lauffener Schwarzriesling, dry (in German)', 'REWE (shop)', 'secondary')
VS_AU = S23('https://www.vinoscout.de/en/collections/auxerrois', 'Auxerrois', 'Vinoscout (wine shop)', 'secondary')
HL_AU = S23('https://vincod.com/NBC7RE/get/tech-sheet', 'Auxerrois, AOP Alsace, Louis Hauller', 'Louis Hauller (producer’s data sheet)', 'reliable')
LU_V = S23('https://luxembourg.public.lu/en/visit/flavours/vintages-vineyard.html', 'Luxembourg’s vineyards: small but excellent', 'Government of Luxembourg (luxembourg.public.lu)')
RI_EL = S23('https://www.rindchen.de/datenblatt/rindchen-Elbling-Urgestein-7003205023.pdf', 'Elbling Urgestein, data sheet (in German)', 'Rindchen’s Weinkontor (wine shop)', 'secondary')
RW_HU = S23('https://www.rewe.de/shop/p/raabe-weisswein-huxelrebe-lieblich-0-75l/2353441', 'Raabe Huxelrebe, medium sweet (in German)', 'REWE (shop)', 'secondary')
WPDE_RE = S23('https://dewiki.de/Lexikon/Regner', 'Regner (in German)', 'Wikipedia, German edition, copy at dewiki.de (CC BY-SA)', 'reliable')
GB_RE = S23('https://www.gbvg.uk/grape/regner', 'Regner', 'Great British Vineyards Guide (gbvg.uk)', 'reliable')
JKI_PH = S23('https://www.julius-kuehn.de/media/Veroeffentlichungen/Flyer/Rebsorte-Phoenix_.pdf', 'The grape variety Phoenix (in German)', 'Julius Kühn-Institut, Germany’s federal plant research centre')
BE_PH = S23('https://www.on-wine.com/en/phoenix-trocken.html', 'Phoenix, dry, Weingut Beth', 'on-wine.com (wine shop)', 'secondary')
WL_PH = S23('https://wanderlustwine.co.uk/?p=5921', 'Grape profile: Phoenix', 'Wanderlust Wine (wine shop)', 'secondary')
BO_SC = S23('https://bolneywineestate.com/?p=234782', 'Schönburger', 'Bolney Wine Estate, Sussex (producer)', 'reliable')
BI_SC = S23('https://biddendenvineyards.com/product/schonburger/', 'Biddenden Schönburger 2025', 'Biddenden Vineyards, Kent (producer)', 'reliable')
W_RO, W_PA, W_PM = WP23('Romorantin', 'Romorantin'), WP23('Pineau_d%27Aunis', 'Pineau d’Aunis'), WP23('Pinot_Meunier', 'Pinot Meunier')
W_AU, W_EL, W_HU = WP23('Auxerrois_blanc', 'Auxerrois blanc'), WP23('Elbling', 'Elbling'), WP23('Huxelrebe', 'Huxelrebe')
W_PH, W_SC = WP23('Phoenix_(grape)', 'Phoenix (grape)'), WP23('Sch%C3%B6nburger', 'Schönburger')
D_ME, D_EL, D_HU = DE23('93/schwarzriesling', 'Schwarzriesling (Pinot Meunier)'), DE23('99/elbling', 'Elbling'), DE23('118/huxelrebe', 'Huxelrebe')
G.update({
'romorantin': {
    'grown_in': 'Cour-Cheverny, in the Loire Valley, France',
    'say': {'na': 'no checked source gives the sound of Romorantin.', 'src': [W_RO]},
    'taste': {'text': 'Green apple, lemon and white flowers, with lively acidity. With age it turns to honey and dried fruit.', 'src': [VL23('romorantin', 'Romorantin'), HA_CC]},
    'serving': {'text': '8–10 °C for Cour-Cheverny, the wine made from it, says Hachette.', 'src': [HA_CC]},
    'food': {'text': 'Charcuterie, seafood, fish or grilled young chicken.', 'src': [HA_CC]},
    'food_tags': ['seafood', 'poultry', 'pork'],
    'history': {'text': 'A story says that King François I brought it from Burgundy in 1519, but no document proves that. The first written mention is from 1868. DNA tests show that it comes from Gouais Blanc and a grape of the Pinot family, so it is a sibling of Chardonnay.', 'src': [WF_RO, W_RO, VIVC23(10185, 'Romorantin')]},
    'about': {'text': 'It is rare: about 60 hectares, most of them in Cour-Cheverny, where it is the only grape allowed. It once grew more widely in the Loire. One very old plot belongs to Henry Marionnet, whose estate says it is the oldest vineyard in France. Hachette says that a dry wine keeps about 5 years, and a sweet one up to 10.', 'src': [WF_RO, W_RO, HA_CC]},
    'try': [{'id': 'fr-cour-cheverny', 'why': 'Always 100% Romorantin', 'src': [HA_CC, W_RO]}],
},
'pineau-d-aunis': {
    'also_called': 'Chenin Noir',
    'grown_in': 'The Loire Valley in France, around Anjou and Touraine and along the Loir',
    'say': {'text': 'Pineau d’Aunis', 'ipa': '[pino donis] (French)', 'easy': 'pee-noh doh-NEES', 'src': [W_PA]},
    'taste': {'text': 'White pepper, violet, raspberry and wild strawberry. Light tannins and bright acidity.', 'src': [VL23('pineau-daunis', 'Pineau d’Aunis')]},
    'serving': {'text': 'About 15 °C for reds and 10 °C for rosés, says Hachette for Coteaux du Vendômois.', 'src': [HA_CV]},
    'food': {'text': 'Charcuterie and rillettes, a soft pork spread. Also red meat with the reds, and fish or seafood with the rosés.', 'src': [HA_CV]},
    'food_tags': ['pork', 'meat', 'seafood'],
    'history': {'text': 'It is said that King Henry III of England had its wine shipped over in 1246, but one historian calls this a story without proof. Its parents are not known. Despite its names, DNA tests show that it is not related to Chenin Blanc or Pinot Noir.', 'src': [W_PA, VIVC23(9264, 'Pineau d’Aunis')]},
    'about': {'text': 'A red grape, used for peppery reds and for pale rosés, still or sparkling. France had 1,741 hectares in 1958, but only 435 in 2009. The crop changes a lot from year to year. Hachette says to drink Coteaux du Vendômois within a year or two.', 'src': [W_PA, HA_CV]},
    'try': [{'id': 'fr-coteaux-du-vendomois', 'why': 'Peppery reds and pale rosés', 'src': [HA_CV]}, {'id': 'fr-coteaux-du-loir', 'why': 'The rules make it the main grape of the reds and the rosés', 'src': [VL23('pineau-daunis', 'Pineau d’Aunis')]}],
},
'pinot-meunier': {
    'also_called': 'Meunier; Schwarzriesling or Müllerrebe (Germany)',
    'grown_in': 'Champagne in France and Württemberg in Germany, and a little in Oregon, California and Canada',
    'say': {'text': 'Pinot Meunier', 'ipa': '[pino mønje] (French)', 'easy': 'pee-noh muhn-YAY', 'src': [W_PM]},
    'taste': {'text': 'As a red: currant, cherry, raspberry and blackberry. In Champagne, one maker finds white cherry, pear and redcurrant.', 'src': [D_ME, BS_ME]},
    'serving': {'text': '10–12 °C for a Meunier Champagne, says its maker. 16–18 °C for a German red, says a shop.', 'src': [BS_ME, RW_ME]},
    'food': {'text': 'Red wine with pork, lamb or mild cheese. Meunier Champagne with pâté en croûte, a meat pie served cold.', 'src': [D_ME, BS_ME]},
    'food_tags': ['pork', 'meat', 'cheese'],
    'history': {'text': 'It is a natural change (a mutation) of Pinot Noir. Meunier is French for miller: the undersides of the leaves look dusted with flour. The German name Schwarzriesling means black Riesling, but the grape is not related to Riesling.', 'src': [W_PM, D_ME, VIVC23(9278, 'Pinot Meunier')]},
    'about': {'text': 'It is one of the three main grapes of Champagne and about a third of the vines there. It buds late, which helps it to escape spring frost. Germany had 1,664 hectares in 2023, 1,175 of them in Württemberg, where it makes red wine. The best-known use is Champagne, though the grape itself is black.', 'src': [W_PM, D_ME]},
    'try': [{'id': 'fr-champagne', 'why': 'One of the three main grapes', 'src': [W_PM]}, {'id': 'de-wurttemberg', 'why': 'Red wine, sold as Schwarzriesling', 'src': [D_ME]}],
},
'auxerrois': {
    'also_called': 'Auxerrois; Auxerrois de Laquenexy',
    'grown_in': 'Alsace and Lorraine in France, Luxembourg, and Baden and the Pfalz in Germany',
    'say': {'text': 'Auxerrois Blanc', 'ipa': '[o.sɛ.ʁwa blɑ̃] (French)', 'easy': 'oh-sair-WAH BLAHN', 'src': [W_AU]},
    'taste': {'text': 'Ripe pear, quince, apple and yellow plum, with mild acidity. Soft and round.', 'src': [VS_AU, RH23('auxerrois', 'Auxerrois'), HL_AU]},
    'serving': {'text': '8–10 °C for an Alsace Auxerrois, says its maker.', 'src': [HL_AU]},
    'food': {'text': 'Fish, asparagus, poultry, quiche or soft cheese. In Luxembourg, it goes with the smoked specialities of the country.', 'src': [RH23('auxerrois', 'Auxerrois'), HL_AU, LU_V]},
    'food_tags': ['seafood', 'poultry', 'cheese'],
    'history': {'text': 'DNA tests show that its parents are Gouais Blanc and Pinot, the same as for Chardonnay. Sources disagree on its home: Lorraine, or Burgundy. The name points to the town of Auxerre. After 1950 the vine station in Colmar spread it through Alsace.', 'src': [W_AU, VIVC23(792, 'Auxerrois'), RH23('auxerrois', 'Auxerrois'), S23('https://www.plantgrape.fr/en/varieties/fruit-varieties/26', 'Auxerrois (French vine catalogue)', 'PlantGrape: IFV, INRAE and Institut Agro Montpellier')]},
    'about': {'text': 'In Alsace, a wine sold as Pinot Blanc is often partly or even all Auxerrois. It also goes into sparkling Crémant d’Alsace. France has 1,950 hectares, most of them in Alsace. In Luxembourg and Germany it is usually sold under its own name. One Alsace maker says to drink it within 3 to 5 years.', 'src': [W_AU, HL_AU]},
    'try': [{'id': 'lu-moselle-luxembourgeoise', 'why': 'Sold here under its own name', 'src': [LU_V, W_AU]}, {'id': 'fr-cremant-d-alsace', 'why': 'Often part of the sparkling blend', 'src': [W_AU]}, {'id': 'fr-cotes-de-toul', 'why': 'The small Lorraine home of the grape', 'src': [W_AU]}],
},
'elbling-weiss': {
    'also_called': 'Weisser Elbling; Gelber Elbling',
    'grown_in': 'The upper Mosel in Germany and the Moselle in Luxembourg',
    'say': {'text': 'Elbling', 'ipa': '[ˈɛlplɪŋ] (German)', 'easy': 'ELP-ling', 'src': [W_EL]},
    'taste': {'text': 'Green apple, citrus and redcurrant. Light, very fresh and low in alcohol.', 'src': [D_EL, LU_V]},
    'serving': {'text': '4–10 °C, so well chilled, says a German wine shop for a Mosel bottle.', 'src': [RI_EL]},
    'food': {'text': 'Light snacks, fish and seafood. The same shop adds trout, chicken, pasta and Asian dishes.', 'src': [D_EL, RI_EL]},
    'food_tags': ['seafood', 'poultry', 'spicy'],
    'history': {'text': 'It is often said that the Romans brought it to the Mosel about 2,000 years ago, but this is not proven. It was Germany’s most planted grape until the early 20th century. DNA tests show that one parent is Gouais Blanc.', 'src': [D_EL, W_EL, VIVC23(3865, 'Elbling Weiss')]},
    'about': {'text': 'Germany had 440 hectares in 2023, 425 of them on the Mosel. Luxembourg had 122.9 hectares in 2006. The wine is quite neutral and high in acid, so much of it is made into sparkling wine. The still wine is light and simple.', 'src': [D_EL, W_EL]},
    'try': [{'id': 'de-mosel', 'why': 'Nearly all of Germany’s Elbling grows here', 'src': [D_EL]}, {'id': 'lu-moselle-luxembourgeoise', 'why': 'The other bank of the river', 'src': [LU_V, W_EL]}],
},
'huxelrebe': {
    'grown_in': 'Rheinhessen and the Pfalz in Germany, and a little in England',
    'say': {'na': 'no checked source gives the sound of Huxelrebe.', 'src': [W_HU]},
    'taste': {'text': 'Passion fruit and mango, with spice and lively acidity. Riper grapes add a note of muscat.', 'src': [D_HU, RH23('huxelrebe', 'Huxelrebe'), W_HU]},
    'serving': {'text': '8–10 °C, says a shop for a medium sweet bottle.', 'src': [RW_HU]},
    'food': {'text': 'Sweet wines with desserts or blue cheese. Also spicy poultry dishes and fish.', 'src': [D_HU, RH23('huxelrebe', 'Huxelrebe')]},
    'food_tags': ['dessert', 'cheese', 'poultry', 'seafood'],
    'history': {'text': 'Georg Scheu bred it at Alzey, in Rheinhessen, in 1927. It is named after Fritz Huxel, a grower from Westhofen who planted it widely in the 1950s. Older books give Gutedel as a parent. The vine catalogue VIVC now gives Elbling and Muscat Précoce de Saumur.', 'src': [W_HU, RH23('huxelrebe', 'Huxelrebe'), VIVC23(5463, 'Huxelrebe')]},
    'about': {'text': 'The vine ripens early and gives large crops. When growers keep the crop small, it often reaches the sweetness of an Auslese, even in a poor year. Germany had 322 hectares in 2023: 224 in Rheinhessen and 86 in the Pfalz. The growers of Rheinhessen say that the acidity helps the wine to keep well.', 'src': [W_HU, D_HU, RH23('huxelrebe', 'Huxelrebe')]},
    'try': [{'id': 'de-rheinhessen', 'why': 'Its birthplace, and most of the vines', 'src': [D_HU, RH23('huxelrebe', 'Huxelrebe')]}, {'id': 'de-pfalz', 'why': 'The second-largest area', 'src': [D_HU]}],
},
'regner': {
    'grown_in': 'Rheinhessen in Germany, and a little in England',
    'say': {'na': 'no checked source gives the sound of Regner.', 'src': [WPDE_RE]},
    'taste': {'text': 'Flowery, with a light touch of muscat and low acidity. Close to Müller-Thurgau.', 'src': [WPDE_RE]},
    'serving': {'text': 'No checked source gives a figure for Regner alone. General guide for white wine: 9–11 °C when young and light.', 'src': [D_TEMP]},
    'food': {'na': 'no checked source gives dishes for Regner.', 'src': [WPDE_RE, GB_RE]},
    'history': {'text': 'Georg Scheu bred it at Alzey, in Rheinhessen, in 1929. It is named after Anne-Marie Regner. Older books give the table grape Seidentraube and Gamay as parents. DNA work published in 2012 showed that this was wrong: the parents are a muscat grape and Müller-Thurgau.', 'src': [WPDE_RE, VIVC23(10000, 'Regner')]},
    'about': {'text': 'It has almost gone. Germany had 124 hectares in 2001 and about 12 in 2019, all in Rheinhessen. The United Kingdom had 3.7 hectares in 2015, where some of it goes into sparkling blends.', 'src': [WPDE_RE, GB_RE]},
    'try': [{'id': 'de-rheinhessen', 'why': 'All of Germany’s Regner grows here', 'src': [WPDE_RE]}, {'id': 'gb-english', 'why': 'A few hectares, mostly for blends', 'src': [GB_RE]}],
},
'phoenix': {
    'grown_in': 'Rheinhessen, the Nahe and the Pfalz in Germany, and a little in England, Wales and Belgium',
    'say': {'na': 'no checked source gives the sound of Phoenix as a grape name.', 'src': [W_PH]},
    'taste': {'text': 'Yellow apple, honeydew melon and yellow plum in Germany. Elderflower, sage and citrus in Britain. A light touch of muscat and fresh acidity.', 'src': [BE_PH, WL_PH, JKI_PH]},
    'serving': {'text': '8–10 °C, says a shop for a dry German bottle.', 'src': [BE_PH]},
    'food': {'text': 'Poultry, light fish dishes, seafood, white meat or soft cheese. Also good before a meal, say two wine shops.', 'src': [BE_PH, WL_PH]},
    'food_tags': ['poultry', 'seafood', 'cheese'],
    'history': {'text': 'Gerhardt Alleweldt bred it in 1964 at the Geilweilerhof vine institute in the Pfalz. Its parents are Bacchus and Villard Blanc. It was entered in the German list of varieties in 1992.', 'src': [W_PH, JKI_PH, VIVC23(9224, 'Phoenix')]},
    'about': {'text': 'Villard Blanc is a hybrid that gave Phoenix strong resistance to mildew. The institute that bred it says that growers can spray up to 60% less. This also helps in the damp British climate. Germany had 48 hectares in 2008: 21 in Rheinhessen, 14 on the Nahe and 9 in the Pfalz.', 'src': [JKI_PH, W_PH, WL_PH]},
    'try': [{'id': 'de-rheinhessen', 'why': 'The largest plantings in Germany', 'src': [W_PH]}, {'id': 'de-nahe', 'why': 'The second-largest area', 'src': [W_PH]}, {'id': 'gb-welsh-regional', 'why': 'Growers here like that it ripens every year', 'src': [WL_PH]}],
},
'schoenburger': {
    'also_called': 'Schoenburger; Schonburger',
    'grown_in': 'Germany and England, and a little in Canada and the north-west of the United States',
    'say': {'na': 'no checked source gives the sound of Schönburger.', 'src': [W_SC]},
    'taste': {'text': 'Flowers, spice and a light touch of muscat, with low acidity. Sweet wines have honey, lychee and elderflower.', 'src': [BO_SC, BI_SC]},
    'serving': {'text': '10–13 °C, says Bolney in Sussex. Biddenden in Kent gives 7–9 °C for its sweet wine.', 'src': [BO_SC, BI_SC]},
    'food': {'text': 'Roast or grilled chicken, spiced dishes, firm cheese, or oily and smoked fish.', 'src': [BO_SC]},
    'food_tags': ['poultry', 'spicy', 'cheese', 'seafood'],
    'history': {'text': 'Heinrich Birk bred it at Geisenheim, in the Rheingau, from Pinot Noir and the table grape Pirovano 1. It was released in 1979.', 'src': [VIVC23(10833, 'Schönburger'), W_SC]},
    'about': {'text': 'The grapes turn pink when they are ripe, but the wine is white, or a very light blush. It ripens early, which suits cool places. Bolney gives about 16 hectares in Germany, 9 in England and 14 in Canada.', 'src': [W_SC, BO_SC, S23('https://www.gbvg.uk/node/10750', 'Schönburger 2018, Biddenden', 'Great British Vineyards Guide (gbvg.uk)', 'reliable')]},
    'try': [{'id': 'gb-english', 'why': 'Its strongest home outside Germany', 'src': [BO_SC]}, {'id': 'gb-kent', 'why': 'Sweet wine from Biddenden', 'src': [BI_SC]}],
},
})

# Tier 5, fourth nine (24 Dec 2026): Touriga Franca, Encruzado, Nerello Mascalese, Dolcetto, Graciano, Bobal, Falanghina,
# Moschofilero and St. Laurent. Taste, serving and food rest on official wine bodies, tourist boards and rule books only;
# where none says it, the row is a labelled general guide or says so.
def S24(url, title, publisher, tier='official', accessed='2026-12-24'):
    return {'url': url, 'title': title, 'publisher': publisher, 'accessed': accessed, 'tier': tier}


V24 = lambda n, name: S24(f'https://www.vivc.de/index.php?r=passport%2Fview&id={n}', f'VIVC passport {n}: {name}', 'Vitis International Variety Catalogue (VIVC), JKI Geilweilerhof', 'scholarly', '2026-12-10')
RULES24 = lambda pdo, name: S24('https://ec.europa.eu/agriculture/eambrosia/geographical-indications-register/', f'eAmbrosia single document {pdo}: {name}', 'European Commission, eAmbrosia (EU geographical indications register)', accessed='2026-12-12')
WOP24 = lambda slug, name: S24(f'https://winesofportugal.com/en/portuguese-wines/grape-varieties/{slug}/', name, 'Wines of Portugal (ViniPortugal)')
IVV24 = S24('https://www.ivv.gov.pt/wp-content/uploads/2026/03/Castas_Regiao_2025.xlsx', 'Vineyard area by grape and wine region, 2025 (in Portuguese)', 'Instituto da Vinha e do Vinho (IVV)')
IVDP24 = S24('https://www.ivdp.pt/en/wines/douro-wines/wines/', 'The wines of the Douro', 'Instituto dos Vinhos do Douro e do Porto (IVDP)')
DAO24 = S24('https://www.cvrdao.pt/en/grape-varieties/', 'Grape varieties', 'Comissão Vitivinícola Regional do Dão')
ETNA24 = S24('https://thewinesofetna.com/wines/', 'Wines (grapes of Etna)', 'Consorzio Tutela Vini Etna DOC')
ETNAT24 = S24('https://thewinesofetna.com/terroir/', 'Terroir', 'Consorzio Tutela Vini Etna DOC')
SIC24 = S24('https://siciliadoc.wine/en/the-grapes/', 'The grapes', 'Consorzio di Tutela Vini DOC Sicilia')
FARO24 = S24('https://www.visitsicily.info/itinerario/i-vini-del-nord-est/', 'I vini del nord-est della Sicilia (in Italian)', 'Visit Sicily (Regione Siciliana, tourism department)')
FAROI24 = S24('https://www.italia.it/en/sicily/things-to-do/wine-tour-north-east-sicily-things-do-see', 'Wine tour of north-east Sicily', 'Italia.it (Italian Ministry of Tourism)')
PIE24 = S24('https://www.regione.piemonte.it/web/media/10790/download', 'Dolcetto, grape of the year 2019 (in Italian)', 'Regione Piemonte')
LMR24 = S24('https://www.visitlmr.it/it/vitigni/dolcetto', 'Dolcetto (in Italian)', 'Visit Langhe Monferrato Roero (tourist board)')
LMRA24 = S24('https://www.visitlmr.it/it/vini/dolcetto-d-alba-superiore-doc', 'Dolcetto d’Alba Superiore DOC (in Italian)', 'Visit Langhe Monferrato Roero (tourist board)')
LMRD24 = S24('https://www.visitlmr.it/it/vini/dogliani-docg', 'Dogliani DOCG (in Italian)', 'Visit Langhe Monferrato Roero (tourist board)')
RIO24 = S24('https://riojawine.com/en-us/the-designation/grape-varieties/graciano/', 'Graciano', 'Consejo Regulador DOCa Rioja (riojawine.com)')
RIOF24 = S24('https://riojawine.com/en-gb/blog/reserva-or-crianza-how-do-they-differ/', 'Reserva or Crianza? How do they differ?', 'Consejo Regulador DOCa Rioja (riojawine.com)', accessed='2026-12-17')
ICE24 = S24('https://www.foodswinesfromspain.com/content/icex-foodswines/en/wine/articles/2018/april/calling-all-wine-lovers-graciano-grape-is-worth-a-second-look.html', 'Graciano grape is worth a second look (April 2018)', 'Foods and Wines from Spain (ICEX)')
UTI24 = S24('https://utielrequena.org/en/grape-bobal/', 'The Bobal grape', 'Consejo Regulador DO Utiel-Requena')
UTIB24 = S24('https://utielrequena.org/la-uva-bobal-variedad-utiel-requena/', 'La uva Bobal (in Spanish)', 'Consejo Regulador DO Utiel-Requena')
UTIF24 = S24('https://utielrequena.org/maridaje-vinos-bobal/', 'What to eat with each kind of Bobal (in Spanish)', 'Consejo Regulador DO Utiel-Requena')
GRM24 = S24('https://winesofgreece.org/varieties/moschofilero/', 'Moschofilero', 'Wines of Greece (National Inter-Professional Organization of Vine and Wine of Greece)')
GRP24 = S24('https://winesofgreece.org/pdo/pdo-mantinia/', 'PDO Mantinia', 'Wines of Greece (National Inter-Professional Organization of Vine and Wine of Greece)')
GRA24 = S24('https://winesofgreece.org/articles/moschofilero-mantinia/', 'Moschofilero, Mantinia', 'Wines of Greece (National Inter-Professional Organization of Vine and Wine of Greece)')
GRV24 = S24('https://www.visitgreece.gr/en/blog/travel-tips/top-6-wines-you-need-to-try-on-your-next-trip-to-greece', 'Top 6 wines you need to try on your next trip to Greece', 'Visit Greece (Greek National Tourism Organisation)')
AUT24 = S24('https://www.austrianwine.com/our-wine/grape-varieties/red-wine/st-laurent', 'Sankt Laurent', 'Austrian Wine Marketing Board (austrianwine.com)')
DWI24 = S24('https://symphonia-typo3-prod.deutscheweine.de/en/our-wine/grape-varieties/grape-variety/95/st-laurent', 'St. Laurent (grape variety)', 'Deutsches Weininstitut (Wines of Germany)')
DWIT24 = S24('https://www.winesofgermany.com/our-wine/wine-tasting/wine-tasting/170/wine-tasting', 'Wine tasting (serving temperatures)', 'Deutsches Weininstitut (Wines of Germany)', accessed='2026-12-22')
CZ24 = S24('https://www.vinarskecentrum.cz/en/o-vine/modre-odrudy', 'Main red varieties', 'National Wine Centre, Czech Republic (vinarskecentrum.cz)')

G.update({
'touriga-franca': {
    'also_called': 'Touriga Francesa, its older name',
    'grown_in': 'Northern Portugal, above all the Douro',
    'say': {'na': 'the checked sources give the sound of Touriga (toh-REE-guh) but not of Franca.', 'src': [S24('https://en.wiktionary.org/wiki/touriga', '“touriga”, pronunciation', 'Wiktionary (CC BY-SA 4.0)', 'reliable', '2026-12-22')]},
    'taste': {'text': 'Lots of blackberry, with rose, rock rose and wild flowers. Deep in colour, with firm but velvety tannin.', 'src': [WOP24('touriga-franca', 'Touriga Franca')]},
    'serving': {'text': 'Young Douro reds at 13–15 °C, aged ones at 16–18 °C (IVDP guide for Douro reds, not for this grape alone).', 'src': [IVDP24]},
    'food': {'text': 'Red meat, barbecue and cold cuts. Wines of Portugal also suggests cod and octopus.', 'src': [WOP24('touriga-franca', 'Touriga Franca')]},
    'food_tags': ['meat', 'pork', 'seafood'],
    'history': {'text': 'Its old name means “French”, but it comes from Portugal. DNA work shows that it is a cross of two Portuguese grapes, Marufo and Touriga Nacional.', 'src': [V24(12593, 'Touriga Franca')]},
    'about': {'text': 'It is the most planted grape in the Douro: 29% of the vineyard in 2025, about 12,700 hectares. It is one of the five grapes officially recommended for Port. Growers like it because it resists disease and crops well every year. It is mostly blended, often with Touriga Nacional and Tinta Roriz.', 'src': [IVV24, WOP24('touriga-franca', 'Touriga Franca')]},
    'try': [{'id': 'pt-douro', 'why': 'The most planted grape, in most red blends', 'src': [IVV24, WOP24('touriga-franca', 'Touriga Franca')]}, {'id': 'pt-porto', 'why': 'One of the five recommended Port grapes', 'src': [WOP24('touriga-franca', 'Touriga Franca')]}, {'id': 'pt-tavora-varosa', 'why': '12% of the vineyard, just south of the Douro', 'src': [IVV24]}],
},
'encruzado': {
    'also_called': 'Salgueirinho',
    'grown_in': 'The Dão, in the centre of Portugal, and almost nowhere else',
    'say': {'na': 'no checked source gives the sound of Encruzado.', 'src': [WOP24('encruzado', 'Encruzado')]},
    'taste': {'text': 'Rose, violet and light citrus, with a touch of pine resin and sometimes a mineral note. Hazelnut and pine nut come with age. Rich, but fresh and well balanced.', 'src': [WOP24('encruzado', 'Encruzado'), DAO24]},
    'serving': {'text': 'General guide for white wine: 10–12 °C for a lively young wine, 12–14 °C for a fuller or older one.', 'src': [BIVB_T5]},
    'food': {'text': 'Cod, oily fish and strong seafood, white meat stew, game birds, risotto and sheep’s cheese.', 'src': [WOP24('encruzado', 'Encruzado')]},
    'food_tags': ['seafood', 'poultry', 'cheese'],
    'history': {'text': 'It is a grape of the Dão. The vine catalogue lists it as Portuguese, but its parents are not known.', 'src': [DAO24, V24(3909, 'Encruzado')]},
    'about': {'text': 'Wines of Portugal calls it one of the country’s very best white grapes. The Dão had about 670 hectares in 2025, 7% of its vineyard. It keeps sugar and acidity in balance as it ripens, so the wines can age very well. It is bottled alone or leads a blend.', 'src': [WOP24('encruzado', 'Encruzado'), IVV24, DAO24]},
    'try': [{'id': 'pt-dao', 'why': 'Its home, and the leading white grape there', 'src': [DAO24]}],
},
'nerello-mascalese': {
    'also_called': 'Niureddu Mascalese',
    'grown_in': 'Sicily, above all on the slopes of Mount Etna',
    'say': {'na': 'no checked source gives the sound of Nerello Mascalese.', 'src': [SIC24]},
    'taste': {'text': 'Light ruby red, turning garnet, with fruit and a mineral note. High acidity and a dry grip of tannin, but fine and elegant.', 'src': [ETNA24, SIC24]},
    'serving': {'text': 'General guide for red wine: 16–17 °C. No checked source gives a figure for this grape.', 'src': [BIVB_T5]},
    'food': {'text': 'For Faro, the red it makes near Messina: meat with Mediterranean herbs, game, aubergine and aged cheese.', 'src': [FARO24, FAROI24]},
    'food_tags': ['meat', 'game', 'cheese'],
    'history': {'text': 'It is thought to take its name from the old county of Mascali, on the east side of Etna. The writer Sestini described the “Nigrelli” vines in 1760. DNA work gives its parents as Sangiovese and Mantonico Bianco.', 'src': [ETNA24, SIC24, V24(8480, 'Nerello Mascalese')]},
    'about': {'text': 'It ripens very late, in the middle of October. The Etna growers compare it to Nebbiolo for that, and to Pinot Noir for the way it shows each site. A red Etna is at least 80% Nerello Mascalese. The wines suit ageing.', 'src': [ETNA24, SIC24]},
    'try': [{'id': 'it-etna', 'why': 'At least 80% of every red Etna', 'src': [ETNA24]}, {'id': 'it-faro', 'why': 'Blended with Nerello Cappuccio and Nocera, by the Strait of Messina', 'src': [FAROI24]}],
},
'dolcetto': {
    'also_called': 'Ormeasco; Uva di Ovada, an old name',
    'grown_in': 'Piedmont, in north-west Italy: the Langhe and Monferrato hills',
    'say': {'text': 'Dolcetto', 'ipa': '[dolˈtʃetto] (Italian)', 'easy': 'dol-CHET-toh', 'src': [S24('https://en.wikipedia.org/wiki/Dolcetto', 'Dolcetto', 'Wikipedia (CC BY-SA 4.0)', 'reliable')]},
    'taste': {'text': 'Ruby red and fruity, with an almond note and a pleasant bitter touch. Dry, with fairly low acidity.', 'src': [LMRA24, LMR24, PIE24]},
    'serving': {'text': '16–18 °C for a Dolcetto d’Alba Superiore, in a wide, rounded glass. Dogliani at 16–20 °C.', 'src': [LMRA24, LMRD24]},
    'food': {'text': 'An everyday red: thin egg pasta with meat sauce, small filled pasta, mushrooms, boiled meats, white meat, cold cuts and fresh cheese.', 'src': [LMRA24, LMRD24]},
    'food_tags': ['pasta', 'meat', 'pork', 'cheese'],
    'history': {'text': 'A document of 1593 from Dogliani is the first known to name it. The name probably comes from a Piedmontese word for the sweet, soft pulp. The wine itself is dry.', 'src': [LMR24]},
    'about': {'text': 'It ripens in the middle of September. Three places have the top Italian rank, DOCG, for Dolcetto alone: Dogliani, Diano d’Alba and Ovada. Dolcetto d’Alba is the one made most.', 'src': [LMR24, PIE24, LMRA24]},
    'try': [{'id': 'it-dogliani', 'why': 'Known for structure and body', 'src': [PIE24]}, {'id': 'it-dolcetto-d-alba', 'why': 'The Dolcetto made most', 'src': [LMRA24]}, {'id': 'it-dolcetto-di-ovada-superiore', 'why': 'Here it was once called Uva di Ovada', 'src': [PIE24]}],
},
'graciano': {
    'also_called': 'Tintilla de Rota; Morrastel',
    'grown_in': 'Rioja and Navarra, in northern Spain',
    'say': {'na': 'no checked source gives the sound of Graciano.', 'src': [RIO24]},
    'taste': {'text': 'Red and black fruit, flowers, liquorice and a menthol note. Deep red with violet glints, fresh and tannic. Age brings leather and balsamic notes.', 'src': [RIO24, ICE24]},
    'serving': {'text': 'General guide for red wine: 16–17 °C. No checked source gives a figure for this grape.', 'src': [BIVB_T5]},
    'food': {'text': 'General guide for Rioja reds, not for this grape alone: pasta, grilled meat and barbecue with a Crianza, red meat with a Reserva.', 'src': [RIOF24]},
    'food_tags': ['meat', 'pasta'],
    'history': {'text': 'Rioja counts it as its own native grape. It gives few grapes and was hard to ripen, and in Navarra it had almost disappeared. Better work in the vineyard and warmer years have brought it back.', 'src': [RIO24, ICE24]},
    'about': {'text': 'It is only about 2% of the vines in Rioja. A little goes into Tempranillo wines made for ageing, where it adds colour, freshness and scent. A few makers bottle it alone. It likes cool clay and limestone soils, and stands up well to mildew.', 'src': [RIO24, ICE24]},
    'try': [{'id': 'es-rioja', 'why': 'Its home, mostly in blends with Tempranillo', 'src': [RIO24]}, {'id': 'es-navarra', 'why': 'Some makers bottle it alone', 'src': [ICE24]}],
},
'bobal': {
    'also_called': 'Tinto de Requena',
    'grown_in': 'Eastern Spain: the hills inland from Valencia, and Manchuela next door',
    'say': {'na': 'no checked source gives the sound of Bobal.', 'src': [UTIB24]},
    'taste': {'text': 'Reds: red and black fruit, then ripe cherry with age, with deep colour, good body and fresh acidity. Rosés: strawberry and raspberry.', 'src': [UTIB24, UTI24]},
    'serving': {'text': '14–16 °C for a young red, 16–17 °C for a Crianza, 17–18 °C for a Gran Reserva and 10–12 °C for a rosé.', 'src': [UTIF24]},
    'food': {'text': 'Young red: paella, oven-baked rice, tapas and cured sausage. Crianza: steak, roast lamb, stews and mushrooms. Rosé: seafood rice, grilled fish and warm salads.', 'src': [UTIF24]},
    'food_tags': ['meat', 'pork', 'seafood', 'vegetables'],
    'history': {'text': 'It is the native red grape of Utiel-Requena. In the early 1800s the botanist Simón de Rojas Clemente gave it a Latin name that means “very austere”. Wine has been made in the district without a break since the time of the ancient Iberians.', 'src': [UTIB24]},
    'about': {'text': 'Utiel-Requena has 18,933 hectares of it, by far its most planted grape. Many vines are over 40 years old and grow as low bushes with no watering. Their deep roots find water in the dry summers. The best reds keep well.', 'src': [UTI24, UTIB24]},
    'try': [{'id': 'es-utiel-requena', 'why': 'Its home, with 18,933 hectares', 'src': [UTI24]}, {'id': 'es-manchuela', 'why': 'Scented wines with bright acidity', 'src': [RULES24('PDO-ES-A0046', 'Manchuela')]}],
},
'falanghina-flegrea': {
    'grown_in': 'Campania, around Naples and Benevento in southern Italy',
    'say': {'na': 'no checked source gives the sound of Falanghina.', 'src': [V24(4049, 'Falanghina Flegrea')]},
    'taste': {'text': 'Flowers and fruit, pale straw yellow. Dry, fresh and balanced (Falanghina del Sannio rule book).', 'src': [RULES24('PDO-IT-A0248', 'Falanghina del Sannio')]},
    'serving': {'text': 'General guide for white wine: 10–12 °C for a lively young wine, 12–14 °C for a fuller one. No checked source gives a figure for this grape.', 'src': [BIVB_T5]},
    'food': {'na': 'no official source that we could read gives food for Falanghina.', 'src': [RULES24('PDO-IT-A0248', 'Falanghina del Sannio')]},
    'history': {'text': 'The name probably comes from the “falanga”, the local word for the wooden stake that holds up the vine. In the Campi Flegrei, by the sea west of Naples, some vines are a century old and still trained the old way.', 'src': [RULES24('PDO-IT-A0239', 'Campi Flegrei')]},
    'about': {'text': 'Two different grapes share the name: Falanghina Flegrea and Falanghina Beneventana. The wine rules just say “Falanghina”. This page is about the Flegrea. Falanghina del Sannio must be at least 85% Falanghina, and is also made sparkling and sweet.', 'src': [V24(4049, 'Falanghina Flegrea'), RULES24('PDO-IT-A0248', 'Falanghina del Sannio')]},
    'try': [{'id': 'it-falanghina-del-sannio', 'why': 'The area named after the grape', 'src': [RULES24('PDO-IT-A0248', 'Falanghina del Sannio')]}, {'id': 'it-campi-flegrei', 'why': 'Volcanic soils by the sea at Naples', 'src': [RULES24('PDO-IT-A0239', 'Campi Flegrei')]}],
},
'moschofilero': {
    'also_called': 'Fileri',
    'grown_in': 'The Peloponnese in southern Greece, above all the high plain of Mantinia',
    'say': {'text': 'Moschofilero', 'easy': 'mos-koh-FEE-leh-roh', 'src': [S24('https://ec.europa.eu/agriculture/eambrosia/geographical-indications-register/', 'eAmbrosia single document PDO-GR-A1554 (Mantinia): Greek name Μοσχοφίλερο, whose accent marks the stressed syllable', 'European Commission, eAmbrosia (EU geographical indications register)', accessed='2026-12-12')]},
    'taste': {'text': 'Rose petals, citrus and green fruit. Light, with crisp acidity and not much alcohol. The wine is pale lemon, at times with a hint of pink.', 'src': [GRM24, GRP24]},
    'serving': {'text': 'General guide for lively white wine: 10–12 °C. No checked source gives a figure for this grape.', 'src': [BIVB_T5]},
    'food': {'text': 'Seafood and sushi, chicken, green salads, white cheese, and dishes from the Middle East and Asia. Also good before a meal.', 'src': [GRV24, GRA24]},
    'food_tags': ['seafood', 'poultry', 'cheese', 'vegetables', 'spicy'],
    'history': {'text': 'It has grown in Greece for centuries. Mantinia, in Arkadia, became a protected wine area in 1971.', 'src': [GRA24, GRP24]},
    'about': {'text': 'The skins are pink or greyish, but the wine is nearly always white. Mantinia must be at least 85% Moschofilero. Its vineyards lie about 660 metres up, and higher on the slopes, so the grapes ripen late and stay fresh. Some of it is made sparkling. Most is for drinking young.', 'src': [GRM24, GRP24]},
    'try': [{'id': 'gr-mantineia', 'why': 'Its home, on a high plain at about 660 metres', 'src': [GRP24]}],
},
'saint-laurent': {
    'also_called': 'Sankt Laurent (Austria); Svatovavřinecké (Czechia)',
    'grown_in': 'Austria, Czechia and Germany',
    'say': {'na': 'no checked source gives the sound of St. Laurent.', 'src': [AUT24]},
    'taste': {'text': 'Sour cherry above all, with elderberry, plum jam or blackcurrant. Dark, dense and fruity, turning velvety with age.', 'src': [AUT24, DWI24, CZ24]},
    'serving': {'text': 'General guide for red wine: 14–16 °C for a light one, 16–18 °C when ripe and full.', 'src': [DWIT24]},
    'food': {'text': 'Game, red meat, and mature or soft blue cheese. In Czechia, the roast goose of St. Martin’s day.', 'src': [CZ24, DWI24]},
    'food_tags': ['game', 'meat', 'poultry', 'cheese'],
    'history': {'text': 'It is named after St. Lawrence’s day, 10 August, when the grapes start to change colour. Pinot Noir is one of its parents. Its home is not settled: Austria’s wine body says probably Lower Austria, Germany’s says Alsace or elsewhere in France.', 'src': [AUT24, DWI24, V24(10470, 'Saint Laurent')]},
    'about': {'text': 'Austria has 588 hectares, mostly in the Thermenregion and northern Burgenland. Czechia has about 690 hectares, 4% of its vines, and uses it for young St. Martin’s wine. Germany almost lost it in the 1960s: it had 68 hectares in 1995 and 561 in 2023.', 'src': [AUT24, CZ24, DWI24]},
    'try': [{'id': 'at-thermenregion', 'why': 'One of its two main homes in Austria', 'src': [AUT24]}, {'id': 'cz-morava', 'why': 'The Czech home of the grape, and of St. Martin’s wine', 'src': [CZ24]}, {'id': 'de-pfalz', 'why': 'The most in Germany: 255 hectares', 'src': [DWI24]}],
},
})


if __name__ == '__main__':
    import p4_sounds
    p4_sounds.apply_grapes(G)
    PRICE_KEY = re.compile(r'price|cost|budget|prix|preis|precio|prezzo', re.I)
    PRICE_VAL = re.compile(r'\b(?:prices?|priced|pricing|per\s+bottle)\b|[€£]\s*\d|\d\s*[€£]|\$\s*\d|\b(?:EUR|USD|GBP)\s*\d|\d\s*(?:EUR|USD|GBP)\b', re.I)
    def no_price(o, where):
        if isinstance(o, dict):
            for k, v in o.items():
                assert not PRICE_KEY.search(k), f'{where}: price field {k!r} is not allowed (owner decision)'
                if isinstance(v, str) and k != 'url':
                    assert not PRICE_VAL.search(v), f'{where}.{k}: price/currency wording not allowed: {v!r}'
                no_price(v, f'{where}.{k}')
        elif isinstance(o, list):
            for i, v in enumerate(o):
                no_price(v, f'{where}[{i}]')
    for gid, g in G.items():
        no_price(g, gid)
    OUT.write_text(json.dumps({'checked': '2026-12-24', 'grapes': G}, ensure_ascii=False, indent=1))
    print(len(G), 'grape guides written')
