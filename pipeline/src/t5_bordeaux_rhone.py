"""Tier 5-1 (24 Dec 2026): eight Bordeaux areas and Côte-Rôtie, read from the French rule books in force.

Run after t4_france.py and clean_english.py, before build_curated.py. Safe to run again: every value is set, not appended.
Eight of the nine rule books changed between 2023 and 2026. Our EU documents are those of 2011, so the pages now rest on
the texts in the official bulletin of the French Ministry of Agriculture. Saint-Julien alone still has its rule book of 2011.
The wine and land texts come from pipeline/text/clean, where the figures that changed were put right by hand.
"""
import json

import batch8_portugal_greece as b8
import batch11_spain_italy as b11
import batch15_france_italy as b15
from batch9_usa import ROOT, RULE, load
from t3_france import OLD, edit

b8.LANG.update({'fr': 'French'})
style, wine, STILL = b11.style, b11.wine, b11.STILL
ACC = '2026-12-24'
S = lambda url, title, pub, tier='official': {'url': url, 'title': title, 'publisher': pub, 'accessed': ACC, 'tier': tier}
BO = lambda part, uid, name, day: S(f'https://info.agriculture.gouv.fr/{part}/document_administratif-{uid}/telechargement', f'Cahier des charges: {name}, order of {day} (in French)', 'French Ministry of Agriculture, Bulletin officiel')
CV = lambda path, name: S(f'https://www.bordeaux.com/en/{path}/', name, 'Conseil Interprofessionnel du Vin de Bordeaux (bordeaux.com)')

MA_CC = BO('gedei/site/bo-agri', 'e303df21-7cba-4e9b-9c6a-b1d80356019f', 'Margaux', '31 March 2023')
SJ_CC = S('https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/3313', 'Cahier des charges: Saint-Julien, 2011 (in French)', 'INAO / French Ministry of Agriculture, via European Commission eAmbrosia')
SE_CC = BO('boagri', '6284af8e-1e67-4d23-a17d-b90768b8ec97', 'Saint-Estèphe', '27 April 2026')
HM_CC = BO('boagri', 'f1b84e6a-7c8c-4bdb-916f-9cae0b31ba08', 'Haut-Médoc', '31 July 2025')
ME_CC = BO('boagri', '215c7e43-3794-4aea-b062-4ed370573b8c', 'Médoc', '31 July 2025')
ME_OJ = S('https://eur-lex.europa.eu/legal-content/FR/TXT/HTML/?uri=OJ:C_202601140', 'Médoc: approved change to the rule book, single document, Official Journal C/2026/1140, 2 March 2026 (in French)', 'European Union, EUR-Lex')
PL_CC = BO('boagri', 'eafa5b1a-119b-4042-814b-a0a10646c996', 'Pessac-Léognan', '10 December 2024')
GR_CC = BO('boagri', '58781a8e-a41e-41df-a9eb-4b9ca4353e75', 'Graves', '19 September 2025')
SA_CC = BO('boagri', 'eadb5a1d-5cbd-4817-90a8-05163683bb05', 'Sauternes', '25 March 2026')
CR_CC = BO('boagri', 'dceb7462-aee6-4db6-a6f7-a7d5cb91349e', 'Côte Rôtie', '4 July 2024')

MA_CV, SJ_CV, SE_CV = CV('designations/medoc/margaux', 'Margaux'), CV('designations/medoc/saint-julien', 'Saint-Julien'), CV('designations/medoc/saint-estephe', 'Saint-Estèphe')
HM_CV, ME_CV = CV('designations/medoc/haut-medoc', 'Haut-Médoc'), CV('designations/medoc/medoc', 'Médoc')
PL_CV, GR_CV, SA_CV = CV('designations/graves-sauternes/pessac-leognan', 'Pessac-Léognan'), CV('designations/graves-sauternes/graves', 'Graves'), CV('designations/graves-sauternes/sauternes', 'Sauternes')
C1855, CGRAVES, CBOURG = CV('classifications/classifications-1855', 'The 1855 classification'), CV('classifications/graves', 'The Graves classification'), CV('classifications/crus-bourgeois-du-medoc', 'The Crus Bourgeois du Médoc')
SERVE, STYLES = CV('wine-tasting-basics/serve', 'How to serve wine: tips and best practices'), CV('wine-styles', 'Bordeaux wine styles')
CR_VR = S('https://www.vins-rhone.com/en/cotes-du-rhone-cru-aoc-cote-rotie', 'Côte-Rôtie', 'Inter Rhône (Vins Rhône)')

