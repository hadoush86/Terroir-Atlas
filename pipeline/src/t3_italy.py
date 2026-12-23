"""Tier 3-2 (23 Dec 2026): nine wine areas of Italy, from Piedmont to Sardinia.

Run after t3_france.py and before build_curated.py. Safe to run again: every value is set, not appended.
The official documents are the Italian single documents in the EU register (2014 to 2019). The shares, the ageing times and the
tasting words in the service notes were already read from the full Italian rule books.
"""
import batch8_portugal_greece as b8
import batch11_spain_italy as b11
import batch15_france_italy as b15
import t3_france as f3
from batch9_usa import S, RULE

b8.LANG.update({'it': 'Italian'})
EAMB, WK = b15.EAMB, f3.WK
DOCG = lambda slug, name: b15.IWC(f'denomination/{slug}/', name)
DC = lambda path, name: S(f'https://www.decanter.com/{path}', name, 'Decanter', 'reliable')
SUP = lambda path, name: S(f'https://www.superiore.de/en/{path}', name, 'Superiore.de (wine shop)', 'secondary')
GUARD = 'The EU document gives only the date of the EU listing.'

# north and centre
RO_SD, RO_IW, RO_WK = EAMB(29438, 'Roero'), DOCG('roero-docg', 'Roero DOCG'), WK('Roero', 'Roero')
RO_DC = DC('wine/piedmont/roero-a-renewed-source-of-great-value-nebbiolo/', 'Roero: a renewed source of great value Nebbiolo')
RO_LN = S('https://www.langhe.net/en/vino/docg-roero/', 'Roero DOCG', 'Langhe.net (regional guide)', 'secondary')
RO_LA = S('https://langhe.net/en/wines/docg-roero-arneis/', 'Roero Arneis DOCG', 'Langhe.net (regional guide)', 'secondary')
RO_VM = S('https://www.vino.com/en/dettaglio/roero-classico-docg-malvira-2016.html', 'Roero Classico 2016, Malvirà', 'Vino.com (wine shop)', 'secondary')
VS_SD, VS_IW, VS_WK = EAMB(44541, 'Valtellina Superiore'), DOCG('valtellina-superiore-docg', 'Valtellina Superiore DOCG'), WK('Valtellina', 'Valtellina')
VS_DC = DC('features/valtellina-extreme-elegance-248575', 'Valtellina: extreme elegance')
VS_TI = S('https://theitaliantaste.com/wines-of-italy/schede/lombardia/valtellina-superiore-eng.php', 'Valtellina Superiore: wine sheet', 'The Italian Taste', 'secondary')
LU_SD, LU_IW = EAMB(31365, 'Lugana'), DOCG('lugana-doc', 'Lugana DOC')
LU_CO = S('https://consorziolugana.squarespace.com/wines', 'The wines of Lugana', 'Consorzio Tutela Lugana DOC')
LU_DC, LU_DF = DC('magazine/lugana-dry-white-wine-398147', 'Lugana: dry white wine'), DC('sponsored/food-pairing-ideas-for-lugana-wines-452301/', 'Food pairing ideas for Lugana wines (paid for by the growers)')
LU_SU = SUP('lugana', 'Lugana')
VJ_SD, VJ_IW, VJ_WK = EAMB(52022, 'Verdicchio dei Castelli di Jesi'), DOCG('verdicchio-dei-castelli-di-jesi-doc', 'Verdicchio dei Castelli di Jesi DOC'), WK('Verdicchio', 'Verdicchio')
VJ_DP = DC('wine-reviews-tastings/wine-panel-tastings/the-wines-of-verdicchio-multifaceted-and-laden-with-soul', 'The wines of Verdicchio: panel tasting')
VJ_WN = S('https://winenews.it/en/?p=443101', 'Growers vote on the name Castelli di Jesi (24 May 2021)', 'WineNews', 'reliable')
VJ_SV = SUP('wine/marche/umani-ronchi/villa-bianchi-verdicchio-dei-castelli-di-jesi-classico-doc-2025.html', 'Villa Bianchi, Verdicchio Classico 2025, Umani Ronchi')
VJ_SP = SUP('wine/marche/garofoli/podium-verdicchio-dei-castelli-di-jesi-classico-superiore-doc-2023.html', 'Podium, Verdicchio Classico Superiore 2023, Garofoli')
VJ_GP = S('https://www.granapadano.it/en-en/recipes/what-is-the-best-wine-to-pair-with-grana-padano-cheese/castelli-di-jesi-verdicchio-riserva/', 'Castelli di Jesi Verdicchio Riserva', 'Consorzio Grana Padano', 'secondary')

