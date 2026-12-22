"""Tier 2-1 (22 Dec 2026): fills for the empty Serving, keeping, food and pronunciation rows of the full region pages.

Three kinds of answer, never mixed up:
  1. sourced for the region (a wine body, a producer or a named guide that speaks of this place),
  2. a general guide, marked 'general': True, which the page labels "general guide",
  3. no answer: the field is left out here and the page keeps its honest "Not available".
A fill may only go where the page had a gap: apply() stops the build otherwise, so nothing sourced is overwritten.
"""
from urllib.parse import quote

S = lambda url, title, pub, tier='official': {'url': url, 'title': title, 'publisher': pub, 'accessed': '2026-12-22', 'tier': tier}
WIKT = lambda w: S(f'https://en.wiktionary.org/wiki/{quote(w)}', f'“{w}”, pronunciation', 'Wiktionary (CC BY-SA 4.0)', 'reliable')
WP = lambda page, name: S(f'https://en.wikipedia.org/wiki/{quote(page)}', f'{name} (pronunciation)', 'Wikipedia (CC BY-SA 4.0)', 'reliable')
T = lambda text, *src: {'text': text, 'src': list(src)}
G = lambda text, *src: {'text': text, 'general': True, 'src': list(src)}

# "How to serve" cards of Wine Folly's grape guides, read on 22 Dec 2026: name shown, time in a decanter (0 = none), years
CARDS = {
    'agiorgitiko': ('Agiorgitiko', 60, '10 or more'), 'blaufrankisch': ('Blaufränkisch', 30, '5–10'), 'bonarda': ('Bonarda', 30, '5–10'),
    'cabernet-franc': ('Cabernet Franc', 30, '5–10'), 'cabernet-sauvignon': ('Cabernet Sauvignon', 60, '10 or more'),
    'carignan': ('Carignan', 30, '5–10'), 'carmenere': ('Carménère', 30, '5–10'), 'chardonnay': ('Chardonnay', 0, '5–10'),
    'chenin-blanc': ('Chenin Blanc', 0, '10 or more'), 'cinsault': ('Cinsault', 30, '5–10'), 'concord': ('Concord', 30, '1–3'),
    'cortese': ('Cortese', 0, '3–5'), 'furmint': ('Furmint', 0, '10 or more'), 'garganega': ('Garganega', 0, '5–10'),
    'gamay': ('Gamay', 30, '3–5'), 'gewurztraminer': ('Gewürztraminer', 0, '3–5'), 'godello': ('Godello', 0, '3–5'),
    'grenache': ('Grenache', 30, '10 or more'), 'gruner-veltliner': ('Grüner Veltliner', 0, '10 or more'), 'malbec': ('Malbec', 30, '5–10'),
    'mencia': ('Mencía', 60, '5–10 or more'), 'merlot': ('Merlot', 30, '10 or more'), 'montepulciano': ('Montepulciano', 60, '10 or more'),
    'negroamaro': ('Negroamaro', 30, '5–10'), 'nero-davola': ('Nero d’Avola', 60, '10 or more'), 'frappato': ('Frappato', 0, '1–3'),
    'nerello-mascalese': ('Nerello Mascalese', 30, '10 or more'), 'pais': ('País', 30, '1–3'), 'pinot-noir': ('Pinot Noir', 30, '10 or more'),
    'riesling': ('Riesling', 0, '10 or more'), 'sagrantino': ('Sagrantino', 60, '10 or more'), 'sangiovese': ('Sangiovese', 30, '10 or more'),
    'sauvignon-blanc': ('Sauvignon Blanc', 0, '3–5'), 'semillon': ('Semillon', 0, '5–10'), 'silvaner': ('Silvaner', 0, '3–5'),
    'syrah': ('Syrah', 60, '10 or more'), 'tannat': ('Tannat', 60, '10 or more'), 'tempranillo': ('Tempranillo', 60, '10 or more'),
    'torrontes': ('Torrontés', 0, '3–5'), 'touriga-nacional': ('Touriga Nacional', 60, '10 or more'),
    'trebbiano-toscano': ('Trebbiano', 0, '3–5'), 'verdejo': ('Verdejo', 0, '3–5'), 'vidal': ('Vidal', 0, '5–10'),
    'viognier': ('Viognier', 0, '3–5'), 'xarel-lo': ('Xarel·lo', 0, '3–5'), 'zinfandel': ('Zinfandel', 30, '5–10'), 'zweigelt': ('Zweigelt', 30, '3–5'),
}
CARD = lambda g: S(f'https://winefolly.com/grapes/{g}/', f'{CARDS[g][0]}: how to serve', 'Wine Folly', 'reliable')
_and = lambda xs: xs[0] if len(xs) == 1 else ', '.join(xs[:-1]) + ' and ' + xs[-1]