CSV, MER, CFR = ('cabernet-sauvignon', 'Cabernet Sauvignon'), ('merlot-noir', 'Merlot'), ('cabernet-franc', 'Cabernet Franc')
PVE, COT, CAR = ('verdot-petit', 'Petit Verdot'), ('cot', 'Cot'), ('carmenere', 'Carmenère')
SEM, SAU, SGR, MUS = ('semillon', 'Sémillon'), ('sauvignon-blanc', 'Sauvignon'), ('sauvignon-gris', 'Sauvignon Gris'), ('muscadelle', 'Muscadelle')
CAS, ARI, MAR, TOU = ('castets', 'Castets'), ('arinarnoa', 'Arinarnoa'), ('marselan', 'Marselan'), ('touriga-nacional', 'Touriga Nacional')
ALV, LIL, SOG = ('alvarinho', 'Alvarinho'), ('liliorila', 'Liliorila'), ('souvignier-gris', 'Souvignier Gris')
SYR, VIO = ('syrah', 'Syrah'), ('viognier', 'Viognier')
REDS, WHITES = [CSV, MER, CFR, PVE, COT, CAR], [SEM, SAU, SGR, MUS]
SIX = 'Cabernet Sauvignon, Merlot, Cabernet Franc, Petit Verdot, Cot (Malbec) and Carmenère; the rule book sets no share for each'
FOUR = 'Sémillon, Sauvignon Blanc, Sauvignon Gris and Muscadelle; the rule book sets no share for each'
ADAPT = 'at most 5% of an estate’s vines and 10% of a blend'
NEW = lambda day: f'Read from the French rule book in force, set by an order of {day}.'


def ladder(term, alc, release, src, must=None):
    return {'term': term, 'min_natural_alcohol': alc, **({'min_must_weight': {'value': must, 'unit': 'g/l sugar'}} if must else {}), 'release': release, 'src': src}


JUNE = 'from 1 September of the year after the harvest (aged at least until 1 June)'
JUNE_AGE = [RULE('Red', 'Aged at least until 1 June of the year after the harvest, and sold from 1 September')]
APRIL = 'from 15 April of the year after the harvest (aged at least until 31 March)'
RED_MUST = [{'term': 'Merlot: minimum grape sugar', 'value': 189, 'unit': 'g/L sugar'}, {'term': 'Other varieties: minimum grape sugar', 'value': 180, 'unit': 'g/L sugar'}]
ALL = lambda base, top: [{'wine': '', 'wine_en': 'all wines', 'base_hl_ha': base, 'ceiling_hl_ha': top}]
YES, DRY = 'may_be_authorised_D645-5', 'Watering the vines is allowed only in a lasting drought.'

