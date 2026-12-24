"""Tier 5-3 (24 Dec 2026): nine wine areas of Italy, from Bolgheri to Marsala, read from the rule books in force.

Run after clean_english.py and t5_burgundy.py, before build_curated.py. Safe to run again: every value is set, not appended.
The rule books (disciplinari) are the versions on the ministry's own page on 24 December 2026; the EU documents our pages used are older.
Two grape lists are put right here: Vernaccia di San Gimignano listed four grapes that its rule book bans, and Vino Nobile
listed the grape Montepulciano, which was only the name of the town.
"""
import json

import batch11_spain_italy as b11
import batch15_france_italy as b15
import t3_italy  # noqa: F401  adds Italian to the languages
from batch9_usa import ROOT, RULE, load
from t3_france import edit
from t5_bordeaux_rhone import S

style, STILL, SEMI, SPARK, FORT = b11.style, ['still'], ['semi-sparkling'], ['sparkling'], ['fortified']
DISC = lambda name: S('https://www.masaf.gov.it/flex/cm/pages/ServeBLOB.php/L/IT/IDPagina/4625', f'Disciplinare di produzione: {name} (in Italian)', 'Ministero dell’agricoltura, della sovranità alimentare e delle foreste (MASAF)')
BO, VN, VE, AS, CV = DISC('Bolgheri'), DISC('Vino Nobile di Montepulciano'), DISC('Vernaccia di San Gimignano'), DISC('Asti'), DISC('Conegliano Valdobbiadene - Prosecco')
GR, FI, PR, MA = DISC('Greco di Tufo'), DISC('Fiano di Avellino'), DISC('Primitivo di Manduria'), DISC('Marsala')

SAN, CS, ME, CF, SY = ('sangiovese', 'Sangiovese'), ('cabernet-sauvignon', 'Cabernet Sauvignon'), ('merlot-noir', 'Merlot'), ('cabernet-franc', 'Cabernet Franc'), ('syrah', 'Syrah')
VT, SB, VI = ('vermentino', 'Vermentino'), ('sauvignon-blanc', 'Sauvignon'), ('viognier', 'Viognier')
CAN, CIL, MAM, COL = ('canaiolo-nero', 'Canaiolo Nero'), ('ciliegiolo', 'Ciliegiolo'), ('sciaccarello', 'Mammolo'), ('abrusco', 'Colorino')
VSG, MOS, BRA = ('vernaccia-di-san-gimignano', 'Vernaccia di San Gimignano'), ('muscat-a-petits-grains-blancs', 'Moscato Bianco'), ('brachetto', 'Brachetto')
GLE, VER, BIA, PER, GLL = ('glera', 'Glera'), ('verdiso', 'Verdiso'), ('bianchetta-trevigiana', 'Bianchetta Trevigiana'), ('perera-gialla', 'Perera'), ('bela-dinka', 'Glera Lunga')
GRE, CDV, FIA, TRE, PRI = ('greco', 'Greco'), ('coda-di-volpe-bianca', 'Coda di Volpe'), ('fiano', 'Fiano'), ('trebbiano-toscano', 'Trebbiano Toscano'), ('primitivo', 'Primitivo')
GRI, CAC, CAL, ANS, DAM = ('grillo', 'Grillo'), ('catarratto-bianco-comune', 'Catarratto Bianco Comune'), ('catarratto-bianco-lucido', 'Catarratto Bianco Lucido'), ('ansonica', 'Ansonica'), ('planta-fina', 'Damaschino')
PRC, NDA, NEM = ('perricone', 'Perricone'), ('calabrese', 'Nero d’Avola'), ('nerello-mascalese', 'Nerello Mascalese')

READ = lambda day: f'Read from the rule book in force, last changed by the decree of {day}.'
DOCG = lambda y, doc, docg: (y, f'DOC created by the decree of {doc}. DOCG since the decree of {docg}.')
WATER = ' Watering the vines is allowed only in an emergency.'