def dec(*grapes, names=None):
    """Decanting, general guide by grape."""
    nm = lambda g: (names or {}).get(g, CARDS[g][0])
    by = {m: [nm(g) for g in grapes if CARDS[g][1] == m] for m in (30, 60, 0)}
    parts = [f'{_and(by[m])} about {t}' for m, t in ((30, '30 minutes'), (60, 'an hour')) if by[m]]
    out = []
    if parts:
        out.append('; '.join(parts) + ' in a decanter.')
    if by[0]:
        out.append(f'{_and(by[0])}: no decanting needed.')
    return G('General guide by grape, not a rule of the region. ' + ' '.join(out), *[CARD(g) for g in grapes])


def age(*grapes, names=None):
    """Keeping, general guide by grape."""
    nm = lambda g: (names or {}).get(g, CARDS[g][0])
    by = {}
    for g in grapes:
        by.setdefault(CARDS[g][2], []).append(nm(g))
    return G('General guide by grape, not a rule of the region. Good bottles can keep: ' + '; '.join(f'{_and(v)} {k} years' for k, v in by.items()) + '.', *[CARD(g) for g in grapes])


BIVB = 'BIVB, bourgogne-wines.com'
_b = 'https://www.bourgogne-wines.com/tips-and-tastings/choosing-and-serving-wine/serving-wine/'
B_TEMP = S(_b + 'what-temperature/serving-temperature-revealing-aromas,3465,17603.html', 'Serving temperature, revealing aromas (general guide by wine type)', BIVB)
B_GLASS = S(_b + 'what-kind-of-glass/choosing-the-right-wine-glass-for-an-intense-tasting-experience,3464,17602.html', 'Choosing the right wine glass (general guide)', BIVB)
RED_GLASS = G('General guidance for red wine: a stemmed glass with a wide, rounded bowl that closes in at the top; fill it to about a third and hold it by the foot.', B_GLASS)
MIX_GLASS = G('General guidance: a stemmed glass that closes in at the top, with a wide bowl for reds and a narrower one for whites; fill it to about a third.', B_GLASS)
MIX_TEMP = G('General guide: 10–12 °C for lively whites, 12–14 °C for fuller whites, 16–17 °C for reds.', B_TEMP)
SPARK_MIX_TEMP = G('General guide: sparkling 6–8 °C; white 10–12 °C (12–14 °C for fuller whites); red 16–17 °C.', B_TEMP)

FILL = {}


def is_gap(v):
    return not v or (isinstance(v, dict) and 'na' in v) or (isinstance(v, list) and any('na' in x for x in v))


def apply(C):
    for rid, fields in FILL.items():
        for k, v in fields.items():
            if k == 'foods':
                C[rid]['foods'] = C[rid].get('foods') or v
                continue
            assert is_gap(C[rid].get(k)), f'{rid}.{k} is not a gap: it already has a sourced answer'
            if k == 'say':  # only the names that had no answer are replaced; the others stay
                old = [x for x in C[rid].get('say') or []]
                C[rid]['say'] = [{'text': x['text'], **v[x['text']]} if x['text'] in v else x for x in old]
                assert set(v) <= {x['text'] for x in old}, f'{rid}: unknown name in say'
            else:
                C[rid][k] = v
    return C

# ---------------------------------------------------------------- France, Germany, Austria, England
LOIRE = S('https://www.vinsdeloire.fr/en/wine-encyclopedia/conservation/uncork-refresh-and-decant-loire-wine', 'Uncork, refresh and decant a Loire wine', 'InterLoire (Vins de Loire)')
LOIRE_DEC = G('General guide for the Loire: open a young wine one to two hours ahead and pour it into a decanter. Old wines are fragile: pour them gently.', LOIRE)
FILL |= {
    'fr-anjou': {'decant': LOIRE_DEC, 'glass': MIX_GLASS},
    'fr-chinon': {'decant': LOIRE_DEC, 'glass': RED_GLASS},
    'fr-sancerre': {'decant': LOIRE_DEC},
    'fr-muscadet': {'decant': LOIRE_DEC},
    'fr-muscadet-sevre-et-maine': {'decant': LOIRE_DEC},
    'fr-alsace': {'decant': dec('riesling', 'gewurztraminer')},
    'fr-beaujolais': {'decant': dec('gamay', 'chardonnay')},
    'fr-cahors': {'decant': dec('malbec'), 'glass': RED_GLASS},
    'fr-madiran': {'decant': dec('tannat'), 'glass': RED_GLASS},
    'fr-languedoc': {'decant': dec('grenache', 'syrah'), 'glass': MIX_GLASS},
    'fr-cotes-de-provence': {'decant': dec('grenache', 'cinsault', 'syrah', names={'grenache': 'Red wines from Grenache'}), 'glass': MIX_GLASS},
}