R = {
    'fr-margaux': {
        'spec': MA_CC, 'body': None, 'version': '31 March 2023',
        'year': (1954, 'The protected name was created by a decree of 10 August 1954.', [MA_CC]),
        'history': ('Real wine estates appeared here from the 16th century, owned by great families of Bordeaux. In the 17th century Dutch engineers drained the land, and vines soon covered the gravel hills. A map of about 1760 shows almost the same vineyard as today. In 1855, 21 estates of the area were classed. In 1923 a court in Bordeaux set the first borders of the name, and in 1954 it became a protected name.',
                    [(1760, 'A map shows nearly the vineyard of today (about 1760)'), (1855, '21 estates are classed'), (1923, 'A court in Bordeaux sets the first borders (3 December)'), (1954, 'The AOC is created (10 August)')], [MA_CC, MA_CV]),
        'styles': {'Margaux': 'Dry red wine'}, 'rule': {'Margaux': f'{SIX}. Castets, added to adapt to the climate, may be {ADAPT}'},
        'roles': [('', 'all wines', REDS, [CAS])], 'add': dict([CAS]),
        'rules': {'min_alcohol_pct': 11.0, 'must_weight': RED_MUST, 'ageing': JUNE_AGE,
                  'note': 'Red wine only. At least 7,000 vines per hectare. The usual limit is 57 hl per hectare, and never more than 63 hl. Watering the vines may be authorised. If the must is enriched, total alcohol is at most 13.5%.'},
        'yields': ALL(57.0, 63.0), 'max': 63.0, 'density': 7000.0, 'irrigation': YES,
        'grapes_note': 'Cabernet Sauvignon covers close to 60% of the vines, and Merlot is rarely more than 30% of a blend. The rule book describes this; it is not a rule.',
        'principal': ['cabernet-sauvignon', 'merlot-noir'], 'note': NEW('31 March 2023'), 'summary': None,
        'tasting': [wine('Margaux', 'Red', 'red', 'still', 'intense red', 'fruity, with a certain finesse', 'made to keep for a long time', 'Ils présentent une couleur rouge intense et une excellente aptitude à la garde.')],
        'steps': [ladder('Margaux', 11, JUNE, 'Les vins font l’objet d’un élevage au moins jusqu’au 1er juin de l’année qui suit celle de la récolte. … mis en marché à destination du consommateur à partir du 1er septembre de l’année qui suit celle de la récolte', 180)],
        'somm_notes': 'Merlot grapes need at least 189 g/l of sugar, the other grapes 180.',
    },
    'fr-saint-julien': {
        'spec': SJ_CC, 'body': None, 'version': '6 December 2011',
        'year': (1936, 'The protected name was created by a decree of 14 November 1936 and changed on 27 May 1946.', [SJ_CC]),
        'history': ('The first real vineyards here date from the middle of the 13th century. In the 17th century old lordships passed to rich families of Bordeaux, and by the 18th century vines covered most of the parish. In 1855, nine estates were classed; one was later divided, so there are 11 today. The name became protected in 1936. After a court ruling of 1943, plots in the neighbouring villages were added in 1946.',
                    [(1855, 'Nine estates are classed; there are 11 today'), (1936, 'The AOC is created (14 November)'), (1946, 'The rules change after a court ruling of 1943 (27 May)')], [SJ_CC]),
        'styles': {'Saint-Julien': 'Dry red wine'}, 'rule': {'Saint-Julien': SIX},
        'roles': [('', 'all wines', REDS, [])],
        'rules': {'min_alcohol_pct': 11.0, 'must_weight': RED_MUST, 'ageing': [RULE('Red', 'Aged at least until 1 June of the year after the harvest, bottled from that day at the earliest, and sold from 1 September')],
                  'note': 'Red wine only. At least 7,000 vines per hectare. The usual limit is 57 hl per hectare, and never more than 63 hl. Watering the vines may be authorised. If the must is enriched, total alcohol is at most 13.5%.'},
        'yields': ALL(57.0, 63.0), 'max': 63.0, 'density': 7000.0, 'irrigation': YES,
        'grapes_note': 'Cabernet Sauvignon leads, and Merlot adds roundness and fruit. The rule book describes this; it is not a rule.',
        'principal': ['cabernet-sauvignon', 'merlot-noir'], 'note': OLD, 'summary': None,
        'tasting': [wine('Saint-Julien', 'Red', 'red', 'still', 'very deep colour', 'after long ageing, a very elegant bouquet that is easy to recognise', 'finesse and power together; firm tannins and a remarkable ability to age', 'Les vins de « Saint-Julien » sont de couleur très soutenue. Ces vins allient finesse et puissance notamment grâce à la prédominance du cabernet-sauvignon N.')],
        'steps': [ladder('Saint-Julien', 11, JUNE, 'Les vins font l’objet d’un élevage minimum jusqu’au 1er juin de l’année qui suit la récolte.', 180)],
        'somm_notes': 'Merlot grapes need at least 189 g/l of sugar, the other grapes 180. INAO still lists the rule book of 2011 as the one in force.',
    },
    'fr-saint-estephe': {
        'spec': SE_CC, 'body': None, 'version': '27 April 2026',
        'year': (1936, 'The protected name was created by decree in 1936.', [SE_CC]),
        'history': ('In the 13th century the lord of Calon ran the church district, and the village became known for its “good vines”. In the 17th and 18th centuries the tithe of Saint-Estèphe was the largest in the Médoc. Merchants of Bordeaux aged and sold the wines. The great estates and their houses date from the 19th century. Five were classed in 1855. The name became protected in 1936.',
                    [(1855, 'Five estates are classed'), (1936, 'The AOC is created')], [SE_CC, SE_CV]),
        'styles': {'Saint-Estèphe': 'Dry red wine'}, 'rule': {'Saint-Estèphe': SIX},
        'roles': [('', 'all wines', REDS, [])],
        'rules': {'min_alcohol_pct': 11.0, 'must_weight': RED_MUST, 'ageing': [RULE('Red', 'Aged at least until 1 June of the year after the harvest, bottled from that day at the earliest, and sold from 1 September')],
                  'note': 'Red wine only. At least 7,000 vines per hectare. The usual limit is 57 hl per hectare, and never more than 63 hl. Watering the vines may be authorised. If the must is enriched, total alcohol is at most 13.5%.'},
        'yields': ALL(57.0, 63.0), 'max': 63.0, 'density': 7000.0, 'irrigation': YES,
        'grapes_note': 'Cabernet Sauvignon leads most blends, and Merlot suits the limestone in the west of the village. The rule book describes this; it is not a rule.',
        'principal': ['cabernet-sauvignon', 'merlot-noir'], 'note': NEW('27 April 2026'), 'summary': None,
        'tasting': [wine('Saint-Estèphe', 'Red', 'red', 'still', 'intense red', 'spice, with red fruit from Merlot', 'full-bodied and powerful; several years of ageing bring roundness, fruit and finesse', 'Les vins sont de couleur rouge intense. … Ces vins corsés et puissants nécessitent un vieillissement de plusieurs années qui apporte rondeur, fruité et finesse.')],
        'steps': [ladder('Saint-Estèphe', 11, JUNE, 'Le conditionnement est réalisé au plus tôt le 1er juin', 180)],
        'somm_notes': 'Merlot grapes need at least 189 g/l of sugar, the other grapes 180.',
    },
    'fr-haut-medoc': {
        'spec': HM_CC, 'body': None, 'version': '31 July 2025',
        'year': (1936, 'The protected name was created by a decree of 14 November 1936.', [HM_CC]),
        'history': ('In the 15th century vines grew along the river road and an old Roman road. In the 16th century noble families of Bordeaux built the first estates, the start of the wine château. In the 18th century the success of the “New French Clarets” in London led growers to clear heathland and plant the gravel. The name became protected in 1936. The hard frost of February 1956 emptied some places for good.',
                    [(1936, 'The AOC is created (14 November)'), (1956, 'Hard frost in February; some places are given up')], [HM_CC, HM_CV]),
        'styles': {'Haut-Médoc': 'Dry red wine'}, 'rule': {'Haut-Médoc': f'{SIX}. Arinarnoa, Castets, Marselan and Touriga Nacional, added to adapt to the climate, may be {ADAPT}'},
        'roles': [('', 'all wines', REDS, [ARI, CAS, MAR, TOU])], 'add': dict([ARI, CAS, MAR, TOU]),
        'rules': {'min_alcohol_pct': 11.0, 'must_weight': RED_MUST, 'ageing': [RULE('Red', 'Aged at least until 31 March of the year after the harvest, bottled from 1 April, and sold from 15 April')],
                  'note': 'Red wine only. At least 6,500 vines per hectare. The usual limit is 55 hl per hectare, and never more than 65 hl. If the must is enriched, total alcohol is at most 13.5%.'},
        'yields': ALL(55.0, 65.0), 'max': 65.0, 'density': 6500.0,
        'grapes_note': 'Cabernet Sauvignon often leads the blend, and Merlot adds roundness and red fruit. The rule book describes this; it is not a rule.',
        'principal': ['cabernet-sauvignon', 'merlot-noir'], 'note': NEW('31 July 2025'), 'summary': None,
        'tasting': [wine('Haut-Médoc', 'Red', 'red', 'still', 'intense colour', 'red fruit from Merlot', 'tannic; Merlot brings roundness and suppleness; ages very well', 'Les vins sont de couleur intense, tanniques … Le cépage merlot N apporte aux vins rondeur, souplesse et des arômes de fruits rouges. … Ainsi les vins du « Haut-Médoc » présentent d’excellentes aptitudes au vieillissement.')],
        'steps': [ladder('Haut-Médoc', 11, APRIL, 'élevage au moins jusqu’au 31 mars … mis en marché … à partir du 15 avril de l’année qui suit celle de la récolte', 180)],
        'somm_notes': 'Merlot grapes need at least 189 g/l of sugar, the other grapes 180.',
    },
    'fr-medoc': {
        'spec': ME_CC, 'body': None, 'version': '31 July 2025',
        'year': (1936, 'The protected name was created by a decree of 14 November 1936, for red wine. White wine is now covered too.', [ME_CC]),
        'history': ('The Médulli, the people who gave the region its name, knew Roman wine. In the 17th century the marshes along the Gironde were drained, and vines spread. After the terrible winter of 1709 growers replanted with small-berried grapes such as Cabernet Sauvignon, Merlot and Petit Verdot. The red wine got its protected name in 1936. The rule book of 2025 covers white wine as well.',
                    [(1709, 'A hard winter; growers replant with small-berried grapes'), (1936, 'The AOC is created for red wine (14 November)'), (2025, 'The rule book in force covers red and white wine (31 July)')], [ME_CC, ME_CV]),
        'styles': {'Médoc rouge': 'Dry red wine', 'Médoc blanc': 'Dry white wine, partly aged in wood'},
        'list': [style('Médoc rouge', 'Dry red wine', 'red', STILL, f'{SIX}. Arinarnoa, Castets, Marselan and Touriga Nacional, added to adapt to the climate, may be {ADAPT}', REDS),
                 style('Médoc blanc', 'Dry white wine, partly aged in wood', 'white', STILL, 'Sémillon, Sauvignon Blanc, Sauvignon Gris and Muscadelle. Alvarinho, Floréal, Liliorila, Sauvignac and Souvignier Gris are allowed to adapt to the climate', WHITES)],
        'roles': [('rouge', 'red', REDS, [ARI, CAS, MAR, TOU]), ('blanc', 'white', WHITES, [ALV, LIL, SOG])],
        'add': dict([ARI, CAS, MAR, TOU, SEM, SAU, SGR, MUS, ALV, LIL, SOG]),
        'rules': {'min_alcohol_pct': 11.0, 'ageing': [RULE('Red', 'Aged at least until 31 March of the year after the harvest, and sold from 15 April'),
                                                      RULE('White', 'Aged until 31 March of the year after the harvest, at least 30% of it in wood for three months or more, and sold from 15 April')],
                  'note': 'Red and dry white wine. At least 5,000 vines per hectare. The usual limit is 55 hl per hectare, and never more than 65 hl. If the must is enriched, total alcohol is at most 13.5% for reds and 13% for whites.'},
        'yields': ALL(55.0, 65.0), 'max': 65.0, 'density': 5000.0,
        'grapes_note': 'The reds are built mainly on Cabernet Sauvignon, with Merlot. The rule book describes this; it is not a rule.',
        'principal': ['cabernet-sauvignon', 'merlot-noir'], 'note': NEW('31 July 2025'),
        'summary': 'Tannic, deeply coloured reds built mainly on Cabernet Sauvignon, with spice, and red fruit and roundness from Merlot. Fresh, mineral, golden whites with exotic fruit and a long finish.',
        'tasting': [wine('Médoc rouge', 'Red', 'red', 'still', 'intense colour', 'spice from Cabernet Sauvignon, red fruit from Merlot', 'tannic; Merlot brings roundness and suppleness', 'Les vins rouges, tanniques, d’une couleur intense sont principalement structurés à partir du cabernet-sauvignon N'),
                    wine('Médoc blanc', 'White, dry', 'white', 'still', 'golden', 'exotic fruit; citrus from Sauvignon, acacia and apricot from Sémillon', 'fresh and mineral, well balanced and round, with a long finish', 'Les vins blancs, frais et minéraux, de couleur or possèdent un bel équilibre et une rondeur … ont des arômes de fruits exotiques et une belle longueur en bouche')],
        'steps': [ladder('Médoc (red)', 11, APRIL, 'élevage au moins jusqu’au 31 mars'), ladder('Médoc (white)', 11, APRIL, 'élevage au moins jusqu’au 31 mars')],
        'somm_notes': 'The whites are new to this name. At least 30% of each white must be aged in wood for three months or more.',
    },
    'fr-pessac-leognan': {
        'spec': PL_CC, 'body': None, 'version': '10 December 2024',
        'year': (1987, 'The protected name was created by a decree of 9 September 1987, from the northern part of Graves.', [PL_CC]),
        'history': ('Vines have grown around the port of Bordeaux for about 2,000 years. The marriage of Eleanor of Aquitaine to the future king of England in 1152 opened a great market. Between 1531 and 1551 Jean de Pontac put together the estate of Haut-Brion, plot by plot. In the 20th century the growing city took more than 3,000 hectares of vines. A group of young growers then fought for a name of their own, and got it in 1987.',
                    [(1152, 'Eleanor of Aquitaine marries the future king of England'), (1531, 'Jean de Pontac starts to build the Haut-Brion estate'), (1987, 'The AOC is created (9 September)')], [PL_CC, PL_CV]),
        'styles': {'Pessac-Léognan rouge': 'Dry red wine', 'Pessac-Léognan blanc': 'Dry white wine'},
        'rule': {'Pessac-Léognan rouge': SIX, 'Pessac-Léognan blanc': FOUR},
        'roles': [('rouge', 'red', REDS, []), ('blanc', 'white', WHITES, [])],
        'rules': {'min_alcohol_pct': 11.0, 'must_weight': RED_MUST, 'ageing': [RULE('Red', 'Aged at least until 15 September of the year after the harvest, and sold from 1 October'), RULE('White', 'Aged at least until 15 March of the year after the harvest, and sold from 30 March')],
                  'note': f'Red and dry white wine. At least 6,500 vines per hectare. The usual limit is 54 hl per hectare, and never more than 60 hl. {DRY} If the must is enriched, total alcohol is at most 13.5% for reds and 13% for whites.'},
        'yields': ALL(54.0, 60.0), 'max': 60.0, 'density': 6500.0, 'irrigation': 'drought only',
        'grapes_note': 'The reds come mainly from Cabernet Sauvignon, the whites mainly from Sauvignon Blanc and Sémillon. The rule book describes this; it is not a rule.',
        'principal': ['cabernet-sauvignon', 'sauvignon-blanc', 'semillon'], 'note': NEW('10 December 2024'), 'summary': None,
        'tasting': [wine('Pessac-Léognan rouge', 'Red', 'red', 'still', 'very deeply coloured', 'blackcurrant, turning to smoke, spice, leather and prune with age', 'firm in tannin; can age for very many years', 'Les vins rouges sont issus majoritairement du cépage cabernet-sauvignon N … des vins très colorés, de forte structure tannique, pouvant vieillir de très longues années.'),
                    wine('Pessac-Léognan blanc', 'White, dry', 'white', 'still', 'pale straw yellow when young, slowly turning gold', 'complex; with age, lime blossom and broom', 'fruity, juicy and lively; rounder and longer in very ripe years', 'Les vins blancs secs, issus majoritairement des cépages sauvignon B et sémillon B')],
        'steps': [ladder('Pessac-Léognan (red)', 11, 'from 1 October of the year after the harvest (aged at least until 15 September)', 'Les vins présentent un titre alcoométrique volumique naturel minimum de 11 %.', 180),
                  ladder('Pessac-Léognan (white)', 11, 'from 30 March of the year after the harvest (aged at least until 15 March)', 'Les vins présentent un titre alcoométrique volumique naturel minimum de 11 %.', 178)],
        'somm_notes': 'Merlot grapes need at least 189 g/l of sugar, the other red grapes 180. White grapes need 178 to 187 g/l, by variety.',
    },
    'fr-graves': {
        'spec': GR_CC, 'body': None, 'version': '19 September 2025',
        'year': (1937, 'The protected name was created by a decree of 4 March 1937.', [GR_CC]),
        'history': ('Finds of wine jars date the first vines to about the year 40. In the Middle Ages vines grew inside the city of Bordeaux and around it. The marriage of Eleanor of Aquitaine to the future king of England in 1152 brought wealth. From the 16th to the 18th century “vins de Graves” meant the best wine of Bordeaux. The name became protected in 1937. The sweet whites were long sold as Graves Supérieures; the rule book of 2025 covers them under Graves.',
                    [(1152, 'Eleanor of Aquitaine marries the future king of England'), (1937, 'The AOC is created (4 March)'), (2025, 'The rule book in force covers the sweet white wines too (19 September)')], [GR_CC, GR_CV]),
        'styles': {'Graves rouge': 'Dry red wine', 'Graves blanc sec': 'Dry white wine', 'Graves blanc avec sucres résiduels': 'Sweet white wine from overripe grapes'},
        'list': [style('Graves rouge', 'Dry red wine', 'red', STILL, SIX, REDS), style('Graves blanc sec', 'Dry white wine', 'white', STILL, FOUR, WHITES),
                 style('Graves blanc avec sucres résiduels', 'Sweet white wine from overripe grapes', 'white', ['still', 'sweet'], FOUR, WHITES)],
        'roles': [('rouge', 'red', REDS, []), ('blanc', 'white', WHITES, [])],
        'rules': {'min_alcohol': '11% for reds, 10.5% for dry whites, 13.5% for sweet whites (at least 12% of it actual alcohol)',
                  'must_weight': [{'term': 'Red: minimum grape sugar', 'value': 180, 'unit': 'g/L sugar'}, {'term': 'Sweet white: minimum grape sugar', 'value': 221, 'unit': 'g/L sugar'}],
                  'ageing': [RULE('Red', 'Aged at least until 15 April of the year after the harvest, and sold from 1 May'), RULE('Sweet white', 'Aged at least until 15 January of the year after the harvest, and sold from 31 January')],
                  'note': f'At least 5,000 vines per hectare. {DRY} That applies to reds and dry whites. Sweet whites hold more than 34 g/L of sugar. Their labels may say Graves Supérieures until the harvest of 2028.'},
        'yields': [{'wine': 'rouge', 'wine_en': 'red', 'base_hl_ha': 55.0, 'ceiling_hl_ha': 65.0}, {'wine': 'blanc sec', 'wine_en': 'dry white', 'base_hl_ha': 58.0, 'ceiling_hl_ha': 68.0}, {'wine': 'blanc avec sucres résiduels', 'wine_en': 'sweet white', 'base_hl_ha': 40.0, 'ceiling_hl_ha': 48.0}],
        'max': 68.0, 'density': 5000.0, 'irrigation': 'drought only',
        'grapes_note': 'The reds balance Cabernet Sauvignon and Merlot; the whites are built on Sémillon. The rule book describes this; it is not a rule.',
        'principal': ['cabernet-sauvignon', 'merlot-noir', 'semillon'], 'note': NEW('19 September 2025'),
        'summary': 'Elegant, structured reds with red fruit, spice and toast in youth, at their peak at 5 to 10 years. Elegant, fleshy dry whites with flowers and citrus. Round, golden sweet whites with candied fruit.',
        'tasting': [wine('Graves rouge', 'Red', 'red', 'still', None, 'red fruit with spice and toast when young; fine smoky notes with age', 'elegant and structured; at its peak between 5 and 10 years', 'Les vins rouges sont issus d’un encépagement équilibré, où le cépage cabernet sauvignon N apporte arômes et structure'),
                    wine('Graves blanc sec', 'White, dry', 'white', 'still', None, 'flowers; citrus when Sauvignon and Muscadelle are in the blend', 'elegant and fleshy, but fresh', 'Les vins blancs secs sont élégants et charnus. Elaborés à partir du cépage sémillon B, ils développent généralement des notes florales'),
                    wine('Graves blanc avec sucres résiduels', 'White, sweet', 'white', 'sweet', 'golden', 'candied fruit', 'round and full; good young, or after a few years', 'Il offre des vins ronds, amples, de couleur or, aux arômes de fruits confits.')],
        'steps': [ladder('Graves (red)', 11, 'from 1 May of the year after the harvest (aged at least until 15 April)', 'Les vins rouges sont issus d’un encépagement équilibré', 180),
                  {k: v for k, v in ladder('Graves (dry white)', 10.5, None, 'Les vins blancs secs sont élégants et charnus.', 170).items() if v},
                  ladder('Graves (sweet white)', 13.5, 'from 31 January of the year after the harvest (aged at least until 15 January)', 'Les vins blancs avec sucres résiduels proviennent de raisins récoltés à surmaturation', 221)],
        'somm_notes': 'The rule book gives dry whites no first date of sale of their own.',
    },
    'fr-sauternes': {
        'spec': SA_CC, 'body': None, 'version': '25 March 2026',
        'year': (1936, 'The protected name was created by a decree of 30 September 1936.', [SA_CC]),
        'history': ('Vines are recorded here from the Middle Ages. In the late 16th and the 17th century trade by sea grew, and Barsac built the name of the area. In 1741 the king’s official for the province wrote that growers waited until the grapes were almost rotten and picked in several passes. In 1855, 27 estates were classed, the only white wines of the Gironde on the list. The decree of 1936 made the picking in several passes a rule.',
                    [(1741, 'Late picking in several passes is described'), (1855, '27 estates of the area are classed'), (1936, 'The AOC is created (30 September)')], [SA_CC, C1855]),
        'styles': {'Sauternes': 'Sweet white wine, from grapes with noble rot'}, 'rule': {'Sauternes': FOUR},
        'roles': [('', 'all wines', WHITES, [])],
        'rules': {'min_alcohol': '15% natural alcohol, of which at least 12% actual alcohol', 'must_weight': [{'term': 'Minimum grape sugar', 'value': 221, 'unit': 'g/L sugar'}],
                  'ageing': [RULE('Sweet white', 'Aged at least until 15 March of the year after the harvest, and sold from 1 April')],
                  'note': 'Picked by hand in several passes through the vines. At least 45 g/L of sugar in the wine. At least 6,500 vines per hectare. The usual limit is 25 hl per hectare, and never more than 28 hl.'},
        'yields': ALL(25.0, 28.0), 'max': 28.0, 'density': 6500.0,
        'grapes_note': 'Four grapes are allowed, and the rule book sets no share for each.',
        'note': NEW('25 March 2026'), 'summary': None,
        'tasting': [wine('Sauternes', 'White, sweet', 'white', 'sweet', 'golden, turning amber with age', 'flowers and fruit when young; toast, candied fruit, citrus and honey with age', 'rich and smooth; keeps for several decades, and is very good as soon as it is bottled', 'Les vins d’appellation d’origine contrôlée « Sauternes » sont des vins blancs tranquilles avec sucres résiduels. … excellents dès leur mise en bouteille')],
        'steps': [ladder('Sauternes', 15, 'from 1 April of the year after the harvest (aged at least until 15 March)', 'Les vins sont issus de raisins récoltés manuellement par tries successives. … à partir du 1er avril de l’année qui suit celle de la récolte', 221)],
        'somm_notes': 'Barsac may be sold under its own name or as Sauternes.',
    },
    'fr-cote-rotie': {
        'spec': CR_CC, 'body': None, 'version': '4 July 2024',
        'year': (1940, 'The protected name was created by a decree of 18 October 1940, for two villages. Saint-Cyr-sur-Rhône was added on 21 December 1966.', [CR_CC]),
        'history': ('These vines are probably among the oldest in the Rhône valley. A Roman mosaic found at Saint-Romain-en-Gal, next door, shows the harvest. In the 17th century the wine went to Paris along the Loire, to avoid the high taxes of Lyon and Mâcon. Phylloxera, war and factory jobs then almost ended the vineyard: about 60 hectares were left in 1960. It was brought back from the 1960s on, and had 342 hectares in 2025.',
                    [(1940, 'The AOC is created (18 October)'), (1960, 'Only about 60 hectares of vines are left'), (1966, 'Saint-Cyr-sur-Rhône joins (21 December)')], [CR_CC, CR_VR]),
        'styles': {'Côte Rôtie': 'Dry red wine'}, 'rule': {'Côte Rôtie': 'At least 80% Syrah. Viognier may be planted among it, up to 20% of the vines'},
        'roles': [('', 'all wines', [SYR], [VIO])],
        'rules': {'min_alcohol_pct': 10.5, 'must_weight': [{'term': 'Minimum grape sugar', 'value': 171, 'unit': 'g/L sugar'}],
                  'note': 'Red wine only, picked by hand. At least 6,000 vines per hectare. The usual limit is 40 hl per hectare, and never more than 46 hl. Pieces of wood may not be used in the winemaking.'},
        'yields': ALL(40.0, 46.0), 'max': 46.0, 'density': 6000.0,
        'grapes_note': 'Syrah leads by rule. A little white Viognier may grow among it and is made into wine together with it.',
        'principal': ['syrah'], 'note': NEW('4 July 2024'), 'summary': None,
        'tasting': [wine('Côte Rôtie', 'Red', 'red', 'still', 'dark, almost black, turning to garnet with time', 'black fruit and spice, sometimes violet from Viognier; with age, toast, coffee, cocoa and cooked fruit', 'silky tannins, rounder when Viognier is in the blend', 'Leur robe sombre, presque noire, caractéristique du cépage syrah N, évolue dans le temps vers des nuances grenat.')],
        'shares': [{'wine': 'all wines', 'grapes': [{'name': 'Syrah', 'min': 80, 'role': 'principal'}, {'name': 'Viognier', 'max': 20, 'role': 'accessory'}], 'basis': 'vineyard',
                    'src': 'La proportion du cépage syrah N est supérieure ou égale à 80% de l’encépagement de l’exploitation'}],
        'steps': [{'term': 'Côte Rôtie', 'min_natural_alcohol': 10.5, 'min_must_weight': {'value': 171, 'unit': 'g/l sugar'}, 'src': 'Les vins sont issus de raisins récoltés manuellement.'}],
        'somm_notes': 'The rule book states no shortest ageing and no first date of sale of its own.',
    },
}
# older originals that say less than the version in force: said next to the text itself
OLDER = {('fr-graves', 'wine'): 'This older text knows only red and dry white Graves. The rule book in force, set by an order of 19 September 2025, also has sweet white.'}
PASSED = {'fr-medoc': ('white',), 'fr-graves': ('sweet',)}   # style pages these areas now belong to
NAMES = {'fr-medoc': ['medoc rouge', 'medoc blanc'], 'fr-graves': ['graves rouge', 'graves blanc'], 'fr-pessac-leognan': ['pessac leognan', 'pessac leognan blanc', 'pessac leognan rouge'],
         'fr-cote-rotie': ['cote rotie', 'cote rotie rouge'], 'fr-saint-estephe': ['saint estephe'], 'fr-saint-julien': ['saint julien'], 'fr-haut-medoc': ['haut medoc']}


