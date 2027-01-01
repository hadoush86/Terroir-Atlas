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
WIPO_JO_8 = _s(
    'https://www.wipo.int/wipolex/en/legislation/details/2602',
    'Law No. 8 of 2000 on Geographical Indications, Jordan',
    'World Intellectual Property Organization (WIPO Lex)',
    tier='official',
)
WTO_JO_TPR = _s(
    'https://www.wto.org/english/tratop_e/tpr_e/s446_e.pdf',
    'Trade Policy Review: Jordan (WT/TPR/S/446, TRIPS & Geographical Indications)',
    'World Trade Organization (WTO)',
    tier='official',
)
FAO_GI_BG = _s(
    'https://openknowledge.fao.org/bitstreams/ad9b5530-dd7c-4849-a92f-e25c9de7388e/download',
    'FAO legal background study on geographical indications and registration frameworks',
    'Food and Agriculture Organization of the United Nations (FAO)',
    tier='official',
)
WIPO_SY_8 = _s(
    'https://www.wipo.int/wipolex/en/legislation/details/5580',
    'Law No. 8/2007 on Trademarks, Geographical Indications and Industrial Designs and Models, Syrian Arab Republic',
    'World Intellectual Property Organization (WIPO Lex)',
    tier='official',
)
WIPO_SY_8_REG = _s(
    'https://www.wipo.int/wipolex/en/legislation/details/10781',
    'Executive Regulation of Law No. 8/2007 on the Protection of Marks, Geographical Indication and Industrial Designs and Models',
    'World Intellectual Property Organization (WIPO Lex)',
    tier='official',
)
AGIP_IQ_80 = _s(
    'https://www.agip.com/Agip-Country-Service/en/140/T/1',
    'Iraq Trademarks & Geographical Indications (Law No. 21 of 1957 as amended by CPA Order No. 80 of 2004)',
    'Abu-Ghazaleh Intellectual Property (AGIP)',
    tier='reliable',
)
JETRO_IQ_21 = _s(
    'https://www.jetro.go.jp/ext_images/world/middle_east/ip/law/iraq_trade_mark_law_EN-2.pdf',
    'Law No. 21 of 1957 on Trademarks and Geographical Indications (English translation, as amended)',
    'Japan External Trade Organization (JETRO)',
    tier='official',
)
MONT_PS = _s(
    'https://doi.org/10.1111/amet.12827',
    'Liquid indigeneity: Wine, science, and colonial politics in Israel/Palestine (D. Monterescu & A. Handel, 2019)',
    'American Ethnologist, 46(3): 313–327',
    tier='scholarly',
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
            'Unregulated small-scale producer area in the Kurdistan Region of Iraq with no wine appellation, '
            'style rules, or yield limits. Domestic wine production in Iraq is minimal (northern vineyards are '
            'mostly table grapes and must); news reporting (VOA, 2023) documents small family-run traditional '
            'winemaking around Shaqlawa.'
        ),
        'grapes': (
            'No legally required or restricted wine grape list exists (no Iraqi wine appellation exists, and '
            'northern vineyards are mostly table grapes and must). Local family vineyards around Shaqlawa grow '
            'local grapes; no official varietal register is published.'
        ),
        'levels': (
            'Iraq’s Law No. 21 of 1957 was renamed the Trademark and Geographical Indications Law by CPA Order '
            'No. 80 (2004), making geographical indications protectable as certification marks through the '
            'trademark system. No Iraqi wine appellation exists, and domestic wine production is minimal (northern '
            'vineyards are mostly table grapes and must). Shaqlawa is shown as an approximate unregulated producer '
            'area only.'
        ),
        'area': (
            'Approximate mountain-slope vineyard area around the town of Shaqlawa near Safeen Mountain in Erbil '
            'Governorate, Kurdistan Region of northern Iraq.'
        ),
        'year': None,
        'year_note': 'No Iraqi wine appellation exists (Law No. 21 of 1957, renamed by CPA Order No. 80 of 2004, allows GI protection as certification marks, with no wine appellation registered); shown as an approximate unregulated producer area.',
        'hist': (
            'Shaqlawa is a mountain town in Erbil Governorate known for fruit orchards and vineyards where '
            'small family producers have maintained traditional winemaking for decades (VOA, 2023), while '
            'domestic wine production across Iraq remains minimal (northern vineyards are mostly table grapes and '
            'must). Under Law No. 21 of 1957 as amended by CPA Order No. 80 (2004), GIs are protectable as '
            'certification marks, but no Iraqi wine appellation exists.'
        ),
        'dates': [],
        'srcs': [JETRO_IQ_21, AGIP_IQ_80, OIV, VOA_IQ],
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
            'No legally required or restricted wine grape list exists (no Jordanian wine name is registered as a '
            'GI or appellation). Commercial Jordanian vineyards primarily plant international varieties; no '
            'official varietal register for Jerash is published.'
        ),
        'levels': (
            'Jordan has protected geographical indications in law since Law No. 8 of 2000 (giving wines and '
            'spirits extra protection against misleading use, translation, or terms such as “imitation”, plus '
            'trademark refusal), but the registration framework was never built (FAO) and GI protection operates '
            'without a register. No Jordanian wine name is registered as a GI or appellation; Jerash is shown as '
            'an approximate unregulated vineyard area only.'
        ),
        'area': (
            'Approximate highland vineyard area around Jerash in northern Jordan.'
        ),
        'year': None,
        'year_note': 'No Jordanian wine name is registered as a GI or appellation (Law No. 8 of 2000 protects GIs without a built registration framework); shown as an approximate commercial vineyard area.',
        'hist': (
            'The hills around ancient Jerash (Gerasa) have ancient viticultural roots and are cited in secondary '
            'sources as a vineyard area for modern commercial winemaking in Jordan. While Law No. 8 of 2000 '
            'protects geographical indications in Jordan (including enhanced wine protection), no registration '
            'framework was built and no Jordanian wine name is registered as a GI or appellation.'
        ),
        'dates': [],
        'srcs': [WIPO_JO_8, WTO_JO_TPR, FAO_GI_BG, OIV, WP_ZUMOT, WP_JO],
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
            'No legally required or restricted wine grape list exists (no Jordanian wine name is registered as a '
            'GI or appellation). Commercial Jordanian vineyards primarily cultivate international varieties; no '
            'official varietal register for Madaba is published.'
        ),
        'levels': (
            'Jordan has protected geographical indications in law since Law No. 8 of 2000 (giving wines and '
            'spirits extra protection against misleading use, translation, or terms such as “imitation”, plus '
            'trademark refusal), but the registration framework was never built (FAO) and GI protection operates '
            'without a register. No Jordanian wine name is registered as a GI or appellation; Madaba is shown as '
            'an approximate unregulated vineyard area only.'
        ),
        'area': (
            'Approximate plateau vineyard area around Madaba, southwest of Amman in central Jordan.'
        ),
        'year': None,
        'year_note': 'No Jordanian wine name is registered as a GI or appellation (Law No. 8 of 2000 protects GIs without a built registration framework); shown as an approximate commercial vineyard area.',
        'hist': (
            'Madaba sits on Jordan’s central highland plateau and is cited in secondary sources as one of the '
            'vineyard areas used by Jordan’s modern commercial wineries. While Law No. 8 of 2000 protects '
            'geographical indications in Jordan (including enhanced wine protection), no registration framework '
            'was built and no Jordanian wine name is registered as a GI or appellation.'
        ),
        'dates': [],
        'srcs': [WIPO_JO_8, WTO_JO_TPR, FAO_GI_BG, OIV, WP_ZUMOT, TOI_JO],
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
            'No legally required or restricted wine grape list exists (no Jordanian wine name is registered as a '
            'GI or appellation). Commercial Jordanian vineyards in the northern plateau cultivate international '
            'red and white varieties under irrigation; no official varietal register is published.'
        ),
        'levels': (
            'Jordan has protected geographical indications in law since Law No. 8 of 2000 (giving wines and '
            'spirits extra protection against misleading use, translation, or terms such as “imitation”, plus '
            'trademark refusal), but the registration framework was never built (FAO) and GI protection operates '
            'without a register. No Jordanian wine name is registered as a GI or appellation; Mafraq is shown as '
            'an approximate unregulated vineyard area only.'
        ),
        'area': (
            'Approximate high-elevation northern plateau vineyard area around Mafraq in northeastern Jordan.'
        ),
        'year': None,
        'year_note': 'No Jordanian wine name is registered as a GI or appellation (Law No. 8 of 2000 protects GIs without a built registration framework); shown as an approximate commercial vineyard area.',
        'hist': (
            'Mafraq’s high-altitude semi-arid plateau is cited in secondary sources as a primary vineyard area '
            'for Jordan’s modern commercial wineries (Zumot / Saint George and Haddad / Jordan River). While Law '
            'No. 8 of 2000 protects geographical indications in Jordan (including enhanced wine protection), no '
            'registration framework was built and no Jordanian wine name is registered as a GI or appellation.'
        ),
        'dates': [],
        'srcs': [WIPO_JO_8, WTO_JO_TPR, FAO_GI_BG, OIV, WP_JO, TOI_JO],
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
            'No geographical indication or appellation law was found for Palestine, and no statutory grape list '
            'exists. Cremisan (Beit Jala) is documented in producer and scholarly sources (Monterescu & Handel, '
            '2019; Decanter; Heinrich Böll Stiftung) as a winemaking site working with indigenous varieties — '
            'including Hamdani, Jandali, Dabouki, and Zeini — alongside international grapes.'
        ),
        'levels': (
            'No geographical indication or appellation law was found for Palestine, and no source assigns '
            'appellation status or protected boundaries to any Palestinian wine place. Cremisan (Beit Jala, '
            'winery since 1885) is shown as a documented grape source and winemaking site only.'
        ),
        'area': (
            'Approximate hillside monastic winery and vineyard site in Beit Jala near Bethlehem in the West Bank, '
            'Palestine.'
        ),
        'year': 1885,
        'year_note': 'No GI or appellation law was found for Palestine; Cremisan (Beit Jala) is a documented winemaking site operating since 1885, not an appellation.',
        'hist': (
            'Founded in 1885 by an Italian Salesian priest in Beit Jala near Bethlehem, Cremisan is the oldest '
            'modern winery in Palestine and has led work documenting indigenous grapes including Hamdani, '
            'Jandali, and Dabouki (Monterescu & Handel, 2019; Decanter, 2026; Heinrich Böll Stiftung, 2021). No '
            'geographical indication or appellation law was found for Palestine, and Cremisan is documented as '
            'a winemaking site only.'
        ),
        'dates': [
            {'year': 1885, 'event': 'Cremisan Winery founded by the Salesian community in Beit Jala near Bethlehem'},
        ],
        'srcs': [MONT_PS, DEC_PS, BOELL_PS, WP_PS],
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
            'Documented winemaking site in the West Bank with no geographical indication or appellation law and '
            'no statutory wine rules. Taybeh Winery (founded 2013 by the Khoury family) makes still red, white, '
            'and rosé wines from indigenous local grapes (including Zeini) and international varieties.'
        ),
        'grapes': (
            'No geographical indication or appellation law was found for Palestine, and no statutory grape list '
            'exists. Producer documentation and reporting (Monterescu & Handel, 2019; Heinrich Böll Stiftung; '
            'Decanter) document Taybeh Winery working with indigenous grapes such as Zeini alongside international '
            'varieties.'
        ),
        'levels': (
            'No geographical indication or appellation law was found for Palestine, and no source assigns '
            'appellation status or protected boundaries to any Palestinian wine place. Taybeh Winery (founded '
            '2013) is shown as a documented grape source and winemaking site only.'
        ),
        'area': (
            'Approximate high-altitude hillside producer site (~900 m elevation) in the village of Taybeh, '
            'northeast of Ramallah in the West Bank, Palestine.'
        ),
        'year': 2013,
        'year_note': 'No GI or appellation law was found for Palestine; Taybeh Winery (founded 2013) is a documented winemaking site only, not an appellation.',
        'hist': (
            'Founded in 2013 by the Khoury family in the hilltop village of Taybeh northeast of Ramallah, '
            'Taybeh Winery is documented as a modern Palestinian boutique winemaking site (Monterescu & Handel, '
            '2019; Heinrich Böll Stiftung, 2021; Decanter, 2026). No geographical indication or appellation law '
            'was found for Palestine, and no source assigns appellation status or protected boundaries to Taybeh.'
        ),
        'dates': [
            {'year': 2013, 'event': 'Taybeh Winery founded by the Khoury family in Taybeh'},
        ],
        'srcs': [MONT_PS, DEC_PS, BOELL_PS, WP_PS],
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
            'Documented production site (Deir Touma, Domaine de Bargylus) on the slopes of Jebel al-Ansariyeh '
            'in western Syria, with no registered wine appellation, yield limits, or appellation rules. Domaine '
            'de Bargylus produces still dry red and white blends on limestone-and-clay slopes facing the '
            'Mediterranean.'
        ),
        'grapes': (
            'No registered Syrian wine appellation or statutory varietal list was found (Syria’s GI Law No. 8 '
            'of 2007 covers wine GIs in principle, but no protected Syrian wine area is established in consulted '
            'sources). Checked secondary sources (Decanter, Wikipedia) report Cabernet Sauvignon, Syrah, and '
            'Merlot for the red blend, and Chardonnay and Sauvignon Blanc for the white blend at Deir Touma.'
        ),
        'levels': (
            'GI law exists, no registered wine appellation found: Syria’s Law No. 8 of 2007 (Trademarks, '
            'Geographical Indications and Industrial Designs) covers GIs including wine, and Article 80 provides '
            'for GI registration terms to be set by ministerial decision, but no protected Syrian wine area is '
            'established in any source consulted. Deir Touma (Domaine de Bargylus, Jebel al-Ansariyeh) is shown '
            'as a documented production site only.'
        ),
        'area': (
            'Approximate high-altitude (~900–990 m) limestone-and-clay slopes of Jebel al-Ansariyeh (ancient '
            'Mount Bargylus) inland from the Mediterranean port city of Latakia, western Syria.'
        ),
        'year': 2003,
        'year_note': 'GI law exists (Law No. 8 of 2007), no registered wine appellation found; Deir Touma (Domaine de Bargylus, established 2003, first vintage 2006) is a documented production site only.',
        'hist': (
            'The Latakia hinterland (ancient Laodicea ad Mare and Mount Bargylus) has Bronze Age and Roman '
            'viticultural roots. In 2003 the Saadé family launched Domaine de Bargylus on Jebel al-Ansariyeh '
            'at Deir Touma (first vintage 2006), documented as Syria’s sole commercial wine estate (Decanter, '
            '2012). While Syria’s Law No. 8 of 2007 covers geographical indications including wine (with Article '
            '80 delegating registration terms to ministerial decision), no protected Syrian wine area is '
            'established in consulted sources.'
        ),
        'dates': [
            {'year': 2003, 'event': 'Domaine de Bargylus established on Jebel al-Ansariyeh by the Saadé family'},
            {'year': 2006, 'event': 'First vintage harvested at Domaine de Bargylus'},
        ],
        'srcs': [WIPO_SY_8, WIPO_SY_8_REG, DEC_SY, WP_SY, OIV],
        'try': [
            {'id': 'lb-bekaa-valley', 'why': 'High-altitude Levantine wine area in neighbouring Lebanon'},
            {'id': 'lb-batroun', 'why': 'Coastal-mountain wine area in northern Lebanon'},
        ],
        'aliases': ['Jebel Ansariyeh', 'Jebel al-Ansariyeh', 'Bargylus', 'Domaine de Bargylus', 'Mount Bargylus', 'Deir Touma'],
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

    jo_note = (
        'Jordan protects geographical indications under Law No. 8 of 2000 (including enhanced protection for '
        'wines and spirits and trademark refusal for misleading wine GIs), but the registration framework was '
        'never built (FAO) and protection operates without a register. No Jordanian wine name is registered '
        'as a GI or appellation; shown as an approximate unregulated vineyard area only.'
    )
    sy_note = (
        'GI law exists, no registered wine appellation found: Syria’s Law No. 8 of 2007 (Trademarks, '
        'Geographical Indications and Industrial Designs) covers GIs including wine, with Article 80 '
        'providing for registration terms by ministerial decision, but no protected Syrian wine area is '
        'established in consulted sources. Deir Touma (Domaine de Bargylus, Jebel al-Ansariyeh) is a '
        'documented production site only.'
    )
    iq_note = (
        'Iraq’s Law No. 21 of 1957 was renamed the Trademark and Geographical Indications Law by CPA Order '
        'No. 80 (2004), making GIs protectable as certification marks through the trademark system. No Iraqi '
        'wine appellation exists, and domestic wine production is minimal (northern vineyards are mostly '
        'table grapes and must). Shown as an approximate unregulated producer area only.'
    )
    ps_note = (
        'No geographical indication or appellation law was found for Palestine, and no source assigns '
        'appellation status or protected boundaries to any Palestinian wine place. Documented grape source '
        'and winemaking site only.'
    )

    for jo_id in ('jo-jerash', 'jo-madaba', 'jo-mafraq'):
        jp = ROOT / f'data/regions/{jo_id}.json'
        jd = json.loads(jp.read_text('utf8'))
        if isinstance(jd.get('classification'), dict):
            jd['classification']['scheme'] = (
                'GI Law No. 8 of 2000 (no GI register built; no registered wine appellation)'
            )
            jd['classification']['status_note'] = jo_note
        jp.write_text(json.dumps(jd, ensure_ascii=False, indent=1), 'utf8')

    syp = ROOT / 'data/regions/sy-jebel-ansariyeh.json'
    syd = json.loads(syp.read_text('utf8'))
    if isinstance(syd.get('classification'), dict):
        syd['classification']['scheme'] = (
            'GI Law No. 8 of 2007 (no registered wine appellation found)'
        )
        syd['classification']['status_note'] = sy_note
    syp.write_text(json.dumps(syd, ensure_ascii=False, indent=1), 'utf8')

    iqp = ROOT / 'data/regions/iq-shaqlawa.json'
    iqd = json.loads(iqp.read_text('utf8'))
    if isinstance(iqd.get('classification'), dict):
        iqd['classification']['scheme'] = (
            'Trademark & GI Law No. 21 of 1957 as amended by CPA Order No. 80 (2004) (no Iraqi wine appellation)'
        )
        iqd['classification']['status_note'] = iq_note
    iqp.write_text(json.dumps(iqd, ensure_ascii=False, indent=1), 'utf8')

    for ps_id in ('ps-cremisan', 'ps-taybeh'):
        psp = ROOT / f'data/regions/{ps_id}.json'
        psd = json.loads(psp.read_text('utf8'))
        if isinstance(psd.get('classification'), dict):
            psd['classification']['scheme'] = (
                'No geographical indication or appellation law found (documented winemaking site only)'
            )
            psd['classification']['status_note'] = ps_note
        psp.write_text(json.dumps(psd, ensure_ascii=False, indent=1), 'utf8')

    cp = ROOT / 'data/web/countries.json'
    cj = json.loads(cp.read_text('utf8'))
    for c in cj:
        iso = c.get('iso')
        if iso == 'LB' and isinstance(c.get('register'), dict):
            c['register']['note'] = (
                'Interim framework only under Law No. 216 of 2000: Lebanon’s appellations of origin are based on '
                'the Muhafazat (governorate) division until the official geographic survey is complete (not a '
                'settled appellation register). 4 wine-growing areas (Bekaa Valley, Batroun, Mount Lebanon, '
                'Jezzine) are shown as approximate points.'
            )
        elif iso == 'EG' and isinstance(c.get('register'), dict):
            c['register']['note'] = (
                'Egypt has no protected wine name: Egypt’s first geographical indications covered Matrouh figs, '
                'olives, and a table grape, not wine. 3 unregulated vineyard areas (Alexandria hinterland, Beni '
                'Hasan in the Nile valley, Luxor) are shown as approximate points.'
            )
        elif iso == 'JO' and isinstance(c.get('register'), dict):
            c['register']['note'] = (
                'Jordan protects geographical indications under Law No. 8 of 2000 (with extra protection for '
                'wines and spirits and trademark refusal for misleading wine GIs), but the registration framework '
                'was never built (FAO) and GI protection operates without a register. No Jordanian wine name is '
                'registered as a GI or appellation. 3 commercial vineyard areas (Mafraq, Madaba, Jerash) are '
                'shown as approximate points.'
            )
        elif iso == 'SY' and isinstance(c.get('register'), dict):
            c['register']['note'] = (
                'GI law exists, no registered wine appellation found: Law No. 8 of 2007 (Trademarks, '
                'Geographical Indications and Industrial Designs) covers GIs including wine, with Article 80 '
                'providing for registration terms by ministerial decision, but no protected Syrian wine area is '
                'established in consulted sources. Deir Touma (Domaine de Bargylus, Jebel al-Ansariyeh) is shown '
                'as a documented production site only.'
            )
        elif iso == 'IQ' and isinstance(c.get('register'), dict):
            c['register']['note'] = (
                'Law No. 21 of 1957 was renamed the Trademark and Geographical Indications Law by CPA Order '
                'No. 80 (2004), allowing GIs as certification marks through the trademark system. No Iraqi wine '
                'appellation exists, and domestic wine production is minimal (northern vineyards are mostly '
                'table grapes and must). 1 producer area (Shaqlawa, Kurdistan Region) is shown as an approximate '
                'point.'
            )
        elif iso == 'PS' and isinstance(c.get('register'), dict):
            c['register']['note'] = (
                'No geographical indication or appellation law was found for Palestine, and no source assigns '
                'appellation status or protected boundaries to any Palestinian wine place. 2 documented '
                'winemaking sites — Cremisan (Beit Jala, winery since 1885) and Taybeh Winery (founded 2013) — '
                'are shown as documented grape sources and winemaking sites only.'
            )
    cp.write_text(json.dumps(cj, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    apply_levant()
    print(f'{len(LEVANT)} final Middle East & Levant unregulated wine areas updated (ALL COUNTRIES 100% COMPLETE)')
