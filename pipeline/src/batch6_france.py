"""Batch 6 (France, 22 Dec 2026): region, wine-list and grape-record facts read from the wine bodies and official texts.

Same job as batch5_italy.py: the machine translations of the EU single documents for these regions are replaced by plain
English translations made for the atlas from the French original, which stays next to them.
Safe to run again: every value is set, not appended. Run after build_regions/build_wines and before build_curated.
"""
import json, re, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
ACC = '2026-12-22'
S = lambda url, title, pub, tier='official': {'url': url, 'title': title, 'publisher': pub, 'accessed': ACC, 'tier': tier}
CDC = lambda n, name: S(f'https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/{n}', f'Cahier des charges: {name}', "INAO / Ministère de l'Agriculture, via European Commission eAmbrosia")
STYLE_TAIL = ' Style names are as the specification gives them; the English labels and grape rules are our translation.'


def load(p):
    return json.loads((ROOT / p).read_text())


# ---------------------------------------------------------------- Chunk 1: Chablis, Sancerre, Alsace
BIVB = 'BIVB (Bureau Interprofessionnel des Vins de Bourgogne)'
BIVC = 'Bureau Interprofessionnel des Vins du Centre-Loire (BIVC)'
SAN = S('https://www.vins-centre-loire.com/en/les-vins-de-sancerre/', 'Sancerre wines', BIVC)
CIVA = 'Conseil Interprofessionnel des Vins d’Alsace (CIVA)'
AL_AOC = S('https://www.vinsalsace.com/en/tastes-and-colours/aoc/', 'The appellations', CIVA)
AL_HIS = S('https://www.vinsalsace.com/en/vignoble-route-des-vins/histoire-et-culture/', 'A historic land for great wines', CIVA)

