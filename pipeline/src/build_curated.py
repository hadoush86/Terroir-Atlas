"""Curated typical guidance for the first seven regions: data/curated/<id>.json + data/web/curated.json (index).

Every entry is TYPICAL guidance (what the region's own wine body, or a named reliable source, says is usual), never a rule.
Each line carries the source it was read from (checked 2026-12-16). Where no official or reliable source was found the
field says "Not available" and why. Wording is our own summary of the source, not a copy.

Run: python3 pipeline/src/build_curated.py
"""
from urllib.parse import unquote
import json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / 'data/curated'
ACC = '2026-12-16'


def S(url, title, publisher, tier='official'):
    return {'url': url, 'title': title, 'publisher': publisher, 'accessed': ACC, 'tier': tier}


def S3(url, title, publisher, tier='official'):
    return {**S(url, title, publisher, tier), 'accessed': '2026-12-18'}


WIKT3 = lambda word: S3(f'https://en.wiktionary.org/wiki/{word}', f'“{unquote(word)}”, pronunciation', 'Wiktionary (CC BY-SA 4.0)', 'reliable')


# ---------------------------------------------------------------- sources (all read on 2026-12-16; Champagne, Barolo, Napa refreshed 2026-12-18)
CH_SERVE = S3('https://www.champagne.fr/en/champagne-tasting/preparations-for-drinking-champagne', 'Preparations for drinking Champagne', 'Comité Champagne')
CH_GRAPES = S3('https://www.champagne.fr/en/about-champagne/a-great-blended-wine/champagne-and-its-grape-varieties', 'Champagne and its grape varieties', 'Comité Champagne')
CH_GLANCE = S3('https://www.champagne.fr/en/find-out-more/champagne-at-a-glance', 'Champagne at a glance (key figures 2025)', 'Comité Champagne')
CH_MADE = S3('https://www.champagne.fr/en/about-champagne/how-champagne-is-made', 'How Champagne is made', 'Comité Champagne')
CH_TASTE = S3('https://www.champagne.fr/en/champagne-tasting/the-tasting-experience', 'The tasting experience (aromas and palate)', 'Comité Champagne')
CH_CLIMATE = S3('https://www.champagne.fr/en/about-champagne/the-champagne-terroir/champagne-and-its-climate', 'Champagne and its climate', 'Comité Champagne')
TF_CHAMP = S3('https://www.tastefrance.com/magazine/wine/5-champagne-pairings-and-2-tips-holiday-menus', '5 champagne pairings and 2 tips for holiday menus', 'Taste France (French Ministry of Agriculture and Food Sovereignty)', 'reliable')
CB_SERVE = S('https://www.chablis-wines.com/tasting/the-art-of-tasting/serving/serving,1835,7682.html', 'Serving Chablis', 'BIVB (Bureau Interprofessionnel des Vins de Bourgogne), chablis-wines.com')
CB_STORE = S('https://www.chablis-wines.com/tasting/the-art-of-tasting/10-storage-tips/tips-for-storing-chablis,1837,7684.html', 'Tips for storing Chablis', 'BIVB, chablis-wines.com')
CB_FOOD = S('https://www.chablis-wines.com/tasting/chablis-awakens-the-senses/local-cuisine/local-cuisine,1841,7687.html', 'Chablis and local cuisine', 'BIVB, chablis-wines.com')
CB_MAKE = S('https://www.chablis-wines.com/explore/the-life-of-a-wine/winemaking-and-ageing/vinification-and-ageing,3231,15305.html', 'Vinification and ageing', 'BIVB, chablis-wines.com')
CB_CH = S('https://www.chablis-wines.com/explore/chablis-appellations/chablis/chablis,1818,7660.html', 'Chablis appellation', 'BIVB, chablis-wines.com')
CB_PC = S('https://www.chablis-wines.com/explore/chablis-appellations/chablis-premier-cru/chablis-premier-cru,1819,7661.html', 'Chablis Premier Cru appellation', 'BIVB, chablis-wines.com')
CB_GC = S('https://www.chablis-wines.com/explore/chablis-appellations/chablis-grand-cru/chablis-grand-cru,1820,7663.html', 'Chablis Grand Cru appellation', 'BIVB, chablis-wines.com')
CB_PETIT = S('https://www.chablis-wines.com/explore/chablis-appellations/petit-chablis/petit-chablis,1817,7659.html', 'Petit Chablis appellation', 'BIVB, chablis-wines.com')
BIVB_TEMP = S('https://www.bourgogne-wines.com/tips-and-tastings/choosing-and-serving-wine/serving-wine/what-temperature/serving-temperature-revealing-aromas,3465,17603.html', 'Serving temperature, revealing aromas (general guide by wine type)', 'BIVB, bourgogne-wines.com')
BIVB_CARAFE = S('https://www.bourgogne-wines.com/tips-and-tastings/choosing-and-serving-wine/serving-wine/using-a-carafe-or-decanter/using-a-carafe-or-decanter-to-express-the-full-aromatic-personality-of-a-wine,3463,17601.html', 'Using a carafe or decanter (general guide)', 'BIVB, bourgogne-wines.com')
BAROLO = S3('https://www.langhevini.it/en/le-denominazioni-tutelate-dal-consorzio/barolo-docg/', 'Barolo DOCG', 'Consorzio di Tutela Barolo Barbaresco Alba Langhe e Dogliani')
LANGHE = S3('https://www.langhevini.it/en/langhe/', 'Langhe (gastronomic pairings)', 'Consorzio di Tutela Barolo Barbaresco Alba Langhe e Dogliani')
NZ_REGION = S('https://www.nzwine.com/en/regions/marlborough/', 'Marlborough', 'New Zealand Winegrowers (nzwine.com)')
NZ_SB = S('https://www.nzwine.com/en/winestyles/sauvignonblanc/', 'Sauvignon Blanc', 'New Zealand Winegrowers (nzwine.com)')
WM_VAR = S('https://www.marlboroughwinenz.com/varieties', 'Varieties', 'Wine Marlborough (regional wine body)')
WOFA_MALBEC = S('https://winesofargentina.org/en/varieties/malbec', 'Malbec', 'Wines of Argentina')
WOFA_MZA = S('https://winesofargentina.org/en/provinces/mendoza', 'Mendoza', 'Wines of Argentina')
BAR_SHIRAZ = S('https://www.barossa.com/wine/varieties/shiraz/', 'Barossa Shiraz', 'Barossa Australia (Barossa Grape & Wine Association)')
BAR_OVC = S('https://www.barossa.com/wine/vineyards/old-vine-charter/', 'Barossa Old Vine Charter', 'Barossa Australia (Barossa Grape & Wine Association)')
BIVB_GLASS = S('https://www.bourgogne-wines.com/tips-and-tastings/choosing-and-serving-wine/serving-wine/what-kind-of-glass/choosing-the-right-wine-glass-for-an-intense-tasting-experience,3464,17602.html', 'Choosing the right wine glass (general guide)', 'BIVB, bourgogne-wines.com')
# read 2026-12-17
HALLIDAY = {**S('https://www.winecompanion.com.au/imported/locations/sa/barossa/barossa-valley', 'Barossa Valley (facts from James Halliday’s Wine Atlas of Australia)', 'Halliday Wine Companion', 'reliable'), 'accessed': '2026-12-17'}
BECKETT_SHIRAZ = {**S('https://www.matchingfoodandwine.com/news/pairings/5-of-the-best-food-pairings-for-australian-shiraz/', 'Six of the best food pairings for Australian Shiraz (Fiona Beckett, 26 Jan 2025)', 'Matching Food & Wine', 'reliable'), 'accessed': '2026-12-17'}
SA_CRUSH = {**S('https://www.safarmer.com.au/crush-survey-shows-a-rebound-in-2025/', 'Crush survey shows a rebound in 2025 (reporting Wine Australia’s SA Winegrape Crush Survey 2025)', 'SA Farmer (South Australian Farmers Federation)', 'reliable'), 'accessed': '2026-12-17'}
NVV = S3('https://napavintners.com/napa_valley/', 'About the Napa Valley AVA', 'Napa Valley Vintners (napavintners.com)')
NVV_CS = S3('https://wine.napavintners.com/wine/cabernet-sauvignon', 'Napa Valley Cabernet Sauvignon: facts, pairings, history', 'Napa Valley Vintners (wine.napavintners.com)')
VISIT_NAPA = S('https://www.napavalley.com/blog/napa-valley-cabernet-sauvignon/', 'Napa Valley Cabernet Sauvignon: its history, character and pairings (Shana Clarke, 25 Jan 2023)', 'Visit Napa Valley (napavalley.com)', 'reliable')


def WIKT(word):
    return S(f'https://en.wiktionary.org/wiki/{word}', f'“{unquote(word)}”, pronunciation', 'Wiktionary (CC BY-SA 4.0)', 'reliable')


NA = lambda why: {'na': why}
NO_FOOD_BODY = 'Not available: the region’s official wine body publishes no food pairings, and no other reliable source has been checked yet.'
RED_TEMP = {'text': '16–17 °C, the general guide for red wine; above about 18 °C the alcohol starts to taste hot.', 'general': True, 'src': [BIVB_TEMP]}
RED_DECANT = {'text': 'General guidance: a carafe helps young, closed wines open up; an old wine is best poured off its deposit just before serving.', 'general': True, 'src': [BIVB_CARAFE]}
NO_GLASS = NA('Not available: no checked source gives a glass for this wine.')
RED_GLASS = {'text': 'General guidance for red wine: a stemmed glass with a wide, rounded bowl that closes in at the top; fill it to about a third and hold it by the foot.', 'general': True, 'src': [BIVB_GLASS]}
WHITE_TEMP = {'text': 'General guide for white wine: 10–12 °C for lively, fruity whites, 12–14 °C for fuller ones.', 'general': True, 'src': [BIVB_TEMP]}
WHITE_GLASS = {'text': 'General guidance for white wine: a stemmed glass with a narrower bowl than a red-wine glass, closing in at the top; fill it to about a third and hold it by the foot.', 'general': True, 'src': [BIVB_GLASS]}

CDC6 = lambda n, name: {'url': f'https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/{n}', 'title': f'Cahier des charges: {name}', 'publisher': 'INAO / Ministère de l’Agriculture, via European Commission eAmbrosia', 'accessed': '2026-12-22', 'tier': 'official'}

C = {}

C['fr-chablis'] = {
    'checked': '2026-12-22',
    'wine': 'Chablis', 'colour': 'white', 'grape': 'Chardonnay',
    'say': [{'text': 'Chablis', 'ipa': '/ʃaˈbliː/', 'easy': 'sha-BLEE', 'src': [WIKT('Chablis')]}],
    'style': {'text': 'Dry, lively white with citrus and floral notes over a mineral background. The higher levels gain structure, length and keeping power.', 'src': [CB_CH, CB_PETIT, CB_PC]},
    'taste': {'text': 'Petit Chablis: floral and citrus, light and zesty. Premier cru: structured, long, needs a little air. Grand cru: flint, linden, nuts and honey; a hint of mousseron mushroom is typical.', 'src': [CB_PETIT, CB_PC, CB_GC]},
    'oak': {'text': 'Oak barrels are used sparingly, mainly for premier and grand cru, and the share of new oak is often low.', 'src': [CB_MAKE]},
    'grapes': {'text': '100 % Chardonnay, by the rules.', 'src': [CDC6(5287, 'Chablis')]},
    'area': {'text': '3,720 ha in production for the Chablis appellation (2025), in 17 communes along the Serein valley near Auxerre. Slopes of Kimmeridgian marl, about 150 million years old and full of tiny comma-shaped oyster shells, lie under a cap of hard limestone, no higher than 320 m.', 'src': [CB_CH, CDC6(5287, 'Chablis')]},
    'levels': {'text': 'Of all Chablis wine: Chablis 65 %, Petit Chablis 21 %, Premier Cru 13 %, Grand Cru 1 %. There are 40 premier cru climats and 7 grand cru climats.', 'src': [CB_CH, CB_PETIT, CB_PC, CB_GC]},
    'temp': {'text': 'Petit Chablis 8 °C as an aperitif, 9–10 °C with food; Chablis and Premier Cru 10–11 °C; Grand Cru 12–14 °C.', 'src': [CB_SERVE]},
    'glass': {'text': 'A stemmed glass, wide at the base and narrowing at the top like a tulip; hold it by the foot.', 'src': [CB_SERVE]},
    'decant': {'text': 'Most Chablis is poured straight from the bottle; some young wines gain from being decanted half an hour before.', 'src': [CB_SERVE]},
    'age': {'text': 'Petit Chablis: about 2 years. Chablis: young, or 5 years and more. Premier Cru: 5–10 years. Grand Cru: 10–15 years, sometimes longer.', 'src': [CB_PETIT, CB_STORE, CB_PC, CB_GC]},
    'food': {'text': 'Local matches: jambon à la chablisienne with a Chablis of 3–5 years; andouillette with a premier cru of 6–8 years; Soumaintrain cheese with Petit Chablis or Chablis, and older cheeses with premier or grand cru.', 'src': [CB_FOOD]},
    'foods': ['pork', 'cheese'],  # tags for the food filter, read from the 'food' line above
    'try': [{'id': 'fr-petit-chablis', 'why': 'Same grape (Chardonnay only), lighter and earlier-drinking'},
            {'id': 'fr-chablis-grand-cru', 'why': 'Same grape, the seven top climats: fuller and longer-lived'}],
    'producers': {'tiers': [], 'note': 'Tiers not given: no official or reliable source that ranks Chablis producers has been checked. The names under “Producers to know” come from the BIVB, unranked.'},
}

C['fr-champagne'] = {
    'wine': 'Champagne', 'colour': 'sparkling', 'grape': 'Pinot Noir, Chardonnay, Meunier',
    'say': [{'text': 'Champagne', 'ipa': '/ʃæmˈpeɪn/', 'easy': 'sham-PAYN', 'src': [WIKT('champagne')]}],
    'style': {'text': 'A blended sparkling wine. Chardonnay brings freshness and chalky minerality, Pinot Noir body and punch, and Meunier roundness and unctuous texture. About 90 % of Champagne is Brut; sweetness levels run from Extra Brut (0–6 g/l) and Brut (under 12 g/l) to Demi-sec (32–50) and Doux (over 50). Blanc de Blancs is made from white grapes only.', 'src': [CH_GRAPES, CH_SERVE, CH_TASTE]},
    'taste': {'text': 'Fine, lively bubbles lift aromas that evolve with age: Chardonnay brings white flowers (hawthorn, acacia, orange blossom), citrus, apple, pear and a brisk, saline chalky minerality; Pinot Noir and Meunier add stone fruit (peach, apricot), red and black berries, floral notes and spice.', 'src': [CH_TASTE]},
    'grapes': {'text': 'Vineyard (34,200 ha): Pinot Noir 38 %, Chardonnay 32 %, Meunier 30 % (2025); five other old varieties make up about 0.3 %.', 'src': [CH_GLANCE, CH_GRAPES]},
    'area': {'text': '34,200 ha across 3 regions, 5 départements and 319 villages, with 16,460 growers, 120 cooperatives and 410 houses. Near the northern limit of vine growing (Reims at 49°5 N, Épernay at 49° N), where sloping hillsides and a cool climate keep natural acidity high.', 'src': [CH_GLANCE, CH_CLIMATE]},
    'temp': {'text': '8–10 °C: chilled, not ice-cold. 20–30 minutes in an ice bucket before serving.', 'src': [CH_SERVE, CH_TASTE]},
    'glass': {'text': 'A tall, bulbous tulip-shaped glass narrowing at the top; flutes and coupes do not show it at its best.', 'src': [CH_SERVE, CH_TASTE]},
    'decant': {'text': 'Not decanted. Pour in two stages: a little first to let the aromas show, then fill.', 'src': [CH_SERVE]},
    'age': {'text': 'At least 15 months of maturation in the cellar, counted from the second fermentation.', 'src': [CH_MADE]},
    'food': {'text': 'Brut nature (zero dosage) with smoked salmon toasts as an aperitif; Blanc de Blancs with seafood, shellfish and fish; blended Champagne with roast poultry (turkey, capon); Blanc de Noirs with red meat or game in sauce; mature Champagne (10–15 years) with bloomy-rind cheeses like Brie or Brillat-Savarin; young rosé with citrus-based desserts.', 'src': [TF_CHAMP]},
    'foods': ['seafood', 'poultry', 'meat', 'cheese'],
    'try': [{'id': 'it-franciacorta', 'why': 'Also sparkling from Chardonnay and Pinot Noir, by its rules'},
            {'id': 'fr-cremant-de-bourgogne', 'why': 'Sparkling, with Chardonnay among its permitted grapes'}],
    'producers': {'tiers': [
        {'tier': 'The big houses', 'name': 'Champagne Houses (maisons)', 'why': '191.9 million of the 266.1 million bottles shipped in 2025: the big brands most lists carry.', 'src': [CH_GLANCE]},
        {'tier': 'Growers and cooperatives', 'name': 'Growers and cooperatives', 'why': '74.2 million bottles in 2025: wines from the families and cooperatives that grow the grapes.', 'src': [CH_GLANCE]}],
        'note': 'Shown as producer types, from the Comité Champagne’s own figures; no source that ranks individual houses has been checked. The houses under “Producers to know” are members listed by the Union des Maisons de Champagne, unranked.'},
}

C['it-barolo'] = {
    'wine': 'Barolo', 'colour': 'red', 'grape': 'Nebbiolo',
    'say': [{'text': 'Barolo', 'ipa': '/bəˈroʊloʊ/', 'easy': 'buh-ROH-loh', 'src': [WIKT('Barolo')]},
            {'text': 'Nebbiolo', 'ipa': '/ˌnɛbiˈoʊloʊ/', 'easy': 'neb-ee-OH-loh', 'src': [WIKT('Nebbiolo')]}],
    'style': {'text': '100 % Nebbiolo; elegant and powerful at the same time.', 'src': [BAROLO]},
    'taste': {'text': 'Full, intense garnet. Fruity and spicy aromas of small red fruit, cherries in spirit and jam, rose and withered violet, cinnamon, pepper, nutmeg, vanilla and sometimes liquorice, cocoa, tobacco and leather. Harmonious on the palate with elegant, complex tannins.', 'src': [BAROLO]},
    'temp': RED_TEMP, 'decant': RED_DECANT, 'glass': RED_GLASS,
    'age': {'text': 'By the rules: at least 38 months (three years beyond the two months following the harvest), including 18 months in oak wood; at least 62 months (five years beyond those two months) for Riserva.', 'src': [BAROLO]},
    'area': {'text': 'Produced in 11 communes in the Langhe hills south of Alba: Barolo, Serralunga d’Alba and Castiglione Falletto in full, and parts of La Morra, Monforte, Verduno, Novello, Grinzane Cavour, Diano d’Alba, Cherasco and Roddi. Official Additional Geographical Mentions (MGA) were recognised in 2010.', 'src': [BAROLO]},
    'food': {'text': 'Local dishes of the Langhe (the Consorzio’s regional pairings, not Barolo-only): carne all’albese, vitello tonnato, tajarin and ravioli del plin, alongside Alba white truffle.', 'src': [LANGHE]},
    'foods': ['meat', 'poultry', 'pasta'],  # tags for the food filter, read from the 'food' line above
    'try': [{'id': 'it-barbaresco', 'why': 'Also 100 % Nebbiolo by its rules, from the neighbouring hills'}],
    'producers': {'tiers': [], 'note': 'Tiers not given: no official or reliable source that ranks Barolo producers has been checked. The names under “Producers to know” come from the Consorzio, unranked.'},
}

C['nz-marlborough'] = {
    'wine': 'Marlborough Sauvignon Blanc', 'colour': 'white', 'grape': 'Sauvignon Blanc',
    'say': [{'text': 'Marlborough', 'ipa': '/ˈmɔːlbrə/', 'easy': 'MAWL-bruh', 'src': [WIKT('Marlborough')]}],
    'style': {'text': 'Pungently aromatic, pure, herbaceous and tropical. The Awatere Valley gives more herbaceous, mineral wines; the Wairau Valley riper, more tropical ones.', 'src': [NZ_REGION, NZ_SB]},
    'taste': {'text': 'Red capsicum (bell pepper) and gooseberry, cut grass, tomato stalk, grapefruit or lime, with passionfruit and tropical notes.', 'src': [NZ_SB]},
    'grapes': {'text': 'About 31,000 ha, around two-thirds of New Zealand’s vineyard. Plantings: Sauvignon Blanc 85 %, Pinot Noir 7 %, Pinot Gris 4 %, Chardonnay 3 %.', 'src': [NZ_REGION, WM_VAR]},
    'oak': {'text': 'Mostly cool-fermented in stainless steel; oak and lees are increasingly used for fuller styles.', 'src': [WM_VAR]},
    'temp': {'text': '10–12 °C, the general guide for lively, fruity whites.', 'general': True, 'src': [BIVB_TEMP]},
    'glass': WHITE_GLASS, 'decant': NA('Not available: no checked source gives decanting advice for this wine.'),
    'age': NA('Not available: Wine Marlborough gives no keeping duration in years for Sauvignon Blanc (noting only that oak fermentation or maturation adds ageing potential).'),
    'age_src': [WM_VAR],
    'food': {'text': 'Seafood, crunchy summer salads and capsicum; oak- and lees-aged styles suit chicken, veal and pasta.', 'src': [NZ_SB, WM_VAR]},
    'foods': ['seafood', 'veg', 'poultry', 'pasta'],  # tags for the food filter, read from the 'food' line above
    'try': [{'id': 'fr-sancerre', 'why': 'Its white wines are Sauvignon Blanc by its rules'}],
    'producers': {'tiers': [], 'note': 'Tiers not given: no official or reliable source that ranks Marlborough producers has been checked. The names under “Producers to know” come from New Zealand Winegrowers, unranked.'},
}

C['ar-mendoza'] = {
    'wine': 'Mendoza Malbec', 'colour': 'red', 'grape': 'Malbec',
    'say': [{'text': 'Mendoza', 'ipa': '/mɛnˈdoʊzə/', 'easy': 'men-DOH-zuh', 'src': [WIKT('Mendoza')]}],
    'style': {'text': 'Malbec, Argentina’s flagship grape: intense dark colour and generous fruit; styles range widely with the terroir.', 'src': [WOFA_MALBEC]},
    'taste': {'text': 'Cherries, strawberries, plums, raisins and black pepper; coffee, vanilla and chocolate after oak. Sweet, silky tannins.', 'src': [WOFA_MALBEC]},
    'area': {'text': 'Mendoza holds 76 % of Argentina’s vineyards, planted between about 430 and 2,000 m (1,411–6,562 ft). Sub-regions: Valle de Uco, Primera Zona (Luján de Cuyo, Maipú), North, East and South.', 'src': [WOFA_MZA]},
    'temp': RED_TEMP, 'decant': RED_DECANT, 'glass': RED_GLASS,
    'age': NA('Not available: no checked source gives a drinking window.'),
    'food': {'text': 'Argentine barbecue (asado) above all, and also pasta, pizza, tamales — even sushi.', 'src': [WOFA_MALBEC]},
    'foods': ['meat', 'pasta', 'seafood'],  # tags for the food filter, read from the 'food' line above
    'try': [{'id': 'fr-cahors', 'why': 'Côt (Malbec’s French name) must be the great majority by its rules'}],
    'producers': {'tiers': [], 'note': 'Tiers not given: no official source that ranks Mendoza producers has been checked. The five estates under “Producers to know” are unranked Mendoza members of Bodegas de Argentina.'},
}

C['au-barossa-valley'] = {
    'wine': 'Barossa Shiraz', 'colour': 'red', 'grape': 'Shiraz',
    'say': [{'text': 'Shiraz', 'ipa': '/ʃɪˈrɑːz/', 'easy': 'shi-RAHZ', 'src': [WIKT('Shiraz')]}],
    'style': {'text': 'Traditional dry-grown, low-yield Shiraz: deep, concentrated, firm tannins and oak, built to age for decades. Newer styles are picked earlier: medium-bodied, fragrant, brighter.', 'src': [BAR_SHIRAZ]},
    'taste': {'text': 'Violet to inky black; dark chocolate, liquorice and ripe plum; generous texture, fine silky tannins.', 'src': [BAR_SHIRAZ]},
    'area': {'text': 'A Mediterranean climate: dry, with low humidity and fairly low rainfall. About 250–370 m above sea level; 1,710 heat degree-days; January mean 21.4 °C; 160 mm of rain in the growing season; harvest from late February to late April. Soils vary widely, from clay loam to sand.', 'src': [HALLIDAY]},
    'oldvines': {'text': 'Old Vine Charter (2009): Old Vine 35+ years, Survivor 70+, Centenarian 100+, Ancestor 125+. Some vines date from 1843.', 'src': [BAR_OVC]},
    'temp': RED_TEMP, 'decant': RED_DECANT, 'glass': RED_GLASS,
    'age': {'text': 'Traditional styles: decades. Fragrant modern styles: earlier drinking (no figure given).', 'src': [BAR_SHIRAZ]},
    'food': {'text': 'Grilled or roast beef, especially rare or with a pepper sauce; barbecue such as ribs, spicy sausages and smoked brisket.', 'src': [BECKETT_SHIRAZ]},
    'foods': ['meat', 'pork'],  # tags for the food filter, read from the 'food' line above
    'try': [{'id': 'fr-hermitage', 'why': 'Its red is mainly Syrah (Shiraz’s French name), by its rules'},
            {'id': 'fr-cote-rotie', 'why': 'Mainly Syrah, by its rules'}],
    'producers': {'tiers': [
        {'tier': 'Most celebrated', 'name': 'Penfolds Grange · Henschke Hill of Grace · Torbreck The Laird · Rockford Basket Press · Chris Ringland Shiraz',
         'why': 'Named by Barossa Australia as among Australia’s most revered Shiraz.', 'src': [BAR_SHIRAZ]},
        {'tier': 'Classic (old vines)', 'name': 'Langmeil The Freedom 1843 Shiraz · Turkey Flat The Ancestor Shiraz · Elderton Command Shiraz',
         'why': 'Listed as Ancestor vines (125 years and older) under the Old Vine Charter.', 'src': [BAR_OVC]},
        {'tier': 'Worth discovering', 'name': 'Cirillo Estate 1850 Grenache · Yalumba The Tri-Centenary Grenache',
         'why': 'Ancestor-vine Grenache: the other old-vine red of the Barossa.', 'src': [BAR_OVC]}],},
}

C['us-napa-valley'] = {
    'wine': 'Napa Valley Cabernet Sauvignon', 'colour': 'red', 'grape': 'Cabernet Sauvignon',
    'say': [{'text': 'Napa', 'ipa': '/ˈnæpə/', 'easy': 'NAP-uh', 'src': [WIKT('Napa')]}],
    'style': {'text': 'Cabernet Sauvignon is Napa Valley’s signature grape (55 % of plantings, 50 % of wine production): full-bodied, with firm tannins and robust structure, expressing site differences from valley floor and benchlands (Oakville, Rutherford, St. Helena) to mountain districts (Spring Mountain, Howell Mountain). A “Cabernet” label needs at least 75 % of the grape.', 'src': [NVV_CS, VISIT_NAPA]},
    'taste': {'text': 'Black fruits including currant (cassis), black cherry and black plum, with tobacco, graphite and baking spices from oak ageing. Dense and powerful in youth, ageing gracefully.', 'src': [NVV_CS]},
    'oak': {'text': 'Typically harvested at low yields of 2 to 5 tons per acre (24–28 Brix), macerated on skins 1 to 3 weeks and aged 12 to 24 months in French oak barrels (typically 50 % to 100 % new).', 'src': [NVV_CS]},
    'area': {'text': 'California’s first AVA (1981), with 17 nested AVAs, a dry Mediterranean climate (found in only 2 % of the world), and diverse soils across one-sixth the planted area of Bordeaux. 95 % of wineries are family-owned, and Napa created the first U.S. Agricultural Preserve in 1968.', 'src': [NVV]},
    'temp': {'text': '16–20 °C (60–68 °F).', 'src': [NVV_CS]},
    'decant': {'text': '1–2 hours, especially for young structured wines.', 'src': [NVV_CS]},
    'glass': RED_GLASS,
    'age': {'text': '10–20+ years of cellar life; small grapes and thick skins provide deep colour and tannin for long ageing.', 'src': [NVV_CS]},
    'food': {'text': 'Young wines with robust red meats such as game and braised lamb; older Cabernets with simply prepared roasts, steaks and aged cheese; also hearty stews, BBQ ribs, burgers, pizza, mushroom risotto, pasta and dark chocolate.', 'src': [NVV_CS]},
    'foods': ['meat', 'cheese', 'pasta'],  # tags for the food filter, read from the 'food' line above
    'try': [{'id': 'fr-pauillac', 'why': 'Cabernet Sauvignon-based blends; its rules permit the same Bordeaux varieties'}],
    'producers': {'tiers': [
        {'tier': 'Most celebrated', 'name': 'Stags Leap District Cabernet (the district’s 1976 winner)', 'why': 'A Stags Leap District Cabernet beat the French wines at the 1976 Judgment of Paris.', 'src': [VISIT_NAPA]},
        {'tier': 'Classic', 'name': 'Charles Krug · Louis M. Martini', 'why': 'Charles Krug (1861): Napa’s first commercial winery. Louis M. Martini (1933): early cold fermentation and varietal Merlot.', 'src': [VISIT_NAPA]},
        {'tier': 'Worth discovering', 'name': 'Corison, Kronos Vineyard', 'why': 'Elegant, textured Cabernet from vines planted in 1971.', 'src': [VISIT_NAPA]}],},
}

# read 2026-12-17 (Phase 4): Santorini, from the Greek wine trade's own body and the EU specification
WOG = 'Wines of Greece (National Inter-Professional Organization of Vine and Wine of Greece)'
WOG_ASSYRTIKO = {**S('https://winesofgreece.org/varieties/assyrtiko/', 'Assyrtiko', WOG, 'reliable'), 'accessed': '2026-12-17'}
WOG_AEGEAN = {**S('https://winesofgreece.org/regions/aegean-islands/', 'Aegean Islands', WOG, 'reliable'), 'accessed': '2026-12-17'}
SANTORINI_SPEC = {**S('https://ec.europa.eu/agriculture/eambrosia/geographical-indications-register/', 'Single document and product specification PDO-GR-A1065 (Santorini)', 'European Commission, eAmbrosia (EU geographical indications register)'), 'accessed': '2026-12-17'}

C['gr-santorini'] = {
    'wine': 'Santorini (Assyrtiko)', 'colour': 'white', 'grape': 'Assyrtiko',
    'say': [{'text': 'Santorini', 'ipa': '/ˌsæntəˈɹini/', 'easy': 'san-tuh-REE-nee', 'src': [WIKT('Santorini')]}],
    'style': {'text': 'Assyrtiko comes from Santorini, where it makes lean, mineral, very concentrated dry whites, some aged in oak. Sweet wines are also made from sun-dried grapes.', 'src': [WOG_ASSYRTIKO]},
    'taste': {'text': 'Dry white: bright greenish-yellow, with yellow fruit, orange and lemon peel over minerality; rich, with acidity that gives it backbone and a fresh finish. A wine of texture and body more than perfume. The sun-dried sweet wine is orange-gold, with spice, honey and raisin.', 'src': [SANTORINI_SPEC, WOG_ASSYRTIKO]},
    'area': {'text': 'One of the oldest vineyards in the world: the official specification counts at least 3,500 years of vine growing here. On the windy, dry Aegean islands vines are mostly trained low, as goblets, and Santorini\u2019s volcanic soils are singled out.', 'src': [SANTORINI_SPEC, WOG_AEGEAN]},
    'temp': WHITE_TEMP, 'glass': WHITE_GLASS,
    'age': {'text': 'Five to ten years, sometimes much longer, whether aged in oak or steel; with age it gains ripe fruit, honey and minerality. The sweet wines keep almost indefinitely, the source says.', 'src': [WOG_ASSYRTIKO]},
    'food': {'text': 'Very food-friendly, above all with grilled fish and seafood.', 'src': [WOG_ASSYRTIKO]},
    'foods': ['seafood'],  # tags for the food filter, read from the 'food' line above
    'try': [{'id': 'gr-plagies-melitona', 'why': 'Its dry wines also use Assyrtiko (Wines of Greece); its rules permit the grape'},
            {'id': 'gr-rodos', 'why': 'Its dry wines also use Assyrtiko (Wines of Greece); its rules permit the grape'},
            {'id': 'gr-chandakas-candia', 'why': 'Its dry wines also use Assyrtiko (Wines of Greece); its rules permit the grape'}],
    'producers': {'tiers': [], 'note': 'Tiers not given: no official or reliable source that ranks Santorini producers has been checked.'},
}

# read 2026-12-17 / refreshed 2026-12-18 (Batch 2): Stellenbosch, from Wines of South Africa, Stellenbosch Wine Routes and Wikipedia (pronunciation)
WOSA = 'Wines of South Africa (WOSA)'
SWR = 'Stellenbosch Wine Routes (wineroute.co.za)'
WOSA_LANDS = S3('https://www.wosa.co.za/The-Industry/Winegrowing-Areas/Winelands-of-South-Africa/', 'Winelands of South Africa: Stellenbosch', WOSA)
WOSA_RED = S3('https://www.wosa.co.za/The-Industry/Varieties-and-Styles/Red-Wine-Varieties/', 'Red wine varieties', WOSA)
WOSA_CLIM = S3('https://www.wosa.co.za/The-Industry/Terroir/Climate/', 'Climate', WOSA)
WOSA_TERR = S3('https://www.wosa.co.za/The-Industry/Terroir/A-Unique-Terroir/', 'A unique terroir', WOSA)
WOSA_REC = S3('https://www.wosa.co.za/Multimedia/Cape-Recipes/All/', 'Cape Recipes', WOSA)
SWR_FACTS = S3('https://wineroute.co.za/about-us/swr-quick-facts/', 'SWR Quick Facts', SWR)
SWR_SUB = S3('https://wineroute.co.za/about-us/five-sub-routes/', 'Five Sub Routes', SWR)
SWR_RED = S3('https://wineroute.co.za/red-cultivars/', 'Red cultivars grown in Stellenbosch', SWR)
SWR_WHITE = S3('https://wineroute.co.za/white-cultivars/', 'White cultivars grown in Stellenbosch', SWR)
WP_STELL = S3('https://en.wikipedia.org/wiki/Stellenbosch', 'Stellenbosch (pronunciation)', 'Wikipedia (CC BY-SA 4.0)', 'reliable')

C['za-stellenbosch'] = {
    'wine': 'Stellenbosch red blends', 'colour': 'red', 'grape': 'Cabernet Sauvignon, Merlot, Pinotage',
    'say': [{'text': 'Stellenbosch', 'ipa': '/ˈstɛlənbɒs/', 'easy': 'STEL-un-bos (Afrikaans [ˈstælənˌbɔs])', 'src': [WP_STELL]}],
    'style': {'text': 'Known above all for blended reds—both classic Bordeaux-style Cabernet Sauvignon, Merlot and Cabernet Franc blends and South African “Cape blends” typically featuring 30–70 % Pinotage—alongside Shiraz, Chenin Blanc (Steen), Chardonnay and Sauvignon Blanc.', 'src': [WOSA_LANDS, SWR_RED, SWR_WHITE]},
    'taste': {'text': 'Cabernet Sauvignon develops into spicy, full, complex wines; Merlot adds softness and breadth; Pinotage brings rich dark fruit that ages into complex spice; Shiraz adds deep purple smoky and spicy notes.', 'src': [WOSA_RED, SWR_RED]},
    'area': {'text': 'Accounts for roughly 18 % of South Africa’s vineyard area (national scope, Stellenbosch Wine Routes). Coastal Mediterranean climate cooled by Atlantic/False Bay breezes and the southeasterly “Cape Doctor” wind; winter rainfall, mountainous terrain (Helderberg, Stellenbosch Mountain, Jonkershoek, Simonsberg) and deep well-drained soils; eight Wine of Origin wards (Banghoek, Bottelary, Devon Valley, Jonkershoek Valley, Papegaaiberg, Polkadraai Hills, Simonsberg-Stellenbosch, Vlottenburg) and five tourist sub-routes.', 'src': [WOSA_LANDS, WOSA_CLIM, WOSA_TERR, SWR_FACTS, SWR_SUB]},
    'temp': RED_TEMP, 'decant': RED_DECANT, 'glass': RED_GLASS,
    'food': {'text': 'WOSA Cape Recipes with Stellenbosch wines include lamb shank pie and braaibroodjies (Kanonkop), traditional waterblommetjie bredie and mushroom risotto with Merlot (Muratie), red-wine braised beef stew, Karoo lamb fillet and bobotie.', 'src': [WOSA_REC]},
    'foods': ['meat', 'pasta'],
    'try': [{'id': 'fr-pauillac', 'why': 'Cabernet Sauvignon blended with Merlot, as in Bordeaux (WOSA); Pauillac’s rules permit the same grapes'}],
    'producers': {'tiers': [], 'note': 'Tiers not given: no official source that ranks Stellenbosch producers has been checked. The five estates under “Producers to know” are unranked members of Stellenbosch Wine Routes.'},
}

# read 2026-12-17 / refreshed 2026-12-18 (Batch 2): Vale dos Vinhedos & Okanagan Valley
VV_SPEC = S3('https://www.gov.br/inpi/pt-br/servicos/indicacoes-geograficas/arquivos/cadernos-de-especificacoes-tecnicas/ValedosVinhedosDO.pdf', 'Caderno de Especificações Técnicas, D.O. Vale dos Vinhedos, Art. 5', 'INPI, Instituto Nacional da Propriedade Industrial (Brazil)')
VV_FICHA = S3('https://www.gov.br/inpi/pt-br/servicos/indicacoes-geograficas/arquivos/fichas-tecnicas-de-indicacoes-geograficas/ValedosVinhedosDO.pdf', 'Ficha Técnica de Registro de Indicação Geográfica: D.O. Vale dos Vinhedos (IG201008)', 'INPI, Instituto Nacional da Propriedade Industrial (Brazil)')
VV_FICHA_IP = S3('https://www.gov.br/inpi/pt-br/servicos/indicacoes-geograficas/arquivos/fichas-tecnicas-de-indicacoes-geograficas/copy_of_ValedosVinhedosIP.pdf', 'Ficha Técnica de Registro de Indicação Geográfica: I.P. Vale dos Vinhedos (IG200002)', 'INPI, Instituto Nacional da Propriedade Industrial (Brazil)')
YT_SPEC = S3('https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/65627', 'Technical specifications for registration of geographical indication: Yantai Pu Tao Jiu (Yantai Wine)', 'Yantai Municipal Government / AQSIQ, via European Commission eAmbrosia')
WIKT3_YT_ZH = S3('https://en.wiktionary.org/wiki/%E7%85%99%E8%87%BA', '“煙臺 / 烟台” (Yāntái), Mandarin pronunciation', 'Wiktionary (CC BY-SA 4.0)', 'reliable')
TEMP_ALL = {'text': 'General guide: sparkling 6–8 °C; white 10–12 °C (12–14 °C for fuller whites); red 16–17 °C.', 'general': True, 'src': [BIVB_TEMP]}

C['br-vale-dos-vinhedos'] = {
    'kind': 'legal', 'wine': 'Vale dos Vinhedos (designation of origin)', 'colour': 'Red, white and sparkling', 'grape': 'Merlot, Chardonnay, Pinot Noir',
    'say': [{'text': 'Vale dos Vinhedos', 'ipa': '/ˈva.li dus vĩˈɲe.dus/', 'easy': 'VAH-lee doos veen-YEH-doos', 'src': [WIKT3('vale'), WIKT3('vinhedo')]}],
    'taste': {'text': 'With Merlot predominant, DO dry reds show fresh red-fruit notes and well-balanced acidity; white grapes do not reach extreme ripeness as in arid regions, yielding medium-to-high acidity suited to crisp whites and traditional-method sparkling wines.', 'src': [VV_FICHA]},
    'style': {'text': 'By its rules, three wines only: dry red, dry white, and sparkling white or rosé made by the traditional method (Nature, Extra-Brut or Brut). Reds need at least 60 % Merlot, 85 % to be labelled Merlot; whites at least 60 % Chardonnay, 85 % to be labelled Chardonnay; sparkling wines at least 60 % Chardonnay and/or Pinot Noir.', 'src': [VV_SPEC]},
    'age': {'text': 'By its rules: reds are sold only after at least 12 months of ageing, counted from 1 March of the harvest year; sparkling wines spend at least 9 months on their yeast. Wood ageing, where used, is in barrels only.', 'src': [VV_SPEC]},
    'area': {'text': '72.45 km² in northeast Rio Grande do Sul’s Serra Gaúcha (over 90 % of national Brazilian wine output), divided between Bento Gonçalves (61.07 %), Garibaldi (33.49 %) and Monte Belo do Sul (5.44 %). Undulating slopes at 200–700 m altitude with a temperate mesothermic climate and even rainfall; rules require espalier trellising, manual harvest, max yields of 10 t/ha (still) or 12 t/ha (sparkling) and oak barrels only.', 'src': [VV_FICHA, VV_FICHA_IP, VV_SPEC]},
    'temp': TEMP_ALL, 'glass': WHITE_GLASS,
    'food': NA('Not available: neither the INPI technical sheet/specification nor accessible Brazilian wine-body sites publish food pairings for D.O. Vale dos Vinhedos (APROVALE valedosvinhedos.com.br and Embrapa Uva e Vinho timed out when checked 2026-12-18).'),
    'try': [{'id': 'fr-pomerol', 'why': 'Merlot-led red; Pomerol’s rules permit the same grape'}],
    'producers': {'tiers': [], 'note': 'Not available: the INPI specification names the managing association (APROVALE) rather than individual wineries, and APROVALE’s website (valedosvinhedos.com.br) timed out when checked on 2026-12-18.'},
}

C['cn-yantai-pu-tao-jiu'] = {
    'kind': 'legal', 'checked': '2026-12-18',
    'wine': 'Yantai wine', 'colour': 'Red, white and rosé', 'grape': 'Cabernet Sauvignon, Cabernet Gernischt, Chardonnay',
    'say': [{'text': 'Yantai', 'ipa': '/jɛn⁵⁵ tʰaɪ̯³⁵/ (Mandarin Yāntái)', 'easy': 'yan-TYE', 'src': [WIKT3('Yantai'), WIKT3_YT_ZH]}],
    'taste': {'text': 'Red: purplish to ruby red, with blackcurrant, black pepper, small berries and violet; mellow and harmonious. White: nearly colourless to golden, with lemon, apple, strawberry and small berries; gentle and refreshing. Rosé: pink, with flowers, fruit and linden; smooth.', 'src': [YT_SPEC]},
    'style': {'text': 'By its rules at least 85 % of the grapes come from Yantai, and grapes are grown and the wine made within Yantai. “Aged” wines spend more than 24 months (reds) or 18 months (whites) in oak barrels.', 'src': [YT_SPEC]},
    'grapes': {'text': 'Red wines: Cabernet Sauvignon, Cabernet Gernischt, Merlot and others; white wines: Chardonnay, Italian Riesling and others (listed in the EU register specification).', 'src': [YT_SPEC]},
    'area': {'text': 'On the eastern Shandong Peninsula between the Yellow Sea and the Bohai Sea (13,700 km²), where 76.3 % of the land is mountains and hills and 80.69 % has permeable mica-schist brunisolic soils. Mild, maritime-moderated monsoon climate (11.1–12.6 °C mean, 2,658 sunshine hours, 735 mm rain, dry September–October harvest). Protected in China since 28 August 2002 (AQSIQ Notice No. 83) and registered as an EU PGI on 1 March 2021.', 'src': [YT_SPEC]},
    'temp': TEMP_ALL, 'glass': RED_GLASS,
    'food': NA('Not available: neither the official EU eAmbrosia technical specification (Yantai Municipal Government / AQSIQ) nor an accessible official Yantai wine-body page publishes food pairings for Yantai wine (checked 2026-12-18).'),
    'try': [{'id': 'cn-helanshan-dong-lu-pu-tao-jiu', 'why': 'Also a Chinese GI wine protected in the EU register, permitting Cabernet Sauvignon, Merlot and Chardonnay'}],
    'producers': {'tiers': [], 'note': 'Not available: the official EU eAmbrosia technical specification names the applicant (Yantai Municipal Government) and control body (AQSIQ) rather than individual wineries, and no official Yantai wine-body producer directory was accessible when checked on 2026-12-18.'},
}

# read 2026-12-17 / refreshed 2026-12-18 (Batch 2): Okanagan Valley, from Wines of British Columbia (Wine Growers BC)
WGBC = 'Wines of British Columbia (Wine Growers British Columbia)'
WBC_OKAN = S3('https://winebc.com/wine-regions/okanagan-valley/', 'Okanagan Valley wine region (overview, varietals, soil and climate)', WGBC)
WBC_RED = S3('https://winebc.com/varietals/red-wines/', 'Red wine varietals of British Columbia (Merlot, Pinot Noir, Cabernet Franc, Syrah)', WGBC)
WBC_WHITE = S3('https://winebc.com/varietals/white-wines/', 'White wine varietals of British Columbia (Pinot Gris, Chardonnay, Riesling)', WGBC)
WBC_PAIR = S3('https://winebc.com/our-wines/wine-food-pairing/', 'Food and Wine Pairing Tips', WGBC)
C['ca-okanagan-valley'] = {
    'wine': 'Okanagan Valley wines', 'colour': 'Red, white and Icewine', 'grape': 'Merlot, Pinot Noir, Pinot Gris',
    'say': [{'text': 'Okanagan', 'ipa': '[ˈokəˌnɑːɡɪn]', 'easy': 'oh-kuh-NAH-gin', 'src': [WIKT3('Okanagan')]}],
    'taste': {'text': 'BC Merlot is unusually structured with medium to full body, medium to high tannin, black cherry, black plum, chocolate and violet. Pinot Noir gives bright cherry, strawberry, raspberry and spice; Pinot Gris is dry to off-dry with pear, melon, lemon and subtle spice; Chardonnay runs from unoaked apple-crisp styles to barrel-aged nectarine and lees complexity.', 'src': [WBC_RED, WBC_WHITE]},
    'style': {'text': 'Across 80+ grape varieties: aromatic whites (Gewürztraminer, Riesling) with Chardonnay and Pinot Noir in the cooler north; Chardonnay, Pinot Gris, Merlot and Pinot Noir in the central valley; bold Merlot, Cabernet Franc, Syrah and Cabernet Sauvignon in the desert-like south, plus Icewine.', 'src': [WBC_OKAN]},
    'grapes': {'text': 'Okanagan Valley holds 86 % of British Columbia’s vineyard acreage (10,920 acres / 210 licensed grape wineries). Provincial BC plantings are led by Merlot (753 ha), Pinot Noir (670 ha), Pinot Gris (529 ha), Chardonnay (505 ha), Cabernet Sauvignon (394 ha), Cabernet Franc (380 ha), Riesling (269 ha), Gewürztraminer (267 ha) and Syrah (265 ha).', 'src': [WBC_OKAN, WBC_RED, WBC_WHITE]},
    'area': {'text': 'British Columbia’s largest wine region, stretching over 250 km north to south across sub-regions including Lake Country, East and South Kelowna Slopes, Summerland, Naramata Bench, Skaha Bench, Okanagan Falls, Golden Mile Bench and Golden Mile Slopes. Glaciated soils of sand, gravel, clay and silt with warm continental days (up to 2,000 sunshine hours and 40 °C) tempered by Okanagan Lake and cool nights.', 'src': [WBC_OKAN]},
    'temp': TEMP_ALL, 'glass': RED_GLASS,
    'food': {'text': 'Merlot with red meats, wine-braised stews and rare grilled prime cuts; Pinot Noir with fish, game birds, beef and lamb; Cabernet Franc with roast chicken, pork, duck, lamb and hard or soft cheeses; Syrah with peppercorn steak and braised lamb shanks; Pinot Gris with Asian or Latin dishes; Icewine with desserts or salty/spicy starters.', 'src': [WBC_PAIR]},
    'foods': ['meat', 'poultry', 'seafood', 'cheese'],
    'try': [{'id': 'us-columbia-valley', 'why': 'Rain-shadow continental valley growing Merlot, Cabernet Franc, Syrah and Riesling'}],
    'producers': {'tiers': [], 'note': 'Tiers not given: no official source that ranks Okanagan Valley producers has been checked. The five wineries under “Producers to know” come from the Wine Growers British Columbia member list, unranked.'},
}

# read 2026-12-17 (Step 2 after Phase 5): three regions from their own wine bodies, typical guidance
def S2(url, title, pub, tier='official'):
    return {**S(url, title, pub, tier), 'accessed': '2026-12-17'}
RJ = 'Consejo Regulador DOCa Rioja (riojawine.com)'
RJ_GRAPES = S2('https://riojawine.com/en-gb/the-designation/grape-varieties/', 'Grape varieties', RJ)
RJ_RED = S2('https://riojawine.com/en-gb/the-designation/types-of-wine/red-wines/', 'Red wines', RJ)
RJ_CLASS = S2('https://riojawine.com/en-gb/the-designation/classification/', 'Classification (ageing categories)', RJ)
RJ_AREAS = S2('https://riojawine.com/en-gb/production-areas/', 'Production areas', RJ)
RJ_CR = S2('https://riojawine.com/en-gb/blog/reserva-or-crianza-how-do-they-differ/', 'Reserva or Crianza? How do they differ?', RJ)
C['es-rioja'] = {
    'wine': 'Rioja', 'colour': 'Red, white, rosé and sparkling', 'grape': 'Tempranillo',
    'say': [{'text': 'Rioja', 'ipa': '/ɹiˈoʊhə/', 'easy': 'ree-OH-huh', 'src': [WIKT('Rioja')]}],
    'taste': {'text': 'A Crianza balances the fruit with the aromas the oak cask gives; a Reserva adds the aromas of age, such as tobacco, leather and truffle.', 'src': [RJ_CR]},
    'style': {'text': 'Reds are often blends, but single-plot and single-variety wines are made too; a red may include up to 15 % white grapes. Lighter, fruitier young reds are fermented with whole grapes; fuller reds meant to age are destemmed and aged in oak.', 'src': [RJ_RED]},
    'grapes': {'text': '14 grape varieties are allowed. Tempranillo covers most of the vineyard; with it Garnacha (freshness), Graciano (aroma, colour, acidity), Mazuelo (tannin, acidity, stable colour) and Maturana Tinta. Viura has been the main white grape since the 1970s.', 'src': [RJ_GRAPES]},
    'age': {'text': 'A Crianza is best in its first few years; a Reserva is ready to drink but can be kept a few years.', 'src': [RJ_CR]},
    'oak': {'text': 'Ageing before sale, by the rules: Crianza at least 2 years, 1 of them in 225-litre oak casks; Reserva 3 years, at least 1 in oak and 6 months in bottle; Gran Reserva 5 years, 2 in oak and 2 in bottle.', 'src': [RJ_CLASS]},
    'area': {'text': 'More than 66,000 ha along 100 km of the Ebro valley, up to 40 km wide, with vineyards up to about 900 m. Two climates meet here, Atlantic and Mediterranean. Three zones (Rioja Alta, Rioja Alavesa, Rioja Oriental) and 144 municipalities in La Rioja, the Basque Country and Navarre.', 'src': [RJ_AREAS, RJ_CLASS]},
    'food': {'text': 'Crianza for everyday food: pasta, grilled meats, soft cheeses, barbecues. Reserva for more elaborate dishes and red meat.', 'src': [RJ_CR]},
    'foods': ['meat', 'pasta', 'cheese'],
    'temp': RED_TEMP, 'decant': RED_DECANT, 'glass': RED_GLASS,
    'try': [{'id': 'es-ribera-del-duero', 'why': 'Its rules also allow Tempranillo'}],
    'producers': {'tiers': [], 'note': 'Tiers not given: no official or reliable source that ranks Rioja producers has been checked.'},
}

CC = 'Consorzio Vino Chianti Classico (chianticlassico.com)'
CC_TYPES = S2('https://www.chianticlassico.com/en/wine/types/', 'Types: Annata, Riserva, Gran Selezione (with the rules’ tasting descriptions)', CC)
CC_CHAR = S2('https://www.chianticlassico.com/en/wine/characteristics/', 'Characteristics (grapes)', CC)
CC_ZONE = S2('https://www.chianticlassico.com/en/territory/production-zone/', 'Production zone', CC)
VT_CC = S2('https://www.visittuscany.com/en/flavors/chianti-classico-docg/', 'Chianti Classico DOCG wine', 'Visit Tuscany (official tourism site of the Tuscany Region)', 'reliable')
C['it-chianti-classico'] = {
    'wine': 'Chianti Classico', 'colour': 'red', 'grape': 'Sangiovese',
    'say': [{'text': 'Chianti', 'ipa': '/kiˈɑnti/', 'easy': 'kee-AHN-tee', 'src': [WIKT('Chianti')]}],
    'taste': {'text': 'Vibrant ruby, deepening with age, with a scent of violets; dry, balanced and slightly tannic. The everyday wine (Annata) is fruity, fine and easy to drink; the Riserva adds oak that supports the wine without taking over; the Gran Selezione is fruity, spicy and enveloping.', 'src': [VT_CC, CC_TYPES]},
    'style': {'text': 'At least 80 % Sangiovese, up to 20 % other red grapes: local ones such as Canaiolo Nero and Colorino, or international ones such as Cabernet Sauvignon and Merlot. Pure Sangiovese is allowed. Every bottle carries the Black Rooster mark.', 'src': [CC_CHAR]},
    'oak': {'text': 'Minimum ageing before release, by the rules: 12 months for Annata, 24 months for Riserva and 30 months for Gran Selezione (since 2014, estate-grown grapes only and at least 90 % Sangiovese).', 'src': [CC_TYPES]},
    'area': {'text': '71,800 ha between Florence and Siena: all of Castellina, Gaiole, Greve and Radda in Chianti, and parts of Barberino Tavarnelle, Castelnuovo Berardenga, Poggibonsi and San Casciano Val di Pesa.', 'src': [CC_ZONE]},
    'food': {'text': 'The classics of Tuscan cooking, starting with Florentine steak or rib-eye; oven-baked pigeon also works; in general, red meat.', 'src': [VT_CC]},
    'foods': ['meat', 'poultry'],
    'temp': RED_TEMP, 'decant': RED_DECANT, 'glass': RED_GLASS,
    'try': [{'id': 'it-brunello-di-montalcino', 'why': '100 % Sangiovese by its rules'}],
    'producers': {'tiers': [], 'note': 'Tiers not given: no official or reliable source that ranks Chianti Classico producers has been checked.'},
}

DWI = 'Deutsches Weininstitut (Wines of Germany)'
DWI_MOSEL = S2('https://www.winesofgermany.com/our-regions/growing-area/72/mosel', 'Mosel (growing area)', DWI)
DWI_RIES = S2('https://www.winesofgermany.com/our-wine/grape-varieties/grape-variety/105/riesling', 'Riesling (grape variety)', DWI)
MW_FOOD = S2('https://www.weinland-mosel.de/de/aktuelles/show/lebhafte-mitspieler-fuer-viele-speisen', 'Lebhafte Mitspieler für viele Speisen (Mosel wine with food)', 'Moselwein e.V. (weinland-mosel.de)')
C['de-mosel'] = {
    'wine': 'Mosel Riesling', 'colour': 'Mostly white (90 %)', 'grape': 'Riesling',
    'say': [{'text': 'Mosel', 'ipa': '[ˈmoːzl̩]', 'easy': 'MOH-zuhl', 'src': [WIKT('Mosel')]},
            {'text': 'Riesling', 'ipa': '/ˈɹiːzlɪŋ/', 'easy': 'REEZ-ling', 'src': [WIKT('Riesling')]}],
    'taste': {'text': 'Riesling here is fine and fruity, with real depth and fairly low alcohol. Typical Riesling is pale yellow to green-yellow, smells mostly of peach or apple and has a racy acidity; wines from slate are said to have a mineral, sometimes flinty note, and older ones a petrol tone.', 'src': [DWI_MOSEL, DWI_RIES]},
    'style': {'text': 'Every style from dry and off-dry to noble-sweet. Kabinett, with a gentle sweetness, is a Mosel speciality; most have under 10 % alcohol.', 'src': [DWI_MOSEL, MW_FOOD]},
    'grapes': {'text': 'Riesling 5,156 ha of 8,287 ha (2025); then Müller-Thurgau (679 ha) and Elbling (405 ha), an old variety of the Upper Mosel. Pinot Blanc, Pinot Gris, Auxerrois and Chardonnay are growing; Pinot Noir and Dornfelder reds since the late 1980s.', 'src': [DWI_MOSEL]},
    'age': {'text': 'Riesling is best drunk a year or more after the harvest, and many need a few years; top wines keep almost indefinitely. At 10 to 15 years many Mosel Rieslings gain herb, tea and honey aromas.', 'src': [DWI_RIES, MW_FOOD]},
    'area': {'text': 'Along the Mosel, Saar and Ruwer rivers: Germany’s oldest wine region, planted on a large scale by the Romans. About 5,000 growers in 125 wine villages; half the vineyards are on slopes over 30°, some at 70° (the Bremmer Calmont is Europe’s steepest). Slate in the lower and middle valley, shell limestone in the Upper Mosel.', 'src': [DWI_MOSEL]},
    'food': {'text': 'Kabinett as an aperitif or with canapés and antipasti; dry Riesling with grilled fish or poultry without heavy sauces, salade niçoise, minestrone or vegetable lasagne; off-dry Riesling with spicy food such as Sichuan dishes or red curry; mature Riesling with game.', 'src': [MW_FOOD]},
    'foods': ['seafood', 'poultry', 'veg', 'meat'],
    'temp': WHITE_TEMP, 'glass': WHITE_GLASS,
    'try': [{'id': 'de-rheingau', 'why': 'Its rules also allow Riesling, about 78 % of its vineyard (DWI)'}],
    'producers': {'tiers': [], 'note': 'Tiers not given: no official or reliable source that ranks Mosel producers has been checked.'},
}

IR_HERM = S2('https://www.vins-rhone.com/en/cotes-du-rhone-cru-aoc-hermitage', 'Hermitage (Côtes du Rhône cru)', 'Inter Rhône (vins-rhone.com)')
FR_WIKT_HERM = S3('https://fr.wiktionary.org/wiki/hermitage', '“hermitage”, pronunciation', 'Wiktionary (CC BY-SA 4.0)', 'reliable')
WP_HERM = S3('https://en.wikipedia.org/wiki/Hermitage_AOC', 'Hermitage AOC (pronunciation)', 'Wikipedia (CC BY-SA 4.0)', 'reliable')
AH_HERM = S3('https://www.ardeche-hermitage.com/fr/decouvrir/autour-de-nos-vins/les-appellations/', 'Les appellations (Hermitage)', 'Ardèche Hermitage Tourisme (official tourist office, ardeche-hermitage.com)', 'reliable')
STILL_TEMP = {'text': 'General guide: white 10–12 °C (12–14 °C for fuller whites); red 16–17 °C.', 'general': True, 'src': [BIVB_TEMP]}

C['fr-hermitage'] = {
    'wine': 'Hermitage', 'colour': 'Red and white', 'grape': 'Syrah (red); Marsanne and Roussanne (white)',
    'say': [{'text': 'Hermitage', 'ipa': '/ɛʁmitaʒ/', 'easy': 'ehr-mee-TAHZH', 'src': [FR_WIKT_HERM, WP_HERM]}],
    'taste': {'text': 'Red: deep, intense ruby; robust and full-bodied, becoming smooth and supple with age, when good vintages develop violet, spice and blackcurrant. White: golden, very smooth, with creamy, honeyed aromas of hazelnut, peach and apricot, some later showing iris and lime blossom.', 'src': [IR_HERM]},
    'style': {'text': 'Reds are Syrah, with up to 15 % Roussanne and/or Marsanne; whites are Marsanne and Roussanne. A straw wine (vin de paille) is being revived by some growers.', 'src': [IR_HERM]},
    'age': {'text': 'Reds age well for around 10 years.', 'src': [IR_HERM]},
    'area': {'text': 'One granite hill above the Rhône, on its left bank, in Tain-l’Hermitage, Crozes-Hermitage and Larnage (Drôme). Mostly south-facing and sheltered from north winds. Granite sand with mica-schist and gneiss, rounded pebbles near the river; named plots include Bessards (granite, for reds), Méal (limestone, flint and pebbles), Greffieux, and Murets and Dionnières (clay, for whites). Wine was made here in Roman times; the name recalls a knight who lived on the hill as a hermit from 1224.', 'src': [IR_HERM]},
    'food': {'text': 'Red: game and red meat. White: white meat and river fish.', 'src': [AH_HERM]},
    'foods': ['meat', 'poultry', 'seafood'],
    'temp': TEMP_ALL, 'decant': RED_DECANT, 'glass': RED_GLASS,
    'try': [{'id': 'fr-crozes-hermitage', 'why': 'Its rules also name Syrah, Marsanne and Roussanne'}],
    'producers': {'tiers': [], 'note': 'Tiers not given: no official or reliable source that ranks Hermitage producers has been checked.'},
}

CIVB = 'Conseil Interprofessionnel du Vin de Bordeaux (bordeaux.com)'
CIVB_GRAPES = S3('https://www.bordeaux.com/en/grape-varieties/', 'Grape varieties', CIVB)
CIVB_STYLES = S3('https://www.bordeaux.com/en/wine-styles/', 'Bordeaux wine styles', CIVB)
CIVB_BDX = S3('https://www.bordeaux.com/en/designations/bordeaux-bordeaux-superieur-and-cremant/', 'Bordeaux, Bordeaux Supérieur and Crémant', CIVB)
C['fr-bordeaux'] = {
    'wine': 'Bordeaux', 'colour': 'Red, white and rosé', 'grape': 'Merlot, Cabernet Sauvignon, Cabernet Franc',
    'say': [{'text': 'Bordeaux', 'ipa': '/bɔɹˈdoʊ/', 'easy': 'bor-DOH', 'src': [WIKT3('Bordeaux')]}],
    'taste': {'text': 'Reds range from light and fruity (fresh red fruit, supple) to balanced, silky and structured wines with ripe fruit, floral or spicy notes and firm tannins. Dry whites are crisp and floral (apple, pear, lemon) or rounder with white and yellow fruit, hazelnut and honey; sweet whites show honey and candied fruit; rosés and clairet bring fresh red berries.', 'src': [CIVB_STYLES]},
    'style': {'text': 'Most Bordeaux wines are blends of several varieties, across red, dry and sweet white, rosé and clairet (a deep rosé / light red style).', 'src': [CIVB_GRAPES, CIVB_STYLES]},
    'grapes': {'text': 'Six main varieties form the foundation of Bordeaux: among reds, Merlot (66 %), Cabernet Sauvignon (22.5 %) and Cabernet Franc (9.5 %), with Petit Verdot, Malbec and Carménère making up 2 %; among whites, Sauvignon Blanc (45 %), Sémillon (42 %) and Muscadelle (5 %), with Colombard, Merlot Blanc, Sauvignon Gris and Ugni Blanc making up 8 %.', 'src': [CIVB_GRAPES]},
    'age': {'text': 'Light reds, rosés, clairets and floral dry whites are best young (within 1–3 years); fuller reds keep 5–10 years and structured reds 10–20 years; rounder dry whites 3–5 years.', 'src': [CIVB_STYLES]},
    'area': {'text': 'Stretches across both banks of the Garonne and Dordogne rivers and the land between them, shaped by the Atlantic Ocean, the rivers and rolling hillsides.', 'src': [CIVB_BDX]},
    'food': {'text': 'Reds with red meat, slow-cooked stews, lasagna, mushrooms or roasted vegetables; dry whites with seafood, grilled fish, salads, poultry or risotto; rosé and clairet with grilled dishes, salads and mild cheeses.', 'src': [CIVB_STYLES]},
    'foods': ['meat', 'seafood', 'poultry', 'veg', 'pasta', 'cheese'],
    'temp': STILL_TEMP, 'decant': RED_DECANT, 'glass': RED_GLASS,
    'try': [{'id': 'fr-bordeaux-superieur', 'why': 'Same permitted Bordeaux varieties, with stricter ageing rules in its specification'},
            {'id': 'fr-cotes-de-bordeaux', 'why': 'Same Bordeaux blend varieties across the hillside appellations'}],
    'producers': {'tiers': [], 'note': 'Tiers not given: no official or reliable source that ranks Bordeaux AOC producers has been checked.'},
}

CIVB_PAU = S3('https://www.bordeaux.com/en/designations/medoc/pauillac/', 'Pauillac: the Bordeaux wine appellation guide', CIVB)
CIVB_PRIB = S3('https://www.bordeaux.com/en/pairings/prime-rib/', 'What wine with Prime Rib? (Pauillac classic pairing)', CIVB)
FR_WIKT_PAU = S3('https://fr.wiktionary.org/wiki/Pauillac', '“Pauillac”, pronunciation', 'Wiktionary (CC BY-SA 4.0)', 'reliable')
C['fr-pauillac'] = {
    'checked': '2026-12-18',
    'wine': 'Pauillac', 'colour': 'Red', 'grape': 'Cabernet Sauvignon, Merlot, Cabernet Franc',
    'say': [{'text': 'Pauillac', 'ipa': '/po.jak/', 'easy': 'poh-YAHK', 'src': [FR_WIKT_PAU]}],
    'taste': {'text': 'Powerful and elegant, deep-coloured, broad-shouldered reds with firm tannic structure and aromatic finesse: black cherry, liquorice, blackcurrant liqueur, rose petal, iris, cedar and incense; rich and robust yet refined.', 'src': [CIVB_PAU]},
    'style': {'text': 'Red wine only, led by Cabernet Sauvignon typically blended with Merlot, Cabernet Franc and Petit Verdot. About 90 % of Pauillac’s output by volume holds 1855 Grand Cru Classé status.', 'src': [CIVB_PAU]},
    'age': {'text': 'Built for the cellar: CIVB notes that Pauillac benefits from cellar ageing, with structured Bordeaux reds typically keeping 10–20 years.', 'src': [CIVB_PAU, CIVB_STYLES]},
    'area': {'text': '1,220 ha along the Left Bank of the Gironde estuary in the Médoc (7.5 % of the Médoc vineyard), tended by 47 winegrowers across 18 Grands Crus Classés (1855), 1 Cru Bourgeois and 1 cooperative. Deep Garonne gravel mixed with sand and clay gives natural drainage and drives vines to root deeply.', 'src': [CIVB_PAU]},
    'temp': RED_TEMP, 'glass': RED_GLASS, 'decant': RED_DECANT,
    'food': {'text': 'Grilled prime rib and structured red meats, local Pauillac lamb (Agneau de Pauillac PDO), or simple savoury dishes such as gnocchi drizzled with olive oil.', 'src': [CIVB_PAU, CIVB_PRIB]},
    'foods': ['meat', 'pasta'],
    'try': [{'id': 'fr-saint-julien', 'why': 'Neighbouring Left Bank Médoc commune on Garonne gravel, Cabernet Sauvignon-led'},
            {'id': 'fr-margaux', 'why': 'Left Bank Médoc red from the same Bordeaux grape varieties'}],
    'producers': {'tiers': [], 'note': 'Tiers not given in curated guidance: Pauillac has 18 Grands Crus Classés from the 1855 classification, including three Premiers Crus (Château Lafite Rothschild, Château Latour, Château Mouton Rothschild); five estates are listed under “Producers to know” in Expert view from the Conseil des Grands Crus Classés en 1855.'},
}

BIVB_ORG = 'Bureau Interprofessionnel des Vins de Bourgogne (BIVB)'
BIVB_BGN_AOC = S3('https://www.bourgogne-wines.com/wine-and-terroir/bourgogne-and-its-appellations/bourgogne,2458,9253.html?&args=Y29tcF9pZD0yMjc4JmFjdGlvbj12aWV3RmljaGUmaWQ9MjI1Jnw%3D', 'Bourgogne (regional appellation sheet)', BIVB_ORG)
BIVB_AOCS = S3('https://www.bourgogne-wines.com/wine-and-terroir/decoding-the-aocs/bourgogne-wines-decoding-the-aocs,2467,9263.html', 'Bourgogne wines: decoding the AOCs', BIVB_ORG)
BIVB_GRAPES = S3('https://www.bourgogne-wines.com/wine-and-terroir/our-grape-varietals-our-colors/pinot-noir-and-chardonnay-the-bourgogne-region-s-two-noble-grape-varietals,2475,9265.html', 'Pinot Noir and Chardonnay: the Bourgogne region’s two noble grape varietals', BIVB_ORG)
BIVB_CLIMATE = S3('https://www.bourgogne-wines.com/wine-and-terroir/our-natural-assets/climatology/an-ideal-climate-for-producing-great-wines,2483,9268.html', 'Climatology: an ideal climate for producing great wines', BIVB_ORG)
FR_WIKT_BGN = S3('https://fr.wiktionary.org/wiki/Bourgogne', '“Bourgogne”, pronunciation', 'Wiktionary (CC BY-SA 4.0)', 'reliable')
C['fr-bourgogne'] = {
    'checked': '2026-12-18',
    'wine': 'Bourgogne', 'colour': 'White, red and rosé', 'grape': 'Chardonnay, Pinot Noir',
    'say': [{'text': 'Bourgogne', 'ipa': '/buʁ.ɡɔɲ/', 'easy': 'boor-GON-yuh', 'src': [FR_WIKT_BGN]},
            {'text': 'Burgundy', 'ipa': '/ˈbɜːɡəndi/', 'easy': 'BUR-gun-dee', 'src': [WIKT3('Burgundy')]}],
    'taste': {'text': 'White (Bourgogne blanc): light golden with green highlights; gunflint or field mushroom in Yonne, hazelnut, honey, butter and spice in Côte-d’Or, white flowers (hawthorn, acacia) and flint in Saône-et-Loire—dry, rounded and persistent. Red (Bourgogne rouge): crimson turning dark ruby with age; small red and black berries (strawberry, cherry, blackcurrant, bilberry) evolving to prune, pepper, underbrush and mushroom; lively, supple and structured.', 'src': [BIVB_BGN_AOC]},
    'style': {'text': 'One of Bourgogne’s 7 regional AOCs—the regional entry point beneath Village, Premier Cru and Grand Cru appellations—made mainly as single-varietal dry white (Chardonnay) and red or rosé (Pinot Noir, with some César in the Yonne).', 'src': [BIVB_BGN_AOC, BIVB_AOCS]},
    'grapes': {'text': 'Within AOC Bourgogne (2022 BIVB area): reds 1,681.51 ha, whites 1,194.07 ha, rosés 35.78 ha (Pinot Noir for reds/rosés with some César in Yonne; Chardonnay for whites). Across the wider Bourgogne vineyard (all 84 AOCs): Chardonnay 57 %, Pinot Noir 34 %, Aligoté 6 %, and other varieties (Gamay, Sauvignon, César, etc.) 3 %.', 'src': [BIVB_BGN_AOC, BIVB_GRAPES]},
    'area': {'text': 'Regional AOC created on 31 July 1937 across 299 producing communes in three departments—Yonne (54), Côte-d’Or (91) and Saône-et-Loire (154)—at the confluence of continental, oceanic and southerly climates (200–500 m slopes, ~700 mm annual rainfall, ~1,300 April–September sunshine hours). Subdivided into named geographical denominations (such as Bourgogne Côte d’Or, Hautes Côtes de Nuits, Hautes Côtes de Beaune and Côte Chalonnaise), each covered on its own page.', 'src': [BIVB_BGN_AOC, BIVB_AOCS, BIVB_CLIMATE]},
    'temp': {'text': 'White: 11–13 °C. Red: 12–14 °C for young wines, 14–16 °C for older wines.', 'src': [BIVB_BGN_AOC]},
    'glass': {'text': 'General BIVB guide: a stemmed glass narrowing toward the top—wider bowl for reds, narrower for whites; fill to about a third and hold by the foot.', 'general': True, 'src': [BIVB_GLASS]},
    'decant': RED_DECANT,
    'food': {'text': 'White as an aperitif or with fish, shellfish, onion tarts and soft or hard cheeses (Brie, Vacherin, Saint-Nectaire, Mont d’Or, Beaufort, Comté, Gruyère). Red with vegetable salads, meat or poultry tarts, simmered beef (pot-au-feu), veal, fish (for red-with-fish pairings), or hard cheeses like Gouda.', 'src': [BIVB_BGN_AOC]},
    'foods': ['seafood', 'cheese', 'meat', 'poultry', 'veg'],
    'try': [{'id': 'fr-chablis', 'why': 'Northern Bourgogne Chardonnay-only white with a brisk, mineral style'},
            {'id': 'fr-bourgogne-cote-chalonnaise', 'why': 'One of the named geographical denominations within AOC Bourgogne'}],
    'producers': {'tiers': [], 'note': 'Tiers not given: no official or reliable source that ranks AOC Bourgogne producers has been checked. The five houses and domaines under “Producers to know” come from the BIVB directory, unranked.'},
}

CVC = 'Consorzio Vino Chianti (consorziovinochianti.it)'
CVC_ID = S3('https://www.consorziovinochianti.it/identikit-chianti/', 'Identikit Chianti', CVC)
CVC_TYPES = S3('https://www.consorziovinochianti.it/le-tipologia-di-chianti/', 'Le tipologie di Chianti', CVC)
CVC_LANDS = S3('https://www.consorziovinochianti.it/le-terre-del-vino-chianti/', 'Le terre del vino Chianti', CVC)
CVC_ROSE = S3('https://www.consorziovinochianti.it/il-chianti-rose/', 'Il Chianti Rosé', CVC)
VT_CH = S3('https://www.visittuscany.com/en/flavors/chianti-docg/', 'Chianti DOCG', 'Visit Tuscany (official tourism site of the Tuscany Region)', 'reliable')
C['it-chianti'] = {
    'wine': 'Chianti', 'colour': 'Red and rosé', 'grape': 'Sangiovese',
    'say': [{'text': 'Chianti', 'ipa': '/kiˈɑnti/', 'easy': 'kee-AHN-tee', 'src': [WIKT3('Chianti')]}],
    'taste': {'text': 'Translucent ruby red, turning garnet with age; dry, savoury and slightly tannic, with violet and small red-berry aromas. Young Annata wines are light-bodied, fresh and crisp; Superiore has more body and concentration; Riserva develops dark forest fruit, earthy and oak-aged notes; Rosé is pale pink, dry, fresh and fruity.', 'src': [CVC_ID, CVC_TYPES, CVC_ROSE]},
    'style': {'text': 'By its rules, at least 60 % and up to 100 % Sangiovese, with up to 40 % other authorised Tuscan varieties (white grapes at most 10 %; Cabernet Franc and Cabernet Sauvignon at most 15 %, or 10 % in Colli Senesi). Made as Annata, Superiore, Riserva and Rosé, and in eight sub-zones.', 'src': [CVC_ID, CVC_TYPES, CVC_ROSE]},
    'age': {'text': 'By its rules: Annata is released from 1 March after the harvest (1 September for Superiore, Rùfina and Colli Fiorentini; 1 December of the harvest year for Rosé); Riserva ages at least 24 months in cellar before release. Young Chianti is drunk fresh, while structured sub-zone and Riserva wines keep for medium to long ageing.', 'src': [CVC_ID, CVC_TYPES, CVC_ROSE]},
    'area': {'text': 'Covers the Tuscan provinces of Florence, Siena, Arezzo, Pisa, Pistoia and Prato, with eight sub-zones: Colli Aretini, Colli Fiorentini, Colli Senesi, Colline Pisane, Montalbano, Montespertoli, Rùfina and Terre di Vinci.', 'src': [CVC_LANDS, CVC_ID]},
    'food': {'text': 'Young Chianti works throughout a meal and with ragù pasta sauces, boiled meats and stews; more structured, moderately aged styles pair with poultry and roast white meats; fuller aged wines and Riserva suit roasts, game and aged cheeses.', 'src': [VT_CH]},
    'foods': ['pasta', 'meat', 'poultry', 'cheese'],
    'temp': RED_TEMP, 'decant': RED_DECANT, 'glass': RED_GLASS,
    'try': [{'id': 'it-vino-nobile-di-montepulciano', 'why': 'Sangiovese-led Tuscan red by its rules (named Prugnolo Gentile locally)'}],
    'producers': {'tiers': [], 'note': 'Tiers not given: no official or reliable source that ranks Chianti DOCG producers has been checked.'},
}

# ---- Batch 4, Chunk 1: Spain (2026-12-20) ----
S4 = lambda url, title, pub, tier='official': {'url': url, 'title': title, 'publisher': pub, 'accessed': '2026-12-20', 'tier': tier}
WIKT4 = lambda word: S4(f'https://en.wiktionary.org/wiki/{word}', f'“{unquote(word)}”, pronunciation', 'Wiktionary (CC BY-SA 4.0)', 'reliable')

# DO Ribera del Duero
RD_WINES = S4('https://www.riberadelduero.es/la-do-ribera-del-duero/nuestros-vinos', 'Nuestros vinos (wine types & grape minima)', 'Consejo Regulador D.O. Ribera del Duero')
RD_CLIMA = S4('https://www.riberadelduero.es/la-do-ribera-del-duero/clima', 'Clima', 'Consejo Regulador D.O. Ribera del Duero')
RD_SUELOS = S4('https://www.riberadelduero.es/la-do-ribera-del-duero/suelos', 'Suelos', 'Consejo Regulador D.O. Ribera del Duero')
RD_PLIEGO = S4('https://www.riberadelduero.es/sites/default/files/consejo-regulador/pliego_de_condiciones_dop_riberaduero_consolidado_enero2018.pdf', 'Pliego de Condiciones D.O.P. Ribera del Duero', 'Consejo Regulador D.O. Ribera del Duero')
RD_ICEX = S4('https://www.foodswinesfromspain.com/en/wine/regions/duero-river-valley/ribera-del-duero-do', 'Ribera del Duero DO (citing MAPA & Consejo Regulador)', 'Foods and Wines from Spain (ICEX)')
RD_PAIR_ICEX = S4('https://www.foodswinesfromspain.com/en/wine/articles/2018/november/rioja-vs-ribera-del-duero-dueling-tempranillos', 'Rioja vs. Ribera del Duero, Dueling Tempranillos', 'Foods and Wines from Spain (ICEX)')
PANTRY_ICEX = S4('https://www.foodswinesfromspain.com/en/wine/articles/2021/february/go-to-guide-for-the-ultimate-spanish-pantry', 'Go-To Guide for the Ultimate Spanish Pantry', 'Foods and Wines from Spain (ICEX)')
PR_PAIR_ICEX = S4('https://www.foodswinesfromspain.com/en/wine/articles/2021/april/power-and-glory-the-red-wines-of-priorat', 'Power and Glory: The Red Wines of Priorat', 'Foods and Wines from Spain (ICEX)')
BZ_PAIR_ICEX = S4('https://www.foodswinesfromspain.com/en/wine/news/2026/September/popular-chilled-spanish-red-wines-to-try', 'Popular Chilled Spanish Red Wines to Try', 'Foods and Wines from Spain (ICEX)')
GD_PAIR_ICEX = S4('https://www.foodswinesfromspain.com/en/wine/articles/2021/february/getting-to-know-the-grapes-godello', 'Getting to Know the Grapes: Godello', 'Foods and Wines from Spain (ICEX)')

C['es-ribera-del-duero'] = {
    'wine': 'Ribera del Duero',
    'colour': 'Red, rosé and white',
    'grape': 'Tempranillo',
    'say': [
        {'text': 'Ribera (del Duero)', 'ipa': '/riˈbeɾa/', 'easy': 'ree-BEH-rah', 'src': [WIKT4('ribera')]},
        {'text': 'Duero', 'na': 'No Wiktionary IPA entry was loaded for Duero.', 'src': [WIKT4('ribera')]},
    ],
    'taste': {'text': 'Reds run from purple-violet young wines with fresh red and black fruit, lively acidity and low-to-medium body, through Roble wines combining fresh fruit with oak notes, to garnet Crianza and tile-to-purple Reserva/Gran Reserva wines showing stewed fruit, oak ageing aromas and medium-to-high body and persistence. Rosés are strawberry pink with wild-berry fruit and crisp acidity; whites are fresh, balanced and medium-to-high in acidity.', 'src': [RD_WINES]},
    'style': {'text': 'Mainly reds built on Tempranillo (locally Tinto Fino or Tinta del País), alongside smaller volumes of fruity rosés and fresh or barrel-fermented whites. Every bottle carries a numbered, colour-coded Consejo Regulador back label (contraetiqueta) verifying origin, analytical testing and sensory approval.', 'src': [RD_WINES, RD_ICEX]},
    'grapes': {'text': 'By DO rules: reds must contain at least 95 % authorised red grapes and at least 75 % Tempranillo (Tinto Fino / Tinta del País), with Cabernet Sauvignon, Merlot, Malbec and Garnacha Tinta also permitted; rosés require at least 50 % authorised red grapes; whites require at least 75 % Albillo Mayor.', 'src': [RD_WINES, RD_PLIEGO]},
    'levels': {'text': 'Categories in the DO rules: Tintos jóvenes (unoaked or under 3 months in barrel), Tintos Jóvenes Roble (over 3 months in barrel), Crianza, Reserva and Gran Reserva; whites are made unoaked or barrel-fermented/aged. Yields are capped at 7,000 kg/ha (49 hl/ha; max 70 L must/wine per 100 kg), minimum planting density is 2,000 vines/ha, minimum natural alcohol is 11 % vol, and all protected wines must be bottled inside the production zone. Exact per-category barrel/bottle ageing months from the updated Pliego were not loaded in full here.', 'src': [RD_WINES, RD_PLIEGO]},
    'area': {'text': '22,040 ha under vine (ICEX/MAPA) along roughly 115 km of the Duero river in Castilla y León (Burgos, Segovia, Soria and Valladolid provinces), with more than 300 wineries and 2,225 brands (Consejo Regulador). Altitude runs from 720 m to over 1,000 m (750–1,000 m in ICEX/MAPA). Extreme continental-Mediterranean climate: summer highs up to 42 °C, winter lows to −20 °C, low rainfall (<400 mm/yr per CR; 460 mm/yr per ICEX/MAPA) and ~2,400 sunshine hours. Thirty-two soil types over Miocene sediments: fine clay (structure), white limestone/calizo (elegance and complexity) and stony soils (ripeness).', 'src': [RD_CLIMA, RD_SUELOS, RD_WINES, RD_ICEX]},
    'temp': RED_TEMP, 'decant': RED_DECANT, 'glass': RED_GLASS,
    'food': {'text': 'Wood-roasted suckling lamb (lechazo), wild game, grilled red meats and dry-cured jamón Serrano or Ibérico (ICEX).', 'src': [RD_PAIR_ICEX, PANTRY_ICEX]},
    'foods': ['meat', 'pork'],
    'try': [{'id': 'es-rioja', 'why': 'Spain’s other flagship Tempranillo-led DO'}],
    'producers': {'tiers': [], 'note': 'Five verified Consejo Regulador wineries are listed under Producers to know; no official DO ranking exists.'},
}

# DOQ Priorat
PR_MAIN = S4('https://www.doqpriorat.org/en/doq-priorat/', 'DOQ Priorat overview', 'Consell Regulador de la DOQ Priorat')
PR_HIST = S4('https://www.doqpriorat.org/en/history/', 'DOQ Priorat History', 'Consell Regulador de la DOQ Priorat')
PR_TERR = S4('https://www.doqpriorat.org/en/territory/', 'Territory & CERVIM mountain viticulture', 'Consell Regulador de la DOQ Priorat')
PR_VAR = S4('https://www.doqpriorat.org/en/varietals/', 'Varietals & slopes', 'Consell Regulador de la DOQ Priorat')
PR_NAMES = S4('https://www.doqpriorat.org/en/thenamesoftheland/', 'The names of the land (classification)', 'Consell Regulador de la DOQ Priorat')
PR_ICEX = S4('https://www.foodswinesfromspain.com/en/wine/regions/the-mediterranean-coast/priorat-doca', 'Priorat DOCa (citing MAPA & DOQ Priorat)', 'Foods and Wines from Spain (ICEX)')

C['es-priorat'] = {
    'wine': 'Priorat',
    'colour': 'Red and white',
    'grape': 'Garnacha, Cariñena',
    'say': [{'text': 'Priorat', 'ipa': '[pɾi.uˈɾat] (Central Catalan), [pɾi.oˈɾat] (Western)', 'easy': 'pree-oo-RAHT', 'src': [WIKT4('Priorat')]}],
    'taste': {'text': 'Powerful, deep red wines shaped by steep llicorella slate hillsides (laminated dark-copper slate and quartz interlaced with mica), very low yields (under 1 kg per vine on average) and long harvests from mid-September to late October or early November, allowing full skin maceration and rich phenolic extraction. Small amounts of white wine are also produced.', 'src': [PR_VAR, PR_ICEX, PR_PAIR_ICEX]},
    'style': {'text': 'Mountain (“heroic”) viticulture on steep “costers” slopes and narrow hand-worked terraces (member of CERVIM since 2013), anchored by native red Garnacha (Grenache) and Cariñena (Carignan) rather than international grapes.', 'src': [PR_TERR, PR_VAR]},
    'grapes': {'text': 'Recommended red varieties: Garnacha (Grenache) and Cariñena (Carignan). Permitted red varieties: Garnacha Peluda (Hairy Grenache), Tempranillo, Piquepoul, Cabernet Sauvignon, Cabernet Franc, Pinot Noir, Merlot and Syrah. Permitted white varieties: Garnacha Blanca, Cariñena Blanca, Macabeu, Pedro Ximénez, Chenin Blanc, Muscat of Alexandria, Muscat Blanc à Petits Grains, Xarel·lo, Piquepoul, Verdiell and Viognier.', 'src': [PR_VAR]},
    'levels': {'text': 'Site classification (“Els Noms de la Terra” / The Names of the Land), backed by 100 % plot traceability by the Consell Regulador: DOQ Priorat wine (regional typicity), Vins de Vila (village identity across the 12 wine-growing zones), Paratge Wines (delimited geology/microclimate), Vinya Classificada (single exceptional vineyard, bottled separately) and Gran Vinya Classificada (historic flagship single-vineyard wines). Legal maximum crop: 6,000 kg/ha for reds and 8,000 kg/ha for whites; maximum extraction 65 % (ICEX/MAPA).', 'src': [PR_NAMES, PR_ICEX]},
    'area': {'text': '17,629 ha total appellation area in Tarragona province (Catalonia), with 2,196.8 ha planted to vines across 511 growers (DOQ Priorat overview; “just over 2,000 ha, 575 winemakers and 109 wineries” on The Names of the Land; 1,916 ha in older ICEX/MAPA table). Twelve grape-growing zones: Bellmunt del Priorat, Gratallops, el Lloar, la Morera de Montsant, Porrera, Poboleda, Scala Dei, Torroja del Priorat, la Vilella Alta, la Vilella Baixa, Masos de Falset and Solanes del Molar. Altitude 75–750 m (DOQ Priorat; 200–650 m ICEX/MAPA); slopes mostly >15 % and up to 60 %. Climate (ICEX/MAPA): summer max 40 °C, winter min −3 °C, 500 mm/yr rainfall, 2,600 sunshine hours. Shallow single-horizon llicorella slate soil (bedrock at 10–15 cm, laminated dark-copper slate, low organic matter).', 'src': [PR_MAIN, PR_VAR, PR_NAMES, PR_ICEX]},
    'temp': RED_TEMP, 'decant': RED_DECANT, 'glass': RED_GLASS,
    'food': {'text': 'Full-flavoured dishes that match Priorat’s concentration: venison, braised lamb, smoked ribs, grilled meats, full-bodied cheeses and umami-rich roasted vegetables (ICEX).', 'src': [PR_PAIR_ICEX]},
    'foods': ['meat', 'cheese', 'veg'],
    'try': [{'id': 'es-montsant', 'why': 'Neighbouring Tarragona DO surrounding Priorat'}, {'id': 'es-bierzo', 'why': 'Steep old-vine slate-slope reds in north-west Spain'}],
    'producers': {'tiers': [], 'note': 'Five verified DOQ Priorat wineries are listed under Producers to know; no official producer ranking exists.'},
}

# DO Jerez-Xérès-Sherry
JZ_TYPES = S4('https://www.sherry.wine/sherry-wine', 'Sherry Wine — Types and classification', 'Consejo Regulador Jerez-Xérès-Sherry')
JZ_SPEC = S4('https://www.sherry.wine/sherry-wine/special-categories', 'Special Categories (VOS, VORS, 12/15 years, Vintage)', 'Consejo Regulador Jerez-Xérès-Sherry')
JZ_SERVE = S4('https://www.sherry.wine/enjoying-sherry/conservation-serving', 'Conservation & Serving', 'Consejo Regulador Jerez-Xérès-Sherry')
JZ_FINO = S4('https://www.sherry.wine/sherry-wine/dry-sherry-wines/fino', 'Fino — Tasting, production & food pairings', 'Consejo Regulador Jerez-Xérès-Sherry')
JZ_AMON = S4('https://www.sherry.wine/sherry-wine/dry-sherry-wines/amontillado', 'Amontillado — Tasting, production & food pairings', 'Consejo Regulador Jerez-Xérès-Sherry')
JZ_OLOR = S4('https://www.sherry.wine/sherry-wine/dry-sherry-wines/oloroso', 'Oloroso — Tasting, production & food pairings', 'Consejo Regulador Jerez-Xérès-Sherry')
JZ_PX = S4('https://www.sherry.wine/sherry-wine/naturally-sweet-sherry-wine/pedro-ximenez', 'Pedro Ximénez — Tasting, production & food pairings', 'Consejo Regulador Jerez-Xérès-Sherry')
JZ_ALB = S4('https://www.sherry.wine/es/noticias/que-es-la-albariza-el-suelo-que-define-al-jerez', '¿Qué es la albariza? El suelo que define al jerez', 'Consejo Regulador Jerez-Xérès-Sherry')
JZ_ICEX = S4('https://www.foodswinesfromspain.com/en/wine/regions/andalusia/jerez-xeres-sherry-y-manzanilla-sanlucar-de-barrameda-do', 'Jerez-Xérès-Sherry & Manzanilla DO (citing MAPA & Consejo Regulador)', 'Foods and Wines from Spain (ICEX)')

C['es-jerez-xeres-sherry'] = {
    'wine': 'Jerez-Xérès-Sherry',
    'colour': 'Fortified white (pale straw to deep mahogany/ebony)',
    'grape': 'Palomino Fino, Pedro Ximénez, Moscatel',
    'say': [
        {'text': 'Jerez', 'ipa': '/xeˈɾeθ/ (Spain), /xeˈɾes/ (Latin America)', 'easy': 'heh-RETH', 'src': [WIKT4('jerez')]},
        {'text': 'Sherry', 'ipa': '/ˈʃɛɹi/', 'easy': 'SHEH-ree', 'src': [WIKT4('sherry')]},
    ],
    'taste': {'text': 'Spans from bone-dry, pale straw Fino (sharp, delicate almond, fresh dough and wild herbs) through amber Amontillado (hazelnut, aromatic herbs, dark tobacco, dry finish) and powerful mahogany Oloroso (walnut, noble wood, golden tobacco, truffle, leather, full-bodied dry finish) to dark ebony, velvety-syrupy Pedro Ximénez (raisins, figs, dates, honey, coffee, dark chocolate and liquorice).', 'src': [JZ_TYPES, JZ_FINO, JZ_AMON, JZ_OLOR, JZ_PX]},
    'style': {'text': 'Fortified Andalusian wines grouped into three official families: Vinos Generosos (dry, <5 g/L sugar, usually Palomino — Fino, Amontillado, Oloroso, Palo Cortado, plus coastal cousin Manzanilla under its own DO), Generosos de Licor (blended sweetened styles >5 g/L — Pale Cream, Medium, Cream) and Vinos Dulces Naturales (sun-dried “asoleo” Pedro Ximénez and Moscatel, partially fermented and fortified).', 'src': [JZ_TYPES]},
    'grapes': {'text': 'Three white grapes anchor the DO: Palomino Fino (for dry Generoso styles), Pedro Ximénez and Moscatel (primarily for naturally sweet wines from sun-dried grapes).', 'src': [JZ_TYPES, JZ_ICEX]},
    'levels': {'text': 'Dynamic “criaderas y solera” fractional blending in oak butts (plus optional static “añada” vintage ageing under sealed Consejo supervision). The general stock quota requires 3 L kept in stock per 1 L sold (guaranteeing at least 3 years’ average age; Fino requires min 2 years’ biological ageing under flor). Special certified age tiers for Amontillado, Oloroso, Palo Cortado and PX: Indication of Age (12 years = 1/12 quota, 15 years = 1/15 quota), VOS / Vinum Optimum Signatum (>20 years average, 20:1 quota) and VORS / Vinum Optimum Rare Signatum (>30 years average, 30:1 quota), verified by lab analysis and an independent Tasting Committee. Maximum crop: 14,285 kg/ha; max extraction 70 % (ICEX/MAPA). Irrigation is prohibited under DO rules.', 'src': [JZ_SPEC, JZ_FINO, JZ_ALB, JZ_ICEX]},
    'area': {'text': '6,541.99 ha under vine in the province of Cádiz (Andalusia), altitude 20–100 m (ICEX/MAPA), centred on the triangle of Jerez de la Frontera, Sanlúcar de Barrameda and El Puerto de Santa María (organised into vineyard “pagos” such as Macharnudo). Climate: summer max 40 °C, winter min 0 °C, 620 L/m² rainfall, 300 sunshine days/yr, tempered by Atlantic influence and Poniente/Levante winds. Iconic white calcareous “albariza” soil of marine origin (calcium carbonate, clay, silica and fossil diatoms) retains winter rain so roots reach 6 m deep and 12 m long (subtypes: tosca de barajuelas, tosca cerrada, lentejuelas), plus clay and coastal sandy soils.', 'src': [JZ_ALB, JZ_ICEX]},
    'temp': {'text': 'Fino and Manzanilla chilled at 5–7 °C (Fino sheet also gives 6–8 °C); Pale Cream 7–9 °C; Amontillado, Oloroso, Medium and Pedro Ximénez 12–14 °C; VOS and VORS about 15 °C.', 'src': [JZ_SERVE, JZ_FINO, JZ_AMON, JZ_OLOR, JZ_PX]},
    'glass': {'text': 'Use a good quality generic white wine glass with a generous bowl and long stem rather than a small “copita”, which restricts the wine’s aromatics.', 'src': [JZ_SERVE]},
    'decant': {'na': 'No general decanting instruction is given on the Consejo Regulador serving guide.', 'src': [JZ_SERVE]},
    'age': {'text': 'Sherry reaches optimal drinking condition when bottled and generally does not improve further in bottle; store upright in a cool, dark, vibration-free place. General guide once bottled: Fino/Manzanilla up to 1 yr closed (up to 1 week opened, refrigerated); other styles up to 3 yrs closed (up to 2 months opened); VOS/VORS indeterminate closed (3 months opened).', 'src': [JZ_SERVE]},
    'food': {'text': 'Fino: aperitif, olives, nuts, Iberian cured ham, shellfish, anchovies, sashimi, gazpacho, vinaigrette salads. Amontillado: consommés, white meat, tuna, wild mushrooms, asparagus, artichokes, semi-cured cheeses. Oloroso: red meat, game, stews (oxtail, cheeks), wild mushrooms, cured cheeses. Pedro Ximénez: bitter chocolate, ice cream, intense blue cheeses (Cabrales, Roquefort).', 'src': [JZ_FINO, JZ_AMON, JZ_OLOR, JZ_PX]},
    'foods': ['seafood', 'meat', 'pork', 'cheese', 'veg'],
    'try': [{'id': 'es-manzanilla-de-sanlucar', 'why': 'Sibling biological-aged DO in coastal Sanlúcar de Barrameda'}, {'id': 'es-montilla-moriles', 'why': 'Andalusian fortified DO using Pedro Ximénez and flor ageing'}],
    'producers': {'tiers': [], 'note': 'Five verified Consejo Regulador bodegas (Memoria 2025) are listed under Producers to know; no official producer ranking exists.'},
}

# ---- Batch 4, Chunk 2: Spain (2026-12-20) ----
# DO Rías Baixas
RB_WINES = S4('https://doriasbaixas.com/en/our-wines/', 'Discover our wines (sub-zones, history & pergola viticulture)', 'Consejo Regulador DO Rías Baixas')
RB_VAR = S4('https://doriasbaixas.com/en/rias-baixas-grape-varieties/', 'Rías Baixas grape varieties', 'Consejo Regulador DO Rías Baixas')
RB_TEMP = S4('https://doriasbaixas.com/debe-enfriarse-el-vino-descubre-la-temperatura-ideal-a-la-que-servirlo/', 'Ideal serving temperatures for DO Rías Baixas', 'Consejo Regulador DO Rías Baixas')
RB_FOOD = S4('https://doriasbaixas.com/los-principios-del-maridaje-perfecto-y-como-aplicarlos-con-vinos-rias-baixas/', 'Pairing principles for DO Rías Baixas wines', 'Consejo Regulador DO Rías Baixas')
RB_ICEX = S4('https://www.foodswinesfromspain.com/en/wine/regions/green-spain/rias-baixas-do', 'Rías Baixas DO (citing MAPA & Consejo Regulador)', 'Foods and Wines from Spain (ICEX)')

C['es-rias-baixas'] = {
    'wine': 'Rías Baixas',
    'colour': 'White (predominantly), red and sparkling',
    'grape': 'Albariño, Loureira, Treixadura',
    'say': [{'text': 'Rías Baixas', 'na': 'No Wiktionary IPA entry was loaded for Rías Baixas.', 'src': [WIKT4('baixas')]}],
    'taste': {'text': 'Fragrant, fruity Atlantic white wines led by Albariño: lively integrated acidity, citrus, fruit and floral notes, light-to-fresh texture and great food versatility. Smaller red bottlings show bright acidity and red-berry fruit; traditional-method sparkling wines (Rías Baixas Espumoso) bring fine bubbles and creamy texture.', 'src': [RB_WINES, RB_VAR, RB_FOOD]},
    'style': {'text': 'Single-varietal Albariño dominates (96 % of grape production and 95 % of wine), supplemented by indigenous multi-varietal blends (such as Rosal and Condado do Tea), barrel-aged whites (Rías Baixas Barrica), sparkling wines and small-volume reds. Vines are traditionally trained on high pergolas across micro-plots tended by more than 5,000 growers.', 'src': [RB_WINES, RB_FOOD]},
    'grapes': {'text': 'Fourteen indigenous varieties in the DO dossier (6 white, 8 red). White: Albariño (over 4,000 ha vs 200 ha in 1975), Loureira Blanca / Marqués, Treixadura, Caíño Blanco, Torrontés and Godello. Red: Brancellao, Espadeiro, Caíño Tinto, Sousón, Loureira Tinta, Mencía, Pedral and Castañal.', 'src': [RB_VAR]},
    'levels': {'text': 'Nine wine types across five sub-zones (Val do Salnés, Condado do Tea, O Rosal, Ribeira do Ulla, Soutomaior). Maximum crop (ICEX/MAPA): 12,000 kg/ha for Albariño, 11,000 kg/ha for Caíño Tinto and 12,500 kg/ha for other authorised varieties; max extraction 70 % for whites and 72 % for reds.', 'src': [RB_WINES, RB_ICEX]},
    'area': {'text': '4,077 ha under vine in Pontevedra (southern Galicia), altitude 0–300 m, sandy soils on a granitic base (ICEX/MAPA). Atlantic climate: summer max 25.6 °C, winter min 6 °C, 1,691 mm/yr rainfall and 2,223 sunshine hours. Documented since the 5th century (Cistercian monasteries such as Armenteira and manor “pazos”); DO established in 1988.', 'src': [RB_WINES, RB_ICEX]},
    'temp': {'text': 'General DO Rías Baixas white recommendation: 9–12 °C (table also gives 5–8 °C for young whites and sparkling, 9–12 °C for aged whites, 12–14 °C for young reds, 14–17 °C for aged reds). Chill 1 hour in the fridge and remove 10 minutes before serving.', 'src': [RB_TEMP]},
    'glass': {'text': 'Serve in a long-stemmed glass and keep the bottle in an ice-and-water bucket or cooler sleeve during the meal.', 'src': [RB_TEMP]},
    'decant': {'na': 'No decanting guidance is published on the DO Rías Baixas serving page.', 'src': [RB_TEMP]},
    'food': {'text': 'Albariño: fish and shellfish, seafood rice/paella, spicy/salty/rich dishes, roast poultry, cream or butter sauces, salads and creamy cheeses. Rosal & Condado blends: grilled vegetables, risotto, river fish (salmon, lamprey), baked pasta and mushrooms. Barrica: smoked or grilled fish and meats, white-meat stews. Tintos: Galician cocido, lacón con grelos and lamb.', 'src': [RB_FOOD]},
    'foods': ['seafood', 'poultry', 'cheese', 'veg', 'pasta'],
    'try': [{'id': 'es-ribeiro', 'why': 'Neighbouring Galician white-wine DO'}, {'id': 'es-ribeira-sacra', 'why': 'Steep inland Galician DO known for Mencía'}],
    'producers': {'tiers': [], 'note': 'Five verified DO Rías Baixas wineries (2025 certified list) are listed under Producers to know; no official producer ranking exists.'},
}

# DO Bierzo
BZ_ZONE = S4('https://www.crdobierzo.es/es/denominacion-de-origen/zona-de-produccion/', 'Zona de producción (climate, soils & altitude)', 'Consejo Regulador DO Bierzo')
BZ_VAR = S4('https://www.crdobierzo.es/es/denominacion-de-origen/variedades-de-uva/', 'Variedades de uva (shares & traits)', 'Consejo Regulador DO Bierzo')
BZ_CLAS = S4('https://www.crdobierzo.es/es/clasificacion/', 'Clasificación del viñedo por municipios, parajes y parcelas', 'Consejo Regulador DO Bierzo')
BZ_HIST = S4('https://www.crdobierzo.es/es/el-bierzo/historia/', 'Historia de El Bierzo', 'Consejo Regulador DO Bierzo')
BZ_ICEX = S4('https://www.foodswinesfromspain.com/en/wine/regions/green-spain/bierzo-do', 'Bierzo DO (citing MAPA & Consejo Regulador)', 'Foods and Wines from Spain (ICEX)')

C['es-bierzo'] = {
    'wine': 'Bierzo',
    'colour': 'Red and white',
    'grape': 'Mencía, Godello',
    'say': [{'text': 'Bierzo', 'na': 'No Wiktionary IPA entry was loaded for Bierzo.', 'src': [BZ_ZONE]}],
    'taste': {'text': 'Red wines centre on Mencía (over 70 % of the vineyard): early-ripening, aromatic and balanced in moderate Atlantic-influenced warmth; Godello leads the structured whites.', 'src': [BZ_VAR, BZ_ICEX]},
    'style': {'text': 'Old-vine hillside and river-terrace viticulture built on atomised small parcels (“minifundio”) oriented in all directions, with a growing focus on village- and site-designated bottlings (Vino de Villa and Vino de Paraje).', 'src': [BZ_ZONE, BZ_CLAS]},
    'grapes': {'text': 'CRDO Bierzo vineyard shares: Mencía 70.5 % (main red), Godello 16.7 % (main white), Palomino (Jerez/Listán) 9 %, Doña Blanca (Valenciana) 2 %, Garnacha Tintorera (Alicante Bouschet) 1.5 %, Malvasía 0.1 %, plus minor Estaladiña (<2 ha) and Merenzao (2–3 ha).', 'src': [BZ_VAR]},
    'levels': {'text': 'Geographical vineyard classification under EU Reg. 1308/2013: Vino de Villa (100 % grapes from a named municipality or pedanía) and Vino de Paraje (100 % grapes from a named cadastral paraje), each subject to specific yield caps in the Pliego. Maximum crop (ICEX/MAPA): 11,000 kg/ha for Mencía, Godello, Doña Blanca and Malvasía; 12,000 kg/ha for Garnacha Tintorera and Palomino; max extraction 74 %.', 'src': [BZ_CLAS, BZ_ICEX]},
    'area': {'text': 'Comarca covers 2,954.28 km² in northwestern León (Castilla y León), with 2,982.04 ha under vine (ICEX/MAPA). Altitude 450–800 m (CRDO; 450–1,000 m ICEX/MAPA). Miocene/Quaternary silty-loam soils, moderately acidic (pH ~5.5) and carbonate-free; slopes contain quartzite and slate (some granite and limestone). Sierra de los Ancares shelters Atlantic storms to create a continental-oceanic microclimate: avg temp 12.3 °C (cold months 3.6 °C, warm 23.6 °C), 721 mm/yr rain (652 mm ICEX/MAPA), 2,100–2,200 sunshine hrs.', 'src': [BZ_ZONE, BZ_ICEX]},
    'temp': RED_TEMP, 'decant': RED_DECANT, 'glass': RED_GLASS,
    'food': {'text': 'Young DO Bierzo Mencía pairs with charcuterie boards and herbed cheeses (served slightly chilled); structured Mencía pairs with richer meat dishes, and Bierzo Godello whites pair with seafood and richer cheeses (ICEX).', 'src': [BZ_PAIR_ICEX, GD_PAIR_ICEX]},
    'foods': ['pork', 'cheese', 'seafood'],
    'try': [{'id': 'es-ribeira-sacra', 'why': 'Neighbouring Galician DO focused on Mencía on steep slate slopes'}, {'id': 'es-valdeorras', 'why': 'Adjacent Sil-valley DO famed for 100 % Godello'}],
    'producers': {'tiers': [], 'note': 'Five verified CRDO Bierzo wineries are listed under Producers to know; no official producer ranking exists.'},
}

# DO Penedès (link es-cava, do NOT duplicate Cava)
PN_MAIN = S4('https://dopenedes.cat/en/dopenedes/', 'DO Penedès — History, zones, 100 % organic & Clàssic Penedès', 'Consell Regulador de la DO Penedès')
PN_ICEX = S4('https://www.foodswinesfromspain.com/en/wine/regions/the-mediterranean-coast/penedes-do', 'Penedés DO (citing MAPA & Consell Regulador)', 'Foods and Wines from Spain (ICEX)')

C['es-penedes'] = {
    'wine': 'Penedès',
    'colour': 'White, red, rosé and sparkling (Clàssic Penedès)',
    'grape': 'Xarel·lo, Macabeu, Parellada',
    'say': [{'text': 'Penedès', 'na': 'No Wiktionary IPA entry was loaded for Penedès (Catalan etymology: penya, “crag”).', 'src': [WIKT4('Pened%C3%A8s')]}],
    'taste': {'text': 'Xarel·lo leads the whites, yielding smooth, silky, fruity young wines with crisp acidity and fuller, mineral-finished barrel-aged whites. Reds (35 % of bottles) bring body, structure and silky tannins; rosés are fragrant and persistent. Clàssic Penedès sparkling wines are balanced and structured from bottle fermentation on lees.', 'src': [PN_MAIN]},
    'style': {'text': 'Catalonia’s oldest wine DO and, as of the 2025 harvest, the world’s first 100 % organic appellation (without synthetic pesticides, herbicides or chemical fertilisers). Sparkling wine made under DO Penedès carries the Clàssic Penedès designation (separate from DO Cava — see the Cava page linked below).', 'src': [PN_MAIN, PN_ICEX]},
    'grapes': {'text': 'Indigenous whites led by Xarel·lo alongside Macabeu, Parellada, Subirat Parent and Malvasia de Sitges (plus Chardonnay and Muscat). Indigenous reds include Ull de Llebre (Tempranillo), Garnacha Negra, Samsó/Carinyena, Monastrell, Sumoi Negre and Moneu (plus Cabernet Sauvignon, Merlot and Pinot Noir).', 'src': [PN_MAIN, PN_ICEX]},
    'levels': {'text': 'Clàssic Penedès (introduced 2014): 100 % organic, 100 % Penedès, traditional/ancestral method with second fermentation in bottle; cellar ageing is stated as at least 15 months (Reserva) in the Clàssic Penedès section & ICEX/MAPA (DO intro paragraph cites 18 months). Maximum crop (ICEX/MAPA): 9,000 kg/ha for reds (70 % extraction) and 12,000 kg/ha for whites (66 % extraction). Note: DO Cava is a distinct appellation covering sparkling wine here and beyond; see the linked Cava page.', 'src': [PN_MAIN, PN_ICEX]},
    'area': {'text': 'Between Barcelona and Tarragona, stretching from the Mediterranean coast to 900 m (ICEX/MAPA). 17,894 ha under vine (ICEX/MAPA; the DO English overview page writes “more than 2,500 ha”, noted here honestly). Calcareous soils across 10 zoned terroirs: Alts d’Ancosa, Conca de Foix, Costers de l’Anoia, Costers del Lavernó, Costers del Montmell, Marina del Garraf, Massís del Garraf, Montanyes d’Ordal, Turons de Vilafranca and Vall Bitlles-Anoia. Climate (ICEX/MAPA): summer max 32 °C, winter min −5 °C, 500 mm/yr rain, 2,627 sunshine hours.', 'src': [PN_MAIN, PN_ICEX]},
    'temp': {'text': 'General guide by style: Clàssic Penedès sparkling 6–8 °C; lively young whites and rosés 10–12 °C; fuller barrel-aged whites 12–14 °C; reds 16–17 °C.', 'general': True, 'src': [BIVB_TEMP]},
    'glass': {'text': 'General guide by style: a narrow/flute glass for Clàssic Penedès sparkling; a narrower-bowled stemmed glass for whites and rosés; a wider-bowled stemmed glass for reds.', 'general': True, 'src': [BIVB_GLASS]},
    'decant': {'na': 'No DO Penedès decanting guidance was published on the pages read.', 'src': [PN_MAIN]},
    'food': {'na': 'No official DO Penedès food-pairing guide is published on the Consell Regulador pages checked.', 'src': [PN_MAIN]},
    'try': [{'id': 'es-cava', 'why': 'Separate traditional-method sparkling DO overlapping Penedès'}, {'id': 'es-priorat', 'why': 'Catalan DOCa on steep slate hills to the southwest'}],
    'producers': {'tiers': [], 'note': 'Five verified DO Penedès wineries are listed under Producers to know; no official producer ranking exists.'},
}

# ---- Batch 5, Chunk 1: Italy (2026-12-22) ----
S5 = lambda url, title, pub, tier='official': {'url': url, 'title': title, 'publisher': pub, 'accessed': '2026-12-22', 'tier': tier}
WIKT5 = lambda word: S5(f'https://en.wiktionary.org/wiki/{word}', f'“{unquote(word)}”, pronunciation', 'Wiktionary (CC BY-SA 4.0)', 'reliable')
# article-by-article rules already read for the sommelier layer (data/somm/<id>.json)
DISC5 = lambda name: {**S5('https://www.masaf.gov.it/flex/cm/pages/ServeBLOB.php/L/IT/IDPagina/4625', f'Disciplinare di produzione: {name}', 'MASAF (Italian Ministry of Agriculture)'), 'accessed': '2026-12-13'}

LV5 = 'Consorzio di Tutela Barolo Barbaresco Alba Langhe e Dogliani'
BB_MAIN = S5('https://www.langhevini.it/en/le-denominazioni-tutelate-dal-consorzio/barbaresco-docg/', 'Barbaresco DOCG', LV5)
BB_CLIMA = S5('https://www.langhevini.it/en/clima/', 'Climate and Geology', LV5)
BB_LANGHE = S5('https://www.langhevini.it/en/langhe/', 'The Langhe (gastronomic pairings)', LV5)

C['it-barbaresco'] = {
    'checked': '2026-12-22',
    'wine': 'Barbaresco', 'colour': 'red', 'grape': 'Nebbiolo',
    'say': [{'text': 'Barbaresco', 'ipa': '/bar.baˈres.ko/ (Italian)', 'easy': 'bar-bah-RES-koh', 'src': [WIKT5('Barbaresco')]}],
    'taste': {'text': 'Bright ruby to garnet red. Raspberry and red-fruit jam, geranium and violet, then green pepper, cinnamon, nutmeg, hay, toasted hazelnut, vanilla and sometimes anise. Dry and full on the palate.', 'src': [BB_MAIN, DISC5('Barbaresco')]},
    'style': {'text': 'A pure Nebbiolo red that the Consorzio describes as elegant and aromatically complex; the sister wine of Barolo, from the hills on the other side of Alba.', 'src': [BB_MAIN]},
    'grapes': {'text': '100 % Nebbiolo, by the rules.', 'src': [DISC5('Barbaresco')]},
    'levels': {'text': 'Barbaresco: at least 26 months of ageing, 9 of them in wood, on sale from 1 January of the third year after the harvest. Riserva: at least 50 months, 9 in wood, on sale from 1 January of the fifth year. Both are counted from 1 November of the harvest year. Additional Geographical Mentions (named vineyard areas) were delimited in 2010 and may appear on the label.', 'src': [DISC5('Barbaresco'), BB_MAIN]},
    'area': {'text': 'All of the communes of Barbaresco, Treiso and Neive, plus part of Alba. The Consorzio describes this zone as more uniform than the Barolo zone, with milder temperatures, less rain, and narrow valleys that let the wind through. Soils are mainly Sant’Agata Fossili marls (silt and clay, little sand), with the more calcareous Lequio formation around San Rocco Seno d’Elvio and Treiso.', 'src': [BB_MAIN, BB_CLIMA]},
    'temp': RED_TEMP, 'decant': RED_DECANT, 'glass': RED_GLASS,
    'age': {'text': 'Usually at its best between 5 and 10 years, though it can live much longer.', 'src': [BB_MAIN]},
    'food': {'text': 'Langhe dishes (the Consorzio’s pairings for the whole area, not Barbaresco alone): carne all’albese (raw veal), vitello tonnato, tajarin egg pasta and ravioli del plin, with Alba white truffle in season.', 'src': [BB_LANGHE]},
    'foods': ['meat', 'poultry', 'pasta'],
    'try': [{'id': 'it-barolo', 'why': 'Also 100 % Nebbiolo by its rules, from the hills on the other side of Alba'}],
    'producers': {'tiers': [], 'note': 'Tiers not given: no official or reliable source that ranks Barbaresco producers has been checked. The names under “Producers to know” are Consorzio members, unranked.'},
}

BM = 'Consorzio del Vino Brunello di Montalcino'
BM_WINES = S5('https://www.consorziobrunellodimontalcino.it/en/583/wines', 'Montalcino wines: characteristics, rules, serving and food', BM)
BM_TERR = S5('https://www.consorziobrunellodimontalcino.it/en/567/territory', 'Montalcino: territory and history', BM)

C['it-brunello-di-montalcino'] = {
    'checked': '2026-12-22',
    'wine': 'Brunello di Montalcino', 'colour': 'red', 'grape': 'Sangiovese',
    'say': [{'text': 'Brunello', 'ipa': '/bruˈnɛl.lo/ (Italian)', 'easy': 'broo-NEL-loh', 'src': [WIKT5('Brunello')]},
            {'text': 'Montalcino', 'na': 'Not available: Wiktionary has an entry for Montalcino but gives no pronunciation.', 'src': [WIKT5('Montalcino')]}],
    'taste': {'text': 'Bright garnet red with an intense, lasting nose of undergrowth, aromatic wood, berries, light vanilla and jam. Dry, lightly tannic, elegant and harmonious, with a long finish.', 'src': [BM_WINES]},
    'style': {'text': 'A long-lived red from Sangiovese alone, which is known locally as Brunello. Rosso di Montalcino is the younger, fresher red from the same grape and town.', 'src': [BM_WINES]},
    'grapes': {'text': '100 % Sangiovese, by the rules.', 'src': [DISC5('Brunello di Montalcino'), BM_WINES]},
    'levels': {'text': 'Brunello: at least 2 years in oak and 4 months in bottle, on sale from 1 January of the year after the fifth year counted from the harvest. Riserva: at least 2 years in oak and 6 months in bottle, on sale one year later. Maximum crop 8 t/ha, minimum alcohol 12.5 % vol, and bottling only inside the production area.', 'src': [DISC5('Brunello di Montalcino'), BM_WINES]},
    'area': {'text': 'The historic borders of the commune of Montalcino, about 40 km south of Siena: 24,000 ha, of which only about 15 % is vineyard, roughly a square between the Ombrone, Asso and Orcia rivers. Vineyards face every direction, between 120 and 650 m. The low ground has looser soils; higher up they are denser and stony, from decomposed marl and limestone. The climate is Mediterranean and tends to be dry, with about 700 mm of rain a year, mostly in spring and late autumn; Monte Amiata (1,740 m) shelters the area from storms and hail.', 'src': [BM_TERR]},
    'temp': {'text': '18–20 °C.', 'src': [BM_WINES]},
    'glass': {'text': 'A large, rounded crystal glass that gathers the bouquet.', 'src': [BM_WINES]},
    'decant': {'text': 'Very old bottles should be decanted into a crystal jug to give them air.', 'src': [BM_WINES]},
    'age': {'text': 'Improves for at least 10 years and up to about 30, sometimes more, depending on the vintage. Keep bottles lying down in a cool, dark, quiet cellar at a steady temperature.', 'src': [BM_WINES]},
    'food': {'text': 'Red meat and game, with mushrooms or truffles if you like; meat dishes in sauce; mature cheeses such as aged tomes and Tuscan pecorino. Also good on its own after a meal.', 'src': [BM_WINES]},
    'foods': ['meat', 'cheese'],
    'try': [{'id': 'it-rosso-di-montalcino', 'why': 'The younger red from the same grape and the same commune'}, {'id': 'it-chianti-classico', 'why': 'Tuscany’s other flagship Sangiovese red'}],
    'producers': {'tiers': [], 'note': 'Tiers not given: no official or reliable source that ranks Brunello producers has been checked. The names under “Producers to know” come from the Consorzio, unranked.'},
}

VP = 'Consorzio Tutela Vini Valpolicella'
VP_DOC = S5('https://consorziovalpolicella.it/valpolicella-doc', 'Valpolicella DOC', VP)
VP_RIP = S5('https://consorziovalpolicella.it/valpolicella-ripasso-doc', 'Valpolicella Ripasso DOC', VP)
VP_AMA = S5('https://consorziovalpolicella.it/amarone-della-valpolicella-docg', 'Amarone della Valpolicella DOCG', VP)
VP_VIT = S5('https://consorziovalpolicella.it/vini-di-eccellenza-con-una-qualita-certificata-garantita', 'Vitigni (grape varieties and training)', VP)
VP_TERR = S5('https://consorziovalpolicella.it/il-territorio-della-valpolicella', 'Il territorio della Valpolicella', VP)
VP_SUOLO = S5('https://consorziovalpolicella.it/suolo', 'Suolo (soils)', VP)
VP_CLIMA = S5('https://consorziovalpolicella.it/clima', 'Clima (climate)', VP)
VP_REST = S5('https://consorziovalpolicella.it/il-rito-della-messa-a-riposo-delle-uve-della-valpolicella', 'The resting (drying) of the grapes', VP)

C['it-valpolicella'] = {
    'checked': '2026-12-22',
    'wine': 'Valpolicella', 'colour': 'red', 'grape': 'Corvina, Corvinone, Rondinella',
    'say': [{'text': 'Valpolicella', 'ipa': '/val.po.liˈt͡ʃɛl.la/ (Italian)', 'easy': 'val-poh-lee-CHEL-lah', 'src': [WIKT5('Valpolicella')]},
            {'text': 'Amarone', 'ipa': '/ˌaməˈɹəʊneɪ/ (UK)', 'easy': 'am-uh-ROH-nay', 'src': [WIKT5('Amarone')]}],
    'taste': {'text': 'Valpolicella is a fresh, lively ruby red with cherry, rose and a hint of bitter almond. Amarone is made from grapes dried after the harvest (appassimento) and is deep, full and velvety: dried and red fruit, spice, tobacco and coffee, dry but powerful.', 'src': [VP_DOC, VP_AMA, VP_REST]},
    'style': {'text': 'One set of grapes, four wines: light Valpolicella; Ripasso, refermented on the skins left from Amarone or Recioto for more body and alcohol; dry, powerful Amarone; and sweet Recioto. For Amarone, the drying is called appassimento: hand-picked bunches rest at least 90 days on cane racks (arele) or in crates in airy lofts called fruttai, losing 30–50 % of their weight, and are then fermented slowly in winter.', 'src': [VP_DOC, VP_RIP, VP_AMA, VP_REST]},
    'grapes': {'text': 'Corvina and/or Corvinone 45–95 % and Rondinella 5–30 %. Up to 25 % may be other red grapes: at most 15 % non-aromatic varieties allowed in the province of Verona (10 % each) and the rest native Italian varieties. Molinara, Oseleta, Croatina, Dindarella and Spigamonti are among the minor grapes.', 'src': [DISC5('Valpolicella'), VP_VIT]},
    'levels': {'text': 'Valpolicella: minimum 11 % vol. Superiore: 12 % vol and at least one year of ageing from 1 January after the harvest. Amarone della Valpolicella is a separate DOCG from the same grapes: at least 14 % vol and two years of ageing, or four for Riserva. “Classico” and “Valpantena” name the zone the grapes come from.', 'src': [DISC5('Valpolicella'), DISC5('Amarone della Valpolicella'), VP_TERR]},
    'area': {'text': 'The foothills north of Verona, between Lake Garda and the Lessini mountains: 19 communes over about 300 km², 5 of them in the Classico zone (Sant’Ambrogio, San Pietro in Cariano, Fumane, Marano and Negrar). Valleys run north to south like a fan. Soils range from white marly limestone (Biancone) and pinkish Scaglia Rossa to basalt and river gravels. Climate is mild continental, softened by the lake, with 900–1,100 mm of rain a year. About 61 % of vines are on traditional pergolas and 39 % on Guyot.', 'src': [VP_TERR, VP_SUOLO, VP_CLIMA, VP_VIT]},
    'temp': {'text': 'Valpolicella 12–14 °C, Ripasso 14–16 °C, Amarone 16–18 °C.', 'src': [VP_DOC, VP_RIP, VP_AMA]},
    'glass': RED_GLASS, 'decant': RED_DECANT,
    'age': {'text': 'Young Valpolicella is made to drink fresh. Amarone can keep and develop for decades.', 'src': [VP_DOC, VP_AMA]},
    'food': {'text': 'Valpolicella: starters, light pasta dishes, white meat and fresh summer food. Superiore: red meat and medium-aged cheese. Ripasso: winter pasta dishes, grilled meat, cured meats and medium-aged cheese. Amarone: game, braises and stews, mature cheese, or on its own.', 'src': [VP_DOC, VP_RIP, VP_AMA]},
    'foods': ['meat', 'poultry', 'pork', 'pasta', 'cheese'],
    'try': [{'id': 'it-amarone-della-valpolicella', 'why': 'The powerful dried-grape red from the same grapes and hills'}, {'id': 'it-valpolicella-ripasso', 'why': 'The richer style refermented on Amarone or Recioto skins'}, {'id': 'it-bardolino', 'why': 'Another Corvina-based red, from the shore of Lake Garda'}],
    'producers': {'tiers': [], 'note': 'Tiers not given: no official or reliable source that ranks Valpolicella producers has been checked. The names under “Producers to know” are Consorzio members, unranked.'},
}

# ---- Batch 5, Chunk 2: Italy (2026-12-22) ----
ET = 'Consorzio Etna DOC'
ET_TERR = S5('https://thewinesofetna.com/terroir/', 'Terroir', ET)
ET_WINES = S5('https://thewinesofetna.com/wines/', 'Wines and grapes', ET)
ET_CONS = S5('https://thewinesofetna.com/consortium/', 'The Consortium', ET)
MIX_TEMP5 = {'text': 'General guide by style: sparkling 6–8 °C; whites and rosés 10–12 °C, fuller whites 12–14 °C; reds 16–17 °C.', 'general': True, 'src': [BIVB_TEMP]}

C['it-etna'] = {
    'checked': '2026-12-22',
    'wine': 'Etna', 'colour': 'Red, white, rosé and sparkling', 'grape': 'Nerello Mascalese, Carricante',
    'say': [{'text': 'Etna', 'ipa': '/ˈɛt.na/ (Italian)', 'easy': 'ET-nah', 'src': [WIKT5('Etna')]}],
    'taste': {'text': 'Reds are pale to medium ruby, fine and medium-bodied, with fruit, high acidity, a mineral edge and a firm grip. Whites are straw yellow with greenish lights, scented with citrus flowers and white-fleshed fruit, fresh and mineral with a long finish.', 'src': [ET_WINES]},
    'style': {'text': 'Mountain wines from the slopes of an active volcano. Etna Rosso is built on Nerello Mascalese, Etna Bianco on Carricante; there are also rosés and bottle-fermented sparkling wines, both led by Nerello Mascalese.', 'src': [ET_WINES, DISC5('Etna')]},
    'grapes': {'text': 'Rosso and rosato: Nerello Mascalese at least 80 %, Nerello Cappuccio up to 20 %, other grapes up to 10 %. Bianco: Carricante at least 60 %, Catarratto up to 40 %, others up to 15 %. Bianco Superiore: Carricante at least 80 %. Spumante: Nerello Mascalese at least 80 %.', 'src': [DISC5('Etna'), ET_WINES]},
    'levels': {'text': 'Seven wines: Bianco, Bianco Superiore, Rosso, Rosso Riserva, Rosato, and Spumante in white and rosé. Rosso Riserva ages at least four years, 12 months of them in wood, counted from 1 November of the harvest year. Spumante is refermented in bottle and stays at least 18 months on its lees. Labels may name one of 133 contrade (local vineyard districts).', 'src': [DISC5('Etna'), ET_TERR]},
    'area': {'text': 'Twenty communes in the province of Catania, with just under 1,200 ha of vines on lava, gravel, sand and ash. North slope: the gentlest and home to most producers, cold but sheltered, mostly Nerello Mascalese. East: faces the Ionian Sea, the wettest and windiest, mostly Carricante, up to 900 m. South-east: old extinct cones, sun and sea breeze. South-west: dry, hot winds and strong light, with vines above 1,000 m. Day and night can differ by 20–25 °C. Bush vines on black lava-stone terraces are traditional.', 'src': [ET_TERR, {**S5('https://ec.europa.eu/agriculture/eambrosia/geographical-indications-register/', 'eAmbrosia single document PDO-IT-A0780 (Etna)', 'European Commission, eAmbrosia'), 'accessed': '2026-12-12'}]},
    'oldvines': {'text': 'Some vineyards are over a century old. The volcanic soils kept phylloxera out, so many of these vines still grow on their own roots.', 'src': [ET_TERR]},
    'temp': MIX_TEMP5,
    'glass': {'text': 'General guide by style: a wide-bowled stemmed glass for reds, a narrower one for whites and rosés, and a narrow glass such as a flute for sparkling.', 'general': True, 'src': [BIVB_GLASS]},
    'decant': RED_DECANT,
    'food': {'na': 'Not available: the Consorzio Etna DOC pages on its wines, terroir and work name no food pairings, and neither do the official rules.', 'src': [ET_WINES, ET_TERR]},
    'try': [{'id': 'it-faro', 'why': 'Another Nerello Mascalese red, from around Messina'}],
    'producers': {'tiers': [], 'note': 'Tiers not given: no official or reliable source that ranks Etna producers has been checked. The names under “Producers to know” are Consorzio members, unranked.'},
}

FC = 'Consorzio per la Tutela del Franciacorta'
FC_MAIN = S5('https://franciacorta.wine/en/wine/types-pairings/franciacorta/', 'Franciacorta (type and pairings)', FC)
FC_TYPES = S5('https://franciacorta.wine/en/wine/types-pairings/', 'Types and pairings (sweetness styles)', FC)
FC_SAT = S5('https://franciacorta.wine/en/wine/types-pairings/franciacorta-saten/', 'Franciacorta Satèn', FC)
FC_ROSE = S5('https://franciacorta.wine/en/wine/types-pairings/franciacorta-rose/', 'Franciacorta Rosé', FC)
FC_METHOD = S5('https://franciacorta.wine/en/wine/method/', 'The Franciacorta method', FC)
FC_BERL = S5('https://www.berlucchi.it/en/wines/cuvee-imperiale/cuvee-imperiale-saten/', 'Cuvée Imperiale Satèn (metodo classico)', 'Berlucchi (Franciacorta producer)', 'reliable')
FC_GEO = S5('https://franciacorta.wine/en/wine/geology-climate/', 'Geology and climate', FC)
FC_VINES = S5('https://franciacorta.wine/en/wine/vitigni-modello/', 'Grape varieties and vineyard model', FC)

C['it-franciacorta'] = {
    'checked': '2026-12-22',
    'wine': 'Franciacorta', 'colour': 'sparkling', 'grape': 'Chardonnay, Pinot Noir, Pinot Blanc',
    'say': [{'text': 'Franciacorta', 'na': 'Not available: Wiktionary has an entry for Franciacorta but gives no pronunciation; Wikipedia’s page gives none either.', 'src': [WIKT5('Franciacorta')]}],
    'taste': {'text': 'Traditional-method sparkling wine (metodo classico): the bubbles form in the bottle. They are fine and lasting, with a fresh, tangy palate. Bread crust and yeast, citrus, white-fleshed fruit such as peach, apple and pear, then almond, hazelnut and dried fig. Satèn is rounder and creamy; Rosé adds wild strawberry, raspberry and blackcurrant.', 'src': [FC_MAIN, FC_SAT, FC_ROSE, FC_BERL]},
    'style': {'text': 'Made by the traditional method (metodo classico), which the Consorzio calls the Franciacorta method: a second fermentation in the bottle, ageing on the lees, then turning the bottles (remuage) and disgorging. No other method is allowed. Three types: Franciacorta, Satèn (white grapes only, gentler pressure, always Brut) and Rosé (coloured by Pinot Noir). Each can also be Millesimato (from one vintage) or Riserva.', 'src': [FC_METHOD, FC_BERL, FC_MAIN, FC_SAT, FC_ROSE, DISC5('Franciacorta')]},
    'grapes': {'text': 'Franciacorta: Chardonnay and/or Pinot Noir (Pinot Nero), with Pinot Blanc (Pinot Bianco) up to 50 % and Erbamat up to 10 %. Rosé: at least 35 % Pinot Noir and at most 65 % Chardonnay. Satèn: at least 50 % Chardonnay, the rest Pinot Blanc. Planted: Chardonnay over three quarters of the vineyard, Pinot Noir about 17 %, Pinot Blanc about 3 %. Erbamat is a late-ripening, high-acid local white grape.', 'src': [DISC5('Franciacorta'), FC_VINES, FC_MAIN]},
    'levels': {'text': 'Minimum time on the lees: 18 months for Franciacorta, 24 for Satèn and Rosé, 30 for Millesimato, 60 for Riserva. Sweetness, driest first: Pas Dosé (up to 3 g/L sugar), Extra Brut (up to 6), Brut (under 12), Extra Dry (12–17), Sec or Dry (17–32), Demi-Sec (32–50). Bottle pressure is 5–6 atmospheres, at most 5 for Satèn. The Consorzio gives a current minimum of 4,500 vines/ha; the lower density under Key rules comes from the 2021 EU dataset.', 'src': [FC_METHOD, FC_MAIN, FC_SAT, FC_ROSE, FC_TYPES, FC_VINES, DISC5('Franciacorta')]},
    'area': {'text': 'Hills between the southern end of Lake Iseo, the River Oglio, Brescia and Monte Orfano, in Lombardy: an amphitheatre of moraine left by a glacier from the Camonica valley. Soils are often deep, sandy and silty, stony, low in clay and very free-draining. The lake cools the humid summers and softens the winters; 500–600 mm of rain falls from April to October, about two thirds of the year’s total.', 'src': [FC_GEO]},
    'temp': {'text': 'General guide for sparkling wine: 6–8 °C.', 'general': True, 'src': [BIVB_TEMP]},
    'glass': {'text': 'General guide for sparkling wine: a narrow glass such as a flute, which keeps the bubbles and aromas longer.', 'general': True, 'src': [BIVB_GLASS]},
    'decant': NA('Not available: the Consorzio pages read give no decanting advice.'),
    'food': {'text': 'Driest styles (Pas Dosé, Extra Brut): raw or fried fish, lake fish, meat and mature cheese. Brut: cold cuts, fish pasta and risotto, medium-aged cheese. Satèn: seafood starters, delicate vegetable risotto, sushi, roast chicken. Rosé: cured meats, tomato dishes and pizza. Demi-Sec: cakes and fruit tarts.', 'src': [FC_MAIN, FC_SAT, FC_ROSE]},
    'foods': ['seafood', 'poultry', 'pork', 'pasta', 'cheese'],
    'try': [{'id': 'fr-champagne', 'why': 'Also bottle-fermented, with Chardonnay and Pinot Noir'}, {'id': 'it-trento', 'why': 'Italian sparkling wine from Chardonnay, Pinot Blanc, Pinot Noir and Meunier'}, {'id': 'it-alta-langa', 'why': 'Piedmont’s sparkling wine from Pinot Noir and Chardonnay'}],
    'producers': {'tiers': [], 'note': 'Tiers not given: no official or reliable source that ranks Franciacorta producers has been checked. The names under “Producers to know” come from the Consorzio, unranked.'},
}

SV = 'Consorzio Tutela Vini Soave'
SV_UVE = S5('https://www.ilsoave.com/le-uve/', 'Le uve (the grapes)', SV)
SV_SUOLI = S5('https://www.ilsoave.com/il-terreno/', 'I suoli (the soils)', SV)
SV_STORIA = S5('https://www.ilsoave.com/la-storia/', 'La storia (history)', SV)
SV_DEG = S5('https://www.ilsoave.com/degusta/', 'Degusta (tasting and food)', SV)

C['it-soave'] = {
    'checked': '2026-12-22',
    'wine': 'Soave', 'colour': 'white', 'grape': 'Garganega',
    'say': [{'text': 'Soave', 'ipa': '/soˈa.ve/ (Italian)', 'easy': 'soh-AH-veh', 'src': [WIKT5('Soave')]}],
    'taste': {'text': 'Dry, medium-bodied white with medium acidity. Young wines are fresh and floral, with orchard fruit, citrus and a touch of tropical fruit, and a slightly bitter almond finish. Time on the lees adds depth and structure.', 'src': [SV_DEG, DISC5('Soave')]},
    'style': {'text': 'Soil shapes the style: limestone gives slender, elegant wines with white flowers and sweet herbs; volcanic basalt gives bolder, more complex and mineral ones. Soave Classico comes from the historic hills. With age, a good one can remind you of Chablis or Riesling, says the Consorzio.', 'src': [SV_DEG, SV_SUOLI]},
    'grapes': {'text': 'At least 70 % Garganega; up to 30 % Trebbiano di Soave and Chardonnay, within which up to 5 % may be other non-aromatic white grapes of the province of Verona.', 'src': [DISC5('Soave'), SV_UVE]},
    'levels': {'text': 'Soave: minimum 10.5 % vol, sold after 1 December of the harvest year. Soave Classico and Soave Colli Scaligeri: 11 % vol, sold after 1 February of the next year. Spumante: 11 % vol. “Riserva” is not allowed for Soave DOC. Soave Superiore and Recioto di Soave are separate DOCGs. Named vineyard areas (Additional Geographic Units) joined the rules in 2019.', 'src': [DISC5('Soave'), SV_STORIA]},
    'area': {'text': 'About 6,500 ha and some 3,000 growers and producers in the province of Verona. Eastern hills: volcanic, on basalt, 50–500 m, for fresh wines with high acidity. Western hills: shallow limestone soils, often under 50 cm deep, for elegant wines with ripe fruit, flowers and citrus. Plain: volcanic clay around Monteforte and fine river deposits around Soave and Colognola.', 'src': [SV_UVE, SV_SUOLI]},
    'temp': WHITE_TEMP, 'glass': WHITE_GLASS,
    'decant': NA('Not available: the Consorzio pages read give no decanting advice for Soave.'),
    'age': {'text': 'Young Soave is fresh and ready to drink. The best hillside Garganega, grown with controlled yields, gives complex wines that can age for many years.', 'src': [SV_UVE, SV_DEG]},
    'food': {'text': 'Fish, plain or grilled, vegetable dishes and chicken, especially with wines aged on the lees. Young, lighter Soave works well as an aperitif.', 'src': [SV_DEG]},
    'foods': ['seafood', 'poultry', 'veg'],
    'try': [{'id': 'it-soave-superiore', 'why': 'The DOCG version from the same grapes'}, {'id': 'it-gambellara', 'why': 'The neighbouring Garganega white'}, {'id': 'it-lugana', 'why': 'White from Trebbiano di Soave, here called Turbiana'}],
    'producers': {'tiers': [], 'note': 'Tiers not given: no official or reliable source that ranks Soave producers has been checked. The names under “Producers to know” come from the Consorzio, unranked.'},
}

# ---------------------------------------------------------------- Batch 6 (France, 22 Dec 2026)
WP6 = lambda page, name: S5(f'https://en.wikipedia.org/wiki/{page}', f'{name} (pronunciation)', 'Wikipedia (CC BY-SA 4.0)', 'reliable')
BIVC = 'Bureau Interprofessionnel des Vins du Centre-Loire (BIVC)'
SA_MAIN = S5('https://www.vins-centre-loire.com/en/les-vins-de-sancerre/', 'Sancerre wines', BIVC)
SA_FOOD = S5('https://www.vins-centre-loire.com/en/accords-mets-et-vins/', 'Food and wine pairings', BIVC)

C['fr-sancerre'] = {
    'checked': '2026-12-22',
    'wine': 'Sancerre', 'colour': 'white, with some red and rosé', 'grape': 'Sauvignon Blanc, Pinot Noir',
    'say': [{'text': 'Sancerre', 'ipa': '[sɑ̃sɛʁ] (French)', 'easy': 'sahn-SAIR', 'src': [WP6('Sancerre', 'Sancerre')]}],
    'taste': {'text': 'Whites are dry, lively and fruity, with citrus and minerality and a round, rich feel. Reds taste of cherry and morello cherry, firm and full with a long finish. Rosés are fruity and fresh.', 'src': [SA_MAIN]},
    'style': {'text': 'White from Sauvignon Blanc, red and rosé from Pinot Noir. Soil shapes the wine: caillottes (pebbly limestone) give elegant wines with white flowers, or red fruit for the reds; terres blanches (marl) give powerful ones; silex (flint) brings white and yellow flowers.', 'src': [CDC6(1403, 'Sancerre')]},
    'grapes': {'text': 'White: 100 % Sauvignon Blanc. Red and rosé: 100 % Pinot Noir.', 'src': [CDC6(1403, 'Sancerre')]},
    'area': {'text': '3,053 ha in 14 villages on the left bank of the Loire, with about 300 growers and 163,500 hl a year (five-year average). Vines grow on often steep slopes at 180–350 m. White soils (terres blanches) lie on the western hills and flinty clay in the east.', 'src': [SA_MAIN, CDC6(1403, 'Sancerre')]},
    'temp': {'text': '8–12 °C, the wine body’s guide for Centre-Loire wines.', 'src': [SA_FOOD]},
    'glass': WHITE_GLASS,
    'decant': NA('Not available: the wine body’s pages read give no decanting advice for Sancerre.'),
    'age': {'text': 'Good young; some vintages keep well.', 'src': [CDC6(1403, 'Sancerre')]},
    'food': {'text': 'White: fish, seafood and cheese; for example scallops, or roast asparagus with smoked haddock and grapefruit. Rosé: barbecues and dishes from around the world. Red: red meat, pizza and savoury tarts.', 'src': [SA_FOOD]},
    'foods': ['seafood', 'cheese', 'meat', 'pasta'],
    'try': [{'id': 'fr-menetou-salon', 'why': 'The neighbouring area, also Sauvignon Blanc and Pinot Noir'}, {'id': 'fr-pouilly-fume', 'why': 'Sauvignon Blanc from the other bank of the Loire'}, {'id': 'nz-marlborough', 'why': 'Sauvignon Blanc from the southern hemisphere'}],
    'producers': {'tiers': [], 'note': 'Tiers not given: no official or reliable source that ranks Sancerre producers has been checked. The names under “Producers to know” come from the BIVC, unranked.'},
}

CIVA = 'Conseil Interprofessionnel des Vins d’Alsace (CIVA)'
AL = 'https://www.vinsalsace.com/en/tastes-and-colours/'
AL_AOC = S5(AL + 'aoc/', 'The appellations', CIVA)
AL_BRO = S5('https://www.vinsalsace.com/assets/files/pro-formateurs/6941/d8-gb-2020_bat.pdf', 'Alsace wines (brochure, 2020)', CIVA)
AL_FOOD = S5('https://www.vinsalsace.com/assets/files/pro-formateurs/6935/accord_mets-vins_alsace__c10_gb.pdf', 'Alsace wines with food (chart, 2019)', CIVA)
AL_TER = S5('https://www.vinsalsace.com/en/terroirs/terroir-genius/', 'Terroir genius', CIVA)

C['fr-alsace'] = {
    'checked': '2026-12-22',
    'wine': 'Alsace', 'colour': 'white, with some red, rosé and sweet', 'grape': 'Riesling, Pinot Gris, Gewürztraminer',
    'say': [{'text': 'Alsace', 'ipa': '/ælˈsæs/', 'easy': 'al-SASS', 'src': [WP6('Alsace', 'Alsace')]}],
    'taste': {'text': 'Most wines carry the name of their grape. Riesling is dry and fine, with citrus, flowers and minerals. Pinot Gris is full and smoky, with dried fruit. Gewürztraminer is rich and very aromatic. Muscat tastes of fresh grapes and is dry here. Pinot Noir gives cherry and raspberry.', 'src': [AL_BRO]},
    'style': {'text': 'Fresh, aromatic wines with a clear acidity, sometimes with a light prickle. From dry and light (Sylvaner, Pinot Blanc, Riesling) to full and rounded (Pinot Gris, Gewürztraminer). Blends are sold as Edelzwicker. Sweet wines come from late-picked grapes (Vendanges Tardives) or noble rot (Sélection de Grains Nobles).', 'src': [CDC6(3120, 'Alsace'), AL_BRO]},
    'grapes': {'text': 'Whites may use Auxerrois, Chasselas, Gewürztraminer, Muscat (Blanc and Rose à Petits Grains, Ottonel), Pinot Blanc, Pinot Gris, Pinot Noir, Riesling and Sylvaner; a wine named after a grape is made only from it. Reds and rosés are 100 % Pinot Noir. Savagnin Rose is allowed only for Klevener de Heiligenstein.', 'src': [CDC6(3120, 'Alsace')]},
    'levels': {'text': 'AOC Alsace makes over 70 % of the region’s wine. Since 2011 a label may add a commune or a named site (lieu-dit), with stricter rules. The 51 Alsace Grands Crus, close to 5 % of production, and sparkling Crémant d’Alsace, about a quarter, are separate appellations. Vendanges Tardives and Sélection de Grains Nobles are aged at least 18 months.', 'src': [AL_AOC, CDC6(3120, 'Alsace')]},
    'area': {'text': 'About 15,500 ha in a strip 120 km long at the foot of the Vosges, with vines mostly at 200–400 m. Sheltered by the mountains, it gets only 500–650 mm of rain a year. Faults have left a mosaic of soils: granite, shale, volcanic rock, sandstone, limestone and marl.', 'src': [AL_TER, CDC6(3120, 'Alsace')]},
    'temp': {'text': '8–10 °C for Alsace whites; the wine body suggests room temperature for red Pinot Noir.', 'src': [AL_BRO, AL_FOOD]},
    'glass': {'text': 'A long-stemmed tulip glass, not filled to the brim.', 'src': [AL_BRO]},
    'decant': NA('Not available: the CIVA pages read give no decanting advice. Small tartrate crystals in the bottle are a natural deposit.'),
    'age': {'text': 'Six months to five years is usually enough. The best vintages, Vendanges Tardives and Sélection de Grains Nobles gain from more time.', 'src': [AL_BRO]},
    'food': {'text': 'Riesling: fish, shellfish, sushi, poultry, goat’s cheese and sauerkraut. Pinot Gris: foie gras, game, creamy dishes and Comté. Gewürztraminer: spicy or sweet-and-sour food and strong cheese such as Munster. Muscat: asparagus, or as an aperitif. Sylvaner: salads, oysters and raclette. Pinot Blanc: omelettes and quiche.', 'src': [AL_FOOD, AL_BRO]},
    'foods': ['seafood', 'poultry', 'meat', 'pork', 'veg', 'cheese'],
    'try': [{'id': 'de-pfalz', 'why': 'Riesling country just across the German border'}, {'id': 'de-mosel', 'why': 'Riesling from steep slate slopes'}, {'id': 'fr-cremant-d-alsace', 'why': 'The region’s sparkling wine'}],
    'producers': {'tiers': [], 'note': 'Tiers not given: no official or reliable source that ranks Alsace producers has been checked. The name under “Producers to know” comes from the CIVA, unranked.'},
}

SE_BODY = 'Conseil des Vins de Saint-Émilion'
SEU = 'https://vins-saint-emilion.com/en/'
SE_CDC = S5('https://info.agriculture.gouv.fr/boagri/document_administratif-2208c553-2ecb-4616-8577-5b7408762f09/telechargement', 'Cahier des charges: Saint-Émilion (arrêté of 27 July 2023)', 'INAO / Ministère de l’Agriculture (Bulletin officiel)')
SE_TWO = S5(SEU + 'welcome-in-the-vineyard/saint-emilion-and-grand-cru/', 'Saint-Émilion and Saint-Émilion Grand Cru', SE_BODY)
SE_CLA = S5(SEU + 'welcome-in-the-vineyard/saint-emilion-wine-classification/', 'Saint-Émilion wine classification', SE_BODY)
CIVB6 = 'Conseil Interprofessionnel du Vin de Bordeaux (bordeaux.com)'
CB_SE = S5('https://www.bordeaux.com/en/designations/saint-emilion-pomerol-fronsac/saint-emilion/', 'Saint-Émilion', CIVB6)
CB_POM = S5('https://www.bordeaux.com/en/designations/saint-emilion-pomerol-fronsac/pomerol/', 'Pomerol', CIVB6)

C['fr-saint-emilion'] = {
    'checked': '2026-12-22',
    'wine': 'Saint-Émilion', 'colour': 'red', 'grape': 'Merlot, Cabernet Franc, Cabernet Sauvignon',
    'say': [{'text': 'Saint-Émilion', 'ipa': '[sɛ̃t‿emiljɔ̃] (French)', 'easy': 'san-tay-mee-LYOHN', 'src': [WP6('Saint-%C3%89milion', 'Saint-Émilion')]}],
    'taste': {'text': 'Round, smooth and fresh red with red and black fruit: wild strawberry and redcurrant, with sweet spice and vanilla, sometimes leather or smoke. The tannins are silky.', 'src': [CB_SE, SE_CDC]},
    'style': {'text': 'Supple blends led by Merlot. Cabernet Franc adds fine, lightly spicy aromas, freshness and firmer tannins; the less common Cabernet Sauvignon adds spice and staying power.', 'src': [SE_CDC]},
    'grapes': {'text': 'Main grapes: Cabernet Franc, Cabernet Sauvignon, Carmenère, Malbec (Cot) and Merlot, with Merlot by far the most used and Cabernet Franc on almost a third of the vines. Petit Verdot may be at most 10 % of the blend.', 'src': [SE_CDC, CB_SE]},
    'levels': {'text': 'Saint-Émilion and Saint-Émilion Grand Cru are two appellations on the same land. Grand Cru has a lower yield limit (46 against 53 hl/ha) and longer ageing. The terms Grand Cru Classé and Premier Grand Cru Classé belong to Grand Cru: the 2022 classification lists 85 estates.', 'src': [SE_TWO, SE_CLA, SE_CDC, CDC6(5903, 'Saint-Émilion Grand Cru')]},
    'area': {'text': 'About 5,450 ha for the two appellations together, with 700 growers. Limestone plateau and slopes, with gravel in the north-west and sand and gravel by the Dordogne. The climate is mild and oceanic.', 'src': [SE_TWO, SE_CDC]},
    'temp': {'text': '18 °C, and never above 20 °C.', 'src': [S5(SEU + 'a-taste-of-saint-emilion/serving-wine/', 'Serving wine', SE_BODY)]},
    'glass': {'text': 'A tulip glass of 25–30 cl.', 'src': [S5(SEU + 'a-taste-of-saint-emilion/serving-wine/', 'Serving wine', SE_BODY)]},
    'decant': {'text': 'Open a young, powerful wine at least an hour ahead, or 3–4 hours if very tannic; pour young wines into a wide carafe. Decant an old wine only just before serving, in a narrow one.', 'src': [S5(SEU + 'a-taste-of-saint-emilion/serving-wine/', 'Serving wine', SE_BODY)]},
    'age': {'text': 'Good vintages keep 10, 15, 20 years or more.', 'src': [S5(SEU + 'a-taste-of-saint-emilion/keeping-wine/', 'Keeping wine', SE_BODY)]},
    'food': {'text': 'Beef Wellington, duck breast with green pepper sauce, guinea fowl with apple and chestnuts, a Mediterranean vegetable tart, or salmon.', 'src': [S5(SEU + 'a-taste-of-saint-emilion/food-and-wine-matches/', 'Food and wine matches', SE_BODY)]},
    'foods': ['meat', 'poultry', 'veg', 'seafood'],
    'try': [{'id': 'fr-saint-emilion-grand-cru', 'why': 'The same land with stricter rules, including the classified growths'}, {'id': 'fr-pomerol', 'why': 'The neighbour, also led by Merlot'}, {'id': 'fr-pauillac', 'why': 'Bordeaux’s left bank, led by Cabernet Sauvignon'}],
    'producers': {'tiers': [], 'note': 'Tiers not given: the official classification covers Saint-Émilion Grand Cru, not plain Saint-Émilion. The names under “Producers to know” are unranked.'},
}

C['fr-pomerol'] = {
    'checked': '2026-12-22',
    'wine': 'Pomerol', 'colour': 'red', 'grape': 'Merlot, Cabernet Franc, Cabernet Sauvignon',
    'say': [{'text': 'Pomerol', 'ipa': '[pɔmʁɔl] (French)', 'easy': 'pom-ROHL', 'src': [WP6('Pomerol', 'Pomerol')]}],
    'taste': {'text': 'Velvety and deep, with elegance and a long finish. Truffle, violet petals and red berries on the nose.', 'src': [CB_POM]},
    'style': {'text': 'Rich, smooth reds led by Merlot, often aged 12–18 months in oak barrels, which adds to their complex aromas.', 'src': [CB_POM]},
    'grapes': {'text': 'Vineyard: 80 % Merlot, 15 % Cabernet Franc, 5 % Cabernet Sauvignon. Malbec (Cot) and Petit Verdot are also allowed.', 'src': [CB_POM, CDC6(3329, 'Pomerol')]},
    'levels': {'text': 'Pomerol has no official classification of its estates. The wine is aged until at least 1 November of the year after the harvest, and goes on sale from 15 November.', 'src': [CB_POM, CDC6(3329, 'Pomerol')]},
    'area': {'text': 'A small area of 813 ha with 138 growers, only 0.7 % of the Bordeaux vineyard. Gravel mixed with clay or sand lies over a subsoil with iron-rich “crasse de fer”. The climate is mild and oceanic, with warm summers and autumns.', 'src': [CB_POM, CDC6(3329, 'Pomerol')]},
    'temp': RED_TEMP,
    'glass': RED_GLASS,
    'decant': RED_DECANT,
    'age': {'text': 'At its best after 5–10 years in the cellar.', 'src': [CB_POM]},
    'food': {'text': 'Meats, game and fresh cheeses.', 'src': [CB_POM]},
    'foods': ['meat', 'cheese'],
    'try': [{'id': 'fr-lalande-de-pomerol', 'why': 'Just across the Barbanne stream, also led by Merlot'}, {'id': 'fr-saint-emilion', 'why': 'The larger neighbour, also led by Merlot'}, {'id': 'fr-fronsac', 'why': 'Nearby hills west of Libourne, also led by Merlot'}],
    'producers': {'tiers': [], 'note': 'Tiers not given: Pomerol has never had an official classification. The names under “Producers to know” are unranked.'},
}

CP = 'ODG Châteauneuf-du-Pape (Syndicat des Vignerons)'
CPU = 'https://www.chateauneuf.com/appellation-chateauneuf-du-pape/'
CP_RED = S5(CPU + 'chateauneuf-du-pape-vin/chateauneuf-du-pape-vin-rouge/', 'Les rouges', CP)
CP_WHITE = S5(CPU + 'chateauneuf-du-pape-vin/chateauneuf-du-pape-blanc/', 'Les blancs', CP)
CP_TERR = S5(CPU + 'terroir-carte-du-vignoble/', 'Le terroir', CP)
CP_CDC = CDC6(3028, 'Châteauneuf-du-Pape')

C['fr-chateauneuf-du-pape'] = {
    'checked': '2026-12-22',
    'wine': 'Châteauneuf-du-Pape', 'colour': 'red, with some white', 'grape': 'Grenache, Syrah, Mourvèdre',
    'say': [{'text': 'Châteauneuf-du-Pape', 'ipa': '[ʃɑtonœf dy pap] (French)', 'easy': 'shah-toh-NUF doo PAP', 'src': [WP6('Ch%C3%A2teauneuf-du-Pape_AOC', 'Châteauneuf-du-Pape AOC')]}],
    'taste': {'text': 'Red: powerful and complex, with ripe fruit, blackcurrant, blackberry, spice, liquorice, prune and leather. White: white fruit and flowers such as honeysuckle, turning to honey and toast with age; fresh, long and smooth.', 'src': [CP_RED, CP_WHITE]},
    'style': {'text': 'Generous, structured reds, about 95 % of the wine, and full, expressive whites. The soil matters: rounded pebbles give round, structured reds, sand gives finer ones with silky tannins, and limestone suits the whites.', 'src': [CP_CDC, CP_TERR]},
    'grapes': {'text': 'Eighteen varieties are allowed, often planted together, and Grenache dominates. Whites are mostly Grenache Blanc, Clairette and Roussanne. No shares are set.', 'src': [CP_CDC]},
    'area': {'text': 'About 3,200 ha in five communes between Avignon and Orange, with some 320 growers. Hot, dry and windy: under 650 mm of rain and about 2,800 hours of sun a year. The famous rounded stones store the day’s heat and release it at night.', 'src': [CP_CDC, CP_TERR]},
    'temp': {'text': 'Red: about 15 °C when young, 17 °C for older vintages. White: 11–12 °C when young, 13–14 °C for old vintages.', 'src': [CP_RED, CP_WHITE]},
    'glass': RED_GLASS,
    'decant': RED_DECANT,
    'age': {'text': 'Reds can be enjoyed from two years and live for decades. Whites are lovely at 2–3 years, and also have great ageing potential.', 'src': [CP_RED, CP_WHITE]},
    'food': {'text': 'Red: red meat, lamb, game and spicy Asian dishes. Young white: fine fish, shellfish, white meat and foie gras. Mature white: fattened chicken, ceps, truffles, and old Comté, Beaufort or Roquefort.', 'src': [CP_RED, CP_WHITE]},
    'foods': ['meat', 'poultry', 'seafood', 'cheese'],
    'try': [{'id': 'fr-gigondas', 'why': 'A neighbouring Grenache-based Rhône cru'}, {'id': 'fr-vacqueyras', 'why': 'Another southern Rhône cru led by Grenache'}, {'id': 'fr-lirac', 'why': 'Across the Rhône, with similar grapes'}],
    'producers': {'tiers': [], 'note': 'Tiers not given: Châteauneuf-du-Pape has no official classification of its estates. The names under “Producers to know” are unranked.'},
}

IBJ6 = 'Inter Beaujolais (beaujolais.com)'
BJ_AOC = S5('https://www.beaujolais.com/en/appellation/beaujolais/', 'Beaujolais', IBJ6)
BJ_VIL = S5('https://www.beaujolais.com/en/appellation/beaujolais-villages/', 'Beaujolais Villages', IBJ6)
BJ_SERVE = S5('https://www.beaujolais.com/en/taste/tasting-advice/serving-temperatures/', 'Serving temperatures', IBJ6)
BO6 = lambda uid, title: S5(f'https://info.agriculture.gouv.fr/boagri/document_administratif-{uid}/telechargement', f'Cahier des charges: {title}', 'INAO / Ministère de l’Agriculture (Bulletin officiel)')
BJ_CDC6 = BO6('fc518a15-dce5-4d62-b5f6-18cdbc38c8f2', 'Beaujolais (arrêté of 2 September 2022)')

C['fr-beaujolais'] = {
    'checked': '2026-12-22',
    'wine': 'Beaujolais', 'colour': 'red, with a little white and rosé', 'grape': 'Gamay, Chardonnay (white)',
    'say': [{'text': 'Beaujolais', 'ipa': '/ˌboʊʒəˈleɪ/; French [boʒɔlɛ]', 'easy': 'boh-zhuh-LAY', 'src': [WP6('Beaujolais', 'Beaujolais')]}],
    'taste': {'text': 'Red: light in colour, fresh and round, with red fruit, flowers and delicate tannins. White: peach and apricot, sometimes vanilla.', 'src': [BJ_AOC, BJ_CDC6]},
    'style': {'text': 'Easy, fruity reds to drink young, about 90 % of the wine. Growers ferment whole bunches in a local way (semi-carbonic maceration) that keeps the fruit. Beaujolais Nouveau is the new wine, sold from the third Thursday of November.', 'src': [BJ_AOC, BJ_CDC6]},
    'grapes': {'text': 'Red and rosé: Gamay. Other permitted grapes only grow as odd vines mixed in the plot, at most 15 %. White: Chardonnay only.', 'src': [BJ_CDC6]},
    'levels': {'text': 'Beaujolais Villages comes from 38 communes in the hillier north; it is fuller and keeps a few years. The ten crus, such as Morgon and Fleurie, are separate appellations.', 'src': [BJ_VIL, BJ_CDC6]},
    'area': {'text': 'Between Mâcon and Lyon, 55 km from north to south, at 180–550 m. Granite and schist lie in the north, limestone and clay in the south. In 2018 plain Beaujolais covered about 4,500 ha, and Villages about 3,700 ha.', 'src': [BJ_CDC6]},
    'temp': {'text': 'Red: 13–14 °C, and about 12 °C for Beaujolais Nouveau. White: 8–10 °C. Rosé: 5–8 °C.', 'src': [BJ_SERVE]},
    'glass': RED_GLASS,
    'decant': NA('Not available: no checked source advises decanting Beaujolais.'),
    'age': {'text': 'Best enjoyed young. Beaujolais Villages can keep for a few years.', 'src': [BJ_CDC6, BJ_VIL]},
    'food': {'text': 'Red: chicken fricassee, andouillette sausage, poultry terrine or braised veal. White: tuna salad, stuffed chicken, or cod in cream. Rosé: courgette flan or octopus salad.', 'src': [BJ_AOC]},
    'foods': ['poultry', 'pork', 'seafood', 'veg'],
    'try': [{'id': 'fr-beaujolais-villages', 'why': 'Fuller Gamay from the northern communes'}, {'id': 'fr-morgon', 'why': 'A Beaujolais cru, also Gamay, that can age'}, {'id': 'fr-fleurie', 'why': 'Another Beaujolais cru made from Gamay'}],
    'producers': {'tiers': [], 'note': 'Tiers not given: Beaujolais has no official classification of its estates. Any names under “Producers to know” are unranked.'},
}

CR6 = 'Syndicat Général des Vignerons des Côtes du Rhône (cotesdurhone.com)'
CRU6 = 'https://www.cotesdurhone.com/en/'
CR_CDC6 = S5('https://syndicat-cotesdurhone.com//upload/article/file/cdccotesdurhone1-6b117ab866f2a.pdf', 'Cahier des charges: Côtes du Rhône (arrêté of 27 November 2026)', 'INAO / Ministère de l’Agriculture (Bulletin officiel), copy at the Syndicat des Côtes du Rhône')
CR_IR6 = S5('https://www.vins-rhone.com/en/aoc-cotes-du-rhone', 'AOC Côtes du Rhône', 'Inter Rhône (vins-rhone.com)')
CR_TEMP = S5(CRU6 + 'tasting/taste-wines-chilled', 'Serving temperatures', CR6)
CR_TERR = S5(CRU6 + 'appellations/terroir-and-grape-varieties', 'Terroir and grape varieties', CR6)
CR_CHK = S5(CRU6 + 'which-wine-bresse-chicken-revelation-white-cotes-du-rhone-wines', 'Which wine with Bresse chicken', CR6)
CR_RAC = S5(CRU6 + 'tasting/which-wine-pair-raclette-cotes-du-rhone-wines-will-melt-your-heart', 'Which wine with raclette', CR6)
CR_SAL = S5(CRU6 + 'which-wine-accompany-smoked-salmon-cotes-du-rhone-guide', 'Which wine with smoked salmon', CR6)

C['fr-cotes-du-rhone'] = {
    'checked': '2026-12-22',
    'wine': 'Côtes du Rhône', 'colour': 'red, with some white and rosé', 'grape': 'Grenache, Syrah, Mourvèdre',
    'say': [{'text': 'Côtes du Rhône', 'ipa': '[kot dy ʁon] (French)', 'easy': 'koht doo ROHN', 'src': [WP6('C%C3%B4tes_du_Rh%C3%B4ne_AOC', 'Côtes du Rhône AOC')]}],
    'taste': {'text': 'Red: fresh and fruity, or fruity and spicy with more structure. White: lively citrus and white flowers, or rounder with yellow and exotic fruit. Rosé: fresh, fruity, floral and lightly spicy.', 'src': [CR_CDC6]},
    'style': {'text': 'Mostly red blends led by Grenache. The soil shapes them: sand gives light, fruity wine, limestone elegant wine, and pebbles smooth, ripe, spicy wine.', 'src': [CR_CDC6, CR_TERR]},
    'grapes': {'text': 'Red: Grenache, Syrah and Mourvèdre make up at least 60 %; south of Montélimar, wines are blends that always include Grenache. White: Bourboulenc, Clairette, Grenache Blanc, Marsanne, Roussanne and Viognier.', 'src': [CR_CDC6]},
    'area': {'text': 'Along the Rhône from Vienne to Avignon, on both banks: about 30,000 ha in 176 communes. The south is hot and dry, the north milder. The Mistral wind blows 120 days a year and keeps the sky clear.', 'src': [CR_CDC6, CR_IR6]},
    'temp': {'text': 'Red: 14–17 °C. White and rosé: 10–13 °C.', 'src': [CR_TEMP]},
    'glass': RED_GLASS,
    'decant': RED_DECANT,
    'age': NA('Not available: no checked source gives a keeping time for plain Côtes du Rhône.'),
    'food': {'text': 'Fruity reds: raclette and cold meats. Whites: roast chicken, raclette, smoked salmon or foie gras.', 'src': [CR_RAC, CR_CHK, CR_SAL]},
    'foods': ['poultry', 'pork', 'seafood', 'cheese'],
    'try': [{'id': 'fr-cotes-du-rhone-villages', 'why': 'The next step up, with stricter rules'}, {'id': 'fr-vacqueyras', 'why': 'A southern Rhône cru led by Grenache'}, {'id': 'fr-chateauneuf-du-pape', 'why': 'The famous southern cru, also led by Grenache'}],
    'producers': {'tiers': [], 'note': 'Tiers not given: Côtes du Rhône has no official classification of its estates. Any names under “Producers to know” are unranked.'},
}

FVN6 = 'Fédération des Vins de Nantes (muscadet.fr)'
IL6 = 'InterLoire (vinsdeloire.fr)'
MU_CDC6 = BO6('e435f8dc-85b9-4172-ac00-637750581682', 'Muscadet (arrêté of 26 November 2025)')
MU_SM6 = BO6('55d03fa0-d4a5-4687-81e0-55c6353e73e2', 'Muscadet Sèvre et Maine (arrêté of 26 November 2025)')
MU_FOOD = S5('https://www.muscadet.fr/a-table/inspirations/', 'À table: inspirations', FVN6)
MU_TEMP = S5('https://www.vinsdeloire.fr/en/loire-valley-wine-styles/dry-white-wine-fresh-elegant', 'Dry white wine, fresh and elegant', IL6)
MU_IL = S5('https://www.vinsdeloire.fr/en/loire-wines/muscadet', 'Muscadet', IL6)

C['fr-muscadet'] = {
    'checked': '2026-12-22',
    'wine': 'Muscadet', 'colour': 'white', 'grape': 'Melon de Bourgogne',
    'say': [{'text': 'Muscadet', 'ipa': '/ˌmʌskəˈdeɪ/; French [myskadɛ]', 'easy': 'mus-kuh-DAY', 'src': [WP6('Muscadet', 'Muscadet')]}],
    'taste': {'text': 'Light, dry and very fresh, with delicate white fruit and flowers and a gentle touch of bitterness.', 'src': [MU_CDC6, MU_IL]},
    'style': {'text': 'Fruity white for drinking young. It is taken off its lees (the spent yeast) early, to keep it bright and simple.', 'src': [MU_CDC6, MU_FOOD]},
    'grapes': {'text': 'Melon de Bourgogne. Growers may also have up to 10 % Chardonnay in the vineyard.', 'src': [MU_CDC6]},
    'levels': {'text': 'Plain Muscadet is the regional wine. Muscadet Sèvre et Maine, Coteaux de la Loire and Côtes de Grandlieu come from smaller areas and may be labelled “sur lie”: aged on their lees until at least 1 March, which makes them richer.', 'src': [MU_CDC6, MU_SM6, MU_FOOD]},
    'area': {'text': 'Slopes south and east of Nantes, near the Atlantic: a little over 6,300 ha with about 440 growers in 2023. Winters are very mild, summers cool, and the soils stony and quick to drain.', 'src': [MU_CDC6]},
    'temp': {'text': '10–12 °C.', 'src': [MU_TEMP]},
    'glass': WHITE_GLASS,
    'decant': NA('Not available: no checked source advises decanting Muscadet.'),
    'age': {'text': 'Made to be enjoyed young, while it is fresh and fruity.', 'src': [MU_FOOD]},
    'food': {'text': 'An easy aperitif, simple starters and everyday dishes. Muscadet wines also suit seafood and fish: mussels, fish and chips, or prawns with avocado and grapefruit.', 'src': [MU_FOOD]},
    'foods': ['seafood'],
    'try': [{'id': 'fr-muscadet-sevre-et-maine', 'why': 'The same grape from a smaller area, often aged on its lees'}, {'id': 'fr-muscadet-cotes-de-grandlieu', 'why': 'The same grape, grown around the lake of Grandlieu'}, {'id': 'fr-gros-plant-du-pays-nantais', 'why': 'The other fresh, dry white of Nantes, very good with raw shellfish'}],
    'producers': {'tiers': [], 'note': 'Tiers not given: Muscadet has no official classification of its estates. Any names under “Producers to know” are unranked.'},
}

# ---------------------------------------------------------------- Batch 7 (22 Dec 2026): Germany and Austria; Muscadet Sèvre et Maine food
C['fr-muscadet-sevre-et-maine'] = {
    'checked': '2026-12-22',
    'wine': 'Muscadet Sèvre et Maine', 'colour': 'white', 'grape': 'Melon de Bourgogne',
    'say': [{'text': 'Muscadet', 'ipa': '/ˌmʌskəˈdeɪ/; French [myskadɛ]', 'easy': 'mus-kuh-DAY', 'src': [WP6('Muscadet', 'Muscadet')]}],
    'taste': {'text': 'Dry and still, balanced between roundness and freshness, with mostly fruity or floral aromas. Wines labelled “sur lie” (aged on their lees, the spent yeast) are rounder and can have a slight prickle.', 'src': [MU_SM6]},
    'style': {'text': 'Dry white, aged on its lees until at least 1 March after the harvest. Wines from seven named areas, such as Clisson, Gorges and Le Pallet, are aged much longer and can keep well.', 'src': [MU_SM6]},
    'grapes': {'text': 'Melon de Bourgogne only.', 'src': [MU_SM6]},
    'area': {'text': 'Slopes along the Sèvre and the Maine, south-east of Nantes: some 6,000 ha with about 390 growers in 2023. Mild winters, cool summers near the Atlantic, and mostly stony soils that drain well.', 'src': [MU_SM6]},
    'temp': {'text': '10–12 °C.', 'src': [MU_TEMP]},
    'glass': WHITE_GLASS,
    'decant': NA('Not available: no checked source advises decanting Muscadet.'),
    'age': {'text': 'Wines from the seven named areas can keep well after their long ageing on the lees. No keeping time in years is given for the others.', 'src': [MU_SM6]},
    'food': {'text': 'Fish and shellfish, raw or cooked: mussels, prawns with avocado and grapefruit, salmon pasta, or fish and chips. Also cold chicken, vegetarian starters and grilled vegetables.', 'src': [MU_FOOD]},
    'foods': ['seafood', 'poultry', 'veg'],
    'try': [{'id': 'fr-muscadet-sevre-et-maine-clisson', 'why': 'One of the seven named areas, aged longer on its lees'}, {'id': 'fr-muscadet', 'why': 'The simpler regional wine from the same grape'}, {'id': 'fr-muscadet-cotes-de-grandlieu', 'why': 'The same grape, grown around the lake of Grandlieu'}],
    'producers': {'tiers': [], 'note': 'Tiers not given: Muscadet has no official classification of its estates. Any names under “Producers to know” are unranked.'},
}

WIKTDE = lambda word: S5(f'https://de.wiktionary.org/wiki/{word}', f'“{unquote(word)}”, pronunciation', 'Wiktionary, German edition (CC BY-SA 4.0)', 'reliable')
DWI7 = lambda path, title: S5(f'https://www.winesofgermany.com/{path}', title, DWI)
AREA7 = lambda n, slug, name: DWI7(f'our-regions/growing-area/{n}/{slug}', f'{name} (growing area)')
GRAPE7 = lambda path, name: DWI7(f'our-wine/grape-varieties/grape-variety/{path}', f'{name} (grape variety)')
BLE7 = lambda name, date: S5('https://www.ble.de/SharedDocs/Downloads/DE/Ernaehrung-Lebensmittel/EU-Qualitaetskennzeichen/Wein/Antraege/Bestimmte_Anbaugebiete/01_Produktspezifiaktion_Anbaugebiete/'
                             f'Produktspezifikation_{name}.pdf?__blob=publicationFile', f'Produktspezifikation {name} (file of {date})', 'Bundesanstalt für Landwirtschaft und Ernährung (BLE)')
D_TEMP = DWI7('our-wine/wine-tasting/wine-tasting/170/wine-tasting', 'Wine tasting (serving temperatures)')
D_GLASS = DWI7('our-wine/wine-tasting/wine-tasting/188/wine-glasses', 'Wine glasses')
D_SEA = DWI7('our-wine/wine-and-food/wine-and-food/199/ocean-meets-wine', 'Ocean meets wine')
D_MUSH = DWI7('our-wine/wine-and-food/wine-and-food/196/mushrooms-wine', 'Mushrooms and wine')
D_BBQ = DWI7('our-wine/wine-and-food/wine-and-food/200/barbecue-wine', 'Barbecue and wine')
D_NOBLE = DWI7('our-wine/wine-tasting/wine-tasting/192/noble-sweet-wines', 'Noble sweet wines')
D_CHEESE = S5('https://www.deutscheweine.de/wein-speise/1513/k%C3%A4se-wein', 'Käse und Wein', DWI)
D_PYR = DWI7('our-wine/quality-standards/quality-standard/462/new-origin-pyramid-for-qualit%C3%A4t-and-pr%C3%A4dikat-wines', 'New origin pyramid for Qualität and Prädikat wines')
D_RI, D_PN = GRAPE7('105/riesling', 'Riesling'), GRAPE7('94/sp%C3%A4tburgunder-pinot-noir', 'Spätburgunder / Pinot Noir')
D_SI, D_DO = GRAPE7('108/silvaner', 'Silvaner'), GRAPE7('87/dornfelder', 'Dornfelder')
DE_WHITE_TEMP = {'text': '9–11 °C for young, light whites such as a Riesling Kabinett; 11–13 °C for ripe, fuller ones.', 'src': [D_TEMP]}
DE_MIX_TEMP = {'text': 'White 9–11 °C when young and light, 11–13 °C when ripe and full. Rosé 9–13 °C. Red 14–16 °C when light, 16–18 °C when ripe and full.', 'src': [D_TEMP]}
DE_WHITE_GLASS = {'text': 'A fairly small, tulip-shaped glass: it keeps the delicate aromas together and the wine cool.', 'src': [D_GLASS]}
DE_MIX_GLASS = {'text': 'White: a fairly small, tulip-shaped glass. Full reds such as Pinot Noir or Dornfelder: a round, wide-bowled one. Fill it no further than its widest point.', 'src': [D_GLASS]}
DE_LEVELS = {'text': 'By law, the smaller the place on the label, the stricter the rules: region, village, single vineyard, then Erstes Gewächs and Großes Gewächs (both dry) at the top. Kabinett, Spätlese, Auslese, Beerenauslese, Trockenbeerenauslese and Eiswein tell how ripe the grapes were.', 'src': [D_PYR]}
DE_TIERS = lambda name: {'tiers': [], 'note': f'Tiers not given: no official ranking of {name} estates exists. The VDP growers’ association grades its members’ vineyards, not the estates. Any names under “Producers to know” are unranked.'}
DE_DECANT = lambda name: NA(f'Not available: no checked source gives decanting advice for {name}.')

C['de-rheingau'] = {
    'checked': '2026-12-22',
    'wine': 'Rheingau Riesling', 'colour': 'Mostly white (85 %)', 'grape': 'Riesling, Spätburgunder (Pinot Noir)',
    'say': [{'text': 'Rheingau', 'ipa': '[ˈʁaɪ̯nˌɡaʊ̯]', 'easy': 'RINE-gow (rhymes with cow)', 'src': [WIKTDE('Rheingau')]}],
    'taste': {'text': 'Riesling with fine acidity and delicate aromas, often of peach, apricot or citrus. Reds, mostly Pinot Noir, taste of cherry or dark berries.', 'src': [AREA7(69, 'rheingau', 'Rheingau'), BLE7('Rheingau', '2011')]},
    'style': {'text': 'Dry to noble-sweet Riesling. Spätlese, a wine from late-picked grapes, was born here at Johannisberg in 1775 and is still a signature. The best-known reds come from Assmannshausen.', 'src': [AREA7(69, 'rheingau', 'Rheingau'), D_RI]},
    'grapes': {'text': 'Riesling 2,355 ha of 3,117 ha (2025), the highest share of any German region; Pinot Noir about 390 ha.', 'src': [AREA7(69, 'rheingau', 'Rheingau')]},
    'levels': DE_LEVELS,
    'area': {'text': 'About 50 km along the right bank of the Rhine, from near Frankfurt to Lorch. The river turns west here for some 30 km, so the slopes face south, and the Taunus hills keep cold winds away. Soils range from loess, clay and sand to quartzite and slate.', 'src': [AREA7(69, 'rheingau', 'Rheingau')]},
    'temp': DE_MIX_TEMP, 'glass': DE_MIX_GLASS, 'decant': DE_DECANT('Rheingau wines'),
    'age': {'text': 'Riesling is best from a year after the harvest, and many need a few years; top wines keep almost without limit.', 'src': [D_RI]},
    'food': {'text': 'Dry Riesling: prawn cocktail, grilled fish, or porcini fried in butter. Off-dry Riesling: Thai curry or an Asian-style barbecue. Sweet Riesling: blue cheese.', 'src': [D_SEA, D_MUSH, D_BBQ, D_CHEESE]},
    'foods': ['seafood', 'veg', 'cheese'],
    'try': [{'id': 'de-mosel', 'why': 'Riesling from steep slate slopes, lighter in alcohol'}, {'id': 'de-nahe', 'why': 'Riesling from a patchwork of soils'}, {'id': 'de-pfalz', 'why': 'Germany’s largest Riesling region, with fuller wines'}],
    'producers': DE_TIERS('Rheingau'),
}
C['de-pfalz'] = {
    'checked': '2026-12-22',
    'wine': 'Pfalz wines', 'colour': 'White (69 %) and red (31 %)', 'grape': 'Riesling, Dornfelder, Grauburgunder (Pinot Gris)',
    'say': [{'text': 'Pfalz', 'ipa': '[p͡falt͡s]', 'easy': 'pfahlts', 'src': [WIKTDE('Pfalz')]}],
    'taste': {'text': 'Whites are mostly fresh and fruity, sometimes exotic, with a full body and balanced acidity. Reds are full and taste of berries and red fruit.', 'src': [BLE7('Pfalz', '5 November 2025')]},
    'style': {'text': 'Everything from simple, fresh Riesling to complex single-vineyard wines that can age. Pinot Gris, Pinot Blanc and Pinot Noir are just as important; Dornfelder is the most planted red.', 'src': [S5('https://www.pfalz.de/wein/weinreisen/weinanbaugebiet-pfalz/rebsorten', 'Rebsorten der Pfalz', 'Pfalzwein (pfalz.de)')]},
    'grapes': {'text': 'Riesling 5,883 ha of 23,640 ha (2025), then Dornfelder, Pinot Gris, Müller-Thurgau and Pinot Noir (1,760 ha). Together the Pinot grapes now cover more land than Riesling. Largest German plantings of Sauvignon Blanc.', 'src': [AREA7(68, 'pfalz', 'Pfalz'), S5('https://www.pfalz.de/wein/weinreisen/weinanbaugebiet-pfalz/rebsorten', 'Rebsorten der Pfalz', 'Pfalzwein (pfalz.de)')]},
    'levels': DE_LEVELS,
    'area': {'text': 'Germany’s second-largest wine region: 130 wine villages along 85 km, between the forested Haardt hills and the Rhine plain, down to the French border. Sunny and dry, about 11 °C on average. Loess covers 62 % of the vineyards.', 'src': [AREA7(68, 'pfalz', 'Pfalz'), S5('https://www.pfalz.de/wein/weinreisen/weinanbaugebiet-pfalz/terroir', 'Terroir der Pfalz', 'Pfalzwein (pfalz.de)')]},
    'temp': DE_MIX_TEMP, 'glass': DE_MIX_GLASS, 'decant': DE_DECANT('Pfalz wines'),
    'age': {'text': 'The best single-vineyard Rieslings and Pinot Noirs can age for a long time. No keeping time in years is given.', 'src': [S5('https://www.pfalz.de/wein/weinreisen/weinanbaugebiet-pfalz/rebsorten', 'Rebsorten der Pfalz', 'Pfalzwein (pfalz.de)')]},
    'food': {'text': 'Barrel-aged Pinot Blanc or Chardonnay from the Pfalz: grilled lobster or crayfish. Dry Riesling: grilled fish or pork steaks. Dornfelder: lamb cutlets, or medium-aged hard cheese.', 'src': [D_SEA, D_BBQ, D_CHEESE]},
    'foods': ['seafood', 'pork', 'meat', 'cheese'],
    'try': [{'id': 'fr-alsace', 'why': 'Just over the French border, with Riesling and Pinot Gris too'}, {'id': 'de-rheingau', 'why': 'Riesling country on the Rhine'}, {'id': 'de-baden', 'why': 'Germany’s home of the Pinot grapes'}],
    'producers': DE_TIERS('Pfalz'),
}
C['de-nahe'] = {
    'checked': '2026-12-22',
    'wine': 'Nahe wines', 'colour': 'Mostly white (77 %)', 'grape': 'Riesling, Müller-Thurgau, Grauburgunder (Pinot Gris)',
    'say': [{'text': 'Nahe', 'ipa': '[ˈnaːə]', 'easy': 'NAH-uh', 'src': [WIKTDE('Nahe')]}],
    'taste': {'text': 'Mostly whites with marked acidity and a mineral side: apple, gooseberry, peach and citrus lead. Reds show cherry and dark berries.', 'src': [BLE7('Nahe', '19 November 2025')]},
    'style': {'text': 'From light, lively whites to complex sweet ones. Riesling shows the differences between the many soils best; on the cooler upper Nahe it is slim and racy.', 'src': [BLE7('Nahe', '19 November 2025'), S5('https://www.weinland-nahe.de/de/unsere-nahe/fakten/index.html', 'Unsere Nahe: Fakten', 'Weinland Nahe e.V.')]},
    'grapes': {'text': 'Riesling 1,225 ha of 4,166 ha (2025). The Pinot grapes together reach 1,107 ha; Müller-Thurgau and Dornfelder follow.', 'src': [AREA7(73, 'nahe', 'Nahe')]},
    'levels': DE_LEVELS,
    'area': {'text': 'Along the river Nahe and its side valleys, between the Rhine and the Mosel. The Hunsrück hills keep cold winds off this dry, sunny valley. Its soils are unusually varied: slate, volcanic porphyry, loess and loam.', 'src': [AREA7(73, 'nahe', 'Nahe')]},
    'temp': DE_MIX_TEMP, 'glass': DE_MIX_GLASS, 'decant': DE_DECANT('Nahe wines'),
    'age': {'text': 'Riesling is best from a year after the harvest, and many need a few years; top wines keep almost without limit.', 'src': [D_RI]},
    'food': {'text': 'For Riesling, the main grape. Dry: prawn cocktail, grilled fish, or mushrooms in cream sauce. Off-dry: Thai curry. Sweet: blue cheese.', 'src': [D_SEA, D_MUSH, D_BBQ, D_CHEESE]},
    'foods': ['seafood', 'veg', 'cheese'],
    'try': [{'id': 'de-rheingau', 'why': 'Riesling from south-facing slopes on the Rhine'}, {'id': 'de-mosel', 'why': 'Lighter Riesling from steep slate slopes'}, {'id': 'de-pfalz', 'why': 'A warmer, larger region with fuller wines'}],
    'producers': DE_TIERS('Nahe'),
}

FR66, BD65, AH64 = AREA7(66, 'franken', 'Franken'), AREA7(65, 'baden', 'Baden'), AREA7(64, 'ahr', 'Ahr')
C['de-franken'] = {
    'checked': '2026-12-22',
    'wine': 'Franken Silvaner', 'colour': 'Mostly white (83 %)', 'grape': 'Silvaner, Müller-Thurgau, Bacchus',
    'say': [{'text': 'Franken', 'ipa': '[ˈfʁaŋkn̩]', 'easy': 'FRAHN-ken', 'src': [WIKTDE('Franken')]}],
    'taste': {'text': 'Whites with fine fruit, often spice or herbs, and a marked mineral side. Reds are mostly elegant, fine-fruited and velvety.', 'src': [BLE7('Franken', '30 July 2025')]},
    'style': {'text': 'Dry Silvaner from limestone and Keuper soils is the signature. The best-known bottle is the flat, round Bocksbeutel. Reds come mainly from the sandstone in the west, around Klingenberg and Bürgstadt.', 'src': [FR66, S5('https://www.vdp.de/de/die-weine/die-vdp-regionen/franken', 'VDP.Franken', 'VDP.Die Prädikatsweingüter')]},
    'grapes': {'text': 'Silvaner 1,536 ha of 6,040 ha (2025), a quarter of the region; Müller-Thurgau 1,298 ha. Bacchus, Riesling and Kerner follow.', 'src': [FR66]},
    'levels': DE_LEVELS,
    'area': {'text': 'Northern Bavaria, on slopes along the winding river Main around Würzburg. Summers are warm and dry, winters cold. From west to east the soils change from red sandstone to shell limestone to Keuper clay.', 'src': [FR66, BLE7('Franken', '30 July 2025')]},
    'temp': DE_MIX_TEMP, 'glass': DE_MIX_GLASS, 'decant': DE_DECANT('Franken wines'),
    'age': NA('Not available: the checked sources give no keeping time for Franken wines.'),
    'food': {'text': 'For Silvaner, the main grape: asparagus, fish, mussels, grilled vegetables, young Gouda or mild goat’s cheese.', 'src': [D_SI, D_SEA, D_BBQ, D_CHEESE]},
    'foods': ['seafood', 'veg', 'cheese'],
    'try': [{'id': 'de-rheinhessen', 'why': 'The largest Silvaner plantings in Germany'}, {'id': 'fr-alsace', 'why': 'Sylvaner and Riesling from just over the French border'}, {'id': 'de-baden', 'why': 'The southern neighbour, home of the Pinot grapes'}],
    'producers': DE_TIERS('Franken'),
}
C['de-baden'] = {
    'checked': '2026-12-22',
    'wine': 'Baden Spätburgunder (Pinot Noir)', 'colour': 'White (62 %) and red (38 %)', 'grape': 'Spätburgunder (Pinot Noir), Müller-Thurgau, Grauburgunder (Pinot Gris)',
    'say': [{'text': 'Baden', 'ipa': '[ˈbaːdn̩]', 'easy': 'BAH-den', 'src': [WIKTDE('Baden')]}],
    'taste': {'text': 'Reds taste of cherry and berries, sometimes with spice or toast, and have moderate acidity. Whites are mostly fresh and fruity, with elegant to mild acidity.', 'src': [BLE7('Baden', '4 December 2026')]},
    'style': {'text': 'Pinot country: Pinot Noir, Pinot Gris and Pinot Blanc fill about three fifths of the vineyards. Local specialities are Gutedel, a white from the Markgräflerland, and Badisch Rotgold, a pale red blend of Pinot Gris and Pinot Noir.', 'src': [BD65, BLE7('Baden', '4 December 2026')]},
    'grapes': {'text': 'Pinot Noir 4,765 ha of 15,142 ha (2025), then Müller-Thurgau and Pinot Gris. Pinot Blanc 1,640 ha and Gutedel 971 ha.', 'src': [BD65]},
    'levels': DE_LEVELS,
    'area': {'text': 'Germany’s third-largest wine region: about 400 km from the Tauber valley down to Lake Constance, mostly beside the Black Forest. The Kaiserstuhl, an extinct volcano, is the warmest wine district in Germany.', 'src': [BD65]},
    'temp': DE_MIX_TEMP, 'glass': DE_MIX_GLASS, 'decant': DE_DECANT('Baden wines'),
    'age': NA('Not available: the checked sources give no keeping time for Baden wines.'),
    'food': {'text': 'Pinot Noir: a roast with mushrooms, beef fillet, game or a cheese platter. Dry Pinot Noir rosé: pork or squid from the grill.', 'src': [D_PN, D_MUSH, D_BBQ]},
    'foods': ['meat', 'pork', 'veg', 'cheese'],
    'try': [{'id': 'de-ahr', 'why': 'Pinot Noir from steep slate slopes'}, {'id': 'fr-alsace', 'why': 'Across the Rhine, with Pinot Gris and Pinot Blanc'}, {'id': 'fr-bourgogne', 'why': 'The French home of Pinot Noir'}],
    'producers': DE_TIERS('Baden'),
}
C['de-ahr'] = {
    'checked': '2026-12-22',
    'wine': 'Ahr Spätburgunder (Pinot Noir)', 'colour': 'Mostly red (79 %)', 'grape': 'Spätburgunder (Pinot Noir), Riesling, Frühburgunder (Pinot Noir Précoce)',
    'say': [{'text': 'Ahr', 'ipa': '[aːɐ̯]', 'easy': 'ar', 'src': [WIKTDE('Ahr')]}],
    'taste': {'text': 'Light to dark ruby reds with blueberry, strawberry, cherry and dried fruit. Whites taste of peach and citrus, with clear acidity.', 'src': [BLE7('Ahr', '2011')]},
    'style': {'text': 'Red wine country, small and steep. Pinot Noir ranges from velvety to fiery. Frühburgunder, an early-ripening form of Pinot Noir, is the rare local speciality; Riesling is the usual white.', 'src': [AH64]},
    'grapes': {'text': 'Pinot Noir 347 ha of 535 ha (2025), about two thirds. No German region has a higher share of red grapes. Riesling and Frühburgunder follow.', 'src': [AH64]},
    'levels': DE_LEVELS,
    'area': {'text': 'One of Germany’s smallest and most northerly wine regions, just south of Bonn. In the west, vines cling to steep slate and volcanic terraces that hold the heat; towards the Rhine the slopes are gentler, with deep loess.', 'src': [AH64]},
    'temp': DE_MIX_TEMP, 'glass': DE_MIX_GLASS, 'decant': DE_DECANT('Ahr wines'),
    'age': NA('Not available: the checked sources give no keeping time for Ahr wines.'),
    'food': {'text': 'Pinot Noir: a roast with mushrooms, beef fillet, game or a cheese platter.', 'src': [D_PN, D_MUSH, D_BBQ]},
    'foods': ['meat', 'veg', 'cheese'],
    'try': [{'id': 'de-baden', 'why': 'Germany’s largest Pinot Noir region, further south'}, {'id': 'fr-bourgogne', 'why': 'The French home of Pinot Noir'}, {'id': 'de-mittelrhein', 'why': 'The neighbour on the Rhine, with Riesling from steep slate'}],
    'producers': DE_TIERS('Ahr'),
}

# Batch 7, chunk 3: Austria
RIS7 = lambda n, name: S5(f'https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer={n}', f'DAC-Verordnung „{name}“, consolidated text', 'Rechtsinformationssystem des Bundes (RIS), Republic of Austria')
STAT = S5('https://www.statistik.at/fileadmin/publications/SB_1-15-WeinernteUndBestand2025.pdf', 'Weinernte und Weinbestand 2025', 'Statistik Austria')
BML = lambda slug, name: S5(f'https://www.bmluk.gv.at/themen/lebensmittel/trad-lebensmittel/getraenke/{slug}.html', f'{name} (traditional foods register)', 'Austrian Federal Ministry of Agriculture (BMLUK)')
A_GV, A_ZW, A_BF = BML('gruener_veltliner', 'Grüner Veltliner'), BML('zweigelt', 'Zweigelt'), BML('blaufraenkisch', 'Blaufränkisch')
VW7 = lambda path, title: S5(f'https://www.vinea-wachau.at/{path}', title, 'Vinea Wachau')
KT7 = lambda path, title: S5(f'https://www.weinkultur-kamptal.at/der-wein-im-kamptal/{path}', title, 'Weinkultur Kamptal')
WB7 = lambda path, title: S5(f'https://www.weinburgenland.at/{path}/', title, 'Wein Burgenland')
AT_TEMP = {**DE_MIX_TEMP, 'general': True}
AT_GLASS = {
    'text': 'General guide, not a local rule: a fairly small, tulip-shaped glass for dry whites; a round, wide-bowled glass for fuller reds. Fill it no further than its widest point.',
    'src': [D_GLASS],
    'general': True,
}
AT_TIERS = lambda name, extra='': {'tiers': [], 'note': f'Tiers not given: no official ranking of {name} estates exists.{extra} Any names under “Producers to know” are unranked.'}

C['at-wachau'] = {
    'checked': '2026-12-22',
    'wine': 'Wachau Grüner Veltliner and Riesling', 'colour': 'Mostly white (95 %)', 'grape': 'Grüner Veltliner, Riesling',
    'say': [{'text': 'Wachau', 'ipa': '[vaˈxaʊ̯]', 'easy': 'vah-KHOW (rhymes with cow)', 'src': [WIKTDE('Wachau')]}],
    'taste': {'text': 'Fruity, dry, aromatic and powerful. Grüner Veltliner is spicy and peppery, often with apple; from loess it is richer.', 'src': [S5('https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/10573', 'Single document for Wachau', 'European Commission, DG AGRI (eAmbrosia)'), A_GV]},
    'style': {'text': 'Dry whites with little or no oak taste. Members of the association Vinea Wachau use three style names: Steinfeder is light, Federspiel medium, Smaragd rich and long-lived.', 'src': [VW7('vinea-wachau/die-vinea-stilrichtungen', 'Die Vinea-Stilrichtungen'), RIS7(20011163, 'Wachau')]},
    'grapes': {'text': 'White grapes cover 1,154 ha of 1,217 ha in production (2025). Grüner Veltliner and Riesling lead. Zweigelt is the main red.', 'src': [STAT, S5('https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/10573', 'Single document for Wachau', 'European Commission, DG AGRI (eAmbrosia)')]},
    'levels': {'text': 'By law, Wachau DAC has three steps: regional wine, village wine (22 place names) and single-vineyard wine, called Riedenwein, only from Grüner Veltliner or Riesling. All grapes are picked by hand. Steinfeder, Federspiel and Smaragd belong to the growers’ association and are not law.', 'src': [RIS7(20011163, 'Wachau'), VW7('das-weinbaugebiet/wachau-dac', 'Wachau DAC'), VW7('vinea-wachau/die-vinea-stilrichtungen', 'Die Vinea-Stilrichtungen')]},
    'area': {'text': 'The Danube valley between Melk and Krems, 33 km long. More than 40% of the vineyards stand on terraces held by dry-stone walls, up to about 450 m high. Warm air from the east meets cool air from the wooded hills.', 'src': [VW7('das-weinbaugebiet/die-wachau', 'Die Wachau'), VW7('das-weinbaugebiet/trockensteinmauern', 'Trockensteinmauern')]},
    'temp': AT_TEMP, 'glass': AT_GLASS, 'decant': DE_DECANT('Wachau wines'),
    'age': {'text': 'Smaragd wines are long-lived; Steinfeder is made for fresh drinking. The checked sources give no exact number of years.', 'src': [VW7('vinea-wachau/die-vinea-stilrichtungen', 'Die Vinea-Stilrichtungen')]},
    'food': {'text': 'Grüner Veltliner: Wiener schnitzel, boiled beef (Tafelspitz), a cold platter or semi-hard cheese; fuller ones with Asian dishes. Dry Riesling: prawn cocktail or grilled fish.', 'src': [A_GV, D_SEA, D_BBQ]},
    'foods': ['poultry', 'meat', 'seafood', 'cheese'],
    'try': [{'id': 'at-kamptal', 'why': 'The same two grapes, a little further east'}, {'id': 'at-kremstal', 'why': 'The next-door neighbour on the Danube'}, {'id': 'de-rheingau', 'why': 'Riesling from slopes on the Rhine'}],
    'producers': AT_TIERS('Wachau', ' The association Vinea Wachau sorts wines by style; it does not rank estates.'),
}
C['at-kamptal'] = {
    'checked': '2026-12-22',
    'wine': 'Kamptal DAC', 'colour': 'White only for Kamptal DAC', 'grape': 'Grüner Veltliner, Riesling',
    'say': [{'text': 'Kamptal', 'easy': 'KAHMP-tahl', 'src': [WIKTDE('Kamp'), WIKTDE('Tal')]}],
    'taste': {'text': 'Grüner Veltliner is fruity with fine spice. Riesling is fragrant, elegant and mineral.', 'src': [S5('https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/11382', 'Single document for Kamptal', 'European Commission, DG AGRI (eAmbrosia)')]},
    'style': {'text': 'Dry whites. Regional wines are light to medium and made for every day. Village wines are medium-bodied, and single-vineyard wines can be powerful, sometimes with a touch of oak.', 'src': [RIS7(20012689, 'Kamptal'), KT7('kamptal-dac/', 'Kamptal DAC')]},
    'grapes': {'text': 'White grapes cover 2,721 ha of 3,309 ha in production (2025). Kamptal DAC may also come from Chardonnay, Pinot Blanc and Pinot Gris since the 2024 decree. Reds such as Zweigelt and Pinot Noir grow here too, but are not sold as Kamptal DAC.', 'src': [STAT, RIS7(20012689, 'Kamptal'), KT7('', 'Der Wein im Kamptal')]},
    'levels': {'text': 'By law there are three steps: regional wine, village wine (12 place names) and single-vineyard wine, called Riedenwein. Reserve on the label means the wine is released later. From the 2025 harvest the grapes must be certified organic or sustainable; small producers are exempt.', 'src': [RIS7(20012689, 'Kamptal')]},
    'area': {'text': 'About 20 km along the little river Kamp, north of the Danube, around the wine town of Langenlois. Hot days and cool nights from the Waldviertel hills. The best-known vineyard is Heiligenstein, on reddish desert sandstone.', 'src': [KT7('', 'Der Wein im Kamptal'), KT7('klima-und-boeden/', 'Klima und Böden'), KT7('lagen/', 'Lagen')]},
    'temp': {**AT_TEMP, 'text': '9–11 °C when young and light, 11–13 °C when ripe and full.'}, 'glass': {**AT_GLASS, 'text': 'A fairly small, tulip-shaped glass. Fill it no further than its widest point.'}, 'decant': DE_DECANT('Kamptal wines'),
    'age': {'text': 'Single-vineyard wines age very well, says the regional wine body. The checked sources give no exact number of years.', 'src': [KT7('kamptal-dac/', 'Kamptal DAC')]},
    'food': {'text': 'Village wines go well with classic Austrian cooking. For Grüner Veltliner that means Wiener schnitzel, boiled beef (Tafelspitz), a cold platter or semi-hard cheese.', 'src': [KT7('kamptal-dac/', 'Kamptal DAC'), A_GV]},
    'foods': ['poultry', 'meat', 'cheese'],
    'try': [{'id': 'at-wachau', 'why': 'The same two grapes on steep Danube terraces'}, {'id': 'at-kremstal', 'why': 'The neighbour between Kamptal and Wachau'}, {'id': 'at-weinviertel', 'why': 'Austria’s largest home of Grüner Veltliner'}],
    'producers': AT_TIERS('Kamptal'),
}
C['at-burgenland'] = {
    'checked': '2026-12-22',
    'wine': 'Burgenland reds and sweet wines', 'colour': 'Red (57 %) and white (43 %)', 'grape': 'Blaufränkisch, Zweigelt, Grüner Veltliner',
    'say': [{'text': 'Burgenland', 'ipa': '[ˈbʊʁɡn̩lant]', 'easy': 'BOOR-gen-lahnt', 'src': [WIKTDE('Burgenland')]}],
    'taste': {'text': 'Blaufränkisch: blackberry and sour cherry, with firm tannin and fresh acidity. Zweigelt: juicy cherry and berries, soft and easy to like. Whites are lively and fruity.', 'src': [A_BF, A_ZW, WB7('wein-im-burgenland', 'Wein im Burgenland')]},
    'style': {'text': 'Austria’s home of red wine, from fruity to powerful. It is also famous for sweet wines: autumn fog by Lake Neusiedl brings noble rot, as in the Ausbruch from the town of Rust.', 'src': [WB7('wein-im-burgenland', 'Wein im Burgenland'), WB7('weinbaugebiete', 'Weinbaugebiete')]},
    'grapes': {'text': 'Red grapes cover 6,180 ha of 10,787 ha in production (2025). Grüner Veltliner, about 1,070 ha, is the most planted white, followed by Welschriesling with 940 ha.', 'src': [STAT, WB7('wein-im-burgenland', 'Wein im Burgenland')]},
    'levels': {'text': 'Burgenland on the label is quality wine from anywhere in the state. Its smaller areas have their own protected wines: Neusiedlersee, Leithaberg, Ruster Ausbruch, Rosalia, Mittelburgenland and Eisenberg. Kabinett, Spätlese, Auslese and so on tell how ripe the grapes were.', 'src': [WB7('faq', 'FAQ'), WB7('weinbaugebiete', 'Weinbaugebiete')]},
    'area': {'text': 'The far east of Austria, along the Hungarian border, with hot, dry summers. The shallow Lake Neusiedl stores warmth in the north; hills lead down to the Eisenberg in the south.', 'src': [S5('https://ec.europa.eu/agriculture/eambrosia/geographical-indications-register/', 'eAmbrosia single document PDO-AT-A0207 (Burgenland)', 'European Commission, DG AGRI (eAmbrosia)'), WB7('weinbaugebiete', 'Weinbaugebiete')]},
    'temp': AT_TEMP, 'glass': AT_GLASS, 'decant': DE_DECANT('Burgenland wines'),
    'age': {'text': 'Blaufränkisch has great ageing potential; bottles from the Eisenberg gain from a few years. Many Zweigelt wines are made to drink young. The checked sources give no exact number of years.', 'src': [WB7('wein-im-burgenland', 'Wein im Burgenland'), WB7('weinbaugebiete', 'Weinbaugebiete'), A_ZW]},
    'food': {'text': 'Lighter reds: cold snacks, pasta, veal or poultry. Powerful reds: braised meat, steak and game. In November the young wine is drunk with roast goose.', 'src': [WB7('weinbaugebiete', 'Weinbaugebiete (Rosalia)'), WB7('wein-im-burgenland', 'Wein im Burgenland')]},
    'foods': ['meat', 'poultry', 'pasta'],
    'try': [{'id': 'at-mittelburgenland', 'why': 'The heart of Blaufränkisch, inside Burgenland'}, {'id': 'at-carnuntum', 'why': 'Zweigelt and Blaufränkisch from the northern neighbour'}, {'id': 'hu-sopron', 'why': 'Blaufränkisch just over the Hungarian border, as Kékfrankos'}],
    'producers': AT_TIERS('Burgenland'),
}

# ---- Batch 8: Portugal and Greece (22 Dec 2026). IVV rule books, IVDP, CVR Dão, CVRVV, Wines of Portugal; Greek wine bodies and EU texts ----
IVV8 = lambda f, name: S5(f'https://www.ivv.gov.pt/wp-content/uploads/2026/02/DO_{f}.pdf', f'Caderno de Especificações DO “{name}” (rule book)', 'Instituto da Vinha e do Vinho (IVV)')
IVV_AREA8 = S5('https://www.ivv.gov.pt/wp-content/uploads/2026/03/Castas_Regiao_2025.xlsx', 'Vineyard area by grape and wine region, 2025', 'Instituto da Vinha e do Vinho (IVV)')
DZ8 = lambda path, title: S5(f'https://www.ivdp.pt/en/{path}/', title, 'Instituto dos Vinhos do Douro e do Porto (IVDP)')
WOP8 = lambda path, title: S5(f'https://www.winesofportugal.com/en/{path}/', title, 'Wines of Portugal (ViniPortugal)')
WOPS8 = WOP8('portuguese-wines/wine-styles', 'Wine styles')
DAO8 = lambda path, title: S5(f'https://www.cvrdao.pt/pt/{path}/', title, 'Comissão Vitivinícola Regional do Dão')
VV8 = lambda path, title: S5(f'https://www.vinhoverde.pt/en/{path}/', title, 'Comissão de Viticultura da Região dos Vinhos Verdes (CVRVV)')
DZW8 = DZ8('wines/douro-wines/wines', 'The wines of the Douro')
NO_TIERS8 = lambda name: {'tiers': [], 'note': f'Tiers not given: no official ranking of {name} estates exists. Any names under “Producers to know” are unranked.'}
C['pt-douro'] = {
    'checked': '2026-12-22',
    'wine': 'Douro reds and whites', 'colour': 'Red, white, rosé and sparkling', 'grape': 'Touriga Franca, Tinta Roriz, Touriga Nacional',
    'say': [{'text': 'Douro', 'ipa': '/ˈdo(w).ɾu/', 'easy': 'DOH-roo', 'src': [WIKT5('Douro')]}],
    'taste': {'text': 'Young reds: raspberry and strawberry with flowers. Reds made to age: black fruit, chocolate, violets and herbs. Whites: citrus, orchard fruit and flowers; oak-aged ones are toasty.', 'src': [DZW8]},
    'style': {'text': 'Dry table wines from the valley that also makes Port. Top reds are big, firm and complex, often from many grapes blended together. Port has its own page.', 'src': [WOPS8, DZW8]},
    'grapes': {'text': 'Touriga Franca covers 29% of the region’s vineyards, Tinta Roriz (Tempranillo) 15% and Touriga Nacional 12% (2025). For whites the main names are Rabigato, Viosinho, Gouveio and Malvasia Fina.', 'src': [IVV_AREA8, DZW8]},
    'levels': {'text': 'No vineyard ranking on the label. A tasting panel judges the wines: Reserva means very good quality, Grande Reserva and Reserva Especial high quality. All three come from one harvest.', 'src': [IVV8('Douro', 'Douro')]},
    'area': {'text': 'Steep schist terraces along the river Douro, a UNESCO World Heritage Site. Three parts: Baixo Corgo is the coolest and wettest, Cima Corgo the heart, Douro Superior the hottest and driest.', 'src': [WOP8('discover-portugal/wine-regions/porto-e-douro', 'Porto e Douro (wine region)')]},
    'temp': {'text': 'Young reds 13–15 °C, aged reds 16–18 °C. Young whites 8–10 °C, oak-aged whites about 12 °C. Rosé 10–12 °C.', 'src': [DZW8]},
    'glass': {'text': 'A stemmed glass that is narrower at the rim than at the base.', 'src': [DZ8('wines/douro-wines/choose-and-enjoy', 'Choose and enjoy')]},
    'decant': {'text': 'Decant aged reds that have thrown a deposit. Some young reds also gain from the air.', 'src': [DZ8('wines/douro-wines/choose-and-enjoy', 'Choose and enjoy')]},
    'age': {'text': 'Reds made to age can peak at ten years or more. Drink rosé within one or two years. Oak-aged whites keep for several years.', 'src': [DZW8]},
    'food': {'text': 'Young red: simple meat dishes, salt cod, pasta or pizza. Aged red: red meat, roast kid or game. White: fish, seafood and salads.', 'src': [DZW8, DZ8('wines/pairings', 'Pairings')]},
    'foods': ['meat', 'seafood', 'pasta'],
    'try': [{'id': 'pt-dao', 'why': 'Touriga Nacional and Tinta Roriz again, cooler and more elegant'}, {'id': 'pt-porto', 'why': 'The sweet, fortified wine of the same valley'}, {'id': 'pt-tras-os-montes', 'why': 'The mountain neighbour to the north, with similar big reds'}],
    'producers': NO_TIERS8('Douro'),
}
C['pt-dao'] = {
    'checked': '2026-12-22',
    'wine': 'Dão reds and whites', 'colour': 'Red, white, rosé and sparkling', 'grape': 'Touriga Nacional, Jaen, Encruzado',
    'say': [{'text': 'Dão', 'ipa': '/ˈdɐ̃w̃/', 'easy': 'downg (rhymes with town, said through the nose)', 'src': [WIKT5('Dão')]}],
    'taste': {'text': 'Reds: ripe fruit and flowers, soft tannins and lively acidity. Whites: fresh, fruity and mineral.', 'src': [DAO8('vinhos', 'Vinhos'), IVV8('Dao', 'Dão')]},
    'style': {'text': 'Elegant, balanced reds from cool, high granite vineyards; they turn velvety with age. The best whites come from Encruzado and can be rich and long-lived.', 'src': [WOPS8, DAO8('vinhos', 'Vinhos'), WOP8('portuguese-wines/grape-varieties-wine/encruzado', 'Encruzado')]},
    'grapes': {'text': 'Jaen (Mencía) and Touriga Nacional each cover about 19% of the vineyards and Tinta Roriz (Tempranillo) 15% (2025). Encruzado is the leading white, with 7%.', 'src': [IVV_AREA8]},
    'levels': {'text': 'Reserva, Garrafeira and Nobre on the label mean longer ageing. Nobre is the top step: the wine must be of outstanding quality.', 'src': [IVV8('Dao', 'Dão'), S5('https://ec.europa.eu/agriculture/eambrosia/geographical-indications-register/', 'eAmbrosia single document PDO-PT-A1534 (Dão)', 'European Commission, DG AGRI (eAmbrosia)')]},
    'area': {'text': 'A high plateau in central Portugal, ringed by mountains that keep out sea damp and harsh inland winds. Most vines grow at 400–500 m on granite, often between pine woods.', 'src': [DAO8('terroir', 'Terroir'), WOP8('discover-portugal/wine-regions/dao-e-lafoes', 'Dão e Lafões (wine region)')]},
    'temp': RED_TEMP, 'glass': RED_GLASS, 'decant': NA('Not available: no checked source gives decanting advice for Dão wines.'),
    'age': {'text': 'The reds have great ageing potential, says the regional wine body. The checked sources give no exact number of years.', 'src': [DAO8('vinhos', 'Vinhos')]},
    'food': {'text': 'Reds are easy with many dishes: poultry, red meat or cheese. Encruzado whites suit cod, oily fish, game birds and risotto.', 'src': [WOPS8, WOP8('portuguese-wines/grape-varieties-wine/encruzado', 'Encruzado')]},
    'foods': ['poultry', 'meat', 'cheese', 'seafood'],
    'try': [{'id': 'pt-douro', 'why': 'The same red grapes, bigger and firmer'}, {'id': 'pt-bairrada', 'why': 'The western neighbour, home of the Baga grape'}, {'id': 'es-bierzo', 'why': 'Jaen under its Spanish name, Mencía'}],
    'producers': NO_TIERS8('Dão'),
}
C['pt-vinho-verde'] = {
    'checked': '2026-12-22',
    'wine': 'Vinho Verde', 'colour': 'Mostly white; also rosé, red and sparkling', 'grape': 'Loureiro, Alvarinho, Arinto',
    'say': [{'text': 'Vinho Verde', 'ipa': '/ˈvi.ɲu ˈveɾ.dɨ/', 'easy': 'VEEN-yoo VAIRD', 'src': [WIKT5('vinho_verde')]}],
    'taste': {'text': 'Whites are fresh and light, with citrus, fruit or flowers. Fuller ones are mineral, with honey and ripe fruit. Rosés taste of red berries.', 'src': [IVV8('Vinho-Verde', 'Vinho Verde')]},
    'style': {'text': 'Light, crisp whites with little alcohol, often with a slight prickle of fizz, dry or medium-dry. Alvarinho makes a fuller, richer style. The name means “green wine”, for its freshness or its green landscape.', 'src': [WOPS8, WOP8('discover-portugal/wine-regions/vinho-verde', 'Vinho Verde (wine region)')]},
    'grapes': {'text': 'Loureiro covers 24% of the region’s vineyards, Alvarinho 13% and Arinto, here called Pedernã, 12% (2025). The main red is Vinhão, with 12%.', 'src': [IVV_AREA8]},
    'levels': {'text': 'No ranking of vineyards. A label may name one of nine smaller areas, such as Lima or Monção e Melgaço; the grapes must then come from there. Escolha, Superior and Reserva mark selected wines.', 'src': [IVV8('Vinho-Verde', 'Vinho Verde')]},
    'area': {'text': 'The green, rainy north-west of Portugal, from the river Minho to south of the Douro. River valleys let in the Atlantic winds, and most soils are granite.', 'src': [IVV8('Vinho-Verde', 'Vinho Verde')]},
    'temp': WHITE_TEMP, 'glass': WHITE_GLASS, 'decant': NA('Not available: no checked source gives decanting advice for Vinho Verde.'),
    'age': {'text': 'Drink most of them young, ideally from the latest harvest. Alvarinho can age well, often for ten years or more.', 'src': [WOPS8, WOP8('portuguese-wines/grape-varieties-wine/alvarinho', 'Alvarinho')]},
    'food': {'text': 'Lovely as an aperitif, with salads, seafood and fish, or with Thai food. The local red goes with pork and sardines, slightly chilled.', 'src': [WOPS8]},
    'foods': ['seafood', 'veg', 'pork'],
    'try': [{'id': 'es-rias-baixas', 'why': 'Alvarinho across the border, as Albariño'}, {'id': 'pt-minho', 'why': 'The same corner of Portugal, with more grapes allowed'}, {'id': 'es-ribeiro', 'why': 'Fresh Galician whites from related grapes'}],
    'producers': NO_TIERS8('Vinho Verde'),
}

# ---- Batch 8, chunk 2: Alentejo, Madeira, Santorini ----
WOPR8 = lambda slug, name: WOP8(f'discover-portugal/wine-regions/{slug}', f'{name} (wine region)')
WOG8 = lambda path, title: S5(f'https://winesofgreece.org/{path}/', title, WOG)
EU8 = lambda n, name: S5(f'https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/{n}', f'Technical file {name}', 'European Commission, DG AGRI (eAmbrosia)')
NO_TEMP8 = lambda name: NA(f'Not available: no checked source gives a serving temperature for {name}.')
C['pt-alentejo'] = {
    'checked': '2026-12-22',
    'wine': 'Alentejo reds and whites', 'colour': 'Mostly red; also white, rosé, sparkling and fortified', 'grape': 'Alicante Bouschet, Aragonez, Antão Vaz',
    'say': [{'text': 'Alentejo', 'ipa': '/ɐ.lẽˈtɛ.ʒu/', 'easy': 'uh-len-TEH-zhoo', 'src': [WIKT5('Alentejo')]}],
    'taste': {'text': 'Reds: ripe, sweet fruit, round and full. Whites: soft and rich, with fruit or flowers.', 'src': [WOPS8, IVV8('Alentejo', 'Alentejo')]},
    'style': {'text': 'Warm, generous wines with soft tannins that are easy to enjoy. The best reds are denser and aged in oak. Portalegre, up in the hills, makes fresher ones.', 'src': [WOPS8, WOPR8('alentejo', 'Alentejo')]},
    'grapes': {'text': 'Alicante Bouschet covers 18% of the vineyards and Aragonez (Tempranillo) 17%, then Syrah and Trincadeira with 9% each (2025). Antão Vaz is the leading white, with 5%.', 'src': [IVV_AREA8]},
    'levels': {'text': 'No vineyard ranking. A label may name one of eight smaller areas, such as Borba, Évora, Portalegre or Vidigueira. Reserva and similar words mean the tasting panel gave a higher score.', 'src': [IVV8('Alentejo', 'Alentejo'), WOPR8('alentejo', 'Alentejo')]},
    'area': {'text': 'Wide, rolling plains across almost a third of mainland Portugal, hot, dry and very sunny. Soils change often: schist, clay, marble, granite and limestone.', 'src': [WOPR8('alentejo', 'Alentejo'), IVV8('Alentejo', 'Alentejo')]},
    'temp': RED_TEMP, 'glass': RED_GLASS, 'decant': NA('Not available: no checked source gives decanting advice for Alentejo wines.'),
    'age': NA('Not available: no checked source says how long Alentejo wines keep.'),
    'food': {'text': 'Reds need food with big flavours: lamb, beef, pork, game or charcuterie. Lamb with thyme is a classic partner for Aragonez.', 'src': [WOPS8]},
    'foods': ['meat', 'pork'],
    'try': [{'id': 'pt-tejo', 'why': 'The warm neighbour to the north-west'}, {'id': 'pt-douro', 'why': 'The same Aragonez, called Tinta Roriz there, in firmer reds'}, {'id': 'es-ribera-del-guadiana', 'why': 'Tempranillo from just over the Spanish border'}],
    'producers': NO_TIERS8('Alentejo'),
}
C['pt-madeira'] = {
    'checked': '2026-12-22',
    'wine': 'Madeira (fortified)', 'colour': 'Pale to dark amber; dry to sweet', 'grape': 'Tinta Negra, Verdelho, Malvasia',
    'say': [{'text': 'Madeira', 'ipa': '/mɐˈdɐj.ɾɐ/', 'easy': 'muh-DAY-ruh', 'src': [WIKT5('Madeira')]}],
    'taste': {'text': 'Nuts, dried fruit, caramel and orange peel, with lively acidity. Old wines add spice, coffee and honey.', 'src': [IVV8('Madeira', 'Madeira'), WOPS8]},
    'style': {'text': 'A fortified wine, aged with warmth and air until it becomes almost indestructible. Sercial is dry, Verdelho medium dry, Boal (Bual) medium sweet and Malvasia (Malmsey) sweet.', 'src': [IVV8('Madeira', 'Madeira'), WOPR8('madeira', 'Madeira')]},
    'grapes': {'text': 'The red Tinta Negra gives more than 80% of the harvest and can make every sweetness level. Four white grapes are called noble: Sercial, Verdelho, Boal and Malvasia. Terrantez is rare.', 'src': [WOPR8('madeira', 'Madeira'), WOPS8]},
    'levels': {'text': 'The label shows an age: 5, 10, 15, 20, 30 or over 40 years. Colheita is a good wine from one harvest. Frasqueira, also called Garrafeira, is one of exceptional quality.', 'src': [IVV8('Madeira', 'Madeira')]},
    'area': {'text': 'A steep volcanic island in the Atlantic, at the latitude of Casablanca. Vines grow on tiny terraces called poios. Mild weather and acid soils give very fresh, sharp grapes.', 'src': [WOPR8('madeira', 'Madeira'), IVV8('Madeira', 'Madeira')]},
    'temp': NO_TEMP8('Madeira'), 'glass': NO_GLASS, 'decant': NA('Not available: no checked source gives decanting advice for Madeira.'),
    'age': {'text': 'Almost without limit: Madeira can last for more than two centuries.', 'src': [WOPR8('madeira', 'Madeira')]},
    'food': {'text': 'Blue cheese: Malvasia or Boal with Roquefort, Boal or Verdelho with Stilton. Also with nuts and dried fruit at the end of a meal, or just by itself.', 'src': [WOPS8]},
    'foods': ['cheese'],
    'try': [{'id': 'pt-porto', 'why': 'Portugal’s other great fortified wine'}, {'id': 'pt-pico', 'why': 'Volcanic Atlantic island, also with nutty fortified wines from Verdelho'}, {'id': 'es-jerez-xeres-sherry', 'why': 'Fortified and nutty, from dry to sweet'}],
    'producers': NO_TIERS8('Madeira'),
}
ASS8 = WOG8('varieties/assyrtiko', 'Assyrtiko')
SAN8 = EU8('10656', 'PDO-GR-A1065 (Santorini)')
C['gr-santorini'].update({
    'checked': '2026-12-22',
    'wine': 'Santorini whites and Vinsanto', 'colour': 'White: dry, or sweet from sun-dried grapes', 'grape': 'Assyrtiko, Aidani, Athiri',
    'taste': {'text': 'Dry whites: yellow fruit, orange and lemon peel and a mineral note; rich, with sharp, fresh acidity. Sweet Vinsanto: honey, raisin and spice.', 'src': [SAN8]},
    'style': {'text': 'Lean, concentrated dry whites with more texture than perfume, some aged in oak. Vinsanto is a sweet wine from sun-dried grapes, aged at least two years in oak.', 'src': [ASS8, SAN8]},
    'grapes': {'text': 'Dry Santorini has at least 75% Assyrtiko; the rest is Aidani and Athiri. Vinsanto has at least 51% Assyrtiko.', 'src': [SAN8]},
    'levels': {'text': 'No vineyard ranking. Réserve means at least one year of ageing and Grande Réserve at least two, partly in oak barrels.', 'src': [SAN8]},
    'area': {'text': 'A dry, windy volcanic island where vines have grown for at least 3,500 years. Growers weave the vines into low baskets, so the grapes hide from the wind inside.', 'src': [SAN8, WOG8('regions/santorini', 'Santorini')]},
    'decant': NA('Not available: no checked source gives decanting advice for Santorini.'),
    'age': {'text': 'Five to ten years, sometimes much longer; it gains ripe fruit and honey. The sweet wines keep almost for ever, says Wines of Greece.', 'src': [ASS8]},
    'food': {'text': 'Grilled fish and seafood above all.', 'src': [ASS8]},
    'try': [{'id': 'gr-plagies-melitona', 'why': 'Assyrtiko in a northern Greek blend'}, {'id': 'gr-chandakas-candia', 'why': 'Assyrtiko and Vidiano whites from Crete'}, {'id': 'gr-kyklades', 'why': 'The regional wine of the Cyclades, the islands around it'}],
    'producers': NO_TIERS8('Santorini'),
})
# ---- Batch 8, chunk 3: Nemea, Naoussa, Crete ----
NEM8, NAO8, CRE8 = EU8('10693', 'PDO-GR-A1573 (Nemea)'), EU8('11098', 'PDO-GR-A1610 (Naoussa)'), EU8('11872', 'PGI-GR-A1605 (Crete)')
WON8 = lambda page, title: S5(f'https://www.winesofnaoussa.com/en/{page}.html', title, 'Winemakers and Winegrowers Association of Naoussa')
WOC8 = lambda path, title: S5(f'https://www.winesofcrete.gr/{path}/', title, 'Wines of Crete (Winemakers’ Network of Crete)')
C['gr-nemea'] = {
    'checked': '2026-12-22',
    'wine': 'Nemea reds', 'colour': 'Red: mostly dry, some sweet', 'grape': 'Agiorgitiko',
    'say': [{'text': 'Nemea', 'ipa': '/neˈme.a/', 'easy': 'neh-MEH-ah', 'src': [WIKT5('Νεμέα')]}],
    'taste': {'text': 'Fresh red fruit, above all redcurrant. Oak-aged wines turn to plum jam and fig, with pepper and clove. Soft and rich, with gentle tannins.', 'src': [NEM8, WOG8('varieties/agiorgitiko', 'Agiorgitiko')]},
    'style': {'text': 'From juicy young reds to deep, firm ones aged in oak. Rare sweet versions are fortified or made from dried grapes.', 'src': [NEM8, WOG8('varieties/agiorgitiko', 'Agiorgitiko')]},
    'grapes': {'text': 'Only Agiorgitiko. Nemea has 7,400 acres of it, about 3,000 ha.', 'src': [NEM8, WOG8('regions/corinthia', 'Corinthia')]},
    'levels': {'text': 'No vineyard ranking. Réserve means at least two years of ageing and Grande Réserve at least four, partly in oak barrels.', 'src': [NEM8]},
    'area': {'text': 'The largest Greek zone for protected wines, in the north-east of the Peloponnese. Vines climb from a warm plain to cool mountain slopes at about 850 m, so styles differ a lot.', 'src': [NEM8, WOG8('regions/corinthia', 'Corinthia')]},
    'temp': RED_TEMP, 'glass': RED_GLASS, 'decant': NA('Not available: no checked source gives decanting advice for Nemea.'),
    'age': {'text': 'Wines with a short time in oak keep for about five years; the most structured ones keep longer.', 'src': [WOG8('varieties/agiorgitiko', 'Agiorgitiko')]},
    'food': {'text': 'A flexible red for a wide range of dishes and for shared, family-style meals. The checked sources name no single classic dish.', 'src': [WOG8('varieties/agiorgitiko', 'Agiorgitiko'), WOG8('greek-wine-modern-gastronomy', 'Greek Wine & Modern Gastronomy')]},
    'try': [{'id': 'gr-argolida', 'why': 'Agiorgitiko from the region next door'}, {'id': 'gr-naousa', 'why': 'Greece’s other great red, firmer and sharper'}, {'id': 'gr-dafnes', 'why': 'Reds from Crete, dry or sweet from sun-dried grapes'}],
    'producers': NO_TIERS8('Nemea'),
}
C['gr-naousa'] = {
    'checked': '2026-12-22',
    'wine': 'Naoussa reds', 'colour': 'Red: mostly dry', 'grape': 'Xinomavro',
    'say': [{'text': 'Naoussa', 'ipa': '/ˈnausa/', 'easy': 'NAH-oo-sah', 'src': [WIKT5('Νάουσα')]}],
    'taste': {'text': 'Sour cherry, strawberry, tomato and olive, with spice. High acidity and firm, grippy tannins. With age: dried fruit, mushroom and truffle.', 'src': [WON8('xinomavro', 'Xinomavro: the grape of Naoussa PDO'), NAO8]},
    'style': {'text': 'Pale in colour but strong in structure. Some cellars pick early and age the wine long in barrel; others go for riper fruit, deeper colour and softer tannins.', 'src': [WON8('xinomavro', 'Xinomavro: the grape of Naoussa PDO')]},
    'grapes': {'text': 'Only Xinomavro.', 'src': [NAO8]},
    'levels': {'text': 'No official vineyard ranking. Réserve means at least two years of ageing and Grande Réserve at least four, partly in oak barrels.', 'src': [NAO8, WON8('region', 'The Naoussa PDO zone')]},
    'area': {'text': 'About 500 ha in northern Greece, on the lower slopes of Mount Vermio, mostly at 150–400 m. The mountain keeps summers mild, so grapes ripen slowly and are picked from mid-September through October.', 'src': [WON8('region', 'The Naoussa PDO zone')]},
    'temp': RED_TEMP, 'glass': RED_GLASS, 'decant': NA('Not available: no checked source gives decanting advice for Naoussa.'),
    'age': {'text': 'Well-made wines can develop for decades.', 'src': [WON8('xinomavro', 'Xinomavro: the grape of Naoussa PDO')]},
    'food': {'text': 'Roast lamb is the classic. Also moussaka, grilled meat, pork, mushrooms, aubergine and dishes in tomato sauce.', 'src': [WON8('xinomavro', 'Xinomavro: the grape of Naoussa PDO')]},
    'foods': ['meat', 'pork'],
    'try': [{'id': 'gr-amyntaio', 'why': 'Xinomavro from a higher, cooler place, also rosé and sparkling'}, {'id': 'gr-goumenissa', 'why': 'Xinomavro blended with Negoska'}, {'id': 'gr-rapsani', 'why': 'A Xinomavro blend from the slopes of Mount Olympus'}],
    'producers': NO_TIERS8('Naoussa'),
}
C['gr-kriti'] = {
    'checked': '2026-12-22',
    'wine': 'Cretan whites, reds and rosés', 'colour': 'White, red and rosé; dry to sweet', 'grape': 'Vidiano, Vilana, Kotsifali',
    'say': [{'text': 'Crete', 'ipa': '/ˈkɹiːt/', 'easy': 'kreet', 'src': [WIKT5('Crete')]}, {'text': 'Κρήτη (Kriti)', 'ipa': '/ˈkri.ti/', 'easy': 'KREE-tee', 'src': [WIKT5('Κρήτη')]}],
    'taste': {'text': 'Whites: flowers, citrus and fresh fruit. Reds: plum, redcurrant and sweet spice, round and lively. Rosés: strawberry, cherry and rose.', 'src': [CRE8]},
    'style': {'text': 'A wide family of wines, from light and dry to sweet, made from local grapes alone or blended with international ones.', 'src': [CRE8, WOC8('en/crete/pgi-crete', 'P.G.I. Crete')]},
    'grapes': {'text': 'Whites from Vidiano, Vilana, Thrapsathiri, Dafni and Plyto; reds from Kotsifali, Liatiko, Mandilaria and Romeiko. International grapes such as Syrah and Cabernet Sauvignon are allowed too.', 'src': [CRE8, WOC8('en/crete/pgi-crete', 'P.G.I. Crete')]},
    'levels': {'text': 'A regional wine name (PGI) for the whole island. Smaller places such as Peza, Archanes, Dafnes and Siteia have protected names of their own with stricter rules.', 'src': [WOC8('en/crete/pgi-crete', 'P.G.I. Crete'), CRE8]},
    'area': {'text': 'The largest and southernmost Greek island, hot, dry and sunny. Most vineyards lie on the north side, where sea winds cool them, some as high as 1,000 m.', 'src': [CRE8, WOG8('regions/crete', 'Crete'), WOC8('en/crete/pgi-crete', 'P.G.I. Crete')]},
    'temp': {'text': 'General guide: 10–12 °C for lively whites, 12–14 °C for fuller whites, 16–17 °C for reds.', 'general': True, 'src': [BIVB_TEMP]}, 'glass': NO_GLASS,
    'decant': NA('Not available: no checked source gives decanting advice for Cretan wines.'),
    'age': {'text': 'Vidiano whites are thought to keep five years or more. The checked sources give no figure for the other wines.', 'src': [WOG8('varieties/vidiano', 'Vidiano')]},
    'food': {'text': 'Vidiano whites suit seafood pasta and charcoal-grilled fish. The checked sources name no dishes for the reds.', 'src': [WOG8('varieties/vidiano', 'Vidiano')]},
    'foods': ['seafood'],
    'try': [{'id': 'gr-chandakas-candia', 'why': 'Protected wines from around Heraklion, with Vidiano and Vilana'}, {'id': 'gr-dafnes', 'why': 'Reds from the local Liatiko'}, {'id': 'gr-santorini', 'why': 'Dry Assyrtiko from the volcanic island to the north'}],
    'producers': NO_TIERS8('Crete'),
}
# ---- Batch 9 (22 Dec 2026): United States, from the state and AVA wine bodies and the Federal Register ----
SVV9 = lambda path, title: S5(f'https://sonomavalleywine.com/{path}/', title, 'Sonoma Valley Vintners & Growers Alliance')
SCV9 = S5('https://sonomawine.com/sonoma-county-wine/', 'Sonoma County wine: grapes and styles', 'Sonoma County Vintners')
PASO9 = lambda path, title: S5(f'https://pasowine.com/{path}/', title, 'Paso Robles Wine Country Alliance')
OWB9 = lambda path, title: S5(f'https://www.oregonwine.org/discover/{path}/', title, 'Oregon Wine Board')
FR9 = lambda day, cite, td: S5(f'https://www.govinfo.gov/content/pkg/FR-{day}/pdf/FR-{day}.pdf', f'{td}, {cite}', 'Federal Register (US Government Publishing Office, govinfo.gov)')
AVA9 = S5('https://www.govinfo.gov/content/pkg/CFR-2025-title27-vol1/xml/CFR-2025-title27-vol1-sec4-25.xml', '27 CFR § 4.25 Appellations of origin', 'TTB, Code of Federal Regulations (govinfo.gov)')
MIX_TEMP9 = {'text': 'General guide: 10–12 °C for lively whites, 12–14 °C for fuller whites, 16–17 °C for reds.', 'general': True, 'src': [BIVB_TEMP]}
MIX_GLASS9 = {'text': 'General guidance: a stemmed glass that closes in at the top, with a wide bowl for reds and a narrower one for whites; fill it to about a third.', 'general': True, 'src': [BIVB_GLASS]}
NO_DEC9 = lambda name: NA(f'Not available: no checked source gives decanting advice for {name}.')
NO_AGE9 = lambda name: NA(f'Not available: no checked source says how long wines from {name} keep.')

C['us-sonoma-valley'] = {
    'checked': '2026-12-22',
    'wine': 'Sonoma Valley Chardonnay, Pinot Noir and Cabernet Sauvignon', 'colour': 'White and red', 'grape': 'Chardonnay, Pinot Noir, Cabernet Sauvignon',
    'say': [{'text': 'Sonoma', 'na': 'Not available: Wiktionary has no pronunciation for Sonoma, and the wine bodies give none.', 'src': [WIKT5('Sonoma')]}],
    'taste': {'text': 'Chardonnay: baked apple, pear and lemon, from crisp to creamy. Pinot Noir: red and black cherry, strawberry and a hint of earth. Cabernet Sauvignon: blackcurrant, anise and cedar.', 'src': [SCV9]},
    'style': {'text': 'Described for Sonoma County as a whole: Chardonnay often has toasty, spicy oak; Pinot Noir is elegant but can be surprisingly structured; Cabernet Sauvignon is concentrated and structured. In the valley itself, Cabernet does best on the hillsides and Pinot Noir and Chardonnay in the cool south.', 'src': [SCV9, SVV9('region', 'Region')]},
    'grapes': {'text': 'Dozens are grown. Chardonnay, Pinot Noir, Cabernet Sauvignon and Merlot are the most notable. Old Zinfandel stands on Moon Mountain, at the historic Monte Rosso vineyard.', 'src': [SVV9('region', 'Region')]},
    'levels': {'text': 'One official wine area (AVA), with smaller ones inside or overlapping it: Bennett Valley, Los Carneros, Moon Mountain District and Sonoma Mountain. An AVA says where the grapes grew, not how good the wine is.', 'src': [SVV9('region', 'Region'), AVA9]},
    'area': {'text': 'The “Valley of the Moon”, between the Sonoma Mountains and the Mayacamas. Cool air comes in from both ends, from the Pacific and from San Pablo Bay. More than 15 kinds of soil are farmed here.', 'src': [SVV9('region', 'Region')]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Sonoma Valley wines'),
    'age': {'text': 'Cabernet Sauvignon is often best after a few years. The checked sources give no figure for the other wines.', 'src': [SCV9]},
    'food': NA('Not available: the Sonoma wine bodies’ pages that were checked name no dishes.'),
    'try': [{'id': 'us-napa-valley', 'why': 'Cabernet Sauvignon from the other side of the Mayacamas'}, {'id': 'us-los-carneros', 'why': 'Cool-climate Chardonnay and Pinot Noir at the southern end'}, {'id': 'us-willamette-valley', 'why': 'Pinot noir from a cooler valley in Oregon'}],
    'producers': NO_TIERS8('Sonoma Valley'),
}
C['us-paso-robles'] = {
    'checked': '2026-12-22',
    'wine': 'Paso Robles Cabernet Sauvignon', 'colour': 'Mostly red', 'grape': 'Cabernet Sauvignon, Zinfandel, Syrah',
    'say': [{'text': 'Paso Robles', 'na': 'Not available: Wiktionary has no pronunciation for Paso Robles, and the wine alliance gives none.', 'src': [WIKT5('Paso_Robles')]}],
    'taste': NA('Not available: the Paso Robles wine alliance describes the land and the grapes, but no typical taste.'),
    'style': {'text': 'Many styles: single-grape reds, Bordeaux-style and Rhône-style blends, and blends of the area’s own that mix grapes freely. The alliance credits warm days, cool nights and a long season for balanced wines.', 'src': [PASO9('faq', 'FAQ')]},
    'grapes': {'text': 'Cabernet Sauvignon covers 39% of the vineyard, Merlot 14%, Syrah 9%, Zinfandel 8% and Chardonnay 5%. More than 60 grapes are grown. Zinfandel is called the area’s heritage grape.', 'src': [PASO9('paso-robles/varieties-produced', 'Varieties Produced'), PASO9('paso-robles/geography-climate', 'Geography & Climate')]},
    'levels': {'text': 'One official wine area (AVA) with eleven smaller ones inside it, such as Adelaida and Willow Creek. An AVA says where the grapes grew, not how good the wine is.', 'src': [PASO9('paso-robles/ava', 'AVA'), AVA9]},
    'area': {'text': 'Halfway between San Francisco and Los Angeles, behind the coastal mountains. More than 200 wineries and 40,000 acres (16,000 ha) of vines. Days are hot, nights are cool, and much of the soil is chalky.', 'src': [PASO9('paso-robles/geography-climate', 'Geography & Climate')]},
    'temp': RED_TEMP, 'glass': RED_GLASS, 'decant': NO_DEC9('Paso Robles wines'), 'age': NO_AGE9('Paso Robles'),
    'food': NA('Not available: the Paso Robles wine alliance’s pages that were checked name no dishes.'),
    'try': [{'id': 'us-napa-valley', 'why': 'California’s best-known Cabernet Sauvignon'}, {'id': 'us-lodi', 'why': 'California Zinfandel and Petite Sirah'}, {'id': 'fr-chateauneuf-du-pape', 'why': 'The classic home of Rhône blends'}],
    'producers': NO_TIERS8('Paso Robles'),
}
C['us-willamette-valley'] = {
    'checked': '2026-12-22',
    'wine': 'Willamette Valley Pinot noir', 'colour': 'Red; also white', 'grape': 'Pinot noir, Pinot gris, Chardonnay',
    'say': [{'text': 'Willamette', 'ipa': '/wɪˈlæmɪt/', 'easy': 'wil-LAM-it', 'src': [WIKT5('Willamette')]}],
    'taste': {'text': 'Pinot noir: red and black fruit with a spicy touch of cinnamon, sassafras or mint, fresh and lively. Pinot gris: lemon and light flowers.', 'src': [OWB9('oregon-wine-varieties', 'Oregon Wine Varieties')]},
    'style': {'text': 'As described for Oregon: Pinot noir is usually fresher, with higher acidity, and often more intensely fruity. Pinot gris runs from tangy and light to rich and full. Chardonnay runs from creamy to fresh and tart, with apple, lemon, peach or tropical fruit.', 'src': [OWB9('oregon-wine-varieties', 'Oregon Wine Varieties')]},
    'grapes': {'text': 'Pinot noir leads, followed by Pinot gris, Chardonnay and Riesling. In Oregon as a whole Pinot noir is 59% of the vineyard, Pinot gris 14% and Chardonnay 7%.', 'src': [OWB9('oregon-wine-varieties', 'Oregon Wine Varieties')]},
    'levels': {'text': 'One official wine area (AVA) with nine smaller ones directly inside it, such as Dundee Hills and Chehalem Mountains. Two more, Ribbon Ridge and Laurelwood District, lie inside Chehalem Mountains: eleven in all. An AVA says where the grapes grew, not how good the wine is.', 'src': [AVA9]},
    'area': {'text': 'A valley 150 miles (240 km) long between the Coast Range and the Cascades, with a mild climate and wet winters. It has more than 700 wineries.', 'src': [S5('https://www.oregonwine.org/regions/willamette-valley/', 'Willamette Valley', 'Oregon Wine Board'), FR9('1983-12-01', '48 FR 54220', 'T.D. ATF-162')]},
    'temp': {'text': 'General guide: 16–17 °C for reds, 10–12 °C for lively whites, 12–14 °C for fuller whites.', 'general': True, 'src': [BIVB_TEMP]}, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Willamette Valley wines'),
    'age': {'text': 'Oregon Pinot gris made in the Alsace style can age, says the Oregon Wine Board. The checked sources give no years, and no figure for Pinot noir.', 'src': [OWB9('oregon-wine-varieties', 'Oregon Wine Varieties')]},
    'food': {'text': 'Oregon Pinot noir with whole roast chicken and mushrooms; Pinot gris with sautéed sole; Chardonnay with seared scallops and cacio e pepe pasta.', 'src': [OWB9('wine-pairing-recipes', 'Wine Pairing Recipes')]},
    'foods': ['poultry', 'seafood', 'pasta'],
    'try': [{'id': 'us-dundee-hills', 'why': 'A smaller area inside the valley'}, {'id': 'fr-bourgogne', 'why': 'Pinot Noir and Chardonnay from Burgundy, the grapes’ classic home'}, {'id': 'nz-central-otago', 'why': 'New Zealand’s best-known Pinot Noir area'}],
    'producers': NO_TIERS8('Willamette Valley'),
}
WSW9 = lambda path, title: S5(f'https://www.washingtonwine.org/{path}/', title, 'Washington State Wine Commission')
WWV9 = lambda path, title: S5(f'https://www.wallawallawine.com/{path}/', title, 'Walla Walla Valley Wine Alliance')
NYS9 = lambda slug, name: S5(f'https://newyorkwines.org/wp-content/uploads/2023/08/NYW-One-Sheet-{slug}-M3-HR.pdf', f'{name} one-sheet', 'New York Wine & Grape Foundation')
NYP9 = S5('https://newyorkwines.org/how-to-pair-new-york-wines-holiday-feasts/', 'How to pair New York wines and holiday feasts', 'New York Wine & Grape Foundation')

C['us-columbia-valley'] = {
    'checked': '2026-12-22',
    'wine': 'Columbia Valley Cabernet Sauvignon and Riesling', 'colour': 'Red and white', 'grape': 'Cabernet Sauvignon, Merlot, Riesling',
    'say': [{'text': 'Columbia', 'ipa': '/kəˈlʌm.bi.ə/', 'easy': 'kuh-LUM-bee-uh', 'src': [WIKT5('Columbia')]}],
    'taste': {'text': 'Ripe, plush fruit with fresh acidity. That is how the state wine commission describes eastern Washington’s wines as a whole; it gives no flavours grape by grape for this area.', 'src': [WSW9('grapes-soil-sun', 'Grapes, Soil & Sun')]},
    'style': {'text': 'Long summer days, with up to 17 hours of sun, ripen the fruit. Nights are 35 to 47 °F (19 to 26 °C) cooler and keep the acidity. The commission calls the result a mixture of Old World and New World styles, with small differences from year to year.', 'src': [WSW9('grapes-soil-sun', 'Grapes, Soil & Sun'), WSW9('resource/columbia-valley-ava', 'Columbia Valley AVA')]},
    'grapes': {'text': 'The top grapes are Cabernet Sauvignon, Chardonnay, Merlot, Riesling and Syrah. Many vines grow on their own roots, which is rare in the wine world.', 'src': [WSW9('resource/columbia-valley-ava', 'Columbia Valley AVA')]},
    'levels': {'text': 'One very large official wine area (AVA). Most of Washington’s other AVAs, such as Yakima Valley, Red Mountain and Walla Walla Valley, lie inside it. An AVA says where the grapes grew, not how good the wine is.', 'src': [WSW9('resource/columbia-valley-ava', 'Columbia Valley AVA'), AVA9]},
    'area': {'text': 'A dry basin of 11 million acres (4.5 million ha) east of the Cascade Mountains, with a small part in Oregon. More than 99% of Washington’s European wine grapes grow here. Huge ice-age floods left the soils, over dark volcanic rock.', 'src': [WSW9('resource/columbia-valley-ava', 'Columbia Valley AVA')]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Columbia Valley wines'), 'age': NO_AGE9('Columbia Valley'),
    'food': NA('Not available: the Washington State Wine Commission’s pages that were checked name no dishes for this area.'),
    'try': [{'id': 'us-walla-walla-valley', 'why': 'A cooler, wetter valley inside it, best known for reds'}, {'id': 'us-napa-valley', 'why': 'California’s best-known Cabernet Sauvignon'}, {'id': 'us-finger-lakes', 'why': 'Riesling from the other side of the country'}],
    'producers': NO_TIERS8('Columbia Valley'),
}
C['us-walla-walla-valley'] = {
    'checked': '2026-12-22',
    'wine': 'Walla Walla Valley Cabernet Sauvignon and Syrah', 'colour': 'Mostly red', 'grape': 'Cabernet Sauvignon, Syrah, Merlot',
    'say': [{'text': 'Walla Walla', 'ipa': '/ˌwɒlə ˈwɒlə/', 'easy': 'WOL-uh WOL-uh', 'src': [WIKT5('Walla_Walla')]}],
    'taste': NA('Not available: the valley’s wine alliance says that taste changes with the soil, but gives no typical flavours.'),
    'style': {'text': 'Mostly red wines. The state wine commission says that wines from the stony south, the Blue Mountain foothills and the north of the valley are very different from each other.', 'src': [WSW9('resource/walla-walla-valley-ava', 'Walla Walla Valley AVA')]},
    'grapes': {'text': 'Cabernet Sauvignon is 36% of the vineyard, Syrah 18%, Merlot 16%, Cabernet Franc 7% and Malbec 4%.', 'src': [WWV9('media-kit', 'Media Kit')]},
    'levels': {'text': 'One official wine area (AVA), itself inside Columbia Valley. The Rocks District of Milton-Freewater is a smaller AVA within it. An AVA says where the grapes grew, not how good the wine is.', 'src': [WSW9('resource/walla-walla-valley-ava', 'Walla Walla Valley AVA'), AVA9]},
    'area': {'text': 'A valley on the border of Washington and Oregon, with more than 120 wineries. Its name means “many waters”. Rain rises from about 7 inches (180 mm) in the west to 22 inches (560 mm) near the Blue Mountains. In the south, dark river stones store the sun’s heat.', 'src': [WSW9('resource/walla-walla-valley-ava', 'Walla Walla Valley AVA'), WWV9('wine-region/about-the-ava', 'About the Appellation and Valley')]},
    'temp': RED_TEMP, 'glass': RED_GLASS, 'decant': NO_DEC9('Walla Walla Valley wines'), 'age': NO_AGE9('Walla Walla Valley'),
    'food': {'text': 'Winemakers’ own ideas: Syrah with blueberry and blue cheese burgers, Cabernet Sauvignon with a beet salad, a red blend with lamb ragù, and Cabernet Franc with gnocchi in red sauce.', 'src': [WWV9('the-walla-walla-way/recipes-for-success', 'Recipes for Success')]},
    'foods': ['meat', 'pasta', 'veg', 'cheese'],
    'try': [{'id': 'us-the-rocks-district-of-milton-freewater', 'why': 'The stony area inside the valley'}, {'id': 'fr-cornas', 'why': 'Syrah from its home, the northern Rhône'}, {'id': 'us-red-mountain', 'why': 'Another small Washington area inside Columbia Valley'}],
    'producers': NO_TIERS8('Walla Walla Valley'),
}
C['us-finger-lakes'] = {
    'checked': '2026-12-22',
    'wine': 'Finger Lakes Riesling', 'colour': 'White; also red', 'grape': 'Riesling, Chardonnay, Cabernet Franc',
    'say': [{'text': 'Finger Lakes', 'na': 'Not available: no checked source gives a pronunciation; it is said like the two English words.', 'src': [NYS9('Fingerlakes', 'Finger Lakes')]}],
    'taste': {'text': 'Riesling: fresh and aromatic, light to medium-bodied, with racy acidity. Cabernet Franc: light in colour and tannin, fruity or with a hint of bell pepper.', 'src': [NYS9('Fingerlakes', 'Finger Lakes')]},
    'style': {'text': 'Cool-climate wines, first of all Riesling, both still and sparkling. Cabernet Franc is the main red.', 'src': [NYS9('Fingerlakes', 'Finger Lakes'), NYP9]},
    'grapes': {'text': 'Among European grapes Riesling leads with 849 acres (344 ha), then Chardonnay with 351 and Cabernet Franc with 236. Pinot Noir and Gewürztraminer follow. Hybrids such as Cayuga White and Traminette were made for this climate or are at home in it.', 'src': [NYS9('Fingerlakes', 'Finger Lakes'), S5('https://newyorkwines.org/wp-content/uploads/2026/03/New-York-Wine-Reference-Guide-2026-v1.pdf', 'New York Wine Reference Guide 2026', 'New York Wine & Grape Foundation')]},
    'levels': {'text': 'One official wine area (AVA), with two smaller ones inside it: Cayuga Lake and Seneca Lake. An AVA says where the grapes grew, not how good the wine is.', 'src': [S5('https://newyorkwines.org/avas/', 'New York AVAs', 'New York Wine & Grape Foundation'), AVA9]},
    'area': {'text': 'Eleven long, narrow lakes in New York State. Their deep water keeps the slopes warmer in winter and cooler in summer. Seneca Lake is more than 600 feet (180 m) deep. There are 10,709 acres (4,334 ha) of vines.', 'src': [NYS9('Fingerlakes', 'Finger Lakes'), FR9('1982-09-01', '47 FR 38516', 'T.D. ATF-113')]},
    'temp': {'text': 'General guide: 10–12 °C for lively whites, 16–17 °C for reds. For Cabernet Franc, a New York wine shop advises 20 minutes in the refrigerator first.', 'general': True, 'src': [BIVB_TEMP, NYP9]}, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Finger Lakes wines'), 'age': NO_AGE9('the Finger Lakes'),
    'food': {'text': 'Dry Riesling with oysters, shrimp and other seafood. Cabernet Franc with black cod, turkey, pork tenderloin or stuffed mushrooms.', 'src': [NYP9]},
    'foods': ['seafood', 'poultry', 'pork', 'veg'],
    'try': [{'id': 'de-mosel', 'why': 'Light, fresh Riesling from Germany'}, {'id': 'us-seneca-lake', 'why': 'A smaller area inside the Finger Lakes'}, {'id': 'fr-chinon', 'why': 'Cabernet Franc from the Loire'}],
    'producers': NO_TIERS8('the Finger Lakes'),
}
THC9 = S5('https://texashillcountrywineries.org/pages/about-texas-wine', 'About Texas wine', 'Texas Hill Country Wineries')
WFT9 = lambda path, title: S5(f'https://texashillcountry.guides.winefolly.com/{path}', title, 'Wine Folly region guide, with Texas Hill Country Wineries', 'reliable')
MWT9 = lambda path, title: S5(f'https://monticellowinetrail.com/{path}', title, 'Monticello Wine Trail')
LIW9 = lambda path, title: S5(f'https://liwines.com/{path}/', title, 'Long Island Wine Country')

C['us-texas-hill-country'] = {
    'checked': '2026-12-22',
    'wine': 'Texas Hill Country Tempranillo', 'colour': 'Mostly red; also white', 'grape': 'Tempranillo, Cabernet Sauvignon, Viognier',
    'say': [{'text': 'Texas', 'ipa': '/ˈtɛk.səs/', 'easy': 'TEK-sus', 'src': [WIKT5('Texas')]}],
    'taste': {'text': 'Tempranillo: savoury, with cherry, plum, leather and tobacco. Viognier: honeysuckle, peach and apricot.', 'src': [WFT9('wines/', 'Wines')]},
    'style': {'text': 'Warm-climate wines, led by grapes from Spain, the Rhône and Italy. Tempranillo has bold tannins and is often aged in American or French oak. Viognier is the leading white, creamy with oak or crisp without.', 'src': [WFT9('wines/', 'Wines'), WFT9('', 'Overview')]},
    'grapes': {'text': 'Tempranillo is the most planted. Cabernet Sauvignon, Mourvèdre, Black Spanish, Sangiovese, Tannat and Viognier follow. Blanc du Bois belongs to the damper south-east of Texas, not to the Hill Country first of all.', 'src': [WFT9('wines/', 'Wines'), S5('https://www.txwines.org/texas-wine-grape-varieties/', 'Texas wine grape varieties', 'Texas Wine and Grape Growers Association')]},
    'levels': {'text': 'One very large official wine area (AVA), with two smaller ones inside it: Bell Mountain and Fredericksburg in the Texas Hill Country. An AVA says where the grapes grew, not how good the wine is.', 'src': [THC9, AVA9]},
    'area': {'text': 'Hills of limestone and granite west of Austin and north of San Antonio. The area measures about 9 million acres (3.6 million ha), but only about 2,000 acres (800 ha) are vines. More than 100 wineries work here.', 'src': [THC9, WFT9('', 'Overview')]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Texas Hill Country wines'), 'age': NO_AGE9('Texas Hill Country'),
    'food': NA('Not available: the pages of the Texas Hill Country wineries that were checked name no dishes.'),
    'try': [{'id': 'es-ribera-del-duero', 'why': 'Tempranillo from its home in Spain'}, {'id': 'us-texas-high-plains', 'why': 'The other big wine area of Texas'}, {'id': 'fr-condrieu', 'why': 'Viognier from its classic home, the northern Rhône'}],
    'producers': NO_TIERS8('Texas Hill Country'),
}
C['us-monticello'] = {
    'checked': '2026-12-22',
    'wine': 'Monticello Cabernet Franc', 'colour': 'Red and white', 'grape': 'Cabernet Franc',
    'say': [{'text': 'Monticello', 'ipa': '/ˌmɑntɨˈt͡ʃɛloʊ/', 'easy': 'mon-tuh-CHEL-oh', 'src': [WIKT5('Monticello')]}],
    'taste': NA('Not available: the Monticello Wine Trail’s pages that were checked describe no typical taste.'),
    'style': {'text': 'Dry reds and whites. Cabernet Franc stands out in the local prizes: it won both the 2026 Monticello Cup and the 2026 Virginia Governor’s Cup.', 'src': [MWT9('', 'Monticello Wine Trail news')]},
    'grapes': {'text': 'No checked source gives planted areas. Besides Cabernet Franc, prize-winning wines here came from Nebbiolo, Cabernet Sauvignon, Albariño and Roussanne, and from Bordeaux-style blends.', 'src': [MWT9('', 'Monticello Wine Trail news')]},
    'levels': {'text': 'One official wine area (AVA). An AVA says where the grapes grew, not how good the wine is.', 'src': [AVA9]},
    'area': {'text': 'Hills around Charlottesville, Virginia, at the foot of the Blue Ridge Mountains. More than 40 wineries belong to its wine trail.', 'src': [MWT9('', 'Monticello Wine Trail'), S5('https://www.govinfo.gov/content/pkg/FR-2018-12-14/pdf/2018-27125.pdf', 'T.D. TTB-154, 83 FR 64272', 'Federal Register (US Government Publishing Office, govinfo.gov)')]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Monticello wines'), 'age': NO_AGE9('Monticello'),
    'food': NA('Not available: the Monticello Wine Trail’s pages that were checked name no dishes.'),
    'try': [{'id': 'fr-chinon', 'why': 'Cabernet Franc from the Loire'}, {'id': 'us-long-island', 'why': 'Cabernet Franc and Merlot further up the East Coast'}, {'id': 'us-finger-lakes', 'why': 'Lighter Cabernet Franc from New York State'}],
    'producers': NO_TIERS8('Monticello'),
}
C['us-long-island'] = {
    'checked': '2026-12-22',
    'wine': 'Long Island Merlot', 'colour': 'Red and white', 'grape': 'Merlot, Chardonnay, Cabernet Franc',
    'say': [{'text': 'Long Island', 'ipa': '/ˌlɔŋ ˈaɪlənd/', 'easy': 'long EYE-lund', 'src': [WIKT5('Long_Island')]}],
    'taste': {'text': 'Merlot: black cherry, blackcurrant, blackberry, blueberry and plum, with earth and flowers. The wines are usually restrained, crisp and strong in aroma.', 'src': [NYS9('Long-Island', 'Long Island'), LIW9('trade', 'Trade')]},
    'style': {'text': 'Bordeaux-style reds built on Merlot, light to medium-bodied Chardonnay, light-coloured Cabernet Franc, and Sauvignon Blanc from grassy to fruity.', 'src': [NYS9('Long-Island', 'Long Island'), S5('https://newyorkwines.org/wp-content/uploads/2026/03/New-York-Wine-Reference-Guide-2026-v1.pdf', 'New York Wine Reference Guide 2026', 'New York Wine & Grape Foundation')]},
    'grapes': {'text': 'Almost only European grapes: Merlot with 658 acres (266 ha), Chardonnay 440 (178 ha), Cabernet Franc 215 (87 ha) and Cabernet Sauvignon 143 (58 ha). More than 25 grapes are grown.', 'src': [NYS9('Long-Island', 'Long Island'), LIW9('trade', 'Trade')]},
    'levels': {'text': 'One official wine area (AVA), with two smaller ones inside it: North Fork of Long Island and The Hamptons. An AVA says where the grapes grew, not how good the wine is.', 'src': [NYS9('Long-Island', 'Long Island'), AVA9]},
    'area': {'text': 'A long, low island east of New York City, between the Atlantic and Long Island Sound. The sea makes the climate mild, and the wine growers compare it with Bordeaux. Most vineyards lie on the sandy North Fork.', 'src': [LIW9('trade', 'Trade'), NYS9('Long-Island', 'Long Island')]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Long Island wines'), 'age': NO_AGE9('Long Island'),
    'food': NA('Not available: the Long Island wine bodies’ pages that were checked name no dishes.'),
    'try': [{'id': 'fr-pomerol', 'why': 'Merlot from its classic home, Bordeaux'}, {'id': 'us-north-fork-of-long-island', 'why': 'The smaller area with most of the vineyards'}, {'id': 'us-monticello', 'why': 'Another East Coast area known for Cabernet Franc'}],
    'producers': NO_TIERS8('Long Island'),
}
# ---- Batch 10 (Southern Hemisphere), 22 Dec 2026 ----
WOC10 = S5('https://www.winesofchile.org/winegrowing-regions/', 'Winegrowing Regions', 'Wines of Chile')
WOCF10 = S5('https://www.winesofchile.org/chilean-wine-and-mediterranean-diet-an-encounter-of-flavors-for-a-healthy-lifestyle/', 'Chilean wine and Mediterranean diet', 'Wines of Chile')
CTR10 = S5('https://chile.travel/en/blog/wine-tourism-in-chile-5-unmissable-valleys-to-discover-national-wine/', 'Wine tourism in Chile: 5 valleys', 'Chile Travel (Sernatur, national tourism service)')
CLD10 = S5('https://www.bcn.cl/leychile/navegar?idNorma=13601', 'Decreto 464 de 1994, consolidated text (in Spanish)', 'Biblioteca del Congreso Nacional de Chile (LeyChile)')

C['cl-valle-del-maipo'] = {
    'checked': '2026-12-22',
    'wine': 'Maipo Cabernet Sauvignon', 'colour': 'Red', 'grape': 'Cabernet Sauvignon, Merlot, Carménère',
    'say': [{'text': 'Maipo', 'ipa': '/ˈmaipo/', 'easy': 'MY-poh', 'src': [WIKT5('Maipo')]}],
    'taste': {'text': 'Cabernet Sauvignon: red fruit, blackcurrant and figs, with cocoa and truffle. Strong black fruit and a firm body.', 'src': [WOC10, WOCF10]},
    'style': {'text': 'Complex reds with well-structured tannins. Merlot, Syrah and Carménère do well here too.', 'src': [WOC10]},
    'grapes': {'text': 'Cabernet Sauvignon is the main grape. Merlot, Syrah and Carménère follow.', 'src': [WOC10]},
    'levels': {'text': 'One official wine area, with thirteen smaller ones inside it, such as Pirque, Puente Alto and Buin. The name says where the grapes grew, not how good the wine is.', 'src': [CLD10]},
    'area': {'text': 'The country around Santiago, from the foothills of the Andes to the coastal range. Summers are hot and dry, winters cold and wet.', 'src': [WOC10]},
    'temp': RED_TEMP, 'glass': RED_GLASS, 'decant': NO_DEC9('Maipo wines'), 'age': NO_AGE9('Maipo'),
    'food': {'text': 'Loin of lamb with rosemary.', 'src': [WOCF10]},
    'foods': ['meat'],
    'try': [{'id': 'cl-valle-de-colchagua', 'why': 'Another Chilean valley for red wine, with more Carménère'}, {'id': 'us-napa-valley', 'why': 'California’s best-known Cabernet Sauvignon'}, {'id': 'fr-pauillac', 'why': 'Cabernet Sauvignon in its home, Bordeaux'}],
    'producers': NO_TIERS8('Maipo'),
}
C['cl-valle-de-colchagua'] = {
    'checked': '2026-12-22',
    'wine': 'Colchagua Carménère and Cabernet Sauvignon', 'colour': 'Mostly red', 'grape': 'Carménère, Cabernet Sauvignon, Merlot',
    'say': [{'text': 'Colchagua', 'ipa': '/kolˈt͡ʃaɡwa/', 'easy': 'kol-CHAH-gwah', 'src': [WIKT5('Colchagua')]}],
    'taste': {'text': 'Carménère: red fruit, damp earth and spices, with soft tannins. Syrah is big, with black fruit.', 'src': [WOC10, WOCF10]},
    'style': {'text': 'Mostly reds with deep colour and a fresh side. The cool winds make the grapes ripen slowly, so they keep their acidity.', 'src': [WOC10]},
    'grapes': {'text': 'Above all Carménère, Cabernet Sauvignon and Merlot; also Syrah. White grapes are planted near the coast.', 'src': [WOC10]},
    'levels': {'text': 'One official wine area inside the Rapel Valley, with fourteen smaller ones inside it, such as Apalta and Santa Cruz. The name says where the grapes grew, not how good the wine is.', 'src': [CLD10]},
    'area': {'text': 'The southern half of the Rapel Valley, about 150 km south of Santiago. Breezes from the Pacific and winds from the Andes cool it.', 'src': [WOC10, CTR10]},
    'temp': RED_TEMP, 'glass': RED_GLASS, 'decant': NO_DEC9('Colchagua wines'),
    'age': {'text': 'Wines of Chile says that the reds keep very well, but gives no number of years.', 'src': [WOC10]},
    'food': {'text': 'Carménère goes with Chilean dishes, whose spices match its own. The checked pages name no dish for Colchagua alone.', 'src': [WOC10]},
    'try': [{'id': 'cl-valle-del-maipo', 'why': 'Chile’s best-known Cabernet Sauvignon'}, {'id': 'cl-valle-de-casablanca', 'why': 'For Chile’s cool-climate whites'}, {'id': 'fr-pomerol', 'why': 'Merlot in its home, Bordeaux'}],
    'producers': NO_TIERS8('Colchagua'),
}
C['cl-valle-de-casablanca'] = {
    'checked': '2026-12-22',
    'wine': 'Casablanca Sauvignon Blanc and Chardonnay', 'colour': 'Mostly white', 'grape': 'Sauvignon Blanc, Chardonnay, Pinot Noir',
    'say': [{'text': 'Casablanca', 'ipa': '/kæsəˈblæŋkə/', 'easy': 'kas-uh-BLANG-kuh', 'src': [WIKT5('Casablanca')]}],
    'taste': {'text': 'Sauvignon Blanc: citrus, green apple, crisp pear or pineapple, with a stony, steely edge.', 'src': [WOC10]},
    'style': {'text': 'Fresh, very aromatic whites, light in body and high in acidity. Merlot and Syrah grow on the warmer slopes.', 'src': [WOC10, WOCF10]},
    'grapes': {'text': 'Sauvignon Blanc and Chardonnay are the best known. Pinot Noir, Merlot and Syrah are grown too.', 'src': [WOC10]},
    'levels': {'text': 'One official wine area, with no smaller ones inside it. The name says where the grapes grew, not how good the wine is.', 'src': [CLD10]},
    'area': {'text': 'A cool valley between Santiago and Valparaíso. The Pacific sends in fog in the morning. The soils are old granite and clay.', 'src': [WOC10, CTR10]},
    'temp': WHITE_TEMP, 'glass': WHITE_GLASS, 'decant': NO_DEC9('Casablanca wines'), 'age': NO_AGE9('Casablanca'),
    'food': {'text': 'Sauvignon Blanc with ceviche of white fish or a Greek salad with feta; Chardonnay with oily fish.', 'src': [WOCF10, WOC10]},
    'foods': ['seafood', 'cheese'],
    'try': [{'id': 'nz-marlborough', 'why': 'The world’s best-known Sauvignon Blanc from a cool climate'}, {'id': 'fr-sancerre', 'why': 'Sauvignon Blanc from its home, the Loire'}, {'id': 'cl-valle-del-maipo', 'why': 'For Chile’s classic reds'}],
    'producers': NO_TIERS8('Casablanca'),
}

WOFA10 = lambda path, title: S5(f'https://blog.winesofargentina.com/{path}/', title, 'Wines of Argentina')
UCO10 = WOFA10('news/terroir-de-contrastes-valle-de-uco-y-pedernal-vs-este-de-mendoza-y-valle-de-tulum', 'Terroir of contrasts: Uco Valley and Pedernal')
MZA10 = S5('https://api.winesofargentina.org/uploads/web/regiones/cuyo/mendoza/pdf/bu/PROVINCE-MENDOZA-ENG.pdf', 'Province of Mendoza (INV figures, end of 2020)', 'Wines of Argentina')
NOR10 = S5('https://api.winesofargentina.org/uploads/web/regiones/norte/pdf/pdf-viejos/-NORTH-REGION-ENG.pdf', 'North Region (INV figures, end of 2021)', 'Wines of Argentina')
CAL10 = WOFA10('destacadas/the-calchaqui-valleys', 'The Calchaquí Valleys')
VAR10 = S5('https://winesofargentina.org/assets/pdf/en/varieties.pdf', 'Argentine grape varieties (INV figures, end of 2024)', 'Wines of Argentina')
TRV10 = S5('https://www.argentina.travel/en/activities/cafayate', 'Cafayate', 'Visit Argentina (national tourism board)')
INV10 = S5('https://www.argentina.gob.ar/sites/default/files/2022/04/i.g._y_d.o.c._de_la_republica_argentina.pdf', 'Indicaciones Geográficas y Denominaciones de Origen (in Spanish)', 'Instituto Nacional de Vitivinicultura (INV)')
WOSW10 = S5('https://www.wosa.co.za/The-Industry/Winegrowing-Areas/Winelands-of-South-Africa/', 'Winelands of South Africa: Swartland', 'Wines of South Africa (WOSA)')
SWS10 = S5('https://www.wosa.co.za/WOSA-News/Blogs/Cape-Chatter/Swartland-Shiraz/', 'Swartland Shiraz', 'Wines of South Africa (WOSA)')
SWC10 = S5('https://www.wosa.co.za/WOSA-News/Blogs/Cape-Chatter/-Reasons-Not-to-Shy-Away-from-Swartland-Chenin-Blanc/', 'Reasons not to shy away from Swartland Chenin Blanc', 'Wines of South Africa (WOSA)')

C['ar-valle-de-uco'] = {
    'checked': '2026-12-22',
    'wine': 'Uco Valley Malbec', 'colour': 'Mostly red', 'grape': 'Malbec, Chardonnay, Sauvignon Blanc',
    'say': [{'text': 'Valle de Uco', 'na': 'Wines of Argentina gives no pronunciation, and Wiktionary has no entry for Uco.', 'src': [UCO10]}],
    'taste': NA('Not available: the checked pages describe the style of the valley’s wines but name no flavours.'),
    'style': {'text': 'Fresh, lively wines. The cool air keeps the acidity while the fruit ripens. Malbec here stands out for its texture and boldness.', 'src': [UCO10]},
    'grapes': {'text': 'Malbec covers about half of the vineyard (15,701 ha at the end of 2020). Red grapes together make up 88%. Chardonnay and Sauvignon Blanc lead the whites.', 'src': [MZA10, UCO10]},
    'levels': {'text': 'One official wine area (I.G.) that covers three districts: Tupungato, Tunuyán and San Carlos. Smaller official areas, such as Paraje Altamira, lie inside it. The name says where the grapes grew, not how good the wine is.', 'src': [INV10, MZA10]},
    'area': {'text': 'A high desert valley at the foot of the Andes, south-west of the city of Mendoza. Vines grow from about 900 m, in places up to 1,600 m. It is the coolest part of Mendoza.', 'src': [UCO10]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Uco Valley wines'), 'age': NO_AGE9('the Uco Valley'),
    'food': NA('Not available: the checked pages name no dishes for the Uco Valley. The Mendoza page has a line for Malbec in general.'),
    'try': [{'id': 'ar-mendoza', 'why': 'The whole province, with Malbec in many styles'}, {'id': 'ar-salta', 'why': 'Malbec from even higher vineyards'}, {'id': 'fr-cahors', 'why': 'Malbec in its French home'}],
    'producers': NO_TIERS8('Uco Valley'),
}
C['ar-salta'] = {
    'checked': '2026-12-22',
    'wine': 'Salta Torrontés and Malbec', 'colour': 'White and red', 'grape': 'Torrontés Riojano, Malbec, Cabernet Sauvignon',
    'say': [{'text': 'Salta', 'ipa': '/ˈsalta/', 'easy': 'SAHL-tah', 'src': [WIKT5('Salta')]}],
    'taste': {'text': 'Torrontés: rose, jasmine and geranium, fresh and usually dry. Reds: black fruit, black olives, herbs and spice, with strong tannins.', 'src': [VAR10, NOR10]},
    'style': {'text': 'Very scented whites and powerful, dark reds. Strong sun at this height gives the grapes thick skins. In recent years the reds have become fresher and more elegant.', 'src': [NOR10, CAL10]},
    'grapes': {'text': 'Malbec is the most planted grape. Torrontés Riojano, the emblem of the region, comes second, with 29% of the vineyard. Cabernet Sauvignon and Tannat follow.', 'src': [CAL10, NOR10]},
    'levels': {'text': 'One official wine area (I.G.), with four smaller ones inside it: Cafayate, Cachi, Molinos and San Carlos. The name says where the grapes grew, not how good the wine is.', 'src': [INV10]},
    'area': {'text': 'High valleys in the north-west of Argentina. Vineyards lie from 1,650 m around Cafayate up to 3,111 m near Cachi, among the highest in the world.', 'src': [NOR10]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Salta wines'), 'age': NO_AGE9('Salta'),
    'food': {'text': 'Torrontés with fish and seafood, the regional cooking of the north-west, and spicy Asian dishes. Local dishes include empanadas, humitas, tamales and locro, a thick stew.', 'src': [VAR10, TRV10]},
    'foods': ['seafood'],
    'try': [{'id': 'ar-valle-de-uco', 'why': 'High-altitude Malbec further south'}, {'id': 'ar-mendoza', 'why': 'Argentina’s largest wine region'}, {'id': 'fr-madiran', 'why': 'For Tannat, which Salta grows too'}],
    'producers': NO_TIERS8('Salta'),
}
C['za-swartland'] = {
    'checked': '2026-12-22',
    'wine': 'Swartland Shiraz and Chenin Blanc', 'colour': 'Red and white', 'grape': 'Shiraz, Chenin Blanc, Cabernet Sauvignon',
    'say': [{'text': 'Swartland', 'na': 'Wines of South Africa gives no pronunciation, and Wiktionary has no entry for it.', 'src': [WOSW10]}],
    'taste': {'text': 'Shiraz: flowers, dark spice and truffle, with a feeling of warm, red earth.', 'src': [SWS10]},
    'style': {'text': 'Scented, powerful Shiraz with firm but not harsh tannins. Chenin Blanc comes in many styles, from fresh to barrel-aged and sweet.', 'src': [SWS10, SWC10]},
    'grapes': {'text': 'Shiraz (1,624 ha) is the most planted red, ahead of Cabernet Sauvignon (1,365 ha). Chenin Blanc (2,488 ha) leads the whites. Pinotage, Chardonnay and Sauvignon Blanc are grown too.', 'src': [SWS10, SWC10, WOSW10]},
    'levels': {'text': 'An official wine district, with eight smaller wards inside it, such as Malmesbury, Paardeberg and Riebeekberg. The name says where the grapes grew, not how good the wine is.', 'src': [WOSW10]},
    'area': {'text': 'Mostly hot hills in the Coastal Region of the Western Cape, cooled in part by the Atlantic. The name means “the black land”, after the dark bushes on the hills. Many vines grow as low bushes, which shade their own grapes.', 'src': [WOSW10, SWC10, SWS10]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Swartland wines'),
    'age': {'text': 'Shiraz can be enjoyed young, but has the structure to mature. The checked sources give no years.', 'src': [SWS10]},
    'food': NA('Not available: the checked pages of Wines of South Africa name no dishes for Swartland.'),
    'try': [{'id': 'za-stellenbosch', 'why': 'South Africa’s best-known area for Cabernet Sauvignon'}, {'id': 'fr-vouvray', 'why': 'Chenin Blanc in its home, the Loire'}, {'id': 'au-barossa-valley', 'why': 'Shiraz from another warm region'}],
    'producers': NO_TIERS8('Swartland'),
}

HVG10 = S5('https://www.australianwine.com/getcontentasset/8024fe22-9aac-4aa3-8a78-9e8cdc7bdd9d/2a6464f5-7547-4f96-aacf-a0c3da1718f8/awd_huntervalley_guide.pdf', 'Hunter Valley region guide', 'Wine Australia')
HVW10 = S5('https://www.winecountry.com.au/wine/winestyles', 'Wine styles', 'Hunter Valley Wine & Tourism Association')
MRG10 = S5('https://www.australianwine.com/getcontentasset/619e7027-6f9d-452e-9fbe-e4586d5f5808/2a6464f5-7547-4f96-aacf-a0c3da1718f8/awd_margaretriver_guide.pdf', 'Margaret River region guide', 'Wine Australia')
MRW10 = lambda path, title: S5(f'https://margaretriver.wine/{path}/', title, 'Margaret River Wine Association')
GIR10 = S5('https://wineaustralia.com/labelling/register-of-protected-gis-and-other-terms/geographical-indications', 'Register of Protected GIs', 'Wine Australia')
NZC10 = S5('https://www.nzwine.com/en/regions/centralotago/', 'Central Otago', 'New Zealand Winegrowers')
NZP10 = S5('https://www.nzwine.com/en/winestyles/pinot-noir/', 'Pinot Noir', 'New Zealand Winegrowers')
NZT10 = S5('https://www.nzwine.com/media/gjcpxwb5/new-zealand-wine-textbook.pdf', 'New Zealand Wine: a comprehensive guide', 'New Zealand Winegrowers')

C['au-hunter-valley'] = {
    'checked': '2026-12-22',
    'wine': 'Hunter Valley Semillon and Shiraz', 'colour': 'White and red', 'grape': 'Semillon, Shiraz, Chardonnay',
    'say': [{'text': 'Hunter', 'ipa': '/ˈhʌntɚ/', 'easy': 'HUN-ter', 'src': [WIKT5('Hunter')]}],
    'taste': {'text': 'Semillon: lemon and lime when young, honey and toast with age. Shiraz: red and dark berries and spice, turning earthy and leathery with age.', 'src': [HVW10, HVG10]},
    'style': {'text': 'Semillon is dry, light and very crisp, with only 10 to 11.5% alcohol and usually no oak. Shiraz is medium-bodied and savoury, with soft, fine tannins.', 'src': [HVG10, HVW10]},
    'grapes': {'text': 'Semillon, Shiraz and Chardonnay lead. Verdelho and Tempranillo follow, and growers are trying others, such as Fiano and Vermentino.', 'src': [HVG10, HVW10]},
    'levels': {'text': 'An official wine zone with smaller areas inside it, such as Hunter, Pokolbin and Broke Fordwich. The name says where the grapes grew, not how good the wine is.', 'src': [GIR10]},
    'area': {'text': 'A warm, humid valley about 160 km north of Sydney, with some of Australia’s oldest vineyards. Some Shiraz vines date from 1867.', 'src': [HVG10]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Hunter Valley wines'),
    'age': {'text': 'Semillon changes after about five years, and the best keep for well over 20. Good Shiraz can age for decades.', 'src': [HVG10, HVW10]},
    'food': {'text': 'Semillon with seafood: white fish, prawns, crab or lobster.', 'src': [HVW10]},
    'foods': ['seafood'],
    'try': [{'id': 'au-margaret-river', 'why': 'Semillon blended with Sauvignon Blanc, on the other side of Australia'}, {'id': 'au-barossa-valley', 'why': 'Bigger, bolder Shiraz'}, {'id': 'fr-pessac-leognan', 'why': 'Dry white Bordeaux, where Sémillon also grows'}],
    'producers': NO_TIERS8('Hunter Valley'),
}
C['au-margaret-river'] = {
    'checked': '2026-12-22',
    'wine': 'Margaret River Cabernet Sauvignon and Chardonnay', 'colour': 'Red and white', 'grape': 'Cabernet Sauvignon, Chardonnay, Sauvignon Blanc',
    'say': [{'text': 'Margaret', 'ipa': '/ˈmɑːɡɹɪt/', 'easy': 'MAR-grit', 'src': [WIKT5('Margaret')]}],
    'taste': {'text': 'Cabernet Sauvignon: blackcurrant, redcurrant, bay leaf and dried herbs. Semillon with Sauvignon Blanc: gooseberry, passion fruit, lemon and grass.', 'src': [MRG10]},
    'style': {'text': 'Elegant, refined wines. Cabernet Sauvignon is balanced, with clear tannins. Chardonnay is rich in fruit but fresh, with savoury notes from oak barrels.', 'src': [MRG10]},
    'grapes': {'text': 'Cabernet Sauvignon and Sauvignon Blanc each gave about 20% of the harvest from 2015 to 2019. Chardonnay, Semillon and Shiraz followed. White blends of Semillon and Sauvignon Blanc are a local speciality.', 'src': [MRG10]},
    'levels': {'text': 'One official wine region. The name says where the grapes grew, not how good the wine is.', 'src': [GIR10]},
    'area': {'text': 'A strip of coast in the far south-west of Australia, about 230 km from Perth, with ocean on three sides. Sea breezes keep it mild. Winters are wet and summers dry.', 'src': [MRW10('climate', 'Climate'), MRG10]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Margaret River wines'),
    'age': {'text': 'Cabernet Sauvignon is suited to long cellaring. Unoaked white blends are made to drink young. The checked guide gives no years.', 'src': [MRG10]},
    'food': NA('Not available: Wine Australia’s guide says that the white blends go very well with food, but names no dishes.'),
    'try': [{'id': 'au-hunter-valley', 'why': 'Semillon on its own, light and crisp'}, {'id': 'fr-pauillac', 'why': 'Cabernet Sauvignon in its home, Bordeaux'}, {'id': 'us-napa-valley', 'why': 'California’s best-known Cabernet Sauvignon'}],
    'producers': NO_TIERS8('Margaret River'),
}
C['nz-central-otago'] = {
    'checked': '2026-12-22',
    'wine': 'Central Otago Pinot Noir', 'colour': 'Mostly red', 'grape': 'Pinot Noir, Pinot Gris, Riesling',
    'say': [{'text': 'Otago', 'ipa': '/əˈtɑːɡəʊ/', 'easy': 'uh-TAH-goh', 'src': [WIKT5('Otago')]}],
    'taste': {'text': 'Pinot Noir: raspberry, strawberry and fresh herbs from cool Gibbston; cherry and darker fruit from warmer Bannockburn; a touch of dried thyme from Alexandra.', 'src': [NZP10]},
    'style': {'text': 'Scented, silky Pinot Noir with plenty of fruit and a firm frame. The whites are fresh and vivid.', 'src': [NZC10]},
    'grapes': {'text': 'Pinot Noir is by far the main grape: 1,765 of 2,163 ha. Pinot Gris, Riesling and Chardonnay lead the whites.', 'src': [NZT10, NZC10]},
    'levels': {'text': 'One registered wine area. Bannockburn, inside it, is registered too. The name says where the grapes grew, not how good the wine is.', 'src': [S5('https://www.iponz.govt.nz/get-ip/geographical-indications/register/downloadExport', 'Geographical Indications Register', 'Intellectual Property Office of New Zealand (IPONZ)')]},
    'area': {'text': 'High country among mountains and lakes on the South Island, one of the most southerly wine regions in the world. Summers are hot and short, nights cold.', 'src': [NZT10]},
    'temp': {'text': 'About 15 °C for New Zealand Pinot Noir.', 'src': [NZP10]},
    'glass': {'text': 'A large, round glass, which collects the scent of Pinot Noir.', 'src': [NZP10]},
    'decant': NO_DEC9('Central Otago wines'),
    'age': {'text': 'New Zealand Pinot Noir is best after 2 to 5 years.', 'src': [NZP10]},
    'food': {'text': 'Pinot Noir with salmon, chicken, duck, quail or turkey; also with pork, veal, lamb or venison.', 'src': [NZP10]},
    'foods': ['seafood', 'poultry', 'pork', 'meat'],
    'try': [{'id': 'fr-bourgogne', 'why': 'Pinot Noir in its classic home'}, {'id': 'us-willamette-valley', 'why': 'Oregon’s cool-climate Pinot noir'}, {'id': 'nz-marlborough', 'why': 'For New Zealand’s famous Sauvignon Blanc'}],
    'producers': NO_TIERS8('Central Otago'),
}

# ---- Batch 11: Spain and Italy, second round (2026-12-22) ----
from batch11_spain_italy import RU_PC, RU_H, CA_PC, MO_PC, MO_H, MO_I
RU_V11 = S5('https://dorueda.com/vinos/blancos/verdejo/', 'Vino Verdejo (in Spanish)', 'Consejo Regulador DO Rueda')
RU_W11 = S5('https://dorueda.com/vinos/', 'Nuestros vinos (in Spanish)', 'Consejo Regulador DO Rueda')
CAV11 = lambda path, title: S5(f'https://www.cava.wine/en/{path}/', title, 'Consejo Regulador DOP Cava')
CA_G11, CA_GR11 = CAV11('categories-types/cava-de-guarda', 'Cava de Guarda'), CAV11('categories-types/cava-gran-reserva', 'Cava Gran Reserva')
CA_S11, CA_T11 = CAV11('categories-types/serving-storing', 'Serving and storing Cava'), CAV11('categories-types', 'Categories and types of Cava')
MO_V11 = S5('https://www.domontsant.com/vinyes-vins/', 'Vinyes i vins (in Catalan)', 'Consell Regulador DO Montsant')
ICEX11 = lambda path, title: S5(f'https://www.foodswinesfromspain.com/en/{path}', title, 'Foods and Wines from Spain (ICEX)')
MO_X11 = ICEX11('wine/regions/the-mediterranean-coast/montsant-do', 'Montsant DO')
BBQ11 = ICEX11('food/articles/2026/January/bbqs-aren-t-just-for-summer--grilling-and-chilling-with-a-spanis', 'BBQs Aren’t Just for Summer')
CHO11 = ICEX11('food/articles/2026/march/say-it-with-chocolate-and-wine---romantic-pairings-from-spain', 'Spanish chocolate and wine')
TAULA11 = S5('https://incavi.gencat.cat/content/dam/incavi/home/coneix-el-vi-catal%C3%A0/llibres-divulgatius/a-taula-vins-catalans.pdf', 'A taula! Vins catalans, guide for restaurants (in Catalan)', 'Institut Català de la Vinya i el Vi')
PROD11 = lambda name: {'tiers': [], 'note': f'Tiers not given: no official ranking of {name} estates exists. Any names under “Producers to know” are unranked.'}

C['es-rueda'] = {
    'checked': '2026-12-22',
    'wine': 'Rueda', 'colour': 'Mostly white; also sparkling, rosé, red and strong wines', 'grape': 'Verdejo, Sauvignon Blanc, Viura',
    'say': [{'text': 'Rueda', 'ipa': '/ˈrweda/', 'easy': 'RWEH-dah', 'src': [WIKT5('rueda')]}],
    'taste': {'text': 'Verdejo: pear, apple and tropical fruit, with aniseed and wild herbs. Fresh, with a light bitter finish.', 'src': [RU_V11]},
    'style': {'text': 'Fresh, dry white wine with some body. Most is sold young; some is fermented or aged in oak. Two old styles survive: golden Dorado and pale, dry Pálido, both strong wines.', 'src': [RU_PC, RU_W11]},
    'grapes': {'text': 'Verdejo is the local grape and the heart of the region. Sauvignon Blanc, Viura, Chardonnay and Viognier are the other main white grapes. The main reds are Tempranillo and the rare Cenicienta.', 'src': [RU_PC]},
    'levels': {'text': 'A white Rueda needs at least 75% of the five main white grapes. “Gran Vino de Rueda” comes from vines more than 30 years old. A village name (“Vino de …”) needs 85% of the grapes from that village.', 'src': [RU_PC]},
    'area': {'text': 'A high, stony plain south of the river Duero, at 700 to 870 m, mostly in the province of Valladolid. Winters are long and cold, summers hot and dry, and nights cool.', 'src': [RU_PC]},
    'temp': {'text': '8–10 °C for Rueda Verdejo.', 'src': [RU_V11]},
    'glass': WHITE_GLASS,
    'decant': NO_DEC9('Rueda'), 'age': NO_AGE9('Rueda'),
    'food': {'text': 'Verdejo with shellfish, grilled fish, ceviche, sushi, anchovies, cheese or white meat.', 'src': [RU_V11]},
    'try': [{'id': 'es-rias-baixas', 'why': 'Spain’s other famous fresh white, from the Atlantic coast'}, {'id': 'fr-sancerre', 'why': 'Fresh, herbal Sauvignon Blanc from the Loire'}],
    'producers': PROD11('Rueda'),
}
C['es-cava'] = {
    'checked': '2026-12-22',
    'wine': 'Cava', 'colour': 'Sparkling: white or rosé', 'grape': 'Macabeo, Xarel·lo, Parellada',
    'say': [{'text': 'Cava', 'ipa': '/ˈkɑː.və/ (English)', 'easy': 'KAH-vuh', 'src': [WIKT5('cava')]}, {'text': 'Cava', 'ipa': '/ˈkaba/ (Spanish)', 'easy': 'KAH-bah', 'src': [WIKT5('cava')]}],
    'taste': {'text': 'Young Cava: green apple, pear, white flowers and citrus, with a trace of aniseed. Gran Reserva: baked apple, dried apricot, hazelnut, brioche and toast.', 'src': [CA_G11, CA_GR11]},
    'style': {'text': 'Sparkling wine made like Champagne, with a second fermentation in the bottle. Young Cava is light and crisp. Longer ageing makes it silkier and more complex. It runs from bone-dry Brut Nature to sweet Dulce.', 'src': [CA_G11, CA_GR11, CA_T11]},
    'grapes': {'text': 'Macabeo, Xarel·lo and Parellada make up about 85% of the grapes used. Chardonnay and Subirat Parent (Malvasía) are the other whites. The reds are Garnacha, Monastrell, Pinot Noir and Trepat.', 'src': [CA_PC]},
    'levels': {'text': 'By time in the bottle: Cava at least 9 months, Reserva 18, Gran Reserva 30, and Paraje Calificado 36. The last three form “Cava de Guarda Superior” and need organic vines at least 10 years old.', 'src': [CA_PC, CA_T11]},
    'area': {'text': 'Four separate zones, most of them in Catalonia around Barcelona; the others are the Ebro Valley, Requena and Almendralejo. The soils are mostly chalky, and the climate is Mediterranean.', 'src': [CA_PC]},
    'temp': {'text': '7–8 °C for young Cava; 10–12 °C for Gran Reserva.', 'src': [CA_G11, CA_GR11]},
    'glass': {'text': 'A tulip glass: the narrow base keeps the bubbles, the wider top lets the scent open. An aged Cava can take a wider glass.', 'src': [CA_S11]},
    'decant': NO_DEC9('Cava'),
    'age': {'text': 'Cava is ready to drink when it is sold. Store it at a steady, cool temperature, about 14 °C, away from light.', 'src': [CA_S11]},
    'food': {'text': 'Young Cava with appetisers, salads, light canapés, seafood, sushi or sea bass ceviche.', 'src': [CA_G11]},
    'try': [{'id': 'es-penedes', 'why': 'The heart of Cava country, with still and sparkling wines of its own'}, {'id': 'fr-champagne', 'why': 'The same method, in a cooler place with other grapes'}, {'id': 'it-franciacorta', 'why': 'Italy’s sparkling wine made by the same method'}],
    'producers': PROD11('Cava'),
}
C['es-montsant'] = {
    'checked': '2026-12-22',
    'wine': 'Montsant', 'colour': 'Mostly red', 'grape': 'Garnacha, Cariñena, Garnacha blanca',
    'say': [{'text': 'Montsant', 'na': 'The checked pages give no pronunciation, and Wiktionary has no entry for Montsant.', 'src': [MO_I]}],
    'taste': {'text': 'Red Garnacha: citrus fruit with balsamic and spicy notes. Cariñena: intense scent and fresh acidity. White Garnacha: honey and woodland.', 'src': [MO_V11]},
    'style': {'text': 'Full-bodied reds with a strong character, often from old vines. The whites can be silky, and there is an old tradition of sweet strong wines.', 'src': [MO_PC, MO_V11]},
    'grapes': {'text': 'Red Garnacha and Cariñena lead, with white Garnacha and Macabeo among the whites. Together these four fill more than 65% of the vineyards. Tempranillo, Syrah, Merlot and Cabernet Sauvignon are also grown.', 'src': [MO_V11]},
    'levels': {'text': 'The rule book sets no quality ladder. It covers red, white and rosé wine, whites fermented on their skins, and several strong wines, dry to sweet.', 'src': [MO_PC]},
    'area': {'text': 'A horseshoe of steep, rough hills around Priorat, in the south of Catalonia. Vines grow from 50 to 700 m, on chalky clay, granite sand or slate.', 'src': [MO_X11, MO_V11, MO_PC]},
    'temp': {'text': '14–16 °C for full-bodied reds: the Catalan wine institute’s guide.', 'general': True, 'src': [TAULA11]}, 'glass': RED_GLASS, 'decant': NO_DEC9('Montsant'), 'age': NO_AGE9('Montsant'),
    'food': {'text': 'Grilled spring onions or other vegetables with romesco, a tomato and nut sauce. Garnacha also goes with salted dark chocolate.', 'src': [BBQ11, CHO11]},
    'try': [{'id': 'es-priorat', 'why': 'The neighbour it surrounds, with the same red grapes on slate'}, {'id': 'fr-chateauneuf-du-pape', 'why': 'Another warm home of Garnacha (Grenache)'}],
    'producers': PROD11('Montsant'),
}

from batch11_spain_italy import VA_PC, VA_H, VA_T, GE_PC, GE_O, GE_D, GE_M, CO_PC, CO_D, CO_H, CO_I
VA_V11 = S5('https://dovaldeorras.gal/en/vinos/', 'Wines', 'Consejo Regulador DO Valdeorras')
GOD11 = ICEX11('wine/articles/2021/february/getting-to-know-the-grapes-godello', 'Getting to Know the Grapes: Godello')
TXF11 = ICEX11('wine/articles/2020/september/txakoli-spains-not-so-secret-weapon-for-food-wine-pairing', 'Txakoli and food')
TXR11 = ICEX11('wine/regions/green-spain/chacoli-de-guetaria-getariako-txakolina-txakoli-de-getaria-do', 'Getariako Txakolina DO')
CHILL11 = ICEX11('wine/news/2026/September/popular-chilled-spanish-red-wines-to-try', 'Popular chilled Spanish red wines')

C['es-valdeorras'] = {
    'checked': '2026-12-22',
    'wine': 'Valdeorras', 'colour': 'White and red', 'grape': 'Godello, Mencía',
    'say': [{'text': 'Valdeorras', 'ipa': '/baldeˈora̝s/ (Galician)', 'easy': 'bahl-deh-OH-rahs', 'src': [WIKT5('Valdeorras')]}],
    'taste': {'text': 'White Godello: clean fruit, good structure and fresh acidity, with a long finish. Red Mencía: strong scent of ripe red fruit and medium acidity.', 'src': [VA_PC]},
    'style': {'text': 'Dry whites with body as well as freshness, and balanced, fruity reds. Some are aged in oak. The rare Tostado is a sweet wine from dried grapes.', 'src': [VA_PC, VA_V11]},
    'grapes': {'text': 'Godello is the leading white grape and Mencía the main red. Other local grapes include white Loureira, Treixadura and Dona Branca, and red Merenzao, Brancellao, Sousón and Caíño tinto.', 'src': [VA_PC]},
    'levels': {'text': 'A wine called “Godello” is made from that grape alone; “Mencía” needs at least 85%. “Castes Nobres” needs at least 85% of the preferred local grapes.', 'src': [VA_PC]},
    'area': {'text': 'The eastern gateway to Galicia, in the province of Ourense. Vines grow on slopes and terraces of slate, granite and limestone above the river Sil, at 300 to 700 m.', 'src': [VA_PC, VA_T]},
    'temp': WHITE_TEMP, 'glass': WHITE_GLASS, 'decant': NO_DEC9('Valdeorras'), 'age': NO_AGE9('Valdeorras'),
    'food': {'text': 'Godello with seafood, with dishes made with lime or coriander, or with a rich cheese.', 'src': [GOD11]},
    'try': [{'id': 'es-bierzo', 'why': 'The next valley to the east, with the same two grapes'}, {'id': 'es-rias-baixas', 'why': 'Galicia’s fresh white from the coast'}],
    'producers': PROD11('Valdeorras'),
}
C['es-getariako-txakolina'] = {
    'checked': '2026-12-22',
    'wine': 'Txakoli (Txakolina)', 'colour': 'Mostly white; a little rosé and red', 'grape': 'Hondarrabi Zuri, Hondarrabi Beltza',
    'say': [{'text': 'Txakoli', 'ipa': '/t͡ʃakoˈli/ (Spanish)', 'easy': 'chah-koh-LEE', 'src': [WIKT5('txakoli')]}, {'text': 'Getaria', 'ipa': '/ɡetaɾia/ (Basque)', 'easy': 'geh-tah-ree-ah', 'src': [WIKT5('Getaria')]}],
    'taste': {'text': 'Lemon, lime and green fruit, with lively acidity and a light sparkle. Often a little salty, with a slightly bitter finish.', 'src': [GE_PC, TXF11]},
    'style': {'text': 'A light, fresh, low-alcohol white wine from the Basque coast, meant to be drunk young. Locally it is poured a little at a time into flat-bottomed tumblers and drunk before the sparkle fades.', 'src': [GE_PC, GE_M, TXR11]},
    'grapes': {'text': 'White Hondarrabi Zuri makes almost all the wine; Hondarrabi Beltza is the red grape. Petit Courbu, Gros Manseng, Riesling and Chardonnay are allowed in small amounts.', 'src': [GE_PC, GE_M]},
    'levels': {'text': 'The rule book sets no quality ladder. Labels may say “Fermentado en barrica” (fermented in barrel) or “Vendimia tardía” (late harvest).', 'src': [GE_PC]},
    'area': {'text': 'The Basque province of Gipuzkoa in northern Spain. About 90% of the 458 hectares lie near the coast, most of all around Getaria, Aia and Zarautz. It is mild and very wet, so the vines grow high on pergolas.', 'src': [GE_D, GE_M, GE_PC]},
    'temp': {'text': '6–10 °C.', 'src': [GE_M]},
    'glass': {'text': 'The wine council advises a wine glass, to enjoy all the scents. The local custom is a flat-bottomed tumbler.', 'src': [GE_M, TXR11]},
    'decant': NO_DEC9('Getariako Txakolina'),
    'age': {'text': 'The council describes it as a young wine. No checked source says how long it keeps.', 'src': [GE_M]},
    'food': {'text': 'Oysters, clams, grilled prawns, tuna and other fish; light tapas and snacks.', 'src': [TXF11, TXR11]},
    'try': [{'id': 'es-rias-baixas', 'why': 'Another fresh Atlantic white made for seafood'}, {'id': 'pt-vinho-verde', 'why': 'Light, fresh white, sometimes with a light sparkle'}, {'id': 'es-bizkaiko-txakolina', 'why': 'Txakoli from the province next door'}],
    'producers': PROD11('Getariako Txakolina'),
}
C['es-conca-de-barbera'] = {
    'checked': '2026-12-22',
    'wine': 'Conca de Barberà', 'colour': 'Red, white, rosé and sparkling', 'grape': 'Trepat, Macabeo, Parellada',
    'say': [{'text': 'Conca de Barberà', 'na': 'The checked pages give no pronunciation, and Wiktionary shows none for this name.', 'src': [WIKT5('Conca_de_Barber%C3%A0')]}],
    'taste': {'text': 'Red Trepat: red berries and spice, delicate and fresh. Rosés: light, fruity and fresh. Whites: light, with fine fruit scents.', 'src': [CO_I, CHILL11]},
    'style': {'text': 'Light, fresh wines with moderate alcohol. Reds aged in barrel have more body and a longer finish. Much of the fruit also goes into Cava.', 'src': [CO_I, ICEX11('wine/regions/the-mediterranean-coast/conca-de-barbera-do', 'Conca de Barberà DO')]},
    'grapes': {'text': 'Trepat, a red grape native to this area, leads. With white Macabeo and Parellada it fills 70% of the vineyards. Tempranillo (Ull de Llebre), Cabernet Sauvignon and Chardonnay follow.', 'src': [CO_I]},
    'levels': {'text': 'Red Crianza ages for 2 years, Reserva for 3 and Gran Reserva for 5, each with time in oak and in bottle.', 'src': [CO_PC]},
    'area': {'text': 'A basin ringed by mountains in southern Catalonia, between the coast and the inland plain. Vines grow at 350 to 900 m, mostly on chalky clay. Nights are cool, which keeps the wines fresh.', 'src': [CO_I]},
    'temp': {'text': 'Young red Trepat: around 14 °C, lightly chilled. Whites and rosés: 6–8 °C, the Catalan wine institute’s general guide.', 'src': [CHILL11, TAULA11]},
    'glass': RED_GLASS, 'decant': NO_DEC9('Conca de Barberà'), 'age': NO_AGE9('Conca de Barberà'),
    'food': {'text': 'Lightly chilled red Trepat with mixed paella or cold pickled skewers.', 'src': [CHILL11]},
    'try': [{'id': 'es-cava', 'why': 'Uses the same grapes, Trepat for rosé among them'}, {'id': 'es-montsant', 'why': 'Fuller Catalan reds to the south'}],
    'producers': PROD11('Conca de Barberà'),
}

from batch11_spain_italy import MF_PC, MF_D, SG_D, CV_PC, GA_PC, GA_D, GA_D2, GA_V, GA_LINK
TERRI11 = S5('https://terra.regione.sicilia.it/wp-content/uploads/2023/04/TERRITORI-VINI-DI-SICILIA-2023.pdf', 'Territori: vini di Sicilia (in Italian)', 'Regione Siciliana, Dipartimento dell’Agricoltura')
TERRA11 = S5('https://terra.regione.sicilia.it/cerasuolo-di-vittoria-docg-il-rosso-non-rosso-a-slow-wine-fair-2026/', 'Cerasuolo di Vittoria DOCG: il “rosso non rosso” (in Italian)', 'Terrà, Regione Siciliana')
LMR11 = S5('https://www.visitlmr.it/en/vini/gavi-o-cortese-di-gavi-docg', 'Gavi o Cortese di Gavi DOCG', 'Ente Turismo Langhe Monferrato Roero')

C['it-montefalco'] = {
    'checked': '2026-12-22',
    'wine': 'Montefalco Rosso', 'colour': 'Mostly red; also white', 'grape': 'Sangiovese, Sagrantino, Trebbiano Spoletino',
    'say': [{'text': 'Montefalco', 'na': 'The checked pages give no pronunciation, and Wiktionary shows none for this name.', 'src': [WIKT5('Montefalco')]}],
    'taste': {'text': 'Red: woodland fruit, raspberry and blueberry, with vanilla from the wood. Full and slightly tannic. White: yellow fruit, citrus and flowers, fresh and savoury.', 'src': [MF_PC]},
    'style': {'text': 'A dry red blend that joins structure and elegance. Montefalco Sagrantino, made on the same hills from Sagrantino alone, is a different wine with its own page.', 'src': [MF_D, SG_D]},
    'grapes': {'text': 'Red: 60–80% Sangiovese with 10–25% Sagrantino. White: at least 50% Trebbiano Spoletino, or at least 85% Grechetto for wines with that name.', 'src': [MF_PC]},
    'levels': {'text': 'Rosso ages for at least 18 months. Rosso Riserva ages for at least 30 months, 12 of them in wood.', 'src': [MF_PC]},
    'area': {'text': 'Hills in the centre of Umbria, around the town of Montefalco. Vines grow on chalky clay at 220 to 472 m. Summers are hot and winters fairly cold.', 'src': [MF_PC]},
    'temp': {'text': 'Red: 16 °C. White and Grechetto: 10 °C.', 'src': [MF_D]},
    'glass': RED_GLASS, 'decant': NO_DEC9('Montefalco'),
    'age': {'text': 'Red: 5 years or more if kept well. White and Grechetto: best young, up to 2 or 3 years.', 'src': [MF_PC]},
    'food': {'text': 'Red: stuffed pasta, steak, roast beef, medium-aged cheese, pizza. White: starters, risotto, fish, white meat, ham.', 'src': [MF_D]},
    'try': [{'id': 'it-montefalco-sagrantino', 'why': 'The powerful red from Sagrantino alone'}, {'id': 'it-chianti-classico', 'why': 'Also led by Sangiovese'}],
    'producers': PROD11('Montefalco'),
}
C['it-cerasuolo-di-vittoria'] = {
    'checked': '2026-12-22',
    'wine': 'Cerasuolo di Vittoria', 'colour': 'Red', 'grape': 'Nero d’Avola, Frappato',
    'say': [{'text': 'Vittoria', 'ipa': '/vitˈtɔ.rja/', 'easy': 'veet-TOR-yah', 'src': [WIKT5('Vittoria')]}],
    'taste': {'text': 'Strawberry, cherry and sour cherry, with flowers. Velvety and balanced, with a fruity finish.', 'src': [TERRI11, CV_PC]},
    'style': {'text': 'A dry, cherry-red wine. Nero d’Avola gives structure and Frappato gives floral scent. It is fresher than many other Sicilian reds.', 'src': [TERRA11, CV_PC]},
    'grapes': {'text': '50–70% Nero d’Avola and 30–50% Frappato, by the rules.', 'src': [CV_PC]},
    'levels': {'text': 'Cerasuolo di Vittoria may be sold from June of the year after the harvest. The Classico waits until the end of March of the second year.', 'src': [CV_PC]},
    'area': {'text': 'South-east Sicily, around the town of Vittoria, from the sea to the hills. It is hot and dry, with red earth over chalky rock.', 'src': [CV_PC]},
    'temp': {'text': 'The Sicilian region says that it can be drunk cooler than most reds, and suits summer. It gives no exact temperature.', 'src': [TERRA11]},
    'glass': RED_GLASS, 'decant': NO_DEC9('Cerasuolo di Vittoria'), 'age': NO_AGE9('Cerasuolo di Vittoria'),
    'food': {'na': 'No checked official source names dishes for Cerasuolo di Vittoria.', 'src': [CV_PC, TERRA11]},
    'try': [{'id': 'it-vittoria', 'why': 'Frappato or Nero d’Avola on its own, from the same area'}, {'id': 'it-eloro', 'why': 'The same two grapes, further east'}],
    'producers': PROD11('Cerasuolo di Vittoria'),
}
C['it-gavi'] = {
    'checked': '2026-12-22',
    'wine': 'Gavi (Cortese di Gavi)', 'colour': 'White', 'grape': 'Cortese',
    'say': [{'text': 'Gavi', 'ipa': '/ˈɡa.vi/', 'easy': 'GAH-vee', 'src': [WIKT5('Gavi')]}],
    'taste': {'text': 'Fresh fruit, white flowers, citrus and bitter almond. Dry, fresh and elegant. Older wines gain mineral scents.', 'src': [GA_D]},
    'style': {'text': 'A delicate, dry white wine. Most is still; there are also lightly sparkling and sparkling wines, and a fuller Riserva.', 'src': [GA_D, GA_PC]},
    'grapes': {'text': '100% Cortese, by the rules.', 'src': [GA_PC]},
    'levels': {'text': 'Riserva ages for at least 1 year, with 6 months in bottle. Sparkling Riserva ages for at least 2 years, with 18 months on its yeast.', 'src': [GA_PC]},
    'area': {'text': 'Hills in south-east Piedmont, in 11 towns around Gavi. Sea wind from Liguria meets the cold of the Apennines. Soils are red earth and white clay marl.', 'src': [GA_D, GA_V, GA_LINK]},
    'temp': {'text': 'Still Gavi: 12 °C. Lightly sparkling Gavi: 6–8 °C.', 'src': [LMR11]},
    'glass': WHITE_GLASS, 'decant': NO_DEC9('Gavi'),
    'age': {'text': 'The producers’ body calls the Riserva a long-lived white wine. No checked source gives a number of years.', 'src': [GA_D]},
    'food': {'text': 'Fish, white meat and vegetables; also thin egg pasta (tajarin) with truffles.', 'src': [LMR11, GA_D2]},
    'try': [{'id': 'it-colli-tortonesi', 'why': 'Hills nearby that also grow Cortese'}, {'id': 'it-cortese-dell-alto-monferrato', 'why': 'Another Piedmont wine from Cortese'}],
    'producers': PROD11('Gavi'),
}

# ---- Batch 12: Georgia, Lebanon, Hungary, Romania, Croatia ----
from batch12_east import KA_PC, AT_PC, GE_R, GE_Q, LB_H, LB_B, LB_D
WGUK12 = lambda path, title: S5(f'https://www.winesgeorgia.uk/{path}', title, 'Wines of Georgia (UK office)')
STY12 = WGUK12('wine-styles', 'Wine styles')
AMB12 = WGUK12('blog-summary/what-is-amber-wine-supposed-to-taste-like', 'What is amber wine supposed to taste like?')
GTR12 = lambda path, title: S5(f'https://georgia.travel/{path}', title, 'Georgian National Tourism Administration')
VWH12 = S5('https://wine.gov.ge/En/VarietyWhite', 'White grape varieties', 'National Wine Agency of Georgia')
VRE12 = S5('https://wine.gov.ge/En/VarietyRed', 'Red grape varieties', 'National Wine Agency of Georgia')
SFO12 = S5('https://www.fondazioneslowfood.com/en/ark-of-taste-slow-food/obeidi-grape/', 'Obeidi grape: Ark of Taste (in Italian)', 'Slow Food Foundation for Biodiversity')

C['ge-kakheti-kakhuri'] = {
    'checked': '2026-12-22',
    'wine': 'Kakheti (Kakhuri)', 'colour': 'Red, white, amber and rosé', 'grape': 'Saperavi, Rkatsiteli, Mtsvane Kakhuri',
    'say': [{'text': 'Kakheti', 'ipa': '/kəˈxɛti/ (English)', 'easy': 'kuh-KHEH-tee (kh as in Scottish “loch”)', 'src': [S5('https://en.wikipedia.org/wiki/Kakheti', 'Kakheti', 'Wikipedia', 'secondary')]}],
    'taste': {'text': 'Red: dark berries, liquorice and spice, full and velvety. White: delicate, with meadow flowers. Amber: dried apricot, quince, tea and walnut, with a grip like black tea.', 'src': [KA_PC, VRE12, AMB12]},
    'style': {'text': 'Georgia’s main wine region. Amber wine is its speciality: white grapes ferment with their skins in qvevri, clay jars buried in the ground. Fresh modern whites, deep reds and sweeter wines are made too.', 'src': [KA_PC, GE_Q, GE_R]},
    'grapes': {'text': 'Red Saperavi and white Rkatsiteli lead. Other local whites are Mtsvane Kakhuri, Kisi and Khikhvi.', 'src': [KA_PC, GE_R]},
    'levels': {'text': 'There is no quality ladder. Many smaller areas inside Kakheti have a protected name of their own, such as Tsinandali (white), Mukuzani (dry red) and Kindzmarauli (semi-sweet red).', 'src': [GE_R, VRE12]},
    'area': {'text': 'South-east Georgia, below the Caucasus mountains. Vines grow at 200 to 750 m in the valleys of the Alazani and Iori. Summers are hot and winters mild.', 'src': [KA_PC, GE_R]},
    'temp': {'text': 'Lighter amber wines: about 10–12 °C; fuller ones a little warmer. Sweeter reds: lightly chilled.', 'src': [AMB12, STY12]},
    'glass': {'text': 'For amber wine: a large glass.', 'src': [AMB12]},
    'decant': {'text': 'A little air helps the scents of amber wine to open.', 'src': [AMB12]},
    'age': {'text': 'Serious dry Saperavi: 10 years or more. Semi-sweet reds such as Kindzmarauli: within 1 or 2 years.', 'src': [VRE12]},
    'food': {'text': 'Amber: roast chicken, mushrooms, hard cheese, spiced vegetables, grilled pork. Dry red: grilled meat skewers (mtsvadi), steak, aged cheese.', 'src': [AMB12, GTR12('saperavi', 'Saperavi')]},
    'try': [{'id': 'ge-mukuzani', 'why': 'Dry Saperavi from inside Kakheti'}, {'id': 'ge-tsinandali', 'why': 'Fresh white Rkatsiteli from inside Kakheti'}],
    'producers': PROD11('Kakheti'),
}
C['ge-atenuri'] = {
    'checked': '2026-12-22',
    'wine': 'Atenuri (Ateni, in the Kartli region)', 'colour': 'White', 'grape': 'Chinuri, Goruli Mtsvane, Aligoté',
    'say': [{'text': 'Atenuri', 'na': 'The checked pages give no pronunciation, and Wiktionary has no entry for this name.', 'src': [AT_PC]}],
    'taste': {'text': 'Meadow flowers when young, and more fruit with age. Chinuri, the main grape, brings mint, pear and crisp acidity.', 'src': [AT_PC, VWH12]},
    'style': {'text': 'A pale, fresh white wine from Kartli, in the middle of Georgia. It is best known as a sparkling wine; still, dry wine is made too.', 'src': [AT_PC, VWH12, GE_R]},
    'grapes': {'text': 'Chinuri, Goruli Mtsvane and Aligoté, alone or together.', 'src': [AT_PC]},
    'levels': {'text': 'There is no quality ladder. Sparkling wine waits 9 months before sale if its bubbles form in the bottle, and 6 months if they form in a tank.', 'src': [AT_PC]},
    'area': {'text': 'A sheltered gorge south of the city of Gori, at 580 to 750 m. It lies in Kartli, a large wine region. This atlas found no protected wine name for Kartli as a whole, so this page stands in for it.', 'src': [AT_PC, GE_R]},
    'temp': {'text': 'Well chilled for Chinuri, the tourist board says. No checked source gives a temperature in degrees.', 'src': [GTR12('chinuri-the-hallmark-of-kartli', 'Chinuri: the hallmark of Kartli')]},
    'glass': WHITE_GLASS, 'decant': NO_DEC9('Ateni'), 'age': NO_AGE9('Ateni'),
    'food': {'text': 'Chinuri goes with fish, salads and summer fruit such as peaches.', 'src': [GTR12('chinuri-the-hallmark-of-kartli', 'Chinuri: the hallmark of Kartli')]},
    'try': [{'id': 'ge-tsinandali', 'why': 'Another fresh Georgian white, from Kakheti'}, {'id': 'ge-okami', 'why': 'Another protected wine from Kartli'}],
    'producers': PROD11('Atenuri'),
}
C['lb-bekaa-valley'] = {
    'checked': '2026-12-22',
    'wine': 'Bekaa Valley wines', 'colour': 'Red and white', 'grape': 'Syrah, Cabernet Sauvignon, Obaideh',
    'say': [{'text': 'Bekaa', 'na': 'The checked dictionary pages show no pronunciation for this spelling.', 'src': [WIKT5('Bekaa')]}],
    'taste': {'text': 'White Obaideh: honey and lemon, dense, with low acidity. No checked source describes how the valley’s red wines usually taste.', 'src': [SFO12, LB_H]},
    'style': {'text': 'Mostly wines from western grapes. The local white grape Obaideh (also written Obeidi) was long used for arak, the aniseed spirit, and to eat. Some wineries now make white wine from it.', 'src': [LB_H, SFO12]},
    'grapes': {'text': 'Western varieties lead, with Syrah and Cabernet Sauvignon gaining ground. Obaideh is native to Lebanon. A DNA study of 2024 treats it as a grape of its own, not as Chardonnay.', 'src': [LB_H, LB_D, SFO12]},
    'levels': {'na': 'This atlas has found no official appellation rules or quality levels for Lebanese wine.', 'src': [LB_H]},
    'area': {'text': 'A high plain in the east of Lebanon. The large vineyards lie on the slopes at 900 to 1,400 m, and a few grow even higher, near Baalbek.', 'src': [LB_H]},
    'temp': {'na': 'No checked source gives a serving temperature for Bekaa wines.', 'src': [LB_H, SFO12]},
    'glass': RED_GLASS, 'decant': NO_DEC9('the Bekaa Valley'),
    'age': {'text': 'Obaideh made with care can age for many years, Slow Food says. No checked source gives a figure for the reds.', 'src': [SFO12]},
    'food': {'na': 'No checked source names dishes for Bekaa wines.', 'src': [LB_H, LB_B, SFO12]},
    'try': [{'id': 'lb-mount-lebanon', 'why': 'The mountain vineyards on the other side of the ridge'}],
    'producers': PROD11('the Bekaa Valley'),
}

from batch12_east import TO_PC, EG_PC, EG_BK, EG_CS, VI_PC, BOR, TO_B, EG_B, VI_B, EG_W
ASZ12 = BOR('magazine/tokaji-aszu-traditional-modern-simply-incomparable', 'Tokaji Aszú: traditional, modern, simply incomparable')
FUR12, HAR12, KAD12, CFR12, POR12 = BOR('furmint', 'Furmint'), BOR('harslevelu', 'Hárslevelű'), BOR('kadarka', 'Kadarka'), BOR('cabernet-franc', 'Cabernet Franc'), BOR('portugieser', 'Portugieser')
VIE12 = S5('https://visiteger.com/en/wine-gastronomy/wine-tasting', 'Wine tasting', 'Visit Eger (tourist office)')
EGF12 = S5('https://www.egriborvidek.hu/milyen-eteleket-parositsunk-az-egri-bikaverhez/', 'Which dishes go with Egri Bikavér? (in Hungarian)', 'Eger wine region (Egri Borvidék)')
VFR12 = BOR('magazine/retrospective-summary-of-villanyi-franc', 'Retrospective summary of Villányi Franc')

C['hu-tokaj'] = {
    'checked': '2026-12-22',
    'wine': 'Tokaj (Tokaji)', 'colour': 'White: dry and sweet', 'grape': 'Furmint, Hárslevelű, Sárgamuskotály',
    'say': [{'text': 'Tokaj', 'na': 'Wiktionary and Wikipedia show no pronunciation that this atlas could check.', 'src': [WIKT5('Tokaj')]}],
    'taste': {'text': 'Aszú, the famous sweet wine: apricot jam, honeycomb, citrus peel, ginger and saffron, with vivid acidity. Dry Furmint: quince, peach and apricot, full and fresh.', 'src': [ASZ12, FUR12]},
    'style': {'text': 'Home of one of the world’s great sweet wines. Aszú is made from berries that shrivel on the vine with noble rot, a helpful mould. They are picked one by one. Dry white wine is made too.', 'src': [ASZ12, TO_PC, TO_B]},
    'grapes': {'text': 'Six white grapes are allowed. Furmint covers about 65% of the vineyards. Hárslevelű is next, then Sárgamuskotály (Yellow Muscat).', 'src': [TO_PC, FUR12]},
    'levels': {'text': 'From dry to sweetest: white wine, dry Szamorodni, late harvest, sweet Szamorodni, Aszú, Eszencia. Aszú holds at least 120 g of sugar per litre; “6 puttonyos” means at least 150 g.', 'src': [TO_PC]},
    'area': {'text': 'North-east Hungary, below the Zemplén mountains. Autumn mist from the rivers Bodrog and Tisza brings the noble rot. Much of the ground comes from old volcanoes.', 'src': [TO_PC, TO_B]},
    'temp': {'text': 'Light dry wines: 8–10 °C. Serious dry wines: 10–12 °C. Late-harvest and sweet wines: 6–10 °C.', 'src': [FUR12, HAR12]},
    'glass': {'text': 'Dry: a tulip-shaped white wine glass. Sweet: a small one, or a dessert wine glass.', 'src': [FUR12]},
    'decant': NO_DEC9('Tokaj'),
    'age': {'text': 'Aszú can age for a very long time, some bottles for over 100 years. Serious dry Furmint gains from a few years.', 'src': [ASZ12, FUR12]},
    'food': {'text': 'Aszú: blue cheese, goose liver, duck, spicy Asian dishes, apricot desserts. Dry wines: poultry, fish, pork, creamy dishes.', 'src': [ASZ12, FUR12]},
    'try': [{'id': 'at-ruster-ausbruch', 'why': 'Sweet noble-rot wine from Austria, near the Hungarian border'}, {'id': 'hu-somloi', 'why': 'Another Hungarian home of dry Furmint'}],
    'producers': PROD11('Tokaj'),
}
C['hu-eger'] = {
    'checked': '2026-12-22',
    'wine': 'Eger (Egri)', 'colour': 'Red, white and rosé', 'grape': 'Kékfrankos, Hárslevelű, Kadarka',
    'say': [{'text': 'Eger', 'ipa': '/ˈɛɡər/ (English)', 'easy': 'EG-er', 'src': [S5('https://en.wikipedia.org/wiki/Eger', 'Eger', 'Wikipedia', 'secondary')]}],
    'taste': {'text': 'Egri Bikavér: sour cherry, fresh cherry, spice and a touch of dark chocolate, with little tannin. The whites are fresh and lively, with fruit and flowers.', 'src': [EGF12, EG_BK, EG_PC]},
    'style': {'text': 'Home of Egri Bikavér, “bull’s blood”: a dry red blend of at least four grapes. Its white partner is Egri Csillag, “Star of Eger”.', 'src': [EG_BK, EG_W, EG_CS]},
    'grapes': {'text': 'Kékfrankos leads every Bikavér, with 30 to 65% of the blend. Kadarka is an old red grape here. Hárslevelű is one of the white grapes. Almost 50 grapes are allowed.', 'src': [EG_BK, EG_PC, HAR12]},
    'levels': {'text': 'Three steps: Classicus, Superior (riper grapes, smaller crop) and Grand Superior (from one named vineyard).', 'src': [EG_PC, EG_W]},
    'area': {'text': 'North-east Hungary, at the foot of the Bükk mountains. Days are warm and nights are cool. Many cellars are cut into soft volcanic rock below the town.', 'src': [EG_PC, EG_B]},
    'temp': {'text': 'Egri Bikavér: 15–17 °C. Egri Csillag: 10–12 °C.', 'src': [VIE12]},
    'glass': RED_GLASS, 'decant': NO_DEC9('Eger'), 'age': NO_AGE9('Eger'),
    'food': {'text': 'Bikavér: spicy meat dishes, game, steak, paprika chicken. Csillag: poultry and white meat, or as an aperitif.', 'src': [VIE12, EGF12]},
    'try': [{'id': 'hu-szekszard', 'why': 'The other Hungarian home of Bikavér'}, {'id': 'hu-villany', 'why': 'Fuller Hungarian reds from the warm south'}],
    'producers': PROD11('Eger'),
}
C['hu-villany'] = {
    'checked': '2026-12-22',
    'wine': 'Villány (Villányi)', 'colour': 'Mostly red; also rosé and white', 'grape': 'Cabernet Franc, Portugieser, Merlot',
    'say': [{'text': 'Villány', 'na': 'The checked dictionary pages show no pronunciation for this name.', 'src': [WIKT5('Vill%C3%A1ny')]}],
    'taste': {'text': 'Cabernet Franc: blackberry, raspberry and forest fruit, a hint of jam and spice; full-bodied and mellow. Portugieser: young, light and fruity, with soft tannin.', 'src': [CFR12, POR12]},
    'style': {'text': 'The warmest reds of Hungary. The top wine is Villányi Franc, made only from Cabernet Franc and aged at least two years at the highest level.', 'src': [VI_PC, VI_B]},
    'grapes': {'text': 'Cabernet Franc is the star. Portugieser is the traditional grape, and Merlot is widely used. White wines are often made from Olaszrizling, Hárslevelű or Chardonnay.', 'src': [VI_PC, VI_B]},
    'levels': {'text': 'Four steps: Villány, Classicus, Premium (reds spend a year in barrel) and Super Premium (Cabernet Franc only).', 'src': [VI_PC]},
    'area': {'text': 'The far south of Hungary, on sunny limestone hills near the border with Croatia. Spring comes here first in the country.', 'src': [VI_PC, VI_B]},
    'temp': {'text': 'Portugieser: 14–16 °C. No checked source gives a temperature for Villányi Franc.', 'src': [POR12]},
    'glass': RED_GLASS, 'decant': NO_DEC9('Villány'),
    'age': {'text': 'Young Portugieser: within a couple of years. Super Premium wines are made to age, but no checked source gives a figure.', 'src': [POR12, VI_PC]},
    'food': {'text': 'Villányi Franc: venison steak. Portugieser: light roast meat, stews, pizza and pasta with tomato sauce.', 'src': [VFR12, POR12]},
    'try': [{'id': 'hu-szekszard', 'why': 'The neighbouring red wine area to the north'}, {'id': 'hu-eger', 'why': 'Cooler, spicier Hungarian reds'}],
    'producers': PROD11('Villány'),
}

from batch12_east import DM_PC, CO_PC, IS_PC, VIN, VIN_M, VIN_T
COT12 = S5('https://www.cotnari.ro/?p=5393', 'Cotnari range', 'Cotnari winery', 'secondary')
REV12 = lambda slug, title: S5(f'https://revino.ro/en/{slug}.html', title, 'Revino (Romanian wine guide)', 'secondary')
FNG12 = REV12('feteasca-neagra-grape-wine-romania-a105', 'Fetească neagră')
MIM12 = S5('https://castelmimi.md/en/wines/feteasca-neagra-governor/', 'Fetească neagră Governor', 'Castel Mimi (winery, Moldova)', 'secondary')
AGL12 = S5('https://wineparis.com/newfront/product/77574', 'Malvazija Istarska Festigia, on the stand of Vinistra – Wines of Istria', 'Agrolaguna, via Wine Paris', 'secondary')

C['ro-dealu-mare'] = {
    'checked': '2026-12-22',
    'wine': 'Dealu Mare', 'colour': 'Mostly known for red; also white, rosé and sparkling', 'grape': 'Fetească neagră, Merlot, Cabernet Sauvignon',
    'say': [{'text': 'Dealu Mare', 'na': 'Wikipedia shows no pronunciation for this name.', 'src': [S5('https://en.wikipedia.org/wiki/Dealu_Mare', 'Dealu Mare', 'Wikipedia', 'secondary')]}],
    'taste': {'text': 'Reds: ripe red fruit, dried plum and dark berries, sometimes cinnamon, with soft tannin. Whites: apricot, citrus and acacia flower.', 'src': [DM_PC]},
    'style': {'text': 'Soft, full red wines from sunny hills. Romania’s own red grape, Fetească neagră, grows next to Cabernet Sauvignon and Merlot.', 'src': [DM_PC]},
    'grapes': {'text': 'For reds, mainly Fetească neagră, Merlot and Cabernet Sauvignon, alone or blended. For whites, Fetească albă and Fetească regală are the local names to look for.', 'src': [DM_PC]},
    'levels': {'text': 'Letters on the label tell how ripe the grapes were: C.M.D. (fully ripe), C.T. (late harvest) and C.I.B. (picked with noble rot, a helpful mould).', 'src': [DM_PC]},
    'area': {'text': 'A chain of south-facing hills in south-east Romania, about 65 km long. The mountains behind keep out the cold wind.', 'src': [DM_PC]},
    'temp': RED_TEMP, 'glass': RED_GLASS, 'decant': NO_DEC9('Dealu Mare'), 'age': NO_AGE9('Dealu Mare'),
    'food': {'text': 'Red Fetească neagră: roast beef, lamb steak, game stew or roast duck.', 'src': [FNG12]},
    'try': [{'id': 'ro-cotnari', 'why': 'The famous sweet whites of Romania'}, {'id': 'hu-villany', 'why': 'Soft, warm-climate reds from Hungary'}],
    'producers': PROD11('Dealu Mare'),
}
C['ro-cotnari'] = {
    'checked': '2026-12-22',
    'wine': 'Cotnari', 'colour': 'White: sweet to dry', 'grape': 'Grasă de Cotnari, Fetească albă, Frâncușă',
    'say': [{'text': 'Cotnari', 'ipa': '[kotˈnarʲ] (Romanian)', 'easy': 'kot-NAR', 'src': [S5('https://en.wikipedia.org/wiki/Cotnari', 'Cotnari', 'Wikipedia', 'secondary')]}],
    'taste': {'text': 'Grasă de Cotnari: raisin, apricot, honeycomb, walnut and bitter almond, often sweet. Frâncușă: sharp, fresh and fruity.', 'src': [CO_PC]},
    'style': {'text': 'Romania’s historic sweet wine. In long, dry autumns, noble rot, a helpful mould, dries the grapes on the vine. Drier wines are made too.', 'src': [CO_PC]},
    'grapes': {'text': 'Four old local grapes make the traditional wine: Grasă de Cotnari, Fetească albă, Frâncușă and the scented Tămâioasă românească.', 'src': [CO_PC]},
    'levels': {'text': 'Letters on the label tell how ripe the grapes were: C.M.D. (fully ripe), C.T. (late harvest) and C.I.B. (picked with noble rot).', 'src': [CO_PC]},
    'area': {'text': 'A sheltered hillside in the north-east of Romania, close to the northern limit for vines in this part of Europe.', 'src': [CO_PC]},
    'temp': {'text': '8–10 °C, says the Cotnari winery for its Grasă and Fetească albă.', 'src': [COT12]},
    'glass': WHITE_GLASS, 'decant': NO_DEC9('Cotnari'),
    'age': {'text': 'The sweet wines are suited to long ageing and turn amber. No checked source gives a number of years.', 'src': [CO_PC]},
    'food': {'text': 'Sweet: fruit, nuts, desserts and cheese. Off-dry: salads, starters, fish and poultry.', 'src': [COT12]},
    'try': [{'id': 'hu-tokaj', 'why': 'The great noble-rot wine of Hungary'}, {'id': 'ro-dealu-mare', 'why': 'Romania’s warm red wine hills'}],
    'producers': PROD11('Cotnari'),
}
C['hr-hrvatska-istra'] = {
    'checked': '2026-12-22',
    'wine': 'Istria (Hrvatska Istra)', 'colour': 'Mostly white; also red, rosé, sweet and sparkling', 'grape': 'Malvasia Istriana (Malvazija istarska), Terrano (Teran), Merlot',
    'say': [{'text': 'Istria', 'ipa': '/ˈɪs.tri.ə/ (English)', 'easy': 'IS-tree-uh', 'src': [WIKT5('Istria')]}],
    'taste': {'text': 'Malvazija: acacia flower, apple, plum and apricot, with a light touch of bitter almond when riper. Teran: sour cherry, blackberry and a sharp, firm edge.', 'src': [VIN_M, VIN_T]},
    'style': {'text': 'Fresh to full white wines from a peninsula in the Adriatic Sea, and a lively local red, Teran.', 'src': [IS_PC, VIN_M]},
    'grapes': {'text': 'Malvazija istarska is the main white grape by far. Teran is the best-known local red. Merlot and Cabernet Sauvignon are also important.', 'src': [IS_PC, VIN_T]},
    'levels': {'text': 'Two quality classes: “kvalitetno vino” (quality wine) and the stricter “vrhunsko vino” (top-quality wine).', 'src': [IS_PC]},
    'area': {'text': 'The north-west corner of Croatia. Red clay lies near the coast and grey marl in the hills inland.', 'src': [IS_PC]},
    'temp': {'text': 'Malvazija: 10–12 °C, says one Istrian winery for a fresh, dry one.', 'src': [AGL12]},
    'glass': WHITE_GLASS, 'decant': NO_DEC9('Istria'), 'age': NO_AGE9('Istria'),
    'food': {'text': 'Malvazija: white fish, shellfish, asparagus risotto, truffle dishes and soft cheese.', 'src': [AGL12]},
    'try': [{'id': 'si-slovenska-istra', 'why': 'The Slovenian side of the same peninsula'}, {'id': 'it-carso', 'why': 'Malvasia Istriana and the Teran grape across the border in Italy'}],
    'producers': PROD11('Istria'),
}

from batch13_england_canada import SX_PC, SX_R, EN_PC, KD_V, KD_A, BID, D_KENT, D_HANTS, VH
SPARK_TEMP = {'text': 'General guide for sparkling wine: 6–8 °C.', 'general': True, 'src': [BIVB_TEMP]}
RATH13 = S5('https://rathfinnyestate.com/about/news/festive-feasts-with-rathfinny-sparkling-perfect-pairings-for-christmas/', 'Perfect pairings for Christmas', 'Rathfinny (Sussex winery)', 'secondary')
RIDGE13 = S5('https://www.ridgeview.co.uk/news/ridgeviews-food-and-wine-pairing-guide/', 'Food and wine pairing guide', 'Ridgeview (Sussex winery)', 'secondary')
CDOWN13 = S5('https://chapeldown.com/pages/food-pairing', 'Food pairing', 'Chapel Down (Kent winery)', 'secondary')
BIDO13 = S5('https://biddendenvineyards.com/product/ortega/', 'Biddenden Ortega', 'Biddenden Vineyards (Kent)', 'secondary')

C['gb-sussex'] = {
    'checked': '2026-12-22',
    'wine': 'Sussex', 'colour': 'Mostly sparkling: white and rosé; also still wine', 'grape': 'Chardonnay, Pinot noir, Pinot Meunier',
    'say': [{'text': 'Sussex', 'ipa': '/ˈsʌs.ɪks/ (English)', 'easy': 'SUSS-iks', 'src': [WIKT5('Sussex')]}],
    'taste': {'text': 'Sparkling: lemon, green apple, red berries and baked apple, with brioche, toast and honey from time in the bottle. Still white: elderflower, pear and gooseberry.', 'src': [SX_PC]},
    'style': {'text': 'Crisp sparkling wine made like Champagne, with a second fermentation in the bottle. Also light, fresh still wines.', 'src': [SX_PC]},
    'grapes': {'text': 'Sparkling wine comes mainly from Chardonnay, Pinot Noir and Meunier. Still wine may use 26 grapes, among them Bacchus and Ortega.', 'src': [SX_PC]},
    'levels': {'text': 'There is one level. Every wine must pass a tasting panel and a laboratory test before it may use the name.', 'src': [SX_PC]},
    'area': {'text': 'Two counties on the south coast of England. Vines grow on the chalk hills of the South Downs and on greensand.', 'src': [SX_PC]},
    'temp': SPARK_TEMP, 'glass': NA('Not available: no checked source gives a glass for Sussex wine.'), 'decant': NO_DEC9('Sussex'), 'age': NO_AGE9('Sussex'),
    'food': {'text': 'Sparkling: smoked salmon, white fish and small savoury bites. Sparkling rosé: turkey. Sparkling from dark grapes: goose and duck.', 'src': [RATH13, RIDGE13]},
    'try': [{'id': 'gb-kent', 'why': 'The county next door, also with chalk hills'}, {'id': 'gb-hampshire', 'why': 'Sparkling wine from the same band of chalk'}],
    'producers': PROD11('Sussex'),
}
C['gb-kent'] = {
    'checked': '2026-12-22',
    'wine': 'Kent', 'colour': 'White and rosé: sparkling and still', 'grape': 'Chardonnay, Pinot noir, Bacchus',
    'say': [{'text': 'Kent', 'ipa': '/kɛnt/ (English)', 'easy': 'kent', 'src': [WIKT5('Kent')]}],
    'taste': {'text': 'As one Kent winery describes its wines: sparkling with apple, citrus and strawberry; still Bacchus with elderflower, grapefruit and melon.', 'src': [CDOWN13]},
    'style': {'text': 'Fresh sparkling wine from chalk hills, and scented still whites from grapes such as Bacchus and Ortega.', 'src': [KD_V, BIDO13]},
    'grapes': {'text': 'Chardonnay and Pinot Noir for sparkling wine. Bacchus and Ortega for still white wine. No official list exists for Kent alone.', 'src': [KD_V, BIDO13]},
    'levels': {'text': 'Kent has no protected wine name of its own. Its wines may be labelled “English”.', 'src': [EN_PC]},
    'area': {'text': 'The south-east corner of England, sunnier and warmer than much of the country.', 'src': [D_KENT]},
    'temp': {'text': 'General guide: 6–8 °C for sparkling wine, 10–12 °C for lively whites.', 'general': True, 'src': [BIVB_TEMP]}, 'glass': NA('Not available: no checked source gives a glass for Kent wine.'),
    'decant': NO_DEC9('Kent'), 'age': NO_AGE9('Kent'),
    'food': {'text': 'Sparkling: fish and chips, or as an aperitif. Still Ortega: seafood and lightly spiced dishes.', 'src': [CDOWN13, BIDO13]},
    'try': [{'id': 'gb-sussex', 'why': 'The county next door, with a protected name of its own'}, {'id': 'fr-champagne', 'why': 'The same chalk and the same grapes across the sea'}],
    'producers': PROD11('Kent'),
}
C['gb-hampshire'] = {
    'checked': '2026-12-22',
    'wine': 'Hampshire', 'colour': 'Mostly sparkling: white and rosé', 'grape': 'Chardonnay, Pinot noir, Pinot Meunier',
    'say': [{'text': 'Hampshire', 'ipa': '/ˈhæmpʃə/ (English)', 'easy': 'HAMP-shuh', 'src': [WIKT5('Hampshire')]}],
    'taste': {'text': 'Elegant and crisp sparkling wine. Tasters often note a salty, mineral side.', 'src': [D_HANTS]},
    'style': {'text': 'Sparkling wine made the traditional way, like Champagne, from the same three grapes.', 'src': [VH, D_HANTS]},
    'grapes': {'text': 'Chardonnay, Pinot Noir and Meunier. Growers here are proud of their Meunier from chalk. No official list exists for Hampshire alone.', 'src': [D_HANTS]},
    'levels': {'text': 'Hampshire has no protected wine name of its own. Its wines may be labelled “English”.', 'src': [EN_PC]},
    'area': {'text': 'A county in the middle of southern England. Most vineyards are on the chalk hills in the east.', 'src': [VH]},
    'temp': SPARK_TEMP, 'glass': NA('Not available: no checked source gives a glass for Hampshire wine.'), 'decant': NO_DEC9('Hampshire'), 'age': NO_AGE9('Hampshire'),
    'food': NA('Not available: no checked source gives food for wines from Hampshire as a group.'),
    'try': [{'id': 'gb-sussex', 'why': 'Sparkling wine from the same band of chalk, with its own rule book'}, {'id': 'fr-champagne', 'why': 'The same chalk and the same grapes across the sea'}],
    'producers': PROD11('Hampshire'),
}

from batch13_england_canada import V_NIA, V_PEC, V_STD, V_LAB, LCBO, D_ON, NS_R, NS_S, NS_T, D_NS
CC13 = S5('https://www.nataliemaclean.com/wine-reviews/closson-chase-vineyard-pinot-noir-2021/339602', 'Closson Chase Vineyard Pinot Noir 2021', 'Natalie MacLean', 'secondary')
NS_SP = S5('https://winesofnovascotia.ca/discover-nova-scotia-wine/sparkling-wine/', 'Sparkling wine', 'Wine Growers Nova Scotia', 'official')
ON_LEVELS13 = 'Every wine with this name carries the letters VQA. It is tested in a laboratory and tasted before it may be sold under the name.'

C['ca-niagara-peninsula'] = {
    'checked': '2026-12-22',
    'wine': 'Niagara Peninsula', 'colour': 'White, red and sweet Icewine', 'grape': 'Chardonnay, Riesling, Cabernet franc',
    'say': [{'text': 'Niagara', 'ipa': '/naɪˈæɡ(ə)ɹə/ (English)', 'easy': 'ny-AG-ruh', 'src': [WIKT5('Niagara')]}],
    'taste': {'text': 'Examples: a local Riesling with lemon, lime and pear; a Gamay with peppery sour cherry; Icewine with honey, tropical fruit and stone fruit.', 'src': [LCBO]},
    'style': {'text': 'Fresh, cool-climate wines. The best known is Icewine, a very sweet wine with lively acidity.', 'src': [V_NIA, LCBO]},
    'grapes': {'text': 'Most common: Chardonnay, Riesling, Cabernet Franc, Cabernet Sauvignon, Merlot and Pinot Noir. More than 46 grapes grow here.', 'src': [V_NIA]},
    'levels': {'text': ON_LEVELS13 + ' Two regional names and ten small areas inside the peninsula may also be named.', 'src': [V_STD, V_NIA]},
    'area': {'text': 'A strip of land in Ontario between Lake Ontario and a long cliff, near Niagara Falls. It is the largest wine area in Canada.', 'src': [V_NIA]},
    'temp': NA('Not available: no checked source gives one temperature for all the wines of Niagara.'), 'glass': NA('Not available: no checked source gives a glass for Niagara wine.'), 'decant': NO_DEC9('Niagara'), 'age': NO_AGE9('Niagara'),
    'food': {'text': 'Icewine: rough pâté, ripe blue cheese, tandoori chicken and desserts. Gamay: cold meats and pizza. Off-dry Riesling: a light lunch.', 'src': [LCBO]},
    'try': [{'id': 'ca-prince-edward-county', 'why': 'Cooler vineyards on limestone, on the other side of Lake Ontario'}, {'id': 'us-finger-lakes', 'why': 'Riesling and Cabernet Franc beside deep lakes, across the border'}],
    'producers': PROD11('Niagara'),
}
C['ca-prince-edward-county'] = {
    'checked': '2026-12-22',
    'wine': 'Prince Edward County', 'colour': 'White, red and sparkling', 'grape': 'Chardonnay, Pinot noir, Pinot gris',
    'say': [{'text': 'Prince Edward County', 'ipa': '/ˈpɹɪns ˈɛd.wɚd ˈkaʊn.ti/ (English)', 'easy': 'prinss ED-wurd KOWN-tee', 'src': [WIKT5('Prince_Edward_County')]}],
    'taste': {'text': 'Whites: flowers, sometimes herbs, with balanced acidity. Pinot Noir: cherry, cranberry and flowers, with a mineral finish.', 'src': [V_PEC, LCBO]},
    'style': {'text': 'Elegant, cool-climate wines from limestone. Some wineries are known for sparkling wine.', 'src': [V_PEC, D_ON]},
    'grapes': {'text': 'Most common: Chardonnay, Pinot Noir, Pinot Gris and Cabernet Franc.', 'src': [V_PEC]},
    'levels': {'text': ON_LEVELS13, 'src': [V_STD]},
    'area': {'text': 'Land almost surrounded by the water of Lake Ontario. It is the most northern wine area of Ontario.', 'src': [V_PEC]},
    'temp': NA('Not available: no checked source gives one temperature for all the wines of the County.'), 'glass': NA('Not available: no checked source gives a glass for Prince Edward County wine.'), 'decant': NO_DEC9('Prince Edward County'), 'age': NO_AGE9('Prince Edward County'),
    'food': {'text': 'For a Pinot Noir from Closson Chase, one reviewer suggests roast chicken, veal chops and slow-cooked lamb.', 'src': [CC13]},
    'try': [{'id': 'ca-niagara-peninsula', 'why': 'The larger and warmer neighbour across the lake'}, {'id': 'fr-bourgogne', 'why': 'The same two grapes, also on limestone'}],
    'producers': PROD11('Prince Edward County'),
}
C['ca-annapolis-valley'] = {
    'checked': '2026-12-22',
    'wine': 'Annapolis Valley', 'colour': 'White and sparkling, some red and rosé', 'grape': 'L’Acadie Blanc, Chardonnay, Pinot noir',
    'say': [{'text': 'Annapolis', 'ipa': '/əˈnæpəlɪs/ (English)', 'easy': 'uh-NAP-uh-liss', 'src': [WIKT5('Annapolis')]}],
    'taste': {'text': 'Tidal Bay: citrus and orchard fruit, light scent, lively acidity and a mineral finish. Sparkling wine: light, fresh and a little salty.', 'src': [NS_T, D_NS]},
    'style': {'text': 'Sparkling wine made with a second fermentation in the bottle, and Tidal Bay, a crisp and scented white wine.', 'src': [NS_SP, NS_T]},
    'grapes': {'text': 'In Nova Scotia, L’Acadie Blanc leads, then New York Muscat and Chardonnay. Pinot Noir and Maréchal Foch grow here too.', 'src': [D_NS, NS_R]},
    'levels': {'text': 'The valley has no protected wine name. Tidal Bay wines must come from Nova Scotia and pass a blind tasting each year.', 'src': [NS_T]},
    'area': {'text': 'A valley in Nova Scotia, on the Atlantic coast of Canada. It has the most wineries in the province.', 'src': [NS_R]},
    'temp': NA('Not available: no checked source gives a temperature for wines from the Annapolis Valley.'), 'glass': NA('Not available: no checked source gives a glass for Annapolis Valley wine.'), 'decant': NO_DEC9('the Annapolis Valley'), 'age': NO_AGE9('the Annapolis Valley'),
    'food': {'text': 'Tidal Bay: lobster, oysters, scallops, mussels, sushi, salads and soft cheese.', 'src': [NS_T]},
    'try': [{'id': 'gb-sussex', 'why': 'Also cool, near the sea, and known for sparkling wine'}, {'id': 'fr-champagne', 'why': 'The same way of making sparkling wine'}],
    'producers': PROD11('the Annapolis Valley'),
}

from batch13_england_canada import V_LE, V_SI, BC_F, BC_V, BC_R, MWP_CH, ANO
EDI13 = S5('https://ediblevancouverisland.ediblecommunities.com/food-thought/corks-bait', 'Corks & bait', 'Edible Vancouver Island', 'secondary')
BC_LEVELS13 = 'Every wine with this name carries the words BC VQA. Trained tasters must pass it first.'

C['ca-fraser-valley'] = {
    'checked': '2026-12-22',
    'wine': 'Fraser Valley', 'colour': 'Mostly white, some light red and sparkling', 'grape': 'Bacchus, Siegerrebe, Pinot noir',
    'say': [{'text': 'Fraser', 'ipa': '/ˈfɹeɪzə(ɹ)/ (English)', 'easy': 'FRAY-zur', 'src': [WIKT5('Fraser')]}],
    'taste': {'text': 'Fresh and delicate. One taster found peach and orange in a local Bacchus, and honey and ripe peach in a Siegerrebe.', 'src': [BC_F, MWP_CH]},
    'style': {'text': 'Crisp white wines and light reds from a cool, mild climate. Some sparkling and fortified wines too.', 'src': [BC_F]},
    'grapes': {'text': 'Early grapes such as Bacchus and Siegerrebe, with Pinot Noir and Pinot Gris.', 'src': [BC_F]},
    'levels': {'text': BC_LEVELS13, 'src': [BC_R]},
    'area': {'text': 'A green farming valley next to the city of Vancouver, in western Canada.', 'src': [BC_F]},
    'temp': NA('Not available: no checked source gives a temperature for Fraser Valley wine.'), 'glass': NA('Not available: no checked source gives a glass for Fraser Valley wine.'), 'decant': NO_DEC9('the Fraser Valley'), 'age': NO_AGE9('the Fraser Valley'),
    'food': NA('Not available: no checked source gives food for wines from the Fraser Valley as a group.'),
    'try': [{'id': 'ca-vancouver-island', 'why': 'Also cool and close to the Pacific Ocean'}, {'id': 'gb-kent', 'why': 'Another cool home of Bacchus'}],
    'producers': PROD11('the Fraser Valley'),
}
C['ca-lake-erie-north-shore'] = {
    'checked': '2026-12-22',
    'wine': 'Lake Erie North Shore', 'colour': 'Red and white', 'grape': 'Riesling, Cabernet sauvignon, Cabernet franc',
    'say': [{'text': 'Erie', 'ipa': '/ˈɪɹi/ (English)', 'easy': 'EER-ee', 'src': [WIKT5('Erie')]}],
    'taste': {'text': 'Riesling and Pinot Gris: flowers, tropical fruit and a little spice. Reds: ripe fruit and a soft feel.', 'src': [V_LE]},
    'style': {'text': 'Ripe, balanced wines from the warmest wine area of Ontario.', 'src': [V_LE]},
    'grapes': {'text': 'Most common: Riesling, Cabernet Sauvignon, Cabernet Franc and Chardonnay.', 'src': [V_LE]},
    'levels': {'text': ON_LEVELS13 + ' Wines from the islands may use the name South Islands.', 'src': [V_STD, V_SI]},
    'area': {'text': 'The shore of Lake Erie in the far south of Canada, with Pelee Island.', 'src': [V_LE, V_SI]},
    'temp': NA('Not available: no checked source gives one temperature for all the wines of this area.'), 'glass': NA('Not available: no checked source gives a glass for wine from Lake Erie North Shore.'), 'decant': NO_DEC9('Lake Erie North Shore'), 'age': NO_AGE9('Lake Erie North Shore'),
    'food': {'text': 'Cabernet Franc: meat pies and cold meats. A soft red blend: burgers and grilled vegetables.', 'src': [LCBO]},
    'try': [{'id': 'ca-niagara-peninsula', 'why': 'The same grapes, in a cooler place'}, {'id': 'ca-pelee-island', 'why': 'The island where the wine trade of Canada began'}],
    'producers': PROD11('Lake Erie North Shore'),
}
C['ca-vancouver-island'] = {
    'checked': '2026-12-22',
    'wine': 'Vancouver Island', 'colour': 'White, light red, rosé and sparkling', 'grape': 'Pinot gris, Pinot noir, Maréchal Foch',
    'say': [{'text': 'Vancouver', 'ipa': '/vænˈkuː.vɚ/ (English)', 'easy': 'van-KOO-vur', 'src': [WIKT5('Vancouver')]}],
    'taste': {'text': 'Lively acidity and delicate scent. One local Pinot Gris shows pear, green apple, orange and fresh herbs.', 'src': [BC_V, EDI13]},
    'style': {'text': 'Delicate red, white, rosé and sparkling wines from a cool island.', 'src': [BC_V]},
    'grapes': {'text': 'The main grapes include Pinot Gris, Pinot Noir and Maréchal Foch. Ortega also did well in early trials.', 'src': [BC_V, BC_F]},
    'levels': {'text': BC_LEVELS13 + ' Wines from the Cowichan Valley may use that name.', 'src': [BC_R]},
    'area': {'text': 'A large island in the Pacific Ocean, off the west coast of Canada. Most vines grow in the south-east.', 'src': [BC_V]},
    'temp': NA('Not available: no checked source gives one temperature for all the wines of the island.'), 'glass': NA('Not available: no checked source gives a glass for Vancouver Island wine.'), 'decant': NO_DEC9('Vancouver Island'), 'age': NO_AGE9('Vancouver Island'),
    'food': {'text': 'Pinot Gris: crab, prawns and salmon. Sparkling wine: oysters. Chardonnay without oak: fish and chips.', 'src': [EDI13]},
    'try': [{'id': 'ca-fraser-valley', 'why': 'Also cool and close to the Pacific Ocean'}, {'id': 'us-willamette-valley', 'why': 'Pinot Noir and Pinot Gris, further south on the same coast'}],
    'producers': PROD11('Vancouver Island'),
}

from batch14_asia import YM_T, YM_P, YM_D, KO_D, NG_PC, HK_PC, HK_N, KIRIN
RIE14 = S5('https://jp.gaultmillau.com/en/news/%E3%80%90news%E3%80%91%E3%83%AA%E3%83%BC%E3%83%87%E3%83%AB%E3%81%8B%E3%82%89%E6%97%A5%E6%9C%AC%E5%9B%BA%E6%9C%89%E3%81%B6%E3%81%A9%E3%81%86%E7%A8%AE%E3%80%8C%E7%94%B2%E5%B7%9E%E3%80%8D%E3%81%AB%E3%83%99%E3%82%B9%E3%83%88%E3%83%9E%E3%83%83%E3%83%81%E3%81%AA%E3%82%B0%E3%83%A9%E3%82%B9%E3%81%8C%E7%99%BB%E5%A0%B4', 'Riedel unveils the glass that best matches “Koshu”', 'Gault&Millau Japan', 'secondary')
KIS14 = S5('https://www.kirari-ishikari.pref.hokkaido.lg.jp/en/visit/food-en/northern-wine-cerner', 'Northern Wine Kerner', 'Hokkaido Government, Ishikari')

C['jp-shan-li'] = {
    'checked': '2026-12-22',
    'wine': 'Yamanashi', 'colour': 'White and red', 'grape': 'Koshu, Muscat Bailey A, Chardonnay',
    'say': [{'text': 'Yamanashi', 'na': 'The checked dictionary pages show no pronunciation that this atlas could use.', 'src': [WIKT5('Yamanashi')]}],
    'taste': {'text': 'White Koshu is pale and delicate, with citrus, pear and white peach. Red Muscat Bailey A smells sweet and fruity and has little tannin.', 'src': [KO_D, YM_P]},
    'style': {'text': 'Light, dry white wine is the classic. Sparkling, orange and oak-aged Koshu also exist.', 'src': [KO_D, YM_D]},
    'grapes': {'text': 'Koshu leads for white wine and Muscat Bailey A for red. The rules allow 42 grapes.', 'src': [YM_P, YM_T]},
    'levels': {'text': 'Only wine that has passed a quality check may show “GI Yamanashi” on the bottle.', 'src': [YM_T]},
    'area': {'text': 'A basin among high mountains near Mount Fuji, west of Tokyo.', 'src': [KO_D, YM_T]},
    'temp': NA('Not available: no checked source gives a temperature for Yamanashi wine.'),
    'glass': {'text': 'Koshu: a champagne wine glass shaped like an egg. Wine experts chose it at a tasting in Katsunuma.', 'src': [RIE14]},
    'decant': NO_DEC9('Yamanashi'), 'age': NO_AGE9('Yamanashi'),
    'food': {'text': 'Koshu: sushi, seafood and noodles in light broth. Muscat Bailey A: teriyaki meat.', 'src': [YM_P, KO_D]},
    'try': [{'id': 'jp-nagano-wine', 'why': 'The mountain region next door, known for Merlot'}, {'id': 'jp-hokkaido', 'why': 'The cool north of Japan'}],
    'producers': PROD11('Yamanashi'),
}
C['jp-nagano-wine'] = {
    'checked': '2026-12-22',
    'wine': 'Nagano', 'colour': 'Red and white', 'grape': 'Merlot, Chardonnay, Concord',
    'say': [{'text': 'Nagano', 'na': 'The checked dictionary pages show no pronunciation that this atlas could use.', 'src': [WIKT5('Nagano')]}],
    'taste': {'text': 'Reds: deep colour, firm tannin and moderate acidity. Whites: the clear scent of their grape, fresh and lively.', 'src': [NG_PC]},
    'style': {'text': 'Dry wines from European grapes, grown high in the mountains. Older vineyards also grow American grapes such as Concord.', 'src': [NG_PC]},
    'grapes': {'text': 'Merlot from Kikyogahara made the region famous. Chardonnay is the other grape with the strictest rules.', 'src': [NG_PC]},
    'levels': {'text': 'Two levels: Nagano Wine, and Nagano Wine Premium from riper grapes.', 'src': [NG_PC]},
    'area': {'text': 'Mountain valleys in the middle of Japan, mostly above 500 metres.', 'src': [NG_PC]},
    'temp': NA('Not available: no checked source gives a temperature for Nagano wine.'), 'glass': NA('Not available: no checked source gives a glass for Nagano wine.'), 'decant': NO_DEC9('Nagano'), 'age': NO_AGE9('Nagano'),
    'food': {'text': 'Local habits: grilled chicken, soba noodles, salmon and game.', 'src': [NG_PC]},
    'try': [{'id': 'jp-shan-li', 'why': 'The region next door, the home of Koshu'}, {'id': 'jp-hokkaido', 'why': 'Also cool, with more white wine'}],
    'producers': PROD11('Nagano'),
}
C['jp-hokkaido'] = {
    'checked': '2026-12-22',
    'wine': 'Hokkaido', 'colour': 'White, light red, rosé and sparkling', 'grape': 'Kerner, Müller-Thurgau, Pinot noir',
    'say': [{'text': 'Hokkaido', 'ipa': '/hɒˈkaɪdəʊ/ (English)', 'easy': 'ho-KY-doh', 'src': [WIKT5('Hokkaido')]}],
    'taste': {'text': 'Whites: flowers, green apple or orange, with rich acidity. Reds: light, fruity or spicy.', 'src': [HK_PC]},
    'style': {'text': 'Fresh, light wines from the coldest wine region of Japan.', 'src': [HK_PC]},
    'grapes': {'text': 'German grapes such as Kerner and Müller-Thurgau do well. Yoichi is known for Pinot Noir.', 'src': [HK_PC, HK_N]},
    'levels': {'text': 'Only wine that has passed a test may show “GI Hokkaido” on the bottle.', 'src': [HK_PC]},
    'area': {'text': 'The large northern island of Japan. Yoichi, on the west coast, is the best-known wine town.', 'src': [HK_PC, HK_N]},
    'temp': NA('Not available: no checked source gives one temperature for all the wines of Hokkaido.'), 'glass': NA('Not available: no checked source gives a glass for Hokkaido wine.'), 'decant': NO_DEC9('Hokkaido'), 'age': NO_AGE9('Hokkaido'),
    'food': {'text': 'Kerner: cheese and other local food, says the winery that makes it.', 'src': [KIS14]},
    'try': [{'id': 'jp-nagano-wine', 'why': 'Also cool, but high in the mountains'}, {'id': 'de-pfalz', 'why': 'In Germany, one of the main homes of Kerner'}],
    'producers': PROD11('Hokkaido'),
}

from batch14_asia import HL_PC, SC_PC, NX_D, NX_F, NX_W, XJ_W, XJ_T, XJ_C, XJ_D, HB_W, HB_S, LY_D
DCN14 = lambda page, title: S5('https://www.decanterchina.com/en/wine-reviews/' + page, title, 'Decanter China', 'secondary')
XJ_R1 = DCN14('2016-decanter-asia-wine-awards-bronze-winning-chinese-wines/tiansai-vineyards-skyline-of-gobi-reserve-cabernet-sauvignon-yanqi-xinjiang-china-2014', 'Tiansai Vineyards, Reserve Cabernet Sauvignon 2014')
XJ_R2 = DCN14('2019-dwwa-award-winning-chinese-wines-gold-and-silver/tiansai-vineyards-skyline-of-gobi-red-label-selection-cabernet-sauvignon-yanqi-xinjiang-china-2015', 'Tiansai Vineyards, Red Label Cabernet Sauvignon 2015')
C['cn-helanshan-dong-lu-pu-tao-jiu'] = {
    'checked': '2026-12-22',
    'wine': 'Ningxia', 'colour': 'Red and white', 'grape': 'Cabernet Sauvignon, Marselan, Chardonnay',
    'say': [{'text': 'Ningxia', 'ipa': '/nɪŋˈʃjɑː/ (English)', 'easy': 'ning-SHYAH', 'src': [WIKT5('Ningxia')]}],
    'taste': {'text': 'Reds: deep, ripe and round, with dark fruit. Whites: fresh and balanced.', 'src': [HL_PC, NX_W, NX_D]},
    'style': {'text': 'Mostly full, dry reds in the style of Bordeaux. Newer wines are gentler, with less taste of oak.', 'src': [NX_D]},
    'grapes': {'text': 'Cabernet Sauvignon leads. Marselan is the rising star, and Chardonnay is the main white.', 'src': [NX_W, NX_D]},
    'levels': {'text': 'Ningxia ranks its wineries in steps, as Bordeaux does. The ranking is checked again every two years.', 'src': [NX_W]},
    'area': {'text': 'A dry, sunny strip in northern China, between Helan Mountain and the Yellow River.', 'src': [HL_PC]},
    'temp': NA('Not available: no checked source gives a temperature for Ningxia wine.'), 'glass': NA('Not available: no checked source gives a glass for Ningxia wine.'), 'decant': NO_DEC9('Ningxia'), 'age': NO_AGE9('Ningxia'),
    'food': {'text': 'Reds: grilled mutton skewers, beef and lamb.', 'src': [NX_F]},
    'try': [{'id': 'cn-xinjiang', 'why': 'Also dry and sunny, in the far north-west of China'}, {'id': 'cn-shacheng-pu-tao-jiu', 'why': 'The older wine region near Beijing'}],
    'producers': PROD11('Ningxia'),
}
C['cn-xinjiang'] = {
    'checked': '2026-12-22',
    'wine': 'Xinjiang', 'colour': 'Red, white and sweet', 'grape': 'Cabernet Sauvignon, Marselan, Chardonnay',
    'say': [{'text': 'Xinjiang', 'ipa': '/ˈʃɪnˈd͡ʒ(j)ɑŋ/ (English)', 'easy': 'SHIN-JAHNG', 'src': [WIKT5('Xinjiang')]}],
    'taste': {'text': 'Two tasted Cabernet Sauvignon reds: ripe blackcurrant, plum, spice and dark chocolate.', 'src': [XJ_R1, XJ_R2]},
    'style': {'text': 'Dry reds from the Yanqi Basin are the best known in the checked sources. The very sweet grapes of Turpan suit sweet wine.', 'src': [XJ_D, XJ_C]},
    'grapes': {'text': 'One leading winery is known for Marselan, Syrah and Chardonnay. In Turpan, most grapes are Sultana, for raisins.', 'src': [XJ_D, XJ_T]},
    'levels': NA('Not available: no checked source shows official quality levels for Xinjiang wine.'),
    'area': {'text': 'The far north-west of China: deserts, high mountains and very little rain.', 'src': [XJ_W, XJ_T]},
    'temp': NA('Not available: no checked source gives a temperature for Xinjiang wine.'), 'glass': NA('Not available: no checked source gives a glass for Xinjiang wine.'), 'decant': NO_DEC9('Xinjiang'), 'age': NO_AGE9('Xinjiang'),
    'food': NA('Not available: no reliable checked source gives food for Xinjiang wine.'),
    'try': [{'id': 'cn-helanshan-dong-lu-pu-tao-jiu', 'why': 'The most famous wine region of China, also dry'}, {'id': 'cn-shacheng-pu-tao-jiu', 'why': 'Cooler, near Beijing'}],
    'producers': PROD11('Xinjiang'),
}
C['cn-shacheng-pu-tao-jiu'] = {
    'checked': '2026-12-22',
    'wine': 'Shacheng', 'colour': 'Red, white and rosé', 'grape': 'Longyan, Cabernet Sauvignon, Marselan',
    'say': [{'text': 'Shacheng', 'na': 'The checked pages show no pronunciation for this name.', 'src': [SC_PC]}, {'text': 'Hebei', 'ipa': '/ˈhɜːbeɪ/ (English)', 'easy': 'HUR-bay', 'src': [WIKT5('Hebei')]}],
    'taste': {'text': 'Whites: fruity and fresh, with natural acidity. Reds: rich, with a good body. Rosés: soft and fruity.', 'src': [SC_PC]},
    'style': {'text': 'Balanced, fresh wines, says a winemaker of the area. Ningxia wines are often fuller.', 'src': [HB_S]},
    'grapes': {'text': 'Longyan is the local grape. Marselan grew here first in China. Many French grapes are allowed too.', 'src': [LY_D, HB_W, SC_PC]},
    'levels': {'text': 'One name, Shacheng, with no official steps in its rules.', 'src': [SC_PC]},
    'area': {'text': 'A basin between mountains in Hebei province, north-west of Beijing.', 'src': [HB_W, SC_PC]},
    'temp': NA('Not available: no checked source gives a temperature for Shacheng wine.'), 'glass': NA('Not available: no checked source gives a glass for Shacheng wine.'), 'decant': NO_DEC9('Shacheng'), 'age': NO_AGE9('Shacheng'),
    'food': {'text': 'A white blend with Longyan: spicy food, says a wine competition.', 'src': [S5('https://internationalwinechallenge.com/canopy/beverage_details?wid=152778', 'Great Wall Longyan White 2019', 'International Wine Challenge', 'secondary')]},
    'try': [{'id': 'cn-helanshan-dong-lu-pu-tao-jiu', 'why': 'Fuller reds from the dry north-west'}, {'id': 'cn-yantai-pu-tao-jiu', 'why': 'By the sea, in Shandong'}],
    'producers': PROD11('Shacheng'),
}

from batch14_asia import HR_PC, HR_W, HR_D, IN_D, IN_GI, NS_W, NS_S, IN_B, KA_T, KA_V, KA_I
C['cn-huanren-bing-jiu'] = {
    'checked': '2026-12-22',
    'wine': 'Huanren Icewine', 'colour': 'Golden, sweet', 'grape': 'Vidal Blanc',
    'say': [{'text': 'Huanren', 'na': 'The checked pages show no pronunciation for this name.', 'src': [WIKT5('Huanren')]}],
    'taste': {'text': 'Honey, peach and apricot. Very sweet, but fresh, with a long finish.', 'src': [HR_PC]},
    'style': {'text': 'Only one style: sweet ice wine, pressed from grapes that froze on the vine.', 'src': [HR_PC]},
    'grapes': {'text': 'Only Vidal, a white grape.', 'src': [HR_PC, HR_D]},
    'levels': {'text': 'The rules know only one level. Wineries use their own names for their better bottles.', 'src': [HR_PC, HR_D]},
    'area': {'text': 'Slopes around a lake in the cold north-east of China.', 'src': [HR_PC]},
    'temp': NA('Not available: no checked source gives a temperature for Huanren Icewine.'), 'glass': NA('Not available: no checked source gives a glass for Huanren Icewine.'), 'decant': NO_DEC9('Huanren Icewine'), 'age': NO_AGE9('Huanren'),
    'food': {'text': 'Chocolate desserts and cakes with berries. Also spicy Sichuan dishes.', 'src': [HR_W]},
    'try': [{'id': 'ca-niagara-peninsula', 'why': 'In Canada, also famous for ice wine from Vidal'}, {'id': 'cn-yantai-pu-tao-jiu', 'why': 'By the sea, with dry reds'}],
    'producers': PROD11('Huanren'),
}
C['in-nashik'] = {
    'checked': '2026-12-22',
    'wine': 'Nashik', 'colour': 'White, red and sparkling', 'grape': 'Chenin blanc, Sauvignon Blanc, Syrah',
    'say': [{'text': 'Nashik', 'na': 'The checked dictionary page shows no pronunciation.', 'src': [WIKT5('Nashik')]}],
    'taste': {'text': 'Chenin Blanc: pear, pineapple and citrus. Shiraz: berries and soft tannin.', 'src': [NS_S, IN_B]},
    'style': {'text': 'Fruity whites, full reds and fresh sparkling wines, many of them from Chenin Blanc.', 'src': [IN_D, NS_S]},
    'grapes': {'text': 'French grapes do well: Chenin Blanc, Sauvignon Blanc, Shiraz and Cabernet Sauvignon.', 'src': [NS_W]},
    'levels': {'text': 'One protected name, Nashik Valley Wine, with no steps.', 'src': [IN_GI]},
    'area': {'text': 'Hills in the west of India, 180 km from Mumbai.', 'src': [IN_D, NS_W]},
    'temp': {'text': 'Sauvignon Blanc: 8–10 °C. Shiraz: 16–18 °C.', 'src': [IN_B]},
    'glass': NA('Not available: no checked source gives a glass for Nashik wine.'), 'decant': NO_DEC9('Nashik'), 'age': NO_AGE9('Nashik'),
    'food': {'text': 'Chenin Blanc: fish curry and paneer tikka. Shiraz: kebabs, dal makhni and spicy chicken.', 'src': [NS_S, IN_B]},
    'try': [{'id': 'in-karnataka', 'why': 'The other main wine state of India, farther south'}, {'id': 'za-stellenbosch', 'why': 'In South Africa, also known for Chenin Blanc and Shiraz'}],
    'producers': PROD11('Nashik'),
}
C['in-karnataka'] = {
    'checked': '2026-12-22',
    'wine': 'Karnataka', 'colour': 'Red, white and sparkling', 'grape': 'Cabernet Sauvignon, Syrah, Viognier',
    'say': [{'text': 'Karnataka', 'ipa': '/kəɹˈnɑːtəkə/ (English)', 'easy': 'kur-NAH-tuh-kuh', 'src': [WIKT5('Karnataka')]}],
    'taste': {'text': 'One Viognier from Grover: peach, apricot, tropical fruit, flowers and a little honey.', 'src': [IN_B]},
    'style': {'text': 'The best-known wine is La Réserve, a red blend of Cabernet Sauvignon and Shiraz.', 'src': [IN_D]},
    'grapes': {'text': 'More than 12 wine grapes grow here, among them Cabernet Sauvignon, Merlot, Shiraz and Chenin Blanc.', 'src': [KA_I]},
    'levels': NA('Not available: no checked source shows official quality levels for Karnataka wine.'),
    'area': {'text': 'South-west India. The best-known vineyards are in the Nandi Hills, near Bengaluru.', 'src': [KA_T, IN_D]},
    'temp': {'text': 'Viognier: 8–10 °C.', 'src': [IN_B]},
    'glass': NA('Not available: no checked source gives a glass for Karnataka wine.'), 'decant': NO_DEC9('Karnataka'), 'age': NO_AGE9('Karnataka'),
    'food': {'text': 'Viognier: yellow dal with garlic, or dhansak, a Parsi stew.', 'src': [IN_B]},
    'try': [{'id': 'in-nashik', 'why': 'The best-known wine region of India'}, {'id': 'au-coonawarra', 'why': 'In Australia, also known for Cabernet and Shiraz'}],
    'producers': PROD11('Karnataka'),
}

# ---- Batch 15: France and Italy, third round ----
import batch15_france_italy as b15
FRW = lambda word: S5(f'https://fr.wiktionary.org/wiki/{word}', f'« {word} », prononciation (in French)', 'Wiktionnaire (CC BY-SA 4.0)', 'reliable')
C['fr-anjou'] = {
    'checked': '2026-12-22',
    'wine': 'Anjou', 'colour': 'White, red and sparkling', 'grape': 'Chenin blanc, Cabernet Franc, Cabernet Sauvignon',
    'say': [{'text': 'Anjou', 'ipa': '/ɑ̃.ʒu/ (French)', 'easy': 'ahn-ZHOO', 'src': [WIKT5('Anjou')]}],
    'taste': {'text': 'White: apple, pear and white flowers, fresh and lively. Red: red fruit, light and fresh.', 'src': [b15.AN_L, b15.AN_PC]},
    'style': {'text': 'Mostly dry white wine and light red wine. Some whites are a little sweet, and some wines sparkle.', 'src': [b15.AN_PC]},
    'grapes': {'text': 'White: at least 80% Chenin. Red: mostly Cabernet Franc and Cabernet Sauvignon. Anjou Gamay is a light red from Gamay.', 'src': [b15.AN_PC]},
    'levels': {'text': 'There is no higher level inside Anjou. Anjou Villages is a separate name, for fuller reds.', 'src': [b15.AN_PC, b15.AN_L]},
    'area': {'text': 'Slopes along the Loire around Angers. Dark slate in the west, pale chalk in the east.', 'src': [b15.AN_PC]},
    'temp': {'text': 'White: 8–10 °C. Red: 15 °C.', 'src': [b15.AN_H]},
    'glass': NA('Not available: no checked source gives a glass for Anjou.'), 'decant': NO_DEC9('Anjou'),
    'age': {'text': 'Drink it young. Reds are best within three years.', 'src': [b15.AN_PC, b15.AN_H]},
    'food': {'text': 'White: fish, asparagus risotto and young Comté cheese. Red: white or red meat, roasted vegetables and goat’s cheese.', 'src': [b15.AN_L, b15.AN_H]},
    'foods': ['seafood', 'cheese', 'meat', 'veg'],
    'try': [{'id': 'fr-saumur', 'why': 'The neighbour in the east, with the same grapes on chalk'}, {'id': 'fr-savennieres', 'why': 'Dry Chenin from slate slopes near Angers'}, {'id': 'fr-rose-d-anjou', 'why': 'The light rosé of the same land'}],
    'producers': PROD11('Anjou'),
}
C['fr-chinon'] = {
    'checked': '2026-12-22',
    'wine': 'Chinon', 'colour': 'Mostly red, some rosé and white', 'grape': 'Cabernet Franc, Chenin blanc',
    'say': [{'text': 'Chinon', 'ipa': '[ʃi.nɔ̃] (French)', 'easy': 'shee-NOHN', 'src': [S5('https://fr.wikipedia.org/wiki/Chinon', 'Chinon, prononciation (in French)', 'Wikipédia (CC BY-SA 4.0)', 'reliable')]}],
    'taste': {'text': 'Red: raspberry, cherry and blackcurrant, with soft tannin. White: citrus, honey and quince.', 'src': [b15.CH_H, b15.CH_PC]},
    'style': {'text': 'Nine bottles in ten are dry red wine. Some are light and fruity, others fuller and made to keep.', 'src': [b15.CH_PC]},
    'grapes': {'text': 'Red and rosé: Cabernet Franc, with a little Cabernet Sauvignon at most. White: only Chenin.', 'src': [b15.CH_PC]},
    'levels': {'text': 'One level only. Names of vineyards on a label are not an official rank.', 'src': [b15.CH_PC]},
    'area': {'text': 'Along the river Vienne, near the place where it meets the Loire. Chalk slopes, sand and gravel.', 'src': [b15.CH_PC]},
    'temp': {'text': 'Red: 14–16 °C. White and rosé: 12 °C.', 'src': [b15.CH_H]},
    'glass': NA('Not available: no checked source gives a glass for Chinon.'), 'decant': NO_DEC9('Chinon'),
    'age': {'text': 'Red: 5–10 years. White: up to 5 years. Rosé: drink it young.', 'src': [b15.CH_H]},
    'food': {'text': 'Red: red meat, game and cheese. Rosé: cold meats. White: river fish and goat’s cheese.', 'src': [b15.CH_H]},
    'foods': ['meat', 'cheese', 'seafood'],
    'try': [{'id': 'fr-bourgueil', 'why': 'Cabernet Franc from the other side of the Loire'}, {'id': 'fr-saumur-champigny', 'why': 'Also red Cabernet Franc on chalk, a little to the west'}],
    'producers': PROD11('Chinon'),
}
C['fr-cahors'] = {
    'checked': '2026-12-22',
    'wine': 'Cahors', 'colour': 'Dark red', 'grape': 'Malbec',
    'say': [{'text': 'Cahors', 'ipa': '/ka.ɔʁ/ (French)', 'easy': 'kah-OR', 'src': [FRW('Cahors')]}],
    'taste': {'text': 'Prune, blackberry and blackcurrant, with spice and cocoa. Full, with firm tannin.', 'src': [b15.CA_H, b15.CA_PC]},
    'style': {'text': 'Always a dry red wine, very dark when young. Some bottles are fruity and easy, others strong and made to keep.', 'src': [b15.CA_PC]},
    'grapes': {'text': 'At least 70% Malbec. The rest can be Merlot and Tannat.', 'src': [b15.CA_PC]},
    'levels': {'text': 'One level only. The rules know no crus.', 'src': [b15.CA_PC]},
    'area': {'text': 'Terraces and limestone hills along the winding river Lot, in south-west France.', 'src': [b15.CA_PC]},
    'temp': {'text': '17–18 °C.', 'src': [b15.CA_H]},
    'glass': NA('Not available: no checked source gives a glass for Cahors.'), 'decant': NO_DEC9('Cahors'),
    'age': {'text': '4–8 years; the best years 10 and more. Two or three years of rest make a strong Cahors softer.', 'src': [b15.CA_H]},
    'food': {'text': 'Duck confit, game, bean stew (cassoulet), mushrooms, and blue cheese such as Roquefort.', 'src': [b15.CA_H]},
    'foods': ['meat', 'cheese', 'poultry'],
    'try': [{'id': 'fr-madiran', 'why': 'Another strong red of the south-west, from Tannat'}, {'id': 'ar-mendoza', 'why': 'The world’s best-known home of Malbec, in Argentina'}],
    'producers': PROD11('Cahors'),
}

C['fr-madiran'] = {
    'checked': '2026-12-22',
    'wine': 'Madiran', 'colour': 'Dark red', 'grape': 'Tannat',
    'say': [{'text': 'Madiran', 'ipa': '/ma.di.ʁɑ̃/ (French)', 'easy': 'mah-dee-RAHN', 'src': [FRW('Madiran')]}],
    'taste': {'text': 'Raspberry, black fruit, juniper and spice. Rich and firm, with a fresh finish.', 'src': [b15.MD_H, b15.MD_PC]},
    'style': {'text': 'Always a dry red wine. Most are strong and made to keep; some are soft and fruity for early drinking.', 'src': [b15.MD_H, b15.MD_PC]},
    'grapes': {'text': 'At least 60% Tannat. The rest: Cabernet Franc, Cabernet Sauvignon, Fer or Manseng Noir.', 'src': [b15.MD_PC]},
    'levels': {'text': 'One level only. The rules know no crus.', 'src': [b15.MD_PC]},
    'area': {'text': 'Steep ridges near the river Adour, at the foot of the Pyrenees. About 1,300 hectares.', 'src': [b15.MD_PC]},
    'temp': {'text': '16–17 °C.', 'src': [b15.MD_H]},
    'glass': NA('Not available: no checked source gives a glass for Madiran.'), 'decant': NO_DEC9('Madiran'),
    'age': {'text': '5–10 years.', 'src': [b15.MD_H]},
    'food': {'text': 'Bean stew (cassoulet), duck, game, sheep’s cheese from the Pyrenees and blue cheese.', 'src': [b15.MD_H]},
    'foods': ['meat', 'poultry', 'cheese'],
    'try': [{'id': 'fr-irouleguy', 'why': 'Tannat from the Basque mountains'}, {'id': 'fr-cahors', 'why': 'The other dark red of the south-west, from Malbec'}],
    'producers': PROD11('Madiran'),
}
C['fr-languedoc'] = {
    'checked': '2026-12-22',
    'wine': 'Languedoc', 'colour': 'Rosé, red and white', 'grape': 'Grenache, Syrah, Mourvèdre',
    'say': [{'text': 'Languedoc', 'ipa': '/lɑ̃ɡ.dɔk/ (French)', 'easy': 'lahng-DOK', 'src': [WIKT5('Languedoc')]}],
    'taste': {'text': 'Red: raspberry, blackcurrant, spice and pepper. Rosé: flowers and cherry. White: apricot, citrus and honey.', 'src': [b15.LG_H, b15.LG_PC]},
    'style': {'text': 'Dry blends of two or more grapes. Half is rosé, about 40% is red, and the rest is white.', 'src': [b15.LG_PC, b15.LG_C]},
    'grapes': {'text': 'Red and rosé: Grenache, Syrah and Mourvèdre, often with Carignan and Cinsaut. White: Grenache Blanc, Clairette, Roussanne, Marsanne, Vermentino and others.', 'src': [b15.LG_PC, b15.LG_C]},
    'levels': {'text': 'The regional name is the base. Some villages and areas may add their own name, such as Pézenas or Cabrières, with stricter rules.', 'src': [b15.LG_PC]},
    'area': {'text': 'About 7,900 hectares along the Mediterranean, from Nîmes to the Spanish border.', 'src': [b15.LG_C]},
    'temp': {'text': 'Red: 15–17 °C. White: 10–12 °C. Rosé: 8–10 °C.', 'src': [b15.LG_H]},
    'glass': NA('Not available: no checked source gives a glass for Languedoc.'), 'decant': NO_DEC9('Languedoc'),
    'age': {'text': 'Red: 2–4 years; the best years 8–10. White and rosé: 1–3 years.', 'src': [b15.LG_H]},
    'food': {'text': 'Red: red or white meat. Rosé: cold meats, stuffed tomatoes, squid and North African dishes. White: fish and fish soup.', 'src': [b15.LG_H]},
    'foods': ['meat', 'seafood', 'veg'],
    'try': [{'id': 'fr-corbieres', 'why': 'Red blends from the hills nearer to Spain'}, {'id': 'fr-cotes-du-rhone', 'why': 'Also Grenache and Syrah, from the Rhône'}],
    'producers': PROD11('Languedoc'),
}
C['fr-cotes-de-provence'] = {
    'checked': '2026-12-22',
    'wine': 'Côtes de Provence', 'colour': 'Mostly pale rosé, some red and white', 'grape': 'Grenache, Cinsaut, Syrah',
    'say': [{'text': 'Provence', 'ipa': '/pʁɔ.vɑ̃s/ (French)', 'easy': 'proh-VAHNS', 'src': [WIKT5('Provence')]}],
    'taste': {'text': 'Rosé: citrus, red fruit, exotic fruit and flowers, dry and fresh. Red: strawberry, cherry and blackcurrant. White: lemon and white flowers.', 'src': [b15.PR_T, b15.PR_H]},
    'style': {'text': 'Almost nine bottles in ten are dry, pale rosé. Reds are light and fruity, or strong and made to keep.', 'src': [b15.PR_PC]},
    'grapes': {'text': 'Rosé and red: mostly Grenache, Cinsaut, Syrah, Mourvèdre and Tibouren. White: Vermentino (Rolle), Clairette, Semillon and Ugni Blanc.', 'src': [b15.PR_PC]},
    'levels': {'text': 'Some areas may add their name under stricter rules: Sainte-Victoire, Fréjus, La Londe and Pierrefeu. “Cru classé” stands on a few estates listed in 1955.', 'src': [b15.PR_PC, b15.PR_C]},
    'area': {'text': 'About 20,300 hectares between Marseille and Nice, from the sea to the hills. Limestone in the west, crystalline rock in the east.', 'src': [b15.PR_C, b15.PR_H]},
    'temp': {'text': 'Rosé and white: 10–12 °C. Red: 14 °C.', 'src': [b15.PR_H]},
    'glass': NA('Not available: no checked source gives a glass for Côtes de Provence.'), 'decant': NO_DEC9('Côtes de Provence'),
    'age': {'text': 'Rosé and white: drink them young. Red: 5–8 years.', 'src': [b15.PR_H]},
    'food': {'text': 'Rosé: cold starters, fish soup, grilled meat and soft cheese. Red: lamb and beef stew. White: grilled fish and goat’s cheese.', 'src': [b15.PR_H, b15.PR_T]},
    'foods': ['seafood', 'meat', 'cheese', 'veg'],
    'try': [{'id': 'fr-bandol', 'why': 'Strong reds from Mourvèdre on the same coast'}, {'id': 'fr-coteaux-d-aix-en-provence', 'why': 'The neighbour in the west, also known for rosé'}],
    'producers': PROD11('Côtes de Provence'),
}

SHEET15 = lambda url, title, who: S5(url, title, who, 'secondary')
CAP15 = SHEET15('https://www.arnaldocaprai.it/en/vino/red-belvedere-knoll', 'Poggio Belvedere Rosso, Umbria Rosso IGT', 'Arnaldo Caprai (producer)')
CEV15 = SHEET15('https://www.terrecevico.com/wp-content/uploads/2019/08/Colli-Amerini-Umbria-Rosso-IGT.pdf', 'Colli Amerini, Umbria Rosso IGT: technical sheet', 'Terre Cevico (producer)')
GRE15 = SHEET15('https://www.terrecevico.com/wp-content/uploads/2019/08/Colli-Amerini-Grechetto-Umbria-IGT.pdf', 'Colli Amerini, Grechetto Umbria IGT: technical sheet', 'Terre Cevico (producer)')
FOL15 = SHEET15('https://winefolly.com/deep-dive/a-guide-to-umbrian-wine/', 'A simple guide to wines of Umbria', 'Wine Folly')
MAS15 = SHEET15('https://www.masciarelli.it/wp-content/uploads/2024/03/CS_pecorino_eng.pdf', 'Castello di Semivicoli, Abruzzo Pecorino DOC: technical sheet', 'Masciarelli (producer)')
VAL15 = SHEET15('https://vinopolis.mx/wp-content/uploads/2024/01/Valori-Masciarelli_Pecorino_EN.pdf', 'Valori, Abruzzo Pecorino DOC: technical sheet', 'Valori (producer)')
VER15 = SHEET15('https://irp.cdn-website.com/e45a57db/files/uploaded/Giada+Verdeca+TS.pdf', 'Giada, Verdeca IGP Puglia: technical sheet', 'Giada (producer sheet)')
LAP15 = SHEET15('https://irp.cdn-website.com/e45a57db/files/uploaded/Lapis+Susumaniello+Rose+TS.pdf', 'Lapis, Susumaniello Rosato IGP Puglia: technical sheet', 'Lapis (producer sheet)')
NDT15 = SHEET15('https://sanmarzano.wine/technical-sheet/talo-nero-di-troia_eng.pdf', 'Talò Nero di Troia, Puglia IGP: technical sheet', 'San Marzano (producer)')
C['it-umbria'] = {
    'checked': '2026-12-22',
    'wine': 'Umbria (IGT)', 'colour': 'Red, white and rosé', 'grape': 'Many grapes are allowed',
    'say': [{'text': 'Umbria', 'ipa': '/ˈum.brja/ (Italian)', 'easy': 'OOM-bryah', 'src': [WIKT5('Umbria')]}],
    'taste': {'text': 'Red: ruby, savoury, with good body; many smell of red fruit. White: fresh and lightly fruity.', 'src': [b15.UM_PC, CEV15]},
    'style': {'text': 'Mostly easy dry wines. The rules also allow sweet, lightly sparkling and dried-grape (passito) wines.', 'src': [b15.UM_PC, CEV15]},
    'grapes': {'text': 'Any grape allowed in Umbria. Sangiovese is the most common in the region, then Trebbiano and Grechetto. A grape named on the label is at least 85% of the wine.', 'src': [b15.UM_I, b15.UM_R]},
    'levels': {'text': 'This is a regional wine with broad rules. Some growers choose it to be free to try other blends. Smaller areas, such as Montefalco or Orvieto, have stricter rules.', 'src': [b15.UM_D, b15.UM_PC]},
    'area': {'text': 'The whole region, in the centre of Italy: hills with many kinds of soil. About 2,800 hectares made this wine in 2018.', 'src': [b15.UM_PC, b15.UM_I]},
    'temp': {'text': 'Red: 16–18 °C. White from Grechetto: 10–12 °C.', 'src': [CEV15, CAP15, GRE15]},
    'glass': NA('Not available: no checked source gives a glass for Umbria.'), 'decant': NO_DEC9('Umbria'),
    'age': NA('Not available: no checked source says how long Umbria IGT keeps.'),
    'food': {'text': 'Red: red meat, roasts, game and aged cheese. White from Grechetto: shellfish and seafood starters.', 'src': [CEV15, CAP15, GRE15]},
    'foods': ['meat', 'cheese', 'seafood'],
    'try': [{'id': 'it-montefalco', 'why': 'Reds from Sangiovese with some Sagrantino'}, {'id': 'it-orvieto', 'why': 'The best-known white of Umbria'}],
    'producers': PROD11('Umbria'),
}
C['it-abruzzo'] = {
    'checked': '2026-12-22',
    'wine': 'Abruzzo', 'colour': 'White, red and rosé', 'grape': 'Montepulciano, Trebbiano',
    'say': [{'text': 'Abruzzo', 'ipa': '/aˈbrut.t͡so/ (Italian)', 'easy': 'ah-BROOT-tsoh', 'src': [WIKT5('Abruzzo')]}],
    'taste': {'text': 'Red: red fruit and spice, with some tannin. White: fruity and fresh. Pecorino: sage, thyme, peach and citrus.', 'src': [b15.AB_PC, MAS15, VAL15, b15.AB_D]},
    'style': {'text': 'Mostly dry white, red and rosé. There are also sparkling wines, and strong wines from dried grapes, from dry to sweet.', 'src': [b15.AB_PC]},
    'grapes': {'text': 'White: at least 85% Trebbiano. Red and rosé: at least 85% Montepulciano. Some whites carry the name of one local grape, such as Pecorino or Passerina.', 'src': [b15.AB_PC]},
    'levels': {'text': 'Superiore and Riserva exist only for wines from four sub-areas: Terre di Chieti, Terre Aquilane, Colline Pescaresi and Colline Teramane.', 'src': [b15.AB_PC]},
    'area': {'text': 'Hills between the Adriatic Sea and the high mountains, up to 1,000 metres. Hot days, cool nights.', 'src': [b15.AB_PC]},
    'temp': {'text': 'Pecorino: 10–12 °C. For the red, no checked source gives a number.', 'src': [MAS15, VAL15]},
    'glass': NA('Not available: no checked source gives a glass for Abruzzo.'), 'decant': NO_DEC9('Abruzzo'),
    'age': NA('Not available: no checked source gives a number of years for Abruzzo.'),
    'food': {'text': 'Pecorino: starters, raw fish, other fish dishes and cheese.', 'src': [MAS15, VAL15]},
    'foods': ['seafood', 'cheese'],
    'try': [{'id': 'it-montepulciano-d-abruzzo', 'why': 'The famous red of the same region'}, {'id': 'it-cerasuolo-d-abruzzo', 'why': 'A deep pink wine from Montepulciano'}],
    'producers': PROD11('Abruzzo'),
}
C['it-puglia'] = {
    'checked': '2026-12-22',
    'wine': 'Puglia (IGT)', 'colour': 'Red, rosé and white', 'grape': 'Many grapes are allowed',
    'say': [{'text': 'Puglia', 'ipa': '/ˈpuʎ.ʎa/ (Italian)', 'easy': 'POOL-yah', 'src': [WIKT5('Puglia')]}],
    'taste': {'text': 'Red from Nero di Troia: violet, cherry, blackberry and pepper. Rosé: strawberry, rose and grapefruit. White from Verdeca: white fruit and citrus.', 'src': [NDT15, LAP15, VER15]},
    'style': {'text': 'Red, rosé and white, from dry to sweet. The rules also allow sparkling, very young (novello) and dried-grape wines.', 'src': [b15.PU_PC]},
    'grapes': {'text': 'Any grape allowed in Puglia, such as Negroamaro, Primitivo, Nero di Troia and Susumaniello for red. A grape named on the label is at least 85% of the wine.', 'src': [b15.PU_PC, b15.PU_I]},
    'levels': {'text': 'This is a regional wine with broad rules. Smaller areas, such as Castel del Monte or Salice Salentino, have stricter rules.', 'src': [b15.PU_PC, b15.PU_R]},
    'area': {'text': 'The whole region, the heel of Italy: low, sunny land by the sea. About 8,000 hectares made this wine in 2018.', 'src': [b15.PU_PC, b15.PU_R, b15.PU_I]},
    'temp': {'text': 'Red from Nero di Troia: 16–18 °C. White from Verdeca: 8–10 °C. Rosé: 5–10 °C.', 'src': [NDT15, VER15, LAP15]},
    'glass': NA('Not available: no checked source gives a glass for Puglia.'), 'decant': NO_DEC9('Puglia'),
    'age': NA('Not available: no checked source says how long Puglia IGT keeps.'),
    'food': {'text': 'Red: lasagna, pasta with meat sauce, steak and medium-aged cheese. White and rosé: fish, white meat and vegetable dishes.', 'src': [NDT15, VER15, LAP15]},
    'foods': ['pasta', 'meat', 'cheese', 'seafood', 'veg'],
    'try': [{'id': 'it-salice-salentino', 'why': 'Reds led by Negroamaro, from the south of the region'}, {'id': 'it-primitivo-di-manduria', 'why': 'Red from Primitivo, from the same region'}],
    'producers': PROD11('Puglia'),
}

INS16 = S5('https://argentina.gob.ar/sites/default/files/2018/10/anuario_superficie_2024.pdf', 'Informe anual de superficie 2024 (in Spanish)', 'Instituto Nacional de Vitivinicultura (INV)')
PAT16 = S5('https://eeeuu.cancilleria.gob.ar/userfiles/treasure_hunting_for_wines_in_patagonia_0.pdf', 'Treasure hunting for wines in Patagonia (slides)', 'Embassy of Argentina in the United States')
PAD16 = S5('https://www.decanter.com/argentina-2014-coverage/patagonia-the-southernmost-region-in-argentina-30598/', 'Patagonia: the southernmost region in Argentina (with Wines of Argentina)', 'Decanter', 'secondary')
CAN16 = S5('https://www.decanter.com/wine-reviews/argentina/patagonia/humberto-canale-estate-pinot-noir-rio-negro-2016-27312', 'Humberto Canale Estate Pinot Noir, Río Negro 2016', 'Decanter', 'secondary')
SJB16 = S5('https://blog.winesofargentina.com/?p=13664', 'The wines of San Juan: the road to freshness (in Spanish)', 'Wines of Argentina')
SJP16 = S5('https://api.winesofargentina.org/uploads/web/regiones/cuyo/san-juan/pdf/PROVINCE-SAN-JUAN-ENG.pdf', 'San Juan (INV figures, end of 2024)', 'Wines of Argentina')
MOR16 = S5('https://southamericawineguide.com/tasting-note/finca-las-moras-gran-syrah/', 'Finca Las Moras Gran Syrah: tasting note', 'South America Wine Guide', 'secondary')
LRB16 = S5('https://blog.winesofargentina.com/?p=20980', 'La Rioja and the Famatina Valley', 'Wines of Argentina')
LRV16 = S5('https://blog.winesofargentina.com/?p=15342', 'The valleys of La Rioja', 'Wines of Argentina')
LRP16 = S5('https://api.winesofargentina.org/uploads/web/regiones/cuyo/la-rioja/pdf/PROVINCE-LA-RIOJA-ENG.pdf', 'La Rioja (INV figures, end of 2024)', 'Wines of Argentina')
LRS16 = S5('https://la-riojana.squarespace.com/santa-florentina', 'Santa Florentina wines', 'La Riojana (producer)', 'secondary')
LRE16 = S5('https://www.systembolaget.se/623108', 'Ecologica Familias Torrontés Chardonnay 2026, Famatina (in Swedish)', 'Systembolaget', 'secondary')
C['ar-patagonia'] = {
    'checked': '2026-12-22',
    'wine': 'Patagonia Pinot Noir and Malbec', 'colour': 'Mostly red', 'grape': 'Malbec, Merlot, Pinot Noir',
    'say': [{'text': 'Patagonia', 'ipa': '/pataˈɡonja/', 'easy': 'pah-tah-GOH-nyah', 'src': [WIKT5('Patagonia')]}],
    'taste': {'text': 'Pinot Noir from Río Negro: sour cherry, a savoury side, sweet spice from oak, and soft tannins.', 'src': [CAN16]},
    'style': {'text': 'Fruity, scented wines with a strong colour and fresh acidity. The grapes ripen slowly, because the nights are cool.', 'src': [PAD16, PAT16]},
    'grapes': {'text': 'In the four provinces, Malbec leads with about 1,072 hectares. Pinot Noir has 404, Merlot 402 and Cabernet Sauvignon 342. Chardonnay and Sauvignon Blanc are the main fine whites.', 'src': [INS16, PAD16]},
    'levels': {'text': 'One official wine area (I.G.) that covers several provinces. Río Negro, Neuquén, La Pampa and Chubut also have names of their own. The name says where the grapes grew, not how good the wine is.', 'src': [INV10, PAT16]},
    'area': {'text': 'The far south of Argentina. Most vines grow in the river valleys of Neuquén and Río Negro. A few grow in Chubut, as far south as 45.5°, which is very far south for wine.', 'src': [PAT16, S5('https://blog.winesofargentina.com/destacadas/patagonia/', 'Patagonian valleys, the last southern frontier', 'Wines of Argentina')]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Patagonia'), 'age': NO_AGE9('Patagonia'),
    'food': NA('Not available: the checked pages name no dishes for the wines of Patagonia.'),
    'try': [{'id': 'ar-mendoza', 'why': 'Argentina’s largest wine region, with much more Malbec'}, {'id': 'nz-central-otago', 'why': 'Pinot Noir from another far southern place'}, {'id': 'ar-valle-de-uco', 'why': 'Fresh wines, but from high in the Andes'}],
    'producers': PROD11('Patagonia'),
}
C['ar-san-juan'] = {
    'checked': '2026-12-22',
    'wine': 'San Juan Syrah and Malbec', 'colour': 'Red and white', 'grape': 'Malbec, Bonarda, Syrah',
    'say': [{'text': 'San Juan', 'ipa': '/ˌsan ˈxwan/', 'easy': 'sahn HWAHN', 'src': [WIKT5('San_Juan')]}],
    'taste': {'text': 'Syrah: juicy black fruit, pepper and a meaty note, with a full body. White Chardonnay from Pedernal: citrus and pear.', 'src': [MOR16, SJB16]},
    'style': {'text': 'Warm valleys give soft, fruity wines to drink young. High valleys such as Pedernal and Calingasta give fresher wines with more depth.', 'src': [SJB16, UCO10]},
    'grapes': {'text': 'Malbec, Bonarda and Syrah are the main red grapes. The pink Cereza covers even more land, but it mostly goes into simple wine. Pedro Giménez leads the whites.', 'src': [SJP16, INS16]},
    'levels': {'text': 'One official wine area (I.G.) with smaller ones inside it, such as Valle del Tulum, Valle del Pedernal and Calingasta. The name says where the grapes grew, not how good the wine is.', 'src': [INV10, SJP16]},
    'area': {'text': 'The province north of Mendoza, at the foot of the Andes. It is the second-largest wine province of Argentina. It is dry and sunny, and vines grow from 550 m up to 2,000 m.', 'src': [SJP16]},
    'temp': {'text': 'San Juan Syrah: 15–18 °C.', 'src': [MOR16]}, 'glass': MIX_GLASS9, 'decant': NO_DEC9('San Juan'), 'age': NO_AGE9('San Juan'),
    'food': {'text': 'Syrah: lamb, spicy food, or a choripán, a grilled sausage in bread.', 'src': [MOR16]},
    'foods': ['meat', 'pork'],
    'try': [{'id': 'ar-mendoza', 'why': 'The larger neighbour to the south, led by Malbec'}, {'id': 'ar-la-rioja-argentina', 'why': 'The neighbour to the north, led by white Torrontés'}, {'id': 'au-barossa-valley', 'why': 'Full Syrah, called Shiraz, from another warm place'}],
    'producers': PROD11('San Juan'),
}
C['ar-la-rioja-argentina'] = {
    'checked': '2026-12-22',
    'wine': 'La Rioja Argentina Torrontés', 'colour': 'White and red', 'grape': 'Torrontés Riojano, Malbec, Cabernet Sauvignon',
    'say': [{'text': 'La Rioja', 'ipa': '/la ˈrjoxa/', 'easy': 'lah ree-OH-hah', 'src': [WIKT5('La_Rioja')]}],
    'taste': {'text': 'Torrontés: orange blossom and rose, with tropical and citrus fruit. Reds: rich fruit and ripe tannins.', 'src': [LRV16]},
    'style': {'text': 'Scented white wines, now picked earlier so that they stay fresh. The reds have a deep colour and a full flavour.', 'src': [LRV16]},
    'grapes': {'text': 'Torrontés Riojano covers 1,680 hectares, about 29% of the wine vineyard. Malbec, Cabernet Sauvignon, Bonarda and Syrah follow.', 'src': [LRP16]},
    'levels': {'text': 'One official wine area (I.G.) with smaller ones inside it, such as Valles del Famatina. The name says where the grapes grew, not how good the wine is.', 'src': [INV10, LRP16]},
    'area': {'text': 'A dry, warm province in the north-west of Argentina. It is not the Spanish Rioja. Most vines grow near Chilecito, between two mountain chains, from 770 m up to 1,850 m.', 'src': [LRP16, LRV16]},
    'temp': {'text': 'White with Torrontés and Chardonnay: 8–10 °C.', 'src': [LRE16]}, 'glass': MIX_GLASS9, 'decant': NO_DEC9('La Rioja Argentina'), 'age': NO_AGE9('La Rioja Argentina'),
    'food': {'text': 'White: fish, chicken or pasta with a creamy sauce. Malbec: spaghetti bolognese, grilled steak or cheese.', 'src': [LRS16, LRE16]},
    'foods': ['seafood', 'poultry', 'pasta', 'meat', 'cheese'],
    'try': [{'id': 'ar-salta', 'why': 'Torrontés from even higher vineyards'}, {'id': 'ar-san-juan', 'why': 'The neighbour to the south, known for Syrah'}, {'id': 'ar-mendoza', 'why': 'Argentina’s largest wine region'}],
    'producers': PROD11('La Rioja Argentina'),
}

EMG16 = S5('https://www.alice.cnptia.embrapa.br/alice/bitstream/doc/1142177/1/IGs-RS-Cap5.pdf', 'The wine names of Rio Grande do Sul, chapter 5 (in Portuguese)', 'Embrapa Uva e Vinho')
EMI16 = S5('https://www.alice.cnptia.embrapa.br/alice/bitstream/doc/543122/1/101652008p.6390.pdf', 'Grape varieties for wine and juice (in Portuguese)', 'Embrapa Uva e Vinho')
EMT16 = S5('https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/543899/1/temperaturavinho.pdf', 'The serving temperature of wine (in Portuguese)', 'Embrapa Uva e Vinho')
EMP16 = S5('https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/943803/1/142412012p.12.pdf', 'Pinot Noir in the south of Brazil (in Portuguese)', 'Embrapa Uva e Vinho')
SGD16 = S5('https://www.decanter.com/wine-travel/south-america/brazil-wineries-serra-gaucha-413347/', 'Serra Gaúcha: travel guide', 'Decanter', 'secondary')
CGF16 = S5('https://www.gov.br/inpi/pt-br/servicos/indicacoes-geograficas/arquivos/fichas-tecnicas-de-indicacoes-geograficas/CampanhaGachaalteracao27maio25.pdf', 'Technical sheet: Campanha Gaúcha (in Portuguese)', 'INPI, Brazil')
CGC16 = S5('https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/1186413/1/Cap12-IGCampanha-toniettoEtal.pdf', 'Rule book of the wines of Campanha Gaúcha (in Portuguese)', 'Embrapa Uva e Vinho')
ELW16 = S5('https://en.wikipedia.org/wiki/Elqui_Valley_(wine_region)', 'Elqui Valley (wine region)', 'Wikipedia', 'secondary')
ELC16 = S5('https://www.cellartours.com/chile/wine-regions/elqui', 'Elqui: wine region guide', 'Cellar Tours', 'secondary')
ELM16 = S5('https://www.meteored.cl/noticias/ocio/vinos-de-altura-en-chile-conoce-tres-vinas-emplazadas-a-mas-de-900-metros-de-altitud.html', 'High-altitude wines of Chile (in Spanish)', 'Meteored Chile', 'secondary')
FAL16 = S5('https://decanter.com/wine-reviews/chile/elqui-valley/falernia-titon-reserva-syrah-elqui-valley-chile-2019-76623', 'Falernia, Titón Reserva Syrah, Elqui Valley 2019', 'Decanter', 'secondary')
FAM16 = S5('https://www.decanter.com/reviews/elqui-valley/falernia-syrah-elqui-valley-chile-2010/', 'Falernia, Syrah, Elqui Valley 2010', 'Decanter', 'secondary')
C['br-serra-gaucha'] = {
    'checked': '2026-12-22',
    'wine': 'Serra Gaúcha sparkling wine and Merlot', 'colour': 'Sparkling, red and white', 'grape': 'Merlot, Chardonnay, Pinot Noir',
    'say': [{'text': 'Serra Gaúcha', 'ipa': '/ˈsɛ.ʁɐ ɡaˈu.ʃɐ/', 'easy': 'SEH-hah gah-OO-shah', 'src': [WIKT5('serra'), WIKT5('ga%C3%BAcho')]}],
    'taste': {'text': 'Brut sparkling wine: lemon, with a little yeast and toast, and crisp acidity. Sweet Moscatel sparkling: flowers. Merlot: raspberry and blackberry.', 'src': [EMG16]},
    'style': {'text': 'Best known for sparkling wine. The grapes for it are picked early, which suits the humid summers. Merlot is the leading fine red.', 'src': [SGD16, EMP16]},
    'grapes': {'text': 'Merlot, Chardonnay and Pinot Noir lead the fine wines. American grapes such as Isabella go into grape juice and simple table wine.', 'src': [SGD16, EMP16, EMI16]},
    'levels': {'text': 'The name Serra Gaúcha is not protected itself. Six smaller areas inside it are, such as Vale dos Vinhedos, Pinto Bandeira and Altos Montes.', 'src': [EMG16]},
    'area': {'text': 'Green hills in the far south of Brazil, near the town of Bento Gonçalves. About 80% of the wine of the country is made here.', 'src': [SGD16]},
    'temp': {'text': 'Brut sparkling wine: about 8 °C, says the Brazilian wine institute Embrapa. Colder than that, the bubbles feel sharp.', 'src': [EMT16]},
    'glass': MIX_GLASS9, 'decant': NO_DEC9('Serra Gaúcha'), 'age': {'text': 'Drink most sparkling wines young. In Vale dos Vinhedos they are best within three years.', 'src': [EMG16]},
    'food': NA('Not available: the checked pages name no dishes for the wines of Serra Gaúcha.'),
    'try': [{'id': 'br-vale-dos-vinhedos', 'why': 'The first protected wine name of Brazil, inside Serra Gaúcha'}, {'id': 'br-campanha-gaucha', 'why': 'Warmer and drier, on the border with Uruguay'}],
    'producers': PROD11('Serra Gaúcha'),
}
C['br-campanha-gaucha'] = {
    'checked': '2026-12-22',
    'wine': 'Campanha Gaúcha Tannat', 'colour': 'Red, white, rosé and sparkling', 'grape': 'Tannat, Cabernet Sauvignon, Chardonnay',
    'say': [{'text': 'Campanha Gaúcha', 'ipa': '/kɐ̃ˈpɐ̃.ɲɐ ɡaˈu.ʃɐ/', 'easy': 'kahm-PAH-nyah gah-OO-shah', 'src': [WIKT5('campanha'), WIKT5('ga%C3%BAcho')]}],
    'taste': {'text': 'Reds: ripe fruit and a soft, full body. Tannat adds mint and spice. Chardonnay smells of pineapple.', 'src': [EMG16]},
    'style': {'text': 'Soft reds with a good body, and light, easy whites to drink young. Tannat is the strong one, with a deep colour and firm tannins. Sparkling wines are light and fresh.', 'src': [EMG16]},
    'grapes': {'text': 'Main reds: Merlot, Cabernet Sauvignon and Tannat. Main white: Chardonnay. The rules allow 36 grapes, all of them European.', 'src': [CGC16, CGF16]},
    'levels': {'text': 'One protected name (an IP, a “place of origin”), with no steps inside it.', 'src': [CGF16]},
    'area': {'text': 'Open grassland in the far south of Brazil, on the borders with Uruguay and Argentina. It is the warmest wine region in the south of the country.', 'src': [EMG16]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Campanha Gaúcha'),
    'age': {'text': 'Most whites are made to drink young. Tannat can age longer and grows more complex.', 'src': [EMG16]},
    'food': NA('Not available: the checked pages name no dishes for the wines of Campanha Gaúcha.'),
    'try': [{'id': 'br-serra-gaucha', 'why': 'Cooler, wetter hills, known for sparkling wine'}, {'id': 'fr-madiran', 'why': 'The French home of Tannat'}],
    'producers': PROD11('Campanha Gaúcha'),
}
C['cl-valle-del-elqui'] = {
    'checked': '2026-12-22',
    'wine': 'Elqui Syrah', 'colour': 'Red and white', 'grape': 'Syrah, Sauvignon Blanc, Chardonnay',
    'say': [{'text': 'Elqui', 'ipa': '/ˈelki/', 'easy': 'EL-kee', 'src': [WIKT5('Elqui')]}],
    'taste': {'text': 'Syrah: black fruit, black pepper and herbs, spicy and savoury.', 'src': [FAL16, FAM16]},
    'style': {'text': 'Peppery reds and fresh whites. Strong sun gives a lot of fruit, and cool nights keep the wines fresh.', 'src': [ELC16, WOC10]},
    'grapes': {'text': 'Syrah leads the reds and Sauvignon Blanc the whites. Chardonnay, Carménère and Pinot Noir grow here too. Muscat goes into pisco, a strong drink.', 'src': [WOC10, ELC16]},
    'levels': {'text': 'One official wine area (D.O.). The name says where the grapes grew, not how good the wine is.', 'src': [S5('https://www.sag.gob.cl/sites/default/files/decreto_ndeg_464.pdf', 'Decreto N° 464 (in Spanish)', 'Servicio Agrícola y Ganadero (SAG), Chile')]},
    'area': {'text': 'A narrow desert valley in the north of Chile, famous for its clear skies and star watching. Vines grow from near the ocean up to about 2,000 m.', 'src': [WOC10, ELW16, ELM16]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Elqui'), 'age': NO_AGE9('Elqui'),
    'food': {'text': 'Syrah: a big piece of grilled meat, or game such as venison.', 'src': [FAL16, FAM16]},
    'foods': ['meat'],
    'try': [{'id': 'cl-valle-de-casablanca', 'why': 'Fresh whites, cooled by the ocean'}, {'id': 'ar-san-juan', 'why': 'Syrah from the other side of the Andes'}],
    'producers': PROD11('Elqui'),
}

SAG16 = S5('https://www.sag.gob.cl/sites/default/files/decreto_ndeg_464.pdf', 'Decreto N° 464 (in Spanish)', 'Servicio Agrícola y Ganadero (SAG), Chile')
ITC16 = S5('https://www.cellartours.com/chile/wine-regions/itata', 'Itata: wine region guide', 'Cellar Tours', 'secondary')
TIR16 = S5('https://cdn.shopify.com/s/files/1/0021/0400/0577/files/LA_TIRANA_-_FT_RV_PN_2021_B.pdf', 'La Tirana Pinot Noir 2021, Itata, data sheet', 'La Tirana (producer)', 'secondary')
UND16 = S5('https://undurraga.cl/wp-content/uploads/2024/11/FT-ESPUMANTE-DULCE-ESP.pdf', 'Sweet sparkling Cinsault, Itata, data sheet (in Spanish)', 'Undurraga (producer)', 'secondary')
BBC16 = S5('https://www.cellartours.com/chile/wine-regions/bio-bio', 'Bío Bío: wine region guide', 'Cellar Tours', 'secondary')
ADB16 = S5('https://www.emiliana.cl/cms/wp-content/uploads/2025/06/ADOBE-PN-2023-ENG-4.pdf', 'Adobe Pinot Noir 2023, data sheet', 'Emiliana (producer)', 'secondary')
CSR16 = S5('https://www.decanter.com/wine-reviews/chile/bio-bio-valley/cono-sur-reserva-especial-bio-bio-valley-chile-2022-70593', 'Cono Sur Reserva Especial Riesling, Bío Bío 2022', 'Decanter', 'secondary')
COR16 = S5('https://fells.co.uk/wp-content/uploads/Torres-Chile-Cordillera-Chardonnay-2019.pdf', 'Cordillera Chardonnay 2019, Limarí, data sheet', 'Miguel Torres Chile (producer)', 'secondary')
MAY16 = S5('https://www.emiliana.cl/cms/wp-content/uploads/2025/12/MAYCAS-CH-2023-ESP-VALLE-DEL-LIMARI-2.pdf', 'Maycas del Limarí Chardonnay 2023, data sheet (in Spanish)', 'Emiliana (producer)', 'secondary')
CTC16 = S5('https://www.winesofchile.org/winegrowing-regions/', 'Winegrowing Regions', 'Wines of Chile')
C['cl-valle-del-itata'] = {
    'checked': '2026-12-22',
    'wine': 'Itata Cinsault, País and Muscat', 'colour': 'Red and white', 'grape': 'País, Muscat of Alexandria, Cinsault',
    'say': [{'text': 'Itata', 'ipa': '/iˈtata/', 'easy': 'ee-TAH-tah', 'src': [WIKT5('Itata')]}],
    'taste': {'text': 'Cinsault: light and fruity, a little like Beaujolais. País: soft, with fresh red fruit such as raspberry. Pinot Noir: cherry, blueberry and a touch of pepper.', 'src': [ITC16, TIR16]},
    'style': {'text': 'Light, fresh reds from old vines, and scented white Muscat. There is also some sweet sparkling Cinsault.', 'src': [ITC16, UND16]},
    'grapes': {'text': 'País (3,877 hectares) and Muscat of Alexandria (3,675) lead by far. Cinsault has 831. Tintorera, a dark red grape, grows here too.', 'src': [WOC10]},
    'levels': {'text': 'One official wine area (D.O.) with four smaller zones: Chillán, Quillón, Portezuelo and Coelemu. The name says where the grapes grew, not how good the wine is.', 'src': [SAG16]},
    'area': {'text': 'Green hills in the south of Chile, near the ocean. It is one of the oldest wine areas of the country, and many vines are very old.', 'src': [WOC10, ITC16]},
    'temp': {'text': 'Sweet sparkling Cinsault: 7–9 °C.', 'src': [UND16]}, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Itata'), 'age': NO_AGE9('Itata'),
    'food': {'text': 'Pinot Noir: cheese, red or white meat, and pasta with sauce.', 'src': [TIR16]},
    'foods': ['cheese', 'meat', 'poultry', 'pasta'],
    'try': [{'id': 'cl-valle-del-biobio', 'why': 'The neighbour to the south, even cooler'}, {'id': 'fr-beaujolais', 'why': 'Light, fruity reds in a similar style'}],
    'producers': PROD11('Itata'),
}
C['cl-valle-del-biobio'] = {
    'checked': '2026-12-22',
    'wine': 'Bío Bío Pinot Noir and Riesling', 'colour': 'Red and white', 'grape': 'Pinot Noir, Chardonnay, País',
    'say': [{'text': 'Biobío', 'na': 'The checked pages show no pronunciation for this name.', 'src': [WIKT5('Biob%C3%ADo')]}],
    'taste': {'text': 'Pinot Noir: strawberry and spice, fresh and juicy. Riesling: peach and citrus, with a light smoky touch.', 'src': [ADB16, CSR16]},
    'style': {'text': 'Cool-climate wines: light, fresh reds and scented whites with bright acidity.', 'src': [BBC16, WOC10]},
    'grapes': {'text': 'Pinot Noir (615 hectares) and Chardonnay (417) lead, then País (315). These figures include the small Malleco Valley. Riesling and Sauvignon Blanc also do well.', 'src': [WOC10]},
    'levels': {'text': 'One official wine area (D.O.) with two smaller zones: Yumbel and Mulchén. The name says where the grapes grew, not how good the wine is.', 'src': [SAG16]},
    'area': {'text': 'A cool, windy and rainy valley in the south of Chile, on the river Biobío.', 'src': [WOC10, BBC16]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Bío Bío'), 'age': NO_AGE9('Bío Bío'),
    'food': {'text': 'Pinot Noir: oily fish such as tuna, or white meat. Riesling: food with a bit of spice.', 'src': [ADB16, CSR16]},
    'foods': ['seafood', 'poultry'],
    'try': [{'id': 'cl-valle-del-itata', 'why': 'The neighbour to the north, with very old vines'}, {'id': 'cl-valle-de-casablanca', 'why': 'Also cool, but close to Santiago and much drier'}],
    'producers': PROD11('Bío Bío'),
}
C['cl-valle-del-limari'] = {
    'checked': '2026-12-22',
    'wine': 'Limarí Chardonnay', 'colour': 'White, red and sparkling', 'grape': 'Chardonnay, Syrah, Pinot Noir',
    'say': [{'text': 'Limarí', 'ipa': '/limaˈɾi/', 'easy': 'lee-mah-REE', 'src': [WIKT5('Limar%C3%AD')]}],
    'taste': {'text': 'Chardonnay: peach and lychee, juicy and fresh, with a slightly salty touch from the chalky soil.', 'src': [COR16]},
    'style': {'text': 'Fresh Chardonnay with a chalky side. There is good Syrah too, and sparkling wine made like Champagne, with bubbles born in the bottle.', 'src': [WOC10]},
    'grapes': {'text': 'Chardonnay leads with 780 hectares, then Syrah with 332. Sauvignon Blanc and Pinot Noir grow near the coast.', 'src': [WOC10]},
    'levels': {'text': 'One official wine area (D.O.) with four smaller zones: Ovalle, Monte Patria, Punitaqui and Río Hurtado. The name says where the grapes grew, not how good the wine is.', 'src': [SAG16]},
    'area': {'text': 'A dry valley in the north of Chile. Sea fog cools it every morning. It has chalky soils, which are rare in Chile.', 'src': [WOC10]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Limarí'),
    'age': {'text': 'Two tasted Chardonnays: one keeps 5 to 6 years, the other up to 10, say their producers.', 'src': [COR16, MAY16]},
    'food': {'text': 'Chardonnay: goat cheese, oysters, smoked salmon, trout, white meat, or a creamy vegetable soup.', 'src': [MAY16, COR16]},
    'foods': ['cheese', 'seafood', 'poultry', 'veg'],
    'try': [{'id': 'fr-chablis', 'why': 'Fresh Chardonnay from chalky soil in France'}, {'id': 'cl-valle-del-elqui', 'why': 'The next valley to the north, known for Syrah'}],
    'producers': PROD11('Limarí'),
}

# ---- Tier 2-3: Australia, New Zealand and South Africa, second round (2026-12-22) ----
import t2_south as s3
from t2_gaps import dec as DEC, age as AGE, SPARK_MIX_TEMP as SPARK_TEMP3
_SH = {'syrah': 'Shiraz'}
NOSAY3 = lambda text, page, name: [{'text': text, 'na': f'Wikipedia’s page on {name} gives no pronunciation, and no other checked source does.', 'src': [S5(f'https://en.wikipedia.org/wiki/{page}', name, 'Wikipedia (CC BY-SA 4.0)', 'reliable')]}]
AUGI3 = lambda kind: {'text': f'{kind} The name says where the grapes grew, not how good the wine is.', 'src': [GIR10]}
DANM3 = S5('https://www.danmurphys.com.au/dans-daily/vine-guide/mclaren-vale-edition/5-mclaren-vale-food-and-wine-pairings-to-try-at-home', 'Five McLaren Vale food and wine pairings', 'Dan Murphy’s (wine shop)', 'secondary')
YERF3 = S5('https://www.yering.com/a-guide-to-pairing-pinot-noir/', 'A guide to pairing Pinot Noir', 'Yering Station (producer, Yarra Valley)', 'reliable')
MOFO3 = S5('https://www.vinomofo.com/articles/the-mofo-guide-to-or-clare-valley-riesling/', 'Guide to Clare Valley Riesling', 'Vinomofo (wine shop)', 'secondary')
WYNN3 = S5('https://www.nataliemaclean.com/wine-reviews/wynns-coonawarra-estate-black-label-cabernet-sauvignon-2022/351119', 'Wynns Coonawarra Estate Black Label Cabernet Sauvignon 2022', 'Natalie MacLean (wine writer)', 'secondary')
HBWF3 = S5('https://plus.winefolly.com/deep-dive/guide-to-hawkes-bay/', 'Guide to Hawke’s Bay', 'Wine Folly', 'reliable')
VILLA3 = S5('https://villamariawines.com/products/cellar-selection-syrah/', 'Cellar Selection Hawke’s Bay Syrah', 'Villa Maria (producer)', 'reliable')
ATA3 = S5('https://atarangi.co.nz/journal/34-years-of-ata-rangi-pinot-noir', '34 years of Ata Rangi Pinot Noir', 'Ata Rangi (producer, Martinborough)', 'reliable')
FAIR3 = S5('https://www.libertywines.co.uk/our-portfolio/FA227-shiraz', 'Fairview Shiraz', 'Liberty Wines (importer)', 'secondary')
KCSB3 = S5('https://www.kleinconstantia.com/wine/sauvignon-blanc/', 'Sauvignon Blanc', 'Klein Constantia (producer)', 'reliable')
KCVW3 = S5('https://frederickwildman.com/producers/klein-constantia/2014-klein-constantia-muscat-vin-de-constance', 'Klein Constantia Vin de Constance 2014', 'Frederick Wildman (importer)', 'secondary')
KCVT3 = S5('https://houseoftownend.com/product/specsheet/klein-constantia-vin-de-constance', 'Klein Constantia Vin de Constance', 'House of Townend (wine merchant)', 'secondary')
COB3 = S5('https://wosa.co.za/WOSA-News/Blogs/Cape-Chatter/Historic-Constantia/', 'Historic Constantia', 'Wines of South Africa (WOSA)')

C['au-mclaren-vale'] = {
    'checked': '2026-12-22',
    'wine': 'McLaren Vale Shiraz and Grenache', 'colour': 'Mostly red', 'grape': 'Shiraz, Cabernet Sauvignon, Grenache',
    'say': [{'text': 'McLaren', 'ipa': '/məˈklærən/', 'easy': 'muh-KLARR-un', 'src': [WP6('McLaren', 'McLaren')]}],
    'taste': {'text': 'Shiraz: blackcurrant, blueberry, dark chocolate, liquorice and spice. Grenache: cherry, dark raspberry, strawberry and white pepper.', 'src': [s3.MVG]},
    'style': {'text': 'Generous, ripe reds, often with 13.5 to 15.5% alcohol. Shiraz goes from medium-bodied to very full. Grenache is juicy and spicy; some of its vines date from the late 1800s.', 'src': [s3.MVG]},
    'grapes': {'text': 'Shiraz gave 58% of the harvest from 2015 to 2019, Cabernet Sauvignon 19%, and Grenache and Chardonnay 5% each. About 90% of the vines are red. Newer grapes include Fiano, Vermentino and Sangiovese.', 'src': [s3.MVG]},
    'levels': AUGI3('One official wine region, on the Fleurieu Peninsula. Growers speak of 19 smaller districts inside it, but these are not legal names.'),
    'area': {'text': 'Hills and plains between mountains and sea, about 40 km south of Adelaide. Summers are warm and dry, winters mild and wet.', 'src': [s3.MVG]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': DEC('syrah', 'cabernet-sauvignon', 'grenache', names=_SH), 'age': AGE('syrah', 'cabernet-sauvignon', 'grenache', names=_SH),
    'food': {'text': 'Grenache with grilled lamb chops, Shiraz with smoked beef brisket, white Fiano with prawn pasta. This is the advice of an Australian wine shop.', 'src': [DANM3]},
    'foods': ['meat', 'seafood', 'pasta'],
    'try': [{'id': 'au-barossa-valley', 'why': 'Big, rich Shiraz from the other side of Adelaide'}, {'id': 'fr-chateauneuf-du-pape', 'why': 'Grenache in its famous French home'}, {'id': 'za-swartland', 'why': 'Shiraz from warm hills in South Africa'}],
    'producers': NO_TIERS8('McLaren Vale'),
}
C['au-yarra-valley'] = {
    'checked': '2026-12-22',
    'wine': 'Yarra Valley Pinot Noir and Chardonnay', 'colour': 'Red and white', 'grape': 'Pinot Noir, Chardonnay, Shiraz',
    'say': NOSAY3('Yarra', 'Yarra_River', 'the Yarra River'),
    'taste': {'text': 'Pinot Noir: strawberry, cherry, plum, violets and earth. Chardonnay: apple, pear, peach and melon, with toast or nuts from oak.', 'src': [s3.YVG]},
    'style': {'text': 'Scented, silky Pinot Noir, light to medium in body. Chardonnay is fine and fresh, since the grapes are often picked early. Cabernet Sauvignon blends are medium to full, with soft tannins.', 'src': [s3.YVG]},
    'grapes': {'text': 'Pinot Noir gave 36% of the harvest from 2015 to 2019 and Chardonnay 33%. Shiraz (8%), Cabernet Sauvignon (6%) and Pinot Gris (5%) followed.', 'src': [s3.YVG]},
    'levels': AUGI3('One official wine region, in the Port Phillip zone.'),
    'area': {'text': 'Green hills about 45 km north-east of Melbourne, and the oldest wine area of its state, Victoria. The low, northern part is warmer; the high, southern part is cooler.', 'src': [s3.YVG]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': DEC('pinot-noir', 'chardonnay'),
    'age': {'text': 'Well-kept Cabernet Sauvignon can age for 10 to 20 years or more. The guide gives no years for Pinot Noir or Chardonnay.', 'src': [s3.YVG]},
    'food': {'text': 'Pinot Noir with roast duck, mushroom risotto, grilled salmon or spiced lamb, says the producer Yering Station.', 'src': [YERF3]},
    'foods': ['poultry', 'seafood', 'meat', 'veg'],
    'try': [{'id': 'au-tasmania', 'why': 'Cooler still, with the same two grapes'}, {'id': 'nz-martinborough', 'why': 'Savoury Pinot Noir from New Zealand'}, {'id': 'fr-bourgogne', 'why': 'Pinot Noir and Chardonnay in their classic home'}],
    'producers': NO_TIERS8('Yarra Valley'),
}
C['au-clare-valley'] = {
    'checked': '2026-12-22',
    'wine': 'Clare Valley Riesling', 'colour': 'White and red', 'grape': 'Riesling, Shiraz, Cabernet Sauvignon',
    'say': [{'text': 'Clare', 'ipa': '/ˈklɛər/', 'easy': 'CLAIR', 'src': [WP6('County_Clare', 'County Clare, the Irish county that the town is named after')]}],
    'taste': {'text': 'Riesling: lemon, apple and orange blossom, turning to honey, toast and lemon curd with age. Shiraz: blackberry, black cherry, plum and liquorice.', 'src': [s3.CVG]},
    'style': {'text': 'Riesling is usually bone dry, light to medium in body and very crisp, without oak. The reds are rich but balanced. Cabernet Sauvignon is often blended with Shiraz.', 'src': [s3.CVG]},
    'grapes': {'text': 'From 2015 to 2019 Shiraz gave 32% of the harvest, Riesling 29% and Cabernet Sauvignon 18%. Merlot and Chardonnay followed.', 'src': [s3.CVG]},
    'levels': AUGI3('One official wine region. Names such as Watervale and Polish Hill River are often seen on labels, but the region has no official smaller areas.'),
    'area': {'text': 'A line of high valleys about 130 km north of Adelaide. Summer days can be very hot, but the nights are cool, which keeps the Riesling fresh.', 'src': [s3.CVG]},
    'temp': {'text': '7–10 °C for Clare Valley Riesling. This is the advice of an Australian wine shop.', 'src': [MOFO3]},
    'glass': MIX_GLASS9, 'decant': DEC('riesling', 'syrah', 'cabernet-sauvignon', names=_SH),
    'age': {'text': 'Many Rieslings can keep for decades, though they are lovely young too. Shiraz and Cabernet Sauvignon also age well. The guide gives no exact years.', 'src': [s3.CVG]},
    'food': {'text': 'Riesling with fish, sushi, oysters or prawns, with Thai and Vietnamese dishes, or with fried chicken. This is the advice of an Australian wine shop.', 'src': [MOFO3]},
    'foods': ['seafood', 'poultry'],
    'try': [{'id': 'de-mosel', 'why': 'Riesling in a lighter style, often with some sweetness'}, {'id': 'fr-alsace', 'why': 'Dry Riesling from France'}, {'id': 'au-barossa-valley', 'why': 'For fuller, softer Shiraz nearby'}],
    'producers': NO_TIERS8('Clare Valley'),
}
C['au-coonawarra'] = {
    'checked': '2026-12-22',
    'wine': 'Coonawarra Cabernet Sauvignon', 'colour': 'Mostly red', 'grape': 'Cabernet Sauvignon, Shiraz, Merlot',
    'say': NOSAY3('Coonawarra', 'Coonawarra,_South_Australia', 'Coonawarra'),
    'taste': {'text': 'Cabernet Sauvignon: blackcurrant, black cherry, mint and eucalyptus, with cedar from oak. With age: cedar, tobacco and earth.', 'src': [s3.CWG]},
    'style': {'text': 'Cabernet Sauvignon is medium to full in body, with fine tannins. Shiraz is medium-bodied, peppery and elegant. Reds spend six months to three years in oak barrels.', 'src': [s3.CWG]},
    'grapes': {'text': 'Cabernet Sauvignon gave 55% of the harvest from 2015 to 2019. Shiraz (24%), Merlot (7%), Chardonnay (6%) and Sauvignon Blanc (3%) followed.', 'src': [s3.CWG]},
    'levels': AUGI3('One official wine region, in the Limestone Coast zone.'),
    'area': {'text': 'A flat, narrow strip about 375 km from Adelaide and 450 km from Melbourne. It is known for “terra rossa”, thin red soil over limestone. The sea keeps it fairly cool.', 'src': [s3.CWG]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': DEC('cabernet-sauvignon', 'syrah', 'merlot', names=_SH),
    'age': {'text': 'Cabernet Sauvignon can age for decades, but many are pleasant when young.', 'src': [s3.CWG]},
    'food': {'text': 'One Cabernet Sauvignon, Wynns Black Label: grilled rib-eye steak, chilli with meat, game or hard cheese, says a wine writer.', 'src': [WYNN3]},
    'foods': ['meat', 'cheese'],
    'try': [{'id': 'au-margaret-river', 'why': 'Australia’s other great area for Cabernet Sauvignon'}, {'id': 'fr-pauillac', 'why': 'Cabernet Sauvignon in its home, Bordeaux'}, {'id': 'za-stellenbosch', 'why': 'Cabernet Sauvignon from South Africa'}],
    'producers': NO_TIERS8('Coonawarra'),
}
C['au-tasmania'] = {
    'checked': '2026-12-22',
    'wine': 'Tasmanian sparkling wine and Pinot Noir', 'colour': 'Sparkling, red and white', 'grape': 'Pinot Noir, Chardonnay, Sauvignon Blanc',
    'say': [{'text': 'Tasmania', 'ipa': '/tæzˈmeɪniə/', 'easy': 'taz-MAY-nee-uh', 'src': [WP6('Tasmania', 'Tasmania')]}],
    'taste': {'text': 'Sparkling: red apple, citrus, toast and brioche. Pinot Noir: cherry and strawberry. Chardonnay: crisp apple and pear.', 'src': [s3.TAG]},
    'style': {'text': 'Fresh, fine wines from a cool climate. The best sparkling wine gets its bubbles in the bottle, as in Champagne. Pinot Noir is delicate and scented. Riesling is made from dry to sweet.', 'src': [s3.TAG]},
    'grapes': {'text': 'Pinot Noir gave 43% of the harvest from 2015 to 2019 and Chardonnay 28%. Sauvignon Blanc (11%), Pinot Gris (8%) and Riesling (6%) followed. More than 40% of the wine is sparkling.', 'src': [s3.TAG]},
    'levels': AUGI3('The whole island is one official wine area. People also speak of seven smaller areas, such as the Tamar Valley and Pipers River, but these are not legal names.'),
    'area': {'text': 'An island south of the Australian mainland, and the country’s coolest place for wine. The sea is close everywhere.', 'src': [s3.TAG]},
    'temp': SPARK_TEMP3, 'glass': MIX_GLASS9, 'decant': DEC('pinot-noir', 'chardonnay', 'riesling'), 'age': AGE('chardonnay', 'pinot-noir', 'riesling'),
    'food': {'text': 'Sparkling wine with oysters, Pinot Noir with local beef, Chardonnay with fresh fish and shellfish.', 'src': [s3.TAG]},
    'foods': ['seafood', 'meat'],
    'try': [{'id': 'fr-champagne', 'why': 'The model for sparkling wine from the same two grapes'}, {'id': 'gb-sussex', 'why': 'Sparkling wine from another cool island'}, {'id': 'au-yarra-valley', 'why': 'Pinot Noir and Chardonnay from the mainland'}],
    'producers': NO_TIERS8('Tasmania'),
}
C['nz-hawke-s-bay'] = {
    'checked': '2026-12-22',
    'wine': 'Hawke’s Bay red blends, Syrah and Chardonnay', 'colour': 'Red and white', 'grape': 'Chardonnay, Merlot, Syrah',
    'say': NOSAY3('Hawke’s Bay', 'Hawke%27s_Bay_Region', 'the Hawke’s Bay Region'),
    'taste': {'text': 'Chardonnay: peach, melon and grapefruit. Merlot and Cabernet Sauvignon: black cherry and blackcurrant. Syrah: dark berries, violet and white pepper.', 'src': [s3.HBF, HBWF3]},
    'style': {'text': 'Chardonnay is full and rich but fresh. Blends of Merlot and Cabernet Sauvignon have soft, ripe tannins. Syrah is scented and elegant, closer to the Rhône than to Barossa.', 'src': [s3.HBP, s3.HBF, HBWF3]},
    'grapes': {'text': 'Chardonnay (1,060 ha) and Sauvignon Blanc (1,011 ha) are the most planted, then Merlot (975 ha), Pinot Gris (676 ha) and Syrah (343 ha). The region is best known for its red blends and Chardonnay.', 'src': [s3.HBF, s3.HBP]},
    'levels': {'text': 'One registered wine area. Central Hawke’s Bay, inside it, is registered too. The name says where the grapes grew, not how good the wine is.', 'src': [s3.IPNZ]},
    'area': {'text': 'A sunny bay on the east coast of the North Island, and New Zealand’s second largest wine region. Best-known places inside it are Gimblett Gravels and the Bridge Pa Triangle.', 'src': [s3.HBP, s3.HBF]},
    'temp': {'text': 'New Zealand guide: about 15 °C for Syrah, 17 °C for Merlot and Cabernet blends, 10 °C for Chardonnay with oak and 7 °C without.', 'src': [NZT10]},
    'glass': MIX_GLASS9, 'decant': DEC('syrah', 'merlot', 'chardonnay'),
    'age': {'text': 'Strong years of the Cabernet and Merlot blends often age for 10 to 20 years. Most Chardonnay is best in its first years; the finest gains with time.', 'src': [HBWF3, s3.HBF]},
    'food': {'text': 'New Zealand guide: Syrah with Peking duck, barbecue or tomato dishes; Merlot and Cabernet blends with red meat, stews or strong cheese; Chardonnay with seafood or chicken in a creamy sauce.', 'src': [NZT10]},
    'foods': ['poultry', 'meat', 'pasta', 'cheese', 'seafood'],
    'try': [{'id': 'fr-saint-emilion', 'why': 'Merlot blends in their home, Bordeaux'}, {'id': 'nz-central-otago', 'why': 'For New Zealand’s fruity Pinot Noir'}, {'id': 'nz-marlborough', 'why': 'For sharper, greener Sauvignon Blanc'}],
    'producers': NO_TIERS8('Hawke’s Bay'),
}
C['nz-martinborough'] = {
    'checked': '2026-12-22',
    'wine': 'Martinborough Pinot Noir', 'colour': 'Red and white', 'grape': 'Pinot Noir, Sauvignon Blanc, Chardonnay',
    'say': NOSAY3('Martinborough', 'Martinborough', 'Martinborough'),
    'taste': {'text': 'Pinot Noir: cherry, dried leaves and spice, with a savoury, earthy side. Sauvignon Blanc of the wider Wairarapa: herbs and tropical fruit.', 'src': [ATA3, s3.WAP, s3.WAW]},
    'style': {'text': 'Elegant, savoury Pinot Noir with a firm frame. The crop is small, which makes the taste stronger. Makers now use less new oak than in the 1990s.', 'src': [s3.DMB]},
    'grapes': {'text': 'Pinot Noir made the village famous. In the wider Wairarapa it covers 517 of 1,105 ha, ahead of Sauvignon Blanc (416 ha), Chardonnay (63 ha) and Pinot Gris (48 ha). Decanter’s figures put Sauvignon Blanc first.', 'src': [NZT10, s3.DMB]},
    'levels': {'text': 'A registered wine area inside a bigger one, Wairarapa. The name says where the grapes grew, not how good the wine is.', 'src': [s3.IPNZ]},
    'area': {'text': 'A small wine village in the south of the North Island, with mostly family vineyards close together on a stony river terrace. The climate is cool and dry.', 'src': [s3.WAP, s3.DMB]},
    'temp': {'text': 'About 15 °C for New Zealand Pinot Noir.', 'src': [NZP10]},
    'glass': {'text': 'A large, round glass, which collects the scent of Pinot Noir.', 'src': [NZP10]},
    'decant': {'text': 'One wine, Ata Rangi Pinot Noir 2021: a decanter helps while it is young, says the producer.', 'src': [ATA3]},
    'age': {'text': 'New Zealand Pinot Noir is best after 2 to 5 years. The best from Martinborough last longer: at one tasting, Ata Rangi’s 1991 was still good after more than 30 years.', 'src': [NZP10, ATA3]},
    'food': {'text': 'Pinot Noir with salmon, chicken, duck, quail or turkey; also with pork, veal, lamb or venison. This is a guide for all of New Zealand.', 'src': [NZP10]},
    'foods': ['seafood', 'poultry', 'pork', 'meat'],
    'try': [{'id': 'nz-central-otago', 'why': 'Fruitier Pinot Noir from the far south'}, {'id': 'fr-bourgogne', 'why': 'Pinot Noir in its classic home'}, {'id': 'au-yarra-valley', 'why': 'Silky Pinot Noir from Australia'}],
    'producers': NO_TIERS8('Martinborough'),
}
C['za-paarl'] = {
    'checked': '2026-12-22',
    'wine': 'Paarl Shiraz, Cabernet Sauvignon and Chenin Blanc', 'colour': 'Red and white', 'grape': 'Shiraz, Cabernet Sauvignon, Chenin Blanc',
    'say': [{'text': 'Paarl', 'ipa': '/ˈpɑːrl/; [ˈpæːrəl] in Afrikaans', 'easy': 'PARL', 'src': [WP6('Paarl', 'Paarl')]}],
    'taste': {'text': 'One Shiraz, from Fairview, mostly grown on Paarl Mountain: blackcurrant, rosemary, savoury spice and plum. The checked sources describe no taste for the whole district.', 'src': [FAIR3]},
    'style': {'text': 'Rich, strong reds from warm summers. The whites are mostly Chenin Blanc and Chardonnay. Sparkling, sweet and fortified wines are made here too.', 'src': [s3.PAP]},
    'grapes': {'text': 'Cabernet Sauvignon, Pinotage, Shiraz, Chardonnay and Chenin Blanc do best here. Other grapes from the Rhône, such as Viognier and Grenache, also grow well.', 'src': [s3.WOW, s3.PAP, s3.PAT]},
    'levels': {'text': 'An official wine district, with three smaller wards inside it: Simonsberg-Paarl, Agter-Paarl and Voor Paardeberg. The name says where the grapes grew, not how good the wine is.', 'src': [s3.WOW]},
    'area': {'text': 'A warm, inland valley north of Stellenbosch, along the Berg River. “Paarl” means pearl, after a huge granite rock that shines when it is wet.', 'src': [s3.WOW, s3.PAT]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': DEC('syrah', 'cabernet-sauvignon', 'chenin-blanc', names=_SH), 'age': AGE('syrah', 'cabernet-sauvignon', 'chenin-blanc', names=_SH),
    'food': NA('Not available: the checked pages of Wines of South Africa name no dishes for Paarl.'),
    'try': [{'id': 'za-stellenbosch', 'why': 'The famous neighbour, a little cooler'}, {'id': 'za-swartland', 'why': 'Shiraz and Chenin Blanc from the next district'}, {'id': 'au-mclaren-vale', 'why': 'Warm-climate Shiraz from Australia'}],
    'producers': NO_TIERS8('Paarl'),
}
C['za-constantia'] = {
    'checked': '2026-12-22',
    'wine': 'Constantia Sauvignon Blanc and sweet Muscat', 'colour': 'White, sweet and red', 'grape': 'Sauvignon Blanc, Muscat Blanc à Petits Grains, Merlot',
    'say': NOSAY3('Constantia', 'Constantia,_Cape_Town', 'Constantia'),
    'taste': {'text': 'Two wines from Klein Constantia. Sauvignon Blanc: lime, pink grapefruit and white peach, with a salty touch. Vin de Constance, the sweet wine: apricot, orange peel and blossom.', 'src': [KCSB3, KCVW3]},
    'style': {'text': 'Crisp Sauvignon Blanc and red blends in the style of Bordeaux. The famous wine is sweet but not fortified, made from ripe Muscat grapes.', 'src': [s3.COF, s3.COV, COB3]},
    'grapes': {'text': 'The cool climate suits white grapes, above all Sauvignon Blanc. The sweet wine is made from Muscat de Frontignan, the local name for Muscat Blanc à Petits Grains. Merlot and the other Bordeaux reds grow here too.', 'src': [s3.WOW, COB3]},
    'levels': {'text': 'An official ward, a small area inside the Cape Town district. The name says where the grapes grew, not how good the wine is.', 'src': [s3.WOW]},
    'area': {'text': 'A green valley on the edge of Cape Town, below Table Mountain, with about ten wineries. Sea breezes keep it cool. Wine has been made here since 1685.', 'src': [s3.WOW, s3.COF]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': DEC('sauvignon-blanc', 'merlot'),
    'age': {'text': 'One sweet wine, Klein Constantia’s Vin de Constance: a wine merchant suggests drinking one vintage from 2020 to 2035. The checked sources give no years for the dry wines.', 'src': [KCVT3]},
    'food': {'text': 'Vin de Constance with Asian-style roast duck, salmon with ginger and orange, crème brûlée or berry desserts, says its importer.', 'src': [KCVW3]},
    'foods': ['poultry', 'seafood'],
    'try': [{'id': 'fr-sauternes', 'why': 'The most famous sweet wine of France'}, {'id': 'hu-tokaj', 'why': 'Another historic sweet wine loved by kings'}, {'id': 'za-stellenbosch', 'why': 'For fuller red wine nearby'}],
    'producers': NO_TIERS8('Constantia'),
}

# ---- Tier 2-4: Switzerland, Luxembourg, Slovenia, Czechia, Slovakia, Cyprus and Bulgaria. Sources read on 22 Dec 2026 (t2_central.py holds the shared ones).
import t2_central as s4
SAY4 = lambda text, ipa, easy, page, name: [{'text': text, 'ipa': ipa, 'easy': easy, 'src': [WP6(page, name)]}]

C['ch-valais-wallis'] = {
    'checked': '2026-12-22',
    'wine': 'Fendant, Petite Arvine and Dôle', 'colour': 'Red and white', 'grape': 'Chasselas, Pinot Noir, Petite Arvine',
    'say': SAY4('Valais', '/ˈvæleɪ/', 'VAL-ay', 'Valais', 'Valais'),
    'taste': {'text': 'Fendant (Chasselas): lime blossom, flint, lemon and apple. Petite Arvine: grapefruit, rhubarb and wisteria flowers, with a salty finish. Pinot Noir: ripe strawberry.', 'src': [s4.VSF, s4.VSP, s4.VSW, s4.VSB]},
    'style': {'text': 'Fendant is light and dry, often with a slight sparkle. Petite Arvine is livelier and more scented. Dôle is a red wine led by Pinot Noir with Gamay. Cornalin, a local red, is velvety and fruity.', 'src': [s4.VSB, s4.VSW, s4.VST]},
    'grapes': {'text': 'Pinot Noir covers 28% of the vineyard, Chasselas 16%, Gamay 10%, Silvaner (called Johannisberg here) 7% and Petite Arvine 6%. In all, 55 grapes grow here.', 'src': [s4.VSW, s4.VSB]},
    'levels': {'text': 'One protected name, AOC Valais, for the whole canton. Ten places inside it also have an “AOC Grand Cru” of their own.', 'src': [s4.VSW]},
    'area': {'text': 'The high valley of the Rhône in the Alps, and the largest wine region of Switzerland, with about a third of the country’s vines. It is dry and sunny, and some vines grow as high as 1,100 m.', 'src': [s4.VSW]},
    'temp': {'text': '8–10 °C for Fendant and for Petite Arvine, says the local wine body.', 'src': [s4.VSF, s4.VSP]},
    'glass': MIX_GLASS9, 'decant': DEC('pinot-noir', 'syrah'),
    'age': {'text': 'Humagne Rouge, a local red, is drunk young or after 3 to 5 years. The best Syrah keeps for 5 to 10 years. The checked sources give no years for the whites.', 'src': [s4.VST]},
    'food': {'text': 'Fendant with raclette, cheese fondue or trout, or before the meal. Petite Arvine with seafood, shellfish or mountain cheese.', 'src': [s4.VSF, s4.VSP]},
    'foods': ['cheese', 'seafood'],
    'try': [{'id': 'ch-lavaux', 'why': 'Chasselas again, from steep terraces above Lake Geneva'}, {'id': 'fr-bourgogne', 'why': 'The home of Pinot Noir'}, {'id': 'fr-alsace', 'why': 'Fresh, scented whites from another dry, sunny corner'}],
    'producers': NO_TIERS8('Valais'),
}
C['ch-lavaux'] = {
    'checked': '2026-12-22',
    'wine': 'Lavaux Chasselas', 'colour': 'Mostly white', 'grape': 'Chasselas, Pinot Noir, Gamay',
    'say': NOSAY3('Lavaux', 'Lavaux', 'Lavaux'),
    'taste': {'text': 'One wine, a Dézaley from Terres de Lavaux: pear, lime blossom, almond and honey.', 'src': [s4.DZT]},
    'style': {'text': 'Dry white wine from Chasselas. Dézaley, the most famous part of Lavaux, gives generous, firm wines.', 'src': [s4.VDA, s4.DZC]},
    'grapes': {'text': 'Chasselas makes up almost three quarters of the vines. The reds are mainly Pinot Noir and Gamay, with the Swiss crossings Gamaret and Garanoir.', 'src': [s4.VDA]},
    'levels': {'text': 'Three protected names lie on these slopes: Lavaux for the whole area, and Dézaley and Calamin for two small, prized places inside it.', 'src': [s4.VDA]},
    'area': {'text': 'Steep stone terraces above Lake Geneva, between Lausanne and Montreux. Growers say the vines have three suns: the sky, the lake that mirrors it, and the warm walls. The terraces are a UNESCO World Heritage site.', 'src': [s4.VDW, s4.LVT]},
    'temp': {'text': '10–12 °C for Dézaley. This is the advice of one producer.', 'src': [s4.DZT]},
    'glass': WHITE_GLASS,
    'decant': NO_DEC9('Lavaux wines'),
    'age': {'text': 'Dézaley shows its best after two to three years, says the local tourism office. One producer says to drink it within one to two years, though wines of some years last for 20 or more.', 'src': [s4.DZC, s4.DZT]},
    'food': {'text': 'Dézaley with fish from the lake or mature cheese, or before the meal.', 'src': [s4.DZT]},
    'foods': ['seafood', 'cheese'],
    'try': [{'id': 'ch-valais-wallis', 'why': 'Chasselas under its other name, Fendant'}, {'id': 'fr-chablis', 'why': 'Another dry, stony white'}, {'id': 'at-wachau', 'why': 'White wine from steep stone terraces on a river'}],
    'producers': NO_TIERS8('Lavaux'),
}
C['lu-moselle-luxembourgeoise'] = {
    'checked': '2026-12-22',
    'wine': 'Luxembourg Moselle whites and Crémant', 'colour': 'Mostly white and sparkling', 'grape': 'Müller-Thurgau (Rivaner), Pinot Gris, Riesling',
    'say': SAY4('Moselle', '/moʊˈzɛl/', 'moh-ZEL', 'Moselle', 'the river Moselle'),
    'taste': {'text': 'Rivaner: light fruit with a touch of muscat. Riesling: lemon, apple and quince.', 'src': [s4.LU_BR]},
    'style': {'text': 'Light to medium whites, from lively Riesling and Elbling to rounder Auxerrois and Pinot Gris. Many keep a little sugar. Crémant is the local sparkling wine, about a quarter of all wine made here.', 'src': [s4.LU_SD, s4.LU_BR]},
    'grapes': {'text': 'In 2015 Rivaner had 25% of the vines, Pinot Gris 15%, Auxerrois 14%, Riesling 13%, Pinot Blanc 12%, Pinot Noir 9% and Elbling 7%. Rivaner is the local name for Müller-Thurgau. About 90% of the vines are white.', 'src': [s4.LU_BR]},
    'levels': {'text': 'One protected name for the whole country. From wide to narrow, labels may say “Côtes de” (from several places), “Coteaux de” (from better slopes) or the name of a single site. Crémant is a category of its own.', 'src': [s4.LU_BR]},
    'area': {'text': 'The west bank of the Moselle, 42 km from Schengen to Wasserbillig, across the river from Germany. Clay and gypsum in the south give softer wines. Limestone in the north gives finer, firmer ones.', 'src': [s4.LU_VC, s4.LU_GV]},
    'temp': {'text': 'Crémant: 6–8 °C, says the government’s guide. For the still wines, a general guide: 10–12 °C.', 'src': [s4.LU_CR, BIVB_TEMP]},
    'glass': WHITE_GLASS, 'decant': DEC('riesling', 'pinot-noir'), 'age': AGE('riesling', 'pinot-noir'),
    'food': {'text': 'Pinot Blanc with fish, white meat or eggs. Pinot Gris with poultry or fish in sauce. Auxerrois with smoked meats. Pinot Noir with red meat or game. Crémant can go through the whole meal.', 'src': [s4.LU_BR, s4.LU_CR]},
    'foods': ['seafood', 'poultry', 'pork', 'meat'],
    'try': [{'id': 'de-mosel', 'why': 'The same river, further down, with great Riesling'}, {'id': 'fr-alsace', 'why': 'The same family of grapes, and its own Crémant'}, {'id': 'fr-champagne', 'why': 'The famous sparkling wine made in the same way'}],
    'producers': NO_TIERS8('Luxembourg'),
}

C['si-goriska-brda'] = {
    'checked': '2026-12-22',
    'wine': 'Brda Rebula', 'colour': 'White, amber and red', 'grape': 'Ribolla Gialla (Rebula), Merlot, Chardonnay',
    'say': NOSAY3('Brda', 'Gorizia_Hills', 'the Gorizia Hills, the English name for Brda'),
    'taste': {'text': 'Rebula: lemon, green apple, grapefruit and acacia flowers, often with a salty touch.', 'src': [s4.SI_BR, s4.SI_JR]},
    'style': {'text': 'Rebula is a fresh, dry white with lively acidity. It has thick skins, so it also suits orange wine, a white wine that ferments with its skins. The reds are deep and strong.', 'src': [s4.SI_JR, s4.SI_SD]},
    'grapes': {'text': 'Rebula, known in Italy as Ribolla Gialla, leads with about a fifth of the vines. Other whites include Chardonnay, Pinot Gris and Friulano. Among the reds are Merlot and Cabernet Sauvignon.', 'src': [s4.SI_JR, s4.SI_SD]},
    'levels': {'text': 'One protected name, Goriška Brda. Wines are also ranked by quality: “kakovostno vino” is quality wine, and “vrhunsko vino” is top-quality wine.', 'src': [s4.SI_SD]},
    'area': {'text': 'Steep, terraced hills in the far west of Slovenia, beside the Italian border. The hills carry on in Italy, where they are called Collio. Cold air from the Alps meets warm air from the sea.', 'src': [s4.SI_JR, s4.SI_KB, s4.SI_SD]},
    'temp': {'text': '12–14 °C for one single-vineyard Rebula, says its producer.', 'src': [s4.SI_KB]},
    'glass': MIX_GLASS9, 'decant': DEC('chardonnay', 'merlot'),
    'age': {'text': 'Good Rebula can be drunk over about 4 to 10 years, going by the advice for wines in one paid article in Decanter.', 'src': [s4.SI_DC]},
    'food': {'text': 'Rebula with seafood, fish, chicken, vegetable risotto or pasta, or before the meal.', 'src': [s4.SI_BR, s4.SI_KB]},
    'foods': ['seafood', 'poultry', 'pasta', 'veg'],
    'try': [{'id': 'it-soave', 'why': 'A fresh Italian white from hills not far away'}, {'id': 'hr-hrvatska-istra', 'why': 'White Malvasia from the nearby coast'}, {'id': 'ge-kakheti-kakhuri', 'why': 'The old home of amber wine'}],
    'producers': NO_TIERS8('Goriška Brda'),
}
C['cz-morava'] = {
    'checked': '2026-12-22',
    'wine': 'Moravian Riesling and Grüner Veltliner', 'colour': 'Mostly white', 'grape': 'Grüner Veltliner, Riesling, Blaufränkisch',
    'say': SAY4('Moravia', '/məˈreɪviə/', 'mə-RAY-vee-ə', 'Moravia', 'Moravia'),
    'taste': {'text': 'Whites: green apple, pear, quince, meadow flowers and citrus. Reds: cherry, sour cherry and dried plum.', 'src': [s4.CZ_SD]},
    'style': {'text': 'Scented, fresh white wines are the speciality. Reds are light to medium, with soft tannins. Late-harvest wines are fuller.', 'src': [s4.CZ_SD, s4.CZ_MW]},
    'grapes': {'text': 'Grüner Veltliner and Riesling are the most common grapes. Welschriesling does well at Mikulov. The reds include Blaufränkisch, Saint Laurent and André, a Czech crossing.', 'src': [s4.CZ_MW]},
    'levels': {'text': 'One protected name with four parts: Znojmo, Mikulov, Velké Pavlovice and Slovácko. Labels also show how ripe the grapes were, from quality wine to “kabinetní víno” and “pozdní sběr” (late harvest).', 'src': [s4.CZ_SD, s4.CZ_VC]},
    'area': {'text': 'The south-east of the Czech Republic, with about 96% of the country’s vines. Cool Znojmo gives scented whites, the limestone hills of Pálava rise above Mikulov, and sunny Velké Pavlovice is best for reds.', 'src': [s4.CZ_VC, s4.CZ_MW]},
    'temp': {'text': 'Whites at 8–12 °C, says the Czech wine body. Reds at 16–17 °C, a general guide.', 'src': [s4.CZ_WF, BIVB_TEMP]},
    'glass': MIX_GLASS9, 'decant': DEC('riesling', 'pinot-noir'),
    'age': {'text': 'Most whites are enjoyed young but keep for several years, and many can age longer. This is the advice of the Czech wine body for white wine in general.', 'src': [s4.CZ_WF]},
    'food': {'text': 'Riesling with schnitzel, trout or carp and potato salad. Grüner Veltliner with river fish. Young red wine with roast goose, and fuller reds with goulash, game or roast pork.', 'src': [s4.CZ_FD]},
    'foods': ['seafood', 'poultry', 'pork', 'meat'],
    'try': [{'id': 'at-kamptal', 'why': 'Grüner Veltliner and Riesling just over the border'}, {'id': 'sk-malokarpatska', 'why': 'Many of the same grapes, in Slovakia'}, {'id': 'at-burgenland', 'why': 'For richer Blaufränkisch'}],
    'producers': NO_TIERS8('Moravian'),
}
C['sk-malokarpatska'] = {
    'checked': '2026-12-22',
    'wine': 'Small Carpathian whites and Frankovka', 'colour': 'White and red', 'grape': 'Grüner Veltliner, Welschriesling, Blaufränkisch',
    'say': NOSAY3('Malokarpatská', 'Little_Carpathians', 'the Little Carpathians'),
    'taste': {'text': 'Frankovka (Blaufränkisch) aged in oak: sour cherry, red plum and mocha. The official document gives no flavours for the whites.', 'src': [s4.SK_DW, s4.SK_SD]},
    'style': {'text': 'Full-flavoured whites with pleasant acidity. Reds can be firm when young and turn velvety with age. The area also makes sparkling wine in the traditional way.', 'src': [s4.SK_SD, s4.SK_SM]},
    'grapes': {'text': 'The main whites include Grüner Veltliner, Welschriesling, Riesling, Pinot Blanc and Müller-Thurgau. The main reds are Blaufränkisch, called Frankovka modrá here, and Saint Laurent. Devín is a local crossing.', 'src': [s4.SK_SD, s4.SK_WR, s4.SK_DH]},
    'levels': {'text': 'One protected name with steps for ripeness: quality wine, then “kabinetné”, late harvest and selected grapes, up to sweet ice wine and straw wine.', 'src': [s4.SK_SD]},
    'area': {'text': 'The foot of low, wooded hills that run north-east from Bratislava, the capital, through Svätý Jur, Pezinok and Modra to Trnava. A wine route joins about 120 towns and villages.', 'src': [s4.SK_WR]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': DEC('riesling', 'cabernet-sauvignon'),
    'age': NA('Not available: the official document says the wines are good for keeping, but gives no years, and no other checked source does.'),
    'food': {'text': 'Roast goose or duck, often with potato pancakes and red cabbage, is the classic local dish with these wines. Smoked trout is another speciality.', 'src': [s4.SK_WR, s4.SK_SM, s4.SK_DW]},
    'foods': ['poultry', 'seafood'],
    'try': [{'id': 'cz-morava', 'why': 'Many of the same grapes, just to the north-west'}, {'id': 'at-burgenland', 'why': 'Blaufränkisch in its best-known home'}, {'id': 'hu-eger', 'why': 'Red blends led by the same grape, Kékfrankos'}],
    'producers': NO_TIERS8('Small Carpathian'),
}

C['cy-koumandaria'] = {
    'checked': '2026-12-22',
    'wine': 'Commandaria', 'colour': 'Sweet, gold to dark brown', 'grape': 'Xynisteri, Mavro',
    'say': NOSAY3('Commandaria', 'Commandaria', 'Commandaria'),
    'taste': {'text': 'Younger wines: dried apricot, fig, raisin and orange peel. Older ones: marmalade, nuts, caramel, coffee and dark chocolate.', 'src': [s4.CY_FW, s4.CY_CM]},
    'style': {'text': 'A rich, sweet wine from grapes dried in the sun, with good acidity to balance the sugar. Some bottles have alcohol added, and others do not. All spend at least two years in oak barrels.', 'src': [s4.CY_SD]},
    'grapes': {'text': 'Two local grapes: Xynisteri, which is white, and Mavro, which is red. Most of the wine is usually Xynisteri.', 'src': [s4.CY_SD, s4.CY_FW]},
    'levels': {'text': 'One protected name for two types: liqueur wine, with alcohol added, and wine from sun-dried grapes, without it. Only 14 villages may make it.', 'src': [s4.CY_SD, s4.CY_FW]},
    'area': {'text': 'Fourteen villages in the hills north of Limassol, at 400 to 900 m, on the southern side of the Troodos mountains. Summers are hot and dry.', 'src': [s4.CY_SD, s4.CY_FW]},
    'temp': {'text': '10–14 °C, lightly chilled, says a hotel trade magazine.', 'src': [s4.CY_EH, s4.CY_CM]},
    'glass': {'text': 'A small glass, such as a sherry glass or a small brandy glass.', 'src': [s4.CY_EH, s4.CY_CM]},
    'decant': NO_DEC9('Commandaria'),
    'age': {'text': 'The best can keep for more than 40 years, says a hotel trade magazine.', 'src': [s4.CY_EH]},
    'food': {'text': 'Blue cheese, hard salty cheese, dark chocolate, dried fruit and sweets with walnuts.', 'src': [s4.CY_EH, s4.CY_CM]},
    'foods': ['cheese'],
    'try': [{'id': 'pt-madeira', 'why': 'Another long-lived island wine, with sharper acidity'}, {'id': 'es-jerez-xeres-sherry', 'why': 'Dark, sweet Pedro Ximénez is also made from sun-dried grapes'}, {'id': 'gr-santorini', 'why': 'Vinsanto, a sweet wine from sun-dried white grapes'}],
    'producers': NO_TIERS8('Commandaria'),
}
C['bg-trakiyska-nizina'] = {
    'checked': '2026-12-22',
    'wine': 'Thracian Lowlands reds', 'colour': 'Red, white and rosé', 'grape': 'Mavrud, Merlot, Cabernet Sauvignon',
    'say': NOSAY3('Trakiyska nizina', 'Bulgarian_wine', 'Bulgarian wine'),
    'taste': {'text': 'Mavrud: cherry, mulberry, prune and chocolate. Rosé: wild strawberry and cherry.', 'src': [s4.BG_AO, s4.BG_SD]},
    'style': {'text': 'Dark, ripe, full reds are the strong point. Mavrud, the local star, has firm tannins, but modern versions are smoother. Whites are full and fruity.', 'src': [s4.BG_SD, s4.BG_JR]},
    'grapes': {'text': 'Main reds include Mavrud, Merlot, Cabernet Sauvignon and Pamid. Whites include Dimyat, Red Misket, Rkatsiteli and Chardonnay. Mavrud is famous but rare: it has under 2% of Bulgaria’s vines.', 'src': [s4.BG_SD, s4.BG_AO]},
    'levels': {'text': 'A wide regional name (PGI), not a small protected area. Bulgaria uses only two such names: this one, and the Danubian Plain in the north.', 'src': [s4.BG_JR, s4.BG_SD]},
    'area': {'text': 'Nearly all of southern Bulgaria, from the hot Struma valley to the Black Sea. Mountains in the north keep out the cold, so winters are mild, and summers are hot and dry.', 'src': [s4.BG_SD, s4.BG_JR]},
    'temp': {'text': '16–18 °C for Mavrud, says an importer of Bulgarian wine.', 'src': [s4.BG_IM]},
    'glass': MIX_GLASS9, 'decant': DEC('cabernet-sauvignon', 'merlot', 'chardonnay'), 'age': AGE('cabernet-sauvignon', 'merlot', 'chardonnay'),
    'food': {'text': 'Mavrud with red meat, game or cheese, says an importer of Bulgarian wine.', 'src': [s4.BG_IM]},
    'foods': ['meat', 'cheese'],
    'try': [{'id': 'ro-dealu-mare', 'why': 'Ripe reds from the next country north'}, {'id': 'gr-naousa', 'why': 'A firm local red from northern Greece'}, {'id': 'hu-villany', 'why': 'Full reds from Merlot and Cabernet in Hungary'}],
    'producers': NO_TIERS8('Thracian Lowlands'),
}

# Tier 2-5 (22 Dec 2026): Portugal, Spain, Austria, Germany and Burgundy
import t2_west as s5
C['pt-bairrada'] = {
    'checked': '2026-12-22',
    'wine': 'Baga reds and sparkling wine', 'colour': 'Red, white and sparkling', 'grape': 'Baga, Bical, Maria Gomes',
    'say': NOSAY3('Bairrada', 'Bairrada_DOC', 'Bairrada DOC'),
    'taste': {'text': 'Baga: red cherry, plum, pomegranate, violet and spice. With age: resin, honey and smoke. Bical, a white grape: stone fruit.', 'src': [s5.BA_BG, s5.BA_SD, s5.BA_DC]},
    'style': {'text': 'Reds are fresh and firm, with plenty of tannin, and they live long. Whites are crisp, and those fermented in barrels are richer. The sparkling wines are made like Champagne, with the bubbles formed in the bottle.', 'src': [s5.BA_SD, s5.BA_DC]},
    'grapes': {'text': 'Baga is the local red star. The main whites are Maria Gomes, called Fernão Pires elsewhere in Portugal, and Bical. Since 2003 many other grapes are allowed too.', 'src': [s5.BA_WP, s5.BA_DC]},
    'levels': {'text': 'One protected name for still and sparkling wine. Red “Clássico” is stricter: at least half Baga, more alcohol and longer ageing.', 'src': [s5.BA_SD, s5.BA_DC]},
    'area': {'text': 'Low, open hills near the Atlantic, between Coimbra and Aveiro. Nights are cool, even in summer. The best-known reds come from clay soils with lime.', 'src': [s5.BA_SD, s5.BA_WP]},
    'temp': {'text': 'Baga reds 15–18 °C, whites 10–12 °C and sparkling wine 6–8 °C, says one guide for travellers.', 'src': [s5.BA_PE]},
    'glass': MIX_GLASS9,
    'decant': {'text': 'Give Baga reds about an hour in a decanter.', 'src': [s5.BA_WF, s5.BA_PE]},
    'age': {'text': 'The top Baga reds can improve for decades. Fresh whites and young sparkling wines are best within 3 to 5 years.', 'src': [s5.BA_BG, s5.BA_PE]},
    'food': {'text': 'Roast suckling pig is the famous local dish, with Baga or with sparkling wine. Older reds suit goat stewed in wine. Whites go with seafood.', 'src': [s5.BA_BG, s5.BA_PE]},
    'foods': ['pork', 'meat', 'seafood'],
    'try': [{'id': 'pt-dao', 'why': 'The neighbour in the hills, with softer reds'}, {'id': 'it-barolo', 'why': 'Another firm, long-lived red with fresh acidity'}, {'id': 'es-cava', 'why': 'Sparkling wine made in the same way'}],
    'producers': NO_TIERS8('Bairrada'),
}
C['pt-lisboa'] = {
    'checked': '2026-12-22',
    'wine': 'Lisboa reds and whites', 'colour': 'Red, white and rosé', 'grape': 'Arinto, Fernão Pires, Castelão',
    'say': SAY4('Lisboa', '/liʒˈβoɐ/', 'leezh-BOH-uh', 'Lisbon', 'Lisbon'),
    'taste': {'text': 'Reds: ripe cherry, plum and blackcurrant, with a little spice. Arinto whites: lemon, lime, white peach and pear.', 'src': [s5.LX_WA, s5.LX_SB, s5.LX_AL]},
    'style': {'text': 'Easy, fruity reds and fresh whites, cooled by the ocean. “Vinho leve” is a very light local wine, with 10% alcohol at most.', 'src': [s5.LX_SD, s5.LX_WA]},
    'grapes': {'text': 'About 90 grapes are allowed. Well-known whites are Arinto and Fernão Pires. Reds include Castelão, Aragonez (Tempranillo) and Touriga Nacional, and also Syrah.', 'src': [s5.LX_SD, s5.LX_WP]},
    'levels': {'text': 'Lisboa is a wide regional name (PGI). Nine smaller areas inside it have stricter rules and their own names. Bucelas, Colares and Carcavelos are the most famous.', 'src': [s5.LX_WP]},
    'area': {'text': 'A strip of hills about 150 km long beside the Atlantic, from Lisbon to the north. The coast is cool and windy. Behind the hills it is warmer.', 'src': [s5.LX_WA, s5.LX_SD]},
    'temp': {'text': 'Reds at 16–18 °C, says Sweden’s wine shop about one Lisboa red. For whites, a general guide: 10–12 °C.', 'src': [s5.LX_SB, BIVB_TEMP]},
    'glass': MIX_GLASS9, 'decant': NO_DEC9('Lisboa'),
    'age': {'text': 'The official document says the reds improve with age, but gives no years. White Bucelas can also age well.', 'src': [s5.LX_SD, s5.LX_BU]},
    'food': {'text': 'Reds with lamb, beef or rich vegetable dishes. Arinto whites with clams, mussels and other shellfish. White Colares goes with octopus salad.', 'src': [s5.LX_SB, s5.LX_AL, s5.LX_NG]},
    'foods': ['meat', 'veg', 'seafood'],
    'try': [{'id': 'pt-tejo', 'why': 'The warmer, flatter neighbour inland'}, {'id': 'pt-vinho-verde', 'why': 'Even lighter, crisper whites from the north'}, {'id': 'pt-alentejo', 'why': 'Riper, fuller reds from the south'}],
    'producers': NO_TIERS8('Lisboa'),
}
C['es-alicante'] = {
    'checked': '2026-12-22',
    'wine': 'Monastrell reds, Moscatel and Fondillón', 'colour': 'Red, white and rosé', 'grape': 'Monastrell, Moscatel de Alejandría',
    'say': NOSAY3('Alicante', 'Alicante_(DO)', 'Alicante DO'),
    'taste': {'text': 'Monastrell: black and red fruit, spice and dried herbs. Whites: white flowers, citrus and fresh fruit. Fondillón: nuts and wood.', 'src': [s5.AL_MO, s5.AL_SD]},
    'style': {'text': 'Full, ripe reds and fresh, scented Moscatel whites. Fondillón is a rare old red wine from overripe grapes. It is strong without any added alcohol, and spends at least ten years in oak.', 'src': [s5.AL_MO, s5.AL_SD]},
    'grapes': {'text': 'Monastrell, called Mourvèdre in France, is the main red. Moscatel de Alejandría is the main white and grows mostly near the coast.', 'src': [s5.AL_SD, s5.AL_FW]},
    'levels': {'text': 'One protected name. Fondillón has its own strict rules: only Monastrell, at least 16% natural alcohol and at least ten years in oak.', 'src': [s5.AL_SD]},
    'area': {'text': 'South-east Spain. The Vinalopó valley runs inland and grows most of the reds. La Marina lies on the coast to the north. It is dry and sunny, with about 2,800 hours of sun a year.', 'src': [s5.AL_FW]},
    'temp': {'text': 'Monastrell at 15–20 °C. For whites, a general guide: 10–12 °C.', 'src': [s5.AL_WF, BIVB_TEMP]},
    'glass': MIX_GLASS9,
    'decant': {'text': 'General guide by grape, not a rule of the region. Monastrell about an hour in a decanter.', 'general': True, 'src': [s5.AL_WF]},
    'age': {'text': 'General guide by grape, not a rule of the region. Good Monastrell can keep ten years or more.', 'general': True, 'src': [s5.AL_WF]},
    'food': {'text': 'Monastrell with roast pork, ribs, or rice and lentils. Fondillón with dark chocolate, blue cheese or crème brûlée.', 'src': [s5.AL_MO, s5.AL_FP]},
    'foods': ['pork', 'veg', 'cheese'],
    'try': [{'id': 'es-jumilla', 'why': 'Monastrell again, from the higher, drier land inland'}, {'id': 'fr-bandol', 'why': 'The same red grape in France, where it is called Mourvèdre'}, {'id': 'es-jerez-xeres-sherry', 'why': 'More nutty wines, aged for years in oak'}],
    'producers': NO_TIERS8('Alicante'),
}
C['es-calatayud'] = {
    'checked': '2026-12-22',
    'wine': 'Calatayud Garnacha', 'colour': 'Mostly red', 'grape': 'Garnacha, Tempranillo, Macabeo',
    'say': SAY4('Calatayud', '/kalataˈʝuð/', 'kah-lah-tah-YOOTH', 'Calatayud', 'Calatayud'),
    'taste': {'text': 'Reds: ripe fruit and flowers, with herbs, toast and spice in the best. Rosés: strawberry, raspberry and rose petal.', 'src': [s5.CA_SP]},
    'style': {'text': 'Fruity, smooth reds from old Garnacha vines high in the hills. The cold nights keep them fresh, though they are strong in alcohol. There are also fresh whites and bright rosés.', 'src': [s5.CA_SP, s5.CA_SD]},
    'grapes': {'text': 'Red Garnacha (Grenache) is the heart of the area, and many vines are very old. Tempranillo is next. The main whites are Macabeo, also called Viura, Garnacha Blanca and Chardonnay.', 'src': [s5.CA_SP, s5.CA_FW]},
    'levels': {'text': '“Viñas Viejas” means old vines, over 35 years. “Calatayud Superior” is the top red: mostly Garnacha from vines over 50 years old, aged at least six months in barrel.', 'src': [s5.CA_SP]},
    'area': {'text': 'In Aragon, in north-east Spain, around the town of Calatayud. Most vines grow at 650 to 900 m, on slate, clay, limestone and other soils. Summer days are hot and nights are cold.', 'src': [s5.CA_SP]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': DEC('grenache'), 'age': AGE('grenache'),
    'food': {'text': 'Old-vine Garnacha with roast lamb or pork, says one producer.', 'src': [s5.CA_RG]},
    'foods': ['meat', 'pork'],
    'try': [{'id': 'es-campo-de-borja', 'why': 'More old Garnacha, just to the north'}, {'id': 'es-priorat', 'why': 'Deeper, stronger Garnacha from slate hills'}, {'id': 'fr-chateauneuf-du-pape', 'why': 'The most famous French red based on the same grape'}],
    'producers': NO_TIERS8('Calatayud'),
}
C['at-kremstal'] = {
    'checked': '2026-12-22',
    'wine': 'Kremstal DAC', 'colour': 'White only for Kremstal DAC', 'grape': 'Grüner Veltliner, Riesling',
    'say': NOSAY3('Kremstal', 'Kremstal_DAC', 'Kremstal DAC'),
    'taste': {'text': 'Grüner Veltliner: fresh fruit and fine spice. Riesling: stone fruit, with a mineral side.', 'src': [s5.KR_SD]},
    'style': {'text': 'Dry whites. Wines from the rocky west are lean and mineral, and wines from the deep loess in the east are rounder. Reserve wines are stronger, sometimes with a touch of oak.', 'src': [s5.KR_SD, s5.KR_WP]},
    'grapes': {'text': 'Grüner Veltliner covers well over half of about 2,250 hectares, and Riesling about a tenth. The red Zweigelt grows here too, but is not sold as Kremstal DAC.', 'src': [s5.KR_WP, s5.KR_GL, s5.KR_SD]},
    'levels': {'text': 'Three steps, says one wine magazine: regional wine, village wine and single-vineyard wine (Riedenwein). Reserve on the label means at least 13% alcohol.', 'src': [s5.KR_WP, s5.KR_SD]},
    'area': {'text': 'Around the old Danube town of Krems, about 70 km west of Vienna, between the Wachau and the Kamptal. Warm air from the plain in the east meets cool air from the hills in the north-west.', 'src': [s5.KR_WP, s5.KR_SD]},
    'temp': {**AT_TEMP, 'text': '9–11 °C when young and light, 11–13 °C when ripe and full.'}, 'glass': {**AT_GLASS, 'text': 'A fairly small, tulip-shaped glass. Fill it no further than its widest point.'}, 'decant': DEC('riesling'),
    'age': {'text': 'One local producer says to drink its Grüner Veltliner Reserve now or within 5 to 10 years.', 'src': [s5.KR_WK]},
    'food': {'text': 'Fish, poultry, roast pork, salads and mushrooms. Wiener schnitzel is the classic match for Grüner Veltliner.', 'src': [s5.KR_WP, s5.KR_WK]},
    'foods': ['seafood', 'poultry', 'pork', 'veg'],
    'try': [{'id': 'at-wachau', 'why': 'The same two grapes on steep terraces just up the Danube'}, {'id': 'at-kamptal', 'why': 'The neighbour to the north-east, in a similar style'}, {'id': 'at-traisental', 'why': 'Lively Grüner Veltliner from south of the river'}],
    'producers': AT_TIERS('Kremstal'),
}
C['at-sudsteiermark'] = {
    'checked': '2026-12-22',
    'wine': 'Styrian Sauvignon Blanc', 'colour': 'Mostly white (91%)', 'grape': 'Sauvignon Blanc, Welschriesling, Pinot Blanc',
    'say': SAY4('Steiermark', '/ˈʃtaɪɐmark/', 'SHTY-er-mark', 'Styria', 'Styria'),
    'taste': {'text': 'Sauvignon Blanc: white peach and white pepper on slate, and tropical fruit and mandarin on sand. The best can be smoky.', 'src': [s5.SS_SJ]},
    'style': {'text': 'Fresh, dry, very fragrant whites. They run from light young wines to rich single-vineyard bottles.', 'src': [s5.SS_FA, s5.SS_SD]},
    'grapes': {'text': 'Sauvignon Blanc leads with about 21% of 2,563 hectares. Welschriesling, Pinot Blanc, Yellow Muscat (Gelber Muskateller) and Chardonnay follow. Chardonnay is called Morillon here.', 'src': [s5.SS_WB]},
    'levels': {'text': 'Three steps since 2018: regional wine, village wine and single-vineyard wine (Riedenwein). The five village names are Kitzeck-Sausal, Eichberg, Leutschach, Gamlitz and Ehrenhausen.', 'src': [s5.SS_DE]},
    'area': {'text': 'Very steep green hills in the south of Austria, by the border with Slovenia. It is warm and rainy, with cool nights. Much of the work must be done by hand.', 'src': [s5.SS_WB, s5.SS_SD, s5.SS_GL]},
    'temp': {**AT_TEMP, 'text': '9–11 °C when young and light, 11–13 °C when ripe and full.'}, 'glass': {**AT_GLASS, 'text': 'A fairly small, tulip-shaped glass. Fill it no further than its widest point.'}, 'decant': DEC('sauvignon-blanc'),
    'age': {'text': 'Most are made to drink young. The STK, a group of leading growers, expects its best sites to age for at least 5 to 10 years.', 'src': [s5.SS_FA, s5.SS_SJ]},
    'food': {'text': 'A cold platter of ham, sausage and cheese, called Brettljause, is the local classic at a wine tavern.', 'src': [s5.SS_ST]},
    'foods': ['pork', 'cheese'],
    'try': [{'id': 'at-vulkanland-steiermark', 'why': 'The neighbour to the east, on old volcanic soils'}, {'id': 'si-goriska-brda', 'why': 'Fresh whites from hills in western Slovenia'}, {'id': 'fr-sancerre', 'why': 'The French classic for Sauvignon Blanc'}],
    'producers': AT_TIERS('Südsteiermark'),
}
C['de-mittelrhein'] = {
    'checked': '2026-12-22',
    'wine': 'Mittelrhein Riesling', 'colour': 'Mostly white (84%)', 'grape': 'Riesling, Spätburgunder (Pinot Noir), Weißburgunder (Pinot Blanc)',
    'say': SAY4('Mittelrhein', '/ˈmɪtl̩ˌʁaɪn/', 'MIT-tel-rine', 'Middle_Rhine', 'Middle Rhine'),
    'taste': {'text': 'Apple, citrus, grapefruit, peach and apricot. Older Riesling gains honey and petrol notes.', 'src': [s5.MR_SD]},
    'style': {'text': 'Lively Riesling with firm acidity and a mineral side, most often dry. The few reds run from fresh to full.', 'src': [s5.MR_SD, s5.MR_GO]},
    'grapes': {'text': 'Riesling has 271 of 439 hectares (2025), almost two thirds. Pinot Noir, Pinot Blanc and Müller-Thurgau follow.', 'src': [s5.MR_DW]},
    'levels': DE_LEVELS,
    'area': {'text': 'Steep slate slopes above the Rhine between Bingen and Bonn, below old castles. It is one of Germany’s smallest wine regions. Bacharach, Oberwesel and Boppard are the best-known wine towns.', 'src': [s5.MR_DW, s5.MR_SD]},
    'temp': DE_MIX_TEMP, 'glass': DE_MIX_GLASS, 'decant': DEC('riesling'),
    'age': {'text': 'Riesling is best from a year after the harvest, and many need a few years; top wines keep almost without limit.', 'src': [D_RI]},
    'food': {'text': 'For Riesling, the main grape. Dry: prawn cocktail, grilled fish, or mushrooms in cream sauce. Off-dry: Thai curry. Sweet: blue cheese.', 'src': [D_SEA, D_MUSH, D_BBQ, D_CHEESE]},
    'foods': ['seafood', 'veg', 'cheese'],
    'try': [{'id': 'de-rheingau', 'why': 'Fuller Riesling, just up the river'}, {'id': 'de-mosel', 'why': 'Lighter Riesling, also from steep slate'}, {'id': 'de-nahe', 'why': 'Riesling from many kinds of soil, across the hills'}],
    'producers': DE_TIERS('Mittelrhein'),
}
C['de-hessische-bergstrasse'] = {
    'checked': '2026-12-22',
    'wine': 'Bergstraße Riesling', 'colour': 'Mostly white (78%)', 'grape': 'Riesling, Grauburgunder (Pinot Gris), Spätburgunder (Pinot Noir)',
    'say': SAY4('Hessische Bergstraße', '/ˈhɛsɪʃə ˈbɛʁkʃtʁaːsə/', 'HESS-ish-uh BAIRK-shtrah-suh', 'Hessische_Bergstrasse', 'Hessische Bergstrasse'),
    'taste': {'text': 'Whites: peach, apricot and citrus. Reds: cherry or dark berries.', 'src': [s5.HB_SD]},
    'style': {'text': 'Riesling here is a little leaner and firmer than in the Rheingau. Pinot Gris runs from lively to full.', 'src': [s5.HB_FA, s5.HB_WG]},
    'grapes': {'text': 'Riesling has 149 of 440 hectares (2025), about a third. Pinot Gris follows with 56. Red Riesling, an old, rare form of Riesling with reddish grapes, is a local speciality.', 'src': [s5.HB_DW, s5.HB_HE]},
    'levels': DE_LEVELS,
    'area': {'text': 'A tiny region on the sunny edge of the Odenwald hills, south of Frankfurt. Spring comes early, and almond trees flower here before most of Germany. A second small part lies around Groß-Umstadt.', 'src': [s5.HB_DW, s5.HB_SD]},
    'temp': DE_MIX_TEMP, 'glass': DE_MIX_GLASS, 'decant': DEC('riesling', 'pinot-noir'),
    'age': {'text': 'The Rieslings age almost as well as those of the Rheingau, says the Falstaff wine guide. It gives no years.', 'src': [s5.HB_FA]},
    'food': {'text': 'Local dishes include game and trout from the Odenwald. Silvaner goes with the local asparagus.', 'src': [s5.HB_DW, s5.HB_WG]},
    'foods': ['meat', 'seafood', 'veg'],
    'try': [{'id': 'de-rheingau', 'why': 'The other wine region of Hesse, with fuller Riesling'}, {'id': 'de-baden', 'why': 'The Bergstraße hills carry on into Baden, to the south'}, {'id': 'de-pfalz', 'why': 'More sunny Riesling, on the other side of the Rhine'}],
    'producers': DE_TIERS('Hessische Bergstraße'),
}
C['fr-aloxe-corton'] = {
    'checked': '2026-12-22',
    'wine': 'Aloxe-Corton', 'colour': 'Red (about 98%) and white', 'grape': 'Pinot Noir, Chardonnay',
    'say': SAY4('Aloxe-Corton', '/alɔs kɔʁtɔ̃/', 'ah-LOSS kor-TOHN', 'Aloxe-Corton', 'Aloxe-Corton'),
    'taste': {'text': 'Cherry, raspberry and blackberry, sometimes with rose or peony.', 'src': [s5.AC_AB, s5.AC_SD]},
    'style': {'text': 'Elegant reds with some body and firm but balanced tannins. The rare whites are fresh and mineral.', 'src': [s5.AC_SD]},
    'grapes': {'text': 'Reds come from Pinot Noir. Whites come from Chardonnay, with up to 10% Pinot Blanc. Only about 2% of the wine is white.', 'src': [s5.AC_SD, s5.AC_CC]},
    'levels': {'text': 'Village wine and, one step up, Premier Cru from 14 named sites. The great vineyards on the hill above, Corton and Corton-Charlemagne, are Grands Crus with names of their own.', 'src': [s5.AC_IN]},
    'area': {'text': 'A small village just north of Beaune in Burgundy, on the slopes of the hill of Corton. There are about 120 hectares of vines, spread over three villages.', 'src': [s5.AC_SD, s5.AC_CC, s5.AC_IN]},
    'temp': {'text': '14–16 °C, say two producers.', 'src': [s5.AC_LL, s5.AC_AB]},
    'glass': RED_GLASS, 'decant': DEC('pinot-noir'),
    'age': {'text': 'Producers suggest 3 to 8 years. Wikipedia gives 5 to 15.', 'src': [s5.AC_AB, s5.AC_LL, s5.AC_EN]},
    'food': {'text': 'Beef, duck, game, chicken in red wine (coq au vin) or aged cheese.', 'src': [s5.AC_LL, s5.AC_AB]},
    'foods': ['meat', 'poultry', 'cheese'],
    'try': [{'id': 'fr-corton', 'why': 'The Grand Cru on the same hill, deeper and longer-lived'}, {'id': 'fr-pommard', 'why': 'Another firm red from the Côte de Beaune'}, {'id': 'fr-savigny-les-beaune-ou-savigny-les-beaune-cote-de-beaune', 'why': 'The next village, usually a little lighter'}],
    'producers': NO_TIERS8('Aloxe-Corton'),
}

# Tier 3-1: Loire, Rhône and Languedoc
import t3_france as s6
C['fr-vouvray'] = {
    'checked': '2026-12-23',
    'wine': 'Vouvray, dry to sweet, still or sparkling', 'colour': 'White only', 'grape': 'Chenin Blanc',
    'say': SAY4('Vouvray', '/vuvʁɛ/', 'voo-VRAY', 'Vouvray_(wine)', 'Vouvray'),
    'taste': {'text': 'Citrus, apple, peach, acacia flower and honey.', 'src': [s6.VO_TF, s6.VO_CC]},
    'style': {'text': 'One grape, many styles: dry, half-dry, sweet, lightly sparkling and sparkling. The label often says which: sec is dry, demi-sec is half-dry, moelleux is sweet.', 'src': [s6.VO_CC, s6.VO_WK]},
    'grapes': {'text': 'Chenin Blanc. The rules allow up to 5% of a rare local grape, Orbois.', 'src': [s6.VO_CC]},
    'levels': {'text': 'One protected name, with no ranks. The styles differ by sweetness and by bubbles.', 'src': [s6.VO_CC]},
    'area': {'text': 'Hills on the north bank of the Loire, just east of the city of Tours. Many cellars are caves cut into the soft white rock.', 'src': [s6.VO_CC]},
    'temp': {'text': 'Dry at about 8 °C. Half-dry, sweet and sparkling at 11–12 °C.', 'src': [s6.VO_TF]},
    'glass': WHITE_GLASS,
    'decant': {'text': 'Half-dry and sweet wines gain from a decanter, says Taste France. It gives no advice for the others.', 'src': [s6.VO_TF]},
    'age': {'text': 'Dry about 5 years, sweet 10 years or more, and top years for decades. Sparkling wine is for the next few years. Wikipedia gives dry wines from good years 15 to 20.', 'src': [s6.VO_TF, s6.VO_WK]},
    'food': {'text': 'Dry with fish, seafood and goat cheese. Half-dry with fish or white meat in cream. Sweet with blue cheese, or an apple, pear or almond dessert.', 'src': [s6.VO_TF]},
    'foods': ['seafood', 'poultry', 'cheese'],
    'try': [{'id': 'fr-montlouis-sur-loire', 'why': 'The same grape, straight across the river'}, {'id': 'fr-savennieres', 'why': 'Dry, firm Chenin Blanc from further down the Loire'}, {'id': 'fr-coteaux-du-layon', 'why': 'Sweet wine from Chenin Blanc'}],
    'producers': NO_TIERS8('Vouvray'),
}
C['fr-pouilly-fume'] = {
    'checked': '2026-12-23',
    'wine': 'Pouilly-Fumé', 'colour': 'White only', 'grape': 'Sauvignon Blanc',
    'say': SAY4('Pouilly-Fumé', '/puji fyme/', 'poo-YEE foo-MAY', 'Pouilly-Fumé', 'Pouilly-Fumé'),
    'taste': {'text': 'Grapefruit, green apple, gooseberry and white flowers, with a stony note.', 'src': [s6.PF_TF, s6.PF_CC]},
    'style': {'text': 'Dry, fresh and elegant. Wines from white clay are fuller, and wines from flint are the most stony.', 'src': [s6.PF_CC]},
    'grapes': {'text': 'Only Sauvignon Blanc. Pouilly-Fuissé sounds alike, but it is a Chardonnay from Burgundy.', 'src': [s6.PF_CC]},
    'levels': {'text': 'One protected name, with no ranks. “Blanc Fumé de Pouilly” is the same wine. “Pouilly-sur-Loire” is a different one, from Chasselas.', 'src': [s6.PF_CC]},
    'area': {'text': 'Seven villages on the right bank of the Loire, facing Sancerre across the river. There were about 1,250 hectares of vines in 2009.', 'src': [s6.PF_CC]},
    'temp': {'text': '8–10 °C.', 'src': [s6.PF_TF]},
    'glass': WHITE_GLASS, 'decant': DEC('sauvignon-blanc'),
    'age': {'text': 'Good young, and it keeps for several years. The growers say it can be interesting after 5 or 10 years, or more.', 'src': [s6.PF_GR]},
    'food': {'text': 'Seafood, river fish, smoked fish, white meat with lemon or cream, asparagus risotto, or the goat cheese Crottin de Chavignol.', 'src': [s6.PF_TF, s6.PF_GR]},
    'foods': ['seafood', 'poultry', 'cheese'],
    'try': [{'id': 'fr-sancerre', 'why': 'The same grape, on the other side of the river'}, {'id': 'fr-menetou-salon', 'why': 'Another fresh Sauvignon Blanc from close by'}, {'id': 'fr-quincy', 'why': 'Lighter Sauvignon Blanc from sandy land to the west'}],
    'producers': NO_TIERS8('Pouilly-Fumé'),
}
C['fr-crozes-hermitage'] = {
    'checked': '2026-12-23',
    'wine': 'Crozes-Hermitage', 'colour': 'Red (about 90%) and white', 'grape': 'Syrah, Marsanne, Roussanne',
    'say': SAY4('Crozes-Hermitage', '/kʁoz ɛʁmitaʒ/', 'krohz air-mee-TAHZH', 'Crozes-Hermitage', 'Crozes-Hermitage'),
    'taste': {'text': 'Reds: cherry, blackberry and blackcurrant bud, sometimes with flowers and spice. Whites: flowers and fresh fruit.', 'src': [s6.CZ_IR, s6.CZ_GU, s6.CZ_JA]},
    'style': {'text': 'Reds from the hills in the north are firmer. Those from the flat land in the south are softer and more fruity. Whites are fresh.', 'src': [s6.CZ_WS, s6.CZ_IR]},
    'grapes': {'text': 'Reds come from Syrah, sometimes with a little Marsanne or Roussanne. Whites come from Marsanne and Roussanne.', 'src': [s6.CZ_IR, s6.CZ_WK]},
    'levels': {'text': 'One protected name, with no ranks. It is one of the crus, the named top areas of the Rhône, and the largest in the north.', 'src': [s6.CZ_IR]},
    'area': {'text': 'Eleven villages on the left bank of the Rhône, all around the hill of Hermitage.', 'src': [s6.CZ_IR]},
    'temp': {'text': 'Reds at 16–18 °C, say two producers. For whites, a general guide: 10–12 °C.', 'src': [s6.CZ_GU, s6.CZ_JA, BIVB_TEMP]},
    'glass': MIX_GLASS9,
    'decant': {'text': 'A wine merchant suggests two hours in a carafe for reds aged in barrels.', 'src': [s6.CZ_CM]},
    'age': {'text': 'INAO calls it a wine to keep for a medium time. Producers suggest about 8 years, and up to 20 for a top red.', 'src': [s6.CZ_IW, s6.CZ_GU, s6.CZ_JA]},
    'food': {'text': 'Reds with red meat, game or cheese. Whites with scallops, sole or sushi.', 'src': [s6.CZ_GU, s6.CZ_CM]},
    'foods': ['meat', 'seafood', 'cheese'],
    'try': [{'id': 'fr-hermitage', 'why': 'The great hill in the middle: deeper wines that keep longer'}, {'id': 'fr-saint-joseph', 'why': 'The same grapes on steep granite across the river'}, {'id': 'fr-cornas', 'why': 'A darker, stronger Syrah from further south'}],
    'producers': NO_TIERS8('Crozes-Hermitage'),
}
C['fr-saint-joseph'] = {
    'checked': '2026-12-23',
    'wine': 'Saint-Joseph', 'colour': 'Red (about 90%) and white', 'grape': 'Syrah, Marsanne, Roussanne',
    'say': SAY4('Saint-Joseph', '/sɛ̃ ʒozɛf/', 'san zho-ZEF', 'Saint-Joseph_AOC', 'Saint-Joseph AOC'),
    'taste': {'text': 'Reds: ripe fruit, spice, liquorice and forest floor. Whites: white flowers and honey.', 'src': [s6.SJ_CC, s6.SJ_IN]},
    'style': {'text': 'Reds are elegant, with velvety tannins. Whites are dry but feel rich.', 'src': [s6.SJ_CC]},
    'grapes': {'text': 'Reds are at least 90% Syrah. Whites are mostly Marsanne, with some Roussanne.', 'src': [s6.SJ_CC]},
    'levels': {'text': 'One protected name, with no ranks. It is one of the crus, the named top areas of the Rhône.', 'src': [s6.SJ_IN]},
    'area': {'text': 'A narrow strip of steep hills, about 60 km long, on the right bank of the northern Rhône.', 'src': [s6.SJ_CC]},
    'temp': {'text': 'Reds at 16–18 °C, whites at 12–14 °C, says a wine shop.', 'src': [s6.SJ_VT]},
    'glass': MIX_GLASS9,
    'decant': {'text': 'No need to decant, says a wine shop.', 'src': [s6.SJ_VT]},
    'age': {'text': 'Usually 3 to 10 years. The best reach about 12, says a wine shop.', 'src': [s6.SJ_VT]},
    'food': {'text': 'Reds with grilled red meat, game, mushrooms or Comté. Whites with fish in cream, scallops, poultry curry or goat cheese.', 'src': [s6.SJ_VT]},
    'foods': ['meat', 'poultry', 'seafood', 'cheese'],
    'try': [{'id': 'fr-crozes-hermitage', 'why': 'The same grapes on the other bank, often softer'}, {'id': 'fr-cote-rotie', 'why': 'Fine, scented Syrah from the steep hills to the north'}, {'id': 'fr-condrieu', 'why': 'The rich white next door, from Viognier'}],
    'producers': NO_TIERS8('Saint-Joseph'),
}
C['fr-gigondas'] = {
    'checked': '2026-12-23',
    'wine': 'Gigondas', 'colour': 'Red (about 99%), with a little rosé and white', 'grape': 'Grenache, Syrah, Mourvèdre',
    'say': SAY4('Gigondas', '/ʒiɡɔ̃das/', 'zhee-gohn-DAHSS', 'Gigondas', 'Gigondas'),
    'taste': {'text': 'Very ripe red and black fruit, prune, fig, white pepper, thyme and liquorice. With age, forest floor and truffle.', 'src': [s6.GI_IN, s6.GI_CC]},
    'style': {'text': 'Big, warm reds made to keep. The rare white, new since the 2023 vintage, has almond, honey and fennel.', 'src': [s6.GI_CC, s6.GI_DC]},
    'grapes': {'text': 'At least half Grenache, with Syrah and Mourvèdre. The white is mostly Clairette.', 'src': [s6.GI_CC, s6.GI_DC]},
    'levels': {'text': 'One protected name, with no ranks. It is one of the crus, the named top areas of the Rhône.', 'src': [s6.GI_IN]},
    'area': {'text': 'One village in the southern Rhône, below the jagged limestone peaks of the Dentelles de Montmirail.', 'src': [s6.GI_CC]},
    'temp': {'text': 'Reds at 16–18 °C, says one producer. Another says 18–19 °C, and a wine shop 15–16 °C.', 'src': [s6.GI_GU, s6.GI_CH, s6.GI_VT]},
    'glass': RED_GLASS,
    'decant': {'text': '15 to 30 minutes in a decanter, says one producer.', 'src': [s6.GI_CH]},
    'age': {'text': 'Producers suggest from 5 to about 10 years.', 'src': [s6.GI_CH, s6.GI_GU, s6.GI_VT]},
    'food': {'text': 'Beef, lamb shank, wild boar, mushrooms, ratatouille or Comté.', 'src': [s6.GI_VT, s6.GI_CH]},
    'foods': ['meat', 'veg', 'cheese'],
    'try': [{'id': 'fr-vacqueyras', 'why': 'The next village, often a little softer'}, {'id': 'fr-chateauneuf-du-pape', 'why': 'The most famous Grenache blend, to the south-west'}, {'id': 'fr-rasteau', 'why': 'Another warm red from the hills close by'}],
    'producers': NO_TIERS8('Gigondas'),
}
C['fr-vacqueyras'] = {
    'checked': '2026-12-23',
    'wine': 'Vacqueyras', 'colour': 'Red (about 95%), with a little rosé and white', 'grape': 'Grenache, Syrah, Mourvèdre',
    'say': SAY4('Vacqueyras', '/vakeʁas/', 'vah-kay-RAHSS', 'Vacqueyras', 'Vacqueyras'),
    'taste': {'text': 'Reds: ripe or jammy red and black fruit, then spice and leather with age. Whites: flowers and citrus.', 'src': [s6.VQ_CC]},
    'style': {'text': 'Powerful, round reds with firm tannins. Rosés are rich. Whites are rare and scented.', 'src': [s6.VQ_CC]},
    'grapes': {'text': 'At least half Grenache, with Syrah and Mourvèdre. Decanter says that many reds are about 70% Grenache and 20% Syrah.', 'src': [s6.VQ_CC, s6.VQ_DC]},
    'levels': {'text': 'One protected name, with no ranks. It has been one of the crus, the named top areas of the Rhône, since 1990.', 'src': [s6.VQ_CC]},
    'area': {'text': 'Two villages in the southern Rhône, Vacqueyras and Sarrians, between Gigondas and Beaumes de Venise.', 'src': [s6.VQ_CC]},
    'temp': {'text': 'Reds at 14–16 °C, whites at 10–12 °C, rosés at 8–10 °C, says a wine shop.', 'src': [s6.VQ_VT]},
    'glass': MIX_GLASS9,
    'decant': {'text': 'About an hour for young reds, says a wine shop.', 'src': [s6.VQ_VT]},
    'age': {'text': 'Reds from 2 to about 8 or 10 years. Whites up to about 5.', 'src': [s6.VQ_DC, s6.VQ_VT]},
    'food': {'text': 'Reds with lamb, beef, stew, cassoulet or Comté. Whites with roast fish, scallops or chicken in cream.', 'src': [s6.VQ_VT, s6.VQ_DC]},
    'foods': ['meat', 'poultry', 'seafood', 'cheese'],
    'try': [{'id': 'fr-gigondas', 'why': 'The next village, higher and often firmer'}, {'id': 'fr-lirac', 'why': 'Reds, rosés and whites from similar grapes, across the Rhône'}, {'id': 'fr-cotes-du-rhone-villages', 'why': 'Simpler blends of the same grapes'}],
    'producers': NO_TIERS8('Vacqueyras'),
}
C['fr-picpoul-de-pinet'] = {
    'checked': '2026-12-23',
    'wine': 'Picpoul de Pinet', 'colour': 'White only', 'grape': 'Piquepoul Blanc',
    'say': SAY4('Picpoul', '/pikpul/', 'peek-POOL', 'Picpoul', 'Picpoul'),
    'taste': {'text': 'Lemon, grapefruit, lime blossom and hawthorn.', 'src': [s6.PI_IN]},
    'style': {'text': 'Dry, light and very fresh. A few wines labelled “Patience” are aged for at least six months and feel fuller.', 'src': [s6.PI_IN, s6.PI_DC]},
    'grapes': {'text': 'Only Piquepoul Blanc. On the label it is spelt Picpoul.', 'src': [s6.PI_IN]},
    'levels': {'text': 'One protected name, with no ranks.', 'src': [s6.PI_IN]},
    'area': {'text': 'Six villages around the Thau lagoon, by the Mediterranean Sea. The lagoon is known for its oysters.', 'src': [s6.PI_IN, s6.PI_DC]},
    'temp': {'text': '8–10 °C, says one producer.', 'src': [s6.PI_MG]},
    'glass': WHITE_GLASS, 'decant': NO_DEC9('Picpoul de Pinet'),
    'age': {'text': 'Drink it young, within about two years. “Patience” wines can keep longer.', 'src': [s6.PI_MG, s6.PI_DC]},
    'food': {'text': 'Oysters above all. Also mussels, squid, sushi and salads.', 'src': [s6.PI_DC, s6.PI_MG]},
    'foods': ['seafood', 'veg'],
    'try': [{'id': 'fr-muscadet-sevre-et-maine', 'why': 'The other classic French white for oysters'}, {'id': 'fr-entre-deux-mers', 'why': 'A fresh, dry white from Bordeaux'}, {'id': 'fr-languedoc', 'why': 'The wide area around it, with many styles'}],
    'producers': NO_TIERS8('Picpoul de Pinet'),
}
C['fr-minervois'] = {
    'checked': '2026-12-23',
    'wine': 'Minervois', 'colour': 'Mostly red, also rosé and white', 'grape': 'Syrah, Grenache, Carignan',
    'say': SAY4('Minervois', '/minɛʁvwa/', 'mee-nair-VWAH', 'Minervois', 'Minervois'),
    'taste': {'text': 'Reds: ripe fruit, spice and liquorice. Rosés: red fruit. Whites: flowers, and sometimes peach.', 'src': [s6.MI_IN]},
    'style': {'text': 'Warm, powerful red blends, some for now and some for keeping. Rosés and whites are fresh.', 'src': [s6.MI_IN]},
    'grapes': {'text': 'Reds blend Syrah, Grenache and Mourvèdre with grapes such as Carignan and Cinsaut.', 'src': [s6.MI_WK]},
    'levels': {'text': 'Minervois, and one step up, Minervois-La Livinière. That name is for reds from six villages, aged for at least 15 months.', 'src': [s6.MI_DC, s6.MI_GB]},
    'area': {'text': 'Languedoc, in the south of France, between the Montagne Noire hills and the Canal du Midi.', 'src': [s6.MI_IN]},
    'temp': {'text': 'Reds at 15–18 °C, whites at 8–11 °C, say a producer and a wine shop.', 'src': [s6.MI_GB, s6.MI_VT]},
    'glass': MIX_GLASS9,
    'decant': {'text': 'Decant a red if it seems closed, says a wine shop.', 'src': [s6.MI_VT]},
    'age': {'text': 'Reds 3 to 5 years, and the best about 10. Whites 2 to 5 years.', 'src': [s6.MI_VT, s6.MI_DC]},
    'food': {'text': 'Reds with grilled meat, duck, lamb, cassoulet or aged cheese. Whites with scallops or curried shrimp.', 'src': [s6.MI_VT, s6.MI_GB]},
    'foods': ['meat', 'poultry', 'seafood', 'cheese'],
    'try': [{'id': 'fr-corbieres', 'why': 'The wilder hills to the south, with similar blends'}, {'id': 'fr-saint-chinian', 'why': 'The next area to the east'}, {'id': 'fr-faugeres', 'why': 'Reds of the same family, from schist'}],
    'producers': NO_TIERS8('Minervois'),
}
C['fr-corbieres'] = {
    'checked': '2026-12-23',
    'wine': 'Corbières', 'colour': 'Mostly red, also rosé and white', 'grape': 'Carignan, Grenache, Syrah',
    'say': SAY4('Corbières', '/kɔʁbjɛʁ/', 'kor-BYAIR', 'Corbières_AOC', 'Corbières AOC'),
    'taste': {'text': 'Reds: blackberry, blackcurrant, thyme, wild herbs and liquorice. Whites: white flowers.', 'src': [s6.CB_TF, s6.CB_SD]},
    'style': {'text': 'Firm, powerful red blends with a wild, herbal side. Rosés are fresh and whites are round.', 'src': [s6.CB_SD, s6.CB_TF]},
    'grapes': {'text': 'Reds must blend two or more grapes. Old Carignan is the pride of the area, with Grenache, Syrah and Mourvèdre.', 'src': [s6.CB_SD, s6.CB_DC]},
    'levels': {'text': 'Corbières, and Corbières-Boutenac, a stricter red with a protected name of its own since 2005.', 'src': [s6.CB_WK]},
    'area': {'text': 'Rough, windy hills in the south of France, between the Pyrenees and the sea. It is the largest protected area in Languedoc.', 'src': [s6.CB_SD, s6.CB_TF]},
    'temp': {'text': 'Reds at 16 °C, says one producer. For whites and rosés, a general guide: 10–12 °C.', 'src': [s6.CB_GB, BIVB_TEMP]},
    'glass': MIX_GLASS9, 'decant': DEC('grenache', 'syrah', 'carignan'),
    'age': {'text': 'Reds 2 to 5 years, and more than 10 for top years. Whites 1 to 3 years.', 'src': [s6.CB_TF]},
    'food': {'text': 'Reds with grilled red meat, game birds, mushrooms or cured meats. Whites with grilled fish or goat cheese.', 'src': [s6.CB_TF]},
    'foods': ['meat', 'poultry', 'pork', 'seafood', 'cheese'],
    'try': [{'id': 'fr-boutenac', 'why': 'The stricter red from the heart of the hills'}, {'id': 'fr-minervois', 'why': 'Similar blends from the other side of the river Aude'}, {'id': 'fr-fitou', 'why': 'Carignan and Grenache from the southern edge'}],
    'producers': NO_TIERS8('Corbières'),
}

# Tier 3-2: Italy, from Piedmont to Sardinia
import t3_italy as s7
C['it-roero'] = {
    'checked': '2026-12-23',
    'wine': 'Roero, red and white', 'colour': 'White (Arneis) and red (Nebbiolo)', 'grape': 'Arneis, Nebbiolo',
    'say': SAY4('Roero', '/roˈɛːro/', 'ro-EH-ro', 'Roero', 'Roero'),
    'taste': {'text': 'White: white flowers, peach, apricot and apple, with an almond finish. Red: dark fruit, and spice as it ages.', 'src': [s7.RO_LA, s7.RO_LN]},
    'style': {'text': 'Whites are dry, delicate and fresh. Reds are fragrant and dry, with good body and some tannin. There is some sparkling Arneis too.', 'src': [s7.RO_SD, s7.RO_LN]},
    'grapes': {'text': 'White is at least 95% Arneis. Red is at least 95% Nebbiolo. There is far more Arneis: about 1,007 hectares, against 363 of Nebbiolo.', 'src': [s7.RO_IW, s7.RO_DC]},
    'levels': {'text': 'One name with the top Italian rank, DOCG. Riserva is aged longer: 32 months for red and 16 for white. A named vineyard area may stand on the label.', 'src': [s7.RO_IW, s7.RO_DC]},
    'area': {'text': 'Nineteen villages in Piedmont, on the left bank of the river Tanaro. Barolo and Barbaresco lie on the other side. The soils are sandy.', 'src': [s7.RO_SD]},
    'temp': {'text': 'White at 8–10 °C. Red at 18–20 °C, says a regional guide; a wine shop says 16–18 °C.', 'src': [s7.RO_LA, s7.RO_LN, s7.RO_VM]},
    'glass': MIX_GLASS9, 'decant': NO_DEC9('Roero'),
    'age': {'text': 'Older reds can age as well as Barolo and Barbaresco, says Decanter. It gives no number of years, and no checked source gives one for the white.', 'src': [s7.RO_DC]},
    'food': {'text': 'White with fish, fried food, risotto, white meat or fresh cheese. Red with filled pasta, lasagne, roasts or grilled meat.', 'src': [s7.RO_LA, s7.RO_LN]},
    'foods': ['seafood', 'pasta', 'meat', 'cheese'],
    'try': [{'id': 'it-langhe', 'why': 'Easy Nebbiolo and Arneis from the hills across the river'}, {'id': 'it-barbaresco', 'why': 'Firmer Nebbiolo from the other bank'}, {'id': 'it-gavi', 'why': 'Another crisp white from Piedmont'}],
    'producers': NO_TIERS8('Roero'),
}
C['it-valtellina-superiore'] = {
    'checked': '2026-12-23',
    'wine': 'Valtellina Superiore', 'colour': 'Red only', 'grape': 'Nebbiolo',
    'say': SAY4('Valtellina', '/valtelˈliːna/', 'val-tel-LEE-na', 'Valtellina', 'Valtellina'),
    'taste': {'text': 'Cherry, rose and almond.', 'src': [s7.VS_DC]},
    'style': {'text': 'Mountain Nebbiolo: scented and elegant, with a lighter body, light tannins and high acidity.', 'src': [s7.VS_DC]},
    'grapes': {'text': 'At least 90% Nebbiolo. People here call it Chiavennasca.', 'src': [s7.VS_SD, s7.VS_IW]},
    'levels': {'text': 'Superiore has the top Italian rank, DOCG. Five smaller areas may stand on the label: Sassella, Grumello, Inferno, Valgella and Maroggia. Riserva is aged for three years. Sforzato, from dried grapes, is a separate name.', 'src': [s7.VS_SD, s7.VS_IW]},
    'area': {'text': 'Steep stone terraces in the Alps, close to Switzerland. They face south, 300 to 700 metres high.', 'src': [s7.VS_SD]},
    'temp': {'text': '18–20 °C, says The Italian Taste.', 'src': [s7.VS_TI]},
    'glass': RED_GLASS,
    'decant': {'text': 'Open the bottle a few hours before serving, says The Italian Taste.', 'src': [s7.VS_TI]},
    'age': {'text': '5 to 6 years, and up to 10 for Riserva, says The Italian Taste.', 'src': [s7.VS_TI]},
    'food': {'text': 'Roast red meat, venison, game, aged cheese, or pizzoccheri, the local buckwheat pasta with cheese and greens.', 'src': [s7.VS_TI]},
    'foods': ['meat', 'pasta', 'cheese'],
    'try': [{'id': 'it-sforzato-di-valtellina', 'why': 'The strong wine of the same valley, from dried Nebbiolo'}, {'id': 'it-gattinara', 'why': 'Another northern Nebbiolo, from the foot of the Alps'}, {'id': 'it-barolo', 'why': 'Nebbiolo at its most powerful'}],
    'producers': NO_TIERS8('Valtellina Superiore'),
}
C['it-lugana'] = {
    'checked': '2026-12-23',
    'wine': 'Lugana', 'colour': 'White only', 'grape': 'Turbiana (Trebbiano di Soave)',
    'say': [{'text': 'Lugana', 'na': 'No checked source gives a pronunciation, and Wikipedia has no page on the wine.', 'src': [s7.LU_IW]}],
    'taste': {'text': 'Flowers, almond, citrus, hazelnut and a stony note.', 'src': [s7.LU_SD]},
    'style': {'text': 'Mostly dry, fresh and soft. Superiore and Riserva are fuller. A little sweet and sparkling wine is made too.', 'src': [s7.LU_SD, s7.LU_CO]},
    'grapes': {'text': 'At least 90% Turbiana. It is the same grape as Verdicchio, and the rules call it Trebbiano di Soave.', 'src': [s7.LU_SD, s7.LU_DC]},
    'levels': {'text': 'One protected name. Superiore is aged for at least one year and Riserva for two.', 'src': [s7.LU_IW, s7.LU_CO]},
    'area': {'text': 'Flat clay land on the south shore of Lake Garda, between Lombardy and Veneto.', 'src': [s7.LU_SD]},
    'temp': {'text': '8–10 °C, or 10–12 °C for fuller wines, says a wine shop.', 'src': [s7.LU_SU]},
    'glass': WHITE_GLASS, 'decant': NO_DEC9('Lugana'),
    'age': {'text': 'The growers say 2 to 3 years for basic wine and up to ten for Superiore. Decanter often finds it best at 4 to 5 years.', 'src': [s7.LU_CO, s7.LU_DC]},
    'food': {'text': 'Fried fish, lake fish, raw fish or seafood pasta. Riserva with turbot, chicken or seafood risotto. Late harvest with cheese.', 'src': [s7.LU_DF]},
    'foods': ['seafood', 'pasta', 'poultry', 'cheese'],
    'try': [{'id': 'it-verdicchio-dei-castelli-di-jesi', 'why': 'The same grape under its other name, near the Adriatic'}, {'id': 'it-soave', 'why': 'Another almond-scented white from just to the east'}, {'id': 'it-custoza', 'why': 'A light blend from the hills next door'}],
    'producers': NO_TIERS8('Lugana'),
}
C['it-verdicchio-dei-castelli-di-jesi'] = {
    'checked': '2026-12-23',
    'wine': 'Verdicchio dei Castelli di Jesi', 'colour': 'White only', 'grape': 'Verdicchio',
    'say': SAY4('Verdicchio', '/verˈdikkjo/', 'vair-DEEK-kyo', 'Verdicchio', 'Verdicchio') + SAY4('Jesi', '/ˈjɛːzi/', 'YEH-zee', 'Jesi', 'Jesi'),
    'taste': {'text': 'Apple, pear, almond and white pepper, with a slightly bitter finish.', 'src': [s7.VJ_DP, s7.VJ_SD]},
    'style': {'text': 'Dry and fresh, from light to full. There is also sparkling wine, and sweet passito from dried grapes.', 'src': [s7.VJ_SD, s7.VJ_DP]},
    'grapes': {'text': 'At least 85% Verdicchio. Other white grapes of the region may join it.', 'src': [s7.VJ_SD, s7.VJ_WK]},
    'levels': {'text': 'Classico comes from the oldest part of the area. Superiore has a lower yield and more alcohol. The still Riserva is a separate name with the top rank, DOCG.', 'src': [s7.VJ_SD, s7.VJ_IW]},
    'area': {'text': 'Hills along the river Esino in the Marche, between the Apennine mountains and the Adriatic Sea, around the town of Jesi.', 'src': [s7.VJ_SD, s7.VJ_WK]},
    'temp': {'text': '8–10 °C for simple wine and 10–12 °C for fuller ones, says a wine shop.', 'src': [s7.VJ_SV, s7.VJ_SP]},
    'glass': WHITE_GLASS, 'decant': NO_DEC9('Verdicchio dei Castelli di Jesi'),
    'age': {'text': 'A wine shop suggests about 4 years for simple wine and 8 or more for some Superiore. The separate Riserva keeps 2 to 6 years, says the Grana Padano cheese body.', 'src': [s7.VJ_SV, s7.VJ_SP, s7.VJ_GP]},
    'food': {'text': 'Mixed fried fish, spaghetti with clams, risotto or artichokes. Older wine with lobster, fish stew, pork, chicken or Pecorino.', 'src': [s7.VJ_DP]},
    'foods': ['seafood', 'pasta', 'veg', 'poultry', 'cheese'],
    'try': [{'id': 'it-verdicchio-di-matelica', 'why': 'The same grape in a higher valley inland'}, {'id': 'it-castelli-di-jesi-verdicchio-riserva', 'why': 'The top wine of the same hills, aged longer'}, {'id': 'it-lugana', 'why': 'The same grape by Lake Garda'}],
    'producers': NO_TIERS8('Verdicchio'),
}

C['it-orvieto'] = {
    'checked': '2026-12-23',
    'wine': 'Orvieto', 'colour': 'White only', 'grape': 'Trebbiano Toscano, Grechetto',
    'say': SAY4('Orvieto', '/orˈvjɛːto/', 'or-VYEH-to', 'Orvieto', 'Orvieto'),
    'taste': {'text': 'Citrus, apple, white flowers and herbs, with an almond finish.', 'src': [s7.OR_RU]},
    'style': {'text': 'Mostly dry, light and gentle. A little is medium-dry or sweet, some of it from grapes with noble rot.', 'src': [s7.OR_SD, s7.OR_WK]},
    'grapes': {'text': 'At least 60% Trebbiano Toscano and Grechetto together. Other white grapes make up the rest.', 'src': [s7.OR_IW]},
    'levels': {'text': 'Classico comes from the land around the town. Superiore has a lower yield and more alcohol.', 'src': [s7.OR_SD, s7.OR_IW]},
    'area': {'text': 'Hills around the rock town of Orvieto, in Umbria, with a part in Lazio. Rome lies to the south.', 'src': [s7.OR_SD, s7.OR_IW]},
    'temp': {'text': '8–10 °C, says one producer. A wine shop gives 10–12 °C for a Superiore.', 'src': [s7.OR_RU, s7.OR_SU]},
    'glass': WHITE_GLASS, 'decant': NO_DEC9('Orvieto'),
    'age': {'text': 'A wine shop suggests about 6 years for one Classico Superiore. No checked source gives a time for simple Orvieto.', 'src': [s7.OR_SU]},
    'food': {'text': 'Cured meats, raw shellfish, grilled fish, vegetables, chicken or risotto.', 'src': [s7.OR_RU, s7.OR_SU]},
    'foods': ['seafood', 'veg', 'poultry', 'pork'],
    'try': [{'id': 'it-est-est-est-di-montefiascone', 'why': 'A light white from the next hills, in Lazio'}, {'id': 'it-frascati', 'why': 'The white of Rome, from volcanic soil too'}, {'id': 'it-vernaccia-di-san-gimignano', 'why': 'A firmer white from another hill town'}],
    'producers': NO_TIERS8('Orvieto'),
}
C['it-frascati'] = {
    'checked': '2026-12-23',
    'wine': 'Frascati', 'colour': 'White only', 'grape': 'Malvasia Bianca di Candia, Malvasia del Lazio',
    'say': SAY4('Frascati', '/fraˈskaːti/', 'fra-SKAH-tee', 'Frascati', 'Frascati'),
    'taste': {'text': 'Yellow apple, wild flowers, peach and almond.', 'src': [s7.FR_FW]},
    'style': {'text': 'Soft and savoury. Most is dry; some is medium-dry or medium-sweet, and a little is sparkling.', 'src': [s7.FR_SD, s7.FR_IW]},
    'grapes': {'text': 'At least 70% Malvasia, of two kinds. Trebbiano, Bellone and others may make up the rest.', 'src': [s7.FR_IW]},
    'levels': {'text': 'Frascati is the simple wine. Frascati Superiore and the sweet Cannellino di Frascati are separate names with the top rank, DOCG.', 'src': [s7.FR_IW]},
    'area': {'text': 'The north side of the Alban Hills, old volcanoes just south-east of Rome.', 'src': [s7.FR_SD, s7.FR_WK]},
    'temp': {'text': 'Cool, but not cold, says a travel site about Frascati Superiore. No checked source gives a figure for simple Frascati.', 'src': [s7.FR_VI]},
    'glass': WHITE_GLASS, 'decant': NO_DEC9('Frascati'), 'age': NO_AGE9('Frascati'),
    'food': {'text': 'Roman dishes: pasta with cheese and pepper, carbonara, veal with ham and sage, fried fish or fresh cheese. The advice is for Frascati Superiore.', 'src': [s7.FR_VI]},
    'foods': ['pasta', 'seafood', 'meat', 'cheese'],
    'try': [{'id': 'it-frascati-superiore', 'why': 'The fuller dry wine of the same hills'}, {'id': 'it-marino', 'why': 'A close neighbour, also from Malvasia'}, {'id': 'it-orvieto', 'why': 'A light white from the hills to the north'}],
    'producers': NO_TIERS8('Frascati'),
}
C['it-taurasi'] = {
    'checked': '2026-12-23',
    'wine': 'Taurasi', 'colour': 'Red only', 'grape': 'Aglianico',
    'say': NOSAY3('Taurasi', 'Taurasi', 'Taurasi'),
    'taste': {'text': 'Red and dark cherry, plum, spice, tar and chocolate.', 'src': [s7.TA_DC]},
    'style': {'text': 'Dry, full and lasting, and made to age. It is sold after three years at the earliest.', 'src': [s7.TA_SD, s7.TA_DH]},
    'grapes': {'text': 'At least 85% Aglianico. Other red grapes may join it.', 'src': [s7.TA_IW]},
    'levels': {'text': 'One name with the top Italian rank, DOCG. Riserva is aged for at least four years.', 'src': [s7.TA_SD, s7.TA_IW]},
    'area': {'text': 'Seventeen hill villages inland from Naples, 400 to 700 metres high.', 'src': [s7.TA_SD]},
    'temp': {'text': '16–18 °C, says a wine shop about one Riserva.', 'src': [s7.TA_BI]},
    'glass': RED_GLASS,
    'decant': {'text': 'A short time in a decanter helps, says a wine shop about one Riserva.', 'src': [s7.TA_BI]},
    'age': {'text': 'Good bottles can still be strong after 30 or 40 years, says Decanter.', 'src': [s7.TA_DH]},
    'food': {'text': 'Roast meat, braised game, aged cheese or mushrooms.', 'src': [s7.TA_BI]},
    'foods': ['meat', 'cheese', 'veg'],
    'try': [{'id': 'it-aglianico-del-vulture', 'why': 'The same grape on a volcano in Basilicata'}, {'id': 'it-aglianico-del-taburno', 'why': 'Aglianico from the next hills north'}, {'id': 'it-barolo', 'why': 'Another firm red for long ageing, from the north'}],
    'producers': NO_TIERS8('Taurasi'),
}
C['it-salice-salentino'] = {
    'checked': '2026-12-23',
    'wine': 'Salice Salentino', 'colour': 'Mostly red; also rosé and white', 'grape': 'Negroamaro',
    'say': NOSAY3('Salice Salentino', 'Salice_Salentino', 'Salice Salentino'),
    'taste': {'text': 'Cherry, plum, spice and Mediterranean herbs, says one producer.', 'src': [s7.SS_SM, s7.SS_SD]},
    'style': {'text': 'Full, warm and velvety red, dry or just off-dry. Rosé is fresh and fruity. There is a little sweet red too.', 'src': [s7.SS_SD]},
    'grapes': {'text': 'Red and rosé are at least 85% Negroamaro. Malvasia Nera has long been its partner.', 'src': [s7.SS_IW, s7.SS_SD]},
    'levels': {'text': 'One protected name. Red Superiore is aged for one year and Riserva for two.', 'src': [s7.SS_IW]},
    'area': {'text': 'Seven towns in the Salento, the heel of Italy, among vineyards and olive groves.', 'src': [s7.SS_SD]},
    'temp': {'text': 'Red at 16–18 °C, says one producer. A wine shop gives the same for a Riserva.', 'src': [s7.SS_SM, s7.SS_SU]},
    'glass': RED_GLASS, 'decant': NO_DEC9('Salice Salentino'),
    'age': {'text': 'A wine shop suggests about 6 years for one simple red and 9 or more for several Riservas.', 'src': [s7.SS_SN, s7.SS_SU]},
    'food': {'text': 'Salami, pasta with a meat sauce, red meat, game or mature cheese.', 'src': [s7.SS_SM, s7.SS_SN]},
    'foods': ['meat', 'pork', 'pasta', 'cheese'],
    'try': [{'id': 'it-copertino', 'why': 'Another Negroamaro red from close by'}, {'id': 'it-squinzano', 'why': 'Negroamaro from the next towns north'}, {'id': 'it-primitivo-di-manduria', 'why': 'The richer red of the Salento, from Primitivo'}],
    'producers': NO_TIERS8('Salice Salentino'),
}
C['it-cannonau-di-sardegna'] = {
    'checked': '2026-12-23',
    'wine': 'Cannonau di Sardegna', 'colour': 'Mostly red; also rosé', 'grape': 'Cannonau (Grenache)',
    'say': NOSAY3('Cannonau di Sardegna', 'Grenache', 'Grenache'),
    'taste': {'text': 'Red berries, cherry and plum, with flowers and white pepper.', 'src': [s7.CA_DC, s7.CA_SU]},
    'style': {'text': 'Warm and supple, with medium to full body, soft acidity and light tannins. A little is sweet or fortified.', 'src': [s7.CA_DC, s7.CA_SU, s7.CA_SD]},
    'grapes': {'text': 'At least 85% Cannonau. It is the same grape as Grenache.', 'src': [s7.CA_IW, s7.CA_DC]},
    'levels': {'text': 'One name for the whole island. Riserva is aged for two years. Classico comes from the hills of Nuoro and Ogliastra.', 'src': [s7.CA_SD, s7.CA_IW]},
    'area': {'text': 'All of Sardinia: mild winters, hot dry summers and a lot of wind.', 'src': [s7.CA_SD]},
    'temp': {'text': '16–18 °C, says a wine shop.', 'src': [s7.CA_SU]},
    'glass': RED_GLASS,
    'decant': {'text': 'Older wines gain from some air and a large glass, says a wine shop.', 'src': [s7.CA_SU]},
    'age': {'text': 'A wine shop suggests about 5 to 10 years for most of its bottles.', 'src': [s7.CA_SU]},
    'food': {'text': 'Grilled lamb, pasta with wild boar, sausage, mushrooms or Sardinian sheep’s cheese.', 'src': [s7.CA_SU]},
    'foods': ['meat', 'pork', 'pasta', 'cheese'],
    'try': [{'id': 'es-campo-de-borja', 'why': 'The same grape in Spain, where it is called Garnacha'}, {'id': 'fr-chateauneuf-du-pape', 'why': 'Grenache with other grapes, in the south of France'}, {'id': 'it-carignano-del-sulcis', 'why': 'Another warm red from Sardinia'}],
    'producers': NO_TIERS8('Cannonau di Sardegna'),
}

# Tier 3-3: Spain, from Somontano to La Mancha
import t3_spain as s8
_NOLIMIT = 'Crianza, Reserva and Gran Reserva on the label mean the wine was aged.'
C['es-somontano'] = {
    'checked': '2026-12-23',
    'wine': 'Somontano, white and red', 'colour': 'Red, white and rosé', 'grape': 'Cabernet Sauvignon, Merlot, Chardonnay',
    'say': NOSAY3('Somontano', 'Somontano', 'Somontano'),
    'taste': {'text': 'Whites: fruit and flowers. Reds: fresh and fruity; one producer finds blackcurrant, blackberry and violet. The local red grapes taste of ripe strawberry and red fruit.', 'src': [s8.SO_SD, s8.SO_EN, s8.SO_DC]},
    'style': {'text': 'Fresh wines in a modern style, with lively acidity. Some reds are made to age. There is a little sparkling and sweet wine too.', 'src': [s8.SO_SD, s8.SO_DC]},
    'grapes': {'text': 'Fifteen grapes are allowed. French ones came in the 19th century: Cabernet Sauvignon, Merlot and Chardonnay. Gewürztraminer was added in 1997. Moristel and Parraleta are the local reds.', 'src': [s8.SO_DC, s8.SO_HI]},
    'levels': {'text': f'One protected name with no steps inside it. {_NOLIMIT}', 'src': [s8.SO_SD]},
    'area': {'text': 'Foothills of the Pyrenees in Aragon, around the town of Barbastro. Vines grow at 350 to 1,000 metres.', 'src': [s8.SO_FW, s8.SO_SD]},
    'temp': {'text': 'Rosé at 8–10 °C and red at 14–16 °C, says one producer. Another serves its young red at 13–15 °C.', 'src': [s8.SO_ER, s8.SO_EN, s8.SO_VV]},
    'glass': MIX_GLASS9, 'decant': DEC('cabernet-sauvignon', 'merlot', 'chardonnay'),
    'age': {'text': 'One producer says its Cabernet and Merlot blend improves for 5 years.', 'src': [s8.SO_EN]},
    'food': {'text': 'Red with meat, cheese or fish in a rich sauce. Rosé with pasta or white meat. The ideas come from one producer.', 'src': [s8.SO_EN, s8.SO_ER]},
    'foods': ['meat', 'poultry', 'pasta', 'cheese', 'seafood'],
    'try': [{'id': 'es-navarra', 'why': 'Another northern area that grows French grapes beside Spanish ones'}, {'id': 'es-costers-del-segre', 'why': 'A mix of local and French grapes, just over the border in Catalonia'}, {'id': 'es-campo-de-borja', 'why': 'Warmer, riper Garnacha from the same region, Aragon'}],
    'producers': NO_TIERS8('Somontano'),
}
C['es-campo-de-borja'] = {
    'checked': '2026-12-23',
    'wine': 'Campo de Borja Garnacha', 'colour': 'Mostly red', 'grape': 'Garnacha',
    'say': NOSAY3('Campo de Borja', 'Campo_de_Borja_(DO)', 'Campo de Borja'),
    'taste': {'text': 'Ripe fruit and flowers. In one well-known wine a shop finds blackberry, plum, leather and vanilla.', 'src': [s8.CB_SD, s8.CB_BB]},
    'style': {'text': 'Smooth, fleshy and warm reds. Vineyards higher up the slope give finer, more elegant wine.', 'src': [s8.CB_SD, s8.CB_UK]},
    'grapes': {'text': 'Garnacha (Grenache) covers about half the land. The oldest plots date from 1890. Tempranillo, Syrah and Macabeo grow here too.', 'src': [s8.CB_DO, s8.CB_UK, s8.CB_SD]},
    'levels': {'text': f'One protected name with no steps inside it. {_NOLIMIT} The rule book asks for more than 90 days in oak for an oak-aged red.', 'src': [s8.CB_SD, s8.CB_UK]},
    'area': {'text': 'In Aragon, at the foot of the Moncayo mountain, at 350 to 700 metres. It is dry, and a strong wind called the cierzo blows.', 'src': [s8.CB_UK, s8.CB_SD]},
    'temp': {'text': '16–18 °C for one well-known red, says a wine shop.', 'src': [s8.CB_BB]},
    'glass': MIX_GLASS9, 'decant': DEC('grenache', names={'grenache': 'Garnacha'}),
    'age': {'text': 'Up to about 10 years for one well-known red, says a wine shop.', 'src': [s8.CB_BB]},
    'food': {'text': 'Locals pair it with roast lamb, or with chilindrón, a chicken and pepper stew. Wine sellers add grilled red meat, pork cheeks and cured sausage.', 'src': [s8.CB_DO, s8.CB_BO, s8.CB_BB]},
    'foods': ['meat', 'poultry', 'pork'],
    'try': [{'id': 'es-calatayud', 'why': 'More old Garnacha, from higher hills to the south'}, {'id': 'es-carinena', 'why': 'The neighbour, with Garnacha and Cariñena'}, {'id': 'es-priorat', 'why': 'Deeper, stronger Garnacha from slate hills'}],
    'producers': NO_TIERS8('Campo de Borja'),
}
C['es-jumilla'] = {
    'checked': '2026-12-23',
    'wine': 'Jumilla Monastrell', 'colour': 'Mostly red', 'grape': 'Monastrell',
    'say': SAY4('Jumilla', '/xuˈmiʎa/', 'hoo-MEEL-ya', 'Jumilla', 'Jumilla'),
    'taste': {'text': 'Ripe black fruit. Young wines can taste of cherry, strawberry, plum and spice.', 'src': [s8.JU_PE, s8.JU_LU]},
    'style': {'text': 'Full, rich reds, often with 14.5% alcohol. Newer wines are fresher and more precise. There are sweet reds too.', 'src': [s8.JU_DC, s8.JU_SD]},
    'grapes': {'text': 'Monastrell is the main grape. In France it is called Mourvèdre. Wines that name it on the label hold at least 85%.', 'src': [s8.JU_SD, s8.JU_UK, s8.JU_GR]},
    'levels': {'text': f'One protected name with no steps inside it. {_NOLIMIT} “Pie franco” means vines on their own roots, which are rare in Europe.', 'src': [s8.JU_SD, s8.JU_DC]},
    'area': {'text': 'Dry, high land in south-east Spain, at 320 to 900 metres. It lies partly in Murcia and partly in Albacete.', 'src': [s8.JU_UK, s8.JU_SD]},
    'temp': {'text': '14–16 °C, say one producer and a wine shop.', 'src': [s8.JU_BS, s8.JU_LU]},
    'glass': RED_GLASS, 'decant': NO_DEC9('Jumilla'), 'age': NO_AGE9('Jumilla'),
    'food': {'text': 'Red with lamb, game, roasts, stews or pasta. Sweet Monastrell with chocolate or blue cheese.', 'src': [s8.JU_LU, s8.JU_BS, s8.JU_DC]},
    'foods': ['meat', 'pasta', 'cheese'],
    'try': [{'id': 'es-yecla', 'why': 'The same grape next door'}, {'id': 'es-alicante', 'why': 'Monastrell from closer to the sea'}, {'id': 'fr-bandol', 'why': 'The most famous French red from this grape'}],
    'producers': NO_TIERS8('Jumilla'),
}
C['es-yecla'] = {
    'checked': '2026-12-23',
    'wine': 'Yecla Monastrell', 'colour': 'Mostly red', 'grape': 'Monastrell',
    'say': SAY4('Yecla', '/ˈɟʝekla/', 'YEH-kla', 'Yecla', 'Yecla'),
    'taste': {'text': 'Ripe fruit. Wine sellers find red cherry, plum, blueberry, spice, olive and cocoa.', 'src': [s8.YE_PE, s8.YE_CA, s8.YE_HE]},
    'style': {'text': 'Fleshy, warm and smooth reds.', 'src': [s8.YE_PE, s8.YE_SD]},
    'grapes': {'text': 'Monastrell is the main grape. In France it is called Mourvèdre. Other red and white grapes are allowed too.', 'src': [s8.YE_SD, s8.JU_GR]},
    'levels': {'text': 'One protected name with no steps inside it. Wines from Campo Arriba, the higher ground, are richer.', 'src': [s8.YE_SD, s8.YE_FW]},
    'area': {'text': 'One single town in the north of Murcia, on a high plain. Sources put the vines at 400 to 800 metres.', 'src': [s8.YE_SD, s8.YE_PE, s8.YE_FW]},
    'temp': {'text': '13–15 °C for a young red, says a wine shop.', 'src': [s8.YE_CA]},
    'glass': RED_GLASS, 'decant': NO_DEC9('Yecla'),
    'age': {'text': 'One importer sells its Monastrell as made for early drinking. No checked source gives years for aged wines.', 'src': [s8.YE_HE]},
    'food': {'text': 'Red meat, game or goat’s cheese, says a wine shop.', 'src': [s8.YE_CA]},
    'foods': ['meat', 'cheese'],
    'try': [{'id': 'es-jumilla', 'why': 'The bigger neighbour, with the same grape'}, {'id': 'es-bullas', 'why': 'Monastrell from the hills of Murcia'}, {'id': 'es-alicante', 'why': 'Monastrell from the next area to the east'}],
    'producers': NO_TIERS8('Yecla'),
}
C['es-bullas'] = {
    'checked': '2026-12-23',
    'wine': 'Bullas Monastrell', 'colour': 'Mostly red', 'grape': 'Monastrell',
    'say': NOSAY3('Bullas', 'Bullas_(DO)', 'Bullas'),
    'taste': {'text': 'Ripe fruit with a touch of spice. Wine shops find blackberry, plum, cherry and violet.', 'src': [s8.BU_SD, s8.BU_LA, s8.BU_FL]},
    'style': {'text': 'Broad, fleshy reds with deep colour and a long finish. Whites and rosés are lighter and fresh.', 'src': [s8.BU_SD]},
    'grapes': {'text': 'Monastrell covers 80% of the vineyard. In France it is called Mourvèdre.', 'src': [s8.BU_SD, s8.JU_GR]},
    'levels': {'text': f'One protected name with no steps inside it. {_NOLIMIT}', 'src': [s8.BU_SD]},
    'area': {'text': 'Inland hills of Murcia, in the south-east. The vines climb to over 800 metres, and the highest land, in the west, is seen as the best.', 'src': [s8.BU_SD, s8.BU_PE]},
    'temp': {'text': '16–18 °C, says a wine shop.', 'src': [s8.BU_LA]},
    'glass': RED_GLASS, 'decant': NO_DEC9('Bullas'),
    'age': {'text': 'One shop says to drink its young red within a year. No checked source gives years for aged wines.', 'src': [s8.BU_LA]},
    'food': {'text': 'Lamb chops, roast lamb or meat stews. Locals pair the wine with cured goat’s cheese.', 'src': [s8.BU_FL, s8.BU_LA, s8.BU_SP]},
    'foods': ['meat', 'cheese'],
    'try': [{'id': 'es-jumilla', 'why': 'Richer Monastrell from the best-known area'}, {'id': 'es-yecla', 'why': 'Smooth Monastrell from the north of Murcia'}, {'id': 'fr-bandol', 'why': 'The French classic from the same grape'}],
    'producers': NO_TIERS8('Bullas'),
}

C['es-utiel-requena'] = {
    'checked': '2026-12-23',
    'wine': 'Utiel-Requena Bobal', 'colour': 'Mostly red, with rosé and some white', 'grape': 'Bobal',
    'say': NOSAY3('Utiel-Requena', 'Utiel-Requena', 'Utiel-Requena'),
    'taste': {'text': 'Reds: red and black fruit. One winery adds cherry, mint and black pepper. Rosés: strawberry and raspberry.', 'src': [s8.UR_SD, s8.UR_RA]},
    'style': {'text': 'Reds with deep colour, full body and fresh acidity. The rosés are bright and lively.', 'src': [s8.UR_SD, s8.UR_DC]},
    'grapes': {'text': 'Bobal, the local red, covers about three quarters of the vineyard. Tardana is a local white.', 'src': [s8.UR_UK, s8.UR_SD]},
    'levels': {'text': 'Crianza reds are aged at least 2 years, Reserva 3 and Gran Reserva 5. Part of that time is in oak. “Superior” means at least 85% of the preferred grapes.', 'src': [s8.UR_UK]},
    'area': {'text': 'Inland from Valencia, on a high plain at 600 to 900 metres. The soils are chalky.', 'src': [s8.UR_DC, s8.UR_SD]},
    'temp': {'text': '16–18 °C for one Bobal, says a wine shop.', 'src': [s8.UR_BO]},
    'glass': MIX_GLASS9, 'decant': NO_DEC9('Utiel-Requena'),
    'age': {'text': 'Good Bobal is well suited to keeping, says Decanter. It gives no number of years.', 'src': [s8.UR_DC]},
    'food': {'text': 'Venison, spaghetti or tapas, says a wine shop. One wine sheet suggests rice with chicken, or barbecued ribs.', 'src': [s8.UR_BO, s8.UR_RA]},
    'foods': ['meat', 'pasta', 'poultry', 'pork'],
    'try': [{'id': 'es-manchuela', 'why': 'More Bobal, just across the river Cabriel'}, {'id': 'es-valencia', 'why': 'The wider area between here and the sea'}, {'id': 'es-alicante', 'why': 'A warmer neighbour, led by Monastrell'}],
    'producers': NO_TIERS8('Utiel-Requena'),
}
C['es-manchuela'] = {
    'checked': '2026-12-23',
    'wine': 'Manchuela Bobal', 'colour': 'Red, white and rosé', 'grape': 'Bobal, Macabeo',
    'say': NOSAY3('Manchuela', 'Manchuela_DO', 'Manchuela'),
    'taste': {'text': 'Reds: blackberry and other wild berries. Whites: apple. Rosés: raspberry.', 'src': [s8.MA_PE, s8.MA_SD]},
    'style': {'text': 'Reds with bright colour, good scent and fresh acidity. Whites are pale and fruity, and rosés are light.', 'src': [s8.MA_SD]},
    'grapes': {'text': 'Bobal is the most planted red and Macabeo the most planted white. Garnacha, Tempranillo and others are allowed.', 'src': [s8.MA_CW, s8.MA_SD]},
    'levels': {'text': f'One protected name with no steps inside it. {_NOLIMIT}', 'src': [s8.MA_SD]},
    'area': {'text': 'Between the rivers Júcar and Cabriel, east of La Mancha, at 600 to 1,000 metres. The soil is clay over limestone.', 'src': [s8.MA_SD, s8.MA_CW]},
    'temp': {'text': '15–17 °C for one well-known red, says a wine shop.', 'src': [s8.MA_FS]},
    'glass': MIX_GLASS9,
    'decant': {'text': '45 to 60 minutes for one well-known red, says a wine shop.', 'src': [s8.MA_FS]},
    'age': {'text': 'One well-known red can age, says a wine shop. It gives no number of years, and no other checked source does.', 'src': [s8.MA_FS]},
    'food': {'text': 'Grilled red meat, game, Iberian ham or sheep’s cheese, says a wine shop.', 'src': [s8.MA_FS]},
    'foods': ['meat', 'pork', 'cheese'],
    'try': [{'id': 'es-utiel-requena', 'why': 'The best-known home of Bobal, across the river'}, {'id': 'es-ribera-del-jucar', 'why': 'A small neighbour on the river Júcar'}, {'id': 'es-la-mancha', 'why': 'The vast plain it once belonged to'}],
    'producers': NO_TIERS8('Manchuela'),
}
C['es-almansa'] = {
    'checked': '2026-12-23',
    'wine': 'Almansa Garnacha Tintorera', 'colour': 'Mostly red', 'grape': 'Garnacha Tintorera, Monastrell',
    'say': SAY4('Almansa', '/alˈmansa/', 'al-MAN-sa', 'Almansa', 'Almansa'),
    'taste': {'text': 'Blackberry, black cherry, damson and liquorice, with some spice.', 'src': [s8.AL_AN, s8.AL_SP]},
    'style': {'text': 'Very dark reds with firm tannin and good acidity. Whites and rosés are light.', 'src': [s8.AL_SP, s8.AL_SD]},
    'grapes': {'text': 'Garnacha Tintorera leads. Its French name is Alicante Bouschet, and even its flesh is red. Monastrell is next. Verdejo is the main white.', 'src': [s8.AL_AN, s8.AL_SP, s8.AL_SD]},
    'levels': {'text': 'Crianza is aged for 18 months, Reserva for 24 and Gran Reserva for 36.', 'src': [s8.AL_SD]},
    'area': {'text': 'A high, dry plain in the east of Albacete province, at 700 to 1,000 metres. Winters are very cold and summers very hot.', 'src': [s8.AL_FW, s8.AL_SD]},
    'temp': {'text': '16–18 °C for one full red, and 14–16 °C for a younger one, say two wine shops.', 'src': [s8.AL_AY, s8.AL_LY]},
    'glass': RED_GLASS, 'decant': NO_DEC9('Almansa'),
    'age': {'text': 'A wine shop says to drink one young red over 2 to 3 years. No checked source gives years for aged wines.', 'src': [s8.AL_LY]},
    'food': {'text': 'Rice with game, stews, steak, lamb or aged cheese, says a wine shop.', 'src': [s8.AL_AY]},
    'foods': ['meat', 'cheese'],
    'try': [{'id': 'es-alicante', 'why': 'The next area towards the sea, led by Monastrell'}, {'id': 'es-jumilla', 'why': 'Rich Monastrell from just to the south'}, {'id': 'es-yecla', 'why': 'Another small neighbour, led by Monastrell'}],
    'producers': NO_TIERS8('Almansa'),
}
C['es-la-mancha'] = {
    'checked': '2026-12-23',
    'wine': 'La Mancha, white and red', 'colour': 'White, red and rosé', 'grape': 'Airén, Tempranillo (Cencibel)',
    'say': SAY4('La Mancha', '/la ˈmantʃa/', 'la MAN-cha', 'La_Mancha', 'La Mancha'),
    'taste': {'text': 'White Airén: melon, banana, pineapple and apple. Tempranillo: cherry, prune and liquorice.', 'src': [s8.LM_PE, s8.LM_AI, s8.LM_TR]},
    'style': {'text': 'Mostly light, fresh and fruity wines to drink young. Some reds are aged in oak and are softer and rounder.', 'src': [s8.LM_TR, s8.LM_SD]},
    'grapes': {'text': 'Airén is the great white of the plain. Tempranillo, called Cencibel here, is the main red. Many others are allowed.', 'src': [s8.LM_FW, s8.LM_SD]},
    'levels': {'text': f'One protected name with no steps inside it. {_NOLIMIT} “Joven” means young.', 'src': [s8.LM_SD]},
    'area': {'text': 'The largest wine area with its own denomination in Spain: about 155,000 to 165,000 hectares, depending on the source. It is a dry plain south of Madrid, about 700 metres high.', 'src': [s8.LM_FW, s8.LM_PE, s8.LM_WK]},
    'temp': {'text': 'Young white and rosé at 5–7 °C, and red at 10–12 °C, say the growers. That is cooler than most guides.', 'src': [s8.LM_TR]},
    'glass': MIX_GLASS9, 'decant': DEC('tempranillo'), 'age': AGE('tempranillo'),
    'food': {'text': 'White with seafood, white fish or fresh cheese. Red with meat or cheese.', 'src': [s8.LM_TR, s8.LM_AI]},
    'foods': ['seafood', 'meat', 'cheese', 'veg'],
    'try': [{'id': 'es-valdepenas', 'why': 'The next area to the south, with Tempranillo reds'}, {'id': 'es-manchuela', 'why': 'Fresher Bobal from higher land to the east'}, {'id': 'es-ucles', 'why': 'Tempranillo from a small area in the north of the plain'}],
    'producers': NO_TIERS8('La Mancha'),
}

# ---- Tier 3-5: Australia, New Zealand and South Africa ----
import t3_south as s9

C['au-adelaide-hills'] = {
    'checked': '2026-12-23',
    'wine': 'Adelaide Hills Sauvignon Blanc and Chardonnay', 'colour': 'White, red and sparkling', 'grape': 'Sauvignon Blanc, Chardonnay, Pinot Noir',
    'say': NOSAY3('Adelaide Hills', 'Adelaide_Hills', 'the Adelaide Hills'),
    'taste': {'text': 'Sauvignon Blanc: passionfruit, gooseberry, lemon and herbs. Chardonnay: nectarine, lemon and grapefruit. Pinot Noir: cherry and strawberry. Shiraz: dark cherry, pepper and spice.', 'src': [s9.AH_GD]},
    'style': {'text': 'Fresh, cool-climate wines from high vineyards. The whites are lively. There is fine sparkling wine too, with apple, citrus and brioche.', 'src': [s9.AH_GD]},
    'grapes': {'text': 'Sauvignon Blanc gives about 30% of the harvest, Chardonnay 25%, Pinot Noir 20%, Pinot Gris 9% and Shiraz 5%.', 'src': [s9.AH_GD]},
    'levels': AUGI3('One official wine area. Lenswood and Piccadilly Valley are smaller parts of it.'),
    'area': {'text': 'Hills less than half an hour east of Adelaide, in South Australia. Height makes them much cooler than the plains.', 'src': [s9.AH_GD, s9.AH_WA]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': DEC('sauvignon-blanc', 'chardonnay', 'pinot-noir'),
    'age': {'text': 'Drink Sauvignon Blanc young. Good Chardonnay can age. The checked sources give no number of years.', 'src': [s9.AH_GD]},
    'food': {'text': 'Advice from two wine shops for one wine, Shaw + Smith Sauvignon Blanc: oysters, grilled prawns, other fresh seafood, a tart of goat’s cheese and asparagus, or Vietnamese rice-paper rolls.', 'src': [s9.AH_CE, s9.AH_QW]},
    'foods': ['seafood', 'cheese', 'veg'],
    'try': [{'id': 'nz-marlborough', 'why': 'Sharper, more scented Sauvignon Blanc'}, {'id': 'au-yarra-valley', 'why': 'Chardonnay and Pinot Noir from another cool corner of Australia'}, {'id': 'au-eden-valley', 'why': 'Riesling and Shiraz from the hills to the north'}],
    'producers': NO_TIERS8('Adelaide Hills'),
}
C['au-eden-valley'] = {
    'checked': '2026-12-23',
    'wine': 'Eden Valley Riesling and Shiraz', 'colour': 'White and red', 'grape': 'Riesling, Shiraz, Cabernet Sauvignon',
    'say': NOSAY3('Eden Valley', 'Eden_Valley,_South_Australia', 'Eden Valley'),
    'taste': {'text': 'Riesling: lime and flowers, then toast and marmalade with age. Shiraz: plum, blackberry and liquorice. Cabernet Sauvignon: blackcurrant.', 'src': [s9.EV_WA, s9.EV_JE]},
    'style': {'text': 'Riesling here is bone dry and flowery. Shiraz has a long life. Hill of Grace, a single-vineyard Shiraz from the Henschke family, has been bottled since 1958.', 'src': [s9.EV_JE, s9.EV_WA, s9.EV_WC]},
    'grapes': {'text': 'Riesling and Shiraz lead. Cabernet Sauvignon and Chardonnay follow. In 1973 Mountadam planted the first commercial Chardonnay vineyard in South Australia here.', 'src': [s9.EV_WA]},
    'levels': AUGI3('One official wine area. High Eden, inside it, is registered too.'),
    'area': {'text': 'High hills beside Barossa Valley in South Australia. It is cooler here than on the floor of the Barossa.', 'src': [s9.EV_WA, s9.EV_WC]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': DEC('riesling', 'syrah', 'cabernet-sauvignon', names=_SH),
    'age': {'text': 'The best Riesling keeps for ten years or more. Shiraz has a long life too, but the checked sources give no number of years for it.', 'src': [s9.EV_WA]},
    'food': {'text': 'Young Riesling with oysters or sashimi. Riesling also goes with spicy Sichuan food. Shiraz with roast beef, ox cheek or hard, salty cheese. This advice comes from Decanter and a wine merchant.', 'src': [s9.EV_DC, s9.EV_JE]},
    'foods': ['seafood', 'meat', 'cheese'],
    'try': [{'id': 'au-clare-valley', 'why': 'The other great home of dry Australian Riesling'}, {'id': 'au-barossa-valley', 'why': 'Bigger, warmer Shiraz from next door'}, {'id': 'de-mosel', 'why': 'Riesling from its German home'}],
    'producers': NO_TIERS8('Eden Valley'),
}
C['au-mornington-peninsula'] = {
    'checked': '2026-12-23',
    'wine': 'Mornington Peninsula Pinot Noir and Chardonnay', 'colour': 'Red and white', 'grape': 'Pinot Noir, Chardonnay, Pinot Gris',
    'say': NOSAY3('Mornington Peninsula', 'Mornington_Peninsula_wine_region', 'the Mornington Peninsula wine region'),
    'taste': {'text': 'Pinot Noir: cherry and strawberry, with lively acidity. Chardonnay: melon, white peach and citrus. Pinot Gris: citrus, apple and pear.', 'src': [s9.MP_AW]},
    'style': {'text': 'Fresh, fine wines shaped by the sea. Chardonnay is soft. Wines from the high, cool side of the hill differ from those of the lower, warmer north.', 'src': [s9.MP_AW, s9.MP_DC, s9.MP_WC]},
    'grapes': {'text': 'Pinot Noir covers 49% of the vineyards, Chardonnay 27%, Pinot Gris 13%, Shiraz 4% and Sauvignon Blanc 2%.', 'src': [s9.MP_GD]},
    'levels': AUGI3('One official wine area. Red Hill and Main Ridge are well-known places in it, not legal names for wine.'),
    'area': {'text': 'A strip of land by the sea, about an hour south of Melbourne in Victoria. There are about 200 vineyards and about 50 wineries with a tasting room.', 'src': [s9.MP_WA, s9.MP_WC]},
    'temp': {'text': 'Pinot Noir at 14 to 16 °C, says one producer, Montalto. The checked sources give no figure for the whites.', 'src': [s9.MP_MO]},
    'glass': MIX_GLASS9, 'decant': DEC('pinot-noir', 'chardonnay'),
    'age': {'text': 'Some Chardonnays age for ten years or more. One producer, Montalto, gives its single-vineyard Pinot Noir 5 to 10 years or longer.', 'src': [s9.MP_AW, s9.MP_MO]},
    'food': {'text': 'One producer, Montalto, serves its Pinot Noir with duck, roast chicken, game birds, mushrooms, truffle risotto, or grilled salmon and tuna.', 'src': [s9.MP_MO]},
    'foods': ['poultry', 'seafood', 'veg'],
    'try': [{'id': 'au-yarra-valley', 'why': 'Pinot Noir and Chardonnay from the other side of Melbourne'}, {'id': 'au-tasmania', 'why': 'Cooler still, and famous for sparkling wine'}, {'id': 'fr-bourgogne', 'why': 'The classic home of the same two grapes'}],
    'producers': NO_TIERS8('Mornington Peninsula'),
}
C['nz-wairarapa'] = {
    'checked': '2026-12-23',
    'wine': 'Wairarapa Pinot Noir', 'colour': 'Red and white', 'grape': 'Pinot Noir, Sauvignon Blanc, Chardonnay',
    'say': SAY4('Wairarapa', '/ˌwaɪrəˈræpə/; [ˈwaiɾaɾapa] in Māori', 'wy-ruh-RAP-uh', 'Wairarapa', 'Wairarapa'),
    'taste': {'text': 'Pinot Noir: scented, savoury, earthy and spicy. Sauvignon Blanc: herbs and tropical fruit, with a mineral side. Chardonnay: citrus, with a savoury touch.', 'src': [s3.WAP, s3.WAW]},
    'style': {'text': 'Savoury Pinot Noir with a firm, tight frame, made to be kept. The region makes only about 1% of New Zealand’s wine.', 'src': [s3.WAW, s9.WA_DC]},
    'grapes': {'text': 'Pinot Noir covers 517 of 1,105 ha, about half. Sauvignon Blanc follows with 416 ha, then Chardonnay (63 ha) and Pinot Gris (48 ha).', 'src': [NZT10, s9.WA_DC]},
    'levels': {'text': 'A registered wine area. Martinborough and Gladstone, inside it, are registered too. The name says where the grapes grew, not how good the wine is.', 'src': [s3.IPNZ]},
    'area': {'text': 'The south-east of the North Island, not far from Wellington. The name means “glistening waters” in Māori. Its best-known wine village is Martinborough.', 'src': [s3.WAP, s3.WAW]},
    'temp': {'text': 'About 15 °C for New Zealand Pinot Noir.', 'src': [NZP10]},
    'glass': {'text': 'A large, round glass, which collects the scent of Pinot Noir.', 'src': [NZP10]},
    'decant': DEC('pinot-noir', 'sauvignon-blanc', 'chardonnay'),
    'age': {'text': 'New Zealand Pinot Noir is best after 2 to 5 years. The growers of the Wairarapa say that theirs is suited to keeping, but give no number of years.', 'src': [NZP10, s3.WAW]},
    'food': {'text': 'Pinot Noir with salmon, chicken, duck, quail or turkey; also with pork, veal, lamb or venison. This is a guide for all of New Zealand.', 'src': [NZP10]},
    'foods': ['seafood', 'poultry', 'pork', 'meat'],
    'try': [{'id': 'nz-martinborough', 'why': 'The famous village inside the Wairarapa'}, {'id': 'nz-central-otago', 'why': 'Fruitier Pinot Noir from the far south'}, {'id': 'au-mornington-peninsula', 'why': 'Pinot Noir by the sea, in Australia'}],
    'producers': NO_TIERS8('Wairarapa'),
}
C['nz-gimblett-gravels'] = {
    'checked': '2026-12-23',
    'wine': 'Gimblett Gravels red blends and Syrah', 'colour': 'Red and white', 'grape': 'Merlot, Syrah, Cabernet Sauvignon',
    'say': [{'text': 'Gimblett Gravels', 'na': 'No checked source gives a pronunciation.', 'src': [s9.GG_WK]}],
    'taste': {'text': 'Syrah: black pepper, violets and dark berries. Merlot: plum and dark cherry. Cabernet Sauvignon: blackcurrant and cigar box.', 'src': [s9.GG_SE, s9.GG_CR]},
    'style': {'text': 'Known above all for red wine. Merlot and Cabernet Sauvignon are blended, as in Bordeaux. Syrah is dark and peppery.', 'src': [s9.GG_DC, s9.GG_SE]},
    'grapes': {'text': 'Red grapes fill 90% of the vineyards: Merlot 35%, Syrah 20%, Cabernet Sauvignon 15%, Malbec 7% and Cabernet Franc 4%. The whites are mostly Chardonnay.', 'src': [s9.GG_DC]},
    'levels': {'text': 'A trademark of the growers, not a registered wine name. Their rule: at least 95% of the grapes must come from the area. The legal name around it is Hawke’s Bay.', 'src': [s9.GG_DC, s9.GG_WK]},
    'area': {'text': 'A warm, stony plain near Hastings, in Hawke’s Bay. A river ran here until a flood moved it in 1867. It left deep gravel, 800 hectares of it.', 'src': [s9.GG_DC, s9.GG_MAP]},
    'temp': {'text': 'New Zealand guide: about 15 °C for Syrah, 17 °C for Merlot and Cabernet blends.', 'src': [NZT10]},
    'glass': MIX_GLASS9, 'decant': DEC('syrah', 'merlot', 'cabernet-sauvignon'),
    'age': {'text': 'One producer, Craggy Range, gives its Syrah 7 to 12 years and its top Syrah, Le Sol, 10 to 15 years. A wine guide says that good Merlot from here keeps for ten years or more.', 'src': [s9.GG_CR, s9.GG_LS, s9.GG_SE]},
    'food': {'text': 'Syrah with lamb, venison or braised beef. The blends with roast lamb, slow-cooked ribs, duck breast, mushrooms or hard cheese. The advice comes from one producer and a wine guide.', 'src': [s9.GG_CR, s9.GG_LS, s9.GG_SE]},
    'foods': ['meat', 'poultry', 'cheese', 'veg'],
    'try': [{'id': 'nz-hawke-s-bay', 'why': 'The wider region, with fine Chardonnay too'}, {'id': 'fr-crozes-hermitage', 'why': 'Syrah from its French home'}, {'id': 'fr-medoc', 'why': 'The model for the Cabernet and Merlot blends, also on gravel'}],
    'producers': NO_TIERS8('Gimblett Gravels'),
}
C['za-robertson'] = {
    'checked': '2026-12-23',
    'wine': 'Robertson Chardonnay and sparkling wine', 'colour': 'White, sparkling, red and sweet', 'grape': 'Chardonnay, Sauvignon Blanc, Shiraz',
    'say': NOSAY3('Robertson', 'Robertson,_Western_Cape', 'Robertson'),
    'taste': {'text': 'Chardonnay without oak: citrus and green apple, with a chalky touch. Sparkling wine: apple, lemon curd and brioche.', 'src': [s9.RB_SE]},
    'style': {'text': 'Known for Chardonnay grown on lime-rich soil, and for sparkling wine made like Champagne, called Cap Classique here. There are full reds too, and sweet fortified wines, the old speciality of the area.', 'src': [s3.WOW, s9.RB_SE]},
    'grapes': {'text': 'Chardonnay leads the way. Sauvignon Blanc came later. Shiraz and Cabernet Sauvignon make good reds. Muscadel, a Muscat grape, gives the sweet wines.', 'src': [s3.WOW, s9.RB_SE]},
    'levels': {'text': 'An official wine district, with 14 smaller wards inside it. The name says where the grapes grew, not how good the wine is.', 'src': [s3.WOW]},
    'area': {'text': 'A warm, dry valley along the Breede River, about 160 km east of Cape Town. It is called the “valley of vines and roses”.', 'src': [s3.WOW, s9.RB_SE]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': DEC('chardonnay', 'sauvignon-blanc', 'syrah', names=_SH), 'age': AGE('chardonnay', 'sauvignon-blanc', 'syrah', names=_SH),
    'food': {'text': 'Chardonnay with grilled fish, roast chicken, or chicken in a coconut sauce. Cabernet Sauvignon with lamb chops. Sweet Muscadel with dark chocolate or dried figs. The advice comes from a wine guide and a shop.', 'src': [s9.RB_SE, s9.RB_WW]},
    'foods': ['seafood', 'poultry', 'meat'],
    'try': [{'id': 'za-elgin', 'why': 'Chardonnay from a much cooler place'}, {'id': 'za-stellenbosch', 'why': 'South Africa’s famous home of Cabernet Sauvignon'}, {'id': 'fr-chablis', 'why': 'Chardonnay on limestone in cool northern France'}],
    'producers': NO_TIERS8('Robertson'),
}
C['za-elgin'] = {
    'checked': '2026-12-23',
    'wine': 'Elgin Sauvignon Blanc, Chardonnay and Pinot Noir', 'colour': 'White and red', 'grape': 'Sauvignon Blanc, Chardonnay, Pinot Noir',
    'say': NOSAY3('Elgin', 'Elgin,_Western_Cape', 'Elgin'),
    'taste': {'text': 'Sauvignon Blanc: lime, blackcurrant and herbs. Chardonnay: pear, white peach and citrus.', 'src': [s9.EL_DC]},
    'style': {'text': 'Fresh wines from a cool, high valley. Riesling and Shiraz do well here too.', 'src': [s3.WOW, s9.EL_DC]},
    'grapes': {'text': 'Sauvignon Blanc fills 37% of the vineyards, Chardonnay 15%, Pinot Noir 14.5% and Shiraz 8%.', 'src': [s9.EL_DC]},
    'levels': {'text': 'An official wine district since 2011. The name says where the grapes grew, not how good the wine is.', 'src': [s3.WOW, s9.EL_DC]},
    'area': {'text': 'A high valley ringed by mountains, about an hour east of Cape Town. It is apple country, and one of the coolest wine areas of South Africa.', 'src': [s3.WOW, s9.EL_WK, s9.EL_WE]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': DEC('sauvignon-blanc', 'chardonnay', 'pinot-noir'), 'age': AGE('sauvignon-blanc', 'chardonnay', 'pinot-noir'),
    'food': {'text': 'One producer, Paul Clüver, serves its Riesling with a salad of gorgonzola and sweet potato, prawns with paprika, or roast pork chops.', 'src': [s9.EL_PC]},
    'foods': ['seafood', 'pork', 'cheese'],
    'try': [{'id': 'za-walker-bay', 'why': 'Pinot Noir and Chardonnay closer to the sea'}, {'id': 'za-constantia', 'why': 'Cool Sauvignon Blanc on the edge of Cape Town'}, {'id': 'au-adelaide-hills', 'why': 'The same three grapes from cool hills in Australia'}],
    'producers': NO_TIERS8('Elgin'),
}
C['za-walker-bay'] = {
    'checked': '2026-12-23',
    'wine': 'Walker Bay Pinot Noir and Chardonnay', 'colour': 'Red and white', 'grape': 'Pinot Noir, Chardonnay, Sauvignon Blanc',
    'say': NOSAY3('Walker Bay', 'Walker_Bay', 'Walker Bay'),
    'taste': {'text': 'Pinot Noir: red cherry, raspberry and a savoury, earthy note. Chardonnay: citrus, green apple and stone fruit.', 'src': [s9.WB_SE]},
    'style': {'text': 'Fresh wines shaped by the wind from the ocean. The best-known Pinot Noir and Chardonnay come from the Hemel-en-Aarde valley.', 'src': [s3.WOW, s9.WB_SE]},
    'grapes': {'text': 'Pinot Noir and Chardonnay made the name. Sauvignon Blanc, Merlot, Shiraz and Pinotage grow well too. Bot River is known for Chenin Blanc.', 'src': [s3.WOW, s9.SC_DC]},
    'levels': {'text': 'An official wine district, with seven smaller wards inside it. Three of them carry the name Hemel-en-Aarde. The name says where the grapes grew, not how good the wine is.', 'src': [s3.WOW, s9.WB_FA]},
    'area': {'text': 'The coast and hills around the town of Hermanus, about 100 km south-east of Cape Town.', 'src': [s3.WOW, s9.WB_SE]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': DEC('pinot-noir', 'chardonnay', 'sauvignon-blanc'), 'age': AGE('pinot-noir', 'chardonnay', 'sauvignon-blanc'),
    'food': {'text': 'Chardonnay with salmon or kingklip, a local fish. Pinot Noir with duck or mushroom risotto. Sauvignon Blanc with oysters. Reds from Bot River with lamb. The advice comes from a wine guide.', 'src': [s9.WB_SE]},
    'foods': ['seafood', 'poultry', 'veg', 'meat'],
    'try': [{'id': 'za-hemel-en-aarde-valley', 'why': 'The famous valley inside Walker Bay'}, {'id': 'za-elgin', 'why': 'The cool, high neighbour'}, {'id': 'nz-martinborough', 'why': 'Savoury Pinot Noir from New Zealand'}],
    'producers': NO_TIERS8('Walker Bay'),
}
C['za-hemel-en-aarde-valley'] = {
    'checked': '2026-12-23',
    'wine': 'Hemel-en-Aarde Pinot Noir and Chardonnay', 'colour': 'Red and white', 'grape': 'Pinot Noir, Chardonnay, Sauvignon Blanc',
    'say': [{'text': 'Hemel-en-Aarde', 'na': 'No checked source gives a pronunciation.', 'src': [s9.HE_WA]}],
    'taste': {'text': 'Chardonnay: stone fruit, with a dry, stony finish. One Pinot Noir, Galpin Peak from Bouchard Finlayson: red cherry, raspberry, dried oregano and cardamom.', 'src': [s9.HE_DC, s9.HE_BF]},
    'style': {'text': 'Known for the two grapes of Burgundy, Pinot Noir and Chardonnay. Pinot Noir from this lowest part of the valley is broader and spicier than from the parts above.', 'src': [s9.HE_BB, s9.HE_DC]},
    'grapes': {'text': 'The three Hemel-en-Aarde wards together have 388 ha of vines: 124 ha of Pinot Noir, 116 ha of Chardonnay and 62 ha of Sauvignon Blanc.', 'src': [s9.HE_WS]},
    'levels': {'text': 'An official ward, a small area inside the Walker Bay district. Upper Hemel-en-Aarde Valley and Hemel-en-Aarde Ridge are wards of their own. The name says where the grapes grew, not how good the wine is.', 'src': [s3.WOW, s9.HE_DC]},
    'area': {'text': 'A valley behind the seaside town of Hermanus, about 2 km from the ocean. Cool breezes blow in. The Afrikaans name means “heaven and earth”.', 'src': [s9.HE_DC, s9.HE_WA, s9.HE_WS]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': DEC('pinot-noir', 'chardonnay', 'sauvignon-blanc'),
    'age': {'text': 'One producer, Bouchard Finlayson, says that its 2023 Galpin Peak Pinot Noir will be at its best from 2027 until at least 2031.', 'src': [s9.HE_BF]},
    'food': {'text': 'One producer, Bouchard Finlayson, serves its Pinot Noir with a gratin of potato and Emmental cheese, smoked duck breast or seared tuna.', 'src': [s9.HE_BF]},
    'foods': ['poultry', 'seafood', 'cheese'],
    'try': [{'id': 'za-walker-bay', 'why': 'The wider district around it'}, {'id': 'fr-bourgogne', 'why': 'The classic home of the same two grapes'}, {'id': 'au-mornington-peninsula', 'why': 'Pinot Noir by the sea, in Australia'}],
    'producers': NO_TIERS8('Hemel-en-Aarde Valley'),
}
MA_IW, MA_IT = s7.DOCG('marino-doc', 'Marino DOC'), s7.S('https://www.italia.it/en/lazio/marino/marino', 'Marino', 'Italia.it (Italian national tourism site)', 'secondary')
MA_GO = s7.S('https://italiancompaniesforlargescaledistribution.digital.ice.it/prodotto/nuovo-prodotto-27545', 'Marino DOC Superiore, Gotto d’Oro', 'Gotto d’Oro (producer), on the site of the Italian Trade Agency (ICE)', 'secondary')
MA_WS = s7.S('https://www.winewithseth.com/winewiki/marino-doc/', 'Marino DOC', 'Wine with Seth (wine guide)', 'secondary')
C['it-marino'] = {
    'checked': '2026-12-23',
    'wine': 'Marino', 'colour': 'White only', 'grape': 'Malvasia Bianca di Candia',
    'say': [{'text': 'Marino', 'easy': 'mah-REE-no', 'src': [MA_WS]}],
    'taste': {'text': 'Fresh fruit, broom and jasmine, with a slightly bitter finish. This describes one producer’s Superiore.', 'src': [MA_GO]},
    'style': {'text': 'Fresh and savoury. It can be dry, medium-dry or sweet, and a little is sparkling.', 'src': [MA_WS, MA_IW]},
    'grapes': {'text': 'At least half is Malvasia Bianca di Candia. Other local white grapes make up the rest. A bottle that names another grape, such as Bellone, holds at least 85% of it.', 'src': [MA_IW]},
    'levels': {'text': 'One name with the Italian rank DOC. Classico comes from the historic core. Superiore has more alcohol, at least 12%.', 'src': [MA_IW]},
    'area': {'text': 'The west side of the Alban Hills, old volcanoes just south of Rome.', 'src': [s7.WK('Marino_DOC', 'Marino DOC'), MA_IT]},
    'temp': {'text': 'About 10 °C, says one producer about its Superiore.', 'src': [MA_GO]},
    'glass': WHITE_GLASS, 'decant': NO_DEC9('Marino'), 'age': NO_AGE9('Marino'),
    'food': {'text': 'Thin slices of raw seafood, says one producer. A wine guide adds grilled sea bass, pasta with clams, fried artichokes and sheep’s cheese.', 'src': [MA_GO, MA_WS]},
    'foods': ['seafood', 'pasta', 'veg', 'cheese'],
    'try': [{'id': 'it-frascati', 'why': 'The close neighbour, also from Malvasia'}, {'id': 'it-orvieto', 'why': 'A light white from the hills to the north'}, {'id': 'it-est-est-est-di-montefiascone', 'why': 'Another white from volcanic hills in Lazio'}],
    'producers': NO_TIERS8('Marino'),
}
# (end of Tier 3-5)

# Tier 2-1: sourced and general-guide fills for the rows that were empty
import t2_gaps
t2_gaps.apply(C)

# Tier 4-1: Loire, Beaujolais and the northern Rhône
import t4_france as t4f
CRU_LEVELS = lambda src: {'text': 'One of the ten crus, the named top areas of Beaujolais. There are no ranks inside it, though a label may name a single vineyard.', 'src': src}
CRU_GRAPES = lambda src: {'text': 'Gamay. A few white vines (Aligoté, Chardonnay, Melon) may stand among it, up to 15% of a plot.', 'src': src}
C['fr-savennieres'] = {
    'checked': '2026-12-23',
    'wine': 'Savennières', 'colour': 'White only', 'grape': 'Chenin Blanc',
    'say': SAY4('Savennières', '/savənjɛʁ/', 'sah-vuh-NYAIR', 'Savennières', 'Savennières'),
    'taste': {'text': 'Pear, peach, quince, acacia flower, toasted almond and honey, with a hint of bitterness at the end.', 'src': [t4f.SA_CC]},
    'style': {'text': 'Mostly dry, full and fresh. A little is made half-dry or sweet.', 'src': [t4f.SA_CC]},
    'grapes': {'text': 'Only Chenin Blanc.', 'src': [t4f.SA_CC]},
    'levels': {'text': 'One protected name, with no ranks. Its two most famous hills, Roche aux Moines and Coulée de Serrant, have protected names of their own.', 'src': [t4f.SA_CC, t4f.SA_DP]},
    'area': {'text': 'Three villages on the right bank of the Loire, about 15 km from Angers. Steep schist slopes face south over the river.', 'src': [t4f.SA_CC]},
    'temp': {'text': 'A general Loire guide: 6–8 °C for dry whites, 8–12 °C for those with some sugar.', 'src': [t4f.LO_SV]},
    'glass': WHITE_GLASS,
    'decant': {'text': 'Often worth it. Decanter says the wine can need hours of air, and the Loire growers’ body decants powerful whites an hour or two ahead.', 'src': [t4f.SA_DC, t4f.LO_SV]},
    'age': {'text': 'Best after several years in bottle, says the Loire growers’ body. Decanter says it can age for 10 years or more.', 'src': [t4f.SA_VL, t4f.SA_DC]},
    'food': {'text': 'Fish, veal, pork, artichokes or Comté cheese.', 'src': [t4f.SA_VL]},
    'foods': ['seafood', 'poultry', 'cheese'],
    'try': [{'id': 'fr-savennieres-roche-aux-moines', 'why': 'The most famous slope next door, with a name of its own'}, {'id': 'fr-vouvray', 'why': 'The same grape further up the Loire, from dry to sweet'}, {'id': 'fr-coteaux-du-layon', 'why': 'Sweet Chenin Blanc from across the river'}],
    'producers': NO_TIERS8('Savennières'),
}
C['fr-bourgueil'] = {
    'checked': '2026-12-23',
    'wine': 'Bourgueil', 'colour': 'Red (about 95%), with a little rosé', 'grape': 'Cabernet Franc',
    'say': SAY4('Bourgueil', '/buʁɡœj/', 'boor-GUH-ee', 'Bourgueil', 'Bourgueil'),
    'taste': {'text': 'Red and black fruit, then cocoa, light smoke and spice with age. Rosés: small red fruit, sometimes citrus or pepper.', 'src': [t4f.BO_CC]},
    'style': {'text': 'Elegant dry reds. Wines from gravel are light and ready early. Wines from the chalk slopes are fuller and keep longer.', 'src': [t4f.BO_CC, t4f.BO_VT]},
    'grapes': {'text': 'Cabernet Franc, locally called “Breton”. The rules allow up to 10% Cabernet Sauvignon.', 'src': [t4f.BO_CC]},
    'levels': {'text': 'One protected name, with no ranks.', 'src': [t4f.BO_CC]},
    'area': {'text': 'Eight villages north of the Loire, at the western end of Touraine. Vines grow on a south-facing slope and on old river terraces.', 'src': [t4f.BO_CC]},
    'temp': {'text': 'Young reds at 14–16 °C, firmer ones around 16 °C, says a wine shop. For rosé, a general Loire guide: 6–8 °C.', 'src': [t4f.BO_VT, t4f.LO_SV]},
    'glass': RED_GLASS,
    'decant': {'text': 'Reds from the chalk slopes usually gain from a carafe. Those from gravel may not, says a wine shop.', 'src': [t4f.BO_VT]},
    'age': {'text': 'Reds from gravel 2 to 5 years, from chalk 5 to 10 years or more, says a wine shop.', 'src': [t4f.BO_VT]},
    'food': {'text': 'Lighter reds with cold meats, white meat or mushroom risotto. Fuller ones with lamb, beef or stews. Also goat cheese such as Sainte-Maure.', 'src': [t4f.BO_VT]},
    'foods': ['meat', 'poultry', 'veg', 'cheese'],
    'try': [{'id': 'fr-saint-nicolas-de-bourgueil', 'why': 'The next village, with the same grape'}, {'id': 'fr-chinon', 'why': 'Cabernet Franc from the other side of the Loire'}, {'id': 'fr-saumur-champigny', 'why': 'Supple Cabernet Franc from chalk, just down the river'}],
    'producers': NO_TIERS8('Bourgueil'),
}
C['fr-saumur-champigny'] = {
    'checked': '2026-12-23',
    'wine': 'Saumur-Champigny', 'colour': 'Red only', 'grape': 'Cabernet Franc',
    'say': [{'text': 'Saumur', 'ipa': '/somyʁ/', 'easy': 'soh-MEWR', 'src': [WP6('Saumur_(wine)', 'Saumur (wine)')]}, {'text': 'Champigny', 'na': 'No checked source gives a pronunciation of the second part of the name.', 'src': [t4f.SC_WK]}],
    'taste': {'text': 'Red fruit or violet.', 'src': [t4f.SC_CC]},
    'style': {'text': 'Dry, fresh, round and supple. Good young, and after a few years too.', 'src': [t4f.SC_CC]},
    'grapes': {'text': 'Cabernet Franc, with at most 15% Cabernet Sauvignon and Pineau d’Aunis together.', 'src': [t4f.SC_CC]},
    'levels': {'text': 'One protected name, with no ranks.', 'src': [t4f.SC_CC]},
    'area': {'text': 'Eight villages on the south bank of the Loire, by the town of Saumur. The vines stand on soft white chalk, full of old quarries and cellars.', 'src': [t4f.SC_CC]},
    'temp': {'text': '13–15 °C when young, 16–18 °C for wines made to keep, says a wine shop.', 'src': [t4f.SC_VT]},
    'glass': RED_GLASS, 'decant': DEC('cabernet-franc'),
    'age': {'text': '5 to 20 years, says a wine shop.', 'src': [t4f.SC_VT]},
    'food': {'text': 'Cold meats, white or red meat, river fish or goat cheese.', 'src': [t4f.SC_VT]},
    'foods': ['meat', 'poultry', 'seafood', 'cheese'],
    'try': [{'id': 'fr-chinon', 'why': 'Red Cabernet Franc from just up the river'}, {'id': 'fr-bourgueil', 'why': 'The same grape on gravel and chalk, north of the Loire'}, {'id': 'fr-anjou-villages', 'why': 'A firmer red from the Cabernet grapes, to the west'}],
    'producers': NO_TIERS8('Saumur-Champigny'),
}
C['fr-fleurie'] = {
    'checked': '2026-12-23',
    'wine': 'Fleurie', 'colour': 'Red only', 'grape': 'Gamay',
    'say': SAY4('Fleurie', '/fløʁi/', 'fluh-REE', 'Fleurie', 'Fleurie'),
    'taste': {'text': 'Flowers and red fruit, with spice as it ages.', 'src': [t4f.FL_CC]},
    'style': {'text': 'Dry, light and scented, with fine tannins and mild acidity.', 'src': [t4f.FL_CC]},
    'grapes': CRU_GRAPES([t4f.FL_CC]), 'levels': CRU_LEVELS([t4f.FL_CC, t4f.FL_BJ]),
    'area': {'text': 'One village in the north of Beaujolais. Steep hills of pink granite, almost covered with vines.', 'src': [t4f.FL_CC]},
    'temp': {'text': '13–15 °C, says the Beaujolais growers’ body.', 'src': [t4f.FL_BJ]},
    'glass': RED_GLASS, 'decant': DEC('gamay'),
    'age': {'text': 'Best at 2 to 5 years, and it can keep for about 7, says one producer.', 'src': [t4f.FL_DR]},
    'food': {'text': 'Roast pork with apples and chestnuts, spiced salmon, sausage, or red or white meat.', 'src': [t4f.FL_BJ]},
    'foods': ['meat', 'poultry', 'seafood'],
    'try': [{'id': 'fr-morgon', 'why': 'The next village south: fuller Gamay that keeps longer'}, {'id': 'fr-moulin-a-vent', 'why': 'The next cru north, the firmest of the three'}, {'id': 'fr-chiroubles', 'why': 'Light Gamay from the hills just above'}],
    'producers': NO_TIERS8('Fleurie'),
}
C['fr-morgon'] = {
    'checked': '2026-12-23',
    'wine': 'Morgon', 'colour': 'Red only', 'grape': 'Gamay',
    'say': NOSAY3('Morgon', 'Beaujolais', 'Beaujolais'),
    'taste': {'text': 'Raspberry, sour cherry, violet and kirsch.', 'src': [t4f.MG_CC, t4f.MG_BJ]},
    'style': {'text': 'Dry and full for a Beaujolais. Wines from granite are fruity from the start. Wines from schist are firmer and need a few years.', 'src': [t4f.MG_CC]},
    'grapes': CRU_GRAPES([t4f.MG_CC]), 'levels': CRU_LEVELS([t4f.MG_CC, t4f.MG_BJ]),
    'area': {'text': 'One village, Villié-Morgon, in the heart of Beaujolais. The best-known hill is the Côte du Py.', 'src': [t4f.MG_CC]},
    'temp': {'text': '15–17 °C, says the Beaujolais growers’ body.', 'src': [t4f.MG_BJ]},
    'glass': RED_GLASS, 'decant': DEC('gamay'),
    'age': {'text': '5 to 10 years.', 'src': [t4f.MG_BJ, t4f.MG_VT]},
    'food': {'text': 'Beef ribs, pork chops, venison stew, or cheeses such as Camembert and Comté.', 'src': [t4f.MG_BJ, t4f.MG_VT]},
    'foods': ['meat', 'cheese'],
    'try': [{'id': 'fr-fleurie', 'why': 'The next village north: lighter and more floral'}, {'id': 'fr-moulin-a-vent', 'why': 'Another firm Gamay made to keep'}, {'id': 'fr-cote-de-brouilly', 'why': 'Gamay from a steep hill just to the south'}],
    'producers': NO_TIERS8('Morgon'),
}
C['fr-moulin-a-vent'] = {
    'checked': '2026-12-23',
    'wine': 'Moulin-à-Vent', 'colour': 'Red only', 'grape': 'Gamay',
    'say': SAY4('Moulin-à-Vent', '/mu.lɛ̃ a vɑ̃/', 'moo-LAN ah VAHN', 'Moulin-à-Vent_AOC', 'Moulin-à-Vent AOC'),
    'taste': {'text': 'Flowers and ripe red fruit, then spice, truffle and dried rose with age.', 'src': [t4f.MV_CC, t4f.MV_BJ]},
    'style': {'text': 'Dry, generous and firm. One of the strongest and longest-lived wines of Beaujolais.', 'src': [t4f.MV_CC, t4f.MV_BJ]},
    'grapes': CRU_GRAPES([t4f.MV_CC]), 'levels': CRU_LEVELS([t4f.MV_CC, t4f.MV_BJ]),
    'area': {'text': 'Two villages in the north of Beaujolais, Chénas and Romanèche-Thorins, around an old windmill. The soil is pink granite sand, rich in iron and manganese.', 'src': [t4f.MV_CC]},
    'temp': {'text': '12–14 °C, says the Beaujolais growers’ body.', 'src': [t4f.MV_BJ]},
    'glass': RED_GLASS, 'decant': DEC('gamay'),
    'age': {'text': 'Good young, but better after several years. Some keep for over ten.', 'src': [t4f.MV_CC, t4f.MV_BJ]},
    'food': {'text': 'Rabbit in mustard sauce, veal kidneys, stuffed turkey, or aubergine baked in the oven.', 'src': [t4f.MV_BJ]},
    'foods': ['meat', 'poultry', 'veg'],
    'try': [{'id': 'fr-fleurie', 'why': 'The next cru south: lighter and more floral'}, {'id': 'fr-chenas', 'why': 'The small cru that shares a village with it'}, {'id': 'fr-morgon', 'why': 'Another Gamay that keeps well'}],
    'producers': NO_TIERS8('Moulin-à-Vent'),
}
C['fr-cornas'] = {
    'checked': '2026-12-23',
    'wine': 'Cornas', 'colour': 'Red only', 'grape': 'Syrah',
    'say': SAY4('Cornas', '/kɔʁnas/', 'kor-NAHSS', 'Cornas_AOC', 'Cornas AOC'),
    'taste': {'text': 'Blackberry, black fruit jelly and liquorice, say two producers.', 'src': [t4f.CO_JW, t4f.CO_CH]},
    'style': {'text': 'Dry, very dark and powerful, with a firm structure. Made to keep.', 'src': [t4f.CO_CC]},
    'grapes': {'text': 'Only Syrah. It is the one area of the northern Rhône where no other grape may be used in the red.', 'src': [t4f.CO_CC]},
    'levels': {'text': 'One protected name, with no ranks. It is one of the crus, the named top areas of the Rhône.', 'src': [t4f.CO_CC]},
    'area': {'text': 'One village on the right bank of the Rhône, facing Valence. Steep granite terraces form a warm bowl, open to the south.', 'src': [t4f.CO_CC]},
    'temp': {'text': '16–18 °C, says one producer. Another says 18 °C.', 'src': [t4f.CO_JA, t4f.CO_CH]},
    'glass': RED_GLASS, 'decant': DEC('syrah'),
    'age': {'text': 'At its best after long keeping. One producer gives 10 to 15 years.', 'src': [t4f.CO_CC, t4f.CO_CH]},
    'food': {'text': 'Game stew, wild duck with pears, veal kidneys, or grilled beef.', 'src': [t4f.CO_JA, t4f.CO_CH]},
    'foods': ['meat'],
    'try': [{'id': 'fr-hermitage', 'why': 'The great Syrah hill across the river'}, {'id': 'fr-saint-joseph', 'why': 'Softer Syrah from the granite slopes to the north'}, {'id': 'fr-cote-rotie', 'why': 'Finer, scented Syrah from the far north'}],
    'producers': NO_TIERS8('Cornas'),
}
C['fr-condrieu'] = {
    'checked': '2026-12-23',
    'wine': 'Condrieu', 'colour': 'White only', 'grape': 'Viognier',
    'say': SAY4('Condrieu', '/kɔ̃dʁijø/', 'kohn-dree-UH', 'Condrieu_AOC', 'Condrieu AOC'),
    'taste': {'text': 'Ripe peach and above all apricot, sometimes with violet and white flowers.', 'src': [t4f.CD_CC]},
    'style': {'text': 'Rich and full, but still lively. Usually dry, sometimes half-dry, and very rarely sweet.', 'src': [t4f.CD_CC]},
    'grapes': {'text': 'Only Viognier.', 'src': [t4f.CD_CC]},
    'levels': {'text': 'One protected name, with no ranks. It is one of the crus, the named top areas of the Rhône.', 'src': [t4f.CD_CC]},
    'area': {'text': 'Seven villages on the right bank of the Rhône, about 40 km south of Lyon. Vines stand on stakes, on narrow terraces of granite.', 'src': [t4f.CD_CC]},
    'temp': {'text': '12–13 °C, says one producer.', 'src': [t4f.CD_GU]},
    'glass': WHITE_GLASS, 'decant': DEC('viognier'),
    'age': {'text': 'One producer gives 3 to 5 years, and 8 for its top wine.', 'src': [t4f.CD_GU, t4f.CD_GD]},
    'food': {'text': 'Fish, shellfish, poultry, or the local goat cheese Rigotte de Condrieu. Also as an aperitif.', 'src': [t4f.CD_IN, t4f.CD_GU]},
    'foods': ['seafood', 'poultry', 'cheese'],
    'try': [{'id': 'fr-chateau-grillet', 'why': 'The tiny neighbour in the middle, also only Viognier'}, {'id': 'fr-cote-rotie', 'why': 'The red wine next door, which may hold a little Viognier'}, {'id': 'fr-saint-peray', 'why': 'Another white of the northern Rhône, from other grapes'}],
    'producers': NO_TIERS8('Condrieu'),
}
C['fr-chateau-grillet'] = {
    'checked': '2026-12-23',
    'wine': 'Château-Grillet', 'colour': 'White only', 'grape': 'Viognier',
    'say': NOSAY3('Château-Grillet', 'Château-Grillet_AOC', 'Château-Grillet AOC'),
    'taste': {'text': 'Violet and apricot, then almond paste, honey, peach or white flowers.', 'src': [t4f.CG_IN]},
    'style': {'text': 'Dry, rich and balanced, with a stony note and a touch of acidity. Aged at least 18 months, partly in oak.', 'src': [t4f.CG_IN]},
    'grapes': {'text': 'Only Viognier.', 'src': [t4f.CG_IN]},
    'levels': {'text': 'One protected name with a single producer. There are no ranks.', 'src': [t4f.CG_IN]},
    'area': {'text': 'About 3.5 hectares, the smallest protected area of the Rhône. Its steep terraces curve like a theatre inside Condrieu, facing south.', 'src': [t4f.CG_IN, t4f.CG_ES]},
    'temp': WHITE_TEMP, 'glass': WHITE_GLASS, 'decant': DEC('viognier'),
    'age': {'text': 'The best can develop for 20 years or more, says Decanter.', 'src': [t4f.CG_DC]},
    'food': {'text': 'Foie gras with truffle, roast turbot, or Bresse chicken in cream.', 'src': [t4f.CG_IN]},
    'foods': ['seafood', 'poultry'],
    'try': [{'id': 'fr-condrieu', 'why': 'The same grape all around it, and easier to find'}, {'id': 'fr-hermitage', 'why': 'Great whites that keep, from Marsanne and Roussanne'}, {'id': 'fr-saint-peray', 'why': 'Another small white area of the northern Rhône'}],
    'producers': NO_TIERS8('Château-Grillet'),
}

# Tier 4-2: Piedmont, Lombardy and the north-east of Italy
import t4_italy as t4i
NO_SAY = lambda name, src: [{'text': name, 'na': 'No checked source gives a pronunciation of this name.', 'src': src}]
C['it-dogliani'] = {
    'checked': '2026-12-23',
    'wine': 'Dogliani', 'colour': 'Red only', 'grape': 'Dolcetto',
    'say': SAY4('Dogliani', '/doʎˈʎaːni/', 'doh-LYAH-nee', 'Dogliani', 'Dogliani'),
    'taste': {'text': 'Fruity and dry, with a touch of almond. The colour is ruby red.', 'src': [t4i.DO_SD]},
    'style': {'text': 'A dry, balanced red with body. Superiore is stronger and spends at least a year ageing.', 'src': [t4i.DO_SD]},
    'grapes': {'text': 'Only Dolcetto.', 'src': [t4i.DO_SD]},
    'levels': {'text': 'Two: Dogliani, and Dogliani Superiore with at least 13% alcohol and a year of ageing.', 'src': [t4i.DO_SD]},
    'area': {'text': 'Twenty-one villages around Dogliani, in the south of the Langhe hills. It is the highest and coolest part of the Langhe, on sandstone and clay.', 'src': [t4i.DO_SD, t4i.DO_LN]},
    'temp': {'text': '16–18 °C, says a regional guide. The tourist board says 16–20 °C.', 'src': [t4i.DO_LN, t4i.DO_LM]},
    'glass': RED_GLASS, 'decant': NO_DEC9('Dogliani'),
    'age': {'text': 'Usually best young. Some older vintages gain complexity, says a regional guide.', 'src': [t4i.DO_LN]},
    'food': {'text': 'Cold cuts, veal with tuna sauce, filled pasta such as plin, mushrooms, pork or red meat. Also cheese.', 'src': [t4i.DO_LN, t4i.DO_LM]},
    'foods': ['meat', 'poultry', 'pork', 'pasta', 'veg', 'cheese'],
    'try': [{'id': 'it-dolcetto-di-diano-d-alba', 'why': 'Dolcetto from the hills just south of Alba'}, {'id': 'it-dolcetto-d-alba', 'why': 'The same grape from the Barolo and Barbaresco country'}, {'id': 'it-barbera-d-alba', 'why': 'A sharper red from the same part of Piedmont'}],
    'producers': NO_TIERS8('Dogliani'),
}
C['it-ghemme'] = {
    'checked': '2026-12-23',
    'wine': 'Ghemme', 'colour': 'Red only', 'grape': 'Nebbiolo',
    'say': NO_SAY('Ghemme', [WP6('Ghemme', 'Ghemme')]),
    'taste': {'text': 'Fine and lifted on the nose. Dry and savoury, with a slightly bitter end.', 'src': [t4i.GH_SD]},
    'style': {'text': 'A dry red made to age. It rests for almost three years before sale, half of that time in wood.', 'src': [t4i.GH_SD]},
    'grapes': {'text': 'Nebbiolo, called Spanna here, at least 85%. Vespolina and Uva Rara may make up the rest.', 'src': [t4i.GH_SD]},
    'levels': {'text': 'Two: Ghemme, and Ghemme Riserva, which ages a year longer.', 'src': [t4i.GH_SD]},
    'area': {'text': 'Parts of two villages, Ghemme and Romagnano Sesia, in the north of Piedmont. The hills were left by the glaciers of Monte Rosa.', 'src': [t4i.GH_SD]},
    'temp': {'text': '18 °C, says an Italian wine and food guide.', 'src': [t4i.GH_TI]},
    'glass': RED_GLASS,
    'decant': {'text': 'Open the bottle two hours before, says an Italian wine and food guide.', 'src': [t4i.GH_TI]},
    'age': {'text': 'Up to 8 years, and Riserva up to 10, says an Italian wine and food guide.', 'src': [t4i.GH_TI]},
    'food': {'text': 'Roast or boiled meat, game, meat-filled agnolotti, aged cheese, or paniscia, the local rice and bean dish.', 'src': [t4i.GH_TI]},
    'foods': ['meat', 'pasta', 'cheese'],
    'try': [{'id': 'it-gattinara', 'why': 'Nebbiolo from volcanic hills across the river Sesia'}, {'id': 'it-boca', 'why': 'A small neighbour to the north, with more of the local grapes'}, {'id': 'it-barbaresco', 'why': 'Nebbiolo from the south of Piedmont'}],
    'producers': NO_TIERS8('Ghemme'),
}
C['it-gattinara'] = {
    'checked': '2026-12-23',
    'wine': 'Gattinara', 'colour': 'Red only', 'grape': 'Nebbiolo',
    'say': NO_SAY('Gattinara', [WP6('Gattinara', 'Gattinara')]),
    'taste': {'text': 'Spice and a little violet, with a slightly bitter end.', 'src': [t4i.GA_SD]},
    'style': {'text': 'A dry red made to age. It rests for almost three years before sale, two of them in wood.', 'src': [t4i.GA_SD]},
    'grapes': {'text': 'Nebbiolo, called Spanna here, at least 90%. A little Vespolina and Uva Rara may be added.', 'src': [t4i.GA_SD]},
    'levels': {'text': 'Two: Gattinara, and Gattinara Riserva, which ages a year longer.', 'src': [t4i.GA_SD]},
    'area': {'text': 'One village in the north of Piedmont, with only about 100 hectares of vines. They stand on old volcanic rock, in a bowl of hills below Monte Rosa.', 'src': [t4i.GA_SD, t4i.GA_DC]},
    'temp': {'text': '18 °C, says an Italian wine and food guide.', 'src': [t4i.GA_TI]},
    'glass': RED_GLASS,
    'decant': {'text': 'Yes. Decanter gives it 2 to 3 hours in a carafe.', 'src': [t4i.GA_DC]},
    'age': {'text': 'Ten years and more, says an Italian wine and food guide.', 'src': [t4i.GA_TI]},
    'food': {'text': 'Stews, roasts, game or aged cheese.', 'src': [t4i.GA_TI]},
    'foods': ['meat', 'cheese'],
    'try': [{'id': 'it-ghemme', 'why': 'The neighbour across the river Sesia'}, {'id': 'it-bramaterra', 'why': 'A blend led by Nebbiolo from the next hills'}, {'id': 'it-barolo', 'why': 'The most famous Nebbiolo, from the south of Piedmont'}],
    'producers': NO_TIERS8('Gattinara'),
}
C['it-oltrepo-pavese'] = {
    'checked': '2026-12-23',
    'wine': 'Oltrepò Pavese', 'colour': 'Red, white and rosé, some of them sparkling', 'grape': 'Barbera, Croatina and Pinot Nero',
    'say': SAY4('Oltrepò Pavese', '/oltreˈpɔ ppaˈveːze/', 'ol-treh-POH pah-VEH-zeh', 'Oltrep%C3%B2_Pavese', 'Oltrepò Pavese'),
    'taste': {'text': 'Rosso: fresh fruit, flowers and spice. Barbera: sour cherry and violet. Riesling: apple, with a slightly bitter end.', 'src': [t4i.OP_CC]},
    'style': {'text': 'Everyday wines of many kinds. Rosso is a full dry red. Many whites come still, lightly sparkling or sparkling.', 'src': [t4i.OP_SD, t4i.OP_CC]},
    'grapes': {'text': 'Barbera and Croatina make the red blend. Pinot Nero is the most planted grape of the hills, and Riesling leads the white blend.', 'src': [t4i.OP_SD, t4i.OP_DC]},
    'levels': {'text': 'No ranks. Riserva wines, from Barbera, Riesling or the red blend, age for at least two years.', 'src': [t4i.OP_SD]},
    'area': {'text': 'Hills south of the river Po, in the south of Lombardy. The name means “the part of Pavia beyond the Po”.', 'src': [t4i.OP_SD, WP6('Oltrep%C3%B2_Pavese', 'Oltrepò Pavese')]},
    'temp': {'text': 'Rosso and Barbera at cellar temperature. Riesling and Cortese at 10 °C, Malvasia at 8–10 °C, Moscato at 8 °C.', 'src': [t4i.OP_CC]},
    'glass': MIX_GLASS9, 'decant': NO_DEC9('Oltrepò Pavese'),
    'age': {'text': 'Barbera is fragrant when young, and at its best at about three years.', 'src': [t4i.OP_CC]},
    'food': {'text': 'Rosso with meat sauces, braised beef, stews, game or aged cheese. Riesling with light starters, vegetables, shellfish or boiled fish.', 'src': [t4i.OP_CC]},
    'foods': ['meat', 'pasta', 'seafood', 'veg', 'cheese'],
    'try': [{'id': 'it-oltrepo-pavese-metodo-classico', 'why': 'The bottle-fermented sparkling wine of the same hills'}, {'id': 'it-bonarda-dell-oltrepo-pavese', 'why': 'Croatina, often lightly sparkling, from the same hills'}, {'id': 'it-colli-piacentini', 'why': 'The next hills to the east, with Barbera and Croatina too'}],
    'producers': NO_TIERS8('Oltrepò Pavese'),
}
C['it-collio-goriziano'] = {
    'checked': '2026-12-23',
    'wine': 'Collio', 'colour': 'White (over 85%) and red', 'grape': 'Friulano, Ribolla Gialla and Malvasia Istriana',
    'say': NO_SAY('Collio', [t4i.CO_WK]),
    'taste': {'text': 'Friulano: acacia, lime blossom and bitter almond. Merlot: rose and cherry, with a light herbal note.', 'src': [t4i.CO_DC, t4i.CO_VM]},
    'style': {'text': 'Dry, full whites, from one grape or as a blend called Collio Bianco. A few dry reds.', 'src': [t4i.CO_SD]},
    'grapes': {'text': 'These three made the first Collio Bianco. Many others are allowed, and Pinot Grigio is now the most planted of all.', 'src': [t4i.CO_SD, t4i.CO_DC]},
    'levels': {'text': 'No ranks. A Riserva exists for wines with more ageing.', 'src': [t4i.CO_SD]},
    'area': {'text': 'Eight villages on the hills by the Slovenian border, near Gorizia. The soil, called ponca, is layered clay and sandstone.', 'src': [t4i.CO_SD, t4i.CO_QN]},
    'temp': {'text': 'Wine shop advice: Friulano at 10–12 °C, a Collio Bianco at 8–10 °C, Merlot at 16–18 °C.', 'src': [t4i.CO_VF, t4i.CO_VB, t4i.CO_VM]},
    'glass': MIX_GLASS9, 'decant': NO_DEC9('Collio'),
    'age': NO_AGE9('Collio'),
    'food': {'text': 'Friulano with cold cuts, fish or white meat. Collio Bianco with smoked fish, shellfish or frico, a local cheese dish. Merlot with roast meat.', 'src': [t4i.CO_VF, t4i.CO_VB, t4i.CO_VM]},
    'foods': ['seafood', 'poultry', 'pork', 'meat', 'cheese'],
    'try': [{'id': 'si-goriska-brda', 'why': 'The same hills on the Slovenian side'}, {'id': 'it-friuli-colli-orientali', 'why': 'The next hills to the north-west, with many of the same grapes'}, {'id': 'it-friuli-isonzo', 'why': 'The same grapes on the plain below'}],
    'producers': NO_TIERS8('Collio'),
}
C['it-alto-adige'] = {
    'checked': '2026-12-23',
    'wine': 'Alto Adige (Südtirol)', 'colour': 'White (about two thirds), red and rosé, with some sparkling', 'grape': 'Schiava, Lagrein and Gewürztraminer',
    'say': [{'text': 'Alto Adige', 'ipa': '/ˈalto ˈaːdidʒe/', 'easy': 'AHL-toh AH-dee-jeh', 'src': [WP6('South_Tyrol', 'South Tyrol')]}, {'text': 'Südtirol', 'ipa': '/ˈzyːtːiˌʁoːl/', 'easy': 'ZUED-tee-rohl', 'src': [WP6('South_Tyrol', 'South Tyrol')]}],
    'taste': {'text': 'Schiava: cherry, raspberry, violet and almond. Lagrein: berries, cherry and violet. Gewürztraminer: rose, clove and lychee. Pinot Bianco: apple and pear.', 'src': [t4i.AA_BR]},
    'style': {'text': 'Fresh dry mountain whites, light reds from Schiava, and dark, velvety reds from Lagrein.', 'src': [t4i.AA_BR]},
    'grapes': {'text': 'The three grapes at the top are native. Pinot Grigio, Pinot Bianco and Chardonnay are widely planted too.', 'src': [t4i.AA_BR]},
    'levels': {'text': 'No ranks. Riserva wines age for at least two years. A label may name one of six smaller areas.', 'src': [t4i.AA_SD, t4i.AA_DC]},
    'area': {'text': 'Italy’s northernmost province, in the Alps. Vines climb from 200 to 1,000 metres, with about 300 sunny days a year.', 'src': [t4i.AA_DC, t4i.AA_WK]},
    'temp': {'text': 'Schiava 12–14 °C, Lagrein 16–18 °C, Pinot Nero 14–16 °C, rosé 10–12 °C. Most whites 10–12 °C, Pinot Grigio and Chardonnay up to 14 °C.', 'src': [t4i.AA_BR]},
    'glass': MIX_GLASS9, 'decant': NO_DEC9('Alto Adige'),
    'age': {'text': 'The growers’ body gives no years. It names the reds from Cabernet and the whites from Terlano as wines that keep well.', 'src': [t4i.AA_BR]},
    'food': {'text': 'Schiava with speck, cold cuts and cheese. Lagrein with game and dark meat. Pinot Bianco with fish or dumplings. Gewürztraminer with shellfish or Asian dishes.', 'src': [t4i.AA_BR]},
    'foods': ['pork', 'meat', 'seafood', 'cheese'],
    'try': [{'id': 'it-lago-di-caldaro', 'why': 'Light red Schiava from around the lake of the same name'}, {'id': 'it-trentino', 'why': 'The next province down the valley'}, {'id': 'fr-alsace', 'why': 'Gewürztraminer and Pinot Blanc from France'}],
    'producers': NO_TIERS8('Alto Adige'),
}
C['it-trentino'] = {
    'checked': '2026-12-23',
    'wine': 'Trentino', 'colour': 'White, red and rosé', 'grape': 'Pinot Grigio, Chardonnay and Marzemino',
    'say': NO_SAY('Trentino', [WP6('Trentino', 'Trentino')]),
    'taste': {'text': 'Marzemino: violet and wild berries. Nosiola: hazelnut. Müller Thurgau: wild flowers, citrus and herbs.', 'src': [t4i.TR_DC, t4i.TR_SM]},
    'style': {'text': 'Mostly fresh dry whites, with local reds and blends in the style of Bordeaux. The rare Vino Santo is a sweet wine from dried Nosiola.', 'src': [t4i.TR_SD, t4i.TR_DC]},
    'grapes': {'text': 'Pinot Grigio and Chardonnay fill over half of the vineyards. Marzemino and Nosiola are local grapes.', 'src': [t4i.TR_DC]},
    'levels': {'text': 'Two: Trentino, and Trentino Superiore under stricter rules. Riserva wines age longer.', 'src': [t4i.TR_SD]},
    'area': {'text': 'Mountain valleys around Trento, in the Alps. In the Val di Cembra the terraces climb to about 900 metres.', 'src': [t4i.TR_SD, t4i.TR_DC]},
    'temp': {'text': 'Producers’ advice: Marzemino at 16–18 °C, Müller Thurgau at 8–10 °C.', 'src': [t4i.TR_CA, t4i.TR_SM]},
    'glass': MIX_GLASS9, 'decant': NO_DEC9('Trentino'), 'age': NO_AGE9('Trentino'),
    'food': {'text': 'Marzemino with mushrooms, roast white meat or grilled steak. Müller Thurgau with vegetable starters, fish, pasta or risotto.', 'src': [t4i.TR_CA, t4i.TR_SM]},
    'foods': ['meat', 'poultry', 'seafood', 'pasta', 'veg'],
    'try': [{'id': 'it-trento', 'why': 'The bottle-fermented sparkling wine of the same valleys'}, {'id': 'it-teroldego-rotaliano', 'why': 'A deep local red from the plain north of Trento'}, {'id': 'it-alto-adige', 'why': 'The next province up the valley'}],
    'producers': NO_TIERS8('Trentino'),
}
C['it-bardolino'] = {
    'checked': '2026-12-23',
    'wine': 'Bardolino', 'colour': 'Red and rosé (Chiaretto)', 'grape': 'Corvina, Rondinella and Corvinone',
    'say': NO_SAY('Bardolino', [t4i.BA_WK]),
    'taste': {'text': 'Red: cherry, strawberry, raspberry and spice. Chiaretto: strawberry, with a salty touch.', 'src': [t4i.BA_SG]},
    'style': {'text': 'Light, dry reds and pale, dry rosés, both fresh and easy to drink.', 'src': [t4i.BA_SD, t4i.BA_DT]},
    'grapes': {'text': 'Corvina leads. Corvinone may stand in for part of it, and Rondinella and a few others fill the blend.', 'src': [t4i.BA_SD]},
    'levels': {'text': 'No ranks. Classico comes from the six oldest villages. The stronger Bardolino Superiore has a name of its own.', 'src': [t4i.BA_SD, t4i.BA_WK]},
    'area': {'text': 'Sixteen villages on the eastern side of Lake Garda, near Verona. Old glaciers left the low hills and stony soils.', 'src': [t4i.BA_SD]},
    'temp': {'text': 'Red at 14–15 °C. Chiaretto chilled, out of the fridge 15 minutes before. This is the growers’ advice.', 'src': [t4i.BA_DT]},
    'glass': RED_GLASS, 'decant': NO_DEC9('Bardolino'),
    'age': {'text': 'Best within a year or two, though some keep for several years, say the growers.', 'src': [t4i.BA_DT]},
    'food': {'text': 'Red with risotto, filled pasta, meat, mushrooms or hard cheese. Chiaretto with fish, vegetables, pizza or sushi.', 'src': [t4i.BA_SG]},
    'foods': ['meat', 'pasta', 'seafood', 'veg', 'cheese'],
    'try': [{'id': 'it-bardolino-superiore', 'why': 'The stronger wine of the same hills'}, {'id': 'it-valpolicella', 'why': 'The same grapes, from the hills north of Verona'}, {'id': 'it-custoza', 'why': 'The white wine of the hills just south'}],
    'producers': NO_TIERS8('Bardolino'),
}
C['it-custoza'] = {
    'checked': '2026-12-23',
    'wine': 'Custoza (Bianco di Custoza)', 'colour': 'White only', 'grape': 'Garganega, Trebbiano Toscano and Cortese',
    'say': SAY4('Custoza', '/kuˈstɔddza/', 'koo-STAW-dzah', 'Custoza', 'Custoza'),
    'taste': {'text': 'White flowers, green apple, pear and apricot, with a hint of herbs and spice.', 'src': [t4i.CU_SD]},
    'style': {'text': 'A dry, fresh and savoury white blend. A little is sparkling, or sweet from dried grapes.', 'src': [t4i.CU_SD]},
    'grapes': {'text': 'Always a blend. Garganega, Trebbiano Toscano, Cortese and Friulano make up at least 70%.', 'src': [t4i.CU_SD]},
    'levels': {'text': 'Three: Custoza, Superiore with at least five months of ageing, and Riserva with at least a year.', 'src': [t4i.CU_SD]},
    'area': {'text': 'Nine villages between Verona and the south-east shore of Lake Garda. Old glaciers left these low hills.', 'src': [t4i.CU_SD]},
    'temp': {'text': 'Wine shops say 10–12 °C for one bottle and 8–10 °C for another.', 'src': [t4i.CU_UR, t4i.CU_CM]},
    'glass': WHITE_GLASS, 'decant': NO_DEC9('Custoza'),
    'age': {'text': 'Ready when sold. The best selections can keep for ten years, say the growers.', 'src': [t4i.CU_DA]},
    'food': {'text': 'Cold cuts, lake or sea fish, fried fish and vegetables, tortellini or pasta with tomato.', 'src': [t4i.CU_DF]},
    'foods': ['pork', 'seafood', 'pasta', 'veg'],
    'try': [{'id': 'it-soave', 'why': 'Garganega on its own hills, east of Verona'}, {'id': 'it-lugana', 'why': 'The white of the southern shore of Lake Garda'}, {'id': 'it-bardolino', 'why': 'The light red of the hills just north'}],
    'producers': NO_TIERS8('Custoza'),
}

# ---------------------------------------------------------------- Tier 5, first nine: Bordeaux and Côte-Rôtie (24 Dec 2026)
import t5_bordeaux_rhone as t5f
import p4_gaps
import p4_rows
BX_G = lambda text, *src: {'text': f'General guide for Bordeaux wine: {text}', 'src': list(src), 'general': True}
BX_RED_T = BX_G('structured reds and reds to keep at 16–18 °C, light reds at 13–15 °C.', t5f.SERVE)
BX_BOTH_T = BX_G('structured reds at 16–18 °C, light reds at 13–15 °C, dry whites at 8–12 °C.', t5f.SERVE)
BX_RED_GL = BX_G('a big glass with a round bowl that narrows at the rim.', t5f.SERVE)
BX_BOTH_GL = BX_G('for reds, a big glass with a round bowl that narrows at the rim. For dry whites, a slimmer one with a gentle curve.', t5f.SERVE)
BX_AGE = 'elegant, complex reds keep 10, 15 or even 20 years.'
BX_RED_F = BX_G('structured reds go with burgers, stews, red meat and firm fish.', t5f.STYLES)
BX_BOTH_F = BX_G('structured reds go with stews, red meat and firm fish. Dry whites go with seafood, grilled fish, poultry and risotto.', t5f.STYLES)
BX_DEC = p4_gaps.wide(p4_gaps.BORDEAUX_DECANT, p4_gaps.CIVB)
C1855_NOTE = lambda n: {'tiers': [], 'note': f'{n} Five of them are listed under “Producers to know” in Expert view. That is a selection, not a ranking.'}
for _r in ('fr-margaux', 'fr-saint-julien', 'fr-saint-estephe', 'fr-haut-medoc', 'fr-medoc'):
    C[_r] = {'checked': '2026-12-24', 'colour': 'Red only', 'grape': 'Cabernet Sauvignon, Merlot', 'temp': BX_RED_T, 'glass': BX_RED_GL, 'decant': BX_DEC, 'food': BX_RED_F, 'foods': ['meat', 'seafood']}

C['fr-margaux'].update({
    'wine': 'Margaux', 'say': SAY4('Margaux', '/maʁɡo/', 'mar-GOH', 'Margaux_AOC', 'Margaux AOC'),
    'taste': {'text': 'Fruity and delicate, with smooth tannins.', 'src': [t5f.MA_CV]},
    'style': {'text': 'Dry red with an intense colour and a certain finesse. Made to keep.', 'src': [t5f.MA_CC]},
    'grapes': {'text': 'Cabernet Sauvignon is close to 60% of the vines, with Merlot second. Cabernet Franc, Petit Verdot, Malbec and Carmenère are also allowed.', 'src': [t5f.MA_CC, t5f.MA_CV]},
    'levels': {'text': 'One protected name. On top of it, 21 estates are Grands Crus Classés in the 1855 list, which ranks estates and not land.', 'src': [t5f.MA_CV, t5f.C1855]},
    'area': {'text': 'Four villages on the left bank of the Gironde, about 1,500 hectares. The vines stand on low terraces of deep gravel that drain fast.', 'src': [t5f.MA_CC, t5f.MA_CV]},
    'age': {'text': 'Made to keep for a long time, says the rule book, which gives no number of years. A general guide for Bordeaux wine: ' + BX_AGE, 'src': [t5f.MA_CC, t5f.STYLES], 'general': True},
    'try': [{'id': 'fr-saint-julien', 'why': 'The next famous village to the north, with firmer wines'}, {'id': 'fr-moulis', 'why': 'A small neighbour inland, from the same grapes'}, {'id': 'fr-haut-medoc', 'why': 'The wider area around the village'}],
    'producers': C1855_NOTE('No ranking by the area itself. The list of 1855 names 21 Margaux estates.'),
})
C['fr-saint-julien'].update({
    'wine': 'Saint-Julien', 'say': SAY4('Saint-Julien', '/sɛ̃ ʒyljɛ̃/', 'san zhool-YAN', 'Saint-Julien_AOC', 'Saint-Julien AOC'),
    'taste': {'text': 'Blueberry, blackcurrant, blackberry and prune. With age come tobacco, truffle and leather.', 'src': [t5f.SJ_CV]},
    'style': {'text': 'Dry red, very dark, with body and silky tannins. It joins finesse and power.', 'src': [t5f.SJ_CC, t5f.SJ_CV]},
    'grapes': {'text': 'Cabernet Sauvignon is more than 60% of the vines, with Merlot second. Cabernet Franc, Petit Verdot, Malbec and Carmenère are also allowed.', 'src': [t5f.SJ_CV, t5f.SJ_CC]},
    'levels': {'text': 'One protected name. On top of it, 11 estates are Grands Crus Classés in the 1855 list. They make about 90% of the wine.', 'src': [t5f.SJ_CV]},
    'area': {'text': 'One village on the left bank of the Gironde and a few plots next to it, about 910 hectares. Two gravel hills with a small valley between them.', 'src': [t5f.SJ_CC, t5f.SJ_CV]},
    'age': {'text': 'Very long: up to several decades for the greatest years.', 'src': [t5f.SJ_CV]},
    'food': {'text': 'Mature cheese or roast chicken.', 'src': [t5f.SJ_CV]}, 'foods': ['poultry', 'cheese'],
    'try': [{'id': 'fr-pauillac', 'why': 'The neighbour to the north, more powerful'}, {'id': 'fr-margaux', 'why': 'Softer and more scented, a little to the south'}, {'id': 'fr-saint-estephe', 'why': 'Fuller and sturdier, further north'}],
    'producers': C1855_NOTE('No ranking by the area itself. The list of 1855 names 11 Saint-Julien estates.'),
})
C['fr-saint-estephe'].update({
    'wine': 'Saint-Estèphe', 'say': SAY4('Saint-Estèphe', '/sɛ̃t‿ɛstɛf/', 'san-tess-TEF', 'Saint-Estèphe_AOC', 'Saint-Estèphe AOC'),
    'taste': {'text': 'Blackcurrant, blackberry and violet, with mocha, vanilla, spice and liquorice.', 'src': [t5f.SE_CV]},
    'style': {'text': 'Dry red, intense in colour, full-bodied and powerful, with ample tannins.', 'src': [t5f.SE_CC, t5f.SE_CV]},
    'grapes': {'text': 'Cabernet Sauvignon is about half of the vines and Merlot about 40%. Cabernet Franc and Petit Verdot make up the rest.', 'src': [t5f.SE_CV]},
    'levels': {'text': 'One protected name. Five estates are Grands Crus Classés in the 1855 list. Another list, renewed every five years, names the Crus Bourgeois.', 'src': [t5f.SE_CV, t5f.CBOURG]},
    'area': {'text': 'One village, the most northerly of the famous Médoc villages, about 1,200 hectares. Gravel lies over marl and limestone, right beside the Gironde.', 'src': [t5f.SE_CC, t5f.SE_CV]},
    'age': {'text': 'It needs several years to become round, fruity and fine, says the rule book. A general guide for Bordeaux wine: ' + BX_AGE, 'src': [t5f.SE_CC, t5f.STYLES], 'general': True},
    'try': [{'id': 'fr-pauillac', 'why': 'The neighbour to the south, on deeper gravel'}, {'id': 'fr-haut-medoc', 'why': 'The wider area around the village'}, {'id': 'fr-medoc', 'why': 'The same grapes, further north towards the sea'}],
    'producers': {'tiers': [], 'note': 'No ranking by the area itself. The list of 1855 names five Saint-Estèphe estates; all five are listed under “Producers to know” in Expert view.'},
})
C['fr-haut-medoc'].update({
    'wine': 'Haut-Médoc', 'say': SAY4('Haut-Médoc', '/o medɔk/', 'oh may-DOCK', 'Haut-Médoc_AOC', 'Haut-Médoc AOC'),
    'taste': {'text': 'Spice from Cabernet Sauvignon, red fruit from Merlot, and often vanilla from the barrel.', 'src': [t5f.HM_CV, t5f.HM_CC]},
    'style': {'text': 'Dry red, deep in colour and firm in tannin. Merlot makes it rounder.', 'src': [t5f.HM_CC]},
    'grapes': {'text': 'Cabernet Sauvignon often leads, with Merlot. Cabernet Franc, Petit Verdot, Malbec and Carmenère are also allowed, and four newer grapes in small amounts.', 'src': [t5f.HM_CC]},
    'levels': {'text': 'One protected name. Five estates of the area are Grands Crus Classés in the 1855 list. Another list, renewed every five years, names the Crus Bourgeois.', 'src': [t5f.HM_CV, t5f.C1855, t5f.CBOURG]},
    'area': {'text': 'A strip nearly 50 km long on the left bank, from just north of Bordeaux. It covers 28 villages, on gravel, sand and clay over limestone.', 'src': [t5f.HM_CC]},
    'age': {'text': 'It ages very well, says the rule book, which gives no number of years. A general guide for Bordeaux wine: balanced reds keep 5 to 10 years, and complex ones 10, 15 or even 20.', 'src': [t5f.HM_CC, t5f.STYLES], 'general': True},
    'try': [{'id': 'fr-medoc', 'why': 'The northern half, often with more Merlot'}, {'id': 'fr-listrac-medoc', 'why': 'A village inside the area with its own name'}, {'id': 'fr-margaux', 'why': 'The most famous village in its south'}],
    'producers': {'tiers': [], 'note': 'No ranking by the area itself. The list of 1855 names five estates here; all five are listed under “Producers to know” in Expert view.'},
})
C['fr-medoc'].update({
    'wine': 'Médoc', 'colour': 'Red and dry white', 'say': SAY4('Médoc', '/medɔk/', 'may-DOCK', 'Médoc_AOC', 'Médoc AOC'),
    'taste': {'text': 'Red: red fruit and spice. White: exotic fruit and citrus, with acacia and apricot.', 'src': [t5f.ME_CC, t5f.ME_CV]},
    'style': {'text': 'Mostly dry red: deep in colour and firm, made rounder by Merlot. The rule book of 2025 also covers a fresh, golden dry white, partly aged in wood.', 'src': [t5f.ME_CC]},
    'grapes': {'text': 'Reds: mainly Cabernet Sauvignon, with Merlot. Whites: Sémillon, Sauvignon Blanc, Sauvignon Gris and Muscadelle. A few newer grapes are allowed in small amounts.', 'src': [t5f.ME_CC]},
    'levels': {'text': 'One protected name. A list renewed every five years names the Crus Bourgeois in three levels.', 'src': [t5f.CBOURG]},
    'area': {'text': 'The strip of land between the Atlantic and the Gironde, nearly 80 km long, in 50 villages. Low hills of gravel, and older clay with limestone.', 'src': [t5f.ME_CC]},
    'temp': BX_BOTH_T, 'glass': BX_BOTH_GL, 'food': BX_BOTH_F, 'foods': ['meat', 'poultry', 'seafood'],
    'age': {'text': 'Whites can age for up to 10 years, says the rule book. For reds, a general guide for Bordeaux wine: balanced ones keep 5 to 10 years, and complex ones 10, 15 or even 20.', 'src': [t5f.ME_CC, t5f.STYLES], 'general': True},
    'try': [{'id': 'fr-haut-medoc', 'why': 'The southern half, nearer to Bordeaux'}, {'id': 'fr-saint-estephe', 'why': 'The famous village just to the south'}, {'id': 'fr-graves', 'why': 'Red and white south of Bordeaux'}],
    'producers': {'tiers': [], 'note': 'Names under “Producers to know” in Expert view come from the 2025 list of Crus Bourgeois du Médoc. That list has three levels; here the names stand without a rank.'},
})
C['fr-pessac-leognan'] = {
    'checked': '2026-12-24', 'wine': 'Pessac-Léognan', 'colour': 'Red and dry white', 'grape': 'Cabernet Sauvignon, Sauvignon Blanc, Sémillon',
    'say': SAY4('Pessac-Léognan', '/pɛsak leɔɲɑ̃/', 'peh-SACK lay-oh-NYAHN', 'Pessac-Léognan', 'Pessac-Léognan'),
    'taste': {'text': 'Red: blackcurrant, then smoke, spice, leather and prune. White: white fruit and citrus, then lime blossom and broom.', 'src': [t5f.PL_CV, t5f.PL_CC]},
    'style': {'text': 'Mostly dry red: dark, firm and made to keep. Also dry white: fruity, juicy and lively, richer in very ripe years.', 'src': [t5f.PL_CC, t5f.PL_CV]},
    'grapes': {'text': 'Reds: mainly Cabernet Sauvignon, with Merlot. Whites: mainly Sauvignon Blanc and Sémillon.', 'src': [t5f.PL_CC]},
    'levels': {'text': 'One protected name. The 14 Crus Classés de Graves, a list last changed in 1959, are all here. Château Haut-Brion is also in the 1855 list.', 'src': [t5f.PL_CV, t5f.CGRAVES]},
    'area': {'text': 'Ten towns west and south of Bordeaux, about 1,880 hectares. Gravel hills, some of them inside the city.', 'src': [t5f.PL_CC, t5f.PL_CV]},
    'temp': BX_BOTH_T, 'glass': BX_BOTH_GL, 'decant': BX_DEC, 'food': BX_BOTH_F, 'foods': ['meat', 'poultry', 'seafood'],
    'age': {'text': 'Reds can age for very many years, says the rule book. For whites, a general guide for Bordeaux wine: round, oak-aged dry whites keep 3 to 5 years.', 'src': [t5f.PL_CC, t5f.STYLES], 'general': True},
    'try': [{'id': 'fr-graves', 'why': 'The rest of the same gravel land, to the south'}, {'id': 'fr-margaux', 'why': 'Cabernet Sauvignon on gravel, north of the city'}, {'id': 'fr-pauillac', 'why': 'A more powerful Cabernet Sauvignon'}],
    'producers': {'tiers': [], 'note': 'The growers’ own site lists its estates without a rank, and so does this page. The Crus Classés de Graves are a separate list, last changed in 1959.'},
}
C['fr-graves'] = {
    'checked': '2026-12-24', 'wine': 'Graves', 'colour': 'Red, dry white and sweet white', 'grape': 'Merlot, Cabernet Sauvignon, Sémillon',
    'say': SAY4('Graves', '/ɡʁav/', 'GRAHV', 'Graves_(wine_region)', 'Graves (wine region)'),
    'taste': {'text': 'Red: red fruit, spice and toast, smoky with age. Dry white: flowers and citrus. Sweet white: candied fruit.', 'src': [t5f.GR_CC, t5f.GR_CV]},
    'style': {'text': 'Mostly elegant, structured dry red. Dry whites are fleshy but fresh, some aged in oak. Sweet whites are round and golden.', 'src': [t5f.GR_CC, t5f.GR_CV]},
    'grapes': {'text': 'Red vines: about 59% Merlot and 33% Cabernet Sauvignon. White vines: about 48% Sémillon and 45% Sauvignon Blanc.', 'src': [t5f.GR_CV]},
    'levels': {'text': 'One protected name, with no ranks. Until the harvest of 2028, sweet whites may still say Graves Supérieures on the label.', 'src': [t5f.GR_CC]},
    'area': {'text': 'A strip on the left bank of the Garonne, south of Bordeaux, in 42 villages. The name means gravel, and gravel hills are what you see.', 'src': [t5f.GR_CC]},
    'temp': BX_G('structured reds at 16–18 °C, light reds at 13–15 °C, dry whites at 8–12 °C, sweet whites at 6–8 °C.', t5f.SERVE), 'glass': BX_BOTH_GL, 'decant': BX_DEC, 'food': BX_BOTH_F, 'foods': ['meat', 'poultry', 'seafood'],
    'age': {'text': 'Reds are usually at their best 5 to 10 years after the harvest. Sweet whites are good young or after a few years.', 'src': [t5f.GR_CC]},
    'try': [{'id': 'fr-pessac-leognan', 'why': 'The northern part, with its own name since 1987'}, {'id': 'fr-sauternes', 'why': 'The famous sweet white, surrounded by Graves'}, {'id': 'fr-cadillac', 'why': 'Sweet white from the other bank of the Garonne'}],
    'producers': {'tiers': [], 'note': 'No official ranking of Graves estates exists. Names under “Producers to know” in Expert view come from the growers’ own site, most of them from its open-days guide of 2021. They are unranked, and a newer guide may differ.'},
}
C['fr-sauternes'] = {
    'checked': '2026-12-24', 'wine': 'Sauternes', 'colour': 'White only', 'grape': 'Sémillon, Sauvignon Blanc, Sauvignon Gris',
    'say': SAY4('Sauternes', '/sotɛʁn/', 'soh-TAIRN', 'Sauternes_(wine)', 'Sauternes (wine)'),
    'taste': {'text': 'White flowers, citrus, apple and pear. With age: honey, candied fruit, toast, saffron and fig.', 'src': [t5f.SA_CV, t5f.SA_CC]},
    'style': {'text': 'Sweet, rich and velvety, golden and later amber. Noble rot, a helpful mould, dries the grapes on the vine, and pickers go through several times.', 'src': [t5f.SA_CC, t5f.SA_CV]},
    'grapes': {'text': 'Sémillon leads. Sauvignon Blanc and Sauvignon Gris bring freshness, and there is a little Muscadelle.', 'src': [t5f.SA_CV]},
    'levels': {'text': 'One protected name. On top of it, 27 estates of the area are in the 1855 list. Château d’Yquem alone holds its highest rank, Premier Cru Supérieur.', 'src': [t5f.C1855]},
    'area': {'text': 'Five villages south-east of Bordeaux: Barsac, Bommes, Fargues, Preignac and Sauternes. Damp nights and airy days help noble rot.', 'src': [t5f.SA_CC]},
    'temp': BX_G('sweet whites at 6–8 °C.', t5f.SERVE), 'glass': NA('Not available: the Bordeaux wine body names no glass for sweet wine.'), 'decant': NA('Not available: the Bordeaux wine body gives no advice on decanting sweet wine.'),
    'age': {'text': 'Several decades, though it is already very good when bottled.', 'src': [t5f.SA_CC]},
    'food': {'text': 'Foie gras, cheese, chicken, tapas, seafood or sushi.', 'src': [t5f.SA_CV]}, 'foods': ['poultry', 'seafood', 'cheese'],
    'try': [{'id': 'fr-barsac', 'why': 'One of the five villages, which also has its own name'}, {'id': 'fr-loupiac', 'why': 'Sweet white across the Garonne'}, {'id': 'fr-cadillac', 'why': 'Another sweet white from the other bank'}],
    'producers': C1855_NOTE('No ranking by the area itself. The list of 1855 names 27 estates of Sauternes and Barsac.'),
}
C['fr-cote-rotie'] = {
    'checked': '2026-12-24', 'wine': 'Côte-Rôtie', 'colour': 'Red only', 'grape': 'Syrah (sometimes a little Viognier)',
    'say': SAY4('Côte-Rôtie', '/kot ʁoti/', 'koht roh-TEE', 'Côte-Rôtie_AOC', 'Côte-Rôtie AOC'),
    'taste': {'text': 'Red and black berries, spice and violet. With age: smoke, toast, coffee and cocoa.', 'src': [t5f.CR_VR, t5f.CR_CC]},
    'style': {'text': 'Dry red, almost black when young, with fine, silky tannins.', 'src': [t5f.CR_CC, t5f.CR_VR]},
    'grapes': {'text': 'Syrah, at least 80%. A little white Viognier may grow among it, and is made into wine together with it.', 'src': [t5f.CR_CC]},
    'levels': {'text': 'One protected name, with no ranks. It is one of the crus, the named top areas of the Rhône. The Rhône wine body counts 73 named plots.', 'src': [t5f.CR_VR]},
    'area': {'text': 'Three villages on the right bank of the Rhône, south of Vienne, with 342 hectares in 2025. Narrow terraces on very steep slopes, over 60° in places.', 'src': [t5f.CR_CC, t5f.CR_VR]},
    'temp': RED_TEMP, 'glass': RED_GLASS, 'decant': p4_gaps.wide(p4_gaps.RHONE_DECANT, p4_gaps.RHONE),
    'age': NA('Not available: neither the rule book nor the Rhône wine body says how many years it keeps.'),
    **p4_rows.food('Syrah'),
    'try': [{'id': 'fr-hermitage', 'why': 'The other great Syrah hill, further south'}, {'id': 'fr-condrieu', 'why': 'The white of the villages next door, from Viognier'}, {'id': 'fr-saint-joseph', 'why': 'Softer Syrah from the same bank'}],
    'producers': NO_TIERS8('Côte-Rôtie'),
}

FOOD_TAGS = {'meat': 'Red meat and grills', 'poultry': 'Poultry and veal', 'pork': 'Pork and charcuterie', 'seafood': 'Fish and seafood',
             'pasta': 'Pasta and pizza', 'veg': 'Salads and vegetables', 'cheese': 'Cheese', 'dessert': 'Desserts and pastries'}

# ---------------------------------------------------------------- Tier 5, second nine: villages of the Côte d'Or in Burgundy (24 Dec 2026)
import t5_burgundy as t5b
BU_DEC = p4_gaps.wide(p4_gaps.BU_AIR, p4_gaps.BIVB)
BU_G = lambda text, *src: {'text': f'General guide for Burgundy wine: {text}', 'src': list(src), 'general': True}
BU_BOTH_T = BU_G('reds at 16–17 °C; whites at 10–12 °C when lively and 12–14 °C when fuller.', BIVB_TEMP)
BU_BOTH_GL = BU_G('a wide, rounded bowl for reds and a narrower one for whites, both closing in at the top. Fill it to about a third.', BIVB_GLASS)
BU_RED_F = BU_G('simple red Bourgogne goes with meat or poultry tarts, slow-cooked beef, veal and hard cheese.', BIVB_BGN_AOC)
BU_BOTH_F = BU_G('simple red Bourgogne goes with slow-cooked beef, veal and hard cheese. White Bourgogne goes with fish, shellfish and soft or hard cheese.', BIVB_BGN_AOC)
BU_WHITE_F = BU_G('white Bourgogne goes with fish, shellfish, onion tart and soft or hard cheese.', BIVB_BGN_AOC)
BU_PN = lambda src: {'text': 'Pinot Noir. A few Chardonnay, Pinot Blanc or Pinot Gris vines may stand among it, at most 15% of a plot.', 'src': [src]}
for _r in ('fr-gevrey-chambertin', 'fr-chambolle-musigny', 'fr-vosne-romanee', 'fr-pommard', 'fr-volnay'):
    C[_r] = {'checked': '2026-12-24', 'colour': 'Red only', 'grape': 'Pinot Noir', 'temp': RED_TEMP, 'glass': RED_GLASS, 'decant': BU_DEC, 'food': BU_RED_F, 'foods': ['meat', 'poultry', 'cheese']}
for _r in ('fr-nuits-saint-georges', 'fr-beaune'):
    C[_r] = {'checked': '2026-12-24', 'grape': 'Pinot Noir, Chardonnay', 'temp': BU_BOTH_T, 'glass': BU_BOTH_GL, 'decant': BU_DEC, 'food': BU_BOTH_F, 'foods': ['meat', 'seafood', 'cheese']}
for _r in ('fr-meursault', 'fr-puligny-montrachet'):
    C[_r] = {'checked': '2026-12-24', 'grape': 'Chardonnay, Pinot Noir', 'temp': WHITE_TEMP, 'glass': WHITE_GLASS, 'decant': BU_DEC, 'food': BU_WHITE_F, 'foods': ['seafood', 'cheese']}

C['fr-gevrey-chambertin'].update({
    'wine': 'Gevrey-Chambertin', 'say': SAY4('Gevrey-Chambertin', '/ʒəvʁɛ ʃɑ̃bɛʁtɛ̃/', 'zhuh-VRAY shahn-behr-TAN', 'Gevrey-Chambertin', 'Gevrey-Chambertin'),
    'taste': {'text': 'Lots of small red and black fruit, with power behind it.', 'src': [t5b.GE_IN, t5b.GE_CC]},
    'style': {'text': 'Dry red, ruby in colour and powerful, with dense but velvety tannins. Made to keep.', 'src': [t5b.GE_CC, t5b.GE_IN]},
    'grapes': BU_PN(t5b.GE_CC),
    'levels': {'text': 'Village wine and, one step up, Premier Cru from 26 named sites. Above them are 9 Grands Crus with names of their own, led by Chambertin.', 'src': [t5b.GE_IN, t5b.GE_CC]},
    'area': {'text': 'Two villages south of Dijon, Gevrey-Chambertin and Brochon, about 410 hectares. The vines stand on a limestone slope and on a wide fan of stones below a dry valley.', 'src': [t5b.GE_CC]},
    'age': {'text': 'Very well suited to keeping, says the rule book, and a few years bring out all its aroma. It gives no number of years.', 'src': [t5b.GE_CC]},
    'try': [{'id': 'fr-chambertin', 'why': 'The most famous Grand Cru of the village'}, {'id': 'fr-morey-saint-denis', 'why': 'The next village to the south'}, {'id': 'fr-fixin', 'why': 'A less known neighbour to the north'}],
    'producers': NO_TIERS8('Gevrey-Chambertin'),
})
C['fr-chambolle-musigny'].update({
    'wine': 'Chambolle-Musigny', 'say': SAY4('Chambolle-Musigny', '/ʃɑ̃bɔl myziɲi/', 'shahn-BOL moo-zee-NYEE', 'Chambolle-Musigny', 'Chambolle-Musigny'),
    'taste': {'text': 'Raspberry and candied strawberry, often with violet or forest floor.', 'src': [t5b.CH_CC, t5b.CH_IN]},
    'style': {'text': 'Dry red, bright ruby and round, with very fine tannins. Long known for its elegance. Premier Cru wines are firmer.', 'src': [t5b.CH_CC]},
    'grapes': BU_PN(t5b.CH_CC),
    'levels': {'text': 'Village wine and, one step up, Premier Cru from 24 named sites. Above them are two Grands Crus: Musigny and most of Bonnes-Mares.', 'src': [t5b.CH_IN, t5b.CH_CC]},
    'area': {'text': 'One village between Dijon and Nuits-Saint-Georges, about 150 hectares, 60 of them Premier Cru. Thin, stony, limey soils on a limestone slope.', 'src': [t5b.CH_CC]},
    'age': {'text': 'Good for keeping, says the rule book. It depends on the year and the site. No number of years is given.', 'src': [t5b.CH_CC]},
    'try': [{'id': 'fr-musigny', 'why': 'The great Grand Cru of the village'}, {'id': 'fr-volnay', 'why': 'Another red known for finesse, further south'}, {'id': 'fr-gevrey-chambertin', 'why': 'More power, just to the north'}],
    'producers': NO_TIERS8('Chambolle-Musigny'),
})
C['fr-vosne-romanee'].update({
    'wine': 'Vosne-Romanée', 'say': SAY4('Vosne-Romanée', '/von ʁɔmane/', 'vohn roh-mah-NAY', 'Vosne-Romanée', 'Vosne-Romanée'),
    'taste': {'text': 'Cherry and even peony. With age comes forest floor, and the finish is very long.', 'src': [t5b.VR_CC, t5b.VR_IN]},
    'style': {'text': 'Dry red, ruby in colour and above all elegant, with velvety tannins and a soft feel.', 'src': [t5b.VR_CC, t5b.VR_IN]},
    'grapes': BU_PN(t5b.VR_CC),
    'levels': {'text': 'Village wine and, one step up, Premier Cru from 14 named sites. Above them are 8 Grands Crus with names of their own, such as Romanée-Conti and Richebourg.', 'src': [t5b.VR_IN, t5b.VR_CC]},
    'area': {'text': 'Two villages just north of Nuits-Saint-Georges, Vosne-Romanée and Flagey-Echézeaux, about 155 hectares. Thin, stony soils over limestone, facing east.', 'src': [t5b.VR_CC]},
    'age': {'text': 'A wine to keep, which gains from several years in bottle, says the rule book. It gives no exact number.', 'src': [t5b.VR_CC, t5b.VR_IN]},
    'try': [{'id': 'fr-romanee-conti', 'why': 'The most famous Grand Cru of the village'}, {'id': 'fr-nuits-saint-georges', 'why': 'The southern neighbour, firmer'}, {'id': 'fr-chambolle-musigny', 'why': 'Another elegant red, to the north'}],
    'producers': NO_TIERS8('Vosne-Romanée'),
})
C['fr-nuits-saint-georges'].update({
    'wine': 'Nuits-Saint-Georges', 'colour': 'Red, with a little white (about 2%)', 'say': SAY4('Nuits-Saint-Georges', '/nɥi sɛ̃ ʒɔʁʒ/', 'nwee san ZHORZH', 'Nuits-Saint-Georges', 'Nuits-Saint-Georges'),
    'taste': {'text': 'Cherry, strawberry and blackcurrant when young. Later come leather, truffle and game.', 'src': [t5b.NU_CC, t5b.NU_IN]},
    'style': {'text': 'Dry red of a deep purple, rounder with age. Premier Cru reds are powerful, with a lot of tannin. The rare whites are balanced and full.', 'src': [t5b.NU_CC, t5b.NU_IN]},
    'grapes': {'text': 'Reds come from Pinot Noir. Whites come from Chardonnay and Pinot Blanc.', 'src': [t5b.NU_CC]},
    'levels': {'text': 'Village wine and, one step up, Premier Cru from 41 named sites. Nearly half of the vineyard is Premier Cru.', 'src': [t5b.NU_IN, t5b.NU_CC]},
    'area': {'text': 'Two villages south of Dijon, Nuits-Saint-Georges and Premeaux-Prissey, about 300 hectares. A limestone slope is cut in two by the valley of a small river, the Meuzin.', 'src': [t5b.NU_CC]},
    'age': {'text': 'Good for keeping, says the rule book. Premier Cru wines open slowly and stand a long time in bottle. No number of years is given.', 'src': [t5b.NU_CC]},
    'try': [{'id': 'fr-vosne-romanee', 'why': 'The northern neighbour, softer'}, {'id': 'fr-cote-de-nuits-villages', 'why': 'A simpler wine from the same slope'}, {'id': 'fr-pommard', 'why': 'Another firm red, south of Beaune'}],
    'producers': NO_TIERS8('Nuits-Saint-Georges'),
})
C['fr-beaune'].update({
    'wine': 'Beaune', 'colour': 'Red (about 85%) and white', 'say': SAY4('Beaune', '/bon/', 'bohn', 'Beaune', 'Beaune'),
    'taste': {'text': 'Reds of red fruit with a wild, animal note. Lively whites.', 'src': [t5b.BE_CC, t5b.BE_IN]},
    'style': {'text': 'Dry reds with some power on balanced tannins: some silky, others sterner. Dry whites, lively with some richness.', 'src': [t5b.BE_CC]},
    'grapes': {'text': 'Reds come from Pinot Noir. Whites come from Chardonnay and Pinot Blanc, with at most 10% Pinot Gris.', 'src': [t5b.BE_CC]},
    'levels': {'text': 'Village wine and, one step up, Premier Cru from 42 named sites.', 'src': [t5b.BE_IN, t5b.BE_CC]},
    'area': {'text': 'The slope right beside the town of Beaune, the old centre of the Burgundy wine trade, about 410 hectares. Limestone and marl, facing mostly east and south-east.', 'src': [t5b.BE_CC]},
    'age': {'text': 'Good for keeping, says the rule book; how long depends on the year and the site. It gives no number of years.', 'src': [t5b.BE_CC, t5b.BE_IN]},
    'try': [{'id': 'fr-pommard', 'why': 'The southern neighbour, darker and firmer'}, {'id': 'fr-savigny-les-beaune', 'why': 'A neighbour to the north'}, {'id': 'fr-cote-de-beaune-villages', 'why': 'A red from many villages of the same slope'}],
    'producers': NO_TIERS8('Beaune'),
})
C['fr-pommard'].update({
    'wine': 'Pommard', 'say': SAY4('Pommard', '/pɔmaʁ/', 'poh-MAR', 'Pommard', 'Pommard'),
    'taste': {'text': 'Blackberry, blueberry, redcurrant, cherry stone and ripe plum.', 'src': [t5b.PO_IN]},
    'style': {'text': 'Dry red, deep in colour and powerful. The frame is solid, with velvet and fruit around it.', 'src': [t5b.PO_CC, t5b.PO_IN]},
    'grapes': BU_PN(t5b.PO_CC),
    'levels': {'text': 'Village wine and, one step up, Premier Cru from 28 named sites.', 'src': [t5b.PO_IN, t5b.PO_CC]},
    'area': {'text': 'One village just south of Beaune, about 320 hectares, on two hills with a valley between them. Limestone, marl and a fan of stones.', 'src': [t5b.PO_CC]},
    'age': {'text': 'Keeps very well, says the rule book. It gives no number of years.', 'src': [t5b.PO_CC, t5b.PO_IN]},
    'try': [{'id': 'fr-volnay', 'why': 'The southern neighbour, known for finesse'}, {'id': 'fr-beaune', 'why': 'The northern neighbour, some of it silkier'}, {'id': 'fr-nuits-saint-georges', 'why': 'Another firm red, further north'}],
    'producers': NO_TIERS8('Pommard'),
})
C['fr-volnay'].update({
    'wine': 'Volnay', 'say': SAY4('Volnay', '/vɔlnɛ/', 'vol-NAY', 'Volnay,_C%C3%B4te-d%27Or', 'Volnay, Côte-d’Or'),
    'taste': {'text': 'Fresh fruit when young. With age come spice and game.', 'src': [t5b.VO_CC, t5b.VO_IN]},
    'style': {'text': 'Dry red, ruby in colour, known for its great finesse. Tannin and gentle acidity balance each other.', 'src': [t5b.VO_CC, t5b.VO_IN]},
    'grapes': BU_PN(t5b.VO_CC),
    'levels': {'text': 'Village wine and, one step up, Premier Cru from 29 named sites. About two thirds of the vineyard is Premier Cru.', 'src': [t5b.VO_IN, t5b.VO_CC]},
    'area': {'text': 'One village south of Beaune, with a small part of Meursault, about 210 hectares. Limestone and marl under a thin cover of clay and stones.', 'src': [t5b.VO_CC, t5b.VO_IN]},
    'age': {'text': 'About 10 years, and up to 20 for Premier Cru. It is also good young.', 'src': [t5b.VO_CC, t5b.VO_IN]},
    'try': [{'id': 'fr-pommard', 'why': 'The northern neighbour, darker and firmer'}, {'id': 'fr-monthelie', 'why': 'A small neighbour, less known'}, {'id': 'fr-chambolle-musigny', 'why': 'Another name for elegance, further north'}],
    'producers': NO_TIERS8('Volnay'),
})
C['fr-meursault'].update({
    'wine': 'Meursault', 'colour': 'White (about 98%) and red', 'say': SAY4('Meursault', '/mœʁso/', 'mur-SOH', 'Meursault', 'Meursault'),
    'taste': {'text': 'Toast and almond, soft and full, with a long finish.', 'src': [t5b.ME_CC, t5b.ME_IN]},
    'style': {'text': 'Dry white, mellow but lifted by the acidity a wine needs to age. The rare reds are fresh and fine, with black cherry.', 'src': [t5b.ME_CC, t5b.ME_IN]},
    'grapes': {'text': 'Whites come from Chardonnay and Pinot Blanc. Reds come from Pinot Noir. Since June 2026 growers may also try Aligoté, Melon, Sacy and César on small areas, under an agreement.', 'src': [t5b.ME_CC]},
    'levels': {'text': 'Village wine and, one step up, Premier Cru from 19 named sites. Perrières, Charmes and Genevrières have been famous since the 18th century.', 'src': [t5b.ME_IN, t5b.ME_CC]},
    'area': {'text': 'One village south of Beaune, about 400 hectares, 130 of them Premier Cru. Thin soils over marl and broken limestone.', 'src': [t5b.ME_CC]},
    'age': {'text': 'The whites keep well, thanks to their acidity, says the rule book. It depends on the year and the site. No number of years is given.', 'src': [t5b.ME_CC]},
    'try': [{'id': 'fr-puligny-montrachet', 'why': 'The southern neighbour, with lemongrass and honey'}, {'id': 'fr-pouilly-fuisse', 'why': 'Chardonnay from the south of Burgundy'}, {'id': 'fr-chablis', 'why': 'Chardonnay from the cool north'}],
    'producers': NO_TIERS8('Meursault'),
})
C['fr-puligny-montrachet'].update({
    'wine': 'Puligny-Montrachet', 'colour': 'White (about 99%) and red', 'say': SAY4('Puligny-Montrachet', '/pyliɲi mɔ̃ʁaʃɛ/', 'poo-lee-NYEE mohn-rah-SHAY', 'Puligny-Montrachet', 'Puligny-Montrachet'),
    'taste': {'text': 'Lemongrass, fern and spice over honey. With age come almond, toast and candied fruit.', 'src': [t5b.PU_CC, t5b.PU_IN]},
    'style': {'text': 'Dry white, pale with green glints, balanced, rich and fresh. The rare reds are fruity and supple.', 'src': [t5b.PU_CC]},
    'grapes': {'text': 'Whites come from Chardonnay and Pinot Blanc. Reds come from Pinot Noir, which covers about 1% of the vineyard.', 'src': [t5b.PU_CC]},
    'levels': {'text': 'Village wine and, one step up, Premier Cru from 17 named sites. Above them are 4 Grands Crus with names of their own: Montrachet, Chevalier-Montrachet, Bâtard-Montrachet and Bienvenues-Bâtard-Montrachet.', 'src': [t5b.PU_IN, t5b.PU_CC]},
    'area': {'text': 'One village south of Beaune, about 210 hectares, 120 of them Premier Cru, on a gentle limestone slope.', 'src': [t5b.PU_CC]},
    'age': {'text': 'It can be kept, says the rule book; how long depends on the year and the site. No number of years is given.', 'src': [t5b.PU_CC]},
    'try': [{'id': 'fr-montrachet', 'why': 'The most famous Grand Cru of the village'}, {'id': 'fr-meursault', 'why': 'The northern neighbour, with toast and almond'}, {'id': 'fr-saint-aubin', 'why': 'A less known neighbour'}],
    'producers': NO_TIERS8('Puligny-Montrachet'),
})

# ---------------------------------------------------------------- Tier 5, third nine: Italy (24 Dec 2026)
import t5_italy as t5i
S24 = lambda url, title, pub, tier='official': dict(S5(url, title, pub, tier), accessed='2026-12-24')
IT_WP = lambda page, name: S24(f'https://en.wikipedia.org/wiki/{page}', f'{name} (pronunciation)', 'Wikipedia (CC BY-SA 4.0)', 'reliable')
IT_SAY = lambda text, ipa, easy, page, name: [{'text': text, 'ipa': ipa, 'easy': easy, 'src': [IT_WP(page, name)]}]
IT_NOSAY = lambda text, page, name: [dict(x, src=[dict(s, accessed='2026-12-24') for s in x['src']]) for x in NOSAY3(text, page, name)]
TOS_B = S24('https://prodtrad.regione.toscana.it/spaw2/uploads/files/TOSCANA%20TERRA%20DI%20VINI%20WEB.pdf', 'Toscana, terra di vini (booklet, 2019, in Italian)', 'Regione Toscana')
SG_PL = S24('https://sangimignano.com/en/the-wine-of-san-gimignano', 'The wine of San Gimignano', 'Pro Loco San Gimignano (tourist office)')
LMR_AS = S24('https://www.visitlmr.it/en/vini/asti-docg', 'Asti DOCG', 'Ente Turismo Langhe Monferrato Roero')
VCON = S24('https://www.visitconegliano.it/en/conegliano/traditional-products/prosecco-docg-of-conegliano-and-valdobbiadene/', 'Prosecco DOCG of Conegliano and Valdobbiadene', 'Visit Conegliano (tourist office of the town)')
ITALIA = S24('https://www.italia.it/it/puglia/cosa-fare/itinerario-da-taranto-a-manduria', 'From Taranto to Manduria (in Italian)', 'Italia.it (national tourism site of Italy)')
SIC_V = S24('https://www.visitsicily.info/en/itinerario/western-sicily-wines/', 'Western Sicily wines', 'Regione Siciliana, Department of Tourism')
SIC_S = S24('https://stradavinomarsala.it/i-vini/', 'The wines (in Italian)', 'Strada del vino di Marsala')
IRP_V = S5('https://consorziovinidirpinia.it/vini/fiano-di-avellino-docg-vino/', 'Fiano di Avellino DOCG (in Italian)', 'Consorzio Tutela Vini d’Irpinia')
IRP_F = S5('https://consorziovinidirpinia.it/guide/abbinamenti-fiano-di-avellino-docg/', 'Fiano di Avellino: food pairings (in Italian)', 'Consorzio Tutela Vini d’Irpinia')
IT_OLD = lambda name, src='a Campania Region booklet whose list dates from 2003': {'tiers': [], 'note': f'Tiers not given: no official ranking of {name} estates exists. The names under “Producers to know” come from {src}, and are unranked.'}
IT_NOGL = lambda name: NA(f'Not available: no checked source gives a glass for {name}.')

C['it-bolgheri'] = {
    'checked': '2026-12-24', 'wine': 'Bolgheri', 'colour': 'Red, white and rosé', 'grape': 'Cabernet Sauvignon, Merlot, Cabernet Franc',
    'say': IT_SAY('Bolgheri', '/ˈbolgeri/ (Italian)', 'BOL-geh-ree', 'Bolgheri', 'Bolgheri'),
    'taste': {'text': 'The red is dry, full, robust and balanced, says the Tuscany Region. Its sources name no fruit. The whites are fine and delicate.', 'src': [TOS_B, t5i.BO]},
    'style': {'text': 'Best known for dry, full reds from French grapes grown near the Tuscan coast. Dry whites and rosé are made too.', 'src': [t5i.BO, TOS_B]},
    'grapes': {'text': 'Reds and rosé: Cabernet Sauvignon, Merlot and Cabernet Franc in any mix, with up to half Syrah or half Sangiovese. Whites: Vermentino, Sauvignon and Viognier.', 'src': [t5i.BO]},
    'levels': {'text': 'Bolgheri Rosso and, one step up, Superiore, aged for at least two years, one of them in oak. Bolgheri Sassicaia is a separate name.', 'src': [t5i.BO]},
    'area': {'text': 'One town, Castagneto Carducci, between the sea and hills of 250 to 400 metres. Mild and rather dry, with 27 kinds of soil on record.', 'src': [t5i.BO]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': RED_DECANT, 'age': NO_AGE9('Bolgheri'),
    'food': {'text': 'The red goes with white and red meat, and best of all with Florentine steak, says the Tuscany Region.', 'src': [TOS_B]}, 'foods': ['meat', 'poultry'],
    'try': [{'id': 'it-bolgheri-sassicaia', 'why': 'The famous single estate, now a name of its own'}, {'id': 'it-carmignano', 'why': 'Another Tuscan red with a share of Cabernet'}, {'id': 'it-vino-nobile-di-montepulciano', 'why': 'Tuscany’s local grape, Sangiovese, instead of French ones'}],
    'producers': NO_TIERS8('Bolgheri'),
}
C['it-vino-nobile-di-montepulciano'] = {
    'checked': '2026-12-24', 'wine': 'Vino Nobile di Montepulciano', 'colour': 'Red only', 'grape': 'Sangiovese',
    'say': IT_SAY('Montepulciano', '/ˌmontepulˈtʃaːno/ (Italian)', 'mon-teh-pool-CHAH-noh', 'Montepulciano', 'Montepulciano'),
    'taste': {'text': 'Sour cherry, violet and spice, with a dry, lasting finish and sometimes a touch of wood.', 'src': [t5i.VN, TOS_B]},
    'style': {'text': 'Dry red, ruby turning garnet with age. Firmly built and balanced, with tannin that you notice.', 'src': [t5i.VN]},
    'grapes': {'text': 'At least 70% Sangiovese, called Prugnolo Gentile here. The grape called Montepulciano is a different one.', 'src': [t5i.VN]},
    'levels': {'text': 'Vino Nobile is aged for at least two years, Riserva for three. Pieve, the newest type, is also aged for three and names a part of the area.', 'src': [t5i.VN]},
    'area': {'text': 'Hills of 250 to 600 metres around the town of Montepulciano, in the south-east of Tuscany.', 'src': [t5i.VN]},
    'temp': RED_TEMP, 'glass': RED_GLASS, 'decant': RED_DECANT,
    'age': {'text': 'Keeps well, says the rule book, thanks to its firm tannin. It gives no number of years.', 'src': [t5i.VN]},
    'food': {'text': 'Red meat, roasts and aged cheese, says the Tuscany Region.', 'src': [TOS_B]}, 'foods': ['meat', 'cheese'],
    'try': [{'id': 'it-rosso-di-montepulciano', 'why': 'The younger, simpler red from the same hills'}, {'id': 'it-brunello-di-montalcino', 'why': 'Pure Sangiovese, aged for longer'}, {'id': 'it-chianti-classico', 'why': 'Sangiovese from further north'}],
    'producers': IT_OLD('Vino Nobile di Montepulciano', 'the growers’ consortium’s tasting catalogue of 2024'),
}
C['it-vernaccia-di-san-gimignano'] = {
    'checked': '2026-12-24', 'wine': 'Vernaccia di San Gimignano', 'colour': 'White only', 'grape': 'Vernaccia di San Gimignano',
    'say': IT_SAY('San Gimignano', '/san dʒimiɲˈɲaːno/ (Italian)', 'san jee-mee-NYAH-noh', 'San_Gimignano', 'San Gimignano'),
    'taste': {'text': 'Delicate, with light fruit and flowers and often a taste of almond at the end. Age can bring mineral notes such as flint.', 'src': [t5i.VE, SG_PL]},
    'style': {'text': 'Dry white, straw yellow with golden glints that deepen with age. Balanced and savoury.', 'src': [t5i.VE]},
    'grapes': {'text': 'At least 85% Vernaccia di San Gimignano. Other white grapes may make up the rest, with at most 10% Sauvignon and Riesling.', 'src': [t5i.VE]},
    'levels': {'text': 'One name with the top Italian rank, DOCG. Riserva is aged for at least 11 months, then 3 more in bottle.', 'src': [t5i.VE]},
    'area': {'text': 'Hills around the town of San Gimignano, in the province of Siena, with vines at 70 to 500 metres.', 'src': [t5i.VE]},
    'temp': WHITE_TEMP, 'glass': WHITE_GLASS, 'decant': NO_DEC9('Vernaccia di San Gimignano'),
    'age': {'text': 'Can age, says the rule book, and gains mineral notes as it does. It gives no number of years.', 'src': [t5i.VE]},
    'food': {'text': 'Fish, white meat, vegetables, Tuscan ham and ribollita, a thick bread and vegetable soup. The Tuscany Region adds fried food, eggs, and fresh or medium-aged cheese.', 'src': [SG_PL, TOS_B]}, 'foods': ['seafood', 'poultry', 'veg', 'cheese'],
    'try': [{'id': 'it-chianti-classico', 'why': 'The red from the hills to the east'}, {'id': 'it-verdicchio-dei-castelli-di-jesi', 'why': 'Another dry white of central Italy'}, {'id': 'it-soave', 'why': 'A dry white from the north'}],
    'producers': NO_TIERS8('Vernaccia di San Gimignano'),
}
C['it-asti'] = {
    'checked': '2026-12-24', 'wine': 'Asti and Moscato d’Asti', 'colour': 'White, sparkling or lightly fizzy; a little rosé', 'grape': 'Moscato Bianco',
    'say': IT_SAY('Asti', '/ˈasti/ (Italian)', 'AH-stee', 'Asti', 'Asti'),
    'taste': {'text': 'Aromatic, fine and gently sweet, with the scent of the Moscato grape and of flowers.', 'src': [LMR_AS, t5i.AS]},
    'style': {'text': 'Asti is sparkling, from very dry to sweet, though sweet is the classic style. Moscato d’Asti is sweet, still or only lightly fizzy, and low in alcohol.', 'src': [t5i.AS]},
    'grapes': {'text': 'At least 97% Moscato Bianco. The rosé mixes it with 10 to 30% Brachetto.', 'src': [t5i.AS]},
    'levels': {'text': 'One name with the top Italian rank, DOCG, for two wines, Asti and Moscato d’Asti. There is also a late harvest wine, aged for at least a year.', 'src': [t5i.AS]},
    'area': {'text': 'Fifty-one towns in the provinces of Asti, Cuneo and Alessandria, in Piedmont. Vines stand at 150 to 600 metres, some on very steep slopes.', 'src': [t5i.AS]},
    'temp': {'text': '6–8 °C.', 'src': [LMR_AS]}, 'glass': {'text': 'A goblet, says the local tourist board.', 'src': [LMR_AS]},
    'decant': NO_DEC9('Asti'), 'age': NO_AGE9('Asti'),
    'food': {'text': 'Fresh or dry pastries, above all hazelnut cake and maize biscuits (paste di meliga).', 'src': [LMR_AS]}, 'foods': [],
    'try': [{'id': 'it-canelli', 'why': 'Moscato from the heart of the area, now a name of its own'}, {'id': 'it-brachetto-d-acqui', 'why': 'A sweet, fizzy red from next door'}, {'id': 'it-prosecco', 'why': 'A drier, less scented sparkling wine'}],
    'producers': NO_TIERS8('Asti'),
}
C['it-conegliano-valdobbiadene-prosecco'] = {
    'checked': '2026-12-24', 'wine': 'Conegliano Valdobbiadene Prosecco', 'colour': 'White, nearly always sparkling', 'grape': 'Glera',
    'say': [{'text': 'Conegliano', 'ipa': '/koneʎˈʎaːno/ (Italian)', 'easy': 'koh-neh-LYAH-noh', 'src': [IT_WP('Conegliano', 'Conegliano')]},
            {'text': 'Valdobbiadene', 'ipa': '/ˌvaldobˈbjaːdene/ (Italian)', 'easy': 'val-dohb-BYAH-deh-neh', 'src': [IT_WP('Valdobbiadene', 'Valdobbiadene')]}],
    'taste': {'text': 'White fruit, white and acacia flowers and a hint of citrus. Light, with lively acidity.', 'src': [t5i.CV, VCON]},
    'style': {'text': 'More than nine bottles in ten are sparkling, from very dry to fairly sweet. Lightly fizzy and still wines are made too.', 'src': [t5i.CV]},
    'grapes': {'text': 'At least 85% Glera. Old local grapes such as Verdiso, Bianchetta and Perera may join it.', 'src': [t5i.CV]},
    'levels': {'text': 'Superiore is the sparkling wine. Rive names one steep village site or hamlet. Superiore di Cartizze comes from a small hill area in Valdobbiadene.', 'src': [t5i.CV]},
    'area': {'text': 'Fifteen towns in the hills between Conegliano and Valdobbiadene, north of Venice. Rows often follow the curve of the slopes.', 'src': [t5i.CV]},
    'temp': SPARK_TEMP, 'glass': {'text': 'General guide for sparkling wine: a narrow glass such as a flute, which keeps the bubbles and aromas longer.', 'general': True, 'src': [BIVB_GLASS]},
    'decant': NO_DEC9('Conegliano Valdobbiadene'), 'age': NO_AGE9('Conegliano Valdobbiadene'),
    'food': {'text': 'Brut with fish and vegetable starters and seafood pasta. Extra Dry before a meal or with shellfish soup. Cartizze with desserts and small pastries.', 'src': [VCON]}, 'foods': ['seafood', 'pasta', 'veg'],
    'try': [{'id': 'it-prosecco', 'why': 'The much wider Prosecco area around these hills'}, {'id': 'it-asolo-prosecco', 'why': 'The other hill Prosecco, across the river Piave'}, {'id': 'it-franciacorta', 'why': 'A sparkling wine made in the bottle'}],
    'producers': NO_TIERS8('Conegliano Valdobbiadene Prosecco'),
}
C['it-greco-di-tufo'] = {
    'checked': '2026-12-24', 'wine': 'Greco di Tufo', 'colour': 'White, still or sparkling', 'grape': 'Greco',
    'say': IT_NOSAY('Greco di Tufo', 'Tufo', 'Tufo'),
    'taste': {'text': 'Intense, fine and fresh. The official documents name no fruit or flowers.', 'src': [t5i.GR]},
    'style': {'text': 'Dry white, straw yellow, fresh and balanced. A sparkling wine is made too, with a light scent of yeast.', 'src': [t5i.GR]},
    'grapes': {'text': 'At least 85% Greco. The rest may be Coda di Volpe Bianca.', 'src': [t5i.GR]},
    'levels': {'text': 'One name with the top Italian rank, DOCG. Riserva is aged for at least a year, and sparkling Riserva for three.', 'src': [t5i.GR]},
    'area': {'text': 'Eight hill villages in the province of Avellino, inland from Naples, on clay, sand and limestone.', 'src': [t5i.GR]},
    'temp': WHITE_TEMP, 'glass': WHITE_GLASS, 'decant': NO_DEC9('Greco di Tufo'), 'age': NO_AGE9('Greco di Tufo'),
    'food': NA('Not available: no checked official source gives food for Greco di Tufo.'), 'foods': [],
    'try': [{'id': 'it-fiano-di-avellino', 'why': 'The other great white of the same hills'}, {'id': 'it-taurasi', 'why': 'The red of the same hills'}, {'id': 'it-irpinia', 'why': 'Simpler wines from the wider area'}],
    'producers': IT_OLD('Greco di Tufo'),
}
C['it-fiano-di-avellino'] = {
    'checked': '2026-12-24', 'wine': 'Fiano di Avellino', 'colour': 'White, still or sparkling', 'grape': 'Fiano',
    'say': [{'text': 'Fiano', 'ipa': '/ˈfja.no/ (Italian)', 'easy': 'FYAH-noh', 'src': [dict(WIKT5('fiano'), accessed='2026-12-24')]},
            {'text': 'Avellino', 'ipa': '/avelˈliːno/ (Italian)', 'easy': 'ah-vel-LEE-noh', 'src': [IT_WP('Avellino', 'Avellino')]}],
    'taste': {'text': 'White-fleshed fruit, yellow flowers and toasted hazelnut, with a mineral note and a nutty finish.', 'src': [IRP_V]},
    'style': {'text': 'Dry white, fresh and balanced. Since 2025 there is also a sparkling wine, made in the bottle.', 'src': [t5i.FI]},
    'grapes': {'text': 'At least 85% Fiano. Greco, Coda di Volpe Bianca and Trebbiano Toscano may make up the rest.', 'src': [t5i.FI]},
    'levels': {'text': 'One name with the top Italian rank, DOCG. Riserva is aged for at least a year, and sparkling Riserva for three.', 'src': [t5i.FI]},
    'area': {'text': 'Hill villages around Avellino, inland from Naples. Lapio is the historic centre.', 'src': [t5i.FI]},
    'temp': {'text': '10–12 °C; 12–13 °C for a Riserva.', 'src': [IRP_F]}, 'glass': WHITE_GLASS, 'decant': NO_DEC9('Fiano di Avellino'),
    'age': {'text': '5 to 8 years for the basic wine, 10 to 15 or more for a Riserva, says the growers’ body. Notes of honey and beeswax come with time.', 'src': [IRP_V]},
    'food': {'text': 'Baked sea bass, grilled bream, spaghetti with clams, buffalo mozzarella and other fresh cheeses, and white meat.', 'src': [IRP_V, IRP_F]}, 'foods': ['seafood', 'pasta', 'cheese', 'poultry'],
    'try': [{'id': 'it-greco-di-tufo', 'why': 'The other great white of the same hills'}, {'id': 'it-taurasi', 'why': 'The red of the same hills'}, {'id': 'it-irpinia', 'why': 'Simpler wines from the wider area'}],
    'producers': IT_OLD('Fiano di Avellino'),
}
C['it-primitivo-di-manduria'] = {
    'checked': '2026-12-24', 'wine': 'Primitivo di Manduria', 'colour': 'Red only', 'grape': 'Primitivo',
    'say': IT_NOSAY('Primitivo di Manduria', 'Manduria', 'Manduria'),
    'taste': {'text': 'Intense and fruity, with a velvety feel. Riserva sometimes smells of plum.', 'src': [ITALIA, t5i.PR]},
    'style': {'text': 'Deep red, turning garnet with age. Dry or slightly sweet, and high in alcohol, at least 13.5%.', 'src': [t5i.PR, ITALIA]},
    'grapes': {'text': 'At least 85% Primitivo. Other red grapes of the area may make up the rest.', 'src': [t5i.PR]},
    'levels': {'text': 'Primitivo di Manduria and Riserva, aged for two years, at least nine months of them in wood. The sweet Dolce Naturale is a separate name.', 'src': [t5i.PR]},
    'area': {'text': 'Towns around Manduria, in the provinces of Taranto and Brindisi, from the Ionian coast inland, in the heel of Italy.', 'src': [t5i.PR]},
    'temp': RED_TEMP, 'glass': RED_GLASS, 'decant': RED_DECANT, 'age': NO_AGE9('Primitivo di Manduria'),
    'food': {'text': 'Local dishes and blue cheese. Pastries go with the sweeter version.', 'src': [ITALIA]}, 'foods': ['cheese'],
    'try': [{'id': 'it-primitivo-di-manduria-dolce-naturale', 'why': 'The sweet wine of the same area'}, {'id': 'it-gioia-del-colle', 'why': 'Primitivo from higher land further north'}, {'id': 'it-salice-salentino', 'why': 'The neighbour, from Negroamaro'}],
    'producers': NO_TIERS8('Primitivo di Manduria'),
}
C['it-marsala'] = {
    'checked': '2026-12-24', 'wine': 'Marsala', 'colour': 'Fortified: golden, amber or ruby', 'grape': 'Grillo, Catarratto, Inzolia',
    'say': IT_SAY('Marsala', '/marˈsaːla/ (Italian)', 'mar-SAH-lah', 'Marsala,_Sicily', 'Marsala, Sicily'),
    'taste': {'text': 'Superiore has an intense, lasting scent and is full and gently sweet. Vergine is very dry, with a deep, full scent.', 'src': [SIC_S]},
    'style': {'text': 'Strong wine with grape spirit added, aged in wood. Dry, medium or sweet, and golden, amber or ruby.', 'src': [t5i.MA]},
    'grapes': {'text': 'Golden and amber wines come from Grillo, Catarratto, Inzolia (Ansonica) and Damaschino. Ruby wines come mostly from Nero d’Avola, Perricone and Nerello Mascalese.', 'src': [t5i.MA]},
    'levels': {'text': 'By time in wood: Fine 1 year, Superiore 2, Superiore Riserva 4, Vergine 5, and Vergine Stravecchio or Riserva 10.', 'src': [t5i.MA]},
    'area': {'text': 'The province of Trapani, at the western tip of Sicily, without Alcamo and the islands of Pantelleria and Favignana.', 'src': [t5i.MA]},
    'temp': NO_TEMP8('Marsala'), 'glass': IT_NOGL('Marsala'), 'decant': NO_DEC9('Marsala'),
    'age': {'text': 'Very long-lived, says the rule book. It gives no number of years, and no time for an open bottle.', 'src': [t5i.MA]},
    'food': {'text': 'A wine for the end of a meal. The dry Vergine also works before a meal, with blue cheese, says the Sicily Region.', 'src': [SIC_V]}, 'foods': ['cheese'],
    'try': [{'id': 'pt-madeira', 'why': 'Another strong wine from an island, aged with warmth'}, {'id': 'it-pantelleria', 'why': 'Sweet Zibibbo from an island nearby'}, {'id': 'it-alcamo', 'why': 'Table wines from the same end of Sicily'}],
    'producers': IT_OLD('Marsala', 'a Sicily Region guide from 2023'),
}

# ---- Tier 5, fifth nine: New World (24 Dec 2026) ----
import t5_new_world as t5w
NVV_WIDE = lambda text, *src: {'text': f'General guide for Napa Valley Cabernet Sauvignon: {text}', 'general': True, 'src': [dict(NVV_CS, accessed='2026-12-24'), *src]}
NW_CAL = S24('https://discovercaliforniawines.com/wine-food/wine-101/', 'Wine 101', 'California Wines (Wine Institute)')
NW_CPN = S24('https://discovercaliforniawines.com/blog/california-pinot-noir-elegant-expressive-and-food-friendly/', 'California Pinot Noir: elegant, expressive and food-friendly', 'California Wines (Wine Institute)')
CAL_TEMP = {'text': 'General guide for California: 7–13 °C for whites, 13–16 °C for reds.', 'general': True, 'src': [NW_CAL]}
RRV_N = S24('https://russianrivervalley.org/about/neighborhoods/', 'Neighborhoods', 'Russian River Valley Winegrowers')
RRV_V = S24('https://russianrivervalley.org/about/varietals/', 'Varietals', 'Russian River Valley Winegrowers')
RRV_C = S24('https://russianrivervalley.org/about/climate/', 'Climate', 'Russian River Valley Winegrowers')
SCV24 = S24('https://sonomawine.com/appellations/', 'Appellations', 'Sonoma County Vintners')
SCT24 = S24('https://sonomacounty.com/articles/wine-guide-thanksgiving', 'Wine guide for Thanksgiving', 'Sonoma County Tourism')
SCW24 = S24('https://sonomawinegrape.org/a-closer-look-at-wine-cheese-pairings/', 'A closer look at wine and cheese pairings', 'Sonoma County Winegrowers')
OAK_VAR = S24('https://oakvillewinegrowers.com/Varietals', 'Varietals', 'Oakville Winegrowers')
RUT_A = S24('https://www.rutherforddust.org/about-2/', 'About', 'Rutherford Dust Society')
SLD_T, SLD_N = S24('https://stagsleapdistrict.com/terroir', 'Terroir', 'Stags Leap District Winegrowers'), S24('https://www.stagsleapdistrict.com/tasting_notes', 'Tasting notes, 2019 vintage', 'Stags Leap District Winegrowers')
SBC_S = S24('https://sbcountywines.com/portfolio_page/sta-rita-hills-2/', 'Sta. Rita Hills', 'Santa Barbara Vintners')
SBC_R = S24('https://sbcountywines.com/wp-content/uploads/2020/04/Winegrowing-Region-Roundup.pdf', 'Winegrowing region roundup', 'Santa Barbara Vintners')
VCA24 = S24('https://www.visitcalifornia.com/experience/santa-barbara-santa-rita-hills-wine-trail/', 'Santa Barbara: Santa Rita Hills Wine Trail', 'Visit California (state tourist board)')
SBC_P = S24('https://sbcountywines.com/your-holiday-pairing-playbook/', 'Your holiday pairing playbook', 'Santa Barbara Vintners')
WOFA24 = lambda path, title: S24(f'https://blog.winesofargentina.com/{path}/', title, 'Wines of Argentina')
LUJ_T = WOFA24('destacadas/rules-for-wine-temperature-guide', 'The new rules for wine temperature: a guide')
LUJ_F1, LUJ_F2 = WOFA24('news/malbec-at-the-table', 'Malbec at the table'), WOFA24('destacadas/malbec-a-partner-for-all-dishes', 'Malbec: a partner for all dishes')
LEY_P = S24('https://www.winesofchile.org/wine-regions-map/', 'Wine regions map', 'Wines of Chile')
LEY_S = S24('https://www.winesofchile.org/sauvignon-blanc-the-white-gold-of-chilean-winemaking/', 'Sauvignon Blanc, the white gold of Chilean winemaking', 'Wines of Chile')
RUG_P = lambda path, title: S24(f'https://winemakers.com.au/{path}/', title, 'Winemakers of Rutherglen')
RUG_M, RUG_T, RUG_D = RUG_P('muscat-of-rutherglen', 'Muscat of Rutherglen'), RUG_P('topaque-of-rutherglen', 'Topaque of Rutherglen'), RUG_P('durif-of-rutherglen', 'Durif of Rutherglen')
AU_SERVE = S24('https://www.australianwine.com/experience/articles/how-to-serve-wine-like-an-expert', 'How to serve wine like an expert', 'Wine Australia')
NW_NOSAY = lambda text, src: [{'text': text, 'na': 'Not available: no checked source gives a pronunciation.', 'src': [src]}]

C['us-russian-river-valley'] = {
    'checked': '2026-12-24', 'wine': 'Russian River Valley Pinot Noir and Chardonnay', 'colour': 'White and red', 'grape': 'Chardonnay, Pinot Noir',
    'say': NW_NOSAY('Russian River Valley', RRV_C),
    'taste': {'text': 'Pinot Noir: from cranberry, herbs and earth to deep black cherry and cola with baking spice.', 'src': [SCT24]},
    'style': {'text': 'Pinot Noir from light and herbal to dark and full. In Chardonnay, fresh acidity balances the richness that comes from oak. Warm days and cold nights keep the wines lively.', 'src': [SCT24, RRV_C, RRV_N]},
    'grapes': {'text': 'Chardonnay is about 42% of the harvest and Pinot Noir about 29%.', 'src': [RRV_V]},
    'levels': {'text': 'One official wine area (AVA). The growers divide it into six “neighborhoods”. Only one of them, Green Valley, is an AVA of its own. An AVA says where the grapes grew, not how good the wine is.', 'src': [RRV_N, AVA9]},
    'area': {'text': 'About 10 miles (16 km) from the Pacific, in Sonoma County. Fog can bring the temperature down by 35 to 40 °F (19 to 22 °C), and the season is long. Goldridge soil lies under three of the six neighborhoods.', 'src': [RRV_C, SCV24, RRV_N]},
    'temp': CAL_TEMP, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Russian River Valley wines'), 'age': NO_AGE9('the Russian River Valley'),
    'food': {'text': 'Pinot Noir with Gruyère, other hard cheeses and aged goat’s cheese. Chardonnay from Green Valley with turkey, even deep-fried.', 'src': [SCT24, SCW24]}, 'foods': ['poultry', 'cheese'],
    'try': [{'id': 'us-sta-rita-hills', 'why': 'The same two grapes, cooled by the sea further south'}, {'id': 'us-willamette-valley', 'why': 'Pinot noir from a cooler valley in Oregon'}, {'id': 'fr-volnay', 'why': 'Fine, silky Pinot Noir from Burgundy'}],
    'producers': NO_TIERS8('Russian River Valley'),
}
C['us-oakville'] = {
    'checked': '2026-12-24', 'wine': 'Oakville Cabernet Sauvignon', 'colour': 'Mostly red', 'grape': 'Cabernet Sauvignon, Sauvignon Blanc, Merlot',
    'say': NW_NOSAY('Oakville', OAK_VAR),
    'taste': {'text': 'Cabernet Sauvignon: ripe blackcurrant first, say the growers. Blackberry, black cherry, mint, dried herbs or cedar can join it, depending on where the vines stand.', 'src': [OAK_VAR]},
    'style': {'text': 'Three faces: ripe, powerful and lively wines from the valley floor, dark and mineral ones from the western hillside, and dusty ones with a hint of dried fruit from the east.', 'src': [t5w.OAK_V]},
    'grapes': {'text': 'Cabernet Sauvignon leads. Sauvignon Blanc, Merlot and Cabernet Franc follow.', 'src': [t5w.OAK_V]},
    'levels': {'text': 'One official wine area (AVA) inside the Napa Valley. An AVA says where the grapes grew, not how good the wine is.', 'src': [t5w.OAK_V, AVA9]},
    'area': {'text': 'A strip across the middle of the Napa Valley, at 130 to 1,000 feet (40 to 305 m). Gravelly soils lie in the west, heavier volcanic ones in the east. Fog in the evening and early morning keeps the wines fresh.', 'src': [t5w.OAK_V]},
    'temp': NVV_WIDE('16–20 °C (60–68 °F).'), 'glass': RED_GLASS, 'decant': NVV_WIDE('1–2 hours, above all for young, firm wines.'),
    'age': NVV_WIDE('10 to 20 years or more. The Oakville growers say that the tannin helps the wine to age, and give no number of years.', OAK_VAR),
    'food': NVV_WIDE('young wines with game or braised lamb; older ones with a simple roast, steak or aged cheese.'), 'foods': ['meat', 'cheese'],
    'try': [{'id': 'us-rutherford', 'why': 'The next area to the north, a little warmer'}, {'id': 'us-stags-leap-district', 'why': 'A softer Cabernet from the east side of the valley'}, {'id': 'fr-pauillac', 'why': 'Cabernet Sauvignon in Bordeaux'}],
    'producers': NO_TIERS8('Oakville'),
}
C['us-rutherford'] = {
    'checked': '2026-12-24', 'wine': 'Rutherford Cabernet Sauvignon', 'colour': 'Mostly red', 'grape': 'Cabernet Sauvignon, Merlot, Sauvignon Blanc',
    'say': NW_NOSAY('Rutherford', RUT_A),
    'taste': {'text': 'Cabernet Sauvignon: dense, ripe fruit with a fine, dusty feel that people here call “Rutherford dust”. Sauvignon Blanc: tropical fruit.', 'src': [t5w.RUT_V]},
    'style': {'text': 'Ripe, full reds with soft but clearly grainy tannins.', 'src': [t5w.RUT_V]},
    'grapes': {'text': 'Cabernet Sauvignon rules. Merlot and Sauvignon Blanc are grown too.', 'src': [t5w.RUT_V]},
    'levels': {'text': 'One official wine area (AVA) inside the Napa Valley. An AVA says where the grapes grew, not how good the wine is.', 'src': [t5w.RUT_V, AVA9]},
    'area': {'text': 'The heart of the Napa Valley: about 6 square miles (16 km²), at 155 to 500 feet (47 to 152 m). The soils are gravel, sand and loam washed down from the hills. The air cools quickly after sunset.', 'src': [RUT_A, t5w.RUT_V]},
    'temp': NVV_WIDE('16–20 °C (60–68 °F).'), 'glass': RED_GLASS, 'decant': NVV_WIDE('1–2 hours, above all for young, firm wines.'), 'age': NVV_WIDE('10 to 20 years or more. No figure for Rutherford alone was found.'),
    'food': NVV_WIDE('young wines with game or braised lamb; older ones with a simple roast, steak or aged cheese.'), 'foods': ['meat', 'cheese'],
    'try': [{'id': 'us-oakville', 'why': 'The next area to the south, a little cooler'}, {'id': 'us-napa-valley', 'why': 'The whole valley, with many styles'}, {'id': 'fr-saint-julien', 'why': 'Cabernet Sauvignon from Bordeaux'}],
    'producers': NO_TIERS8('Rutherford'),
}
C['us-stags-leap-district'] = {
    'checked': '2026-12-24', 'wine': 'Stags Leap District Cabernet Sauvignon', 'colour': 'Mostly red', 'grape': 'Cabernet Sauvignon, Merlot, Sauvignon Blanc',
    'say': NW_NOSAY('Stags Leap District', SLD_T),
    'taste': {'text': 'Cabernet Sauvignon: dark cherry, blackberry, blackcurrant and plum, with violet, cedar and baking spice.', 'src': [SLD_N]},
    'style': {'text': 'Known as “an iron fist in a velvet glove”: strong, but soft to the touch, with rich fruit and ripe, silky tannins.', 'src': [t5w.SLD_V, SLD_N]},
    'grapes': {'text': 'Cabernet Sauvignon leads by far. Merlot and Sauvignon Blanc are grown too.', 'src': [t5w.SLD_V]},
    'levels': {'text': 'One official wine area (AVA) inside the Napa Valley. An AVA says where the grapes grew, not how good the wine is.', 'src': [t5w.SLD_V, AVA9]},
    'area': {'text': 'A small place, about 1 mile wide and 3 miles long (1.6 by 5 km), under a wall of rock north of the town of Napa. The rocks give back the heat of the day; cool air from San Pablo Bay follows in the evening. Soils come from volcanoes and an old river.', 'src': [SLD_T]},
    'temp': NVV_WIDE('16–20 °C (60–68 °F).'), 'glass': RED_GLASS, 'decant': NVV_WIDE('1–2 hours, above all for young, firm wines.'),
    'age': NVV_WIDE('10 to 20 years or more. In the growers’ notes on their 2019 wines, one winery expects its own to age for at least ten more years.', SLD_N),
    'food': {'text': 'With their own Cabernets, wineries here suggest braised short rib risotto, baby back ribs, aubergine parmesan, or salmon glazed with maple and soy.', 'src': [SLD_N]}, 'foods': ['meat', 'pork', 'veg', 'seafood'],
    'try': [{'id': 'us-oakville', 'why': 'A firmer Cabernet from the middle of the valley'}, {'id': 'fr-margaux', 'why': 'The gentler side of Cabernet in Bordeaux'}, {'id': 'it-bolgheri', 'why': 'The same grapes on the coast of Tuscany'}],
    'producers': NO_TIERS8('Stags Leap District'),
}
C['us-sta-rita-hills'] = {
    'checked': '2026-12-24', 'wine': 'Sta. Rita Hills Pinot Noir and Chardonnay', 'colour': 'Red and white', 'grape': 'Pinot Noir, Chardonnay',
    'say': NW_NOSAY('Sta. Rita Hills (Sta. is short for Santa)', t5w.SRH_A),
    'taste': {'text': 'Pinot Noir: earthy, with dark fruit and berries. Some wines are fruitier, others closer to game.', 'src': [SBC_R]},
    'style': {'text': 'Balanced wines from a cool place. Vineyards side by side can give quite different wines, and some winemakers here aim for a lighter style.', 'src': [SBC_R, VCA24]},
    'grapes': {'text': 'Pinot Noir and Chardonnay are the hallmark. A little Syrah and Viognier is grown too.', 'src': [SBC_S, VCA24]},
    'levels': {'text': 'One official wine area (AVA) in Santa Barbara County. An AVA says where the grapes grew, not how good the wine is.', 'src': [SBC_S, AVA9]},
    'area': {'text': 'Two valleys that run from east to west and lie open to the Pacific. Mornings are foggy and a sea breeze blows in the afternoon. The soils were once sea bed, with chalky and limestone layers.', 'src': [SBC_R, SBC_S]},
    'temp': CAL_TEMP, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Sta. Rita Hills wines'), 'age': NO_AGE9('the Sta. Rita Hills'),
    'food': {'text': 'The county’s winegrowers serve the Pinot Noir with roast quail, figs and thyme. A wider guide to Californian Pinot Noir adds chicken, turkey, salmon, duck, pork and mushroom risotto.', 'src': [SBC_P, NW_CPN]}, 'foods': ['poultry', 'seafood', 'pork', 'veg'],
    'try': [{'id': 'us-russian-river-valley', 'why': 'The same two grapes, cooled by fog further north'}, {'id': 'nz-central-otago', 'why': 'Pinot Noir with more ripe fruit'}, {'id': 'fr-gevrey-chambertin', 'why': 'A firm, dark Pinot Noir from Burgundy'}],
    'producers': NO_TIERS8('Sta. Rita Hills'),
}
C['ar-lujan-de-cuyo'] = {
    'checked': '2026-12-24', 'wine': 'Luján de Cuyo Malbec', 'colour': 'Mostly red', 'grape': 'Malbec',
    'say': NW_NOSAY('Luján de Cuyo', LUJ_T),
    'taste': {'text': 'Malbec: ripe plum and other dark fruit, with violet and sweet spice.', 'src': [t5w.LUJ_A, LUJ_T]},
    'style': {'text': 'Ripe, velvety and broad, with good body and sweet tannins.', 'src': [t5w.LUJ_A, t5w.LUJ_B]},
    'grapes': {'text': 'Malbec made the name of this place, and has a D.O.C. of its own here.', 'src': [t5w.LUJ_A]},
    'levels': {'text': 'One registered area name (I.G.), with smaller ones inside it: Agrelo, Alto Agrelo, Las Compuertas and Vistalba. The stricter D.O.C. Luján de Cuyo, for Malbec, has a page of its own. An I.G. says where the grapes grew, not how good the wine is.', 'src': [t5w.LUJ_INV]},
    'area': {'text': 'High, dry land at the foot of the Andes, just south of the city of Mendoza, at about 800 to 1,100 m. Only about 250 mm of rain falls in a year.', 'src': [t5w.LUJ_B, t5w.LUJ_C]},
    'temp': {'text': '16–17 °C, says Wines of Argentina, for Malbec from Luján de Cuyo.', 'src': [LUJ_T]}, 'glass': RED_GLASS, 'decant': NO_DEC9('Luján de Cuyo Malbec'), 'age': NO_AGE9('Luján de Cuyo'),
    'food': {'text': 'For Malbec in general, Wines of Argentina suggests asado (Argentine barbecue), chorizo, roast red meat, ravioli and pizza. An old Malbec goes with Brie, Comté or Manchego.', 'general': True, 'src': [LUJ_F1, LUJ_F2]}, 'foods': ['meat', 'pork', 'pasta', 'cheese'],
    'try': [{'id': 'ar-valle-de-uco', 'why': 'Fresher Malbec from higher up'}, {'id': 'ar-mendoza', 'why': 'The whole province, with many styles'}, {'id': 'fr-cahors', 'why': 'Malbec in its French home'}],
    'producers': NO_TIERS8('Luján de Cuyo'),
}
C['cl-valle-de-leyda'] = {
    'checked': '2026-12-24', 'wine': 'Leyda Sauvignon Blanc and Pinot Noir', 'colour': 'White and red', 'grape': 'Sauvignon Blanc, Pinot Noir, Chardonnay',
    'say': NW_NOSAY('Leyda', t5w.LEY_R),
    'taste': {'text': 'A general description of Sauvignon Blanc from Chile: citrus and tropical fruit with fresh green notes. No description of Leyda alone was found.', 'src': [LEY_S]},
    'style': {'text': 'Whites with a mineral edge and very lively acidity. This describes the whole San Antonio Valley, of which Leyda is one of three main parts.', 'src': [t5w.LEY_R]},
    'grapes': {'text': 'In the San Antonio Valley as a whole, Sauvignon Blanc covers 1,008 ha, Pinot Noir 527 ha and Chardonnay 266 ha. Syrah comes next. No figures for Leyda alone were found.', 'src': [LEY_P]},
    'levels': {'text': 'An official wine area inside the San Antonio Valley, with two smaller ones inside it, San Juan and Santo Domingo. The name says where the grapes grew, not how good the wine is.', 'src': [CLD10]},
    'area': {'text': 'Steep hills near the coast. Vineyards in the San Antonio Valley lie only 3 to 14 km from the Pacific. The soils are thin and rocky.', 'src': [t5w.LEY_M, t5w.LEY_R]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Leyda wines'), 'age': NO_AGE9('Leyda'),
    'food': {'text': 'For Chilean Sauvignon Blanc in general: salads, seafood, ceviche, and empanadas filled with cheese or seafood.', 'general': True, 'src': [LEY_S]}, 'foods': ['seafood', 'veg', 'cheese'],
    'try': [{'id': 'cl-valle-de-casablanca', 'why': 'The next cool valley to the north'}, {'id': 'nz-marlborough', 'why': 'The world’s best-known cool Sauvignon Blanc'}, {'id': 'za-durbanville', 'why': 'Sauvignon Blanc cooled by another ocean breeze'}],
    'producers': NO_TIERS8('Leyda'),
}
C['au-rutherglen'] = {
    'checked': '2026-12-24', 'wine': 'Rutherglen Muscat, Topaque and Durif', 'colour': 'Sweet fortified wines and dry reds', 'grape': 'Muscat, Muscadelle, Durif',
    'say': NW_NOSAY('Rutherglen', RUG_M),
    'taste': {'text': 'Muscat: raisin, dried fig, roasted nuts, toffee and dark chocolate. Topaque: honey, toffee, malt and cold tea. Durif: cherry and dark fruit, violets, dark chocolate and leather.', 'src': [RUG_M, RUG_T, RUG_D]},
    'style': {'text': 'Muscat and Topaque are rich, sweet and strengthened with spirit; Topaque has about 18% alcohol. Durif is an inky, full, dry red with firm tannins.', 'src': [RUG_M, RUG_T, RUG_D]},
    'grapes': {'text': 'Shiraz leads (22%), then Durif (16%) and the red form of the small-berried Muscat (10%), in Wine Australia’s figures for 2025. Topaque is made from Muscadelle and used to be called Tokay.', 'src': [t5w.RUG_W, RUG_T]},
    'levels': {'text': 'Muscat comes in four steps by average age: Rutherglen (3 to 5 years), Classic (6 to 10), Grand (11 to 19) and Rare (20 or more). The area name itself says where the grapes grew, not how good the wine is.', 'src': [t5w.RUG_W]},
    'area': {'text': 'Inland Victoria, beside the Murray River. Summers are hot and the autumn is long and dry. Red loam over clay is the main soil.', 'src': [t5w.RUG_W]},
    'temp': {'text': 'Topaque at room temperature or over ice; Muscat may be poured over ice before a meal. Durif at about 16 °C.', 'src': [RUG_T, RUG_M, RUG_D]},
    'glass': {'text': 'Muscat: a large glass, say the winemakers, not a tiny one. No advice for the reds was found.', 'src': [RUG_M]},
    'decant': {'text': 'General guide from Wine Australia: 30 to 60 minutes; young, big reds gain the most, so taste first. It says nothing on Muscat or Topaque.', 'general': True, 'src': [AU_SERVE]},
    'age': {'text': 'Muscat and Topaque are ready to drink now, say the winemakers: the ageing is done before they are sold. Durif keeps for up to 10 years.', 'src': [RUG_M, RUG_T, RUG_D]},
    'food': {'text': 'Durif with grilled or roast beef, lamb, game and aged cheese. Muscat with nuts, fruit desserts and cheese; the older ones with chocolate or coffee.', 'src': [RUG_D, RUG_M]}, 'foods': ['meat', 'cheese'],
    'try': [{'id': 'pt-madeira', 'why': 'Another strengthened wine that ages for decades'}, {'id': 'es-jerez-xeres-sherry', 'why': 'Strengthened wines from very dry to very sweet'}, {'id': 'it-marsala', 'why': 'Sicily’s strengthened wine'}],
    'producers': NO_TIERS8('Rutherglen'),
}
C['za-durbanville'] = {
    'checked': '2026-12-24', 'wine': 'Durbanville Sauvignon Blanc and Pinotage', 'colour': 'White and red', 'grape': 'Sauvignon Blanc, Pinotage',
    'say': NW_NOSAY('Durbanville', t5w.DUR_H),
    'taste': {'text': 'Sauvignon Blanc: tropical fruit, citrus and passion fruit, says the cellarmaster of De Grendel, a farm in the valley.', 'src': [t5w.WOSA_SB]},
    'style': {'text': 'The valley speaks of the “gentle nature” of its Sauvignon Blanc and Pinotage. The sea keeps the ripening slow and even.', 'src': [t5w.DUR_B, t5w.WOSA_SB]},
    'grapes': {'text': 'Sauvignon Blanc and Pinotage are the valley’s greatest successes. Chardonnay, Merlot and Cabernet Sauvignon are grown too.', 'src': [t5w.DUR_B, t5w.WOSA_W]},
    'levels': {'text': 'A ward, the smallest kind of official wine area, inside the district of Cape Town. The name says where the grapes grew, not how good the wine is.', 'src': [t5w.WOSA_W]},
    'area': {'text': 'The rolling Tygerberg Hills, about 20 minutes by car from Cape Town, with some vineyards up to 380 m. Sea breezes and night mist from the Atlantic keep them cool.', 'src': [t5w.DUR_H, t5w.WOSA_W]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Durbanville wines'),
    'age': {'text': 'A good Sauvignon Blanc goes on drinking well for five to ten years, says the winemaker of Nitida, a farm in the valley. No figure for the reds was found.', 'src': [t5w.WOSA_SB]},
    'food': {'text': 'Nitida, a farm in the valley, suggests seared scallops with a lemon pepper sauce for its Sauvignon Blanc, and roast duck for its oaked blend of Semillon and Sauvignon Blanc.', 'src': [t5w.WOSA_SB]}, 'foods': ['seafood', 'poultry'],
    'try': [{'id': 'za-constantia', 'why': 'Another cool part of Cape Town, known for white wine'}, {'id': 'cl-valle-de-leyda', 'why': 'Sauvignon Blanc from hills beside the Pacific'}, {'id': 'za-stellenbosch', 'why': 'For South Africa’s classic reds'}],
    'producers': NO_TIERS8('Durbanville'),
}

# ---------------------------------------------------------------- Tier 5, second list, group 1: southern hemisphere (25 Dec 2026)
import t5_south2 as t5s
S25 = lambda url, title, pub, tier='official': dict(S5(url, title, pub, tier), accessed='2026-12-25')
WCH = lambda path, title: S25(f'https://www.winesofchile.org/{path}/', title, 'Wines of Chile')
CL_DIET = WCH('chilean-wine-and-mediterranean-diet-an-encounter-of-flavors-for-a-healthy-lifestyle', 'Chilean wine and Mediterranean diet')
CL_BRAND = S25('https://www.marcachile.cl/en/tipos-de-vino-en-chile/', 'Types of wine in Chile', 'Marca Chile (national brand office)')
WOFA25 = lambda path, title: S25(f'https://blog.winesofargentina.com/destacadas/{path}/', title, 'Wines of Argentina')
CAF_T, CAF_G = WOFA25('a-week-to-show-you-why-torrontes-is-great-all-year-round', 'Why Torrontés is great all year round (4 October 2021)'), WOFA25('rules-for-wine-temperature-guide', 'The new rules for wine temperature: a guide')
CAF_I = S25('https://www.argentina.gob.ar/sites/default/files/2022/04/i.g._y_d.o.c._de_la_republica_argentina.pdf', 'Indicaciones Geográficas y Denominaciones de Origen (in Spanish)', 'Instituto Nacional de Vitivinicultura (INV)')
AU_SHZ = S25('https://wineaustralia.com/discover-australian-wine/shiraz', 'Shiraz', 'Wine Australia')
AU_FOOD = S25('https://www.australianwine.com/experience/articles/5-steps-to-pairing-food-with-wine', '5 steps to pairing food with wine', 'Wine Australia')
AU_FISH = S25('https://www.australianwine.com/experience/articles/great-australian-wines-for-your-festive-seafood', 'Great Australian wines for your festive seafood', 'Wine Australia')
NZ_MC = S25('https://www.nzwine.com/en/winestyles/merlot-cabernet/', 'New Zealand Merlot and Cabernet Sauvignon blends', 'New Zealand Winegrowers')
GEN25 = lambda text, *src: {'text': text, 'general': True, 'src': list(src)}
ZA_TEMP = GEN25('General guide for South African wine: sparkling 6–10 °C, light whites 7–10 °C, fuller whites 10–13 °C, medium and full reds 15–18 °C.', t5s.WINE_WISE)
AU_TEMP = GEN25('General guide from Wine Australia: whites 7–14 °C, light reds 12–17 °C, full reds 17–21 °C.', AU_SERVE)
AU_DEC = GEN25('General guide from Wine Australia: 30 to 60 minutes; young, big reds gain the most, so taste first.', AU_SERVE)
CAF_TYP = S5('https://datos.magyp.gob.ar/dataset/superficie-implantada-con-vinedos-republica-argentina', 'Superficie con viñedos 2025 (vineyard area by variety, department and locality)', 'Instituto Nacional de Vitivinicultura (INV), Argentina')
WO_DIST = 'An official wine area of the size called a district{}. The name says where the grapes grew, not how good the wine is.'

C['za-franschhoek-valley-franschhoek'] = {
    'checked': '2026-12-25', 'wine': 'Franschhoek Semillon, Chardonnay and Cabernet Sauvignon', 'colour': 'White and red', 'grape': 'Semillon, Chardonnay, Cabernet Sauvignon',
    'say': NW_NOSAY('Franschhoek', t5s.WINELANDS),
    'taste': {'text': 'Semillon: beeswax and a little lemon, with honey as it grows older.', 'src': [t5s.FRA_V]},
    'style': {'text': 'Semillon is dense and silky. Wines made without oak are lean when young; oak makes them waxier and softer. Grapes can be fully ripe here at 10.5 to 12% alcohol, so some wines are light.', 'src': [t5s.FRA_V, t5s.FRA_S, t5s.FRA_T]},
    'grapes': {'text': 'Cabernet Sauvignon is the most planted grape, then Syrah, Merlot, Sauvignon Blanc and Chardonnay. Semillon, the old speciality, covers only about 74 of about 1,200 ha.', 'src': [t5s.FRA_V]},
    'levels': {'text': WO_DIST.format(', inside the Coastal Region'), 'src': [t5s.WINELANDS]},
    'area': {'text': 'A valley closed in by high mountains on three sides. It gets a good deal of rain, and the nights can be up to 15 °C cooler than the days.', 'src': [t5s.WINELANDS, t5s.FRA_T]},
    'temp': ZA_TEMP, 'glass': MIX_GLASS9, 'decant': p4_gaps.ZA_AIR,
    'age': {'text': 'Many Semillons are only getting into their stride at ten years, says Wines of South Africa. No figure for the reds was found.', 'src': [t5s.FRA_V]},
    'food': {'text': 'Wines of South Africa suggests Franschhoek Semillon with salmon trout from the valley, stuffed and rolled, with a green olive dressing.', 'src': [t5s.FRA_R]}, 'foods': ['seafood'],
    'try': [{'id': 'au-hunter-valley', 'why': 'Semillon that also changes a lot with age'}, {'id': 'za-stellenbosch', 'why': 'Cabernet Sauvignon from the big wine area next door'}, {'id': 'fr-pessac-leognan', 'why': 'Semillon and Cabernet Sauvignon at home in Bordeaux'}],
    'producers': NO_TIERS8('Franschhoek'),
}
C['za-tulbagh'] = {
    'checked': '2026-12-25', 'wine': 'Tulbagh Cap Classique, Shiraz and Chenin Blanc', 'colour': 'Sparkling, white and red', 'grape': 'Chenin Blanc, Shiraz',
    'say': NW_NOSAY('Tulbagh', t5s.TUL_A),
    'taste': GEN25('General guide for South African Shiraz: blackberry, black cherry, plum and black pepper. No description of Tulbagh alone was found.', t5s.WINE_WISE),
    'style': {'text': 'Big, dry reds that stay fresh, because the grapes keep plenty of acidity. The same freshness suits Cap Classique, South Africa’s sparkling wine made in the bottle.', 'src': [t5s.TUL_A]},
    'grapes': {'text': 'Chenin Blanc is the most planted grape and Shiraz comes second. Grapes from the Mediterranean ripen easily here.', 'src': [t5s.TUL_A]},
    'levels': {'text': WO_DIST.format(', inside the Coastal Region'), 'src': [t5s.TUL_A, t5s.WINELANDS]},
    'area': {'text': 'A valley with mountains around it like a horseshoe. They hold the cold night air in, so hot days are followed by cool nights. The ground is rocky.', 'src': [t5s.WINELANDS, t5s.TUL_A]},
    'temp': ZA_TEMP, 'glass': MIX_GLASS9, 'decant': p4_gaps.ZA_AIR, 'age': NO_AGE9('Tulbagh'),
    'food': GEN25('General guide for South African wine: Shiraz with smoky pork ribs and sausages from the braai (barbecue), grilled vegetables, aged Gouda or blue cheese. Sparkling wine goes with many kinds of meal.', t5s.WINE_WISE), 'foods': ['pork', 'veg', 'cheese'],
    'try': [{'id': 'za-swartland', 'why': 'More Shiraz and Chenin Blanc, from old dry vineyards'}, {'id': 'za-robertson', 'why': 'Another inland valley known for sparkling wine'}, {'id': 'fr-vouvray', 'why': 'Chenin Blanc at home in the Loire, still and sparkling'}],
    'producers': NO_TIERS8('Tulbagh'),
}
C['za-darling'] = {
    'checked': '2026-12-25', 'wine': 'Darling Sauvignon Blanc', 'colour': 'White and red', 'grape': 'Sauvignon Blanc, Shiraz, Cinsault',
    'say': NW_NOSAY('Darling', t5s.DAR_A),
    'taste': {'text': 'Sauvignon Blanc: a natural salty taste and a stony, mineral side.', 'src': [t5s.DAR_A]},
    'style': {'text': 'Fresh whites with a trace of sea salt. Reds are made too, and some growers think that grapes from the Rhône suit the land well.', 'src': [t5s.DAR_A]},
    'grapes': {'text': 'Sauvignon Blanc made the name. Chardonnay, Merlot, Shiraz and Cinsault are grown too.', 'src': [t5s.DAR_A, t5s.WINELANDS]},
    'levels': {'text': WO_DIST.format(', with one smaller ward inside it, Groenekloof'), 'src': [t5s.DAR_A, t5s.WINELANDS]},
    'area': {'text': 'Farmland on the West Coast, about 75 km north of Cape Town. The Atlantic is only a few kilometres away, and summer evenings can be as cool as 10 °C.', 'src': [t5s.DAR_A]},
    'temp': ZA_TEMP, 'glass': MIX_GLASS9, 'decant': p4_gaps.ZA_AIR, 'age': NO_AGE9('Darling'),
    'food': GEN25('General guide for South African Sauvignon Blanc: made for seafood, and good with goat’s cheese, green salad, chicken and pork.', t5s.WINE_WISE), 'foods': ['seafood', 'cheese', 'veg', 'poultry', 'pork'],
    'try': [{'id': 'za-durbanville', 'why': 'Sauvignon Blanc from hills nearer to Cape Town'}, {'id': 'za-constantia', 'why': 'Another cool place by the sea'}, {'id': 'cl-valle-de-leyda', 'why': 'Sauvignon Blanc from the coast of Chile'}],
    'producers': NO_TIERS8('Darling'),
}
C['au-heathcote'] = {
    'checked': '2026-12-25', 'wine': 'Heathcote Shiraz', 'colour': 'Mostly red', 'grape': 'Shiraz, Cabernet Sauvignon',
    'say': NW_NOSAY('Heathcote', t5s.HEA_A),
    'taste': {'text': 'Shiraz: rich dark fruit and spice, with a note like iron. Cabernet Sauvignon: blackberry, sometimes eucalyptus.', 'src': [AU_SHZ, t5s.HEA_W]},
    'style': {'text': 'Shiraz as dark as ink, medium to full in body, deep and rich.', 'src': [t5s.HEA_W, AU_SHZ]},
    'grapes': {'text': 'Shiraz leads by far: 49% of the 2025 harvest. Chardonnay follows with 19%, then Cabernet Sauvignon and Grenache with 6% each. Red grapes cover 84% of the vineyard.', 'src': [t5s.HEA_N]},
    'levels': {'text': 'One registered wine region, inside the zone Central Victoria. The name says where the grapes grew, not how good the wine is.', 'src': [GIR10]},
    'area': {'text': 'Less than two hours north of Melbourne. The deep red soil is very old and holds water well, and a cool wind blows from the south.', 'src': [t5s.HEA_R, t5s.HEA_A]},
    'temp': AU_TEMP, 'glass': RED_GLASS, 'decant': AU_DEC,
    'age': {'text': 'Many years, says Wine Australia, for both the Shiraz and the Cabernet Sauvignon. It gives no number.', 'src': [t5s.HEA_W]},
    'food': GEN25('For Australian Shiraz in general: cold cuts, grilled or roast lamb, beef and game, stews, and firm, aged cheese.', AU_SHZ), 'foods': ['meat', 'pork', 'cheese'],
    'try': [{'id': 'au-barossa-valley', 'why': 'Shiraz that is fuller and richer still'}, {'id': 'au-great-southern', 'why': 'A cooler, more peppery Shiraz'}, {'id': 'fr-cornas', 'why': 'Dark Syrah, the same grape, from the Rhône'}],
    'producers': NO_TIERS8('Heathcote'),
}
C['au-great-southern'] = {
    'checked': '2026-12-25', 'wine': 'Great Southern Riesling, Shiraz and Cabernet Sauvignon', 'colour': 'White and red', 'grape': 'Shiraz, Cabernet Sauvignon, Riesling',
    'say': NW_NOSAY('Great Southern', t5s.GRS_W),
    'taste': {'text': 'Riesling: lime, lemon, green apple and white flowers. Shiraz: black cherry, plum, pepper and liquorice. Cabernet Sauvignon: blackcurrant, mulberry and bay leaf.', 'src': [t5s.GRS_G]},
    'style': {'text': 'Riesling is lean and crisp when young. Shiraz is silky and medium in body. Cabernet Sauvignon is firm and rewards patience.', 'src': [t5s.GRS_W, t5s.GRS_G]},
    'grapes': {'text': 'In the 2025 harvest: Shiraz 31%, Cabernet Sauvignon 18%, Chardonnay 13%, Sauvignon Blanc 11% and Riesling 8%. Riesling is a small part, but one of the region’s best-known wines.', 'src': [t5s.GRS_N, t5s.GRS_W]},
    'levels': {'text': 'One registered wine region with five smaller ones inside it: Albany, Denmark, Frankland River, Mount Barker and Porongurup. The name says where the grapes grew, not how good the wine is.', 'src': [t5s.GRS_G, GIR10]},
    'area': {'text': 'The far south of Western Australia: the country’s largest wine region, and the coolest in the state. Some vineyards are near the sea, others inland and higher.', 'src': [t5s.GRS_A, t5s.GRS_G]},
    'temp': AU_TEMP, 'glass': MIX_GLASS9, 'decant': AU_DEC,
    'age': {'text': 'Riesling seldom reaches its peak in less than ten years. Cabernet Sauvignon is long-lived; no number of years is given for it.', 'src': [t5s.GRS_W, t5s.GRS_G]},
    'food': GEN25('For Australian wine in general: Riesling with grilled prawns or a seafood platter; Shiraz and Cabernet Sauvignon with barbecued red meat or a casserole.', AU_FISH, AU_FOOD), 'foods': ['seafood', 'meat'],
    'try': [{'id': 'au-clare-valley', 'why': 'Another famous dry Australian Riesling'}, {'id': 'au-margaret-river', 'why': 'Fuller Cabernet Sauvignon from the same state'}, {'id': 'de-rheingau', 'why': 'Riesling in one of its German homes'}],
    'producers': NO_TIERS8('Great Southern'),
}
C['nz-waiheke-island'] = {
    'checked': '2026-12-25', 'wine': 'Waiheke Island Syrah and Cabernet blends', 'colour': 'Mostly red', 'grape': 'Cabernet Sauvignon, Merlot, Syrah',
    'say': NW_NOSAY('Waiheke Island', t5s.WAI_H),
    'taste': {'text': 'Syrah: flowers and spice, with bramble fruit and pepper. Chardonnay: fresh citrus.', 'src': [t5s.WAI_G, t5s.NZ_SY]},
    'style': {'text': 'Cabernet Sauvignon gives dark, firm reds, usually blended with Merlot, Cabernet Franc or Petit Verdot. Syrah is fine and elegant, in the manner of the northern Rhône. Chardonnay is lightly oaked.', 'src': [t5s.WAI_G]},
    'grapes': {'text': 'Blends led by Cabernet Sauvignon made the name, and later some growers turned to Syrah. Merlot, Chardonnay, Montepulciano and Viognier are grown too. No figures for the island alone were found.', 'src': [t5s.WAI_H, t5s.WAI_G]},
    'levels': {'text': 'A registered wine area inside a bigger one, Auckland. The name says where the grapes grew, not how good the wine is.', 'src': [s3.IPNZ]},
    'area': {'text': 'An island close to Auckland, with the sea on every side. The soil is mostly stiff clay from very old rock.', 'src': [t5s.WAI_C, t5s.WAI_S]},
    'temp': GEN25('General guide for New Zealand blends of Merlot and Cabernet Sauvignon: 17 °C. No figure for Waiheke alone was found.', NZ_MC), 'glass': RED_GLASS, 'decant': NO_DEC9('Waiheke Island wines'),
    'age': {'text': 'Cabernet blends are best kept for more than 5 years. Many Syrahs are made to open within 2 to 3 years, but all improve for 5 years or more. Chardonnay is at its best at 2 to 6 years.', 'src': [t5s.WAI_G]},
    'food': GEN25('For New Zealand wine in general: Syrah with Peking duck, barbecued meat, pizza or bolognese; Merlot and Cabernet blends with red meat, game, winter casseroles and strong cheese.', t5s.NZ_SY, NZ_MC), 'foods': ['meat', 'poultry', 'pasta', 'cheese'],
    'try': [{'id': 'nz-gimblett-gravels', 'why': 'The same red grapes on hot, dry gravel'}, {'id': 'nz-hawke-s-bay', 'why': 'New Zealand’s bigger home of red blends and Syrah'}, {'id': 'fr-saint-joseph', 'why': 'Peppery Syrah from the northern Rhône'}],
    'producers': NO_TIERS8('Waiheke Island'),
}
C['cl-valle-del-maule'] = {
    'checked': '2026-12-25', 'wine': 'Maule Carignan, País and Cabernet Sauvignon', 'colour': 'Mostly red', 'grape': 'Cabernet Sauvignon, País, Carignan',
    'say': NW_NOSAY('Valle del Maule', t5s.CL_REG),
    'taste': {'text': 'Carménère: full of spice and black pepper. For Carignan and País no checked official source describes the taste.', 'src': [t5s.CL_REG]},
    'style': {'text': 'Old bush vines of Carignan bring colour, body and above all freshness to the red blends. País comes from old vineyards too, often made by small producers.', 'src': [t5s.MAU_V, t5s.MAU_T]},
    'grapes': {'text': 'Cabernet Sauvignon leads with 10,568 ha, then País with 5,991. Merlot, Sauvignon Blanc and Carménère follow. Carignan covers only 726 ha. The figures carry no year.', 'src': [t5s.CL_MAP]},
    'levels': {'text': 'An official wine area inside the Central Valley, with three smaller ones inside it: Claro, Loncomilla and Tutuvén. The name says where the grapes grew, not how good the wine is.', 'src': [CLD10]},
    'area': {'text': 'Chile’s largest wine region, and one of its most varied. Days are warm and Mediterranean; a cold wind from the Andes blows at night. Many old vineyards are never watered.', 'src': [t5s.CL_REG]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Maule wines'), 'age': NO_AGE9('Maule'),
    'food': GEN25('For Chilean wine in general: Cabernet Sauvignon with lamb and rosemary, and Carménère with grilled salmon. Maule itself is known for marinated ribs, hams and sausages.', CL_DIET, t5s.MAU_F), 'foods': ['meat', 'seafood', 'pork'],
    'try': [{'id': 'cl-valle-del-itata', 'why': 'More old vines without watering, further south'}, {'id': 'cl-valle-del-maipo', 'why': 'Chile’s best-known Cabernet Sauvignon'}, {'id': 'es-priorat', 'why': 'Old Carignan vines in Spain'}],
    'producers': NO_TIERS8('Maule'),
}
C['cl-valle-del-aconcagua'] = {
    'checked': '2026-12-25', 'wine': 'Aconcagua Cabernet Sauvignon, Carménère and Syrah', 'colour': 'Red and white', 'grape': 'Cabernet Sauvignon, Carménère, Syrah',
    'say': NW_NOSAY('Valle del Aconcagua', t5s.CL_REG),
    'taste': GEN25('General guide for Chilean reds: Cabernet Sauvignon smells of blackcurrant and often eucalyptus, Carménère of berries. From the coast of Aconcagua, Sauvignon Blanc is fresh and mineral.', CL_BRAND, t5s.ACO_T),
    'style': {'text': 'Two faces: red wines from the warm land inland, and fresh whites and Pinot Noir from the coast.', 'src': [t5s.CL_REG, t5s.ACO_T]},
    'grapes': {'text': 'Cabernet Sauvignon leads with 402 ha, then Carménère with 219, Sauvignon Blanc 202, Syrah 189, Chardonnay 171 and Pinot Noir 154. The figures carry no year.', 'src': [t5s.CL_MAP]},
    'levels': {'text': 'An official wine area with nine smaller ones inside it, such as Panquehue, San Felipe and Quillota. The name says where the grapes grew, not how good the wine is.', 'src': [CLD10]},
    'area': {'text': 'A valley that follows the Aconcagua River from the Andes to the Pacific. Mornings are cool, afternoons are hot, and a cold wind comes up along the river. Little rain falls.', 'src': [t5s.CL_REG, t5s.ACO_T]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Aconcagua wines'), 'age': NO_AGE9('Aconcagua'),
    'food': GEN25('For Chilean wine in general: Cabernet Sauvignon with lamb and rosemary, Carménère with grilled salmon, and Sauvignon Blanc from the coast with ceviche.', CL_DIET), 'foods': ['meat', 'seafood'],
    'try': [{'id': 'cl-valle-del-maipo', 'why': 'Cabernet Sauvignon from just south of here'}, {'id': 'cl-valle-de-colchagua', 'why': 'More ripe Chilean reds, Carménère among them'}, {'id': 'cl-valle-de-casablanca', 'why': 'For cool whites near the Pacific'}],
    'producers': NO_TIERS8('Aconcagua'),
}
C['ar-cafayate'] = {
    'checked': '2026-12-25', 'wine': 'Cafayate Torrontés and Malbec', 'colour': 'White and red', 'grape': 'Malbec, Torrontés Riojano, Cabernet Sauvignon',
    'say': NW_NOSAY('Cafayate', t5s.CAF_V),
    'taste': {'text': 'Torrontés: orange blossom, rose and citrus. Cabernet Sauvignon from these valleys often has a note of green pepper.', 'src': [CAF_T, t5s.CAF_V]},
    'style': {'text': 'Torrontés is dry and very scented; Wines of Argentina counts Cafayate’s among the most expressive. The reds were strong and rustic; newer ones are fresher and more elegant.', 'src': [CAF_T, t5s.CAF_V]},
    'grapes': {'text': 'Malbec covers about half of the vineyard, Torrontés Riojano 18% and Cabernet Sauvignon 16%. Tannat comes next.', 'src': [CAF_TYP]},
    'levels': {'text': 'A registered area name (I.G.) inside the larger one of Salta. On labels only “Valle de Cafayate” may be used, because “Cafayate” alone is a trade mark. The name says where the grapes grew, not how good the wine is.', 'src': [CAF_I]},
    'area': {'text': 'High, dry valleys in the north-west of Argentina, with vineyards at 1,500 to 2,020 m. Only about 186 mm of rain falls in a year.', 'src': [t5s.CAF_S]},
    'temp': {'text': '8–10 °C for Torrontés from the north-west. For full reds from warm places, such as Cabernet Sauvignon: 16–18 °C.', 'src': [CAF_G]}, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Cafayate wines'), 'age': NO_AGE9('Cafayate'),
    'food': {'text': 'Torrontés with the spicy empanadas of Salta; the more citrusy style with Asian dishes or seafood; the sweet one with strong cheese.', 'src': [CAF_T]}, 'foods': ['seafood', 'cheese'],
    'try': [{'id': 'ar-salta', 'why': 'The whole province, with vineyards even higher'}, {'id': 'ar-valle-de-uco', 'why': 'Mountain Malbec further south'}, {'id': 'fr-madiran', 'why': 'Tannat in its French home'}],
    'producers': NO_TIERS8('Cafayate'),
}

# ---------------------------------------------------------------- Tier 5, second list, group 2: United States (25 Dec 2026)
import t5_usa2 as t5u
CAP25 = t5u.CAP
CA_PN, CA_CH = CAP25('varieties/red/pinot_noir/wine_growing_areas', 'Pinot Noir: wine-growing areas'), CAP25('varieties/white/chardonnay/winegrowing', 'Chardonnay: wine-growing areas')
CA_CS, CA_ZN = CAP25('varieties/red/cabernet_sauvignon/winegrowing', 'Cabernet Sauvignon: wine-growing areas'), CAP25('varieties/red/zinfandel/wine_growing_areas', 'Zinfandel: wine-growing areas')
CA_CSF = CAP25('varieties/red/cabernet_sauvignon/food_and_wine_pairing', 'Cabernet Sauvignon: food and wine pairing')
CA_ZNF = S25('https://discovercaliforniawines.com/blog/california-zinfandel-a-bold-and-beloved-original/', 'California Zinfandel: a bold and beloved original', 'California Wines (Wine Institute)')
CA_SAB = S25('https://discovercaliforniawines.com/recipes/zucchini-and-cauliflower-sabzi/', 'Recipe: zucchini and cauliflower sabzi', 'California Wines (Wine Institute)')
WA_CHEAT = S25('https://www.washingtonwine.org/your-wine-pairing-cheat-sheet/', 'Your wine pairing cheat sheet', 'Washington State Wine Commission')
WV_FOOD = S25('https://www.willamettewines.com/articles/post/what-to-pair-with-pinot-noir/', 'What to pair with Pinot noir', 'Willamette Valley Wineries Association')
CA_PN_FOOD = GEN25('For California Pinot Noir in general: roast chicken or turkey, duck, pork tenderloin, salmon, mushroom risotto, and soft cheese such as Brie or Camembert.', dict(NW_CPN, accessed='2026-12-25'))
CA_CS_FOOD = GEN25('For California Cabernet Sauvignon in general: steak, also with pepper sauce, lamb chops, beef stew, duck and mushrooms.', CA_CSF)

C['us-sonoma-coast'] = {
    'checked': '2026-12-25', 'wine': 'Sonoma Coast Pinot Noir and Chardonnay', 'colour': 'White and red', 'grape': 'Pinot Noir, Chardonnay, Syrah',
    'say': NW_NOSAY('Sonoma Coast', t5u.SCO_T),
    'taste': {'text': 'It changes from north to south. Near Fort Ross, Pinot Noir has plum, dark cherry, herbs and a mineral edge, and Chardonnay citrus and green apple. In the Petaluma Gap, in the south, expect cherry and blood orange, or yellow apple and quince.', 'src': [CA_PN, CA_CH]},
    'style': {'text': 'Fresh wines from a cool coast. Pinot Noir from close to the ocean has firm tannin. Pinot Noir from the Petaluma Gap has high acidity and more body.', 'src': [CA_PN, t5u.WSC_P]},
    'grapes': {'text': 'Pinot Noir and Chardonnay lead. Syrah of the fresh, cool-climate kind does well too.', 'src': [t5u.SCO_T]},
    'levels': {'text': 'One very large official wine area (AVA). Smaller ones lie inside it, such as West Sonoma Coast, Fort Ross-Seaview and Petaluma Gap. An AVA says where the grapes grew, not how good the wine is.', 'src': [t5u.WSC_P, AVA9]},
    'area': {'text': 'The ocean side of Sonoma County, from San Pablo Bay up to the Mendocino border. It rains more than twice as much as inland. Most vineyards stand above the fog, so the grapes still get enough sun.', 'src': [t5u.SCO_T]},
    'temp': CAL_TEMP, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Sonoma Coast wines'), 'age': NO_AGE9('the Sonoma Coast'),
    'food': CA_PN_FOOD, 'foods': ['poultry', 'pork', 'seafood', 'cheese'],
    'try': [{'id': 'us-russian-river-valley', 'why': 'The same two grapes a little further inland'}, {'id': 'us-santa-lucia-highlands', 'why': 'Pinot Noir shaped by the wind, south of San Francisco'}, {'id': 'nz-martinborough', 'why': 'Pinot Noir from a cool, windy corner of New Zealand'}],
    'producers': NO_TIERS8('Sonoma Coast'),
}
C['us-dry-creek-valley'] = {
    'checked': '2026-12-25', 'wine': 'Dry Creek Valley Zinfandel and Sauvignon Blanc', 'colour': 'Red and white', 'grape': 'Zinfandel, Sauvignon Blanc, Cabernet Sauvignon',
    'say': NW_NOSAY('Dry Creek Valley', t5u.DCV_A),
    'taste': {'text': 'Zinfandel from the warmer spots: blackberry, baking spice and peppercorn. From cooler spots: dark stone fruit, such as plum.', 'src': [CA_ZN]},
    'style': {'text': 'Zinfandel is full and robust from the warmer spots. From cooler ones it is softer and ready to drink earlier.', 'src': [CA_ZN]},
    'grapes': {'text': 'Zinfandel and Sauvignon Blanc are the two the valley is known for. Zinfandel covers nearly 2,400 acres (970 ha), some of it very old vines. Grapes from Bordeaux, such as Cabernet Sauvignon, and from the Rhône grow here too.', 'src': [t5u.DCV_Z, t5u.DCV_A, CA_ZN]},
    'levels': {'text': 'One official wine area (AVA). An AVA says where the grapes grew, not how good the wine is.', 'src': [t5u.Y1983, AVA9]},
    'area': {'text': 'A narrow valley in the north of Sonoma County, 16 miles (26 km) long and 2 miles (3 km) wide. Days are warm. At night cold air and fog come in from the coast. The hills are rocky and red.', 'src': [t5u.DCV_A, t5u.DCV_P]},
    'temp': CAL_TEMP, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Dry Creek Valley wines'),
    'age': {'text': 'The growers call their Zinfandel worth keeping. They give no number of years.', 'src': [t5u.DCV_Z]},
    'food': GEN25('For California Zinfandel in general: barbecue ribs and grilled meat, burgers, smoked brisket, pizza with sausage, spicy pasta and aged cheese.', CA_ZNF), 'foods': ['meat', 'pork', 'pasta', 'cheese'],
    'try': [{'id': 'us-paso-robles', 'why': 'Where Zinfandel is called the heritage grape'}, {'id': 'it-primitivo-di-manduria', 'why': 'The same grape under its Italian name'}, {'id': 'us-alexander-valley', 'why': 'The next valley, known for Cabernet Sauvignon'}],
    'producers': NO_TIERS8('Dry Creek Valley'),
}
C['us-alexander-valley'] = {
    'checked': '2026-12-25', 'wine': 'Alexander Valley Cabernet Sauvignon', 'colour': 'Mostly red', 'grape': 'Cabernet Sauvignon, Merlot, Chardonnay',
    'say': NW_NOSAY('Alexander Valley', t5u.AXV_T),
    'taste': {'text': 'Cabernet Sauvignon: blackberry and blackcurrant with fresh acidity. From the mountain slopes the blackberry taste is stronger.', 'src': [t5u.AXV_H, t5u.AXV_T]},
    'style': {'text': 'Cabernet Sauvignon that feels fairly soft, with silky tannin. From the valley floor it is rich and elegant. From higher up in the north it is stricter.', 'src': [t5u.AXV_H, CA_CS]},
    'grapes': {'text': 'Cabernet Sauvignon is the grape the valley is known for. Merlot, Malbec, Zinfandel, Chardonnay and Sauvignon Blanc grow here too.', 'src': [t5u.SCO_T]},
    'levels': {'text': 'One official wine area (AVA). An AVA says where the grapes grew, not how good the wine is.', 'src': [t5u.SCO_T, AVA9]},
    'area': {'text': 'A valley in the north-east of Sonoma County. Most vineyards lie on benches, the raised steps beside the valley floor. Air from the Pacific cools the south; the north is warmer. Summer evenings are cool.', 'src': [t5u.AXV_T, t5u.SCO_T]},
    'temp': CAL_TEMP, 'glass': RED_GLASS, 'decant': NO_DEC9('Alexander Valley wines'), 'age': NO_AGE9('the Alexander Valley'),
    'food': CA_CS_FOOD, 'foods': ['meat', 'poultry', 'veg'],
    'try': [{'id': 'us-napa-valley', 'why': 'Cabernet Sauvignon from the famous neighbour'}, {'id': 'us-dry-creek-valley', 'why': 'The next valley, known for Zinfandel'}, {'id': 'au-coonawarra', 'why': 'Cabernet Sauvignon from red earth in Australia'}],
    'producers': NO_TIERS8('Alexander Valley'),
}
C['us-los-carneros'] = {
    'checked': '2026-12-25', 'wine': 'Carneros Pinot Noir, Chardonnay and sparkling wine', 'colour': 'White, red and sparkling', 'grape': 'Chardonnay, Pinot Noir, Merlot',
    'say': NW_NOSAY('Los Carneros', t5u.CAR_T),
    'taste': {'text': 'Pinot Noir: cherry and other red fruit, earth, spice and herbs. Chardonnay: fresh and precise, with citrus and a mineral note.', 'src': [t5u.CAR_N, CA_PN, CA_CH]},
    'style': {'text': 'Fresh wines with natural acidity. Pinot Noir runs from light and delicate to round and rich. A good part of the grapes goes into sparkling wine.', 'src': [t5u.CAR_N, CA_PN, CA_CH]},
    'grapes': {'text': 'Chardonnay and Pinot Noir lead by far. Merlot likes the clay in the warmer spots, and there is some Sauvignon Blanc.', 'src': [t5u.CAR_T, t5u.CAR_N]},
    'levels': {'text': 'One official wine area (AVA). It lies partly in the Napa Valley and partly in Sonoma County, the only AVA that reaches across both counties. An AVA says where the grapes grew, not how good the wine is.', 'src': [t5u.Y1983, AVA9]},
    'area': {'text': 'Low hills at the northern edge of San Pablo Bay. Wind from the water keeps it cool: summer days rarely pass 27 °C (80 °F). A hard layer of clay under the thin soil keeps the crop small.', 'src': [t5u.CAR_N]},
    'temp': CAL_TEMP, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Carneros wines'), 'age': NO_AGE9('Los Carneros'),
    'food': CA_PN_FOOD, 'foods': ['poultry', 'pork', 'seafood', 'cheese'],
    'try': [{'id': 'us-sonoma-coast', 'why': 'The same grapes closer to the ocean'}, {'id': 'fr-champagne', 'why': 'The home of sparkling wine from these two grapes'}, {'id': 'au-yarra-valley', 'why': 'Pinot Noir, Chardonnay and sparkling wine from Australia'}],
    'producers': NO_TIERS8('Los Carneros'),
}
C['us-howell-mountain'] = {
    'checked': '2026-12-25', 'wine': 'Howell Mountain Cabernet Sauvignon', 'colour': 'Mostly red', 'grape': 'Cabernet Sauvignon, Merlot, Zinfandel',
    'say': NW_NOSAY('Howell Mountain', t5u.HOW_F),
    'taste': {'text': 'Cabernet Sauvignon: ripe mountain berries, dark currants and flowers.', 'src': [t5u.HOW_F]},
    'style': {'text': 'Firm and intense. Some wines are dark and rich, others more scented and full of tannin, depending on the maker. Zinfandel from here is big and concentrated.', 'src': [t5u.HOW_F, t5u.HOW_N, CA_ZN]},
    'grapes': {'text': 'Cabernet Sauvignon first, then Merlot and Zinfandel. There is a little white from Chardonnay and Viognier.', 'src': [t5u.HOW_N]},
    'levels': {'text': 'One official wine area (AVA) inside the Napa Valley, and the first one drawn there for a mountain. An AVA says where the grapes grew, not how good the wine is.', 'src': [t5u.HOW_N, AVA9]},
    'area': {'text': 'A mountain on the north-east side of the Napa Valley. The vineyards start at about 1,400 feet (427 m), above the fog. The volcanic soils are thin and poor.', 'src': [t5u.HOW_N, t5u.HOW_F]},
    'temp': NVV_WIDE('16–20 °C (60–68 °F).'), 'glass': RED_GLASS, 'decant': NVV_WIDE('1–2 hours, above all for young, firm wines.'),
    'age': {'text': 'Cabernet Sauvignon from here can keep for 20 years or more, says a winemaker quoted by the Napa Valley Vintners. The growers’ association also says that it ages very well, and gives no number.', 'src': [t5u.HOW_N, t5u.HOW_F]},
    'food': NVV_WIDE('young wines with game or braised lamb; older ones with a simple roast, steak or aged cheese.'), 'foods': ['meat', 'cheese'],
    'try': [{'id': 'us-oakville', 'why': 'Cabernet Sauvignon from the valley below'}, {'id': 'us-santa-cruz-mountains', 'why': 'Another mountain area above the fog'}, {'id': 'fr-pauillac', 'why': 'Firm Cabernet Sauvignon from Bordeaux'}],
    'producers': NO_TIERS8('Howell Mountain'),
}
C['us-santa-cruz-mountains'] = {
    'checked': '2026-12-25', 'wine': 'Santa Cruz Mountains Pinot Noir, Chardonnay and Cabernet Sauvignon', 'colour': 'Red and white', 'grape': 'Pinot Noir, Chardonnay, Cabernet Sauvignon',
    'say': NW_NOSAY('Santa Cruz Mountains', t5u.SCM_A),
    'taste': {'text': 'Pinot Noir: cherry and a mineral note. Chardonnay: pear and apple, also mineral. Cabernet Sauvignon: red fruit, herbs and flowers, with a note like pencil lead.', 'src': [CA_PN, CA_CH, CA_CS]},
    'style': {'text': 'Fresh and elegant, more than bold.', 'src': [CA_PN, t5u.SCM_A]},
    'grapes': {'text': 'Pinot Noir 29%, Chardonnay 21% and Cabernet Sauvignon 18% of the vineyard at the end of 2025. Merlot has 6% and Zinfandel 4%.', 'src': [t5u.SCM_C]},
    'levels': {'text': 'One official wine area (AVA), with a smaller one inside it: Ben Lomond Mountain. An AVA says where the grapes grew, not how good the wine is.', 'src': [t5u.SCM_H, AVA9]},
    'area': {'text': 'Mountains south of San Francisco, above the Pacific. Fog comes in every day, but most vines stand above it in the sun. The difference between day and night is large. Less than 1% of the land is planted.', 'src': [t5u.SCM_C]},
    'temp': CAL_TEMP, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Santa Cruz Mountains wines'), 'age': NO_AGE9('the Santa Cruz Mountains'),
    'food': GEN25('For California wine in general. Pinot Noir with roast chicken, duck, salmon or mushroom risotto. Chardonnay with spiced courgette and cauliflower beside grilled chicken, salmon or pork chops. Cabernet Sauvignon with steak or lamb chops.', dict(NW_CPN, accessed='2026-12-25'), CA_SAB, CA_CSF), 'foods': ['meat', 'poultry', 'pork', 'seafood', 'veg'],
    'try': [{'id': 'us-howell-mountain', 'why': 'Mountain Cabernet Sauvignon from the Napa Valley'}, {'id': 'us-sonoma-coast', 'why': 'Pinot Noir and Chardonnay from the coast further north'}, {'id': 'au-margaret-river', 'why': 'Cabernet Sauvignon and Chardonnay from one place in Australia'}],
    'producers': NO_TIERS8('Santa Cruz Mountains'),
}
C['us-santa-lucia-highlands'] = {
    'checked': '2026-12-25', 'wine': 'Santa Lucia Highlands Pinot Noir and Chardonnay', 'colour': 'Red and white', 'grape': 'Pinot Noir, Chardonnay, Syrah',
    'say': NW_NOSAY('Santa Lucia Highlands', t5u.SLH_C),
    'taste': {'text': 'Pinot Noir: dark cherry and raspberry with earth, spice and flowers. Chardonnay: citrus and stone fruit with a little oak. Syrah: peppery and savoury.', 'src': [t5u.SLH_G]},
    'style': {'text': 'Lively wines with bright acidity. Pinot Noir from the north is brighter, with more red fruit. From the south it is darker, with a smoky note.', 'src': [t5u.SLH_G, CA_PN]},
    'grapes': {'text': 'Pinot Noir is about 58% of the vineyard and Chardonnay about 36%. Syrah comes next.', 'src': [t5u.SLH_J, t5u.MON_A]},
    'levels': {'text': 'One official wine area (AVA) in Monterey County. An AVA says where the grapes grew, not how good the wine is.', 'src': [t5u.MON_A, AVA9]},
    'area': {'text': 'Terraces above the Salinas Valley. Mornings are foggy. In the afternoon a strong wind blows in from Monterey Bay and slows the ripening. Little rain falls, and the soils hold weathered granite.', 'src': [t5u.SLH_C, t5u.SLH_J]},
    'temp': CAL_TEMP, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Santa Lucia Highlands wines'),
    'age': {'text': 'The growers say that the wines are good at once and can also develop for years. They give no number.', 'src': [t5u.SLH_G]},
    'food': CA_PN_FOOD, 'foods': ['poultry', 'pork', 'seafood', 'cheese'],
    'try': [{'id': 'us-sta-rita-hills', 'why': 'Pinot Noir and Chardonnay in the sea wind further south'}, {'id': 'us-sonoma-coast', 'why': 'The same grapes north of San Francisco'}, {'id': 'fr-gevrey-chambertin', 'why': 'Dark, firm Pinot Noir from Burgundy'}],
    'producers': NO_TIERS8('Santa Lucia Highlands'),
}
C['us-red-mountain'] = {
    'checked': '2026-12-25', 'wine': 'Red Mountain Cabernet Sauvignon', 'colour': 'Mostly red', 'grape': 'Cabernet Sauvignon, Merlot, Syrah',
    'say': NW_NOSAY('Red Mountain', t5u.RED_A),
    'taste': NA('Not available: the growers and the state wine commission describe how the wines feel, but name no typical flavours.'),
    'style': {'text': 'Deep in colour, strong and rich, with a lot of ripe tannin. The berries stay small, which gives more tannin and helps to keep the acidity.', 'src': [t5u.RED_A, t5u.RED_W]},
    'grapes': {'text': 'Cabernet Sauvignon is about 60% of the vineyard. Merlot and Syrah follow, with some Cabernet Franc, Malbec and Petit Verdot.', 'src': [t5u.RED_W, t5u.RED_A]},
    'levels': {'text': 'One small official wine area (AVA) inside the Yakima Valley, which is itself part of the Columbia Valley. An AVA says where the grapes grew, not how good the wine is.', 'src': [t5u.RED_W, AVA9]},
    'area': {'text': 'A single slope in the south-east of Washington that faces south-west. It is very dry, sunny and windy. Summer days are hot, and nights are cold. The soils are sandy and gravelly, left by ice-age floods.', 'src': [t5u.RED_A, t5u.RED_W]},
    'temp': RED_TEMP, 'glass': RED_GLASS, 'decant': NO_DEC9('Red Mountain wines'), 'age': NO_AGE9('Red Mountain'),
    'food': GEN25('For Washington Cabernet Sauvignon in general: a well-marbled ribeye steak, because the fat softens the tannin.', WA_CHEAT), 'foods': ['meat'],
    'try': [{'id': 'us-walla-walla-valley', 'why': 'Cabernet Sauvignon and Syrah from another valley in the same state'}, {'id': 'us-columbia-valley', 'why': 'The large area around it'}, {'id': 'us-howell-mountain', 'why': 'Firm Cabernet Sauvignon from a mountain in California'}],
    'producers': NO_TIERS8('Red Mountain'),
}
C['us-dundee-hills'] = {
    'checked': '2026-12-25', 'wine': 'Dundee Hills Pinot Noir', 'colour': 'Mostly red', 'grape': 'Pinot Noir, Chardonnay, Pinot Gris',
    'say': NW_NOSAY('Dundee Hills', t5u.DUN_T),
    'taste': {'text': 'Pinot Noir: bright, elegant red fruit, with earth and a note of truffle.', 'src': [t5u.DUN_T]},
    'style': {'text': 'Silky and elegant, with pure fruit, bright acidity and good depth.', 'src': [t5u.DUN_T, t5u.DUN_O]},
    'grapes': {'text': 'Pinot Noir is almost 70% of the vineyard. Chardonnay has about 6% and Pinot Gris about 2%.', 'src': [t5u.DUN_W]},
    'levels': {'text': 'One official wine area (AVA) inside the Willamette Valley. An AVA says where the grapes grew, not how good the wine is.', 'src': [t5u.DUN_T, AVA9]},
    'area': {'text': 'Red volcanic hills south-west of Portland. The deep soil, called Jory, lets water drain away. The mountains to the west shield the hills, and the seasons are a little warmer than in most of the Willamette Valley.', 'src': [t5u.DUN_T]},
    'temp': RED_TEMP, 'glass': RED_GLASS, 'decant': NO_DEC9('Dundee Hills wines'), 'age': NO_AGE9('the Dundee Hills'),
    'food': GEN25('For Willamette Valley Pinot Noir in general: salmon, mushrooms, roast chicken or duck, pork with cherries or figs, and cheese such as Gruyère or Comté.', WV_FOOD), 'foods': ['poultry', 'pork', 'seafood', 'veg', 'cheese'],
    'try': [{'id': 'us-willamette-valley', 'why': 'The large area around it'}, {'id': 'us-santa-lucia-highlands', 'why': 'Darker Pinot Noir from California'}, {'id': 'fr-chambolle-musigny', 'why': 'Silky, elegant Pinot Noir from Burgundy'}],
    'producers': NO_TIERS8('Dundee Hills'),
}

# Tier 5, second list, group 3 (25 Dec 2026): Spain and Portugal
import t5_iberia2 as t5i

C['pt-porto'] = {
    'checked': '2026-12-25', 'wine': 'Port', 'colour': 'Red, tawny, white and rosé; mostly sweet', 'grape': 'Touriga Franca, Tinta Roriz, Touriga Nacional',
    'say': NW_NOSAY('Porto', t5i.PO_CAT),
    'taste': {'text': 'Rich and intense, with a very long finish. Vintage Port is deep red, with black fruit and flowers. Old Tawny tastes of walnut, coffee, toffee and dried figs.', 'src': [t5i.EUR('PDO-PT-A1540'), t5i.PO_CAT]},
    'style': {'text': 'A strong wine, mostly sweet, at 19 to 22% alcohol. Grape spirit goes in while the wine is still fermenting, so natural sugar is left. A light dry white Port can be a little weaker, from 16.5%.', 'src': [t5i.PO_MAKE, t5i.EUR('PDO-PT-A1540')]},
    'grapes': {'text': 'The rules allow a very long list of grapes. In the vineyards of the region Touriga Franca leads with 29%, before Tinta Roriz (Tempranillo) with 15% and Touriga Nacional with 12% (2025).', 'src': [IVV_AREA8, t5i.EUR('PDO-PT-A1540')]},
    'levels': {'text': 'Vintage: one exceptional harvest, bottled by its third year. LBV: one harvest, bottled by the end of its sixth year. Crusted: a blend with at least three years in bottle. Colheita: one harvest, at least seven years in wood. Tawny and White can show an age, from 10 to 80 years. Reserve Tawny and White: at least six years.', 'src': [t5i.PO_CAT]},
    'area': {'text': 'The Douro valley in north-east Portugal: 250,000 ha of steep land, with vines on only part of it. It has three parts: Baixo Corgo, Cima Corgo and Douro Superior. Vines grow on terraces, mostly on schist, a rock that splits into sheets. Rain falls from about 1,200 mm a year in the west to 380 mm in the east.', 'src': [t5i.PO_LAND, t5i.EUR('PDO-PT-A1540')]},
    'temp': {'text': 'Rosé 4 °C, White 6–10 °C, Tawny 10–14 °C, Ruby, LBV and Vintage 12–16 °C.', 'src': [t5i.PO_SERVE]},
    'glass': {'text': 'A large glass for old Tawny of 30 or 40 years, says the Port wine institute. It names no glass for the others.', 'src': [t5i.PO_SERVE]},
    'decant': {'text': 'An old Vintage should be decanted with care, to leave the deposit in the bottle. Crusted Port forms a deposit too.', 'src': [t5i.PO_SERVE, t5i.PO_CAT]},
    'age': {'text': 'Vintage Port develops in bottle for decades. Once open: Vintage 1–2 days, LBV and Crusted 4–5 days, Ruby 8–10 days, Tawny 3–4 weeks, Colheita and Tawny with an age 1–4 months.', 'src': [t5i.PO_CAT, t5i.PO_SERVE]},
    'food': {'text': 'White Port with toasted almonds or smoked salmon. LBV with roast meat, or young with chocolate mousse. Tawny with caramel custard or almond tart. Ten-year Tawny with strong cheese.', 'src': [t5i.PO_SERVE]},
    'foods': ['meat', 'seafood', 'cheese'],
    'try': [{'id': 'pt-douro', 'why': 'The unfortified wines of the same valley'}, {'id': 'pt-madeira', 'why': 'Portugal’s other great fortified wine, with lively acidity'}, {'id': 'pt-setubal', 'why': 'Sweet fortified Moscatel from south of Lisbon'}],
    'producers': NO_TIERS8('Port'),
}
C['pt-setubal'] = {
    'checked': '2026-12-25', 'wine': 'Moscatel de Setúbal', 'colour': 'Golden to amber; sweet', 'grape': 'Moscatel de Setúbal, Moscatel Roxo',
    'say': NW_NOSAY('Setúbal', t5i.SE_REG),
    'taste': {'text': 'Young wine smells of orange and lime blossom, honey, dates and orange. Old wine turns to hazelnut, almond, walnut, raisins and spice.', 'src': [t5i.EUR('PDO-PT-A1457'), t5i.SE_PRO]},
    'style': {'text': 'A sweet fortified wine, from 16 to 22% alcohol. Young wines are fruity and silky. With age they turn amber and velvety.', 'src': [t5i.EUR('PDO-PT-A1457'), t5i.SE_PRO]},
    'grapes': {'text': 'At least 85% Moscatel. Moscatel de Setúbal is the main one, the same grape as Muscat of Alexandria. Moscatel Roxo is rarer, gives few grapes and is very aromatic; its makers traditionally use nothing else.', 'src': [t5i.SE_REG, t5i.EUR('PDO-PT-A1457')]},
    'levels': {'text': 'Superior: at least five years old and rated outstanding by the tasting panel. Reserva: rated outstanding. Datado: from one harvest only. Labels can also show an age, from 10 to 40 years and more.', 'src': [t5i.SE_PRO]},
    'area': {'text': 'The peninsula south of Lisbon, between the Tejo and Sado rivers. Vines grow on sandy plains and on clay and limestone hills. The Arrábida hills shield them from the Atlantic. Summers are hot and dry.', 'src': [t5i.SE_REG, t5i.EUR('PDO-PT-A1457')]},
    'temp': {'text': 'Young: 10–12 °C, or 8–10 °C, depending on the conditions. Over five years old: 12–14 °C. The oldest and rarest: 16–18 °C.', 'src': [t5i.SE_PRO]},
    'glass': NO_GLASS,
    'decant': {'na': 'Not available: the growers’ body gives no decanting advice. It says that a deposit is natural and not a fault, and that bottles should stand upright.', 'src': [t5i.SE_PRO]},
    'age': {'text': 'Store it upright, cool and dark. An open bottle stays good for several months. No figure is given for how long a closed bottle keeps.', 'src': [t5i.SE_PRO]},
    'food': {'text': 'Young: dried fruit, tapas, and sweets with orange, lemon or chocolate. Old: dark chocolate, and desserts with eggs, cinnamon or coffee.', 'src': [t5i.SE_PRO]},
    'foods': [],
    'try': [{'id': 'es-malaga', 'why': 'Sweet Moscatel from the south of Spain'}, {'id': 'pt-porto', 'why': 'Portugal’s most famous fortified wine'}, {'id': 'pt-madeira', 'why': 'Another fortified wine, with lively acidity'}],
    'producers': NO_TIERS8('Setúbal'),
}
C['es-manzanilla-de-sanlucar'] = {
    'checked': '2026-12-25', 'wine': 'Manzanilla', 'colour': 'Fortified white, pale straw; dry', 'grape': 'Palomino Fino',
    'say': NW_NOSAY('Manzanilla de Sanlúcar', t5i.MZ_A),
    'taste': {'text': 'Chamomile, almond and bread dough. Dry, fresh and light, with a slightly bitter finish.', 'src': [t5i.MZ_A]},
    'style': {'text': 'A bone-dry relative of Fino sherry, usually at 15% alcohol. It ages under flor, a layer of living yeast that shields it from the air. Damp air from the sea keeps the yeast alive.', 'src': [t5i.MZ_A, EU8(27318, 'Manzanilla-Sanlúcar de Barrameda')]},
    'grapes': {'text': 'White Palomino.', 'src': [t5i.MZ_A]},
    'levels': {'text': 'There are two kinds. Manzanilla Fina is pale and light. Manzanilla Pasada has aged for longer, at least seven years, and is darker and richer.', 'src': [t5i.MZ_R, t5i.MZ_N]},
    'area': {'text': 'The wine must age in the cellars of Sanlúcar de Barrameda, a town on the sea in the province of Cádiz. The grapes come from the whole sherry area. Its white albariza soil stores water for the dry summer, and sea fog brings dew.', 'src': [EU8(27318, 'Manzanilla-Sanlúcar de Barrameda'), t5i.MZ_N, t5i.FW_SEA]},
    'temp': {'text': 'Well chilled, 6–8 °C, in a bucket of ice and water. The council’s general serving page says 5–7 °C.', 'src': [t5i.MZ_A, JZ_SERVE]},
    'glass': {'text': 'A traditional tasting glass, called a catavino, or a white wine glass.', 'src': [t5i.MZ_A]},
    'decant': {'na': 'Not available: the council’s serving guide gives no decanting advice.', 'src': [JZ_SERVE]},
    'age': {'text': 'Drink it young: up to one year in a closed bottle. Once open, up to one week, corked and in the fridge.', 'src': [JZ_SERVE]},
    'food': {'text': 'Fish, seafood, salted fish and cured meats such as Ibérico ham. Also salads, cold soups, or cheese with salted nuts.', 'src': [t5i.MZ_A, t5i.FW_CHEAT, t5i.FW_XMAS]},
    'foods': ['seafood', 'pork', 'veg', 'cheese'],
    'try': [{'id': 'es-jerez-xeres-sherry', 'why': 'The wider sherry area, from dry Fino to sweet Pedro Ximénez'}, {'id': 'es-montilla-moriles', 'why': 'Dry Fino from Pedro Ximénez, further inland'}, {'id': 'es-malaga', 'why': 'The sweet side of Andalusia'}],
    'producers': NO_TIERS8('Manzanilla'),
}
C['es-montilla-moriles'] = {
    'checked': '2026-12-25', 'wine': 'Montilla-Moriles', 'colour': 'White, pale yellow to near black; dry to very sweet', 'grape': 'Pedro Ximénez',
    'say': NW_NOSAY('Montilla-Moriles', t5i.MM_T),
    'taste': {'text': 'Fino: yeast, bread dough and almond, dry and a little salty. Oloroso: nuts and wood, full-bodied. Sweet Pedro Ximénez: dried fruit, warm, round and thick.', 'src': [t5i.MM_F, t5i.MM_O, t5i.MM_X]},
    'style': {'text': 'Close to sherry in style, but made mostly from Pedro Ximénez. Fino ages under a layer of yeast. Amontillado starts that way and then ages in contact with air. Oloroso is dark and dry. The sweet wine comes from grapes dried in the sun until they lose about half their weight.', 'src': [t5i.MM_F, t5i.MM_A, t5i.MM_O, t5i.MM_X]},
    'grapes': {'text': 'Pedro Ximénez, a white grape, covers more than 95% of the vineyard. Its skin is thin and its juice very sweet.', 'src': [t5i.MM_T, S25('https://www.montillamoriles.es/en/territory/grape-poxz/', 'The Pedro Ximénez grape', 'Consejo Regulador de la D.O.P. Montilla-Moriles')]},
    'levels': {'text': 'Not a ranking but styles: young wine, Fino, Amontillado, Oloroso and Pedro Ximénez. Amontillado spends at least five years as Fino and then at least three more in contact with air.', 'src': [t5i.MM_A, S25('https://www.montillamoriles.es/en/wines/', 'Wines', 'Consejo Regulador de la D.O.P. Montilla-Moriles')]},
    'area': {'text': 'Seventeen towns in the south of the province of Córdoba, inland and hot. Summers are long and dry. The best-known soil is white albariza, in the Sierra de Montilla and Moriles Altos, where a main root can go more than 4 m deep.', 'src': [t5i.MM_T, t5i.MM_S, EU8(27386, 'Montilla-Moriles')]},
    'temp': {'text': 'Young tinaja wine 7–9 °C. Fino 9–12 °C. Amontillado and Oloroso 12–14 °C. Sweet Pedro Ximénez at any temperature, from room temperature to straight out of the freezer.', 'src': [t5i.MM_J, t5i.MM_F, t5i.MM_A, t5i.MM_O, t5i.MM_X]},
    'glass': NO_GLASS, 'decant': NO_DEC9('Montilla-Moriles'), 'age': NO_AGE9('Montilla-Moriles'),
    'food': {'text': 'Fino with nuts, ham, seafood, fish, salads or artichokes. Amontillado with game, aged cheese, soup or mushrooms. Oloroso with oxtail, stews and very mature cheese. Pedro Ximénez with ice cream, chocolate or blue cheese.', 'src': [t5i.MM_PF, t5i.MM_PA, t5i.MM_O, t5i.MM_X]},
    'foods': ['seafood', 'pork', 'meat', 'veg', 'cheese'],
    'try': [{'id': 'es-jerez-xeres-sherry', 'why': 'The same styles, mostly from Palomino'}, {'id': 'es-manzanilla-de-sanlucar', 'why': 'The lightest dry style, aged by the sea'}, {'id': 'es-malaga', 'why': 'More sweet wine from sun-dried Pedro Ximénez'}],
    'producers': NO_TIERS8('Montilla-Moriles'),
}
C['es-malaga'] = {
    'checked': '2026-12-25', 'wine': 'Málaga', 'colour': 'White, yellow to amber; mostly sweet', 'grape': 'Moscatel de Alejandría, Pedro Ximénez',
    'say': NW_NOSAY('Málaga', t5i.FW_MA),
    'taste': {'text': 'Sweet fortified wines are intense, honeyed and smooth. Dry ones are fine, powerful and warm.', 'src': [EU8(27145, 'Málaga')]},
    'style': {'text': 'Best known for sweet wine. Some is naturally sweet, from grapes dried in the sun. Some is fortified: alcohol goes in and stops the fermentation. There are dry wines too.', 'src': [t5i.FW_GEN, t5i.FW_MA]},
    'grapes': {'text': 'White Moscatel de Alejandría (Muscat of Alexandria) and Pedro Ximénez. The rule book also names white Doradilla and red Romé.', 'src': [t5i.FW_MA, EU8(27145, 'Málaga')]},
    'levels': {'text': 'The name Málaga is for sweet and fortified wines. Lighter wines of the same land use the name Sierras de Málaga. “Trasañejo” on a dry fortified wine means at least five years of ageing.', 'src': [t5i.FW_MA, t5i.FW_GEN]},
    'area': {'text': 'In Andalusia, from the coast east of Málaga city up to the mountains inland, with a small zone to the west. Vines grow at 300 to 900 m. In the Axarquía, by the sea, old Moscatel vines stand on very steep slate slopes, cooled by sea breezes in the evening.', 'src': [t5i.FW_MA, t5i.FW_SEA]},
    'temp': NO_TEMP8('Málaga'), 'glass': NO_GLASS, 'decant': NO_DEC9('Málaga'), 'age': NO_AGE9('Málaga'),
    'food': {'text': 'Sweet Moscatel from Málaga with blueberry pie or lemon tart.', 'src': [t5i.FW_CHEAT, t5i.FW_12]},
    'foods': [],
    'try': [{'id': 'es-montilla-moriles', 'why': 'Dark, sweet Pedro Ximénez from inland'}, {'id': 'pt-setubal', 'why': 'Sweet fortified Moscatel from Portugal'}, {'id': 'es-alicante', 'why': 'Another home of Spanish Moscatel, on the east coast'}],
    'producers': NO_TIERS8('Málaga'),
}
C['es-navarra'] = {
    'checked': '2026-12-25', 'wine': 'Navarra', 'colour': 'Red, rosé and white', 'grape': 'Tempranillo, Garnacha, Chardonnay',
    'say': NW_NOSAY('Navarra', t5i.NA_D),
    'taste': {'text': 'Reds: fruity, medium-bodied and balanced, with ripe tannin. Older ones add spice. Whites: fresh, with fruit and flowers, or spice and smoke after oak. Sweet Moscatel tastes of raisins.', 'src': [EU8(27552, 'Navarra')]},
    'style': {'text': 'Long known for rosé, most of it from Garnacha: the juice runs off the skins after a short time together. Today more than half of the wine is red. The wines are fresh, with medium to high acidity.', 'src': [t5i.NA_D, t5i.NA_F, EU8(27552, 'Navarra')]},
    'grapes': {'text': 'Red grapes make up 83% of the harvest. Tempranillo and Garnacha together are 68% of the red. Chardonnay is 45% of the white. Cabernet Sauvignon and Merlot came in the 1980s.', 'src': [t5i.NA_F, t5i.NA_D]},
    'levels': {'text': 'One official wine area (DO). It is split into smaller zones, and Garnacha grows well in all of them. The checked pages give no ranking.', 'src': [t5i.NA_D]},
    'area': {'text': 'In northern Spain, at around 400 m. Atlantic, continental and Mediterranean weather meet here, and rain averages 400 to 500 mm a year. The soils are limy, with stones and clay. A cold, dry wind blows across the vines.', 'src': [t5i.FW_NA, EU8(27552, 'Navarra')]},
    'temp': {'text': 'General guide by style: whites and rosés 10–12 °C, fuller whites 12–14 °C; reds 16–17 °C.', 'general': True, 'src': [BIVB_TEMP]}, 'glass': MIX_GLASS9, 'decant': DEC('grenache', 'tempranillo', 'chardonnay', names={'grenache': 'Garnacha'}), 'age': AGE('grenache', 'tempranillo', 'chardonnay', names={'grenache': 'Garnacha'}),
    'food': {'text': 'Garnacha rosé with a pasta salad.', 'src': [t5i.FW_CHEAT]},
    'foods': ['pasta'],
    'try': [{'id': 'es-rioja', 'why': 'The neighbour, famous for Tempranillo aged in oak'}, {'id': 'es-campo-de-borja', 'why': 'More Garnacha, from Aragon next door'}, {'id': 'es-somontano', 'why': 'Also grows Cabernet Sauvignon, Merlot and Chardonnay, below the Pyrenees'}],
    'producers': NO_TIERS8('Navarra'),
}
C['es-carinena'] = {
    'checked': '2026-12-25', 'wine': 'Cariñena', 'colour': 'Mostly red', 'grape': 'Garnacha, Cariñena, Macabeo',
    'say': NW_NOSAY('Cariñena', t5i.CA_R),
    'taste': {'text': 'Reds: ripe red fruit, full and fleshy, with balanced tannin. Whites: fresh, fruity and light. Rosés: red fruit.', 'src': [EU8(29279, 'Cariñena')]},
    'style': {'text': 'Full reds from a dry and windy area, with medium to high acidity. There are lighter whites and rosés too.', 'src': [EU8(29279, 'Cariñena'), t5i.CA_R]},
    'grapes': {'text': 'Garnacha gives fruit and freshness. The area gave its name to the Cariñena grape, also called Mazuelo in Spain and Carignan in France; it gives blends structure and depth. Two old local reds are Vidadillo and Juan Ibáñez. White Macabeo is traditional too.', 'src': [t5i.CA_G, t5i.FW_CA]},
    'levels': {'text': 'One official wine area (DO), the oldest in Aragon. The checked pages give no ranking of vineyards or wines.', 'src': [t5i.CA_H, t5i.FW_ARA]},
    'area': {'text': 'Sixteen towns in the province of Zaragoza, in the middle Ebro valley, at 400 to 800 m. Winters are cold, summers dry and rain scarce. The dry cierzo wind keeps the grapes healthy. Soils range from stony terraces and red clay to limestone and slate.', 'src': [t5i.CA_R]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': DEC('grenache', 'carignan', names={'grenache': 'Garnacha', 'carignan': 'Cariñena (Carignan)'}), 'age': AGE('grenache', 'carignan', names={'grenache': 'Garnacha', 'carignan': 'Cariñena (Carignan)'}),
    'food': {'text': 'For Aragon in general: a light Garnacha from the hills with ternasco, young roast lamb, served with potatoes and prunes.', 'src': [t5i.FW_ARA]},
    'foods': ['meat'],
    'try': [{'id': 'es-calatayud', 'why': 'Garnacha from higher, cooler hills nearby'}, {'id': 'es-campo-de-borja', 'why': 'Old Garnacha vines, just to the north-west'}, {'id': 'es-priorat', 'why': 'The same two red grapes, on slate in Catalonia'}],
    'producers': NO_TIERS8('Cariñena'),
}
C['es-ribeira-sacra'] = {
    'checked': '2026-12-25', 'wine': 'Ribeira Sacra Mencía', 'colour': 'Mostly red', 'grape': 'Mencía, Godello',
    'say': NW_NOSAY('Ribeira Sacra', t5i.RS_D),
    'taste': {'text': 'Reds: cherry-red, with ripe fruit, minerals and a leafy touch. Whites sold as Súmmum: fruit, tropical notes and fresh grass.', 'src': [EU8(29166, 'Ribeira Sacra')]},
    'style': {'text': 'Fruity reds with light acidity and light, soft tannin. They come from very steep terraces, a way of growing vines that is called “heroic”.', 'src': [EU8(29166, 'Ribeira Sacra')]},
    'grapes': {'text': 'Red Mencía is by far the most planted grape. Godello is one of the whites. Most of the grapes are native to the area.', 'src': [t5i.RS_G, EU8(29166, 'Ribeira Sacra')]},
    'levels': {'text': '“Súmmum” means at least 85% of the main grapes. Other reds need at least 70% Mencía. “Barrica” means at least six months in oak for reds and three for whites. This is the rule book of 2020. The text on the EU register, shown further down, is older: there the 70% covers six red grapes together.', 'src': [t5i.RS_P]},
    'area': {'text': 'In Galicia, in north-west Spain, along the Miño and Sil rivers. Vines grow on terraces on slopes that can be almost vertical, over granite and slate that drain well. It rains about 900 mm a year in the Miño valley and 700 mm in the Sil valley.', 'src': [t5i.RS_D, t5i.RS_G]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': DEC('mencia', 'godello'), 'age': AGE('mencia', 'godello'),
    'food': {'text': 'A chilled Mencía with tomato salad. Spanish Godello in general goes with roast chicken.', 'src': [t5i.FW_CHEAT, t5i.FW_12]},
    'foods': ['veg', 'poultry'],
    'try': [{'id': 'es-bierzo', 'why': 'More Mencía, just to the east'}, {'id': 'es-valdeorras', 'why': 'The neighbour, best known for white Godello'}, {'id': 'pt-dao', 'why': 'Mencía again, under its Portuguese name Jaen'}],
    'producers': NO_TIERS8('Ribeira Sacra'),
}
C['es-emporda'] = {
    'checked': '2026-12-25', 'wine': 'Empordà', 'colour': 'Red, rosé, white and sweet', 'grape': 'Carignan, Garnacha, Macabeo',
    'say': NW_NOSAY('Empordà', t5i.EM_V),
    'taste': {'text': 'Reds: full and structured, with a touch of spice. Whites: fresh and flavoursome. Rosés: cherry-coloured and delicate. Sweet Garnatxa: ripe, warm and smooth.', 'src': [t5i.EM_V]},
    'style': {'text': 'Young wines are fruity and fresh. The area is famous for its sweet wines, Garnatxa de l’Empordà and Moscatell de l’Empordà, made from overripe grapes and fortified.', 'src': [EU8(29893, 'Empordà'), t5i.EM_P]},
    'grapes': {'text': 'Samsó, the local name for Carignan, is the base, with red Garnatxa (Grenache). The main whites are white and pink Garnatxa and Macabeu.', 'src': [t5i.EM_D]},
    'levels': {'text': 'For sweet Garnatxa the label can show its age: Criança 3 years, Reserva 5, Gran reserva 8, Vella reserva more than 10. It must be at least 90% Garnatxa.', 'src': [t5i.EM_P]},
    'area': {'text': 'The north-east corner of Catalonia, between the Pyrenees and the sea. Vines grow from sea level to about 260 m, on sandy, acid soils, with slate and granite in the hills. The tramuntana, a strong north wind, often gusts above 120 km/h and keeps the vines healthy.', 'src': [t5i.EM_S, t5i.EM_D]},
    'temp': MIX_TEMP5, 'glass': MIX_GLASS9, 'decant': DEC('carignan', 'grenache'), 'age': AGE('carignan', 'grenache'),
    'food': {'text': 'The council pairs the wines with the cooking of the area in general, such as fish stew, and names no single match. Sweet Garnatxa is a dessert wine.', 'src': [t5i.EM_F, t5i.EM_V]},
    'foods': ['seafood'],
    'try': [{'id': 'es-priorat', 'why': 'Reds from the same two grapes, on slate'}, {'id': 'es-penedes', 'why': 'Catalonia’s home of fresh white wine and Cava'}, {'id': 'es-montsant', 'why': 'Garnatxa and Samsó from the south of Catalonia'}],
    'producers': NO_TIERS8('Empordà'),
}

# Tier 5, second list, group 4 (25 Dec 2026): Italy
import t5_italy2 as t5it

C['it-amarone-della-valpolicella'] = {
    'checked': '2026-12-25', 'wine': 'Amarone della Valpolicella', 'colour': 'Red only', 'grape': 'Corvina, Corvinone, Rondinella',
    'say': [{'text': 'Amarone', 'ipa': '/ˌaməˈɹəʊneɪ/ (UK)', 'easy': 'am-uh-ROH-nay', 'src': [WIKT5('Amarone')]},
            {'text': 'Valpolicella', 'ipa': '/val.po.liˈt͡ʃɛl.la/ (Italian)', 'easy': 'val-poh-lee-CHEL-lah', 'src': [WIKT5('Valpolicella')]}],
    'taste': {'text': 'Deep red turning garnet with age. Dried fruit, red fruit, spice, tobacco and balsamic notes; full-bodied, dry, warm and velvety, with firm tannin.', 'src': [t5it.CV_AM, EU8(21833, 'Amarone della Valpolicella')]},
    'style': {'text': 'A powerful dry red made from hand-picked grapes rested on racks or in crates for at least 90 days before winter fermentation. Alcohol is at least 14%.', 'src': [t5it.CV_AM, t5it.MASAF_AM]},
    'grapes': {'text': 'Corvina and Corvinone together make 45 to 95%, and Rondinella 5 to 30%. Up to 25% of other red grapes allowed in the province of Verona may join them.', 'src': [t5it.MASAF_AM, EU8(21833, 'Amarone della Valpolicella')]},
    'levels': {'text': 'Top Italian tier (DOCG), with Classico for the five historic towns and Valpantena for that valley. By the rules, Amarone ages at least two years before sale, and Riserva four.', 'src': [t5it.MASAF_AM, t5it.CV_HIST]},
    'area': {'text': 'Nineteen foothill municipalities north and east of Verona, between Lake Garda and the Lessini Mountains, on marly limestone (Biancone and Scaglia Rossa), volcanic basalt and alluvial soils. Annual rainfall averages 900 to 1,100 mm.', 'src': [t5it.CV_SOIL, t5it.CV_CLIM]},
    'temp': {'text': '16–18 °C.', 'src': [t5it.CV_AM]}, 'glass': RED_GLASS, 'decant': RED_DECANT,
    'age': {'text': 'Can keep and evolve in the bottle for decades, says the Valpolicella consortium. It gives no single number of years.', 'src': [t5it.CV_AM]},
    'food': {'text': 'Rich meat mains, game, braised dishes and stews, and aged cheeses; also drunk on its own after a meal.', 'src': [t5it.CV_AM]}, 'foods': ['meat', 'cheese'],
    'try': [{'id': 'it-valpolicella-ripasso', 'why': 'Re-fermented on Amarone or Recioto skins, lighter and softer'}, {'id': 'it-valpolicella', 'why': 'The fresh-grape red from the same hills and grapes'}, {'id': 'it-sforzato-di-valtellina', 'why': 'Another dry northern Italian red from dried grapes, using Nebbiolo'}],
    'producers': NO_TIERS8('Amarone della Valpolicella'),
}
C['it-valpolicella-ripasso'] = {
    'checked': '2026-12-25', 'wine': 'Valpolicella Ripasso', 'colour': 'Red only', 'grape': 'Corvina, Corvinone, Rondinella',
    'say': [{'text': 'Valpolicella', 'ipa': '/val.po.liˈt͡ʃɛl.la/ (Italian)', 'easy': 'val-poh-lee-CHEL-lah', 'src': [WIKT5('Valpolicella')]}],
    'taste': {'text': 'Dark ruby turning garnet with age. Red fruit with a hint of vanilla; dry, full-bodied, round and velvety.', 'src': [t5it.CV_RIP, t5it.CV_HIST, EU8(22427, 'Valpolicella Ripasso')]},
    'style': {'text': 'A fuller, rounder Valpolicella made by re-fermenting fresh-grape Valpolicella on the pressed skins left from Amarone or Recioto. Alcohol is at least 12.5% (13% for Superiore).', 'src': [t5it.CV_RIP, EU8(22427, 'Valpolicella Ripasso')]},
    'grapes': {'text': 'Corvina and Corvinone together make 45 to 95%, and Rondinella 5 to 30%. Up to 25% of other red grapes allowed in the province of Verona may join them.', 'src': [t5it.MASAF_RIP, EU8(22427, 'Valpolicella Ripasso')]},
    'levels': {'text': 'A separate DOC covering the same zone as Valpolicella, with Classico (five historic towns), Valpantena and Superiore (at least 13% alcohol). Released from 1 January of the second year after harvest.', 'src': [t5it.MASAF_RIP, t5it.CV_HIST]},
    'area': {'text': 'Nineteen foothill municipalities in the province of Verona, between Lake Garda and the Lessini Mountains, on loam, marly limestone and volcanic basalt soils.', 'src': [t5it.CV_SOIL, t5it.CV_CLIM, EU8(22427, 'Valpolicella Ripasso')]},
    'temp': {'text': '14–16 °C.', 'src': [t5it.CV_RIP]}, 'glass': RED_GLASS, 'decant': RED_DECANT,
    'age': {'text': 'Good longevity, says the Valpolicella consortium, longer than basic Valpolicella. It gives no number of years.', 'src': [t5it.CV_RIP, t5it.CV_HIST]},
    'food': {'text': 'Winter pasta and risotto courses, meat mains, grilled dishes, cured meats and medium-aged cheeses.', 'src': [t5it.CV_RIP]}, 'foods': ['pasta', 'meat', 'pork', 'cheese'],
    'try': [{'id': 'it-amarone-della-valpolicella', 'why': 'The full dried-grape red from the same hills'}, {'id': 'it-valpolicella', 'why': 'The lighter fresh-grape red before the second fermentation'}, {'id': 'it-bardolino-superiore', 'why': 'The same Verona grapes beside Lake Garda'}],
    'producers': NO_TIERS8('Valpolicella Ripasso'),
}
C['it-montefalco-sagrantino'] = {
    'checked': '2026-12-25', 'wine': 'Montefalco Sagrantino', 'colour': 'Red only (dry and sweet passito)', 'grape': 'Sagrantino',
    'say': [{'text': 'Montefalco', 'na': 'The checked pages give no pronunciation, and Wiktionary shows none for this name.', 'src': [WIKT5('Montefalco')]}],
    'taste': {'text': 'Deep ruby with violet glints, turning garnet with age. Blackberry, plum and leather, with vanilla where aged in wood. Powerful, dry and long; the sweet passito still feels partly dry on the finish.', 'src': [EU8(23454, 'Montefalco Sagrantino'), t5it.MF_DOCG]},
    'style': {'text': 'A deeply structured, tannic red made entirely from Sagrantino. The traditional Passito comes from bunches dried on racks for at least two months and fermented on the skins.', 'src': [t5it.MF_DOCG, EU8(23454, 'Montefalco Sagrantino')]},
    'grapes': {'text': '100% Sagrantino, a local Umbrian red grape.', 'src': [t5it.MF_DOCG, t5it.MASAF_SAG]},
    'levels': {'text': 'Top Italian tier (DOCG), in two styles: Secco (dry) and Passito (sweet). Both age for at least 37 months before sale (33 months from 1 December, including 12 in oak for Secco, plus 4 months in bottle).', 'src': [t5it.MASAF_SAG, t5it.MF_DOCG]},
    'area': {'text': 'A small area of gently sloping hills at 220 to 472 m around Montefalco and parts of Bevagna, Castel Ritaldi, Giano dell’Umbria and Gualdo Cattaneo, in Umbria, with a continental climate.', 'src': [t5it.MF_SYM, EU8(23454, 'Montefalco Sagrantino')]},
    'temp': {'text': '18 °C for dry Secco; 12 °C for Passito.', 'src': [t5it.MF_DOCG]}, 'glass': RED_GLASS, 'decant': DEC('sagrantino'),
    'age': {'text': 'Extraordinary potential for ageing, says the Montefalco consortium; it needs time in cellar and bottle to open up. No number of years is given.', 'src': [t5it.MF_DOCG, t5it.MF_SYM]},
    'food': {'text': 'Dry Secco with aged cheese, steaks, stewed and braised meats, and game. Passito on its own or with aged cheeses, biscuits, pies and dark chocolate.', 'src': [t5it.MF_DOCG]}, 'foods': ['meat', 'cheese'],
    'try': [{'id': 'it-montefalco', 'why': 'Softer Sangiovese-led reds and Grechetto whites from the same hills'}, {'id': 'it-brunello-di-montalcino', 'why': 'Another long-lived central Italian red, from Sangiovese'}, {'id': 'it-taurasi', 'why': 'Firmly tannic southern Italian red from Aglianico'}],
    'producers': NO_TIERS8('Montefalco Sagrantino'),
}
C['it-nizza'] = {
    'checked': '2026-12-25', 'wine': 'Nizza', 'colour': 'Red only', 'grape': 'Barbera',
    'say': NW_NOSAY('Nizza', t5it.NZ_W),
    'taste': {'text': 'Deep ruby turning garnet with age. Intense, with berries, cherry, plum, light spice and sometimes flowers; wood ageing adds balsamic notes, cocoa, liquorice and vanilla. Dry, full-bodied, rounded and savoury, with lively acidity.', 'src': [t5it.NZ_W, t5it.NZ_R, t5it.MASAF_NIZ]},
    'style': {'text': 'Structured, hand-harvested 100% Barbera from hillside vineyards, with no alcohol enrichment allowed and at least 13% alcohol (13.5% for single-vineyard Vigna).', 'src': [t5it.NZ_R, t5it.NZ_W]},
    'grapes': {'text': '100% Barbera, the only grape allowed.', 'src': [t5it.NZ_R, t5it.MASAF_NIZ]},
    'levels': {'text': 'Top Italian tier (DOCG), with Nizza (aged at least 18 months from 1 January after harvest, 6 in wood) and Nizza Riserva (at least 30 months, 12 in wood). Single-vineyard Vigna bottles need lower yields and 13.5% alcohol.', 'src': [t5it.NZ_R, t5it.MASAF_NIZ]},
    'area': {'text': 'Eighteen hillside municipalities around Nizza Monferrato in the province of Asti, Piedmont, at 150 to 350 m. Ancient marine soils of sand, silt, limestone and clay; the Alps shelter the hills and bring wide day–night temperature swings.', 'src': [t5it.NZ_T, t5it.NZ_R]},
    'temp': {'text': '18–20 °C, says the regional tourism board.', 'src': [t5it.LMR_NIZ]}, 'glass': RED_GLASS, 'decant': p4_gaps.decant_grape('Barbera'),
    'age': {'text': 'Made for long life in the bottle, say the rule book and the consortium; lighter sandy soils give earlier-drinking bottles while clay-rich hills give the longest ageing. No number of years is given.', 'src': [t5it.MASAF_NIZ, t5it.NZ_T]},
    'food': {'text': 'Piedmontese dishes such as agnolotti stuffed with braised meat, bagna cauda, and braised game.', 'src': [t5it.LMR_NIZ]}, 'foods': ['pasta', 'meat'],
    'try': [{'id': 'it-barbera-d-asti', 'why': 'The wider Barbera area around Nizza, from fresh steel-aged to Superiore'}, {'id': 'it-barbera-d-alba', 'why': 'Barbera from the Langhe hills to the west'}, {'id': 'it-barbera-del-monferrato-superiore', 'why': 'Oak-aged Barbera from the neighbouring Monferrato hills'}],
    'producers': NO_TIERS8('Nizza'),
}
C['it-barbera-d-asti'] = {
    'checked': '2026-12-25', 'wine': 'Barbera d’Asti', 'colour': 'Red only', 'grape': 'Barbera',
    'say': IT_SAY('Asti', '/ˈasti/ (Italian)', 'AH-stee', 'Asti', 'Asti'),
    'taste': {'text': 'Brilliant ruby turning garnet with age. Crisp then ripe red fruit — cherry, blackberry, raspberry and plum — with a floral hint and lively acidity. Oak-aged Superiore adds spice, vanilla, cocoa and coffee.', 'src': [t5it.BA_DOCG]},
    'style': {'text': 'Fresh, fruit-driven reds fermented in steel alongside fuller, oak-aged Superiore bottles. Dry and vibrant, with Barbera’s bright acidity and rounded tannins.', 'src': [t5it.BA_DOCG]},
    'grapes': {'text': 'At least 90% Barbera; up to 10% of other non-aromatic red grapes grown in Piedmont may join it.', 'src': [t5it.BA_DOCG]},
    'levels': {'text': 'Top Italian tier (DOCG). Base wine ages at least 4 months from 1 November after harvest; Superiore at least 14 months (6 in wood). Subzones Tinella and Colli Astiani require 24 months (6 in wood) and 13% alcohol.', 'src': [t5it.BA_DOCG]},
    'area': {'text': 'Low, sunny hills across 116 municipalities in the province of Asti and 51 in Alessandria, in the middle of the Piedmont Tertiary Basin, with a temperate-to-warm climate.', 'src': [t5it.BA_DOCG, EU8(29094, 'Barbera d’Asti')]},
    'temp': {'text': '18–20 °C, says the regional tourism board.', 'src': [t5it.LMR_BA]}, 'glass': RED_GLASS, 'decant': p4_gaps.decant_grape('Barbera'),
    'age': {'text': 'Base wine is fresh and ready young but can wait for years. Superiore has a long cellar life and can still be enjoyed after 10 years in bottle, says the consortium.', 'src': [t5it.BA_DOCG]},
    'food': {'text': 'Base wine suits a full meal, including bagna cauda, boiled or roasted meats, cured meats and medium-aged cheeses. Superiore pairs with rich meat dishes, game, and aged or blue cheeses.', 'src': [t5it.BA_DOCG, t5it.LMR_BA]}, 'foods': ['meat', 'pork', 'cheese'],
    'try': [{'id': 'it-nizza', 'why': '100% Barbera from the strictest 18-town core'}, {'id': 'it-barbera-d-alba', 'why': 'Barbera from the Langhe hills around Alba'}, {'id': 'it-barbera-del-monferrato-superiore', 'why': 'Oak-aged Barbera from neighbouring Monferrato'}],
    'producers': NO_TIERS8('Barbera d’Asti'),
}
C['it-carmignano'] = {
    'checked': '2026-12-25', 'wine': 'Carmignano', 'colour': 'Red only', 'grape': 'Sangiovese, Cabernet Sauvignon, Cabernet Franc',
    'say': NW_NOSAY('Carmignano', t5it.CM_HIST),
    'taste': {'text': 'Lively deep ruby turning garnet with age. Vinous and intense with notes of violet that grow finer with age; dry, savoury, full, soft and velvety.', 'src': [EU8(26686, 'Carmignano'), t5it.VT_CM_IT]},
    'style': {'text': 'An historic Tuscan red that blends Sangiovese with 10 to 20% Cabernet, giving structure alongside elegance and velvet smoothness. Aged in oak or chestnut casks.', 'src': [t5it.CM_HIST, t5it.VT_CM, EU8(26686, 'Carmignano')]},
    'grapes': {'text': 'At least 50% Sangiovese, 10 to 20% Cabernet Franc and/or Cabernet Sauvignon, up to 20% Canaiolo Nero, up to 10% white grapes (Trebbiano Toscano, Canaiolo Bianco, Malvasia del Chianti) and up to 10% other Tuscan reds.', 'src': [t5it.VT_CM, t5it.MASAF_CM]},
    'levels': {'text': 'Top Italian tier (DOCG). Carmignano spends at least 8 months in wood and is released from 1 June of the second year after harvest. Riserva spends at least 12 months in wood and is released from 29 September (St Michael’s day) of the third year.', 'src': [t5it.VT_CM_IT, t5it.MASAF_CM]},
    'area': {'text': 'Low and middle hills in just two municipalities west of Florence — Carmignano and Poggio a Caiano, in the province of Prato — on the slopes of Montalbano.', 'src': [t5it.VT_CM, t5it.CM_HIST]},
    'temp': RED_TEMP, 'glass': RED_GLASS, 'decant': p4_gaps.decant_grape('Sangiovese', 'Cabernet Sauvignon', 'Cabernet Franc'),
    'age': {'text': 'Ages very well, says Tuscany’s official wine portal; mature bottles are also enjoyed on their own. No number of years is given.', 'src': [t5it.VT_CM_IT]},
    'food': {'text': 'Roast meats, poultry, game, aged cheeses, braised beef (stracotto alla pratese) and roast pork (porchetta).', 'src': [t5it.VT_CM_IT]}, 'foods': ['meat', 'poultry', 'pork', 'cheese'],
    'try': [{'id': 'it-barco-reale-di-carmignano', 'why': 'The younger, fruitier red from the same hills and blend'}, {'id': 'it-chianti-classico', 'why': 'Sangiovese-led Tuscan classic south of Florence'}, {'id': 'it-bolgheri', 'why': 'Coastal Tuscan reds led by Cabernet and Merlot'}],
    'producers': NO_TIERS8('Carmignano'),
}
C['it-morellino-di-scansano'] = {
    'checked': '2026-12-25', 'wine': 'Morellino di Scansano', 'colour': 'Red only', 'grape': 'Sangiovese',
    'say': NW_NOSAY('Morellino di Scansano', t5it.MS_DOCG),
    'taste': {'text': 'Bright ruby turning garnet with age. Scented, ethereal, intense and fine; dry, warm and lightly tannic, sometimes with a touch of wood.', 'src': [EU8(26303, 'Morellino di Scansano'), t5it.MASAF_MS]},
    'style': {'text': 'A coastal Tuscan Sangiovese red that is fruit-forward and ready young in its basic form, and fuller and wood-aged as Riserva.', 'src': [t5it.VT_MS, t5it.MS_DOCG]},
    'grapes': {'text': 'At least 85% Sangiovese (locally called Morellino), rising to 90% for Riserva. Other non-aromatic red grapes allowed in Tuscany may make up the rest.', 'src': [t5it.MS_DOCG, t5it.MASAF_MS]},
    'levels': {'text': 'Top Italian tier (DOCG). Basic wine is released from 1 March after harvest (min. 12.5% alcohol). Superiore needs 13% and releases from 1 January of the second year. Riserva ages at least two years (one in wood, min. 13%).', 'src': [t5it.MASAF_MS, t5it.VT_MS]},
    'area': {'text': 'Hills in the Maremma, in the province of Grosseto between the Ombrone and Albegna rivers: all of Scansano and parts of Campagnatico, Grosseto, Magliano in Toscana, Manciano, Roccalbegna and Semproniano, cooled by sea winds.', 'src': [t5it.MS_DOCG, t5it.VT_MS]},
    'temp': RED_TEMP, 'glass': RED_GLASS, 'decant': p4_gaps.decant_grape('Sangiovese'), 'age': p4_gaps.keep_grape('Sangiovese'),
    'food': {'text': 'Young bottles work across a meal, including vegetable pizza and Maremma soups like acquacotta. Older and Riserva wines pair with roasts, game, wild boar stew and pork cooked in wine.', 'src': [t5it.VT_MS]}, 'foods': ['meat', 'pork', 'veg', 'pasta'],
    'try': [{'id': 'it-maremma-toscana', 'why': 'The wider coastal Tuscan area with reds, whites and rosés'}, {'id': 'it-chianti-classico', 'why': 'Sangiovese from higher inland hills'}, {'id': 'it-brunello-di-montalcino', 'why': '100% Sangiovese aged for longer, inland to the north-east'}],
    'producers': NO_TIERS8('Morellino di Scansano'),
}
C['it-aglianico-del-vulture'] = {
    'checked': '2026-12-25', 'wine': 'Aglianico del Vulture', 'colour': 'Red only (still and sparkling)', 'grape': 'Aglianico',
    'say': NW_NOSAY('Aglianico del Vulture', t5it.AV_HOME),
    'taste': {'text': 'Ruby red. Fragrant, vinous and intense, with berries, stone fruit, spice and floral notes; dry to slightly off-dry, savoury, warm and firmly tannic.', 'src': [t5it.AV_HOME, EU8(25980, 'Aglianico del Vulture'), t5it.IT_VUL]},
    'style': {'text': 'A structured, savoury, late-ripening volcanic red (min. 12.5% alcohol). The rules also cover a bottle-fermented red sparkling wine (Spumante), from Brut to Extra Dry.', 'src': [t5it.AV_HOME, EU8(25980, 'Aglianico del Vulture')]},
    'grapes': {'text': '100% Aglianico (also called Aglianico del Vulture).', 'src': [t5it.MASAF_AV, EU8(25980, 'Aglianico del Vulture')]},
    'levels': {'text': 'DOC for still wine (released from 1 September of the year after harvest) and bottle-fermented Spumante (at least 9 months in the making). Aglianico del Vulture Superiore is a separate DOCG since 2010.', 'src': [t5it.MASAF_AV, t5it.BAS_T]},
    'area': {'text': 'High and middle hills on the east and south-east slopes of extinct volcano Monte Vulture (1,326 m) in northern Basilicata, province of Potenza, over volcanic tuff soils.', 'src': [EU8(25980, 'Aglianico del Vulture'), t5it.AV_HOME]},
    'temp': RED_TEMP, 'glass': RED_GLASS, 'decant': p4_gaps.decant_grape('Aglianico'),
    'age': {'text': 'Drink after at least a year, and even better five years after bottling, says Basilicata’s tourism agency; well-stored bottles keep for a very long time.', 'src': [t5it.BAS_T]},
    'food': {'text': 'Roast meats and aged local cheeses such as Pecorino di Filiano and caciocavallo.', 'src': [t5it.IT_VUL]}, 'foods': ['meat', 'cheese'],
    'try': [{'id': 'it-aglianico-del-vulture-superiore', 'why': 'The separate DOCG tier from the same volcanic slopes'}, {'id': 'it-taurasi', 'why': 'Aglianico in neighbouring Campania, aged for three years'}, {'id': 'it-aglianico-del-taburno', 'why': 'Aglianico from the limestone massif of Mount Taburno'}],
    'producers': IT_OLD('Aglianico del Vulture', 'a Basilicata Region press release of 2019'),
}
C['it-vermentino-di-gallura'] = {
    'checked': '2026-12-25', 'wine': 'Vermentino di Gallura', 'colour': 'White only (still, lightly fizzy, sparkling and passito)', 'grape': 'Vermentino',
    'say': NW_NOSAY('Vermentino di Gallura', t5it.VG_HOME),
    'taste': {'text': 'Straw yellow with greenish glints, turning golden in Superiore. Delicate flowers, ripe white fruit, Mediterranean herbs and a salty, mineral edge, often ending with a light almondy bitterness.', 'src': [t5it.VG_HOME, EU8(25254, 'Vermentino di Gallura'), t5it.IT_VG]},
    'style': {'text': 'A crisp, mineral, dry-to-off-dry coastal white (min. 12% alcohol; 13% for Superiore). Superiore often rests on its yeast lees or in wood. Frizzante, Spumante, late-harvest and sweet Passito styles are also made.', 'src': [t5it.VG_HOME, t5it.VG_REG]},
    'grapes': {'text': 'At least 95% Vermentino; up to 5% of other non-aromatic white grapes allowed in Sardinia may join it.', 'src': [t5it.VG_REG]},
    'levels': {'text': 'Top Italian tier (DOCG), with base Vermentino di Gallura (min. 12% alcohol) and Superiore (lower yield, min. 13%), both released from 15 January after harvest, plus Frizzante, Spumante, Vendemmia Tardiva and Passito.', 'src': [t5it.VG_REG]},
    'area': {'text': 'Gallura in north-east Sardinia, from sea level up to 500 m. Coarse sandy soils from weathered granite, warm Mediterranean weather with under 700 mm of rain a year, and constant sea winds.', 'src': [t5it.VG_HOME, t5it.VG_REG]},
    'temp': WHITE_TEMP, 'glass': WHITE_GLASS, 'decant': NO_DEC9('Vermentino di Gallura'), 'age': NO_AGE9('Vermentino di Gallura'),
    'food': {'text': 'Shellfish, molluscs, fish soups, roast fish and Gallura first courses; young bottles also work as an aperitif.', 'src': [t5it.IT_VG, t5it.VG_HOME]}, 'foods': ['seafood', 'pasta'],
    'try': [{'id': 'it-vermentino-di-sardegna', 'why': 'Island-wide Vermentino DOC across Sardinia'}, {'id': 'it-cannonau-di-sardegna', 'why': 'Sardinia’s signature red wine'}, {'id': 'it-colli-di-luni', 'why': 'Vermentino on the mainland border of Liguria and Tuscany'}],
    'producers': NO_TIERS8('Vermentino di Gallura'),
}

# Tier 5, second list, group 5 (26 Dec 2026): France
import t5_france2 as t5fr

C['fr-bandol'] = {
    'checked': '2026-12-26', 'wine': 'Bandol', 'colour': 'Red, rosé and white', 'grape': 'Mourvèdre, Grenache, Cinsaut',
    'say': [{'text': 'Bandol', 'ipa': '/bɑ̃.dɔl/ (French)', 'easy': 'bahn-DOL', 'src': [FRW('Bandol')]}],
    'taste': {'text': 'Red: black fruit, violet and liquorice when young, evolving into griotte cherry, spice, forest floor, leather and truffle. Rosé: pale salmon, structured and rounded. White: crisp attack with white flowers, citrus and orchard or exotic fruit.', 'src': [t5fr.BDL_3C]},
    'style': {'text': 'Powerful, structured Provençal reds built around late-ripening Mourvèdre, direct-press gastronomic rosés, and small-volume fresh whites. No alcohol enrichment (chaptalisation) is allowed, and harvesting is by hand.', 'src': [t5fr.BDL_3C, t5fr.BDL_CDC]},
    'grapes': {'text': 'Reds use 50 to 95% Mourvèdre blended with Grenache and Cinsaut (plus minor Carignan or Syrah). Rosés require at least 20% Mourvèdre. Whites are based on Clairette (at least 50%), Ugni Blanc and Bourboulenc.', 'src': [t5fr.BDL_3C, CDC6(4658, 'Bandol')]},
    'levels': {'text': 'One AOC with no sub-tiers. Red wines must age in wood for at least 18 months before release, and vines must reach their eighth year before yielding AOC red wine. Maximum yield is 40 hl/ha.', 'src': [t5fr.BDL_CDC, t5fr.BDL_3C]},
    'area': {'text': 'About 1,600 ha terraced in stone-walled restanques across eight Var communes facing the Gulf of Bandol, sheltered from northern winds by the Sainte-Baume massif. Arid, stony marl and limestone soils; roughly 3,000 hours of sunshine and 650 mm of rain a year.', 'src': [t5fr.BDL_GEO, t5fr.BDL_TERR, EU8(10478, 'Bandol')]},
    'temp': {'text': 'Rosé 8–10 °C (Provence wine board); general guide for whites 10–12 °C and reds 16–17 °C.', 'general': True, 'src': [t5fr.CIVP_ROSE, BIVB_TEMP]},
    'glass': MIX_GLASS9, 'decant': RED_DECANT,
    'age': {'text': 'Bandol rouge is built for long bottle ageing: bottles of 10, 20 or 25 years reward patience, says the Bandol winegrowers’ body. Mourvèdre also lets Bandol rosé keep longer than most rosés.', 'src': [t5fr.BDL_3C]},
    'food': NA('Not available: the Bandol winegrowers’ body notes wide table versatility for rosé and red, but names no specific dishes on the checked pages.'), 'foods': [],
    'try': [{'id': 'fr-cassis', 'why': 'Coastal Provençal neighbour famous for dry white wine'}, {'id': 'fr-palette', 'why': 'Small historic Provençal limestone enclave near Aix'}, {'id': 'fr-cotes-de-provence', 'why': 'The wide Provençal rosé, red and white appellation next door'}],
    'producers': NO_TIERS8('Bandol'),
}
C['fr-tavel'] = {
    'checked': '2026-12-26', 'wine': 'Tavel', 'colour': 'Rosé only', 'grape': 'Grenache, Cinsaut, Clairette',
    'say': [{'text': 'Tavel', 'ipa': '/ta.vɛl/ (French)', 'easy': 'tah-VEL', 'src': [FRW('tavel')]}],
    'taste': {'text': 'Deep salmon to ruby-tinted pink. Red berries (and sometimes banana) when young, evolving toward stone fruit, almond, liquorice, herbs, flint and spice; full, round palate with a long finish.', 'src': [t5fr.VR_TAV, t5fr.INAO_TAV]},
    'style': {'text': 'Dry rosé only — a structured, full-bodied, dark-tinted southern Rhône cru designed for the table rather than just summer aperitifs.', 'src': [t5fr.VR_TAV, t5fr.INAO_TAV, EU8(10546, 'Tavel')]},
    'grapes': {'text': 'Blended on a base of Grenache Noir with Cinsaut, Clairette, Bourboulenc, Mourvèdre, Picpoul, Syrah and smaller shares of Carignan and Calitor.', 'src': [t5fr.VR_TAV, CDC6(3147, 'Tavel')]},
    'levels': {'text': 'One Cru des Côtes du Rhône AOC with no sub-tiers. Recognised in 1936 as France’s first rosé AOC. Wines must be dry (at most 4 g/l fermentable sugar) and fall within a regulated colour-intensity band.', 'src': [t5fr.INAO_TAV, EU8(10546, 'Tavel')]},
    'area': {'text': 'About 781 ha (2025) on the right bank of the Rhône, 15 km north-west of Avignon, mainly in Tavel with a small part of Roquemaure (Gard). Mediterranean climate swept by the Mistral (about 2,700 hours of sunshine, 700 mm rain) over four free-draining soils: alluvial pebbles, sand, marly limestone and white Urgonian limestone slabs (lauzes).', 'src': [t5fr.VR_TAV, EU8(10546, 'Tavel')]},
    'temp': {'text': 'General guide for rosé wine: 10–12 °C.', 'general': True, 'src': [BIVB_TEMP]},
    'glass': NA('Not available: no checked source gives a glass for Tavel.'), 'decant': NO_DEC9('Tavel'),
    'age': {'text': 'Can be enjoyed young or in older vintages, say INAO and Inter Rhône (quoting Honoré de Balzac on its rare ability to age). No number of years is given.', 'src': [t5fr.INAO_TAV, t5fr.VR_TAV]},
    'food': {'text': 'Inter Rhône describes Tavel as a gastronomic rosé capable of accompanying a meal from starter to dessert, though the checked official pages name no single dish.', 'src': [t5fr.VR_TAV]}, 'foods': [],
    'try': [{'id': 'fr-lirac', 'why': 'Immediate right-bank Rhône cru neighbour making red, white and rosé'}, {'id': 'fr-chateauneuf-du-pape', 'why': 'Famous Rhône cru just across the river'}, {'id': 'fr-cotes-de-provence', 'why': 'Paler Mediterranean rosés further south-east'}],
    'producers': NO_TIERS8('Tavel'),
}
C['fr-rasteau'] = {
    'checked': '2026-12-26', 'wine': 'Rasteau (dry red and Vin Doux Naturel)', 'colour': 'Red (dry); plus sweet fortified red, amber, white and rosé', 'grape': 'Grenache, Syrah, Mourvèdre',
    'say': [{'text': 'Rasteau', 'na': 'The checked dictionary pages show no pronunciation for this name.', 'src': [FRW('Rasteau')]}],
    'taste': {'text': 'Dry red: deep ruby with ripe red and black fruit, garrigue herbs, spice, cocoa and liquorice when young, developing forest floor and roasted coffee with age. Sweet Vins Doux Naturels: flowers and honey (Blanc), kirsch and jam (Rosé), cherry and cocoa (Grenat), coffee, blond tobacco, dates and prune (Tuilé), gingerbread and pecan (Ambré), and walnut/truffle notes in Rancio.', 'src': [t5fr.RAS_G, t5fr.INAO_RAS]},
    'style': {'text': 'Two distinct faces: structured, generous dry reds from old Grenache vines, and fortified Vins Doux Naturels made by adding neutral grape spirit (mutage) during fermentation to keep natural grape sweetness.', 'src': [t5fr.INAO_RAS, t5fr.RAS_G]},
    'grapes': {'text': 'Dry reds require at least 50% Grenache Noir, typically paired with Syrah and Mourvèdre (plus minor Carignan and other Rhône varieties). Sweet Vins Doux Naturels are made from Grenache Noir, Gris and Blanc.', 'src': [t5fr.VR_RAS, t5fr.INAO_RAS]},
    'levels': {'text': 'Cru des Côtes du Rhône AOC for dry red (since 2010) alongside AOC Rasteau Vin Doux Naturel (since 1944). VDN ageing mentions reflect cellar maturation before sale: under 30 months (Blanc, Rosé, Grenat), over 30 months oxidative (Ambré, Tuilé), at least 5 years (Hors d’âge), plus Rancio.', 'src': [t5fr.INAO_RAS, t5fr.RAS_G]},
    'area': {'text': 'South-facing amphitheatre of hills up to 360 m in northern Vaucluse (mainly Rasteau, with small VDN plots in Sablet and Cairanne), facing Mont Ventoux and the Dentelles de Montmirail. Mosaic of blue and red marls, sandy safre and stony Quaternary terraces, sheltered from the Mistral.', 'src': [t5fr.RAS_T, t5fr.INAO_RAS, EU8(10616, 'Rasteau')]},
    'temp': {'text': '14–16 °C for dry Rasteau red, says the Rasteau growers’ site. No temperature is given there for the sweet Vins Doux Naturels.', 'src': [t5fr.RAS_G]},
    'glass': RED_GLASS, 'decant': RED_DECANT,
    'age': {'text': 'Dry Rasteau reds keep for 8 to 10 years, says the Rasteau growers’ site. No bottle-keeping figure is given for the sweet Vins Doux Naturels.', 'src': [t5fr.RAS_G]},
    'food': {'text': 'Young dry reds with roasted vegetables, aged charcuterie, duck breast, matured meats, fresh or aged cheeses, red-fruit desserts or dark chocolate; mature bottles with seven-hour lamb, pork tenderloin with morels, black truffles and aged cheeses.', 'src': [t5fr.RAS_G]}, 'foods': ['meat', 'poultry', 'pork', 'veg', 'cheese'],
    'try': [{'id': 'fr-gigondas', 'why': 'Neighbouring southern Rhône cru beneath the Dentelles de Montmirail'}, {'id': 'fr-vacqueyras', 'why': 'Another Grenache-led southern Rhône cru just south'}, {'id': 'fr-cairanne', 'why': 'Immediate neighbour sharing the Cairanne–Rasteau ridge'}],
    'producers': NO_TIERS8('Rasteau'),
}
C['fr-banyuls'] = {
    'checked': '2026-12-26', 'wine': 'Banyuls (Vin Doux Naturel)', 'colour': 'Sweet fortified red, amber, rosé and white', 'grape': 'Grenache, Grenache Gris, Grenache Blanc',
    'say': [{'text': 'Banyuls', 'ipa': '/ba.ɲuls/ (French)', 'easy': 'bahn-YOOLS', 'src': [FRW('banyuls')]}],
    'taste': {'text': 'Rimage (reductively aged red): black fruit and cherry. Blanc: flowers, citrus and white peach. Rosé: fresh strawberry. Oxidative Ambré and Traditionnel: dried figs, prunes, spices, mocha and tobacco.', 'src': [t5fr.INAO_BAN, t5fr.ROU_BP]},
    'style': {'text': 'A fortified Vin Doux Naturel (at least 15% alcohol and 45 g/l residual sugar), made in either fresh, fruit-focused styles aged away from air (Rimage, Blanc, Rosé) or long-aged oxidative styles (Traditionnel, Ambré, Hors d’âge, Rancio).', 'src': [t5fr.INAO_BAN, EU8(11634, 'Banyuls')]},
    'grapes': {'text': 'Built on Grenache Noir, Gris and Blanc — with Grenache Noir leading Rimage and Traditionnel, and Grenache Blanc, Grenache Gris, Macabeu and Tourbat leading Blanc and Ambré (plus minor Carignan, Cinsaut, Mourvèdre, Syrah and Muscat).', 'src': [CDC6(5061, 'Banyuls'), t5fr.INAO_BAN]},
    'levels': {'text': 'AOC Banyuls covers Rimage, Blanc, Rosé, Ambré, Traditionnel, Hors d’âge and Rancio, distinguished by colour and cellar ageing before release. Banyuls Grand Cru is a separate, stricter red-only AOC.', 'src': [t5fr.INAO_BAN, t5fr.BAN_OT]},
    'area': {'text': 'France’s southernmost mainland vineyard, across four coastal Pyrénées-Orientales ports on the Côte Vermeille: Banyuls-sur-Mer, Collioure, Port-Vendres and Cerbère. Steep, non-mechanisable terraces up to 400–500 m cut into vertical brown Cambrian schist, held by dry-stone walls where the Pyrenees meet the Mediterranean.', 'src': [EU8(11634, 'Banyuls'), t5fr.INAO_BAN, t5fr.BAN_OT]},
    'temp': {'text': 'White and rosé Banyuls 8–12 °C; young red Rimage 12–13 °C; aged oxidative Banyuls 13–15 °C.', 'src': [t5fr.ROU_FP]},
    'glass': NA('Not available: no checked source gives a glass for Banyuls.'), 'decant': NO_DEC9('Banyuls'), 'age': NO_AGE9('Banyuls'),
    'food': {'text': 'Rosé with melon, sweet-and-sour pork or Thai dishes; white with tapas, dried fruit or Indian curry; Ambré with nuts and blue cheese such as Roquefort or Stilton; Rimage with rich meat stews or bitter dark chocolate; aged Traditionnel with foie gras, spiced Asian dishes or chocolate desserts.', 'src': [t5fr.ROU_BP, t5fr.ROU_FP]}, 'foods': ['meat', 'pork', 'cheese'],
    'try': [{'id': 'fr-banyuls-grand-cru', 'why': 'The stricter red-only sibling AOC on the same schist terraces'}, {'id': 'fr-collioure', 'why': 'Dry red, rosé and white wines from the exact same four coastal villages'}, {'id': 'fr-maury', 'why': 'Inland Roussillon Grenache Vin Doux Naturel on black schist'}],
    'producers': IT_OLD('Banyuls', '2018, 2019, 2021 and 2022 articles on the Wines of Roussillon (CIVR) site'),
}
C['fr-limoux'] = {
    'checked': '2026-12-26', 'wine': 'Limoux (still white, still red, Blanquette and Méthode Ancestrale)', 'colour': 'White (sparkling and still) and red', 'grape': 'Mauzac, Chardonnay, Chenin',
    'say': [{'text': 'Limoux', 'ipa': '/li.mu/ (French)', 'easy': 'lee-MOO', 'src': [FRW('Limoux')]}],
    'taste': {'text': 'Blanquette de Limoux: pale yellow with vigorous bubbles, green apple, spring blossom and honey. Méthode Ancestrale: golden, lightly sweet, with stewed apple, acacia and honey. Still Limoux blanc: vanilla, candied fruit and toasted hazelnut (Chardonnay), white flowers, peach and minerality (Chenin) or green apple and pear (Mauzac). Limoux rouge: prune, leather and liquorice or ripe red fruit, spice and garrigue.', 'src': [t5fr.LMX_BLQ, t5fr.LMX_MA, t5fr.LMX_W, t5fr.LMX_R]},
    'style': {'text': 'Both sparkling and still wines from a cool Pyrenean-foothill crossroads. Blanquette de Limoux uses traditional bottle fermentation; Méthode Ancestrale finishes a single natural fermentation in bottle at 6–7% alcohol; still Limoux blanc is barrel-fermented and aged on lees; Limoux rouge blends Atlantic and Mediterranean reds.', 'src': [t5fr.LMX_BLQ, t5fr.LMX_MA, t5fr.LMX_W, t5fr.LMX_R]},
    'grapes': {'text': 'Blanquette de Limoux is at least 90% Mauzac (with up to 10% Chardonnay/Chenin) and Méthode Ancestrale is Mauzac. Limoux blanc uses Chardonnay, Chenin and Mauzac. Limoux rouge blends at least three grapes: 45–70% Merlot, at least 20% Côt, Syrah and/or Grenache, and up to 35% Cabernet Franc/Cabernet Sauvignon.', 'src': [t5fr.LMX_BLQ, t5fr.LMX_MA, t5fr.LMX_R, CDC6(6203, 'Limoux')]},
    'levels': {'text': 'AOC Limoux covers four distinct styles (Blanquette de Limoux, Limoux Méthode Ancestrale, Limoux blanc and Limoux rouge); Crémant de Limoux is a separate AOC. Blanquette rests 9 months on lees; still Limoux blanc must ferment and age in oak casks until at least 1 May after harvest.', 'src': [t5fr.LMX_VIN, t5fr.LMX_BLQ, t5fr.LMX_W]},
    'area': {'text': 'South of Carcassonne along the Aude valley and its tributaries (about 7,800 ha across the Limoux area), rising from 100–250 m in northern hills to 300–500 m toward the Pyrenees. Light, stony clay-limestone and molasse soils across four climatic zones: Méditerranéen, Autan, Océanique and Haute-Vallée.', 'src': [t5fr.LMX_VIN, EU8(10625, 'Limoux')]},
    'temp': {'text': 'Blanquette de Limoux 6–7 °C; Limoux blanc 10 °C; Limoux rouge 17 °C.', 'src': [t5fr.LMX_BLQ, t5fr.LMX_W, t5fr.LMX_R]},
    'glass': MIX_GLASS9, 'decant': NO_DEC9('Limoux'),
    'age': {'text': 'Blanquette de Limoux is best enjoyed within the first two years of purchase, says the Limoux wine syndicat. No keeping figure is given there for still Limoux blanc, Limoux rouge or Méthode Ancestrale.', 'src': [t5fr.LMX_BLQ]},
    'food': {'text': 'Dry Blanquette through a meal and medium-dry with chocolate desserts; Méthode Ancestrale at the end of a meal; Limoux blanc with shellfish, fish, foie gras and mature goat’s cheese, Cantal or Pyrenean sheep’s cheese; young Limoux rouge with grilled meats and mature bottles with slow-simmered dishes.', 'src': [t5fr.LMX_BLQ, t5fr.LMX_MA, t5fr.LMX_W, t5fr.LMX_R]}, 'foods': ['seafood', 'meat', 'cheese'],
    'try': [{'id': 'fr-cremant-de-limoux', 'why': 'Chardonnay- and Chenin-led sparkling sibling AOC from the same hills'}, {'id': 'fr-corbieres', 'why': 'Warmer Mediterranean Languedoc reds immediately to the east'}, {'id': 'fr-languedoc', 'why': 'The broader Languedoc regional appellation'}],
    'producers': NO_TIERS8('Limoux'),
}
C['fr-jurancon'] = {
    'checked': '2026-12-26', 'wine': 'Jurançon (dry and sweet white)', 'colour': 'White only: dry, sweet and late-harvest', 'grape': 'Petit Manseng, Gros Manseng',
    'say': [{'text': 'Jurançon', 'ipa': '/ʒy.ʁɑ̃.sɔ̃/ (French)', 'easy': 'zhoo-rahn-SOHN', 'src': [WIKT5('juran%C3%A7on')]}],
    'taste': {'text': 'Dry Jurançon sec: expressive citrus and exotic fruit, crisp acidity balanced by richness, adding woody and spicy notes after longer cellar ageing. Sweet Jurançon: pineapple, citrus and passion fruit when young, turning to white flowers, honey, toasted notes, dried fruit and spice with age. Vendanges Tardives: dried apricot, walnut, honey, quince paste and gingerbread.', 'src': [t5fr.JUR_TYP, t5fr.INAO_JUR, EU8(26365, 'Jurançon')]},
    'style': {'text': 'Vibrant, high-acid white wines from late-ripening native Pyrenean grapes: crisp dry Jurançon sec, balanced sweet/moelleux Jurançon, and rich Vendanges Tardives from berries naturally dried on the vine by warm autumn foehn winds. Grapes are hand-picked, often in multiple passes.', 'src': [t5fr.INAO_JUR, t5fr.JUR_TYP]},
    'grapes': {'text': 'Principal varieties are Petit Manseng and Gros Manseng; accessory local varieties Camaralet de Lasseube, Courbu, Petit Courbu and Lauzet are also permitted. Vendanges Tardives may use only Petit Manseng and Gros Manseng.', 'src': [t5fr.LEGI_JUR, t5fr.INAO_JUR]},
    'levels': {'text': 'Three styles within one AOC: Jurançon sec (dry, at most 4 g/l fermentable sugar), Jurançon (sweet/moelleux, AOC since 1936), and Jurançon Vendanges Tardives (from berries dried on the vine and picked from November onwards).', 'src': [t5fr.INAO_JUR, t5fr.LEGI_JUR, EU8(26365, 'Jurançon')]},
    'area': {'text': 'Steep terraced hills and natural amphitheatres on the Pyrenean foothills of Béarn (Pyrénées-Atlantiques), south of Pau, over clayey-siliceous soils and pebble-rich Jurançon conglomerates (poudingues). Oceanic climate warmed in autumn by a dry south foehn wind.', 'src': [t5fr.INAO_JUR, EU8(26365, 'Jurançon')]},
    'temp': WHITE_TEMP, 'glass': WHITE_GLASS, 'decant': NO_DEC9('Jurançon'),
    'age': {'text': 'Dry Jurançon sec can keep for a few years while retaining freshness; sweet Jurançon evolves for years or decades; Vendanges Tardives has an ageing potential of 20 years, says INAO.', 'src': [t5fr.INAO_JUR, EU8(26365, 'Jurançon')]},
    'food': {'text': 'INAO pairs Jurançon across a meal and especially with south-west French specialities such as foie gras and sheep’s cheese.', 'src': [t5fr.INAO_JUR]}, 'foods': ['cheese'],
    'try': [{'id': 'fr-pacherenc-du-vic-bilh', 'why': 'Dry and sweet Manseng whites from neighbouring Gascony/Béarn hills'}, {'id': 'fr-madiran', 'why': 'Tannat-led red neighbour sharing the Vic-Bilh slopes'}, {'id': 'fr-bearn', 'why': 'Neighbouring Pyrenean-foothill appellation for red, rosé and white'}],
    'producers': NO_TIERS8('Jurançon'),
}
C['fr-arbois'] = {
    'checked': '2026-12-26', 'wine': 'Arbois (red, white, rosé, Vin Jaune and Vin de Paille)', 'colour': 'Red, white, rosé, golden Vin Jaune and sweet Vin de Paille', 'grape': 'Poulsard, Trousseau, Savagnin',
    'say': [{'text': 'Arbois', 'ipa': '/aʁ.bwa/ (French)', 'easy': 'ahr-BWAH', 'src': [FRW('Arbois')]}],
    'taste': {'text': 'Poulsard: pale pastel ruby with red berries, wild black fruit and fresh peppery spice. Trousseau: deeper ruby, cherry, strawberry, white pepper and forest floor with firmer tannins. Chardonnay: white flowers, citrus and peach. Savagnin (and Vin Jaune): green apple, fresh walnut, hazelnut, curry, saffron and ginger. Vin de Paille: dried fruit, candied raisin, caramel and honey.', 'src': [t5fr.JV_G15]},
    'style': {'text': 'The Jura’s largest appellation, producing roughly 70% of the region’s reds alongside floral and oxidative whites, dry sous-voile Vin Jaune and sweet dried-grape Vin de Paille.', 'src': [t5fr.JV_ARB, t5fr.JV_G15]},
    'grapes': {'text': 'All five Jura varieties: Poulsard (Ploussard), Trousseau and Pinot Noir for reds and rosés; Chardonnay and Savagnin for whites. Vin Jaune is 100% Savagnin.', 'src': [t5fr.JV_ARB, CDC6(7262, 'Arbois')]},
    'levels': {'text': 'France’s first wine AOC (15 May 1936). The village of Pupillin may append its name (“Arbois Pupillin”). Traditional mentions cover Vin Jaune (at least 6 years and 3 months under yeast veil in oak, bottled in a 62 cl clavelin) and Vin de Paille (bunches dried for at least 6 weeks, aged at least 2 years in wood).', 'src': [t5fr.JV_ARB, t5fr.JV_G15, t5fr.JV_PAT, EU8(10542, 'Arbois')]},
    'area': {'text': 'About 766 ha across 12–13 communes around Arbois on the western Revermont edge of the Jura massif, at 250 to 400 m. Deep variegated Triassic and Lower Jurassic marls and clays softened by limestone scree from the plateau cliffs above.', 'src': [t5fr.JV_ARB, EU8(10542, 'Arbois')]},
    'temp': {'text': 'Rosé 8–10 °C; floral whites 10–13 °C; Savagnin whites 12–15 °C; Poulsard 11–13 °C; Pinot Noir 13–15 °C; Trousseau 13–16 °C; Vin Jaune 14–16 °C; Vin de Paille chilled to cool.', 'src': [t5fr.JV_G15]},
    'glass': MIX_GLASS9,
    'decant': {'text': 'Vin Jaune may be decanted a few hours after uncorking, says the Jura wine council. No decanting advice is given for the other Arbois styles.', 'src': [t5fr.JV_G15]},
    'age': {'text': 'Poulsard is best within 5 to 8 years and Trousseau within 10 years, says the Jura wine council; Jura Vin Jaune keeps in bottle for decades. No figure is given in the checked sources for Arbois Chardonnay, Pinot Noir or Vin de Paille.', 'src': [t5fr.JV_G15, t5fr.INAO_CC]},
    'food': {'text': 'Floral whites with quiche, grilled fish, scallops or cured ham; Poulsard with charcuterie, Morteau sausage or fish; Trousseau with grilled beef, game in sauce or Morbier; Vin Jaune with poultry and morels in cream or aged Comté; Vin de Paille with foie gras, blue cheese or chocolate.', 'src': [t5fr.JV_FOOD, t5fr.JV_G15]}, 'foods': ['meat', 'poultry', 'pork', 'seafood', 'cheese'],
    'try': [{'id': 'fr-chateau-chalon', 'why': 'Small Jura enclave dedicated solely to Savagnin Vin Jaune'}, {'id': 'fr-cotes-du-jura', 'why': 'The broader Jura appellation across the region'}, {'id': 'fr-l-etoile', 'why': 'White-only Jura appellation on fossil-rich marls'}],
    'producers': NO_TIERS8('Arbois'),
}
C['fr-chateau-chalon'] = {
    'checked': '2026-12-26', 'wine': 'Château-Chalon (Vin Jaune)', 'colour': 'Golden dry white (Vin Jaune) only', 'grape': 'Savagnin',
    'say': [{'text': 'Château-Chalon', 'na': 'The checked pages give no pronunciation, and Wiktionary shows none for this name.', 'src': [t5fr.JV_CC]}],
    'taste': {'text': 'Deep golden yellow. Intense “goût de jaune” with walnut, hazelnut, green almond, ripe apple, candied fruit, forest floor and spices (curry, saffron, ginger, cinnamon, nutmeg); dry, powerful, complex and exceptionally long.', 'src': [t5fr.INAO_CC, t5fr.JV_G15, EU8(11579, 'Château-Chalon')]},
    'style': {'text': 'Exclusively dry Vin Jaune (at most 3 g/l fermentable sugar, min. 12% natural alcohol), aged untouched for at least six years and three months in oak casks without topping up so a surface veil of yeast (voile) develops. Bottled only in the 62 cl clavelin.', 'src': [t5fr.INAO_CC, t5fr.JV_G15, EU8(11579, 'Château-Chalon')]},
    'grapes': {'text': '100% Savagnin, the only grape permitted.', 'src': [t5fr.JV_CC, CDC6(2230, 'Château-Chalon')]},
    'levels': {'text': 'One single-style AOC (since 29 May 1936), widely regarded as the benchmark appellation for Vin Jaune. Every year since 1958 a special pre-harvest commission inspects the vineyards and may withhold the appellation if grapes fall short.', 'src': [t5fr.JV_CC, t5fr.INAO_CC]},
    'area': {'text': 'About 60 ha on steep south- and south-west-facing slopes at 250 to 400 m below the cliff-top medieval village of Château-Chalon, at the mouth of the Baume-les-Messieurs valley in the Jura. Grey-blue Lower Jurassic marls topped by limestone scree beneath heat-storing cliffs.', 'src': [t5fr.JV_CC, t5fr.INAO_CC, EU8(11579, 'Château-Chalon')]},
    'temp': {'text': '14–16 °C (chambré), says the Jura wine council.', 'src': [t5fr.JV_G15, t5fr.JV_FOOD]},
    'glass': WHITE_GLASS,
    'decant': {'text': 'May be decanted a few hours after uncorking, says the Jura wine council.', 'src': [t5fr.JV_G15]},
    'age': {'text': 'Keeps in bottle for 50 to 100 years while retaining and intensifying its character, says INAO.', 'src': [t5fr.INAO_CC]},
    'food': {'text': 'Aged Comté and other strong cheeses, poultry or fish in cream sauce, morel mushroom croûte, escargots, crayfish, foie gras, spiced dishes and walnut cake.', 'src': [t5fr.JV_G15, t5fr.JV_FOOD]}, 'foods': ['poultry', 'seafood', 'cheese'],
    'try': [{'id': 'fr-arbois', 'why': 'Jura’s largest appellation, making reds, whites, Vin Jaune and Vin de Paille'}, {'id': 'fr-l-etoile', 'why': 'Neighbouring white-only Jura appellation that also makes Vin Jaune'}, {'id': 'fr-cotes-du-jura', 'why': 'Wider Jura appellation spanning all traditional Jura styles'}],
    'producers': NO_TIERS8('Château-Chalon'),
}
C['fr-corse'] = {
    'checked': '2026-12-26', 'wine': 'Corse (Vin de Corse)', 'colour': 'Red, rosé and white', 'grape': 'Nielluccio, Sciaccarello, Vermentino',
    'say': [{'text': 'Corse', 'ipa': '/kɔʁs/ (French)', 'easy': 'kors', 'src': [WIKT5('Corse')]}],
    'taste': {'text': 'Reds: fairly deep colour, fruit with liquorice and leather nuances, balancing power and finesse on a silky, long palate. Rosés: delicately fruity with smoky and peppery notes. Whites: crisp, lively and floral.', 'src': [t5fr.COR_AOP, EU8(10482, 'Corse')]},
    'style': {'text': 'Dry coastal Mediterranean wines shaped by native Corsican grapes. Reds represent about 30% of AOP Corse output alongside fresh rosés and aromatic Vermentino-led whites.', 'src': [EU8(10482, 'Corse'), t5fr.COR_AOP]},
    'grapes': {'text': 'Reds rely mainly on Nielluccio (Niellucciu) and Sciaccarello (Sciaccarellu) with Grenache and Syrah. Whites must contain at least 75% Vermentino (Vermentinu). Sixteen varieties in total are permitted.', 'src': [EU8(10482, 'Corse'), CDC6(2626, 'Corse')]},
    'levels': {'text': 'Corsica’s sole regional AOC (“Corse” or “Vin de Corse”). Five stricter village denominations sit within it: Corse Calvi, Corse Coteaux du Cap Corse, Corse Figari, Corse Porto-Vecchio and Corse Sartène. Patrimonio and Ajaccio are separate Cru AOCs.', 'src': [t5fr.COR_AOP]},
    'area': {'text': 'Defined across 110 coastal communes of Haute-Corse and Corse-du-Sud (with the regional AOP Corse focused on about 1,593 ha along the eastern plain between Bastia and Solenzara backed by 1,000 m peaks). Granite in the west and south, schist in the north-east and Quaternary sediments along the eastern coast, moderated by the sea.', 'src': [t5fr.COR_AOP, EU8(10482, 'Corse')]},
    'temp': {'text': 'General guide by style: whites and rosés 10–12 °C, fuller whites 12–14 °C; reds 16–17 °C.', 'general': True, 'src': [BIVB_TEMP]},
    'glass': MIX_GLASS9, 'decant': NO_DEC9('Corse'), 'age': NO_AGE9('Corse'),
    'food': NA('Not available: no checked official page names specific food pairings for AOP Corse as a whole.'), 'foods': [],
    'try': [{'id': 'fr-patrimonio', 'why': 'Corsica’s first Cru AOC, known for Nielluccio reds on limestone'}, {'id': 'fr-ajaccio', 'why': 'Granite-hill Cru AOC on the west coast, home of Sciaccarello'}, {'id': 'it-vermentino-di-gallura', 'why': 'Vermentino across the Strait of Bonifacio in northern Sardinia'}],
    'producers': NO_TIERS8('Corse'),
}

# Pages kept as a file: written straight into data/curated once, with no entry in this script (Prosecco, 10.153)
for _f in sorted((ROOT / 'pipeline/config/curated_pages').glob('*.json')):
    assert _f.stem not in C, f'{_f.stem} is both a file and an entry here'
    C[_f.stem] = {k: v for k, v in json.loads(_f.read_text('utf8')).items() if k != 'id'}

# ---- Tier 5, second list, group 6 (26 Dec 2026): 9 wine areas of Germany and Austria ----
import t5_de_at as t5da

C['de-rheinhessen'] = {
    'checked': '2026-12-26', 'wine': 'Rheinhessen Riesling, Silvaner and Pinot', 'colour': 'Mostly white (75%) and red (25%)', 'grape': 'Riesling, Müller-Thurgau, Silvaner',
    'say': [{'text': 'Rheinhessen', 'na': 'The checked German Wiktionary pages show no entry for this name.', 'src': [t5da.DWI_RH]}],
    'taste': {'text': 'Riesling: peach, apple and racy acidity, often mineral from the red-slate Roter Hang above the Rhine. Silvaner: discreetly fragrant with herb and gooseberry notes. Pinot Blanc: pale yellow with a gentle nutty aroma and crisp acidity.', 'src': [D_RI, t5da.DWI_SILV, t5da.DWI_WB, t5da.DWI_RH]},
    'style': {'text': 'Germany’s largest wine region spans fresh everyday whites and reds to top dry single-vineyard Riesling and Silvaner, plus Prädikat sweet wines and sparkling Sekt.', 'src': [t5da.DWI_RH, EU8(10866, 'Rheinhessen')]},
    'grapes': {'text': 'White grapes cover 75% of 27,657 ha (2025): Riesling leads with 5,471 ha, followed by Müller-Thurgau (3,761 ha), Pinot Gris (2,462 ha, Germany’s largest), Silvaner (1,763 ha, about 43% of Germany’s total), Chardonnay (1,187 ha) and Pinot Blanc. Reds (25%) are led by Dornfelder, Pinot Noir and Portugieser.', 'src': [t5da.DWI_RH, t5da.DWI_DF]},
    'levels': DE_LEVELS,
    'area': {'text': 'Rolling hill country between Mainz, Worms, Alzey and Bingen, framed by the great curve of the Rhine to the north and east and the Nahe to the west. Mild, low-rainfall climate on loess, limestone and loam, with famous red slaty-sandy Rotliegendes soils on the steep riverfront slopes of Nierstein and Nackenheim.', 'src': [t5da.DWI_RH, t5da.DWI_GLOCK]},
    'temp': DE_MIX_TEMP, 'glass': DE_MIX_GLASS, 'decant': DE_DECANT('Rheinhessen wines'),
    'age': {'text': 'For Riesling, the main grape: best from a year after the harvest, and many need a few years; top wines keep almost without limit. Müller-Thurgau is generally best drunk in its first years after harvest.', 'src': [D_RI, t5da.DWI_MT_SEM]},
    'food': {'text': 'For Riesling and Pinot Blanc, major white grapes: grilled fish, seafood, veal, pork, poultry or mushrooms in cream sauce; off-dry Riesling with Thai curry; sweet Riesling with blue cheese.', 'src': [D_SEA, D_MUSH, D_BBQ, D_CHEESE, t5da.DWI_WB]}, 'foods': ['seafood', 'poultry', 'pork', 'veg', 'cheese'],
    'try': [{'id': 'de-pfalz', 'why': 'The southern neighbour, Germany’s second-largest region and biggest Riesling producer'}, {'id': 'de-nahe', 'why': 'Just across the Nahe river to the west, with Riesling on varied volcanic and slate soils'}, {'id': 'de-rheingau', 'why': 'Across the Rhine to the north, renowned for south-facing Riesling slopes'}],
    'producers': DE_TIERS('Rheinhessen'),
}
C['de-wurttemberg'] = {
    'checked': '2026-12-26', 'wine': 'Württemberg reds (Lemberger, Trollinger) and Riesling', 'colour': 'Mostly red (65%) and white (35%)', 'grape': 'Riesling, Lemberger, Trollinger',
    'say': [{'text': 'Württemberg', 'ipa': '[ˈvʏʁtəmbɛʁk]', 'easy': 'VURT-tem-bairk', 'src': [WIKTDE('W%C3%BCrttemberg')]}],
    'taste': {'text': 'Trollinger: light ruby red, fresh and juicy with wild-cherry and faint muscat notes. Lemberger (Blaufränkisch): deeper red, fruity and spicy, gaining warmth and tannin structure in oak. Riesling: fruity with lively acidity.', 'src': [t5da.DWI_TROL, t5da.DWI_LEMB, D_RI]},
    'style': {'text': 'Germany’s foremost red-wine region in the south, spanning light everyday Trollinger and summery co-fermented Schillerwein (from red and white grapes) to structured dry Lemberger, Schwarzriesling and Spätburgunder, alongside fresh Riesling whites.', 'src': [t5da.DWI_WU, t5da.DWI_TROL, t5da.DWI_LEMB]},
    'grapes': {'text': 'Red grapes cover 65% (6,721 ha) of 10,694 ha (2025): Lemberger (1,661 ha), Trollinger (1,614 ha), Spätburgunder (1,242 ha) and Schwarzriesling (1,030 ha) lead. Riesling (1,995 ha) accounts for about half of the white plantings, alongside Kerner and Müller-Thurgau.', 'src': [t5da.DWI_WU]},
    'levels': DE_LEVELS,
    'area': {'text': 'Germany’s fourth-largest wine region, centred on the Neckar valley around Stuttgart and Heilbronn and extending into the sheltered valleys of the Rems, Enz, Kocher, Jagst and Tauber, plus Lake Constance. High share of steep terraced slopes; more than 50 cooperatives market about 80% of the region’s wine.', 'src': [t5da.DWI_WU]},
    'temp': DE_MIX_TEMP, 'glass': DE_MIX_GLASS, 'decant': DE_DECANT('Württemberg wines'),
    'age': {'text': 'Light Trollinger needs no multi-year cellaring and is ready to drink in the year after harvest, says the German Wine Institute. Riesling is best from a year after harvest, with top wines keeping almost without limit; no exact year range is given for Lemberger.', 'src': [t5da.DWI_TROL, D_RI]},
    'food': {'text': 'Trollinger with hearty cold snacks (Brotzeit), pale meats or fresh mild cheese; structured Lemberger with Swabian roast beef with onions (Zwiebelrostbraten), braised meats, game, lamb or aged mountain cheese.', 'src': [t5da.DWI_TROL, t5da.DWI_LEMB]}, 'foods': ['meat', 'pork', 'cheese'],
    'try': [{'id': 'de-baden', 'why': 'The western neighbour across Baden-Württemberg, Germany’s Pinot Noir heartland'}, {'id': 'de-franken', 'why': 'Immediately to the north-east, known for dry Silvaner in Bocksbeutel bottles'}, {'id': 'at-burgenland', 'why': 'Austria’s home of Lemberger under its Austrian name, Blaufränkisch'}],
    'producers': DE_TIERS('Württemberg'),
}
C['de-sachsen'] = {
    'checked': '2026-12-26', 'wine': 'Sachsen (Saxony) cool-climate whites', 'colour': 'Mostly white (81%) and red (19%)', 'grape': 'Riesling, Müller-Thurgau, Pinot Blanc',
    'say': [{'text': 'Sachsen', 'ipa': '[ˈzaksn̩]', 'easy': 'ZAHK-sen', 'src': [WIKTDE('Sachsen')]}],
    'taste': {'text': 'Riesling: peach, apple and lively acidity. Pinot Blanc (Weißburgunder): delicate apple, pear and light nutty notes. Müller-Thurgau: light, floral and gently aromatic with mild to crisp acidity.', 'src': [D_RI, t5da.DWI_WB, t5da.DWI_MT_SEM]},
    'style': {'text': 'Small-production, cool-climate continental wines — predominantly crisp, aromatic dry whites plus traditional-method sparkling wine and limited Pinot Noir reds — mostly enjoyed within Saxony itself.', 'src': [t5da.DWI_SA, t5da.VDP_SSU]},
    'grapes': {'text': 'White grapes cover 81% of 531 ha (2025): Riesling leads (75 ha), alongside Müller-Thurgau, Pinot Blanc, Pinot Gris and Traminer. Goldriesling (28 ha) is a rare regional speciality grown almost exclusively in Saxony. Reds (19%) are led by Pinot Noir (45 ha).', 'src': [t5da.DWI_SA]},
    'levels': DE_LEVELS,
    'area': {'text': 'Germany’s easternmost wine region, stretching about 55 km along the upper Elbe valley at 51° N around Pirna, Dresden, Radebeul, Meissen and Diesbar-Seußlitz (plus small outlying parcels near Wittenberg). Steep dry-stone terraced slopes of weathered granite and gneiss, plus loess and sand; continental climate with warm days, cool nights and 1,600 hours of sunshine.', 'src': [t5da.DWI_SA, EU8(11680, 'Sachsen')]},
    'temp': DE_MIX_TEMP, 'glass': DE_MIX_GLASS, 'decant': DE_DECANT('Saxon wines'),
    'age': {'text': 'For Riesling, the leading grape: best from a year after harvest, with top wines keeping almost without limit. Müller-Thurgau is best drunk in its first years after harvest.', 'src': [D_RI, t5da.DWI_MT_SEM]},
    'food': {'text': 'For Riesling and Pinot Blanc, the main white grapes: seafood, grilled fish, veal, pork, poultry or mushrooms in cream sauce; local wine taverns serve Saxon wines with hearty regional dishes.', 'src': [t5da.DWI_SA, t5da.DWI_WB, D_SEA, D_MUSH]}, 'foods': ['seafood', 'poultry', 'pork', 'veg'],
    'try': [{'id': 'de-saale-unstrut', 'why': 'Germany’s northernmost region 160 km west, sharing a cool continental 51st-parallel climate'}, {'id': 'de-franken', 'why': 'Dry continental German whites further south-west along the Main'}, {'id': 'de-mittelrhein', 'why': 'Another tiny German river-valley region of steep terraced slopes'}],
    'producers': DE_TIERS('Sachsen'),
}
C['de-saale-unstrut'] = {
    'checked': '2026-12-26', 'wine': 'Saale-Unstrut dry whites and sparkling Sekt', 'colour': 'Mostly white, with some red', 'grape': 'Weißburgunder (Pinot Blanc), Müller-Thurgau, Riesling',
    'say': [{'text': 'Saale-Unstrut', 'ipa': '[ˈzaːlə] · [ˈʊnstʁuːt]', 'easy': 'ZAH-luh OON-shtroot', 'src': [WIKTDE('Saale'), WIKTDE('Unstrut')]}],
    'taste': {'text': 'Delicate, crisp and clearly defined cool-climate wines. Pinot Blanc: pale yellow, lightly nutty with crisp acidity. Müller-Thurgau: light, gently floral and fruity. Silvaner: discreetly herbal.', 'src': [t5da.DWI_SU, t5da.DWI_WB, t5da.DWI_MT_SEM, t5da.DWI_SILV]},
    'style': {'text': 'Mainly dry, fine-boned, refreshing white wines shaped by long ripening and low average yields (about 50 hl/ha), alongside traditional sparkling Sekt and small amounts of red wine; almost all output is drunk regionally.', 'src': [t5da.DWI_SU, t5da.WBV_SU]},
    'grapes': {'text': 'Across 868 ha (2025), Pinot Blanc (Weißburgunder, 116 ha) and Müller-Thurgau (110 ha) are the leading varieties, alongside Riesling, Silvaner, Bacchus and red Dornfelder.', 'src': [t5da.DWI_SU]},
    'levels': DE_LEVELS,
    'area': {'text': 'Germany’s northernmost quality wine region, along the 51st parallel in the sheltered river valleys of the Saale and Unstrut around Freyburg, Naumburg and Bad Kösen (plus small outlying vineyards near Eisleben). Steep dry-stone terraces on shell limestone (Muschelkalk), coloured sandstone and loess; very dry continental climate with around 500 mm annual rainfall and 1,600 sunshine hours.', 'src': [t5da.DWI_SU, EU8(30617, 'Saale-Unstrut')]},
    'temp': DE_MIX_TEMP, 'glass': DE_MIX_GLASS, 'decant': DE_DECANT('Saale-Unstrut wines'),
    'age': {'text': 'Müller-Thurgau is not built for long cellaring and tastes best in its first years after harvest, says the German Wine Institute. No region-specific keeping figures in years are given for Saale-Unstrut Pinot Blanc or other styles.', 'src': [t5da.DWI_MT_SEM]},
    'food': {'text': 'For Pinot Blanc (Weißburgunder), the top grape: seafood, fish, veal, pork and poultry, or barrique-aged styles with lamb and light game.', 'src': [t5da.DWI_WB]}, 'foods': ['seafood', 'poultry', 'pork', 'meat'],
    'try': [{'id': 'de-sachsen', 'why': 'The eastern sister region on the Elbe along the same 51st parallel'}, {'id': 'de-franken', 'why': 'Shell-limestone Silvaner and dry whites further south'}, {'id': 'de-hessische-bergstrasse', 'why': 'Another of Germany’s small, mostly locally enjoyed wine regions'}],
    'producers': DE_TIERS('Saale-Unstrut'),
}
C['at-weinviertel'] = {
    'checked': '2026-12-26', 'wine': 'Weinviertel DAC (Grüner Veltliner)', 'colour': 'White only for Weinviertel DAC (region 79% white, 21% red)', 'grape': 'Grüner Veltliner',
    'say': [{'text': 'Weinviertel', 'ipa': '[ˈvaɪ̯nˌfɪʁtl̩]', 'easy': 'VINE-feer-tel', 'src': [WIKTDE('Weinviertel')]}],
    'taste': {'text': 'Characteristic “Pfefferl” (green and white pepper, turning to black pepper with maturity) alongside fresh fruit and lively acidity. Reserve and Große Reserve are denser, fuller and spicy, with subtle oak or botrytis permitted.', 'src': [t5da.AW_WV, EU8(11376, 'Weinviertel')]},
    'style': {'text': 'Dry Grüner Veltliner spanning crisp, unoaked classic Weinviertel DAC (min. 12% alcohol, max. 6 g/l sugar) to powerful, longer-matured Reserve and Große Reserve (min. 13% alcohol). Other grapes (such as Zweigelt, Welschriesling and Riesling) are bottled under Niederösterreich.', 'src': [t5da.AW_WV, t5da.RIS_WV]},
    'grapes': {'text': 'Grüner Veltliner is the sole permitted grape for Weinviertel DAC and covers 50% (6,829 ha) of the region’s 13,730 ha — roughly half of Austria’s plantings. Zweigelt (13%), Welschriesling (6.5%) and Riesling (5.1%) follow for non-DAC regional wines.', 'src': [t5da.AW_WV]},
    'levels': {'text': 'Three Weinviertel DAC tiers by law: classic Weinviertel DAC (inspectable from 1 January after harvest), Reserve (min. 13% alcohol, from 15 March after harvest) and Große Reserve (min. 13% alcohol, from 1 November after harvest).', 'src': [t5da.AW_WV, t5da.RIS_WV]},
    'area': {'text': 'Austria’s largest specific wine-growing region (13,730 ha), stretching north of the Danube to the Czech and Slovak borders and from the Manhartsberg eastwards, around Retz, Röschitz, Poysdorf, Falkenstein and Wolkersdorf. More than half of the vines grow on glacial loess, alongside granite in the west, limestone cliffs around Staatz and Falkenstein, and Vienna Basin sediments.', 'src': [t5da.AW_WV, EU8(11376, 'Weinviertel')]},
    'temp': {**AT_TEMP, 'text': '9–11 °C when young and light, 11–13 °C when ripe and full.'}, 'glass': {**AT_GLASS, 'text': 'A fairly small, tulip-shaped glass. Fill it no further than its widest point.'}, 'decant': DE_DECANT('Weinviertel wines'),
    'age': NO_AGE9('Weinviertel'),
    'food': {'text': 'Classic Weinviertel DAC with Wiener schnitzel, wine-tavern cold cuts, ham-and-cheese pasta or Mediterranean bistro dishes; Reserve wines with creative cuisine and spicy Asian dishes.', 'src': [t5da.AW_WV]}, 'foods': ['poultry', 'pork', 'pasta', 'cheese'],
    'try': [{'id': 'at-kamptal', 'why': 'Just across the Manhartsberg ridge to the west, with Grüner Veltliner and Riesling'}, {'id': 'at-wagram', 'why': 'Deep loess terraces immediately south along the Danube'}, {'id': 'cz-morava', 'why': 'Just over the Czech border to the north, sharing many of the same varieties'}],
    'producers': AT_TIERS('Weinviertel'),
}
C['at-wien'] = {
    'checked': '2026-12-26', 'wine': 'Wien (Vienna) and Wiener Gemischter Satz DAC', 'colour': 'Mostly white (84%) and red (16%)', 'grape': 'Wiener Gemischter Satz (field blend), Grüner Veltliner, Riesling',
    'say': [{'text': 'Wien', 'ipa': '[viːn]', 'easy': 'veen', 'src': [WIKTDE('Wien')]}],
    'taste': {'text': 'Fresh, fragrant, lively white field blends and varietal Grüner Veltliner and Riesling, becoming denser and more complex from village and single-vineyard sites such as Nußberg; southern districts also yield fuller whites and opulent red blends.', 'src': [t5da.AW_WI, EU8(11499, 'Wien')]},
    'style': {'text': 'Urban capital-city viticulture famous for Wiener Gemischter Satz — traditional field blends where at least three white varieties are co-planted, harvested and fermented together — alongside single-varietal whites and reds served in Vienna’s Heuriger taverns.', 'src': [t5da.AW_WI, t5da.RIS_WI]},
    'grapes': {'text': 'White grapes cover 84% (493 ha) of 588 ha: Wiener Gemischter Satz field blends lead at 41% (239 ha), followed by Grüner Veltliner (16%), Riesling (7.8%), Zweigelt (5.5%), Pinot Blanc (4.5%), Chardonnay (4.0%) and Pinot Noir (3.3%).', 'src': [t5da.AW_WI]},
    'levels': {'text': 'Qualitätswein Wien covers all permitted white and red styles. Wiener Gemischter Satz DAC (since 2013) has three tiers: Gebietswein (dry, max. 12.5% abv, no strong oak), Ortswein (7 named Viennese districts, min. 12.5% abv) and Riedenwein (single vineyard, min. 12.5% abv, dry or medium-dry).', 'src': [t5da.AW_WI, t5da.RIS_WI]},
    'area': {'text': 'Unique among world capitals for substantial commercial viticulture inside city limits (588 ha), legally protected against development. Limestone-rich flysch and marine sediments on the Nußberg, Kahlenberg and Bisamberg north and west of the city; chernozem, gravel and clay soils around Mauer and Oberlaa in the south.', 'src': [t5da.AW_WI, EU8(11499, 'Wien')]},
    'temp': AT_TEMP, 'glass': AT_GLASS, 'decant': DE_DECANT('Viennese wines'),
    'age': {'text': 'Single-vineyard (Riedenwein) Wiener Gemischter Satz DAC brings years of enjoyment thanks to longer cellar maturation, says Austrian Wine. No exact number of years is given.', 'src': [t5da.AW_WI]},
    'food': {'text': 'Classic Wiener Gemischter Satz with hearty Heuriger wine-tavern fare: cold platters, ham-and-cheese pasta, meat patties and crispy roast pork; top single-vineyard wines with Asian or Mediterranean dishes.', 'src': [t5da.AW_WI]}, 'foods': ['pork', 'meat', 'pasta', 'cheese'],
    'try': [{'id': 'at-wiener-gemischter-satz', 'why': 'The dedicated DAC entry for Vienna’s traditional co-planted field blend'}, {'id': 'at-wagram', 'why': 'Immediately upriver around Klosterneuburg and the north Danube loess ridge'}, {'id': 'at-thermenregion', 'why': 'Just south of Vienna, home to Zierfandler, Rotgipfler and Pinot Noir'}],
    'producers': AT_TIERS('Wien'),
}
C['at-wagram'] = {
    'checked': '2026-12-26', 'wine': 'Wagram DAC (Grüner and Roter Veltliner)', 'colour': 'Mostly white (83%) and red (17%)', 'grape': 'Grüner Veltliner, Roter Veltliner, Riesling',
    'say': [{'text': 'Wagram', 'na': 'The checked German Wiktionary pages show no entry for this name.', 'src': [t5da.AW_WG]}],
    'taste': {'text': 'Bright fruit, subtle loess-driven spiciness and inviting, hearty texture. Grüner Veltliner combines substance with drinkability; Riesling shows clear fruit and lively acidity; native Roter Veltliner is elegant, extract-rich and finely spicy.', 'src': [t5da.AW_WG, t5da.AW_RV, EU8(10587, 'Wagram')]},
    'style': {'text': 'Predominantly dry white wines shaped by deep glacial loess (with no dominant oak under Wagram DAC), plus some of Lower Austria’s richer dry reds (Zweigelt, Pinot Noir, St. Laurent) at regional and village levels.', 'src': [t5da.AW_WG, t5da.RIS_WG]},
    'grapes': {'text': 'White grapes cover 83% (1,990 ha) of 2,411 ha: Grüner Veltliner dominates at 54% (1,302 ha), followed by red Zweigelt (12%, 290 ha), Riesling (5.5%) and the local speciality Roter Veltliner (4.8%, 115 ha — most of Austria’s plantings).', 'src': [t5da.AW_WG, t5da.AW_RV]},
    'levels': {'text': 'Wagram DAC (since the 2021 vintage) uses a three-tier origin pyramid, all dry: Gebietswein (13 white and red varieties), Ortswein (27 named villages, 7 single-varietal wines) and Riedenwein (single vineyard, exclusively monovarietal Grüner Veltliner, Roter Veltliner or Riesling).', 'src': [t5da.AW_WG, t5da.RIS_WG]},
    'area': {'text': 'Two zones on either side of the Danube east of the Kamptal: north of the river, a 30 km-long ridge of deep, wind-blown calcareous loess over ancient gravel and marine deposits (Fels, Feuersbrunn, Kirchberg, Großriedenthal); south of the river, the Tulln Basin and historic wine town of Klosterneuburg on flysch and loam.', 'src': [t5da.AW_WG, EU8(10587, 'Wagram')]},
    'temp': AT_TEMP, 'glass': AT_GLASS, 'decant': DE_DECANT('Wagram wines'),
    'age': {'text': 'Austrian Wine notes that yield-restricted Roter Veltliner has good to great ageing potential. Checked official sources give no exact number of years for Wagram wines.', 'src': [t5da.AW_WG, t5da.AW_RV]},
    'food': {'text': 'Grüner and Roter Veltliner with rich vegetable dishes, Wiener schnitzel, meat patties, vitello tonnato, ravioli, spicy curries and even kimchi; full-bodied reds with robust meat dishes.', 'src': [t5da.AW_WG]}, 'foods': ['poultry', 'meat', 'veg', 'pasta'],
    'try': [{'id': 'at-kamptal', 'why': 'Immediately west across the valley, with rockier soils and classic Grüner Veltliner and Riesling'}, {'id': 'at-kremstal', 'why': 'Upriver around Krems, combining primary rock and deep loess'}, {'id': 'at-wien', 'why': 'Just downriver from Klosterneuburg, inside the capital city'}],
    'producers': AT_TIERS('Wagram'),
}
C['at-traisental'] = {
    'checked': '2026-12-26', 'wine': 'Traisental DAC (Grüner Veltliner and Riesling)', 'colour': 'White only for Traisental DAC (region 87% white, 13% red)', 'grape': 'Grüner Veltliner, Riesling',
    'say': [{'text': 'Traisental', 'na': 'The checked German Wiktionary pages show no entry for this name.', 'src': [t5da.AW_TR]}],
    'taste': {'text': 'Grüner Veltliner: fresh, fruity and spicy with a firm mineral backbone and finesse. Riesling: elegant, dense and aromatic with pronounced mineral focus. Reserve wines are robust, concentrated and long in the finish.', 'src': [t5da.AW_TR, EU8(11383, 'Traisental')]},
    'style': {'text': 'Crisp, dry, mineral-driven white wines shaped by calcareous gravel conglomerate and cool Alpine-Pannonian nights, spanning fresh regional and village bottlings to structured single-vineyard and Reserve wines.', 'src': [t5da.AW_TR, t5da.RIS_TR]},
    'grapes': {'text': 'White grapes cover 87% (746 ha) of 861 ha: Grüner Veltliner dominates at 62% (536 ha), one of Austria’s highest shares, with Riesling at 6.4% (55 ha). Only these two grapes qualify for Traisental DAC; Zweigelt (8.3%) and other varieties are sold as Niederösterreich.', 'src': [t5da.AW_TR]},
    'levels': {'text': 'Four dry Traisental DAC tiers by law: Gebietswein (min. 11.5% abv), Ortswein (min. 12.0% abv), Riedenwein (single vineyard, min. 12.5% abv) and Reserve (min. 13.0% abv, inspectable from 1 July after harvest, delicate oak or botrytis allowed).', 'src': [t5da.AW_TR, t5da.RIS_TR]},
    'area': {'text': 'Small terraced rolling hills along the Traisen river south of the Danube, between St. Pölten, Herzogenburg and Traismauer (861 ha). Predominantly calcareous sedimentary soils — loess interspersed with coarse dolomitic gravel conglomerate and calcareous sand — where warm Pannonian air meets cool Alpine breezes.', 'src': [t5da.AW_TR, EU8(11383, 'Traisental')]},
    'temp': {**AT_TEMP, 'text': '9–11 °C when young and light, 11–13 °C when ripe and full.'}, 'glass': {**AT_GLASS, 'text': 'A fairly small, tulip-shaped glass. Fill it no further than its widest point.'}, 'decant': DE_DECANT('Traisental wines'),
    'age': {'text': 'Calcareous soils support acidity for good longevity, and Traisental DAC Reserve wines have extremely high longevity, says Austrian Wine. No exact number of years is given.', 'src': [t5da.AW_TR]},
    'food': {'text': 'Modern regional fish and poultry dishes, Mediterranean or Asian-inspired cuisine, and especially raw fish (sushi, sashimi) or spiced crustaceans.', 'src': [t5da.AW_TR]}, 'foods': ['seafood', 'poultry'],
    'try': [{'id': 'at-kremstal', 'why': 'Just across the Danube to the north-west, with the same two DAC grapes'}, {'id': 'at-wachau', 'why': 'Steep stone-terraced Grüner Veltliner and Riesling upriver to the west'}, {'id': 'at-wagram', 'why': 'Deep-loess Veltliner immediately downstream to the east'}],
    'producers': AT_TIERS('Traisental'),
}
C['at-neusiedlersee'] = {
    'checked': '2026-12-26', 'wine': 'Neusiedlersee DAC (Zweigelt reds and sweet whites)', 'colour': 'White (51%) and red (49%)', 'grape': 'Zweigelt, Welschriesling, Grüner Veltliner',
    'say': [{'text': 'Neusiedlersee', 'na': 'The checked German Wiktionary pages show no entry for this name.', 'src': [t5da.AW_NS]}],
    'taste': {'text': 'Dry Neusiedlersee DAC Zweigelt: fruity, spicy and harmonious with heart cherry, dark berries and subtle herbs; Reserve adds black cherry, blackberry, elderberry, spice and mineral depth. Sweet Welschriesling Prädikatsweine show exotic aromas, delicate honey and crisp acidity.', 'src': [t5da.AW_NS, t5da.AW_WR, EU8(10377, 'Neusiedlersee')]},
    'style': {'text': 'Two signature pillars on the warm eastern shore of Lake Neusiedl: generous, cherry-fruited dry Zweigelt reds (classic and oak-aged Reserve) and world-renowned botrytised sweet white Prädikatsweine (Spätlese, Auslese, Beerenauslese and Trockenbeerenauslese) from the misty Seewinkel.', 'src': [t5da.AW_NS, t5da.RIS_NS]},
    'grapes': {'text': 'Nearly even split across 5,959 ha (51% white, 49% red): Zweigelt leads at 23% (1,398 ha), followed by Grüner Veltliner (9.9%), Welschriesling (9.7%), Blaufränkisch (8.7%), Chardonnay (7.4%) and Pinot Blanc (4.4%). Dry DAC is Zweigelt; sweet DAC allows all white Qualitätswein grapes.', 'src': [t5da.AW_NS]},
    'levels': {'text': 'Neusiedlersee DAC covers dry Zweigelt (min. 12% abv, max. 4 g/l sugar) and fruity-sweet white Spätlese/Auslese (min. 45 g/l sugar). Neusiedlersee DAC Reserve covers oak-aged dry Zweigelt (min. 13% abv) and nobly sweet Beerenauslese/Trockenbeerenauslese (may add “Seewinkel” if from Apetlon, Illmitz or Podersdorf).', 'src': [t5da.AW_NS, t5da.RIS_NS]},
    'area': {'text': 'Burgenland’s largest DAC region (5,959 ha), stretching from the hills around Gols across the flat Heideboden to the shallow salt-water lakes (Zicklacken) of the Seewinkel on the eastern side of Lake Neusiedl. Hot, dry Pannonian summers moderated by the lake, with autumn fogs aiding noble rot, on loamy, sandy, gravelly and calcareous soils.', 'src': [t5da.AW_NS, EU8(10377, 'Neusiedlersee')]},
    'temp': AT_TEMP, 'glass': AT_GLASS, 'decant': DE_DECANT('Neusiedlersee wines'),
    'age': {'text': 'Austrian Wine notes that red Neusiedlersee DAC Reserve wines offer great storage potential, and sweet Prädikatsweine are among Austria’s great age-worthy dessert wines. No exact number of years is given.', 'src': [t5da.AW_NS, t5da.AW_WR]},
    'food': {'text': 'Classic Neusiedlersee DAC Zweigelt with Pannonian roast beef or traditional St Martin’s Day goose; Reserve wines with braised game or assertive beef dishes.', 'src': [t5da.AW_NS]}, 'foods': ['meat', 'poultry'],
    'try': [{'id': 'at-burgenland', 'why': 'The wider federal state covering all six Burgenland DACs'}, {'id': 'at-leithaberg', 'why': 'Directly across Lake Neusiedl on the western shore, on limestone and slate'}, {'id': 'at-ruster-ausbruch', 'why': 'Famous noble-rot sweet wine on the western bank of the same lake'}],
    'producers': AT_TIERS('Neusiedlersee'),
}

# ---- Tier 5, second list, group 7: Georgia, Greece, Hungary, Slovenia, Croatia (26 Dec 2026) ----
import t5_east2 as t5e2

C['ge-tsinandali'] = {
    'checked': '2026-12-26', 'wine': 'Tsinandali (dry white and red)', 'colour': 'White and red', 'grape': 'Rkatsiteli, Mtsvane Kakhuri, Saperavi',
    'say': [{'text': 'Tsinandali', 'na': 'Wiktionary shows no IPA pronunciation for this name.', 'src': [WIKT('Tsinandali')]}],
    'taste': {'text': 'Classic dry white Tsinandali combines Rkatsiteli’s crisp orchard fruit with the softer floral lift of Mtsvane Kakhuri; dry red Tsinandali is made purely from Saperavi, showing dark fruit and firm structure.', 'src': [t5e2.NWA_TS, VWH12, VRE12]},
    'style': {'text': 'Georgia’s best-known classic dry white appellation from Kakheti, made under European-style temperature-controlled fermentation (with optional oak ageing of at least 6 months); dry red Tsinandali is also permitted under the specification.', 'src': [t5e2.NWA_TS, t5e2.UKGI_TS]},
    'grapes': {'text': 'White Tsinandali is at least 85% Rkatsiteli with up to 15% Mtsvane Kakhuri; red Tsinandali is 100% Saperavi. Maximum grape yield is 10 t/ha for Rkatsiteli and Saperavi and 8 t/ha for Mtsvane Kakhuri.', 'src': [t5e2.NWA_TS, t5e2.UKGI_TS]},
    'levels': {'text': 'One protected appellation of origin (Sakpatenti AO No. 3), covering dry white and dry red wines (max. 4 g/l residual sugar). Oak ageing of at least 6 months is optional, not a separate quality tier.', 'src': [t5e2.NWA_TS, t5e2.UKGI_TS]},
    'area': {'text': 'Fifteen villages on the right bank of the Alazani river in Kakheti’s Telavi municipality, at 350 to 700 m elevation on alluvial and carbonate foothill soils.', 'src': [t5e2.NWA_TS, t5e2.UKGI_TS]},
    'temp': WHITE_TEMP, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Tsinandali'), 'age': NO_AGE9('Tsinandali'),
    'food': NA('Not available: no checked official source publishes food pairings specific to Tsinandali.'),
    'try': [{'id': 'ge-kakheti-kakhuri', 'why': 'The wider Kakheti region, home to both qvevri amber wines and dry whites'}, {'id': 'ge-mukuzani', 'why': 'Kakheti’s benchmark dry red Saperavi further down the Alazani valley'}, {'id': 'ge-atenuri', 'why': 'Another fresh Georgian white appellation, from Kartli to the west'}],
    'producers': PROD11('Tsinandali'),
}
C['ge-mukuzani'] = {
    'checked': '2026-12-26', 'wine': 'Mukuzani (dry Saperavi red)', 'colour': 'Red', 'grape': 'Saperavi',
    'say': [{'text': 'Mukuzani', 'na': 'Wiktionary has no entry for this name.', 'src': [t5e2.NWA_MK]}],
    'taste': {'text': 'Deeply coloured, full-bodied dry red Saperavi with dark berries, liquorice, spice and firm tannic structure; versions aged in oak add velvety breadth and savoury complexity.', 'src': [t5e2.NWA_MK, VRE12]},
    'style': {'text': 'Georgia’s flagship dry red appellation (max. 4 g/l residual sugar), produced since 1888 from 100% Saperavi in Kakheti, with optional oak ageing of at least 6 months.', 'src': [t5e2.NWA_MK, t5e2.UKGI_MK]},
    'grapes': {'text': '100% Saperavi — Georgia’s dark-fleshed native red grape; no other variety is permitted. Maximum grape yield is 10 t/ha.', 'src': [t5e2.NWA_MK, t5e2.UKGI_MK]},
    'levels': {'text': 'One protected appellation of origin (Sakpatenti AO No. 2) with no quality ladder. Wines must be dry (≤ 4 g/l sugar) and may optionally be aged in oak for at least 6 months.', 'src': [t5e2.NWA_MK, t5e2.UKGI_MK]},
    'area': {'text': 'Right bank of the Alazani river on the north-eastern slopes of the Tsiv-Gombori ridge in Kakheti, at 350 to 700 m elevation.', 'src': [t5e2.NWA_MK, t5e2.UKGI_MK]},
    'temp': RED_TEMP, 'glass': RED_GLASS, 'decant': NO_DEC9('Mukuzani'),
    'age': {'text': 'Serious dry Saperavi can age for 10 years or more, says Georgia’s National Wine Agency.', 'src': [VRE12]},
    'food': {'text': 'Dry Georgian Saperavi pairs with grilled meat skewers (mtsvadi), steak and aged cheese.', 'src': [GTR12('saperavi', 'Saperavi')]}, 'foods': ['meat', 'cheese'],
    'try': [{'id': 'ge-kakheti-kakhuri', 'why': 'The wider Kakheti region surrounding Mukuzani'}, {'id': 'ge-kindzmarauli', 'why': 'Same Saperavi grape across the Alazani, made naturally semi-sweet'}, {'id': 'ge-tsinandali', 'why': 'Kakheti’s classic dry white appellation to the north-west'}],
    'producers': PROD11('Mukuzani'),
}
C['ge-kindzmarauli'] = {
    'checked': '2026-12-26', 'wine': 'Kindzmarauli (naturally semi-sweet Saperavi)', 'colour': 'Red', 'grape': 'Saperavi',
    'say': [{'text': 'Kindzmarauli', 'na': 'Wiktionary shows no IPA pronunciation for this name.', 'src': [WIKT('Kindzmarauli')]}],
    'taste': {'text': 'Deep dark-red, naturally semi-sweet Saperavi balancing ripe dark-berry fruit and gentle sweetness against fresh natural acidity.', 'src': [t5e2.NWA_KZ, VRE12]},
    'style': {'text': 'Georgia’s most exported protected wine: a naturally semi-sweet red (18–45 g/l residual sugar, min. 10.5% abv) made by halting fermentation before all the grape sugar ferments dry.', 'src': [t5e2.NWA_KZ, t5e2.UKGI_KZ]},
    'grapes': {'text': '100% Saperavi and/or Saperavi Budeshuriseburi harvested within the Kindzmarauli micro-zone. Maximum yield is 10 t/ha (650 l/t).', 'src': [t5e2.NWA_KZ, t5e2.UKGI_KZ]},
    'levels': {'text': 'One protected appellation of origin (Sakpatenti AO No. 787) with no quality ladder; all bottles must be naturally semi-sweet red (18–45 g/l sugar) from incomplete fermentation.', 'src': [t5e2.NWA_KZ, t5e2.UKGI_KZ]},
    'area': {'text': 'Foothills of the Greater Caucasus in Kakheti’s Kvareli district, at 250 to 550 m elevation on alluvial black-slate river leptosols where warm days ripen Saperavi to high natural sugar.', 'src': [t5e2.NWA_KZ, t5e2.UKGI_KZ]},
    'temp': {'text': 'Serve lightly chilled, says Wines of Georgia for sweeter Georgian reds. No exact temperature in degrees is given.', 'src': [STY12]},
    'glass': RED_GLASS, 'decant': NO_DEC9('Kindzmarauli'),
    'age': {'text': 'Best drunk within 1 or 2 years, says Georgia’s National Wine Agency.', 'src': [VRE12]},
    'food': NA('Not available: no checked official source publishes food pairings specific to Kindzmarauli.'),
    'try': [{'id': 'ge-mukuzani', 'why': 'Same Saperavi grape across the valley, fermented completely dry'}, {'id': 'ge-kakheti-kakhuri', 'why': 'The wider Kakheti wine region'}, {'id': 'ge-tsinandali', 'why': 'Kakheti’s classic dry white appellation'}],
    'producers': PROD11('Kindzmarauli'),
}
C['gr-samos'] = {
    'checked': '2026-12-26', 'wine': 'PDO Samos (sweet White Muscat)', 'colour': 'White (sweet)', 'grape': 'White Muscat (Moschato Aspro)',
    'say': [{'text': 'Samos', 'ipa': '/ˈsa.mos/ (Greek)', 'easy': 'SAH-mos', 'src': [WIKT('%CE%A3%CE%AC%CE%BC%CE%BF%CF%82')]}],
    'taste': {'text': 'Explosive aromas of peach, tropical fruit and rose petals with concentrated sweetness and balancing acidity; oak-aged and sun-dried styles add honey, nuts, coffee, spice and homemade preserves.', 'src': [t5e2.WOG_MUSCAT, t5e2.WOG_SAMOS_ART]},
    'style': {'text': 'Greece’s most celebrated dessert-wine PDO, made purely from small-berried White Muscat in both fortified (Vin Doux Naturel, Vin Doux) and unfortified sun-dried straw-wine (Vin Naturellement Doux / liastos) styles.', 'src': [t5e2.WOG_SAMOS, t5e2.WOG_SAMOS_ART]},
    'grapes': {'text': '100% Moschato Aspro (White Muscat / Muscat Blanc à Petits Grains), the sole permitted variety. Samos is the only Greek Muscat PDO whose label does not have to state the grape name.', 'src': [t5e2.WOG_SAMOS, EU8(16146, 'Samos')]},
    'levels': {'text': 'Four PDO sweet styles: Vin Doux (sweet liqueur wine), Vin Doux Naturel (fortified during fermentation), Vin Doux Naturel Grand Cru (from selected mountain vineyards above 400 m) and Vin Naturellement Doux (from sun-dried grapes).', 'src': [t5e2.WOG_SAMOS, EU8(16146, 'Samos')]},
    'area': {'text': 'Eastern Aegean island of Samos, where Muscat vines climb dry-stone terraces from near sea level up to 1,000 m around Mount Karvounis/Ambelos (1,153 m) and the north-eastern slopes of Mount Kerkis (1,443 m); irrigation is prohibited.', 'src': [t5e2.WOG_SAMOS, EU8(16146, 'Samos')]},
    'temp': NA('Not available: Wines of Greece gives no serving temperature in degrees for PDO Samos.'),
    'glass': WHITE_GLASS, 'decant': NO_DEC9('Samos'), 'age': NO_AGE9('Samos'),
    'food': {'text': 'Wines of Greece notes that Samos sweet wines accompany desserts and a wide range of dishes, without naming specific recipes.', 'src': [t5e2.WOG_SAMOS_ART]},
    'try': [{'id': 'gr-santorini', 'why': 'Another iconic Aegean island PDO, known for both volcanic dry Assyrtiko and sun-dried Vinsanto'}, {'id': 'gr-mantineia', 'why': 'High-altitude aromatic Greek white from the Peloponnese'}, {'id': 'gr-kriti', 'why': 'Greece’s largest wine-growing island to the south-west'}],
    'producers': PROD11('Samos'),
}
C['gr-mantineia'] = {
    'checked': '2026-12-26', 'wine': 'PDO Mantineia (dry and sparkling Moschofilero)', 'colour': 'White (still and sparkling)', 'grape': 'Moschofilero, Asproudes',
    'say': [{'text': 'Mantineia', 'na': 'Wiktionary gives no modern Greek IPA pronunciation for this name.', 'src': [WIKT('Mantineia')]}],
    'taste': {'text': 'Pale lemon sometimes tinged grey-pink from the grape’s tinted skins, with bright rose-petal, citrus and green-fruit aromas, light body and crisp, energetic acidity. Plateau plots are more floral; surrounding slopes are more citrusy and taut.', 'src': [t5e2.WOG_MANT, t5e2.WOG_MOSCH]},
    'style': {'text': 'Cool-climate, high-altitude dry white and sparkling white wines (traditional or tank method) made almost exclusively from native pink-skinned Moschofilero; rosés made from the grape cannot carry the PDO.', 'src': [t5e2.WOG_MANT, t5e2.WOG_MOSCH]},
    'grapes': {'text': 'At least 85% Moschofilero, with Asproudes permitted for the balance; in practice almost all modern PDO Mantineia wines are 100% Moschofilero.', 'src': [t5e2.WOG_MANT, EU8(11314, 'Mantineia')]},
    'levels': {'text': 'Dry white (≤ 4 g/l sugar, min. 11% abv) and sparkling white (brut nature to doux). Aged dry whites may be labelled Réserve (≥ 1 year ageing, incl. 6 months in oak and 3 in bottle) or Grande Réserve (≥ 2 years, incl. 12 months in oak and 6 in bottle).', 'src': [t5e2.WOG_MANT, EU8(11314, 'Mantineia')]},
    'area': {'text': 'Central-eastern Arcadia in the Peloponnese: a mountain-ringed plateau at a mean altitude of 660 m (slopes up to 800 m), making it one of Greece’s coldest PDO zones, with slow ripening and late mid-October harvests.', 'src': [t5e2.WOG_MANT]},
    'temp': WHITE_TEMP, 'glass': WHITE_GLASS, 'decant': NO_DEC9('Mantineia'),
    'age': {'text': 'Most PDO Mantineia wines are drunk fresh, though Wines of Greece notes that some cellaring can improve them. No exact number of years is given.', 'src': [t5e2.WOG_MANT]},
    'food': {'text': 'Wines of Greece recommends Moschofilero as an apéritif or with light, elegant dishes, without naming specific recipes.', 'src': [t5e2.WOG_MOSCH]},
    'try': [{'id': 'gr-nemea', 'why': 'Neighbouring Peloponnese PDO to the north-east, home to red Agiorgitiko'}, {'id': 'gr-santorini', 'why': 'Crisp, mineral Greek white from volcanic island vineyards'}, {'id': 'gr-samos', 'why': 'Aromatic Greek white from the eastern Aegean, made sweet from White Muscat'}],
    'producers': PROD11('Mantineia'),
}
C['hu-somloi'] = {
    'checked': '2026-12-26', 'wine': 'Somló (Somlói volcanic whites)', 'colour': 'White (still, sparkling and orange)', 'grape': 'Furmint, Hárslevelű, Juhfark',
    'say': [{'text': 'Somló', 'na': 'Wiktionary has no entry for this name.', 'src': [t5e2.BOR_SOMLO]}],
    'taste': {'text': 'Full-bodied, high-acid dry white wines with pronounced salty-mineral character derived from weathered basalt, slight floral and mignonette notes, glycerol richness and a subtle savoury finish.', 'src': [EU8(23051, 'Somlói'), t5e2.BOR_SOMLO]},
    'style': {'text': 'Hungary’s smallest historic wine district, renowned for structured, fiercely mineral dry white wines from a solitary extinct volcanic butte. Following the 2024 PDO merger, sparkling and orange wines are also included alongside dry whites.', 'src': [t5e2.BOR_SOMLO]},
    'grapes': {'text': 'Traditional Somló white grapes are Furmint, Hárslevelű, Olaszrizling (Welschriesling) and rare local Juhfark (plus Tramini/Savagnin Blanc in the EU register). Superior wines allow only the four traditional varieties.', 'src': [t5e2.BOR_SOMLO, EU8(23051, 'Somlói')]},
    'levels': {'text': 'In 2024 the former Somló and Nagy-Somló PDOs merged into Somló PDO, adding orange wine and a Superior tier (organic or in-conversion vineyards, traditional varieties only, at least half aged ≥ 5 months in barrel or amphora; single-vineyard names may still be stated).', 'src': [t5e2.BOR_SOMLO]},
    'area': {'text': 'The 431 m truncated volcanic basalt cone of Somló Hill (plus Ság Hill and Kis-Somlyó since 1997, 453 ha total) rising from western Hungary’s flat Marcal Basin. Vineyards at 170–350 m sit on crumbly weathered nepheline basanite, basalt cinders, loess and clay.', 'src': [t5e2.BOR_SOMLO]},
    'temp': {'text': 'Wines of Hungary recommends 8–10 °C for light dry Furmint and 10–12 °C for fuller dry Furmint.', 'src': [FUR12]},
    'glass': WHITE_GLASS, 'decant': NO_DEC9('Somló'),
    'age': {'text': 'Wines of Hungary notes that serious dry Furmint gains from a few years in bottle; no Somló-specific keeping range is given.', 'src': [FUR12]},
    'food': NA('Not available: no checked official source publishes food pairings specific to Somló wines.'),
    'try': [{'id': 'hu-tokaj', 'why': 'Hungary’s other volcanic home of Furmint and Hárslevelű, in the north-east'}, {'id': 'hu-szekszard', 'why': 'Red-wine hills in southern Hungary built on deep loess and red clay'}, {'id': 'hu-eger', 'why': 'Volcanic-cellar wine district in northern Hungary'}],
    'producers': PROD11('Somló'),
}
C['hu-szekszard'] = {
    'checked': '2026-12-26', 'wine': 'Szekszárd (Kékfrankos, Kadarka and Bikavér)', 'colour': 'Mostly red (~80%); also rosé and white', 'grape': 'Kékfrankos, Kadarka, Merlot',
    'say': [{'text': 'Szekszárd', 'ipa': '[ˈsɛksaːrd] (Hungarian)', 'easy': 'SEK-sahrd', 'src': [WIKT('Szeksz%C3%A1rd')]}],
    'taste': {'text': 'Smooth, spicy, medium-to-full-bodied reds uniting fine calcareous acidity with velvety texture — ranging from fragrant, light-coloured Kadarka to structured Kékfrankos and complex oak-aged Bikavér blends.', 'src': [t5e2.BOR_SZEKSZARD, KAD12]},
    'style': {'text': 'One of Hungary’s premier red-wine districts (~80% black grapes) and the southern home of Bikavér (“Bull’s Blood”), alongside varietal Kékfrankos, heritage Kadarka, Bordeaux varieties, rosé and some white wines.', 'src': [t5e2.BOR_SZEKSZARD, EU8(11060, 'Szekszárd')]},
    'grapes': {'text': 'Kékfrankos (Blaufränkisch) and Kadarka are the two signature grapes, joined by Merlot, Cabernet Franc, Cabernet Sauvignon, Pinot Noir, Zweigelt and white grapes such as Olaszrizling and Chardonnay. Bikavér requires ≥ 4 varieties led by Kékfrankos (≥ 40%; ≥ 45% in Premium) and ≥ 5% Kadarka.', 'src': [t5e2.BOR_SZEKSZARD]},
    'levels': {'text': 'Still white, rosé, red, Szekszárdi Bikavér (≥ 12 months oak, min. 12.5% abv, ≤ 100 hl/ha) and Premium Bikavér (≤ 60 hl/ha, ≥ 12 months oak + ≥ 12 months bottle, vineyard names permitted). The optional Szekszárd Bottle requires approval by two-thirds of a 12-member winemaker committee.', 'src': [t5e2.BOR_SZEKSZARD]},
    'area': {'text': 'Over 2,000 ha across the Szekszárd and north-eastern Geresd hills in southern Hungary, overlooking the Danube floodplains. Thick (20–40 m) calcareous loess (5–30% lime) and iron-rich red clay ridges cut by north–south erosion valleys, with 2,050–2,100 hours of sunshine and ~600 mm rain.', 'src': [t5e2.BOR_SZEKSZARD, EU8(11060, 'Szekszárd')]},
    'temp': RED_TEMP, 'glass': RED_GLASS, 'decant': NO_DEC9('Szekszárd'), 'age': NO_AGE9('Szekszárd'),
    'food': NA('Not available: Wines of Hungary’s Szekszárd district guide publishes no specific dish pairings.'),
    'try': [{'id': 'hu-eger', 'why': 'Hungary’s northern home of Bikavér, cooler and volcanic'}, {'id': 'hu-villany', 'why': 'Hungary’s warmest southern red-wine region immediately to the south-west'}, {'id': 'hu-somloi', 'why': 'Volcanic white-wine hill in western Hungary'}],
    'producers': PROD11('Szekszárd'),
}
C['si-vipavska-dolina'] = {
    'checked': '2026-12-26', 'wine': 'Vipavska dolina (Vipava Valley)', 'colour': 'White, red, rosé and sparkling', 'grape': 'Zelen, Pinela, Rebula',
    'say': [{'text': 'Vipavska dolina', 'na': 'Wiktionary has no entry for this name.', 'src': [t5e2.EU_VIPAVA]}],
    'taste': {'text': 'Fresh, fruity, harmonious whites — from herbal-spicy native Zelen and rich Pinela to golden-yellow Rebula and Malvazija blends — plus supple, fruit-driven reds led by Merlot.', 'src': [t5e2.SI_GOV, t5e2.EU_VIPAVA]},
    'style': {'text': 'A versatile western Slovenian valley making crisp varietal whites, traditional local white blends (Vipavec and Vrtovčan), oak-aged or fresh reds, rosé, young wine (Mlado vino) and sparkling wine (Penina).', 'src': [t5e2.SI_GOV, t5e2.EU_VIPAVA]},
    'grapes': {'text': 'Merlot is the most widely planted variety, but Slovenia’s Ministry of Agriculture highlights two indigenous whites — Zelen and Pinela — plus Malvazija and Rebula (Ribolla Gialla) as the valley’s truest signature, alongside Sauvignon Blanc, Chardonnay, Pinot Gris, Barbera, Refošk and Cabernet.', 'src': [t5e2.SI_GOV, t5e2.EU_VIPAVA]},
    'levels': {'text': 'Protected Designation of Origin (ZOP / PDO Vipavska dolina, max. yield 80 hl/ha), covering white, red, rosé, sparkling (Penina), young wine (Mlado vino) and traditional white blends Vrtovčan (Malvazija, Zelen, Sauvignon) and Vipavec (Malvazija, Rebula, Sauvignon and others).', 'src': [t5e2.EU_VIPAVA, t5e2.SI_GOV_Q]},
    'area': {'text': 'A 40 km valley (~2,100 ha of vines) squeezed between the Trnovo plateau to the north and the Karst to the south in Slovenia’s Primorska region, from 180 m hills up past 500 m. Built on Eocene flysch where cool Alpine air descending from the north meets warm breezes from the Gulf of Trieste (1,400–1,700 mm rain/year).', 'src': [t5e2.SI_GOV, t5e2.EU_VIPAVA]},
    'temp': WHITE_TEMP, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Vipavska dolina'), 'age': NO_AGE9('Vipavska dolina'),
    'food': NA('Not available: no checked official source publishes food pairings specific to Vipavska dolina.'),
    'try': [{'id': 'si-goriska-brda', 'why': 'Neighbouring Primorska hills just to the north-west, famed for Rebula'}, {'id': 'si-kras', 'why': 'The limestone Karst plateau immediately south of the valley, home of Teran'}, {'id': 'hr-hrvatska-istra', 'why': 'Adriatic peninsula to the south sharing Malvazija and coastal climate'}],
    'producers': PROD11('Vipavska dolina'),
}
C['hr-dingac'] = {
    'checked': '2026-12-26', 'wine': 'Dingač (Plavac Mali)', 'colour': 'Red', 'grape': 'Plavac Mali',
    'say': [{'text': 'Dingač', 'na': 'Wiktionary has no entry for this name.', 'src': [t5e2.HR_SPEC]}],
    'taste': {'text': 'Deep ruby-red, full-bodied, rounded and gently astringent with notable freshness; wood-aged wines show hallmark aromas of dried plum, dried fig, subtle spice and freshly baked bread on the finish.', 'src': [t5e2.HR_SPEC, t5e2.EU_DINGAC]},
    'style': {'text': 'Croatia’s first legally protected wine (1961): an intense, sun-drenched Dalmatian red (min. 13.5% abv, high glycerol up to 14 g/l) made purely from low-yielding bush-trained Plavac Mali on sheer Adriatic sea cliffs.', 'src': [t5e2.HR_SPEC, t5e2.EU_DINGAC]},
    'grapes': {'text': '100% Plavac mali crni, Croatia’s native Dalmatian red (a spontaneous cross of Tribidrag and Dobričić crni), whose long uneven ripening leaves ripe and sun-raisined berries side by side on the same bunch. Maximum yield is 8,000 kg/ha (48 hl/ha).', 'src': [t5e2.HR_SPEC, t5e2.EU_DINGAC]},
    'levels': {'text': 'Three PDO Dingač tiers: standard Dingač, Klasiko (aged at least 12 months — 9 in wood and 3 in bottle) and Riserva (best vintages, aged at least 24 months — 18 in wood). Named vineyard sites require at least 85% of grapes from that site.', 'src': [t5e2.HR_SPEC, t5e2.EU_DINGAC]},
    'area': {'text': 'Just 78.5 ha under vine along an 8 km strip of steep south-western coastal slopes on the Pelješac peninsula (cadastral municipalities of Pijavičino, Podobuče, Potomje and Trstenik). Dry-stone terraces built from native rock over pale, potassium-rich stony soils bask in intense Mediterranean sun.', 'src': [t5e2.HR_SPEC, t5e2.EU_DINGAC]},
    'temp': RED_TEMP, 'glass': RED_GLASS, 'decant': NO_DEC9('Dingač'), 'age': NO_AGE9('Dingač'),
    'food': NA('Not available: Croatia’s official Dingač specification publishes no dish pairings.'),
    'try': [{'id': 'hr-ponikve', 'why': 'Neighbouring Plavac Mali PDO further east on the Pelješac peninsula'}, {'id': 'hr-srednja-i-juzna-dalmacija', 'why': 'The wider Central and Southern Dalmatia wine region'}, {'id': 'hr-hrvatska-istra', 'why': 'Croatia’s northern Adriatic peninsula, led by Malvazija istarska and Teran'}],
    'producers': PROD11('Dingač'),
}

# Tier 5, third list, group 8 (26 Dec 2026): nine classic French appellations
import t5_france3 as t5fr3

C['fr-chassagne-montrachet'] = {
    'checked': '2026-12-26', 'wine': 'Chassagne-Montrachet', 'colour': 'White and red', 'grape': 'Chardonnay, Pinot Noir',
    'say': [{'text': 'Chassagne-Montrachet', 'na': 'The checked dictionary pages show no full pronunciation for this hyphenated name.', 'src': [t5fr3.INAO_CM]}],
    'taste': {'text': 'White: almond, honey and white flowers when young, evolving in older or top bottles toward butter, warm croissant, fern, dried fruit, spices and honey. Red: cherry and kirsch notes with firm Côte de Beaune structure.', 'src': [t5fr3.INAO_CM, t5fr3.BIVB_CM]},
    'style': {'text': 'Classic southern Côte de Beaune village appellation best known for rich, mineral dry Chardonnay whites alongside structured Pinot Noir reds.', 'src': [t5fr3.INAO_CM, t5fr3.BIVB_CM]},
    'grapes': {'text': 'Whites are made from Chardonnay (with minor Pinot Blanc allowed); reds are made from Pinot Noir (with up to 15% Chardonnay, Pinot Blanc and Pinot Gris permitted interplanted in the parcel).', 'src': [CDC6(6898, 'Chassagne-Montrachet'), t5fr3.INAO_CM]},
    'levels': {'text': 'Village AOC and 55 lieux-dits (climats) classified as Premier Cru. Three separate Grand Cru AOCs also lie in the commune: Montrachet, Bâtard-Montrachet and Criots-Bâtard-Montrachet.', 'src': [t5fr3.INAO_CM]},
    'area': {'text': 'Two communes in southern Côte de Beaune: Chassagne-Montrachet and Remigny. High-density vineyards (minimum 9,000 vines/ha, irrigation prohibited) on limestone and marl slopes.', 'src': [t5fr3.INAO_CM, CDC6(6898, 'Chassagne-Montrachet')]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Chassagne-Montrachet'), 'age': NO_AGE9('Chassagne-Montrachet'),
    'food': NA('Not available: the checked INAO specification page gives no specific dish pairings for Chassagne-Montrachet.'), 'foods': [],
    'try': [{'id': 'fr-puligny-montrachet', 'why': 'Immediate northern Côte de Beaune neighbour sharing the Montrachet slope'}, {'id': 'fr-meursault', 'why': 'Rich Côte de Beaune Chardonnay village just further north'}, {'id': 'fr-saint-aubin', 'why': 'Adjacent limestone valley making crisp whites and reds'}],
    'producers': NO_TIERS8('Chassagne-Montrachet'),
}
C['fr-saint-aubin'] = {
    'checked': '2026-12-26', 'wine': 'Saint-Aubin', 'colour': 'White and red', 'grape': 'Chardonnay, Pinot Noir',
    'say': [{'text': 'Saint-Aubin', 'na': 'The checked dictionary pages show no full pronunciation for this village name.', 'src': [t5fr3.INAO_SA]}],
    'taste': {'text': 'White: pale gold, round and ample with honey, almond paste and spicy nuances as it ages. Red: deep colour with solid tannins, bright fruit and lively elegance.', 'src': [t5fr3.INAO_SA]},
    'style': {'text': 'Elegant, limestone-driven Côte de Beaune dry whites and brisk, structured reds from a tucked-away side valley.', 'src': [t5fr3.INAO_SA]},
    'grapes': {'text': 'Chardonnay leads the whites (with Pinot Blanc allowed); Pinot Noir leads the reds (with Pinot Blanc, Pinot Gris and Chardonnay permitted as minor interplanted varieties).', 'src': [t5fr3.INAO_SA]},
    'levels': {'text': 'Village AOC (recognised in 1937) and 30 lieux-dits (climats) classified as Premier Cru. There are no Grand Cru vineyards in Saint-Aubin.', 'src': [t5fr3.INAO_SA]},
    'area': {'text': 'Restricted to the single commune of Saint-Aubin in a steep, winding valley set slightly back from the main Côte de Beaune slope, between the Hautes Côtes limestone plateaus and the Bresse plain.', 'src': [t5fr3.INAO_SA]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Saint-Aubin'), 'age': NO_AGE9('Saint-Aubin'),
    'food': NA('Not available: the checked INAO page gives no specific dish pairings for Saint-Aubin.'), 'foods': [],
    'try': [{'id': 'fr-chassagne-montrachet', 'why': 'Immediate neighbour on the main Côte de Beaune slope'}, {'id': 'fr-puligny-montrachet', 'why': 'Adjacent Côte de Beaune white-wine benchmark'}, {'id': 'fr-meursault', 'why': 'Larger white Burgundy neighbour just north'}],
    'producers': NO_TIERS8('Saint-Aubin'),
}
C['fr-pouilly-fuisse'] = {
    'checked': '2026-12-26', 'wine': 'Pouilly-Fuissé', 'colour': 'White only', 'grape': 'Chardonnay',
    'say': [{'text': 'Pouilly-Fuissé', 'na': 'The checked dictionary pages show no full pronunciation for this hyphenated name.', 'src': [t5fr3.INAO_PF]}],
    'taste': {'text': 'Green-gold dry white showing white flowers and citrus when young, evolving with time toward hazelnut, toasted almond, vanilla and gunflint.', 'src': [t5fr3.INAO_PF]},
    'style': {'text': 'Dry, expressive southern Burgundy Chardonnay combining limestone minerality with ripe Mâconnais texture.', 'src': [t5fr3.INAO_PF]},
    'grapes': {'text': '100% Chardonnay, the only grape permitted.', 'src': [t5fr3.INAO_PF, CDC6(5689, 'Pouilly-Fuissé')]},
    'levels': {'text': 'Village AOC (since 1936) and Premier Cru climats, formally recognised by ministerial order of 5 November 2020.', 'src': [t5fr3.INAO_PF]},
    'area': {'text': 'Four communes in southern Mâconnais — Fuissé, Solutré-Pouilly, Vergisson and Chaintré — set beneath the dramatic Jurassic limestone escarpments of Solutré and Vergisson (minimum 8,000 vines/ha, irrigation prohibited).', 'src': [t5fr3.INAO_PF, CDC6(5689, 'Pouilly-Fuissé')]},
    'temp': WHITE_TEMP, 'glass': WHITE_GLASS, 'decant': NO_DEC9('Pouilly-Fuissé'), 'age': NO_AGE9('Pouilly-Fuissé'),
    'food': {'text': 'INAO pairs Pouilly-Fuissé with white meats in sauce.', 'src': [t5fr3.INAO_PF]}, 'foods': ['poultry'],
    'try': [{'id': 'fr-saint-veran', 'why': 'Surrounding Mâconnais dry Chardonnay appellation'}, {'id': 'fr-macon', 'why': 'The broader Mâconnais regional appellation'}, {'id': 'fr-chablis', 'why': 'Cooler northern Burgundy limestone Chardonnay for contrast'}],
    'producers': NO_TIERS8('Pouilly-Fuissé'),
}
C['fr-coteaux-du-layon'] = {
    'checked': '2026-12-26', 'wine': 'Coteaux du Layon', 'colour': 'Sweet white only', 'grape': 'Chenin Blanc',
    'say': [{'text': 'Coteaux du Layon', 'na': 'The checked dictionary pages show no full pronunciation for this name.', 'src': [t5fr3.LOIRE_CL]}],
    'taste': {'text': 'Acacia honey, lemongrass and candied pineapple, apricot and quince, balanced by crisp Chenin acidity.', 'src': [t5fr3.LOIRE_CL, t5fr3.LOIRE_CL_P]},
    'style': {'text': 'Rich sweet and liquorous white wines made from overripe or botrytised Chenin Blanc grapes hand-harvested in successive passes (tries).', 'src': [t5fr3.LOIRE_CL]},
    'grapes': {'text': '100% Chenin Blanc (Pineau de la Loire), the only grape permitted.', 'src': [t5fr3.LOIRE_CL]},
    'levels': {'text': 'AOC Coteaux du Layon (created 1950), with named village designations and separate enclave crus (Quarts de Chaume and Bonnezeaux) within the valley.', 'src': [t5fr3.LOIRE_CL]},
    'area': {'text': 'Twenty communes in Maine-et-Loire along the steep slopes of the Layon river (~35,000 hl from ~300 producers), over dark Anjou noir schist, sandstone and clay soils.', 'src': [t5fr3.LOIRE_CL]},
    'temp': {'text': 'Serve chilled at 8 °C, says InterLoire.', 'src': [t5fr3.LOIRE_CL_P]},
    'glass': WHITE_GLASS, 'decant': NO_DEC9('Coteaux du Layon'), 'age': NO_AGE9('Coteaux du Layon'),
    'food': {'text': 'InterLoire suggests prawn and mango salad, Thai coconut-lemongrass fish, Roquefort with walnuts, or coconut panna cotta.', 'src': [t5fr3.LOIRE_CL_P]}, 'foods': ['seafood', 'cheese'],
    'try': [{'id': 'fr-quarts-de-chaume', 'why': 'Grand Cru sweet Chenin enclave inside the Layon valley'}, {'id': 'fr-bonnezeaux', 'why': 'Famed sweet Chenin enclave on neighbouring schist slopes'}, {'id': 'fr-anjou', 'why': 'The surrounding dry white and red Loire appellation'}],
    'producers': NO_TIERS8('Coteaux du Layon'),
}
C['fr-saumur'] = {
    'checked': '2026-12-26', 'wine': 'Saumur (still white, red, rosé and Fines Bulles sparkling)', 'colour': 'White, red, rosé and sparkling', 'grape': 'Chenin Blanc, Cabernet Franc',
    'say': [{'text': 'Saumur', 'ipa': '/so.myʁ/ (French)', 'easy': 'soh-MOOR', 'src': [FRW('Saumur')]}],
    'taste': {'text': 'Still whites show fresh orchard fruit and chalky tension; reds show bright red berries and supple spice; Fines Bulles sparkling wines are fine-beaded and crisp.', 'src': [t5fr3.LOIRE_SM, t5fr3.LOIRE_SM_FB, t5fr3.INAO_SM]},
    'style': {'text': 'Versatile chalk-hill Loire appellation covering dry Chenin whites, fresh Cabernet Franc reds, rosés and traditional-method Saumur Fines Bulles sparkling wines.', 'src': [t5fr3.LOIRE_SM, t5fr3.LOIRE_SM_FB]},
    'grapes': {'text': 'Chenin Blanc leads still whites and white Fines Bulles (with Chardonnay and Sauvignon Blanc allowed); Cabernet Franc leads reds and rosé sparkling (alongside Cabernet Sauvignon, Pinot Noir, Gamay, Grolleau and Pineau d’Aunis).', 'src': [t5fr3.LOIRE_SM_FB, CDC6(21717, 'Saumur')]},
    'levels': {'text': 'AOC Saumur covers still white, red and rosé (since 14 November 1936) alongside sparkling Saumur Fines Bulles (since 1957). Saumur-Champigny and Saumur Puy-Notre-Dame are distinct red-focused appellations.', 'src': [t5fr3.LEGI_SM, t5fr3.LOIRE_SM_FB]},
    'area': {'text': 'About 2,330 ha for still wines (570 ha red, 380 ha white, 110 ha rosé) plus ~1,600 ha for Saumur Fines Bulles across 27 communes in Maine-et-Loire, 9 in Vienne and 2 in Deux-Sèvres, centred on tuffeau chalk hills and underground cellars.', 'src': [t5fr3.LOIRE_SM, t5fr3.LOIRE_SM_FB]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Saumur'), 'age': NO_AGE9('Saumur'),
    'food': NA('Not available: the checked InterLoire overview pages name no specific dish pairings for Saumur.'), 'foods': [],
    'try': [{'id': 'fr-saumur-champigny', 'why': 'Dedicated red Cabernet Franc appellation on Saumur’s chalk slopes'}, {'id': 'fr-anjou', 'why': 'Immediate western Loire neighbour on slate and chalk'}, {'id': 'fr-vouvray', 'why': 'Chalk-grown Chenin Blanc (still and sparkling) upstream'}],
    'producers': NO_TIERS8('Saumur'),
}
C['fr-beaumes-de-venise'] = {
    'checked': '2026-12-26', 'wine': 'Beaumes de Venise (red Cru)', 'colour': 'Red only', 'grape': 'Grenache, Syrah, Mourvèdre',
    'say': [{'text': 'Beaumes de Venise', 'na': 'The checked dictionary pages show no full pronunciation for this name.', 'src': [t5fr3.VR_BV]}],
    'taste': {'text': 'Ripe red and black fruit (cherry, blackberry and cassis) lifted by spice and garrigue herbs, with fine tannins.', 'src': [t5fr3.VR_BV]},
    'style': {'text': 'Dry, aromatic southern Rhône Cru red (minimum 12.5% natural alcohol), separate from the sweet fortified Muscat de Beaumes-de-Venise AOC.', 'src': [t5fr3.VR_BV, CDC6(2873, 'Beaumes de Venise')]},
    'grapes': {'text': 'Grenache Noir is mandatory, with Grenache Noir, Syrah and Mourvèdre together making at least 60% of the blend.', 'src': [t5fr3.VR_BV, CDC6(2873, 'Beaumes de Venise')]},
    'levels': {'text': 'One Cru des Côtes du Rhône AOC for dry red wine, recognised on 9 June 2005 (maximum yield 42 hl/ha).', 'src': [t5fr3.VR_BV, CDC6(2873, 'Beaumes de Venise')]},
    'area': {'text': 'About 738 ha (20,242 hl in 2025) across four Vaucluse communes — Beaumes-de-Venise, Lafare, La Roque-Alric and Suzette — at 50 to 500 m below the Dentelles de Montmirail, over Triassic ochre soils (Diapir de Suzette), Cretaceous Terres Blanches and Jurassic Terres Grises.', 'src': [t5fr3.VR_BV]},
    'temp': RED_TEMP, 'glass': RED_GLASS,
    'decant': {'text': 'Inter Rhône’s general Cru guide recommends aerating young bottles and decanting older wines gently.', 'general': True, 'src': [t5fr3.VR_BV]},
    'age': {'text': 'Inter Rhône notes good ageing potential for Beaumes de Venise reds, without giving a fixed number of years.', 'src': [t5fr3.VR_BV]},
    'food': NA('Not available: the checked Inter Rhône Cru page gives no specific dish pairings for Beaumes de Venise.'), 'foods': [],
    'try': [{'id': 'fr-muscat-de-beaumes-de-venise', 'why': 'The famous sweet fortified Muscat AOC from the same slopes'}, {'id': 'fr-gigondas', 'why': 'Immediate Cru neighbour beneath the Dentelles de Montmirail'}, {'id': 'fr-vacqueyras', 'why': 'Neighbouring Grenache-led southern Rhône Cru'}],
    'producers': NO_TIERS8('Beaumes de Venise'),
}
C['fr-cassis'] = {
    'checked': '2026-12-26', 'wine': 'Cassis', 'colour': 'Mostly white; also rosé and red', 'grape': 'Marsanne, Clairette, Grenache',
    'say': [{'text': 'Cassis', 'ipa': '/ka.sis/ (French)', 'easy': 'kah-SEES', 'src': [FRW('Cassis')]}],
    'taste': {'text': 'White: floral, balsamic and distinctly saline or iodised. Rosé: red fruit and citrus. Red: tannic with Mediterranean underbrush notes.', 'src': [t5fr3.INAO_CS]},
    'style': {'text': 'Maritime Provençal appellation led (~70%) by dry, savoury coastal whites alongside dry rosés (~28%) and rare reds (~2%).', 'src': [t5fr3.INAO_CS]},
    'grapes': {'text': 'Whites are built on Marsanne and Clairette; reds and rosés draw on Grenache, Cinsault and Mourvèdre.', 'src': [t5fr3.INAO_CS, CDC6(3896, 'Cassis')]},
    'levels': {'text': 'One village AOC (recognised 15 May 1936 as one of France’s first wine appellations) with no sub-tiers; maximum yield 45 hl/ha.', 'src': [t5fr3.INAO_CS, CDC6(3896, 'Cassis')]},
    'area': {'text': 'Confined exclusively to the coastal commune of Cassis (~20 km from Marseille) on limestone terraces (restanques) overlooking the Mediterranean.', 'src': [t5fr3.INAO_CS]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Cassis'), 'age': NO_AGE9('Cassis'),
    'food': {'text': 'INAO highlights Cassis white as a classic match for fish and Marseille bouillabaisse.', 'src': [t5fr3.INAO_CS]}, 'foods': ['seafood'],
    'try': [{'id': 'fr-bandol', 'why': 'Coastal Provençal neighbour famed for Mourvèdre reds and rosés'}, {'id': 'fr-palette', 'why': 'Small historic Provençal limestone enclave near Aix-en-Provence'}, {'id': 'fr-cotes-de-provence', 'why': 'The broader Provençal appellation next door'}],
    'producers': NO_TIERS8('Cassis'),
}
C['fr-collioure'] = {
    'checked': '2026-12-26', 'wine': 'Collioure', 'colour': 'Red, rosé and white (all dry)', 'grape': 'Grenache, Grenache Gris, Syrah',
    'say': [{'text': 'Collioure', 'ipa': '/kɔ.ljuʁ/ (French)', 'easy': 'koh-LYOOR', 'src': [FRW('Collioure')]}],
    'taste': {'text': 'Red: dark colour, ripe fruit and spice with firm tannins. Rosé: fresh fruit. White: full-bodied with ripe fruit and a subtle tannic grip.', 'src': [t5fr3.INAO_CO]},
    'style': {'text': 'Dry Mediterranean coastal wines (red, rosé and white) sharing the same steep schist slopes as sweet fortified Banyuls.', 'src': [t5fr3.INAO_CO]},
    'grapes': {'text': 'Grenache Noir leads reds and rosés alongside Syrah and Mourvèdre; whites feature the rare Grenache Gris alongside Grenache Blanc.', 'src': [t5fr3.INAO_CO, CDC6(5647, 'Collioure')]},
    'levels': {'text': 'One AOC covering dry red (since 1971), rosé (since 1991) and white (since 2003); base yield 40 hl/ha (ceiling 48 hl/ha), irrigation prohibited.', 'src': [t5fr3.INAO_CO, CDC6(5647, 'Collioure')]},
    'area': {'text': 'Four coastal communes in Pyrénées-Orientales on the Côte Vermeille bordering Spain, on steep primary schist terraces held by dry-stone walls and peu de gall drainage channels, cooled by Tramontane winds and maritime nights.', 'src': [t5fr3.INAO_CO]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Collioure'),
    'age': {'text': 'INAO notes good keeping capacity for Collioure reds, without stating a specific number of years.', 'src': [t5fr3.INAO_CO]},
    'food': NA('Not available: the checked INAO page gives no specific dish pairings for Collioure.'), 'foods': [],
    'try': [{'id': 'fr-banyuls', 'why': 'Sweet fortified Vin Doux Naturel from the exact same four coastal villages'}, {'id': 'fr-cotes-du-roussillon-villages', 'why': 'Inland Roussillon red appellation'}, {'id': 'fr-cotes-du-roussillon', 'why': 'The broader Roussillon regional appellation'}],
    'producers': IT_OLD('Collioure', '2018, 2019 and 2021 articles on the Wines of Roussillon (CIVR) site'),
}
C['fr-monbazillac'] = {
    'checked': '2026-12-26', 'wine': 'Monbazillac', 'colour': 'Sweet white only', 'grape': 'Sémillon, Sauvignon Blanc, Muscadelle',
    'say': [{'text': 'Monbazillac', 'ipa': '/mɔ̃.ba.zi.jak/ (French)', 'easy': 'mohn-bah-zee-YAHK', 'src': [FRW('Monbazillac')]}],
    'taste': {'text': 'Golden colour darkening with age; honey, acacia, peach, citrus, mirabelle plum and candied or dried fruit.', 'src': [t5fr3.INAO_MB]},
    'style': {'text': 'Botrytised sweet white wine (>45 g/l residual sugar) hand-harvested in successive passes (tries) once autumn morning mists and sunny afternoons concentrate the berries.', 'src': [t5fr3.INAO_MB]},
    'grapes': {'text': 'Sémillon, Sauvignon Blanc, Sauvignon Gris and Muscadelle (with minor Chenin Blanc, Ondenc and Ugni Blanc listed in the register).', 'src': [t5fr3.INAO_MB]},
    'levels': {'text': 'One AOC (recognised 15 May 1936, one of France’s first six wine AOCs); maximum yield 40 hl/ha, minimum 4,000 vines/ha, irrigation prohibited.', 'src': [t5fr3.INAO_MB, t5fr3.LEGI_MB]},
    'area': {'text': 'North-facing slopes and terraces between the left bank of the Dordogne and La Gardonnette south of Bergerac, where autumn valley mists favour noble rot.', 'src': [t5fr3.INAO_MB]},
    'temp': WHITE_TEMP, 'glass': WHITE_GLASS, 'decant': NO_DEC9('Monbazillac'),
    'age': {'text': 'INAO describes Monbazillac as a prodigious vin de garde (citing preserved 1747 bottles recovered in 1984), without giving a standard drinking window in years.', 'src': [t5fr3.INAO_MB]},
    'food': NA('Not available: the checked INAO page gives no specific dish pairings for Monbazillac.'), 'foods': [],
    'try': [{'id': 'fr-sauternes', 'why': 'Bordeaux’s benchmark botrytised Sémillon–Sauvignon sweet white'}, {'id': 'fr-bergerac', 'why': 'The surrounding Dordogne appellation for dry whites and reds'}, {'id': 'fr-jurancon', 'why': 'South-West French sweet white made from Petit and Gros Manseng'}],
    'producers': NO_TIERS8('Monbazillac'),
}

# Tier 5, third list, group 9 (26 Dec 2026): nine Italian DOC appellations
import t5_italy3 as t5it3

C['it-langhe'] = {
    'checked': '2026-12-26', 'wine': 'Langhe DOC (Nebbiolo, Rosso, Bianco and varietals)', 'colour': 'Red, white and rosé', 'grape': 'Nebbiolo, Barbera, Arneis',
    'say': [{'text': 'Langhe', 'na': 'The checked pages give no pronunciation for this Italian regional name.', 'src': [t5it3.LV_LANGHE]}],
    'taste': {'text': 'Wide range by grape: structured, aromatic Nebbiolo and bright Barbera reds; delicate, dry Arneis, Nascetta, Favorita and Chardonnay whites.', 'src': [t5it3.LV_LANGHE, t5it3.LV_LANGHE_PDF]},
    'style': {'text': 'Flexible territorial Piedmont DOC covering single-variety wines and blends from both native and international grapes across dry still, frizzante (Freisa) and passito styles.', 'src': [t5it3.LV_LANGHE, t5it3.LV_LANGHE_PDF]},
    'grapes': {'text': 'Permits varietal wines from Nebbiolo, Barbera, Dolcetto, Freisa, Cabernet Sauvignon, Merlot, Pinot Nero, Arneis, Favorita, Nascetta, Chardonnay, Riesling, Rossese Bianco and Sauvignon, plus Rosso, Bianco and Rosato blends.', 'src': [t5it3.LV_LANGHE, t5it3.LV_LANGHE_PDF]},
    'levels': {'text': 'One territorial DOC (created 22 November 1994) allowing optional vineyard (vigna) mentions on specified varietals and the Nascetta del Comune di Novello subzone.', 'src': [t5it3.LV_LANGHE, t5it3.LV_LANGHE_PDF]},
    'area': {'text': 'Hills of the Langhe and Roero around Alba in Cuneo province, over a complex mosaic of marly, calcareous, sandy and clay soils.', 'src': [t5it3.LV_LANGHE]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Langhe DOC'), 'age': NO_AGE9('Langhe DOC'),
    'food': NA('Not available: the checked consortium page gives no specific dish pairings for Langhe DOC.'), 'foods': [],
    'try': [{'id': 'it-barolo', 'why': 'Flagship Nebbiolo DOCG on Langhe marl hills'}, {'id': 'it-barbaresco', 'why': 'Neighbouring Nebbiolo DOCG east of Alba'}, {'id': 'it-barbera-d-alba', 'why': 'Dedicated Barbera DOC across the same Alba hills'}],
    'producers': NO_TIERS8('Langhe DOC'),
}
C['it-barbera-d-alba'] = {
    'checked': '2026-12-26', 'wine': 'Barbera d’Alba', 'colour': 'Red only', 'grape': 'Barbera',
    'say': [{'text': 'Barbera d’Alba', 'na': 'The checked pages give no pronunciation for this Italian appellation name.', 'src': [t5it3.LV_BARBERA_PDF]}],
    'taste': {'text': 'Vibrant, fresh red fruit with lively Barbera acidity and fuller structure in Superiore bottlings.', 'src': [t5it3.LV_BARBERA_PDF, t5it3.LV_CHECKIN]},
    'style': {'text': 'Dry Piedmont red built on Barbera from the Langhe and Roero hills around Alba, made in fresh everyday versions and oak-aged Superiore.', 'src': [t5it3.LV_BARBERA_PDF]},
    'grapes': {'text': 'Barbera (at least 85%, with up to 15% Nebbiolo permitted under the DOC specification).', 'src': [t5it3.LV_BARBERA_PDF]},
    'levels': {'text': 'Barbera d’Alba DOC (recognised 27 May 1970) and Barbera d’Alba Superiore (longer minimum cellar ageing before release).', 'src': [t5it3.LV_BARBERA_PDF]},
    'area': {'text': 'The municipality of Alba plus 39 full communes and 13 partial communes across the Langhe and Roero hills.', 'src': [t5it3.LV_CHECKIN, t5it3.LV_BARBERA_PDF]},
    'temp': RED_TEMP, 'glass': RED_GLASS, 'decant': NO_DEC9('Barbera d’Alba'), 'age': NO_AGE9('Barbera d’Alba'),
    'food': NA('Not available: the checked consortium pages give no specific dish pairings for Barbera d’Alba.'), 'foods': [],
    'try': [{'id': 'it-barbera-d-asti', 'why': 'Neighbouring Barbera DOCG across the Asti hills'}, {'id': 'it-langhe', 'why': 'Territorial Alba-area DOC covering Nebbiolo, Barbera and whites'}, {'id': 'it-roero', 'why': 'Sandy-hill neighbour across the Tanaro river'}],
    'producers': NO_TIERS8('Barbera d’Alba'),
}
C['it-trento'] = {
    'checked': '2026-12-26', 'wine': 'Trento DOC (Trentodoc)', 'colour': 'Sparkling white and rosé', 'grape': 'Chardonnay, Pinot Nero, Pinot Bianco',
    'say': [{'text': 'Trento', 'na': 'The checked pages give no pronunciation for this name.', 'src': [t5it3.TD_DOC]}],
    'taste': {'text': 'Fine, persistent perlage with crisp mountain acidity and yeast-aged complexity from extended lees contact.', 'src': [t5it3.TD_DOC, t5it3.TD_GLOS]},
    'style': {'text': 'Mountain traditional-method (Metodo Classico) bottle-fermented sparkling wine in white and rosé, from non-vintage to long-aged Riserva.', 'src': [t5it3.TD_DOC, t5it3.TN_DISC]},
    'grapes': {'text': 'Chardonnay, Pinot Nero, Pinot Bianco and Meunier, used singly or in any blend.', 'src': [t5it3.TD_GLOS, t5it3.TN_DISC]},
    'levels': {'text': 'Three minimum lees-ageing tiers within Trento DOC (recognised 9 July 1993): Senza Annata (at least 15 months on lees), Millesimato (at least 24 months) and Riserva (at least 36 months).', 'src': [t5it3.TD_DOC, t5it3.TN_DISC]},
    'area': {'text': 'Alpine slopes and mountain valleys of the province of Trento, where high-altitude diurnal swings preserve acidity for early-harvested base wines (max grape yield 15 t/ha).', 'src': [t5it3.TD_DOC, t5it3.TN_DISC]},
    'temp': SPARK_TEMP, 'glass': NA('Not available: no checked official source gives a glass shape for Trento DOC.'), 'decant': NO_DEC9('Trento DOC'), 'age': NO_AGE9('Trento DOC'),
    'food': NA('Not available: the checked Istituto Trento DOC pages give no specific dish pairings.'), 'foods': [],
    'try': [{'id': 'it-franciacorta', 'why': 'Lombardy’s bottle-fermented sparkling DOCG'}, {'id': 'it-trentino', 'why': 'Still whites and reds from the same Trentino valleys'}, {'id': 'it-alta-langa', 'why': 'Piedmont’s high-altitude Metodo Classico DOCG'}],
    'producers': NO_TIERS8('Trento DOC'),
}
C['it-friuli-colli-orientali'] = {
    'checked': '2026-12-26', 'wine': 'Friuli Colli Orientali', 'colour': 'White and red (still and sweet)', 'grape': 'Friulano, Ribolla Gialla, Refosco dal Peduncolo Rosso',
    'say': [{'text': 'Friuli Colli Orientali', 'na': 'The checked pages give no pronunciation for this Italian appellation name.', 'src': [t5it3.CO_TERR]}],
    'taste': {'text': 'Crisp, aromatic hill whites and savoury native reds, plus sweet meditation wines in historic enclaves.', 'src': [t5it3.CO_TERR, t5it3.CO_CONS]},
    'style': {'text': 'Hillside Friulian appellation celebrated for pure single-varietal native whites (Friulano, Ribolla Gialla, Malvasia, Picolit/Verduzzo heritage) alongside structured native reds.', 'src': [t5it3.CO_TERR]},
    'grapes': {'text': 'Native Friulano, Ribolla Gialla, Verduzzo Friulano, Refosco dal Peduncolo Rosso, Schioppettino, Pignolo and Tazzelenghe alongside Pinot Grigio, Sauvignon, Chardonnay and Merlot.', 'src': [t5it3.CO_TERR, t5it3.MASAF('Friuli Colli Orientali')]},
    'levels': {'text': 'DOC established in 1970, including historic subzones such as Cialla, Rosazzo and Schioppettino di Prepotto; Ramandolo and Colli Orientali del Friuli Picolit are separate DOCGs.', 'src': [t5it3.CO_TERR, t5it3.CO_CONS]},
    'area': {'text': 'Sun-exposed eastern hills of Udine province in Friuli-Venezia Giulia bordering Slovenia, sheltered by the Julian Prealps and tempered by Adriatic breezes.', 'src': [t5it3.CO_TERR]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Friuli Colli Orientali'), 'age': NO_AGE9('Friuli Colli Orientali'),
    'food': NA('Not available: the checked consortium pages give no specific dish pairings for Friuli Colli Orientali.'), 'foods': [],
    'try': [{'id': 'it-collio-goriziano', 'why': 'Immediate border-hill neighbour in Gorizia province'}, {'id': 'it-friuli-grave', 'why': 'Stony alluvial plain DOC further west in Friuli'}, {'id': 'it-ramandolo', 'why': 'Sweet Verduzzo DOCG enclave at the northern edge of the hills'}],
    'producers': NO_TIERS8('Friuli Colli Orientali'),
}
C['it-montepulciano-d-abruzzo'] = {
    'checked': '2026-12-26', 'wine': 'Montepulciano d’Abruzzo', 'colour': 'Red only', 'grape': 'Montepulciano',
    'say': [{'text': 'Montepulciano d’Abruzzo', 'na': 'The checked pages give no pronunciation for this name.', 'src': [t5it3.AB_SCHEDA]}],
    'taste': {'text': 'Intense ruby with violet hues in youth turning garnet with age; ripe red-fruit aromas, generous colour and supple-to-firm tannins.', 'src': [t5it3.AB_DISC, t5it3.AB_SCHEDA]},
    'style': {'text': 'Dry central-Italian red built on the Montepulciano grape (unrelated to Tuscany’s Vino Nobile di Montepulciano), spanning juicy young reds to structured Riserva bottlings.', 'src': [t5it3.AB_DISC, t5it3.AB_SCHEDA]},
    'grapes': {'text': 'At least 85% Montepulciano, with up to 15% other non-aromatic red varieties authorised in Abruzzo.', 'src': [t5it3.AB_DISC, t5it3.AB_SCHEDA]},
    'levels': {'text': 'Montepulciano d’Abruzzo DOC (recognised 24 May 1968), Riserva (aged at least 2 years, including wood), regional subzones, and the separate Colline Teramane Montepulciano d’Abruzzo DOCG.', 'src': [t5it3.AB_SCHEDA, t5it3.AB_DISC]},
    'area': {'text': 'Hilly coastal and inland slopes across Abruzzo between the Apennines (Gran Sasso and Maiella) and the Adriatic Sea.', 'src': [t5it3.AB_DISC, t5it3.AB_SCHEDA]},
    'temp': RED_TEMP, 'glass': RED_GLASS, 'decant': NO_DEC9('Montepulciano d’Abruzzo'), 'age': NO_AGE9('Montepulciano d’Abruzzo'),
    'food': NA('Not available: the checked consortium technical sheet gives no specific dish pairings for Montepulciano d’Abruzzo.'), 'foods': [],
    'try': [{'id': 'it-colline-teramane-montepulciano-d-abruzzo', 'why': 'The stricter northern Abruzzo Montepulciano DOCG'}, {'id': 'it-cerasuolo-d-abruzzo', 'why': 'Deep-pink Montepulciano rosé DOC from the same region'}, {'id': 'it-trebbiano-d-abruzzo', 'why': 'Abruzzo’s flagship white-wine DOC'}],
    'producers': NO_TIERS8('Montepulciano d’Abruzzo'),
}
C['it-sicilia'] = {
    'checked': '2026-12-26', 'wine': 'Sicilia DOC', 'colour': 'White, red, rosé and sparkling', 'grape': 'Nero d’Avola, Grillo, Catarratto',
    'say': [{'text': 'Sicilia', 'na': 'The checked pages give no pronunciation for this Italian regional name.', 'src': [t5it3.SI_CONS]}],
    'taste': {'text': 'Nero d’Avola: ruby-garnet, structured and tannic with ageability. Frappato: fine, fruity, for early drinking. Grillo and Catarratto: pale straw, crisp and aromatic Mediterranean whites.', 'src': [t5it3.SI_VIT]},
    'style': {'text': 'Island-wide Sicilian DOC spotlighting native island grapes (Nero d’Avola, Grillo, Catarratto, Frappato, Perricone, Nocera, Carricante) alongside international varieties.', 'src': [t5it3.SI_CONS, t5it3.SI_VIT]},
    'grapes': {'text': 'Led by Nero d’Avola, Grillo (a Catarratto × Zibibbo cross), Catarratto, Frappato, Perricone, Nocera, Nerello Mascalese, Nerello Cappuccio and Carricante.', 'src': [t5it3.SI_VIT]},
    'levels': {'text': 'One island-wide DOC established on 22 November 2011 (covering Bianco, Rosso, Rosato, Spumante, Vendemmia Tardiva and varietal bottlings); Etna, Cerasuolo di Vittoria and Marsala remain separate appellations.', 'src': [t5it3.SI_CONS]},
    'area': {'text': 'Spans the island of Sicily across coastal plains, inland hills and volcanic foothills — from Trapani and Agrigento in the west to Catania, Messina and Siracusa in the east.', 'src': [t5it3.SI_VIT, t5it3.SI_CONS]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Sicilia DOC'),
    'age': {'text': 'Consorzio notes Nero d’Avola is suited to ageing while Frappato and light Catarratto styles are best drunk young; no fixed number of years is given.', 'src': [t5it3.SI_VIT]},
    'food': NA('Not available: the checked Sicilia DOC consortium pages give no specific dish pairings.'), 'foods': [],
    'try': [{'id': 'it-etna', 'why': 'High-altitude volcanic Nerello Mascalese and Carricante DOC'}, {'id': 'it-cerasuolo-di-vittoria', 'why': 'Sicily’s only DOCG, blending Nero d’Avola and Frappato'}, {'id': 'it-marsala', 'why': 'Western Sicily’s historic fortified wine DOC'}],
    'producers': IT_OLD('Sicilia DOC', 'a 4 April 2023 board-election announcement of the Consorzio di Tutela Vini DOC Sicilia'),
}
C['it-lambrusco-di-sorbara'] = {
    'checked': '2026-12-26', 'wine': 'Lambrusco di Sorbara', 'colour': 'Rosé to light ruby red (frizzante and spumante)', 'grape': 'Lambrusco di Sorbara, Lambrusco Salamino',
    'say': [{'text': 'Lambrusco di Sorbara', 'na': 'The checked pages give no pronunciation for this Italian appellation name.', 'src': [t5it3.LM_SORB]}],
    'taste': {'text': 'Pale rosé to light ruby with lively pink foam; signature violet and rose-petal florals with blueberry, cherry and red-fruit notes, brisk acidity and graceful tannin.', 'src': [t5it3.LM_SORB, t5it3.LM_VIT]},
    'style': {'text': 'The palest, most aromatic and highest-acid of the Modenese Lambruscos — delicate and light-bodied in secco, semisecco, amabile or dolce styles.', 'src': [t5it3.LM_SORB]},
    'grapes': {'text': 'At least 60% Lambrusco di Sorbara, up to 40% Lambrusco Salamino (needed to pollinate self-sterile Sorbara vines), and up to 15% other Lambrusco varieties.', 'src': [t5it3.LM_SORB, t5it3.LM_VIT]},
    'levels': {'text': 'One DOC (recognised 1 May 1970) covering rosso and rosato in secco, semisecco, amabile and dolce sweetness levels (max grape yield 180 q/ha).', 'src': [t5it3.LM_SORB, t5it3.MASAF('Lambrusco di Sorbara')]},
    'area': {'text': 'Twelve communes on the central Modenese plain north of Modena: Bastiglia, Bomporto, Campogalliano, Camposanto, Carpi, Castelfranco Emilia, Modena, Nonantola, Ravarino, San Cesario, San Prospero and Soliera.', 'src': [t5it3.LM_SORB]},
    'temp': SPARK_TEMP, 'glass': NA('Not available: no checked official source gives a glass shape for Lambrusco di Sorbara.'), 'decant': NO_DEC9('Lambrusco di Sorbara'), 'age': NO_AGE9('Lambrusco di Sorbara'),
    'food': NA('Not available: the checked consortium page praises its food versatility without naming specific dishes.'), 'foods': [],
    'try': [{'id': 'it-lambrusco-grasparossa-di-castelvetro', 'why': 'Deeper, fuller hillside Lambrusco DOC south of Modena'}, {'id': 'it-lambrusco-salamino-di-santa-croce', 'why': 'Neighbouring Modenese Lambrusco DOC'}, {'id': 'it-colli-bolognesi', 'why': 'Emilian hills immediately east around Bologna'}],
    'producers': NO_TIERS8('Lambrusco di Sorbara'),
}
C['it-verdicchio-di-matelica'] = {
    'checked': '2026-12-26', 'wine': 'Verdicchio di Matelica', 'colour': 'White only (still, spumante and passito)', 'grape': 'Verdicchio',
    'say': [{'text': 'Verdicchio di Matelica', 'na': 'The checked pages give no pronunciation for this Italian appellation name.', 'src': [t5it3.IMT_MAT]}],
    'taste': {'text': 'Crystalline pale straw with green glints; citrus, hawthorn, broom flower and sweet-to-bitter almond over a taut, saline, high-acid palate.', 'src': [t5it3.IMT_MAT]},
    'style': {'text': 'A crisp, structured “mountain Verdicchio” from an inland Apennine valley — drier and more linear than coastal Castelli di Jesi, with spumante and passito styles also permitted.', 'src': [t5it3.IMT_MAT, t5it3.MASAF('Verdicchio di Matelica')]},
    'grapes': {'text': 'At least 85% Verdicchio, with up to 15% other white varieties grown in the Marche.', 'src': [t5it3.IMT_MAT]},
    'levels': {'text': 'Verdicchio di Matelica DOC (recognised 21 July 1967, the Marche’s first DOC) covers still, spumante and passito; Verdicchio di Matelica Riserva is a separate DOCG.', 'src': [t5it3.IMT_MAT, t5it3.MASAF('Verdicchio di Matelica')]},
    'area': {'text': 'About 381.68 ha at 250 to 700 m elevation in the inland north–south Esino valley across parts of Matelica, Esanatoglia, Gagliole, Castelraimondo, Camerino, Pioraco (Macerata), Cerreto d’Esi and Fabriano (Ancona), over calcarenite and marly-limestone soils (<14 °C mean temperature, >700–800 mm annual rain).', 'src': [t5it3.IMT_MAT]},
    'temp': WHITE_TEMP, 'glass': WHITE_GLASS, 'decant': NO_DEC9('Verdicchio di Matelica'), 'age': NO_AGE9('Verdicchio di Matelica'),
    'food': NA('Not available: the checked IMT page gives no specific dish pairings for Verdicchio di Matelica.'), 'foods': [],
    'try': [{'id': 'it-verdicchio-dei-castelli-di-jesi', 'why': 'Larger, sea-influenced Verdicchio DOC downstream toward the Adriatic'}, {'id': 'it-verdicchio-di-matelica-riserva', 'why': 'The separate age-worthy Riserva DOCG of the same valley'}, {'id': 'it-rosso-conero', 'why': 'Coastal Marche Montepulciano red DOC on Monte Conero'}],
    'producers': IT_OLD('Verdicchio di Matelica', 'the Istituto Marchigiano di Tutela Vini (IMT) member list dated 1 January 2026'),
}
C['it-rosso-conero'] = {
    'checked': '2026-12-26', 'wine': 'Rosso Conero', 'colour': 'Red only', 'grape': 'Montepulciano',
    'say': [{'text': 'Rosso Conero', 'na': 'The checked pages give no pronunciation for this Italian appellation name.', 'src': [t5it3.IMT_CON]}],
    'taste': {'text': 'Deep ruby with violet glints turning garnet with age; sour cherry (amarena), raspberry, plum and violet notes with firm tannins, lively acidity and savoury grip.', 'src': [t5it3.IMT_CON]},
    'style': {'text': 'Structured, full-bodied coastal Marche red from late-harvested Montepulciano grown on the limestone-clay slopes of Monte Conero.', 'src': [t5it3.IMT_CON]},
    'grapes': {'text': 'At least 85% Montepulciano, with up to 15% other non-aromatic red varieties authorised in the Marche.', 'src': [t5it3.IMT_CON]},
    'levels': {'text': 'Rosso Conero DOC (recognised 21 July 1967); Conero Riserva is a separate DOCG requiring extended ageing.', 'src': [t5it3.IMT_CON, t5it3.MASAF('Rosso Cònero')]},
    'area': {'text': 'About 109.82 ha (2025: 8,464 hl certified) across Ancona, Offagna, Camerano, Sirolo, Numana and parts of Castelfidardo and Osimo on the Adriatic promontory of Monte Conero (hills around 200 m, peak 550 m), over calcareous-chalk and clay soils (~15 °C mean temperature, ~700 mm annual rain).', 'src': [t5it3.IMT_CON]},
    'temp': RED_TEMP, 'glass': RED_GLASS, 'decant': NO_DEC9('Rosso Conero'),
    'age': {'text': 'The official MASAF disciplinare notes Rosso Conero can evolve in bottle for over 10 years as its youthful tannins soften.', 'src': [t5it3.MASAF('Rosso Cònero')]},
    'food': NA('Not available: the checked IMT page gives no specific dish pairings for Rosso Conero.'), 'foods': [],
    'try': [{'id': 'it-conero', 'why': 'The separate Conero Riserva DOCG from the same coastal promontory'}, {'id': 'it-rosso-piceno', 'why': 'Broader Marche Montepulciano–Sangiovese red DOC'}, {'id': 'it-montepulciano-d-abruzzo', 'why': 'Abruzzo’s flagship Montepulciano red DOC further south'}],
    'producers': NO_TIERS8('Rosso Conero'),
}

# Tier 5, third list, group 10 (26 Dec 2026): nine Iberian wine regions (Spain & Portugal)
import t5_iberia3 as t5ib3

C['es-toro'] = {
    'checked': '2026-12-26', 'wine': 'Toro', 'colour': 'Mostly red; also rosé and white', 'grape': 'Tinta de Toro, Garnacha, Malvasía Castellana',
    'say': [{'text': 'Toro', 'na': 'The checked pages give no pronunciation for this Spanish appellation name.', 'src': [t5ib3.TORO_GRAPE]}],
    'taste': {'text': 'Deeply coloured, full-bodied Tinta de Toro reds with concentrated dark fruit and firm structure; smaller volumes of crisp Verdejo and Malvasía whites and fresh rosés.', 'src': [t5ib3.TORO_GRAPE, t5ib3.TORO_LEG]},
    'style': {'text': 'Structured, long-lived continental Castilla y León reds led by Tinta de Toro (the local Tempranillo biotype), alongside rosés and dry whites.', 'src': [t5ib3.TORO_GRAPE, t5ib3.TORO_LEG]},
    'grapes': {'text': 'Tinta de Toro leads the reds (with Garnacha Tinta); Malvasía Castellana and Verdejo lead the whites.', 'src': [t5ib3.TORO_GRAPE]},
    'levels': {'text': 'One Denominación de Origen (recognised 25 May 1987), using Spain’s traditional Joven, Crianza, Reserva and Gran Reserva ageing categories.', 'src': [t5ib3.TORO_LEG]},
    'area': {'text': 'High-altitude plateau along the Duero river in Zamora and Valladolid provinces (Castilla y León), with hot summers, cold winters and old ungrafted bush vines.', 'src': [t5ib3.TORO_LEG, t5ib3.TORO_GRAPE]},
    'temp': RED_TEMP, 'glass': RED_GLASS, 'decant': NO_DEC9('Toro'), 'age': NO_AGE9('Toro'),
    'food': NA('Not available: the checked D.O. Toro pages give no specific dish pairings.'), 'foods': [],
    'try': [{'id': 'es-ribera-del-duero', 'why': 'Upstream Duero Tempranillo neighbour at higher altitude'}, {'id': 'es-rueda', 'why': 'Immediate eastern neighbour famous for dry Verdejo whites'}, {'id': 'es-cigales', 'why': 'Castilla y León neighbour known for rosados and Tinto del País reds'}],
    'producers': NO_TIERS8('Toro'),
}
C['es-ribeiro'] = {
    'checked': '2026-12-26', 'wine': 'Ribeiro', 'colour': 'Mostly white; also red and sweet Tostado', 'grape': 'Treixadura, Torrontés, Loureira',
    'say': [{'text': 'Ribeiro', 'na': 'The checked pages give no pronunciation for this Galician appellation name.', 'src': [t5ib3.RIB_TX]}],
    'taste': {'text': 'Treixadura-led whites are refined, smooth and balanced with Atlantic freshness and bottle-ageing potential.', 'src': [t5ib3.RIB_TX]},
    'style': {'text': 'Galicia’s oldest Denominación de Origen (1932), centred on aromatic, multi-varietal Atlantic white blends alongside light local reds and rare sweet Tostado.', 'src': [t5ib3.RIB_90, t5ib3.RIB_TX]},
    'grapes': {'text': 'Treixadura is the flagship white grape, traditionally blended with local Galician varieties such as Torrontés, Loureira, Godello and Albariño.', 'src': [t5ib3.RIB_TX]},
    'levels': {'text': 'One Denominación de Origen (recognised 1932), distinguishing wineries (bodegas) and small grower-bottlers (colleiteiros).', 'src': [t5ib3.RIB_90]},
    'area': {'text': 'Sheltered river valleys around Ribadavia in Ourense province (southern Galicia), where well-oriented slopes and warm soils allow slow-ripening Treixadura to mature.', 'src': [t5ib3.RIB_TX]},
    'temp': WHITE_TEMP, 'glass': WHITE_GLASS, 'decant': NO_DEC9('Ribeiro'),
    'age': {'text': 'Consello Regulador notes that Treixadura-predominant whites evolve well in bottle, without stating a fixed number of years.', 'src': [t5ib3.RIB_TX]},
    'food': NA('Not available: the checked D.O. Ribeiro pages give no specific dish pairings.'), 'foods': [],
    'try': [{'id': 'es-rias-baixas', 'why': 'Coastal Galician neighbour famed for Albariño whites'}, {'id': 'es-valdeorras', 'why': 'Inland eastern Galician DO led by Godello'}, {'id': 'es-ribeira-sacra', 'why': 'Steep terraced Galician valley famed for Mencía reds'}],
    'producers': NO_TIERS8('Ribeiro'),
}
C['es-lanzarote'] = {
    'checked': '2026-12-26', 'wine': 'Lanzarote', 'colour': 'Mostly white (dry to sweet); also rosé, red and sparkling', 'grape': 'Malvasía Volcánica, Listán Blanco, Listán Negro',
    'say': [{'text': 'Lanzarote', 'na': 'The checked pages give no pronunciation for this Canary Islands name.', 'src': [t5ib3.LNZ_CR]}],
    'taste': {'text': 'Clean, aromatic floral and fruity whites; overripe and sweet styles show ripe, raisined and candied fruit on a dense, savoury, complex palate.', 'src': [t5ib3.LNZ_BOE]},
    'style': {'text': 'Volcanic island wines led by dry, semi-sweet and sweet Malvasía Volcánica whites, alongside smaller volumes of rosé, red and sparkling wines.', 'src': [t5ib3.LNZ_BOE, t5ib3.LNZ_CR]},
    'grapes': {'text': 'Malvasía Volcánica is the island’s signature white grape, alongside Listán Blanco, Moscatel and Listán Negro.', 'src': [t5ib3.LNZ_CR]},
    'levels': {'text': 'One island-wide Denominación de Origen (established 14 December 1993) covering still whites, rosés and reds (min. 9% vol.), sparkling wines (min. 10% vol.) and overripe-grape wines (min. 13% vol.).', 'src': [t5ib3.LNZ_BOE]},
    'area': {'text': 'Covers the entire volcanic island of Lanzarote (Canary Islands), famous for La Geria’s hand-dug hollows (hoyos) in black volcanic ash (picón) shielded by dry-stone walls.', 'src': [t5ib3.LNZ_BOE, t5ib3.LNZ_CR]},
    'temp': WHITE_TEMP, 'glass': WHITE_GLASS, 'decant': NO_DEC9('Lanzarote'), 'age': NO_AGE9('Lanzarote'),
    'food': NA('Not available: the checked D.O. Lanzarote and BOE regulation pages give no specific dish pairings.'), 'foods': [],
    'try': [{'id': 'es-valle-de-la-orotava', 'why': 'Volcanic northern Tenerife DO famous for braided cordón trenzado vines'}, {'id': 'es-tacoronte-acentejo', 'why': 'Tenerife’s oldest DO, centred on Listán Negro reds'}, {'id': 'es-ycoden-daute-isora', 'why': 'North-western Tenerife volcanic slopes'}],
    'producers': NO_TIERS8('Lanzarote'),
}
C['es-valle-de-la-orotava'] = {
    'checked': '2026-12-26', 'wine': 'Valle de La Orotava', 'colour': 'White, red and rosé', 'grape': 'Listán Blanco, Listán Negro, Vijariego Negro',
    'say': [{'text': 'Valle de La Orotava', 'na': 'The checked pages give no pronunciation for this Tenerife appellation name.', 'src': [t5ib3.ORO_CT]}],
    'taste': {'text': 'Volcanic, Atlantic-influenced dry whites and savoury, peppery reds shaped by humid trade winds and mild island temperatures.', 'src': [t5ib3.ORO_CT, t5ib3.ORO_VAR]},
    'style': {'text': 'Northern Tenerife volcanic appellation distinguished worldwide by cordón trenzado — long, multi-metre braided vine canes trained above the ground.', 'src': [t5ib3.ORO_CT]},
    'grapes': {'text': 'Listán Blanco de Canarias and Listán Negro dominate, alongside indigenous Vijariego Negro, Vijariego Blanco, Albillo Criollo, Malvasía and Baboso Negro.', 'src': [t5ib3.ORO_CT, t5ib3.ORO_VAR]},
    'levels': {'text': 'One Denominación de Origen (ratified 15 November 1995) covering white, rosé and red wines.', 'src': [t5ib3.ORO_BOE]},
    'area': {'text': 'Volcanic northern slopes of Tenerife across Los Realejos, La Orotava and Puerto de la Cruz, with mild temperatures and steady trade-wind humidity.', 'src': [t5ib3.ORO_CT, t5ib3.ORO_BOE]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Valle de La Orotava'), 'age': NO_AGE9('Valle de La Orotava'),
    'food': NA('Not available: the checked D.O. Valle de La Orotava pages give no specific dish pairings.'), 'foods': [],
    'try': [{'id': 'es-lanzarote', 'why': 'Canary Islands volcanic neighbour famed for Malvasía Volcánica'}, {'id': 'es-tacoronte-acentejo', 'why': 'Immediate eastern neighbour on northern Tenerife'}, {'id': 'es-ycoden-daute-isora', 'why': 'Immediate western volcanic neighbour on Tenerife'}],
    'producers': NO_TIERS8('Valle de La Orotava'),
}
C['es-terra-alta'] = {
    'checked': '2026-12-26', 'wine': 'Terra Alta', 'colour': 'White, red, rosé and traditional sweet/rancio', 'grape': 'Garnatxa Blanca, Garnatxa Negra, Garnatxa Peluda',
    'say': [{'text': 'Terra Alta', 'na': 'The checked pages give no pronunciation for this Catalan appellation name.', 'src': [t5ib3.TA_BOE]}],
    'taste': {'text': 'Textured, aromatic Mediterranean Garnatxa Blanca whites and warm, ripe Garnatxa reds.', 'src': [t5ib3.TA_BOE]},
    'style': {'text': 'Inland southern Catalan appellation renowned as a leading centre for Garnatxa Blanca whites, alongside Garnatxa-led reds, rosés and traditional brisat (skin-contact) and sweet styles.', 'src': [t5ib3.TA_BOE]},
    'grapes': {'text': 'Garnatxa Blanca leads the whites; Garnatxa Negra, Garnatxa Peluda and Carinyena (Samsó) lead the reds.', 'src': [t5ib3.TA_BOE]},
    'levels': {'text': 'One Catalan Denominación de Origen (regulation approved 1982), with strict varietal Garnatxa Blanca distinctions.', 'src': [t5ib3.TA_BOE]},
    'area': {'text': 'High inland plateau and hills in south-western Tarragona province (Catalonia), west of the Ebro river.', 'src': [t5ib3.TA_BOE]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Terra Alta'), 'age': NO_AGE9('Terra Alta'),
    'food': NA('Not available: the checked official regulation pages give no specific dish pairings for Terra Alta.'), 'foods': [],
    'try': [{'id': 'es-priorat', 'why': 'Slate-slope Catalan DOCa neighbour to the north-east'}, {'id': 'es-montsant', 'why': 'Garnatxa and Carinyena DO ringing Priorat'}, {'id': 'es-tarragona', 'why': 'Neighbouring southern Catalan DO toward the coast'}],
    'producers': NO_TIERS8('Terra Alta'),
}
C['pt-tejo'] = {
    'checked': '2026-12-26', 'wine': 'Tejo (Vinho Regional Tejo & DO Tejo)', 'colour': 'White, red, rosé and sparkling', 'grape': 'Fernão Pires, Castelão, Touriga Nacional',
    'say': [{'text': 'Tejo', 'na': 'The checked pages give no pronunciation for this Portuguese river-valley name.', 'src': [t5ib3.TEJO_TER]}],
    'taste': {'text': 'Aromatic, approachable whites and fruit-forward to structured reds reflecting the contrast between fertile river flats, warm sandy plains and limestone hills.', 'src': [t5ib3.TEJO_TER]},
    'style': {'text': 'Central Portuguese river-valley region (formerly Ribatejo) producing dry whites, reds, rosés and sparkling wines across both Vinho Regional (IGP Tejo) and DOC DO Tejo.', 'src': [t5ib3.TEJO_TER, t5ib3.TEJO_DR]},
    'grapes': {'text': 'Native Portuguese Fernão Pires, Arinto, Castelão, Trincadeira and Touriga Nacional alongside international varieties permitted under IGP/DOC rules.', 'src': [t5ib3.TEJO_DR]},
    'levels': {'text': 'IGP Tejo (EU protection from 8 August 2009) and DOC DO Tejo (renamed from Ribatejo by Portaria n.º 140/2010 on 5 March 2010).', 'src': [t5ib3.TEJO_DR]},
    'area': {'text': 'Along the Tagus (Tejo) river north-east of Lisbon, divided by CVR Tejo into four distinct terroir zones: Bairro (limestone-clay hills), Campo (alluvial river plains), Charneca (warm sandy soils) and Serra.', 'src': [t5ib3.TEJO_TER]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Tejo'), 'age': NO_AGE9('Tejo'),
    'food': NA('Not available: the checked CVR Tejo terroir page gives no specific dish pairings.'), 'foods': [],
    'try': [{'id': 'pt-lisboa', 'why': 'Cooler Atlantic coastal neighbour to the west'}, {'id': 'pt-alentejo', 'why': 'Warmer southern plains neighbour'}, {'id': 'pt-setubal', 'why': 'Peninsula south of the Tagus famed for Moscatel and Castelão'}],
    'producers': NO_TIERS8('Tejo'),
}
C['pt-beira-interior'] = {
    'checked': '2026-12-26', 'wine': 'Beira Interior', 'colour': 'White, red, rosé and sparkling', 'grape': 'Síria, Fonte Cal, Rufete',
    'say': [{'text': 'Beira Interior', 'na': 'The checked pages give no pronunciation for this Portuguese mountain-region name.', 'src': [t5ib3.BI_DR]}],
    'taste': {'text': 'High-altitude, fresh aromatic whites and vibrant, spicy mountain reds shaped by steep diurnal temperature swings.', 'src': [t5ib3.BI_CVR, t5ib3.BI_DR]},
    'style': {'text': 'Continental high-elevation Portuguese DOC uniting three mountain sub-regions along the Spanish border, producing crisp whites and structured reds.', 'src': [t5ib3.BI_DR, t5ib3.BI_CVR]},
    'grapes': {'text': 'Local white Síria (Roupeiro), Fonte Cal and Arinto alongside red Rufete, Touriga Nacional, Tinta Roriz and Marufo.', 'src': [t5ib3.BI_CVR]},
    'levels': {'text': 'Beira Interior DOC (created 2 November 1999 by Decreto-Lei n.º 442/99), encompassing three registered sub-regions: Castelo Rodrigo, Cova da Beira and Pinhel.', 'src': [t5ib3.BI_DR]},
    'area': {'text': 'Mountainous eastern Portugal around the Serra da Estrela, Serra da Marofa and Serra da Gardunha, bordering Spain.', 'src': [t5ib3.BI_DR]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Beira Interior'), 'age': NO_AGE9('Beira Interior'),
    'food': NA('Not available: the checked CVRBI pages give no specific dish pairings for Beira Interior.'), 'foods': [],
    'try': [{'id': 'pt-dao', 'why': 'Granite-soil central Portuguese DOC immediately to the west'}, {'id': 'pt-douro', 'why': 'Steep schist river-valley DOC directly to the north'}, {'id': 'pt-bairrada', 'why': 'Atlantic-influenced central Portuguese DOC further west'}],
    'producers': NO_TIERS8('Beira Interior'),
}
C['pt-colares'] = {
    'checked': '2026-12-26', 'wine': 'Colares', 'colour': 'Red and white', 'grape': 'Ramisco, Malvasia de Colares',
    'say': [{'text': 'Colares', 'na': 'The checked pages give no pronunciation for this Portuguese coastal DOC name.', 'src': [t5ib3.COL_VL]}],
    'taste': {'text': 'Taut, saline, briskly acidic coastal reds from Ramisco with firm, long-lived tannins, and crisp, aromatic Malvasia whites.', 'src': [t5ib3.COL_VL]},
    'style': {'text': 'Tiny, historic Atlantic coastal DOC west of Sintra celebrated for ungrafted (pé franco) vines planted in deep sandy soils.', 'src': [t5ib3.COL_VL]},
    'grapes': {'text': 'Autochthonous Ramisco leads the reds and Malvasia leads the whites (with Castelão, Arinto and Fernão Pires also listed in the region).', 'src': [t5ib3.COL_VL]},
    'levels': {'text': 'One historic Denominação de Origem demarcated in 1908, distinguishing deep-sand (chão de areia) vineyards from harder soils.', 'src': [t5ib3.COL_VL]},
    'area': {'text': 'Coastal sand dunes (chão de areia) and clay subsoils at the foot of the Sintra hills facing the Atlantic Ocean, north-west of Lisbon.', 'src': [t5ib3.COL_VL]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Colares'), 'age': NO_AGE9('Colares'),
    'food': NA('Not available: the checked CVR Lisboa Colares page gives no specific dish pairings.'), 'foods': [],
    'try': [{'id': 'pt-lisboa', 'why': 'The broader Atlantic coastal wine region surrounding Colares'}, {'id': 'pt-bucelas', 'why': 'Historic Arinto white-wine DOC north of Lisbon'}, {'id': 'pt-carcavelos', 'why': 'Tiny historic fortified DOC on the nearby Lisbon coast'}],
    'producers': NO_TIERS8('Colares'),
}
C['pt-pico'] = {
    'checked': '2026-12-26', 'wine': 'Pico (Azores)', 'colour': 'White (dry and fortified generoso)', 'grape': 'Arinto dos Açores, Verdelho, Terrantez do Pico',
    'say': [{'text': 'Pico', 'na': 'The checked pages give no pronunciation for this Azores island appellation name.', 'src': [t5ib3.PICO_UN]}],
    'taste': {'text': 'High acidity, incisive freshness and unmistakable natural Atlantic salinity across both dry volcanic whites and historic fortified generosos.', 'src': [t5ib3.PICO_IVV]},
    'style': {'text': 'Mid-Atlantic volcanic island PDO (both dry table whites and traditional fortified Lajido/generoso styles) grown in black basalt stone enclosures.', 'src': [t5ib3.PICO_IVV, t5ib3.PICO_UN]},
    'grapes': {'text': 'Native island varieties Arinto dos Açores, Verdelho and Terrantez do Pico.', 'src': [t5ib3.PICO_IVV]},
    'levels': {'text': 'PDO Pico (EU protection recorded from 15 November 1996); its 987 ha coastal vineyard landscape was inscribed as a UNESCO World Heritage Site in 2004.', 'src': [t5ib3.PICO_UN]},
    'area': {'text': 'Northern and western rocky volcanic basalt coastline of Pico Island (Azores), where thousands of dry-stone rectangular walls (currais) shelter vines from ocean wind and salt spray.', 'src': [t5ib3.PICO_UN]},
    'temp': WHITE_TEMP, 'glass': WHITE_GLASS, 'decant': NO_DEC9('Pico'), 'age': NO_AGE9('Pico'),
    'food': NA('Not available: the checked IVV and UNESCO pages give no specific dish pairings for Pico.'), 'foods': [],
    'try': [{'id': 'pt-madeira', 'why': 'Portugal’s iconic volcanic Atlantic island fortified wine'}, {'id': 'pt-graciosa', 'why': 'Neighbouring Azores white-wine PDO'}, {'id': 'pt-biscoitos', 'why': 'Terceira Island basalt-walled Azores PDO'}],
    'producers': NO_TIERS8('Pico'),
}

# Polish pass P4: official or labelled general rows. Always last, so that a rebuild never brings an older row back.
import p4_gaps
p4_gaps.apply(C)

# Audit minor (ta-v10-198): mark the 7 mixed official+general prose temp rows with general: True
for _rid in ('cz-morava', 'es-conca-de-barbera', 'fr-anjou', 'fr-chinon', 'it-trentino', 'lu-moselle-luxembourgeoise', 'pt-lisboa'):
    if _rid in C and isinstance(C[_rid].get('temp'), dict) and not C[_rid]['temp'].get('na'):
        C[_rid]['temp']['general'] = True

# Audit P1: backfill Goes-with filter tags where food.text already names dishes matching FOOD_TAGS,
# and mark sponsored, editorial, or single-producer serving/food/style rows with general: True.
_BACKFILL_FOODS = {
    'ca-annapolis-valley': ['seafood', 'veg', 'cheese'],
    'es-cava': ['veg', 'seafood'],
    'es-conca-de-barbera': ['seafood', 'meat'],
    'es-getariako-txakolina': ['seafood'],
    'es-montsant': ['veg'],
    'es-rueda': ['seafood', 'cheese', 'poultry'],
    'es-valdeorras': ['seafood', 'cheese'],
    'ge-atenuri': ['seafood', 'veg'],
    'ge-kakheti-kakhuri': ['poultry', 'veg', 'cheese', 'pork', 'meat'],
    'hu-eger': ['meat', 'poultry'],
    'hu-tokaj': ['cheese', 'poultry', 'seafood', 'pork'],
    'hu-villany': ['meat', 'pasta'],
    'it-gavi': ['seafood', 'poultry', 'veg', 'pasta'],
    'it-montefalco': ['pasta', 'meat', 'cheese', 'seafood', 'poultry', 'pork'],
    'jp-hokkaido': ['cheese'],
    'jp-nagano-wine': ['poultry', 'pasta', 'seafood', 'meat'],
}
_ED_DOMAINS = ('decanter.com', 'winefolly.com', 'matchingfoodandwine.com', 'worldoffinewine.com', 'wineanorak.com', 'jancisrobinson.com')
for _rid, _tags in _BACKFILL_FOODS.items():
    if _rid in C and not C[_rid].get('foods'):
        C[_rid]['foods'] = list(_tags)
for _rid, _c in C.items():
    for _fld in ('temp', 'glass', 'decant', 'age', 'food', 'taste', 'style', 'grapes', 'area'):
        _v = _c.get(_fld)
        if not isinstance(_v, dict) or _v.get('na') or not _v.get('text'):
            continue
        _srcs = _v.get('src') or []
        if not _srcs:
            continue
        _has_sponsored = any('/sponsored/' in (s.get('url') or '').lower() or 'with texas hill country' in (s.get('publisher') or '').lower() for s in _srcs)
        _has_editorial = any(any(d in (s.get('url') or '').lower() for d in _ED_DOMAINS) for s in _srcs)
        _all_producer = all(re.search(r'\(producer\b|producer\)', s.get('publisher') or '', re.I) for s in _srcs)
        if _has_sponsored:
            for _s in _srcs:
                if '/sponsored/' in (_s.get('url') or '').lower() and 'sponsored' not in (_s.get('title') or '').lower():
                    _s['title'] = f"{_s['title']} (sponsored feature)"
            _v['general'] = True
        elif _fld in ('temp', 'glass', 'decant', 'age', 'food') and (_has_editorial or _all_producer):
            _v['general'] = True


# Tier 5, third list, group 11 (26 Dec 2026): United States
import t5_usa3 as t5u3

C['us-anderson-valley'] = {
    'checked': '2026-12-26', 'wine': 'Anderson Valley Pinot Noir and sparkling wine', 'colour': 'Red, white and sparkling', 'grape': 'Pinot Noir, Chardonnay, Gewürztraminer',
    'say': NW_NOSAY('Anderson Valley', t5u3.AV_HOME),
    'taste': NA('Not available: the Anderson Valley Winegrowers Association pages checked describe the cool coastal climate and wine styles, but give no grape-by-grape flavour notes.'),
    'style': {'text': 'Cool-climate Pinot Noir, Chardonnay and sparkling wines, alongside aromatic Alsace-style whites including Gewürztraminer, Riesling, Pinot Gris and Pinot Blanc.', 'src': [t5u3.AV_HOME, t5u3.AV_ALS]},
    'grapes': {'text': 'Pinot Noir and Chardonnay lead plantings, alongside aromatic white grapes such as Gewürztraminer, Riesling, Pinot Gris and Pinot Blanc. An AVA sets no legal grape list.', 'src': [t5u3.AV_HOME, t5u3.AV_ALS, AVA9]},
    'levels': {'text': 'One official wine area (AVA) inside Mendocino County and the North Coast AVA. An AVA says where the grapes grew, not how good the wine is.', 'src': [t5u3.AV_HOME, AVA9]},
    'area': {'text': 'A 15-mile (24 km) valley along Highway 128 in western Mendocino County, close to the Pacific. Dense marine fog and coastal winds keep the average annual temperature around 53 °F (12 °C), with 50 °F (28 °C) day-to-night swings.', 'src': [t5u3.AV_HOME, t5u3.AV_ALS]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Anderson Valley wines'), 'age': NO_AGE9('Anderson Valley'),
    'food': NA('Not available: the Anderson Valley Winegrowers Association pages checked name no specific food pairings.'),
    'try': [{'id': 'us-mendocino', 'why': 'The wider county AVA to the east'}, {'id': 'us-sonoma-coast', 'why': 'Cool-climate Pacific Pinot Noir and Chardonnay just south'}, {'id': 'us-russian-river-valley', 'why': 'Fog-cooled Pinot Noir, Chardonnay and sparkling wine in Sonoma'}],
    'producers': NO_TIERS8('Anderson Valley'),
}
C['us-calistoga'] = {
    'checked': '2026-12-26', 'wine': 'Calistoga Cabernet Sauvignon and Zinfandel', 'colour': 'Mostly red; also white', 'grape': 'Cabernet Sauvignon, Zinfandel, Sauvignon Blanc',
    'say': NW_NOSAY('Calistoga', t5u3.CAL_N),
    'taste': NA('Not available: the Napa Valley Vintners appellation page describes the volcanic soils and temperature swings, but names no typical flavours.'),
    'style': {'text': 'Rich, warm-climate reds led by Cabernet Sauvignon and Zinfandel, kept in balance by cool Pacific night air coming through the Chalk Hill Gap.', 'src': [t5u3.CAL_N]},
    'grapes': {'text': 'Principal grapes are Cabernet Sauvignon, Zinfandel, Sauvignon Blanc, Merlot, Petite Sirah and Cabernet Franc. An AVA sets no legal grape list.', 'src': [t5u3.CAL_N, AVA9]},
    'levels': {'text': 'One official wine area (AVA) at the northern tip of the Napa Valley AVA. An AVA says where the grapes grew, not how good the wine is.', 'src': [t5u3.CAL_N, AVA9]},
    'area': {'text': 'The northernmost and hottest valley-floor AVA in Napa Valley, at 300 to 1,200 feet (92 to 370 m), on almost entirely volcanic soils. Summer highs exceed 100 °F (38 °C) before dropping into the low 40s °F (about 6 °C) at night; annual rainfall reaches up to 60 inches (1,520 mm).', 'src': [t5u3.CAL_N]},
    'temp': RED_TEMP, 'glass': RED_GLASS, 'decant': NO_DEC9('Calistoga wines'), 'age': NO_AGE9('Calistoga'),
    'food': NA('Not available: the Napa Valley Vintners appellation page checked names no specific dishes for Calistoga.'),
    'try': [{'id': 'us-st-helena', 'why': 'The neighbouring valley-floor AVA immediately south'}, {'id': 'us-diamond-mountain-district', 'why': 'Volcanic hillside Cabernet Sauvignon right beside Calistoga'}, {'id': 'us-napa-valley', 'why': 'The wider valley around it'}],
    'producers': NO_TIERS8('Calistoga'),
}
C['us-spring-mountain-district'] = {
    'checked': '2026-12-26', 'wine': 'Spring Mountain District Cabernet Sauvignon', 'colour': 'Mostly red', 'grape': 'Cabernet Sauvignon, Cabernet Franc',
    'say': NW_NOSAY('Spring Mountain District', t5u3.SMD_N),
    'taste': {'text': 'Rich mountain fruit supported by bold, structured tannins.', 'src': [t5u3.SMD_N]},
    'style': {'text': 'Structured mountain reds from cool, wet hillside vineyards on the Mayacamas range.', 'src': [t5u3.SMD_N]},
    'grapes': {'text': 'Cabernet Sauvignon and Cabernet Franc lead the district’s hillside plantings. An AVA sets no legal grape list.', 'src': [t5u3.SMD_N, AVA9]},
    'levels': {'text': 'One official mountain wine area (AVA) inside the Napa Valley AVA. An AVA says where the grapes grew, not how good the wine is.', 'src': [t5u3.SMD_N, AVA9]},
    'area': {'text': 'Eastern slopes of the Mayacamas Mountains west of St. Helena, named for its natural springs. Pacific exposure makes it Napa’s coolest and wettest AVA, with cooler days and warmer nights than the valley floor, on well-drained weathered sandstone and shale soils with volcanic pockets.', 'src': [t5u3.SMD_N]},
    'temp': RED_TEMP, 'glass': RED_GLASS, 'decant': NO_DEC9('Spring Mountain District wines'), 'age': NO_AGE9('Spring Mountain District'),
    'food': NA('Not available: the Napa Valley Vintners appellation page checked names no specific dishes for Spring Mountain District.'),
    'try': [{'id': 'us-howell-mountain', 'why': 'Mountain Cabernet Sauvignon across the valley on the eastern ridge'}, {'id': 'us-diamond-mountain-district', 'why': 'The neighbouring Mayacamas hillside AVA to the north'}, {'id': 'us-st-helena', 'why': 'The valley-floor AVA directly below'}],
    'producers': NO_TIERS8('Spring Mountain District'),
}
C['us-santa-ynez-valley'] = {
    'checked': '2026-12-26', 'wine': 'Santa Ynez Valley Pinot Noir, Syrah and Sauvignon Blanc', 'colour': 'Red and white', 'grape': 'Pinot Noir, Chardonnay, Sauvignon Blanc',
    'say': NW_NOSAY('Santa Ynez Valley', t5u3.SB_AVAS),
    'taste': NA('Not available: the Santa Barbara County Vintners AVA pages checked describe the west-to-east climate shift and grape varieties, but give no typical flavour notes.'),
    'style': {'text': 'Two distinct worlds in one valley: crisp cool-climate Pinot Noir and Chardonnay near the Pacific in the west, shifting inland to warmer-climate Sauvignon Blanc, Rhône and Bordeaux reds.', 'src': [t5u3.SB_AVAS, t5u3.SB_SRH, t5u3.SB_LOD]},
    'grapes': {'text': 'Pinot Noir and Chardonnay dominate the cool western end (Sta. Rita Hills), while Sauvignon Blanc, Cabernet Franc, Cabernet Sauvignon and Rhône varieties lead further east. An AVA sets no legal grape list.', 'src': [t5u3.SB_SRH, t5u3.SB_LOD, AVA9]},
    'levels': {'text': 'An overarching official wine area (AVA) containing four nested sub-AVAs from west to east: Sta. Rita Hills, Ballard Canyon, Los Olivos District and Happy Canyon of Santa Barbara. An AVA says where the grapes grew, not how good the wine is.', 'src': [t5u3.SB_AVAS, AVA9]},
    'area': {'text': 'An east-west valley in Santa Barbara County inside the Central Coast AVA. Pacific fog cools the western end, while inland terraces and hills warm steadily toward the east.', 'src': [t5u3.SB_AVAS, t5u3.SB_SRH, t5u3.SB_LOD]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Santa Ynez Valley wines'), 'age': NO_AGE9('Santa Ynez Valley'),
    'food': NA('Not available: the Santa Barbara County Vintners AVA pages checked name no specific food pairings.'),
    'try': [{'id': 'us-sta-rita-hills', 'why': 'The cool, foggy western sub-AVA for Pinot Noir and Chardonnay'}, {'id': 'us-ballard-canyon', 'why': 'A nested sub-AVA known for warmer-climate Rhône reds'}, {'id': 'us-santa-maria-valley', 'why': 'The neighbouring cool-climate valley to the north'}],
    'producers': NO_TIERS8('Santa Ynez Valley'),
}
C['us-lodi'] = {
    'checked': '2026-12-26', 'wine': 'Lodi Zinfandel and Cabernet Sauvignon', 'colour': 'Mostly red; also white', 'grape': 'Zinfandel, Cabernet Sauvignon, Chardonnay',
    'say': NW_NOSAY('Lodi', t5u3.LODI_T),
    'taste': {'text': 'Gentle, flowery reds on the fine sandy loams around the Mokelumne River; deeper colour and firmer tannin on the gravelly red clay loams of the eastern hills.', 'src': [t5u3.LODI_T]},
    'style': {'text': 'Warm Mediterranean wines moderated by cooling breezes from the Sacramento–San Joaquin River Delta, spanning old-vine Zinfandel, Cabernet Sauvignon and more than 130 other varieties.', 'src': [t5u3.LODI_T, t5u3.LODI_H]},
    'grapes': {'text': 'Over 130 grape varieties grow commercially across Lodi, led by Zinfandel, Cabernet Sauvignon, Merlot and Chardonnay alongside Iberian, Italian and Rhône grapes. An AVA sets no legal grape list.', 'src': [t5u3.LODI_H, t5u3.LODI_T, AVA9]},
    'levels': {'text': 'One large official wine area (AVA) containing seven nested sub-AVAs approved in 2006: Alta Mesa, Borden Ranch, Clements Hills, Cosumnes River, Jahant, Mokelumne River and Sloughhouse. An AVA says where the grapes grew, not how good the wine is.', 'src': [t5u3.LODI_H, AVA9]},
    'area': {'text': 'California’s most widely planted AVA (105,000 acres / 42,492 ha in 2018), directly east of the River Delta. Soils range from deep, fine Tokay sandy loam on the flat valley floor to gravelly red volcanic Redding clay loam on the eastern hills.', 'src': [t5u3.LODI_H, t5u3.LODI_T]},
    'temp': RED_TEMP, 'glass': RED_GLASS, 'decant': NO_DEC9('Lodi wines'), 'age': NO_AGE9('Lodi'),
    'food': NA('Not available: the Capstone California study guides checked name no specific food pairings for Lodi.'),
    'try': [{'id': 'us-sierra-foothills', 'why': 'Higher-elevation Zinfandel immediately to the east'}, {'id': 'us-clarksburg', 'why': 'Another Delta-cooled AVA just north-west of Lodi'}, {'id': 'us-dry-creek-valley', 'why': 'Sonoma’s classic old-vine Zinfandel valley'}],
    'producers': NO_TIERS8('Lodi'),
}
C['us-eola-amity-hills'] = {
    'checked': '2026-12-26', 'wine': 'Eola-Amity Hills Pinot Noir', 'colour': 'Mostly red; also white', 'grape': 'Pinot Noir, Chardonnay, Pinot Gris',
    'say': NW_NOSAY('Eola-Amity Hills', t5u3.EAH_W),
    'taste': NA('Not available: the Willamette Valley Wineries Association overview checked highlights firm natural acidity from afternoon winds, but gives no specific flavour list.'),
    'style': {'text': 'Cool-climate Pinot Noir and Chardonnay shaped by brisk late-afternoon Pacific winds that preserve crisp natural acidity.', 'src': [t5u3.EAH_W]},
    'grapes': {'text': 'Pinot Noir accounts for 79.8% of plantings, followed by Chardonnay (8.3%) and Pinot Gris (3.3%). An AVA sets no legal grape list.', 'src': [t5u3.EAH_W, AVA9]},
    'levels': {'text': 'One official wine area (AVA) inside the Willamette Valley AVA. An AVA says where the grapes grew, not how good the wine is.', 'src': [t5u3.EAH_W, AVA9]},
    'area': {'text': 'Spanning 39,045 total acres (15,801 ha) across Polk and Yamhill Counties, with 3,059 acres (1,238 ha) planted across 125 vineyards and 33 wineries. Cool Pacific air funnels through the Van Duzer Corridor directly onto these hills each afternoon.', 'src': [t5u3.EAH_W]},
    'temp': RED_TEMP, 'glass': RED_GLASS, 'decant': NO_DEC9('Eola-Amity Hills wines'), 'age': NO_AGE9('Eola-Amity Hills'),
    'food': GEN25('For Willamette Valley Pinot Noir in general: salmon, mushrooms, roast chicken or duck, pork with cherries or figs, and cheese such as Gruyère or Comté.', WV_FOOD), 'foods': ['poultry', 'pork', 'seafood', 'veg', 'cheese'],
    'try': [{'id': 'us-willamette-valley', 'why': 'The wider valley around it'}, {'id': 'us-dundee-hills', 'why': 'More sheltered volcanic-soil Pinot Noir to the north'}, {'id': 'us-ribbon-ridge', 'why': 'A tiny marine-sedimentary ridge inside the valley'}],
    'producers': NO_TIERS8('Eola-Amity Hills'),
}
C['us-ribbon-ridge'] = {
    'checked': '2026-12-26', 'wine': 'Ribbon Ridge Pinot Noir', 'colour': 'Mostly red', 'grape': 'Pinot Noir, Chardonnay, Gamay Noir',
    'say': NW_NOSAY('Ribbon Ridge', t5u3.RR_W),
    'taste': NA('Not available: the Willamette Valley Wineries Association overview checked describes the soils, shelter and dry-farming, but gives no specific flavour notes.'),
    'style': {'text': 'Dry-farmed Pinot Noir from a small, sheltered ridge of uniform marine-sedimentary soils inside the Chehalem Mountains.', 'src': [t5u3.RR_W]},
    'grapes': {'text': 'Pinot Noir leads with 68.3% of plantings, ahead of Chardonnay (1.1%) and Gamay Noir (0.7%). An AVA sets no legal grape list.', 'src': [t5u3.RR_W, AVA9]},
    'levels': {'text': 'A small official wine area (AVA) nested inside the Chehalem Mountains AVA, itself inside the Willamette Valley AVA. An AVA says where the grapes grew, not how good the wine is.', 'src': [t5u3.RR_W, AVA9]},
    'area': {'text': 'One of the Willamette Valley’s smallest AVAs at 3,500 total acres (1,416 ha), with 650 planted acres (263 ha), 34 vineyards and 10 wineries. Uniform ocean-sedimentary soils and sparse aquifers mean most vineyards are dry-farmed.', 'src': [t5u3.RR_W]},
    'temp': RED_TEMP, 'glass': RED_GLASS, 'decant': NO_DEC9('Ribbon Ridge wines'), 'age': NO_AGE9('Ribbon Ridge'),
    'food': GEN25('For Willamette Valley Pinot Noir in general: salmon, mushrooms, roast chicken or duck, pork with cherries or figs, and cheese such as Gruyère or Comté.', WV_FOOD), 'foods': ['poultry', 'pork', 'seafood', 'veg', 'cheese'],
    'try': [{'id': 'us-chehalem-mountains', 'why': 'The surrounding mountain AVA'}, {'id': 'us-dundee-hills', 'why': 'Nearby volcanic Jory-soil Pinot Noir'}, {'id': 'us-eola-amity-hills', 'why': 'Wind-cooled Pinot Noir further south in the valley'}],
    'producers': NO_TIERS8('Ribbon Ridge'),
}
C['us-yakima-valley'] = {
    'checked': '2026-12-26', 'wine': 'Yakima Valley Chardonnay, Riesling and Cabernet Sauvignon', 'colour': 'Red and white', 'grape': 'Chardonnay, Riesling, Cabernet Sauvignon',
    'say': NW_NOSAY('Yakima Valley', t5u3.WA_360),
    'taste': NA('Not available: the Washington State Wine Commission pages checked describe Yakima Valley’s breadth of varieties and soils, but give no flavour notes specific to this AVA.'),
    'style': {'text': 'One of Washington’s most diverse wine regions, producing crisp Riesling and Chardonnay alongside Merlot, Cabernet Sauvignon and Syrah.', 'src': [t5u3.WA_101, t5u3.WA_360]},
    'grapes': {'text': 'Top varieties are Chardonnay, Riesling, Merlot, Cabernet Sauvignon and Syrah. An AVA sets no legal grape list.', 'src': [t5u3.WA_101, t5u3.WA_360, AVA9]},
    'levels': {'text': 'Washington’s first federally approved AVA (1983), inside the Columbia Valley AVA, and containing smaller sub-AVAs such as Red Mountain. An AVA says where the grapes grew, not how good the wine is.', 'src': [t5u3.WA_360, t5u3.WA_IMP, AVA9]},
    'area': {'text': 'In south-central Washington, covering 708,710 total acres (286,804 ha) with 18,924 vineyard acres (7,658 ha)—roughly a third of the state’s planted vines. Rainfall averages 8 inches (200 mm) a year over deep silt-loam, gravel and basalt bedrock.', 'src': [t5u3.WA_360, t5u3.WA_101]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Yakima Valley wines'), 'age': NO_AGE9('Yakima Valley'),
    'food': GEN25('For Washington Cabernet Sauvignon in general: a well-marbled ribeye steak, because the fat softens the tannin.', WA_CHEAT), 'foods': ['meat'],
    'try': [{'id': 'us-red-mountain', 'why': 'A warm, small red-wine AVA nested inside Yakima Valley'}, {'id': 'us-columbia-valley', 'why': 'The vast surrounding AVA'}, {'id': 'us-horse-heaven-hills', 'why': 'A warm, windy neighbour along the Columbia River'}],
    'producers': NO_TIERS8('Yakima Valley'),
}
C['us-horse-heaven-hills'] = {
    'checked': '2026-12-26', 'wine': 'Horse Heaven Hills Cabernet Sauvignon and Merlot', 'colour': 'Mostly red; also white', 'grape': 'Cabernet Sauvignon, Merlot, Chardonnay',
    'say': NW_NOSAY('Horse Heaven Hills', t5u3.WA_360),
    'taste': NA('Not available: the Washington State Wine Commission pages checked describe the warm, windy slopes and top grapes, but give no flavour notes specific to this AVA.'),
    'style': {'text': 'Warm-climate reds led by Cabernet Sauvignon and Merlot from sunny, wind-swept south-facing slopes, alongside Chardonnay and Syrah.', 'src': [t5u3.WA_360, t5u3.WA_101, t5u3.WA_IMP]},
    'grapes': {'text': 'Cabernet Sauvignon, Merlot and Chardonnay lead plantings, with Syrah also important. An AVA sets no legal grape list.', 'src': [t5u3.WA_360, t5u3.WA_IMW, AVA9]},
    'levels': {'text': 'One official wine area (AVA) inside the Columbia Valley AVA. An AVA says where the grapes grew, not how good the wine is.', 'src': [t5u3.WA_360, AVA9]},
    'area': {'text': 'In south-central Washington along the north bank of the Columbia River, holding more than a quarter of Washington’s planted vines. Warm, dry (averaging 8 inches / 200 mm of rain) and consistently windy, with steep south-facing slopes of deep silt-loam over basalt and gravel.', 'src': [t5u3.WA_360, t5u3.WA_101, t5u3.WA_IMP]},
    'temp': RED_TEMP, 'glass': RED_GLASS, 'decant': NO_DEC9('Horse Heaven Hills wines'), 'age': NO_AGE9('Horse Heaven Hills'),
    'food': GEN25('For Washington Cabernet Sauvignon in general: a well-marbled ribeye steak, because the fat softens the tannin.', WA_CHEAT), 'foods': ['meat'],
    'try': [{'id': 'us-yakima-valley', 'why': 'Washington’s oldest AVA immediately to the north'}, {'id': 'us-walla-walla-valley', 'why': 'Another major Washington red-wine AVA to the east'}, {'id': 'us-columbia-valley', 'why': 'The large surrounding appellation'}],
    'producers': NO_TIERS8('Horse Heaven Hills'),
}


# Tier 5, third list, group 12 (26 Dec 2026): Australia and New Zealand
import t5_oceania3 as t5o3

C['au-canberra-district'] = {
    'checked': '2026-12-26', 'wine': 'Canberra District Riesling and Shiraz', 'colour': 'White and red', 'grape': 'Riesling, Shiraz',
    'say': NW_NOSAY('Canberra District', t5o3.CAN_W),
    'taste': {'text': 'Riesling: refreshing, citrusy and dry (with off-dry styles returning). Shiraz: elegant and full-flavoured with cool-climate spice.', 'src': [t5o3.CAN_W, t5o3.AU_DISC]},
    'style': {'text': 'Cool-climate Riesling and spicy, elegant Shiraz shaped by high elevation and sharp day-to-night temperature swings.', 'src': [t5o3.CAN_W, t5o3.AU_DISC]},
    'grapes': {'text': 'Riesling is the star white and Shiraz the flagship red, alongside emerging alternative varieties. A Geographical Indication sets no legal grape list.', 'src': [t5o3.CAN_W, GIR10]},
    'levels': {'text': 'One registered wine region (GI) inside the Southern New South Wales zone, spanning the ACT and NSW. The name says where the grapes grew, not how good the wine is.', 'src': [t5o3.CAN_W, GIR10]},
    'area': {'text': 'Hilly, elevated country around Australia’s capital (mainly 500 to 800 m, 329 ha planted) with a continental climate of cold winters, warm dry summer days and cool nights.', 'src': [t5o3.CAN_W, t5o3.AU_DISC]},
    'temp': AU_TEMP, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Canberra District wines'),
    'age': {'text': 'Many Canberra District Rieslings can age for 10 years or more, and Shiraz ages for many years (no upper year range given).', 'src': [t5o3.CAN_W]},
    'food': GEN25('For Australian wine in general: Riesling with grilled prawns or a seafood platter; Shiraz with barbecued red meat or a casserole.', AU_FISH, AU_FOOD), 'foods': ['seafood', 'meat'],
    'try': [{'id': 'au-clare-valley', 'why': 'Classic dry Australian Riesling from South Australia'}, {'id': 'au-heathcote', 'why': 'Richer Victorian Shiraz'}, {'id': 'au-orange', 'why': 'Another high-altitude cool-climate region in New South Wales'}],
    'producers': NO_TIERS8('Canberra District'),
}
C['au-beechworth'] = {
    'checked': '2026-12-26', 'wine': 'Beechworth Chardonnay, Shiraz and Pinot Noir', 'colour': 'Red and white', 'grape': 'Chardonnay, Shiraz, Pinot Noir',
    'say': NW_NOSAY('Beechworth', t5o3.BEE_W),
    'taste': {'text': 'Chardonnay: bold and complex. Pinot Noir: elegant and silky with classic cherry flavours. Shiraz: deep dark red with intense red-berry flavours.', 'src': [t5o3.BEE_W]},
    'style': {'text': 'Concentrated, small-production cool-climate wines from hillside granite and sandstone vineyards in the Victorian Alps foothills.', 'src': [t5o3.BEE_W]},
    'grapes': {'text': 'In the 2022 harvest: Chardonnay led with 24% of tonnes, followed by Shiraz (18%), Pinot Gris/Grigio (15%), Pinot Noir (12%) and Cabernet Sauvignon (8%).', 'src': [t5o3.BEE_S]},
    'levels': {'text': 'One registered wine region (GI) inside the North East Victoria zone. The name says where the grapes grew, not how good the wine is.', 'src': [t5o3.BEE_W, GIR10]},
    'area': {'text': 'A small hillside region (134 ha of vines, 204 to 1,045 m) around the historic gold-mining town of Beechworth, about three hours north-east of Melbourne, on old sandstone, gravel and granite over clay.', 'src': [t5o3.BEE_W, t5o3.BEE_S]},
    'temp': AU_TEMP, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Beechworth wines'),
    'age': {'text': 'Most Beechworth Shiraz is ready to enjoy immediately but can also age for many years (no exact year range given).', 'src': [t5o3.BEE_W]},
    'food': GEN25('For Australian Shiraz in general: cold cuts, grilled or roast lamb, beef and game, stews, and firm, aged cheese.', AU_SHZ), 'foods': ['meat', 'pork', 'cheese'],
    'try': [{'id': 'au-king-valley', 'why': 'Neighbouring Alpine-foothill region famed for Italian varieties'}, {'id': 'au-rutherglen', 'why': 'Historic fortified-wine neighbour in North East Victoria'}, {'id': 'au-yarra-valley', 'why': 'Cool-climate Victorian Chardonnay and Pinot Noir'}],
    'producers': NO_TIERS8('Beechworth'),
}
C['au-king-valley'] = {
    'checked': '2026-12-26', 'wine': 'King Valley Prosecco, Pinot Grigio and Sangiovese', 'colour': 'Sparkling, white and red', 'grape': 'Prosecco, Pinot Gris, Sangiovese',
    'say': NW_NOSAY('King Valley', t5o3.KV_W),
    'taste': {'text': 'Prosecco: fresh and lively sparkling wine. Pinot Grigio/Gris: vibrant and refreshing to fuller-flavoured. Sangiovese: elegant Italian-style red.', 'src': [t5o3.KV_W]},
    'style': {'text': 'Australia’s pioneer region for Prosecco and Italian varieties, spanning crisp sparkling wines, vibrant whites and savoury Mediterranean reds.', 'src': [t5o3.KV_W]},
    'grapes': {'text': 'In the 2020 harvest: Prosecco (Glera) led with 45% of tonnes, followed by Pinot Gris/Grigio (21%), Sauvignon Blanc (9%), Chardonnay (7%) and Pinot Noir (5%), alongside Sangiovese.', 'src': [t5o3.KV_S, t5o3.KV_W]},
    'levels': {'text': 'One registered wine region (GI) inside the North East Victoria zone. The name says where the grapes grew, not how good the wine is.', 'src': [t5o3.AU_GI, GIR10]},
    'area': {'text': 'Following the King River at the foothills of the Alpine National Park in North East Victoria (1,535 ha planted), with warm summer days and cool evening breezes descending from the high country.', 'src': [t5o3.KV_W, t5o3.KV_S]},
    'temp': AU_TEMP, 'glass': MIX_GLASS9, 'decant': NO_DEC9('King Valley wines'), 'age': NO_AGE9('King Valley'),
    'food': {'text': 'King Valley Prosecco with antipasto and seafood; Sangiovese with tomato-based pastas.', 'src': [t5o3.KV_W]}, 'foods': ['seafood', 'pasta'],
    'try': [{'id': 'au-beechworth', 'why': 'Neighbouring high-country region for Chardonnay and Shiraz'}, {'id': 'au-alpine-valleys', 'why': 'Adjacent Victorian Alpine region'}, {'id': 'it-conegliano-valdobbiadene-prosecco', 'why': 'The Italian home of Prosecco'}],
    'producers': NO_TIERS8('King Valley'),
}
C['au-geelong'] = {
    'checked': '2026-12-26', 'wine': 'Geelong Pinot Noir, Chardonnay and Shiraz', 'colour': 'Red and white; also sparkling', 'grape': 'Pinot Noir, Shiraz, Chardonnay',
    'say': NW_NOSAY('Geelong', t5o3.GEE_W),
    'taste': {'text': 'Pinot Noir: elegant with strawberry and plum flavours. Chardonnay: from fresh and elegant to rich and complex. Shiraz: deeply coloured with dark cherry flavours.', 'src': [t5o3.GEE_W]},
    'style': {'text': 'Cool-climate coastal and volcanic-plain wines led by Pinot Noir, Chardonnay (still and sparkling) and deeply coloured Shiraz.', 'src': [t5o3.GEE_W]},
    'grapes': {'text': 'In the 2020 harvest: Pinot Noir led with 35% of tonnes, followed by Shiraz (26%), Chardonnay (18%), Pinot Gris/Grigio (11%) and Sauvignon Blanc (7%).', 'src': [t5o3.GEE_S]},
    'levels': {'text': 'One registered wine region (GI) inside Victoria’s Port Phillip zone. The name says where the grapes grew, not how good the wine is.', 'src': [GIR10]},
    'area': {'text': 'Just over an hour south-west of Melbourne near the Great Ocean Road (466 ha of vines, 0 to 396 m), with dry, cool maritime-to-Mediterranean weather, bay breezes, and sandy loam and basalt soils.', 'src': [t5o3.GEE_W, t5o3.GEE_S]},
    'temp': AU_TEMP, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Geelong wines'),
    'age': {'text': 'Geelong Shiraz has good ageing potential, says Wine Australia (no exact year range given).', 'src': [t5o3.GEE_W]},
    'food': GEN25('For Australian wine in general: Chardonnay with seafood or poultry; Pinot Noir and Shiraz with roast or barbecued red meat.', AU_FISH, AU_FOOD), 'foods': ['seafood', 'poultry', 'meat'],
    'try': [{'id': 'au-mornington-peninsula', 'why': 'Maritime Pinot Noir and Chardonnay across Port Phillip Bay'}, {'id': 'au-yarra-valley', 'why': 'Inland cool-climate Pinot Noir and Chardonnay east of Melbourne'}, {'id': 'au-tasmania', 'why': 'Cool island Pinot Noir, Chardonnay and sparkling wine'}],
    'producers': NO_TIERS8('Geelong'),
}
C['au-orange'] = {
    'checked': '2026-12-26', 'wine': 'Orange Shiraz, Chardonnay and Sauvignon Blanc', 'colour': 'Red and white', 'grape': 'Shiraz, Chardonnay, Sauvignon Blanc',
    'say': NW_NOSAY('Orange', t5o3.ORA_W),
    'taste': {'text': 'Shiraz: vibrant colour with cherry, plum and chocolate. Cabernet Sauvignon: intense cherry and blackberry. Sauvignon Blanc: aromatic with strong tropical fruit. Chardonnay: crisp and elegant to full-flavoured.', 'src': [t5o3.ORA_W]},
    'style': {'text': 'High-altitude cool-climate wines grown on the slopes of extinct volcano Mount Canobolas, balancing ripe fruit with crisp continental freshness.', 'src': [t5o3.ORA_W]},
    'grapes': {'text': 'In the 2022 harvest: Shiraz led with 21% of tonnes, followed by Chardonnay (18%), Sauvignon Blanc (13%), Cabernet Sauvignon (10%) and Merlot (9%).', 'src': [t5o3.ORA_S]},
    'levels': {'text': 'One registered wine region (GI) inside New South Wales’s Central Ranges zone. The name says where the grapes grew, not how good the wine is.', 'src': [t5o3.AU_GI, GIR10]},
    'area': {'text': 'Centred on the city of Orange three-and-a-half hours west of Sydney (1,075 ha planted, mostly 600 to 900 m elevation), with warm summer days, cool nights and dry autumn ripening.', 'src': [t5o3.ORA_W, t5o3.ORA_S]},
    'temp': AU_TEMP, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Orange wines'),
    'age': {'text': 'Orange Cabernet Sauvignon can age for many years, says Wine Australia (no exact year range given).', 'src': [t5o3.ORA_W]},
    'food': GEN25('For Australian wine in general: crisp whites with seafood; Shiraz and Cabernet Sauvignon with barbecued red meat or a casserole.', AU_FISH, AU_FOOD), 'foods': ['seafood', 'meat'],
    'try': [{'id': 'au-mudgee', 'why': 'Warmer neighbouring region in the Central Ranges zone'}, {'id': 'au-canberra-district', 'why': 'High-elevation cool-climate Shiraz and Riesling further south'}, {'id': 'au-adelaide-hills', 'why': 'Cool-climate Australian Sauvignon Blanc and Chardonnay'}],
    'producers': NO_TIERS8('Orange'),
}
C['au-frankland-river'] = {
    'checked': '2026-12-26', 'wine': 'Frankland River Riesling and Shiraz', 'colour': 'Red and white', 'grape': 'Shiraz, Riesling, Cabernet Sauvignon',
    'say': NW_NOSAY('Frankland River', t5o3.FR_GSW),
    'taste': NA('Not available: the Great Southern sub-region guide checked describes the cool-climate styles and soils, but gives no grape-by-grape flavour list for Frankland River alone.'),
    'style': {'text': 'Cool-climate Riesling, Shiraz, Cabernet Sauvignon and Chardonnay from inland ironstone-gravel slopes, alongside emerging varieties such as Tempranillo.', 'src': [t5o3.FR_GSW]},
    'grapes': {'text': 'Riesling, Shiraz, Cabernet Sauvignon and Chardonnay lead plantings, with growing interest in Tempranillo and Gewürztraminer. A Geographical Indication sets no legal grape list.', 'src': [t5o3.FR_GSW, GIR10]},
    'levels': {'text': 'One of five registered sub-regions (GIs) inside Western Australia’s Great Southern region. The name says where the grapes grew, not how good the wine is.', 'src': [t5o3.FR_GSW, GIR10]},
    'area': {'text': 'Inland and northerly within the Great Southern, with 1,600 ha under vine. Warm sunny days, cool nights and an inland sea breeze pair with ironstone gravels and sandy loams over clay derived from granite.', 'src': [t5o3.FR_GSW]},
    'temp': AU_TEMP, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Frankland River wines'), 'age': NO_AGE9('Frankland River'),
    'food': GEN25('For Australian wine in general: Riesling with grilled prawns or a seafood platter; Shiraz and Cabernet Sauvignon with barbecued red meat or a casserole.', AU_FISH, AU_FOOD), 'foods': ['seafood', 'meat'],
    'try': [{'id': 'au-great-southern', 'why': 'The wider Western Australian region around Frankland River'}, {'id': 'au-margaret-river', 'why': 'Coastal Cabernet Sauvignon and Chardonnay to the north-west'}, {'id': 'au-clare-valley', 'why': 'Benchmark dry Australian Riesling'}],
    'producers': NO_TIERS8('Frankland River'),
}
C['nz-canterbury'] = {
    'checked': '2026-12-26', 'wine': 'Canterbury Pinot Noir, Riesling and Chardonnay', 'colour': 'Red and white', 'grape': 'Pinot Noir, Riesling, Chardonnay',
    'say': NW_NOSAY('Canterbury', t5o3.NZ_NC),
    'taste': {'text': 'Pinot Noir: perfumed and pretty to dark and brooding with supple structure. Chardonnay: rich citrus fruit and poised acidity. Riesling: abundant bright fruit (dry to dessert). Pinot Gris: pear, stonefruit and spice.', 'src': [t5o3.NZ_NC]},
    'style': {'text': 'Cool, dry South Island wines with intense fruit and finesse across Pinot Noir, Riesling, Chardonnay, Sauvignon Blanc and Pinot Gris.', 'src': [t5o3.NZ_NC]},
    'grapes': {'text': 'Pinot Noir, Riesling, Chardonnay, Sauvignon Blanc and Pinot Gris are the main varieties. A New Zealand Geographical Indication sets no legal grape list.', 'src': [t5o3.NZ_NC, s3.IPNZ]},
    'levels': {'text': 'A registered New Zealand Geographical Indication encompassing the Canterbury Plains around Christchurch and North Canterbury (including Waipara Valley). The name says where the grapes grew, not how good the wine is.', 'src': [t5o3.NZ_NC, s3.IPNZ]},
    'area': {'text': 'On the east coast of the South Island where the Southern Alps meet the lowlands: shallow, stony alluvial soils on the Canterbury Plains and gravel-and-clay slopes in sheltered Waipara Valley, with a cool, dry, sunny growing season.', 'src': [t5o3.NZ_NC]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Canterbury wines'), 'age': NO_AGE9('Canterbury'),
    'food': GEN25('For New Zealand Chardonnay in general: young or unoaked styles with seafood; richer mature styles with chicken, veal or rabbit.', t5o3.NZ_WST), 'foods': ['seafood', 'poultry', 'meat'],
    'try': [{'id': 'nz-waipara-valley', 'why': 'The sheltered gravel-and-clay sub-region north of Christchurch'}, {'id': 'nz-central-otago', 'why': 'South Island Pinot Noir further south in the mountains'}, {'id': 'nz-marlborough', 'why': 'New Zealand’s largest wine region to the north'}],
    'producers': NO_TIERS8('Canterbury'),
}
C['nz-nelson'] = {
    'checked': '2026-12-26', 'wine': 'Nelson Sauvignon Blanc, Pinot Noir and Chardonnay', 'colour': 'White and red', 'grape': 'Sauvignon Blanc, Pinot Noir, Chardonnay',
    'say': NW_NOSAY('Nelson', t5o3.NZ_NEL),
    'taste': {'text': 'Sauvignon Blanc: crisp tropical fruit, fresh herbal notes and minerality. Pinot Noir: expressive and perfumed with fine, ripe tannins. Chardonnay: pure, intense tropical and stone fruit.', 'src': [t5o3.NZ_NEL, t5o3.NZ_CHD]},
    'style': {'text': 'Boutique, sun-drenched coastal wines split between structured, weighty Moutere Hills bottlings and lighter, flinty Waimea Plains styles.', 'src': [t5o3.NZ_NEL]},
    'grapes': {'text': 'Sauvignon Blanc (about 600 ha), Pinot Noir, Chardonnay (109 ha) and Pinot Gris lead plantings. A New Zealand Geographical Indication sets no legal grape list.', 'src': [t5o3.NZ_NEL, t5o3.NZ_WST, t5o3.NZ_CHD, s3.IPNZ]},
    'levels': {'text': 'One registered New Zealand Geographical Indication (IP 1006) on the northern tip of the South Island. The name says where the grapes grew, not how good the wine is.', 'src': [s3.IPNZ]},
    'area': {'text': 'A sunny, sheltered coastal region at the top of the South Island combining the clay-gravel Moutere Hills and the stony alluvial Waimea Plains.', 'src': [t5o3.NZ_NEL]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Nelson wines'),
    'age': {'text': 'Top Nelson Chardonnays have great longevity, says New Zealand Winegrowers (no exact year range given).', 'src': [t5o3.NZ_NEL]},
    'food': GEN25('For New Zealand white wines in general: Sauvignon Blanc with Thai food, grilled chicken, salmon or pasta; Chardonnay with seafood or savoury poultry.', t5o3.NZ_WST), 'foods': ['seafood', 'poultry', 'pasta'],
    'try': [{'id': 'nz-marlborough', 'why': 'The neighbouring Sauvignon Blanc powerhouse to the east'}, {'id': 'nz-canterbury', 'why': 'Cool, dry South Island Pinot Noir and Riesling'}, {'id': 'nz-wairarapa', 'why': 'Boutique Pinot Noir across Cook Strait on the North Island'}],
    'producers': NO_TIERS8('Nelson'),
}
C['nz-gisborne'] = {
    'checked': '2026-12-26', 'wine': 'Gisborne Chardonnay and Gewürztraminer', 'colour': 'Mostly white; also red', 'grape': 'Chardonnay, Pinot Gris, Gewürztraminer',
    'say': NW_NOSAY('Gisborne', t5o3.NZ_GIS),
    'taste': {'text': 'Chardonnay: freshly scented and rounded with ripe citrus and tropical fruit. Aromatics (including Gewürztraminer and Pinot Gris): rich and lush with melon and spice.', 'src': [t5o3.NZ_CHD, t5o3.NZ_GIS]},
    'style': {'text': 'Sunny, fruit-driven North Island whites led by generous, ripe Chardonnay and aromatic Gewürztraminer, from early-drinking to age-worthy styles.', 'src': [t5o3.NZ_GIS, t5o3.NZ_CHD]},
    'grapes': {'text': 'Chardonnay is the flagship variety (498 ha), alongside Gewürztraminer, Pinot Gris, Sauvignon Blanc and smaller plantings of reds such as Malbec in warm sites.', 'src': [t5o3.NZ_CHD, t5o3.NZ_GIS]},
    'levels': {'text': 'One registered New Zealand Geographical Indication (IP 1008) on the East Coast of the North Island. The name says where the grapes grew, not how good the wine is.', 'src': [s3.IPNZ]},
    'area': {'text': 'Recording some of New Zealand’s highest sunshine hours and earliest harvests, from the limestone-influenced “Golden Slope” escarpment for Chardonnay to warmer inland Patutahi’s sloping clay and silt soils.', 'src': [t5o3.NZ_GIS]},
    'temp': GEN25('General guide for New Zealand Chardonnay: 12–14 °C.', t5o3.NZ_WST), 'glass': WHITE_GLASS, 'decant': NO_DEC9('Gisborne wines'),
    'age': {'text': 'Early-drinking aromatic whites are a speciality, while the top, most intense wines have real longevity, says New Zealand Winegrowers (no exact year range given).', 'src': [t5o3.NZ_GIS]},
    'food': GEN25('For New Zealand Chardonnay in general: young or unoaked styles with seafood; richer mature styles with chicken, veal or rabbit.', t5o3.NZ_WST), 'foods': ['seafood', 'poultry', 'meat'],
    'try': [{'id': 'nz-hawke-s-bay', 'why': 'Sunny East Coast neighbour immediately to the south'}, {'id': 'nz-marlborough', 'why': 'Zestier, cooler South Island Chardonnay and Sauvignon Blanc'}, {'id': 'fr-pouilly-fuisse', 'why': 'Ripe, rounded Chardonnay from southern Burgundy'}],
    'producers': NO_TIERS8('Gisborne'),
}


# Tier 5, third list, group 13 (26 Dec 2026): South America and South Africa
import t5_south3 as t5s3

C['ar-rio-negro'] = {
    'checked': '2026-12-26', 'wine': 'Río Negro Malbec and Pinot Noir', 'colour': 'Red and white', 'grape': 'Malbec, Pinot Noir, Merlot',
    'say': NW_NOSAY('Río Negro', t5s3.WOA_RN),
    'taste': GEN25('General guide for Patagonian Malbec: reddish-black colour with ripe red-berry fruit and structured tannins. No grape-by-grape flavour guide for Río Negro alone was found on the checked official pages.', t5s3.WOA_VAR),
    'style': {'text': 'Fresh, southern Patagonian reds and whites shaped by cool latitudes, river-valley breezes and stony fluvial soils.', 'src': [t5s3.WOA_RN, t5s3.WOA_VAR]},
    'grapes': {'text': 'Malbec, Pinot Noir, Merlot and cool-climate whites grow across roughly 1,526 to 1,618 ha in the Negro River basin. An Argentine I.G. sets no legal grape list.', 'src': [t5s3.WOA_RN, t5s3.WOA_20, t5s3.WOA_VAR]},
    'levels': {'text': 'A provincial Argentine Geographical Indication (I.G., 2002) enclosing sub-zones such as Alto Valle de Río Negro. The name says where the grapes grew, not how good the wine is.', 'src': [t5s3.WOA_RN, t5s.INV_IG]},
    'area': {'text': 'Northern Patagonia along the Negro River (4 to 370 m elevation): a 160 km-long Upper Valley oasis of clay and sandy-loam soils over stony gravel, plus an Atlantic-influenced Lower Valley.', 'src': [t5s3.WOA_RN]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Río Negro wines'), 'age': NO_AGE9('Río Negro'),
    'food': NA('Not available: the Wines of Argentina province sheets checked name no specific food pairings for Río Negro.'),
    'try': [{'id': 'ar-patagonia', 'why': 'The broader Patagonian wine region'}, {'id': 'ar-neuquen', 'why': 'Neighbouring Patagonian province to the west'}, {'id': 'ar-valle-de-uco', 'why': 'High-altitude cool-climate Malbec in Mendoza'}],
    'producers': NO_TIERS8('Río Negro'),
}
C['ar-tupungato'] = {
    'checked': '2026-12-26', 'wine': 'Tupungato Malbec and Chardonnay', 'colour': 'Mostly red; also white', 'grape': 'Malbec, Chardonnay, Cabernet Sauvignon',
    'say': NW_NOSAY('Tupungato', t5s3.WOA_MZ),
    'taste': GEN25('General guide for Cuyo (Mendoza) Malbec: ruby-reddish colour with quince, fig, plum and caramel notes. No flavour list for Tupungato alone was found on the checked official pages.', t5s3.WOA_VAR),
    'style': {'text': 'High-altitude Andean reds and crisp whites from the northern Uco Valley, known for freshness and distinct mountain-terroir character.', 'src': [t5s3.WOA_MZ, t5s3.WOA_GA]},
    'grapes': {'text': 'Malbec is the main variety; Chardonnay, Cabernet Sauvignon, Pinot Noir and Cabernet Franc are also key grapes in Tupungato. An Argentine I.G. sets no legal grape list.', 'src': [t5s3.WOA_MZ]},
    'levels': {'text': 'An official Geographical Indication (I.G., 2002) in the northern Uco Valley of Mendoza, including high-elevation areas such as Gualtallary. The name says where the grapes grew, not how good the wine is.', 'src': [t5s3.WOA_MZ, t5s.INV_IG]},
    'area': {'text': 'Alluvial sedimentary fans at the foot of the Andes in northern Uco Valley, where vineyards climb up to 1,600 m (as in Gualtallary) for a cooler climate than lower Mendoza.', 'src': [t5s3.WOA_MZ, t5s3.WOA_GA]},
    'temp': RED_TEMP, 'glass': RED_GLASS, 'decant': NO_DEC9('Tupungato wines'), 'age': NO_AGE9('Tupungato'),
    'food': NA('Not available: the Wines of Argentina province sheets checked name no specific food pairings for Tupungato.'),
    'try': [{'id': 'ar-valle-de-uco', 'why': 'The wider Uco Valley around Tupungato'}, {'id': 'ar-paraje-altamira', 'why': 'Carbonate-rich alluvial fan Malbec further south in Uco Valley'}, {'id': 'ar-lujan-de-cuyo', 'why': 'Lower-elevation, fuller Mendoza Malbec to the north'}],
    'producers': NO_TIERS8('Tupungato'),
}
C['ar-paraje-altamira'] = {
    'checked': '2026-12-26', 'wine': 'Paraje Altamira Malbec', 'colour': 'Mostly red', 'grape': 'Malbec, Cabernet Franc, Cabernet Sauvignon',
    'say': NW_NOSAY('Paraje Altamira', t5s3.WOA_MZ),
    'taste': GEN25('General guide for Cuyo (Mendoza) Malbec: ruby-reddish colour with quince, fig, plum and caramel notes; Paraje Altamira red grapes are noted specifically for colour and natural acidity.', t5s3.WOA_VAR, t5s3.WOA_MZ),
    'style': {'text': 'Vibrant, high-altitude Uco Valley reds prized for deep colour, crisp natural acidity and mineral-edged structure from calcium-carbonate alluvial soils.', 'src': [t5s3.WOA_MZ, t5s3.WOA_GA]},
    'grapes': {'text': 'Red grapes lead plantings on the Tunuyán alluvial cone, anchored by Malbec alongside Cabernet Franc and Cabernet Sauvignon. An Argentine I.G. sets no legal grape list.', 'src': [t5s3.WOA_MZ]},
    'levels': {'text': 'A demarcated Geographical Indication (I.G., 2013) inside the San Carlos department of Mendoza’s Uco Valley. The name says where the grapes grew, not how good the wine is.', 'src': [t5s3.WOA_MZ, t5s.INV_IG]},
    'area': {'text': 'Set on the upper alluvial fan of the Tunuyán River in San Carlos (Uco Valley), combining high Andean elevation with heterogeneous alluvial soils rich in carbonate deposits.', 'src': [t5s3.WOA_MZ]},
    'temp': RED_TEMP, 'glass': RED_GLASS, 'decant': NO_DEC9('Paraje Altamira wines'), 'age': NO_AGE9('Paraje Altamira'),
    'food': NA('Not available: the Wines of Argentina province sheets checked name no specific food pairings for Paraje Altamira.'),
    'try': [{'id': 'ar-tupungato', 'why': 'High-altitude Uco Valley Malbec to the north'}, {'id': 'ar-valle-de-uco', 'why': 'The broader Uco Valley region'}, {'id': 'ar-cafayate', 'why': 'Extreme high-altitude Malbec in northern Argentina'}],
    'producers': NO_TIERS8('Paraje Altamira'),
}
C['cl-valle-de-san-antonio'] = {
    'checked': '2026-12-26', 'wine': 'San Antonio Sauvignon Blanc, Chardonnay and Pinot Noir', 'colour': 'White and red', 'grape': 'Sauvignon Blanc, Pinot Noir, Chardonnay',
    'say': NW_NOSAY('Valle de San Antonio', t5s3.CL_SA),
    'taste': NA('Not available: the Wines of Chile and Enoturismo Chile pages checked describe the cool coastal climate and varieties, but give no flavour notes specific to San Antonio.'),
    'style': {'text': 'Crisp, coastal cool-climate whites and delicate Pinot Noir shaped by cold Pacific Ocean breezes on steep coastal hills.', 'src': [t5s3.CL_SA, t5s.CL_REG, t5s.CL_MAP]},
    'grapes': {'text': 'Sauvignon Blanc, Chardonnay and Pinot Noir lead plantings in this cool coastal valley. Chilean wine law sets no grape list by valley.', 'src': [t5s3.CL_SA, t5s.CL_REG, CLD10]},
    'levels': {'text': 'An official Chilean wine valley (D.O., 2002) inside the Aconcagua wine region, containing the nested Leyda Valley sub-zone. The name says where the grapes grew, not how good the wine is.', 'src': [t5s3.CL_SA, CLD10]},
    'area': {'text': 'Steep coastal hillsides in the Valparaíso region close to the port of San Antonio, strongly cooled by cold breezes off the Pacific Ocean.', 'src': [t5s3.CL_SA, t5s.CL_MAP]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('San Antonio Valley wines'), 'age': NO_AGE9('San Antonio Valley'),
    'food': GEN25('For Chilean coastal wine in general: Sauvignon Blanc with ceviche and local seafood.', CL_DIET), 'foods': ['seafood'],
    'try': [{'id': 'cl-valle-de-leyda', 'why': 'The well-known coastal sub-zone inside San Antonio'}, {'id': 'cl-valle-de-casablanca', 'why': 'Neighbouring cool-climate coastal valley to the north'}, {'id': 'nz-marlborough', 'why': 'Crisp maritime Sauvignon Blanc across the Pacific'}],
    'producers': NO_TIERS8('San Antonio Valley'),
}
C['cl-valle-de-curico'] = {
    'checked': '2026-12-26', 'wine': 'Curicó Cabernet Sauvignon, Carménère and Sauvignon Blanc', 'colour': 'Red and white; also sparkling', 'grape': 'Cabernet Sauvignon, Carménère, Sauvignon Blanc',
    'say': NW_NOSAY('Valle de Curicó', t5s3.CL_CU),
    'taste': GEN25('General guide for Chilean reds: Cabernet Sauvignon shows blackcurrant and often eucalyptus, Carménère ripe berries. No flavour list for Curicó alone was found on the checked official pages.', CL_BRAND),
    'style': {'text': 'A versatile Central Valley region producing both classic structured reds and crisp Sauvignon Blanc and sparkling wines near the Coastal Range.', 'src': [t5s3.CL_CU, t5s.CL_MAP]},
    'grapes': {'text': 'Cabernet Sauvignon, Carménère and Sauvignon Blanc are prominent, alongside sparkling-wine varieties near the Coastal Range. Chilean wine law sets no grape list by valley.', 'src': [t5s3.CL_CU, CLD10]},
    'levels': {'text': 'An official Chilean wine valley inside the Central Valley region. The name says where the grapes grew, not how good the wine is.', 'src': [CLD10]},
    'area': {'text': 'In the Maule administrative region 190 km south of Santiago, with wide day-to-night temperature swings across family-owned vineyards from the Andes foothills toward the Coastal Range.', 'src': [t5s3.CL_CU, t5s.CL_MAP]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Curicó Valley wines'), 'age': NO_AGE9('Curicó Valley'),
    'food': GEN25('For Chilean wine in general: Cabernet Sauvignon with lamb and rosemary, and Carménère with grilled salmon.', CL_DIET), 'foods': ['meat', 'seafood'],
    'try': [{'id': 'cl-valle-del-maule', 'why': 'Neighbouring historic valley immediately to the south'}, {'id': 'cl-valle-de-colchagua', 'why': 'Warm red-wine valley immediately to the north'}, {'id': 'cl-valle-del-maipo', 'why': 'Chile’s benchmark Cabernet Sauvignon valley'}],
    'producers': NO_TIERS8('Curicó Valley'),
}
C['za-elim'] = {
    'checked': '2026-12-26', 'wine': 'Elim Sauvignon Blanc, Semillon and Shiraz', 'colour': 'White and red', 'grape': 'Sauvignon Blanc, Semillon, Shiraz',
    'say': NW_NOSAY('Elim', t5s3.WOSA_WL),
    'taste': NA('Not available: the Wines of South Africa Winelands guide checked describes the very cool maritime ripening and main grapes, but gives no grape-by-grape flavour list for Elim.'),
    'style': {'text': 'Cool-climate, wind-sculpted maritime whites led by Sauvignon Blanc and Semillon alongside peppery cool-climate Shiraz.', 'src': [t5s3.WOSA_WL]},
    'grapes': {'text': 'Sauvignon Blanc leads plantings, with Semillon and Shiraz also highlighted by Wines of South Africa. A Wine of Origin ward sets no legal grape list.', 'src': [t5s3.WOSA_WL]},
    'levels': {'text': 'An official Wine of Origin ward inside South Africa’s Cape Agulhas district. The name says where the grapes grew, not how good the wine is.', 'src': [t5s3.WOSA_WL]},
    'area': {'text': 'A small coastal ward near Cape Agulhas, Africa’s southernmost point, centred on the 1824 Moravian mission village of Elim, where strong cooling summer winds create a very cool ripening season.', 'src': [t5s3.WOSA_WL]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Elim wines'), 'age': NO_AGE9('Elim'),
    'food': NA('Not available: the Wines of South Africa guide checked names no specific food pairings for Elim.'),
    'try': [{'id': 'za-walker-bay', 'why': 'Cool maritime district immediately to the west'}, {'id': 'za-elgin', 'why': 'Cool upland Sauvignon Blanc and Pinot Noir'}, {'id': 'za-darling', 'why': 'Atlantic-cooled Sauvignon Blanc north of Cape Town'}],
    'producers': NO_TIERS8('Elim'),
}
C['za-bot-river'] = {
    'checked': '2026-12-26', 'wine': 'Bot River Chenin Blanc, Pinotage and Shiraz', 'colour': 'White and red', 'grape': 'Chenin Blanc, Sauvignon Blanc, Shiraz',
    'say': NW_NOSAY('Bot River', t5s3.WOSA_WL),
    'taste': NA('Not available: the Wines of South Africa Winelands guide checked describes the maritime microclimate, shale soils and grapes, but gives no specific flavour notes for Bot River.'),
    'style': {'text': 'Handcrafted, maritime-cooled whites and reds spanning Chenin Blanc, Sauvignon Blanc, Pinotage, Shiraz and Rhône varieties.', 'src': [t5s3.WOSA_WL]},
    'grapes': {'text': 'Chenin Blanc, Sauvignon Blanc, Pinotage, Shiraz and other Rhône varieties perform particularly well here. A Wine of Origin ward sets no legal grape list.', 'src': [t5s3.WOSA_WL]},
    'levels': {'text': 'An official Wine of Origin ward inside South Africa’s Walker Bay district. The name says where the grapes grew, not how good the wine is.', 'src': [t5s3.WOSA_WL]},
    'area': {'text': 'Gateway to Walker Bay stretching from the Bot River lagoon into the Groenlandberg and Babylonstoren foothills, cooled by afternoon sea breezes over Bokkeveld shale and Table Mountain sandstone.', 'src': [t5s3.WOSA_WL]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Bot River wines'), 'age': NO_AGE9('Bot River'),
    'food': NA('Not available: the Wines of South Africa guide checked names no specific food pairings for Bot River.'),
    'try': [{'id': 'za-walker-bay', 'why': 'The broader coastal district around Bot River'}, {'id': 'za-hemel-en-aarde-ridge', 'why': 'Cool coastal Pinot Noir and Chardonnay nearby in Walker Bay'}, {'id': 'za-elgin', 'why': 'Cool mountain-basin neighbour to the north-west'}],
    'producers': NO_TIERS8('Bot River'),
}
C['za-hemel-en-aarde-ridge'] = {
    'checked': '2026-12-26', 'wine': 'Hemel-en-Aarde Ridge Pinot Noir and Chardonnay', 'colour': 'Red and white', 'grape': 'Pinot Noir, Chardonnay, Sauvignon Blanc',
    'say': NW_NOSAY('Hemel-en-Aarde Ridge', t5s3.WOSA_WL),
    'taste': NA('Not available: the Wines of South Africa guides checked describe the cool coastal Walker Bay terroir and varieties, but give no flavour list for Hemel-en-Aarde Ridge alone.'),
    'style': {'text': 'Cool-climate coastal Pinot Noir and Chardonnay alongside Sauvignon Blanc and Shiraz from the elevated ridge ward of the Hemel-en-Aarde.', 'src': [t5s3.WOSA_WL, t5s3.WOSA_MAP, t5s3.WOSA_GEO]},
    'grapes': {'text': 'Pinot Noir and Chardonnay lead the Hemel-en-Aarde’s reputation, with Sauvignon Blanc and Shiraz also thriving in Walker Bay. A Wine of Origin ward sets no legal grape list.', 'src': [t5s3.WOSA_GEO, t5s3.WOSA_MAP]},
    'levels': {'text': 'One of three official Hemel-en-Aarde Wine of Origin wards inside South Africa’s Walker Bay district. The name says where the grapes grew, not how good the wine is.', 'src': [t5s3.WOSA_WL]},
    'area': {'text': 'Near Hermanus in the coastal Walker Bay district, sharing the cool maritime air that made the Hemel-en-Aarde wards South Africa’s benchmark for Pinot Noir and Chardonnay since the 1980s.', 'src': [t5s3.WOSA_GEO, t5s3.WOSA_WL]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Hemel-en-Aarde Ridge wines'), 'age': NO_AGE9('Hemel-en-Aarde Ridge'),
    'food': NA('Not available: the Wines of South Africa guides checked name no specific food pairings for Hemel-en-Aarde Ridge.'),
    'try': [{'id': 'za-hemel-en-aarde-valley', 'why': 'The lower Hemel-en-Aarde ward closer to the ocean'}, {'id': 'za-upper-hemel-en-aarde-valley', 'why': 'The middle ward of the Hemel-en-Aarde trio'}, {'id': 'za-bot-river', 'why': 'Neighbouring maritime ward in Walker Bay'}],
    'producers': NO_TIERS8('Hemel-en-Aarde Ridge'),
}
C['za-cederberg'] = {
    'checked': '2026-12-26', 'wine': 'Cederberg Sauvignon Blanc and Shiraz', 'colour': 'White and red', 'grape': 'Sauvignon Blanc, Shiraz, Cabernet Sauvignon',
    'say': NW_NOSAY('Cederberg', t5s3.WOSA_WL),
    'taste': NA('Not available: the Wines of South Africa Winelands and geology guides checked describe the extreme altitude and glacial-shale soils, but give no grape-by-grape flavour list for Cederberg.'),
    'style': {'text': 'High-altitude mountain whites and structured reds grown in remote, cool mountain conditions far above the surrounding valleys.', 'src': [t5s3.WOSA_WL, t5s3.WOSA_GEO]},
    'grapes': {'text': 'Cool-climate whites and mountain reds grow on high-elevation shale slopes; a Wine of Origin ward sets no legal grape list.', 'src': [t5s3.WOSA_WL, t5s3.WOSA_GEO]},
    'levels': {'text': 'A stand-alone Wine of Origin ward in South Africa’s Western Cape, outside any district. The name says where the grapes grew, not how good the wine is.', 'src': [t5s3.WOSA_WL]},
    'area': {'text': 'Bordering the Olifants River region in the rugged Cederberg mountains, home to some of South Africa’s remotest and highest vineyards planted on 440-million-year-old Cederberg Formation glacial shales.', 'src': [t5s3.WOSA_WL, t5s3.WOSA_GEO]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Cederberg wines'), 'age': NO_AGE9('Cederberg'),
    'food': NA('Not available: the Wines of South Africa guides checked name no specific food pairings for Cederberg.'),
    'try': [{'id': 'za-olifants-river', 'why': 'The neighbouring lower-elevation river region'}, {'id': 'za-swartland', 'why': 'Dry-farmed Cape wines to the south-west'}, {'id': 'za-elgin', 'why': 'Another cool, high-elevation Cape wine area'}],
    'producers': NO_TIERS8('Cederberg'),
}


# Tier 5, third list, group 14 (26 Dec 2026): Rest of Europe & new countries
import t5_europe3 as t5e3

C['at-leithaberg'] = {
    'checked': '2026-12-26', 'wine': 'Leithaberg DAC white and Blaufränkisch', 'colour': 'White and red', 'grape': 'Blaufränkisch, Grüner Veltliner, Pinot Blanc',
    'say': NW_NOSAY('Leithaberg', t5e3.AT_LEI),
    'taste': {'text': 'Close-knit, spicy, elegant and mineral dry wines with a slight saltiness from shell limestone and tension from slate, with little or no overt oak.', 'src': [t5e3.AT_LEI]},
    'style': {'text': 'Mineral, characterful dry whites and structured Blaufränkisch reds from the Burgenland slopes of the Leitha Range west of Lake Neusiedl.', 'src': [t5e3.AT_LEI]},
    'grapes': {'text': 'Leithaberg DAC whites are made from Pinot Blanc (Weißburgunder), Chardonnay, Neuburger or Grüner Veltliner (single-varietal or blends); reds are made from Blaufränkisch.', 'src': [t5e3.AT_LEI]},
    'levels': {'text': 'Leithaberg DAC (since 2010) for regionally typical dry whites and Blaufränkisch; other varieties and styles from the area are bottled under the broader Burgenland designation.', 'src': [t5e3.AT_LEI, t5e3.AT_HIS]},
    'area': {'text': 'Slopes of the Leitha Range west of Lake Neusiedl in Burgenland, combining 15-million-year-old shell limestone with crystalline slate and gneiss; warm lake winds balance cool mountain nights.', 'src': [t5e3.AT_LEI]},
    'temp': AT_TEMP, 'glass': AT_GLASS, 'decant': DE_DECANT('Leithaberg wines'), 'age': NO_AGE9('Leithaberg'),
    'food': NA('Not available: the Austrian Wine Leithaberg page checked names no specific food pairings.'),
    'try': [{'id': 'at-neusiedlersee', 'why': 'Lake Neusiedl’s eastern shore for Zweigelt and sweet wines'}, {'id': 'at-mittelburgenland', 'why': 'Rich, spicy Blaufränkisch further south in Burgenland'}, {'id': 'at-eisenberg', 'why': 'Mineral, slate-driven Blaufränkisch in southern Burgenland'}],
    'producers': NO_TIERS8('Leithaberg'),
}
C['at-mittelburgenland'] = {
    'checked': '2026-12-26', 'wine': 'Mittelburgenland DAC Blaufränkisch', 'colour': 'Mostly red', 'grape': 'Blaufränkisch, Zweigelt, Merlot',
    'say': NW_NOSAY('Mittelburgenland', t5e3.AT_MB),
    'taste': {'text': 'Fruity, spicy Blaufränkisch; Reserve bottlings are powerful with pronounced oak-cask character.', 'src': [t5e3.AT_MB]},
    'style': {'text': 'Austria’s “Blaufränkischland”: deeply fruited, spicy reds ranging from classic large-cask wines to powerful single-vineyard and barrique-aged Reserves.', 'src': [t5e3.AT_MB]},
    'grapes': {'text': 'Mittelburgenland DAC is exclusively Blaufränkisch. Across the 2,026 ha region, reds cover 92%: Blaufränkisch (51%, 1,041 ha), Zweigelt (24%, 480 ha), Merlot (6.3%) and Cabernet Sauvignon (3.8%).', 'src': [t5e3.AT_MB]},
    'levels': {'text': 'Mittelburgenland DAC (min. 12.5% alc.), Mittelburgenland DAC with vineyard name (min. 13%), and Mittelburgenland DAC Reserve (min. 13%, released from 1 March in the second year after harvest).', 'src': [t5e3.AT_MB]},
    'area': {'text': 'Centered on four key villages—Deutschkreutz, Horitschon, Lutzmannsburg and Neckenmarkt—in central Burgenland (2,026 ha) on marl-like clay, clay and sandy soils.', 'src': [t5e3.AT_MB]},
    'temp': RED_TEMP, 'glass': RED_GLASS, 'decant': DE_DECANT('Mittelburgenland wines'), 'age': NO_AGE9('Mittelburgenland'),
    'food': NA('Not available: the Austrian Wine Mittelburgenland page checked names no specific food pairings.'),
    'try': [{'id': 'at-leithaberg', 'why': 'Limestone-and-slate Blaufränkisch further north in Burgenland'}, {'id': 'at-eisenberg', 'why': 'Sleek, mineral Blaufränkisch in southern Burgenland'}, {'id': 'at-carnuntum', 'why': 'Blaufränkisch and Zweigelt east of Vienna'}],
    'producers': NO_TIERS8('Mittelburgenland'),
}
C['at-carnuntum'] = {
    'checked': '2026-12-26', 'wine': 'Carnuntum DAC Blaufränkisch, Zweigelt and Grüner Veltliner', 'colour': 'Red and white', 'grape': 'Zweigelt, Blaufränkisch, Grüner Veltliner',
    'say': NW_NOSAY('Carnuntum', t5e3.AT_DAC),
    'taste': NA('Not available: the Austrian Wine DAC overview checked names the permitted varieties and calcareous soils, but gives no grape-by-grape flavour list for Carnuntum.'),
    'style': {'text': 'Lower Austria’s first DAC to feature red wines—Zweigelt and calcareous-soil Blaufränkisch—alongside structured whites from Grüner Veltliner, Chardonnay and Pinot Blanc.', 'src': [t5e3.AT_HIS, t5e3.AT_DAC]},
    'grapes': {'text': 'Carnuntum DAC covers five varieties: Zweigelt and Blaufränkisch for reds, and Grüner Veltliner, Chardonnay and Pinot Blanc for whites.', 'src': [t5e3.AT_DAC, t5e3.AT_HIS]},
    'levels': {'text': 'Carnuntum DAC (established 2019) for regionally typical reds and whites, alongside broader Niederösterreich Qualitätswein.', 'src': [t5e3.AT_HIS, t5e3.AT_DAC]},
    'area': {'text': 'Stretching east of Vienna to the Slovak border south of the Danube across three hill ranges—the Leitha, Arbesthal and Hainburg hills—on calcareous, sandy and gravelly soils.', 'src': [t5e3.AT_DAC]},
    'temp': AT_TEMP, 'glass': AT_GLASS, 'decant': DE_DECANT('Carnuntum wines'), 'age': NO_AGE9('Carnuntum'),
    'food': NA('Not available: the Austrian Wine DAC pages checked name no specific food pairings for Carnuntum.'),
    'try': [{'id': 'at-wien', 'why': 'Vienna’s vineyards immediately to the west'}, {'id': 'at-mittelburgenland', 'why': 'Austria’s heartland of Blaufränkisch to the south'}, {'id': 'at-neusiedlersee', 'why': 'Zweigelt country right across the Burgenland border'}],
    'producers': NO_TIERS8('Carnuntum'),
}
C['ch-vaud'] = {
    'checked': '2026-12-26', 'wine': 'Vaud Chasselas and Pinot Noir', 'colour': 'Mostly white; also red', 'grape': 'Chasselas, Pinot Noir, Gamay',
    'say': NW_NOSAY('Vaud', t5e3.CH_VD),
    'taste': {'text': 'Chasselas: fresh, fruity and delicate, reflecting soil diversity—with powerful, slightly salty minerality in Chablais and finesse in Lavaux. Pinot Noir: fine structure and spice.', 'src': [t5e3.CH_VD]},
    'style': {'text': 'Switzerland’s home of dry, mineral Chasselas white wine, complemented by elegant Pinot Noir and Gamay reds (around one-quarter of output).', 'src': [t5e3.CH_VD]},
    'grapes': {'text': 'Chasselas leads at 59% (2,233 ha), followed by Pinot Noir (13%, 476 ha), Gamay (8%, 311 ha), Gamaret (4%), Garanoir (3%) and Chardonnay (1%).', 'src': [t5e3.CH_VD]},
    'levels': {'text': 'Canton Vaud has 7 AOCs (Vaud, Bonvillars, Chablais, Côtes de l’Orbe, La Côte, Lavaux, Vully) plus 3 AOC Grand Crus (Calamin, Dézaley, Dézaley-Marsens).', 'src': [t5e3.CH_VD]},
    'area': {'text': 'Representing 26% of Switzerland’s vineyard surface from Lake Geneva’s dry-stone terraces (Lavaux) and La Côte to the Alpine foothills of Chablais (590 ha) and northern slopes.', 'src': [t5e3.CH_VD]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Vaud wines'), 'age': NO_AGE9('Vaud'),
    'food': NA('Not available: the Swiss Wine Vaud regional page checked names no specific food pairings.'),
    'try': [{'id': 'ch-valais-wallis', 'why': 'Switzerland’s largest alpine wine canton to the east'}, {'id': 'ch-neuchatel', 'why': 'Chasselas and Pinot Noir further north along Lake Neuchâtel'}, {'id': 'ch-geneve', 'why': 'Neighbouring Lake Geneva vineyards to the south-west'}],
    'producers': NO_TIERS8('Vaud'),
}
C['ch-neuchatel'] = {
    'checked': '2026-12-26', 'wine': 'Neuchâtel Chasselas and Pinot Noir', 'colour': 'White and red', 'grape': 'Pinot Noir, Chasselas, Chardonnay',
    'say': NW_NOSAY('Neuchâtel', t5e3.CH_3L),
    'taste': {'text': 'Chasselas: lively, fresh and elegant. Pinot Noir: aromatic red with fine structure and finesse.', 'src': [t5e3.CH_3L]},
    'style': {'text': 'Traditional Swiss lakeside wines: crisp, lively Chasselas, award-winning Chardonnay and sparkling wines, and finely structured Pinot Noir.', 'src': [t5e3.CH_3L]},
    'grapes': {'text': 'Chasselas, Pinot Noir and Chardonnay lead Neuchâtel; across the wider Three Lakes region Pinot Noir accounts for 47% (442 ha), Chasselas 26% (248 ha), Pinot Gris 5% and Chardonnay 4%.', 'src': [t5e3.CH_3L]},
    'levels': {'text': 'Cantonal AOC Neuchâtel, part of Switzerland’s Three Lakes wine region alongside Vully and Lake Biel.', 'src': [t5e3.CH_3L]},
    'area': {'text': 'About 600 ha of vineyards stretching along the northern shore of Lake Neuchâtel, where a mild lakeside climate and sandstone-rich soils give freshness and elegance.', 'src': [t5e3.CH_3L]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Neuchâtel wines'), 'age': NO_AGE9('Neuchâtel'),
    'food': NA('Not available: the Swiss Wine Three Lakes page checked names no specific food pairings.'),
    'try': [{'id': 'ch-vaud', 'why': 'Switzerland’s Chasselas heartland to the south'}, {'id': 'ch-valais-wallis', 'why': 'Alpine Pinot Noir and indigenous grapes in Valais'}, {'id': 'fr-arbois', 'why': 'Neighbouring Jura wines across the French border'}],
    'producers': NO_TIERS8('Neuchâtel'),
}
C['gb-english'] = {
    'checked': '2026-12-26', 'wine': 'English sparkling and still wine', 'colour': 'Sparkling, white, rosé and red', 'grape': 'Chardonnay, Pinot Noir, Bacchus',
    'say': NW_NOSAY('English', t5e3.GB_PDO),
    'taste': {'text': 'Still PDO wines: clean with enhanced aromatics and refreshing acidity. Quality Sparkling PDO wines: distinct varietal fruit with autolytic notes from bottle-fermentation lees ageing.', 'src': [t5e3.GB_PDO]},
    'style': {'text': 'Cool-climate, high-acid traditional-method sparkling wines and crisp aromatic still wines grown close to the northern limit of viticulture.', 'src': [t5e3.GB_PDO]},
    'grapes': {'text': 'Only Vitis vinifera varieties are allowed for English PDO (no hybrids; 79+ permitted varieties in the specification), anchored by classic sparkling varieties (Chardonnay, Pinot Noir, Meunier) and cool-climate whites such as Bacchus.', 'src': [t5e3.GB_PDO, t5e3.GB_QWS]},
    'levels': {'text': 'English Protected Designation of Origin (PDO): 100% English grapes from vineyards below 220 m; Quality Sparkling PDO must be traditional method with at least 9 months on yeast lees. Every wine passes independent lab and tasting tests.', 'src': [t5e3.GB_PDO, t5e3.GB_QWS]},
    'area': {'text': 'Vineyards across England above 49.9° N and below 220 m elevation, with long summer daylight, few days over 30 °C and high day-to-night swings that preserve crisp natural acidity.', 'src': [t5e3.GB_PDO]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('English wines'), 'age': NO_AGE9('English wine'),
    'food': NA('Not available: the DEFRA UK GI specification checked names no specific food pairings.'),
    'try': [{'id': 'fr-champagne', 'why': 'Traditional-method sparkling wine on chalk across the Channel'}, {'id': 'it-trento', 'why': 'High-altitude traditional-method sparkling wine in northern Italy'}, {'id': 'fr-alsace', 'why': 'Cool-climate aromatic still white wines'}],
    'producers': NO_TIERS8('English'),
}
C['md-codru'] = {
    'checked': '2026-12-26', 'wine': 'Codru white, red and sparkling wine', 'colour': 'White, red, rosé and sparkling', 'grape': 'Fetească Regală, Fetească Neagră, Cabernet Sauvignon',
    'say': NW_NOSAY('Codru', t5e3.MD_COD),
    'taste': NA('Not available: the AGEPI national register and ONVV overview checked list the wine categories and varieties, but give no grape-by-grape flavour list for Codru.'),
    'style': {'text': 'Central Moldova’s flagship PGI covering dry and sweet still wines (white, rosé, red), quality sparkling wines and liqueur wines, alongside the famous underground galleries of Cricova and Mileștii Mici.', 'src': [t5e3.MD_AG, t5e3.MD_ONVV]},
    'grapes': {'text': '43 varieties are registered for IGP Codru, combining local grapes such as Fetească Albă, Fetească Regală and Fetească Neagră with Cabernet Sauvignon, Riesling, Muscat Ottonel and Cabernet Franc.', 'src': [t5e3.MD_AG]},
    'levels': {'text': 'IGP Codru (AGEPI IG-1, registered 14 July 2013): one of Moldova’s four Protected Geographical Indications, protected both in Moldova and in the EU.', 'src': [t5e3.MD_AG, t5e3.MD_ONVV]},
    'area': {'text': 'Central Republic of Moldova, managed by its regional PGI producers’ association under the National Office of Vine and Wine (ONVV).', 'src': [t5e3.MD_ONVV, t5e3.MD_COD]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Codru wines'), 'age': NO_AGE9('Codru'),
    'food': NA('Not available: the ONVV and AGEPI pages checked name no specific food pairings for Codru.'),
    'try': [{'id': 'md-stefan-voda', 'why': 'Moldova’s south-eastern PGI region'}, {'id': 'md-valul-lui-traian', 'why': 'Moldova’s warmer southern PGI region'}, {'id': 'ro-dealu-mare', 'why': 'Fetească Neagră and reds across the border in Romania'}],
    'producers': NO_TIERS8('Codru'),
}
C['mt-malta'] = {
    'checked': '2026-12-26', 'wine': 'Malta DOK red, white and rosé', 'colour': 'Red, white and rosé', 'grape': 'Girgentina, Ġellewża, Syrah',
    'say': NW_NOSAY('Malta', t5e3.MT_EU),
    'taste': NA('Not available: the eAmbrosia PDO-MT-A1630 summary checked gives analytical thresholds and climate, but no grape-by-grape tasting notes.'),
    'style': {'text': 'Warm Mediterranean island wines spanning dry, medium-dry and sweet white, rosé and red styles made from indigenous Maltese and international grapes.', 'src': [t5e3.MT_EU]},
    'grapes': {'text': '30 permitted varieties in PDO-MT-A1630, including native white Girgentina and red Ġellewża alongside Syrah, Cabernet Sauvignon, Merlot, Chardonnay, Sauvignon Blanc and Vermentino.', 'src': [t5e3.MT_EU]},
    'levels': {'text': 'DOK Malta (EU PDO-MT-A1630): dry wines require at least 11.0% vol. for white/rosé and 11.5% vol. for red; medium-dry and sweet styles are also defined.', 'src': [t5e3.MT_EU]},
    'area': {'text': 'The island of Malta in the central Mediterranean: sea-moderated climate with monthly mean temperatures from 9.9 °C in winter to 31.7 °C in summer, and about 600 mm of annual rain concentrated in November and December.', 'src': [t5e3.MT_EU]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Malta wines'), 'age': NO_AGE9('Malta'),
    'food': NA('Not available: the eAmbrosia PDO-MT-A1630 document checked names no specific food pairings.'),
    'try': [{'id': 'it-sicilia', 'why': 'Mediterranean island wines just north across the strait'}, {'id': 'es-lanzarote', 'why': 'Dry island viticulture in the Atlantic'}, {'id': 'fr-cassis', 'why': 'Sea-influenced Mediterranean whites on limestone'}],
    'producers': NO_TIERS8('Malta'),
}
C['be-cotes-de-sambre-et-meuse'] = {
    'checked': '2026-12-26', 'wine': 'Côtes de Sambre et Meuse dry white, rosé and red', 'colour': 'White, rosé and red', 'grape': 'Chardonnay, Pinot Noir, Auxerrois',
    'say': NW_NOSAY('Côtes de Sambre et Meuse', t5e3.BE_EU),
    'taste': {'text': 'Dry, fruity still wines with marked acidity, low tannin and clear varietal character; whites are pale with a mineral finish, reds are well coloured and rarely oaked.', 'src': [t5e3.BE_EU]},
    'style': {'text': 'Cool-climate northern European still wines (white, rosé and red) with crisp natural acidity, light tannin and pure fruit.', 'src': [t5e3.BE_EU]},
    'grapes': {'text': '34 permitted Vitis vinifera varieties in the PDO specification, including Chardonnay, Pinot Noir, Auxerrois, Pinot Blanc, Pinot Gris and Müller-Thurgau.', 'src': [t5e3.BE_EU, t5e3.BE_WAL]},
    'levels': {'text': 'Wallonia’s still-wine AOP (recognised 27 May 2004, EU PDO-BE-A0009): 100% grapes from the Meuse basin, dry (≤8 g/L sugar), max enriched strength 11.5% vol. white / 12% vol. red.', 'src': [t5e3.BE_EU, t5e3.BE_WAL]},
    'area': {'text': 'The Meuse river basin in Wallonia (southern Belgium), split by the Sambre and Meuse valleys between loam soils in the north and stony limestone-or-shale loams to the south.', 'src': [t5e3.BE_EU, t5e3.BE_WAL]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Côtes de Sambre et Meuse wines'), 'age': NO_AGE9('Côtes de Sambre et Meuse'),
    'food': NA('Not available: the Walloon AOP cahier des charges checked names no specific food pairings.'),
    'try': [{'id': 'be-hagelandse-wijn', 'why': 'Belgium’s Flemish cool-climate AOP to the north'}, {'id': 'be-haspengouwse-wijn', 'why': 'Neighbouring Belgian AOP on rolling loam hills'}, {'id': 'fr-alsace', 'why': 'Cool-climate Auxerrois, Pinot Blanc and Pinot Gris further south'}],
    'producers': NO_TIERS8('Côtes de Sambre et Meuse'),
}

# ---- Fourth list, Group 15: France (ta-v10-206, 26 Dec 2026) ----
import t5_france4 as t5fr4

C['fr-touraine'] = {
    'checked': '2026-12-26', 'wine': 'Touraine (white, red, rosé and sparkling)', 'colour': 'White, red, rosé and sparkling', 'grape': 'Sauvignon Blanc, Chenin Blanc, Gamay',
    'say': [{'text': 'Touraine', 'ipa': '/tu.ʁɛn/ (French)', 'easy': 'too-REN', 'src': [FRW('Touraine')]}],
    'taste': NA('Not available: the checked InterLoire and INAO overview pages detail soils, history and grape designations without a single unified tasting note across all Touraine colours.'),
    'style': {'text': 'Broad central Loire appellation spanning crisp dry whites (led by Sauvignon Blanc), supple reds and rosés, Gamay primeurs and bottle-fermented sparkling mousseux.', 'src': [t5fr4.LOIRE_TOU, t5fr4.INAO_TOU]},
    'grapes': {'text': '15 permitted varieties led by Sauvignon Blanc and Chenin Blanc for whites, and Cabernet Franc, Côt (Malbec), Gamay and Cabernet Sauvignon for reds and rosés; Touraine Gamay and primeur are 100% Gamay.', 'src': [t5fr4.LOIRE_TOU, t5fr4.INAO_TOU]},
    'levels': {'text': 'Regional AOC Touraine (recognised 24 December 1939 as Coteaux de Touraine, renamed 1953) plus five geographic designations: Azay-le-Rideau (1953), Amboise and Mesland (1955), and Chenonceaux and Oisly (2011).', 'src': [t5fr4.LOIRE_TOU]},
    'area': {'text': '143 communes across Indre-et-Loire and Loir-et-Cher between the Loire and Cher valleys, under an oceanic climate (550–650 mm rain) over aubuis limestone-clay, perruches flint-clay, bournais silt and Sologne sands.', 'src': [t5fr4.LOIRE_TOU]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Touraine'), 'age': NO_AGE9('Touraine'),
    'food': NA('Not available: the checked InterLoire Touraine overview page names no specific dish pairings.'), 'foods': [],
    'try': [{'id': 'fr-vouvray', 'why': 'Chalk-slope Chenin Blanc (still and sparkling) inside Touraine'}, {'id': 'fr-chinon', 'why': 'Benchmark Touraine Cabernet Franc along the Vienne'}, {'id': 'fr-saumur', 'why': 'Neighbouring chalk-hill Loire appellation downstream'}],
    'producers': NO_TIERS8('Touraine'),
}
C['fr-vin-de-savoie'] = {
    'checked': '2026-12-26', 'wine': 'Vin de Savoie (Savoie)', 'colour': 'White, red, rosé and sparkling', 'grape': 'Jacquère, Altesse, Mondeuse',
    'say': [{'text': 'Vin de Savoie', 'na': 'The checked dictionary pages show no full pronunciation for this multi-word name.', 'src': [t5fr4.INAO_SAV]}],
    'taste': {'text': 'Whites offer floral and fruity aromas; reds show red or black fruit with occasional spicy or peppery notes; rosés are bright and floral; sparkling wines combine floral, mineral and fruity notes.', 'src': [t5fr4.INAO_SAV]},
    'style': {'text': 'Alpine foothill appellation known for crisp, mineral dry whites alongside fresh mountain reds, rosés and traditional-method sparkling wines.', 'src': [t5fr4.INAO_SAV]},
    'grapes': {'text': '22 permitted varieties including indigenous Alpine Jacquère, Altesse, Gringet, Chasselas and Roussanne for whites, and Mondeuse, Persan, Gamay and Pinot Noir for reds.', 'src': [t5fr4.INAO_SAV]},
    'levels': {'text': 'AOC Vin de Savoie or Savoie (recognised 1957, confirmed 4 September 1973), which can be followed by 16 named communal crus; Crémant designation added in 2015.', 'src': [t5fr4.INAO_SAV]},
    'area': {'text': 'An arc of Alpine foothills from Thonon-les-Bains south to west of Albertville across 53 communes in Savoie and Haute-Savoie, 2 in Ain and 1 in Isère.', 'src': [t5fr4.INAO_SAV]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Vin de Savoie'), 'age': NO_AGE9('Vin de Savoie'),
    'food': NA('Not available: INAO notes Vin de Savoie pairs well with local Savoyard specialities without naming specific dishes.'), 'foods': [],
    'try': [{'id': 'fr-cotes-du-jura', 'why': 'Neighbouring eastern mountain appellation with distinctive native grapes'}, {'id': 'ch-vaud', 'why': 'Across Lake Geneva, sharing Chasselas and Alpine limestone slopes'}, {'id': 'fr-alsace', 'why': 'Cool-climate aromatic whites further north'}],
    'producers': NO_TIERS8('Vin de Savoie'),
}
C['fr-cotes-du-jura'] = {
    'checked': '2026-12-26', 'wine': 'Côtes du Jura (white, red, rosé, Vin Jaune and Vin de Paille)', 'colour': 'White, red, rosé and sweet', 'grape': 'Chardonnay, Savagnin, Poulsard',
    'say': [{'text': 'Côtes du Jura', 'na': 'The checked dictionary pages show no full pronunciation for this multi-word name.', 'src': [t5fr4.INAO_JUR]}],
    'taste': {'text': 'Whites show fruit and gunflint; pale ruby reds and rosés offer floral and red-fruit aromas; Vin Jaune is dry with walnut, apple and spice; Vin de Paille is sweet with candied-fruit notes.', 'src': [t5fr4.INAO_JUR]},
    'style': {'text': 'The Jura’s broadest appellation, producing crisp and sous-voile dry whites, pale savoury reds, rosés, six-year yeast-veil Vin Jaune and dried-grape sweet Vin de Paille.', 'src': [t5fr4.INAO_JUR, t5fr4.JURA_PDF]},
    'grapes': {'text': 'Five permitted Jura varieties: Chardonnay and Savagnin for whites (100% Savagnin for Vin Jaune), and Poulsard, Trousseau and Pinot Noir for reds and rosés.', 'src': [t5fr4.INAO_JUR, t5fr4.JURA_PDF]},
    'levels': {'text': 'AOC Côtes du Jura (decree of 31 July 1937) covers still white, red, rosé, Vin Jaune (aged over 6 years under yeast veil without topping up) and Vin de Paille.', 'src': [t5fr4.INAO_JUR, t5fr4.JURA_CDJ]},
    'area': {'text': '105 communes running north to south along the Revermont western edge of the Jura massif on marl slopes covered with limestone scree.', 'src': [t5fr4.INAO_JUR, t5fr4.JURA_PDF]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Côtes du Jura'), 'age': NO_AGE9('Côtes du Jura'),
    'food': NA('Not available: the checked INAO Côtes du Jura product sheet names no specific dish pairings.'), 'foods': [],
    'try': [{'id': 'fr-arbois', 'why': 'Historic Jura appellation sharing the same five grapes'}, {'id': 'fr-chateau-chalon', 'why': 'Benchmark Savagnin Vin Jaune enclave within the Jura'}, {'id': 'fr-vin-de-savoie', 'why': 'Alpine neighbour to the south with distinctive local varieties'}],
    'producers': NO_TIERS8('Côtes du Jura'),
}
C['fr-cairanne'] = {
    'checked': '2026-12-26', 'wine': 'Cairanne (red and white Cru)', 'colour': 'Mostly red; also white', 'grape': 'Grenache, Syrah, Mourvèdre',
    'say': [{'text': 'Cairanne', 'na': 'The checked dictionary pages show no full pronunciation for this village name.', 'src': [t5fr4.INAO_CAI]}],
    'taste': {'text': 'Reds show red fruit, spice and floral notes with smooth, velvety tannins and a balanced finish; whites are floral, fruity and mineral.', 'src': [t5fr4.INAO_CAI, t5fr4.VR_CAI]},
    'style': {'text': 'Dry southern Rhône Cru red and white wines made from hand-harvested grapes.', 'src': [t5fr4.INAO_CAI, t5fr4.VR_CAI]},
    'grapes': {'text': 'Reds are led by Grenache Noir (at least 30% of the blend) with Syrah and Mourvèdre (Cinsault and Carignan capped at 30%); whites require at least 50% from at least two of Grenache Blanc, Clairette and Roussanne.', 'src': [t5fr4.VR_CAI]},
    'levels': {'text': 'Cru des Côtes du Rhône AOC recognised on 29 June 2016 (previously Côtes du Rhône Villages Cairanne since 1967); hand harvesting is mandatory.', 'src': [t5fr4.INAO_CAI, t5fr4.VR_CAI]},
    'area': {'text': 'Single commune of Cairanne in northern Vaucluse (1,088 ha delimited, ~886 ha planted) across Aygues river terraces, northern Miocene limestone-marl slopes (Montagne du Ventabren, >300 m) and southern stony garrigue plateau, swept by the Mistral.', 'src': [t5fr4.INAO_CAI, t5fr4.VR_CAI]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Cairanne'), 'age': NO_AGE9('Cairanne'),
    'food': NA('Not available: the checked INAO and Inter Rhône Cairanne pages name no specific dish pairings.'), 'foods': [],
    'try': [{'id': 'fr-rasteau', 'why': 'Immediate southern Rhône Cru neighbour just east'}, {'id': 'fr-vacqueyras', 'why': 'Neighbouring Grenache-led southern Rhône Cru'}, {'id': 'fr-gigondas', 'why': 'Higher-elevation limestone Cru beneath the Dentelles de Montmirail'}],
    'producers': NO_TIERS8('Cairanne'),
}
C['fr-ventoux'] = {
    'checked': '2026-12-26', 'wine': 'Ventoux (red, rosé and white)', 'colour': 'Red, rosé and white', 'grape': 'Grenache, Syrah, Carignan',
    'say': [{'text': 'Ventoux', 'ipa': '/vɑ̃.tu/ (French)', 'easy': 'vahn-TOO', 'src': [FRW('Ventoux')]}],
    'taste': {'text': 'Reds are supple and spicy-fruity with notable freshness, evolving toward truffle notes; rosés are lively and round; whites show pear, apple, citrus and white flowers.', 'src': [t5fr4.VR_VEN]},
    'style': {'text': 'Mountain-cooled southern Rhône dry reds, rosés and whites — the latest-ripening climate in the southern Rhône Valley.', 'src': [t5fr4.VR_VEN]},
    'grapes': {'text': 'Reds and rosés are based on Grenache Noir, Syrah, Carignan, Cinsault and Mourvèdre; whites draw on Grenache Blanc, Clairette, Roussanne, Bourboulenc, Rolle (Vermentino) and Viognier.', 'src': [t5fr4.VR_VEN]},
    'levels': {'text': 'AOC Ventoux (recognised as Côtes du Ventoux on 27 July 1973) covers still red, rosé and white wines plus primeur/nouveau.', 'src': [t5fr4.INAO_VEN, t5fr4.VR_VEN]},
    'area': {'text': '53 Vaucluse communes (~4,987 ha) around the 1,912 m Mont Ventoux limestone massif and Monts du Vaucluse, on red limestone soils, ochre clay-sand and limestone scree.', 'src': [t5fr4.VR_VEN]},
    'temp': {'text': 'General guide, not a local rule: 8–10 °C, as the Provence wine board advises for dry rosés; 10–12 °C for lively whites, 16–17 °C for reds.', 'general': True, 'src': [t5fr.CIVP_ROSE, BIVB_TEMP]}, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Ventoux'), 'age': NO_AGE9('Ventoux'),
    'food': NA('Not available: the checked Inter Rhône Ventoux page names no specific dish pairings.'), 'foods': [],
    'try': [{'id': 'fr-luberon', 'why': 'Neighbouring cooler-altitude Rhône foothills appellation to the south'}, {'id': 'fr-gigondas', 'why': 'Mountain-influenced southern Rhône Cru to the northwest'}, {'id': 'fr-cotes-du-rhone', 'why': 'Broader Rhône Valley benchmark for Grenache-Syrah blends'}],
    'producers': NO_TIERS8('Ventoux'),
}
C['fr-rivesaltes'] = {
    'checked': '2026-12-26', 'wine': 'Rivesaltes (Vin Doux Naturel)', 'colour': 'Fortified sweet (red, amber, rosé)', 'grape': 'Grenache, Grenache Blanc, Macabeu',
    'say': [{'text': 'Rivesaltes', 'na': 'The checked dictionary pages show no full pronunciation for this town name.', 'src': [t5fr4.INAO_RIV]}],
    'taste': {'text': 'Grenat reds show deep colour, red fruit and coated tannins; rare rosés are bright with small red berries; oxidatively aged Tuilé and Ambré develop deep, complex aged aromatics.', 'src': [t5fr4.INAO_RIV]},
    'style': {'text': 'Classic Roussillon Vin Doux Naturel fortified during fermentation (mutage with up to 10% grape spirit) to preserve natural grape sweetness, released reductive (Grenat) or oxidatively aged (Ambré, Tuilé).', 'src': [t5fr4.INAO_RIV]},
    'grapes': {'text': 'Seven permitted varieties led by Grenache Noir, Grenache Gris, Grenache Blanc and Macabeu (Viura), plus Tourbat (Malvoisie du Roussillon) and Muscats.', 'src': [t5fr4.INAO_RIV]},
    'levels': {'text': 'AOC Rivesaltes (recognised 1936): Grenat (reductively aged red), Rosé, and oxidatively aged Ambré (white) and Tuilé (red), matured in contact with air for at least 3 years.', 'src': [t5fr4.INAO_RIV]},
    'area': {'text': '85 communes in Pyrénées-Orientales and 9 in Aude forming a warm, dry Mediterranean amphitheatre swept by the Tramontane wind on poor, varied soils.', 'src': [t5fr4.INAO_RIV]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Rivesaltes'), 'age': NO_AGE9('Rivesaltes'),
    'food': NA('Not available: the checked INAO Rivesaltes product sheet names no specific dish pairings.'), 'foods': [],
    'try': [{'id': 'fr-banyuls', 'why': 'Coastal schist-terrace Roussillon Vin Doux Naturel'}, {'id': 'fr-maury', 'why': 'Inland black-schist Roussillon fortified Grenache appellation'}, {'id': 'fr-muscat-de-rivesaltes', 'why': 'Aromatic Muscat-only Vin Doux Naturel sharing the same area'}],
    'producers': NO_TIERS8('Rivesaltes'),
}
C['fr-bergerac'] = {
    'checked': '2026-12-26', 'wine': 'Bergerac (red, dry white and rosé)', 'colour': 'Red, dry white and rosé', 'grape': 'Merlot, Cabernet Sauvignon, Sauvignon Blanc',
    'say': [{'text': 'Bergerac', 'ipa': '/bɛʁ.ʒə.ʁak/ (French)', 'easy': 'behr-zhuh-RAHK', 'src': [FRW('Bergerac')]}],
    'taste': {'text': 'Reds combine red berry notes (strawberry, raspberry, cherry) with cassis and spice; dry whites show citrus, boxwood, ripe pear and acacia; rosés range from pale blush to deeper berry-fruited styles.', 'src': [t5fr4.INAO_BER]},
    'style': {'text': 'Principal Dordogne South-West appellation producing supple Bordeaux-variety reds, lively dry whites and dry-to-off-dry rosés.', 'src': [t5fr4.INAO_BER]},
    'grapes': {'text': 'Reds and rosés blend Merlot, Cabernet Sauvignon, Cabernet Franc and Côt (Malbec); dry whites blend Sauvignon Blanc, Sémillon and Muscadelle (at least two main varieties making ≥50%).', 'src': [t5fr4.INAO_BER]},
    'levels': {'text': 'Regional AOC Bergerac (decree of 11 September 1936) for dry red, white and rosé; fuller aged reds and sweet whites sit under separate AOC Côtes de Bergerac and enclave sweet AOCs such as Monbazillac.', 'src': [t5fr4.INAO_BER]},
    'area': {'text': 'Hillsides along the Dordogne valley in Périgord Pourpre under an ocean-tempered climate transitioning inland from Saint-Méard-de-Gurçon to Lalinde and Issigeac.', 'src': [t5fr4.INAO_BER]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Bergerac'), 'age': NO_AGE9('Bergerac'),
    'food': {'text': 'INAO pairs Bergerac reds with duck, dry whites with river fish, and rosés with summer grills.', 'src': [t5fr4.INAO_BER]}, 'foods': ['poultry', 'seafood'],
    'try': [{'id': 'fr-monbazillac', 'why': 'Botrytised sweet white enclave on Bergerac’s left bank'}, {'id': 'fr-bordeaux', 'why': 'Immediate western neighbour sharing the same grape family'}, {'id': 'fr-cahors', 'why': 'Inland South-West neighbour focused on Malbec'}],
    'producers': NO_TIERS8('Bergerac'),
}
C['fr-entre-deux-mers'] = {
    'checked': '2026-12-26', 'wine': 'Entre-deux-Mers (dry white)', 'colour': 'Dry white', 'grape': 'Sauvignon Blanc, Sémillon, Muscadelle',
    'say': [{'text': 'Entre-deux-Mers', 'na': 'The checked dictionary pages show no full pronunciation for this hyphenated name.', 'src': [t5fr4.INAO_EDM]}],
    'taste': NA('Not available: the checked INAO Entre-deux-Mers summary confirms dry white style without listing specific aroma descriptors.'),
    'style': {'text': 'Historic Bordeaux dry white appellation defined since 1937 for crisp, aromatic still dry whites.', 'src': [t5fr4.INAO_EDM, t5fr4.INAO_EDMR]},
    'grapes': {'text': 'Sauvignon Blanc, Sauvignon Gris, Sémillon and Muscadelle lead the blend, with Colombard, Ugni Blanc, Mauzac and Merlot Blanc also permitted.', 'src': [t5fr4.INAO_EDM]},
    'levels': {'text': 'AOC Entre-deux-Mers (decree of 31 July 1937); the sub-designation Entre-deux-Mers-Haut-Benauge was recognised on the same date.', 'src': [t5fr4.INAO_EDM, t5fr4.INAO_EDMR]},
    'area': {'text': 'The rolling hills between the tidal Garonne and Dordogne rivers in central Gironde, east and southeast of Bordeaux.', 'src': [t5fr4.INAO_EDM]},
    'temp': WHITE_TEMP, 'glass': WHITE_GLASS, 'decant': NO_DEC9('Entre-deux-Mers'), 'age': NO_AGE9('Entre-deux-Mers'),
    'food': NA('Not available: the checked INAO Entre-deux-Mers summary names no specific dish pairings.'), 'foods': [],
    'try': [{'id': 'fr-graves', 'why': 'Left-bank Bordeaux white and red neighbour across the Garonne'}, {'id': 'fr-pessac-leognan', 'why': 'Age-worthy dry Sauvignon-Sémillon whites on gravel'}, {'id': 'fr-bergerac', 'why': 'Upstream Dordogne neighbour sharing the same white grapes'}],
    'producers': NO_TIERS8('Entre-deux-Mers'),
}
C['fr-ajaccio'] = {
    'checked': '2026-12-26', 'wine': 'Ajaccio (red, rosé and white)', 'colour': 'Red, rosé and white', 'grape': 'Sciaccarello, Vermentino, Grenache',
    'say': [{'text': 'Ajaccio', 'ipa': '/a.ʒak.sjo/ (French)', 'easy': 'ah-zhahk-SYOH', 'src': [FRW('Ajaccio')]}],
    'taste': {'text': 'Sciaccarello-led reds and rosés show pepper, spice, almond and cassis on a fine, lightly tannic palate; Vermentino whites are pale gold, floral and mineral.', 'src': [t5fr4.INAO_AJA]},
    'style': {'text': 'Small-volume maritime Corsican appellation (~8,000 hl/year) famed for aromatic, peppery Sciaccarello reds and rosés alongside crisp Vermentino whites.', 'src': [t5fr4.INAO_AJA]},
    'grapes': {'text': 'Reds and rosés are anchored by indigenous Sciaccarello (with Grenache, Niellucciu, Cinsault and Carignan); whites require at least 80% Vermentino.', 'src': [t5fr4.INAO_AJA]},
    'levels': {'text': 'Standalone AOC Ajaccio recognised by decree of 3 April 1984 (initially recognised within Vin de Corse in 1971/1972) for red, rosé and white wines.', 'src': [t5fr4.INAO_AJA]},
    'area': {'text': '36 communes on granitic hillsides along western Corsica from the Gulf of Porto to Sartène, under a sunny maritime Mediterranean climate with moderate rainfall.', 'src': [t5fr4.INAO_AJA]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Ajaccio'), 'age': NO_AGE9('Ajaccio'),
    'food': NA('Not available: the checked INAO Ajaccio product sheet names no specific dish pairings.'), 'foods': [],
    'try': [{'id': 'fr-patrimonio', 'why': 'Northern Corsican limestone benchmark led by Niellucciu and Vermentino'}, {'id': 'fr-corse', 'why': 'Island-wide Corsican appellation covering coastal and eastern plains'}, {'id': 'it-vermentino-di-gallura', 'why': 'Granite-soil Vermentino across the strait in northern Sardinia'}],
    'producers': NO_TIERS8('Ajaccio'),
}

# Tier 5, fourth list, group 16 (26 Dec 2026): nine Italian DOC/DOCG appellations
import t5_italy4 as t5it4

C['it-maremma-toscana'] = {
    'checked': '2026-12-26', 'wine': 'Maremma Toscana DOC (white, red, rosé, sparkling and sweet)', 'colour': 'White, red, rosé, sparkling and sweet', 'grape': 'Vermentino, Sangiovese, Ciliegiolo',
    'say': [{'text': 'Maremma Toscana', 'na': 'The checked official source gives no pronunciation for this Italian appellation name.', 'src': [t5it4.MASAF_MAR]}],
    'taste': {'text': 'Maremma Toscana Bianco is straw yellow with a fine, delicate aroma and a dry or off-dry, harmonious palate; the wider DOC spans crisp coastal Vermentino whites, berry-fruited coastal reds, rosés, sparkling wines and traditional Vin Santo.', 'src': [t5it4.MASAF_MAR]},
    'style': {'text': 'Broad southern Tuscan coastal DOC covering still Bianco, Rosso and Rosato alongside Spumante, Passito, Vendemmia Tardiva, Novello, Vin Santo and single-varietal bottlings.', 'src': [t5it4.MASAF_MAR]},
    'grapes': {'text': 'Permits Tuscan and international varietals including Vermentino, Ansonica, Trebbiano, Chardonnay, Sauvignon and Viognier for whites, and Sangiovese, Ciliegiolo, Alicante, Canaiolo, Cabernet Sauvignon, Merlot and Syrah for reds.', 'src': [t5it4.MASAF_MAR]},
    'levels': {'text': 'Maremma Toscana DOC (elevated from 1995 IGT by Ministerial Decree of 30 September 2011; minimum 10.5% alcohol for Bianco).', 'src': [t5it4.MASAF_MAR]},
    'area': {'text': 'The entire administrative territory of the Province of Grosseto across coastal and hillside southern Tuscany.', 'src': [t5it4.MASAF_MAR]},
    'temp': MIX_TEMP5, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Maremma Toscana'), 'age': NO_AGE9('Maremma Toscana'),
    'food': NA('Not available: the checked MASAF Maremma Toscana DOC regulation names no specific dish pairings.'), 'foods': [],
    'try': [{'id': 'it-morellino-di-scansano', 'why': 'Sangiovese-led coastal DOCG nestled inside the Province of Grosseto'}, {'id': 'it-bolgheri', 'why': 'Coastal Tuscan neighbour to the north known for Bordeaux varieties and Vermentino'}, {'id': 'it-montecucco', 'why': 'Inland Grosseto hills neighbour on the slopes of Monte Amiata'}],
    'producers': NO_TIERS8('Maremma Toscana'),
}
C['it-carema'] = {
    'checked': '2026-12-26', 'wine': 'Carema DOC (mountain Nebbiolo red)', 'colour': 'Red', 'grape': 'Nebbiolo',
    'say': [{'text': 'Carema', 'na': 'The checked official source gives no pronunciation for this Piedmont village name.', 'src': [t5it4.MASAF_CAR]}],
    'taste': NA('Not available: the checked MASAF Carema DOC regulation summary does not list detailed aroma descriptors beyond dry Nebbiolo red styles.'),
    'style': {'text': 'High-altitude, finely structured dry mountain red made from Nebbiolo on terraced Alpine slopes, released as Carema and longer-aged Carema Riserva.', 'src': [t5it4.MASAF_CAR]},
    'grapes': {'text': 'At least 85% Nebbiolo, with up to 15% other non-aromatic red grape varieties authorised in Piedmont.', 'src': [t5it4.MASAF_CAR]},
    'levels': {'text': 'Carema DOC (D.P.R. 9 July 1967): Carema and Carema Riserva (minimum 36 months ageing from 1 November after harvest, including at least 12 months in wood; maximum yield 8 t/ha / 5,600 L/ha).', 'src': [t5it4.MASAF_CAR]},
    'area': {'text': 'Steep glacial-moraine terraces above the Dora Baltea valley at Piedmont’s northern border with Valle d’Aosta, trained on pergolas supported by dry-stone walls and stone pillars (topion).', 'src': [t5it4.MASAF_CAR]},
    'temp': RED_TEMP, 'glass': RED_GLASS, 'decant': NO_DEC9('Carema'), 'age': NO_AGE9('Carema'),
    'food': NA('Not available: the checked MASAF Carema DOC regulation names no specific dish pairings.'), 'foods': [],
    'try': [{'id': 'it-gattinara', 'why': 'Northern Piedmont volcanic-soil Nebbiolo DOCG to the east'}, {'id': 'it-lessona', 'why': 'Small Alto Piemonte Nebbiolo DOC on acidic marine sands'}, {'id': 'it-valle-d-aosta', 'why': 'Immediate Alpine neighbour just upstream along the Dora Baltea'}],
    'producers': NO_TIERS8('Carema'),
}
C['it-erbaluce-di-caluso'] = {
    'checked': '2026-12-26', 'wine': 'Erbaluce di Caluso DOCG (dry white, sparkling and Passito)', 'colour': 'White, sparkling and sweet', 'grape': 'Erbaluce',
    'say': [{'text': 'Erbaluce di Caluso', 'na': 'The checked official source gives no pronunciation for this Piedmont appellation name.', 'src': [t5it4.MASAF_ERB]}],
    'taste': NA('Not available: the checked MASAF Erbaluce di Caluso DOCG summary confirms crisp still, sparkling and sweet Passito styles without listing specific aroma notes.'),
    'style': {'text': 'Three distinct expressions of a single high-acid indigenous Piedmont white grape: dry still Erbaluce di Caluso, sparkling Spumante and traditional dried-grape sweet Caluso Passito.', 'src': [t5it4.MASAF_ERB]},
    'grapes': {'text': '100% Erbaluce, an indigenous white grape of northern Piedmont.', 'src': [t5it4.MASAF_ERB]},
    'levels': {'text': 'Erbaluce di Caluso o Caluso DOCG (DOC by D.P.R. 9 July 1967; elevated to DOCG by D.M. 8 October 2010): still dry white, Spumante and Caluso Passito.', 'src': [t5it4.MASAF_ERB]},
    'area': {'text': 'Glacial moraine hills of the Canavese amphitheatre around Caluso north of Turin in Piedmont.', 'src': [t5it4.MASAF_ERB]},
    'temp': MIX_TEMP5, 'glass': WHITE_GLASS, 'decant': NO_DEC9('Erbaluce di Caluso'), 'age': NO_AGE9('Erbaluce di Caluso'),
    'food': NA('Not available: the checked MASAF Erbaluce di Caluso DOCG regulation names no specific dish pairings.'), 'foods': [],
    'try': [{'id': 'it-canavese', 'why': 'Surrounding Canavese DOC covering local reds, rosés and whites'}, {'id': 'it-gavi', 'why': 'Southern Piedmont’s benchmark crisp indigenous white DOCG from Cortese'}, {'id': 'it-carema', 'why': 'Northern Canavese Alpine neighbour focused on terraced Nebbiolo'}],
    'producers': NO_TIERS8('Erbaluce di Caluso'),
}
C['it-lessini-durello'] = {
    'checked': '2026-12-26', 'wine': 'Lessini Durello DOC (volcanic sparkling white)', 'colour': 'Sparkling white', 'grape': 'Durella, Chardonnay, Pinot Nero',
    'say': [{'text': 'Lessini Durello', 'na': 'The checked official source gives no pronunciation for this Veneto appellation name.', 'src': [t5it4.MASAF_LES]}],
    'taste': {'text': 'High natural acidity from thick-skinned Durella grapes with crisp, flinty mineral notes linked to volcanic soils and diurnal mountain swings.', 'src': [t5it4.MASAF_LES]},
    'style': {'text': 'Dedicated Veneto mountain sparkling white DOC made both by tank fermentation (Spumante) and by traditional bottle fermentation with extended lees ageing (Spumante Riserva).', 'src': [t5it4.MASAF_LES]},
    'grapes': {'text': 'At least 85% Durella (documented in the Lessini hills since 1290), with up to 15% Chardonnay, Garganega, Pinot Bianco and/or Pinot Nero.', 'src': [t5it4.MASAF_LES]},
    'levels': {'text': 'Lessini Durello o Durello Lessini DOC (first recognised inside DOC Lessini e Durello by D.M. 25 June 1987): Spumante (autoclave/tank method) and Spumante Riserva (Metodo Classico bottle-fermented, minimum 36 months on lees).', 'src': [t5it4.MASAF_LES]},
    'area': {'text': 'Volcanic slopes of the Monti Lessini hills straddling the provinces of Verona and Vicenza in western Veneto.', 'src': [t5it4.MASAF_LES]},
    'temp': SPARK_TEMP, 'glass': {'text': 'General guide for sparkling wine: a narrow glass such as a flute, which keeps the bubbles and aromas longer.', 'general': True, 'src': [BIVB_GLASS]}, 'decant': NO_DEC9('Lessini Durello'), 'age': NO_AGE9('Lessini Durello'),
    'food': NA('Not available: the checked MASAF Lessini Durello DOC regulation names no specific dish pairings.'), 'foods': [],
    'try': [{'id': 'it-soave', 'why': 'Adjacent volcanic-soil Verona white DOC led by Garganega'}, {'id': 'it-trento', 'why': 'Alpine Metodo Classico sparkling neighbour to the north'}, {'id': 'it-franciacorta', 'why': 'Lombardy’s bottle-fermented sparkling DOCG to the west'}],
    'producers': NO_TIERS8('Lessini Durello'),
}
C['it-carso'] = {
    'checked': '2026-12-26', 'wine': 'Carso / Carso-Kras DOC (karst whites and Terrano reds)', 'colour': 'White and red', 'grape': 'Vitovska, Malvasia Istriana, Terrano',
    'say': [{'text': 'Carso', 'na': 'The checked official source gives no pronunciation for this Friuli-Venezia Giulia appellation name.', 'src': [t5it4.MASAF_KRA]}],
    'taste': {'text': 'Terrano reds show intense ruby colour with violet reflections, a vinous aroma and a dry palate with lively natural acidity (minimum 6.0 g/L); local Vitovska and Malvasia Istriana lead crisp karst whites.', 'src': [t5it4.MASAF_KRA]},
    'style': {'text': 'Limestone-karst coastal DOC spanning aromatic and crisp dry whites alongside brisk, high-acid Terrano-led reds.', 'src': [t5it4.MASAF_KRA]},
    'grapes': {'text': 'Seven permitted white varieties (Vitovska, Malvasia Istriana, Chardonnay, Sauvignon, Pinot Grigio, Glera, Traminer) and five red varieties (Terrano, Refosco dal Peduncolo Rosso, Merlot, Cabernet Franc, Cabernet Sauvignon); varietals require at least 85% and Rosso at least 70% Terrano.', 'src': [t5it4.MASAF_KRA]},
    'levels': {'text': 'Carso o Carso-Kras DOC (D.P.R. 17 July 1985), including the Carso Classico subzone covering Trieste, Duino-Aurisina, Monrupino and Sgonico.', 'src': [t5it4.MASAF_KRA]},
    'area': {'text': 'Rocky limestone-karst plateau in the provinces of Trieste and Gorizia (Friuli-Venezia Giulia) bordering Slovenia above the Adriatic.', 'src': [t5it4.MASAF_KRA]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Carso'), 'age': NO_AGE9('Carso'),
    'food': NA('Not available: the checked MASAF Carso DOC regulation names no specific dish pairings.'), 'foods': [],
    'try': [{'id': 'it-collio-goriziano', 'why': 'Neighbouring Friulian hillside DOC across the Isonzo plain'}, {'id': 'it-friuli-colli-orientali', 'why': 'Friulian foothills DOC for indigenous whites and Refosco'}, {'id': 'si-kras', 'why': 'Cross-border Slovenian continuation of the same karst plateau and Teran tradition'}],
    'producers': NO_TIERS8('Carso'),
}
C['it-conero'] = {
    'checked': '2026-12-26', 'wine': 'Cònero DOCG (coastal Montepulciano Riserva)', 'colour': 'Red', 'grape': 'Montepulciano, Sangiovese',
    'say': [{'text': 'Cònero', 'na': 'The checked official source gives no pronunciation for this Marche headland name.', 'src': [t5it4.MASAF_CON]}],
    'taste': {'text': 'Ruby red, vinous, dry and full-bodied Montepulciano-based Riserva from calcareous coastal slopes.', 'src': [t5it4.MASAF_CON]},
    'style': {'text': 'Structured, aged coastal red Riserva — the standalone DOCG top tier carved out above Rosso Conero DOC.', 'src': [t5it4.MASAF_CON]},
    'grapes': {'text': 'At least 85% Montepulciano, with up to 15% Sangiovese.', 'src': [t5it4.MASAF_CON]},
    'levels': {'text': 'Cònero DOCG (elevated from Rosso Conero DOC by D.M. 1 September 2004; minimum 12.5% total alcohol, Riserva ageing required).', 'src': [t5it4.MASAF_CON]},
    'area': {'text': 'White calcareous-marl slopes around the 572 m Monte Conero promontory overlooking the Adriatic in Marche (70% of vineyards at 20–140 m, 80% southwest-facing, ~775 mm annual rainfall).', 'src': [t5it4.MASAF_CON]},
    'temp': RED_TEMP, 'glass': RED_GLASS, 'decant': NO_DEC9('Cònero'), 'age': NO_AGE9('Cònero'),
    'food': NA('Not available: the checked MASAF Cònero DOCG regulation names no specific dish pairings.'), 'foods': [],
    'try': [{'id': 'it-rosso-conero', 'why': 'Sister DOC sharing the Monte Conero slopes for younger Montepulciano reds'}, {'id': 'it-verdicchio-dei-castelli-di-jesi', 'why': 'Marche’s flagship inland white DOC just west of Ancona'}, {'id': 'it-montepulciano-d-abruzzo', 'why': 'Adriatic Montepulciano benchmark further south in Abruzzo'}],
    'producers': NO_TIERS8('Cònero'),
}
C['it-cesanese-del-piglio'] = {
    'checked': '2026-12-26', 'wine': 'Cesanese del Piglio DOCG (Lazio red)', 'colour': 'Red', 'grape': 'Cesanese di Affile, Cesanese Comune',
    'say': [{'text': 'Cesanese del Piglio', 'na': 'The checked official source gives no pronunciation for this Lazio appellation name.', 'src': [t5it4.MASAF_CES]}],
    'taste': {'text': 'Ruby red with violet highlights, intense floral, berry and drupe-fruit aromas, and a dry, harmonious, full-bodied palate.', 'src': [t5it4.MASAF_CES]},
    'style': {'text': 'Lazio’s flagship indigenous dry red DOCG, produced as Cesanese del Piglio (o Piglio), Superiore and aged Superiore Riserva.', 'src': [t5it4.MASAF_CES]},
    'grapes': {'text': 'At least 90% Cesanese di Affile and/or Cesanese Comune, with up to 10% other authorised Lazio grape varieties.', 'src': [t5it4.MASAF_CES]},
    'levels': {'text': 'Cesanese del Piglio o Piglio DOCG (DOC by D.P.R. 29 May 1973; elevated to DOCG by D.M. 1 August 2008): base, Superiore and Superiore Riserva (minimum 12.5% alcohol).', 'src': [t5it4.MASAF_CES]},
    'area': {'text': 'Hillsides around Piglio and neighbouring Frosinone communes southeast of Rome in southern Lazio.', 'src': [t5it4.MASAF_CES]},
    'temp': RED_TEMP, 'glass': RED_GLASS, 'decant': NO_DEC9('Cesanese del Piglio'), 'age': NO_AGE9('Cesanese del Piglio'),
    'food': NA('Not available: the checked MASAF Cesanese del Piglio DOCG regulation names no specific dish pairings.'), 'foods': [],
    'try': [{'id': 'it-cesanese-di-affile', 'why': 'Neighbouring hilltop DOC devoted to the same indigenous Cesanese grape'}, {'id': 'it-frascati-superiore', 'why': 'Lazio’s historic volcanic white DOCG closer to Rome'}, {'id': 'it-lazio', 'why': 'Broader regional IGT spanning Lazio’s volcanic and Apennine hills'}],
    'producers': NO_TIERS8('Cesanese del Piglio'),
}
C['it-falanghina-del-sannio'] = {
    'checked': '2026-12-26', 'wine': 'Falanghina del Sannio DOC (dry white, sparkling and sweet)', 'colour': 'White, sparkling and sweet', 'grape': 'Falanghina',
    'say': [{'text': 'Falanghina del Sannio', 'na': 'The checked official source gives no pronunciation for this Campania appellation name.', 'src': [t5it4.MASAF_FAL]}],
    'taste': {'text': 'Straw yellow with fine floral and fruity aromas and a dry, fresh, balanced palate.', 'src': [t5it4.MASAF_FAL]},
    'style': {'text': 'Dedicated southern Italian white DOC led by crisp dry Falanghina, alongside Spumante, bottle-fermented Spumante Metodo Classico, Vendemmia Tardiva and sweet Passito.', 'src': [t5it4.MASAF_FAL]},
    'grapes': {'text': 'Falanghina (indigenous Campanian white grape).', 'src': [t5it4.MASAF_FAL]},
    'levels': {'text': 'Falanghina del Sannio DOC (D.M. 30 September 2011; minimum 11% alcohol, 11.5% for subzones such as Taburno, delimited 1986; Metodo Classico minimum 12 months on lees; Passito minimum 16% potential alcohol).', 'src': [t5it4.MASAF_FAL]},
    'area': {'text': 'Hills of the Province of Benevento in inland Campania, including historic subzones such as Taburno.', 'src': [t5it4.MASAF_FAL]},
    'temp': MIX_TEMP5, 'glass': WHITE_GLASS, 'decant': NO_DEC9('Falanghina del Sannio'), 'age': NO_AGE9('Falanghina del Sannio'),
    'food': NA('Not available: the checked MASAF Falanghina del Sannio DOC regulation names no specific dish pairings.'), 'foods': [],
    'try': [{'id': 'it-greco-di-tufo', 'why': 'Campanian inland white DOCG just south in Irpinia'}, {'id': 'it-fiano-di-avellino', 'why': 'Aromatic Campanian white DOCG from neighbouring Avellino hills'}, {'id': 'it-aglianico-del-taburno', 'why': 'Red DOCG sharing the Taburno slopes of Benevento'}],
    'producers': NO_TIERS8('Falanghina del Sannio'),
}
C['it-ciro'] = {
    'checked': '2026-12-26', 'wine': 'Cirò DOC (Gaglioppo red and rosé; Greco Bianco white)', 'colour': 'Red, rosé and white', 'grape': 'Gaglioppo, Greco Bianco',
    'say': [{'text': 'Cirò', 'na': 'The checked official source gives no pronunciation for this Calabrian town name.', 'src': [t5it4.MASAF_CIR]}],
    'taste': NA('Not available: the checked MASAF Cirò DOC regulation summary confirms Gaglioppo red/rosé and Greco Bianco white styles without listing specific aroma descriptors.'),
    'style': {'text': 'Calabria’s historic Ionian-coast DOC spanning savoury Gaglioppo reds (including Classico, Superiore and Riserva), dry Gaglioppo Rosato and crisp Greco Bianco whites.', 'src': [t5it4.MASAF_CIR]},
    'grapes': {'text': 'Rosso and Rosato require at least 80% Gaglioppo (with up to 10% combined Barbera, Cabernet Franc, Cabernet Sauvignon, Sangiovese and Merlot); Bianco requires at least 80% Greco Bianco.', 'src': [t5it4.MASAF_CIR]},
    'levels': {'text': 'Cirò DOC (D.P.R. 2 April 1969): Bianco, Rosato, Rosso, Rosso Classico, Rosso Superiore, Rosso Classico Superiore and Rosso Classico Superiore Riserva (Rosso released from 1 June following harvest).', 'src': [t5it4.MASAF_CIR]},
    'area': {'text': 'Coastal hills and plains of Cirò, Cirò Marina and adjoining communes in the Province of Crotone on Calabria’s Ionian coast.', 'src': [t5it4.MASAF_CIR]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Cirò'), 'age': NO_AGE9('Cirò'),
    'food': NA('Not available: the checked MASAF Cirò DOC regulation names no specific dish pairings.'), 'foods': [],
    'try': [{'id': 'it-taurasi', 'why': 'Southern Italian age-worthy red DOCG from Campania’s Aglianico'}, {'id': 'it-aglianico-del-vulture', 'why': 'Volcanic southern Italian red from Basilicata’s Monte Vulture'}, {'id': 'it-etna', 'why': 'Volcanic Sicilian DOC with pale-coloured, structured indigenous reds'}],
    'producers': NO_TIERS8('Cirò'),
}

# Tier 5, fourth list, group 17 (26 Dec 2026): nine Iberian DOC/DOP appellations
import t5_iberia4 as t5ib4

C['es-vinos-de-madrid'] = {
    'checked': '2026-12-26', 'wine': 'Vinos de Madrid DOP (red, white, rosé and sparkling)', 'colour': 'Red, white, rosé and sparkling', 'grape': 'Garnacha Tinta, Tempranillo, Malvar',
    'say': [{'text': 'Vinos de Madrid', 'na': 'The checked official source gives no pronunciation for this Spanish appellation name.', 'src': [t5ib4.MAD_BOE]}],
    'taste': NA('Not available: the checked BOE Vinos de Madrid regulation establishes styles and subzones without listing specific aroma descriptors.'),
    'style': {'text': 'Diverse central Spanish DOP spanning dry reds (young to oak-aged), fresh whites, rosés and sparkling wines across four subzones around Madrid.', 'src': [t5ib4.MAD_BOE]},
    'grapes': {'text': 'Preferred red varieties are Garnacha Tinta (Navalcarnero, San Martín de Valdeiglesias, El Molar) and Tempranillo / Tinto Fino (Arganda); preferred whites are Malvar and Albillo Real, with Airén, Viura, Parellada, Torrontés, Moscatel, Cabernet Sauvignon, Merlot and Syrah also authorised.', 'src': [t5ib4.MAD_BOE]},
    'levels': {'text': 'D.O.P. Vinos de Madrid (ratified by Orden of 19 November 1990) across four subzones: Arganda, Navalcarnero, San Martín de Valdeiglesias and El Molar.', 'src': [t5ib4.MAD_BOE]},
    'area': {'text': 'Four subzones surrounding the Comunidad de Madrid, spanning river terraces in Arganda to higher granite foothills in San Martín de Valdeiglesias.', 'src': [t5ib4.MAD_BOE]},
    'temp': MIX_TEMP5, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Vinos de Madrid'), 'age': NO_AGE9('Vinos de Madrid'),
    'food': NA('Not available: the checked BOE Vinos de Madrid regulation names no specific dish pairings.'), 'foods': [],
    'try': [{'id': 'es-mentrida', 'why': 'Immediate western neighbour in Toledo sharing old-vine Garnacha'}, {'id': 'es-cebreros', 'why': 'High-altitude Sierra de Gredos Garnacha and Albillo Real neighbour'}, {'id': 'es-la-mancha', 'why': 'Vast central plateau neighbour to the south'}],
    'producers': NO_TIERS8('Vinos de Madrid'),
}
C['es-costers-del-segre'] = {
    'checked': '2026-12-26', 'wine': 'Costers del Segre DOP (red, white, rosé and sparkling)', 'colour': 'Red, white, rosé and sparkling', 'grape': 'Garnatxa Negra, Tempranillo, Macabeu',
    'say': [{'text': 'Costers del Segre', 'na': 'The checked official source gives no pronunciation for this Catalan appellation name.', 'src': [t5ib4.COS_BOE]}],
    'taste': NA('Not available: the checked BOE Costers del Segre regulation defines subzones and varieties without listing specific tasting notes.'),
    'style': {'text': 'Continental Catalan mosaic DOP producing dry reds, whites, rosés and sparkling wines from both indigenous Catalan grapes and international varieties.', 'src': [t5ib4.COS_BOE]},
    'grapes': {'text': 'Reds include Garnatxa Negra, Ull de Llebre (Tempranillo), Trepat, Monastrell, Cabernet Sauvignon, Merlot, Syrah, Pinot Noir and Cabernet Franc; whites include Macabeu, Xarel·lo, Parellada, Garnatxa Blanca, Chardonnay, Sauvignon Blanc and Riesling.', 'src': [t5ib4.COS_BOE]},
    'levels': {'text': 'D.O.P. Costers del Segre (founded 1986, ratified 1988) covering scattered subzones across Lleida province including Raimat, Artesa, Valls del Riu Corb, Les Garrigues, Pallars Jussà and Segrià.', 'src': [t5ib4.COS_BOE]},
    'area': {'text': 'Dispersed continental calcareous slopes across the province of Lleida in western Catalonia, from the Segre basin to the Pyrenean foothills.', 'src': [t5ib4.COS_BOE]},
    'temp': MIX_TEMP5, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Costers del Segre'), 'age': NO_AGE9('Costers del Segre'),
    'food': NA('Not available: the checked BOE Costers del Segre regulation names no specific dish pairings.'), 'foods': [],
    'try': [{'id': 'es-somontano', 'why': 'Aragonese Pyrenean-foothill neighbour immediately west'}, {'id': 'es-priorat', 'why': 'Southern Catalan slate-slope Garnatxa and Carinyena benchmark'}, {'id': 'es-penedes', 'why': 'Coastal Catalan neighbour sharing Macabeu, Xarel·lo and Parellada'}],
    'producers': NO_TIERS8('Costers del Segre'),
}
C['es-bizkaiko-txakolina'] = {
    'checked': '2026-12-26', 'wine': 'Bizkaiko Txakolina DOP (Atlantic white, rosé and red)', 'colour': 'Mostly white; also rosé and red', 'grape': 'Hondarrabi Zuri, Hondarrabi Beltza',
    'say': [{'text': 'Bizkaiko Txakolina', 'na': 'The checked official source gives no pronunciation for this Basque appellation name.', 'src': [t5ib4.BIZ_BOE]}],
    'taste': NA('Not available: the checked BOE Bizkaiko Txakolina ratification order does not list detailed aroma descriptors beyond crisp Atlantic white, Ojo de Gallo rosé and young red styles.'),
    'style': {'text': 'Crisp, high-acid Atlantic Basque white wine (including barrel-fermented styles) alongside smaller volumes of pale Ojo de Gallo rosé and light, herbaceous red.', 'src': [t5ib4.BIZ_BOE]},
    'grapes': {'text': 'Recommended indigenous varieties are Hondarrabi Zuri (Ondarrabi Zuri) for whites and Hondarrabi Beltza for rosés and reds, alongside authorised Petit Courbu (Hondarrabi Zuri Zerratia), Folle Blanche, Gros Manseng, Petit Manseng, Sauvignon Blanc, Riesling and Chardonnay.', 'src': [t5ib4.BIZ_BOE]},
    'levels': {'text': 'D.O.P. Bizkaiko Txakolina / Chacolí de Bizkaia (recognised 1 March 1994, ratified by BOE Orden of 2 November 1994).', 'src': [t5ib4.BIZ_BOE]},
    'area': {'text': 'Humid, temperate Atlantic mid-slopes across the province of Bizkaia in the Basque Country, on shallow clay-loam soils over limestone and marl.', 'src': [t5ib4.BIZ_BOE]},
    'temp': WHITE_TEMP, 'glass': WHITE_GLASS, 'decant': NO_DEC9('Bizkaiko Txakolina'), 'age': NO_AGE9('Bizkaiko Txakolina'),
    'food': NA('Not available: the checked BOE Bizkaiko Txakolina order names no specific dish pairings.'), 'foods': [],
    'try': [{'id': 'es-getariako-txakolina', 'why': 'Coastal Gipuzkoa neighbour for spritzy Hondarrabi Zuri whites'}, {'id': 'es-arabako-txakolina', 'why': 'Inland Basque Txakoli appellation to the south'}, {'id': 'es-rias-baixas', 'why': 'Atlantic Galician benchmark for crisp coastal white wine'}],
    'producers': NO_TIERS8('Bizkaiko Txakolina'),
}
C['es-cigales'] = {
    'checked': '2026-12-26', 'wine': 'Cigales DOP (rosado/clarete, red, white and sparkling)', 'colour': 'Rosé, red, white and sparkling', 'grape': 'Tempranillo, Garnacha Tinta, Verdejo',
    'say': [{'text': 'Cigales', 'na': 'The checked official source gives no pronunciation for this Castilian appellation name.', 'src': [t5ib4.CIG_BOE]}],
    'taste': {'text': 'Rosados and claretes range from violet-pink to strawberry, salmon and onion-skin with a fresh, light, balanced palate; oak-aged reds show fruit alongside toasted, spicy, balsamic and mineral notes.', 'src': [t5ib4.CIG_MAPA]},
    'style': {'text': 'Castilla y León DOP historically centred on fresh rosados/claretes, now equally noted for oak-aged Tempranillo reds alongside whites and quality sparkling wines.', 'src': [t5ib4.CIG_MAPA]},
    'grapes': {'text': 'Tempranillo (Tinta del País) and Garnacha Tinta lead reds and rosados (with Cabernet Sauvignon, Merlot and Syrah also permitted); whites draw on Verdejo, Albillo Mayor and Sauvignon Blanc.', 'src': [t5ib4.CIG_MAPA]},
    'levels': {'text': 'D.O.P. Cigales (Orden of 9 March 1991): Rosado/Clarete, Blanco, Tinto (Joven, Roble, Crianza, Reserva, Gran Reserva) and Espumoso de Calidad; max yields 7,000 kg/ha (reds) and 9,000 kg/ha (whites, rosados, sparkling).', 'src': [t5ib4.CIG_BOE, t5ib4.CIG_MAPA]},
    'area': {'text': 'Pisuerga river valley straddling Valladolid and Palencia in Castilla y León under an extreme continental climate (mean 10.5–12.5 °C, swings from −6 °C to 40 °C) on alkaline soils (~pH 8.1).', 'src': [t5ib4.CIG_MAPA]},
    'temp': MIX_TEMP5, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Cigales'), 'age': NO_AGE9('Cigales'),
    'food': NA('Not available: the checked MAPA Cigales Pliego de Condiciones names no specific dish pairings.'), 'foods': [],
    'try': [{'id': 'es-ribera-del-duero', 'why': 'High-plateau Tempranillo red neighbour to the east'}, {'id': 'es-toro', 'why': 'Structured Tinta de Toro neighbour to the southwest'}, {'id': 'es-rueda', 'why': 'Immediate southern Valladolid neighbour famous for Verdejo whites'}],
    'producers': NO_TIERS8('Cigales'),
}
C['es-arribes'] = {
    'checked': '2026-12-26', 'wine': 'Arribes DOP (Juan García reds, rosés and whites)', 'colour': 'Red, rosé and white', 'grape': 'Juan García, Rufete, Malvasía Castellana',
    'say': [{'text': 'Arribes', 'na': 'The checked official source gives no pronunciation for this Castilian appellation name.', 'src': [t5ib4.ARR_BOE]}],
    'taste': NA('Not available: the checked BOE Arribes recognition resolution confirms dry red, rosé and white styles without listing specific aroma descriptors.'),
    'style': {'text': 'Small-production Duero-canyon DOP preserving rare indigenous red and white grapes in young and oak-aged dry styles.', 'src': [t5ib4.ARR_BOE]},
    'grapes': {'text': 'Anchored by indigenous Juan García (Mouratón) alongside Rufete, Bruñal, Tempranillo, Mencía, Garnacha Tinta and Syrah for reds, and Malvasía Castellana, Verdejo, Albillo Real and Albillo Mayor for whites.', 'src': [t5ib4.ARR_BOE]},
    'levels': {'text': 'D.O.P. Arribes (recognised by Orden AYG/1264/2007 of 11 July 2007, published in BOE-A-2008-9914).', 'src': [t5ib4.ARR_BOE]},
    'area': {'text': 'Steep granite valleys and penillanura along the River Duero canyons on the Portuguese border across southwestern Zamora and northwestern Salamanca.', 'src': [t5ib4.ARR_BOE]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Arribes'), 'age': NO_AGE9('Arribes'),
    'food': NA('Not available: the checked BOE Arribes resolution names no specific dish pairings.'), 'foods': [],
    'try': [{'id': 'es-toro', 'why': 'Upstream Zamora red appellation along the Duero'}, {'id': 'es-sierra-de-salamanca', 'why': 'Mountain Salamanca neighbour devoted to indigenous Rufete'}, {'id': 'pt-douro', 'why': 'Immediate cross-border Portuguese continuation of the Duero/Douro canyon'}],
    'producers': NO_TIERS8('Arribes'),
}
C['es-binissalem'] = {
    'checked': '2026-12-26', 'wine': 'Binissalem DOP (Mallorcan red, white, rosé and sparkling)', 'colour': 'Red, white, rosé and sparkling', 'grape': 'Manto Negro, Moll, Moscatel',
    'say': [{'text': 'Binissalem', 'na': 'The checked official source gives no pronunciation for this Mallorcan town name.', 'src': [t5ib4.BIN_BOE]}],
    'taste': NA('Not available: the checked BOE and MAPA Binissalem regulation texts define principal varieties and styles without listing detailed tasting descriptors.'),
    'style': {'text': 'Mallorca’s historic inland DOP producing Mediterranean reds led by indigenous Manto Negro alongside crisp Moll whites, rosés and sparkling wines.', 'src': [t5ib4.BIN_BOE, t5ib4.BIN_MAPA]},
    'grapes': {'text': 'Principal varieties are Manto Negro (minimum 30% in reds), Moll (Prensal Blanco) and Moscatel, joined by Callet, Gorgollassa, Tempranillo, Monastrell, Cabernet Sauvignon, Merlot, Syrah and Chardonnay.', 'src': [t5ib4.BIN_BOE, t5ib4.BIN_MAPA]},
    'levels': {'text': 'D.O.P. Binissalem (established by Balearic Decreto 84/1990 of 20 September 1990; nationally ratified 1991).', 'src': [t5ib4.BIN_BOE]},
    'area': {'text': 'Central Mallorca (Balearic Islands), sheltered from northern winds by the Serra de Tramuntana range.', 'src': [t5ib4.BIN_BOE, t5ib4.BIN_MAPA]},
    'temp': MIX_TEMP5, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Binissalem'), 'age': NO_AGE9('Binissalem'),
    'food': NA('Not available: the checked BOE and MAPA Binissalem texts name no specific dish pairings.'), 'foods': [],
    'try': [{'id': 'es-pla-i-llevant', 'why': 'Eastern Mallorcan DOP sharing Callet and Moll'}, {'id': 'es-mallorca', 'why': 'Island-wide PGI covering wider Mallorcan vineyard areas'}, {'id': 'es-priorat', 'why': 'Mainland Mediterranean Catalan benchmark for warm-climate reds'}],
    'producers': NO_TIERS8('Binissalem'),
}
C['pt-dotejo'] = {
    'checked': '2026-12-26', 'wine': 'DO Tejo DOC (white, red, rosé, sparkling and fortified)', 'colour': 'White, red, rosé, sparkling and fortified', 'grape': 'Fernão Pires, Touriga Nacional, Castelão',
    'say': [{'text': 'DO Tejo', 'na': 'The checked official source gives no pronunciation for this Portuguese appellation name.', 'src': [t5ib4.DOTEJO_DR]}],
    'taste': NA('Not available: the checked Diário da República and CVR Tejo pages describe sub-regions and terroir zones without listing specific tasting notes.'),
    'style': {'text': 'Strict DOC tier of Portugal’s Tagus valley (formerly DOC Ribatejo), spanning crisp aromatic whites, fruit-forward and structured reds, rosés, sparkling wines and late-harvest/fortified styles.', 'src': [t5ib4.DOTEJO_DR, t5ib4.DOTEJO_TER]},
    'grapes': {'text': 'Led by Portuguese varieties including Fernão Pires, Arinto, Alvarinho and Antão Vaz for whites and Touriga Nacional, Castelão, Trincadeira, Aragonez and Alfrocheiro for reds.', 'src': [t5ib4.DOTEJO_DR, t5ib4.DOTEJO_TER]},
    'levels': {'text': 'DO Tejo DOC (Portaria n.º 140/2010 of 5 March 2010), encompassing six protected sub-regions: Almeirim, Cartaxo, Chamusca, Coruche, Santarém and Tomar.', 'src': [t5ib4.DOTEJO_DR, t5ib4.DOTEJO_DL]},
    'area': {'text': 'Both banks of the Tagus river north-east of Lisbon across the alluvial Campo, sandy Charneca, limestone Bairro and Serra zones.', 'src': [t5ib4.DOTEJO_TER, t5ib4.DOTEJO_DL]},
    'temp': MIX_TEMP5, 'glass': MIX_GLASS9, 'decant': NO_DEC9('DO Tejo'), 'age': NO_AGE9('DO Tejo'),
    'food': NA('Not available: the checked Diário da República and CVR Tejo pages name no specific dish pairings.'), 'foods': [],
    'try': [{'id': 'pt-tejo', 'why': 'Broader regional Vinho Regional Tejo IGP covering the same river valley'}, {'id': 'pt-lisboa', 'why': 'Atlantic coastal neighbour to the west'}, {'id': 'pt-alentejo', 'why': 'Warmer southern inland neighbour'}],
    'producers': NO_TIERS8('DO Tejo'),
}
C['pt-tras-os-montes'] = {
    'checked': '2026-12-26', 'wine': 'Trás-os-Montes DOC (mountain red, white, rosé and sparkling)', 'colour': 'Red, white, rosé and sparkling', 'grape': 'Touriga Nacional, Tinta Roriz, Malvasia Fina',
    'say': [{'text': 'Trás-os-Montes', 'na': 'The checked official source gives no pronunciation for this Portuguese regional name.', 'src': [t5ib4.TOM_DR]}],
    'taste': NA('Not available: the checked Diário da República Trás-os-Montes ordinances define sub-regions and rules without listing tasting descriptors.'),
    'style': {'text': 'High-elevation northeastern Portuguese mountain DOC producing structured reds, fresh continental whites, rosés and sparkling wines.', 'src': [t5ib4.TOM_DR, t5ib4.TOM_DR20]},
    'grapes': {'text': 'Traditional northern Portuguese varieties including Touriga Nacional, Tinta Roriz, Trincadeira, Bastardo, Alicante Bouschet and Baga for reds, and Malvasia Fina, Côdega do Larinho, Síria, Gouveio, Arinto and Alvarinho for whites.', 'src': [t5ib4.TOM_DR, t5ib4.TOM_DR20]},
    'levels': {'text': 'DO Trás-os-Montes (Portaria n.º 1204/2006 of 9 November 2006; updated by Portaria n.º 223/2020) with three sub-regions: Chaves, Planalto Mirandês and Valpaços.', 'src': [t5ib4.TOM_DR, t5ib4.TOM_DR20]},
    'area': {'text': 'Mountainous interior of far northeastern Portugal north of the Douro, bordering Galicia and Castilla y León.', 'src': [t5ib4.TOM_DR]},
    'temp': MIX_TEMP5, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Trás-os-Montes'), 'age': NO_AGE9('Trás-os-Montes'),
    'food': NA('Not available: the checked Diário da República Trás-os-Montes ordinances name no specific dish pairings.'), 'foods': [],
    'try': [{'id': 'pt-douro', 'why': 'Immediate southern river-valley neighbour sharing key grape varieties'}, {'id': 'pt-vinho-verde', 'why': 'Humid Atlantic neighbour to the west'}, {'id': 'pt-beira-interior', 'why': 'High-altitude granite mountain DOC further south along the Spanish border'}],
    'producers': NO_TIERS8('Trás-os-Montes'),
}
C['pt-bucelas'] = {
    'checked': '2026-12-26', 'wine': 'Bucelas DOC (Arinto white and traditional-method sparkling)', 'colour': 'White and sparkling white', 'grape': 'Arinto, Sercial, Rabo de Ovelha',
    'say': [{'text': 'Bucelas', 'na': 'The checked official source gives no pronunciation for this Portuguese village name.', 'src': [t5ib4.BUC_VL]}],
    'taste': {'text': 'Firm natural acidity and mineral tension from Arinto grown on shell-fossil limestone, capable of long bottle ageing.', 'src': [t5ib4.BUC_VL]},
    'style': {'text': 'Exclusive white-wine DOC just north of Lisbon producing crisp, age-worthy still dry whites and traditional-method sparkling wines.', 'src': [t5ib4.BUC_VL, t5ib4.BUC_DR]},
    'grapes': {'text': 'At least 75% Arinto, complemented by Sercial (Esgana-Cão) and Rabo de Ovelha.', 'src': [t5ib4.BUC_VL]},
    'levels': {'text': 'DOC Bucelas (demarcated in 1911; updated by Decreto-Lei n.º 377/93): still dry white and traditional-method sparkling white only.', 'src': [t5ib4.BUC_VL, t5ib4.BUC_DR]},
    'area': {'text': 'Compact valley of ~118 ha just north of Lisbon on limestone soils rich in fossilised marine shells known locally as “olho de cão”.', 'src': [t5ib4.BUC_VL]},
    'temp': WHITE_TEMP, 'glass': WHITE_GLASS, 'decant': NO_DEC9('Bucelas'), 'age': NO_AGE9('Bucelas'),
    'food': NA('Not available: the checked CVR Lisboa Bucelas page names no specific dish pairings.'), 'foods': [],
    'try': [{'id': 'pt-colares', 'why': 'Neighbouring historic 1908 Lisboa DOC on Atlantic coastal sands'}, {'id': 'pt-lisboa', 'why': 'Broader surrounding Atlantic coastal wine region'}, {'id': 'pt-vinho-verde', 'why': 'Northern Portuguese benchmark for high-acid coastal white wines'}],
    'producers': NO_TIERS8('Bucelas'),
}

# Tier 5, fourth list, group 18 (26 Dec 2026): nine North American regions (US AVAs + BC GI)
import t5_usa4 as t5us4

C['us-sierra-foothills'] = {
    'checked': '2026-12-26', 'wine': 'Sierra Foothills AVA (red and white)', 'colour': 'Mostly red; also white', 'grape': 'Zinfandel, Syrah, Cabernet Sauvignon',
    'say': [{'text': 'Sierra Foothills', 'na': 'English place name; no separate dictionary pronunciation needed.', 'src': [t5us4.SF_NEV]}],
    'taste': {'text': 'Concentrated, expressive mountain reds — Syrah with red cherry, cranberry, raspberry, dark mulberry, lavender, thyme, sage and green peppercorn alongside bold Zinfandel and Cabernet Sauvignon with bright natural acidity.', 'src': [t5us4.SF_SYR, t5us4.SF_DCW]},
    'style': {'text': 'High-elevation Sierra Nevada foothill dry reds and whites shaped by sunny, fog-free days and cool mountain nights.', 'src': [t5us4.SF_NEV, t5us4.SF_DCW]},
    'grapes': {'text': 'Zinfandel, Syrah and Cabernet Sauvignon lead plantings across the foothills, with Rhône, Italian and Bordeaux varieties also widely grown.', 'src': [t5us4.SF_DCW, t5us4.SF_SYR]},
    'levels': {'text': 'Sierra Foothills AVA (established 1987), encompassing nested sub-AVAs including El Dorado, California Shenandoah Valley, Fiddletown, Fair Play and North Yuba. AVA law sets no grape list, yield or ageing rules.', 'src': [t5us4.SF_NEV]},
    'area': {'text': 'Eight counties along the western slope of the Sierra Nevada from 1,000 to 4,000 feet (305–1,220 m) on granitic, volcanic and metamorphic residual soils; 15–40 inches (380–1,020 mm) winter rainfall.', 'src': [t5us4.SF_NEV]},
    'temp': RED_TEMP, 'glass': RED_GLASS, 'decant': NO_DEC9('Sierra Foothills'), 'age': NO_AGE9('Sierra Foothills'),
    'food': {'text': 'Wine Institute pairs bold Sierra Foothills Syrah and Zinfandel with grilled spiced lamb and herb-seasoned skewers.', 'src': [t5us4.SF_DCW]}, 'foods': ['meat'],
    'try': [{'id': 'us-el-dorado', 'why': 'High-altitude sub-AVA inside the Sierra Foothills'}, {'id': 'us-lodi', 'why': 'Lower-elevation Central Valley neighbour famed for old-vine Zinfandel'}, {'id': 'us-paso-robles', 'why': 'Central Coast benchmark for warm-climate Syrah and Zinfandel'}],
    'producers': NO_TIERS8('Sierra Foothills'),
}
C['us-santa-maria-valley'] = {
    'checked': '2026-12-26', 'wine': 'Santa Maria Valley AVA (Pinot Noir, Chardonnay and Syrah)', 'colour': 'Red and white', 'grape': 'Pinot Noir, Chardonnay, Syrah',
    'say': [{'text': 'Santa Maria Valley', 'na': 'English/Spanish place name; no separate dictionary pronunciation needed.', 'src': [t5us4.SLO_TER]}],
    'taste': {'text': 'Pinot Noir shows red and black raspberry, strawberry, cherry, earth, truffle, forest floor, savoury herbs and signature “Santa Maria spice” with deeper colour from long hang time.', 'src': [t5us4.CA_PN]},
    'style': {'text': 'Cool coastal Central Coast dry Pinot Noir, Chardonnay and Syrah shaped by Pacific marine air and extended growing seasons.', 'src': [t5us4.SLO_TER, t5us4.CA_PN]},
    'grapes': {'text': 'Pinot Noir, Chardonnay and Syrah anchor the valley’s cool-climate vineyards.', 'src': [t5us4.SLO_TER, t5us4.CA_PN]},
    'levels': {'text': 'Santa Maria Valley AVA (established 1981). AVA law sets no grape list, yield or ageing rules.', 'src': [t5us4.SLO_TER]},
    'area': {'text': 'Northern perimeter of Santa Barbara County (extending into San Luis Obispo County) on California’s Central Coast, with 2,696 vineyard acres (1,091 ha) open to the Pacific.', 'src': [t5us4.SLO_TER]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Santa Maria Valley'), 'age': NO_AGE9('Santa Maria Valley'),
    'food': NA('Not available: the checked Capstone California pages name no specific dish pairings for Santa Maria Valley.'), 'foods': [],
    'try': [{'id': 'us-sta-rita-hills', 'why': 'Cooler east-west Santa Barbara Pinot Noir neighbour just south'}, {'id': 'us-santa-ynez-valley', 'why': 'Adjacent Santa Barbara valley spanning cool west to warm east'}, {'id': 'us-edna-valley', 'why': 'Immediate northern San Luis Obispo coastal neighbour'}],
    'producers': NO_TIERS8('Santa Maria Valley'),
}
C['us-edna-valley'] = {
    'checked': '2026-12-26', 'wine': 'Edna Valley AVA (Chardonnay, Pinot Noir and Syrah)', 'colour': 'White and red', 'grape': 'Chardonnay, Pinot Noir, Syrah',
    'say': [{'text': 'Edna Valley', 'na': 'English place name; no separate dictionary pronunciation needed.', 'src': [t5us4.SLO_TER]}],
    'taste': {'text': 'Pinot Noir shows raspberry and dried cherry layered with lavender, sage and bay leaf; Syrah brings boysenberry, white pepper, rosemary, lavender, spice, black plum and rosehips.', 'src': [t5us4.CA_PN, t5us4.SF_SYR]},
    'style': {'text': 'Marine-cooled San Luis Obispo County AVA producing crisp, long-hang-time Chardonnay, Pinot Noir and cool-climate Syrah.', 'src': [t5us4.SLO_TER]},
    'grapes': {'text': 'Main grape varieties are Chardonnay, Pinot Noir and Syrah.', 'src': [t5us4.SLO_TER]},
    'levels': {'text': 'Edna Valley AVA (established 1982). AVA law sets no grape list, yield or ageing rules.', 'src': [t5us4.SLO_TER]},
    'area': {'text': '22,400 acres (9,065 ha) southeast of San Luis Obispo between the Santa Lucia and San Luis Ranges, 5 miles (8 km) from the Pacific at 238–480 feet (72.5–146.3 m), cooled by Morro Bay fog and wind (~20 inches / 508 mm winter rain) on sandy clay loam and calcareous clay.', 'src': [t5us4.SLO_TER]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Edna Valley'), 'age': NO_AGE9('Edna Valley'),
    'food': NA('Not available: the checked Capstone California pages name no specific dish pairings for Edna Valley.'), 'foods': [],
    'try': [{'id': 'us-arroyo-grande-valley', 'why': 'Immediate southeastern San Luis Obispo coastal neighbour'}, {'id': 'us-santa-maria-valley', 'why': 'Cool coastal neighbour just south across the county line'}, {'id': 'us-paso-robles', 'why': 'Warmer inland San Luis Obispo neighbour to the north'}],
    'producers': NO_TIERS8('Edna Valley'),
}
C['us-mendocino-ridge'] = {
    'checked': '2026-12-26', 'wine': 'Mendocino Ridge AVA (coastal ridge Pinot Noir, Zinfandel and Chardonnay)', 'colour': 'Red and white', 'grape': 'Pinot Noir, Zinfandel, Chardonnay',
    'say': [{'text': 'Mendocino Ridge', 'na': 'English place name; no separate dictionary pronunciation needed.', 'src': [t5us4.MEND_TER]}],
    'taste': NA('Not available: the checked Capstone California and TTB Federal Register texts do not list specific aroma descriptors for Mendocino Ridge.'),
    'style': {'text': 'High-elevation coastal ridgetop AVA inside Mendocino County producing cool-climate dry reds and whites above the Pacific marine layer.', 'src': [t5us4.MEND_TER, t5us4.MEND_FR]},
    'grapes': {'text': 'Cool-to-moderate coastal varieties including Pinot Noir, Zinfandel and Chardonnay.', 'src': [t5us4.MEND_TER]},
    'levels': {'text': 'Mendocino Ridge AVA (27 CFR 9.158, established 1997, inside the North Coast AVA). Scheduled rename (not yet in force as of 26 December 2026): T.D. TTB-207 (91 FR 79898, 7 December 2026) renames the AVA to “Mendocino Coast Ridge” effective 6 January 2027, with no boundary change and a two-year label transition through 8 January 2029.', 'src': [t5us4.MEND_FR]},
    'area': {'text': 'Coastal mountain ridges of western Mendocino County within the North Coast AVA on weathered sedimentary sandstone and gravelly loam soils.', 'src': [t5us4.MEND_TER, t5us4.MEND_FR]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Mendocino Ridge'), 'age': NO_AGE9('Mendocino Ridge'),
    'food': NA('Not available: the checked Capstone California and TTB Federal Register texts name no specific dish pairings.'), 'foods': [],
    'try': [{'id': 'us-anderson-valley', 'why': 'Adjacent cool-climate Mendocino valley along Highway 128'}, {'id': 'us-mendocino', 'why': 'Broader Mendocino County appellation'}, {'id': 'us-west-sonoma-coast', 'why': 'Neighbouring high-elevation Pacific-ridge Pinot Noir AVA to the south'}],
    'producers': NO_TIERS8('Mendocino Ridge'),
}
C['us-petaluma-gap'] = {
    'checked': '2026-12-26', 'wine': 'Petaluma Gap AVA (Pinot Noir, Chardonnay and Syrah)', 'colour': 'Red and white', 'grape': 'Pinot Noir, Chardonnay, Syrah',
    'say': [{'text': 'Petaluma Gap', 'na': 'English place name; no separate dictionary pronunciation needed.', 'src': [t5us4.SON_OV]}],
    'taste': NA('Not available: the checked Capstone California overview confirms cool-climate coastal styles without listing specific aroma descriptors for Petaluma Gap.'),
    'style': {'text': 'Wind-cooled southern Sonoma and Marin coastal AVA focused on crisp Pinot Noir, Chardonnay and savoury cool-climate Syrah.', 'src': [t5us4.SON_OV, t5us4.CA_PN]},
    'grapes': {'text': 'Pinot Noir, Chardonnay and Syrah.', 'src': [t5us4.CA_PN, t5us4.WSC_OV]},
    'levels': {'text': 'Petaluma Gap AVA (approved 2017, effective 2018; Sonoma County’s eighteenth AVA). AVA law sets no grape list, yield or ageing rules.', 'src': [t5us4.SON_OV]},
    'area': {'text': 'Coastal wind corridor straddling southern Sonoma County and northern Marin County, south of West Sonoma Coast, funnelling cool Pacific marine air and fog inland.', 'src': [t5us4.SON_OV, t5us4.WSC_OV]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Petaluma Gap'), 'age': NO_AGE9('Petaluma Gap'),
    'food': NA('Not available: the checked Capstone California pages name no specific dish pairings for Petaluma Gap.'), 'foods': [],
    'try': [{'id': 'us-sonoma-coast', 'why': 'Overarching coastal Sonoma appellation'}, {'id': 'us-west-sonoma-coast', 'why': 'True-coast Sonoma neighbour immediately north'}, {'id': 'us-los-carneros', 'why': 'Bay-cooled Pinot Noir and Chardonnay neighbour to the east'}],
    'producers': NO_TIERS8('Petaluma Gap'),
}
C['us-yamhill-carlton'] = {
    'checked': '2026-12-26', 'wine': 'Yamhill-Carlton AVA (Pinot Noir, Pinot Gris and Chardonnay)', 'colour': 'Mostly red; also white', 'grape': 'Pinot Noir, Pinot Gris, Chardonnay',
    'say': [{'text': 'Yamhill-Carlton', 'na': 'English place name; no separate dictionary pronunciation needed.', 'src': [t5us4.OR_YC]}],
    'taste': NA('Not available: the checked Oregon Wine Board Yamhill-Carlton AVA profile does not list specific tasting descriptors.'),
    'style': {'text': 'Northern Willamette Valley AVA centred on cool-climate dry Pinot Noir alongside crisp Pinot Gris and Chardonnay.', 'src': [t5us4.OR_YC]},
    'grapes': {'text': 'Predominant varieties are Pinot Noir, Pinot Gris and Chardonnay.', 'src': [t5us4.OR_YC]},
    'levels': {'text': 'Yamhill-Carlton AVA (established 2004, nested inside the Willamette Valley AVA). AVA law sets no grape list, yield or ageing rules.', 'src': [t5us4.OR_YC]},
    'area': {'text': '58,100 total acres (23,500 ha; 2,405 acres / 970 ha planted) in a horseshoe of low ridges around Yamhill and Carlton on ancient marine sedimentary soils (Willakenzie series).', 'src': [t5us4.OR_YC]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Yamhill-Carlton'), 'age': NO_AGE9('Yamhill-Carlton'),
    'food': NA('Not available: the checked Oregon Wine Board Yamhill-Carlton page names no specific dish pairings.'), 'foods': [],
    'try': [{'id': 'us-ribbon-ridge', 'why': 'Small marine-sedimentary Willamette sub-AVA immediately east'}, {'id': 'us-dundee-hills', 'why': 'Volcanic Jory-soil Willamette neighbour to the southeast'}, {'id': 'us-willamette-valley', 'why': 'Overarching Oregon Pinot Noir valley'}],
    'producers': NO_TIERS8('Yamhill-Carlton'),
}
C['us-wahluke-slope'] = {
    'checked': '2026-12-26', 'wine': 'Wahluke Slope AVA (warm-climate red and white)', 'colour': 'Mostly red; also white', 'grape': 'Cabernet Sauvignon, Merlot, Syrah',
    'say': [{'text': 'Wahluke Slope', 'na': 'English/Native American place name; no separate dictionary pronunciation needed.', 'src': [t5us4.WA_WS]}],
    'taste': NA('Not available: the checked Washington State Wine Commission Wahluke Slope profile does not list specific aroma descriptors.'),
    'style': {'text': 'Warm, arid south-central Washington AVA dominated by ripe, structured red wines alongside Chardonnay.', 'src': [t5us4.WA_WS, t5us4.WA_WS_PDF]},
    'grapes': {'text': 'Top planted varieties are Cabernet Sauvignon, Merlot and Chardonnay, with Syrah also prominent.', 'src': [t5us4.WA_WS, t5us4.WA_WS_PDF]},
    'levels': {'text': 'Wahluke Slope AVA (designated 2006, nested inside the Columbia Valley AVA). AVA law sets no grape list, yield or ageing rules.', 'src': [t5us4.WA_WS]},
    'area': {'text': '81,000 acres (32,780 ha; 8,932 acres under vine, ~15% of Washington’s vineyards) on a uniform south-facing ancestral alluvial fan near Mattawa at 425–1,480 feet, with wind-blown sand soils and ~6 inches annual rain.', 'src': [t5us4.WA_WS, t5us4.WA_WS_PDF]},
    'temp': RED_TEMP, 'glass': RED_GLASS, 'decant': NO_DEC9('Wahluke Slope'), 'age': NO_AGE9('Wahluke Slope'),
    'food': NA('Not available: the checked Washington State Wine Commission Wahluke Slope profile names no specific dish pairings.'), 'foods': [],
    'try': [{'id': 'us-columbia-valley', 'why': 'Overarching eastern Washington wine region'}, {'id': 'us-yakima-valley', 'why': 'Washington’s oldest AVA just to the southwest'}, {'id': 'us-walla-walla-valley', 'why': 'Southeastern Washington benchmark for Cabernet Sauvignon and Syrah'}],
    'producers': NO_TIERS8('Wahluke Slope'),
}
C['us-columbia-gorge'] = {
    'checked': '2026-12-26', 'wine': 'Columbia Gorge AVA (cross-border red and white)', 'colour': 'Red and white', 'grape': 'Pinot Noir, Syrah, Chardonnay',
    'say': [{'text': 'Columbia Gorge', 'na': 'English place name; no separate dictionary pronunciation needed.', 'src': [t5us4.OR_CG]}],
    'taste': {'text': 'Wines sit between western and eastern Pacific Northwest styles — riper than western Oregon yet with higher natural acidity and structure than warmer eastern Columbia Valley AVAs.', 'src': [t5us4.OR_CG]},
    'style': {'text': 'Transitional river-gorge AVA spanning cool-climate western slopes and dry eastern hillsides, supporting a wide spectrum of classic red and white varieties.', 'src': [t5us4.OR_CG]},
    'grapes': {'text': 'Broad mix varying by elevation and rainfall gradient from cool western sites (Pinot Noir, Chardonnay, Riesling) to drier eastern slopes (Syrah, Cabernet Sauvignon, Grenache).', 'src': [t5us4.OR_CG]},
    'levels': {'text': 'Columbia Gorge AVA (established 2004, straddling Oregon and Washington). AVA law sets no grape list, yield or ageing rules.', 'src': [t5us4.OR_CG]},
    'area': {'text': '186,610 total acres (75,520 ha; 120,010 acres in Oregon, 925 acres / 375 ha planted) 60 miles east of Portland on volcanic, lahar, loess, silt and sand soils.', 'src': [t5us4.OR_CG]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Columbia Gorge'), 'age': NO_AGE9('Columbia Gorge'),
    'food': NA('Not available: the checked Oregon Wine Board Columbia Gorge page names no specific dish pairings.'), 'foods': [],
    'try': [{'id': 'us-willamette-valley', 'why': 'Cooler western Oregon valley downstream'}, {'id': 'us-columbia-valley', 'why': 'Warmer arid eastern basin upstream'}, {'id': 'us-yakima-valley', 'why': 'Adjacent Washington valley northeast of the Gorge'}],
    'producers': NO_TIERS8('Columbia Gorge'),
}
C['ca-similkameen-valley'] = {
    'checked': '2026-12-26', 'wine': 'Similkameen Valley GI (bold red and crisp aromatic white)', 'colour': 'Red and white', 'grape': 'Cabernet Sauvignon, Syrah, Pinot Gris',
    'say': [{'text': 'Similkameen Valley', 'na': 'The checked Wine Growers British Columbia page gives no pronunciation for this valley name.', 'src': [t5us4.BC_SIM]}],
    'taste': {'text': 'Varied glacial-river soils and sharp diurnal temperature extremes yield bold reds alongside crisp, aromatic whites.', 'src': [t5us4.BC_SIM]},
    'style': {'text': 'Dry interior British Columbia Geographical Indication producing structured reds and vibrant aromatic whites.', 'src': [t5us4.BC_SIM]},
    'grapes': {'text': 'More than 20 varieties grown across the valley, led by Cabernet Sauvignon, Syrah, Gamay and Pinot Gris.', 'src': [t5us4.BC_SIM]},
    'levels': {'text': 'Similkameen Valley Geographical Indication under British Columbia’s Wines of Marked Quality (BC VQA) framework.', 'src': [t5us4.BC_SIM]},
    'area': {'text': '768 planted acres in southern interior British Columbia immediately west of the southern Okanagan, on stony, gravelly and silty loam glacial-river soils.', 'src': [t5us4.BC_SIM]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Similkameen Valley'), 'age': NO_AGE9('Similkameen Valley'),
    'food': NA('Not available: the checked Wine Growers British Columbia Similkameen Valley page names no specific dish pairings.'), 'foods': [],
    'try': [{'id': 'ca-okanagan-valley', 'why': 'Immediate eastern British Columbia neighbour and Canada’s largest BC wine region'}, {'id': 'us-columbia-valley', 'why': 'Rain-shadow continental neighbour south across the Washington border'}, {'id': 'ca-niagara-peninsula', 'why': 'Ontario’s flagship lake-moderated cool-climate wine region'}],
    'producers': NO_TIERS8('Similkameen Valley'),
}

# Tier 5, fourth list, group 19 (26 Dec 2026): nine regions of Oceania and South Africa
import t5_oceania4 as t5oc4
import t5_south4 as t5sa4

C['au-macedon-ranges'] = {
    'checked': '2026-12-26', 'wine': 'Macedon Ranges GI (cool-climate Pinot Noir, Chardonnay, Riesling and Shiraz)', 'colour': 'Red, white and sparkling', 'grape': 'Pinot Noir, Chardonnay, Riesling',
    'say': [{'text': 'Macedon Ranges', 'na': 'English place name; no separate dictionary pronunciation needed.', 'src': [t5oc4.MAC_W]}],
    'taste': {'text': 'Elegant Pinot Noir ranging from light to structured; Riesling with intense lime character (also sparkling); full-flavoured, age-worthy Chardonnay; distinctive cool-climate Shiraz showing pepper and spice.', 'src': [t5oc4.MAC_W]},
    'style': {'text': 'Mainland Australia’s coolest wine region, producing small-batch still and sparkling wines with bright natural acidity.', 'src': [t5oc4.MAC_W]},
    'grapes': {'text': 'Led by Pinot Noir, Riesling, Chardonnay and cool-climate Shiraz.', 'src': [t5oc4.MAC_W]},
    'levels': {'text': 'Macedon Ranges GI (registered 2002, Port Phillip zone, Victoria). Australian GI rules set origin and label thresholds rather than grape or ageing lists.', 'src': [t5oc4.MAC_W, t5oc4.AU_GI]},
    'area': {'text': '215 ha planted across the Great Dividing Range and Central Victorian Highlands northwest of Melbourne at 211–1,013 m elevation (19.2 °C mean January temperature, 357 mm growing-season rain).', 'src': [t5oc4.MAC_W]},
    'temp': MIX_TEMP5, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Macedon Ranges'), 'age': NO_AGE9('Macedon Ranges'),
    'food': NA('Not available: the checked Wine Australia Macedon Ranges page names no specific dish pairings.'), 'foods': [],
    'try': [{'id': 'au-yarra-valley', 'why': 'Cool-climate Victorian Pinot Noir and Chardonnay neighbour east of Melbourne'}, {'id': 'au-mornington-peninsula', 'why': 'Maritime Port Phillip Pinot Noir and Chardonnay neighbour'}, {'id': 'au-geelong', 'why': 'Sister Port Phillip cool-climate GI to the south'}],
    'producers': NO_TIERS8('Macedon Ranges'),
}
C['au-grampians'] = {
    'checked': '2026-12-26', 'wine': 'Grampians GI (Shiraz, Cabernet Sauvignon, Riesling and sparkling)', 'colour': 'Mostly red; also white and sparkling', 'grape': 'Shiraz, Cabernet Sauvignon, Riesling',
    'say': [{'text': 'Grampians', 'na': 'English place name; no separate dictionary pronunciation needed.', 'src': [t5oc4.GRA_W]}],
    'taste': {'text': 'Silky, richly coloured Shiraz with red cherry, plum and black pepper; structured Cabernet Sauvignon showing blackcurrant and raspberry; crisp, citrus-driven Riesling.', 'src': [t5oc4.GRA_W]},
    'style': {'text': 'Western Victorian cool-to-moderate mountain GI famed for peppery Shiraz, traditional sparkling wines, Cabernet Sauvignon and Riesling.', 'src': [t5oc4.GRA_W]},
    'grapes': {'text': 'Top varieties are Shiraz, Cabernet Sauvignon and Riesling.', 'src': [t5oc4.GRA_W]},
    'levels': {'text': 'Grampians GI (registered 1997, Western Victoria zone, including the Great Western sub-region). Australian GI rules set origin thresholds rather than grape or ageing lists.', 'src': [t5oc4.GRA_W, t5oc4.AU_GI]},
    'area': {'text': 'Mountainous western Victoria about three hours west of Melbourne across elevations of 142–1,161 m (20.1 °C mean January temperature, 258 mm growing-season rain).', 'src': [t5oc4.GRA_W]},
    'temp': MIX_TEMP5, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Grampians'), 'age': NO_AGE9('Grampians'),
    'food': NA('Not available: the checked Wine Australia Grampians page names no specific dish pairings.'), 'foods': [],
    'try': [{'id': 'au-pyrenees', 'why': 'Immediate eastern Western Victoria neighbour for structured Shiraz and Cabernet'}, {'id': 'au-heathcote', 'why': 'Central Victorian Shiraz benchmark on ancient Cambrian red soils'}, {'id': 'au-barossa-valley', 'why': 'Warmer South Australian Shiraz benchmark to the northwest'}],
    'producers': NO_TIERS8('Grampians'),
}
C['au-langhorne-creek'] = {
    'checked': '2026-12-26', 'wine': 'Langhorne Creek GI (Shiraz, Cabernet Sauvignon and Chardonnay)', 'colour': 'Mostly red; also white', 'grape': 'Shiraz, Cabernet Sauvignon, Chardonnay',
    'say': [{'text': 'Langhorne Creek', 'na': 'English place name; no separate dictionary pronunciation needed.', 'src': [t5oc4.LC_GI]}],
    'taste': NA('Not available: the checked Wine Australia 2025–26 Langhorne Creek snapshot provides vineyard and climate data without listing aroma descriptors.'),
    'style': {'text': 'Red-dominated South Australian Fleurieu region (85% red varieties) centred on Shiraz and Cabernet Sauvignon alongside smaller volumes of Chardonnay, Riesling and Sauvignon Blanc.', 'src': [t5oc4.LC_S]},
    'grapes': {'text': '2026 crush led by Shiraz (33%), Cabernet Sauvignon (24%), Chardonnay (13%), Riesling (7%) and Sauvignon Blanc (5%).', 'src': [t5oc4.LC_S]},
    'levels': {'text': 'Langhorne Creek GI (registered 1998, Fleurieu zone, South Australia). Australian GI rules set origin thresholds rather than grape or ageing lists.', 'src': [t5oc4.LC_GI, t5oc4.AU_GI]},
    'area': {'text': '240 km² at 0–64 m elevation in South Australia’s Fleurieu zone with 6,069 ha under vine (8% of South Australia’s vineyards; 20.9 °C mean January temperature, 385 mm annual rain).', 'src': [t5oc4.LC_S]},
    'temp': RED_TEMP, 'glass': RED_GLASS, 'decant': NO_DEC9('Langhorne Creek'), 'age': NO_AGE9('Langhorne Creek'),
    'food': NA('Not available: the checked Wine Australia Langhorne Creek snapshot names no specific dish pairings.'), 'foods': [],
    'try': [{'id': 'au-mclaren-vale', 'why': 'Adjacent Fleurieu maritime neighbour famous for Shiraz and Grenache'}, {'id': 'au-coonawarra', 'why': 'South Australian terra rossa Cabernet Sauvignon benchmark'}, {'id': 'au-adelaide-hills', 'why': 'Cooler, higher-elevation neighbour immediately northwest'}],
    'producers': NO_TIERS8('Langhorne Creek'),
}
C['au-tumbarumba'] = {
    'checked': '2026-12-26', 'wine': 'Tumbarumba GI (subalpine Chardonnay, Pinot Noir and sparkling)', 'colour': 'White, red and sparkling', 'grape': 'Chardonnay, Pinot Noir',
    'say': [{'text': 'Tumbarumba', 'na': 'English/Wiradjuri place name; no separate dictionary pronunciation needed.', 'src': [t5oc4.TUM_W]}],
    'taste': {'text': 'Chardonnay shows fresh acidity with restrained peach and citrus flavours; Pinot Noir yields delicate, finely framed reds and crisp sparkling base wines.', 'src': [t5oc4.TUM_W]},
    'style': {'text': 'Subalpine New South Wales GI specialising in taut still Chardonnay, delicate Pinot Noir and traditional-method sparkling wines.', 'src': [t5oc4.TUM_W]},
    'grapes': {'text': 'Top varieties are Chardonnay and Pinot Noir.', 'src': [t5oc4.TUM_W]},
    'levels': {'text': 'Tumbarumba GI (registered 1998, Southern New South Wales zone). Australian GI rules set origin thresholds rather than grape or ageing lists.', 'src': [t5oc4.TUM_W, t5oc4.AU_GI]},
    'area': {'text': '214 ha planted in the Snowy Mountains foothills of southern New South Wales (21.4 °C mean January temperature, 469 mm growing-season rain, cold nights and occasional winter snow).', 'src': [t5oc4.TUM_W]},
    'temp': MIX_TEMP5, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Tumbarumba'), 'age': NO_AGE9('Tumbarumba'),
    'food': NA('Not available: the checked Wine Australia Tumbarumba page names no specific dish pairings.'), 'foods': [],
    'try': [{'id': 'au-canberra-district', 'why': 'High-altitude Southern NSW neighbour to the northeast'}, {'id': 'au-orange', 'why': 'Volcanic high-elevation NSW cool-climate neighbour'}, {'id': 'au-tasmania', 'why': 'Australia’s premier island cool-climate benchmark for Pinot Noir, Chardonnay and sparkling'}],
    'producers': NO_TIERS8('Tumbarumba'),
}
C['au-pemberton'] = {
    'checked': '2026-12-26', 'wine': 'Pemberton GI (Chardonnay, Pinot Noir, Merlot and sparkling)', 'colour': 'White, red and sparkling', 'grape': 'Chardonnay, Pinot Noir, Merlot',
    'say': [{'text': 'Pemberton', 'na': 'English place name; no separate dictionary pronunciation needed.', 'src': [t5oc4.PEM_W]}],
    'taste': {'text': 'Rich, full-flavoured Chardonnay, vibrant single-varietal and sparkling Pinot Noir, and supple Merlot (solo or blended with Cabernet Sauvignon).', 'src': [t5oc4.PEM_W]},
    'style': {'text': 'Forest-ringed cool-temperate Western Australian GI producing still Chardonnay, Pinot Noir, Merlot and sparkling wines.', 'src': [t5oc4.PEM_W]},
    'grapes': {'text': 'Chardonnay is the most widely planted variety, alongside Pinot Noir and Merlot.', 'src': [t5oc4.PEM_W]},
    'levels': {'text': 'Pemberton GI (registered 2006, South West Australia zone). Australian GI rules set origin thresholds rather than grape or ageing lists.', 'src': [t5oc4.PEM_W, t5oc4.AU_GI]},
    'area': {'text': '466 ha among karri forests and misty valleys in southwestern Western Australia at 6–317 m elevation (20.3 °C mean January temperature, 276 mm growing-season rain).', 'src': [t5oc4.PEM_W]},
    'temp': MIX_TEMP5, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Pemberton'), 'age': NO_AGE9('Pemberton'),
    'food': NA('Not available: the checked Wine Australia Pemberton page names no specific dish pairings.'), 'foods': [],
    'try': [{'id': 'au-margaret-river', 'why': 'Maritime South West Australia neighbour to the northwest'}, {'id': 'au-great-southern', 'why': 'Cool coastal-to-inland Western Australian neighbour to the east'}, {'id': 'au-manjimup', 'why': 'Immediate northern forest-belt neighbour'}],
    'producers': NO_TIERS8('Pemberton'),
}
C['nz-north-canterbury'] = {
    'checked': '2026-12-26', 'wine': 'North Canterbury GI (Pinot Noir, Riesling, Chardonnay and Sauvignon Blanc)', 'colour': 'Red and white', 'grape': 'Pinot Noir, Riesling, Chardonnay',
    'say': [{'text': 'North Canterbury', 'na': 'English place name; no separate dictionary pronunciation needed.', 'src': [t5oc4.NZ_NC]}],
    'taste': {'text': 'Pinot Noir spans perfumed to dark, brooding styles with supple structure; Riesling ranges from bright, dry styles to dessert wines; Chardonnay has poised acidity and citrus fruit; Sauvignon Blanc is crisp and mineral; Pinot Gris shows pear, stone fruit and spice.', 'src': [t5oc4.NZ_NC]},
    'style': {'text': 'Cool, dry South Island GI anchored by Waipara Valley, producing expressive Pinot Noir, structured Chardonnay and vivid aromatics.', 'src': [t5oc4.NZ_NC]},
    'grapes': {'text': 'Pinot Noir, Riesling, Chardonnay, Sauvignon Blanc and Pinot Gris.', 'src': [t5oc4.NZ_NC]},
    'levels': {'text': 'North Canterbury Registered GI (registered 2020), encompassing the Waipara Valley sub-region.', 'src': [t5oc4.NZ_NC]},
    'area': {'text': 'North of Christchurch where the Southern Alps meet the plains: stony alluvial soils on the plains and sheltered gravels and clays in Waipara Valley.', 'src': [t5oc4.NZ_NC]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('North Canterbury'), 'age': NO_AGE9('North Canterbury'),
    'food': NA('Not available: the checked New Zealand Winegrowers North Canterbury page names no specific dish pairings.'), 'foods': [],
    'try': [{'id': 'nz-canterbury', 'why': 'Broader Canterbury GI surrounding Christchurch'}, {'id': 'nz-waipara-valley', 'why': 'Sheltered gravel-and-clay sub-region inside North Canterbury'}, {'id': 'nz-marlborough', 'why': 'New Zealand’s flagship South Island region immediately north'}],
    'producers': NO_TIERS8('North Canterbury'),
}
C['nz-waitaki-valley-north-otago'] = {
    'checked': '2026-12-26', 'wine': 'Waitaki Valley North Otago GI (Pinot Noir, Pinot Gris, Riesling and Chardonnay)', 'colour': 'Red and white', 'grape': 'Pinot Noir, Pinot Gris, Riesling',
    'say': [{'text': 'Waitaki Valley', 'na': 'The checked New Zealand Winegrowers page gives no pronunciation for this Māori river name.', 'src': [t5oc4.NZ_WV]}],
    'taste': {'text': 'Pinot Noir is fine-bodied and pure with red cherry, raspberry, strawberry, wild herbs, fresh acidity and fine tannins; Pinot Gris shows pear, apple, stone fruit, citrus and gingerbread spice; Riesling is crisp, floral and mineral; Chardonnay shows green apple, citrus, melon, biscuit and flint.', 'src': [t5oc4.NZ_WV]},
    'style': {'text': 'Marginal, cool, rain-shadow South Island river valley GI making delicately framed Pinot Noir and razor-sharp aromatic whites.', 'src': [t5oc4.NZ_WV]},
    'grapes': {'text': 'Pinot Noir is the most planted variety, alongside Pinot Gris, Riesling and Chardonnay.', 'src': [t5oc4.NZ_WV]},
    'levels': {'text': 'Waitaki Valley North Otago Registered GI (registered 2018).', 'src': [t5oc4.NZ_WV]},
    'area': {'text': 'Along the Waitaki River between the Southern Alps and the South Pacific Ocean, in a very dry rain-shadow climate with regular spring and autumn frost risk.', 'src': [t5oc4.NZ_WV]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Waitaki Valley North Otago'), 'age': NO_AGE9('Waitaki Valley North Otago'),
    'food': NA('Not available: the checked New Zealand Winegrowers Waitaki Valley page names no specific dish pairings.'), 'foods': [],
    'try': [{'id': 'nz-central-otago', 'why': 'Inland continental Pinot Noir neighbour to the southwest'}, {'id': 'nz-north-canterbury', 'why': 'Cool, dry South Island neighbour to the north'}, {'id': 'nz-nelson', 'why': 'Boutique South Island Pinot Noir and aromatic white region'}],
    'producers': NO_TIERS8('Waitaki Valley North Otago'),
}
C['za-piekenierskloof'] = {
    'checked': '2026-12-26', 'wine': 'Piekenierskloof WO (old-vine Grenache and Chenin Blanc)', 'colour': 'Red and white', 'grape': 'Grenache, Chenin Blanc',
    'say': [{'text': 'Piekenierskloof', 'na': 'The checked Wines of South Africa pages give no pronunciation for this Afrikaans mountain pass name.', 'src': [t5oc4.WOSA_OR]}],
    'taste': NA('Not available: the checked Wines of South Africa Piekenierskloof articles describe its mountain diurnal climate and old bush vines without listing standardised tasting notes.'),
    'style': {'text': 'High-elevation Western Cape mountain ward producing fresh, terroir-driven old-vine dry reds and whites.', 'src': [t5oc4.WOSA_TD, t5oc4.WOSA_GG]},
    'grapes': {'text': 'Noted by WOSA for old-vine Grenache alongside Chenin Blanc and Mediterranean varieties.', 'src': [t5oc4.WOSA_GG, t5oc4.WOSA_TD]},
    'levels': {'text': 'Piekenierskloof Wine of Origin ward within the Citrusdal Mountain district, Olifants River region.', 'src': [t5oc4.WOSA_OR]},
    'area': {'text': 'Elevated mountain plateau in the Citrusdal Mountain district (Olifants River, Western Cape) with warm days and cold nights.', 'src': [t5oc4.WOSA_OR, t5oc4.WOSA_TD]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Piekenierskloof'), 'age': NO_AGE9('Piekenierskloof'),
    'food': NA('Not available: the checked Wines of South Africa Piekenierskloof pages name no specific dish pairings.'), 'foods': [],
    'try': [{'id': 'za-swartland', 'why': 'Neighbouring dry-farmed old-vine Chenin Blanc and Grenache benchmark to the south'}, {'id': 'za-cederberg', 'why': 'High-altitude mountain ward further east in the Cederberg range'}, {'id': 'za-olifants-river', 'why': 'Overarching Olifants River Wine of Origin region'}],
    'producers': NO_TIERS8('Piekenierskloof'),
}
C['za-calitzdorp'] = {
    'checked': '2026-12-26', 'wine': 'Calitzdorp WO (Cape fortified Port-style and Portuguese-variety reds)', 'colour': 'Fortified sweet and dry red', 'grape': 'Touriga Nacional, Tinta Barocca, Chenin Blanc',
    'say': [{'text': 'Calitzdorp', 'na': 'The checked Wines of South Africa pages give no pronunciation for this Klein Karoo town name.', 'src': [t5oc4.WOSA_KK]}],
    'taste': NA('Not available: the checked Wines of South Africa Calitzdorp articles highlight Port-style fortifieds and Touriga Nacional reds without listing standardised aroma descriptors.'),
    'style': {'text': 'South Africa’s historic centre for Cape Port-style fortified wines alongside structured dry reds from Portuguese varieties.', 'src': [t5oc4.WOSA_KK, t5oc4.WOSA_TK]},
    'grapes': {'text': 'Led by Touriga Nacional and other Portuguese red varieties alongside Klein Karoo Chenin Blanc.', 'src': [t5oc4.WOSA_KK]},
    'levels': {'text': 'Calitzdorp Wine of Origin district inside the Klein Karoo region (Western Cape).', 'src': [t5oc4.WOSA_WL, t5oc4.WOSA_KK]},
    'area': {'text': 'Along Route 62 in the Klein Karoo beneath the Swartberg and Outeniqua mountains, on fynbos clay, sandstone shale and calcium-carbonate soils.', 'src': [t5oc4.WOSA_WL, t5oc4.WOSA_KK]},
    'temp': RED_TEMP, 'glass': RED_GLASS, 'decant': NO_DEC9('Calitzdorp'), 'age': NO_AGE9('Calitzdorp'),
    'food': NA('Not available: the checked Wines of South Africa Calitzdorp regional pages name no specific dish pairings.'), 'foods': [],
    'try': [{'id': 'za-klein-karoo', 'why': 'Overarching Klein Karoo Wine of Origin region'}, {'id': 'za-robertson', 'why': 'Western neighbour along Route 62 known for limestone-soil wines'}, {'id': 'pt-porto', 'why': 'Original Douro home of Touriga Nacional and fortified Port'}],
    'producers': NO_TIERS8('Calitzdorp'),
}

# ── Fourth list, Group 20: South America (ta-v10-211, 26 Dec 2026) ──
SPK_TEMP20 = {'text': 'General guide: 6–8 °C for traditional-method sparkling wine.', 'general': True, 'src': [BIVB_TEMP]}
SPK_GLASS20 = {'text': 'General guidance: a tulip-shaped sparkling glass or narrow white-wine glass that narrows at the rim to hold bubbles and aroma.', 'general': True, 'src': [BIVB_GLASS]}

C['ar-valle-del-pedernal'] = {
    'checked': '2026-12-26', 'wine': 'Valle del Pedernal I.G. (high-altitude San Juan reds and whites)', 'colour': 'Red and white', 'grape': 'Malbec, Cabernet Franc, Syrah',
    'say': [{'text': 'Valle del Pedernal', 'na': 'The checked Wines of Argentina and INV pages give no pronunciation guide for this Spanish valley name.', 'src': [t5sa4.WOA_SJ]}],
    'taste': NA('Not available: the checked Wines of Argentina San Juan sheet describes climate, altitude and varieties without listing standardised tasting notes for Valle del Pedernal.'),
    'style': {'text': 'High-altitude Andean precordillera wines—led by red varietals alongside crisp whites—from sheltered hillside vineyards in southwest San Juan.', 'src': [t5sa4.WOA_SJ, t5sa4.WOA_20]},
    'grapes': {'text': 'Main varieties listed by Wines of Argentina are Malbec, Cabernet Franc, Syrah, Sauvignon Blanc, Chardonnay and Gewürztraminer.', 'src': [t5sa4.WOA_SJ]},
    'levels': {'text': 'Valle del Pedernal Geographical Indication (I.G.), approved by INV Resolución C 21/07 in 2007 within San Juan province.', 'src': [t5sa4.WOA_SJ, t5sa4.INV_RES]},
    'area': {'text': 'About 820 ha (2021 INV data) at 1,250–1,500 m elevation in southwest San Juan, 90 km from San Juan city, between two precordilleras; arid continental climate (~150 mm rain/year, Winkler III).', 'src': [t5sa4.WOA_SJ]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Valle del Pedernal wines'), 'age': NO_AGE9('Valle del Pedernal'),
    'food': NA('Not available: the checked Wines of Argentina San Juan sheet names no specific dish pairings for Valle del Pedernal.'), 'foods': [],
    'try': [{'id': 'ar-san-juan', 'why': 'Parent San Juan province overview'}, {'id': 'ar-calingasta', 'why': 'Neighbouring high-altitude San Juan mountain valley to the north'}, {'id': 'ar-valle-de-uco', 'why': 'High-elevation Mendoza Andean foothills to the south'}],
    'producers': NO_TIERS8('Valle del Pedernal'),
}
C['ar-calingasta'] = {
    'checked': '2026-12-26', 'wine': 'Calingasta / Valle de Calingasta I.G. (high-Andean reds and Criolla whites)', 'colour': 'Red and white', 'grape': 'Malbec, Cabernet Sauvignon, Torrontés Sanjuanino',
    'say': [{'text': 'Calingasta', 'na': 'The checked Wines of Argentina and INV pages give no pronunciation guide for this valley name.', 'src': [t5sa4.WOA_SJ]}],
    'taste': NA('Not available: the checked Wines of Argentina San Juan sheet records altitude, soils and varieties without listing standardised tasting notes for Calingasta.'),
    'style': {'text': 'Extreme high-altitude Andean valley wines—historically Criolla grapes (Moscatel Blanco, Torrontés Sanjuanino, Listán Prieto) and now increasingly focused on mountain reds.', 'src': [t5sa4.WOA_SJ]},
    'grapes': {'text': 'Main varieties listed by Wines of Argentina are Malbec, Cabernet Sauvignon, Syrah, Torrontés Sanjuanino and Cabernet Franc, alongside heritage Criolla plantings.', 'src': [t5sa4.WOA_SJ]},
    'levels': {'text': 'Valle de Calingasta Geographical Indication (I.G.), registered by INV Resolución C 41/13 in 2013 within San Juan province.', 'src': [t5sa4.WOA_SJ, t5sa4.INV_RES]},
    'area': {'text': '207.9 ha (2021 INV data) in a 100 km-long valley between the Andes and Precordillera at 1,350–1,750 m elevation; 50–100 mm annual rainfall, ~350 sunny days/year, 23 °C diurnal range and mainly alluvial soils.', 'src': [t5sa4.WOA_SJ]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Calingasta wines'), 'age': NO_AGE9('Calingasta'),
    'food': NA('Not available: the checked Wines of Argentina San Juan sheet names no specific dish pairings for Calingasta.'), 'foods': [],
    'try': [{'id': 'ar-valle-del-pedernal', 'why': 'Fellow high-elevation San Juan precordillera G.I. to the south'}, {'id': 'ar-san-juan', 'why': 'Parent San Juan province guide'}, {'id': 'ar-cafayate', 'why': 'High-altitude Andean benchmark further north in Salta'}],
    'producers': NO_TIERS8('Calingasta'),
}
C['ar-san-rafael-doc'] = {
    'checked': '2026-12-26', 'wine': 'San Rafael D.O.C. (southern Mendoza oasis)', 'colour': 'Red and white', 'grape': 'Malbec, Cabernet Sauvignon, Chenin Blanc',
    'say': [{'text': 'San Rafael', 'na': 'The checked INV and Wines of Argentina sources give no pronunciation guide for this Spanish place name.', 'src': [t5sa4.INV_SR]}],
    'taste': NA('Not available: the checked INV Resolución C 31/2007 and Wines of Argentina Mendoza sheets do not list standardised tasting notes for San Rafael D.O.C.'),
    'style': {'text': 'One of Argentina’s two legally registered Controlled Designations of Origin (D.O.C.), covering southern Mendoza oasis wines; Wines of Argentina notes that only Luján de Cuyo D.O.C. is actively used today.', 'src': [t5sa4.INV_SR, t5sa4.WOA_AR21]},
    'grapes': {'text': 'INV Resolución C 31/2007 registers the delimited D.O.C. area without a separate varietal table in the resolution text; Mendoza’s South Oasis grows standard Mendoza red and white varieties led by Malbec.', 'src': [t5sa4.INV_SR, t5sa4.WOA_MZ24]},
    'levels': {'text': 'Denominación de Origen Controlada (D.O.C.) San Rafael, recognised by INV Resolución C 31/2007 (27 November 2007) within Mendoza’s South Oasis.', 'src': [t5sa4.INV_SR, t5sa4.WOA_MZ24]},
    'area': {'text': 'Mendoza’s South Oasis around 692 m elevation (14.5–15.5 °C annual average temperature), spanning parts of twelve San Rafael districts including Rama Caída, Las Paredes, Cuadro Benegas and Villa Atuel.', 'src': [t5sa4.INV_SR, t5sa4.WOA_MZ24]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('San Rafael wines'), 'age': NO_AGE9('San Rafael'),
    'food': NA('Not available: the checked INV and Wines of Argentina pages name no specific dish pairings for San Rafael D.O.C.'), 'foods': [],
    'try': [{'id': 'ar-lujan-de-cuyo', 'why': 'Argentina’s other Controlled Designation of Origin (D.O.C.) in Mendoza'}, {'id': 'ar-mendoza', 'why': 'Parent Mendoza province overview'}, {'id': 'ar-valle-de-uco', 'why': 'Neighbouring high-altitude Mendoza subregion to the northwest'}],
    'producers': NO_TIERS8('San Rafael'),
}
C['ar-neuquen'] = {
    'checked': '2026-12-26', 'wine': 'Neuquén I.G. (northern Patagonia reds and whites)', 'colour': 'Red and white', 'grape': 'Malbec, Pinot Noir, Merlot',
    'say': [{'text': 'Neuquén', 'na': 'The checked Wines of Argentina Patagonia pages give no pronunciation guide for this Patagonian province name.', 'src': [t5sa4.WOA_PAT]}],
    'taste': NA('Not available: the checked Wines of Argentina Patagonia & Atlantic sheets describe climate and varieties without listing standardised tasting notes for Neuquén.'),
    'style': {'text': 'Cool, windswept northern Patagonian wines centred on San Patricio del Chañar—predominantly dry reds alongside crisp white varietals.', 'src': [t5sa4.WOA_PAT, t5sa4.WOA_20]},
    'grapes': {'text': 'Patagonia’s red-led mix (76% red across the Patagonia & Atlantic region) is headed by Malbec, Merlot, Pinot Noir and Cabernet Sauvignon, with Chardonnay and Sauvignon Blanc leading the whites.', 'src': [t5sa4.WOA_PAT]},
    'levels': {'text': 'Neuquén Geographical Indication (I.G.), one of the two primary G.I.s inside Patagonia Argentina (established from 2002).', 'src': [t5sa4.WOA_PAT]},
    'area': {'text': '1,762 ha of vineyards in northern Patagonia centred on San Patricio del Chañar (founded as a wine hub in 1999); cool dry continental climate with constant westerly winds and stony, sandy, calcareous soils.', 'src': [t5sa4.WOA_PAT, t5sa4.WOA_20]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Neuquén wines'), 'age': NO_AGE9('Neuquén'),
    'food': NA('Not available: the checked Wines of Argentina Patagonia sheets name no specific dish pairings for Neuquén.'), 'foods': [],
    'try': [{'id': 'ar-rio-negro', 'why': 'Adjacent historic northern Patagonian river-valley G.I. to the southeast'}, {'id': 'ar-patagonia', 'why': 'Overarching Patagonia Argentina wine region'}, {'id': 'ar-mendoza', 'why': 'Argentina’s primary Andean wine province to the north'}],
    'producers': NO_TIERS8('Neuquén'),
}
C['ar-chapadmalal'] = {
    'checked': '2026-12-26', 'wine': 'Chapadmalal I.G. (Atlantic coastal whites, sparkling and Pinot Noir)', 'colour': 'White, sparkling and red', 'grape': 'Pinot Noir, Chardonnay, Sauvignon Blanc',
    'say': [{'text': 'Chapadmalal', 'na': 'The checked Wines of Argentina and INV pages give no pronunciation guide for this Buenos Aires coastal name.', 'src': [t5sa4.WOA_PAT]}],
    'taste': NA('Not available: the checked Wines of Argentina Atlantic sheet and INV Resolución 20/2014 do not list standardised tasting notes for Chapadmalal.'),
    'style': {'text': 'Argentina’s easternmost maritime wine region, shaped by direct Atlantic Ocean influence and focused on crisp white wines, sparkling wines and Pinot Noir.', 'src': [t5sa4.WOA_PAT]},
    'grapes': {'text': 'Wines of Argentina highlights whites, sparkling wines and Pinot Noir as Chapadmalal’s focus.', 'src': [t5sa4.WOA_PAT]},
    'levels': {'text': 'Chapadmalal Geographical Indication (I.G.), recognised by INV Resolución 20/2014 on 17 July 2014 in Buenos Aires province.', 'src': [t5sa4.INV_CH, t5sa4.WOA_PAT]},
    'area': {'text': 'Coastal Buenos Aires province (98.1 ha across the province in 2020 INV data), developed from 2007 as Argentina’s pioneering Atlantic wine area.', 'src': [t5sa4.WOA_PAT]},
    'temp': TEMP_ALL, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Chapadmalal wines'), 'age': NO_AGE9('Chapadmalal'),
    'food': NA('Not available: the checked Wines of Argentina Atlantic sheet names no specific dish pairings for Chapadmalal.'), 'foods': [],
    'try': [{'id': 'ar-rio-negro', 'why': 'Patagonian province whose Lower Valley also receives Atlantic influence'}, {'id': 'ar-patagonia', 'why': 'Southern Argentine cool-climate counterpart'}, {'id': 'cl-valle-de-casablanca', 'why': 'Cool maritime Pacific counterpart across the Andes in Chile'}],
    'producers': NO_TIERS8('Chapadmalal'),
}
C['cl-valle-del-cachapoal'] = {
    'checked': '2026-12-26', 'wine': 'Valle del Cachapoal D.O. (Carménère, Cabernet Sauvignon and Andean reds)', 'colour': 'Red (predominantly) and white', 'grape': 'Cabernet Sauvignon, Carménère, Merlot',
    'say': [{'text': 'Cachapoal', 'na': 'The checked Wines of Chile and Enoturismo Chile pages give no pronunciation guide for this valley name.', 'src': [t5sa4.CL_CA]}],
    'taste': NA('Not available: the checked Wines of Chile and Enoturismo Chile Cachapoal pages describe terroir and varieties without listing standardised tasting notes.'),
    'style': {'text': 'Red-dominated Central Valley zone (~80% red output): warm clay sites such as Peumo excel with Carménère, while cool Andean foothills in Alto Cachapoal produce structured Cabernet Sauvignon and Syrah.', 'src': [t5sa4.CL_REG_ES, t5sa4.CL_CA]},
    'grapes': {'text': 'Predominant varieties (SAG 2023 Catastro cited by Enoturismo Chile) are Cabernet Sauvignon, Carménère, Merlot and Chardonnay, alongside Syrah, Garnacha, Malbec and old-vine Semillón.', 'src': [t5sa4.CL_CA]},
    'levels': {'text': 'Valle del Cachapoal Zone inside the Valle del Rapel Subregion (Valle Central), with six areas under Decreto 464: Rancagua, Requínoa, Rengo, Peumo, Machalí and Coltauco.', 'src': [t5sa4.CL_DEC464]},
    'area': {'text': 'Northern half of the Rapel Valley (Cachapoal Province, O’Higgins Region), running from cool Andean slopes above 1,000 m in Coya to warm temperate sites around Lake Rapel and clay soils touched by Pacific breezes.', 'src': [t5sa4.CL_DEC464, t5sa4.CL_REG_ES, t5sa4.CL_CA]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Valle del Cachapoal wines'), 'age': NO_AGE9('Valle del Cachapoal'),
    'food': {'text': 'Enoturismo Chile pairs local Cachapoal wines with traditional Chilean dishes: porotos granados with Carménère or Merlot, braised plateada with Malbec, and seafood mariscal with Sauvignon Blanc.', 'src': [t5sa4.CL_CA]}, 'foods': [],
    'try': [{'id': 'cl-valle-de-colchagua', 'why': 'Southern half of the Rapel Valley subregion'}, {'id': 'cl-valle-del-maipo', 'why': 'Classic Andean-foothill Cabernet Sauvignon neighbour to the north'}, {'id': 'cl-valle-de-curico', 'why': 'Central Valley subregion immediately to the south'}],
    'producers': NO_TIERS8('Valle del Cachapoal'),
}
C['cl-valle-del-malleco'] = {
    'checked': '2026-12-26', 'wine': 'Valle del Malleco D.O. (southern cool-climate Chardonnay and Pinot Noir)', 'colour': 'White and red', 'grape': 'Chardonnay, Pinot Noir',
    'say': [{'text': 'Malleco', 'na': 'The checked Wines of Chile and Enoturismo Chile pages give no pronunciation guide for this southern Chilean valley name.', 'src': [t5sa4.CL_MA]}],
    'taste': NA('Not available: the checked Wines of Chile and Enoturismo Chile Malleco pages describe its cool southern climate without listing standardised tasting notes.'),
    'style': {'text': 'Cool, humid far-southern Chilean wines—led by vibrant Chardonnay and Pinot Noir—often grown on dry-farmed slopes between the Andes and the Nahuelbuta range.', 'src': [t5sa4.CL_REG_ES, t5sa4.CL_MA]},
    'grapes': {'text': 'Chardonnay and Pinot Noir are highlighted by both Wines of Chile and Enoturismo Chile as Malleco’s signature cool-climate varieties.', 'src': [t5sa4.CL_REG_ES, t5sa4.CL_MA]},
    'levels': {'text': 'Valle del Malleco Subregion inside Chile’s Región Vitícola del Sur (La Araucanía), with Traiguén as its named area under Decreto 464.', 'src': [t5sa4.CL_DEC464]},
    'area': {'text': 'Smallest and southernmost subregion of the Región Vitícola del Sur (extending toward 40° S), covering nine Malleco communes between the Andes and the Nahuelbuta range in a cool, moist forested climate.', 'src': [t5sa4.CL_DEC464, t5sa4.CL_REG_ES, t5sa4.CL_MA]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Valle del Malleco wines'), 'age': NO_AGE9('Valle del Malleco'),
    'food': NA('Not available: the checked Wines of Chile and Enoturismo Chile Malleco pages name no specific wine-and-dish pairings.'), 'foods': [],
    'try': [{'id': 'cl-valle-del-biobio', 'why': 'Neighbouring southern Chilean subregion immediately to the north'}, {'id': 'cl-valle-del-itata', 'why': 'Historic dry-farmed southern subregion further north'}, {'id': 'cl-valle-de-casablanca', 'why': 'Coastal cool-climate Chardonnay and Pinot Noir benchmark in central Chile'}],
    'producers': NO_TIERS8('Valle del Malleco'),
}
C['cl-secano-interior'] = {
    'checked': '2026-12-26', 'wine': 'Secano Interior D.O. Especial (dry-farmed País and Cinsault)', 'colour': 'Red', 'grape': 'País, Cinsault',
    'say': [{'text': 'Secano Interior', 'na': 'The checked SAG and BCN Ley Chile decrees give no pronunciation guide for this Spanish denomination name.', 'src': [t5sa4.CL_DEC464]}],
    'taste': NA('Not available: the checked SAG Decreto 464 and BCN Decreto 4 (2026) legal texts define eligibility and boundaries without listing standardised tasting notes.'),
    'style': {'text': 'Unirrigated (dry-farmed) heritage Chilean red wines made exclusively from País or Cinsault across traditional family-farmed interior vineyards.', 'src': [t5sa4.CL_DEC464, t5sa4.CL_DEC4]},
    'grapes': {'text': 'By law (Article 3 bis of Decreto 464, as amended by Decreto 4 of 14 July 2026), only País and Cinsault may carry the Secano Interior special denomination.', 'src': [t5sa4.CL_DEC464, t5sa4.CL_DEC4]},
    'levels': {'text': 'Denominación de Origen Especial (D.O.E.) Secano Interior under Decreto 464 Article 3 bis; expanded by Decreto 4 (14 July 2026) to seven additional Biobío communes.', 'src': [t5sa4.CL_DEC464, t5sa4.CL_DEC4]},
    'area': {'text': 'Defined rain-fed interior areas spanning Curicó, Maule, Itata/Ñuble and Biobío—including Cauquenes, Pencahue, San Javier, Portezuelo, Coelemu, Ránquil, Yumbel and, since July 2026, Hualqui, Nacimiento, Los Ángeles, Laja, San Rosendo, Santa Juana and Tomé.', 'src': [t5sa4.CL_DEC4]},
    'temp': RED_TEMP, 'glass': RED_GLASS, 'decant': NO_DEC9('Secano Interior wines'), 'age': NO_AGE9('Secano Interior'),
    'food': NA('Not available: the checked SAG and BCN legal texts name no specific dish pairings for Secano Interior.'), 'foods': [],
    'try': [{'id': 'cl-valle-del-maule', 'why': 'Core Maule home of old-vine dry-farmed Chilean vineyards'}, {'id': 'cl-valle-del-itata', 'why': 'Historic southern valley famous for dry-farmed País and Cinsault'}, {'id': 'cl-valle-del-biobio', 'why': 'Southern valley whose communes joined Secano Interior under Decreto 4 (2026)'}],
    'producers': NO_TIERS8('Secano Interior'),
}
C['br-altos-de-pinto-bandeira'] = {
    'checked': '2026-12-26', 'wine': 'Altos de Pinto Bandeira D.O. (traditional-method natural sparkling wine)', 'colour': 'Sparkling', 'grape': 'Chardonnay, Pinot Noir, Riesling Itálico',
    'say': [{'text': 'Altos de Pinto Bandeira', 'na': 'The checked INPI technical specification gives no pronunciation guide for this Portuguese place name.', 'src': [t5sa4.BR_INPI]}],
    'taste': {'text': 'Per the INPI Technical Specification (Article 4): fine persistent perlage, pale yellow to greenish-yellow (deepening with age), delicate aromas of yeast, pineapple, apple, ripe pear, melon, citrus, orange blossom, toasted bread, almond and butter, with balanced acidity, creamy texture and a persistent citrus-yeast-honey finish.', 'src': [t5sa4.BR_INPI]},
    'style': {'text': 'Exclusively bottle-fermented Traditional Method natural sparkling wine (espumante natural) made inside the D.O. from hand-harvested, whole-cluster pressed grapes.', 'src': [t5sa4.BR_INPI]},
    'grapes': {'text': '100% grapes from the delimited area, restricted exclusively to Chardonnay, Pinot Noir and Riesling Itálico (Riesling Itálico capped at 25% of final volume).', 'src': [t5sa4.BR_INPI]},
    'levels': {'text': 'Denominação de Origem (D.O.) Altos de Pinto Bandeira, granted by INPI on 29 November 2022 (registration BR 412021000003-4).', 'src': [t5sa4.BR_INPI]},
    'area': {'text': '65 km² continuous basaltic highland plateau in Serra Gaúcha across Pinto Bandeira (76.6%), Farroupilha (19.0%) and Bento Gonçalves (4.4%) at 520–770 m altitude.', 'src': [t5sa4.BR_INPI]},
    'temp': SPK_TEMP20, 'glass': SPK_GLASS20, 'decant': NO_DEC9('Altos de Pinto Bandeira sparkling wines'), 'age': NO_AGE9('Altos de Pinto Bandeira'),
    'food': NA('Not available: the checked INPI Technical Specification describes sensory profile and production rules without listing dish pairings.'), 'foods': [],
    'try': [{'id': 'br-pinto-bandeira', 'why': 'Broader Pinto Bandeira Indicação de Procedência (I.P.) covering still and sparkling wines'}, {'id': 'br-vale-dos-vinhedos', 'why': 'Neighbouring Serra Gaúcha Denominação de Origem'}, {'id': 'br-serra-gaucha', 'why': 'Overarching highland wine region of Rio Grande do Sul'}],
    'producers': NO_TIERS8('Altos de Pinto Bandeira'),
}

# ---- Fourth list, Group 21: Final 9 Europe (ta-v10-212, 26 Dec 2026) ----
import t5_europe4 as t5e4

C['at-thermenregion'] = {
    'checked': '2026-12-26', 'wine': 'Thermenregion DAC (Zierfandler, Rotgipfler, Pinot Noir and St. Laurent)', 'colour': 'White and red', 'grape': 'Zierfandler, Rotgipfler, Pinot Noir',
    'say': [{'text': 'Thermenregion', 'na': 'The checked Austrian Wine pages give no pronunciation guide for this German region name.', 'src': [t5e4.AT_TH]}],
    'taste': {'text': 'Ripe-acidity, medium-bodied dry whites from native Rotgipfler and Zierfandler alongside Pinot Blanc and Chardonnay, plus aromatic, structured Pinot Noir and Sankt Laurent reds; Ortswein also includes sweet Auslese, Beerenauslese and Trockenbeerenauslese.', 'src': [t5e4.AT_TH]},
    'style': {'text': 'Three-tier Lower Austrian DAC (from the 2023 vintage) spanning dry Gebietswein, dry or noble-sweet Ortswein, and single-vineyard Riedenwein (no rosé or blanc de noirs under the DAC).', 'src': [t5e4.AT_TH, t5e4.AT_TH_DAC]},
    'grapes': {'text': 'Riedenwein is limited to six varieties—Rotgipfler, Zierfandler, Pinot Blanc, Chardonnay, Pinot Noir and Sankt Laurent; Ortswein adds Pinot Gris and Zweigelt; Gebietswein adds Neuburger, Blauer Portugieser and Gemischter Satz.', 'src': [t5e4.AT_TH, t5e4.AT_TH_DAC]},
    'levels': {'text': 'Thermenregion DAC (from the 2023 vintage): Gebietswein (dry, ≥12% abv), Ortswein (dry or Auslese/BA/TBA, ≥12% abv, across named municipalities including Gumpoldskirchen, Perchtoldsdorf, Tattendorf, Baden and Bad Vöslau) and Riedenwein (≥12.5% abv, max 6,000 kg/ha or 4,500 l/ha, reds ≤4 g/l sugar).', 'src': [t5e4.AT_TH, t5e4.AT_TH_DAC, t5e4.AT_RIS_TH]},
    'area': {'text': '1,821 ha (57% white, 43% red) along the Wienerwald foothills south of Vienna past the Anninger ridge to Baden and Wiener Neustadt, on calcareous Vienna Basin marine sediments and Steinfeld gravel in a warm Pannonian climate (1,800 sunshine hours).', 'src': [t5e4.AT_TH]},
    'temp': AT_TEMP, 'glass': AT_GLASS, 'decant': DE_DECANT('Thermenregion wines'), 'age': NO_AGE9('Thermenregion'),
    'food': {'text': 'Austrian Wine pairs Thermenregion whites with asparagus, Wiener Schnitzel, Beuscherl, tandoori chicken and glazed pork belly, and Pinot Noir or Sankt Laurent with tender beef and dark-meat poultry such as St Martin’s goose or Peking duck.', 'src': [t5e4.AT_TH]}, 'foods': ['veg', 'poultry', 'pork', 'meat'],
    'try': [{'id': 'at-wien', 'why': 'Vienna’s vineyards immediately to the north'}, {'id': 'at-carnuntum', 'why': 'Neighbouring Lower Austrian DAC to the east, also combining reds and whites'}, {'id': 'at-leithaberg', 'why': 'Limestone and slate Burgenland DAC across the Vienna Basin'}],
    'producers': NO_TIERS8('Thermenregion'),
}
C['at-weststeiermark'] = {
    'checked': '2026-12-26', 'wine': 'Weststeiermark DAC Schilcher rosé and crisp Styrian dry whites', 'colour': 'Rosé and white', 'grape': 'Blauer Wildbacher, Sauvignon Blanc, Weißburgunder',
    'say': [{'text': 'Weststeiermark', 'na': 'The checked Austrian Wine pages give no pronunciation guide for this German region name.', 'src': [t5e4.AT_WS]}],
    'taste': {'text': 'Schilcher (from Blauer Wildbacher) is a zesty, pink-hued dry rosé marked by red berries from strawberry to raspberry and invigorating acidity; regional whites are fresh, fruity, spicy and mineral.', 'src': [t5e4.AT_WS]},
    'style': {'text': 'Austria’s traditional “Schilcherland”: hand-harvested dry Weststeiermark DAC rosé (Schilcher) alongside crisp Styrian dry white wines across Gebietswein, Ortswein and Riedenwein tiers.', 'src': [t5e4.AT_WS]},
    'grapes': {'text': 'Blauer Wildbacher covers 62% of the 655 ha vineyard (406 ha) and makes Schilcher; DAC whites permit Sauvignon Blanc, Weißburgunder, Welschriesling, Morillon (Chardonnay), Grauburgunder, Riesling, Muskateller and Traminer.', 'src': [t5e4.AT_WS]},
    'levels': {'text': 'Weststeiermark DAC (from the 2018 vintage; hand harvest mandatory, dry ≤4 g/l sugar): Gebietswein (Schilcher Klassik), Ortswein (Ligist, Stainz, Deutschlandsberg, Eibiswald—focused on Schilcher and Sauvignon Blanc), Riedenwein, plus Reserve (released 12 months later for Schilcher, 18 months later for whites).', 'src': [t5e4.AT_WS, t5e4.AT_RIS_WS]},
    'area': {'text': '655 ha (65% red, 35% white) rising up to 600 m on steep Koralpe and Reinischkogel foothills from Ligist via Stainz and Deutschlandsberg to Eibiswald, on ancient gneiss and mica schist under an Illyrian climate.', 'src': [t5e4.AT_WS]},
    'temp': AT_TEMP, 'glass': AT_GLASS, 'decant': DE_DECANT('Weststeiermark wines'), 'age': NO_AGE9('Weststeiermark'),
    'food': {'text': 'Austrian Wine pairs Weststeiermark whites and Schilcher with a cold Buschenschank platter (ham, bacon, cheeses and spreads), Styrian fried chicken, Indian lamb biryani, and sushi with salmon, roe or sardines.', 'src': [t5e4.AT_WS]}, 'foods': ['pork', 'poultry', 'meat', 'seafood', 'cheese'],
    'try': [{'id': 'at-sudsteiermark', 'why': 'Neighbouring Styrian DAC famous for steep-slope Sauvignon Blanc'}, {'id': 'at-burgenland', 'why': 'Eastern Austrian wine state spanning Lake Neusiedl to Eisenberg'}, {'id': 'si-vipavska-dolina', 'why': 'Cross-border Slovenian cool-fresh white and red valley to the southwest'}],
    'producers': NO_TIERS8('Weststeiermark'),
}
C['ch-graubunden-grigioni'] = {
    'checked': '2026-12-26', 'wine': 'Graubünden AOC Pinot Noir (Blauburgunder), crisp alpine whites and Completer', 'colour': 'Mostly red; also white', 'grape': 'Pinot Noir, Müller-Thurgau, Chardonnay',
    'say': [{'text': 'Graubünden / Grigioni', 'na': 'The checked Swiss Wine pages give no pronunciation guide for this bilingual canton name.', 'src': [t5e4.CH_GR]}],
    'taste': NA('Not available: the checked Swiss Wine Promotion Graubünden guide highlights Pinot Noir, high-acid Completer and pale-red Churer Schiller without giving a unified grape-by-grape tasting profile.'),
    'style': {'text': 'Alpine Rhine Valley appellation centred on low-yield, sustainably farmed Pinot Noir (72% red plantings), complemented by crisp white wines, high-acid ancient Completer and pale-red Churer Schiller.', 'src': [t5e4.CH_GR]},
    'grapes': {'text': 'Pinot Noir (Blauburgunder) leads at 68% (287 ha), ahead of Müller-Thurgau / Riesling-Sylvaner (8%, 32 ha), Chardonnay (6%, 27 ha) and Pinot Gris (3%, 11 ha), alongside rare native Completer (documented in Malans since 1321), Merlot, Garanoir and Pinot Blanc.', 'src': [t5e4.CH_GR]},
    'levels': {'text': 'Cantonal AOC Graubünden / Grigioni (federal Swiss Wine Ordinance RS 916.140 and cantonal AOC register); local specialities include pale-red Churer Schiller (a Pinot Noir–led blend with white grapes) and varietal Completer.', 'src': [t5e4.CH_GR, t5e4.CH_DS]},
    'area': {'text': 'Just over 400 ha (3% of Swiss vineyards) stretching along the Rhine from Bonaduz to Fläsch—centred on the Bündner Herrschaft villages (Fläsch, Maienfeld, Jenins, Malans) and the Chur Rhine Valley—on calcareous soils warmed by Alpine Föhn winds.', 'src': [t5e4.CH_GR, t5e4.CH_DS]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Graubünden wines'), 'age': NO_AGE9('Graubünden'),
    'food': {'text': 'Swiss Wine Promotion pairs Bündner Herrschaft Pinot Noir with hearty Graubünden barley soup, and Eastern Swiss Pinot Noir with Bratwurst and Rösti.', 'src': [t5e4.CH_FOOD]}, 'foods': ['pork'],
    'try': [{'id': 'ch-vaud', 'why': 'Lake Geneva Swiss wine canton famed for terraced Chasselas'}, {'id': 'ch-neuchatel', 'why': 'Three Lakes Swiss canton prized for Pinot Noir and Chasselas'}, {'id': 'ch-valais-wallis', 'why': 'Alpine Rhône valley canton with diverse indigenous Swiss grapes'}],
    'producers': NO_TIERS8('Graubünden / Grigioni'),
}
C['hu-badacsony'] = {
    'checked': '2026-12-26', 'wine': 'Badacsony PDO volcanic whites (Olaszrizling, Szürkebarát and Kéknyelű)', 'colour': 'Mostly white; also rosé, red and sweet', 'grape': 'Olaszrizling, Szürkebarát (Pinot Gris), Kéknyelű',
    'say': [{'text': 'Badacsony', 'na': 'The checked Wines of Hungary and eAmbrosia pages give no pronunciation guide for this Hungarian place name.', 'src': [t5e4.BOR_BAD]}],
    'taste': {'text': 'Predominantly pale-yellow volcanic whites marked by mignonette, floral aromatics and a distinctive salty-mineral basalt finish, with full-bodied richness and rounded, smooth acidity; Kéknyelű adds lively acidity and fragrance.', 'src': [t5e4.EU_BAD, t5e4.BOR_BAD]},
    'style': {'text': 'Lake Balaton’s flagship volcanic white-wine PDO, producing dry and sweet still whites, single-hill oak-aged whites, late-harvest, ice and shrivelled-grape wines, plus sparkling styles since 2018.', 'src': [t5e4.BOR_BAD, t5e4.BOR_BAD_HU, t5e4.EU_BAD]},
    'grapes': {'text': '22 varieties are permitted in PDO-HU-A1506, led traditionally by Olaszrizling (Welschriesling), Szürkebarát (Pinot Gris) and indigenous Kéknyelű, alongside Furmint, Rajnai Rizling, Budai Zöld, Rózsakő and Zeusz.', 'src': [t5e4.BOR_BAD, t5e4.EU_BAD]},
    'levels': {'text': 'Badacsony PDO (EU PDO-HU-A1506, min. 10.6% total alcohol) plus a single-hill tier (szőlőhegynévvel megkülönböztetett bor): white only, 100% grapes from a named volcanic hill (such as Badacsony or Szent György-hegy), max 7.5 t/ha yield, aged ≥9 months including ≥3 months in oak.', 'src': [t5e4.BOR_BAD, t5e4.BOR_BAD_HU, t5e4.EU_BAD]},
    'area': {'text': 'Volcanic basalt buttes (Badacsony 438 m, Szent György-hegy 415 m, Gulács, Csobánc, Tóti- and Sabar-hegy) on Lake Balaton’s northern shore, sheltered by the Bakony Hills with sub-Mediterranean moderation (600–700 mm rain, >11 °C mean temperature, ~2,000 sunshine hours).', 'src': [t5e4.BOR_BAD]},
    'temp': WHITE_TEMP, 'glass': WHITE_GLASS, 'decant': NO_DEC9('Badacsony wines'), 'age': NO_AGE9('Badacsony'),
    'food': NA('Not available: the checked Wines of Hungary Badacsony district guide and eAmbrosia specification name no specific dish pairings.'), 'foods': [],
    'try': [{'id': 'hu-somloi', 'why': 'Neighbouring western Hungarian volcanic hill known for mineral whites'}, {'id': 'hu-tokaj', 'why': 'Hungary’s historic volcanic Furmint and sweet Aszú region'}, {'id': 'hu-eger', 'why': 'Northern Hungarian PDO spanning crisp whites and Bikavér reds'}],
    'producers': NO_TIERS8('Badacsony'),
}
C['si-kras'] = {
    'checked': '2026-12-26', 'wine': 'Kras PDO (Refošk / Teran reds, Malvazija and Vitovska Grganja whites)', 'colour': 'Red, white and rosé', 'grape': 'Refošk, Malvazija, Vitovska Grganja',
    'say': [{'text': 'Kras', 'na': 'The checked GOV.SI and eAmbrosia pages give no pronunciation guide for this Slovenian place name.', 'src': [t5e4.EU_KRAS]}],
    'taste': {'text': 'Whites are balanced, fresh, fruity and easy-drinking; reds achieve high natural extract, deep colour and firm tannic structure suited to oak maturation, led by the Karst’s distinctive Refošk-based Teran PTP style.', 'src': [t5e4.EU_KRAS]},
    'style': {'text': 'Limestone-plateau PDO of Slovenia’s Primorska region producing varietal and blended dry whites, rosés, structured reds and sparkling wines, renowned locally for Refošk (sold as Teran PTP under its sister PDO).', 'src': [t5e4.EU_KRAS, t5e4.SI_GOV_Q]},
    'grapes': {'text': '24 permitted varieties in PDO-SI-A0616, centred on red Refošk (plus Merlot, Cabernet Sauvignon, Barbera and Syrah) and whites Malvazija, Vitovska Grganja, Rebula, Chardonnay, Sauvignon and Beli Pinot.', 'src': [t5e4.EU_KRAS]},
    'levels': {'text': 'Kras ZOP/PDO (EU PDO-SI-A0616; min. 17 g/l sugar-free extract for white/rosé, 20 g/l for red; max 80 hl/ha), sold under Slovenian traditional quality terms (kakovostno / vrhunsko vino ZGP, penina) alongside separately protected Teran PTP.', 'src': [t5e4.EU_KRAS, t5e4.SI_GOV_Q]},
    'area': {'text': 'Karst limestone plateau (Kraška planota and Vrhe sub-districts) between the Gulf of Trieste, Vipava Valley and Brkini hills at 200–300 m, on porous Cretaceous limestone topped with iron-rich jerina (terra rossa) soil and 1,417–1,638 mm annual rain.', 'src': [t5e4.EU_KRAS]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Kras wines'), 'age': NO_AGE9('Kras'),
    'food': NA('Not available: the checked GOV.SI and eAmbrosia PDO-SI-A0616 documents name no specific food pairings.'), 'foods': [],
    'try': [{'id': 'it-carso', 'why': 'Cross-border Italian continuation of the same karst plateau and Terrano/Vitovska tradition'}, {'id': 'si-vipavska-dolina', 'why': 'Adjacent Primorska valley immediately north of the Karst plateau'}, {'id': 'si-goriska-brda', 'why': 'Neighbouring Slovenian Primorska hillside PDO'}],
    'producers': NO_TIERS8('Kras'),
}
C['hr-slavonija'] = {
    'checked': '2026-12-26', 'wine': 'Slavonija PDO (Graševina dry and late-harvest whites, plus continental reds)', 'colour': 'Mostly white; also red, rosé and sparkling', 'grape': 'Graševina, Riesling, Frankovka',
    'say': [{'text': 'Slavonija', 'na': 'The checked Croatian Ministry of Agriculture and eAmbrosia pages give no pronunciation guide for this Croatian region name.', 'src': [t5e4.EU_SLAV]}],
    'taste': {'text': 'Normal-harvest whites are crystal-clear yellow-green to golden yellow with medium-to-high alcohol, moderate acidity, rich extract, discreet-to-pronounced fruity and floral aromas and silicate-soil minerality; predicate late-harvest and ice wines are dense, viscous and honeyed with noble-rot complexity.', 'src': [t5e4.EU_SLAV]},
    'style': {'text': 'Continental Croatia’s leading white-wine PDO—centred on dry, rich and age-worthy Graševina alongside sweet predicate harvests (izborna berba, ledeno vino), crisp sparkling/semi-sparkling wines and continental reds.', 'src': [t5e4.EU_SLAV, t5e4.HR_MIN]},
    'grapes': {'text': '42 permitted varieties in PDO-HR-A1660, led by Graševina (Welschriesling), Rajnski Rizling (Riesling), Chardonnay, Pinot Gris, Sauvignon Blanc and Traminac for whites, and Frankovka (Blaufränkisch), Zweigelt, Pinot Noir, Cabernet Sauvignon and Merlot for reds.', 'src': [t5e4.EU_SLAV]},
    'levels': {'text': 'Slavonija ZOI/PDO (EU PDO-HR-A1660; max 84 hl/ha / 12,000 kg/ha) spans Kvalitetno vino KZP, Vrhunsko vino KZP, predicate sweet grades (from 105° Oe up to 154° Oe dried-berry selection and 127° Oe ice wine), plus sparkling and biser semi-sparkling wines.', 'src': [t5e4.EU_SLAV, t5e4.HR_MIN, t5e4.HR_UPUTA]},
    'area': {'text': 'Hillsides of Papuk, Krndija, Dilj and eastern Bilogora—including the Požega Valley (Vallis Aurea: Venje, Mitrovac, Kaptol, Kutjevo)—on light, well-drained loess and silicate-rich Pleistocene terraces (1,450–1,550 °C growing-season heat sum, 714–890 mm rain).', 'src': [t5e4.EU_SLAV]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Slavonija wines'), 'age': NO_AGE9('Slavonija'),
    'food': NA('Not available: the checked Croatian Ministry of Agriculture and eAmbrosia PDO-HR-A1660 texts name no specific dish pairings.'), 'foods': [],
    'try': [{'id': 'hr-hrvatska-istra', 'why': 'Croatia’s Adriatic peninsula PDO led by Malvazija Istarska'}, {'id': 'hr-dingac', 'why': 'Croatia’s historic Dalmatian coastal red PDO on Pelješac'}, {'id': 'hu-villany', 'why': 'Neighbouring southern Hungarian continental PDO just across the Drava'}],
    'producers': NO_TIERS8('Slavonija'),
}
C['gr-rapsani'] = {
    'checked': '2026-12-26', 'wine': 'PDO Rapsani (dry red Mount Olympus blend)', 'colour': 'Red', 'grape': 'Xinomavro, Krassato, Stavroto',
    'say': [{'text': 'Rapsani', 'na': 'The checked Wines of Greece pages give no phonetic pronunciation guide for this Greek village name.', 'src': [t5e4.WOG_RAP]}],
    'taste': {'text': 'Bright deep ruby red with an intense, clean nose of dried fruit, sweet black fruit, spices and leather notes; velvety, full and balanced on the palate with softening Xinomavro tannins, dense Krassato extract and a very long finish.', 'src': [t5e4.EU_RAP, t5e4.WOG_KRA]},
    'style': {'text': 'Greece’s southernmost Xinomavro PDO: exclusively dry mountain red wine co-blended from three indigenous grapes on the slopes of Mount Olympus.', 'src': [t5e4.WOG_RAP, t5e4.EU_RAP]},
    'grapes': {'text': 'Exclusively a three-grape blend of Xinomavro (contributing acidity, tannin and aromatics), local Olympian Krassato (colour, richness and alcohol) and Stavroto (Ambelakiotiko), traditionally planted in roughly equal thirds.', 'src': [t5e4.WOG_RAP, t5e4.WOG_KRA, t5e4.EU_RAP]},
    'levels': {'text': 'PDO Rapsani (established 1971, EU PDO-GR-A0116; dry red ≥11% abv, ≤4 g/l sugar, max 80 hl/ha) plus Selected / Réserve dry red aged at least 2 years.', 'src': [t5e4.WOG_RAP, t5e4.EU_RAP]},
    'area': {'text': 'Steep mountain slopes on the southeastern foot of Mount Olympus (2,917 m) across Rapsani, Pyrgetos and Ambelakia in Larissa (Thessalia), framing the Pinios River and Vale of Tempe opposite Mount Kissavos.', 'src': [t5e4.WOG_RAP, t5e4.EU_RAP]},
    'temp': RED_TEMP, 'glass': RED_GLASS, 'decant': NO_DEC9('Rapsani wines'),
    'age': {'text': 'Ready on release (at three years or older in some bottlings), and Wines of Greece notes that Rapsani reds can cellar for 10 to 20 years or more.', 'src': [t5e4.WOG_KRA]},
    'food': {'text': 'Wines of Greece pairs PDO Rapsani with rich meat dishes in hearty sauces or grilled lamb.', 'src': [t5e4.WOG_KRA]}, 'foods': ['meat'],
    'try': [{'id': 'gr-naousa', 'why': 'Northern Greek benchmark for 100% Xinomavro reds'}, {'id': 'gr-nemea', 'why': 'Peloponnese flagship dry red PDO from Agiorgitiko'}, {'id': 'gr-mantineia', 'why': 'High-altitude Greek mountain PDO focused on crisp Moschofilero'}],
    'producers': NO_TIERS8('Rapsani'),
}
C['ge-khvanchkara'] = {
    'checked': '2026-12-26', 'wine': 'Khvanchkara (naturally semi-sweet red from Aleksandrouli and Mujuretuli)', 'colour': 'Red', 'grape': 'Aleksandrouli, Mujuretuli',
    'say': [{'text': 'Khvanchkara', 'na': 'The checked National Wine Agency of Georgia and UK GI specifications give no phonetic pronunciation guide for this Georgian name.', 'src': [t5e4.NWA_KH]}],
    'taste': {'text': 'Per the official Georgian and UK GI specification: light to dark ruby colour with a harmonised, fine, velvety palate and pleasant natural semi-sweetness reflecting Aleksandrouli and Mujuretuli fruit.', 'src': [t5e4.NWA_KH, t5e4.UKGI_KH]},
    'style': {'text': 'Georgia’s Appellation of Origin No. 1: a naturally semi-sweet red wine (30–45 g/l residual sugar, ≥11% abv) made by incomplete fermentation on grape skins from late-harvested mountain grapes.', 'src': [t5e4.NWA_KH, t5e4.UKGI_KH]},
    'grapes': {'text': 'Exclusively indigenous Rachan Aleksandrouli and Mujuretuli grown inside the Khvanchkara micro-zone, harvested at ≥24% sugar in late October (no other varieties permitted; max yield 7 t/ha and 650 l/t).', 'src': [t5e4.NWA_KH, t5e4.UKGI_KH, VRE12]},
    'levels': {'text': 'Single protected appellation of origin (Sakpatenti AO No. 1, registered 14 July 2005; UK GI from 31 December 2020) with no quality ladder; grape processing and winemaking must occur inside the micro-zone, with release permitted only from 1 January after harvest.', 'src': [t5e4.NWA_KH, t5e4.UKGI_KH]},
    'area': {'text': 'Sheltered mountain valley along both banks of the River Rioni in Racha’s Ambrolauri district (plus Alpana and Orbeli in Tsageri) at 450–750 m on heat-retaining rocky limestone humus-carbonate and alluvial clay soils.', 'src': [t5e4.NWA_KH, t5e4.UKGI_KH]},
    'temp': {'text': 'Serve lightly chilled, says Wines of Georgia for sweeter Georgian reds. No exact temperature in degrees is given.', 'src': [STY12]},
    'glass': RED_GLASS, 'decant': NO_DEC9('Khvanchkara'), 'age': NO_AGE9('Khvanchkara'),
    'food': NA('Not available: the checked National Wine Agency of Georgia and UK GI Khvanchkara specifications name no specific dish pairings.'), 'foods': [],
    'try': [{'id': 'ge-kindzmarauli', 'why': 'Kakheti’s naturally semi-sweet red appellation made from Saperavi'}, {'id': 'ge-mukuzani', 'why': 'Classic dry Georgian red appellation from Kakheti'}, {'id': 'ge-atenuri', 'why': 'Mountain Kartli appellation in central Georgia'}],
    'producers': NO_TIERS8('Khvanchkara'),
}
C['gb-welsh'] = {
    'checked': '2026-12-26', 'wine': 'Welsh PDO (aromatic cool-climate still wines and bottle-fermented quality sparkling wine)', 'colour': 'Sparkling, white, rosé and red', 'grape': 'Chardonnay, Pinot Noir, Bacchus',
    'say': [{'text': 'Welsh', 'na': 'The checked DEFRA / GOV.UK Welsh PDO pages give no pronunciation guide.', 'src': [t5e4.GB_W_REG]}],
    'taste': {'text': 'Per the DEFRA / EU PDO specification: cool-climate still wines from aromatic varieties marked by pronounced aromatic flavours and crisp, high natural acidity, alongside bottle-fermented quality sparkling wines.', 'src': [t5e4.EU_WEL, t5e4.GB_W_PDO]},
    'style': {'text': 'Northern-latitude British PDO covering both crisp, high-acid aromatic still wines (white, rosé and red) and traditional-method Welsh Quality Sparkling Wine (≥3.5 bar pressure).', 'src': [t5e4.GB_W_REG, t5e4.GB_W_PDO, t5e4.EU_WEL]},
    'grapes': {'text': 'Roughly 80 cool-climate varieties are permitted for Welsh still PDO wine (including Bacchus, Solaris, Phoenix, Rondo, Regent and Seyval); Welsh Quality Sparkling Wine is restricted to six classic varieties—Chardonnay, Pinot Noir, Pinot Noir Précoce, Pinot Meunier, Pinot Blanc and Pinot Gris.', 'src': [t5e4.GB_W_PDO, t5e4.EU_WEL]},
    'levels': {'text': 'Welsh Protected Designation of Origin (EU PDO-GB-A1587 from 29 December 2011; UK GI registered 10 March 2021): covers Welsh Wine (still, ≥8.5% actual abv, ≥4 g/l total acidity) and Welsh Quality Sparkling Wine (second fermentation in bottle, max yield 80 hl/ha).', 'src': [t5e4.GB_W_REG, t5e4.GB_W_PDO, t5e4.GB_QWS, t5e4.EU_WEL]},
    'area': {'text': 'Wales, with all vineyards situated north of 49.9° N near the climatic limit of viticulture, combining long summer daylight hours, moderate temperatures (few days above 30 °C) and a high diurnal range.', 'src': [t5e4.EU_WEL, t5e4.GB_W_PDO]},
    'temp': MIX_TEMP9, 'glass': MIX_GLASS9, 'decant': NO_DEC9('Welsh wines'), 'age': NO_AGE9('Welsh'),
    'food': NA('Not available: the checked DEFRA / GOV.UK Welsh PDO pages and product specification name no specific food pairings.'), 'foods': [],
    'try': [{'id': 'gb-english', 'why': 'Neighbouring UK PDO covering English sparkling and still wines'}, {'id': 'gb-sussex', 'why': 'Dedicated southern English chalk-slope PDO for sparkling and still wines'}, {'id': 'gb-kent', 'why': 'Southeastern English vineyard county known for traditional-method sparkling wine'}],
    'producers': NO_TIERS8('Welsh'),
}

if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True)
    lost = sorted({f.stem for f in OUT.glob('*.json')} - set(C))
    assert not lost, f'these published pages have no source here and would be deleted: {lost}. Nothing was changed.'
    # owner decision, 17 Dec 2026: no prices anywhere in the app (the owner has no price information to stand behind).
    # Fail instead of silently dropping, so a price can never be written into the source again unnoticed.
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
    import r2_curated_parity
    r2_curated_parity.apply(C)
    for rid, c in C.items():
        no_price(c, rid)
    pages = {}  # everything is checked before the first file is written
    for rid, c in sorted(C.items()):
        assert (ROOT / f'data/regions/{rid}.json').exists(), rid
        assert set(c.get('foods', [])) <= set(FOOD_TAGS), f'{rid}: unknown food tag'
        for t in c.get('try', []):
            assert (ROOT / f'data/regions/{t["id"]}.json').exists(), t['id']
        c = {'id': rid, 'kind': 'typical', 'checked': ACC, **c}
        pages[rid] = json.dumps(c, ensure_ascii=False, indent=1)
    for rid, text in pages.items():
        (OUT / f'{rid}.json').write_text(text)
    (ROOT / 'data/web/curated.json').write_text(json.dumps(sorted(C), separators=(',', ':')))
    # small index for the filter page: food tags per covered region
    (ROOT / 'data/web/curated_facets.json').write_text(json.dumps({'food_tags': FOOD_TAGS, 'regions': {
        rid: {k: v for k, v in (('fd', c.get('foods')),) if v} for rid, c in sorted(C.items())}}, ensure_ascii=False))
    print(f'{len(C)} curated regions written')
