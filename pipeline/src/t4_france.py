"""Tier 4-1 (23 Dec 2026): nine wine areas of the Loire, Beaujolais and the northern Rhône.

Run after t3_france.py and before build_curated.py. Safe to run again: every value is set, not appended.
The wine and land texts stay as they are: clear English from pipeline/text/clean (see clean_english.py).
The French documents are the rule books of 2011 in the EU register. Château-Grillet has none there, so its page rests on INAO.
"""
import json

import batch11_spain_italy as b11
import batch15_france_italy as b15
from batch9_usa import ROOT, S, RULE, load
from t3_france import CC, IN, WK, VT, OLD, ALLW, edit

wine = b11.wine
BJ = lambda path, name: S(f'https://www.beaujolais.com/en/appellation/{path}/', name, 'Inter Beaujolais (producers’ body)')
DC = lambda path, name: S(f'https://www.decanter.com/{path}/', name, 'Decanter', 'reliable')
PR = lambda url, name, who: S(url, name, f'{who} (producer)', 'secondary')

LO_SV = S('https://www.vinsdeloire.fr/en/wine-encyclopedia/conservation/uncork-refresh-and-decant-loire-wine', 'Uncork, refresh and decant a Loire wine (general guide)', 'Vins de Loire (InterLoire)')
SA_CC, SA_IN = CC(3011, 'Savennières'), IN(29061, 'Savennières')
SA_VL = S('https://www.vinsdeloire.fr/en/loire-wines/savennieres', 'Savennières', 'Vins de Loire (InterLoire)')
SA_DC, SA_DP = DC('features/savennieres-get-savvy-248285', 'Savennières: get savvy'), DC('premium/regional-profile-savennieres-412880', 'Regional profile: Savennières')
BO_CC, BO_VT = CC(2917, 'Bourgueil'), VT('meilleurs-accords-mets-vins-bourgueil-aoc', 'Bourgueil')
SC_CC, SC_VT = CC(3008, 'Saumur-Champigny'), VT('meilleurs-accords-mets-vin-saumur-champigny', 'Saumur-Champigny')
SC_WK = WK('Saumur_(wine)', 'Saumur (wine)')
FL_CC, FL_BJ = CC(5186, 'Fleurie'), BJ('fleurie', 'Fleurie')
FL_DR = PR('https://www.drouhin.com/en_US/wine/fleurie/2021', 'Fleurie 2021', 'Joseph Drouhin')
MG_CC, MG_BJ, MG_VT = CC(5182, 'Morgon'), BJ('morgon', 'Morgon'), VT('chiroubles-morgon-lequel-choisir', 'Chiroubles and Morgon')
MG_WK = WK('Beaujolais', 'Beaujolais')
MV_CC, MV_IN, MV_BJ = CC(6747, 'Moulin-à-Vent'), IN(29118, 'Moulin-à-Vent'), BJ('moulin-a-vent', 'Moulin-à-Vent')
CO_CC, CO_IN = CC(6021, 'Cornas'), IN(31029, 'Cornas')
CO_JA = PR('https://jaboulet.com/storage/2024/03/Cornas_Les-Grandes-Terrasses-2022.pdf', 'Les Grandes Terrasses 2022, Cornas (technical sheet)', 'Paul Jaboulet Aîné')
CO_JW = PR('https://jaboulet.com/products/cornas-les-grandes-terrasses-rouge/', 'Les Grandes Terrasses, Cornas', 'Paul Jaboulet Aîné')
CO_CH = PR('https://www.chapoutier.com/media/produit_ft_import/temenos.pdf', 'Temenos, Cornas (technical sheet, in French)', 'M. Chapoutier')
CD_CC, CD_IN = S('https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/15439', 'Cahier des charges: Condrieu, 2014 (in French)', CO_CC['publisher']), IN(33849, 'Condrieu')
CD_GU = PR('https://www.guigal.com/en/wine/condrieu/', 'Condrieu', 'E. Guigal')
CD_GD = PR('https://www.guigal.com/wp-content/uploads/FT_EN_Condrieu-La-Doriane.pdf', 'La Doriane, Condrieu (technical sheet)', 'E. Guigal')
CG_IN = IN(33817, 'Château-Grillet')
CG_ES = PR('https://chateau-grillet.com/?p=4715', 'History of the estate', 'Château-Grillet')
CG_DC, CG_WK = DC('premium/producer-profile-chateau-grillet-471740', 'Producer profile: Château-Grillet'), WK('Château-Grillet_AOC', 'Château-Grillet AOC')

