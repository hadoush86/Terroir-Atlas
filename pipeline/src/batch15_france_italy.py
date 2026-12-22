"""Batch 15 (France and Italy, third round, 22 Dec 2026): facts read from the rule books and the wine bodies.

Same job as batch11_spain_italy.py, whose run() it uses. The machine translations of the official texts are replaced by plain
English ones made for the atlas; the original stays next to them. Safe to run again: every value is set.
Run after batch14_asia.py and before build_curated.py.
"""
import json
import batch11_spain_italy as b11
from batch6_france import CDC
from batch9_usa import ROOT, S, RULE, load

b11.b8.LANG.update(fr='French')
style, wine = b11.style, b11.wine
STILL, SPARK = b11.STILL, b11.SPARK
LOIRE = 'Vins de Loire (InterLoire)'
AN_PC = CDC(5342, 'Anjou')
AN_L = S('https://www.vinsdeloire.fr/en/wine/anjou', 'Anjou', LOIRE)
HACH = lambda n, slug, name: S(f'https://www.hachette-vins.com/tout-sur-le-vin/appellations-vins/{n}/{slug}', f'AOC {name} (in French)', 'Hachette Vins (wine guide)', 'secondary')
AN_H, CH_H, CA_H, MD_H = HACH(466, 'anjou', 'Anjou'), HACH(491, 'chinon', 'Chinon'), HACH(291, 'cahors', 'Cahors'), HACH(307, 'madiran', 'Madiran')
CH_PC = CDC(4335, 'Chinon')
CA_PC = CDC(3920, 'Cahors')
CA_HI = S('https://vindecahors.fr/en/cahors-vineyard/history/', 'History of Cahors wine', 'Union Interprofessionnelle du Vin de Cahors (UIVC)')
CA_V = S('https://vindecahors.fr/en/cahors-vineyard', 'Cahors vineyard', 'Union Interprofessionnelle du Vin de Cahors (UIVC)')

CF, CS, CHEN, CHAR, SAUV = ('cabernet-franc', 'Cabernet franc'), ('cabernet-sauvignon', 'Cabernet-sauvignon'), ('chenin-blanc', 'Chenin'), ('chardonnay-blanc', 'Chardonnay'), ('sauvignon-blanc', 'Sauvignon')