DWI_KEEP = S('https://www.winesofgermany.com/our-wine/wine-and-food/wine-and-food/190/weinlagerung', 'Storing wine', 'Deutsches Weininstitut (DWI)')
DE_AGE = G('General guide for Germany: drink simple dry wines within 3 years. Better dry wines keep 5–10 years. The best reds with a lot of tannin can keep for decades.', DWI_KEEP)
FILL |= {
    'de-ahr': {'decant': dec('pinot-noir', 'riesling', names={'pinot-noir': 'Spätburgunder (Pinot Noir)'}), 'age': DE_AGE},
    'de-baden': {'decant': dec('pinot-noir', names={'pinot-noir': 'Spätburgunder (Pinot Noir)'}), 'age': DE_AGE},
    'de-franken': {'decant': dec('silvaner'), 'age': DE_AGE},
    'de-mosel': {'decant': dec('riesling')},
    'de-nahe': {'decant': dec('riesling')},
    'de-pfalz': {'decant': dec('riesling')},
    'de-rheingau': {'decant': dec('pinot-noir', 'riesling', names={'pinot-noir': 'Spätburgunder (Pinot Noir)'})},
    'at-burgenland': {'decant': dec('blaufrankisch', 'zweigelt', 'gruner-veltliner')},
    'at-kamptal': {'decant': dec('gruner-veltliner', 'riesling')},
    'at-wachau': {'decant': dec('gruner-veltliner', 'riesling')},
}

HAMB = S('https://hambledonvineyard.co.uk/blogs/news/how-to-serve-english-sparkling-wine-perfectly', 'How to serve English sparkling wine perfectly', 'Hambledon Vineyard (producer, Hampshire)', 'reliable')
BOLN = S('https://bolneywineestate.com/how-to-drink-sparkling-wine', 'How to drink sparkling wine', 'Bolney Wine Estate (producer, Sussex)', 'reliable')
FILL |= {
    'gb-hampshire': {'glass': T('Sparkling: a tulip glass, not a narrow flute, says Hambledon Vineyard in Hampshire.', HAMB),
                     'food': T('Sparkling: as an aperitif, or with light seafood. This is the advice of Hambledon Vineyard for its Classic Cuvée.', HAMB), 'foods': ['seafood']},
    'gb-sussex': {'glass': T('Sparkling: a Champagne flute or a white wine glass, says Bolney Wine Estate in Sussex.', BOLN)},
    'gb-kent': {'glass': G('General guide for English sparkling wine: a tulip glass, not a narrow flute.', HAMB)},
}
# two rows were missing without a word; now the page says why
_NOKEEP = lambda name: {'na': f'Not available: no checked source gives one keeping time for all the wines of {name}.'}
FILL |= {'fr-bourgogne': {'age': _NOKEEP('Bourgogne')}, 'fr-cotes-du-rhone': {'age': _NOKEEP('Côtes du Rhône')}}

# ---------------------------------------------------------------- Spain, Portugal, Italy
WFW = lambda slug, name: S(f'https://winefolly.com/wines/{slug}/', f'{name}: how to serve', 'Wine Folly', 'reliable')
_ES = {'grenache': 'Garnacha', 'carignan': 'Cariñena'}
FILL |= {
    'es-bierzo': {'age': age('mencia', 'godello')},
    'es-cava': {'decant': T('Cava is served without decanting, says one wine guide (Wine Folly).', WFW('cava', 'Cava'))},
    'es-conca-de-barbera': {'say': {'Conca de Barberà': {'ipa': '[ˈkoŋkə ðə βəɾβəˈɾa] (Catalan)', 'easy': 'KON-kuh duh bur-buh-RAH', 'src': [WP('Conca_de_Barberà', 'Conca de Barberà')]}}},
    'es-getariako-txakolina': {'decant': T('No decanter: pour it so that the wine breaks in the glass. This lets out its scents, says the Basque tourist office.',
                                           S('https://tourism.euskadi.eus/en/basque-products/getaria-txakoli/webtur00-content/en/', 'Getaria Txakoli', 'Basque Government, Tourism (Euskadi)'))},
    'es-jerez-xeres-sherry': {'decant': T('Sherry is served without decanting, says one wine guide (Wine Folly).', WFW('sherry', 'Sherry'))},
    'es-montsant': {'decant': dec('grenache', 'carignan', names=_ES), 'age': age('grenache', 'carignan', names=_ES)},
    'es-penedes': {'decant': dec('xarel-lo'), 'age': age('xarel-lo'),
                   'say': {'Penedès': {'ipa': '[pənəˈðɛs] (Catalan)', 'easy': 'puh-nuh-DESS', 'src': [WP('Penedès', 'Penedès')]}}},
    'es-priorat': {'age': age('grenache', 'carignan', names=_ES)},
    'es-rias-baixas': {'decant': G('General guide by grape, not a rule of the region. Albariño: no decanting needed.', S('https://winefolly.com/grapes/albarino/', 'Albariño: how to serve', 'Wine Folly', 'reliable')),
                       'age': T('Albariño is usually best a year or two after the harvest. Many keep 5–7 years, and the best can improve for 10.',
                                S('https://winefolly.com/deep-dive/all-about-albarino-wine/', 'All about Albariño wine', 'Wine Folly', 'reliable'),
                                S('https://www.decanter.com/features/r-as-baixas-grows-up-245821/', 'Rías Baixas grows up', 'Decanter', 'reliable'))},
    'es-ribera-del-duero': {'age': age('tempranillo')},
    'es-rueda': {'decant': dec('verdejo', 'sauvignon-blanc'), 'age': age('verdejo', 'sauvignon-blanc')},
    'es-valdeorras': {'decant': dec('mencia', 'godello'), 'age': age('godello', 'mencia')},
}

