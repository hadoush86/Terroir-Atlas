"""P4 of the polish pass (23 Dec 2026): decanting, keeping and producers from official wine bodies only.

A row about the region itself is a plain sourced row. Advice that a body gives for a wider area (all Bordeaux, all of
Austria) or for a grape in general keeps the "general guide" label and names that area in its first words.
Where no official advice was found the row that was there stays; SEARCHED says where we looked. No prices.
The page's own "checked" date is the day the whole page was read again, so it stays; each new row carries its own date.
The rows reach the pages through build_curated.py, which applies this file last. Change a row here, never in data/curated.

Run: python3 pipeline/src/p4_gaps.py [page id ...]   writes the producer lists in data/wines (all when none is named)
     python3 pipeline/src/build_curated.py           writes the rows
"""
import json, pathlib, sys
import p4_rows
import p4_sounds

ROOT = pathlib.Path(__file__).resolve().parents[2]
WIN, WEB = ROOT / 'data/wines', ROOT / 'data/web'
ACC = '2026-12-23'


def S(url, title, publisher, tier='official'):
    return {'url': url, 'title': title, 'publisher': publisher, 'accessed': ACC, 'tier': tier}


def local(text, *src): return {'text': text, 'src': list(src)}
def wide(text, *src): return {'text': text, 'src': list(src), 'general': True}


CIVB = S('https://www.bordeaux.com/en/wine-tasting-basics/serve/', 'How to serve wine: tips and best practices', 'Conseil Interprofessionnel du Vin de Bordeaux (bordeaux.com)')
LOIRE = S('https://www.vinsdeloire.fr/en/wine-encyclopedia/conservation/uncork-refresh-and-decant-loire-wine', 'Uncork, refresh and decant a Loire wine', 'InterLoire (Vins de Loire)')
BIVB = S('https://www.bourgogne-wines.com/tips-and-tastings/choosing-and-serving-wine/serving-wine/using-a-carafe-or-decanter/using-a-carafe-or-decanter-to-express-the-full-aromatic-personality-of-a-wine,3463,17601.html', 'Using a carafe or decanter', 'BIVB, bourgogne-wines.com')
AUSTRIA = S('https://www.oesterreichwein.at/fileadmin/user_upload/PDF/Schulungsunterlage_2020_03_DE_Web_Auszug_Verkostung.pdf', 'Österreich Wein intensiv, training handbook, March 2020, p. 121 (in German)', 'Austrian Wine (Österreich Wein Marketing)')
WA_SERVE = S('https://www.australianwine.com/experience/articles/how-to-serve-wine-like-an-expert', 'How to serve wine like an expert', 'Wine Australia')
RHONE = S('https://www.vins-rhone.com/en/cotes-du-rhone-cru-aoc-chateauneuf-du-pape', 'Châteauneuf-du-Pape, with the advice on opening and decanting Rhône wines', 'Inter Rhône (Vins Rhône)')
WOSA = S('https://www.wosa.co.za/wosadocs/WINE_WISE_English.pdf', 'Wine Wise, training book, pp. 37 and 60', 'Wines of South Africa')
MARLB = S('https://www.marlboroughwinenz.com/varieties', 'Varieties', 'Wine Marlborough (regional wine body)')
WBC = S('https://winebc.com/taste_terroir/ageability-of-bc-wine/', 'Ageability of BC wine (17 November 2021)', 'Wines of British Columbia')
RRD = S('https://riberaruedawine.com/styles-of-d-o-ribera-del-duero-wines/', 'Styles of D.O. Ribera del Duero wines', 'Ribera y Rueda (joint site of DO Ribera del Duero and DO Rueda)')
ICEX_PRI = S('https://www.foodswinesfromspain.com/en/wine/articles/2021/april/power-and-glory-the-red-wines-of-priorat', 'Power and glory: the red wines of Priorat', 'Foods and Wines from Spain (ICEX)')
WOFA_AGE = S('https://blog.winesofargentina.com/destacadas/why-keep-argentine-vintage-wines/', 'Why keep Argentine vintage wines (1 March 2021)', 'Wines of Argentina')
YT_GOV = S('https://www.yantai.gov.cn/col/col50727/art/2026/art_820d1f0d4b234670a3e2230999627095.html', 'Press conference on the Yantai wine industry, 28 April 2026 (in Chinese)', 'Yantai Municipal Government')

BORDEAUX_DECANT = 'General guide for Bordeaux wine: a young wine can go into a decanter from a few minutes to several hours ahead. From about ten years old, smell it first and use a carafe only if air helps; a fragile old wine is best left in its bottle.'
RHONE_DECANT = 'General guide for Rhône wine: pour young wines, reds above all, into a wide decanter, or open them a few hours ahead. Pour an old wine gently into a narrow one, because too much air can weaken it.'

ROWS = {
    # ---- hero pages
    'ar-mendoza': {'age': local('Good Malbec keeps for ten years. Malbec from 26 Mendoza vineyards, bottled in 2010, still showed its own aromas a decade later in a trial by the Catena Institute, a wine family’s research body.', WOFA_AGE)},
    'at-wachau': {'decant': wide('General guide for Austrian white wine: air helps powerful whites that are still young and closed or that aged in barrel, from about 12.5% alcohol. It can also cost scent, so use a narrow decanter for older wines. No time is given.', AUSTRIA)},
    'au-barossa-valley': {'decant': wide('General guide for Australian wine: about 30 to 60 minutes in a decanter for young, heavier reds such as Shiraz. Delicate older wines need less; taste first.', WA_SERVE)},
    'ca-okanagan-valley': {'age': wide('General guide for British Columbia wine: the best bottles can keep for up to 10 years, and a few have been opened at 20. No figure is given for the Okanagan alone.', WBC)},
    'es-priorat': {'age': local('Powerful red blends of Garnacha and Cariñena that are made to age. The official source gives no number of years.', ICEX_PRI)},
    'es-ribera-del-duero': {'age': local('Reserva and Gran Reserva can go on developing in the bottle for decades after they are released. Joven wines are aged little or not at all before sale. No number of years is given for Joven or Crianza.', RRD)},
    'fr-bourgogne': {'decant': local('Optional. A very young or closed wine can spend a couple of hours in a wide carafe, and powerful whites aged in oak gain from it too. Decant an old wine just before you taste it.', BIVB)},
    'fr-chateauneuf-du-pape': {'decant': wide(RHONE_DECANT, RHONE)},
    'fr-pauillac': {'decant': wide(BORDEAUX_DECANT, CIVB)},
    'fr-sancerre': {'decant': wide('General guide for Loire wine: decant one to two hours before serving; powerful whites gain from it too. Pour old wines gently off their deposit.', LOIRE)},
    'nz-marlborough': {'age': local('Most Marlborough Sauvignon Blanc is fermented cool in stainless steel for fresh drinking; oak fermentation or maturation adds ageing potential, says Wine Marlborough. No number of years is given.', MARLB)},
    'za-stellenbosch': {'age': wide('General guide for South African Cabernet Sauvignon: the best need at least five years in bottle. No figure is given for Stellenbosch or for its blends.', WOSA),
                        'decant': wide('General guide for South African wine: an aged wine can be decanted to leave its deposit behind. No time is given.', WOSA)},
}

# looked for on 2026-12-23, no official advice found; the general row that was there stays
SEARCHED = {
    'decant': {
        'ar-mendoza': 'Wines of Argentina (site and blog), INV, Mendoza government', 'de-rheingau': 'DWI (handbook, site), VDP, rheingau.com',
        'es-priorat': 'DOQ Priorat, ICEX, Turisme Priorat', 'es-ribera-del-duero': 'riberadelduero.es, riberaruedawine.com, ICEX',
        'hu-tokaj': 'Wines of Hungary, Tokaj sites', 'it-barbaresco': 'Consorzio, Enoteca Regionale, Strada del Barolo, Ente Turismo',
        'nz-marlborough': 'nzwine.com, marlboroughwinenz.com', 'cl-valle-del-maipo': 'Wines of Chile, Marca Chile, Chile Travel',
        'cn-yantai-pu-tao-jiu': 'Yantai government, Yantai wine bureau', 'ca-okanagan-valley': 'winebc.com', 'us-willamette-valley': 'oregonwine.org, willamettewines.com'},
    'age': {'cl-valle-del-maipo': 'Wines of Chile, Marca Chile, Chile Travel', 'cn-yantai-pu-tao-jiu': 'Yantai government, Yantai wine bureau'},
}

APR = lambda slug, name: S(f'https://valedosvinhedos.com.br/experiencia/{slug}', f'{name}, winery page (in Portuguese)', 'APROVALE, the winegrowers’ association of the Vale dos Vinhedos')
PRODUCERS = {
    'br-vale-dos-vinhedos': {
        'list': [(n, APR(s, n), w) for n, s, w in (('Casa Valduga', 'casa-valduga-complexo-enoturistico', 'https://www.casavalduga.com.br'), ('Lidio Carraro', 'lidio-carraro-vinicola-boutique', 'https://www.lidiocarraro.com/br'),
            ('Pizzato', 'pizzato', 'https://www.pizzato.net/'), ('Vinhos Don Laurindo', 'vinhos-don-laurindo', 'https://www.donlaurindo.com.br/'), ('Vinícola Miolo', 'vinicola-miolo', 'https://www.miolo.com.br/'))],
        'selection': 'A selection of well-known wineries, in no order of quality; each one has its own page on the site of APROVALE, the association that manages the designation. Being listed does not mean that every wine a winery makes carries the D.O. name.',
        'tiers': 'Five wineries are listed under Producers to know; no official producer ranking exists.'},
    'cn-yantai-pu-tao-jiu': {
        'list': [(n, YT_GOV, None) for n in ('Changyu (张裕)', 'Junding (君顶)', 'Domaine de Long Dai (瓏岱)', 'Longting (龙亭)', 'Taoniuling (逃牛岭)')],
        'selection': 'A selection of wineries that the Yantai city government named at its press conference on the wine industry, in no order of quality. Being named there does not mean that every wine a winery makes carries the protected name.',
        'tiers': 'Five wineries are listed under Producers to know; no official producer ranking exists.'},
}


# ---- Tier 1, with the hero and Tier 1 rows that rested only on a producer, a shop or a wine guide (replaced at the
# owner's word: official source where there is one, otherwise the labelled general guide by grape or wine)
WF = 'https://winefolly.com/grapes/'
GRAPES = {  # name on the page: (Wine Folly page, keeps for, decanting); figures read on 23 Dec 2026
    'Baga': ('baga', '10 or more years', '60'), 'Alicante Bouschet': ('alicante-bouschet', '5–10 years', '30'), 'Aragonez (Tempranillo)': ('tempranillo', '10 or more years', '60'),
    'Cabernet Franc': ('cabernet-franc', '5–10 years', '30'), 'Cabernet Sauvignon': ('cabernet-sauvignon', '10 or more years', '60'),
    'Chardonnay': ('chardonnay', '5–10 years', '0'), 'Chenin Blanc': ('chenin-blanc', '10 or more years', '0'), 'Frappato': ('frappato', '1–3 years', '0'),
    'Malbec': ('malbec', '5–10 years', '30'), 'Merlot': ('merlot', '10 or more years', '30'), 'Nebbiolo': ('nebbiolo', '10 or more years', '60'),
    'Nero d’Avola': ('nero-davola', '10 or more years', '60'), 'Pinot Noir': ('pinot-noir', '10 or more years', '30'),
    'Sangiovese': ('sangiovese', '10 or more years', '30'), 'Sauvignon Blanc': ('sauvignon-blanc', '3–5 years', '0'),
    'Garnacha': ('grenache', '10 or more years', '30'), 'Grenache': ('grenache', '10 or more years', '30'), 'Cannonau (Grenache)': ('grenache', '10 or more years', '30'), 'Monastrell': ('monastrell-mourvedre', '10 or more years', '60'),
    'Garnacha Tintorera (Alicante Bouschet)': ('alicante-bouschet', '5–10 years', '30'), 'Bobal': ('bobal', '5–10 years', '30'), 'Viognier': ('viognier', '3–5 years', '0'), 'Dolcetto': ('dolcetto', '3–5 years', '30'),
    'Aglianico': ('aglianico', '10 or more years', '60'), 'Negroamaro': ('negroamaro', '5–10 years', '30'), 'Verdicchio': ('verdicchio', '1–3 years', '0'), 'Turbiana (Verdicchio)': ('verdicchio', '1–3 years', '0'),
    'Arneis': ('arneis', '0–3 years', '0'), 'Gamay': ('gamay', '3–5 years', '30'), 'Grechetto': ('grechetto', '3–5 years', '0'), 'Garganega': ('garganega', '5–10 years', '0'), 'Barbera': ('barbera', '5–10 years', '30'),
    'Pinot Grigio (Pinot Gris)': ('pinot-gris', '3–5 years', '0'), 'Pinot Nero (Pinot Noir)': ('pinot-noir', '10 or more years', '30'), 'Friulano': ('friulano', '3–5 years', '0'),
    'Ribolla Gialla': ('ribolla-gialla', '3–5 years', '0'), 'Schiava': ('schiava', '1–3 years', '0'), 'Gewürztraminer': ('gewurztraminer', '3–5 years', '0'),
    'Shiraz': ('syrah', '10 or more years', '60'), 'Syrah': ('syrah', '10 or more years', '60'), 'Tempranillo': ('tempranillo', '10 or more years', '60')}