R = {
    # ---- chunk 1 ----
    'fr-anjou': {
        'spec': AN_PC, 'body': 'InterLoire (Interprofession des Vins du Val de Loire)',
        'year': (1964, 'The present rules go back to the decree of 9 May 1964 (rule book, chapter I).', [AN_PC]),
        'history': ('Vines have grown in Anjou since Roman times. The wine became famous in the 12th century, when King Henry II ruled over both Anjou and England. From the 16th century, Dutch traders bought it for their country and their colonies. War and taxes ruined the trade, and then the vine pest phylloxera came. White wine from Chenin had made the name of Anjou. After the pest, growers planted Cabernet Franc, and the rosés Cabernet d’Anjou and Rosé d’Anjou became well known.',
                    [(1881, 'The vineyard covers 45,000 hectares'), (1893, 'After phylloxera, 10,000 hectares are left'), (1964, 'Decree on the name Anjou (9 May)')], [AN_PC]),
        'wine': 'White wine is mostly dry, but it can also be off-dry or sweet. It smells of flowers, such as hawthorn, lilac and lime blossom, and of citrus, plum and pear. It is round and full, with a fresh and fine finish.\n\nRed wine has a rather strong scent of red fruit. It has some tannin, but it must stay light. It is best within three years. Reds called Anjou Gamay are fresh, lively and easy to drink young.\n\nSparkling wine is fine, fruity and light.\n\nRosé is sold under two other names: Rosé d’Anjou and Cabernet d’Anjou.',
        'link': 'Anjou lies mostly in the south of the département of Maine-et-Loire, on the slopes above the Loire and its side rivers.\n\nTwo kinds of rock meet here. In the west lies old, dark schist and slate: people call it “black Anjou”. In the east lies soft, pale chalk, called tuffeau: “white Anjou”.\n\nThe Atlantic keeps the weather mild. People speak of the “sweetness of Anjou”. Hills in the west stop much of the rain. Late autumn sun on the slopes lets Chenin ripen fully.',
        'version': '15 November 2011',
        'roles': [('blancs', 'white wines', [CHEN], [CHAR, SAUV]), ('rouges', 'red wines', [CF, CS], [('grolleau-noir', 'Grolleau'), ('pineau-d-aunis', "Pineau d'Aunis")]), ('gamay', 'Anjou Gamay', [('gamay-noir', 'Gamay')], [])],
        'styles': {'Anjou blanc': 'White wine, mostly dry', 'Anjou rouge': 'Red wine, sold from 15 January after the harvest', 'Anjou Gamay': 'Red wine from Gamay', 'Anjou primeur / nouveau': 'Young red wine from Gamay, sold in the autumn of the harvest',
                   'Anjou mousseux blanc': 'White sparkling wine, second fermentation in the bottle', 'Anjou mousseux rosé': 'Rosé sparkling wine, second fermentation in the bottle'},
        'rule': {'Anjou blanc': 'At least 80% Chenin', 'Anjou rouge': 'At least 70% Cabernet Franc and Cabernet Sauvignon; at most 10% Grolleau', 'Anjou mousseux blanc': 'At least 70% Chenin; at most 10% Chardonnay'},
        'rules': {'ageing': [RULE('Red', 'Aged until at least 15 January after the harvest'), RULE('Sparkling', 'At least 9 months from the bottling for the second fermentation'), RULE('Yield', 'At most 65 hl per hectare for white and red, 72 for Anjou Gamay and 76 for sparkling wine')],
                  'note': 'The shares of the grapes for white and red are rules for the vineyard, and the wine must follow the same shares.'},
        'note': 'Rosé d’Anjou and Cabernet d’Anjou stand in the same rule book, but they are names of their own.',
        'summary': 'Round whites with flowers, citrus and pear, mostly dry; light reds with red fruit; light sparkling wines.',
    },
    'fr-chinon': {
        'spec': CH_PC, 'body': 'InterLoire (Interprofession des Vins du Val de Loire)',
        'year': (1937, 'AOC recognised on 31 July 1937.', [CH_PC]),
        'history': ('Vines have grown around Chinon since Roman times. The town lies on two rivers, so wine could travel to Nantes by boat. Under the Plantagenet kings, in the Middle Ages, it was served at the royal court. The writer Rabelais came from this land. In his book “Gargantua”, he praised the “good Breton wine”: Breton is the local name of Cabernet Franc, which came up the Loire from Nantes. Growers dug cellars in the soft chalk under the slopes.',
                    [(1534, 'Rabelais praises the wine in “Gargantua”'), (1937, 'Growers found their association (24 May); AOC recognised (31 July)'), (2009, 'The vineyard has grown from 550 to 2,400 hectares')], [CH_PC, CH_H]),
        'wine': 'Chinon is always still and dry. About 90% is red, 8% rosé and 2% white.\n\nReds are dark ruby to deep garnet. They are elegant and smell of small red and black fruit. There is often clear but soft tannin. Some fuller wines gain from a few years of rest and then show light notes of smoke, cocoa or spice.\n\nRosés are fresh, with red and white fruit and sometimes citrus or pepper.\n\nWhites are fresh and fruity when young. With age they can remind you of honey, roasted almond or quince.',
        'link': 'The vineyard follows the river Vienne, and it also lies on the left banks of the Indre and the Loire. On both sides of the Vienne, vines grow on slopes and on the edge of the plateau. Where the two rivers meet, the land is flat and open.\n\nThis is the west end of Touraine. It is warmer and drier than the rest. Spring is mild, so the vines start early. Fig trees and palms grow here too.\n\nTwo kinds of soil make two kinds of wine. Chalk slopes give reds with good tannin. Sand and gravel give lighter, fruity reds.',
        'version': '15 November 2011', 'roles': [('rouges et rosés', 'red and rosé wines', [CF], [CS]), ('blancs', 'white wines', [CHEN], [])],
        'styles': {'Chinon rouge': 'Dry red wine, sold from 1 January after the harvest', 'Chinon rosé': 'Dry rosé wine', 'Chinon blanc': 'Dry white wine'},
        'rule': {'Chinon rouge': 'Mainly Cabernet Franc; Cabernet Sauvignon up to 10% of the vineyard', 'Chinon rosé': 'Mainly Cabernet Franc; Cabernet Sauvignon up to 10% of the vineyard', 'Chinon blanc': '100% Chenin'},
        'rules': {'ageing': [RULE('Red', 'Aged until at least 14 December of the harvest year; on sale from 1 January'), RULE('Yield', 'At most 67 hl per hectare for red and rosé, 69 for white')]},
        'note': 'Read from the rule book of 2011.',
        'summary': 'Elegant dry reds from Cabernet Franc, with small red and black fruit and soft tannin; fresh rosés; a little white from Chenin.',
    },
    'fr-cahors': {
        'spec': CA_PC, 'body': 'Union Interprofessionnelle du Vin de Cahors (UIVC)',
        'year': (1971, 'AOC recognised on 15 April 1971.', [CA_PC, CA_HI]),
        'history': ('The Romans brought vines to this land, called Quercy. In the 7th century, the bishop of Verdun thanked the bishop of Cahors for a gift of ten jars of wine. For centuries, boats took the wine down the river Lot to Bordeaux, and on to Holland, Germany and Russia. In the 19th century, this was one of the largest vineyards of France. Then phylloxera killed almost all of it, and in 1956 and 1957 frost struck. A few growers did not give up.',
                    [(1531, 'King Francis I takes vines from Cahors to Fontainebleau'), (1876, 'Phylloxera arrives'), (1956, 'Hard frost destroys many vines'), (1971, 'Cahors becomes an AOC (15 April)')], [CA_PC, CA_HI]),
        'wine': 'Cahors is a still red wine, mostly from Malbec. The young wine is very dark.\n\nIt smells and tastes of red or black fruit, with spices. The tannins can be strong. Some wines are fruity and easy, others have more structure: it depends on the place and on the grower.\n\nCahors ages well. Older wines smell of dried fruit and truffle, and the tannins turn soft and round.',
        'link': 'The area lies on both sides of the river Lot, which has cut a deep, winding valley into a chalky plateau, the causse. It covers 45 villages.\n\nVines grow in three places: on river terraces in the valley, on the high limestone hills, up to about 300 metres, and on the pale marl of “white Quercy” in the south.\n\nThe weather mixes Atlantic rain, cold winters and hot, sunny summers. A warm, dry wind from the south-east, the Autan, helps the grapes to ripen at the end of summer.',
        'version': '24 October 2011', 'roles': [('rouges', 'all wines', [('cot', 'Cot')], [('merlot-noir', 'Merlot'), ('tannat', 'Tannat')])],
        'styles': {'Cahors': 'Dry red wine, sold from 15 March after the harvest'},
        'rule': {'Cahors': 'At least 70% Malbec; Merlot and Tannat for the rest'},
        'rules': {'ageing': [RULE('All wines', 'Aged until at least 1 March after the harvest; on sale from 15 March'), RULE('Making', 'The berries must be taken off their stems'), RULE('Yield', 'At most 60 hl per hectare')]},
        'note': 'Read from the rule book of 2011.',
        'summary': 'Dark reds from Malbec with black fruit and spice and often strong tannin; with age, dried fruit and truffle.',
    },
}
A = {}
KNOWN_AS = {'grolleau-noir': ['Groslot', 'Grolleau Noir'], 'tannat': ['Harriague'], 'carignan-noir': ['Cariñena', 'Carignane', 'Carignano', 'Mazuelo', 'Samsó']}
REGION_NAMES = {'fr-anjou': ['Loire Anjou']}