ALE = S('https://www.portugalexpert.de/alentejo-guia-de-vinhos-terroir-e-enoturismo/', 'Alentejo: guide to wines, terroir and wine tourism (in Portuguese)', 'Portugal Expert', 'secondary')
COSS = S('https://www.cossartgordon.com/our-wines/tasting.html', 'Tasting Madeira', 'Cossart Gordon (Madeira producer)', 'reliable')
FILL |= {
    'pt-alentejo': {'decant': T('Young, dense wines from Alicante Bouschet, and Garrafeira wines: 45 to 60 minutes in a decanter, to soften the tannin.', ALE),
                    'age': T('Drink everyday reds and fresh whites within 2 to 4 years. The great Reservas, and wines mostly from Alicante Bouschet, can keep 10 to 20 years or more.', ALE)},
    'pt-dao': {'decant': dec('touriga-nacional')},
    'pt-madeira': {'temp': T('Dry and medium dry: 12 °C. Medium rich and rich: 16 °C. This is the advice of the producer Cossart Gordon.', COSS),
                   'glass': T('A normal port glass, says the producer Cossart Gordon.', COSS),
                   'decant': T('Decant old vintages, to leave the deposit in the bottle. Open them well ahead: one day for every 10 years in bottle, says the producer Cossart Gordon.', COSS)},
    'pt-vinho-verde': {'decant': T('Vinho Verde is served without decanting, says one wine guide (Wine Folly).', WFW('vinho-verde', 'Vinho Verde'))},
}

ETNA_WF = S('https://winefolly.com/deep-dive/nerello-mascalese/', 'Nerello Mascalese: the red wine of Etna', 'Wine Folly', 'reliable')
UMB_WF = S('https://winefolly.com/deep-dive/a-guide-to-umbrian-wine/', 'A guide to Umbrian wine', 'Wine Folly', 'reliable')
_PR = {'zinfandel': 'Primitivo'}
FILL |= {
    'it-abruzzo': {'decant': dec('montepulciano'), 'age': age('montepulciano'), 'glass': MIX_GLASS},
    'it-brunello-di-montalcino': {'say': {'Montalcino': {'ipa': '[montalˈtʃiːno] (Italian)', 'easy': 'mon-tal-CHEE-noh', 'src': [WP('Montalcino', 'Montalcino')]}}},
    'it-cerasuolo-di-vittoria': {'decant': dec('nero-davola', 'frappato'),
                                 'age': T('Drink one well-known bottle, from the producer Gulfi, within 5 years, says a wine shop.', S('https://bottleofitaly.com/products/cerasuolo-di-vittoria-docg-gulfi', 'Cerasuolo di Vittoria DOCG, Gulfi (in Italian)', 'Bottle of Italy (wine shop)', 'secondary')),
                                 'food': T('Roast white and red meat, braised beef, small game from the spit, and strong aged cheese.', S('https://www.infoagro.com/Denominaciones/denominacion_origen.asp?id=579&idp=39&p=16', 'Cerasuolo di Vittoria DOCG (in Italian)', 'Infoagro', 'secondary')),
                                 'foods': ['meat', 'poultry', 'cheese']},
    'it-etna': {'age': age('nerello-mascalese'), 'food': T('Red Nerello Mascalese: poultry or pork with roasted tomato or red pepper, and herbs such as oregano, thyme and sage.', ETNA_WF), 'foods': ['poultry', 'pork']},
    'it-franciacorta': {'decant': T('Franciacorta is served without decanting, says one wine guide (Wine Folly).', WFW('franciacorta', 'Franciacorta')),
                        'age': T('Good bottles can keep 5–10 years, says one wine guide (Wine Folly).', WFW('franciacorta', 'Franciacorta'))},
    'it-gavi': {'decant': dec('cortese')},
    'it-montefalco': {'decant': dec('sagrantino', 'sangiovese')},
    'it-puglia': {'decant': dec('negroamaro', 'zinfandel', names=_PR), 'age': age('negroamaro', 'zinfandel', names=_PR), 'glass': MIX_GLASS},
    'it-soave': {'decant': dec('garganega')},
    'it-umbria': {'decant': dec('sangiovese', 'sagrantino'), 'glass': MIX_GLASS,
                  'age': T('Torgiano Rosso Riserva: enjoy it from about 10 years after the harvest. The checked sources give no figure for the other wines.', UMB_WF)},
}