def _and(xs): return xs[0] if len(xs) == 1 else ', '.join(xs[:-1]) + ' and ' + xs[-1]


def _src(names):
    seen = {}
    for n in names: seen.setdefault(GRAPES[n][0], n)
    return [S(f'{WF}{g}/' if g != 'baga' else 'https://winefolly.com/baga/', f'{n.split(" (")[-1].strip(")") if "(" in n else n}: how to serve', 'Wine Folly', 'reliable') for g, n in seen.items()]


def keep_grape(*names, more=''):
    by = {}
    for n in names: by.setdefault(GRAPES[n][1], []).append(n)
    return wide('General guide by grape, not a rule of the region. Good bottles can keep: ' + '; '.join(f'{_and(v)} {k}' for k, v in by.items()) + '.' + more, *_src(names))


def decant_grape(*names):
    t = {k: [n for n in names if GRAPES[n][2] == k] for k in ('30', '60', '0')}
    a = [f'{_and(t[k])} about {w}' for k, w in (('30', '30 minutes'), ('60', 'an hour')) if t[k]]
    s = ('; '.join(a) + ' in a decanter.') if a else ''
    return wide(' '.join(x for x in ('General guide by grape, not a rule of the region.', s, f'{_and(t["0"])}: no decanting needed.' if t['0'] else '') if x), *_src(names))


def no_decant(wine, slug): return wide(f'General guide for {wine}: no decanting needed.', S(f'https://winefolly.com/wines/{slug}/', f'{wine}: how to serve', 'Wine Folly', 'reliable'))


ONT = S('https://winecountryontario.ca/wp-content/uploads/2025/09/ENGLISH-Wine-Country-Ontario-Our-Story-2015-Final.pdf', 'Wine Country Ontario: Our Story (2015)', 'Wine Country Ontario')
GODELLO = S('https://www.foodswinesfromspain.com/en/wine/articles/2021/february/getting-to-know-the-grapes-godello', 'Getting to know the grapes: Godello (17 February 2021)', 'Foods and Wines from Spain (ICEX)')
RIOJA_CLASS = S('https://riojawine.com/en-gb/the-designation/classification/', 'Classification (ageing categories)', 'Consejo Regulador DOCa Rioja (riojawine.com)')
RIOJA_BLOG = S('https://riojawine.com/en-gb/blog/reserva-or-crianza-how-do-they-differ/', 'Reserva or Crianza? How do they differ?', 'Consejo Regulador DOCa Rioja (riojawine.com)')
VALE_RULES = S('https://www.gov.br/inpi/pt-br/servicos/indicacoes-geograficas/arquivos/cadernos-de-especificacoes-tecnicas/ValedosVinhedosDO.pdf', 'Caderno de Especificações Técnicas, D.O. Vale dos Vinhedos, Art. 5', 'INPI, Instituto Nacional da Propriedade Industrial (Brazil)')
for _s in (RIOJA_CLASS, RIOJA_BLOG): _s['accessed'] = '2026-12-17'  # moved with their text, not read again
VALE_RULES['accessed'] = '2026-12-18'
ONTARIO_AGE = 'General guide for Ontario wine: some Chardonnay ages well for over 10 years, and Riesling often ages very well. Some Cabernet Franc is made to drink early; the more structured bottles can be kept. No figure is given for {} alone.'
BC_AGE = 'General guide for British Columbia wine: the best bottles can keep for up to 10 years, and a few have been opened at 20. No figure is given for {} alone.'

TIER1 = {
    # "Keeps for" gave the ageing before sale: that rule stays in the official specification (or moves to Oak), and the row now says how long a bottle keeps
    'br-vale-dos-vinhedos': {'age': local('Sparkling wine is best within 3 years. Reds named after a single grape age well in the bottle; no number of years is given.', S('https://www.alice.cnptia.embrapa.br/alice/bitstream/doc/1142177/1/IGs-RS-Cap5.pdf', 'The geographical indications of Rio Grande do Sul, chapter 5, pp. 83–84 (in Portuguese)', 'Embrapa (Brazilian Agricultural Research Corporation)')),
        'oak': local('Barrels only, where wood is used. Before sale, reds age for at least 12 months, counted from 1 March of the harvest year, and sparkling wines spend at least 9 months on their yeast.', VALE_RULES),
        'decant': decant_grape('Merlot', 'Chardonnay')},
    'fr-champagne': {'age': local('It is ready to drink when you buy it, but it can keep for several more years. Store it at a steady 10–15 °C, away from light.', S('https://www.champagne.fr/en/enjoying-champagne/prepare-to-enjoy-champagne/storing-champagne', 'Storing Champagne', 'Comité Champagne'))},
    'it-barolo': {'age': keep_grape('Nebbiolo')},
    'it-chianti-classico': {'age': keep_grape('Sangiovese')},
    'es-rioja': {'age': local('A Crianza is best in its first few years; a Reserva is ready to drink but can be kept a few years.', RIOJA_BLOG),
        'oak': local('Ageing before sale, by the rules: Crianza at least 2 years, 1 of them in 225-litre oak casks; Reserva 3 years, at least 1 in oak and 6 months in bottle; Gran Reserva 5 years, 2 in oak and 2 in bottle.', RIOJA_CLASS)},
    'it-chianti': {'age': local('Young Chianti is drunk fresh, while structured sub-zone and Riserva wines keep for medium to long ageing.',
        dict(S('https://www.consorziovinochianti.it/le-tipologia-di-chianti/', 'Le tipologie di Chianti', 'Consorzio Vino Chianti (consorziovinochianti.it)'), accessed='2026-12-18'), dict(S('https://www.consorziovinochianti.it/identikit-chianti/', 'Identikit Chianti', 'Consorzio Vino Chianti (consorziovinochianti.it)'), accessed='2026-12-18'))},
    'es-ribera-del-duero': {'age': local('Reserva and Gran Reserva can go on developing in the bottle for decades after they are released. No number of years is given for Joven or Crianza.', RRD)},
    # other hero rows
    'au-margaret-river': {'decant': wide('General guide for Australian wine: about 30 to 60 minutes in a decanter for young, heavier reds. Delicate older wines need less; taste first.', WA_SERVE)},
    'pt-vinho-verde': {'decant': no_decant('Vinho Verde', 'vinho-verde')},
    # Tier 1
    'ar-valle-de-uco': {'age': wide('General guide for Mendoza wine: good Malbec keeps for ten years. No figure is given for the Valle de Uco alone.', WOFA_AGE), 'decant': decant_grape('Malbec', 'Chardonnay')},
    'at-burgenland': {'decant': wide('General guide for Austrian red wine: air helps tannic reds that are still young and closed or that aged in barrel, from about 12.5% alcohol. It also costs scent, so most Pinot Noir is best without, and older wines need a narrower decanter. No time is given.', AUSTRIA)},
    'at-kamptal': {'decant': wide('General guide for Austrian white wine: air helps powerful whites that are still young and closed or that aged in barrel, from about 12.5% alcohol. It can also cost scent, so use a narrow decanter for older wines. No time is given.', AUSTRIA)},
    'au-hunter-valley': {'decant': wide('General guide for Australian wine: about 30 to 60 minutes in a decanter for young, heavier reds such as Shiraz. Delicate older wines need less; taste first.', WA_SERVE)},
    'ca-fraser-valley': {'age': wide(BC_AGE.format('the Fraser Valley'), WBC)},
    'ca-vancouver-island': {'age': wide(BC_AGE.format('Vancouver Island'), WBC)},
    'ca-niagara-peninsula': {'age': wide(ONTARIO_AGE.format('the Niagara Peninsula'), ONT)},
    'ca-lake-erie-north-shore': {'age': wide(ONTARIO_AGE.format('the Lake Erie North Shore'), ONT)},
    'ca-prince-edward-county': {'age': wide(ONTARIO_AGE.format('Prince Edward County'), ONT)},
    'cl-valle-del-limari': {'age': keep_grape('Chardonnay', 'Syrah', 'Pinot Noir')},
    'cn-helanshan-dong-lu-pu-tao-jiu': {'age': keep_grape('Cabernet Sauvignon', 'Chardonnay')},
    'es-bierzo': {'age': local('Reds from Mencía can age well; no number of years is given. Godello is usually at its best at 3 to 5 years old.', S('https://www.foodswinesfromspain.com/content/icex-foodswines/en/wine/articles/2020/november/getting-to-know-mencia-the-starring-red-grape-of-bierzo-do.html', 'Getting to know Mencía, the starring red grape of Bierzo DO (November 2020)', 'Foods and Wines from Spain (ICEX)'), GODELLO)},
    'es-cava': {'decant': no_decant('Cava', 'cava')},
    'es-jerez-xeres-sherry': {'decant': no_decant('Sherry', 'sherry')},
    'es-penedes': {'age': local('Most whites: within the year after bottling. Whites aged in barrel: 2–5 years. Reds: 4–5 years, depending on the vintage and the grape.', S('https://dopenedes.cat/en/dopenedes/', 'DO Penedès: the wines', 'Consell Regulador DO Penedès'))},
    'es-rias-baixas': {'age': local('Albariño’s good acidity lets it age much better than most white wines. No number of years is given.', S('https://doriasbaixas.com/en/the-wines-of-d-o-rias-baixas/', 'The wines of D.O. Rías Baixas', 'Consejo Regulador D.O. Rías Baixas'))},
    'es-rueda': {'age': local('Most whites are made to drink soon. Verdejo with high acidity, or aged for longer or in oak, keeps better. No number of years is given.', S('https://riberaruedawine.com/article/cellared-wine-for-the-ages/', 'Cellared: wine for the ages', 'Ribera y Rueda (joint site of DO Ribera del Duero and DO Rueda)'))},
    'es-valdeorras': {'age': wide('General guide for Spanish Godello: usually at its best at 3 to 5 years old. No figure is given for Valdeorras alone or for its reds.', GODELLO)},
    'fr-anjou': {'age': None},
    'fr-bordeaux': {'decant': local(BORDEAUX_DECANT.replace('General guide for Bordeaux wine: a young', 'A young'), CIVB)},
    'fr-pomerol': {'decant': wide(BORDEAUX_DECANT, CIVB)},
    'fr-cahors': {'age': local('Made to age, over the long term too. No number of years is given.', S('https://www.inao.gouv.fr/node/2108/printable/pdf', 'Cahors, product page (in French)', 'INAO'))},
    'fr-madiran': {'age': local('Very well suited to ageing. No number of years is given.', S('https://www.inao.gouv.fr/node/37689/printable/pdf', 'Madiran, product page (in French)', 'INAO'))},
    'fr-chinon': {'age': local('Red: 10 years. No figure is given for white or rosé.', S('https://www.vinsdeloire.fr/en/loire-wines/chinon', 'Chinon', 'InterLoire (Vins de Loire)'))},
    'fr-cotes-de-provence': {'age': wide('General guide for Provence wine: rosés made for ageing are on average 3 to 5 years old. Reds grow fuller after a few years. No figure is given for reds, whites or young rosés.', S('https://www.vinsdeprovence.com/files/c283a3fa/12_2016_vins_de_provence_guide_pratique_fr.pdf', 'Practical guide to Provence wines, December 2016, pp. 22–23 and 32–33 (in French)', 'Conseil Interprofessionnel des Vins de Provence'))},
    'fr-cotes-du-rhone': {'age': local('Syrah and Mourvèdre give reds a structure that suits ageing. No number of years is given.', S('https://www.vins-rhone.com/en/rhone-valley-vineyards/appellations/aoc-cotes-du-rhone', 'AOC Côtes du Rhône', 'Inter Rhône (Vins Rhône)')),
        'decant': local('Pour young wines, reds above all, into a wide decanter, or open them a few hours ahead. Pour an old wine gently into a narrow one.', S('https://www.vins-rhone.com/en/rhone-valley-vineyards/appellations/aoc-cotes-du-rhone', 'AOC Côtes du Rhône', 'Inter Rhône (Vins Rhône)'))},
    'fr-hermitage': {'decant': wide(RHONE_DECANT, RHONE)},
    'fr-languedoc': {'age': local('Red AOC Languedoc: 2–5 years, and 4–8 years in great vintages. White and rosé: drink them young.', S('https://old.languedoc-wines.com/languedoc-degustation/conseils/conseils-en-matiere-de-conservation', 'Advice on keeping wine (in French)', 'CIVL (Conseil Interprofessionnel des Vins du Languedoc)'))},
    'hr-hrvatska-istra': {'age': keep_grape('Merlot', 'Cabernet Sauvignon', more=' It gives no figure for Malvazija istarska or Teran.')},
    'hu-eger': {'age': local('Bikavér Superior and Grand Superior gain from another 5–10 years in the cellar. No figure is given for other wines.', S('https://winesofhungary.hu/grape-varieties/black-grape-varieties-red-wine-styles/egri-bikaver', 'Egri Bikavér', 'Wines of Hungary'))},
    'hu-villany': {'age': 'VILLANY', 'decant': decant_grape('Cabernet Franc', 'Merlot')},
    'in-nashik': {'age': keep_grape('Sauvignon Blanc', 'Shiraz', 'Cabernet Sauvignon')},
    'it-cerasuolo-di-vittoria': {'age': keep_grape('Nero d’Avola', 'Frappato', more=' It gives no figure for the blend.')},
    'it-franciacorta': {'age': local('Basic bottles are best within a few years. Millesimato and Riserva can be at their best even after ten years.', S('https://franciacorta.wine/it/magazine/news/come-bere-franciacorta-servizio-calice-conservazione/', 'How to drink Franciacorta: serving, glass and keeping (in Italian)', 'Consorzio Franciacorta')), 'decant': no_decant('Franciacorta', 'franciacorta')},
    'it-umbria': {'age': keep_grape('Sangiovese')},
    'lb-bekaa-valley': {'decant': decant_grape('Syrah', 'Cabernet Sauvignon')},
    'pt-alentejo': {'age': local('Can be drunk young or kept. The wines age well, above all those from Reguengos. No number of years is given.', S('https://issuu.com/vinhosdoalentejo/docs/descub_v_alentejo_2020_uk_lowres', 'Discover the wines of Alentejo (2020)', 'Vinhos do Alentejo (Comissão Vitivinícola Regional Alentejana)')), 'decant': decant_grape('Alicante Bouschet', 'Aragonez (Tempranillo)', 'Syrah')},
    'pt-madeira': {'decant': no_decant('Madeira', 'madeira')},
    'us-finger-lakes': {'age': local('It depends on the year. The 2019 whites should keep well, and the reds picked in September 2019 have the fruit and structure for it. No number of years is given.', S('https://newyorkwines.org/wp-content/uploads/2026/03/New-York-Wine-Reference-Guide-2026-v1.pdf', 'New York Wine Reference Guide 2026, p. 45', 'New York Wine & Grape Foundation'))},
    'us-paso-robles': {'decant': local('Young reds: about 30 minutes, or two to three hours if they show little character. Reds of ten years or more: pour them off their deposit and serve soon. Whites generally need no decanting.', S('https://pasowine.com/tips-wine-tools/', 'Wine tools, by Joel Peterson (6 October 2015)', 'Paso Robles Wine Country Alliance'))},
    'us-texas-hill-country': {'age': keep_grape('Tempranillo', 'Cabernet Sauvignon', 'Sangiovese'), 'decant': decant_grape('Sangiovese', 'Tempranillo', 'Cabernet Sauvignon')},
    'us-walla-walla-valley': {'age': wide('General guide for Washington State wine: it depends on the year. The official notes gave the structured wines of 2007 about ten years. No figure is given for Walla Walla alone.', S('https://www.washingtonwine.org/resource/vintages-30-year-overview/', 'Vintages: 40-year overview', 'Washington State Wine Commission')), 'decant': decant_grape('Merlot', 'Cabernet Franc', 'Cabernet Sauvignon', 'Syrah')},
    'za-swartland': {'decant': wide('General guide for South African wine: an aged wine can be decanted to leave its deposit behind. No time is given.', WOSA)},
}
# sources that already stood under these rows (read 2026-12-22), written out so that this file does not read its own output
SEEN = lambda url, title, publisher: dict(S(url, title, publisher), accessed='2026-12-22')
TIER1['fr-anjou']['age'] = local('Drink it young. Reds are best within three years.', SEEN('https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/5342', 'Cahier des charges: Anjou', "INAO / Ministère de l'Agriculture, via European Commission eAmbrosia"), S('https://www.vinsdeloire.fr/en/loire-wines/anjou', 'Anjou', 'InterLoire (Vins de Loire)'))
VILLANY = S('https://winesofhungary.hu/grape-varieties/black-grape-varieties-red-wine-styles/villanyi-franc', 'Villányi Franc', 'Wines of Hungary')
TIER1['hu-villany']['age'] = local('Young Portugieser: within a couple of years. The best Villányi Franc can go on developing for 10–15 years.', SEEN('https://bor.hu/en/portugieser/', 'Portugieser', 'Wines of Hungary (bor.hu, Hungarian wine marketing agency)'), SEEN('https://boraszat.kormany.hu/download/6/6c/62000/VILL%C3%81NY_term%C3%A9kle%C3%ADr%C3%A1s%205-v%C3%A1ltozat%20kn.pdf', 'Villány: product specification, version 5, for grapes picked after 1 August 2019 (in Hungarian)', 'Ministry of Agriculture of Hungary'), VILLANY)
for _i, _r in TIER1.items(): ROWS.setdefault(_i, {}).update(_r)

