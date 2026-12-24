"""Tier 4-2 (23 Dec 2026): nine wine areas of northern Italy, from Dogliani to Custoza.

Run after t4_france.py and before build_curated.py. Safe to run again: every value is set, not appended.
The wine and land texts stay as they are: clear English from pipeline/text/clean (see clean_english.py).
The official documents are the Italian single documents in the EU register (2014); each names the decrees that made the DOC and DOCG.
"""
if __name__ == '__main__':  # before the imports: these need packages the check may not have
    from published import base_step
    base_step(__file__)
import batch11_spain_italy as b11
import batch15_france_italy as b15
import t3_france as f3
import t3_italy  # adds Italian to the languages
import t4_france as t4
from batch9_usa import S, RULE, load

EAMB, WK, DC = b15.EAMB, f3.WK, t4.DC
SHOP = lambda url, name, who: S(url, name, f'{who} (wine shop)', 'secondary')
PAID = ' (paid for by the growers)'
TI = lambda path, name: S(f'https://theitaliantaste.com/wines-of-italy/schede/piemonte/{path}-eng.php', f'{name}: wine sheet', 'The Italian Taste', 'secondary')
VINO = lambda path, name: SHOP(f'https://www.vino.com/en/dettaglio/{path}', name, 'Vino.com')

