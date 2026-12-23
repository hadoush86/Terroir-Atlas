"""Tier 3-2 (23 Dec 2026): nine wine areas of Italy, from Piedmont to Sardinia.

Run after t3_france.py and before build_curated.py. Also moves the map marker of the three Frascati names.
Safe to run again: every value is set, not appended.
The official documents are the Italian single documents in the EU register (2014 to 2019). The shares, the ageing times and the
tasting words in the service notes were already read from the full Italian rule books.
"""
import json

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

# centre, south and Sardinia
OR_SD, OR_IW, OR_WK = EAMB(23372, 'Orvieto'), DOCG('orvieto-doc', 'Orvieto DOC'), WK('Orvieto_DOC', 'Orvieto DOC')
OR_GR = S('https://www.gamberorosso.it/vino/vino-dorvieto-dalle-grotte-degli-etruschi-alle-tavole-del-mondo/', 'The wine of Orvieto: from Etruscan caves to the tables of the world (in Italian)', 'Gambero Rosso', 'reliable')
OR_RU = S('https://ruffino.it/products/orvieto', 'Orvieto Classico', 'Ruffino (producer)', 'reliable')
OR_SU = SUP('wine/umbria/castello-della-sala-antinori/san-giovanni-della-sala-orvieto-classico-superiore-doc-2024.html', 'San Giovanni della Sala, Orvieto Classico Superiore 2024')
FR_SD, FR_IW, FR_WK = EAMB(25364, 'Frascati'), DOCG('frascati-doc', 'Frascati DOC'), WK('Frascati', 'Frascati')
FR_DC = DC('magazine/italy-roman-triumph-249962/', 'Italy: Roman triumph (1998)')
FR_FW = S('https://frederickwildman.com/producers/fontana-candida/frascati-doc-nv', 'Frascati DOC, Fontana Candida', 'Frederick Wildman (importer)', 'secondary')
FR_VI = S('https://www.viaggiando-italia.it/frascati-superiore-docg-e-piatti-tipici-gli-abbinamenti-via-del-territorio/', 'Frascati Superiore and local dishes (in Italian)', 'Viaggiando Italia (travel site)', 'secondary')
TA_SD, TA_IW, TA_WK = EAMB(26840, 'Taurasi'), DOCG('taurasi-docg', 'Taurasi DOCG'), WK('Taurasi', 'Taurasi')
TA_DC = DC('premium/taurasi-a-buyers-guide-495246/', 'Taurasi: a buyer’s guide')
TA_DH = DC('wine/campania/whats-holding-taurasi-back/', 'What’s holding Taurasi back?')
TA_BI = S('https://bottleofitaly.com/en-us/products/taurasi-docg-riserva-radici-mastroberardino', 'Taurasi Riserva Radici, Mastroberardino', 'Bottle of Italy (wine shop)', 'secondary')
SS_SD, SS_IW = EAMB(27025, 'Salice Salentino'), DOCG('salice-salentino-doc', 'Salice Salentino DOC')
SS_SM = S('https://sanmarzano.wine/technical-sheet/talo-salice_eng.pdf', 'Talò Salice Salentino: technical sheet', 'San Marzano (producer)', 'reliable')
SS_DB = S('https://www.thedrinksbusiness.com/2023/04/leone-de-castris-celebrates-80-years-of-italian-rose/', 'Leone de Castris celebrates 80 years of Italian rosé', 'The Drinks Business', 'reliable')
SS_SU = SUP('wine/puglia/leone-de-castris/salice-salentino-50-vendemmia-riserva-doc-2021.html', 'Salice Salentino Riserva 50° Vendemmia 2021, Leone de Castris')
SS_SN = SUP('negroamaro/', 'Negroamaro')
CA_SD, CA_IW = EAMB(24413, 'Cannonau di Sardegna'), DOCG('cannonau-di-sardegna-doc', 'Cannonau di Sardegna DOC')
CA_DC, CA_SU = DC('learn/what-is-cannonau-413919/', 'What is Cannonau?'), SUP('cannonau', 'Cannonau')

