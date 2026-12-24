"""Step 3 of the plan of 24 Dec 2026: pronunciations and food that were still missing on the well-known areas and grapes.

PAGES    rows for the curated area pages; p4_gaps.apply() puts them on after p4_rows
GRAPES   rows for the grape guides; build_grape_guides.py puts them on before it writes
Pronunciations come from Wiktionary only (the owner allows it for sound, named as the source). Each entry was opened and its IPA copied.
Where an entry covers one word of a longer name, `text` shows that word only. Where Wiktionary has no sound, the row says so.
Food is official advice or a labelled general guide. Nothing else on a page changes. No prices.
"""
import copy

from p4_rows import CAPE, GBA, GBW, S, WBC, WF, food, guide, own

EDITION = {'en': '', 'de': ', German edition', 'fr': ', French edition', 'hu': ', Hungarian edition', 'el': ', Greek edition'}


def W(word, lang='en'):
    return S(f'https://{lang}.wiktionary.org/wiki/{word.replace(" ", "_").replace("’", "%27")}', f'“{word}”, pronunciation', f'Wiktionary{EDITION[lang]} (CC BY-SA 4.0)', 'reliable')


def say(text, ipa, easy, *src): return {'text': text, 'ipa': ipa, 'easy': easy, 'src': list(src)}
def silent(text, word=None, lang='en'):
    word = word or text
    return {'text': text, 'na': f'Wiktionary has an entry for {word} but gives no pronunciation.', 'src': [W(word, lang)]}


# ================================================================ areas
VWINE = S('https://blog.virginiawine.org/petit-verdot-bold-beautiful/', 'Petit Verdot: bold and beautiful', 'Virginia Wine (Virginia Wine Board)')
D_NOBLE = S('https://www.winesofgermany.com/our-wine/wine-tasting/wine-tasting/192/noble-sweet-wines', 'Noble sweet wines', 'German Wine Institute (Wines of Germany)')
PINOTAGE = {**CAPE, 'Pinotage': ('beef stew, pepperoni pizza, roast duck, mushroom risotto and barbecue', 'meat pork poultry veg', '', WF('pinotage', 'Pinotage'))}
AUS = {'Semillon': ('sushi, meaty fish and goat’s cheese salad', 'seafood cheese veg', '', WF('semillon', 'Sémillon'))}


def plus(row, *src, tags=''):
    """The same food row with more sources and food tags."""
    row = copy.deepcopy(row); row['food']['src'] += src; row['foods'] = sorted({*row['foods'], *tags.split()}); return row