def keep():
    """The clear English already on the page stays; it is changed in pipeline/text/clean."""
    for rid, x in R.items():
        ot = load(f'data/regions/{rid}.json')['official_texts']
        for k in ('wine', 'link'):
            assert ot[k]['translated_by'] == 'editorial', (rid, k)
            x[k] = ot[k]['text']


def rest(rid, x):
    """What the shared code does not set: the version of the rule book, limits, grape parts without a rank, and the text's own source."""
    spec, day = x['spec'], x['version']
    fresh = spec is not SJ_CC

    def region(d):
        d['classification']['spec_version'] = {'text': f'Cahier des charges set by an order of {day}' if fresh else 'Cahier des charges set by decree n° 2011-1624 of 2011', 'year': int(day[-4:]), 'sources': [spec],
                                               'note': 'Published in the official bulletin of the French Ministry of Agriculture; checked on 24 December 2026.' if fresh else 'INAO still listed this version on 24 December 2026.'}
        ru = d['styles']['rules']
        for k in ('irrigation', 'irrigation_rule', 'irrigation_source'):
            ru.pop(k, None)
        ru.update(max_yield_hl_ha=x['max'], min_planting_density_vines_ha=x['density'], yields=x['yields'], yields_source={**spec, 'note': f'Version of {day}.'})
        if x.get('irrigation') == YES:
            ru.update(irrigation='allowed', irrigation_rule=YES, irrigation_source=spec)
        if rid != 'fr-cote-rotie':   # the rule book lists the grapes without giving any of them a rank
            for r in d['grapes']['roles']:
                if 'principal' in r:
                    r['other'] = r.pop('principal')
        if fresh:
            for t in ('wine', 'link'):
                src = [s for s in d['official_texts'][t]['sources'] if s['url'] != spec['url']]
                d['official_texts'][t]['sources'] = [{**spec, 'note': 'Figures in the English that changed were put right from this version. The French shown is from the older EU document below.'}] + src
                d['official_texts'][t]['original_older'] = OLDER.get((rid, t), True)
        if rid == 'fr-medoc':   # the EU notice of 2026 holds the description in force, white wine included
            w = d['official_texts']['wine']
            w['original'] = (ROOT / 'pipeline/text/official/fr-medoc_wine_C_202601140.fr.txt').read_text('utf8').strip()
            w['sources'] = [{**ME_OJ, 'note': 'Summed up in English for this atlas from this text; the original is shown alongside.'}, spec]
            w.pop('cut_short', None)
            w.pop('original_older', None)
    edit(rid, region)


