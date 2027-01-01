"""Tier 13, Final Closing Group — Middle East & Levant Unregulated Wine Areas,
group 213 (1 Jan 2027): +13 curated guides (2,569 curated total; ALL COUNTRIES 100% COMPLETE).

Covers the final 13 unregulated wine-growing areas and producer sites across 6 countries:
  - Egypt (3): Alexandria hinterland, Beni Hasan (Nile valley), Luxor
  - Iraq (1): Shaqlawa
  - Jordan (3): Jerash, Madaba, Mafraq
  - Lebanon (3): Batroun, Jezzine, Mount Lebanon
  - Palestine (2): Cremisan (Beit Jala), Taybeh
  - Syria (1): Jebel Ansariyeh (Bargylus)

None of these six countries has a statutory wine appellation or GI law. Every page states the
regulatory position plainly, relies strictly on official (OIV) or clearly named scholarly/reliable
sources, and leaves unstated tasting notes, pairings, and statutory rules honestly marked as not
available rather than inventing or padding.

Run before build_curated.py. Safe to run again: idempotent.
"""
import json

from batch9_usa import ROOT
import batch11_spain_italy as b11

ACC = '2027-01-01'


def _s(url, title, publisher, tier='reliable'):
    return {'url': url, 'title': title, 'publisher': publisher, 'accessed': ACC, 'tier': tier}


OIV = _s(
    'https://www.oiv.int/what-we-do/data-discovery-report',
    'OIV Statistical Database (world vitivinicultural data)',
    'International Organisation of Vine and Wine (OIV)',
    'official',
)
WP_EG = _s('https://en.wikipedia.org/wiki/Egyptian_wine', 'Egyptian wine', 'Wikipedia (CC BY-SA 4.0)', 'reliable')
VOA_IQ = _s(
    'https://www.voanews.com/a/meet-kurdistan-s-queen-of-winemaking-/7031217.html',
    'Meet Kurdistan’s Queen of Winemaking (2 April 2023)',
    'Voice of America (VOA)',
    'reliable',
)
WP_JO = _s('https://en.wikipedia.org/wiki/Jordanian_wine', 'Jordanian wine', 'Wikipedia (CC BY-SA 4.0)', 'reliable')
WP_ZUMOT = _s('https://en.wikipedia.org/wiki/Zumot_Winery', 'Zumot Winery', 'Wikipedia (CC BY-SA 4.0)', 'reliable')
TOI_JO = _s(
    'https://www.timesofisrael.com/from-bible-to-revival-meet-jordans-desert-winemakers/',
    'From Bible to revival: Meet Jordan’s desert winemakers',
    'The Times of Israel',
    'reliable',
)
WP_LB = _s('https://en.wikipedia.org/wiki/Lebanese_wine', 'Lebanese wine', 'Wikipedia (CC BY-SA 4.0)', 'reliable')
HAL_LB = _s(
    'https://shs.hal.science/halshs-00759834v1/document',
    'Aux origines de la viticulture méditerranéenne : le vignoble du Mont Liban (R. Harfouche, 2012, in French)',
    'HAL open archive (CNRS)',
    'scholarly',
)
LAW216_LB = _s(
    'https://www.fao.org/faolex/en/documents/LEX-FAOC155512/law-no-216-2000-on-the-production-manufacture-sale-and-impor-lbn-2000',
    'Law No. 216/2000 on the production, manufacture, sale and import of wine (29 May 2000)',
    'Republic of Lebanon (via FAOLEX, FAO)',
    tier='official',
)
EC_EG_GI = _s(
    'https://intellectual-property-helpdesk.ec.europa.eu/document/download/c7b97359-deac-45cc-abc4-6eda5174d11a_en?filename=IP%20Country%20Fiche_EGYPT_.pdf',
    'IP Country Fiche: Egypt (Geographical Indications)',
    'European IP Helpdesk, European Commission',
    tier='official',
)
WIPO_EG_82 = _s(
    'https://www.wipo.int/wipolex/en/text/538384',
    'Law No. 82 of 2002 on the Protection of Intellectual Property Rights',
    'World Intellectual Property Organization (WIPO Lex)',
    tier='official',
)
BOELL_PS = _s(
    'https://ps.boell.org/en/2021/08/21/wine-palestine',
    'Wine in Palestine (21 August 2021)',
    'Heinrich Böll Stiftung (Palestine & Jordan)',
    'reliable',
)
DEC_PS = _s(
    'https://www.decanter.com/wine/mediterranean/from-galilee-to-bethlehem-the-palestinian-winemakers-preserving-ancient-roots/',
    'From Galilee to Bethlehem: The Palestinian winemakers preserving ancient roots (24 December 2026)',
    'Decanter',
    'reliable',
)
WP_PS = _s('https://en.wikipedia.org/wiki/Palestinian_wine', 'Palestinian wine', 'Wikipedia (CC BY-SA 4.0)', 'reliable')
WP_SY = _s('https://en.wikipedia.org/wiki/Domaine_de_Bargylus', 'Domaine de Bargylus', 'Wikipedia (CC BY-SA 4.0)', 'reliable')
DEC_SY = _s(
    'https://www.decanter.com/wine-news/first-syrian-wine-in-uk-32134/',
    'First Syrian wine to hit UK (12 March 2012)',
    'Decanter',
    'reliable',
)