DO_SD, DO_WK = EAMB(29196, 'Dogliani'), WK('Dogliani', 'Dogliani')
DO_LN = S('https://langhe.net/en/wines/dogliani-docg/', 'Dogliani DOCG', 'Langhe.net (regional guide)', 'secondary')
DO_LM = S('https://www.visitlmr.it/en/vini/dogliani-docg', 'Dogliani DOCG', 'Visit Langhe Monferrato Roero (tourist board)', 'reliable')
GH_SD, GH_TI = EAMB(29259, 'Ghemme'), TI('ghemme', 'Ghemme')
GA_SD, GA_TI = EAMB(29219, 'Gattinara'), TI('gattinara', 'Gattinara')
GA_DC = DC('wine-news/opinion/news-blogs-anson/anson-on-thursday-the-hills-of-northern-piedmont-857', 'The hills of northern Piedmont')
OP_SD, OP_WK = EAMB(26788, 'Oltrepò Pavese'), WK('Oltrep%C3%B2_Pavese', 'Oltrepò Pavese')
OP_CC = S('https://www.pv.camcom.gov.it/files/ProdottiTipici/BUONO_A_SAPERSI_vini.pdf', 'Good to know: the wines (in Italian)', 'Pavia Chamber of Commerce')
OP_DC = DC('magazine/oltrepo-pavese-a-wine-lovers-guide-541064', 'Oltrepò Pavese: a wine lover’s guide')
CO_SD, CO_WK = EAMB(28455, 'Collio Goriziano o Collio'), WK('Collio_Goriziano', 'Collio Goriziano')
CO_DC = DC('wine/friuli-venezia-giulia/what-if-friulanos-true-vocation-was-not-as-a-monovariety-at-all-but-as-a-component-in-a-blend-of-local-grapes', 'Friulano as part of a blend of local grapes')
CO_QN = S('https://www.quotidiano.net/itinerari/vini/collio-la-culla-dei-grandi-bianchi-alla-sfida-della-modernita-himuzhda', 'Collio, cradle of great whites (in Italian, 14 February 2023)', 'Quotidiano Nazionale', 'reliable')
CO_VF = VINO('collio-doc-friulano-livon-2025.html?st=it', 'Collio Friulano 2025, Livon')
CO_VB = VINO('collio-doc-bianco-solarco-livon-2023.html?vpro=1', 'Collio Bianco Solarco 2023, Livon')
CO_VM = VINO('collio-doc-merlot-villa-russiz-2020.html', 'Collio Merlot 2020, Villa Russiz')
AA_SD, AA_WK = EAMB(21873, 'Alto Adige'), WK('South_Tyrol', 'South Tyrol')
AA_BR = S('https://www.bolzano-bozen.it/images/pdf/alto-adige-wines-leaf-through.pdf', 'Alto Adige wines (brochure, 2018)', 'Alto Adige Wine / IDM Südtirol')
AA_DC = DC('wine/alto-adige-for-winelovers-482909', 'Alto Adige for wine lovers')
TR_SD = EAMB(22715, 'Trentino')
TR_DC = DC('wine/wine-regions/trentino-emerges-a-whole-new-world-to-discover-in-the-dolomites', 'Trentino emerges')
TR_VT = S('https://www.visittrentino.info/en/articles/food-and-wine/wine-tourism-marzemino-vallagarina', 'On the trail of Marzemino', 'Visit Trentino (tourist board)', 'reliable')
TR_CA = t4.PR('https://www.cavit.it/wp-content/uploads/2023/02/bottega-vinai-marzemino.pdf', 'Bottega Vinai Marzemino (technical sheet)', 'Cavit')
TR_SM = t4.PR('https://www.santamargherita.com/en/wines/wine/66', 'Müller Thurgau Trentino', 'Santa Margherita')
BA_SD, BA_WK = EAMB(22108, 'Bardolino'), WK('Bardolino_DOC', 'Bardolino DOC')
BA_DT = DC('sponsored/tales-from-lake-garda-the-reds-and-roses-of-bardolino-565283', 'The reds and rosés of Bardolino' + PAID)
BA_DB = DC('sponsored/beyond-the-shores-of-lake-garda-discovering-the-many-expressions-of-bardolino-region-536692', 'The many expressions of Bardolino' + PAID)
BA_SG = S('https://www.scattidigusto.it/2020/02/03/vini-del-garda-5-lezioni-per-conoscere-chiaretto-e-bardolino', 'Five lessons on Chiaretto and Bardolino (in Italian)', 'Scatti di Gusto', 'secondary')
CU_SD, CU_WK = EAMB(22779, 'Custoza'), WK('Custoza', 'Custoza')
CU_DG = DC('sponsored/custoza-wines/custoza-grape-varieties-384974', 'Custoza grape varieties' + PAID)
CU_DA = DC('sponsored/custoza-wines/do-custoza-wines-age-well-388370', 'Do Custoza wines age well?' + PAID)
CU_DF = DC('sponsored/custoza-wines/custoza-food-and-travel-388380', 'Custoza: food and travel' + PAID)
CU_DB = S('https://www.thedrinksbusiness.com/2022/04/spotlight-consorzio-custoza/', 'Spotlight: Consorzio Custoza', 'The Drinks Business', 'reliable')
CU_UR = SHOP('https://www.uritalianwines.com/custoza-doc-P5927.htm', 'Custoza, Monte del Frà', 'Uritalianwines')
CU_CM = SHOP('https://callmewine.com/en/custoza-zenato-2024-P58488.htm', 'Custoza 2024, Zenato', 'Callmewine')

READ = 'Read from the single document of 2014.'
LATER = ' The EU published a newer version{}, which this atlas has not read, so later changes may not be shown.'
doc = lambda y, d, sd, more='': (y, f'DOC recognised by the decree of {d}, named in the EU file.{more}', [sd])
OP, CG, AA, TT, BD, BC = 'Oltrepò Pavese ', 'Collio Goriziano o Collio ', 'Alto Adige ', 'Trentino ', 'Bardolino', 'Bianco di Custoza'
at85 = lambda pre, names: {pre + n: f'At least 85% {g}' for n, g in names.items()}
CU_RULE = 'At least 70% from Garganega, Trebbiano Toscano, Bianca Fernanda (Cortese) and Friulano together, none of them above 45%'
BA_RULE = '35 to 95% Corvina, of which up to 20% may be Corvinone, with 5 to 40% Rondinella. Other red grapes at most 20%'