CHB, CF, CS, PA = ('chenin-blanc', 'Chenin Blanc'), ('cabernet-franc', 'Cabernet Franc'), ('cabernet-sauvignon', 'Cabernet Sauvignon'), ('pineau-d-aunis', 'Pineau d’Aunis')
GA, ACC = ('gamay-noir', 'Gamay'), [('aligote', 'Aligoté'), ('chardonnay-blanc', 'Chardonnay'), ('melon', 'Melon')]
SY, VI = ('syrah', 'Syrah'), ('viognier', 'Viognier')
CRU_RULE = 'Gamay. White vines (Aligoté, Chardonnay, Melon) may stand mixed among it, up to 15% of a plot'
CRU_AGE = [RULE('All wine', 'Aged at least until 1 March after the harvest, and sold from 15 March')]
CRU_NOTE = 'At least 6,000 vines per hectare. Watering the vines is not allowed. The white grapes may only be used when they grow mixed among the Gamay, and all are made into wine together.'


def one(_, *grapes, acc=()):
    return [('', 'all wines', list(grapes), list(acc))]


R = {
    'fr-savennieres': {
        'spec': SA_CC, 'body': None, 'version': '9 September 2011',
        'year': (1952, 'The protected name was created by a decree of 8 December 1952.', [SA_CC]),
        'history': ('Vines spread from the abbeys of Angers to these slopes long ago. Around 1130, monks planted the hillside now called La Roche aux Moines. In 1140, nuns built a convent at La Possonnière with large walled vineyards. In the 15th century King René of Anjou tasted a glass here and called it “a drop of gold”; the plot still bears that name. In 1952 the protected name came, at first mainly for wines with some sugar. Later the growers turned it towards dry wine. In 2009 there were 34 of them.',
                    [(1130, 'Monks plant La Roche aux Moines (about 1130)'), (1140, 'A convent is built at La Possonnière'), (1952, 'The AOC is created (8 December)')], [SA_CC]),
        'styles': {'Savennières (sec)': 'Dry still white wine', 'Savennières demi-sec': 'Medium-dry still white wine', 'Savennières moelleux / doux': 'Sweet still white wine, from grapes shrivelled on the vine or with noble rot'},
        'rule': {n: 'Only Chenin Blanc' for n in ('Savennières (sec)', 'Savennières demi-sec', 'Savennières moelleux / doux')},
        'roles': one('', CHB),
        'rules': {'ageing': [RULE('All wine', 'Aged at least until 15 March after the harvest, and sold from 1 April')], 'note': 'Dry and medium-dry wines may give up to 50 hl per hectare, the others 35 hl. Watering the vines is not allowed.'},
        'grapes_note': 'Savennières is made only from Chenin Blanc.', 'principal': ['chenin-blanc'], 'note': OLD, 'summary': None,
        'somm_notes': 'Savennières Roche aux Moines and Coulée de Serrant are protected names of their own, with pages of their own.',
    },
    'fr-bourgueil': {
        'spec': BO_CC, 'body': None, 'version': '23 September 2011',
        'year': (1937, 'The protected name was created by a decree of 31 July 1937.', [BO_CC]),
        'history': ('The vineyard seems to begin with the abbey of Bourgueil, founded in 990. In 1189 Abbot Baudry praised the monastery and its wine. Vines then spread beyond the abbey walls to the slopes and the old river terraces. From the 17th century the wine went by river and sea to Flanders. Phylloxera was slow to cross the sandy soils, and growers soon replanted with Cabernet Franc alone. In 2009 there were 1,400 hectares and 180 growers, and about 95% of the wine was red.',
                    [(990, 'The abbey of Bourgueil is founded'), (1189, 'Abbot Baudry praises the wine'), (1937, 'The AOC is created (31 July)')], [BO_CC]),
        'styles': {'Bourgueil rouge': 'Dry red wine', 'Bourgueil rosé': 'Dry rosé wine'},
        'rule': {n: 'Cabernet Franc, with at most 10% Cabernet Sauvignon in the vineyard' for n in ('Bourgueil rouge', 'Bourgueil rosé')},
        'roles': one('', CF, acc=[CS]),
        'rules': {'note': 'Reds hold at most 2 g of sugar per litre and rosés 4 g. Cabernet Sauvignon may take up at most 10% of the vines.'},
        'grapes_note': ALLW, 'principal': ['cabernet-franc'], 'note': OLD, 'summary': None,
        'somm_notes': 'The rule book states no first date of sale of its own.',
    },
    'fr-saumur-champigny': {
        'spec': SC_CC, 'body': None, 'version': '8 June 2011',
        'year': (1957, 'The protected name was created by a decree of 31 December 1957.', [SC_CC]),
        'history': ('In 1066 the monks of Saint-Florent cleared a hillside above the Loire and planted it. For centuries the place was known for white wine. Around 1630 Cardinal Richelieu sent thousands of Cabernet Franc vines here, though the grape may have come earlier. Red wine grew slowly. At the end of the 19th century Antoine Cristal, a grower at Parnay, showed how good it could be. A co-operative cellar followed in 1957, the same year as the protected name.',
                    [(1066, 'Monks clear and plant the first hillside'), (1630, 'Richelieu sends Cabernet Franc vines (about 1630)'), (1957, 'A co-operative cellar and the AOC (31 December)')], [SC_CC]),
        'styles': {'Saumur-Champigny': 'Dry red wine'},
        'rule': {'Saumur-Champigny': 'Cabernet Franc, with at most 15% Cabernet Sauvignon and Pineau d’Aunis together'},
        'roles': one('', CF, acc=[CS, PA]),
        'rules': {'note': 'Cabernet Sauvignon and Pineau d’Aunis together may make up at most 15% of the vines and of the blend. Watering the vines is not allowed.'},
        'grapes_note': ALLW, 'principal': ['cabernet-franc'], 'note': OLD,
        'summary': 'Dark ruby Cabernet Franc reds with red fruit or violet; fresh, round and supple, good young or after a few years.',
        'tasting': [wine('Saumur-Champigny', 'Red', 'red', 'still', 'often dark ruby', 'red fruit or violet', 'fresh, round and supple; good young and after a few years', 'Une robe souvent rubis foncé annonce, fréquemment, des arômes de fruits rouges ou de violette. Frais, ronds et souples')],
        'somm_notes': 'The rule book states no first date of sale of its own.',
    },
    'fr-fleurie': {
        'spec': FL_CC, 'body': 'Inter Beaujolais', 'version': '2 December 2011',
        'year': (1936, 'The protected name was created by a decree of 11 September 1936.', [FL_CC]),
        'history': ('Vines here are first recorded in 987, on land of the abbey of Arpayé. From the late 15th century rich families from Lyon bought vineyards. In the 18th century the wine reached Paris. The growers opened a shared cellar in 1927, and Marguerite Chabert later led it. The protected name came in 1936.',
                    [(987, 'Vines are first recorded'), (1927, 'The growers open a shared cellar'), (1936, 'The AOC is created (11 September)')], [FL_CC]),
        'styles': {'Fleurie': 'Dry red wine'}, 'rule': {'Fleurie': CRU_RULE},
        'roles': one('', GA, acc=ACC), 'rules': {'ageing': CRU_AGE, 'note': CRU_NOTE},
        'grapes_note': ALLW, 'principal': ['gamay-noir'], 'note': OLD, 'summary': None,
        'somm_notes': 'Fleurie is one of the ten crus of Beaujolais.',
    },
    'fr-morgon': {
        'spec': MG_CC, 'body': 'Inter Beaujolais', 'version': '2 December 2011',
        'year': (1936, 'The protected name was created by a decree of 11 September 1936.', [MG_CC]),
        'history': ('A deed of 956 proves that vines already grew at Villié-Morgon. From the end of the 15th century, families from Lyon, rich from silk and banking, built up the vineyard. In the 19th century the wine writer Jullien praised Morgon. The protected name came in 1936. In 1953 the growers opened a tasting cellar at the Château de Fontcrenne. Growers have their own verb for the taste of wines from the schist here, above all from the Py hill: “morgonner”.',
                    [(956, 'A deed names vines at Villié-Morgon'), (1936, 'The AOC is created (11 September)'), (1953, 'A tasting cellar opens at the Château de Fontcrenne')], [MG_CC]),
        'styles': {'Morgon': 'Dry red wine'}, 'rule': {'Morgon': CRU_RULE},
        'roles': one('', GA, acc=ACC), 'rules': {'ageing': CRU_AGE, 'note': CRU_NOTE},
        'grapes_note': ALLW, 'principal': ['gamay-noir'], 'note': OLD + ' INAO approved a newer version on 20 February 2024.', 'summary': None,
        'somm_notes': 'Morgon is one of the ten crus of Beaujolais.',
    },
    'fr-moulin-a-vent': {
        'spec': MV_CC, 'body': 'Inter Beaujolais', 'version': '6 December 2011',
        'year': (1936, 'The protected name was created by a decree of 11 September 1936.', [MV_CC]),
        'history': ('The wine takes its name from a windmill built in 1550, now a listed monument. A court in Mâcon ruled on the name on 17 April 1924, and the growers formed a union a year later. In 1934 a co-operative cellar opened at the Château des Michauds in Chénas. The protected name came in 1936. In 2010 there were 650 hectares of vines.',
                    [(1550, 'The windmill is built'), (1924, 'A court rules on the name (17 April)'), (1925, 'The growers form a union'), (1934, 'A co-operative cellar opens'), (1936, 'The AOC is created (11 September)')], [MV_CC]),
        'styles': {'Moulin-à-Vent': 'Dry red wine'}, 'rule': {'Moulin-à-Vent': CRU_RULE},
        'roles': one('', GA, acc=ACC), 'rules': {'ageing': CRU_AGE, 'note': CRU_NOTE},
        'grapes_note': ALLW, 'principal': ['gamay-noir'], 'note': OLD, 'summary': None,
        'somm_notes': 'Moulin-à-Vent is one of the ten crus of Beaujolais. It is named after a windmill, not a village.',
    },
    'fr-cornas': {
        'spec': CO_CC, 'body': None, 'version': '7 December 2011',
        'year': (1938, 'The protected name was created by a decree of 5 August 1938.', [CO_CC]),
        'history': ('The oldest written trace of vines at Cornas dates from about the 10th century, when a plot was given to a churchman. Mules carried the wine west into the hills, where it was traded for wheat. A new canal opened the road to Paris at the end of the 18th century. In 1937 Cornas became part of Côtes du Rhône, and in 1938 it got a name of its own. Merchants made most of the wine until 1952, when a grower first bottled his own. In 2009 there were about 115 hectares of vines.',
                    [(1937, 'Part of the new AOC Côtes du Rhône (19 November)'), (1938, 'The AOC is created (5 August)'), (1952, 'First bottling by a grower')], [CO_CC]),
        'styles': {'Cornas': 'Dry red wine'}, 'rule': {'Cornas': 'Only Syrah'},
        'roles': one('', SY),
        'rules': {'note': 'The grapes must be picked by hand. At least 4,400 vines per hectare. The usual limit is 40 hl per hectare, and never more than 46 hl.'},
        'grapes_note': 'Cornas is made only from Syrah.', 'principal': ['syrah'], 'note': OLD,
        'summary': 'Very dark Syrah reds, garnet to almost black, powerful and firmly built, at their best after long keeping.',
        'tasting': [wine('Cornas', 'Red', 'red', 'still', 'very dark garnet, sometimes almost black, with amber tones in age', None, 'powerful and firmly built; at its best after long keeping', 'Les vins présentent toujours une robe très foncée, grenat, voire presque noire … Ils sont puissants et charpentés et atteignent leur apogée après une longue garde.')],
        'somm_notes': 'The rule book states no first date of sale of its own.',
    },
    'fr-condrieu': {
        'spec': CD_CC, 'body': None, 'version': '26 June 2014',
        'year': (1940, 'The protected name was created by a decree of 27 April 1940, for three villages. Four more joined in 1967.', [CD_CC]),
        'history': ('A Roman mosaic found 12 kilometres away shows the harvest and the treading of grapes. In the 17th century the wine went to Paris along the Loire, to avoid the high taxes of Lyon and Mâcon. Phylloxera, war and factory jobs then emptied the steep hills. By 1965 only about 8 hectares of Viognier were left, here and in the world. The vineyard was replanted from them, and by 2009 there were about 150 hectares and 80 producers.',
                    [(1940, 'The AOC is created for three villages (27 April)'), (1965, 'Only about 8 hectares of Viognier are left'), (1967, 'The area grows by four villages')], [CD_CC]),
        'styles': {'Condrieu': 'Still white wine, usually dry, sometimes medium-dry', 'Condrieu moelleux / doux': 'Sweet white wine from overripe grapes, made in tiny amounts'},
        'rule': {n: 'Only Viognier' for n in ('Condrieu', 'Condrieu moelleux / doux')},
        'roles': one('', VI),
        'rules': {'note': 'The grapes must be picked by hand. At least 6,500 vines per hectare. The usual limit is 41 hl per hectare, and never more than 46 hl.'},
        'grapes_note': 'Condrieu is made only from Viognier.', 'principal': ['viognier'], 'note': 'Read from the French rule book published on 26 June 2014, the version kept in the EU register. Later changes may not be shown.', 'summary': None,
        'somm_notes': 'Most Condrieu is dry today. In the middle of the 19th century it was a sweet wine.',
    },
    'fr-chateau-grillet': {
        'spec': CG_IN, 'body': None, 'version': None,
        'year': (1936, 'The protected name was created in 1936.', [CG_IN, CG_WK]),
        'history': ('This small vineyard has been known since the 17th century. In 1787 Thomas Jefferson came here. In 1814 the cellar list of the Château de Malmaison counted 296 bottles of it, and in 1829 bottles were bought for King George IV of England. The Neyret-Gachet family owned it from 1827 to 2011. The protected name came in 1936. In 2011 François Pinault’s group, now Artémis Domaines, bought the estate, and it was certified organic in 2016.',
                    [(1787, 'Thomas Jefferson visits'), (1814, 'The cellar of Malmaison holds 296 bottles'), (1936, 'The AOC is created'), (2011, 'François Pinault buys the estate'), (2016, 'Certified organic')], [CG_IN, CG_ES, CG_DC]),
        'styles': {'Château-Grillet': 'Dry still white wine, aged at least 18 months, partly in oak'}, 'rule': {'Château-Grillet': 'Only Viognier'},
        'roles': one('', VI),
        'rules': {'ageing': [RULE('All wine', 'At least 18 months, partly in oak barrels')]},
        'grapes_note': 'Château-Grillet is made only from Viognier.', 'principal': ['viognier'],
        'note': 'Read from the INAO product page. The EU register holds no rule book for this name.', 'summary': None,
        'somm_notes': 'The whole protected name belongs to one estate.',
    },
}