for _k, _d in {
    'decant': {'hu-eger': 'Wines of Hungary', 'pt-alentejo': 'Vinhos do Alentejo, ViniPortugal', 'us-finger-lakes': 'New York Wine & Grape Foundation', 'us-walla-walla-valley': 'Washington State Wine Commission, Walla Walla Valley Wine Alliance',
               'ca-nova-scotia': 'Wines of Nova Scotia', 'hr-hrvatska-istra': 'Istria tourist board, Vinistra', 'it-barolo': 'Consorzio, Strada del Barolo', 'it-chianti-classico': 'Consorzio Vino Chianti Classico',
               'gb-sussex': 'WineGB', 'us-sonoma-valley': 'Sonoma County Vintners', 'es-cava': 'cava.wine (Consejo Regulador)', 'es-jerez-xeres-sherry': 'sherry.wine (Consejo Regulador)', 'it-franciacorta': 'franciacorta.wine (Consorzio)',
               'pt-madeira': 'IVBAM, ViniPortugal', 'hu-villany': 'Wines of Hungary', 'us-texas-hill-country': 'Texas Wine and Grape Growers Association (web search)', 'lb-bekaa-valley': 'web search for Lebanon’s wine bodies', 'fr-cahors': 'INAO, IVSO', 'fr-madiran': 'INAO, IVSO'},
    'age': {'it-barolo': 'Consorzio, Strada del Barolo', 'it-chianti-classico': 'Consorzio Vino Chianti Classico', 'hr-hrvatska-istra': 'Istria tourist board, Vinistra', 'it-cerasuolo-di-vittoria': 'official specification', 'it-umbria': 'Umbria tourism portal, Consorzio Montefalco',
            'in-nashik': 'web search only; no official wine body gives advice', 'cn-helanshan-dong-lu-pu-tao-jiu': 'Ningxia government and press', 'cl-valle-del-limari': 'Wines of Chile', 'us-texas-hill-country': 'Texas Wine and Grape Growers Association (web search)', 'gb-sussex': 'WineGB'}}.items(): SEARCHED[_k].update(_d)

UNRANKED = '{} wineries are listed under Producers to know; no official producer ranking exists.'
WORDS = {2: 'Two', 3: 'Three', 4: 'Four', 5: 'Five'}


def makers(lst, where): return {'list': lst, 'selection': f'A selection of wineries {where}, in no order of quality. Being named there does not mean that every wine a winery makes carries the protected name.', 'tiers': UNRANKED.format(WORDS[len(lst)])}


MF = lambda slug, n: S(f'https://www.consorziomontefalco.it/{slug}/', f'{n}, member page (in Italian)', 'Consorzio Tutela Vini Montefalco')
CR = lambda slug, n: S(f'https://www.winesofcrete.gr/en/wineries/{slug}/', f'{n}, member page', 'Wines of Crete')
UM = lambda slug, n: S(f'https://www.umbriatourism.it/{slug}', f'{n}, producer page', 'Umbria Region tourism portal (umbriatourism.it)')
GE = lambda slug, n: S(f'https://www.winesgeorgia.com/domaine/{slug}/', f'{n}, winery page', 'Wines of Georgia')
PM = lambda slug, n: S(f'https://www.consorziotutelaprimitivo.com/soci/{slug}/', f'{n}, member page (in Italian)', 'Consorzio di Tutela del Primitivo di Manduria')
GA = lambda slug, n: S(f'https://places.georgia.travel/en/establishments/{slug}', n, 'Georgian National Tourism Administration')
ABR = S('https://www.vinidabruzzo.it/produttori/?lang=en', 'Producers', 'Consorzio Tutela Vini d’Abruzzo')
PAT = S('https://blog.winesofargentina.com/destacadas/patagonian-wine-trail/', 'Patagonian wine trail (12 February 2025)', 'Wines of Argentina')
SJ = S('https://sisanjuan.gob.ar/turismo-y-cultura/2019-04-11/13883-10-bodegas-sanjuaninas-fueron-distinguidas-por-su-excelente-oferta-enoturistica', 'San Juan wineries honoured for wine tourism, 11 April 2019 (in Spanish)', 'Government of San Juan')
LR = S('https://turismo.larioja.gob.ar/bodegas-turisticas-2024', 'Wineries to visit, 2024 (in Spanish)', 'La Rioja Province, tourism')
CB = S('https://www.doconcadebarbera.com/explore-our-wineries/?lang=en', 'Explore our wineries', 'Consell Regulador DO Conca de Barberà')
SX = S('https://wsa.winegb.co.uk/approved-wine-list', 'Approved wine list', 'WineGB (Wines of Great Britain)')
BL = S('https://bgld.lko.at/weinpr%C3%A4mierung-burgenland-2024-die-landessieger-des-gr%C3%B6%C3%9Ften-weinwettbewerbs-stehen-fest+2400+4044643', 'Burgenland wine awards 2024: the state winners (in German)', 'Burgenland Chamber of Agriculture')
CG = S('https://api.pr.sebrae.com.br/storage/comunidade/anexos/3593/Rota%20dos%20Vinhos%20da%20Campanha%20Ga%C3%BAcha.pdf', 'Wine route of the Campanha Gaúcha, brochure (in Portuguese)', 'SEBRAE')
CT = S('https://chile.travel/blog/valles-vitivinicolas-las-mejores-rutas-de-vino-en-chile-2/', 'Wine valleys: the best wine routes in Chile (in Spanish)', 'Chile Travel')
CET = S('https://chileestuyo.cl/las-mejores-actividades-para-celebrar-el-dia-del-vino-2024-en-regiones/', 'Wine Day 2024 in the regions (in Spanish)', 'Chile es Tuyo (SERNATUR, Chile’s national tourism service)')