BW = 'Vermentino, Sauvignon and Viognier, each from 0 to 100%; other white grapes allowed in Tuscany at most 40%'
BR = 'Cabernet Sauvignon, Merlot and Cabernet Franc, each from 0 to 100%; Syrah and Sangiovese at most 50% each; other red grapes allowed in Tuscany at most 30%'
VNG = 'At least 70% Sangiovese, called Prugnolo Gentile here. Other grapes allowed in Tuscany at most 30%, and white ones at most 5%'
VNP = 'At least 85% Sangiovese. Canaiolo, Ciliegiolo, Mammolo and Colorino at most 15% together, and Colorino at most 5%'
VEG = 'At least 85% Vernaccia di San Gimignano. Other white grapes that are not scented at most 15%, with Sauvignon and Riesling at most 10% together'
ASW, ASR = 'At least 97% Moscato Bianco. Other scented white grapes of Piedmont at most 3%', '70 to 90% Moscato Bianco and 10 to 30% Brachetto'
CVG = 'At least 85% Glera. Verdiso, Bianchetta Trevigiana, Perera and Glera Lunga at most 15% together. By tradition the sparkling wine may take in wine from Pinot Bianco, Pinot Nero, Pinot Grigio or Chardonnay, within the same 15%'
GRG, FIG = 'At least 85% Greco. Coda di Volpe at most 15%', 'At least 85% Fiano. Greco, Coda di Volpe and Trebbiano Toscano at most 15% together'
PRG = 'At least 85% Primitivo. Other red grapes that are not scented, allowed in the provinces of Taranto and Brindisi, at most 15%'
MAW, MAR = 'Grillo, Catarratto, Ansonica (Inzolia) and Damaschino; no shares are set', 'Perricone (Pignatello), Nero d’Avola and Nerello Mascalese; white grapes at most 30%'
WHITES, REDS = [GRI, CAC, CAL, ANS, DAM], [PRC, NDA, NEM]
CZ, AT = 'Conegliano Valdobbiadene Prosecco', 'Asti'


def marsala():
    out = []
    for level, years, colours in (('Fine', 'one year', 3), ('Superiore', 'two years', 3), ('Superiore Riserva', 'four years', 3), ('Vergine o Soleras', 'five years', 2), ('Vergine Riserva o Stravecchio', 'ten years', 2)):
        for it, en in (('Oro', 'golden'), ('Ambra', 'amber'), ('Rubino', 'ruby'))[:3]:
            if colours == 2 and it == 'Ambra':
                continue  # amber needs cooked must, which Vergine bans
            out.append(style(f'Marsala {level} {it}', f'Fortified, {en}, aged for at least {years}', 'red' if it == 'Rubino' else 'white', FORT, MAR if it == 'Rubino' else MAW, REDS if it == 'Rubino' else WHITES))
    return out


