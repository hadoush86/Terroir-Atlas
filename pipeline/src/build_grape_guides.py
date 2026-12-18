"""Typical guidance for grape pages (taste, food, how to say it), toward the 20 curated grapes.

Every line is TYPICAL guidance from a named wine body or reliable source, summarised in our own words, never a rule.
Where-it-is-planted and where-the-rules-allow-it come from the atlas's own data (planted.json, the permitted lists).
Read 2026-12-17. Output: data/web/grape_guides.json
"""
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
}

if __name__ == '__main__':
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
    OUT.write_text(json.dumps({'checked': '2026-12-18', 'grapes': G}, ensure_ascii=False, indent=1))
    print(len(G), 'grape guides written')