R = {
    'fr-chablis': {
        'year': (1938, 'AOC recognised by the decree of 13 January 1938.', [CDC(5287, 'Chablis')]),
        'body': BIVB,
        'wine': 'Chablis is a still, dry white wine.\n\nAnalysis: natural alcohol at least 10% vol; total alcohol after enrichment at most 13% vol. Finished wines hold at most 3 g/L of fermentable sugar (glucose and fructose), or 4 g/L when total acidity is at least 55.10 milliequivalents per litre.\n\nChablis is lively and fruity, and known for its minerality. With age it gains aromatic complexity and finesse, while acidity and minerality keep it fresh.',
        'link': 'The area covers a group of hills in the Auxerrois plateau country, in the Paris Basin. The Chablisien is small and narrow: the slopes along the valley of the Serein, a tributary of the Yonne, in the middle of the Côte des Bars. It takes in 17 communes of the Yonne département, east of Auxerre.\n\nThe Côte des Bars is a ridge of Upper Jurassic rock. A cap of hard limestone, the Calcaire du Barrois, stands above a long slope of compact, watertight marl, the Marnes à Exogyra virgula, named after the small comma-shaped oysters they contain. Below the marl, a band of Calcaire à Astartes limestone makes a small step near the valley floor. Loose scree of mixed fine and coarse limestone covers most of the marl slope. The ridge rises 120–130 m above the valley, and the plateau never passes 320 m.\n\nThe landscape is very distinctive: broad, slightly hollow vine slopes under a wooded limestone rim. Many small side valleys, often dry, cut the hills and turn them in different directions; their steepest sides are wooded and vines keep to the best-exposed slopes. The chosen plots lie on the sides of the Serein valley and its side valleys, mostly on well-drained marl slopes, and in places reach the limestone above or below. Soils are always limy: thin, very stony and well drained on limestone, richer in clay on marl. The scree over the marl drains well and warms up well, and its changing thickness adds nuance.',
        'styles': {'Chablis': 'Dry white', 'Chablis premier cru': 'Dry white from listed premier cru climats (named vineyard sites)'},
        'rule': '100% Chardonnay',
        'note': 'Petit Chablis and Chablis Grand Cru are separate appellations with pages of their own.', 'more_src': [CDC(5287, 'Chablis')],
    },
    'fr-sancerre': {
        'year': (1936, 'AOC recognised by the decree of 14 November 1936 for the whites; reds and rosés followed in 1959.', [CDC(1403, 'Sancerre'), SAN]),
        'body': BIVC,
        'history': ('Gregory of Tours wrote of the wines of Sancerre in the 6th century. In the 12th century the Augustinian monks of Saint-Satur and the counts of Sancerre developed the vineyard. The wine was then famous for its Pinot Noir and travelled down the Loire; Duke Jean de Berry thought it the finest in the kingdom. In the Renaissance it was shipped from the river port of Saint-Thibault to Flanders and England. Phylloxera destroyed the vines at the end of the 19th century, and growers replanted mostly with Sauvignon Blanc. In 1931 a court limited the name to wines from Sauvignon and Pinot Noir grown in the area.',
                    [('582', 'First written evidence of the vineyard, according to the wine body'), ('1921', 'Growers form the Union Viticole Sancerroise'), ('1931', 'Court ruling of 20 July defines the grapes and communes'), ('1936', 'AOC for the white wines'), ('1959', 'AOC for the reds and rosés')], [SAN, CDC(1403, 'Sancerre')]),
        'wine': 'Sancerre: still white, red and rosé wines\n\nAnalysis: natural alcohol at least 10.5% vol; total alcohol after enrichment at most 13% vol. Fermentable sugar (glucose and fructose) is at most 4 g/L in whites and rosés and 2.5 g/L in reds. Reds hold at most 0.3 g/L of malic acid when ready for sale.\n\nThe wines are dry, round on the palate, with a fresh and well-balanced finish. They can be enjoyed young, but some vintages keep well. Whites are often pale gold, with aromas from citrus and exotic fruit to white flowers. Rosés open on delicate, fruity aromas.',
        'link': 'Sancerre lies on the south-eastern edge of the Paris Basin, on a chain of hills between 200 and 400 m high on the left bank of the Loire. Fourteen communes of the Cher département share large, curving slopes that face many directions. Vines grow between 180 and 350 m, often on steep ground: in places the slope passes 50%.\n\nNorth–south faults, an after-effect of the rise of the Alps, cross the region. The two best known, the faults of Sancerre and Thauvenay, run right through the vineyard and bring younger Cretaceous and Eocene layers up against the Jurassic rocks of the west.\n\nErosion has laid bare three main soils. Marls called terres blanches (“white earths”), of Kimmeridgian age, lie mostly on the steepest slopes and are full of tiny comma-shaped oyster shells. Limestone soils called caillottes or cris are of Oxfordian and Portlandian age. Flinty clay soils called chailloux or silex are of Cenomanian and Eocene age.\n\nThe climate is oceanic, weakened by distance from the sea. The Pays Fort hills to the west, up to 435 m, shelter the vineyard from wet winds: about 650 mm of rain falls here against more than 750 mm on those hills. The Loire evens out temperatures by drawing cold air out of the side valleys.',
        'styles': {'Sancerre blanc': 'Dry white', 'Sancerre rouge': 'Dry red, sold from 15 March after the harvest', 'Sancerre rosé': 'Dry rosé'},
        'rule': {'Sancerre blanc': '100% Sauvignon Blanc', 'Sancerre rouge': '100% Pinot Noir', 'Sancerre rosé': '100% Pinot Noir'},
        'note': 'The grape rules and the red wine’s sale date are from the cahier des charges.', 'more_src': [CDC(1403, 'Sancerre')],
    },
    'fr-alsace': {
        'year': (1962, 'AOC Alsace recognised in 1962, after an ordinance of 2 November 1945 first defined the name and its rules.', [AL_AOC, AL_HIS, CDC(3120, 'Alsace')]),
        'body': CIVA,
        'history': ('Vine growing here took off under the Romans. Around 160 villages had vines by the year 1000, and in the 16th century, the golden age, Alsace shipped wine all over Europe by the Ill and the Rhine. The Thirty Years’ War (1618–1648) ruined the villages and vineyards. Over-planting on the plain, German rule from 1870 and phylloxera followed, and by 1948 the vineyard had shrunk to 9,500 ha. Growers then returned to the hillsides and to the finer grape varieties.',
                    [('1945', 'Ordinance of 2 November defines the Alsace appellation'), ('1962', 'AOC Alsace'), ('1972', 'Bottling in the region becomes compulsory (law of 5 July)'), ('1975', 'AOC Alsace Grand Cru'), ('1976', 'AOC Crémant d’Alsace'), ('1984', 'Rules for Vendanges Tardives and Sélection de Grains Nobles'), ('2011', 'Each of the 51 Grands Crus becomes its own AOC; commune and named-site wines defined')], [AL_HIS, AL_AOC, CDC(3120, 'Alsace'), S('https://www.vinsalsace.com/en/terroirs/terroir-genius/', 'Terroir genius', CIVA)]),
        'wine': 'Alsace or Vin d’Alsace: still white, rosé and red wines\n\nNatural alcohol, minimum: 9.5% vol for whites, 10% for rosés, 11% for reds. Total alcohol after enrichment, maximum: 15% vol for whites, 13% for rosés, 14.5% for reds.\n\nWines labelled Riesling must be dry: at most 6 g/L of fermentable sugar if the wine was enriched, otherwise at most 9 g/L, or 12 g/L when total acidity (as tartaric acid) is above 6 g/L. This rule does not apply to Riesling sold as Vendanges Tardives or Sélection de Grains Nobles, or with the name of a sub-region, commune or named site.',
        'link': 'One of the most northerly vineyards of France and Europe, Alsace lies in the Rhine valley, mainly on the eastern foot of the Vosges, in 119 communes of the Bas-Rhin and Haut-Rhin. It is 120 km long and often less than 1 km wide, from an outlying pocket near Cleebourg in the north, then from Marlenheim, level with Strasbourg, down to Thann, level with Mulhouse.\n\nThe vines grow on a row of foothills cut by deep valleys, mostly between 200 and 400 m, facing many directions.\n\nThe climate is semi-continental, with cold winters (January average 1.9 °C) and hot, dry summers (July average above 20 °C). Grapes ripen through warm days and cool nights. The Vosges shield the vineyard from ocean weather, and a foehn effect strengthens this in autumn: Colmar has 1,800 hours of sun a year, and the vineyard gets 500–650 mm of rain against about 2,000 mm on the summits.\n\nThe geology is complex. The sinking of the Rhine rift broke the land into a mosaic of small blocks separated by faults, so soils change over short distances.',
        'styles': {"Alsace / Vin d'Alsace blanc": 'White; often labelled with one grape variety, and then made only from it', "Alsace / Vin d'Alsace rosé": 'Rosé', "Alsace / Vin d'Alsace rouge": 'Red', 'Edelzwicker': 'White blend of varieties', 'Clairet / Schillerwein': 'Light, fresh red or rosé', 'Vendanges tardives': 'Late harvest: from over-ripe, hand-picked grapes, aged at least 18 months', 'Sélection de grains nobles': 'Noble-rot selection: sweet, from hand-picked grapes, aged at least 18 months'},
        'rule': {"Alsace / Vin d'Alsace blanc": 'One or more of Auxerrois, Chasselas, Gewürztraminer, Muscat, Pinot Blanc, Pinot Gris, Pinot Noir, Riesling and Sylvaner; Savagnin Rose only in Klevener de Heiligenstein', "Alsace / Vin d'Alsace rosé": '100% Pinot Noir', "Alsace / Vin d'Alsace rouge": '100% Pinot Noir', 'Edelzwicker': 'One or more of the grapes allowed for white Alsace', 'Clairet / Schillerwein': '100% Pinot Noir', 'Vendanges tardives': 'Gewürztraminer, Muscat, Pinot Gris or Riesling; the variety must be named', 'Sélection de grains nobles': 'Gewürztraminer, Muscat, Pinot Gris or Riesling; the variety must be named'},
        'note': 'Commune and named-site wines are not listed as styles. The 51 Alsace Grands Crus and Crémant d’Alsace are separate appellations.', 'more_src': [CDC(3120, 'Alsace')],
    },
}