# ---------------------------------------------------------------- Greece, the East, Asia, Oceania
WOG_DEC = S('https://winesofgreece.org/?p=829', 'Serving Greek wine', 'Wines of Greece')
GR_DEC = G('General guide for Greece: young, strong reds about two hours in a decanter. Old reds half an hour, and only if there is a deposit.', WOG_DEC)
SAUSKA = S('https://hungary.guides.winefolly.com/wineries/sauska-villany-baranya/wines/cuvee-7-villany/', 'Sauska Cuvée 7 Villány', 'Sauska (producer), via Wine Folly Hungary guide', 'reliable')
MUSAR = S('https://chateaumusar.com/wines/chateau-musar-red/', 'Chateau Musar Red', 'Chateau Musar (producer, Bekaa Valley)', 'reliable')
_KF = {'blaufrankisch': 'Kékfrankos'}
FILL |= {
    'gr-kriti': {'decant': GR_DEC, 'glass': MIX_GLASS},
    'gr-naousa': {'decant': GR_DEC},
    'gr-nemea': {'decant': GR_DEC},
    'gr-santorini': {'decant': T('A very young Santorini from Assyrtiko opens up after an hour in a decanter, says Wines of Greece.', WOG_DEC)},
    'hr-hrvatska-istra': {'age': T('One red wine, Duro Istriano from the producer Damjanić: 7–10 years. The checked sources give no figure for the whites.', S('https://wineparis.com/newfront/product/77384', 'Duro Istriano 2021, Damjanić wines', 'Wine Paris (trade fair catalogue)', 'secondary'))},
    'hu-eger': {'decant': dec('blaufrankisch', names=_KF), 'age': age('blaufrankisch', names=_KF)},
    'hu-tokaj': {'decant': dec('furmint'), 'say': {'Tokaj': {'ipa': '[ˈtokɒj] (Hungarian)', 'easy': 'TOH-koy', 'src': [WP('Tokaj', 'Tokaj')]}}},
    'hu-villany': {'decant': T('One red, Sauska Cuvée 7: while it is still young, pour it into your largest glass, or use a decanter, says the producer.', SAUSKA),
                   'say': {'Villány': {'ipa': '[ˈvilːaːɲ] (Hungarian)', 'easy': 'VEEL-lahny', 'src': [WIKT('Villány')]}}},
    'ro-dealu-mare': {'decant': dec('cabernet-sauvignon', 'merlot'), 'age': age('cabernet-sauvignon', 'merlot')},
    'lb-bekaa-valley': {'decant': T('Chateau Musar Red: stand the bottle up the night before, decant it off its deposit, then let it breathe for an hour.', MUSAR),
                        'temp': T('Chateau Musar Red: 18 °C, says the producer.', MUSAR),
                        'food': T('Chateau Musar Red: roasts, grilled meat (above all lamb), stews, game and mature cheese.', MUSAR), 'foods': ['meat', 'cheese'],
                        'say': {'Bekaa': {'ipa': '[bʔaːʕ] (Lebanese Arabic)', 'src': [WP('Beqaa_Valley', 'Beqaa Valley')]}}},
}