PRODUCERS.update({
    'it-montefalco': makers([(n, MF(s, n), w) for n, s, w in (('Antonelli San Marco', 'antonelli', 'https://www.antonellisanmarco.it'), ('Arnaldo Caprai', 'arnaldo-caprai', 'https://www.arnaldocaprai.it'), ('Paolo Bea', 'bea-paolo', 'https://www.paolobea.com'), ('Scacciadiavoli', 'scacciadiavoli', 'http://www.scacciadiavoli.it'), ('Tabarrini', 'tabarrini', 'https://tabarrini.com/it/'))], 'from the member list of the Montefalco wine consortium'),
    'gr-kriti': makers([(n, CR(s, n), None) for n, s in (('Alexakis Winery', 'alexakis-winery'), ('Domaine Paterianakis', 'domaine-paterianakis'), ('Douloufakis Winery', 'douloufakis-winery'), ('Lyrarakis Wines', 'lyrarakis-wines-gea-sa'), ('Manousakis Winery', 'manousakiswinery'))], 'from the member list of Wines of Crete, the island’s winemakers’ network'),
    'it-abruzzo': makers([(n, ABR, w) for n, w in (('Abbazia di Propezzano', 'https://www.abbaziadipropezzano.com'), ('Agriverde', 'https://www.cantineagriverde.com'), ('Amorotti', 'https://www.amorotti.it'), ('Ausonia', 'https://www.ausoniawines.com'), ('Francesco Cerulli Irelli', 'https://www.tenutapescarina.it'))], 'from the producer list of the Abruzzo wine consortium'),
    'ar-patagonia': makers([(n, PAT, None) for n in ('Bodega Del Fin del Mundo', 'Bodega Miras', 'Bodega Otronia', 'Familia Schroeder', 'Humberto Canale')], 'that Wines of Argentina names on its Patagonian wine trail'),
    'ar-san-juan': makers([(n, SJ, None) for n in ('Bodega Las Marianas', 'Bodega Merced del Estero', 'Bodegas Callia', 'Champañera Miguel Más', 'Viñas de Segisa')], 'that the provincial government honoured for wine tourism in 2019'),
    'ar-la-rioja-argentina': makers([(n, LR, w) for n, w in (('Bodega de Aminga', None), ('Chañarmuyo', 'https://www.chanarmuyo.com'), ('Finca Lomas Blancas', 'http://www.fincalomasblancas.com'), ('La Riojana Cooperativa', None), ('Valle de la Puerta', 'https://www.valledelapuerta.com'))], 'that the province lists as open to visitors in 2024'),
    'es-conca-de-barbera': makers([(n, CB, w) for n, w in (('Abadia de Poblet', None), ('Carles Andreu', 'https://cavandreu.com/'), ('Clos Montblanc', 'https://closmontblanc.com/'), ('Costador', 'http://www.costador.net/'), ('Mas Foraster', 'https://www.josepforaster.com/'))], 'from the winery list of the region’s regulating council'),
    'gb-sussex': makers([(n, SX, None) for n in ('Ashling Park Estate', 'Leonardslee Family Vineyards', 'Mousehall Estate', 'Rathfinny Wine Estate', 'Weyborne')], 'with wines on the approved list of WineGB, the national wine body'),
    'ge-atenuri': makers([('Chateau Ateni', GA('chateau-ateni', 'Chateau Ateni'), None), ('Nika Vacheishvili’s Wine Cellar', GA('nika-vacheishvilis-wine-cellar', 'Nika Vacheishvili’s Wine Cellar'), None)], 'in the Ateni valley that the national tourism office lists'),
    'ge-kakheti-kakhuri': makers([(n, GE(s, n), w) for n, s, w in (('1929 Gurjaani', '1929-gurjaani', None), ('Aguna Georgian Wine Company', 'aguna-georgian-wine-company', 'https://agunawine.ge/'), ('Alaverdi Monastery Marani', 'alaverdi-monastery-marani', None), ('Schuchmann Wines', 'schuchmann-wines', None), ('Shalauri Cellars', 'shalauri-cellars', None))], 'in Kakheti from the Wines of Georgia directory'),
    'at-burgenland': makers([(n, BL, None) for n in ('Vinum Pannonia Allacher', 'Weingut Angerhof Tschida', 'Weingut Ernst', 'Weingut Keringer', 'Weingut Mayer')], 'that were state winners at the 2024 wine awards of the Burgenland Chamber of Agriculture'),
    'it-umbria': makers([(n, UM(s, n), w) for n, s, w in (('Cantina Altarocca', 'en/dettaglio-offerta/-/dettaglio/cantina-altarocca_7756_producer_it', 'https://www.altaroccawineresort.com'), ('Cantina Todini', 'en/dettaglio-offerta/-/dettaglio/cantina-todini_5992_producer_en', 'https://www.wearetodini.com'), ('Decugnano dei Barbi', 'en/dettaglio-offerta/-/dettaglio/decugnano-dei-barbi_9154_producer', 'https://www.decugnanodeibarbi.com/it'), ('Lungarotti', 'dettaglio-offerta/-/dettaglio/lungarotti_5952_producer', 'https://www.lungarotti.it'), ('Tenuta Le Velette', 'en/dettaglio-offerta/-/dettaglio/tenuta-le-velette_9320_producer_en', 'https://www.tenutalevelette.com/'))], 'from the tourism portal of the Umbria Region'),
    'br-campanha-gaucha': makers([(n, CG, w) for n, w in (('Batalha', 'http://www.vinhosbatalha.com.br'), ('Campos de Cima', 'https://www.camposdecima.com.br'), ('Cerro Chapéu', 'https://www.cerrochapeu.com'), ('Guatambu', 'https://www.guatambuvinhos.com.br'), ('Peruzzo', 'https://www.vinicolaperuzzo.com.br'))], 'on the region’s wine route, published by SEBRAE, Brazil’s small-business support service'),
    'cl-valle-del-elqui': makers([('Cavas del Valle', CT, None), ('Viña Falernia', CT, None), ('Viñedos de Alcohuaz', CET, None)], 'that Chile’s official tourism sites name in the Elqui valley'),
    'cl-valle-del-biobio': makers([('Agustinos', CT, None), ('Veranda', CT, None)], 'that Chile’s official tourism site names in the Biobío valley'),
    'it-puglia': makers([(n, PM(s, n), w) for n, s, w in (('Cantine Due Palme', 'cantine-due-palme', 'https://www.cantineduepalme.it'), ('Cantine San Marzano', 'cantine-san-marzano', 'https://www.sanmarzanowines.com'), ('Cantine Soloperto', 'cantine-soloperto', 'https://www.soloperto.it'), ('Leone de Castris', 'leone-de-castris', 'https://www.leonedecastris.com'), ('Produttori di Manduria', 'produttori-di-manduria', 'https://www.produttoridimanduria.it/'))], 'from the member list of the Primitivo di Manduria consortium, so all are in the south of Puglia'),
})


# ---- Tier 2 (read 23 Dec 2026)
AT_GRAPES = S('https://www.austrianwine.com/fileadmin/user_upload/PDF/Broschueren/Rebsortenbroschuere_2019_EN.pdf', 'Grape varieties: a small guide (2019)', 'Austrian Wine (Österreich Wein Marketing)')
AT_SB = S('https://www.austrianwine.com/our-wine/grape-varieties/white-wine/sauvignon-blanc', 'Sauvignon Blanc', 'Austrian Wine (Österreich Wein Marketing)')
STMK = S('https://steiermark.wine/wp-content/uploads/2020/12/Broschuere_Web_EN.pdf', 'A little guide to the culture and history of the wines of the Steiermark', 'Wein Steiermark (regional wine body)')
WA_AGE = S('https://australianwine.com/en-AU/experience/articles/which-wines-should-you-be-ageing', 'Which wines should you be ageing?', 'Wine Australia')
CY_UN = S('https://unesco.org.cy/Programmes-Commandaria_and_the_Wine_Traditions_of_the_Commandaria_Villages,EN-PROGRAMMES-04-02-03-38,EN', 'Commandaria and the wine traditions of the Commandaria villages', 'Cyprus National Commission for UNESCO')
CY_LT = S('https://www.limassoltourism.com/wineries/', 'Wineries', 'Limassol Tourism Development and Promotion Company')
DWI_RI = S('https://www.winesofgermany.com/our-wine/grape-varieties/grape-variety/105/riesling', 'Riesling (grape variety)', 'Deutsches Weininstitut (Wines of Germany)')
BIVB_AGE = S('https://www.bourgogne-wines.com/food-and-wine-combinations/choosing-and-serving-wine/vintages/when-should-one-drink-a-wine,3347,16882.html', 'The best date for uncorking my Bourgogne wine', 'BIVB, bourgogne-wines.com')
VPT = S('https://winesofportugal.com/documents/173/BROCHURA_EN_2022_01_WEB.pdf', 'Wines of Portugal, brochure (January 2022)', 'ViniPortugal (Wines of Portugal)')
NVC = S('https://www.vinarskecentrum.cz/o-vine/skladovani-a-degustace', 'Storing and tasting wine (in Czech)', 'National Wine Centre, Valtice')
NZ_PN = SEEN('https://www.nzwine.com/en/winestyles/pinot-noir/', 'Pinot Noir', 'New Zealand Winegrowers')
NZ_HB = SEEN('https://www.nzwine.com/media/5ucfksng/hawkes-bay.pdf', 'Hawke’s Bay fact sheet', 'New Zealand Winegrowers')
VAUD = SEEN('https://www.vaud.ch/en/tourism/activites/dezaley-grand-cru-aoc', 'Dézaley Grand Cru AOC', 'Vaud tourism office')
AT_AIR = ROWS['at-kamptal']['decant']; AU_AIR = 'General guide for Australian wine: about 30 to 60 minutes in a decanter for young, heavier reds{}. Delicate older wines need less; taste first.'
ZA_AIR = ROWS['za-swartland']['decant']; BU_AIR = 'General guide for Burgundy: decanting is optional. A very young or closed wine can spend a couple of hours in a wide carafe. Decant an old wine just before you taste it.'

TIER2 = {
    'at-kremstal': {'age': wide('General guide for Austrian wine: powerful Grüner Veltliner from the best vineyards ages for a long time, and reserve Riesling keeps developing slowly. No number of years is given.', AT_GRAPES), 'decant': AT_AIR},
    'at-sudsteiermark': {'age': wide('General guide for Styrian wine: single-vineyard wines need time and suit the cellar, and Sauvignon Blanc from Styria can age very well. No number of years is given.', STMK, AT_SB), 'decant': AT_AIR},
    'au-clare-valley': {'decant': wide(AU_AIR.format(' such as Shiraz'), WA_SERVE)},
    'au-coonawarra': {'decant': wide(AU_AIR.format(''), WA_SERVE)},
    'au-mclaren-vale': {'decant': wide(AU_AIR.format(' such as Shiraz'), WA_SERVE)},
    'cy-koumandaria': {'age': local('Can last a very long time: the Cyprus National Commission for UNESCO tells of a 100-year-old Commandaria. No advised number of years is given.', CY_UN)},
    'cz-morava': {'age': wide('General guide for Czech wine: everyday quality wines are best 1 to 3 years after harvest, richer late-harvest and selected wines after 3 to 6 years or more, and ice and straw wines after at least 3.', NVC),
                  'decant': wide('General guide for Czech wine: decant older, full reds. Open reds some tens of minutes before you drink them.', NVC)},
    'de-hessische-bergstrasse': {'age': wide('General guide for German Riesling: it is best from a year after the harvest, many need a few years, and top wines keep almost without limit. No figure is given for the Hessische Bergstraße alone.', DWI_RI)},
    'fr-aloxe-corton': {'age': wide('General guide for Burgundy village wines: 3 to 5 years for a young style, 5 to 8 years when mature. They go on developing after that. No figure is given for Aloxe-Corton alone.', BIVB_AGE), 'decant': wide(BU_AIR, BIVB)},
    'pt-bairrada': {'age': local('Bairrada wines can age extremely well: more than 10 years is common. Baga reds, firm when young, grow softer and more complex.', VPT),
                    'decant': decant_grape('Baga')},
    'si-goriska-brda': {'age': keep_grape('Merlot', 'Chardonnay')},
    'za-constantia': {'age': keep_grape('Merlot', 'Sauvignon Blanc'), 'decant': ZA_AIR},
    'za-paarl': {'decant': ZA_AIR},
    'ch-lavaux': {'age': local('Dézaley shows its best after two to three years, says the local tourism office. No figure is given for the other wines.', VAUD)},
    'nz-hawke-s-bay': {'age': local('Most Chardonnay is best in its first years; the finest gains with time. No figure is given for the reds.', NZ_HB)},
    'nz-martinborough': {'age': wide('General guide for New Zealand Pinot Noir: best after 2 to 5 years. No figure is given for Martinborough alone.', NZ_PN), 'decant': decant_grape('Pinot Noir')},
    'au-tasmania': {'age': local('Some carefully made Pinot Noir keeps for 5–15 years, and the best Chardonnay for five years or more. Wine Australia names Tasmania for both; most Australian Chardonnay is best within two to five years.', WA_AGE),
                    'decant': wide('General guide for Australian wine: about 30 to 60 minutes in a decanter for young, heavier reds. Delicate older wines need less; taste first.', WA_SERVE)},
    'au-margaret-river': {},
}
TIER2['au-mclaren-vale']['age'] = local('The best Shiraz can keep for 20 years and beyond, though many bottles are made to drink young. Wine Australia names McLaren Vale among the regions for it.', WA_AGE)
del TIER2['au-margaret-river']
for _i, _r in TIER2.items(): ROWS.setdefault(_i, {}).update(_r)
for _k, _d in {'decant': {'ch-lavaux': 'Vaud tourism office, Swiss Wine', 'cy-koumandaria': 'Cyprus National Commission for UNESCO, Limassol tourism', 'pt-bairrada': 'ViniPortugal', 'si-goriska-brda': 'brda.si, official specification', 'pt-lisboa': 'ViniPortugal', 'de-hessische-bergstrasse': 'DWI'},
               'age': {'si-goriska-brda': 'brda.si, official specification', 'za-constantia': 'WOSA', 'sk-malokarpatska': 'Malokarpatská vínna cesta'}}.items(): SEARCHED[_k].update(_d)