VIVC_NONE = lambda n, name: f'Not available: VIVC (passport {n}) records no DNA-confirmed parent varieties for {name}, only that it has a parent–offspring link to another variety.'
GRAPES = {
    'viognier': VIVC_NONE(13106, 'Viognier'),
    'semillon': VIVC_NONE(11480, 'Sémillon'),
}

if __name__ == '__main__':
    for rid, x in R.items():
        p = f'data/regions/{rid}.json'
        d = load(p)
        y, note, src = x['year']
        d['classification']['year_created'] = {'value': y, 'unit': 'year', 'sources': src, 'note': note}
        d['classification']['governing_body'] = x['body']
        if 'history' in x:
            text, dates, src = x['history']
            d['history'] = {'text': text, 'key_dates': [{'year': int(a), 'event': b} for a, b in dates], 'sources': src}
        for k in ('wine', 'link'):
            t = d['official_texts'][k]
            t['text'], t['translated_by'] = x[k], 'editorial'
            for s in t['sources']:
                if s.get('note'):
                    s['note'] = re.sub(r'Machine translation \(Argos Translate, offline\) of the official French text;', 'Translated for this atlas from the official French text;', s['note'])
        if d.get('gaps'):
            d['gaps']['items'] = [g for g in d['gaps']['items'] if g['what'] != 'Year the name was first recognised']
            d['gaps']['checked'] = ACC
        for f in x.get('fix', []):
            f(d)
        (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1))
        p = f'data/wines/{rid}.json'
        w = load(p)
        for s in w['styles']['list']:
            s['name_en'] = x['styles'][s['name']]
            s['grapes_rule'] = x['rule'][s['name']] if isinstance(x['rule'], dict) else x['rule']
            if x.get('drop_grapes'):
                s['grapes'] = []  # the rule line now gives the shares
        assert len(x['styles']) == len(w['styles']['list']), rid
        w['styles']['note'] = x['note'] + STYLE_TAIL
        w['styles']['sources'] = [s for s in w['styles']['sources'] if s['title'].startswith('Single document')] + x.get('more_src', [])
        (ROOT / p).write_text(json.dumps(w, ensure_ascii=False, separators=(',', ':')))
    for gid, note in GRAPES.items():
        p = f'data/grapes/{gid}.json'
        d = load(p)
        d['origin']['pedigree_note'] = note
        (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1))
    print(len(R), 'regions,', len(GRAPES), 'grapes')