SULA_G = S('https://sulavineyards.com/wine-storing-and-wine-serving.php', 'Storing and serving wine', 'Sula Vineyards (producer, Nashik)', 'reliable')
SULA_M = S('https://sulavineyards.com/sula-winemaking.php', 'Winemaking', 'Sula Vineyards (producer, Nashik)', 'reliable')
XIGE = S('https://www.decanter.com/wine-reviews/china/ningxia/xige-estate-jade-dove-single-vineyard-cabernet-gernischt-35996/', 'Xige Estate, Jade Dove Cabernet Gernischt 2017', 'Decanter', 'reliable')
WYNN = lambda slug, title: S(f'https://www.wynnresortsmacau.com/en/wynn-signature/chinese-wine-awards/wines/{slug}', title, 'Wynn Signature Chinese Wine Awards', 'secondary')
ICE = S('https://winefolly.com/wines/ice-wine/', 'Ice wine: how to serve', 'Wine Folly', 'reliable')
FILL |= {
    'in-nashik': {'decant': dec('syrah', 'chenin-blanc', 'sauvignon-blanc'), 'glass': T('For reds, a large glass with a big bowl, says the producer Sula. It leaves more room between the wine and your nose.', SULA_G),
                  'age': T('Drink most wines in their first few years, above all the whites. Reds can keep a little longer, says the producer Sula.', SULA_M)},
    'in-karnataka': {'decant': dec('cabernet-sauvignon', 'syrah', 'viognier'), 'age': age('cabernet-sauvignon', 'syrah', 'viognier'), 'glass': MIX_GLASS},
    'cn-helanshan-dong-lu-pu-tao-jiu': {'decant': dec('cabernet-sauvignon', 'chardonnay'), 'glass': MIX_GLASS, 'temp': MIX_TEMP,
                                        'age': T('One tasted red, Xige Estate Jade Dove 2017: best from 2 to 6 years after the harvest, says Decanter.', XIGE)},
    'cn-xinjiang': {'decant': dec('cabernet-sauvignon', 'chardonnay'), 'age': age('cabernet-sauvignon', 'chardonnay'), 'glass': MIX_GLASS, 'temp': MIX_TEMP,
                    'food': T('One Cabernet Sauvignon, from Tangting Xialu Winery: beef, lamb and barbecue.', WYNN('tangting-xialu-winery-beiting-cabernet-sauvignon', 'Tangting Xialu Winery Beiting Cabernet Sauvignon')), 'foods': ['meat']},
    'cn-yantai-pu-tao-jiu': {'decant': dec('cabernet-sauvignon', 'chardonnay'), 'age': age('cabernet-sauvignon', 'chardonnay'),
                             'food': T('One Cabernet Gernischt, from Chateau Changyu Castel: pork, lamb and barbecue.', WYNN('chateau-changyu-castel-g2-cabernet-gernischt', 'Chateau Changyu Castel G2 Cabernet Gernischt')), 'foods': ['meat', 'pork']},
    'cn-shacheng-pu-tao-jiu': {'decant': dec('cabernet-sauvignon'), 'age': age('cabernet-sauvignon'), 'glass': MIX_GLASS, 'temp': MIX_TEMP},
    'cn-huanren-bing-jiu': {'decant': G('General guide for ice wine: no decanting needed.', ICE), 'temp': G('General guide for ice wine: 7–12 °C.', ICE), 'glass': G('General guide for ice wine: a small dessert wine glass.', ICE),
                            'age': G('General guide for ice wine: 3–5 years.', ICE), 'say': {'Huanren': {'ipa': '/xu̯än³⁵ ɻən³⁵/ (Mandarin Huánrén)', 'easy': 'hwahn-RUN', 'src': [WIKT('桓仁')]}}},
    'jp-hokkaido': {'decant': dec('pinot-noir'), 'glass': MIX_GLASS, 'temp': MIX_TEMP},
    'jp-nagano-wine': {'decant': dec('merlot', 'concord', 'chardonnay'), 'age': age('merlot', 'chardonnay', 'concord'), 'glass': MIX_GLASS, 'temp': MIX_TEMP},
    'jp-shan-li': {'temp': MIX_TEMP, 'say': {'Yamanashi': {'ipa': '[jamaꜜnaɕi] (Japanese)', 'easy': 'yah-MAH-nah-shee', 'src': [WP('Yamanashi_Prefecture', 'Yamanashi Prefecture')]}}},
    'au-hunter-valley': {'decant': dec('syrah', 'semillon', 'chardonnay', names={'syrah': 'Shiraz'})},
    'au-margaret-river': {'decant': T('Young Cabernet Sauvignon gains from air in a decanter. Decant wines of 10 years and older to leave the deposit behind, says Vasse Felix.', S('https://www.vassefelix.com.au/decanting-cabernet', 'Decanting Cabernet', 'Vasse Felix (producer, Margaret River)', 'reliable'))},
    'nz-central-otago': {'decant': dec('pinot-noir')},
    'nz-marlborough': {'decant': dec('sauvignon-blanc'), 'age': age('sauvignon-blanc')},
}

# ---------------------------------------------------------------- The Americas and South Africa
SALEN = S('https://www.bodegasalentein.com/en/bodega/vino/11/malbec.html', 'Salentein Malbec', 'Bodegas Salentein (producer, Valle de Uco)', 'reliable')
PROF = S('https://www.iprofesional.com/vinos/200642-el-abc-del-pinot-noir-10-claves-para-conocer-mejor-las-cualidades-de-esta-variedad', 'The ABC of Pinot Noir, with Marcelo Miras, winemaker at Bodega del Fin del Mundo (in Spanish)', 'iProfesional', 'secondary')
FILL |= {
    'ar-la-rioja-argentina': {'decant': dec('malbec', 'cabernet-sauvignon', 'torrontes'), 'age': age('torrontes', 'malbec', 'cabernet-sauvignon')},
    'ar-mendoza': {'age': age('malbec')},
    'ar-patagonia': {'decant': dec('malbec', 'merlot', 'pinot-noir'), 'age': age('malbec', 'merlot', 'pinot-noir'),
                     'food': T('Pinot Noir: Patagonian trout, smoked cheese, salmon or venison, and pasta with a light sauce or mushrooms. This is the advice of a Patagonian winemaker.', PROF), 'foods': ['seafood', 'pasta', 'cheese', 'meat']},
    'ar-salta': {'decant': dec('malbec', 'cabernet-sauvignon', 'torrontes'), 'age': age('torrontes', 'malbec', 'cabernet-sauvignon')},
    'ar-san-juan': {'decant': dec('malbec', 'bonarda', 'syrah'), 'age': age('malbec', 'bonarda', 'syrah')},
    'ar-valle-de-uco': {'decant': T('Salentein Malbec: 30 to 60 minutes in a decanter, says the producer.', SALEN), 'age': T('Salentein Malbec: 10 years, says the producer.', SALEN),
                        'food': T('Salentein Malbec: well-seasoned red meat, says the producer.', SALEN), 'foods': ['meat']},
    'cl-valle-de-casablanca': {'decant': dec('pinot-noir', 'sauvignon-blanc', 'chardonnay'), 'age': age('sauvignon-blanc', 'chardonnay')},
    'cl-valle-de-colchagua': {'decant': dec('carmenere', 'merlot', 'cabernet-sauvignon')},
    'cl-valle-del-biobio': {'decant': dec('pinot-noir', 'pais', 'chardonnay'), 'age': age('pais', 'chardonnay', 'pinot-noir'),
                            'say': {'Biobío': {'ipa': '[ˌbi.oˈβi.o] (Spanish)', 'easy': 'bee-oh-BEE-oh', 'src': [WP('Biobío_Region', 'Biobío Region')]}}},
    'cl-valle-del-elqui': {'decant': dec('syrah', 'sauvignon-blanc', 'chardonnay'), 'age': age('sauvignon-blanc', 'chardonnay', 'syrah')},
    'cl-valle-del-itata': {'decant': dec('pais', 'cinsault'), 'age': age('pais', 'cinsault')},
    'cl-valle-del-limari': {'decant': dec('syrah', 'pinot-noir', 'chardonnay')},
    'cl-valle-del-maipo': {'decant': dec('cabernet-sauvignon', 'merlot', 'carmenere'), 'age': age('cabernet-sauvignon', 'merlot', 'carmenere')},
}