ORIGINALS = load('pipeline/src/batch15_originals.json')  # the passages behind the plain English texts, copied from the rule books


def run(areas):
    for rid, x in areas.items():
        d = load(f'data/regions/{rid}.json')
        for k in ('wine', 'link'):
            if rid in ORIGINALS and isinstance(x[k], str):
                x[k] = (x[k], ORIGINALS[rid][k])
        if x.get('roles'):  # who plays the main part, read again; the raw French table is no longer shown
            g = d['grapes']
            role = lambda ids: [{'name': g['spec_names'].get(i, n), 'id': i} for i, n in ids]
            g['roles'] = [{'wine': w, 'wine_en': en, 'principal': role(p), 'accessory': role(a)} for w, en, p, a in x['roles']]
            g.update(roles_not_in_version=[], roles_source=x['spec'], roles_version=x['version'], note='Every variety the rule book permits, with its part in the wine shown below.')
            g.pop('proportion_rules', None)
            (ROOT / f'data/regions/{rid}.json').write_text(json.dumps(d, ensure_ascii=False, indent=1))
        # areas without a list of gaps yet
        if 'gaps' not in d:
            d['gaps'] = {'items': [], 'checked': '2026-12-22'}
            (ROOT / f'data/regions/{rid}.json').write_text(json.dumps(d, ensure_ascii=False, indent=1))
    b11.run(areas)


if __name__ == '__main__':
    run(R)
    b11.KNOWN_AS, b11.REGION_NAMES = KNOWN_AS, REGION_NAMES
    b11.names()
    print(len(R), 'regions')