R = {
    'it-bolgheri': {
        'spec': BO, 'version': '3 November 2021', 'year': (1983, 'DOC created by the decree of 1 August 1983.'),
        'history': ('Etruscans and Romans made wine here, and the della Gherardesca family brought the vine back from the late 1600s. In 1816 there were trial vineyards at Castiglioncello. From 1944 the marquis Mario Incisa della Rocchetta planted French grapes, and the wine became Sassicaia. In 1978 it came first in a tasting held by Decanter magazine. Other estates followed in the 1980s, and the DOC came in 1983.',
                    [(1816, 'Trial vineyards are planted at Castiglioncello'), (1944, 'Mario Incisa della Rocchetta starts to plant French grapes'), (1978, 'Sassicaia comes first in a Decanter tasting'), (1983, 'Bolgheri becomes a DOC (1 August)')]),
        'list': [style('Bolgheri Rosso', 'Dry red wine', 'red', STILL, BR, [CS, ME, CF, SY, SAN]), style('Bolgheri Rosso Superiore', 'Fuller dry red wine, aged for at least two years', 'red', STILL, BR, [CS, ME, CF, SY, SAN]),
                 style('Bolgheri Rosato', 'Dry rosé wine', 'rose', STILL, BR, [CS, ME, CF, SY, SAN]), style('Bolgheri Bianco', 'Dry white wine', 'white', STILL, BW, [VT, SB, VI]),
                 style('Bolgheri Vermentino', 'Dry white wine', 'white', STILL, 'At least 85% Vermentino', [VT]), style('Bolgheri Sauvignon', 'Dry white wine', 'white', STILL, 'At least 85% Sauvignon', [SB])],
        'rules': {'min_alcohol': '11.5% for red and rosé; 12.5% for Superiore; 11% for Bianco and Vermentino; 10.5% for Sauvignon',
                  'ageing': [RULE('Rosso', 'Sold from 1 September of the year after the harvest'), RULE('Superiore', 'At least two years, one of them in oak barrels, counted from 1 January after the harvest'), RULE('Yield', 'At most 12,000 kg of grapes per hectare for whites, 9,000 for red and rosé, and 8,000 for Superiore')],
                  'note': 'At least 4,500 vines per hectare. At most 70 litres of wine from 100 kg of grapes: 84 hl per hectare for whites, 63 for red and rosé, 56 for Superiore. “Toscana” and the vintage must stand on the label.' + WATER},
        'max': 84.0, 'density': 4500.0, 'principal': [CS, ME, CF, VT, SB, VI],
        'grapes_note': 'Reds may be made from Cabernet Sauvignon, Merlot or Cabernet Franc alone or together, with Syrah and Sangiovese up to half each. Whites rest on Vermentino, Sauvignon and Viognier. Other grapes allowed in Tuscany may join in a smaller share; the rule book does not name them.',
        'somm_notes': 'Wine named after a single vineyard, “vigna”, follows the rules of Superiore. From 1994 Sassicaia was a named part of this DOC. It now has a protected name of its own: Bolgheri Sassicaia.',
    },
    'it-vino-nobile-di-montepulciano': {
        'spec': VN, 'version': '21 January 2025', 'year': DOCG(1966, '12 July 1966', '1 July 1980'),
        'history': ('A deed of 789 already names a vineyard here, and the town had rules for the wine trade in 1350. The poet Francesco Redi called it the king of every wine in the 17th century. The words “Vino Nobile” are first known from 1787. It was one of the first wines to become a DOCG, and the first to be sold with the state seal on its closure.',
                    [(789, 'The first record of a vineyard here'), (1350, 'The town sets rules for the wine trade'), (1787, 'The first known use of the name Vino Nobile'), (1966, 'Vino Nobile becomes a DOC (12 July)'), (1980, 'It becomes a DOCG (1 July)')]),
        'list': [style('Vino Nobile di Montepulciano', 'Dry red wine, aged for at least two years', 'red', STILL, VNG, [SAN]), style('Vino Nobile di Montepulciano Riserva', 'Dry red wine, aged for at least three years', 'red', STILL, VNG, [SAN]),
                 style('Vino Nobile di Montepulciano Pieve', 'Dry red wine from the estate’s own grapes and one named part of the area, aged for at least three years', 'red', STILL, VNP, [SAN, CAN, CIL, MAM, COL])],
        'rules': {'min_alcohol': '12.5%; 13% for Riserva and Pieve',
                  'ageing': [RULE('Vino Nobile', 'At least two years from 1 January after the harvest: 24 months in wood, or at least 18 in wood, or at least 12 in wood and 6 in bottle'), RULE('Riserva', 'At least three years, 6 months of them in bottle'), RULE('Pieve', 'At least three years, with at least 12 months in wood and 12 in bottle'), RULE('Yield', 'At most 8,000 kg of grapes per hectare, and 7,000 for Pieve')],
                  'note': 'At least 3,330 vines per hectare, between 250 and 600 metres. At most 70 litres of wine from 100 kg of grapes: 56 hl per hectare, and 49 for Pieve. Pieve comes from vines at least 15 years old. “Toscana” and the vintage must stand on the label.' + WATER},
        'max': 56.0, 'density': 3330.0, 'principal': [SAN], 'drop': ['montepulciano'],
        'grapes_note': 'At least 70% Sangiovese, called Prugnolo Gentile here. For Pieve it is 85%, and only Canaiolo, Ciliegiolo, Mammolo and Colorino may join it. The other wines may use any grape allowed in Tuscany for up to 30%. The town of Montepulciano has nothing to do with the grape of that name.',
        'somm_notes': 'Pieve is the newest type. Its label adds one of the named parts of the area, each called after an old parish church. The wine must be made and aged in the town of Montepulciano.',
        'pieve': True,
    },
    'it-vernaccia-di-san-gimignano': {
        'spec': VE, 'version': '15 October 2024, corrected on 30 October 2024', 'year': DOCG(1966, '3 March 1966', '9 July 1993'),
        'history': ('A tax record of 1276 names this wine. Dante’s Divine Comedy sends Pope Martin IV to Purgatory for his love of eels in Vernaccia, and in 1541 the pope’s cellarman Sante Lancerio wrote about it. The wine was found again after the Second World War. In 1966 it became a DOC, the first in Italy, says the rule book.',
                    [(1276, 'A tax record names Vernaccia'), (1541, 'Sante Lancerio writes about the wine'), (1966, 'Vernaccia di San Gimignano becomes a DOC (3 March)'), (1993, 'It becomes a DOCG (9 July)')]),
        'list': [style('Vernaccia di San Gimignano', 'Dry white wine', 'white', STILL, VEG, [VSG]), style('Vernaccia di San Gimignano Riserva', 'Dry white wine, aged for at least 11 months and then 3 in bottle', 'white', STILL, VEG, [VSG])],
        'rules': {'min_alcohol': '11.5%; 12.5% for Riserva',
                  'ageing': [RULE('Riserva', 'At least 11 months from 1 January after the harvest, and 3 months in bottle'), RULE('Yield', 'At most 9,000 kg of grapes per hectare')],
                  'note': 'At least 4,000 vines per hectare, on hills up to 500 metres. At most 70 litres of wine from 100 kg of grapes, or 63 hl per hectare. Sugar left in the wine: at most 4 g/L. “Toscana” must stand on the label.' + WATER},
        'max': 63.0, 'density': 4000.0, 'principal': [VSG], 'drop': ['bruni-54', 'malvasia-istriana', 'mueller-thurgau-weiss', 'muscat-a-petits-grains-blancs'],
        'grapes_note': 'At least 85% Vernaccia di San Gimignano. Other white grapes allowed in Tuscany may join up to 15%, with Sauvignon and Riesling at most 10% together. The rule book bans six: Traminer, Moscato Bianco, Müller Thurgau, Malvasia di Candia, Malvasia Istriana and Incrocio Bruni 54.',
        'somm_notes': 'The wine must be bottled in the area. The name Vernaccia is also used for other grapes and wines in Italy.',
    },
    'it-asti': {
        'spec': AS, 'version': '13 March 2026', 'year': DOCG(1967, '9 July 1967', '29 November 1993'),
        'history': ('Asti and Moscato d’Asti became a DOC in 1967 and a DOCG in 1993. The vines cover more than 10,000 hectares of hills in 51 towns and villages. A quarter of them stand on slopes steeper than 30%. The rule book of March 2026 lets sparkling Asti run from bone dry (pas dosé) to sweet, white or rosé.',
                    [(1967, 'Asti becomes a DOC (9 July)'), (1993, 'It becomes a DOCG (29 November)'), (2026, 'The rule book in force is published (March)')]),
        'list': [style('Moscato d’Asti', 'Sweet scented white wine, still or gently fizzy, low in alcohol', 'white', STILL, ASW, [MOS]), style('Moscato d’Asti vendemmia tardiva', 'Sweet white wine from grapes picked late', 'white', STILL, ASW, [MOS]),
                 style('Asti (Asti Spumante)', 'Scented sparkling white wine, from bone dry to sweet', 'white', SPARK, ASW, [MOS]), style('Asti Spumante metodo classico', 'Scented sparkling white wine, fermented again in the bottle', 'white', SPARK, ASW, [MOS]),
                 style('Asti Spumante rosé', 'Scented sparkling rosé wine, from bone dry to sweet', 'rose', SPARK, ASR, [MOS, BRA]), style('Asti Spumante metodo classico rosé', 'Scented sparkling rosé wine, fermented again in the bottle', 'rose', SPARK, ASR, [MOS, BRA])],
        'rules': {'min_alcohol': 'counted with the sugar left in the wine: 11.5% for Asti, 12% for metodo classico, 11% for Moscato d’Asti and 14% for late harvest. Moscato d’Asti holds 4.5 to 6.5% actual alcohol',
                  'ageing': [RULE('Asti', 'At least one month in the making'), RULE('Metodo classico', 'At least 9 months in bottle on the yeast'), RULE('Moscato d’Asti vendemmia tardiva', 'At least one year'), RULE('Yield', 'At most 10,000 kg of Moscato per hectare, and 8,000 of Brachetto')],
                  'note': 'Hillside vineyards only, with at least 4,000 vines per hectare. At most 75 litres of wine from 100 kg of grapes, or 75 hl per hectare; 50 litres for the late harvest. Moscato d’Asti may hold at most 2.5 bar of pressure. Two subzones, Santa Vittoria d’Alba and Strevi, have stricter rules of their own.' + WATER},
        'max': 75.0, 'density': 4000.0, 'principal': [MOS],
        'grapes_note': 'White Asti and Moscato d’Asti are at least 97% Moscato Bianco. Rosé Asti adds 10 to 30% Brachetto.',
        'somm_notes': 'Asti is sparkling; Moscato d’Asti is still or only gently fizzy, sweeter and lower in alcohol. The wine must be bottled in the area.',
        'older': 'The Italian shown is from the older EU document below, which knows only sweet Asti. The rule book in force lets Asti run from bone dry to sweet.',
    },
    'it-conegliano-valdobbiadene-prosecco': {
        'spec': CV, 'version': '12 July 2019', 'year': DOCG(1969, '2 April 1969', '17 July 2009'),
        'history': ('Vines have been grown on these hills since at least the 1500s, planted in rows that follow the slope. Italy’s first school of vine growing and wine making opened at Conegliano in 1876. In the second half of the 1900s Professor De Rosa of Conegliano perfected the tank method for the local grape. The DOC came in 1969 and the DOCG in 2009. Today more than 90% of the wine is sparkling.',
                    [(1876, 'Italy’s first wine school opens at Conegliano'), (1969, 'Conegliano and Valdobbiadene become a DOC (2 April)'), (2009, 'They become a DOCG (17 July)')]),
        'list': [style(f'{CZ} Superiore', 'Sparkling white wine, from very dry to off-dry', 'white', SPARK, CVG, [GLE]), style(f'{CZ} Superiore Rive', 'Sparkling white wine from one named village or hillside, picked by hand', 'white', SPARK, CVG, [GLE]),
                 style('Valdobbiadene Superiore di Cartizze', 'Sparkling white wine from the Cartizze hill, picked by hand', 'white', SPARK, CVG, [GLE]), style(f'{CZ} Superiore sui lieviti', 'Very dry sparkling white wine, fermented again in the bottle and left on its yeast', 'white', SPARK, CVG, [GLE]),
                 style(f'{CZ} frizzante', 'Lightly sparkling white wine', 'white', SEMI, CVG, [GLE]), style(CZ, 'Still white wine, dry to off-dry', 'white', STILL, CVG, [GLE])],
        'rules': {'min_alcohol': '10.5% for still and lightly sparkling wine; 11% for Superiore; 11.5% for Rive and Cartizze',
                  'ageing': [RULE('Sui lieviti', 'At least 90 days in bottle on the yeast'), RULE('Rive', 'Sold from 1 March after the harvest'), RULE('Yield', 'At most 13,500 kg of grapes per hectare, 13,000 for Rive and 12,000 for Cartizze')],
                  'note': 'Hillside vineyards only. Vines planted since June 2007 stand at least 2,500 to the hectare. At most 70 litres of wine from 100 kg of grapes: 94.5 hl per hectare, 91 for Rive and 84 for Cartizze.' + WATER},
        'max': 94.5, 'density': 2500.0, 'principal': [GLE], 'closed': ['Grapes named for a wine but not linked'],
        'grapes_note': 'At least 85% Glera. Verdiso, Bianchetta Trevigiana, Perera and Glera Lunga may make up the rest. Sparkling wine may also take in Pinot Bianco, Pinot Nero, Pinot Grigio or Chardonnay, and all these together stay within 15%.',
        'somm_notes': 'The label may say Conegliano, Valdobbiadene or both. Sparkling wine may run from Extra Brut to Demi-Sec. “Rive” is a local word for steep hillside vineyards.',
    },
    'it-greco-di-tufo': {
        'spec': GR, 'version': '13 October 2020', 'year': DOCG(1970, '26 March 1970', '18 July 2003'),
        'history': ('The vineyards lie along the river Sabato, once the land of the Samnites. Montefusco took a toll on wine in 1592, and in 1704 vines covered 61% of one estate surveyed here. Sulphur mines opened at Tufo in the 1800s, and the sulphur helped to protect the vines from disease. A railway built through the valley became known as the wine railway. The DOC came in 1970 and the DOCG in 2003.',
                    [(1592, 'Montefusco takes a toll on wine'), (1970, 'Greco di Tufo becomes a DOC (26 March)'), (2003, 'It becomes a DOCG (18 July)')]),
        'list': [style('Greco di Tufo', 'Dry white wine', 'white', STILL, GRG, [GRE]), style('Greco di Tufo Riserva', 'Dry white wine, aged for at least a year', 'white', STILL, GRG, [GRE]),
                 style('Greco di Tufo Spumante', 'Dry sparkling white wine, at least 18 months in bottle on its yeast', 'white', SPARK, GRG, [GRE]), style('Greco di Tufo Spumante Riserva', 'Dry sparkling white wine, at least 36 months in bottle on its yeast', 'white', SPARK, GRG, [GRE])],
        'rules': {'min_alcohol': '11.5%; 12% for Riserva and sparkling wine',
                  'ageing': [RULE('Riserva', 'At least 12 months from 1 November of the harvest year'), RULE('Spumante', 'At least 18 months in bottle on the yeast'), RULE('Spumante Riserva', 'At least 36 months in bottle on the yeast'), RULE('Yield', 'At most 10,000 kg of grapes per hectare')],
                  'note': 'Hillside vineyards only, with at least 2,500 vines per hectare. At most 70 litres of wine from 100 kg of grapes, or 70 hl per hectare. The wine must be made in the province of Avellino.' + WATER},
        'max': 70.0, 'density': 2500.0, 'principal': [GRE], 'closed': ['Grape names not linked to a variety'],
        'grapes_note': 'At least 85% Greco. Coda di Volpe may make up the other 15%.',
        'somm_notes': 'Sparkling Greco di Tufo is fermented again in the bottle and runs from Extra Brut to Extra Dry.',
    },
    'it-fiano-di-avellino': {
        'spec': FI, 'version': '3 June 2025', 'year': DOCG(1978, '27 April 1978', '18 July 2003'),
        'history': ('The village of Lapio, 590 metres up, is thought to be the home of the grape, which a writer of 1642 called Apiano. A register of the emperor Frederick II orders Greco and Fiano wine, and King Charles II of Anjou had 1,600 Fiano vines planted at Manfredonia. By 1970 only 17 hectares were planted with Fiano alone. Today there are more than 560. The DOC came in 1978 and the DOCG in 2003.',
                    [(1642, 'A book on Avellino names the grape Apiano'), (1978, 'Fiano di Avellino becomes a DOC (27 April)'), (2003, 'It becomes a DOCG (18 July)'), (2025, 'The EU accepts sparkling Fiano di Avellino (June)')]),
        'list': [style('Fiano di Avellino', 'Dry white wine', 'white', STILL, FIG, [FIA]), style('Fiano di Avellino Riserva', 'Dry white wine, aged for at least a year', 'white', STILL, FIG, [FIA]),
                 style('Fiano di Avellino Spumante', 'Sparkling white wine, at least 18 months in bottle on its yeast', 'white', SPARK, FIG, [FIA]), style('Fiano di Avellino Spumante Riserva', 'Sparkling white wine, at least 36 months in bottle on its yeast', 'white', SPARK, FIG, [FIA])],
        'rules': {'min_alcohol': '11.5%; 12% for Riserva and sparkling wine',
                  'ageing': [RULE('Riserva', 'At least 12 months from 1 November of the harvest year'), RULE('Spumante', 'At least 18 months in bottle on the yeast'), RULE('Spumante Riserva', 'At least 36 months in bottle on the yeast'), RULE('Yield', 'At most 10,000 kg of grapes per hectare')],
                  'note': 'Hillside vineyards only, with at least 2,500 vines per hectare. At most 70 litres of wine from 100 kg of grapes, or 70 hl per hectare.' + WATER},
        'max': 70.0, 'density': 2500.0, 'principal': [FIA], 'kinds': ['Sparkling Wine', 'Wine'],
        'grapes_note': 'At least 85% Fiano. Greco, Coda di Volpe and Trebbiano Toscano may make up the other 15%.',
        'somm_notes': 'The old name Apianum may stand on the label. Sparkling Fiano di Avellino is new since 2025; it is fermented again in the bottle and may be anything from very dry to sweet.',
        'older': 'The figures in the English were checked against this version. The Italian shown is from the older EU document below, which does not have the sparkling wine yet.',
    },
    'it-primitivo-di-manduria': {
        'spec': PR, 'version': '7 March 2014', 'year': (1974, 'DOC created by the decree of 30 October 1974.'),
        'history': ('In the late 1700s Don Filippo Indelicati picked out this grape among the vines of Gioia del Colle. He called it Primitivo because it ripens early. It then spread towards Manduria and the coast near Taranto. The DOC came in 1974.',
                    [(1974, 'Primitivo di Manduria becomes a DOC (30 October)')]),
        'list': [style('Primitivo di Manduria', 'Red wine, dry to off-dry', 'red', STILL, PRG, [PRI]), style('Primitivo di Manduria Riserva', 'Red wine, dry to off-dry, aged for at least two years', 'red', STILL, PRG, [PRI])],
        'rules': {'min_alcohol': '13.5%; 14% for Riserva',
                  'ageing': [RULE('Primitivo di Manduria', 'Sold after 31 March following the harvest'), RULE('Riserva', 'At least 24 months from 1 November of the harvest year, at least 9 of them in wood'), RULE('Yield', 'At most 9,000 kg of grapes per hectare')],
                  'note': 'At least 3,500 vines per hectare, as bushes or on wires. At most 70 litres of wine from 100 kg of grapes, or 63 hl per hectare. Only the first crop of the vine may be used. Sugar left in the wine: at most 18 g/L.' + WATER},
        'max': 63.0, 'density': 3500.0, 'principal': [PRI],
        'grapes_note': 'At least 85% Primitivo. Other red grapes allowed in the provinces of Taranto and Brindisi may make up the rest; the rule book does not name them.',
        'somm_notes': 'The grapes may be dried before pressing. The sweet wine of the same area has a protected name of its own: Primitivo di Manduria Dolce Naturale.',
    },
    'it-marsala': {
        'spec': MA, 'version': '5 August 2026', 'year': (1969, 'DOC created by the decree of 2 April 1969.'),
        'history': ('Wineries were set up at Marsala from the late 1700s, and big walled farmsteads called bagli were built around the town over the last 250 years. Marsala became a DOC in 1969. A law of 1984 set the types that are still used today, from Fine to Vergine. The rule book was last changed in August 2026.',
                    [(1969, 'Marsala becomes a DOC (2 April)'), (1984, 'A national law sets the types of Marsala (28 November)'), (2026, 'The rule book is changed (5 August)')]),
        'list': marsala(),
        'rules': {'min_alcohol': '17.5% for Fine; 18% for all the others',
                  'ageing': [RULE('Fine', 'At least one year; after the first four months it must be in wood'), RULE('Superiore', 'At least two years in wood'), RULE('Superiore Riserva', 'At least four years in wood'), RULE('Vergine or Soleras', 'At least five years in wood'), RULE('Vergine Riserva or Stravecchio', 'At least ten years in wood'), RULE('Sweetness', 'Secco under 40 g/L of sugar, semisecco 40 to 100, dolce over 100'), RULE('Yield', 'At most 10,000 kg of white grapes per hectare, and 9,000 of red')],
                  'note': 'At most 75 litres of base wine from 100 kg of grapes. The vines may be bushes or stand on wires, but not on overhead frames. Amber Marsala must hold at least 1% cooked must; golden and ruby Marsala may hold none. Vergine holds no cooked or concentrated must and less than 4% sugar.' + WATER},
        'max': 75.0, 'density': None, 'principal': [GRI, CAC, CAL, ANS, DAM, PRC, NDA, NEM],
        'grapes_note': 'Golden and amber Marsala come from Grillo, Catarratto, Ansonica (Inzolia) and Damaschino. Ruby Marsala comes from Perricone (Pignatello), Nero d’Avola and Nerello Mascalese, with at most 30% white grapes.',
        'somm_notes': 'Old letters may stand on the label: I.P. (Italia Particolare) on Fine, and S.O.M. (Superiore Old Marsala), G.D. (Garibaldi Dolce) or L.P. (London Particolar) on Superiore. “Vecchio” means at least the ageing of Superiore.',
    },
}
NAMES = {
    'it-asti': ['Moscato d’Asti', 'Asti Spumante'],
    'it-conegliano-valdobbiadene-prosecco': ['Valdobbiadene', 'Cartizze', 'Valdobbiadene Superiore di Cartizze', 'Prosecco Superiore'],
    'it-vino-nobile-di-montepulciano': ['Vino Nobile', 'Nobile di Montepulciano'],
}