VALD = S('https://www.casavalduga.com.br/wp-content/uploads/2026/05/TERROIR-%E2%80%94-TERROIR-%C2%B7-MERLOT-Casa-Valduga-1.pdf', 'Terroir Merlot, data sheet (in Portuguese)', 'Casa Valduga (producer, Vale dos Vinhedos)', 'reliable')
FILL |= {
    'br-campanha-gaucha': {'decant': dec('tannat', 'cabernet-sauvignon', 'chardonnay'),
                           'food': T('Cabernet Sauvignon: barbecue (churrasco). A wine columnist picks a bottle from Campanha Gaúcha for it.', S('https://www.agazeta.com.br/colunas/nadia-alcalde/quer-beber-vinho-no-churrasco-veja-5-opcoes-para-acertar-na-escolha-0222', 'Wine with churrasco: five choices (in Portuguese)', 'A Gazeta', 'secondary')), 'foods': ['meat']},
    'br-serra-gaucha': {'decant': dec('merlot', 'pinot-noir', 'chardonnay'),
                        'food': T('Merlot: barbecue (churrasco) with salty, juicy meat. Both the grape and the dish are specialities of this state, says a newspaper from Porto Alegre.', S('https://www.jornaldocomercio.com/_conteudo/2017/05/especiais/gastronomia_e_vinhos_2017/561058-equilibrio-e-a-chave-para-combinar-vinhos-e-pratos.html', 'Balance is the key to pairing wine and food (in Portuguese)', 'Jornal do Comércio, Porto Alegre', 'secondary')), 'foods': ['meat']},
    'br-vale-dos-vinhedos': {'decant': T('Casa Valduga Terroir Merlot: 15 to 30 minutes in a decanter, says the producer.', VALD),
                             'food': T('Casa Valduga Terroir Merlot: red meat, mature cheese, and pasta with a spicy sauce, says the producer.', VALD), 'foods': ['meat', 'pasta', 'cheese']},
}

FILL |= {
    'ca-annapolis-valley': {'temp': SPARK_MIX_TEMP, 'glass': MIX_GLASS, 'decant': dec('pinot-noir', 'chardonnay')},
    'ca-fraser-valley': {'temp': MIX_TEMP, 'glass': MIX_GLASS, 'decant': dec('pinot-noir')},
    'ca-lake-erie-north-shore': {'temp': MIX_TEMP, 'glass': MIX_GLASS, 'decant': dec('cabernet-franc', 'cabernet-sauvignon', 'riesling'), 'age': age('cabernet-franc', 'cabernet-sauvignon', 'riesling')},
    'ca-niagara-peninsula': {'temp': MIX_TEMP, 'glass': MIX_GLASS, 'decant': dec('cabernet-franc', 'chardonnay', 'riesling'), 'age': age('chardonnay', 'cabernet-franc', 'riesling')},
    'ca-okanagan-valley': {'decant': dec('merlot', 'pinot-noir'), 'age': age('merlot', 'pinot-noir')},
    'ca-prince-edward-county': {'temp': SPARK_MIX_TEMP, 'glass': MIX_GLASS, 'decant': dec('pinot-noir', 'chardonnay'), 'age': age('chardonnay', 'pinot-noir')},
    'ca-vancouver-island': {'temp': SPARK_MIX_TEMP, 'glass': MIX_GLASS, 'decant': dec('pinot-noir')},
}