PAGES = {
    'es-alicante': {'say': [say('Alicante', '/aliˈkante/ (Spanish)', 'ah-lee-KAHN-teh', W('Alicante'))]},
    'es-campo-de-borja': {'say': [say('Borja', '/ˈboɾxa/ (Spanish)', 'BOR-kha (kh as in Scottish “loch”)', W('Borja'))]},
    'fr-morgon': {'say': [say('Morgon', '\\mɔʁ.ɡɔ̃\\ (French)', 'mor-GOHN (the last n is not sounded)', W('Morgon', 'fr'))]},
    'nz-hawke-s-bay': {'say': [say('Hawke’s Bay', '/ˈhɒks ˈbeɪ/', 'HAWKS BAY', W('Hawke’s Bay'))]},
    'in-nashik': {'say': [say('Nashik', '/na.ɕik/ (Marathi)', 'NAH-sheek', W('नाशिक'))]},
    'it-trentino': {'say': [say('Trentino', '/trenˈti.no/ (Italian)', 'tren-TEE-no', W('Trentino'))]},
    'it-salice-salentino': {'say': [say('Salentino', '/sa.lenˈti.no/ (Italian)', 'sah-len-TEE-no', W('salentino'))]},
    'za-elgin': {'say': [say('Elgin', '/ˈɛlɡɪn/', 'EL-gin (g as in “give”)', W('Elgin'))]},
    'za-robertson': {'say': [say('Robertson', '/ˈɹɒb.ət.sən/', 'ROB-ut-sun', W('Robertson'))]},
    'at-kremstal': {'say': [say('Krems', '[kʁɛms] (German)', 'KREMS', W('Krems', 'de'))]},
    'cy-koumandaria': {'say': [silent('Koumandaria', 'κουμανταρία', 'el')]},
    'za-constantia': {'say': [silent('Constantia')]},
    'jp-nagano-wine': {'say': [silent('Nagano')]},
    'it-bardolino': {'say': [silent('Bardolino')]},
    'ch-lavaux': {'say': [silent('Lavaux', lang='fr')]},
    'au-yarra-valley': {'say': [silent('Yarra')]},
    'au-mornington-peninsula': {'say': [silent('Mornington Peninsula')]},
    'it-cannonau-di-sardegna': {'say': [silent('Cannonau')]},
    'au-margaret-river': food('Cabernet Sauvignon', 'Chardonnay', 'Sauvignon Blanc', 'Semillon', table=AUS),
    'ca-fraser-valley': {
        'food': guide('General guide by grape, not a rule of the valley. Pinot Noir: fish, game birds, grilled beef and lamb. Pinot Gris: Asian and Latin American dishes. Bacchus, as served in England: asparagus, seafood, Thai and Indian dishes. No food guide was found for Siegerrebe.', WBC, GBA, GBW),
        'foods': ['meat', 'poultry', 'seafood', 'veg']},
    'es-penedes': {
        'food': guide('General guide by grape, not a rule of the region. Sparkling wine from Xarel·lo and its partners: asparagus, salads, fried food, seafood or a simple cheese plate. Young Macabeu: coconut curries and noodle bowls. Aged Macabeu: roast meat with herbs. No food guide was found for Parellada alone.',
                      WF('xarel-lo', 'Xarel·lo'), WF('viura', 'Viura (Macabeo)')),
        'foods': ['cheese', 'meat', 'seafood', 'veg']},
    'ro-cotnari': {
        'food': guide('General guide for noble-sweet wines, not a rule of Cotnari: fruity desserts, ice cream, sorbets or fruit cake. No food guide was found for the drier wines.', D_NOBLE), 'foods': []},
    'us-long-island': food('Merlot', 'Chardonnay', 'Cabernet Franc', 'Cabernet Sauvignon'),
    'us-monticello': plus(food('Cabernet Franc', 'Cabernet Sauvignon', 'Nebbiolo', after=' For Petit Verdot, Virginia’s wine board adds steak, lamb chops and portobello mushrooms.'), VWINE, tags='meat veg'),
    'za-paarl': food('Shiraz', 'Cabernet Sauvignon', 'Chenin Blanc', 'Pinotage', 'Chardonnay', table=PINOTAGE),
}
PART = {  # one word of a name that the page splits in two
    'es-ribera-del-duero': say('Duero', '/ˈdweɾo/ (Spanish)', 'DWEH-ro', W('Duero')),
    'fr-saumur-champigny': silent('Champigny', lang='fr'),
}


def apply(C):
    for i, rows in PAGES.items():
        C[i].update(copy.deepcopy(rows))
        if not C[i].get('foods'): C[i].pop('foods', None)
    for i, s in PART.items():
        at = [n for n, x in enumerate(C[i]['say']) if x['text'] == s['text']]
        assert len(at) == 1, f'{i}: {s["text"]} is not on the page once'
        C[i]['say'][at[0]] = copy.deepcopy(s)


# ================================================================ grapes
TXG = S('https://texaswinegrowers.com/2025/09/08/the-best-way-to-pair-wines-with-foods/', 'The best way to pair wines with foods', 'Texas Wine Growers', 'reliable')
CLWT = S('https://cayugawinetrail.com/about/blog/the-ultimate-cayuga-lake-wine-pairing-guide-for-thanksgiving', 'Cayuga Lake wines for Thanksgiving', 'Cayuga Lake Wine Trail', 'reliable')
XAREL = WF('xarel-lo', 'Xarel·lo')


def dish(text, tags, *src): return {'food': own(text, *src), 'food_tags': tags.split()}