NAMES = {'fr-savennieres': ['savennieres sec'], 'fr-bourgueil': ['bourgueil rouge', 'bourgueil rose'], 'fr-saumur-champigny': ['saumur champigny', 'champigny'],
         'fr-fleurie': ['fleurie beaujolais'], 'fr-morgon': ['cote du py', 'morgon cote du py', 'villie morgon'], 'fr-moulin-a-vent': ['moulin a vent', 'moulin a vent beaujolais'],
         'fr-cornas': ['cornas rouge'], 'fr-condrieu': ['condrieu blanc'], 'fr-chateau-grillet': ['chateau grillet']}


def keep():
    """The clear English already on the page stays; the steps stay where the tasting words are new."""
    for rid, x in R.items():
        ot = load(f'data/regions/{rid}.json')['official_texts']
        for k in ('wine', 'link'):
            assert ot[k]['translated_by'] == 'editorial', (rid, k)
            x[k] = ot[k]['text']
        if x.get('tasting'):
            x['steps'] = load(f'data/somm/{rid}.json').get('ladder') or []


def names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, ns in NAMES.items():
        e = by['region', rid]
        e['n'] += [k for k in (b11.norm(n) for n in ns) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')))


if __name__ == '__main__':
    keep()
    shares = {rid: load(f'data/regions/{rid}.json')['grapes'].get('proportion_rules') for rid in R}
    b15.run(R)
    for rid, x in shares.items():  # the vineyard shares, already in clear English, stay
        if x:
            edit(rid, lambda d: d['grapes'].update(proportion_rules=x))
    ix = load('data/web/somm.json')  # tasting words are new for Cornas and Saumur-Champigny
    for rid in R:
        if load(f'data/somm/{rid}.json').get('wines') and 't' not in ix['regions'][rid]:
            ix['regions'][rid] = 't' + ix['regions'][rid]
            ix['counts']['tasting'] += 1
    (ROOT / 'data/web/somm.json').write_text(json.dumps(ix, ensure_ascii=False, separators=(',', ':')))
    names()
    print(len(R), 'regions')