R = {
    # ---- chunk 1: the north and the Marche ----
    'it-roero': {
        'spec': RO_SD, 'body': 'Consorzio di Tutela Roero',
        'year': (1985, f'DOC recognised on 18 March 1985, and DOCG since 2004. {GUARD}', [RO_IW, RO_DC]),
        'history': ('Nebbiolo is named in papers from Canale, in the Roero, as early as 1303. The white grape Arneis has grown here since the 15th century. It nearly vanished, because growers preferred Nebbiolo. In 1967 the winemaker Alfredo Currado made a dry wine from Arneis alone, and others followed. The red name came first, in 1985, and the top rank in 2004.',
                    [(1303, 'Nebbiolo is named in Canale'), (1967, 'Alfredo Currado makes a modern dry Arneis'), (1985, 'Roero becomes a DOC'), (2004, 'Roero becomes a DOCG'), (2017, '134 named vineyard areas are listed')], [RO_DC, RO_LA, RO_SD, RO_IW]),
        'wine': 'Red Roero comes from Nebbiolo. It is ruby or garnet, dry and fruity, with good body. It may show tannin and a touch of wood.\n\nWhite Roero comes from Arneis. It is straw yellow, delicate and fresh, with an elegant taste.\n\nSparkling Arneis is straw yellow and fresh. It can recall yeast, bread crust and vanilla, and it runs from bone dry to sweet.',
        'link': 'The Roero hills rise on the left bank of the river Tanaro, in the province of Cuneo. The area takes in 19 villages.\n\nA sea once covered this land, the ancient Padano sea. As it drew back, it left layers of sand and marl, now mixed together.\n\nNebbiolo stands on the steepest slopes, in thin, sandy soil. There it gives a fragrant wine. Arneis likes the soft, dry sands between the layers of marl. They bring out scents of white flowers and fresh fruit.',
        'styles': {'Roero': 'Dry red wine', 'Roero Arneis': 'Dry white wine', 'Roero Arneis Spumante': 'White sparkling wine, bone dry to sweet'},
        'rule': {'Roero': 'At least 95% Nebbiolo', 'Roero Arneis': 'At least 95% Arneis', 'Roero Arneis Spumante': 'At least 95% Arneis'},
        'rules': {'ageing': [RULE('Red', '20 months, 6 of them in wood; Riserva 32 months, 6 in wood'), RULE('White', 'Riserva at least 16 months; with a named vineyard area at least 4 months'), RULE('Yield', 'At most 56 hl per hectare for red and 70 for white')]},
        'grapes_note': 'Red wine: at least 95% Nebbiolo. White and sparkling wine: at least 95% Arneis. Up to 5% may come from other grapes of the same colour, which are not listed here.',
        'note': 'Read from the single document in the EU register. It does not describe a Riserva, but the full rule book allows one for red and for white.', 'summary': None,
    },
    'it-valtellina-superiore': {
        'spec': VS_SD, 'body': None,
        'year': (1968, f'DOC since 11 August 1968, and DOCG since 1998. {GUARD}', [VS_IW]),
        'history': ('Ligurians and Etruscans knew the vine here, and the terraces go back to Roman times or earlier. Centuries before the year 1000, the monastery of Sant’Ambrogio in Milan owned vines in the valley. From 1512 the Grey League, from today’s Switzerland, ruled Valtellina. Its merchants carried the wine north and made it famous.',
                    [(1512, 'The Swiss Grey League takes the valley'), (1797, 'Swiss rule ends'), (1968, 'Valtellina becomes a DOC'), (1998, 'Valtellina Superiore becomes a DOCG')], [VS_SD, VS_DC, VS_IW]),
        'wine': 'Valtellina Superiore is a dry red from Nebbiolo. It is ruby, turning garnet.\n\nThe scent is fine and lasting. The wine is lightly tannic, velvety and well balanced.\n\nFive smaller areas may stand on the label: Maroggia, Sassella, Grumello, Inferno and Valgella. A Riserva is aged for longer.',
        'link': 'The vineyards climb the north side of the Alpine valley of the river Adda, in the province of Sondrio. They run from Buglio to Tirano, between 300 and 700 metres high.\n\nThe slopes face due south. The Rhaetian Alps shelter them on the north and east, and the Orobie Alps on the south. Lake Como, not far away, softens the climate. There is a steady wind, little rain and a lot of light.\n\nMore than 2,500 kilometres of dry stone wall hold up the terraces. The stones store heat, and the slopes escape the late frosts of the valley floor.',
        'styles': {'Valtellina Superiore': 'Dry red wine', 'Valtellina Superiore Riserva': 'Dry red wine, aged for at least three years', 'Valtellina Superiore con l’indicazione della sottozona': 'Dry red wine from Maroggia, Sassella, Grumello, Inferno or Valgella'},
        'rule': dict.fromkeys(['Valtellina Superiore', 'Valtellina Superiore Riserva', 'Valtellina Superiore con l’indicazione della sottozona'], 'At least 90% Nebbiolo, called Chiavennasca here'),
        'rules': {'ageing': [RULE('All wines', '24 months, 12 of them in wood, counted from 1 December after the harvest'), RULE('Riserva', 'At least 36 months'), RULE('Yield', 'At most 56 hl per hectare')]},
        'grapes_note': 'At least 90% Nebbiolo, called Chiavennasca here. Up to 10% may come from other red grapes allowed in Lombardy, which are not listed here.',
        'note': 'Read from the single document of 2017. The words “Stagafassli” on a label mean that the wine was bottled in Switzerland, says Italian Wine Central.', 'summary': None,
    },
    'it-lugana': {
        'spec': LU_SD, 'body': 'Consorzio Tutela Lugana DOC',
        'year': (1967, 'DOC recognised by the decree of 21 July 1967, named in the EU file.', [LU_SD, LU_IW]),
        'history': ('The name may come from “lucus”, the Latin word for a wood, because thick forest once covered this wet clay land. The DOC came in 1967, one of the first in Italy. Sparkling wine joined the rules in 1975, and Superiore in 1998. The local grape was long called Trebbiano di Lugana. Growers now call it Turbiana.',
                    [(1967, 'Lugana becomes a DOC (21 July)'), (1975, 'Sparkling wine joins the rules'), (1998, 'Superiore joins the rules')], [LU_SD, LU_CO, LU_DC, LU_DF]),
        'wine': 'Lugana is straw yellow with a green tint, and it turns gold with age.\n\nThe scent is delicate, with flowers, almond, citrus, hazelnut and flint. The taste is fresh, soft and savoury, sometimes with a hint of wood.\n\nBesides the basic wine there are Superiore, Riserva, a sweet late harvest wine and a sparkling wine.',
        'link': 'Lugana lies on the southern shore of Lake Garda. It covers all of Sirmione and parts of Desenzano, Pozzolengo and Lonato in Lombardy, and part of Peschiera in Veneto.\n\nThe land is mostly flat, with clay and limestone. The lake keeps the climate mild.\n\nRain does not drain away easily here. So growers shape the soil between the rows into low humps, called “baulatura”, and the water runs off.',
        'styles': {'Lugana': 'White wine, dry to medium-dry', 'Lugana Superiore': 'White wine, aged for at least one year', 'Lugana Riserva': 'White wine, aged for at least two years', 'Lugana Vendemmia Tardiva': 'Medium-sweet to sweet white wine from late-picked grapes', 'Lugana Spumante': 'White sparkling wine'},
        'rule': dict.fromkeys(['Lugana', 'Lugana Superiore', 'Lugana Riserva', 'Lugana Vendemmia Tardiva', 'Lugana Spumante'], 'At least 90% Turbiana (Trebbiano di Soave)'),
        'rules': {'ageing': [RULE('Superiore', 'At least 12 months'), RULE('Riserva', 'At least 24 months, 6 of them in the bottle'), RULE('Late harvest', 'At least 12 months'), RULE('Yield', 'At most 87.5 hl per hectare, and 77 for Superiore')]},
        'grapes_note': 'At least 90% Turbiana. The rule book calls it Trebbiano di Soave, and this atlas files it with Verdicchio, because the two are the same variety. Up to 10% may come from other white grapes without a strong scent, which are not listed here.',
        'note': 'Read from the single document of 2015.', 'summary': None,
    },
    'it-verdicchio-dei-castelli-di-jesi': {
        'spec': VJ_SD, 'body': 'Istituto Marchigiano di Tutela Vini (IMT)',
        'year': (1968, f'DOC since 11 August 1968. {GUARD}', [VJ_IW]),
        'history': ('Verdicchio has been known in the Marche since at least the 14th century. In 1953 the cellar Fazi Battaglia held a contest for a bottle, and the winning design looked like an ancient jar, the amphora. It made the wine known around the world. In 2010 the still Riserva got the top rank and a name of its own: Castelli di Jesi Verdicchio Riserva DOCG. In 2021 the growers voted to shorten the name of that Riserva to Castelli di Jesi. The atlas could not check whether the EU has taken this up.',
                    [(1953, 'A contest gives the wine its amphora bottle'), (1968, 'Verdicchio dei Castelli di Jesi becomes a DOC'), (2010, 'The still Riserva becomes a separate DOCG'), (2021, 'Growers vote to shorten the name of the Riserva')], [VJ_WK, VJ_IW, VJ_WN]),
        'wine': 'The wine is pale straw yellow, with a delicate scent that recalls almond. It is dry and well balanced, with a pleasant, slightly bitter finish.\n\nPassito, from dried grapes, is deep yellow to amber. It is medium-sweet or sweet, and velvety.\n\nThe sparkling wine is fresh, savoury and fine.',
        'link': 'The area lies inland from the Adriatic coast, in the basin of the river Esino. It takes in 22 villages in the province of Ancona and two in the province of Macerata.\n\nPeople have grown vines here for many centuries. Passito has a long tradition too, and so has sparkling wine.\n\nThe EU document says that land, weather and human skill together give the wine its character. It gives few details of the soil.',
        'styles': {'Verdicchio dei Castelli di Jesi': 'Dry white wine', 'Verdicchio dei Castelli di Jesi Classico': 'Dry white wine from the oldest part of the area', 'Verdicchio dei Castelli di Jesi Classico Superiore': 'Fuller dry white wine from the oldest part, with a lower yield', 'Verdicchio dei Castelli di Jesi Passito': 'Medium-sweet to sweet white wine from dried grapes', 'Verdicchio dei Castelli di Jesi spumante': 'White sparkling wine, extra brut to dry'},
        'rule': dict.fromkeys([f'Verdicchio dei Castelli di Jesi{x}' for x in ('', ' Classico', ' Classico Superiore', ' Passito', ' spumante')], 'At least 85% Verdicchio'),
        'rules': {'ageing': [RULE('Sparkling Riserva', 'At least 12 months, 9 of them on the yeast'), RULE('Alcohol', 'At least 11.5%, or 12% for Superiore'), RULE('Yield', 'At most 14,000 kg of grapes per hectare, and 11,000 for Classico Superiore')]},
        'grapes_note': 'At least 85% Verdicchio. Up to 15% may come from other white grapes allowed in the Marche, which are not listed here.',
        'principal': ['verdicchio-bianco'],
        'note': 'Read from the single document of 2019. Italian Wine Central reports a later change in January 2025, which this atlas has not read.', 'summary': None,
    },
}

NAMES = {'it-roero': ['roero arneis', 'roero rosso', 'roero riserva'], 'it-valtellina-superiore': ['valtellina', 'sassella', 'grumello', 'inferno', 'valgella', 'maroggia'],
         'it-lugana': ['lugana superiore', 'lugana riserva'], 'it-verdicchio-dei-castelli-di-jesi': ['verdicchio di jesi', 'verdicchio castelli di jesi', 'verdicchio classico superiore']}

if __name__ == '__main__':
    b15.run(R)
    f3.NAMES = NAMES
    f3.names()
    print(len(R), 'regions')