GRAPES = {
    'alvarinho': {'say': say('Albariño', '/albaˈɾiɲo/ (Spanish)', 'al-bah-REE-nyo', W('albariño'))},
    'godello': {'say': say('Godello', '[ɡoˈðeʎʊ] (Galician)', 'go-DEH-lyo', W('godello'))},
    'torrontes-riojano': {'say': say('Torrontés Riojano', '/toronˈtes rjoˈxano/ (Spanish)', 'tor-ron-TESS ryo-HAH-no', W('torrontés'), W('riojano'))},
    'furmint': {'say': say('Furmint', '[ˈfurmint] (Hungarian)', 'FOOR-mint', W('furmint'))},
    'fiano': {'say': say('Fiano', '/ˈfja.no/ (Italian)', 'FYAH-no', W('fiano'))},
    'corvina-veronese': {'say': say('Corvina', '/korˈvi.na/ (Italian, the feminine form of corvino)', 'kor-VEE-nah', W('corvina'), W('corvino'))},
    'saperavi': {'say': say('Saperavi', '[säpʰe̞ɾävi] (Georgian)', 'sah-peh-rah-vee', W('საფერავი'))},
    'koshu': {'say': say('Kōshū', '[ko̞ːɕɨː] (Japanese)', 'KOH-shoo', W('甲州'))},
    'longyan': {'say': say('Longyan', '/lʊŋ³⁵ jɛn²¹⁴⁻²¹⁽⁴⁾/ (Mandarin)', 'loong-yen', W('龍眼'))},
    'kadarka-kek': {'say': say('Kadarka', '[ˈkɒdɒrkɒ] (Hungarian)', 'KAH-dar-kah', W('kadarka', 'hu'))},
    'carmenere': {'say': say('Carménère', '\\kaʁ.mə.nɛʁ\\ (French)', 'kar-muh-NAIR', W('carmenère', 'fr'))},
    'romorantin': {'say': say('Romorantin', '\\ʁɔ.mɔ.ʁɑ̃.tɛ̃\\ (French)', 'ro-mo-rahn-TAN (the n’s are not sounded)', W('romorantin', 'fr'))},
    'poulsard-noir': {'say': say('Poulsard', '\\pul.saʁ\\ or \\pu.saʁ\\ (French)', 'pool-SAR or poo-SAR', W('poulsard', 'fr'))},
    'gringet': {'say': say('Gringet', '\\ɡʁɛ̃.ʒɛ\\ (French)', 'gran-ZHEH (the n is not sounded)', W('gringet', 'fr'))},
    'durif': {'say': say('Durif (the other name of Petite Sirah)', '\\dy.ʁif\\ (French)', 'doo-REEF', W('durif', 'fr'))},
    'vermentino': {'say': say('Vermentino', '\\vɛʁ.mɑ̃.ti.no\\ (French; no Italian one is given)', 'vair-mahn-tee-NO', W('vermentino', 'fr'))},
    'kerner': {'say': say('Kerner', '[ˈkɛʁnɐ] (German)', 'KAIR-ner', W('Kerner', 'de'))},
    'portugieser-blau': {'say': say('Portugieser', '[ˌpɔʁtuˈɡiːzɐ] (German)', 'por-too-GHEE-zer', W('Portugieser', 'de'))},
    'welschriesling': {'say': say('Welschriesling', '[ˈvɛlʃˌʁiːslɪŋ] (German)', 'VELSH-reess-ling', W('Welschriesling', 'de'))},
    'siegerrebe': {'say': say('Siegerrebe', '[ˈziːɡɐˌʁeːbə] (German)', 'ZEE-ger-ray-buh', W('Siegerrebe', 'de'))},
    'huxelrebe': {'say': say('Huxelrebe', '[ˈhʊksl̩ˌʁeːbə] (German)', 'HOOK-sel-ray-buh', W('Huxelrebe', 'de'))},
    'verdejo-blanco': {'say': silent('Verdejo', 'verdejo')},
    'cinsaut': dish('General guide: snails, stews and beef cooked in red wine.', 'meat', WF('cinsault', 'Cinsault')),
    'listan-prieto': dish('General guide: tapas, oily fish, duck, chicken, mushrooms and grilled vegetables.', 'seafood poultry veg', WF('pais', 'País')),
    'corbeau': dish('General guide: empanadas, pork tacos and curried potatoes.', 'pork veg spicy', WF('bonarda', 'Bonarda')),
    'frappato-di-vittoria': dish('General guide: roast turkey, roasted red peppers and sun-dried tomatoes.', 'poultry veg', WF('frappato', 'Frappato')),
    'muscat-of-alexandria': dish('General guide: almond biscuits, cold meats, and soft to strong cheeses.', 'dessert pork cheese', WF('muscat-of-alexandria', 'Muscat of Alexandria')),
    'parellada': dish('No source names dishes for Parellada alone. It mostly goes into Cava. General guide for Cava: asparagus, salads, fried food, seafood or a simple cheese plate.', 'seafood veg cheese', XAREL),
    'blanc-du-bois': dish('Oysters, say the Texas growers. Its fresh acidity also suits rich or fatty food.', 'seafood', TXG),
    'cayuga-white': dish('Herb or sausage stuffing, says the Cayuga Lake Wine Trail of one local bottle.', 'pork', CLWT),
}


def apply_grapes(G):
    for g, rows in GRAPES.items():
        old = G[g]
        for k in rows:
            if k != 'food_tags': assert 'na' in (old.get(k) or {'na': 1}), f'{g}.{k}: already filled'
        old.update(copy.deepcopy(rows))