_g = lambda host, path, title, pub: S(f'https://{host}.guides.winefolly.com/wineries/{path}/', title, pub + ' (producer), via Wine Folly guide', 'reliable')
MEIER = _g('texashillcountry', 'meierstone-vineyards/wines/reserve-tempranillo', 'Meierstone Reserve Tempranillo 2021', 'Meierstone Vineyards')
WCHRIS = _g('texashillcountry', 'william-chris-vineyards/wines/tempranillo-parr-vineyard', 'Tempranillo, Parr Vineyard 2018', 'William Chris Vineyards')
FIRES = _g('texashillcountry', 'twelve-fires-winery/wines/tempranillo-12-fires-winery-vineyard', '12 Fires Tempranillo 2022', '12 Fires Winery')
SMOKY = _g('wallawalla', 'smoky-rose-cellars/wines/syrah', 'Smoky Rose Syrah 2019', 'Smoky Rose Cellars')
ADEN = _g('wallawalla', 'castillo-de-feliciana-winery/wines/adentro-cabernet-sauvignon', 'Adentro Cabernet Sauvignon 2013', 'Castillo de Feliciana')
PASO_G = S('https://paso.guides.winefolly.com/', 'Paso Robles wine guide', 'Wine Folly with Paso Robles wineries', 'reliable')
PASO_S = S('https://pasowine.com/what-wines-go-well-with-steak/', 'What wines go well with steak', 'Paso Robles Wine Country Alliance')
STFR = S('https://www.stfranciswinery.com/wine-food/perfect-pairings-elevating-your-culinary-experience-with-st-francis-winery-and-vineyards-wines/', 'Perfect wine pairings', 'St. Francis Winery (producer, Sonoma Valley)', 'reliable')
NATM = lambda path, title: S(f'https://www.nataliemaclean.com/wine-reviews/{path}', title, 'Natalie MacLean (wine writer)', 'secondary')
FILL |= {
    'us-columbia-valley': {'decant': dec('merlot', 'cabernet-sauvignon', 'riesling'), 'age': age('cabernet-sauvignon', 'merlot', 'riesling'),
                           'food': T('One Riesling, from Chateau Ste. Michelle: Dover sole, grilled salmon, prawn tempura, roast chicken or spicy pasta.', NATM('chateau-ste-michelle-riesling-2014/248399', 'Chateau Ste. Michelle Riesling 2014, Columbia Valley')), 'foods': ['seafood', 'poultry', 'pasta']},
    'us-finger-lakes': {'decant': dec('cabernet-franc', 'riesling', 'chardonnay'), 'age': age('riesling', 'chardonnay', 'cabernet-franc')},
    'us-long-island': {'decant': dec('merlot', 'cabernet-franc', 'chardonnay'), 'age': age('merlot', 'chardonnay', 'cabernet-franc')},
    'us-monticello': {'decant': dec('cabernet-franc'), 'age': age('cabernet-franc')},
    'us-paso-robles': {'decant': dec('zinfandel', 'cabernet-sauvignon', 'syrah'), 'age': age('zinfandel', 'cabernet-sauvignon', 'syrah'),
                       'food': T('Steak: ribeye with Cabernet Sauvignon, lean fillet with Pinot Noir, smoky grilled beef (tri-tip) with Zinfandel.', PASO_S), 'foods': ['meat'],
                       'say': {'Paso Robles': {'easy': 'PASS-oh ROW-buhlz', 'src': [PASO_G]}}},
    'us-sonoma-valley': {'decant': dec('pinot-noir', 'cabernet-sauvignon', 'chardonnay'),
                         'food': T('Wines of St. Francis Winery: Merlot with mushroom risotto, Chardonnay with lobster risotto, Cabernet Sauvignon with grilled steak.', STFR), 'foods': ['meat', 'seafood', 'veg'],
                         'say': {'Sonoma': {'ipa': '/səˈnoʊmə/ (English)', 'easy': 'suh-NOH-muh', 'src': [WP('Sonoma_County,_California', 'Sonoma County, California')]}}},
    'us-texas-hill-country': {'decant': T('Meierstone Reserve Tempranillo: at least an hour in a decanter, says the producer.', MEIER),
                              'age': T('One Tempranillo, from William Chris: drink the 2018 by 2032, says the producer.', WCHRIS),
                              'food': T('Tempranillo from 12 Fires: brisket (slow-cooked beef) and deer sausage from the grill, says the producer.', FIRES), 'foods': ['meat', 'pork']},
    'us-walla-walla-valley': {'decant': T('Smoky Rose Syrah: an hour in a decanter while it is young, says the producer.', SMOKY),
                              'age': T('Two producers give advice. Smoky Rose Syrah 2019: until 2034. Castillo de Feliciana Cabernet Sauvignon: ten years or longer.', SMOKY, ADEN)},
    'us-willamette-valley': {'decant': dec('pinot-noir', 'chardonnay')},
    'za-stellenbosch': {'age': age('cabernet-sauvignon', 'merlot')},
    'za-swartland': {'decant': dec('syrah', 'cabernet-sauvignon', 'chenin-blanc', names={'syrah': 'Shiraz'}),
                     'food': T('Two Chenin Blancs from Swartland: grilled prawns, roast or grilled chicken, pork chops, creamy pasta or a cheese plate.', NATM('kasteelberg-chenin-blanc-2025/355180', 'Kasteelberg Chenin Blanc 2025'), NATM('ken-forrester-swartland-terre-noir-chenin-blanc-2022/348876', 'Ken Forrester Swartland Terre Noir Chenin Blanc 2022')), 'foods': ['seafood', 'poultry', 'pork', 'pasta', 'cheese']},
}