LEVANT = [
    # ---- EGYPT (3) ----
    {
        'id': 'eg-alexandria',
        'disp': 'Alexandria hinterland',
        'wine': 'Alexandria hinterland (Unregulated Egyptian Wine Area)',
        'colour': 'Red, white and rosé',
        'grape': 'Not legally specified (commercial vineyards)',
        'taste': 'Not available: no checked official or reliable source publishes a standardised regional tasting profile for Alexandria hinterland wines.',
        'style': (
            'Unregulated wine-growing area in northern Egypt with no statutory wine styles, yield limits, or '
            'appellation rules. Modern commercial production around Alexandria and the western Nile Delta relies '
            'on drip-irrigated vineyards established to supply Egypt’s domestic and hospitality wine market.'
        ),
        'grapes': (
            'No legally required or restricted grape list exists (Egypt has no protected wine name or wine '
            'appellation register). Checked secondary sources do not publish an official vineyard-by-variety '
            'breakdown for the Alexandria hinterland.'
        ),
        'levels': (
            'Egypt has no protected wine name: Egypt’s first geographical indications covered Matrouh figs, '
            'olives (Matrouh olive oil), and a table grape (black Barrani grapes), not wine. The Alexandria '
            'hinterland is shown as an honest unregulated wine-growing area with no protected designation claimed.'
        ),
        'area': (
            'Approximate vineyard area in the hinterland of Alexandria and the western Nile Delta, northern Egypt '
            '(arid Mediterranean-influenced climate requiring drip irrigation since the Aswan High Dam ended '
            'annual Nile flooding in 1970).'
        ),
        'year': None,
        'year_note': 'Egypt has no protected wine name (its first GIs covered Matrouh figs, olives, and a table grape, not wine); commercial viticulture near Alexandria developed in the late 19th and 20th centuries (Gianaclis Vineyards).',
        'hist': (
            'Ancient Egyptian winemaking in the Nile Delta dates to roughly 3000 BC. Modern commercial viticulture '
            'in the Alexandria hinterland grew around Gianaclis Vineyards. Egypt has no protected wine name: its '
            'first geographical indications covered Matrouh figs, olives, and a table grape, not wine.'
        ),
        'dates': [
            {'year': 1970, 'event': 'Completion of the Aswan High Dam ended annual Nile flooding, shifting vineyards to drip irrigation'},
        ],
        'srcs': [EC_EG_GI, WIPO_EG_82, OIV, WP_EG],
        'try': [
            {'id': 'eg-beni-hasan', 'why': 'Central Nile valley vineyard area in Egypt'},
            {'id': 'eg-luxor', 'why': 'Upper Egypt vineyard area along the Nile'},
        ],
        'aliases': ['Alexandria hinterland', 'Alexandria', 'Gianaclis'],
    },
    {
        'id': 'eg-beni-hasan',
        'disp': 'Beni Hasan (Nile valley)',
        'wine': 'Beni Hasan (Unregulated Egyptian Wine Area)',
        'colour': 'Red, white and rosé',
        'grape': 'Not legally specified (commercial vineyards)',
        'taste': 'Not available: no checked official or reliable source publishes a standardised regional tasting profile for Beni Hasan wines.',
        'style': (
            'Unregulated wine-growing area in central Egypt with no statutory wine styles, yield limits, or '
            'appellation rules. Drip-irrigated vineyards near the ancient Nile valley site of Beni Hasan supply '
            'fruit for modern Egyptian commercial bottlings.'
        ),
        'grapes': (
            'No legally required or restricted grape list exists (Egypt has no protected wine name or wine '
            'appellation register). Checked secondary sources do not publish an official variety census for Beni '
            'Hasan.'
        ),
        'levels': (
            'Egypt has no protected wine name: Egypt’s first geographical indications covered Matrouh figs, '
            'olives (Matrouh olive oil), and a table grape (black Barrani grapes), not wine. Beni Hasan is shown '
            'as an honest unregulated wine-growing area with no protected designation claimed.'
        ),
        'area': (
            'Approximate vineyard area along the Nile valley in central Egypt (Minya Governorate), near the '
            'ancient rock-cut tombs of Beni Hasan; arid desert climate reliant on drip irrigation.'
        ),
        'year': None,
        'year_note': 'Egypt has no protected wine name (its first GIs covered Matrouh figs, olives, and a table grape, not wine); shown as an approximate unregulated wine-growing area.',
        'hist': (
            'Beni Hasan is an ancient Middle Kingdom site in the Nile valley whose tomb paintings depict '
            'early Egyptian viticulture; modern drip-irrigated vineyards nearby supply fruit for contemporary '
            'Egyptian commercial wines. Egypt has no protected wine name: its first geographical indications '
            'covered Matrouh figs, olives, and a table grape, not wine.'
        ),
        'dates': [],
        'srcs': [EC_EG_GI, WIPO_EG_82, OIV, WP_EG],
        'try': [
            {'id': 'eg-alexandria', 'why': 'Northern Egyptian vineyard area in the Alexandria hinterland'},
            {'id': 'eg-luxor', 'why': 'Upper Egypt Nile valley vineyard area'},
        ],
        'aliases': ['Beni Hasan', 'Beni Hasan (Nile valley)', 'Bani Hasan'],
    },
    {
        'id': 'eg-luxor',
        'disp': 'Luxor',
        'wine': 'Luxor (Unregulated Egyptian Wine Area)',
        'colour': 'Red, white and rosé',
        'grape': 'Not legally specified (commercial vineyards)',
        'taste': 'Not available: no checked official or reliable source publishes a standardised regional tasting profile for Luxor wines.',
        'style': (
            'Unregulated wine-growing area in Upper Egypt with no statutory wine styles, yield limits, or '
            'appellation rules. Hot, arid conditions require drip irrigation for commercial viticulture.'
        ),
        'grapes': (
            'No legally required or restricted grape list exists (Egypt has no protected wine name or wine '
            'appellation register). Checked secondary sources do not publish an official variety breakdown for '
            'Luxor.'
        ),
        'levels': (
            'Egypt has no protected wine name: Egypt’s first geographical indications covered Matrouh figs, '
            'olives (Matrouh olive oil), and a table grape (black Barrani grapes), not wine. Luxor is shown as '
            'an honest unregulated wine-growing area with no protected designation claimed.'
        ),
        'area': (
            'Approximate vineyard area along the Nile valley around Luxor in Upper Egypt; hot arid climate '
            'reliant on irrigation.'
        ),
        'year': None,
        'year_note': 'Egypt has no protected wine name (its first GIs covered Matrouh figs, olives, and a table grape, not wine); shown as an approximate unregulated wine-growing area.',
        'hist': (
            'Viticulture in Upper Egypt around ancient Thebes (modern Luxor) is attested in pharaonic records, '
            'and secondary sources note modern drip-irrigated vineyards in the area. Egypt has no protected wine '
            'name: its first geographical indications covered Matrouh figs, olives, and a table grape, not wine.'
        ),
        'dates': [],
        'srcs': [EC_EG_GI, WIPO_EG_82, OIV, WP_EG],
        'try': [
            {'id': 'eg-beni-hasan', 'why': 'Central Nile valley vineyard area in Egypt'},
            {'id': 'eg-alexandria', 'why': 'Northern Egyptian vineyard area near Alexandria'},
        ],
        'aliases': ['Luxor'],
    },
    # ---- IRAQ (1) ----
    {
        'id': 'iq-shaqlawa',
        'disp': 'Shaqlawa',
        'wine': 'Shaqlawa (Unregulated Iraqi Kurdistan Wine Area)',
        'colour': 'Red and white',
        'grape': 'Not legally specified (local vineyard grapes)',
        'taste': 'Not available: no checked official or reliable source publishes a standardised regional tasting profile for Shaqlawa wines.',
        'style': (
            'Unregulated small-scale wine-growing area in the Kurdistan Region of Iraq with no statutory wine '
            'appellation, style rules, or yield limits. Documented in news reporting (VOA, 2023) for family-run '
            'traditional winemaking from homegrown mountain-slope vineyards.'
        ),
        'grapes': (
            'No legally required or restricted grape list exists (Iraq has no wine appellation law). Local '
            'family vineyards around Shaqlawa grow local grapes; no official varietal register is published.'
        ),
        'levels': (
            'No geographical indication (GI) system or registered wine appellations exist in Iraq. Shaqlawa is '
            'shown as an approximate unregulated producer area based on secondary reporting.'
        ),
        'area': (
            'Approximate mountain-slope vineyard area around the town of Shaqlawa near Safeen Mountain in Erbil '
            'Governorate, Kurdistan Region of northern Iraq.'
        ),
        'year': None,
        'year_note': 'No statutory appellation exists in Iraq; shown as an approximate unregulated producer area from secondary reporting.',
        'hist': (
            'Shaqlawa is a mountain town in Erbil Governorate known for fruit orchards and vineyards where '
            'small family producers have maintained traditional winemaking for decades (VOA, 2023). Iraq has '
            'no wine appellation law or registered GI system.'
        ),
        'dates': [],
        'srcs': [OIV, VOA_IQ],
        'try': [
            {'id': 'sy-jebel-ansariyeh', 'why': 'Unregulated Levantine mountain producer site in western Syria'},
            {'id': 'lb-bekaa-valley', 'why': 'Major Levantine high-altitude wine area in neighbouring Lebanon'},
        ],
        'aliases': ['Shaqlawa', 'Shaqlawah'],
    },
    # ---- JORDAN (3) ----
    {
        'id': 'jo-jerash',
        'disp': 'Jerash',
        'wine': 'Jerash (Unregulated Jordanian Wine Area)',
        'colour': 'Red, white and rosé',
        'grape': 'Not legally specified (commercial vineyards)',
        'taste': 'Not available: no checked official or reliable source publishes a standardised regional tasting profile for Jerash wines.',
        'style': (
            'Unregulated wine-growing area in northern Jordan with no statutory wine styles, yield limits, or '
            'appellation rules. Cited in secondary sources as a vineyard site supplying Jordan’s commercial '
            'winemaking sector (such as Zumot Winery).'
        ),
        'grapes': (
            'No legally required or restricted grape list exists (Jordan has no wine appellation law). Commercial '
            'Jordanian vineyards primarily plant international varieties; no official varietal register for Jerash '
            'is published.'
        ),
        'levels': (
            'No geographical indication (GI) system or registered wine appellations exist in Jordan. Jerash is '
            'shown as an approximate unregulated vineyard area based on secondary sources.'
        ),
        'area': (
            'Approximate highland vineyard area around Jerash in northern Jordan.'
        ),
        'year': None,
        'year_note': 'No statutory appellation exists in Jordan; shown as an approximate commercial vineyard area named in secondary sources.',
        'hist': (
            'The hills around ancient Jerash (Gerasa) have ancient viticultural roots and are cited in secondary '
            'sources as a vineyard area for modern commercial winemaking in Jordan. Jordan has no wine '
            'appellation law or registered GI system.'
        ),
        'dates': [],
        'srcs': [OIV, WP_ZUMOT, WP_JO],
        'try': [
            {'id': 'jo-mafraq', 'why': 'Northern Jordanian plateau vineyard area'},
            {'id': 'jo-madaba', 'why': 'Central Jordanian plateau vineyard area'},
        ],
        'aliases': ['Jerash', 'Jarash'],
    },
    {
        'id': 'jo-madaba',
        'disp': 'Madaba',
        'wine': 'Madaba (Unregulated Jordanian Wine Area)',
        'colour': 'Red, white and rosé',
        'grape': 'Not legally specified (commercial vineyards)',
        'taste': 'Not available: no checked official or reliable source publishes a standardised regional tasting profile for Madaba wines.',
        'style': (
            'Unregulated wine-growing area on the central plateau of Jordan with no statutory wine styles, yield '
            'limits, or appellation rules. Cited in secondary sources as a vineyard area supplying Jordan’s '
            'commercial wineries.'
        ),
        'grapes': (
            'No legally required or restricted grape list exists (Jordan has no wine appellation law). Commercial '
            'Jordanian vineyards primarily cultivate international varieties; no official varietal register for '
            'Madaba is published.'
        ),
        'levels': (
            'No geographical indication (GI) system or registered wine appellations exist in Jordan. Madaba is '
            'shown as an approximate unregulated vineyard area based on secondary sources.'
        ),
        'area': (
            'Approximate plateau vineyard area around Madaba, southwest of Amman in central Jordan.'
        ),
        'year': None,
        'year_note': 'No statutory appellation exists in Jordan; shown as an approximate commercial vineyard area named in secondary sources.',
        'hist': (
            'Madaba sits on Jordan’s central highland plateau and is cited in secondary sources as one of the '
            'vineyard areas used by Jordan’s modern commercial wineries. Jordan has no wine appellation law or '
            'registered GI system.'
        ),
        'dates': [],
        'srcs': [OIV, WP_ZUMOT, TOI_JO],
        'try': [
            {'id': 'jo-mafraq', 'why': 'Northern Jordanian plateau vineyard area'},
            {'id': 'jo-jerash', 'why': 'Northern Jordanian highland vineyard area'},
        ],
        'aliases': ['Madaba'],
    },
    {
        'id': 'jo-mafraq',
        'disp': 'Mafraq',
        'wine': 'Mafraq (Unregulated Jordanian Wine Area)',
        'colour': 'Red, white and rosé',
        'grape': 'Not legally specified (commercial vineyards)',
        'taste': 'Not available: no checked official or reliable source publishes a standardised regional tasting profile for Mafraq wines.',
        'style': (
            'Unregulated wine-growing area in northern Jordan with no statutory wine styles, yield limits, or '
            'appellation rules. High-elevation semi-arid basaltic plateau vineyards near Mafraq supply fruit for '
            'Jordan’s two main commercial wineries.'
        ),
        'grapes': (
            'No legally required or restricted grape list exists (Jordan has no wine appellation law). Commercial '
            'Jordanian vineyards in the northern plateau cultivate international red and white varieties under '
            'irrigation; no official varietal register is published.'
        ),
        'levels': (
            'No geographical indication (GI) system or registered wine appellations exist in Jordan. Mafraq is '
            'shown as an approximate unregulated vineyard area based on secondary sources.'
        ),
        'area': (
            'Approximate high-elevation northern plateau vineyard area around Mafraq in northeastern Jordan.'
        ),
        'year': None,
        'year_note': 'No statutory appellation exists in Jordan; shown as an approximate commercial vineyard area named in secondary sources.',
        'hist': (
            'Mafraq’s high-altitude semi-arid plateau is cited in secondary sources as a primary vineyard area '
            'for Jordan’s modern commercial wineries (Zumot / Saint George and Haddad / Jordan River). Jordan '
            'has no wine appellation law or registered GI system.'
        ),
        'dates': [],
        'srcs': [OIV, WP_JO, TOI_JO],
        'try': [
            {'id': 'jo-madaba', 'why': 'Central Jordanian plateau vineyard area'},
            {'id': 'jo-jerash', 'why': 'Northern Jordanian highland vineyard area'},
        ],
        'aliases': ['Mafraq', 'Al-Mafraq'],
    },
    # ---- LEBANON (3) ----
    {
        'id': 'lb-batroun',
        'disp': 'Batroun',
        'wine': 'Batroun (Unregulated Lebanese Wine Area)',
        'colour': 'Red, white and rosé',
        'grape': 'Not legally specified (international & local)',
        'taste': 'Not available: no checked official or reliable source publishes a standardised regional tasting profile for Batroun wines.',
        'style': (
            'Unregulated coastal and hillside wine-growing area in northern Lebanon with no statutory wine '
            'appellation, yield limits, or style rules. Secondary sources note small-to-medium estates producing '
            'still white, rosé, and red wines on Mediterranean-facing mountain terraces.'
        ),
        'grapes': (
            'No settled statutory varietal register exists: under Lebanon Law No. 216 of 2000, appellations of '
            'origin rely on the Muhafazat (governorate) division as an interim framework until the official '
            'geographic survey is complete (the Union Vinicole du Liban is a producers’ association). Wineries '
            'in Batroun grow international varieties alongside local Lebanese grapes.'
        ),
        'levels': (
            'Interim framework only (not a settled appellation register): under Lebanon Law No. 216 of 2000, '
            'Lebanon’s appellations of origin are based on the Muhafazat (governorate) division as an interim '
            'framework until the official geographic survey is complete. Batroun is shown as an approximate '
            'unregulated wine-growing area.'
        ),
        'area': (
            'Approximate coastal and mountain-slope vineyard area in Batroun District, North Governorate, Lebanon.'
        ),
        'year': None,
        'year_note': 'Interim framework only: under Lebanon Law No. 216 of 2000, appellations of origin use the Muhafazat (governorate) division pending completion of the official geographic survey.',
        'hist': (
            'Batroun is a historic Phoenician coastal district in northern Lebanon whose hillside terraces have '
            'seen renewed boutique winery plantings in recent decades. Under Lebanon Law No. 216 of 2000, '
            'appellations of origin are based on the Muhafazat (governorate) division as an interim framework '
            'until the official geographic survey is complete.'
        ),
        'dates': [],
        'srcs': [LAW216_LB, OIV, WP_LB, HAL_LB],
        'try': [
            {'id': 'lb-bekaa-valley', 'why': 'Lebanon’s largest high-altitude wine-growing area'},
            {'id': 'lb-mount-lebanon', 'why': 'Central Lebanese mountain vineyard area'},
            {'id': 'lb-jezzine', 'why': 'Southern Lebanese mountain vineyard area'},
        ],
        'aliases': ['Batroun'],
    },
    {
        'id': 'lb-jezzine',
        'disp': 'Jezzine',
        'wine': 'Jezzine (Unregulated Lebanese Wine Area)',
        'colour': 'Red, white and rosé',
        'grape': 'Not legally specified (international & local)',
        'taste': 'Not available: no checked official or reliable source publishes a standardised regional tasting profile for Jezzine wines.',
        'style': (
            'Unregulated mountain wine-growing area in southern Lebanon with no statutory wine appellation, '
            'yield limits, or style rules. Secondary sources note small-scale high-altitude production of still '
            'white, red, and rosé wines.'
        ),
        'grapes': (
            'No settled statutory varietal register exists: under Lebanon Law No. 216 of 2000, appellations of '
            'origin rely on the Muhafazat (governorate) division as an interim framework until the official '
            'geographic survey is complete. No official varietal register is published for Jezzine.'
        ),
        'levels': (
            'Interim framework only (not a settled appellation register): under Lebanon Law No. 216 of 2000, '
            'Lebanon’s appellations of origin are based on the Muhafazat (governorate) division as an interim '
            'framework until the official geographic survey is complete. Jezzine is shown as an approximate '
            'unregulated wine-growing area.'
        ),
        'area': (
            'Approximate high-altitude mountain vineyard area around Jezzine in South Governorate, southern Lebanon.'
        ),
        'year': None,
        'year_note': 'Interim framework only: under Lebanon Law No. 216 of 2000, appellations of origin use the Muhafazat (governorate) division pending completion of the official geographic survey.',
        'hist': (
            'Jezzine is a highland district in southern Lebanon cited in secondary sources as one of the country’s '
            'smaller mountain wine-growing areas outside the Bekaa Valley. Under Lebanon Law No. 216 of 2000, '
            'appellations of origin are based on the Muhafazat (governorate) division as an interim framework '
            'until the official geographic survey is complete.'
        ),
        'dates': [],
        'srcs': [LAW216_LB, OIV, WP_LB, HAL_LB],
        'try': [
            {'id': 'lb-bekaa-valley', 'why': 'Lebanon’s largest high-altitude wine-growing area'},
            {'id': 'lb-mount-lebanon', 'why': 'Central Lebanese mountain vineyard area'},
            {'id': 'lb-batroun', 'why': 'Northern Lebanese coastal-hillside wine area'},
        ],
        'aliases': ['Jezzine', 'Jezzin'],
    },
    {
        'id': 'lb-mount-lebanon',
        'disp': 'Mount Lebanon',
        'wine': 'Mount Lebanon (Unregulated Lebanese Wine Area)',
        'colour': 'Red, white and rosé',
        'grape': 'Not legally specified (international & local)',
        'taste': 'Not available: no checked official or reliable source publishes a standardised regional tasting profile for Mount Lebanon wines.',
        'style': (
            'Unregulated mountain wine-growing area across the terraced slopes of the Mount Lebanon range with '
            'no statutory wine appellation, yield limits, or style rules. Scholarly and secondary sources '
            'document small-scale still red, white, and rosé production alongside historic terraced viticulture.'
        ),
        'grapes': (
            'No settled statutory varietal register exists: under Lebanon Law No. 216 of 2000, appellations of '
            'origin rely on the Muhafazat (governorate) division as an interim framework until the official '
            'geographic survey is complete. Mount Lebanon’s terraces grow both local grapes (historically also '
            'used for arak and table grapes) and international wine varieties.'
        ),
        'levels': (
            'Interim framework only (not a settled appellation register): under Lebanon Law No. 216 of 2000, '
            'Lebanon’s appellations of origin are based on the Muhafazat (governorate) division as an interim '
            'framework until the official geographic survey is complete. Mount Lebanon is shown as an approximate '
            'unregulated wine-growing area.'
        ),
        'area': (
            'Approximate terraced mountain vineyard area across the Mount Lebanon range overlooking the '
            'Mediterranean coast in central Lebanon.'
        ),
        'year': None,
        'year_note': 'Interim framework only: under Lebanon Law No. 216 of 2000, appellations of origin use the Muhafazat (governorate) division pending completion of the official geographic survey.',
        'hist': (
            'Terraced viticulture on Mount Lebanon has ancient Mediterranean roots documented by archaeological '
            'and historical research (Harfouche, 2012), alongside modern boutique wineries. Under Lebanon Law No. '
            '216 of 2000, appellations of origin are based on the Muhafazat (governorate) division as an interim '
            'framework until the official geographic survey is complete.'
        ),
        'dates': [],
        'srcs': [LAW216_LB, OIV, HAL_LB, WP_LB],
        'try': [
            {'id': 'lb-bekaa-valley', 'why': 'Lebanon’s largest high-altitude wine-growing area'},
            {'id': 'lb-batroun', 'why': 'Northern Lebanese coastal-hillside wine area'},
            {'id': 'lb-jezzine', 'why': 'Southern Lebanese mountain vineyard area'},
        ],
        'aliases': ['Mount Lebanon', 'Mont Liban'],
    },
    # ---- PALESTINE (2) ----
    {
        'id': 'ps-cremisan',
        'disp': 'Cremisan (Beit Jala)',
        'wine': 'Cremisan (Unregulated Palestinian Producer Site)',
        'colour': 'Red, white and rosé',
        'grape': 'Hamdani, Jandali, Baladi',
        'taste': 'Not available: no checked official or reliable source publishes a standardised appellation tasting profile for Cremisan.',
        'style': (
            'Unregulated historic monastic producer site in the West Bank with no statutory wine appellation, '
            'yield limits, or GI rules. Cremisan Wine Estate (run by the Salesian community in Beit Jala) makes '
            'still white, red, and rosé wines from indigenous local grapes and international varieties.'
        ),
        'grapes': (
            'No legally required or restricted grape list exists (Palestine has no wine appellation law). '
            'Cremisan is documented in reliable wine reporting (Decanter, Heinrich Böll Stiftung) for working '
            'with indigenous local Palestinian varieties — including Hamdani, Jandali, Dabouki, and Baladi — '
            'alongside international grapes.'
        ),
        'levels': (
            'No geographical indication (GI) system or registered wine appellations exist in Palestine. Cremisan '
            '(Beit Jala) is shown as an approximate unregulated producer site based on secondary sources.'
        ),
        'area': (
            'Approximate hillside monastic winery and vineyard site in Beit Jala near Bethlehem in the West Bank, '
            'Palestine.'
        ),
        'year': 1885,
        'year_note': 'No statutory appellation exists in Palestine; Cremisan Winery was founded by the Salesian community in 1885.',
        'hist': (
            'Founded in 1885 by an Italian Salesian priest in Beit Jala near Bethlehem, Cremisan is the oldest '
            'modern winery in Palestine and has led genetic research identifying local indigenous grape varieties '
            '(Decanter, 2026; Heinrich Böll Stiftung, 2021). Palestine has no wine appellation law.'
        ),
        'dates': [
            {'year': 1885, 'event': 'Cremisan Winery founded by the Salesian community in Beit Jala near Bethlehem'},
        ],
        'srcs': [DEC_PS, BOELL_PS, WP_PS],
        'try': [
            {'id': 'ps-taybeh', 'why': 'High-altitude Palestinian boutique winery site northeast of Ramallah'},
            {'id': 'jo-madaba', 'why': 'Unregulated plateau wine area across the Jordan valley'},
        ],
        'aliases': ['Cremisan', 'Cremisan (Beit Jala)', 'Beit Jala'],
    },
    {
        'id': 'ps-taybeh',
        'disp': 'Taybeh',
        'wine': 'Taybeh (Unregulated Palestinian Producer Site)',
        'colour': 'Red, white and rosé',
        'grape': 'Zeini, Bitouni, Cabernet Sauvignon',
        'taste': 'Not available: no checked official or reliable source publishes a standardised appellation tasting profile for Taybeh.',
        'style': (
            'Unregulated high-altitude producer site in the West Bank with no statutory wine appellation, yield '
            'limits, or GI rules. Taybeh Winery (launched in 2012 by the Khoury family) makes still red, white, '
            'and rosé wines from indigenous local grapes and international varieties.'
        ),
        'grapes': (
            'No legally required or restricted grape list exists (Palestine has no wine appellation law). '
            'Reliable reporting (Heinrich Böll Stiftung, Decanter) notes wines from local varieties such as '
            'Zeini (white) and Bitouni (red) alongside international grapes.'
        ),
        'levels': (
            'No geographical indication (GI) system or registered wine appellations exist in Palestine. Taybeh '
            'is shown as an approximate unregulated producer site based on secondary sources.'
        ),
        'area': (
            'Approximate high-altitude hillside producer site (~900 m elevation) in the village of Taybeh, '
            'northeast of Ramallah in the West Bank, Palestine.'
        ),
        'year': 2012,
        'year_note': 'No statutory appellation exists in Palestine; Taybeh Winery was launched by the Khoury family in 2012.',
        'hist': (
            'Launched in 2012 by the Khoury family in the hilltop village of Taybeh northeast of Ramallah, '
            'Taybeh Winery is documented in reliable reporting (Heinrich Böll Stiftung, 2021; Decanter, 2026) '
            'as Palestine’s first modern boutique winery. Palestine has no wine appellation law.'
        ),
        'dates': [
            {'year': 2012, 'event': 'Taybeh Winery launched by the Khoury family in Taybeh'},
        ],
        'srcs': [DEC_PS, BOELL_PS, WP_PS],
        'try': [
            {'id': 'ps-cremisan', 'why': 'Historic Salesian monastic winery site in Beit Jala near Bethlehem'},
            {'id': 'jo-jerash', 'why': 'Unregulated highland wine area in neighbouring Jordan'},
        ],
        'aliases': ['Taybeh'],
    },
    # ---- SYRIA (1) ----
    {
        'id': 'sy-jebel-ansariyeh',
        'disp': 'Jebel Ansariyeh (Bargylus)',
        'wine': 'Jebel Ansariyeh / Bargylus (Unregulated Syrian Producer Site)',
        'colour': 'Red and white',
        'grape': 'Cabernet Sauvignon, Syrah, Chardonnay',
        'taste': 'Not available: no checked official or reliable source publishes a standardised appellation tasting profile for Jebel Ansariyeh.',
        'style': (
            'Unregulated high-altitude coastal-mountain producer site in western Syria with no statutory wine '
            'appellation, yield limits, or GI rules. Domaine de Bargylus produces still dry red and white '
            'blends on limestone-and-clay slopes facing the Mediterranean.'
        ),
        'grapes': (
            'No legally required or restricted grape list exists (Syria has no wine appellation law). Checked '
            'secondary sources (Decanter, Wikipedia) report Cabernet Sauvignon, Syrah, and Merlot for the red '
            'blend, and Chardonnay and Sauvignon Blanc for the white blend.'
        ),
        'levels': (
            'No geographical indication (GI) system or registered wine appellations exist in Syria. Jebel '
            'Ansariyeh (Bargylus) is shown as an approximate unregulated producer site based on secondary '
            'sources.'
        ),
        'area': (
            'Approximate high-altitude (~900–990 m) limestone-and-clay slopes of Jebel al-Ansariyeh (ancient '
            'Mount Bargylus) inland from the Mediterranean port city of Latakia, western Syria.'
        ),
        'year': 2003,
        'year_note': 'No statutory appellation exists in Syria; Domaine de Bargylus was established in 2003 with its first vintage in 2006.',
        'hist': (
            'The Latakia hinterland (ancient Laodicea ad Mare and Mount Bargylus) has Bronze Age and Roman '
            'viticultural roots. In 2003 the Saadé family launched Domaine de Bargylus on Jebel al-Ansariyeh '
            '(first vintage 2006), documented as Syria’s sole commercial wine estate (Decanter, 2012). Syria '
            'has no wine appellation law.'
        ),
        'dates': [
            {'year': 2003, 'event': 'Domaine de Bargylus established on Jebel al-Ansariyeh by the Saadé family'},
            {'year': 2006, 'event': 'First vintage harvested at Domaine de Bargylus'},
        ],
        'srcs': [DEC_SY, WP_SY, OIV],
        'try': [
            {'id': 'lb-bekaa-valley', 'why': 'High-altitude Levantine wine area in neighbouring Lebanon'},
            {'id': 'lb-batroun', 'why': 'Coastal-mountain wine area in northern Lebanon'},
        ],
        'aliases': ['Jebel Ansariyeh', 'Jebel al-Ansariyeh', 'Bargylus', 'Domaine de Bargylus', 'Mount Bargylus'],
    },
]