BGT = S('https://visitbulgaria.com/wp-content/uploads/2021/09/Wine-tours-in-Bulgaria-MT_bulgariatravel_ENG.pdf', 'Wine tours in Bulgaria (2020)', 'Bulgaria’s Ministry of Tourism, with Trud')
MVC = S('https://www.mvc.sk/clen?page=26', 'Members (in Slovak)', 'Malokarpatská vínna cesta (Small Carpathian Wine Route association)')
NVC25 = S('https://www.vinarskecentrum.cz/en/novinky/1103-national-wine-competition-2025-the-sub-regions-already-have-winners-now-the-1st-round-of-the-wine-salon-2026-begins', 'National Wine Competition 2025: the sub-regions already have winners', 'National Wine Centre, Valtice')
ALI = S('https://vinosalicantedop.org/wp-content/uploads/2026/10/BDD-Bodegas-certificadas-DO-ALICANTE-OCTUBRE-2026.pdf', 'Certified wineries, October 2026 (in Spanish)', 'Consejo Regulador DOP Alicante')
HBS = S('https://www.heppenheim.de/pdf/heppenheim-erleben/tourismus/broschueren/23-weinfuehrer-bergstrasse.pdf?cid=8j', 'Weinführer Bergstraße, wine guide, January 2024 (in German)', 'City of Heppenheim')
PRODUCERS.update({
    'bg-trakiyska-nizina': makers([(n, BGT, None) for n in ('Domain Bessa Valley', 'Edoardo Miroglio', 'Katarzyna Estate', 'Midalidare Estate', 'Terra Tangra')], 'in the wine tour guide of Bulgaria’s Ministry of Tourism'),
    'sk-malokarpatska': makers([(n, MVC, None) for n in ('Víno Rajníc', 'Víno Šimonovič', 'Víno Šmelko', 'Víno Vavrinský Brehler', 'Víno Žitný')], 'from the member list of the Small Carpathian Wine Route'),
    'cy-koumandaria': makers([('Olympus Winery', CY_UN, None), ('Revecca Winery', CY_LT, None)], 'that Cyprus’s UNESCO commission or the Limassol tourism company names for Commandaria'),
    'cz-morava': makers([(n, NVC25, None) for n in ('B\\V winery', 'DAVINUS', 'Vinařství Tichý', 'Vinné sklepy u Jeňoura')], 'that won the four Moravian sub-regions at the National Wine Competition 2025'),
    'es-alicante': makers([(n, ALI, None) for n in ('Bodegas Enrique Mendoza', 'Bodegas Monóvar', 'Bodegas Sierra Salinas', 'Pepe Mendoza Casa Agrícola', 'Primitivo Quiles')], 'from the certified list of the region’s regulating council'),
    'de-hessische-bergstrasse': makers([(n, HBS, None) for n in ('Bergsträßer Winzer eG', 'Hessische Staatsweingüter Domäne Bergstraße', 'Weingut Amthor', 'Weingut Rothweiler', 'Weingut Simon-Bürkle')], 'in the Bergstraße wine guide on the City of Heppenheim’s site'),
})


# ---- Tier 3 (ta-v10-159) ----
UTK = S('https://utielrequena.org/comprar-regalar-conservar-vino/', 'Buying, giving and keeping wine (in Spanish)', 'Consejo Regulador DO Utiel-Requena')
UTD = S('https://utielrequena.org/hay-que-decantar-el-vino/', 'Should wine be decanted? (in Spanish)', 'Consejo Regulador DO Utiel-Requena')
CIVL = S('https://old.languedoc-wines.com/languedoc-degustation/conseils/conseils-en-matiere-de-conservation', 'Advice on keeping wine (in French)', 'CIVL (Conseil Interprofessionnel des Vins du Languedoc)')
BIVC = S('https://www.vins-centre-loire.com/files/Dossier-Wines_Centre-Loire_.pdf', 'A family of terroirs: the wines of Centre-Loire', 'BIVC (Bureau Interprofessionnel des Vins du Centre-Loire)')
VR = lambda slug, n: S(f'https://www.vins-rhone.com/en/cotes-du-rhone-cru-aoc-{slug}', n, 'Inter Rhône (Vins Rhône)')
TIER3 = {
    'au-mornington-peninsula': {'age': local('Some Chardonnays age for ten years or more. Some carefully made Pinot Noir keeps for 5–15 years; Wine Australia names this region among those for it.', dict(S('https://www.australianwine.com/our-places/victoria/mornington-peninsula-wine-region', 'Mornington Peninsula wine region', 'Wine Australia (australianwine.com)'), accessed='2026-12-23'), WA_AGE)},
    'es-almansa': {'age': keep_grape('Garnacha Tintorera (Alicante Bouschet)', 'Monastrell'), 'decant': decant_grape('Garnacha Tintorera (Alicante Bouschet)', 'Monastrell')},
    'es-bullas': {'age': keep_grape('Monastrell'), 'decant': decant_grape('Monastrell')},
    'es-jumilla': {'age': keep_grape('Monastrell'), 'decant': decant_grape('Monastrell')},
    'es-yecla': {'age': keep_grape('Monastrell'), 'decant': decant_grape('Monastrell')},
    'es-campo-de-borja': {'age': keep_grape('Garnacha')},
    'es-manchuela': {'age': keep_grape('Bobal'), 'decant': decant_grape('Bobal')},
    'es-somontano': {'age': keep_grape('Cabernet Sauvignon', 'Merlot', 'Chardonnay')},
    'es-utiel-requena': {'age': local('Young wine is best in the year or two after harvest. A crianza keeps several years more, and a gran reserva can improve for a decade.', UTK),
                         'decant': local('Young Bobal almost never needs it. An aged Bobal gains from some air, and a closed, full young red from 30 to 60 minutes. Decant old gran reservas only to leave the deposit behind.', UTD)},
    'fr-crozes-hermitage': {'age': local('INAO calls it a wine to keep for a medium time. The Rhône growers’ body says to enjoy it young or keep it for a short time. Neither gives a number of years.', dict(S('https://www.inao.gouv.fr/node/31887/printable/pdf', 'Crozes-Hermitage: product page (in French)', 'INAO (French institute of protected names)'), accessed='2026-12-22'), VR('crozes-hermitage', 'Crozes-Hermitage')), 'decant': wide(RHONE_DECANT, VR('crozes-hermitage', 'Crozes-Hermitage'))},
    'fr-gigondas': {'age': local('Full-bodied, with very good ageing potential. No number of years is given.', VR('gigondas', 'Gigondas')), 'decant': wide(RHONE_DECANT, VR('gigondas', 'Gigondas'))},
    'fr-vacqueyras': {'age': local('The darker, more intense reds age well. No number of years is given.', VR('vacqueyras', 'Vacqueyras')), 'decant': wide(RHONE_DECANT, VR('vacqueyras', 'Vacqueyras'))},
    'fr-saint-joseph': {'age': keep_grape('Syrah'), 'decant': wide(RHONE_DECANT, VR('saint-joseph', 'Saint-Joseph'))},
    'fr-minervois': {'age': local('Reds 2 to 4 years, and 4 to 8 in great vintages. Drink whites and rosés young.', CIVL), 'decant': decant_grape('Grenache', 'Syrah')},
    'fr-picpoul-de-pinet': {'age': local('“Patience” wines can keep for a few years in the bottle, according to press articles that the growers’ body republishes. No checked source gives a time for the others.', S('https://picpoul-de-pinet.com/laop-picpoul-de-pinet-se-met-a-table-avec-patience/', 'Picpoul de Pinet comes to the table with Patience, 2 December 2022 (in French)', 'Picpoul de Pinet growers’ body (picpoul-de-pinet.com)'))},
    'fr-pouilly-fume': {'age': local('It can be drunk very young, and some vintages keep very well. In Centre-Loire, Sauvignon from marl and flinty clay keeps for 2 to 5 years, or even 10.', BIVC)},
    'fr-vouvray': {'age': local('Dry about 5 years, sweet 10 years or more, and top years for decades. Sparkling wine is for the next few years.', dict(S('https://www.tastefrance.com/us/french-products/wine-spirits/vouvray-pdo', 'Vouvray PDO', 'Taste France (French Ministry of Agriculture)'), accessed='2026-12-22'))},
    'it-cannonau-di-sardegna': {'age': keep_grape('Cannonau (Grenache)'), 'decant': decant_grape('Cannonau (Grenache)')},
    'it-frascati': {'age': local('The growers call Frascati Superiore Riserva an excellent wine to keep. They give no number of years, and no time for the other wines.', S('https://consorziofrascati.it/i-vini/', 'The wines (in Italian)', 'Consorzio Tutela Denominazioni Vini Frascati'))},
    'it-lugana': {'age': local('The growers say 2 to 3 years for basic wine and about ten for Superiore and Riserva.', S('https://www.consorziolugana.it/wines', 'The wines of Lugana', 'Consorzio Tutela Lugana DOC')), 'decant': decant_grape('Turbiana (Verdicchio)')},
    'it-orvieto': {'age': keep_grape('Grechetto'), 'decant': decant_grape('Grechetto')},
    'it-roero': {'age': local('Red Roero is ideal after two or three years, says the local tourist board. No checked source gives a time for the white.', S('https://www.visitlmr.it/it/vini/roero-docg', 'Roero DOCG (in Italian)', 'Ente Turismo Langhe Monferrato Roero')), 'decant': decant_grape('Nebbiolo', 'Arneis')},
    'it-salice-salentino': {'age': keep_grape('Negroamaro'), 'decant': decant_grape('Negroamaro')},
    'it-taurasi': {'age': local('One of the few Italian wines worth very long keeping, says the Campania Region. The critics it quotes give ten years easily, and even 20 to 30.', S('https://agricoltura.regione.campania.it/pubblicazioni/pdf/DOCGTAU1.PDF', 'Taurasi DOCG, brochure (in Italian)', 'Campania Region, Department of Agriculture')), 'decant': decant_grape('Aglianico')},
    'it-valtellina-superiore': {'age': local('Wine from Grumello, one of its sub-areas, is suited to long keeping, says the Lombardy Region. It gives no number of years.', S('https://www.buonalombardia.regione.lombardia.it/wps/portal/site/buonalombardia/DettaglioRedazionale/vini/docg/eee', 'Valtellina Superiore DOCG (in Italian)', 'Lombardy Region (Buona Lombardia)')), 'decant': decant_grape('Nebbiolo')},
    'it-verdicchio-dei-castelli-di-jesi': {'age': local('The separate Riserva can go on developing for more than ten years after the harvest, says the Marche Region. It gives no time for the other wines.', S('https://www.letsmarche.it/-/castelli-di-jesi-verdicchio-riserva-docg', 'Castelli di Jesi Verdicchio Riserva DOCG (in Italian)', 'Marche Region tourism (letsmarche.it)')), 'decant': decant_grape('Verdicchio')},
    'nz-gimblett-gravels': {'age': wide('General guide for Hawke’s Bay wine: the best red blends can age very well. No number of years is given, and nothing for the Gimblett Gravels alone.', S('https://hawkesbaywine.co.nz/wp-content/uploads/2026/05/Masterclass-Red-Wine-tasting-notes.pdf', 'Red wine masterclass: tasting notes', 'Hawke’s Bay Wine'))},
    'za-hemel-en-aarde-valley': {'age': keep_grape('Pinot Noir', 'Chardonnay', 'Sauvignon Blanc')},
}
for _i, _r in TIER3.items(): ROWS.setdefault(_i, {}).update(_r)
for _k, _d in {'decant': {'fr-picpoul-de-pinet': 'picpoul-de-pinet.com, CIVL', 'it-frascati': 'Consorzio Frascati, ARSIAL', 'it-marino': 'ARSIAL, visitlazio.com, visitcastelliromani.it'},
               'age': {'it-marino': 'ARSIAL, visitlazio.com, visitcastelliromani.it'}}.items(): SEARCHED[_k].update(_d)