SA, CS = 'Salice Salentino', 'Cannonau di Sardegna'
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
    # ---- chunk 2: the centre, the south and Sardinia ----
    'it-orvieto': {
        'spec': OR_SD, 'body': 'Consorzio Vini di Orvieto',
        'year': (1971, 'DOC recognised by the decree of 7 August 1971, named in the EU file.', [OR_SD, OR_IW]),
        'history': ('The Etruscans probably saw that the soft volcanic rock under Orvieto was good for making and keeping wine, and dug cellars into it. For centuries the famous wine was golden and sweet. The poet Gabriele D’Annunzio called it the sun of Italy in a bottle. Today most Orvieto is dry. The DOC came in 1971, and Superiore joined it in 1997.',
                    [(1971, 'Orvieto becomes a DOC (7 August)'), (1997, 'Superiore joins the rules')], [OR_SD, OR_WK, OR_GR]),
        'wine': 'Orvieto and Orvieto Superiore are straw yellow. The scent is pleasant and delicate, with some fruit. The taste runs from dry, with a slight bitter finish, to sweet. Acidity is moderate.\n\nVendemmia Tardiva, a late harvest wine, is scented and sweet.\n\nMuffa Nobile comes from grapes touched by noble rot. It is golden, turning amber with age, scented, elegant and sweet.',
        'link': 'The area is hilly. It lies in the south-west of Umbria, and runs over into the north of Lazio. The Classico part lies around the Rupe, the great rock on which the town of Orvieto stands.\n\nThat rock is tufa, soft and volcanic. The Etruscans seem to have understood how well it suits the making and keeping of wine.\n\nThe dry style leads today. Medium-dry, medium-sweet and sweet wines carry on the old tradition, and some come from very ripe grapes with noble rot.',
        'styles': {'"Orvieto"': 'White wine, dry to sweet', '"Orvieto" Superiore': 'Fuller white wine, dry to sweet, with a lower yield', '"Orvieto" Muffa Nobile': 'Sweet white wine from grapes with noble rot', '"Orvieto" Vendemmia Tardiva': 'Sweet white wine from late-picked grapes'},
        'rule': dict.fromkeys(['"Orvieto"', '"Orvieto" Superiore', '"Orvieto" Muffa Nobile', '"Orvieto" Vendemmia Tardiva'], 'At least 60% Trebbiano Toscano and Grechetto together'),
        'rules': {'ageing': [RULE('Release', 'Superiore is sold after 1 March of the year after the harvest'), RULE('Late harvest', 'Picked from 1 October'), RULE('Yield', 'At most 11,000 kg of grapes per hectare; Superiore 8,000, late harvest 7,000, noble rot 5,000')]},
        'grapes_note': 'At least 60% Trebbiano Toscano, called Procanico here, and Grechetto together. Up to 40% may come from other white grapes allowed in Umbria or the province of Viterbo, which are not listed here.',
        'principal': ['trebbiano-toscano', 'grechetto-bianco'],
        'note': 'Read from the single document of 2014. Italian Wine Central reports a later change in July 2025, which this atlas has not read.', 'summary': None,
    },
    'it-frascati': {
        'spec': FR_SD, 'body': 'Consorzio Tutela Denominazioni Vini Frascati',
        'year': (1966, 'DOC recognised by the decree of 3 March 1966, named in the EU file.', [FR_SD, FR_IW]),
        'history': ('Wine here goes back to the ancient town of Tusculum, above today’s Frascati. The town statutes of 1515 already held rules on the vine. For some two thousand years this was the everyday wine of the taverns of Rome. Frascati became a DOC in 1966. In 2011 its best dry wine, Frascati Superiore, and its sweet wine, Cannellino di Frascati, became separate names with the top rank.',
                    [(1515, 'The town statutes hold rules on the vine'), (1966, 'Frascati becomes a DOC (3 March)'), (2011, 'Superiore and Cannellino become separate DOCGs')], [FR_SD, FR_DC, FR_IW]),
        'wine': 'Frascati is straw yellow, with a delicate scent of its own. The taste is savoury and soft. It can be dry, medium-dry or medium-sweet.\n\nThe sparkling wine is pale, with fine, lasting bubbles and a fine scent. It runs from brut to extra dry.',
        'link': 'The vineyards lie on the northern slope of the Alban Hills, just south-east of Rome. The zone takes in all of Frascati, Grottaferrata and Monte Porzio Catone, and parts of Rome and Monte Compatri.\n\nThe slopes face west and north-west. They are airy and full of light.\n\nThe soil is volcanic, and water drains away by itself. The document calls the place especially well suited to the vine.',
        'styles': {'Frascati bianco': 'White wine, dry to medium-sweet', 'Frascati spumante': 'White sparkling wine, brut to extra dry'},
        'rule': dict.fromkeys(['Frascati bianco', 'Frascati spumante'], 'At least 70% Malvasia Bianca di Candia, Malvasia del Lazio or both'),
        'rules': {'ageing': [RULE('Alcohol', 'At least 11.5%, or 11% for sparkling wine, counting any sugar left'), RULE('Yield', 'At most 98 hl per hectare')], 'note': 'No ageing time is set.'},
        'grapes_note': 'At least 70% Malvasia Bianca di Candia, Malvasia del Lazio (also called Puntinata) or both. Up to 30% Bellone, Bombino Bianco, Greco Bianco, Trebbiano Toscano and Trebbiano Giallo.',
        'principal': ['malvasia-bianca-di-candia', 'malvasia-del-lazio'],
        'note': 'Read from the single document of 2014.', 'summary': None,
    },
    'it-taurasi': {
        'spec': TA_SD, 'body': 'Consorzio di Tutela dei Vini d’Irpinia',
        'year': (1970, 'DOC by the decree of March 1970, and DOCG by the decree of 11 March 1993. Both are named in the EU file.', [TA_SD]),
        'history': ('Vines and wine have belonged to Irpinia, the hill country around Avellino, since ancient times. The Mastroberardino cellar dates from 1878. For much of the 20th century it was the only one that sent Taurasi abroad. Taurasi became a DOC in 1970 and a DOCG in 1993.',
                    [(1878, 'The Mastroberardino cellar is founded'), (1970, 'Taurasi becomes a DOC'), (1993, 'Taurasi becomes a DOCG')], [TA_SD, TA_DC, TA_DH]),
        'wine': 'Taurasi is an intense ruby red. It turns garnet, and takes on orange glints with age.\n\nThe scent is typical, pleasant and can be strong. The taste is dry, full and balanced, and the finish lasts.\n\nRiserva has the same character and is aged for at least four years.',
        'link': 'Taurasi comes from 17 villages in the province of Avellino, inland from Naples. This is the hill country called Irpinia.\n\nThe Aglianico vineyards stand between 400 and 700 metres high. Most face south-east to south-west, so they get wind and plenty of light.\n\nThe wine must also be made and aged in the province. The document says that land, climate and grape give wines that differ from place to place.',
        'styles': {'Taurasi rosso': 'Dry red wine, aged for at least three years', 'Taurasi rosso riserva': 'Dry red wine, aged for at least four years'},
        'rule': dict.fromkeys(['Taurasi rosso', 'Taurasi rosso riserva'], 'At least 85% Aglianico'),
        'rules': {'ageing': [RULE('Taurasi', 'At least 3 years, 1 of them in wood'), RULE('Riserva', 'At least 4 years, 18 months of them in wood'), RULE('Yield', 'At most 70 hl per hectare')]},
        'grapes_note': 'At least 85% Aglianico. Up to 15% may come from other red grapes without a strong scent that are allowed in the province of Avellino, which are not listed here.',
        'note': 'Read from the single document of 2014. It puts the vineyards at 400 to 700 metres; Decanter says 300 to 700.', 'summary': None,
    },
    'it-salice-salentino': {
        'spec': SS_SD, 'body': None,
        'year': (1976, f'DOC since 8 April 1976. {GUARD}', [SS_IW, SS_SD]),
        'history': ('Growers here were already making this wine in the 1930s, red and rosé, from Negroamaro and Malvasia Nera. In 1943 the Leone de Castris cellar in Salice Salentino bottled Five Roses, one of the first bottled rosés in Italy, and sold it to the American army. The DOC came in 1976. It took the name of the small town among vineyards, olive groves and old watchtowers.',
                    [(1943, 'Leone de Castris bottles its Five Roses rosé'), (1976, 'Salice Salentino becomes a DOC')], [SS_SD, SS_DB, SS_IW]),
        'wine': 'Red Salice Salentino is ruby, turning garnet. It is full, strong but velvety, warm, and dry or just off-dry. It smells of ripe red fruit.\n\nRosé is fresh and fruity. Rosé from Negroamaro recalls rose and cherry.\n\nWhites are fresh and lightly fruity. Aleatico gives a sweet red wine, and a stronger fortified one. There is sparkling wine too.',
        'link': 'The area covers seven towns in the Salento, the heel of Italy. Four are in the province of Lecce: Salice Salentino, Veglie, Guagnano and Campi Salentina. Three are in the province of Brindisi: San Pancrazio Salentino, Cellino San Marco and Sandonaci.\n\nThis is a land of vineyards and olive groves, dotted with old farmhouses and watchtowers. Negroamaro rules here.\n\nThe EU document speaks of people and tradition. It says little about soil and weather.',
        'styles': {f'{SA} Rosso': 'Red wine, dry or off-dry', f'{SA} Rosso Negroamaro': 'Red wine from Negroamaro, dry or off-dry', f'{SA} Rosso Riserva': 'Red wine, aged for at least two years', f'{SA} Rosso Riserva Negroamaro': 'Red wine from Negroamaro, aged for at least two years', f'{SA} Rosato': 'Rosé wine, dry or off-dry', f'{SA} Rosato Negroamaro': 'Rosé wine from Negroamaro, dry or off-dry',
                   f'{SA} Bianco': 'White wine, dry or off-dry', f'{SA} Chardonnay': 'White wine from Chardonnay', f'{SA} Fiano': 'White wine from Fiano', f'{SA} Pinot Bianco': 'White wine from Pinot Blanc', f'{SA} Aleatico Dolce': 'Sweet red wine from Aleatico', f'{SA} Aleatico Liquoroso Dolce': 'Sweet fortified red wine from Aleatico', f'{SA} Bianco spumante': 'White sparkling wine, extra brut to extra dry', f'{SA} Rosato spumante': 'Rosé sparkling wine, extra brut to extra dry'},
        'rule': {**dict.fromkeys([f'{SA} Rosso', f'{SA} Rosso Riserva', f'{SA} Rosato', f'{SA} Rosato spumante'], 'At least 85% Negroamaro'), **dict.fromkeys([f'{SA} Rosso Negroamaro', f'{SA} Rosso Riserva Negroamaro', f'{SA} Rosato Negroamaro'], 'At least 90% Negroamaro'),
                 **dict.fromkeys([f'{SA} Bianco', f'{SA} Bianco spumante'], 'At least 70% Chardonnay, Pinot Blanc, Fiano and Verdeca, alone or together'), **{f'{SA} {g}': f'At least 85% {n}' for g, n in (('Chardonnay', 'Chardonnay'), ('Fiano', 'Fiano'), ('Pinot Bianco', 'Pinot Blanc'), ('Aleatico Dolce', 'Aleatico'), ('Aleatico Liquoroso Dolce', 'Aleatico'))}},
        'rules': {'ageing': [RULE('Superiore (red)', 'At least 12 months'), RULE('Riserva (red)', 'At least 24 months, 6 of them in wood'), RULE('Bottle-fermented sparkling', 'At least 12 months in the bottle, 9 of them on the yeast'), RULE('Yield', 'At most 84 hl per hectare')]},
        'grapes_note': 'Red and rosé: at least 85% Negroamaro, or 90% when the label names the grape or says Superiore. White: at least 70% Chardonnay, Pinot Blanc, Fiano and Verdeca. Wines named after another grape: at least 85% of it. Other grapes allowed in Puglia may join, and are not all listed here. Malvasia Nera is named without saying which one, so both types on the EU list are shown.',
        'principal': ['negro-amaro', 'chardonnay-blanc', 'fiano', 'pinot-blanc', 'aleatico'],
        'note': 'Read from the single document of 2014. The fuller rule book also allows a red Superiore and a white from Verdeca, which that document does not list. Italian Wine Central reports a later change in May 2026, which this atlas has not read.', 'summary': None,
    },
    'it-cannonau-di-sardegna': {
        'spec': CA_SD, 'body': None,
        'year': (1972, 'DOC by the decree of 21 July 1972, named in the EU file.', [CA_SD, CA_IW]),
        'history': ('Sardinia has grown vines since the Nuragic age, thousands of years ago. Cannonau is the same grape as Grenache, or Garnacha in Spain. Many think it came with the Spanish in the 14th century, while some in Sardinia hold that it is older on the island. The DOC came in 1972 and covers all of Sardinia.',
                    [(1972, 'Cannonau di Sardegna becomes a DOC (21 July)')], [CA_SD, CA_DC, WK('Grenache', 'Grenache')]),
        'wine': 'Cannonau di Sardegna is ruby, turning garnet with age, or pink. It has a pleasant scent of its own and a savoury taste.\n\nPassito comes from dried grapes. It is intense, sweet and full.\n\nLiquoroso is fortified. It has an intense scent and is full and balanced, from dry to sweet.',
        'link': 'The area is the whole island of Sardinia. Winters are mild, and summers are hot and dry. Rain runs from 400 to 1,000 millimetres a year, and strong winds blow from the north-west and the south-east. The sea leaves its mark on the scent of the wine.\n\nMany vines still grow as low bushes, with few buds and modest growth.\n\nClassico comes only from the provinces of Nuoro and Ogliastra. Three smaller areas may stand on the label: Oliena (or Nepente di Oliena), Jerzu and Capo Ferrato.',
        'styles': {f'{CS} rosso': 'Dry red wine', f'{CS} rosato': 'Rosé wine', f'{CS} rosso riserva': 'Dry red wine, aged for at least two years', f'{CS} classico': 'Dry red wine from Nuoro and Ogliastra, aged for at least two years', f'{CS} passito': 'Sweet red wine from dried grapes', f'{CS} liquoroso': 'Fortified red wine, dry or sweet'},
        'rule': {**dict.fromkeys([f'{CS} {x}' for x in ('rosso', 'rosato', 'rosso riserva', 'passito', 'liquoroso')], 'At least 85% Cannonau (Grenache)'), f'{CS} classico': 'At least 90% Cannonau (Grenache)'},
        'rules': {'ageing': [RULE('Red', 'Sold from 1 April of the year after the harvest'), RULE('Riserva', 'At least 24 months, 6 of them in wood'), RULE('Classico', 'At least 24 months, 12 of them in wood'), RULE('Yield', 'At most 11,000 kg of grapes per hectare, and 9,000 for Classico')]},
        'grapes_note': 'At least 85% Cannonau, the local name for Grenache, and 90% for Classico. The rest may come from other red grapes without a strong scent that are allowed in Sardinia, which are not listed here.',
        'note': 'Read from the single document of 2014.', 'summary': None,
    },
}