def keep():
    """The clear English and the tasting words already on the page stay; both were read again beside the rule books in force."""
    for rid, x in R.items():
        ot = load(f'data/regions/{rid}.json')['official_texts']
        for k in ('wine', 'link'):
            assert ot[k]['translated_by'] == 'editorial', (rid, k)
            x[k] = ot[k]['text']
        s = load(f'data/somm/{rid}.json')
        x.update(body=None, styles={}, summary=None, note=READ(x['version']), tasting=s['wines'], steps=s['ladder'], shares=s.get('shares'))
        x['year'], x['history'], x['principal'] = (*x['year'], [x['spec']]), (*x['history'], [x['spec']]), [i for i, _ in x['principal']]
        if x.get('pieve') and not any('Pieve' in w['wine'] for w in x['shares']):
            x['shares'] = x['shares'] + [{'wine': 'Vino Nobile di Montepulciano menzione "Pieve"', 'grapes': [{'name': 'Sangiovese', 'min': 85, 'role': 'principal'}, {'name': 'Canaiolo, Ciliegiolo, Mammolo and Colorino, alone or together', 'max': 15, 'role': 'complementary'}, {'name': 'Colorino', 'max': 5, 'role': 'complementary'}], 'basis': 'vineyard', 'src': PIEVE}]