R = {
    'it-dogliani': {
        'spec': DO_SD, 'body': None,
        'year': doc(1974, '26 June 1974', DO_SD, ' DOCG followed by the decree of 6 July 2005.'),
        'history': ('In 1593 the town of Dogliani forbade anyone to pick grapes before Saint Matthew’s day, 21 September, so that they would be ripe. Dolcetto di Dogliani became a DOC in 1974, and the Superiore a DOCG in 2005. In 2011 three names, Dolcetto di Dogliani, Dolcetto delle Langhe Monregalesi and Dolcetto di Dogliani Superiore, were joined under one: Dogliani.',
                    [(1593, 'The town sets the earliest day for the harvest'), (1974, 'Dolcetto di Dogliani becomes a DOC (26 June)'), (2005, 'The Superiore becomes a DOCG (6 July)'), (2011, 'Three names become one: Dogliani')], [DO_SD, DO_LN]),
        'styles': {'Dogliani': 'Dry red wine', 'Dogliani Superiore': 'Fuller dry red wine, aged for at least a year'}, 'rule': dict.fromkeys(['Dogliani', 'Dogliani Superiore'], 'Only Dolcetto'),
        'rules': {'ageing': [RULE('Superiore', 'At least 12 months from 15 October, and sold from 1 November of the year after the harvest'), RULE('Alcohol', 'At least 12%, or 13% for Superiore'), RULE('Yield', 'At most 8,000 kg of grapes per hectare, and 7,000 for Superiore')]},
        'grapes_note': 'Dogliani is made only from Dolcetto.', 'principal': ['dolcetto'], 'note': READ, 'summary': None,
        'somm_notes': 'A single vineyard, “vigna”, may stand on the label if the vines are at least 7 years old. The name of the grape need not: Dogliani is the name of the wine and of the town.',
    },
    'it-ghemme': {
        'spec': GH_SD, 'body': None,
        'year': doc(1969, '18 September 1969', GH_SD, ' DOCG followed by the decree of 29 May 1997.'),
        'history': ('Finds in the ground show that people have lived at Ghemme since the Neolithic, the late Stone Age. The glaciers of Monte Rosa built the long ridge where the vines stand. Ghemme became a DOC in 1969 and a DOCG in 1997.',
                    [(1969, 'Ghemme becomes a DOC (18 September)'), (1997, 'Ghemme becomes a DOCG (29 May)')], [GH_SD]),
        'styles': {'Ghemme': 'Dry red wine, aged for almost three years', 'Ghemme riserva': 'Dry red wine, aged for almost four years'},
        'rule': dict.fromkeys(['Ghemme', 'Ghemme riserva'], 'At least 85% Nebbiolo (Spanna). Vespolina and Uva Rara together at most 15%'),
        'rules': {'ageing': [RULE('Ghemme', '34 months, 18 of them in wood, and sold from 1 September of the third year after the harvest'), RULE('Riserva', '46 months, 24 of them in wood, and sold from 1 September of the fourth year'), RULE('Yield', 'At most 56 hl per hectare')]},
        'grapes_note': 'At least 85% Nebbiolo, called Spanna here. Vespolina and Uva Rara, called Bonarda Novarese here, may make up the other 15%.', 'principal': ['nebbiolo'],
        'note': READ + LATER.format(' on 26 February 2026'), 'summary': None,
        'somm_notes': 'The ageing time counts from 1 November of the harvest year. A single vineyard, “vigna”, may stand on the label if the vines are at least 7 years old.',
    },
    'it-gattinara': {
        'spec': GA_SD, 'body': None,
        'year': doc(1967, '9 July 1967', GA_SD, ' DOCG followed; the EU file dates that decree to 20 October 1991.'),
        'history': ('Gattinara has been written about since antiquity, says the EU document. Before the vine louse phylloxera, up to 40,000 hectares of vines covered these hills and their neighbours. Today Gattinara has only about 100. Decanter says it was the first place in Piedmont to age Nebbiolo in large oak casks. It became a DOC in 1967 and a DOCG in the early 1990s.',
                    [(1967, 'Gattinara becomes a DOC (9 July)'), (1991, 'Gattinara becomes a DOCG (20 October, date in the EU file)')], [GA_SD, GA_DC]),
        'styles': {'Gattinara': 'Dry red wine, aged for almost three years', 'Gattinara Riserva': 'Dry red wine, aged for almost four years'},
        'rule': dict.fromkeys(['Gattinara', 'Gattinara Riserva'], 'At least 90% Nebbiolo (Spanna). Vespolina at most 4%, and with Uva Rara at most 10%'),
        'rules': {'ageing': [RULE('Gattinara', '35 months, 24 of them in wood, and sold from 1 October of the third year after the harvest'), RULE('Riserva', '47 months, 36 of them in wood, and sold from 1 October of the fourth year'), RULE('Alcohol', 'At least 12.5%, or 13% for Riserva'), RULE('Yield', 'At most 56 hl per hectare')]},
        'grapes_note': 'At least 90% Nebbiolo, called Spanna here. Vespolina may reach 4%. Together with Uva Rara, called Bonarda di Gattinara here, it may reach 10%.', 'principal': ['nebbiolo'],
        'note': READ, 'summary': None,
        'somm_notes': 'The ageing time counts from 1 November of the harvest year. A single vineyard, “vigna”, may stand on the label if the vines are at least 7 years old.',
    },
    'it-oltrepo-pavese': {
        'spec': OP_SD, 'body': None,
        'year': doc(1970, '6 August 1970', OP_SD),
        'history': ('Barbera came to these hills from Piedmont in the early 1800s, and was long the most planted vine. The count of Rocca de’ Giorgi, Vistarino, planted the first Pinot Nero in the middle of the same century. Pinot Nero is now the leading grape, with about 3,000 hectares. The DOC came in 1970. The bottle-fermented sparkling wine has since got a name of its own.',
                    [(1970, 'Oltrepò Pavese becomes a DOC (6 August)')], [OP_SD, OP_CC, OP_DC]),
        'styles': {OP + 'Rosso': 'Dry red blend', OP + 'Rosso Riserva': 'Dry red blend, aged for two years', OP + 'Barbera': 'Dry red wine, still or lightly sparkling', OP + 'Barbera Riserva': 'Dry red wine, aged for two years', OP + 'Cabernet Sauvignon': 'Dry red wine',
                   OP + 'Rosato': 'Rosé wine, still or lightly sparkling', OP + 'Pinot nero vinificato in rosa': 'Rosé wine from Pinot Nero, still, lightly sparkling or sparkling', OP + 'Bianco': 'White wine', OP + 'Chardonnay': 'White wine, still, lightly sparkling or sparkling', OP + 'Cortese': 'White wine, still, lightly sparkling or sparkling',
                   OP + 'Malvasia': 'Scented white wine, still, lightly sparkling or sparkling', OP + 'Moscato': 'Sweet scented white wine, still, lightly sparkling or sparkling', OP + 'Riesling': 'White wine, still, lightly sparkling or sparkling', OP + 'Moscato passito': 'Sweet white wine from dried grapes', OP + 'Moscato liquoroso': 'Fortified white wine, sweet or dry'},
        'rule': {**dict.fromkeys([OP + 'Rosso', OP + 'Rosso Riserva'], '25 to 65% Barbera and 25 to 65% Croatina, with up to 45% Uva Rara, Ughetta (Vespolina) and Pinot Nero together'), OP + 'Bianco': 'At least 60% Riesling, Riesling Italico or both'},
        'rules': {'ageing': [RULE('Riserva (Rosso, Barbera, Riesling)', 'At least 24 months, counted from 1 November of the harvest year'), RULE('Alcohol', 'At least 11.5% for Rosso, and 12.5% for its Riserva')]},
        'grapes_note': 'Rosso blends Barbera and Croatina, with some Uva Rara, Vespolina and Pinot Nero. Most other wines carry the name of their grape.', 'principal': ['barbera-nera', 'croatina', 'pinot-noir'],
        'note': READ, 'summary': None,
        'somm_notes': 'Bottle-fermented sparkling wine, Bonarda, Pinot Grigio, red Pinot Nero, Buttafuoco and Sangue di Giuda from the same hills have protected names of their own.',
    },
    'it-collio-goriziano': {
        'spec': CO_SD, 'body': None,
        'year': doc(1968, '24 May 1968', CO_SD),
        'history': ('Vines have grown here since Roman times. Under the Habsburgs, white wine became the speciality of these hills. The growers formed their consortium in 1964, and the DOC came in 1968. Its star was Collio Bianco, a blend of Friulano, Ribolla Gialla and Malvasia Istriana. In the 1990s the rules were opened to more grapes. Since 2007 the EU no longer lets the grape Friulano be called Tocai.',
                    [(1964, 'The growers form a consortium'), (1968, 'Collio becomes a DOC (24 May)'), (2007, 'Tocai becomes Friulano')], [CO_SD, CO_DC, CO_QN]),
        'styles': {CG + 'tipologia bianco': 'Dry white blend', CG + 'tipologia rosso': 'Dry red blend', CG + 'Friulano': 'Dry white wine', CG + 'Ribolla o Ribolla gialla': 'Dry white wine', CG + 'Picolit': 'Medium-sweet to sweet white wine', CG + 'Malvasia': 'Dry white wine', CG + 'Pinot grigio': 'Dry white wine', CG + 'Sauvignon': 'Dry white wine',
                   CG + 'Chardonnay': 'Dry white wine', CG + 'Pinot bianco': 'Dry white wine', CG + 'Traminer aromatico': 'Scented white wine', CG + 'Merlot': 'Dry red wine', CG + 'Cabernet franc': 'Dry red wine', CG + 'Cabernet sauvignon': 'Dry red wine', CG + 'Pinot nero': 'Dry red wine'},
        'rule': {CG + 'tipologia bianco': 'Any of the listed white grapes; Müller-Thurgau and Traminer at most 15% together', CG + 'tipologia rosso': 'Any of the listed red grapes',
                 **at85(CG, {'Friulano': 'Friulano', 'Ribolla o Ribolla gialla': 'Ribolla Gialla', 'Picolit': 'Picolit', 'Malvasia': 'Malvasia Istriana', 'Pinot grigio': 'Pinot Grigio', 'Sauvignon': 'Sauvignon Blanc', 'Chardonnay': 'Chardonnay', 'Pinot bianco': 'Pinot Bianco', 'Traminer aromatico': 'Gewürztraminer', 'Merlot': 'Merlot', 'Cabernet franc': 'Cabernet Franc', 'Cabernet sauvignon': 'Cabernet Sauvignon', 'Pinot nero': 'Pinot Nero'})},
        'rules': {'ageing': [RULE('Alcohol', 'At least 11.5% for most wines')], 'note': 'At least 4,000 vines per hectare.'},
        'grapes_note': 'The first Collio Bianco was a blend of Friulano, Ribolla Gialla and Malvasia Istriana. Today any listed white grape may go into the blend, and most grapes can give their own name to a wine.', 'principal': ['friulano', 'ribolla-gialla', 'malvasia-istriana'],
        'note': READ, 'summary': None,
        'somm_notes': 'Collio and Collio Goriziano are the same name. The same hills go on across the border in Slovenia, as Goriška Brda. A Riserva exists, but the text read here does not say how long it is aged.',
    },
    'it-alto-adige': {
        'spec': AA_SD, 'body': None,
        'year': doc(1975, '14 April 1975', AA_SD),
        'history': ('The Romans came in 15 BC, and monasteries grew vines here from the 8th century. The abbey of Novacella has been active since 1142, and a vine planted in 1601 still gives grapes. Around 1850, grapes from Burgundy arrived. The first co-operative cellar opened in Andriano in 1893. In 1910 there were about 10,000 hectares of vines, almost twice as many as today. The land passed from Austria to Italy after the First World War. The DOC came in 1975.',
                    [(1142, 'The abbey of Novacella begins'), (1850, 'Grapes from Burgundy arrive (about 1850)'), (1893, 'First co-operative cellar, in Andriano'), (1975, 'Alto Adige becomes a DOC (14 April)')], [AA_SD, AA_BR, AA_DC, AA_WK]),
        'styles': {AA + '(colore bianco)': 'Dry white wine', AA + '(colore rosso)': 'Dry red wine', AA + '(colore rosato)': 'Dry rosé wine', AA + 'vendemmia tardiva': 'Sweet wine from late-picked grapes', AA + 'Bianco passito / Alto Adige passito': 'Sweet wine from dried grapes', AA + 'Moscato rosa passito': 'Sweet scented wine from dried Moscato Rosa',
                   AA + 'Spumante': 'White sparkling wine, fermented in the bottle', AA + 'Spumante rosé': 'Rosé sparkling wine, fermented in the bottle', AA + 'Pinot Nero': 'Pinot Nero, also as sparkling wine', AA + 'Lagrein': 'Dry wine from Lagrein, red or rosé', AA + 'Schiava': 'Light dry red wine', AA + 'Pinot bianco': 'Dry white wine, also sparkling',
                   AA + 'Chardonnay': 'Dry white wine, also sparkling', AA + 'Pinot grigio': 'Dry white wine', AA + 'Traminer aromatico': 'Scented white wine'},
        'rule': at85(AA, {'Pinot Nero': 'Pinot Nero', 'Lagrein': 'Lagrein', 'Schiava': 'Schiava', 'Pinot bianco': 'Pinot Bianco', 'Chardonnay': 'Chardonnay', 'Pinot grigio': 'Pinot Grigio', 'Traminer aromatico': 'Gewürztraminer'}),
        'rules': {'ageing': [RULE('Riserva', 'At least 24 months, counted from 1 October of the harvest year'), RULE('Sparkling', 'At least 15 months in the bottle, or 36 for Riserva'), RULE('Passito', 'Sold from 1 June of the year after the harvest')]},
        'grapes_note': 'The rules allow some twenty grapes. The three shown first, Schiava, Lagrein and Gewürztraminer, are the ones the growers call native. A wine named after a grape holds at least 85% of it. Schiava stands for a small family of grapes.', 'principal': ['schiava-grossa', 'lagrein', 'gewuerztraminer'],
        'note': READ + LATER.format(' on 17 March 2025'), 'summary': None,
        'somm_notes': 'Labels may be in Italian or German: Alto Adige is Südtirol, Schiava is Vernatsch, Pinot Bianco is Weissburgunder.',
    },
    'it-trentino': {
        'spec': TR_SD, 'body': None,
        'year': doc(1971, '4 August 1971', TR_SD),
        'history': ('Finds in the ground show that vines have been grown here for thousands of years. Marzemino, the red grape of the Vallagarina, the lower Adige valley, has been known in north-eastern Italy since the 15th century, and Mozart’s opera Don Giovanni names it. In the early 1960s Italy’s first blend in the style of Bordeaux was bottled here, says Decanter. The DOC came in 1971. Today co-operatives make about 85% of the wine.',
                    [(1971, 'Trentino becomes a DOC (4 August)')], [TR_SD, TR_DC, TR_VT]),
        'styles': {TT + 'bianco': 'Dry white blend', TT + 'rosso': 'Dry red blend in the style of Bordeaux', TT + 'kretzer o rosato': 'Dry rosé wine', TT + 'Chardonnay': 'Dry white wine', TT + 'Pinot grigio': 'Dry white wine', TT + 'Nosiola': 'Dry white wine from a local grape', TT + 'Müller Thurgau': 'Dry scented white wine', TT + 'Marzemino': 'Dry red wine from a local grape',
                   TT + 'Lagrein (Dunkel)': 'Dry red wine', TT + 'Moscato rosa (o delle rose)': 'Sweet scented wine', TT + 'Moscato giallo liquoroso': 'Fortified scented white wine', TT + 'Vino Santo': 'Sweet white wine from dried Nosiola', TT + 'Superiore bianco': 'Dry white wine under stricter rules', TT + 'Superiore rosso': 'Dry red wine under stricter rules', TT + 'Superiore vendemmia tardiva (bianco)': 'Sweet white wine from late-picked grapes'},
        'rule': {TT + 'bianco': 'At least 80% Chardonnay, Pinot Bianco or both, with at most 20% Sauvignon, Müller Thurgau and Manzoni Bianco', TT + 'rosso': 'Cabernet Franc, Cabernet Sauvignon or Carmenère, with Merlot', TT + 'kretzer o rosato': 'At least two of Enantio, Schiava, Teroldego and Lagrein, none above 70%', TT + 'Vino Santo': 'At least 85% Nosiola',
                 **at85(TT, {'Chardonnay': 'Chardonnay', 'Pinot grigio': 'Pinot Grigio', 'Nosiola': 'Nosiola', 'Müller Thurgau': 'Müller Thurgau', 'Marzemino': 'Marzemino', 'Lagrein (Dunkel)': 'Lagrein', 'Moscato rosa (o delle rose)': 'Moscato Rosa', 'Moscato giallo liquoroso': 'Moscato Giallo'})},
        'rules': {'ageing': [RULE('Riserva', 'At least 12 months for white and 24 for red, counted from 1 November of the harvest year'), RULE('Rosso', 'Sold from 1 March of the year after the harvest'), RULE('Vino Santo', 'Sold from 1 November of the third year after the harvest')]},
        'grapes_note': 'The rules allow more than twenty grapes. Pinot Grigio and Chardonnay fill over half of the vineyards of the province, and Marzemino is its best-known local red under this name. A wine named after a grape holds at least 85% of it.', 'principal': ['pinot-gris', 'chardonnay-blanc', 'marzemino'],
        'note': READ, 'summary': None,
        'somm_notes': 'Bottle-fermented sparkling wine is sold as Trento, and Teroldego Rotaliano has a protected name of its own.',
    },
    'it-bardolino': {
        'spec': BA_SD, 'body': None,
        'year': doc(1968, '28 May 1968', BA_SD),
        'history': ('Vines have grown on this shore of Lake Garda since Roman times. Bardolino became a DOC in 1968. The stronger Bardolino Superiore got a name of its own, a DOCG, in 2001. In 2018 the growers marked out three smaller areas: Montebaldo, La Rocca and Sommacampagna. The rosé, Chiaretto di Bardolino, has been a separate name since 2021.',
                    [(1968, 'Bardolino becomes a DOC (28 May)'), (2001, 'Bardolino Superiore becomes a DOCG'), (2018, 'Three smaller areas are marked out'), (2021, 'Chiaretto becomes a separate name')], [BA_SD, BA_WK, BA_DB]),
        'styles': {BD: 'Light dry red wine', BD + ' Classico': 'Light dry red wine from the oldest part of the area', BD + ' Novello': 'Very young, fruity red wine, sold soon after the harvest', BD + ' Classico Novello': 'Very young, fruity red wine from the oldest part', BD + ' Chiaretto': 'Pale dry rosé wine', BD + ' Chiaretto Classico': 'Pale dry rosé wine from the oldest part', BD + ' Chiaretto Spumante': 'Rosé sparkling wine'},
        'rule': dict.fromkeys([BD + x for x in ('', ' Classico', ' Novello', ' Classico Novello', ' Chiaretto', ' Chiaretto Classico', ' Chiaretto Spumante')], BA_RULE),
        'rules': {'ageing': [RULE('Alcohol', 'At least 10.5%'), RULE('Yield', 'At most 91 hl per hectare')]},
        'grapes_note': 'Corvina leads, with 35 to 95%. Corvinone may replace up to 20% of it. Rondinella makes up 5 to 40%, and other red grapes, such as Molinara, at most 20%.', 'principal': ['corvina-veronese', 'rondinella', 'corvinone-veronese'],
        'note': READ + LATER.format(' on 19 July 2021'), 'summary': None,
        'somm_notes': 'Classico comes from six villages: Bardolino, Garda, Lazise, Affi, Costermano and Cavaion Veronese.',
    },
    'it-custoza': {
        'spec': CU_SD, 'body': None,
        'year': doc(1971, '8 February 1971', CU_SD),
        'history': ('The Romans already grew vines in these hills. Garganega is named here in 1495. Two battles for a free Italy were fought at Custoza, in 1848 and 1866. A study of 1939 marked out the wine area, the DOC came in 1971, and the growers formed their consortium in 1972. The wine was long sold as Bianco di Custoza, and both names are still allowed.',
                    [(1495, 'Garganega is named here'), (1848, 'First battle of Custoza'), (1866, 'Second battle of Custoza'), (1971, 'Custoza becomes a DOC (8 February)'), (1972, 'The growers form a consortium')], [CU_SD, CU_DB]),
        'styles': {BC: 'Dry white blend', BC + ' Superiore': 'Fuller dry white blend, aged for at least five months', BC + ' Spumante': 'White sparkling wine', BC + ' Passito': 'Medium-sweet to sweet white wine from dried grapes'},
        'rule': dict.fromkeys([BC, BC + ' Superiore', BC + ' Spumante', BC + ' Passito'], CU_RULE),
        'rules': {'ageing': [RULE('Superiore', 'At least 5 months, counted from 1 November of the harvest year'), RULE('Riserva', 'At least 12 months, counted the same way'), RULE('Passito', 'Sold from 1 September after the harvest'), RULE('Yield', 'At most 97.5 hl per hectare, and 78 for Superiore')]},
        'grapes_note': 'At least 70% comes from four grapes: Garganega, Trebbiano Toscano, Bianca Fernanda, which is Cortese, and Friulano, called Trebbianello here. None of them may pass 45%. Others, such as Malvasia, Riesling, Pinot Bianco, Chardonnay and Manzoni Bianco, may add up to 30%.', 'principal': ['garganega', 'trebbiano-toscano', 'cortese'],
        'note': READ + LATER.format(' in 2019, and a change in December 2022'), 'summary': None,
        'somm_notes': 'Because no grape may pass 45% of the first group, Custoza is always a blend.',
    },
}

NAMES = {'it-dogliani': ['dolcetto di dogliani', 'dogliani superiore'], 'it-ghemme': ['ghemme riserva'], 'it-gattinara': ['gattinara riserva'], 'it-oltrepo-pavese': ['oltrepo pavese rosso', 'oltrepo'],
         'it-collio-goriziano': ['collio', 'collio bianco', 'collio friulano'], 'it-alto-adige': ['sudtirol', 'suedtirol', 'south tyrol', 'alto adige sudtirol'], 'it-trentino': ['trentino marzemino', 'trentino nosiola'],
         'it-bardolino': ['bardolino classico', 'chiaretto di bardolino', 'chiaretto'], 'it-custoza': ['bianco di custoza', 'custoza superiore']}


if __name__ == '__main__':
    t4.R, t4.NAMES = R, NAMES
    t4.keep()
    shares = {rid: load(f'data/regions/{rid}.json')['grapes'].get('proportion_rules') for rid in R}
    b15.run(R)
    for rid, x in shares.items():
        if x:
            f3.edit(rid, lambda d: d['grapes'].update(proportion_rules=x))
    t4.names()
    print(len(R), 'regions')