NAMES = {'it-roero': ['roero arneis', 'roero rosso', 'roero riserva'], 'it-valtellina-superiore': ['valtellina', 'sassella', 'grumello', 'inferno', 'valgella', 'maroggia'],
         'it-lugana': ['lugana superiore', 'lugana riserva'], 'it-verdicchio-dei-castelli-di-jesi': ['verdicchio di jesi', 'verdicchio castelli di jesi', 'verdicchio classico superiore'],
         'it-orvieto': ['orvieto classico', 'orvieto superiore'], 'it-frascati': ['frascati doc'], 'it-taurasi': ['taurasi riserva'],
         'it-salice-salentino': ['salice salentino riserva'], 'it-cannonau-di-sardegna': ['cannonau', 'nepente di oliena', 'jerzu', 'capo ferrato']}

# Frascati: the table draws the whole city of Rome, because a part of Rome belongs to the area. The marker then fell in the
# city centre. It now stands at the centre of the three towns that belong in full. The outline is unchanged.
TOWNS = {'Frascati': (12.683, 41.817), 'Grottaferrata': (12.67167, 41.78833), 'Monte Porzio Catone': (12.717, 41.817)}
MARKS = ('it-frascati', 'it-frascati-superiore', 'it-cannellino-di-frascati')
MARK_NOTE = (' The outline shows all of Rome and Monte Compatri, although only parts of them belong. The marker stands at the centre of the'
             ' three towns that belong in full: Frascati, Grottaferrata and Monte Porzio Catone (coordinates: Wikipedia).')