PIEVE = "Sangiovese (denominato localmente a Prugnolo gentile): minimo 85%. Possono inoltre concorrere fino ad un massimo del 15%, i seguenti vitigni complementari: Canaiolo nero, Ciliegiolo nero, Mammolo nero, Colorino nero (solo per quest’ultimo max 5%.)"


def drop_grapes(rid, ids):
    """Take grapes that the rule book does not allow off the area's list, off their own pages and out of the web indexes."""
    compact = lambda p, o: (ROOT / p).write_text(json.dumps(o, ensure_ascii=False, separators=(',', ':')))

    def region(d):
        g = d['grapes']
        g['permitted'] = [i for i in g['permitted'] if i not in ids]
        for i in ids:
            g['spec_names'].pop(i, None)
    edit(rid, region)
    web, fam, fac = load('data/web/grapes.json'), load('data/web/families.json'), load('data/web/facets.json')
    for gid in ids:
        p = f'data/grapes/{gid}.json'
        g = load(p)
        if rid in g['regions']:
            g['regions'].remove(rid)
            (ROOT / p).write_text(json.dumps(g, ensure_ascii=False, indent=1))
        web[gid][2] = len(g['regions'])
        for f in fam['families']:
            for m in f['members']:
                if m['id'] == gid and rid in m['regions']:
                    m['regions'].remove(rid)
        if gid in fac[rid]['g']:
            fac[rid]['g'].remove(gid)
    compact('data/web/grapes.json', web)
    compact('data/web/families.json', fam)
    compact('data/web/facets.json', fac)