def apply_levant():
    sp = ROOT / 'data/web/search.json'
    sj = json.loads(sp.read_text('utf8'))
    by_s = {(x['k'], x['id']): x for x in sj}

    for row in LEVANT:
        rid = row['id']
        p = ROOT / f'data/regions/{rid}.json'
        d = json.loads(p.read_text('utf8'))

        if 'classification' in d and isinstance(d['classification'], dict):
            d['classification']['year_created'] = {
                'value': row['year'],
                'note': row['year_note'],
            }

        d['history'] = {
            'text': row['hist'],
            'key_dates': row['dates'],
            'sources': row['srcs'],
        }
        p.write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')

        if ('region', rid) in by_s:
            se = by_s['region', rid]
            norms = list(se.get('n', []))
            for a in row['aliases']:
                na = b11.norm(a)
                if na not in norms:
                    norms.append(na)
            se['n'] = norms

    sp.write_text(json.dumps(sj, ensure_ascii=False, separators=(',', ':')), 'utf8')

    # Update classification.status_note on all 4 Lebanon guides (including lb-bekaa-valley)
    # and all 3 Egypt guides, plus country-level notes in data/web/countries.json.
    lb_interim_note = (
        'Interim framework only (not a settled appellation register): under Lebanon Law No. 216 of 2000, '
        'Lebanon’s appellations of origin are based on the Muhafazat (governorate) division as an interim '
        'framework until the official geographic survey is complete. Shown as an approximate wine-growing area.'
    )
    eg_no_wine_gi_note = (
        'Egypt has no protected wine name: Egypt’s first geographical indications covered Matrouh figs, '
        'olives (Matrouh olive oil), and a table grape (black Barrani grapes), not wine. Shown as an honest '
        'unregulated wine-growing area with no protected designation claimed.'
    )
    for lb_id in ('lb-batroun', 'lb-bekaa-valley', 'lb-jezzine', 'lb-mount-lebanon'):
        lp = ROOT / f'data/regions/{lb_id}.json'
        ld = json.loads(lp.read_text('utf8'))
        if isinstance(ld.get('classification'), dict):
            ld['classification']['scheme'] = (
                'Interim governorate framework under Law No. 216 of 2000 (not a settled appellation register)'
            )
            ld['classification']['status_note'] = lb_interim_note
        lp.write_text(json.dumps(ld, ensure_ascii=False, indent=1), 'utf8')

    for eg_id in ('eg-alexandria', 'eg-beni-hasan', 'eg-luxor'):
        ep = ROOT / f'data/regions/{eg_id}.json'
        ed = json.loads(ep.read_text('utf8'))
        if isinstance(ed.get('classification'), dict):
            ed['classification']['status_note'] = eg_no_wine_gi_note
        ep.write_text(json.dumps(ed, ensure_ascii=False, indent=1), 'utf8')

    cp = ROOT / 'data/web/countries.json'
    cj = json.loads(cp.read_text('utf8'))
    for c in cj:
        if c.get('iso') == 'LB' and isinstance(c.get('register'), dict):
            c['register']['note'] = (
                'Interim framework only under Law No. 216 of 2000: Lebanon’s appellations of origin are based on '
                'the Muhafazat (governorate) division until the official geographic survey is complete (not a '
                'settled appellation register). 4 wine-growing areas (Bekaa Valley, Batroun, Mount Lebanon, '
                'Jezzine) are shown as approximate points.'
            )
        elif c.get('iso') == 'EG' and isinstance(c.get('register'), dict):
            c['register']['note'] = (
                'Egypt has no protected wine name: Egypt’s first geographical indications covered Matrouh figs, '
                'olives, and a table grape, not wine. 3 unregulated vineyard areas (Alexandria hinterland, Beni '
                'Hasan in the Nile valley, Luxor) are shown as approximate points.'
            )
    cp.write_text(json.dumps(cj, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    apply_levant()
    print(f'{len(LEVANT)} final Middle East & Levant unregulated wine areas updated (ALL COUNTRIES 100% COMPLETE)')
