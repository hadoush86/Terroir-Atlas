"""Typical guidance for grape pages (taste, food, how to say it), toward the 20 curated grapes.

Every line is TYPICAL guidance from a named wine body or reliable source, summarised in our own words, never a rule.
Where-it-is-planted and where-the-rules-allow-it come from the atlas's own data (planted.json, the permitted lists).
Read 2026-12-17. Output: data/web/grape_guides.json
"""
import json
from pathlib import Path

OUT = Path(__file__).resolve().parents[2] / 'data' / 'web' / 'grape_guides.json'


def S(url, title, publisher, tier='official'):
    return {'url': url, 'title': title, 'publisher': publisher, 'tier': tier, 'accessed': '2026-12-17'}


def WIKT(word):
    return S(f'https://en.wiktionary.org/wiki/{word}', f'“{word.replace("_", " ")}”, pronunciation', 'Wiktionary (CC BY-SA 4.0)', 'reliable')


CIVB_CS = S('https://www.bordeaux.com/en/grape-varieties/cabernet-sauvignon/', 'Cabernet Sauvignon (grape variety)', 'Conseil Interprofessionnel du Vin de Bordeaux (bordeaux.com)')
NAPA_CS = S('https://www.napavalley.com/blog/napa-valley-cabernet-sauvignon/', 'Napa Valley Cabernet Sauvignon: its history, character and pairings', 'Visit Napa Valley (napavalley.com)', 'reliable')
BIVB_CH = S('https://www.bourgogne-wines.com/wine-and-terroir/our-grape-varietals-our-colors/chardonnay/chardonnay-a-bourgogne-original-that-has-travelled-the-world,2797,10602.html', 'Chardonnay: the ultimate interpreter of terroir', 'Bureau Interprofessionnel des Vins de Bourgogne (BIVB)')
BIVB_BGN = S('https://www.bourgogne-wines.com/wine-and-terroir/bourgogne-and-its-appellations/bourgogne,2458,9253.html?&args=Y29tcF9pZD0yMjc4JmFjdGlvbj12aWV3RmljaGUmaWQ9MjI1Jnw%3D', 'Bourgogne (regional appellation): white wines and food', 'Bureau Interprofessionnel des Vins de Bourgogne (BIVB)')
BIVB_PN = S('https://www.bourgogne-wines.com/wine-and-terroir/our-grape-varietals-our-colors/pinot-noir/the-bourgogne-wine-region-birthplace-of-the-pinot-noir-varietal,2798,10603.html', 'Pinot Noir: the prodigal child of the Bourgogne wine region', 'Bureau Interprofessionnel des Vins de Bourgogne (BIVB)')
DWI_PN = S('https://www.winesofgermany.com/our-wine/grape-varieties/grape-variety/94/sp%C3%A4tburgunder-pinot-noir', 'Spätburgunder / Pinot Noir (grape variety)', 'Deutsches Weininstitut (Wines of Germany)')

G = {
    'cabernet-sauvignon': {
        'say': {'text': 'Cabernet Sauvignon', 'ipa': '/kæbə(ɹ)ˈneɪ səʊvɪˈnjɒn/', 'easy': 'kab-er-NAY soh-vin-YON', 'src': [WIKT('Cabernet_Sauvignon')]},
        'taste': {'text': 'Powerful and structured, with firm tannins. Very aromatic: blackcurrant (cassis), liquorice and mint, with a hint of forest floor as it ages. Its tannin lets it age for many years.', 'src': [CIVB_CS, NAPA_CS]},
        'about': {'text': 'An old Bordeaux variety, the natural offspring of Cabernet Franc and Sauvignon Blanc. Small bunches of tiny berries; it ripens late, likes oak and does best on warm, gravelly soils.', 'src': [NAPA_CS, CIVB_CS]},
        'food': {'text': 'Rich meat such as beef and lamb (a steakhouse classic), braised lamb shank or osso buco; mushrooms and stewed beans; firm cheeses such as Cheddar, Gouda, aged Parmesan or Pecorino.', 'src': [NAPA_CS]},
    },
    'chardonnay-blanc': {
        'say': {'text': 'Chardonnay', 'ipa': '/ˌʃɑː(ɹ)dəˈneɪ/', 'easy': 'shar-duh-NAY', 'src': [WIKT('Chardonnay')]},
        'taste': {'text': 'Not strongly aromatic itself, so it shows its place. Pale gold with green glints when young, deeper gold with age or oak. In Chablis: citrus, green apple, flint (silex); in the Côte de Beaune: white-fleshed fruit with floral, creamy and oaky notes; further south: fresh fruit and nuts, with honey and vanilla after barrel ageing.', 'src': [BIVB_CH]},
        'about': {'text': 'Named after the village of Chardonnay in the Mâconnais (Burgundy). Grown around the world because it adapts so well; in Burgundy it does best on marl and limestone.', 'src': [BIVB_CH]},
        'food': {'text': 'White Bourgogne (Chardonnay) as an aperitif, with fish and shellfish, onion tart, and soft or hard cheeses such as Brie, Vacherin, Mont d’Or, Beaufort, Comté and Gruyère.', 'src': [BIVB_BGN]},
    },
    'pinot-noir': {
        'say': {'text': 'Pinot Noir', 'ipa': '/ˌpiːnəʊ ˈnwɑː(ɹ)/', 'easy': 'PEE-noh NWAHR', 'src': [WIKT('Pinot_Noir')]},
        'taste': {'text': 'Usually bright ruby, paling to brick with age. Young: red and black berries (cherry, blackcurrant, strawberry), sometimes pepper and cinnamon; with age: jam or kirsch, mushroom, truffle and leather. Rounded, with delicate tannins.', 'src': [BIVB_PN, DWI_PN]},
        'about': {'text': 'Native to Burgundy, first written of in 1375; fine-skinned, hard to grow and very prone to vine diseases, it needs a northerly climate. It is Germany’s main red grape (Spätburgunder), about 11 % of German vineyards.', 'src': [BIVB_PN, DWI_PN]},
        'food': {'text': 'Fuller Pinot Noirs with roasts, game or a cheese platter; served at 16–18 °C (the German Wine Institute’s guide).', 'src': [DWI_PN]},
    },
}

if __name__ == '__main__':
    OUT.write_text(json.dumps({'checked': '2026-12-17', 'grapes': G}, ensure_ascii=False, indent=1))
    print(len(G), 'grape guides written')