# older originals that say less than the version in force: said next to the text itself
OLDER = {('it-asti', 'wine'): 'This older text knows only sweet Asti. The rule book in force lets Asti run from bone dry to sweet.',
         ('it-fiano-di-avellino', 'wine'): 'This older text does not have the sparkling wine that the rule book in force allows.'}


def rest(rid, x):
    """What the shared code does not set: the version of the rule book, limits, and the text's own source."""
    spec, day = x['spec'], x['version']

    def region(d):
        d['classification']['spec_version'] = {'text': f'Disciplinare as last changed by the decree of {day}' if rid != 'it-fiano-di-avellino' else 'Disciplinare as last changed by Regulation (EU) 2025/1086 of 3 June 2025', 'year': int([w for w in day.split() if w.strip(',').isdigit() and len(w.strip(',')) == 4][0].strip(',')), 'sources': [spec],
                                               'note': 'The version on the page of the Italian ministry on 24 December 2026.'}
        ru = d['styles']['rules']
        ru.update(max_yield_hl_ha=x['max'], irrigation_source=spec)
        if x['density']:
            ru['min_planting_density_vines_ha'] = x['density']
        if x.get('kinds'):
            d['styles']['eu_categories'] = x['kinds']
        if 'sangiovese' in d['grapes']['spec_names'] and rid == 'it-bolgheri':
            d['grapes']['spec_names']['sangiovese'] = 'Sangiovese'
        gone = {'Wine colour', *x.get('closed', [])}
        d['gaps']['items'] = [i for i in d['gaps']['items'] if i['what'] not in gone]
        note = x.get('older', 'The figures in the English were checked against this version. The Italian shown is from the older EU document below.')
        for t in ('wine', 'link'):
            src = [s for s in d['official_texts'][t]['sources'] if s['url'] != spec['url']]
            d['official_texts'][t]['sources'] = [{**spec, 'note': note}] + src
            d['official_texts'][t]['original_older'] = OLDER.get((rid, t), True)
    edit(rid, region)
    if rid in DATED:
        p = ROOT / f'data/wines/{rid}.json'
        w = json.loads(p.read_text('utf8'))
        w['producers']['selection_note'] = DATED[rid]
        p.write_text(json.dumps(w, ensure_ascii=False, separators=(',', ':')), 'utf8')
    if x.get('drop'):
        drop_grapes(rid, x['drop'])


DATED = {
    'it-greco-di-tufo': 'A selection, not a ranking; each one is named in a Campania Region booklet whose list dates from 2003.',
    'it-fiano-di-avellino': 'A selection, not a ranking; each one is named in a Campania Region booklet whose list dates from 2003.',
    'it-vino-nobile-di-montepulciano': 'A selection, not a ranking; each one is named in the 2024 tasting catalogue of the growers’ consortium.',
    'it-marsala': 'A selection, not a ranking; each one is named in a Sicily Region guide from 2023.',
}


def web():
    ix = load('data/web/somm.json')
    for rid in R:
        flags = ix['regions'][rid]
        assert 't' in flags and 's' in flags, (rid, flags)
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, ns in NAMES.items():
        e = by['region', rid]
        e['n'] += [k for k in (b11.norm(n) for n in ns) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')))


if __name__ == '__main__':
    keep()
    b15.run(R)
    for rid, x in R.items():
        rest(rid, x)
    web()
    print(len(R), 'regions')