ALM = S('https://denominacion-origen-almansa.com/en/wineries/', 'Wineries', 'DO Almansa')
YEC = S('https://yeclavino.com/bodegas/', 'Wineries (in Spanish)', 'Consejo Regulador DO Yecla')
BUL = S('https://vinosdebullas.es/article/la-d-o-p-bullas-deslumbra-en-londres-presentando-sus-vinos-ante-compradores-britanicos/', 'DOP Bullas in London, 5 December 2025 (in Spanish)', 'Consejo Regulador DOP Bullas')
MAN = S('https://rutadelvinolamanchuela.com/bodegas/', 'Wineries (in Spanish)', 'Ruta del Vino La Manchuela')
UTP = S('https://utielrequena.org/?p=207751', 'Wineries that bottle wine (in Spanish)', 'Consejo Regulador DO Utiel-Requena')
FRC = lambda slug, n: S(f'https://consorziofrascati.it/{slug}-nel-consorzio-tutela-denominazioni-vini-frascati/', f'{n}, member page (in Italian)', 'Consorzio Tutela Denominazioni Vini Frascati')
BNU = S('https://www.cuoredellasardegna.it/binu/premi/2017-oristano/', 'BINU wine competition, 6th edition, 2017: awards (in Italian)', 'Nuoro Chamber of Commerce')
PRODUCERS.update({
    'es-almansa': makers([(n, ALM, None) for n in ('Bodega Santa Cruz de Alpera', 'Bodegas Atalaya', 'Bodegas Cano', 'Bodegas Piqueras', 'Tintoralba')], 'from the winery list of the region’s own wine body'),
    'es-yecla': makers([(n, YEC, None) for n in ('Antonio Candela', 'Barahonda', 'Castaño', 'Evine', 'La Purísima')], 'from the winery list of the region’s regulating council'),
    'es-bullas': makers([(n, BUL, None) for n in ('Bodega Balcona', 'Bodega Pura Viña', 'Bodegas del Rosario', 'Bodegas Hydria', 'Bodegas Lavia')], 'that the region’s regulating council took to its London tasting in December 2025'),
    'es-manchuela': makers([(n, MAN, w) for n, w in (('Bodega Andrés Iniesta', 'https://www.bodegainiesta.es/'), ('Bodega Finca Carril Cruzado', 'https://carrilcruzado.es/'), ('Bodega Vega Tolosa', 'https://www.vegatolosa.com/'), ('Bodega y Viñedos Moratalla', 'https://bodegas-moratalla.es/'), ('Bodegas Villavid', 'https://villavid.com/'))], 'on the wine route of La Manchuela'),
    'es-utiel-requena': makers([(n, UTP, None) for n in ('Bodega Vera de Estenas', 'Bodegas Hispano Suizas', 'Bodegas Murviedro', 'Chozas Carrascal', 'Vicente Gandía')], 'from the winery list of the region’s regulating council'),
    'it-cannonau-di-sardegna': makers([(n, BNU, None) for n in ('Attilio Contini', 'Cantina Sociale di Dorgali', 'F.lli Puddu')], 'that won gold for a Cannonau at the Nuoro Chamber of Commerce’s 2017 wine competition'),
    'it-frascati': makers([(n, FRC(s, n), w) for n, s, w in (('Casale Vallechiesa', 'casale-vallechiesa', 'http://www.vallechiesa.it'), ('Gabriele Magno', 'gabriele-magno', 'https://www.gabrielemagno.it'), ('L’Olivella', 'lolivella', 'https://www.olivella.it'), ('Valle Vermiglia', 'valle-vermiglia', 'https://www.eremotuscolano.it'), ('Villa Simone', 'villa-simone', 'https://www.villasimone.it'))], 'from the member list of the Frascati wine consortium'),
    'it-marino': makers([('Dino Limiti', S('https://www.ice.it/en/my-home/find-your-italian-partner/company-details/605220/DINO-LIMITI', 'Dino Limiti, company page', 'ICE, Italian Trade Agency'), 'https://www.dinolimiti.it'), ('Gotto d’Oro', S('https://italiancompaniesforlargescaledistribution.digital.ice.it/azienda/gotto-doro-societa-cooperativa', 'Gotto d’Oro, company page', 'ICE, Italian Trade Agency'), 'https://www.gottodoro.it/')], 'in the town of Marino that the Italian Trade Agency lists'),
    'it-orvieto': makers([(n, UM(s, n), w) for n, s, w in (('Cantina Altarocca', 'en/dettaglio-offerta/-/dettaglio/cantina-altarocca_7756_producer_it', 'https://www.altaroccawineresort.com'), ('Cantina Custodi', 'dettaglio-offerta/-/dettaglio/cantina-custodi_9179_producer', 'https://www.cantinacustodi.it'), ('Castello di Montegiove', 'en/dettaglio-offerta/-/dettaglio/castello-di-montegiove_5974_producer', 'https://www.castellomontegiove.com'), ('Decugnano dei Barbi', 'en/dettaglio-offerta/-/dettaglio/decugnano-dei-barbi_9154_producer', 'https://www.decugnanodeibarbi.com/it'), ('Tenuta Le Velette', 'en/dettaglio-offerta/-/dettaglio/tenuta-le-velette_9320_producer', 'https://www.tenutalevelette.com'))], 'with an Orvieto Classico on the Umbria Region’s tourism portal'),
})
PRODUCERS['it-marino']['selection'] += ' Dino Limiti’s page there lists wines sold as IGT Lazio, not as Marino.'


# ---- Tier 4 (ta-v10-160) ----
LOIRE_AIR = wide('General guide for Loire wine: decant one to two hours before serving; powerful whites gain from it too. Pour old wines gently off their deposit.', LOIRE)
ILW = lambda slug, n: S(f'https://www.vinsdeloire.fr/en/loire-wines/{slug}', n, 'Vins de Loire (InterLoire)')
ERG = lambda slug, n: S(f'https://www.enotecaregionaledigattinara.it/denominazioni/{slug}-docg', f'{n} DOCG (in Italian)', 'Enoteca Regionale di Gattinara e dell’Alto Piemonte')
BRD = S('https://consorziobardolino.it/en/the-wines-of-the-consortium/sottozone/', 'The sub-zones', 'Consorzio di Tutela Bardolino')
TIER4 = {
    'fr-bourgueil': {'age': local('Wines from gravel can be enjoyed young. Those from tuffeau, the soft local chalk, need a few years in the cellar, and the best years keep for many decades.', ILW('bourgueil/all-about-bourgueil', 'All about Bourgueil')), 'decant': LOIRE_AIR},
    'fr-saumur-champigny': {'age': local('Most can be drunk young. Some bottles show their complexity after 5 to 20 years.', ILW('saumur-champigny', 'Saumur-Champigny'))},
    'fr-savennieres': {'age': local('Best after several years in bottle. No number of years is given.', dict(ILW('savennieres', 'Savennières'), accessed='2026-12-22')), 'decant': LOIRE_AIR},
    'fr-chateau-grillet': {'age': local('A wine to keep: it goes on developing for ten years or more.', VR('chateau-grillet', 'Château-Grillet'))},
    'fr-condrieu': {'age': local('Admirable young, and it can also age exceptionally well. No number of years is given.', VR('condrieu', 'Condrieu'))},
    'fr-cornas': {'age': local('At its best after long keeping. No number of years is given.', dict(S('https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/6021', 'Cahier des charges: Cornas, 2011 (in French)', 'INAO / French Ministry of Agriculture, via European Commission eAmbrosia'), accessed='2026-12-22'))},
    'fr-fleurie': {'age': local('Wines from the lower slopes, which are rich in clay, are very suitable for ageing. No number of years is given.', S('https://www.beaujolais.com/wp-content/uploads/sites/2/2020/09/Carnet-Beaujolais-EN.pdf', 'Beaujolais: expressions of a vineyard, handbook (2020)', 'Inter Beaujolais (producers’ body)'))},
    'fr-morgon': {'age': local('5 to 10 years.', dict(S('https://www.beaujolais.com/en/appellation/morgon/', 'Morgon', 'Inter Beaujolais (producers’ body)'), accessed='2026-12-22'))},
    'it-gattinara': {'age': local('15 to 30 years.', ERG('gattinara', 'Gattinara')), 'decant': decant_grape('Nebbiolo')},
    'it-ghemme': {'age': local('10 to 25 years.', ERG('ghemme', 'Ghemme')), 'decant': decant_grape('Nebbiolo')},
    'it-bardolino': {'age': local('Wines from the three sub-zones are made to be drunk fairly young, and develop well for 3 to 5 years after the harvest. No time is given for simple Bardolino.', BRD),
                     'decant': local('Not needed for the sub-zone wines. A short rest in the glass helps.', BRD)},
    'it-custoza': {'age': local('Mostly to be drunk young. Wine from some selected vineyards keeps well. No number of years is given.', S('https://webgate.ec.europa.eu/eambrosia-api/api/v1/attachments/22779', 'Bianco di Custoza or Custoza: technical file (in Italian)', 'European Commission, DG AGRI (eAmbrosia)')), 'decant': decant_grape('Garganega')},
    'it-dogliani': {'age': keep_grape('Dolcetto'), 'decant': decant_grape('Dolcetto')},
    'it-alto-adige': {'decant': decant_grape('Schiava', 'Gewürztraminer')},
    'it-collio-goriziano': {'age': keep_grape('Friulano', 'Ribolla Gialla', 'Pinot Grigio (Pinot Gris)'), 'decant': decant_grape('Friulano', 'Ribolla Gialla', 'Pinot Grigio (Pinot Gris)')},
    'it-oltrepo-pavese': {'decant': decant_grape('Barbera', 'Pinot Nero (Pinot Noir)')},
    'it-trentino': {'age': keep_grape('Pinot Grigio (Pinot Gris)', 'Chardonnay'), 'decant': decant_grape('Pinot Grigio (Pinot Gris)', 'Chardonnay')},
}
for _i, _r in TIER4.items(): ROWS.setdefault(_i, {}).update(_r)

DGL = S('https://www.stradadelbarolo.it/en/vino/dogliani-docg/', 'Dogliani DOCG', 'Strada del Barolo e grandi vini di Langa')
SDB = S('https://www.bardolino-stradadelvino.it/sommacampagna.php', 'Sommacampagna: wineries (in Italian)', 'Strada del Vino Bardolino DOC')
PVC = S('https://www.pv.camcom.gov.it/files/Paviasviluppo/Emergente2013/Elenco%20espositori%202013.pdf', 'List of exhibitors, November 2013 (in Italian)', 'Pavia Chamber of Commerce')
TNC = S('https://www.palazzoroccabruna.it/sites/default/files/uploads/documents/ListaVini45_11.pdf', 'Wine list of the provincial wine cellar (in Italian)', 'Enoteca Provinciale del Trentino, Trento Chamber of Commerce')
PRODUCERS.update({
    'it-custoza': makers([(n, SDB, None) for n in ('Aldo Adami', 'Cantina di Custoza', 'Gorgo', 'Monte del Frà', 'Tamburino Sardo')], 'in Sommacampagna, the home of Custoza, that the Bardolino wine route lists'),
    'it-dogliani': makers([(n, DGL, None) for n in ('Abbona Anna Maria', 'Marziano Abbona', 'Poderi Luigi Einaudi')], 'in Dogliani and Farigliano that the Barolo wine route lists for Dogliani'),
    'it-oltrepo-pavese': makers([(n, PVC, None) for n in ('Conte Vistarino', 'Giorgi', 'La Versa', 'Torrevilla', 'Travaglino')], 'that showed their wines at a Pavia Chamber of Commerce event in 2013'),
    'it-trentino': makers([(n, TNC, None) for n in ('Bellaveder', 'Cantina d’Isera', 'Cantine Monfort', 'Cavit', 'Cembra Cantina di Montagna')], 'with a Trentino DOC wine on the list of the province’s public wine cellar'),
})

# ---- review findings (ta-v10-162): old producer lists, and guide rows that skipped a main grape ----
NOW = lambda url, title, publisher: dict(S(url, title, publisher), accessed='2026-12-24')

# Lists read again on 24 Dec 2026 against a newer official source. Same shape as PRODUCERS; 'tiers' None keeps the note on the page.
OFFICIAL = 'A selection of well-known producers; each one is named on the official source shown under it.'
UNR = 'A selection, not a ranking; each one is named on the official source shown under it.'
RB = lambda q, t='Wineries: search results': NOW(f'https://www.riberadelduero.es/en/{q}', t, 'Consejo Regulador D.O. Ribera del Duero')
GG = NOW('https://thegimblettgravels.com/wp-content/uploads/2024/09/Gimblett-Gravels-map-2024.pdf', 'Gimblett Gravels map 2024', 'Gimblett Gravels winegrowers’ association')
DO = lambda q, t: NOW(f'https://www.destinationontario.com/en-ca/articles/the-wine-lovers-guide-{q}', t, 'Destination Ontario (Ontario’s tourism agency)')
DO_N, DO_L = DO('niagara-canada', 'Guide to Niagara Region wineries'), DO('lake-erie-north-shore', 'Ontario’s southernmost wineries near Windsor')
PSW = NOW('https://steiermark.wine/wp-content/uploads/2023/05/WS_PSW2024_Kostkatalog_A5_web.pdf', 'Styrian wine presentation, tasting catalogue, April 2024 (in German)', 'Wein Steiermark')
SWR = lambda q, t: NOW(f'https://wineroute.co.za/{q}/', f'{t} – Stellenbosch Wine Routes', 'Stellenbosch Wine Routes')
IRP = NOW('https://www.irpiniasannio.camcom.it/sites/default/files/contenuto_redazione/pagina_base/allegati/Comunicato%20Stampa%20Vinitaly%202026%20Irpinia%20sannio.pdf', 'Vinitaly 2026: Irpinia and Sannio wineries (in Italian)', 'Irpinia Sannio Chamber of Commerce')
CAM03 = dict(S('https://agricoltura.regione.campania.it/pubblicazioni/pdf/DOCGTAU1.PDF', 'D.O.C.G. Taurasi, booklet, wineries listed up to 2003 (in Italian)', 'Campania Region'), accessed='2026-12-15')
OPV = NOW('https://www.classeseoltrepopavese.it/en/producers/', 'Producers', 'Consorzio Tutela Vini Oltrepò Pavese')
SJ25 = NOW('https://sisanjuan.gob.ar/23-turismo-y-cultura/2025-07-20/62986-ruta-del-vino-una-experiencia-sensorial-para-disfrutar-en-vacaciones-de-invierno', 'San Juan wine route, 20 July 2025 (in Spanish)', 'Government of San Juan')
BG24 = NOW('https://visitbulgaria.com/wp-content/uploads/2025/02/Vine%20tours-eng-2024-MT-2.pdf', 'Wine tours in Bulgaria (2024 edition)', 'Bulgaria’s Ministry of Tourism')
WGBC = NOW('https://winebc.com/industry/wgbc-membership/wgbc-members-by-region/', 'WGBC Members by Region', 'Wine Growers British Columbia')
KENT = NOW('https://www.visitkent.co.uk/businesses/wine-garden-of-england', 'Wine Garden of England', 'Visit Kent')
HANTS = NOW('https://www.vineyardsofhampshire.co.uk/', 'Vineyards of Hampshire', 'Vineyards of Hampshire (the county’s group of vineyards)')
NZW = lambda q, t: NOW(f'https://www.nzwine.com/en/winery/{q}', f'{t}, winery page', 'New Zealand Winegrowers')
YMN = NOW('https://www.yamanashi-kankou.jp/wine-ken/index.html', 'Yamanashi, the wine prefecture (in Japanese)', 'Yamanashi Tourism Organization')
KOSHU = NOW('https://www.city.koshu.yamanashi.jp/docs/2025093000025/', '72nd Koshu City Katsunuma Grape Festival, 2025: wineries (in Japanese)', 'Koshu City')
AABKK = NOW('https://www.advantageaustria.org/th/news/Austrian_Wine_Tasting_2025_Tasting_Brochure.pdf', 'Austrian Wine Tasting, 22 May 2025: brochure', 'Advantage Austria (Austrian Federal Economic Chamber)')
AWM = lambda n, h, t: NOW(f'https://www.austrianwine.com/wines-wineries/winery?tx_wineapi_wineriesdetail%5Bwinery%5D=winery_{n}&cHash={h}', f'{t}, winery page', 'Austrian Wine (Österreich Wein Marketing)')
ASI19 = dict(S('https://www.oesterreichwein.at/fileadmin/user_upload/PDF/ASI_Booklet-final_WEB.pdf', 'Best Sommelier of the World 2019, booklet with addresses of wineries', 'Austrian Wine (Österreich Wein Marketing)'), accessed='2026-12-13')
BENTO = NOW('https://bento.tur.br/2021/07/21/wine-south-america-promove-circuito-do-vinho-inedito-que-contempla-visitas-a-14-vinicolas-da-serra-gaucha/', 'Wine circuit with visits to 14 Serra Gaúcha wineries, 21 July 2021 (in Portuguese)', 'Bento Gonçalves tourism office')
GAVI24 = NOW('https://www.consorziogavi.com/en/maurizio-montobbio-confermato-alla-guida-del-consorzio-tutela-del-gavi/', 'The Consorzio’s new board, 30 April 2024 (in Italian)', 'Consorzio Tutela del Gavi')
GAVI21 = dict(S('https://www.consorziogavi.com/wp-content/uploads/Programma-Di-Gavi-in-Gavi-Festival.pdf', 'Di Gavi in Gavi festival, summer 2021: programme (in Italian)', 'Consorzio Tutela del Gavi'), accessed='2026-12-13')