def markers():
    xy = [round(sum(t[k] for t in TOWNS.values()) / len(TOWNS), 5) for k in (0, 1)]
    for rid in MARKS:
        def fn(d):
            loc = d['location']
            loc['centroid'] = xy
            loc['boundary_note'] = loc['boundary_note'].split(' The outline shows all of Rome')[0] + MARK_NOTE
        f3.edit(rid, fn)
    for p, rows in (('data/web/regions.json', lambda o: o), ('data/web/borders/labels.json', lambda o: o['features'])):
        raw = (f3.ROOT / p).read_text()
        o = json.loads(raw)
        for e in rows(o):
            if e.get('id') in MARKS and 'xy' in e:
                e['xy'] = xy
            elif e.get('properties', {}).get('id') in MARKS:
                e['geometry']['coordinates'] = xy
        (f3.ROOT / p).write_text(json.dumps(o, ensure_ascii=False, separators=(',', ':')) + ('\n' if raw.endswith('\n') else ''))


def prepare():
    # the rule book says Verdeca; the record showed another name of the same variety
    f3.edit('it-salice-salentino', lambda d: d['grapes']['spec_names'].update({'lagorthi': 'Verdeca', 'negro-amaro': 'Negroamaro', 'aleatico': 'Aleatico'}))
    # Classico had no colour: the rule book and Italian Wine Central give it as red
    def red(w):
        next(s for s in w['styles']['list'] if s['name'] == f'{CS} classico').update(colour='red', kinds=['still'])
    f3.edit('it-cannonau-di-sardegna', red, 'wines')
    f3.edit('it-cannonau-di-sardegna', lambda d: d['gaps'].update(items=[i for i in d['gaps']['items'] if i['what'] != 'Wine colour']))


if __name__ == '__main__':
    prepare()
    b15.run(R)
    markers()
    f3.NAMES = NAMES
    f3.names()
    print(len(R), 'regions')