def web():
    ix = load('data/web/somm.json')
    for rid in R:
        if 't' not in ix['regions'][rid]:
            ix['regions'][rid] = 't' + ix['regions'][rid]
            ix['counts']['tasting'] += 1
        has, flags = bool(load(f'data/somm/{rid}.json').get('shares')), ix['regions'][rid]
        if has != ('s' in flags):
            ix['regions'][rid] = 'ts' + flags[1:] if has else flags.replace('s', '')
            ix['counts']['shares'] += 1 if has else -1
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, ns in NAMES.items():
        e = by['region', rid]
        e['n'] += [k for k in (b11.norm(n) for n in ns) if k not in e['n']]
    y = load('data/web/styles.json')
    for rid, keys in PASSED.items():
        for st in y['styles']:
            if st['key'] in keys:
                st['ids'] = sorted({*st['ids'], rid})
    f = load('data/web/facets.json')
    f['fr-medoc']['sk'] = ['black', 'grey/pink', 'white']
    for name, o in (('somm', ix), ('search', s), ('styles', y), ('facets', f)):
        (ROOT / f'data/web/{name}.json').write_text(json.dumps(o, ensure_ascii=False, separators=(',', ':')))


if __name__ == '__main__':
    keep()
    shares = load('data/regions/fr-cote-rotie.json')['grapes'].get('proportion_rules')
    b15.run(R)
    if shares:
        edit('fr-cote-rotie', lambda d: d['grapes'].update(proportion_rules=shares))
    for rid, x in R.items():
        rest(rid, x)
    edit('fr-graves', lambda d: d['producers'].update(note='From the growers’ own site and its open-days guide of 2021. No newer guide was found; a newer list may differ.'), 'wines')
    web()
    print(len(R), 'regions')