def listed(lst, selection, tiers=None): return {'list': lst, 'selection': selection, 'tiers': tiers}


PRODUCERS.update({
    'es-ribera-del-duero': listed([
        ('Vega Sicilia', RB('node/310', 'Bodegas Vega Sicilia, winery page'), None), ('Dominio de Pingus', RB('bodegas/resultados?page=16'), None),
        ('Alejandro Fernández – Tinto Pesquera', RB('bodegas/resultados'), None),
        ('Aalto Bodegas y Viñedos', dict(RB('node/492', 'Aalto Bodegas y Viñedos, winery page'), accessed='2026-12-13'), None), ('Bodegas Emilio Moro', RB('bodegas/resultados?page=5'), 'https://www.emiliomoro.com/')], OFFICIAL),
    'nz-gimblett-gravels': listed([(n, GG, None) for n in ('Church Road', 'Craggy Range', 'Elephant Hill', 'Smith & Sheth', 'Stonecroft', 'Trinity Hill')],
        UNR + ' That source is a map from 2024.'),
    'ca-niagara-peninsula': listed([(n, DO_N, None) for n in ('Inniskillin', 'Château des Charmes', 'Henry of Pelham Family Estate', 'Cave Spring Vineyard', 'Tawse Winery')], OFFICIAL),
    'at-sudsteiermark': listed([(n, PSW, w) for n, w in (('Tement', 'https://www.tement.at/'), ('Sattlerhof', 'https://www.sattlerhof.at/'), ('Gross', 'https://www.gross.at/'), ('Polz', 'https://weingutpolz.at/'), ('Wohlmuth', 'https://www.wohlmuth.at/'))],
        OFFICIAL + ' That source dates from 2024.'),
    'za-stellenbosch': listed([
        ('Kanonkop Wine Estate', dict(SWR('wineries/kanonkop-wine-estate-2', 'Kanonkop Wine Estate'), accessed='2026-12-13'), 'https://www.kanonkop.co.za/'),
        ('Meerlust Estate', dict(SWR('wineries/meerlust-wine-estate-2', 'Meerlust Wine Estate'), accessed='2026-12-13'), 'https://www.meerlust.co.za/'),
        ('Thelema Mountain Vineyards', SWR('wineries/thelema-mountain-vineyards-2', 'Thelema Mountain Vineyards'), 'https://www.thelema.co.za/'),
        ('Warwick Estate', SWR('about-us/five-sub-routes/greater-simonsberg', 'Greater Simonsberg'), 'https://www.warwickwine.com/'),
        ('Simonsig Wine Estate', SWR('wineries/simonsig-wine-estate-2', 'Simonsig Wine Estate'), 'https://www.simonsig.co.za/')], OFFICIAL),
    'it-taurasi': listed([
        ('Mastroberardino', CAM03, 'https://www.mastroberardino.com/'), ('Feudi di San Gregorio', IRP, 'https://www.feudi.it/'), ('Antonio Caggiano', IRP, 'https://www.cantinecaggiano.it/'),
        ('Salvatore Molettieri', IRP, None), ('Terredora Di Paolo', IRP, 'https://www.terredora.com/')],
        OFFICIAL + ' For four of them it is a 2026 list for the whole of Irpinia, not for Taurasi alone; for Mastroberardino it is a booklet on Taurasi from 2003.'),
    'it-oltrepo-pavese': makers([(n, OPV, None) for n in ('Conte Vistarino', 'Frecciarossa', 'Giorgi', 'Torrevilla', 'Travaglino')], 'from the producer list of the region’s own wine body'),
    'ar-san-juan': makers([(n, SJ25, None) for n in ('Bodega Merced del Estero', 'Bodegas Callia', 'Champañera Miguel Más', 'Viñas de Segisa')], 'that the provincial government put on its wine route in July 2025'),
    'bg-trakiyska-nizina': makers([(n, BG24, None) for n in ('Domain Bessa Valley', 'Edoardo Miroglio', 'Katarzyna Estate', 'Midalidare Estate', 'Terra Tangra')], 'in the 2024 wine tour guide of Bulgaria’s Ministry of Tourism'),
    'ca-okanagan-valley': listed([(n, WGBC, None) for n in ('Mission Hill Family Estate', 'Quails’ Gate', 'CedarCreek Estate Winery', 'Painted Rock Estate Winery', 'Tantalus Vineyards')],
        'A selection of producers that the official member list shown under each one places in the Okanagan Valley. This is not a ranking.'),
    'gb-kent': listed([(n, KENT, None) for n in ('Balfour', 'Biddenden', 'Chapel Down', 'Domaine Evremond', 'Gusbourne', 'Simpsons', 'Squerryes', 'Westwell', 'Yotes Court')],
        'The nine members of the Wine Garden of England group, in alphabetical order. This is not a ranking.'),
    'gb-hampshire': listed([(n, HANTS, None) for n in ('Black Chalk', 'Exton Park', 'Hambledon', 'Hattingley Valley', 'Louis Pommery England', 'Raimes')],
        'A selection of members of the Vineyards of Hampshire group. This is not a ranking.'),
    'nz-wairarapa': listed([('Johner Estate', NZW('johner-estate', 'Johner Estate'), 'https://www.johner-estate.com'), ('Matahiwi Estate', NZW('matahiwi-estate', 'Matahiwi Estate'), 'https://www.matahiwi.co.nz'),
        ('Schubert Wines', NZW('schubert-wines', 'Schubert Wines'), 'https://www.schubert.co.nz'), ('Urlar', NOW('https://www.wairarapawine.co.nz/gladstone', 'Gladstone', 'Wairarapa Wine (regional wine body)'), None)], UNR),
    'ca-lake-erie-north-shore': listed([(n, DO_L, None) for n in ('Colio Estate Winery', 'Cooper’s Hawk Vineyards', 'North 42 Degrees Estate Winery', 'Pelee Island Winery', 'Viewpointe Estate Winery')], UNR),
    'jp-shan-li': listed([('Château Mercian', KOSHU, None), ('Fujiclair', KOSHU, None),
        ('Grace Wine (Chuo Budoshu)', KOSHU, None), ('Iwasaki Jyozo', KOSHU, None), ('Lumière', YMN, None), ('Suntory Tomi no Oka Winery', YMN, None)], UNR),
    'at-kamptal': listed([('Bründlmayer', AABKK, 'https://www.bruendlmayer.at/'), ('Schloss Gobelsburg', AWM(17808, 'a7427a647b00b03b5e58b2d788ecfb25', 'Schloss Gobelsburg'), 'https://www.gobelsburg.at/'),
        ('Hirsch', AWM(1825, '7672255c2056fb69d98ccff59a416381', 'Hirsch'), 'https://www.weingut-hirsch.at/'), ('Jurtschitsch', AABKK, 'https://www.jurtschitsch.com/'), ('Rabl', ASI19, 'https://www.weingut-rabl.at/')],
        OFFICIAL + ' The source for Rabl dates from 2019.'),
    'at-kremstal': listed([('Nigl', ASI19, 'https://www.weingutnigl.at/'), ('Stift Göttweig', ASI19, 'https://www.weingutstiftgoettweig.at/'), ('Salomon Undhof', AABKK, 'https://www.salomonwines.com/'),
        ('Malat', AABKK, 'https://www.malat.at/'), ('Vitikultur Moser', AWM(37775, '83c8e6ee0e830f614e3fd1b8be133c44', 'Vitikultur Moser'), None)],
        OFFICIAL + ' The source for Nigl and Stift Göttweig dates from 2019.'),
    'br-serra-gaucha': listed([(n, BENTO, None) for n in ('Casa Perini', 'Casa Valduga', 'Lidio Carraro', 'Miolo', 'Pizzato')], UNR + ' That source dates from 2021.'),
    'it-gavi': listed([('Cantina Produttori del Gavi', GAVI24, None), ('Castellari Bergaglio', GAVI24, None), ('La Mesma', GAVI24, None), ('La Raia', GAVI21, None), ('Picollo Ernesto', GAVI24, None), ('Villa Sparina', GAVI24, None)],
        OFFICIAL + ' For La Raia it dates from 2021, for the others from 2024.'),
})

# Lists that stay as they are: no newer official list was found, or the list is the current one. Only the line above the list changes, so that it states the year.
_mag = 'A selection, not a ranking; each one is named in the source shown under it, a wine magazine article from {}. No official list that names them was found.'
SELECTION = {
    'fr-saint-emilion': OFFICIAL + ' That source is the 2022 classification, the current one.',
    'fr-languedoc': OFFICIAL + ' That source dates from 2023.', 'fr-minervois': OFFICIAL + ' That source dates from 2023.', 'it-bardolino': OFFICIAL + ' That source dates from 2023.',
    'es-la-mancha': OFFICIAL + ' Those sources date from 2023 and 2024.', 'es-montsant': OFFICIAL + ' That source dates from 2024.',
    'it-brunello-di-montalcino': OFFICIAL + ' The producer map dates from 2024.', 'it-chianti': OFFICIAL + ' That source dates from 2024.',
    'it-chianti-classico': OFFICIAL + ' That source dates from 2024.', 'pt-bairrada': OFFICIAL + ' That source dates from 2024.',
    'in-nashik': _mag.format(2024), 'cn-helanshan-dong-lu-pu-tao-jiu': _mag.format(2024), 'cn-shacheng-pu-tao-jiu': _mag.format(2021),
    'cn-huanren-bing-jiu': 'The winery with a full profile in the checked source, a paid article in a wine magazine from 2024; not a ranking. No official list was found.',
    'cn-xinjiang': 'The one winery with a full profile in the checked source, a paid article in a wine magazine from 2024; not a ranking. No official list was found.',
    'es-cava': OFFICIAL + ' That list carries no date.', 'au-tasmania': OFFICIAL + ' That map carries no date.', 'ar-salta': UNR + ' That article carries no date.',
}
PRODUCERS['de-hessische-bergstrasse']['selection'] = PRODUCERS['de-hessische-bergstrasse']['selection'].replace('guide on the', 'guide of January 2024 on the', 1)
PRODUCERS['cl-valle-del-elqui']['selection'] += ' One of the two sources dates from 2024.'
PRODUCERS['br-campanha-gaucha']['selection'] += ' The brochure carries no date.'

# Every "by grape" guide row covers all the main grapes the page names, or says for which no figure was found.
_24 = '2026-12-24'
FIG = {}  # Wine Folly page: (keeps for, minutes in a decanter, name, day read)
for _n, (_g, _k, _d) in GRAPES.items(): FIG.setdefault(_g, (_k, _d, _n.split(' (')[-1].strip(')'), ACC))
FIG.update({g: (k, d, n, _24) for g, k, d, n in (
    ('airen', '1–3 years', '0', 'Airén'), ('albarino', '3–5 years', '0', 'Albariño'), ('blaufrankisch', '5–10 years', '30', 'Blaufränkisch'), ('bonarda', '5–10 years', '30', 'Bonarda'),
    ('carignan', '5–10 years', '30', 'Carignan'), ('carmenere', '5–10 years', '30', 'Carménère'), ('chasselas', '3–5 years', '0', 'Chasselas'), ('cinsault', '5–10 years', '30', 'Cinsault'),
    ('concord', '1–3 years', '30', 'Concord'), ('cortese', '3–5 years', '0', 'Cortese'), ('encruzado', '5–10 years', '0', 'Encruzado'), ('fernao-pires', '1–3 years', '0', 'Fernão Pires'),
    ('furmint', '10 or more years', '0', 'Furmint'), ('godello', '3–5 years', '0', 'Godello'), ('grasevina', '10 or more years', '0', 'Graševina (Welschriesling)'), ('grenache-blanc', '3–5 years', '0', 'Grenache Blanc'),
    ('gruner-veltliner', '10 or more years', '0', 'Grüner Veltliner'), ('loureiro', '3–5 years', '0', 'Loureiro'), ('marsanne', '10 or more years', '0', 'Marsanne'), ('mencia', '5–10 or more years', '60', 'Mencía'),
    ('montepulciano', '10 or more years', '60', 'Montepulciano'), ('muller-thurgau', '1–3 years', '0', 'Müller-Thurgau'), ('muscat-blanc', '3–5 years', '0', 'Muscat Blanc'),
    ('muscat-of-alexandria', '3–5 years', '0', 'Muscat of Alexandria'), ('nerello-mascalese', '10 or more years', '30', 'Nerello Mascalese'), ('pais', '1–3 years', '30', 'País'), ('pinot-blanc', '1–3 years', '0', 'Pinot Blanc'),
    ('pinot-gris', '3–5 years', '0', 'Pinot Gris'), ('riesling', '10 or more years', '0', 'Riesling'), ('roussanne', '5–10 years', '0', 'Roussanne'), ('sagrantino', '10 or more years', '60', 'Sagrantino'),
    ('silvaner', '3–5 years', '0', 'Silvaner'), ('tannat', '10 or more years', '60', 'Tannat'), ('torrontes', '3–5 years', '0', 'Torrontés'), ('touriga-nacional', '10 or more years', '60', 'Touriga Nacional'),
    ('trebbiano-toscano', '3–5 years', '0', 'Trebbiano Toscano'), ('verdejo', '3–5 years', '0', 'Verdejo'), ('viura', '10 or more years', '0', 'Viura (Macabeo)'), ('xarel-lo', '3–5 years', '0', 'Xarel·lo'),
    ('zinfandel', '5–10 years', '30', 'Zinfandel (Primitivo)'))})
FIG.update(grenache=(*FIG['grenache'][:2], 'Grenache', ACC), syrah=(*FIG['syrah'][:2], 'Syrah', ACC))
NAMES = {n: v[0] for n, v in GRAPES.items()}  # the name a page uses: its Wine Folly page
NAMES.update({
    'Garnacha Tintorera': 'alicante-bouschet', 'Airén': 'airen', 'Albariño': 'albarino', 'Aragonez': 'tempranillo', 'Tempranillo (Cencibel)': 'tempranillo', 'Blaufränkisch': 'blaufrankisch', 'Kékfrankos': 'blaufrankisch', 'Bonarda': 'bonarda',
    'Cabernet Gernischt': 'carmenere', 'Cariñena': 'carignan', 'Carignan': 'carignan', 'Carménère': 'carmenere', 'Chasselas': 'chasselas', 'Cinsault': 'cinsault', 'Cinsaut': 'cinsault', 'Concord': 'concord', 'Cortese': 'cortese',
    'Encruzado': 'encruzado', 'Maria Gomes': 'fernao-pires', 'Furmint': 'furmint', 'Godello': 'godello', 'Welschriesling': 'grasevina', 'Garnacha Blanca': 'grenache-blanc', 'Grüner Veltliner': 'gruner-veltliner',
    'Jaen': 'mencia', 'Loureira': 'loureiro', 'Macabeo': 'viura', 'Macabeu': 'viura', 'Viura': 'viura', 'Marsanne': 'marsanne', 'Mencía': 'mencia', 'Montepulciano': 'montepulciano', 'Mourvèdre': 'monastrell-mourvedre',
    'Moscatel de Alejandría': 'muscat-of-alexandria', 'Muscat of Alexandria': 'muscat-of-alexandria', 'Muscat Blanc à Petits Grains': 'muscat-blanc', 'Sárgamuskotály': 'muscat-blanc', 'Müller-Thurgau': 'muller-thurgau',
    'Müller-Thurgau (Rivaner)': 'muller-thurgau', 'Nerello Mascalese': 'nerello-mascalese', 'País': 'pais', 'Pinot Gris': 'pinot-gris', 'Pinot Grigio': 'pinot-gris', 'Grauburgunder (Pinot Gris)': 'pinot-gris', 'Pinot Nero': 'pinot-noir',
    'Spätburgunder (Pinot Noir)': 'pinot-noir', 'Weißburgunder (Pinot Blanc)': 'pinot-blanc', 'Primitivo': 'zinfandel', 'Zinfandel': 'zinfandel', 'Ribolla Gialla (Rebula)': 'ribolla-gialla', 'Riesling': 'riesling', 'Roussanne': 'roussanne',
    'Sagrantino': 'sagrantino', 'Silvaner': 'silvaner', 'Tannat': 'tannat', 'Torrontés Riojano': 'torrontes', 'Touriga Nacional': 'touriga-nacional', 'Trebbiano Toscano': 'trebbiano-toscano',
    'Turbiana (Trebbiano di Soave)': 'verdicchio', 'Verdejo': 'verdejo', 'Xarel·lo': 'xarel-lo'})
# looked for on Wine Folly on 24 Dec 2026, no page with a figure
NOFIG = ('Antão Vaz', 'Bacchus', 'Bical', 'Carricante', 'Croatina', 'Dornfelder', 'Fetească neagră', 'Frühburgunder (Pinot Noir Précoce)', 'Hárslevelű', 'Kadarka', 'Kerner', 'Lagrein', 'Longyan', 'L’Acadie Blanc',
         'Malvasia Istriana', 'Malvasia Istriana (Malvazija istarska)', 'Marselan', 'Marzemino', 'Maréchal Foch', 'Mavrud', 'Obaideh', 'Parellada', 'Petite Arvine', 'Portugieser', 'Siegerrebe', 'Terrano (Teran)',
         'Trebbiano', 'Trebbiano Spoletino', 'Treixadura')
SHOWN = {n.casefold(): n for n in (*NAMES, *NOFIG)}
# grapes that a row covers beside the page's main ones
ALSO = {
    'bg-trakiyska-nizina': ('Chardonnay',), 'ch-valais-wallis': ('Syrah',), 'hr-hrvatska-istra': ('Cabernet Sauvignon',), 'in-nashik': ('Cabernet Sauvignon',), 'it-collio-goriziano': ('Pinot Grigio (Pinot Gris)',),
    'it-puglia': ('Negroamaro', 'Primitivo'), 'it-umbria': ('Sangiovese', 'Sagrantino'), 'lu-moselle-luxembourgeoise': ('Pinot Noir',), 'pt-alentejo': ('Syrah',), 'sk-malokarpatska': ('Cabernet Sauvignon', 'Riesling'),
    'us-texas-hill-country': ('Sangiovese',), 'us-walla-walla-valley': ('Cabernet Franc',)}
BY_GRAPE = 'General guide by grape, not a rule of the region.'
MORE = {('za-constantia', 'age'): ' The Muscat figure is for the grape in general, not for Constantia’s sweet wine.', ('it-cerasuolo-di-vittoria', 'age'): ' No figure was found for the blend.'}
LABEL = {  # the name most readers know, added where the page's own name for the grape is a local one
    'Aragonez': 'Aragonez (Tempranillo)', 'Cabernet Gernischt': 'Cabernet Gernischt (Carménère)', 'Garnacha Tintorera': 'Garnacha Tintorera (Alicante Bouschet)', 'Jaen': 'Jaen (Mencía)',
    'Kékfrankos': 'Kékfrankos (Blaufränkisch)', 'Maria Gomes': 'Maria Gomes (Fernão Pires)', 'Pinot Grigio': 'Pinot Grigio (Pinot Gris)', 'Pinot Nero': 'Pinot Nero (Pinot Noir)',
    'Sárgamuskotály': 'Sárgamuskotály (Muscat Blanc)', 'Turbiana (Trebbiano di Soave)': 'Turbiana (Verdicchio)'}
RED_ONLY = {'fr-cotes-de-provence'}  # mostly rosé: the times are for its reds


def main_grapes(page):
    """The grapes the page names as its main ones, spelled as in SHOWN. A name that is not in SHOWN stops the build."""
    g = page['grape']; t = g if isinstance(g, str) else g['text']
    if t.startswith('Many grapes'): return []
    return [SHOWN[x.replace(' (white)', '').strip().casefold()] for x in t.replace(' and ', ', ').split(', ')]


def guide_row(i, page, k):
    names = list(dict.fromkeys([*main_grapes(page), *ALSO.get(i, ())]))
    has, no = [n for n in names if n in NAMES], [n for n in names if n not in NAMES]
    by = {}
    for n in has: by.setdefault(FIG[NAMES[n]][0 if k == 'age' else 1], []).append(LABEL.get(n, n))
    if k == 'age': t = 'Good bottles can keep: ' + '; '.join(f'{_and(v)} {y}' for y, v in by.items()) + '.'
    else:
        a = [f'{_and(by[m])} about {w}' for m, w in (('30', '30 minutes'), ('60', 'an hour')) if m in by]
        t = ' '.join(x for x in ((('For red wines: ' if i in RED_ONLY else '') + '; '.join(a) + ' in a decanter.') if a else '', f'{_and(by["0"])}: no decanting needed.' if '0' in by else '') if x)
    if no: t += f' No figure was found for {" or ".join([", ".join(no[:-1]), no[-1]] if len(no) > 1 else no)}.'
    src = [dict(S(f'{WF}{g}/' if g != 'baga' else 'https://winefolly.com/baga/', f'{FIG[g][2]}: how to serve', 'Wine Folly', 'reliable'), accessed=FIG[g][3]) for g in dict.fromkeys(NAMES[n] for n in has)]
    return wide(f'{BY_GRAPE} {t}{MORE.get((i, k), "")}', *src)



def save(p, d, web=False):
    p.write_text(json.dumps(d, ensure_ascii=False, separators=(',', ':')) if web else json.dumps(d, ensure_ascii=False, indent=1), encoding='utf8')


def apply(C):
    """Put these rows and the producer notes on the curated pages; build_curated.py calls this last."""
    for i, rows in ROWS.items():
        C[i].update(rows)
    p4_rows.apply(C)
    p4_sounds.apply(C)
    for i, x in PRODUCERS.items():
        if i in C and x['tiers']:
            C[i]['producers'] = {'tiers': (C[i].get('producers') or {}).get('tiers') or [], 'note': x['tiers']}
    for i, p in C.items():
        for k in ('age', 'decant'):
            if (p.get(k) or {}).get('text', '').startswith(BY_GRAPE): p[k] = guide_row(i, p, k)


def main():
    """The producer lists in data/wines and their counts. The curated rows are written by build_curated.py."""
    only = set(sys.argv[1:]); n = 0
    ip = WEB / 'wines.json'; ix = json.loads(ip.read_text('utf8'))
    for i, x in PRODUCERS.items():
        if only and i not in only: continue
        p = WIN / f'{i}.json'; w = json.loads(p.read_text('utf8')) if p.exists() else {'id': i}
        w['producers'] = {'list': [{'name': nm, 'website': web, 'photo': None, 'source': {k: s[k] for k in ('url', 'title', 'publisher', 'accessed')}} for nm, s, web in x['list']],
                          'selection_note': x['selection'], 'note': x.get('note')}
        save(p, w, True)
        ix[i] = {'s': len((w.get('styles') or {}).get('list') or []), 'p': len(x['list'])}; n += 1
    for i, t in SELECTION.items():
        if only and i not in only: continue
        p = WIN / f'{i}.json'; w = json.loads(p.read_text('utf8')); w['producers']['selection_note'] = t; save(p, w, True)
    save(ip, ix, True)
    print(n, 'producer lists written')


if __name__ == '__main__': main()
